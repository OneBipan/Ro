// Checkpoint 1: the character kit on a neutral stage, lit like the reference's day exteriors.
const SK = "#f6d7a6";
const cast = {
  leo: { skin: SK, shirt: "#d81e1e", arms: "#d81e1e", pants: "#3a0d10", shoes: "#c8161a", hair: "mop_spiky", hairColor: "#e0261c", face: "scared" },
  max: { scale: 0.85, skin: SK, shirt: "#e6e6e6", pants: "#2a2a2c", shoes: "#202020", hair: "shag", hairColor: "#141414", face: "worried" },
  mom: { skin: SK, shirt: { print: "NIKE", base: "#efe6d6", ink: "#b8925a" }, arms: "#efe6d6", pants: "#efe6d6", cuffs: "#c0202a", shoes: "#ffffff", hair: "long_flow", hairColor: "#7a4826", face: "mom_worried" },
  plaid: { skin: SK, shirt: { plaid: ["#c21d1d", "#111111", null, 6] }, pants: "#141414", hair: "black_long", hairColor: "#101010", hat: "plaid_ears", face: "crying_scream" },
};
const line = [{ who: "plaid", keys: [[0, { x: -4.2, z: 0, ry: 0.25 }]] }, { who: "leo", keys: [[0, { x: -1.4, z: 0.4, ry: 0.1 }]] }, { who: "mom", keys: [[0, { x: 1.5, z: 0, ry: -0.1 }]] }, { who: "max", keys: [[0, { x: 4.2, z: 0.3, ry: -0.25 }]] }];
export const film = {
  fonts: [["Montserrat", "Montserrat.ttf", { weight: "100 900" }]],
  faces: ["neutral", "scared", "crying_scream", "worried", "mom_worried"],
  cast, seed: "kit1",
  sets: { stage: { fn: "lineup", hdr: "day", hdrI: 0.9 } },
  shots: [
    { id: 1, kind: "wide", subject: "leo", t0: 0.0, t1: 1.0, set: "stage", dutch: false, frame: [[0, { on: ["plaid", "leo", "mom", "max"], size: 0.42, at: [0, 0], yaw: 8, pitch: 6, fov: 50 }], [1, { on: ["plaid", "leo", "mom", "max"], size: 0.44, at: [0, 0], yaw: 8, pitch: 6, fov: 50 }]], actors: line },
    { id: 2, kind: "face-cu", subject: "leo", t0: 1.0, t1: 2.0, set: "stage", dutch: false, frame: [[0, { on: ["leo"], size: 0.9, at: [0, -0.1], yaw: 20, pitch: 4, fov: 50 }], [1, { on: ["leo"], size: 0.92, at: [0, -0.1], yaw: 20, pitch: 4, fov: 50 }]], actors: line },
    { id: 3, kind: "face-cu", subject: "mom", t0: 2.0, t1: 3.0, set: "stage", dutch: false, frame: [[0, { on: ["mom"], size: 0.9, at: [0, -0.1], yaw: -25, pitch: 4, fov: 50 }], [1, { on: ["mom"], size: 0.92, at: [0, -0.1], yaw: -25, pitch: 4, fov: 50 }]], actors: line },
  ],
};
