"""Furniture, crockery and hand props. Every function draws at the origin of a frame: +w is the front, y = 0 the floor."""
from arch import *
W1, W2, W3, WD = 'M:wood_varnish', 'M:wood_light', 'M:wood_dark', 'M:floor_planks'
B = lambda w, h, d, c=(0, 0, 0), r=.006, n=2: bevel(cbox(w, h, d, c), r, n)
def T_(pts, r=.01, n=8, c=6): return tube(curve([tuple(map(float, p)) for p in pts], c) if len(pts) > 2 and c else pts, r, n)
def pen(s, f, node, **d): return lambda mt, m, **k: s.loc(f, mt, m, node, **{'tess': .30, **d, **k})
def box_col(s, f, w, h, d, c=None, node=None):
    if node is None or node == 'in_house': s.col(f(cbox(w, h, d, c or (0, h / 2, 0))))   # movable nodes get their bodies at run time
# ------------------------------------------------ seating, tables
def chair(s, f, node=None, kind=0, mat=W1, seat=None, col=True):
    L = pen(s, f, node); h = .455
    if kind == 0:   # straight farmhouse chair, slatted back
        for x in (-.19, .19): L(mat, xf(B(.036, .455, .036, (0, .2275, 0), .005), None, (x, 0, .19))); L(mat, T_([(x, 0, -.21), (x, .45, -.19), (x, .92, -.27)], .019, 8)); [L(mat, B(.022, .03, .36, (x, y, 0), .004)) for y in (.16, .30)]
        L(mat, B(.36, .028, .022, (0, .22, .19), .004)); L(mat, B(.42, .032, .42, (0, h, .0), .012, 3)); [L(mat, B(.36, .06, .016, (0, y, -.205 - (y - .5) * .16), .005)) for y in (.60, .74, .88)]
    elif kind == 1:   # bentwood / plywood back
        for x in (-.18, .18): L(mat, T_([(x * 1.05, 0, .20), (x, .44, .17)], .016, 8, 0)); L(mat, T_([(x, 0, -.24), (x, .44, -.18), (x * .98, .70, -.21), (x * .7, .90, -.255), (0, .93, -.265)], .016, 8))
        L(mat, lathe([(0, 0), (.20, 0), (.212, .012), (.205, .03), (0, .03)], n=36, c=(0, h - .02, 0))); L(mat, torus(.165, .010, 'y', (0, .24, 0), 32, 6)); L(mat, T_([(-.10, .47, -.18), (-.09, .72, -.215), (0, .80, -.235), (.09, .72, -.215), (.10, .47, -.18)], .011, 8))
    elif kind == 2:   # padded kitchen chair with metal legs
        for x in (-.18, .18): L('P:b8babc:.25:1', T_([(x, 0, .20), (x, .43, .18), (x, .44, -.10), (x, .60, -.20), (x, .92, -.26)], .011, 8)); L('P:b8babc:.25:1', T_([(x, 0, -.22), (x, .42, -.14)], .011, 8, 0))
        L(seat or 'M:upholstery', rbox(.42, .065, .41, .03, (0, .465, 0), 4)); L(seat or 'M:upholstery', xf(rbox(.40, .26, .045, .022, n=4), rot((1, 0, 0), -10), (0, .79, -.225)))
    if seat and kind != 2: L(seat, rbox(.38, .05, .38, .022, (0, h + .035, 0), 4))
    if col: box_col(s, f, .42, .46, .42, node=node); box_col(s, f, .40, .46, .05, (0, .69, -.21), node)
def stool(s, f, node=None, mat='M:planks_green', h=.45):
    L = pen(s, f, node); L(mat, B(.33, .028, .33, (0, h, 0), .006)); [L(mat, xf(B(.036, h - .01, .036, (0, 0, 0), .004), rot((sz, 0, -sx), 5), (sx * .13, h / 2 - .01, sz * .13))) for sx in (-1, 1) for sz in (-1, 1)]; [L(mat, B(.24, .03, .018, (0, .18, z * .14), .003)) for z in (-1, 1)]; [L(mat, B(.018, .03, .24, (x * .14, .24, 0), .003)) for x in (-1, 1)]; box_col(s, f, .33, h, .33, node=node)
def cloth_top(s, f, w, d, y, mat, node=None, drop=.24, res=.06):
    """tablecloth: flat top, folds growing towards the hem"""
    r = s.r.uniform(0, 6, 4); W, D = w + 2 * drop, d + 2 * drop; nx, nz = int(W / res), int(D / res); X, Z = np.meshgrid(np.linspace(-W / 2, W / 2, nx + 1), np.linspace(-D / 2, D / 2, nz + 1), indexing='ij'); ox = np.maximum(np.abs(X) - w / 2, 0); oz = np.maximum(np.abs(Z) - d / 2, 0); o = np.hypot(ox, oz); k = np.clip(o / drop, 0, 1.4); a = np.arctan2(Z, X); fold = np.sin((X * 11 + Z * 11) + r[0]) * .5 + np.sin(X * 23 - Z * 19 + r[1]) * .3; out = .012 + k * (.022 + .022 * fold); cor = np.minimum(ox, oz) > .02; out = out + cor * k * .05
    PX = np.sign(X) * np.minimum(np.abs(X), w / 2) + np.sign(X) * out * (ox > 0) ; PZ = np.sign(Z) * np.minimum(np.abs(Z), d / 2) + np.sign(Z) * out * (oz > 0); PY = y + .004 - np.maximum(o - .01, 0) * .97; G = np.stack([PX, PY, PZ], -1); P, T = grid(G); P, T = f((P, T[:, ::-1] if np.cross(P[T[0, 1]] - P[T[0, 0]], P[T[0, 2]] - P[T[0, 0]])[1] < 0 else T)); q = np.stack([X, Z], -1).reshape(-1, 2) / TILE.get(mat.split(':')[1], .7); s.put(mat, (P, T), node, ang=70, uvf=_vuv(P, T, q)); s.put(mat, (P, T[:, ::-1]), node, ang=70, uvf=_vuv(P, T[:, ::-1], q))
def _vuv(P, T, q):
    ok = np.linalg.norm(np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]), axis=1) > 1e-11; return lambda C, n: q[T[ok]]
