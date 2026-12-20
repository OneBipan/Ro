# Narrator voice system (2026-12-20)

Rule: every voice is generated inside GitHub Actions with free open-weight models. No local pitch shifting (caused echo). No cloning of real creators.

## Pipeline
1. DESIGN (once per narrator): Qwen3-TTS-12Hz-1.7B-VoiceDesign (Apache-2.0) turns a written description into a reference clip. User picks one -> saved as studio/bw/voices/<name>/ref.wav + ref.txt + instruct.txt + seed.
2. SPEAK (every video): Qwen3-TTS Base clones the approved designed ref for each script line -> same voice every line and every video.
3. QA per line: faster-whisper transcribes -> word error rate; retry with next seed if > 10%; pitch/energy checked against the voice card ranges; clipped/silent lines rejected.
4. TIMING: Whisper word timestamps -> build/timing.json (captions, shot times "L2").
5. SPEED: one line per cache key (hash of text+voice+seed); lines sharded across matrix jobs; model weights cached with actions/cache.
6. FALLBACK: Chatterbox clone from the same designed ref; edge-tts only for drafts.

## Known risks and answers
- No official CPU path: use dtype float32, attn sdpa, torch CPU wheels; measure seconds per audio second in the test.
- Weights 4.5 GB: one download per job; cache; design model only used once.
- Long lines drift: split at sentence boundaries, max ~12 s per call.
- Voice drift across lines: always clone from the same ref with fixed seed.
- Hallucinated words: Whisper QA + retry.
- Runner RAM 16 GB: 1.7B fp32 ~7 GB, fits; no parallel models in one job.

## Emotion (user rule 2026-12-20: every line carries the emotion of what is happening, like a real person)
- Script lines carry an emotion tag from the story beat: calm, curious, excited, scared, whisper, shocked, sad, relieved, funny, angry.
- Emotion bank: for the approved narrator, VoiceDesign renders the SAME persona description + each emotion -> refs/<emotion>.wav. Each line clones from the ref that matches its emotion, so timbre stays the narrator's and the delivery changes.
- Alternative path tested side by side: VoiceDesign per line with persona + emotion instruct directly (more expressive, risk of timbre drift).
- QA: speaker-similarity score (ECAPA embedding cosine vs main ref) rejects drift; Whisper WER rejects wrong words; retry next seed.
- Emotion words are picked automatically from the action in the job (scream/jump -> shocked, creep/dark -> whisper, discovery -> excited) and can be overridden per line.
