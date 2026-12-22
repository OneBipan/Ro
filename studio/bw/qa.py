"""Quality gate: one still per shot, measured against the reference, before any full render.
  python qa.py JOB.json --out qa/            (needs the GL engine; runs on GitHub)
Every check is a number with a target (lesson from nocodehack/animation-engine: measure the mistake, then fix it).
Checks per shot:
  look     luma / saturation / warm share of the still vs the reference video's numbers (styles/reference_metrics.json),
           measured exactly like research_look/metrics.py (360x640 frame, HSV, same thresholds)
  detail   strong-edge share (frame fullness) >= 60 % of the reference's
  face     close / insert shots: subject head width as a share of frame width inside the style's band
  onscreen subject's head centre inside the frame and not cut by more than 15 %
  blocked  straight line from the lens to the subject passes no wall (camera.blocked)
  camera   no isolated jerk spike (> 3x its neighbours) in the eye path, sampled at the job fps
Writes qa/report.json, qa/sheet.jpg (labelled stills) and prints a PASS/FAIL table. Exit code 1 when any shot fails."""
import argparse, json, os, sys
import numpy as np
from math import tan, radians
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from film import Film
import camera as C, act as A


def look(img):
    from scipy import ndimage
    im = img.convert('RGB').resize((360, 640)); a = np.asarray(im, float) / 255
    hsv = np.asarray(im.convert('HSV'), float); H = hsv[..., 0] * 360 / 255; S = hsv[..., 1] / 255
    Y = .299 * a[..., 0] + .587 * a[..., 1] + .114 * a[..., 2]; m = S > .25
    warm = ((H < 70) | (H > 320)) & m; cool = ((H > 150) & (H < 280)) & m
    edge = (np.hypot(ndimage.sobel(Y, 0), ndimage.sobel(Y, 1)) > .4).mean()
    return dict(luma=float(Y.mean()), sat=float(S.mean()), warm_share=float(warm.mean() / (warm.mean() + cool.mean() + 1e-6)), edge=float(edge))