def table(s, f, w=1.6, d=.85, h=.75, node=None, mat=W1, cloth=None, drop=.22, col=True, leg=.055):
    L = pen(s, f, node); L(mat, B(w, .03, d, (0, h - .015, 0), .007)); [L(mat, B(leg, h - .03, leg, (x * (w / 2 - .08), (h - .03) / 2, z * (d / 2 - .08)), .006)) for x in (-1, 1) for z in (-1, 1)]; [L(mat, B(w - .20, .09, .022, (0, h - .075, z * (d / 2 - .08)), .004)) for z in (-1, 1)]; [L(mat, B(.022, .09, d - .20, (x * (w / 2 - .08), h - .075, 0), .004)) for x in (-1, 1)]
    if cloth: cloth_top(s, f, w, d, h, cloth, node, drop)
    if col: box_col(s, f, w, .06, d, (0, h - .03, 0), node); [box_col(s, f, .07, h, .07, (x * (w / 2 - .08), h / 2, z * (d / 2 - .08)), node) for x in (-1, 1) for z in (-1, 1)]
def cushion(w, h, d, puff=.35, n=2):
    """soft box through subdivision"""
    a, b, c = w / 2, h / 2, d / 2; g = lambda q: np.linspace(-1, 1, q); nx, nz = max(3, int(w / .18) + 1), max(3, int(d / .18) + 1); V = []; I = {}
    def v(i, j, k):
        if (i, j, k) not in I: x, y, z = -1 + 2 * i / (nx - 1), (-1, 1)[j], -1 + 2 * k / (nz - 1); p = 1 - puff * max(abs(x) ** 4, abs(z) ** 4); I[(i, j, k)] = len(V); V.append((x * a, y * b * p, z * c))
        return I[(i, j, k)]
    F = [(v(i, 1, k), v(i, 1, k + 1), v(i + 1, 1, k + 1), v(i + 1, 1, k)) for i in range(nx - 1) for k in range(nz - 1)] + [(v(i, 0, k), v(i + 1, 0, k), v(i + 1, 0, k + 1), v(i, 0, k + 1)) for i in range(nx - 1) for k in range(nz - 1)]
    for i in range(nx - 1): F += [(v(i, 0, 0), v(i, 1, 0), v(i + 1, 1, 0), v(i + 1, 0, 0)), (v(i, 0, nz - 1), v(i + 1, 0, nz - 1), v(i + 1, 1, nz - 1), v(i, 1, nz - 1))]
    for k in range(nz - 1): F += [(v(0, 0, k), v(0, 0, k + 1), v(0, 1, k + 1), v(0, 1, k)), (v(nx - 1, 0, k), v(nx - 1, 1, k), v(nx - 1, 1, k + 1), v(nx - 1, 0, k + 1))]
    return subsurf(V, F, n)
def sofa(s, f, w=1.9, node=None, mat='M:velvet:8a4a3a', wood=W3, col=True, bed=False):
    L = pen(s, f, node); k = max(1, round(w / .65)); L(wood, B(w, .10, .80, (0, .13, 0), .008)); [L(wood, cbox(.05, .08, .05, (x * (w / 2 - .06), .04, z * .33))) for x in (-1, 1) for z in (-1, 1)]; [L(mat, xf(cushion(w / k - .02, .20, .74, .22), None, (-w / 2 + (i + .5) * w / k, .29, .04)), ang=80) for i in range(k)]; [L(mat, xf(cushion(w / k - .02, .20, .52, .25), rot((1, 0, 0), 78), (-w / 2 + (i + .5) * w / k, .60, -.29)), ang=80) for i in range(k)]
    for x in (-1, 1): L(mat, xf(cushion(.16, .44, .80, .15), None, (x * (w / 2 + .07), .36, 0)), ang=80); L(wood, B(.13, .025, .74, (x * (w / 2 + .07), .595, .02), .008))
    if col: box_col(s, f, w + .3, .40, .8, node=node); box_col(s, f, w + .3, .5, .22, (0, .62, -.30), node)
def bed(s, f, w=.95, l=1.95, node=None, frame='P:28352c:.5:.4', cover='M:fleece:7a7d84', pillow='M:cloth_woven:e39aae', kind='metal', col=True):
    """head at -w (z = -l/2)"""
    L = pen(s, f, node); hz = l / 2
    if kind == 'metal':
        for z, h in ((-hz, .98), (hz, .72)):
            L(frame, T_([(-w / 2, 0, z), (-w / 2, h - .10, z), (-w / 2 + .10, h, z), (w / 2 - .10, h, z), (w / 2, h - .10, z), (w / 2, 0, z)], .017, 10)); L(frame, tube([(-w / 2, .42, z), (w / 2, .42, z)], .012, 8)); [L(frame, tube([(x, .42, z), (x, h - .004, z)], .007, 6)) for x in np.linspace(-w / 2 + .14, w / 2 - .14, 6)]; [L('P:b09050:.3:1', Manifold.sphere(.024, 14).translate((x * w / 2, h - .085, z))) for x in (-1, 1)]
        [L(frame, B(.03, .05, l, (x * (w / 2), .33, 0), .004)) for x in (-1, 1)]
    else: [L(W3, B(w + .06, h, .04, (0, h / 2, z), .012)) for z, h in ((-hz, .85), (hz, .50))]; [L(W3, B(.03, .20, l, (x * w / 2, .28, 0), .005)) for x in (-1, 1)]
    L('M:cloth_woven:cfc9b8', xf(cushion(w - .04, .18, l - .06, .12), None, (0, .42, 0)), ang=80); s_ = .02
    n, m = 22, 34; u, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m), indexing='ij'); r = s.r.uniform(0, 6, 3); drop = np.clip((np.abs(u) - .72) / .28, 0, 1); X = u * (w / 2 + .05); Y = .535 - drop ** 1.3 * .30 + .016 * np.sin(v * 9 + u * 4 + r[0]) + .010 * np.sin(v * 21 + u * 9 + r[1]); Z = -hz + .42 + v * (l - .40) ; X = X + np.sign(u) * drop * .02 * np.sin(v * 26 + r[2]); P, T = grid(np.stack([X, Y, Z], -1)); T = T if np.cross(P[T[0, 1]] - P[T[0, 0]], P[T[0, 2]] - P[T[0, 0]])[1] > 0 else T[:, ::-1]; L(cover, (P, T), ang=80); L(cover, (P - [0, .012, 0], T[:, ::-1]), ang=80); L(pillow, xf(cushion(w * .62, .15, .42, .55), rot((1, 0, 0), 6), (0, .585, -hz + .27)), ang=80)
    if col: box_col(s, f, w, .52, l, node=node); box_col(s, f, w, .9, .05, (0, .45, -hz), node)
