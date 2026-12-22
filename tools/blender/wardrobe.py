"""Cast definitions. Hair, clothes and colours follow the reference sheet; every face is an invented one."""
import numpy as np, cv2, math, os
import mh, garment as G, hair as H
from garment import Garment, sm
from glb import normals
TEX = os.environ.get('TEXDIR', '/tmp/claude-0/s/948416265220/scratchpad/work/tex/')
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
ARM = [n for n in mh.NAMES if n[:-1] in ('arm', 'fore', 'ftw')]; TOR = ['hips', 'spine', 'chest', 'chest2', 'clavL', 'clavR']; HANDS = [n for n in mh.NAMES if n[:4] == 'hand' or (n[0] == 'f' and n[1].isdigit())]
D = {}  # shapes shorthand
def bodyaxis(b):
    ys = np.linspace(.0, 2., 81); z = []
    for y in ys: m = np.abs(b.V[b.used][:, 1] - y) < .03; q = b.V[b.used][m]; q = q[np.abs(q[:, 0]) < .12]; z.append((q[:, 2].max() + q[:, 2].min()) / 2 if len(q) else np.nan)
    z = np.array(z); ok = ~np.isnan(z); return lambda y: np.interp(y, ys[ok], z[ok])
def armlab(ch, C):   # 0 front, 1 back torso, 2/3 left sleeve up/down, 4/5 right
    b = ch.b; d, i = b.tree.query(C, k=4); a = b.fw(*ARM)[b.used[i]].mean(1); ax = bodyaxis(b)(C[:, 1]); lab = np.where(C[:, 2] > ax, 0, 1)
    for S_, o in (('L', 2), ('R', 4)):
        A, B, H_ = b.J['arm' + S_], b.J['fore' + S_], b.J['hand' + S_]; sd = (C[:, 0] > 0) if S_ == 'L' else (C[:, 0] < 0); m = (a > .5) & sd; t = np.clip(np.abs(C[:, 0]), 0, 9); X = [abs(A[0]), abs(B[0]), abs(H_[0])]; o_ = np.argsort(X); az = np.interp(t, np.array(X)[o_], np.array([A[2], B[2], H_[2]])[o_]); lab = np.where(m, np.where(C[:, 2] > az, o, o + 1), lab)
    return lab
def top(ch, name, off, hem, smooth=18, sleeve=None, collar=None, open_=None, size=1024, drape={}, minoff=.008, female=False, sub=1, neckcut=.5, extra_mask=None, hull=None, snug=None):
    hull = (.6 if off >= .02 and not open_ else .35 if off >= .018 else 0.) if hull is None and not callable(off) else (hull or 0.)
    b = ch.b; V = b.V; hw = b.fw(*HANDS); nk = b.fw('neck', 'head'); lg = b.fw('thighL', 'thighR', 'shinL', 'shinR'); m = (nk < neckcut) & (hw < .5) & (V[:, 1] > hem - .02) & ((b.fw(*TOR, *ARM) > .4) | ((lg > .3) & (V[:, 1] > hem)))
    if sleeve is not None: m &= ~sleeve(b)
    if extra_mask is not None: m &= extra_mask(b)
    J = b.J; nb = J['neck']; core = b.V[b.used]; crotch = core[np.abs(core[:, 0]) < .012][:, 1]; crotch = crotch[crotch > .3 * core[:, 1].max()].min(); top_ = max(hem, crotch + .055)
    if top_ > hem: m &= V[:, 1] > top_ - .02
    armw = b.fw(*ARM, *HANDS)
    def post(g):
        if hull: g.hullify(hull, top_, J['chest2'][1] + .02, armw)
        if top_ > hem + .01: g.hang(hem)
    q = Garment(name, b).from_body(m, off, smooth, minoff, sub, top_, post=post)
    if open_: q.cutfront(open_)
    P0 = lambda P: np.maximum(sm(.17, .10, np.linalg.norm((P - [0, nb[1] + .02, nb[2]]) * [1, 1.3, 1], axis=1)), 0)
    if drape is not None:
        cu = lambda P: P0(P) + sum(.6 * sm(.07, .03, np.linalg.norm(P - J['hand' + s], axis=1)) for s in 'LR'); q.drape(cu, **{**dict(frames=26, shrink=-.05), **drape})
    q.tidy()
    if collar: q.collar(collar, lining=not open_, snug=snug)
    q.hems(); q.weights(5); q.unwrap(lambda C: armlab(ch, C), size); q.raster(); b.cover |= erode(b, m, 3 if not open_ else 5, open_); ch.garments.append(q); return q
