// Core: renderer, post chain, deterministic helpers. Every frame is a pure function of time t (seconds).
import * as THREE from "three";
import { EffectComposer } from "three/addons/postprocessing/EffectComposer.js";
import { RenderPass } from "three/addons/postprocessing/RenderPass.js";
import { UnrealBloomPass } from "three/addons/postprocessing/UnrealBloomPass.js";
import { SMAAPass } from "three/addons/postprocessing/SMAAPass.js";
import { OutputPass } from "three/addons/postprocessing/OutputPass.js";
import { ShaderPass } from "three/addons/postprocessing/ShaderPass.js";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";

export const rng = (seed) => () => { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const EASE = {
  linear: (k) => k, inOut: (k) => k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2,
  out: (k) => 1 - Math.pow(1 - k, 3), in: (k) => k * k * k, snap: (k) => 1 - Math.pow(1 - k, 5),
};
// keys: [[t, value, ease?], ...]; value number or array; holds outside the range.
export function track(keys, t) {
  if (!keys || !keys.length) return undefined;
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [t1, v1, e] = keys[i];
    if (t < t1) { const [t0, v0] = keys[i - 1]; const k = (EASE[e || "inOut"])((t - t0) / (t1 - t0)); return Array.isArray(v0) ? v0.map((x, j) => lerp(x, v1[j], k)) : lerp(v0, v1, k); }
  }
  return keys[keys.length - 1][1];
}
export function canvasTex(w, h, draw, opts = {}) {
  const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h);
  const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8;
  if (opts.repeat) { tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.repeat.set(opts.repeat[0], opts.repeat[1]); }
  return tx;
}
export const plastic = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: o.rough ?? 0.45, metalness: o.metal ?? 0, envMapIntensity: o.env ?? 0.6, map: o.map ?? null, transparent: !!o.transparent, opacity: o.opacity ?? 1, side: o.side ?? THREE.FrontSide, emissive: o.emissive ?? 0x000000, emissiveIntensity: o.ei ?? 1, emissiveMap: o.emap ?? null });
export const glow = (color, ei = 3) => new THREE.MeshStandardMaterial({ color: 0x000000, emissive: color, emissiveIntensity: ei, roughness: 1 });

export function makeRenderer(canvas, W, H) {
  const r = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, powerPreference: "high-performance" });
  r.setPixelRatio(1); r.setSize(W, H, false);
  r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
  r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.0; r.outputColorSpace = THREE.SRGBColorSpace;
  return r;
}
export function envTexture(renderer) { const pm = new THREE.PMREMGenerator(renderer); return pm.fromScene(new RoomEnvironment(), 0.04).texture; }

// grade + vignette + grain (seeded by frame) — the "Roblox Future lighting video" finish
const GradeShader = {
  uniforms: { tDiffuse: { value: null }, uSat: { value: 1.15 }, uVig: { value: 0.35 }, uGrain: { value: 0.035 }, uSeed: { value: 0 }, uTint: { value: new THREE.Vector3(1, 1, 1) }, uContrast: { value: 1.06 } },
  vertexShader: "varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }",
  fragmentShader: `uniform sampler2D tDiffuse; uniform float uSat,uVig,uGrain,uSeed,uContrast; uniform vec3 uTint; varying vec2 vUv;
  float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233)) + uSeed) * 43758.5453); }
  void main(){ vec4 c = texture2D(tDiffuse, vUv); vec3 col = c.rgb * uTint; float l = dot(col, vec3(.2126,.7152,.0722));
    col = mix(vec3(l), col, uSat); col = (col - .5) * uContrast + .5; vec2 d = vUv - .5; d.x *= .75; col *= 1. - uVig * smoothstep(.25, .85, length(d) * 1.4);
    col += (h(vUv * 1000.) - .5) * uGrain; gl_FragColor = vec4(col, c.a); }`,
};
export function makeComposer(renderer, W, H) {
  const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
  const c = new EffectComposer(renderer, rt); c.setPixelRatio(1); c.setSize(W, H);
  const rp = new RenderPass(new THREE.Scene(), new THREE.PerspectiveCamera()); c.addPass(rp);
  const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.35, 0.55, 0.85); c.addPass(bloom);
  c.addPass(new OutputPass());
  const grade = new ShaderPass(GradeShader); c.addPass(grade);
  c.addPass(new SMAAPass(W, H));
  return {
    composer: c,
    set(scene, cam, look = {}, frame = 0) {
      rp.scene = scene; rp.camera = cam;
      bloom.strength = look.bloom ?? 0.35; bloom.radius = look.bloomRadius ?? 0.55; bloom.threshold = look.bloomThreshold ?? 0.85;
      renderer.toneMappingExposure = look.exposure ?? 1.0;
      const u = grade.uniforms; u.uSat.value = look.sat ?? 1.15; u.uVig.value = look.vignette ?? 0.35; u.uGrain.value = look.grain ?? 0.03; u.uSeed.value = frame * 0.123; u.uContrast.value = look.contrast ?? 1.06;
      const tn = look.tint || [1, 1, 1]; u.uTint.value.set(tn[0], tn[1], tn[2]);
    },
  };
}
