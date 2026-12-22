"""Planting, street furniture and winter dressing."""
from furn import *
def leaves(s, f, pos, nrm, size, cols, node=None, asp=.42, fold=.25, up=0., mat='LEAF', bend=.25, jit=.7):
    """one folded leaf (4 triangles) per sample point"""
    r = s.r; n = len(pos); N = nrm + r.normal(0, jit, (n, 3)); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; d = r.normal(0, 1, (n, 3)) + [0, up, 0] + nrm * .6; d -= (d * N).sum(1, keepdims=True) * N; d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; b = np.cross(N, d); L = size * r.uniform(.7, 1.25, (n, 1)); W = L * asp; o = pos; m = o + d * L * .5 - N * L * bend * .1; e = o + d * L - N * L * bend; a1 = m + b * W * .5 + N * W * fold; a2 = m - b * W * .5 + N * W * fold; V = np.stack([o, a1, m, a2, e], 1).reshape(-1, 3); i = np.arange(n)[:, None] * 5; T = np.concatenate([i + [0, 2, 1], i + [0, 3, 2], i + [1, 2, 4], i + [2, 3, 4]]); k = r.integers(0, len(cols), n)
    for c in range(len(cols)):
        q = k[(T[:, 0] // 5)] == c
        if q.any(): s.loc(f, f'{mat}:{cols[c]}', (V, T[q]), node, tess=0, ang=20)
def _shell(r, n, fn): u = r.random((n, 3)); return fn(u)
LAUREL = ('2f5226', '3c6330', '274820', '4a7038', '5a7a40'); BOX = ('3e5a26', '4b6a2c', '35501f', '5c7834'); THUJA = ('2c4726', '36552c', '243d20', '45632f')
def hedge(s, f, L, h=1.75, d=.95, dens=420, node=None, size=.11, cols=LAUREL, snow=True, col=True):
    """laurel hedge along +u"""
    r = s.r; s.loc(f, 'P:141c10:.95', rbox(L - .16, h - .14, d - .24, .10, (L / 2, h / 2 - .05, 0), 3), node, tess=0); ar = {'f': L * h, 'b': L * h * .5, 't': L * d, 'e': d * h}; P = []; N = []
    bump = lambda a, b: .07 * np.sin(a * 3.1 + 1) * np.sin(b * 4.3) + .05 * np.sin(a * 7.7 + b * 3)
    for k, n in (('f', (0, 0, 1)), ('b', (0, 0, -1)), ('t', (0, 1, 0)), ('e', (-1, 0, 0)), ('e', (1, 0, 0))):
        m = int(ar[k] * dens); a, b = r.random(m), r.random(m); q = np.zeros((m, 3)); g = r.uniform(-.09, .01, m)
        if k in 'fb': q[:, 0] = a * L; q[:, 1] = .03 + b * (h - .05); q[:, 2] = n[2] * (d / 2 + g + bump(q[:, 0], q[:, 1]) - .10 * sm(h - .3, h, q[:, 1]))
        elif k == 't': q[:, 0] = a * L; q[:, 2] = (b - .5) * (d - .1); q[:, 1] = h + g + bump(q[:, 0], q[:, 2] * 2)
        else: q[:, 2] = (a - .5) * d; q[:, 1] = .03 + b * (h - .05); q[:, 0] = L / 2 + n[0] * (L / 2 + g)
        P.append(q); N.append(np.tile(A_(n, float), (m, 1)))
    leaves(s, f, np.concatenate(P), np.concatenate(N), size, cols, node, up=.5)
    if snow:
        for x in np.arange(0, L, 2.2): e = min(L, x + 2.35); s.snow([f.p(x - .05, h + .02, -d / 2 + .06), f.p(x - .05, h + .02, d / 2 - .06), f.p(e, h + .02, d / 2 - .06), f.p(e, h + .02, -d / 2 + .06)], r.uniform(.13, .2), .3, .10, .2, node, lump=.5)
    if col: s.col(f(cbox(L, h, d - .1, (L / 2, h / 2, 0))))
def ball_bush(s, f, r_=.8, node=None, cols=BOX, dens=640, sy=.9, size=.055, snow=True, col=True, cone=False, h=2.):
    r = s.r; n = int(4 * math.pi * r_ * r_ * dens * (.6 if cone else 1)); v = r.normal(0, 1, (n, 3)); v /= np.linalg.norm(v, axis=1, keepdims=True); v[:, 1] = np.abs(v[:, 1] + .25) - .25 if not cone else v[:, 1]
    if cone:
        t = r.random(n) ** .8; a = r.random(n) * 6.2832; R = r_ * (np.sin(np.clip(t * 1.25 + .12, 0, 1) * math.pi) ** .55 * (1 - t) ** .55 * 1.35 + .01); p = np.stack([np.cos(a) * R, t * h + .05, np.sin(a) * R], 1); nn = np.stack([np.cos(a), np.full(n, .35), np.sin(a)], 1); p += nn * r.uniform(-.06, .02, (n, 1)); prof = [(0, .02)] + [(max(.01, r_ * (math.sin(min(1, t * 1.25 + .12) * math.pi) ** .55 * (1 - t) ** .55 * 1.35) - .05), t * h + .04) for t in np.linspace(0, .97, 12)] + [(0, h * .98)]; s.loc(f, 'P:131c10:.95', lathe(prof, n=20), node, tess=0); leaves(s, f, p, nn / np.linalg.norm(nn, axis=1, keepdims=True), size, cols, node, .5, up=2.2, jit=.35)
        if snow:
            for t in (.30, .46, .60, .74, .86): 
                for a in np.arange(r.uniform(0, 1), 6.2, 1.5): R = r_ * (math.sin(min(1, t * 1.25 + .12) * math.pi) ** .55 * (1 - t) ** .55 * 1.35); clump(s, f.sub(math.cos(a) * R * .84, t * h, math.sin(a) * R * .84), r.uniform(.09, .15) * r_ / .55, node, .8)
            clump(s, f.sub(0, h * .97, 0), .12, node)
        if col: s.col(f(cyl(r_ * .7, h, 'y', (0, h / 2, 0), 8)))
        return
    bump = .05 * np.sin(v[:, 0] * 7 + 1) * np.sin(v[:, 1] * 6) * np.sin(v[:, 2] * 8); R = r_ * (1 + bump) + r.uniform(-.05, .012, n); p = v * R[:, None] * [1, sy, 1] + [0, r_ * sy * .92, 0]; s.loc(f, 'P:151d10:.95', Manifold.sphere(r_ - .06, 28).scale((1, sy, 1)).translate((0, r_ * sy * .92, 0)), node, tess=0); leaves(s, f, p, v, size, cols, node, .6, up=.4)
    if snow:
        n_, m_ = 26, 9; th, ph = np.meshgrid(np.linspace(0, 2 * np.pi, n_ + 1), np.linspace(0, .95, m_), indexing='ij'); lim = 1 + .12 * np.sin(th * 3 + 1) + .08 * np.sin(th * 7); q = ph * lim; RR = r_ + .03 + .11 * np.cos(ph / .95 * 1.45) ** .6; X = np.stack([np.sin(q) * np.cos(th) * RR, np.cos(q) * RR * sy + r_ * sy * .92, np.sin(q) * np.sin(th) * RR], -1); P, T = grid(X); q_ = T[(m_ - 1) * 6 + 4]; T = T if np.cross(P[q_[1]] - P[q_[0]], P[q_[2]] - P[q_[0]]) @ (P[q_[0]] - [0, r_ * sy * .92, 0]) > 0 else T[:, ::-1]; s.loc(f, 'SNOW', (P, T), node, ang=80, tess=0)
    if col: s.col(f(cyl(r_ * .85, r_ * 1.7, 'y', (0, r_ * .85, 0), 8)))
def clump(s, f, r_, node=None, sy=.45):
    m = Manifold.sphere(1., 12); P, T = pt(m); a = s.r.uniform(0, 6, 3); P = P * (1 + .18 * np.sin(P[:, :1] * 3 + a[0]) * np.sin(P[:, 2:] * 3 + a[1])) * [r_, r_ * sy, r_]; P[:, 1] = np.where(P[:, 1] < 0, P[:, 1] * .4, P[:, 1]); s.loc(f, 'SNOW', (P, T), node, tess=0, ang=80)
def bare_tree(s, f, h=6., r_=.13, node=None, seed=None, mat='M:bark', depth=4, spread=.55, snow=True, col=True, lean=0.):
    """recursive winter tree; upper sides whiten through the shader, thick limbs carry real snow"""
    r = np.random.default_rng(seed if seed is not None else int(s.r.integers(1e9))); big = []; thin = []; twig = []
    def grow(p, d, L, R, k):
        n = 5 if k < 2 else 4; pts = [p]; q = p.copy(); dd = d.copy(); R1 = R * (.62 if k else .55)
        for i in range(n): dd = dd + r.normal(0, .10 + .04 * k, 3) + [0, .05 * (k > 0), 0]; dd /= np.linalg.norm(dd); q = q + dd * L / n; pts.append(q)
        C = curve(pts, 3 if k < 3 else 1) if k < 3 else pts; rr = np.linspace(R, R1, len(C)); (big if k < 2 else thin).append(tube(C, rr, 9 if k == 0 else 6 if k < 3 else 4 if k < 4 else 3, caps=k == 0))
        if k >= min(2, depth): twig.extend((q_, dd) for q_ in pts[1:])
        if snow and k in (1, 2) and abs(dd[1]) < .75: s.snowline([f.p(*(A_(c) + [0, rr[i] * .8, 0])) for i, c in enumerate(C)][1:], max(.02, R * 1.5), max(.018, R * 1.2), node)
        if k >= depth: return
        m = {0: 6, 1: 5, 2: 5, 3: 4}[k] if k < 4 else 3
        for i in range(m):
            t = (.42 + .58 * (i + r.uniform(.2, .9)) / m) if k == 0 else (.25 + .75 * (i + r.uniform(0, 1)) / m); j = min(len(pts) - 2, int(t * n)); o = pts[j] + (pts[j + 1] - pts[j]) * (t * n - j); ax = r.normal(0, 1, 3); ax -= ax @ dd * dd; ax /= np.linalg.norm(ax); an = r.uniform(.55, 1.15) * spread * 1.5; nd = dd * math.cos(an) + ax * math.sin(an); grow(o, nd, L * r.uniform(.45, .68), R1 * r.uniform(.50, .75), k + 1)
    grow(A_([0., -.1, 0.]), A_([lean, 1., 0.]), h * .55, r_, 0); s.loc(f, mat, cat(big), node, tess=0, ang=70); s.loc(f, mat, cat(thin), node, tess=0, ang=70)
    if node is None and getattr(s, 'summer', None) is not None: s.summer.append((f, A_([t[0] for t in twig]), A_([t[1] for t in twig]), h, seed or 0))
    if col: s.col(f(cyl(r_ * 1.1, h * .5, 'y', (0, h * .25, 0), 8)))
def spruce(s, f, h=7., r_=1.9, node=None, seed=None, tiers=16, per=11, snow=True, col=True, lod=1., cols=('2a4a2c', '355530', '243f28', '3f6238'), snowy=.9, trunk=True, base=.5):
    """flat drooping sprays on every branch: a serrated body, needles along the twigs and a lumpy snow pillow that follows the spray"""
    r = np.random.default_rng(seed if seed is not None else int(s.r.integers(1e9))); s.loc(f, 'M:bark', tube([(0, -.1, 0), (0, h * .5, 0), (.03, h * .97, 0)], [r_ * .075, r_ * .045, .012], 9), node, tess=0) if trunk else None; V = []; br = []; PB = {c: ([], [], [0]) for c in cols[:3]}; PS, TS, os_ = [], [], 0
    tiers = max(tiers, int(h * (2.3 if lod > .5 else 1.7))) if h > 3 else tiers; gap = (h - base) / tiers
    hw = lambda u, L: L * .37 * np.where(u < .42, (np.maximum(u, 1e-3) / .42) ** .55, ((1 - u) / .58) ** .75) + .02
    for i in range(tiers):
        t = i / (tiers - 1); y0 = base + (h - base - .25) * t ** .94; R = r_ * (1 - t) ** .85 * r.uniform(.88, 1.1) + .10; k = max(4, int(per * (1 - t * .55)))
        for j in range(k):
            a = (j + r.uniform(-.28, .28)) / k * 6.2832 + i * 1.3; L = R * r.uniform(.78, 1.14); y = y0 + r.uniform(-.38, .38) * gap * (1 - t * .6); dr = -.36 * (1 - t) + .22 * t + r.uniform(-.06, .06); ca, sa = math.cos(a), math.sin(a); sd = A_([-sa, 0, ca])
            Q = lambda u: np.stack([ca * L * u, y + dr * L * u ** 1.3 + .14 * L * np.maximum(0, u - .68), sa * L * u], -1)
            br.append(tube(Q(np.linspace(0, 1, 5)), [.016, .012, .009, .006, .003], 4, caps=False)); n = max(4, int(L * 6.5)) if lod > .5 else max(2, int(L * 1.7)); u = .05 + .95 * np.arange(n + 1) / n; mid = Q(u); W = hw(u, L); du = .95 / n
            # serrated body, both faces
            P = [mid]; T = []; o = n + 1
            for sg in (-1, 1):
                jt = r.uniform(.82, 1.14, n); ut = np.minimum(u[:-1] + du * r.uniform(.8, 1.2, n), .995); wt = hw(np.minimum(u[:-1] + du * .5, .99), L) * jt; tip = Q(ut) + sd * sg * wt[:, None]; tip[:, 1] -= wt * .26; no = Q(np.minimum(u + du * .12, 1)) + sd * sg * (W * .56)[:, None]; no[:, 1] -= W * .09; P += [no, tip]; q = np.arange(n); t_ = np.concatenate([np.stack([q, o + q, o + n + 1 + q], 1), np.stack([q, o + n + 1 + q, q + 1], 1), np.stack([q + 1, o + n + 1 + q, o + q + 1], 1)]); T.append(t_ if sg < 0 else t_[:, ::-1]); o += 2 * n + 1
                for z in range(n):
                    c = Q(np.float64(max(.03, ut[z] - du * 1.3))); V.append((c, tip[z], None)); (V.append((Q(np.float64(max(.03, ut[z] - du * .8))), (tip[z] + no[min(z + 1, n)]) / 2 + sd * sg * wt[z] * .18, None)) if lod > .5 else None)
            P = np.concatenate(P); T = np.concatenate(T); c = cols[int(r.integers(0, 3))]; B_ = PB[c]; m = len(P); two = lod > .5; B_[0].extend([P + [0, .004, 0], P - [0, .006, 0]][:1 + two]); B_[1].extend([T + B_[2][0], T[:, ::-1] + B_[2][0] + m][:1 + two]); B_[2][0] += (1 + two) * m
            if snow and r.random() < snowy:
                nu, nv = (max(4, int(L * 6)), 6) if lod > .5 else (3, 2); a0, a1 = r.uniform(.06, .30), r.uniform(.84, 1.); uu = np.linspace(a0, a1, nu + 1); v = np.linspace(-1, 1, nv + 1); wv = hw(uu, L) * r.uniform(.66, .92) * (1 + r.normal(0, .10, nu + 1)); wv[0] *= .45; wv[-1] *= .55; th = (.028 + .034 * L ** .8) * r.uniform(.75, 1.35) * (1 + .35 * np.sin(np.arange(nu + 1) * 2.1 + r.uniform(0, 6))); th[0] *= .35; th[-1] *= .35
                G = Q(uu)[:, None] + sd * (v * wv[:, None] * (1 + r.normal(0, .06, (nu + 1, nv + 1))))[..., None]; G[..., 1] += -.24 * wv[:, None] * np.abs(v) ** 1.6 + th[:, None] * (1 - np.abs(v) ** 2.6) * r.uniform(.82, 1.15, (nu + 1, nv + 1)) + .002; I = np.arange((nu + 1) * (nv + 1)).reshape(nu + 1, nv + 1); A, B2, C, D = I[:-1, :-1].ravel(), I[1:, :-1].ravel(), I[1:, 1:].ravel(), I[:-1, 1:].ravel(); T = np.concatenate([np.stack([A, C, B2], 1), np.stack([A, D, C], 1)]); PS.append(G.reshape(-1, 3)); TS.append(T + os_); os_ += G.shape[0] * G.shape[1]
    if node is None and getattr(s, 'summer', None) is not None: s.firs.append((f, A_([v[0] for v in V]), A_([v[1] for v in V]), h, lod, seed or 0))
    s.loc(f, 'M:bark', cat(br), node, tess=0); [s.loc(f, 'P:%s:.95' % c, (np.concatenate(q[0]), np.concatenate(q[1])), node, tess=0, ang=35) for c, q in PB.items() if q[0]]; (s.loc(f, 'SNOW', (np.concatenate(PS), np.concatenate(TS)), node, tess=0, ang=80) if PS else None)
    m = int(11 * max(lod, .55)); O = A_([v[0] for v in V]); E = A_([v[1] for v in V]); u = (np.arange(m) + .5) / m; n = len(O); D = E - O; ln = np.linalg.norm(D, axis=1, keepdims=True); D /= ln; ll = np.clip(.070 / lod ** .5, .05, .16); pos = (O[:, None] + D[:, None] * (ln[:, None] * (.25 + .85 * u[None, :, None]))).reshape(-1, 3); dr = np.repeat(D, m, 0); sd = r.normal(0, 1, (len(pos), 3)); sd[:, 1] *= .6; sd -= (sd * dr).sum(1, keepdims=True) * dr; sd /= np.linalg.norm(sd, axis=1, keepdims=True); tip = pos + dr * ll * .75 + sd * ll; w = np.cross(sd, dr) * .006 / lod + dr * .009 / lod; P = np.stack([pos - w, pos + w, tip], 1).reshape(-1, 3); T = np.arange(len(P)).reshape(-1, 3); k = r.integers(0, len(cols), len(T)); fn = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); T = np.where((fn[:, 1] < 0)[:, None], T[:, ::-1], T); [s.loc(f, 'LEAF:' + cols[c], (P, T[k == c]), node, tess=0, ang=5, ao=True) for c in range(len(cols))]
    if col: s.col(f(cyl(r_ * .35, h * .6, 'y', (0, h * .3, 0), 8)))
def xmas_tree(s, f, h=1.9, node=None, lights=True):
    node = node or getattr(s, 'fest', None)
    spruce(s, f, h, h * .36, node, 7, 11, 9, False, False, 1.15, ('1f4a26', '2a5a2e', '193a20', '356a3a'), trunk=True, base=.30); L = pen(s, f, node); L('M:planks_grey', lathe([(0, 0), (.15, 0), (.18, .26), (0, .26)], n=20)); r = np.random.default_rng(5)
    for i in range(46): t = r.random() ** .8; a = r.random() * 6.28; y = .36 + t * (h - .55); R = h * .36 * (1 - (y - .30) / (h - .30)) ** .85 * .98 + .03; c = r.choice(['b01c22', 'd8a83a', 'c8ccd4', '2a4fa0', 'b01c22']); L('P:' + c + ':.12:.55', Manifold.sphere(.030, 14).translate((math.cos(a) * R, y - .03 - .1 * R, math.sin(a) * R)))
    q = np.linspace(0, 1, 260); a = q * 9 * 6.283; y = .38 + q * (h - .52); R = h * .36 * (1 - (y - .30) / (h - .30)) ** .85 * 1.02 + .03; C = np.stack([np.cos(a) * R, y - .1 * R, np.sin(a) * R], 1); L('P:d8b84a:.25:.8', tube(C, .009, 5), ang=70); [L('P:' + ['ff5a3a', 'ffd070', '58a8ff', '6aff8a'][i % 4] + ':.3:0:4', Manifold.sphere(.012, 8).translate(tuple(C[k] * [1.03, 1, 1.03])), ao=False) for i, k in enumerate(range(3, 260, 5))] if lights else None
    st = Polygon([(math.sin(i * math.pi / 5) * (.09 if i % 2 == 0 else .038), math.cos(i * math.pi / 5) * (.09 if i % 2 == 0 else .038)) for i in range(10)]); L('P:ffc83a:.25:0:3', xf(bevel(pZ(st, -.012, .012), .004, 1), None, (0, h + .06, 0)), ao=False); s.light(f.p(0, h * .6, .4), 'ffb878', .35, 3., 'xmas')
def garland(s, pts, step=.16, cols=('ffd9a0',), r=.013, node=None, drop=.0, e=5, wire=True):
    """string of lit bulbs along a world polyline"""
    node = node or getattr(s, 'fest', None)
    C = []
    for a, b in zip(pts[:-1], pts[1:]): a, b = A_(a, float), A_(b, float); n = max(3, int(np.linalg.norm(b - a) / .12)); C += [a + (b - a) * t - [0, drop * 4 * t * (1 - t), 0] for t in np.linspace(0, 1, n)]
    C = A_(C); s.put('CABLE', tube(C, .0035, 4), node, tess=0) if wire else None; d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; by = {}
    for i, q in enumerate(np.arange(step / 2, d[-1], step)): by.setdefault(cols[i % len(cols)], []).append(Manifold.sphere(r, 8).scale((1, 1.5, 1)).translate(tuple(A_([np.interp(q, d, C[:, k]) for k in range(3)]) - [0, r * 1.6, 0])))
    for c, m in by.items(): s.put(f'P:{c}:.3:0:{e}', cat(m), node, tess=0, ao=False)
def wreath(s, f, r_=.24, node=None):
    n = 1500; r = s.r; a, b = r.random(n) * 6.283, r.random(n) * 6.283; q = r_ * .22 * np.sqrt(r.random(n)); p = np.stack([np.cos(a) * (r_ + np.cos(b) * q), np.sin(a) * (r_ + np.cos(b) * q), np.sin(b) * q + r_ * .2], 1); N = np.stack([np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)], 1); leaves(s, f, p, N, .055, ('1f4a26', '2a5a2e', '193a20'), node, .18, jit=.5); L = pen(s, f, node); [L('P:b01c22:.15', Manifold.sphere(.020, 12).translate((math.cos(t) * r_, math.sin(t) * r_, r_ * .42))) for t in np.arange(.3, 6.2, .52)]
    for sg in (-1, 1): L('P:b01c22:.5', T_([(0, -r_, r_ * .45), (sg * .10, -r_ + .06, r_ * .5), (sg * .11, -r_ - .03, r_ * .5), (0, -r_, r_ * .47)], .012, 6), ang=70); L('P:b01c22:.5', T_([(0, -r_, r_ * .45), (sg * .05, -r_ - .10, r_ * .47), (sg * .07, -r_ - .17, r_ * .45)], .010, 6), ang=70)
