"""World composer: a short spec + seed -> a dense, layered world and named anchors.
spec: layout town|village|coast|desert|forest, seed, palette (name or dict), night (bool), size, hero {w, floors, ...}, landmark clock|lighthouse|none
Rule: the library holds HOW to build (layouts, palettes, density); every video passes its own seed/palette so no two worlds match."""
import random
from math import sin, cos, pi, hypot
from engine import Batch
from kit import arch, nature, rooms, decor as DECOR
import style as S

PALETTES = {
    'storybook': dict(walls=['ffe4a6', 'fff4db', 'fff8ed', 'ffe797', 'ffd57c'], roofs=['d0101a', '1a61d6', 'ca1234', '1145b6'], ground='479419', ground_day='69c414', road='7c8191', mountains='15338c', mountains_day='5873ab', leaf=['138563', '207143'], leaf_day=['5bbd19', '40a819'], doors=['7a4025', '2d5f9e', 'a2262b'], shutters=[None, 'd4111a', '2d5f9e']),
    'pastel': dict(walls=['f7d6e0', 'd7ecf7', 'e8f5d6', 'fff1c9', 'e9dcf7'], roofs=['5b6cc4', 'e2725b', '4aa39a', '8f5bb5'], ground='4f9a3a', ground_day='86c95a', road='8a8f9e', mountains='3a4f9a', mountains_day='8fa6d6', leaf=['2f8a5b', '3e9e6a'], leaf_day=['6cc24a', '4fae3d'], doors=['f5f5f5', 'e2725b', '5b6cc4'], shutters=[None, 'ffffff']),
    'snow': dict(walls=['c9473d', '3d6e9e', 'e8d3a5', '7d5a3c', 'e3e3e3'], roofs=['39424e', '5a2f2a', '2f3f55'], ground='dfe8f5', ground_day='f2f6fc', road='9aa3b5', mountains='6d84b8', mountains_day='b6c6e6', leaf=['1f5a48', '2a6b55'], leaf_day=['2f7a56', '3a8a62'], snow_roof=True, snow_trees=True, doors=['5a2f2a', '2f3f55'], shutters=[None, 'f4f4f4'], frame='3b2416'),
    'desert': dict(walls=['e3b37a', 'd99a62', 'efcf9e', 'c98a58'], roofs=['b5643a'], cap='b97a4c', beams=True, ground='c99a5b', ground_day='e8c07f', road='b88d5a', mountains='9a5a3e', mountains_day='c97f55', leaf=['5f8f3a', '4c7a30'], leaf_day=['7aa84a', '5f8f3a'], doors=['3f6fa8', '7a4025', '2e8a7a'], frame='6b4423'),
    'coast': dict(walls=['ffffff', 'cde7f5', 'f7e3b5', 'f5cfc0'], roofs=['2f6fb0', 'd9502f', '3c9a8e'], ground='9ab85a', ground_day='bcd97a', road='d8c9a3', mountains='3a6b8a', mountains_day='8fb8cf', leaf=['2f8a4a', '3e9e55'], leaf_day=['5fbf4a', '45a83a'], doors=['2f6fb0', 'f2c14e'], shutters=[None, '2f6fb0', '3c9a8e']),
    'spooky': dict(walls=['6e6a7a', '5a5266', '7d7468', '4e4a58'], roofs=['2b2633', '3a2f3f', '1f1c26'], ground='3c4a2a', ground_day='5a6a3a', road='4a4a52', mountains='1f2340', mountains_day='4a5070', leaf=['2e3a22', '3a4428'], leaf_day=['4a5a30', '3a4a28'], doors=['3a2414', '5a1a1a'], shutters=[None, '2b2633'], frame='241a14'),
}


def palette(p, night):
    pal = dict(PALETTES.get(p, PALETTES['storybook'])) if isinstance(p, str) else dict(p)
    if not night:
        pal['leaf'] = pal.get('leaf_day', pal['leaf'])
    return pal


