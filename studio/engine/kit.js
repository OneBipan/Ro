// Roblox R6 avatar kit, built only from code. Units = studs. Root origin at the feet, facing +Z.
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
import { plastic, canvasTex, track, rng } from "./core.js";

const G = {};
const rbox = (w, h, d, r = 0.08) => (G[`${w}|${h}|${d}|${r}`] ||= new RoundedBoxGeometry(w, h, d, 3, r));
export function part(w, h, d, mat, r) { const m = new THREE.Mesh(rbox(w, h, d, r), mat); m.castShadow = m.receiveShadow = true; return m; }

// ---------- fabric textures (all procedural) ----------
const TEX = {};
export function plaid(a, b, line = null, n = 6) {
  const k = `plaid${a}${b}${line}${n}`; if (TEX[k]) return TEX[k];
  return (TEX[k] = canvasTex(256, 256, (g, W) => {
    g.fillStyle = a; g.fillRect(0, 0, W, W); const s = W / n;
    g.globalAlpha = 0.55; g.fillStyle = b;
    for (let i = 0; i < n; i += 2) { g.fillRect(i * s, 0, s, W); g.fillRect(0, i * s, W, s); }
    g.globalAlpha = 0.9; if (line) { g.strokeStyle = line; g.lineWidth = 2; for (let i = 0; i < n; i++) { g.beginPath(); g.moveTo(i * s + s / 2, 0); g.lineTo(i * s + s / 2, W); g.stroke(); g.beginPath(); g.moveTo(0, i * s + s / 2); g.lineTo(W, i * s + s / 2); g.stroke(); } }
  }));
}
function printed(base, text, ink) {
  const k = `pr${base}${text}${ink}`; if (TEX[k]) return TEX[k];
  return (TEX[k] = canvasTex(512, 512, (g, W) => { g.fillStyle = base; g.fillRect(0, 0, W, W); g.fillStyle = ink; g.font = "900 120px Montserrat"; g.textAlign = "center"; g.fillText(text, W / 2, W * 0.45); }));
}
function weave(color) { // woven fabric: per-pixel noise, soft folds, darker towards seams; used as colour map + bump
  const k = `wv${color}`; if (TEX[k]) return TEX[k];
  return (TEX[k] = canvasTex(256, 256, (g, W) => { g.fillStyle = color; g.fillRect(0, 0, W, W); const R = rng(11); const id = g.getImageData(0, 0, W, W), d = id.data;
    for (let y = 0; y < W; y++) for (let x = 0; x < W; x++) { const i = (y * W + x) * 4; const n = (R() - 0.5) * 10 + ((x + y) % 4 < 2 ? 3 : -3) + 4 * Math.sin(x * 0.05 + Math.sin(y * 0.04) * 2) * Math.sin(y * 0.02); const edge = Math.min(x, y, W - 1 - x, W - 1 - y) < 6 ? -22 : 0;
      for (let c = 0; c < 3; c++) d[i + c] = Math.max(0, Math.min(255, d[i + c] + n + edge)); } g.putImageData(id, 0, 0); }));
}
function cloth(color, rough = 0.85) { const t = weave(color); return plastic(0xffffff, { map: t, bumpMap: t, bumpScale: 0.12, rough, sheen: 0.3, sheenColor: color }); }
function fabric(spec, fallback) {
  if (!spec) return cloth(fallback);
  if (typeof spec === "string") return cloth(spec);
  if (spec.plaid) return plastic(0xffffff, { map: plaid(...spec.plaid), rough: 0.7 });
  if (spec.print) return plastic(0xffffff, { map: printed(spec.base, spec.print, spec.ink), rough: 0.7 });
  return plastic(spec.color ?? fallback, { rough: spec.rough ?? 0.6 });
}

// ---------- faces: PNG decals on the front of the head ----------
const loader = new THREE.TextureLoader();
const FACE = {};
export function faceTex(name) {
  if (!FACE[name]) { const t = loader.load(`assets/faces/${name}.png`); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; FACE[name] = t; }
  return FACE[name];
}
export function preloadFaces(names) { return Promise.all(names.map(n => new Promise(res => { const t = loader.load(`assets/faces/${n}.png`, () => res(), undefined, () => res()); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; FACE[n] = t; }))); }

