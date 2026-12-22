"""Hair-card grooming: cards grow from the scalp, follow a comb field, slide over head/shoulders and fall with gravity."""
import numpy as np, cv2, math
def strand_texture(path, W=2048, S=1024, strips=8):
    """8 vertical strips, dense -> sparse; rgb = strand brightness, a = coverage"""
    r = np.random.default_rng(4); A = np.zeros((S, W), np.float32); V = np.full((S, W), .3, np.float32); w = W // strips; ys = np.arange(0, S + 1, 8)
    for k in range(strips):
        n = [210, 180, 150, 120, 92, 66, 40, 20][k]; ncl = [14, 13, 12, 10, 9, 7, 5, 4][k]; cc = r.uniform(10, w - 10, ncl)
        for j in range(n):
            c = cc[r.integers(ncl)]; x0 = np.clip(c + r.normal() * w * .06, 4, w - 4) if r.random() < .75 else r.uniform(4, w - 4); amp = r.uniform(0, 9) * (1 + k * .2); ph = r.uniform(0, 6.3); fr = r.uniform(.4, 1.3); L = r.uniform(.62, 1.) if k < 5 else r.uniform(.4, 1.); th = r.uniform(1.1, 2.6); y = ys[(ys <= S * L) & (ys >= S * r.uniform(0, .05))]; t = y / S; conv = (c - x0) * .55 * t ** 1.5; xs = np.clip(x0 + amp * np.sin(ph + t * 6.3 * fr) * t + conv, 1, w - 2) + k * w; v = float(np.clip(r.normal(.68, .2), .25, 1)); m = len(y) - 1
            for lo, hi, tk in ((0, int(m * .8), th), (int(m * .8), m, max(1, th * .5))):
                if hi > lo: pt = np.round(np.stack([xs[lo:hi + 1], y[lo:hi + 1]], 1) * 8).astype(np.int32); cv2.polylines(V, [pt], False, v, int(round(tk)), cv2.LINE_AA, 3); cv2.polylines(A, [pt], False, 1., int(round(tk)), cv2.LINE_AA, 3)
    V = np.where(A > .05, V, 0); k_ = np.ones((3, 3), np.float32); m = (A > .05).astype(np.float32); f = V.copy()
    for _ in range(6): c = cv2.filter2D(m, -1, k_); g = (m == 0) & (c > 0); f[g] = cv2.filter2D(f, -1, k_)[g] / c[g]; m[g] = 1
    f[m == 0] = .6; cv2.imwrite(path, (np.stack([f] * 3 + [np.clip(A, 0, 1)], -1) * 255).astype(np.uint8))
def hairline(az, p):  # min height above eye level as a function of azimuth (0 = front, pi = back)
    a = np.degrees(np.abs(az)); return np.interp(a, [0, 25, 50, 68, 84, 100, 118, 150, 180], p)
