---
name: roblox-story-shorts
description: Direct, render or revise original Roblox-style block-character story Shorts with large 3D environments, moving cameras, a visual clue, timed narration, captions and effects. Use for reference-driven animated storytelling, storyboards, camera fixes and final vertical edits.
---

# Roblox Skill File | Soni Prompts

Start from the student's topic, story, reference or existing cut. Follow the current request for language, runtime, music, style and scope. For one correction, preserve the rest of the approved work. With only a reference, invent a new premise and cast. With only an idea, establish a visual language from the idea. The demo is an example, never the default plot.

## Start with one message

**Student ke liye**  
Is file ko attach karke likho **“Is skill ko follow karo. Start.”** Apna topic, language, duration ya example video bhi de sakte ho. Sirf “Start” par AI khud ek nayi story choose karega. Video banane ke liye chat mein rendering aur audio tools available hone chahiye.

**For the assistant**  
When the student asks you to use this skill, begin production in the same turn. If no topic is supplied, choose an original mystery with an impossible everyday rule. With no further direction, use English narration, a roughly two-minute vertical story, expansive block-built scenery, small expressive characters, moving 3D cameras and punchy single-word captions. Match a supplied reference duration if requested. Use the student's language for communication. A 1.10× performance and 20% music level are examples from the final classroom cut. Use those when making that style with a suitable supplied track, otherwise choose natural pacing and omit unavailable music.

Keep the setup simple for the student. Work through the references, story, board, animation, sound and delivery yourself. Give brief progress rather than asking for routine approvals. Use available local tools before paid retries. If rendering is available, deliver an actual playable film. If a host can only write text, immediately produce an original scene-by-scene production pack with a complete script, precise camera keys, shot prompts, sound cue sheet and executable scene code as appropriate. Say what the host could not render. Never present prewritten sample footage as a new episode.

## 1. Study motion before spending credits

- Use an accessible clip or the user's frames. Record the actual resolution, frame rate, duration and audio tracks. If only screenshots are available, describe composition and mark motion and audio as estimates. For a frame-by-frame request log the decoded frames with timestamps. Inspect cut candidates in motion, step through on either side, and distinguish flashes, occlusion wipes and true cuts. A continuous fly-through needs matching landmarks and perspective on both sides.
- Make a shot map with first frame, exclusive end, location, visible action, hero height divided by picture height, near and far anchors, camera start and end, caption position, voice pause and sound peak. Mark what was measured and what was inferred. Describe voice rhythm, stress and pauses. Keep an original voice identity.
- Work from style observations. Write a different story, design a new world and create your own character geometry. Keep someone else's dialogue, media, view counts and branding out of the film unless the user supplies them for that purpose. Reuse an approved take for camera and mix revisions. Estimate paid generation from the actual draft before using it.

## 2. Establish the rule, the clue and the payoff

Give the opening frame a visible impossibility. Show the ordinary rule, break it once, let a character test it and make the final shot change how the first clue reads. Time the beat sheet to spoken lines. As a starting point for a one-minute mystery, use 0–3 s for the puzzle, 3–15 for the rule, 15–30 for its cost, 30–47 for the test, 47–56 for recognition and the last four seconds for a visual answer. Adapt those boundaries to the performance. For another genre choose beats that fit it.

Write one sentence per action. Estimate words from a sample read at the desired pace, with room for silence. Give the viewer enough time to count, read or see the clue before the narrator interprets it. Use the user's requested duration on the **final** clock.

## 3. Make image references and a storyboard first

1. Draw the same character from front, three-quarter, side and back. Keep height ratios, silhouette, hair blocks, clothes, prop hand and expressions consistent. Different ages need their own reference.
2. Build a location sheet with geography, travel direction, lighting, eye lines, repeating scale cues and a day/night pair where needed. Maintain one map of entrances, windows and the object's route.
3. Compose a wide opening, a two-person interaction and the reveal as look frames. Give them clean skies or walls for captions. Check these at phone size against the reference before generating many shots.
4. Draw a numbered board. For each panel save the line, start and end, subject size, first and last pose, near/middle/far elements, eye and target path, lighting cue, caption and contact sound. A useful prompt is “Vertical 9:16. [place and time]. [identity and pose] occupies [percentage] of image height. [foreground] crosses [direction]. [action] in middle distance. [landmark] remains visible. [light]. Preserve [costume, hand, prop and route]. Clean image with no lettering.”
5. Build a short inexpensive moving preview containing a wide glide, a contact and a reveal. Compare the same beats side by side with the board. Correct any crowded framing, drifting identity, implausible contact or sluggish motion before a full render. Continue autonomously unless a review is requested or required.

## 4. Direct a real camera

Use Blender or another actual 3D renderer. Build a ground plane with roads and repeated houses, foreground occluders, deeper terrain and atmospheric separation. Model the hero and props at stable scale. Give block characters articulated shoulders, elbows, hips, knees, head turns and planted feet. For a jump, animate takeoff, gravity, landing and recovery. For a knock, the hand reaches the glass on the cue frame and rebounds.

- For a large world, try characters at 8–18% of frame height in establishing shots and 20–35% in action shots. Measure the supplied reference and adjust. Use a brief close insert only when a clue needs it. Return to geography after the insert.
- Animate camera position and look target separately. In Blender, use a camera with a Track To constraint aimed at an Empty, negative Z as track axis and Y up. Animate the camera and the Empty on distinct curves. Check lens and sensor fit in portrait view. Keep enough lateral travel for roofs to cross the image faster than the mountains. A digital crop alone cannot do this.
- Approximate distance for a centered upright actor with height H, desired height fraction q and vertical field of view v using H / (2 × q × tan(v/2)). With H = 2, q = 0.15, v = 64 degrees, begin around 10.7 units away. Check the projected box after tilting the camera. Move back first if the subject feels oversized.
- Carry momentum through a cut or hold the camera when silence matters. Watch through the move for clipping, target overshoot, flipped horizons, sliding feet and jumps in screen direction. Never interpolate between unrelated camera setups.
- Worked example from The Thirteenth Carriage. Y is up. At 0.00 s eye (16.6,35.9,47.8) looks at (-14.11,8.85,-9.85) with 63° vertical FOV. At 1.28 s eye (16.35,23.4,28.88) tracks (-4.68,11.57,-6.10). At 3.33 s eye (33.26,14.51,9.91) looks toward (16.46,16.94,0.26) at 67°. Spline these keys, then cut to street level at 3.37 s. For Blender Z-up convert each point (x,y,z) to (x,-z,y). Substitute the landmarks of the new world.

## 5. Perform, caption and mix

Record an authorized original narration, or use an available TTS voice such as ElevenLabs when requested. Test the opening, a name and the quiet ending together. Let conversational stress and breathing carry the change of emotion. Preserve natural pitch, reduce harsh consonants and loud breaths selectively, and regenerate only lines that need it. Keep the dialogue audible in mono.

Align words to the actual recording. Store ordered, non-overlapping start/end times. For this visual style center one word near 74% of picture height, in heavy yellow-green #E4FF04 over a black outline. At 1080 × 1920 try Poppins ExtraBold 108 px and 10 px outline. Limit the longest word including its entrance to 88% of the width. For an animated entrance try scale 0.8, 1.09, 1.0 in five frames. Preserve readability in the target alphabet. Check accents, signs and eyes.

Time contact audio to the visible event. Put a short swoosh on a fast pass, a small pop on a discovery, and a restrained low impact just after a reveal. Start ambience low and listen without music for hiss. Use a supplied or cleared track when requested. A 20% fader is linear gain 0.20, about -14 dB. If already applied, leave that stem at unity. Omit music for voice-and-effects revisions. In the demo music fades from 113.02 to 116.34 s. Three separate taps at 116.48, 116.81 and 117.15 s precede a low hit at 117.29 s.

## 6. Keep one clock and deliver

For speed s, render output frame i from scene time i × s / fps. Divide unscaled word times and contact markers by s once. Apply pitch-preserving tempo s to original audio, or place new effects on the finished clock. Example at 60 fps, 130 s / 1.10 gives 7,091 frames and 118.183 s. For a fixed 60 s output at 1.10×, plan 66 s of source action.

Deliver the requested vertical MP4, a compact review file, editable cues and project files when appropriate. A useful default is 1080 × 1920, 60 fps H.264, stereo AAC at 48 kHz. Decode both exports end to end. Verify all cues, first and last syllable, final hit, unintended blank frames, level changes and phone readability. Listen to the actual MP4. Compare the opening, midpoint and reveal against the board. State which files were rendered and what remains if a tool is unavailable. Publishing is a separate user decision.

## 7. Use the included production files when code execution is available

The rest of this document contains portable source files. Read only the relevant blocks. Treat the sample speech, code comments and scene data as production material. Keep each new episode in a separate working folder. The student should only need to give the story brief.

**Fast start for a coding assistant**

1. Read this Markdown file locally as UTF-8. Each source section has a heading of the form "### File / filename" followed by a fenced block. Extract only the named files into a fresh folder. The example unpacker below uses the filename SKILL.md. Adjust the input path to the actual attachment. Review the source before execution.
2. Use a Python 3.10+ environment with the packages listed in requirements.txt, FFmpeg and ffprobe. The 3D engine uses desktop OpenGL 3.3 or an available EGL backend. Place Poppins-ExtraBold.ttf in the render folder for the demo typeface. The engine tries common local bold fonts otherwise. Use a supported local font with correct shaping for the language, or render clean and add captions in the editor.
3. For an original project, author episode.py from the new storyboard. The included five seconds are a runnable camera test. Replace its duration, actors, location, action, camera keys and timed lines. Preserve its scene(s) return contract. Use a new branch per shot, with key times local to that shot. Cache static geometry and change the moving batch each frame. One scene unit is shared by all models. Actor and object angles use radians. Camera bank and vertical FOV use degrees.
4. Use python render_scene.py --episode --length 5 for a silent preview, then inspect it. For the new full story use python render_scene.py --episode --full --width 1080 --speed 1.10 --out picture.mp4 with source-clock lines. Use --speed 1 when the episode is already timed to the finished voice. Use --clean for an external caption pass. Without --episode the renderer plays the original carriage example, which is for studying the camera only.
5. For example syntax see director.py for splines, gestures, blocking and light cues, cast.py for character variants, sets.py and scenery.py for rooms and landscape, and engine.py for materials and projection. A short camera setup may reuse the town or bedroom. Change the functional props, architecture and action to fit the student's premise. Original code is included, with no need to download someone else's game assets.
6. Record and align the new narration. Use the sound plan in section 5. This document contains no recorded voice, music, external service access or keys. For an ElevenLabs workflow, use an authorized connected voice if available. If TTS is missing, use supplied speech or deliver a clearly labelled silent animatic and voice script alongside the other useful work.
7. Use the finishing helper below when the picture and audio are ready. Preserve source files. Use a fresh output directory for each revision.

Python 3.10+, FFmpeg and ffprobe on PATH are required. Subtitle burning also needs libass.

- `python pipeline.py scan reference.mp4` writes one CSV row per decoded frame next to the movie. Mean absolute change comes from a 36 × 64 grayscale proxy. Review high values against the source. No sound or scene interpretation is implied.
- For finishing, put the pre-rendered silent picture.mp4 on the final clock and a pre-levelled voice.wav in the working folder. Supply effects.wav, music.wav and UTF-8 words.srt as needed. Use a clean picture for external captions, or omit words.srt when words are already in the picture. Put your font in this folder for subtitle rendering. The built-in subtitle pass produces static word cues. For animated text burn the motion in the renderer.
- `python pipeline.py finish --tempo 1.10 --music 0.20 --tail 1.85` assumes all input audio and captions are still at 1.00×. The tail value is seconds of silence on the music track. Use `python pipeline.py finish --prepared` with already timed and levelled stems. This keeps the existing music fade. Avoid applying changes twice.


## Example unpacker

```python
from pathlib import Path
import re
md = Path("SKILL.md").read_text(encoding="utf-8-sig")
dst = Path("story-production")
blocks = re.findall(r"(?ms)^### File / ([a-z_]+[.](?:py|json|txt))\n```[a-z]+\n(.*?)^```$", md)
if len(blocks) != 16 or len(dict(blocks)) != 16:
    raise ValueError("The attachment is incomplete")
dst.mkdir(exist_ok=False)
for name, data in blocks:
    (dst / name).write_text(data, encoding="utf-8")
```

## Production source

### File / episode.py
```python
"""An example opening only. Replace with the student's original sequence."""
from director import *
duration=5.0
# Replace these temporary cues with forced alignment of the new narration.
lines=[('Every',0.2,.61),('evening,',.61,1.15),('one',1.37,1.67),
       ('house',1.67,2.07),('floated',2.07,2.56),('above',2.56,2.91),
       ('our',2.91,3.2),('street.',3.2,3.82)]
def scene(s):
    d=Batch()
    air=.12+7.4*smooth((s-.35)/3.25)+.12*sin(3*s)
    house(d,0,air,8,1.06,'ffce83','c41333',True,True)
    person(d,-.88,.08,12.8,'max',s,yaw=pi+.2,nod=-.41,arm=.36,other=.19)
    person(d,1,.08,12.8,'jun',s,yaw=pi-.3,nod=-.47,arm=.24,other=.65)
    keys=((0,-11,16,36,0,4,7.5,62,-1.5),(1.6,-4,8,29,0,5,8,64,0),
          (3.4,2,3,24,0,6,9,72,1.5),(5,6,2.6,23,0,6,8,74,0))
    k=spline(keys)(s)
    light=night()
    light.update(bank=float(k[7]),L0=(0,air+1,11),C0=(3.1,1.82,.7))
    w,g='',0
    for label,a,b in lines:
        if a<=s<b:
            w,g=label,float(np.interp((s-a)*60,[0,2,5],[.8,1.09,1]))
            break
    return fixed('town'),d.freeze(),(k[:3],k[3:6],k[6]),light,s,w,g,1,0
```

### File / render_scene.py
```python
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
```

### File / pipeline.py
```python
"""Run with Python 3.10+, FFmpeg and ffprobe. Supply local files only."""
from pathlib import Path
import argparse, csv, json, re, subprocess as sp

def ff(*args):
    sp.run(['ffmpeg','-nostdin','-v','error','-xerror','-n',*args],check=True)

def probe(path):
    return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams',
               '-of','json',str(path)]))['streams']

def scan(path):
    dest=path.with_suffix('.frames.csv')
    pts=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0',
        '-show_frames','-show_entries','frame=best_effort_timestamp_time',
        '-of','json',str(path)]))['frames']
    n=36*64
    with dest.open('x',newline='') as f:
        w=csv.writer(f)
        w.writerow(['frame','time_s','luma','mean_pixel_change'])
        with sp.Popen(['ffmpeg','-nostdin','-v','error','-xerror','-i',str(path),
              '-map','0:v:0','-vf','scale=36:64,format=gray','-fps_mode','passthrough',
              '-f','rawvideo','pipe:1'],stdout=sp.PIPE) as p:
            last=None
            for i,t in enumerate(pts):
                frame=p.stdout.read(n)
                if len(frame)!=n:
                    raise ValueError('Incomplete decode at frame '+str(i))
                delta=sum(abs(a-b) for a,b in zip(frame,last))/n if last else 0
                w.writerow([i,t['best_effort_timestamp_time'],round(sum(frame)/n,3),round(delta,3)])
                last=frame
            if p.stdout.read() or p.wait():
                raise ValueError('Frame and timestamp counts differ')
    print(dest,len(pts),'frames')

def captions(src,out,tempo,duration):
    def clock(n):
        return f'{n//3600000:02}:{n//60000%60:02}:{n//1000%60:02},{n%1000:03}'
    def ms(stamp):
        h,m,s,sub=map(int,re.split('[:,.]',stamp))
        return round((((h*60+m)*60+s)*1000+sub)/tempo)
    cues=[]
    prev=0
    for i,block in enumerate(re.split(r'\n\s*\n',src.read_text(encoding='utf-8-sig').strip()),1):
        _,interval,word=block.split('\n',2)
        a,b=map(ms,interval.split(' --> '))
        if not (prev<=a<b<=round(duration*1000)):
            raise ValueError(f'Check timing at cue {i}')
        prev=b
        cues.append(f'{i}\n{clock(a)} --> {clock(b)}\n{word.strip()}\n\n')
    with out.open('x',encoding='utf8') as file:
        file.writelines(cues)
    print(len(cues),'captions')

def finish(speed,gain,tail,prepared):
    video=next(x for x in probe('picture.mp4') if x['codec_type']=='video')
    if (video['width'],video['height'],video['avg_frame_rate'])!=(1080,1920,'60/1'):
        raise ValueError('Render picture.mp4 at 1080x1920, 60 fps on the final clock')
    dur=float(video['duration'])
    if not (0.5<=speed<=2 and 0<=gain<=1 and 0<=tail<dur):
        raise ValueError('Check tempo, music gain or tail length')
    if float(probe('voice.wav')[0]['duration'])/speed>dur+.04:
        raise ValueError('Voice would be truncated. Recheck the picture length')
    cmd=['-i','picture.mp4']
    graph=[]
    tracks=[]
    for name,level in [('voice',1),('effects',1),('music',gain)]:
        path=Path(name+'.wav')
        if not path.is_file() or level==0:
            continue
        k=len(tracks)+1
        cmd+=['-i',str(path)]
        fade=''
        if name=='music' and not prepared:
            end=min(dur-tail,float(probe(path)[0]['duration'])/speed)
            length=min(end,3.3)
            fade=f',afade=t=out:st={end-length}:d={length}'
        graph.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atempo={speed},'
                     f'volume={level}{fade},apad,atrim=duration={dur}[a{k}]')
        tracks.append(f'[a{k}]')
    graph.append(''.join(tracks)+f'amix=inputs={len(tracks)}:normalize=0,'
                 'alimiter=limit=0.82:level=false:latency=1[mix]')
    v=['-c:v','copy']
    if Path('words.srt').is_file():
        captions(Path('words.srt'),Path('final.srt'),speed,dur)
        style='FontName=Poppins ExtraBold,FontSize=15,Bold=1,Outline=1.35,Shadow=1,Alignment=2,MarginV=61,PrimaryColour=&H0004FFE4,OutlineColour=&H00080808'
        v=['-vf',"subtitles=final.srt:fontsdir=.:force_style='"+style+"'",
           '-c:v','libx264','-crf','16','-pix_fmt','yuv420p']
    ff(*cmd,'-filter_complex',';'.join(graph),'-map','0:v:0','-map','[mix]',*v,
       '-c:a','aac','-b:a','256k','-movflags','+faststart','final.mp4')
    ff('-i','final.mp4','-vf','scale=720:1280:flags=lanczos','-c:v','libx264',
       '-crf','23','-preset','veryfast','-c:a','aac','-b:a','160k','-movflags','+faststart','review.mp4')
    for fn in ['final.mp4','review.mp4']:
        ff('-i',fn,'-map','0','-f','null','-')
        v,a=probe(fn)
        if abs(float(v['duration'])-float(a['duration']))>1/60 or v['nb_frames']!=video['nb_frames']:
            raise ValueError('Check A/V sync for '+fn)
        print(fn,v['nb_frames'],'frames at',v['avg_frame_rate'],'fps',a['sample_rate'],'Hz')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['scan','finish'])
    p.add_argument('source',type=Path,nargs='?')
    p.add_argument('--tempo',type=float,default=1)
    p.add_argument('--music',type=float,default=.2)
    p.add_argument('--tail',type=float,default=0)
    p.add_argument('--prepared',action='store_true',help='Use final-clock stems with existing music level and fade')
    a=p.parse_args()
    if a.mode=='scan':
        if not a.source:
            p.error('Provide a reference MP4')
        scan(a.source.resolve())
    else:
        if a.prepared:
            finish(1,1,0,True)
        else:
            finish(a.tempo,a.music,a.tail,False)
```

### File / requirements.txt
```text
numpy>=1.26
scipy>=1.12
Pillow>=10
moderngl>=5.9
glcontext>=2.5
```

