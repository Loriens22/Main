"""python nav.py LEVEL(.col.bin/.json prefix) OUT.nav.bin [preview.png]  Bakes a two-layer walkable grid from the collision mesh."""
import sys, json, struct, numpy as np
from collections import deque
from scipy import ndimage as nd
B, OUT = sys.argv[1], sys.argv[2]; d = open(B + '.col.bin', 'rb').read(); nv, nt = struct.unpack('<II', d[:8]); P = np.frombuffer(d, '<f4', nv * 3, 8).reshape(-1, 3).astype(float); T = np.frombuffer(d, '<u4', nt * 3, 8 + nv * 12).reshape(-1, 3); J = json.load(open(B + '.json')); x0, x1, z0, z1 = J['bounds']; C = .2; H = .1; Y0 = -2.6; NY = 110
nx, nz = int((x1 - x0) / C), int((z1 - z0) / C); a, b, c = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]; n = np.cross(b - a, c - a); ar = np.linalg.norm(n, axis=1) + 1e-12; ny = n[:, 1] / ar; e = np.maximum.reduce([np.linalg.norm(b - a, axis=1), np.linalg.norm(c - b, axis=1), np.linalg.norm(a - c, axis=1)])
occ = np.zeros((nx, nz, NY), bool); FL = [dict() for _ in range(1)]; fl = np.full((nx, nz, NY), np.nan, np.float32); k = np.clip(np.ceil(e / .075).astype(int), 1, 900)
inb = (np.maximum.reduce([a[:, 0], b[:, 0], c[:, 0]]) > x0) & (np.minimum.reduce([a[:, 0], b[:, 0], c[:, 0]]) < x1) & (np.maximum.reduce([a[:, 2], b[:, 2], c[:, 2]]) > z0) & (np.minimum.reduce([a[:, 2], b[:, 2], c[:, 2]]) < z1)
for q in np.unique(k[inb]):
    ids = np.flatnonzero(inb & (k == q)); i, j = np.meshgrid(np.arange(q + 1), np.arange(q + 1), indexing='ij'); m = i + j <= q; u, v = i[m] / q, j[m] / q; step = max(1, int(3e6 // len(u)))
    for s in range(0, len(ids), step):
        I = ids[s:s + step]; p = a[I, None] * (1 - u - v)[None, :, None] + b[I, None] * u[None, :, None] + c[I, None] * v[None, :, None]; g = np.floor((p - [x0, Y0, z0]) / [C, H, C]).astype(int); ok = ((g >= 0) & (g < [nx, NY, nz])).all(-1); f = np.broadcast_to((np.abs(ny[I]) > .62)[:, None], ok.shape); y = p[..., 1]; g1 = g[ok]; occ[g1[:, 0], g1[:, 2], g1[:, 1]] = True; w = ok & f; g2, y2 = g[w], y[w]; o = np.argsort(y2); fl[g2[o, 0], g2[o, 2], g2[o, 1]] = y2[o]
cum = np.concatenate([np.zeros((nx, nz, 1), np.int32), np.cumsum(occ, 2)], 2); lo = np.minimum(np.arange(NY) + 4, NY); hi = np.minimum(np.arange(NY) + 17, NY); blk = (cum[:, :, hi] - cum[:, :, lo]) > 0; blk = nd.binary_dilation(blk, np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]])[:, :, None].astype(bool)); W = np.isfinite(fl) & ~blk
# keep the top sample when two adjacent height bins describe one surface
W[:, :, :-1] &= ~(W[:, :, 1:] & (np.nan_to_num(fl[:, :, 1:]) - np.nan_to_num(fl[:, :, :-1]) < .16)); seen = np.zeros_like(W); Q = deque()
def seed(m):
    x, y, z = m[:3]; i, j = int((x - x0) / C), int((z - z0) / C); best = None
    for di in range(-4, 5):
        for dj in range(-4, 5):
            u, v = i + di, j + dj
            if 0 <= u < nx and 0 <= v < nz:
                for q in np.flatnonzero(W[u, v]):
                    s = abs(fl[u, v, q] - y) + .3 * np.hypot(di, dj) * C
                    if abs(fl[u, v, q] - y) < .5 and (best is None or s < best[0]): best = (s, u, v, q)
    return best
s = seed(J['marks']['spawn']); assert s, 'spawn is not walkable'; Q.append(s[1:]); seen[s[1:]] = True; zs = [np.flatnonzero(W[i, j]) for i in range(nx) for j in range(nz)]
while Q:
    i, j, q = Q.popleft(); y = fl[i, j, q]
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        u, v = i + di, j + dj
        if 0 <= u < nx and 0 <= v < nz:
            for r in zs[u * nz + v]:
                if not seen[u, v, r] and abs(fl[u, v, r] - y) < .34: seen[u, v, r] = True; Q.append((u, v, r))
LAY = np.full((2, nx, nz), -32768, np.int16); idx = np.argwhere(seen); cnt = np.zeros((nx, nz), int); drop = 0
for i, j, q in idx:
    l = cnt[i, j]
    if l < 2: LAY[l, i, j] = int(round(float(fl[i, j, q]) * 1000)); cnt[i, j] += 1
    else: drop += 1
open(OUT, 'wb').write(struct.pack('<IIIfff', nx, nz, 2, x0, z0, C) + LAY.tobytes()); miss = [m for m, v in J['marks'].items() if len(v) == 4 and not isinstance(v[0], list) and x0 < v[0] < x1 and z0 < v[2] < z1 and not (lambda r: r and seen[r[1:]])(seed(v))]
print(B.split('/')[-1], nx, nz, 'walkable', int(seen.sum()), 'dropped', drop, 'KB', LAY.nbytes // 1024, 'marks off grid:', miss)
if len(sys.argv) > 3:
    from PIL import Image
    im = np.zeros((nz, nx, 3), np.uint8); im[..., 0] = np.where(LAY[0].T > -32768, 90 + np.clip(LAY[0].T / 40, -40, 120), 0); im[..., 1] = np.where(LAY[1].T > -32768, 220, im[..., 0]); im[..., 2] = im[..., 0]; Image.fromarray(im).resize((nx * 3, nz * 3), 0).save(sys.argv[3])