FEM = [.066, .063, .040, .000, -.022, .012, -.030, -.070, -.082]; MAL = [.070, .070, .056, .016, -.028, .012, -.022, -.062, -.074]; BALD = [.20, .20, .20, .075, -.006, .010, -.022, -.062, -.074]
class Drape:
    """distance field of body + clothes with pockets (collar gaps, open fronts) closed, so long hair lies on top of the coat"""
    def __init__(s, body, garments, chin, h=.005, close=.028):
        from scipy import ndimage as nd; s.h = h; s.lo = np.array([-.34, chin - .62, body.V[:, 2].min() - .12]); up = max([chin] + [q.P[(np.abs(q.P[:, 0]) < .08) & (q.P[:, 2] < body.J['head'][2] - .04)][:, 1].max(initial=chin) for q in garments]); hi = np.array([.34, up + .08, .34]); s.n = np.ceil((hi - s.lo) / h).astype(int); G = np.zeros(s.n, bool); r = np.random.default_rng(1)
        for V, T in [(body.V, body.T)] + [(q.P, q.T) for q in garments]:
            a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; ar = np.linalg.norm(np.cross(b - a, c - a), axis=1) / 2; k = np.maximum(1, np.ceil(ar / (h * h * .30)).astype(int)); i = np.repeat(np.arange(len(T)), k); w = r.dirichlet([1, 1, 1], len(i)); p = a[i] * w[:, :1] + b[i] * w[:, 1:2] + c[i] * w[:, 2:]; j = np.floor((p - s.lo) / h).astype(int); m = ((j >= 0) & (j < s.n)).all(1); j = j[m]; G[j[:, 0], j[:, 1], j[:, 2]] = True
        R = int(round(close / h)); P = np.pad(G, R + 1); d = nd.distance_transform_edt(~P); C = nd.distance_transform_edt(d <= R) > R; C = (C | P)[R + 1:-R - 1, R + 1:-R - 1, R + 1:-R - 1]
        for y in range(s.n[1]): C[:, y] = nd.binary_fill_holes(C[:, y])
        s.D = nd.gaussian_filter(((nd.distance_transform_edt(~C) - nd.distance_transform_edt(C)) * h).astype(np.float32), 1.2); s.g = np.stack(np.gradient(s.D, h), -1); s.top = max(chin - .005, up + .022); print('collar top', round(up - chin, 3))
    def __call__(s, X):
        from scipy.ndimage import map_coordinates as mc; q = ((X - s.lo) / s.h - .5).T; d = mc(s.D, q, order=1, mode='nearest'); g = np.stack([mc(s.g[..., i], q, order=1, mode='nearest') for i in range(3)], 1); g /= np.linalg.norm(g, axis=1, keepdims=True) + 1e-9; return d, g, np.clip((s.top - X[:, 1]) / .03, 0, 1)
