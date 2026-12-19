# Roblexx (Hark studio)

Code-built animation studio. Hark (the AI) turns your request into code and data; **GitHub Actions does the heavy work** on free runners.

## Render farm (`.github/workflows/render-farm`)
Actions tab -> render-farm -> Run workflow (project, shards, frames, limit).
1. `plan` makes one job per shard (up to 20 parallel machines on GitHub Free, 4 CPU / 16 GB each for public repos).
2. `render` (per shard): installs official Blender 4.3.2 + Intel OIDN 2.3.3 (cached), renders its contiguous frame range, post-processes (denoise, grade, captions), encodes a near-lossless segment.
3. `join`: concatenates segments in order, adds `projects/<p>/audio.wav` (loudness -14 LUFS), uploads `final.mp4` as an artifact.

## Projects
- `projects/v9` - "The Last Ice Cream" (1176 frames, 24 fps): park9.blend + tex9 face decals, render9.py, post9.py, dn.py, audio.wav.

Everything used is free and open source: Blender (GPL), Intel OIDN (Apache-2.0), FFmpeg, Python, Pillow, numpy, OpenEXR, URW base35 fonts.