// ---------- hair and hats ----------
// tapered, curved hair strand (Roblox mesh-hair look): radius r0 at the root -> r1 at the tip, flattened by flat
function strand(pts, r0, r1, mat, flat = 0.6, seg = 14) {
  const curve = new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p)));
  const geo = new THREE.TubeGeometry(curve, seg, 1, 7, false); const pos = geo.attributes.position; const v = new THREE.Vector3();
  for (let i = 0; i <= seg; i++) { const u = i / seg; const c = curve.getPointAt(u); const t = curve.getTangentAt(u); const side = new THREE.Vector3().crossVectors(t, new THREE.Vector3(0, 1, 0.001)).normalize();
    const r = r0 + (r1 - r0) * Math.pow(u, 0.8); for (let j = 0; j <= 7; j++) { const k = i * 8 + j; v.fromBufferAttribute(pos, k).sub(c); const along = v.dot(side); v.addScaledVector(side, -along * (1 - flat)); v.multiplyScalar(r); v.add(c); pos.setXYZ(k, v.x, v.y, v.z); } }
  geo.computeVertexNormals(); const m = new THREE.Mesh(geo, mat); m.castShadow = true; m.receiveShadow = true; return m;
}
function strandHair(kind, color, seed = 3) {
  const g = new THREE.Group(); const m = plastic(color, { rough: 0.55 }); const R = rng(seed);
  const cap = new THREE.Mesh(new THREE.SphereGeometry(0.69, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.52), m); cap.position.set(0, 0.2, -0.03); cap.scale.set(1.02, 0.95, 1.04); cap.castShadow = true; g.add(cap);
  const dir = (a, e) => [Math.cos(e) * Math.sin(a), Math.sin(e), Math.cos(e) * Math.cos(a)];
  if (kind === "mop_spiky") { // voluminous messy mop (Leo): thick tufts sweeping out and a little up, a heavy fringe down to the brows
    for (let i = 0; i < 44; i++) { const a = R() * Math.PI * 2, e = 0.15 + R() * 1.25; const d = dir(a, e); const root = [d[0] * 0.55, 0.25 + d[1] * 0.5, d[2] * 0.55 - 0.04];
      if (d[2] > 0.6 && e < 0.55) continue; const L = 0.35 + R() * 0.3; const up = 0.25 + R() * 0.45;
      const tip = [root[0] + d[0] * L * 1.3 + (R() - 0.5) * 0.2, root[1] + up * L + 0.08, root[2] + d[2] * L * 1.2 + (R() - 0.5) * 0.2];
      const mid = [(root[0] + tip[0]) / 2 + d[0] * 0.08, (root[1] + tip[1]) / 2 + 0.1, (root[2] + tip[2]) / 2 + d[2] * 0.08];
      g.add(strand([root, mid, tip], 0.26 + R() * 0.08, 0.02, m, 0.5)); }
    for (let i = 0; i < 9; i++) { const x = -0.56 + i * 0.14; g.add(strand([[x * 0.8, 0.62, 0.3], [x * 1.0 + 0.04, 0.55, 0.62], [x * 1.05 + (R() - 0.5) * 0.12, 0.3 - R() * 0.08, 0.7]], 0.2, 0.03, m, 0.45)); }
  }
  if (kind === "shag") { // messy dark shag with bangs (Max)
    for (let i = 0; i < 30; i++) { const a = R() * Math.PI * 2, e = 0.1 + R() * 1.2; const d = dir(a, e); const root = [d[0] * 0.62, 0.22 + d[1] * 0.55, d[2] * 0.62 - 0.03];
      const front = d[2] > 0.3; const L = 0.45 + R() * 0.3; const tip = [root[0] * 1.25 + (R() - 0.5) * 0.2, root[1] - L * (front ? 0.7 : 1.0), root[2] * 1.15 + (front ? 0.1 : -0.05)];
      g.add(strand([root, [root[0] * 1.2, root[1] - L * 0.3, root[2] * 1.12], tip], 0.17, 0.02, m, 0.5)); }
  }
  if (kind === "long_flow") { // long flowing hair, centre part, face clear (Mom)
    for (let i = 0; i < 34; i++) { const t = i / 33; const a = Math.PI * (0.32 + 1.36 * t); const s = Math.sin(a), c = Math.cos(a); const x0 = s * 0.66, z0 = c * 0.66 - 0.05; const L = 2.4 + R() * 0.5;
      const pts = [[x0 * 0.5, 0.7, z0 * 0.5], [x0, 0.35, z0], [x0 * 1.12, -0.2, z0 * 1.08 - 0.05], [x0 * 1.18 + Math.sin(i) * 0.08, -0.2 - L * 0.35, z0 * 1.05 - 0.12], [x0 * 1.1 - Math.sin(i) * 0.1, -0.2 - L * 0.7, z0 - 0.2], [x0 * 1.12 + (R() - 0.5) * 0.2, -0.2 - L, z0 - 0.3 + (R() - 0.5) * 0.1]];
      g.add(strand(pts, 0.17, 0.05, m, 0.4, 18)); }
  }
  return g;
}
function hair(kind, color) {
  if (["mop_spiky", "shag", "long_flow"].includes(kind)) return strandHair(kind, color);
  const g = new THREE.Group(); const m = plastic(color, { rough: 0.55 });
  const add = (o, x, y, z, rx = 0, ry = 0, rz = 0) => { o.position.set(x, y, z); o.rotation.set(rx, ry, rz); o.castShadow = true; g.add(o); return o; };
  const cone = (r, h) => new THREE.Mesh(new THREE.ConeGeometry(r, h, 6), m);
  if (kind === "none") return g;
  // cap that hugs the head top
  add(new THREE.Mesh(new THREE.SphereGeometry(0.7, 24, 12, 0, Math.PI * 2, 0, Math.PI * 0.5), m), 0, 0.35, -0.02).scale.set(1, 0.75, 1);
  if (kind === "spiky") { const R = rng(7); for (let i = 0; i < 11; i++) { const a = (i / 11) * Math.PI * 2; add(cone(0.22, 0.75), Math.cos(a) * 0.42, 0.75 + R() * 0.12, Math.sin(a) * 0.42 - 0.05, Math.sin(a) * 0.6, 0, -Math.cos(a) * 0.6); } add(cone(0.25, 0.8), 0, 1.0, 0); }
  if (kind === "blond_spiky") { for (let i = 0; i < 7; i++) { const x = -0.5 + i / 6; add(cone(0.2, 0.7), x, 0.85, 0.35, 0.9, 0, -x * 0.6); } add(cone(0.3, 0.7), 0, 1.0, -0.1); }
  if (kind === "shaggy") { for (let i = 0; i < 6; i++) { const x = -0.5 + i / 5; add(part(0.24, 0.55, 0.18, m, 0.06), x, 0.45, 0.6, 0.15, 0, x * 0.2); } add(part(1.3, 0.55, 1.1, m, 0.2), 0, 0.55, -0.05); }
  if (kind === "short") { add(part(1.3, 0.35, 1.25, m, 0.15), 0, 0.62, -0.02); add(part(1.25, 0.25, 0.2, m, 0.08), 0, 0.5, 0.58, -0.3); }
  if (kind === "long") { // centre part, locks behind shoulders, face clear
    add(new THREE.Mesh(new THREE.SphereGeometry(0.74, 28, 14, 0, Math.PI * 2, 0, Math.PI * 0.55), m), 0, 0.22, -0.04).scale.set(1, 0.95, 1.02);
    for (let i = 0; i < 9; i++) { const x = -0.62 + i * 0.155; add(part(0.2, 2.0 + (i % 3) * 0.15, 0.22, m, 0.08), x, -0.55, -0.45 - Math.abs(x) * 0.1, 0.12, 0, x * 0.05); }
    add(part(0.22, 1.3, 0.35, m, 0.08), -0.68, -0.2, -0.05); add(part(0.22, 1.3, 0.35, m, 0.08), 0.68, -0.2, -0.05);
  }
  if (kind === "black_long") { add(part(1.35, 0.4, 1.3, m, 0.18), 0, 0.6, -0.02); for (let i = 0; i < 8; i++) { const x = -0.6 + i * 0.17; add(part(0.2, 1.8, 0.22, m, 0.08), x, -0.4, -0.5); } add(part(0.22, 1.4, 0.4, m, 0.08), -0.7, -0.15, 0.05); add(part(0.22, 1.4, 0.4, m, 0.08), 0.7, -0.15, 0.05); }
  return g;
}
function hat(kind) {
  const g = new THREE.Group(); if (!kind) return g;
  if (kind === "plaid_ears") { const m = plastic(0xffffff, { map: plaid("#c21d1d", "#111111", null, 4), rough: 0.7 }); const c = new THREE.Mesh(new THREE.SphereGeometry(0.72, 24, 12, 0, 7, 0, 1.6), m); c.position.y = 0.38; g.add(c); for (const s of [-1, 1]) { const e = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 0.12, 24), m); e.rotation.x = Math.PI / 2; e.position.set(s * 0.65, 1.05, 0); g.add(e); } }
  if (kind === "cowboy") { const m = plastic(0x6b4a2b, { rough: 0.8 }); const b = new THREE.Mesh(new THREE.CylinderGeometry(1.05, 1.05, 0.08, 32), m); b.position.y = 0.72; g.add(b); const c = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.62, 0.6, 24), m); c.position.y = 1.0; g.add(c); }
  if (kind === "bucket") { const m = plastic(0xd8c7a0, { rough: 0.9 }); const c = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.95, 0.55, 28, 1, true), m); c.position.y = 0.8; g.add(c); const t = new THREE.Mesh(new THREE.CircleGeometry(0.62, 28), m); t.rotation.x = -Math.PI / 2; t.position.y = 1.07; g.add(t); }
  if (kind === "cap") { const m = plastic(0xf2f2f2); const c = new THREE.Mesh(new THREE.SphereGeometry(0.68, 24, 12, 0, 7, 0, 1.6), m); c.position.y = 0.38; g.add(c); const v = part(1.0, 0.06, 0.6, m, 0.03); v.position.set(0, 0.55, 0.75); g.add(v); }
  if (kind === "red_cap") { const m = plastic(0xd42020); const c = new THREE.Mesh(new THREE.SphereGeometry(0.68, 24, 12, 0, 7, 0, 1.6), m); c.position.y = 0.38; g.add(c); const v = part(1.0, 0.06, 0.6, m, 0.03); v.position.set(0, 0.55, 0.75); g.add(v); }
  g.traverse(o => { if (o.isMesh) o.castShadow = true; });
  return g;
}

