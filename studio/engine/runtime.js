// Shot player: builds every set once, instantiates each shot's actors, and renders the frame for time t.
import * as THREE from "three";
import { makeRenderer, makeComposer, envTexture, track, preloadTex, loadHDR, TEX, SUB } from "./core.js";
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
  for (const h of new Set(Object.values(film.sets).map(d => d.hdr).filter(Boolean))) await loadHDR(h, renderer);
  const Q = { sub: window.__SUB ?? film.quality?.sub ?? 1, ao: window.__AO ?? film.quality?.ao ?? false, shutter: film.quality?.shutter ?? 0.5 / fps, sunAngle: film.quality?.sunAngle ?? 2.5 };
  const sets = {};
  for (const [key, def] of Object.entries(film.sets)) { const r = SETS[def.fn](env, def.arg); r.key = r.mood || def.fn; if (def.extra) for (const [fn, arg] of def.extra) SETS[fn](r.scene, arg); if (def.hdr && window.__HDR !== false && TEX["env_" + def.hdr]) { r.scene.environment = TEX["env_" + def.hdr]; r.scene.environmentIntensity = def.hdrI ?? 1; }
    r.suns = []; r.scene.traverse(o => { if (o.isDirectionalLight && o.castShadow) { o.userData.base = o.position.clone(); r.suns.push(o); } }); sets[key] = r; }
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
    if (sh.frame && !sh.cam) sh.cam = [[0, { p: [0, 5, 20], l: [0, 5, 0], fov: sh.frame[0][1].fov ?? 50 }]];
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
    if (sh.frame) return { ...out, frame: sh.frame.map(k => ({ t: k[0], ...k[1], on: undefined })) };
    if (main) { const head = main.isM ? main.obj.userData.head : main.obj.userData.headG; head.getWorldPosition(V); const hh = main.isM ? 2.5 : 1.2 * (film.cast[main.a.who].scale ?? 1);
      const P = new THREE.Vector3(...c0.p), P1 = new THREE.Vector3(...c1.p); const d0 = P.distanceTo(V), d1 = P1.distanceTo(V);
      const fwd = new THREE.Vector3(0, 0, 1).applyAxisAngle(new THREE.Vector3(0, 1, 0), main.obj.rotation.y); const to = P.clone().sub(V); to.y = 0;
      Object.assign(out, { subject: main.a.who, dist: +(d0 / hh).toFixed(2), up: +((P.y - V.y) / hh).toFixed(2), yaw: +Math.atan2(fwd.clone().cross(to).y, fwd.dot(to)).toFixed(2), push: +(((d0 - d1) / d0) / Math.max(dur, 0.01)).toFixed(3) }); }
    return out;
  }
  // ---- framing solver: a shot says WHERE its subject sits on screen and HOW BIG, plus the camera's angle to it;
  // the camera is solved from that every frame, so it works in any world and never loses the subject.
  // frame keys: [[t, {on, size, at:[sx,sy], yaw, pitch, fov, roll}], ...]  size = fraction of frame height the subject spans,
  // at = where its centre lands (-1..1), yaw/pitch in degrees around the subject (yaw 0 = in front of it, 180 = behind).
  const RC = new THREE.Raycaster(); const BB = new THREE.Box3(); const C3 = new THREE.Vector3();
  function subjectsOf(cur, on) { const names = Array.isArray(on) ? on : [on]; return cur.actors.filter(x => names.includes(x.a.who)); }
  function frameCam(cur, lt) {
    const sh = cur.sh; const spec = poseAt(sh.frame.map(([k, v]) => [k, { ...v, on: undefined }]), lt, true); const on = sh.frame[0][1].on || sh.subject; const subs = subjectsOf(cur, on);
    if (!subs.length) return null;
    if (!cur.fc) { // measure the subject once, at the shot's first pose: centre offset from the feet and height
      BB.makeEmpty(); for (const x of subs) BB.expandByObject(x.obj); const c = BB.getCenter(new THREE.Vector3()); const H = BB.max.y - BB.min.y;
      const root = new THREE.Vector3(); for (const x of subs) root.add(x.obj.position); root.multiplyScalar(1 / subs.length);
      cur.fc = { off: c.sub(root), H: Math.max(H, 1), ry: subs[0].obj.rotation.y };
    }
    const root = new THREE.Vector3(); for (const x of subs) root.add(x.obj.position); root.multiplyScalar(1 / subs.length);
    const ctr = root.add(cur.fc.off); const fov = spec.fov ?? 50; const vh = Math.tan(fov * Math.PI / 360);
    const d = spec.dist ?? cur.fc.H / (2 * vh * (spec.size ?? 0.6));
    const yaw = cur.fc.ry + (spec.yaw ?? 0) * Math.PI / 180, pit = (spec.pitch ?? 5) * Math.PI / 180;
    const dir = new THREE.Vector3(Math.sin(yaw) * Math.cos(pit), Math.sin(pit), Math.cos(yaw) * Math.cos(pit));
    const pos = ctr.clone().addScaledVector(dir, d); const fwd = dir.clone().negate(); const right = new THREE.Vector3().crossVectors(fwd, new THREE.Vector3(0, 1, 0)).normalize(); const upv = new THREE.Vector3().crossVectors(right, fwd);
    const at = spec.at || [0, 0]; const look = ctr.clone().addScaledVector(right, -at[0] * d * vh * (W / H)).addScaledVector(upv, -at[1] * d * vh);
    const s0 = subs[0]; const hd = (s0.isM ? s0.obj.userData.head : s0.obj.userData.headG).getWorldPosition(new THREE.Vector3());
    return { p: pos, l: look, fov, roll: spec.roll || 0, target: hd };
  }
  // sight lines: anything of the set between the lens and the subject is hidden for that frame (a cutaway, like a set wall pulled out)
  let culled = [];
  function cullSightline(cur, from, to) {
    for (const o of culled) o.visible = true; culled = []; if (cur.sh.cull === false || !to) return;
    const dirv = to.clone().sub(from); const dist = dirv.length(); RC.set(from, dirv.normalize()); RC.far = dist - 0.8;
    const hits = RC.intersectObjects(cur.set.scene.children, true);
    for (const h of hits) { let o = h.object; let inActor = false; for (let q = o; q; q = q.parent) if (q === cur.group) { inActor = true; break; } if (inActor || !o.visible || o.isSprite) continue; if (o.geometry && o.geometry.type === "SphereGeometry" && o.geometry.parameters.radius > 100) continue; o.visible = false; culled.push(o); }
  }
  // measured craft (library/craft_measured.json via film.craft or window.__CRAFT): ~1 shot in 3 carries a slow dutch roll
  const CRAFT = window.__CRAFT || {}; const RS = CRAFT.camera?.roll || { share_ge2deg: 0.37, rate_deg_per_s: { median: 3.3 } };
  const hash = (str) => { let h = 2166136261; for (const c of String(str)) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return (h >>> 0) / 4294967296; };
  function dutch(sh) { if (sh.dutch === false || sh.shake) return 0; if (typeof sh.dutch === "number") return sh.dutch; const r = hash(sh.id + (film.seed || "")); if (r > RS.share_ge2deg) return 0; return (r < RS.share_ge2deg / 2 ? -1 : 1) * RS.rate_deg_per_s.median; }
  function camQA(cur, target) { // ray from the lens to the subject's head must reach it; nothing within 0.3 m of the lens
    const res = { shot: cur.sh.id, culled: culled.map(o => o.name || o.geometry?.type || "mesh").slice(0, 6), blocked: false, near: false };
    if (target) { const dv = target.clone().sub(cur.cam.position); const dist = dv.length(); RC.set(cur.cam.position, dv.normalize()); RC.far = dist - 0.3;
      const hit = RC.intersectObjects(cur.set.scene.children, true).find(h => h.object.visible && !h.object.isSprite && !(h.object.geometry?.type === "SphereGeometry" && h.object.geometry.parameters.radius > 100));
      if (hit) { let inA = false; for (let q = hit.object; q; q = q.parent) if (q === cur.group) inA = true; if (!inA) { res.blocked = true; res.by = hit.object.name || hit.object.geometry?.type; } } }
    const fwd = new THREE.Vector3(); cur.cam.getWorldDirection(fwd); RC.set(cur.cam.position, fwd); RC.far = 0.3 * 4;
    if (RC.intersectObjects(cur.set.scene.children, true).some(h => h.object.visible)) res.near = true;
    return res; }
  const PREVIEW = window.__PREVIEW_TIMES || null;
  function renderAt(tIn) {
    const t = PREVIEW ? PREVIEW[Math.min(PREVIEW.length - 1, Math.floor(tIn * (window.__PREVIEW_FPS || 1) + 1e-6))] : tIn;
    let cur = shots[shots.length - 1]; for (const s of shots) if (t >= s.sh.t0 && t < s.sh.t1) { cur = s; break; }
    if (active && active !== cur) active.group.visible = false; cur.group.visible = true; active = cur;
    const lt = t - cur.sh.t0;
    const target = poseShot(cur, lt, t);
    cur.set.scene.updateMatrixWorld(); cullSightline(cur, cur.cam.position.clone(), target);
    const lk = { ...cur.set.look, ...(cur.sh.look || {}) }; const g = (window.__GRADE || {})[String(shots.indexOf(cur) + 1)] || (window.__LOOKS || {})[cur.set.key];
    if (g) { lk.exposure = (lk.exposure ?? 1) * g.exposure; const tn = lk.tint || [1, 1, 1]; lk.tint = tn.map((x, i) => x * g.tint[i]); lk.sat = (lk.sat ?? 1.15) * g.sat; }
    lk.sub = cur.sh.sub ?? Q.sub; lk.ao = lk.ao ?? Q.ao;
    post.accum.onSub = lk.sub > 1 ? (i, n) => {
      const dt = (i / n - 0.5) * Q.shutter; if (dt) { poseShot(cur, lt + dt, t + dt); cur.set.scene.updateMatrixWorld(); }
      const r = Math.sqrt((i + 0.5) / n), th = i * 2.39996; // Vogel spiral over the sun disc
      for (const s of cur.set.suns) { const b = s.userData.base, tg = s.target.position; const d = b.clone().sub(tg); const L = d.length(); const rad = L * Math.tan(Q.sunAngle * Math.PI / 180);
        const u = new THREE.Vector3(0, 1, 0).cross(d).normalize(); if (u.lengthSq() < 1e-6) u.set(1, 0, 0); const v = d.clone().cross(u).normalize();
        s.position.copy(b).addScaledVector(u, Math.cos(th) * r * rad).addScaledVector(v, Math.sin(th) * r * rad); }
    } : null;
    post.set(cur.set.scene, cur.cam, lk, Math.round(t * fps));
    const tq = performance.now(); post.composer.render(); renderer.getContext().finish(); console.warn("HF_TIME " + JSON.stringify({ shot: cur.sh.id, sub: lk.sub, ms: Math.round(performance.now() - tq) }));
    for (const s of cur.set.suns) s.position.copy(s.userData.base);
    if (!logged.has(cur.sh.id)) { logged.add(cur.sh.id); console.warn("HF_FRAMING " + JSON.stringify({ shot: cur.sh.id, t: +t.toFixed(2), actors: framing(cur) })); console.warn("HF_CAMSTAT " + JSON.stringify(camstat(cur))); console.warn("HF_CAMQA " + JSON.stringify(camQA(cur, target))); }
  }
  function poseShot(cur, lt, t) {
    for (const { obj, a, isM } of cur.actors) { const p = poseAt(a.keys, lt); if (isM) poseMonster(obj, p, lt); else applyPose(obj, p, lt); }
    let P, L, F, target = null, roll = 0;
    const fcm = cur.sh.frame ? frameCam(cur, lt) : null;
    if (fcm) { P = fcm.p.toArray(); L = fcm.l.toArray(); F = fcm.fov; target = fcm.target; roll = fcm.roll; }
    else { P = track(cur.sh.cam.map(([k, v, e]) => [k, v.p, e || "linear"]), lt); L = track(cur.sh.cam.map(([k, v, e]) => [k, v.l, e || "linear"]), lt); F = track(cur.sh.cam.map(([k, v, e]) => [k, v.fov ?? 50, e || "linear"]), lt);
      const main = cur.actors.find(x => x.a.who === cur.sh.subject); if (main) { const hd = main.isM ? main.obj.userData.head : main.obj.userData.headG; target = hd.getWorldPosition(new THREE.Vector3()); } }
    const shake = cur.sh.shake || 0; const sx = shake * Math.sin(t * 37.1) * 0.05, sy = shake * Math.sin(t * 29.7 + 1) * 0.05;
    cur.cam.position.set(P[0] + sx, P[1] + sy, P[2]); cur.cam.fov = F; cur.cam.up.set(...(cur.sh.up || [0, 1, 0])); cur.cam.lookAt(L[0], L[1], L[2]); roll += dutch(cur.sh) * lt; if (roll) cur.cam.rotateZ(roll * Math.PI / 180); cur.cam.updateProjectionMatrix();
    return target;
  }
  return { renderAt };
}