def _mountains(d, R, pal, night, rings=3, spread=1.0, max_z=25):
    col = pal['mountains'] if night else pal['mountains_day']
    for ring in range(rings):
        dist = (60 + ring * 22) * spread
        n = 16 + ring * 6
        for i in range(n):
            u = -pi * .95 + 1.9 * pi * i / n + R.uniform(-.08, .08)
            x = sin(u) * dist; z = -cos(u) * dist * .85 - 10
            if z > max_z:
                continue
            h = R.uniform(22, 52) + ring * 6
            nature.peak(d, x, z, R.uniform(34, 50), h, col)


def _tree(d, R, spec, x, z, h, pal, kind):
    tm = spec.get('tree_models')
    if tm:
        DECOR.place(d, R.choice(tm), x, z, R, spec.get('night', True), s=h / 7.0 * R.uniform(.8, 1.2)); return
    nature.tree(d, x, z, h, pal, kind)


def compose(spec):
    spec = S.world_spec(spec)   # theme pack fills palette, decor, hero defaults; the world spec wins
    R = random.Random(spec.get('seed', 1))
    night = spec.get('night', True)
    pal = palette(spec.get('palette', 'storybook'), night)
    dec = spec.get('decor', {})
    layout = spec.get('layout', 'town')
    d = Batch(); an = {}
    ground = pal['ground'] if night else pal['ground_day']
    if layout == 'coast':   # land stops at the beach so the sea shows
        d.q(0, -.37, -50, 300, .721, 120, ground, 0, tex='grass')
    else:
        d.q(0, -.37, -12, 300, .721, 220, ground, 0, tex='grass')
    for k in range(260):   # grass tufts / snow lumps break up the flat ground without a loud texture
        x = R.uniform(-60, 60); z = R.uniform(-45, 9 if layout == 'coast' else 20)
        if hypot(x, z - 2) > 3 and abs(z - 5) > 1.6:
            d.q(x, .04, z, R.uniform(.3, 1.2), .08, R.uniform(.3, 1.0), pal.get('tuft', ground), 0, yaw=R.uniform(0, 3))
    clear = spec.get('clear', 7.0)   # keep the hero area open
    hero = spec.get('hero', {})
    def free(x, z, r=0):
        return hypot(x, z - 2) > clear + r
    if layout in ('town', 'village', 'coast', 'desert', 'spooky'):
        # hero house at origin, facing +Z
        builder = arch.flat if layout == 'desert' or hero.get('kind') == 'shop' else arch.house
        h = builder(d, 0, -3, R, pal, night, 0, spec=dict(hero, porch=hero.get('porch', True), lit=1.0)) if builder is arch.house else arch.flat(d, 0, -3, R, pal, night, 0, spec=hero)
        an['hero_house'] = (0, 0, -3); an['hero_door'] = (h['door'][0], 0, h['door'][1]); an['hero_top'] = (0, h['H'], -3)
        an['street'] = (0, 0, 4.5)
        if dec and builder is arch.house:
            DECOR.dress_house(d, R, dec, h['door'], h['H'] * .55, h['w'], -3 + h['dep'] / 2, night)
        if dec.get('street_lights'):
            for k in range(-4, 5): DECOR.string_lights(d, k * 6, 3.2, k * 6 + 6, 6.8, 4.2, R, night, sag=.6)
        if spec.get('pumpkins'):
            for k in range(5): arch.pumpkin(d, h['door'][0] + R.uniform(-2.2, 2.2), h['door'][1] - R.uniform(.2, .6), R.uniform(.35, .55), lit=1.0 if night else .3)
        arch.road(d, -60, 5, 60, 5, 2.6, pal['road'])
        an['street_l'] = (-25, 0, 5); an['street_r'] = (25, 0, 5)
    if layout in ('town', 'spooky'):
        gap = R.choice([9, 10, 11])
        for i in range(-5, 6):
            if i != 0: arch.road(d, i * gap, -50, i * gap, 16, 2.4, pal['road'])
            for j in range(-5, 2):
                z = j * 9 - 1; x = i * gap + gap / 2
                if not free(x, z, 2):
                    continue
                if (i, j) == (-2, -2) and spec.get('landmark', 'clock') == 'clock':
                    t = arch.tower(d, x, z, pal, night); an['landmark'] = (x, t['H'], z); continue
                if j < -2 and (i + j) % 3 == 0:
                    for k in range(7):
                        _tree(d, R, spec, x + R.uniform(-3.8, 3.8), z + R.uniform(-3, 3), R.uniform(4, 10), pal, R.choice(['round', 'round', 'pine'] if layout == 'town' else ['dead', 'pine']))
                    continue
                yawh = R.choice([0, 0, 0, pi / 2, -pi / 2]) if j < -1 else 0
                hh = arch.house(d, x + R.uniform(-.5, .5), z, R, pal, night, yawh, scale=R.uniform(.9, 1.25))
                if dec and yawh == 0 and j >= -2:
                    DECOR.dress_house(d, R, dec, hh['door'], hh['H'] * .55, hh['w'], z + hh['dep'] / 2, night)
                for k in (-1, 1):
                    _tree(d, R, spec, x + 3.3 * k, z + R.uniform(-2.4, 2.2), R.uniform(2.7, 6.4), pal, R.choice(['round', 'pine']) if layout == 'town' else 'dead')
                if j >= -2 and R.random() < .6:
                    arch.fence(d, x - 2.4, z + 2.7, x + 2.4, z + 2.7, pal.get('fence', 'ffefd9'))
                arch.lamp(d, x - 3.4, z + 2.67, night)
                if spec.get('pumpkins') and R.random() < .6:
                    arch.pumpkin(d, x + R.uniform(-1.5, 1.5), z + 2.3, R.uniform(.3, .5), lit=1.0 if night else .3)
        for i in range(-6, 7):
            if abs(i) > 1: arch.lamp(d, i * 5.0, 6.6, night)
        for k in range(R.randint(2, 4)):
            if spec.get('car_models'):
                DECOR.place(d, R.choice(spec['car_models']), R.choice([-1, 1]) * R.uniform(9, 30), 5 + R.choice([-.6, .6]), R, night, yaw=pi / 2, s=1.0)
            else:
                arch.car(d, R.choice([-1, 1]) * R.uniform(9, 30), 5 + R.choice([-.6, .6]), pi / 2, R.choice(['d23b3b', '2f6fd0', 'f2c14e', 'e8e8e8']), night)
        if spec.get('mountains', 3): _mountains(d, R, pal, night, rings=spec.get('mountains', 3))
        for k in range(spec.get('backdrop_trees', 0)):   # a forest wall instead of mountains
            u = R.uniform(-1.2, 1.2); r = R.uniform(48, 75)
            _tree(d, R, spec, r * sin(u), -r * cos(u) * .8 - 8, R.uniform(8, 16), pal, 'pine')
    elif layout == 'village':
        for k in range(26):
            u = R.uniform(-1, 1); x = u * 55; z = -8 - R.uniform(0, 40) + 6 * sin(x * .1)
            if not free(x, z, 3): continue
            arch.house(d, x, z, R, pal, night, R.uniform(-.4, .4), scale=R.uniform(.85, 1.15))
        for k in range(160):
            x = R.uniform(-80, 80); z = R.uniform(-60, 20)
            if free(x, z, 4) and abs(z - 5) > 2.5: nature.tree(d, x, z, R.uniform(3, 9), pal, R.choice(['round', 'pine', 'pine']))
        for k in range(10):
            x = R.uniform(-30, 30); z = R.uniform(10, 18)
            arch.fence(d, x, z, x + R.uniform(3, 7), z, pal.get('fence', 'ffefd9'))
        _mountains(d, R, pal, night)
    elif layout == 'coast':
        nature.water(d, 0, 45, 300, 70, '1d4f8a' if night else '2a7fc7')
        d.q(0, -.05, 14, 300, .3, 8, 'e8d6a0' if not night else 'a8987a')  # beach
        for i in range(12): d.q(18, .3, 16 + i * 1.6, 2.2, .12, 1.4, '8a5a35', -1)  # pier
        for i in range(12):
            for sg in (-1, 1): d.cyl(18 + sg * 1.0, -.3, 16 + i * 1.6, .2, 1.4, .2, '5b3a22')
        t = arch.tower(d, 30, 30, pal, night, 'lighthouse'); an['landmark'] = (30, t['H'], 30); an['beacon'] = t['light']
        d.q(30, .5, 30, 7, 2.5, 7, '7d7d86')
        an['pier_end'] = (18, .36, 34)
        for k in range(30):
            x = R.uniform(-60, 60); z = R.uniform(-40, -4)
            if not free(x, z, 3): continue
            arch.house(d, x, z, R, pal, night, R.uniform(-.2, .2), scale=R.uniform(.85, 1.1))
        for k in range(40):
            x = R.uniform(-60, 60); z = R.uniform(-45, 12)
            if free(x, z, 2) and abs(z - 5) > 2: nature.tree(d, x, z, R.uniform(4, 8), pal, R.choice(['palm', 'round']))
        for i in range(-6, 7):
            if abs(i) > 1: arch.lamp(d, i * 6.0, 6.6, night)
        _mountains(d, R, pal, night, rings=2, max_z=-45)
    elif layout == 'desert':
        for k in range(22):
            x = R.uniform(-50, 50); z = R.uniform(-40, -6)
            if not free(x, z, 3): continue
            arch.flat(d, x, z, R, pal, night, R.choice([0, 0, pi / 2]))
        for k in range(50):
            x = R.uniform(-70, 70); z = R.uniform(-50, 20)
            if free(x, z, 2) and abs(z - 5) > 2: (nature.cactus if R.random() < .6 else nature.rock)(d, x, z, R.uniform(1.2, 3))
        for k in range(10):
            x = R.uniform(-90, 90); z = R.uniform(-90, -50)
            d.q(x, 6, z, R.uniform(12, 26), R.uniform(10, 22), R.uniform(10, 18), pal['mountains'] if night else pal['mountains_day'])
        for i in range(-6, 7):
            if abs(i) > 1: arch.lamp(d, i * 6.0, 6.6, night)
        _mountains(d, R, pal, night, rings=1, spread=1.3)
    elif layout == 'forest':
        d.q(0, .02, 0, 14, .04, 14, '5a4a32', -1)
        h = arch.house(d, 0, -3, R, pal, night, 0, spec=dict(hero, wall=hero.get('wall', '7d5a3c'), floors=hero.get('floors', 1), lit=1.0))
        an['hero_house'] = (0, 0, -3); an['hero_door'] = (h['door'][0], 0, h['door'][1]); an['hero_top'] = (0, h['H'], -3); an['street'] = (0, 0, 4.5)
        for k in range(320):
            x = R.uniform(-80, 80); z = R.uniform(-70, 30)
            if free(x, z, 1): nature.tree(d, x, z, R.uniform(5, 13), pal, R.choice(['pine', 'pine', 'round', 'dead' if night else 'pine']))
        for k in range(40):
            x = R.uniform(-30, 30); z = R.uniform(-30, 20)
            if free(x, z, 0): nature.bush(d, x, z, R.uniform(.6, 1.4), pal)
        _mountains(d, R, pal, night, rings=2)
    an['_spots'] = d.spots
    return d.freeze(), an


def interior(spec):
    spec = S.world_spec(spec)
    d = Batch()
    an = rooms.room(d, spec)
    an['_spots'] = d.spots
    return d.freeze(), an
