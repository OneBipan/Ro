"""Face decals: our own drawn face sets (never Roblox's). One 512x512 RGBA image per expression.
Sets (chosen by the style profile):
  anime  - big white eyes, black outline, pupils + shine, thick brows (In-this-town thriller look)
  simple - round white eyes with black pupils, thin brows, small mouths (family comedy look)
  dot    - classic two-dot eyes and line mouth (minimal noob look)
Expressions: neutral happy grin talk shocked scared sad cry angry smug worried scream sleepy determined
Each character can tint skin separately; the decal is transparent except the features."""
from PIL import Image, ImageDraw
from math import sin, cos, pi

EXPRESSIONS = ['neutral', 'happy', 'grin', 'talk', 'shocked', 'scared', 'sad', 'cry', 'angry', 'smug', 'worried', 'scream', 'sleepy', 'determined']
INK = (20, 16, 22, 255); WHITE = (255, 255, 255, 255); MOUTH = (70, 18, 28, 255); TONGUE = (235, 95, 110, 255); TEAR = (120, 200, 255, 235)

# per expression: eye openness, pupil offset (x,y), brow angle (+ = angry inner-down), brow height, mouth kind
SPEC = {
    'neutral':    dict(open=1.0, pup=(0, 0), brow=0, by=0, mouth='line'),
    'happy':      dict(open=.9, pup=(0, 0), brow=-6, by=4, mouth='smile'),
    'grin':       dict(open=.55, pup=(0, 0), brow=-8, by=6, mouth='grin'),
    'talk':       dict(open=1.0, pup=(0, 0), brow=-2, by=2, mouth='open_s'),
    'shocked':    dict(open=1.35, pup=(0, 0), brow=-14, by=22, mouth='o', small_pup=True),
    'scared':     dict(open=1.25, pup=(0, -6), brow=-18, by=18, mouth='wobble', small_pup=True, sweat=True),
    'sad':        dict(open=.85, pup=(0, 8), brow=-16, by=6, mouth='frown'),
    'cry':        dict(open=.7, pup=(0, 8), brow=-18, by=8, mouth='frown_open', tears=True),
    'angry':      dict(open=.8, pup=(0, 0), brow=22, by=-4, mouth='grit'),
    'smug':       dict(open=.5, pup=(10, 0), brow=10, by=0, mouth='smirk'),
    'worried':    dict(open=1.05, pup=(-8, 0), brow=-14, by=10, mouth='wobble', sweat=True),
    'scream':     dict(open=1.4, pup=(0, 0), brow=-20, by=24, mouth='scream', small_pup=True),
    'sleepy':     dict(open=.25, pup=(0, 6), brow=-4, by=0, mouth='line'),
    'determined': dict(open=.8, pup=(0, 0), brow=14, by=-2, mouth='flat_smile'),
}


def _mouth(d, kind, s, cx=256, cy=360):
    k = s
    if kind == 'line':
        d.rounded_rectangle([cx - 38 * k, cy - 5, cx + 38 * k, cy + 5], 5, fill=INK)
    elif kind == 'smile':
        d.arc([cx - 70 * k, cy - 60 * k, cx + 70 * k, cy + 30 * k], 25, 155, fill=INK, width=int(11 * k))
    elif kind == 'flat_smile':
        d.arc([cx - 55 * k, cy - 30 * k, cx + 55 * k, cy + 20 * k], 30, 150, fill=INK, width=int(10 * k))
    elif kind == 'grin':
        d.chord([cx - 80 * k, cy - 50 * k, cx + 80 * k, cy + 60 * k], 0, 180, fill=INK)
        d.chord([cx - 66 * k, cy - 40 * k, cx + 66 * k, cy + 30 * k], 0, 180, fill=WHITE)
    elif kind == 'open_s':
        d.ellipse([cx - 34 * k, cy - 22 * k, cx + 34 * k, cy + 30 * k], fill=MOUTH, outline=INK, width=6)
        d.ellipse([cx - 20 * k, cy + 6 * k, cx + 20 * k, cy + 26 * k], fill=TONGUE)
    elif kind == 'o':
        d.ellipse([cx - 30 * k, cy - 30 * k, cx + 30 * k, cy + 44 * k], fill=MOUTH, outline=INK, width=7)
    elif kind == 'scream':
        d.ellipse([cx - 58 * k, cy - 46 * k, cx + 58 * k, cy + 80 * k], fill=MOUTH, outline=INK, width=8)
        d.ellipse([cx - 32 * k, cy + 30 * k, cx + 32 * k, cy + 70 * k], fill=TONGUE)
        d.rectangle([cx - 40 * k, cy - 40 * k, cx + 40 * k, cy - 22 * k], fill=WHITE)
    elif kind == 'frown':
        d.arc([cx - 55 * k, cy - 5 * k, cx + 55 * k, cy + 70 * k], 200, 340, fill=INK, width=int(10 * k))
    elif kind == 'frown_open':
        d.chord([cx - 55 * k, cy - 10 * k, cx + 55 * k, cy + 70 * k], 180, 360, fill=MOUTH, outline=INK, width=6)
    elif kind == 'wobble':
        pts = [(cx - 50 * k + i * 10 * k, cy + 8 * sin(i * 1.6)) for i in range(11)]
        d.line(pts, fill=INK, width=int(9 * k), joint='curve')
    elif kind == 'grit':
        d.rounded_rectangle([cx - 56 * k, cy - 18 * k, cx + 56 * k, cy + 22 * k], 10, fill=WHITE, outline=INK, width=7)
        for i in range(1, 4):
            x = cx - 56 * k + i * 28 * k; d.line([(x, cy - 18 * k), (x, cy + 22 * k)], fill=INK, width=4)
        d.line([(cx - 56 * k, cy + 2), (cx + 56 * k, cy + 2)], fill=INK, width=4)
    elif kind == 'smirk':
        d.arc([cx - 30 * k, cy - 40 * k, cx + 70 * k, cy + 20 * k], 20, 120, fill=INK, width=int(10 * k))


