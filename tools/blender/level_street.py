"""ул. Иван Гешев: Леля Гоша's house (reference 17), the orange neighbour with the laurel hedge (18) and the street around them."""
import sys, time
from houses import *
t0 = time.time(); s = Site(17); R = s.r; OUT = sys.argv[1]; FAST = os.environ.get('FAST')
s.node('fest'); s.node('summer'); s.fest = 'fest'; s.summer = []; s.firs = []
ST, STR = 'M:stucco_drag:f4b296', 'M:stucco_drag:efa98a'; PL = 'M:wallpaper'; IRON = 'P:2b2523:.55:.6'
# ------------------------------------------------ ground
zc = lambda x: 1.8 + np.where(x > 28, .020 * (x - 28) ** 2, 0.)
sy = lambda x: np.where(x < -18, .050 * (-18 - x) - .0, 0.) + np.where(x > 24, -.032 * (x - 24), 0.)
def H(X, Z):
    d = Z - zc(X); y = sy(X) + 0 * Z; road = np.abs(d) < 3.05; y = y + np.where(road, -.012 * d * d * .3, 0.) - .012; k = (np.abs(d) >= 3.05) & (np.abs(d) < 5.0); y = np.where(k, y + .10, y); lot = np.abs(d) >= 5.0; n = (fbm(X, Z, .55, 4) - .5) * .16 + (fbm(X, Z, 1.9, 9) - .5) * .05; y = np.where(lot, y + .16 + n * sm(5., 6., np.abs(d)), y + (fbm(X, Z, 1.3, 6) - .5) * np.where(road, .025, .05)); near = sm(-26, -40, Z); y = y + near * (np.maximum(0, -Z - 26) * .20); y = y + sm(18, 40, d) * np.maximum(0, d - 18) * -.10
    return y
dr = lambda X, Z: (X > 1.05) & (X < 4.15) & (Z < -3.1) & (Z > -11.4)
def H2(X, Z): y = H(X, Z); g = sm(-3.2, -5.4, Z); y = np.where((X > .95) & (X < 4.25) & (Z < -3.1) & (Z > -11.6), .06 * (1 - g) + g * .02, y); p = (np.abs(X + 3.82) < .85) & (Z < -3) & (Z > -5.2); y = np.where(p, .10, y); return y
def mask(X, Z):
    d = Z - zc(X); f1, f2 = fbm(X, Z, .8, 21), fbm(X, Z, .35, 22); pk = 0 * X; sl = 0 * X; ic = 0 * X; road = np.abs(d) < 3.; tr = np.minimum(np.abs(np.abs(d - 1.45) - .75), np.abs(np.abs(d + 1.45) - .75)); pk = np.where(road, .78 + .2 * f1, pk); sl = np.where(road, np.clip(1.15 - tr / .34, 0, 1) * (.62 + .5 * f2) + .12, sl); ic = np.where(road, np.clip((f2 - .60) * 3.5, 0, .9) * (tr > .2), ic); side = (np.abs(d) >= 3.) & (np.abs(d) < 5.); mid = np.clip(1 - np.abs(np.abs(d) - 3.95) / .5, 0, 1); pk = np.where(side, mid * .85, pk)
    drv = (X > 1.) & (X < 4.2) & (Z < -2.) & (Z > -11.5); pk = np.where(drv, .8 + .1 * f1, pk); sl = np.where(drv, np.clip(1.0 - np.abs(np.abs(X - 2.6) - .75) / .3, 0, 1) * .5, sl); path = np.clip(1.35 - np.abs(X + 3.82) / .55, 0, 1) * (Z < -2) * (Z > -5.4); pk = np.maximum(pk, path * .85); p2 = np.clip(1.3 - np.abs(Z + 4.3 + .25 * np.sin(X * 1.7)) / .45, 0, 1) * (X > -3.8) * (X < 1.4); pk = np.maximum(pk, p2 * .75)
    return 1 - pk, pk, sl, ic
rs = .8 if FAST else .42
hole = unary_union([sbox(-4.7, -20.4, 4.7, -11.1), sbox(-2.95, -11.2, .75, -8.95)]); s.terrain(-46, 46, -24, 17, rs, H2, mask, hole=hole)
inner = sbox(-45.9, -23.9, 45.9, 16.9); s.terrain(-140, 150, -130, 110, 3.6, lambda X, Z: H(X, Z) - .05, mask, hole=inner.buffer(.4), colres=4)
# the driveway floor by the garage, kerbs, sidewalks
s.both('M:concrete', cbox(3.3, .06, .6, (2.45, .0, -11.05)), tess=.5)
for sg in (-1, 1):
    x = -60.
    while x < 60:
        L = 1.0; xx = x + L / 2; ok = not (sg < 0 and .6 < xx < 4.6); y = float(sy(xx)); a = math.degrees(math.atan2(float(zc(xx + .5) - zc(xx - .5)), 1.)); dy = math.degrees(math.atan2(float(sy(xx + .5) - sy(xx - .5)), 1.)); f = Fr((xx, y, float(zc(xx)) + sg * 3.05), -a)
        if ok or abs(xx) > 30: s.put('M:concrete:c8c8c4', f(xf(B(L - .02, .26, .16, (0, 0, 0), .02, 2), rot((0, 0, 1), dy), (R.uniform(-.004, .004), .02, R.uniform(-.01, .01)))), tess=.5)
        x += L
