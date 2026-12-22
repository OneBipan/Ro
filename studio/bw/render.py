"""Render a job: python render.py JOB.json --width 540 --fps 30 --start 0 --length 5 --out preview.mp4 [--full] [--clean] [--stills N]
Output frame i shows scene time start + i * speed / fps (one clock: studio/library/story_craft.json)."""
import argparse, subprocess, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from film import Film
from engine import Engine

p = argparse.ArgumentParser()
p.add_argument('job'); p.add_argument('--width', type=int, default=540); p.add_argument('--fps', type=int, default=30)
p.add_argument('--start', type=float, default=0); p.add_argument('--length', type=float, default=5)
p.add_argument('--full', action='store_true'); p.add_argument('--clean', action='store_true')
p.add_argument('--speed', type=float, default=None); p.add_argument('--out', default='preview.mp4')
p.add_argument('--stills', type=int, default=0, help='also save N evenly spaced PNG stills')
p.add_argument('--shard', default='', help='i/N: render the i-th of N equal parts of the full film')
a = p.parse_args()
f = Film(a.job)
speed = a.speed or (1.0 if f.timing else f.job.get('speed', 1.0))  # a voiced job is already on the final clock
end_scene = f.duration if a.full else min(f.duration, a.start + a.length * speed)
if a.shard:
    i, N = map(int, a.shard.split('/')); total = int(round(f.duration / speed * a.fps)); per = -(-total // N)
    a.start = i * per * speed / a.fps; end_scene = min(f.duration, (i + 1) * per * speed / a.fps)
n = int(round((end_scene - a.start) / speed * a.fps))
r = Engine(a.width, f.layers, f.look)
cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{r.W}x{r.H}', '-r', str(a.fps), '-i', '-', '-an',
       '-vf', 'scale=out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-movflags', '+faststart', a.out]
still_at = set(int(n * (k + .5) / a.stills) for k in range(a.stills)) if a.stills else set()
t0 = time.time()
with subprocess.Popen(cmd, stdin=subprocess.PIPE) as w:
    for i in range(n):
        sh = list(f.scene(a.start + i * speed / a.fps))
        if a.clean: sh[5:7] = ['', 0]
        px = r.render(*sh)
        w.stdin.write(px)
        if i in still_at:
            from PIL import Image
            Image.frombytes('RGBA', (r.W, r.H), px).save(os.path.splitext(a.out)[0] + f'_still{len(os.listdir(".")) % 1000:03d}_{i:05d}.png')
    w.stdin.close(); w.wait()
print(a.out, n, 'frames', round(time.time() - t0, 1), 's', round((time.time() - t0) / max(n, 1), 3), 's/frame')
