"""Merge the recipe materials of a level / vehicle GLB into a few shared ones and cut static geometry into chunks.
   WORLD : _MAT = (texture layer | 255 flat, roughness, metalness, flags: 1 indoor, 128.. emissive), _TINT = sRGB tint
   VEH   : _MAT = (kind, roughness, metalness, dirt), _TINT = sRGB colour        VGLASS : _MAT.x = kind
   usage: pack_glb.py level|vehicle IN OUT [chunk metres]"""
import sys, os, json, struct, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'blender'))
from glb import GLB
NAMES = 'amber asphalt bark brick carpet carpet_brown cast_iron cloth_woven concrete coral_knit corrugated fabric filth fleece fleece_mottle floor_planks floral_robe floral_scarf galvanised ice knit lino mud nylon organic paint_metal parquet pavers planks_blue planks_ceil planks_green planks_grey planks_teal plaster_clean plaster_old plaster_worn rooftile roughcast rubber_mat rusty shingle slush snow snow_packed stone_clad stripes_teal stucco_drag tablecloth tile_white twill upholstery velvet wallpaper wood_dark wood_light wood_varnish'.split()
LAY = {n: i for i, n in enumerate(NAMES)}; CT = {5126: np.float32, 5125: np.uint32, 5123: np.uint16, 5121: np.uint8}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)
METAL = {'galvanised', 'paint_metal', 'rusty', 'corrugated', 'cast_iron'}
def read(p):
    b = open(p, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]
    def acc(i): a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; o = v['byteOffset'] + a.get('byteOffset', 0); k = NC[a['type']]; q = np.frombuffer(B, CT[a['componentType']], a['count'] * k, o); return q.reshape(-1, k) if k > 1 else q
    img = lambda t: (lambda v: B[v['byteOffset']:v['byteOffset'] + v['byteLength']])(j['bufferViews'][j['images'][j['textures'][t]['source']]['bufferView']])
    return j, acc, img
hx = lambda h: [int(h[i:i + 2], 16) for i in (0, 2, 4)]; u8 = lambda v: int(np.clip(round(v * 255), 0, 255)); enc = lambda c: [u8(np.clip(v, 0, 1) ** (1 / 2.2)) for v in c]
def world(n, ind):
    p = n.split(':')
    if p[0] == 'M': r = float(p[3]) if len(p) > 3 and p[3] else 1.; return 'WORLD', (LAY[p[1]], u8(r), 255 if p[1] in METAL else 0, ind), hx(p[2]) if len(p) > 2 and p[2] else (255, 255, 255)
    if p[0] == 'P': e = float(p[4]) if len(p) > 4 else 0; return 'WORLD', (255, u8(float(p[2]) if len(p) > 2 else .6), u8(float(p[3]) if len(p) > 3 else 0), ind if not e else 128 + min(127, int(e * 16))), hx(p[1])
    if p[0] == 'LEAF': return 'LEAF', (255, 190, 0, ind), hx(p[1])
    return None
VK = {'PAINT': 1, 'PAINT2': 2, 'ORANGE': 2, 'YELLOW': 2, 'BLUEBAR': 2, 'BOXW': 2, 'SEAT': 4, 'SEAT2': 3, 'CARPET': 3, 'HEADLINER': 3, 'CREAM': 3, 'WOOD': 5, 'TYRE': 6, 'RUBBER': 6, 'LAMP_HEAD': 10, 'LAMP_TAIL': 11, 'LAMP_IND': 12, 'LAMP_REV': 13, 'BLUELAMP': 14, 'BEACON': 15, 'RADIO': 16, 'LAMPWARM': 17}
def veh(n, m, tex):
    if n in ('GLASS', 'GLASS_TINT', 'LENS'): return 'VGLASS', ({'GLASS': 0, 'GLASS_TINT': 1, 'LENS': 2}[n], 10, 0, 0), (255, 255, 255)
    q = m.get('pbrMetallicRoughness', {}); c = q.get('baseColorFactor', [1, 1, 1, 1])
    if tex or m.get('alphaMode') or n == 'GLASS_REAR' or n == 'CRACK' or c[3] < 1: return None
    return 'VEH', (VK.get(n, 0), u8(q.get('roughnessFactor', 1)), u8(q.get('metallicFactor', 1)), 0 if n in ('SEAT', 'SEAT2', 'CARPET', 'HEADLINER', 'CREAM', 'WOOD', 'VINYL', 'NEEDLE') else 128 if VK.get(n, 0) >= 10 else 230), enc(c[:3])
