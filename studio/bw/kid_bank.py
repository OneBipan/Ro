"""Kids-only voice bank (12 and under). No phase-vocoder pitch shifting.
  design --part P --parts N : Qwen3 VoiceDesign kid voices (2 seeds each)
  praat --src DIR           : Praat 'Change gender' (PSOLA pitch + formant together) on young adult voices that are already high
  vc --src DIR --ref WAV    : Seed-VC zero-shot timbre conversion of young adult voices to a designed kid reference
  rank --inp DIR            : quality gate (no echo / weird) + ranked numbered MP3"""
import argparse, os, json, glob, subprocess, re, time
TEXT = "Nobody in my town knew why the lamp turned on at nine. So one night, I went to find out."
KIDS = [
 ("Boy 6 tiny", "A small 6-year-old boy, tiny high voice, innocent and excited, clean close microphone recording, American."),
 ("Boy 7 giggly", "A 7-year-old boy, cheerful high voice, giggly and playful, speaks fast, clean recording, American."),
 ("Boy 8 excited", "An 8-year-old boy, bright high child voice, very excited telling a secret, clean studio recording, American."),
 ("Boy 9 storyteller", "A 9-year-old boy, clear child voice, confident storyteller with suspense and pauses, clean studio recording, American."),
 ("Boy 10 curious", "A 10-year-old boy, natural child voice, curious and amazed, lively, clean studio recording, American English."),
 ("Boy 10 spooky whisper", "A 10-year-old boy telling a spooky mystery, child voice, hushed and nervous but clear, clean recording, American."),
 ("Boy 11 cheeky", "An 11-year-old boy, cheeky and confident child voice, funny storyteller, quick pace, clean recording, American."),
 ("Boy 11 calm narrator", "An 11-year-old boy, calm warm child voice, smooth narrator for a YouTube story, clean studio recording, American."),
 ("Boy 12 YouTuber", "A 12-year-old boy YouTuber narrating a Roblox story, energetic child voice before puberty, expressive, clean recording, American."),
 ("Boy 12 confident", "A 12-year-old boy, clear unbroken child voice, confident and dramatic narrator, clean studio recording, American."),
 ("Girl 9 bright", "A 9-year-old girl, bright sweet child voice, excited storyteller, clean studio recording, American."),
 ("Girl 11 dramatic", "An 11-year-old girl, expressive dramatic child voice, mystery storyteller, clean studio recording, American."),
]
SRC = {  # young adult voices already high (from the 36-voice bank) -> small shifts only
 'qd07': 'Young man 18 hype', 'qd23': 'Sports caster', 'qd11': 'British lad', 'qd12': 'Australian guy', 'qd09': 'Gamer', 'qd03': 'Teen boy 14'}
def jdump(p, d): json.dump(d, open(p, 'w'))
def design(a):
    import torch, soundfile as sf; from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(os.cpu_count()); os.makedirs(a.out, exist_ok=True)
    m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
    jobs = [(i, s) for i in range(len(KIDS)) for s in (0, 1)]
    for k, (i, s) in enumerate(jobs):
        if k % a.parts != a.part: continue
        name, ins = KIDS[i]; torch.manual_seed(500 + 10 * i + s)
        w, sr = m.generate_voice_design(text=TEXT, language="English", instruct=ins)
        sid = f"kd{i:02d}{'ab'[s]}"; sf.write(f"{a.out}/{sid}.wav", w[0], sr)
        jdump(f"{a.out}/{sid}.json", {'id': sid, 'name': f"{name} ({'AB'[s]})", 'engine': 'Qwen3 kid design', 'instruct': ins}); print('ok', sid)
def src_files(d):
    out = {}
    for sid in SRC:
        f = glob.glob(f"{d}/**/{sid}.wav", recursive=True)
        if f: out[sid] = f[0]
    return out
def praat(a):
    import parselmouth, numpy as np; from parselmouth.praat import call
    os.makedirs(a.out, exist_ok=True)
    for sid, f in src_files(a.src).items():
        snd = parselmouth.Sound(f); pitch = snd.to_pitch(); med = call(pitch, "Get quantile", 0, 0, 0.5, "Hertz")
        for tgt, fr in [(285, 1.15), (320, 1.2)]:
            o = call(snd, "Change gender", 75, 600, fr, tgt, 1.0, 1.0)
            oid = f"pr_{sid}_{tgt}"; o.save(f"{a.out}/{oid}.wav", "WAV")
            jdump(f"{a.out}/{oid}.json", {'id': oid, 'name': f"{SRC[sid]} -> kid {tgt}Hz (Praat)", 'engine': 'Praat formant+pitch', 'src_f0': round(med, 1)})
            print('ok', oid, round(med, 1))
