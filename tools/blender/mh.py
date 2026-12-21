"""MakeHuman (CC0) core in numpy: base mesh + targets + proxies + collapsed game rig + baked facial morphs.
Everything is in metres, Y-up, facing +Z (same as the runtime)."""
import os, json, numpy as np
MH = os.environ.get('MH_DATA', '/home/user/makehumancommunity/makehuman/makehuman/data/')
MA = os.environ.get('MH_ASSETS', '/tmp/claude-0/s/948416265220/scratchpad/mhassets/base/')
_c = {}
def load_obj(p):
    if p in _c: return _c[p]
    v, vt, f, ft, g, cur = [], [], [], [], [], ''
    for l in open(p):
        s = l.split()
        if not s: continue
        if s[0] == 'v': v.append([float(x) for x in s[1:4]])
        elif s[0] == 'vt': vt.append([float(x) for x in s[1:3]])
        elif s[0] == 'g': cur = s[1] if len(s) > 1 else ''
        elif s[0] == 'f':
            a = [q.split('/') for q in s[1:]]; i = [int(q[0]) - 1 for q in a]; t = [int(q[1]) - 1 if len(q) > 1 and q[1] else 0 for q in a]
            if len(i) == 3: i.append(i[2]); t.append(t[2])
            f.append(i[:4]); ft.append(t[:4]); g.append(cur)
    _c[p] = (np.array(v), np.array(vt) if vt else np.zeros((1, 2)), np.array(f), np.array(ft), np.array(g)); return _c[p]
def load_target(rel):
    p = MH + 'targets/' + rel + '.target'
    if p not in _c:
        a = [l.split() for l in open(p) if l.strip() and l[0] != '#']; _c[p] = (np.array([int(x[0]) for x in a], int), np.array([[float(y) for y in x[1:4]] for x in a]).reshape(-1, 3))
    return _c[p]
def tri(x): hi = max(0, x * 2 - 1); lo = max(0, 1 - x * 2); return {'max': hi, 'min': lo, 'average': 1 - hi - lo}
def shape(gender=1., age=.5, muscle=.5, weight=.5, height=.5, prop=.5, detail={}):
    """returns full base vertex array (dm units, incl. helpers)"""
    v = load_obj(MH + '3dobjs/base.obj')[0].copy(); old = max(0, (age - .5) * 2); child = max(0, (.5 - age) / .3125) if age < .5 else 0
    ag = {'old': old, 'young': 1 - old - child, 'child': child}
    def add(rel, w):
        if abs(w) < 1e-4: return
        i, d = load_target(rel); v[i] += d * w
    for gn, gw in (('male', gender), ('female', 1 - gender)):
        for an, aw in ag.items():
            if gw * aw < 1e-4: continue
            add(f'macrodetails/caucasian-{gn}-{an}', gw * aw)
            for mn, mw in tri(muscle).items():
                for wn, ww in tri(weight).items():
                    w = gw * aw * mw * ww
                    if w < 1e-4: continue
                    add(f'macrodetails/universal-{gn}-{an}-{mn}muscle-{wn}weight', w); t = tri(height)
                    for hn in ('max', 'min'): add(f'macrodetails/height/{gn}-{an}-{mn}muscle-{wn}weight-{hn}height', w * t[hn])
                    t = tri(prop)
                    for hn, k in (('ideal', 'max'), ('uncommon', 'min')): add(f'macrodetails/proportions/{gn}-{an}-{mn}muscle-{wn}weight-{hn}proportions', w * t[k])
    for k, w in detail.items(): add(k, w)
    return v
