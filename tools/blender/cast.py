# executed inside wardrobe.py
from PIL import Image, ImageDraw, ImageFont
FB = os.environ.get('GFONT', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
def T_(t, col, size=130, stroke=0):
    f = ImageFont.truetype(FB, size); x0, y0, x1, y1 = f.getbbox(t, stroke_width=stroke); im = Image.new('RGBA', (x1 - x0 + 20, y1 - y0 + 20)); ImageDraw.Draw(im).text((10 - x0, 10 - y0), t, font=f, fill=tuple(int(c * 255) for c in col) + (255,), stroke_width=stroke); return np.asarray(im).astype(np.float32) / 255
def d_(**k): return k
def det(x):
    o = {}
    for k, v in x.items():
        a, b = k.split('.')
        if a in ('cheek',): o[f'cheek/l-cheek-{b}'] = v; o[f'cheek/r-cheek-{b}'] = v
        elif a == 'eye': o[f'eyes/l-eye-{b}'] = v; o[f'eyes/r-eye-{b}'] = v
        elif a == 'ear': o[f'ears/l-ear-{b}'] = v; o[f'ears/r-ear-{b}'] = v
        else: o[f'{a}/{a}-{b}'] = v
    return o
def crest(kind):   # invented emblems
    im = np.zeros((420, 420, 4), np.float32); o = lambda c, r, w, col, n=8, rot=22.5: cv2.polylines(im, [np.array([[c[0] + r * math.cos(math.radians(rot + 360 / n * i)), c[1] + r * math.sin(math.radians(rot + 360 / n * i))] for i in range(n)], np.int32)], True, col + (1.,), w, cv2.LINE_AA)
    if kind == 'mono':
        g = (.72, .64, .50); o((210, 120), 78, 9, g); o((210, 290), 78, 9, g); cv2.line(im, (110, 330), (180, 90), g + (1.,), 10, cv2.LINE_AA); cv2.line(im, (180, 90), (240, 90), g + (1.,), 10, cv2.LINE_AA); cv2.line(im, (240, 90), (310, 330), g + (1.,), 10, cv2.LINE_AA); cv2.line(im, (90, 330), (130, 330), g + (1.,), 10, cv2.LINE_AA); cv2.line(im, (290, 330), (330, 330), g + (1.,), 10, cv2.LINE_AA)
    if kind == 'torpedo':
        w = (.95, .93, .86); cv2.ellipse(im, (210, 150), (120, 46), 0, 0, 360, w + (1.,), -1, cv2.LINE_AA); cv2.fillPoly(im, [np.array([[90, 150], [40, 90], [60, 150], [40, 210]], np.int32)], w + (1.,), cv2.LINE_AA); cv2.circle(im, (270, 140), 14, (.8, .1, .1, 1.), -1, cv2.LINE_AA)
        for i in range(3): cv2.circle(im, (150 + i * 60, 260), 26, w + (1.,), 6, cv2.LINE_AA)
    if kind == 'fan':   # three mountain ridges
        for i in range(3): cv2.polylines(im, [np.array([[30, 330 - i * 80], [140, 210 - i * 80], [200, 265 - i * 80], [300, 150 - i * 60], [395, 330 - i * 80]], np.int32)], False, (.07, .07, .08, 1.), 22, cv2.LINE_AA)
    return im
# ================================================================ outfits
def w_lawrence(ch):
    b = ch.b; J = b.J; nk = J['neck'][1]; hem = J['hips'][1] - .06; yz = nk - .13
    t = top(ch, 'tee', .008, J['spine'][1], 8, sleeve=lambda b: b.fw(*ARM) > .5, drape=None, size=256, neckcut=.62); t.fill((.045, .045, .05)); t.dt = ('fabric', .9)
    q = top(ch, 'hoodie', .026, hem, 18, open_=lambda y: np.where(y > yz, (y - yz) * .42, -1), collar=[(.012, .012), (.030, lambda o: .026 + .02 * np.clip(-o[:, 2], 0, 1)), (.028, lambda o: .050 + .035 * np.clip(-o[:, 2], 0, 1)), (-.004, lambda o: .068 + .040 * np.clip(-o[:, 2], 0, 1)), (lambda o: -.035 - .05 * np.clip(-o[:, 2], 0, 1), lambda o: .066 + .035 * np.clip(-o[:, 2], 0, 1))])
    q.fill((.048, .048, .054)); p = q.pos; base_seams(ch, q); cuffs(ch, q, (.04, .04, .045), .055); g = (.50, .50, .52)
    q.zipper(0, hem, yz + .003, (.45, .45, .47), .006); V_ = np.abs(np.abs(p[..., 0]) - (p[..., 1] - yz) * .42 - .006) * .92; q.paint((p[..., 1] > yz) * (q.nor[..., 2] > .1) * np.exp(-(V_ / .0042) ** 4), g, .8)
    for sg in (1, -1): f = (p[..., 1] - (nk - .20) - np.abs(p[..., 0]) * .20); q.paint(np.exp(-(f / .0022) ** 2) * (p[..., 0] * sg > .03) * (q.nor[..., 2] > .0) * (np.abs(p[..., 0]) < .19), (.26, .26, .28), .5)
    q.decal(crest('mono'), .105, nk - .255, .088, .4); q.line(p[..., 1] - hem - .05, .0015); q.h += (p[..., 1] < hem + .05) * np.sin(np.arctan2(p[..., 0], p[..., 2]) * 150) * .3; q.grime((.3, .3, .3), .05); q.dt = ('fleece', .95)
    q = pants(ch, 'pants', .024); q.fill((.055, .055, .062)); jeans_lines(ch, q, (.09, .09, .10)); q.dt = ('twill', .9); boots(ch, .20, (.07, .062, .058), paint=laces)
def laces(ch, q):
    p = q.pos
    for S_ in 'LR': f = ch.b.J['foot' + S_]; dx = np.abs(p[..., 0] - f[0] * 1.03); m = (dx < .028) & (q.nor[..., 2] + q.nor[..., 1] > .5) & (p[..., 2] > f[2] + .02) & (p[..., 1] > .055); q.paint(m * (np.sin(p[..., 1] * 2 * np.pi / .02 + dx * 60) > .5), (.16, .13, .10), .8)
def jeans_lines(ch, q, st, pockets=True):
    p = q.pos; J = ch.b.J; w = J['hips'][1]; q.h -= np.exp(-(q.edge / .002) ** 2) * .4
    for S_, sg in (('L', 1), ('R', -1)):
        q.line(np.where(q.nor[..., 2] > .2, p[..., 1] - (w - .02) + np.abs(np.abs(p[..., 0]) - .07) * .8, 9), .0012, st) if pockets else None
        if pockets: bx = np.maximum(np.abs(np.abs(p[..., 0]) - .085) - .062, np.abs(p[..., 1] - (w - .12)) - .07); q.line(np.where(q.nor[..., 2] < -.2, bx, 9), .0012, st)
        kn = J['shin' + S_][1]; q.h += np.exp(-((p[..., 1] - kn) / .06) ** 2) * np.sin((p[..., 1] - kn) * 190 + np.abs(p[..., 0]) * 40) * .22 * (np.abs(q.noise(18, 5)) > .45)
def w_lyubomir(ch):
    b = ch.b; J = b.J; nk = J['neck'][1]; hem = J['hips'][1] - .09; q = top(ch, 'shell', .032, hem, 22, collar=[(.02, -.006), (.045, -.010), (.068, -.006), (.071, -.011), (.055, -.016)], drape=dict(shrink=-.10, bend=.9, frames=30), hull=.75); p = q.pos; red = (.80, .045, .125); blk = (.035, .035, .042); cy = J['chest'][1] + .005; q.fill(red)
    a = q.bone(*ARM); tors = a < .5; q.paint(tors * sm(.002, -.002, p[..., 1] - cy - .02 * np.cos(p[..., 0] * 9)), blk); q.line(np.where(tors, p[..., 1] - cy - .02 * np.cos(p[..., 0] * 9), 9), .0012)
    for S_, sg in (('L', 1), ('R', -1)):
        E_, H_, A_ = J['fore' + S_], J['hand' + S_], J['arm' + S_]; d = (H_ - E_) / np.linalg.norm(H_ - E_); t = (p - E_) @ d + .06 * q.nor[..., 1]; m = (~tors) & (p[..., 0] * sg > 0); q.paint(m * sm(-.052, -.048, t), blk); q.line(np.where(m, t + .05, 9), .0012); L_ = np.linalg.norm(H_ - E_); q.paint(m * sm(L_ - .055, L_ - .052, t) * (q.nor[..., 1] > .05), red, .5)
    base_seams(ch, q); q.zipper(0, hem, nk + .10, (.03, .03, .035), .008); q.line(np.where((q.nor[..., 2] > .2) & (p[..., 1] > cy + .05) & (p[..., 1] < nk - .06), p[..., 0] - .085 - (p[..., 1] - cy) * .06, 9), .0035, (.03, .03, .035), .6); q.decal(crest('fan'), .115, nk - .075, .045, .3); 
    for sg in (1, -1): q.line(np.where((q.nor[..., 2] > .1) & (p[..., 1] < cy - .06) & (p[..., 1] > hem + .05), p[..., 0] * sg - .12 - (p[..., 1] - hem) * .12, 9), .0028, (.10, .10, .11), .5)
    limbfolds(ch, q, .8); q.grime((.5, .45, .4), .06); q.dt = ('nylon', .6)
    q = pants(ch, 'pants', .024, drape=dict(shrink=-.10, bend=.5), flare=.012); q.fill((.04, .04, .046)); p = q.pos; pant_seams(ch, q); limbfolds(ch, q, .8, True); tx = np.rot90(T_('ЛЮБО СПОРТ', (.93, .93, .93)), 1); q.decal(tx, J['thighL'][0] + .045, J['thighL'][1] - .20, .055, .35); q.dt = ('nylon', .6)
    ch.mhcloth('shoes05', 'shoes', 512, recolor=white_leather); gumsole(ch, (.62, .28, .10))
def white_leather(i):
    l = cv2.cvtColor(i.astype(np.float32), cv2.COLOR_RGB2GRAY); hp = l - cv2.GaussianBlur(l, (0, 0), 5); return np.clip(np.array([.86, .855, .83]) * (1 + np.clip(hp, -.30, .16)[..., None] * 1.3), 0, 1)
def pant_seams(ch, q):
    p = q.pos; J = ch.b.J; ax = np.interp(p[..., 1], [J['footL'][1], J['shinL'][1], J['thighL'][1]], [J['footL'][2], J['shinL'][2], J['thighL'][2]]); q.line(np.where(np.abs(q.nor[..., 0]) > .4, p[..., 2] - ax, 9), .0012, None, -.5); q.line(np.where(p[..., 1] > J['thighL'][1] - .08, p[..., 0], 9), .0012, None, -.5)
def gumsole(ch, col):
    b = ch.b
    for S_, sg in (('L', 1), ('R', -1)):
        P = [p for p in ch.parts if p[0] == 'shoes'][-1][1]; w = P[(P[:, 0] * sg > 0) & (P[:, 1] < P[:, 1].min() + .03)]; y0 = P[:, 1].min(); hu = cv2.convexHull(w[:, [0, 2]].astype(np.float32))[:, 0]; hu = _resample(hu, 40); c = hu.mean(0); o = (hu - c) / np.linalg.norm(hu - c, axis=1, keepdims=True); hu = hu + o * .003; n = 40; P2 = []
        for y, k in ((-.004, -.002), (0, .001), (.016, .001), (.018, -.003)): P2 += [[x + q[0] * k, y0 + y, z + q[1] * k] for (x, z), q in zip(hu, o)]
        T = []
        for r in range(3):
            for i in range(n): a, e = r * n + i, r * n + (i + 1) % n; T += [[a, e, a + n], [e, e + n, a + n]]
        P2 += [[c[0], y0 - .004, c[1]]]; T += [[(i + 1) % n, i, 4 * n] for i in range(n)]; P2 = np.array(P2); T = np.array(T); N = normals(P2, T)
        if ((P2 - [c[0], y0, c[1]]) * N).sum() < 0: T = T[:, ::-1]; N = -N
        W = np.zeros((len(P2), len(mh.NAMES))); t = sm(b.J['toe' + S_][2] - .02, b.J['toe' + S_][2] + .03, P2[:, 2]); W[:, mh.NAMES.index('foot' + S_)] = 1 - t; W[:, mh.NAMES.index('toe' + S_)] = t; ch.solid('sole', P2, T, 'SOLE', col, .8, 0, W, N)
def stains(q, n, cy, seed=4, col=(.45, .24, .08), spread=(.12, .14)):
    r = np.random.default_rng(seed); p = q.pos
    for _ in range(n): x, y, s_ = r.normal() * spread[0], cy + r.normal() * spread[1], r.uniform(.008, .028); d = np.hypot(p[..., 0] - x, p[..., 1] - y) + (q.noise(60, int(r.integers(99))) - .5) * .02; q.paint(sm(s_, s_ * .7, d) * (q.nor[..., 2] > 0) * r.uniform(.25, .6), np.array(col) * r.uniform(.6, 1.3))
def w_stefan(ch):
    b = ch.b; J = b.J; nk = J['neck'][1]; hem = J['hips'][1] - .07; lim = lambda b: (b.fw('foreL', 'foreR', 'ftwL', 'ftwR') > .5) | (np.linalg.norm((b.V - np.where(b.V[:, :1] > 0, J['armL'], J['armR'])), axis=1) * (b.fw('armL', 'armR') > .5) > .19)
    t = top(ch, 'thermal', .009, J['chest'][1], 10, drape=dict(shrink=-.10, frames=16), size=512, neckcut=.7); t.fill((.80, .79, .75)); t.h += np.sin(t.uv[0, 0] + t.pos[..., 0] * 1400 + t.pos[..., 1] * 1400) * .12; cuffs(ch, t, (.76, .75, .70), .05); t.grime((.55, .48, .35), .3); t.dt = ('fabric', .9)
    q = top(ch, 'polo', .024, hem, 16, sleeve=lim, neckcut=.75, collar=[(.012, -.004), (.026, -.006), (.030, .002), (.018, .014), (-.006, .024), (-.020, .027)], drape=dict(shrink=-.05)); p = q.pos; red = (.78, .055, .035); q.fill(red); base_seams(ch, q); ph = (np.abs(p[..., 0]) < .017) & (q.nor[..., 2] > .2) & (p[..., 1] > nk - .16); q.paint(ph & (np.abs(p[..., 0] - .004) < .006), (.92, .9, .87)); q.line(np.where((q.nor[..., 2] > .2) & (p[..., 1] > nk - .16), np.abs(p[..., 0]) - .017, 9), .0012)
    for y in (nk - .035, nk - .075, nk - .115): d = np.hypot(p[..., 0], p[..., 1] - y); q.paint(sm(.0062, .0052, d) * (q.nor[..., 2] > 0), (.55, .03, .03), 1.2)
    q.decal(T_('ТОРПЕДО', (.95, .94, .9)), -.095, nk - .115, .098, .35); q.decal(crest('torpedo'), .10, nk - .115, .062, .4); q.line(p[..., 1] - hem - .025, .0012); stains(q, 16, J['spine'][1] + .06); q.grime((.35, .1, .05), .22, 8); q.dt = ('fabric', .9)
    q = pants(ch, 'pants', .034, drape=dict(shrink=-.05), size=1024); q.fill((.04, .04, .045)); p = q.pos; side = np.abs(q.nor[..., 0]) > .72; out = p[..., 0] * np.sign(q.nor[..., 0]) > 0
    for S_, sg in (('L', 1), ('R', -1)): ax = J['thigh' + S_][0] + (J['foot' + S_][0] - J['thigh' + S_][0]) * np.clip((J['thigh' + S_][1] - p[..., 1]) / (J['thigh' + S_][1] - J['foot' + S_][1]), 0, 1); q.paint((p[..., 0] * sg > ax * sg) * (np.abs(q.nor[..., 2]) < .55) * (q.nor[..., 0] * sg > .3), (.17, .17, .18), .15)
    q.decal(T_('ЗЕВС', (.85, .85, .85)), J['thighL'][0] + .02, J['thighL'][1] - .10, .05, .3); q.grime((.4, .35, .3), .2); q.dt = ('nylon', .62); ch.mhcloth('shoes06', 'shoes', 512, recolor=lambda i: np.clip(np.repeat(i.mean(2, keepdims=True), 3, 2) * 1.5 + .12, 0, 1)); gumsole(ch, (.75, .22, .07))
def w_danche(ch):
    b = ch.b; J = b.J; nk = J['neck'][1]; q = top(ch, 'knit', .015, J['hips'][1] - .04, 14, hull=.55, drape=dict(shrink=-.03, frames=14), size=1024, neckcut=.35); q.tile(TEX + 'coral_knit_a.png', .14); q.h += (q.col[..., 1] - .35) * 1.6; q.dt = ('fabric', .9)
    q = top(ch, 'furcoat', .036, J['spine'][1] - .05, 22, open_=lambda y: .055 + (y - J['spine'][1]) * .12, collar=[(.012, .02), (.03, .045), (.012, .07), (-.03, .075), (-.055, .06)], drape=dict(shrink=-.03, frames=18)); q.tile(TEX + 'fleece_a.png', .16); q.col *= np.array([.95, .92, .86]) * 1.12; q.h += (q.col[..., 1] - .8) * 2.2; q.grime((.6, .55, .45), .1); q.dt = ('fleece', 1.); q.sheen = .4
    q = pants(ch, 'leggings', .006, drape=None, size=512, smooth=8); q.fill((.022, .022, .026)); q.h += q.noise(40, 2) * .25; q.dt = ('nylon', .32); boots(ch, .40, (.035, .03, .035), paint=lambda c, q: q.paint(sm(.375, .385, q.pos[..., 1]), (.85, .82, .76), .8)); earrings(ch, .027, .0017)
def w_milena(ch):
    b = ch.b; J = b.J; nk = J['neck'][1]; hem = J['hips'][1] - .05; q = top(ch, 'shirt', .012, hem, 12, drape=dict(shrink=-.05, frames=20), neckcut=.35); p = q.pos; q.fill(rgb('2f9f98')); ax = bodyaxis(b)
    a = q.bone(*ARM); s_ = p[..., 1] + np.where(a > .5, np.abs(p[..., 0]) * .35, 0) + .012 * np.sin(p[..., 0] * 7)
    for c0, w0, c in ((.010, .0032, 'f2f0ea'), (.034, .003, 'e98fa8'), (.056, .0022, 'e8a45c'), (.076, .002, '9cc67a')): r = (s_ % .092) - c0; q.paint(np.clip(1.5 - np.abs(r) / w0, 0, 1), rgb(c))
    q.grime((.3, .4, .3), .12); q.dt = ('fabric', .92)
    q = top(ch, 'cardigan', .030, hem - .03, 20, open_=lambda y: .070 + (y - hem) * .06, drape=dict(shrink=-.04, frames=20)); q.fill((.27, .155, .10)); p = q.pos; cuffs(ch, q, (.22, .125, .08), .06); q.grime((.5, .4, .3), .2); 
    for y in np.arange(hem + .03, nk - .12, .085): q.paint(sm(.0095, .008, np.hypot(np.abs(p[..., 0]) - (.082 + (y - hem) * .06), p[..., 1] - y)) * (q.nor[..., 2] > .1) * (p[..., 0] > 0), (.10, .06, .04), 1.2)
    q.dt = ('knit', .97)
    q = skirt(ch, 'skirt', J['hips'][1] + .08, .30, lambda f: .012 + .085 * f, size=1024); q.fill((.105, .095, .12)); p = q.pos; q.tile(TEX + 'tablecloth_a.png', .55, ((q.nor[..., 2] > .30) & (p[..., 1] < J['hips'][1] + .055) & (p[..., 1] > .46) & (np.abs(p[..., 0]) < .19)).astype(np.float32)); q.line(np.where(q.nor[..., 2] > .28, np.maximum(np.abs(p[..., 0]) - .19, .46 - p[..., 1]), 9), .002); stains(q, 7, J['hips'][1] - .15, 9); q.dt = ('twill', .92)
    q = pants(ch, 'stockings', .006, drape=None, size=256, smooth=6); q.fill((.20, .15, .12)); q.dt = ('knit', .9); boots(ch, .17, (.20, .12, .08), paint=lambda c, q: q.paint(sm(.15, .158, q.pos[..., 1]), (.75, .70, .62), .8)); earrings(ch, .021, .0022)
def w_dida(ch):
    b = ch.b; J = b.J; nk = J['neck'][1]; hem = J['hips'][1] - .06; t = top(ch, 'tee', .008, J['spine'][1], 8, sleeve=lambda b: b.fw(*ARM) > .5, drape=None, size=256, neckcut=.6); t.fill((.03, .03, .035)); t.dt = ('fabric', .9); yz = nk - .10
    q = top(ch, 'sherpa', .034, hem, 20, open_=lambda y: np.where(y > yz, (y - yz) * .36, -1), collar=[(.025, .004), (.055, .012), (.072, .022), (.066, .030), (.035, .032)], drape=dict(shrink=-.06, bend=1.4)); q.tile(TEX + 'fleece_mottle_a.png', .42); q.h += (cv2.cvtColor(q.col.astype(np.float32), cv2.COLOR_RGB2GRAY) - .5) * .6 + (q.noise(160, 4) - .5) * 2.2 + (q.noise(300, 5) - .5) * 1.6; q.zipper(0, hem, yz, (.60, .60, .60), .007); p = q.pos; q.paint((p[..., 1] > yz) * (q.nor[..., 2] > .1) * np.exp(-((np.abs(p[..., 0]) - (p[..., 1] - yz) * .36 - .005) / .005) ** 4), (.08, .08, .09), .5); base_seams(ch, q); q.dt = ('fleece', 1.); q.sheen = .3
    q = pants(ch, 'pants', .026, drape=dict(shrink=-.05)); q.fill((.034, .034, .038)); q.h -= np.exp(-(q.edge / .002) ** 2) * .4; q.dt = ('fabric', .92); ch.mhcloth('shoes05', 'shoes', 512, recolor=pinkshoe); gumsole(ch, (.93, .93, .93)); aviators(ch); ring(ch)
def pinkshoe(i): g = i.mean(2); m = (g < .42)[..., None]; k = (i[..., 1] > i[..., 0] + .1)[..., None]; i = np.where(m, np.array([.80, .16, .38]) * (.5 + g[..., None]), np.clip(i * 1.06, 0, 1)); return np.where(k, np.array([.25, .08, .14]), i)
def ring(ch):
    for bn in ('f31L', 'f41R', 'f21R'): a, c = ch.J[bn], ch.J[bn[:2] + '2' + bn[3]]; d = c - a; P, T, N = torus(a + d * .62, .0115, .0022, d, 18, 6); ch.solid('ring', P, T, 'GOLD', (.95, .74, .36), .22, 1, bn, N)
def belt(ch, y, col, buckle=(.85, .7, .4), off=.03, w=.045):
    b = ch.b; q = Garment('belt', b).tube(y + w / 2, y - w / 2, 4, lambda f: off + 0 * f); gs = [g for g in ch.garments]; tr = G.cKDTree(np.concatenate([g.P for g in gs]))
    for _ in range(3):   # sit just outside the coat
        r = q.P - [0, 0, b.J['hips'][2]]; r[:, 1] = 0; u = r / np.linalg.norm(r, axis=1, keepdims=True); d, i = tr.query(q.P, k=6); al = np.concatenate([g.P for g in gs])[i]; ex = ((al - q.P[:, None]) * u[:, None]).sum(2).max(1); q.P += u * np.maximum(ex + .004, 0)[:, None]
    A, _, _ = G.adj(len(q.P), q.F); L = G.lap(A); [q.P.__iadd__(((L @ q.P) - q.P) * .4) for _ in range(6)]; q.hems(.003, .004); q.weights(3); q.unwrap(lambda C: (C[:, 2] > b.J['hips'][2]).astype(int), 256); q.raster(); q.fill(col); q.paint((np.abs(q.pos[..., 0]) < .026) * (q.nor[..., 2] > 0) * (np.abs(q.pos[..., 0]) > .016) + (np.abs(q.pos[..., 0]) < .026) * (q.nor[..., 2] > 0) * (np.abs(q.pos[..., 1] - y) > w / 2 - .008), buckle, 1.); q.dt = ('fabric', .5); ch.garments.append(q); return q
def longcoat(ch, col, y1=.50, collar=None, detail='twill', belt_=True, flare=.10, open_=None, buttons=None, paint=None, tee=(.03, .03, .035)):
    b = ch.b; J = b.J; nk = J['neck'][1]; wa = J['spine'][1] + .02; yz = nk - .15
    t = top(ch, 'tee', .008, J['spine'][1], 8, sleeve=lambda b: b.fw(*ARM) > .5, drape=None, size=256, neckcut=.45); t.fill(tee); t.dt = ('fabric', .9)
    q = top(ch, 'coat', .028, wa - .05, 20, open_=lambda y: np.where(y > yz, (y - yz) * .40, -1), collar=collar or [(.02, .008), (.045, .02), (.05, .035), (.01, .055), (-.045, .06)], drape=dict(shrink=-.035, bend=1.6)); q.fill(col); base_seams(ch, q); p = q.pos; q.line(np.where(q.nor[..., 2] > .2, p[..., 0] - .035, 9), .0012)
    s_ = skirt(ch, 'coattail', wa - .02, y1, lambda f: .030 + flare * f, drape=dict(frames=26)); s_.fill(col); p2 = s_.pos; s_.line(np.where(s_.nor[..., 2] > .2, p2[..., 0] - .035, 9), .0016, None, -1.)
    for g in (q, s_):
        for y in np.arange(y1 + .10, yz, .11): d = np.hypot(np.abs(g.pos[..., 0]) - .055, g.pos[..., 1] - y); g.paint(sm(.0125, .011, d) * (g.nor[..., 2] > .2), buttons or np.array(col) * .5, 1.4)
        if paint: paint(g)
        g.dt = (detail, .9)
    if belt_: belt(ch, wa - .03, np.array(col) * .7)
def w_simona(ch):
    longcoat(ch, (.036, .036, .042), .52, flare=.09, tee=(.02, .02, .024)); q = pants(ch, 'pants', .010, drape=None, size=512, smooth=8); q.fill((.03, .03, .035)); q.dt = ('twill', .85); boots(ch, .33, (.05, .043, .042)); ch.chain = True
def w_marga(ch):
    b = ch.b; J = b.J; nk = J['neck'][1]; hem = J['hips'][1] - .02; q = top(ch, 'sweater', .014, hem, 14, drape=dict(shrink=-.05, frames=20), neckcut=.6, collar=[(.02, .003), (.03, .008), (.012, .012)]); q.fill((.60, .57, .50)); cuffs(ch, q, (.55, .52, .46), .06); base_seams(ch, q); p = q.pos; ch_ = np.cos(np.abs(p[..., 0]) * 90) * np.sin(p[..., 1] * 210); q.h += ch_ * .4; stains(q, 5, J['chest'][1], 7); q.grime((.4, .33, .25), .3); q.dt = ('knit', .97)
    q = skirt(ch, 'robe', J['spine'][1] + .02, .40, lambda f: .014 + .11 * f, size=1024, drape=dict(shrink=-.03)); q.tile(TEX + 'floral_robe_a.png', .42); p = q.pos; q.line(np.where(q.nor[..., 2] > .25, p[..., 0] - .02, 9), .0016, None, -1.)
    for y in np.arange(.48, J['hips'][1], .10): q.paint(sm(.011, .0095, np.hypot(p[..., 0], p[..., 1] - y)) * (q.nor[..., 2] > .2), (.93, .88, .8), 1.3)
    stains(q, 8, J['hips'][1] - .18, 11, (.32, .2, .1)); q.dt = ('fabric', .9)
    q = top(ch, 'vest', .040, J['hips'][1] - .05, 24, sleeve=lambda b: b.fw(*ARM) > .62, open_=lambda y: .030 + np.maximum(0, y - J['chest'][1]) * .10, drape=dict(shrink=-.02, frames=16, bend=3.), collar=[(.012, .012), (.028, .02), (.03, .028), (.012, .032)]); q.fill((.055, .125, .085)); p = q.pos; yy = p[..., 1] % .062; q.h += np.sin(yy / .062 * np.pi) ** .6 * 2.6; q.h -= np.exp(-((np.minimum(yy, .062 - yy)) / .0016) ** 2) * 1.; q.col *= (.72 + .36 * np.sin(yy / .062 * np.pi)[..., None] ** .5); q.grime((.45, .40, .32), .22); q.dt = ('nylon', .5)
    q = pants(ch, 'leggings', .010, drape=dict(shrink=-.08, frames=14), size=512); q.fill((.075, .07, .085)); q.dt = ('knit', .92); boots(ch, .24, (.085, .085, .09), paint=lambda c, q: q.paint(sm(.205, .212, q.pos[..., 1]), (.62, .58, .50), .9)); earrings(ch, .017, .002)
    q = cap(ch, 'headscarf', [.092, .090, .074, .046, .026, .004, -.040, -.080, -.092], .024, 26, tile=(TEX + 'floral_scarf_a.png', .30), size=1024, detail='fabric'); q.h += np.sin(q.pos[..., 2] * 120 + np.abs(q.pos[..., 0]) * 60) * .5; knot(ch, None); ring(ch)
def w_mayor(ch): longcoat(ch, (.04, .045, .075), .46, flare=.06, buttons=(.8, .65, .35)); q = pants(ch, 'stockings', .004, drape=None, size=256, smooth=4); q.fill((.05, .045, .05)); q.dt = ('fabric', .6); boots(ch, .36, (.05, .02, .025)); earrings(ch, .008, .004, (.95, .93, .88)); silk(ch)
def silk(ch):
    b = ch.b; J = b.J; q = Garment('silk', b); n = 40; P = []; th = np.linspace(0, 2 * np.pi, n, endpoint=False); c = J['neck'] + [0, .015, .018]
    for y, r in ((.052, .066), (.040, .080), (.018, .092), (-.010, .100), (-.034, .104)): P += [[c[0] + r * 1.12 * math.sin(a), c[1] + y - .03 * max(0, math.cos(a)) * (1 if y < .03 else .4) + .004 * math.sin(a * 9 + y * 90), c[2] + r * math.cos(a)] for a in th]
    q.P = np.array(P); q.F = np.array([[k * n + i, (k + 1) * n + i, (k + 1) * n + (i + 1) % n, k * n + (i + 1) % n] for k in range(4) for i in range(n)]); d, nn = b.dist(q.P); q.P += nn * np.maximum(.008 - d, 0)[:, None]; q.subdivide(1); q.weights(2); q.unwrap(lambda C: (C[:, 2] > c[2]).astype(int), 256); q.raster(); q.tile(TEX + 'floral_scarf_a.png', .2); q.h += np.sin(q.pos[..., 1] * 300 + q.pos[..., 0] * 60); q.dt = ('fabric', .45); ch.garments.append(q)
def w_medic(col, txt='112', hat=None):
    def f(ch):
        b = ch.b; J = b.J; nk = J['neck'][1]; hem = J['hips'][1] - .10; q = top(ch, 'parka', .030, hem, 20, collar=[(.018, 0.), (.040, 0.), (.058, .003), (.060, .008), (.046, .011)], size=1024, snug=.020, drape=dict(shrink=-.08, bend=.9, frames=24)); q.fill(col); p = q.pos; base_seams(ch, q); cy = J['spine'][1] + .06; a = q.bone(*ARM)
        for y in (cy, cy - .10): m = sm(.026, .024, np.abs(p[..., 1] - y)) * (a < .5); q.paint(m, (.95, .85, .1)); q.paint(sm(.0145, .013, np.abs(p[..., 1] - y)) * (a < .5), (.86, .88, .90), .3)
        for S_, sg in (('L', 1), ('R', -1)): E_, H_ = J['fore' + S_], J['hand' + S_]; d = (H_ - E_) / np.linalg.norm(H_ - E_); t = (p - E_) @ d; m = (a > .5) * (p[..., 0] * sg > 0); q.paint(m * sm(.022, .020, np.abs(t - .06)), (.95, .85, .1)); q.paint(m * sm(.013, .012, np.abs(t - .06)), (.86, .88, .9), .3)
        q.decal(T_(txt, (.95, .95, .95)), 0, nk - .16, .20, .3, back=True); q.decal(T_('СПЕШНА ПОМОЩ', (.95, .95, .95)), .09, nk - .12, .10, .3); q.zipper(0, hem, nk + .06); q.dt = ('nylon', .6)
        q = pants(ch, 'pants', .028, drape=dict(shrink=-.08, bend=.6), flare=.012); q.fill((.06, .07, .13)); p = q.pos; q.paint(sm(.022, .02, np.abs(p[..., 1] - .30)), (.85, .87, .88), .3); q.dt = ('twill', .9); boots(ch, .22)
        if hat: cap(ch, 'beanie', [.055, .055, .045, .02, .0, .005, -.03, -.05, -.06], .012, 20, hat)
    return f
def w_rival(ch):
    b = ch.b; J = b.J; nk = J['neck'][1]; hem = J['hips'][1] - .10; yz = nk - .14; t = top(ch, 'tee', .009, J['spine'][1], 8, sleeve=lambda b: b.fw(*ARM) > .5, drape=None, size=256, neckcut=.6); t.fill((.55, .55, .5)); t.dt = ('fabric', .9)
    q = top(ch, 'kojuh', .040, hem, 22, open_=lambda y: np.where(y > yz, (y - yz) * .5, .012), collar=[(.02, .02), (.045, .045), (.03, .07), (-.02, .08), (-.05, .07)], drape=dict(shrink=-.03, bend=4., frames=18)); q.fill((.33, .185, .10)); p = q.pos; base_seams(ch, q); fur = np.maximum(sm(nk - .02, nk + .0, p[..., 1]) * (np.hypot(p[..., 0], p[..., 2] - nk * 0 - J['neck'][2]) > .0), sm(.03, .018, q.edge) * 0); q.paint(fur, (.80, .74, .62), .8); cuffs(ch, q, (.80, .74, .62), .045, False); q.paint((np.abs(p[..., 0]) < .035) * (q.nor[..., 2] > 0) * 1., (.80, .74, .62), .6); q.grime((.18, .1, .05), .4); q.dt = ('fabric', .75)
    q = pants(ch, 'jeans', .021, drape=dict(shrink=-.06, bend=.8), flare=.006); q.fill((.13, .19, .30)); p = q.pos; q.paint(sm(.55, .7, q.noise(5, 3)) * .5 * (q.nor[..., 2] > .2), (.38, .46, .58)); jeans_lines(ch, q, (.65, .42, .15)); q.dt = ('twill', .9); boots(ch, .20, (.16, .10, .06), paint=laces)
def w_track(col, stripe, hat=None):
    def f(ch):
        b = ch.b; J = b.J; nk = J['neck'][1]; hem = J['hips'][1] - .05; q = top(ch, 'trackjacket', .026, hem, 18, collar=[(.018, 0.), (.036, 0.), (.052, .002), (.054, .006), (.042, .008)], snug=.013, drape=dict(shrink=-.09, bend=.7, frames=24), size=1024); q.fill(col); p = q.pos; base_seams(ch, q); a = q.bone(*ARM)
        for k in (-.012, 0, .012): q.paint((a > .3) * np.exp(-((p[..., 2] - J['foreL'][2] * 0 - bodyaxis(b)(J['chest2'][1]) - k) / .0035) ** 4) * (q.nor[..., 1] > .0), stripe)
        q.zipper(0, hem, nk + .05, (.8, .8, .8)); cuffs(ch, q, np.array(col) * .6); q.dt = ('fabric', .74); q = pants(ch, 'pants', .027, drape=dict(shrink=-.09, bend=.6, frames=22), size=1024, flare=.012); q.fill(col); p = q.pos
        for S_, sg in (('L', 1), ('R', -1)):
            for k in (-.012, 0, .012): q.paint((q.nor[..., 0] * sg > .5) * np.exp(-((p[..., 2] - J['thigh' + S_][2] - k) / .0035) ** 4), stripe)
        pant_seams(ch, q); q.dt = ('fabric', .76); ch.mhcloth('shoes05', 'shoes', 512)
        if hat: cap(ch, 'beanie', [.055, .055, .045, .02, .0, .005, -.03, -.05, -.06], .012, 20, hat)
    return f
def w_puffer(col, legs=(.05, .05, .06), hat=None, long_=False):
    def f(ch):
        b = ch.b; J = b.J; nk = J['neck'][1]; hem = J['hips'][1] - (.12 if long_ else .04); q = top(ch, 'puffer', .046, hem, 24, collar=[(.018, 0.), (.045, .002), (.066, .006), (.068, .015), (.050, .021)], snug=.026, drape=dict(shrink=-.02, frames=14, bend=4.), size=1024); q.fill(col); p = q.pos; a = q.bone(*ARM); t = np.where(a > .5, np.abs(p[..., 0]) * .8 + (1 - p[..., 1]) * .6, p[..., 1]); yy = t % .075; q.h += np.sin(yy / .075 * np.pi) ** .6 * 3.; q.col *= (.7 + .4 * np.sin(yy / .075 * np.pi)[..., None] ** .5); q.zipper(0, hem, nk + .06); q.dt = ('nylon', .38); q = pants(ch, 'pants', .021, drape=dict(shrink=-.06, bend=.8, frames=18), size=1024, flare=.005); q.fill(legs); jeans_lines(ch, q, np.array(legs) * 1.7); q.dt = ('twill', .9); boots(ch, .24)
        if hat: cap(ch, 'beanie', [.055, .055, .045, .02, .0, .005, -.03, -.05, -.06], .012, 20, hat)
    return f
def w_suit(ch): ch.mhcloth('male_elegantsuit01', 'suit', 1024); ch.mhcloth('shoes03', 'shoes', 256)
def w_scarfcoat(ch):
    longcoat(ch, (.30, .06, .10), .44, flare=.12, belt_=False, detail='fabric'); q = pants(ch, 'stockings', .006, drape=None, size=256, smooth=4); q.fill((.12, .08, .08)); q.dt = ('knit', .9); boots(ch, .28, (.1, .07, .06)); cap(ch, 'headscarf', [.090, .088, .075, .050, .030, .006, -.040, -.080, -.092], .010, 24, tile=(TEX + 'floral_robe_a.png', .3), size=512, detail='fabric'); earrings(ch, .02)
# ================================================================ makeup
def mk_soft(ch, q): lips(ch, q, (.62, .22, .24), .45); eyeshadow(ch, q, (.18, .13, .12), .35); blush(ch, q, (.75, .35, .30), .15)
def mk_danche(ch, q): lips(ch, q, (.80, .30, .40), .75); eyeshadow(ch, q, (.05, .04, .06), .75, .017, .004); blush(ch, q, (.80, .36, .34), .28)
def mk_simona(ch, q): lips(ch, q, (.58, .28, .27), .35); eyeshadow(ch, q, (.14, .10, .10), .45, .016)
def mk_marga(ch, q): lips(ch, q, (.70, .16, .22), .6, 1.05); eyeshadow(ch, q, (.22, .34, .48), .45, .018); blush(ch, q, (.78, .28, .28), .42, .024)
def mk_dida(ch, q): lips(ch, q, (.72, .34, .34), .5); blush(ch, q, (.8, .42, .36), .2)
def mk_mayor(ch, q): lips(ch, q, (.58, .10, .13), .55, .92); eyeshadow(ch, q, (.12, .10, .12), .5, .016); blush(ch, q, (.75, .33, .30), .2)
def mk_ruddy(ch, q): spot(q, ch.lipc + [0, .045, .02], .016, (.80, .30, .24), .35); blush(ch, q, (.80, .32, .26), .32, .026)
# ================================================================ hair recipes
def h_lawrence(ch): g = H.Groom(ch.b, 2); H.long_hair(g, .235, .008, 420, (.011, 10), H.MAL, width=(.012, .020), tint=(.75, 1.2), back=.35, wisps=.4); return g, dict(col=(.060, .046, .038), tip=(.10, .072, .055))
def drape(ch, g, close=.028): g.drape = H.Drape(ch.b, ch.garments, ch.J['head'][1], close=close); return g
def h_danche(ch): g = drape(ch, H.Groom(ch.b, 3), .060); H.long_hair(g, .60, 0., 520, (.005, 5), H.FEM, width=(.016, .026)); return g, dict(col=(.022, .019, .022), tip=(.034, .028, .032))
def h_dida(ch): g = drape(ch, H.Groom(ch.b, 4)); H.long_hair(g, .46, 0., 620, (.012, 7), H.FEM, width=(.018, .030), tint=(.86, 1.12)); return g, dict(col=(.86, .70, .44), tip=(1.0, .90, .66), streak=((1.02, .94, .74), .35), root=.4)
def h_simona(ch): g = drape(ch, H.Groom(ch.b, 5)); H.long_hair(g, .52, .022, 420, (.004, 4), H.FEM, width=(.016, .026)); return g, dict(col=(.105, .066, .046), tip=(.18, .115, .08), streak=((.30, .20, .135), .22))
def short_back(ch, seed, L, line, n=900, lift=.32, clear=(.002, .008), up=.30, side=.0, w=(.008, .014)):
    g = H.Groom(ch.b, seed); P, N = g.roots(n, line); f = lambda X, R, t: np.stack([np.sign(R[:, 0]) * .12 + side, np.where(R[:, 1] > g.ey + .07, up - t * 1.4, -.75), np.full(len(X), -1.)], 1); ln = lambda p: L * (1.0 if p[1] > g.ey + .08 else .62 if p[1] > g.ey + .04 else .42); cl = np.interp(P[:, 1], [g.ey, g.ey + .05, g.ey + .10], [.25, .5, 1.]); g.grow(P, N, f, ln, 7, k=.5, lift=lift, clear=clear, width=w, strips=(0, 5), wave=(.0015, 5), cscale=cl); P, N = g.roots(n // 3, line, top=.10); g.grow(P, N, f, .022, 4, k=.6, lift=.12, clear=(.001, .003), width=w, strips=(1, 5)); return g
def h_lyubomir(ch): return short_back(ch, 6, .060, H.MAL, 900, .42, (.004, .016)), dict(col=(.13, .125, .12), streak=((.52, .51, .50), .5), root=.6)
def h_stefan(ch): return short_back(ch, 7, .034, H.BALD, 700, .2, (.002, .005), .0), dict(col=(.50, .49, .48), streak=((.76, .75, .74), .5), root=.35)
def h_milena(ch):
    g = H.Groom(ch.b, 8); P, N = g.roots(420, H.FEM); bk = np.array([0, g.ey + .055, g.c[2] - .115]); f = lambda X, R, t: bk - X + np.array([0, .02, -.02]); g.grow(P, N, f, lambda p: np.linalg.norm(p - bk) * 1.12 + .02, 9, k=.6, lift=.2, clear=(.003, .010), width=(.014, .024), strips=(0, 5)); r = g.r
    m = 46; az = r.uniform(-.75, .75, m); s0 = g.c + np.stack([np.sin(az) * .085, np.full(m, .075) + r.uniform(-.006, .008, m), np.cos(az) * .098], 1); i = ch.b.tree.query(s0)[1]; P = ch.b.V[ch.b.used[i]]; N = ch.b.N[ch.b.used[i]]; g.grow(P, N, lambda X, R, t: np.stack([R[:, 0] * 1.2, np.full(m, .15 - 1.6 * min(1, t * 2.2)), np.full(m, .9 * (1 - t))], 1), .066, 6, k=.6, lift=.7, clear=(.004, .009), width=(.014, .022), strips=(0, 5))
    m = 60; th = r.uniform(0, 6.28, m); q = r.uniform(.1, 1, m); P = bk + np.stack([np.cos(th) * .012, np.sin(th) * .012, np.zeros(m)], 1); N = np.tile([0, 0, -1.], (m, 1)); g.grow(P, N, lambda X, R, t: np.stack([np.cos(th + t * 5.5) , np.sin(th + t * 5.5), -.35 + .9 * t * np.ones(m)], 1), .15, 9, k=.9, lift=.1, clear=(.006, .03), width=(.016, .024), strips=(0, 4)); return g, dict(col=(.095, .062, .045), streak=((.24, .16, .11), .2))
def h_marga(ch):
    g = H.Groom(ch.b, 9); r = g.r; P, N = g.roots(900, H.FEM); m = (P[:, 1] < g.ey + .100) & (P[:, 2] > g.c[2] - .06); P, N = P[m], N[m]; n = len(P); ph = r.uniform(0, 6.28, n); sg = np.sign(r.normal(size=n)); u = np.cross(N, [0, 1, 0]); u /= np.linalg.norm(u, axis=1, keepdims=True) + 1e-9; w = np.cross(N, u); g.grow(P, N, lambda X, R, t: u * np.cos(ph + sg * t * 8)[:, None] + w * np.sin(ph + sg * t * 8)[:, None] + N * .45, .085, 10, k=.95, lift=.3, clear=(.006, .026), width=(.010, .017), strips=(0, 5), tint=(.7, 1.2), sub=3); return g, dict(col=(.34, .085, .055), tip=(.52, .16, .085))
# ---- supporting cast
def cut(ch, seed, L, flow, line=H.MAL, n=720, lift=.36, clear=(.003, .011), sides=.40, w=(.007, .013), wave=(.0012, 5), rough=.18, edge=.055):
    """short haircut: flow(root, t) on top, clipped sides that lie down; every strand leaves the comb direction a little"""
    g = H.Groom(ch.b, seed); P, N = g.roots(n, line); r = g.r; j = r.normal(size=(n, 3)) * rough; k = H_sm(g.ey + edge, g.ey + edge + .035, P[:, 1])[:, None]; down = np.stack([np.sign(P[:, 0]) * .1, np.full(n, -1.), np.full(n, -.55)], 1); f = lambda X, R, t: (np.asarray(flow(R, t)) + j) * k + down * (1 - k); ln = lambda p: L * (sides + (1 - sides) * float(H_sm(g.ey + edge - .02, g.ey + edge + .04, p[1]))); cl = .22 + .78 * k[:, 0]
    g.grow(P, N, f, ln, 7, k=.5, lift=lift, clear=clear, width=w, strips=(0, 5), wave=wave, cscale=cl); P, N = g.roots(n // 2, line); g.grow(P, N, lambda X, R, t: down[:len(R)] * 0 + np.stack([np.sign(R[:, 0]) * .1, np.full(len(R), -.5), np.full(len(R), -.9)], 1), .017, 3, k=.6, lift=.12, clear=(.0008, .0022), width=w, strips=(0, 4)); return g
def H_sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def under(ch, seed, line, top, L=.018, n=420, back=False):
    """what a knitted hat or a scarf leaves visible: temples, sideburns and the nape"""
    g = H.Groom(ch.b, seed); P, N = g.roots(n, line, top=top); f = (lambda X, R, t: np.stack([np.sign(R[:, 0]) * .25, np.full(len(R), .10), np.full(len(R), -1.)], 1)) if back else (lambda X, R, t: np.stack([np.sign(R[:, 0]) * .05, np.full(len(R), -1.), np.full(len(R), -.5)], 1)); g.grow(P, N, f, L, 5, k=.6, lift=.12, clear=(.0008, .0035), width=(.006, .012), strips=(0, 5)); return g
def h_mayor(ch):
    g = drape(ch, H.Groom(ch.b, 11)); part = .026; ye = g.ey - .118; ln = lambda p: max(.07, p[1] - ye + .42 * max(0, .09 - abs(p[0] - part))); r = g.r
    for n, cl, st, tn in ((300, (.004, .010), (0, 3), (.72, .98)), (330, (.011, .021), (1, 6), (.86, 1.15)), (60, (.019, .027), (5, 8), (.95, 1.2))): P, N = g.roots(n, H.FEM); g.grow(P, N, H.f_part(part, .35, cz=g.c[2], ey=g.ey), ln, 13, clear=cl, wave=(.004, 5), width=(.014, .024), strips=st, tint=tn, lift=.30)
    z = np.linspace(g.c[2] + .088, g.c[2] - .085, 60); i = g.b.tree.query(np.stack([np.full(60, part), np.full(60, g.ey + .16), z], 1))[1]; V = g.b.V[g.b.used[i]].copy(); V[:, 0] = part; V[:, 2] = V[:, 2] * .3 + z * .7; NN = g.b.N[g.b.used[i]]; V = V + NN * np.maximum(.001 - g.b.dist(V)[0], 0)[:, None]
    for q in (0, 1):
        for sg in (-1, 1): g.grow(V + [sg * .0012, 0, 0], NN, H.f_part(part, .35, cz=g.c[2], ey=g.ey), ln, 13, clear=((.004, .008), (.010, .018))[q], wave=(.003, 5), width=(.014, .022), strips=(0, 3), tint=(.9, 1.08), lift=.22)
    return g, dict(col=(.36, .215, .115), tip=(.60, .40, .215), streak=((.66, .47, .27), .3), root=.75)
def h_medic1(ch): return cut(ch, 12, .062, lambda R, t: np.stack([np.where(R[:, 0] > .034, .9, -1.) * (1 - .3 * t), .22 - .9 * t + 0 * R[:, 0], np.full(len(R), -.45)], 1), lift=.42, clear=(.004, .015)), dict(col=(.33, .235, .155), streak=((.46, .34, .23), .35), root=.75)
def h_rival(ch): return cut(ch, 13, .092, lambda R, t: np.stack([np.sign(R[:, 0]) * .12, .12 - .55 * t + 0 * R[:, 0], np.full(len(R), -1.)], 1), n=820, lift=.24, clear=(.003, .010), sides=.55, rough=.10, w=(.008, .014)), dict(col=(.105, .082, .068), streak=((.19, .155, .13), .3), root=.6)
def h_chauffeur(ch): return cut(ch, 14, .050, lambda R, t: np.stack([np.where(R[:, 0] < -.036, -.9, .85), .10 - .6 * t + 0 * R[:, 0], np.full(len(R), -.65)], 1), lift=.24, clear=(.002, .008), rough=.08), dict(col=(.30, .28, .265), streak=((.60, .58, .56), .4), root=.7)
def h_crew1(ch): return cut(ch, 15, .034, lambda R, t: np.stack([np.sign(R[:, 0]) * .25, .55 - 1.3 * t + 0 * R[:, 0], np.where(R[:, 2] > 0, .75, -.2) + 0 * R[:, 0]], 1), n=900, lift=.62, clear=(.003, .012), sides=.45, rough=.35, w=(.006, .011)), dict(col=(.20, .14, .10), streak=((.30, .215, .15), .35), root=.75)
def h_hat(seed, col): return lambda ch: (under(ch, seed, H.MAL, .050), dict(col=col, root=.6))
def h_scarf(ch): return under(ch, 17, H.FEM, .10, .045, 520, True), dict(col=(.115, .075, .052), streak=((.21, .15, .11), .25), root=.6)
def h_pony(ch):
    g = H.Groom(ch.b, 18); r = g.r; bk = np.array([0, g.ey + .068, g.c[2] - .118]); P, N = g.roots(520, H.FEM); f = lambda X, R, t: bk - X + np.array([0, .015, -.02]); g.grow(P, N, f, lambda p: np.linalg.norm(p - bk) * 1.10 + .012, 10, k=.6, lift=.16, clear=(.0025, .008), width=(.012, .020), strips=(0, 5))
    m = 110; th = r.uniform(0, 6.28, m); q = np.sqrt(r.uniform(0, 1, m)); P = bk + np.stack([np.cos(th) * .010 * q, np.sin(th) * .010 * q, np.full(m, -.012)], 1); N = np.tile([0, .25, -1.], (m, 1)); g.grow(P, N, lambda X, R, t: np.stack([np.cos(th) * q * .34 * (1 - t), np.full(m, .30 - 2.6 * min(1, t * 1.6)), np.full(m, -1.1 * (1 - t) ** 1.5) + np.sin(th) * q * .2], 1), .25, 14, k=.55, lift=.3, clear=(.006, .03), wave=(.005, 6), width=(.012, .020), strips=(0, 6), hug=0.)
    m = 16; az = np.where(r.random(m) < .5, -1, 1) * r.uniform(.55, 1.05, m); s0 = g.c + np.stack([np.sin(az) * .088, np.full(m, .045), np.cos(az) * .092], 1); i = ch.b.tree.query(s0)[1]; g.grow(ch.b.V[ch.b.used[i]], ch.b.N[ch.b.used[i]], lambda X, R, t: np.stack([np.sign(R[:, 0]) * .5, np.full(m, -1.), np.full(m, .25)], 1), .085, 8, k=.5, lift=.3, clear=(.002, .005), width=(.0025, .005), strips=(5, 8), wave=(.003, 5))
    P, T, N = torus(bk + [0, 0, -.012], .0155, .0055, np.array([0, .25, -1.]), 20, 8); ch.solid('tie', P, T, 'TIE', (.55, .06, .22), .8, 0, 'head', N); return g, dict(col=(.38, .20, .11), tip=(.55, .33, .19), streak=((.52, .31, .17), .3), root=.7)
# ================================================================ the cast
S = lambda **k: k
CAST = {
 'marga': S(shape=S(gender=.06, age=.80, muscle=.42, weight=.86, height=.42, detail=det({'nose.volume-incr': .35, 'nose.point-down': .25, 'nose.hump-incr': .30, 'cheek.volume-incr': .5, 'chin.width-incr': .4, 'chin.prominent-incr': .4, 'neck.double-incr': .5, 'eye.bag-incr': .5, 'mouth.scale-horiz-incr': .35, 'eyebrows.angle-up': .4, 'head.fat-incr': .3})), skin='middleage_lightskinned_female_diffuse', eyes='green', brow='eyebrow009', haircol=(.20, .06, .04), hair=h_marga, wear=w_marga, makeup=mk_marga, nails=(.72, .05, .10), pores=1.2),
 'lawrence': S(shape=S(gender=.96, age=.50, muscle=.45, weight=.72, height=.56, detail=det({'nose.width3-decr': .25, 'mouth.lowerlip-volume-incr': .45, 'mouth.angles-down': .35, 'chin.bones-incr': .3, 'head.oval': .4, 'eye.height2-decr': .35, 'cheek.bones-incr': .2})), skin='young_lightskinned_male_diffuse', eyes='brownlight', brow='eyebrow004', haircol=(.075, .055, .045), hair=h_lawrence, wear=w_lawrence, line=H.MAL, stubble=((.20, .15, .12), .10)),
 'lyubomir': S(shape=S(gender=.98, age=.72, muscle=.55, weight=.95, height=.54, detail=det({'head.square': .3, 'nose.volume-incr': .25, 'nose.hump-incr': .2, 'mouth.angles-up': .25, 'cheek.volume-incr': .3, 'eye.bag-incr': .3, 'chin.width-incr': .3})), skin='middleage_lightskinned_male_diffuse2', eyes='brown', brow='eyebrow003', haircol=(.17, .16, .155), browcol=(.13, .11, .10), hair=h_lyubomir, wear=w_lyubomir, line=H.MAL, scalp=.6, stubble=((.24, .21, .19), .22), makeup=mk_ruddy),
 'stefan': S(shape=S(gender=.98, age=.80, muscle=.45, weight=.92, height=.50, detail=det({'nose.volume-incr': .6, 'nose.point-width-incr': .5, 'cheek.volume-incr': .6, 'neck.double-incr': .6, 'forehead.scale-vert-incr': .4, 'eye.bag-incr': .6, 'mouth.lowerlip-volume-incr': .3, 'head.round': .4, 'stomach.tone-decr': .8})), skin='old_lightskinned_male_diffuse', eyes='lightblue', brow='eyebrow010', haircol=(.52, .51, .50), browcol=(.40, .36, .32), hair=h_stefan, wear=w_stefan, line=H.BALD, scalp=.35, stubble=((.66, .64, .62), .42), makeup=mk_ruddy),
 'danche': S(shape=S(gender=.02, age=.50, muscle=.42, weight=.46, height=.55, detail=det({'cheek.bones-incr': .55, 'mouth.lowerlip-volume-incr': .55, 'mouth.upperlip-volume-incr': .5, 'nose.width3-decr': .3, 'nose.point-up': .15, 'head.oval': .5, 'eye.scale-incr': .25, 'eyebrows.angle-up': .35, 'chin.triangle': .3})), skin='young_lightskinned_female_diffuse', eyes='ice', brow='eyebrow006', lash='eyelashes04', haircol=(.030, .026, .030), hair=h_danche, wear=w_danche, makeup=mk_danche, nails=(.95, .25, .30), pores=.6),
 'milena': S(shape=S(gender=.05, age=.88, muscle=.42, weight=.76, height=.36, detail=det({'head.round': .5, 'cheek.volume-incr': .45, 'nose.volume-incr': .35, 'nose.point-width-incr': .3, 'mouth.lowerlip-volume-incr': .3, 'neck.double-incr': .35, 'mouth.laugh-lines-in': .5})), skin='middleage_lightskinned_female_diffuse2', eyes='brown', brow='eyebrow007', haircol=(.095, .062, .045), hair=h_milena, wear=w_milena, makeup=mk_soft, pores=1.4, tone=(.97, .93, .90)),
 'dida': S(shape=S(gender=.04, age=.74, muscle=.45, weight=.80, height=.52, detail=det({'head.rectangular': .3, 'cheek.volume-incr': .25, 'mouth.scale-horiz-incr': .3, 'mouth.angles-up': .3, 'nose.scale-vert-incr': .2, 'chin.height-incr': .3, 'neck.double-incr': .25})), skin='middleage_lightskinned_female_diffuse', eyes='blue', brow='eyebrow008', haircol=(.95, .76, .50), browcol=(.40, .31, .22), scalp=.88, hair=h_dida, wear=w_dida, makeup=mk_dida, nails=(.80, .25, .42)),
 'simona': S(shape=S(gender=.03, age=.50, muscle=.42, weight=.66, height=.53, detail=det({'head.oval': .5, 'nose.scale-vert-incr': .2, 'nose.hump-incr': .15, 'cheek.bones-incr': .3, 'mouth.lowerlip-volume-incr': .35, 'eye.scale-incr': .15, 'eye.corner2-down': .25})), skin='young_lightskinned_female_diffuse2', eyes='brownlight', brow='eyebrow004', haircol=(.13, .085, .06), browcol=(.10, .065, .045), hair=h_simona, wear=w_simona, makeup=mk_simona, tone=(1.0, .99, .97), pores=.7),
 'mayor': S(shape=S(gender=.03, age=.68, muscle=.45, weight=.50, height=.58, detail=det({'head.oval': .4, 'cheek.bones-incr': .5, 'nose.point-up': .2, 'mouth.angles-down': .3, 'eyebrows.angle-up': .5})), skin='middleage_lightskinned_female_diffuse2', eyes='grey', brow='eyebrow005', haircol=(.24, .13, .07), hair=h_mayor, wear=w_mayor, makeup=mk_mayor, nails=(.60, .03, .06), sup=1),
 'medic1': S(shape=S(gender=.97, age=.58, muscle=.55, weight=.58, height=.58, detail=det({'chin.width-incr': .3})), skin='young_lightskinned_male_diffuse3', eyes='brown', brow='eyebrow002', haircol=(.09, .07, .055), hair=h_medic1, wear=w_medic((.80, .10, .05)), line=H.MAL, stubble=((.2, .15, .12), .2), sup=1),
 'medic2': S(shape=S(gender=.96, age=.70, muscle=.5, weight=.68, height=.48, detail=det({'nose.volume-incr': .4})), skin='middleage_lightskinned_male_diffuse', eyes='grey', brow='eyebrow003', haircol=(.12, .10, .08), hair=h_hat(21, (.17, .145, .12)), wear=w_medic((.80, .10, .05), hat=(.05, .06, .12)), line=H.MAL, stubble=((.3, .27, .24), .35), sup=1),
 'rival': S(shape=S(gender=.98, age=.66, muscle=.68, weight=.72, height=.62, detail=det({'head.square': .5, 'chin.width-incr': .5, 'nose.volume-incr': .3, 'eyebrows.trans-down': .4, 'neck.scale-horiz-incr': .4})), skin='middleage_lightskinned_male_diffuse', eyes='brown', brow='eyebrow012', haircol=(.07, .055, .045), hair=h_rival, wear=w_rival, line=H.MAL, stubble=((.13, .10, .08), .5), sup=1),
 'chauffeur': S(shape=S(gender=.98, age=.62, muscle=.55, weight=.55, height=.6), skin='young_lightskinned_male_diffuse2', eyes='brown', brow='eyebrow001', haircol=(.08, .06, .05), hair=h_chauffeur, wear=w_suit, line=H.MAL, neck=-.09, sup=1),
 'crew1': S(shape=S(gender=.97, age=.60, muscle=.55, weight=.66, height=.55, detail=det({'nose.volume-incr': .3})), skin='young_lightskinned_male_diffuse2', eyes='brown', brow='eyebrow010', haircol=(.07, .05, .045), hair=h_crew1, wear=w_track((.05, .09, .26), (.92, .92, .92)), line=H.MAL, stubble=((.15, .11, .09), .3), sup=1),
 'crew2': S(shape=S(gender=.98, age=.72, muscle=.6, weight=.80, height=.52, detail=det({'cheek.volume-incr': .4})), skin='middleage_lightskinned_male_diffuse2', eyes='brown', brow='eyebrow012', haircol=(.12, .11, .10), hair=h_hat(22, (.15, .135, .125)), wear=w_puffer((.55, .30, .04), (.10, .13, .2), hat=(.07, .07, .08)), line=H.MAL, stubble=((.2, .18, .16), .5), sup=1),
 'crew3': S(shape=S(gender=.04, age=.70, muscle=.45, weight=.70, height=.45, detail=det({'cheek.volume-incr': .3})), skin='middleage_lightskinned_female_diffuse2', eyes='green', brow='eyebrow007', haircol=(.1, .07, .05), hair=h_scarf, wear=w_scarfcoat, makeup=mk_soft, sup=1),
 'crew4': S(shape=S(gender=.95, age=.47, muscle=.4, weight=.42, height=.5), skin='young_lightskinned_male_diffuse3', eyes='brownlight', brow='eyebrow001', haircol=(.1, .07, .05), hair=h_hat(24, (.15, .105, .075)), wear=w_track((.10, .10, .11), (.80, .12, .10), hat=(.55, .06, .08)), line=H.MAL, sup=1),
 'crew5': S(shape=S(gender=.04, age=.52, muscle=.42, weight=.50, height=.5, detail=det({'mouth.lowerlip-volume-incr': .4})), skin='young_lightskinned_female_diffuse3', eyes='brown', brow='eyebrow006', haircol=(.16, .08, .05), hair=h_pony, wear=w_puffer((.55, .06, .22), (.06, .06, .07)), makeup=mk_simona, sup=1),
}
def cull_hidden(ch, ring=2):
    """drop faces of inner layers that an outer layer hides or that poke through it"""
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    rank = lambda q: 0 if q.name in ('pants', 'leggings', 'stockings') else 1 if q.name in ('boots', 'tee', 'thermal', 'shirt', 'knit', 'turtle') else 2 if q.name == 'skirt' else 3
    gs = sorted(ch.garments, key=rank)
    for i, q in enumerate(gs[:-1]):
        N = normals(q.P, q.T); h = np.zeros(len(q.P), bool)
        for r in gs[i + 1:]:
            if rank(r) == rank(q) or r.name == 'boots': continue
            t = BVHTree.FromPolygons(r.P.tolist(), r.T.tolist())
            for k in np.nonzero(~h)[0]:
                p = Vector(q.P[k]); n = Vector(N[k])
                if t.ray_cast(p - n * .001, n, .07)[0] is not None or t.ray_cast(p + n * .001, -n, .03)[0] is not None: h[k] = True
        A, _, _ = G.adj(len(q.P), np.concatenate([q.T, q.T[:, 2:]], 1)); deg = np.asarray(A.sum(1)).ravel()
        for _ in range(ring): h &= np.asarray(A @ h.astype(float)).ravel() >= deg - .5
        keep = ~h[q.T].all(1); q.T = q.T[keep]; q.TT = q.TT[keep]
def separate(ch):
    """outer layers always clear the layers below them (no poke-through at hems, cuffs and plackets)"""
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    rk = lambda q: 0 if q.name in ('pants', 'leggings', 'stockings') else 1 if q.name in ('boots', 'tee', 'thermal', 'shirt', 'knit', 'turtle', 'sweater') else 2 if q.name in ('skirt', 'robe') else 3
    gs = sorted(ch.garments, key=rk)
    for i, q in enumerate(gs):
        if i == 0 or q.name in ('boots', 'belt', 'silk', 'headscarf', 'beanie', 'knot'): continue
        A, _, _ = G.adj(len(q.P), np.concatenate([q.T, q.T[:, 2:]], 1)); L = G.lap(A); h0 = getattr(q, 'hem0', len(q.P))
        for r in gs[:i]:
            if rk(r) == rk(q) or r.name == 'boots' or not len(r.T): continue
            t = BVHTree.FromPolygons(r.P.tolist(), r.T.tolist()); D = np.zeros_like(q.P)
            for k in range(len(q.P)):
                o, n, _, d = t.find_nearest(Vector(q.P[k]), .035)
                if o is None: continue
                n = np.array(n); sd = float((q.P[k] - np.array(o)) @ n); c = .0055 if k < h0 else .0022
                if abs(sd) > .6 * d and sd < c: D[k] = n * (c - sd)
            m = np.linalg.norm(D, axis=1)
            for _ in range(3): S_ = L @ D; D = np.where((np.linalg.norm(S_, axis=1) > np.linalg.norm(D, axis=1))[:, None], S_, D)
            q.P = q.P + D
def build(Char, n, OUT):
    sp = CAST[n]; ch = Char(n, sp); ch.finish_head(); sp['wear'](ch); separate(ch); cull_hidden(ch); bv = ch.bvh()
    for q in ch.garments:
        if not getattr(q, 'folded', 0) and q.name not in ('kojuh', 'furcoat', 'sherpa', 'skirt', 'coattail', 'boots') and (q.dt if hasattr(q, 'dt') else ('fabric', .9))[0] in ('nylon', 'fabric', 'twill') and hasattr(q, 'msk') and q.pos[q.msk][:, 1].min() < ch.J['chest2'][1]: limbfolds(ch, q, .75, q.name in ('pants', 'leggings'))
    for q in ch.garments: q.ao(bv, 14 if sp.get('sup') else 22)
    for q in ch.garments: de, ro = q.dt if hasattr(q, 'dt') else ('fabric', .9); ch.cloth(q, de, ro, None, sheen=getattr(q, 'sheen', 0.), double=q.name in ('robe', 'skirt', 'coattail', 'furcoat', 'cardigan', 'vest', 'coat', 'kojuh', 'sherpa', 'hoodie', 'silk'))
    h = sp['hair'](ch) if sp.get('hair') else None
    if h: ch.hair(h[0], **h[1])
    ch.save()