// ---------- the avatar ----------
// spec: {skin, head?, shirt, arms?, pants, shoes?, hair, hairColor, hat, face, scale, beard}
export function avatar(spec) {
  const root = new THREE.Group(); root.name = spec.name || "avatar";
  const skin = plastic(spec.skin ?? "#f5cd30");
  const shirt = fabric(spec.shirt, "#888"); const arms = spec.arms ? fabric(spec.arms) : (spec.sleeves === false ? skin : shirt);
  const pants = fabric(spec.pants, "#333");
  const hips = new THREE.Group(); hips.position.y = 2; root.add(hips);
  const torso = new THREE.Group(); hips.add(torso);
  const tm = part(2, 2, 1, shirt); tm.position.y = 1; torso.add(tm);
  if (spec.jacket) { const j = part(2.08, 2.02, 1.08, fabric(spec.jacket), 0.08); j.position.y = 1; j.scale.z = 1; torso.add(j); const open = part(0.7, 1.9, 0.02, shirt, 0.01); open.position.set(0, 1, 0.55); torso.add(open); }
  if (spec.seams !== false) { const dk = (c) => "#" + new THREE.Color(typeof c === "string" ? c : (c && (c.base || c.color)) || "#888").multiplyScalar(0.78).getHexString();
    const col = part(1.0, 0.14, 0.62, plastic(dk(spec.shirt), { rough: 0.8 }), 0.06); col.position.set(0, 2.0, 0.08); torso.add(col);
    const hem = part(2.04, 0.16, 1.04, plastic(dk(spec.shirt), { rough: 0.8 }), 0.05); hem.position.set(0, 0.1, 0); torso.add(hem);
    const belt = part(2.02, 0.12, 1.02, plastic(dk(spec.pants || "#333"), { rough: 0.7 }), 0.04); belt.position.set(0, -0.04, 0); hips.add(belt); }
  const limb = (mat, x, y, len = 2) => { const p = new THREE.Group(); p.position.set(x, y, 0); const m = part(1, len, 1, mat); m.position.y = -len / 2 + (y > 1 ? 0.15 : 0); p.add(m); return p; };
  const armL = limb(arms, -1.5, 1.85), armR = limb(arms, 1.5, 1.85); torso.add(armL, armR);
  if (spec.gloves) for (const a of [armL, armR]) { const h = part(1.04, 0.7, 1.04, plastic(spec.gloves, { rough: 0.5 })); h.position.y = -1.55; a.add(h); if (spec.claws) for (let i = 0; i < 4; i++) { const c = new THREE.Mesh(new THREE.ConeGeometry(0.09, 0.7, 6), plastic(spec.gloves)); c.position.set(-0.36 + i * 0.24, -2.1, 0.25); c.rotation.x = Math.PI; a.add(c); } }
  const legL = limb(pants, -0.5, 0), legR = limb(pants, 0.5, 0); hips.add(legL, legR);
  if (spec.cuffs) for (const l of [legL, legR]) { const c = part(1.03, 0.25, 1.03, plastic(spec.cuffs)); c.position.y = -1.55; l.add(c); }
  if (spec.shoes) for (const l of [legL, legR]) { const c = part(1.04, 0.35, 1.1, plastic(spec.shoes)); c.position.set(0, -1.8, 0.03); l.add(c); }
  const neck = new THREE.Group(); neck.position.y = 2; torso.add(neck);
  const headG = new THREE.Group(); headG.position.y = 0.62; neck.add(headG);
  // classic rounded cylinder head
  const prof = []; const R = 0.62, H = 0.6, r = 0.2;
  prof.push(new THREE.Vector2(0, -H)); for (let i = 0; i <= 6; i++) { const a = -Math.PI / 2 + (i / 6) * Math.PI / 2; prof.push(new THREE.Vector2(R - r + Math.cos(a) * r, -H + r + Math.sin(a) * r)); }
  for (let i = 0; i <= 6; i++) { const a = (i / 6) * Math.PI / 2; prof.push(new THREE.Vector2(R - r + Math.cos(a) * r, H - r + Math.sin(a) * r)); } prof.push(new THREE.Vector2(0, H));
  const hm = new THREE.Mesh(new THREE.LatheGeometry(prof, 40), plastic(spec.head ?? spec.skin ?? "#f5cd30")); hm.castShadow = hm.receiveShadow = true; headG.add(hm);
  const faceMat = new THREE.MeshStandardMaterial({ map: faceTex(spec.face || "neutral"), transparent: true, roughness: 0.5, polygonOffset: true, polygonOffsetFactor: -2, depthWrite: false });
  const fm = new THREE.Mesh(new THREE.CylinderGeometry(R + 0.006, R + 0.006, 1.2, 40, 1, true, -0.9, 1.8), faceMat); fm.renderOrder = 2; headG.add(fm);
  if (spec.beard) { const b = part(1.0, 0.55, 0.3, plastic(spec.beard, { rough: 0.9 }), 0.12); b.position.set(0, -0.35, 0.5); headG.add(b); }
  if (spec.mustache) { const b = part(0.7, 0.14, 0.12, plastic(spec.mustache), 0.05); b.position.set(0, -0.12, 0.62); headG.add(b); }
  headG.add(hair(spec.hair || "none", spec.hairColor || "#3b2416"));
  headG.add(hat(spec.hat));
  if (spec.hood) { const h = new THREE.Mesh(new THREE.SphereGeometry(0.82, 24, 16, Math.PI * 0.15, Math.PI * 1.7), plastic(spec.hood, { rough: 0.9, side: THREE.DoubleSide })); h.rotation.y = Math.PI * 0.85 + Math.PI; h.position.set(0, 0.1, -0.1); headG.add(h); const cape = part(2.3, 3.6, 0.25, plastic(spec.hood, { rough: 0.95 }), 0.1); cape.position.set(0, 0.1, -0.62); torso.add(cape); const robe = part(2.2, 2.2, 1.3, plastic(spec.hood, { rough: 0.95 }), 0.15); robe.position.set(0, -0.9, 0); hips.add(robe); }
  root.scale.setScalar(spec.scale ?? 1);
  root.userData = { hips, torso, armL, armR, legL, legR, neck, headG, faceMat, spec };
  return root;
}
// pose: {x,y,z, ry, walk (cycles/s), stride, lean, armL:[rx,rz], armR:[rx,rz], legL, legR, head:[rx,ry,rz], face, bob}
export function applyPose(av, p, t) {
  const u = av.userData; const w = p.walk || 0; const ph = t * w * Math.PI * 2; const s = (p.stride ?? 0.7) * (w ? 1 : 0);
  av.position.set(p.x || 0, p.y || 0, p.z || 0); av.rotation.set(p.rx || 0, p.ry || 0, p.rz || 0, "YXZ");
  u.hips.position.y = 2 + (w ? Math.abs(Math.sin(ph)) * 0.12 : 0) + (p.bob ? Math.sin(t * p.bob * 6.28) * 0.06 : 0);
  u.torso.rotation.set(p.lean || 0, 0, p.twist || 0);
  const aL = p.armL || [0, 0], aR = p.armR || [0, 0];
  u.armL.rotation.set(aL[0] + Math.sin(ph) * s, aL[2] || 0, aL[1]); u.armR.rotation.set(aR[0] - Math.sin(ph) * s, aR[2] || 0, aR[1]);
  u.legL.rotation.set((p.legL || 0) - Math.sin(ph) * s, 0, 0); u.legR.rotation.set((p.legR || 0) + Math.sin(ph) * s, 0, 0);
  const h = p.head || [0, 0, 0]; u.neck.rotation.set(h[0], h[1], h[2] || 0);
  if (p.face) { const tx = faceTex(p.face); if (u.faceMat.map !== tx) { u.faceMat.map = tx; u.faceMat.needsUpdate = true; } }
  if (p.tint !== undefined) av.traverse(o => { if (o.isMesh && o.material && o.material !== u.faceMat && o.material.color && !o.userData.keep) { o.material = o.material.clone(); } });
}
// keyed pose: keys = {t: [[t, {...}], ...]} merged; numeric fields interpolate, face steps
export function poseAt(keys, t, linear = false) {
  let a = keys[0], b = null; for (const k of keys) { if (k[0] <= t) a = k; else { b = k; break; } }
  if (!b) return a[1];
  const k = (t - a[0]) / (b[0] - a[0]); const e = (linear || b[1].ease === "linear") ? k : b[1].ease === "out" ? 1 - Math.pow(1 - k, 3) : (k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2);
  const out = { ...a[1] };
  for (const key of Object.keys(b[1])) { const va = a[1][key], vb = b[1][key]; if (typeof vb === "number" && typeof va === "number") out[key] = va + (vb - va) * e; else if (Array.isArray(vb) && Array.isArray(va)) out[key] = vb.map((x, i) => (va[i] ?? 0) + (x - (va[i] ?? 0)) * e); else if (key !== "face") out[key] = va ?? vb; }
  out.face = a[1].face; return out;
}
