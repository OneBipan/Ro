"""CC0 3D models (KayKit Bits: Halloween, Furniture, City Builder) loaded from glTF into flat triangle arrays
(position, normal, colour sampled from the pack's gradient atlas). Cached as .npz. Named 'pack/model', e.g.
'halloween/pumpkin_orange_jackolantern', 'furniture/couch_pillows', 'city/car_taxi'.
Fetched at build time by fetch_assets.sh (git clone of the KayKit repos); credits in assets/CREDITS.md.
Scale: KayKit units are metres-ish; our adult is 2.5 units tall, so SCALE converts (tuned per pack)."""
import os, json, base64
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACKS = {'halloween': 'kk_halloween/addons/kaykit_halloween_bits/Assets/gltf',
         'furniture': 'kk_furniture/addons/kaykit_furniture_bits/Assets/gltf',
         'city': 'kk_city/addons/kaykit_city_builder_bits/Assets/gltf'}
SCALE = {'halloween': 1.0, 'furniture': 1.07, 'city': 6.8}   # adult = 2.5 units ~ 1.75 m
_CACHE = {}
CT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}


def path(name):
    pack, m = name.split('/', 1)
    return os.path.join(HERE, 'assets', PACKS[pack], m + '.gltf'), pack


def available(name):
    try: return os.path.exists(path(name)[0])
    except Exception: return False


def _acc(g, bufs, i):
    a = g['accessors'][i]; bv = g['bufferViews'][a['bufferView']]
    b = bufs[bv['buffer']]; off = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    n = NC[a['type']]; dt = np.dtype(CT[a['componentType']])
    stride = bv.get('byteStride', 0) or n * dt.itemsize
    raw = np.frombuffer(b, np.uint8, count=stride * (a['count'] - 1) + n * dt.itemsize, offset=off)
    arr = np.lib.stride_tricks.as_strided(raw.view(dt) if stride == n * dt.itemsize else np.frombuffer(b, dt, count=1, offset=off), shape=(a['count'], n), strides=(stride, dt.itemsize)) if stride != n * dt.itemsize else raw.view(dt).reshape(a['count'], n)
    return np.array(arr, 'f')


def _mat(node):
    from math import cos, sin
    M = np.eye(4)
    if 'matrix' in node: return np.array(node['matrix'], 'f').reshape(4, 4).T
    if 'scale' in node: M = M @ np.diag([*node['scale'], 1])
    if 'rotation' in node:
        x, y, z, w = node['rotation']
        R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
        R4 = np.eye(4); R4[:3, :3] = R; M = R4 @ M
    if 'translation' in node:
        T = np.eye(4); T[:3, 3] = node['translation']; M = T @ M
    return M


def load(name):
    """-> float32 array (N*3 vertices, 9): position xyz, normal xyz, colour rgb. Base at y=0, centred in x/z."""
    if name in _CACHE: return _CACHE[name]
    p, pack = path(name); d = os.path.dirname(p)
    cache = p[:-5] + '.npz'
    if os.path.exists(cache):
        _CACHE[name] = np.load(cache)['v']; return _CACHE[name]
    g = json.load(open(p))
    bufs = [base64.b64decode(b['uri'].split(',')[1]) if b['uri'].startswith('data:') else open(os.path.join(d, b['uri']), 'rb').read() for b in g['buffers']]
    imgs = [np.asarray(Image.open(os.path.join(d, im['uri'])).convert('RGB'), 'f') / 255. for im in g.get('images', [])]
    rows = []
    def walk(ni, parent):
        node = g['nodes'][ni]; M = parent @ _mat(node)
        if 'mesh' in node:
            for prim in g['meshes'][node['mesh']]['primitives']:
                at = prim['attributes']; P = _acc(g, bufs, at['POSITION']); N = _acc(g, bufs, at['NORMAL']) if 'NORMAL' in at else np.zeros_like(P)
                idx = _acc(g, bufs, prim['indices']).astype(int).ravel() if 'indices' in prim else np.arange(len(P))
                col = np.ones((len(P), 3), 'f')
                mat = g['materials'][prim['material']] if 'material' in prim else {}
                pbr = mat.get('pbrMetallicRoughness', {})
                if 'baseColorTexture' in pbr and 'TEXCOORD_0' in at and imgs:
                    tex = imgs[g['textures'][pbr['baseColorTexture']['index']]['source']]
                    uv = _acc(g, bufs, at['TEXCOORD_0']); h, w = tex.shape[:2]
                    col = tex[np.clip((uv[:, 1] % 1) * h, 0, h - 1).astype(int), np.clip((uv[:, 0] % 1) * w, 0, w - 1).astype(int)]
                elif 'baseColorFactor' in pbr:
                    col[:] = pbr['baseColorFactor'][:3]
                Ph = np.c_[P, np.ones(len(P))] @ M.T; Nn = N @ M[:3, :3].T
                Nn /= np.linalg.norm(Nn, axis=1, keepdims=True) + 1e-9
                rows.append(np.c_[Ph[idx, :3], Nn[idx], col[idx]])
        for c in node.get('children', []): walk(c, M)
    for ni in g['scenes'][g.get('scene', 0)]['nodes']: walk(ni, np.eye(4))
    v = np.concatenate(rows).astype('f')
    lo, hi = v[:, :3].min(0), v[:, :3].max(0)
    v[:, 0] -= (lo[0] + hi[0]) / 2; v[:, 2] -= (lo[2] + hi[2]) / 2; v[:, 1] -= lo[1]
    v[:, :3] *= SCALE[pack]
    try: np.savez_compressed(cache, v=v)
    except OSError: pass
    _CACHE[name] = v
    return v


def size(name):
    v = load(name); return v[:, :3].max(0) - v[:, :3].min(0)
