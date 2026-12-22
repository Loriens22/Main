"""python vehicles.py OUT name... : builds the cars of the game"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from car import *
def wipers(c, base, mat='PLASTIC', node='body', w=.42, dirx=-1, up=(.0, .62, -.78)):
    """parked blades lying along the bottom of the windshield: base = [(x)] pivots"""
    for i, x in enumerate(base):
        p = c.hit((x, 1.6, c.S['cowlz']), (0, -1, 0)); p = p + [0, .014, 0]; c.A.node(f'wiper_{i}', p, node); q = c.hit((x + dirx * w, 1.6, c.S['cowlz'] - .035), (0, -1, 0)) + [0, .018, 0]; c.add(f'wiper_{i}', mat, cyl(.014, .02, 'y', tuple(p), 14)); c.add(f'wiper_{i}', mat, tube([p, p * .5 + q * .5 + [0, .012, 0], q * .8 + p * .2 + [0, .010, 0]], [.006, .005, .004], 6)); a, b = p * .72 + q * .28, q * 1.05 - p * .05; c.add(f'wiper_{i}', 'RUBBER', tube([a + [0, -.004, 0], b + [0, -.004, 0]], .0045, 6)); c.add(f'wiper_{i}', mat, tube([a + [0, .004, 0], b + [0, .004, 0]], .003, 5))
def mirror(c, node, x, y, z, w=.17, h=.11, d=.06, mat='PLASTIC', arm=.05):
    sg = 1 if x > 0 else -1; q = bevel(ext(rrect(w, h, .035), d, 0, (.72, .72)).translate((0, 0, 0)), .008, 3); c.add(node, mat, xf(q, None, (x + sg * (arm + w / 2), y, z)), ang=50); c.add(node, 'CHROME', xf(pZ(rrect(w - .02, h - .02, .028), -.003, .001), None, (x + sg * (arm + w / 2), y, z)), ao=False); c.add(node, mat, tube([(x - sg * .02, y - .03, z + .02), (x + sg * arm * .7, y - .02, z + .02), (x + sg * (arm + .03), y, z + .02)], .013, 8))
def seatnodes(c, front, rear=None, x=.36, xr=.34):
    for n, X, q in (('seat_FL', x, front), ('seat_FR', -x, front), ('seat_RL', xr, rear), ('seat_RR', -xr, rear)):
        if q: c.A.node(n, (X, *q), 'body')
def doors(c, D, node_names=('door_FL', 'door_FR', 'door_RL', 'door_RR'), hy=.62, card='VINYL', cardz=-.045, seal='RUBBER', frame=None, handle='CHROME', crank=True, hstyle='old', x0=.30, cardy=None):
    """D: [(door polygon, window polygon(s), hinge z, handle (z, y))] front first"""
    for i, (dp, wps, hz, hn) in enumerate(D):
        for sg in (1, -1):
            n = node_names[i * 2 + (0 if sg > 0 else 1)]; X = lambda p: pX(p, x0, 2) if sg > 0 else pX(p, -2, -x0); p0 = c.hit((sg * 2, hy, hz), (-sg, 0, 0)); c.A.node(n, (p0[0] - sg * .03, hy, hz), 'body', extras={'hinge': 'y', 'open': -sg * 1.15}); d = c.panel(lambda e: X(dp.buffer(e, join_style=2))); wins = wps if isinstance(wps, list) else [wps]
            for w in wins: d = d - X(w); c.glass(n, X, w, 'GLASS', seal, frame=frame)
            c.skin(n, 'PAINT', d); lim = dp.buffer(-.022).difference(unary_union([w.buffer(.012) for w in wins])).intersection(sbox(-9, .0, 9, cardy or min(w.bounds[1] for w in wins) - .012)); cd = c.band(-.0205, cardz) ^ X(lim); c.skin(n, card, cd, uv=.5); zc, yc = hn; b = dp.bounds; mid = (b[0] + b[2]) / 2
            ip = c.hit((0, .70, mid), (sg, 0, 0)) if False else None; xi = p0[0] - sg * (-cardz + .012); c.add(n, 'VINYL', bevel(cbox(.055, .045, .30, (xi - sg * .018, .665, mid - .03)), .012, 3), ang=50); c.add(n, 'CHROME', tube([(xi + sg * .01, .735, mid + .20), (xi - sg * .018, .735, mid + .17), (xi - sg * .018, .735, mid + .11)], .006, 8))
            if crank: k = f'crank_{n[5:]}'; c.A.node(k, (xi - sg * .004, .60, mid + .14), n); c.add(k, 'CHROME', cyl(.016, .018, 'x', (xi - sg * .006, .60, mid + .14), 16)); c.add(k, 'CHROME', tube([(xi - sg * .014, .60, mid + .14), (xi - sg * .02, .60, mid + .04)], .0055, 8)); c.add(k, 'PLASTIC', cyl(.011, .03, 'x', (xi - sg * .032, .60, mid + .04), 14))
            h0 = c.hit((sg * 2, yc, zc), (-sg, 0, 0)); 
            if hstyle == 'old': c.add(n, 'CHROME', bevel(cbox(.014, .020, .135, (h0[0] + sg * .026, yc, zc)), .006, 3), ang=50); [c.add(n, 'CHROME', bevel(cbox(.03, .026, .03, (h0[0] + sg * .010, yc, zc + q)), .006, 2)) for q in (-.055, .055)]
            else: c.strip(n, 'PLASTIC', rrect(.17, .052, .024, zc, yc), X, .002, -.002); c.add(n, 'PAINT' if hstyle == 'paint' else 'PLASTIC', bevel(cbox(.016, .030, .15, (h0[0] + sg * .020, yc + .004, zc)), .007, 3), ang=50); [c.add(n, 'PLASTIC', cbox(.02, .018, .018, (h0[0] + sg * .006, yc, zc + q))) for q in (-.058, .058)]
def tailpipe(c, x, y, z, L=.35, r=.021): c.add('body', 'IRON', tube([(x, y, z + L), (x, y, z)], r, 14, caps=False)); c.add('body', 'IRON', tube([(x, y, z), (x, y, z + L * .9)], r - .004, 14, caps=True)); c.add('body', 'IRON', rbox(.26, .11, .42, .05, (x * .7, y + .02, z + L + .2)))
def gutter(c, sg, pl, r=.0055, mat='CHROME', node='body'):
    P = []
    for z, y in pl:
        h = c.hit((sg * 2, y, z), (-sg, 0, 0))
        if h is not None and abs(h[0]) > .4: P.append(h + [sg * .002, .002, 0])
    P = A_(P); P[1:-1] = P[1:-1] * .5 + (P[:-2] + P[2:]) * .25; c.add(node, mat, tube(P, r, 7), ang=60)
def floorpan(c, y0, z0, z1, w=.62, tunnel=True, mat='CARPET'):
    c.add('body', mat, cbox(w * 2, .012, z1 - z0, (0, y0, (z0 + z1) / 2)), uv=.5)
    if tunnel: c.add('body', mat, bevel(cbox(.20, .16, z1 - z0, (0, y0 + .06, (z0 + z1) / 2)), .05, 3), uv=.5, ang=50)
    c.add('body', 'IRON', cbox(w * 2 - .1, .03, z1 - z0 + .5, (0, y0 - .045, (z0 + z1) / 2))); c.add('body', 'IRON', tube([(-.12, y0 - .075, z1 + .6), (-.12, y0 - .075, z0 - .6)], .022, 10))
    for sg in (-1, 1): c.add('body', 'RUBBER', bevel(cbox(.40, .010, .55, (sg * .36, y0 + .012, z1 - .36)), .004, 1)); c.add('body', 'RUBBER', bevel(cbox(.42, .010, .34, (sg * .34, y0 + .012, z0 + .32)), .004, 1))
def pedals(c, x, y, z):
    for i, (dx, w) in enumerate(((.10, .05), (0, .055), (-.10, .035))): c.add('body', 'RUBBER', xf(bevel(cbox(w, .06 if i < 2 else .13, .012), .004, 2), rot((1, 0, 0), -35), (x + dx, y, z))); c.add('body', 'IRON', tube([(x + dx, y + .02, z + .01), (x + dx, y + .18, z + .12)], .007, 6))
def cover(c, S, y0, y1): return None
def common_cut(c, S, hood, trunk=None, trunk_y=.8, hoodz=None):
    """hood and boot lid as loose panels"""
    hz = max(p[1] for p in hood.exterior.coords); b = hood.bounds; h = c.panel(lambda e: pY(hood.buffer(e, join_style=2), S['hoody'], 2)); c.A.node('hood', (0, c.hit((0, 2, b[1] + .02), (0, -1, 0))[1], b[1]), 'body', extras={'hinge': 'x', 'open': -.95}); c.skin('hood', 'PAINT', h)
    if trunk is not None: b = trunk.bounds; t = c.panel(lambda e: pY(trunk.buffer(e, join_style=2), trunk_y - e, 2)); c.A.node('trunk', (0, c.hit((0, 2, b[3] - .02), (0, -1, 0))[1], b[3]), 'body', extras={'hinge': 'x', 'open': 1.0}); c.skin('trunk', 'PAINT', t)
def wheels(c, n, p, kind, R, W, rr, sg, tread=True):
    if n == 'wheel_FL': c.A.node(n, p); wheel(c.A, n, kind, R, W, rr, 1, tread)
    else: c.A.node(n, p); c.A.clone(n + '_m', 'wheel_FL', p, n, sg < 0)
def finish(c, OUT, rays=20, x=None):
    c.skin('body', 'PAINT', c.body); t = time.time(); c.A.lift = .013; c.A.bake(5 if os.environ.get('FAST') else rays, .9, 1., ground=0., skip=('GLASS', 'GLASS_TINT', 'GLASS_REAR', 'LENS'), floor=.06, solo=('wheel_FL',)); n = c.A.save(f'{OUT}/{c.n}.glb'); print(c.n, 'tris', n, 'bake %.1f' % (time.time() - t), {k: sum(len(p[1]) // 3 for p in c.A.nodes[k]['parts']) for k in list(c.A.order)[:8]})
# ================================================================ Moskvich
def moskvich(OUT):
    zf, zr, R = 1.20, -1.20, .298; blue = (.012, .115, .56)
    side = curve([(1.80, .27), (1.88, .33), (1.915, .42)], 5) + curve([(1.93, .50), (1.958, .62), (1.962, .76), (1.945, .835)], 6) + curve([(1.915, .872), (1.70, .905), (1.30, .940), (.95, .965), (.60, .985), (0., .99), (-.8, .985), (-1.40, .975), (-1.75, .965), (-2.00, .955), (-2.12, .938)], 7) + [(-2.225, .872)] + curve([(-2.243, .856), (-2.238, .82), (-2.215, .70), (-2.225, .60), (-2.235, .52)], 6) + curve([(-2.20, .40), (-2.10, .33), (-1.80, .29)], 5) + [(-.9, .215), (.9, .215)]
    S = dict(side=side, belt=.99, zf=zf, zr=zr, wy=R, side_low=.24, plan=[(1.97, 0), (1.965, .40), (1.935, .66), (1.86, .742), (1.60, .766), (1.0, .775), (0, .778), (-1.0, .775), (-1.6, .762), (-2.10, .725), (-2.215, .66), (-2.235, .40), (-2.24, 0)], rplan=.07, tuck=[(.18, .075), (.26, .050), (.40, .018), (.60, .002), (.70, .0), (.80, .004), (.875, .012), (.93, .030), (1.0, .050), (1.5, .06)],
        gh=curve([(.80, .90), (.70, .985)], 2)[:-1] + curve([(.70, .985), (.47, 1.20), (.235, 1.405)], 6)[:-1] + curve([(.235, 1.405), (.06, 1.452), (-.35, 1.478), (-.80, 1.462), (-1.04, 1.420)], 8)[:-1] + curve([(-1.04, 1.420), (-1.24, 1.20), (-1.44, .985)], 5) + [(-1.50, .90)], rghp=.05, ghw=(.985, .695, .30), ghplan=[(-1.6, .655), (-1.2, .685), (-.4, .700), (.3, .695), (.75, .672)], crown=.028, bow=.16, bowr=.10, rcrown=.075, r=(.035, .075), nosebow=.0, hoody=.80, cowlz=.735, rjoin=.018, zmid=-.4,
        bump=lambda x, z: .011 * sm(.36, .30, x) * sm(.74, .95, z) * sm(1.95, 1.80, z) + .0 * x, mats=dict(PAINT=pbr(blue, .28, .25)), imgs=dict(PLATE=plate_tex('СВ 4077 ЛГ'), GAUGE=gauge_tex('old'), DECAL=text_tex('НАС НЕ ДОГОНЯТ!', 2048, 200, slant=.42), SCRIPT=text_tex('Московец', 512, 96, (225, 228, 232), .3)))
    S['mats']['SCRIPT'] = dict(**pbr((1, 1, 1), .25), alphaMode='BLEND'); S['mats']['DECAL'] = dict(**pbr((1, 1, 1), .5), alphaMode='BLEND'); c = Car('moskvich', S); A = c.A; A.node('body'); F = lambda p: pZ(p, .9, 3); B = lambda p: pZ(p, -3, -.9)
    # glass
    ws = rnd(poly([(-.625, 1.022), (.625, 1.022), (.535, 1.395), (-.535, 1.395)]), .05, False); rw = rnd(poly([(-.585, 1.035), (.585, 1.035), (.50, 1.385), (-.50, 1.385)]), .06, False)
    c.arches(.365, .50, lip=.022, flat=.30)
    df = poly(curve([(.625, .265), (.632, .50), (.625, .80), (.605, .985)], 5) + [(.60, 1.03), (.245, 1.372), (.20, 1.405), (-.20, 1.432), (-.268, 1.434), (-.268, .265)]); cw = c.S['wy']; arc = [(zr + math.cos(math.radians(a)) * .395, cw + math.sin(math.radians(a)) * .395) for a in range(-4, 68, 8)]; dr = poly([(-.268, .265), (-.268, 1.434), (-.70, 1.428), (-.90, 1.405), (-.955, 1.33), (-1.045, .97), (-1.05, .70)] + arc[::-1])
    wf1 = rnd(poly([(.535, 1.022), (.27, 1.284), (.27, 1.022)]), .012, False); wf2 = rnd(poly([(.232, 1.022), (.232, 1.318), (.19, 1.358), (.14, 1.372), (-.225, 1.392), (-.225, 1.022)]), .018, False); wr1 = rnd(poly([(-.312, 1.022), (-.312, 1.392), (-.66, 1.386), (-.70, 1.022)]), .018, False); wr2 = rnd(poly([(-.735, 1.022), (-.70, 1.382), (-.86, 1.366), (-.905, 1.31), (-.985, 1.022)]), .018, False)
    fz = lambda p: pZ(p, -.05, 1.2); bz = lambda p: pZ(p, -2, -.75); c.cut(fz(ws)); c.cut(bz(rw)); c.glass('body', fz, ws, 'GLASS', 'RUBBER', .014, .006, frame=.009, wframe=.010); c.glass('body', bz, rw, 'GLASS', 'RUBBER', .014, .006, frame=.009, wframe=.010)
    doors(c, [(df, [wf1, wf2], .60, (-.165, .845)), (dr, [wr1, wr2], -.285, (-.845, .845))], frame=.006)
    hood = rnd(poly([(-.655, .745), (.655, .745), (.690, 1.90), (.60, 2.05), (-.60, 2.05), (-.690, 1.90)]), .03, False); trunk = rnd(poly([(-.625, -1.500), (.625, -1.500), (.655, -2.10), (.655, -2.4), (-.655, -2.4), (-.655, -2.10)]), .03, False); common_cut(c, S, hood, trunk, .866)
    # front
    gr = rnd(rrect(1.392, .232, .055, 0, .690), 0); c.cut(F(gr) ^ cbox(4, 4, 1, (0, 1, 2.0 - .08))); c.strip('body', 'CHROME', ring(gr, .016, -.006), F, .013, -.02); c.add('body', 'PLASTIC', (c.band(-.075, -.085) ^ F(gr.buffer(.03)))); c.add('body', 'PLASTIC', (c.sk.solid(-.004) - c.sk.solid(-.08)) ^ F(ring(gr, .006, .0005)))
    for sg in (-1, 1):
        hl = rrect(.262, .168, .040, sg * .535, .690); c.skin('body', 'STEEL', c.band(-.004, -.030) ^ F(ring(hl, .010, 0))); c.skin('body', 'REFLECTOR', c.band(-.055, -.062) ^ F(hl)); c.skin('body', 'REFLECTOR', c.band(-.012, -.060) ^ F(ring(hl, 0, -.004))); c.skin('body', 'LENS', c.band(-.004, -.011) ^ F(hl), ao=False); c.add('body', 'LAMP_HEAD', Manifold.sphere(.030, 20).scale((1, 1, .6)).translate((sg * .535, .690, c.hit((sg * .535, .69, 3), (0, 0, -1))[2] - .048))); [c.add('body', 'STEEL', torus(.045, .003, 'z', (sg * .535, .69, c.hit((sg * .535, .69, 3), (0, 0, -1))[2] - .035), 28, 6), ang=60)]
        wp = c.hit((sg * .395, .60, 3), (0, 0, -1)) + [0, 0, -.004]; c.add('body', 'PLASTIC', cyl(.012, .02, 'z', tuple(wp), 14)); c.add('body', 'PLASTIC', tube([wp + [0, 0, .008], wp + [sg * .06, .05, .012], wp + [sg * .13, .085, .009]], .004, 6)); c.add('body', 'RUBBER', tube([wp + [sg * .075, .052, .006], wp + [sg * .215, .118, .000]], .0042, 6))
        ind = rrect(.10, .062, .012, sg * .672, .495); clr = rrect(.075, .062, .008, sg * .578, .495); wrap = lambda p: pZ(p, 1.4, 3); c.skin('body', 'LAMP_IND', c.band(.020, -.006) ^ wrap(ind)); c.skin('body', 'LAMP_REV', c.band(.018, -.006) ^ wrap(clr)); c.skin('body', 'CHROME', c.band(.010, -.004) ^ wrap(ring(unary_union([ind, clr]).envelope, .008, .0)))
    for k in range(9): y = .598 + k * .023; c.skin('body', 'PLASTIC', c.band(-.018, -.055) ^ F(sbox(-.385, y - .0045, .385, y + .0045)))
    for k in range(13): x = (k - 6) * .058; c.skin('body', 'PLASTIC', c.band(-.024, -.050) ^ F(sbox(x - .003, .585, x + .003, .795)))
    c.skin('body', 'STEEL', c.band(-.012, -.018) ^ F(sbox(-.385, .686, .385, .690)))
    sh = rnd(poly([(-.034, .728), (.034, .728), (.036, .690), (.026, .655), (0, .640), (-.026, .655), (-.036, .690)]), .008, False); c.skin('body', 'CHROME', c.band(.006, -.020) ^ F(sh.buffer(.006))); c.skin('body', 'BADGE', c.band(.009, .002) ^ F(sh.buffer(-.001))); A.mat('BADGE', **pbr((.55, .02, .02), .2)); c.skin('body', 'CHROME', c.band(.011, .006) ^ F(unary_union([stroke([(-.018, .672), (-.018, .705), (0, .688), (.018, .705), (.018, .672)], .005)])))
    # bumpers
    def bumper(front):
        sg = 1 if front else -1; pl = [(x, z) for z, x in S['plan']]; y = .438 if front else .470; xs = np.linspace(-.70, .70, 41); C = []
        for x in xs: h = c.hit((x, y + (.02 if front else .06), sg * 3), (0, 0, -sg)); C.append([x, y, h[2] + sg * .060])
        C = A_(C); w = np.convolve(np.pad(C[:, 2], 4, 'edge'), np.ones(9) / 9, 'valid'); C[:, 2] = w; e = C[-1].copy(); m = A_([1., 1, 1]); C = np.vstack([[[-.775, y, e[2] - sg * .065]], C, [[.775, y, e[2] - sg * .065]]]); sec = [(-.050, -.014), (-.050, .006), (-.036, .016), (-.012, .020), (.012, .020), (.036, .016), (.050, .006), (.050, -.014), (.044, -.014), (.044, .002), (0, .012), (-.044, .002), (-.044, -.014)]
        t, X, Y = frames(C, (0, 1, 0)); P, T = tube(C, 1., up=(0, 1, 0), sec=[(-b * sg, a) for a, b in sec]); T = T[:, ::-1] if front else T; c.add('body', 'CHROME', (P, T), ang=50)
        for sx in (-1, 1): c.add('body', 'RUBBER', bevel(cbox(.065, .112, .11, (sx * .775, y, e[2] - sg * .085)), .018, 3), ang=50); xo = sx * (.345 if front else .39); zz = np.interp(xo, C[:, 0], C[:, 2]); c.add('body', 'RUBBER', bevel(cbox(.046, .185, .062, (xo, y + .004, zz + sg * .018)), .016, 3), ang=50); c.add('body', 'IRON', cbox(.05, .05, .20, (sx * .45, y, zz - sg * .10)))
        return C
    bumper(True); bumper(False)
    pf = rrect(.52, .11, .004, 0, .445); z0 = 2.045; A.add('body', 'PLATE', pZ(pf, z0, z0 + .004), uvf=lambda C, n: np.stack([.5 - C[..., 0] / .52 * -1 * -1 * -1, .5 - (C[..., 1] - .445) / .11], -1) if False else np.stack([.5 + C[..., 0] / .52, .5 - (C[..., 1] - .445) / .11], -1)); c.add('body', 'IRON', pZ(rrect(.53, .12, .004, 0, .445), z0 - .012, z0))
    c.add('body', 'PLASTIC', c.band(.001, -.03) ^ F(rrect(.46, .055, .01, 0, .335)))
    # rear
    bandp = ring(rrect(1.36, .150, .030, 0, .776), .006, -.006); c.strip('body', 'CHROME', bandp, B, .006, -.004)
    for sg in (-1, 1):
        o = sg * .49; hs = rrect(.312, .094, .016, o, .782); c.cut(B(hs) ^ cbox(4, 4, 1, (0, 1, -2.7))); c.skin('body', 'PLASTIC', c.band(.010, -.03) ^ B(ring(hs, .006, 0))); c.skin('body', 'REFLECTOR', c.band(-.024, -.030) ^ B(hs)); xs = [(.156, .010, 'LAMP_IND'), (.006, -.10, 'LAMP_TAIL'), (-.104, -.154, 'LAMP_TAIL')]
        for a, b, m in xs: q = sbox(min(o + sg * a, o + sg * b), .738, max(o + sg * a, o + sg * b), .826); c.skin('body', m, c.band(.014, -.004) ^ B(q.buffer(-.001)))
        for k in range(7): x = o + sg * (.14 - k * .046); c.skin('body', 'LENS', c.band(.0165, .013) ^ B(sbox(x - .0014, .742, x + .0014, .822)), ao=False)
    c.skin('body', 'PLASTIC', c.band(.018, -.002) ^ B(rrect(.150, .056, .010, .505, .652))); c.skin('body', 'LAMP_REV', c.band(.024, .010) ^ B(rrect(.130, .038, .008, .505, .652)))
    zp = c.hit((0, .66, -3), (0, 0, 1))[2] - .012; A.add('body', 'PLATE', pZ(rrect(.52, .11, .004, 0, .668), zp - .004, zp), uvf=lambda C, n: np.stack([.5 - C[..., 0] / .52, .5 - (C[..., 1] - .668) / .11], -1)); c.add('body', 'IRON', pZ(rrect(.53, .12, .004, 0, .668), zp, zp + .008)); 
    for sg in (-1, 1): c.add('body', 'CHROME', bevel(cbox(.035, .022, .035, (sg * .15, .742, zp - .008)), .006, 2)); 
    c.add('trunk', 'CHROME', cyl(.013, .012, 'z', (0, .858, c.hit((0, .858, -3), (0, 0, 1))[2] - .004), 18)); c.add('body', 'CHROME', tube([(0, .828, zp - .01), (0, .785, zp - .022)], .008, 10))
    c.decal('trunk', 'DECAL', B, .40, -.34, .898, .938, out=.002) if False else None
    D = lambda p: pY(p, .85, 2); Pt = c.band(.0022, .0004)   # slogan sits on the rear edge of the lid, read from behind
    def lid(mat, x0, x1, y0, y1): P, T = pt(Pt ^ pZ(sbox(min(x0, x1), y0, max(x0, x1), y1), -3, -2.05)); C = P[T]; fn = np.cross(C[:, 1] - C[:, 0], C[:, 2] - C[:, 0]); fn /= np.linalg.norm(fn, axis=1, keepdims=True) + 1e-12; T = T[c.f(C.mean(1) + fn * .004) > c.f(C.mean(1)) + .003]; c.skin('trunk', mat, (P, T), uvf=lambda C, n: np.stack([(C[..., 0] - x0) / (x1 - x0), (y1 - C[..., 1]) / (y1 - y0)], -1), ao=False)
    lid('DECAL', .400, -.330, .876, .930); lid('SCRIPT', -.370, -.575, .884, .916)
    # sides
    for sg in (1, -1):
        X = (lambda p: pX(p, .5, 2)) if sg > 0 else (lambda p: pX(p, -2, -.5)); c.strip('body', 'CHROME', sbox(.70, .868, 1.86, .876), X, .005, -.002); c.strip('body', 'CHROME', sbox(-2.12, .868, -1.10, .876), X, .005, -.002); c.strip('door_FL' if sg > 0 else 'door_FR', 'CHROME', sbox(-.255, .868, .60, .876), X, .005, -.002); c.strip('door_RL' if sg > 0 else 'door_RR', 'CHROME', sbox(-1.03, .868, -.282, .876), X, .005, -.002)
        c.strip('body', 'LAMP_IND', rrect(.055, .024, .010, 1.70, .835), X, .012, -.002); c.strip('body', 'PLASTIC', sbox(-.80, .235, .80, .275), X, .002, -.004); gutter(c, sg, curve([(.655, 1.0), (.30, 1.345), (.20, 1.418), (.10, 1.436), (-.35, 1.452), (-.80, 1.440), (-.95, 1.415)], 7))
        mirror(c, 'door_FL' if sg > 0 else 'door_FR', sg * .705, 1.055, .40, .165, .105); c.add('body', 'RUBBER', bevel(cbox(.19, .20, .008, (sg * .635, .20, zr - .40)), .003, 1)); c.add('body', 'RUBBER', bevel(cbox(.17, .15, .008, (sg * .635, .22, zf - .40)), .003, 1))
    k = c.hit((.735, .80, -1.55), (-1, 0, 0)); c.strip('body', 'PAINT', circ(.062, -1.62, .765), lambda p: pX(p, -2, -.5), .004, -.004); c.add('body', 'RUBBER', tube(curve([(.30, .43, -2.29), (.305, .30, -2.30), (.33, .13, -2.31), (.325, .02, -2.30)], 6), 1., sec=[(-.02, -.004), (.02, -.004), (.02, .004), (-.02, .004)], up=(0, 0, 1)))
    c.add('body', 'IRON', tube([(0, .36, -2.02), (0, .355, -2.30), (0, .385, -2.345)], [.02, .017, .013], 12)); c.add('body', 'IRON', Manifold.sphere(.025, 20).translate((0, .405, -2.35))); A.mat('BLUEBAR', **pbr((.02, .13, .42), .5, .3)); c.add('body', 'BLUEBAR', tube([(-.30, .37, -2.10), (-.16, .33, -2.22), (.16, .33, -2.22), (.30, .37, -2.10)], .016, 10)); c.add('body', 'BLUEBAR', cbox(.09, .11, .01, (0, .32, -2.26))); tailpipe(c, -.42, .245, -2.28); wipers(c, (.33, -.13), 'STEEL', w=.40); c.add('body', 'CHROME', tube([(-.62, 1.0, .74), (-.66, 1.22, .70), (-.71, 1.75, .62)], [.005, .003, .0018], 6))
    # cabin
    floorpan(c, .262, -1.02, .80, .64); sy, sz = .470, -.16
    for sg in (1, -1): seat(A, 'body', sg * .355, sy, sz, .49, .50, 18, head=True)
    bench(A, 'body', .475, -.90, 1.22, .50, 24, heads=0); seatnodes(c, (.555, -.10), (.555, -.86), .355, .33)
    dash = poly(curve([(.70, .985), (.56, .975), (.475, .93), (.455, .86)], 5) + curve([(.470, .80), (.50, .70), (.60, .66)], 4) + [(.76, .66), (.76, .98)]); d = pX(dash, -.70, .70) ^ c.sk.solid(-.024); d = d - pZ(rrect(.47, .125, .012, .345, .868), .30, .52); c.add('body', 'VINYL', bevel(d, .010, 2, 40), ang=50, uv=.5); c.add('body', 'WOOD', pZ(rrect(.52, .075, .008, -.33, .865), .452, .464)); c.add('body', 'CHROME', pZ(ring(rrect(.52, .075, .008, -.33, .865), .004, 0), .450, .466)); c.add('body', 'CHROME', pZ(ring(rrect(.47, .125, .012, .345, .868), .004, -.002), .448, .475))
    gauges(A, .345, .868, .505, .46, .13, 4, [('speed', .23, .5, .042, 225, -45), ('fuel', .62, .5, .030, 210, -30), ('temp', .87, .5, .024, 210, -30)]); steering(A, .345, .845, .285, .200, 32); c.add('body', 'PLASTIC', bevel(cbox(.19, .062, .05, (0, .775, .455)), .006, 2)); c.add('body', 'CHROME', pZ(ring(rrect(.17, .044, .004, 0, .775), .003, 0), .426, .432)); [c.add('body', 'CHROME', cyl(.011, .022, 'z', (q, .775, .424), 18)) for q in (-.075, .075)]; A.mat('RADIO', **pbr((.95, .55, .15), .4)); c.add('body', 'RADIO', cbox(.10, .018, .003, (0, .780, .429)))
    for x in (-.06, .06): c.add('body', 'PLASTIC', bevel(cbox(.10, .05, .03, (x, .845, .458)), .005, 2)); [c.add('body', 'IRON', cbox(.09, .003, .012, (x, .828 + q * .011, .440))) for q in range(4)]
    A.node('shifter', (0, .40, .26), 'body'); c.add('shifter', 'STEEL', tube(curve([(0, .40, .26), (0, .52, .235), (0, .62, .17)], 4), .006, 8)); c.add('shifter', 'PLASTIC', Manifold.sphere(.021, 20).translate((0, .632, .165))); c.add('body', 'RUBBER', lathe([(.0, .0), (.075, 0), (.066, .022), (.052, .022), (.050, .04), (.034, .042), (.03, .062), (0, .064)], 'y', 28, (0, .365, .26))); c.add('body', 'PLASTIC', tube([(-.0, .40, -.10), (0, .43, .02), (0, .455, .06)], .009, 8)); pedals(c, .345, .36, .66)
    A.node('rearmirror', (0, 1.35, .22), 'body'); c.add('rearmirror', 'PLASTIC', bevel(cbox(.22, .058, .022, (0, 1.325, .185)), .009, 3), ang=50); c.add('rearmirror', 'CHROME', cbox(.206, .046, .002, (0, 1.325, .173)), ao=False); c.add('rearmirror', 'STEEL', tube([(0, 1.39, .22), (0, 1.33, .20)], .006, 8)); [c.add('body', 'HEADLINER', bevel(cbox(.36, .012, .13, (sg * .33, 1.385, .16)), .005, 2)) for sg in (-1, 1)]
    c.add('body', 'CARPET', cbox(1.30, .012, .34, (0, 1.00, -1.23)), uv=.5); c.add('body', 'IRON', cbox(1.36, .50, .012, (0, .66, .79))); c.add('body', 'IRON', cbox(1.30, .55, .012, (0, .70, -1.33)))
    # engine bay
    c.add('body', 'IRON', rbox(.30, .34, .52, .03, (0, .62, 1.30))); c.add('body', 'STEEL', rbox(.17, .09, .46, .02, (.02, .82, 1.30))); c.add('body', 'IRON', cyl(.14, .07, 'y', (-.20, .86, 1.36), 32)); c.add('body', 'PLASTIC', rbox(.18, .19, .24, .01, (-.48, .78, 1.02))); c.add('body', 'IRON', cbox(.70, .36, .05, (0, .66, 1.70)))
    for n, x, z, sg in (('wheel_FL', .635, zf, 1), ('wheel_FR', -.635, zf, -1), ('wheel_RL', .635, zr, 1), ('wheel_RR', -.635, zr, -1)): wheels(c, n, (x, R, z), 'hubcap', R, .160, .168, sg)
    finish(c, OUT)
# ================================================================ modern cars (one builder, many recipes)
def cabin_modern(c, S, o, OUTLOD=False):
    A = c.A; fy = o.get('fy', .235); sy, sz = o['front']; rz = o.get('rear'); xs = o.get('xs', .37); z0, z1 = o.get('cab', (-1.45, .92)); hw = o.get('hw', .70); floorpan(c, fy, z0, z1, hw - .02, True); lv = o.get('slv', 2)
    for sg in (1, -1): seat(A, 'body', sg * xs, sy, sz, .52, .60, 20, True, 'SEAT', 'VINYL', lv)
    if rz: bench(A, 'body', rz[0], rz[1], hw * 1.84, .56, 24, heads=2, lv=lv)
    seatnodes(c, (sy + .085, sz + .06), (rz[0] + .085, rz[1] + .06) if rz else None, xs, .36)
    b = S['belt'] - .03; cz = S['cowlz']; dash = poly(curve([(cz + .10, b + .005), (cz - .12, b + .015), (cz - .30, b - .015), (cz - .345, b - .07)], 6) + curve([(cz - .335, b - .16), (cz - .28, b - .26), (cz - .12, b - .36)], 6) + [(cz + .10, b - .36)]); d = pX(dash, -hw, hw) ^ c.sk.solid(-.026); hood = pX(poly(curve([(cz - .37, b - .03), (cz - .36, b + .035), (cz - .22, b + .055), (cz - .08, b + .02)], 6) + [(cz - .1, b - .05)]), xs - .19, xs + .19); d = (d + hood) - pZ(rnd(rrect(.36, .145, .04, xs, b - .035), 0), cz - .6, cz - .27) - pZ(rrect(.20, .24, .015, 0, b - .20), cz - .6, cz - .315); A.add('body', 'VINYL', bevel(d, .008, 2, 45), ang=50, uv=.5)
    gauges(A, xs, b - .035, cz - .272, .36, .145, 10, [('speed', .72, .5, .050, 225, -45), ('rpm', .28, .5, .050, 225, -45)]); steering(A, xs, b - .10, cz - .50, .190, 26, 4, .014, old=False)
    A.add('body', 'WOOD', pX(poly([(cz - .352, b - .10), (cz - .346, b - .10), (cz - .338, b - .145), (cz - .344, b - .145)]), -hw + .08, xs - .22)); A.add('body', 'PLASTIC2', pZ(rrect(.196, .236, .014, 0, b - .20), cz - .322, cz - .316)); z = cz - .324
    for x in (-.048, .048): A.add('body', 'PLASTIC', bevel(cbox(.088, .052, .02, (x, b - .108, z)), .005, 2)); [A.add('body', 'IRON', cbox(.080, .003, .010, (x, b - .126 + q * .011, z - .010))) for q in range(4)]
    A.add('body', 'PLASTIC', bevel(cbox(.182, .052, .016, (0, b - .175, z)), .004, 2)); A.mat('RADIO', **pbr((.95, .35, .10), .4)); A.add('body', 'RADIO', cbox(.09, .016, .003, (0, b - .168, z - .009))); [A.add('body', 'PLASTIC2', cyl(.012, .022, 'z', (x, b - .178, z - .01), 18)) for x in (-.075, .075)]
    for x in (-.06, 0, .06): A.add('body', 'PLASTIC', cyl(.021, .022, 'z', (x, b - .24, z - .006), 24)); A.add('body', 'NEEDLE', cbox(.003, .016, .002, (x, b - .235, z - .018)))
    A.add('body', 'PLASTIC2', bevel(cbox(.17, .04, .05, (0, b - .295, z - .01)), .006, 2)); 
    if o.get('ash'):   # open ashtray with butts
        A.add('body', 'IRON', cbox(.10, .018, .06, (0, b - .300, z - .055)) - cbox(.09, .02, .05, (0, b - .290, z - .055))); A.mat('PAPER', **pbr((.86, .84, .78), .9)); A.mat('FILTER', **pbr((.72, .45, .20), .9)); r = np.random.default_rng(2)
        for i in range(9): p = A_([r.uniform(-.036, .036), b - .292, z - .055 + r.uniform(-.018, .018)]); a = r.uniform(0, 6.28); d_ = A_([math.cos(a), .35 + r.uniform(0, .8), math.sin(a)]); d_ /= np.linalg.norm(d_); A.add('body', 'FILTER', tube([p, p + d_ * .020], .0038, 7)); A.add('body', 'PAPER', tube([p + d_ * .020, p + d_ * .028], .0037, 7))
    sh = (0, fy + .16, cz - .55); A.node('shifter', sh, 'body'); A.add('shifter', 'VINYL', lathe([(0, 0), (.058, 0), (.040, .05), (.022, .10), (.014, .13), (0, .13)], 'y', 20, sh), ang=60); A.add('shifter', 'VINYL', xf(cushion(.042, .05, .048, 0, 2, .008), None, (0, sh[1] + .152, sh[2])), ang=70); A.add('body', 'VINYL', bevel(cbox(.19, .06, .55, (0, fy + .145, cz - .72)), .02, 3), ang=50); A.add('body', 'VINYL', tube([(0, fy + .19, cz - .98), (0, fy + .235, cz - .82), (0, fy + .245, cz - .74)], [.013, .013, .015], 10)); pedals(c, xs, fy + .10, cz - .10)
    mt = c.hit((0, 1.2, cz - .60), (0, 1, 0)); y = c.S['mirror'][0]; zz = c.S['mirror'][1]; A.node('rearmirror', (0, y + .03, zz + .02), 'body'); A.add('rearmirror', 'PLASTIC', bevel(cbox(.24, .062, .026, (0, y, zz)), .012, 3), ang=50); A.add('rearmirror', 'CHROME', cbox(.224, .048, .002, (0, y, zz - .0135)), ao=False); A.add('rearmirror', 'PLASTIC', tube([(0, y, zz + .01), (0, y + .05, zz + .05)], .008, 8))
    A.add('body', 'IRON', cbox(hw * 2 - .02, .55, .012, (0, .60, cz + .12))); A.node('beer', (0, fy + .02, rz[1] + .62 if rz else 0), 'body')
def modern(name, S, o, OUT, rays=16):
    zf, zr = S['zf'], S['zr']; R, Wt, rr = o['tyre']; S['wy'] = R; c = Car(name, S); A = c.A; A.node('body'); zF = o.get('zF', .9); zB = o.get('zB', -.9); F = lambda p: pZ(p, zF, 9); B = lambda p: pZ(p, -9, zB); fz = lambda p: pZ(p, o.get('wsz', -.05), 9); bz = lambda p: pZ(p, -9, o.get('rwz', -1.5)); tint = o.get('tint', 'GLASS'); hero = o.get('hero'); chrome = o.get('chrome', 'PLASTIC')
    c.arches(o.get('arch', R + .055), o['trk'] - Wt * .75, lip=o.get('lip', .018), flat=o.get('flat')); ws = o['ws']; rw = o.get('rw'); c.cut(fz(ws))
    c.glass('body', fz, ws, 'GLASS', 'PLASTIC', .022, .001)
    gate = o.get('gate'); gn = 'body'
    if gate is not None:
        t = c.panel(lambda e: bz(gate.buffer(e, join_style=2))); gn = 'trunk'; b = gate.bounds; A.node('trunk', (0, b[3] - .01, c.hit((0, b[3] - .03, -9), (0, 0, 1))[2] + .02), 'body', extras={'hinge': 'x', 'open': 1.25})
        if rw is not None: t = t - bz(rw)
        c.skin('trunk', 'PAINT', t); c.skin('trunk', 'PLASTIC2', c.band(-c.t - .0005, -.040) ^ bz(gate.buffer(-.03).difference(rw.buffer(.02)) if rw is not None else gate.buffer(-.03)))
    elif rw is not None: c.cut(bz(rw))
    if rw is not None: c.glass(gn, bz, rw, 'GLASS_REAR' if hero else tint, 'PLASTIC', .022, .001)
    doors(c, o['doors'], seal='PLASTIC', frame=o.get('wframe'), handle='PLASTIC', crank=False, hstyle=o.get('handles', 'flap'), x0=o.get('x0', .35), hy=o.get('hy', .62)) if o.get('doors') else None
    if tint != 'GLASS':
        for n in A.order:
            for p in A.nodes[n]['parts']: p[0] = tint if p[0] == 'GLASS' and n != 'body' else p[0]
    for q in o.get('quarter', []):
        for sg in (1, -1): X = (lambda p: pX(p, .35, 9)) if sg > 0 else (lambda p: pX(p, -9, -.35)); c.cut(X(q)); c.glass('body', X, q, tint, 'PLASTIC', .016, .001)
    for q, m, a, b in o.get('sidestrips', []):
        for sg in (1, -1):
            X = (lambda p: pX(p, .35, 9)) if sg > 0 else (lambda p: pX(p, -9, -.35))
            ds = [('door_FL' if sg > 0 else 'door_FR', o['doors'][0][0])] + ([('door_RL' if sg > 0 else 'door_RR', o['doors'][1][0])] if len(o['doors']) > 1 else []) if o.get('doors') else []; rest = q
            for n, dp in ds: c.strip(n, m, q.intersection(dp.buffer(-.004)), X, a, b); rest = rest.difference(dp.buffer(.004))
            c.strip('body', m, rest, X, a, b)
    if o.get('hood') is not None: common_cut(c, S, o['hood'], o.get('lid'), o.get('lidy', .8))
    # lamps -----------------------------------------------------
    F0, B0 = F, B; F = lambda p: pZ(p, o.get('zFl', zF), 9); B = lambda p: pZ(p, -9, o.get('zBl', zB))
    for sg in (1, -1):
        M = lambda p: affinity.scale(p, sg, 1, origin=(0, 0)); tgt = 'body'
        for hl in o.get('head', []):
            h = M(hl); c.cut(F(h) ^ (c.sk.solid(.02) - c.sk.solid(-.075))); c.skin(tgt, 'PLASTIC', c.band(-.075, -.082) ^ F(h.buffer(.004))); c.skin(tgt, 'PLASTIC2', c.band(-.006, -.076) ^ F(ring(h, .004, -.003))); c.skin(tgt, 'REFLECTOR', c.band(-.050, -.056) ^ F(h.buffer(-.004))); c.skin(tgt, 'LENS', c.band(.0005, -.005) ^ F(h.buffer(-.002)), ao=False)
            b = h.bounds; n = o.get('bulbs', 1); r = min(.052, (b[3] - b[1]) * .42)
            for k in range(n): x = b[0] + (b[2] - b[0]) * (k + .5) / n; y = (b[1] + b[3]) / 2; p = c.hit((x, y, 9), (0, 0, -1)); A.add(tgt, 'REFLECTOR', lathe([(r, .0), (r + .004, 0), (r * .62, -.030), (r * .3, -.040), (r * .3, -.036), (r * .6, -.026)], 'y', 28).rotate((90, 0, 0)).translate((x, y, p[2] - .014)), ang=60); A.add(tgt, 'LAMP_HEAD', Manifold.sphere(r * .40, 16).translate((x, y, p[2] - .040)))
        for p in o.get('ind', []): h = M(p); c.skin(tgt, 'LAMP_IND', c.band(.001, -.012) ^ F(h.buffer(-.001))); c.cut(F(h) ^ (c.sk.solid(.02) - c.sk.solid(-.012)))
        for p in o.get('fog', []): h = M(p); c.cut(F(h) ^ (c.sk.solid(.02) - c.sk.solid(-.04))); c.skin(tgt, 'REFLECTOR', c.band(-.026, -.04) ^ F(h)); c.skin(tgt, 'LENS', c.band(-.004, -.009) ^ F(h), ao=False)
        for p, m in o.get('tail', []):
            h = M(p); rg = h if gate is None else h.difference(gate.buffer(.004)); 
            for part, nd in ((rg, 'body'), (h.intersection(gate.buffer(-.004)) if gate is not None else None, 'trunk')):
                if part is None or part.is_empty or part.area < 1e-5: continue
                k = B(part) ^ (c.sk.solid(.02) - c.sk.solid(-.030))
                if nd == 'body': c.cut(k)
                c.skin(nd, m, c.band(.004, -.004) ^ B(part.buffer(-.0012))); c.skin(nd, 'REFLECTOR', c.band(-.024, -.030) ^ B(part))
    F, B = F0, B0; g = o.get('grille')
    if g is not None:
        gp, bars, gm = g; nd = 'hood' if o.get('hood') is not None and o.get('grillehood') else 'body'
        if nd == 'hood': 
            for p in A.nodes['hood']['parts']: pass
        c.cut(F(gp) ^ (c.sk.solid(.03) - c.sk.solid(-.06))); c.skin('body', 'PLASTIC', c.band(-.055, -.062) ^ F(gp.buffer(.006))); c.skin('body', 'PLASTIC', c.band(-.001, -.058) ^ F(ring(gp, .004, -.002))); b = gp.bounds
        for k in range(bars): y = b[1] + (b[3] - b[1]) * (k + 1) / (bars + 1); c.skin('body', gm, c.band(-.010, -.030) ^ F(sbox(b[0], y - .0035, b[2], y + .0035).intersection(gp)))
        if o.get('vbars'): [c.skin('body', gm, c.band(-.006, -.030) ^ F(sbox(x - .004, b[1], x + .004, b[3]).intersection(gp))) for x in np.linspace(b[0], b[2], o['vbars'] + 2)[1:-1]]
        c.skin('body', 'CHROME', c.band(.006, -.006) ^ F(ring(gp, o.get('gw', .012), -.001)))
        if o.get('badge'): bx, by, br = o['badge']; c.skin('body', 'CHROME', c.band(.006, -.032) ^ F(ring(circ(br, bx, by, 14), 0, -.007))); c.skin('body', 'CHROME', c.band(.005, -.032) ^ F(unary_union([stroke([(bx - br * .55, by - br * .5), (bx, by + br * .6), (bx + br * .55, by - br * .5)], .008), stroke([(bx - br * .3, by - br * .12), (bx + br * .3, by - br * .12)], .006)])))
    for p in o.get('intake', []): c.cut(F(p) ^ (c.sk.solid(.03) - c.sk.solid(-.06))); c.skin('body', 'PLASTIC', c.band(-.05, -.058) ^ F(p.buffer(.004))); b = p.bounds; [c.skin('body', 'PLASTIC', c.band(-.006, -.040) ^ F(sbox(b[0], y - .003, b[2], y + .003).intersection(p))) for y in np.arange(b[1] + .018, b[3] - .008, .020)]
    for (m, y0, y1, out), end in o.get('bstrip', []): # wrap-around bumper strips
        zc = zf + o.get('arch', R + .055) + .05 if end == 'f' else zr - o.get('arch', R + .055) - .05; q = cbox(9, y1 - y0, 9, (0, (y0 + y1) / 2, zc + 4.5 if end == 'f' else zc - 4.5)); c.skin('body', m, c.band(out, -.004) ^ q)
    for y, end in o.get('bseam', []): zc = zf + R if end == 'f' else zr - R; c.cut((c.sk.solid(.01) - c.sk.solid(-.012)) ^ cbox(9, .005, 9, (0, y, zc + 4.5 if end == 'f' else zc - 4.5)))
    for (py, rear) in o.get('plates', []):
        pz = c.hit((0, py, -9 if rear else 9), (0, 0, 1 if rear else -1))[2] + (0 if rear else o.get('pout', 0)); sg = -1 if rear else 1; nd = 'trunk' if rear and gate is not None else 'body'; A.add(nd, 'PLATE', pZ(rrect(.52, .11, .004, 0, py), min(pz + sg * .010, pz + sg * .014), max(pz + sg * .010, pz + sg * .014)), uvf=lambda C, n, sg=sg, py=py: np.stack([.5 + sg * C[..., 0] / .52, .5 - (C[..., 1] - py) / .11], -1)); A.add(nd, 'PLASTIC', pZ(rrect(.535, .125, .006, 0, py), min(pz - sg * .02, pz + sg * .010), max(pz - sg * .02, pz + sg * .010)))
    for sg in (1, -1):
        if o.get('mirrors'): mx, my, mz, mm = o['mirrors']; mirror(c, 'door_FL' if sg > 0 else 'door_FR', sg * mx, my, mz, .19, .125, .09, mm, .045)
        if o.get('rails'):
            C = [c.hit((sg * o['rails'][0], 3, z), (0, -1, 0)) for z in np.linspace(o['rails'][1], o['rails'][2], 16)]; C = A_(C) + [0, .030, 0]; C[0] -= [0, .028, 0]; C[-1] -= [0, .028, 0]; A.add('body', o.get('railm', 'PLASTIC'), tube(C, 1., sec=[(math.cos(t) * .013, math.sin(t) * .009) for t in np.linspace(0, 6.28, 11)[:-1]]), ang=60); [A.add('body', 'PLASTIC', cbox(.022, .036, .06, tuple(C[k] - [0, .018, 0]))) for k in (5, 10)]
    if o.get('front'): cabin_modern(c, S, o)
    if o.get('exhaust'): tailpipe(c, *o['exhaust'])
    if o.get('wipers'): wipers(c, o['wipers'], w=o.get('wlen', .55))
    if o.get('extra'): o['extra'](c, S, o)
    tk = o['trk']
    for n, x, z, sg in (('wheel_FL', tk, zf, 1), ('wheel_FR', -tk, zf, -1), ('wheel_RL', tk, zr, 1), ('wheel_RR', -tk, zr, -1)): wheels(c, n, (x, R, z), o['wheel'], R, Wt, rr, sg, bool(hero))
    finish(c, OUT, rays); return c
def mirp(pts): return Polygon(pts + [(-x, y) for x, y in pts[::-1]]).buffer(0)
def audi(OUT):
    zf, zr, R = 1.3085, -1.3085, .316; sage = (.205, .285, .215)
    side = curve([(1.95, .185), (2.10, .20), (2.165, .27), (2.198, .38), (2.205, .47), (2.192, .56), (2.172, .64), (2.142, .715), (2.075, .762), (1.75, .822), (1.40, .872), (1.05, .912), (.80, .930)], 6)[:-1] + curve([(.80, .930), (0, .952), (-1.0, .965), (-1.9, .965), (-2.13, .955)], 6)[:-1] + curve([(-2.13, .955), (-2.205, .90), (-2.232, .78), (-2.245, .62), (-2.272, .55), (-2.280, .45), (-2.262, .33), (-2.18, .235), (-2.0, .21)], 6) + [(-1.0, .175), (1.0, .165)]
    gh = curve([(1.12, .86), (.99, .915), (.62, 1.135), (.24, 1.335)], 7)[:-1] + curve([(.24, 1.335), (.02, 1.392), (-.40, 1.418), (-1.0, 1.408), (-1.55, 1.372), (-1.88, 1.325)], 8)[:-1] + curve([(-1.88, 1.325), (-1.985, 1.255), (-2.08, 1.10), (-2.165, .945), (-2.19, .85)], 7)
    S = dict(side=side, belt=.955, zf=zf, zr=zr, wy=R, side_low=.20, plan=[(2.205, 0), (2.195, .30), (2.150, .52), (2.05, .68), (1.85, .785), (1.50, .840), (.90, .862), (0, .8665), (-1.0, .862), (-1.6, .842), (-2.0, .785), (-2.18, .68), (-2.255, .48), (-2.276, .25), (-2.28, 0)], rplan=.12, tuck=[(.15, .095), (.22, .055), (.32, .024), (.45, .008), (.60, .0), (.72, .001), (.80, .008), (.87, .024), (.93, .050), (1.0, .085), (1.5, .10)],
        gh=gh, rghp=.05, ghw=(.93, .742, .30), tumble2=.12, ghplan=[(-2.3, .600), (-2.0, .650), (-1.5, .705), (-.8, .735), (0, .742), (.6, .725), (1.1, .69)], crown=.055, bow=.20, bowr=.13, rcrown=.055, r=(.060, .072), nosebow=0., hoody=.55, cowlz=.92, rjoin=.022, zmid=-.8, mirror=(1.245, .29), h=.018,
        mats=dict(PAINT=pbr(sage, .30, .35), SEAT=pbr((.17, .165, .15), .95)), imgs=dict(PLATE=plate_tex('СВ 1312 ГЛ'), GAUGE=gauge_tex('new')))
    arc = lambda z0, r, a, b, n=9: [(z0 + math.cos(math.radians(t)) * r, R + math.sin(math.radians(t)) * r) for t in np.linspace(a, b, n)]
    ws = rnd(mirp([(0, .952), (.660, .952), (.525, 1.330), (0, 1.350)]), .05, False); rw = rnd(mirp([(0, .985), (.575, .985), (.500, 1.265), (0, 1.285)]), .05, False); gate = rnd(mirp([(0, .600), (.565, .600), (.625, .70), (.632, .95), (.545, 1.300), (.50, 1.325), (0, 1.338)]), .03, False)
    df = poly(curve([(.810, .235), (.818, .50), (.805, .80), (.775, .925)], 6) + curve([(.70, .985), (.40, 1.165), (.17, 1.292)], 5) + curve([(.10, 1.322), (-.10, 1.352), (-.315, 1.362)], 4) + [(-.315, .235)]); dr = poly([(-.315, .235), (-.315, 1.362)] + curve([(-.70, 1.362), (-1.00, 1.350), (-1.085, 1.325)], 4) + curve([(-1.13, 1.20), (-1.165, .97), (-1.13, .82)], 5) + arc(zr, .425, 62, 6, 8) + [(-.86, .235)])
    wf = rnd(poly([(.655, .965), (.40, 1.128), (.175, 1.256), (.09, 1.290), (-.10, 1.317), (-.268, 1.325), (-.268, .965)]), .02, False); wr = rnd(poly([(-.362, .967), (-.362, 1.327), (-.70, 1.327), (-.98, 1.315), (-1.04, 1.295), (-1.115, .969)]), .02, False); wq = rnd(poly([(-1.215, .972), (-1.145, 1.300), (-1.45, 1.285), (-1.72, 1.255), (-1.80, 1.215), (-1.945, .978)]), .03, False)
    hood = rnd(Polygon([(-.655, .985), (0, 1.02), (.655, .985), (.700, 1.40), (.690, 1.80), (.640, 2.02), (.36, 2.105), (0, 2.12), (-.36, 2.105), (-.640, 2.02), (-.690, 1.80), (-.700, 1.40)]), .04, False)
    hl = rnd(poly([(.345, .580), (.345, .716), (.690, .704), (.700, .640), (.690, .584)]), .014, False); ind = rnd(poly([(.708, .588), (.708, .702), (.80, .690), (.90, .672), (.90, .600), (.790, .590)]), .010, False); gr = rnd(mirp([(0, .580), (.225, .580), (.300, .718), (0, .732)]), .014, False)
    def extra(c, S, o):
        A = c.A   # exhaust, rear wiper, aerial, crack, crate shelf, engine
        p = c.hit((0, .975, -9), (0, 0, 1)); A.node('wiper_r', p, 'trunk'); A.add('wiper_r', 'PLASTIC', cyl(.018, .03, 'z', tuple(p + [0, 0, -.012]), 16)); q = c.hit((.33, 1.02, -9), (0, 0, 1)); A.add('wiper_r', 'PLASTIC', tube([p + [0, 0, -.022], q + [0, 0, -.022]], [.007, .004], 6)); a = c.hit((.06, 1.0, -9), (0, 0, 1)); b = c.hit((.44, 1.035, -9), (0, 0, 1)); A.add('wiper_r', 'RUBBER', tube([a + [0, 0, -.010], b + [0, 0, -.010]], .005, 6))
        r = np.random.default_rng(9); o0 = A_([-.24, 1.09]); segs = []   # crack: thin glass-white filaments on the rear pane
        for i in range(9):
            a = i * 2 * math.pi / 9 + r.uniform(-.25, .25); p = o0.copy(); L = r.uniform(.10, .24); pts = [p.copy()]
            for k in range(6): a += r.uniform(-.35, .35); p = p + A_([math.cos(a), math.sin(a)]) * L / 6; pts.append(p.copy())
            segs.append(stroke([tuple(q) for q in pts], .0022, 2, 2)); 
            if i % 2: b = a + r.uniform(.5, 1.); segs.append(stroke([tuple(pts[3]), tuple(pts[3] + A_([math.cos(b), math.sin(b)]) * L * .35)], .0016))
        for rad in (.022, .045): segs.append(stroke([tuple(o0 + A_([math.cos(t), math.sin(t)]) * rad * r.uniform(.8, 1.2)) for t in np.linspace(0, 5.4, 9)], .0016))
        A.node('crack', A.nodes['trunk']['p'], 'trunk'); A.mat('CRACK', **pbr((.92, .96, .97), .3)); c.skin('crack', 'CRACK', c.band(-.0030, -.0038) ^ bz_(unary_union(segs).intersection(rw.buffer(-.004))), ao=False)
        A.add('body', 'IRON', rbox(.44, .36, .60, .04, (0, .50, 1.42))); A.add('body', 'PLASTIC', rbox(.36, .07, .52, .03, (0, .70, 1.42))); A.add('body', 'PLASTIC', rbox(.18, .19, .26, .01, (-.50, .66, 1.12))); A.add('body', 'IRON', cbox(1.1, .32, .05, (0, .48, 1.86))); A.add('body', 'CARPET', cbox(1.10, .015, 1.0, (0, .56, -1.66)), uv=.5); A.add('body', 'CARPET', cbox(.02, .32, .92, (.58, .72, -1.66)), uv=.5); A.add('body', 'CARPET', cbox(.02, .32, .92, (-.58, .72, -1.66)), uv=.5); A.add('body', 'PLASTIC', cbox(1.10, .03, .04, (0, .565, -2.15))); A.node('luggage', (0, .57, -1.72), 'body'); A.add('body', 'PLASTIC', tube([c.hit((-.0, 3, .08), (0, -1, 0)), c.hit((-.0, 3, .08), (0, -1, 0)) + [0, .17, -.16]], [.006, .002], 6)); 
        for k in range(8): y = 1.02 + k * .028; c.skin('trunk', 'IRON', c.band(-.0082, -.0088) ^ bz_(sbox(-.52 + k * .009, y, .52 - k * .009, y + .0018).intersection(rw)), ao=False)
        for x0 in (.36, .36): c.skin('body', 'PLASTIC', c.band(.0008, -.002) ^ pX(unary_union([wf.buffer(.028), wr.buffer(.028), wq.buffer(.024)]).buffer(.03).buffer(-.03).difference(unary_union([df, dr, wq])), .35, 9)); c.skin('body', 'PLASTIC', c.band(.0008, -.002) ^ pX(unary_union([wf.buffer(.028), wr.buffer(.028), wq.buffer(.024)]).buffer(.03).buffer(-.03).difference(unary_union([df, dr, wq])), -9, -.35)); break
    bz_ = lambda p: pZ(p, -9, -1.5)
    o = dict(hero=True, tyre=(R, .205, .200), wheel='five', trk=.745, ws=ws, rw=rw, gate=gate, rwz=-1.5, wsz=-.05, doors=[(df, wf, .775, (-.20, .815)), (dr, wr, -.335, (-1.02, .835))], quarter=[wq], hood=hood, head=[hl], ind=[ind], bulbs=2, grille=(gr, 5, 'PLASTIC'), vbars=0, badge=(0, .652, .042), intake=[rnd(sbox(-.36, .275, .36, .375), .02, False)] + [rnd(sbox(sg * .57 - .10, .285, sg * .57 + .10, .365), .02, False) for sg in (-1, 1)], fog=[],
        tail=[(rnd(poly([(.500, .640), (.505, .845), (.70, .868), (.86, .862), (.86, .655)]), .014, False).intersection(sbox(.0, .700, 9, .79)), 'LAMP_TAIL'), (rnd(poly([(.500, .640), (.505, .845), (.70, .868), (.86, .862), (.86, .655)]), .014, False).intersection(sbox(0, .79, 9, .9)), 'LAMP_TAIL'), (rnd(poly([(.500, .640), (.505, .845), (.70, .868), (.86, .862), (.86, .655)]), .014, False).intersection(sbox(.68, .6, 9, .700)), 'LAMP_IND'), (rnd(poly([(.500, .640), (.505, .845), (.70, .868), (.86, .862), (.86, .655)]), .014, False).intersection(sbox(0, .6, .68, .700)), 'LAMP_REV')],
        bstrip=[(('PLASTIC', .470, .520, .008), 'f'), (('PLASTIC', .470, .520, .008), 'r')], bseam=[(.560, 'f'), (.585, 'r')], plates=[(.445, False), (.735, True)], sidestrips=[(sbox(-.93, .455, .93, .500), 'PLASTIC', .009, -.003)], mirrors=(.800, .985, .60, 'PAINT'), rails=(.525, .10, -1.72), front=(.455, -.14), rear=(.470, -.98), cab=(-1.18, .90), xs=.37, hw=.715, ash=True, exhaust=(-.48, .235, -2.24), wipers=(.55, -.03), handles='paint', extra=extra, arch=.375, lip=.014, zFl=1.88, zBl=-2.03)
    modern('audi', S, o, OUT)
def simple(name, OUT, col, L, W, H, wb, fo, shape='sedan', **kw):
    """traffic recipe: proportions -> contours; shape: sedan | hatch | estate | limo"""
    zf, zr = wb / 2, -wb / 2; R = kw.get('R', .305); f0, r0 = zf + fo, zf + fo - L; bl = kw.get('belt', H * .665); hd = kw.get('hood', H * .575); ck = kw.get('cowl', zf - .32); dz = kw.get('deck', .16 * L if shape in ('sedan', 'limo') else 0); br = kw.get('boxy', 0.); w = W / 2
    side = curve([(f0 - .18, .20), (f0 - .06, .23), (f0 - .012, .36), (f0, .48), (f0 - .02, .58), (f0 - .05, hd - .09 + .03 * br), (f0 - .15 + .06 * br, hd - .02), (f0 - .45, hd + .035), (ck + .1, bl - .035), (ck - .12, bl - .01)], 6)[:-1]
    if dz: side += curve([(ck - .12, bl - .01), (0, bl + .008), (r0 + dz, bl + .02), (r0 + .22, bl + .012)], 5)[:-1] + curve([(r0 + .22, bl + .012), (r0 + .06, bl - .02), (r0 + .025, bl - .10), (r0 + .035, .62), (r0 + .01, .52), (r0, .42), (r0 + .03, .30), (r0 + .16, .22)], 6)
    else: side += curve([(ck - .12, bl - .01), (0, bl + .008), (r0 + .28, bl + .015)], 5)[:-1] + curve([(r0 + .28, bl + .015), (r0 + .09, bl - .05), (r0 + .05, .68), (r0 + .01, .52), (r0, .42), (r0 + .03, .30), (r0 + .16, .22)], 6)
    side += [(-wb * .35, .17), (wb * .35, .17)]; wt = ck - kw.get('rake', .74); re = r0 + dz + .10 if dz else r0 + (.10 if shape == 'estate' else .16); rt = re + (kw.get('rrake', .50) if dz else (.24 if shape == 'estate' else .42))
    gh = curve([(ck + .10, bl - .10), (ck, bl - .035), ((ck + wt) / 2, (bl + H) / 2 - .02), (wt, H - .085)], 6)[:-1] + curve([(wt, H - .085), (wt - .22, H - .025), ((wt + rt) / 2, H), (rt + .22, H - .025), (rt, H - .085)], 7)[:-1] + curve([(rt, H - .085), ((rt + re) / 2 - .02, (bl + H) / 2), (re, bl), (re - .05, bl - .10)], 6)
    gw = w - .125; tm = kw.get('tumble', .30); ph = H - .085 - bl
    S = dict(side=side, belt=bl, zf=zf, zr=zr, wy=R, side_low=.2, plan=[(f0, 0), (f0 - .012, .30 * W / 1.7), (f0 - .06, .52 * W / 1.7), (f0 - .17, w - .15), (f0 - .42, w - .06), (zf - .2, w - .012), (0, w), (zr + .1, w - .008), (r0 + .40, w - .05), (r0 + .14, w - .13), (r0 + .04, w - .32), (r0 + .005, .30), (r0, 0)], rplan=.10, tuck=[(.12, .10), (.20, .055), (.32, .02), (.48, .004), (.60, .0), (bl - .22, .002), (bl - .12, .012), (bl - .05, .035), (bl + .04, .075), (2.6, .10)],
        gh=gh, rghp=.05, ghw=(bl, gw, tm), tumble2=.12, ghplan=[(r0, gw - .12), (r0 + .6, gw - .04), (-.3, gw), (ck, gw - .02)], crown=.05, bow=.18, bowr=.13, rcrown=.05, r=(.055 - .02 * br, .07 - .02 * br), hoody=hd - .14, cowlz=ck - .06, rjoin=.02, zmid=(wt + rt) / 2, mirror=(H - .17, wt + .06), h=.026, t=.022, mats=dict(PAINT=pbr(col, .28, .3), SEAT=pbr(kw.get('seat', (.10, .10, .11)), .9), **kw.get('mats', {})), imgs=dict(PLATE=plate_tex(kw.get('plate', 'СВ 2024 НГ')), GAUGE=gauge_tex('new')))
    y1 = H - .085 - .045; wx = lambda y: gw - tm * (y - bl) - .12 * (y - bl) ** 2 - .062; ws = rnd(mirp([(0, bl + .03), (wx(bl + .03) - .01, bl + .03), (wx(y1) - .01, y1), (0, y1 + .015)]), .045, False); rw = rnd(mirp([(0, bl + .055), (wx(bl) - .07, bl + .055), (wx(y1) - .05, y1 - .02), (0, y1)]), .045, False)
    b1, b2 = kw.get('bp', (-.22, zr + .30)); m = (bl + H) / 2; top = lambda z: np.interp(z, [rt, rt + .22, (wt + rt) / 2, wt - .22, wt], [H - .115, H - .068, H - .048, H - .068, H - .115]); fr = lambda y: np.interp(y, [bl, m - .02, H - .085], [ck, (ck + wt) / 2, wt]); rr_ = lambda y: np.interp(y, [bl, m, H - .085], [re, (rt + re) / 2 - .02, rt]); yb = bl + .02
    yt = float(top(b1)); wf = poly([(fr(yb) - .13, yb), (fr(m) - .11, m), (fr(y1) - .09, y1 - .01)] + [(z, float(top(z)) - .035) for z in np.linspace(wt - .15, b1 + .045, 5)] + [(b1 + .045, yb)]); wf = rnd(wf, .018, False); df = poly([(ck - .16, .21), (ck - .15, bl - .05), (fr(yb) - .07, yb), (fr(m) - .055, m), (fr(H - .11) - .05, H - .10)] + [(z, float(top(z)) + .006) for z in np.linspace(wt - .14, b1, 5)] + [(b1, .21)]); D = [(df, wf, ck - .20, (b1 + .13, bl - .14))]; Q = []
    AR = R + .055; arc = [(zr + math.cos(math.radians(t)) * (AR + .05), R + math.sin(math.radians(t)) * (AR + .05)) for t in np.linspace(78, 4, 9)]
    if b2 is not None:
        e = max(b2, rr_(m) + .12); wr = rnd(poly([(b1 - .045, yb), (b1 - .045, yt - .036)] + [(z, float(top(z)) - .035) for z in np.linspace(b1 - .1, max(e + .06, rt + .02), 5)] + [(e + .02, m + .05), (e - .05 if shape != 'limo' else e, yb)]), .018, False); dr = poly([(b1, .21), (b1, yt + .006)] + [(z, float(top(z)) + .006) for z in np.linspace(b1 - .1, max(e, rt + .02), 5)] + [(e - .03, m + .05), (e - .10, yb), (e - .10, bl - .08)] + arc + [(zr + AR + .06, .21)]); D.append((dr, wr, b1 - .02, (e + .02, bl - .13)))
        if shape in ('estate', 'limo'): q0 = e - .16; q1 = max(rr_(m) + .10, rt - .05); Q.append(rnd(poly([(q0, yb + .005), (q0 + .03, float(top(q0)) - .045), (q1 + .1, float(top(max(q1, rt))) - .055), (q1, m + .06), (rr_(yb) + .14, yb + .005)]), .02, False)) if q0 - q1 > .12 else None
    k = W / 1.7; hy = hd - .125; round_ = kw.get('round'); hl = circ(.088, .56 * k, hy, 14) if round_ else rnd(poly([(.36 * k, hy - .055), (.35 * k, hy + .060), (.74 * k, hy + .050), (.76 * k, hy - .05)]), .02 * (1 - br) + .006, False); ind = rnd(sbox(.70 * k if round_ else .775 * k, hy - .05, .95 * k, hy + .045), .01, False); gr = kw.get('gr') or rnd(mirp([(0, hy - .055), (.28 * k, hy - .055), (.31 * k, hy + .058), (0, hy + .062)]), .014, False); ty = bl - .20
    gate = None if dz else rnd(mirp([(0, .62), (.52 * k, .62), (.60 * k, .72), (gw - .07, bl + .01), (wx(y1) - .005, y1 + .02), (0, y1 + .045)]), .03, False); tb = rnd(poly([(.44 * k, ty - .075), (.44 * k, ty + .065), (.95 * k, ty + .065), (.95 * k, ty - .075)]), .012, False); hood = rnd(Polygon([(-(gw - .10), ck + .05), (0, ck + .10), (gw - .10, ck + .05), (w - .17, zf), (w - .22, f0 - .26), (w - .42, f0 - .14), (0, f0 - .10), (-(w - .42), f0 - .14), (-(w - .22), f0 - .26), (-(w - .17), zf)]), .04, False)
    lid = rnd(Polygon([(-(gw - .12), re - .01), (gw - .12, re - .01), (w - .20, r0 + .3), (w - .25, r0 - .2), (-(w - .25), r0 - .2), (-(w - .20), r0 + .3)]), .04, False) if dz else None
    o = dict(tyre=(R, kw.get('tw', .185), kw.get('rr', .185)), wheel=kw.get('wheel', 'hubcap'), trk=w - .115, ws=ws, rw=rw, gate=gate, rwz=(re + rt) / 2 + .25, wsz=(ck + wt) / 2 - .45, doors=D, quarter=Q, hood=hood, lid=lid, lidy=bl - .10, head=[hl], ind=[ind], bulbs=kw.get('bulbs', 1), grille=(gr, kw.get('gbars', 4), kw.get('gmat', 'PLASTIC')), gw=kw.get('gfw', .008), badge=(0, hy, .034), intake=[rnd(sbox(-.36 * k, .27, .36 * k, .36), .02, False)], tail=[(tb.intersection(sbox(0, ty - .015, 9, 9)), 'LAMP_TAIL'), (tb.intersection(sbox(.60 * k, 0, 9, ty - .018)), 'LAMP_IND'), (tb.intersection(sbox(0, 0, .597 * k, ty - .018)), 'LAMP_REV')], zFl=f0 - .34, zBl=r0 + .28,
        bstrip=kw.get('bstrip', [(('PLASTIC', .44, .50, .010), 'f'), (('PLASTIC', .44, .50, .010), 'r')]), bseam=[(.545, 'f'), (.56, 'r')], plates=[(kw.get('py', .425), False), (bl - .20 if gate is not None or dz else .5, True)], sidestrips=[(sbox(-wb / 2 + .40, .43, wb / 2 - .40, .475), 'PLASTIC', .008, -.003)] + kw.get('strips', []), mirrors=(gw + .045, bl + .035, ck - .30, kw.get('mm', 'PLASTIC')), front=(.43, kw.get('fz', -.12)), rear=(.445, kw.get('rz', zr + .33)) if b2 is not None and shape != 'limo' else None, cab=(kw.get('cz', zr + .1), ck - .02), xs=.35, hw=gw - .02, slv=1, exhaust=(-w * .5, .23, r0 + .03), wipers=(.50, -.05), wlen=.46, tint=kw.get('tint', 'GLASS'), arch=AR, pout=kw.get('pout', 0), extra=kw.get('extra'), wframe=kw.get('wframe'), handles=kw.get('handles', 'flap'), slip=0)
    modern(name, S, o, OUT, 10)
def sedan(OUT): simple('sedan', OUT, (.30, .30, .32), 4.45, 1.70, 1.41, 2.60, .84, 'sedan', plate='СВ 8841 ФЪ')
def hatch(OUT): simple('hatch', OUT, (.42, .035, .03), 3.92, 1.65, 1.43, 2.47, .76, 'hatch', plate='РК 3107 ЦИ', wheel='steel', mats=dict(RIMPAINT=pbr((.08, .08, .085), .5)), boxy=.4)
def lada(OUT): simple('lada', OUT, (.62, .56, .42), 4.12, 1.61, 1.44, 2.42, .70, 'sedan', plate='РК 0412 ЖБ', boxy=1., round=True, belt=.94, hood=.86, rake=.44, rrake=.40, R=.29, tw=.16, rr=.168, gbars=7, gmat='CHROME', bstrip=[(('CHROME', .43, .52, .034), 'f'), (('CHROME', .45, .54, .034), 'r')], wframe=.006, handles='old', py=.475, pout=.032, tumble=.24, strips=[(sbox(-1.9, .70, 1.8, .708), 'CHROME', .005, -.002)])
def limo(OUT):
    def ex(c, S, o):
        A = c.A; cream = pbr((.62, .55, .44), .55); A.mat('CREAM', **cream); A.mat('LAMPWARM', **pbr((1, .85, .6), .4)); y = .235
        for sg in (1, -1): seat(A, 'body', sg * .36, .44, -1.28, .60, .64, 24, True, 'CREAM', 'CREAM', 2); A.add('body', 'WOOD', bevel(cbox(.03, .06, 1.3, (sg * .70, .72, -1.2)), .01, 2)); A.add('body', 'LAMPWARM', cbox(.02, .02, .12, (sg * .60, 1.28, -1.3)))
        A.add('body', 'VINYL', bevel(cbox(.16, .14, .56, (0, .48, -1.14)), .03, 3), ang=50); A.add('body', 'WOOD', bevel(cbox(1.30, .40, .05, (0, .62, .28)), .02, 2)); A.add('body', 'GLASS_TINT', cbox(1.16, .42, .008, (0, 1.05, .28)), ao=False); A.add('body', 'CARPET', cbox(1.36, .012, 2.2, (0, y + .02, -.9)), uv=.5); A.node('seat_mayor', (-.36, .525, -1.22), 'body'); A.node('seat_mayor2', (.36, .525, -1.22), 'body')
        A.add('body', 'CHROME', cyl(.006, .06, 'y', (0, c.hit((0, 3, 2.62), (0, -1, 0))[1] + .03, 2.62), 12)); A.add('body', 'CHROME', torus(.030, .0045, 'z', (0, c.hit((0, 3, 2.62), (0, -1, 0))[1] + .088, 2.62), 32, 8), ang=60)
        for sg in (1, -1): A.mat('FLAG', **pbr((.82, .82, .80), .8)); p = c.hit((sg * .70, 3, 2.35), (0, -1, 0)); A.add('body', 'CHROME', tube([p, p + [0, .34, 0]], .005, 8)); g = A_([[p + [0, .20 + v * .13, 0] + [sg * .006 * math.sin(u * 9), 0, -u * .20] for v in np.linspace(0, 1, 5)] for u in np.linspace(0, 1, 10)]); P, T = grid(g); A.add('body', 'FLAG', (np.vstack([P, P]), np.vstack([T, T[:, ::-1] + len(P)])), ang=60, ao=False)
    simple('limo', OUT, (.006, .006, .008), 6.20, 1.86, 1.47, 4.00, .92, 'limo', plate='СВ 0001 ЦЦ', tint='GLASS_TINT', wheel='seven', R=.335, tw=.225, rr=.215, bp=(.62, -1.02), belt=.98, hood=.86, deck=1.0, rrake=.62, fz=.95, cz=-1.7, boxy=.6, gbars=0, gfw=.022, wframe=.012, mm='PAINT', handles='paint', bulbs=2, gr=rnd(mirp([(0, .60), (.30, .60), (.34, .85), (0, .86)]), .02, False), seat=(.05, .05, .055), extra=ex, bstrip=[(('CHROME', .50, .52, .008), 'f'), (('CHROME', .52, .54, .008), 'r')], strips=[(sbox(-2.0, .34, 1.9, .36), 'CHROME', .006, -.002), (sbox(-2.2, .955, 1.9, .967), 'CHROME', .006, -.002)])
# ================================================================ vans, bus, trucks
DUM = dict(gh=[(-.2, .9), (.2, .9), (.2, 1.0), (-.2, 1.0)], ghw=(.9, .2, 0.))
def slab(c, node, mat, m, **k): c.A.add(node, mat, m, **k)
def big(name, OUT, col, side, plan, tuck, o, rays=8, **kw):
    zf, zr, R = kw['zf'], kw['zr'], kw['R']; S = dict(side=side, belt=9., zf=zf, zr=zr, wy=R, side_low=.2, plan=plan, rplan=kw.get('rplan', .12), tuck=tuck, crown=0., bow=0., bowr=0., rcrown=0., r=kw.get('r', (.07, .05)), hoody=.5, cowlz=kw.get('cowl', zf), h=kw.get('h', .032), t=.03, mats=dict(PAINT=pbr(col, .32, .1), **kw.get('mats', {})), imgs=dict(PLATE=plate_tex(kw.get('plate', 'СВ 5530 АС')), GAUGE=gauge_tex('new'), **kw.get('imgs', {})), nosebow=kw.get('nose', .06), tailbow=kw.get('tail', .02), **DUM)
    c = Car(name, S); A = c.A; A.node('body'); F = lambda p: pZ(p, kw.get('zF', zf), 20); B = lambda p: pZ(p, -20, kw.get('zB', zr)); Xs = lambda sg: (lambda p: pX(p, .5, 9)) if sg > 0 else (lambda p: pX(p, -9, -.5)); tint = kw.get('tint', 'GLASS')
    if kw.get('arch', True): c.arches(R + .07, kw['trk'] - .22, lip=.02) if kw.get('rear_arch', True) else [c.cut(cyl(R + .09, 9, 'x', (0, R, zf), 48))]
    c.cut(F(o['ws'])); c.glass('body', F, o['ws'], 'GLASS', 'PLASTIC', .03, .002)
    if o.get('gate'):   # double rear doors
        for sg in (1, -1): n = 'rear_L' if sg > 0 else 'rear_R'; q = affinity.scale(o['gate'], sg, 1, origin=(0, 0)); p = c.panel(lambda e: B(q.buffer(e, join_style=2))); b = q.bounds; hx = sg * max(abs(b[0]), abs(b[2])); zz = c.hit((sg * .5, 1.2, -20), (0, 0, 1), 40)[2]; A.node(n, (hx, 1.2, zz + .03), 'body', extras={'hinge': 'y', 'open': -sg * 1.9}); w = affinity.scale(o['gatew'], sg, 1, origin=(0, 0)); p = p - B(w); c.skin(n, 'PAINT', p); c.glass(n, B, w, tint, 'PLASTIC', .02, .002); c.skin(n, 'PLASTIC2', c.band(-.031, -.045) ^ B(q.buffer(-.04).difference(w.buffer(.02)))); A.add(n, 'PLASTIC', bevel(cbox(.03, .22, .03, (sg * .06, 1.05, zz - .02)), .01, 2))
    elif o.get('rw') is not None: c.cut(B(o['rw'])); c.glass('body', B, o['rw'], tint, 'PLASTIC', .025, .002)
    doors(c, o['doors'], node_names=('door_FL', 'door_FR', 'door_RL', 'door_RR'), seal='PLASTIC', handle='PLASTIC', crank=False, hstyle='flap', x0=.5, hy=1.0, cardy=o.get('cardy')) if o.get('doors') else None
    for q in o.get('side', []):
        for sg in (1, -1): X = Xs(sg); c.cut(X(q)); c.glass('body', X, q, tint, 'PLASTIC', .025, .002)
    for q, sides in o.get('seams', []):
        for sg in sides: c.cut((c.sk.solid(.02) - c.sk.solid(-.012)) ^ Xs(sg)(q))
    for q, m, a in o.get('bands', []):
        for sg in (1, -1): c.strip('body', m, q.difference(unary_union([d[0].buffer(.006) for d in o.get('doors', [])] or [Polygon()])), Xs(sg), a, -.003); [c.strip('door_FL' if sg > 0 else 'door_FR', m, q.intersection(d[0].buffer(-.006)), Xs(sg), a, -.003) for d in o.get('doors', [])[:1]]
    for m, y0, y1, a, end in o.get('bump', []): zc = kw.get('zF', zf) + R + .1 if end == 'f' else kw.get('zB', zr) - (R + .1 if kw.get('rear_arch', True) else 0); c.skin('body', m, c.band(a, -.006) ^ cbox(9, y1 - y0, 20, (0, (y0 + y1) / 2, zc + 10 if end == 'f' else zc - 10)))
    for sg in (1, -1):
        M = lambda p: affinity.scale(p, sg, 1, origin=(0, 0))
        for p, m in o.get('lampsF', []): h = M(p); c.skin('body', 'PLASTIC', c.band(.002, -.01) ^ F(ring(h, .008, 0))); c.skin('body', 'REFLECTOR', c.band(-.004, -.008) ^ F(h)); c.skin('body', m, c.band(.006, .0) ^ F(h.buffer(-.002)), ao=False)
        for p in o.get('bulb', []): x, y, r = p; q = c.hit((sg * x, y, 20), (0, 0, -1), 40); A.add('body', 'LAMP_HEAD', Manifold.sphere(r, 20).scale((1, 1, .35)).translate((sg * x, y, q[2] - .002)))
        for p, m in o.get('lampsB', []): h = M(p); c.skin('body', 'PLASTIC', c.band(.004, -.01) ^ B(ring(h, .008, 0))); c.skin('body', m, c.band(.012, -.004) ^ B(h))
        if o.get('mir'): x, y, z, w, h = o['mir']; n = 'door_FL' if sg > 0 else 'door_FR'; n = n if n in A.nodes else 'body'; mirror(c, n, sg * x, y, z, w, h, .10, 'PLASTIC', .10)
    g = o.get('grille')
    if g is not None: gp, n = g; b = gp.bounds; c.skin('body', 'PLASTIC', c.band(.004, -.01) ^ F(gp)); [c.skin('body', 'PLASTIC2', c.band(.016, .0) ^ F(sbox(b[0] + .02, y - .010, b[2] - .02, y + .010).intersection(gp))) for y in np.linspace(b[1], b[3], n + 2)[1:-1]]
    for py, rear in o.get('plates', []): q = c.hit((0, py, -20 if rear else 20), (0, 0, 1 if rear else -1), 40); sg = -1 if rear else 1; z = q[2] + sg * .02; A.add('body', 'PLATE', pZ(rrect(.52, .11, .004, 0, py), min(z, z + sg * .004), max(z, z + sg * .004)), uvf=lambda C, n, sg=sg, py=py: np.stack([.5 + sg * C[..., 0] / .52, .5 - (C[..., 1] - py) / .11], -1)); A.add('body', 'PLASTIC', pZ(rrect(.54, .13, .006, 0, py), min(z - sg * .03, z - sg * .0005), max(z - sg * .03, z - sg * .0005)))
    return c, A, F, B, Xs
def cabfront(c, y, z, x, w, seat_y=None, wheel=.22, lv=1):
    """dash, wheel and seats of tall cabs: y = floor, z = dash rear face"""
    A = c.A; d = pX(poly(curve([(z + .55, y + .78), (z + .25, y + .82), (z + .05, y + .78), (z, y + .70), (z + .08, y + .45), (z + .25, y + .32)], 6) + [(z + .55, y + .32)]), -w, w) ^ c.sk.solid(-.04); A.add('body', 'VINYL', d, ang=50, uv=.5); gauges(A, x, y + .72, z + .015, .40, .16, 22, [('speed', .72, .5, .055, 225, -45), ('rpm', .28, .5, .055, 225, -45)]); steering(A, x, y + .72, z - .16, wheel, 48, 4, .015, old=False); sy = seat_y or y + .42
    for sg in (1, -1): seat(A, 'body', sg * x, sy, z - .72, .52, .66, 12, True, 'SEAT', 'VINYL', lv); A.add('body', 'IRON', cbox(.42, sy - y - .15, .42, (sg * x, (sy - .15 + y) / 2, z - .56)))
    A.node('seat_FL', (x, sy + .085, z - .66), 'body'); A.node('seat_FR', (-x, sy + .085, z - .66), 'body'); A.add('body', 'CARPET', cbox(w * 2, .02, 1.5, (0, y, z - .3)), uv=.5)
def van_base(name, OUT, col, amb=False, plate='СВ 6071 ДЗ'):
    zf, zr, R = 1.75, -1.65, .345; side = curve([(2.30, .27), (2.56, .33), (2.62, .55), (2.60, .80), (2.52, 1.00), (2.32, 1.14), (2.05, 1.28)], 6)[:-1] + curve([(2.05, 1.28), (1.72, 1.75), (1.38, 2.20)], 6)[:-1] + curve([(1.38, 2.20), (1.05, 2.44), (.5, 2.52), (-1.0, 2.54), (-2.4, 2.52), (-2.70, 2.46)], 6)[:-1] + curve([(-2.70, 2.46), (-2.80, 2.30), (-2.84, 1.4), (-2.85, .60), (-2.84, .36)], 5) + [(-1.0, .28), (1.2, .28)]
    plan = [(2.62, 0), (2.58, .45), (2.46, .72), (2.20, .87), (1.7, .945), (.8, .965), (-1.5, .965), (-2.6, .955), (-2.80, .92), (-2.85, .80), (-2.85, 0)]; tuck = [(.2, .06), (.35, .02), (.6, 0), (1.15, 0), (1.35, .012), (1.9, .055), (2.4, .115), (2.6, .16)]
    df = poly([(1.72, .42), (1.70, 1.30), (1.02, 2.20), (.55, 2.24), (.55, .30), (1.18, .30), (1.26, .55)]); wf = rnd(poly([(1.52, 1.34), (.98, 2.08), (.62, 2.11), (.62, 1.34)]), .03, False); gate = rnd(sbox(.004, .52, .86, 2.36), .05, False).union(sbox(.004, .52, .4, 2.36)); gw = rnd(sbox(.12, 1.40, .72, 2.12), .05, False); ws = rnd(mirp([(0, 1.34), (.80, 1.34), (.735, 1.75), (.665, 2.12), (0, 2.17)]), .05, False)
    tl = rnd(sbox(.885, .72, .965, 1.42), .01, False); o = dict(ws=ws, doors=[(df, wf, 1.66, (.72, 1.16))], gate=gate, gatew=gw, side=[], seams=[(ring(sbox(-.72, .40, .48, 2.26), .003, -.003), (-1,)), (stroke([(-2.75, 1.06), (.50, 1.06)], .006), (1, -1))], lampsF=[(rnd(poly([(.42, .84), (.44, 1.00), (.90, 1.10), (.93, .86)]), .02, False), 'LENS'), (rnd(sbox(.80, .72, .95, .83), .01, False), 'LAMP_IND')], bulb=[(.56, .91, .055), (.72, .93, .05)], lampsB=[(tl.intersection(sbox(0, 1.1, 9, 9)), 'LAMP_TAIL'), (tl.intersection(sbox(0, .92, 9, 1.095)), 'LAMP_IND'), (tl.intersection(sbox(0, 0, 9, .915)), 'LAMP_REV')], grille=(rnd(mirp([(0, .78), (.36, .80), (.40, .98), (0, 1.0)]), .02, False), 4), bump=[('PLASTIC', .30, .66, .012, 'f'), ('PLASTIC', .32, .50, .03, 'r')], plates=[(.50, False), (.64, True)], mir=(.90, 1.42, 1.36, .19, .28), bands=[(sbox(-1.2, .52, 1.25, .62), 'PLASTIC', .010)] if not amb else [(sbox(-2.75, .98, 2.2, 1.22), 'STRIPE', .002), (sbox(-2.75, 1.24, 2.2, 1.32), 'STRIPE2', .002), (sbox(-2.75, .52, 2.2, .60), 'STRIPE2', .002)])
    kw = dict(zf=zf, zr=zr, R=R, trk=.83, plate=plate, cowl=2.0, zF=1.0, zB=-2.3, tint='GLASS_TINT' if amb else 'GLASS', mats=dict(STRIPE=pbr((.86, .30, .03), .35), STRIPE2=pbr((.03, .10, .45), .35), BLUELAMP=pbr((.02, .10, .85), .1), SIGN=dict(**pbr((1, 1, 1), .4), alphaMode='BLEND'), SIGN2=dict(**pbr((1, 1, 1), .4), alphaMode='BLEND'), INNER=pbr((.72, .74, .74), .6)))
    if amb: kw['imgs'] = dict(SIGN=text_tex('СПЕШНА ПОМОЩ', 1024, 128, (20, 50, 140), 0.), SIGN2=text_tex('112', 512, 256, (200, 25, 20), 0.))
    c, A, F, B, Xs = big(name, OUT, col, side, plan, tuck, o, **kw); cabfront(c, .62, 1.42, .44, .86, .98)
    A.add('body', 'INNER', cbox(1.72, .02, 3.5, (0, .60, -.95))); A.add('body', 'INNER', cbox(1.74, 1.62, .03, (0, 1.42, .56)))
    if amb:
        for sg in (1, -1): X = Xs(sg); c.decal_side(sg, 'SIGN', X, -2.35, .30, 1.62, 1.94); c.decal_side(sg, 'SIGN2', X, -2.55, -1.75, 1.98, 2.36) if False else None
        c.decal('body', 'SIGN2', F, -.30, .30, 1.045, 1.20, out=.003) if False else None; A.add('body', 'PLASTIC', bevel(cbox(1.36, .05, .34, (0, 2.515, .86)), .02, 2))
        for sg in (1, -1): A.node('beacon_' + ('L' if sg > 0 else 'R'), (sg * .46, 2.60, .86), 'body'); A.add('beacon_' + ('L' if sg > 0 else 'R'), 'BLUELAMP', bevel(cbox(.40, .13, .30, (sg * .46, 2.60, .86)), .04, 3), ang=50, ao=False); A.add('body', 'BLUELAMP', bevel(cbox(.10, .06, .06, (sg * .60, 2.47, -2.72)), .02, 2), ao=False)
        A.add('body', 'INNER', bevel(cbox(.44, .42, 1.9, (-.60, .84, -1.3)), .02, 2)); A.add('body', 'INNER', cbox(.32, .50, 2.6, (.70, 2.05, -.9))); A.add('body', 'STRIPE', cbox(.46, .05, 1.88, (-.60, 1.07, -1.3))); A.node('stretcher', (.12, .62, -1.35), 'body'); A.add('body', 'LAMP_REV', cbox(.3, .02, 2.2, (0, 2.42, -1.1)))
    wipers(c, (.55, -.10), w=.55) if False else None
    for n, x, z, sg in (('wheel_FL', .83, zf, 1), ('wheel_FR', -.83, zf, -1), ('wheel_RL', .83, zr, 1), ('wheel_RR', -.83, zr, -1)): wheels(c, n, (x, R, z), 'steel', R, .215, .205, sg, False)
    A.mat('RIMPAINT', **pbr((.45, .46, .47), .4, .6)); finish(c, OUT, 8)
def van(OUT): van_base('van', OUT, (.62, .63, .64))
def ambulance(OUT): van_base('ambulance', OUT, (.90, .82, .10), True, 'СВ 1120 СП')
def bus(OUT):
    zf, zr, R = 2.75, -2.95, .49; side = curve([(5.30, .38), (5.44, .50), (5.48, .9), (5.47, 1.25)], 5) + curve([(5.45, 1.35), (5.30, 2.35), (5.12, 2.95), (4.8, 3.12)], 6) + curve([(4.5, 3.16), (0, 3.18), (-5.1, 3.15)], 5) + curve([(-5.32, 3.02), (-5.46, 2.4), (-5.50, 1.2), (-5.48, .5)], 6) + [(-5.3, .36)]
    plan = [(5.5, 0), (5.46, .6), (5.34, .95), (5.05, 1.17), (4.6, 1.25), (0, 1.26), (-4.9, 1.25), (-5.34, 1.17), (-5.47, .9), (-5.5, 0)]; wins = [rnd(sbox(z, 1.42, z + 1.36, 2.62), .05, False) for z in (-4.55, -3.10, -1.65, -.20, 1.25, 2.70)]; ws = rnd(mirp([(0, 1.30), (1.04, 1.30), (1.0, 2.55), (0, 2.62)]), .08, False)
    o = dict(ws=ws, side=wins, rw=rnd(mirp([(0, 1.75), (.95, 1.75), (.92, 2.55), (0, 2.6)]), .08, False), lampsF=[(rnd(sbox(.62, .72, 1.02, .94), .03, False), 'LENS'), (rnd(sbox(1.04, .74, 1.14, .92), .01, False), 'LAMP_IND')], bulb=[(.72, .83, .065), (.90, .83, .055)], lampsB=[(rnd(sbox(.98, .9, 1.12, 1.25), .02, False), 'LAMP_TAIL'), (rnd(sbox(.98, .72, 1.12, .88), .02, False), 'LAMP_IND')], grille=(rnd(sbox(-.5, .74, .5, .92), .02, False), 3), bump=[('PLASTIC', .38, .62, .012, 'f'), ('PLASTIC', .38, .62, .012, 'r')], plates=[(.50, False), (.80, True)], bands=[(sbox(-5.1, 1.02, 4.9, 1.18), 'STRIPE', .002), (sbox(-5.1, .84, 4.9, .92), 'STRIPE2', .002)], seams=[(ring(sbox(3.98, .42, 4.86, 2.70), .004, -.004), (-1,)), (stroke([(4.42, .42), (4.42, 2.7)], .008), (-1,)), (ring(sbox(-.62, .42, .34, 1.32), .003, -.003), (-1, 1))])
    c, A, F, B, Xs = big('bus', OUT, (.72, .72, .69), side, plan, [(.3, .05), (.5, .01), (.8, 0), (1.3, 0), (2.7, .06), (3.1, .12), (3.3, .2)], o, zf=zf, zr=zr, R=R, trk=1.06, zF=4.2, zB=-4.6, tint='GLASS_TINT', h=.045, r=(.10, .05), nose=.10, tail=.05, plate='СВ 7012 ЛЯ', cowl=5.0, mats=dict(STRIPE=pbr((.60, .05, .05), .3), STRIPE2=pbr((.05, .22, .12), .3), RIMPAINT=pbr((.6, .6, .6), .5)))
    cabfront(c, .75, 4.55, .62, 1.1, 1.20); A.add('body', 'CARPET', cbox(2.3, .02, 9.8, (0, .95, -.7)))
    for k in range(8):
        for sg in (1, -1): z = -4.2 + k * .95; A.add('body', 'SEAT', bevel(cbox(.88, .12, .44, (sg * .72, 1.40, z + .1)), .03, 1)); A.add('body', 'SEAT', xf(bevel(cbox(.88, .70, .10), .03, 1), rot((1, 0, 0), -10), (sg * .72, 1.74, z - .16)))
    for sg in (1, -1): p = A_([sg * 1.16, 2.62, 5.22]); A.add('body', 'PLASTIC', tube([p, p + [sg * .12, .02, .22], p + [sg * .16, -.12, .30]], .018, 8)); A.add('body', 'PLASTIC', bevel(cbox(.10, .42, .26, tuple(p + [sg * .16, -.30, .30])), .03, 2))
    for n, x, z, sg in (('wheel_FL', 1.06, zf, 1), ('wheel_FR', -1.06, zf, -1), ('wheel_RL', 1.06, zr, 1), ('wheel_RR', -1.06, zr, -1)): wheels(c, n, (x, R, z), 'truck', R, .29, .285, sg, False)
    finish(c, OUT, 6)
def hazard_tex(c1=(215, 25, 20), c2=(238, 238, 234), w=1024, h=128):
    im = Image.new('RGB', (w, h), c2); d = ImageDraw.Draw(im)
    for i in range(-2, 10): x = i * 128; d.polygon([(x, h), (x + 64, h), (x + 64 + h, 0), (x + h, 0)], fill=c1)
    return png(im)
def truckcab(name, OUT, col, load, blade=None, zrs=(-1.55,), R=.50, plate='СВ 9090 СП', chassis=(-3.1, 2.3), w=1.0, box=None):
    """cab-over lorry; load(A) builds the body, blade(A) the plough"""
    zf = 1.55; zr = zrs[0]; W = 1.24 * w; side = curve([(2.62, .52), (2.70, .62), (2.72, .95), (2.70, 1.45)], 5) + curve([(2.69, 1.55), (2.62, 2.10), (2.52, 2.62), (2.34, 2.84)], 6) + curve([(2.10, 2.93), (1.4, 2.96), (.85, 2.92)], 5) + [(.72, 2.80), (.70, .86), (.98, .80), (2.10, .80), (2.20, .52)]
    plan = [(2.72, 0), (2.69, .55 * w), (2.58, .95 * w), (2.36, W - .05), (2.0, W), (.75, W), (.70, W - .04), (.70, 0)]; ws = rnd(mirp([(0, 1.60), (W - .20, 1.60), (W - .24, 2.44), (0, 2.52)]), .07, False); df = poly([(2.26, .95), (2.26, 1.62), (2.12, 2.62), (1.02, 2.66), (1.02, .95)]); wf = rnd(poly([(2.17, 1.62), (2.05, 2.46), (1.13, 2.50), (1.13, 1.62)]), .05, False)
    o = dict(ws=ws, doors=[(df, wf, 2.24, (1.16, 1.42))], rw=rnd(sbox(-.55, 1.75, .55, 2.35), .05, False), lampsF=[(rnd(sbox(W - .62, .82, W - .24, 1.04), .03, False), 'LENS'), (rnd(sbox(W - .22, .84, W - .06, 1.02), .01, False), 'LAMP_IND')], bulb=[(W - .52, .93, .07), (W - .34, .93, .055)], grille=(rnd(mirp([(0, 1.12), (.74 * w, 1.12), (.78 * w, 1.50), (0, 1.50)]), .03, False), 5), bump=[('PLASTIC', .50, .76, .02, 'f')], plates=[(.63, False)], mir=(W - .02, 2.05, 2.24, .22, .42), seams=[(stroke([(.6, 1.06), (2.8, 1.06)], .006), (1, -1))])
    c, A, F, B, Xs = big(name, OUT, col, side, plan, [(.4, .04), (.8, 0), (1.6, 0), (2.5, .06), (2.9, .14), (3.1, .2)], o, zf=zf, zr=zr, R=R, trk=1.02 * w, zF=2.0, zB=1.0, rear_arch=False, h=.034, r=(.08, .05), nose=.12, plate=plate, cowl=2.4, mats=dict(RIMPAINT=pbr((.55, .55, .55), .5), ORANGE=pbr((.86, .20, .015), .4), YELLOW=pbr((.85, .52, .03), .4), BEACON=pbr((.98, .42, .02), .1), HAZ=pbr((1, 1, 1), .5), SALT=pbr((.72, .71, .68), .95), CANVAS=pbr((.10, .19, .28), .9), BOXW=pbr((.70, .71, .72), .45)), imgs=dict(HAZ=hazard_tex()))
    cabfront(c, 1.10, 1.98, .55, W - .08, 1.50); a, b = chassis
    for sg in (1, -1): A.add('body', 'IRON', cbox(.08, .24, b - a, (sg * .40, .80, (a + b) / 2))); A.add('body', 'IRON', bevel(cbox(.42, .46, .80, (sg * .82 * w, .68, .20)), .06, 2)); A.add('body', 'PLASTIC', cbox(.36, .10, .50, (sg * (W - .22), .62, 1.55 - .78)))
    for zz in zrs:
        A.add('body', 'IRON', cyl(.09, 1.9 * w, 'x', (0, R, zz), 16)); A.add('body', 'IRON', Manifold.sphere(.19, 20).translate((0, R, zz)))
        for sg in (1, -1): t = pX(poly([(zz + math.cos(q) * (R + .09), R + math.sin(q) * (R + .09)) for q in np.linspace(.35, 2.8, 14)] + [(zz + math.cos(q) * (R + .075), R + math.sin(q) * (R + .075)) for q in np.linspace(2.8, .35, 14)]), .56 * w, 1.24 * w); A.add('body', 'PLASTIC', t if sg > 0 else mirx(t)); A.add('body', 'RUBBER', cbox(.55 * w, .42, .012, (sg * .92 * w, .44, zz - R - .12)))
    A.add('body', 'IRON', cyl(.13, .85, 'z', (-.72 * w, .62, -.55), 20)); A.add('body', 'STEEL', cyl(.055, 1.9, 'y', (-.95 * w, 1.95, .56), 16)); zt = a
    for sg in (1, -1):
        for x0, m in ((.98, 'LAMP_TAIL'), (.84, 'LAMP_IND'), (.72, 'LAMP_REV')): A.add('body', m, bevel(cbox(.12, .10, .04, (sg * x0 * w, .78, zt - .02)), .01, 1))
        A.add('body', 'IRON', cbox(1.2 * w, .12, .05, (sg * .6 * w, .78, zt + .02)))
    A.add('body', 'PLASTIC', bevel(cbox(.95, .05, .22, (0, 2.985, 2.05)), .02, 2))
    for i, x in enumerate((-.36, .36)): A.node(f'beacon_{i}', (x, 3.08, 2.05), 'body'); A.add(f'beacon_{i}', 'BEACON', lathe([(0, 0), (.075, 0), (.072, .11), (.05, .145), (0, .15)], 'y', 24, (x, 3.01, 2.05)), ang=50, ao=False)
    load(A); 
    if blade: blade(A)
    A.node('wheel_FL', (1.02 * w, R, zf)); wheel(A, 'wheel_FL', 'truck', R, .28, .285, 1, False); A.clone('wheel_FR_m', 'wheel_FL', (-1.02 * w, R, zf), A.node('wheel_FR', (-1.02 * w, R, zf)), True)
    for i, zz in enumerate(zrs):
        for nm, sg in (('L', 1), ('R', -1)): n = f'wheel_R{nm}{i or ""}'; A.node(n, (sg * .93 * w, R, zz)); [A.clone(f'{n}_m{k}', 'wheel_FL', (sg * x * w, R, zz), n, sg < 0) for k, x in enumerate((1.04, .76))]
    finish(c, OUT, 7)
def blade_front(kind='straight', mat='ORANGE', W=3.1):
    def f(A):
        n = 'blade'; A.node(n, (0, .62, 3.0), 'body', extras={'hinge': 'x', 'open': -.28}); prof = [(3.32 + .30 * math.cos(q) - .30, .62 + .56 * math.sin(q)) for q in np.linspace(-1.25, 1.35, 12)]
        def mold(x0, x1, yaw, cx=0): C = [(z, y) for z, y in prof]; P = Polygon(C + [(z - .018, y) for z, y in C[::-1]]).buffer(0); m = pX(P, x0, x1); return m.translate((0, 0, -3.3)).rotate((0, yaw, 0)).translate((cx, 0, 3.3))
        ms = [mold(-W / 2, W / 2, 14)] if kind == 'straight' else [mold(0, W / 2 / math.cos(.45), 26), mold(-W / 2 / math.cos(.45), 0, -26)]
        for m, yaw, a, b in zip(ms, (14,) if kind == 'straight' else (26, -26), (-W / 2,) if kind == 'straight' else (0, -W / 2 / math.cos(.45)), (W / 2,) if kind == 'straight' else (W / 2 / math.cos(.45), 0)):
            A.add(n, mat, m, ang=40); T = lambda q: q.translate((0, 0, -3.3)).rotate((0, yaw, 0)).translate((0, 0, 3.3)); A.add(n, 'STEEL', T(cbox(b - a, .14, .03, ((a + b) / 2, .13, 3.135)))); A.add(n, 'RUBBER', T(cbox(b - a, .16, .02, ((a + b) / 2, 1.24, 3.17))));
            hz = T(cbox(b - a, .15, .012, ((a + b) / 2, 1.02, 3.352))); q = math.radians(yaw); A.add(n, 'HAZ', hz, uvf=lambda C, nn, q=q: np.stack([(C[..., 0] * math.cos(q) - (C[..., 2] - 3.3) * math.sin(q)) / 1.2, (C[..., 1] - .945) / .15], -1))
            for x in np.linspace(a + .15, b - .15, 6): A.add(n, 'IRON', T(cbox(.03, .92, .09, (x, .62, 3.18))))
            for x in (a + .05, b - .05): A.add(n, 'ORANGE', T(cyl(.012, .55, 'y', (x, 1.42, 3.2), 10)))
        for sg in (1, -1): A.add(n, 'IRON', cbox(.10, .12, .62, (sg * .42, .46, 2.92))); A.add('body', 'IRON', cbox(.12, .50, .10, (sg * .42, .62, 2.66))); A.add('body', 'STEEL', tube([(sg * .20, .95, 2.68), (sg * .22, .72, 3.08)], .028, 12)); A.add('body', 'IRON', tube([(sg * .20, .98, 2.66), (sg * .21, .85, 2.86)], .042, 12))
    return f
def spreader(A):
    q = pX(poly([(-2.95, 1.95), (.30, 1.95), (.10, 1.10), (-2.75, 1.10)]), -1.10, 1.10); h = Manifold.batch_hull([cbox(2.2, .02, 3.1, (0, 2.0, -1.33)), cbox(.7, .02, 2.8, (0, 1.12, -1.33))]); i = Manifold.batch_hull([cbox(2.14, .02, 3.04, (0, 2.02, -1.33)), cbox(.64, .02, 2.74, (0, 1.16, -1.33))]); A.add('body', 'ORANGE', h - i); A.add('body', 'IRON', cbox(.9, .10, 3.2, (0, 1.0, -1.35)))
    X, Z = np.meshgrid(np.linspace(-1.0, 1.0, 15), np.linspace(-2.8, .15, 20), indexing='ij'); Y = 1.90 + .28 * np.exp(-(X / .55) ** 2) + .03 * np.sin(X * 9 + Z * 7); P, T = grid(np.stack([X, Y, Z], -1)); A.add('body', 'SALT', (P, T[:, ::-1]), ang=60)
    for z in np.linspace(-2.7, .05, 5): A.add('body', 'ORANGE', Manifold.batch_hull([cbox(.05, .05, .05, (1.12, 1.98, z)), cbox(.05, .05, .05, (.40, 1.12, z))])); A.add('body', 'ORANGE', Manifold.batch_hull([cbox(.05, .05, .05, (-1.12, 1.98, z)), cbox(.05, .05, .05, (-.40, 1.12, z))])); A.add('body', 'IRON', cbox(2.1, .02, .02, (0, 2.03, z)))
    for x in np.linspace(-.95, .95, 9): A.add('body', 'IRON', cbox(.012, .012, 3.0, (x, 2.045, -1.33)))
    A.add('body', 'IRON', cbox(.34, .62, .26, (0, .82, -3.02))); A.node('spinner', (0, .46, -3.12), 'body'); A.add('spinner', 'STEEL', cyl(.27, .02, 'y', (0, .46, -3.12), 28)); [A.add('spinner', 'STEEL', cbox(.22, .05, .012, (.13, .49, 0)).rotate((0, k * 60, 0)).translate((0, 0, -3.12))) for k in range(6)]; A.add('body', 'HAZ', cbox(2.2, .16, .02, (0, .98, -3.17)), uvf=lambda C, n: np.stack([C[..., 0] / 1.2, (C[..., 1] - .9) / .16], -1))
def tipper(A):
    b = cbox(2.4, .92, 3.5, (0, 1.56, -1.40)) - cbox(2.3, .92, 3.4, (0, 1.62, -1.40)); A.add('body', 'YELLOW', b); [A.add('body', 'YELLOW', cbox(.07, .90, .07, (sg * 1.235, 1.56, z))) for sg in (1, -1) for z in np.linspace(-3.05, .25, 6)]; A.add('body', 'YELLOW', cbox(2.5, .08, 3.56, (0, 2.03, -1.40)) - cbox(2.3, .2, 3.4, (0, 2.03, -1.40))); A.add('body', 'IRON', cbox(.9, .14, 3.3, (0, 1.02, -1.4)))
    X, Z = np.meshgrid(np.linspace(-1.14, 1.14, 15), np.linspace(-3.08, .28, 20), indexing='ij'); Y = 1.80 + .30 * np.exp(-(X / .7) ** 2 - ((Z + 1.4) / 1.3) ** 2) + .03 * np.sin(X * 9 + Z * 7); P, T = grid(np.stack([X, Y, Z], -1)); A.add('body', 'SALT', (P, T[:, ::-1]), ang=60); A.add('body', 'HAZ', cbox(2.3, .16, .02, (0, 1.2, -3.16)), uvf=lambda C, n: np.stack([C[..., 0] / 1.2, (C[..., 1] - 1.12) / .16], -1)); A.node('spinner', (0, .52, -3.35), 'body'); A.add('spinner', 'STEEL', cyl(.25, .02, 'y', (0, .52, -3.35), 28)); A.add('body', 'IRON', cbox(.5, .5, .3, (0, .82, -3.28)))
def cargobox(A):
    A.add('body', 'BOXW', bevel(cbox(2.46, 2.35, 5.6, (0, 2.22, -2.30)), .03, 2)); [A.add('body', 'STEEL', cbox(.03, 2.3, .03, (sg * 1.235, 2.22, z))) for sg in (1, -1) for z in np.linspace(-4.9, .3, 8)]; A.add('body', 'IRON', cbox(2.4, .10, 5.6, (0, 1.0, -2.3))); [A.add('body', 'STEEL', cyl(.018, 2.2, 'y', (sg * .25, 2.22, -5.13), 10)) for sg in (1, -1)]; [A.add('body', 'PLASTIC', bevel(cbox(.04, .42, 1.9, (sg * 1.18, .72, -1.0)), .01, 1)) for sg in (1, -1)]
def plow1(OUT): truckcab('plow1', OUT, (.86, .20, .015), spreader, blade_front('straight'), (-1.55,), plate='СВ 4501 ПБ')
def plow2(OUT): truckcab('plow2', OUT, (.85, .52, .03), tipper, blade_front('vee', 'YELLOW', 3.0), (-1.1, -2.35), chassis=(-3.2, 2.3), plate='СВ 4502 ПБ')
def plow3(OUT): truckcab('plow3', OUT, (.12, .30, .16), spreader, blade_front('straight', 'ORANGE', 2.8), (-1.45,), R=.56, w=.94, plate='СВ 4503 ПБ')
def truck(OUT): truckcab('truck', OUT, (.05, .13, .30), cargobox, None, (-3.2,), chassis=(-5.05, 2.3), plate='РВ 2230 ДЖ')
if __name__ == '__main__':
    OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
    for n in sys.argv[2:]: t = time.time(); globals()[n](OUT); print(n, '%.1f s' % (time.time() - t))