def _eye(d, cx, cy, sp, face_set, side):
    o = sp['open']; px, py = sp['pup']
    if face_set == 'dot':
        h = max(8, 34 * o)
        d.ellipse([cx - 16, cy - h / 2, cx + 16, cy + h / 2], fill=INK)
        return
    if face_set == 'anime':
        w, h = 74, 92 * o
        d.ellipse([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=WHITE, outline=INK, width=9)
        pr = 15 if sp.get('small_pup') else 26
        if o > .35:
            d.ellipse([cx + px - pr, cy + py - pr * 1.15, cx + px + pr, cy + py + pr * 1.15], fill=INK)
            d.ellipse([cx + px - pr * .1 - 9, cy + py - pr * .7 - 9, cx + px - pr * .1 + 7, cy + py - pr * .7 + 7], fill=WHITE)
        else:
            d.line([(cx - w / 2, cy), (cx + w / 2, cy)], fill=INK, width=9)
        return
    # simple
    r = 38 * min(1.2, max(.3, o))
    d.ellipse([cx - 38, cy - r, cx + 38, cy + r], fill=WHITE, outline=INK, width=6)
    pr = 11 if sp.get('small_pup') else 17
    if o > .35:
        d.ellipse([cx + px * .7 - pr, cy + py * .7 - pr, cx + px * .7 + pr, cy + py * .7 + pr], fill=INK)
    else:
        d.line([(cx - 38, cy), (cx + 38, cy)], fill=INK, width=8)


def face(name, face_set='anime'):
    sp = SPEC.get(name, SPEC['neutral'])
    im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ey = 215 if face_set != 'dot' else 225
    gap = 92 if face_set == 'anime' else 86
    for side in (-1, 1):
        cx = 256 + side * gap
        _eye(d, cx, ey, sp, face_set, side)
        if face_set != 'dot':   # brow
            ang = sp['brow'] * side * pi / 180; L = 46; by = ey - (88 if face_set == 'anime' else 66) * max(.8, sp['open']) - sp['by']
            x0, y0 = cx - L * cos(ang), by - L * sin(ang) * -1
            x1, y1 = cx + L * cos(ang), by + L * sin(ang) * -1
            d.line([(x0, y0 if side < 0 else y1), (x1, y1 if side < 0 else y0)], fill=INK, width=14 if face_set == 'anime' else 10)
        if sp.get('tears'):
            d.rounded_rectangle([cx - 12, ey + 40, cx + 12, ey + 170], 10, fill=TEAR)
    if sp.get('sweat'):
        d.ellipse([400, 120, 430, 170], fill=TEAR); d.polygon([(400, 140), (415, 100), (430, 140)], fill=TEAR)
    _mouth(d, sp['mouth'], 1.45 if face_set != 'dot' else 1.1)
    return im


if __name__ == '__main__':   # contact sheet for review
    import sys
    sheet = Image.new('RGBA', (len(EXPRESSIONS) * 128, 3 * 128), (255, 201, 160, 255))
    for r, fs in enumerate(['anime', 'simple', 'dot']):
        for i, e in enumerate(EXPRESSIONS):
            sheet.alpha_composite(face(e, fs).resize((128, 128)), (i * 128, r * 128))
    sheet.save(sys.argv[1] if len(sys.argv) > 1 else 'faces.png')
