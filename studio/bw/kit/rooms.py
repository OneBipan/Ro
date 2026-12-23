"""Interior rooms from a spec. Room spans x in [-w/2, w/2], z in [-d/2, d/2]; the open side is +Z (camera side).
spec: kind bedroom|kitchen|living|classroom|hall|attic, w, d, h, wall, floor, trim, window ('back'|'left'|'right'|None), night, seed,
      floor_reflect (0..1, planar floor reflection strength when the style's look.reflect is on)
Returns anchors: center, door, window, bed, table, sofa..."""
import random
from math import pi, sin
INK = '141725'; WHITE = 'ffefd9'


def _planks(d, w, dep, col, R):
    for i in range(int(dep / .5) + 1):
        z = -dep / 2 + i * .5
        d.q(0, -.05, z + .25, w, .1, .48, col, -1)
        d.q(0, .002, z + .5, w, .01, .02, '3a2414')


def room(d, spec):
    R = random.Random(spec.get('seed', 1))
    w = spec.get('w', 9.0); dep = spec.get('d', 8.0); h = spec.get('h', 3.6)
    wall = spec.get('wall', 'c9d6e8'); trim = spec.get('trim', 'f2ede4'); floor = spec.get('floor', '9a6a43')
    night = spec.get('night', True); kind = spec.get('kind', 'bedroom')
    q = d.q; b = d.b; ba = d.ball; cy = d.cyl
    with d.flag(2 + min(1., max(0., spec.get('floor_reflect', .35)))):   # floor plane y=0, reflectivity from theme/world data (look.reflect)
        if spec.get('floor_tex'):
            q(0, -.05, 0, w, .1, dep, floor, tex=spec['floor_tex'])
        else:
            _planks(d, w, dep, floor, R)
    with d.mat(spec.get('wall_tex', 'plaster')):
        q(0, h / 2, -dep / 2, w, h, .2, wall)                      # back wall
        for sg in (-1, 1): q(sg * w / 2, h / 2, 0, .2, h, dep, wall)  # side walls
    q(0, h + .1, 0, w + .4, .2, dep, trim)                     # ceiling
    q(0, .12, -dep / 2 + .12, w, .24, .06, trim)
    for sg in (-1, 1): q(sg * (w / 2 - .12), .12, 0, .06, .24, dep, trim)
    if spec.get('wallpaper', R.random() < .5 and not spec.get('wall_tex')):
        for i in range(int(w / .6)):
            q(-w / 2 + .3 + i * .6, h / 2, -dep / 2 + .11, .05, h - .4, .01, spec.get('stripe', 'b8c6db'))
    an = {'center': (0, 0, 0)}
    win = spec.get('window', 'back')
    if win:
        wx, wz, yaw = {'back': (w * .2, -dep / 2 + .11, 0), 'left': (-w / 2 + .11, -dep * .1, pi / 2), 'right': (w / 2 - .11, -dep * .1, -pi / 2)}[win]
        with d.pose(wx, 1.9, wz, yaw):
            sky = '0e1a3a' if night else '9fd3ff'
            q(0, 0, 0, 1.9, 1.7, .05, sky, .4 if night else .8)
            q(0, 0, .03, 2.1, .1, .08, trim); q(0, .85, .03, 2.1, .1, .08, trim); q(0, -.85, .03, 2.1, .1, .08, trim)
            for sg in (-1, 0, 1): q(sg * 1.0, 0, .03, .1, 1.8, .08, trim)
            if night:
                ba(.45, .45, .01, .22, .22, .02, 'f4f8ff', 2.0)
            for sg in (-1, 1): q(sg * 1.25, -.05, .12, .45, 2.2, .06, spec.get('curtain', 'b03a48'))
        an['window'] = (wx + (0 if win == 'back' else (1.2 if win == 'left' else -1.2)), 0, wz + (1.2 if win == 'back' else 0))
    an['door'] = (-w / 2 + 1.4, 0, -dep / 2 + .6)
    q(-w / 2 + 1.4, 1.05, -dep / 2 + .12, 1.0, 2.1, .08, '7a4025', -1); ba(-w / 2 + 1.75, 1.0, -dep / 2 + .2, .09, .09, .09, 'e9c24a', .3)
    for item in spec.get('furniture', []):   # [part or 'm:pack/model', fx, fz, yaw_deg, scale, y]: fx/fz are fractions of w/d
        from kit import decor
        nm, fx, fz = item[0], item[1], item[2]
        yaw = (item[3] if len(item) > 3 else 0) * pi / 180; sc = item[4] if len(item) > 4 else 1.0; yy = item[5] if len(item) > 5 else 0
        decor.place(d, nm, fx * w / 2, fz * dep / 2, R, night, yaw=yaw, s=sc, y=yy)
    for k_, v_ in spec.get('anchors', {}).items(): an[k_] = (v_[0] * w / 2, v_[1] if len(v_) > 2 else 0, v_[-1] * dep / 2)
    if spec.get('bare'): return an
    if kind == 'bedroom':
        bx = spec.get('bed_x', w * .22)
        q(bx, .35, -dep / 2 + 1.3, 1.6, .5, 2.4, '6b4226', -1)
        q(bx, .66, -dep / 2 + 1.35, 1.5, .18, 2.3, WHITE)
        q(bx, .72, -dep / 2 + 1.75, 1.52, .16, 1.5, spec.get('blanket', '3a6fd0'))
        q(bx, .82, -dep / 2 + .5, 1.0, .2, .45, 'fbf7ee')
        q(bx, .9, -dep / 2 + .23, 1.65, 1.2, .14, '6b4226', -1)
        q(bx + 1.25, .4, -dep / 2 + .5, .6, .8, .6, '8a5a35', -1)
        cy(bx + 1.25, 1.0, -dep / 2 + .5, .2, .4, .2, INK); cy(bx + 1.25, 1.3, -dep / 2 + .5, .4, .3, .4, 'ffd27a', 1.6 if night else .2)
        q(-w / 2 + .7, 1.1, -dep * .05, .9, 2.2, 1.6, '7b5233', -1)
        q(-w * .05, 2.2, -dep / 2 + .12, .8, 1.0, .02, R.choice(['e04b4b', '3fa34d', 'f0b429']))
        q(bx, .01, -dep / 2 + 3.2, 2.2, .02, 1.5, spec.get('rug', 'd9a441'))
        an['bed'] = (bx, .33, -dep / 2 + 1.6)
    elif kind == 'kitchen':
        for i in range(int(w / .9) - 1):
            x = -w / 2 + .6 + i * .9
            if x > w / 2 - 1.6: break
            q(x, .5, -dep / 2 + .5, .86, 1.0, .8, spec.get('cabinet', 'e8e2d0'))
            q(x, 1.02, -dep / 2 + .5, .9, .06, .84, '6d6d74')
            q(x, 2.4, -dep / 2 + .3, .86, .8, .45, spec.get('cabinet', 'e8e2d0'))
        q(w / 2 - .8, 1.1, -dep / 2 + .55, 1.0, 2.2, .9, 'dfe3ea'); q(w / 2 - .8, 1.6, -dep / 2 + 1.02, .04, .5, .03, '888888')
        q(0, .9, 0, 2.2, .1, 1.3, '8a5a35', -1)
        for sx in (-1, 1):
            for sz in (-1, 1): q(sx * 1.0, .45, sz * .55, .08, .9, .08, '6b4226', -1)
        for sx in (-1, 1): q(sx * 1.5, .5, 0, .6, .08, .6, '6b4226', -1); q(sx * 1.75, .9, 0, .08, .8, .6, '6b4226', -1)
        cy(0, 1.0, 0, .5, .08, .5, WHITE)
        an['table'] = (0, .95, 0)
    elif kind == 'living':
        q(0, .4, -dep / 2 + 1.0, 3.0, .6, 1.0, spec.get('sofa', '3c7a6b'))
        q(0, .9, -dep / 2 + .6, 3.0, .7, .25, spec.get('sofa', '3c7a6b'))
        for sg in (-1, 1): q(sg * 1.45, .65, -dep / 2 + 1.0, .25, .5, 1.0, spec.get('sofa', '3c7a6b'))
        q(0, .35, -dep / 2 + 2.4, 1.6, .1, .8, '8a5a35', -1)
        q(w / 2 - .5, 1.2, 0, .3, .9, 1.6, INK); q(w / 2 - .66, 1.2, 0, .02, .8, 1.5, '7fb8ff', 1.1 if night else .3)
        for i in range(4):
            q(-w / 2 + .5, .5 + .55 * i, -dep * .2, .5, .05, 1.4, '6b4226', -1)
            for k in range(5): q(-w / 2 + .5, .66 + .55 * i, -dep * .2 - .5 + .22 * k, .3, .28, .16, R.choice(['b03a48', '3a6fd0', 'f0b429', '3fa34d']))
        an['sofa'] = (0, .55, -dep / 2 + 1.0)
    elif kind == 'classroom':
        q(0, 2.0, -dep / 2 + .13, 4.0, 1.6, .05, '25443a'); q(0, 1.2, -dep / 2 + .2, 4.0, .08, .2, '8a5a35')
        for r in range(3):
            for c in range(3):
                x = -2.4 + c * 2.4; z = -dep / 2 + 2.6 + r * 1.6
                q(x, .75, z, 1.2, .08, .7, 'c79a62', -1); q(x, .37, z, .08, .75, .5, '777777')
                q(x, .45, z + .55, .5, .06, .5, '3a6fd0'); q(x, .75, z + .8, .5, .6, .06, '3a6fd0')
        an['board'] = (0, 1.6, -dep / 2 + .8)
    elif kind == 'attic':
        for i in range(int(dep / 1.2)):
            q(0, h - .2, -dep / 2 + .6 + i * 1.2, w, .2, .2, '5b3a22', -1)
        for k in range(6):
            q(-w / 2 + 1 + R.random() * (w - 2), .4, -dep / 2 + .8 + R.random() * 2, .8, .8, .8, R.choice(['a77b4c', '8f6a40']), -1, yaw=R.random())
        cy(0, h - .6, 0, .3, .3, .3, 'ffd27a', 2.0)
    elif kind == 'shop':   # costume shop: counter, racks of costumes, masks wall, price board
        q(0, .55, -dep / 2 + 2.2, w * .45, 1.1, .9, spec.get('counter', '5a2e1a'), -1)
        q(0, 1.12, -dep / 2 + 2.2, w * .45 + .1, .06, 1.0, '2a1a10')
        q(w * .12, 1.35, -dep / 2 + 2.1, .6, .4, .5, '333340'); q(w * .12, 1.45, -dep / 2 + 2.36, .45, .2, .02, '7fffa0', .9)
        cols = ['e2621b', '6a2c91', '1f7a3a', 'c0172b', '141414', 'f2efe6', '2a6fdb', 'f0b429']
        for side in (-1, 1):   # side racks with hanging costumes
            x0 = side * (w / 2 - 1.0)
            q(x0, 2.2, 0, .06, .06, dep * .7, '999999')
            for k in range(int(dep * .7 / .35)):
                c = R.choice(cols); zz = -dep * .35 + .2 + k * .35
                q(x0, 1.45, zz, .5, 1.4, .1, c); q(x0, 2.05, zz, .3, .2, .08, c)
        for i in range(7):   # masks on the back wall
            for r in range(2):
                x = -w / 2 + 1.2 + i * (w - 2.4) / 6
                if abs(x) < w * .22: continue
                ba(x, 2.2 + r * .8, -dep / 2 + .2, .5, .5, .1, R.choice(['f07a12', 'f2efe6', '6a2c91', '3fa34d', 'c0172b']))
                ba(x - .1, 2.25 + r * .8, -dep / 2 + .26, .08, .08, .02, '111111'); ba(x + .1, 2.25 + r * .8, -dep / 2 + .26, .08, .08, .02, '111111')
        bx, by = 0, h * .72   # price board above the counter
        q(bx, by, -dep / 2 + .16, w * .34, 1.1, .06, '1a1a22')
        q(bx, by, -dep / 2 + .19, w * .32, .98, .02, '23232e')
        for k in range(3):
            q(bx - w * .06, by + .3 - .3 * k, -dep / 2 + .21, w * .14, .12, .01, 'fff2c4', 1.2)
            q(bx + w * .1, by + .3 - .3 * k, -dep / 2 + .21, w * .07, .14, .01, 'ff3b3b', 1.8)
        for k in range(4):   # pumpkins on the counter and floor
            from kit.arch import pumpkin
            pumpkin(d, -w * .2 + k * w * .13, -dep / 2 + 2.2, .32, y=1.15, lit=1.0 if night else .4)
        for i in range(3): cy(-w / 3 + i * w / 3, h - .3, 0, .4, .2, .4, 'ffb86a', 2.0)
        an['counter'] = (0, 0, -dep / 2 + 1.2); an['front'] = (0, 0, -dep / 2 + 3.4); an['board'] = (bx, by, -dep / 2 + .3)
    elif kind == 'hall':
        for i in range(3):
            q(-w / 2 + 2 + i * 2.5, 1.05, -dep / 2 + .12, 1.0, 2.1, .08, '7a4025', -1)
        for i in range(4):
            q(-w / 2 + 1 + i * 2.4, h - .3, 0, .5, .1, .5, 'ffe6a8', 1.8)
    return an
