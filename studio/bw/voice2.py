"""Voice engines round 2 (no pitch tricks).
  python voice2.py edge  --text T --out dir      Microsoft neural voices (edge-tts), word timings from WordBoundary events
  python voice2.py chatter --text T --out dir    Chatterbox (Resemble AI, MIT), expressive, default voice
"""
import sys, os, json, argparse, asyncio

EDGE = ['en-US-AndrewNeural', 'en-US-BrianNeural', 'en-US-ChristopherNeural', 'en-US-EricNeural', 'en-US-GuyNeural',
        'en-US-RogerNeural', 'en-US-SteffanNeural', 'en-US-AndrewMultilingualNeural', 'en-US-BrianMultilingualNeural', 'en-AU-WilliamNeural', 'en-GB-RyanNeural']

async def edge_one(text, voice, out, rate='+10%', pitch='+0Hz'):
    import edge_tts
    c = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary='WordBoundary')
    words = []
    with open(out + '.mp3', 'wb') as f:
        async for ch in c.stream():
            if ch['type'] == 'audio': f.write(ch['data'])
            elif ch['type'] == 'WordBoundary':
                a = ch['offset'] / 1e7; words.append([ch['text'], round(a, 3), round(a + ch['duration'] / 1e7, 3)])
    json.dump(words, open(out + '.json', 'w'))
    return words

def edge(a):
    os.makedirs(a.out, exist_ok=True)
    for v in EDGE:
        for pitch in ['+0Hz', '+25Hz']:
            try:
                w = asyncio.run(edge_one(a.text, v, os.path.join(a.out, f'edge_{v}{"_hi" if pitch != "+0Hz" else ""}'), pitch=pitch)); print(v, pitch, len(w), 'words')
            except Exception as e: print('skip', v, e)

def chatter(a):
    import torch, torchaudio
    from chatterbox.tts import ChatterboxTTS
    os.makedirs(a.out, exist_ok=True)
    m = ChatterboxTTS.from_pretrained(device='cpu')
    for ex, cfg in [(0.5, 0.5), (0.8, 0.35)]:
        wav = m.generate(a.text, exaggeration=ex, cfg_weight=cfg)
        torchaudio.save(os.path.join(a.out, f'chatter_ex{ex}.wav'), wav, m.sr); print('chatter', ex)

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('cmd'); p.add_argument('--text', required=True); p.add_argument('--out', default='voices2')
    a = p.parse_args(); {'edge': edge, 'chatter': chatter}[a.cmd](a)
