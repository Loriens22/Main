"""The four worlds of the Asterion binary seen from space (Part 11: far more detailed and realistic), made in Blender:
each world is a procedural shader-node material (blender/lib/nodes.py) evaluated on the unit sphere and baked by
Cycles into equirectangular maps (u = lon / 360 + 0.5, row 0 at the north pole), then packed for the engine:

  planet_<id>_albedo[_hi].webp   RGBA: surface colour, A = glossiness (seas, brines, salt and ice mirrors)
  planet_<id>_normal[_hi].webp   tangent-space relief from the baked height (x east, y north)
  planet_<id>_clouds[_hi].webp   RGBA: cloud / haze deck colour, A = cover
  (_hi: 4096 x 2048, loaded by the engine for close views; the plain maps are 2048 x 1024)

The look of each world is the one established in Part 2 (IMAGE 09 Lyravia, IMAGE 23 Cindervale, IMAGE 25 Verdantis,
Nivalith original) and every named place stays where the surfaces, the landing sites and the codex put it (SITES,
Redglass Basin, the Rift of Mirrors, the Amethyst Scar, Lyravia's octagonal polar vortex); what is new is the
structure: vortices that roll up the band edges and spin the storms (Voronoi cells turning space round their
centres), marbled flow lines, cyclones and frontal arcs, coastlines and shelves, drainage, volcanic shields and
lava fields, glacier flow and crevasse fields, fracture networks.

Usage: python3 blender/assets/asterion_maps.py [lyravia cindervale verdantis nivalith] [--res 4096] [--preview]
"""
import math
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "textures"))
import bpy  # noqa: E402
import numpy as np  # noqa: E402
from PIL import Image  # noqa: E402
from bl import reset, ROOT  # noqa: E402
from nodes import NB, bake_setup, bake_equirect  # noqa: E402

OUT = os.environ.get("AST_OUT") or os.path.join(ROOT, "public", "assets", "textures")   # (AST_OUT: a scratch folder for trials)
PREV = os.path.join(ROOT, "blender", "previews")
D2R = math.pi / 180.0

# landing sites (lon east, lat) shared with tools/textures/asterion.py and src/space/Asterion.ts
SITES = {
    "lyravia": [(38.0, 14.0), (47.0, 9.0), (25.0, 22.0)],
    "cindervale": [(-62.0, -8.0), (-52.0, -14.0)],
    "verdantis": [(118.0, 6.0), (126.0, 12.0)],
    "nivalith": [(-150.0, 38.0), (-140.0, 64.0)],
}


# ===================================================================================================== helpers
def latdeg(nb, lat):
    return lat * (180.0 / math.pi)


def wrap_lon(nb, lon, lon0_deg):
    """lon - lon0 wrapped to (-pi, pi]"""
    return nb.mod(lon - lon0_deg * D2R + math.pi, 2 * math.pi) - math.pi


def clearing(nb, P, sites, r, soft=0.6):
    m = None
    for lo, la in sites:
        v = nb.smooth(r * (1 + soft), r * (1 - soft), nb.ang(P, lo, la))
        m = v if m is None else nb.max(m, v)
    return m


def polygon_rings(nb, lat, lon, sign, sides, twist, rot, wob, rings, scale=1.0, soft=0.8):
    """A polygonal polar vortex: concentric rings (outer radius in degrees from the pole, colour) of a `sides`-gon
    whose corners turn with radius. Returns (colour, weight, radius)."""
    rr0 = (90.0 - latdeg(nb, lat) * sign) * scale
    phi = lon + rot + rr0 * twist
    seg = 2 * math.pi / sides
    poly = rr0 * nb.cos(nb.mod(phi, seg) - seg / 2) * (1.0 / math.cos(seg / 2))    # straight sides, corners at rr0
    rr = poly + wob * nb.smooth(0.0, 4.0, rr0)
    stops = []
    prev = 0.0
    for r1, c in rings:
        stops.append(((prev + soft) / 25.0, c))
        stops.append(((r1 - soft) / 25.0, c))
        prev = r1
    stops.append(((prev + soft) / 25.0, rings[-1][1]))
    col = nb.ramp(rr * (1 / 25.0), [(max(0.0, min(1.0, p)), c) for p, c in stops])
    w = nb.smooth(rings[-1][0] + 1.5, rings[-1][0] - 1.0, rr)
    return col, w, rr


