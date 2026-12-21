"""Hard-surface kit: 2D profiles (shapely) -> exact booleans (manifold) -> welded, shaded, AO-baked GLB assemblies.
Frame: metres, Y up, +Z forward, +X = the vehicle's left."""
import math, numpy as np
from scipy import sparse
from scipy.interpolate import PchipInterpolator
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box as sbox
from shapely.ops import unary_union
from shapely import affinity
from manifold3d import Manifold, CrossSection, Mesh, OpType
from glb import GLB
A_ = np.array
sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def rot(ax, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); x, y, z = A_(ax, float) / np.linalg.norm(ax); return A_([[c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s], [y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s], [z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c)]])
# ---------------------------------------------------------------- 2D
def rnd(p, r, inner=True):
    if not r: return p
    q = p.buffer(-r, quad_segs=6).buffer(r, quad_segs=6)
    return q.buffer(r, quad_segs=6).buffer(-r, quad_segs=6) if inner else q
def rrect(w, h, r=0., cx=0., cy=0.): return rnd(sbox(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), min(r, w / 2.02, h / 2.02), False)
def poly(pts, r=0.): return rnd(Polygon(pts).buffer(0), r)
def circ(r, cx=0., cy=0., n=12): return Point(cx, cy).buffer(r, quad_segs=n)
def ring(p, a, b=0.): return p.buffer(a, quad_segs=6).difference(p.buffer(b, quad_segs=6))
def stroke(pts, w, cap=2, join=1): return LineString(pts).buffer(w / 2, cap_style=cap, join_style=join, quad_segs=5)
def curve(pts, n=10):
    """Catmull-Rom through points (centripetal); returns a dense polyline"""
    P = A_(pts, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1:i + 3]; t0 = 0.; t1 = t0 + np.linalg.norm(p1 - p0) ** .5 + 1e-9; t2 = t1 + np.linalg.norm(p2 - p1) ** .5 + 1e-9; t3 = t2 + np.linalg.norm(p3 - p2) ** .5 + 1e-9
        for t in np.linspace(t1, t2, n, endpoint=False): a1 = (t1 - t) / (t1 - t0) * p0 + (t - t0) / (t1 - t0) * p1; a2 = (t2 - t) / (t2 - t1) * p1 + (t - t1) / (t2 - t1) * p2; a3 = (t3 - t) / (t3 - t2) * p2 + (t - t2) / (t3 - t2) * p3; b1 = (t2 - t) / (t2 - t0) * a1 + (t - t0) / (t2 - t0) * a2; b2 = (t3 - t) / (t3 - t1) * a2 + (t - t1) / (t3 - t1) * a3; out.append((t2 - t) / (t2 - t1) * b1 + (t - t1) / (t2 - t1) * b2)
    return [tuple(q) for q in out] + [tuple(P[-2])]
# ---------------------------------------------------------------- 3D solids
def cs(p):
    ps = p.geoms if hasattr(p, 'geoms') else [p]; c = []
    for q in ps:
        if q.geom_type != 'Polygon' or q.area < 1e-9: continue
        c.append(np.asarray(q.exterior.coords)[:-1][::1 if q.exterior.is_ccw else -1]); c += [np.asarray(h.coords)[:-1][::-1 if h.is_ccw else 1] for h in q.interiors]
    return CrossSection([np.asarray(k, np.float64) for k in c])
def M3(m, t=(0, 0, 0)): return np.hstack([np.asarray(m, float), np.reshape(t, (3, 1)).astype(float)])
def ext(p, d, tw=0, scale=(1, 1)): return cs(p).extrude(d, 0, tw, scale)
def pX(p, x0, x1): return _ori(ext(p, x1 - x0), 'x', x0)   # p in (z, y)
def pY(p, y0, y1): return _ori(ext(p, y1 - y0), 'y', y0)   # p in (x, z)
def pZ(p, z0, z1): return ext(p, z1 - z0).translate((0, 0, z0))   # p in (x, y)
def _ori(m, ax, o):
    if ax == 'x': return m.transform(M3([[0, 0, 1], [0, 1, 0], [1, 0, 0]])).translate((o, 0, 0))   # (z, y, x)  mirrored handedness handled by manifold
    return m.transform(M3([[1, 0, 0], [0, 0, 1], [0, 1, 0]])).translate((0, o, 0))   # (x, z) -> y
