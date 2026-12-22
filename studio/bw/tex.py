"""Texture registry: builds the engine's texture array for one job and fills engine.LAYERS (name -> layer).
Layers come from three sources, all free to change without touching the engine:
  faces   face decals for the style's face set (faces.py), named face:<expression>
  signs   text cards from the job/theme ("signs": {name: {text, color, bg, font, lines}}), named sign:<name>
  detail  greyscale tileable textures (assets/tex/<name>.jpg, CC0 Poly Haven / ambientCG, fetched by the workflow);
          a procedural stand-in is generated when a file is missing, so a render never fails for a texture."""
import os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import engine, faces

HERE = os.path.dirname(os.path.abspath(__file__))
DETAIL = ['wood', 'planks', 'brick', 'tiles', 'carpet', 'plaster', 'wallpaper', 'concrete', 'asphalt', 'grass', 'fabric', 'siding', 'shingles']


def _norm(im):
    """Greyscale, mean .5, gentle contrast, tileable enough at 512."""
    a = np.asarray(im.convert('L').resize((512, 512)), 'f') / 255.
    a = (a - a.mean()) / (a.std() + 1e-6) * .16 + .5
    a = np.clip(a, 0, 1)
    g = Image.fromarray((a * 255).astype('uint8'))
    return Image.merge('RGBA', (g, g, g, Image.new('L', g.size, 255)))


def _procedural(name, seed=3):
    R = random.Random(seed + hash(name) % 1000)
    im = Image.new('L', (512, 512), 128); d = ImageDraw.Draw(im)
    if name in ('brick',):
        for r in range(16):
            off = 32 * (r % 2)
            for c in range(-1, 9):
                x = c * 64 + off; y = r * 32
                d.rectangle([x + 3, y + 3, x + 61, y + 29], fill=R.randint(120, 175))
            d.line([(0, r * 32), (512, r * 32)], fill=70, width=4)
    elif name in ('wood', 'planks', 'siding'):
        for r in range(8 if name != 'siding' else 12):
            h = 512 // (8 if name != 'siding' else 12)
            d.rectangle([0, r * h, 512, r * h + h - 3], fill=R.randint(110, 160))
            for k in range(20): d.line([(R.randint(0, 512), r * h + R.randint(4, h - 6)), (R.randint(0, 512), r * h + R.randint(4, h - 6))], fill=R.randint(90, 150), width=2)
            if name != 'siding':
                for k in range(2): x = R.randint(0, 512); d.line([(x, r * h), (x, r * h + h)], fill=70, width=3)
    elif name in ('tiles',):
        for r in range(8):
            for c in range(8):
                d.rectangle([c * 64 + 3, r * 64 + 3, c * 64 + 61, r * 64 + 61], fill=R.randint(150, 185))
    elif name in ('shingles',):
        for r in range(16):
            off = 16 * (r % 2)
            for c in range(-1, 17): d.rectangle([c * 32 + off + 2, r * 32 + 2, c * 32 + off + 30, r * 32 + 30], fill=R.randint(100, 160))
    else:
        a = np.random.default_rng(len(name)).normal(128, 18, (64, 64)).clip(0, 255).astype('uint8')
        im = Image.fromarray(a).resize((512, 512), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2))
    return _norm(im)


def _font(name, px):
    for f in [os.path.join(HERE, 'fonts', name or ''), os.path.join(HERE, 'fonts', 'Poppins-ExtraBold.ttf'), '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
        try: return ImageFont.truetype(f, px)
        except OSError: pass
    return ImageFont.load_default()


def sign(spec):
    """Text card. spec: text ('\\n' for lines), color, bg (hex or none), font, glow outline."""
    im = Image.new('RGBA', (512, 512), (0, 0, 0, 0))
    bg = spec.get('bg')
    d = ImageDraw.Draw(im)
    if bg: d.rounded_rectangle([4, 4, 508, 508], 24, fill='#' + bg, outline='#' + spec.get('border', bg), width=10)
    lines = str(spec['text']).split('\n')
    px = spec.get('px') or int(min(300, 470 / max(len(l) for l in lines) * 1.7, 440 / len(lines)))
    f = _font(spec.get('font'), px)
    tot = len(lines) * px * 1.1; y = 256 - tot / 2
    for l in lines:
        w = f.getlength(l)
        d.text((256 - w / 2, y), l, font=f, fill='#' + spec.get('color', 'ffffff'), stroke_width=spec.get('stroke', 0), stroke_fill='#' + spec.get('stroke_color', '000000'))
        y += px * 1.1
    return im


def build(job, style):
    """Return list of layer images and fill engine.LAYERS."""
    imgs, names = [], []
    def add(n, im): names.append(n); imgs.append(im)
    fs = style.get('faces', {}).get('set', 'anime')
    for e in faces.EXPRESSIONS: add('face:' + e, faces.face(e, fs))
    for e in faces.EXPRESSIONS:   # every set available for per-character override
        for s2 in ('anime', 'simple', 'dot'):
            if s2 != fs: add(f'face_{s2}:' + e, faces.face(e, s2))
    for n in DETAIL:
        p = os.path.join(HERE, 'assets', 'tex', n + '.jpg')
        add(n, _norm(Image.open(p)) if os.path.exists(p) else _procedural(n))
    for n, sp in {**style.get('signs', {}), **job.get('signs', {})}.items():
        add('sign:' + n, sign(sp))
    engine.LAYERS.clear(); engine.LAYERS.update({n: i for i, n in enumerate(names)})
    return imgs