def vc(a):
    os.makedirs(a.out, exist_ok=True); refs = sorted(glob.glob(f"{a.ref}/**/kd*.wav", recursive=True))
    pick = [r for r in refs if os.path.basename(r) in ('kd03a.wav', 'kd08a.wav')] or refs[:2]
    for sid, f in src_files(a.src).items():
        if sid not in ('qd07', 'qd23', 'qd11'): continue
        for r in pick:
            rid = os.path.basename(r)[:-4]; od = f"/tmp/vc_{sid}_{rid}"
            subprocess.run(['python', 'inference.py', '--source', os.path.abspath(f), '--target', os.path.abspath(r), '--output', od,
                            '--diffusion-steps', '30', '--inference-cfg-rate', '0.7', '--f0-condition', 'False'], cwd=a.repo, check=False)
            outs = glob.glob(f"{od}/*.wav")
            if outs:
                oid = f"vc_{sid}_{rid}"; subprocess.run(['cp', outs[0], f"{a.out}/{oid}.wav"])
                jdump(f"{a.out}/{oid}.json", {'id': oid, 'name': f"{SRC[sid]} -> kid voice {rid} (Seed-VC)", 'engine': 'Seed-VC conversion'}); print('ok', oid)
def echo_score(y, sr):
    """Late-reflection energy ratio: echo/phasey clips keep energy after word offsets. Lower is cleaner."""
    import numpy as np, librosa
    e = librosa.feature.rms(y=y, frame_length=512, hop_length=128)[0]; db = 20 * np.log10(e + 1e-6); pk = db.max()
    ac = librosa.autocorrelate(y - y.mean(), max_size=int(0.25 * sr)); ac = ac / (ac[0] + 1e-9)
    lag = ac[int(0.03 * sr):]  # repeats 30-250 ms after = echo
    return float(np.max(np.abs(lag))), float(np.mean(db > pk - 45))
def rank(a):
    import torch, librosa, numpy as np, difflib, asyncio, edge_tts
    from faster_whisper import WhisperModel
    os.makedirs(a.out, exist_ok=True)
    mos = torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong", trust_repo=True)
    wh = WhisperModel("small.en", device="cpu", compute_type="int8"); ref = re.sub(r'[^a-z ]', '', TEXT.lower()).split()
    rows = []
    for j in sorted(glob.glob(f"{a.inp}/**/*.json", recursive=True)):
        m = json.load(open(j)); w = j[:-5] + '.wav'
        if not os.path.exists(w) or not m.get('id', '').startswith(('kd', 'pr_', 'vc_')): continue
        y, _ = librosa.load(w, sr=16000)
        s = float(mos(torch.from_numpy(y).unsqueeze(0), 16000).item())
        hyp = re.sub(r'[^a-z ]', '', ' '.join(x.text for x in wh.transcribe(y.astype('float32'), beam_size=1, language='en')[0]).lower()).split()
        acc = difflib.SequenceMatcher(None, ref, hyp).ratio(); ec, busy = echo_score(y, 16000)
        f0 = librosa.yin(y, fmin=120, fmax=600, sr=16000, frame_length=1024); e = librosa.feature.rms(y=y, frame_length=1024, hop_length=256)[0][:len(f0)]
        f = f0[:len(e)][e > e.max() * .15]; med = float(np.median(f))
        kid = 230 <= med <= 420
        ok = acc >= 0.9 and s >= 2.6 and ec < 0.5 and kid
        m.update(wav=w, mos=round(s, 2), acc=round(acc, 3), echo=round(ec, 3), f0=round(med, 1), passed=ok, why=[x for x, c in [('words', acc < .9), ('quality', s < 2.6), ('echo', ec >= .5), ('not-kid-pitch', not kid)] if c])
        m['score'] = round(s * (0.5 + 0.5 * acc ** 2) - 2 * max(0, ec - 0.3), 3); rows.append(m); print(m['id'], m['mos'], m['acc'], m['echo'], m['f0'], ok)
    rows.sort(key=lambda r: (not r['passed'], -r['score']))
    async def say(t, p): await edge_tts.Communicate(t, 'en-US-AvaNeural', rate='+15%').save(p)
    sil = f"{a.out}/sil.wav"; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '0.6', sil])
    os.makedirs(f"{a.out}/each", exist_ok=True); lst = open(f"{a.out}/list.txt", 'w')
    for k, r in enumerate([r for r in rows if r['passed']], 1):
        r['rank'] = k; n = f"{a.out}/n{k:02d}"; asyncio.run(say(f"Number {k}.", n + '.mp3'))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', n + '.mp3', '-ar', '24000', '-ac', '1', n + '.wav'])
        cw = f"{a.out}/each/{k:02d} " + re.sub(r'[^A-Za-z0-9 ._()-]', '', r['name'].replace('->', 'to')) + ".wav"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', r['wav'], '-ar', '24000', '-ac', '1', '-af', 'loudnorm=I=-16:TP=-1.5', cw])
        for p in (n + '.wav', sil, cw, sil, sil): lst.write(f"file '{os.path.abspath(p)}'\n")
    lst.close()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f"{a.out}/list.txt", '-c:a', 'libmp3lame', '-b:a', '160k', f"{a.out}/kid_voices_ranked.mp3"])
    for r in rows: r.pop('wav', None)
    json.dump(rows, open(f"{a.out}/ranking.json", 'w'), indent=1)
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('cmd'); p.add_argument('--part', type=int, default=0); p.add_argument('--parts', type=int, default=1)
    p.add_argument('--out', default='kids'); p.add_argument('--inp', default='kids'); p.add_argument('--src', default='src'); p.add_argument('--ref', default='kids'); p.add_argument('--repo', default='seed-vc')
    a = p.parse_args(); {'design': design, 'praat': praat, 'vc': vc, 'rank': rank}[a.cmd](a)
