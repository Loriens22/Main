"""Builds every human of the cast. usage: python chars.py OUT name [name...]"""
import sys, os, json, math, time, numpy as np, cv2
sys.path.insert(0, os.path.dirname(__file__))
import mh, garment as G, hair as H
from garment import Garment, Body, sm
from glb import GLB, normals, split_uv
from mathutils.bvhtree import BVHTree
from PIL import Image, ImageDraw, ImageFont
import io
OUT = sys.argv[1]; HOLD = {}
FONT = os.environ.get('GFONT', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
def png(a): b = io.BytesIO(); Image.fromarray(a).save(b, 'PNG'); return b.getvalue()
def jpg(a, q=93): b = io.BytesIO(); Image.fromarray(a).save(b, 'JPEG', quality=q); return b.getvalue()
def text(t, col, size=120, font=FONT, pad=10, spacing=0, stroke=0):
    f = ImageFont.truetype(font, size); x0, y0, x1, y1 = f.getbbox(t, stroke_width=stroke); im = Image.new('RGBA', (x1 - x0 + 2 * pad, y1 - y0 + 2 * pad)); ImageDraw.Draw(im).text((pad - x0, pad - y0), t, font=f, fill=tuple(int(c * 255) for c in col) + (255,), stroke_width=stroke); return np.asarray(im).astype(np.float32) / 255
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
CROP = (.632, .135, 1.0, .835)   # u0,v0,u1,v1 of the head inside the MakeHuman atlas
class Char:
    def __init__(s, name, sp):
        s.name, s.sp = name, sp; V = mh.shape(**sp['shape']) * .1; base = V[mh.load_obj(mh.MH + '3dobjs/base.obj')[2][:13378]].reshape(-1, 3); s.y0 = base[:, 1].min(); V[:, 1] -= s.y0; V[:, 2] -= V[:13380, 2].mean() * 0; k = sp.get('tall', 1.); s.V = V * k; s.k = k; s.b = Body(s.V); s.J = s.b.J; s.g = GLB(); s.parts = []; s.bones = [(n, p) for n, p in zip(mh.NAMES, mh.PAR)]; s.hb = {}; s.morphs = None; s.garments = []
    # --- skin
    def headmesh(s):
        b = s.b; sp = s.sp; o, vt, f, ft, g = mh.load_obj(mh.MH + '3dobjs/base.obj'); hw = b.fw('head', 'neck') + b.fw('eyeL', 'eyeR'); chest = b.fw('chest2', 'clavL', 'clavR'); ny = s.J['neck'][1]; cy = b.V[b.F].mean(1)[:, 1]; low = sp.get('neck', -.07); near = np.abs(b.V[b.F].mean(1)[:, 0]) < .15; sel = (hw[b.F].min(1) > .3) | ((cy > ny + low) & near & ((hw + chest)[b.F].min(1) > .5)); F, FT = b.F[sel], b.FT[sel]; uv = vt.copy(); c = uv[FT].mean(1); inside = (c[:, 0] > CROP[0]) & (c[:, 1] > CROP[1]) & (c[:, 1] < CROP[3])
        U = (uv - [CROP[0], CROP[1]]) / [CROP[2] - CROP[0], CROP[3] - CROP[1]]; T, TT = mh.tri_quads(F, FT); ins = np.concatenate([inside, inside]); bad = c[:, 1] < CROP[1]; T0 = np.concatenate([F[:, [0, 1, 2]], F[:, [0, 2, 3]]]); keep = (T0[:, 0] != T0[:, 1]) & (T0[:, 1] != T0[:, 2]) & (T0[:, 0] != T0[:, 2]); ins = ins[keep]; torso = np.concatenate([(~inside) & (c[:, 0] < .75) & (c[:, 1] > .62)] * 2)[keep]
        q = Garment('head', b); q.P = b.V; q.F = F; UU = np.concatenate([U, [[.93, .035]], [[.05, .5]]]); TT = TT.copy(); mouth = ~ins & ~torso; TT[mouth] = len(U); q.T = T; q.TT = TT; q.uv = UU; q.size = 1024
        # chest skin (below the neck seam) keeps its own atlas area: remap to a plain neck patch
        if torso.any(): nk = np.array([.985, .5]); TT[torso] = len(U) + 1; q.uv[len(U) + 1] = [.985, .52]
        s.head = q; q.uvm = 1; q.edge = None; return q
    def skin(s, out=1024):
        sp = s.sp; q = s.head; im = cv2.imread(mh.MA + 'skins/textures/' + sp['skin'] + '.png')[..., ::-1]; Hh, W = im.shape[:2]; x0, x1 = int(CROP[0] * W), W; y0, y1 = int((1 - CROP[3]) * Hh), int((1 - CROP[1]) * Hh); a = cv2.resize(im[y0:y1, x0:x1], (out, out), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255; q.size = out; q.raster(); q.edge = None; q.col = a.copy(); q.h = np.zeros((out, out), np.float32); p = q.pos; b = s.b; J = s.J; ey = J['eyeL'][1]; m = q.msk
        t = np.array(sp.get('tone', (1, 1, 1)), np.float32); q.col *= t; lum = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY); hp = lum - cv2.GaussianBlur(lum, (0, 0), 6); q.h += np.clip(hp, -.06, .06) * 9; r = np.random.default_rng(3); po = cv2.GaussianBlur(r.normal(size=(out, out)).astype(np.float32), (0, 0), 1.1); q.h += po * .22 * sp.get('pores', 1.)
        c = np.array([0, ey + .022, J['eyeL'][2] - .082]); az = np.arctan2(p[..., 0] - c[0], p[..., 2] - c[2]); hl = H.hairline(az, sp.get('line', H.FEM)); sc = sm(-.004, .012, p[..., 1] - ey - hl) * m; hc = np.array(sp['haircol'], np.float32); amt = sp.get('scalp', .94); base = q.col * (1 - amt) + hc * .55 * amt; q.col = q.col * (1 - sc[..., None]) + base * sc[..., None]
        clean = sm(-.055, -.01, p[..., 1] - ey - hl) * (1 - sc) * (np.abs(np.degrees(az)) < 80) * m   # wipe the photo hairline so the forehead is plain skin
        fore = q.col[m & (np.abs(p[..., 0]) < .02) & (np.abs(p[..., 1] - ey - .045) < .008) & (p[..., 2] > c[2])].mean(0); q.col = q.col * (1 - clean[..., None] * .75) + (fore * (.85 + .3 * (lum[..., None] - lum[m].mean()))) * clean[..., None] * .75
        s.fore = fore
        if sp.get('stubble'):
            col, am = sp['stubble']; jaw = m & (p[..., 2] > J['head'][2] - .02); mo = s.mouth(); d = np.hypot(p[..., 0] / 1.0, (p[..., 1] - (mo[1] - .012)) / .8); bm = sm(.085, .05, d) * sm(mo[1] + .034, mo[1] + .012, p[..., 1]); lip = sm(.030, .022, np.hypot(p[..., 0], (p[..., 1] - mo[1]) * 2.6)); bm = np.clip(bm - lip, 0, 1) * jaw; n = (r.random((out, out)) > .72).astype(np.float32); n = cv2.GaussianBlur(n, (0, 0), .8); q.col = q.col * (1 - (bm * am * (.35 + n))[..., None]) + np.array(col) * (bm * am * (.35 + n))[..., None]; q.h += n * bm * .5
        if sp.get('makeup'): sp['makeup'](s, q)
        q.col[int(out * .93):, int(out * .87):] = (.26, .07, .07); rgbv, nm = q.textures(1.6)
        # solid patch for hidden skin
        return rgbv, nm
    def mouth(s): return s.b.V[mh.load_obj(mh.MH + '3dobjs/base.obj')[2][0]].mean(0) * 0 + (s.J['head'] * [0, 0, 0] + s.lipc)
    def finish_head(s):
        sp = s.sp; b = s.b; V = s.V; q = s.headmesh(); D = {k: mh.face_delta(V, v) for k, v in mh.MORPHS.items()}; D = mh.mouth_shapes(V, D, mh.face_delta); s.D = D
        # mouth centre from the pose-unit weights (oris)
        i = np.argmax(np.linalg.norm(D['oo'], axis=1)); w = np.linalg.norm(D['oo'], axis=1); w = w * (V[:, 2] > V[i, 2] - .03); s.lipc = (V * w[:, None]).sum(0) / w.sum(); s.lipc[0] = 0
        col, nm = s.skin(sp.get('headres', 1024)); g = s.g; vi, uv, T = split_uv(q.T, q.TT, q.uv); ntri = q.T; N0 = normals(V, mh.quads2tri(mh.load_obj(mh.MH + '3dobjs/base.obj')[2][:13378]) if hasattr(mh, 'quads2tri') else ntri); mor = []
        for k in mh.MORPHS: dn = normals(V + D[k], b.T) - b.N; mor.append((D[k][vi], dn[vi]))
        m = g.material('SKIN', pbrMetallicRoughness={'baseColorTexture': {'index': g.image(jpg(col), 'image/jpeg')}, 'roughnessFactor': .55, 'metallicFactor': 0}, normalTexture={'index': g.image(jpg(nm, 95), 'image/jpeg')}); s.addpart('head', V[vi], b.N[vi], T, m, uv, W=b.W[vi], mor=mor, uvflip=True)
        # hands
        hs = b.fw(*[n for n in mh.NAMES if n[:4] == 'hand' or n[0] == 'f' and n[1].isdigit()]); fw = hs + b.fw('ftwL', 'ftwR') * (1 if sp.get('forearm') else .0); F = b.F[(hs[b.F].max(1) > .2)]; FT = b.FT[(hs[b.F].max(1) > .2)]; T, TT = mh.tri_quads(F, FT); vi, uv, T = split_uv(T, TT, b.vt); im = cv2.imread(mh.MA + 'skins/textures/' + sp['skin'] + '.png')[..., ::-1]; W_ = im.shape[1]; u0, v0, u1, v1 = .355, 0., .80, .20; hc = cv2.resize(im[int((1 - v1) * W_):int((1 - v0) * W_), int(u0 * W_):int(u1 * W_)], (512, 256), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 * np.array(sp.get('tone', (1, 1, 1)))
        uvh = (uv - [u0, v0]) / [u1 - u0, v1 - v0]; uvh = np.clip(uvh, .002, .998)
        if sp.get('nails'):
            pass
        m = g.material('HANDS', pbrMetallicRoughness={'baseColorTexture': {'index': g.image(jpg((np.clip(hc, 0, 1) * 255).astype(np.uint8)), 'image/jpeg')}, 'roughnessFactor': .6, 'metallicFactor': 0}); s.addpart('hands', V[vi], b.N[vi], T, m, uvh, W=b.W[vi], uvflip=True)
        if sp.get('nails'):
            P_ = [];
            for S_ in 'LR':
                for q_ in range(1, 6):
                    a, c = s.J[f'f{q_}2{S_}'], s.J[f'f{q_}3{S_}']; d = c - a; d /= np.linalg.norm(d); tip = c + d * .026 * (1.05 if q_ in (2, 3, 4) else .85); i = b.tree.query(tip)[1]; s.nail(tip, d, f'f{q_}3{S_}', sp['nails'])
        # eyes
        pr = mh.Proxy(mh.MH + 'eyes/low-poly/low-poly.mhclo'); P = pr.fit(V / .1) * .1; T, TT = mh.tri_quads(pr.f, pr.ft); W = np.clip(pr.carry(b.W), 0, 1); vi, uv, T = split_uv(T, TT, pr.vt); e = cv2.imread((mh.MA if sp['eyes'] != 'brown' else mh.MH) + f"eyes/materials/{sp['eyes']}_eye.png", cv2.IMREAD_UNCHANGED); e = cv2.resize(e[..., :3][..., ::-1], (512, 512), interpolation=cv2.INTER_AREA); e = eyefix(e, sp['eyes']); We = np.zeros((len(P), len(mh.NAMES))); We[P[:, 0] > 0, mh.NAMES.index('eyeL')] = 1; We[P[:, 0] <= 0, mh.NAMES.index('eyeR')] = 1; m = g.material('EYES', pbrMetallicRoughness={'baseColorTexture': {'index': g.image(jpg(e), 'image/jpeg')}, 'roughnessFactor': .08, 'metallicFactor': 0}); s.addpart('eyes', P[vi], normals(P, pr_t(pr))[vi], T, m, uv, W=We[vi], uvflip=True)
        # teeth + tongue
        for nm_, pth, tex in (('teeth', 'teeth/teeth_base/teeth_base.mhclo', None), ('tongue', 'tongue/tongue01/tongue01.mhclo', None)): s.proxy(nm_, mh.MA + pth, nm_.upper(), .25 if nm_ == 'teeth' else .4, 256)
        s.proxy('brows', mh.MA + f"eyebrows/{sp['brow']}/{sp['brow']}.mhclo", 'BROWS', .8, 256, tint=sp.get('browcol', sp['haircol']), alpha=True); s.proxy('lashes', mh.MA + f"eyelashes/{sp.get('lash', 'eyelashes01')}/{sp.get('lash', 'eyelashes01')}.mhclo", 'LASHES', .8, 256, alpha=True)
    def nail(s, tip, d, bone, col):
        i = s.b.tree.query(tip, k=6)[1]; n = np.array([0, 1., 0]) * .6 + np.array([np.sign(tip[0]) * .5, 0, .2]); n -= d * (n @ d); n /= np.linalg.norm(n); w = np.cross(d, n); P = []
        for a in np.linspace(0, 1, 5):
            for c in (-1, -.5, 0, .5, 1): hw = .0055 * (1 - a ** 3 * .75); P.append(tip - d * .012 + d * .034 * a + w * hw * c + n * (.0062 - .0022 * c * c - .003 * a))
        P = np.array(P); T = [[r * 5 + c, r * 5 + c + 1, r * 5 + c + 6] for r in range(4) for c in range(4)] + [[r * 5 + c, r * 5 + c + 6, r * 5 + c + 5] for r in range(4) for c in range(4)]; T = np.array(T); N = normals(P, T)
        if N.mean(0) @ n < 0: T = T[:, ::-1]; N = -N
        s.solid('nails', P, T, 'NAILS', col, .12, 0, bone, N)
    def solid(s, name, P, T, mat, col, rough, metal, bone, N=None, uv=None, vc=None, extra={}):
        W = np.zeros((len(P), len(mh.NAMES)));
        if isinstance(bone, str): W[:, mh.NAMES.index(bone)] = 1
        else: W = bone
        m = s.g.material(mat, pbrMetallicRoughness={'baseColorFactor': [c ** 2.2 for c in col[:3]] + [col[3] if len(col) > 3 else 1], 'roughnessFactor': rough, 'metallicFactor': metal}, **extra); s.addpart(name, P, normals(P, T) if N is None else N, T, m, uv, W=W, col=vc)
    def proxy(s, name, path, mat, rough, res, tint=None, alpha=False):
        pr = mh.Proxy(path); P = pr.fit(s.V / .1) * .1; T, TT = mh.tri_quads(pr.f, pr.ft); vi, uv, T2 = split_uv(T, TT, pr.vt); W = np.clip(pr.carry(s.b.W), 0, 1); tex = None
        if not pr.mat or not os.path.exists(pr.mat): pr.mat = mh.MA + 'teeth/materials/teeth.mhmat'
        for l in open(pr.mat):
            a = l.split()
            if a and a[0] == 'diffuseTexture': tex = os.path.join(os.path.dirname(pr.mat), a[1])
        im = cv2.imread(tex, cv2.IMREAD_UNCHANGED)
        if im.dtype != np.uint8: im = (im / 257).astype(np.uint8)
        if im.ndim == 2: im = np.stack([im] * 3, -1)
        im = cv2.resize(im, (res * im.shape[1] // max(im.shape[:2]) // 4 * 4, res * im.shape[0] // max(im.shape[:2]) // 4 * 4), interpolation=cv2.INTER_AREA); im = im[..., [2, 1, 0, 3]] if im.shape[2] == 4 else im[..., ::-1]
        if tint is not None: im = im.copy(); im[..., :3] = (np.array(tint) * 255 * .8).astype(np.uint8)
        mor = [(pr.carry(s.D[k])[vi], np.zeros((len(vi), 3))) for k in mh.MORPHS]; ex = {'alphaMode': 'BLEND', 'doubleSided': True} if alpha else {}; data = (png(im), 'image/png') if im.shape[2] == 4 else (jpg(im), 'image/jpeg'); m = s.g.material(mat, pbrMetallicRoughness={'baseColorTexture': {'index': s.g.image(*data)}, 'roughnessFactor': rough, 'metallicFactor': 0}, **ex); N = normals(P, pr_t(pr)); s.addpart(name, P[vi], N[vi], T2, m, uv, W=W[vi], mor=mor, uvflip=True); return P
    def mhcloth(s, asset, mat, res=1024, tint=None, rough=.85, recolor=None, inflate=0.):
        pr = mh.Proxy(mh.MA + f'clothes/{asset}/{asset}.mhclo'); P = pr.fit(s.V / .1) * .1; t = pr_t(pr); N = normals(P, t); P = P + N * inflate; T, TT = mh.tri_quads(pr.f, pr.ft); vi, uv, T2 = split_uv(T, TT, pr.vt); W = np.clip(pr.carry(s.b.W), 0, 1); s.b.cover[pr.delete] = True; im = cv2.imread(mh.MA + f'clothes/{asset}/{asset}_diffuse.png')[..., ::-1]; im = cv2.resize(im, (res, res), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
        if recolor: im = recolor(im)
        if tint is not None: im = np.clip(im * np.array(tint), 0, 1)
        a = {'pbrMetallicRoughness': {'baseColorTexture': {'index': s.g.image(jpg((im * 255).astype(np.uint8)), 'image/jpeg')}, 'roughnessFactor': rough, 'metallicFactor': 0}}; n = mh.MA + f'clothes/{asset}/{asset}_normal.png'
        if os.path.exists(n): a['normalTexture'] = {'index': s.g.image(jpg(cv2.resize(cv2.imread(n)[..., ::-1], (res, res), interpolation=cv2.INTER_AREA)), 'image/jpeg')}
        s.addpart(mat, P[vi], N[vi], T2, s.g.material('CLOTH_' + mat, **a), uv, W=W[vi], uvflip=True); return P
    def cloth(s, q, detail='fabric', rough=.85, dscale=None, k=2.2, sheen=0., double=False):
        """export a finished Garment"""
        dscale = dscale or {'nylon': .05, 'twill': .05, 'fabric': .07, 'knit': .12, 'fleece': .14}.get(detail, .1)
        c, n = q.textures(k); vi, uv, T = split_uv(q.T, q.TT, q.uv); N = normals(q.P, q.T); col = np.stack([q.aov] * 3 + [np.ones(len(q.P))], 1)[vi] if hasattr(q, 'aov') else None; m = s.g.material('CLOTH_' + q.name, pbrMetallicRoughness={'baseColorTexture': {'index': s.g.image(jpg(c), 'image/jpeg')}, 'roughnessFactor': rough, 'metallicFactor': 0}, normalTexture={'index': s.g.image(jpg(n, 95), 'image/jpeg')}, extras={'detail': detail, 'rep': q.uvm / dscale, 'sheen': sheen}, **({'doubleSided': True} if double else {})); s.addpart(q.name, q.P[vi], N[vi], T, m, uv, W=q.W[vi], col=col, uvflip=True)
    def hair(s, g, col, tip=None, streak=None, root=1.):
        P, N, U, C, T = g.mesh(); C = C ** root; r = np.random.default_rng(5); base = np.array(col); c = np.repeat(base[None], len(P), 0) * C[:, None]
        if streak is not None: st, am = streak; k = (np.floor(C * 997) % 7 < am * 7); c[k] = np.array(st) * C[k][:, None]
        if tip is not None: t = np.clip(1 - U[:, 1], 0, 1)[:, None]; c = c * (1 - t) + np.array(tip) * C[:, None] * t
        W = np.zeros((len(P), len(mh.NAMES))); W[:, mh.NAMES.index('head')] = 1; low = P[:, 1].min(); chin = s.J['head'][1]
        if low < chin - .12:   # spring bones for long hair
            hd = mh.NAMES.index('head'); n0 = len(s.bones); ex = {}
            for t_, (x, z) in {'L': (.085, .06), 'R': (-.085, .06), 'B': (0, -.07)}.items(): ex[t_] = (len(s.bones), len(s.bones) + 1); s.bones += [('hair' + t_ + '1', hd), ('hair' + t_ + '2', len(s.bones))]; s.hb['hair' + t_ + '1'] = np.array([x, chin + .02, s.J['head'][2] + z]); s.hb['hair' + t_ + '2'] = np.array([x * 1.1, chin - .14, s.J['head'][2] + z])
            W = np.pad(W, ((0, 0), (0, 6))); f = sm(chin + .05, chin - .05, P[:, 1]); f2 = sm(chin - .08, chin - .22, P[:, 1]); bk = sm(s.J['head'][2] + .02, s.J['head'][2] - .05, P[:, 2]); lf = sm(-.03, .03, P[:, 0]) * (1 - bk); rt = (1 - sm(-.03, .03, P[:, 0])) * (1 - bk); W[:, hd] = 1 - f
            for w_, t_ in ((lf, 'L'), (rt, 'R'), (bk, 'B')): W[:, ex[t_][0]] = w_ * f * (1 - f2); W[:, ex[t_][1]] = w_ * f * f2
        vc = np.concatenate([np.clip(c, 0, 1.6) ** 2.2, np.ones((len(P), 1))], 1); m = s.g.material('HAIR', pbrMetallicRoughness={'baseColorFactor': [1, 1, 1, 1], 'roughnessFactor': .42, 'metallicFactor': 0}, doubleSided=True, alphaMode='MASK', extras={'hair': 1}); s.addpart('hair', P, N, T, m, U, W=W, col=vc, uvflip=True)
    def addpart(s, name, P, N, T, mat, uv=None, W=None, col=None, mor=None, uvflip=False):
        if uv is not None and uvflip: uv = np.stack([uv[:, 0], 1 - uv[:, 1]], 1)
        s.parts.append((name, P, N, T, mat, uv, W, col, mor))
    def bvh(s):
        P = [s.b.V]; T = [s.b.T]; k = len(s.b.V)
        for q in s.garments: P.append(q.P); T.append(q.T + k); k += len(q.P)
        return BVHTree.FromPolygons(np.concatenate(P).tolist(), np.concatenate(T).tolist())
    def save(s):
        g = s.g; nb = len(s.bones); pos = {**{n: s.J[n] for n in mh.NAMES}, **s.hb}; ids = []; base = len(g.j['nodes'])
        for i, (n, p) in enumerate(s.bones): t = pos[n] - (pos[s.bones[p][0]] if p >= 0 else 0); g.node(n, translation=[float(x) for x in t]); ids.append(base + i)
        for i in range(nb):
            ch = [base + j for j, (n, p) in enumerate(s.bones) if p == i]
            if ch: g.j['nodes'][base + i]['children'] = ch
        ib = np.tile(np.eye(4), (nb, 1, 1)); ib[:, 3, :3] = -np.array([pos[n] for n, _ in s.bones]); g.j['skins'] = [{'joints': ids, 'inverseBindMatrices': g.acc(ib.reshape(nb, 16), 'MAT4', 5126), 'skeleton': base}]; g.j['scenes'][0]['nodes'].append(base); tris = 0; groups = {}
        for p in s.parts: groups.setdefault((p[4], p[8] is not None), []).append(p)
        for (mat, hm), L in groups.items():
            k = 0; P, N, T, U, W, C, M = [], [], [], [], [], [], [[] for _ in mh.MORPHS]
            for (name, p, n, t, _, uv, w, c, mo) in L:
                P.append(p); N.append(n); T.append(t + k); k += len(p); U.append(uv if uv is not None else np.zeros((len(p), 2))); W.append(np.pad(w, ((0, 0), (0, nb - w.shape[1])))); C.append(c if c is not None else np.ones((len(p), 4)))
                if hm: [M[i].append(x) for i, x in enumerate(mo)]
            P, N, T, U, W, C = map(np.concatenate, (P, N, T, U, W, C)); jo = np.argsort(-W, 1)[:, :4]; we = np.take_along_axis(W, jo, 1); we /= np.maximum(we.sum(1, keepdims=True), 1e-9); mo = [(np.concatenate([x[0] for x in m]), np.concatenate([x[1] for x in m])) for m in M] if hm else None; hascol = any(p[7] is not None for p in L); pr = g.prim(P, N, T, mat, U, col=C if hascol else None, jo=jo, we=we, morphs=mo); me = g.mesh(L[0][0], [pr], list(mh.MORPHS) if hm else None); g.node('m_' + L[0][0], True, mesh=me, skin=0); tris += len(T)
        g.j['asset']['extras'] = {'name': s.name, 'height': float(s.V[s.b.used, 1].max()), 'hipY': float(s.J['hips'][1])}; g.save(f'{OUT}/{s.name}.glb'); print(s.name, 'tris', tris, 'h', round(float(s.V[s.b.used, 1].max()), 3), flush=True)
IRIS = {'green': ((.23, .30, .17), (.42, .34, .16)), 'brownlight': ((.33, .21, .10), (.46, .30, .13)), 'brown': ((.17, .095, .05), (.27, .15, .07)), 'lightblue': ((.30, .43, .54), (.50, .55, .52)), 'ice': ((.40, .52, .60), (.56, .60, .58)), 'blue': ((.20, .33, .47), (.40, .46, .44)), 'grey': ((.33, .37, .39), (.46, .45, .40))}
def eyefix(e, kind):
    """repaint the iris with layered fibres, collarette and limbal ring; shade the ball under the upper lid"""
    n = e.shape[0]; f = e.astype(np.float32) / 255; out = f.copy(); yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n * 700; a, b = [np.array(c, np.float32) for c in IRIS[kind]]; r_ = np.random.default_rng(5)
    for cx, cy in ((205., 491.), (495., 207.)):
        x, y = xx - cx, yy - cy; r = np.hypot(x, y) / 80; th = np.arctan2(y, x); m = r < 2.6; N = 512; ph = (th + np.pi) / (2 * np.pi) * N
        def fib(seed, sm_):
            v = np.random.default_rng(seed).random(N).astype(np.float32); v = np.convolve(np.tile(v, 3), np.ones(sm_) / sm_, 'same')[N:2 * N]; v = (v - v.min()) / (v.max() - v.min()); return np.interp(ph + 3 * np.sin(r * 9 + seed), np.arange(N), v, period=N)
        F = .5 * fib(1, 3) + .3 * fib(2, 7) + .2 * fib(3, 15); col = a[None, None] * (.45 + 1.05 * F)[..., None]; cr = np.exp(-((r - .46 - .05 * fib(4, 9)) / .13) ** 2)[..., None]; col = col * (1 - cr * .7) + b * (.55 + .9 * F)[..., None] * cr * .7; col = col * (1 - .72 * sm(.74, 1.0, r))[..., None]; col = col * (1 - .35 * sm(.52, .34, r))[..., None]; pu = sm(.345, .305, r)[..., None]; col = col * (1 - pu) + .006 * pu
        l = f.mean(2, keepdims=True); sc = (f * .5 + l * .5) * np.array([.93, .88, .84]); sc = sc * (1 - .30 * sm(1.0, 1.9, r))[..., None]; k = sm(1.05, .93, r)[..., None]; c = sc * (1 - k) + col * k; lid = 1 - .62 * sm(-.10, -1.05, y / 80) - .18 * sm(.75, 1.4, y / 80); c = c * lid[..., None]; out = np.where((m & (r < 2.55))[..., None], c, out)
    return (np.clip(out, 0, 1) * 255).astype(np.uint8)
def pr_t(pr): return mh.tri_quads(pr.f, pr.f)[0]
mh.quads2tri = G.quads2tri
from wardrobe import *
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for n in sys.argv[2:]: t = time.time(); G.clear(); build(Char, n, OUT); print(n, round(time.time() - t, 1), 's', flush=True)
