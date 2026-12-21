"""Six original outhouse creatures, sculpted as signed-distance bodies -> polygonised, wrinkled, skinned to their own skeletons.
usage: creatures.py OUT [names]   Frame: metres, Y up, facing +Z, +X = its left. Bones rest with identity rotation."""
import sys, json, math, numpy as np
from scipy import sparse
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from glb import GLB, normals
A_ = lambda *a: np.asarray(a if len(a) > 1 else a[0], np.float32); nz = lambda v: A_(v) / np.linalg.norm(v); sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def smin(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def hsh(i, seed): q = np.sin(i[:, 0] * 127.1 + i[:, 1] * 311.7 + i[:, 2] * 74.7 + seed * 17.13) * 43758.5453; return q - np.floor(q)
def vn(P, f, seed=0):
    q = P * f; i = np.floor(q); u = q - i; u = u * u * u * (u * (u * 6 - 15) + 10); r = 0.
    for k in range(8): o = A_(k & 1, k >> 1 & 1, k >> 2 & 1); r = r + np.prod(np.where(o > 0, u, 1 - u), 1) * hsh(i + o, seed)
    return r
def fbm(P, f, seed=0, n=4): return sum(vn(P, f * 2.03 ** i, seed + i) * .5 ** i for i in range(n)) / sum(.5 ** i for i in range(n))
def cell(P, n, seed, box):
    """cellular folds: 0 on the creases, 1 on the pads"""
    lo, hi = box; r = np.random.default_rng(seed); t = cKDTree(lo + r.random((n, 3)) * (hi - lo)); d, _ = t.query(P, k=2); return d[:, 1] - d[:, 0], d[:, 0]
class Body:
    def __init__(s, name): s.name = name; s.B = []; s.bi = {}; s.pr = []; s.sub = []; s.eyes = []; s.mouths = []; s.legs = []; s.arms = []; s.spine = []; s.hit = []; s.extra = []; s.hard = []; s.web = []
    def bone(s, n, par, head, tail=None): s.bi[n] = len(s.B); s.B.append(dict(n=n, p=s.bi[par] if par else -1, h=A_(head), t=None if tail is None else A_(tail))); return n
    # --- implicit parts, each owned by a bone
    def cap(s, b, a, c, ra, rb, k=.06): s.pr.append(('c', s.bi[b], A_(a), A_(c), ra, rb, k))
    def ell(s, b, c, r, k=.10, R=None): s.pr.append(('e', s.bi[b], A_(c), A_(r), R, 0, k))
    def tube(s, b, pts, rs, k=.05):
        for i in range(len(pts) - 1): s.cap(b if isinstance(b, str) else b[min(i, len(b) - 1)], pts[i], pts[i + 1], rs[i], rs[i + 1], k)
    def mouth(s, b, c, n, ru, rv, depth, shape='oval', up=(0, 1, 0), folds=3, nubs=14, bend=0., tube=.030, wob=0.):
        n = nz(n); u = nz(np.cross(up, n)); v = np.cross(n, u); s.mouths.append(dict(b=b, c=A_(c), n=n, u=u, v=v, ru=ru, rv=rv, d=depth, sh=shape, folds=folds, nubs=nubs, bend=bend, tube=tube, wob=wob))
    def eye(s, b, c, r, n=None): s.eyes.append(dict(b=b, c=A_(c), r=r, n=None if n is None else nz(n)))
    def limb(s, kind, name, par, pts, rs, k=.05, foot=None, phase=0., side=0):
        """chain of bones along pts; the last point is the foot / hand tip"""
        nm = []; p = par
        for i in range(len(pts) - 1): nm.append(s.bone(f'{name}{i}', p, pts[i], pts[i + 1])); p = nm[-1]; s.cap(nm[-1], pts[i], pts[i + 1], rs[i], rs[i + 1], k); s.ell(nm[-1], pts[i], (rs[i] * 1.12,) * 3, k)
        (s.legs if kind == 'leg' else s.arms).append(dict(bones=nm, tip=[round(float(x), 4) for x in pts[-1]], phase=phase, side=side)); return nm
    def claws(s, b, base, d, n, L, r, spread=.5, up=(0, 1, 0), curl=.25):
        d = nz(d); w = nz(np.cross(up, d)); base = A_(base)
        for i in range(n):
            a = (i - (n - 1) / 2) * spread; e = d * math.cos(a) + w * math.sin(a); m = base + e * L * .55 + A_(up) * L * curl; t = base + e * L - A_(up) * L * .10; s.cap(b, base, m, r, r * .75, .03); s.cap(b, m, t, r * .75, r * .5, .02); s.hard.append((b, t - e * r * .4, e * .8 - A_(up) * .35, r * .55, L * .42))
    # --- field
    @staticmethod
    def prim(P, q):
        if q[0] == 'c': a, c, ra, rb = q[2:6]; d = c - a; t = np.clip(((P - a) @ d) / max(d @ d, 1e-9), 0, 1); return np.linalg.norm(P - a - t[:, None] * d, axis=1) - (ra + (rb - ra) * t)
        c, r, R = q[2:5]; X = P - c; X = X @ A_(R) if R is not None else X; k0 = np.linalg.norm(X / r, axis=1); k1 = np.linalg.norm(X / (r * r), axis=1); return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
    def local(s, P, m): X = P - m['c']; return X @ m['u'], X @ m['v'], X @ m['n']
    @staticmethod
    def rho(m, a, b):
        if m['sh'] == 'tri':
            q = [np.abs(a) * 0 + (a * math.sin(t) + b * math.cos(t)) / m['ru'] * 1.55 for t in (math.pi, math.pi + 2.094, math.pi - 2.094)]; mx = np.maximum(np.maximum(q[0], q[1]), q[2]); return np.maximum(mx, np.hypot(a, b) / m['ru'] * .8)
        b = b + m['bend'] * (a * a) / max(m['ru'], 1e-6); th = np.arctan2(b, a); w = 1 + m['wob'] * (np.sin(3 * th + 1) * .5 + np.sin(5 * th) * .3); return np.sqrt((a / m['ru']) ** 2 + (b / m['rv']) ** 2) / w
    def field(s, P, parts=False):
        d = None; W = []
        for q in s.pr:
            e = s.prim(P, q); d = e if d is None else smin(d, e, q[6]); W.append(e) if parts else None
        for m in s.mouths:
            a, b, n = s.local(P, m); r = s.rho(m, a, b); rm = min(m['ru'], m['rv']); near = (np.abs(n) < m['d'] + .25) & (r < 2.6)
            if not near.any(): continue
            sc = 1 - .62 * np.clip(-n / m['d'], 0, 1) ** .8; f = np.maximum((r - sc) * rm, -n - m['d']); f = np.where(near, f, 1.); k = min(.05, rm * .35); h = np.maximum(k - np.abs(d + f), 0) / k; d = np.maximum(d, -f) + h * h * k * .25   # smooth subtraction
            th = np.arctan2(b, a)
            for i in range(m['folds']): si = -m['d'] * (.02 + .85 * i / m['folds']); ci = 1.02 - .62 * (-si / m['d']) ** .8; tb = m['tube'] * (1 - .16 * i) * (1 + .22 * np.sin(th * (9 + 2 * i) + i)); g = np.sqrt(((r - ci) * rm) ** 2 + (n - si + .012 * np.sin(th * 5 + i * 2)) ** 2) - tb; d = np.where(near, smin(d, g, .022), d)
        for e in s.eyes:
            q = np.linalg.norm(P - e['c'], axis=1)
            if (q < .3).any(): d = smin(d, q - e['r'] * 1.42, e['r'] * 1.1); f = np.linalg.norm(P - e['c'] - e['n'] * e['r'] * .30, axis=1) - e['r'] * 1.10; k = e['r'] * .4; h = np.maximum(k - np.abs(d + f), 0) / k; d = np.maximum(d, -f) + h * h * k * .25
        return (d, W) if parts else d
    def seat_eyes(s):
        """drop every eye on the skin below it and point it outwards"""
        ev, s.eyes = s.eyes, []; mm, s.mouths = s.mouths, []
        for e in ev:
            p = e['c'][None].copy()
            for _ in range(14): d = s.field(p); g = s.grad(p); p = p - g * d[:, None] * .8
            g = s.grad(p)[0]; e['c'] = p[0] - g * e['r'] * .25; e['n'] = nz(g + (0 if e['n'] is None else e['n'] * .8))
        s.eyes = ev; s.mouths = mm
        for m in mm:   # mouth plane sits on the skin
            p = m['c'][None].copy(); s.mouths = []; s.eyes = []
            for _ in range(20): d = s.field(p); p = p - m['n'][None] * np.clip(d, -.05, .05)[:, None]
            m['c'] = p[0] + m['n'] * m.get('lift', .0)
        s.mouths = mm; s.eyes = ev
    def grad(s, P, h=.004): g = np.stack([s.field(P + A_(np.eye(3)[i]) * h) - s.field(P - A_(np.eye(3)[i]) * h) for i in range(3)], 1); return g / np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-9)
    # --- polygonise
    def build(s, vox=.016, wr=.012, cn=900, seed=1, paint=None, ridge=.0):
        s.seat_eyes(); pts = [q[2] for q in s.pr] + [q[3] for q in s.pr if q[0] == 'c']; pad = .5; lo, hi = np.min(pts, 0) - pad, np.max(pts, 0) + pad; ax = [np.arange(lo[i], hi[i], vox, np.float32) for i in range(3)]; n = [len(a) for a in ax]
        # coarse pass first so that only cells near the skin are evaluated finely
        c = 5; ca = [a[::c] for a in ax]; G = np.stack(np.meshgrid(*ca, indexing='ij'), -1).reshape(-1, 3); D = s.field(G).reshape([len(a) for a in ca]); F = np.full(n, 1., np.float32); idx = np.stack(np.meshgrid(*[np.arange(k) for k in n], indexing='ij'), -1).reshape(-1, 3); ci = np.minimum((idx + c // 2) // c, np.array(D.shape) - 1); dc = D[ci[:, 0], ci[:, 1], ci[:, 2]]; near = np.abs(dc) < vox * c * 1.5 + .03; Q = idx[near] * vox + lo; F.reshape(-1)[~near] = np.sign(dc[~near]) * .5; F.reshape(-1)[near] = np.concatenate([s.field(q) for q in np.array_split(Q.astype(np.float32), 12)])
        V, T, _, _ = marching_cubes(F, 0., spacing=(vox,) * 3); V = (V + lo).astype(np.float32); T = T[:, ::-1] if (np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]) * s.grad(V[T].mean(1)[:]) if False else np.array([1.])).sum() < 0 else T
        nn = normals(V, T); 
        if (nn[::97] * s.grad(V[::97])).sum() < 0: T = T[:, ::-1]
        nv = len(V); E = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); Aj = sparse.coo_matrix((np.ones(len(E) * 2), (np.r_[E[:, 0], E[:, 1]], np.r_[E[:, 1], E[:, 0]])), (nv, nv)).tocsr(); Aj.data[:] = 1; dg = np.maximum(np.asarray(Aj.sum(1)).ravel(), 1)[:, None]; L = lambda X: Aj @ X / dg
        from scipy.sparse.csgraph import connected_components
        k, lab = connected_components(Aj); big = np.bincount(lab).argmax(); keep = lab == big; re = np.cumsum(keep) - 1; T = re[T[keep[T].all(1)]]; V = V[keep]; nv = len(V); Aj = Aj[keep][:, keep]; dg = dg[keep]
        for _ in range(4): V = V + .5 * (L(V) - V); V = V - .52 * (L(V) - V)
        N = normals(V, T); d, W = s.field(V, True); box = (lo, hi); wv = lambda f, a, k: a * (np.stack([vn(V, f, k), vn(V, f, k + 1), vn(V, f, k + 2)], 1) - .5); f2, f1 = cell((V + wv(6, .10, 5) + wv(17, .04, 8)) * [1, 1.5, 1], cn * 4, seed, box); crease = (1 - sm(0, .020, f2)) * sm(.30, .62, fbm(V, 3.1, seed + 9)); wr1 = np.abs(fbm(V + wv(5, .12, 11), 11., seed + 2, 2) - .5) * 2; crease = np.maximum(crease, (1 - sm(.02, .10, wr1)) * .75 * sm(.35, .6, fbm(V, 2.6, seed + 12))); fine, _ = cell(V, cn * 9, seed + 1, box); fold = np.abs(fbm(V * [1, 2.2, 1], 5., seed) - .5) * 2; md = np.zeros(nv); mo = np.zeros(nv); em = np.full(nv, 9.)
        for m in s.mouths: a, b, w = s.local(V, m); r = s.rho(m, a, b); ins = (np.abs(w) < m['d'] + .12) & (r < 1.25); md = np.maximum(md, np.where(ins, sm(.02, -m['d'] * .9, w) * (1 - sm(1.05, 1.25, r)), 0)); mo = np.maximum(mo, np.where(np.abs(w) < .3, 1 - sm(1.0, 1.7, r), 0))
        for e in s.eyes: em = np.minimum(em, np.linalg.norm(V - e['c'], axis=1) / e['r'])
        ed = sm(1.5, 2.4, em); amp = ed * (1 - .75 * mo); h = (-crease * wr + (sm(0, .02, fine) - .5) * wr * .22 + (.5 - fold) * wr * .9 + ridge * (sm(.55, .8, fbm(V * [1, 1, .25], 9., seed + 3)) - .4) * wr * 2); V = V + N * (h * amp)[:, None]; N = normals(V, T)
        ao = np.ones(nv)
        for k, hh in enumerate((.02, .05, .11, .2)): ao -= np.clip(hh - s.field(V + N * hh), 0, hh) / hh * (.34, .26, .22, .18)[k]
        ao = np.clip(ao, .08, 1) * (1 - .35 * crease * amp); ao = np.asarray(L(ao[:, None])).ravel() * .5 + ao * .5
        nb = len(s.B); S = np.zeros((nv, nb))
        for q, e in zip(s.pr, W): S[:, q[1]] = np.maximum(S[:, q[1]], np.exp(-np.maximum(e + .008, 0) / .030))
        for _ in range(6): S = .4 * S + .6 * (Aj @ S / dg)
        J = np.argsort(-S, 1)[:, :4]; w4 = np.take_along_axis(S, J, 1); w4[w4 < .03 * w4[:, :1]] = 0; w4 /= w4.sum(1, keepdims=True)
        tint, thin, wet = paint(V, N, dict(crease=crease, fold=fold, mo=mo, md=md, em=em, n=lambda f, k=0: fbm(V, f, seed + 20 + k), S=S, f1=f1)); tint = np.clip(tint, 0, 1); dk = md[:, None]; tint = tint * (1 - dk * .82) + A_(.10, .02, .025) * dk * .82; wet = np.clip(np.maximum(wet, mo * .9 + .5 * (1 - ed)), 0, 1)
        # hard parts: claws and denticles, rigid on their bone
        VV, NN, TT, CC, TI, JJ, WW = [V], [N], [T], [np.stack([ao, thin, wet, np.ones(nv)], 1)], [np.c_[tint, np.zeros(nv)]], [J], [w4]; off = nv; MO = self_m = []; root = []
        def cone(b, base, dr, r, L, col, m=None):
            nonlocal off; dr = nz(dr); x = nz(np.cross(dr, (0.31, .9, .2))); y = np.cross(dr, x); p = []; ns = 7
            for j in range(5): t = j / 4; c_ = A_(base) + dr * L * t + x * L * .16 * t * t; rr = r * (1 - t) ** .8; p += [c_ + (x * math.cos(2 * math.pi * i / ns) + y * math.sin(2 * math.pi * i / ns)) * rr for i in range(ns)]
            p = A_(p); t_ = A_([[j * ns + i, j * ns + (i + 1) % ns, (j + 1) * ns + i] for j in range(4) for i in range(ns)] + [[j * ns + (i + 1) % ns, (j + 1) * ns + (i + 1) % ns, (j + 1) * ns + i] for j in range(4) for i in range(ns)]).astype(int); VV.append(p); NN.append(normals(p, t_)); TT.append(t_ + off); k = len(p); q = np.repeat(np.linspace(.45, 1, 5), ns); CC.append(np.stack([q, 0 * q, 0 * q + .75, 0 * q + 1], 1)); TI.append(np.c_[A_(col) * (.55 + .45 * q[:, None]), 0 * q]); JJ.append(np.tile([b, 0, 0, 0], (k, 1))); WW.append(np.tile([1., 0, 0, 0], (k, 1))); root.append((off, k, A_(base))); off += k
        for b, base, dr, r, L_ in s.hard: cone(s.bi[b], base, dr, r, L_, (.20, .17, .13))
        rr_ = np.random.default_rng(seed)
        for m in s.mouths:
            for i in range(min(m['folds'], 2)):
                si = -m['d'] * (.10 + .55 * i / max(m['folds'], 1)); c0 = 1.0 - .62 * (-si / m['d']) ** .8; nn_ = m['nubs'] - 3 * i
                for j in range(nn_):
                    th = 2 * math.pi * (j + .5 * i + rr_.uniform(-.2, .2)) / nn_; a, b = math.cos(th), math.sin(th); lo_, hi_ = 0., 3.
                    for _ in range(22): md_ = (lo_ + hi_) / 2; q = s.rho(m, A_([a * m['ru'] * md_]), A_([b * m['rv'] * md_]))[0]; lo_, hi_ = (md_, hi_) if q < c0 * .97 else (lo_, md_)
                    p = m['c'] + m['u'] * a * m['ru'] * lo_ + m['v'] * b * m['rv'] * lo_ + m['n'] * si; dr = -(m['u'] * a + m['v'] * b) * .8 + m['n'] * .45; sz = min(m['ru'], m['rv']) * rr_.uniform(.16, .27) * (1 - .25 * i); cone(s.bi[m['b']], p, dr, sz * .26, sz, (.72, .64, .47))
        V0 = np.concatenate(VV); N0 = np.concatenate(NN); T0 = np.concatenate(TT)
        # morphs: open mouths, swelling membrane
        def disp(X, kind):
            D = np.zeros_like(X)
            for i, m in enumerate(s.mouths):
                if kind == 'open' and i > 0 or kind == 'open2' and i != 1: continue
                a, b, w = s.local(X, m); r = s.rho(m, a, b); rm = min(m['ru'], m['rv']); g = np.where(w > -m['d'] * 1.4, 1, 0) * np.exp(-np.maximum(w, 0) / .12)
                if kind == 'swell': D += m['n'] * (np.exp(-((r - 1.25) / .55) ** 2) * rm * .32 * np.exp(-(w / .22) ** 2))[:, None]
                else:
                    rad = (m['u'][None] * (a / m['ru'] ** 2 * m['rv'] if m['sh'] == 'oval' and m['ru'] > m['rv'] * 1.6 else a / max(m['ru'], 1e-6))[:, None] + m['v'][None] * (b / m['rv'])[:, None]); rad = rad / np.maximum(np.linalg.norm(rad, axis=1, keepdims=True), 1e-6); q = np.where(r < 1, np.clip(r, 0, 1) ** .6, np.exp(-((r - 1) / .75) ** 2)); D += rad * (q * rm * .42 * g)[:, None] + m['n'] * (np.exp(-((r - 1.05) / .35) ** 2) * rm * .16 * g - np.exp(-(r / .8) ** 2) * m['d'] * .15 * g)[:, None]
            return D
        MR = []
        for kd in ['open'] + (['open2'] if len(s.mouths) > 1 else []) + ['swell']:
            D = disp(V0, kd)
            for o, k, b in root: D[o:o + k] = disp(b[None], kd)
            D[np.linalg.norm(D, axis=1) < 4e-4] = 0; MR.append((kd, D.astype(np.float32), (normals(V0 + D, T0) - normals(V0, T0)).astype(np.float32)))
        s.out = dict(V=V0, N=N0, T=T0, C=np.concatenate(CC), TI=np.concatenate(TI), J=np.concatenate(JJ), W=np.concatenate(WW), M=MR); return s
    def eyeballs(s):
        """UV sphere per eye; _EYE = bind centre + index, gaze is resolved in the shader"""
        V, N, T, EY, J = [], [], [], [], []; nu, nw = 20, 12; o = 0
        for i, e in enumerate(s.eyes):
            th = np.linspace(0, math.pi, nw + 1); ph = np.linspace(0, 2 * math.pi, nu + 1); t, p = np.meshgrid(th, ph, indexing='ij'); D = np.stack([np.sin(t) * np.cos(p), np.cos(t), np.sin(t) * np.sin(p)], -1).reshape(-1, 3); c = e['c'] + e['n'] * e['r'] * .30; V.append(c + D * e['r'] * 1.02); N.append(D); q = [(a * (nu + 1) + b, a * (nu + 1) + b + 1, (a + 1) * (nu + 1) + b) for a in range(nw) for b in range(nu)] + [(a * (nu + 1) + b + 1, (a + 1) * (nu + 1) + b + 1, (a + 1) * (nu + 1) + b) for a in range(nw) for b in range(nu)]; T.append(np.array(q) + o); k = len(D); EY.append(np.tile([*c, i], (k, 1))); J.append(np.tile([s.bi[e['b']], 0, 0, 0], (k, 1))); o += k
        return dict(V=np.concatenate(V).astype(np.float32), N=np.concatenate(N), T=np.concatenate(T), E=np.concatenate(EY).astype(np.float32), J=np.concatenate(J))
    def save(s, p, info):
        g = GLB(); o = s.out; w = np.r_[1., 0, 0, 0]; H = [b['h'] for b in s.B]; ids = [g.node(b['n'], translation=[float(x) for x in (b['h'] - (H[b['p']] if b['p'] >= 0 else 0))]) for b in s.B]
        for i, b in enumerate(s.B):
            ch = [ids[j] for j, c in enumerate(s.B) if c['p'] == i]
            if ch: g.j['nodes'][ids[i]]['children'] = ch
        ib = np.tile(np.eye(4), (len(s.B), 1, 1)); ib[:, :3, 3] = -np.stack(H); g.j['skins'] = [dict(joints=ids, skeleton=ids[0], inverseBindMatrices=g.acc(ib.transpose(0, 2, 1).reshape(-1, 16).astype(np.float32), 'MAT4', 5126))]
        u8 = lambda a: np.clip(np.round(a * 255), 0, 255); pr = g.prim(o['V'], o['N'], o['T'], g.material('CREATURE', pbrMetallicRoughness={'roughnessFactor': .5}), jo=o['J'], we=o['W'], morphs=[(d, n) for _, d, n in o['M']]); pr['attributes']['COLOR_0'] = g.acc(u8(o['C']), 'VEC4', 5121, 34962, norm=True); pr['attributes']['_TINT'] = g.acc(u8(o['TI']), 'VEC4', 5121, 34962)
        m = g.mesh('body', [pr], [k for k, _, _ in o['M']]); e = s.eyeballs(); pe = g.prim(e['V'], e['N'], e['T'], g.material('CEYE', pbrMetallicRoughness={'roughnessFactor': .1}), jo=e['J'], we=np.tile(w, (len(e['V']), 1))); pe['attributes']['_EYE'] = g.acc(e['E'], 'VEC4', 5126, 34962); me = g.mesh('eyes', [pe]); r = g.node(s.name, True, children=[ids[0], g.node('body', mesh=m, skin=0), g.node('eyes', mesh=me, skin=0)]); g.save(p)
        R = lambda v: [round(float(x), 4) for x in v]
        return dict(bones=[[b['n'], b['p'], R(b['h'])] for b in s.B], legs=s.legs, arms=s.arms, spine=s.spine, mouths=[dict(b=m['b'], c=R(m['c']), n=R(m['n']), r=round(max(m['ru'], m['rv']), 3)) for m in s.mouths], eyes=[dict(b=x['b'], c=R(x['c'] + x['n'] * x['r'] * .3), n=R(x['n']), r=x['r']) for x in s.eyes], hit=s.hit, **info), len(o['T']), len(o['V'])
