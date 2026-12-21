"""Neighbouring buildings and far scenery."""
from yard import *
def house(s, f, w=10., d=9., floors=2, h=2.75, base=.6, wall='M:stucco_drag:d9b98a', roof='gable', pitch=30, tile='M:rooftile', basem='M:stone_clad', win='P:ece9e2:.4', lit=.4, balcony=(), axis='x', chim=1, over=.6, tess=.55, doorx=None, seed=0, garl=None, detail=1, shutter=False, snowT=.18, door='P:4a2f1e:.5', attic=True, trim=None, cols=3, back=True):
    """f: ground-level centre of the front wall (front = +w). Returns eaves height"""
    r = np.random.default_rng(seed); s0 = s.tess; s.tess = tess; H = base + floors * h; q = lambda u, w_: (float(f.p(u, 0, w_)[0]), float(f.p(u, 0, w_)[2])); y0 = float(f.o[1]); sides = [((-w / 2, 0), (w / 2, 0), w), ((w / 2, 0), (w / 2, -d), d), ((w / 2, -d), (-w / 2, -d), w), ((-w / 2, -d), (-w / 2, 0), d)]
    gt = w / 2 * math.tan(math.radians(pitch)) if axis == 'z' else d / 2 * math.tan(math.radians(pitch))
    for i, (a, b, L) in enumerate(sides):
        if i == 2 and not back: continue
        holes = []; n = cols if i in (0, 2) else max(1, cols - 1)
        for k in range(floors):
            for c in range(n):
                u = L * (c + .5) / n + (r.uniform(-.25, .25) if n > 1 else 0); ww, wh = (r.choice([1.2, 1.5, 1.8]), 1.35) if i in (0, 2) else (r.choice([.8, 1.2]), 1.2)
                if i == 0 and k == 0 and doorx is not None and abs(u - (doorx + w / 2)) < 1.4: continue
                if i == 0 and k > 0 and any(abs(u - (bx + w / 2)) < bw / 2 for bx, bw, bk in balcony if bk == k): holes.append((u - .95, base + k * h + .06, u + .95, base + k * h + 2.15, 1)); continue
                holes.append((u - ww / 2, base + k * h + .85, u + ww / 2, base + k * h + .85 + wh, 0))
        dh = (doorx + w / 2 - .5, base, doorx + w / 2 + .5, base + 2.1) if i == 0 and doorx is not None else None; tp = None
        if roof == 'gable' and (i in (1, 3) if axis == 'x' else i in (0, 2)): tp = [(0, H), (L / 2, H + gt), (L, H)]; holes += [(L / 2 - .4, H + gt * .25, L / 2 + .4, H + gt * .25 + min(.9, gt * .4), 0)] if attic and gt > 1.6 else []
        g = s.wall(q(*a), q(*b), y0, y0 + H, .25, wall, wall, [x[:4] for x in holes] + ([dh] if dh else []), top=[(x, y0 + yy) for x, yy in tp] if tp else None); s.loc(g, basem, B(L + .06, base, .06, (L / 2, base / 2 - .001, .02), .01, 1), tess=1.2)
        if trim: s.loc(g, trim, B(L + .04, .16, .05, (L / 2, base + h, .02), .01, 1))
        for u0, v0, u1, v1, dr in holes: l_ = r.random() < lit; s.window(g, u0, v0, u1, v1, split=(.5,) if u1 - u0 > 1. else (), col=win, curtain='fake', lit=l_, t=.25, back=.12, sill=not dr, insill=False, blind=(r.uniform(.2, .6) if r.random() < .3 and not l_ else None))
        for u0, v0, u1, v1, dr in holes:
            if not dr: s.snow([g.p(u0 - .04, v0 + .006, -.06), g.p(u0 - .04, v0 + .006, .10), g.p(u1 + .04, v0 + .006, .10), g.p(u1 + .04, v0 + .006, -.06)], r.uniform(.05, .1), .08, .02, .09)
        if dh: s.loc(g, door, B(.98, 2.08, .06, ((dh[0] + dh[2]) / 2, base + 1.04, -.12), .01)); s.loc(g, 'P:c8b070:.3:1', B(.03, .16, .05, (dh[2] - .12, base + 1.02, -.07), .005)); [s.put('M:concrete', f(B(1.5 + .3 * k, base / 3, .32 * (k + 1), (doorx, base - (k + .5) * base / 3, .16 * (k + 1)), .012, 1))) for k in range(3)]; s.col(f(cbox(1.8, base, .9, (doorx, base / 2, .45)))); s.put(tile, f(xf(cbox(1.7, .06, 1.0), rot((1, 0, 0), 14), (doorx, base + 2.62, .45)))); s.snow([f.p(doorx - .85, base + 2.77, -.02), f.p(doorx - .85, base + 2.53, .94), f.p(doorx + .85, base + 2.53, .94), f.p(doorx + .85, base + 2.77, -.02)], .14, .2, .04, .18)
    for bx, bw, bk in balcony:
        y = base + bk * h; s.put('M:concrete', f(B(bw, .16, 1.15, (bx, y - .08, .575), .012, 1))); a_ = [q(bx - bw / 2 + .04, .0), q(bx - bw / 2 + .04, 1.1), q(bx + bw / 2 - .04, 1.1), q(bx + bw / 2 - .04, .0)]; sty = r.integers(0, 3) if detail else 1
        if sty == 0: s.belly_rail(a_, y0 + y, side=1, sp=.16, belly=.08, scroll=False)
        else: [s.bar_fence(a_[i], a_[i + 1], y0 + y, .95, .14 if sty == 1 else .5, 'P:%s:.5:.4' % r.choice(['3a3431', 'd8d6cf', '5a3a28']), tops=(0, 0), col=False) for i in range(3)]
        if sty == 2: [s.put('P:%s:.6' % r.choice(['b8a07a', 'c9c3b2', '8a5a3a']), pt(barx(a_[i], a_[i + 1], y0 + y + .08, .72, .02)), tess=0) for i in range(3)]
        s.snow([f.p(bx - bw / 2 + .1, y + .002, .55), f.p(bx - bw / 2 + .1, y + .002, 1.08), f.p(bx + bw / 2 - .1, y + .002, 1.08), f.p(bx + bw / 2 - .1, y + .002, .55)], .10, .25, .02, .22); s.col(f(cbox(bw, .16, 1.15, (bx, y - .08, .575))))
        if garl: garland(s, [f.p(bx - bw / 2 + .04, y + .98, 1.12), f.p(bx, y + .98, 1.14), f.p(bx + bw / 2 - .04, y + .98, 1.12)], .13, garl, .013, drop=.06)
    if roof == 'gable':
        ff = f.sub(0, H, -d / 2); s.gable_roof(-w / 2, w / 2, -d / 2, d / 2, 0, pitch, over, .5, tile, axis=axis, f=ff, snowT=snowT, cover=r.uniform(.86, .97)); yr = H + gt; e = over
        for sg in (1, -1):
            if axis == 'x': a, b = ff.p(-w / 2 - .5, -over * math.tan(math.radians(pitch)) - .02, sg * (d / 2 + over)), ff.p(w / 2 + .5, -over * math.tan(math.radians(pitch)) - .02, sg * (d / 2 + over)); icicles(s, a, b, int(w * 2.2), .4)
    else: s1 = Site(1); yr = H + .2 + (min(w, d) / 2 + over) * math.tan(math.radians(pitch)); _hip(s, f, w, d, H, pitch, over, tile, snowT, r)
    if garl: z = over if roof != 'gable' or axis == 'x' else .06; yy = H - (over * math.tan(math.radians(pitch)) if roof == 'gable' and axis == 'x' else 0) + .02; garland(s, [f.p(-w / 2 - .3, yy, z), f.p(w / 2 + .3, yy, z)], .18, garl, .014, wire=False)
    for i in range(chim): x, z = (r.uniform(-.3, .3) * w, -d / 2 - r.uniform(.6, 1.4)) if axis == 'x' or roof != 'gable' else (r.uniform(.5, 1.2), -r.uniform(.3, .7) * d); p = f.p(x, 0, z); s.chimney(float(p[0]), float(p[2]), y0 + yr - 1.3, y0 + yr + r.uniform(.4, .8), .55, r.choice(['M:brick', 'M:roughcast'])); s.marks.setdefault('smoke', []).append([round(float(p[0]), 2), round(y0 + yr + 1.2, 2), round(float(p[2]), 2)])
    s.tess = s0; return H
