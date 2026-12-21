"""Measure-and-search voice match (TEST BRANCH ONLY).
prep : isolate the narrator from the reference mix (Demucs), transcribe (Whisper), measure a profile:
       speaker embedding (ECAPA), pitch median/p10/p90, pitch movement (semitone sd), brightness, speed (words/s).
gen  : Qwen3 VoiceDesign renders candidates from a plan (description + seed). No cloning, no pitch shifting.
score: every candidate measured the same way; distance to the profile; top ones mutated into the next plan.
Final: best candidates exported as separate MP3s with their numbers."""
import argparse, os, json, glob, random, subprocess, re
AGE = ["a 10-year-old boy", "an 11-year-old boy", "a 12-year-old boy", "a 13-year-old boy whose voice has not changed yet"]
TIMBRE = ["bright clear boyish voice", "slightly nasal boyish voice", "warm mid-range boyish voice", "slightly raspy boyish voice", "crisp light boy voice", "full round boyish voice"]
ENERGY = ["very excited and hyped", "energetic and playful", "dramatic storyteller", "cheeky and funny", "animated with big reactions"]
PITCH = ["medium pitch for a kid", "fairly high kid pitch", "lower kid pitch", "pitch jumping up and down with emotion"]
PACE = ["talks fast", "talks very fast with no pauses", "quick natural pace", "fast with sudden emphasis"]
MIC = ["clean close microphone, American English, YouTube Shorts narrator", "studio microphone, American English, Roblox story YouTuber"]
SLOTS = [("age", AGE), ("timbre", TIMBRE), ("energy", ENERGY), ("pitch", PITCH), ("pace", PACE), ("mic", MIC)]
def desc(g): return f"{g['age'][0].upper()}{g['age'][1:]}, {g['timbre']}, {g['energy']}, {g['pitch']}, {g['pace']}, {g['mic']}"
def rand_gene(rng): return {k: rng.choice(v) for k, v in SLOTS} | {'seed': rng.randrange(10**6)}
def mutate(g, rng):
    n = dict(g); k, v = rng.choice(SLOTS); n[k] = rng.choice(v); n['seed'] = rng.randrange(10**6); return n
def features(path, ecapa):
    import librosa, numpy as np, torch
    y, sr = librosa.load(path, sr=16000)
    f0, _, _ = librosa.pyin(y, fmin=100, fmax=600, sr=sr, frame_length=1024); v = f0[~np.isnan(f0)]
    e = librosa.feature.rms(y=y)[0]; c = librosa.feature.spectral_centroid(y=y, sr=sr)[0]
    emb = ecapa.encode_batch(torch.from_numpy(y).unsqueeze(0)).squeeze().numpy(); emb = emb / np.linalg.norm(emb)
    return {'f0': float(np.median(v)), 'f0p10': float(np.percentile(v, 10)), 'f0p90': float(np.percentile(v, 90)),
            'move': float((12 * np.log2(v / np.median(v))).std()), 'bright': float(np.median(c[e > e.max() * .1])), 'dur': len(y) / sr}, emb
def load_ecapa():
    from speechbrain.inference.speaker import EncoderClassifier
    return EncoderClassifier.from_hparams("speechbrain/spkrec-ecapa-voxceleb", savedir="/tmp/ecapa", run_opts={"device": "cpu"})
def prep(a):
    import numpy as np; from faster_whisper import WhisperModel
    os.makedirs(a.out, exist_ok=True)
    subprocess.run(['python', '-m', 'demucs', '--two-stems=vocals', '-n', 'htdemucs', '-o', '/tmp/sep', a.ref], check=True)
    voc = glob.glob('/tmp/sep/htdemucs/*/vocals.wav')[0]; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', voc, '-ac', '1', '-ar', '24000', f'{a.out}/ref_vocals.wav'], check=True)
    import librosa; y16, _ = librosa.load(f'{a.out}/ref_vocals.wav', sr=16000)
    segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(y16.astype('float32'), word_timestamps=True, language='en')
    words = [w for s in segs for w in s.words]; text = ' '.join(w.word.strip() for w in words)
    # test line = reference's own first ~8 s of words, so prosody numbers compare like for like
    t0 = words[0].start; cut = [w for w in words if w.end - t0 <= 8.5]; line = ' '.join(w.word.strip() for w in cut)
    ref = f'{a.out}/ref_line.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{a.out}/ref_vocals.wav', '-ss', str(t0), '-to', str(cut[-1].end + .1), ref], check=True)
    ec = load_ecapa(); f, emb = features(ref, ec); f['wps'] = len(cut) / (cut[-1].end - t0)
    np.save(f'{a.out}/ref_emb.npy', emb)
    rng = random.Random(1); plan = [rand_gene(rng) for _ in range(a.n)]
    json.dump({'text': text, 'line': line, 'profile': f, 'plan': plan}, open(f'{a.out}/state.json', 'w'), indent=1); print(text, '\n', line, '\n', f)
