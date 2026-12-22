"""Garments: body-derived shells -> Blender cloth drape -> sewing-pattern UVs -> position-space painting."""
import bpy, bmesh, numpy as np, cv2, math
from scipy import sparse
from scipy.spatial import cKDTree
from mathutils.bvhtree import BVHTree
from mathutils import Vector
import mh
from glb import normals
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def b2(P): return np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1)      # y-up -> blender
def y2(P): return np.stack([P[:, 0], P[:, 2], -P[:, 1]], 1)
def mkobj(name, P, F):
    m = bpy.data.meshes.new(name); m.from_pydata(b2(P).tolist(), [], [tuple(dict.fromkeys(f)) for f in F.tolist()]); m.validate(); o = bpy.data.objects.new(name, m); bpy.context.scene.collection.objects.link(o); return o
def getmesh(o):
    d = bpy.context.evaluated_depsgraph_get(); m = o.evaluated_get(d).to_mesh(); P = np.empty(len(m.vertices) * 3); m.vertices.foreach_get('co', P); F = [list(p.vertices) for p in m.polygons]; F = np.array([f + [f[-1]] * (4 - len(f)) for f in F]); return y2(P.reshape(-1, 3)), F
def adj(n, F):
    e = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]]); e = e[e[:, 0] != e[:, 1]]; A = sparse.coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (n, n)).tocsr(); B = A + A.T; bd = np.zeros(n, bool); C = B.tocoo(); once = C.data == 1; bd[C.row[once]] = True; E = sparse.coo_matrix((np.ones(once.sum()), (C.row[once], C.col[once])), (n, n)).tocsr(); B.data[:] = 1; return B, bd, E
def lap(B): d = np.maximum(np.asarray(B.sum(1)).ravel(), 1); return sparse.diags(1 / d) @ B
def loops(E):
    n = E.shape[0]; seen = set(); out = []; E = E.tolil()
    for s in range(n):
        if s in seen or not E.rows[s]: continue
        L = [s]; seen.add(s); c = s
        while True:
            nx = [k for k in E.rows[c] if k not in seen]
            if not nx: break
            c = nx[0]; seen.add(c); L.append(c)
        out.append(L)
    return out
def quads2tri(F):
    a = np.concatenate([F[:, [0, 1, 2]], F[:, [0, 2, 3]]]); return a[(a[:, 0] != a[:, 1]) & (a[:, 1] != a[:, 2]) & (a[:, 0] != a[:, 2])]
class Body:
    def __init__(s, V):
        s.V = V; o, vt, f, ft, g = mh.load_obj(mh.MH + '3dobjs/base.obj'); s.F = f[g == 'body']; s.FT = ft[g == 'body']; s.vt = vt; s.T = quads2tri(s.F); s.N = normals(V, s.T); s.J = dict(zip(mh.NAMES, mh.joints(V * 10) / 10)); s.W = mh.W; s.fw = lambda *b: sum(mh.W[:, mh.NAMES.index(x)] for x in b)
        used = np.unique(s.F); s.used = used; s.cover = np.zeros(len(V), bool)
        # clothes are cut over an idealised torso: relax the dense anatomical patches first
        A, bd, E = adj(len(V), s.F); L = lap(A); C = A.tocoo(); el = np.bincount(C.row, np.linalg.norm(V[C.row] - V[C.col], axis=1), len(V)) / np.maximum(np.bincount(C.row, minlength=len(V)), 1); tor = s.fw('spine', 'chest', 'chest2', 'clavL', 'clavR'); m = (tor > .55) & (V[:, 2] > s.J['chest'][2]); k = (sm(1., .6, el / np.median(el[m])) * m)[:, None]
        for _ in range(5): k = np.maximum(k, (L @ k) * .96) * m[:, None]
        Q = V.copy()
        for _ in range(140): Q = Q * (1 - k * .5) + (L @ Q) * k * .5
        s.V = np.where(m[:, None], Q, V); V = s.V; s.N = normals(V, s.T); s.tree = cKDTree(V[used])
    def dist(s, P):   # approximate signed distance to the skin
        d, i = s.tree.query(P, k=4); i = s.used[i]; w = 1 / (d + 1e-5); w /= w.sum(1, keepdims=True); q = (s.V[i] * w[..., None]).sum(1); n = (s.N[i] * w[..., None]).sum(1); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; return ((P - q) * n).sum(1), n