s.col(pt(barx((-46, -1.25), (.6, -1.25), -.1, .2, .16))); s.col(pt(barx((4.6, -1.25), (28, -1.25), -.1, .2, .16)))
# ploughed banks
for seed, C, w, h in ((1, [(-40, -1.75), (-32, -1.7), (-24, -1.75)], 1.2, .55), (2, [(-21, -1.7), (-14, -1.75), (-8.4, -1.7)], 1.15, .5), (3, [(-6.8, -1.75), (-5.4, -1.72)], .9, .35), (4, [(-2.6, -1.72), (-.2, -1.72)], .95, .42), (5, [(5.6, -1.75), (10, -1.7), (17, -1.75), (23, -1.7)], 1.15, .5), (6, [(-38, 5.35), (-26, 5.3), (-18, 5.35)], 1.2, .6), (7, [(-12, 5.35), (-3, 5.3), (4, 5.4)], 1.1, .5), (8, [(8, 5.35), (17, 5.3), (26, 5.35)], 1.2, .55)): bank(s, [(x, float(sy(x)) + .02, z + float(zc(x)) - 1.8) for x, z in C], w, h, seed=seed)
# ------------------------------------------------ Леля Гоша's house
X0, X1, Z0, Z1 = -4.8, 4.8, -20.5, -11.; T1, T2, TE = 2.25, 5.10, 7.85
b = s.wall((X0, Z1), (X1, Z1), -.3, 2.05, .3, 'M:stone_clad', PL, [(5.7, .28, 8.7, 2.32)]); s.wall((X1, Z1), (X1, Z0), -.3, 2.25, .3, 'M:stone_clad'); s.wall((X1, Z0), (X0, Z0), -.3, 2.25, .3, 'M:stone_clad'); s.wall((X0, Z0), (X0, Z1), -.3, 2.25, .3, 'M:stone_clad')
# garage door: dark sectional panels
for i in range(8): s.both('M:corrugated:4a3a34', B(2.98, .235, .05, (2.4, .10 + i * .243, -11.22), .008, 1), tess=.6)
s.put('P:2a211d:.5:.4', B(.16, .05, .05, (2.4, .95, -11.17), .01)); 
# ground floor walls
g = s.wall((X0, Z1), (X1, Z1), T1, T2, .28, STR, PL, [(2.1, .02, 3.0, 2.12), (5.8, .22, 8.5, 2.18)]); L_ = s.wall((X0, Z0), (X0, Z1), T1, T2, .28, STR, PL, [(5.9, .9, 7.2, 2.1), (1.4, .9, 2.6, 2.1)]); R_ = s.wall((X1, Z1), (X1, Z0), T1, T2, .28, STR, PL, [(2.0, .95, 3.6, 2.1), (6.6, 1.2, 7.4, 1.9)]); K_ = s.wall((X1, Z0), (X0, Z0), T1, T2, .28, STR, PL, [(1.2, .9, 2.8, 2.1), (6.9, 1.35, 7.6, 1.95)])
s.doorway('door_front', g, 2.1, .02, 3.0, 2.12, 'P:3d2417:.42', hinge='R', back=.08, open=1.45, handle='P:c8b070:.25:1'); s.put('M:concrete', B(1.1, .05, .5, (-2.25, 2.255, -10.92), .01))
s.window(g, 5.8, .22, 8.5, 2.18, split=(.30, .64), col='P:efeeea:.32', curtain=None, vb=None, back=.12); s.loc(g, 'P:3a2a22:.5', pZ(sbox(5.88, .30, 7.50, 2.10), -.165, -.15), tess=0) if False else None; s.curtain(g, 5.75, 8.55, .12, 2.32, -.36, 'CURTAIN_LACE'); s.loc(g, 'P:4a3528:.6', cbox(2.95, .05, .05, (7.15, 2.36, -.36)))
for f, u0, v0, u1, v1 in ((L_, 5.9, .9, 7.2, 2.1), (L_, 1.4, .9, 2.6, 2.1), (R_, 2.0, .95, 3.6, 2.1), (R_, 6.6, 1.2, 7.4, 1.9), (K_, 1.2, .9, 2.8, 2.1), (K_, 6.9, 1.35, 7.6, 1.95)): s.window(f, u0, v0, u1, v1, split=(.5,) if u1 - u0 > 1 else (), col='P:efeeea:.32', curtain='lace')
s.both('M:concrete:b8b0a4', cbox(9.7, .22, 9.6, (0, 2.14, -15.75)), tess=.6) if False else None
# floors and slabs
s.put('M:parquet', pY(sbox(-4.55, -20.25, 4.55, -11.2), 2.20, 2.25), tess=.35); s.col(cbox(9.4, .2, 9.4, (0, 2.15, -15.75))); s.put('M:plaster_clean', pY(sbox(-4.55, -20.25, 4.55, -11.2), 4.90, 4.95), tess=.4); s.col(cbox(9.4, .1, 9.4, (0, 4.95, -15.75)))
# terrace
s.put('M:pavers:c9b8a4', pY(sbox(-4.92, -11.0, 4.95, -8.68), 2.19, 2.25), tess=.35); s.put('M:concrete:9a6a58', cbox(9.90, .16, 2.34, (.01, 2.11, -9.84)), tess=.5); s.col(cbox(9.9, .22, 2.34, (.01, 2.14, -9.84))); s.wall((-2.95, -8.92), (.78, -8.92), -.2, 2.04, .3, 'M:stone_clad'); s.wall((.78, -8.92), (.78, -11.), -.2, 2.04, .3, 'M:stone_clad'); s.wall((4.15, -11.), (4.15, -8.92), -.2, 2.04, .3, 'M:stone_clad'); s.wall((4.15, -8.92), (4.90, -8.92), -.2, 2.04, .3, 'M:stone_clad'); s.wall((4.9, -8.92), (4.9, -11.), -.2, 2.04, .3, 'M:stone_clad'); s.wall((-4.9, -11.), (-4.9, -8.75), -.2, 2.04, .3, 'M:stone_clad')
s.belly_rail([(-2.92, -8.76), (4.86, -8.76), (4.86, -10.98)], 2.25, side=-1); s.belly_rail([(-4.84, -10.98), (-4.84, -8.76), (-4.70, -8.76)], 2.25, side=-1)
# stair flight with sloping rails
fs = Fr((-3.82, .10, -4.66)); n = 14; rise = 2.15 / n; s.stairs(fs, 1.70, n, rise, .286, tread='M:concrete:d6cfc2', side='M:stone_clad')
for x in (-4.72, -2.92):
    a, bb = (x, -4.72), (x, -8.70); s.bar_fence(a, bb, .20, .92, .135, IRON, tops=(-.10, -.10), yb=2.27); C = [(x, 1.13, -4.60), (x, 1.12, -4.72)] + [(x, 1.12 + 2.07 * k, -4.72 - 3.98 * k) for k in np.linspace(.1, 1, 7)]; s.put(IRON, tube(C, .022, 8), ang=60); s.snowline([A_(c) + [0, .02, 0] for c in C[1:]], .045, .04); s.put(IRON, tube([(x, .1, -4.72), (x, 1.16, -4.72)], .022, 8))