def icicles(s, a, b, n=26, lmax=.36, node=None, seed=0):
    r = np.random.default_rng(seed + int(s.r.integers(1e6))); a, b = A_(a, float), A_(b, float); ms = []
    for i in range(n): t = r.random(); l = lmax * r.random() ** 2.2 + .03; q = a + (b - a) * t; ms.append(cyl(.004 + l * .035, l, 'y', (0, 0, 0), 7, .0006).rotate((180, 0, 0)).translate(tuple(q - [0, l / 2, 0])))
    s.put('ICICLE', cat(ms), node, tess=0, ang=60, ao=False)
# ------------------------------------------------ street furniture
def bin_(s, f, node=None, c='1f49a8', label=None, h=1.02, open_=0, snow=True, col=True):
    L = pen(s, f, node); m = 'P:%s:.42' % c; L(m, bevel(Manifold.batch_hull([cbox(.46, .02, .44, (0, .08, 0)), cbox(.56, .02, .60, (0, h - .10, .02))]) - Manifold.batch_hull([cbox(.42, .02, .40, (0, .12, 0)), cbox(.53, .04, .57, (0, h - .08, .02))]), .012, 2)); L(m, bevel(pY(rrect(.60, .64, .04, 0, .02).difference(rrect(.52, .56, .04, 0, .02)), h - .135, h - .09), .006, 1)); [L(m, B(.03, h * .55, .012, (x, h * .52, .285 + (h * .52 - .1) * 0), .004, 1)) for x in ()]
    lid = Manifold.batch_hull([cbox(.62, .02, .66, (0, h - .075, .02)), cbox(.54, .02, .50, (0, h - .015, -.02))]); L(m, bevel(lid, .018, 3)); L(m, T_([(-.24, h - .10, -.31), (-.24, h - .07, -.37), (.24, h - .07, -.37), (.24, h - .10, -.31)], .014, 8, 3)); [L('P:141414:.8', cyl(.10, .045, 'x', (x, .10, -.24), 28)) for x in (-.25, .25)]; L('P:8a8a8a:.4:.8', cyl(.011, .5, 'x', (0, .10, -.24), 10)); [L('P:e8e8e8:.5', B(.018, .05, .004, (x, h * .74, .318), .001, 1)) for x in np.linspace(-.12, .12, 8)] if label else None
    if snow: s.snow([f.p(-.27, h - .012, -.26), f.p(-.27, h - .012, .28), f.p(.27, h - .012, .28), f.p(.27, h - .012, -.26)], .13, .16, .02, .11, node)
    if col: s.col(f(cbox(.58, h, .62, (0, h / 2, 0))))