def cbox(w, h, d, c=(0, 0, 0)): return Manifold.cube((w, h, d), True).translate(c)
def rbox(w, h, d, r=.01, c=(0, 0, 0), n=3):
    """box with rounded edges (hull of eight spheres)"""
    r = min(r, w / 2.01, h / 2.01, d / 2.01); s = Manifold.sphere(r, 4 * n); return Manifold.batch_hull([s.translate((x * (w / 2 - r), y * (h / 2 - r), z * (d / 2 - r))) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]).translate(c)
def cyl(r, h, ax='y', c=(0, 0, 0), n=32, r2=None):
    m = Manifold.cylinder(h, r, r if r2 is None else r2, n, True)
    if ax == 'y': m = m.rotate((-90, 0, 0))
    elif ax == 'x': m = m.rotate((0, 90, 0))
    return m.translate(c)
def lathe(prof, ax='y', n=48, c=(0, 0, 0), deg=360.):
    """prof: closed polygon [(radius, height)]"""
    p = Polygon(prof).buffer(0) if not hasattr(prof, 'exterior') else prof; m = cs(p).revolve(int(n), deg)   # revolves around z after mapping y -> z
    if ax == 'y': m = m.rotate((-90, 0, 0))
    elif ax == 'x': m = m.rotate((0, 90, 0))
    return m.translate(c)
def union(ms): return Manifold.batch_boolean([m for m in ms if m is not None and not m.is_empty()], OpType.Add)
def man(P, T): m = Manifold(Mesh(np.asarray(P, np.float32), np.asarray(T, np.uint32))); return m
def pt(m):
    if isinstance(m, tuple): return m
    k = m.to_mesh(); return np.asarray(k.vert_properties)[:, :3].astype(float), np.asarray(k.tri_verts).astype(int)
# ---------------------------------------------------------------- plain meshes (open or closed)
def frames(C, up=None):
    C = A_(C, float); t = np.gradient(C, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-12; u = A_(up if up is not None else (0, 1, 0) if abs(t[0][1]) < .9 else (1, 0, 0), float); X = []; Y = []
    for k in range(len(C)): x = np.cross(u, t[k]); x /= np.linalg.norm(x) + 1e-12; y = np.cross(t[k], x); X.append(x); Y.append(y); u = y
    return t, A_(X), A_(Y)
def tube(C, r, n=8, closed=False, caps=True, up=None, sec=None):
    """sweep a circle (or a 2D section [(x,y)]) along a polyline"""
    C = A_(C, float); m = len(C)
    if closed: C2 = np.vstack([C[-1], C, C[0]]); t, X, Y = frames(C2, up); X, Y = X[1:-1], Y[1:-1]
    else: t, X, Y = frames(C, up)
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); S = np.stack([np.cos(a), np.sin(a)], 1) if sec is None else A_(sec, float); n = len(S); R = np.broadcast_to(np.asarray(r, float), (m,)) if np.ndim(r) < 2 else r
    P = (C[:, None] + X[:, None] * (S[None, :, :1] * R[:, None, None]) + Y[:, None] * (S[None, :, 1:] * R[:, None, None])).reshape(-1, 3); k = m if closed else m - 1; i, j = np.meshgrid(np.arange(k), np.arange(n), indexing='ij'); a_ = (i * n + j).ravel(); b_ = (i * n + (j + 1) % n).ravel(); c_ = (((i + 1) % m) * n + j).ravel(); d_ = (((i + 1) % m) * n + (j + 1) % n).ravel(); T = np.concatenate([np.stack([a_, b_, d_], 1), np.stack([a_, d_, c_], 1)])
    if caps and not closed:
        P = np.vstack([P, C[0], C[-1]]); q = np.arange(n); T = np.vstack([T, np.stack([np.full(n, m * n), (q + 1) % n, q], 1), np.stack([np.full(n, m * n + 1), (m - 1) * n + q, (m - 1) * n + (q + 1) % n], 1)])
    return P, T
def torus(R, r, ax='y', c=(0, 0, 0), n=48, m=10, sy=1.):
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); C = np.stack([np.cos(a) * R, np.zeros(n), np.sin(a) * R], 1); P, T = tube(C, r, m, True, up=(0, 1, 0)); P[:, 1] *= sy
    if ax == 'z': P = P @ rot((1, 0, 0), 90).T
    if ax == 'x': P = P @ rot((0, 0, 1), 90).T
    return P + A_(c), T
