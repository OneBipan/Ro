// Shot player: builds every set once, instantiates each shot's actors, and renders the frame for time t.
import * as THREE from "three";
import { makeRenderer, makeComposer, envTexture, track } from "./core.js";
import { avatar, applyPose, poseAt, preloadFaces } from "./kit.js";
import { monster, poseMonster } from "./monster.js";
import * as SETS from "./sets.js";

export async function start(film, { W, H, fps }) {
  for (const [fam, file, desc] of film.fonts || []) { try { const f = new FontFace(fam, `url(assets/fonts/${file})`, desc || {}); await f.load(); document.fonts.add(f); } catch (e) { console.warn("font", fam, e); } }
  await preloadFaces(film.faces || []);
  const canvas = document.getElementById("stage");
  const renderer = makeRenderer(canvas, W, H); const env = envTexture(renderer);
  const post = makeComposer(renderer, W, H);
  const sets = {};
  for (const [key, def] of Object.entries(film.sets)) { const r = SETS[def.fn](env, def.arg); if (def.extra) for (const [fn, arg] of def.extra) SETS[fn](r.scene, arg); sets[key] = r; }
  const shots = film.shots.map((sh) => {
    const set = sets[sh.set]; const group = new THREE.Group(); group.visible = false; set.scene.add(group);
    const actors = (sh.actors || []).map((a) => { const spec = film.cast[a.who]; const obj = spec.monster ? monster() : avatar(spec); group.add(obj); return { obj, a, isM: !!spec.monster }; });
    const cam = new THREE.PerspectiveCamera(sh.cam[0][1].fov ?? 50, W / H, 0.1, 1200);
    if (sh.build) sh.build(group, THREE);
    return { sh, set, group, actors, cam };
  });
  for (const s of shots) { s.group.visible = true; renderer.compile(s.set.scene, s.cam); s.group.visible = false; }
  let active = null;
  const V = new THREE.Vector3(); const logged = new Set();
  function framing(cur) { // where each named actor's head lands on screen (NDC); crowd actors (c*) are ignored
    const out = [];
    for (const { obj, a, isM } of cur.actors) {
      if (/^c[0-9]+$/.test(a.who) || a.offscreen) continue;
      const head = isM ? obj.userData.head : obj.userData.headG; head.getWorldPosition(V); V.project(cur.cam);
      const inF = Math.abs(V.x) <= 1 && Math.abs(V.y) <= 1 && V.z < 1 && V.z > -1;
      out.push({ who: a.who, x: +V.x.toFixed(2), y: +V.y.toFixed(2), inFrame: inF, partial: !!a.partial });
    }
    return out;
  }
  const PREVIEW = window.__PREVIEW_TIMES || null;
  function renderAt(tIn) {
    const t = PREVIEW ? PREVIEW[Math.min(PREVIEW.length - 1, Math.floor(tIn * (window.__PREVIEW_FPS || 1) + 1e-6))] : tIn;
    let cur = shots[shots.length - 1]; for (const s of shots) if (t >= s.sh.t0 && t < s.sh.t1) { cur = s; break; }
    if (active && active !== cur) active.group.visible = false; cur.group.visible = true; active = cur;
    const lt = t - cur.sh.t0;
    for (const { obj, a, isM } of cur.actors) { const p = poseAt(a.keys, lt); if (isM) poseMonster(obj, p, lt); else applyPose(obj, p, lt); }
    const P = track(cur.sh.cam.map(([k, v, e]) => [k, v.p, e]), lt), L = track(cur.sh.cam.map(([k, v, e]) => [k, v.l, e]), lt), F = track(cur.sh.cam.map(([k, v, e]) => [k, v.fov ?? 50, e]), lt);
    const shake = cur.sh.shake || 0; const sx = shake * Math.sin(t * 37.1) * 0.05, sy = shake * Math.sin(t * 29.7 + 1) * 0.05;
    cur.cam.position.set(P[0] + sx, P[1] + sy, P[2]); cur.cam.fov = F; cur.cam.up.set(...(cur.sh.up || [0, 1, 0])); cur.cam.lookAt(L[0], L[1], L[2]); cur.cam.updateProjectionMatrix();
    const lk = { ...cur.set.look, ...(cur.sh.look || {}) }; const g = (window.__GRADE || {})[String(shots.indexOf(cur) + 1)];
    if (g) { lk.exposure = (lk.exposure ?? 1) * g.exposure; const tn = lk.tint || [1, 1, 1]; lk.tint = tn.map((x, i) => x * g.tint[i]); lk.sat = (lk.sat ?? 1.15) * g.sat; }
    post.set(cur.set.scene, cur.cam, lk, Math.round(t * fps));
    post.composer.render();
    if (!logged.has(cur.sh.id)) { logged.add(cur.sh.id); console.warn("HF_FRAMING " + JSON.stringify({ shot: cur.sh.id, t: +t.toFixed(2), actors: framing(cur) })); }
  }
  return { renderAt };
}
