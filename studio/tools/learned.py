#!/usr/bin/env python3
"""learned.py RENDER_LOG OUT_DIR — pull per-shot camera stats and set moods out of a preview render log."""
import json, re, sys, os
log, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); cams, moods = {}, {}
for line in open(log, errors="ignore"):
    m = re.search(r"HF_CAMSTAT (\{.*\})", line)
    if m:
        try: d = json.loads(m.group(1)); cams[str(d["shot"])] = d; moods[str(d["shot"])] = d.get("mood")
        except Exception: pass
json.dump(cams, open(os.path.join(out, "camstats.json"), "w"), indent=1); json.dump(moods, open(os.path.join(out, "moods.json"), "w"), indent=1)
print(f"{len(cams)} shots of camera stats")
