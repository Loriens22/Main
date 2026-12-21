"""python build.py REF.glb OUTDIR [--sheet DIR] : writes anim.bin + anim.json"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from rt import *; from author import make; from clips import MOCAP, AUTH
J = refskel(sys.argv[1]); OUT = sys.argv[2]; SHEET = sys.argv[4] if len(sys.argv) > 4 else None; only = set(sys.argv[5:]); FPS = 30; rows = []; meta = {}; blob = b''; HIP = J['hips'][1]
def twist(q, a): d = (q[:, :3] * a).sum(1); t = np.concatenate([a[None] * d[:, None], q[:, 3:]], 1); return nrm(t)
for name, (c, a, b, o) in MOCAP.items():
    if only and name not in only: continue
    G, r = retarget(c, J, a * 4 if False else 0, None); L, r = local(G), r; e = len(r) if b is None else min(b, len(r)); L = {k: v[a:e] for k, v in L.items()}; r = r[a:e]; sp = 0
    if o.get('sm'): smooth(L, r, 2)
    L, r = level(L, r, J, ground=True); loop = False
    if 'cyc' in o: L, r, sp, err = cycle(L, r, *o['cyc']); loop = True; L, r = level(L, r, J)
    smooth(L, r, 1) if not loop else None; rows.append((name, L, r)); meta[name] = dict(loop=loop, speed=round(sp / HIP, 4))
for name, (d, k, o) in AUTH.items():
    if only and name not in only: continue
    L, r = make(J, d, k, **o); rows.append((name, L, r)); meta[name] = dict(loop=o['loop'], speed=0)
off = 0; parts = []
for name, L, r in rows:
    n = len(r); A = np.concatenate([np.round(np.clip(cont(L[b]), -1, 1) * 32767).astype(np.int16) for b in BONES], 1); R = np.round((r - [0, HIP, 0]) / HIP * 8192).clip(-32767, 32767).astype(np.int16); D = np.concatenate([R, np.zeros((n, 1), np.int16), A], 1)
    # delta along time per channel compresses far better under gzip/brotli
    X = np.diff(D, axis=0, prepend=np.zeros((1, D.shape[1]), np.int16)).astype(np.int16).T.copy(); parts.append(X.tobytes()); meta[name].update(n=n, off=off); off += X.nbytes
os.makedirs(OUT, exist_ok=True); open(f'{OUT}/anim.bin', 'wb').write(b''.join(parts)); json.dump(dict(fps=FPS, bones=BONES, hip=HIP, clips=meta), open(f'{OUT}/anim.json', 'w'), separators=(',', ':')); print(len(rows), 'clips', off // 1024, 'KB')
if SHEET:
    from strip import strip
    for i in range(0, len(rows), 16): strip(rows[i:i + 16], J, f'{SHEET}/clip_{i // 16}.jpg', cols=12)
