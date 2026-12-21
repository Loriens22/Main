"""Hand-authored clips: sparse key channels + spline easing + two-bone IK on the reference skeleton."""
import numpy as np
from scipy.interpolate import PchipInterpolator, CubicSpline
from rt import *
DEF = dict(hp=(0, 0, 0), hr=(0, 0, 0), sp=(3, 0, 0), hd=(-3, 0, 0), lh=(.27, .82, .06), rh=(-.27, .82, .06), le=(.45, -.35, -1.), re=(-.45, -.35, -1.), lq=(0, 0, 0), rq=(0, 0, 0), lf=(0, 0, 0), rf=(0, 0, 0), la=(0, 0, 0), ra=(0, 0, 0), lk=0., rk=0., cl=0., cr=0.)
def ch(keys, d, T, loop, dur):
    if not keys: return np.repeat(np.atleast_1d(np.array(d, float))[None], len(T), 0)
    t = np.array([k[0] for k in keys], float); v = np.array([np.atleast_1d(np.array(k[1], float)) for k in keys])
    if len(t) == 1: return np.repeat(v, len(T), 0)
    if loop:
        if t[-1] < dur - 1e-6: t = np.r_[t, dur]; v = np.r_[v, v[:1]]
        else: v[-1] = v[0]
        if t[0] > 0: t = np.r_[t[-2] - dur, t]; v = np.r_[v[-2:-1], v]; t = np.r_[t, t[1] + dur]; v = np.r_[v, v[1:2]]; return PchipInterpolator(t, v)(T)
        return CubicSpline(t, v, bc_type='periodic')(T)
    return PchipInterpolator(t, v, extrapolate=False)(np.clip(T, t[0], t[-1]))
def ik(a, tgt, pole, d1, d2, L1, L2):
    """returns global rotations for upper/lower limb whose rest directions are d1,d2; pole = bend direction"""
    v = tgt - a; L = np.linalg.norm(v, axis=1, keepdims=True); u = v / (L + 1e-9); L = np.clip(L, abs(L1 - L2) + .01, (L1 + L2) * .999); p = pole - u * (pole * u).sum(1, keepdims=True); p /= np.linalg.norm(p, axis=1, keepdims=True) + 1e-9; ca = (L1 ** 2 + L ** 2 - L2 ** 2) / (2 * L1 * L); sa = np.sqrt(np.maximum(0, 1 - ca ** 2)); e = a + (u * ca + p * sa) * L1; w = a + u * L
    def frame(x, p_): x = x / np.linalg.norm(x, axis=1, keepdims=True); z = np.cross(x, p_); z /= np.linalg.norm(z, axis=1, keepdims=True) + 1e-9; y = np.cross(z, x); return np.stack([x, y, z], 2)
    return e, w, (e - a) / L1, (w - e) / L2, p
def m2q(M):
    q = np.empty((len(M), 4)); t = np.trace(M, axis1=1, axis2=2)
    for i, m in enumerate(M):
        if t[i] > 0: s = np.sqrt(t[i] + 1) * 2; q[i] = [(m[2, 1] - m[1, 2]) / s, (m[0, 2] - m[2, 0]) / s, (m[1, 0] - m[0, 1]) / s, .25 * s]
        else:
            k = int(np.argmax(np.diag(m))); a, b, c = k, (k + 1) % 3, (k + 2) % 3; s = np.sqrt(max(1e-12, m[a, a] - m[b, b] - m[c, c] + 1)) * 2; o = np.zeros(4); o[a] = .25 * s; o[b] = (m[a, b] + m[b, a]) / s; o[c] = (m[a, c] + m[c, a]) / s; o[3] = (m[c, b] - m[b, c]) / s; q[i] = o
    return nrm(q)
def aim(rest, restpole, d, pole):
    """global rotation taking the rest direction (and its bend plane) onto d with the given pole"""
    def fr(x, p): x = x / np.linalg.norm(x, axis=-1, keepdims=True); p = p - x * (p * x).sum(-1, keepdims=True); p = p / (np.linalg.norm(p, axis=-1, keepdims=True) + 1e-9); return np.stack([x, p, np.cross(x, p)], -1)
    A = fr(rest[None], restpole[None])[0]; B = fr(d, pole); return m2q(B @ A.T)
