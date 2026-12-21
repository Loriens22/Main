"""python title.py FONT_CYR.ttf OUT.glb : festive 3D lettering, gold bevelled edge, ivory face, snow lying on every upward edge."""
import sys, numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely import affinity
from kit import *; from car import pbr
F = TTFont(sys.argv[1]); G = F.getGlyphSet(); CM = F.getBestCmap(); U = F['head'].unitsPerEm
def glyph(ch):
    pen = DecomposingRecordingPen(G); G[CM[ord(ch)]].draw(pen); C = []; cur = []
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
    return P, F['hmtx'][CM[ord(ch)]][0] / U
def line(t):
    x = 0; o = []
    for ch in t:
        if ch == ' ': x += .24; continue
        p, a = glyph(ch); o.append(affinity.translate(p, x, 0)); x += a
    q = unary_union(o); b = q.bounds; return affinity.translate(q, -(b[0] + b[2]) / 2, 0)
A = Asm(); A.mat('TGOLD', **pbr((1., .72, .30), .22, 1.)); A.mat('TFACE', **pbr((.93, .80, .62), .38, .0)); A.mat('TSNOW', **pbr((.93, .96, 1.), .72, 0.)); A.node('title'); np.random.seed(2)
for t, y, s in (('Леля Гоша и', .62, 1.12), ('пътешествието към перникУ', -.42, .86)):
    P = affinity.scale(line(t), s, s, origin=(0, 0)); P = affinity.translate(P, 0, y); P = P.buffer(.004).simplify(.0012)
    body = union([pZ(P.buffer(d, quad_segs=4), z0, z1) for d, z0, z1 in ((.020, -.13, .040), (.017, .038, .050), (.011, .048, .058), (.003, .056, .064))]); A.add('title', 'TGOLD', body, ang=40)
    face = P.buffer(-.012, quad_segs=4); A.add('title', 'TFACE', union([pZ(face, .05, .0665), pZ(face.buffer(-.004), .06, .070)]), ang=40)
    # snow: what the letter covers when lifted, minus the letter itself, rounded and sagging a little over the front
    O = P.buffer(.02); cap = affinity.translate(O.buffer(-.012), 0, .052).difference(O.buffer(-.006)); parts = [g for g in (cap.geoms if cap.geom_type == 'MultiPolygon' else [cap]) if g.area > .0009]; S = []
    for g in parts:
        g = g.buffer(-.004).buffer(.013, quad_segs=5)
        if g.is_empty: continue
        S += [pZ(g.buffer(d, quad_segs=4), a, b) for d, a, b in ((-.012, -.135, .084), (-.005, -.130, .078), (.0, -.122, .068))]
    A.add('title', 'TSNOW', union(S), ang=60)
print('tris', A.count()); A.save(sys.argv[2])