def erode(b, m, n=3, open_=None):
    F = b.F; m = m.copy()
    if open_: m &= ~((np.abs(b.V[:, 0]) < .16) & (b.V[:, 2] > b.J['chest'][2]))
    for _ in range(n): bad = np.zeros(len(m), bool); f = ~m[F].all(1); bad[np.unique(F[f])] = True; m &= ~bad
    return m
def pants(ch, name='pants', off=.022, waist=None, ankle=None, size=1024, drape={}, smooth=12, flare=0.):
    b = ch.b; V = b.V; J = b.J; waist = waist or J['hips'][1] + .06; ankle = ankle or J['footL'][1] + .03; m = (V[:, 1] < waist) & (V[:, 1] > ankle) & (b.fw(*HANDS, *ARM) < .1); q = Garment(name, b).from_body(m, (lambda P: off + flare * sm(.55, .1, P[:, 1])), smooth, .006, 1)
    if drape is not None: q.drape(lambda P: sm(waist - .10, waist - .03, P[:, 1]) + .35 * sm(ankle + .05, ankle + .01, P[:, 1]), **{**dict(frames=22, shrink=-.045), **drape})
    q.tidy(); q.hems(); q.weights(4)
    def lab(C): l = np.where(C[:, 0] > 0, 0, 2); az = np.interp(C[:, 1], [J['footL'][1], J['shinL'][1], J['thighL'][1]], [J['footL'][2], J['shinL'][2], J['thighL'][2]]); return l + (C[:, 2] > az)
    q.unwrap(lab, size); q.raster(); b.cover |= erode(b, m, 3); ch.garments.append(q); return q
def skirt(ch, name, y0, y1, rad, size=1024, drape={}, rings=26, open_=None):
    q = Garment(name, ch.b).tube(y0, y1, rings, rad)
    if open_: q.cutfront(open_)
    q.drape(lambda P: sm(y0 - .05, y0 - .015, P[:, 1]), **{**dict(frames=30, shrink=-.02, tens=14, bend=.4), **drape}); q.hems(); q.weights(4, skirt=(y0 - .12, 70)); ax = ch.b.J['hips'][2]; q.unwrap(lambda C: (C[:, 2] > ax).astype(int), size); q.raster(); ch.garments.append(q); return q
def _leather(i, c):
    l = i.mean(2, keepdims=True); o = np.clip(l * 5.5 * (c + .02) + c * .25, 0, 1); o[:int(i.shape[0] * .30), int(i.shape[1] * .80):] = c * .5; return o.astype(np.float32)
def boots(ch, h=.26, col=(.10, .09, .09), sole=None, name='boots', heel=.012, paint=None, off=.015, fur=None):
    """leather winter boot: laced shoe body plus a padded shaft"""
    b = ch.b; V = b.V; g = float(np.mean(col)); c = np.array(col)
    P = ch.mhcloth('shoes04', 'shoes', 512, rough=.55, recolor=lambda i: _leather(i, c), inflate=.002)
    leg = b.fw('footL', 'footR', 'shinL', 'shinR'); fy = b.J['footL'][1]; m = (leg > .5) & (V[:, 1] < h) & (V[:, 1] > fy - .055) & (V[:, 2] < b.J['footL'][2] + .085); q = Garment(name, b).from_body(m, off, 16, .006, 1); q.hems(.006, .02); q.weights(2); q.unwrap(lambda C: np.where(C[:, 0] > 0, 0, 2) + (np.abs(C[:, 0]) > abs(b.J['footL'][0])), 512); q.raster(); q.fill(col); p = q.pos
    if paint: paint(ch, q)
    q.folds(.9, (9, 40), at=np.exp(-((p[..., 1] - fy - .03) / .04) ** 2)); q.line(np.where(p[..., 1] > h - .06, p[..., 1] - (h - .022), 9), .0015); q.grime((.45, .43, .4), .25, 5, (.03, .12, .8)); b.cover |= erode(b, m, 2); ch.garments.append(q)
    if fur: q.paint(sm(h - .03, h - .02, p[..., 1]), fur, .6)
    return q
def _resample(c, n):
    c = np.concatenate([c, c[:1]]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]; t = np.linspace(0, d[-1], n, endpoint=False); return np.stack([np.interp(t, d, c[:, k]) for k in (0, 1)], 1)