def pole(s, f, h=8.2, node=None, lamp=False, wood=False, arm=1.6, power=2.2):
    L = pen(s, f, node, tess=.8); L('M:wood_dark:b8a890' if wood else 'M:concrete:c8c4bc', cyl(.15, h, 'y', (0, h / 2, 0), 14, .095)); L('P:5a5d60:.5:.8', B(1.3, .07, .07, (0, h - .55, 0))); [L('P:8a4a34:.2', lathe([(0, 0), (.035, 0), (.045, .03), (.02, .05), (.04, .08), (.02, .12), (0, .12)], n=12, c=(x, h - .51, 0))) for x in (-.55, -.2, .2, .55)]; L('P:6a6d70:.45:.7', B(.32, .42, .20, (0, h * .36, .20), .012)); s.snow([f.p(-.12, h, -.12), f.p(-.12, h, .12), f.p(.12, h, .12), f.p(.12, h, -.12)], .1, .1, .01, .08, node); s.col(f(cyl(.17, h, 'y', (0, h / 2, 0), 8)))
    if lamp: q = 'P:70757a:.4:.8'; y = h - 1.1; L(q, T_([(0, y, .1), (0, y + .25, .5), (0, y + .32, arm)], .028, 10)); L(q, Manifold.batch_hull([cbox(.20, .05, .55, (0, y + .33, arm + .22)), cbox(.12, .09, .30, (0, y + .37, arm + .12))])); L('P:ffd9a0:.2:0:5', cbox(.15, .02, .40, (0, y + .298, arm + .24)), ao=False); s.light(f.p(0, y + .2, arm + .24), 'ffbe78', power, 14., 'street')