def wardrobe(s, f, w=1.5, h=2.1, d=.58, node=None, mat='M:wood_varnish:b57a4a', doors=3, col=True, open_=0, mirror=False):
    L = pen(s, f, node); L(mat, B(w, h - .10, d, (0, h / 2 + .03, 0), .006), tess=.5); L(W3, cbox(w - .06, .09, d - .06, (0, .045, -.01))); L(mat, B(w + .05, .045, d + .05, (0, h, .01), .012)); k = w / doors
    for i in range(doors): x = -w / 2 + (i + .5) * k; L(mat, B(k - .010, h - .20, .022, (x, h / 2 + .02, d / 2 + .011), .005), tess=.5); L(mat, bevel(pZ(ring(sbox(x - k / 2 + .07, .20, x + k / 2 - .07, h - .20), 0, -.018), d / 2 + .021, d / 2 + .031), .004, 2)); L('P:c0a24e:.3:1', B(.014, .10, .022, (x + (k / 2 - .035) * (1 if i % 2 == 0 else -1), h * .50, d / 2 + .030), .004))
    if mirror: L('P:cfd8dc:.03:1', cbox(k - .16, h - .6, .004, (0, h / 2, d / 2 + .024)))
    if col: box_col(s, f, w, h, d, node=node)
def cabinet(s, f, w=.8, h=.85, d=.55, node=None, mat='P:e6e2d4:.45', top='P:8d8578:.4', doors=2, drawers=0, col=True, knob='P:9a9a98:.3:1'):
    L = pen(s, f, node); L(mat, B(w, h - .12, d, (0, h / 2 + .04, 0), .004)); L('P:3a3631:.8', cbox(w - .02, .10, d - .08, (0, .05, -.02))); L(top, B(w + .02, .035, d + .03, (0, h, .01), .008)) if top else None; k = w / doors; y0 = h - .06; dh = .15 if drawers else 0
    for i in range(doors):
        x = -w / 2 + (i + .5) * k
        if drawers: L(mat, B(k - .012, dh - .012, .02, (x, y0 - dh / 2, d / 2 + .009), .004)); L(knob, cyl(.012, .022, 'z', (x, y0 - dh / 2, d / 2 + .028), 14))
        L(mat, B(k - .012, y0 - dh - .115, .02, (x, (y0 - dh + .115) / 2 + .0, d / 2 + .009), .004)); L(knob, cyl(.012, .022, 'z', (x + (k / 2 - .05) * (1 if i % 2 == 0 else -1), y0 - dh - .10, d / 2 + .028), 14))
    if col: box_col(s, f, w, h + .02, d, node=node)
def shelf(s, f, w=1., h=1.7, d=.30, node=None, mat=W2, n=4, col=True, fill=None):
    L = pen(s, f, node); [L(mat, B(.022, h, d, (x * (w / 2 - .011), h / 2, 0), .003)) for x in (-1, 1)]; ys = np.linspace(.08, h - .03, n + 1); [L(mat, B(w - .044, .022, d, (0, y, 0), .003)) for y in ys]
    if fill: [fill(f.sub(0, y + .012, 0), i) for i, y in enumerate(ys[:-1])]
    if col: box_col(s, f, w, h, d, node=node)
def section(s, f, w=2.6, h=1.95, node=None, mat='M:wood_varnish:9a5f38', col=True):
    """the living-room wall unit every flat had: glass vitrine, bar flap, drawers"""
    L = pen(s, f, node); d = .42; L(mat, B(w, .62, d + .06, (0, .37, 0), .006), tess=.6); L(W3, cbox(w - .06, .06, d, (0, .03, 0))); L(mat, cbox(w, 1.28, .02, (0, 1.32, -d / 2 + .01)), tess=.6); L(mat, B(w + .02, .035, d - .02, (0, h, .0), .006)); k = w / 4
    for i in range(5): L(mat, cbox(.022, 1.27, d - .06, (-w / 2 + .011 + i * (w - .022) / 4, 1.31, -.02)))
    for i in range(4):
        x = -w / 2 + (i + .5) * k; L(mat, B(k - .012, .56, .02, (x, .37, d / 2 + .038), .005)); L('P:c0a24e:.3:1', B(.09, .012, .02, (x, .60, d / 2 + .056), .003))
        for y in ((.98, 1.32, 1.64) if i != 1 else (1.32, 1.64)): L(mat, cbox(k - .02, .018, d - .08, (x, y, -.02)))
        if i in (0, 3): L('GLASSW', cbox(k - .03, 1.22, .005, (x, 1.31, d / 2 - .06)), ao=False); [L('P:dfe3e6:.1', lathe([(.0, 0), (.022, 0), (.004, .01), (.004, .05), (.026, .07), (.030, .11), (.028, .11), (.024, .075), (0, .06)], n=12, c=(x + s.r.uniform(-.22, .22), y + .01, s.r.uniform(-.08, .08)))) for y in (.98, 1.32) for _ in range(5)]
        if i == 2:
            for y in (1.33, 1.65, .99):
                u = -k / 2 + .05
                while u < k / 2 - .07: bw = s.r.uniform(.022, .045); L('P:' + s.r.choice(['7a2a22', '24405e', '3f5a35', 'b08a3a', '5b3a5e', 'c9bfa6', '30302e']) + ':.7', B(bw - .002, s.r.uniform(.19, .26), .15, (x + u + bw / 2, y + .12, .02), .003, 1)); u += bw
    if col: box_col(s, f, w, h, d + .06, node=node)
# ------------------------------------------------ rugs, walls
def rug(s, f, w, l, mat='M:carpet', node=None):
    s.loc(f, mat, bevel(cbox(w, .012, l, (0, .006, 0)), .004, 1), node, tess=.3); s.loc(f, 'P:d8cdb4:.9', cat([cbox(.006, .004, .05, (x, .004, z * (l / 2 + .02))) for x in np.linspace(-w / 2 + .02, w / 2 - .02, int(w / .035)) for z in (-1, 1)]), node, tess=0)
def frame(s, f, w, h, art, node=None, mat='P:7a5a2a:.4:.3', t=.035):
    """hangs with its centre at the frame origin, facing +w"""
    s.loc(f, mat, bevel(pZ(ring(sbox(-w / 2, -h / 2, w / 2, h / 2), t, 0), 0, .028), .008, 2), node, tess=0); s.loc(f, art, cbox(w, h, .006, (0, 0, .008)), node, tess=0)
