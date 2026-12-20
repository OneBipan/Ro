"""Run from the example scene folder. Requires FFmpeg and desktop OpenGL 3.3."""
import argparse,subprocess,sys
from pathlib import Path
import os
sys.dont_write_bytecode=True
base=Path(__file__).resolve().parent
os.chdir(base)
from director import scene, Engine
p=argparse.ArgumentParser(description='Render a segment of The Thirteenth Carriage')
p.add_argument('--start',type=float,default=0,help='Seconds in the finished film')
p.add_argument('--length',type=float,default=4)
p.add_argument('--speed',type=float,default=None)
p.add_argument('--width',type=int,choices=[360,540,720,1080],default=360)
p.add_argument('--episode',action='store_true')
p.add_argument('--full',action='store_true')
p.add_argument('--clean',action='store_true')
p.add_argument('--out',type=Path,default=Path('preview.mp4'))
a=p.parse_args()
duration=130
if a.episode:
    from episode import scene,duration
if a.speed is None:
    a.speed=1 if a.episode else 1.1
if a.speed<=0 or a.start<0 or a.length<=0:
    p.error('Check the start, duration and playback speed')
first=round(a.start*60)
end=round(duration*60/a.speed)
if not a.full: end=min(round((a.start+a.length)*60),end)
if end<=first or a.out.exists():
    p.error('Choose an unused filename and a range within the film')
r=Engine(a.width)
cmd=['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','rgba','-s',f'{r.W}x{r.H}',
     '-r','60','-i','-','-an','-vf','scale=out_color_matrix=bt709,format=yuv420p',
     '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
     '-c:v','libx264','-preset','veryfast','-crf','16','-movflags','+faststart',str(a.out)]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as writer:
    for frame in range(first,end):
        shot=list(scene(frame*a.speed/60))
        if a.clean:
            shot[5:7]=['',0]
        writer.stdin.write(r.render(*shot))
    writer.stdin.close()
    if writer.wait():
        raise SystemExit('Encoder failed')
print(a.out,end-first,'frames')