class Groom:
    drape = None
    def __init__(s, body, seed=1):
        s.b = body; s.r = np.random.default_rng(seed); e = body.J['eyeL']; s.ey = e[1]; s.c = np.array([0, e[1] + .022, e[2] - .082]); s.cards = []
    def roots(s, n, line, top=9., jitter=.004):
        b = s.b; T = b.T; hw = b.fw('head'); T = T[hw[T].min(1) > .5]; c = b.V[T].mean(1); d = c - s.c; az = np.arctan2(d[:, 0], d[:, 2]); m = (c[:, 1] - s.ey > hairline(az, line)) & (c[:, 1] - s.ey < top); nr = b.N[T].mean(1); m &= (nr * d).sum(1) > 0; m &= ~((np.abs(np.degrees(az)) > 78) & (np.abs(np.degrees(az)) < 116) & (np.abs(d[:, 0]) > .078) & (c[:, 1] < s.ey + .03)); T = T[m]; a = np.linalg.norm(np.cross(b.V[T[:, 1]] - b.V[T[:, 0]], b.V[T[:, 2]] - b.V[T[:, 0]]), axis=1); i = s.r.choice(len(T), n, p=a / a.sum()); w = s.r.dirichlet([1, 1, 1], n); P = (b.V[T[i]] * w[..., None]).sum(1); N = (b.N[T[i]] * w[..., None]).sum(1); return P, N / np.linalg.norm(N, axis=1, keepdims=True)
    def grow(s, P, N, flow, length, seg=12, k=.45, lift=.5, clear=(.004, .02), wave=(0, 0), curl=0., width=(.012, .02), strips=(0, 6), grav=.0, tint=(.85, 1.1), sd=True, cscale=1., hug=.75, sub=1):
        """flow(p, root, t) -> direction; all cards integrated together (vectorised)"""
        n = len(P); r = s.r; L = np.array([length(p) for p in P]) if callable(length) else np.full(n, length); L = L * r.uniform(.86, 1.08, n); cl = r.uniform(*clear, n) * cscale; X = P + N * .002; D = None; pts = [X.copy()]; ns = [N.copy()]; ph = r.uniform(0, 6.28, n); fr = r.uniform(.8, 1.2, n)
        for q in range(seg):
            t = q / seg; F = flow(X, P, t); F = F / (np.linalg.norm(F, axis=1, keepdims=True) + 1e-9)
            if D is None: D = F * (1 - lift) + N * lift
            D = D * (1 - k) + F * k + np.array([0, -grav * t, 0]); D /= np.linalg.norm(D, axis=1, keepdims=True); X = X + D * (L / seg)[:, None]; d, nn = s.b.dist(X); c = cl * min(1, .35 + t * 2.5); push = np.maximum(c - d, 0); X = X + nn * push[:, None]
            if s.drape is not None:
                for _ in range(3): dd, gg, wt = s.drape(X); X = X + gg * (np.maximum(c + .009 - dd, 0) * wt)[:, None]
                nn = nn * (1 - wt[:, None]) + gg * wt[:, None]
            pw = np.clip((X[:, 1] - s.ey + .07) / .06, 0, 1) * hug; X = X - nn * (np.maximum(d - c - .002, 0) * pw)[:, None]; ns.append(nn); pts.append(X.copy())
        C = np.stack(pts, 1); NN = np.stack(ns, 1)
        if sub > 1:   # Catmull-Rom refinement so tight curls stay round up close
            m = C.shape[1]; q = np.linspace(0, m - 1, seg * sub + 1); i1 = np.minimum(q.astype(int), m - 2); e = (q - i1)[None, :, None]; g0 = lambda A, k: A[:, np.clip(k, 0, m - 1)]; a, b, c, d = g0(C, i1 - 1), g0(C, i1), g0(C, i1 + 1), g0(C, i1 + 2); C = .5 * (2 * b + (c - a) * e + (2 * a - 5 * b + 4 * c - d) * e ** 2 + (3 * b - a - 3 * c + d) * e ** 3); NN = g0(NN, i1) * (1 - e) + g0(NN, i1 + 1) * e; seg = seg * sub
        tg = np.gradient(C, axis=1); tg /= np.linalg.norm(tg, axis=2, keepdims=True) + 1e-9; out = C - s.c; out[..., 1] *= .35; out /= np.linalg.norm(out, axis=2, keepdims=True) + 1e-9; fl = np.clip((C[..., 1] - (s.ey - .10)) / .08, 0, 1)[..., None]; O = NN * fl + out * (1 - fl); O -= tg * (O * tg).sum(2, keepdims=True); O /= np.linalg.norm(O, axis=2, keepdims=True) + 1e-9; W = np.cross(tg, O); W /= np.linalg.norm(W, axis=2, keepdims=True) + 1e-9
        tt = np.linspace(0, 1, seg + 1)[None, :, None]
        if wave[0]: a = np.sin(ph[:, None] + tt[..., 0] * wave[1] * fr[:, None])[..., None] * wave[0] * np.minimum(1, tt * 2.2); C = C + W * a + O * np.cos(ph[:, None] + tt[..., 0] * wave[1] * fr[:, None])[..., None] * wave[0] * .55 * np.minimum(1, tt * 2)
        w = r.uniform(*width, n)[:, None, None] * (1 - .45 * tt ** 3) * np.minimum(1, .38 + tt * 3.4); st = r.integers(*strips, n); tn = r.uniform(*tint, n); s.cards.append((C - W * w / 2, C + O * w * .16, C + W * w / 2, O, W, st, tn, np.repeat(tt[None, 0, :, 0], n, 0))); return s
    def mesh(s, strips=8):
        P = []; N = []; U = []; C = []; T = []; k = 0
        for a, m, b, O, W, st, tn, tt in s.cards:
            n, g = a.shape[:2]; v = np.stack([a, m, b], 2).reshape(-1, 3); nn = np.stack([O - W * .22, O, O + W * .22], 2).reshape(-1, 3); u = (st[:, None, None] + np.array([.03, .5, .97])) / strips; u = np.broadcast_to(u, (n, g, 3)); vv = np.broadcast_to(1 - tt[:, :, None] * .985 - .005, (n, g, 3)); c = tn[:, None, None] * (.5 + .5 * np.minimum(1, tt * 3.2))[:, :, None]; c = np.broadcast_to(c, (n, g, 3)); i = (np.arange(n)[:, None] * g * 3 + np.arange(g - 1)[None] * 3).reshape(-1, 1) + k
            for q in (0, 1): T.append(np.concatenate([i + [q, q + 3, q + 1], i + [q + 1, q + 3, q + 4]]))
            P.append(v); N.append(nn); U.append(np.stack([u, vv], -1).reshape(-1, 2)); C.append(c.reshape(-1)); k += len(v)
        N = np.concatenate(N); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; return np.concatenate(P), N, np.concatenate(U), np.concatenate(C), np.concatenate(T)
