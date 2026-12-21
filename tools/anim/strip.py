"""contact sheet of stick figures: strip(list of (name, L, root), J, out)"""
import numpy as np, cv2
from rt import *
LINKS = [('hips', 'spine'), ('spine', 'chest'), ('chest', 'chest2'), ('chest2', 'neck'), ('neck', 'head'), ('chest2', 'armL'), ('armL', 'foreL'), ('foreL', 'handL'), ('chest2', 'armR'), ('armR', 'foreR'), ('foreR', 'handR'), ('hips', 'thighL'), ('thighL', 'shinL'), ('shinL', 'footL'), ('footL', 'toeL'), ('hips', 'thighR'), ('thighR', 'shinR'), ('shinR', 'footR'), ('footR', 'toeR')]
def strip(rows, J, out, cols=15, cw=108, ch=128, yaw=-35, sc=54, labels=None):
    im = np.full((ch * len(rows), cw * cols + 90, 3), 245, np.uint8)
    for r, (name, L, root) in enumerate(rows):
        G, P = fk(L, root, J); n = len(root); cv2.putText(im, name, (3, r * ch + 20), 0, .42, (0, 0, 0), 1, cv2.LINE_AA); cv2.putText(im, f'{n}f', (3, r * ch + 38), 0, .4, (90, 90, 90), 1, cv2.LINE_AA)
        for c in range(cols):
            f = min(n - 1, int(c * n / cols)); q = ax(1, yaw); X = {b: qr(q, P[b][f] - [root[f, 0], 0, root[f, 2]]) for b in BONES}; X['top'] = X['head'] + qr(qm(q, G['head'][f]), np.array([0, .19, .03])); X['hl'] = X['handL'] + qr(qm(q, G['handL'][f]), (J['handL'] - J['foreL']) * .5); X['hr'] = X['handR'] + qr(qm(q, G['handR'][f]), (J['handR'] - J['foreR']) * .5); p = lambda b: (int(90 + c * cw + cw / 2 + X[b][0] * sc), int(r * ch + ch - 14 - X[b][1] * sc))
            cv2.line(im, (90 + c * cw + 6, r * ch + ch - 14), (90 + c * cw + cw - 6, r * ch + ch - 14), (200, 200, 200), 1)
            for a, b in LINKS + [('head', 'top'), ('handL', 'hl'), ('handR', 'hr')]: col = (200, 60, 30) if b[-1] in 'Ll' and b != 'hl' or b == 'hl' else (30, 60, 210) if b[-1] in 'Rr' else (40, 40, 40); cv2.line(im, p(a), p(b), col, 2, cv2.LINE_AA)
            cv2.circle(im, p('top'), 5, (60, 60, 60), 1, cv2.LINE_AA); cv2.putText(im, str(f), (92 + c * cw, r * ch + 11), 0, .33, (130, 130, 130), 1, cv2.LINE_AA)
    cv2.imwrite(out, im)
