# Blockworld: script -> video system (stylised Roblox-look)

One job.json per video -> renderer. Nothing in a job is reused by another video: worlds come from layout + palette + seed,
casts from character specs, cameras from shot kind + subject. The library keeps craft only.

- engine.py   GPU renderer (instanced bevelled blocks, soft moon/sun shadows, point lights, fog, AO, bloom, word-pop captions). Based on the Soni Prompts engine (credits in studio/skills/third_party/roblox_story_shorts).
- kit/people.py  parametric characters: hair styles (short, mop, swept, spiky, curly, long, bob, braids, ponytail, bun, bald), outfits (trim, belt, stripes, plaid, zip, overalls, logos), extras (glasses, cap, beanie, headphones, hood, scarf, apron, bowtie, backpack), expressions (sad, happy, shocked, talk, blink), props.
- kit/arch.py    gable houses, flat/adobe/shops, clock tower, lighthouse, lamps, fences, cars, roads. All seeded.
- kit/nature.py  round/pine/palm/dead trees, bushes, peaks, rocks, cacti, water.
- kit/rooms.py   bedroom, kitchen, living room, classroom, attic, hall.
- world.py   layouts: town, village, coast, desert, forest, spooky; palettes: storybook, pastel, snow, desert, coast, spooky; anchors (hero_door, street, landmark, pier_end, bed...).
- light.py   moods: night, spooky, dusk, day, golden, overcast, indoor_night, indoor_day.
- camera.py  shot kinds: establish, glide, push, pull, reveal, close, two, low, top, follow, orbit, ots, insert. Eye and target on separate curves, framing formula, auto dutch roll from craft_measured.json, camera QA moves the lens if a wall or roof blocks the subject.
- act.py     verbs: walk, run, turn, look, nod, mood, talk, jump, float, knock, wave, point, reach, hold, sit, shake, cower.
- film.py    job.json -> scene(t). render.py -> MP4 (one clock with speed).
- Workflow .github/workflows/bw.yml renders jobs in parallel on GitHub.

## Look pass (lab round 4)
All look features are data: the `look` block of a style profile (`styles/*.json`, defaults in `styles/default.json`, where every new pass is off = the old look).
- `ssao` half-res depth SSAO + bilateral blur; `surface`/`bump` world-space fbm colour + bump on large surfaces; `rough` per-material roughness (`fx.json` "rough", `rough_tex`).
- `rim` fresnel rim on characters (Batch.flag(1), colour from key/fill); `outline` highlight outline from the character mask.
- `reflect` planar floor reflection (rooms flag their floor with `floor_reflect` from theme/world data).
- `particles` instanced billboards; systems declared by theme moods (`particles`), world specs, shots, and kit sources (`Batch.spot`: chimney smoke, candle embers, `fx.json` "models").
- Dark nights/interiors: `amb_night`, `key_night`, `amb_indoor`, `shot_lamp`, `emit_max`, `emit_area`, `auto_exposure` + `ae_key[_night]`.
- Saturated glow: `emit_hue` (emissive keeps its hue through ACES), `emit_mask` (only bright texels of glowing cards glow).
