// build.mjs JOB_DIR OUT_DIR — turns a job (job.json + film.js + assets) into a HyperFrames project.
import fs from "node:fs"; import path from "node:path";
const [jobDir, out, mode = "full"] = process.argv.slice(2); const PREVIEW = mode === "preview"; const job = JSON.parse(fs.readFileSync(path.join(jobDir, "job.json"), "utf8"));
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const cp = (a, b) => { fs.mkdirSync(path.dirname(b), { recursive: true }); fs.cpSync(a, b, { recursive: true }); };
fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
cp(path.join(root, "engine"), path.join(out, "assets/engine"));
cp(path.join(jobDir, job.film), path.join(out, "assets/film.js"));
if (fs.existsSync(path.join(jobDir, "assets"))) cp(path.join(jobDir, "assets"), path.join(out, "assets"));
const nm = path.join(root, "node_modules");
cp(path.join(nm, "three/build/three.module.js"), path.join(out, "assets/lib/three.module.js"));
cp(path.join(nm, "three/build/three.core.js"), path.join(out, "assets/lib/three.core.js"));
cp(path.join(nm, "three/examples/jsm"), path.join(out, "assets/lib/addons"));
cp(path.join(nm, "gsap/dist/gsap.min.js"), path.join(out, "assets/lib/gsap.min.js"));
if (fs.existsSync(path.join(root, "fonts"))) cp(path.join(root, "fonts"), path.join(out, "assets/fonts"));
if (fs.existsSync(path.join(root, "tex"))) cp(path.join(root, "tex"), path.join(out, "assets/tex"));
// ---- captions: chunk text from the job, times re-derived from word timings (start of first word)
let D = job.duration; let caps = []; let previewTimes = null; const PF = 2;
if (PREVIEW) { // one frame per shot, at the middle of each shot, from the shot table in film.js
  const film = fs.readFileSync(path.join(jobDir, job.film), "utf8"); const t0s = [...film.matchAll(/t0:\s*([0-9.]+),\s*t1:\s*([0-9.]+)/g)].map(m => [+m[1], +m[2]]);
  previewTimes = process.env.TEST_TIMES ? process.env.TEST_TIMES.split(",").map(Number) : t0s.map(([a, b]) => +(((a + b) / 2).toFixed(3))); D = previewTimes.length / PF; }
