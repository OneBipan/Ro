# How every shot is made (the loop)
Learned from the best three.js films of 2026: they took days of scored rounds per scene, not one pass per video.
Sources: MengTo/Skills procedural-film (MIT), Stupi9/snx-style-skills (MIT), the "Four Laps", "Eyes" and Humanoit write-ups.

1. **One shot at a time.** Pick the representative frame. Lock the camera (baseline).
2. **Name the first detail that breaks the illusion** vs the reference frame. Write it in `jobs/<job>/rounds.md`.
3. **Fix in this order:** silhouette and support (shape, scale, joints, contact with floor) -> material response (roughness, metalness, colour space, exposure on a neutral surface) -> signs of use (wear where things touch) -> light (broad key, rim, practicals with cause) -> grade.
4. **Render the still on GitHub (look-test), score it** (colour diff, structure, camera QA, intersection QA) and look at it side by side. Round N+1 only changes what round N named.
5. **Move on only when the shot matches** at delivery size. Then the next shot.
6. **Full render only after every shot passed.** Quality is the same across the video (same render profile, same cast, same light per location).
7. Craft numbers (camera, cuts, look families) live in `library/craft_measured.json`; approved shots feed `library/looks.json` and `cameras.json`. Content (people, houses) is never reused between videos.