# ===================================================================================================== Lyravia
def lyravia(nb, P, lon, lat):
    """IMAGE 09: pastel bands (cyan, teal, mint, lilac, magenta) painted in fine marbled flow lines, rolled into
    eddies at their edges; an octagonal north polar vortex of concentric rings; pale storms; a high photochemical
    deck that thins to a veil over the landing country. Under it: seas with rainbow shallows, pink meadows, teal and
    red forests, pale uplands."""
    Q = P * (1.0, 1.0, 1.4)
    big = nb.noise(Q + (3.1, 0.7, 1.9), 1.1, 4, 0.5).fac - 0.5
    # eddies: three generations of vortices turn the flow, so band edges roll up into curls and festoons
    S1 = nb.swirl(P, 5.0, 5.0, radius=0.45, seed=11.0, frac=0.5)
    S2 = nb.swirl(S1, 13.0, 4.0, radius=0.4, seed=23.0, frac=0.5)
    S3 = nb.swirl(S2, 31.0, 2.0, radius=0.4, seed=37.0, frac=0.6)
    sx, sy, sz = nb.sep(S3)
    las = nb.asin(nb.clamp(sz, -1.0, 1.0)) * (180.0 / math.pi)        # the latitude a parcel came from
    ed = nb.noise(S2 * (1.0, 1.0, 3.0) + (5.0, 1.0, 2.0), 2.0, 4, 0.5).fac - 0.5
    la = las + big * 12.0 + ed * 5.0
    # laminar flow lines: noise along the carried latitude only (so threads follow the flow and curl in the eddies)
    fine = nb.noise(nb.vec(la * 0.35, sx * 0.3, sy * 0.3), 1.0, 8, 0.62).fac - 0.5
    hair = nb.noise(nb.vec(la * 1.3 + 40.0, sx * 0.6, sy * 0.6), 1.0, 6, 0.6).fac - 0.5
    hair2 = nb.noise(nb.vec(la * 3.1 + 90.0, sx, sy), 1.0, 4, 0.55).fac - 0.5
    la2 = la + fine * 5.0 + hair * 1.2
    stops = [
        (-90, (0.74, 0.86, 0.80)), (-80, (0.70, 0.84, 0.80)), (-74, (0.16, 0.44, 0.40)), (-69, (0.62, 0.86, 0.74)),
        (-62, (0.10, 0.36, 0.30)), (-55, (0.36, 0.80, 0.82)), (-47, (0.74, 0.70, 0.96)), (-40, (0.66, 0.62, 0.92)),
        (-34, (0.08, 0.40, 0.40)), (-27, (0.12, 0.46, 0.46)), (-22, (0.58, 0.74, 1.00)), (-15, (0.52, 0.70, 0.98)),
        (-10, (0.18, 0.60, 0.60)), (-4, (0.30, 0.68, 0.66)), (1, (0.84, 0.80, 1.00)), (6, (0.88, 0.86, 1.00)),
        (10, (0.56, 0.90, 0.74)), (16, (0.50, 0.86, 0.70)), (21, (0.90, 0.90, 1.00)), (28, (0.84, 0.86, 0.99)),
        (33, (0.72, 0.96, 0.64)), (39, (0.66, 0.94, 0.58)), (43, (0.44, 0.22, 0.38)), (45.5, (0.50, 0.26, 0.42)),
        (48, (0.70, 0.92, 0.80)), (53, (0.82, 0.80, 1.00)), (58, (0.90, 0.88, 1.00)), (63, (0.86, 0.82, 1.00)),
        (67, (0.66, 0.90, 0.82)), (71, (0.06, 0.32, 0.32)), (90, (0.06, 0.32, 0.32)),
    ]
    col = nb.ramp((la2 + 90.0) * (1 / 180.0), [((a + 90) / 180, c) for a, c in stops])
    # rose washes in the pale zones
    pz = nb.smooth(0.6, 0.78, nb.noise(S2 * (1.5, 1.5, 9.0) + ed * 2.0, 2.0, 4).fac) * nb.smooth(0.82, 0.9, nb.lum(col))
    col = col + ((0.92, 0.74, 0.94) - col) * (pz * 0.35)
    # flow-line shading: darker and lighter threads
    col = col * (1.0 + fine * 0.3 + hair * 0.4 + hair2 * 0.3)
    # the north polar octagon (lime centre, dark green and deep teal rings) and a paler southern hexagon
    wobn = (nb.noise(P * 3.0 + (1.0, 2.0, 3.0), 2.6, 3).fac - 0.5) * 1.6 + ed * 1.5 + fine * 0.8
    vc, vw, vr = polygon_rings(nb, lat, lon, 1.0, 8, 0.028, 0.4, wobn, [
        (3.2, (0.84, 0.95, 0.62)), (4.6, (0.70, 0.92, 0.48)), (5.6, (0.90, 0.97, 0.66)), (7.4, (0.12, 0.42, 0.24)),
        (9.6, (0.70, 0.93, 0.50)), (10.8, (0.86, 0.96, 0.62)), (12.0, (0.40, 0.72, 0.42)), (16.4, (0.05, 0.30, 0.28)),
        (18.0, (0.22, 0.56, 0.48)), (19.6, (0.58, 0.86, 0.74))])
    # flow lines round the polygon (noise along its radius, like the bands' threads along latitude)
    vring = nb.noise(nb.vec(vr * 0.45 + fine * 1.5, 3.0, 7.0), 1.0, 7, 0.62).fac - 0.5
    vring2 = nb.noise(nb.vec(vr * 1.6 + 11.0, 5.0, 1.0), 1.0, 4, 0.6).fac - 0.5
    vc = vc * (1.0 + vring * 0.45 + vring2 * 0.3)
    col = col + (vc - col) * vw
    sc, sw, _ = polygon_rings(nb, lat, lon, -1.0, 6, -0.05, 1.1, wobn * 0.8, [
        (2.0, (0.80, 0.92, 0.86)), (3.4, (0.30, 0.60, 0.56)), (5.0, (0.78, 0.86, 0.96)), (6.6, (0.20, 0.50, 0.50)), (8.0, (0.66, 0.84, 0.80))])
    col = col + (sc - col) * (sw * 0.85)
    # storms: pale ovals sitting in the shear between bands, each with a darker rim and spiral arms in its core
    rs = np.random.RandomState(306)
    latd = latdeg(nb, lat) + ed * 1.5
    storm = None
    for _ in range(12):
        lo0 = rs.uniform(-180, 180)
        la0 = float(rs.choice([-31.0, -18.0, -7.0, 18.5, 30.0, 47.0, 61.0])) + rs.uniform(-1.5, 1.5)
        a, b = rs.uniform(2.5, 6.5), rs.uniform(1.2, 2.4)
        dx = wrap_lon(nb, lon, lo0) * (math.cos(la0 * D2R) / D2R) / a
        dy = (latd - la0) / b
        e = nb.sqrt(dx * dx + dy * dy)
        fill = nb.smooth(1.0, 0.55, e)
        rim = nb.exp(-((e - 1.0) / 0.16) * ((e - 1.0) / 0.16))
        arms = nb.sin(nb.atan2(dy, dx) * 2.0 - e * (8.0 if rs.rand() < 0.5 else -8.0)) * 0.5 + 0.5
        sc = (0.95, 0.96, 1.0) if rs.rand() < 0.75 else (0.98, 0.84, 0.90)
        col = col * (1.0 - rim * 0.22)
        col = col + (nb.vec(*sc) * (0.9 + arms * 0.1 + hair2 * 0.1) - col) * (fill * 0.8)
        storm = fill if storm is None else nb.max(storm, fill)
    col = nb.vec(*[nb.clamp(c) for c in nb.sep(col)])
    # cover: a thick deck, thinner in streaks; a veil over the landing country
    cover = 0.95 - nb.smooth(0.1, 0.35, hair + fine * 0.5) * 0.12 * (1.0 - storm)
    win = clearing(nb, P, SITES["lyravia"], 8.0, 0.8) * (0.75 + (fine + 0.5) * 0.5)
    cover = cover * (1.0 - nb.clamp(win) * 0.55)
    # ---- the surface under the deck
    Pw = nb.warp(P, 1.2, 0.5, seed=4.0)
    cont = nb.noise(Pw, 1.6, 9, 0.55).fac
    rid = nb.noise(Pw + (2.0, 3.0, 1.0), 6.0, 7, 0.5, kind="RIDGED_MULTIFRACTAL", offset=1.0, gain=2.0)
    land = nb.smooth(0.47, 0.5, cont)
    up = nb.smooth(0.62, 0.72, cont)
    h = (cont - 0.48) * 7.0 + (rid.fac * 0.35 - 0.2) * 1.6 * nb.smooth(0.5, 0.6, cont)
    veg = nb.noise(nb.warp(P, 3.0, 0.4, seed=9.0), 5.0, 6, 0.55).fac
    alb = nb.ramp(nb.smooth(0.3, 0.72, veg), [(0, (0.12, 0.46, 0.44)), (0.35, (0.20, 0.56, 0.52)), (0.5, (0.86, 0.44, 0.66)),
                                              (0.75, (0.92, 0.52, 0.72)), (1, (0.58, 0.14, 0.22))])
    alb = alb + ((0.90, 0.88, 0.94) - alb) * (up * 0.7)
    sea = nb.ramp(nb.smooth(0.30, 0.47, cont), [(0, (0.04, 0.20, 0.32)), (0.6, (0.08, 0.40, 0.48)), (0.85, (0.20, 0.72, 0.74)), (1.0, (0.70, 0.62, 0.86))])
    alb = sea + (alb - sea) * land
    gloss = (1.0 - land) * 0.9 + land * nb.smooth(0.66, 0.74, nb.noise(P, 9.0, 3).fac) * 0.6
    return dict(alb=alb, gloss=gloss, height=h * land + (1.0 - land) * -0.5, ccol=col, cover=cover, hk=1.4)


def spots(nb, P, scale, frac, seed):
    """Sparse features (volcanoes, craters...): Voronoi cells of `scale`, a fraction `frac` of them chosen, those whose
    point lies near the sphere. Returns (r: angular distance to the feature's centre in radians, sel, colour, unit
    direction from the centre, edge fade)."""
    off = (seed, seed * 0.7, -seed * 1.3)
    v = nb.voronoi(P + off, scale, "F1", rand=0.85)
    e = nb.voronoi(P + off, scale, "DISTANCE_TO_EDGE", rand=0.85).dist
    C = v.pos - off
    Cn = nb.normalize(C)
    r = nb.length(P - Cn)
    cr, cg, cb = nb.sep(v.col)
    sel = nb.smooth(1.0 - frac - 0.02, 1.0 - frac + 0.02, cr) * nb.smooth(0.16, 0.06, nb.abs(nb.length(C) - 1.0)) * nb.smooth(0.0, 0.2, e)
    return r, sel, v.col, nb.normalize(P - Cn), e


def polar_edge(nb, P, lat, lat0, width, seed, amp=10.0):
    """an irregular polar boundary: 1 poleward of |lat| = lat0 (+- noise)"""
    n = (nb.noise(nb.warp(P, 3.0, 0.3, seed=seed), 2.5, 7, 0.6).fac - 0.5) * amp
    return nb.smooth(lat0 - width, lat0 + width, nb.abs(latdeg(nb, lat)) + n)


