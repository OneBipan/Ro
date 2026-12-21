"""Boy variants of Voice 01 (Qwen3 VoiceDesign c13c, 'loud hype Roblox meme storyteller'), TEST BRANCH ONLY.
User: Voice 01 was close but sounds like a girl -> clearly a boy, like the reference. No cloning, no pitch shifting.
Rank: keep boy pitch range (215-300 Hz), clear words, low echo; sort by Resemblyzer closeness to the style reference."""
import argparse, os, json, glob, subprocess, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from voice_cast import TEXT, echo_score, f0med
BASE = "A 12-year-old boy, loud hype child voice, Roblox meme storyteller, big reactions"
VARS = [
 BASE + ", clearly a boy, not a girl, boyish chest voice, medium pitch",
 "A 12-year-old American boy, unmistakably male kid voice, hype Roblox storyteller, big reactions, slightly lower boyish tone",
 "A 13-year-old boy whose voice has not broken yet, energetic Roblox meme narrator, boyish and a bit raspy, big reactions",
 "An 11-year-old boy gamer, tomboyish energy is wrong: this is a boy, warm boyish mid-range voice, excited Roblox storyteller",
]
STYLE = "clean close microphone, YouTube Shorts storyteller, fast energetic pace, expressive, American English"
SEEDS = 8
def design(a):
    import torch, soundfile as sf; from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(os.cpu_count()); os.makedirs(a.out, exist_ok=True)
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
    jobs = [(i, s) for i in range(len(VARS)) for s in range(SEEDS)]
    for k, (i, s) in enumerate(jobs):
        if k % a.parts != a.part: continue
        ins = VARS[i] + ", " + STYLE; seed = 1022 if (i, s) == (0, 0) else 3000 + 100 * i + s; torch.manual_seed(seed)
        w, sr = m.generate_voice_design(text=TEXT, language="English", instruct=ins)
        sid = f"b{i}{s}"; sf.write(f"{a.out}/{sid}.wav", w[0], sr)
        json.dump({'id': sid, 'var': i, 'seed': seed, 'instruct': ins}, open(f"{a.out}/{sid}.json", 'w')); print('ok', sid, flush=True)
def rank(a):
    import torch, librosa, numpy as np, difflib
    from faster_whisper import WhisperModel; from resemblyzer import VoiceEncoder, preprocess_wav
    os.makedirs(f"{a.out}/voices", exist_ok=True)
    wh = WhisperModel("small.en", device="cpu", compute_type="int8"); enc = VoiceEncoder("cpu")
    ry, _ = librosa.load(a.ref, sr=16000); remb = enc.embed_utterance(preprocess_wav(ry, 16000))
    words = re.sub(r'[^a-z ]', '', TEXT.lower()).split(); rows = []
    for j in sorted(glob.glob(f"{a.inp}/**/b*.json", recursive=True)):
        m = json.load(open(j)); w = j[:-5] + '.wav'
        if not os.path.exists(w): continue
        y, _ = librosa.load(w, sr=16000)
        hyp = re.sub(r'[^a-z ]', '', ' '.join(x.text for x in wh.transcribe(y.astype('float32'), beam_size=1, language='en')[0]).lower()).split()
        acc = difflib.SequenceMatcher(None, words, hyp).ratio(); ec = echo_score(y, 16000); f0 = f0med(y, 16000)
        sim = float(np.dot(remb, enc.embed_utterance(preprocess_wav(y, 16000))))
        ok = acc >= .88 and ec < .4 and 215 <= f0 <= 300
        m.update(wav=w, acc=round(acc, 3), echo=round(ec, 3), f0=round(f0, 1), sim=round(sim, 3), passed=ok); rows.append(m); print(m['id'], acc, ec, f0, sim, ok, flush=True)
    rows.sort(key=lambda r: (not r['passed'], -r['sim']))
    for n, r in enumerate([r for r in rows if r['passed']][:a.top], 1):
        r['pick'] = n
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', r['wav'], '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '44100', '-b:a', '192k', f"{a.out}/voices/Boy {n:02d}.mp3"])
    for r in rows: r.pop('wav', None)
    json.dump(rows, open(f"{a.out}/ranking.json", 'w'), indent=1)
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('cmd'); p.add_argument('--part', type=int, default=0); p.add_argument('--parts', type=int, default=1)
    p.add_argument('--out', default='boy'); p.add_argument('--inp', default='boy'); p.add_argument('--ref', default='jobs/halloween20/private/voice20.mp3'); p.add_argument('--top', type=int, default=8)
    a = p.parse_args(); {'design': design, 'rank': rank}[a.cmd](a)