C = lambda h: A_([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])
def mx(a, b, t): t = np.clip(t, 0, 1)[:, None]; return a * (1 - t) + b * t
mir = lambda p: [(-x, y, z) for x, y, z in p]
# ================================================================= species
def side_maw():
    s = Body('side_maw'); s.bone('hips', None, (0, .74, -.42), (0, .86, -.05)); s.bone('spine', 'hips', (0, .84, -.10), (.05, .98, .28)); s.bone('chest', 'spine', (.05, .95, .24), (.10, .98, .62)); s.bone('hump', 'chest', (.32, 1.05, .22), (.45, 1.28, .20)); s.spine = ['hips', 'spine', 'chest']
    s.ell('hips', (0, .74, -.42), (.27, .24, .32), .16); s.ell('spine', (-.02, .82, -.02), (.40, .35, .42), .18); s.ell('chest', (.06, .88, .32), (.38, .33, .32), .18); s.ell('hump', (.36, 1.08, .20), (.27, .25, .28), .16); s.ell('hump', (.48, 1.24, .08), (.13, .13, .15), .10); s.ell('chest', (.06, .74, .55), (.22, .17, .16), .14); s.ell('hips', (.05, .60, -.66), (.12, .12, .17), .12); s.ell('spine', (-.24, .80, .0), (.24, .33, .34), .12)
    s.limb('leg', 'fl', 'chest', [(.50, .98, .28), (.86, .92, .40), (.80, .36, .74), (.76, .05, .86)], [.15, .095, .070, .055], .08, phase=0., side=1); s.limb('leg', 'fr', 'chest', [(-.26, .88, .42), (-.58, .82, .56), (-.52, .32, .80), (-.50, .05, .90)], [.12, .075, .058, .045], .07, phase=.5, side=-1); s.limb('leg', 'hl', 'hips', [(.20, .70, -.46), (.42, .64, -.30), (.38, .24, -.62), (.38, .05, -.52)], [.13, .085, .055, .050], .07, phase=.55, side=1); s.limb('leg', 'hr', 'hips', [(-.20, .70, -.46), (-.42, .60, -.34), (-.38, .22, -.64), (-.38, .05, -.54)], [.12, .080, .052, .048], .07, phase=.05, side=-1)
    for b, p, d in (('fl2', (.76, .06, .86), (0, 0, 1)), ('fr2', (-.50, .06, .90), (-.1, 0, 1)), ('hl2', (.38, .05, -.52), (.1, 0, 1)), ('hr2', (-.38, .05, -.54), (-.1, 0, 1))): s.claws(b, p, d, 3, .22 if 'f' in b else .15, .032 if b == 'fl2' else .024, .55)
    s.mouth('spine', (-.62, .82, .02), (-1, .06, .12), .29, .27, .30, folds=4, nubs=17, tube=.034, wob=.05)
    for c, r in (((.10, 1.18, .60), .062), ((-.06, 1.14, .66), .040), ((.26, 1.22, .50), .048), ((-.18, 1.12, .52), .055), ((.20, 1.02, .74), .034), ((.42, 1.42, .30), .044), ((-.02, 1.0, .72), .028), ((.58, 1.30, .24), .030)): s.eye('hump' if c[0] > .4 else 'chest', c, r, (0, .1, 1))
    r = np.random.default_rng(4)
    for i in range(9): a = r.uniform(-.9, .9); s.extra.append(a)
    for i, (x, z, h) in enumerate(((.10, -.30, .10), (.05, -.12, .14), (.10, .05, .13), (.34, -.02, .16), (.50, .02, .14), (.24, .02, .10))): s.hard.append(('hips' if z < -.2 else 'hump' if x > .2 else 'spine', (x, 1.02 if z < -.2 else 1.34 if x > .3 else 1.15, z), (.1, 1, -.7), .030, h * 1.5))
    s.hit = [['spine', [0, 0, .05], .42], ['chest', [.1, 0, .15], .40], ['hips', [0, 0, 0], .34], ['hump', [.05, .08, 0], .28]]
    def paint(V, N, q): b = mx(C('6c7050'), C('4c5238'), q['n'](3.)); b = mx(b, C('24281c'), q['crease'] * .55 + sm(.55, .8, N[:, 1]) * .35 * q['n'](6., 1)); am = sm(.60, .70, q['n'](4.2, 2)) * (1 - q['mo']); b = mx(b, C('b8791c'), am * .8); b = mx(b, C('8a4a48'), q['mo'] * .75); return b, am * .55 + q['mo'] * .35, .45 + .4 * q['crease']
    return s, dict(vox=.0165, wr=.014, cn=1500, seed=11, paint=paint, ridge=.6), dict(species='A', r=.62, h=1.35, len=1.7, eye=['e8b030', '2a1604', 0], glow=.5, speed=2.6, front=-1)