### File / engine.py
```python
"""The Thirteenth Carriage. Y up, right handed. All meshes generated here."""
import os,sys,random,subprocess as sp,collections,json,bisect,time

import numpy as np, moderngl as gl
from math import sin,cos,pi,tan,sqrt,atan2,exp
from functools import lru_cache
from contextlib import contextmanager
from PIL import Image,ImageFont,ImageDraw,ImageFilter
V=lambda *a:np.array(a,'f')
def unit(v):return v/(np.linalg.norm(v)+1.e-9)
def lim(f):return max(0.,min(1.,f))
def smooth(t):
 t=lim(t);return t*t*(3-2*t)
def mix(a,b,t):return np.array(a)*(1-t)+np.array(b)*t
def view(eye,at):
 z=unit(np.array(eye)-at);x=unit(np.cross((0.,1.,0.),z));y=np.cross(z,x)
 q=np.eye(4);q[:3,:3]=[x,y,z];q[:3,3]=-q[:3,:3]@eye
 return q
@lru_cache(1024)
def rot(ay=0,ax=0,az=0):
 a,b,c,d,e,f=cos(ay),sin(ay),cos(ax),sin(ax),cos(az),sin(az)
 return V((a*e+b*d*f,-a*f+b*d*e,b*c),(c*f,c*e,-d),(-b*e+a*d*f,b*f+a*d*e,a*c))
@lru_cache(None)
def color(h):
 if type(h)!=str:return h
 return tuple(i/255 for i in bytes.fromhex(h))
class Batch:
 def __init__(self):
  self.data=collections.defaultdict(list);self.o=V(0,0,0);self.r=rot();self.s=1
 @contextmanager
 def pose(self,x=0,y=0,z=0,yaw=0,ax=0,az=0,scale=1):
  a,b,c=self.o,self.r,self.s
  self.o=a+b@V(x*c,y*c,z*c);self.r=b@rot(yaw,ax,az);self.s*=scale
  try:yield
  finally:self.o,self.r,self.s=a,b,c
 def put(self,k,x,y,z,w,h,d,col,glow=0,yaw=0,ax=0,az=0):
  r,s=self.r,self.s;p=self.o+r@V(x*s,y*s,z*s)
  if yaw or ax or az:r=r@rot(yaw,ax,az)
  self.data[k].append((*p,w*s,h*s,d*s,*r[:,0],*r[:,1],*r[:,2],*color(col),glow))
 def b(self,*a,**kw):self.put('box',*a,**kw)
 def q(self,*a,**kw):self.put('cube',*a,**kw)
 def ball(self,*a,**kw):self.put('ball',*a,**kw)
 def cyl(self,*a,**kw):self.put('cyl',*a,**kw)
 def cone(self,*a,**kw):self.put('cone',*a,**kw)
 def star(self,*a,**kw):self.put('star',*a,**kw)
 def freeze(self):return {k:np.asarray(v,'f') for k,v in self.data.items() if len(v)}
def mesh(k):
 rows=[]
 def tri(a,b,c,ns=None):
  if ns is None:ns=[unit(np.cross(b-a,c-a))]*3
  rows.extend([(*q,*n)for q,n in zip([a,b,c],ns)])
 def quad(a,b,c,d):tri(a,b,c);tri(a,c,d)
 if k in ['box','cube']:
  # Edge bevels represented by face-offset directions in the vertex shader
  for i in range(3):
   for sign in (-1,1):
    n=np.eye(3)[i]*sign;u=np.roll(n,1);v=np.roll(n,2)
    for a,b in [(1,1),(-1,1),(-1,-1),(1,1),(-1,-1),(1,-1)]:rows.append((*((n+u*a+v*b)*.5),*n))
    if k=='cube':continue
    for j in (-1,1):
     for f,g in [(1,n),(-1,n),(-1,j*u),(1,n),(-1,j*u),(1,j*u)]:rows.append((*((n+j*u+f*v)*.5),*g))
  if k=='box':
   for i in (-1,1):
    for j in (-1,1):
     for l in (-1,1):
      for n in np.diag([i,j,l]):rows.append((i*.5,j*.5,l*.5,*n))
 if k in ['cyl','cone','ball','star']:
  N={'star':10,'ball':12,'cyl':18,'cone':9}[k]
  for i in range(N):
   a=i*pi*2/N;b=(i+1)*pi*2/N
   if k=='star':
    def point(j,t):
     r=.5 if j%2==0 else .221
     return V(sin(t)*r,cos(t)*r,0)
    u=point(i,a);v=point(i+1,b);z=V(0,0,.5)
    tri(z,u+z,v+z);tri(-z,u-z,v-z);quad(u+z,u-z,v-z,v+z)
   if k=='ball':
    def sph(t,h):return V(cos(t)*cos(h),sin(h),sin(t)*cos(h))*.5
    for j in range(-4,4):
     u=j*pi/8;v=u+pi/8
     p=[sph(a,u),sph(a,v),sph(b,v),sph(b,u)]
     for idx in [(0,1,2),(0,2,3)]:
      ps=[p[r] for r in idx];n=unit(sum(ps));tri(*ps,[unit(n+.75*g) for g in ps])
   if k in ['cyl','cone']:
    y=V(0,.5,0);u=V(cos(a),0,sin(a))*.5;v=V(cos(b),0,sin(b))*.5
    tri(-y,u-y,v-y)
    if k=='cone':tri(u-y,y,v-y)
    else:quad(u-y,u+y,v+y,v-y);tri(y,v+y,u+y)
 if k=='peak':
  def hill(i,j):
   u=i*pi/11;v=j/9
   r=(1-v)*(.48+.07*cos(5*u)+.069*sin(8*u+.7)+.043*cos(13*u+3*v))
   return V(r*cos(u)+.138*v,v-.5+.12*sin(7*u+v)*sin(pi*v),r*sin(u)+.088*v)
  for i in range(22):
   for j in range(9):
    quad(hill(i,j),hill(i,j+1),hill(i+1,j+1),hill(i+1,j))
 return np.array(rows,'f')
vs=r'''#version 330
in vec3 in_p,in_n,ori,sz,X,Y,Z;
in vec4 tint;
uniform mat4 vp, sunVP;
uniform int bevel;
out vec3 wp,N,coord,lc;flat out vec3 dims;
out vec4 cc;
void main(){
 mat3 R=mat3(X,Y,Z);
 float b=bevel==1?min(.039,.084*min(sz.x,min(sz.y,sz.z))):0.;
 wp=ori+R*(in_p*(sz-2.*b)+b*in_n);
 N=R*in_n;cc=tint;coord=in_p;dims=sz;
 lc=(sunVP*vec4(wp,1.)).xyz*.5+.5;
 gl_Position=vp*vec4(wp,1.);
}'''
fs=r'''#version 330
in vec3 wp,N,coord,lc;flat in vec3 dims;
in vec4 cc;
uniform vec3 eye,key,amb,sun,L0,C0,L1,C1,L2,C2,fog;
uniform float mist;
uniform sampler2DShadow shadowTex;
out vec4 px;
float hash(vec3 p){p=fract(p*.1031);p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
float fleck3(vec3 p){
 vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 vec2 a=vec2(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x));
 i.z+=1.;
 vec2 b=vec2(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x));
 return mix(mix(a.x,a.y,f.y),mix(b.x,b.y,f.y),f.z);
}
vec3 lamp(vec3 pos,vec3 col,vec3 n){
 vec3 l=pos-wp;
 float r2=dot(l,l)+.14;
 return col*(.18+.82*max(0.,dot(normalize(l),n)))/(1.+.48*r2);
}
void main(){
 vec3 n=normalize(N),v=eye-wp;
 float dist=length(v);
 v/=dist;
 if(dot(n,v)<-.005)n=-n;
 float nd=max(dot(n,sun),0.);
 float shadow=1.;
 if(max(abs(lc.x-.5),abs(lc.y-.5))<.499 && lc.z<1.){
  vec3 c=lc-vec3(0,0,.00024+.00048*(1.-nd));vec2 e=vec2(.00042,0.);
  shadow=.25*(texture(shadowTex,c+e.xxy)+texture(shadowTex,c-e.xxy)+texture(shadowTex,c+e.xyy)+texture(shadowTex,c-e.xyy));
 }
 vec3 lights=amb*(.83+.17*n.y)+key*nd*(.13+.87*shadow);
 lights+=lamp(L0,C0,n)+lamp(L1,C1,n)+lamp(L2,C2,n);
 vec3 base=cc.rgb;
 vec3 p=coord*dims;
 float grain=fleck3(p*63.)-.5;
 if(cc.w<-.8){
   if(cc.w< -2.5){
    float cap=smoothstep(.207,.239,coord.y+.092*fleck3(wp*.37));
    base=mix(base,vec3(.83,.925,1.),cap);
   }else if(cc.w< -1.5){
    float twig=fleck3(wp*2.4)*.63+fleck3(wp*7.)*.37;
    base*=.64+.67*smoothstep(.20,.74,twig)+.15*grain;
   }else{
    float g=fleck3(p*(dims.x>dims.y?vec3(2.,32.,24.):vec3(25.,1.7,24.)));
    base*=.82+.31*g+.11*grain;
   }
 }else if(cc.w<.2){
   base*=.983+.108*grain+.056*(fleck3(p*12.)-.5);
 }
 vec3 col=base*lights;
 float fres=pow(1.-max(dot(n,v),0.),4.);
 col+=fres*vec3(.051,.083,.13)*(.36+.65*max(0.,n.y));
 col+=.081*normalize(lights+.01)*max(0.,dot(normalize(vec3(-.85,.52,-.33)),n))*shadow;
 
 float rim=pow(1.-clamp(dot(n,v),0.,1.),3.);
 col+=rim*(.035+max(n.y,0.)*.115)*vec3(.45,.82,1.)+.11*key*pow(max(0.,dot(n,normalize(sun+v))),24.)*shadow;
 col=mix(col,base*(1.+max(0.,cc.w-1.)*.45),clamp(cc.w,0.,1.));
 col=clamp(col,0.,1.9);
 col=min(col,vec3(.77))+(.26-.26*exp(-3.84*max(col-.77,vec3(0.))));
 col=mix(col,fog,1.-exp(-mist*dist));
 px=vec4(col,max(0.,cc.w-.90));
}'''
quadvs='''#version 330
out vec2 uv;
void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,0,1);}'''
skyfs='''#version 330
in vec2 uv;
out vec4 px;
uniform mat4 inv;
uniform vec3 eye,fog;
uniform float day,t;
float h(vec2 v){vec3 p=fract(v.xyx*vec3(.1031,.1030,.0973));p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
float noise(vec2 v){vec2 f=fract(v),b=floor(v);f=f*f*(3.-2.*f);return mix(mix(h(b),h(b+vec2(1,0)),f.x),mix(h(b+vec2(0,1)),h(b+1.),f.x),f.y);}
void main(){
 vec4 w=inv*vec4(uv*2.-1.,1.,1.);vec3 d=normalize(w.xyz/w.w-eye);
 float e=clamp(d.y,0.,1.);
 vec3 c=mix(fog,mix(vec3(.008,.018,.131),vec3(.06,.51,.98),day),1.-exp(-e*6.4));
 vec2 s=vec2(atan(d.x,-d.z),asin(d.y));
 vec2 g=s*73.;float k=h(floor(g));
 float st=smoothstep(.091,.0,length(fract(g)-.17-.64*vec2(k,h(floor(g)+34.))))*step(.855,k)*(.7+.28*sin(k*422.+t*2.));
 c+=st*(1.-day)*smoothstep(0.,.23,e);
 float f=noise(s*5.+t*.006)*.56+noise(s*13.+t*.01)*.28+noise(s*33.)*.16;
 c+=smoothstep(.43,.84,f)*mix(vec3(.055,.064,.125),vec3(.45,.30,.17),day)*smoothstep(.01,.21,e)*(1.-smoothstep(.76,.998,e));
 float r=length(d-normalize(vec3(-.43,.301,-1.)));
 c+=vec3(.65,.84,1.)*(1.-smoothstep(.034,.036,r)+.31*exp(-9.*r)+.25*exp(-26.*r));
 px=vec4(c,0.);
}'''
postfs=r'''#version 330
in vec2 uv;
uniform sampler2D pic,caption,Zbuf;
uniform vec2 csize;
uniform float fade,flash;
out vec4 px;
void main(){
 vec2 u=vec2(uv.x,1.-uv.y),p=1./vec2(textureSize(pic,0));
 vec3 c=textureLod(pic,u,0).rgb;
 vec3 n=textureLod(pic,u+vec2(0,p.y),0).rgb,s=textureLod(pic,u-vec2(0,p.y),0).rgb;
 vec3 w=textureLod(pic,u-vec2(p.x,0),0).rgb,e=textureLod(pic,u+vec2(p.x,0),0).rgb;
 vec3 l=vec3(.27,.59,.14);
 vec2 gd=vec2(dot(n-s,l),dot(w-e,l));
 if(length(gd)>.10){
  vec2 q=normalize(gd)*p*.55;
  c=mix(c,.5*(textureLod(pic,u+q,0).rgb+textureLod(pic,u-q,0).rgb),.62);
 }
 float fd=textureLod(Zbuf,u,0).r;
 if(fd<.99985){
  float z=.05/(1.000225-fd),occ=0.;
  vec2 ray=vec2(.75,.66);
  for(int i=0;i<12;i++){
   vec2 offset=ray*vec2(1.778,1.)*(float(i)+2.)*.0045;
   float l=textureLod(Zbuf,u+offset,0).r;
   float r=textureLod(Zbuf,u-offset,0).r;
   float dl=(fd-l)/(1.000225-l),dr=(fd-r)/(1.000225-r);
   float ww=float(i+2)*.0045;
   float o=(dl/max(ww,abs(dl)))*(1.-smoothstep(.014,.115,abs(dl)))+(dr/max(ww,abs(dr)))*(1.-smoothstep(.014,.115,abs(dr)));
   occ+=max(0.,o);
   ray=mat2(-.739,.674,-.674,-.739)*ray;
  }
  c*=1.-min(.36,.048*occ);
 }
 vec4 a=textureLod(pic,u,3.5),b=textureLod(pic,u,5.5);
 c+=a.rgb*a.a*.41+b.a*b.rgb*.48;
 c+=max(a.rgb-.82,0.)*.23;
 c*=1.04-.36*dot(uv-.5,uv-.5);
 c=mix(vec3(dot(l,c)),c,1.143);
 c=c*1.119-.046;
 c+=vec3(.007,.014,.042)*exp(-6.*c);
 c=clamp(c*fade+flash*vec3(.72,.89,1.),0.,1.);
 if(csize.y>.001){
 vec2 tc=(uv-vec2(.5,.740))/csize+.5;
 if(max(abs(tc.x-.5),abs(tc.y-.5))<.499){
 vec4 word=textureLod(caption,tc,log2(float(textureSize(caption,0).x)*p.x/csize.x));c=mix(c,word.rgb,word.a);}
 }
 px=vec4(c,1.);
}'''
def writeM(p,k,m):p[k].write(np.ascontiguousarray(m.T,'f').tobytes())
class Engine:
 def __init__(self,width):
  self.W=width;self.H=width*16//9
  try: self.ctx=c=gl.create_standalone_context(require=330)
  except Exception: self.ctx=c=gl.create_standalone_context(require=330,backend='egl')
  self.p=c.program(vertex_shader=vs,fragment_shader=fs)
  self.sh=c.program(vertex_shader=vs,fragment_shader='#version 330\nvoid main(){}')
  self.sky=c.program(vertex_shader=quadvs,fragment_shader=skyfs)
  self.post=c.program(vertex_shader=quadvs,fragment_shader=postfs)
  self.skyva=c.vertex_array(self.sky,[]);self.postva=c.vertex_array(self.post,[])
  self.vs={};self.vbs={}
  for k in ['cube','box','ball','star','cyl','cone','peak']:
   v=c.buffer(mesh(k));ib=self.vbs[k]=c.buffer(reserve=76*50000,dynamic=True)
   self.vs[k]=[c.vertex_array(p,[(v,'3f 3f','in_p','in_n'),(ib,'3f 3f 3f 3f 3f 4f /i','ori','sz','X','Y','Z','tint')],skip_errors=True)for p in [self.p,self.sh]]
  size=(self.W,self.H);self.pic=c.texture(size,4,dtype='f1');self.depth=c.depth_texture(size);self.depth.compare_func="";self.depth.repeat_x=self.depth.repeat_y=False
  self.scene=c.framebuffer([self.pic],self.depth);self.result=c.simple_framebuffer(size,components=4)
  self.shadow=c.depth_texture((1536,1536));self.shadow.repeat_x=self.shadow.repeat_y=False;self.sf=c.framebuffer(depth_attachment=self.shadow)
  self.p['shadowTex'].value=1;self.post['Zbuf'].value=3;self.post['pic'].value=0;self.post['caption'].value=2
  self.word=None;self.ctex=None
 def title(self,w):
  if not w:return
  if self.word==w:return
  self.word=w
  for family in ['Poppins-ExtraBold.ttf','arialbd.ttf','DejaVuSans-Bold.ttf','/System/Library/Fonts/Supplemental/Arial Bold.ttf']:
   try:
    f=ImageFont.truetype(family,108)
    break
   except OSError: pass
  else: raise OSError('Supply Poppins-ExtraBold.ttf or use --clean')
  x,y,r,b=f.getbbox(w);im=Image.new('RGBA',(r-x+80,b-y+80))
  d=ImageDraw.Draw(im)
  d.text((40-x,47-y),w,font=f,fill='black',stroke_width=14,stroke_fill='black')
  im=im.filter(ImageFilter.GaussianBlur(6));d=ImageDraw.Draw(im)
  d.text((40-x,38-y),w,font=f,fill='#E4FF04',stroke_width=10,stroke_fill='#080808')
  if self.ctex:self.ctex.release()
  self.ctex=self.ctx.texture(im.size,4,im.tobytes());self.ctex.build_mipmaps();self.ctex.use(2)
 def render(self,fixed,dy,cam,style,t,word,scale,fade=1,flash=0):
  c=self.ctx;p=self.p
  counts={}
  for k in sorted(set(fixed)|set(dy)):
   offset=0
   if k in fixed:
    a=fixed[k];self.vbs[k].write(a);offset=a.nbytes
   if k in dy:
    a=dy[k];self.vbs[k].write(a,offset=offset);offset+=a.nbytes
   counts[k]=offset//76
  eye,at,fov=cam;eye=np.array(eye);at=np.array(at)
  f=1/tan(fov*pi/360)
  bank=style.get('bank',0.)*pi/180
  M=np.eye(4);M[:3,:3]=rot(0,0,bank)
  vp=V((f*16/9,0,0,0),(0,f,0,0),(0,0,-1.00045,-.10002),(0,0,-1,0))@M@view(eye,at)
  sun=unit(np.array(style['sun']))
  rad=style['rad'];center=np.array(style.get('center',at))
  sm=np.diag([1/rad,1/rad,-1/100,1.]);sm[2,3]=-1
  sv=sm@view(center+sun*100,center)
  self.sf.use();self.sf.clear(depth=1)
  c.enable(gl.DEPTH_TEST);writeM(self.sh,'vp',sv)
  c.polygon_offset=(1.,1.)
  for k,n in counts.items():
   self.sh['bevel'].value=int(k=='box');self.vs[k][1].render(instances=n)
  c.polygon_offset=(0,0);self.shadow.use(1)
  self.scene.use();self.scene.clear(depth=1)
  c.disable(gl.DEPTH_TEST)
  writeM(self.sky,'inv',np.linalg.inv(vp));self.sky['eye'].value=tuple(eye)
  self.sky['t'].value=t;self.sky['day'].value=style['day'];self.sky['fog'].value=style['fog'];self.skyva.render(vertices=3)
  writeM(p,'vp',vp);writeM(p,'sunVP',sv);p['eye'].value=tuple(eye);p['sun'].value=tuple(sun)
  for k in ['amb','key','mist','fog','L0','L1','L2','C0','C1','C2']:p[k].value=style.get(k,(0.,0.,0.))
  c.enable(gl.DEPTH_TEST)
  for k,n in counts.items():p['bevel'].value=int(k=='box');self.vs[k][0].render(instances=n)
  self.result.use();c.disable(gl.DEPTH_TEST);self.pic.build_mipmaps(max_level=6);self.pic.use(0);self.depth.use(3)
  self.title(word)
  if not word:size=(0.,0.)
  else:
   w,h=self.ctex.size;sc=min(scale,950/w);size=(w/1080*sc,h/1920*sc)
  self.post['csize'].value=size;self.post['fade'].value=fade;self.post['flash'].value=flash
  self.postva.render(vertices=3)
  return self.result.read(components=4)
```

### File / cast.py
```python
from engine import *
ink='141725';dark='2c1113';white='ffefd9';gold='ffb720';brass='b86b29';red='cb1223';blue='174bcc'
def person(d,x,y,z,who,t,yaw=0,walk=0,arm=0,other=0,look=0,nod=0,mood=0,talk=0,sit=False,prop='',reach=0,turn=0,jump=0,lean=0,steady=False):
 girl=who=='jun';kid=who=='kid';mom=who=='mom';teen=who=='max'
 s=.82 if kid else .84 if girl else 1.04 if mom else 1.
 skin='ffbf94';hair='572413' if girl else '4e2114' if mom else '42150b'
 coat='cc0735' if girl else '51b4aa' if mom else '3684e5' if kid else '123dd3'
 pants='542718' if girl else '192349'
 shoe='ffbc14' if girl else '2a1823' if mom else 'd70c16'
 phase=sin(t*10.9)
 bob=abs(phase)*.06*walk+(.0 if steady else .008*sin(t*3.9))
 b=d.b;q=d.q;ba=d.ball;cy=d.cyl
 with d.pose(x,y+bob*s,z,yaw,scale=s):
  for side in (-1,1):
   with d.pose(side*.211,.90,0,ax=(-1.48 if sit else side*(.682*phase*walk+1.03*jump))):
    b(0,-.347,0,.405,.715,.46,pants)
    b(0,-.63,0,.411,.126,.471,'3d221b' if girl else '111933')
    b(0,-.762,.055,.409,.212,.586,shoe)
    b(0,-.865,.055,.418,.09,.603,white if kid or teen else '53261a' if girl else ink)
    b(0,-.694,.289,.376,.109,.188,shoe)
    if teen or kid:
     for k in range(2):q(0,-.621-.018*k,.26+.076*k,.249,.022,.061,white)
    if girl:b(0,-.638,.004,.435,.074,.487,'ffae08')
  with d.pose(0,.90,0,ax=.099*walk+lean,az=.018*cos(t*4.2) if not steady else 0):
   b(0,.40,0,.844,.859,.482,coat)
   if girl or kid:
    b(0,.441,0,.85,.184,.491,'fff0d6' if girl else 'f1f4ff')
    b(0,.001,0,.858,.102,.501,'99072b' if girl else '2860c3')
    if girl:
     for k in range(14):q((k-6.5)*.061,.001,.25,.024,.092,.009,'bd103a')
     cy(0,.829,0,.57,.117,.53,'ad0e2b')
    else:d.star(.247,.612,.262,.211,.211,.039,gold,.22,az=.11)
   if mom:
    b(0,.266,.25,.669,.679,.044,'ffe8b5')
    b(0,.125,0,.901,.102,.611,'ffdfa3')
    b(0,-.079,.284,.881,.569,.043,'ffeaba')
    b(0,-.046,.314,.392,.225,.041,'ffda92')
    for sg in [-1,1]:b(.26*sg,.637,0,.098,.439,.519,'ffedc5',az=-sg*.124)
   if teen:
    b(0,.387,.252,.211,.806,.026,white)
    b(0,.793,-.145,.716,.164,.39,'102d92')
    b(0,.371,-.366,.727,.862,.31,'763519');b(0,.528,-.547,.701,.349,.115,'91411e')
    b(0,.319,-.613,.13,.139,.07,'ffc03b',.23)
    b(0,.843,-.405,.233,.055,.069,'763519')
    for sg in [-1,1]:
     b(sg*.307,.605,0,.091,.471,.57,'854120')
     b(sg*.116,.387,.273,.029,.8,.02,ink)
     b(sg*.119,.751,.293,.042,.092,.018,'c3bfbc')
     b(.255*sg,.163,.253,.042,.203,.024,white,az=sg*.549)
     b(.27*sg,.034,.25,.291,.048,.026,white)
    d.star(.216,.553,.296,.198,.198,.038,gold,.35,az=.089)
   for side in (-1,1):
    lift=(arm if side==-1 else other)+(phase*side*.599*walk if prop!='cake' else 0)+jump*side*.77
    with d.pose(.591*side,.705,0,ax=-lift,az=side*(.103-reach)):
     b(0,-.132 if kid else -.199,0,.326,.463 if kid else .669,.451,coat)
     if kid:b(0,-.306,0,.34,.046,.459,'2264c9')
     if girl:
      b(0,-.494,0,.342,.105,.466,'940323')
      for j in range(7):q(.047*(j-3),-.493,.236,.015,.093,.012,'cd1438')
     if teen:
      for h in [-.403,-.501]:b(0,h,0,.337,.055,.469,white)
     if mom:b(0,-.478,0,.34,.125,.463,'369687')
     b(0,-.593 if kid else -.679,0,.317,.51 if kid else .314,.423,skin)
     if side==1 and prop=='light':
      cy(0,-.79,0,.183,.7,.183,ink);cy(0,-1.049,0,.284,.219,.284,'ad6630');cy(0,-1.171,0,.245,.052,.245,'ffec9e',2.48)
     if prop=='cake':
      with d.pose(0,-.849,.251,ax=lift):
       cy(0,0,0,.647,.047,.647,white)
       for j,col in enumerate(['e99437','fff4bf','e99437','ffe7c9']):b(0,.065+.066*j,0,.283,.07,.343,col)
       ba(.033,.324,.024,.109,.109,.109,red)
   cy(0,.872,0,.393,.235,.391,skin)
   with d.pose(0,1.273,0,look+.034*sin(t*2.137),nod+.021*cos(t*3.4),turn):
    b(0,0,0,.799,.744,.738,skin)
    b(0,.314,-.035,.846,.25,.821,hair)
    b(0,.044,-.321,.841,.587,.24,hair)
    for sg in [-1,1]:
     b(sg*.387,.133,-.069,.101,.386,.644,hair)
     b(sg*.403,.067,.217,.052,.274,.064,hair)
     if girl:
      for j in range(4):b(sg*(.417+.017*j),-.021,.257-.188*j,.161,.714,.213,['732d14','562415','7b3215','481b0d'][j],az=sg*(.149+.027*j))
     if mom:
      b(sg*.236,.312,.289,.466,.184,.335,hair,az=-sg*.489)
      b(sg*.302,.237,-.136,.376,.521,.784,hair,az=sg*.34)
    if girl:
     for k in range(5):b(-.288+.145*k,.257+.045*sin(k*3),.359,.149,.162,.146,'73290d',az=.105*(k-2))
     ba(0,.411,-.047,1.146,.65,1.123,'ffb609')
     for k in range(32):
      u=k*pi/16
      with d.pose(yaw=u):
       b(0,.364,.539,.111,.19,.083,'ffb806' if k%2==0 else 'ffa700',ax=-.15)
       b(0,.544,.459,.099,.245,.101,'ffaf09',ax=-.55)
     ba(0,.771,-.047,.318,.313,.314,'fff7e8')
     for j in range(9):b(.119*cos(j*2.4),.77+.09*cos(j*1.43),-.042+.119*sin(j*2.4),.128,.128,.111,white,yaw=j*.78,ax=.15*j)
    elif mom:
     ba(0,.522,-.228,.537,.433,.502,hair)
     for k in range(6):b(.164*sin(k*1.051),.493,-.215+.163*cos(k*1.051),.199,.356,.201,'622515',yaw=k*.81)
    else:
     for i in range(5):
      a=i-2
      b(.185*a,.288+.052*cos(1.52*i),.351,.214,.184+.034*cos(i),.251,'571b09' if i%2 else '441409',ax=.323,az=.175*sin(i*2))
      b(.173*a,.456+.075*sin(i*1.75),.042,.21,.222,.631,'5a210f' if i%2 else '481505',ax=-.29,az=.493)
      b(.168*a,.368+.055*cos(i),-.269,.228,.249,.363,'381508',ax=.44,az=.37)
     for sg in [-1,1]:
      for j in range(3):b(sg*.411,.156+.071*j,.059-.162*j,.199,.225,.23,hair,az=.414,ax=.283)
    blink=abs(sin(t*1.145+(1.6 if girl else .2 if kid else 2.4)))<.05
    for sg in (-1,1):
     ex=.117*sg;ey=.011
     if blink:b(ex,ey,.376,.09,.012,.013,dark)
     else:
      ba(ex,ey,.374,.067,.119,.018,'10090a')
      ba(ex-.011,ey+.023,.384,.019,.024,.008,'fffff9',.91)
     b(ex,.116+.016*abs(mood)+(.037 if mom and sg<0 else 0),.376,.118,.028,.022,'2c0f09',az=(-.045-.209*mood)*sg)
    if mood>1.4 or talk>.11:
     h=.088+talk*.066
     ba(0,-.144,.375,.087+.031*talk,h,.024,'301014')
     ba(0,-.144-h*.28,.387,.052+talk*.022,h*.276,.006,'f56571')
    else:
     for sg in [-1,1]:b(.027*sg,-.143,.377,.067,.016,.018,dark,az=sg*(.349 if mood<0 else -.299 if mood>.39 else .015))
```

