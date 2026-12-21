"""Voice lab (TEST BRANCH ONLY): try newer open TTS models for a realistic kid narrator.
Engines: VoxCPM2 (OpenBMB, Apache-2.0, voice design + emotion in the prompt), ZONOS3-Mini (Zyphra, Apache-2.0, built-in voices).
Every clip is written as its own short MP3 for the user's ear. No pitch shifting, no cloning of the reference."""
import argparse, os, json, subprocess, time
TEXT = "So there's this kid in my town who never leaves his house. But last night, I saw his window glowing green, and I just had to find out why."
SCARED = "Wait. Something just moved behind the curtain. I don't think that's him... I really don't think that's him."
VOX = [  # (id, voice description, text)
 ("vox01", "An 11-year-old boy storyteller, real child voice, natural and casual, excited, close microphone", TEXT),
 ("vox02", "A 12-year-old American boy YouTuber, cheeky and energetic, real kid voice, smiling while talking", TEXT),
 ("vox03", "A 10-year-old boy, bright clear voice, curious, telling his friends a secret, natural", TEXT),
 ("vox04", "A 12-year-old boy narrator, confident, dramatic suspense, real child voice", TEXT),
 ("vox05", "An 11-year-old boy, scared and whispering, breathing nervously, real child voice", SCARED),
 ("vox06", "A 12-year-old American boy YouTuber, cheeky and energetic, real kid voice, nervous and frightened now", SCARED),
]
def mp3(w, sr, path):
    import soundfile as sf; tmp = path + '.wav'; sf.write(tmp, w, sr)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'loudnorm=I=-16:TP=-1.5', '-ar', '44100', '-b:a', '192k', path]); os.remove(tmp)
def vox(a):
    import torch; from voxcpm import VoxCPM
    torch.set_num_threads(os.cpu_count())
    m = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, device="cpu", optimize=False)
    for k, (sid, desc, text) in enumerate(VOX):
        if k % a.parts != a.part: continue
        t = time.time(); torch.manual_seed(7)
        w = m.generate(text=f"({desc}){text}", cfg_value=2.0, inference_timesteps=10)
        mp3(w, m.tts_model.sample_rate, f"{a.out}/{sid}.mp3")
        json.dump({'id': sid, 'engine': 'VoxCPM2', 'desc': desc, 'secs': round(time.time() - t)}, open(f"{a.out}/{sid}.json", 'w')); print('ok', sid, round(time.time() - t), flush=True)
def zonos(a):
    import torch; from transformers import AutoModel; from huggingface_hub import list_repo_files
    torch.set_num_threads(os.cpu_count())
    m = AutoModel.from_pretrained("Zyphra/ZONOS3-Mini-hf", trust_remote_code=True).to("cpu")
    import inspect
    info = {'generate_sig': str(inspect.signature(m.generate)), 'attrs': [x for x in dir(m) if 'voice' in x.lower() or 'speaker' in x.lower() or 'control' in x.lower() or 'steer' in x.lower()],
            'files': [f for f in list_repo_files("Zyphra/ZONOS3-Mini-hf") if not f.endswith(('.md',))][:200]}
    names = []
    for at in ('voices', 'available_voices', 'list_voices', 'default_voices', 'speakers'):
        v = getattr(m, at, None)
        try: v = v() if callable(v) else v
        except Exception: v = None
        if v: names = sorted(list(v.keys() if hasattr(v, 'keys') else v)); break
    names = [n for n in names if isinstance(n, str)] or ["Savannah"]
    info['names'] = names; json.dump(info, open(f"{a.out}/zonos_info.json", 'w'), indent=1); print(info, flush=True)
    print('voices', names, flush=True); json.dump(names, open(f"{a.out}/zonos_voices.json", 'w'))
    for k, n in enumerate(names):
        if k % a.parts != a.part: continue
        for tag, text in (("story", TEXT), ("scared", SCARED)):
            t = time.time()
            try: out = m.generate(text, voice=n, seed=0)
            except Exception as e: print('fail', n, e, flush=True); break
            sid = f"zonos_{n}_{tag}"; mp3(out.waveform.numpy().squeeze(), out.sampling_rate, f"{a.out}/{sid}.mp3")
            json.dump({'id': sid, 'engine': 'ZONOS3-Mini', 'voice': n, 'secs': round(time.time() - t)}, open(f"{a.out}/{sid}.json", 'w')); print('ok', sid, round(time.time() - t), flush=True)
def zclone(a):
    # ZONOS3-Mini clones each VoxCPM2-designed kid voice (our own design, not the reference) and speaks both lines: fast emotion renders
    import torch, glob, librosa; from transformers import AutoModel
    torch.set_num_threads(os.cpu_count())
    m = AutoModel.from_pretrained("Zyphra/ZONOS3-Mini-hf", trust_remote_code=True).to("cpu")
    for f in sorted(glob.glob(f"{a.inp}/**/vox*.mp3", recursive=True)):
        sid0 = os.path.basename(f)[:-4]; y, sr = librosa.load(f, sr=24000, mono=True)
        for tag, text in (("story", TEXT), ("scared", SCARED)):
            t = time.time(); out = m.generate(text, speaker_audio=torch.from_numpy(y).unsqueeze(0), speaker_sample_rate=sr, seed=0)
            sid = f"zclone_{sid0}_{tag}"; mp3(out.waveform.numpy().squeeze(), out.sampling_rate, f"{a.out}/{sid}.mp3")
            json.dump({'id': sid, 'engine': 'ZONOS3-Mini clone of ' + sid0, 'secs': round(time.time() - t)}, open(f"{a.out}/{sid}.json", 'w')); print('ok', sid, flush=True)
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('cmd'); p.add_argument('--part', type=int, default=0); p.add_argument('--parts', type=int, default=1); p.add_argument('--out', default='lab'); p.add_argument('--inp', default='voxin')
    a = p.parse_args(); os.makedirs(a.out, exist_ok=True); {'vox': vox, 'zonos': zonos, 'zclone': zclone}[a.cmd](a)
