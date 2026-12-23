"""Job file -> scene(t) for the renderer.
job.json:
{ "title", "fps": 60, "speed": 1.0, "duration": s,
  "worlds": { name: {"type": "outdoor", layout, seed, palette, night, landmark, hero:{...}, mood}
                    | {"type": "room", kind, seed, w, d, h, wall, floor, night, mood} },
  "cast":   { name: character spec (kit/people.py) },
  "lines":  [ {"text": "...", "t": [a, b]} ]   (word times spread by length until a real alignment exists),
  "words":  [ [word, a, b], ... ]  (optional, aligned),
  "shots":  [ {"t": [a, b], "world", "kind", "subject", side, q, elev, fov, roll, drift, keys,
               "actors": {name: actor (act.py)}, "props": [...], "lights": [...], "fade": [in, out], "flash": [t...] } ] }
All times inside a shot (actions, props) are local to the shot start."""
import json, bisect, os
from functools import lru_cache
from math import sin, cos, pi, exp
import numpy as np
from engine import Batch
import world as W, light as L, camera as C, act as A
import style as S, tex as T
from kit import people, arch, nature, decor as DECOR


class Film:
    def __init__(self, job_path):
        self.dir = os.path.dirname(os.path.abspath(job_path))
        self.job = json.load(open(job_path, encoding='utf8'))
        j = self.job
        tp = os.path.join(self.dir, 'build', 'timing.json')
        self.timing = json.load(open(tp)) if os.path.exists(tp) else None
        spans = self.timing['lines'] if self.timing else [l['t'] for l in j.get('lines', [])]
        def tm(v):   # 3.2 | "L2" (line 2 starts) | "L2e+0.3" (0.3 s after line 2 ends)
            if not isinstance(v, str): return float(v)
            import re
            m = re.match(r'L(\d+)(e?)([+-][\d.]+)?$', v.replace(' ', ''))
            i, e, off = int(m.group(1)), m.group(2), float(m.group(3) or 0)
            if i >= len(spans): return (spans[-1][1] if spans else 0) + .6 + off
            return spans[i][1 if e else 0] + off
        self.tm = tm
        for sh in j['shots']:
            sh['t'] = [tm(sh['t'][0]), tm(sh['t'][1])]
        for k in range(len(j['shots']) - 1):   # shots butt together: no gaps, no overlaps
            j['shots'][k]['t'][1] = j['shots'][k + 1]['t'][0]
        self.shots = sorted(j['shots'], key=lambda s: s['t'][0])
        self.starts = [s['t'][0] for s in self.shots]
        self.duration = j.get('duration') or max(self.shots[-1]['t'][1], (self.timing or {}).get('duration', 0) + .3)
        self.cast = j.get('cast', {})
        for i, (k, v) in enumerate(self.cast.items()):
            v.setdefault('seed', i * 1.7)
        self.style = S.merge(S.style(j.get('style')), j.get('style_override', {}))
        j.setdefault('signs', {}); j['signs'] = {**S.theme_signs(j), **j['signs']}
        self.layers = T.build(j, self.style)   # fills engine.LAYERS before any world is built
        cap = self.style['captions']
        self.look = dict(cy=cap['y'], caption=cap, **self.style['grade'])
        self.look.update(self.style.get('look', {}))   # engine look block of the style profile (AO, particles, rim, reflection...)
        self.words = (self.timing or {}).get('words') or j.get('words') or self._spread(j.get('lines', []))
        self.chunks = self._chunk(self.words, cap)
        self.wts = [w[1] for w in self.chunks]
        self._cams = {}

    @staticmethod
    def _spread(lines):
        out = []
        for ln in lines:
            ws = ln['text'].split(); a, b = ln['t']
            if not ws: continue
            wt = [len(w) + 2 for w in ws]; tot = sum(wt); t = a
            for w, n in zip(ws, wt):
                dt = (b - a) * n / tot; out.append([w, t, t + dt * .95]); t += dt
        return out

    @lru_cache(None)
    def world(self, name):
        spec = dict(self.job['worlds'][name])
        if spec.get('type', 'outdoor') == 'room':
            fixed, an = W.interior(spec)
        else:
            fixed, an = W.compose(spec)
        return fixed, an

    @lru_cache(None)
    def blockers(self, name):
        return C.blockers(self.world(name)[0])

    @staticmethod
    def _chunk(words, cap):
        """Group aligned words into caption chunks by the style: n words, break after . , ! ?; case; auto highlight."""
        n = max(1, int(cap.get('words', 1))); out = []; cur = []
        def flush():
            if not cur: return
            ws = [w[0] for w in cur]
            if cap.get('case') == 'upper': ws = [w.upper() for w in ws]
            elif cap.get('case') == 'lower': ws = [w.lower() for w in ws]
            if cap.get('highlight_auto') and len(ws) > 1 or (cap.get('highlight_auto') and len(ws[0].strip('.,!?')) > 6):
                k = max(range(len(ws)), key=lambda i: len(ws[i].strip('.,!?*')))
                if not any(w.startswith('*') for w in ws): ws[k] = '*' + ws[k].strip('*') + '*'
            out.append([' '.join(ws), cur[0][1], cur[-1][2]]); cur.clear()
        for w in words:
            if cur and w[1] - cur[-1][2] > .6: flush()
            cur.append(w)
            if len(cur) >= n or w[0].rstrip('*')[-1:] in '.!?' or (n > 3 and w[0].rstrip('*')[-1:] == ','): flush()
        flush()
        return out

    def word(self, s):
        i = bisect.bisect_right(self.wts, s) - 1
        if i < 0: return '', 0
        w, a, b = self.chunks[i]
        nxt = self.chunks[i + 1][1] if i + 1 < len(self.chunks) else b + .25
        if s > max(b + .25, min(nxt, b + .6)): return '', 0
        if not self.style['captions'].get('pop', True): return w, 1.0
        return w, float(np.interp((s - a) * 60, [0, 1, 2, 3, 4, 5, 6, 7], [.52, 1.09, 1.19, 1.03, .945, .986, 1.015, 1.]))

    def _subject(self, shot, an):
        subj = shot.get('subject')
        actors = shot.get('actors', {})
        def height(name):
            return 2.5 * self.cast.get(name, {}).get('height', 1.0)
        def fn(t):
            names = subj if isinstance(subj, list) else [subj]
            pts = []
            for n in names:
                if n in actors:
                    p = A.pose_at(actors[n], t, an); hgt = height(n)
                    if shot.get('kind') in ('close', 'insert'):
                        pts.append(((p['x'], p['y'] + 2.17 * hgt / 2.5, p['z']), 1.15 * hgt / 2.5, p['yaw']))
                    else:
                        pts.append(((p['x'], p['y'] + hgt * .52, p['z']), hgt * 1.05, p['yaw']))
                elif n is not None:
                    x, y, z = A.where(n, an)
                    pts.append(((x, y + shot.get('subject_y', 1.5), z), shot.get('subject_h', 3.0), shot.get('subject_yaw', 0) * pi / 180))
            if not pts:
                pts = [((0, 1.3, 4.5), 2.6, 0)]
            c, H, f = pts[0]
            other = pts[1][0] if len(pts) > 1 else None
            if other is None and shot.get('other') in actors:
                po = A.pose_at(actors[shot['other']], t, an); other = (po['x'], po['y'] + 2.17, po['z'])
            if 'face' in shot: f = shot['face'] * pi / 180
            return c, H, f, other
        return fn

    def scene(self, s):
        s = min(max(s, 0), self.duration - 1e-4)
        i = max(0, bisect.bisect_right(self.starts, s) - 1)
        shot = self.shots[i]; t = s - shot['t'][0]; dur = shot['t'][1] - shot['t'][0]
        fixed, an = self.world(shot['world'])
        wspec = S.world_spec(self.job['worlds'][shot['world']])   # theme fills mood, night, lights
        if i not in self._cams:
            self._cams[i] = C.build(shot, dur, self._subject(shot, an), i, self.blockers(shot['world']))
        cam, bank = self._cams[i](t)
        night = wspec.get('night', True)
        lights = [dict(at=A.where(l['at'], an), color=l.get('color', [2.0, 1.3, .6])) for l in shot.get('lights', wspec.get('lights', []))]
        style = L.mood(shot.get('mood', wspec.get('mood', 'night' if night else 'day')), lights)
        style['bank'] = bank
        style['indoor'] = wspec.get('type', 'outdoor') == 'room'
        # particle systems, all data: mood (theme moods), world spec / theme, shot, plus sources the kit placed (chimneys, candles)
        style['particles'] = list(style.get('particles', [])) + list(wspec.get('particles', [])) + list(shot.get('particles', [])) + list(an.get('_spots', []))
        style['particles'] = [dict(q, at=list(A.where(q['at'], an))) if 'at' in q and isinstance(q['at'], (str, dict)) else q for q in style['particles']]
        d = Batch()
        for name, actor in shot.get('actors', {}).items():
            spec = self.cast.get(name, {})
            if spec.get('archetype'):   # creature/costume archetype from a theme pack, then the cast's own keys
                th = S.theme(spec['archetype'].split(':')[0]).get('creatures', {}).get(spec['archetype'].split(':')[1], {})
                spec = S.merge(th, {k: v for k, v in spec.items() if k != 'archetype'})
            if actor.get('wear'):   # costume change for this shot (pyjamas, raincoat...)
                spec = {**spec, **actor['wear']}
            with d.flag(1):   # character: rim light + outline mask
                people.person(d, spec, A.pose_at(actor, t, an), s)
        for pr in shot.get('props', []):
            self._prop(d, pr, t, an, night)
        fade, flash = 1.0, 0.0
        fi, fo = shot.get('fade', [0, 0])
        if fi: fade = min(fade, min(1, t / fi))
        if fo: fade = min(fade, min(1, (dur - t) / fo))
        for m in shot.get('flash', []):
            flash += .3 * exp(-((t - m) / .06) ** 2)
        w, g = self.word(s) if self.job.get('captions', True) else ('', 0)
        return fixed, d.freeze(), cam, style, s, w, g, fade, flash

    def _prop(self, d, pr, t, an, night):
        x, y, z = A.where(pr['at'], an)
        mv = pr.get('move')
        if mv:
            a, b = mv['t']; u = A.ease((t - a) / max(1e-6, b - a))
            tx, ty, tz = A.where(mv['to'], an); x, y, z = x + (tx - x) * u, y + (ty - y) * u, z + (tz - z) * u
        fl = pr.get('float')
        if fl:
            a, b = fl['t']; u = A.ease((t - a) / max(1e-6, b - a)); y += fl.get('dy', 3) * u + .1 * sin(3 * t) * u
        on = 1.0
        if 'on' in pr:  # [[t, level], ...]
            ks = pr['on']; on = float(np.interp(t, [k[0] for k in ks], [k[1] for k in ks]))
        flick = pr.get('flicker')
        if flick:
            on *= .6 + .4 * abs(sin(t * 23) * sin(t * 7.3))
        k = pr['kit']; import random
        R = random.Random(pr.get('seed', 3))
        yaw = pr.get('yaw', 0) * pi / 180
        if k in DECOR.PARTS: DECOR.place(d, k, x, z, R, night, y=y, **{kk: vv for kk, vv in pr.items() if kk in ('s', 'w', 'text', 'n')})
        elif k == 'sign': d.decal(x, y, z, pr.get('w', 2), pr.get('h', pr.get('w', 2) * .5), 'sign:' + pr['name'], pr.get('color', 'ffffff'), pr.get('glow', 1.2) * on, yaw=yaw)
        elif k == 'lights': DECOR.string_lights(d, x, z, *pr['to'], y, R, night, sag=pr.get('sag', .35))
        elif k == 'lamp': arch.lamp(d, x, z, night, on)
        elif k == 'house':
            with d.pose(0, y, 0): arch.house(d, x, z, R, W.palette(pr.get('palette', 'storybook'), night), night, yaw, spec=pr.get('spec'))
        elif k == 'car': arch.car(d, x, z, yaw, pr.get('color', 'd23b3b'), night)
        elif k == 'tree': nature.tree(d, x, z, pr.get('h', 6), W.palette(pr.get('palette', 'storybook'), night), pr.get('kind', 'round'), y)
        elif k == 'orb': d.ball(x, y, z, pr.get('s', .5), pr.get('s', .5), pr.get('s', .5), pr.get('color', 'ffe7a0'), 2.5 * on)
        elif k == 'block': d.q(x, y, z, *pr.get('size', [1, 1, 1]), pr.get('color', 'cccccc'), pr.get('glow', 0) * on, yaw=yaw)
        elif k == 'door':
            with d.pose(x, y, z, yaw):
                d.q(0, 1.05, 0, 1.0, 2.1, .1, pr.get('color', '7a4025'), -1)
        elif k == 'pumpkin': arch.pumpkin(d, x, z, pr.get('s', .6), y, on, yaw)
        elif k == 'tag':   # price tag: card, string hole, red price bars
            with d.pose(x, y, z, yaw):
                d.q(0, 0, 0, .5, .3, .02, 'f6edd6'); d.ball(-.18, 0, .012, .05, .05, .01, '333333')
                d.q(.06, .05, .012, .26, .06, .005, 'd41a1a', .4); d.q(.06, -.06, .012, .2, .05, .005, 'd41a1a', .4)
        elif k == 'letter': d.q(x, y, z, .5, .02, .35, 'f6edd6', 0, yaw=yaw)
        elif k == 'footprints':
            for n in range(pr.get('n', 8)):
                if t > n * pr.get('every', .3): d.q(x + (n % 2) * .3, .03, z + n * .6, .2, .02, .35, pr.get('color', '2b1d14'))