def cable(s, a, b, sag=.5, r=.011, node=None, n=18, snow=False): a, b = A_(a, float), A_(b, float); C = [a + (b - a) * t - [0, sag * 4 * t * (1 - t), 0] for t in np.linspace(0, 1, n)]; s.put('CABLE', tube(C, r, 5), node, tess=0, ao=False); s.snowline([c + [0, r, 0] for c in C], .028, .03, node) if snow else None
def dish(s, f, node=None, r_=.40): L = pen(s, f, node); R = rot((1, 0, 0), -28); m = lathe([(0, 0), (r_ * .5, .03), (r_, .11), (r_ + .006, .115), (r_, .118), (r_ * .5, .040), (0, .012)], n=40).rotate((90, 0, 0)); L('P:d9d8d2:.4', xf(m, R, (0, 0, .15))); L('P:77797c:.4:.7', T_([(0, -.05, -.0), (0, -.02, .10), (0, 0, .15)], .02, 8)); L('P:8a8c8e:.4:.7', xf(tube([(0, -r_ * .9, .10), (0, -.03, r_ * 1.05)], .010, 6), R, (0, 0, .15))); L('P:c8c8c4:.4', xf(cyl(.03, .10, 'z', (0, -.02, r_ * 1.05), 14), R, (0, 0, .15)))
def ac(s, f, node=None): L = pen(s, f, node); L('P:dddbd2:.45', B(.80, .56, .27, (0, 0, .20), .015, 3)); L('P:26282a:.7', cyl(.215, .01, 'z', (-.12, 0, .336), 36)); [L('P:c6c4bb:.5', torus(q, .004, 'z', (-.12, 0, .345), 36, 5)) for q in np.arange(.03, .23, .028)]; [L('P:c6c4bb:.5', cbox(.43, .007, .005, (-.12, 0, .345)).rotate((0, 0, a)) if 0 else xf(cbox(.43, .007, .005), rot((0, 0, 1), a), (-.12, 0, .345))) for a in (0, 45, 90, 135)]; [L('P:8a8c8e:.5:.7', T_([(x, -.28, .32), (x, -.28, .02), (x, -.50, .0)], .012, 6, 0)) for x in (-.28, .28)]; s.snow([f.p(-.39, .28, .08), f.p(-.39, .28, .33), f.p(.39, .28, .33), f.p(.39, .28, .08)], .10, .12, .02, .1, node); L('P:e6e4dc:.6', T_([(.36, -.1, .10), (.46, -.25, .04), (.46, -.9, .03)], .020, 8))
def awning(s, f, w, d=.9, node=None): n = int(w / .16); [s.put('P:%s:.8' % ('efeae0' if i % 2 else 'b8b49a'), pt(quad4([f.p(-w / 2 + i * w / n, 0, 0), f.p(-w / 2 + (i + 1) * w / n, 0, 0), f.p(-w / 2 + (i + 1) * w / n, -.32, d), f.p(-w / 2 + i * w / n, -.32, d)])), node, tess=0) for i in range(n)]; [s.put('P:%s:.8' % ('efeae0' if i % 2 else 'b8b49a'), quad4([f.p(-w / 2 + i * w / n, -.32, d), f.p(-w / 2 + (i + 1) * w / n, -.32, d), f.p(-w / 2 + (i + .5) * w / n, -.50, d + .01), f.p(-w / 2 + (i + .5) * w / n, -.50, d + .01)]), node, tess=0) for i in range(n)]; s.snow([f.p(-w / 2, .0, .02), f.p(-w / 2, -.31, d), f.p(w / 2, -.31, d), f.p(w / 2, 0, .02)], .10, .16, .03, .2, node)
def quad4(q): P = A_([*q, *q], float); return P, A_([[0, 1, 2], [0, 2, 3], [4, 6, 5], [4, 7, 6]])
def plastic_chair(s, f, node=None, mat='P:eeeeea:.38', col=True, snow=True):
    L = pen(s, f, node); [L(mat, T_([(x * .24, 0, .24), (x * .21, .40, .19)], .020, 8, 0)) for x in (-1, 1)]; [L(mat, T_([(x * .25, 0, -.26), (x * .21, .42, -.20), (x * .23, .84, -.31)], .019, 8)) for x in (-1, 1)]; L(mat, rbox(.46, .028, .44, .012, (0, .415, 0), 4)); [L(mat, xf(B(.032, .40, .012, (0, 0, 0), .005), rot((1, 0, 0), -14), (x, .63, -.255))) for x in np.linspace(-.16, .16, 6)]; L(mat, T_([(-.23, .83, -.31), (0, .875, -.33), (.23, .83, -.31)], .020, 8)); [L(mat, T_([(x * .23, .64, -.26), (x * .26, .66, .0), (x * .245, .64, .20), (x * .225, .42, .21)], .018, 8)) for x in (-1, 1)]
    if snow: s.snow([f.p(-.21, .432, -.18), f.p(-.21, .432, .2), f.p(.21, .432, .2), f.p(.21, .432, -.18)], .10, .14, .02, .09, node)
    if col: s.col(f(cbox(.48, .43, .46, (0, .215, 0))))