# upper floor: the left block stands forward, the right block is set back
u = s.wall((X0, Z1), (.2, Z1), T2, TE, .28, ST, PL, [(1.75, .92, 3.20, 2.22)]); s.wall((.2, Z1), (.2, Z1 - .45), T2, TE, .28, ST); v = s.wall((.2, Z1 - .45), (X1, Z1 - .45), T2, TE, .28, ST, PL, [(.75, .06, 1.48, 2.18), (1.48, .92, 3.05, 2.18)]); s.wall((X1, Z1 - .45), (X1, Z0), T2, TE, .28, ST, PL, [(3., .9, 4.4, 2.2)]); s.wall((X1, Z0), (X0, Z0), T2, TE, .28, ST, PL, [(1.5, .9, 2.9, 2.2), (6., .9, 7.4, 2.2)]); w3 = s.wall((X0, Z0), (X0, Z1), T2, TE, .28, ST, PL, [(6.6, .06, 7.5, 2.18), (2., .9, 3.4, 2.2)])
s.window(u, 1.75, .92, 3.20, 2.22, split=(.55,), col='P:efeeea:.32', curtain='fake', lit=1); s.window(v, .75, .06, 1.48, 2.18, split=(), col='P:2f2320:.4', curtain='fake', lit=1, sill=False, vb=(.45,)); s.window(v, 1.48, .92, 3.05, 2.18, split=(.45,), col='P:efeeea:.32', curtain='fake', lit=1); s.window(w3, 6.6, .06, 7.5, 2.18, split=(), col='P:2f2320:.4', curtain='fake', sill=False, vb=(.45,)); s.window(w3, 2., .9, 3.4, 2.2, col='P:efeeea:.32', curtain='fake')
for f, a_ in ((s.wall, 0),): pass
s.put('M:plaster_old', pY(sbox(-4.7, -20.4, 4.7, -11.1), 5.06, 5.10), tess=1.); s.put(ST, pY(sbox(.2, -11.45, 4.8, -11.0), 5.02, 5.10), tess=.5); s.put('M:wood_dark', pY(sbox(-.1, -11.9, 4.9, -10.9), 7.835, 7.86), tess=.5)
for q in (sbox(-5.95, -11.0, -1.45, -9.88), sbox(-5.95, -14.5, -4.8, -11.0), sbox(.32, -11.4, 4.98, -9.88)): s.put('M:concrete:c08a70', bevel(pY(q, 4.94, 5.10), .012, 1), tess=.5); s.col(pY(q, 4.94, 5.10)); c = q.bounds; s.snow([(c[0] + .1, 5.10, c[1] + .1), (c[0] + .1, 5.10, c[3] - .06), (c[2] - .1, 5.10, c[3] - .06), (c[2] - .1, 5.10, c[1] + .1)], .13, .3, .02, .2); icicles(s, (c[0], 4.95, c[3]), (c[2], 4.95, c[3]), 14, .28)
s.belly_rail([(-5.88, -14.45), (-5.88, -9.95), (-1.52, -9.95), (-1.52, -10.98)], 5.10, side=-1); s.belly_rail([(.40, -11.4), (.40, -9.95), (4.92, -9.95), (4.92, -11.4)], 5.10, side=-1)
yr = s.hip_roof(X0, X1, Z0, Z1, TE, 21, .98, 'M:rooftile:e8b8a0', snowT=.19, cover=.93); s.chimney(.35, -15.2, TE + 1.2, yr + .75, .62, 'M:brick'); s.marks['smoke'] = [[.35, round(yr + 1.5, 2), -15.2]]
icicles(s, (-5.7, TE - .06, -10.0), (5.7, TE - .06, -10.0), 46, .42)
s.pipe([(5.62, 7.8, -10.1), (5.45, 7.55, -10.5), (4.95, 7.0, -11.1), (4.92, 6.6, -11.14), (4.92, .3, -11.14), (5.1, .12, -11.0)], .05); dish(s, Fr((5.02, 5.75, -10.05), 25)); lantern(s, Fr((-1.35, 4.12, -10.99)), power=1.1); s.put('P:2a2522:.6', B(.05, .09, .03, (-1.62, 3.45, -10.98), .005)); mailbox(s, Fr((-5.05, 1.05, -3.04)))
s.put(IRON, torus(.09, .010, 'z', (-.95, 7.05, -10.93), 24, 6))
# festive dressing
WARM = ('ffd28a',); MULTI = ('ff4a34', 'ffd070', '4a90ff', '58f078'); garland(s, [(-5.75, 7.76, -9.98), (5.75, 7.76, -9.98)], .17, WARM, .014, wire=False); garland(s, [(-5.88, 6.08, -9.90), (-3.7, 6.08, -9.88), (-1.52, 6.08, -9.90)], .13, MULTI, .013, drop=.07); garland(s, [(.40, 6.08, -9.90), (2.6, 6.08, -9.88), (4.92, 6.08, -9.90)], .13, WARM, .013, drop=.07); garland(s, [(-2.92, 3.22, -8.70), (-.4, 3.22, -8.68), (2.2, 3.22, -8.68), (4.86, 3.22, -8.70)], .15, MULTI, .013, drop=.08); s.node('fest_door', pivot=tuple(s.nodes['door_front']['p']), parent='door_front'); wreath(s, Fr((-2.25, 3.92, -11.02)), .20, 'fest_door'); xmas_tree(s, Fr((-4.15, 2.25, -10.35)), 1.55)
st = Polygon([(math.sin(i * math.pi / 5) * (.30 if i % 2 == 0 else .12), math.cos(i * math.pi / 5) * (.30 if i % 2 == 0 else .12)) for i in range(10)]); s.put('P:ffc860:.4:0:3', bevel(pZ(st, -.02, .02), .006, 1) and xf(bevel(pZ(st, -.02, .02), .006, 1), None, (.95, 6.75, -10.93)), 'fest', tess=0, ao=False)
# terrace furniture: table by the window, white chairs
ft = Fr((1.75, 2.25, -9.78)); table(s, ft, 1.35, .80, .74, mat=W2, cloth='M:tablecloth', drop=.16)
for n_, x, z, y in (('seat_lyu', -.28, -.72, 0), ('seat_law', 1.02, .02, -90), ('seat_mar', .42, -.72, 0), ('seat_ste', -1.02, .05, 90)): q = ft.sub(x, 0, z, y); plastic_chair(s, q, snow=False, col=False); s.mark(n_, q.p(0, .43, .02), y)
pot(s, ft.sub(.12, .755, .02), mat='P:5d6a3a:.35', lid=False, soup='8a8f3a'); T = lambda x, z, a=0: ft.sub(x, .752, z, a)
plate(s, T(-.40, .18), food='bread'); [s.loc(T(x, z, a), 'P:' + c + ':.5', B(.058, .022, .088, (0, .011, 0), .002, 1), tess=0) for x, z, a, c in ((.45, .22, 20, 'c8282a'), (.52, .16, -35, 'e8e4d8'), (-.55, -.02, 70, '2a4a8a'))]; [s.loc(T(x, z, a), 'P:f2f0ea:.9', B(.13, .003 + i * .001, .13, (0, .003, 0), .001, 1), tess=0) for i, (x, z, a) in enumerate(((-.12, .25, 10), (-.10, .24, 28), (.30, -.25, 50)))]; bottle(s, T(.48, -.18), None, 'd8d2b8', .28); glass(s, T(.33, .24)); glass(s, T(-.52, .26), None, 'e0d8a0'); cutlery(s, T(-.22, .28, 12)); s.loc(T(.02, .27), 'P:8a8f94:.3:.8', lathe([(0, 0), (.05, 0), (.06, .012), (.055, .012), (.045, .004), (0, .004)], n=24), tess=0); [s.loc(T(.02 + R.uniform(-.03, .03), .27 + R.uniform(-.03, .03), R.uniform(0, 180)), 'P:e8dcc0:.8', cyl(.004, .03, 'x', (0, .010, 0), 6), tess=0) for _ in range(6)]
s.mark('pot', T(.12, .02).p(0, .17, 0)); s.mark('bowl_lyu', T(-.28, -.22).p(0, 0, 0)); s.marks['terrace_table'] = [1.75, 2.99, -9.78, 0]
plastic_chair(s, Fr((4.2, 2.25, -9.4), -50)); crate(s, Fr((-1.05, 2.25, -10.65), 8), fill='c87a2a'); bucket(s, Fr((-.35, 2.25, -10.75))); shovel(s, Fr((-1.75, 2.25, -10.80))); shoes(s, Fr((-2.95, 2.25, -10.6), 20)); s.put('M:rubber_mat', B(.8, .015, .45, (-2.25, 2.262, -10.45), .004, 1))
for x, z in ((-4.4, -9.1), (.0, -9.05), (3.4, -9.0)): s.snow([(x - .5, 2.25, z - .28), (x - .55, 2.25, z + .30), (x + .6, 2.25, z + .30), (x + .4, 2.25, z - .2)], .09, .3, .02, .12)
# ------------------------------------------------ interior: hall, bathroom, kitchen-living room
ins = 'in_house'; s.node(ins); s.nd = ins; s.tess = .3; WP = 'M:wallpaper'; hy0, hy1 = T1, 4.90
s.wall((-1.15, -11.28), (-1.15, -20.22), hy0, hy1, .12, WP, 'M:wallpaper', [(1.6, .0, 2.7, 2.15)], node=ins); s.wall((-3.35, -20.22), (-3.35, -11.28), hy0, hy1, .12, WP, WP, [], node=ins); bw = s.wall((-3.35, -16.2), (-1.27, -16.2), hy0, hy1, .12, WP, 'M:tile_white', [(.62, .0, 1.46, 2.05)], node=ins)
s.doorway('door_bath', bw, .62, 0, 1.46, 2.05, 'P:e6e0cc:.4', hinge='L', back=.03, open=1.3, handle='P:c8b070:.25:1'); s.mark('bath_door', bw.p(1.04, 0, .75), 180); s.mark('bath_in', bw.p(1.0, 0, -1.6), 0)
s.put('M:tile_white', cbox(.02, 2.65, 3.9, (-3.34, 3.575, -18.27)), ins, tess=.4); s.put('M:tile_white', cbox(.02, 2.65, 3.9, (-1.28, 3.575, -18.27)), ins, tess=.4); s.put('M:lino', cbox(2.08, .012, 3.95, (-2.31, 2.256, -18.25)), ins, tess=.4); toilet(s, Fr((-2.75, 2.25, -19.72)), ins); basin(s, Fr((-3.05, 2.25, -17.3), 90), ins); washer(s, Fr((-1.62, 2.25, -17.2), -90), ins); boiler(s, Fr((-3.1, 3.7, -19.2), 90), ins)
frame(s, Fr((-3.32, 3.75, -17.3), 90), .5, .65, 'P:c8d2d6:.04:1', ins)
hooks(s, Fr((-3.22, 3.95, -12.6), 90), ins, 1.1); rug(s, Fr((-2.25, 2.25, -13.6)), .85, 3.2, 'M:carpet', ins); cabinet(s, Fr((-3.02, 2.25, -14.4), 90), .8, .82, .34, ins, 'M:wood_varnish:b87848', 'M:wood_varnish:b87848', 2, 1); shoes(s, Fr((-3.0, 2.25, -13.4), 80), ins); shoes(s, Fr((-3.0, 2.25, -13.0), 100), ins, '5a3a24'); frame(s, Fr((-3.33 + .02, 3.75, -14.4), 90), .42, .55, 'M:floral_robe', ins); pendant(s, Fr((-2.25, 4.9, -13.2)), .35, ins, 'shade', .75, 5.); pendant(s, Fr((-2.3, 4.9, -18.)), .12, ins, 'bulb', .8, 4.)
kw = Fr((4.52, 2.25, -20.22)); sink(s, Fr((3.9, 2.25, -19.92)), ins, .9); oven(s, Fr((3.1, 2.25, -19.94)), ins); cabinet(s, Fr((2.3, 2.25, -19.94)), 1., .84, .55, ins, 'P:d8c49a:.45', 'P:7a6a58:.4', 2, 1); fridge(s, Fr((1.35, 2.25, -19.9)), ins); s.put('M:tile_white', cbox(3.3, .75, .012, (2.95, 3.48, -20.21)), ins, tess=.4)
for i, x in enumerate((3.95, 3.2, 2.45)): cabinet(s, Fr((x, 3.85, -20.04)), .74, .66, .32, ins, 'P:d8c49a:.45', None, 2, 0, False)
pot(s, Fr((3.0, 3.115, -19.9)), ins, .13, .15, 'P:c83a2a:.2'); [jar(s, Fr((1.95 + i * .13, 3.115, -20.08)), ins, c) for i, c in enumerate(('a03a1a', '5a7a2a', 'c8a040', '7a1a2a'))]; bowl(s, Fr((2.45, 3.115, -19.85)), ins, soup=None); bucket(s, Fr((.75, 2.25, -19.95)), ins, water='7a9aa8')
kt = Fr((2.6, 2.25, -17.7)); table(s, kt, 1.3, .8, .75, ins, 'M:wood_varnish:b87848', 'M:tablecloth'); [chair(s, kt.sub(x, 0, z, a), ins, 0, 'M:wood_varnish:b87848') for x, z, a in ((-.3, .62, 180), (.35, .62, 170), (0, -.62, 0))]; pendant(s, Fr((2.6, 4.9, -17.7)), .75, ins, 'shade', 1.1, 7.)
sofa(s, Fr((3.95, 2.25, -13.9), -90), 1.9, ins, 'M:velvet:9a5a48'); section(s, Fr((-.72, 2.25, -15.6), 90), 2.4, 1.95, ins); cabinet(s, Fr((-.72, 2.25, -12.1), 90), .9, .5, .45, ins, 'M:wood_varnish:b87848', 'M:wood_varnish:b87848', 2); tv(s, Fr((-.70, 2.77, -12.1), 90), ins); rug(s, Fr((1.7, 2.25, -13.9)), 2.2, 3., 'M:carpet', ins); table(s, Fr((2.4, 2.25, -13.9), 90), 1., .5, .48, ins, 'M:wood_varnish:b87848'); glass(s, Fr((2.35, 2.73, -13.7)), ins); bottle(s, Fr((2.5, 2.73, -14.1)), ins); tapestry(s, Fr((4.50, 3.95, -13.9), -90), 2., 1.2, ins); pendant(s, Fr((1.7, 4.9, -13.6)), .45, ins, 'chandelier', 1.5, 8.); radiator(s, Fr((2.3, 2.27, -11.40), 180), ins, 14); clock(s, Fr((-1.02, 4.2, -13.7), 90), ins)
s.nd = 'static'; s.tess = .5
s.mark('door_out', (-2.25, 2.25, -10.1), 0); s.mark('door_in', (-2.25, 2.25, -12.1), 180); s.mark('kitchen', (3.05, 2.25, -19.2), 180); s.mark('hall_mid', (-2.25, 2.25, -14.8), 180); s.mark('kit_door', (-1.2, 2.25, -13.45), 0)
# ------------------------------------------------ fence, gates, garden
fh = .52; P0 = 'M:stone_clad'
for a, bq in (((-6.6, -3.2), (-4.62, -3.2)), ((-3.02, -3.2), (.52, -3.2)), ((4.68, -3.2), (10.3, -3.2))): lowwall(s, a, bq, .1, fh); s.bar_fence(a, bq, .1 + fh + .05, 1.05, .135, col=False); s.col(pt(barx(a, bq, .1, 1.75, .1)))
for x, h in ((-4.50, 1.55), (-3.14, 1.55), (.72, 1.72), (4.48, 1.72), (7.4, 1.5), (10.4, 1.5), (-6.7, 1.5)): pillar(s, Fr((x, .08, -3.2)), .36 if abs(x) > 5 else .40, h)
gate_leaf(s, 'gate_ped', (-4.28, .08, -3.2), .94, 1.45, 0, 1, open_=1.35, lock=True); gate_leaf(s, 'gate_L', (.94, .06, -3.2), 1.66, 1.5, 0, 1, open_=1.45); gate_leaf(s, 'gate_R', (4.26, .06, -3.2), 1.66, 1.5, 0, -1, open_=-1.45)
bin_(s, Fr((-.95, .10, -2.45), 8), None, '1f49a8', 1); ball_bush(s, Fr((-1.35, .12, -6.4)), 1.02); ball_bush(s, Fr((5.1, .12, -6.6)), .72, None, THUJA, 900, size=.08, cone=True, h=2.6); ball_bush(s, Fr((7.6, .12, -5.0)), .55, None, THUJA, 900, size=.08, cone=True, h=1.9); [ball_bush(s, Fr((5.9 + i * .72, .12, -9.6 + .1 * math.sin(i * 3))), .40, None, THUJA, 800, size=.075, cone=True, h=1.55) for i in range(6)]
hedge(s, Fr((5.2, .12, -3.95)), 5.0, .85, .5, 330, size=.06, cols=('5a3a2a', '4a4a28', '6a4a30', '3a4a24')); lowwall(s, (.62, -3.6), (.62, -8.8), .05, .55, .2); lowwall(s, (4.45, -3.6), (4.45, -8.8), .05, .55, .2); spruce(s, Fr((-6.1, .1, -7.4)), 5.2, 1.5, seed=4); snowman(s, Fr((6.6, .14, -7.3), -20)); bare_tree(s, Fr((8.6, .1, -8.5)), 5.6, .12, seed=11)
lowwall(s, (-6.9, -3.3), (-6.9, -20), .1, 1.45, .2, mat='M:plaster_old:e0d4c0'); s.bar_fence((10.4, -3.3), (10.4, -12), .1, 1.2, .16)
# ------------------------------------------------ reference 18: the orange gable house behind the hedge
fo = Fr((16.2, .12, -9.6)); O1 = 'M:stucco_drag:f2ae84'; ho = house(s, fo, 10.6, 10.5, 2, 2.75, .7, O1, 'gable', 27, 'M:shingle:c8a898', lit=.55, balcony=((-2.9, 4.2, 1), (3.6, 2.6, 1)), axis='z', chim=2, over=.95, seed=8, cols=3, garl=WARM); awning(s, fo.sub(-2.9, 3.05, .02), 3.9, 1.1); ac(s, fo.sub(-.45, 5.3, .02)); hedge(s, Fr((11.0, .10, -3.55)), 11.6, 1.95, 1.05, 260 if FAST else 340); s.put('P:4a3a34:.8', pZ(circ(.17), -.03, .03).translate((16.2, 8.1, -9.58)))
stump(s, Fr((14.6, .10, -2.35)), h=.45); house(s, Fr((25.6, .05, -8.4)), 5.4, 5.2, 1, 2.4, .2, 'M:stucco_drag:d8b088', 'gable', 24, lit=0, axis='z', chim=0, seed=5, cols=1, doorx=1.2, attic=False); lowwall(s, (22.8, -3.3), (30.5, -3.6), .05, 1.2, .2, mat='M:plaster_old:d8ccb8')
# the yellow corner house with solar panels, the modern yellow block behind
fy = Fr((41.5, float(sy(41.5)), -7.5), 12); hy = house(s, fy, 10.5, 9., 2, 2.7, .4, 'M:stucco_drag:f0cf7a', 'hip', 24, 'M:rooftile:ffb8a0', lit=.7, balcony=((1.5, 5., 1),), chim=1, seed=12, doorx=-3.2, garl=MULTI); [solar(s, Fr(fy.p(x, hy + 1.35, -1.0), 12).sub(0, 0, 0)) for x in ()]
house(s, Fr((9.5, .8, -27.)), 14., 8., 3, 2.9, .3, 'P:cbbf62:.6', 'hip', 14, 'P:55585c:.6:.4', lit=.45, seed=21, cols=4, chim=0, basem='M:concrete')
# further along the street
rr = np.random.default_rng(77); ROW = [(-14.2, -9.2, 10.5, 'M:stucco_drag:efe3cf', 'gable', 'x', 1, 0), (-27.5, -10.4, 11., 'M:roughcast:cfd2d0', 'hip', 'x', -1, 1), (-41., -9.6, 9.6, 'M:brick', 'gable', 'z', 2, 2), (-55, -10., 11., 'M:stucco_drag:e2c08a', 'gable', 'x', -2, 1)]
for i, (x, z, w, wl, rf, ax, dx, fk) in enumerate(ROW): y = float(sy(x)) + .1; house(s, Fr((x, y, z)), w, 9., 2, 2.75, .7, wl, rf, 30, lit=.5, balcony=((2.2 * (-1) ** i, 3.6, 1),), axis=ax, seed=30 + i, doorx=dx, garl=(WARM, MULTI, None, WARM)[i]); a, bq = (x - w / 2 - .6, -3.3), (x + w / 2 + .6, -3.3); fence_run(s, a, bq, float(sy(a[0])) + .1, float(sy(bq[0])) + .1, fk, rr)
OPP = [(-46., 14.4, 11, 'M:stucco_drag:d8dcc8', 'hip', 'x', 1), (-31.5, 13.2, 10, 'M:brick', 'gable', 'x', 0), (-17.5, 14., 11.5, 'M:roughcast:e8dcc0', 'gable', 'z', 2), (-3.4, 13.4, 10., 'M:stucco_drag:c9d2dc', 'hip', 'x', 0), (10.4, 14., 11., 'M:stucco_drag:f0dcae', 'gable', 'x', 1), (24.6, 14.2, 10.5, 'M:roughcast:d0c8bc', 'hip', 'x', 2)]
for i, (x, z, w, wl, rf, ax, fk) in enumerate(OPP): y = float(sy(x)) + .1; house(s, Fr((x, y, z), 180), w, 9., 2, 2.75, .6, wl, rf, 29, lit=.5, balcony=((-1.6 * (-1) ** i, 3.4, 1),), axis=ax, seed=50 + i, doorx=(3., -2.6)[i % 2], garl=(None, WARM, MULTI, WARM, None, MULTI)[i]); zz = 6.95 + float(zc(x)) - 1.8; fence_run(s, (x + w / 2 + .7, zz), (x - w / 2 - .7, zz), float(sy(x + w / 2)) + .1, float(sy(x - w / 2)) + .1, fk, rr)
for x, z, h, sd in ((-20.6, -7., 6.5, 1), (-34.5, -6.5, 7, 2), (-10.4, 9.4, 6, 3), (17.6, 9.2, 6.4, 5), (3.6, 9.4, 5.6, 6), (31.8, -7.5, 7., 7), (-47.5, -7, 6.6, 8)): bare_tree(s, Fr((x, float(sy(x)) + .1, z)), h, .14, seed=sd, depth=3 if FAST else 4)
for x, z, h, sd in ((23.0, -14.5, 11., 1), (-22.4, -15., 9., 2), (-24., 10., 7., 3), (30., 10.4, 8., 4), (-8.5, -17., 7.5, 6), (12.4, -20., 9., 7), (3.4, 21., 9., 8), (-38., 11., 7., 9)): spruce(s, Fr((x, float(sy(x)) + .1, z)), h, h * .24, seed=sd, lod=.5, col=False)
# poles, street lamps, cable bundles
PO = [(-52., -2.3), (-28., -2.35), (-7.6, -2.35), (12.6, 5.9), (33., -2.0 + float(zc(33)) - 1.8)]; tops = []
for i, (x, z) in enumerate(PO): y = float(sy(x)); pole(s, Fr((x, y, z), 0 if z < 0 else 180), 8.2, lamp=True, power=2.4); tops.append((x, y + 7.72, z))
for a, bq in zip(tops[:-1], tops[1:]):
    for o in (-.55, -.2, .2, .55): cable(s, (a[0], a[1], a[2] + o * 0 + o), (bq[0], bq[1], bq[2] + o), .55 + .1 * o, .010)
    cable(s, (a[0], a[1] - .9, a[2]), (bq[0], bq[1] - .9, bq[2]), .9, .022)
