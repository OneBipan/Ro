#!/usr/bin/env python3
"""refmatch.py OURS_PREVIEW_MP4 PREVIEW_JSON REF (video file or folder of shot_NN.jpg stills) JOB_DIR OUT_DIR [--apply]
Compares one frame per shot of our preview with the reference at the same film time.
Writes match.json: per shot colour gains / exposure / saturation that move our frame toward the reference,
plus scores (SSIM on luminance, mean colour distance in Lab). --apply merges the corrections into JOB_DIR/grade.json,
which the engine reads as a per-shot look override. Repeat preview -> refmatch until the scores pass."""
import json, subprocess, sys, os
import numpy as np
ours, pj, ref, job_dir, out = sys.argv[1:6]; apply = "--apply" in sys.argv; os.makedirs(out, exist_ok=True)
times = json.load(open(pj))["times"]; W, H = 270, 480
def frames(src, ts=None):
    if ts is None:
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
        return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    res = []
    for t in ts:
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
        res.append(np.frombuffer(raw, np.uint8).reshape(H, W, 3))
    return np.stack(res)
A = frames(ours)[:len(times)].astype(np.float32) / 255
if os.path.isdir(ref):
    from PIL import Image
    B = np.stack([np.asarray(Image.open(os.path.join(ref, f"shot_{i+1:02d}.jpg")).convert("RGB").resize((W, H))) for i in range(len(times))]).astype(np.float32) / 255
else: B = frames(ref, times).astype(np.float32) / 255
lin = lambda x: np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)
def lab(x):
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]); X = lin(x) @ M.T / np.array([0.9505, 1, 1.089])
    f = np.where(X > 0.008856, np.cbrt(X), 7.787 * X + 16 / 116); return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)
def ssim(a, b):
    a = a.mean(-1); b = b.mean(-1); ma, mb = a.mean(), b.mean(); va, vb = a.var(), b.var(); cov = ((a - ma) * (b - mb)).mean()
    return float(((2 * ma * mb + 1e-4) * (2 * cov + 9e-4)) / ((ma * ma + mb * mb + 1e-4) * (va + vb + 9e-4)))
grade_p = os.path.join(job_dir, "grade.json"); grade = json.load(open(grade_p)) if os.path.exists(grade_p) else {}
rows = []
for i, t in enumerate(times):
    a, b = A[i], B[i]
    keep = np.ones(H, bool); keep[int(H * 0.55):int(H * 0.72)] = False  # ignore the caption band (the reference has burned-in captions)
    la, lb = lin(a[keep]).reshape(-1, 3), lin(b[keep]).reshape(-1, 3)
    gain = (lb.mean(0) + 1e-3) / (la.mean(0) + 1e-3); expo = float(gain.mean()); tint = (gain / expo).tolist()
    sa = float(np.std(a[keep] - a[keep].mean(-1, keepdims=True))); sb = float(np.std(b[keep] - b[keep].mean(-1, keepdims=True))); sat = sb / max(sa, 1e-3)
    dE = float(np.linalg.norm(lab(a[keep]).reshape(-1, 3).mean(0) - lab(b[keep]).reshape(-1, 3).mean(0)))
    r = {"shot": i + 1, "t": t, "ssim": round(ssim(a, b), 3), "dE_mean": round(dE, 1), "exposure_x": round(expo, 3), "tint": [round(x, 3) for x in tint], "sat_x": round(sat, 3)}
    rows.append(r)
    if apply:
        g = grade.get(str(i + 1), {"exposure": 1.0, "tint": [1, 1, 1], "sat": 1.0})
        k = 0.5  # damped step so repeated passes converge instead of overshooting
        g["exposure"] = round(float(np.clip(g["exposure"] * expo ** k, 0.75, 1.35)), 3)
        g["tint"] = [round(float(np.clip(x * y ** k, 0.9, 1.1)), 3) for x, y in zip(g["tint"], tint)]
        g["sat"] = round(float(np.clip(g["sat"] * sat ** k, 0.85, 1.2)), 3); grade[str(i + 1)] = g
if apply: json.dump(grade, open(grade_p, "w"), indent=1)
side = np.concatenate([np.concatenate([A[i], B[i]], 1) for i in range(len(times))], 0)
from PIL import Image; Image.fromarray((side * 255).astype(np.uint8)).save(os.path.join(out, "ours_vs_ref.jpg"), quality=85)
rep = {"shots": rows, "mean_ssim": round(float(np.mean([r["ssim"] for r in rows])), 3), "mean_dE": round(float(np.mean([r["dE_mean"] for r in rows])), 1)}
json.dump(rep, open(os.path.join(out, "match.json"), "w"), indent=1); print(json.dumps(rep, indent=1))
