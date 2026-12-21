"""Buildings, ground, snow and planting. Materials are self-describing strings the runtime resolves:
   M:<texture set>[:tint hex[:rough mul]]   P:<hex>[:rough[:metal[:emissive]]]   plus special names (GLASSW, SNOW, GROUND, LEAF...)"""
import os, sys, json, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from scipy.spatial import Delaunay, cKDTree
TILE = dict(amber=.6, asphalt=3., bark=.8, brick=1.2, carpet=2.2, carpet_brown=1.6, plaster_clean=2., wallpaper=1.5, parquet=1.4, cast_iron=.8, cloth_woven=.5, concrete=2.4, corrugated=1.1, fabric=.4, filth=1.6, floor_planks=1.5, floral_robe=.6, floral_scarf=.5, galvanised=1., ice=2.2, knit=.3, lino=1.4, mud=2., nylon=.4, organic=.7, pavers=1.8, planks_blue=1.2, planks_ceil=1.3, planks_green=1.1, planks_grey=1.3, planks_teal=1., plaster_old=2.2, plaster_worn=2.4, paint_metal=1.6, rooftile=1.3, roughcast=1.8, rubber_mat=.5, rusty=1.2, shingle=1.6, slush=2.4, snow=2., snow_packed=2.2, stone_clad=1.5, stripes_teal=.5, stucco_drag=1.6, tablecloth=.7, tile_white=.9, twill=.3, upholstery=.6, velvet=.4, wood_dark=1.2, wood_light=1.2, wood_varnish=1.2, fleece=.5)
Yr = lambda d: rot((0, 1, 0), d)
def refine(m, L, it=7):
    """split every edge longer than L (keeps the surface watertight across shared edges)"""
    P, T = m
    for _ in range(it):
        E = np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), 1); ln = np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1); lg = ln > L
        if not lg.any(): break
        k = E[:, 0].astype(np.int64) * len(P) + E[:, 1]; u, fi, inv = np.unique(k, return_index=True, return_inverse=True); ar = np.tile(np.linalg.norm(np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]), axis=1), 3) / np.maximum(ln, 1e-9); wd = np.zeros(len(u)); np.maximum.at(wd, inv.reshape(-1), ar); sp = lg[fi] & (wd > .07)   # thin bars stay long
        if not sp.any(): break
        sp = sp; mid = np.where(sp, len(P) + np.cumsum(sp) - 1, -1); P = np.concatenate([P, (P[E[fi[sp], 0]] + P[E[fi[sp], 1]]) / 2]); M = mid[inv.reshape(-1)].reshape(3, -1).T; a, b, c = T.T; x, y, z = M.T; n = (M >= 0).sum(1); out = [T[n == 0]]
        q = n == 3; out += [np.stack(v, 1) for v in ((a[q], x[q], z[q]), (x[q], b[q], y[q]), (z[q], y[q], c[q]), (x[q], y[q], z[q]))]
        for r in range(3):
            aa, bb, cc = T[:, r], T[:, (r + 1) % 3], T[:, (r + 2) % 3]; xx, yy, zz = M[:, r], M[:, (r + 1) % 3], M[:, (r + 2) % 3]; q = (n == 1) & (xx >= 0); out += [np.stack((aa[q], xx[q], cc[q]), 1), np.stack((xx[q], bb[q], cc[q]), 1)]; q = (n == 2) & (zz < 0); out += [np.stack((xx[q], bb[q], yy[q]), 1), np.stack((aa[q], xx[q], yy[q]), 1), np.stack((aa[q], yy[q], cc[q]), 1)]
        T = np.concatenate(out)
    return P, T
def pol(pts): return Polygon(pts).buffer(0)
class Fr:
    """local frame: u right, v up, w towards the viewer"""
    def __init__(s, o, yaw=0.): s.o = A_(o, float); s.yaw = yaw; s.R = Yr(yaw)
    def __call__(s, m):
        if isinstance(m, tuple): return m[0] @ s.R.T + s.o, m[1]
        return m.transform(M3(s.R, s.o))
    def p(s, u, v, w=0.): return s.R @ A_([u, v, w], float) + s.o
    def sub(s, u, v, w=0., yaw=0.): return Fr(s.p(u, v, w), s.yaw + yaw)
