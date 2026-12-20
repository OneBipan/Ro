"""Cast a kid narrator voice for the Roblox-story style.
design: Qwen3 VoiceDesign, many kid descriptions x seeds (no cloning, no pitch shifting).
rank: gate (echo, clear words, kid pitch, quality) + style closeness to the style reference (Resemblyzer cosine),
      export the best as SEPARATE ~10 s MP3s, one per voice."""
import argparse, os, json, glob, subprocess, re
TEXT = "So there's this kid in my town who never leaves his house. But last night, I saw his window glowing green, and I just had to find out why."
STYLE = "clean close microphone, YouTube Shorts storyteller, fast energetic pace, expressive, American English"
KIDS = [
 "An 11-year-old boy narrating a funny Roblox story, bright clear unbroken voice, slightly nasal, upbeat",
 "A 12-year-old boy YouTuber, confident and cheeky, clear boyish voice, smiling while he talks",
 "A 10-year-old boy telling a mystery to his friends, excited then suspenseful, clear child voice",
 "A 12-year-old boy, energetic gamer kid narrator, crisp boyish voice, punchy delivery",
 "An 11-year-old boy, warm friendly child voice, natural storyteller, light and playful",
 "A 10-year-old boy, high clear voice, curious and amazed, speaks quickly with energy",
 "A 12-year-old boy, smooth confident child voice, dramatic narrator with pauses for suspense",
 "An 11-year-old boy, slightly raspy boyish voice, sarcastic and funny storyteller",
 "A 9-year-old boy, cute bright voice, enthusiastic and expressive storyteller",
 "A 12-year-old boy, clear voice before puberty, calm cool narrator who gets excited at the twist",
 "An 11-year-old boy, animated cartoon-like but natural child voice, very expressive",
 "A 10-year-old boy, soft clear child voice, cozy bedtime storyteller turning spooky",
 "A 12-year-old boy, loud hype child voice, Roblox meme storyteller, big reactions",
 "An 11-year-old boy, clean neutral child narrator voice, professional kid voice actor",
 "A 12-year-old boy, slightly deeper but still childlike voice, confident storyteller",
 "A 10-year-old boy, breathy whispery child voice for secrets, then bright when excited",
]
SEEDS = 3
def design(a):
    import torch, soundfile as sf; from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(os.cpu_count()); os.makedirs(a.out, exist_ok=True)
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
    jobs = [(i, s) for i in range(len(KIDS)) for s in range(SEEDS)]
    for k, (i, s) in enumerate(jobs):
        if k % a.parts != a.part: continue
        ins = KIDS[i] + ", " + STYLE; torch.manual_seed(900 + 10 * i + s)
        w, sr = m.generate_voice_design(text=TEXT, language="English", instruct=ins)
        sid = f"c{i:02d}{'abc'[s]}"; sf.write(f"{a.out}/{sid}.wav", w[0], sr)
        json.dump({'id': sid, 'desc': i, 'seed': s, 'instruct': ins}, open(f"{a.out}/{sid}.json", 'w')); print('ok', sid, flush=True)
def echo_score(y, sr):
    import numpy as np, librosa
    ac = librosa.autocorrelate(y - y.mean(), max_size=int(0.25 * sr)); ac = ac / (ac[0] + 1e-9)
    return float(np.max(np.abs(ac[int(0.03 * sr):])))
def f0med(y, sr):
    import numpy as np, librosa
    f0 = librosa.yin(y, fmin=120, fmax=600, sr=sr, frame_length=1024); e = librosa.feature.rms(y=y, frame_length=1024, hop_length=256)[0]
    n = min(len(f0), len(e)); return float(np.median(f0[:n][e[:n] > e.max() * .15]))
def rank(a):
    import torch, librosa, numpy as np, difflib
    from faster_whisper import WhisperModel; from resemblyzer import VoiceEncoder, preprocess_wav
    os.makedirs(f"{a.out}/voices", exist_ok=True)
    mos = torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong", trust_repo=True)
    wh = WhisperModel("small.en", device="cpu", compute_type="int8"); enc = VoiceEncoder("cpu")
    ry, _ = librosa.load(a.ref, sr=16000); remb = enc.embed_utterance(preprocess_wav(ry, 16000)); rf0 = f0med(ry, 16000)
    words = re.sub(r'[^a-z ]', '', TEXT.lower()).split(); rows = []
    for j in sorted(glob.glob(f"{a.inp}/**/c*.json", recursive=True)):
        m = json.load(open(j)); w = j[:-5] + '.wav'
        if not os.path.exists(w): continue
        y, _ = librosa.load(w, sr=16000)
        s = float(mos(torch.from_numpy(y).unsqueeze(0), 16000).item())
        hyp = re.sub(r'[^a-z ]', '', ' '.join(x.text for x in wh.transcribe(y.astype('float32'), beam_size=1, language='en')[0]).lower()).split()
        acc = difflib.SequenceMatcher(None, words, hyp).ratio(); ec = echo_score(y, 16000); f0 = f0med(y, 16000)
        sim = float(np.dot(remb, enc.embed_utterance(preprocess_wav(y, 16000))))
        ok = acc >= .9 and s >= 3.0 and ec < .4 and 225 <= f0 <= 400
        m.update(wav=w, mos=round(s, 2), acc=round(acc, 3), echo=round(ec, 3), f0=round(f0, 1), style_sim=round(sim, 3), passed=ok)
        m['score'] = round(sim * 4 + s * .5, 3); rows.append(m); print(m['id'], s, acc, ec, f0, sim, ok, flush=True)
    rows.sort(key=lambda r: (not r['passed'], -r['score']))
    used, n = set(), 0
    for r in rows:  # best seed per description first, then extra seeds
        if not r['passed'] or n >= a.top: continue
        if r['desc'] in used and n < len(KIDS): continue
        used.add(r['desc']); n += 1; r['pick'] = n
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', r['wav'], '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '44100', '-b:a', '192k', f"{a.out}/voices/Voice {n:02d}.mp3"])
    for r in rows: r.pop('wav', None)
    json.dump({'ref_f0': round(rf0, 1), 'rows': rows}, open(f"{a.out}/ranking.json", 'w'), indent=1)
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('cmd'); p.add_argument('--part', type=int, default=0); p.add_argument('--parts', type=int, default=1)
    p.add_argument('--out', default='cast'); p.add_argument('--inp', default='cast'); p.add_argument('--ref', default='jobs/halloween20/private/voice20.mp3'); p.add_argument('--top', type=int, default=12)
    a = p.parse_args(); {'design': design, 'rank': rank}[a.cmd](a)
