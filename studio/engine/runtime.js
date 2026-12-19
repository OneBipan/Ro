// Shot player: builds every set once, instantiates each shot's actors, and renders the frame for time t.
import * as THREE from "three";
import { makeRenderer, makeComposer, envTexture, track, preloadTex } from "./core.js";
import { avatar, applyPose, poseAt, preloadFaces } from "./kit.js";
import { monster, poseMonster } from "./monster.js";
import * as SETS from "./sets.js";

export async function start(film, { W, H, fps }) {
  for (const [fam, file, desc] of film.fonts || []) { try { const f = new FontFace(fam, `url(assets/fonts/${file})`, desc || {}); await f.load(); document.fonts.add(f); } catch (e) { console.warn("font", fam, e); } }
  await preloadFaces(film.faces || []);
  await preloadTex(film.textures || ["brick", "grass", "carpet", "asphalt", "woodfloor", "planks", "concrete", "moon"]);
  const canvas = document.getElementById("stage");
  const renderer = makeRenderer(canvas, W, H); const env = envTexture(renderer);
  const post = makeComposer(renderer, W, H);
  const sets = {};
  for (const [key, def] of Object.entries(film.sets)) { const r = SETS[def.fn](env, def.arg); r.key = r.mood || def.fn; if (def.extra) for (const [fn, arg] of def.extra) SETS[fn](r.scene, arg); sets[key] = r; }
  const CAMS = window.__CAMS || {};
  // camera from grammar: kind -> {dist (head heights), up (head heights above eye line), yaw (rad from subject front), fov, push (fraction of dist per second)}
  function grammarCam(sh) {
    const gk = CAMS[sh.kind] || sh.grammar; if (!gk || sh.cam) return sh.cam;
    const subj = (sh.actors || []).find(a => a.who === sh.subject) || sh.actors[0]; const p0 = subj.keys[0][1]; const sc = (film.cast[subj.who].scale ?? 1); const hh = 1.2 * sc;
    const eye = [p0.x || 0, (p0.y || 0) + 4.62 * sc, p0.z || 0]; const yaw = (p0.ry || 0) + (gk.yaw || 0); const d = gk.dist * hh; const dur = sh.t1 - sh.t0;
    const at = (k) => [eye[0] + Math.sin(yaw) * d * k, eye[1] + gk.up * hh, eye[2] + Math.cos(yaw) * d * k];
    return [[0, { p: at(1), l: eye, fov: gk.fov }], [dur, { p: at(1 - (gk.push || 0) * dur), l: eye, fov: gk.fov }, "linear"]];
  }
  const shots = film.shots.map((sh) => {
    sh.cam = grammarCam(sh);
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
  function camstat(cur) { // the shot's camera described relative to its main subject, in head heights, so it transfers to any world
    const sh = cur.sh; const main = cur.actors.find(x => x.a.who === sh.subject) || cur.actors.find(x => !/^c[0-9]+$/.test(x.a.who));
    const c0 = sh.cam[0][1], c1 = sh.cam[sh.cam.length - 1][1]; const dur = sh.t1 - sh.t0;
    const out = { shot: sh.id, kind: sh.kind || null, mood: cur.set.key, fov: c0.fov ?? 50, dur: +dur.toFixed(2) };
    if (main) { const head = main.isM ? main.obj.userData.head : main.obj.userData.headG; head.getWorldPosition(V); const hh = main.isM ? 2.5 : 1.2 * (film.cast[main.a.who].scale ?? 1);
      const P = new THREE.Vector3(...c0.p), P1 = new THREE.Vector3(...c1.p); const d0 = P.distanceTo(V), d1 = P1.distanceTo(V);
      const fwd = new THREE.Vector3(0, 0, 1).applyAxisAngle(new THREE.Vector3(0, 1, 0), main.obj.rotation.y); const to = P.clone().sub(V); to.y = 0;
      Object.assign(out, { subject: main.a.who, dist: +(d0 / hh).toFixed(2), up: +((P.y - V.y) / hh).toFixed(2), yaw: +Math.atan2(fwd.clone().cross(to).y, fwd.dot(to)).toFixed(2), push: +(((d0 - d1) / d0) / Math.max(dur, 0.01)).toFixed(3) }); }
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
    const lk = { ...cur.set.look, ...(cur.sh.look || {}) }; const g = (window.__GRADE || {})[String(shots.indexOf(cur) + 1)] || (window.__LOOKS || {})[cur.set.key];
    if (g) { lk.exposure = (lk.exposure ?? 1) * g.exposure; const tn = lk.tint || [1, 1, 1]; lk.tint = tn.map((x, i) => x * g.tint[i]); lk.sat = (lk.sat ?? 1.15) * g.sat; }
    post.set(cur.set.scene, cur.cam, lk, Math.round(t * fps));
    post.composer.render();
    if (!logged.has(cur.sh.id)) { logged.add(cur.sh.id); console.warn("HF_FRAMING " + JSON.stringify({ shot: cur.sh.id, t: +t.toFixed(2), actors: framing(cur) })); console.warn("HF_CAMSTAT " + JSON.stringify(camstat(cur))); }
  }
  return { renderAt };
}