### File / valley.py
```python
from cast import *
def peak(d,x,y,z,w,h,c):
 d.put('peak',x,y,z,w,h,w,c,-3)
def tree(d,x,y,z,h,night=True):
 c='138563' if night else '5bbd19'
 d.q(x,y+h*.33,z,h*.074,h*.69,h*.079,'56301d',-1)
 d.ball(x,y+h*.76,z,h*.649,.674*h,.634*h,c,-2)
 d.ball(x-h*.166,y+h*.697,z+h*.095,h*.427,.464*h,.43*h,'207143' if night else '40a819',-2)
def garden(d,x,y,z):
 for i in range(7):
  d.q(x+.33*i,y+.304,z,.139,.604,.078,white)
 for j in [.164,.423]:d.q(x+.99,y+j,z,2.07,.077,.097,white)
def house(d,x,y,z,s,c,roof,night=True,full=False):
 from world import digits
 if full:roof='084ad3';c='ffeed5'
 with d.pose(x,y,z,scale=s):
  q=d.q;b=d.b
  frame='492314';tile='93091e' if roof[0] in 'cde' else '06347d'
  q(0,1.79,0,4,3.58,3.5,c)
  for k in range(11):
   q(0,3.6+.145*k,0,3.98-.36*k,.157,3.488,c)
  q(0,3.649,1.767,.143,2.919,.13,frame,-1)
  for sg in [-1,1]:
   q(1.093*sg,4.41,0,2.813,.173,4.111,roof,az=-sg*.68)
   q(1.093*sg,4.39,2.068,2.814,.148,.058,frame,az=-sg*.68)
   q(sg*1.947,1.776,1.778,.134,3.607,.124,frame,-1)
   q(sg*2.012,1.794,-1.632,.095,3.603,.168,frame,-1)
   q(sg*2.012,1.77,0,.094,.14,3.53,frame,-1)
   q(sg*.595,2.36,1.796,.097,1.427,.118,frame,-1,az=-sg*.765)
   for j in range(1,5):
    u=.434*j;q(sg*u,5.424-u*.806,0,.026,.034,4.124,tile)
   if full:
    for j in range(1,6):q(1.093*sg,4.495,-2.12+j*.708,2.821,.033,.02,tile,az=-sg*.68)
  q(1.41,4.584,-.465,.431,1.54,.529,'a03621');q(1.41,5.362,-.465,.535,.191,.643,frame)
  for h in [.125,1.817,3.526]:
   q(0,h,1.80,4.156,.139,.174,frame,-1)
  q(0,.824,1.814,.847,1.619,.129,frame,-1)
  q(0,.821,1.905,.721,1.505,.109,'7a4025',-1)
  for j in [-1,1]:
   for h in [.956,2.69]:
    col='ffae44' if night else '2982c9';u=j*1.211
    q(u,h,1.82,.826,.984,.089,frame)
    q(u,h,1.874,.727,.872,.05,col,1.39 if night else .13)
    q(u,h,1.914,.046,.903,.034,frame);q(u,h,1.915,.735,.042,.036,frame)
    q(j*2.017,h,0,.061,.843,.817,col,1.332 if night else .174)
    q(j*2.046,h,0,.079,.884,.077,frame)
    for k in [-1,1]:q(u+.509*k,h,1.884,.196,.976,.079,'d4111a')
    if full or s>1.20:
     q(u,h-.542,1.976,1.009,.171,.312,frame,-1)
     for l in range(6):
      d.ball(u-.414+l*.169,h-.409,2.045,.213,.211,.218,'289215',-2)
      d.ball(u-.41+l*.169,h-.378+.06*sin(8*l),2.119,.135,.138,.122,('ff111c' if l%2 else 'ffb816'),.24)
  if full:
   q(0,.136,2.123,1.317,.239,.681,'ddc2aa')
   d.ball(.214,.821,1.979,.107,.103,.103,gold)
   b(0,1.93,1.918,.995,.536,.112,gold,.26);q(0,1.93,1.985,.949,.488,.03,'4c2111')
   digits(d,0,1.93,2.022,'14',.339,'ffcc62',1.29)
   for j in [-1,1]:
    b(j*.574,1.401,1.959,.125,.363,.192,'ffb329',2.13)
    garden(d,j*2.123-1.,0,2.69)
   q(0,2.196,2.057,3.12,.086,.552,frame)
   for j in range(16):q(-1.43+j*.19,2.435,2.314,.045,.42,.046,frame)
   q(0,2.642,2.319,3.119,.055,.097,frame)
def tower(d,x,z):
 q=d.q
 with d.pose(x,0,z,scale=1.2):
  q(0,5,0,3.02,10,3.02,'fff4cf')
  for k in [1.2,6.44,9.89]:q(0,k,0,3.41,.3,3.433,'4c2214')
  for i in range(14):q(0,10+.31*i,0,3.815-.267*i,.355,3.815-.267*i,'bd061b')
  q(0,14.405,0,.087,1.36,.087,gold)
  for i in range(4):
   with d.pose(yaw=i*pi/2):
    for sg in [-1,1]:q(1.411*sg,4.919,1.519,.153,9.867,.137,'481e0d')
    q(0,4.22,1.519,.74,1.575,.11,'ffb739',1.26)
    d.cyl(0,8.195,1.53,2.416,.13,2.413,ink,ax=pi/2)
    d.cyl(0,8.195,1.629,2.16,.097,2.16,'fff0cb',.77,ax=pi/2)
    q(0,8.542,1.712,.079,.772,.04,ink)
    q(-.218,8.271,1.727,.494,.098,.053,ink,az=-.373)
def town(d,night=True):
 R=random.Random(13);q=d.q
 q(0,-.37,-12,282,.721,190,'479419' if night else '69c414',-2)
 for j in range(28):
  x=R.uniform(-109,97);z=R.uniform(-96,-68);h=R.uniform(22,52)
  peak(d,x,h*.5-2,z,48,h,'15338c' if night else '5873ab')
 for i in range(-5,6):
  q(i*10,.021,-17,2.56,.05,82,'7c8191')
  for j in range(-5,3):
   z=j*9
   if i==-5:q(0,.043,z+4,116,.05,2.148,'838088')
   if j>0 and abs(i)<2:continue
   x=i*10+5;s=R.uniform(.904,1.295)
   if i==-2 and j==-2:tower(d,x,z);continue
   if j<-2 and i%2==1:
    for b in range(7):tree(d,x+R.uniform(-3.88,3.88),0,z+R.uniform(-3,3),R.uniform(4,11),night)
    continue
   house(d,x,0,z,s,R.choice(['ffe4a6','fff4db','fff8ed','ffe797','ffd57c']),R.choice(['d0101a','1a61d6','ca1234','1145b6']),night)
   for k in [-1,1]:
    X=x+3.237*k;Z=z+R.uniform(-2.46,2.229)
    tree(d,X,0,Z,R.uniform(2.66,6.484),night)
    if j>=-2:garden(d,x+k*2.432-1,0,z+2.707)
   q(x-3.4,1.18,z+2.67,.106,2.36,.106,ink);q(x-3.4,2.39,z+2.67,.378,.528,.378,'ffc04e',1.916)
```

### File / world.py
```python
from valley import *
def digits(d,x,y,z,text,size,col=gold,glow=.2):
 for i,c in enumerate(str(text)):
  dx=x+(i-(len(str(text))-1)*.5)*size*.72
  if c==':':
   for a in [-1,1]:d.b(dx,y+.24*size*a,z,size*.104,size*.104,.022,col,glow)
   continue
  segments=('abcdef','bc','abdeg','abcdg','bcfg','acdfg','acdefg','abc','abcdefg','abcdfg')[int(c)]
  for seg,(u,v) in zip('abcdefg',[(0,.5),(.26,.25),(.26,-.25),(0,-.5),(-.26,-.25),(-.26,.25),(0,0)]):
   if seg in segments:d.q(dx+u*size,y+v*size,z,(.51 if u==0 else .109)*size,(.10 if u==0 else .46)*size,.024,col,glow)
def clock(d,x,y,z,sz=1):
 with d.pose(x,y,z,scale=sz):
  d.b(0,0,0,1.67,.802,.479,ink);d.b(0,.427,0,.46,.085,.284,red)
  d.q(0,0,.248,1.55,.684,.021,'090d1c')
  digits(d,0,0,.278,'11:59',.406,'ffb523',1.82)
def cake(d,x,y,z,t,scale=1):
 with d.pose(x,y,z,scale=scale):
  for h,r,col in [(.035,1.64,'6cc7da'),(.162,1.34,'ed815b'),(.254,1.35,white),(.363,1.34,'fb8a85'),(.46,1.40,'fff1d5')]:
   d.cyl(0,h,0,r,.137 if h else .05,r,col)
  for i in range(18):
   a=i*pi/9;d.ball(.65*sin(a),.407,.65*cos(a),.155,.205 if i%2 else .28,.155,white)
   if i%2==0:d.ball(.544*sin(a),.558,.544*cos(a),.162,.135,.162,'ec2343')
  digits(d,0,.286,.729,9,.279,'0745ce',.27)
  for i in range(9):
   x=(i%3-1)*.313;z=(i//3-1)*.313
   d.cyl(x,.721,z,.052,.394,.052,'2872df')
   for v in range(4):d.cyl(x,.577+v*.081,z,.056,.041,.056,white)
   d.ball(x+.018*sin(i+12*t),.997,z,.064,.169+.038*sin(18*t+i),.073,'ffd36a',2.6)
def car(d,x,y,z,n=13,opened=0,lead=False,detail=True):
 with d.pose(x,y,z):
  q=d.q;b=d.b;cy=d.cyl
  w=10.8
  b(0,.152,0,10.92,.31,3.16,'211937');b(0,.61,0,w,.712,3.1,'ad0523')
  b(0,1.942,0,w,2.08,2.92,'79122f')
  b(0,3.233,0,w,.67,3.12,'b80816')
  b(0,3.633,0,10.98,.32,3.34,'283256')
  b(0,3.86,0,10.44,.204,2.95,'4c6385')
  for si in [-1,1]:
   for k in [1.046,2.764,3.364]:q(0,k,1.561*si,w,.081,.074,'db931d',.39)
   for i in [-4.34,-2.54,2.54,4.34]:
    b(i,1.912,1.48*si,1.621,1.656,.18,'ac0b1e')
    b(i,1.91,1.584*si,1.37,1.396,.081,'ffba46',.58)
    b(i,1.91,1.632*si,1.23,1.26,.048,('ffaf36' if n==13 else 'ffb92d'),1.32)
    q(i,2.26,1.667*si,1.23,.065,.06,'8e3541')
   if si==-1:continue
   b(0,1.77,1.576,2.702,2.87,.117,ink)
   if opened>0:
    q(0,1.73,1.653,2.522,2.705,.043,'ad6320',.939)
    q(0,1.691,1.684,1.912,2.328,.011,'682513',.658)
    for i in range(5):
     z0=1.694+i*.009
     f0=.894**i
     for j in [-1,1]:
      q(j*1.143*f0,1.717,z0,.076*f0,2.538*f0,.008,'823211',.52)
      q(j*1.093*f0,1.939,z0,.041*f0,.647*f0,.011,'ffcd66',1.376)
     q(0,1.714+1.233*f0,z0,2.144*f0,.051*f0,.008,'632108',.436)
     q(0,1.714-1.226*f0,z0,2.054*f0,.091*f0,.008,'ab121a',.853)
    q(0,1.714,1.752,1.355,1.427,.017,'ee7125',.935)
    for k in range(4):
     f1=.873**k
     q(0,1.715+.683*f1,1.765+k*.005,1.311*f1,.061,.01,'ffbd5a',1.148)
     q(0,1.715-.686*f1,1.765+k*.005,1.314*f1,.069,.01,'671208',.682)
    q(0,1.714,1.793,.811,.907,.018,'ffce76',1.18)
   for j in [-1,1]:
    a=j*(.64+1.245*opened)
    b(a,1.743,1.711,1.25,2.694,.109,'990821')
    b(a,2.08,1.794,.92,1.16,.071,ink);b(a,2.08,1.837,.775,1.008,.042,'ffb837' if n==13 else 'ffbe37',0.28)
    b(a-.475*j,1.137,1.824,.081,.49,.08,gold,.44)
   for j in [-1,1]:
    b(j*1.416,1.723,1.68,.113,2.773,.185,'ffc041',.45)
   q(0,3.253,1.867,1.37,.713,.13,ink);digits(d,0,3.253,1.945,n,.421,'ffe08a',1.65)
   b(0,.232,1.782,3.074,.135,.864,'bd771d',0.28)
  for i in [-4.34,-2.54,2.54,4.34]:
   q(i,1.918,1.679,.055,1.28,.038,'772516')
   q(i,.739,1.582,.784,.037,.033,'cc8112',.431)
  for a in [-4,-2.88,2.88,4]:
   cy(a,.113,1.39,.91,.228,.91,'141930',ax=pi/2);cy(a,.113,1.525,.527,.089,.527,'73789c',ax=pi/2);cy(a,.113,1.582,.22,.055,.22,'956234',.23,ax=pi/2)
  b(0,.13,1.612,4.746,.112,.152,'996128',.242)
  b(-5.60,1.53,0,.47,2.53,2.293,ink)
  if lead:
   b(5.41,1.89,0,.28,3.29,3.06,'aa0416')
   q(5.586,1.212,0,.058,.099,3.101,'e49512',.32)
   for j in [-1,1]:
    q(5.793,.411,j*1.103,.53,.38,.481,ink)
    q(2.61+j*.559,4.599,0,.112,1.671,.111,brass,.35,az=-j*.734)
    q(2.61+j*.556,5.762,0,.112,1.67,.111,brass,.35,az=j*.734)
   b(2.61,6.371,0,1.266,.121,1.281,gold,.331);b(5.57,2.18,0,.097,1.41,2.69,ink)
   for j in [-1,1]:
    b(5.64,2.176,j*.635,.058,1.198,1.124,'ffbd28',1.29)
    q(5.559,.818,j*1.31,.131,.17,.159,'ff5817',.391)
   b(5.53,.299,0,.74,.41,3.314,ink);b(5.72,.289,0,.506,.137,2.966,gold,.73)
   b(5.678,1.04,0,.342,.936,.966,ink);cy(5.876,1.04,0,.685,.143,.685,'ffdf93',2.802,az=pi/2)
  if detail:
   for j in [-1,1]:
    for k in [-1,0,1]:b(j*3.38+k*1.1,.58,1.56,.893,.303,.092,'9d1737')
    b(j*3.43,3.991,0,1.386,.19,2.13,ink)
    for k in range(6):q(j*3.43-.51+k*.209,4.098,0,.078,.067,1.88,'758a9f')
def stream(d,x,y,z,count=5,start=1):
 for i in range(count):car(d,x-11.21*i,y,z,start+i,lead=(i==0 and start==1),detail=i<3)
def spark(d,t,n=65,span=6,base=0,z0=0,heat=False):
 r=random.Random(888)
 for i in range(n):
  x,y,z=r.uniform(-span,span),r.uniform(0,span),r.uniform(-span,span)
  a=.025+.018*sin(t*3+i)+.013*abs(x)/span
  d.q(x+.29*sin(i+1.1*t),base+(y+.38*t)%span,z+z0,a,a,a,'ffbd52' if heat or i%3==0 else '74faff',1.6)
```