def stalker():
    s = Body('stalker'); s.bone('hips', None, (0, 1.06, 0), (0, 1.24, .01)); s.bone('spine', 'hips', (0, 1.24, .01), (0, 1.46, .02)); s.bone('chest', 'spine', (0, 1.44, .02), (.02, 1.66, .04)); s.bone('neck0', 'chest', (.02, 1.66, .03), (.09, 1.84, .07)); s.bone('neck1', 'neck0', (.09, 1.84, .07), (.21, 2.00, .13)); s.bone('neck2', 'neck1', (.21, 2.0, .13), (.36, 2.10, .22)); s.spine = ['hips', 'spine', 'chest', 'neck0', 'neck1', 'neck2']
    s.ell('hips', (0, 1.06, 0), (.13, .12, .095), .08); s.tube(['hips', 'spine', 'chest'], [(0, 1.06, 0), (0, 1.24, -.02), (0, 1.44, -.01), (0, 1.62, .0)], [.085, .070, .085, .10], .06); s.ell('chest', (0, 1.52, .02), (.17, .15, .115), .08); s.tube(['neck0', 'neck1', 'neck2'], [(.01, 1.64, .02), (.09, 1.84, .07), (.21, 2.0, .13), (.38, 2.12, .22)], [.075, .058, .060, .078], .05); s.ell('neck2', (.40, 2.13, .24), (.105, .085, .115), .05); s.cap('neck2', (.42, 2.10, .28), (.50, 2.02, .40), .050, .020, .05)
    for i in range(5):   # ribs
        y = 1.30 + i * .062; w = .115 + .028 * math.sin((i + .6) * .62)
        for sg in (-1, 1): s.tube('chest' if i > 2 else 'spine', [(sg * .02, y + .03, -.085), (sg * w, y + .01, -.02), (sg * w * .85, y - .03, .075), (sg * .045, y - .045, .125)], [.014, .018, .017, .013], .022)
    for sg, k in ((1, 1.), (-1, 1.06)):
        s.ell('chest', (sg * .19, 1.60, 0), (.075, .065, .07), .07); s.limb('arm', 'al' if sg > 0 else 'ar', 'chest', [(sg * .21, 1.59, 0), (sg * .31, 1.18 * k - .04, -.08), (sg * .34, .72, .10), (sg * .34, .56, .15)], [.050, .036, .026, .026], .05, side=sg); s.claws('al2' if sg > 0 else 'ar2', (sg * .34, .58, .145), (0, -.95, .3), 4, .26, .015, .22, (0, .3, .95), .12)
        s.limb('leg', 'll' if sg > 0 else 'lr', 'hips', [(sg * .10, 1.02, 0), (sg * .15, .62, .16), (sg * .14, .24, -.14), (sg * .14, .035, .02)], [.075, .048, .034, .034], .06, phase=0 if sg > 0 else .5, side=sg); s.claws('ll2' if sg > 0 else 'lr2', (sg * .14, .035, .03), (0, 0, 1), 3, .17, .018, .4)
    s.cap('chest', (0, 1.66, .13), (0, 1.50, .155), .020, .030, .04); s.mouth('spine', (0, 1.33, .20), (0, -.08, 1), .042, .185, .12, folds=3, nubs=22, tube=.016)
    E = [((.03, 1.80, .16), .021), ((.10, 1.78, .14), .015), ((.0, 1.74, .12), .013), ((.13, 1.94, .20), .026), ((.21, 1.90, .20), .016), ((.12, 2.02, .16), .014), ((.27, 2.10, .28), .030), ((.36, 2.04, .34), .020), ((.33, 2.18, .28), .017), ((.46, 2.16, .32), .024), ((.22, 1.66, .08), .020), ((.17, 1.68, .09), .013), ((-.20, 1.67, .07), .022), ((-.25, 1.62, .07), .014), ((-.15, 1.66, .10), .012), ((.42, 2.20, .20), .014)]
    for c, r in E: s.eye('chest' if c[1] < 1.7 else 'neck0' if c[1] < 1.84 else 'neck1' if c[0] < .2 else 'neck2', c, r, (0, 0, 1))
    s.hit = [['chest', [0, .05, 0], .24], ['spine', [0, .05, 0], .22], ['hips', [0, 0, 0], .22], ['neck1', [.05, .05, .05], .2], ['ll1', [0, -.1, 0], .13], ['lr1', [0, -.1, 0], .13]]
    def paint(V, N, q): b = mx(C('8d8a92'), C('5c5a68'), q['n'](3.)); b = mx(b, C('2c2834'), q['crease'] * .55 + sm(1.0, .1, V[:, 1]) * .45); b = mx(b, C('7a4a56'), q['mo'] * .8); v = sm(.62, .72, q['n'](7., 1)); b = mx(b, C('4a5a4a'), v * .4); return b, .25 + .3 * q['mo'], .55 + .2 * q['crease']
    return s, dict(vox=.0125, wr=.006, cn=2600, seed=21, paint=paint, ridge=.8), dict(species='B', r=.34, h=2.2, len=.6, eye=['c8f070', '101808', 1], glow=2.2, speed=1.7, front=1)