def grid(X):   # X: (a, b, 3) array of points -> open surface
    a, b = X.shape[:2]; i, j = np.meshgrid(np.arange(a - 1), np.arange(b - 1), indexing='ij'); q = (i * b + j).ravel(); return X.reshape(-1, 3), np.concatenate([np.stack([q, q + b, q + b + 1], 1), np.stack([q, q + b + 1, q + 1], 1)])
def xf(m, R=None, t=(0, 0, 0), s=1.):
    P, T = pt(m); P = P * s
    if R is not None: P = P @ np.asarray(R).T
    return P + A_(t, float), (T[:, ::-1] if (R is not None and np.linalg.det(R) < 0) != (np.prod(np.broadcast_to(s, 3)) < 0) else T)
def mirx(m): P, T = pt(m); return P * [-1, 1, 1], T[:, ::-1]
def cat(ms):
    P = []; T = []; o = 0
    for m in ms: p, t = pt(m); P.append(p); T.append(t + o); o += len(p)
    return np.concatenate(P), np.concatenate(T)
def subsurf(P, F, lv=2, crease=None):
    """Blender subdivision surface for soft forms (seats, cushions, snow, organic props)"""
    import bpy; me = bpy.data.meshes.new('t'); me.from_pydata([tuple(p) for p in P], [], [tuple(int(k) for k in f) for f in F]); o = bpy.data.objects.new('t', me); bpy.context.collection.objects.link(o); m = o.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = lv; dg = bpy.context.evaluated_depsgraph_get(); ev = o.evaluated_get(dg); q = ev.to_mesh(); q.calc_loop_triangles(); V = np.empty(len(q.vertices) * 3); q.vertices.foreach_get('co', V); T = np.empty(len(q.loop_triangles) * 3, int); q.loop_triangles.foreach_get('vertices', T); bpy.data.objects.remove(o); return V.reshape(-1, 3), T.reshape(-1, 3)
def bevel(m, w=.004, seg=2, ang=30):
    """Blender bevel on the sharp edges of a solid (merges coplanar triangles first)"""
    import bpy, bmesh; P, T = pt(m); me = bpy.data.meshes.new('t'); me.from_pydata(P.tolist(), [], T.tolist()); b = bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-5); bmesh.ops.dissolve_limit(b, angle_limit=math.radians(1.), verts=b.verts, edges=b.edges); b.to_mesh(me); b.free(); o = bpy.data.objects.new('t', me); bpy.context.collection.objects.link(o); k = o.modifiers.new('b', 'BEVEL'); k.width = w; k.segments = seg; k.limit_method = 'ANGLE'; k.angle_limit = math.radians(ang); k.use_clamp_overlap = True; k.harden_normals = False
    dg = bpy.context.evaluated_depsgraph_get(); q = o.evaluated_get(dg).to_mesh(); q.calc_loop_triangles(); V = np.empty(len(q.vertices) * 3); q.vertices.foreach_get('co', V); T = np.empty(len(q.loop_triangles) * 3, int); q.loop_triangles.foreach_get('vertices', T); bpy.data.objects.remove(o); return V.reshape(-1, 3), T.reshape(-1, 3)