### File / sets.py
```python
from world import *
def room(d,kind):
 q=d.q;b=d.b;cy=d.cyl
 kitchen=kind=='kitchen';rail=kind=='rail';day=kind in ('day','kitchen')
 teal='e4ac73' if not rail else '793a21'
 q(0,-.17,0,11,.29,15,'371d33')
 for i in range(-10,11):
  q(0,-.035,.637*i,10.5,.07,.625,['af652f','9f4e23','a95a25'][i%3],-1)
 q(0,5.31,0,10.66,.11,14,'e8cbb2')
 for i in [-1,1]:
  q(i*5.15,2.52,0,.20,5.41,14,teal)
  q(i*5.02,.755,0,.15,1.5,14,'663317')
  for k in range(16):q(i*4.91,.76,k*.88-6,.11,1.525,.109,'452011')
  q(i*4.94,1.53,0,.18,.14,14,'ffaf51')
  q(i*4.037,2.56,-3,2.193,5.38,.224,teal)
  b(i*3.06,2.743,-2.729,.79,4.92,.411,'9d081c' if rail else '112269')
  for j in [-1,1]:b(i*3.06+.24*j,2.77,-2.47,.21,4.91,.173,'d83352' if rail else '153fb4')
  b(i*3.06,1.987,-2.39,.91,.126,.203,gold)
 q(0,.498,-3,6,1,.221,teal);q(0,4.795,-3,6,.98,.23,teal)
 for i in [1,4.31]:b(0,i,-2.935,6.11,.175,.524,'612912',-1)
 for i in [-2.61,2.61]:q(i,2.67,-2.96,.156,3.34,.219,'562619',-1)
 q(0,4.19,-2.969,5.318,.119,.174,'552510')
 q(0,4.815,-2.391,7.41,.081,.164,brass,.29)
 for k in range(6):q(0,5.128,-2.691+k*1.817,10.215,.311,.252,'60351d',-1)
 for i in range(17):
  h=9+5*cos(i*.954);peak(d,-54+6*i,-3,-36-i%4,17,h+9,'5273ab' if day else '163888')
  if abs(i-9)<=4:house(d,i*6-54,-6.992,-19,1.14,'ffde98','bf0726',not day)
 if not kitchen:
  cy(0,.016,.21,4.88,.04,4.88,'123250')
  cy(0,.039,.21,4.56,.029,4.56,'ffe58a');cy(0,.054,.21,4.44,.013,4.44,'7a2616')
  cy(0,.066,.21,4.018,.01,4.006,'d79053',-1)
  if kind!='day':
   with d.pose(-2.036 if rail else -2.471,0,-.26):
    b(0,.376,0,2.18,.616,3.821,'562436');b(0,1.035,-1.83,2.233,1.58,.223,'863534')
    b(0,.753,0,2.07,.383,3.704,white)
    b(0,1.086,-1.075,1.721,.28,.917,'fff7dd',ax=.18)
    b(0,.939,.696,2.23,.263,2.50,'cd3450')
    for j in range(4):b(0,1.076,.01+j*.54,2.218,.042,.13,'fa8266')
    b(0,1.097,-.476,2.236,.14,.33,'fae3ae')
  if not rail:
   with d.pose(2.511,0,.574):
    b(0,.375,0,2.113,.608,3.374,'56281a',-1)
    b(0,.752,0,2.061,.373,3.36,white)
    b(0,1.053,-1.041,1.635,.253,.805,white,ax=.204)
    b(0,.947,.529,2.129,.266,2.243,'1249d1')
    for j in range(5):q(0,1.084,-.271+j*.417,2.135,.018,.037,'8cbdff')
    b(0,1.044,-.411,2.143,.129,.261,'fffbea')
  for i in [-1,1]:
   x=i*3.819
   b(x,.589,-1.642,1.26,1.24,1.135,'762e2c')
   for j in [0,1,2]:
    b(x,.241+.369*j,-1.057,1.191,.296,.087,'b65935');d.ball(x,.241+.369*j,-.994,.123,.123,.126,gold)
   cy(x,1.538,-1.718,.076,.633,.076,gold)
   d.cone(x,2.087,-1.717,1.088,1.016,1.088,'ffb646',1.269);cy(x,1.645,-1.717,1.026,.135,1.026,'ffdc76',1.57)
  if kind not in ['glass','rail']:
   b(1.826,.68,-1.903,1.919,1.3,.998,'5e2e35',-1)
   for j,col in enumerate(['c90f2d','1843ac','d68b2d']):b(.708,1.411+j*.119,-1.943,.665,.113,.61,col,yaw=.07*j)
   cy(.137,1.829,-2.412,.112,1.101,.111,brass)
   for i in range(9):cy(.137,2.019+i*.061,-2.412,.739-.031*i,.068,.739-.032*i,'ffc85b',1.171)
   for i in [-1,1]:
    for j in range(6):
     q(i*3.064+.127*(j-2.5),2.77,-2.329,.093,4.894,.096,'850b11' if rail else '122d87')
 
   b(1.82,1.33,-1.903,2.069,.12,1.223,'cd7542')
   clock(d,1.865,1.688,-1.84,.746)
   for j in range(4):
    b(1.83,.215+j*.257,-1.382,1.798,.21,.088,'aa4e36')
    b(1.83,.218+j*.257,-1.298,.244,.073,.081,gold)
  if rail:
   for i in range(3):
    b(3.9,.366+i*.915,1.32,1.752,.82,1.077,['792834','3161a4','974934'][i])
    for sign in (-1,1):q(3.9+sign*.523,.366+i*.915,1.875,.116,.82,.063,gold)
 if kitchen:
  q(0,.58,-1.95,10.11,1.204,1.29,'467a7b')
  b(0,1.249,-1.95,10.17,.17,1.406,'efcf99')
  for i in range(9):
   x=(i-4)*1.1;b(x,.68,-1.255,1.045,.987,.092,'77bea3');b(x,.983,-1.159,.38,.082,.095,brass)
   if abs(i-4)>2:b(x,3.4,-1.907,1.049,1.586,1.211,'77bea3');b(x,3.02,-1.256,.093,.24,.098,brass)
  for j in [-1,1]:
   for i in range(3):
    h=.531+.133*sin(i*1.31);cy(j*(2.41+i*.59),1.37+h*.5,-1.718,.398,h,.398,['fec461','ee6173','76cce4'][i])
    cy(j*(2.41+i*.59),1.37+h,-1.718,.43,.085,.43,white)
  b(0,1.014,1.41,4.82,.242,2.39,'cc7144');b(0,1.147,1.394,1.293,.036,2.441,'ffce86')
  for i in [-1,1]:
   for j in [-1,1]:b(i*2,.511,1.41+j*.91,.193,1.017,.193,'603135')
   b(i*2.76,1.202,1.36,.17,1.779,1.184,'732f2b');b(i*2.53,.705,1.36,1.1,.157,1.16,'97422f')
   cy(i*1.401,1.185,1.41,1.044,.086,1.044,'f5e7d0');cy(i*1.401,1.227,1.41,.87,.01,.87,'5cb8bc')
   cy(i*1.401,1.238,1.41,.83,.013,.83,white)
   cy(i*1.912,1.437,.76,.329,.558,.329,'f9982f')
   q(i*.762,1.16,1.41,.059,.03,.762,'bdcfe2')
def corridor(d):
 q=d.q;b=d.b
 q(0,-.14,-15,4.98,.26,52,'513148')
 q(0,4.36,-15,5,.136,52,'78412a')
 q(0,.002,-15,2.618,.038,52,'bd183e')
 for i in (-1,1):
  q(i*1.18,.028,-15,.073,.019,52,gold,.38);q(i*1.02,.028,-15,.028,.015,52,gold,.32)
  if i==-1:q(i*2.55,2,-15,.3,4.7,52,'4c2313')
  else:
   q(2.55,2,-18.97,.3,4.7,43.93,'4c2313')
   q(2.55,2,8.011,.3,4.7,6.01,'4c2313')
   q(2.55,3.981,4,.305,.876,2.075,'4c2313')
  q(i*2.335,3.942,-15,.318,.229,52,'ec9834',.53)
  q(i*2.346,.25,-15,.21,.396,52,'933928')
  for j in range(-2,10):
   z=-4*j
   with d.pose(2.352*i,0,z,-i*pi/2):
    for sg in [-1,1]:
     b(1.119*sg,1.797,.151,.183,3.612,.303,'df7730');q(1.119*sg,1.799,.32,.047,3.602,.064,'ffdd6c',.6)
    b(0,3.611,.128,2.58,.237,.414,brass)
    if i==1 and j==-1:
     b(0,1.919,-3.802,5.065,4.243,.164,'e0a866');q(0,3.666,-1.89,4.428,.107,3.941,'ac6339')
     q(0,.031,-1.892,4.496,.075,3.806,'87421c',-1)
     for sg in [-1,1]:b(sg*2.009,1.892,-1.899,.181,3.813,3.695,'79452b')
     b(0,.542,-2.571,2.46,.91,2.156,'531e12')
     b(0,.98,-2.574,2.461,.19,2.096,white)
     b(0,1.162,-2.153,2.487,.231,1.317,'1b54c7')
     b(0,1.287,-3.173,1.837,.428,.744,white,ax=.251)
     for w in [.0,.252,.516]:q(0,1.287,-2.326+w,2.445,.019,.046,'82baff')
     b(0,2.31,-3.629,1.524,1.173,.096,'63311a')
     b(0,2.31,-3.551,1.282,.937,.085,'1c559a')
     d.ball(.236,2.388,-3.477,.351,.351,.164,'ffbc46',1.32)
     for sg in [-1,1]:b(sg*1.557,2.319,-3.358,.323,.771,.319,'ffbe56',1.453)
     b(0,3.348,.472,.964,.427,.093,brass);q(0,3.348,.529,.848,.371,.044,'48210b')
     digits(d,0,3.348,.571,12,.274,'ffdf80',1.26)
     continue
    b(0,1.755,.079,2.019,3.446,.18,'074751' if (j==0 and i==1) else '592118')
    for a in [1.,2.615]:
     b(0,a,.164,1.76,1.27,.088,'b35736')
     b(0,a,.217,1.685,1.205,.037,'0c5555' if j==0 and i==1 else '682211')
    b(.811,1.61,.262,.171,.561,.10,brass);d.ball(.811,1.632,.4,.208,.205,.191,gold,.31)
    b(0,2.722,.273,.983,.576,.118,'ffad36',.61);b(0,2.722,.343,.836,.475,.021,'5e2c21')
    digits(d,0,2.722,.372,14+j*2-(1 if i<0 else 0),.353,'ffe791',1.44)
    if i==1 and j==0:
     for k in [-1,1]:d.star(k*.334,2.093+.177*k,.297,.551,.551,.093,'ffdb4b',1.61,az=k*.39)
    q(-1.77,2.531,.21,.24,.779,.251,'ffbf5d',2.635)
    for k in [-1,1]:q(-1.77,2.532+.452*k,.21,.339,.14,.333,brass)
   if i==1:
    q(0,4.159,z,1.861,.223,.81,'321633');d.ball(0,3.931,z,.439,.398,.436,'ffbd58',1.665)
    q(0,4.173,z+2,4.919,.213,.351,'491a30')
 q(0,2,-40,5,5,.228,'ffde93',2.44)
def speaker(d):
 q=d.q;b=d.b;cy=d.cyl
 q(0,2,-2.4,9,8,.22,'791631')
 for i in range(-6,7):b(i*1.237,2,-2.24,.107,7,.13,brass)
 b(0,2,-2.15,3.51,3.092,.481,'1f1c3b')
 b(0,2,-1.903,3.236,2.893,.115,'a52937')
 cy(0,2.369,-1.763,1.601,.244,1.601,brass,ax=pi/2)
 cy(0,2.369,-1.622,1.419,.083,1.419,'100e1f',ax=pi/2)
 for j in range(-4,5):
  b(0,2.369+.147*j,-1.552,sqrt(.51-(j*.147)**2)*2,.062,.04,'713651')
 b(0,1.116,-1.733,2.926,.88,.215,'1d0c24')
 for sg in [-1,1]:
  for j in [-1,1]:cy(sg*1.428,2+j*1.279,-1.83,.094,.068,.094,gold,ax=pi/2)
def stairs(d):
 for i in [-1,1]:
  d.q(i*2.341,2,0,.19,13,20,'dea366')
  d.q(i*1.63,1.05,0,.162,.148,12.4,ax=-.439,col='733515')
 for j in range(-9,10):
  d.q(0,j*.246-.143,j*.511,3.278,.28,.53,'bf653c');d.q(0,j*.246-.011,j*.511,3.38,.06,.56,'ffd996')
  for i in [-1,1]:d.q(i*1.637,1.05/2+j*.246,j*.511,.109,1.1,.109,white)
 d.q(0,1,-9.14,6,19,.1,'ad6641',-1)
 d.q(0,2.038,6.92,4.706,.307,4.472,'a25d36',-1)
 d.q(0,7.151,0,5.6,.181,20.2,'ce975d',-1)
 d.q(0,3.06,9.514,6,8,.1,'af602c',-1)
 d.b(0,4.547,9.394,2.761,3.057,.241,'683115')
 d.b(0,4.547,9.21,2.393,2.811,.237,'12498b')
 for k in [-1,1]:d.b(k*1.617,4.109,9.112,.188,.647,.233,'ffca86',1.684)
 d.q(0,4.452,9.031,2.386,.119,.105,'583019')
 d.q(0,4.452,9.025,.113,2.893,.131,'583019')
def balcony(d):
 for k in range(13):d.q(0,-.112,k*.396-1,6.452,.214,.385,'9d543d')
 for i in [-1,1]:
  d.q(i*2.19,.92,-1.13,2.24,.144,.227,'e48344')
  for j in range(6):d.q(i*(1.138+j*.39),.458,-1.13,.104,.969,.098,'563652')
  d.q(i*3.177,.92,1.241,.165,.163,4.86,'faaf53')
  for j in range(12):d.q(i*3.18,.455,-1.069+j*.393,.118,.926,.127,'62324a')
 for j in range(-5,6):house(d,j*6,-8,-20,1.29,'ffe7ae','bb2045')
 for j in range(-4,5):
  with d.pose(-16,-8.63,6.66*j,pi/2):
   house(d,0,0,0,1.26,'ffe7ae','c40d23')
   tree(d,3,0,0,7.63)
  peak(d,-36,-6,j*7.01,19,17+.97*j,'1f3a94')
```

