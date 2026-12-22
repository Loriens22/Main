"""python gfont.py LOBSTER_CYR.ttf OUT.woff2 : the script capital G of the display font reads as T, so the game carries its own G.
   The left swash is cut along the stem. One-letter font under its own name (the original name is reserved by the OFL)."""
import sys, numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union
def clear_g(P):
    """P: shapely outline of the original letter, y up, any scale"""
    x0, y0, x1, y1 = P.bounds; h = y1 - y0; foot = P.intersection(Polygon([(x0, y0), (x1, y0), (x1, y0 + .05 * h), (x0, y0 + .05 * h)])).bounds[0]
    row = lambda y: P.intersection(Polygon([(x0, y - .004 * h), (x1, y - .004 * h), (x1, y + .004 * h), (x0, y + .004 * h)])); a = row(y0 + .30 * h).bounds[0]; k = (a - row(y0 + .06 * h).bounds[0]) / (.24 * h)
    L = lambda y: a + k * (y - (y0 + .30 * h)); q = P.intersection(Polygon([(L(y0 - h), y0 - h), (x1 + h, y0 - h), (x1 + h, y1 + h), (L(y1 + h), y1 + h)])); top = Polygon([(L(y0 + .80 * h), y0 + .80 * h), (L(y0 + .985 * h), y0 + .985 * h), (L(y1) + .30 * h, y0 + .985 * h), (L(y1) + .30 * h, y0 + .86 * h)])
    q = unary_union([q, top]).buffer(.09 * h, quad_segs=24).buffer(-.09 * h, quad_segs=24); r = .035 * h; return q.buffer(-r).buffer(r * 1.0).union(q.buffer(-r * .2).buffer(r * .2)).simplify(.0008 * h)
if __name__ == '__main__':
    from fontTools.ttLib import TTFont
    from fontTools.pens.ttGlyphPen import TTGlyphPen
    from fontTools import subset
    src, out = sys.argv[1:3]; sys.argv = ['x', src, '-']; F = TTFont(src); U = F['head'].unitsPerEm
    from outline import glyph_outline
    P = clear_g(glyph_outline(F, 'Г')); s = subset.Subsetter(subset.Options(layout_features=[], name_IDs=['*'], notdef_outline=True, hinting=False)); s.populate(unicodes=[0x413]); s.subset(F); n = F.getBestCmap()[0x413]; x0 = P.bounds[0]; adv, lsb = F['hmtx'][n]; shift = lsb / U - x0
    pen = TTGlyphPen(None); G = P if P.geom_type == 'Polygon' else max(P.geoms, key=lambda g: g.area)
    for ring, cw in [(G.exterior, True)] + [(i, False) for i in G.interiors]:
        c = np.array(ring.coords)[:-1]; ccw = Polygon(c).exterior.is_ccw; c = c[::-1] if ccw == cw else c; c = np.round((c + [shift * .4, 0]) * U).astype(int); pen.moveTo(tuple(map(int, c[0]))); [pen.lineTo(tuple(map(int, q))) for q in c[1:]]; pen.closePath()
    F['glyf'][n] = pen.glyph(); F['hmtx'][n] = (int(adv - (P.bounds[0] - lsb / U) * U * .6), int(round((x0 + shift * .4) * U)))
    for r in F['name'].names:
        if r.nameID in (1, 3, 4, 6, 16): r.string = 'LGTitle'
    F.flavor = 'woff2'; F.save(out); print(out, F['hmtx'][n])