def _hip(s, f, w, d, H, pitch, over, tile, snowT, r):
    """hip roof in a rotated frame: build into a scratch site and copy"""
    t = Site(int(r.integers(1e6))); t.tess = s.tess; t.hip_roof(-w / 2, w / 2, -d / 2, d / 2, 0, pitch, over, tile, snowT=snowT, cover=r.uniform(.85, .96)); g = f.sub(0, H, -d / 2)
    for p in t.nodes['static']['parts']: s.nodes['static']['parts'].append([p[0], p[1] @ g.R.T + g.o, p[2] @ g.R.T, p[3], p[4], p[5]])
def far_house(s, p, yaw, w, d, h, wall, lit, r, tile='P:7a3a2c:.8'):
    f = Fr(p, yaw); k = r.uniform(.45, .7); s.put(wall, f(cbox(w, h + 1.5, d, (0, h / 2 - .75, 0))), tess=0); g = Polygon([(-d / 2 - .5, h - .15), (0, h + d / 2 * k), (d / 2 + .5, h - .15)]); s.put('P:5a4a40:.9', f(pX(Polygon([(-d / 2, h), (0, h + d / 2 * k - .1), (d / 2, h)]), -w / 2, w / 2)), tess=0); s.put('SNOW', f(pX(Polygon([(-d / 2 - .55, h - .25), (0, h + d / 2 * k + .05), (d / 2 + .55, h - .25), (d / 2 + .6, h - .02), (0, h + d / 2 * k + .32), (-d / 2 - .6, h - .02)]), -w / 2 - .5, w / 2 + .5)), tess=0)
    for sg in (1, -1):
        for c in range(max(1, int(w / 3))):
            for y in np.arange(1.2, h - 1.2, 2.8): s.put('FAKELIT' if r.random() < lit else 'FAKEWIN', f(cbox(1.2, 1.3, .05, (-w / 2 + (c + .5) * w / max(1, int(w / 3)), y + .5, sg * (d / 2 + .01)))), tess=0, ao=False)