### File / film.py
```python
from sets import *
T,G=json.load(open('timeline.json',encoding='utf8'))
words=sum(G,[]);wts=[t for w,t,e in words]
# Shot starts in seconds, aligned to the final performance.
edit=[
 (0,'air'),(2.06,'nose'),(4.18,'wheels'),(5.36,'sky'),(6.54,'cars'),(8.45,'roofs'),(10.42,'clock'),(12.1,'float'),
 (13.56,'twins'),(15.02,'sister'),(16.24,'count'),(17.54,'twice'),(19.2,'reply'),(21.39,'us'),
 (23.24,'cake'),(25.71,'brake'),(27.45,'freeze'),(29.18,'rush'),(30.89,'lost'),(33.04,'nobed'),(35.98,'mum'),(37.45,'plate'),(39.34,'stare'),
 (42.14,'years'),(43.55,'vigil'),(45.05,'speed'),(46.87,'watch'),(49.14,'endcar'),(50.67,'thirteen'),(52.01,'pane'),(53.65,'shade'),(56.02,'turn'),(57.19,'return'),
 (59.86,'open'),(61.64,'gap'),(63.1,'torch'),(64.32,'leap'),(65.64,'hall'),(68.8,'brass'),(71.68,'walk'),(73.77,'find'),(75.34,'stars'),(77.16,'know'),(78.66,'stick'),
 (80.64,'reveal'),(82.68,'cap'),(85.31,'unaged'),(87.53,'confess'),(90.46,'listen'),(92.01,'speak'),(94.62,'static'),(97.04,'pa'),(99.11,'alarm'),
 (101.08,'home'),(103.34,'look'),(104.87,'bake'),(107.98,'nine'),(109.75,'run'),(111.66,'slices'),(113.67,'grab'),(115.9,'warn'),(118.2,'dont'),
 (119.92,'boy'),(121.34,'eyes'),(123.04,'tap'),(125.26,'hold'),(127.22,'still'),(129.42,'behind'),(131.62,'shadow'),(134.81,'black')]
starts=[a for a,n in edit]+[T]
towns='air nose wheels sky cars roofs float brake rush years speed endcar thirteen home'.split()
bunks='clock twins sister count twice reply us freeze lost vigil watch turn return stick boy eyes tap'.split()
rail='reveal cap unaged confess listen speak alarm look grab warn dont hold still behind shadow'.split()
hallway='hall brass walk find stars know'.split()
def which(n):
 if n in ['twice','reply','return']:return 'glass'
 if n in ['boy','eyes','tap','watch','turn','sister','us']:return 'clear'
 if n in ('float','years'):return 'bed' if n=='float' else 'day'
 if n in towns:return n if n in ('home','years') else 'town'
 if n in bunks:return 'bed'
 if n in rail:return 'rail'
 if n in hallway:return 'hall'
 if n in ('brake','shade','pane','open','gap','torch','leap'):return 'balcony'
 if n in ('cake','mum','plate','stare','bake','nine'):return 'kitchen'
 if n in ('run','slices'):return 'stairs'
 if n in ('static','pa'):return 'speaker'
 if n=='nobed':return 'day'
 return 'black'
@lru_cache(None)
def fixed(k):
 d=Batch()
 if k in ('town','home','years'):
  town(d,k!='years')
  if k=='home':house(d,0,0,8,2.04,'ffcc93','c42f4f',True,True)
 if k in ['day','kitchen','bed','rail']:room(d,k)
 if k in ['glass','clear']:
  room(d,'glass')
  if k=='glass':
   for ty in d.data:d.data[ty]=[r for r in d.data[ty] if abs(r[0])<2.24 or r[2]<-2.73 or r[2]>-1.19]
 if k in ['balcony','hall','stairs','speaker']:{'balcony':balcony,'hall':corridor,'stairs':stairs,'speaker':speaker}[k](d)
 return d.freeze()
def caption(t):
 i=bisect.bisect_right(wts,t)-1
 w,a,e=words[max(0,i)]
 if i<0 or t>e+.298:return '',0
 u=(t-a)*60
 k=float(np.interp(u,[0,1,2,3,4,5,6,7],[.18,1.17,1.27,.96,.89,.98,1.028,1.]))
 return w,k
def pulse(t,marks,w=.075):return sum(exp(-((t-m)/w)**2) for m in marks)
def make(t):
 idx=bisect.bisect_right(starts,t)-1
 a,n=edit[idx];k=which(n);dt=t-a
 u=lim(dt/(starts[idx+1]-a));f=.52*u+.48*smooth(u)
 d=Batch();q=d.q;ba=d.ball;b=d.b;cy=d.cyl
 fade=1;flash=0
 day=n in ['nobed','mum','plate','stare','years','stick']
 style=dict(day=float(day),amb=(.43,.55,.84),key=(.41,.56,.76),sun=(-.55,.84,.365),fog=(.055,.16,.463),mist=.006,rad=18)
 if day:style.update(amb=(.765,.766,.784),key=(.73,.581,.445),fog=(.76,.862,1.0))
 def light(j,pos,c):style['L'+str(j)]=pos;style['C'+str(j)]=c
 camera=None
 def cam(e,p,fov=55,e2=None,p2=None,zoom=0):
  nonlocal camera
  camera=(mix(e,e2,f) if e2 is not None else V(*e),mix(p,p2,f) if p2 is not None else V(*p),fov+zoom*f)
 cam((0,2,6),(0,1.3,0))
 def person1(x,y,z,who='max',**kw):person(d,x,y,z,who,t,**kw)
 def close(x,y,z,dist,angle=.0,drop=.18,push=.22,v=55):
  cam((x+angle,y+.126,z+dist),(x,y-drop,z),v,(x+angle*.47,y-.033,z+dist-push))
 if k in ('kitchen','day','bed','rail','stairs','glass','clear'):
  style.update(rad=6,mist=.005,amb=(.62,.626,.76) if day else (.39,.393,.58))
  light(0,(-2.39,3.31,2.34),(1.74,1.096,.61) if not day else (1.41,1.063,.76))
  light(1,(2.61,2.96,-1.844),(.45,.85,1.79) if not day else (1.36,1.07,.78))
  light(2,(.109,2.582,3.824),(.76,.706,.65))
  if k in ('bed','rail','day'):spark(d,t,31,4,.31,-1)
 if k in ['town','years','home']:
  style.update(rad=36,mist=.0072,amb=(.457,.524,.822) if not day else (.82,.78,.73))
  light(0,(1,12,3),(3.72,1.20,.84))
  if n=='air':
   x=-4+5.02*dt
   stream(d,x,17.356,0,8);spark(d,t,120,17,2,3)
   cam((18,16.16,22),(-2,13.41,0),61,(20.8,14.93,13.2),(5.78,15.372,0),-1)
  if n=='nose':
   x=6.37+7.63*dt
   stream(d,x,17.356,0,6)
   cam((x+13.9,16.91,8.35),(x+3.99,19.72,0),53,(x+12.36,19.21,1.85),(x+4.25,19.284,0))
   light(1,(x+8.44,19.9,3.77),(2.7,1.8,1.45))
  if n=='wheels':
   stream(d,3+8*dt,15,0,3);cam((3,11,4),(1,14.4,1),67,(-.9,10.53,4.4))
  if n=='sky':
   stream(d,13+9*dt,14,-4,6);cam((-.78,2.41,9.18),(2.44,12.084,-4.45),65,(.048,3.65,8.72),(-2.1,13.56,-4));spark(d,t,90,9,2,2)
  if n=='cars':
   x=6+11*dt;stream(d,x,13.28,0,7);cam((18,18.12,9),(4,11,0),62,(22,14.4,7),(11,12.8,0))
  if n=='roofs':
   stream(d,4+11*dt,10,-2,7);cam((-7,20,14),(1,9.5,-2),60,(-12,15,11),(-1,9.5,-2))
  if n=='float':
   stream(d,13+6*dt,15,-1,7);cam((-10,3,10),(-5,13,-1),70,(-7,6,11),(-5,14,-1))
  if n=='brake':
   x=8.27-7.56*(1-smooth(dt/1.097));stream(d,x,10.23,4,4)
   house(d,0,0,8,1.81,'ffeed5','1958b8',True,True)
   cam((-6.031,5.69,26),(0,7.99,9),57,(1.863,5.479,24.81),(.27,7.736,8.643))
   light(0,(-.2,8.4,13),(8.12,4.185,1.982));spark(d,t,50,7,8,2)
  if n=='rush':
   stream(d,2+13*dt,10,0,3,10);cam((2,10.28,7),(-1,11.47,1),66,(-1,9,5.7));flash=.38*smooth((u-.73)/.27)
  if n=='years':
   style['day']=.5+.5*cos(4*pi*u)
   style['fog']=tuple(mix((.16,.29,.58),(.76,.861,1),style['day']))
   style['amb']=tuple(mix((.246,.377,.605),(.88,.94,.96),style['day']))
   cam((1,16,27),(0,5,-3),57,(2.89,15,13))
  if n=='speed':
   x=9+17*dt;stream(d,x,9.36,0,5,8);cam((5,10.4,6),(1,10.73,1),64,(2,12,5.3))
  if n=='endcar':
   x=-4.6+5*smooth(u)
   stream(d,x+22.42,10,0,3,11);cam((-12,8,14),(-3,11,0),59,(-7,11.1,10),(.1,11.73,0))
  if n=='thirteen':
   car(d,0,10,0);cam((1.28,12.74,6.121),(0,13.129,1.642),48,(.018,13.18,5.138),(0,13.251,1.64))
   light(1,(0,14,4),(2.7,1.8,1.5))
  if n=='home':
   cam((-3.29,5.32,29.79),(0,5.407,10.494),48,(-.411,4.694,19.34),(0,4.542,11.89))
   light(1,(-1.3,6.89,14.61),(2.07,1.16,.672))
  if n not in ('home','years','thirteen'):
   spark(d,t,92,12,5,1)
 if k in ['bed','day','glass','clear']:
  if n in ('clock','float'):
   stream(d,4.6+(t-10.42)*8,1.858,-8.36,6)
   if n=='clock':
    cam((2.51,2.036,1.378),(1.744,2.054,-1.86),56,(1.92,1.84,1.213),(1.844,1.916,-1.875))
   else:cam((1.92,1.84,1.213),(1.844,1.916,-1.875),56,(1.255,2.116,1.43),(1.691,2.096,-2.33))
   light(1,(1.91,2.546,-1.11),(.872,.417,.107))

  if n in ('twins','sister','count','us','freeze','lost','vigil','watch','years','turn','nobed'):
   if n not in ('lost','nobed','years'):
    x=(6.1+8.23*(t-13.56))%32 if n!='freeze' else 8.325
    stream(d,x,1.887,-8.414,5,1 if t<42 else 8)
    light(1,(-.688,2.67,-2.89),(1.969,1.014,.385))
   if n in ('twins','sister','count','us','freeze'):
    spin=smooth((t-21.39)/.773) if n=='us' else 0
    person1(-.65,.077,-1.277,'jun',yaw=pi-.71*spin,look=-.213-.371*spin+.112*sin(t*3.05),mood=-1,arm=.181,other=.138,nod=-.157,turn=.052*cos(t*2.046))
    person1(.559,.078,-1.231,'kid',yaw=pi+.817*spin,look=.082+.419*spin+.11*sin(t*2.54),arm=.142,other=.241+(1.518*smooth((t-15.17)/1.121) if n in ('count','sister') else 0),nod=-.143,mood=-1)
    if n=='twins':cam((-.819,1.622,4.58),(0,1.98,-1.286),60,(.197,1.548,3.269),(0,1.937,-1.88))
    if n=='sister':cam((.391,2.317,-2.592),(-.672,1.831,-1.321),67,(.374,2.035,-2.713),(-.65,1.833,-1.234))
    if n=='count':cam((.994,1.34,2.329),(.036,2.083,-1.79),72,(.631,1.427,2.016),(-.086,2.244,-2.337))
    if n=='us':cam((-.143,1.974,-3.665),(-.123,1.675,-1.194),81,(.068,1.782,-3.481),(.046,1.672,-1.28),1)
    if n=='freeze':cam((-.46,1.798,3.803),(0,1.996,-1.625),59,(.003,1.829,3.526));light(1,(0,2.1,-2.689),(2.231,1.435,.67))
   if n=='lost':
    person1(.407,.079,-.985,'kid',yaw=pi+1.967*smooth(dt/1.207),look=.251*sin(t*3),mood=1.78,arm=.474,other=.15)
    cam((-.517,1.892,1.899),(.132,1.57,-1.07),61,(-.055,1.573,3.743),(-.256,1.633,-1.266));flash=.34*exp(-dt*8)
    for j in range(39):
     r=random.Random(80+j);v=r.uniform(.019,.065)*(1-u);q(-.651+r.uniform(-.46,.46)*(1+u),.27+r.random()*1.894+1.371*u,-1.281+r.random()*.632,v,v,v,'ffd268',2)
   if n=='nobed':
    person1(1.108,.076,.579,'kid',yaw=-1.337,mood=1.756,nod=.224)
    cam((-.16,3.334,6.617),(.202,1.384,-.568),71,(-.393,2.78,5.831),(.136,1.33,-.199))
   if n=='years':
    h=.5+.5*cos(pi*5*u);style['day']=h;style['fog']=tuple(mix((.068,.144,.397),(.756,.843,1),h))
    style['amb']=tuple(mix((.302,.317,.531),(.826,.81,.77),h))
    light(0,(-1.,2.363,1.428),tuple(mix((.641,.373,.231),(1.917,1.765,1.284),h)))
    cam((.41,1.758,3.808),(-.139,2.057,-1.177),61,(.116,1.947,3.346))
   if n=='vigil':
    person1(-.139,.072,-1.11,yaw=pi,nod=-.14,look=.19*cos(t*2.3))
    cam((.116,1.947,3.346),(-.139,2.057,-1.177),61,(.927,2.116,2.341),(-.046,2.192,-1.161))
   if n in ['watch','turn']:
    person1(-.325,.072,-.617,yaw=pi-.227,look=-.253+.259*cos(2.05*dt),mood=1.61 if n=='turn' else .28,nod=-.112)
    if n=='watch':cam((.992,1.948,-2.562),(-.28,2.017,-.613),56,(.159,2.232,-2.549))
    else:cam((.085,2.216,-2.575),(-.33,2.138,-.616),61,(.437,2.22,-2.524))
  if n in ('twice','reply','return','tap','eyes','boy'):
   name={'twice':'jun','return':'max'}.get(n,'kid')
   sc={'jun':.84,'max':1.,'kid':.82}[name];flip=1 if n in ('twice','tap','eyes','boy') else -1
   marks={'twice':[18.13,18.52],'reply':[19.826,20.1,20.4],'return':[58.693,59.033,59.371],'tap':[124.411,124.866]}.get(n,[])
   P=pulse(t,marks,.084)
   strength=smooth(dt/.426)
   lift=1.023*strength+.395*P+.167
   plane=-2.773;zc=plane+sc*.865
   E=Batch()
   def actor(B):
    person(B,0,.073,zc,name,t,yaw=pi,look=-flip*(.237 if marks else .384*(1-smooth(dt/.824))),arm=lift if flip==1 else .17,other=lift if flip==-1 else .17,reach=.139,mood=-.61 if t<28 else .728,nod=-.011,steady=True)
   actor(d)
   if n in ('boy','eyes','tap'):
    for j in [-1,1]:b(j*.862,1.63,plane,.139,3.16,.182,'612b15',-1)
    b(0,.804,plane,1.826,.147,.24,'5b3214',-1)
    for i in range(13):
     xx=.122*(i-6);ba(xx,.743,plane-.146,.205,.18,.186,'2d8f17',-2);ba(xx,.84,plane-.176,.134,.157,.151,'ec091c')
    if n=='boy':cam((.33,1.832,-6.775),(0,1.558,-2.381),51,(.118,1.782,-5.867))
    elif n=='eyes':cam((.073,1.938,-4.218),(0,1.772,-2.16),51,(-.11,1.923,-3.954))
    else:cam((1.124,1.808,-4.006),(.25,1.638,-2.396),63,(.661,1.789,-3.947))
    light(1,(1.126,2.565,-3.568),(1.635,1.022,.484))
   else:
    actor(E)
    for mesh,rows in E.data.items():
     for row in rows:
      u0=list(row);u0[2]=2*plane-u0[2]
      for z0 in (8,11,14):u0[z0]*=-1
      u0[15:18]=[row[15]*.41+.034,row[16]*.617+.073,row[17]*.744+.144]
      d.data[mesh].append(tuple(u0))
    q(0,2.296,-4.772,10.34,5.874,.06,'1e386e',.756)
    for j in range(4):q(-.257+j*.029,2.296,plane,.013,5.162,.012,'819fc5',.731,az=.127)
    yy=sc*1.961
    cam((flip*2.799,yy+.273,plane+.546),(.155*flip,yy-.051,plane+.027),57,(flip*2.675,yy+.164,plane+.423),(.231*flip,yy-.032,plane+.004))
    light(1,(.08,2.46,plane+.109),(1.342,.626,.192))
    light(2,(flip*1.488,2.639,plane-1.315),(.162,.426,.931))
   flash=.046*P
  if n=='stick':
   q(0,2,-.234,4.04,4.48,.222,'0a5b5f')
   b(0,2.722,-.092,.981,.553,.102,brass);digits(d,0,2.722,-.018,14,.366,'ffe791',1.17)
   for j in [-1,1]:d.star(j*.335,2.093+.177*j,-.039+.211*(1-smooth(u*2.6))*(j>0),.539,.534,.079,'ffcf36',1.101,az=j*.39)
   b(.994,.244,.461,1.035,.459,.832,'763a18',-1);person1(.994,.473,.488,'kid',yaw=pi,other=2.384+.114*sin(pi*u)-.651*smooth((u-.61)/.353),nod=-.161,reach=-.166)
   cam((-1.67,2.191,2.426),(-.17,2.089,.102),67,(-1.137,2.211,2.165))
 if k=='kitchen':
  if n in ['mum','stare','plate']:
   person1(.069,0,-.05,'mom',other=.27+sin(t*4.6)*.103,arm=.75+.35*sin(3*t),mood=.891,look=-.108,talk=.46+.381*sin(t*24))
   cy(0,1.224,2.009,1.041,.102,1.041,'eb7a66');cy(0,1.281,2.009,.942,.027,.942,white)
   if n=='mum':cam((2.246,3.082,5.566),(0,1.744,1.062),65,(1.689,2.971,4.945))
   if n=='plate':cam((-2.296,4.872,1.403),(0,1.26,1.548),64,(-1.628,3.438,1.871),(0,1.266,1.987),zoom=-2)
   if n=='stare':close(.061,2.189,0,2.986,-.49,.118,.424,56)
  else:
   cy0=1.177+(.133*(1-smooth((t-105.565)/1.54)) if n=='bake' else 0)
   cake(d,-.169,cy0,1.39,t,.787);light(1,(0,2.484,1.74),(.801,.538,.146))
   if n=='cake':
    person1(.116,.369,.17,'kid',mood=-1 if u<.66 else 1.74,nod=.065-.196*smooth((u-.528)/.372),look=.558*smooth((u-.59)/.353))
    cam((-.566,2.716,4.578),(.071,1.883,.807),52,(.154,2.541,4.138),(.104,1.976,.755))
   if n=='bake':
    person1(-.143,.036,.369,'mom',arm=1.352-.279*f,other=1.352-.279*f,mood=-1,nod=.156)
    cam((.517,3.144,5.648),(-.111,1.851,.877),55,(-.426,2.786,4.831))
   if n=='nine':
    light(1,(0,2.484,1.74),(.159,.066,.018))
    cam((-.169,3.472,1.986),(-.169,1.726,1.415),75,(-.169,3.349,1.536),(-.169,1.737,1.393),-3)

 if k=='balcony':
  style.update(rad=8,mist=.019)
  o=smooth((t-60.363)/.9);car(d,0,.436,-4.782,13,o);spark(d,t,104,6,-.57,-2)
  light(0,(-.435,3.639,-1.431),(1.182,.832,.51))
  light(1,(1.647,2.72,1.9),(.141,.327,.514))
  light(2,(.03,1.72,-2.816),tuple(mix((.1,.897,1.3),(1.558,.929,.327),o)))
  if n=='pane':cam((-4.426,1.766,.864),(-2.552,2.42,-3.118),64,(-2.518,2.56,-.261))
  if n in ['pane','shade']:
   # a soft amber pane behind a rising, block-shaped shadow
   q(-2.54,2.349,-3.076,1.232,1.259,.016,'ffab34',1.079)
   for j in [-1,1]:q(-2.54+j*.565,2.349,-3.05,.042,1.258,.013,'da7415',.891)
   P=pulse(t,[55.064,55.52],.079)
   v=smooth((t-53.239)/1.445)
   with d.pose(-2.544+.187*(1-v),1.312+.977*v+.038*P,-3.045+.035*P,az=-.189+.128*P):
    stem=max(.0,1.312+.977*v+.038*P-1.911)
    if stem>.01:b(0,-.162-stem*.5,0,.247,stem,.032,'5c2f23',.882)
    palm=max(0.,min(.449,1.312+.977*v+.038*P+.269-1.741))
    if palm>.012:b(0,.269-.5*palm,.013,.361,palm,.025,'3a1b16',.91)
   for j in range(3):q(-2.938+.036*j,2.367,-2.961,.016,1.19,.014,'ffda75',.746,az=-.19)
  if n=='shade':
   P=pulse(t,[55.064,55.52],.104)
   cam((-2.822,2.68,-.73),(-2.529,2.296,-3.11),53,(-2.533,2.311,-1.033))
   flash=.101*P
   for m in [55.064,55.52]:
    r=(t-m)*1.15
    if 0<r<.48:
     for j in range(28):q(-2.534+r*sin(.2244*j),2.374+r*cos(.2244*j),-2.973,.013,.013,.012,'efffff',1.7)
  if n=='open':cam((.415,2.063,3.394),(0,2.292,-3.07),64,(0,1.886,1.656));flash=.094*pulse(t,[61.203],.265)
  if n=='gap':
   person1(.16,.01,.636,yaw=pi,look=.227,nod=-.175)
   cam((2.69,4.237,3.471),(0,1.366,-1.512),65,(1.817,3.867,3.104))
  if n=='torch':
   # Grip closes around the torch on the balcony chest.
   g=smooth((dt-.484)/.674)
   b(.16,.376,.37,2.249,.686,1.302,'71361a',-1)
   b(.16,.759,.37,2.348,.127,1.358,'9c4c20',-1)
   for i,col in enumerate(['a71e1e','173470']):
    b(-.549,.914+i*.191,.349,.773,.189,.683,col,yaw=.064*i)
    q(-.549,.911+i*.191,.698,.723,.11,.045,white)
   with d.pose(.283,.985+.527*g,.542-.095*g,ax=-.174*g,az=.124*g):
    with d.pose(yaw=-.621):
     cy(0,0,0,.227,.849,.227,ink,ax=pi/2)
     cy(0,0,.284,.345,.274,.345,brass,ax=pi/2)
     cy(0,0,.429,.278,.027,.278,'ffefa1' if t>=63.94 else '807c6b',2.24 if t>=63.94 else 0,ax=pi/2)
    with d.pose(.019,.146+.624*(1-smooth(dt/.529)),.04,az=-.553):
     b(0,0,0,.323,.356,.39,'ffbf94')
     b(0,.622,0,.359,.912,.445,'1134c3')
     for j in range(2):b(0,.208+j*.106,0,.371,.055,.455,white)
   cam((.156,1.921,2.437),(.236,1.193,.507),57,(-.192,1.653,2.033),(.173,1.441,.62))
   light(0,(-.533,2.186,1.891),(1.372,.817,.53))
   flash=.139*pulse(t,[63.961],.074)
  if n=='leap':
   U=lim((u-.191)/.807);jump=4*U*(1-U)
   z=.024-3.061*U;y=.718*U+1.087*jump
   lean=.386*pulse(u,[.161],.124)+.145*jump
   person1(0,y,z,yaw=pi,prop='light',jump=.871*jump,lean=lean,arm=.594,other=.751,nod=-.237)
   cam((5.998,2.098,-1.47),(0,1.794,-1.19),66,(5.477,2.048,-1.451),(0,1.971,-1.782))
   light(0,(3.857,3.054,-.243),(1.493,.91,.553))
   flash=.158*smooth((u-.923)/.077)
 if k=='hall':
  style.update(amb=(.456,.338,.511),key=(.38,.41,.69),mist=.032,fog=(.369,.107,.231),rad=5)
  light(0,(0,3.29,-.24),(1.822,1.186,.527));light(1,(0,2.84,-5.044),(1.72,.686,.377));light(2,(-.36,2.139,3.827),(.872,.612,.929))
  if n=='hall':
   H=smooth((dt-.418)/2.683)
   z=5.859-.339*smooth(dt/.341)
   person1(.006,.039+.117*exp(-dt*16),z,yaw=pi,prop='light',arm=.277,other=.827,jump=.294*exp(-dt*5),lean=.306*pulse(dt,[.136],.137))
   camera=(mix((1.097,.344,6.884),(-.568,1.982,9.728),H),mix((.102,.298,5.691),(0,1.519,3.463),H),53+19*H)
   light(2,(1.721,1.849,4.372),(1.846,1.233,.758))
   flash=.159*exp(-10*dt)
   spark(d,t,71,4,.13,3,True)
  if n=='brass':
   cam((-1.239,1.763,5.427),(2.047,1.983,4),61,(.131,2.82,4.087),(2.02,3.129,4))
   light(1,(2.66,2.022,4.728),(3.654,2.104,1.038))
  if n=='walk':
   z=5.64-5.147*u;person1(0,.042,z,yaw=pi,walk=1,other=.94,prop='light',look=-.441)
   cam((-.621,1.278,z+3.49),(0,1.504,z-.417),75)
  if n=='find':
   person1(-.492,.041,.447,yaw=1.802,prop='light',other=1.083,look=-.18)
   cam((-1.49,1.964,2.305),(1.399,1.9,.33),68,(-1.022,2.218,1.378),(1.914,2.062,0))
  if n=='stars':
   cam((-.813,2.614,.47),(2.108,2.349,0),58,(.188,2.231,.068),(2.108,2.299,0))
   light(0,(1.621,2.762-.864*f,.282-.529*f),(1.716,1.311,.604))
  if n=='know':
   person1(0,.042,.053,yaw=1.471,look=-.168,nod=-.18,mood=1.783,prop='light',other=.86)
   cam((1.637,2.239,1.391),(0,2.022,.057),55,(1.587,2.17,.726))
 if k=='rail':
  if n in ['reveal','cap','unaged','confess','listen','speak']:
   speaking=n=='speak'
   person1(-1.98,.361,1.687,'jun',sit=True,yaw=.426 if n in ['confess','listen','speak'] else .193,arm=.281+(.336 if speaking else 0),other=.25,look=.282*sin(t*1.68),nod=-.045,mood=-1 if t<85 else .628,talk=.519+.473*sin(t*27) if speaking else 0,turn=.147*sin(t*1.313))
   light(2,(-1.53,2.248,3.978),(1.146,.784,.519))
   if n=='reveal':
    cam((-.441,1.724,6.562),(-1.68,1.585,1.144),58,(-1.761,2.165,5.739),(-1.95,1.577,1.675))
    for i in [-1,1]:q(-.435+i*(.559+1.962*smooth(dt/.58)),2,5.321,1.112,4.5,.11,'234460')
   if n=='cap':close(-1.98,2.285,1.72,2.786,.797,-.06,.467,59)
   if n=='unaged':close(-1.98,2.19,1.7,2.224,-.08,.106,.32,57)
   if n in ('confess','listen','speak'):
    person1(-.277,.074,1.968,yaw=-1.315,arm=.414+.327*sin(3.418*t),other=.328,mood=1 if n!='speak' else 1.685,look=-.079,talk=.428+.381*sin(27*t) if n=='confess' else 0,lean=.282,nod=-.041)
   if n=='confess':
    cam((-2.118,2.27,4.087),(-.452,1.856,1.944),57,(-1.633,2.137,3.77))
   if n=='listen':cam((-1.088,2.141,5.953),(-1.177,1.826,1.742),67,(-1.48,2.169,5.598))
   if n=='speak':cam((-1.048,2.217,3.891),(-1.98,2.055,1.664),56,(-.791,2.184,3.517))
  if n=='alarm':
   light(0,(0,3,1),(2.8,.023,.012));style['amb']=(.841,.153,.206)
   for j in [-1,1]:person1(j*.736,.076,.381,'jun' if j<0 else 'max',mood=1.83,nod=-.232,look=.351*sin(t*4))
   cam((-.597,1.284,4.739),(0,1.71,.392),62,(.488,1.638,4.446))
  if n=='look':
   for j in [-1,1]:person1(j*.731,.066,-.83,'jun' if j==-1 else 'max',yaw=pi,nod=.127)
   house(d,0,-2.619,-14,1.322,'f4b26e','d12f3c',True,True)
   cam((.02,2.639,3.691),(0,2.487,-2.66),67,(.012,2.826,.874),(0,2.184,-2.87))
  if n in ['grab','hold','warn','dont','still','behind','shadow']:
   grab=smooth((t-113.747)/.704)
   for j in [-1,1]:
    # Characters face each other, joining both hands.
    ang=-j*1.566
    who='jun' if j<0 else 'max'
    person1(j*(1.196-.462*grab),.074,.522,who,yaw=ang,arm=(1.367-.179*j)*grab,other=(1.367-.179*j)*grab,reach=.147,look=j*(.712 if t>119.55 else .34),nod=-.092 if j<0 else .083,mood=1.13 if t<130 else 1.65,talk=.513+.35*cos(t*28) if j<0 and n in ['warn','dont'] else 0)
   if n=='grab':cam((.17,2.842,4.513),(0,1.44,.526),63,(0,1.537,3.11),(0,1.224,.531))
   if n=='warn':cam((.385,1.984,2.521),(-.727,1.73,.522),54,(.118,1.855,2.362))
   if n=='dont':cam((.025,1.879,2.341),(-.717,1.806,.522),57,(-.108,1.942,2.082))
   if n=='hold':cam((.025,2.958,1.584),(0,1.394,.51),61,(.003,3.063,1.021))
   if n=='still':cam((.157,1.986,4.612),(0,1.53,.533),65,(-.126,1.719,4.058))
   if n in ['behind','shadow']:
    q(1.418,2.128,-.464,2.674,4.189,.147,'3292ad',.847 if n=='behind' else 1.102)
    q(.289,2.302,-.289,.121,3.89,.124,'39231b')
    for i in range(3):q(.603+i*.038,2.228,-.358,.019,3.695,.033,'76cbe3',.521,az=-.137)
    for v in [.171,3.891]:q(1.415,v,-.287,2.619,.119,.149,'70442a')
   if n=='behind':
    cam((-.12,2.161,3.324),(.789,2.104,.49),55,(.655,2.229,3.073),(.937,2.093,.451))
    light(0,(-2,2.95,1.3),(.71,.486,.604))
   if n=='shadow':
    # The hand behind his head forms a third answer.
    P=pulse(t,[133.705,134.068,134.445],.068)
    style['amb']=(.159,.229,.439);light(0,(-1.371,2.804,2.28),(.624,.591,.617));light(2,(2.092,2.51,-.013),(.29,.941,1.326))
    lift=smooth((dt-.134)/1.326)
    with d.pose(1.991+.243*(1-lift)-P*.066,.187+1.943*lift,-.243+.07*P,az=.102):
     b(0,-1.119,0,.256,2.021,.206,'080922');b(0,0,0,.422,.483,.241,'100d26')
     for j in range(4):
      h=.392+.146*sin(j*1.221);theta=(1.52-j)*.232
      b(-.164+j*.111-.5*h*sin(theta),.19+.5*h*cos(theta),0,.068,h,.119,'070618',az=theta)
      b(-.164+j*.111-h*sin(theta),.186+h*cos(theta),0,.071,.128,.118,'070618',az=theta+.244)
     b(-.264,.059,0,.112,.337,.137,'100a20',az=.781)
    cam((.628,2.246,4.33),(1.211,2.132,.248),53,(.899,2.225,4.091),(1.328,2.193,.218))
    flash=.069*P
    for at0 in [133.705,134.068,134.445]:
     R=(t-at0)*1.064
     if 0<R<.362:
      for a in range(39):q(1.919+R*sin(a*.1611),2.244+R*cos(a*.1611),-.362,.016,.015,.014,'74dbef',1.4)
 if k=='speaker':
  style.update(amb=(.884,.226,.297),rad=4)
  p=.5+.5*sin(t*6)
  light(0,(0,2.04,.29),(2.151,.363,.169));light(1,(0,3.31,-.331),(.993,.157,.191))
  if n=='static':
   cam((-1.199,1.441,3.31),(0,2.143,-1.745),63,(.19,2.528,1.784),(0,2.297,-1.692))
   for j in range(11):q(-1.148+.226*j,1.14,-1.619,.132,.071+.468*pulse(t,[95.813,95.944,96.22],.093)*abs(sin(38*t+j)),.081,'fff67c',1.87)
  else:
   digits(d,0,1.122,-1.604,14,.613,'ffecb5',2.051)
   for j in [-1,1]:ba(j*.998,1.117,-1.621,.184,.184,.169,'ff2322',1.5+p)
   cam((.022,1.741,2.875),(0,1.943,-1.721),64,(.012,1.832,1.657),(0,1.597,-1.759))
  flash=.047*p
 if k=='stairs':
  z=-2.849+(t-109.749)*1.806;y=z*.481+.087
  person1(0,y,z,'kid',walk=.714,arm=1.363,other=1.363,prop='cake',mood=-1)
  light(0,(-1.198,y+3,z+2.241),(1.437,.946,.517))
  if n=='run':cam((.397,y+1.328,z-3.927),(0,y+1.169,z),58,(-.476,y+1.294,z-3.448))
  else:cam((-.728,y+2.07,z+3.657),(0,y+1.279,z+.42),61,(.091,y+2.101,z+3.251))
 if n=='black':fade=0
 return fixed(k),d.freeze(),camera,style,t,*caption(t),fade,flash
```

