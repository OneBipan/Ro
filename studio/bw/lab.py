"""Look lab: the same shots rendered under several look variants, as one grid (rows = variants, columns = shots).
  python lab.py JOB.json --shots 1,5,10,15 --variants lab/variants.json --out lab/
variants.json: [{"name": "A baseline", "look": {...engine look keys...}, "cast": {name: {spec patch}}}, ...]
Engine look keys: hdr (0/1), round (corner radius of soft parts, share of the smallest side), gloss (0..1 plastic highlight),
emit (glowing parts become point lights), emit_k, exposure, bloom, dof (aperture; 0 = off), plus the grade keys.
Purpose: test one change at a time against the reference before it goes into a style profile."""
import argparse, json, os, sys, copy
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('job'); ap.add_argument('--shots', default='0'); ap.add_argument('--variants')
    ap.add_argument('--out', default='lab'); ap.add_argument('--width', type=int, default=540); ap.add_argument('--at', type=float, default=.5)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    from film import Film
    from engine import Engine
    V = json.load(open(a.variants)); shots = [int(x) for x in a.shots.split(',')]
    rows = []
    for v in V:
        f = Film(a.job)
        f.look.update(v.get('look', {}))
        for name, patch in v.get('cast', {}).items():
            f.cast.setdefault(name, {}).update(patch)
        eng = Engine(a.width, f.layers, f.look)
        tiles = []
        for i in shots:
            t0, t1 = f.shots[i]['t']; sc = f.scene(t0 + (t1 - t0) * a.at)
            im = Image.frombytes('RGBA', (eng.W, eng.H), eng.render(*sc)).convert('RGB')
            im.save(os.path.join(a.out, f"{v['name'].split()[0]}_{i:02d}.png")); tiles.append(im)
        rows.append((v['name'], tiles)); eng.ctx.release()
        print('variant', v['name'], 'done', flush=True)
    W, H = 270, 480
    g = Image.new('RGB', (W * len(shots) + 40, (H + 30) * len(rows)), 'black'); d = ImageDraw.Draw(g)
    try: fnt = ImageFont.truetype(os.path.join(HERE, 'fonts', 'Poppins-ExtraBold.ttf'), 18)
    except OSError: fnt = ImageFont.load_default()
    for r, (name, tiles) in enumerate(rows):
        d.text((6, r * (H + 30) + 4), name, fill='white', font=fnt)
        for c, im in enumerate(tiles): g.paste(im.resize((W, H)), (40 + c * W, r * (H + 30) + 28))
    g.save(os.path.join(a.out, 'grid.jpg'), quality=88)


if __name__ == '__main__':
    main()
