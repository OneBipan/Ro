"""Camera grammar: shot kind + subject -> eye and look-target on separate smooth curves (+ fov, bank).
Distance from the framing rule d = H / (2 q tan(vfov/2)) (studio/library/story_craft.json).
Samples the subject every 0.4 s, so moving subjects are followed without hand keys.
shot keys: kind, subject (actor | [actors] | anchor | point), side (deg around subject, 0 = in front), elev (deg),
           q [start, end] subject height fraction, fov [start, end], roll (deg) | auto, drift (deg orbit over shot),
           keys: explicit [[t, ex,ey,ez, tx,ty,tz, fov, bank], ...] override."""
import json, os, hashlib
from math import sin, cos, tan, pi, radians, atan2
import numpy as np
from scipy.interpolate import PchipInterpolator

LIB = os.path.join(os.path.dirname(__file__), '..', 'library')

KINDS = {
    #            q0    q1    elev0 elev1 side  drift fov0 fov1
    'establish': (.05, .13, 38, 20, 20, 30, 62, 66),
    'glide':     (.16, .2, 14, 10, 70, 40, 64, 66),
    'push':      (.2, .32, 9, 7, 25, 6, 64, 62),
    'pull':      (.34, .16, 6, 18, 20, -10, 62, 66),
    'reveal':    (.4, .1, 5, 30, 15, 25, 60, 68),
    'close':     (.36, .42, 3, 2, 18, 4, 58, 56),
    'two':       (.28, .32, 8, 7, 90, 8, 64, 62),
    'low':       (.36, .4, -14, -10, 20, 10, 72, 70),
    'top':       (.22, .26, 72, 66, 0, 20, 62, 62),
    'follow':    (.24, .26, 14, 12, 180, 0, 66, 66),
    'orbit':     (.26, .28, 10, 12, 0, 70, 64, 64),
    'ots':       (.3, .34, 0, 0, 0, 0, 60, 58),
    'insert':    (.4, .48, 25, 20, 10, 3, 56, 54),
}


def _roll_auto(seed):
    try:
        cm = json.load(open(os.path.join(LIB, 'craft_measured.json')))
        share = cm['camera']['roll']['share_ge2deg']; med = cm['camera']['roll']['median_deg_when_rolling']
    except Exception:
        share, med = .37, 4.6
    h = int(hashlib.md5(str(seed).encode()).hexdigest()[:8], 16) / 0xffffffff
    if h > share:
        return 0.0
    return med * (1 if h < share / 2 else -1)


def blockers(fixed):
    """Axis-aligned boxes (lo, hi) of solid static pieces big enough to block a lens."""
    los, his = [], []
    for k in ('cube', 'box', 'peak'):
        a = fixed.get(k)
        if a is None or not len(a): continue
        a = np.asarray(a)
        c = a[:, 0:3]; half = a[:, 3:6] / 2; R = np.stack([a[:, 6:9], a[:, 9:12], a[:, 12:15]], 2)
        ext = np.abs(R) @ half[:, :, None]; ext = ext[:, :, 0]
        keep = (a[:, 18] < .9) & (ext.max(1) > .6) & (c[:, 1] + ext[:, 1] > .5) & (ext.min(1) > .04)
        los.append(c[keep] - ext[keep]); his.append(c[keep] + ext[keep])
    if not los: return None
    return np.concatenate(los), np.concatenate(his)


def blocked(eye, tgt, B, clear=.3):
    """True if the lens sits inside a box or a box cuts the sight line (ignoring the last 0.6 units near the subject)."""
    if B is None: return False
    lo, hi = B
    e = np.asarray(eye, float); t = np.asarray(tgt, float); v = t - e; L = np.linalg.norm(v)
    if L < 1e-6: return False
    inside = np.all((e > lo - clear) & (e < hi + clear), 1)
    if inside.any(): return True
    inv = 1 / np.where(np.abs(v) < 1e-9, 1e-9, v)
    t1 = (lo - e) * inv; t2 = (hi - e) * inv
    tn = np.minimum(t1, t2).max(1); tf = np.maximum(t1, t2).min(1)
    hit = (tn <= tf) & (tf > 0) & (tn < 1 - .6 / L)
    thin = (hi - lo).min(1) < .3
    hit &= ~thin | (tn * L < 3.0)   # a thin pole only matters close to the lens
    return bool(hit.any())


