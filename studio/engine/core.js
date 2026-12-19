// Core: renderer, post chain, deterministic helpers. Every frame is a pure function of time t (seconds).
import * as THREE from "three";
import { EffectComposer } from "three/addons/postprocessing/EffectComposer.js";
import { RenderPass } from "three/addons/postprocessing/RenderPass.js";
import { UnrealBloomPass } from "three/addons/postprocessing/UnrealBloomPass.js";
import { SMAAPass } from "three/addons/postprocessing/SMAAPass.js";
import { OutputPass } from "three/addons/postprocessing/OutputPass.js";
import { ShaderPass } from "three/addons/postprocessing/ShaderPass.js";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { Pass, FullScreenQuad } from "three/addons/postprocessing/Pass.js";
import { GTAOPass } from "three/addons/postprocessing/GTAOPass.js";
import { HDRLoader } from "three/addons/loaders/HDRLoader.js";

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
export const plastic = (color, o = {}) => new (o.sheen ? THREE.MeshPhysicalMaterial : THREE.MeshStandardMaterial)({ ...(o.sheen ? { sheen: o.sheen, sheenRoughness: 0.85, sheenColor: new THREE.Color(o.sheenColor ?? 0x444444) } : {}), ...(o.bumpMap ? { bumpMap: o.bumpMap, bumpScale: o.bumpScale ?? 0.5 } : {}), color, roughness: o.rough ?? 0.45, metalness: o.metal ?? 0, envMapIntensity: o.env ?? 0.6, map: o.map ?? null, transparent: !!o.transparent, opacity: o.opacity ?? 1, side: o.side ?? THREE.FrontSide, emissive: o.emissive ?? 0x000000, emissiveIntensity: o.ei ?? 1, emissiveMap: o.emap ?? null });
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
// ---- sub-frame accumulation: each output frame = average of N renders (sub-pixel jitter, sun-disc soft shadows,
// shutter-spread motion blur), accumulated in linear HDR before bloom/tone mapping. Fixed pattern => no flicker.
const halton = (i, b) => { let f = 1, r = 0; while (i > 0) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };
export const SUB = { halton };
class AccumPass extends Pass {
  constructor(W, H) {
    super(); this.needsSwap = true; this.scene = null; this.camera = null; this.n = 1; this.onSub = null; this.W = W; this.H = H;
    this.rtS = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
    this.rtA = new THREE.WebGLRenderTarget(W, H, { type: THREE.FloatType });
    const vs = "varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.,1.); }";
    this.add = new FullScreenQuad(new THREE.ShaderMaterial({ uniforms: { t: { value: null }, w: { value: 1 } }, vertexShader: vs,
      fragmentShader: "uniform sampler2D t; uniform float w; varying vec2 vUv; void main(){ vec4 c = texture2D(t, vUv); gl_FragColor = vec4(c.rgb * w, w); }",
      blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendEquation: THREE.AddEquation, depthTest: false, depthWrite: false, transparent: true }));
    this.cp = new FullScreenQuad(new THREE.ShaderMaterial({ uniforms: { t: { value: null } }, vertexShader: vs, fragmentShader: "uniform sampler2D t; varying vec2 vUv; void main(){ vec4 c = texture2D(t, vUv); gl_FragColor = vec4(c.rgb / max(c.a, 1e-4), 1.); }", depthTest: false, depthWrite: false }));
  }
  render(renderer, writeBuffer) {
    const n = Math.max(1, this.n | 0); const cc = renderer.getClearColor(new THREE.Color()), ca = renderer.getClearAlpha();
    renderer.setRenderTarget(this.rtA); renderer.setClearColor(0x000000, 0); renderer.clear();
    for (let i = 0; i < n; i++) {
      if (this.onSub) this.onSub(i, n);
      if (n > 1) this.camera.setViewOffset(this.W, this.H, halton(i + 1, 2) - 0.5, halton(i + 1, 3) - 0.5, this.W, this.H);
      renderer.setRenderTarget(this.rtS); renderer.setClearColor(cc, ca); renderer.clear(); renderer.render(this.scene, this.camera);
      this.add.material.uniforms.t.value = this.rtS.texture; this.add.material.uniforms.w.value = 1 / n; renderer.setRenderTarget(this.rtA); renderer.autoClear = false; this.add.render(renderer); renderer.autoClear = true;
    }
    if (n > 1) this.camera.clearViewOffset();
    this.cp.material.uniforms.t.value = this.rtA.texture; renderer.setRenderTarget(this.renderToScreen ? null : writeBuffer); this.cp.render(renderer);
  }
}
export async function loadHDR(name, renderer) { try { const t = await new HDRLoader().loadAsync(`assets/tex/${name}.hdr`); t.mapping = THREE.EquirectangularReflectionMapping; const pm = new THREE.PMREMGenerator(renderer); TEX["env_" + name] = pm.fromEquirectangular(t).texture; TEX["bg_" + name] = t; } catch (e) { console.warn("hdr missing", name); } }
export function makeComposer(renderer, W, H) {
  const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
  const c = new EffectComposer(renderer, rt); c.setPixelRatio(1); c.setSize(W, H);
  const rp = new AccumPass(W, H); c.addPass(rp);
  const ao = new GTAOPass(new THREE.Scene(), new THREE.PerspectiveCamera(), W, H); ao.enabled = false; c.addPass(ao);
  const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), 0.35, 0.55, 0.85); c.addPass(bloom);
  c.addPass(new OutputPass());
  const grade = new ShaderPass(GradeShader); c.addPass(grade);
  c.addPass(new SMAAPass(W, H));
  return {
    composer: c, accum: rp,
    set(scene, cam, look = {}, frame = 0) {
      rp.scene = scene; rp.camera = cam; rp.n = look.sub ?? 1;
      ao.enabled = !!look.ao; if (ao.enabled) { ao.scene = scene; ao.camera = cam; ao.updateGtaoMaterial({ radius: look.aoRadius ?? 1.6, distanceExponent: 1, thickness: 1, scale: 1, samples: 16 }); ao.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 6, rings: 2, samples: 16 }); ao.blendIntensity = look.aoStrength ?? 1; }
      bloom.strength = look.bloom ?? 0.35; bloom.radius = look.bloomRadius ?? 0.55; bloom.threshold = look.bloomThreshold ?? 0.85;
      renderer.toneMappingExposure = look.exposure ?? 1.0;
      const u = grade.uniforms; u.uSat.value = look.sat ?? 1.15; u.uVig.value = look.vignette ?? 0.35; u.uGrain.value = look.grain ?? 0.03; u.uSeed.value = frame * 0.123; u.uContrast.value = look.contrast ?? 1.06;
      const tn = look.tint || [1, 1, 1]; u.uTint.value.set(tn[0], tn[1], tn[2]);
    },
  };
}

