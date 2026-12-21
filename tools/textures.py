"""Tileable PBR texture library (albedo / normal / ORM), authored procedurally with numpy.
usage: python textures.py OUTDIR [name ...]"""
import sys, os, numpy as np, cv2
from scipy.ndimage import gaussian_filter as G, map_coordinates, distance_transform_edt
from scipy.spatial import cKDTree
from concurrent.futures import ProcessPoolExecutor
S = 1024
yy, xx = np.mgrid[0:S, 0:S].astype(np.float32) / S
def n01(a): return (a - a.min()) / (a.max() - a.min() + 1e-9)
def blur(a, s): return G(a, s, mode='wrap')
def spec(seed, beta=1.6, lo=1, hi=400, ax=1.0, ay=1.0):
    r = np.random.default_rng(seed); f = np.fft.fftfreq(S) * S
    fx, fy = np.meshgrid(f / ax, f / ay); k = np.hypot(fx, fy); k[0, 0] = 1
    a = np.where((k >= lo) & (k <= hi), k ** -beta, 0)
    z = np.fft.ifft2(a * np.exp(2j * np.pi * r.random((S, S)))).real
    z = (z - z.mean()) / (z.std() + 1e-9); return z.astype(np.float32)
def sn(seed, **k): return np.clip(spec(seed, **k) * .22 + .5, 0, 1)
def warp(a, dx, dy): return map_coordinates(a, [(yy * S + dy) % S, (xx * S + dx) % S], order=1, mode='wrap').astype(np.float32)
def cells(n, seed, jitter=1., grid=None, metric=(1, 1)):
    r = np.random.default_rng(seed)
    if grid:
        gx, gy = grid; p = np.stack(np.meshgrid((np.arange(gx) + .5) / gx, (np.arange(gy) + .5) / gy), -1).reshape(-1, 2)
        p = p + (r.random(p.shape) - .5) * jitter / np.array([gx, gy])
    else: p = r.random((n, 2))
    m = np.array(metric); T = np.concatenate([(p + [i, j]) for i in (-1, 0, 1) for j in (-1, 0, 1)]) * m
    d, idx = cKDTree(T).query(np.stack([xx, yy], -1).reshape(-1, 2) * m, k=2, workers=-1)
    return d[:, 0].reshape(S, S).astype(np.float32), d[:, 1].reshape(S, S).astype(np.float32), (idx[:, 0] % len(p)).reshape(S, S)
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, t):
    a = np.asarray(a, np.float32); b = np.asarray(b, np.float32)
    if a.ndim == 1: a = a[None, None]
    if b.ndim == 1: b = b[None, None]
    return a + (b - a) * t[..., None]
def rgb(h): h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32) / 255
def tone(col, v): return np.clip(np.asarray(col)[None, None] * v[..., None], 0, 1)
def cracks(seed, n=22, w=1.4, wob=26):
    a = spec(seed + 5, beta=1.7, lo=2, hi=90) * wob; b = spec(seed + 6, beta=1.7, lo=2, hi=90) * wob
    d1, d2, _ = cells(n, seed); e = warp((d2 - d1), a, b); return 1 - sm(0, w / 300, e)
def nrm(h, k):
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k; gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k
    v = np.stack([-gx, gy, np.ones_like(h)], -1); return v / np.linalg.norm(v, axis=-1, keepdims=True)
def cav(h, s=6, k=3): return np.clip(1 - np.clip((blur(h, s) - h) * k, 0, .85), 0, 1)
OUT = '.'
def save(name, alb, h, rough, metal=0., k=6., ao=None, alpha=None, size=S):
    alb = np.clip(alb, 0, 1); f = np.ones((S, S), np.float32)
    orm = np.stack([ao if ao is not None else cav(h), np.clip(rough * f, .02, 1), metal * f], -1)
    N = nrm(h, k * S / 1024) * .5 + .5
    def w(suf, im):
        im = (np.clip(im, 0, 1) * 255 + .5).astype(np.uint8)
        if size != S: im = cv2.resize(im, (size, size), interpolation=cv2.INTER_AREA)
        c = im[..., [2, 1, 0, 3]] if im.shape[-1] == 4 else im[..., ::-1]
        cv2.imwrite(f'{OUT}/{name}_{suf}.png', c)
    w('a', np.concatenate([alb, alpha[..., None]], -1) if alpha is not None else alb); w('n', N); w('o', orm)

# ---------------------------------------------------------------- masonry
def stucco_drag():   # vertical dragged render of the terracotta house; neutral, tinted in the material
    s1 = sn(1, beta=.9, lo=3, hi=420, ax=1, ay=.055); s2 = sn(2, beta=.6, lo=20, hi=500, ax=1, ay=.12); g = sn(3, beta=.35, lo=60, hi=512)
    h = .5 * s1 + .3 * s2 + .25 * g; pits = sm(.70, .8, sn(4, beta=.5, lo=8, hi=300, ax=1, ay=.07)); h = h - pits * .25
    big = sn(5, beta=1.8, lo=1, hi=10); v = .86 + .13 * (h - .5) + .10 * (big - .5) - pits * .10
    save('stucco_drag', tone([1, .985, .97], v), h, .88 + .08 * g, k=9)
