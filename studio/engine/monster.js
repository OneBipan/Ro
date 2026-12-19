// The pumpkin monster: organic, emaciated, very tall. Tubes + capsules + ribbed pumpkin head with carved glowing face.
import * as THREE from "three";
import { plastic } from "./core.js";
import { jackOLantern, mesh } from "./props.js";

const SKIN = () => plastic("#b08a2a", { rough: 0.7, env: 0.3 });
function bone(len, r0, r1, mat) { const g = new THREE.Group(); const m = mesh(new THREE.CylinderGeometry(r1, r0, len, 14, 4), mat, 0, -len / 2, 0); g.add(m); const j = mesh(new THREE.SphereGeometry(r1 * 1.15, 14, 10), mat, 0, -len, 0); g.add(j); g.userData.end = -len; return g; }
function outline(root, color = 0xfff6dc, w = 1.045) { // inverted hull rim like the reference's white edge
  const mat = new THREE.MeshBasicMaterial({ color, side: THREE.BackSide });
  const list = []; root.traverse(o => { if (o.isMesh && !o.userData.noOutline) list.push(o); });
  for (const o of list) { const h = new THREE.Mesh(o.geometry, mat); h.scale.setScalar(w); h.userData.noOutline = true; h.castShadow = false; o.add(h); }
}
export function monster() {
  const S = SKIN(); const root = new THREE.Group(); root.name = "monster";
  const hips = new THREE.Group(); hips.position.y = 8.2; root.add(hips);
  const pelvis = mesh(new THREE.SphereGeometry(0.75, 20, 14), S); pelvis.scale.set(1.3, 0.8, 0.9); hips.add(pelvis);
  const spine = new THREE.Group(); hips.add(spine);
  // waist + ribcage + chest
  const waist = mesh(new THREE.CylinderGeometry(0.42, 0.55, 1.6, 16), S, 0, 0.9, 0); spine.add(waist);
  const chest = new THREE.Group(); chest.position.y = 1.7; spine.add(chest);
  const cage = mesh(new THREE.SphereGeometry(1.05, 24, 18), S, 0, 0.9, 0); cage.scale.set(1.15, 1.25, 0.8); chest.add(cage);
  for (let i = 0; i < 5; i++) { const rib = mesh(new THREE.TorusGeometry(0.98 - i * 0.04, 0.06, 8, 24, Math.PI * 0.9), S, 0, 0.45 + i * 0.32, 0.1); rib.rotation.set(0, Math.PI / 2 - 0.05, Math.PI / 2 + 0.25); rib.scale.set(1, 1.15, 0.85); rib.rotation.y = 0; rib.rotation.x = Math.PI / 2 + 0.2; chest.add(rib); }
  const shoulders = mesh(new THREE.CapsuleGeometry(0.32, 2.6, 6, 12), S, 0, 2.0, -0.05); shoulders.rotation.z = Math.PI / 2; chest.add(shoulders);
  const neck = new THREE.Group(); neck.position.y = 2.25; chest.add(neck);
  neck.add(mesh(new THREE.CylinderGeometry(0.16, 0.22, 0.9, 10), S, 0, 0.4, 0));
  const head = new THREE.Group(); head.position.y = 1.4; neck.add(head);
  const pk = jackOLantern({ r: 1.5, face: "evil", light: 0, ei: 1.3, color: "#d9661a" }); pk.scale.set(1.12, 0.95, 1.0); head.add(pk);
  const hl = new THREE.PointLight(0xffa23a, 2.5, 6, 2); hl.position.set(0, -0.1, 1.4); head.add(hl);
  // long arms: shoulder -> upper -> fore -> hand with 4 long fingers
  const arm = (side) => {
    const sh = new THREE.Group(); sh.position.set(side * 1.45, 2.0, 0); chest.add(sh);
    const up = bone(3.0, 0.26, 0.17, S); sh.add(up);
    const el = new THREE.Group(); el.position.y = up.userData.end; up.add(el);
    const fo = bone(3.0, 0.17, 0.12, S); el.add(fo);
    const hand = new THREE.Group(); hand.position.y = fo.userData.end; fo.add(hand);
    hand.add(mesh(new THREE.SphereGeometry(0.22, 10, 8), S));
    const fingers = []; for (let i = 0; i < 4; i++) { const f = bone(1.0, 0.06, 0.035, S); f.position.set((i - 1.5) * 0.12, -0.1, 0.05); f.rotation.z = (i - 1.5) * 0.12; hand.add(f); fingers.push(f); }
    return { sh, up, el, fo, hand, fingers };
  };
  const L = arm(-1), R = arm(1);
  // legs: thigh -> shin -> foot, high knees
  const leg = (side) => {
    const hp = new THREE.Group(); hp.position.set(side * 0.55, 0, 0); hips.add(hp);
    const th = bone(4.0, 0.33, 0.2, S); hp.add(th);
    const kn = new THREE.Group(); kn.position.y = th.userData.end; th.add(kn);
    const sn = bone(4.1, 0.2, 0.12, S); kn.add(sn);
    const ft = new THREE.Group(); ft.position.y = sn.userData.end; sn.add(ft);
    ft.add(mesh(new THREE.CapsuleGeometry(0.16, 0.7, 4, 8), S, 0, -0.08, 0.35)).rotation.x = Math.PI / 2;
    return { hp, th, kn, sn, ft };
  };
  const LL = leg(-1), LR = leg(1);
  outline(root);
  root.userData = { hips, spine, chest, neck, head, L, R, LL, LR };
  return root;
}
// pose: {x,z,ry, walk (cycles/s), hunch, reachL, reachR (0..1 forward), armSpread, headTilt, crouch, yUp}
export function poseMonster(m, p, t) {
  const u = m.userData; const w = p.walk || 0; const ph = t * w * Math.PI * 2; const on = w ? 1 : 0;
  m.position.set(p.x || 0, p.y || 0, p.z || 0); m.rotation.set(0, p.ry || 0, 0);
  const crouch = p.crouch || 0;
  u.hips.position.y = 8.2 - crouch * 2.2 + on * Math.abs(Math.sin(ph)) * 0.35;
  u.spine.rotation.x = (p.hunch ?? 0.35) + on * 0.06 * Math.sin(ph * 2); u.chest.rotation.x = (p.hunch ?? 0.35) * 0.6;
  u.neck.rotation.x = (p.headTilt ?? 0.25); u.neck.rotation.y = p.headTurn || 0;
  for (const [legs, s] of [[u.LL, 1], [u.LR, -1]]) {
    const a = Math.sin(ph + (s < 0 ? Math.PI : 0));
    legs.th.rotation.x = -(on * (0.15 + 0.55 * Math.max(0, a)) - on * 0.35 * Math.max(0, -a)) - crouch * 0.9;
    legs.kn.rotation.x = on * (0.25 + 1.1 * Math.max(0, a)) + crouch * 1.8; legs.ft.rotation.x = -legs.kn.rotation.x * 0.3 - legs.th.rotation.x * 0.5;
  }
  for (const [arm, s] of [[u.L, -1], [u.R, 1]]) {
    const reach = s < 0 ? (p.reachL || 0) : (p.reachR || 0);
    const sw = on * 0.35 * Math.sin(ph + (s < 0 ? 0 : Math.PI));
    arm.sh.rotation.x = -reach * 1.4 + sw - (p.hunch ?? 0.35) * 0.4; arm.sh.rotation.z = s * (0.12 + (p.armSpread || 0));
    arm.el.rotation.x = -0.25 - reach * 0.35 + (p.grab || 0) * -0.6;
    arm.fingers.forEach((f, i) => { f.rotation.x = 0.3 + (p.grab || 0) * 1.0; });
  }
}