def gen(a):
    import torch, soundfile as sf; from qwen_tts import Qwen3TTSModel
    st = json.load(open(glob.glob(f'{a.inp}/**/state.json', recursive=True)[0])); os.makedirs(a.out, exist_ok=True)
    torch.set_num_threads(os.cpu_count())
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
    for k, g in enumerate(st['plan']):
        if k % a.parts != a.part: continue
        torch.manual_seed(g['seed']); w, sr = m.generate_voice_design(text=st['line'], language="English", instruct=desc(g))
        sid = f"r{a.round}_{k:02d}"; sf.write(f'{a.out}/{sid}.wav', w[0], sr); json.dump(g | {'id': sid, 'desc': desc(g)}, open(f'{a.out}/{sid}.json', 'w')); print('ok', sid, flush=True)
def score(a):
    import numpy as np, librosa
    st = json.load(open(glob.glob(f'{a.state}/**/state.json', recursive=True)[0])); P = st['profile']
    remb = np.load(glob.glob(f'{a.state}/**/ref_emb.npy', recursive=True)[0]); ec = load_ecapa()
    hist = st.get('history', [])
    for j in sorted(glob.glob(f'{a.inp}/**/r*_*.json', recursive=True)):
        g = json.load(open(j)); w = j[:-5] + '.wav'
        if not os.path.exists(w) or any(h['id'] == g['id'] for h in hist): continue
        f, emb = features(w, ec); y, _ = librosa.load(w, sr=16000)
        f['wps'] = len(st['line'].split()) / max(f['dur'], .1); sim = float(np.dot(remb, emb))
        # distance: identity first, then pitch, movement, brightness, speed (each scaled to ~1 = clearly different)
        d = (1 - sim) * 4 + abs(12 * np.log2(f['f0'] / P['f0'])) / 3 + abs(f['move'] - P['move']) / 2 + abs(f['bright'] - P['bright']) / 600 + abs(f['wps'] - P['wps']) / 1.5
        g.update(f); g.update(sim=round(sim, 3), dist=round(float(d), 3), wav=os.path.relpath(w)); hist.append(g); print(g['id'], round(sim, 3), round(f['f0']), round(d, 3), flush=True)
    hist.sort(key=lambda h: h['dist']); st['history'] = hist
    rng = random.Random(len(hist)); top = [ {k: h[k] for k, _ in SLOTS} | {'seed': h['seed']} for h in hist[:a.keep]]
    st['plan'] = [mutate(top[i % len(top)], rng) for i in range(a.n - len(top))] + [rand_gene(rng) for _ in range(len(top))]
    os.makedirs(a.out, exist_ok=True); json.dump(st, open(f'{a.out}/state.json', 'w'), indent=1)
    subprocess.run(['cp', glob.glob(f'{a.state}/**/ref_emb.npy', recursive=True)[0], a.out])
    if a.final:
        os.makedirs(f'{a.out}/voices', exist_ok=True); allw = {os.path.basename(p): p for p in glob.glob('**/r*_*.wav', recursive=True)}
        for n, h in enumerate(hist[:a.top], 1):
            src = allw.get(h['id'] + '.wav')
            if src: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '44100', '-b:a', '192k', f"{a.out}/voices/Match {n:02d}.mp3"])
        rv = glob.glob(f'{a.state}/**/ref_line.wav', recursive=True)
        if rv: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', rv[0], '-ar', '44100', '-b:a', '192k', f"{a.out}/voices/Reference narrator only.mp3"])
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('cmd'); p.add_argument('--part', type=int, default=0); p.add_argument('--parts', type=int, default=1)
    p.add_argument('--out', default='m'); p.add_argument('--inp', default='m'); p.add_argument('--state', default='m'); p.add_argument('--round', type=int, default=1)
    p.add_argument('--ref', default='jobs/halloween20/private/voice20.mp3'); p.add_argument('--n', type=int, default=48); p.add_argument('--keep', type=int, default=8)
    p.add_argument('--top', type=int, default=8); p.add_argument('--final', action='store_true')
    a = p.parse_args(); {'prep': prep, 'gen': gen, 'score': score}[a.cmd](a)
