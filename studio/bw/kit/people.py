"""Parametric block characters. One spec per character, any pose at any time.
Units: adult head top ~2.5. Character faces +Z at yaw 0.
spec keys (all optional):
  height 1.0 (kid ~0.8, teen ~0.92, adult 1.0-1.08), build 1.0 (width)
  skin, hair {style, color}, top {color, trim, belt, pattern, logo}, sleeves color, pants, shoes, sole
  extras: list of glasses | cap | beanie | backpack | scarf | apron | hood | bowtie | headphones | horns | mask
  eyes colour + eye_glow (monsters), claws (bool, dark talons), mask pumpkin|skull (costume head), hood_color
pose keys: walk (0-1 amount), arm, other (arm lifts, radians-ish), reach, look (head yaw), nod, turn,
  jump (0-1), lean, sit (bool), mood (-1 sad/scared, 0, 1 happy, 2 shocked), talk (0-1), prop, steady
"""
from math import sin, cos, pi
INK = '141725'; WHITE = 'ffefd9'; DARK = '2c1113'

HAIR_PRESETS = {   # clump hair: count, length, droop (0 up .. 1 hangs), mess (random), fringe clumps, thickness
    'messy':  dict(count=26, len=.42, droop=.55, mess=.45, fringe=5, thick=.26),
    'spiky_anime': dict(count=22, len=.55, droop=.15, mess=.25, fringe=4, thick=.27),
    'emo':    dict(count=24, len=.5, droop=.85, mess=.2, fringe=7, thick=.25, side=.6),
    'shaggy': dict(count=30, len=.6, droop=.95, mess=.35, fringe=6, thick=.28),
    'fluffy': dict(count=34, len=.3, droop=.4, mess=.5, fringe=5, thick=.3),
}


def _clumps(d, st, col, dark):
    """Hair made of tapered clumps around a rounded cap: one generator, many styles (HAIR_PRESETS or own numbers)."""
    import random
    from math import atan2, acos, sqrt
    P = dict(HAIR_PRESETS.get(st.get('preset', 'messy'), HAIR_PRESETS['messy'])); P.update({k: v for k, v in st.items() if k in ('count', 'len', 'droop', 'mess', 'fringe', 'thick', 'side')})
    R = random.Random(st.get('seed', 7))
    sb = getattr(d, 's_', d.b)
    sb(0, .25, -.06, .9, .42, .88, col)            # cap
    sb(0, .02, -.3, .86, .6, .32, col)              # back
    def clump(bx, by, bz, dx, dy, dz, L, th, c):
        n = sqrt(dx * dx + dy * dy + dz * dz) or 1; dx, dy, dz = dx / n, dy / n, dz / n
        ay = atan2(dx, dz); ax = acos(max(-1, min(1, dy)))
        d.cone(bx + dx * L * .42, by + dy * L * .42, bz + dz * L * .42, th, L, th * .8, c, yaw=ay, ax=ax, az=R.uniform(-.3, .3))
    n = P['count']; side = P.get('side', 0)
    for i in range(n):
        y = 1 - (i + .5) / n * 1.25; r = sqrt(max(0, 1 - y * y)); a = i * 2.39996 + R.uniform(-.2, .2)
        x, z = r * sin(a), r * cos(a)
        if z > .35 and y < .55: continue            # keep the face clear (fringe handles the front)
        bx, by, bz = x * .4, .1 + max(y, -.3) * .34, z * .38 - .05
        dr = P['droop'] * (1 - max(y, 0)) + .1
        clump(bx, by, bz, x + R.uniform(-1, 1) * P['mess'] + side * .4, y * (1 - dr) - dr + R.uniform(-.5, .5) * P['mess'], z + R.uniform(-1, 1) * P['mess'] * .6,
              P['len'] * R.uniform(.8, 1.2), P['thick'] * R.uniform(.85, 1.15), col if i % 3 else dark)
    k = P['fringe']
    for i in range(k):
        u = (i + .5) / k - .5
        clump(u * .78 + side * .15, .3, .33, u * .5 + side * .6 + R.uniform(-.2, .2) * P['mess'], -1.0, .55 + R.uniform(-.1, .1),
              P['len'] * .7 * R.uniform(.85, 1.15), P['thick'] * .95, dark if i % 2 else col)