# ---------------------------------------------------------------- shading
def corner_normals(P, T, ang=32.):
    fn = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); ar = np.linalg.norm(fn, axis=1); un = fn / (ar[:, None] + 1e-20); k = np.round(P / 2e-5).astype(np.int64); _, wv = np.unique(k, axis=0, return_inverse=True); v = wv.reshape(-1)[T].ravel(); f = np.repeat(np.arange(len(T)), 3)
    e1 = P[np.roll(T, -1, 1)] - P[T]; e2 = P[np.roll(T, 1, 1)] - P[T]; an = np.arccos(np.clip((e1 * e2).sum(2) / (np.linalg.norm(e1, axis=2) * np.linalg.norm(e2, axis=2) + 1e-20), -1, 1)).ravel()
    o = np.argsort(v, kind='stable'); v, f2, an2 = v[o], f[o], an[o]; st = np.r_[0, np.nonzero(np.diff(v))[0] + 1]; ct = np.diff(np.r_[st, len(v)]); out = np.zeros((len(v), 3)); c = math.cos(math.radians(ang)); W = np.sqrt(ar)[f2] * an2 + 1e-12
    for n in np.unique(ct):
        s = st[ct == n]
        for ch in np.array_split(s, max(1, len(s) * n * n // 2000000 + 1)):
            i = ch[:, None] + np.arange(n)[None]; U = un[f2[i]]; d = np.einsum('aik,ajk->aij', U, U) >= c; out[i] = np.einsum('aij,aj,ajk->aik', d.astype(float), W[i], U)
    out /= np.linalg.norm(out, axis=1, keepdims=True) + 1e-20; N = np.empty_like(out); N[o] = out; return N.reshape(-1, 3, 3), un
class Asm:
    """named nodes, each holding material batches"""
    lift = .003
    def __init__(s): s.nodes = {}; s.order = []; s.mats = {}; s.imgs = {}
    def node(s, n, pivot=(0, 0, 0), parent=None, rot=None, extras=None):
        if n not in s.nodes: s.nodes[n] = dict(p=A_(pivot, float), par=parent, parts=[], ex=extras, rot=rot); s.order.append(n)
        return n
    def clone(s, n, src, pivot, parent=None, yaw180=False): s.nodes[n] = dict(p=A_(pivot, float), par=parent, parts=[], ex=None, rot=None, src=src, yaw=yaw180); s.order.append(n)
    def mat(s, n, **k): s.mats[n] = k; return n
    def add(s, node, mat, m, ang=32., uv=1., sdf=None, uvf=None, ao=True, tint=None):
        """uv: metres per tile (box map); uvf: fn(P corners, face normals) -> uv; sdf: (fn, iso levels) for analytic normals on the skin"""
        if m is None or (not isinstance(m, tuple) and m.is_empty()): return
        s.node(node); P, T = pt(m)
        if not len(T): return
        ok = np.linalg.norm(np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]), axis=1) > 1e-11; T = T[ok]; N, fn = corner_normals(P, T, ang)
        if sdf:
            f, isos = sdf; v = f(P); used = np.zeros(len(T), bool); g = None
            for iso in isos:
                k = (np.abs(v[T] - iso) < 4e-4).all(1)
                if not k.any(): continue
                if g is None: h = 1.5e-3; g = np.stack([f(P + d) - f(P - d) for d in np.eye(3) * h], 1); g /= np.linalg.norm(g, axis=1, keepdims=True) + 1e-12
                sg = np.sign((g[T].mean(1) * fn).sum(1)); G_ = g[T] * sg[:, None, None]; k &= (G_ * fn[:, None]).sum(2).min(1) > .75; N[k] = G_[k]
        C = P[T]
        if uvf is not None: UV = uvf(C, fn)
        else:
            ax = np.abs(fn).argmax(1); UV = np.empty((len(T), 3, 2)); 
            for a, (i, j) in enumerate(((2, 1), (0, 2), (0, 1))): q = ax == a; UV[q] = C[q][:, :, [i, j]] / uv
        s.nodes[node]['parts'].append([mat, C.reshape(-1, 3), N.reshape(-1, 3), UV.reshape(-1, 2), ao, tint])
    def bake(s, rays=24, dist=1.2, power=1., ground=None, seed=1, skip=(), floor=.0, solo=()):
        """ambient occlusion per corner (hemisphere rays) -> vertex colour"""
        from mathutils.bvhtree import BVHTree
        from mathutils import Vector
        if solo:   # nodes that move freely only see themselves
            full = s.order
            for n in solo: s.order = [n]; s.bake(rays, dist, power, None, seed, skip, floor)
            s.order = [n for n in full if n not in solo]; s.bake(rays, dist, power, ground, seed, skip, floor); s.order = full; return s
        P = np.concatenate([p[1] for n in s.order for p in s.nodes[n]['parts'] if p[0] not in skip]); T = np.arange(len(P)).reshape(-1, 3); ext_ = []
        if ground is not None: e = 30.; P = np.vstack([P, [[-e, ground, -e], [e, ground, -e], [e, ground, e], [-e, ground, e]]]); m = len(P) - 4; T = np.vstack([T, [[m, m + 2, m + 1], [m, m + 3, m + 2]]])
        bv = BVHTree.FromPolygons(P.tolist(), T.tolist()); r = np.random.default_rng(seed); u = (np.arange(rays) + .5) / rays; ph = np.arange(rays) * 2.39996; D = np.stack([np.sqrt(u) * np.cos(ph), np.sqrt(u) * np.sin(ph), np.sqrt(1 - u)], 1)
        for n in s.order:
            for p in s.nodes[n]['parts']:
                if not p[4]: p.append(np.ones(len(p[1]))); continue
                q = np.round(np.hstack([p[1] / 1e-3, p[2] * 8])).astype(np.int64); _, fi, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); A = np.empty(len(fi))
                NN = p[2][fi]; ta = np.cross(NN, np.where(np.abs(NN[:, :1]) < .8, [[1., 0, 0]], [[0, 1., 0]])); ta /= np.linalg.norm(ta, axis=1, keepdims=True) + 1e-12; tb = np.cross(NN, ta); DD = (ta[:, None] * D[None, :, :1] + tb[:, None] * D[None, :, 1:2] + NN[:, None] * D[None, :, 2:]).tolist(); OO = (p[1][fi] + NN * s.lift).tolist(); rc = bv.ray_cast
                for k in range(len(fi)):
                    h = 0.; oo = OO[k]
                    for d in DD[k]:
                        t = rc(oo, d, dist)[3]
                        if t is not None: h += 1 - (t / dist) ** .7 * .6
                    A[k] = 1 - h / rays
                p.append(np.maximum(A ** power, floor)[inv.reshape(-1)])
        return s
    def bake_gi(s, lights=(), samples=48, albedo=None, ground=None, skip=('GLASS', 'CURTAIN', 'ICICLE', 'FAKE', 'CABLE'), bounces=3, scale=1., floor=.03):
        """Cycles light bake to corners: p[6] = sky light incl. bounces, p[7] = lamp light"""
        import bpy, time
        ps = [p for n in s.order for p in s.nodes[n]['parts']]
        for p in ps:
            while len(p) < 8: p.append(np.ones(len(p[1])) if len(p) == 6 else np.zeros(len(p[1])))
        use = [p for p in ps if not p[0].startswith(tuple(skip)) and p[4]]; P = np.concatenate([p[1] for p in use]); N = np.concatenate([p[2] for p in use]); n0 = len(P); al = np.concatenate([np.tile(albedo(p[0]) if albedo else (.6, .6, .6), (len(p[1]), 1)) for p in use])
        K = np.round(np.hstack([P / 3e-3, N * 6])).astype(np.int64); K = np.ascontiguousarray(K).view(np.dtype((np.void, 48))).reshape(-1); _, fi, inv = np.unique(K, return_index=True, return_inverse=True); inv = inv.reshape(-1); T = inv.reshape(-1, 3); T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]; seen = np.zeros(len(fi), bool); seen[T] = True; P, N, al = P[fi], N[fi], al[fi]; n = len(P); m = len(T)   # one bake sample per welded vertex
        bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = samples; cy.use_adaptive_sampling = False; cy.max_bounces = bounces; cy.diffuse_bounces = bounces; cy.sample_clamp_indirect = 4.; me = bpy.data.meshes.new('b'); me.vertices.add(n); me.vertices.foreach_set('co', np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1).astype(np.float32).ravel()); me.loops.add(m * 3); me.loops.foreach_set('vertex_index', T.ravel().astype(np.int32)); me.polygons.add(m); me.polygons.foreach_set('loop_start', np.arange(m) * 3); me.update(calc_edges=True); me.normals_split_custom_set_from_vertices(np.stack([N[:, 0], -N[:, 2], N[:, 1]], 1).tolist()); at = me.color_attributes.new('alb', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', np.hstack([al, np.ones((n, 1))]).astype(np.float32).ravel()); out = me.color_attributes.new('out', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = out; ob = bpy.data.objects.new('b', me); sc.collection.objects.link(ob); mt = bpy.data.materials.new('m'); mt.use_nodes = True; nt = mt.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); d = nt.nodes.new('ShaderNodeBsdfDiffuse'); v = nt.nodes.new('ShaderNodeVertexColor'); v.layer_name = 'alb'; nt.links.new(v.outputs[0], d.inputs[0]); nt.links.new(d.outputs[0], o.inputs[0]); me.materials.append(mt); w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); bpy.context.view_layer.objects.active = ob; ob.select_set(True); bk = sc.render.bake; bk.target = 'VERTEX_COLORS'; bk.use_pass_direct = bk.use_pass_indirect = True; bk.use_pass_color = False; res = np.empty(n * 4, np.float32)
        ED = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); ED = np.concatenate([ED, ED[:, ::-1]]); WE = 1 / (np.linalg.norm(P[ED[:, 0]] - P[ED[:, 1]], axis=1) + .05)
        def smooth(q):
            bad = q < .004; nb = lambda v, w: np.bincount(ED[:, 0], v[ED[:, 1]] * w, n) / (np.bincount(ED[:, 0], w, n) + 1e-9)
            for _ in range(3): q = np.where(bad, nb(q, WE * (~bad[ED[:, 1]] + 1e-6)), q); bad &= q < .004   # vertices buried in neighbouring solids
            for _ in range(2): q = q * .5 + nb(q, WE) * .5
            return q
        def run(): bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}); out.data.foreach_get('color', res); q = res.reshape(-1, 4)[:, :3].mean(1).astype(float); return smooth(np.where(seen, np.nan_to_num(q), .5))[inv]
        t = time.time(); bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = 1.; a = run(); bg.inputs[1].default_value = 0.; b = np.zeros(n0)
        if lights:
            for l in lights: L = bpy.data.lights.new('l', 'POINT'); L.energy = l['i'] * 42; L.shadow_soft_size = .12; q = bpy.data.objects.new('l', L); q.location = (l['p'][0], -l['p'][2], l['p'][1]); sc.collection.objects.link(q)
            b = run()
        i = 0
        for p in use: k = len(p[1]); p[6] = np.clip(a[i:i + k] * scale, floor, 1); p[7] = 1 - np.exp(-b[i:i + k]); i += k
        print('gi bake %d samples %.1f s, sky mean %.2f lamp mean %.2f' % (n, time.time() - t, a.mean(), b.mean())); return s
    def count(s): return sum(len(p[1]) // 3 for n in s.order for p in s.nodes[n]['parts'])
    def save(s, path):
        g = GLB(); idx = {}; g.mats = {}; gm = {}
        for n in s.order:
            nd = s.nodes[n]; by = {}
            for p in nd['parts']: by.setdefault(p[0], []).append(p)
            pr = []
            for mat, ps in by.items():
                P = np.concatenate([p[1] for p in ps]) - nd['p']; N = np.concatenate([p[2] for p in ps]); U = np.concatenate([p[3] for p in ps]); ao = np.concatenate([p[6] if len(p) > 6 else np.ones(len(p[1])) for p in ps]); lm = np.concatenate([p[7] if len(p) > 7 else np.zeros(len(p[1])) for p in ps]); bl = np.concatenate([np.broadcast_to(A_(p[5] if p[5] is not None else 0., float), (len(p[1]),)) for p in ps]); C = np.stack([ao, lm, bl, ao * 0 + 1], 1)
                if nd['rot'] is not None: P = P @ nd['rot']; N = N @ nd['rot']
                K = np.round(np.hstack([P * 2e4, N * 120, U * 4096, C * 60])).astype(np.int64); _, fi, inv = np.unique(K, axis=0, return_index=True, return_inverse=True); T = inv.reshape(-1, 3); T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]
                if mat not in gm: k = dict(s.mats.get(mat, {})); im = k.pop('image', None); k.setdefault('pbrMetallicRoughness', {'baseColorFactor': [.6, .6, .6, 1], 'roughnessFactor': .6, 'metallicFactor': 0}); 
                if mat not in gm:
                    if im is not None: k['pbrMetallicRoughness'] = {**k['pbrMetallicRoughness'], 'baseColorFactor': [1, 1, 1, 1], 'baseColorTexture': {'index': g.image(im)}}
                    gm[mat] = g.material(mat, **k)
                pr.append(g.prim(P[fi], N[fi], T, gm[mat], uv=U[fi], col=C[fi]))
            k = {}
            if pr: k['mesh'] = g.mesh(n, pr)
            pp = s.nodes[nd['par']]['p'] if nd['par'] else np.zeros(3); k['translation'] = (nd['p'] - pp).tolist()
            if nd['ex']: k['extras'] = nd['ex']
            if nd.get('src'): k['mesh'] = g.j['nodes'][idx[nd['src']]]['mesh']; k.update({'rotation': [0, 1, 0, 0]} if nd['yaw'] else {})
            idx[n] = g.node(n, root=nd['par'] is None, **k)
        for n in s.order:
            if s.nodes[n]['par']: g.j['nodes'][idx[s.nodes[n]['par']]].setdefault('children', []).append(idx[n])
        g.save(path); return s.count()