// ---- surface detail textures (grey, mean ~0.5) from assets/tex; colour is multiplied on top so one texture serves any world
export const TEX = {};
export async function preloadTex(names) {
  const L = new THREE.TextureLoader();
  await Promise.all(names.map(async (n) => { try { const t = await L.loadAsync(`assets/tex/${n}.jpg`); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; TEX[n] = t; } catch (e) { console.warn("tex missing", n); } }));
}
// surface(name, colour, [repeatX, repeatY], opts) — textured material; falls back to flat colour when the texture is absent
export function surface(name, color, rep = [4, 4], o = {}) {
  const base = TEX[name]; const m = plastic(color, o);
  if (base) { const t = base.clone(); t.needsUpdate = true; t.repeat.set(rep[0], rep[1]); m.map = t; m.color = new THREE.Color(color).multiplyScalar(o.gain ?? 1.85); }
  return m;
}
// procedural sky dome: gradient + fbm clouds + optional sun/moon glow. All deterministic (no time input).
export function skyShader({ top = "#1a0805", horizon = "#8a3a22", bottom = "#2a1208", cloud = "#c06a3a", cover = 0.55, scale = 2.2, sunDir = null, sunColor = "#fff2c0", sunSize = 0.06, sunGlow = 0.6, radius = 900 } = {}) {
  const u = { uTop: { value: new THREE.Color(top) }, uHor: { value: new THREE.Color(horizon) }, uBot: { value: new THREE.Color(bottom) }, uCloud: { value: new THREE.Color(cloud) }, uCover: { value: cover }, uScale: { value: scale },
    uSun: { value: new THREE.Vector3(...(sunDir || [0, -1, 0])).normalize() }, uSunOn: { value: sunDir ? 1 : 0 }, uSunCol: { value: new THREE.Color(sunColor) }, uSunSize: { value: sunSize }, uSunGlow: { value: sunGlow } };
  const mat = new THREE.ShaderMaterial({ uniforms: u, side: THREE.BackSide, depthWrite: false, fog: false,
    vertexShader: "varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }",
    fragmentShader: `uniform vec3 uTop,uHor,uBot,uCloud,uSun,uSunCol; uniform float uCover,uScale,uSunOn,uSunSize,uSunGlow; varying vec3 vD;
    float h(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5453); }
    float n(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
    float fbm(vec2 p){ float v=0., a=.5; for(int i=0;i<6;i++){ v+=a*n(p); p*=2.03; a*=.5; } return v; }
    void main(){ vec3 d=normalize(vD); float y=d.y;
      vec3 col = y>0. ? mix(uHor, uTop, pow(clamp(y,0.,1.),.55)) : mix(uHor, uBot, clamp(-y*4.,0.,1.));
      if (y>-.02) { vec2 p = d.xz/(y+.18)*uScale; float c = smoothstep(1.-uCover, 1.-uCover+.35, fbm(p)); float sh = fbm(p+vec2(.35,.2));
        vec3 cc = uCloud*(.55+.75*sh); col = mix(col, cc, c*smoothstep(-.02,.12,y)); }
      if (uSunOn>.5) { float a = max(dot(d,uSun),0.); col += uSunCol*(smoothstep(1.-uSunSize*.25,1.-uSunSize*.2,a)*6. + pow(a, 18.)*uSunGlow*2. + pow(a,3.)*uSunGlow*.5); }
      gl_FragColor = vec4(col,1.); }` });
  return new THREE.Mesh(new THREE.SphereGeometry(radius, 48, 24), mat);
}