cable(s, (-7.6, 7.4, -2.35), (-.95, 7.05, -10.9), .35, .012); cable(s, tops[3], fo.p(-4.6, 6.2, .05), .5, .012); cable(s, tops[1], (-27.5, 6.6, -10.4), .4, .012); cable(s, tops[2], (-3.4, 6.4, 13.3), .7, .012); cable(s, tops[3], (10.4, 6.4, 13.9), .3, .012)
bin_(s, Fr((-9.4, .1, -2.4), -6), None, '2f6a3a'); bin_(s, Fr((20.6, .1, -2.35), 4), None, '1f49a8', 1); bin_(s, Fr((21.4, .1, -2.3), -9), None, 'c8a83a')
# far town and Vitosha
rf = np.random.default_rng(5); WL = ('P:d8c8a8:.9', 'P:c98a62:.9', 'P:d8d4cc:.9', 'P:b8a088:.9', 'P:e0c888:.9')
for i in range(26 if FAST else 64):
    a = rf.uniform(0, 6.283); q = rf.uniform(38, 118); x, z = math.sin(a) * q * 1.1, -8 + math.cos(a) * q
    if abs(z) < 26 and abs(x) < 62 or abs(z - float(zc(x))) < 10: continue
    y = float(H(A_([x]), A_([z]))[0]); far_house(s, (x, y, z), rf.choice([0, 90, 0, 90, 15, -20]), rf.uniform(8, 13), rf.uniform(8, 11), rf.choice([3., 5.8, 5.8, 8.6]), rf.choice(WL), .45, rf)
