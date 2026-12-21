"""Emotion bank for the chosen narrator (TEST BRANCH ONLY).
Same voice (narrator_m01) speaking each emotion like a real kid would in that moment.
gen  : Qwen3 VoiceDesign, narrator core description + an acting direction per emotion, several seeds (the anchor seed first).
score: identity = ECAPA similarity to the anchor clip (emotion must not change who is speaking);
       acting = how strongly the delivery moves (pitch swing, loudness contrast, speed) in the direction the emotion needs,
       plus a speech-emotion classifier where it has the class (happy / angry / sad / neutral).
Best take per emotion exported as its own short MP3."""
import argparse, os, json, glob, subprocess
V = json.load(open(os.path.join(os.path.dirname(__file__), 'voices/narrator_m01.json')))
ANCHOR = os.path.join(os.path.dirname(__file__), 'voices/narrator_m01.wav')
# emotion: (line, acting direction, classifier target, wants: +1 more / -1 less of [pitch swing, loudness contrast, speed])
EMO = {
 "excited":  ("No way! He actually did it! The whole town is going crazy right now!", "screaming with excitement, hyped, laughing between words, talks very fast", "hap", (1, 1, 1)),
 "scared":   ("Wait... did you hear that? Something is breathing behind the door.", "terrified, whispering, shaky trembling breath, slow nervous pauses", None, (0, -1, -1)),
 "suspense": ("And then, at exactly midnight, every light in town went out. All of them.", "quiet mysterious storyteller, slow, building suspense, dramatic pause before the last words", None, (0, 0, -1)),
 "sad":      ("He waited by the window all night. But nobody came to his party.", "sad and heartbroken, soft voice, slow, almost crying", "sad", (-1, -1, -1)),
 "shocked":  ("WHAT?! The monster was his mom the whole time?!", "completely shocked, yelling in disbelief, voice cracking high", None, (1, 1, 0)),
 "angry":    ("Are you serious? He stole my candy AND blamed it on me?", "angry and annoyed, frustrated kid, punchy loud words", "ang", (1, 1, 0)),
 "funny":    ("So he wore a banana costume. To a monster fight. Genius, right?", "sarcastic and funny, smirking, cheeky timing, little laugh at the end", "hap", (1, 0, 0)),
 "calm":     ("So this is the story of the quietest kid in my town.", "calm friendly storyteller, relaxed, warm, natural pace", "neu", (0, 0, 0)),
}
SEEDS = [V['seed'], 101, 202, 303, 404, 505]
def gen(a):
    import torch, soundfile as sf; from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(os.cpu_count()); os.makedirs(a.out, exist_ok=True)
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
    jobs = [(e, s) for e in EMO for s in SEEDS]
    for k, (e, s) in enumerate(jobs):
        if k % a.parts != a.part: continue
        line, act, _, _ = EMO[e]; ins = f"{V['core']}. Acting: {act}"; torch.manual_seed(s)
        w, sr = m.generate_voice_design(text=line, language="English", instruct=ins)
        sid = f"{e}_{s}"; sf.write(f"{a.out}/{sid}.wav", w[0], sr); json.dump({'id': sid, 'emotion': e, 'seed': s, 'instruct': ins}, open(f"{a.out}/{sid}.json", 'w')); print('ok', sid, flush=True)
def clone(a):
    # identity-safe route: Qwen3 Base clones the anchor (ICL with its transcript) and acts from the line itself
    import torch, soundfile as sf; from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(os.cpu_count()); os.makedirs(a.out, exist_ok=True)
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
    pr = m.create_voice_clone_prompt(ref_audio=ANCHOR, ref_text=V['text'], x_vector_only_mode=False)
    jobs = [(e, s) for e in EMO for s in SEEDS[:4]]
    for k, (e, s) in enumerate(jobs):
        if k % a.parts != a.part: continue
        torch.manual_seed(s); w, sr = m.generate_voice_clone(text=EMO[e][0], language="English", voice_clone_prompt=pr)
        sid = f"clone_{e}_{s}"; sf.write(f"{a.out}/{sid}.wav", w[0], sr); json.dump({'id': sid, 'emotion': e, 'seed': s, 'route': 'base_clone'}, open(f"{a.out}/{sid}.json", 'w')); print('ok', sid, flush=True)