class Site(Asm):
    lift = .012
    def __init__(s, seed=1): super().__init__(); s.cP = []; s.cT = []; s.cn = 0; s.marks = {}; s.lights = []; s.r = np.random.default_rng(seed); s.boxes = []; s.node('static'); s.nd = 'static'; s.tess = .5; s.info = {}
    def put(s, mat, m, node=None, tess=None, **k):
        if m is None or (not isinstance(m, tuple) and m.is_empty()): return
        L = s.tess if tess is None else tess
        rf = k.pop('rf', False)
        if L: m = m.refine_to_length(L) if not isinstance(m, tuple) else refine(m, L) if rf or 'uvf' not in k else m
        if 'uv' not in k and 'uvf' not in k: k['uv'] = TILE.get(mat.split(':')[1], 1.) if mat[:2] == 'M:' else 1.
        s.add(node or s.nd, mat, m, **k)
    def col(s, m):
        P, T = pt(m); s.cP.append(P); s.cT.append(T + s.cn); s.cn += len(P)
    def both(s, mat, m, node=None, **k): s.put(mat, m, node, **k); s.col(m)
    def mark(s, n, p, yaw=0.): s.marks[n] = [*[round(float(q), 3) for q in p], round(float(yaw), 3)]
    def light(s, p, col='ffb060', power=1., dist=6., kind='lamp', node=None): s.lights.append(dict(p=[round(float(q), 3) for q in p], c=col, i=power, d=dist, k=kind))
    # ------------------------------------------------ walls
    def wall(s, a, b, y0, y1, t, out, inn=None, holes=(), rev=None, top=None, node=None, tess=None, col=True, uvo=None):
        """a -> b runs left to right seen from outside; holes [(u0, v0, u1, v1)] in wall coordinates (v from y0); top: extra polygon points above y1 for gables"""
        a, b = A_(a, float), A_(b, float); L = np.linalg.norm(b - a); d = (b - a) / L; f = Fr((a[0], y0, a[1]), -math.degrees(math.atan2(d[1], d[0]))); q = pol([(0, 0), (L, 0), (L, y1 - y0)] + [(u, v - y0) for u, v in (top or [])[::-1]] + [(0, y1 - y0)]); q = q.difference(unary_union([sbox(*h) for h in holes])) if holes else q
        m = pZ(q, -t, 0); 
        if col: s.col(f(m))
        L_ = s.tess if tess is None else tess; m = m.refine_to_length(L_) if L_ else m; P, T = pt(m); fn = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); fn /= np.linalg.norm(fn, axis=1, keepdims=True) + 1e-12; inn = inn or out; rev = rev or out
        for k, mt in ((fn[:, 2] > .9, out), (fn[:, 2] < -.9, inn), (np.abs(fn[:, 2]) <= .9, rev)):
            if k.any(): W, Tt = f((P, T[k])); s.put(mt, (W, Tt), node, uvf=s._wuv(f, mt))
        return f
    def _wuv(s, f, mt):
        tl = TILE.get(mt.split(':')[1], 1.) if mt[:2] == 'M:' else 1.
        def g(C, n):
            q = (C - f.o) @ f.R; nn = n @ f.R; ax = np.abs(nn).argmax(1); U = np.empty(C.shape[:2] + (2,))
            for a, (i, j) in enumerate(((2, 1), (0, 2), (0, 1))): k = ax == a; U[k] = q[k][:, :, [i, j]] / tl
            return U
        return g
    def loc(s, f, mat, m, node=None, **k): u = k.pop('uvf', None); s.put(mat, f(m), node, uvf=u or s._wuv(f, mat), rf=not u, **k)
    def window(s, f, u0, v0, u1, v1, split=(.5,), col='P:e8e8e4:.35', glass='GLASSW', back=.10, fw=.055, sill=True, curtain=None, lit=0., t=.28, blind=None, insill=True, vb=None, sillm='P:b9b6ae:.7', node=None, rail=None):
        """frame + sashes + panes set `back` behind the wall face"""
        W, H = u1 - u0, v1 - v0; g = f.sub(u0, v0, -back); fr = ring(sbox(0, 0, W, H), 0, -fw); s.loc(g, col, pZ(fr, -.07, .0), node, tess=0); cuts = [0.] + list(split) + [1.]
        for i in range(len(cuts) - 1):
            x0, x1 = cuts[i] * W, cuts[i + 1] * W; x0 += fw if i == 0 else fw * .35; x1 -= fw if i == len(cuts) - 2 else fw * .35; p = sbox(x0, fw, x1, H - fw); s.loc(g, col, bevel(pZ(ring(p, 0, -fw * .95), -.055, .012), .006, 2, 40), node, tess=0, ang=40); q = p.buffer(-fw * .95, join_style=2)
            if vb: b = q.bounds; [s.loc(g, col, pZ(sbox(b[0], b[1] + (b[3] - b[1]) * k - .012, b[2], b[1] + (b[3] - b[1]) * k + .012), -.03, .004), node, tess=0) for k in vb]
            s.loc(g, glass, pZ(q, -.026, -.018), node, tess=0, ao=False); s.loc(g, 'P:c8c8c8:.3:.8', bevel(cbox(.018, .11, .03, (x1 - fw * .5 if i % 2 == 0 else x0 + fw * .5, H * .48, -.07)), .005, 1), node, tess=0) if glass == 'GLASSW' else None
        for c_ in split: s.loc(g, col, cbox(fw * .8, H - fw * 1.5, .05, (c_ * W, H / 2, -.03)), node, tess=0)
        if sill: s.loc(f, sillm, bevel(cbox(W + .12, .035, .16 + back, ((u0 + u1) / 2, v0 - .012, .06 - back / 2)), .008, 2), node, tess=0)
        if insill: s.loc(f, 'P:e9e6dc:.5', bevel(cbox(W + .10, .03, .20, ((u0 + u1) / 2, v0 - .005, -t - .06)), .008, 2), node, tess=0)
        if curtain:
            z = -t + .02 if glass != 'GLASSW' else -t - .07
            if curtain == 'fake': s.loc(f, 'FAKEWIN' if not lit else f'FAKELIT', pZ(sbox(u0 + .02, v0 + .02, u1 - .02, v1 - .02), -back - .16, -back - .15), node, tess=0, ao=False)
            else: s.curtain(f, u0 - .10, u1 + .10, v0 - (.05 if curtain != 'long' else v0 + .1), v1 + .12, z, 'CURTAIN_LACE' if curtain in ('lace', 'long') else curtain, node)
        if blind: h = H * blind; s.loc(f, 'P:d9d4c6:.7', pZ(sbox(u0 + .03, v1 - h, u1 - .03, v1), -back + .015, -back + .03), node, tess=0); [s.loc(f, 'P:b5b0a4:.7', cbox(W - .06, .006, .006, ((u0 + u1) / 2, v1 - h + k * .05, -back + .031)), node, tess=0) for k in range(int(h / .05))]
        return g
    def curtain(s, f, u0, u1, v0, v1, w, mat, node=None, folds=9, amp=.028, side=None):
        n = max(12, int((u1 - u0) * 26)); u = np.linspace(0, 1, n); h = np.linspace(0, 1, 7); X = np.zeros((n, 7, 3)); r = s.r.uniform(0, 6.3); X[..., 0] = u0 + (u1 - u0) * u[:, None]; X[..., 1] = v0 + (v1 - v0) * h[None]; X[..., 2] = w + (np.sin(u * folds * (u1 - u0) * 6.28 / 1.2 + r)[:, None] * amp + np.sin(u * folds * 3.1 + r * 2)[:, None] * amp * .5) * (1.25 - .5 * h[None]); P, T = grid(X); tl = .9; s.put(mat, f((P, T)), node, ang=80, uvf=lambda C, nn: ((C - f.o) @ f.R)[..., :2] / tl)
    def doorway(s, name, f, u0, v0, u1, v1, leaf='P:4a2f1e:.5', frame=None, hinge='L', back=.06, kind='panel', handle='P:c8b070:.3:1', open=1.6, thick=.045, glass=None, knob=False, latch=False, planks=None, parent=None):
        """hinged leaf (own node) in an opening; +open swings inwards"""
        W, H = u1 - u0, v1 - v0; fr = frame or leaf; g = f.sub(u0, v0, -back); s.loc(g, fr, pZ(sbox(0, 0, W, H).difference(sbox(.05, -.1, W - .05, H - .05)), -.10, .03), None, tess=0); u = u0 + .05 if hinge == 'L' else u1 - .05; piv = f.p(u, v0, -back - .02); sg = 1 if hinge == 'L' else -1; n = s.node(name, piv, parent, extras={'hinge': 'y', 'open': sg * open, 'w': W - .1, 'h': H - .06, 'yaw': f.yaw, 'sg': sg}); w, h = W - .11, H - .06; k = f.sub(u, v0 + .005, -back - .02); X = lambda x: sg * x; L = lambda mt, m, **q: s.loc(k, mt, m, n, tess=q.pop('tess', 0), **q)
        if kind == 'panel':
            base = cbox(w, h, thick, (X(w / 2), h / 2, 0)); L(leaf, bevel(base, .004, 1)); pn = [(.12, .10, w - .12, h * .42), (.12, h * .47, w - .12, h * .92)] if not glass else [(.12, .10, w - .12, h * .40)]
            for a_, b_, c_, d_ in pn:
                for z in (1, -1): q = sbox(a_, b_, c_, d_); L(leaf, bevel(pZ(ring(q, .02, -.012), -.009, .009), .005, 2).__class__((lambda P, T: (P * [1, 1, 1] + [0 if sg > 0 else -w, 0, z * (thick / 2 + .004)], T))(*pt(bevel(pZ(ring(q, .02, -.012), -.009, .009), .005, 2)))) , ang=40); L(leaf, cbox(c_ - a_ - .10, d_ - b_ - .10, .008, (X((a_ + c_) / 2), (b_ + d_) / 2, z * (thick / 2 + .003))))
            if glass: q = sbox(.12, h * .46, w - .12, h * .92); L(glass, cbox(w - .24, h * .46, .01, (X(w / 2), h * .69, 0)), ao=False)
        elif kind == 'planks':
            m = planks or 6; pw = w / m
            for i in range(m): d_ = s.r.uniform(-.004, .004); L(leaf, bevel(cbox(pw - .006, h - s.r.uniform(0, .02), .026, (X((i + .5) * pw), h / 2, d_)), .004, 1), tess=.4)
            for y in (.22, h - .28): L(leaf, bevel(cbox(w - .04, .11, .028, (X(w / 2), h * 0 + y, -.027)), .005, 1))
            L(leaf, xf(bevel(cbox(math.hypot(w - .14, h - .7), .09, .024), .004, 1), rot((0, 0, 1), sg * math.degrees(math.atan2(h - .7, w - .14))), (X(w / 2), h / 2 - .03, -.026)))
            for y in (.24, h - .26): L('M:rusty', cbox(.30, .035, .006, (X(.16), y, .018))); L('M:rusty', cyl(.012, .07, 'y', (X(-.004), y, .014), 10))
        hx = X(w - .06)
        if latch: L('M:rusty', bevel(cbox(.16, .028, .012, (X(w - .07), h * .52, .026)), .003, 1)); L('M:rusty', tube([(X(w - .10), h * .50, .02), (X(w - .10), h * .50, .06), (X(w - .10), h * .56, .06), (X(w - .10), h * .56, .02)], .006, 6))
        else:
            for z in (1, -1):
                L(handle, bevel(cbox(.036, .20, .008, (hx, h * .48, z * (thick / 2 + .003))), .003, 1)); q = tube([(hx, h * .50, z * thick / 2), (hx, h * .50, z * (thick / 2 + .05)), (hx - sg * .11, h * .50, z * (thick / 2 + .055))], .009, 8) if not knob else xf(Manifold.sphere(.028, 16), None, (hx, h * .5, z * (thick / 2 + .045))); L(handle, q, ang=60); L('P:111111:.6', cyl(.005, .012, 'z', (hx, h * .455, z * (thick / 2 + .003)), 8))
        s.boxes.append(dict(n=name, c=[round(float(q), 3) for q in k.p(X(w / 2), h / 2, 0)], h=[round(w / 2, 3), round(h / 2, 3), round(thick / 2, 3)], yaw=f.yaw)); return n
    # ------------------------------------------------ planes, roofs, snow
    def plane(s, mat, pts, tess=None, node=None, up=None, both=False, tile=None):
        """planar polygon given by 3D points; uv follows the slope"""
        P = A_(pts, float); n = np.zeros(3)
        for i in range(len(P)): n += np.cross(P[i], P[(i + 1) % len(P)])
        n /= np.linalg.norm(n); h = np.cross((0, 1, 0), n); h = h / np.linalg.norm(h) if np.linalg.norm(h) > 1e-3 else A_([1., 0, 0]); v = np.cross(n, h); o = P[0]; q = np.stack([(P - o) @ h, (P - o) @ v], 1); m = ext(Polygon(q).buffer(0), .01); L = s.tess if tess is None else tess; m = m.refine_to_length(L) if L else m; V, T = pt(m); fn = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); k = fn[:, 2] > 1e-12; V = V - [0, 0, .01]; W = o + V[:, :1] * h + V[:, 1:2] * v + V[:, 2:] * n; tl = tile or (TILE.get(mat.split(':')[1], 1.) if mat[:2] == 'M:' else 1.); T = T[k]; uvf = lambda C, nn: np.stack([((C - o) @ h) / tl, ((C - o) @ v) / tl], -1); s.put(mat, (W, T), node, uvf=uvf)
        if both: s.put(mat, (W, T[:, ::-1]), node, uvf=uvf)
        return o, h, v, n
    def snow(s, pts, T=.14, r=.16, over=.035, res=.22, node=None, seed=None, keep=None, mat='SNOW', lump=.25, flat=False):
        """soft snow blanket lying on a planar polygon"""
        P = A_(pts, float); n = np.zeros(3)
        for i in range(len(P)): n += np.cross(P[i], P[(i + 1) % len(P)])
        n /= np.linalg.norm(n) + 1e-12; n = n if n[1] > 0 else -n; h = np.cross((0, 1, 0), n); h = h / np.linalg.norm(h) if np.linalg.norm(h) > 1e-3 else A_([1., 0, 0]); v = np.cross(n, h); o = P[0]; q = Polygon(np.stack([(P - o) @ h, (P - o) @ v], 1)).buffer(0)
        if keep is not None: q = q.intersection(keep(q))
        for g in (q.geoms if hasattr(q, 'geoms') else [q]):
            if g.is_empty or g.area < .01 or g.geom_type != 'Polygon': continue
            s._snow(g, o, h, v, n, T, r, over, res, node, mat, lump)
    def _snow(s, g, o, h, v, n, T, r, over, res, node, mat, lump):
        sd = s.r.uniform(0, 100, 6); g = g.simplify(.01); ln = g.exterior.length; k = max(12, int(ln / res)); B = A_([g.exterior.interpolate(i / k, True).coords[0] for i in range(k)]); a, b, c, d = g.bounds; X, Y = np.meshgrid(np.arange(a + res / 2, c, res), np.arange(b + res / 2, d, res)); Q = np.stack([X.ravel(), Y.ravel()], 1) + s.r.uniform(-.2, .2, (X.size, 2)) * res; inn = g.buffer(-res * .45); from shapely import contains_xy; Q = Q[contains_xy(inn, Q[:, 0], Q[:, 1])] if not inn.is_empty else Q[:0]
        ins = [];   # inset rings follow the rim so that it rounds off smoothly
        for e in (.30, .75):
            z = g.buffer(-min(r * e, .4 * math.sqrt(g.area)), join_style=1)
            for w in (z.geoms if hasattr(z, 'geoms') else [z]):
                if w.is_empty: continue
                kk = max(6, int(w.exterior.length / res)); ins.append(A_([w.exterior.interpolate(i / kk, True).coords[0] for i in range(kk)]))
        if len(Q) and ins: t = cKDTree(np.concatenate(ins)); Q = Q[t.query(Q)[0] > res * .45]
        A = np.concatenate([B] + ins + [Q]); de = Delaunay(A); t = de.simplices; cc = A[t].mean(1); t = t[contains_xy(g, cc[:, 0], cc[:, 1])]; e1 = A[t[:, 1]] - A[t[:, 0]]; e2 = A[t[:, 2]] - A[t[:, 0]]; cr = e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]; t = t[np.abs(cr) > 1e-7]; cr = cr[np.abs(cr) > 1e-7]; t = np.where(cr[:, None] < 0, t[:, ::-1], t); from shapely import distance, points; dd = distance(points(A), g.exterior); w3 = o + A[:, :1] * h + A[:, 1:] * v; ns = .5 + .5 * (np.sin(w3[:, 0] * 1.7 + sd[0]) * np.sin(w3[:, 2] * 2.1 + sd[1]) * .5 + np.sin(w3[:, 0] * 4.3 + w3[:, 1] * 2 + sd[2]) * np.sin(w3[:, 2] * 3.7 + sd[3]) * .3 + np.sin(w3[:, 0] * 9 + sd[4]) * np.sin(w3[:, 2] * 8 + sd[5]) * .2); rr = np.minimum(r, .5 * math.sqrt(g.area)); H = T * np.sqrt(np.clip(1 - (1 - np.clip(dd / rr, 0, 1)) ** 2, 0, 1)) * (1 - lump + 2 * lump * ns); H[:k] = T * .42; W = w3 + n * H[:, None]
        ed = np.roll(B, -1, 0) - np.roll(B, 1, 0); nm = np.stack([ed[:, 1], -ed[:, 0]], 1); nm /= np.linalg.norm(nm, axis=1, keepdims=True) + 1e-9; nm = nm if g.exterior.is_ccw else -nm; wob = over * (.5 + ns[:k]); R1 = B + nm * wob[:, None]; R2 = B + nm * wob[:, None] * .55; to = lambda q, z: o + q[:, :1] * h + q[:, 1:] * v + n * z; W[:k] = to(R1, T * .45); lo = to(R2, -.004) - np.outer(np.full(k, .02 + T * .10), (0, 1, 0)); m0 = len(W); V = np.concatenate([W, lo]); i = np.arange(k); j = (i + 1) % k; ccw = g.exterior.is_ccw; sk = np.concatenate([np.stack([i, m0 + i, m0 + j], 1), np.stack([i, m0 + j, j], 1)]); sk = sk if ccw else sk[:, ::-1]; s.put(mat, (V, np.concatenate([t, sk])), node, ang=80, uv=2.)
    def snowline(s, C, w=.05, h=.05, node=None, closed=False, r=None):
        """ridge of snow along a rail / cable / branch"""
        C = A_(C, float); k = len(C); f = 1 + .35 * np.sin(np.arange(k) * 1.9 + s.r.uniform(0, 6)); P, T = tube(C + [0, h * .42, 0], 1., n=7, closed=closed, up=(0, 1, 0), sec=[(math.cos(a) * w / 2, math.sin(a) * h / 2 * (1.15 if math.sin(a) > 0 else .7)) for a in np.linspace(0, 2 * math.pi, 8)[:-1]]); s.put('SNOW', (P, T), node, ang=80, uv=2.)
    def gable_roof(s, x0, x1, z0, z1, y, pitch, over=.6, eo=.5, tilemat='M:rooftile', wood='M:wood_dark', snowT=.16, axis='x', th=.09, soffit=True, cover=.93, gut=True, f=None, node=None, tess=None):
        """ridge along `axis`; y = wall top at the eaves"""
        f = f or Fr((0, 0, 0)); sw = axis == 'z'
        if sw: x0, x1, z0, z1 = z0, z1, x0, x1
        w = z1 - z0; zm = (z0 + z1) / 2; k = math.tan(math.radians(pitch)); yr = y + w / 2 * k; ye = y - over * k; W = lambda x, yy, z: f.p(z, yy, x) if sw else f.p(x, yy, z); a, b = x0 - eo, x1 + eo; cs_ = 1 / math.cos(math.radians(pitch)); dz = th * cs_
        for sg in (1, -1):
            e = zm + sg * (w / 2 + over); top = [W(a, ye + dz, e), W(b, ye + dz, e), W(b, yr + dz, zm), W(a, yr + dz, zm)]; flip = (sg > 0) != sw; top = top if flip else top[::-1]; s.plane(tilemat, top, tess, node); lo = [W(a, ye, e), W(b, ye, e), W(b, yr, zm), W(a, yr, zm)]; lo = lo[::-1] if flip else lo
            s.plane(wood, lo, tess, node); ed = [W(a, ye - .02, e), W(b, ye - .02, e), W(b, ye + dz, e), W(a, ye + dz, e)]; s.plane(wood, ed if flip else ed[::-1], 0, node)
            for xx, m in ((a, -1), (b, 1)): q = [W(xx, ye - .06, e), W(xx, ye + dz, e), W(xx, yr + dz, zm), W(xx, yr - .06, zm)]; ok = (m * sg > 0) != sw; s.plane(wood, q if not ok else q[::-1], 0, node); s.plane(wood, [p - (W(m * .025, 0, 0) - W(0, 0, 0)) for p in (q if ok else q[::-1])], 0, node)
            for xx in np.arange(a + .25, b, .9): p0, p1 = W(xx, ye - .05, e - sg * .04), W(xx, y - .03, zm + sg * (w / 2 - .02)); s.put(wood, tube([p0, p1], 1., sec=[(-.04, -.05), (.04, -.05), (.04, .05), (-.04, .05)]), node, ang=30, uv=1.2)
            # tile ends along the eaves
            n = int((b - a) / .24); s.put(tilemat, cat([xf(cyl(.075, .10, 'z' if not sw else 'x', (0, 0, 0), 10), f.R, W(a + (i + .5) * (b - a) / n, ye + dz + .012, e - sg * .03)) for i in range(n)]), node, uv=1.3, tess=0)
            if gut: s.gutter(W(a, ye - .02, e + sg * .06), W(b, ye - .02, e + sg * .06), node)
            if snowT: c = cover; mm = W(a, 0, 0); s.snow([W(a, ye + dz, e), W(b, ye + dz, e), W(b, yr + dz + .01, zm), W(a, yr + dz + .01, zm)], snowT, .28, .07, .33, node, keep=(lambda q, c=c: s._ragged(q, c, sg * (1 if not sw else -1))) if c < 1 else None)
        if snowT: C = [W(x, yr + dz + snowT * .75, zm) for x in np.linspace(a, b, 14)]; s.snowline(C, .42, .16, node)
        return yr
    def _ragged(s, q, c, sg):
        """trim the blanket irregularly near the eave so that tiles stay visible"""
        a, b, x, d = q.bounds; n = max(8, int((x - a) / .35)); u = np.linspace(a - .1, x + .1, n); e = s.r.uniform(0, 1, n); e = np.convolve(np.pad(e, 2, 'edge'), np.ones(3) / 3, 'valid')[1:-1]; e = np.interp(np.arange(n), np.arange(len(e)), e); H = d - b; lo = b + H * (1 - c) * 2 * e; return Polygon([(x + .2, d + .2), (a - .2, d + .2)] + list(zip(u, lo)))
    def hip_roof(s, x0, x1, z0, z1, y, pitch, over=.9, tilemat='M:rooftile', wood='M:wood_dark', snowT=.17, th=.09, node=None, cover=.9, tess=None, gut=True):
        k = math.tan(math.radians(pitch)); a, b, c, d = x0 - over, x1 + over, z0 - over, z1 + over; ye = y; hw = min(b - a, d - c) / 2; yr = ye + hw * k; R0, R1 = ((a + hw, (c + d) / 2), (b - hw, (c + d) / 2)) if b - a >= d - c else (((a + b) / 2, c + hw), ((a + b) / 2, d - hw)); e = ye + th; r = yr + th; A, B, C, D = (a, e, d), (b, e, d), (b, e, c), (a, e, c); r0, r1 = (R0[0], r, R0[1]), (R1[0], r, R1[1]); F_ = [[A, B, r1, r0], [B, C, r1], [C, D, r0, r1], [D, A, r0]] if b - a >= d - c else [[A, B, r1], [B, C, r0, r1], [C, D, r0], [D, A, r1, r0]]
        for q in F_:
            s.plane(tilemat, q, tess, node); p0, p1 = A_(q[0], float), A_(q[1], float); n = int(np.linalg.norm(p1 - p0) / .24); L = (p1 - p0) / n; ax = 'z' if abs(L[0]) > abs(L[2]) else 'x'; s.put(tilemat, cat([cyl(.075, .10, ax, tuple(p0 + L * (i + .5) + [0, .012, 0]), 10) for i in range(n)]), node, uv=1.3, tess=0); o = (p0 + p1) / 2 - A_([(a + b) / 2, e, (c + d) / 2]); o[1] = 0; o /= np.linalg.norm(o); s.gutter(p0 + o * .06 - [0, .11, 0], p1 + o * .06 - [0, .11, 0], node) if gut else None
            if snowT: s.snow(q, snowT, .3, .08, .36, node, keep=lambda z: s._ragged(z, cover, 1))
        s.put(wood, cbox(b - a, .10, .05, ((a + b) / 2, ye + .04, d - .01)), node); s.put(wood, cbox(b - a, .10, .05, ((a + b) / 2, ye + .04, c + .01)), node); [s.put(wood, cbox(.05, .10, d - c, (x, ye + .04, (c + d) / 2)), node) for x in (a + .01, b - .01)]; s.put(wood, pY(sbox(a, c, b, d).difference(sbox(x0 + .1, z0 + .1, x1 - .1, z1 - .1)), ye - .02, ye), node)
        for p, q in ((A, r0 if b - a >= d - c else r1), (B, r1), (C, r1 if b - a >= d - c else r0), (D, r0), (r0, r1)):
            if np.linalg.norm(A_(p) - A_(q)) > .1: s.put(tilemat, tube([A_(p) + [0, .02, 0], A_(q) + [0, .02, 0]], .085, 9), node, ang=60, uv=1.3); s.snowline([A_(p) + (A_(q) - A_(p)) * t + [0, snowT * .8, 0] for t in np.linspace(.08, 1, 14)], .34, .13, node) if snowT else None
        return yr
    def gutter(s, a, b, node=None, r=.062, mat='P:4b3f38:.5:.3'):
        a, b = A_(a, float), A_(b, float); sec = [(math.cos(t) * r, math.sin(t) * r) for t in np.linspace(math.pi, 2 * math.pi, 8)]; sec += [(x * .9, y * .9) for x, y in sec[::-1]]; P, T = tube([a, b], 1., sec=sec, up=(0, 1, 0)); s.put(mat, (P, T), node, ang=50, uv=1.)
    def pipe(s, pts, r=.045, mat='P:4b3f38:.5:.3', node=None): s.put(mat, tube(curve([tuple(p) for p in pts], 5) if len(pts) > 2 else pts, r, 10), node, ang=60, uv=1.)
    def chimney(s, x, z, y0, y1, w=.62, mat='M:brick', snow=True, node=None): s.put(mat, cbox(w, y1 - y0, w, (x, (y0 + y1) / 2, z)), node); s.put('M:concrete', bevel(cbox(w + .16, .10, w + .16, (x, y1 + .05, z)), .015, 1), node); [s.put('M:brick', cbox(.12, .20, .12, (x + a * (w / 2 - .08), y1 + .20, z + b * (w / 2 - .08))), node) for a in (-1, 1) for b in (-1, 1)]; s.put('M:concrete', bevel(cbox(w + .10, .06, w + .10, (x, y1 + .33, z)), .01, 1), node); s.snow([(x - w / 2 - .05, y1 + .36, z - w / 2 - .05), (x - w / 2 - .05, y1 + .36, z + w / 2 + .05), (x + w / 2 + .05, y1 + .36, z + w / 2 + .05), (x + w / 2 + .05, y1 + .36, z - w / 2 - .05)], .13, .2, .03, .15, node) if snow else None
    # ------------------------------------------------ metalwork, stairs
    def belly_rail(s, path, y, h=.95, sp=.125, belly=.13, mat='P:2b2523:.55:.6', node=None, side=1, snow=True, col=True, scroll=True):
        """pot-bellied wrought iron along a horizontal polyline [(x, z)]; side: +1 bulges to the left of travel"""
        P = A_(path, float); r = .0085
        for i in range(len(P) - 1):
            a, b = P[i], P[i + 1]; L = np.linalg.norm(b - a); d = (b - a) / L; nr = A_([d[1], -d[0]]) * side; n = max(2, int(L / sp)); f = lambda t, o, v: (a[0] + d[0] * t + nr[0] * o, y + v, a[1] + d[1] * t + nr[1] * o); bars = []
            for k in range(n + 1): t = L * k / n; pr = [(0, .03), (.05, .10), (belly, .26), (belly * .95, .40), (.045, .62), (.0, .80), (0, h)]; bars.append(tube(curve([f(t, *q) for q in pr], 3), r, 5))
            s.put(mat, cat(bars), node, ang=60, uv=1.)
            for v, q in ((.03, .014), (h * .82, .008), (h, .021)): s.put(mat, tube([f(-.01, 0, v), f(L + .01, 0, v)], 1., sec=[(-q, -.007), (q, -.007), (q, .007), (-q, .007)], up=(0, 1, 0)), node, uv=1.)
            if scroll:
                sc = []
                for k in range(n): t = L * (k + .5) / n; sc.append(tube([f(t + math.cos(q) * .034, 0, h * .91 + math.sin(q) * .034) for q in np.linspace(0, 5.6, 9)], .005, 4))
                s.put(mat, cat(sc), node, ang=60, uv=1.)
            if snow: s.snowline([f(t, 0, h) for t in np.linspace(.0, L, max(4, int(L / .22)))], .055, .055, node)
            if col: s.col(pt(barx(a, b, y, h + .05, .06)))
    def bar_fence(s, a, b, y, h=1.25, sp=.13, mat='P:4a2c22:.6:.4', node=None, tops=(.12, .04), snow=True, col=True, yb=None):
        a, b = A_(a, float), A_(b, float); L = np.linalg.norm(b - a); d = (b - a) / L; n = max(1, int(L / sp)); yb = y if yb is None else yb; yy = lambda t: y + (yb - y) * t / L; f = lambda t, v, o=0: (a[0] + d[0] * t - d[1] * o, yy(t) + v, a[1] + d[1] * t + d[0] * o); s.put(mat, cat([tube([f(L * (k + .5) / n, .04), f(L * (k + .5) / n, h + tops[k % 2])], 1., sec=[(-.011, -.011), (.011, -.011), (.011, .011), (-.011, .011)]) for k in range(n)]), node, uv=1.)
        for v in (.16, h - .10): s.put(mat, tube([f(0, v, .014), f(L, v, .014)], 1., sec=[(-.020, -.006), (.020, -.006), (.020, .006), (-.020, .006)], up=(-d[1], 0, d[0])), node, uv=1.); s.snowline([f(t, v + .02, .014) for t in np.linspace(0, L, max(4, int(L / .3)))], .03, .025, node) if snow else None
        if col: s.col(pt(barx(a, b, y, h + .2, .06, yb)))
    def stairs(s, f, w, n, rise, run, tread='M:pavers', side='M:stone_clad', node=None, snow=True, solid=True):
        """climbs towards -w (away from the viewer) from the frame origin; u centred"""
        for i in range(n):
            y = rise * (i + 1); s.loc(f, side if solid else tread, cbox(w, y - .05, run, (0, (y - .05) / 2, -run * (i + .5))), node, tess=.6) if solid else None; s.loc(f, tread, bevel(cbox(w + .05, .05, run + .035, (0, y - .025, -run * (i + .5) + .017)), .010, 2), node, tess=0)
            if snow and i % 1 == 0:
                for sg in (-1, 1): u = sg * (w / 2 - s.r.uniform(.10, .18)); ww = s.r.uniform(.16, .30); s.snow([f.p(u - sg * ww, y, -run * i - .03), f.p(u + sg * .12, y, -run * i - .03), f.p(u + sg * .12, y, -run * (i + 1) + .0), f.p(u - sg * ww * .6, y, -run * (i + 1))], s.r.uniform(.05, .10), .12, .02, .10, node)
        s.col(f(pX(pol([(.02, 0), (-run * n, rise * n), (-run * n, 0)]), -w / 2, w / 2))); return rise * n
    # ------------------------------------------------ ground
    def terrain(s, x0, x1, z0, z1, res, H, mask, hole=None, node=None, name='GROUND', col=True, colres=None):
        """height field; mask(X, Z) -> fresh, packed, slush, ice (0..1). uv = (packed, slush), colour alpha free, uv2 = (ice, fresh)"""
        nx, nz = int(round((x1 - x0) / res)), int(round((z1 - z0) / res)); X, Z = np.meshgrid(np.linspace(x0, x1, nx + 1), np.linspace(z0, z1, nz + 1), indexing='ij'); Y = H(X, Z); f, p, sl, ic = mask(X, Z); n1 = nz + 1; i, j = np.meshgrid(np.arange(nx), np.arange(nz), indexing='ij'); q = (i * n1 + j).ravel(); T = np.concatenate([np.stack([q, q + 1, q + n1 + 1], 1), np.stack([q, q + n1 + 1, q + n1], 1)]); P = np.stack([X, Y, Z], -1).reshape(-1, 3)
        if hole is not None: from shapely import contains_xy; c = P[T].mean(1); T = T[~contains_xy(hole, c[:, 0], c[:, 2])]
        d = np.stack([p, sl], -1).reshape(-1, 2); t = cKDTree(P[:, [0, 2]]); C0 = P[T].reshape(-1, 3); ib = ic.reshape(-1)[t.query(C0[:, [0, 2]])[1]]; s.put(name, (P, T), node, ang=89, uvf=lambda C, n: d[t.query(C.reshape(-1, 3)[:, [0, 2]])[1]].reshape(len(C), 3, 2)); s.nodes[node or s.nd]['parts'][-1][5] = ib
        if col: k = max(1, int(round((colres or res) / res))); s.col((P, T))
    # ------------------------------------------------ export
    def export(s, path, nav=None):
        s.save(path); P = np.concatenate(s.cP); T = np.concatenate(s.cT); K = np.round(P / 1e-3).astype(np.int64); _, fi, inv = np.unique(K, axis=0, return_index=True, return_inverse=True); T = inv.reshape(-1)[T]; T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]; P = P[fi]; b = path[:-4]; open(b + '.col.bin', 'wb').write(struct.pack('<II', len(P), len(T)) + P.astype('<f4').tobytes() + T.astype('<u4').tobytes()); json.dump(dict(marks=s.marks, lights=s.lights, doors=s.boxes, **s.info), open(b + '.json', 'w'), ensure_ascii=False, separators=(',', ':')); return P, T