def roughcast():     # thrown pebbled render of the grey Pernik house
    d1, d2, i = cells(9000, 11); d3, d4, j = cells(3200, 12); r = np.random.default_rng(1).random(9000)
    a = np.clip(1 - d1 * 95, 0, 1) ** .7 * (.5 + r[i] * .5); b = np.clip(1 - d3 * 58, 0, 1) ** .6 * (np.random.default_rng(2).random(3200)[j] > .45)
    h = np.maximum(a * .7, b) + .15 * sn(13, beta=.8, lo=10, hi=400); h = blur(h, .8); big = sn(14, beta=1.7, lo=1, hi=14); st = sn(15, beta=1.4, lo=1, hi=60, ax=1, ay=.12)
    v = .78 + .24 * (h - .4) + .10 * (big - .5) - .06 * sm(.6, .85, st)
    save('roughcast', mix(tone([.98, .95, .88], v), tone([.80, .86, .78], v), sm(.55, .8, sn(16, lo=1, hi=30)) * .15), h, .93, k=7)
def plaster_old():   # cream-grey cracked smooth plaster
    g = sn(21, beta=1.2, lo=4, hi=400); c = cracks(22, 14, 1.5); c2 = cracks(25, 60, .8) * sm(.5, .65, sn(27, lo=1, hi=12)); big = sn(24, beta=1.8, lo=1, hi=20); st = sn(26, beta=1.3, lo=1, hi=80, ax=1, ay=.15)
    chip = sm(.70, .73, sn(28, beta=1.5, lo=2, hi=150)); h = .5 + .12 * (g - .5) - .4 * c - .25 * c2 - .16 * chip
    alb = mix(mix(rgb('d9d0bd'), rgb('b7ad98'), sm(.4, .8, big)), rgb('8a8170'), sm(.55, .9, st) * .6); alb = mix(alb, rgb('9d9484'), chip * .8); alb = alb * (.93 + .14 * g)[..., None]; alb = mix(alb, rgb('4a443a'), np.clip(c * .8 + c2 * .6, 0, 1))
    save('plaster_old', alb, h, .9 - .1 * chip, k=9)
def plaster_clean():   # sound painted interior wall: roller stipple, faint hand marks
    g = sn(31, beta=.4, lo=60, hi=480); big = sn(32, beta=1.9, lo=1, hi=14); m = sn(33, beta=1.4, lo=3, hi=80); al = mix(rgb('e4ddcc'), rgb('d2c9b4'), sm(.35, .8, big) * .7) * (.97 + .05 * g + .03 * (m - .5))[..., None]; save('plaster_clean', np.clip(al, 0, 1), .5 + .10 * (g - .5) + .05 * (m - .5), .86, k=5)
def plaster_worn():   # lived-in painted wall: hairline cracks, scuffs, a few stains
    g = sn(34, beta=.6, lo=20, hi=480); c = cracks(35, 5, .8); big = sn(36, beta=1.8, lo=1, hi=12); st = sm(.62, .9, sn(37, beta=1.5, lo=1, hi=60, ax=1, ay=.2)); ch = sm(.80, .82, sn(38, beta=1.4, lo=3, hi=140)); al = mix(rgb('efeade'), rgb('d9d2c0'), sm(.35, .8, big) * .8) * (.96 + .06 * g)[..., None]; al = mix(al, rgb('c4b89c'), st * .35); al = mix(al, rgb('b8b2a4'), ch * .8); al = mix(al, rgb('7d7568'), c * .6); save('plaster_worn', np.clip(al, 0, 1), .5 + .10 * (g - .5) - .3 * c - .16 * ch, .84 - .1 * ch, k=7)
def paint_metal():   # painted steel sheet: orange peel, scratches, rust only at a few chips and the lower streaks
    g = sn(274, beta=.9, lo=10, hi=400); a = sn(275, beta=1.4, lo=3, hi=300); m = sm(.87, .90, a); st = sm(.70, 1., sn(276, beta=1.1, lo=3, hi=120, ax=1, ay=.10)); sc = sm(.86, .9, sn(277, beta=.6, lo=4, hi=400, ax=.05, ay=1)) * .5; al = tone([.97, .97, .97], .80 + .16 * (sn(278, lo=1, hi=30) - .2) + .05 * g - .12 * sc); al = mix(al, al * rgb('b09478'), st * .4); al = mix(al, mix(rgb('5b2d17'), rgb('8a5030'), g), m); save('paint_metal', np.clip(al, 0, 1), .5 + .05 * g - .12 * m - .05 * sc, .42 + .2 * st + .4 * m, k=7)
def wallpaper():       # faded damask on warm paper
    u, v = xx * 4, yy * 4; f = np.zeros_like(xx)
    for ox, oy in ((0, 0), (.5, .5)):
        a = (u + ox) % 1 - .5; b = (v + oy) % 1 - .5; r = np.hypot(a, b * .8); th = np.arctan2(a, b); f = np.maximum(f, sm(.02, 0, np.abs(r - .26 * (1 + .35 * np.cos(4 * th))) - .012)); f = np.maximum(f, sm(.02, 0, r - .09 * (1 + .4 * np.cos(6 * th)))); f = np.maximum(f, sm(.012, 0, np.abs(np.abs(a) - .47 + .03 * np.cos(v * 12.566)) - .004))
    g = sn(35, beta=.9, lo=8, hi=400); big = sn(36, beta=1.8, lo=1, hi=16); al = mix(rgb('e2d3b0'), rgb('b9995f'), f * .62) * (.93 + .1 * g - .10 * sm(.55, .9, big))[..., None]; save('wallpaper', np.clip(al, 0, 1), .5 + .10 * f + .06 * (g - .5), .8 - .15 * f, k=4)
