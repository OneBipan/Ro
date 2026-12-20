"""Sound design and final mix.
  python sound.py JOB.json picture.mp4 out.mp4
Cues come from the job: explicit "sfx": [{"t": 3.2 | "L2+0.1", "name": "knock" | "cc0_a/door_01.ogg", "gain": -6}]
plus automatic cues from the action (knock hits, flashes, lamp switching on, a cut into an establishing glide).
Rules (story_craft.json + user): sparse, only when the picture shows the event, never filler, no laugh tracks, no synthetic chimes.
Music only when the job supplies a track: music.gain linear (0.20 = the classroom cut level)."""
import os, sys, json, glob, random
import numpy as np, soundfile as sf
from scipy.signal import resample_poly

HERE = os.path.dirname(os.path.abspath(__file__)); SR = 48000
ALIAS = {
    'knock': ['cc0_b/sfx100v2_wood_hit_01.ogg', 'cc0_b/sfx100v2_wood_hit_02.ogg', 'cc0_b/sfx100v2_wood_hit_03.ogg'],
    'swoosh': ['cc0_b/sfx100v2_air_01.ogg', 'cc0_b/sfx100v2_air_02.ogg', 'cc0_b/sfx100v2_air_03.ogg'],
    'pop': ['cc0_a/plop_01.ogg', 'cc0_a/plop_02.ogg'],
    'hit': ['cc0_a/hit_01.ogg', 'cc0_a/hit_02.ogg', 'cc0_a/hit_03.ogg'],
    'switch': ['cc0_a/switch_01.ogg', 'cc0_b/sfx100v2_switch_01.ogg'],
    'door_open': ['cc0_a/door_open.ogg'], 'door_close': ['cc0_a/door_close_01.ogg', 'cc0_a/door_close_02.ogg'],
    'glass': ['cc0_a/glass_01.ogg', 'cc0_a/glass_02.ogg'], 'splash': ['cc0_a/splash_01.ogg', 'cc0_a/splash_02.ogg'],
    'paper': ['cc0_a/paper_01.ogg', 'cc0_a/paper_02.ogg', 'cc0_a/paper_03.ogg'], 'thunder': ['cc0_b/sfx100v2_thunder_01.ogg'],
    'step': ['cc0_b/sfx100v2_footstep_01.ogg', 'cc0_b/sfx100v2_footstep_02.ogg'],
    'step_wood': ['cc0_b/sfx100v2_footstep_wood_01.ogg', 'cc0_b/sfx100v2_footstep_wood_02.ogg', 'cc0_b/sfx100v2_footstep_wood_03.ogg'],
    'boom': ['cc0_a/slam_01.ogg', 'cc0_a/slam_03.ogg'], 'weird': ['cc0_a/weird_01.ogg', 'cc0_a/weird_02.ogg'],
    'amb_night': ['cc0_b/sfx100v2_loop_ambient_01.ogg'], 'amb_day': ['cc0_b/sfx100v2_loop_ambient_02.ogg'], 'amb_water': ['cc0_b/sfx100v2_loop_water_01.ogg'],
}
GAIN = dict(knock=-3, swoosh=-12, pop=-8, hit=-6, switch=-8, boom=-8, step=-16, step_wood=-14, amb_night=-30, amb_day=-30, amb_water=-28)


def load(name, R):
    path = R.choice(ALIAS[name]) if name in ALIAS else name
    y, sr = sf.read(os.path.join(HERE, 'sfx', path), always_2d=True)
    y = y.mean(1)
    if sr != SR:
        from math import gcd
        g = gcd(SR, sr); y = resample_poly(y, SR // g, sr // g)
    return y.astype('f')


def cues(film):
    """Automatic cues read from what the picture does."""
    out = []
    for i, sh in enumerate(film.shots):
        t0 = sh['t'][0]
        if i and sh.get('kind') in ('establish', 'reveal', 'glide'):
            out.append(dict(t=t0, name='swoosh'))
        for a in sum([ac.get('do', []) for ac in sh.get('actors', {}).values()], []):
            if a['do'] == 'knock':
                for h in a.get('hits', [a['t'][0] + .3, a['t'][0] + .6, a['t'][0] + .9]): out.append(dict(t=t0 + h, name='knock'))
            if a['do'] == 'jump': out.append(dict(t=t0 + a['t'][1], name='step', gain=-8))
        for m in sh.get('flash', []): out.append(dict(t=t0 + m, name='knock' if sh.get('flash_sound', 'knock') == 'knock' else sh['flash_sound']))
        for pr in sh.get('props', []):
            ks = pr.get('on')
            if ks:
                for (ta, va), (tb, vb) in zip(ks, ks[1:]):
                    if va < .5 <= vb: out.append(dict(t=t0 + tb, name='switch')); break
    return out


def mix(job_path, picture, out):
    sys.path.insert(0, HERE)
    from film import Film
    f = Film(job_path); j = f.job; R = random.Random(7)
    dur = float(json.loads(os.popen(f'ffprobe -v error -show_entries format=duration -of json "{picture}"').read())['format']['duration'])
    n = int(dur * SR) + SR; fx = np.zeros(n, 'f')
    allc = cues(f) + [dict(c, t=f.tm(c['t'])) for c in j.get('sfx', [])]
    if j.get('auto_sfx') is False: allc = [dict(c, t=f.tm(c['t'])) for c in j.get('sfx', [])]
    speed = 1.0  # picture and voice already on the final clock
    for c in sorted(allc, key=lambda c: c['t']):
        y = load(c['name'], R) * 10 ** (c.get('gain', GAIN.get(c['name'], -8)) / 20)
        a = int(c['t'] / speed * SR); b = min(n, a + len(y)); fx[a:b] += y[:b - a]
    amb = j.get('ambience')
    if amb:
        y = load(amb, R) * 10 ** (GAIN.get(amb, -30) / 20); reps = int(np.ceil(n / len(y))); y = np.tile(y, reps)[:n]
        env = np.minimum(1, np.arange(n) / (SR * 1.5)); fx += y * env
    build = os.path.join(f.dir, 'build'); os.makedirs(build, exist_ok=True)
    sf.write(os.path.join(build, 'effects.wav'), np.clip(fx, -1, 1), SR)
    ins = ['-i', picture]; graph = []; k = 1; tracks = []
    voice = os.path.join(build, 'voice.wav')
    for path, gain in [(voice, 1.0), (os.path.join(build, 'effects.wav'), 1.0), (j.get('music', {}).get('file'), j.get('music', {}).get('gain', .2))]:
        if not path: continue
        p = path if os.path.isabs(path) else (path if os.path.exists(path) else os.path.join(f.dir, path))
        if not os.path.exists(p): continue
        ins += ['-i', p]; graph.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={gain},apad,atrim=duration={dur}[a{k}]'); tracks.append(f'[a{k}]'); k += 1
    graph.append(''.join(tracks) + f'amix=inputs={len(tracks)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89[mix]')
    cmd = ['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(graph), '-map', '0:v:0', '-map', '[mix]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', out]
    import subprocess; subprocess.run(cmd, check=True)
    print(out, len(allc), 'cues', round(dur, 2), 's')


if __name__ == '__main__':
    mix(*sys.argv[1:4])
