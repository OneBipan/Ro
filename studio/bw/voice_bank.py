"""Voice bank: many candidate narrators, same line, ranked.
  python voice_bank.py design --part P --parts N --out bank   (Qwen3 VoiceDesign, slice of DESIGNS)
  python voice_bank.py presets --out bank                      (Qwen3 CustomVoice + Kokoro + Microsoft edge)
  python voice_bank.py rank --inp bank --out final             (UTMOS naturalness + Whisper accuracy -> ranked mp3)"""
import argparse, os, json, glob, time, subprocess, asyncio
TEXT = "Nobody in my town knew why the lamp turned on at nine. So one night, I went to find out."
DESIGNS = [
 ("Little boy 8", "A little boy about 8 years old, high small voice, very excited and fast, natural American kid."),
 ("Boy 10 curious", "Boy, 10 years old, bright clear voice, curious and amazed, telling a story to friends, American English."),
 ("Boy 12 Roblox storyteller", "Boy, 12 years old, youthful energetic YouTube storyteller voice, confident, fast, playful suspense, American accent."),
 ("Teen boy 14", "Teenage boy, 14, voice just starting to deepen, casual and expressive, a bit sarcastic, American."),
 ("Teen boy 16 chill", "Teenage boy, 16, relaxed cool voice, smooth mid pitch, laid-back storytelling with dry humor, American."),
 ("Girl 10 bright", "Girl, 10 years old, bright sweet voice, excited and animated storytelling, American English."),
 ("Teen girl 15 dramatic", "Teenage girl, 15, expressive and dramatic narrator, quick pace, playful suspense, American."),
 ("Young man 18 hype", "Young man, 18, high-energy YouTuber voice, enthusiastic and punchy, fast pace, American."),
 ("Young man 22 smooth", "Young man in his early twenties, smooth warm voice, calm confident storyteller, natural pauses, American."),
 ("Gamer 20s", "Male gamer in his twenties, lively and loud, reacting with excitement, slightly raspy, American."),
 ("Podcast host 25", "Friendly male podcast host, about 25, clear midrange, conversational and engaging, American."),
 ("British lad 20s", "Young British man in his twenties, witty and cheerful, London accent, lively storytelling."),
 ("Australian guy 20s", "Young Australian man, mid twenties, easygoing and upbeat, natural Aussie accent."),
 ("Trailer voice 40s", "Deep powerful male movie-trailer voice, 40s, slow and dramatic, resonant bass."),
 ("Grandpa 70", "Elderly man, about 70, warm gravelly grandfather voice, gentle and slow, telling a bedtime mystery."),
 ("Horror narrator 30s", "Male horror narrator in his thirties, low hushed voice, tense and creepy, slow with suspenseful pauses."),
 ("Documentary 50s", "Calm authoritative documentary narrator, male, 50s, rich clear voice, measured British accent."),
 ("Mystery radio host", "Mysterious late-night radio host, male, smooth low voice, intimate and intriguing, slow pace."),
 ("Cartoon goofy", "Goofy high-pitched cartoon character voice, male, silly and bouncy, exaggerated expressions."),
 ("Sarcastic comedian", "Male comedian in his late twenties, sarcastic deadpan delivery, quick timing, American."),
 ("Young woman 20s warm", "Young woman in her twenties, warm friendly storyteller voice, expressive, American."),
 ("Woman 30s dramatic", "Woman in her thirties, rich dramatic narrator voice, suspenseful and emotional, American."),
 ("Soft gentle voice", "Soft gentle male voice, young adult, quiet and calm, almost whispering, intimate storytelling."),
 ("Sports caster", "Energetic male sports commentator, 30s, fast and booming, building excitement."),
]
def qwen(name):
    import torch; from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(os.cpu_count())
    return Qwen3TTSModel.from_pretrained(name, device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
def save(path, wav, sr):
    import soundfile as sf; sf.write(path, wav, sr)
def design(a):
    import torch
    os.makedirs(a.out, exist_ok=True); m = qwen("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign")
    for i, (name, ins) in enumerate(DESIGNS):
        if i % a.parts != a.part: continue
        torch.manual_seed(100 + i); t = time.time()
        w, sr = m.generate_voice_design(text=TEXT, language="English", instruct=ins)
        save(f"{a.out}/qd{i:02d}.wav", w[0], sr)
        json.dump({'id': f'qd{i:02d}', 'name': name, 'engine': 'Qwen3 design', 'instruct': ins, 'seed': 100 + i, 'gen_s': round(time.time()-t, 1)}, open(f"{a.out}/qd{i:02d}.json", 'w'))
        print('ok', name, round(time.time()-t, 1))
def presets(a):
    os.makedirs(a.out, exist_ok=True)
    import edge_tts
    async def ed():
        for v, n in [('en-US-AndrewNeural','Andrew (Microsoft)'),('en-US-BrianNeural','Brian (Microsoft)'),('en-US-GuyNeural','Guy (Microsoft)'),('en-US-ChristopherNeural','Christopher (Microsoft)'),('en-GB-RyanNeural','Ryan UK (Microsoft)')]:
            p = f"{a.out}/ms_{v}"; await edge_tts.Communicate(TEXT, v, rate='+10%').save(p + '.mp3')
            subprocess.run(['ffmpeg','-v','error','-y','-i',p+'.mp3',p+'.wav']); os.remove(p+'.mp3')
            json.dump({'id': f'ms_{v}', 'name': n, 'engine': 'Microsoft neural'}, open(p + '.json','w'))
    asyncio.run(ed())
    from kokoro import KPipeline; import numpy as np
    pa, pb = KPipeline(lang_code='a'), KPipeline(lang_code='b')
    for v, n in [('am_puck','Puck (Kokoro)'),('am_michael','Michael (Kokoro)'),('am_fenrir','Fenrir (Kokoro)'),('bm_fable','Fable UK (Kokoro)'),('bm_george','George UK (Kokoro)')]:
        pl = pb if v.startswith('b') else pa
        w = np.concatenate([r.audio.numpy() for r in pl(TEXT, voice=v, speed=1.1)])
        save(f"{a.out}/ko_{v}.wav", w, 24000); json.dump({'id': f'ko_{v}', 'name': n, 'engine': 'Kokoro'}, open(f"{a.out}/ko_{v}.json",'w'))
    import torch; m = qwen("Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice")
    for sp in ['Ryan', 'Aiden']:
        torch.manual_seed(7); w, sr = m.generate_custom_voice(text=TEXT, language="English", speaker=sp)
        save(f"{a.out}/qc_{sp}.wav", w[0], sr); json.dump({'id': f'qc_{sp}', 'name': f'{sp} (Qwen preset)', 'engine': 'Qwen3 preset'}, open(f"{a.out}/qc_{sp}.json",'w'))
    print('presets ok')
def rank(a):
    import torch, librosa, numpy as np, re, asyncio, edge_tts
    from faster_whisper import WhisperModel
    os.makedirs(a.out, exist_ok=True)
    mos = torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong", trust_repo=True)
    wh = WhisperModel("small.en", device="cpu", compute_type="int8")
    ref = re.sub(r'[^a-z ]', '', TEXT.lower()).split()
    rows = []
    for j in sorted(glob.glob(f"{a.inp}/**/*.json", recursive=True)):
        meta = json.load(open(j)); wav = j[:-5] + '.wav'
        if not os.path.exists(wav): continue
        y, _ = librosa.load(wav, sr=16000)
        s = float(mos(torch.from_numpy(y).unsqueeze(0), 16000).item())
        hyp = re.sub(r'[^a-z ]', '', ' '.join(x.text for x in wh.transcribe(y.astype('float32'), beam_size=1, language='en')[0]).lower()).split()
        import difflib; acc = difflib.SequenceMatcher(None, ref, hyp).ratio()
        f0 = librosa.yin(y, fmin=70, fmax=500, sr=16000, frame_length=1024); e = librosa.feature.rms(y=y, frame_length=1024, hop_length=256)[0][:len(f0)]
        f = f0[:len(e)][e > e.max() * .15]
        meta.update(wav=wav, mos=round(s, 2), acc=round(acc, 3), f0=round(float(np.median(f)), 1), dur=round(len(y)/16000, 2))
        meta['score'] = round(s * (0.5 + 0.5 * acc**2), 3); rows.append(meta); print(meta['name'], meta['mos'], meta['acc'])
    rows.sort(key=lambda r: -r['score'])
    async def say(t, p): await edge_tts.Communicate(t, 'en-US-AvaNeural', rate='+15%').save(p)
    lst = open(f"{a.out}/list.txt", 'w'); sil = f"{a.out}/sil.wav"
    subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=24000:cl=mono','-t','0.6',sil])
    os.makedirs(f"{a.out}/each", exist_ok=True)
    for k, r in enumerate(rows, 1):
        r['rank'] = k; num = f"{a.out}/n{k:02d}.mp3"; asyncio.run(say(f"Number {k}.", num))
        nw, cw = f"{a.out}/n{k:02d}.wav", f"{a.out}/each/{k:02d} {r['name']}.wav"
        subprocess.run(['ffmpeg','-v','error','-y','-i',num,'-ar','24000','-ac','1',nw])
        subprocess.run(['ffmpeg','-v','error','-y','-i',r['wav'],'-ar','24000','-ac','1','-af','loudnorm=I=-16:TP=-1.5',cw])
        for p in (nw, sil, cw, sil, sil): lst.write(f"file '{os.path.abspath(p)}'\n")
    lst.close()
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f"{a.out}/list.txt",'-c:a','libmp3lame','-b:a','160k',f"{a.out}/voice_bank_ranked.mp3"])
    for r in rows: r.pop('wav', None)
    json.dump(rows, open(f"{a.out}/ranking.json", 'w'), indent=1)
    for r in rows: print(r['rank'], r['name'], r['engine'], r['mos'], r['acc'], r['f0'])
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('cmd'); p.add_argument('--part', type=int, default=0); p.add_argument('--parts', type=int, default=1)
    p.add_argument('--out', default='bank'); p.add_argument('--inp', default='bank'); a = p.parse_args()
    {'design': design, 'presets': presets, 'rank': rank}[a.cmd](a)