# ===================================================================================================== Cindervale
def cindervale(nb, P, lon, lat):
    """IMAGE 23: a deep navy world, dark blue shapes under a whitish sulphate haze, an icy pale-blue limb. Volcanic:
    a few great shield volcanoes with fingered lava aprons and summit calderas, dark lobate lava plains of several
    ages, steel-blue highlands cut by ridges, glossy mineral flats (brines), cratered old crust; the Redglass Basin
    (red-orange crust) and the Rift of Mirrors (a long bright fracture valley)."""
    Pw = nb.warp(P, 1.0, 0.8, seed=1.0)
    cont = nb.noise(Pw, 1.3, 9, 0.56).fac
    high = nb.smooth(0.47, 0.6, cont)
    rid = nb.noise(nb.warp(P, 3.0, 0.3, seed=2.0), 4.5, 8, 0.5, kind="RIDGED_MULTIFRACTAL", offset=1.0, gain=2.2).fac * 0.5
    ero = nb.noise(nb.warp(P, 8.0, 0.05, seed=3.0), 16.0, 6, 0.55, kind="RIDGED_MULTIFRACTAL", offset=1.0, gain=2.0).fac * 0.5
    h = (cont - 0.5) * 6.0 + (rid - 0.5) * 2.4 * high + (ero - 0.5) * 0.7 * high
    mot = nb.noise(nb.warp(P, 4.0, 0.35, seed=3.0), 9.0, 6, 0.6).fac
    low_c = nb.ramp(mot, [(0, (0.035, 0.05, 0.11)), (0.5, (0.06, 0.09, 0.19)), (1, (0.10, 0.14, 0.27))])
    high_c = nb.ramp(nb.clamp(mot * 0.6 + rid * 0.6), [(0, (0.12, 0.19, 0.34)), (0.5, (0.22, 0.31, 0.48)), (1, (0.36, 0.45, 0.62))])
    alb = low_c + (high_c - low_c) * high
    alb = alb * (1.0 + (ero - 0.5) * 0.5 * high)
    # lobate lava flows of several ages over the plains: young ones black-glassy, old ones weathered paler
    fa = nb.smooth(0.53, 0.56, nb.noise(nb.warp(P, 6.0, 0.12, seed=4.0), 3.5, 6, 0.6).fac) * (1.0 - high)
    fb = nb.smooth(0.55, 0.58, nb.noise(nb.warp(P, 9.0, 0.07, seed=5.0) + (3.0, 1.0, 2.0), 7.0, 6, 0.6).fac) * (1.0 - high * 0.7)
    alb = alb + ((0.13, 0.17, 0.29) - alb) * (fb * 0.4)
    alb = alb + ((0.025, 0.035, 0.07) - alb) * (fa * 0.65)
    # the great shields: aprons of lava fingers (reach varies with azimuth), radial channels, summit calderas
    r, sel, vcol, dirv, _ = spots(nb, P, 3.2, 0.12, 2.3)
    reach = 0.045 + nb.noise(dirv * 1.6 + vcol * 13.0, 3.0, 4, 0.6).fac * 0.1
    chan = nb.noise(dirv * 1.0 + vcol * 7.0, 22.0, 3, 0.5).fac
    apron = nb.smooth(reach, reach * 0.55, r) * sel
    alb = alb + ((0.025, 0.035, 0.07) - alb) * (apron * (0.5 + chan * 0.4))
    cone = nb.smooth(0.12, 0.0, r) * sel
    cald = nb.smooth(0.011, 0.008, r) * sel
    rim = nb.exp(-((r - 0.0115) / 0.0025) * ((r - 0.0115) / 0.0025)) * sel
    alb = alb * (1.0 + rim * 0.6 - cald * 0.35)
    h = h + cone * 2.6 - cald * 1.6 + apron * 0.3
    # small cones and craters on the old crust (relief mostly; craters slightly paler ejecta)
    cr = nb.voronoi(P + (1.7, 0.4, 0.9), 48.0, "F1", rand=1.0)
    cpick = nb.smooth(0.82, 0.86, nb.sep(cr.col)[1])
    crater = nb.smooth(0.26, 0.18, cr.dist) * cpick * high
    ejecta = nb.smooth(0.5, 0.26, cr.dist) * cpick * high * (1.0 - crater)
    h = h - crater * 0.6 + ejecta * 0.15
    alb = alb * (1.0 + ejecta * 0.12 - crater * 0.1)
    # reflective mineral flats (too hot for water): smooth, glossy, slightly paler, with polygonal salt cracks
    flats = nb.smooth(0.53, 0.6, nb.noise(nb.warp(P, 1.5, 0.5, seed=4.0), 3.0, 6).fac) * nb.smooth(0.55, 0.42, cont)
    poly = nb.voronoi(P, 90.0, "DISTANCE_TO_EDGE", rand=1.0).dist
    alb = alb + ((0.32, 0.40, 0.56) - alb) * (flats * (0.42 + nb.smooth(0.08, 0.0, poly) * 0.15))
    # Redglass Basin: red-orange glass crust, mottled, in a broad depression
    rb = nb.ang(P, -40.0, 4.0)
    red = nb.smooth(9.0, 3.5, rb + (nb.noise(P, 6.0, 4).fac - 0.5) * 6.0) * nb.smooth(0.35, 0.6, nb.noise(P, 14.0, 5).fac)
    alb = alb + ((0.44, 0.17, 0.12) - alb) * (red * 0.7)
    h = h - nb.smooth(10.0, 2.0, rb) * 0.8
    # Rift of Mirrors: a long bright fracture valley with parallel side faults
    lond = lon * (180.0 / math.pi)
    jag = (nb.noise(P + (9.0, 2.0, 7.0), 9.0, 4).fac - 0.5) * 1.6
    rift_c = 10.0 + nb.sin(lon * 3.0) * 6.0 + jag
    dd = (latdeg(nb, lat) - rift_c) / (0.7 + nb.noise(P, 5.0, 3).fac * 0.6)
    along = nb.smooth(-120.0, -95.0, lond) * nb.smooth(-10.0, -35.0, lond)
    rift = nb.exp(-dd * dd) * along
    # side faults: broken, offset segments rather than two unbroken parallel lines
    sN = nb.smooth(0.44, 0.54, nb.noise(P + (2.0, 6.0, 3.0), 7.0, 3).fac)
    sS = nb.smooth(0.44, 0.54, nb.noise(P + (7.0, 1.0, 5.0), 7.0, 3).fac)
    oN = (nb.noise(P + (4.0, 4.0, 9.0), 9.0, 2).fac - 0.5) * 1.6
    oS = (nb.noise(P + (9.0, 3.0, 4.0), 9.0, 2).fac - 0.5) * 1.6
    side = (nb.exp(-((dd - 2.6 - oN) * (dd - 2.6 - oN)) * 3.0) * sN + nb.exp(-((dd + 2.8 + oS) * (dd + 2.8 + oS)) * 3.0) * sS) * along
    alb = alb + ((0.62, 0.68, 0.80) - alb) * nb.clamp(rift * 0.75 + side * 0.3)
    h = h - rift * 1.6 - side * 0.4
    gloss = nb.clamp(flats * 0.85 + rift * 0.7 + red * 0.3 + fa * 0.35 + apron * 0.25)
    # the sulphate haze: organic swirls drawn out by the zonal winds, filaments, thicker polar hoods
    S1 = nb.swirl(P, 4.0, 4.5, radius=0.5, seed=5.0, frac=0.6)
    S2 = nb.swirl(S1, 10.0, 3.5, radius=0.45, seed=8.0, frac=0.5)
    S3 = nb.swirl(S2, 24.0, 1.6, radius=0.4, seed=9.0, frac=0.6)
    Z = S3 * (1.0, 1.0, 2.2)
    hz = nb.noise(nb.warp(Z, 1.5, 0.6, seed=6.0), 2.2, 8, 0.62).fac
    fil = nb.noise(S3 * (1.0, 1.0, 3.0) + (2.0, 5.0, 1.0), 6.0, 6, 0.55, kind="RIDGED_MULTIFRACTAL", offset=1.0, gain=2.0).fac * 0.5
    wisp = nb.noise(nb.vec(latdeg(nb, nb.asin(nb.clamp(nb.sep(S3)[2], -1.0, 1.0))) * 0.8, 0.0, 0.0) + S3 * 0.6, 1.0, 6, 0.6).fac
    cov = nb.smooth(0.44, 0.74, hz) * (0.5 + nb.clamp(fil * 1.2) * 0.5) * (0.8 + wisp * 0.4)
    hood = polar_edge(nb, P, lat, 64.0, 10.0, 7.0, 14.0) * (0.45 + nb.clamp(fil) * 0.25)
    cov = nb.clamp(nb.max(cov * 0.9, hood), 0.0, 0.72) * (1.0 - clearing(nb, P, SITES["cindervale"], 5.0) * 0.8)
    ccol = nb.vec(0.72, 0.80, 0.93) + nb.vec(0.12, 0.10, 0.05) * cov
    return dict(alb=alb, gloss=gloss, height=h, ccol=ccol, cover=cov, hk=1.8)