def bulwark():
    s = Body('bulwark'); s.bone('hips', None, (0, .58, -.22), (0, .64, .1)); s.bone('chest', 'hips', (0, .64, .08), (0, .6, .6)); s.bone('jaw', 'chest', (0, .44, .30), (0, .30, .66)); s.bone('back', 'hips', (0, .90, -.25), (0, 1.1, -.4)); s.spine = ['hips', 'chest']
    s.ell('hips', (0, .60, -.24), (.70, .40, .46), .2); s.ell('chest', (0, .64, .20), (.74, .40, .46), .2); s.ell('jaw', (0, .40, .40), (.60, .20, .34), .12); s.ell('back', (0, .84, -.52), (.27, .24, .26), .10)
    for i, (z, w, y) in enumerate(((.36, .70, .98), (.10, .78, 1.05), (-.16, .74, 1.02), (-.40, .60, .93))):   # overlapping armour folds
        R = A_([[1, 0, 0], [0, math.cos(-.32), -math.sin(-.32)], [0, math.sin(-.32), math.cos(-.32)]]); s.ell('chest' if z > .2 else 'back' if z < -.2 else 'hips', (.03 * (-1) ** i, y - .13, z), (w * .80, .13, .19), .05, R); [s.ell('chest' if z > .2 else 'hips', (sg * w * .74, y - .32, z), (.13, .24, .17), .06) for sg in (-1, 1)]
    for i, (sg, x, z, r, kx, ph) in enumerate(((1, .56, .40, .155, .22, 0.), (-1, .56, .44, .135, .20, .5), (1, .64, -.02, .125, .26, .66), (-1, .64, .02, .15, .24, .16), (1, .52, -.42, .15, .20, .33), (-1, .54, -.38, .12, .22, .83))): s.limb('leg', 'g%d' % i, 'chest' if z > .2 else 'hips', [(sg * x, .52, z), (sg * (x + kx), .44, z + .06), (sg * (x + kx - .04), .07, z + .10)], [r, r * .85, r * .95], .08, phase=ph, side=sg); s.claws('g%d1' % i, (sg * (x + kx - .04), .07, z + .14), (sg * .15, 0, 1), 3, .17, .045, .6, curl=.1)
    s.mouth('chest', (0, .44, .74), (0, .02, 1), .47, .145, .34, folds=4, nubs=30, tube=.034, wob=.04)
    for b, c, r, h in (('l0', (.40, 1.02, .46), .058, .20), ('l1', (-.30, 1.06, .48), .048, .26), ('l2', (.10, .98, .40), .042, .28), ('l3', (-.62, .92, .34), .044, .16), ('l4', (.66, .86, .26), .036, .14)): s.bone(b, 'chest', c, (c[0], c[1] + h, c[2])); t = (c[0] * 1.08, c[1] + h, c[2] + .10); s.tube(b, [c, t], [r * 1.5, r * 1.15], .06); s.ell(b, t, (r * 1.5,) * 3, .04); s.eye(b, (t[0], t[1] + .01, t[2] + r * 1.4), r, (0, 0, 1)); s.eye(b, (t[0] + r * 1.4, t[1] + .03, t[2] + .02), r * .55, (1, .3, .4)) if r > .045 else None
    s.hit = [['chest', [0, 0, .12], .62], ['hips', [0, 0, -.05], .60], ['back', [0, .05, -.15], .32]]
    def paint(V, N, q): b = mx(C('9a7a3e'), C('6e5a34'), q['n'](2.6)); pl = sm(.80, 1.0, V[:, 1]) * sm(.1, .5, N[:, 1]); b = mx(b, C('2e2c2a'), pl * .85 + q['crease'] * .5); b = mx(b, C('3a3632'), sm(.45, .1, V[:, 1]) * .8); b = mx(b, C('7c3c34'), q['mo'] * .7); g = np.exp(-(np.linalg.norm(V - [0, .90, -.66], axis=1) / .20) ** 2); b = mx(b, C('e0901c'), g); return b, g * 1. + q['mo'] * .3, .30 + .4 * q['crease']
    return s, dict(vox=.020, wr=.020, cn=700, seed=31, paint=paint, ridge=1.), dict(species='C', r=.86, h=1.25, len=1.5, eye=['d8842a', '140a04', 2], glow=.5, speed=1.25, front=1, weak=['back', [0, .04, -.30], .26])