class Garment:
    def __init__(s, name, body): s.name = name; s.b = body; s.P = np.zeros((0, 3)); s.F = np.zeros((0, 4), int); s.reg = None
    def from_body(s, mask, off, smooth=14, minoff=.006, sub=1, hem=None, hemx=None, post=None, relax=True):
        """mask: bool per base vertex; off: metres or fn(P)"""
        b = s.b; F = b.F[mask[b.F].all(1)]; idx = np.unique(F); mp = -np.ones(len(b.V), int); mp[idx] = np.arange(len(idx)); F = mp[F]; P = b.V[idx].copy(); N = b.N[idx]
        # keep only the largest connected piece(s)
        A, bd, E = adj(len(P), F); nc, lab = sparse.csgraph.connected_components(A); cnt = np.bincount(lab); keep = cnt[lab] > .12 * cnt.max(); F = F[keep[F].all(1)]
        o = off(P) if callable(off) else np.full(len(P), off); Q = P + N * o[:, None]; L = lap(A); EB = lap(E); s.base = idx
        for k in range(smooth):
            R = L @ Q; R[bd] = (EB @ Q)[bd] * .5 + Q[bd] * .5; Q = Q * .45 + R * .55
            if hem is not None: h = bd & (np.abs(Q[:, 1] - hem) < .09) & (np.abs(Q[:, 0]) < .45); Q[h, 1] = hem
            d, n = b.dist(Q); m = np.maximum(minoff, o * .55); push = np.maximum(m - d, 0); Q += n * push[:, None]
        if relax: Q = _relax(Q, P, A, L, bd, 60)
        used = np.unique(F); mp = -np.ones(len(Q), int); mp[used] = np.arange(len(used)); s.P = Q[used]; s.F = mp[F]; s.cov = idx
        if post: post(s)
        if sub: s.subdivide(sub)
        return s
    def hullify(s, k, y0, y1, arm=None, soft=.04):
        """outerwear does not cling: push the torso towards the convex hull of every horizontal slice"""
        P = s.P; d, i = s.b.tree.query(P); a = arm[s.b.used[i]] if arm is not None else np.zeros(len(P)); t = a < .12; ys = np.arange(y0 - .03, y1 + .03, .02); cz = s.b.J['spine'][2]; th = np.linspace(-np.pi, np.pi, 73)[:-1]; R = np.full((len(ys), 72), np.nan)
        for q, y in enumerate(ys):
            m = t & (np.abs(P[:, 1] - y) < .022)
            if m.sum() < 8: continue
            h = cv2.convexHull(P[m][:, [0, 2]].astype(np.float32))[:, 0] - [0, cz]; h2 = np.roll(h, -1, 0)
            for j, x in enumerate(th):
                dr = np.array([math.sin(x), math.cos(x)]); e = h2 - h; den = dr[0] * e[:, 1] - dr[1] * e[:, 0]; den = np.where(np.abs(den) < 1e-9, 1e-9, den); rr = (h[:, 0] * e[:, 1] - h[:, 1] * e[:, 0]) / den; u = (h[:, 0] * dr[1] - h[:, 1] * dr[0]) / den; ok = (rr > 0) & (u >= -1e-6) & (u <= 1 + 1e-6)
                if ok.any(): R[q, j] = rr[ok].max()
        good = ~np.isnan(R).any(1); R = R[good]; ys = ys[good]; R = np.array([cv2.GaussianBlur(np.concatenate([r, r, r])[None].astype(np.float32), (0, 0), 1.6)[0, 72:144] for r in R]); az = np.arctan2(P[:, 0], P[:, 2] - cz); r = np.hypot(P[:, 0], P[:, 2] - cz); fi = np.interp(P[:, 1], ys, np.arange(len(ys))); q0 = np.floor(fi).astype(int); q1 = np.minimum(q0 + 1, len(ys) - 1); fj = (az + np.pi) / (2 * np.pi) * 72; j0 = np.floor(fj).astype(int) % 72; j1 = (j0 + 1) % 72; u = fi - q0; v = fj - np.floor(fj); Rh = (R[q0, j0] * (1 - v) + R[q0, j1] * v) * (1 - u) + (R[q1, j0] * (1 - v) + R[q1, j1] * v) * u
        w = k * sm(y1 + soft, y1 - soft, P[:, 1]) * sm(.35, .05, a); tgt = np.maximum(Rh, r); nr = r + (tgt - r) * w; f = nr / np.maximum(r, 1e-6); s.P[:, 0] *= f; s.P[:, 2] = cz + (P[:, 2] - cz) * f; return s
    def hang(s, y1, step=.022, flare=.006):
        """continue the lowest open loop straight down to y1"""
        A, bd, E = adj(len(s.P), s.F); L = [l for l in loops(E) if len(l) > 24]; l = min(L, key=lambda q: s.P[q][:, 1].mean()); base = s.P[l]; y0 = base[:, 1].mean(); n = max(1, int(round((y0 - y1) / step))); c = base.mean(0); out = base - c; out[:, 1] = 0; out /= np.linalg.norm(out, axis=1, keepdims=True) + 1e-9; prev = np.array(l); m = len(l); fs = {(int(f[i]), int(f[(i + 1) % 4])) for f in s.F for i in range(4)}; flip = (int(l[0]), int(l[1])) in fs
        for k in range(1, n + 1):
            t = k / n; Q = base + out * flare * t; Q[:, 1] = base[:, 1] + (y1 - base[:, 1]) * t; i0 = len(s.P); s.P = np.concatenate([s.P, Q]); cur = np.arange(i0, i0 + m); f = np.stack([np.roll(prev, -1), prev, cur, np.roll(cur, -1)], 1); s.F = np.concatenate([s.F, f if flip else f[:, ::-1]]); prev = cur
        return s
    def subdivide(s, n=1):
        o = mkobj('t', s.P, s.F); m = o.modifiers.new('s', 'SUBSURF'); m.levels = m.render_levels = n; m.boundary_smooth = 'PRESERVE_CORNERS'; s.P, s.F = getmesh(o); bpy.data.objects.remove(o); return s
    def drape(s, pin, frames=32, shrink=-.05, mass=.35, tens=18, bend=.6, extra=None, outer=.006, press=0):
        """pin: weight per vertex fn(P)"""
        sc = bpy.context.scene; sc.frame_start = 1; sc.frame_end = frames + 1
        c = mkobj('body', s.b.V, s.b.F); m = c.modifiers.new('c', 'COLLISION'); c.collision.thickness_outer = outer; c.collision.cloth_friction = 25; c.collision.damping = .6
        o = mkobj('cloth', s.P, s.F); vg = o.vertex_groups.new(name='pin'); pw = np.clip(pin(s.P), 0, 1)
        for i in np.nonzero(pw > .01)[0]: vg.add([int(i)], float(pw[i]), 'REPLACE')
        md = o.modifiers.new('cl', 'CLOTH'); st = md.settings; st.quality = 6; st.mass = mass; st.tension_stiffness = st.compression_stiffness = tens; st.shear_stiffness = tens * .4; st.bending_stiffness = bend; st.tension_damping = st.compression_damping = 12; st.air_damping = 2; st.vertex_group_mass = 'pin'; st.pin_stiffness = 1; st.shrink_min = shrink; md.collision_settings.distance_min = .004; md.collision_settings.collision_quality = 3; md.point_cache.frame_end = frames + 1
        for f in range(1, frames + 2): sc.frame_set(f)
        Q, F2 = getmesh(o); bad = ~np.isfinite(Q).all(1) | (np.linalg.norm(Q - s.P, axis=1) > .14); Q[bad] = s.P[bad]; A, bd, E = adj(len(Q), s.F); L = lap(A)
        for _ in range(2): Q = Q * .7 + (L @ Q) * .3
        Q = _relax(Q, s.P, A, L, bd)
        d, n = s.b.dist(Q); Q += n * np.maximum(.004 - d, 0)[:, None]; s.P = Q; bpy.data.objects.remove(o); bpy.data.objects.remove(c); return s
    def tube(s, y0, y1, rings, rad, n=72, legs=False):
        """skirt / coat tail hanging from height y0 to y1; follows the body section at y0"""
        b = s.b; J = b.J; c = np.array([0, J['hips'][2]]); th = np.linspace(0, 2 * np.pi, n, endpoint=False); lo = b.V[b.used][b.fw(*[n for n in mh.NAMES if n[:3] in ('arm', 'for', 'ftw', 'han') or n[0] == 'f' and n[1].isdigit()])[b.used] < .3]; ys = np.linspace(y0, y1, rings); R = []
        for k, y in enumerate(ys):
            r = np.zeros(n)
            for q, t in enumerate(th):
                dr = np.array([math.sin(t), math.cos(t)]); m = np.abs(lo[:, 1] - y) < .03; pr = (lo[m][:, [0, 2]] - c) @ dr; r[q] = pr.max() if len(pr) else .1
            R.append(r)
        R = np.array(R); R = np.maximum.accumulate(R, 0) if not legs else R; f = np.linspace(0, 1, rings)[:, None]; R = R + rad(f)
        P = np.stack([c[0] + R * np.sin(th), np.repeat(ys[:, None], n, 1), c[1] + R * np.cos(th)], -1).reshape(-1, 3); F = [[k * n + q, (k + 1) * n + q, (k + 1) * n + (q + 1) % n, k * n + (q + 1) % n] for k in range(rings - 1) for q in range(n)]; s.P = P; s.F = np.array(F); return s
    def cutfront(s, w):  # open the front: w(y) half width
        c = s.P[s.F].mean(1); z0 = s.b.J['chest'][2]; m = ~((np.abs(c[:, 0]) < w(c[:, 1])) & (c[:, 2] > z0)); s.F = s.F[m]; s.compact(); A, bd, E = adj(len(s.P), s.F); W_ = w(s.P[:, 1]); e = bd & (W_ > 0) & (np.abs(s.P[:, 0]) < np.maximum(W_, 0) + .035) & (s.P[:, 2] > z0); s.P[e, 0] = np.where(s.P[e, 0] >= 0, 1, -1) * W_[e]; L = lap(A); t = s.P.copy()
        for _ in range(2): t = np.where(bd[:, None], t, t * .5 + (L @ t) * .5)
        s.P = t; EB = lap(E); f = bd & (s.P[:, 2] > z0)
        for _ in range(14): s.P = np.where(f[:, None], s.P * .5 + (EB @ s.P) * .5, s.P * .9 + (L @ s.P) * .1 if _ > 9 else s.P)
        return s
    def compact(s):
        u = np.unique(s.F); mp = -np.ones(len(s.P), int); mp[u] = np.arange(len(u)); s.P = s.P[u]; s.F = mp[s.F]; return s
    def collar(s, prof, sel=None, front_open=0., lining=True, snug=None):
        """extrude the neck loop: prof = [(up, out)], relative metres, front_open widens the front"""
        A, bd, E = adj(len(s.P), s.F); L = loops(E); J = s.b.J; nk = J['neck']; l = min(L, key=lambda q: np.linalg.norm(s.P[q].mean(0) - (nk + [0, .02, 0])) + (0 if len(q) > 20 else 9)); base = s.P[l].copy(); c = base.mean(0); out = base - c; out[:, 1] = 0; out /= np.linalg.norm(out, axis=1, keepdims=True) + 1e-9; prev = np.array(l); a = np.clip(out[:, 2], 0, 1); n = len(l); fl = None; lined = False
        d0 = s.b.dist(base)[0]; um = max(1e-3, max(float(np.max(u(out))) if callable(u) else u for u, _ in prof))
        def hug(Q, t, k):   # a closed collar follows the neck instead of standing around it like a ring
            if snug is None: return Q
            for _ in range(3): d = s.b.dist(Q)[0]; e = np.maximum(d - (d0 * (1 - t) + (snug - k) * t), 0); e = (np.roll(e, 1) + 2 * e + np.roll(e, -1)) / 4; Q = Q - out * e[:, None] * .8
            return Q
        for up, ou in prof:
            u = up(out) if callable(up) else up; o = ou(out) if callable(ou) else ou; Q = base + out * np.reshape(o, (-1, 1)) + np.array([0, 1, 0]) * np.reshape(u, (-1, 1)); Q = hug(Q, float(np.clip(np.mean(u) / um * 1.5, 0, 1)), 0.); i0 = len(s.P); s.P = np.concatenate([s.P, Q]); cur = np.arange(i0, i0 + n); f = np.stack([prev, np.roll(prev, -1), np.roll(cur, -1), cur], 1)
            if fl is None:  # consistent winding
                nb = np.cross(s.P[f[0, 1]] - s.P[f[0, 0]], s.P[f[0, 2]] - s.P[f[0, 0]]); fl = nb @ out[0] < 0
            s.F = np.concatenate([s.F, f[:, ::-1] if fl else f]); prev = cur
        t0 = lambda f: float(np.mean(f(out))) if callable(f) else float(f)
        if lining and t0(prof[-1][1]) <= t0(prof[0][1]) + .012: u0 = float(np.min(prof[-1][0](out) if callable(prof[-1][0]) else prof[-1][0])); o0 = prof[-1][1]; o1 = (lambda q: o0(q) - .008) if callable(o0) else o0 - .008; lined = True; prof2 = [(-.015, o1), (-.05, o1)]
        else: prof2 = []
        for up, o_ in prof2:
            o = o_(out) if callable(o_) else o_; Q = base + out * np.reshape(o, (-1, 1)) + np.array([0, up, 0]); Q = hug(Q, 1., .006); i0 = len(s.P); s.P = np.concatenate([s.P, Q]); cur = np.arange(i0, i0 + n); f = np.stack([prev, np.roll(prev, -1), np.roll(cur, -1), cur], 1); s.F = np.concatenate([s.F, f[:, ::-1] if fl else f]); prev = cur
        return s
    def tidy(s, rmax=.14):
        """cuffs and ankles: make small open loops planar and round"""
        A, bd, E = adj(len(s.P), s.F); L = lap(A)
        for l in loops(E):
            if len(l) < 16: continue
            q = s.P[l]; c = q.mean(0); d = q - c; r = np.linalg.norm(d, axis=1)
            if r.mean() > rmax: continue
            n = np.linalg.svd(d, full_matrices=False)[2][2]; d = d - np.outer(d @ n, n); r = np.linalg.norm(d, axis=1); u = d / (r[:, None] + 1e-9)
            for _ in range(12): r = r * .5 + (np.roll(r, 1) + np.roll(r, -1)) * .25
            s.P[l] = c + u * r[:, None]
        for _ in range(3): Q = L @ s.P; s.P = np.where(bd[:, None], s.P, s.P * .75 + Q * .25)
        return s
    def hems(s, d=.004, up=.014):
        """turn the open edges inwards so the cloth has thickness"""
        A, bd, E = adj(len(s.P), s.F); T = quads2tri(s.F); N = normals(s.P, T); L = lap(A)
        inw = (L @ s.P - s.P); inw -= N * (inw * N).sum(1, keepdims=True); inw /= np.linalg.norm(inw, axis=1, keepdims=True) + 1e-9; C = E.tocoo(); e = np.unique(np.sort(np.stack([C.row, C.col], 1), 1), axis=0); bi = np.unique(e); i0 = s.hem0 = len(s.P); mp = {int(b): k for k, b in enumerate(bi)}; n = len(bi)
        s.P = np.concatenate([s.P, s.P[bi] - N[bi] * d, s.P[bi] - N[bi] * d + inw[bi] * up]); fs = {}
        for f in s.F:
            for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[3]), (f[3], f[0])): fs[(a, b)] = 1
        F = []
        for a, b in e:
            if (a, b) not in fs: a, b = b, a
            x, y = i0 + mp[int(a)], i0 + mp[int(b)]; F += [[b, a, x, y], [y, x, x + n, y + n]]
        s.F = np.concatenate([s.F, np.array(F)]); return s
    def weights(s, it=6, skirt=None):
        b = s.b; d, i = b.tree.query(s.P, k=8); w = 1 / (d + .004) ** 2; w /= w.sum(1, keepdims=True); W = (b.W[b.used[i]] * w[..., None]).sum(1)
        for S_ in 'LR':  # garments never follow fingers / eyes
            h = mh.NAMES.index('hand' + S_)
            for q in range(1, 6):
                for k in range(1, 4): j = mh.NAMES.index(f'f{q}{k}{S_}'); W[:, h] += W[:, j]; W[:, j] = 0
        A, _, _ = adj(len(s.P), s.F); L = lap(A)
        for _ in range(it): W = W * .5 + (L @ W) * .5
        if skirt:
            y0, it2 = skirt; m = sm(y0 + .02, y0 - .10, s.P[:, 1])[:, None]; X = W.copy()
            for _ in range(it2): X = X * .4 + (L @ X) * .6
            W = W * (1 - m) + X * m
        s.W = W / W.sum(1, keepdims=True); return s
    def unwrap(s, label, size=1024):
        """label(face centres) -> int per face; pattern pieces are cut where labels change; ABF unwrap, metric scale"""
        o = mkobj('u', s.P, s.F); me = o.data; bpy.context.view_layer.objects.active = o; o.select_set(True); cen = np.array([np.mean(s.P[list(p.vertices)], 0) for p in me.polygons]); lab = label(cen); ef = {}
        for p in me.polygons:
            for k in p.edge_keys: ef.setdefault(k, []).append(lab[p.index])
        for e in me.edges: q = ef.get(e.key, []); e.use_seam = bool(len(q) == 2 and q[0] != q[1])
        me.uv_layers.new(name='uv'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT')
        try: bpy.ops.uv.unwrap(method='ANGLE_BASED', margin=.004)
        except Exception: bpy.ops.uv.smart_project(island_margin=.004)
        bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=.006, rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
        uv = np.array([l.uv[:] for l in me.uv_layers['uv'].data]); F2 = [p.vertices[:] for p in me.polygons]; ls = [p.loop_start for p in me.polygons]; T = []; TT = []
        for f, st in zip(F2, ls):
            for k in range(1, len(f) - 1): T.append((f[0], f[k], f[k + 1])); TT.append((st, st + k, st + k + 1))
        s.T = np.array(T); s.TT = np.array(TT); s.uv = uv; bpy.data.objects.remove(o); a3 = np.linalg.norm(np.cross(s.P[s.T[:, 1]] - s.P[s.T[:, 0]], s.P[s.T[:, 2]] - s.P[s.T[:, 0]]), axis=1).sum(); u = uv[s.TT]; a2 = np.abs(np.cross(np.c_[u[:, 1] - u[:, 0], np.zeros(len(u))], np.c_[u[:, 2] - u[:, 0], np.zeros(len(u))])[:, 2]).sum(); s.uvm = float(math.sqrt(a3 / max(a2, 1e-9))); s.size = size; return s
    def raster(s):
        S = s.size; s.pos = np.zeros((S, S, 3), np.float32); s.nor = np.zeros((S, S, 3), np.float32); s.msk = np.zeros((S, S), bool); s.ti = np.zeros((S, S), np.int32); s.tw = np.zeros((S, S, 3), np.float32); s.tuv = np.zeros((S, S, 2), np.float32); N = normals(s.P, s.T); uv = s.uv[s.TT] * S; uv[..., 1] = S - uv[..., 1]; P3 = s.P[s.T]; N3 = N[s.T]
        for t in range(len(s.T)):
            a, b, c = uv[t]; x0, y0 = np.floor(np.minimum(np.minimum(a, b), c) - .5).astype(int); x1, y1 = np.ceil(np.maximum(np.maximum(a, b), c) + .5).astype(int); x0 = max(x0, 0); y0 = max(y0, 0); x1 = min(x1, S); y1 = min(y1, S)
            if x1 <= x0 or y1 <= y0: continue
            X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
            if abs(den) < 1e-9: continue
            w0 = ((b[1] - c[1]) * (X - c[0]) + (c[0] - b[0]) * (Y - c[1])) / den; w1 = ((c[1] - a[1]) * (X - c[0]) + (a[0] - c[0]) * (Y - c[1])) / den; w2 = 1 - w0 - w1; m = (w0 > -.02) & (w1 > -.02) & (w2 > -.02)
            if m.any(): w = np.stack([w0[m], w1[m], w2[m]], 1); s.pos[y0:y1, x0:x1][m] = w @ P3[t]; s.nor[y0:y1, x0:x1][m] = w @ N3[t]; s.msk[y0:y1, x0:x1][m] = True; s.ti[y0:y1, x0:x1][m] = t; s.tw[y0:y1, x0:x1][m] = w
        s.nor /= np.linalg.norm(s.nor, axis=2, keepdims=True) + 1e-9; s.edge = cv2.distanceTransform(s.msk.astype(np.uint8), cv2.DIST_L2, 3) * s.uvm / S  # metres to the nearest pattern edge
        s.col = np.ones((S, S, 3), np.float32) * .5; s.h = np.zeros((S, S), np.float32); return s
    def attr(s, v): return (v[s.T[s.ti]] * s.tw).sum(-1)     # per-vertex scalar -> texels
    def bone(s, *b): return s.attr(s.W[:, [mh.NAMES.index(x) for x in b]].sum(1))
    def field(s, v, lv=.5):  # approx signed distance (m) to an iso-line of a per-vertex scalar
        a = cv2.GaussianBlur(_bleedf(s.attr(v), s.msk, 14), (0, 0), 1.5); gx = cv2.Sobel(a, cv2.CV_32F, 1, 0, ksize=3) / 8; gy = cv2.Sobel(a, cv2.CV_32F, 0, 1, ksize=3) / 8; return (a - lv) / (np.hypot(gx, gy) + 1e-4) * s.uvm / s.size
    def tile(s, path, rep, m=None, rot=False):
        im = cv2.imread(path)[..., ::-1].astype(np.float32) / 255; S = s.size; yy, xx = np.mgrid[0:S, 0:S] / S * s.uvm / rep
        if rot: xx, yy = yy, xx
        c = cv2.remap(im, ((xx % 1) * im.shape[1]).astype(np.float32), ((yy % 1) * im.shape[0]).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        if m is None: s.col = c.copy()
        else: s.col = s.col * (1 - m[..., None]) + c * m[..., None]
        return s
    def noise(s, f, seed=0):  # smooth 3D value noise at texel positions (f = cycles / m)
        r = np.random.default_rng(seed); G = r.random((17, 17, 17)).astype(np.float32); p = s.pos * f + 100; i = np.floor(p).astype(int); t = p - i; t = t * t * (3 - 2 * t); out = 0
        for a in (0, 1):
            for b in (0, 1):
                for c in (0, 1): out = out + G[(i[..., 0] + a) % 17, (i[..., 1] + b) % 17, (i[..., 2] + c) % 17] * (t[..., 0] if a else 1 - t[..., 0]) * (t[..., 1] if b else 1 - t[..., 1]) * (t[..., 2] if c else 1 - t[..., 2])
        return out
    def fill(s, c): s.col[:] = np.array(c, np.float32); return s
    def paint(s, m, c, h=0.): m = np.clip(m, 0, 1).astype(np.float32); s.col += (np.array(c, np.float32) - s.col) * m[..., None]; s.h += m * h; return s
    def seams(s, dark=.35, at=.007):
        p = s.pos; e = s.edge; s.h -= (1 - sm(0, .0035, e)) * .9; d = (np.sin((p[..., 0] * .7 + p[..., 1] + p[..., 2] * .8) * 1100) > -.3); st = np.exp(-((e - at) / .0011) ** 2) * d; s.h += st * .35; s.col *= (1 - dark * (1 - sm(0, .003, e)))[..., None]; return s
    def line(s, f, w=.0012, c=None, h=-.6, stitch=True):  # f = signed distance field (m)
        m = np.exp(-(f / w) ** 2)
        if c is not None: s.paint(m, c)
        s.h += m * h
        if stitch: d = np.sin((s.pos[..., 0] + s.pos[..., 1] * .9 + s.pos[..., 2]) * 1100) > -.3; s.h += np.exp(-((np.abs(f) - .006) / .001) ** 2) * d * .3
        return s
    def zipper(s, x, y0, y1, c=(.12, .12, .12), w=.007, front=True):
        p = s.pos; f = (s.nor[..., 2] > .2) if front else np.ones(s.msk.shape, bool); v = f & (p[..., 1] > y0) & (p[..., 1] < y1); dx = np.abs(p[..., 0] - x); s.paint(v * (1 - sm(w, w + .0015, dx)), c, .1); t = np.sin(p[..., 1] * 2 * np.pi / .0036 + (p[..., 0] > x) * np.pi) > 0; s.paint(v * (dx < .0032) * t, np.array(c) * 1.5 + .12, .9); s.h -= v * np.exp(-((dx - w - .001) / .0012) ** 2) * .6; return s
    def decal(s, img, cx, cy, w, h=.25, back=False, rot=0.):
        """rgba float image centred on front (or back) at x=cx,y=cy, width w metres"""
        p = s.pos; H, W_ = img.shape[:2]; k = W_ / w; ca, sa = math.cos(rot), math.sin(rot); dx = (p[..., 0] - cx) * (-1 if back else 1); dy = p[..., 1] - cy; X = (dx * ca + dy * sa) * k + W_ / 2; Y = H / 2 - (-dx * sa + dy * ca) * k; o = cv2.remap(img.astype(np.float32), X.astype(np.float32), Y.astype(np.float32), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)); a = o[..., 3] * ((s.nor[..., 2] < 0) if back else (s.nor[..., 2] > 0)) * s.msk; s.col = s.col * (1 - a[..., None]) + o[..., :3] * a[..., None]; s.h += a * h; return s
    def folds(s, amt=1., f=(5, 26), seed=7, at=None):
        """painted compression folds: noise stretched across the limb / torso axis; at = weight map"""
        p = s.pos; r = np.random.default_rng(seed); h = 0
        for k, (fx, fy, a) in enumerate(((f[0], f[1], 1.), (f[0] * 1.7, f[1] * 1.9, .5))):
            q = p.copy(); q[..., 1] = p[..., 1] * fy + (np.abs(p[..., 0]) * 1.1 + p[..., 2]) * fx * .8; q[..., 0] = p[..., 0] * fx; q[..., 2] = p[..., 2] * fx; keep = s.pos; s.pos = q; n = s.noise(1., seed + k * 3); s.pos = keep; h = h + a * (1 - np.abs(n * 2 - 1)) ** 2
        w = 1 if at is None else at; s.h += h * w * amt * 1.6; s.col *= (1 - (.10 * amt * w * (1 - np.clip(h, 0, 1))))[..., None]; return s
    def axis_z(s, y): return s.b.J['spine'][2]
    def grime(s, c=(.35, .3, .24), amt=.25, seed=3, low=None):
        n = s.noise(9, seed) * .6 + s.noise(31, seed + 1) * .4; m = sm(.5, .8, n) * amt
        if low: m = m + sm(low[1], low[0], s.pos[..., 1]) * sm(.35, .7, n) * low[2]
        s.paint(m, c); return s
    def textures(s, k=2.2):
        c = (np.clip(s.col, 0, 1) * 255).astype(np.uint8); inv = (~s.msk).astype(np.uint8)
        c = cv2.inpaint(c, cv2.dilate(inv, np.ones((3, 3), np.uint8)), 5, cv2.INPAINT_TELEA) if False else _bleed(c, s.msk); h = cv2.GaussianBlur(_bleedf(s.h, s.msk), (0, 0), .8); gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3) * k / 4; gy = cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3) * k / 4; n = np.stack([-gx, gy, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True); n[~s.msk] = (0, 0, 1); return c, ((n * .5 + .5) * 255).astype(np.uint8)
    def ao(s, bvh, rays=26, dist=.35):
        N = normals(s.P, s.T); r = np.random.default_rng(1); D = r.normal(size=(rays, 3)); D /= np.linalg.norm(D, axis=1, keepdims=True); out = np.ones(len(s.P))
        for i in range(len(s.P)):
            n = N[i]; h = 0; o = Vector(s.P[i] + n * .006); c = 0
            for d in D:
                q = d if d @ n > 0 else -d; c += 1
                if bvh.ray_cast(o, Vector(q), dist)[0] is not None: h += 1
            out[i] = 1 - h / c
        s.aov = np.clip(.25 + out * .85, 0, 1); return s
def _relax(Q, P0, A, L, bd, it=26):
    """flatten anatomical micro-topology that would print through cloth"""
    C = A.tocoo(); el = np.bincount(C.row, np.linalg.norm(P0[C.row] - P0[C.col], axis=1), len(Q)) / np.maximum(np.bincount(C.row, minlength=len(Q)), 1); dens = sm(.95, .55, el / np.median(el))[:, None]
    for _ in range(4): dens = np.maximum(dens, (L @ dens))
    dens[bd] = 0
    for _ in range(it): Q = Q * (1 - dens * .5) + (L @ Q) * dens * .5
    return Q
def _bleedf(h, m, it=8):
    h = np.where(m, h, 0).astype(np.float32); m = m.copy(); k = np.ones((3, 3), np.float32)
    for _ in range(it): w = cv2.filter2D(m.astype(np.float32), -1, k); a = cv2.filter2D(h, -1, k); g = (~m) & (w > 0); h[g] = a[g] / w[g]; m |= g
    return h
def _bleed(c, m, it=10):
    c = c.copy(); m = m.copy(); k = np.ones((3, 3), np.float32)
    for _ in range(it):
        w = cv2.filter2D(m.astype(np.float32), -1, k); s_ = cv2.filter2D(c.astype(np.float32) * m[..., None], -1, k); g = (~m) & (w > 0); c[g] = (s_[g] / w[g][:, None]).astype(np.uint8); m |= g
    c[~m] = c[m].mean(0).astype(np.uint8); return c