def plastic_table(s, f, node=None, r_=.45, mat='P:eeeeea:.38', col=True, snow=True): L = pen(s, f, node); L(mat, bevel(cyl(r_, .03, 'y', (0, .71, 0), 40), .008, 2)); [L(mat, T_([(math.cos(a) * .12, .70, math.sin(a) * .12), (math.cos(a) * .16, .4, math.sin(a) * .16), (math.cos(a) * .34, 0, math.sin(a) * .34)], .024, 8)) for a in (.8, 2.37, 3.94, 5.5)]; q = [f.p(math.cos(a) * r_ * .95, .725, math.sin(a) * r_ * .95) for a in np.linspace(6.28, 0, 18)[:-1]]; s.snow(q, .13, .2, .02, .1, node) if snow else None; s.col(f(cyl(r_, .73, 'y', (0, .365, 0), 10))) if col else None
def bench(s, f, w=1.6, node=None, mat='M:planks_grey', back=True, snow=True, col=True):
    L = pen(s, f, node, tess=.5); [L(mat, B(w, .035, .12, (0, .45, z), .006)) for z in (-.13, 0, .13)]; [L('M:planks_grey:8a8a8a', B(.09, .43, .09, (x * (w / 2 - .16), .215, z), .006)) for x in (-1, 1) for z in (-.13, .13)]; [L('M:planks_grey:8a8a8a', B(.05, .06, .38, (x * (w / 2 - .16), .41, 0), .005)) for x in (-1, 1)]
    if back: [L(mat, B(w, .11, .03, (0, y, -.21 - (y - .5) * .15), .005)) for y in (.64, .80)]; [L('M:planks_grey:8a8a8a', xf(B(.06, .55, .05, (0, 0, 0), .005), rot((1, 0, 0), -9), (x * (w / 2 - .16), .64, -.24))) for x in (-1, 1)]
    if snow: s.snow([f.p(-w / 2, .468, -.18), f.p(-w / 2, .468, .18), f.p(w / 2, .468, .18), f.p(w / 2, .468, -.18)], .11, .16, .03, .13, node)
    if col: s.col(f(cbox(w, .46, .42, (0, .23, 0))))
def woodpile(s, f, w=2., h=1.1, d=.40, node=None, snow=True, col=True, posts=True):
    r = s.r; ms = []; en = []; y = .07; row = 0
    while y < h:
        x = -w / 2 + .07 * (1 + row % 2 * .8)
        while x < w / 2 - .04:
            q = r.uniform(.055, .08); a = r.uniform(0, 6.28); k = r.integers(3, 6); ang = np.sort(r.uniform(-.3, .3, k) + np.linspace(0, 6.283, k, endpoint=False)); sec = poly([(math.cos(t + a) * q, math.sin(t + a) * q) for t in ang], .012); z = r.uniform(-.03, .03); m = pZ(affinity.translate(sec, x, y), -d / 2 + z, d / 2 + z); P, T = pt(m); fn = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); fn /= np.linalg.norm(fn, axis=1, keepdims=True); e = np.abs(fn[:, 2]) > .9; ms.append((P, T[~e])); en.append((P, T[e])); x += q * 1.75
        y += .118; row += 1
    s.loc(f, 'M:bark:d8c4a8', cat(ms), node, tess=0); s.loc(f, 'M:wood_light:e8c89a', cat(en), node, tess=0)
    if posts: [s.loc(f, 'M:planks_grey', B(.07, h + .1, .07, (x * (w / 2 + .05), h / 2 + .05, 0)), node, tess=0) for x in (-1, 1)]
    if snow: s.snow([f.p(-w / 2, h + .03, -d / 2), f.p(-w / 2, h + .03, d / 2), f.p(w / 2, h + .03, d / 2), f.p(w / 2, h + .03, -d / 2)], .14, .2, .05, .16, node)
    if col: s.col(f(cbox(w + .1, h, d + .06, (0, h / 2, 0))))