# ---------------------------------------------------------------- SDF skins
class Field2:
    """signed distance of a 2D polygon on a fine grid, bilinear lookup"""
    def __init__(s, p, h=.006, pad=.6):
        import cv2; a, b, c, d = p.bounds; s.o = A_([a - pad, b - pad]); s.h = h; n = np.ceil((A_([c, d]) + pad - s.o) / h).astype(int) + 1; X, Y = np.meshgrid(s.o[0] + np.arange(n[0]) * h, s.o[1] + np.arange(n[1]) * h); Q = np.stack([X.ravel(), Y.ravel()], 1).astype(np.float32); E = np.asarray(p.exterior.coords, np.float32); best = np.full(len(Q), 1e9, np.float32); ins = np.zeros(len(Q), bool)
        for i in range(len(E) - 1):
            a_, b_ = E[i], E[i + 1]; e = b_ - a_; L = e @ e
            if L < 1e-14: continue
            w = Q - a_; t = np.clip(w @ e / L, 0, 1); d_ = w - t[:, None] * e; best = np.minimum(best, (d_ * d_).sum(1)); c_ = (a_[1] > Q[:, 1]) != (b_[1] > Q[:, 1]); 
            if c_.any(): ins[c_] ^= Q[c_, 0] < (b_[0] - a_[0]) * (Q[c_, 1] - a_[1]) / (b_[1] - a_[1] + (1e-12 if b_[1] == a_[1] else 0)) + a_[0]
        s.D = (np.sqrt(best) * np.where(ins, -1, 1)).reshape(n[1], n[0]).astype(np.float64)
    def __call__(s, u, v):
        x = np.clip((u - s.o[0]) / s.h, 0, s.D.shape[1] - 1.001); y = np.clip((v - s.o[1]) / s.h, 0, s.D.shape[0] - 1.001); i = x.astype(int); j = y.astype(int); a = x - i; b = y - j; D = s.D; return (D[j, i] * (1 - a) + D[j, i + 1] * a) * (1 - b) + (D[j + 1, i] * (1 - a) + D[j + 1, i + 1] * a) * b
