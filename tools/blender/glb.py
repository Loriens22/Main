"""Minimal GLB writer / helpers (skins, morph targets, textures) so exported data is exactly what the runtime expects."""
import json, struct, numpy as np
class GLB:
    def __init__(s): s.b = bytearray(); s.j = dict(asset={'version': '2.0', 'generator': 'lelya-gosha pipeline'}, buffers=[], bufferViews=[], accessors=[], meshes=[], nodes=[], materials=[], images=[], textures=[], samplers=[{'magFilter': 9729, 'minFilter': 9987}], scenes=[{'nodes': []}], scene=0); s.mats = {}
    def view(s, data, target=None):
        while len(s.b) % 4: s.b.append(0)
        v = {'buffer': 0, 'byteOffset': len(s.b), 'byteLength': len(data)}
        if target: v['target'] = target
        s.b += data; s.j['bufferViews'].append(v); return len(s.j['bufferViews']) - 1
    def acc(s, a, typ, ct, target=None, mm=False, norm=False):
        a = np.ascontiguousarray(a, {5126: np.float32, 5125: np.uint32, 5123: np.uint16, 5121: np.uint8, 5120: np.int8, 5122: np.int16}[ct]); d = {'bufferView': s.view(a.tobytes(), target), 'componentType': ct, 'count': len(a) if typ != 'SCALAR' else a.size, 'type': typ}
        if norm: d['normalized'] = True
        if mm: d['min'] = a.min(0).tolist(); d['max'] = a.max(0).tolist()
        s.j['accessors'].append(d); return len(s.j['accessors']) - 1
    def image(s, data, mime='image/png'):
        s.j['images'].append({'bufferView': s.view(data), 'mimeType': mime}); s.j['textures'].append({'source': len(s.j['images']) - 1, 'sampler': 0}); return len(s.j['textures']) - 1
    def material(s, name, **k):
        if name not in s.mats: s.j['materials'].append({'name': name, **k}); s.mats[name] = len(s.j['materials']) - 1
        return s.mats[name]
    def prim(s, pos, nor, idx, mat, uv=None, uv2=None, col=None, jo=None, we=None, morphs=None):
        A = {'POSITION': s.acc(pos, 'VEC3', 5126, 34962, True), 'NORMAL': s.acc(nor, 'VEC3', 5126, 34962)}
        if uv is not None: A['TEXCOORD_0'] = s.acc(uv, 'VEC2', 5126, 34962)
        if uv2 is not None: A['TEXCOORD_1'] = s.acc(uv2, 'VEC2', 5126, 34962)
        if col is not None: A['COLOR_0'] = s.acc(col, 'VEC4', 5126, 34962)
        if jo is not None: A['JOINTS_0'] = s.acc(jo, 'VEC4', 5121, 34962); A['WEIGHTS_0'] = s.acc(we, 'VEC4', 5126, 34962)
        p = {'attributes': A, 'indices': s.acc(np.asarray(idx).reshape(-1), 'SCALAR', 5125, 34963), 'material': mat}
        if morphs: p['targets'] = [{'POSITION': s.acc(m, 'VEC3', 5126, 34962, True), 'NORMAL': s.acc(n, 'VEC3', 5126, 34962)} for m, n in morphs]
        return p
    def mesh(s, name, prims, tnames=None):
        m = {'name': name, 'primitives': prims}
        if tnames: m['extras'] = {'targetNames': tnames}; m['weights'] = [0] * len(tnames)
        s.j['meshes'].append(m); return len(s.j['meshes']) - 1
    def node(s, name, root=False, **k):
        s.j['nodes'].append({'name': name, **k}); i = len(s.j['nodes']) - 1
        if root: s.j['scenes'][0]['nodes'].append(i)
        return i
    def save(s, p):
        while len(s.b) % 4: s.b.append(0)
        j = {k: v for k, v in s.j.items() if v != []}; j['buffers'] = [{'byteLength': len(s.b)}]; t = json.dumps(j, ensure_ascii=False).encode()
        t += b' ' * (-len(t) % 4); open(p, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(t) + len(s.b)) + struct.pack('<II', len(t), 0x4E4F534A) + t + struct.pack('<II', len(s.b), 0x004E4942) + bytes(s.b))
def normals(P, T):
    n = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); N = np.zeros_like(P)
    for k in range(3): np.add.at(N, T[:, k], n)
    return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
def split_uv(T, TT, UV):
    """unique (vertex, uv) corners -> vertex remap, uv, tris"""
    k = np.stack([T.reshape(-1), TT.reshape(-1)], 1); u, inv = np.unique(k, axis=0, return_inverse=True); return u[:, 0], UV[u[:, 1]], inv.reshape(-1, 3)