def stump(s, f, node=None, r_=.32, h=.55, axe=False): L = pen(s, f, node); n = 22; a = np.linspace(0, 6.283, n, endpoint=False); q = Polygon([(math.cos(t) * r_ * (1 + .12 * math.sin(t * 3) + .07 * math.sin(t * 7 + 1)), math.sin(t) * r_ * (1 + .12 * math.sin(t * 3) + .07 * math.sin(t * 7 + 1))) for t in a]); L('M:bark', pY(q, 0, h)); L('M:wood_light:d8b888', pY(q.buffer(-.03), h, h + .006)); s.col(f(pY(q, 0, h))); s.snow([f.p(x, h + .006, z) for x, z in list(q.buffer(-.04).exterior.coords)[:-1]], .10, .2, .03, .1, node) if not axe else (L('M:planks_grey', T_([(.05, h + .06, .02), (.35, h + .34, .1), (.55, h + .52, .16)], .017, 8)), L('P:8a8f94:.35:.9', xf(Manifold.batch_hull([cbox(.05, .05, .03, (0, 0, 0)), cbox(.004, .13, .008, (-.16, -.02, 0))]), rot((0, 0, 1), 40), (.06, h + .05, .02))))
def barrel(s, f, node=None, mat='P:2a4a8a:.5:.2', r_=.29, h=.88, snow=True): L = pen(s, f, node); L(mat, lathe([(0, 0), (r_, 0), (r_, h * .32), (r_ + .012, h * .33), (r_ + .012, h * .35), (r_, h * .36), (r_, h * .64), (r_ + .012, h * .65), (r_ + .012, h * .67), (r_, h * .68), (r_, h), (r_ - .02, h), (r_ - .02, h - .03), (0, h - .03)], n=36)); s.snow([f.p(math.cos(a) * (r_ - .03), h - .03, math.sin(a) * (r_ - .03)) for a in np.linspace(6.28, 0, 16)[:-1]], .13, .2, .0, .1, node) if snow else None; s.col(f(cyl(r_, h, 'y', (0, h / 2, 0), 10)))
def tyre_old(s, f, node=None): L = pen(s, f, node); L('P:161617:.9', torus(.24, .085, 'y', (0, .09, 0), 40, 12, .95)); [L('P:161617:.9', xf(cbox(.012, .02, .10, (.322, .09, 0)), rot((0, 1, 0), a))) for a in range(0, 360, 12)]; s.snowline([f.p(math.cos(a) * .24, .165, math.sin(a) * .24) for a in np.linspace(.4, 5., 18)], .12, .07, node)
def shovel(s, f, node=None): L = pen(s, f, node); L('M:planks_grey:d8b888', T_([(0, .30, 0), (0, 1.30, -.0)], .016, 8, 0)); L('P:c0392b:.45', xf(bevel(pZ(rrect(.42, .34, .03, 0, 0), -.006, .006), .003, 1), rot((1, 0, 0), 8), (0, .17, .015))); L('M:planks_grey:d8b888', tube([(-.07, 1.30, 0), (.07, 1.30, 0)], .015, 8))
def ladder(s, f, h=2.6, node=None): L = pen(s, f, node); [L('M:planks_grey', B(.05, h, .035, (x, h / 2, 0), .004)) for x in (-.19, .19)]; [L('M:planks_grey', cyl(.016, .38, 'x', (0, y, 0), 8)) for y in np.arange(.25, h, .30)]
def snowman(s, f, node=None):
    node = node or getattr(s, 'fest', None)
    for y, q in ((.36, .42), (.93, .31), (1.37, .21)): m = Manifold.sphere(q, 30); P, T = pt(m); P = P * (1 + .03 * np.sin(P[:, :1] * 11) * np.sin(P[:, 2:] * 13)); s.loc(f, 'SNOW', (P + [0, y, 0], T), node, tess=0, ang=80)
    L = pen(s, f, node); L('P:d8641c:.6', cyl(.026, .22, 'z', (0, 1.37, .30), 10, .003)); [L('P:15130f:.6', Manifold.sphere(.021, 10).translate(c)) for c in ((-.075, 1.44, .185), (.075, 1.44, .185), (0, .98, .31), (0, .82, .30))]; [L('P:15130f:.6', Manifold.sphere(.012, 8).translate((math.sin(a) * .11, 1.31 - .03 * math.cos(a * 2), .175))) for a in np.linspace(-.7, .7, 6)]; [L('M:bark', T_([(x * .28, .98, 0), (x * .55, 1.12, .04), (x * .72, 1.24, .02)], .012, 6)) for x in (-1, 1)]; L('P:2f4f9a:.3', lathe([(0, 0), (.13, 0), (.16, .20), (.165, .20), (.14, -.006), (0, -.006)], n=24).rotate((180, 0, 0)).translate((0, 1.74, 0))); s.col(f(cyl(.38, 1.4, 'y', (0, .7, 0), 8)))
def bank(s, C, w=1.1, h=.45, node=None, col=True, seed=0):
    """ploughed snow bank along a ground polyline [(x, y, z)]"""
    C = A_(curve([tuple(map(float, c)) for c in C], 6)); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; n = max(4, int(L[-1] / .28)); t = np.linspace(0, L[-1], n); C = np.stack([np.interp(t, L, C[:, k]) for k in range(3)], 1); d = np.gradient(C, axis=0); d[:, 1] = 0; d /= np.linalg.norm(d, axis=1, keepdims=True); nn = np.stack([d[:, 2], 0 * t, -d[:, 0]], 1); u = np.linspace(-1, 1, 11); sh = (np.cos(u * np.pi) * .5 + .5) ** .75; en = np.clip(np.minimum(t, L[-1] - t) / .7, 0, 1) ** .6; X = np.zeros((n, 11, 3)); k = noise2(t * 1.0 + 3, t * 0 + 1.5, .9, seed) * .6 + .65
    for j in range(11): lump = (noise2(C[:, 0] + u[j] * nn[:, 0], C[:, 2] + u[j] * nn[:, 2], 2.3, seed + 3) - .5) * .55 + (noise2(C[:, 0] * 1.3 + u[j], C[:, 2] * 1.3, 6., seed + 5) - .5) * .28; X[:, j] = C + nn * (u[j] * w / 2 * (.85 + .3 * k))[:, None] + np.stack([0 * t, (sh[j] * h * k * (1 + lump) - .03) * en - .02, 0 * t], 1)
    P, T = grid(X); T = T if np.cross(P[T[5, 1]] - P[T[5, 0]], P[T[5, 2]] - P[T[5, 0]])[1] > 0 else T[:, ::-1]; s.put('SNOW', (P, T), node, tess=0, ang=80, uv=2.); s.col((P, T)) if col else None
def pillar(s, f, w=.38, h=1.45, node=None, mat='M:stone_clad', cap='M:concrete', snow=True): s.loc(f, mat, cbox(w, h, w, (0, h / 2, 0)), node, tess=.5); s.loc(f, cap, B(w + .10, .07, w + .10, (0, h + .035, 0), .012), node, tess=0); s.col(f(cbox(w, h + .07, w, (0, h / 2, 0)))); q = w / 2 + .03; s.snow([f.p(-q, h + .07, -q), f.p(-q, h + .07, q), f.p(q, h + .07, q), f.p(q, h + .07, -q)], .15, .18, .02, .1, node) if snow else None
def lowwall(s, a, b, y0, h, t=.24, node=None, mat='M:stone_clad', cap='M:concrete', yb=None, snow=True):
    a, b = A_(a, float), A_(b, float); L = np.linalg.norm(b - a); d = (b - a) / L; f = Fr((a[0], y0, a[1]), -math.degrees(math.atan2(d[1], d[0]))); dy = (yb if yb is not None else y0) - y0; s.loc(f, mat, pZ(Polygon([(0, -.4 + min(0, dy)), (L, -.4 + min(0, dy)), (L, h + dy), (0, h)]), -t / 2, t / 2), node, tess=.6); s.loc(f, cap, bevel(pZ(Polygon([(-.01, h), (L + .01, h + dy), (L + .01, h + dy + .055), (-.01, h + .055)]), -t / 2 - .05, t / 2 + .05), .010, 1), node, tess=0); s.col(f(pZ(Polygon([(0, -.3 + min(0, dy)), (L, -.3 + min(0, dy)), (L, h + dy + .055), (0, h + .055)]), -t / 2, t / 2)))
    if snow: q = t / 2 + .02; n = max(1, int(L / 2.4)); [s.snow([f.p(L * i / n + .04, h + .055 + dy * i / n, -q), f.p(L * i / n + .04, h + .055 + dy * i / n, q), f.p(L * (i + 1) / n - .02, h + .055 + dy * (i + 1) / n, q), f.p(L * (i + 1) / n - .02, h + .055 + dy * (i + 1) / n, -q)], s.r.uniform(.10, .17), .16, .02, .15, node) for i in range(n)]
    return f
