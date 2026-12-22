"""Style profiles (how a channel FEELS) and theme packs (what a world IS), both pure data.
styles/<name>.json : captions, grade, faces, camera/pacing numbers  (measured from references)
themes/<name>.json : palette, light moods, decor rules, interior defaults, signs, creature archetypes
A job names one style; each world names one theme. Data merges: library default < theme < job/world spec."""
import os, json, copy
HERE = os.path.dirname(os.path.abspath(__file__))


def _load(kind, name):
    if not name: return {}
    p = os.path.join(HERE, kind, name + '.json')
    return json.load(open(p, encoding='utf8')) if os.path.exists(p) else {}


def style(name):
    base = _load('styles', 'default'); st = _load('styles', name)
    return merge(base, st)


def theme(name):
    return _load('themes', name)


def merge(a, b):
    out = copy.deepcopy(a)
    for k, v in (b or {}).items():
        out[k] = merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else copy.deepcopy(v)
    return out


def world_spec(spec):
    """Fill a world spec from its theme. Outdoor uses theme.outdoor, rooms use theme.rooms[kind] then theme.room."""
    th = theme(spec.get('theme'))
    if not th: return spec
    if spec.get('type', 'outdoor') == 'room':
        base = merge(th.get('room', {}), th.get('rooms', {}).get(spec.get('kind', ''), {}))
    else:
        base = th.get('outdoor', {})
    base = merge(base, {k: v for k, v in spec.items()})
    if 'palette' not in spec and 'palette' in th: base['palette'] = th['palette']
    return base


def moods():
    """Light moods contributed by every theme pack (theme.moods)."""
    out = {}
    d = os.path.join(HERE, 'themes')
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith('.json'): out.update(json.load(open(os.path.join(d, f))).get('moods', {}))
    return out


def theme_signs(job):
    out = {}
    for w in job.get('worlds', {}).values():
        out.update(theme(w.get('theme')).get('signs', {}))
    return out