# ------------------------------------------------------------ proxies (.mhclo)
class Proxy:
    def __init__(s, path):
        s.dir = os.path.dirname(path); s.scale = {}; s.delete = []; R = []; mode = None; s.mat = None
        for l in open(path):
            a = l.split()
            if not a or a[0][0] == '#': continue
            if a[0] in ('x_scale', 'y_scale', 'z_scale'): s.scale['xyz'.index(a[0][0])] = (int(a[1]), int(a[2]), float(a[3]))
            elif a[0] == 'obj_file': s.obj = os.path.join(s.dir, a[1])
            elif a[0] == 'material': s.mat = os.path.join(s.dir, a[1])
            elif a[0] == 'verts': mode = 'v'
            elif a[0] == 'delete_verts': mode = 'd'
            elif a[0][0].isalpha(): mode = 'v' if mode == 'v' and not R else None
            elif mode == 'v':
                if len(a) == 1: R.append([int(a[0])] * 3 + [1, 0, 0, 0, 0, 0])
                else: R.append([int(x) for x in a[:3]] + [float(x) for x in a[3:9]] + [0] * (9 - len(a)))
            elif mode == 'd':
                j = 0
                while j < len(a):
                    if j + 2 < len(a) and a[j + 1] == '-': s.delete += range(int(a[j]), int(a[j + 2]) + 1); j += 3
                    else: s.delete.append(int(a[j])); j += 1
        R = np.array(R); s.i = R[:, :3].astype(int); s.w = R[:, 3:6]; s.d = R[:, 6:9]; s.v0, s.vt, s.f, s.ft, _ = load_obj(s.obj)
    def fit(s, V):
        sc = np.ones(3)
        for ax, (a, b, den) in s.scale.items(): sc[ax] = abs(V[a, ax] - V[b, ax]) / den
        return (V[s.i] * s.w[..., None]).sum(1) + s.d * sc
    def carry(s, A):  # carry per-vertex data (weights / morph deltas) from the base mesh
        return (A[s.i] * s.w[..., None]).sum(1)
# ------------------------------------------------------------ rig
_sk = json.load(open(MH + 'rigs/default.mhskel')); _wt = json.load(open(MH + 'rigs/default_weights.mhw'))['weights']; ORIG = list(_sk['bones'])
def jpos(V, j): return V[_sk['joints'][j]].mean(0)
def ohead(V, b): return jpos(V, _sk['bones'][b]['head'])
BONES = [('hips', None, 'spine05')] + [('spine', 'hips', 'spine04'), ('chest', 'spine', 'spine03'), ('chest2', 'chest', 'spine02'), ('neck', 'chest2', 'neck01'), ('head', 'neck', 'head')]
for S_ in 'LR':
    BONES += [('eye' + S_, 'head', 'eye.' + S_), ('clav' + S_, 'chest2', 'clavicle.' + S_), ('arm' + S_, 'clav' + S_, 'upperarm01.' + S_), ('fore' + S_, 'arm' + S_, 'lowerarm01.' + S_), ('ftw' + S_, 'fore' + S_, 'lowerarm02.' + S_), ('hand' + S_, 'fore' + S_, 'wrist.' + S_)]
    for q in range(1, 6):
        for k in range(1, 4): BONES.append((f'f{q}{k}{S_}', ('hand' + S_) if k == 1 else f'f{q}{k-1}{S_}', f'finger{q}-{k}.{S_}'))
    BONES += [('thigh' + S_, 'hips', 'upperleg01.' + S_), ('shin' + S_, 'thigh' + S_, 'lowerleg01.' + S_), ('foot' + S_, 'shin' + S_, 'foot.' + S_), ('toe' + S_, 'foot' + S_, 'toe2-1.' + S_)]
NAMES = [b[0] for b in BONES]; PAR = [NAMES.index(b[1]) if b[1] else -1 for b in BONES]
def _collapse(o):
    b, s = o.split('.')[0], o[-1]
    d = {'root': 'hips', 'pelvis': 'hips', 'spine05': 'hips', 'spine04': 'spine', 'spine03': 'chest', 'spine02': 'chest2', 'spine01': 'chest2', 'breast': 'chest2', 'neck01': 'neck', 'neck02': 'neck', 'neck03': 'neck'}
    if b in d: return d[b]
    e = {'clavicle': 'clav', 'shoulder01': 'clav', 'upperarm01': 'arm', 'upperarm02': 'arm', 'lowerarm01': 'fore', 'lowerarm02': 'ftw', 'wrist': 'hand', 'eye': 'eye', 'upperleg01': 'thigh', 'upperleg02': 'thigh', 'lowerleg01': 'shin', 'lowerleg02': 'shin', 'foot': 'foot'}
    if b in e: return e[b] + s
    if b.startswith('metacarpal'): return 'hand' + s
    if b.startswith('finger'): return f'f{b[6]}{b[8]}{s}'
    if b.startswith('toe'): return 'toe' + s
    return 'head'
