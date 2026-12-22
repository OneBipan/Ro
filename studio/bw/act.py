"""Performance verbs -> pose at time t (seconds local to the shot).
actor: {who, at: [x,z] | [x,y,z] | anchor | {anchor, off:[dx,dz]}, yaw: degrees, pose: {...base}, do: [actions]}
action: {do: walk|run|turn|look|nod|mood|face|talk|jump|knock|wave|point|reach|hold|sit|float|shake|cower, t: [a,b] or a, ...}"""
from math import sin, cos, pi, atan2, radians, exp
import numpy as np


def lim(f): return max(0., min(1., f))
def ease(u): u = lim(u); return u * u * (3 - 2 * u)


def where(p, anchors):
    """Resolve a position to (x, y, z)."""
    if isinstance(p, str):
        return tuple(anchors[p])
    if isinstance(p, dict):
        x, y, z = where(p['anchor'], anchors)
        o = p.get('off', [0, 0])
        return (x + o[0], y + (o[2] if len(o) > 2 else 0), z + o[1]) if len(o) <= 2 else (x + o[0], y + o[1], z + o[2])
    p = list(p)
    return (p[0], 0., p[1]) if len(p) == 2 else tuple(p)


def _span(a):
    t = a.get('t', 0)
    return (t, t) if not isinstance(t, (list, tuple)) else (t[0], t[1])


def pose_at(actor, t, anchors):
    x, y, z = where(actor.get('at', [0, 0]), anchors)
    yaw = radians(actor.get('yaw', 0))
    p = dict(arm=.2, other=.2, look=0, nod=0, mood=0, talk=0, walk=0, jump=0, lean=0, reach=0)
    p.update(actor.get('pose', {}))
    for a in actor.get('do', []):
        kind = a['do']; t0, t1 = _span(a)
        if t < t0 - 1e-9 and kind not in ('walk', 'run'):
            continue
        u = lim((t - t0) / max(1e-6, t1 - t0))
        if kind in ('walk', 'run'):
            tx, ty, tz = where(a['to'], anchors)
            if t >= t0:
                e = ease(u) if a.get('ease', True) else u
                dx, dz = tx - x, tz - z
                if 'face' not in a and (abs(dx) + abs(dz)) > 1e-3 and u < 1:
                    yaw = atan2(dx, dz)
                elif 'face' in a:
                    yaw = radians(a['face'])
                x, z = x + dx * e, z + dz * e; y = y + (ty - y) * e
                if t <= t1:
                    p['walk'] = (1.0 if kind == 'run' else .8) * sin(pi * min(1, u * 1.0)) ** .3
                    p['gait'] = 15 if kind == 'run' else 10.9
                    if kind == 'run': p['lean'] = .25; p['arm'] = .4; p['other'] = .4
            if u >= 1 and 'end_yaw' in a:
                yaw = radians(a['end_yaw'])
        elif kind == 'turn':
            yaw = yaw + (radians(a['to']) - yaw) * ease(u) if not a.get('by') else yaw + radians(a['by']) * ease(u)
        elif kind in ('look', 'nod', 'lean', 'arm', 'other', 'reach'):
            p[kind] = p[kind] + (a['v'] - p[kind]) * ease(u)
        elif kind == 'mood':
            p['mood'] = a['v'] if t >= t0 else p['mood']
        elif kind == 'face':   # explicit face decal: neutral happy grin talk shocked scared sad cry angry smug worried scream sleepy determined
            if t >= t0 and (t <= t1 or t0 == t1): p['face'] = a['v']
        elif kind == 'talk':
            if t <= t1: p['talk'] = 1.0
        elif kind == 'jump':
            if t <= t1:
                h = a.get('h', 1.0); y += 4 * h * u * (1 - u); p['jump'] = .9 * sin(pi * u); p['arm'] = .2 + .6 * sin(pi * u); p['other'] = p['arm']
        elif kind == 'float':
            y += a.get('dy', 2.0) * ease(u)
        elif kind == 'knock':
            hits = a.get('hits', [t0 + .3, t0 + .6, t0 + .9])
            r = ease((t - t0) / .35) * (1 - ease((t - t1) / .3))
            pulse = sum(exp(-((t - m) / .09) ** 2) for m in hits)
            p['other'] = .2 + 1.0 * r + .4 * pulse; p['reach'] = .1
        elif kind == 'wave':
            if t <= t1: p['other'] = 2.6; p['reach'] = -.3 + .35 * sin(t * 12)
        elif kind == 'point':
            r = ease((t - t0) / .25) * (1 if t <= t1 else 1 - ease((t - t1) / .25))
            p['other'] = .2 + 1.35 * r
        elif kind == 'hold':
            if t <= t1: p['prop'] = a['prop']; p['other'] = max(p['other'], a.get('lift', .9))
        elif kind == 'sit':
            if t <= t1: p['sit'] = True
        elif kind == 'shake':
            if t <= t1: x += .03 * sin(t * 60); p['mood'] = min(p['mood'], -1) if p['mood'] < 1.5 else p['mood']
        elif kind == 'cower':
            r = ease(u) if t <= t1 else 1
            p['arm'] = .2 + 1.2 * r; p['other'] = p['arm']; p['nod'] = .25 * r; p['lean'] = .2 * r
    p.update(x=x, y=y, z=z, yaw=yaw)
    return p