def folded_spine():
    s = Body('folded_spine'); n = 9; Z = np.linspace(1.10, -1.25, n + 1); yy = lambda z: .50 + .10 * math.sin(z * 2.2 + .6); xx = lambda z: .10 * math.sin(z * 2.6); P = [(xx(z), yy(z) + (.16 if i == 0 else 0), z) for i, z in enumerate(Z)]; R = [.095, .125, .135, .15, .20, .185, .14, .125, .10, .05]
    order = [4, 3, 2, 1, 0]; s.bone('s4', None, P[4], P[3]); [s.bone('s%d' % i, 's%d' % (i + 1), P[i + 1], P[i]) for i in (3, 2, 1, 0)]; [s.bone('s%d' % i, 's%d' % (i - 1), P[i], P[i + 1]) for i in (5, 6, 7, 8)]; s.spine = ['s%d' % i for i in range(n)]
    for i in range(n): m = [(a + b) / 2 for a, b in zip(P[i], P[i + 1])]; r = (R[i] + R[i + 1]) / 2; s.ell('s%d' % i, m, (r * 1.10, r, .175), .05); s.cap('s%d' % i, P[i], P[i + 1], r * .62, r * .62, .05); s.ell('s%d' % i, (m[0], m[1] + r * .82, m[2] - .03), (r * .42, r * .42, .12), .05); s.hard.append(('s%d' % i, (m[0], m[1] + r * 1.12, m[2] - .06), (0, .8, -.6), .022, .10 + .05 * (i % 3)))
    s.ell('s0', (P[0][0], P[0][1] + .02, P[0][2] + .03), (.12, .13, .13), .06)
    k = 0
    for i, r0 in ((0, .034), (1, .045), (3, .05), (5, .05), (7, .042)):
        for sg in (-1, 1):
            j = i + (1 if sg > 0 else 0) if i not in (0,) else i; j = min(j, n - 1); b = P[j]; z = (P[j][2] + P[j + 1][2]) / 2; x = b[0] + sg * R[j] * .7; nm = 'g%d' % k; s.limb('leg', nm, 's%d' % j, [(x, b[1], z), (x + sg * .40, b[1] + .28, z + .10 * (1 if i < 3 else -1)), (x + sg * .56, .035, z + .16 * (1 if i < 3 else -1))], [r0 * 1.2, r0 * .8, r0 * .42], .05, phase=(k * .37) % 1, side=sg); e = (x + sg * .40, b[1] + .28, z + .10 * (1 if i < 3 else -1)); s.tube(nm + '1', [e, (e[0] + sg * .20, e[1] + .04, e[2] - .10), (e[0] + sg * .30, e[1] - .22, e[2] - .20)], [r0 * .6, r0 * .45, r0 * .2], .03); s.claws(nm + '1', (x + sg * .56, .04, z + .16 * (1 if i < 3 else -1)), (sg * .6, 0, .8), 2, .11, .014, .6); k += 1
    p0 = P[0]; s.mouth('s0', (p0[0], p0[1] + .03, p0[2] + .17), (0, .10, 1), .080, .030, .10, folds=2, nubs=14, tube=.012, bend=.7); pm = [(a + b) / 2 for a, b in zip(P[4], P[5])]; s.mouth('s4', (pm[0] + .24, pm[1] + .01, pm[2]), (1, .10, .1), .150, .135, .17, folds=3, nubs=15, tube=.020, wob=.10)
    for i, sg, dy, r in ((0, 1, .10, .024), (0, -1, .11, .030), (1, 1, .06, .032), (1, -1, .02, .022), (2, -1, .06, .036), (2, 1, .05, .024), (3, -1, .05, .028), (4, -1, .07, .040), (5, 1, .10, .026), (5, -1, .02, .030), (6, 1, .04, .030), (7, -1, .04, .024)): m = [(a + b) / 2 for a, b in zip(P[i], P[i + 1])]; s.eye('s%d' % i, (m[0] + sg * R[i] * 1.2, m[1] + dy, m[2]), r, (sg, .3, .3))
    s.hit = [['s%d' % i, [0, 0, 0], max(.22, R[i] + .08)] for i in (0, 2, 4, 6, 8)]
    def paint(V, N, q): b = mx(C('a08c84'), C('6a5a5c'), q['n'](3.4)); st = .5 + .5 * np.sin(V[:, 2] * 24.); b = mx(b, C('3a2c30'), q['crease'] * .6 + sm(.6, .9, st) * .45 * sm(-.2, .6, N[:, 1])); b = mx(b, C('8a3e44'), q['mo'] * .8); b = mx(b, C('d8c8b0'), sm(.0, -.8, N[:, 1]) * .35); return b, .30 + .3 * q['mo'], .5 + .3 * q['crease']
    return s, dict(vox=.0145, wr=.009, cn=2600, seed=41, paint=paint, ridge=.7), dict(species='D', r=.55, h=.95, len=2.5, eye=['e05a3a', '1a0606', 0], glow=.9, speed=2.4, front=1)