NB = 19158
W = np.zeros((NB, len(NAMES)))
for o, l in _wt.items():
    if l: a = np.array(l); W[a[:, 0].astype(int), NAMES.index(_collapse(o))] += a[:, 1]
W /= np.maximum(W.sum(1, keepdims=True), 1e-9)
def joints(V): return np.array([ohead(V, b[2]) for b in BONES])
# ------------------------------------------------------------ facial pose units -> vertex deltas
def _bvh(p):
    L = open(p).read().split('\n'); names, off, par, ch, st = [], [], [], [], []; k = 0
    while not L[k].startswith('MOTION'):
        a = L[k].split()
        if a and a[0] in ('ROOT', 'JOINT'): names.append(a[1]); par.append(st[-1] if st else -1); cur = len(names) - 1
        elif a and a[0] == 'End': cur = -2
        elif a and a[0] == '{': st.append(cur)
        elif a and a[0] == '}': st.pop()
        elif a and a[0] == 'OFFSET' and st[-1] >= 0: off.append([float(x) for x in a[1:]])
        elif a and a[0] == 'CHANNELS': ch.append((st[-1], a[2:]))
        k += 1
    n = int(L[k + 1].split()[1]); dt = float(L[k + 2].split()[-1]); M = np.array([[float(x) for x in l.split()] for l in L[k + 3:k + 3 + n]]); return names, np.array(off), par, ch, M, dt
def rot(ax, deg):
    r = np.radians(deg); c, s = np.cos(r), np.sin(r); o, i = np.zeros_like(c), np.ones_like(c)
    m = {'X': [i, o, o, o, c, -s, o, s, c], 'Y': [c, o, s, o, i, o, -s, o, c], 'Z': [c, -s, o, s, c, o, o, o, i]}[ax]; return np.stack(m, -1).reshape(np.shape(c) + (3, 3))
def bvh_local(p):
    names, off, par, ch, M, dt = _bvh(p); F = len(M); R = np.tile(np.eye(3), (F, len(names), 1, 1)); T = np.zeros((F, len(names), 3)); c = 0
    for j, cs in ch:
        for q in cs:
            if q.endswith('rotation'): R[:, j] = R[:, j] @ rot(q[0], M[:, c])
            else: T[:, j, 'XYZ'.index(q[0])] = M[:, c]
            c += 1
    return names, off, par, R, T, dt
_fn, _, _, _fR, _, _ = bvh_local(MH + 'poseunits/face-poseunits.bvh'); FU = json.load(open(MH + 'poseunits/face-poseunits.json'))['framemapping']
_ow = np.zeros((NB, len(ORIG)))
for o, l in _wt.items():
    if l: a = np.array(l); _ow[a[:, 0].astype(int), ORIG.index(o)] = a[:, 1]
_ow /= np.maximum(_ow.sum(1, keepdims=True), 1e-9)
def face_delta(V, mix):
    """vertex displacement for {unit: weight}; rotations are scaled through axis-angle and composed"""
    from scipy.spatial.transform import Rotation as Ro
    H = np.array([ohead(V, b) for b in ORIG]); G = {}
    def gl(b):
        if b in G: return G[b]
        i = ORIG.index(b); p = _sk['bones'][b]['parent']; R = np.eye(3)
        if b in _fn:
            j = _fn.index(b)
            for u, w in mix.items(): R = R @ Ro.from_rotvec(Ro.from_matrix(_fR[FU.index(u), j]).as_rotvec() * w).as_matrix()
        if p is None: g = (R, H[i] - R @ H[i])
        else:
            pr, pt = gl(p); Rg = pr @ R; pos = pr @ H[i] + pt; g = (Rg, pos - Rg @ H[i])
        G[b] = g; return g
    out = np.zeros_like(V)
    for i, b in enumerate(ORIG):
        w = _ow[:, i]
        if w.max() <= 0: continue
        R, t = gl(b)
        if np.allclose(R, np.eye(3)) and np.allclose(t, 0): continue
        out += w[:, None] * (V @ R.T + t - V)
    return out
