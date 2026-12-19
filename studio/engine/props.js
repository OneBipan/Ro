// Shared props: jack-o'-lanterns, string lights, neon/text signs, lamps, fences, trees. All procedural.
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
import { plastic, glow, canvasTex, rng } from "./core.js";

export const mesh = (geo, mat, x = 0, y = 0, z = 0, cast = true) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = cast; m.receiveShadow = true; return m; };
export const box = (w, h, d, mat, x = 0, y = 0, z = 0, r = 0.05) => mesh(r > 0 ? new RoundedBoxGeometry(w, h, d, 2, Math.min(r, w / 2, h / 2, d / 2)) : new THREE.BoxGeometry(w, h, d), mat, x, y, z);

// ribbed pumpkin geometry (sphere with radial ribs)
export function pumpkinGeo(r = 1, ribs = 10, squash = 0.8) {
  const g = new THREE.SphereGeometry(r, 48, 32); const p = g.attributes.position; const v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const a = Math.atan2(v.z, v.x); const k = 1 - 0.07 * Math.pow(Math.abs(Math.cos(a * ribs / 2)), 0.6); v.x *= k; v.z *= k; v.y *= squash; v.y -= 0.12 * r * Math.pow(1 - Math.abs(v.y / r), 4) * Math.sign(v.y) * 0; p.setXYZ(i, v.x, v.y, v.z); }
  g.computeVertexNormals(); return g;
}
function carvedFace(kind = "classic") {
  return canvasTex(512, 512, (g, W) => {
    g.fillStyle = "#000"; g.fillRect(0, 0, W, W); g.fillStyle = "#fff";
    const tri = (x, y, s, flip) => { g.beginPath(); g.moveTo(x - s, y + (flip ? -s : s) * 0.6); g.lineTo(x + s, y + (flip ? -s : s) * 0.6); g.lineTo(x + (flip ? s * 0.6 : 0), y - (flip ? -s : s) * 0.9); g.fill(); };
    if (kind === "evil") { g.beginPath(); g.moveTo(130, 190); g.lineTo(230, 240); g.lineTo(150, 270); g.fill(); g.beginPath(); g.moveTo(382, 190); g.lineTo(282, 240); g.lineTo(362, 270); g.fill(); }
    else { tri(180, 220, 55); tri(332, 220, 55); }
    tri(256, 290, 22);
    g.beginPath(); g.moveTo(110, 330); const n = 7; for (let i = 0; i <= n; i++) { const x = 110 + (292 / n) * i; g.lineTo(x, 330 + (i % 2 ? 30 : -5)); } g.lineTo(402, 330); g.quadraticCurveTo(256, 470, 110, 330); g.fill();
  });
}
const FACES = {};
export function jackOLantern({ r = 1, lit = true, color = "#e8761c", face = "classic", light = 0, ei = 2.4 } = {}) {
  const grp = new THREE.Group();
  const em = FACES[face] ||= carvedFace(face);
  const mat = plastic(color, { rough: 0.55, emissive: lit ? 0xffb238 : 0x000000, ei: lit ? ei : 0, emap: em });
  const body = mesh(pumpkinGeo(r), mat); grp.add(body);
  // map the carved face only to the front: rotate UVs so face is +Z (sphere seam is at -X)
  body.rotation.y = -Math.PI / 2;
  const stem = mesh(new THREE.CylinderGeometry(r * 0.09, r * 0.13, r * 0.45, 8), plastic("#4d6b25", { rough: 0.8 }), 0, r * 0.85, 0); stem.rotation.z = 0.2; grp.add(stem);
  if (light) { const L = new THREE.PointLight(0xff9a2e, light, r * 8, 2); L.position.set(0, 0, r * 1.3); grp.add(L); }
  return grp;
}
export function bulbs(points, colors = ["#ff8a1c", "#b04bff"], size = 0.12, ei = 6) {
  const grp = new THREE.Group(); const geo = new THREE.SphereGeometry(size, 10, 8);
  points.forEach((p, i) => { const m = new THREE.Mesh(geo, glow(colors[i % colors.length], ei)); m.position.copy(p); grp.add(m); });
  return grp;
}
export const lineOf = (a, b, n) => Array.from({ length: n }, (_, i) => new THREE.Vector3().lerpVectors(a, b, i / (n - 1)).add(new THREE.Vector3(0, -Math.sin(Math.PI * i / (n - 1)) * 0.35, 0)));

