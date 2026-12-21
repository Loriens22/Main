"""Mocap retargeting core: CMU bvh -> the shared 56-bone skeleton (identity rest rotations)."""
import numpy as np, subprocess, json, struct, os, functools
CMU = os.environ.get('CMU', '/home/user/una-dinosauria/cmu-mocap')
BONES = ['hips', 'spine', 'chest', 'chest2', 'neck', 'head', 'clavL', 'armL', 'foreL', 'handL', 'clavR', 'armR', 'foreR', 'handR', 'thighL', 'shinL', 'footL', 'toeL', 'thighR', 'shinR', 'footR', 'toeR']
PARENT = dict(hips=None, spine='hips', chest='spine', chest2='chest', neck='chest2', head='neck', clavL='chest2', armL='clavL', foreL='armL', handL='foreL', clavR='chest2', armR='clavR', foreR='armR', handR='foreR', thighL='hips', shinL='thighL', footL='shinL', toeL='footL', thighR='hips', shinR='thighR', footR='shinR', toeR='footR')
SRC = dict(hips='Hips', spine='LowerBack', chest='Spine', chest2='Spine1', neck='Neck1', head='Head', clavL='LeftShoulder', armL='LeftArm', foreL='LeftForeArm', handL='LeftHand', clavR='RightShoulder', armR='RightArm', foreR='RightForeArm', handR='RightHand', thighL='LeftUpLeg', shinL='LeftLeg', footL='LeftFoot', toeL='LeftToeBase', thighR='RightUpLeg', shinR='RightLeg', footR='RightFoot', toeR='RightToeBase')
# ---------------------------------------------------------------- quaternions (x,y,z,w)
def qm(a, b):
    ax, ay, az, aw = np.moveaxis(a, -1, 0); bx, by, bz, bw = np.moveaxis(b, -1, 0); return np.stack([aw * bx + ax * bw + ay * bz - az * by, aw * by - ax * bz + ay * bw + az * bx, aw * bz + ax * by - ay * bx + az * bw, aw * bw - ax * bx - ay * by - az * bz], -1)
def qc(a): return a * np.array([-1, -1, -1, 1.])
def qr(q, v): t = 2 * np.cross(q[..., :3], v); return v + q[..., 3:] * t + np.cross(q[..., :3], t)
def ax(a, deg): h = np.radians(np.asarray(deg, float)) / 2; o = np.zeros(h.shape + (4,)); o[..., a] = np.sin(h); o[..., 3] = np.cos(h); return o
def eul(x=0, y=0, z=0): return qm(ax(1, y), qm(ax(0, x), ax(2, z)))      # yaw * pitch * roll
def between(a, b):
    a = a / np.linalg.norm(a, axis=-1, keepdims=True); b = b / np.linalg.norm(b, axis=-1, keepdims=True); c = np.cross(a, b); w = 1 + (a * b).sum(-1, keepdims=True); q = np.concatenate([c, w], -1); return q / np.linalg.norm(q, axis=-1, keepdims=True)
def nrm(q): return q / np.linalg.norm(q, axis=-1, keepdims=True)
def cont(q):
    q = q.copy()
    for i in range(1, len(q)): s = np.sign((q[i] * q[i - 1]).sum(-1, keepdims=True)); s[s == 0] = 1; q[i] *= s
    return q
def slerp(a, b, t):
    d = (a * b).sum(-1, keepdims=True); b = np.where(d < 0, -b, b); d = np.clip(np.abs(d), 0, 1); th = np.arccos(d); s = np.sin(th); k = s < 1e-4; s = np.where(k, 1, s); return nrm(np.where(k, a * (1 - t) + b * t, a * np.sin((1 - t) * th) / s + b * np.sin(t * th) / s))
# ---------------------------------------------------------------- skeleton of the reference character
def refskel(glb):
    d = open(glb, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + n]); N = j['nodes']; par = {c: i for i, x in enumerate(N) for c in x.get('children', [])}; P = {}
    def w(i): return np.array(N[i].get('translation', [0, 0, 0]), float) + (w(par[i]) if i in par else 0)
    for i, x in enumerate(N): P[x['name']] = w(i)
    return P
@functools.lru_cache(None)
def bvh(clip):
    s = clip.split('_')[0]; t = subprocess.run(['git', '-C', CMU, 'show', f'HEAD:data/{int(s):03d}/{clip}.bvh'], capture_output=True).stdout.decode(); L = t.split('\n'); st = []; J = []; i = 0
    while 'MOTION' not in L[i]:
        a = L[i].split()
        if a and a[0] in ('ROOT', 'JOINT'): J.append([a[1], st[-1] if st else None, None]); st.append(a[1])
        elif a and a[0] == 'End': st.append('End')
        elif a and a[0] == 'OFFSET' and st[-1] != 'End': J[[x[0] for x in J].index(st[-1])][2] = np.array([float(x) for x in a[1:]])
        elif a and a[0] == '}': st.pop()
        i += 1
    dt = float(L[i + 2].split()[2]); D = np.array([[float(x) for x in l.split()] for l in L[i + 3:] if l.strip()]); G = {}; O = {n: o for n, p, o in J}; k = 3
    for n, p, o in J: z, y, x = D[:, k:k + 3].T; k += 3; q = qm(ax(2, z), qm(ax(1, y), ax(0, x))); G[n] = q if p is None else qm(G[p], q)
    return G, D[:, :3], O, dt