# ===================================================================================================== Verdantis
def verdantis(nb, P, lon, lat):
    """IMAGE 25: turquoise-cyan seas over bright shelves; land in climate belts (teal rain forest, olive savanna and
    pale dry country in the subtropics, deep boreal green, grey tundra), ridged ranges with snow on their crests,
    sand seas and wadis in the dry belts, lake districts in the boreal belt; irregular polar ice and broken pack ice.
    Weather: mid-latitude cyclones turning the right way in each hemisphere with their fronts, the equatorial
    convergence's thunderstorm clusters, honeycomb stratocumulus and trade cumulus over the subtropical seas, cirrus."""
    Pw = nb.warp(nb.warp(P, 0.9, 0.7, seed=1.0), 2.5, 0.25, seed=2.0)
    cont = nb.noise(Pw, 1.4, 10, 0.58).fac
    cont_lo = nb.noise(Pw, 1.4, 3, 0.58).fac                     # the same field's broad scales (sea depth)
    land = nb.smooth(0.495, 0.503, cont)
    alat = nb.abs(latdeg(nb, lat) + (nb.noise(P, 1.5, 4).fac - 0.5) * 14.0)
    rid = nb.noise(nb.warp(P, 3.0, 0.3, seed=3.0), 5.5, 8, 0.5, kind="RIDGED_MULTIFRACTAL", offset=1.0, gain=2.2).fac * 0.5
    ero = nb.noise(nb.warp(P, 8.0, 0.05, seed=8.0), 18.0, 7, 0.55, kind="RIDGED_MULTIFRACTAL", offset=1.0, gain=2.0).fac * 0.5
    ero2 = nb.noise(nb.warp(P, 20.0, 0.02, seed=9.0), 55.0, 5, 0.55, kind="RIDGED_MULTIFRACTAL", offset=1.0, gain=2.0).fac * 0.5
    # mountain ranges: chains along the ridged field, inside belts (and along some coasts), eroded into spurs
    belt = nb.smooth(0.42, 0.56, nb.noise(nb.warp(P, 1.2, 0.6, seed=21.0), 2.0, 5).fac)
    # (an isoline of a warped broad field: long sinuous chains; width varies along them; segments gated by `belt`)
    chain = nb.abs(nb.noise(nb.warp(P, 1.5, 0.35, seed=22.0), 1.5, 3, 0.5).fac - 0.5) + (rid - 0.6) * 0.035
    cw = 0.012 + nb.noise(P + (5.0, 2.0, 7.0), 3.0, 3).fac * 0.03
    mtn = nb.smooth(cw, cw * 0.3, chain) * belt * land
    hill = nb.smooth(cw * 3.5, cw, chain) * nb.max(belt, 0.4) * land * (1.0 - mtn)
    crest = nb.clamp(ero * 0.7 + ero2 * 0.5 - 0.15)
    h = (cont - 0.5) * 5.0 + mtn * (0.8 + crest * 1.6) + hill * 0.35 + (ero2 - 0.5) * 0.12 * land
    moist = nb.noise(nb.warp(P, 2.0, 0.4, seed=5.0), 2.2, 6, 0.55).fac
    mott = nb.noise(nb.warp(P, 4.0, 0.4, seed=4.0), 7.0, 7, 0.6).fac
    fine = nb.noise(nb.warp(P, 25.0, 0.01, seed=6.0), 40.0, 5, 0.6).fac
    # climate belts (rain shadow: the lee of the ranges is drier)
    base = nb.ramp(alat * (1 / 90.0), [(0.0, (0.04, 0.21, 0.15)), (0.16, (0.06, 0.26, 0.18)), (0.3, (0.17, 0.36, 0.24)),
                                        (0.46, (0.10, 0.29, 0.21)), (0.6, (0.05, 0.19, 0.15)), (0.7, (0.24, 0.29, 0.25)),
                                        (0.78, (0.40, 0.42, 0.38)), (1.0, (0.46, 0.48, 0.46))])
    dry = nb.smooth(11.0, 19.0, alat) * nb.smooth(40.0, 29.0, alat) * nb.smooth(0.6, 0.38, moist + hill * 0.08)
    dcol = nb.ramp(nb.smooth(0.15, 0.95, dry + (mott - 0.5) * 0.45), [(0, (0.24, 0.34, 0.22)), (0.35, (0.40, 0.42, 0.28)),
                                                                     (0.7, (0.55, 0.50, 0.36)), (1, (0.63, 0.55, 0.40))])
    alb_l = base + (dcol - base) * nb.smooth(0.05, 0.45, dry)
    # vegetation density and kind vary on every scale: olive open country, dark teal closed forest
    veg = nb.noise(nb.warp(P, 3.0, 0.3, seed=40.0), 4.5, 7, 0.6).fac
    alb_l = alb_l + ((0.30, 0.34, 0.19) - alb_l) * (nb.smooth(0.55, 0.75, veg) * 0.45 * (1.0 - dry))
    alb_l = alb_l + ((0.035, 0.16, 0.13) - alb_l) * (nb.smooth(0.45, 0.25, veg) * 0.5 * (1.0 - dry))
    alb_l = alb_l * (0.8 + mott * 0.3 + (fine - 0.5) * 0.16 + hill * (crest - 0.5) * 0.3)
    # sand seas (wind-streaked, ochre) and salt pans in the driest country
    erg = nb.smooth(0.55, 0.66, nb.noise(P + (4.0, 9.0, 1.0), 4.0, 5).fac) * nb.smooth(0.55, 0.85, dry) * (1.0 - mtn)
    streak = nb.noise(nb.warp(P, 10.0, 0.03, seed=14.0) * (1.0, 1.0, 7.0), 30.0, 4, 0.55).fac
    alb_l = alb_l + (nb.vec(0.72, 0.56, 0.36) * (0.9 + streak * 0.2) - alb_l) * (erg * 0.8)
    pan = nb.smooth(0.72, 0.76, nb.noise(P + (1.0, 5.0, 8.0), 9.0, 4).fac) * nb.smooth(0.6, 0.9, dry) * (1.0 - mtn)
    alb_l = alb_l + ((0.82, 0.80, 0.74) - alb_l) * (pan * 0.8)
    # drainage: ridged troughs, lined with gallery forest in the dry country
    riv = nb.noise(nb.warp(P, 6.0, 0.15, seed=7.0), 9.0, 7, 0.55, kind="RIDGED_MULTIFRACTAL", offset=1.0, gain=2.0).fac * 0.5
    chan = nb.smooth(0.8, 0.95, riv) * land * (1.0 - mtn) * (1.0 - erg)
    alb_l = alb_l + ((0.10, 0.22, 0.13) - alb_l) * (chan * nb.smooth(0.1, 0.6, dry) * 0.6)
    # lakes: a boreal lake district (many small, glacier-scoured) and a few great lakes; marshes in the wet tropics
    lb = nb.smooth(0.67, 0.71, nb.noise(nb.warp(P, 20.0, 0.02, seed=15.0), 60.0, 3).fac) * nb.smooth(44.0, 52.0, alat) * nb.smooth(68.0, 60.0, alat)
    lg = nb.smooth(0.79, 0.81, nb.noise(P + (2.0, 2.0, 2.0), 7.0, 4).fac) * nb.smooth(0.4, 0.15, dry)
    lake = nb.clamp(lb + lg) * land * (1.0 - mtn)
    wet = nb.smooth(0.62, 0.74, moist) * land * nb.smooth(35.0, 18.0, alat) * (1.0 - mtn)
    alb_l = alb_l + ((0.06, 0.24, 0.25) - alb_l) * (wet * 0.45 * (0.7 + fine * 0.6))
    alb_l = alb_l + ((0.03, 0.12, 0.15) - alb_l) * lake
    h = h - chan * 0.12 - lake * 0.2
    # ranges: forested valleys, bare crests, snow down the crests (the snow line falls with latitude)
    rockc = nb.ramp(crest, [(0, (0.12, 0.22, 0.15)), (0.45, (0.26, 0.29, 0.24)), (1, (0.45, 0.43, 0.38))])
    alb_l = alb_l + (rockc - alb_l) * (mtn * 0.85 + hill * 0.25 * crest)
    snow = nb.smooth(0.72, 0.84, mtn * (0.35 + crest * 0.65) + nb.smooth(25.0, 70.0, alat) * 0.38 - dry * 0.1) * land
    alb_l = alb_l + ((0.90, 0.95, 0.96) - alb_l) * (snow * 0.9)
    # seas: depth from the broad field (no speckle), bright shelves, coastal sediment, plankton swirls on the currents
    depth = nb.smooth(0.28, 0.5, cont_lo * 0.55 + cont * 0.45)
    sea = nb.ramp(depth, [(0, (0.02, 0.17, 0.31)), (0.5, (0.04, 0.31, 0.46)), (0.8, (0.10, 0.50, 0.60)), (1, (0.20, 0.66, 0.70))])
    shelf = nb.smooth(0.482, 0.4985, cont + (nb.noise(P, 30.0, 4).fac - 0.5) * 0.008)
    sea = sea + ((0.36, 0.80, 0.76) - sea) * (shelf * 0.55)
    E = nb.swirl(P, 9.0, 3.0, radius=0.5, seed=31.0, frac=0.7)
    bloom = nb.noise(nb.warp(E, 6.0, 0.1, seed=32.0) * (1.0, 1.0, 1.4), 7.0, 7, 0.6).fac
    sea = sea * (0.9 + bloom * 0.2) + nb.vec(0.0, 0.07, 0.05) * nb.smooth(0.58, 0.78, bloom) * (1.0 - shelf * 0.5)
    turb = nb.smooth(0.49, 0.4985, cont) * nb.smooth(0.45, 0.7, nb.noise(E, 14.0, 5).fac)
    sea = sea + ((0.42, 0.62, 0.50) - sea) * (turb * 0.4)
    alb = sea + (alb_l - sea) * land
    # polar ice sheets (flow-lined) and broken pack ice: floes between dark leads
    ice = polar_edge(nb, P, lat, 72.0, 2.0, 9.0, 16.0)
    seaice = polar_edge(nb, P, lat, 63.0, 4.0, 11.0, 18.0) * (1.0 - land) * nb.smooth(0.3, 0.55, nb.noise(P, 18.0, 5).fac)
    leads = nb.voronoi(nb.warp(P, 30.0, 0.008, seed=33.0), 110.0, "DISTANCE_TO_EDGE", rand=1.0).dist
    floes = seaice * nb.smooth(0.01, 0.05, leads) * (0.75 + fine * 0.35)
    icecol = nb.vec(0.88, 0.94, 0.97) * (0.93 + ero * 0.08 + (fine - 0.5) * 0.06)
    alb = alb + (icecol - alb) * nb.max(ice, floes * 0.85)
    gloss = nb.clamp((1.0 - land) * 0.85 * (1.0 - ice) * (1.0 - floes * 0.6) + lake * 0.8 + wet * 0.3 + ice * 0.35 + pan * 0.3)
    # ---- weather
    sin = math.sin
    CY = nb.swirl(P, 3.0, 2.7, radius=0.65, seed=12.0, frac=0.65, hemi=True, zwin=(sin(28 * D2R), sin(68 * D2R)))
    # only the broad field is wound up by the cyclones (broad spiral bands); the cloud texture is added in a frame
    # turned by the small eddies alone, so it is not drawn out into marbling
    syn_lo = nb.noise(nb.warp(CY * (1.0, 1.0, 2.2), 1.2, 0.45, seed=5.0), 1.7, 3, 0.6).fac
    Q = nb.swirl(nb.swirl(P, 8.0, 1.2, radius=0.5, seed=42.0, frac=0.5), 22.0, 0.8, radius=0.4, seed=43.0, frac=0.6)
    tex = nb.noise(nb.warp(Q * (1.0, 1.0, 1.5), 6.0, 0.06, seed=41.0), 6.0, 8, 0.64).fac
    syn = syn_lo + (tex - 0.5) * 0.4
    edge = nb.noise(Q + (3.0, 1.0, 2.0), 34.0, 6, 0.66).fac                            # fractal cloud edges
    clim = nb.framp(alat * (1 / 90.0), [(0, 0.85), (0.08, 0.7), (0.17, 0.15), (0.33, 0.2), (0.48, 0.8), (0.7, 0.9), (1, 0.6)])
    t0 = 0.66 - clim * 0.19
    deck = nb.smooth(t0 - 0.07, t0 + 0.07, syn + (edge - 0.5) * 0.14)
    # fronts: broad textured bands along an isoline of a field the cyclones wind up, in long segments
    fr = nb.abs(nb.noise(CY * (1.0, 1.0, 1.7) + (4.0, 1.0, 3.0), 2.0, 3, 0.55).fac - 0.5)
    fgate = nb.smooth(0.42, 0.58, nb.noise(P + (6.0, 3.0, 9.0), 2.5, 3).fac)
    fronts = nb.smooth(0.05, 0.012, fr + (tex - 0.5) * 0.07 + (edge - 0.5) * 0.03) * fgate * nb.smooth(18.0, 32.0, alat) * nb.smooth(75.0, 62.0, alat)
    # the equatorial convergence: clusters of thunderstorms and their anvils
    itcz = latdeg(nb, lat) - (4.0 + nb.sin(lon * 2.0 + 1.0) * 3.0 + (nb.noise(P, 2.0, 3).fac - 0.5) * 8.0)
    band = nb.exp(-(itcz / 7.0) * (itcz / 7.0))
    conv = nb.smooth(0.5, 0.64, nb.noise(nb.warp(P, 5.0, 0.12, seed=34.0), 9.0, 7, 0.62).fac + (edge - 0.5) * 0.1) * band
    # subtropical seas: honeycomb stratocumulus decks, scattered trade cumulus
    stmask = nb.smooth(0.5, 0.64, nb.noise(P + (7.0, 2.0, 5.0), 2.6, 4).fac) * nb.smooth(10.0, 17.0, alat) * nb.smooth(40.0, 31.0, alat) * (1.0 - land)
    # (a closed-cell deck: at this scale a soft sheet with only a faint cellular texture, thinner where the cells part)
    cv = nb.voronoi(nb.warp(P, 25.0, 0.012, seed=35.0), 100.0, "F1", rand=0.9)
    cells = cv.dist
    sc = stmask * (0.45 + 0.3 * nb.smooth(0.75, 0.15, cells + (edge - 0.5) * 0.3)) * (0.6 + edge * 0.5)
    cu = nb.voronoi(nb.warp(P, 40.0, 0.006, seed=36.0), 150.0, "F1", rand=1.0)
    csz = nb.sep(cu.col)[0]
    cum = nb.smooth(0.12 + csz * 0.26, 0.04, cu.dist) * nb.smooth(0.35, 0.75, csz) * nb.smooth(38.0, 10.0, alat) * nb.smooth(0.45, 0.65, nb.noise(P + (1.0, 7.0, 3.0), 5.0, 4).fac)
    cum = cum * (1.0 - land) * (1.0 - stmask)
    ci = nb.smooth(0.6, 0.82, nb.noise(Q * (1.0, 1.0, 5.0) + (9.0, 9.0, 1.0), 5.0, 6, 0.6).fac) * nb.max(band, nb.smooth(25.0, 40.0, alat))
    cov = nb.max(nb.max(deck * (0.72 + syn * 0.35), fronts * 0.9), nb.max(conv * 0.95, nb.max(sc * 0.85, nb.max(cum * 0.75, ci * 0.3))))
    cov = nb.clamp(cov, 0.0, 0.95) * (1.0 - clearing(nb, P, SITES["verdantis"], 4.5) * 0.75)
    ccol = nb.vec(0.90, 0.95, 0.97) * (0.86 + cov * 0.16)
    nb.dbg.update(edge=edge, clim=clim, Qx=nb.sep(Q)[0], CYx=nb.sep(CY)[0], conv=conv, sc=sc, cum=cum, ci=ci, cov=cov, deck=deck, fronts=fronts, syn_lo=syn_lo, tex=tex, veg=veg, chain=chain, hill=hill, rid=rid, ero=ero, ero2=ero2, mtn=mtn, crest=crest, dry=dry, cont=cont, belt=belt, syn=syn, fr=fr, cells=cells, riv=riv, moist=moist)
    return dict(alb=alb, gloss=gloss, height=h * land, ccol=ccol, cover=cov, hk=1.2)