def _hair(d, st, col, t):
    b = d.b; ba = d.ball
    dark = st.get('shade', col)
    s = st.get('style', 'short')
    if s == 'bald':
        return
    if s == 'clumps' or s in HAIR_PRESETS:
        if s in HAIR_PRESETS: st = dict(st, preset=s)
        _clumps(d, st, col, dark); return
    if s in ('short', 'mop', 'spiky', 'curly', 'long', 'bun', 'ponytail', 'bob', 'braids', 'swept'):
        b(0, .314, -.035, .846, .25, .821, col)          # crown
        b(0, .044, -.321, .841, .587, .24, col)          # back
        for sg in (-1, 1):
            b(sg * .387, .133, -.069, .101, .386, .644, col)
    if s == 'mop':
        for i in range(5):
            a = i - 2
            b(.185 * a, .288 + .052 * cos(1.52 * i), .351, .214, .184 + .034 * cos(i), .251, dark if i % 2 else col, ax=.323, az=.175 * sin(i * 2))
            b(.173 * a, .456 + .075 * sin(i * 1.75), .042, .21, .222, .631, col if i % 2 else dark, ax=-.29, az=.493)
            b(.168 * a, .368 + .055 * cos(i), -.269, .228, .249, .363, dark, ax=.44, az=.37)
    elif s == 'swept':
        for i in range(6):
            b(-.36 + .145 * i, .30 + .04 * sin(i * 2.1), .30, .2, .17, .30, dark if i % 2 else col, ax=.25, az=-.35)
        b(0, .43, 0, .78, .14, .7, col, az=-.08)
    elif s == 'spiky':
        for i in range(9):
            u = i * 2.4
            b(.27 * cos(u), .48 + .05 * (i % 3), .27 * sin(u) - .05, .2, .36, .2, col if i % 2 else dark, ax=.35 * sin(u), az=-.35 * cos(u))
    elif s == 'curly':
        for i in range(14):
            u = i * 2.39
            ba(.36 * cos(u), .3 + .1 * sin(i * 1.3), .32 * sin(u) - .06, .3, .3, .3, col if i % 2 else dark)
    elif s == 'short':
        for i in range(4):
            b(-.3 + .2 * i, .27, .36, .2, .1, .12, col, ax=.2)
    elif s in ('long', 'braids', 'ponytail', 'bun', 'bob'):
        for k in range(5):
            b(-.288 + .145 * k, .257 + .045 * sin(k * 3), .359, .149, .162, .146, dark, az=.105 * (k - 2))
        if s == 'long':
            for sg in (-1, 1):
                for j in range(4):
                    b(sg * (.417 + .017 * j), -.24, .2 - .17 * j, .16, 1.05, .2, (col, dark)[j % 2], az=sg * (.10 + .02 * j))
            b(0, -.25, -.37, .8, 1.05, .2, col)
        elif s == 'bob':
            for sg in (-1, 1):
                b(sg * .43, -.02, -.02, .14, .62, .7, col, az=sg * .08)
            b(0, -.02, -.37, .84, .62, .2, col)
        elif s == 'braids':
            for sg in (-1, 1):
                for j in range(5):
                    ba(sg * .46, -.12 - .17 * j, -.05, .17, .19, .17, (col, dark)[j % 2])
        elif s == 'ponytail':
            for j in range(4):
                ba(0, .22 - .2 * j, -.52 - .04 * j, .26 - .02 * j, .26, .26, (col, dark)[j % 2])
        elif s == 'bun':
            ba(0, .55, -.2, .4, .38, .4, col)