if (job.captions && !PREVIEW) {
  const chunks = JSON.parse(fs.readFileSync(path.join(jobDir, job.captions.chunks), "utf8")).chunks;
  const words = JSON.parse(fs.readFileSync(path.join(jobDir, job.captions.words), "utf8")).flatMap(s => s.words);
  const norm = (w) => w.toLowerCase().replace(/[^a-z0-9']/g, "");
  let wi = 0;
  for (const c of chunks) {
    const toks = c.vo_words.split(/\s+/).map(norm).filter(Boolean); if (!toks.length) continue;
    let j = wi; while (j < words.length && norm(words[j].w) !== toks[0]) j++;
    if (j >= words.length || j - wi > 6) { caps.push({ ...c, t: c.t0 }); continue; }
    caps.push({ ...c, t: words[j].s }); wi = j + toks.length;
  }
  caps = caps.filter(c => c.t < D).map((c, i, a) => ({ ...c, end: Math.min(D, a[i + 1] ? a[i + 1].t : c.t + 0.6) }));
}
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
const capHtml = caps.map((c, i) => `    <div id="cap${i}" class="clip cap" data-start="${c.t.toFixed(3)}" data-duration="${(c.end - c.t).toFixed(3)}" data-track-index="2"><span class="in">${c.word_colours.map(([w, col]) => `<span style="color:${col}">${esc(w)}</span>`).join(" ")}</span></div>`).join("\n");
const capTl = caps.map((c, i) => `tl.fromTo("#cap${i} .in", {x:-46, filter:"blur(14px)", opacity:0.4}, {x:0, filter:"blur(0px)", opacity:1, duration:0.1, ease:"power2.out"}, ${c.t.toFixed(3)});`).join("\n  ");
const W = job.width, H = job.height, C = job.captions || {};
const html = `<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face { font-family: "Montserrat"; src: url("assets/fonts/Montserrat.ttf"); font-weight: 100 900; }
html,body{margin:0;background:#000}
#root{position:absolute;inset:0;overflow:hidden}
#stage{position:absolute;inset:0;width:100%;height:100%;display:block}
.cap{position:absolute;left:0;right:0;top:${(C.y ?? 0.63) * 100}%;transform:translateY(-50%);text-align:center;z-index:5}
.cap .in{display:inline-block;font-family:"Montserrat";font-weight:900;font-size:${C.size ?? 118}px;letter-spacing:1px;text-transform:uppercase;
 -webkit-text-stroke:7px rgba(10,6,6,.95);paint-order:stroke fill;text-shadow:0 5px 0 rgba(0,0,0,.55),0 0 18px rgba(0,0,0,.35)}
</style>
<script type="importmap">{"imports":{"three":"./assets/lib/three.module.js","three/addons/":"./assets/lib/addons/"}}</script>
<script src="assets/lib/gsap.min.js"></script>
</head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="${D}" data-width="${W}" data-height="${H}" data-fps="${PREVIEW ? PF : job.fps}">
  <canvas id="stage" width="${W}" height="${H}"></canvas>
${capHtml}
</div>
<script>
  window.__CAMS = ${fs.existsSync(path.join(root, "library/cameras.json")) ? fs.readFileSync(path.join(root, "library/cameras.json"), "utf8") : "{}"};
  window.__LOOKS = ${fs.existsSync(path.join(root, "library/looks.json")) ? fs.readFileSync(path.join(root, "library/looks.json"), "utf8") : "{}"};
  window.__GRADE = ${fs.existsSync(path.join(jobDir, "grade.json")) ? fs.readFileSync(path.join(jobDir, "grade.json"), "utf8") : "{}"};
  window.__CRAFT = ${fs.readFileSync(path.join(root, "library/craft_measured.json"), "utf8").replace(/<\//g, "<\\/")};
  window.__timelines = window.__timelines || {};${PREVIEW ? `\n  window.__PREVIEW_TIMES = ${JSON.stringify(previewTimes)}; window.__PREVIEW_FPS = ${PF};` : ""}${process.env.SUB ? `\n  window.__SUB = ${+process.env.SUB}; window.__AO = ${process.env.AO === "1"}; window.__HDR = ${process.env.HDR !== "0"};` : ""}
  const tl = gsap.timeline({ paused: true });
  ${capTl}
  tl.set({}, {}, ${D});
  window.__timelines["main"] = tl;
</script>
<script type="module">
  import { film } from "./assets/film.js";
  import { start } from "./assets/engine/runtime.js";
  const ready = start(film, { W: ${W}, H: ${H}, fps: ${job.fps} });
  window.__hf = window.__hf || {}; window.__hf.buildReady = window.__hf.buildReady || {}; window.__hf.buildReady["scene"] = ready;
  window.addEventListener("hf-seek", (e) => { const p = ready.then(r => r.renderAt(e.detail.time)); if (e.detail.waitUntil) e.detail.waitUntil(p); });
  ready.then(r => r.renderAt(0)).catch(e => { console.error("ENGINE_FAIL", e && e.stack || e); });
</script>
</body></html>`;
fs.writeFileSync(path.join(out, "index.html"), html);
if (PREVIEW) fs.writeFileSync(path.join(out, "preview.json"), JSON.stringify({ fps: PF, times: previewTimes }));
fs.writeFileSync(path.join(out, "captions.resolved.json"), JSON.stringify(caps.map(c => ({ t: c.t, end: c.end, text: c.text })), null, 1));
console.log(`built ${job.name}: ${caps.length} caption chunks, ${D}s ${W}x${H}@${job.fps}`);