# ===================================================================================================== Nivalith
def nivalith(nb, P, lon, lat):
    """Original: an ice world. Silver-blue silica ice sheets, smooth and lined by the wind, with blue-ice fields scoured
    bare and crevasse fields where the ice runs fast; deep-indigo mountain ranges standing out of the ice (dark rock
    crests, snow-filled valleys, nunataks at their margins); long double-ridged fracture lines (lineae) crossing the
    plains; white salt mirrors cracked into polygons; obsidian canyon networks in the fracture provinces; the
    Amethyst Scar, a great rift with scalloped, layered violet walls, a chaotic block floor and tributary canyons;
    irregular polar caps; dusty storm belts and sparse cirrus."""
    Pw = nb.warp(P, 1.2, 0.6, seed=1.0)
    cont = nb.noise(Pw, 1.7, 9, 0.55).fac
    ridges = nb.noise(nb.warp(P, 4.0, 0.4, seed=2.0), 6.0, 8, 0.5, kind="RIDGED_MULTIFRACTAL", offset=1.0, gain=2.0).fac * 0.5
    ero = nb.noise(nb.warp(P, 8.0, 0.05, seed=8.0), 20.0, 7, 0.55, kind="RIDGED_MULTIFRACTAL", offset=1.0, gain=2.0).fac * 0.5
    ero2 = nb.noise(nb.warp(P, 20.0, 0.02, seed=10.0), 60.0, 5, 0.55, kind="RIDGED_MULTIFRACTAL", offset=1.0, gain=2.0).fac * 0.5
    fine = nb.noise(nb.warp(P, 25.0, 0.01, seed=11.0), 45.0, 5, 0.6).fac
    # the ice sheet: broad swells, wind lineation along the zonal winds, scoured blue ice, fresh snow
    und = nb.noise(nb.warp(P, 2.0, 0.3, seed=3.0), 3.0, 6, 0.55).fac
    wind = nb.noise(nb.warp(P, 6.0, 0.05, seed=4.0) * (1.0, 1.0, 9.0), 14.0, 5, 0.5).fac
    alb = nb.ramp(nb.smooth(0.3, 0.75, cont), [(0, (0.71, 0.76, 0.90)), (0.5, (0.79, 0.82, 0.95)), (1, (0.90, 0.92, 0.99))])
    alb = alb * (0.93 + (und - 0.5) * 0.12 + (wind - 0.5) * 0.07 + (fine - 0.5) * 0.04)
    scour = nb.smooth(0.6, 0.68, nb.noise(nb.warp(P, 3.0, 0.3, seed=4.0) * (1.0, 1.0, 4.0), 3.0, 6, 0.6).fac + (wind - 0.5) * 0.35)
    alb = alb + (nb.vec(0.52, 0.65, 0.87) * (0.95 + fine * 0.1) - alb) * (scour * 0.45)
    snow = nb.smooth(0.55, 0.7, nb.noise(nb.warp(P, 4.0, 0.1, seed=24.0) * (1.0, 1.0, 2.0), 5.0, 6).fac)
    alb = alb + ((0.93, 0.93, 0.99) - alb) * (snow * 0.3 * (1.0 - scour))
    h = (cont - 0.5) * 5.0 + (ridges - 0.5) * 1.0 + (und - 0.5) * 0.4 + (wind - 0.5) * 0.06
    # indigo ranges: dark rock on the crests and spurs, snow in the valleys; isolated nunataks towards the margins
    ind_n = nb.noise(nb.warp(P, 1.5, 1.1, seed=4.0), 2.4, 8, 0.6).fac
    mass = nb.smooth(0.555, 0.64, ind_n + (ridges - 0.5) * 0.12)
    crest = ero * 0.6 + ero2 * 0.4
    rocky = mass * nb.smooth(0.66, 0.8, crest + mass * 0.1 - (fine - 0.5) * 0.06)
    rockc = nb.vec(0.12, 0.11, 0.30) * (0.55 + ero * 0.7 + ridges * 0.2) + nb.vec(0.05, 0.04, 0.06) * ero2
    alb = alb + (rockc - alb) * (rocky * 0.95)
    alb = alb * (1.0 - mass * (1.0 - rocky) * nb.clamp(0.75 - crest) * 0.3)   # snowy valleys, shaded between the crests
    h = h + mass * (0.6 + crest * 1.6)
    # crevasse fields round the ranges, where the outlet glaciers run fast
    crev = nb.gabor(nb.warp(P, 2.0, 0.3, seed=5.0), 60.0, 2.0, 0.95, (0.3, 1.0, 0.2)).val
    crevf = nb.smooth(0.5, 0.555, ind_n) * (1.0 - mass) * nb.smooth(0.4, 0.65, nb.noise(P + (2.0, 3.0, 4.0), 6.0, 4).fac)
    alb = alb * (1.0 - nb.smooth(0.3, 0.75, crev) * crevf * 0.16)
    # salt mirrors: glossy white flats cracked into polygons
    salt = nb.smooth(0.62, 0.68, nb.noise(nb.warp(P, 2.0, 0.5, seed=5.0), 3.5, 6).fac) * (1.0 - mass)
    pe = nb.voronoi(nb.warp(P, 40.0, 0.004, seed=12.0), 120.0, "DISTANCE_TO_EDGE", rand=1.0).dist
    alb = alb + ((0.95, 0.96, 0.99) - alb) * (salt * (0.62 - nb.smooth(0.05, 0.0, pe) * 0.18))
    # lineae: long double-ridged fractures along (warped) great circles, each over part of its circle; a few wide
    # pull-apart bands; tinted grey-violet between bright ridges
    Pl = nb.warp(nb.warp(P, 1.0, 0.06, seed=20.0), 6.0, 0.004, seed=25.0)
    rnd = np.random.RandomState(7)
    lin_d, lin_r, band_d = None, None, None
    for i in range(16):
        ax = rnd.normal(size=3)
        ax /= np.linalg.norm(ax)
        wide = i >= 13
        w = (0.010 + rnd.rand() * 0.006) if wide else (0.0022 + rnd.rand() * 0.0022)
        x = (nb.dot(Pl, tuple(ax)) + (fine - 0.5) * (w * 0.5 if wide else 0.0)) * (1.0 / w)
        seg = nb.smooth(0.42, 0.52, nb.noise(P + (i * 3.1, i * 1.7, -i * 2.3), 1.4, 3).fac) * (0.55 + 0.45 * nb.smooth(0.3, 0.6, nb.noise(P + (i * 1.3, 0.0, i * 2.9), 8.0, 3).fac))
        if wide:
            b_ = nb.smooth(1.0, 0.6, nb.abs(x)) * seg
            band_d = b_ if band_d is None else nb.max(band_d, b_)
        else:
            d_ = nb.exp(-x * x) * seg
            r_ = nb.exp(-((nb.abs(x) - 1.6) * (nb.abs(x) - 1.6)) * 2.0) * seg
            lin_d = d_ if lin_d is None else nb.max(lin_d, d_)
            lin_r = r_ if lin_r is None else nb.max(lin_r, r_)
    lmask = (1.0 - mass) * (1.0 - salt * 0.7)
    striae = nb.noise(Pl * (1.0, 1.0, 1.0), 120.0, 3).fac
    alb = alb + (nb.vec(0.60, 0.56, 0.75) * (0.88 + striae * 0.24) - alb) * (band_d * lmask * 0.4)
    alb = alb + ((0.52, 0.48, 0.68) - alb) * (lin_d * lmask * 0.6)
    alb = alb + ((0.96, 0.96, 1.0) - alb) * (lin_r * lmask * 0.5)
    h = h + (lin_r * 0.25 - lin_d * 0.1 - band_d * 0.15) * lmask
    # obsidian canyons: a few long graben systems in the fracture provinces, each a chain of offset (en-echelon)
    # segments along a gently curving arc; dark glassy floors, shaded walls, pale lips; ragged edges
    prov = nb.smooth(0.45, 0.58, nb.noise(P + (3.0, 3.0, 3.0), 1.6, 4).fac) * nb.smooth(0.3, 0.55, cont) * (1.0 - mass)
    Pc = nb.warp(nb.warp(P, 1.5, 0.05, seed=26.0), 10.0, 0.003, seed=27.0)
    rnd = np.random.RandomState(11)
    floor, slope, lip = 0.0, 0.0, 0.0
    for i in range(9):
        ax = rnd.normal(size=3)
        ax /= np.linalg.norm(ax)
        w = 0.006 + rnd.rand() * 0.008
        segn = nb.noise(P + (i * 2.7, -i * 1.9, i * 0.7), 5.0, 2).fac               # segments, offset sideways
        x = (nb.dot(Pc, tuple(ax)) + (segn - 0.5) * w * 3.0 + (fine - 0.5) * w * 0.5) * (1.0 / w)
        on = nb.smooth(0.42, 0.5, nb.noise(P + (-i * 1.1, i * 2.2, i * 1.5), 1.2, 3).fac) * nb.smooth(0.3, 0.42, segn) * nb.smooth(0.72, 0.62, segn)
        ax_ = nb.abs(x)
        floor = nb.max(floor, nb.smooth(0.7, 0.35, ax_) * on)
        slope = nb.max(slope, nb.smooth(1.3, 0.6, ax_) * on)
        lip = nb.max(lip, nb.exp(-((ax_ - 1.45) / 0.25) * ((ax_ - 1.45) / 0.25)) * on)
    floor, slope, lip = floor * prov, slope * prov * (1.0 - floor), lip * prov
    alb = alb * (1.0 + lip * 0.08 - slope * 0.22)
    alb = alb + (nb.vec(0.24, 0.23, 0.38) * (0.8 + fine * 0.4) - alb) * (floor * 0.7)
    h = h - floor * 1.0 - slope * 0.35 + lip * 0.08
    # the Amethyst Scar: one great rift (the course established in Part 2), scalloped by wall collapses
    lond = lon * (180.0 / math.pi)
    jag = (nb.noise(P + (5.0, 1.0, 1.0), 5.0, 5).fac - 0.5) * 6.0 + (nb.noise(P + (1.0, 4.0, 2.0), 16.0, 4).fac - 0.5) * 2.0
    sc_c = -12.0 + nb.sin(lon * 1.6) * 4.0 + jag
    along = nb.smooth(30.0, 55.0, lond) * nb.smooth(135.0, 110.0, lond)
    dl = latdeg(nb, lat) - sc_c
    sw = (0.9 + nb.smooth(0.25, 0.75, nb.noise(P + (2.0, 8.0, 1.0), 4.0, 4).fac) * 2.2) * nb.smooth(0.0, 0.25, along)
    ad = nb.abs(dl) + (nb.noise(P + (4.0, 4.0, 4.0), 22.0, 4).fac - 0.5) * 0.7 * sw
    sfloor = nb.smooth(sw * 0.72, sw * 0.52, ad) * along
    swall = nb.smooth(sw * 1.05, sw * 0.72, ad) * along * (1.0 - sfloor)
    slip = nb.exp(-((ad - sw * 1.1) / 0.14) * ((ad - sw * 1.1) / 0.14)) * along * (0.6 + fine * 0.6)
    # walls: strata running along the rift, cut by spur-and-gully stripes running down them
    strata = nb.noise(nb.vec(ad * 5.0, 0.0, 0.0) + P * 1.5, 1.0, 4, 0.5).fac
    gully = nb.noise(nb.warp(P, 30.0, 0.004, seed=21.0) * (1.0, 1.0, 0.15), 70.0, 3).fac
    wallc = nb.ramp(nb.clamp(strata * 0.7 + gully * 0.5 - 0.1), [(0, (0.22, 0.17, 0.34)), (0.5, (0.40, 0.32, 0.54)), (1, (0.62, 0.55, 0.74))])
    # floor: chaos of tilted blocks (each its own tone) split by dark fissures, violet glass in the lows
    Pb = nb.warp(nb.warp(P, 12.0, 0.02, seed=22.0), 60.0, 0.003, seed=28.0)
    blk = nb.voronoi(Pb, 55.0, "F1", rand=1.0)
    blke = nb.voronoi(Pb, 55.0, "DISTANCE_TO_EDGE", rand=1.0).dist
    tone = nb.sep(blk.col)[0]
    mott = nb.noise(P + (3.0, 9.0, 2.0), 140.0, 4, 0.6).fac
    floorc = nb.ramp(tone * 0.45 + fine * 0.3 + mott * 0.25, [(0, (0.18, 0.12, 0.26)), (0.5, (0.30, 0.22, 0.42)), (1, (0.44, 0.36, 0.56))])
    floorc = floorc * (1.0 - nb.smooth(0.035, 0.0, blke) * 0.22)
    # tributary canyons running into the rift from both sides, shallower and narrower as they go out
    tz = nb.abs(nb.noise(nb.warp(P, 8.0, 0.012, seed=23.0) * (1.0, 1.0, 0.3), 5.0, 3).fac - 0.5)
    reach = nb.smooth(sw * 3.2, sw * 1.0, ad) * nb.smooth(0.45, 0.6, nb.noise(P + (8.0, 1.0, 8.0), 7.0, 3).fac)
    trib = nb.smooth(0.03 * reach, 0.012 * reach, tz) * reach * along * (1.0 - sfloor)
    halo = nb.smooth(9.0, 3.0, nb.abs(dl) / nb.max(sw * 0.45, 0.2)) * along * nb.smooth(0.35, 0.7, nb.noise(P, 10.0, 6, 0.6).fac)
    alb = alb + ((0.60, 0.52, 0.78) - alb) * (halo * 0.3)
    alb = alb + (wallc - alb) * (swall * 0.9)
    alb = alb + (floorc - alb) * sfloor
    alb = alb + (nb.vec(0.30, 0.24, 0.42) * (0.85 + fine * 0.3) - alb) * (trib * 0.75)
    alb = alb + ((0.93, 0.91, 0.98) - alb) * (slip * 0.25)
    scar = nb.clamp(sfloor + trib * 0.5)
    h = h - sfloor * 2.6 - swall * 1.2 - trib * 0.9 + slip * 0.3 + sfloor * (tone - 0.5) * 0.5
    cap = polar_edge(nb, P, lat, 75.0, 2.0, 13.0, 12.0)
    alb = alb + (nb.vec(0.94, 0.95, 0.995) * (0.97 + wind * 0.04) - alb) * (cap * 0.92)
    gloss = nb.clamp(salt * 0.9 + (1.0 - mass) * 0.22 + scour * 0.4 + cap * 0.4 + floor * 0.7 + scar * 0.5)
    # dusty storm belts at mid-latitudes (swirled and streaked by the wind), sparse cirrus
    S1 = nb.swirl(P, 4.0, 4.0, radius=0.5, seed=13.0, frac=0.5)
    S2 = nb.swirl(S1, 11.0, 2.5, radius=0.45, seed=17.0, frac=0.5)
    bigc = nb.noise(S1 * (1.0, 1.0, 2.0), 1.5, 4).fac - 0.5
    bd = (nb.abs(latdeg(nb, lat) + bigc * 12.0) - 30.0) / 9.0
    belt = nb.exp(-bd * bd)
    dust = nb.noise(nb.warp(S2, 1.4, 1.0, seed=7.0) * (1.0, 1.0, 4.0), 2.6, 8, 0.6).fac
    streak = nb.noise(S2 * (1.0, 1.0, 9.0), 6.0, 5, 0.55).fac
    cirr = nb.gabor(S2, 26.0, 2.0, 0.97, (1.0, 0.0, 0.0)).inten * nb.smooth(0.55, 0.75, nb.noise(S1, 4.0, 4).fac)
    cov = nb.clamp(belt * nb.smooth(0.36, 0.66, dust) * (0.6 + streak * 0.5) + cirr * 0.3, 0.0, 0.85)
    cov = cov * (1.0 - clearing(nb, P, SITES["nivalith"], 5.0) * 0.8)
    ccol = nb.vec(0.93, 0.93, 0.97) * (0.95 + dust * 0.07)
    nb.dbg.update(mass=mass, rocky=rocky, crest=crest, lin=lin_r, band=band_d, trib=trib, sfloor=sfloor, tz=tz, prov=prov, cov=cov)
    return dict(alb=alb, gloss=gloss, height=h, ccol=ccol, cover=cov, hk=2.0)


