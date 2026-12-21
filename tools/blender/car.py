"""Car construction on implicit skins: panels, seams, glass, lamps, wheels and cabins shared by every passenger car."""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from PIL import Image, ImageDraw, ImageFont
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def pbr(c, r=.6, m=0., a=1.): return dict(pbrMetallicRoughness={'baseColorFactor': [*c, a], 'roughnessFactor': r, 'metallicFactor': m}, **({'alphaMode': 'BLEND'} if a < 1 else {}))
MATS = dict(PAINT=pbr((.2, .3, .6), .3, .2), PAINT2=pbr((.1, .1, .1), .35), CHROME=pbr((.86, .87, .88), .12, 1.), STEEL=pbr((.55, .56, .57), .38, 1.), ALLOY=pbr((.62, .63, .64), .3, 1.), IRON=pbr((.10, .10, .105), .6, .7), RUBBER=pbr((.022, .022, .024), .82), PLASTIC=pbr((.035, .035, .038), .62), PLASTIC2=pbr((.10, .10, .105), .7), GLASS=pbr((.55, .62, .62), .04, 0, .20), GLASS_TINT=pbr((.02, .022, .025), .05, 0, .86), GLASS_REAR=pbr((.55, .62, .62), .04, 0, .20), LENS=pbr((.95, .96, .97), .05, 0, .28), LAMP_HEAD=pbr((1., .98, .92), .15), LAMP_TAIL=pbr((.55, .015, .015), .12), LAMP_IND=pbr((.95, .36, .03), .12), LAMP_REV=pbr((.86, .87, .88), .12), REFLECTOR=pbr((.92, .92, .92), .08, 1.), SEAT=pbr((.16, .16, .17), .92), SEAT2=pbr((.28, .28, .29), .92), VINYL=pbr((.06, .06, .065), .5), CARPET=pbr((.05, .05, .055), .98), HEADLINER=pbr((.62, .60, .55), .95), WOOD=pbr((.22, .10, .045), .28), GAUGE=pbr((1, 1, 1), .4), PLATE=pbr((1, 1, 1), .35), DECAL=pbr((1, 1, 1), .5), NEEDLE=pbr((.95, .20, .03), .5), TYRE=pbr((.024, .024, .026), .9), DIRTY=pbr((.07, .065, .06), .95))
def png(im): b = io.BytesIO(); im.save(b, 'PNG', optimize=True); return b.getvalue()
def plate_tex(txt='СВ 0000 НГ', w=1024):
    h = w * 110 // 520; k = 2; im = Image.new('RGB', (w * k, h * k), (240, 241, 238)); d = ImageDraw.Draw(im); W, Hh = im.size; d.rectangle([0, 0, W * .085, Hh], fill=(20, 60, 160)); f = ImageFont.truetype(FONT, int(Hh * .20)); d.text((W * .0425, Hh * .78), 'НГ', font=f, fill='white', anchor='mm')
    for i in range(12): a = i * math.pi / 6; d.ellipse([W * .0425 + math.cos(a) * W * .026 - 5, Hh * .33 + math.sin(a) * W * .026 - 5, W * .0425 + math.cos(a) * W * .026 + 5, Hh * .33 + math.sin(a) * W * .026 + 5], fill=(250, 210, 40))
    f = ImageFont.truetype(FONT, int(Hh * .70)); im2 = Image.new('RGBA', (W, Hh), (0, 0, 0, 0)); ImageDraw.Draw(im2).text((0, Hh / 2), txt, font=f, fill=(18, 18, 20), anchor='lm'); bb = im2.getbbox(); t = im2.crop(bb).resize((int(W * .84), int(Hh * .62))); im.paste(t, (int(W * .12), int(Hh * .19)), t); d.rounded_rectangle([8, 8, W - 9, Hh - 9], 26, outline=(18, 18, 20), width=9); return png(im.resize((w, h), Image.LANCZOS))