def barx(a, b, y, h, t, yb=None):
    a, b = A_(a, float), A_(b, float); d = b - a; L = np.linalg.norm(d); d /= L; n = A_([-d[1], d[0]]) * t / 2; yb = y if yb is None else yb; q = [(a - n, y), (a + n, y), (b + n, yb), (b - n, yb)]; P = [(p[0], yy, p[1]) for p, yy in q] + [(p[0], yy + h, p[1]) for p, yy in q]; return Manifold.hull_points(np.array(P))
def noise2(x, z, f=1., seed=0):
    """cheap smooth value noise 0..1"""
    r = np.random.default_rng(seed); G = r.random((64, 64)); u, v = np.asarray(x) * f % 64, np.asarray(z) * f % 64; i, j = np.floor(u).astype(int) % 64, np.floor(v).astype(int) % 64; a, b = u - np.floor(u), v - np.floor(v); a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b); i1, j1 = (i + 1) % 64, (j + 1) % 64; return (G[i, j] * (1 - a) + G[i1, j] * a) * (1 - b) + (G[i, j1] * (1 - a) + G[i1, j1] * a) * b
def fbm(x, z, f=1., seed=0, o=4): return sum(noise2(x, z, f * 2 ** k, seed + k) * .5 ** k for k in range(o)) / sum(.5 ** k for k in range(o))