WORLDS = {"lyravia": lyravia, "cindervale": cindervale, "verdantis": verdantis, "nivalith": nivalith}


# ===================================================================================================== bake + pack
def normal_from_height(h, k):
    H, W = h.shape
    lat = (0.5 - (np.arange(H) + 0.5) / H) * math.pi
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / np.maximum(np.cos(lat), 0.08)[:, None]
    gy = np.roll(h, -1, 0) - np.roll(h, 1, 0)          # row 0 is north: south minus north = -dh/dy
    gy[0] = gy[1]
    gy[-1] = gy[-2]
    n = np.stack([-gx * k, gy * k, np.ones_like(gx)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return n


def soften(h, passes=1):
    for _ in range(passes):
        h = (np.roll(h, 1, 1) + 2 * h + np.roll(h, -1, 1)) / 4
        v = np.pad(h, ((1, 1), (0, 0)), mode="edge")
        h = (v[:-2] + 2 * v[1:-1] + v[2:]) / 4
    return h


def down(a, w):
    h = w // 2
    return np.stack([np.asarray(Image.fromarray(a[..., i].astype(np.float32), "F").resize((w, h), Image.LANCZOS)) for i in range(a.shape[-1])], -1)


def save_rgba(name, a, q):
    Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8), "RGBA").save(os.path.join(OUT, name), quality=q, method=6, exact=True)