def gate_leaf(s, name, piv, w, h=1.45, yaw=0., sg=1, mat='P:4a2c22:.6:.4', open_=1.4, lock=True, sp=.125, parent=None):
    """barred steel leaf hinged at piv, extending along sg*u"""
    f = Fr(piv, yaw); n = s.node(name, piv, parent, extras={'hinge': 'y', 'open': open_, 'w': w, 'h': h, 'yaw': yaw, 'sg': sg}); L = pen(s, f, n); X = lambda x: sg * x; [L(mat, B(.045, h, .045, (X(x), h / 2 + .06, 0), .004)) for x in (.025, w - .025)]; [L(mat, B(w, .035, .035, (X(w / 2), y, 0), .003)) for y in (.12, h - .18)]; k = max(1, int((w - .1) / sp)); [L(mat, B(.018, h - .06 + (.10 if i % 2 else .0), .018, (X(.05 + (i + .5) * (w - .1) / k), h / 2 + .06 + (.05 if i % 2 else 0), 0), .002, 1)) for i in range(k)]
    if lock: c = (X(w - .05), h * .58, .02); L(mat, torus(.075, .008, 'z', c, 24, 6)); L(mat, T_([(c[0] - .05, c[1] - .03, .02), (c[0] - .01, c[1] + .04, .02), (c[0] + .03, c[1] - .02, .02), (c[0] + .05, c[1] + .03, .02)], .006, 6)); L('P:8a7a5a:.4:.8', B(.05, .09, .06, (c[0], c[1] - .12, 0), .006))
    s.boxes.append(dict(n=name, c=[round(float(q), 3) for q in f.p(X(w / 2), h / 2 + .05, 0)], h=[round(w / 2, 3), round(h / 2, 3), .03], yaw=yaw)); s.snowline([f.p(X(t), h - .16, 0) for t in np.linspace(.03, w - .03, max(4, int(w / .25)))], .035, .03, n); return n
def solar(s, f, node=None, w=1.0, h=1.65): L = pen(s, f, node); L('P:0d1424:.12:.3', cbox(w, h, .03, (0, 0, .06))); L('P:b8babc:.35:.9', pZ(ring(sbox(-w / 2, -h / 2, w / 2, h / 2), .02, -.01), .03, .085)); [L('P:5a6a80:.3:.5', cbox(.006, h, .003, (x, 0, .0765))) for x in np.linspace(-w / 2, w / 2, 7)[1:-1]]; [L('P:5a6a80:.3:.5', cbox(w, .006, .003, (0, y, .0765))) for y in np.linspace(-h / 2, h / 2, 11)[1:-1]]
def lantern(s, f, node=None, power=1.): L = pen(s, f, node); q = 'P:231f1c:.5:.6'; L(q, T_([(0, 0, 0), (0, .02, .08), (0, .10, .14)], .012, 8)); L(q, lathe([(0, .17), (.085, .10), (.085, .09), (0, .09)], n=6, c=(0, 0, .15))); L('P:ffd9a0:.3:0:5', lathe([(0, -.08), (.045, -.08), (.065, .09), (0, .09)], n=6, c=(0, 0, .15)), ao=False); L(q, lathe([(0, -.10), (.05, -.10), (.05, -.08), (0, -.08)], n=6, c=(0, 0, .15))); s.light(f.p(0, 0, .30), 'ffc078', power, 7., 'wall')
def mailbox(s, f, node=None, c='7a1f1a'): L = pen(s, f, node); L(f'P:{c}:.4:.3', B(.30, .22, .10, (0, 0, .05), .01)); L('P:1a1a1a:.5', cbox(.20, .014, .004, (0, .06, .101))); L(f'P:{c}:.4:.3', B(.33, .03, .14, (0, .12, .06), .008))