for i in range(14 if FAST else 40):
    a = rf.uniform(0, 6.283); q = rf.uniform(30, 100); x, z = math.sin(a) * q * 1.1, -8 + math.cos(a) * q
    if abs(z) < 24 and abs(x) < 60 or abs(z - float(zc(x))) < 8: continue
    spruce(s, Fr((x, float(H(A_([x]), A_([z]))[0]), z)), rf.uniform(7, 13), rf.uniform(1.8, 2.8), seed=i, tiers=9, per=7, lod=.3, col=False, snowy=.7)
mountain(s, -14., 520., 95., 265., 230.); mountain(s, -14., 760., -90., 92., 70., 9)
# ------------------------------------------------ gameplay marks
s.mark('spawn', (-3.8, .1, -2.4), 180); s.mark('actor_enter', (-43., float(sy(-43.)) + .1, -2.6), 90); s.mark('audi_park', (7.6, 0., -.05), 90); s.mark('stairs_bottom', (-3.82, .1, -4.4), 180); s.mark('stairs_top', (-3.82, 2.25, -9.2), 180); s.mark('gate', (-3.82, .1, -2.5), 180); s.mark('road_exit', (70., float(sy(70.)), float(zc(70.))), 90); s.info['road'] = [[float(x), float(sy(x)), float(zc(x))] for x in np.linspace(-120, 120, 61)]; s.info['bounds'] = [-60, 60, -30, 24]
# ------------------------------------------------ the same street in July
foliage(s, dens=.5 if FAST else 1.); soft = lambda X, Z: (mask(X, Z)[0] > .80) & ~((X > -4.75) & (X < 4.75) & (Z > -20.5) & (Z < -8.6)) & ~((X > -4.75) & (X < -3.0) & (Z < -4.) & (Z > -9.8)) & ~((X > .9) & (X < 4.3) & (Z < -3.)); Hs = lambda X, Z: H2(X, Z)
for a, b, c, d_, n_ in ((-6.7, 10.3, -11.5, -3.4, 5200), (-24., -6.9, -12., -3.4, 3600), (10.6, 26., -10., -3.4, 2600), (-26., 27., 6.9, 12., 5200), (-22., 22., -23., -12., 2400), (-40., 40., -3.25, 7.0, 2600)): lawn(s, a, b, c, d_, n_ // (3 if FAST else 1), Hs, soft, seed=int(abs(a) * 7 + n_))
rs_ = np.random.default_rng(12); fx, fz = rs_.uniform(-20, 20, 900), np.where(rs_.random(900) < .6, rs_.uniform(-11, -3.6, 900), rs_.uniform(7, 11, 900)); k_ = soft(fx, fz); fp = np.stack([fx, Hs(fx, fz) + rs_.uniform(.05, .13, 900), fz], 1)[k_]; blooms(s, fp, np.tile([0., 1., 0.], (len(fp), 1)), .020, ('f4f2ea', 'f2d23a', 'f4f2ea', 'c8a0e0'), seed=4)
for i, (x, z, w_) in enumerate(((-.55, -8.86, .12), (.15, -8.86, .13), (.85, -8.86, .12), (1.55, -8.86, .13), (2.25, -8.86, .12), (2.95, -8.86, .13), (4.45, -10.6, .17), (-1.45, -10.7, .16))): geranium(s, Fr((x, 2.25, z), i * 40), seed=20 + i, w=w_)
geranium(s, Fr((-4.5, 1.63, -3.2)), seed=40, w=.15); geranium(s, Fr((.72, 1.80, -3.2)), seed=41, w=.15); geranium(s, Fr((4.48, 1.80, -3.2)), seed=42, w=.15)
parasol(s, Fr((3.35, 2.25, -9.35), 12), h=2.32, r_=1.25); [s.put('P:e8e8e4:.5:.3', cyl(.03, 2.1, 'y', (x, 1.15, z), 12), 'summer', tess=0) for x, z in ((9.7, -4.6), (9.7, -10.6))]; laundry(s, (9.7, 2.1, -4.6), (9.7, 2.1, -10.6))
for p in s.nodes['summer']['parts']: p[4] = False
print('tris', s.count(), 'build %.1f s' % (time.time() - t0)); ALB = lambda m: (.78, .82, .88) if m in ('SNOW', 'GROUND') else (.5, .45, .4)
s.bake_gi(s.lights, int(os.environ.get('SPP', 24)), ALB, skip=('GLASS', 'CURTAIN', 'ICICLE', 'FAKE', 'CABLE', 'FAR')); s.export(OUT); print('done %.1f s' % (time.time() - t0))