def cap(ch, name, line, off=.012, smooth=20, col=None, tile=None, detail='knit', rough=.9, bulge=0., size=512, k=2.):
    """beanie / headscarf shell over the scalp"""
    b = ch.b; ey = b.J['eyeL'][1]; c = np.array([0, ey + .022, b.J['eyeL'][2] - .082]); d = b.V - c; az = np.arctan2(d[:, 0], d[:, 2]); m = (b.fw('head') > .5) & (b.V[:, 1] - ey > H.hairline(az, line)); q = Garment(name, b).from_body(m, lambda P: off + bulge * sm(ey + .02, ey + .12, P[:, 1]) * sm(.06, -.06, P[:, 2] - c[2]), smooth, off * .8, 1); q.hems(.004, .012); q.weights(0); q.W[:] = 0; q.W[:, mh.NAMES.index('head')] = 1; q.unwrap(lambda C: (C[:, 0] > 0).astype(int), size); q.raster()
    if tile: q.tile(*tile)
    else: q.fill(col)
    q.dt = (detail, rough); ch.garments.append(q); return q
# ------------------------------------------------------------ accessories
def torus(c, R, r, ax, n=28, m=8, sx=1, sy=1, rot=None):
    P = []; ax = np.array(ax, float); ax /= np.linalg.norm(ax); u = np.cross(ax, [0, 1, 0] if abs(ax[1]) < .9 else [1, 0, 0]); u /= np.linalg.norm(u); v = np.cross(ax, u)
    for i in range(n):
        a = 2 * np.pi * i / n; d = u * math.cos(a) * sx + v * math.sin(a) * sy
        for j in range(m): t = 2 * np.pi * j / m; P.append(np.array(c) + d * R + (d / np.linalg.norm(d)) * r * math.cos(t) + ax * r * math.sin(t))
    T = []
    for i in range(n):
        for j in range(m): a, b, c_, d_ = i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + (j + 1) % m, i * m + (j + 1) % m; T += [[a, b, c_], [a, c_, d_]]
    P = np.array(P); T = np.array(T); N = normals(P, T); s = ((P - c) * N).sum(); return (P, T, N) if s > 0 else (P, T[:, ::-1], -N)
def rod(a, b, r, m=8):
    a, b = np.array(a, float), np.array(b, float); d = b - a; d /= np.linalg.norm(d); u = np.cross(d, [0, 1, 0] if abs(d[1]) < .9 else [1, 0, 0]); u /= np.linalg.norm(u); v = np.cross(d, u); P = [p + (u * math.cos(t) + v * math.sin(t)) * r for p in (a, b) for t in np.linspace(0, 2 * np.pi, m, endpoint=False)]; T = [[i, (i + 1) % m, m + i] for i in range(m)] + [[(i + 1) % m, m + (i + 1) % m, m + i] for i in range(m)]; P = np.array(P); T = np.array(T); N = normals(P, T); s = ((P - (a + b) / 2) * N).sum(); return (P, T, N) if s > 0 else (P, T[:, ::-1], -N)
def earrings(ch, R=.022, r=.0016, col=(.95, .74, .36), drop=.0):
    b = ch.b; ey = b.J['eyeL'][1]
    for sg in (1, -1):
        v = b.V[b.used]; m = (np.abs(v[:, 1] - (ey - .038)) < .012) & (v[:, 0] * sg > .05) & (b.fw('head')[b.used] > .8); p = v[m][np.argmax(v[m][:, 0] * sg)]; P, T, N = torus(p + [sg * .004, -R - drop, 0], R, r, (0, 0, 1) if False else (1, 0, .35 * sg)); ch.solid('ear', P, T, 'GOLD', col, .22, 1, 'head', N)