def clock(s, f, node=None, r=.15): L = pen(s, f, node); L('P:7a2f22:.35', torus(r, .018, 'z', (0, 0, .02), 40, 10)); L('P:f0ead8:.4', cyl(r, .02, 'z', (0, 0, .012), 40)); [L('P:1a1a1a:.5', xf(cbox(.006, .022 if i % 3 else .035, .004), rot((0, 0, 1), i * 30), (math.sin(math.radians(-i * 30)) * r * -.82, math.cos(math.radians(i * 30)) * r * .82, .024))) for i in range(12)]; L('P:1a1a1a:.5', xf(cbox(.008, r * .5, .003, (0, r * .24, 0)), rot((0, 0, 1), 34), (0, 0, .026))); L('P:1a1a1a:.5', xf(cbox(.006, r * .74, .003, (0, r * .34, 0)), rot((0, 0, 1), -66), (0, 0, .028)))
def pendant(s, f, drop=.6, node=None, kind='bulb', power=1., dist=6.):
    """hangs from the ceiling point at the origin"""
    L = pen(s, f, node); L('P:e8e4d8:.4', cyl(.045, .03, 'y', (0, -.015, 0), 24)); L('CABLE', tube([(0, 0, 0), (0, -drop, 0)], .004, 6)); y = -drop
    if kind == 'bulb': L('P:2a2a2a:.5', cyl(.020, .06, 'y', (0, y, 0), 16)); L('P:fff0c8:.2:0:6', Manifold.sphere(.032, 20).translate((0, y - .055, 0)), ao=False)
    elif kind == 'shade': L('P:d9a441:.5', lathe([(.03, 0), (.20, -.15), (.205, -.15), (.034, .006)], n=36, c=(0, y, 0))); L('P:fff0c8:.2:0:6', Manifold.sphere(.035, 20).translate((0, y - .09, 0)), ao=False)
    else:
        L('P:b08a3a:.3:1', lathe([(0, 0), (.03, 0), (.045, -.05), (.02, -.10), (0, -.12)], n=20, c=(0, y, 0)))
        for a in range(5): q = a * 1.2566; c_, s_ = math.cos(q), math.sin(q); L('P:b08a3a:.3:1', T_([(c_ * .03, y - .06, s_ * .03), (c_ * .14, y - .12, s_ * .14), (c_ * .25, y - .02, s_ * .25)], .007, 7)); L('P:fff1d8:.35:0:3', lathe([(.02, 0), (.055, .06), (.06, .09), (.056, .09), (.016, .004)], n=18, c=(c_ * .25, y - .01, s_ * .25)), ao=False)
    s.light(f.p(0, y - (.12 if kind == 'bulb' else .26), 0), power=power, dist=dist, kind='pendant')
# ------------------------------------------------ kitchen
def stove(s, f, node=None, h_ceiling=2.6, flue=True, col=True, wdt=.92, dpt=.62):
    """white enamel solid-fuel range with cast top, dominant bent flue"""
    L = pen(s, f, node); w, d, h = wdt, dpt, .82; E, C, M = 'P:ebe9e2:.16', 'M:cast_iron:8a8a8a', 'P:b9bcbe:.22:1'; L(E, B(w, h - .16, d, (0, h / 2 + .05, 0), .022, 4)); [L(C, B(.05, .12, .05, (x * (w / 2 - .07), .06, z * (d / 2 - .07)), .008)) for x in (-1, 1) for z in (-1, 1)]; L(C, B(w + .05, .032, d + .05, (0, h - .012, 0), .010, 3)); L(M, T_([(-w / 2 - .02, h - .03, d / 2 + .05), (w / 2 + .02, h - .03, d / 2 + .05)], .010, 8, 0)); [L(M, T_([(x * (w / 2 - .06), h - .03, d / 2 + .02), (x * (w / 2 - .06), h - .03, d / 2 + .05)], .007, 6, 0)) for x in (-1, 1)]
    for x, r in ((-.20, .125), (.13, .105)): [L(C, lathe([(q, 0), (q + .018, 0), (q + .018, .006), (q, .006)], n=36, c=(x, h + .004, .02))) for q in np.arange(.02, r, .024)]
    L(E, B(.27, .22, .026, (-.26, .57, d / 2 + .010), .010, 3)); L(M, T_([(-.36, .64, d / 2 + .02), (-.36, .64, d / 2 + .05), (-.17, .64, d / 2 + .05), (-.17, .64, d / 2 + .02)], .007, 7, 3)); L(E, B(.27, .13, .026, (-.26, .36, d / 2 + .010), .010, 3)); L(M, cyl(.016, .03, 'z', (-.26, .36, d / 2 + .034), 16)); [L('P:201c18:.8', cbox(.20, .010, .006, (-.26, .345 + k * .022 - .03, d / 2 + .024))) for k in range(3)]
    L(E, B(.46, .40, .026, (.17, .47, d / 2 + .010), .012, 3)); L('P:1a1613:.12', B(.30, .18, .006, (.17, .46, d / 2 + .024), .006)); L(M, T_([(-.02, .63, d / 2 + .02), (-.02, .63, d / 2 + .055), (.36, .63, d / 2 + .055), (.36, .63, d / 2 + .02)], .008, 7, 3)); L('P:ff7a20:.6:0:2', cbox(.16, .012, .004, (-.26, .322, d / 2 + .0245)), ao=False)
    if flue:
        R = .068; q = 'P:7d8184:.38:.9'; pts = [(.30, h, -.14), (.30, h + .55, -.14), (.30, h + .78, -.14), (.30, h + .95, -.05), (.30, h + 1.05, .10)]
        pts = [(.30, h, -.16), (.30, h + .72, -.16), (.30, h + .88, -.16), (.18, h + .98, -.16), (0., h + 1.02, -.16), (-.60, h + 1.10, -.16), (-.75, h + 1.13, -.16), (-.82, h + 1.24, -.16), (-.82, h_ceiling, -.16)]; L(q, T_(pts, R, 24, 5), ang=60); [L('P:62666a:.4:.9', tube([(.30, y, -.16), (.30, y + .03, -.16)], R + .006, 24)) for y in (h + .01, h + .36, h + .68)]; [L('P:62666a:.4:.9', tube([(x, h + 1.02 - (x) * .133, -.16), (x - .03, h + 1.024 - x * .133, -.16)], R + .006, 24)) for x in (-.05, -.55)]; L('P:62666a:.4:.9', xf(B(.03, .06, .012), None, (.30, h + .5, -.085)))
    if col: box_col(s, f, w + .05, h, d + .05, node=node)
def oven(s, f, node=None, col=True):
    L = pen(s, f, node); w, d, h = .50, .56, .85; E = 'P:e2dfd4:.25'; L(E, B(w, h - .06, d, (0, h / 2 + .03, 0), .012, 3)); L('P:2a2a2a:.6', cbox(w - .04, .06, d - .04, (0, .03, 0))); L('P:17130f:.08', B(w - .12, .28, .01, (0, .48, d / 2 + .003), .01)); L(E, bevel(pZ(ring(sbox(-w / 2 + .03, .26, w / 2 - .03, .69), 0, -.035), d / 2, d / 2 + .012), .004, 2)); L('P:b9bcbe:.22:1', T_([(-.18, .66, d / 2 + .01), (-.18, .66, d / 2 + .045), (.18, .66, d / 2 + .045), (.18, .66, d / 2 + .01)], .008, 7, 3)); [L('P:2b2b2b:.4', cyl(.022, .025, 'z', (x, .77, d / 2 + .01), 18)) for x in (-.18, -.09, 0, .09, .18)]; [L('P:35312d:.5:.5', lathe([(0, 0), (r, 0), (r, .012), (0, .016)], n=32, c=(x, h, z))) for x, z, r in ((-.12, .12, .09), (.12, .12, .075), (-.12, -.13, .075), (.12, -.13, .09))]; box_col(s, f, w, h, d, node=node) if col else None
