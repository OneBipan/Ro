// Job: Halloween replica, 0-20 s. Shot data only: sets, cast, cameras, poses, faces. Times in seconds.
// Pose keys are [localTime, {...}]; camera keys are [localTime, {p:[x,y,z], l:[x,y,z], fov}, ease].
const SK = "#f6d7a6";
const cast = {
  leo: { skin: SK, shirt: "#d81e1e", pants: "#3a0d10", shoes: "#c8161a", hair: "spiky", hairColor: "#e0261c", face: "neutral" },
  max: { scale: 0.85, skin: SK, shirt: "#e6e6e6", pants: "#2a2a2c", shoes: "#202020", hair: "shaggy", hairColor: "#141414", face: "worried" },
  mom: { skin: SK, shirt: { print: "NIKE", base: "#efe6d6", ink: "#b8925a" }, arms: "#efe6d6", pants: "#efe6d6", cuffs: "#c0202a", shoes: "#ffffff", hair: "long", hairColor: "#7a4826", face: "mom_worried" },
  mom_pale: { skin: "#5c1d18", head: "#5c1d18", shirt: { print: "NIKE", base: "#efe6d6", ink: "#b8925a" }, arms: "#5c1d18", sleeves: true, pants: "#efe6d6", cuffs: "#c0202a", shoes: "#ffffff", hair: "long", hairColor: "#7a4826", face: "pale_open" },
  plaid: { skin: SK, shirt: { plaid: ["#c21d1d", "#111111", null, 6] }, pants: "#141414", hair: "black_long", hairColor: "#101010", hat: "plaid_ears", face: "crying_scream" },
  kid1: { skin: SK, shirt: "#efefef", jacket: "#6b5e52", pants: { plaid: ["#5a4632", "#1a120c", null, 5] }, shoes: "#4a2c18", hair: "short", hairColor: "#5a3418", face: "terrified_scream" },
  costume: { skin: "#141414", head: "#141414", shirt: "#141414", pants: "#141414", face: "costume_pixel" },
  taken: { skin: SK, shirt: { plaid: ["#9a9a9a", "#f0f0f0", "#e8c21a", 6] }, pants: { plaid: ["#7a7a7a", "#1a1a1a", null, 6] }, hair: "blond_spiky", hairColor: "#f0d050", face: "worried" },
  grimm: { skin: "#f1e4c0", head: "#f1e4c0", shirt: "#141414", pants: "#101010", gloves: "#0b0b0b", claws: true, hood: "#151515", face: "grimm_smug" },
  monster: { monster: true },
};
// crowd looks (seeded variety)
const LOOKS = [
  { shirt: "#3a2a1a", pants: "#2a2a2a", hat: "cowboy", mustache: "#2a1a0c", face: "shocked" },
  { shirt: "#c9a46a", pants: "#4a4a4a", hat: "bucket", face: "neutral" },
  { shirt: "#2a5aa8", pants: "#222", hat: "cap", face: "neutral" },
  { shirt: "#d42020", pants: "#222", hat: "red_cap", face: "worried" },
  { shirt: { plaid: ["#8a8a8a", "#333", null, 6] }, pants: "#333", hair: "short", hairColor: "#eeeeee", beard: "#f0f0f0", face: "neutral" },
  { shirt: "#3fa060", pants: "#1a1a1a", hair: "blond_spiky", hairColor: "#f0d050", face: "shocked" },
  { shirt: "#7a3fb0", pants: "#222", hair: "shaggy", hairColor: "#111", face: "worried" },
  { shirt: "#e8e0c8", pants: "#5a4a3a", hair: "long", hairColor: "#3a2414", face: "neutral" },
  { shirt: "#e07a1a", pants: "#222", hair: "spiky", hairColor: "#d02a1a", face: "scared" },
  { shirt: "#1a6a6a", pants: "#3a3a3a", hat: "bucket", face: "neutral" },
];
for (let i = 0; i < LOOKS.length; i++) cast["c" + i] = { skin: SK, shoes: "#222", ...LOOKS[i] };
function crowd(n, x0, z0, z1, ry, seed = 1, jitter = 0.9) {
  let s = seed; const R = () => ((s = (s * 16807) % 2147483647) / 2147483647);
  return Array.from({ length: n }, (_, i) => ({ who: "c" + Math.floor(R() * LOOKS.length), keys: [[0, { x: x0 + (R() - 0.5) * jitter * 2, z: z0 + (z1 - z0) * (i / Math.max(1, n - 1)) + (R() - 0.5), ry: ry + (R() - 0.5) * 0.6, head: [0, (R() - 0.5) * 0.6, 0], bob: 0.2 + R() * 0.3 }]] }));
}
const UP = -2.6; // arms raised (rx)
export const film = {
  fonts: [["Montserrat", "Montserrat.ttf", { weight: "100 900" }], ["Creepster", "Creepster-Regular.ttf"], ["Bebas Neue", "BebasNeue-Regular.ttf"]],
  faces: ["neutral", "scared", "crying_scream", "terrified_scream", "costume_pixel", "worried", "grimm_smug", "grimm_smile", "mom_worried", "mom_shocked", "mom_scream", "pale_open", "shocked", "gasp", "horrified"],
  cast,
  sets: {
    porch: { fn: "porch" }, yard: { fn: "yard" }, moon: { fn: "moon" }, street: { fn: "street" }, house: { fn: "houseInt" },
    shop: { fn: "shopExt", arg: "night" }, sunset: { fn: "shopExt", arg: "sunset" },
    inside: { fn: "shopInt", extra: [["counterArea", "base"], ["mannequins", null]] },
  },
  shots: [
    { id: 1, kind: "eye-whip-in", subject: "monster", t0: 0.0, t1: 0.55, set: "porch", shake: 1, frame: [[0, { on: ["monster", "leo", "plaid"], size: 0.38, at: [0, 0.1], yaw: 0, pitch: -4, fov: 58 }], [0.2, { on: ["monster", "leo", "plaid"], size: 0.78, at: [0, 0.12], yaw: 0, pitch: -4, fov: 54 }], [0.55, { on: ["monster", "leo", "plaid"], size: 0.8, at: [0, 0.12], yaw: 0, pitch: -4, fov: 54 }]],
      actors: [{ who: "monster", keys: [[0, { x: 0, z: -2.5, hunch: 0.15, headTilt: 0.2 }]] },
        { who: "leo", keys: [[0, { x: -0.4, z: 3.2, armL: [0, -0.7], armR: [0, 0.7], face: "scared" }], [0.55, { x: -0.4, z: 3.2, armL: [-0.15, -0.8], armR: [-0.15, 0.8] }]] },
        { who: "plaid", keys: [[0, { x: 2.6, z: 3.6, ry: -0.3, armL: [-2.6, 0.5], armR: [-2.6, -0.5], face: "crying_scream", bob: 2 }]] }] },
    { id: 2, kind: "reveal-dollyout", subject: "kid1", t0: 0.55, t1: 2.28, set: "yard", cam: [[0, { p: [0.4, 5.4, 1.2], l: [0.4, 5.6, -5], fov: 45 }], [0.9, { p: [1.6, 6.6, 15], l: [-1.5, 4.2, -3], fov: 50 }, "out"], [1.73, { p: [2.5, 6.8, 19], l: [-1.5, 4.0, -2], fov: 50 }, "linear"]],
      actors: [{ who: "kid1", keys: [[0, { x: -1.2, y: -1.0, z: 4.5, ry: 0.15, legL: -1.5, legR: 0.35, lean: 0.15, armL: [-2.4, 0.5], armR: [-0.6, -0.3], face: "terrified_scream" }], [1.73, { x: -1.2, y: -1.0, z: 4.5, ry: 0.15, legL: -1.5, legR: 0.35, lean: 0.2, armL: [-2.6, 0.5], armR: [-0.8, -0.3] }]] }] },
    { id: 3, kind: "sky-insert", t0: 2.28, t1: 2.75, set: "moon", cam: [[0, { p: [0, 2, 12], l: [0, 32, -100], fov: 55 }], [0.47, { p: [0, 2.6, 12], l: [0, 34, -100], fov: 55 }, "linear"]] },
    { id: 4, kind: "track-pan", subject: "monster", t0: 2.75, t1: 4.05, set: "street", frame: [[0, { on: "monster", size: 0.4, at: [-0.05, -0.25], yaw: 15, pitch: 8, fov: 60 }], [0.65, { on: "monster", size: 0.36, at: [-0.05, -0.3], yaw: 40, pitch: 9, fov: 60 }], [1.3, { on: "monster", size: 0.22, at: [-0.15, -0.3], yaw: 165, pitch: 10, fov: 58 }]],
      actors: [{ who: "monster", keys: [[0, { x: 10.5, z: -8, ry: 0.05, walk: 1.3, hunch: 0.35 }], [0.6, { x: 10.8, z: 1, ry: 0.4, walk: 1.3, hunch: 0.35 }, "linear"], [1.3, { x: 16, z: 5, ry: 1.35, walk: 1.2, hunch: 0.4 }, "linear"]] }] },
    { id: 5, kind: "ots-push", subject: "costume", t0: 4.05, t1: 4.95, set: "house", frame: [[0, { on: "monster", size: 0.72, at: [0, -0.05], yaw: 180, pitch: 5, fov: 55 }], [0.9, { on: "monster", size: 0.8, at: [0, -0.05], yaw: 175, pitch: 5, fov: 55 }]],
      actors: [{ who: "monster", keys: [[0, { x: 4.5, z: 1.5, ry: Math.PI, walk: 1.1, hunch: 0.4 }], [0.9, { x: 4.3, z: -3.5, ry: Math.PI, walk: 1.1, hunch: 0.5 }, "linear"]] },
        { who: "costume", keys: [[0, { x: 4, z: -10.5, face: "costume_pixel" }]] }] },
    { id: 6, kind: "medium-arc", subject: "costume", t0: 4.95, t1: 5.92, set: "house", frame: [[0, { on: "costume", size: 0.5, at: [-0.25, -0.15], yaw: -25, pitch: 6, fov: 50 }], [0.97, { on: "costume", size: 0.56, at: [-0.25, -0.15], yaw: -32, pitch: 6, fov: 50 }]],
      actors: [{ who: "costume", keys: [[0, { x: 4, z: -10.5, face: "costume_pixel" }]] },
        { who: "monster", keys: [[0, { x: 8, z: -8.2, ry: -2.2, hunch: 0.9, headTilt: 0.6, reachR: 0.2, crouch: 0.15 }], [0.5, { x: 7.6, z: -8.2, ry: -1.9, hunch: 0.95, headTilt: 0.7, reachR: 1.0, armSpread: -0.4, crouch: 0.2 }], [0.97, { x: 7.4, z: -8.2, ry: -1.6, hunch: 0.95, headTilt: 0.7, reachR: 0.8, armSpread: 0.3, crouch: 0.2 }]] }] },
    { id: 7, kind: "low-hero", subject: "monster", t0: 5.92, t1: 6.55, set: "house", frame: [[0, { on: "monster", size: 0.86, at: [-0.1, 0.05], yaw: 10, pitch: -12, fov: 60 }], [0.63, { on: "monster", size: 0.9, at: [-0.1, 0.05], yaw: 4, pitch: -12, fov: 60 }]],
      actors: [{ who: "monster", keys: [[0, { x: 1.5, z: -8, ry: 0.2, hunch: 0.2, headTilt: 0.15 }], [0.63, { x: 1.4, z: -8.2, ry: -0.9, hunch: 0.25, walk: 0.6, headTilt: 0.15 }]] },
        { who: "costume", partial: true, keys: [[0, { x: 6.2, z: -4.5, ry: -0.5, face: "costume_pixel" }]] }] },
    { id: 8, kind: "high-wide", subject: "taken", t0: 6.55, t1: 7.22, set: "house", frame: [[0, { on: "taken", size: 0.24, at: [-0.05, -0.08], yaw: 22, pitch: 22, fov: 55 }], [0.67, { on: "taken", size: 0.27, at: [-0.05, -0.08], yaw: 20, pitch: 22, fov: 55 }]],
      actors: [{ who: "taken", keys: [[0, { x: 21.5, z: -2, ry: 0.4, face: "worried" }]] },
        { who: "monster", keys: [[0, { x: 29, z: 5, ry: -2.3, walk: 1.0, hunch: 0.9, headTilt: 1.1 }], [0.67, { x: 27, z: 3, ry: -2.3, walk: 1.0, hunch: 0.95, headTilt: 1.1 }, "linear"]] }] },
    { id: 9, kind: "top-down", subject: "taken", t0: 7.22, t1: 7.82, set: "house", up: [0, 0, -1], cam: [[0, { p: [22, 10, 6.5], l: [22, 0.5, 1.4], fov: 60 }], [0.6, { p: [22, 11.5, 7], l: [22, 0.5, 1.4], fov: 60 }]],
      actors: [{ who: "taken", keys: [[0, { x: 22, y: 0.55, z: 2.2, rx: -Math.PI / 2, armL: [UP, 0.3], armR: [UP, -0.3], face: "terrified_scream" }]] },
        { who: "monster", partial: true, keys: [[0, { x: 22, z: -6, ry: 0, crouch: 0.35, hunch: 1.0, reachL: 0.9, reachR: 0.9, grab: 0 }], [0.35, { x: 22, z: -6, ry: 0, crouch: 0.45, hunch: 1.1, reachL: 1.1, reachR: 1.1, grab: 1 }]] }] },
    { id: 10, kind: "crane-establish", t0: 7.82, t1: 10.62, set: "shop", cam: [[0, { p: [-44, 32, 30], l: [-2, 12, 0], fov: 50 }], [1.2, { p: [-34, 16, -6], l: [-6, 9, -10], fov: 50 }, "inOut"], [2.0, { p: [-30, 12, -14], l: [-4, 9, -14], fov: 50 }, "inOut"], [2.8, { p: [-28, 13, 1], l: [0, 12, 0], fov: 48 }, "inOut"]],
      actors: crowd(30, -9.6, -3, -58, 0, 11) },
    { id: 11, kind: "mcu-dollyback", subject: "grimm", t0: 10.62, t1: 12.3, set: "inside", cam: [[0, { p: [-3.2, 7, 10], l: [-3.6, 6.6, 4], fov: 40 }], [1.2, { p: [-3.6, 9, 25], l: [-4.5, 6, 0], fov: 50 }, "inOut"], [1.68, { p: [-3.6, 9.2, 26], l: [-4.5, 6, 0], fov: 50 }]],
      actors: [{ who: "grimm", keys: [[0, { x: -2.6, z: 4.2, ry: -0.2, armL: [-1.2, -0.5], face: "grimm_smug" }], [1.68, { x: -2.6, z: 4.2, ry: -0.2, armL: [-1.1, -0.6], head: [0, -0.2, 0] }]] }] },
    { id: 12, kind: "wide-interior", t0: 12.3, t1: 12.65, set: "inside", cam: [[0, { p: [-4, 7.5, 19], l: [-5, 8, -4], fov: 50 }], [0.35, { p: [-4, 7.5, 18.2], l: [-5, 8, -4], fov: 50 }, "linear"]] },
    { id: 13, kind: "behind-crane-up", subject: "mom", t0: 12.65, t1: 15.05, set: "sunset", frame: [[0, { on: ["leo", "max", "mom"], size: 0.14, at: [0.2, -0.4], yaw: 160, pitch: 12, fov: 50 }], [0.9, { on: ["leo", "max", "mom"], size: 0.55, at: [0, -0.3], yaw: 200, pitch: 15, fov: 50 }], [1.6, { on: ["leo", "max", "mom"], size: 0.58, at: [0, -0.3], yaw: 198, pitch: 15, fov: 50 }], [2.4, { on: ["leo", "max", "mom"], size: 0.4, at: [0, -1.7], yaw: 195, pitch: 22, fov: 54 }]],
      actors: [{ who: "leo", keys: [[0, { x: -10.6, z: -54, ry: 0.15, face: "neutral" }]] }, { who: "max", keys: [[0, { x: -9.2, z: -55.5, ry: -0.1, face: "worried" }]] }, { who: "mom", keys: [[0, { x: -8.2, z: -53.5, ry: -0.5, face: "neutral" }]] }, ...crowd(12, -9.6, -47, -12, 0, 15)] },
    { id: 14, kind: "tilt-down", subject: "mom", t0: 15.05, t1: 15.3, set: "shop", cam: [[0, { p: [-17, 13.5, 0], l: [0, 10, 0], fov: 52 }], [0.25, { p: [-16.5, 12.5, 0], l: [0, 7.5, 0], fov: 52 }, "out"]],
      actors: [{ who: "mom", keys: [[0, { x: -2.5, z: -0.8, ry: Math.PI / 2, walk: 1.2 }]] }, { who: "leo", keys: [[0, { x: -3.6, z: 1.2, ry: Math.PI / 2, walk: 1.2 }]] }] },
    { id: 15, kind: "behind-wide", subject: "mom", t0: 15.3, t1: 15.8, set: "inside", frame: [[0, { on: ["mom", "leo", "max"], size: 0.3, at: [0, -0.25], yaw: 180, pitch: 12, fov: 52 }], [0.5, { on: ["mom", "leo", "max"], size: 0.32, at: [0, -0.25], yaw: 180, pitch: 12, fov: 52 }]],
      actors: [{ who: "mom", keys: [[0, { x: 4, z: 0, ry: Math.PI, walk: 1.1 }], [0.5, { x: 4, z: -1.2, ry: Math.PI, walk: 1.1 }, "linear"]] }, { who: "leo", keys: [[0, { x: 8.2, z: 1, ry: Math.PI, walk: 1.1 }], [0.5, { x: 8.2, z: -0.2, ry: Math.PI, walk: 1.1 }, "linear"]] }, { who: "max", keys: [[0, { x: 6.1, z: 2.2, ry: Math.PI, walk: 1.1 }], [0.5, { x: 6.1, z: 1, ry: Math.PI, walk: 1.1 }, "linear"]] }, { who: "grimm", keys: [[0, { x: 6, z: -11, face: "grimm_smile" }]] }] },
    { id: 16, kind: "mcu-push", subject: "mom", t0: 15.8, t1: 18.15, set: "inside", frame: [[0, { on: "mom", size: 0.6, at: [0.05, -0.3], yaw: -20, pitch: 8, fov: 45 }], [2.35, { on: "mom", size: 0.68, at: [0.05, -0.28], yaw: -16, pitch: 8, fov: 45 }]],
      actors: [{ who: "mom", keys: [[0, { x: 12, z: 6, face: "mom_worried", armL: [0, -0.05], armR: [0, 0.05] }], [0.5, { x: 12, z: 6, face: "mom_shocked" }], [1.0, { x: 12, z: 6, face: "gasp", armL: [0.1, -0.15], armR: [0.1, 0.15] }], [1.5, { x: 12, z: 6, face: "mom_scream", armL: [0.15, -0.2], armR: [0.15, 0.2] }]] },
        { who: "max", keys: [[0, { x: 10.4, z: 3, ry: 0.3, face: "worried" }]] }, { who: "leo", partial: true, keys: [[0, { x: 10.6, z: 11.6, ry: 0.2 }]] }] },
    { id: 17, kind: "mcu-push", subject: "mom_pale", t0: 18.15, t1: 19.05, set: "inside", look: { exposure: 0.9 }, frame: [[0, { on: "mom_pale", size: 0.55, at: [0.05, -0.25], yaw: 0, pitch: 5, fov: 45 }], [0.9, { on: "mom_pale", size: 0.6, at: [0.05, -0.25], yaw: 0, pitch: 5, fov: 45 }]],
      actors: [{ who: "mom_pale", keys: [[0, { x: 12, z: 6, face: "pale_open", armL: [0.05, 0.02], armR: [0.05, -0.02] }]] }, { who: "max", keys: [[0, { x: 10.5, z: 3, ry: 0.3, face: "worried" }]] }] },
    { id: 18, kind: "behind-ots-board", subject: "mom", t0: 19.05, t1: 20.3, set: "inside", frame: [[0, { on: "grimm", size: 0.25, at: [-0.05, 0.1], yaw: 0, pitch: 14, fov: 55 }], [1.25, { on: "grimm", size: 0.27, at: [-0.05, 0.1], yaw: 0, pitch: 14, fov: 55 }]],
      actors: [{ who: "mom", keys: [[0, { x: 3.8, z: 5, ry: Math.PI + 0.15 }]] }, { who: "leo", keys: [[0, { x: 8.4, z: 4.6, ry: Math.PI - 0.1 }]] }, { who: "max", keys: [[0, { x: 6.2, z: 6.6, ry: Math.PI }]] }, { who: "grimm", keys: [[0, { x: 6, z: -11, face: "grimm_smile" }]] }] },
  ],
};
