// Sets for the Halloween job. Each returns {scene, look}. Y up, studs, ground at y=0.
import * as THREE from "three";
import { plastic, glow, canvasTex, rng, surface, skyShader, TEX } from "./core.js";
import { box, mesh, jackOLantern, bulbs, lineOf, textPlate, lollipopTree, lamp, fence, groundTex, planks, bricks, pumpkinGeo } from "./props.js";

function base(bg, env, envI = 0.6) { const s = new THREE.Scene(); s.background = new THREE.Color(bg); s.environment = env; s.environmentIntensity = envI; return s; }
function sun(scene, color, I, pos, area = 30) { const d = new THREE.DirectionalLight(color, I); d.position.set(...pos); d.castShadow = true; d.shadow.mapSize.set(2048, 2048); d.shadow.bias = -0.0004; d.shadow.normalBias = 0.03; Object.assign(d.shadow.camera, { left: -area, right: area, top: area, bottom: -area, near: 1, far: 200 }); scene.add(d, d.target); return d; }
function skyDome(stops, r = 400) { const tx = canvasTex(4, 512, (g, W, H) => { const gr = g.createLinearGradient(0, 0, 0, H); stops.forEach(([o, c]) => gr.addColorStop(o, c)); g.fillStyle = gr; g.fillRect(0, 0, W, H); }); const m = new THREE.Mesh(new THREE.SphereGeometry(r, 32, 16), new THREE.MeshBasicMaterial({ map: tx, side: THREE.BackSide, depthWrite: false, fog: false })); return m; }
function cloudCard(color, w, h, seed, opacity = 0.85) { const tx = canvasTex(512, 256, (g, W, H) => { const R = rng(seed); for (let i = 0; i < 60; i++) { const x = W * (0.15 + R() * 0.7), y = H * (0.35 + R() * 0.35), r = 30 + R() * 60; const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, color); gr.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = gr; g.globalAlpha = 0.35; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); } }); return new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tx, transparent: true, opacity, depthWrite: false, fog: false })); }
const ground = (w, d, mat) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), mat); m.rotation.x = -Math.PI / 2; m.receiveShadow = true; return m; };
const grass = (s = 8) => TEX.grass ? surface("grass", "#3f9a2a", [s * 2, s * 2], { rough: 0.95 }) : plastic(0xffffff, { map: groundTex("#3fae2a", "#0c3d08", 6000, 11, s), rough: 0.95 });

