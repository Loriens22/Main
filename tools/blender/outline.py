"""glyph outline of a TrueType font as a shapely shape, one em = 1"""
import numpy as np
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon
def glyph_outline(F, ch):
    G = F.getGlyphSet(); U = F['head'].unitsPerEm; pen = DecomposingRecordingPen(G); G[F.getBestCmap()[ord(ch)]].draw(pen); C = []; cur = []
    for op, a in pen.value:
        if op == 'moveTo': cur = [np.array(a[0], float)]
        elif op == 'lineTo': cur.append(np.array(a[0], float))
        elif op == 'qCurveTo':
            pts = [np.array(q, float) for q in a]; p0 = cur[-1]
            for i in range(len(pts) - 1):
                c = pts[i]; e = pts[i + 1] if i == len(pts) - 2 else (pts[i] + pts[i + 1]) / 2
                for t in np.linspace(0, 1, 8)[1:]: cur.append((1 - t) ** 2 * p0 + 2 * t * (1 - t) * c + t * t * e)
                p0 = e
        elif op == 'curveTo':
            p0 = cur[-1]; b, c, e = [np.array(q, float) for q in a]
            for t in np.linspace(0, 1, 10)[1:]: cur.append((1 - t) ** 3 * p0 + 3 * t * (1 - t) ** 2 * b + 3 * t * t * (1 - t) * c + t ** 3 * e)
        elif op in ('closePath', 'endPath') and len(cur) > 2: C.append(np.array(cur) / U)
    P = None
    for c in sorted(C, key=lambda c: -abs(Polygon(c).area)): q = Polygon(c).buffer(0); P = q if P is None else P.symmetric_difference(q)
    return P
