"""Narration on GitHub with Kokoro-82M (Apache-2.0, runs on CPU).
  python voice.py sample --text "..." --ref ref.mp3 --out dir      # same line in every male voice + pitch/pace metrics vs the reference
  python voice.py job JOB.json                                     # job lines -> build/voice.wav + build/timing.json (word times, line spans)
Word times come from the model's own token timestamps, so captions sit on the real spoken words.
Speed is applied by the model (job.speed), so voice, captions and picture share one clock."""
import sys, os, json, argparse
import numpy as np, soundfile as sf

SR = 24000
FEMALE = ['af_heart', 'af_bella', 'af_nicole', 'af_sky', 'af_jessica', 'af_river']
MALE = ['am_puck', 'am_echo', 'am_liam', 'am_michael', 'am_adam', 'am_eric', 'am_fenrir', 'am_onyx', 'bm_lewis', 'bm_george', 'bm_daniel', 'bm_fable']
_pipes = {}

def pipe(voice):
    from kokoro import KPipeline
    lang = voice[0]
    if lang not in _pipes:
        _pipes[lang] = KPipeline(lang_code=lang, repo_id='hexgrad/Kokoro-82M')
    return _pipes[lang]

def say(text, voice, speed=1.0):
    """-> audio (float32), words [[w, a, b]] in seconds from the start of this audio."""
    out, words, off = [], [], 0.0
    for r in pipe(voice)(text, voice=voice, speed=speed):
        a = r.audio.detach().cpu().numpy() if hasattr(r.audio, 'detach') else np.asarray(r.audio)
        for tk in (r.tokens or []):
            if tk.start_ts is None or tk.end_ts is None: continue
            w = (tk.text or '').strip()
            if not w or all(c in ',.!?;:"\'-' for c in w):
                if words and w: words[-1][0] += w
                continue
            words.append([w, off + float(tk.start_ts), off + float(tk.end_ts)])
        out.append(a); off += len(a) / SR
    return (np.concatenate(out) if out else np.zeros(1, 'f')).astype('f'), words

def timbre(y, sr):
    import librosa
    m = librosa.feature.mfcc(y=librosa.resample(y, orig_sr=sr, target_sr=16000) if sr != 16000 else y, sr=16000, n_mfcc=20)
    return m[1:].mean(1)

def shift(y, steps, sr=SR):
    """Pitch up/down keeping formants (rubberband via ffmpeg) so it sounds younger, not chipmunk."""
    import subprocess, tempfile
    if not steps: return y
    with tempfile.TemporaryDirectory() as d:
        sf.write(d + '/i.wav', y, sr)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', d + '/i.wav', '-af', f'rubberband=pitch={2 ** (steps / 12):.5f}:formant=preserved', d + '/o.wav'], check=True)
        z, _ = sf.read(d + '/o.wav'); return z.astype('f')

def f0_stats(y, sr):
    import librosa
    y = librosa.resample(y, orig_sr=sr, target_sr=16000) if sr != 16000 else y
    f0, vf, _ = librosa.pyin(y, fmin=70, fmax=500, sr=16000, frame_length=1024)
    f = f0[~np.isnan(f0)]
    if not len(f): return dict(f0=0, spread=0)
    st = 12 * np.log2(f / np.median(f))
    return dict(f0=round(float(np.median(f)), 1), spread=round(float(np.std(st)), 2), voiced=round(float(len(f) / len(f0)), 2))

def sample(a):
    import librosa
    os.makedirs(a.out, exist_ok=True); rows = []
    rt = None
    if a.ref:
        y, sr = librosa.load(a.ref, sr=None, mono=True)
        rows.append(dict(voice='REFERENCE', **f0_stats(y, sr))); rt = timbre(y, sr)
    for v in a.voices.split(','):
        try:
            y0, words = say(a.text, v, a.speed)
        except Exception as e:
            print('skip', v, e); continue
        dur = words[-1][2] - words[0][1] if words else len(y0) / SR
        for st in ([0, 4, 6] if v[1] == 'm' else [0, 2]):
            y = shift(y0, st); name = f'{v}{"_up%d" % st if st else ""}'
            sf.write(os.path.join(a.out, name + '.wav'), y, SR)
            r = dict(voice=name, wps=round(len(words) / max(dur, .1), 2), **f0_stats(y, SR))
            if rt is not None:
                t = timbre(y, SR); r['timbre_dist'] = round(float(np.linalg.norm(t - rt)), 1)
            rows.append(r)
    ref = rows[0] if rows and rows[0]['voice'] == 'REFERENCE' else None
    for r in rows:
        if ref and r is not ref:
            r['f0_gap_semitones'] = round(abs(12 * np.log2(max(r['f0'], 1) / max(ref['f0'], 1))), 2)
            r['score'] = round(r['f0_gap_semitones'] + .15 * r.get('timbre_dist', 0) + 2 * abs(r['spread'] - ref['spread']), 2)
    rows[1:] = sorted(rows[1:], key=lambda r: r.get('score', 0))
    json.dump(rows, open(os.path.join(a.out, 'metrics.json'), 'w'), indent=1)
    for r in rows: print(r)

def job(a):
    j = json.load(open(a.job)); vs = j.get('voice', {})
    voice = vs.get('name', 'am_puck'); speed = j.get('speed', 1.0) * vs.get('rate', 1.0); shift = vs.get('pitch', 0)
    build = os.path.join(os.path.dirname(os.path.abspath(a.job)), 'build'); os.makedirs(build, exist_ok=True)
    t = vs.get('lead', .25); parts = [np.zeros(int(t * SR), 'f')]; words = []; spans = []
    for ln in j['lines']:
        y, ws = say(ln['text'], ln.get('voice', voice), speed * ln.get('rate', 1.0))
        if shift or ln.get('pitch'):
            y = globals()['shift'](y, shift + ln.get('pitch', 0))
        # trim leading/trailing silence so pauses are ours
        nz = np.where(np.abs(y) > .01)[0]; a0, a1 = (nz[0], nz[-1] + 1) if len(nz) else (0, len(y)); y = y[max(0, a0 - 600):a1 + 1200]
        lead = max(0, a0 - 600) / SR
        spans.append([round(t, 3), round(t + len(y) / SR, 3)])
        words += [[w, round(t + s - lead, 3), round(t + e - lead, 3)] for w, s, e in ws]
        parts.append(y); t += len(y) / SR
        gap = ln.get('pause', vs.get('pause', .32)); parts.append(np.zeros(int(gap * SR), 'f')); t += gap
    y = np.concatenate(parts); y = y / max(1e-6, np.abs(y).max()) * .89
    sf.write(os.path.join(build, 'voice.wav'), y, SR)
    json.dump(dict(words=words, lines=spans, duration=round(t, 3), voice=voice, speed=speed), open(os.path.join(build, 'timing.json'), 'w'), indent=1)
    print('voice', voice, round(t, 2), 's', len(words), 'words')

if __name__ == '__main__':
    p = argparse.ArgumentParser(); sub = p.add_subparsers(dest='cmd')
    s = sub.add_parser('sample'); s.add_argument('--text', required=True); s.add_argument('--ref'); s.add_argument('--out', default='voices'); s.add_argument('--voices', default=','.join(MALE + FEMALE)); s.add_argument('--speed', type=float, default=1.1)
    jb = sub.add_parser('job'); jb.add_argument('job')
    a = p.parse_args(); {'sample': sample, 'job': job}[a.cmd](a)
