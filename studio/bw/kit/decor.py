"""Decoration parts, registered by name so themes and jobs can ask for them without code changes.
Every part: fn(d, x, z, R, night, **opts) drawn at ground position x,z (y=0 unless opts['y']).
Add a part = write one function + add it to PARTS. Nothing else changes."""
from math import sin, cos, pi
from kit import arch


def pumpkin(d, x, z, R, night, s=None, y=0, yaw=None, **o):
    arch.pumpkin(d, x, z, s or R.uniform(.35, .6), y, 1.0 if night else .35, R.uniform(-.4, .4) if yaw is None else yaw)


def giant_pumpkin(d, x, z, R, night, **o):
    arch.pumpkin(d, x, z, R.uniform(1.0, 1.4), 0, 1.0 if night else .4, R.uniform(-.3, .3))


def hay(d, x, z, R, night, **o):
    with d.pose(x, 0, z, R.uniform(-.3, .3)):
        d.q(0, .32, 0, 1.2, .64, .7, 'd9b25a', tex='fabric')
        for k in (-1, 1): d.q(k * .35, .32, 0, .05, .66, .72, 'a07a32')


def gravestone(d, x, z, R, night, **o):
    with d.pose(x, 0, z, R.uniform(-.2, .2), az=R.uniform(-.08, .08)):
        d.q(0, .45, 0, .6, .9, .18, '8c8c96', tex='concrete'); d.cyl(0, .9, 0, .6, .18, .3, '8c8c96', ax=pi / 2)
        d.q(0, .55, .1, .3, .05, .01, '55555e'); d.q(0, .66, .1, .05, .3, .01, '55555e')


def skeleton(d, x, z, R, night, y=0, **o):
    with d.pose(x, y, z, R.uniform(-.4, .4)):
        b = 'f2efe6'
        d.b(0, 1.95, 0, .5, .48, .45, b); d.ball(-.1, 1.97, .23, .12, .12, .02, '111111'); d.ball(.1, 1.97, .23, .12, .12, .02, '111111')
        for k in range(4): d.b(0, 1.55 - .14 * k, 0, .5 - .03 * k, .05, .3, b)
        d.b(0, 1.15, 0, .08, .9, .08, b)
        for sg in (-1, 1): d.b(sg * .32, 1.3, 0, .07, .7, .07, b, az=sg * .3); d.b(sg * .14, .4, 0, .08, .8, .08, b)


def ghost(d, x, z, R, night, y=0, **o):
    with d.pose(x, y, z, R.uniform(-.5, .5)):
        d.ball(0, 1.6, 0, .9, 1.0, .9, 'f6f6f2'); d.cone(0, .9, 0, 1.1, 1.3, 1.1, 'f6f6f2', ax=pi)
        for sg in (-1, 1): d.ball(sg * .17, 1.7, .4, .14, .2, .05, '111111')
        d.ball(0, 1.42, .42, .14, .18, .05, '111111')


def string_lights(d, x0, z0, x1, z1, y, R, night, cols=('ff8a1a', 'a040ff', '40ff70', 'ffd040'), n=None, sag=.35, **o):
    import math
    L = math.hypot(x1 - x0, z1 - z0); n = n or max(4, int(L / .5))
    for i in range(n + 1):
        u = i / n; yy = y - sag * 4 * u * (1 - u)
        d.ball(x0 + (x1 - x0) * u, yy, z0 + (z1 - z0) * u, .14, .18, .14, cols[i % len(cols)], 2.4 if night else .6)


def bat(d, x, z, R, night, y=3, **o):
    with d.pose(x, y, z, R.uniform(0, 6)):
        d.ball(0, 0, 0, .2, .2, .2, '141414')
        for sg in (-1, 1): d.q(sg * .3, .05, 0, .45, .03, .25, '141414', az=sg * .3)


def candle(d, x, z, R, night, y=0, **o):
    d.cyl(x, y + .15, z, .1, .3, .1, 'f4efe0'); d.ball(x, y + .36, z, .06, .1, .06, 'ffb040', 3.0 if night else 1.0)
    d.spot('embers', x, y + .42, z, n=4)


def fence_spooky(d, x, z, R, night, w=3, **o):
    for i in range(int(w / .3)):
        d.q(x - w / 2 + i * .3, .55, z, .07, 1.1, .07, '1a1a1a'); d.cone(x - w / 2 + i * .3, 1.15, z, .1, .14, .1, '1a1a1a')
    d.q(x, .9, z, w, .05, .05, '1a1a1a'); d.q(x, .3, z, w, .05, .05, '1a1a1a')


def banner(d, x, z, R, night, y=2.6, w=3, text=None, yaw=0, **o):
    if text: d.decal(x, y, z, w, w * .5, 'sign:' + text, 'ffffff', 1.4 if night else .3, yaw=yaw)


def plant(d, x, z, R, night, **o):
    d.cyl(x, .25, z, .4, .5, .4, 'b5603a'); d.ball(x, .75, z, .7, .7, .7, '3f9a3a')


PARTS = dict(pumpkin=pumpkin, giant_pumpkin=giant_pumpkin, hay=hay, gravestone=gravestone, skeleton=skeleton, ghost=ghost,
             bat=bat, candle=candle, fence_spooky=fence_spooky, banner=banner, plant=plant)


def place(d, name, x, z, R, night, **opts):
    """name: a registered part, or 'm:pack/model' for a CC0 3D model (kit/models.py)."""
    if name.startswith('m:'):
        from kit import models
        if models.available(name[2:]):
            yaw = opts.get('yaw'); yaw = R.uniform(-.5, .5) if yaw is None else yaw
            d.model(name[2:], x, opts.get('y', 0), z, opts.get('s') or R.uniform(.85, 1.15), opts.get('col', 'ffffff'), opts.get('glow', 0), yaw)
        return
    fn = PARTS.get(name)
    if fn: fn(d, x, z, R, night, **opts)


def dress_house(d, R, decor, door, H, w, front_z, night):
    """Apply a theme's per-house decor rules. decor = {porch: [[part, min, max], ...], yard: [...], roof_lights: bool}."""
    dx, dz = door
    for part, a, b in decor.get('porch', []):
        for k in range(R.randint(a, b)):
            place(d, part, dx + R.choice([-1, 1]) * R.uniform(.7, 1.6), dz - R.uniform(.1, .5), R, night)
    for part, a, b in decor.get('yard', []):
        for k in range(R.randint(a, b)):
            place(d, part, dx + R.uniform(-w * .6, w * .6), dz + R.uniform(.6, 1.6), R, night)
    if decor.get('roof_lights'):
        string_lights(d, dx - w / 2, front_z, dx + w / 2, front_z, min(H, 3.6), R, night, cols=decor.get('light_cols', ('ff8a1a', 'a040ff', '40ff70', 'ffd040')))
