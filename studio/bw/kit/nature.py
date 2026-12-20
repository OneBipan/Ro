"""Nature pieces: trees, peaks, rocks, bushes, cacti, water."""
from math import sin, cos, pi


def tree(d, x, z, h, pal, kind='round', y=0):
    leaf = pal.get('leaf', ['138563', '207143']); trunk = pal.get('trunk', '56301d')
    if kind == 'round':
        d.q(x, y + h * .33, z, h * .074, h * .69, h * .079, trunk, -1)
        d.ball(x, y + h * .76, z, h * .649, .674 * h, .634 * h, leaf[0], -2)
        d.ball(x - h * .166, y + h * .697, z + h * .095, h * .427, .464 * h, .43 * h, leaf[1], -2)
    elif kind == 'pine':
        d.q(x, y + h * .15, z, h * .07, h * .3, h * .07, trunk, -1)
        for i in range(4):
            r = h * (.42 - .085 * i)
            d.cone(x, y + h * (.32 + .17 * i), z, r * 2, h * .3, r * 2, leaf[i % 2], -2)
            if pal.get('snow_trees'):
                d.cone(x, y + h * (.32 + .17 * i) + h * .1, z, r * 1.3, h * .12, r * 1.3, 'eef4ff', 0)
    elif kind == 'palm':
        for i in range(6):
            d.q(x + .06 * i * i * .1, y + h * (.08 + .155 * i), z, h * .07, h * .17, h * .07, trunk, -1, az=-.05 * i)
        tx = x + .06 * 25 * .1
        for k in range(7):
            u = k * 2 * pi / 7
            with d.pose(tx, y + h, z, yaw=u):
                d.q(0, -.1 * h, h * .28, h * .12, h * .03, h * .55, leaf[k % 2], -2, ax=.45)
    elif kind == 'dead':
        d.q(x, y + h * .4, z, h * .07, h * .8, h * .07, '3b2b22', -1)
        for k in range(4):
            d.q(x + .15 * h * (k % 2 * 2 - 1), y + h * (.5 + .1 * k), z, h * .04, h * .35, h * .04, '3b2b22', -1, az=(k % 2 * 2 - 1) * .7)


def bush(d, x, z, s, pal):
    leaf = pal.get('leaf', ['138563', '207143'])
    d.ball(x, s * .35, z, s, s * .7, s * .9, leaf[1], -2)
    d.ball(x + s * .3, s * .3, z + .1, s * .6, s * .5, s * .6, leaf[0], -2)


def peak(d, x, z, w, h, col, y=-2):
    d.put('peak', x, y + h * .5, z, w, h, w, col, -3)


def rock(d, x, z, s, col='7d7d86'):
    d.q(x, s * .3, z, s, s * .6, s * .8, col, 0, yaw=x * .7, az=.08)
    d.q(x + s * .3, s * .2, z + s * .2, s * .6, s * .4, s * .5, col, 0, yaw=z)


def cactus(d, x, z, h, col='3f8f3a'):
    d.q(x, h / 2, z, .45, h, .45, col, -2)
    for sg in (-1, 1):
        d.q(x + sg * .45, h * .55, z, .5, .3, .3, col, -2)
        d.q(x + sg * .65, h * .7, z, .3, h * .4, .3, col, -2)


def water(d, x, z, w, dep, col='1d5fa8', y=-.15):
    d.q(x, y, z, w, .2, dep, col, .12)
    for i in range(int(w * dep / 40)):
        d.q(x + ((i * 37) % 100 / 100 - .5) * w * .9, y + .11, z + ((i * 61) % 100 / 100 - .5) * dep * .9, 1.2, .02, .12, 'cfe8ff', .4)
