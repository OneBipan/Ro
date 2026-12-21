"""Story-driven acting for narrator_m01 (TEST BRANCH ONLY).
The acting follows the script: each line gets a direction from the story, several acted takes are designed,
the take whose delivery best follows the reference narrator ON THE SAME LINE wins (pitch-shape correlation + speed),
then OpenVoice V2's tone-colour converter (MIT) gives it Match 01's timbre while keeping the acting.
prep : Demucs narrator stem + Whisper word times -> per-line reference pitch contour and speed.
act  : Qwen3 VoiceDesign acted takes per line.
vc   : pick per line, convert to Match 01, identity check (ECAPA), per-line MP3s + the whole scene."""
import argparse, os, json, glob, subprocess, re
HERE = os.path.dirname(__file__); ANCHOR = os.path.join(HERE, 'voices/narrator_m01.wav')
ACTOR = "An expressive 10-year-old American boy voice actor, slightly raspy boyish voice, fairly high kid pitch, clean close microphone, YouTube Shorts storyteller"
LINES = [
 ("In this town, Halloween is extremely dangerous.", "ominous hook, leaning in close, hits 'extremely dangerous' hard, fast and gripping"),
 ("At midnight, monsters walk into every house and check every kid.", "creepy and spooky, low tense voice, stretching 'monsters', building fear"),
 ("If you're wearing a costume, they leave you alone.", "quick and lighter, a little relieved, matter-of-fact"),
 ("But if you're not, they take you.", "dark dramatic drop, slower, almost whispering 'they take you'"),
 ("So every year, the whole town lines up outside Mr. Grimm's shop because he sells the best costumes in town.", "fast upbeat explaining, excited about 'the best costumes in town'"),
 ("This year, my mom and I waited in that line for three hours.", "tired and complaining, funny exaggerated groan on 'three hours'"),
 ("When we finally got to the front, mom looked at the price tag and her face went pale.", "building tension, speeding up, worried shock at 'her face went pale'"),
 ("Last year, these were half this price.", "imitating his shocked mom, disbelief and outrage"),
]
SEEDS = [11, 22, 33, 44]
def norm(t): return re.sub(r"[^a-z' ]", '', t.lower()).split()
def contour(y, sr, n=60):
    import numpy as np, librosa
    f0, _, _ = librosa.pyin(y, fmin=100, fmax=650, sr=sr, frame_length=1024); idx = np.arange(len(f0)); ok = ~np.isnan(f0)
    if ok.sum() < 5: return None, 0.0
    st = 12 * np.log2(f0[ok] / np.median(f0[ok])); c = np.interp(np.linspace(0, len(f0) - 1, n), idx[ok], st)
    return c, float(st.std())
def prep(a):
    import numpy as np, librosa; from faster_whisper import WhisperModel
    os.makedirs(a.out, exist_ok=True)
    subprocess.run(['python', '-m', 'demucs', '--two-stems=vocals', '-n', 'htdemucs', '-o', '/tmp/sep', a.ref], check=True)
    voc = glob.glob('/tmp/sep/htdemucs/*/vocals.wav')[0]; y, sr = librosa.load(voc, sr=16000)
    words = [w for s in WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(y.astype('float32'), word_timestamps=True, language='en')[0] for w in s.words]
    toks = [(re.sub(r"[^a-z']", '', w.word.lower()), w.start, w.end) for w in words]; i = 0; out = []
    for text, _ in LINES:
        want = norm(text); seg = []
        while i < len(toks) and len(seg) < len(want): seg.append(toks[i]); i += 1
        if not seg: out.append(None); continue
        t0, t1 = seg[0][1], seg[-1][2]; c, sw = contour(y[int(t0 * sr):int(t1 * sr)], sr)
        out.append({'t0': t0, 't1': t1, 'wps': len(want) / max(t1 - t0, .1), 'swing': sw, 'contour': None if c is None else c.tolist(), 'heard': ' '.join(t[0] for t in seg)})
    json.dump(out, open(f'{a.out}/ref_lines.json', 'w'), indent=1); print(json.dumps([{k: v for k, v in (o or {}).items() if k != 'contour'} for o in out], indent=1))