def retarget(clip, J, f0=0, f1=None, fps=30):
    G, R, O, dt = bvh(clip); n = len(R); f1 = n if f1 is None else min(n, f1); step = 1 / (fps * dt); idx = np.arange(f0, f1 - 1, step); a = np.floor(idx).astype(int); u = (idx - a)[:, None]
    pick = lambda q: slerp(q[a], q[np.minimum(a + 1, n - 1)], u); leg = sum(np.linalg.norm(O[x]) for x in ('LeftLeg', 'LeftFoot')); my = np.linalg.norm(J['shinL'] - J['thighL']) + np.linalg.norm(J['footL'] - J['shinL']); sc = my / leg; Q = {}
    ch = dict(armL='foreL', foreL='handL', armR='foreR', foreR='handR', thighL='shinL', shinL='footL', thighR='shinR', shinR='footR')
    for b in BONES:
        if b in ch: Q[b] = between(J[ch[b]] - J[b], O[SRC[ch[b]]])
        elif b[:4] == 'hand': Q[b] = Q['fore' + b[-1]]
        elif b[:4] == 'clav': Q[b] = ax(2, 7. if b[-1] == 'L' else -7.)
        else: Q[b] = np.array([0, 0, 0, 1.])
    Gt = {b: qm(pick(G[SRC[b]]), Q[b]) for b in BONES}; root = (R[a] * (1 - u) + R[np.minimum(a + 1, n - 1)] * u) * sc
    # bvh hips -> thigh joint drop differs from ours: put the feet on the floor instead
    return Gt, root
def local(Gt): return {b: Gt[b] if PARENT[b] is None else qm(qc(Gt[PARENT[b]]), Gt[b]) for b in BONES}
def fk(L, root, J):
    G = {}; P = {}
    for b in BONES:
        p = PARENT[b]
        if p is None: G[b] = L[b]; P[b] = root.copy()
        else: G[b] = qm(G[p], L[b]); P[b] = P[p] + qr(G[p], np.broadcast_to(J[b] - J[p], root.shape))
    return G, P
def heading(q): f = qr(q, np.array([0, 0, 1.])); return np.degrees(np.arctan2(f[..., 0], f[..., 2]))
def level(L, root, J, face=None, ground=True):
    """turn to face +Z, start at the origin, feet on the floor"""
    h = heading(L['hips']); h0 = np.degrees(np.arctan2(np.mean(np.sin(np.radians(h))), np.mean(np.cos(np.radians(h))))) if face is None else face; q = ax(1, -h0); L = dict(L); L['hips'] = qm(np.broadcast_to(q, L['hips'].shape), L['hips']); root = qr(np.broadcast_to(q, L['hips'].shape), root); root = root - [root[0, 0], 0, root[0, 2]]
    G, P = fk(L, root, J); lo = np.minimum(np.minimum(P['toeL'][:, 1], P['toeR'][:, 1]) - J['toeL'][1], np.minimum(P['footL'][:, 1], P['footR'][:, 1]) - J['footL'][1])
    if ground: root[:, 1] -= np.percentile(lo, 12)
    return L, root
def smooth(L, root, k=1):
    w = np.array([1, 2, 1.]) / 4
    for _ in range(k):
        for b in L: q = cont(L[b]); p = np.concatenate([q[:1], q, q[-1:]]); L[b] = nrm(p[:-2] * w[0] + p[1:-1] * w[1] + p[2:] * w[2])
    return L, root
def cycle(L, root, lo, hi, fps=30, s0=0.05, s1=.7, blend=.18, trim=None):
    """best loop: search start/length with the smallest pose + velocity mismatch, crossfade the end"""
    X = np.concatenate([cont(L[b]) * (1.6 if b[:5] in ('thigh', 'shinL', 'shinR') else 1) for b in BONES], 1); X = np.concatenate([X, root[:, 1:2] * 4], 1); V = np.gradient(X, axis=0) * 5; n = len(X); best = (1e9,)
    for a in range(int(n * s0), int(n * s1), 2):
        for m in range(int(lo * fps), min(int(hi * fps), n - a - 2)):
            b = a + m; e = ((X[a] - X[b]) ** 2).sum() + ((V[a] - V[b]) ** 2).sum()
            if e < best[0]: best = (e, a, m)
    e, a, m = best; k = max(3, int(m * blend)); O = {}; w = np.zeros(m); w[-k:] = np.linspace(0, 1, k + 1)[1:] ; w = w * w * (3 - 2 * w)
    k0 = min(k, a)
    for b in BONES:
        q = L[b][a:a + m].copy(); w2 = w[:, None]; j = np.arange(m) - m + a; j = np.maximum(j, 0); O[b] = slerp(q, L[b][j], w2)
    r = root[a:a + m].copy(); v = (root[a + m] - root[a]) / m; r = r - np.outer(np.arange(m), v * [1, 0, 1]); r[:, [0, 2]] -= r[:, [0, 2]].mean(0); j = np.maximum(np.arange(m) - m + a, 0); rj = root[j] - np.outer(np.arange(m) - m, v * [1, 0, 1]); rj = rj - rj[-1] + root[a] * [1, 1, 1] - 0; dy = root[j, 1]; r[:, 1] = r[:, 1] * (1 - w) + dy * w
    r[:, 0] = r[:, 0] * (1 - w) + r[0, 0] * w; r[:, 2] = r[:, 2] * (1 - w) + r[0, 2] * w
    return O, r, float(np.hypot(v[0], v[2]) * fps), e
def rot(d, L, root): q = np.broadcast_to(ax(1, d), L['hips'].shape); L = dict(L); L['hips'] = qm(q, L['hips']); return L, qr(q, root)
def mirror(L, root):
    M = {}; sw = lambda b: b[:-1] + ('R' if b[-1] == 'L' else 'L') if b[-1] in 'LR' else b
    for b in BONES: M[sw(b)] = L[b] * [1, -1, -1, 1]
    return M, root * [-1, 1, 1]