def mountain(s, base, R=620., a0=0., a1=360., h=210., seed=3, n=150, m=12):
    """Vitosha-like ridge ring, shaded by the FAR material"""
    a = np.radians(np.linspace(a0, a1, n)); t = np.linspace(0, 1, m); k = np.arange(n) / n; H = h * (.35 + .65 * fbm(k * 7, k * 0 + .3, 1., seed)) * np.sin(np.clip(np.linspace(0, 1, n), 0, 1) * math.pi) ** .55; X = np.zeros((n, m, 3))
    for j in range(m): q = R * (1 + .55 * t[j]); X[:, j] = np.stack([np.sin(a) * q, base + H * t[j] ** 1.25 * (.86 + .28 * fbm(k * 30 + j * .7, k * 0 + j * .9, 1., seed + 1)) - 12 * (j == 0), np.cos(a) * q], 1)
    P, T = grid(X); c = P[T].mean(1); fn = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); T = np.where(((fn * (c * [1, 0, 1])).sum(1) > 0)[:, None], T[:, ::-1], T); s.put('FAR', (P, T), tess=0, ang=80, uv=100., ao=False)
def fence_run(s, a, b, ya, yb, kind, r, h=1.3):
    """garden boundary on a low wall"""
    if kind == 0: lowwall(s, a, b, ya, .45, yb=yb); s.bar_fence(a, b, ya + .5, .95, .16, 'P:%s:.6:.4' % r.choice(['4a2c22', '2c2c2e', '3a4a3a']), yb=yb + .5, col=False)
    elif kind == 1: lowwall(s, a, b, ya, 1.35, .22, mat='M:plaster_old:%s' % r.choice(['e8dcc4', 'd8d4c8', 'c8b89a']), yb=yb)
    elif kind == 2: lowwall(s, a, b, ya, .35, yb=yb, mat='M:concrete'); L = math.dist(a, b); n = int(L / .13); d = (A_(b, float) - a) / L; s.put('M:planks_grey:%s' % r.choice(['b08a5a', '8a6a4a', 'c8b090']), cat([pt(barx(A_(a) + d * (L * (i + .08) / n), A_(a) + d * (L * (i + .92) / n), ya + (yb - ya) * i / n + .42, 1.0 + .03 * math.sin(i * 2.3), .022)) for i in range(n)]), tess=0)
    s.col(pt(barx(a, b, ya, h + .3, .1, yb)))
