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