def _extras(d, ex, spec, t):
    b = d.b; ba = d.ball; cy = d.cyl
    if 'glasses' in ex:
        for sg in (-1, 1):
            b(.135 * sg, .03, .39, .22, .17, .02, INK)
            b(.135 * sg, .03, .395, .17, .12, .015, 'cfe6ff', .3)
        b(0, .05, .39, .08, .03, .02, INK)
    if 'cap' in ex:
        c = spec.get('cap_color', 'd81f26')
        b(0, .43, 0, .87, .2, .85, c); b(0, .36, .5, .8, .05, .4, c)
    if 'beanie' in ex:
        c = spec.get('cap_color', '2a6fdb')
        b(0, .45, -.02, .88, .32, .86, c); b(0, .3, -.02, .9, .1, .88, 'f4f4f4'); ba(0, .68, -.02, .2, .2, .2, 'f4f4f4')
    if 'headphones' in ex:
        b(0, .5, 0, .1, .12, .9, INK)
        for sg in (-1, 1): b(sg * .45, .1, 0, .12, .3, .3, 'e33b5a')
    if 'horns' in ex:
        for sg in (-1, 1):
            d.cone(sg * .3, .52, -.02, .16, .42, .16, spec.get('horn_color', 'e8dcc0'), az=-sg * .45)
    m = spec.get('mask')
    if m == 'pumpkin_big':   # creature head: big carved pumpkin with an evil glowing grin
        for k in (-1, 0, 1): ba(.3 * k, .15, 0, .75, 1.15, 1.2, 'e8730f' if k else 'f08419')
        cy(0, .8, 0, .14, .3, .14, '3a5a1a')
        for sg in (-1, 1): b(.24 * sg, .28, .6, .26, .2, .04, 'ffd24a', 2.6, az=-sg * .45)
        for k in range(5): b(-.36 + .18 * k, -.08 - .06 * (k % 2), .6, .14, .12 + .06 * (k % 2), .04, 'ffd24a', 2.6)
    elif m == 'pumpkin':
        ba(0, .02, 0, 1.0, .9, .95, 'f07a12'); cy(0, .5, 0, .1, .2, .1, '3a6a1a')
        for sg in (-1, 1): b(.17 * sg, .1, .46, .16, .14, .03, 'ffd84a', 1.6, az=sg * .5)
        b(0, -.17, .46, .42, .09, .03, 'ffd84a', 1.6)
    elif m == 'skull':
        b(0, 0, .02, .86, .8, .8, 'f2efe6')
        for sg in (-1, 1): ba(.16 * sg, .06, .41, .2, .2, .03, '111111')
        b(0, -.08, .42, .06, .1, .02, '111111'); b(0, -.22, .41, .4, .1, .02, '111111')
    if 'hood' in ex:
        c = spec.get('hood_color', spec.get('top', {}).get('color', '555555'))
        b(0, .36, -.08, .95, .3, .95, c); b(0, .0, -.44, .95, .8, .2, c)
        for sg in (-1, 1): b(sg * .46, .05, -.05, .08, .7, .85, c)