def gauge_tex(style='old', w=1024):
    """cluster sheet: speedometer (left), rpm / clock (centre), fuel + temperature (right)"""
    k = 2; W = w * k; Hh = W // 2; im = Image.new('RGB', (W, Hh), (12, 12, 13)); d = ImageDraw.Draw(im); col = (236, 232, 214) if style == 'old' else (240, 240, 240)
    def dial(cx, cy, R, a0, a1, n, sub, lab, unit, red=None):
        d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(8, 8, 9), outline=(120, 118, 110) if style == 'old' else (60, 60, 60), width=6)
        for i in range(n * sub + 1):
            t = i / (n * sub); a = math.radians(a0 + (a1 - a0) * t); l = .16 if i % sub == 0 else .08; c = (230, 40, 25) if red is not None and t >= red else col; d.line([cx + math.cos(a) * R * .93, cy - math.sin(a) * R * .93, cx + math.cos(a) * R * (.93 - l), cy - math.sin(a) * R * (.93 - l)], fill=c, width=9 if i % sub == 0 else 5)
            if i % sub == 0 and lab: f = ImageFont.truetype(FONT, int(R * .15)); d.text((cx + math.cos(a) * R * .62, cy - math.sin(a) * R * .62), str(lab[i // sub]), font=f, fill=c, anchor='mm')
        d.text((cx, cy + R * .38), unit, font=ImageFont.truetype(FONT, int(R * .12)), fill=col, anchor='mm')
    R = Hh * .42
    if style == 'old': dial(W * .23, Hh * .5, R, 225, -45, 8, 4, [0, 20, 40, 60, 80, 100, 120, 140, 160], 'км/ч'); dial(W * .62, Hh * .5, R * .72, 210, -30, 4, 2, ['0', '¼', '½', '¾', '1'], 'БЕНЗИН', None); dial(W * .87, Hh * .5, R * .56, 210, -30, 2, 2, ['40', '80', '120'], '°C', .8)
    else: dial(W * .72, Hh * .5, R, 225, -45, 11, 2, list(range(0, 221, 20)), 'км/ч'); dial(W * .28, Hh * .5, R, 225, -45, 7, 4, list(range(8)), 'x1000', .86); dial(W * .5, Hh * .28, R * .42, 210, -30, 2, 2, None, '°C'); dial(W * .5, Hh * .74, R * .42, 210, -30, 2, 2, None, 'Е  П')
    return png(im.resize((w, w // 2), Image.LANCZOS))
def text_tex(txt, w=1024, h=128, col=(245, 246, 248), slant=.22, font=FONT, pad=.03, extra=None):
    k = 2; W, Hh = w * k, h * k; f = ImageFont.truetype(font, int(Hh * .9)); t = Image.new('L', (W * 3, Hh * 2), 0); ImageDraw.Draw(t).text((Hh, Hh), txt, font=f, fill=255, anchor='lm'); t = t.transform(t.size, Image.AFFINE, (1, slant, -slant * Hh, 0, 1, 0), Image.BICUBIC); t = t.crop(t.getbbox()).resize((int(W * (1 - 2 * pad)), int(Hh * .86)), Image.LANCZOS); a = Image.new('L', (W, Hh), 0); a.paste(t, (int(W * pad), int(Hh * .07))); im = Image.new('RGBA', (W, Hh), (*col, 0)); im.putalpha(a); return png(im.resize((w, h), Image.LANCZOS))
class Car:
    def __init__(s, name, S):
        s.n = name; s.S = S; s.A = Asm(); [s.A.mat(k, **v) for k, v in {**MATS, **S.get('mats', {})}.items()]; s.t = S.get('t', .020); s.iso = [0., -s.t]
        side = Field2(poly(S['side'])); pl = curve(S['plan'], 14); planp = Polygon([(z, x) for z, x in pl] + [(z, -x) for z, x in pl[::-1]]).buffer(0); plan = Field2(rnd(planp, S.get('rplan', .10), False)); ty, tv = A_(S['tuck'], float).T; tk = PchipInterpolator(ty, tv); gh = Field2(rnd(poly(S['gh']), S.get('rghp', .0), False)); yb, wb, tm = S['ghw']; gz = S.get('ghplan'); gw = PchipInterpolator(*A_(gz, float).T) if gz else None; cr, bow, rc, bowr = S.get('crown', .05), S.get('bow', .10), S.get('rcrown', .10), S.get('bowr', .06); rl, rg = S['r']; W = max(x for _, x in S['plan']); bump = S.get('bump'); nose = S.get('nosebow', 0.); tl = S.get('tailbow', 0.); zc = (S['zf'] + S['zr']) / 2; tm2 = S.get('tumble2', 0.)
        def f(P):
            x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; yy = y + cr * (x / W) ** 2 * sm(.7, .95, y / S['belt']); 
            if bump: yy = yy - bump(x, z)
            zz = z + np.where(z > zc, nose, -tl) * (x / W) ** 2.2; a = side(zz, yy); b = plan(z, x + tk(np.clip(y, ty[0], ty[-1]))); lo = smax(a, b, rl)
            w = wb if gw is None else gw(np.clip(z, gz[0][0], gz[-1][0])); h = y - yb; q = x - (w - tm * h - tm2 * h * h); q = q / math.sqrt(1 + tm * tm); zz = z + np.where(z > S.get('zmid', -.3), bow, -bowr) * x * x; c = gh(zz, y + rc * x * x); up = smax(c, q, rg); return smin(lo, up, S.get('rjoin', .014))
        s.f = f; b = poly(S['side']).bounds; g = poly(S['gh']).bounds; s.sk = Skin(f, (-W - .06, b[1] - .06, b[0] - .06), (W + .06, max(b[3], g[3]) + .06, b[2] + .06), S.get('h', .018) * (1.5 if os.environ.get('FAST') else 1)); s.W = W; s.O = s.sk.solid(0); s.I = s.sk.solid(-s.t); s.body = s.O - s.I; s.Ls = [0., -s.t]
        for n, v in S.get('imgs', {}).items(): s.A.mats[n]['image'] = v
    def lv(s, a): s.Ls.append(a) if a not in s.Ls else None; return s.sk.solid(a)
    def band(s, a, b): return s.lv(max(a, b)) - s.lv(min(a, b))
    def add(s, node, mat, m, **k): s.A.add(node, mat, m, **k)
    def skin(s, node, mat, m, **k): s.A.add(node, mat, m, sdf=(s.f, s.Ls), **k)
    def hit(s, o, d, far=14.):
        """march to the skin along a ray"""
        o, d = A_(o, float), A_(d, float); t = np.arange(0, far, .004); v = s.f(o + t[:, None] * d); k = np.nonzero(v < 0)[0]
        if not len(k): return None
        a, b = t[max(k[0] - 1, 0)], t[k[0]]
        for _ in range(18): m = (a + b) / 2; a, b = (a, m) if s.f((o + m * d)[None])[0] < 0 else (m, b)
        return o + b * d
    def cut(s, m): s.body = s.body - m
    def panel(s, m, gap=.0045):
        """m(e): solid of the panel region grown by e; returns the loose panel, leaves a seam in the body"""
        p = s.body ^ m(-gap / 2); s.body = s.body - m(gap / 2); return p
    def arches(s, R, x0, lip=None, liner=True, node='body', mat='PAINT', flat=None):
        S = s.S
        for z in (S['zf'], S['zr']):
            r = R if np.isscalar(R) else R[0 if z == S['zf'] else 1]
            for sg in (1, -1):
                c = cyl(r, 1., 'x', (sg * (x0 + .5), S['wy'], z), 64)
                if flat and z == S['zr']: c = c - cbox(3, 1, 2, (0, S['wy'] + flat + .5, z))
                if lip: k = cyl(r + lip, 1., 'x', (sg * (x0 + .5), S['wy'], z), 64) - c; s.skin(node, mat, (s.band(.007, -.004) ^ k) ^ cbox(9, 9, 9, (0, 4.5 + S['side_low'], 0)))
                s.cut(c)
                if liner: l = (cyl(r + .012, .30, 'x', (sg * (x0 + .15), S['wy'], z), 48) - cyl(r + .004, .5, 'x', (sg * (x0 + .15), S['wy'], z), 48)) ^ s.sk.solid(-.004); s.add(node, 'DIRTY', l ^ cbox(9, 2, 9, (0, S['wy'] + 1.0, 0))); d = cyl(r + .008, .008, 'x', (sg * x0, S['wy'], z), 48) ^ s.sk.solid(-.004); s.add(node, 'DIRTY', d)
    def glass(s, node, prism, poly_, mat='GLASS', seal='RUBBER', wseal=.012, lipout=.003, frame=None, wframe=.012, fm='CHROME', depth=(-.004, -.008)):
        """prism(poly) -> solid; cuts nothing, adds pane + seal (+ bright frame)"""
        s.skin(node, mat, s.band(*depth) ^ prism(poly_.buffer(-.002)), ao=False); s.skin(node, seal, s.band(lipout, -.014) ^ prism(ring(poly_, .002, -wseal)))
        if frame: s.skin(node, fm, s.band(frame, -.002) ^ prism(ring(poly_, wframe, .0)))
    def strip(s, node, mat, p, prism, out=.006, inn=-.002, **k): s.skin(node, mat, s.band(out, inn) ^ prism(p), **k)
    def decal(s, node, mat, prism, x0, x1, y0, y1, flip=1, out=.0014):
        P, T = pt(s.band(out, .0002) ^ prism(sbox(min(x0, x1), y0, max(x0, x1), y1))); C = P[T]; fn = np.cross(C[:, 1] - C[:, 0], C[:, 2] - C[:, 0]); g = s.f(C.mean(1) + fn / (np.linalg.norm(fn, axis=1, keepdims=True) + 1e-12) * .004) > s.f(C.mean(1)) + .003; T = T[g]
        s.skin(node, mat, (P, T), uvf=lambda C, n: np.stack([(C[..., 0] - x0) / (x1 - x0), (y1 - C[..., 1]) / (y1 - y0)], -1), ao=False)
    def decal_side(s, sg, mat, prism, z0, z1, y0, y1, node='body', out=.0025):
        P, T = pt(s.band(out, .0004) ^ prism(sbox(z0, y0, z1, y1))); C = P[T]; fn = np.cross(C[:, 1] - C[:, 0], C[:, 2] - C[:, 0]); T = T[fn[:, 0] * sg > np.abs(fn[:, 1]) + np.abs(fn[:, 2])]; s.skin(node, mat, (P, T), uvf=lambda C, n: np.stack([((z1 - C[..., 2]) if sg > 0 else (C[..., 2] - z0)) / (z1 - z0), (y1 - C[..., 1]) / (y1 - y0)], -1), ao=False)
# ---------------------------------------------------------------- wheels (axis X, outer face +X, centre at origin)
def tyre(R, W, rr, tread=True, n=52, ribs=3):
    sh = .24 * W; p = [(rr - .004, -W * .36), (rr + .012, -W * .44), (rr + (R - rr) * .45, -W * .515), (R - .030, -W * .49), (R - .008, -W * .44), (R - .001, -W * .36), (R, 0)]; p = curve(p[:4], 4)[:-1] + curve(p[3:], 5); p = p + [(r, -h) for r, h in p[::-1][1:]]; q = Polygon(p).buffer(0)
    for k in range(ribs): h = (k - (ribs - 1) / 2) * W * .22; q = q.difference(sbox(R - .009, h - .004, R + .01, h + .004))
    q = q.difference(sbox(rr - .02, -W * .33, rr + .003, W * .33)); m = lathe(q, 'x', int(n * 1.5) if tread else n)
    if tread:
        c = []
        for i in range(n):
            a = i * 360 / n
            for sg in (-1, 1): c.append(cbox(W * .36, .016, .0055, (sg * W * .34, R - .001, 0)).rotate((0, sg * 14, 0)).rotate((a + (180 / n if sg > 0 else 0), 0, 0)))
            c.append(cbox(W * .20, .012, .003, (0, R - .001, 0)).rotate((0, 25, 0)).rotate((a, 0, 0)))
        m = m - union(c)
    return m
def wheel(A, node, kind, R, W, rr, side=1, tread=True):
    """kind: steel | hubcap | five | seven | truck"""
    out = []; ad = lambda mat, m, **k: out.append((mat, m, k)); rw = W * .80
    ad('TYRE', tyre(R, W, rr, tread), ang=28); prof = [(rr + .010, -rw / 2), (rr + .010, -rw / 2 + .006), (rr - .012, -rw / 2 + .012), (rr - .030, -rw / 2 + .05), (rr - .030, rw / 2 - .05), (rr - .012, rw / 2 - .012), (rr + .010, rw / 2 - .006), (rr + .010, rw / 2), (rr - .002, rw / 2), (rr - .018, rw / 2 - .014), (rr - .036, rw / 2 - .05), (rr - .036, -rw / 2 + .05), (rr - .018, -rw / 2 + .014), (rr - .002, -rw / 2)]
    rm = 'STEEL' if kind in ('steel', 'hubcap', 'truck') else 'ALLOY'; ad(rm if kind != 'steel' else 'RIMPAINT', lathe(prof, 'x', 72)); xo = rw / 2
    if kind in ('five', 'seven'):
        n = 5 if kind == 'five' else 7; rin, rh = rr - .034, .058; face = lathe([(0, xo - .040), (0, xo - .018), (rh, xo - .014), (rh + .02, xo - .020), (rin * .75, xo - .016), (rin + .006, xo - .010), (rin + .006, xo - .040), (rin * .7, xo - .046), (rh, xo - .052)], 'x', 90); hol = []
        for i in range(n):
            a = 2 * math.pi * (i + .5) / n; w = math.pi / n * (.62 if kind == 'five' else .60); pts = [(math.cos(a + t * w) * (rin - .004), math.sin(a + t * w) * (rin - .004)) for t in np.linspace(-1, 1, 14)] + [(math.cos(a + t * w * .52) * (rh + .026), math.sin(a + t * w * .52) * (rh + .026)) for t in np.linspace(1, -1, 6)]; hol.append(pX(affinity.translate(rnd(Polygon(pts), .014, False), 0, 0), xo - .2, xo + .1))
        ad('ALLOY', bevel(face - union(hol), .004, 2, 40)); ad('PLASTIC', cyl(.030, .006, 'x', (xo - .013, 0, 0), 24)); ad('CHROME', cyl(.012, .008, 'x', (xo - .012, 0, 0), 5))
        for i in range(5): a = 2 * math.pi * i / 5; ad('STEEL', cyl(.0095, .014, 'x', (xo - .018, math.cos(a) * .046, math.sin(a) * .046), 6)); 
        ad('STEEL', cyl(rr - .055, .012, 'x', (-.005, 0, 0), 48) - cyl(.07, .1, 'x', (0, 0, 0), 24)); ad('IRON', cyl(.072, .06, 'x', (.0, 0, 0), 32)); ad('IRON', rbox(.06, .11, .075, .01, (-.012, 0, -(rr - .095))))
    else:
        f = lathe([(0, xo - .062), (0, xo - .055), (.055, xo - .050), (.075, xo - .034), (rr * .62, xo - .024), (rr * .80, xo - .046), (rr - .030, xo - .052), (rr - .030, xo - .060), (rr * .78, xo - .054), (rr * .6, xo - .032), (.07, xo - .042)], 'x', 60); n = 10 if kind == 'truck' else 8; hs = union([cyl(rr * (.10 if kind == 'truck' else .075), .2, 'x', (xo, math.cos(i * 2 * math.pi / n) * rr * .74, math.sin(i * 2 * math.pi / n) * rr * .74), 16) for i in range(n)]); ad('RIMPAINT' if kind == 'steel' else 'STEEL', f - hs)
        if kind == 'hubcap': c = lathe([(0, xo - .012), (.05, xo - .013), (.085, xo - .022), (rr * .60, xo - .028), (rr * .66, xo - .040), (rr * .60, xo - .046), (0, xo - .046)], 'x', 48); ad('CHROME', c); ad('PAINT', cyl(.020, .004, 'x', (xo - .0105, 0, 0), 24))
        for i in range(8 if kind == 'truck' else 4 if kind == 'steel' else 0): a = 2 * math.pi * i / (8 if kind == 'truck' else 4); ad('CHROME' if kind != 'truck' else 'IRON', cyl(.012 if kind != 'truck' else .018, .022, 'x', (xo - .04, math.cos(a) * (.05 if kind != 'truck' else .13), math.sin(a) * (.05 if kind != 'truck' else .13)), 6))
        if kind in ('steel', 'truck'): ad('IRON', cyl(.034 if kind != 'truck' else .10, .05 if kind != 'truck' else .12, 'x', (xo - .045, 0, 0), 20))
        ad('IRON', cyl(rr - .06, .05, 'x', (-.02, 0, 0), 36))
    o = A_(A.nodes[node]['p'])
    for mat, m, k in out: P, T = m if isinstance(m, tuple) else pt(m); P, T = (P, T) if side > 0 else mirx((P, T)); A.add(node, mat, (P + o, T), **k)
# ---------------------------------------------------------------- cabin furniture
def cushion(w, h, d, bolst=.03, lv=2, puff=.02, taper=0.):
    """soft block: grid cage -> subdivision"""
    nx, ny, nz = 4, 2, 4; X = {}; P = []; F = []
    def v(i, j, k):
        if (i, j, k) not in X:
            u, t, q = i / nx * 2 - 1, j / ny * 2 - 1, k / nz * 2 - 1; e = bolst * max(0, abs(u) - .45) / .55 if t > 0 else 0; pf = puff * (1 - u * u) * (1 - q * q) * (1 if t > 0 else 0); X[(i, j, k)] = len(P); P.append([u * w / 2 * (1 - taper * (q + 1) / 2), t * h / 2 + (e + pf if t > 0 else 0), q * d / 2])
        return X[(i, j, k)]
    for i in range(nx):
        for k in range(nz): F.append([v(i, ny, k), v(i, ny, k + 1), v(i + 1, ny, k + 1), v(i + 1, ny, k)]); F.append([v(i, 0, k), v(i + 1, 0, k), v(i + 1, 0, k + 1), v(i, 0, k + 1)])
        for j in range(ny): F.append([v(i, j, nz), v(i + 1, j, nz), v(i + 1, j + 1, nz), v(i, j + 1, nz)]); F.append([v(i, j, 0), v(i, j + 1, 0), v(i + 1, j + 1, 0), v(i + 1, j, 0)])
    for k in range(nz):
        for j in range(ny): F.append([v(nx, j, k), v(nx, j + 1, k), v(nx, j + 1, k + 1), v(nx, j, k + 1)]); F.append([v(0, j, k), v(0, j, k + 1), v(0, j + 1, k + 1), v(0, j + 1, k)])
    return subsurf(P, F, lv)
def seat(A, node, x, y, z, w=.50, back=.62, tilt=16, head=True, m1='SEAT', m2='VINYL', lv=2):
    """y: cushion top; z: hip point"""
    A.add(node, m1, xf(cushion(w, .15, .52, .035, lv), rot((1, 0, 0), -7), (x, y - .075, z + .16)), ang=60, uv=.5); R = rot((1, 0, 0), -(90 + tilt)); up = R @ A_([0, 0, -1.]) * -1; B = xf(cushion(w, .13, back, .04, lv, .015, .10), rot((1, 0, 0), 90 - tilt) @ rot((0, 0, 1), 0), (0, 0, 0)); a = math.radians(tilt); d = A_([0, math.cos(a), -math.sin(a)]); P, T = B; P = P + A_([x, y - .02, z - .13]) + d * back / 2; A.add(node, m1, (P, T), ang=60, uv=.5); A.add(node, m2, xf(rbox(w * .9, back * .92, .03, .012), rot((1, 0, 0), -tilt), A_([x, y - .02, z - .13]) + d * back / 2 - A_([0, math.sin(a), math.cos(a)]) * .072))
    if head:
        h = A_([x, y - .02, z - .13]) + d * (back + .13); A.add(node, m1, xf(cushion(w * .5, .10, .17, .01, lv), rot((1, 0, 0), 90 - tilt), h), ang=60, uv=.5)
        for sg in (-1, 1): A.add(node, 'CHROME', tube([h + d * .0 + [sg * .055, 0, 0], h - d * .16 + [sg * .055, 0, 0]], .006, 8))
    for sg in (-1, 1): A.add(node, 'IRON', cbox(.035, .03, .50, (x + sg * w * .33, y - .185, z + .14)))
def bench(A, node, y, z, w=1.24, back=.58, tilt=22, m1='SEAT', heads=0, lv=2):
    a = math.radians(tilt); d = A_([0, math.cos(a), -math.sin(a)])
    for k in (-1, 1): A.add(node, m1, xf(cushion(w / 2, .16, .50, .012, lv), rot((1, 0, 0), -8), (k * w / 4, y - .08, z + .17)), ang=60, uv=.5); P, T = xf(cushion(w / 2, .13, back, .012, lv), rot((1, 0, 0), 90 - tilt)); A.add(node, m1, (P + A_([k * w / 4, y - .02, z - .12]) + d * back / 2, T), ang=60, uv=.5)
    for k in range(heads): x = (k - (heads - 1) / 2) * w / heads; h = A_([x, y - .02, z - .12]) + d * (back + .07); A.add(node, m1, xf(cushion(.24, .09, .13, .01, lv), rot((1, 0, 0), 90 - tilt), h), ang=60, uv=.5)
def steering(A, x, y, z, R=.195, tilt=28, spokes=2, r=.011, mat='VINYL', hub='VINYL', horn='CHROME', old=True, node='steer'):
    """node local Z = column axis; runtime spins about the tilted axis"""
    A.node(node, (x, y, z), 'body', extras={'tilt': tilt}); Q = rot((1, 0, 0), tilt); a = lambda m, mt, **k: A.add(node, mt, xf(m, Q, (x, y, z)), **k)   # wheel plane normal ~ -z tilted up
    a(torus(R, r, 'z', n=56, m=12), mat, ang=60)
    if old:
        for sg in (-1, 1): a(tube(curve([(sg * .02, -.02, .035), (sg * R * .5, -.035, .022), (sg * (R - .004), -.045, 0)], 6), .009, 8, sec=[(math.cos(t) * 1.6, math.sin(t) * .55) for t in np.linspace(0, 6.28, 9)[:-1]]), 'IRON', ang=60)
        a(cyl(.045, .03, 'z', (0, -.02, .03), 28), hub); a(torus(R * .56, .0035, 'z', (0, -.02, .012), 40, 6), horn, ang=60); a(cyl(.022, .008, 'z', (0, -.02, .012), 24), horn)
    else:
        a(bevel(pZ(rnd(poly([(-.085, .05), (.085, .05), (.10, -.01), (.055, -.085), (-.055, -.085), (-.10, -.01)]), .03, False), -.02, .045), .012, 3), hub, ang=50)
        for an in ((180, 0, 270) if spokes == 3 else (205, 335, 160, 20)): q = math.radians(an); c, s_ = math.cos(q), math.sin(q); a(tube([(c * .07, s_ * .07, .012), (c * R * .7, s_ * R * .7, .008), (c * (R - .004), s_ * (R - .004), 0)], .013, 8, sec=[(math.cos(t) * 1.25, math.sin(t) * .55) for t in np.linspace(0, 6.28, 11)[:-1]]), mat, ang=60)
    ax = Q @ A_([0, 0, 1.]); A.add('body', 'PLASTIC', tube([A_([x, y, z]) + ax * .05, A_([x, y, z]) + ax * .34], .032, 16)); p = A_([x, y, z]) + ax * .09
    for sg in (-1, 1): A.add('body', 'PLASTIC', tube([p, p + [sg * .09, .012, -.005], p + [sg * .16, .025, -.02]], [.008, .006, .008], 8))
def gauges(A, x, y, z, w, h, tilt, needles, node='body'):
    """textured face (material GAUGE) + needle nodes: needles = [(name, u, v, len, a0, a1)] angles in the face plane"""
    Q = rot((1, 0, 0), tilt); X = A_([[[-w / 2, h / 2, 0], [-w / 2, -h / 2, 0]], [[w / 2, h / 2, 0], [w / 2, -h / 2, 0]]], float); P, T = grid(X); P = P @ Q.T + A_([x, y, z]); fn = np.cross(P[T[0, 1]] - P[T[0, 0]], P[T[0, 2]] - P[T[0, 0]]); T = T if fn[2] < 0 else T[:, ::-1]
    A.add(node, 'GAUGE', (P, T), uvf=lambda C, n: np.stack([.5 - ((C - A_([x, y, z])) @ Q)[..., 0] / w, .5 - ((C - A_([x, y, z])) @ Q)[..., 1] / h], -1))
    for nm, u, v, l, a0, a1 in needles:
        c = Q @ A_([(.5 - u) * w, (.5 - v) * h, -.006]) + A_([x, y, z]); A.node('needle_' + nm, c, node, extras={'a0': a0, 'a1': a1, 'tilt': tilt}); A.add('needle_' + nm, 'NEEDLE', xf(cbox(l, .0028, .0016, (l * .42, 0, 0)), Q @ np.diag([-1., 1, -1]), c)); A.add('needle_' + nm, 'PLASTIC', xf(cyl(.007, .006, 'z', (0, 0, 0), 16), Q, c))
