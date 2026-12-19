#!/usr/bin/env python3
"""preview_qa.py PREVIEW_MP4 RENDER_LOG PREVIEW_JSON OUT_DIR — gate before the full render.
One frame per shot. Fails if a shot is washed out / too dark, or a named character's head is off-screen."""
import json, subprocess, sys, os, re
import numpy as np
vid, log, pj, out = sys.argv[1:5]; os.makedirs(out, exist_ok=True)
pv = json.load(open(pj)); times = pv["times"]; n = len(times)
w, h = 270, 480
raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", vid, "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)[:n].astype(np.float32)
lum = fr @ np.array([0.2126, 0.7152, 0.0722])
issues, rows = [], []
frames = {}
for line in open(log, errors="ignore"):
    m = re.search(r"HF_FRAMING (\{.*\})", line)
    if m:
        try: d = json.loads(m.group(1)); frames[d["shot"]] = d
        except Exception: pass
for i in range(len(lum)):
    L = lum[i]; mean = float(L.mean()); clip = float((L > 245).mean()); dark = float((L < 10).mean())
    r = {"shot": i + 1, "t": times[i], "mean": round(mean, 1), "clipped": round(clip, 3), "dark": round(dark, 3)}
    if clip > 0.12 or mean > 200: issues.append(f"shot {i+1}: washed out (mean {mean:.0f}, {clip*100:.0f}% clipped)")
    if mean < 14 and dark > 0.75: issues.append(f"shot {i+1}: too dark (mean {mean:.0f})")
    fd = frames.get(i + 1)
    if fd:
        r["actors"] = fd["actors"]
        for a in fd["actors"]:
            if not a["inFrame"] and not a["partial"]: issues.append(f"shot {i+1}: {a['who']} head off-screen at ({a['x']},{a['y']})")
    else: r["actors"] = "no framing log"
    rows.append(r)
for line in open(log, errors="ignore"):
    m = re.search(r"HF_CAMQA (\{.*\})", line)
    if m:
        try: q = json.loads(m.group(1))
        except Exception: continue
        if q.get("blocked"): issues.append(f"shot {q['shot']}: camera view to subject blocked by {q.get('by')}")
        if q.get("near"): issues.append(f"shot {q['shot']}: geometry closer than 0.3 m in front of the lens")
if len(frames) < n: issues.append(f"framing log missing for {n-len(frames)} shots")
cols = 8; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-vf", f"scale=270:480,tile={cols}x{(n+cols-1)//cols}", "-frames:v", "1", os.path.join(out, "preview_sheet.jpg")], check=True)
rep = {"shots": rows, "issues": issues, "pass": not issues}
json.dump(rep, open(os.path.join(out, "preview_qa.json"), "w"), indent=1)
print("\n".join(issues) or "PREVIEW PASS"); sys.exit(1 if issues else 0)