def save_rgb(name, a, q):
    Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8), "RGB").save(os.path.join(OUT, name), quality=q, method=6)


def build(wid, W):
    t0 = time.time()
    reset()
    ob, mat = bake_setup(samples=int(os.environ.get("BAKE_SAMPLES", "1")))
    nb = NB(mat)
    nb.dbg = {}
    P, lon, lat = nb.sphere_from_uv()
    o = WORLDS[wid](nb, P, lon, lat)
    print(f"  {wid}: {nb.n} nodes", flush=True)
    H = W // 2

    def bake(sock, tag):
        t1 = time.time()
        nb.emit(sock)
        a = np.flipud(bake_equirect(ob, mat, W, H, f"{wid}_{tag}"))[..., :3].copy()
        print(f"    bake {tag} {W}x{H} {time.time() - t1:.0f}s", flush=True)
        return a

    dbg = os.environ.get("AST_DEBUG")              # bake named intermediate fields (nb.dbg) as grey maps, print stats
    if dbg:
        for k in dbg.split(","):
            f = nb.dbg[k]
            a = bake(nb.vec(f, f, f), "dbg_" + k)[..., 0]
            print(f"    {k}: " + " ".join(f"p{q}={np.percentile(a, q):.3f}" for q in (1, 10, 25, 50, 75, 90, 99)), flush=True)
            lo, hi = np.percentile(a, 0.5), np.percentile(a, 99.5)
            Image.fromarray((np.clip((a - lo) / max(hi - lo, 1e-6), 0, 1) * 255).astype(np.uint8)).save(os.path.join(OUT, f"dbg_{wid}_{k}.png"))
        return
    alb = bake(o["alb"], "albedo")
    mixed = bake(nb.vec(o["height"], nb.clamp(o["gloss"]), nb.clamp(o["cover"])), "hgc")
    ccol = bake(o["ccol"], "ccol")
    height, gloss, cover = mixed[..., 0], np.clip(mixed[..., 1], 0, 1), np.clip(mixed[..., 2], 0, 1)
    A = np.concatenate([np.clip(alb, 0, 1), gloss[..., None]], -1)
    C = np.concatenate([np.clip(ccol, 0, 1), cover[..., None]], -1)
    hk = o["hk"]
    hi = W >= 4096
    if hi:
        save_rgba(f"planet_{wid}_albedo_hi.webp", A, 90)
        save_rgba(f"planet_{wid}_clouds_hi.webp", C, 90)
        save_rgb(f"planet_{wid}_normal_hi.webp", normal_from_height(soften(height, 1), hk * W / 2048) * 0.5 + 0.5, 90)
        A2, C2, h2 = down(A, 2048), down(C, 2048), down(height[..., None], 2048)[..., 0]
    else:
        A2, C2, h2 = A, C, height
    save_rgba(f"planet_{wid}_albedo.webp", A2, 90)
    save_rgba(f"planet_{wid}_clouds.webp", C2, 90)
    save_rgb(f"planet_{wid}_normal.webp", normal_from_height(soften(h2, 1), hk * A2.shape[1] / 2048) * 0.5 + 0.5, 90)
    print(f"  {wid} done {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    W = 4096
    if "--res" in sys.argv:
        W = int(sys.argv[sys.argv.index("--res") + 1])
        args = [a for a in args if a != str(W)]
    for wid in args or list(WORLDS):
        build(wid, W)
    if "--preview" in sys.argv:
        from asterion import preview  # tools/textures/asterion.py: an orthographic look at each globe
        for wid in args or list(WORLDS):
            kw = {"lyravia": dict(ring="ring_lyravia.webp"), "cindervale": dict(pole=(0.1, 0.9, 0.4), sun=(0.55, 0.75, 0.2)),
                  "verdantis": dict(pole=(0.2, 0.9, 0.3), sun=(-0.75, 0.45, 0.45)), "nivalith": dict(pole=(0.1, 0.85, 0.5), sun=(0.6, 0.2, 0.7))}[wid]
            preview(wid, **kw)