# ------------------------------------------------------------ styles
def tangent(F, N): return F - N * (F * N).sum(1, keepdims=True)
def f_part(part=0., back=.35, fall=.55, out=.0, cz=0., ey=1.6):
    """parted hair: sideways while on the crown, straight down once past the temples, slight tuck below the jaw"""
    def f(X, R, t):
        sg = np.sign(R[:, 0] - part); sg[sg == 0] = 1; h = np.clip((X[:, 1] - ey - .045) / .075, 0, 1); h = h * h * (3 - 2 * h); fz = np.clip((R[:, 2] - cz + .055) / .06, 0, 1); fz = fz * fz * (3 - 2 * fz); s_ = h * (.10 + .90 * fz); face = np.clip((X[:, 2] - cz - .035) / .03, 0, 1) * np.clip((.086 - np.abs(X[:, 0])) / .02, 0, 1) * np.clip((X[:, 1] - ey + .10) / .05, 0, 1); s_ = np.maximum(s_, face * 1.25); h = np.maximum(h, face * .93); lo = np.clip((ey - .06 - X[:, 1]) / .08, 0, 1) * np.clip((np.abs(X[:, 0]) - .07) / .05, 0, 1); return np.stack([sg * (s_ * .95 - .22 * lo) + sg * out * t, -.25 - 1.7 * (1 - h), np.where(R[:, 2] > cz + .10, -back, -back * 1.2) * (.25 + .75 * h) * np.clip((X[:, 1] - ey + .10) / .1, 0, 1) - .30 * lo * (X[:, 2] > cz + .02)], 1)
    return f
def long_hair(g, L=.52, part=0., n=300, wave=(.006, 9), line=FEM, layers=((.002, .007), (.006, .015)), width=(.016, .028), front=.0, tint=(.8, 1.15), back=.35, wisps=1.):
    P, N = g.roots(n, line); ln = lambda p: L * (1.0 if p[2] < g.c[2] + .02 else .94)
    g.grow(P[: n // 2], N[: n // 2], f_part(part, back, cz=g.c[2], ey=g.ey), ln, 14, clear=layers[0], wave=(wave[0] * .7, wave[1]), width=width, strips=(0, 3), tint=(tint[0], 1.), lift=.25); g.grow(P[n // 2:], N[n // 2:], f_part(part, back, cz=g.c[2], ey=g.ey), ln, 14, clear=layers[1], wave=wave, width=width, strips=(1, 6), tint=tint, lift=.3)
    P, N = g.roots(int(70 * wisps), line); g.grow(P, N, f_part(part, back * .8, cz=g.c[2], ey=g.ey), lambda p: L * 1.02, 14, clear=(.012, .022), wave=(wave[0] * 1.6, wave[1] * 1.2), width=(.012, .02), strips=(5, 8), tint=(.95, tint[1] * 1.06), lift=.3)
    m = 60; z = np.linspace(g.c[2] + .088, g.c[2] - .085, m); i = g.b.tree.query(np.stack([np.full(m, part), np.full(m, g.ey + .16), z], 1))[1]; V = g.b.V[g.b.used[i]].copy(); V[:, 0] = part; V[:, 2] = V[:, 2] * .3 + z * .7; NN = g.b.N[g.b.used[i]]; V = V + NN * np.maximum(.001 - g.b.dist(V)[0], 0)[:, None]
    for q in (0, 1):
        for sg in (-1, 1): g.grow(V + [sg * .0012, 0, 0], NN, f_part(part, back, cz=g.c[2], ey=g.ey), L, 14, clear=((.003, .006), (.007, .013))[q], wave=wave, width=(.014, .022), strips=(0, 3), tint=(.9, 1.05), lift=.18)
    return g