MORPHS = {  # runtime name -> pose unit mix
 'jaw': {'JawDrop': 1.}, 'ee': {'MouthLeftPullSide': .9, 'MouthRightPullSide': .9, 'JawDrop': .18, 'lowerLipDown': .4}, 'oo': {'LipsKiss': 1., 'JawDrop': .22}, 'mbp': {'lowerLipUp': .55, 'UpperLipBackward': .3, 'lowerLipBackward': .3},
 'fv': {'lowerLipUp': .5, 'lowerLipBackward': .8, 'UpperLipUp': .4}, 'smile': {'MouthLeftPullUp': 1., 'MouthRightPullUp': 1., 'LeftCheekUp': .7, 'RightCheekUp': .7, 'LeftLowerLidUp': .35, 'RightLowerLidUp': .35},
 'frown': {'MouthLeftPullDown': 1., 'MouthRightPullDown': 1., 'lowerLipUp': .35}, 'smirk': {'MouthLeftPullUp': 1., 'LeftCheekUp': .6, 'MouthMoveLeft': .4}, 'sneer': {'NoseWrinkler': 1., 'UpperLipUp': .8, 'NasolabialDeepener': .7},
 'puff': {'CheeksPump': 1., 'lowerLipUp': .3}, 'browDown': {'LeftBrowDown': 1., 'RightBrowDown': 1.}, 'browUp': {'LeftOuterBrowUp': 1., 'RightOuterBrowUp': 1., 'LeftInnerBrowUp': .8, 'RightInnerBrowUp': .8}, 'browSad': {'LeftInnerBrowUp': 1., 'RightInnerBrowUp': 1.},
 'blinkL': {'LeftUpperLidClosed': 1.}, 'blinkR': {'RightUpperLidClosed': 1.}, 'wide': {'LeftUpperLidOpen': 1., 'RightUpperLidOpen': 1.}, 'squint': {'LeftLowerLidUp': 1., 'RightLowerLidUp': 1., 'LeftUpperLidClosed': .25, 'RightUpperLidClosed': .25}, 'scream': {'JawDropStretched': 1., 'UpperLipUp': .5}}
def mouth_shapes(V, D, face_delta):
    """Replace the pose-unit corner motions by smooth, closed-lip smile / frown / smirk fields around the lip line."""
    side = face_delta(V, {'MouthLeftPullSide': 1.}); n = np.linalg.norm(side, axis=1); n = n * (V[:, 0] > .012); cl = V[np.argmax(n)].copy(); k = np.linalg.norm(D['oo'], axis=1); i = np.argmax(k); k = k * (V[:, 2] > V[i, 2] - .03); mc = (V * k[:, None]).sum(0) / k.sum(); w = float(np.clip(cl[0], .020, .032)); sc = w / .026
    u = V[:, 0] / w; au = np.abs(u); yl = mc[1] + (cl[1] - mc[1]) * np.minimum(au, 1.2) ** 2 * .8; dy = V[:, 1] - yl; f = np.exp(-np.where(dy > 0, dy / (.024 * sc), dy / (.017 * sc)) ** 2); g = np.where(au < 1, au ** 1.7, np.exp(-((au - 1) / .55) ** 2)); front = 1 / (1 + np.exp(-(V[:, 2] - (cl[2] - .030)) / .004)); a = (f * g * front)[:, None]; sg = np.sign(V[:, 0])
    base = lambda **m: face_delta(V, m)
    up = np.stack([sg * .0052, np.full(len(V), .0088), np.full(len(V), -.0030)], 1) * sc; mid = (np.exp(-(au / .75) ** 2) * f * front)[:, None] * np.array([0, .0010, -.0012]) * sc
    D['smile'] = a * up + mid + base(LeftCheekUp=.75, RightCheekUp=.75, LeftLowerLidUp=.35, RightLowerLidUp=.35, NasolabialDeepener=.35)
    D['frown'] = a * np.stack([sg * .0010, np.full(len(V), -.0072), np.full(len(V), -.0004)], 1) * sc + base(lowerLipUp=.30)
    L = 1 / (1 + np.exp(-V[:, 0] / .004)); D['smirk'] = (a * up * 1.05) * L[:, None] + base(LeftCheekUp=.6, LeftLowerLidUp=.4)
    return D
def tri_quads(f, ft):
    a = np.concatenate([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); b = np.concatenate([ft[:, [0, 1, 2]], ft[:, [0, 2, 3]]]); ok = (a[:, 0] != a[:, 1]) & (a[:, 1] != a[:, 2]) & (a[:, 0] != a[:, 2]); return a[ok], b[ok]