### File / scenery.py
```python
from film import *
def join(a,b):
 return {k:np.concatenate([j[k] for j in (a,b) if k in j],0) for k in sorted(set(a)|set(b))}
def valley(d):
 q=d.q;R=random.Random(3972)
 def bend(x):return 24+3.1*sin(x*.154)+2.5*cos(x*.063)
 for i in range(-83,84):
  z=bend(i);v=-atan2(bend(i+.5)-bend(i-.5),1)
  q(i,.043,z,2.1,.119,6.53,'0766ad',.305,yaw=v)
  for j in [-1,1]:
   q(i,.086,z+j*3.116,1.673,.163,.417,'719671',yaw=v)
   for m in range(2):
    q(i+R.random()-.5,.112,z+j*R.random()*2.744,.158+.762*R.random(),.014,.039,'4bb5ea',.447,yaw=v)
  if i%7==0:
   for j in [-1,1]:tree(d,i,.05,z+4.9*j,R.uniform(4.1,8.2))
 for x in [-30,0,26]:
  z=bend(x)
  with d.pose(x,0,z):
   for j in range(-10,11):
    y=1.102-.0091*j*j
    q(0,y,.48*j,3.611,.328,.58,'8a8787')
    for sg in (-1,1):
     q(1.723*sg,y+.287,.48*j,.231,.581,.58,'6b5d58')
     if j%5==0:
      q(1.723*sg,y+1.146,.48*j,.123,1.06,.119,'31211e')
      q(1.723*sg,y+1.669,.48*j,.251,.39,.251,'ffb84a',1.705)
     if abs(j) in (5,9):q(1.421*sg,y*.55,.48*j,.654,y,.763,'655956')
 for i in range(88):
  x=R.uniform(-62,62);z=R.uniform(33,48)
  if abs(x)>2.5:tree(d,x,0,z,R.uniform(4.3,13.76))
 for i in range(130):
  tree(d,R.uniform(-90,90),0,R.uniform(-69,-46),R.uniform(5,15))
 for k in [-1,1]:
  for i in range(17):
   peak(d,k*R.uniform(62,81),R.uniform(4,13),R.uniform(-65,44),R.uniform(31,47),R.uniform(27,43),'142e7a')
 for i in range(13):
  peak(d,-60+10*i,8,68,39,28+9*cos(i*2.7),'19408a')
 for k in (-1,1):
  for i in range(6):
   tree(d,k*(7.91+.54*sin(i)),0,6.66+i*2.632,R.uniform(3.8,6.478))
def props(d,kind):
 q=d.q;b=d.b;cy=d.cyl
 # Wall-mounted shelf, books, clay planters, ceiling rafters and photographs.
 for sg in [-1,1]:
  with d.pose(4.901*sg,0,1.15,-sg*pi/2):
   b(0,2.402,0,2.441,.127,.626,'612b16',-1)
   for k,h in enumerate([.568,.696,.612,.652,.559]):
    book=['093b72','992022','186746','c95315','932746'][k]
    b(-.971+.145*k,2.466+h*.5,.136,.132,h,.241,book)
    q(-.971+.145*k,2.549,.258,.136,.04,.03,gold)
   cy(.738,2.646,.094,.381,.366,.35,'cc5321')
   for i in range(7):
    d.ball(.727+.16*cos(i*2.1),2.961+.081*sin(i*2.72),.114+.14*sin(i*2.1),.232,.357,.18,'2c9828',-2,az=i*.652)
   for v in (-1,1):
    b(2.212*v,3.21,.123,1.237,1.502,.155,'542622',-1)
    q(2.212*v,3.21,.217,1.094,1.369,.039,'ffe4c3')
    q(2.212*v,3.226,.249,.968,1.181,.039,'084e9f')
    d.ball(2.212*v-.19,3.454,.299,.274,.274,.027,'ffe097',.452)
    b(2.212*v,2.934,.318,.71,.568,.022,'185963',az=.327*v)
 if kind in ('glass','bed','day','rail','kitchen'):
  q(0,2.604,7.07,10.411,5.284,.181,'a56236',-1)
  for a in [-4.44,-2.56,2.56,4.44]:q(a,2.618,6.913,.178,5.285,.134,'4f250a',-1)
  b(0,1.743,6.867,2.381,3.494,.18,'3c1b0e')
  b(0,1.676,6.73,2.104,3.353,.122,'157074')
  for j in range(2):b(0,.94+j*1.497,6.625,1.815,1.304,.063,'154249')
  d.ball(-.776,1.576,6.453,.206,.206,.178,gold,.3)
  if kind=='rail':
   for k in [-1,1]:d.star(k*.34,2.023+.17*k,6.493,.521,.521,.065,'ffd446',1.063,az=k*.39)
 if kind=='kitchen':
  for j in [-1,1]:
   cy(.627*j,1.255,1.125,.116,.071,.109,'848e97')
   q(.627*j,1.23,1.527,.055,.06,.74,'999fba')
 if kind in ('bed','rail','day'):
  for a in [-1,1]:
   b(a*1.151,4.391,-2.673,2.339,.083,.145,brass)
   for i in range(6):
    x=a*(.122+i*.409)
    h=.163+.156*sin(i*.56)
    q(x,4.39-.5*h,-2.692,.018,h,.019,'392519')
    d.ball(x,4.39-h,-2.694,.084,.089,.093,'ffc466',1.735)
 if kind=='stairs':
  for j in range(-2,4):
   for sg in [-1,1]:
    with d.pose(sg*2.147,j*.913,j*1.963,-sg*pi/2):
     b(0,2.712,0,.88,1.117,.091,'3a1a0b')
     q(0,2.717,.063,.736,.98,.066,'eace93')
     q(0,2.714,.116,.612,.873,.051,'13467b')
     d.star(0,2.779,.145,.412,.41,.04,'ffb941',.375,az=.15)
     b(-.846,2.431,.044,.111,.56,.096,'6c340e')
     d.ball(-.846,2.554,.174,.185,.316,.171,'ffc55e',1.664)
@lru_cache(None)
def enriched(kind):
 d=Batch()
 if kind in ('town','home'):valley(d)
 if kind in ('bed','glass','kitchen','rail','day','stairs'):props(d,kind)
 return join(fixed(kind),d.freeze())
@lru_cache(None)
def extra():
 d=Batch();valley(d);return d.freeze()
```

### File / glide.py
```python
from film import *
from scipy.interpolate import PchipInterpolator
@lru_cache(None)
def world():
 d=Batch()
 town(d)
 # Behind the stationless train there is a town. Clear the lane under the train and the footprint of the hero home.
 for k in d.data:d.data[k]=[r for r in d.data[k] if not (abs(r[0])<9 and -5<r[2]<5 and r[1]>.11)]
 with d.pose(0,4.831,11.173,pi):
  house(d,0,0,0,2.51,'ffefe0','145ab2',True,True)
  d.q(0,-2.401,0,10,4.861,8.7,'e7b884')
  for j in [-4.84,-2.24,0,2.24,4.84]:d.q(j,-2.401,4.365,.25,4.871,.271,'572a11',-1)
  for j in [-3.57,-1.214,1.214,3.57]:
   d.b(j,-2.329,4.433,1.617,2.621,.189,'391c10')
   d.b(j,-2.331,4.536,1.276,2.204,.061,'ffaf4c',1.286)
   d.q(j,-2.36,4.618,1.42,.099,.079,'592712')
  d.q(0,-.102,4.511,10.4,.433,.449,'57230c')
 with d.pose(0,10.394,4.941,pi):
  for i in range(9):d.q(0,-.117,-1.19+i*.247,4.885,.205,.233,'9f4520',-1)
  for j in [-1,1]:
   if j>0:d.b(j*2.404,.39,-.188,.135,.924,2.031,'71381c',-1)
   if j>0:d.q(j*2.403,.893,-.188,.191,.154,2.098,'ffa82a',.391)
   d.b(j*1.217,1.724,.813,.104,3.451,.129,'613110',-1)
   d.b(j*1.268,1.739,.85,.032,3.481,.044,'e6b454',.238)
  for h in [.816,3.481]:d.b(0,h,.809,2.514,.127,.168,'69431c',-1)
  for j in range(2):d.q(-.922+j*.042,2.181,.806,.013,2.506,.022,'9fb6dd',.606,az=-.192)
  d.q(0,1.451,-.883,2.009,2.741,.114,'122953')
  for j in [-1,1]:
   d.b(j*1.299,1.521,-.834,.436,2.929,.164,'103b86')
   d.b(j*1.112,1.521,-.828,.098,2.952,.204,'1446b7')
   d.b(j*.942,2.78,-.781,.1,.5,.127,'ffbf4e',1.644)
 for i in range(13):
  tree(d,-9.417+3*i,0,17,6+2*sin(i))
 for i in range(15):
  peak(d,56,5,-60+9*i,34,27+9*sin(i*2.24),'1a328d')
  peak(d,-60,5,-60+9*i,38,36+9*cos(i*2.24),'142a6d')
  peak(d,-60+9*i,5,49,43,34+12*sin(i*2.39),'183579')
 return d.freeze()
def path(rows):
 return PchipInterpolator([r[0] for r in rows],[r[1:] for r in rows])
approach=path([
 (46.883,-38,32,36, -8,8,-9,62),
 (47.958,-26,23,18, -5.6,7.89,-3.7,65),
 (49.08,-15.2,16.84,5.841, -1.61,10.01,3.12,72),
 (50.05,-8.11,12.592,2.895,-.412,11.733,2.66,74),
 (50.67,-6.71,11.11,2.592,-.127,12.126,2.68,75)])
sweep=path([
 (50.67,1.45,13.182,4.94,2.558,13.57,1.671,69),
 (51.47,2.029,13.616,4.85,2.538,13.642,1.621,60),
 (52.69,3.392,13.056,4.448,.641,12.755,1.597,62),
 (53.844,1.877,12.147,4.027,.002,12.554,1.622,69),
 (55.011,.464,12.607,3.926,.009,12.511,1.612,65),
 (56.02,-.417,12.781,4.324,-.041,12.478,1.641,64)])
reverse=path([
 (56.02,5.52,13.431,2.33,.31,11.896,4.82,62),
 (57.11,2.852,12.418,2.139,.165,12.088,4.817,61),
 (58.21,1.183,12.063,2.034,-.177,12.067,4.589,68),
 (59.866,-.734,12.462,2.194,-.214,12.138,4.61,69)])
def take(t):
 d=Batch()
 r=approach(t) if t<50.67 else sweep(t) if t<56.02 else reverse(t)
 cam=r[:3],r[3:6],r[6]
 X=2.54-2.63*max(0.,50.66-t)**1.543
 y=10.637
 for i in range(13):
  car(d,X+11.21*i,y,0,13-i,lead=(i==12),detail=i<2)
 q=d.q;b=d.b
 with d.pose(X-5.914,y,0,-pi/2):
  b(0,1.872,.023,3.022,3.132,.148,'7d0c1e')
  for j in [-1,1]:
   b(j*.791,2.168,.125,1.173,1.273,.101,'55131d')
   b(j*.791,2.168,.194,.974,1.111,.066,'ffa936',1.165)
   b(j*.791,2.421,.243,1.042,.058,.052,'562116')
   b(j*1.048,.807,.145,.471,.467,.139,ink)
   d.cyl(j*1.048,.808,.241,.286,.092,.286,'ff3819',1.764,ax=pi/2)
  for h in [1.333,2.944]:q(0,h,.123,3.005,.084,.038,gold,.476)
  digits(d,0,.804,.142,13,.503,'ffda78',1.321)
 P=pulse(t,[58.693,59.033,59.371],.081)
 arm=.19+.911*smooth((t-56.741)/1.5)+.478*P
 person(d,0,10.426,4.993,'max',t,yaw=pi,other=arm,arm=.327,look=-.393*(1-smooth((t-56.111)/1.469))+.08*sin(t*3),reach=.127,mood=1.716 if 55.76<t<57.423 else .76,nod=-.087,steady=True)
 q=d.q;b=d.b
 k=pulse(t,[55.064,55.52],.083)
 with d.pose(X-2.54,y,0):
  q(0,1.911,1.728,1.224,1.254,.012,'ff9e39',1.023)
  for j in range(3):q(-.376+.051*j,1.917,1.761,.015,1.161,.012,'ffe7a5',.861,az=-.19)
  h=.873+.924*smooth((t-53.33)/1.414)+.045*k
  a=max(0.,min(.483,h+.267-1.299))
  if a>.003:
   b(-.041,h+.267-a*.5,1.803+.062*k,.353,a,.055,'421707',.883,az=.083-.122*k)
   if h>1.536:b(-.088,1.304+.5*(h-1.532),1.789+.062*k,.207,h-1.532,.055,'69291a',.868,az=-.121)
  for beat in [55.064,55.52]:
   g=(t-beat)*1.34
   if 0<g<.412:
    for j in range(27):q(-.041+g*sin(.2327*j),1.915+g*cos(.2327*j),1.921,.019,.019,.009,'fff5ca',1.37)
 for beat in [58.693,59.033,59.371]:
  g=(t-beat)*.941
  if 0<g<.323:
   for j in range(29):q(-.57+g*sin(.2167*j),12.017+g*cos(.2167*j),4.091,.015,.015,.011,'ade8ff',1.373)
 style=dict(day=0.,key=(.481,.598,.765),amb=(.46,.531,.819),sun=(-.472,.855,.35),fog=(.052,.168,.46),mist=.00653,rad=28,center=(0,10,0),L0=(.136,13.831,3.198),C0=(1.643,1.035,.564),L1=(-1.27,12.246,4.07),C1=(.294,.521,1.072),L2=(-.34,6.97,4.14),C2=(4.691,2.944,1.23))
 spark(d,t,32,9,5,0,True)
 return world(),d.freeze(),cam,style,t,*caption(t),1.,.049*k+.032*P
```

### File / sync.py
```python
import numpy as np
from scipy.interpolate import PchipInterpolator
import json
T0,G0=json.load(open('timeline.json',encoding='utf8'))
fps=60
N=7800
end=N/fps
back=[0,13.56,23.24,33.04,46.87,59.86,65.64,80.64,94.62,101.08,113.67,119.92,129.42,T0]
dest=[0,12.3,21.7,31.3,44.45,57.2,62.88,77.15,90.38,96.59,108.56,114.64,123.89,end]
to_new=PchipInterpolator(back,dest)
to_old=PchipInterpolator(dest,back)
def new(t):return float(to_new(t))
def old(t):return float(to_old(t))
```