def fridge(s, f, node=None, h=1.55, col=True, mat='P:e9e7de:.25'):
    L = pen(s, f, node); w, d = .58, .58; L(mat, B(w, h, d, (0, h / 2 + .03, 0), .03, 4)); L('P:77746c:.6', cbox(w, .006, .02, (0, h * .70, d / 2 + .03))); L(mat, B(w - .004, h * .66, .05, (0, h * .36 + .03, d / 2 + .025), .022, 4)); L(mat, B(w - .004, h * .27, .05, (0, h * .85 + .03, d / 2 + .025), .022, 4)); [L('P:b9bcbe:.22:1', B(.022, .20, .03, (-w / 2 + .05, y, d / 2 + .062), .006)) for y in (h * .58, h * .80)]; box_col(s, f, w, h, d + .05, node=node) if col else None
def sink(s, f, node=None, w=.8, col=True, mat='P:e6e2d4:.45'):
    cabinet(s, f, w, .84, .56, node, mat, None, 2, 0, col); L = pen(s, f, node); m = pY(rrect(w + .02, .60, .02, 0, .01).difference(rrect(.40, .36, .05, .12, .02)), .84, .865); L('P:c2c5c8:.28:1', bevel(m, .003, 1)); L('P:b4b8bb:.3:1', lathe([(.0, -.15), (.15, -.14), (.185, 0), (.18, 0), (.145, -.132), (0, -.142)], n=28, c=(.12, .86, .02))); L('P:c9cccf:.15:1', T_([(.12, .86, -.22), (.12, 1.08, -.22), (.12, 1.14, -.14), (.12, 1.10, -.04)], .012, 10)); [L('P:c9cccf:.2:1', B(.05, .018, .018, (.12 + x * .06, .91, -.22), .005)) for x in (-1, 1)]
def bucket(s, f, node=None, mat='P:e8e6e0:.18', r=.14, h=.26, water=None, bail=True):
    L = pen(s, f, node); L(mat, lathe([(0, 0), (r * .74, 0), (r, h), (r + .008, h), (r + .008, h - .008), (r * .75 + .004, .006), (0, .006)][::1], n=32)); L('P:2b3a5a:.3', torus(r + .003, .005, 'y', (0, h, 0), 36, 8)); L('P:8a8d90:.35:1', T_([(-r, h - .03, 0), (-r * .9, h + .05, .05), (0, h + .10, .10), (r * .9, h + .05, .05), (r, h - .03, 0)], .004, 6)) if bail else None; L('P:' + water + ':.04', cyl(r * .93, .004, 'y', (0, h * .78, 0), 28)) if water else None
def jar(s, f, node=None, c='a03a1a', h=.17, r=.045): L = pen(s, f, node); L('P:' + c + ':.12', lathe([(0, 0), (r, 0), (r, h * .74), (r * .72, h * .88), (0, h * .88)], n=20)); L('P:' + s.r.choice(['c8a030', 'b03028', 'd8d8d0', '3a6a3a']) + ':.35:.5', cyl(r * .78, .016, 'y', (0, h * .92, 0), 20))
def pot(s, f, node=None, r=.17, h=.20, mat='P:b03a2c:.18', lid=True, soup=None):
    L = pen(s, f, node); L(mat, lathe([(0, 0), (r * .96, 0), (r, .015), (r, h), (r + .006, h + .003), (r - .004, h), (r - .006, .012), (0, .010)], n=44)); [L('P:222222:.4', T_([(x * r, h * .78, -.045), (x * (r + .045), h * .80, -.04), (x * (r + .045), h * .80, .04), (x * r, h * .78, .045)], .009, 8)) for x in (-1, 1)]
    if lid: L(mat, lathe([(0, h + .045), (r * .5, h + .038), (r, h + .008), (r + .004, h + .002), (0, h + .002)][::-1], n=44)); L('P:222222:.4', lathe([(0, h + .04), (.012, h + .04), (.022, h + .066), (0, h + .072)], n=18))
    if soup: L('P:' + soup + ':.14', cyl(r - .006, .006, 'y', (0, h * .82, 0), 40))
def pan(s, f, node=None): L = pen(s, f, node); L('M:cast_iron:7a7a7a', lathe([(0, 0), (.115, 0), (.145, .042), (.149, .042), (.120, -.006), (0, -.006)], n=44)); L('M:cast_iron:7a7a7a', bevel(pY(poly([(-.02, .13), (.02, .13), (.013, .30), (.019, .36), (-.019, .36), (-.013, .30)], .006), .022, .036), .005, 2))
def plate(s, f, node=None, r=.125, mat='P:efece4:.12', food=None):
    L = pen(s, f, node); L(mat, lathe([(0, .004), (r * .6, .004), (r * .72, .012), (r, .022), (r, .026), (r * .70, .017), (r * .58, .009), (0, .009)], n=36)); L('P:2f4f8a:.2', torus(r * .93, .0016, 'y', (0, .0235, 0), 40, 5, .5))
    if food: _food(s, f, L, food, .012)
def bowl(s, f, node=None, r=.095, h=.055, soup='b4532a', mat='P:efece4:.12'): L = pen(s, f, node); L(mat, lathe([(0, 0), (r * .45, 0), (r * .85, h * .5), (r, h), (r - .004, h), (r * .80, h * .52), (r * .42, .006), (0, .006)], n=36)); L('P:2f4f8a:.2', torus(r * .985, .0018, 'y', (0, h * .92, 0), 40, 5)); (L('P:' + soup + ':.16', cyl(r * .90, .004, 'y', (0, h * .72, 0), 30)), [L('P:' + c + ':.5', Manifold.sphere(q, 8).scale((1, .5, 1)).translate((s.r.uniform(-.05, .05), h * .74, s.r.uniform(-.05, .05)))) for c, q in (('d89a3a', .012), ('5c8a3a', .009), ('c8562a', .013), ('e6d9b0', .012), ('5c8a3a', .008), ('8a4a2a', .014))]) if soup else None
def _food(s, f, L, k, y):
    rn = s.r.uniform
    if k == 'salad': [L('P:' + s.r.choice(['c8382a', '7aa84a', 'e8e6da', 'c8382a']) + ':.35', B(.022, .014, .022, (rn(-.06, .06), y + rn(0, .03), rn(-.06, .06)), .004, 1)) for _ in range(34)]
    elif k == 'meat': [L('P:6e3a20:.4', xf(cushion(.09, .022, .05, .5, 1), rot((0, 1, 0), rn(0, 180)), (rn(-.03, .03), y + .012 + i * .016, rn(-.03, .03))), ang=80) for i in range(3)]; [L('P:d8b04a:.5', B(.012, .012, .06, (rn(-.07, .07), y + .008, rn(-.07, .07)), .003, 1)) for _ in range(14)]
    elif k == 'bread': [L('P:c88a48:.75', xf(cushion(.10, .018, .07, .3, 1), rot((1, 0, 0), 18), (0, y + .02, -.05 + i * .022)), ang=80) for i in range(5)]
    elif k == 'sausage': [L('P:8a3a24:.3', T_([(-.06, y + .014, z), (0, y + .016, z + .012), (.06, y + .014, z)], .013, 10), ang=70) for z in (-.035, 0, .035)]
    elif k == 'cheese': [L('P:f2eee0:.5', B(.05, .02, .035, (rn(-.05, .05), y + .012, rn(-.05, .05)), .004, 1)) for _ in range(6)]
