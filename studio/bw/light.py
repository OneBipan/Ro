"""Lighting by mood. Craft, not content: each mood is a reusable grade the library can learn from.
particles: systems from fx.json, drawn when the style's look.particles is on.
Keys match the renderer: day (sky blend), amb, key, sun (direction), fog, mist (density), rad (shadow radius), L0..L2/C0..C2 point lights."""
MOODS = {
    'night':   dict(particles=[dict(type='motes', n=90)], day=0., amb=(.459, .536, .816), key=(.512, .628, .863), sun=(-.5, .876, .414), fog=(.063, .175, .484), mist=.0077, rad=46),
    'spooky':  dict(particles=[dict(type='motes', n=140)], day=0., amb=(.36, .38, .62), key=(.42, .5, .78), sun=(-.4, .8, .45), fog=(.09, .12, .28), mist=.014, rad=40),
    'dusk':    dict(day=.45, amb=(.62, .52, .62), key=(1.05, .72, .46), sun=(-.75, .35, .55), fog=(.55, .38, .42), mist=.006, rad=50),
    'day':     dict(day=1., amb=(.62, .66, .78), key=(1.05, .98, .88), sun=(-.45, .82, .36), fog=(.62, .78, .95), mist=.0042, rad=55),
    'golden':  dict(day=.8, amb=(.62, .56, .52), key=(1.15, .86, .58), sun=(-.7, .45, .5), fog=(.86, .72, .58), mist=.005, rad=55),
    'overcast': dict(day=.85, amb=(.72, .74, .78), key=(.55, .56, .6), sun=(-.3, .9, .3), fog=(.66, .7, .75), mist=.009, rad=50),
    'indoor_night': dict(particles=[dict(type='dust')], day=0., amb=(.44, .42, .58), key=(.3, .36, .55), sun=(-.4, .8, .5), fog=(.06, .1, .25), mist=.006, rad=9),
    'indoor_day': dict(particles=[dict(type='dust', n=160)], day=1., amb=(.7, .68, .66), key=(.75, .72, .66), sun=(-.5, .8, .4), fog=(.7, .75, .8), mist=.003, rad=9),
}


def mood(name, lights=()):
    if name not in MOODS:
        import style as S
        MOODS.update({k: {kk: tuple(vv) if isinstance(vv, list) else vv for kk, vv in v.items()} for k, v in S.moods().items()})
    s = dict(MOODS.get(name, MOODS['night']))
    for i, l in enumerate(list(lights)[:3]):
        s['L%d' % i] = tuple(l['at']); s['C%d' % i] = tuple(l.get('color', (2.0, 1.3, .6)))
    return s
