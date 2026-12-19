#!/usr/bin/env python3
"""promote.py JOB_DIR LEARNED_DIR — after the user approves a video, keep its CRAFT, not its content:
- library/looks.json   lighting/colour correction per MOOD (night-neon-ext, warm-int, ...), running average
- library/cameras.json camera grammar per SHOT KIND (mcu-push, low-hero, ...): distance and height in head heights,
                       angle from the subject's front, lens, push speed — reusable in any world
- library/approved/<job>/ film, grade, match, camstats for reference."""
import json, os, re, sys, shutil, datetime
job_dir, learned = sys.argv[1:3]; lib = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "library"); os.makedirs(lib, exist_ok=True)
job = json.load(open(os.path.join(job_dir, "job.json")))
L = lambda n: json.load(open(os.path.join(learned, n))) if os.path.exists(os.path.join(learned, n)) else {}
grade, camstats, moods = L("grade.json"), L("camstats.json"), L("moods.json")  # moods: shot -> mood (from the render log)
def avg_into(store, key, vals, fields, src):
    old = store.get(key); n0 = old["n"] if old else 0; n = n0 + len(vals); out = {"n": n, "from": sorted(set((old or {}).get("from", []) + [src]))}
    for f in fields:
        if isinstance(vals[0][f], list): new = [sum(v[f][c] for v in vals) / len(vals) for c in range(len(vals[0][f]))]; out[f] = [round((old[f][c] * n0 + new[c] * len(vals)) / n, 3) if old else round(new[c], 3) for c in range(len(new))]
        else: new = sum(v[f] for v in vals) / len(vals); out[f] = round((old[f] * n0 + new * len(vals)) / n, 3) if old else round(new, 3)
    store[key] = out
looks_p, cams_p = os.path.join(lib, "looks.json"), os.path.join(lib, "cameras.json")
looks = json.load(open(looks_p)) if os.path.exists(looks_p) else {}; cams = json.load(open(cams_p)) if os.path.exists(cams_p) else {}
by_mood = {}
for shot, g in grade.items():
    m = moods.get(shot)
    if m: by_mood.setdefault(m, []).append(g)
for m, gs in by_mood.items(): avg_into(looks, m, gs, ["exposure", "tint", "sat"], job["name"])
by_kind = {}
for c in camstats.values() if isinstance(camstats, dict) else camstats:
    if c.get("kind") and "dist" in c: by_kind.setdefault(c["kind"], []).append(c)
for k, cs in by_kind.items(): avg_into(cams, k, cs, ["dist", "up", "yaw", "fov", "push"], job["name"])
for c in (camstats.values() if isinstance(camstats, dict) else camstats):  # solved-framing shots: keep their framing keys as examples of that shot kind
    if c.get("kind") and c.get("frame"): ex = cams.setdefault(c["kind"], {"n": 0}).setdefault("framing_examples", []); ex.append(c["frame"]); del ex[:-5]
json.dump(looks, open(looks_p, "w"), indent=1); json.dump(cams, open(cams_p, "w"), indent=1)
dst = os.path.join(lib, "approved", job["name"]); os.makedirs(dst, exist_ok=True); shutil.copy(os.path.join(job_dir, job["film"]), dst)
for n in ["grade.json", "match.json", "camstats.json"]:
    if os.path.exists(os.path.join(learned, n)): shutil.copy(os.path.join(learned, n), dst)
open(os.path.join(dst, "APPROVED.txt"), "w").write(f"approved {datetime.date.today()}\n")
print(f"looks: {list(looks)}\ncamera kinds: {list(cams)}")