def glass(s, f, node=None, c='c8803a', r=.03, h=.09): L = pen(s, f, node); L('ICICLE', lathe([(0, 0), (r * .85, 0), (r, h), (r - .002, h), (r * .83, .006), (0, .006)], n=20), ao=False); L('P:' + c + ':.06', cyl(r * .86, h * .55, 'y', (0, h * .32, 0), 20)) if c else None
def bottle(s, f, node=None, c='2f5a2a', h=.30, r=.037, label='d8c89a', cap='b03028'): L = pen(s, f, node); L('P:' + c + ':.06', lathe([(0, 0), (r, 0), (r, h * .58), (r * .36, h * .78), (r * .34, h * .97), (0, h * .97)], n=24)); L('P:' + label + ':.6', lathe([(r, h * .16), (r + .0012, h * .16), (r + .0012, h * .46), (r, h * .46)], n=24)); L('P:' + cap + ':.35:.4', cyl(r * .40, .03, 'y', (0, h * .965, 0), 16))
def cutlery(s, f, node=None): L = pen(s, f, node); q = 'P:c4c7c9:.2:1'; [L(q, B(.012, .003, .13, (x, .004, .02), .001, 1)) for x in (-.012, .016)]; L(q, B(.024, .003, .055, (-.012, .005, -.065), .001, 1)); L(q, B(.018, .002, .10, (.016, .004, -.08), .001, 1))
def turkey(s, f, node=None): L = pen(s, f, node); L('P:e8e4da:.15', lathe([(0, 0), (.16, 0), (.24, .02), (.24, .026), (.15, .008), (0, .008)], n=40).scale((1, 1, .72))); b = 'P:9a5420:.28'; L(b, xf(cushion(.26, .16, .19, .6), None, (0, .10, 0)), ang=80); [L(b, T_([(.02, .11, z * .07), (.12, .10, z * .10), (.17, .11, z * .09)], [.034, .040, .030, .018] if 0 else .032, 12), ang=80) for z in (-1, 1)]; [L('P:efe6d2:.5', tube([(.17, .11, z * .09), (.215, .115, z * .085)], .010, 8)) for z in (-1, 1)]; [L('P:' + s.r.choice(['6a8a3a', 'c87a2a']) + ':.5', Manifold.sphere(.018, 8).translate((math.cos(a) * .185, .035, math.sin(a) * .125))) for a in np.linspace(0, 6.2, 16)]
def banitsa(s, f, node=None): L = pen(s, f, node); L('P:5a5c5e:.35:.9', lathe([(0, 0), (.155, 0), (.17, .04), (.173, .04), (.158, -.004), (0, -.004)], n=44)); a = np.linspace(0, 7 * math.pi, 120); r = .012 + a / a[-1] * .132; L('P:c98f3e:.45', tube(np.stack([np.cos(a) * r, .028 + .004 * np.sin(a * 5), np.sin(a) * r], 1), .0125, 7, up=(0, 1, 0)), ang=70)
# ------------------------------------------------ household
def tv(s, f, node=None, w=.62, on=True):
    L = pen(s, f, node); h, d = w * .80, w * .74; k = 'P:2b2724:.45'; L(k, B(w, h, .14, (0, h / 2, d / 2 - .07), .018, 3)); L(k, Manifold.batch_hull([cbox(w * .94, h * .92, .01, (0, h / 2, d / 2 - .14)), cbox(w * .52, h * .50, .01, (0, h * .44, -d / 2))])); g = 9; X = np.zeros((g, g, 3)); u, v = np.meshgrid(np.linspace(-1, 1, g), np.linspace(-1, 1, g), indexing='ij'); X[..., 0] = u * w * .37 - w * .045; X[..., 1] = h * .54 + v * h * .39; X[..., 2] = d / 2 + .008 + .020 * (1 - .5 * (u * u + v * v)); P, T = grid(X); T = T if np.cross(P[T[0, 1]] - P[T[0, 0]], P[T[0, 2]] - P[T[0, 0]])[2] > 0 else T[:, ::-1]; L('TVSCREEN', (P, T), ang=80, uvf=lambda C, n: np.stack([((C - f.o) @ f.R)[..., 0] / (w * .74) + .56, (((C - f.o) @ f.R)[..., 1] - h * .15) / (h * .78)], -1), ao=False)
    L(k, bevel(pZ(ring(sbox(-w * .43, h * .13, w * .345, h * .95), .012, 0), d / 2 - .002, d / 2 + .014), .005, 2)); [L('P:15130f:.5', cyl(.013, .016, 'z', (w * .43, h * y, d / 2 + .004), 16)) for y in (.86, .76)]; [L('P:15130f:.7', cbox(.075 * w / .62, .006, .004, (w * .43, h * (.28 + i * .035), d / 2 + .001))) for i in range(10)]; L('P:9a9da0:.3:1', T_([(-.04, h, -.05), (-.24, h + .34, -.10)], .0025, 5, 0)); L('P:9a9da0:.3:1', T_([(.04, h, -.05), (.20, h + .36, -.10)], .0025, 5, 0))