def parquet():         # oak herringbone
    n = 6; k = 4; a = xx * n * k; b = yy * n * k; i = np.floor(a).astype(int); j = np.floor(b).astype(int); q = (i - j) % (2 * k); hor = q < k; r = np.random.default_rng(37).random((n * k, n * k, 2)); s0 = np.where(hor, (i - q) % (n * k), i % (n * k)); s1 = np.where(hor, j % (n * k), (j - (2 * k - 1 - q)) % (n * k)); t = r[s1, s0, 0]; fu = np.where(hor, b % 1, a % 1); lu = np.where(hor, (q + a % 1) / k, ((2 * k - 1 - q) + b % 1) / k); e = np.minimum(np.minimum(fu, 1 - fu), np.minimum(lu, 1 - lu) * k); gap = sm(0, .06, e); g1 = sn(38, beta=.8, lo=10, hi=500, ax=1, ay=.06); g2 = sn(39, beta=.8, lo=10, hi=500, ax=.06, ay=1); g = np.where(hor, g2, g1); al = mix(rgb('8a5a30'), rgb('c08d55'), .5 * g + .5 * t) * (.35 + .65 * gap)[..., None]; save('parquet', al, gap * .4 + .05 * g, .34 + .15 * g, k=6)
def brickgen(name, nx, ny, colA, colB, mort, seed, rounded=.10, mw=.10, dirt=.4, white=0):
    row = np.floor(yy * ny); u = (xx * nx + .5 * (row % 2)) % nx; col = np.floor(u); fu = u - col; fv = yy * ny - row
    wx = spec(seed, beta=1.4, lo=6, hi=200) * .012; fu = fu + wx; fv = fv + spec(seed + 1, beta=1.4, lo=6, hi=200) * .025
    ar = (1 / nx) / (1 / ny); ex = np.minimum(fu, 1 - fu) * ar; ey = np.minimum(fv, 1 - fv); e = np.minimum(ex, ey)
    m = sm(mw * .55, mw * .55 + rounded, e); r = np.random.default_rng(seed); idv = r.random((ny, nx + 1)); t = idv[row.astype(int) % ny, col.astype(int) % nx]; t2 = r.random((ny, nx + 1))[row.astype(int) % ny, col.astype(int) % nx]
    g = sn(seed + 2, beta=1., lo=4, hi=450); pit = sm(.68, .8, sn(seed + 3, beta=.9, lo=20, hi=300)); chip = sm(.64, .7, sn(seed + 4, beta=1.4, lo=5, hi=120)) * (1 - sm(.1, .35, e))
    m2 = np.clip(m - chip, 0, 1); h = m2 * (.75 + .12 * t2) + .10 * g - pit * m2 * .12 + (1 - m2) * .12 * sn(seed + 7, beta=.8, lo=20, hi=400)
    b = mix(colA, colB, t); b = b * (.75 + .5 * g)[..., None]; b = mix(b, b * .45, (t2 > .86).astype(np.float32) * .7); b = mix(b, np.array([.8, .77, .72]), sm(.6, .8, sn(seed + 5, lo=2, hi=60)) * white)
    al = mix(tone(mort, .75 + .5 * sn(seed + 6, beta=.8, lo=8, hi=400)), b, m2); al = al * (1 - dirt * sm(.5, .85, sn(seed + 8, lo=1, hi=20)))[..., None]; save(name, al, h, .9 - .06 * m2, k=11)
def brick(): brickgen('brick', 4, 14, rgb('a8492f'), rgb('7d3223'), rgb('a79c8a'), 31, white=.35)
def stone_clad():    # irregular sandstone cladding on the fence posts
    d1, d2, i = cells(0, 41, 1.2, (5, 6)); e = d2 - d1 + spec(42, beta=1.6, lo=4, hi=100) * .003; m = sm(.012, .05, e); r = np.random.default_rng(4); t = r.random(60)[i]; g = sn(43, beta=1.1, lo=2, hi=400); tilt = (xx * r.normal(size=60)[i] + yy * r.normal(size=60)[i]) * .5
    h = m * (.6 + .2 * t + .35 * g + .1 * np.sin(tilt)) + (1 - m) * .1; b = mix(rgb('b3a588'), rgb('8c8471'), t); b = mix(b, rgb('a58a66'), (r.random(60)[i] > .75).astype(np.float32) * .7); al = mix(tone(rgb('8b8578'), .8 + .3 * g), b * (.7 + .6 * g)[..., None], m); save('stone_clad', al, h, .85, k=9)
def tile_white():    # old 15 cm kitchen tiles, greasy grout
    n = 6; fu = (xx * n) % 1; fv = (yy * n) % 1; e = np.minimum(np.minimum(fu, 1 - fu), np.minimum(fv, 1 - fv)); m = sm(.012, .045, e); r = np.random.default_rng(5); c = (np.floor(xx * n) + n * np.floor(yy * n)).astype(int); t = r.random(n * n)[c]
    dome = .06 * (1 - ((fu - .5) ** 2 + (fv - .5) ** 2) * 2); lum = sn(51, beta=1.6, lo=2, hi=60); cr = cracks(52, 60, .5) * (t > .78); gr = sm(.45, .75, sn(53, lo=1, hi=30))
    al = mix(rgb('eef0ec'), rgb('dfe0d4'), t); al = mix(al, rgb('c8b98c'), gr * .35 * (1 - sm(.05, .3, e)) + sm(.72, .9, sn(54, lo=1, hi=60)) * .25); al = mix(al, rgb('77705e'), cr * .8); al = mix(mix(rgb('8b8069'), rgb('4f4636'), gr), al, m)
    save('tile_white', al, m * .5 + dome + .015 * lum - cr * .06, np.where(m > .5, .12 + .25 * gr * lum, .9), k=14)