def act(a):
    import torch, soundfile as sf; from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(os.cpu_count()); os.makedirs(a.out, exist_ok=True)
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
    jobs = [(l, s) for l in range(len(LINES)) for s in SEEDS]
    for k, (l, s) in enumerate(jobs):
        if k % a.parts != a.part: continue
        text, d = LINES[l]; torch.manual_seed(s)
        w, sr = m.generate_voice_design(text=text, language="English", instruct=f"{ACTOR}. Acting: {d}")
        sf.write(f'{a.out}/L{l}_{s}.wav', w[0], sr); print('ok', l, s, flush=True)
def vc(a):
    import numpy as np, librosa, torch, soundfile as sf
    from openvoice.api import ToneColorConverter, OpenVoiceBaseClass
    from speechbrain.inference.speaker import EncoderClassifier
    ref = json.load(open(glob.glob(f'{a.state}/**/ref_lines.json', recursive=True)[0]))
    ec = EncoderClassifier.from_hparams("speechbrain/spkrec-ecapa-voxceleb", savedir="/tmp/ecapa", run_opts={"device": "cpu"})
    def emb(p): y, _ = librosa.load(p, sr=16000); z = ec.encode_batch(torch.from_numpy(y).unsqueeze(0)).squeeze().numpy(); return z / np.linalg.norm(z)
    aemb = emb(ANCHOR)
    tc = ToneColorConverter.__new__(ToneColorConverter); OpenVoiceBaseClass.__init__(tc, 'ckpt/converter/config.json', device='cpu')
    tc.watermark_model = None; tc.version = getattr(tc.hps, '_version_', 'v1'); tc.load_ckpt('ckpt/converter/checkpoint.pth')
    tgt = tc.extract_se([ANCHOR]); os.makedirs(f'{a.out}/lines', exist_ok=True); rows = []; parts = []
    for l, (text, d) in enumerate(LINES):
        r = ref[l] or {}; cands = []
        for p in sorted(glob.glob(f'{a.inp}/**/L{l}_*.wav', recursive=True)):
            y, sr = librosa.load(p, sr=16000); c, sw = contour(y, sr); wps = len(norm(text)) / (len(y) / sr)
            corr = float(np.corrcoef(c, r['contour'])[0, 1]) if c is not None and r.get('contour') else 0.0
            sc = corr + min(sw, r.get('swing', 5)) / 4 - abs(wps - r.get('wps', 4)) / 2; cands.append((sc, p, corr, sw, wps))
        cands.sort(reverse=True); best = None
        for sc, p, corr, sw, wps in cands[:2]:
            o = f'/tmp/vc_{os.path.basename(p)}'; src = tc.extract_se([p]); tc.convert(audio_src_path=p, src_se=src, tgt_se=tgt, output_path=o, tau=0.3)
            sim = float(np.dot(aemb, emb(o))); cand = {'line': l, 'take': os.path.basename(p), 'act_score': round(sc, 3), 'shape_corr': round(corr, 2), 'swing': round(sw, 2), 'wps': round(wps, 2), 'sim_after_vc': round(sim, 3), 'path': o}
            print(cand, flush=True)
            if best is None or sim * 2 + sc > best['sim_after_vc'] * 2 + best['act_score']: best = cand
        rows.append(best); mp = f"{a.out}/lines/{l + 1:02d}.mp3"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', best['path'], '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '44100', '-b:a', '192k', mp]); parts.append(best['path'])
    lst = '/tmp/scene.txt'; gap = '/tmp/gap.wav'; sr0 = sf.info(parts[0]).samplerate; sf.write(gap, np.zeros(int(.12 * sr0)), sr0)
    open(lst, 'w').write(''.join(f"file '{p}'\nfile '{gap}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '44100', '-b:a', '192k', f'{a.out}/Scene.mp3'])
    for r in rows: r.pop('path', None)
    json.dump({'ref': [{k: v for k, v in (o or {}).items() if k != 'contour'} for o in ref], 'picks': rows}, open(f'{a.out}/scene.json', 'w'), indent=1)
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('cmd'); p.add_argument('--part', type=int, default=0); p.add_argument('--parts', type=int, default=1)
    p.add_argument('--out', default='sc'); p.add_argument('--inp', default='sc'); p.add_argument('--state', default='st'); p.add_argument('--ref', default='jobs/halloween20/private/voice20.mp3')
    a = p.parse_args(); {'prep': prep, 'act': act, 'vc': vc}[a.cmd](a)