def project(cam, p, W, H):
    (eye, at, fov), bank = cam
    eye = np.array(eye, float); at = np.array(at, float)
    z = eye - at; z /= np.linalg.norm(z); x = np.cross([0, 1, 0], z); x /= np.linalg.norm(x); y = np.cross(z, x)
    v = np.array(p, float) - eye; dz = -v @ z
    if dz <= .05: return None
    f = 1 / tan(radians(fov) / 2)
    return (.5 + .5 * f * (v @ x) / dz * H / W) * W, (.5 - .5 * f * (v @ y) / dz) * H, f / dz


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('job'); ap.add_argument('--out', default='qa'); ap.add_argument('--width', type=int, default=540)
    ap.add_argument('--ref', default=None, help='reference id in styles/reference_metrics.json (job.reference_id by default)')
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    f = Film(a.job); j = f.job
    from engine import Engine
    eng = Engine(a.width, f.layers, f.look)
    refs = json.load(open(os.path.join(HERE, 'styles', 'reference_metrics.json')))
    ref = refs.get(a.ref or j.get('reference_id', ''), {})
    tgt = dict(luma=ref.get('luma'), sat=ref.get('sat'), warm_share=ref.get('warm_share'), edge=ref.get('edge'))
    tol = j.get('qa_tolerance', dict(luma=.1, sat=.18, warm_share=.2))
    band = f.style.get('framing', {}).get('face_width_closeup', [.35, .65])
    fps = j.get('fps', 60); rows = []; tiles = []
    for i, sh in enumerate(f.shots):
        t0, t1 = sh['t']; mid = (t0 + t1) / 2
        scene = f.scene(mid); px = eng.render(*scene)
        img = Image.frombytes('RGBA', (eng.W, eng.H), px).convert('RGB')
        m = look(img); fails = []
        for k in ('luma', 'sat', 'warm_share'):
            if tgt.get(k) is not None and abs(m[k] - tgt[k]) > tol[k]: fails.append(f'{k} {m[k]:.2f} vs {tgt[k]:.2f}')
        if tgt.get('edge') and m['edge'] < .6 * tgt['edge']: fails.append(f'detail {m["edge"]:.3f} < 60% of {tgt["edge"]:.3f}')
        cam = scene[2], 0.0
        subj = sh.get('subject'); actors = sh.get('actors', {})
        name = subj[0] if isinstance(subj, list) else subj
        fw = None
        if isinstance(name, str) and name in actors:
            fixed, an = f.world(sh['world'])
            p = A.pose_at(actors[name], mid - t0, an); hgt = 2.5 * f.cast.get(name, {}).get('height', 1.0)
            head = (p['x'], p['y'] + 2.17 * hgt / 2.5, p['z'])
            pr = project(cam, head, eng.W, eng.H)
            if pr is None: fails.append('subject behind camera')
            else:
                sx, sy, k = pr; fw = .8 * hgt / 2.5 * k * .5 * eng.H / eng.W  # head width / frame width
                if not (-.15 * eng.W < sx < 1.15 * eng.W and -.15 * eng.H < sy < 1.15 * eng.H): fails.append('subject head off screen')
                if sh.get('kind') in ('close', 'insert') and not (band[0] <= fw <= band[1]): fails.append(f'face {fw:.2f} of width, want {band[0]}-{band[1]}')
                if C.blocked(np.array(scene[2][0]), np.array(head), f.blockers(sh['world'])): fails.append('subject blocked')
        fn = f._cams.get(i)
        if fn is not None and t1 - t0 > .3:
            ts = np.arange(0, t1 - t0, 1 / fps); E = np.array([fn(t)[0][0] for t in ts])
            if len(E) > 5:
                jerk = np.linalg.norm(np.diff(E, 3, axis=0), axis=1); sp = jerk[1:-1] - np.maximum(jerk[2:], jerk[:-2])
                if jerk.max() > 1e-4 and sp.max() > 2 * max(np.median(jerk), 1e-5) and sp.max() > .5 * jerk.max(): fails.append('camera jerk spike')
        ok = not fails
        rows.append(dict(shot=i, t=[round(t0, 2), round(t1, 2)], kind=sh.get('kind', 'keys'), world=sh['world'], face=None if fw is None else round(fw, 3), **{k: round(v, 3) for k, v in m.items()}, ok=ok, fails=fails))
        tiles.append((img, i, ok, fails))
        print(f"shot {i:2d} {sh.get('kind', 'keys'):9s} {'PASS' if ok else 'FAIL'}  " + '; '.join(fails))
    W, H = 270, 480; cols = 6; rws = -(-len(tiles) // cols)
    sheet = Image.new('RGB', (cols * W, rws * (H + 60)), 'black'); d = ImageDraw.Draw(sheet)
    try: fnt = ImageFont.truetype(os.path.join(HERE, 'fonts', 'Poppins-ExtraBold.ttf'), 15)
    except OSError: fnt = ImageFont.load_default()
    for k, (img, i, ok, fails) in enumerate(tiles):
        x, y = (k % cols) * W, (k // cols) * (H + 60)
        sheet.paste(img.resize((W, H)), (x, y))
        d.text((x + 4, y + H + 2), f"{i} {'PASS' if ok else 'FAIL'}", fill='#5f5' if ok else '#f55', font=fnt)
        d.text((x + 4, y + H + 22), '; '.join(fails)[:44], fill='white', font=fnt)
    sheet.save(os.path.join(a.out, 'sheet.jpg'), quality=85)
    agg = {k: round(float(np.mean([r[k] for r in rows])), 3) for k in ('luma', 'sat', 'warm_share', 'edge')}
    rep = dict(job=j.get('title'), reference=a.ref or j.get('reference_id'), target=tgt, film=agg, passed=sum(r['ok'] for r in rows), shots=len(rows), rows=rows)
    json.dump(rep, open(os.path.join(a.out, 'report.json'), 'w'), indent=1)
    print('FILM', agg, 'target', tgt, f"{rep['passed']}/{rep['shots']} shots pass")
    sys.exit(0 if rep['passed'] == rep['shots'] else 1)


if __name__ == '__main__':
    main()