def concrete():
    g = sn(61, beta=1.1, lo=3, hi=450); p = sm(.72, .82, sn(62, beta=.8, lo=30, hi=300)); big = sn(63, lo=1, hi=16); c = cracks(64, 6, 1.4); st = sn(65, beta=1.4, lo=1, hi=70, ax=1, ay=.12); h = .5 + .2 * (g - .5) - p * .2 - c * .4; v = .60 + .2 * (g - .5) + .16 * (big - .5) - p * .12 - c * .28 - .12 * sm(.6, .9, st); save('concrete', tone([1, .985, .95], v), h, .9, k=7)
def asphalt():
    d1, _, i = cells(14000, 71); r = np.random.default_rng(7).random(14000)[i]; h = np.clip(1 - d1 * 110, 0, 1) * (.5 + .5 * r) + .2 * sn(72, beta=1, lo=2, hi=200); big = sn(73, lo=1, hi=12); c = cracks(74, 7, 1.6); v = .24 + .12 * (r - .5) * (h > .4) + .05 * (big - .5) - c * .1; save('asphalt', tone([1, 1.01, 1.03], v), h - c * .5, .88, k=5)
def pavers():        # grey concrete honeycomb-ish sidewalk stones as in ref 18
    d1, d2, i = cells(0, 81, .5, (7, 8)); e = d2 - d1 + spec(82, beta=1.5, lo=5, hi=120) * .002; m = sm(.008, .035, e); g = sn(83, beta=1.1, lo=3, hi=400); t = np.random.default_rng(8).random(99)[i]; al = mix(tone(rgb('6e6654'), .7 + .5 * g), tone(rgb('a9a496'), .72 + .25 * t + .2 * g), m); save('pavers', al, m * (.5 + .1 * t + .1 * g) + (1 - m) * .15 * g, .92, k=10)