def main(kind, src, out, ch=16.):
    j, acc, img = read(src); g = GLB(); gm = {}; nm = {}
    def gmat(name, m=None):
        if name not in gm:
            k = {} if m is None else {a: b for a, b in m.items() if a != 'name'}; q = dict(k.get('pbrMetallicRoughness', {}))
            if 'baseColorTexture' in q: q['baseColorTexture'] = {'index': g.image(img(q['baseColorTexture']['index']))}
            if q: k['pbrMetallicRoughness'] = q
            gm[name] = g.material(name, **k)
        return gm[name]
    def pack(prims, ind, off=None):
        by = {}
        for p in prims:
            m = j['materials'][p['material']]; n = m['name']; r = world(n, ind) if kind == 'level' else veh(n, m, 'baseColorTexture' in m.get('pbrMetallicRoughness', {})); A = p['attributes']; P = acc(A['POSITION']); k = len(P); T = acc(p['indices']).astype(np.int64).reshape(-1, 3); key = r[0] if r else n
            if kind == 'vehicle' and n == 'PAINT' and os.path.basename(src) == 'audi.glb':   # trim on the cabin side of pillars, roof and window frames
                W = P + off; tc = W[T].mean(1); fn = np.cross(W[T[:, 1]] - W[T[:, 0]], W[T[:, 2]] - W[T[:, 0]]); fn /= np.linalg.norm(fn, axis=1, keepdims=True) + 1e-12; d = np.stack([-tc[:, 0], 1.12 - tc[:, 1], np.clip(tc[:, 2], -1.5, .35) - tc[:, 2]], 1); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; q = ((d * fn).sum(1) > .30) & (tc[:, 1] > .84) & (tc[:, 2] > -2.0) & (tc[:, 2] < 1.02)
                if q.any(): by.setdefault(key, []).append((P, acc(A['NORMAL']), acc(A['TEXCOORD_0']) if 'TEXCOORD_0' in A else np.zeros((k, 2)), acc(A['COLOR_0']), np.tile((3, 235, 0, 0), (k, 1)), np.tile([92, 92, 90, 255], (k, 1)), T[q], m)); T = T[~q]
            by.setdefault(key, []).append((P, acc(A['NORMAL']), acc(A['TEXCOORD_0']) if 'TEXCOORD_0' in A else np.zeros((k, 2)), acc(A['COLOR_0']), np.tile(r[1] if r else (0, 0, 0, 0), (k, 1)), np.tile([*(r[2] if r else (255, 255, 255)), 255], (k, 1)), T, m))
        res = []
        for key, L in by.items():
            o = np.cumsum([0] + [len(q[0]) for q in L]); c = [np.concatenate([q[i] for q in L]) for i in range(6)]; T = np.concatenate([q[6] + o[i] for i, q in enumerate(L)]); res.append((key, c, T, L[0][7], key in ('WORLD', 'VEH', 'VGLASS', 'LEAF')))
        return res
    def prim(key, c, T, m, merged):
        u, inv = np.unique(T, return_inverse=True); T = inv.reshape(-1, 3); c = [q[u] for q in c]; pr = g.prim(c[0], c[1], T, gmat(key, None if merged else m), uv=c[2], col=None)
        pr['attributes']['COLOR_0'] = g.acc(np.clip(c[3] * 255 + .5, 0, 255), 'VEC4', 5121, 34962, norm=True)
        if merged: pr['attributes']['_MAT'] = g.acc(c[4], 'VEC4', 5121, 34962); pr['attributes']['_TINT'] = g.acc(c[5], 'VEC4', 5121, 34962, norm=True)
        return pr
    par = {c: i for i, n in enumerate(j['nodes']) for c in n.get('children', [])}; new = {}; mm = {}; nd = 0
    def world_t(i):
        t = np.zeros(3)
        while i is not None: t = t + np.array(j['nodes'][i].get('translation', (0, 0, 0))); i = par.get(i)
        return t
    pick = os.environ.get('PICK'); drop = os.environ.get('DROP')   # one season's planting travels in its own file
    for i, n in enumerate(j['nodes']):
        if (pick and n['name'] != pick) or n['name'] == drop: nm[i] = None; continue
        k = {a: b for a, b in n.items() if a in ('translation', 'rotation', 'extras')}; ps = j['meshes'][n['mesh']]['primitives'] if 'mesh' in n else []; name = n['name']; ind = int(name.startswith('in_'))
        if kind == 'level' and (name in ('static', 'summer') or ind and ch) and ps:
            for key, c, T, m, mg in pack(ps, ind):
                q = c[0][T].mean(1); far = (np.abs(q[:, 0]) > 62) | (np.abs(q[:, 2]) > 44); cell = np.floor(q[:, [0, 2]] / np.where(far, 1e4, ch if not ind else 1e6)[:, None]).astype(int); cell = np.where(far[:, None], cell * 900 + 90, cell); _, inv = np.unique(cell, axis=0, return_inverse=True); inv = inv.reshape(-1)
                for z in range(inv.max() + 1): new.setdefault((name, *map(int, cell[inv == z][0])), []).append(prim(key, c, T[inv == z], m, mg)); nd += 1
            nm[i] = None; continue
        if ps:
            if n['mesh'] not in mm: mm[n['mesh']] = g.mesh(name, [prim(*r) for r in pack(ps, ind, world_t(i))]); nd += len(g.j['meshes'][-1]['primitives'])
            k['mesh'] = mm[n['mesh']]
        nm[i] = g.node(name, root=i not in par, **k)
    for c, p in par.items():
        if nm[c] is not None and nm[p] is not None: g.j['nodes'][nm[p]].setdefault('children', []).append(nm[c])
    for (n, a, b), pr in new.items(): g.node(f'{n}_{a}_{b}' if n in ('static', 'summer') else n, root=True, mesh=g.mesh(n, pr))
    g.save(out); print(os.path.basename(out), 'prims', nd, 'nodes', len(g.j['nodes']), os.path.getsize(out) // 1024, 'KB')
if __name__ == '__main__': main(sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 16.)