def build(shot, dur, subject_fn, idx=0, B=None):
    """subject_fn(t) -> (center xyz, height H, facing yaw rad, other xyz or None). B = blockers for camera QA."""
    if shot.get('keys') or B is None or shot.get('qa') is False:
        return _build(shot, dur, subject_fn, idx)
    best = None
    for off in (0, 35, -35, 70, -70, 110, -110, 180):
        for zoom in (1.0, 1.35):
            s2 = dict(shot); s2['side'] = shot.get('side', KINDS.get(shot.get('kind', 'push'), KINDS['push'])[4]) + off
            if zoom != 1.0:
                q = shot.get('q', list(KINDS.get(shot.get('kind', 'push'), KINDS['push'])[:2])); s2['q'] = [q[0] * zoom, q[1] * zoom]
            f = _build(s2, dur, subject_fn, idx)
            bad = sum(blocked(*[f(t)[0][0], f(t)[0][1]], B) for t in np.linspace(dur * (.7 if shot.get('kind') == 'establish' else 0), dur, 7))
            if best is None or bad < best[0]: best = (bad, f, off, zoom)
            if bad == 0:
                if off or zoom != 1.0: print(f'camera QA: shot {idx} moved {off} deg, zoom {zoom}')
                return f
    print(f'camera QA: shot {idx} still blocked in {best[0]}/7 samples (side +{best[2]})')
    return best[1]


def _build(shot, dur, subject_fn, idx=0):
    if shot.get('keys'):
        rows = np.asarray(shot['keys'], float)
        f = PchipInterpolator(rows[:, 0], rows[:, 1:])
        return lambda t: _unpack(f(min(max(t, rows[0, 0]), rows[-1, 0])))
    kind = shot.get('kind', 'push')
    q0, q1, e0, e1, side, drift, f0, f1 = KINDS.get(kind, KINDS['push'])
    q0, q1 = shot.get('q', [q0, q1]); e0, e1 = shot.get('elev', [e0, e1])
    f0, f1 = shot.get('fov', [f0, f1]); side = shot.get('side', side); drift = shot.get('drift', drift)
    roll = shot.get('roll', 'auto'); roll = _roll_auto(str(idx) + kind) if roll == 'auto' else roll
    times = [t for t in np.arange(0, dur, .4) if t < dur - 1e-3] + [dur]
    rows = []
    face0 = None
    for t in times:
        u = t / max(dur, 1e-6)
        c, H, face, other = subject_fn(t)
        if face0 is None: face0 = face
        q = q0 + (q1 - q0) * u; el = radians(e0 + (e1 - e0) * u); fov = f0 + (f1 - f0) * u
        az = face0 + radians(side + drift * (u - .5))
        if kind == 'two' and other is not None:
            mx, mz = (c[0] + other[0]) / 2, (c[2] + other[2]) / 2
            line = atan2(other[0] - c[0], other[2] - c[2])
            sep = ((other[0] - c[0]) ** 2 + (other[2] - c[2]) ** 2) ** .5
            H = max(H, sep * 9 / 16 * 1.1)
            c = (mx, c[1], mz); az = line + radians(90 if side >= 0 else -90) + radians(drift * (u - .5))
        if kind == 'ots' and other is not None:
            back = atan2(c[0] - other[0], c[2] - other[2])
            ex = c[0] + sin(back) * 1.6 + cos(back) * .7; ez = c[2] + cos(back) * 1.6 - sin(back) * .7
            eye = (ex, c[1] + .9, ez); tgt = (other[0], other[1], other[2])
        else:
            D = H / (2 * q * tan(radians(fov) / 2))
            eye = (c[0] + D * cos(el) * sin(az), c[1] + D * sin(el), c[2] + D * cos(el) * cos(az))
            tgt = c
            if kind == 'establish':  # look ahead over the world early, settle on the subject
                k = 1 - u
                tgt = (c[0], c[1] + 5 * k, c[2] - 12 * k)
            eye = (eye[0], max(eye[1], .35), eye[2])
        bank = roll * sin(pi * u) if kind != 'establish' else roll * (1 - u)
        rows.append([t, *eye, *tgt, fov, bank])
    rows = np.asarray(rows, float)
    f = PchipInterpolator(rows[:, 0], rows[:, 1:])
    return lambda t: _unpack(f(min(max(t, 0), dur)))


def _unpack(k):
    return (k[0:3], k[3:6], float(k[6])), float(k[7])