def person(d, spec, p, t):
    """Draw one character into batch d. spec = look, p = pose (with x, y, z, yaw)."""
    b = d.b; q = d.q; ba = d.ball; cy = d.cyl
    sb = d.s_ if spec.get('soft', True) and hasattr(d, 's_') else b   # rounded parts (roundness from the style)
    lw = spec.get('limb_w', 1.0)
    s = spec.get('height', 1.0); bw = spec.get('build', 1.0)
    skin = spec.get('skin', 'ffbf94')
    hair = spec.get('hair', {'style': 'short', 'color': '42150b'})
    top = spec.get('top', {'color': '2a6fdb'})
    coat = top.get('color', '2a6fdb')
    sleeve = spec.get('sleeves', coat)
    pants = spec.get('pants', '192349')
    shoe = spec.get('shoes', '2a1823')
    sole = spec.get('sole', WHITE)
    ex = spec.get('extras', [])
    walk = p.get('walk', 0); jump = p.get('jump', 0); sit = p.get('sit', False)
    steady = p.get('steady', False)
    gait = p.get('gait', 10.9)
    phase = sin(t * gait + spec.get('seed', 0))
    bob = abs(phase) * .06 * walk + (0 if steady else .008 * sin(t * 3.9 + spec.get('seed', 0)))
    with d.pose(p.get('x', 0), p.get('y', 0) + bob * s + (-.38 if sit else 0), p.get('z', 0), p.get('yaw', 0), scale=s):
        # legs
        for side in (-1, 1):
            swing = -1.48 if sit else side * (.682 * phase * walk + 1.03 * jump)
            with d.pose(side * .211 * bw, .90, 0, ax=swing):
                sb(0, -.347, 0, .405 * bw * lw, .715, .46 * lw, pants)
                b(0, -.63, 0, .411 * bw, .126, .471, spec.get('cuff', pants))
                sb(0, -.762, .055, .409 * bw * lw, .212, .586, shoe)
                b(0, -.865, .055, .418 * bw, .09, .603, sole)
                b(0, -.694, .289, .376 * bw, .109, .188, shoe)
        # torso
        with d.pose(0, .90, 0, ax=.099 * walk + p.get('lean', 0), az=0 if steady else .018 * cos(t * 4.2)):
            sb(0, .40, 0, .844 * bw, .859, .482, coat)
            if top.get('trim'):
                b(0, .80, 0, .85 * bw, .1, .49, top['trim'])
                b(0, .001, 0, .858 * bw, .102, .501, top['trim'])
            if top.get('belt'):
                b(0, .02, 0, .86 * bw, .1, .5, top['belt']); b(0, .02, .26, .14, .09, .03, 'e9c24a', .3)
            pat = top.get('pattern')
            if pat == 'stripes':
                for k in range(4): b(0, .14 + .2 * k, 0, .85 * bw, .06, .487, top.get('pattern_color', WHITE))
            elif pat == 'plaid':
                pc = top.get('pattern_color', '7a1010')
                for k in range(4): b(0, .1 + .2 * k, 0, .85 * bw, .05, .488, pc)
                for k in range(4): b(-.3 + .2 * k, .4, 0, .05, .85, .488, pc)
            elif pat == 'zip':
                b(0, .40, .243, .03, .84, .01, top.get('pattern_color', 'c8c8c8'))
            elif pat == 'overalls':
                pc = top.get('pattern_color', '2e5fb0')
                b(0, .2, .02, .7 * bw, .45, .48, pc)
                for sg in (-1, 1): b(sg * .22, .6, .245, .08, .45, .01, pc)
            logo = top.get('logo')
            if logo == 'star':
                d.star(.216, .553, .25, .198, .198, .038, top.get('logo_color', 'ffb720'), .35, az=.089)
            elif logo == 'heart':
                d.ball(-.2, .55, .25, .16, .14, .03, top.get('logo_color', 'e0245e'))
            elif logo == 'pocket':
                b(-.22, .55, .245, .2, .2, .01, top.get('logo_color', WHITE))
            if 'apron' in ex:
                b(0, .2, .25, .7, .8, .02, spec.get('apron', 'f2efe6'))
            if 'scarf' in ex:
                b(0, .86, 0, .9, .16, .56, spec.get('scarf', 'd9342b')); b(.18, .55, .27, .18, .5, .05, spec.get('scarf', 'd9342b'))
            if 'bowtie' in ex:
                b(0, .78, .25, .22, .1, .03, spec.get('bowtie', 'c0172b'))
            if 'backpack' in ex:
                bp = spec.get('backpack', '763519')
                b(0, .371, -.366, .727, .862, .31, bp); b(0, .528, -.547, .701, .349, .115, bp)
                for sg in (-1, 1): b(sg * .3, .5, .25, .07, .7, .02, bp)
            # arms
            arm = p.get('arm', .2); other = p.get('other', .2); reach = p.get('reach', 0)
            for side in (-1, 1):
                lift = (arm if side == -1 else other) + phase * side * .599 * walk + jump * side * .77
                with d.pose(.591 * side * bw, .705, 0, ax=-lift, az=side * (.103 - reach)):
                    sb(0, -.199, 0, .326 * lw, .669, .451 * lw, sleeve)
                    if top.get('cuffs'):
                        b(0, -.5, 0, .34, .1, .46, top['cuffs'])
                    sb(0, -.679, 0, .317 * lw, .314, .423 * lw, spec.get('hands', skin))
                    if spec.get('claws'):
                        for k in (-1, 0, 1): b(.09 * k, -.93, .08, .05, .26, .05, spec.get('claw_color', '0b0b0b'), az=.12 * k)
                    prop = p.get('prop', '')
                    if side == 1 and prop:
                        _prop(d, prop, t)
        cy(0, 1.772, 0, .393, .235, .391, skin)  # neck
        # head
        with d.pose(0, 2.173, 0, p.get('look', 0) + (0 if steady else .034 * sin(t * 2.137)), p.get('nod', 0) + (0 if steady else .021 * cos(t * 3.4)), p.get('turn', 0)):
            sb(0, 0, 0, .799, .744, .738, skin)
            _hair(d, hair, hair.get('color', '42150b'), t)
            _extras(d, ex, spec, t)
            mood = p.get('mood', 0); talk = p.get('talk', 0)
            tk = talk * abs(sin(t * 14.0)) if talk else 0
            seed = spec.get('seed', 0)
            import engine as _E
            if 'face:neutral' in _E.LAYERS and not spec.get('mask') and spec.get('face_mode', 'decal') == 'decal':
                fx = p.get('face') or ('shocked' if mood >= 1.5 else 'happy' if mood >= .5 else 'cry' if mood <= -1.5 else 'scared' if mood <= -1 else 'sad' if mood < -.2 else 'neutral')
                if talk and sin(t * 14.0) > 0 and fx in ('neutral', 'happy', 'sad', 'worried', 'determined', 'smug', 'angry'): fx = 'talk'
                if abs(sin(t * 1.145 + seed)) < .04 and fx in ('neutral', 'happy', 'sad', 'worried', 'determined'): fx = 'sleepy'
                fs = spec.get('face_set')
                d.decal(0, -.01, .374, .76, .72, (f'face_{fs}:' if fs and f'face_{fs}:' + fx in _E.LAYERS else 'face:') + fx, spec.get('face_tint', 'ffffff'))
                if spec.get('blush'):
                    for sg in (-1, 1): ba(.23 * sg, -.07, .372, .1, .05, .01, 'ff9a9a')
                return
            blink = abs(sin(t * 1.145 + seed)) < .05 and mood < 1.5
            wide = 1.25 if mood >= 1.5 else 1.0
            for sg in (-1, 1):
                ex_, ey = .117 * sg, .011
                if blink:
                    b(ex_, ey, .376, .09, .012, .013, DARK)
                else:
                    ba(ex_, ey, .374, .067 * wide, .119 * wide, .018, spec.get('eyes', '10090a'), spec.get('eye_glow', 0))
                    ba(ex_ - .011, ey + .023, .384, .019, .024, .008, 'fffff9', .91)
                brow_y = .116 + .016 * abs(mood) + (.03 if mood >= 1.5 else 0)
                tilt = (-.045 - .209 * max(-1, min(1, mood))) * sg if mood < 1.5 else -.05 * sg
                b(ex_, brow_y, .376, .118, .028, .022, spec.get('brows', '2c0f09'), az=tilt)
            if mood >= 1.5 or tk > .11:
                h = .088 + (.07 if mood >= 1.5 else 0) + tk * .066
                ba(0, -.144, .375, .087 + .031 * tk, h, .024, '301014')
                ba(0, -.144 - h * .28, .387, .052 + tk * .022, h * .276, .006, 'f56571')
            else:
                for sg in (-1, 1):
                    b(.027 * sg, -.143, .377, .067, .016, .018, DARK, az=sg * (.349 if mood < 0 else -.299 if mood > .39 else .015))
            if spec.get('blush'):
                for sg in (-1, 1): ba(.23 * sg, -.07, .372, .1, .05, .01, 'ff9a9a')


def _prop(d, prop, t):
    b = d.b; cy = d.cyl; ba = d.ball
    if prop == 'flashlight':
        cy(0, -.79, 0, .183, .7, .183, INK); cy(0, -1.049, 0, .284, .219, .284, 'ad6630'); cy(0, -1.171, 0, .245, .052, .245, 'ffec9e', 2.48)
    elif prop == 'phone':
        b(0, -.85, .12, .2, .34, .04, INK); b(0, -.85, .145, .17, .3, .01, '9fd2ff', 1.3)
    elif prop == 'lantern':
        b(0, -.95, 0, .3, .4, .3, '3b2a1a'); b(0, -.95, 0, .22, .3, .22, 'ffc35a', 2.2)
    elif prop == 'letter':
        b(0, -.85, .15, .4, .3, .02, 'f6edd6')
    elif prop == 'key':
        b(0, -.85, .15, .08, .3, .04, 'e9c24a', .4); ba(0, -.7, .15, .14, .14, .05, 'e9c24a', .4)
    elif prop == 'book':
        b(0, -.85, .12, .4, .5, .12, '7b2b2b')
    elif prop == 'cup':
        cy(0, -.85, .1, .2, .25, .2, 'f2f2f2')