def zclone(a):
    # second identity-safe route: ZONOS3-Mini speaker embedding of the anchor, fast on CPU
    import torch, librosa; from transformers import AutoModel
    torch.set_num_threads(os.cpu_count()); os.makedirs(a.out, exist_ok=True)
    m = AutoModel.from_pretrained("Zyphra/ZONOS3-Mini-hf", trust_remote_code=True).to("cpu")
    y, sr = librosa.load(ANCHOR, sr=24000)
    for e in EMO:
        for s in SEEDS[:4]:
            out = m.generate(EMO[e][0], speaker_audio=torch.from_numpy(y).unsqueeze(0), speaker_sample_rate=sr, seed=s)
            import soundfile as sf; sid = f"zonos_{e}_{s}"; sf.write(f"{a.out}/{sid}.wav", out.waveform.numpy().squeeze(), out.sampling_rate)
            json.dump({'id': sid, 'emotion': e, 'seed': s, 'route': 'zonos_clone'}, open(f"{a.out}/{sid}.json", 'w')); print('ok', sid, flush=True)
def measure(y, sr):
    import numpy as np, librosa
    f0, _, _ = librosa.pyin(y, fmin=100, fmax=650, sr=sr, frame_length=1024); v = f0[~np.isnan(f0)]
    e = librosa.feature.rms(y=y)[0]; db = 20 * np.log10(e[e > e.max() * .05] + 1e-9)
    return float((12 * np.log2(v / np.median(v))).std()) if len(v) > 5 else 0.0, float(np.percentile(db, 95) - np.percentile(db, 30)), float(np.mean(e > e.max() * .1))
def score(a):
    import numpy as np, librosa, torch
    from speechbrain.inference.speaker import EncoderClassifier; from speechbrain.inference.interfaces import foreign_class
    ec = EncoderClassifier.from_hparams("speechbrain/spkrec-ecapa-voxceleb", savedir="/tmp/ecapa", run_opts={"device": "cpu"})
    emo = foreign_class(source="speechbrain/emotion-recognition-wav2vec2-IEMOCAP", pymodule_file="custom_interface.py", classname="CustomEncoderWav2vec2Classifier", savedir="/tmp/emo")
    def emb(y): z = ec.encode_batch(torch.from_numpy(y).unsqueeze(0)).squeeze().numpy(); return z / np.linalg.norm(z)
    ay, _ = librosa.load(ANCHOR, sr=16000); aemb = emb(ay); base = measure(ay, 16000)
    rows = []
    for j in sorted(glob.glob(f"{a.inp}/**/*.json", recursive=True)):
        r = json.load(open(j)); w = j[:-5] + '.wav'
        if 'emotion' not in r or not os.path.exists(w): continue
        y, _ = librosa.load(w, sr=16000); sim = float(np.dot(aemb, emb(y))); mv = measure(y, 16000)
        line, _, tgt, want = EMO[r['emotion']]; wps = len(line.split()) / (len(y) / 16000)
        act = want[0] * (mv[0] - base[0]) / 2 + want[1] * (mv[1] - base[1]) / 6 + want[2] * (wps - 2.85) / 1.5
        out = emo.classify_file(w); labs = [x.lower()[:3] for x in emo.hparams.label_encoder.decode_ndim(torch.arange(4))]
        probs = dict(zip(labs, torch.softmax(out[0][0], -1).tolist())); cls = probs.get(tgt, 0) if tgt else 0
        r.update(sim=round(sim, 3), swing=round(mv[0], 2), contrast=round(mv[1], 1), wps=round(wps, 2), act=round(act, 2), cls=round(cls, 2), wav=w)
        r['score'] = round(sim * 3 + act + cls, 3); r['ok'] = sim >= a.min_sim; rows.append(r); print(r['id'], sim, mv, wps, act, cls, flush=True)
    os.makedirs(f"{a.out}/voices", exist_ok=True); best = {}
    for r in sorted(rows, key=lambda r: (not r['ok'], -r['score'])): best.setdefault(r['emotion'], r)
    for n, e in enumerate(EMO, 1):
        r = best.get(e)
        if r and r['ok']: r['pick'] = True; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', r['wav'], '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '44100', '-b:a', '192k', f"{a.out}/voices/{n:02d} {e.capitalize()}.mp3"])
    for r in rows: r.pop('wav', None)
    json.dump({'anchor': base, 'rows': rows}, open(f"{a.out}/emotion_rank.json", 'w'), indent=1)
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('cmd'); p.add_argument('--part', type=int, default=0); p.add_argument('--parts', type=int, default=1)
    p.add_argument('--out', default='emo'); p.add_argument('--inp', default='emo'); p.add_argument('--min_sim', type=float, default=0.55)
    a = p.parse_args(); {'gen': gen, 'score': score, 'clone': clone, 'zclone': zclone}[a.cmd](a)
