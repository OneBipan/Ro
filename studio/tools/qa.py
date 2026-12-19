#!/usr/bin/env python3
"""qa.py VIDEO JOB_DIR OUT_DIR — automatic checks on a rendered job. Writes qa.json + sheets. Exit 1 on hard failures.
Checks: duration/fps/size match job; black frames; frozen frames inside a shot; per-shot mid-frame sheet; 1 fps contact sheet."""
import json, subprocess, sys, os, re
import numpy as np
vid, job_dir, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
job = json.load(open(os.path.join(job_dir, "job.json")))
pr = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=width,height,r_frame_rate,nb_frames:format=duration", "-of", "json", vid]))
st = pr["streams"][0]; dur = float(pr["format"]["duration"]); fps = eval(st["r_frame_rate"])
W, H = st["width"], st["height"]
# decode at low res for statistics
w, h = 108, 192
raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", vid, "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "gray", "-"])
fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
n = len(fr); mean = fr.mean(axis=(1, 2)); diff = np.r_[0, np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))]
film = open(os.path.join(job_dir, job["film"])).read()
cuts = sorted(float(x) for x in re.findall(r"t0:\s*([0-9.]+)", film))
cutf = set(int(round(c * fps)) for c in cuts)
black = [i for i in range(n) if mean[i] < 6]
frozen = [i for i in range(1, n) if diff[i] < 0.02 and i not in cutf]
issues = []
if abs(dur - job["duration"]) > 0.1: issues.append(f"duration {dur:.2f} != {job['duration']}")
if (W, H) != (job["width"], job["height"]): issues.append(f"size {W}x{H}")
if abs(fps - job["fps"]) > 0.01: issues.append(f"fps {fps}")
if len(black) > 2: issues.append(f"{len(black)} black frames, first {black[:5]}")
runs, cur = [], []
for i in frozen:
    if cur and i == cur[-1] + 1: cur.append(i)
    else:
        if len(cur) >= int(fps * 0.5): runs.append((cur[0], cur[-1]))
        cur = [i]
if len(cur) >= int(fps * 0.5): runs.append((cur[0], cur[-1]))
if runs: issues.append(f"frozen runs >=0.5s: {runs[:6]}")
# sheets
mids = [((a + b) / 2) for a, b in zip(cuts, cuts[1:] + [job["duration"]])]
def sheet(times, name, cols):
    args = []
    for t in times: args += ["-ss", f"{t:.3f}", "-i", vid]
    n_ = len(times); rows = (n_ + cols - 1) // cols
    filt = "".join(f"[{i}:v]trim=end_frame=1,scale=270:480,setpts=PTS-STARTPTS[v{i}];" for i in range(n_))
    filt += "".join(f"[v{i}]" for i in range(n_)) + f"xstack=inputs={n_}:layout=" + "|".join(f"{(i%cols)*270}_{(i//cols)*480}" for i in range(n_)) + f":fill=black[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", filt, "-map", "[o]", "-frames:v", "1", os.path.join(out, name)], check=True)
sheet(mids, "shots.jpg", 8)
sheet([i + 0.5 for i in range(int(job["duration"]))], "seconds.jpg", 10)
rep = {"video": {"duration": dur, "fps": fps, "size": [W, H], "frames": n}, "cuts": cuts, "black_frames": len(black), "frozen_runs": runs, "issues": issues, "pass": not issues}
json.dump(rep, open(os.path.join(out, "qa.json"), "w"), indent=1); print(json.dumps(rep, indent=1))
sys.exit(1 if issues else 0)