# ---------------------------------------------------------------- timber
def grain(seed, planks, vert=True, knots=5):
    u, v = (xx, yy) if vert else (yy, xx); p = np.floor(u * planks).astype(int); f = u * planks - p; r = np.random.default_rng(seed); off = r.random(planks)[p]; e = np.minimum(f, 1 - f)
    a = dict(ax=1, ay=.05) if vert else dict(ax=.05, ay=1); fine = sn(seed + 1, beta=.7, lo=12, hi=500, **a); wav = sn(seed + 2, beta=1.5, lo=2, hi=60, **a); ph = (u * planks * 2.2 + wav * 5 + off * 17); ring = .5 + .5 * np.sin(ph * 6.283)
    for k in range(knots * planks // 3):
        cu, cv, s = r.random(), r.random(), r.uniform(.006, .015); du = np.abs(u - cu); du = np.minimum(du, 1 - du); dv = np.abs(v - cv); dv = np.minimum(dv, 1 - dv); d = np.sqrt(du ** 2 + (dv * .45) ** 2) / s; q = np.exp(-d * d * .35); ring = ring * (1 - q) + (.5 + .5 * np.sin(d * 5)) * q * .4
    return p, f, e, off, fine, ring
def planks_painted(name, col, planks, seed, wear=.5, wood='7a6a55'):
    p, f, e, off, fine, ring = grain(seed, planks); gap = sm(.0, .035, e); w = sn(seed + 3, beta=1.2, lo=3, hi=300, ax=1, ay=.25); worn = sm(.62 - .22 * wear, .68 - .2 * wear, w * .7 + fine * .3 + (1 - sm(0, .10, e)) * .15)
    crk = sm(.75, .8, sn(seed + 4, beta=.5, lo=30, hi=500, ax=1, ay=.06)); wd = mix(rgb(wood) * .55, rgb(wood) * 1.25, .55 * fine + .45 * ring); pt = tone(rgb(col), .82 + .22 * off + .16 * (fine - .5) + .2 * (sn(seed + 6, lo=1, hi=20) - .5)); pt = mix(pt, pt * .55 + .1, crk * .6); al = mix(pt, wd, worn); al = al * (.25 + .75 * gap)[..., None]
    h = gap * (.6 + .08 * off) + .09 * fine + .05 * ring * worn - .09 * worn - .1 * crk; save(name, al, h, .55 + .35 * worn, k=10)
def planks_teal(): planks_painted('planks_teal', '2f7f6e', 6, 101, .55)
def planks_blue(): planks_painted('planks_blue', '1f6d8c', 6, 111, .28)
def planks_ceil(): planks_painted('planks_ceil', '1f5a58', 10, 121, .1)
def planks_green(): planks_painted('planks_green', '7f9a4a', 7, 131, .75)
def planks_grey():   # weathered bare gable boards / soffits
    p, f, e, off, fine, ring = grain(141, 7); gap = sm(0, .03, e); al = mix(rgb('4d463d'), rgb('978d7d'), .6 * fine + .4 * ring) * (.7 + .5 * off)[..., None]; al = al * (.2 + .8 * gap)[..., None]; save('planks_grey', al, gap * .6 + .16 * fine + .08 * ring, .92, k=11)
def wood_dark():
    p, f, e, off, fine, ring = grain(151, 5); gap = sm(0, .02, e); al = mix(rgb('2c1c12'), rgb('5e3d26'), .5 * fine + .5 * ring) * (.75 + .4 * off)[..., None]; save('wood_dark', al * (.35 + .65 * gap)[..., None], gap * .4 + .1 * fine + .05 * ring, .62, k=8)
def floor_planks():
    p, f, e, off, fine, ring = grain(161, 9); gap = sm(0, .03, e); w = sm(.52, .75, sn(162, beta=1.3, lo=2, hi=200, ax=1, ay=.4)); al = mix(rgb('3a2219'), rgb('5c3a2b'), .6 * fine + .4 * ring) * (.8 + .35 * off)[..., None]; al = mix(al, rgb('8d7762'), w * .55); al = mix(al, rgb('cfc8ba'), sm(.80, .86, sn(163, beta=1, lo=6, hi=200)) * .6); save('floor_planks', al * (.2 + .8 * gap)[..., None], gap * .5 + .08 * fine - .05 * w, .45 + .35 * w, k=9)
def wood_varnish():
    p, f, e, off, fine, ring = grain(171, 2, knots=2); al = mix(rgb('5c3119'), rgb('985a33'), .4 * fine + .6 * ring) * (.92 + .15 * off)[..., None]; save('wood_varnish', al, .5 + .02 * fine, .16 + .1 * fine, k=2)
def wood_light():
    p, f, e, off, fine, ring = grain(181, 3, knots=3); al = mix(rgb('8f5d30'), rgb('c08a50'), .4 * fine + .6 * ring) * (.85 + .25 * off)[..., None]; save('wood_light', al, .5 + .05 * fine, .5 + .15 * fine, k=4)
# ---------------------------------------------------------------- snow, ice, ground
def snow():
    a = sn(201, beta=1.5, lo=2, hi=200); b = sn(202, beta=.4, lo=100, hi=512); h = .6 * a + .12 * b; v = .93 + .05 * (a - .5) + .05 * (b - .5); save('snow', np.stack([v * .985, v * .995, v * 1.01], -1), h, .62 + .25 * b, k=7)
def snow_packed():
    d1, d2, i = cells(260, 211); lump = np.clip(1 - d1 * 13, 0, 1); a = sn(212, beta=1.2, lo=3, hi=300); dirt = sm(.5, .85, sn(213, beta=1.3, lo=2, hi=200)); h = .4 * lump + .5 * a; v = .86 + .1 * (h - .45); al = mix(np.stack([v * .97, v * .985, v], -1), rgb('8d8a84'), dirt * .35); save('snow_packed', al, h, .7, k=9)
def slush():
    a = sn(221, beta=1.2, lo=3, hi=300, ax=1, ay=.5); b = sn(222, beta=.8, lo=20, hi=400); w = sm(.42, .6, a); al = mix(rgb('4d4a47'), rgb('a9a7a3'), w * (.6 + .5 * b)); save('slush', al, .5 * a + .2 * b, .25 + .5 * w, k=11)
def ice():
    c = cracks(231, 9, 1.0, 40); c2 = cracks(234, 30, .5, 20); a = sn(232, lo=1, hi=30); b = sn(233, beta=.7, lo=20, hi=400); al = mix(rgb('8ba3b2'), rgb('c4d3dc'), a); al = mix(al, rgb('eef4f7'), np.clip(c * .7 + c2 * .4, 0, 1)); save('ice', al, .5 + .04 * a - .08 * c, .06 + .12 * b * a + .4 * c, k=5)
def mud():
    a = sn(241, beta=1.4, lo=2, hi=300); d1, _, i = cells(700, 242); st = np.clip(1 - d1 * 34, 0, 1) * (np.random.default_rng(9).random(700)[i] > .6); al = mix(rgb('3a2e22'), rgb('6d5b45'), a); al = mix(al, rgb('8a8478'), (st > .25).astype(np.float32) * .8); save('mud', al, .6 * a + .5 * st, .85, k=10)
# ---------------------------------------------------------------- roofing, metal
def shingle():
    n = 10; row = np.floor(yy * n); r = np.random.default_rng(25); o = r.random(n)[row.astype(int)]; u = (xx * 6 + o * 6) % 6; c = np.floor(u).astype(int); f = u - c; fv = yy * n - row; t = r.random((n, 6))[row.astype(int), c]; g = sn(251, beta=.4, lo=60, hi=512); m = sm(0, .03, np.minimum(f, 1 - f)) * sm(0, .06, fv); al = mix(rgb('46342b'), rgb('6d5142'), t) * (.65 + .7 * g)[..., None]; save('shingle', al * (.4 + .6 * m)[..., None], (1 - fv) * .0 + fv * .35 * m + .15 * g + .12 * t * m, .93, k=8)
def rooftile():      # clay colour noise for geometry tiles
    g = sn(261, beta=1.1, lo=2, hi=400); l = sm(.6, .78, sn(262, beta=1.2, lo=3, hi=200)); al = mix(rgb('8c3f2a'), rgb('b8603f'), g); al = mix(al, rgb('7d7a63'), l * .4); save('rooftile', al, .5 * g, .82, k=5)
def rusty():         # old enamel paint chipping to rust; neutral paint colour, mask in alpha of albedo (tint applies to paint)
    a = sn(271, beta=1.4, lo=2, hi=300); m = sm(.56, .62, a); g = sn(272, beta=.9, lo=10, hi=450); al = mix(tone([.95, .95, .95], .86 + .16 * (sn(273, lo=1, hi=60) - .2)), mix(rgb('5b2d17'), rgb('9a5a2c'), g), m); save('rusty', al, .5 - .12 * m + .12 * m * g, .38 + .5 * m, k=9, alpha=1 - m)
def cast_iron():
    g = sn(281, beta=.8, lo=8, hi=450); p = sm(.7, .8, sn(282, beta=.8, lo=30, hi=350)); al = mix(rgb('2b2a29'), rgb('474441'), g); al = mix(al, rgb('6e4024'), sm(.62, .75, sn(283, lo=2, hi=120)) * .55); save('cast_iron', al, .5 * g - .2 * p, .6 + .25 * g, .55, k=7)
def galvanised():
    a = sn(291, beta=1.3, lo=2, hi=200); d1, d2, i = cells(500, 292); t = np.random.default_rng(3).random(500)[i]; al = tone([.93, .95, .97], .62 + .14 * t + .1 * (a - .5)); save('galvanised', al, .02 * t + .02 * a, .34 + .2 * a, .9, k=6)
def corrugated():    # rusted roofing sheet, ridges run along v
    r = .5 + .5 * np.sin(xx * 6.283 * 10); a = sn(301, beta=1.4, lo=2, hi=250, ax=1, ay=.4); al = mix(rgb('3a211b'), rgb('6a3b2c'), a); al = mix(al, rgb('8c8a88'), sm(.65, .75, sn(302, lo=2, hi=60)) * .5); save('corrugated', al * (.6 + .4 * r)[..., None], r * .8 + .06 * a, .75, .2, k=9)
# ---------------------------------------------------------------- textiles
def weave(n, seed, amp=.5):
    a = np.sin(xx * 6.283 * n); b = np.sin(yy * 6.283 * n); c = (np.floor(xx * n * 2) + np.floor(yy * n * 2)) % 2; h = np.where(c > .5, np.abs(a), np.abs(b)); return blur(h.astype(np.float32), .6) * amp + sn(seed, beta=.6, lo=20, hi=512) * (1 - amp)
def fabric():
    h = weave(128, 311); save('fabric', tone([1, 1, 1], .84 + .22 * (h - .5) + .06 * (sn(312, lo=1, hi=30) - .5)), h, .92, k=2.4, size=512)
def twill():
    h = .5 + .5 * np.sin((xx + yy) * 6.283 * 110); h = h * .6 + .4 * sn(321, beta=.6, lo=20, hi=512); save('twill', tone([1, 1, 1], .84 + .2 * (h - .5)), h, .88, k=2.6, size=512)
def nylon():         # technical shell, very fine ripstop
    e = np.minimum((xx * 40) % 1, (yy * 40) % 1); h = .5 * weave(200, 331) + .4 * (e < .08); save('nylon', tone([1, 1, 1], .93 + .06 * (sn(332, lo=1, hi=60) - .5) - .05 * (e < .08)), h, .55, k=1.4, size=512)
def knit():
    n = 32; row = np.floor(yy * n); u = xx * n * 1.; f = (u % 1) - .5; v = (yy * n) % 1; y2 = v - np.abs(f) * .9; h = np.clip(1 - np.abs(((y2 + .5) % 1) - .5) * 2.4, 0, 1) * np.clip(1.2 - np.abs(f) * 1.6, 0, 1); h = blur(h.astype(np.float32), 1.6) + .12 * sn(341, beta=.5, lo=40, hi=512); save('knit', tone([1, 1, 1], .55 + .55 * h), h, .96, k=8, size=512)
def fleece():        # curly sherpa pile
    a = spec(351, beta=1., lo=10, hi=70) * 9; b = spec(352, beta=1., lo=10, hi=70) * 9; d1, d2, i = cells(2600, 353); h = warp(np.clip(1 - d1 * 58, 0, 1), a, b); h = h + .35 * warp(sn(354, beta=.3, lo=60, hi=400), a * 2, b * 2); save('fleece', tone([1, 1, 1], .6 + .4 * n01(h)), n01(h), 1., k=9)
def fleece_mottle(): # black / white marbled pile of the reference jacket
    a = spec(351, beta=1., lo=10, hi=70) * 9; b = spec(352, beta=1., lo=10, hi=70) * 9; d1, d2, i = cells(2600, 353); h = n01(warp(np.clip(1 - d1 * 58, 0, 1), a, b) + .35 * warp(sn(354, beta=.3, lo=60, hi=400), a * 2, b * 2)); w1 = spec(361, beta=1.6, lo=2, hi=60) * 40; w2 = spec(362, beta=1.6, lo=2, hi=60) * 40; m = warp(spec(363, beta=1.35, lo=3, hi=130), w1, w2); v = sm(.05, .45, m + (h - .5) * .5); mid = sm(-.35, .0, m) * (1 - v); al = mix(rgb('23262a'), rgb('8f8a80'), mid * .7); al = mix(al, rgb('eceae4'), v); save('fleece_mottle', al * (.62 + .45 * h)[..., None], h, 1., k=9)
def stripes_teal():  # teal shirt with pink/white/orange pinstripes
    h = weave(128, 371); r = yy * 6 % 1; al = np.broadcast_to(rgb('2fa39a'), (S, S, 3)).copy()
    for c0, w0, c in ((.08, .035, 'f2f0ea'), (.33, .03, 'e98fa8'), (.55, .022, 'e9a35a'), (.78, .02, '9cc67a')): al = mix(al, rgb(c), (np.abs(r - c0) < w0).astype(np.float32) * .92)
    save('stripes_teal', al * (.82 + .25 * h)[..., None], h, .92, k=2.2)
def coral_knit():    # orange-coral crochet with holes
    n = 22; ox = (np.floor(yy * n) % 2) * .5; fu = (xx * n + ox) % 1 - .5; fv = (yy * n) % 1 - .5; d = np.sqrt(fu ** 2 + fv ** 2); hole = 1 - sm(.20, .30, d); h = blur((sm(.2, .36, d) * (1 - .5 * sm(.4, .6, d))).astype(np.float32), 1.2); al = mix(rgb('ff5a3c'), rgb('ff8a5c'), h) * (.72 + .4 * h)[..., None]; al = mix(al, rgb('7a2015'), hole * .85); save('coral_knit', al, h, .9, k=9, size=512)
def flower(al, cx, cy, s, petals, col, ctr, leaf, rot):
    du = (xx - cx + .5) % 1 - .5; dv = (yy - cy + .5) % 1 - .5; r = np.hypot(du, dv) / s; th = np.arctan2(dv, du) + rot
    lf = np.abs(np.sin(th * 1.5 + 1)) ** 6 * 1.75; al = mix(al, tone(leaf, .8 + .3 * np.cos(r * 9)), (1 - sm(lf - .08, lf, r)) * (r > .3)); pr = .72 + .28 * np.cos(th * petals); al = mix(al, tone(col, .72 + .38 * np.clip(r, 0, 1)), 1 - sm(pr - .06, pr, r)); return mix(al, ctr, 1 - sm(.2, .26, r))
def floral(name, bg, cols, seed, n=26, smin=.035, smax=.085):
    r = np.random.default_rng(seed); al = np.broadcast_to(rgb(bg), (S, S, 3)).copy(); pts = []
    for _ in range(3000):
        p = r.random(2); s = r.uniform(smin, smax)
        if all(np.hypot(*(((p - q[0] + .5) % 1) - .5)) > (s + q[1]) * 1.05 for q in pts): pts.append((p, s)); al = flower(al, *p, s, int(r.integers(5, 8)), rgb(cols[r.integers(len(cols))]), rgb('f3cf55'), rgb('5d7f45'), r.random() * 6)
        if len(pts) >= n: break
    h = weave(128, seed + 1); save(name, al * (.82 + .25 * h)[..., None], h, .9, k=2.2)
def floral_robe(): floral('floral_robe', '5b2446', ['e56a8f', 'f2a9bd', 'f0e2d8', 'c8415e'], 381, 40)
def floral_scarf(): floral('floral_scarf', 'b01f2e', ['f4e9da', 'f0b73b', '3a6ea5', 'e8708a'], 391, 30, .04, .1)
def tablecloth():
    h = weave(110, 401); a = ((xx * 7) % 1 < .09) | ((yy * 7) % 1 < .09); b = ((xx * 7 + .2) % 1 < .03) | ((yy * 7 + .2) % 1 < .03); al = mix(mix(rgb('ded8cd'), rgb('8d7a6c'), a.astype(np.float32) * .55), rgb('a4574a'), b.astype(np.float32) * .5); st = sm(.66, .72, sn(402, beta=1.5, lo=2, hi=60)); al = mix(al, rgb('8d7340'), st * .5); al = mix(al, rgb('4e2f1b'), sm(.78, .8, sn(403, beta=1.4, lo=4, hi=90)) * .55); save('tablecloth', al * (.8 + .25 * h)[..., None], h, .9 - .35 * st, k=2)
def cloth_woven():   # handwoven pink/green/white zig-zag cover from the kitchen reference
    h = weave(90, 411); v = yy * 4 % 1; z = np.abs((xx * 40) % 1 - .5) * .06; al = np.broadcast_to(rgb('e6e2dc'), (S, S, 3)).copy()
    for c0, w0, c in ((.12, .07, 'd98a9e'), (.30, .015, '3f7a63'), (.36, .015, '3f7a63'), (.55, .05, 'e3b2bb'), (.72, .02, '4d4a4a'), (.80, .03, '4f9a7a')): al = mix(al, rgb(c), (np.abs(v + z - .015 - c0) < w0 / 2 + .01).astype(np.float32) * .85)
    save('cloth_woven', al * (.8 + .3 * h)[..., None], h, .95, k=3)
def carpet():        # wall-hung oriental textile / rug
    h = sn(421, beta=.4, lo=90, hi=512); X = np.abs((xx * 2) % 1 - .5) * 2; Y = np.abs((yy * 2) % 1 - .5) * 2; q = lambda a: np.floor(a * 24) / 24; d = q(X) + q(Y); al = np.broadcast_to(rgb('6e1f1f'), (S, S, 3)).copy()
    for lo, hi, c in ((0, .22, 'd9b36a'), (.22, .34, '1f2c4a'), (.34, .5, 'a5562c'), (.5, .58, 'd8c7a0'), (.9, 1.0, 'd9b36a'), (1.0, 1.1, '27452f'), (1.5, 1.7, 'c08a3e')): al = mix(al, rgb(c), ((d >= lo) & (d < hi)).astype(np.float32) * .9)
    bd = np.minimum(np.minimum(xx, 1 - xx), np.minimum(yy, 1 - yy)); al = mix(al, rgb('241a1c'), ((bd > .03) & (bd < .045)).astype(np.float32)); al = mix(al, rgb('b98a45'), (bd < .03).astype(np.float32) * .7); save('carpet', al * (.65 + .55 * h)[..., None], h, 1., k=4)
def lino():          # patterned brown kitchen mat
    fu = (xx * 6) % 1 - .5; fv = (yy * 6) % 1 - .5; r = np.hypot(fu, fv); ring = (np.abs(r - .36) < .06) | (r < .12); al = mix(rgb('4a4034'), rgb('8d7f66'), ring.astype(np.float32)); r2 = np.hypot(np.abs(fu) - .5, np.abs(fv) - .5); al = mix(al, rgb('a08f70'), ((np.abs(r2 - .17) < .04)).astype(np.float32)); g = sn(431, beta=1.2, lo=3, hi=300); save('lino', al * (.7 + .5 * g)[..., None], .5 + .1 * ring + .1 * g, .5 + .3 * g, k=5)
def carpet_brown():
    h = sn(441, beta=.3, lo=80, hi=512); a = sn(442, beta=.8, lo=10, hi=200); al = mix(rgb('4d3a2c'), rgb('8a6f55'), sm(.4, .6, a)) * (.6 + .7 * h)[..., None]; save('carpet_brown', al, h, 1., k=5)
def velvet():
    h = sn(451, beta=.5, lo=40, hi=512); a = sn(452, beta=1.6, lo=2, hi=40); save('velvet', tone([1, 1, 1], .75 + .25 * a + .15 * (h - .5)), h, .8, k=2, size=512)
def upholstery():    # stained grey car / sofa fabric
    h = weave(100, 461); s = sm(.6, .75, sn(462, lo=1, hi=40)); al = mix(rgb('5b5d5e'), rgb('4a4133'), s * .6) * (.75 + .4 * h)[..., None]; save('upholstery', al, h, .95, k=3, size=512)
# ---------------------------------------------------------------- organic / fantasy
def organic():       # wet creature hide, neutral
    a = spec(471, beta=1.4, lo=3, hi=60) * 14; b = spec(472, beta=1.4, lo=3, hi=60) * 14; d1, d2, i = cells(420, 473); f = warp(d2 - d1, a, b); fold = sm(0, .03, f); d3, d4, j = cells(5000, 474); por = sm(0, .006, warp(d4 - d3, a * .5, b * .5)); vein = 1 - sm(.0, .05, np.abs(warp(spec(475, beta=1.6, lo=3, hi=40), a, b) * .3)); h = .5 * fold + .2 * por + .3 * vein + .1 * sn(476, beta=1, lo=10, hi=300); al = tone([1, .97, .9], .45 + .4 * fold + .12 * por); al = mix(al, np.array([.42, .24, .22]), vein * .45); save('organic', al, h, .28 + .25 * (1 - fold), k=11)
def amber():         # yellow colony membrane
    a = spec(481, beta=1.5, lo=2, hi=50) * 18; b = spec(482, beta=1.5, lo=2, hi=50) * 18; d1, d2, i = cells(90, 483); lob = warp(np.clip(1 - d1 * 9, 0, 1), a, b); w = warp(spec(484, beta=1.7, lo=2, hi=40), a, b); vein = 1 - sm(0, .06, np.abs(w * .3)); v2 = 1 - sm(0, .03, np.abs(warp(spec(485, beta=1.5, lo=6, hi=90), a, b) * .3)); al = mix(rgb('a8720f'), rgb('f2c637'), lob); al = mix(al, rgb('3d1d08'), np.clip(vein * .8 + v2 * .45, 0, 1)); save('amber', al, lob * .8 + .25 * vein + .1 * v2, .16 + .15 * lob, k=9)
def bark():
    a = sn(491, beta=1.1, lo=3, hi=300, ax=1, ay=.2); d1, d2, i = cells(500, 492, metric=(1, .3)); f = sm(0, .03, d2 - d1); al = mix(rgb('2b2520'), rgb('6d6257'), a * f); save('bark', al, .7 * f + .4 * a, .95, k=14)
def filth():         # stained outhouse interior
    a = sn(501, beta=1.4, lo=2, hi=200); st = sn(502, beta=1.3, lo=1, hi=120, ax=1, ay=.12); al = mix(rgb('5d5444'), rgb('2a2118'), a); al = mix(al, rgb('3d4a24'), sm(.55, .8, sn(503, lo=2, hi=90)) * .6); al = mix(al, rgb('1a120c'), sm(.55, .8, st) * .7); save('filth', al, .5 * a + .2 * st, .3 + .5 * a, k=9)
def rubber_mat():
    f = np.minimum((xx * 24) % 1, 1 - (xx * 24) % 1); h = sm(.1, .3, f); d = sn(511, lo=2, hi=100); al = mix(rgb('1a1a1a'), rgb('4b4238'), sm(.5, .8, d) * .7); save('rubber_mat', al, h, .85, k=5, size=512)
ALL = [n for n, f in list(globals().items()) if callable(f) and getattr(f, '__module__', '') == __name__ and f.__code__.co_argcount == 0]
def run(n): globals()[n](); return n
if __name__ == '__main__':
    OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); want = sys.argv[2:] or ALL; cv2.setNumThreads(1)
    with ProcessPoolExecutor(4) as ex:
        for n in ex.map(run, want): print(n, end=' ', flush=True)