def runner():
    s = Body('runner'); s.bone('hips', None, (0, 1.06, -.18), (0, 1.16, .05)); s.bone('spine', 'hips', (0, 1.14, 0), (0, 1.30, .24)); s.bone('chest', 'spine', (0, 1.28, .22), (.06, 1.46, .52)); s.bone('lobe', 'chest', (.03, 1.42, .42), (.10, 1.52, .72)); s.bone('tail0', 'hips', (0, 1.04, -.34), (.03, 1.02, -.68)); s.bone('tail1', 'tail0', (.03, 1.02, -.68), (-.03, .92, -1.02)); s.spine = ['hips', 'spine', 'chest', 'lobe']
    s.ell('hips', (0, 1.05, -.18), (.17, .15, .19), .10); s.ell('spine', (.02, 1.17, .06), (.17, .15, .22), .12); s.ell('chest', (0, 1.32, .28), (.20, .17, .20), .12); s.tube('lobe', [(.03, 1.42, .42), (.08, 1.50, .60), (.10, 1.44, .76)], [.115, .085, .035], .08); s.tube(['tail0', 'tail1', 'tail1'], [(0, 1.04, -.30), (.03, 1.02, -.68), (-.03, .92, -1.02), (.0, .88, -1.2)], [.10, .055, .025, .010], .07)
    for sg in (1, -1):
        s.ell('chest', (sg * .20, 1.38, .30), (.095, .085, .10), .06); s.limb('arm', 'al' if sg > 0 else 'ar', 'chest', [(sg * .21, 1.36, .32), (sg * .36, 1.08, .36 if sg > 0 else .16), (sg * .31, .92, .64 if sg > 0 else .50), (sg * .28, .80, .78 if sg > 0 else .66)], [.052, .038, .032, .030], .05, side=sg); s.claws('al2' if sg > 0 else 'ar2', (sg * .28, .81, .77 if sg > 0 else .65), (0, -.45, .9), 2, .24, .021, .35, (0, .9, .45), .15)
        s.ell('hips', (sg * .17, 1.07, -.20), (.10, .11, .13), .07); s.limb('leg', 'll' if sg > 0 else 'lr', 'hips', [(sg * .16, 1.02, -.18), (sg * .22, .66, .16), (sg * .20, .30, -.30), (sg * .19, .04, -.06)], [.100, .060, .036, .032], .07, phase=0 if sg > 0 else .5, side=sg); s.claws('ll2' if sg > 0 else 'lr2', (sg * .19, .04, -.05), (0, 0, 1), 2, .23, .022, .5)
        for q, b in (([(sg * .20, 1.30, .22), (sg * .30, 1.10, .14)], 'chest'), ) if sg < 0 else (): [s.cap(b, tuple(A_(q[0]) * (1 - t) + A_(q[1]) * t), tuple(A_((sg * .13, 1.12, -.06)) * (1 - t) + A_((sg * .22, 1.02, .0)) * t), .013, .013, .03) for t in np.linspace(0, 1, 7)]   # amber web behind the arm
    s.mouth('spine', (.26, 1.14, .01), (1, .05, .05), .125, .125, .13, folds=3, nubs=13, tube=.017); s.ell('chest', (.09, 1.43, .27), (.12, .10, .13), .08); s.mouth('chest', (.12, 1.56, .28), (.42, .90, .05), .060, .060, .07, shape='tri', folds=2, nubs=9, tube=.013)
    for c, r, b in (((.26, 1.46, .38), .030, 'chest'), ((.30, 1.40, .30), .019, 'chest'), ((-.25, 1.46, .38), .034, 'chest'), ((-.29, 1.38, .32), .018, 'chest'), ((.24, 1.17, -.26), .028, 'hips'), ((.27, 1.02, -.24), .018, 'hips'), ((-.26, 1.14, -.16), .026, 'hips'), ((-.27, 1.06, -.12), .020, 'hips'), ((.05, 1.60, .62), .022, 'lobe'), ((.15, 1.56, .66), .016, 'lobe')): s.eye(b, c, r, (np.sign(c[0]) * .2, .2, 1))
    s.hit = [['chest', [0, .04, .08], .28], ['spine', [0, 0, .05], .25], ['hips', [0, 0, 0], .26], ['lobe', [.04, .03, .12], .16]]
    def paint(V, N, q): b = mx(C('56646e'), C('343f4a'), q['n'](3.2)); b = mx(b, C('151a20'), q['crease'] * .65 + sm(.6, .95, N[:, 1]) * .3); w = (np.abs(V[:, 0]) > .13) & (V[:, 1] > .98) & (V[:, 1] < 1.32) & (V[:, 2] > -.1) & (V[:, 2] < .22); wb = np.where(w, sm(.12, .2, np.abs(V[:, 0])) * (1 - q['mo']), 0) * .7; wb = np.maximum(wb, sm(.66, .75, q['n'](5., 2)) * .8); b = mx(b, C('d08a20'), wb); b = mx(b, C('7a3a40'), q['mo'] * .8); return b, wb * .8 + q['mo'] * .3, .5 + .3 * q['crease']
    return s, dict(vox=.013, wr=.0075, cn=2400, seed=51, paint=paint, ridge=.9), dict(species='E', r=.40, h=1.65, len=1.6, eye=['9fd8e8', '06121a', 1], glow=1., speed=5.2, front=1)