// text plate (canvas). opts: {w,h (world), px, bg, fg, font, lines, neon (emissive), border}
export function textPlate(lines, o = {}) {
  const W = o.px ?? 1024, H = Math.round(W * (o.h ?? 1) / (o.w ?? 4));
  const tx = canvasTex(W, H, (g) => {
    g.fillStyle = o.bg ?? "rgba(0,0,0,0)"; g.fillRect(0, 0, W, H);
    if (o.border) { g.strokeStyle = o.border; g.lineWidth = H * 0.06; g.strokeRect(H * 0.06, H * 0.06, W - H * 0.12, H - H * 0.12); }
    const n = lines.length; const fs = o.size ? o.size * H : (H / n) * 0.72; g.font = `${o.weight ?? 900} ${fs}px ${o.font ?? "Montserrat"}`; g.textAlign = "center"; g.textBaseline = "middle";
    lines.forEach((ln, i) => { const y = (H / n) * (i + 0.5); if (o.glowColor) { g.shadowColor = o.glowColor; g.shadowBlur = fs * 0.35; } g.fillStyle = o.fg ?? "#fff"; g.fillText(ln, W / 2, y, W * 0.94); g.shadowBlur = 0; });
  });
  const mat = o.neon ? new THREE.MeshStandardMaterial({ map: tx, emissive: 0xffffff, emissiveMap: tx, emissiveIntensity: o.neon, transparent: true, roughness: 0.6 }) : new THREE.MeshStandardMaterial({ map: tx, transparent: true, roughness: 0.8 });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(o.w ?? 4, o.h ?? 1), mat); return m;
}
export function lollipopTree(color, h = 6, r = 2.4, trunk = "#5a3a22") {
  const g = new THREE.Group(); g.add(box(0.6, h, 0.6, plastic(trunk, { rough: 0.9 }), 0, h / 2, 0, 0.1));
  const crown = mesh(new THREE.IcosahedronGeometry(r, 0), plastic(color, { rough: 0.7, flat: true }), 0, h + r * 0.6, 0); crown.material.flatShading = true; g.add(crown); return g;
}
export function lamp(h = 7, color = "#ffd27a", L = 0) {
  const g = new THREE.Group(); const m = plastic("#1a1a1a", { rough: 0.5, metal: 0.4 });
  g.add(box(0.3, h, 0.3, m, 0, h / 2, 0, 0.05)); g.add(box(0.7, 0.9, 0.7, m, 0, h + 0.3, 0, 0.08)); g.add(mesh(new THREE.SphereGeometry(0.35, 16, 12), glow(color, 8), 0, h + 0.3, 0, false));
  if (L) { const p = new THREE.PointLight(color, L, 16, 2); p.position.set(0, h, 0.4); g.add(p); }
  return g;
}
export function fence(len, h = 3, color = "#151515") {
  const g = new THREE.Group(); const m = plastic(color, { rough: 0.4, metal: 0.5 });
  g.add(box(len, 0.2, 0.2, m, 0, h - 0.2, 0, 0)); g.add(box(len, 0.2, 0.2, m, 0, 0.6, 0, 0));
  for (let x = -len / 2; x <= len / 2; x += 0.6) { g.add(box(0.12, h, 0.12, m, x, h / 2, 0, 0)); g.add(mesh(new THREE.ConeGeometry(0.12, 0.35, 4), m, x, h + 0.15, 0)); }
  return g;
}
export function groundTex(base, spec = "#000", n = 4000, seed = 3, scale = 2) {
  return canvasTex(512, 512, (g, W) => { g.fillStyle = base; g.fillRect(0, 0, W, W); const R = rng(seed); for (let i = 0; i < n; i++) { g.fillStyle = spec; g.globalAlpha = R() * 0.12; g.fillRect(R() * W, R() * W, 2 + R() * 3, 2 + R() * 3); } }, { repeat: [scale, scale] });
}
export function planks(base = "#5a2a17", line = "#2e140b", n = 8, seed = 4) {
  return canvasTex(512, 512, (g, W) => { const R = rng(seed); for (let i = 0; i < n; i++) { const s = W / n; g.fillStyle = base; g.globalAlpha = 1; g.fillRect(0, i * s, W, s); g.globalAlpha = 0.18; g.fillStyle = R() > 0.5 ? "#000" : "#fff"; g.fillRect(0, i * s, W, s); g.globalAlpha = 1; g.fillStyle = line; g.fillRect(0, i * s, W, 3); const off = R() * W; g.fillRect(off, i * s, 3, s); } }, { repeat: [3, 3] });
}
export function bricks(base = "#8d3b2a", mortar = "#c9b8a6", seed = 5) {
  return canvasTex(512, 512, (g, W) => { const R = rng(seed); g.fillStyle = mortar; g.fillRect(0, 0, W, W); const bh = W / 16, bw = W / 6; for (let r = 0; r < 16; r++) for (let c = -1; c < 7; c++) { g.fillStyle = base; g.globalAlpha = 0.85 + R() * 0.15; g.fillRect(c * bw + (r % 2) * bw / 2 + 2, r * bh + 2, bw - 4, bh - 4); } }, { repeat: [3, 3] });
}