def radiator(s, f, node=None, n=10, h=.58, mat='P:e6e2d6:.35'):
    """cast-iron sectional radiator, centred, standing on its feet; detachable in the fight"""
    L = pen(s, f, node); p = .06; w = n * p
    for i in range(n):
        x = -w / 2 + (i + .5) * p
        for z in (-.042, .042): L(mat, T_([(x, .08, z), (x, .14, z * 1.15), (x, h - .06, z * 1.15), (x, h, z)], .020, 10, 3), ang=70)
        for y in (.09, h - .01): L(mat, rbox(p * .98, .055, .13, .020, (x, y, 0), 3), ang=50)
    for x in (-w / 2 + p / 2, w / 2 - p / 2): L(mat, B(.028, .08, .10, (x, .04, 0), .008))
    [L('P:8a6a3a:.4:.9', cyl(.017, .05, 'x', (x * (w / 2 + .02), y, 0), 14)) for x, y in ((-1, .09), (1, h - .01))]
def nightstand(s, f, node=None, mat='M:wood_varnish:a86a40'): cabinet(s, f, .44, .52, .36, node, mat, mat, 1, 1, True, 'P:c0a24e:.3:1')
def lamp_table(s, f, node=None, power=.4): L = pen(s, f, node); L('P:b08a3a:.35:.8', lathe([(0, 0), (.055, 0), (.055, .012), (.015, .03), (.022, .10), (.010, .17), (0, .17)], n=24)); L('P:ffe2b0:.7:0:1.6', lathe([(.055, .31), (.10, .16), (.102, .16), (.057, .31)], n=30), ao=False); s.light(f.p(0, .24, .02), power=power, dist=3.5, kind='table')
def hooks(s, f, node=None, w=.9, coats=('3a4a5a', '6a3a2a', '2c2c2c')):
    L = pen(s, f, node); L(W3, B(w, .12, .022, (0, 0, .011), .006))
    for i, x in enumerate(np.linspace(-w / 2 + .1, w / 2 - .1, 5)):
        L('P:b9bcbe:.25:1', T_([(x, .02, .02), (x, .01, .07), (x, .05, .09)], .006, 6))
        if i < len(coats) * 2 and i % 2 == 0:
            c = coats[i // 2 % len(coats)]; n, m = 30, 16; u, v = np.meshgrid(np.linspace(0, 2 * np.pi, n + 1), np.linspace(0, 1, m), indexing='ij'); rr = np.interp(v, [0, .03, .08, .14, .3, .7, 1], [.015, .05, .115, .15, .16, .175, .19]) * (1 + (.05 + .09 * v) * np.sin(u * 5 + i) + .04 * v * np.sin(u * 9 + v * 4)); P, T = grid(np.stack([x + np.cos(u) * rr, .03 - v * .92, .10 + np.sin(u) * rr * .42], -1)); T = T if np.cross(P[T[0, 1]] - P[T[0, 0]], P[T[0, 2]] - P[T[0, 0]]) @ (P[T[0, 0]] - A_([x, P[T[0, 0]][1], .10])) > 0 else T[:, ::-1]; L('M:fabric:' + c, (P, T), ang=80)
def shoes(s, f, node=None, c='2b2320'): L = pen(s, f, node); [L('P:' + c + ':.4', xf(cushion(.095, .085, .27, .5, 2), rot((0, 1, 0), a), (x, .045, 0)), ang=80) for x, a in ((-.07, 6), (.07, -4))]; [L('P:' + c + ':.5', xf(cushion(.085, .14, .11, .2, 1), None, (x, .11, -.07)), ang=80) for x in (-.07, .07)]
def suitcase(s, f, node=None, w=.62, h=.42, d=.20, mat='M:nylon:7a3a2a', trim='P:3a2a1c:.4', straps=True, wheels=False):
    """standing on its long edge; handle on top"""
    L = pen(s, f, node); L(mat, rbox(w, h, d, .035, (0, h / 2 + .012, 0), 5)); [L(trim, bevel(pZ(ring(rrect(w, h, .035, 0, h / 2 + .012), .004, -.012), z - .006, z + .006), .002, 1)) for z in (-d / 2 + .035, d / 2 - .035)]; L(trim, T_([(-.08, h + .010, 0), (-.075, h + .045, 0), (.075, h + .045, 0), (.08, h + .010, 0)], .011, 10)); [L('P:c0a24e:.28:1', B(.04, .035, .012, (x * w * .30, h - .005, d / 2 - .012), .004)) for x in (-1, 1)]
    if straps: [L(trim, bevel(pX(ring(rrect(d, h, .035, 0, h / 2 + .012), .005, -.004), x - .018, x + .018), .002, 1)) for x in (-w * .26, w * .26)]
    [L('P:1c1c1c:.5', rbox(.035, .02, .035, .008, (x * (w / 2 - .06), .010, z * (d / 2 - .04)))) for x in (-1, 1) for z in (-1, 1)]
def duffel(s, f, node=None, mat='M:nylon:2f4a6a', l=.62, r=.16): L = pen(s, f, node); L(mat, rbox(l, r * 1.75, r * 1.9, r * .62, (0, r * .88, 0), 6), ang=80); [L('P:1c1c1c:.7', T_([(x, r * 1.2, z * r * .95), (x, r * 2.1, z * r * .5), (-x * 0 + (.0), r * 2.5, z * r * .3), (x, r * 2.1, z * r * .5)][:3] + [(-x, r * 2.1, z * r * .5), (-x, r * 1.2, z * r * .95)], .009, 6)) for x in (-.13,) for z in (-1, 1)]; L('P:c0c0c0:.3:1', tube([(-l * .36, r * 1.80, 0), (l * .36, r * 1.80, 0)], .004, 5))
def plastic_bag(s, f, node=None, c='c8d4dc', h=.34): n, m = 20, 9; u, v = np.meshgrid(np.linspace(0, 2 * np.pi, n + 1), np.linspace(0, 1, m), indexing='ij'); q = s.r.uniform(0, 6); rr = np.interp(v, [0, .06, .5, .82, 1], [.06, .13, .15, .08, .10]) * (1 + .13 * np.sin(u * 7 + v * 5 + q) * v); P, T = grid(np.stack([np.cos(u) * rr, v * h, np.sin(u) * rr * .7], -1)); T = T if np.cross(P[T[60, 1]] - P[T[60, 0]], P[T[60, 2]] - P[T[60, 0]]) @ (P[T[60, 0]] * [1, 0, 1]) > 0 else T[:, ::-1]; s.loc(f, f'P:{c}:.3', (P, T), node, tess=0, ang=70); s.loc(f, f'P:{c}:.3', (P * .985, T[:, ::-1]), node, tess=0, ang=70)
def carton(s, f, node=None, w=.45, h=.34, d=.34): L = pen(s, f, node); L('P:a9845a:.85', B(w, h, d, (0, h / 2, 0), .004, 1)); L('P:c8b48a:.5', cbox(.05, .002, d + .002, (0, h + .0005, 0))); L('P:c8b48a:.5', cbox(.05, h * .3, .002, (0, h * .85, d / 2 + .0008)))
def crate(s, f, node=None, w=.50, h=.30, d=.34, mat=W2, fill=None):
    L = pen(s, f, node); [L(mat, B(w, h / 3 - .014, .012, (0, h / 6 + i * h / 3, z * d / 2), .002, 1)) for i in range(3) for z in (-1, 1)]; [L(mat, B(.012, h / 3 - .014, d - .012, (x * w / 2, h / 6 + i * h / 3, 0), .002, 1)) for i in range(3) for x in (-1, 1)]; [L(mat, B(.026, h, .026, (x * (w / 2 - .02), h / 2, z * (d / 2 - .02)), .002, 1)) for x in (-1, 1) for z in (-1, 1)]; [L(mat, cbox(w - .02, .010, .07, (0, .008, z))) for z in np.linspace(-d / 2 + .05, d / 2 - .05, 4)]
    if fill: [L('P:' + fill + ':.5', Manifold.sphere(.036, 10).translate((s.r.uniform(-w / 2 + .05, w / 2 - .05), h * .62 + s.r.uniform(0, .05), s.r.uniform(-d / 2 + .05, d / 2 - .05)))) for _ in range(34)]
def toilet(s, f, node=None, col=True): L = pen(s, f, node); E = 'P:f1efe9:.08'; L(E, Manifold.batch_hull([cyl(.11, .02, 'y', (0, .01, .02), 28).scale((1, 1, 1.35)), cyl(.10, .02, 'y', (0, .22, .0), 28).scale((1, 1, 1.35))])); m = lathe([(0, 0), (.10, 0), (.185, .20), (.185, .215), (.15, .215), (.08, .05), (0, .04)], n=40).scale((1, 1, 1.28)); L(E, m.translate((0, .18, .06))); L('P:efeee9:.15', xf(bevel(pY(affinity.scale(circ(.19), 1, 1.28).difference(affinity.scale(circ(.12), 1, 1.35)), .395, .415), .006, 2), None, (0, 0, .06))); L(E, xf(B(.38, .43, .035, (0, 0, 0), .012), rot((1, 0, 0), -9), (0, .62, -.17))); L(E, B(.40, .34, .17, (0, .60 + .02, -.29), .02, 3)); L(E, B(.42, .03, .19, (0, .805, -.29), .01)); L('P:c9cccf:.15:1', cyl(.02, .015, 'y', (0, .825, -.29), 18)); box_col(s, f, .40, .42, .66, (0, .21, 0), node) if col else None
def basin(s, f, node=None, col=True): L = pen(s, f, node); E = 'P:f1efe9:.08'; L(E, lathe([(0, 0), (.09, 0), (.07, .3), (.09, .66), (0, .66)], n=28)); L(E, (rbox(.56, .15, .44, .05, (0, .76, .02), 5) - Manifold.sphere(.19, 36).scale((1.15, .55, .85)).translate((0, .84, .04)))); L('P:c9cccf:.12:1', T_([(0, .83, -.14), (0, .94, -.13), (0, .96, -.03), (0, .93, .01)], .012, 10)); [L('P:c9cccf:.12:1', B(.05, .03, .03, (x * .09, .85, -.14), .008)) for x in (-1, 1)]; box_col(s, f, .56, .84, .44, node=node) if col else None
def tub(s, f, node=None, l=1.5, w=.70, col=True): L = pen(s, f, node); E = 'P:f1efe9:.10'; L(E, B(l, .56, w, (0, .28, 0), .02, 3) if 0 else bevel(cbox(l, .56, w, (0, .28, 0)) - rbox(l - .14, .8, w - .14, .09, (0, .56 + .40 - .42, 0), 5), .012, 2)); L('P:c9cccf:.12:1', T_([(-l / 2 + .04, .62, 0), (-l / 2 + .04, .76, 0), (-l / 2 + .16, .76, 0), (-l / 2 + .20, .70, 0)], .014, 10)); box_col(s, f, l, .56, w, node=node) if col else None
def washer(s, f, node=None, col=True): L = pen(s, f, node); L('P:eeece6:.2', B(.58, .84, .54, (0, .43, 0), .015, 3)); L('P:3a3e42:.08', cyl(.15, .02, 'z', (0, .43, .275), 40)); L('P:c9cccf:.15:1', torus(.165, .018, 'z', (0, .43, .28), 44, 10)); L('P:d0cec6:.4', cbox(.54, .09, .008, (0, .78, .272))); [L('P:55595c:.4', cyl(.025, .02, 'z', (x, .78, .282), 18)) for x in (.14, .21)]; box_col(s, f, .58, .85, .54, node=node) if col else None
def boiler(s, f, node=None): L = pen(s, f, node); L('P:edebe4:.2', lathe([(0, 0), (.19, .02), (.22, .06), (.22, .72), (.19, .76), (0, .78)], n=40)); [L('P:a05a30:.3:1', T_([(x, 0, 0), (x, -.25, 0), (x, -.30, -.10)], .009, 8)) for x in (-.07, .07)]; L('P:c03020:.3:0:2', cyl(.012, .01, 'z', (.05, .10, .205), 12), ao=False)
def tapestry(s, f, w, h, node=None, mat='M:carpet:b8a890'): s.loc(f, mat, bevel(cbox(w, h, .012, (0, 0, .008)), .003, 1), node, tess=.3); s.loc(f, 'P:c8b48a:.9', cat([cbox(.005, .05, .004, (x, -h / 2 - .02, .008)) for x in np.linspace(-w / 2 + .02, w / 2 - .02, int(w / .03))]), node, tess=0)
def food_table(s, f, w, d, h, node=None, seats=(), feast=True):
    """New Year's dinner, frame of the table"""
    r = s.r.uniform
    for x, z, a in seats: q = f.sub(x, h, z, a); plate(s, q.sub(0, 0, .0), node); bowl(s, q.sub(0, .012, 0), node, soup=None if not feast else 'b4532a'); cutlery(s, q.sub(.17, 0, .0), node); glass(s, q.sub(.14, 0, -.13), node, s.r.choice(['c8803a', 'e8e0b0', '8a1a20']))
    turkey(s, f.sub(0, h, 0, 15), node); banitsa(s, f.sub(-w * .27, h, .02), node); plate(s, f.sub(w * .24, h, .06), node, .15, food='salad'); plate(s, f.sub(w * .38, h, -.07), node, food='sausage'); plate(s, f.sub(-w * .13, h, -.18), node, food='bread'); plate(s, f.sub(w * .13, h, -.20), node, food='cheese'); [bottle(s, f.sub(x, h, z), node, c, hh) for x, z, c, hh in ((-w * .38, -.12, '2f5a2a', .31), (w * .30, -.20, 'd8d2b8', .28), (-w * .06, .20, '4a1a1c', .30))]
