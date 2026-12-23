"""Parametric buildings and street furniture. Every function takes a random.Random so a seed gives a new town.
Fronts face +Z before yaw. Ground at y=0.
material code (last tint channel): -1 wood grain, -2 foliage, -3 snow-capped rock, 0 plain, >0.9 glows (and blooms)."""
from math import sin, cos, pi, tan
INK = '141725'; WHITE = 'ffefd9'


def window(d, x, y, z, w, h, frame, lit, night, shutter=None, box=False):
    q = d.q
    glass = ('ffae44' if lit else '1d2a44') if night else '2982c9'
    q(x, y, z, w + .1, h + .11, .089, frame)
    q(x, y, z + .054, w, h, .05, glass, (1.39 if lit else .05) if night else .13)
    q(x, y, z + .094, .046, h + .03, .034, frame); q(x, y, z + .095, w + .01, .042, .036, frame)
    if shutter:
        for k in (-1, 1): q(x + (w / 2 + .1) * k, y, z + .064, .196, h + .1, .079, shutter)
    if box:
        q(x, y - h / 2 - .1, z + .15, w + .2, .17, .3, frame, -1)


def house(d, x, z, R, pal, night=True, yaw=0, scale=1.0, spec=None):
    """Gable house. spec overrides: w, depth, floors, wall, roof, frame, door, shutter, chimney, porch, sign, lit."""
    sp = dict(spec or {})
    w = sp.get('w', R.choice([3.6, 4.0, 4.4, 5.0])); dep = sp.get('depth', R.choice([3.4, 3.8, 4.2]))
    floors = sp.get('floors', R.choice([1, 2, 2, 2, 3]))
    fh = 1.75; H = floors * fh + .08
    wall = sp.get('wall', R.choice(pal['walls'])); roof = sp.get('roof', R.choice(pal['roofs']))
    frame = sp.get('frame', pal.get('frame', '492314')); door = sp.get('door', R.choice(pal.get('doors', ['7a4025'])))
    shutter = sp.get('shutter', R.choice(pal.get('shutters', [None])))
    lit_p = sp.get('lit', .75)
    a = sp.get('pitch', R.choice([.55, .68, .78]))
    with d.pose(x, 0, z, yaw, scale=scale):
        q = d.q
        rise = (w / 2) * tan(a)
        with d.mat(sp.get('wall_tex', pal.get('wall_tex', 'siding'))):
            q(0, H / 2, 0, w, H, dep, wall)
            n = 11
            for k in range(n):  # stepped gable wall
                hk = rise / n
                q(0, H + hk * (k + .5), 0, max(.05, w - 2 * (k + .5) * hk / tan(a)), hk * 1.02, dep - .02, wall)
        L = (w / 2) / cos(a) + .35
        snow = pal.get('snow_roof')
        for sg in (-1, 1):
            cx = sg * (w / 4 + .05); cy = H + rise / 2 + .12
            q(cx, cy, 0, L, .17, dep + .6, roof, az=-sg * a, tex=pal.get('roof_tex', 'shingles'))
            if snow:
                q(cx, cy + .11, 0, L * .96, .08, dep + .55, 'f4f8ff', az=-sg * a)
            q(cx, cy - .02, dep / 2 + .31, L, .14, .06, frame, az=-sg * a)
            for j in range(1, 5):
                u = (w / 2) * j / 5; q(sg * u, H + rise - u * tan(a) + .2, 0, .026, .034, dep + .62, pal.get('tile', '93091e'))
        # corner posts and floor bands
        for sg in (-1, 1):
            q(sg * (w / 2 - .05), H / 2, dep / 2 + .02, .134, H, .124, frame, -1)
            q(sg * (w / 2 + .01), H / 2, -dep / 2 + .1, .095, H, .168, frame, -1)
        for f in range(floors + 1):
            q(0, .125 + f * fh if f < floors else H - .05, dep / 2 + .02, w + .15, .139, .174, frame, -1)
        # door
        dx = sp.get('door_x', 0 if w < 4.2 else R.choice([-.9, .9, 0]))
        q(dx, .824, dep / 2 + .01, .847, 1.619, .129, frame, -1)
        q(dx, .821, dep / 2 + .1, .721, 1.505, .109, door, -1)
        d.ball(dx + .22, .82, dep / 2 + .17, .09, .09, .09, 'e9c24a', .3)
        if sp.get('porch', R.random() < .4):
            q(dx, 1.85, dep / 2 + .55, 1.6, .1, 1.1, frame)
            for k in (-1, 1): q(dx + .7 * k, .92, dep / 2 + .95, .1, 1.85, .1, frame)
            q(dx, .1, dep / 2 + .55, 1.7, .2, 1.2, pal.get('step', 'b7a693'))
            q(dx - .5, 1.5, dep / 2 + .2, .25, .35, .2, 'ffbf4e', 1.9 if night else .1)
        # windows: front and sides
        cols = max(2, int(w // 1.25))
        for f in range(floors):
            y = .956 + f * fh
            for c in range(cols):
                u = -w / 2 + w * (c + .5) / cols
                if f == 0 and abs(u - dx) < .7:
                    continue
                window(d, u, y, dep / 2 + .02, .727, .872, frame, R.random() < lit_p, night, shutter, box=(f == 1 and R.random() < .3))
            for sg in (-1, 1):
                col = ('ffae44' if R.random() < lit_p else '1d2a44') if night else '2982c9'
                q(sg * (w / 2 + .01), y, 0, .061, .843, .817, col, 1.332 if (night and col == 'ffae44') else .174)
                q(sg * (w / 2 + .04), y, 0, .079, .884, .077, frame)
        if sp.get('chimney', R.random() < .6):
            cxx = R.choice([-1, 1]) * w * .28
            q(cxx, H + rise * .7, -dep * .15, .43, rise + .6, .53, pal.get('chimney', 'a03621'))
            q(cxx, H + rise * 1.2 + .3, -dep * .15, .53, .19, .64, frame)
            d.spot('smoke', cxx, H + rise * 1.2 + .45, -dep * .15)   # chimney smoke (particles, look.particles)
        if sp.get('sign'):
            q(0, H + .15, dep / 2 + .25, w * .6, .45, .08, sp['sign'], 1.2 if night else .2)
    return dict(door=(x + dx * cos(yaw) + (dep / 2 + .8) * sin(yaw), z + (dep / 2 + .8) * cos(yaw) - dx * sin(yaw)), H=H + rise, w=w, dep=dep)


def flat(d, x, z, R, pal, night=True, yaw=0, spec=None):
    """Flat-roof building: adobe, shop, apartment. spec: w, depth, floors, wall, awning, sign."""
    sp = dict(spec or {})
    w = sp.get('w', R.choice([4.0, 5.0, 6.0])); dep = sp.get('depth', R.choice([3.6, 4.4]))
    floors = sp.get('floors', R.choice([1, 2, 3])); fh = 1.75; H = floors * fh + .1
    wall = sp.get('wall', R.choice(pal['walls'])); frame = sp.get('frame', pal.get('frame', '492314'))
    with d.pose(x, 0, z, yaw):
        q = d.q
        q(0, H / 2, 0, w, H, dep, wall, tex=sp.get('wall_tex', pal.get('flat_tex', 'brick')))
        q(0, H + .12, 0, w + .2, .25, dep + .2, pal.get('cap', frame))
        if pal.get('beams'):
            for k in range(int(w // .9)):
                d.cyl(-w / 2 + .45 + k * .9, H - .3, dep / 2 + .2, .14, .5, .14, '6b4423', -1, ax=pi / 2)
        cols = max(2, int(w // 1.4))
        for f in range(floors):
            y = .956 + f * fh
            for c in range(cols):
                u = -w / 2 + w * (c + .5) / cols
                if f == 0 and c == cols // 2:
                    q(u, .82, dep / 2 + .02, .85, 1.62, .12, frame, -1)
                    q(u, .82, dep / 2 + .1, .72, 1.5, .1, R.choice(pal.get('doors', ['7a4025'])), -1)
                    continue
                window(d, u, y, dep / 2 + .02, .7, .8, frame, R.random() < .7, night)
        if sp.get('awning'):
            for k in range(8):
                q(-w / 2 + w * (k + .5) / 8, 1.95, dep / 2 + .5, w / 8, .1, 1.0, (sp['awning'], WHITE)[k % 2], ax=-.3)
        if sp.get('sign'):
            q(0, 2.35, dep / 2 + .06, w * .6, .4, .08, sp['sign'], 1.3 if night else .2)
        if sp.get('sign_text'):   # text sign from the texture registry (sign:<name>), neon when night
            d.decal(0, H - .55, dep / 2 + .12, w * .8, w * .8 * .5, 'sign:' + sp['sign_text'], 'ffffff', 1.6 if night else .3)
        if sp.get('window_display'):   # lit shop window
            for sg in (-1, 1): q(sg * w * .3, 1.0, dep / 2 + .03, w * .32, 1.2, .04, 'ffcf7a', 1.2 if night else .25)
    return dict(door=(x + (dep / 2 + .8) * sin(yaw), z + (dep / 2 + .8) * cos(yaw)), H=H, w=w, dep=dep)


def tower(d, x, z, pal, night=True, kind='clock', scale=1.2):
    q = d.q
    with d.pose(x, 0, z, scale=scale):
        if kind == 'lighthouse':
            for i in range(8):
                q(0, .9 + 1.8 * i, 0, 2.6 - .15 * i, 1.8, 2.6 - .15 * i, ('f4f1ea', 'd8262b')[i % 2])
            q(0, 15.2, 0, 1.9, 1.4, 1.9, '2b3440'); q(0, 15.2, 0, 1.6, 1.1, 1.6, 'fff1b0', 2.6 if night else .4)
            q(0, 16.2, 0, 2.2, .35, 2.2, 'd8262b'); d.cone(0, 16.9, 0, 1.6, 1.2, 1.6, 'd8262b')
            return dict(H=17 * scale, light=(x, 15.2 * scale, z))
        q(0, 5, 0, 3.02, 10, 3.02, pal.get('tower', 'fff4cf'))
        for k in [1.2, 6.44, 9.89]: q(0, k, 0, 3.41, .3, 3.433, '4c2214')
        for i in range(14): q(0, 10 + .31 * i, 0, 3.815 - .267 * i, .355, 3.815 - .267 * i, pal.get('tower_roof', 'bd061b'))
        q(0, 14.405, 0, .087, 1.36, .087, 'ffb720')
        for i in range(4):
            with d.pose(yaw=i * pi / 2):
                for sg in (-1, 1): q(1.411 * sg, 4.919, 1.519, .153, 9.867, .137, '481e0d')
                q(0, 4.22, 1.519, .74, 1.575, .11, 'ffb739', 1.26 if night else .1)
                d.cyl(0, 8.195, 1.53, 2.416, .13, 2.413, INK, ax=pi / 2)
                d.cyl(0, 8.195, 1.629, 2.16, .097, 2.16, 'fff0cb', .77 if night else .1, ax=pi / 2)
                q(0, 8.542, 1.712, .079, .772, .04, INK)
                q(-.218, 8.271, 1.727, .494, .098, .053, INK, az=-.373)
    return dict(H=15 * scale)


def lamp(d, x, z, night=True, on=1.0, h=2.36, col='ffc04e'):
    d.q(x, h / 2, z, .106, h, .106, INK)
    d.q(x, h + .03, z, .378, .528, .378, col if on > .05 else '4a4a4a', 1.916 * on if night else .1)


def fence(d, x0, z0, x1, z1, col=WHITE, h=.6):
    import math
    L = math.hypot(x1 - x0, z1 - z0); n = max(2, int(L / .33)); yaw = math.atan2(x1 - x0, z1 - z0)
    for i in range(n + 1):
        u = i / n; d.q(x0 + (x1 - x0) * u, h / 2, z0 + (z1 - z0) * u, .1, h, .08, col)
    for y in (h * .3, h * .75):
        d.q((x0 + x1) / 2, y, (z0 + z1) / 2, .06, .07, L, col, yaw=yaw)


def car(d, x, z, yaw, col, night=True):
    q = d.q
    with d.pose(x, 0, z, yaw):
        q(0, .55, 0, 1.7, .6, 3.6, col); q(0, 1.05, -.2, 1.5, .5, 2.0, col)
        q(0, 1.05, .82, 1.4, .42, .05, '9fc7e8', .2); q(0, 1.05, -1.22, 1.4, .42, .05, '9fc7e8', .2)
        for sx in (-1, 1):
            q(sx * .76, 1.05, -.2, .05, .4, 1.8, '9fc7e8', .2)
            for sz in (-1, 1): d.cyl(sx * .82, .35, sz * 1.15, .66, .25, .66, INK, az=pi / 2)
            q(sx * .55, .62, 1.8, .3, .16, .04, 'fff6cf', 2.0 if night else .3)
            q(sx * .6, .62, -1.8, .25, .12, .04, 'ff2a2a', 1.5 if night else .2)


def road(d, x0, z0, x1, z1, w, col):
    import math
    L = math.hypot(x1 - x0, z1 - z0); yaw = math.atan2(x1 - x0, z1 - z0)
    d.q((x0 + x1) / 2, .021, (z0 + z1) / 2, w, .05, L, col, yaw=yaw, tex='asphalt')


def pumpkin(d, x, z, s=.6, y=0, lit=1.0, yaw=0):
    """Jack-o'-lantern: orange ribbed ball, stem, glowing face."""
    with d.pose(x, y, z, yaw, scale=s):
        for k in (-1, 0, 1):
            d.ball(.28 * k, .45, 0, .62, .8, .9, 'e8730f' if k else 'f08419')
        d.cyl(0, .9, 0, .1, .22, .1, '3a5a1a')
        if lit:
            for sg in (-1, 1): d.b(.2 * sg, .55, .44, .16, .14, .03, 'ffcf4a', 2.2 * lit, az=sg * .5)
            d.b(0, .3, .44, .42, .09, .03, 'ffcf4a', 2.2 * lit)