def smax(a, b, r): return np.minimum(np.maximum(a, b), -r) + np.sqrt(np.maximum(a + r, 0) ** 2 + np.maximum(b + r, 0) ** 2)
def smin(a, b, r): return -smax(-a, -b, r)
class Skin:
    """implicit body surface sampled once, meshed at any iso offset"""
    def __init__(s, f, lo, hi, h=.02):
        s.f = f; s.h = h; s.lo = A_(lo, float); n = np.ceil((A_(hi) - s.lo) / h).astype(int) + 1; ax = [s.lo[i] + np.arange(n[i]) * h for i in range(3)]; G = np.empty(n, np.float32)
        for i in range(n[0]): Y, Z = np.meshgrid(ax[1], ax[2], indexing='ij'); G[i] = f(np.stack([np.full(Y.size, ax[0][i]), Y.ravel(), Z.ravel()], 1)).reshape(n[1], n[2])
        s.G = G; s.cache = {}
    def solid(s, iso=0., tol=7e-4):
        k = round(iso, 5)
        if k not in s.cache:
            from skimage.measure import marching_cubes
            V, T, _, _ = marching_cubes(s.G, iso, spacing=(s.h,) * 3, gradient_direction='ascent'); V = V.astype(float) + s.lo
            for _ in range(3):
                v = s.f(V) - iso; e = 1e-3; g = np.stack([s.f(V + d) - s.f(V - d) for d in np.eye(3) * e], 1) / (2 * e); st = v[:, None] * g / np.maximum((g * g).sum(1, keepdims=True), .2); l = np.linalg.norm(st, axis=1, keepdims=True); V -= st * np.minimum(1, s.h * .5 / (l + 1e-9))
            m = man(V, T)
            if m.is_empty(): m = man(V, T[:, ::-1])
            if m.volume() < 0: m = man(V, T[:, ::-1])
            s.cache[k] = m.simplify(tol) if tol else m
        return s.cache[k]
    def shell(s, a, b, tol=7e-4): return s.solid(max(a, b), tol) - s.solid(min(a, b), tol)