// A — bright porch with lavender wall, white columns, jack-o'-lanterns
export function lineup(env) { // neutral cyclorama stage for kit checks: soft warm key, cool fill, rim from behind
  const s = base("#d8d2c6", env, 0.5); s.add(new THREE.HemisphereLight(0xfff4e0, 0x8a8070, 0.45)); sun(s, 0xfff0d8, 1.9, [12, 22, 18], 12);
  const rim = new THREE.DirectionalLight(0xdfe8ff, 1.1); rim.position.set(-6, 12, -14); s.add(rim);
  s.add(ground(80, 80, surface("concrete", "#d6cfc2", [8, 8], { rough: 0.9 })));
  const cyc = new THREE.Mesh(new THREE.CylinderGeometry(22, 22, 30, 48, 1, true, Math.PI * 0.6, Math.PI * 0.8), plastic("#d8d2c6", { rough: 0.95, side: THREE.BackSide })); cyc.position.set(0, 15, 6); s.add(cyc);
  return { mood: "day-ext-warm", scene: s, look: { exposure: 0.95, bloom: 0.2, bloomThreshold: 0.92, sat: 1.05, vignette: 0.25 } };
}
export function porch(env) {
  const s = base("#f4ead2", env, 0.35); s.add(new THREE.HemisphereLight(0xfff4e0, 0x9a845a, 0.75)); sun(s, 0xfff0d0, 1.7, [10, 25, 22]);
  s.add(ground(60, 60, surface("concrete", "#eadfc6", [6, 6], { rough: 0.8 })));
  const wall = box(30, 16, 0.6, surface("planks", "#a893d8", [3, 2], { rough: 0.8, gain: 1.6 }), 0, 8, -6, 0); s.add(wall);
  s.add(box(7, 10, 0.3, plastic("#a996cf", { rough: 0.7 }), 0, 5, -5.6, 0.05)); // door panel
  s.add(box(30, 1.2, 1, plastic("#f6f2e8"), 0, 15.5, -5.5, 0.05));
  for (const x of [-7, 7]) { s.add(box(1.4, 14, 1.4, plastic("#fbfaf4"), x, 7, -1, 0.06)); s.add(box(2, 0.8, 2, plastic("#fbfaf4"), x, 14.2, -1, 0.06)); }
  for (let x = -14; x <= -8.5; x += 0.8) s.add(box(0.25, 3.2, 0.25, plastic("#ffffff"), x, 1.6, 1, 0.03)); s.add(box(6, 0.3, 0.4, plastic("#ffffff"), -11.3, 3.2, 1, 0.03));
  for (let i = 0; i < 3; i++) s.add(box(6, 0.5, 1.4, plastic("#f2efe6"), -11, 0.25 + i * 0.5, 4 - i * 1.4, 0.03));
  const p1 = jackOLantern({ r: 2.2, light: 6 }); p1.position.set(-6.5, 1.7, 7); p1.rotation.y = 0.4; s.add(p1);
  const p2 = jackOLantern({ r: 2.0, light: 6 }); p2.position.set(6.8, 1.6, 7.5); p2.rotation.y = -0.4; s.add(p2);
  const g1 = jackOLantern({ r: 0.9, lit: false, color: "#5f8f2a" }); g1.position.set(-4.5, 0.7, -3.5); s.add(g1);
  return { mood: "day-ext-warm", scene: s, look: { exposure: 0.85, bloom: 0.3, bloomThreshold: 0.92, sat: 1.15 } };
}
// B — sunny Halloween yard display under a magenta canopy
export function yard(env) {
  const s = base("#e07a2a", env, 0.35); s.add(skyShader({ top: "#d8561a", horizon: "#ffb24a", bottom: "#6a3a12", cloud: "#ff9a40", cover: 0.5 })); s.add(new THREE.HemisphereLight(0xffd8a0, 0x4c5a2c, 0.85)); sun(s, 0xffd8a0, 2.0, [-15, 30, 18], 35);
  s.add(ground(120, 120, grass(10)));
  const house = box(40, 18, 2, TEX.brick ? surface("brick", "#6a3aa8", [8, 4], { rough: 0.85 }) : plastic(0xffffff, { map: bricks("#6d3fa8", "#b7a2d6", 9), rough: 0.85 }), 0, 9, -14, 0); s.add(house);
  const can = plastic("#c2187a", { rough: 0.7, side: THREE.DoubleSide });
  const roof = mesh(new THREE.ConeGeometry(10, 3, 4, 1, true), can, 0, 13.6, -3); roof.rotation.y = Math.PI / 4; s.add(roof);
  for (const [x, z] of [[-6.5, -9.5], [6.5, -9.5], [-6.5, 3.5], [6.5, 3.5]]) { const p = box(0.6, 12, 0.6, plastic("#4a2c17", { rough: 0.95 }), x, 6, z, 0.12); p.rotation.z = (x > 0 ? 1 : -1) * 0.02; s.add(p); }
  for (let i = 0; i < 4; i++) { const v = box(13.6, 1.2, 0.15, can, 0, 11.6, 3.5, 0); v.rotation.y = i * Math.PI / 2; v.position.set(i === 1 ? 6.8 : i === 3 ? -6.8 : 0, 11.6, i === 0 ? 3.5 : i === 2 ? -9.5 : -3); s.add(v); }
  const sign = textPlate(["HAPPY", "HALLOWEEN"], { w: 6, h: 2.2, fg: "#ff8a1c", font: "Creepster", weight: 400, glowColor: "#000" }); sign.position.set(0, 9.4, 3.6); s.add(sign);
  for (const [x, z, w] of [[-3, -5, 4], [2.5, -6, 4.5], [0, -3, 3.5]]) s.add(box(w, 1.6, 2, plastic(0xffffff, { map: groundTex("#d9b65c", "#7a5a1c", 3000, x * 7 | 0, 1), rough: 1 }), x, 0.8, z, 0.15));
  const skull = mesh(new THREE.SphereGeometry(1.1, 20, 16), plastic("#d01818", { rough: 0.35, emissive: 0x550000 }), 0.5, 4.4, -5); skull.scale.set(1, 1.1, 1); s.add(skull);
  [[-3.5, 2.4, -4.5, 1], [-1.2, 2.2, -4, 0.8], [3.6, 2.3, -5.5, 0.9], [1.6, 1.4, -2.5, 0.7], [-4.8, 0.7, -1, 0.7]].forEach(([x, y, z, r], i) => { const p = jackOLantern({ r, light: i < 2 ? 2 : 0 }); p.position.set(x, y, z); p.rotation.y = 0.3 - i * 0.15; s.add(p); });
  const caul = mesh(new THREE.SphereGeometry(1.4, 20, 14, 0, 7, 0, 2), plastic("#151515", { rough: 0.4 }), 5.4, 1.4, -2); s.add(caul); s.add(mesh(new THREE.CircleGeometry(1.2, 20), glow("#ffb238", 4), 5.4, 1.85, -2).rotateX(-Math.PI / 2));
  s.add(bulbs(lineOf(new THREE.Vector3(-6.8, 11, 3.6), new THREE.Vector3(6.8, 11, 3.6), 14)));
  const t1 = lollipopTree("#e8a21c", 8, 3.5); t1.position.set(-18, 0, -8); s.add(t1);
  const t2 = lollipopTree("#3f9b4a", 7, 3); t2.position.set(17, 0, -9); s.add(t2);
  return { mood: "day-ext", scene: s, look: { exposure: 0.88, bloom: 0.25, bloomThreshold: 0.92, sat: 1.2 } };
}
// C — night roof, chimney and full moon
export function moon(env) {
  const s = base("#020203", env, 0.1); s.add(new THREE.HemisphereLight(0xb0b4c8, 0x2a1a14, 0.7));
  s.add(skyShader({ top: "#000000", horizon: "#0a0a08", bottom: "#050403", cloud: "#8c8452", cover: 0.42, scale: 1.6 }));
  const mtex = TEX.moon || null; const mn = new THREE.Mesh(new THREE.SphereGeometry(7, 64, 32), new THREE.MeshBasicMaterial({ map: mtex, color: mtex ? 0xd6dde8 : 0xcfd0cc, fog: false, toneMapped: false }));
  mn.position.set(-3, 41, -120); mn.rotation.y = -Math.PI / 2; s.add(mn);
  const halo = cloudCard("#ffffff", 30, 30, 2, 0.12); halo.position.set(-3, 41, -121); s.add(halo);
  const roof = box(60, 1, 30, TEX.brick ? surface("brick", "#2f7c78", [12, 6], { rough: 0.9 }) : plastic(0xffffff, { map: groundTex("#4d5a6b", "#000", 5000, 3, 12), rough: 0.9 }), 0, 0, 0, 0); roof.rotation.x = 0.45; roof.position.set(4, -4, -8); s.add(roof);
  const ch = box(8, 18, 8, TEX.brick ? surface("brick", "#a8341f", [2, 4], { rough: 0.9 }) : plastic(0xffffff, { map: bricks("#8a2f22", "#3a2a24", 4), rough: 0.9 }), -13, 2, -2, 0); s.add(ch);
  const tree = mesh(new THREE.IcosahedronGeometry(16, 0), plastic("#e2521a", { rough: 0.85 }), 24, 34, -42); tree.material.flatShading = true; s.add(tree);
  const tree2 = mesh(new THREE.IcosahedronGeometry(10, 0), plastic("#d8481a", { rough: 0.85 }), 30, 18, -30); tree2.material.flatShading = true; s.add(tree2);
  const key = new THREE.DirectionalLight(0xfff0d8, 2.6); key.position.set(-10, 30, 40); s.add(key);
  const warm = new THREE.PointLight(0xff8a3a, 120, 70, 2); warm.position.set(-6, 6, 10); s.add(warm);
  return { mood: "night-sky", scene: s, look: { exposure: 1.15, bloom: 0.35, bloomThreshold: 0.9, sat: 1.1 } };
}
// D/E — dusk suburban street with pink houses, magenta windows and a brick house with a garage
function house(color, w = 12, d = 10, h = 7, win = "#ff3fd0") {
  const g = new THREE.Group(); g.add(box(w, h, d, plastic(color, { rough: 0.85 }), 0, h / 2, 0, 0.05));
  const roof = mesh(new THREE.ConeGeometry(Math.max(w, d) * 0.78, 4, 4), plastic("#4b4b55", { rough: 0.9 }), 0, h + 2, 0); roof.rotation.y = Math.PI / 4; roof.scale.set(w / Math.max(w, d), 1, d / Math.max(w, d)); g.add(roof);
  for (const x of [-w * 0.28, w * 0.28]) g.add(box(2.2, 2.2, 0.2, glow(win, 2.5), x, h * 0.5, d / 2 + 0.05, 0));
  g.add(box(2, 4, 0.2, plastic("#f2f2f2"), 0, 2, d / 2 + 0.05, 0.03));
  g.add(bulbs(lineOf(new THREE.Vector3(-w / 2, h - 0.2, d / 2 + 0.3), new THREE.Vector3(w / 2, h - 0.2, d / 2 + 0.3), 12), ["#ff8a1c", "#ffd24a"], 0.13, 6));
  return g;
}
export function street(env) {
  const s = base("#3a1712", env, 0.35);
  s.add(skyShader({ top: "#3a0e08", horizon: "#9a3a20", bottom: "#2a1208", cloud: "#8a3020", cover: 0.62, scale: 1.8 }));
  s.fog = new THREE.Fog("#4a2418", 60, 220);
  s.add(new THREE.HemisphereLight(0xff9a70, 0x2a3a1a, 0.9)); sun(s, 0xff9e6a, 1.4, [-40, 30, -30], 60);
  s.add(ground(400, 400, grass(40)));
  const road = ground(16, 400, TEX.asphalt ? surface("asphalt", "#2e2e30", [3, 75], { rough: 0.9 }) : plastic(0xffffff, { map: groundTex("#2b2b2e", "#888", 4000, 2, 20), rough: 0.9 })); road.position.y = 0.02; s.add(road);
  for (let z = -200; z < 200; z += 6) { s.add(box(0.18, 0.02, 3.5, glow("#e8c21a", 0.4), -0.25, 0.05, z, 0)); s.add(box(0.18, 0.02, 3.5, glow("#e8c21a", 0.4), 0.25, 0.05, z, 0)); }
  for (const x of [-7.6, 7.6]) s.add(box(0.15, 0.02, 400, plastic("#e8e8e8"), x, 0.05, 0, 0));
  for (const x of [-10.5, 10.5]) s.add(box(4, 0.3, 400, surface("concrete", "#c2b8a4", [1, 100], { rough: 0.9 }), x, 0.15, 0, 0));
  const colors = ["#e89aa0", "#f2a8b0", "#d98a95", "#e8b0a0", "#9fd0a0"];
  for (let i = 0; i < 9; i++) { const zz = -150 + i * 28; for (const side of [-1, 1]) { if (side > 0 && (i === 5 || i === 6)) continue; const h = house(colors[(i + (side > 0)) % 5]); h.position.set(side * 28, 0, zz); h.rotation.y = side > 0 ? -Math.PI / 2 : Math.PI / 2; s.add(h); const tr = lollipopTree(i % 2 ? "#3fb0a0" : "#4caf50", 6, 2.6); tr.position.set(side * 17, 0, zz + 10); s.add(tr); } }
  // the brick house (shot 5): on the right, near the camera start
  const bh = new THREE.Group(); bh.position.set(32, 0, 4); bh.rotation.y = -Math.PI / 2; s.add(bh);
  bh.add(box(16, 9, 12, (TEX.brick ? surface("brick", "#9a3d2a", [4, 2], { rough: 0.9 }) : plastic(0xffffff, { map: bricks("#9a3d2a", "#d0c0b0", 6), rough: 0.9 })), 0, 4.5, 0, 0));
  const r2 = mesh(new THREE.ConeGeometry(11, 6, 4), plastic("#585862", { rough: 0.9 }), 0, 12, 0); r2.rotation.y = Math.PI / 4; r2.scale.set(1, 1, 0.8); bh.add(r2);
  bh.add(box(3, 2.4, 0.2, glow("#ff9a2a", 3), -4, 5, 6.1, 0)); bh.add(box(3, 2.4, 0.2, glow("#ff9a2a", 3), 4, 5, 6.1, 0)); bh.add(box(2.4, 2.4, 0.2, glow("#ff9a2a", 3), 0, 10.5, 4.2, 0));
  bh.add(box(2.2, 4.4, 0.2, plastic("#f1eee6"), 0, 2.2, 6.1, 0.03));
  bh.add(box(10, 7, 10, (TEX.brick ? surface("brick", "#9a3d2a", [3, 2], { rough: 0.9 }) : plastic(0xffffff, { map: bricks("#9a3d2a", "#d0c0b0", 7), rough: 0.9 })), 13, 3.5, 1, 0)); bh.add(box(8, 5.5, 0.2, plastic("#e9e0c8", { rough: 0.6 }), 13, 2.75, 6.1, 0.02));
  bh.add(bulbs(lineOf(new THREE.Vector3(-8, 8.8, 6.4), new THREE.Vector3(18, 6.8, 6.4), 24), ["#ff8a1c"], 0.14, 7));
  const drive = ground(8, 18, plastic("#bdb8ad", { rough: 0.9 })); drive.position.set(13, 0.03, 15); bh.add(drive);
  const yt = lollipopTree("#e8d020", 8, 3.6); yt.position.set(-12, 0, 6); bh.add(yt);
  for (const z of [-60, -20, 20, 60]) { const L = new THREE.PointLight(0xff7a3a, 40, 40, 2); L.position.set(18, 6, z); s.add(L); }
  return { mood: "dusk-ext", scene: s, look: { exposure: 1.05, bloom: 0.5, sat: 1.25, tint: [1.05, 0.95, 0.85] } };
}
// F — house interior: foyer with stairs and white door, dining room with carpet, table, fireplace, chandelier
export function houseInt(env) {
  const s = base("#d8c27a", env, 0.3); s.add(new THREE.HemisphereLight(0xfff2cf, 0x6a3a1a, 0.7)); sun(s, 0xfff0d8, 1.1, [10, 30, 25], 30);
  const wallM = plastic("#cfa84a", { rough: 0.9 });
  const floor = ground(80, 80, TEX.woodfloor ? surface("woodfloor", "#7a2c16", [8, 8], { rough: 0.5 }) : plastic(0xffffff, { map: planks("#6b2a16", "#2a0f06", 10, 4), rough: 0.55 })); s.add(floor);
  const carpet = ground(26, 24, TEX.carpet ? surface("carpet", "#c8b88a", [5, 5], { rough: 1 }) : plastic(0xffffff, { map: groundTex("#d7c3a0", "#8a6a4a", 9000, 31, 6), rough: 1 })); carpet.position.set(22, 0.03, 0); s.add(carpet);
  s.add(box(80, 20, 0.6, wallM, 0, 10, -14, 0)); s.add(box(0.6, 20, 40, wallM, -20, 10, 0, 0)); s.add(box(80, 0.6, 40, plastic("#9d9a92"), 0, 20, 0, 0));
  s.add(box(80, 0.8, 0.2, plastic("#ffffff"), 0, 0.4, -13.6, 0)); s.add(box(0.2, 0.8, 40, plastic("#ffffff"), -19.6, 0.4, 0, 0));
  // white 6-panel door
  const door = new THREE.Group(); door.position.set(4, 0, -13.6); s.add(door); door.add(box(4.2, 8.6, 0.3, plastic("#f6f5ef", { rough: 0.5 }), 0, 4.3, 0, 0.04));
  for (const [x, y, h] of [[-0.95, 7, 1.6], [0.95, 7, 1.6], [-0.95, 4.6, 2.6], [0.95, 4.6, 2.6], [-0.95, 1.8, 2.2], [0.95, 1.8, 2.2]]) door.add(box(1.5, h, 0.12, plastic("#ffffff", { rough: 0.45 }), x, y, 0.18, 0.04));
  door.add(mesh(new THREE.SphereGeometry(0.18, 12, 8), plastic("#c9a23a", { metal: 0.9, rough: 0.25 }), 1.6, 4, 0.35));
  // staircase rising along the left wall
  const tread = plastic("#4a2412", { rough: 0.5 }), riser = plastic("#ffffff");
  for (let i = 0; i < 14; i++) { s.add(box(5, 0.25, 1.2, tread, -15, 0.85 + i * 0.85, 8 - i * 1.2, 0.02)); s.add(box(5, 0.85, 0.1, riser, -15, 0.42 + i * 0.85, 8.6 - i * 1.2, 0)); s.add(box(0.15, 3, 0.15, riser, -12.6, 2.3 + i * 0.85, 8 - i * 1.2, 0)); }
  const rail = box(0.3, 0.3, 19, tread, -12.6, 8.8, -0.2, 0.05); rail.rotation.x = Math.atan2(0.85, 1.2); rail.position.y = 3.9 + 7 * 0.85 * 0.5 + 0.4; s.add(rail);
  // side table + green vase lamp, wall sconce
  s.add(box(3, 2.6, 1.6, plastic("#3d1d10", { rough: 0.5 }), -4, 1.3, -12.6, 0.05));
  s.add(mesh(new THREE.SphereGeometry(0.7, 18, 14), plastic("#3a8a5a", { rough: 0.3 }), -4, 3.3, -12.6)); s.add(mesh(new THREE.CylinderGeometry(0.6, 0.9, 1.0, 16, 1, true), plastic("#f3e6c8", { emissive: 0xffe0a0, ei: 0.8, side: THREE.DoubleSide }), -4, 4.6, -12.6));
  const sc = mesh(new THREE.SphereGeometry(0.35, 12, 8), glow("#ffd27a", 6), -10, 9, -13.4); s.add(sc); const scl = new THREE.PointLight(0xffd27a, 25, 20, 2); scl.position.set(-10, 9, -12.5); s.add(scl);
  // dining: table, chairs, fireplace, chandelier
  const wood = plastic("#3b1a0d", { rough: 0.45 });
  s.add(box(7, 0.4, 4, wood, 24, 3.4, -4, 0.05)); for (const [x, z] of [[21, -5.6], [27, -5.6], [21, -2.4], [27, -2.4]]) s.add(box(0.35, 3.2, 0.35, wood, x, 1.6, z, 0.03));
  for (const x of [21.5, 26.5]) { s.add(box(2.2, 0.3, 2.2, wood, x, 2.2, -7.5, 0.04)); s.add(box(2.2, 4.5, 0.3, wood, x, 4.4, -8.6, 0.04)); }
  s.add(box(8, 7, 1.6, plastic("#f4f1e8", { rough: 0.6 }), 30, 3.5, -13, 0.06)); s.add(box(3.6, 3.4, 0.4, plastic("#111"), 30, 2, -12.2, 0.02)); s.add(box(9, 0.5, 2.2, plastic("#f4f1e8"), 30, 7.2, -12.9, 0.04));
  const ch = new THREE.Group(); ch.position.set(24, 17.5, -4); s.add(ch); ch.add(box(0.15, 3, 0.15, plastic("#c9a23a", { metal: 0.9, rough: 0.3 }), 0, 1.5, 0, 0));
  for (let i = 0; i < 6; i++) { const a = i / 6 * 6.28; ch.add(mesh(new THREE.CylinderGeometry(0.35, 0.25, 0.6, 10), plastic("#ffffff", { emissive: 0xfff0c0, ei: 1.5 }), Math.cos(a) * 1.6, -0.2, Math.sin(a) * 1.6)); }
  const chl = new THREE.PointLight(0xfff0c8, 30, 40, 2); chl.position.set(24, 15, -4); s.add(chl);
  return { mood: "warm-int", scene: s, look: { exposure: 0.82, bloom: 0.25, bloomThreshold: 0.92, sat: 1.15 } };
}
// G — Grimm's Costumes exterior at night (also sunset variant): neon sign, awning, queue fence, string lights, lamps
export function shopExt(env, variant = "night") {
  const sunset = variant === "sunset";
  const s = base(sunset ? "#b8401a" : "#1a0705", env, sunset ? 0.5 : 0.2);
  s.add(sunset ? skyShader({ top: "#b8401a", horizon: "#ffb04a", bottom: "#3a1208", cloud: "#ff8a3a", cover: 0.58, scale: 1.7, sunDir: [-0.17, 0.32, 0.93], sunColor: "#fff4d8", sunSize: 0.12, sunGlow: 1.6 }) : skyShader({ top: "#2a0805", horizon: "#b8401a", bottom: "#1a0604", cloud: "#e0602a", cover: 0.6, scale: 1.7 }));
  s.fog = new THREE.Fog(sunset ? "#a8401c" : "#2a0a06", 40, 180);
  s.add(new THREE.HemisphereLight(sunset ? 0xffa070 : 0xff7040, 0x1a0a08, sunset ? 1.2 : 0.55));
  if (sunset) { sun(s, 0xffb070, 2.2, [-20, 20, 100], 90); }
  s.add(ground(400, 400, grass(30))); const road = ground(16, 400, TEX.asphalt ? surface("asphalt", "#2a2a2c", [3, 75], { rough: 0.85 }) : plastic(0xffffff, { map: groundTex("#262628", "#777", 4000, 7, 20), rough: 0.85 })); road.position.set(-22, 0.02, 0); s.add(road);
  for (let z = -200; z < 200; z += 6) s.add(box(0.2, 0.02, 3.5, glow("#e8c21a", 0.5), -14.4, 0.05, z, 0));
  const walk = ground(9, 400, surface("concrete", "#a49c8e", [2, 90], { rough: 0.9 })); walk.position.set(-9, 0.04, 0); s.add(walk);
  // shop facade (front faces -X, towards the street)
  const shop = new THREE.Group(); shop.position.set(6, 0, 0); s.add(shop);
  shop.add(box(10, 22, 36, TEX.planks ? surface("planks", "#3a2012", [3, 4], { rough: 0.8 }) : plastic(0xffffff, { map: planks("#3a2012", "#140802", 12, 8), rough: 0.8 }), 0, 11, 0, 0));
  const front = new THREE.Group(); front.position.set(-5.05, 0, 0); front.rotation.y = -Math.PI / 2; shop.add(front);
  const neon = textPlate(["GRIMM'S COSTUMES"], { w: 22, h: 3.6, px: 2048, fg: "#ffb02a", font: "Creepster", weight: 400, neon: 1.3, glowColor: "#ff6a00", bg: "#1a0604", border: "#ff3a1a" }); neon.position.set(0, 15, 0.3); front.add(neon);
  const nl = new THREE.PointLight(0xff6a20, 120, 40, 2); nl.position.set(-8, 15, 0); s.add(nl);
  const aw = canvasTex(256, 64, (g, W, H) => { for (let i = 0; i < 16; i++) { g.fillStyle = i % 2 ? "#111" : "#b3121a"; g.fillRect(i * W / 16, 0, W / 16, H); } });
  const awning = mesh(new THREE.BoxGeometry(30, 0.2, 3.5), plastic(0xffffff, { map: aw, rough: 0.8 }), 0, 11, 1.6); awning.rotation.x = 0.35; front.add(awning);
  front.add(box(4, 7, 0.3, plastic("#120604"), 0, 3.5, 0.1, 0)); const open = textPlate(["OPEN"], { w: 2.2, h: 0.8, fg: "#ff9a1c", neon: 3, glowColor: "#ff6a00" }); open.position.set(0, 8, 0.4); front.add(open);
  for (const x of [-9, 9]) { front.add(box(6, 5, 0.2, glow("#ffb060", 0.9), x, 4.5, 0.1, 0)); const p = textPlate(["PRICES", "DOUBLED!"], { w: 3.6, h: 2.4, bg: "#efe3c4", fg: "#b3121a" }); p.position.set(x, 4.6, 0.3); front.add(p); }
  front.add(bulbs(lineOf(new THREE.Vector3(-15, 19.6, 0.4), new THREE.Vector3(15, 19.6, 0.4), 26), ["#ff8a1c", "#9a3dff"], 0.22, 8));
  for (const z of [-12, 0, 12]) { const L = jackOLantern({ r: 0.5 }); L.position.set(-5.4, 6.5, z + 5); s.add(L); }
  // queue fence along the sidewalk + lamps + trees with orange lights
  const f = fence(70, 2.6); f.position.set(-12.8, 0, -30); f.rotation.y = Math.PI / 2; s.add(f);
  const f2 = fence(70, 2.6); f2.position.set(-6.5, 0, -30); f2.rotation.y = Math.PI / 2; s.add(f2);
  for (const z of [-60, -36, -12, 12]) { const l = lamp(7.5, "#ffc860", 30); l.position.set(-13.6, 0, z); s.add(l); }
  for (let i = 0; i < 6; i++) { const t = lollipopTree(i % 2 ? "#2a1640" : "#3a1a10", 8, 3.4); t.position.set(-34 - (i % 2) * 6, 0, -70 + i * 22); s.add(t); t.add(bulbs(Array.from({ length: 10 }, (_, k) => new THREE.Vector3(Math.cos(k) * 3, 9 + Math.sin(k * 1.7) * 2, Math.sin(k) * 3)), ["#ff8a1c", "#b04bff"], 0.18, 7)); }
  const ls = textPlate(["LINE", "STARTS", "HERE"], { w: 2.4, h: 2.4, bg: "#e8dcc0", fg: "#111" }); ls.position.set(-12.9, 3.6, -67); ls.rotation.y = -Math.PI / 2; s.add(ls); s.add(box(0.2, 3, 0.2, plastic("#111"), -12.9, 1.5, -67, 0));
  if (sunset) { const hill = mesh(new THREE.SphereGeometry(80, 32, 16, 0, 7, 0, 1.2), plastic("#2a0e08", { rough: 1 }), 80, -55, -140); s.add(hill); }
  return { mood: sunset ? "sunset-ext" : "night-neon-ext", scene: s, look: { exposure: sunset ? 0.95 : 1.0, bloom: sunset ? 0.5 : 0.55, bloomThreshold: 0.8, sat: 1.3, tint: [1.08, 0.92, 0.85] } };
}
// H — shop interior: costume floor (masks wall, candle chandelier, mannequins) + counter, price board, STAFF ONLY
export function shopInt(env, board = "base") {
  const s = base("#1a0504", env, 0.25); s.add(new THREE.HemisphereLight(0xff6a4a, 0x200806, 0.6));
  s.add(ground(80, 80, TEX.woodfloor ? surface("woodfloor", "#3a1208", [8, 8], { rough: 0.5 }) : plastic(0xffffff, { map: planks("#3a1208", "#120402", 10, 6), rough: 0.5 })));
  const wall = TEX.brick ? surface("brick", "#3a1410", [10, 3], { rough: 0.9 }) : plastic(0xffffff, { map: bricks("#3a1410", "#1a0806", 12), rough: 0.9 });
  s.add(box(80, 24, 0.6, wall, 0, 12, -16, 0)); s.add(box(0.6, 24, 60, wall, -22, 12, 0, 0)); s.add(box(0.6, 24, 60, wall, 22, 12, 0, 0)); s.add(box(80, 0.6, 60, plastic("#140403"), 0, 22, 0, 0));
  for (const [x, z] of [[-10, -6], [6, -6], [-10, 8], [6, 8]]) { s.add(mesh(new THREE.SphereGeometry(0.9, 16, 10), glow("#ffe060", 9), x, 21, z, false)); const L = new THREE.PointLight(0xffc860, 70, 30, 2); L.position.set(x, 19.5, z); s.add(L); }
  // --- costume floor (z > 0 region, x < 0)
  const masks = [["#f2f2f2", "skull"], ["#f6f6f6", "ghost"], ["#3fbf3f", "alien"], ["#e8761c", "pk"]];
  for (let r = 0; r < 3; r++) for (let c = 0; c < 8; c++) { const [col] = masks[(r + c) % 4]; const m = mesh(new THREE.SphereGeometry(0.75, 14, 10), plastic(col, { rough: 0.6 }), -20 + c * 2.2, 9 + r * 2.4, -15.4); m.scale.set(1, 1.2, 0.5); s.add(m); s.add(mesh(new THREE.SphereGeometry(0.16, 8, 6), plastic("#000"), -20.3 + c * 2.2, 9.3 + r * 2.4, -15.05)); s.add(mesh(new THREE.SphereGeometry(0.16, 8, 6), plastic("#000"), -19.7 + c * 2.2, 9.3 + r * 2.4, -15.05)); }
  const cand = new THREE.Group(); cand.position.set(-8, 17, -4); s.add(cand);
  for (let i = 0; i < 8; i++) { const a = i / 8 * 6.28; cand.add(mesh(new THREE.CylinderGeometry(0.15, 0.15, 0.8, 8), plastic("#f0e6d0"), Math.cos(a) * 2.2, 0, Math.sin(a) * 2.2)); cand.add(mesh(new THREE.SphereGeometry(0.16, 8, 6), glow("#ffb030", 12), Math.cos(a) * 2.2, 0.55, Math.sin(a) * 2.2, false)); }
  cand.add(mesh(new THREE.TorusGeometry(2.2, 0.08, 6, 32), plastic("#2a1a10"), 0, -0.3, 0).rotateX(Math.PI / 2));
  const cl = new THREE.PointLight(0xffb040, 50, 25, 2); cl.position.set(-8, 16, -4); s.add(cl);
  return { mood: "dark-neon-int", scene: s, look: { exposure: 1.0, bloom: 0.6, bloomThreshold: 0.75, sat: 1.25, tint: [1.12, 0.88, 0.8] }, board };
}
export function counterArea(s, boardKind = "base") {
  const g = new THREE.Group(); s.add(g);
  const wood = plastic("#2a0f06", { rough: 0.4 });
  g.add(box(14, 4, 2.4, wood, 6, 2, -8, 0.06)); g.add(box(14.6, 0.3, 2.8, plastic("#3d1a0c", { rough: 0.3 }), 6, 4.15, -8, 0.04));
  const bell = mesh(new THREE.SphereGeometry(0.45, 20, 12, 0, 7, 0, 1.7), plastic("#d4a640", { metal: 1, rough: 0.2 }), 9, 4.3, -7.6); g.add(bell);
  const lan = mesh(new THREE.CylinderGeometry(0.6, 0.6, 1.8, 20), glow("#ffb238", 4), -0.2, 5.2, -7.6); g.add(lan); const ll = new THREE.PointLight(0xffa030, 25, 14, 2); ll.position.set(-0.2, 5.5, -6.8); g.add(ll);
  const lines = boardKind === "leo" ? ["TODAY'S PRICES", "COSTUME: WAS $50, NOW $100", "MASK: WAS $20, NOW $40", "LEO: $200"] : ["TODAY'S PRICES", "COSTUME: WAS $50, NOW $100", "MASK: WAS $20, NOW $40", "NO REFUNDS"];
  const b = textPlate(lines, { w: 12, h: 4.2, px: 2048, fg: "#f2e2c2", font: "Bebas Neue", weight: 400, size: 0.2 }); b.position.set(6, 13.5, -15.6); g.add(b);
  const staff = textPlate(["STAFF ONLY"], { w: 3.2, h: 0.9, bg: "#a8121a", fg: "#f2e2c2" }); staff.position.set(16, 11.6, -15.6); g.add(staff); g.add(box(4, 9, 0.2, plastic("#0a0202"), 16, 4.5, -15.65, 0));
  const open = textPlate(["OPEN"], { w: 3.2, h: 1.2, fg: "#ff9a1c", neon: 3.2, glowColor: "#ff6a00" }); open.position.set(6, 18.4, -15.5); g.add(open);
  return g;
}
export function mannequins(s) {
  const g = new THREE.Group(); s.add(g);
  const pk = new THREE.Group(); pk.add(box(2.4, 4, 1.6, plastic("#e8761c"), 0, 2.2, 0, 0.3)); const hd = jackOLantern({ r: 1.4, lit: false }); hd.position.y = 5.6; pk.add(hd); pk.add(box(1.2, 0.3, 0.6, plastic("#3a8a2a"), 0, 7, 0, 0.1)); pk.position.set(-6, 0, 2); g.add(pk);
  const sk = new THREE.Group(); sk.add(box(2, 6.6, 1, plastic("#111"), 0, 3.3, 0, 0.08)); for (let i = 0; i < 5; i++) sk.add(box(1.4, 0.15, 0.05, plastic("#eee"), 0, 4.6 + i * 0.35, 0.53, 0.02)); sk.add(mesh(new THREE.SphereGeometry(0.75, 16, 12), plastic("#f2f2f2"), 0, 7.4, 0)); sk.position.set(-1.5, 0, 0); g.add(sk);
  const gh = new THREE.Group(); const gm = mesh(new THREE.CapsuleGeometry(1.4, 4, 8, 16), plastic("#f5f5f2", { rough: 0.7 }), 0, 3.4, 0); gh.add(gm); gh.add(mesh(new THREE.SphereGeometry(0.25, 8, 6), plastic("#000"), -0.5, 5, 1.3)); gh.add(mesh(new THREE.SphereGeometry(0.25, 8, 6), plastic("#000"), 0.5, 5, 1.3)); gh.add(mesh(new THREE.SphereGeometry(0.35, 8, 6), plastic("#000"), 0, 4.1, 1.35)); gh.position.set(2.5, 0, 1.5); g.add(gh);
  const gr = new THREE.Group(); gr.add(box(2.4, 4.6, 1.4, plastic("#3fa83a"), 0, 2.6, 0, 0.3)); gr.add(box(1.8, 1.8, 1.6, plastic("#3fa83a"), 0, 5.8, 0, 0.3)); gr.add(mesh(new THREE.SphereGeometry(0.25, 8, 6), glow("#ffff40", 3), -0.4, 6, 0.85)); gr.add(mesh(new THREE.SphereGeometry(0.25, 8, 6), glow("#ffff40", 3), 0.4, 6, 0.85)); gr.position.set(-10, 0, 0); g.add(gr);
  return g;
}
