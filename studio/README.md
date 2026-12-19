# Studio (three.js, no Blender)
One job folder in, one video out. Everything installs and runs on GitHub Actions.

    jobs/<name>/job.json   duration, fps, size, captions, shards (the only settings file)
    jobs/<name>/film.js    sets, cast, shots: cameras, poses, faces (data only)
    jobs/<name>/assets/    face decals and other job images
    studio/engine/         three.js engine: core (render + post), kit (R6 avatars), monster, props, sets, runtime
    studio/tools/build.mjs job -> HyperFrames project (captions timed from word timings)
    studio/tools/qa.py     automatic checks: duration, size, fps, black frames, frozen frames, shot + seconds sheets
    .github/workflows/studio.yml   build -> N parallel render shards -> join -> QA -> artifact

Run: Actions -> studio -> Run workflow -> job name. Tools: three.js (MIT), HyperFrames (Apache-2.0), GSAP, Chrome headless shell, FFmpeg, Google Fonts (OFL).
Rules: no Blender; third-party media (reference video, original voice) never enters this public repo.
