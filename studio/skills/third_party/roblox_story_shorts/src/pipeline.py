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