def aviators(ch):
    b = ch.b; J = b.J; e = J['eyeL']; z = b.V[b.used][:, 2][np.abs(b.V[b.used][:, 1] - e[1]) < .02].max() + .001; fr = (.86, .70, .42)
    for sg in (1, -1):
        cx = sg * abs(e[0]) * 1.06; th = np.linspace(0, 2 * np.pi, 40, endpoint=False); X = .031 * np.cos(th) * (1 + .10 * np.sin(th) * -1); Y = .026 * np.sin(th) - .004; Y = np.where(Y < 0, Y * 1.12, Y * .82); X = X + np.where(np.sin(th) < 0, -.002 * sg, 0); cv = lambda x, y: -((x) ** 2) * 3.2 - (y ** 2) * 1.2; ring = np.stack([cx + X, e[1] - .004 + Y, z - .001 + cv(X * 1.0 + sg * .03, Y) * 1.], 1); c = ring.mean(0) + [0, 0, .003]; P = np.concatenate([ring, ring * .5 + c * .5 + [0, 0, .001], [c]]); n = 40; T = [[i, (i + 1) % n, n + i] for i in range(n)] + [[(i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)] + [[n + i, n + (i + 1) % n, 2 * n] for i in range(n)]; T = np.array(T); N = normals(P, T)
        if N[:, 2].mean() < 0: T = T[:, ::-1]; N = -N
        gr = np.clip((P[:, 1] - e[1]) / .03, -1, 1); vc = np.stack([.10 - .05 * gr, .055 - .03 * gr, .055 - .03 * gr, np.ones(len(P))], 1); ch.solid('lens', P, T, 'LENS', (1, 1, 1), .04, .35, 'head', N, vc=vc); q = [rod(ring[i], ring[(i + 1) % n], .0011, 6) for i in range(n)]
        for P, T, N in q: ch.solid('frame', P, T, 'GOLD', fr, .25, 1, 'head', N)
        v = b.V[b.used]; ear = v[(np.abs(v[:, 1] - (e[1] + .008)) < .012) & (v[:, 0] * sg > .062) & (v[:, 2] < e[2] - .07) & (b.fw('head')[b.used] > .8)]; er = ear[np.argmax(ear[:, 0] * sg)] if len(ear) else np.array([sg * .08, e[1], e[2] - .1]); hinge = ring[np.argmax(ring[:, 0] * sg)]; P, T, N = rod(hinge + [sg * .002, .008, -.002], er + [sg * .003, .006, 0], .0013); ch.solid('frame', P, T, 'GOLD', fr, .25, 1, 'head', N)
    for dy in (.006, .016): P, T, N = rod([-.012 - dy * .3, e[1] + dy, z + .003], [.012 + dy * .3, e[1] + dy, z + .003], .0012); ch.solid('frame', P, T, 'GOLD', fr, .25, 1, 'head', N)
def knot(ch, col_tile):   # scarf knot + tails at the nape
    b = ch.b; J = b.J; c = np.array([0, J['eyeL'][1] - .075, J['eyeL'][2] - .185]); 
    for k, (dx, L) in enumerate(((-.03, .13), (.035, .11))):
        n = 9; P = []
        for i in range(n):
            t = i / (n - 1); w = .012 + .035 * math.sin(min(1, t * 1.3) * 2.2); cen = c + [dx * t * 1.6, -L * t, -.012 - .02 * math.sin(t * 3)]
            for s_ in np.linspace(-1, 1, 5): P.append(cen + [w * s_, -.012 * abs(s_) * t, .008 * math.sin(s_ * 3 + k + t * 2)])
        P = np.array(P); T = np.array([[r * 5 + q, r * 5 + q + 1, r * 5 + q + 6] for r in range(n - 1) for q in range(4)] + [[r * 5 + q, r * 5 + q + 6, r * 5 + q + 5] for r in range(n - 1) for q in range(4)]); uv = np.stack([P[:, 0] * 4, P[:, 1] * 4], 1); W = np.zeros((len(P), len(mh.NAMES))); W[:, mh.NAMES.index('head')] = 1; N = normals(P, T); N = np.where(N[:, 2:3] > 0, -N, N); m = ch.g.material('SCARFTAIL', pbrMetallicRoughness={'baseColorFactor': [.45, .02, .03, 1], 'roughnessFactor': .85, 'metallicFactor': 0}, doubleSided=True); ch.addpart('scarftail', P, N, T, m, uv, W=W)
    th = np.linspace(0, np.pi, 7); ph = np.linspace(0, 2 * np.pi, 12, endpoint=False); P = np.array([c + [.022 * math.sin(a) * math.cos(q), .017 * math.cos(a), .016 * math.sin(a) * math.sin(q) - .004] for a in th for q in ph]); T = np.array([[r * 12 + i, r * 12 + (i + 1) % 12, r * 12 + 12 + i] for r in range(6) for i in range(12)] + [[r * 12 + (i + 1) % 12, r * 12 + 12 + (i + 1) % 12, r * 12 + 12 + i] for r in range(6) for i in range(12)]); ch.addpart('scarfknot', P, (P - c) / np.linalg.norm(P - c, axis=1, keepdims=True), T[:, ::-1], m, np.zeros((len(P), 2)), W=np.repeat(W[:1], len(P), 0))
# ------------------------------------------------------------ paints shared by several garments
def base_seams(ch, q, arm=True, side=True):
    p = q.pos; a = q.W[:, [mh.NAMES.index(x) for x in ARM]].sum(1); Lp = G.lap(G.adj(len(q.P), q.F)[0])
    for _ in range(40): a = a * .4 + (Lp @ a) * .6
    if arm: q.line(q.field(a, .5), .0012, None, -.6)
    if side: am = q.attr(a); ax = bodyaxis(ch.b)(p[..., 1].ravel()).reshape(p.shape[:2]); q.line(np.where((am < .45) & (np.abs(q.nor[..., 0]) > .4), p[..., 2] - ax, 9), .0011, None, -.45); q.line(np.where((am > .55) & (q.nor[..., 1] < -.3), p[..., 2] - np.interp(np.abs(p[..., 0]), [abs(ch.b.J['armL'][0]), abs(ch.b.J['foreL'][0]), abs(ch.b.J['handL'][0])], [ch.b.J['armL'][2], ch.b.J['foreL'][2], ch.b.J['handL'][2]]), 9), .0011, None, -.45)
    return q
def limbfolds(ch, q, amt=1., legs=False):
    q.folded = True
    p = q.pos; w = 0
    for S_ in 'LR':
        for j, r, k in ((('shin', .11, 1.), ('foot', .10, 1.2), ('thigh', .10, .7)) if legs else (('fore', .10, 1.), ('hand', .09, .9), ('arm', .09, .8))): c = ch.b.J[j + S_]; w = w + k * np.exp(-(((p - c) ** 2).sum(-1)) / (2 * (r * .7) ** 2))
    if not legs: w = w + .35 * np.exp(-((p[..., 1] - ch.b.J['spine'][1]) / .09) ** 2)
    q.folds(amt, at=np.clip(w, 0, 1.3) + .12); return q
def cuffs(ch, q, col, w=.05, rib=True):
    for S_ in 'LR':
        H_, F_ = ch.b.J['hand' + S_], ch.b.J['fore' + S_]; d = (H_ - F_) / np.linalg.norm(H_ - F_); t = ((q.pos - F_) @ d) - np.linalg.norm(H_ - F_); m = (t > -w) & (q.pos[..., 0] * (1 if S_ == 'L' else -1) > .15); q.paint(m, col); q.h += np.exp(-((t + w) / .0015) ** 2) * -.5 * (q.pos[..., 0] * (1 if S_ == 'L' else -1) > .15)
        if rib: a = np.arctan2(q.nor[..., 1], q.nor[..., 2]); q.h += m * np.sin(a * 46) * .3
    return q
def lips(ch, q, col, amt=.8, over=1.):
    m = ch.lipc; D_ = np.linalg.norm(ch.D['mbp'], axis=1) + np.linalg.norm(ch.D['fv'], axis=1); p = q.pos; e = np.hypot(p[..., 0] / (.027 * over), (p[..., 1] - m[1]) / (.0105 * over)); base = q.col; red = np.clip((base[..., 0] - base[..., 1]) * 4 - .55, 0, 1); a = sm(1.12, .8, e) * (p[..., 2] > m[2] - .035) * amt; q.col = q.col * (1 - a[..., None]) + np.array(col) * (.75 + .5 * cv2.cvtColor(base.astype(np.float32), cv2.COLOR_RGB2GRAY)[..., None]) * a[..., None]
def spot(q, c, r, col, a, sx=1., sy=1.):
    p = q.pos - np.array(c); d = np.sqrt((p[..., 0] / sx) ** 2 + (p[..., 1] / sy) ** 2 + (p[..., 2] * .5) ** 2); m = np.exp(-(d / r) ** 2) * a * q.msk; q.col = q.col * (1 - m[..., None]) + np.array(col) * m[..., None]
def eyeshadow(ch, q, col, a=.6, r=.018, wing=0.):
    for S_, sg in (('L', 1), ('R', -1)): e = ch.J['eye' + S_]; spot(q, e + [sg * .004 + sg * wing, .007, .012], r, col, a, 1.25, .62); spot(q, e + [sg * .003, -.006, .012], r * .8, col, a * .5, 1.2, .5)
def blush(ch, q, col, a=.3, r=.022):
    for sg in (1, -1): spot(q, ch.lipc + [sg * .042, .034, -.02], r, col, a)
exec(open(os.path.join(os.path.dirname(__file__), 'cast.py')).read())