def make(J, dur, keys, loop=False, space='c', fps=30):
    n = max(2, int(round(dur * fps)) + (0 if loop else 1)); T = np.arange(n) / fps; g = lambda c: ch(keys.get(c), DEF[c], T, loop, dur); E = {c: g(c) for c in DEF}; Q = {}
    hipq = eul(*E['hr'].T); root = J['hips'] + E['hp']; s = E['sp'] / 3; Q['hips'] = hipq; q1 = eul(*s.T); Q['spine'] = qm(hipq, q1); Q['chest'] = qm(Q['spine'], q1); Q['chest2'] = qm(Q['chest'], q1); h = E['hd']; Q['neck'] = qm(Q['chest2'], eul(*(h * .4).T)); Q['head'] = qm(Q['neck'], eul(*(h * .6).T))
    P = {'hips': root}
    for a, b in (('spine', 'hips'), ('chest', 'spine'), ('chest2', 'chest')): P[a] = P[b] + qr(Q[b], np.broadcast_to(J[a] - J[b], root.shape))
    for S_, sg in (('L', 1), ('R', -1)):
        l = S_.lower(); c = E['c' + l][:, 0]; qc_ = qm(Q['chest2'], ax(2, c * sg)); Q['clav' + S_] = qc_; pc = P['chest2'] + qr(Q['chest2'], np.broadcast_to(J['clav' + S_] - J['chest2'], root.shape)); pa = pc + qr(qc_, np.broadcast_to(J['arm' + S_] - J['clav' + S_], root.shape)); tg = E[l + 'h']; pole = E[l + 'e']
        if space == 'c': tg = P['chest2'] + qr(Q['chest2'], tg - J['chest2']); pole = qr(Q['chest2'], pole)
        elif space == 'h': tg = P['hips'] + qr(Q['hips'], tg - J['hips'])
        d1 = J['fore' + S_] - J['arm' + S_]; d2 = J['hand' + S_] - J['fore' + S_]; L1, L2 = np.linalg.norm(d1), np.linalg.norm(d2); e, w, a1, a2, p = ik(pa, tg, pole, d1, d2, L1, L2); rp = np.array([0, 0, -1.]); Q['arm' + S_] = aim(d1, rp, a1, p); Q['fore' + S_] = aim(d2, rp, a2, p); x = E[l + 'q']; Q['hand' + S_] = qm(Q['fore' + S_], qm(ax(0, x[:, 0]), qm(ax(1, x[:, 1] * sg), ax(2, x[:, 2] * sg))))
        # twist about the forearm axis for x (pronation)
        d2n = d2 / np.linalg.norm(d2); hh = np.radians(x[:, 0]) / 2; tw = np.concatenate([d2n[None] * np.sin(hh)[:, None], np.cos(hh)[:, None]], 1); Q['hand' + S_] = qm(Q['fore' + S_], qm(tw, qm(ax(1, x[:, 1] * sg), ax(2, x[:, 2] * sg))))
        pt = root + qr(hipq, np.broadcast_to(J['thigh' + S_] - J['hips'], root.shape)); ft = J['foot' + S_] + E[l + 'f']; k = E[l + 'k'][:, 0]; fq = eul(*E[l + 'a'].T); kp = qr(eul(0 * k, k * sg + E[l + 'a'][:, 1] * .7, 0 * k), np.array([0, .0, 1.])); d1 = J['shin' + S_] - J['thigh' + S_]; d2 = J['foot' + S_] - J['shin' + S_]; e, w, a1, a2, p = ik(pt, ft, kp, d1, d2, np.linalg.norm(d1), np.linalg.norm(d2)); rp = np.array([0, 0, 1.]); Q['thigh' + S_] = aim(d1, rp, a1, p); Q['shin' + S_] = aim(d2, rp, a2, p); Q['foot' + S_] = fq; Q['toe' + S_] = qm(fq, ax(0, -np.maximum(E[l + 'a'][:, 0] - 8, 0) * .8))
    return local(Q), root