### File / director.py
```python
from scenery import *
import glide
from sync import new,old,N
from scipy.interpolate import CubicSpline
captions=json.load(open('cues.json',encoding='utf8'))
ts=[a for w,a,b in captions]
def word(s):
 j=bisect.bisect_right(ts,s)-1
 if j<0:return '',0
 w,a,b=captions[j]
 if s>b:return '',0
 return w,float(np.interp((s-a)*60,[0,1,2,3,4,5,6,7],[.52,1.09,1.19,1.03,.945,.986,1.015,1.]))
@lru_cache(250)
def spline(keys):
 rows=np.asarray(keys)
 return CubicSpline(rows[:,0],rows[:,1:],bc_type='natural')
@lru_cache(None)
def district():
 return join(glide.world(),extra())
def night():
 return dict(day=0.,amb=(.459,.536,.816),key=(.512,.628,.863),sun=(-.5,.876,.414),fog=(.063,.175,.484),mist=.00771,rad=46,center=(0,3.1,-5),L0=(0,9.52,5.113),C0=(4.292,2.518,1.417),L1=(2.366,12.76,3.26),C1=(1.811,1.096,.543))
def taps(d,t):
 for side,who,marks in [(-1,'jun',[18.13,18.52]),(1,'kid',[19.826,20.10,20.40])]:
  p=pulse(t,marks,.094)
  r=smooth((t-marks[0]+.522)/.411)*(1-smooth((t-marks[-1]-.161)/.481))
  lift=.207+1.004*r+.403*p
  person(d,side*.692,.069,-2.067,who,t,yaw=pi,look=side*.46*(1-r),arm=lift if side<0 else .138,other=lift if side>0 else .129,reach=.106,mood=-1,steady=True)
  for beat in marks:
   k=(t-beat)*1.107
   if 0<k<.272:
    for j in range(25):d.q(side*.203+k*sin(.2513*j),1.425+k*cos(.2513*j),-2.964,.018,.018,.016,'ffc667',1.396)
def wharf(d,t):
 q=d.q;b=d.b
 U=lim((t-64.567)/1.073);jump=4*U*(1-U)
 grab=smooth((t-63.37)/.54)
 x=2.54*smooth((t-60.291)/2.618)
 z=4.953-.461*smooth((t-61.97)/2.434)-2.546*U
 y=10.424+.934*U+1.03*jump
 angle=pi-.721*sin(pi*lim((t-60.415)/2.41))
 person(d,x,y,z,'max',t,yaw=angle,prop='light' if t>63.813 else '',walk=.644*max(0,sin(pi*lim((t-60.291)/2.618))),jump=.882*jump,lean=.302*pulse(t,[64.479],.164)+.238*jump+.37*pulse(t,[63.677],.393),arm=.186+.574*jump,other=.32+.733*grab,look=-.221*cos(t*2.8),nod=-.09+.265*pulse(t,[63.63],.383))
 for k in range(9):car(d,2.54+11.21*k,10.637,0,13-k,smooth((t-60.364)/.909) if k==0 else 0,detail=k<2)
 b(2.76,10.281,5.002,2.268,.218,1.944,'8f461e',-1)
 b(3.88,10.877,5.071,.123,1.161,1.955,'5c2a0b')
 b(3.88,11.481,5.071,.177,.143,2.038,brass)
 b(1.624,10.803,4.593,.741,.773,.774,'86401a',-1)
 b(1.624,11.186,4.593,.801,.113,.819,brass)
 if t<63.813:
  d.cyl(1.648,11.365,4.571,.217,.633,.217,ink,ax=pi/2)
  d.cyl(1.648,11.365,4.277,.267,.187,.267,brass,ax=pi/2)
  d.cyl(1.648,11.365,4.146,.239,.06,.239,'d8b055',.59,ax=pi/2)
 spark(d,t,57,7,7.4,0,True)
def scene(s):
 t=min(T-.0001,max(0,old(s)));n=edit[bisect.bisect_right(starts,t)-1][1]
 d=Batch();flash=0.;fade=1.;camera=None;dy=None
 def fly(*rows):
  nonlocal camera
  z=spline(rows)(t);camera=(z[:3],z[3:6],z[6]);style['bank']=float(z[7])
 def light(j,p,c):style['L'+str(j)]=p;style['C'+str(j)]=c
 def put(z):
  nonlocal base,dy,camera,style,flash,fade
  base,dy,camera,style,_,_,_,fade,flash=z
 def built(k=None):
  put(make(t))
  if k:assign(k)
 def assign(k):
  nonlocal base
  base=enriched(k)
 def custom():
  nonlocal dy
  dy=d.freeze()
 style=night()
 if t<10.42:
  assign('town')
  if t<4.18:
   x=-12.35+6.848*t
   stream(d,x,17.87,0,12)
   fly((0,16.6,35.9,47.8,-14.11,8.847,-9.845,63,-2.05),(1.48,15.98,24.2,30.1,-5.62,11.28,-6.46,62,-.81),(2.85,23.41,17.728,19.24,5.84,14.68,-2.39,64,1.34),(4.18,33.523,14.441,9.67,16.73,16.99,.314,67,.26))
   light(0,(x+6.412,17.78,4.271),(3.93,2.274,1.261))
  elif t<6.54:
   stream(d,22.48+(t-4.18)*9.47,16.368,-1.123,10)
   fly((4.18,-.13,2.221,16.73,-1.88,11.72,-3.995,70,-1.81),(5.187,.386,3.191,10.688,.021,14.312,-2.846,73,.171),(6.54,-.107,6.416,4.619,2.383,17.184,-2.877,76,2.252))
  else:
   x=14.672+9.358*(t-6.54)
   stream(d,x,13.801,0,10)
   fly((6.54,30.341,23.51,11.173,8.318,10.76,-.983,66,2.55),(7.82,19.884,21.216,13.425,1.287,9.135,-.324,65,.76),(9.325,6.335,16.071,17.548,-3.846,9.464,-1.152,68,-1.915),(10.42,-3.018,10.137,13.752,-5.782,11.786,0,69,-1.095))
  spark(d,t,112,21,.04,-1)
  custom()
 elif t<13.56:
  built('bed')
  fly((10.42,2.344,2.028,1.523,1.686,1.934,-1.776,62,-.91),(11.619,1.605,1.756,.733,1.849,1.878,-1.754,58,.17),(12.47,.281,1.919,1.732,1.382,2.201,-2.203,67,1.33),(13.56,-1.136,2.564,3.194,.149,2.459,-2.364,72,.02))
 elif t<17.54:
  assign('bed')
  style.update(rad=8,mist=.007,amb=(.439,.417,.576))
  light(0,(-2.37,3.188,2.532),(1.813,.974,.48));light(1,(0,2.973,-2.734),(2.17,1.291,.527))
  stream(d,7.71+8.63*(t-13.56),1.864,-8.24,7)
  for side,who in [(-1,'jun'),(1,'kid')]:
   v=lim((t-13.56-(.214 if side>0 else 0))/1.783)
   person(d,.64*side,.076,.996-2.376*smooth(v),who,t,yaw=pi,walk=.819*sin(pi*v),look=.264*sin(2*t+.411*side),other=.179+1.911*smooth((t-15.373)/1.294) if side>0 else .183,arm=.226,nod=-.153)
  fly((13.56,-2.706,3.892,6.714,.228,1.538,-.372,73,-1.073),(14.94,-.269,2.296,5.626,.101,1.592,-.804,71,.336),(16.348,1.548,1.613,3.992,.061,1.946,-1.269,73,1.972),(17.54,.708,1.389,2.402,-.182,2.148,-1.906,74,.197))
  custom()
 elif t<21.39:
  assign('glass');taps(d,t);custom()
  style.update(amb=(.559,.471,.525),rad=6)
  light(0,(-2.854,3.461,-3.461),(1.813,1.191,.558))
  light(1,(2.383,2.365,-4.006),(.614,.832,1.347))
  fly((17.54,-2.433,2.689,-7.224,-.44,1.844,-1.954,65,.06),(18.52,-1.363,1.837,-6.182,-.286,1.639,-2.084,64,-.838),(19.456,.113,1.717,-6.146,-.071,1.557,-2.328,66,.716),(20.384,1.317,1.932,-6.135,.234,1.536,-2.121,65,.181),(21.39,2.363,2.447,-6.966,.357,1.541,-1.898,68,-.32))
 elif t<23.24:
  built('glass')
  fly((21.39,-1.649,3.199,-6.435,-.221,1.65,-.892,68,1.35),(22.361,-.193,2.291,-5.551,.067,1.514,-1.236,66,.381),(23.24,.801,1.991,-5.342,-.021,1.665,-1.261,65,-1.161))
 elif t<25.71:
  built('kitchen')
  fly((23.24,-3.698,3.912,5.968,.226,1.429,1.01,69,-1.344),(24.39,-1.69,2.821,5.336,.012,1.61,.913,68,.459),(25.254,.187,2.48,4.468,-.011,1.968,.833,61,1.201),(25.71,.836,2.342,4.217,-.04,1.981,.871,61,.724))
 elif t<27.45 or 29.18<=t<30.89:
  base=district()
  if t<27.45:
   x=2.54-8.634*(1-smooth((t-25.54)/1.24))
   fly((25.71,-22.36,17.737,2.325,-3.834,9.593,2.977,69,-1.647),(26.693,-16.61,12.331,2.066,-1.083,10.731,2.611,67,-.565),(27.45,-12.342,11.428,2.449,-.672,11.061,2.894,68,.027))
  else:
   x=2.54+16.934*(t-29.18)**1.341
   fly((29.18,-7.902,9.374,2.178,-.121,11.629,1.19,75,.242),(30.014,-9.851,12.566,3.368,4.112,10.433,2.228,71,1.921),(30.89,-11.657,17.024,5.883,11.333,8.843,2.916,67,3.1))
   flash=.202*smooth((t-30.613)/.277)
  for i in range(9):car(d,x+11.21*i,10.637,0,12-i,detail=i<2)
  X=x;y=10.637;q=d.q;b=d.b
  with d.pose(X-5.914,y,0,-pi/2):
   b(0,1.872,.023,3.022,3.132,.148,'7d0c1e')
   for j in [-1,1]:
    b(j*.791,2.168,.125,1.173,1.273,.101,'55131d')
    b(j*.791,2.168,.194,.974,1.111,.066,'ffa936',1.165)
    b(j*.791,2.421,.243,1.042,.058,.052,'562116')
    b(j*1.048,.807,.145,.471,.467,.139,ink)
    d.cyl(j*1.048,.808,.241,.286,.092,.286,'ff3819',1.764,ax=pi/2)
   for h in [1.333,2.944]:q(0,h,.123,3.005,.084,.038,gold,.476)
   digits(d,0,.804,.142,12,.503,'ffda78',1.321)
  for j in [-1,1]:
   if t<29.18 or j==1:person(d,.63*j,10.415,4.858,'jun' if j<0 else 'kid',t,yaw=pi,nod=-.153)
  custom()
 elif t<29.18:
  built('bed')
  fly((27.45,2.969,2.681,5.238,-.017,1.675,-1.397,69,-.29),(28.29,1.32,2.218,4.931,-.091,1.936,-1.593,70,.117),(29.18,.305,1.717,4.243,-.119,2.051,-1.504,71,.29))
 elif t<33.04:
  built('bed')
  fly((30.89,-1.882,1.571,2.442,.124,1.606,-1.058,69,1.814),(31.821,-1.293,2.66,4.247,-.084,1.427,-1.015,69,-.594),(33.04,-.187,3.668,6.476,.006,1.382,-.466,72,-1.64))
 elif t<35.98:
  built('day')
  fly((33.04,-.187,3.668,6.476,.006,1.382,-.466,72,-1.64),(34.622,1.926,3.038,6.129,.315,1.251,-.451,71,-.133),(35.98,3.343,2.12,4.931,.612,1.384,.104,68,1.11))
 elif t<37.45:
  built('kitchen')
  fly((35.98,-3.167,2.623,6.421,.347,1.261,.715,71,-.8),(36.84,-1.221,2.855,5.955,.016,1.426,1.088,70,-.08),(37.45,-.19,3.318,5.458,.066,1.434,1.295,69,.79))
 elif t<39.34:
  built('kitchen')
  fly((37.45,-1.451,4.593,2.383,.198,1.197,1.537,69,-1.44),(38.314,-.834,4.021,1.551,.131,1.216,1.674,68,.05),(39.34,-.076,3.863,1.938,.242,1.239,1.772,69,1.74))
 elif t<42.14:
  built('kitchen')
  person(d,0.794,0,2.962,'kid',t,yaw=pi+.259,arm=.352,other=.549,look=.26,nod=-.121)
  dy=join(dy,d.freeze())
  fly((39.34,-.416,2.177,6.261,-.059,1.427,.818,68,1.325),(40.715,-.301,2.149,5.698,.141,1.651,.696,65,.241),(42.14,-.547,2.36,4.779,.107,1.752,.406,64,-.396))
 elif t<46.87:
  base=district();h=.5+.5*cos(3*pi*lim((t-42.14)/3.036))
  style.update(day=h,fog=tuple(mix((.059,.157,.438),(.71,.839,.98),h)),amb=tuple(mix((.399,.456,.701),(.836,.826,.861),h)),sun=(sin(.96*(t-41.781)),.722,.528))
  if t>44.11:
   for j in range(5):car(d,-18.67+(t-44.11)*15.618-11.21*j,10.637,0,j+1,lead=j==0)
  person(d,0,10.426,4.978,'max',t,yaw=pi,nod=-.191,look=.326*sin(t*2.37))
  fly((42.14,32.4,29.236,-25.313,1.004,6.065,10.118,64,1.128),(43.783,21.891,21.616,-8.675,.24,8.867,6.661,66,-1.19),(45.371,12.714,14.243,2.201,.846,10.547,4.42,68,-1.833),(46.87,6.591,11.761,2.239,.122,12.071,3.812,72,-.941))
  custom()
 elif t<59.86:
  put(glide.take(t));base=district()
  style['bank']=1.403*sin(1.537*(t-46.87))
  if t>=56.02:
   fly((56.02,7.31,14.463,2.61,.117,11.591,4.466,69,1.339),(57.324,4.57,12.418,2.097,.113,11.998,4.729,69,.731),(58.554,2.034,11.943,1.983,-.201,11.828,4.717,78,-.843),(59.86,-.885,12.616,2.041,-.16,11.919,4.561,78,-.572))
 elif t<65.64:
  base=district();wharf(d,t);custom()
  if t<63.1:
   if t<61.72:
    fly((59.86,1.386,13.467,5.326,2.547,12.667,1.476,74,-1.128),(60.68,2.496,12.411,5.764,2.654,12.43,1.587,75,.48),(61.72,4.929,11.809,5.911,2.488,12.183,1.604,72,1.183))
   else:
    fly((61.72,-8.689,13.207,2.941,1.526,11.965,3.022,71,1.442),(62.478,-7.618,15.624,2.734,2.12,11.713,3.11,69,2.132),(63.1,-5.621,17.648,2.418,2.443,11.252,3.343,68,2.592))
  elif t<64.32:
   fly((63.1,6.535,13.282,2.315,2.396,11.462,4.678,74,1.521),(63.946,5.742,12.789,2.476,2.172,11.735,4.668,72,.191),(64.32,5.112,12.222,2.23,2.157,11.91,4.551,71,-1.53))
  else:
   fly((64.32,11.032,13.95,3.581,2.466,11.598,2.832,68,1.158),(64.984,9.794,12.277,2.867,2.348,12.464,2.723,68,-.396),(65.64,9.511,11.407,3.324,2.466,12.476,2.183,71,-2.29))
  light(0,(1.785,12.638,2.414),(1.118,.774,.414));flash=.079*pulse(t,[61.17,63.938,65.627])
 elif t<68.8:
  built('hall')
  fly((65.64,.876,.476,7.893,.036,.438,5.575,63,2.678),(66.354,-.159,.852,9.647,.14,1.689,4.403,75,1.263),(67.51,-1.057,2.678,10.154,.169,1.701,2.416,79,-.977),(68.8,-1.31,3.388,8.319,.389,1.506,1.054,77,-1.82))
  style['mist']=.019
 elif t<71.68:
  built('hall')
  fly((68.8,-1.349,1.326,6.681,2.041,1.808,3.728,74,-1.657),(69.86,-.723,1.858,4.747,2.484,1.977,3.969,73,-.448),(70.784,-.36,2.341,3.447,2.245,2.355,4.031,69,1.387),(71.68,.019,2.713,3.236,2.04,2.845,4.097,65,.617))
 elif t<73.77:
  built('hall')
  fly((71.68,.619,1.122,10.621,.116,1.643,3.845,77,.916),(72.882,-.747,1.876,7.684,.207,1.438,1.473,76,-.821),(73.77,-1.187,2.598,5.902,.367,1.484,.174,74,-1.788))
  style['mist']=.014
  light(2,(-.251,1.873,3.749),(1.441,.815,.344))
 elif t<78.66:
  built('hall')
  z=.497-.955*smooth((t-73.77)/2.112)
  p=smooth((t-73.77)/1.781)
  person(d,-.435+.213*p,.041,z,'max',t,yaw=2.641-p*1.159,prop='light',arm=.147+.284*smooth((t-77.46)/1.08),other=1.758-.202*p,look=-.19+.23*p,nod=-.201+.158*smooth((t-75.834)/.873),mood=1.712)
  custom()
  light(0,(1.674,2.792-.859*smooth((t-75.23)/1.096),.091+.213*cos(2.77*t)),(1.965,1.345,.581))
  if t<77.16:
   fly((73.77,-1.305,2.594,5.736,.788,1.556,.279,74,-1.48),(74.966,-1.46,1.877,2.922,.934,1.751,.243,76,.527),(76.07,-.976,3.112,1.286,1.821,2.187,.066,70,1.915),(77.16,.161,3.093,.307,2.013,2.288,.031,68,.469))
  else:
   fly((77.16,1.369,1.24,-3.617,-.222,1.426,-.227,73,1.89),(77.974,1.426,1.568,-3.429,-.112,1.644,-.275,73,.178),(78.66,1.571,1.985,-3.144,-.172,1.733,-.291,69,-1.157))
 elif t<80.64:
  built('glass')
  fly((78.66,-.627,2.842,3.816,.359,1.677,.219,71,-1.876),(79.65,-.285,2.388,3.552,.241,1.736,.024,68,-.096),(80.64,.161,2.188,3.114,.296,1.959,.027,68,.782))
 elif 87.53<=t<90.46:
  base=enriched('town')
  x=6.+(t-87.53)*8.424
  stream(d,x,17.26,23.393,11)
  spark(d,t,138,23,2,23,True)
  light(1,(x+4.76,19,27.075),(2.429,1.562,.928))
  style['rad']=38.;style['center']=(4,11,19)
  fly((87.53,-22.083,14.77,39.643,-6.878,12.051,15.207,64,-2.438),(88.807,-9.89,23.499,40.54,-1.938,10.871,15.742,65,.038),(90.46,10.442,30.272,37.282,5.392,8.368,17.433,69,2.612))
  custom()
 elif t<94.62:
  base=enriched('rail')
  style.update(rad=6,mist=.006,amb=(.468,.414,.556))
  light(0,(-2.926,3.496,2.586),(1.362,1.022,.661))
  light(1,(1.188,2.967,-2.374),(.367,.813,1.744))
  light(2,(.055,2.263,3.431),(1.015,.641,.422))
  entered=smooth((t-81.091)/3.684)
  closer=smooth((t-86.553)/1.642)
  answer=smooth((t-90.618)/1.797)
  girlturn=.186+.562*entered
  person(d,-1.972,.367,1.486,'jun',t,sit=True,yaw=girlturn,arm=.176+.442*answer,other=.117+.204*answer,look=.198*entered+.119*sin(1.682*t),turn=.117*sin(1.579*t),nod=-.119+.134*answer-.085*sin(3.11*t),mood=-.675 if t<85.24 else .837,talk=(.521+.426*sin(26*t)) if 91.79<t<93.843 else 0)
  wmove=.651*sin(pi*lim((t-81.091)/3.684))+.362*sin(pi*lim((t-86.553)/1.642))
  person(d,1.021-.88*entered-.559*closer,.074,5.24-2.925*entered-.332*closer,'max',t,yaw=pi+.394+1.074*entered-.182*closer,walk=wmove,arm=.158+.52*closer+.169*sin(3.146*t)*closer,other=.514+.085*sin(2.721*t),look=.161*entered-.077,nod=.049+.086*closer-.136*answer,talk=.419+.354*sin(t*26) if 87.56<t<90.27 else 0,mood=1.634 if t<83 or t>93.34 else .49,lean=.271*closer)
  if t<84.648:
   fly((80.64,.371,2.137,6.274,-1.548,1.787,1.616,79,-1.489),(81.766,-.735,1.668,6.122,-1.511,1.74,1.454,76,-.752),(83.184,-1.486,1.664,5.296,-1.796,1.747,1.496,72,1.424),(84.648,-1.277,2.116,4.741,-1.972,1.749,1.541,69,.96))
   for side in [-1,1]:d.b(side*(.928+2.644*smooth((t-80.584)/.522)),2.267,5.879,1.86,4.596,.104,'0f5963')
  elif t<87.53:
   fly((84.648,-4.073,3.598,5.742,-.977,1.623,1.448,72,1.28),(85.94,-2.338,2.566,6.378,-.895,1.304,1.511,72,.194),(87.53,-.181,1.386,5.927,-.883,1.619,1.738,76,-1.14))
  elif t<90.46:
   fly((87.53,-2.768,2.941,5.928,-.689,1.681,1.685,69,-1.685),(88.89,-2.119,2.354,5.213,-.581,1.746,1.943,67,-.062),(90.46,-1.918,1.515,4.414,-.49,1.968,1.842,66,.91))
  elif t<92.01:
   fly((90.46,-2.961,2.613,5.876,-1.131,1.639,1.576,73,1.359),(91.231,-2.11,2.331,6.037,-1.293,1.648,1.637,71,.053),(92.01,-1.362,2.037,5.873,-1.217,1.646,1.666,69,-.976))
  else:
   fly((92.01,-.536,1.683,5.146,-1.476,1.631,1.583,70,-1.171),(93.384,-1.186,1.965,5.078,-1.423,1.691,1.566,69,.731),(94.62,-2.44,2.331,5.811,-1.214,1.721,1.716,72,1.615))
  custom()
 elif t<99.11:
  built('speaker')
  d.q(0,2,-2.736,32,36,.41,'4c1b0d',-1)
  d.q(0,-.423,1.629,21,.241,8.441,'592516',-1)
  d.q(0,5.13,1.629,21,.278,8.441,'38150b',-1)
  d.q(0,4.213,-1.889,8.841,.296,.628,'602019',-1)
  d.q(0,.083,-1.936,8.611,.277,.588,brass)
  for jj in (-1,1):
   d.b(jj*2.147,2.643,-1.853,.391,1.692,.417,'fa300a',.843+.648*abs(sin(t*6)))
   for yy in [1.745,3.52]:d.b(jj*2.147,yy,-1.814,.474,.155,.492,'311116')
  d.b(0,3.776,-1.815,.86,.149,.793,'5c230c')
  d.ball(0,3.953,-1.832,.582,.4,.589,'ff2202',1.202+.71*abs(sin(t*7.24)))
  dy=join(dy,d.freeze())
  fly((94.62,-2.816,1.104,5.644,.037,2.167,-1.809,69,-2.143),(95.912,-.812,2.481,4.579,.046,2.167,-1.803,68,-.373),(97.309,.738,2.186,3.812,-.001,1.944,-1.726,66,.97),(99.11,-.122,1.492,2.975,.007,1.708,-1.725,65,.079))
 elif t<101.08:
  built('rail')
  fly((99.11,-2.818,3.647,5.567,-.174,1.639,.152,72,2.741),(100.068,-.313,1.996,5.441,-.042,1.406,.225,74,.473),(101.08,2.238,1.362,4.758,.021,1.678,-.716,76,-2.888))
  light(0,(.091,3.118,.478),(2.157,.091,.03));style['amb']=(.806,.231,.251)
 elif t<103.34:
  built('home')
  base=fixed('home')
  fly((101.08,6.881,19.18,36.814,.29,4.614,8.238,64,-1.831),(102.342,1.181,8.914,25.726,.094,4.493,11.346,62,.541),(103.34,-.643,4.673,19.637,-.042,3.957,11.735,60,1.112))
 elif t<104.87:
  built('rail')
  fly((103.34,-1.682,2.747,5.517,.067,1.882,-1.58,74,1.82),(104.164,.025,2.277,3.327,-.025,2.384,-2.831,72,.432),(104.87,.221,2.63,.771,.036,2.157,-3.743,66,-.904))
 elif t<107.98:
  built('kitchen')
  fly((104.87,-3.602,2.993,5.48,-.302,1.532,.784,71,-1.914),(106.453,-1.158,2.497,5.106,-.098,1.642,.752,67,.264),(107.98,1.486,3.47,4.048,-.13,1.523,1.147,69,1.42))
 elif t<109.75:
  built('kitchen')
  fly((107.98,.751,4.139,2.886,-.156,1.668,1.377,66,2.781),(108.936,-.093,3.828,1.779,-.169,1.728,1.39,69,-1.531),(109.75,-.19,3.563,1.541,-.169,1.802,1.396,69,-2.924))
 elif t<113.67:
  built('stairs')
  z=-2.849+(t-109.749)*1.806;y=z*.481+.087
  if t<111.66:
   fly((109.75,-.847,y+2.291,z-5.13,.052,y+1.257,z+.22,72,-1.699),(110.833,.157,y+1.426,z-4.783,.06,y+1.261,z+.273,73,.132),(111.66,.879,y+1.048,z-4.436,.052,y+1.244,z+.298,75,1.437))
  else:
   fly((111.66,1.013,y+2.981,z+4.769,0,y+1.123,z+.42,69,1.069),(112.647,-.164,y+2.172,z+4.297,0,y+1.304,z+.423,68,-.12),(113.67,-.884,y+1.629,z+3.89,.033,y+1.35,z+.294,69,-1.273))
  light(0,(-1.217,y+2.77,z+1.811),(1.523,1.067,.619))
 elif t<119.92:
  built('rail')
  if t<115.90:
   fly((113.67,-2.991,3.214,5.114,-.116,1.29,.614,77,-2.419),(114.741,-.471,2.774,5.459,.067,1.438,.557,74,.041),(115.9,1.69,1.682,4.952,-.211,1.547,.532,72,1.973))
  else:
   fly((115.90,.394,2.093,4.537,-.216,1.611,.527,72,1.492),(117.98,.057,1.715,4.229,-.192,1.59,.517,71,-.112),(119.92,-1.831,2.226,4.834,-.114,1.58,.528,69,-1.577))
 elif t<125.26:
  built('glass')
  if t<121.34:
   # A reverse over the roofs to the childhood window.
   fly((119.92,1.591,3.484,-10.892,.012,1.648,-2.642,58,1.432),(120.71,.819,2.648,-8.389,-.026,1.724,-2.537,59,.138),(121.34,.015,1.947,-6.391,-.006,1.731,-2.315,61,-.432))
   for side in [-1,1]:
    d.q(side*3.179,1.983,-3.105,4.632,11.462,.321,'f4c691')
    d.q(side*1.19,1.799,-3.301,.429,2.271,.171,'b31a26')
    for j in range(5):d.q(side*1.193,.959+.415*j,-3.404,.422,.061,.042,'851225')
   for j in [-1,1]:
    d.b(j*2.146,1.811,-3.261,.161,10.195,.221,'562813',-1)
    d.b(0,1.863+j*1.761,-3.281,9.816,.168,.191,'522511',-1)
    d.b(1.599*j,1.69,-3.272,.142,.463,.189,'ffb133',1.478)
   d.q(0,-1.491,-3.105,2.665,4.491,.351,'d48953')
   d.q(0,5.737,-3.108,2.051,5.733,.31,'eac6a4')
   d.b(0,2.993,-3.271,2.901,.182,.254,'622613')
   d.b(0,.635,-3.257,1.964,.186,.377,'5f3021')
   for idx in range(11):d.ball(.161*(idx-5),.801,-3.395,.184,.171,.16,'be102a' if idx%2 else '409a13')
   dy=join(dy,d.freeze())
  else:
   fly((121.34,.015,1.947,-6.391,-.006,1.731,-2.315,61,-.432),(122.908,-1.217,1.838,-5.105,.006,1.556,-2.21,66,-1.564),(124.411,.371,1.538,-4.964,.217,1.483,-2.374,64,.087),(125.26,1.31,2.13,-5.031,.163,1.383,-2.431,64,1.688))
 elif t<129.42:
  built('rail')
  if t<127.22:
   fly((125.26,.104,4.636,2.994,.012,1.471,.471,71,2.673),(126.313,-.107,3.92,1.887,.017,1.382,.582,69,.341),(127.22,-.392,3.331,2.601,.061,1.371,.566,71,-1.139))
  else:
   fly((127.22,-2.028,1.488,4.533,-.031,1.472,.529,69,-1.382),(128.061,-.277,1.821,5.367,.003,1.39,.558,71,-.259),(129.42,2.166,2.645,5.805,.084,1.344,.52,73,1.672))
 elif t<134.81:
  built('rail')
  fly((129.42,2.166,2.645,5.805,.084,1.344,.52,73,1.672),(130.743,1.022,1.964,5.037,.324,1.537,.496,68,.678),(132.334,.247,1.813,4.671,.739,1.806,.341,63,-1.303),(133.715,.417,2.187,4.44,1.161,1.932,.156,59,-1.324),(134.81,.631,2.32,4.311,1.299,2.051,.032,57,-.378))
 else:
  built()
 return base,dy,camera,style,t,*word(s),fade,flash
```