def warden():
    s = Body('warden'); s.bone('hips', None, (0, 1.30, -.20), (0, 1.62, -.06)); s.bone('spine', 'hips', (0, 1.62, -.08), (.02, 2.10, .06)); s.bone('chest', 'spine', (.02, 2.08, .05), (.06, 2.52, .16)); s.bone('brl0', 'chest', (.16, 2.50, .14), (.46, 2.92, .20)); s.bone('brl1', 'brl0', (.46, 2.92, .20), (.62, 3.40, .42)); s.bone('brr0', 'chest', (-.10, 2.54, .14), (-.36, 2.96, .10)); s.bone('brr1', 'brr0', (-.36, 2.96, .10), (-.62, 3.18, .34)); s.spine = ['hips', 'spine', 'chest']
    s.ell('hips', (0, 1.28, -.22), (.36, .32, .36), .2); s.ell('spine', (-.06, 1.78, .0), (.46, .42, .40), .22); s.ell('chest', (.05, 2.24, .08), (.42, .38, .34), .2); s.ell('chest', (.40, 2.34, .06), (.24, .22, .24), .14); s.ell('spine', (-.26, 1.80, .14), (.34, .42, .36), .14)
    s.tube(['brl0', 'brl1', 'brl1'], [(.16, 2.46, .12), (.46, 2.92, .20), (.62, 3.36, .40), (.58, 3.50, .62)], [.20, .125, .115, .060], .12); s.ell('brl1', (.62, 3.40, .44), (.16, .15, .18), .07); s.tube('brl1', [(.50, 3.05, .22), (.78, 3.22, .10), (.96, 3.12, .12)], [.07, .045, .015], .06); s.tube(['brr0', 'brr1', 'brr1'], [(-.08, 2.50, .12), (-.36, 2.96, .10), (-.62, 3.16, .32), (-.72, 3.08, .50)], [.17, .105, .100, .045], .12); s.ell('brr1', (-.62, 3.18, .34), (.13, .13, .15), .06); s.tube('brr0', [(-.30, 2.86, .08), (-.30, 3.24, -.08), (-.44, 3.44, -.12)], [.06, .040, .014], .06); s.tube('chest', [(.04, 2.52, .02), (.06, 2.86, -.12), (.0, 3.04, -.34)], [.10, .05, .015], .08)
    s.limb('leg', 'fl', 'hips', [(.28, 1.26, -.02), (.50, .80, .30), (.44, .34, .10), (.46, .09, .22)], [.20, .135, .100, .120], .12, phase=0., side=1); s.limb('leg', 'fr', 'hips', [(-.28, 1.24, -.02), (-.52, .76, .26), (-.46, .32, .06), (-.48, .09, .18)], [.19, .125, .095, .110], .12, phase=.5, side=-1); s.limb('leg', 'hl', 'hips', [(.22, 1.20, -.42), (.46, .86, -.74), (.36, .34, -.84), (.38, .08, -.74)], [.16, .095, .070, .080], .10, phase=.6, side=1); s.limb('leg', 'hr', 'hips', [(-.22, 1.20, -.42), (-.44, .84, -.78), (-.36, .32, -.88), (-.38, .08, -.78)], [.15, .090, .066, .076], .10, phase=.1, side=-1)
    for b, p, r in (('fl2', (.46, .09, .24), .060), ('fr2', (-.48, .09, .20), .055), ('hl2', (.38, .08, -.72), .040), ('hr2', (-.38, .08, -.76), .038)): s.claws(b, p, (0, 0, 1), 4, .30, r, .42, curl=.12)
    s.limb('arm', 'al', 'chest', [(.54, 2.32, .10), (.98, 1.74, .02), (1.00, 1.04, .42), (.98, .82, .56)], [.170, .110, .100, .120], .10, side=1); s.claws('al2', (.98, .82, .58), (0, -.55, .8), 5, .52, .046, .34, (0, .85, .5), .15); s.limb('arm', 'ar', 'chest', [(-.36, 2.38, -.06), (-.86, 2.10, -.26), (-1.06, 1.52, .02), (-1.04, 1.32, .16)], [.120, .080, .060, .050], .08, side=-1); s.claws('ar2', (-1.04, 1.32, .16), (0, -.6, .8), 3, .36, .030, .4, (0, .9, .4), .15); s.limb('arm', 'as', 'spine', [(.38, 1.86, .30), (.52, 1.56, .52), (.40, 1.30, .74)], [.080, .056, .044], .06, side=1); s.claws('as1', (.40, 1.30, .74), (-.2, -.5, .8), 3, .20, .030, .45, (0, .9, .4), .1)
    s.mouth('spine', (-.62, 1.80, .30), (-.80, .02, .60), .36, .34, .36, folds=5, nubs=21, tube=.040, wob=.07); s.mouth('chest', (.12, 2.20, .46), (.15, .05, 1), .050, .150, .12, folds=3, nubs=18, tube=.020); s.mouth('hips', (.10, 1.36, .22), (.1, .1, 1), .110, .040, .10, folds=2, nubs=16, tube=.018, bend=-.6)
    for c, r, b in (((.62, 3.46, .62), .058, 'brl1'), ((.74, 3.40, .56), .036, 'brl1'), ((.52, 3.40, .60), .032, 'brl1'), ((.66, 3.30, .58), .026, 'brl1'), ((-.62, 3.24, .50), .050, 'brr1'), ((-.52, 3.18, .48), .028, 'brr1'), ((-.72, 3.22, .44), .032, 'brr1'), ((.40, 2.44, .36), .042, 'chest'), ((.52, 2.36, .30), .028, 'chest'), ((-.10, 2.42, .42), .030, 'chest'), ((.26, 1.98, .46), .036, 'spine'), ((.96, 1.80, .16), .034, 'al0'), ((1.06, 1.50, .28), .026, 'al1'), ((.50, .88, .46), .032, 'fl0'), ((-.52, .84, .42), .028, 'fr0'), ((.36, 1.40, .18), .024, 'hips')): s.eye(b, c, r, (0, 0, 1))
    for x, y, z, b, L in ((.0, 1.62, -.54, 'hips', .26), (.05, 1.95, -.38, 'spine', .30), (-.2, 2.05, -.34, 'spine', .22), (.2, 2.36, -.24, 'chest', .30), (-.1, 2.40, -.24, 'chest', .24), (.5, 2.52, -.06, 'chest', .26)): s.hard.append((b, (x, y, z), (.1, .55, -.9), .050, L * 1.3))
    s.hit = [['spine', [0, .15, 0], .60], ['chest', [0, .15, 0], .56], ['hips', [0, 0, 0], .50], ['brl1', [0, .1, .05], .26], ['brr1', [0, .05, .05], .24], ['fl1', [0, -.15, 0], .22], ['fr1', [0, -.15, 0], .22]]
    def paint(V, N, q): b = mx(C('54483a'), C('332c26'), q['n'](1.9)); b = mx(b, C('14110e'), q['crease'] * .5 + sm(.4, .9, N[:, 1]) * .25); b = mx(b, C('5e6a3c'), sm(.55, .7, q['n'](3.3, 1)) * .55); am = sm(.63, .72, q['n'](2.7, 2)) * (1 - q['mo']); b = mx(b, C('c87a18'), am * .85); b = mx(b, C('86383a'), q['mo'] * .75); return b, am * .8 + q['mo'] * .4, .45 + .4 * q['crease']
    return s, dict(vox=.025, wr=.024, cn=2200, seed=61, paint=paint, ridge=1.), dict(species='F', r=1.05, h=3.5, len=1.9, eye=['f0a020', '1c0a02', 2], glow=1.2, speed=1.5, front=-1, weak=['chest', [.10, .12, .40], .30])
SP = dict(side_maw=side_maw, stalker=stalker, bulwark=bulwark, folded_spine=folded_spine, runner=runner, warden=warden)
if __name__ == '__main__':
    out = sys.argv[1]
    for n in sys.argv[2:] or list(SP): s, kw, info = SP[n](); s.build(**kw); j, t, v = s.save(f'{out}/{n}.glb', info); json.dump(j, open(f'{out}/{n}.json', 'w')); print(n, 'tris', t, 'verts', v, 'bones', len(s.B), 'eyes', len(s.eyes), flush=True)
