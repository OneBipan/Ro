"""Design narrator voices from text descriptions with Qwen3-TTS VoiceDesign (Apache-2.0), CPU.
python voice_design.py --idx N --out dir   (N picks one design from DESIGNS)"""
import argparse, json, os, time, torch, soundfile as sf
TEXT = ("In my town, there's a lamp that turns on by itself every night at nine. "
        "But here's the thing. Nobody ever put a bulb in it. So one night, I decided to find out why.")
DESIGNS = [
  "Boy, about 11 years old, high bright voice, energetic and curious storyteller telling a mystery to friends, natural American accent, quick lively pace, clear diction, slight excitement and suspense.",
  "Male child, 12 years old, youthful clear treble voice, friendly YouTube narrator style, confident and expressive, fast conversational pace, American English, smiling tone with dramatic pauses.",
  "Young teenage boy, 13, light boyish voice before voice change, playful and slightly mischievous, narrating a spooky story, varied pitch, animated delivery, American accent.",
  "A 10-year-old boy, sweet high-pitched voice, wide-eyed wonder, speaks quickly and excitedly like sharing a secret, clean recording, American English.",
]
p = argparse.ArgumentParser(); p.add_argument('--idx', type=int, default=0); p.add_argument('--out', default='design'); a = p.parse_args()
os.makedirs(a.out, exist_ok=True); torch.manual_seed(1234 + a.idx); torch.set_num_threads(os.cpu_count())
from qwen_tts import Qwen3TTSModel
t0 = time.time()
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
t1 = time.time()
wavs, sr = m.generate_voice_design(text=TEXT, language="English", instruct=DESIGNS[a.idx])
t2 = time.time()
dur = len(wavs[0]) / sr
sf.write(f"{a.out}/design{a.idx+1}.wav", wavs[0], sr)
json.dump({'idx': a.idx, 'instruct': DESIGNS[a.idx], 'text': TEXT, 'seed': 1234 + a.idx, 'load_s': round(t1-t0,1), 'gen_s': round(t2-t1,1), 'audio_s': round(dur,2), 'rtf': round((t2-t1)/dur,2)}, open(f"{a.out}/design{a.idx+1}.json", 'w'), indent=1)
print('done', a.idx, round(t1-t0,1), round(t2-t1,1), round(dur,2))