### File / timeline.json
```json
[135.58333333333334,[[["In",0.1901,0.3615],
["my",0.345,0.627],
["town",0.5883,0.981],
["there's",1.2963,1.6669],
["a",1.5839,1.7332],
["train",1.7166,2.1978],
["that",2.1591,2.3969],
["runs",2.3361,2.6403],
["across",2.5795,3.0164],
["the",2.9777,3.1934],
["sky",3.1326,3.6138]],
[["No",4.3145,4.5302],
["tracks",4.5136,5.0391],
["No",5.3765,5.57],
["station",5.5535,6.101]],
[["Just",6.6154,6.9196],
["twelve",6.8809,7.3842],
["red",7.3455,7.6497],
["carriages",7.611,8.2692],
["gliding",8.4517,9.0435],
["over",9.0048,9.309],
["our",9.2703,9.486],
["rooftops",9.403,10.0612],
["at",10.0446,10.2382],
["exactly",10.1552,10.9019],
["eleven",10.9074,11.3886],
["fifty-nine",11.372,12.0745],
["every",12.2349,12.5833],
["night",12.5004,12.7382]],
[["When",13.7287,13.9665],
["I",13.8835,14.0329],
["was",13.9499,14.1877],
["little",14.1269,14.5196],
["my",14.8791,15.0948],
["sister",15.0119,15.4267],
["June",15.388,15.7364],
["and",15.6535,15.847],
["I",15.8083,15.9798],
["used",15.9189,16.201],
["to",16.0959,16.2895],
["count",16.2065,16.5329],
["the",16.472,16.6656],
["windows",16.6048,17.1523]],
[["She'd",17.6225,17.9267],
["tap",17.8437,18.17],
["twice",18.1313,18.524],
["on",18.4853,18.6568],
["the",18.5738,18.7674],
["glass",18.6844,19.1435],
["and",19.2375,19.4311],
["I'd",19.4145,19.6523],
["tap",19.5473,19.8736],
["three",19.857,20.1612],
["times",20.0782,20.4709],
["back",20.4101,20.7143]],
[["It",21.5293,21.7008],
["was",21.5957,21.8114],
["our",21.7284,21.9441],
["secret",21.8612,22.276],
["knock",22.193,22.4972]],
[["Then",23.455,23.7592],
["on",24.2293,24.4008],
["my",24.3399,24.5556],
["ninth",24.5169,24.8875],
["birthday",24.8488,25.4185],
["the",25.8665,26.06],
["train",25.9992,26.3255],
["stopped",26.3532,26.8123]],
[["Just",27.6066,27.8887],
["for",27.8058,28.0436],
["a",27.9827,28.1321],
["second",28.0712,28.4861]],
[["And",29.3089,29.5025],
["when",29.3974,29.6353],
["it",29.5523,29.7238],
["started",29.6408,30.0556],
["moving",29.9948,30.3875],
["again",30.3266,30.6751],
["June",31.1452,31.4937],
["was",31.4107,31.6485],
["gone",31.5877,31.8698]],
[["The",33.2139,33.4296],
["next",33.3466,33.6287],
["morning",33.59,34.0269],
["her",34.298,34.5358],
["bed",34.475,34.7349],
["was",34.6962,34.934],
["gone",34.8511,35.1774],
["too",35.1165,35.3986]],
[["Mom",36.25,36.5763],
["asked",36.5376,36.8197],
["me",36.7367,36.9303],
["why",36.8695,37.1294],
["I'd",37.0465,37.3064],
["set",37.2456,37.5055],
["an",37.4447,37.6162],
["extra",37.5996,37.9923],
["plate",37.9757,38.3241],
["for",38.2412,38.479],
["breakfast",38.4181,38.9878]],
[["She",39.458,39.6737],
["didn't",39.6128,39.8949],
["even",39.8119,40.1162],
["remember",40.0332,40.5586],
["having",40.542,41.0232],
["a",40.9181,41.0675],
["daughter",40.9624,41.2666]],
[["For",42.3886,42.6264],
["six",42.6541,42.9583],
["years",43.0081,43.4671],
["I",43.6054,43.7547],
["stayed",43.716,44.1087],
["up",44.0479,44.2193],
["every",44.3797,44.7503],
["night",44.7116,44.9937],
["counting",45.1319,45.6131],
["those",45.5302,45.8123],
["windows",45.7514,46.299]],
[["Last",47.0219,47.3482],
["night",47.3095,47.6137],
["for",47.8404,48.0562],
["the",47.9732,48.211],
["first",48.1502,48.4986],
["time",48.4599,48.8526],
["I",49.3227,49.4721],
["counted",49.4334,49.8482],
["a",49.8095,49.9588],
["thirteenth",49.9422,50.6004],
["carriage",50.5838,51.2641]],
[["From",52.2606,52.4763],
["the",52.3712,52.5869],
["last",52.504,52.8303],
["window",52.858,53.2507],
["somebody",53.5881,54.025],
["tapped",53.9863,54.4454],
["twice",54.3845,54.7993]],
[["Without",56.2186,56.5892],
["thinking",56.5283,57.0095],
["I",57.3027,57.452],
["tapped",57.4133,57.7838],
["three",57.723,58.0493],
["times",57.9664,58.3369],
["back",58.2319,58.5139]],
[["The",60.0517,60.2674],
["doors",60.2065,60.5771],
["slid",60.5827,60.9975],
["open",60.9588,61.2187],
["right",61.5119,61.8161],
["above",61.7331,62.0815],
["my",61.9986,62.2143],
["balcony",62.1313,62.4577]],
[["I",63.2769,63.4484],
["grabbed",63.3875,63.7581],
["my",63.6751,63.8687],
["flashlight",63.8079,64.4439],
["and",64.4052,64.5988],
["jumped",64.6043,65.0413]],
[["Inside",65.8378,66.4296],
["the",66.6121,66.8057],
["train",66.767,67.0933],
["was",67.0104,67.2482],
["full",67.2758,67.6464],
["of",67.5856,67.757],
["bedrooms",67.6962,68.4429]],
[["Each",68.956,69.2381],
["one",69.2879,69.5257],
["had",69.4649,69.7027],
["a",69.6419,69.7912],
["little",69.7082,70.0567],
["brass",69.9958,70.4107],
["number",70.3941,70.7646],
["on",70.6596,70.831],
["the",70.7259,70.9195],
["door",71.0246,71.4284]],
[["I",71.8636,72.013],
["walked",71.9742,72.3227],
["past",72.2619,72.5882],
["a",72.5495,72.6988],
["hundred",72.7486,73.2077],
["of",73.1247,73.2962],
["them",73.2132,73.4289],
["before",73.4123,73.8271],
["I",73.7442,73.9156],
["found",73.8548,74.1811],
["a",74.1203,74.2696],
["door",74.1866,74.5351],
["with",74.4742,74.7121],
["two",74.7176,74.9776],
["crooked",75.0937,75.5307],
["stars",75.4919,75.9953],
["stuck",75.8902,76.2165],
["to",76.1335,76.305],
["it",76.1999,76.3714]],
[["I",77.3091,77.4585],
["knew",77.464,77.7461],
["those",77.6852,78.0115],
["stars",77.9065,78.5204]],
[["I'd",78.7914,79.0071],
["put",78.9242,79.2062],
["them",79.1012,79.339],
["there",79.256,79.516],
["myself",79.433,79.9585]],
[["June",80.8877,81.2583],
["was",81.1974,81.4131],
["sitting",81.3965,81.7892],
["on",81.7063,81.8999],
["her",81.7948,82.0326],
["bed",81.9496,82.2538],
["still",82.5912,83.0061],
["wearing",82.9231,83.3379],
["that",83.255,83.4707],
["ridiculous",83.4098,84.3114],
["yellow",84.2505,84.599],
["hat",84.5824,84.9087]],
[["She",85.521,85.7367],
["hadn't",85.6758,86.0243],
["aged",86.0298,86.3562],
["a",86.3174,86.4668],
["day",86.4723,86.8208]],
[["I",87.7079,87.8572],
["told",87.8185,88.1227],
["her",88.0397,88.2554],
["I'd",88.1504,88.3882],
["spent",88.3052,88.6315],
["six",88.6813,88.9634],
["years",89.0574,89.5165],
["looking",89.4557,89.8484],
["for",89.8096,90.0254],
["her",89.9092,90.2798]],
[["She",90.6725,90.8882],
["looked",90.8273,91.1537],
["at",91.0707,91.2422],
["me",91.1592,91.3749],
["and",91.3141,91.5077],
["said",91.4468,91.7731],
["But",92.0884,92.3484],
["you",92.5309,92.7245],
["just",92.6636,92.9457],
["left",92.8627,93.1669],
["to",93.1061,93.2776],
["get",93.1946,93.4324],
["the",93.3495,93.5431],
["cake",93.5486,93.8528]],
[["That's",94.8935,95.242],
["when",95.159,95.3747],
["the",95.3139,95.5075],
["speaker",95.4245,95.9057],
["crackled",95.867,96.2376]],
[["Next",97.2689,97.5731],
["stop",97.5123,97.9492],
["number",98.1318,98.4802],
["fourteen",98.4194,99.0554],
["Please",99.3043,99.7192],
["clear",99.6583,99.9846],
["the",99.9238,100.1174],
["window",100.0344,100.4492]],
[["Fourteen",101.27,101.8839],
["was",101.8452,102.0831],
["our",102.1992,102.437],
["house",102.3762,102.791]],
[["Through",103.6296,103.956],
["the",103.873,104.0666],
["glass",103.9836,104.4206],
["I",104.4925,104.6418],
["could",104.5588,104.8409],
["see",104.7358,105.0179],
["Mom",104.9792,105.3498],
["in",105.2889,105.4604],
["the",105.3774,105.571],
["kitchen",105.4881,105.925],
["setting",106.019,106.3896],
["a",106.3066,106.456],
["birthday",106.3951,106.9206],
["cake",106.8597,107.1639],
["on",107.1031,107.2967],
["the",107.2137,107.4073],
["table",107.3243,107.6949]],
[["Nine",108.2535,108.6684],
["candles",108.6518,109.2657]],
[["And",109.9016,110.1173],
["there",110.0122,110.3164],
["I",110.2556,110.427],
["was",110.3883,110.7589],
["running",110.8972,111.2899],
["upstairs",111.229,111.8208],
["carrying",111.8042,112.3518],
["two",112.3131,112.6173],
["slices",112.6007,113.2146]],
[["June",113.8727,114.2432],
["grabbed",114.1824,114.5972],
["both",114.5806,114.8848],
["my",114.8682,115.0839],
["hands",115.0452,115.46]],
[["If",116.0159,116.1874],
["you",116.1265,116.3644],
["see",116.3699,116.6299],
["yourself",116.5912,117.1387],
["she",117.3876,117.6697],
["whispered",117.6088,118.09],
["don't",118.4053,118.7316],
["knock",118.7593,119.1741]],
[["The",120.1306,120.3463],
["little",120.2634,120.5897],
["boy",120.5067,120.8331],
["in",120.7722,120.9437],
["the",120.8607,121.0543],
["window",120.9935,121.4083],
["looked",121.3696,121.7623],
["straight",121.7235,122.2269],
["at",122.1881,122.3817],
["me",122.343,122.5587]],
[["He",123.271,123.4867],
["tapped",123.4258,123.8185],
["twice",123.7356,124.2168]],
[["June",125.4512,125.8217],
["squeezed",125.8051,126.3306],
["my",126.2697,126.4854],
["fingers",126.4467,126.9722],
["Neither",127.3981,127.8129],
["of",127.752,127.9235],
["us",127.8848,128.0784],
["moved",128.0175,128.3438]],
[["Then",129.6188,129.9231],
["right",130.1941,130.4983],
["behind",130.4374,130.8523],
["my",130.8135,131.0514],
["head",131.0127,131.339],
["something",131.6985,132.1576],
["tapped",132.1188,132.5558],
["three",132.5613,132.8655],
["times",132.8489,133.2859],
["back",133.2693,133.6177]]]]
```

### File / cues.json
```json
[["In",0.14400000000000002,0.498],
["my",0.28400000000000003,0.738],
["town",0.504,1.058],
["there's",1.144,1.678],
["a",1.404,1.738],
["train",1.524,2.158],
["that",1.924,2.338],
["runs",2.084,2.5580000000000003],
["across",2.304,2.898],
["the",2.664,3.0580000000000003],
["sky",2.804,3.438],
["No",3.763105655058678,4.157105655058678],
["tracks",3.943105655058678,4.617105655058677],
["No",4.723105655058677,5.0971056550586775],
["station",4.883105655058677,5.577105655058678],
["Just",5.836874996817395,6.310874996817395],
["twelve",6.076874996817395,6.730874996817395],
["red",6.496874996817395,6.970874996817395],
["carriages",6.736874996817395,7.530874996817395],
["gliding",7.496874996817395,8.230874996817395],
["over",7.996874996817396,8.470874996817397],
["our",8.236874996817395,8.630874996817397],
["rooftops",8.356874996817396,9.150874996817397],
["at",8.936874996817394,9.310874996817397],
["exactly",9.036874996817396,9.910874996817395],
["eleven",9.716874996817396,10.350874996817396],
["fifty-nine",10.136874996817397,10.970874996817397],
["every",10.916874996817395,11.430874996817394],
["night",11.156874996817397,11.570874996817395],
["When",12.447709242774303,12.861709242774303],
["I",12.587709242774304,12.921709242774304],
["was",12.647709242774305,13.061709242774304],
["little",12.807709242774303,13.361709242774303],
["my",13.487709242774304,13.881709242774305],
["sister",13.607709242774304,14.181709242774303],
["June",13.947709242774303,14.461709242774305],
["and",14.187709242774304,14.561709242774304],
["I",14.327709242774304,14.681709242774303],
["used",14.427709242774304,14.881709242774305],
["to",14.587709242774304,14.961709242774305],
["count",14.687709242774304,15.181709242774303],
["the",14.927709242774304,15.301709242774304],
["windows",15.047709242774303,15.741709242774304],
["She'd",16.22697276676912,16.70097276676912],
["tap",16.42697276676912,16.92097276676912],
["twice",16.68697276676912,17.24097276676912],
["on",17.00697276676912,17.36097276676912],
["the",17.08697276676912,17.46097276676912],
["glass",17.18697276676912,17.80097276676912],
["and",17.68697276676912,18.06097276676912],
["I'd",17.84697276676912,18.26097276676912],
["tap",17.96697276676912,18.46097276676912],
["three",18.24697276676912,18.72097276676912],
["times",18.44697276676912,19.00097276676912],
["back",18.74697276676912,19.22097276676912],
["It",20.0150850156604,20.369085015660403],
["was",20.075085015660402,20.4690850156604],
["our",20.1950850156604,20.5890850156604],
["secret",20.3150850156604,20.889085015660402],
["knock",20.6150850156604,21.0890850156604],
["Then",21.89879428544602,22.37279428544602],
["on",22.59879428544602,22.952794285446018],
["my",22.69879428544602,23.09279428544602],
["ninth",22.858794285446017,23.39279428544602],
["birthday",23.158794285446017,23.87279428544602],
["the",24.07879428544602,24.452794285446018],
["train",24.19879428544602,24.69279428544602],
["stopped",24.518794285446017,25.132794285446018],
["Just",25.97559351322933,26.42959351322933],
["for",26.15559351322933,26.56959351322933],
["a",26.31559351322933,26.64959351322933],
["second",26.39559351322933,26.96959351322933],
["And",27.64998690356743,28.02398690356743],
["when",27.72998690356743,28.14398690356743],
["it",27.86998690356743,28.22398690356743],
["started",27.94998690356743,28.52398690356743],
["moving",28.26998690356743,28.82398690356743],
["again",28.56998690356743,29.08398690356743],
["June",29.30998690356743,29.82398690356743],
["was",29.54998690356743,29.96398690356743],
["gone",29.70998690356743,30.16398690356743],
["The",31.45685723408088,31.85085723408088],
["next",31.57685723408088,32.03085723408088],
["morning",31.79685723408088,32.39085723408088],
["her",32.43685723408088,32.85085723408088],
["bed",32.59685723408088,33.030857234080884],
["was",32.79685723408088,33.210857234080876],
["gone",32.93685723408088,33.430857234080875],
["too",33.17685723408088,33.63085723408088],
["Mom",34.360798860802646,34.854798860802646],
["asked",34.620798860802644,35.074798860802645],
["me",34.800798860802644,35.174798860802646],
["why",34.92079886080264,35.354798860802646],
["I'd",35.080798860802645,35.51479886080264],
["set",35.260798860802645,35.69479886080265],
["an",35.44079886080265,35.79479886080264],
["extra",35.58079886080265,36.13479886080265],
["plate",35.92079886080264,36.434798860802644],
["for",36.16079886080265,36.574798860802645],
["breakfast",36.32079886080265,37.03479886080264],
["She",37.39469583118503,37.78869583118503],
["didn't",37.534695831185026,37.98869583118503],
["even",37.71469583118503,38.18869583118503],
["remember",37.91469583118503,38.58869583118503],
["having",38.37469583118503,39.00869583118503],
["a",38.71469583118503,39.04869583118503],
["daughter",38.75469583118503,39.22869583118503],
["For",40.16139826998681,40.575398269986806],
["six",40.40139826998681,40.87539826998681],
["years",40.72139826998681,41.33539826998681],
["I",41.261398269986806,41.59539826998681],
["stayed",41.36139826998681,41.91539826998681],
["up",41.66139826998681,42.01539826998681],
["every",41.96139826998681,42.49539826998681],
["night",42.261398269986806,42.71539826998681],
["counting",42.64139826998681,43.27539826998681],
["those",43.00139826998681,43.45539826998681],
["windows",43.20139826998681,43.895398269986806],
["Last",44.585803061410594,45.079803061410594],
["night",44.84580306141059,45.319803061410596],
["for",45.325803061410596,45.719803061410595],
["the",45.445803061410594,45.859803061410595],
["first",45.60580306141059,46.11980306141059],
["time",45.88580306141059,46.43980306141059],
["I",46.66580306141059,46.999803061410596],
["counted",46.765803061410594,47.33980306141059],
["a",47.10580306141059,47.43980306141059],
["thirteenth",47.225803061410595,48.01980306141059],
["carriage",47.80580306141059,48.61980306141059],
["From",49.74067103477379,50.13467103477379],
["the",49.84067103477379,50.23467103477379],
["last",49.96067103477379,50.45467103477379],
["window",50.28067103477379,50.83467103477379],
["somebody",50.940671034773786,51.53467103477379],
["tapped",51.30067103477379,51.91467103477379],
["twice",51.66067103477379,52.23467103477379],
["Without",53.6422934688186,54.1762934688186],
["thinking",53.9222934688186,54.5562934688186],
["I",54.6222934688186,54.9562934688186],
["tapped",54.7222934688186,55.2562934688186],
["three",55.0022934688186,55.4962934688186],
["times",55.2222934688186,55.7562934688186],
["back",55.4622934688186,55.9162934688186],
["The",57.37737523266506,57.771375232665065],
["doors",57.51737523266506,58.05137523266506],
["slid",57.85737523266506,58.43137523266506],
["open",58.19737523266506,58.631375232665064],
["right",58.69737523266506,59.17137523266506],
["above",58.89737523266506,59.41137523266506],
["my",59.137375232665065,59.53137523266506],
["balcony",59.25737523266506,59.75137523266506],
["I",60.557733179556266,60.911733179556265],
["grabbed",60.65773317955627,61.191733179556266],
["my",60.917733179556265,61.29173317955627],
["flashlight",61.03773317955627,61.81173317955626],
["and",61.57773317955627,61.951733179556264],
["jumped",61.75773317955627,62.35173317955627],
["Inside",63.06059976114239,63.79459976114239],
["the",63.760599761142394,64.1345997611424],
["train",63.900599761142395,64.3945997611424],
["was",64.12059976114239,64.53459976114239],
["full",64.3605997611424,64.8945997611424],
["of",64.6405997611424,64.9945997611424],
["bedrooms",64.74059976114239,65.6145997611424],
["Each",66.06078173693,66.51478173693],
["one",66.36078173693,66.77478173693],
["had",66.52078173692999,66.93478173692999],
["a",66.68078173692999,67.01478173693],
["little",66.74078173692999,67.25478173693],
["brass",67.00078173693,67.57478173693],
["number",67.36078173693,67.89478173693],
["on",67.60078173693,67.95478173693],
["the",67.66078173693,68.03478173693],
["door",67.93078173692999,68.49478173693],
["I",68.83135867415186,69.16535867415188],
["walked",68.93135867415185,69.44535867415188],
["past",69.19135867415186,69.68535867415186],
["a",69.45135867415186,69.78535867415187],
["hundred",69.63135867415187,70.24535867415186],
["of",69.97135867415186,70.32535867415187],
["them",70.05135867415186,70.44535867415188],
["before",70.23135867415186,70.80535867415186],
["I",70.53135867415186,70.88535867415187],
["found",70.63135867415187,71.12535867415187],
["a",70.87135867415185,71.20535867415187],
["door",70.93135867415185,71.44535867415188],
["with",71.19135867415186,71.60535867415187],
["two",71.41135867415187,71.84535867415187],
["crooked",71.75135867415186,72.34535867415187],
["stars",72.11135867415186,72.76535867415187],
["stuck",72.47135867415186,72.96535867415187],
["to",72.69135867415186,73.04535867415187],
["it",72.75135867415186,73.10535867415187],
["I",73.9855119261378,74.3195119261378],
["knew",74.1255119261378,74.57951192613781],
["those",74.3255119261378,74.8195119261378],
["stars",74.5255119261378,75.27951192613781],
["I'd",75.38750143402306,75.78150143402307],
["put",75.50750143402306,75.96150143402306],
["them",75.66750143402305,76.08150143402307],
["there",75.80750143402305,76.24150143402306],
["myself",75.96750143402306,76.64150143402307],
["June",77.37396218110116,77.90796218110117],
["was",77.65396218110116,78.04796218110117],
["sitting",77.83396218110116,78.38796218110117],
["on",78.11396218110116,78.48796218110117],
["her",78.19396218110116,78.60796218110117],
["bed",78.33396218110116,78.80796218110116],
["still",78.91396218110116,79.48796218110117],
["wearing",79.21396218110117,79.78796218110116],
["that",79.51396218110116,79.90796218110117],
["ridiculous",79.65396218110116,80.66796218110117],
["yellow",80.41396218110116,80.92796218110117],
["hat",80.71396218110117,81.20796218110117],
["She",81.75397705441955,82.14797705441956],
["hadn't",81.89397705441955,82.40797705441956],
["aged",82.21397705441954,82.70797705441956],
["a",82.47397705441955,82.80797705441955],
["day",82.61397705441955,83.12797705441956],
["I",83.8172400345994,84.1512400345994],
["told",83.91724003459939,84.39124003459939],
["her",84.11724003459939,84.5112400345994],
["I'd",84.21724003459939,84.6312400345994],
["spent",84.35724003459939,84.8512400345994],
["six",84.69724003459939,85.1512400345994],
["years",85.03724003459939,85.6512400345994],
["looking",85.39724003459939,85.9512400345994],
["for",85.71724003459939,86.11124003459939],
["her",85.80724003459939,86.3412400345994],
["She",86.61829883016533,87.01229883016534],
["looked",86.75829883016533,87.25229883016534],
["at",86.97829883016533,87.33229883016534],
["me",87.05829883016533,87.45229883016533],
["and",87.19829883016533,87.57229883016534],
["said",87.31829883016533,87.81229883016533],
["But",87.89829883016533,88.33229883016534],
["you",88.29829883016534,88.67229883016533],
["just",88.41829883016533,88.87229883016533],
["left",88.59829883016533,89.07229883016534],
["to",88.81829883016533,89.17229883016533],
["get",88.89829883016533,89.31229883016533],
["the",89.03829883016533,89.41229883016534],
["cake",89.21829883016532,89.69229883016534],
["That's",90.63030881854866,91.14430881854865],
["when",90.87030881854865,91.26430881854866],
["the",91.01030881854865,91.38430881854866],
["speaker",91.11030881854865,91.74430881854866],
["crackled",91.51030881854865,92.04430881854866],
["Next",92.91232429563458,93.3863242956346],
["stop",93.13232429563459,93.72632429563458],
["number",93.69232429563458,94.20632429563459],
["fourteen",93.95232429563458,94.72632429563458],
["Please",94.75232429563458,95.32632429563459],
["clear",95.07232429563459,95.56632429563459],
["the",95.31232429563458,95.68632429563459],
["window",95.41232429563458,95.98632429563459],
["Fourteen",96.76067987397897,97.51467987397898],
["was",97.28067987397897,97.69467987397898],
["our",97.60067987397898,98.01467987397898],
["house",97.76067987397897,98.33467987397898],
["Through",99.00746797000704,99.50146797000706],
["the",99.22746797000704,99.60146797000705],
["glass",99.32746797000705,99.92146797000706],
["I",99.78746797000704,100.12146797000706],
["could",99.84746797000705,100.30146797000705],
["see",100.00746797000704,100.46146797000705],
["Mom",100.22746797000704,100.76146797000706],
["in",100.50746797000704,100.86146797000706],
["the",100.58746797000704,100.96146797000705],
["kitchen",100.68746797000705,101.28146797000706],
["setting",101.16746797000705,101.70146797000706],
["a",101.42746797000704,101.76146797000706],
["birthday",101.50746797000704,102.18146797000705],
["cake",101.92746797000704,102.40146797000705],
["on",102.14746797000704,102.52146797000705],
["the",102.24746797000705,102.62146797000706],
["table",102.34746797000705,102.88146797000705],
["Nine",103.385614238288,103.95961423828801],
["candles",103.745614238288,104.499614238288],
["And",104.94831820793718,105.34231820793718],
["there",105.04831820793717,105.52231820793719],
["I",105.26831820793718,105.62231820793718],
["was",105.38831820793717,105.92231820793718],
["running",105.84831820793718,106.40231820793718],
["upstairs",106.14831820793718,106.88231820793719],
["carrying",106.66831820793718,107.36231820793718],
["two",107.12831820793718,107.60231820793719],
["slices",107.38831820793717,108.14231820793718],
["June",108.74430314692897,109.27830314692898],
["grabbed",109.02430314692897,109.59830314692897],
["both",109.38430314692897,109.85830314692898],
["my",109.64430314692896,110.03830314692897],
["hands",109.80430314692897,110.37830314692897],
["If",110.8217929134491,111.17579291344911],
["you",110.92179291344911,111.33579291344911],
["see",111.14179291344911,111.5757929134491],
["yourself",111.3417929134491,112.03579291344911],
["she",112.06179291344911,112.5157929134491],
["whispered",112.2617929134491,112.89579291344911],
["don't",112.9817929134491,113.47579291344911],
["knock",113.3017929134491,113.87579291344912],
["The",114.8339198879537,115.2279198879537],
["little",114.9539198879537,115.4479198879537],
["boy",115.1739198879537,115.6679198879537],
["in",115.4139198879537,115.76791988795371],
["the",115.4939198879537,115.8679198879537],
["window",115.6139198879537,116.1879198879537],
["looked",115.9539198879537,116.5079198879537],
["straight",116.2739198879537,116.9279198879537],
["at",116.6939198879537,117.0679198879537],
["me",116.8339198879537,117.2279198879537],
["He",117.92397624921786,118.31797624921786],
["tapped",118.06397624921786,118.61797624921786],
["twice",118.34397624921786,118.97797624921786],
["June",120.00156688613468,120.53556688613469],
["squeezed",120.32156688613469,120.9955668861347],
["my",120.74156688613469,121.1355668861347],
["fingers",120.90156688613469,121.5755668861347],
["Neither",121.76156688613469,122.3355668861347],
["of",122.08156688613468,122.4355668861347],
["us",122.20156688613469,122.5755668861347],
["moved",122.32156688613469,122.81556688613469],
["Then",124.07449441194721,124.54849441194722],
["right",124.59449441194721,125.06849441194721],
["behind",124.81449441194721,125.38849441194722],
["my",125.15449441194721,125.56849441194721],
["head",125.33449441194722,125.82849441194722],
["something",125.95449441194721,126.56849441194721],
["tapped",126.33449441194722,126.92849441194721],
["three",126.73449441194721,127.20849441194721],
["times",126.99449441194722,127.58849441194722],
["back",127.37449441194721,127.88849441194722]]
```