# ---------------------------------------------------------------- summer dressing: lives in its own node, shown only in the summer street
GREEN = ('4a7a28', '5a8a30', '3c6a22', '6a9638', '46702a'); LAWN = ('4c7a26', '5d8c30', '3f6a20', '76983c', '8a9a48')
def foliage(s, node='summer', near=30., dens=1.):
    """leaf crowns on every recorded winter tree, needle sprays on every fir that has lost its snow"""
    keep = s.r; PT = s.nodes[node]['parts']
    def shade(k0, c, q, lo):   # self-shadowing: the heart of a crown sees little sky
        for p in PT[k0:]:
            d = np.linalg.norm((p[1] - c) / q, axis=1)
            while len(p) < 6: p.append(None)
            p.append(np.clip(lo + (1 - lo) * d ** 1.6, lo, 1.))
    for f, P, D, h, seed in s.summer:
        s.r = np.random.default_rng(seed + 77); r = s.r; o = f.p(0, 0, 0); close = abs(o[0]) < near; n = int((6800 if close else 1500) * (h / 6.5) * dens); i = r.integers(0, len(P), n); p = P[i] + r.normal(0, .16 if close else .24, (n, 3)); c = P.mean(0); N = p - c; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-6; N = N * .6 + [0, .7, 0]; k0 = len(PT)
        leaves(s, f, p, N, .115 if close else .25, GREEN, node, .60, fold=.18, up=-.5, jit=.6); shade(k0, f.p(*c), np.percentile(np.linalg.norm(P - c, axis=1), 92), .30)
    for f, O, E, h, lod, seed in s.firs:
        s.r = np.random.default_rng(seed + 5); r = s.r; D = E - O; L = np.linalg.norm(D, axis=1, keepdims=True); D = D / L; m = 3 if lod > .8 else 2; k0 = len(PT)
        for z in range(m):
            t = (z + .5) / m * .7; o = O + D * L * t; g = D + r.normal(0, .22, D.shape) + [0, -.12, 0]; g /= np.linalg.norm(g, axis=1, keepdims=True); up = np.array([0, 1., 0]) + r.normal(0, .35, D.shape); b = np.cross(up, g); b /= np.linalg.norm(b, axis=1, keepdims=True); l = np.clip(L * r.uniform(.55, .95, L.shape), .10, .8 if lod > .8 else 1.2); w = l * (.16 if lod > .8 else .30); V = np.stack([o, o + g * l * .45 + b * w - [0, .02, 0], o + g * l, o + g * l * .45 - b * w - [0, .02, 0]], 1).reshape(-1, 3); q = np.arange(len(o))[:, None] * 4; T = np.concatenate([q + [0, 1, 2], q + [0, 2, 3]]); c = r.integers(0, 3, len(o))
            for k in range(3):
                M = c[T[:, 0] // 4] == k
                if M.any(): s.loc(f, 'LEAF:' + ('274a26', '305a2c', '1e3c20')[k], (V, T[M]), node, tess=0, ang=20)
        P = np.concatenate([O, E]); rad = np.percentile(np.hypot(P[:, 0], P[:, 2]), 96)
        for p in PT[k0:]:
            C = (p[1] - f.o) @ f.R; y = np.clip(C[:, 1] / h, 0, 1); d = np.hypot(C[:, 0], C[:, 2]) / (rad * (1 - y) ** .85 + .1)
            while len(p) < 6: p.append(None)
            p.append(np.clip(.22 + .78 * d ** 1.5, .22, 1.))
    s.r = keep
def lawn(s, X0, X1, Z0, Z1, n, H, ok, node='summer', seed=3, hh=(.07, .20)):
    """three-blade tufts; ok(x, z) masks out the hard surfaces"""
    r = np.random.default_rng(seed); x = r.uniform(X0, X1, n); z = r.uniform(Z0, Z1, n); k = ok(x, z); x, z = x[k], z[k]; y = H(x, z); m = len(x); B = np.stack([x, y - .01, z], 1); V = []; col = r.integers(0, len(LAWN), m)
    for b in range(3):
        a = r.uniform(0, 6.283, m); w = r.uniform(.008, .016, m); hb = r.uniform(*hh, m) * (1 - .15 * b); L = r.uniform(.02, .10, m); a2 = r.uniform(0, 6.283, m); d = np.stack([np.cos(a) * w, 0 * a, np.sin(a) * w], 1); q = B + np.stack([np.cos(a2) * .03, 0 * a, np.sin(a2) * .03], 1); V.append(np.stack([q - d, q + d, q + np.stack([np.cos(a2) * L, hb, np.sin(a2) * L], 1)], 1))
    V = np.stack(V, 1)
    for c in range(len(LAWN)):
        q = V[col == c].reshape(-1, 3)
        if len(q): s.put('LEAF:' + LAWN[c], (q, np.arange(len(q)).reshape(-1, 3)), node, tess=0, ang=20)
def blooms(s, P, N, size, cols, node='summer', seed=1):
    """little five-petal flowers"""
    r = np.random.default_rng(seed); n = len(P); k = r.integers(0, len(cols), n); T0 = []
    for i in range(5): a = i * 1.2566; T0 += [[0, 1 + i * 2, 2 + i * 2]]
    base = [[0, 0, .10]] + [q for i in range(5) for q in ((math.cos(i * 1.2566 - .5), math.sin(i * 1.2566 - .5), .35), (math.cos(i * 1.2566 + .5), math.sin(i * 1.2566 + .5), .35))]; base = A_(base, float)
    for c in range(len(cols)):
        V, T = [], []
        for j in np.flatnonzero(k == c):
            nn = A_(N[j] + r.normal(0, .35, 3), float); nn /= np.linalg.norm(nn); u = np.cross(nn, [.3, .1, .9]); u /= np.linalg.norm(u); v = np.cross(nn, u); q = base * size * r.uniform(.8, 1.2); V.append(P[j] + q[:, :1] * u + q[:, 1:2] * v + q[:, 2:] * nn); T.append(A_(T0) + 11 * len(T))
        if V: s.put('LEAF:' + cols[c], (np.concatenate(V), np.concatenate(T)), node, tess=0, ang=20)
def geranium(s, f, node='summer', seed=1, w=.13, cols=('d81e28', 'e8323c', 'c01830')):
    """terracotta pot, round leaves, red heads"""
    r = np.random.default_rng(seed); L = pen(s, f, node); L('P:a85a34:.85', lathe([(0, 0), (w * .68, 0), (w * .95, w * 1.35), (w * 1.08, w * 1.35), (w * 1.08, w * 1.62), (w * .94, w * 1.62), (w * .90, w * 1.45), (0, w * 1.45)], n=22)); keep = s.r; s.r = np.random.default_rng(seed + 9)
    n = 90; a = r.random(n) * 6.283; q = np.sqrt(r.random(n)) * w * 1.75; y = w * 1.5 + r.random(n) * w * 1.6 * (1 - q / (w * 2.4)); p = np.stack([np.cos(a) * q, y, np.sin(a) * q], 1); N = np.stack([np.cos(a) * .5, 0 * a + 1, np.sin(a) * .5], 1); leaves(s, f, p, N, w * .62, ('3f7030', '548a3a', '2f5c28'), node, .95, fold=.08, jit=.4); s.r = keep; P, M = [], []
    for i in range(7):
        a = r.random() * 6.283; q = r.random() * w * 1.2; c = A_([math.cos(a) * q, w * (3.0 + r.random() * .9), math.sin(a) * q]); L('P:4a7a34:.8', T_([(c[0] * .4, w * 1.6, c[2] * .4), tuple(c)], w * .022, 4), tess=0); d = r.normal(0, 1, (16, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); d[:, 1] = np.abs(d[:, 1]); P.append(c + d * w * .24); M.append(d)
    P = np.concatenate(P); M = np.concatenate(M); g = A_([f.p(*q) for q in P]); o = f.p(0, 0, 0); m = A_([f.p(*q) for q in M]) - o; blooms(s, g, m, w * .115, cols, node, seed)
def parasol(s, f, node='summer', h=2.25, r_=1.35, cols=('d83a2c', 'f4ecd8')):
    L = pen(s, f, node); L('P:e8e8e4:.4:.2', cyl(.022, h, 'y', (0, h / 2, 0), 14)); L('M:concrete', bevel(cyl(.24, .09, 'y', (0, .045, 0), 28), .012, 1)); K = 8
    for i in range(K):
        a, b = i / K * 6.283, (i + 1) / K * 6.283; n = 5; V, T = [], []
        for j in range(n + 1):
            t = j / n; R_ = r_ * t; y = h - .02 - .36 * t ** 1.35
            for u in range(4): q = a + (b - a) * u / 3; sag = 1 - .045 * math.sin(u / 3 * math.pi) * t; V.append([math.cos(q) * R_ * sag, y, math.sin(q) * R_ * sag])
        for j in range(n):
            for u in range(3): o = j * 4 + u; T += [[o, o + 1, o + 5], [o, o + 5, o + 4]]
        for u in range(3): o = n * 4 + u; k = len(V); V += [[V[o][0], V[o][1] - .11, V[o][2]], [V[o + 1][0], V[o + 1][1] - .11, V[o + 1][2]]]; T += [[o, o + 1, k + 1], [o, k + 1, k]]
        V, T = A_(V, float), A_(T); V, T = np.concatenate([V, V - [0, .004, 0]]), np.concatenate([T[:, ::-1], T + len(V)]); s.loc(f, 'P:' + cols[i % 2] + ':.85', (V, T), node, tess=0, ang=70); L('P:d8d8d4:.4:.5', T_([(0, h - .05, 0), (math.cos(a) * r_ * .97, h - .39, math.sin(a) * r_ * .97)], .006, 5), tess=0)
def laundry(s, a, b, node='summer', seed=2):
    """a washing line with sheets, shirts and one heroic pair of long johns"""
    r = np.random.default_rng(seed); a, b = A_(a, float), A_(b, float); d = b - a; L = np.linalg.norm(d); e = d / L; n = A_([-e[2], 0, e[0]]); line = lambda t: a + d * t - [0, .22 * 4 * t * (1 - t), 0]; s.put('CABLE', tube(A_([line(t) for t in np.linspace(0, 1, 24)]), .004, 5), node, tess=0); x = .35
    for w, h, c, kind in ((1.25, 1.05, 'e8ecf4', 0), (.52, .62, '4a78b8', 1), (.50, .60, 'd8564a', 1), (.42, .92, 'f0ead8', 2), (.95, .80, 'e8c878', 0), (.50, .60, '6a9a5a', 1), (.60, .36, 'd8a0b8', 0)):
        if x + w > L - .2: break
        def pat(P2, w=w, h=h, x=x): t = (x + P2[:, 0]) / L; o = A_([line(q) for q in t]); return o + np.outer(P2[:, 1], [0, 1, 0]) + np.outer(np.sin(P2[:, 0] * 9 + x * 5) * .035 * (-P2[:, 1] / h) + np.sin(P2[:, 1] * 5) * .02, n)
        q = sbox(0, -h, w, 0) if kind == 0 else pol([(0, 0), (w, 0), (w * 1.18, -h * .34), (w * .98, -h * .42), (w * .92, -h * .28), (w * .92, -h), (w * .08, -h), (w * .08, -h * .28), (w * .02, -h * .42), (-w * .18, -h * .34)]) if kind == 1 else pol([(0, 0), (w, 0), (w * .98, -h), (w * .62, -h), (w * .5, -h * .32), (w * .38, -h), (w * .02, -h)])
        P, T = pt(pZ(q, -.003, .003).refine_to_length(.09)); W = pat(P); W = W + np.outer(P[:, 2], n); s.put('P:' + c + ':.92', (W, T), node, tess=0, ang=70)
        for t in (.06, .94): c_ = line((x + w * t) / L); s.put('P:d8a868:.7', cbox(.012, .07, .012, tuple(c_)), node, tess=0)
        x += w + .16
