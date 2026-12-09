"""The ground of the four Asterion worlds (Part 12): twenty tileable PBR sets baked in Blender from real micro-geometry
(blender/lib/groundbake.py), each built at the size one texture repeat covers in the game (the worlds' look.tiles).

  Lyravia     ly_meadow   salmon-pink fibre mat of fallen blades and rootlets over rose earth          3.4 m
              ly_turf     teal moss cushions with pale cyan tips, dark hollows                          3.0 m
              ly_mineral  turquoise evaporite plates with crystalline rims and glinting facets          4.2 m
              ly_litter   red-brown and plum leaf litter, root strands and spore dust on dark soil      3.2 m
              ly_rock     banded mauve and rose sandstone with plum strata                              7.0 m
  Cindervale  cv_dust     rose-grey ash in wind ripples, basalt grit gathered in the troughs (ventifact
                          pebbles, desert varnish), salt flecks                                         3.2 m
              cv_flats    black basalt mud under a brine film, wind-combed, salt tide lines             4.0 m
              cv_crust    polygonal salt plates with raised rims, hopper crystals, egg-shaped crusts    3.5 m
              cv_redglass red-orange iron glaze over dark mud, rimstone terraces, veins, gas bubbles    4.5 m
              cv_rock     blue-black basalt glass, conchoidal facets, flow strata, rose dust in hollows 7.0 m
  Verdantis   vd_moss     dark blue-green moss cushions and fine grass, wet gaps                        2.6 m
              vd_mud      glossy black peat, raised crumbs, sunk pebbles, standing water                3.2 m
              vd_roots    interwoven olive and grey root strands, fallen dark fronds, peat              3.0 m
              vd_spore    teal-black soil, drifts of pale yellow and cyan spores, tiny caps             2.4 m
              vd_rock     wet grey-green rock, moss in the hollows, pale lichen rosettes                6.0 m
  Nivalith    nv_ice      violet-blue glacier ice, fractures, bubble layers, frost streaks              5.0 m
              nv_crust    salt-and-frost plates with pressure-ridge rims, hoarfrost needles             5.5 m
              nv_sand     lilac silica sand in ripples, dark glass grains in the troughs, glints        3.0 m
              nv_scree    obsidian and basalt gravel, glassy chips, rime on the upper edges            2.6 m
              nv_rock     grey glassy conchoidal faces with sharp light edges, faint layering           7.0 m

Real places behind the looks (research notes, Part 12): Dallol in the Danakil depression (salt plates and pillars,
egg-shaped crusts, outflow colours from white to green, yellow and red as the iron oxidises) for Cindervale's crusts
and Redglass; ventifacts and desert varnish for its grit; aeolian ripples with lag gravel in the troughs for the
dust and the silica sand; hoarfrost needles and plates and rime on the windward edges for Nivalith; peat bogs,
cypress swamps and foxfire for Verdantis.

Usage: python3 blender/assets/asterion_ground.py [set ...] [--res 2048] [--ss 2]   (no set: all twenty)
"""
import math
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
import bpy  # noqa: E402,F401
import numpy as np  # noqa: E402
from groundbake import (GM, Field, PVor, Tile, bake_set, chip, ico, lin, lumpy, pnoise, prism, ribbon, rot_mat,  # noqa: E402
                        ss, stone, tube, yaw_mat, TAU)
from bl import reset  # noqa: E402

SETS = {}


def gset(name, T):
    def deco(fn):
        SETS[name] = (T, fn)
        return fn
    return deco


class Ground:
    """a height function usable as tile.ground"""

    def __init__(self, H):
        self.at = H


# ===================================================================================================== height helpers
def ripples(T, n_waves, warp, amp, sharp=0.65, wk=3.0):
    """aeolian ripples: asymmetric waves along x (gentle windward slope, steep lee), crests made sinuous by a periodic
    warp field; returns H(x, y) in [-amp / 2, amp / 2]"""
    def H(x, y):
        ph = (x / T * n_waves + warp.at(x, y) * wk) % 1.0
        up = np.where(ph < sharp, ph / sharp, (1 - ph) / (1 - sharp))
        return amp * (up * up * (3 - 2 * up) - 0.5)
    return H


def plates(V, rim_w, rim_h, dome=0.0, crack_w=0.0, crack_d=0.0, rim_var=None):
    """polygonal plates: raised rims along the cell edges (width rim_w m, height rim_h), each plate slightly domed,
    optional sunken cracks instead of rims; returns H(x, y) and an 'edge' function (0 inside .. 1 on the rim)"""
    def parts(x, y):
        d1, d2, idx, ox, oy = V.query(x, y)
        e = (d2 - d1) * 0.5                                   # ~ distance to the cell wall
        rv = V.rnd[idx]
        return d1, e, rv
    def H(x, y):
        d1, e, rv = parts(x, y)
        k = 1.0 if rim_var is None else rim_var.at(x, y)
        rim = ss(rim_w, 0.0, e) * rim_h * (0.45 + 0.55 * rv[..., 0]) * k
        crack = -ss(crack_w, 0.0, e) * crack_d if crack_w > 0 else 0.0
        return rim + crack + dome * (1 - ss(0.0, 1.0, d1 / (d1 + e + 1e-9))) + (rv[..., 1] - 0.5) * rim_h * 0.25
    def edge(x, y):
        d1, e, rv = parts(x, y)
        return ss(rim_w, 0.0, e)
    return H, edge


def facets(V, slope, step=0.0):
    """conchoidal / fracture facets: each cell a plane at its own height and tilt (sharp edges where they meet), plus
    a shallow scoop (the conchoidal hollow); returns H(x, y)"""
    def H(x, y):
        d1, d2, idx, ox, oy = V.query(x, y)
        r = V.rnd[idx]
        gx, gy = (r[..., 0] - 0.5) * 2 * slope, (r[..., 1] - 0.5) * 2 * slope
        scoop = (ox * ox + oy * oy) * slope * 0.8 * r[..., 3]
        return (r[..., 2] - 0.5) * step + gx * ox + gy * oy + scoop
    return H


# ===================================================================================================== piece helpers
def iloc(t, V):
    """shading coordinates in a piece's own frame plus a random whole-metre offset: noise in them differs from piece
    to piece, while frac0() in the shader gets the frame back (pieces are far smaller than a metre)"""
    return np.asarray(V, np.float64) + np.array([t.r.randint(-40, 40), t.r.randint(-40, 40), t.r.randint(-40, 40)], np.float64)



def grit(t, mat, count, rmin, rmax, region=None, cuts=(2, 5), flat=(0.55, 0.85), sink=(0.2, 0.45), sub=1, power=2.0, lump=0.2):
    def f(x, y, i):
        r = rmin + (rmax - rmin) * t.r.random() ** power
        V, F = stone(t.rng, (r, r * t.r.uniform(0.6, 1.0), r), sub=sub if r < rmax * 0.5 else sub + 1, flat=t.r.uniform(*flat),
                     lump=lump, cuts=t.r.randint(*cuts) if cuts else 0)
        t.place(mat, V, F, x, y, R=yaw_mat(t.r.uniform(0, TAU)) @ rot_mat(t.rng, 0.3), sink=r * t.r.uniform(*sink))
    return t.scatter(count, f, region)


def blade_path(t, x, y, L, ang, lift, curl, upright=0.0, droop=0.0, n=6):
    """points of a blade / fibre from (x, y): lying along `ang` (upright 0) or rising (upright 1, drooping at the tip)"""
    s = np.linspace(0, 1, n)
    d = np.array([math.cos(ang), math.sin(ang)])
    p = np.array([-d[1], d[0]])
    horiz = L * (1 - upright * 0.85)
    xy = np.array([x, y]) + np.outer(s * horiz, d) + np.outer(curl * L * s * s, p)
    g = t.ground.at(xy[:, 0], xy[:, 1])
    z = g + lift * np.sin(s * math.pi) * 0.6 + lift * 0.4 + upright * L * (s - droop * s * s)
    P = np.column_stack([xy, z])
    side = np.tile(np.array([p[0], p[1], 0.0]), (n, 1))
    return P, side, s


def blades(t, mat, count, L, w, region=None, upright=(0.0, 0.0), lift=(0.0005, 0.002), curl=0.25, droop=0.0, n=6, wtip=0.0):
    def f(x, y, i):
        ll = t.r.uniform(*L)
        P, side, s = blade_path(t, x, y, ll, t.r.uniform(0, TAU), t.r.uniform(*lift), t.r.uniform(-curl, curl),
                                upright=t.r.uniform(*upright), droop=droop, n=n)
        ww = t.r.uniform(*w)
        V, F = ribbon(P, ww * (1 - s ** 1.6 * (1 - wtip)), side)
        t.piece(mat, V, F)
    return t.scatter(count, f, region)


def leaf_mesh(t, size, aspect=0.45, curl=0.25, lobes=0, n=14, tip=1.0):
    """a flat leaf at the origin along +x, size m long: outline with a pointed tip, cupped across, a raised midrib"""
    a = np.linspace(0, math.pi, n)
    xs = (1 - np.cos(a)) * 0.5 * size
    half = np.sin(a) ** (0.8 if tip < 1 else 1.0) * size * aspect * 0.5 * (1 - 0.35 * (xs / size) ** 3)
    if lobes:
        half = half * (1 + 0.25 * np.sin(a * lobes * 2) ** 2)
    top = np.column_stack([xs, half, np.zeros(n)])
    bot = np.column_stack([xs[1:-1][::-1], -half[1:-1][::-1], np.zeros(n - 2)])
    ring = np.concatenate([top, bot])
    mid = np.column_stack([xs[1:-1], np.zeros(n - 2), np.zeros(n - 2)])
    V = np.concatenate([ring, mid])
    # cupping across the blade and a sag along it
    yy = V[:, 1] / (size * aspect * 0.5 + 1e-9)
    V[:, 2] = curl * size * 0.15 * yy * yy + 0.04 * size * np.sin(V[:, 0] / size * math.pi)
    V[len(ring):, 2] += 0.008 * size
    F = []
    nr = len(ring)
    for k in range(1, n - 2):
        m0, m1 = nr + k - 1, nr + k
        F.append((k, k + 1, m1, m0))                         # upper half
        b0, b1 = nr - k, nr - k - 1
        F.append((m0, m1, b1, b0))                           # lower half
    F.append((0, 1, nr))
    F.append((0, nr, nr - 1))
    F.append((n - 2, n - 1, nr + n - 3))
    F.append((n - 1, n, nr + n - 3))
    return V, F


def leaves(t, mat, count, size, region=None, aspect=(0.35, 0.6), curl=(0.1, 0.5), lift=(0.001, 0.004), lobes=0, tilt=0.25):
    def f(x, y, i):
        sz = t.r.uniform(*size)
        V, F = leaf_mesh(t, sz, t.r.uniform(*aspect), t.r.uniform(*curl), lobes)
        V = V - np.array([sz * 0.5, 0, 0])
        loc = iloc(t, V)
        R = yaw_mat(t.r.uniform(0, TAU)) @ rot_mat(t.rng, tilt)
        V = V @ R.T
        g = t.ground.at(V[:, 0] + x, V[:, 1] + y)
        V[:, 2] += g - V[:, 2].min() * 0 + t.r.uniform(*lift) + i * 1e-6
        V[:, 0] += x
        V[:, 1] += y
        t.piece(mat, V, F, loc=loc)
    return t.scatter(count, f, region)


def roots(t, mat, count, L, r, region=None, wander=0.5, n=14, bury=0.35, arch=0.0, segs=6):
    def f(x, y, i):
        ll = t.r.uniform(*L)
        a = t.r.uniform(0, TAU)
        pts = [np.array([x, y])]
        for k in range(n - 1):
            a += t.r.uniform(-wander, wander)
            pts.append(pts[-1] + np.array([math.cos(a), math.sin(a)]) * ll / (n - 1))
        xy = np.array(pts)
        rr = t.r.uniform(*r)
        s = np.linspace(0, 1, n)
        z = t.ground.at(xy[:, 0], xy[:, 1]) + rr * (1 - 2 * bury) + arch * rr * 4 * np.sin(s * math.pi) * (t.r.random() < 0.3)
        radii = rr * (1 - 0.6 * s)
        V, F = tube(np.column_stack([xy, z]), radii, segs)
        t.piece(mat, V, F)
    return t.scatter(count, f, region)


def crystals(t, mat, count, r, h, region=None, sides=(4, 6), tilt=0.5, cluster=(1, 1), sink=0.3, tip=(0.1, 0.4), spread=1.5):
    def f(x, y, i):
        k = t.r.randint(*cluster)
        for j in range(k):
            rr = t.r.uniform(*r)
            hh = t.r.uniform(*h)
            V, F = prism(t.r.randint(*sides), rr, hh, tip=t.r.uniform(*tip), taper=t.r.uniform(0.7, 1.0), rng=t.rng)
            dx, dy = (t.r.uniform(-1, 1) * rr * spread * (k > 1), t.r.uniform(-1, 1) * rr * spread * (k > 1))
            t.place(mat, V, F, x + dx, y + dy, R=yaw_mat(t.r.uniform(0, TAU)) @ rot_mat(t.rng, tilt), sink=hh * sink * t.r.random())
    return t.scatter(count, f, region)


def spheres(t, mat, count, r, region=None, sink=(0.2, 0.5), sub=1, squash=(0.8, 1.0)):
    def f(x, y, i):
        rr = t.r.uniform(*r)
        V, F = ico(sub)
        V = V * np.array([rr, rr, rr * t.r.uniform(*squash)])
        t.place(mat, V, F, x, y, sink=rr * t.r.uniform(*sink))
    return t.scatter(count, f, region)


# ===================================================================================================== shading helpers
def topdust(m, col, dust_hex, k=0.7, edge=(0.55, 0.95), scale=60.0):
    """a coat (dust, rime, ash) on the upward faces of pieces, patchy"""
    up = m.clamp(m.sep(m.N)[2])
    amt = m.smooth(edge[0], edge[1], up) * m.smooth(0.35, 0.65, m.ln(scale, 3, seed=5).fac) * k
    from groundbake import lin
    return m.mixc(col, lin(dust_hex), amt), amt


# ============================================================================================================ CINDERVALE
@gset("cv_dust", 3.2)
def cv_dust(T, n):
    t = Tile("cv_dust", T, seed=1201, zr=(-0.02, 0.05))
    low, mid = pnoise(T, 256, 2.6, 1, fmin=1), pnoise(T, 512, 1.8, 2, fmin=6)
    warp, gate = pnoise(T, 256, 2.4, 3, fmin=1), pnoise(T, 256, 2.0, 4, fmin=2)
    rip = ripples(T, 34, warp, 0.011)
    crust = PVor(T, 40, 5)

    def H(x, y):
        g = ss(0.3, 0.65, gate.at(x, y))
        d1, d2, idx, ox, oy = crust.query(x, y)
        cr = ss(0.004, 0.0, (d2 - d1) * 0.5) * (1 - g) * (crust.rnd[idx][..., 0] > 0.5)
        return (low.at(x, y) - 0.5) * 0.02 + (mid.at(x, y) - 0.5) * 0.004 + rip(x, y) * (0.25 + 0.75 * g) - cr * 0.0025
    t.ground = Ground(H)
    t.heightfield("dust", H, n=int(1400 * n))
    trough = lambda x, y: 0.12 + 0.88 * ss(0.002, -0.004, rip(x, y))     # lag gravel in the ripple troughs
    grit(t, "basalt", int(52000 * n), 0.0012, 0.006, trough)
    grit(t, "basalt", int(2600 * n), 0.008, 0.045, None, cuts=(2, 6), power=2.6, sub=1)
    crystals(t, "salt", int(3000 * n), (0.0008, 0.002), (0.001, 0.003), lambda x, y: ss(0.45, 0.75, gate.at(x, y)), tilt=0.6)

    m = GM(t, "dust")
    a = m.tn(0.9, 3).fac * 0.55 + m.tn(0.14, 4, seed=3).fac * 0.45
    col = m.pal(a, [(0.25, "#6c5a61"), (0.55, "#977f84"), (0.82, "#b29799")])
    hz = m.sep(m.P)[2]
    col = m.mixc(col, m.pal(m.tn(0.3, 2, seed=8).fac, [(0, "#4f3f45"), (1, "#5b4a4d")]), m.smooth(0.0, -0.008, hz) * 0.55)
    grain = m.tn(0.0022, 2, 0.6, seed=7).fac
    col = col * (0.86 + grain * 0.28)
    m.set(col, 0.92 + grain * 0.06, bump=grain * 0.5 + m.tn(0.008, 3, seed=9).fac * 0.5, bump_dist=0.0006)

    b = GM(t, "basalt")
    v = b.var
    base = b.pal(v, [(0.0, "#1d1e27"), (0.45, "#2b2d38"), (0.8, "#3b383f"), (1.0, "#4d3f40")])
    ves = b.ln(160.0, 2, 0.6).fac
    col, amt = topdust(b, base, "#8d777c", 0.8)
    col = b.mixc(col, (0.3, 0.22, 0.23), b.smooth(0.62, 0.75, ves) * 0.4)
    b.set(col, 0.32 + amt * 0.55 + v * 0.12, bump=ves * 0.7 + b.ln(500.0, 2).fac * 0.3, bump_dist=0.0004)

    s = GM(t, "salt")
    s.set(s.pal(s.var, [(0, "#d8d2c8"), (1, "#f4f1ec")]), 0.3)
    return t


@gset("cv_flats", 4.0)
def cv_flats(T, n):
    """volcanic playa: dark basalt silt dried into mud-crack polygons whose edges curl up, finer cracks inside the
    plates, brine standing glossy in the hollows, white salt efflorescence furring the crack edges and blooming in
    patches, faint tide rings of former brine levels, wind-combed silt where it is driest"""
    t = Tile("cv_flats", T, seed=1301, zr=(-0.014, 0.016))
    low, warp, gate = pnoise(T, 256, 2.8, 11, fmin=1), pnoise(T, 256, 2.6, 12, fmin=1), pnoise(T, 256, 2.2, 14, fmin=1)
    comb = ripples(T, 16, warp, 0.003, sharp=0.55, wk=1.5)
    fine = pnoise(T, 512, 1.4, 13, fmin=20)
    V, S = PVor(T, 150, 15), PVor(T, 1100, 16)
    wx, wy = pnoise(T, 256, 2.4, 17, fmin=2), pnoise(T, 256, 2.4, 18, fmin=2)

    def cells(x, y):
        u, v = x + (wx.at(x, y) - 0.5) * 0.14, y + (wy.at(x, y) - 0.5) * 0.14
        d1, d2, idx, _, _ = V.query(u, v)
        s1, s2, _, _, _ = S.query(u, v)
        return (d2 - d1) * 0.5, (s2 - s1) * 0.5, V.rnd[idx]

    def dry(x, y):
        return ss(0.38, 0.58, gate.at(x, y) * 0.6 + low.at(x, y) * 0.4)

    def parts(x, y):
        e, es, r = cells(x, y)
        dr = dry(x, y)
        w = 0.0012 + 0.0035 * dr * (0.5 + 0.5 * r[..., 1])
        crack = ss(w, w * 0.35, e) * ss(0.15, 0.5, dr)
        sub = ss(0.0012, 0.0004, es) * ss(0.5, 0.9, dr) * ss(0.01, 0.03, e)
        curl = ss(0.04, 0.0, e) * dr * (0.4 + 0.6 * r[..., 0])
        return crack, sub, curl, dr, r

    def H(x, y):
        crack, sub, curl, dr, r = parts(x, y)
        h = (low.at(x, y) - 0.5) * 0.016 + comb(x, y) * (1 - dr * 0.7) + curl * 0.0035 - crack * 0.007 - sub * 0.0015
        h = h + (r[..., 2] - 0.5) * 0.0012 * dr + (fine.at(x, y) - 0.5) * 0.0012
        return np.maximum(h, -0.0038 - crack * 0.004)        # standing brine in the hollows: flat

    def masks(x, y):
        crack, sub, curl, dr, r = parts(x, y)
        return np.maximum(crack, sub * 0.6), curl, r[..., 3]
    t.ground = Ground(H)
    t.heightfield("mud", H, n=int(1300 * n), var=dry, loc=masks)
    rim = lambda x, y: float(parts(x, y)[2]) ** 2
    crystals(t, "salt", int(9000 * n), (0.0005, 0.0013), (0.0008, 0.0025), rim, tilt=0.9, cluster=(2, 5), spread=1.4)
    grit(t, "crumb", int(9000 * n), 0.001, 0.004, lambda x, y: 0.2 + 0.8 * ss(0.5, 0.7, low.at(x, y)), cuts=None, flat=(0.35, 0.6), lump=0.35, sink=(0.4, 0.6))

    m = GM(t, "mud")
    crk, curl, pid = m.sep(m.loc)
    dr = m.var
    hz = m.sep(m.P)[2]
    wet = m.smooth(-0.0031, -0.0037, hz) * (1 - crk)
    a = m.tn(0.6, 3).fac * 0.6 + m.tn(0.09, 3, seed=2).fac * 0.4
    col = m.pal(a, [(0.15, "#2f2a31"), (0.5, "#3f3942"), (0.85, "#504853")])
    col = m.mixc(col, m.pal(m.tn(0.25, 2, seed=9).fac, [(0, "#5c555f"), (1, "#726a72")]), dr * 0.65)
    col = col * (0.9 + pid * 0.18 * dr)
    # salt tide rings of former brine levels, in the damp ground only
    lv = m.fract(hz * 600.0 + m.tn(0.5, 2, seed=4).fac * 0.6)
    tide = m.smooth(0.08, 0.0, m.abs(lv - 0.5)) * m.smooth(0.45, 0.65, m.tn(0.7, 2, seed=5).fac) * (1 - wet) * (1 - dr)
    salt = m.pal(m.tn(0.012, 2, seed=6).fac, [(0, "#bfb7b9"), (1, "#ebe6e3")])
    col = m.mixc(col, salt, tide * 0.3)
    # efflorescence: white salt fur along the curled crack edges, blooms in patches over the dried plates
    eff = m.clamp(curl * 1.1 * m.smooth(0.3, 0.6, m.tn(0.06, 3, seed=10).fac) + m.smooth(0.6, 0.78, m.tn(0.3, 4, seed=11).fac) * dr) * (1 - wet)
    col = m.mixc(col, salt, eff * 0.8)
    col = m.mixc(col, lin("#151217"), crk * 0.85)
    col = m.mixc(col, m.vec(0.012, 0.011, 0.015), wet * 0.75)
    g = m.tn(0.004, 2, seed=8).fac
    rough = 0.78 + g * 0.1 - wet * 0.72 - tide * 0.2 + eff * 0.05
    m.set(col, rough, bump=(g * 0.7 + eff * m.tn(0.0015, 1, seed=12).fac * 0.6) * (1 - wet), bump_dist=0.0003)

    s = GM(t, "salt")
    s.set(s.pal(s.var, [(0, "#d9d3cc"), (1, "#f6f3ee")]), 0.35)
    c = GM(t, "crumb")
    c.set(c.pal(c.var, [(0, "#2a262d"), (1, "#4a4450")]), 0.6 + c.var * 0.25, bump=c.ln(300.0, 2).fac, bump_dist=0.0003)
    return t


@gset("cv_crust", 3.5)
def cv_crust(T, n):
    t = Tile("cv_crust", T, seed=1401, zr=(-0.02, 0.05))
    big, small = PVor(T, 70, 21), PVor(T, 900, 22)
    rv = pnoise(T, 256, 2.0, 23, fmin=1)
    Hb, edge_b = plates(big, 0.035, 0.032, dome=0.006, rim_var=Field(0.35 + 0.65 * rv.a, T))
    Hs, edge_s = plates(small, 0.0, 0.0, crack_w=0.0025, crack_d=0.0025)
    fine = pnoise(T, 512, 1.2, 24, fmin=30)

    def H(x, y):
        return Hb(x, y) + Hs(x, y) * (1 - edge_b(x, y)) + (fine.at(x, y) - 0.5) * 0.002
    t.ground = Ground(H)
    t.heightfield("salt", H, n=int(1400 * n))
    rimz = lambda x, y: ss(0.3, 0.9, edge_b(x, y))
    # hopper crystals and stepped cubes along the rims, egg-shaped crusts and pearls in places (Dallol)
    def hopper(x, y, i):
        r = 0.003 + 0.01 * t.r.random() ** 2
        V, F = stone(t.rng, (r, r, r), sub=1, flat=1.0, lump=0.0, cuts=6, cut_depth=(0.7, 0.8))
        t.place("hopper", V, F, x, y, R=rot_mat(t.rng, 0.6), sink=r * 0.3)
    t.scatter(int(5000 * n), hopper, rimz)
    spheres(t, "pearl", int(1800 * n), (0.002, 0.009), lambda x, y: ss(0.7, 0.85, rv.at(x, y)) * (1 - edge_b(x, y)), sink=(0.3, 0.6), sub=2, squash=(0.6, 0.9))

    m = GM(t, "salt")
    hz = m.sep(m.P)[2]
    a = m.tn(0.5, 3).fac * 0.6 + m.tn(0.05, 3, seed=2).fac * 0.4
    col = m.pal(a, [(0.15, "#c6bfb3"), (0.5, "#e4ded5"), (0.85, "#f4f1eb")])
    rim = m.smooth(0.004, 0.02, hz)
    col = m.mixc(col, m.vec(*[1.0, 0.985, 0.95]), rim * 0.6)
    # iron and sulphur stains seeping from the cracks: pale yellow-green to ochre (rare)
    stain = m.smooth(0.72, 0.9, m.tn(0.45, 3, seed=11).fac) * m.smooth(0.0, -0.002, hz)
    col = m.mixc(col, m.pal(m.tn(0.2, 2, seed=12).fac, [(0, "#d8d28a"), (0.6, "#d3a457"), (1, "#b9773e")]), stain * 0.7)
    col = m.mixc(col, (0.55, 0.52, 0.48), m.smooth(-0.0005, -0.0024, hz) * 0.5)
    sp = m.tn(0.0015, 1, seed=13).fac
    m.set(col, 0.55 - rim * 0.25 + sp * 0.2, bump=sp * 0.6 + m.tn(0.01, 3, seed=14).fac * 0.4, bump_dist=0.0005)

    hp = GM(t, "hopper")
    hp.set(hp.pal(hp.var, [(0, "#e8e3da"), (1, "#fffdf8")]), 0.12 + hp.var * 0.15)
    pe = GM(t, "pearl")
    pe.set(pe.pal(pe.var, [(0, "#e2dccd"), (0.7, "#efe6cf"), (1, "#e3d49a")]), 0.3, bump=pe.ln(200.0, 2).fac, bump_dist=0.0003)
    return t


@gset("cv_redglass", 4.5)
def cv_redglass(T, n):
    """iron-rich glaze in rimstone terraces (after Dallol's hot-spring terraces): the glaze steps down in lobes with
    raised lips; fresh outflow on the lips is pale yellow to green, the pools behind them stay glossy and deep red,
    older glaze dulls to rust and brown, a crazing of fine cooling cracks, gas bubbles, rose dust in the hollows"""
    t = Tile("cv_redglass", T, seed=1501, zr=(-0.02, 0.03))
    low = pnoise(T, 256, 2.6, 31, fmin=1)
    terr = pnoise(T, 512, 2.2, 32, fmin=2)
    age = pnoise(T, 256, 2.2, 35, fmin=1)
    cells = PVor(T, 160, 33)
    fine = pnoise(T, 512, 1.4, 34, fmin=25)

    def parts(x, y):
        f = terr.at(x, y) * 7.0
        q = np.floor(f)
        fr = f - q
        lip = ss(0.72, 0.96, fr) - ss(0.965, 1.0, fr)
        pool = ss(0.45, 0.05, fr)
        d1, d2, idx, ox, oy = cells.query(x, y)
        vein = ss(0.006, 0.0, (d2 - d1) * 0.5)
        return q, fr, lip, pool, vein

    def H(x, y):
        q, fr, lip, pool, vein = parts(x, y)
        return q * 0.0022 + lip * 0.008 - ss(0.965, 1.0, fr) * 0.004 + (low.at(x, y) - 0.5) * 0.01 - vein * 0.004 + (fine.at(x, y) - 0.5) * 0.0008

    def masks(x, y):
        q, fr, lip, pool, vein = parts(x, y)
        return lip, pool, vein
    t.ground = Ground(H)
    t.heightfield("glaze", H, n=int(1300 * n), var=lambda x, y: age.at(x, y), loc=masks)
    spheres(t, "bubble", int(4000 * n), (0.0015, 0.007), lambda x, y: ss(0.45, 0.75, low.at(x, y)), sink=(0.45, 0.75), sub=2, squash=(0.5, 0.8))
    crystals(t, "sulfur", int(900 * n), (0.0006, 0.0016), (0.001, 0.0035), lambda x, y: float(parts(x, y)[2]) * ss(0.5, 0.75, low.at(x, y)), tilt=0.8, cluster=(2, 5), spread=1.2)

    m = GM(t, "glaze")
    lip, pool, vein = m.sep(m.loc)
    old = m.smooth(0.45, 0.75, m.var)
    hz = m.sep(m.P)[2]
    a = m.tn(0.7, 3).fac * 0.6 + m.tn(0.08, 3, seed=2).fac * 0.4
    col = m.pal(a, [(0.1, "#5e1a0c"), (0.4, "#8f2f14"), (0.7, "#b8461c"), (0.95, "#d26a31")])
    # pools: deeper, darker red under the glaze
    col = m.mixc(col, m.pal(a, [(0, "#3b0f08"), (1, "#6a1b0d")]), pool * 0.55)
    # old glaze: oxidised rust-brown, matte, with darker manganese blotches
    rust = m.pal(m.tn(0.15, 3, seed=6).fac, [(0.2, "#5a3120"), (0.6, "#7a4426"), (0.9, "#94582f")])
    col = m.mixc(col, rust, old * 0.75)
    col = m.mixc(col, lin("#2a1610"), m.smooth(0.68, 0.85, m.tn(0.2, 3, seed=7).fac) * 0.5 * old)
    # fresh outflow on the lips: pale yellow, a little green where the iron is still ferrous
    fresh = lip * (1 - old * 0.8)
    col = m.mixc(col, m.pal(m.tn(0.25, 2, seed=4).fac, [(0, "#d99a3c"), (0.5, "#e8c45e"), (0.85, "#e6d77a"), (1, "#a9b65a")]), fresh * 0.7)
    # crazing: fine cooling cracks in the glass
    cz = m.tv(0.012, "DISTANCE_TO_EDGE", seed=3.0)
    craze = m.smooth(0.03, 0.0, cz.dist) * (1 - lip) * 0.7
    col = m.mixc(col, lin("#2a0c06"), m.clamp(craze * 0.6 + vein * 0.8))
    # rose dust in the hollows and on the old glaze
    dust = m.clamp(m.smooth(0.0, -0.008, hz) * 0.6 + old * 0.4) * m.smooth(0.5, 0.75, m.tn(0.3, 3, seed=8).fac)
    col = m.mixc(col, lin("#9a7b7e"), dust * 0.6)
    sp = m.tn(0.003, 2, seed=8).fac
    rough = 0.05 + sp * 0.06 + old * 0.5 + fresh * 0.3 + dust * 0.35 + craze * 0.1
    m.set(col, rough, bump=sp * 0.3 + m.tn(0.02, 3, seed=9).fac * 0.4 + craze * 0.5 + fresh * m.tn(0.002, 1, seed=11).fac * 0.5, bump_dist=0.0004)
    bb = GM(t, "bubble")
    bb.set(bb.pal(bb.var, [(0, "#9e3a17"), (0.7, "#c85a2a"), (1, "#e48a52")]), 0.05)
    su = GM(t, "sulfur")
    su.set(su.pal(su.var, [(0, "#d6b347"), (0.6, "#ecd472"), (1, "#f5eaa6")]), 0.25)
    return t


@gset("cv_rock", 7.0)
def cv_rock(T, n):
    t = Tile("cv_rock", T, seed=1601, zr=(-0.15, 0.15))
    f1, f2 = PVor(T, 90, 41), PVor(T, 900, 42)
    H1, H2 = facets(f1, 0.35, step=0.12), facets(f2, 0.25, step=0.02)
    strata = pnoise(T, 256, 2.4, 43, fmin=1)
    fine = pnoise(T, 512, 1.6, 44, fmin=12)

    def H(x, y):
        band = np.sin((y / T * 9 + strata.at(x, y) * 2.4) * TAU) * 0.006
        return H1(x, y) * 0.55 + H2(x, y) * 0.3 + band + (fine.at(x, y) - 0.5) * 0.02
    t.ground = Ground(H)
    t.heightfield("basalt", H, n=int(1500 * n))
    grit(t, "chip", int(3000 * n), 0.004, 0.02, lambda x, y: ss(-0.02, -0.08, H(x, y)), cuts=(3, 6))

    m = GM(t, "basalt")
    hz = m.sep(m.P)[2]
    a = m.tn(1.2, 3).fac * 0.5 + m.tn(0.15, 4, seed=2).fac * 0.5
    col = m.pal(a, [(0.2, "#14161e"), (0.5, "#22262f"), (0.8, "#3c414f"), (1.0, "#4e5463")])
    # grey lava rock in bands, glassy black between
    band = m.smooth(0.4, 0.6, m.sin(m.sep(m.P)[1] * (TAU * 9 / T) + m.tn(2.0, 2, seed=3).fac * 9.0) * 0.5 + 0.5)
    col = m.mixc(col, m.pal(a, [(0, "#3d3f47"), (1, "#5c5f69")]), band * 0.22 * m.smooth(0.3, 0.7, m.tn(0.8, 2, seed=11).fac))
    # rose dust in the hollows, lighter on the sharp facet edges
    hol = m.smooth(-0.05, -0.1, hz) * m.smooth(0.35, 0.65, m.tn(0.15, 3, seed=12).fac)
    col = m.mixc(col, m.pal(m.tn(0.2, 2, seed=4).fac, [(0, "#5e4a4f"), (1, "#7a6366")]), hol * 0.7)
    ves = m.tn(0.006, 2, seed=5).fac
    m.set(col, 0.18 + band * 0.45 + hol * 0.5 + ves * 0.1, bump=ves * 0.5 + m.tn(0.03, 3, seed=6).fac * 0.5, bump_dist=0.001)
    c = GM(t, "chip")
    c.set(c.pal(c.var, [(0, "#191b23"), (1, "#3a3d48")]), 0.15 + c.var * 0.3)
    return t


# ============================================================================================================ LYRAVIA
@gset("ly_meadow", 3.4)
def ly_meadow(T, n):
    t = Tile("ly_meadow", T, seed=901, zr=(-0.02, 0.05))
    low, mid, pit = pnoise(T, 256, 2.6, 1, fmin=1), pnoise(T, 512, 1.8, 2, fmin=6), PVor(T, 500, 3)

    def H(x, y):
        d1, d2, idx, ox, oy = pit.query(x, y)
        p = ss(0.012, 0.0, d1) * (pit.rnd[idx][..., 0] > 0.82) * 0.006
        return (low.at(x, y) - 0.5) * 0.02 + (mid.at(x, y) - 0.5) * 0.006 - p
    t.ground = Ground(H)
    t.heightfield("earth", H, n=int(1100 * n))
    tuft = lambda x, y: ss(0.45, 0.75, mid.at(x, y))
    # the fibre mat: fallen blades and rootlets criss-crossing, then pale dry blades on top, and upright stubble
    blades(t, "fibre", int(90000 * n), (0.03, 0.12), (0.0012, 0.003), lift=(0.0004, 0.002), curl=0.35)
    blades(t, "dry", int(14000 * n), (0.05, 0.16), (0.0018, 0.0035), tuft, lift=(0.001, 0.004), curl=0.3)
    blades(t, "fibre", int(14000 * n), (0.015, 0.05), (0.001, 0.002), tuft, upright=(0.4, 0.9), droop=0.45, lift=(0.0, 0.0), n=5)

    m = GM(t, "earth")
    a = m.tn(0.8, 3).fac * 0.5 + m.tn(0.06, 3, seed=2).fac * 0.5
    col = m.pal(a, [(0.2, "#5c1f2b"), (0.55, "#7f2c3c"), (0.9, "#9a3a4a")])
    grain = m.tn(0.002, 2, seed=3).fac
    m.set(col * (0.85 + grain * 0.3), 0.9, bump=grain, bump_dist=0.0004)

    f = GM(t, "fibre")
    k = f.ln(30.0, 2).fac
    col = f.pal(f.var * 0.7 + k * 0.3, [(0.0, "#c94d61"), (0.4, "#e07079"), (0.75, "#f08a8f"), (1.0, "#f7a7a5")])
    f.set(col, 0.7 + f.var * 0.15, bump=f.ln(600.0, 1).fac, bump_dist=0.0002)
    d = GM(t, "dry")
    d.set(d.pal(d.var, [(0, "#f0b0ab"), (0.6, "#f7c6bf"), (1, "#fbd9cf")]), 0.8, bump=d.ln(500.0, 1).fac, bump_dist=0.0002)
    return t


@gset("ly_turf", 3.0)
def ly_turf(T, n):
    t = Tile("ly_turf", T, seed=911, zr=(-0.03, 0.05))
    cush = PVor(T, 600, 11)
    low, fine = pnoise(T, 256, 2.4, 12, fmin=1), pnoise(T, 512, 1.4, 13, fmin=40)

    def H(x, y):
        d1, d2, idx, ox, oy = cush.query(x, y)
        r = cush.rnd[idx]
        rad = 0.05 + 0.09 * r[..., 0] ** 1.5
        dome = np.sqrt(np.clip(1 - (d1 / rad) ** 2, 0, 1)) * (0.012 + 0.018 * r[..., 1])
        e = (d2 - d1) * 0.5
        return np.maximum(dome, ss(0.0, 0.03, e) * 0.008) - 0.01 + (low.at(x, y) - 0.5) * 0.02 + (fine.at(x, y) - 0.5) * 0.004
    t.ground = Ground(H)
    t.heightfield("moss", H, n=int(1300 * n))
    # moss sprigs: short upright strands on the cushions, pale tips
    blades(t, "sprig", int(90000 * n), (0.006, 0.016), (0.0008, 0.0016), lambda x, y: ss(-0.004, 0.006, H(x, y)), upright=(0.6, 1.0), droop=0.3, lift=(0, 0), n=4, wtip=0.3)

    m = GM(t, "moss")
    hz = m.sep(m.P)[2]
    cells = m.tv(0.0045)
    a = m.tn(0.4, 3).fac * 0.5 + m.tn(0.05, 3, seed=2).fac * 0.5
    col = m.pal(a, [(0.15, "#18484a"), (0.55, "#256c66"), (0.9, "#3a8f84")])
    col = m.mixc(col, m.vec(*[0.009, 0.03, 0.03]), m.smooth(0.0, -0.01, hz) * 0.85)
    fl = m.smooth(0.0, 0.5, cells.dist)
    m.set(col * (0.75 + fl * 0.35), 0.88, bump=fl * 0.7 + m.tn(0.003, 2, seed=3).fac * 0.3, bump_dist=0.0012)
    s = GM(t, "sprig")
    col = s.pal(s.var, [(0, "#1f5a57"), (0.5, "#2f7f74"), (1, "#3e9486")])
    s.set(col, 0.8)
    return t


class Plates:
    """warped polygonal plates (evaporite and frost crusts): each plate settled at its own tilt; along each stretch
    of edge either a crystal-lined pressure ridge or an open crack, chosen by a smooth field (in real salt pans the
    ridges and the gaps alternate along the polygon walls); faint sub-cracks inside the plates; masks() feeds the
    shader (ridge, crack, plate random)"""

    def __init__(self, T, cells, seed, warp=0.3, ridge=(0.01, 0.03), ridge_w=0.05, crack=(0.008, 0.02), tilt=0.04,
                 sub=900, sub_d=0.0018, ridge_frac=0.5):
        self.V = PVor(T, cells, seed)
        self.S = PVor(T, sub, seed + 1) if sub else None
        self.wx, self.wy = pnoise(T, 256, 2.4, seed + 2, fmin=2), pnoise(T, 256, 2.4, seed + 3, fmin=2)
        self.rv = pnoise(T, 256, 2.2, seed + 4, fmin=3)
        self.warp, self.ridge, self.ridge_w, self.crack, self.tilt, self.sub_d = warp, ridge, ridge_w, crack, tilt, sub_d
        self.cut = float(np.quantile(self.rv.a, 1 - ridge_frac))

    def parts(self, x, y):
        u = x + (self.wx.at(x, y) - 0.5) * self.warp
        v = y + (self.wy.at(x, y) - 0.5) * self.warp
        d1, d2, idx, ox, oy = self.V.query(u, v)
        e = (d2 - d1) * 0.5
        rv = self.rv.at(x, y)
        ridge = ss(self.ridge_w, 0.0, e) * ss(self.cut - 0.05, self.cut + 0.05, rv)
        crack = ss(self.crack[0], 0.0, e) * ss(self.cut + 0.03, self.cut - 0.07, rv)
        return e, self.V.rnd[idx], ox, oy, ridge, crack

    def H(self, x, y):
        e, r, ox, oy, ridge, crack = self.parts(x, y)
        h = ridge * (self.ridge[0] + self.ridge[1] * r[..., 0]) - crack * self.crack[1]
        h = h + ((r[..., 1] - 0.5) * ox + (r[..., 2] - 0.5) * oy) * self.tilt * 2
        if self.S is not None:
            s1, s2, _, _, _ = self.S.query(x, y)
            h = h - ss(0.003, 0.0, (s2 - s1) * 0.5) * self.sub_d * ss(0.02, 0.07, e)
        return h

    def band(self, x, y):
        return ss(0.2, 0.0, self.parts(x, y)[0])

    def masks(self, x, y):
        e, r, ox, oy, ridge, crack = self.parts(x, y)
        return ridge, crack, r[..., 3]

    def ridge_at(self, x, y):
        return float(self.parts(x, y)[4])

    def crack_at(self, x, y):
        return float(self.parts(x, y)[5])


def frac0(m, v):
    """a piece's own frame back from iloc() coordinates"""
    return v - m.floor(v + 0.5)


def leafshade(m, stops, rough, vein_k=0.25, decay=None, lighten=1.45):
    """a fallen leaf (frame from iloc): colour by its own random value and blotches, a lighter midrib and side veins
    slanting to the tip, browning patches (decay = (hex, amount)), bump from the veins"""
    lx, ly, _ = m.sep(m.loc)
    lx, ly = frac0(m, lx), frac0(m, ly)
    ay = m.abs(ly)
    midrib = m.smooth(0.0016, 0.0004, ay)
    vein = m.smooth(0.12, 0.0, m.abs(m.fract((lx * 0.8 - ay) * 170.0) - 0.5)) * m.smooth(0.001, 0.004, ay)
    blot = m.ln(35.0, 3).fac
    col = m.pal(m.clamp(m.var * 0.65 + (blot - 0.5) * 0.7 + 0.15), stops)
    if decay is not None:
        col = m.mixc(col, lin(decay[0]), m.smooth(0.5, 0.72, m.ln(14.0, 3, seed=4).fac) * decay[1])
    col = m.mixc(col, col * lighten, m.clamp(midrib * 0.7 + vein * vein_k))
    m.set(col, rough + blot * 0.1, bump=midrib * 0.5 + vein * 0.3 + m.ln(400.0, 2).fac * 0.2, bump_dist=0.0002)


@gset("ly_mineral", 4.2)
def ly_mineral(T, n):
    t = Tile("ly_mineral", T, seed=921, zr=(-0.04, 0.06))
    pl = Plates(T, 46, 21, warp=0.35, ridge=(0.008, 0.026), ridge_w=0.05, crack=(0.009, 0.02), tilt=0.03, sub=900, sub_d=0.0016)
    low, fine = pnoise(T, 256, 2.6, 28, fmin=1), pnoise(T, 512, 1.3, 24, fmin=30)

    def H(x, y):
        return pl.H(x, y) + (low.at(x, y) - 0.5) * 0.012 + (fine.at(x, y) - 0.5) * 0.0015
    t.ground = Ground(H)
    t.heightfield("crust", H, n=int(1300 * n), var=pl.band, loc=pl.masks)
    # hexagonal crystals crowding the pressure ridges, rose earth grains fallen into the open cracks
    crystals(t, "facet", int(7000 * n), (0.0012, 0.0045), (0.003, 0.014), pl.ridge_at, tilt=0.75, cluster=(2, 6), sides=(6, 6), tip=(0.2, 0.5), spread=1.2)
    grit(t, "grain", int(9000 * n), 0.001, 0.004, pl.crack_at, cuts=None, flat=(0.5, 0.8), lump=0.4, sink=(0.1, 0.4))
    m = GM(t, "crust")
    rid, crk, pid = m.sep(m.loc)
    a = m.tn(0.5, 3).fac * 0.6 + m.tn(0.05, 3, seed=2).fac * 0.4
    salt = m.pal(a, [(0.2, "#9cc9c0"), (0.55, "#b7dcd4"), (0.9, "#d2ebe5")])
    tq = m.pal(m.tn(0.03, 3, seed=6).fac * 0.7 + pid * 0.3, [(0.1, "#167a74"), (0.5, "#28968e"), (0.9, "#4ab3a8")])
    # the turquoise mineral comes up by capillarity and is left at the plate edges and in patches
    stain = m.clamp(m.smooth(0.5, 0.72, m.tn(0.35, 4, seed=5).fac) + m.var * m.smooth(0.3, 0.6, m.tn(0.12, 3, seed=8).fac))
    col = m.mixc(salt, tq, stain * 0.85)
    col = m.mixc(col, lin("#c99fa2"), m.smooth(0.62, 0.85, m.tn(0.7, 3, seed=7).fac) * 0.4 * (1 - stain))
    col = col * (0.9 + pid * 0.16)
    col = m.mixc(col, lin("#e2f5f1"), rid * 0.75)
    col = m.mixc(col, lin("#3a2026"), crk * 0.9)
    sp = m.tn(0.002, 1, seed=3).fac
    m.set(col, 0.55 - stain * 0.2 - rid * 0.3 + crk * 0.35 + sp * 0.1, bump=sp * 0.5 + m.tn(0.012, 3, seed=4).fac * 0.5, bump_dist=0.0005)
    c = GM(t, "facet")
    c.set(c.pal(c.var, [(0, "#86d9cf"), (0.6, "#bdeee6"), (1, "#ecfffb")]), 0.06)
    g = GM(t, "grain")
    g.set(g.pal(g.var, [(0, "#4a262c"), (1, "#7a4248")]), 0.85, bump=g.ln(300.0, 2).fac, bump_dist=0.0003)
    return t


@gset("ly_litter", 3.2)
def ly_litter(T, n):
    t = Tile("ly_litter", T, seed=931, zr=(-0.02, 0.05))
    low, mid, fine = pnoise(T, 256, 2.6, 31, fmin=1), pnoise(T, 512, 1.8, 32, fmin=5), pnoise(T, 512, 1.3, 33, fmin=40)

    def H(x, y):
        return (low.at(x, y) - 0.5) * 0.022 + (mid.at(x, y) - 0.5) * 0.006 + (fine.at(x, y) - 0.5) * 0.002
    t.ground = Ground(H)
    t.heightfield("soil", H, n=int(1100 * n))
    grit(t, "crumb", int(8000 * n), 0.001, 0.004, None, cuts=None, flat=(0.5, 0.8), lump=0.4, sink=(0.3, 0.6))
    roots(t, "root", int(450 * n), (0.15, 0.6), (0.0015, 0.005), wander=0.45)
    roots(t, "twig", int(260 * n), (0.05, 0.22), (0.001, 0.0028), wander=0.12, n=6, bury=0.05)
    drift = lambda x, y: 0.3 + 0.7 * ss(0.3, 0.6, mid.at(x, y))
    # old plum-brown leaves underneath, the pale crown leaves (white, cyan, lilac, browning to salmon) fallen on top,
    # a few dark teal broadleaf blades; seed pods and spore dust
    leaves(t, "leaf_old", int(7000 * n), (0.035, 0.11), drift, aspect=(0.35, 0.55), curl=(0.15, 0.6), lift=(0.001, 0.005))
    leaves(t, "leaf_pale", int(2300 * n), (0.04, 0.1), drift, aspect=(0.45, 0.75), curl=(0.35, 0.95), lift=(0.003, 0.01))
    leaves(t, "leaf_green", int(320 * n), (0.08, 0.18), None, aspect=(0.28, 0.4), curl=(0.2, 0.5), lift=(0.003, 0.008))
    spheres(t, "pod", int(300 * n), (0.003, 0.007), None, sink=(0.2, 0.4), sub=2, squash=(0.6, 0.8))
    spheres(t, "spore", int(6000 * n), (0.0008, 0.0018), lambda x, y: ss(0.55, 0.8, low.at(x, y)), sink=(0.0, 0.3))
    m = GM(t, "soil")
    a = m.tn(0.5, 3).fac * 0.5 + m.tn(0.04, 3, seed=2).fac * 0.5
    col = m.pal(a, [(0.2, "#2e161a"), (0.6, "#422227"), (1.0, "#55302f")])
    g = m.tn(0.002, 2, seed=3).fac
    m.set(col * (0.85 + g * 0.3), 0.85, bump=g, bump_dist=0.0004)
    c = GM(t, "crumb")
    c.set(c.pal(c.var, [(0, "#3e2125"), (1, "#5e3434")]), 0.9, bump=c.ln(300.0, 2).fac, bump_dist=0.0003)
    leafshade(GM(t, "leaf_old"), [(0, "#3a1a1f"), (0.35, "#56272b"), (0.65, "#683046"), (1.0, "#86483a")], 0.6, decay=("#2a1416", 0.6))
    leafshade(GM(t, "leaf_pale"), [(0, "#c9a7a0"), (0.3, "#dcbfb4"), (0.6, "#cfb2c8"), (0.85, "#a9cdca"), (1.0, "#e2b39c")], 0.5,
              vein_k=0.15, decay=("#c07a68", 0.8), lighten=1.12)
    leafshade(GM(t, "leaf_green"), [(0, "#173d38"), (0.5, "#235149"), (1, "#356a5e")], 0.42, vein_k=0.35)
    r = GM(t, "root")
    r.set(r.pal(r.var, [(0, "#3b1820"), (1, "#5e2d33")]), 0.7, bump=r.ln(200.0, 2).fac, bump_dist=0.0004)
    tw = GM(t, "twig")
    tw.set(tw.pal(tw.var * 0.6 + tw.ln(80.0, 2).fac * 0.4, [(0, "#4a3030"), (1, "#7d5a52")]), 0.75, bump=tw.ln(500.0, 2).fac, bump_dist=0.0003)
    pd = GM(t, "pod")
    pd.set(pd.pal(pd.var, [(0, "#5b2c3c"), (1, "#8a4e5a")]), 0.45, bump=pd.ln(600.0, 1).fac, bump_dist=0.0002)
    sp = GM(t, "spore")
    sp.set(sp.pal(sp.var, [(0, "#bfe8e2"), (1, "#e6fbf6")]), 0.5)
    return t


@gset("ly_rock", 7.0)
def ly_rock(T, n):
    """sandstone in beds of uneven thickness: resistant beds stand out as ledges, soft ones are recessed and
    honeycombed (tafoni); joints cross each bed at its own offsets (brickwork), fine laminations inside the beds"""
    t = Tile("ly_rock", T, seed=941, zr=(-0.14, 0.12))
    NBED = 14
    warp = pnoise(T, 256, 2.6, 41, fmin=1)
    cells = PVor(T, 26, 42)
    fine, pits = pnoise(T, 512, 1.7, 43, fmin=10), pnoise(T, 512, 1.6, 45, fmin=40)
    tafoni = PVor(T, 700, 44)

    def phase(x, y):
        ph = y / T * NBED + warp.at(x, y) * 1.6
        return ph + 0.4 * np.sin(ph * TAU / NBED * 3) + 0.15 * np.sin(ph * TAU / NBED * 5 + 1.3)

    def bed(x, y):
        ph = phase(x, y)
        layer = np.floor(ph)
        L = np.mod(layer, NBED)
        return ph - layer, L, np.mod(np.sin(L * 12.9898) * 43758.5453, 1.0), np.mod(np.sin(L * 78.233) * 12543.123, 1.0)

    def H(x, y):
        fr, L, h1, h2 = bed(x, y)
        hard = h1
        ledge = (ss(0.0, 0.1, fr) - ss(0.82, 1.0, fr)) * 0.03 * hard - (1 - hard) * 0.012
        lam = np.sin(fr * TAU * (3 + np.floor(h2 * 4))) * 0.0012
        jx = np.mod(x / T * 9 + h2 * 7.0 + (warp.at(x, y) - 0.5) * 0.4, 1.0)
        joint = -ss(0.014, 0.0, np.abs(jx - 0.5)) * 0.028 * (h1 > 0.25)
        d1, d2, idx, ox, oy = cells.query(x, y)
        frac = -ss(0.008, 0.0, (d2 - d1) * 0.5) * 0.03
        t1, t2, ti, _, _ = tafoni.query(x, y)
        hol = -np.sqrt(np.clip(1 - (t1 / 0.06) ** 2, 0, 1)) * 0.02 * (1 - hard) * (tafoni.rnd[ti][..., 0] > 0.35)
        return ledge + lam + joint + frac + hol + (fine.at(x, y) - 0.5) * 0.025 - ss(0.7, 0.9, pits.at(x, y)) * 0.004

    def masks(x, y):
        fr, L, h1, h2 = bed(x, y)
        return h1, h2, fr
    t.ground = Ground(H)
    t.heightfield("stone", H, n=int(1400 * n), loc=masks)
    m = GM(t, "stone")
    h1, h2, fr = m.sep(m.loc)
    a = m.tn(0.3, 3, seed=2).fac
    b2 = m.tn(0.08, 4, seed=8).fac
    col = m.pal(m.clamp(h2 * 0.3 + a * 0.45 + b2 * 0.35 - 0.05), [(0.0, "#5e3a4b"), (0.35, "#7a5264"), (0.65, "#916a78"), (1.0, "#a98590")])
    col = m.mixc(col, col * 0.78, m.smooth(0.85, 1.0, fr) * 0.5)                     # bed partings
    col = col * (0.96 + m.sin(fr * 40.0 + h2 * 9.0) * 0.025)                         # laminations
    hz = m.sep(m.P)[2]
    col = m.mixc(col, lin("#3d2030"), m.smooth(-0.015, -0.045, hz) * 0.55)          # shade in hollows and joints
    # desert varnish: dark streaks running down from the ledges, and pale lichen spots
    var_ = m.smooth(0.55, 0.8, m.tn(0.25, 3, seed=5, aspect=7.0).fac) * 0.45
    col = m.mixc(col, lin("#4a2a36"), var_)
    lv = m.tv(0.05, seed=6.0)
    lich = m.smooth(0.42, 0.3, lv.dist + m.tn(0.01, 2, seed=7).fac * 0.2) * m.smooth(0.82, 0.86, m.sep(lv.col)[0])
    col = m.mixc(col, lin("#cfd6c6"), lich * 0.7)
    g = m.tn(0.004, 2, seed=3).fac
    m.set(col * (0.9 + g * 0.2), 0.84 + g * 0.08 - var_ * 0.3, bump=g * 0.6 + m.tn(0.03, 3, seed=4).fac * 0.4, bump_dist=0.0012)
    return t


# ============================================================================================================ VERDANTIS
def rosettes(t, mat, count, region, L=(0.004, 0.009), k=(6, 9), w=(0.0008, 0.0014)):
    """star-moss shoots seen from above: a ring of short leaves round an upright stem"""
    def f(x, y, i):
        kk = t.r.randint(*k)
        a0 = t.r.uniform(0, TAU)
        ll = t.r.uniform(*L)
        z0 = t.ground.at(x, y) + ll * 0.5
        var = t.r.random()
        for j in range(kk):
            a = a0 + j * TAU / kk + t.r.uniform(-0.2, 0.2)
            d = np.array([math.cos(a), math.sin(a)])
            s = np.linspace(0, 1, 4)
            xy = np.array([x, y]) + np.outer(s * ll, d)
            z = z0 + ll * 0.35 * s - ll * 0.5 * s * s
            P = np.column_stack([xy, z])
            side = np.tile(np.array([-d[1], d[0], 0.0]), (4, 1))
            V, F = ribbon(P, t.r.uniform(*w) * (1 - s ** 1.4 * 0.8), side)
            t.piece(mat, V, F, var=var)
    return t.scatter(count, f, region)


@gset("vd_moss", 2.6)
def vd_moss(T, n):
    """moss mats of cushions of every size broken by wet gaps of black peat and water; sprigs, star-moss rosettes,
    fine grass and fallen needles"""
    t = Tile("vd_moss", T, seed=1101, zr=(-0.035, 0.07))
    cush = PVor(T, 520, 1)
    low, patch, fine = pnoise(T, 256, 2.4, 2, fmin=1), pnoise(T, 256, 2.0, 3, fmin=2), pnoise(T, 512, 1.4, 4, fmin=40)
    mat_ = lambda x, y: ss(0.36, 0.52, patch.at(x, y))

    def parts(x, y):
        d1, d2, idx, ox, oy = cush.query(x, y)
        r = cush.rnd[idx]
        rad = 0.03 + 0.1 * r[..., 0] ** 2
        dome = np.sqrt(np.clip(1 - (d1 / rad) ** 2, 0, 1)) * (0.005 + 0.22 * rad * (0.5 + r[..., 1]))
        return dome, (d2 - d1) * 0.5, r

    def H(x, y):
        dome, e, r = parts(x, y)
        k = mat_(x, y)
        top = np.maximum(dome, ss(0.0, 0.025, e) * 0.006)
        return k * top - 0.013 * (1 - k) - 0.004 + (low.at(x, y) - 0.5) * 0.02 + (fine.at(x, y) - 0.5) * 0.003 * k

    def masks(x, y):
        dome, e, r = parts(x, y)
        return r[..., 2], ss(0.0, 0.03, dome), r[..., 3]
    t.ground = Ground(H)
    t.heightfield("moss", H, n=int(1300 * n), var=mat_, loc=masks)
    on = lambda x, y: mat_(x, y)
    gap = lambda x, y: 1 - mat_(x, y)
    blades(t, "sprig", int(120000 * n), (0.004, 0.012), (0.0007, 0.0013), on, upright=(0.6, 1.0), droop=0.35, lift=(0, 0), n=4, wtip=0.3)
    rosettes(t, "star", int(3500 * n), lambda x, y: mat_(x, y) * ss(0.4, 0.7, patch.at(x, y)))
    blades(t, "grass", int(4000 * n), (0.04, 0.12), (0.0012, 0.0025), None, upright=(0.5, 0.9), droop=0.7, lift=(0, 0), n=7)
    blades(t, "needle", int(3000 * n), (0.015, 0.04), (0.0008, 0.0012), lambda x, y: 0.2 + 0.8 * gap(x, y), lift=(0.0003, 0.001), curl=0.05)
    m = GM(t, "moss")
    hz = m.sep(m.P)[2]
    cr, top, cr2 = m.sep(m.loc)
    k = m.var
    a = m.tn(0.35, 3).fac * 0.4 + m.tn(0.05, 3, seed=2).fac * 0.3 + cr * 0.3
    col = m.pal(a, [(0.15, "#13291f"), (0.45, "#1d3d2e"), (0.75, "#2b5438"), (1.0, "#46683a")])
    col = m.mixc(col, lin("#5b6a3a"), top * 0.35 * m.smooth(0.4, 0.7, m.tn(0.2, 3, seed=4).fac))   # sunlit tops
    col = m.mixc(col, lin("#3a3424"), m.smooth(0.72, 0.9, cr2) * 0.6)                              # dying cushions
    cells = m.tv(0.0035)
    fl = m.smooth(0.0, 0.5, cells.dist)
    col = col * (0.75 + fl * 0.35)
    wet = (1 - k)
    peat = m.pal(m.tn(0.05, 3, seed=6).fac, [(0.2, "#1a1812"), (0.8, "#2a261c")])
    col = m.mixc(col, peat, wet * 0.9)
    pud = m.smooth(-0.013, -0.017, hz) * wet * m.smooth(0.4, 0.6, m.tn(0.3, 2, seed=7).fac)
    col = m.mixc(col, lin("#0a0d0b"), pud)
    m.set(col, 0.78 - wet * 0.45 - pud * 0.3, bump=fl * 0.7 * k + m.tn(0.003, 2, seed=3).fac * 0.3, bump_dist=0.001)
    s = GM(t, "sprig")
    s.set(s.pal(s.var * 0.7 + s.ln(30.0, 2).fac * 0.3, [(0, "#18342a"), (0.5, "#2a5244"), (0.85, "#3f6a4a"), (1, "#7a8f55")]), 0.7)
    st = GM(t, "star")
    st.set(st.pal(st.var, [(0, "#2c5a36"), (0.6, "#3f7240"), (1, "#7a8a3e")]), 0.55)
    g = GM(t, "grass")
    g.set(g.pal(g.var, [(0, "#233f32"), (0.7, "#3c6450"), (1, "#6a6f44")]), 0.6)
    nd = GM(t, "needle")
    nd.set(nd.pal(nd.var, [(0, "#3a2c1c"), (1, "#6a5434")]), 0.6)
    return t


@gset("vd_mud", 3.2)
def vd_mud(T, n):
    """peat bog: brown-black peat with raised crumbs, standing water in the hollows with an algae film at its edge
    and duckweed and bubbles on it, fallen twigs and fronds"""
    t = Tile("vd_mud", T, seed=1111, zr=(-0.015, 0.03))
    low, mid, fine = pnoise(T, 256, 2.6, 11, fmin=1), pnoise(T, 512, 1.6, 12, fmin=8), pnoise(T, 512, 1.2, 13, fmin=60)
    WL = -0.002

    def raw(x, y):
        return (low.at(x, y) - 0.5) * 0.026 + (mid.at(x, y) - 0.5) * 0.008

    def H(x, y):
        r = raw(x, y)
        return np.maximum(r + (fine.at(x, y) - 0.5) * 0.003 * ss(WL, WL + 0.004, r), WL)
    water = lambda x, y: ss(WL + 0.0004, WL - 0.0008, raw(x, y))
    shore = lambda x, y: ss(WL + 0.004, WL + 0.0004, raw(x, y))
    t.ground = Ground(H)
    t.heightfield("peat", H, n=int(1100 * n), var=water, loc=lambda x, y: (shore(x, y), ss(WL - 0.0005, WL - 0.008, raw(x, y)), mid.at(x, y)))
    dry = lambda x, y: 1 - water(x, y)
    grit(t, "crumb", int(14000 * n), 0.002, 0.008, lambda x, y: dry(x, y) * ss(0.45, 0.62, low.at(x, y)), cuts=None, flat=(0.4, 0.7), lump=0.45, sink=(0.3, 0.6))
    grit(t, "pebble", int(260 * n), 0.006, 0.02, dry, cuts=(0, 2), flat=(0.5, 0.7), lump=0.15, sink=(0.5, 0.75), sub=2)
    roots(t, "twig", int(350 * n), (0.06, 0.3), (0.0012, 0.004), None, wander=0.15, n=7, bury=0.1)
    blades(t, "frond", int(600 * n), (0.05, 0.16), (0.003, 0.007), None, lift=(0.0005, 0.002), curl=0.3)
    leaves(t, "duckweed", int(9000 * n), (0.003, 0.006), lambda x, y: water(x, y) * ss(WL - 0.004, WL, raw(x, y)) * ss(0.5, 0.7, mid.at(x, y)), aspect=(0.7, 0.95), curl=(0.0, 0.1), lift=(0.0001, 0.0004), tilt=0.02)
    spheres(t, "bubble", int(2500 * n), (0.0008, 0.003), lambda x, y: water(x, y) * 0.5, sink=(0.4, 0.6))
    m = GM(t, "peat")
    hz = m.sep(m.P)[2]
    wet = m.var
    shr, deep, md = m.sep(m.loc)
    a = m.tn(0.4, 3).fac * 0.6 + m.tn(0.04, 3, seed=2).fac * 0.4
    col = m.pal(a, [(0.2, "#211d16"), (0.6, "#30291f"), (1.0, "#433929")])
    damp = m.smooth(0.004, -0.001, hz)
    col = m.mixc(col, col * 0.45, damp * 0.7)
    algae = shr * m.smooth(0.4, 0.6, m.tn(0.08, 3, seed=5).fac)
    col = m.mixc(col, lin("#34421f"), algae * 0.7)
    wcol = m.mixc(lin("#151a14"), lin("#080b0a"), deep)
    col = m.mixc(col, m.mixc(wcol, lin("#2b3a1c"), algae * 0.6), wet)
    g = m.tn(0.002, 2, seed=3).fac
    m.set(col * (0.88 + g * 0.24 * (1 - wet)), 0.78 - damp * 0.45 - wet * 0.3 + algae * 0.3 * wet, bump=g * (1 - wet), bump_dist=0.0004)
    c = GM(t, "crumb")
    c.set(c.pal(c.var, [(0, "#2a241b"), (1, "#4a3f2e")]), 0.75, bump=c.ln(300.0, 2).fac, bump_dist=0.0003)
    p = GM(t, "pebble")
    p.set(p.pal(p.var, [(0, "#2c302d"), (1, "#4a4c46")]), 0.3)
    tw = GM(t, "twig")
    tw.set(tw.pal(tw.var * 0.6 + tw.ln(80.0, 2).fac * 0.4, [(0, "#2a2219"), (1, "#54452f")]), 0.55, bump=tw.ln(500.0, 2).fac, bump_dist=0.0003)
    f = GM(t, "frond")
    f.set(f.pal(f.var, [(0, "#1c2a21"), (0.6, "#2f3f2f"), (1, "#4a4a2c")]), 0.45, bump=f.ln(300.0, 1).fac, bump_dist=0.0002)
    leafshade(GM(t, "duckweed"), [(0, "#36602e"), (0.6, "#4c7a34"), (1, "#6d9440")], 0.3, vein_k=0.0, lighten=1.1)
    b = GM(t, "bubble")
    b.set(b.pal(b.var, [(0, "#2a3330"), (1, "#5a6660")]), 0.02)
    return t


@gset("vd_roots", 3.0)
def vd_roots(T, n):
    """a mat of interwoven roots over peat: big barked roots arching out of the ground (cypress knees), fine rootlets,
    moss on the upper sides, fallen fronds"""
    t = Tile("vd_roots", T, seed=1121, zr=(-0.02, 0.06))
    low, fine = pnoise(T, 256, 2.6, 21, fmin=1), pnoise(T, 512, 1.3, 22, fmin=40)

    def H(x, y):
        return (low.at(x, y) - 0.5) * 0.02 + (fine.at(x, y) - 0.5) * 0.002
    t.ground = Ground(H)
    t.heightfield("peat", H, n=int(1000 * n))
    grit(t, "crumb", int(6000 * n), 0.0015, 0.005, None, cuts=None, flat=(0.4, 0.7), lump=0.45, sink=(0.3, 0.6))
    roots(t, "root", int(700 * n), (0.3, 1.2), (0.004, 0.016), wander=0.35, n=20, bury=0.25, arch=1.0, segs=8)
    roots(t, "root2", int(2200 * n), (0.1, 0.4), (0.001, 0.003), wander=0.6, n=10, bury=0.2)
    blades(t, "frond", int(1400 * n), (0.08, 0.25), (0.004, 0.012), lift=(0.002, 0.008), curl=0.4)
    m = GM(t, "peat")
    a = m.tn(0.4, 3).fac * 0.6 + m.tn(0.04, 3, seed=2).fac * 0.4
    m.set(m.pal(a, [(0.2, "#16140f"), (0.6, "#221e16"), (1, "#30291d")]), 0.62, bump=m.tn(0.003, 2).fac, bump_dist=0.0004)
    c = GM(t, "crumb")
    c.set(c.pal(c.var, [(0, "#241f17"), (1, "#3e3426")]), 0.8)
    r = GM(t, "root")
    k = r.ln(40.0, 3).fac
    bark = r.pal(r.var * 0.6 + k * 0.4, [(0, "#3a3726"), (0.4, "#4a4630"), (0.7, "#6e6a52"), (1, "#7d7a68")])
    ridges = r.ln(260.0, 2).fac
    bark = bark * (0.8 + ridges * 0.35)
    col, amt = topdust(r, bark, "#2f5a34", 0.85, edge=(0.45, 0.85), scale=25.0)               # moss on the upper sides
    r.set(col, 0.62 + amt * 0.2, bump=ridges * 0.6 * (1 - amt) + r.ln(60.0, 2).fac * 0.4 + amt * r.ln(900.0, 1).fac * 0.4, bump_dist=0.0006)
    r2 = GM(t, "root2")
    r2.set(r2.pal(r2.var, [(0, "#2a2a20"), (1, "#5a5845")]), 0.6)
    f = GM(t, "frond")
    f.set(f.pal(f.var * 0.7 + f.ln(20.0, 2).fac * 0.3, [(0, "#162a20"), (0.5, "#1f3a2e"), (0.8, "#2e4a38"), (1, "#4a4a30")]), 0.45,
          bump=f.ln(300.0, 1).fac, bump_dist=0.0003)
    return t


@gset("vd_spore", 2.4)
def vd_spore(T, n):
    """teal-black soil laced with white mycelium, drifts of yellow and cyan spore powder, troops of small capped
    fungi and puffballs"""
    t = Tile("vd_spore", T, seed=1131, zr=(-0.02, 0.05))
    low, drift, fine = pnoise(T, 256, 2.6, 31, fmin=1), pnoise(T, 256, 2.2, 32, fmin=2), pnoise(T, 512, 1.3, 33, fmin=40)

    def H(x, y):
        return (low.at(x, y) - 0.5) * 0.02 + (fine.at(x, y) - 0.5) * 0.002
    dr = lambda x, y: ss(0.5, 0.75, drift.at(x, y))
    dc = lambda x, y: ss(0.62, 0.82, 1 - drift.at(x, y))
    t.ground = Ground(H)
    t.heightfield("soil", H, n=int(1000 * n), var=dr, loc=lambda x, y: (dc(x, y), low.at(x, y), 0.0))
    grit(t, "crumb", int(14000 * n), 0.0008, 0.003, None, cuts=None, flat=(0.4, 0.7), lump=0.45, sink=(0.3, 0.6))
    roots(t, "hypha", int(5000 * n), (0.03, 0.14), (0.0003, 0.0007), None, wander=0.9, n=8, bury=0.3, segs=4)
    spheres(t, "spore_y", int(16000 * n), (0.0006, 0.0016), dr, sink=(0.0, 0.3))
    spheres(t, "spore_c", int(7000 * n), (0.0006, 0.0015), dc, sink=(0.0, 0.3))
    spheres(t, "puff", int(500 * n), (0.003, 0.009), lambda x, y: 0.3 + 0.7 * dr(x, y), sink=(0.2, 0.4), sub=2, squash=(0.6, 0.85))

    def troop(x, y, i):
        for j in range(t.r.randint(3, 9)):
            px, py = x + t.r.gauss(0, 0.02), y + t.r.gauss(0, 0.02)
            h = t.r.uniform(0.005, 0.02)
            r = h * t.r.uniform(0.35, 0.65)
            V, F = tube(np.array([[0, 0, 0], [0, 0, h * 0.5], [0, 0, h]]), [r * 0.22, r * 0.2, r * 0.18], 6)
            t.place("stalk", V, F, px, py, R=yaw_mat(t.r.uniform(0, TAU)))
            Vc, Fc = ico(2)
            Vc = Vc * np.array([r, r, r * t.r.uniform(0.4, 0.6)])
            Vc[:, 2] = np.maximum(Vc[:, 2], -r * 0.1)
            loc = iloc(t, Vc / r * 0.01)                               # cap frame in hundredths of its radius
            t.place("cap", Vc + np.array([0, 0, h]), Fc, px, py, R=rot_mat(t.rng, 0.25), loc=loc)
    t.scatter(int(500 * n), troop, lambda x, y: 0.4 + 0.6 * dr(x, y))
    m = GM(t, "soil")
    yel = m.var
    cyn, lw, _ = m.sep(m.loc)
    a = m.tn(0.4, 3).fac * 0.6 + m.tn(0.04, 3, seed=2).fac * 0.4
    col = m.pal(a, [(0.2, "#0d1816"), (0.6, "#16262a"), (1, "#22362f")])
    pw = m.tn(0.004, 3, seed=4).fac * 0.6 + m.tn(0.03, 3, seed=5).fac * 0.4
    col = m.mixc(col, lin("#a99c4e"), yel * m.smooth(0.5, 0.75, pw) * 0.6)
    col = m.mixc(col, lin("#4a9f92"), cyn * m.smooth(0.52, 0.78, pw) * 0.5)
    g = m.tn(0.002, 2, seed=3).fac
    m.set(col * (0.86 + g * 0.28), 0.8, bump=g, bump_dist=0.0004)
    c = GM(t, "crumb")
    c.set(c.pal(c.var, [(0, "#12201d"), (1, "#24342e")]), 0.85)
    h = GM(t, "hypha")
    h.set(h.pal(h.var, [(0, "#b9bcae"), (1, "#e6e6da")]), 0.7)
    y = GM(t, "spore_y")
    y.set(y.pal(y.var, [(0, "#cfc25e"), (1, "#efe58e")]), 0.55)
    c2 = GM(t, "spore_c")
    c2.set(c2.pal(c2.var, [(0, "#4fc9b5"), (1, "#97f0e0")]), 0.5)
    pf = GM(t, "puff")
    pf.set(pf.pal(pf.var * 0.7 + pf.ln(400.0, 2).fac * 0.3, [(0, "#9a8f6a"), (0.6, "#c9bd8c"), (1, "#e2d8ae")]), 0.7, bump=pf.ln(900.0, 1).fac, bump_dist=0.0002)
    st = GM(t, "stalk")
    st.set(st.pal(st.var, [(0, "#c9c49a"), (1, "#e4e0bc")]), 0.6)
    cp = GM(t, "cap")
    cx, cy, _ = cp.sep(cp.loc)
    rr = cp.length(cp.vec(frac0(cp, cx), frac0(cp, cy), 0.0)) * 100.0               # 0 at the centre, 1 at the rim
    base = cp.pal(cp.var, [(0, "#2f9c8c"), (0.35, "#5ab8a0"), (0.7, "#c9b85a"), (1, "#d8a04a")])
    col = cp.mixc(base * 0.55, base, cp.smooth(0.0, 0.5, rr))                            # darker umbo
    col = cp.mixc(col, lin("#efe9c8"), cp.smooth(0.75, 1.0, rr) * 0.6)                     # pale margin
    spots = cp.smooth(0.25, 0.15, cp.tv(0.004, seed=3.0).dist) * cp.smooth(0.3, 0.9, rr) * cp.smooth(0.6, 0.65, cp.var)
    col = cp.mixc(col, lin("#f4f0de"), spots)
    cp.set(col, 0.35, bump=spots * 0.5 + cp.ln(500.0, 1).fac * 0.3, bump_dist=0.0002)
    return t


@gset("vd_rock", 6.0)
def vd_rock(T, n):
    """wet grey-green rock in jointed rounded blocks: moss growing for real in the joints and hollows, pale lichen
    rosettes on the dry tops, dark water streaks"""
    t = Tile("vd_rock", T, seed=1141, zr=(-0.12, 0.12))
    big, mid = PVor(T, 30, 41), PVor(T, 260, 45)
    wx, wy = pnoise(T, 256, 2.4, 46, fmin=2), pnoise(T, 256, 2.4, 47, fmin=2)
    low, fine, mossn = pnoise(T, 256, 2.6, 42, fmin=1), pnoise(T, 512, 1.8, 43, fmin=8), pnoise(T, 256, 2.0, 48, fmin=3)

    def parts(x, y):
        u, v = x + (wx.at(x, y) - 0.5) * 0.5, y + (wy.at(x, y) - 0.5) * 0.5
        d1, d2, idx, ox, oy = big.query(u, v)
        return (d2 - d1) * 0.5, big.rnd[idx]

    def H(x, y):
        e, r = parts(x, y)
        block = np.sqrt(np.clip(e / 0.22, 0, 1)) * 0.06 + (r[..., 0] - 0.5) * 0.03
        joint = -ss(0.016, 0.0, e) * 0.03
        m1, m2, _, _, _ = mid.query(x, y)
        fr = -ss(0.004, 0.0, (m2 - m1) * 0.5) * 0.006 * (fine.at(x, y) > 0.5)
        return block + joint + fr + (low.at(x, y) - 0.5) * 0.05 + (fine.at(x, y) - 0.5) * 0.012

    def moss(x, y):
        e, r = parts(x, y)
        return np.clip(ss(0.1, 0.02, e) * 0.9 + ss(0.45, 0.3, low.at(x, y)) * 0.8, 0, 1) * ss(0.3, 0.55, mossn.at(x, y))
    t.ground = Ground(H)
    t.heightfield("stone", H, n=int(1300 * n), var=moss)
    blades(t, "sprig", int(110000 * n), (0.004, 0.011), (0.0007, 0.0013), lambda x, y: ss(0.25, 0.6, moss(x, y)), upright=(0.55, 1.0), droop=0.35, lift=(0, 0), n=4, wtip=0.3)
    rosettes(t, "star", int(1500 * n), lambda x, y: ss(0.5, 0.8, moss(x, y)))
    m = GM(t, "stone")
    hz = m.sep(m.P)[2]
    mo = m.var
    a = m.tn(0.6, 3).fac * 0.5 + m.tn(0.05, 3, seed=2).fac * 0.5
    col = m.pal(a, [(0.2, "#2b302d"), (0.6, "#3e4541"), (1.0, "#565d57")])
    col = m.mixc(col, lin("#4a4636"), m.smooth(0.6, 0.8, m.tn(0.4, 3, seed=10).fac) * 0.45)          # iron-brown stains
    col = col * (0.85 + m.tn(0.012, 3, seed=11).fac * 0.3)
    streak = m.smooth(0.55, 0.78, m.tn(0.18, 3, seed=9, aspect=6.0).fac)
    col = m.mixc(col, lin("#151a17"), streak * 0.6)
    mcol = m.pal(m.tn(0.02, 3, seed=4).fac, [(0, "#14281b"), (1, "#2a4e32")])
    col = m.mixc(col, mcol, m.smooth(0.15, 0.4, mo))
    # lichen rosettes on the dry upper faces: lobed pale discs with darker centres
    lv = m.tv(0.09)
    lr, lg, lb = m.sep(lv.col)
    lob = lv.dist + (m.tn(0.006, 3, seed=5).fac - 0.5) * 0.55 + (m.tn(0.02, 2, seed=15).fac - 0.5) * 0.3
    pick = m.smooth(0.55, 0.6, lr) * (1 - m.smooth(0.05, 0.25, mo)) * m.smooth(-0.02, 0.01, hz)
    rr = lb * 0.3 + 0.18                                                       # each rosette its own size
    lich = m.smooth(rr + 0.06, rr - 0.04, lob) * pick
    lcol = m.pal(lg, [(0, "#7f8a74"), (0.5, "#9aa385"), (1, "#a9a578")])
    col = m.mixc(col, m.mixc(lcol * 0.7, lcol, m.smooth(0.05, 0.25, lv.dist)), lich * 0.7)
    g = m.tn(0.003, 2, seed=6).fac
    m.set(col * (0.9 + g * 0.2), 0.3 + streak * -0.15 + mo * 0.5 + lich * 0.45 + g * 0.1,
          bump=g * 0.5 + lich * 0.35 + m.tn(0.02, 3, seed=7).fac * 0.3, bump_dist=0.0008)
    s = GM(t, "sprig")
    s.set(s.pal(s.var * 0.7 + s.ln(30.0, 2).fac * 0.3, [(0, "#18342a"), (0.5, "#2a5244"), (0.85, "#3f6a4a"), (1, "#6f8a50")]), 0.7)
    st = GM(t, "star")
    st.set(st.pal(st.var, [(0, "#2c5a36"), (0.6, "#3f7240"), (1, "#748a40")]), 0.55)
    return t


# ============================================================================================================ NIVALITH
@gset("nv_ice", 5.0)
def nv_ice(T, n):
    """wind-polished blue glacier ice: sun-cup scallops with sharp rims, white fracture planes seen through the clear
    ice with a bluer halo, bands of trapped bubbles, cryoconite holes with dark sediment, frost and thin snow"""
    t = Tile("nv_ice", T, seed=1401, zr=(-0.03, 0.02))
    low, fine = pnoise(T, 256, 2.6, 1, fmin=1), pnoise(T, 512, 1.4, 6, fmin=30)
    cups, frac, holes = PVor(T, 160, 2), PVor(T, 26, 4), PVor(T, 140, 5)
    wx, wy, gate = pnoise(T, 256, 2.4, 7, fmin=2), pnoise(T, 256, 2.4, 8, fmin=2), pnoise(T, 256, 2.0, 9, fmin=2)

    def fparts(x, y):
        u, v = x + (wx.at(x, y) - 0.5) * 0.6, y + (wy.at(x, y) - 0.5) * 0.6
        d1, d2, _, _, _ = frac.query(u, v)
        e = (d2 - d1) * 0.5
        g = ss(0.42, 0.58, gate.at(x, y))
        return ss(0.004, 0.0, e) * g, ss(0.06, 0.0, e) * g

    def hole(x, y):
        d1, d2, idx, ox, oy = holes.query(x, y)
        r = holes.rnd[idx]
        rad = 0.008 + 0.022 * r[..., 0]
        return np.where(r[..., 1] > 0.78, ss(rad, rad * 0.6, d1), 0.0)

    def cupe(x, y):
        u, v = x + (wx.at(x, y) - 0.5) * 0.35, y + (wy.at(x, y) - 0.5) * 0.35
        d1, d2, idx, ox, oy = cups.query(u * 0.8, v)                      # stretched a little along x (the sun's path)
        return d1, (d2 - d1) * 0.5

    def H(x, y):
        line, halo = fparts(x, y)
        d1, e = cupe(x, y)
        dish = -ss(0.0, 0.16, e) * 0.012                                    # sun cups: shallow dishes, rounded rims
        return dish + (low.at(x, y) - 0.5) * 0.012 + (fine.at(x, y) - 0.5) * 0.0008 - line * 0.0015 - hole(x, y) * 0.012

    def masks(x, y):
        line, halo = fparts(x, y)
        return line, halo, ss(0.09, 0.0, cupe(x, y)[1])
    t.ground = Ground(H)
    t.heightfield("ice", H, n=int(1300 * n), var=hole, loc=masks)
    m = GM(t, "ice")
    line, halo, rim = m.sep(m.loc)
    ho = m.var
    a = m.tn(1.4, 3).fac * 0.55 + m.tn(0.25, 3, seed=2).fac * 0.3 + m.tn(0.04, 3, seed=15).fac * 0.15
    # clear blue ice where it is dense and polished, milky white where it holds air: by a broad field, not per cup
    col = m.pal(a, [(0.15, "#6a7db4"), (0.45, "#8193c6"), (0.7, "#a2b1d9"), (0.95, "#c9d2ec")])
    col = m.mixc(col, lin("#d7ddef"), rim * 0.35)                                         # the weathered crust on the cups' rims
    # bubble foliation: streams of tiny white bubbles in parallel bands, cut obliquely by the surface
    band = m.smooth(0.6, 0.8, m.tn(0.6, 3, seed=11, aspect=0.25).fac)
    bv = m.tv(0.005, seed=12.0)
    specks = m.smooth(0.3, 0.12, bv.dist) * m.smooth(0.55, 0.7, m.sep(bv.col)[0])
    col = m.mixc(col, lin("#dfe6f8"), band * (0.12 + specks * 0.5))
    cd = rim
    col = m.mixc(col, lin("#7a97e4"), halo * 0.35)
    col = m.mixc(col, lin("#eef2fe"), line * 0.85)
    col = m.mixc(col, lin("#2b2833"), ho * 0.85)
    fro = m.smooth(0.55, 0.8, m.tn(0.4, 2, seed=7).fac * 0.5 + m.tn(0.06, 2, seed=8).fac * 0.5) * (0.3 + cd * 0.7)
    snow = m.smooth(0.42, 0.3, m.tn(1.2, 3, seed=13).fac) * m.smooth(0.3, 0.6, m.tn(0.05, 3, seed=14).fac)
    cov = m.clamp(fro * 0.7 + snow)
    col = m.mixc(col, lin("#e6e8f5"), cov)
    m.set(col, 0.04 + fro * 0.45 + snow * 0.65 + ho * 0.2 + cd * 0.15 + m.smooth(0.6, 0.9, a) * 0.1,
          bump=m.tn(0.02, 3, seed=9).fac * 0.25 + cov * m.tn(0.002, 2, seed=10).fac * 0.6 + line * 0.3, bump_dist=0.0004)
    return t


@gset("nv_crust", 5.5)
def nv_crust(T, n):
    """salt-and-frost crust: warped plates with pressure ridges furred with hoarfrost needles, open cracks with dark
    wind-blown grit, frost feathers spreading over the plates"""
    t = Tile("nv_crust", T, seed=1411, zr=(-0.04, 0.07))
    pl = Plates(T, 64, 11, warp=0.4, ridge=(0.012, 0.028), ridge_w=0.055, crack=(0.008, 0.02), tilt=0.03, sub=1300, sub_d=0.0018, ridge_frac=0.6)
    low, fine = pnoise(T, 256, 2.6, 15, fmin=1), pnoise(T, 512, 1.3, 14, fmin=30)

    def H(x, y):
        return pl.H(x, y) + (low.at(x, y) - 0.5) * 0.012 + (fine.at(x, y) - 0.5) * 0.0018
    t.ground = Ground(H)
    t.heightfield("salt", H, n=int(1300 * n), var=pl.band, loc=pl.masks)
    crystals(t, "frost", int(18000 * n), (0.0005, 0.0015), (0.004, 0.016), pl.ridge_at, sides=(3, 6), tilt=0.9, cluster=(2, 6), tip=(0.3, 0.6))
    crystals(t, "frost", int(4000 * n), (0.002, 0.006), (0.0006, 0.0012), None, sides=(6, 6), tilt=1.2, tip=(0.0, 0.1))
    grit(t, "grit", int(6000 * n), 0.001, 0.004, pl.crack_at, cuts=(3, 5), flat=(0.5, 0.8), sink=(0.1, 0.4))
    m = GM(t, "salt")
    rid, crk, pid = m.sep(m.loc)
    a = m.tn(0.6, 3).fac * 0.6 + m.tn(0.05, 3, seed=2).fac * 0.4
    col = m.pal(a, [(0.15, "#b9b4d0"), (0.5, "#d0cde2"), (0.85, "#e6e5f3")])
    col = col * (0.93 + pid * 0.1)
    col = m.mixc(col, lin("#a6a6c8"), m.var * 0.35 * m.smooth(0.4, 0.7, m.tn(0.1, 3, seed=8).fac))   # refrozen melt at the edges
    f1, f2 = m.tv(0.03, "DISTANCE_TO_EDGE", seed=5.0), m.tv(0.008, "DISTANCE_TO_EDGE", seed=6.0)
    feather = m.clamp(m.smooth(0.05, 0.0, f1.dist) + m.smooth(0.08, 0.0, f2.dist) * 0.6) * m.smooth(0.45, 0.7, m.tn(0.3, 3, seed=7).fac)
    col = m.mixc(col, lin("#f6f7ff"), feather * 0.6)
    col = m.mixc(col, lin("#f1f2fe"), rid * 0.6)
    col = m.mixc(col, lin("#4a4866"), crk * 0.85)
    sp = m.tn(0.0015, 1, seed=3).fac
    m.set(col, 0.5 + sp * 0.2 - rid * 0.25 - feather * 0.15 + crk * 0.3, bump=sp * 0.5 + feather * 0.3 + m.tn(0.01, 3, seed=4).fac * 0.3, bump_dist=0.0005)
    f = GM(t, "frost")
    f.set(f.pal(f.var, [(0, "#e4e8f8"), (1, "#ffffff")]), 0.1)
    g = GM(t, "grit")
    g.set(g.pal(g.var, [(0, "#2a2733"), (1, "#4a4558")]), 0.6)
    return t


@gset("nv_sand", 3.0)
def nv_sand(T, n):
    """lilac silica sand in wind ripples. As in real aeolian ripples the coarse dark grains (volcanic glass) ride the
    crests and the troughs hold the finer paler sand; the crests are sinuous and break into Y-junctions (phase
    defects), the ripples fade out over smoother patches, glinting crystal grains everywhere"""
    t = Tile("nv_sand", T, seed=1421, zr=(-0.015, 0.02))
    low, warp, fine = pnoise(T, 256, 2.6, 21, fmin=1), pnoise(T, 256, 2.3, 22, fmin=1), pnoise(T, 512, 1.0, 23, fmin=80)
    dA, dB, gate = pnoise(T, 256, 2.4, 24, fmin=2), pnoise(T, 256, 2.4, 25, fmin=2), pnoise(T, 256, 2.0, 26, fmin=1)

    def phase(x, y):
        # winding of the angle of (dA, dB) adds one crest around each point where both cross 0.5: a bifurcation
        return (x / T * 19 + warp.at(x, y) * 1.7 + np.arctan2(dA.at(x, y) - 0.5, dB.at(x, y) - 0.5) / TAU) % 1.0

    def rip(x, y):
        ph = phase(x, y)
        up = np.where(ph < 0.7, ph / 0.7, (1 - ph) / 0.3)
        return 0.014 * (0.3 + 0.7 * ss(0.3, 0.65, gate.at(x, y))) * (up * up * (3 - 2 * up) - 0.5)

    def H(x, y):
        return (low.at(x, y) - 0.5) * 0.01 + rip(x, y) + (fine.at(x, y) - 0.5) * 0.0012
    crest = lambda x, y: ss(0.0015, 0.0045, rip(x, y))
    t.ground = Ground(H)
    t.heightfield("sand", H, n=int(1300 * n), var=crest)
    grit(t, "glass", int(70000 * n), 0.0006, 0.0022, lambda x, y: 0.06 + 0.94 * crest(x, y), cuts=(3, 6))
    grit(t, "grain", int(30000 * n), 0.0005, 0.0014, None, cuts=(2, 4))
    grit(t, "glass", int(900 * n), 0.003, 0.009, None, cuts=(3, 6), power=2.5)
    crystals(t, "glint", int(4000 * n), (0.0005, 0.0012), (0.001, 0.003), None, tilt=1.2)
    m = GM(t, "sand")
    cr = m.var
    a = m.tn(0.5, 3).fac * 0.6 + m.tn(0.05, 3, seed=2).fac * 0.4
    col = m.pal(a, [(0.15, "#b0a7bf"), (0.55, "#c6bed3"), (0.9, "#dcd6e4")])
    col = m.mixc(col, m.pal(m.tn(0.9, 2, seed=5).fac, [(0, "#9f97b0"), (1, "#bfb6c9")]), m.smooth(0.55, 0.8, m.tn(1.1, 3, seed=6).fac) * 0.5)
    col = m.mixc(col, lin("#776d8a"), cr * 0.42)
    g = m.tn(0.0012, 1, seed=3).fac
    m.set(col * (0.88 + g * 0.24), 0.85 - g * 0.1, bump=g * 0.7 + m.tn(0.006, 2, seed=4).fac * 0.3, bump_dist=0.0003)
    gl = GM(t, "glass")
    gl.set(gl.pal(gl.var, [(0, "#221e2b"), (0.6, "#3a3346"), (1, "#5a5068")]), 0.08)
    gr = GM(t, "grain")
    gr.set(gr.pal(gr.var, [(0, "#a79fb6"), (0.7, "#cfc8da"), (1, "#ece8f2")]), 0.6)
    gi = GM(t, "glint")
    gi.set(gi.pal(gi.var, [(0, "#e8e6f2"), (1, "#ffffff")]), 0.04)
    return t


def rime(m, base, k=0.85):
    """rime on the windward (+x) upper faces of a piece, patchy; returns (colour, amount)"""
    nx, _, nz = m.sep(m.N)
    amt = m.smooth(0.5, 0.9, nz) * m.clamp(nx * 0.8 + 0.45) * m.smooth(0.45, 0.65, m.ln(40.0, 3, seed=5).fac) * k
    return m.mixc(base, lin("#e3e6f2"), amt), amt


@gset("nv_scree", 2.6)
def nv_scree(T, n):
    """volcanic scree: angular obsidian (glossy, conchoidal) and matte basalt of every size over lilac-grey grit,
    a few pale pumice clasts, rime on the windward upper faces"""
    t = Tile("nv_scree", T, seed=1431, zr=(-0.02, 0.09))
    low, fine = pnoise(T, 256, 2.6, 31, fmin=1), pnoise(T, 512, 1.3, 32, fmin=40)

    def H(x, y):
        return (low.at(x, y) - 0.5) * 0.02 - 0.005 + (fine.at(x, y) - 0.5) * 0.002
    t.ground = Ground(H)
    t.heightfield("fines", H, n=int(900 * n))
    grit(t, "grain", int(40000 * n), 0.0008, 0.003, None, cuts=(2, 4))
    grit(t, "obsidian", int(1200 * n), 0.02, 0.06, None, cuts=(5, 9), flat=(0.45, 0.75), power=1.6, lump=0.08, sink=(0.15, 0.35))
    grit(t, "basalt", int(1000 * n), 0.015, 0.05, None, cuts=(3, 6), flat=(0.5, 0.8), power=1.6, lump=0.25, sink=(0.15, 0.35))
    grit(t, "obsidian", int(9000 * n), 0.005, 0.02, None, cuts=(4, 7), flat=(0.5, 0.8), power=1.5)
    grit(t, "basalt", int(7000 * n), 0.004, 0.016, None, cuts=(3, 5))
    grit(t, "pumice", int(700 * n), 0.006, 0.02, None, cuts=(1, 3), lump=0.35)
    m = GM(t, "fines")
    a = m.tn(0.3, 3).fac * 0.6 + m.tn(0.03, 3, seed=2).fac * 0.4
    m.set(m.pal(a, [(0, "#34303e"), (0.6, "#423d4e"), (1, "#544e62")]), 0.85, bump=m.tn(0.002, 2).fac, bump_dist=0.0004)
    gr = GM(t, "grain")
    gr.set(gr.pal(gr.var, [(0, "#2a2632"), (0.5, "#4a4456"), (1, "#7a7288")]), 0.7)
    o = GM(t, "obsidian")
    base = o.pal(o.var * 0.8 + o.ln(20.0, 2).fac * 0.2, [(0, "#0f0e13"), (0.4, "#1b1822"), (0.8, "#2a2634"), (1, "#3c3550")])
    col, amt = rime(o, base, 0.8)
    ripple = o.ln(350.0, 2).fac
    o.set(col, 0.05 + amt * 0.6 + o.var * 0.06, bump=ripple * 0.4 * (1 - amt) + amt * o.ln(900.0, 1).fac * 0.6, bump_dist=0.0003)
    b = GM(t, "basalt")
    bb = b.pal(b.var * 0.7 + b.ln(60.0, 2).fac * 0.3, [(0, "#25222a"), (0.6, "#38343e"), (1, "#4c4752")])
    col, amt = rime(b, bb, 0.75)
    b.set(col, 0.62 + amt * 0.2, bump=b.ln(300.0, 2).fac * 0.7 + b.ln(1200.0, 1).fac * 0.3, bump_dist=0.0004)
    p = GM(t, "pumice")
    pv = p.tv(0.002, seed=4.0)
    pc = p.pal(p.var, [(0, "#a8a2a6"), (1, "#cfc9c8")])
    p.set(p.mixc(pc, pc * 0.6, p.smooth(0.25, 0.1, pv.dist)), 0.9, bump=p.smooth(0.0, 0.4, pv.dist), bump_dist=0.0006)
    return t


@gset("nv_rock", 7.0)
def nv_rock(T, n):
    """grey glassy rock broken into conchoidal facets at three scales: sharp edges picked out pale by frost, shadowed
    recesses, facets each with their own sheen, a faint trace of the flow layering"""
    t = Tile("nv_rock", T, seed=1441, zr=(-0.16, 0.16))
    f1, f2, f3 = PVor(T, 45, 41), PVor(T, 320, 42), PVor(T, 2400, 45)
    H1, H2, H3 = facets(f1, 0.35, step=0.1), facets(f2, 0.25, step=0.025), facets(f3, 0.15, step=0.004)
    fine = pnoise(T, 512, 1.6, 44, fmin=12)

    def H(x, y):
        return H1(x, y) * 0.55 + H2(x, y) * 0.3 + H3(x, y) * 0.2 + (fine.at(x, y) - 0.5) * 0.006

    def masks(x, y):
        a1, a2, i1, _, _ = f1.query(x, y)
        b1, b2, _, _, _ = f2.query(x, y)
        return ss(0.014, 0.0, (a2 - a1) * 0.5), ss(0.005, 0.0, (b2 - b1) * 0.5), f1.rnd[i1][..., 4]
    t.ground = Ground(H)
    t.heightfield("glass", H, n=int(1500 * n), loc=masks)
    m = GM(t, "glass")
    e1, e2, fid = m.sep(m.loc)
    hz = m.sep(m.P)[2]
    a = m.tn(1.0, 3).fac * 0.4 + m.tn(0.12, 4, seed=2).fac * 0.3 + fid * 0.3
    col = m.pal(a, [(0.15, "#3d3f4a"), (0.5, "#555864"), (0.85, "#7d808d"), (1.0, "#8f8ea0")])
    col = m.mixc(col, lin("#23242c"), m.smooth(-0.04, -0.11, hz) * 0.55)
    lay = m.smooth(0.4, 0.6, m.sin(m.sep(m.P)[1] * (TAU * 9 / T) + m.tn(1.5, 2, seed=3).fac * 7.5) * 0.5 + 0.5)
    col = col * (0.95 + lay * 0.08)
    frost = m.clamp(e1 * 0.8 + e2 * 0.25) * m.smooth(0.4, 0.65, m.tn(0.2, 3, seed=6).fac)
    col = m.mixc(col, lin("#dfe3ee"), frost * 0.7)
    g = m.tn(0.004, 2, seed=4).fac
    m.set(col, 0.12 + fid * 0.25 + frost * 0.55 + g * 0.08, bump=g * 0.4 + m.tn(0.025, 3, seed=5).fac * 0.4 + frost * 0.3, bump_dist=0.0008)
    return t


# ============================================================================================================ BARK
# Bark for the trees' trunks: baked like the ground sets, the tile's y running up the trunk (the models' box UVs in
# metres put v up the stem), so fissures and fibres run along y and rings and lenticels across.
@gset("ly_bark", 2.0)
def ly_bark(T, n):
    """the white-crowned trees' teal bark: a tight smooth skin ringed by dark lenticels drawn out sideways, peeling in
    thin papery bands that curl back paler, shallow vertical stretch cracks, mineral-white crust in the cracks"""
    t = Tile("ly_bark", T, seed=2101, zr=(-0.008, 0.008))
    low = pnoise(T, 256, 2.4, 1, fmin=1)
    band = pnoise(T, 512, 2.0, 2, fmin=2, aniso=(6.0, 1.0))                 # long across x: the peeling bands
    crack = pnoise(T, 512, 1.6, 3, fmin=4, aniso=(1.0, 7.0))                # long along y: stretch cracks
    lent = PVor(T, 2600, 4)
    fine = pnoise(T, 512, 1.2, 5, fmin=40)

    def parts(x, y):
        d1, d2, idx, ox, oy = lent.query(x, y)
        r = lent.rnd[idx]
        L = 0.004 + 0.012 * r[..., 0]
        dash = ss(1.0, 0.6, np.abs(ox) / L) * ss(0.0016, 0.0006, np.abs(oy)) * (r[..., 1] > 0.35)
        peel = ss(0.62, 0.7, band.at(x, y))
        cr = ss(0.035, 0.0, np.abs(crack.at(x, y) - 0.5)) * ss(0.45, 0.6, low.at(x, y))
        return dash, peel, cr

    def H(x, y):
        dash, peel, cr = parts(x, y)
        return peel * 0.0025 - dash * 0.0012 - cr * 0.004 + (low.at(x, y) - 0.5) * 0.004 + (fine.at(x, y) - 0.5) * 0.0006
    t.ground = Ground(H)
    t.heightfield("bark", H, n=int(1100 * n), loc=parts)
    m = GM(t, "bark")
    dash, peel, cr = m.sep(m.loc)
    a = m.tn(0.3, 3, aspect=0.3).fac * 0.6 + m.tn(0.04, 3, seed=2).fac * 0.4
    col = m.pal(a, [(0.15, "#173f40"), (0.5, "#215a58"), (0.85, "#2f716b"), (1.0, "#3d8077")])
    col = m.mixc(col, m.pal(m.tn(0.05, 2, seed=3).fac, [(0, "#6f9a90"), (1, "#a9c4b8")]), peel * 0.7)    # papery bands
    col = m.mixc(col, lin("#0c1c1d"), dash * 0.85)
    col = m.mixc(col, lin("#d7e6e0"), cr * 0.7)
    g = m.tn(0.0015, 1, seed=4).fac
    m.set(col * (0.9 + g * 0.2), 0.55 + peel * 0.2 + cr * 0.2 - dash * 0.1, bump=g * 0.4 + peel * 0.3 + m.tn(0.01, 2, seed=6).fac * 0.3, bump_dist=0.0003)
    return t


@gset("ly_stalkbark", 3.0)
def ly_stalkbark(T, n):
    """the giant stalks' red-brown rind: coarse vertical fibres in bundles, split here and there to show paler
    pith-fibres, old leaf-scar rings across, grey-green crust patches"""
    t = Tile("ly_stalkbark", T, seed=2201, zr=(-0.02, 0.02))
    fib = pnoise(T, 512, 1.8, 1, fmin=6, aniso=(1.0, 12.0))
    bund = pnoise(T, 256, 2.2, 2, fmin=3, aniso=(1.0, 6.0))
    scar = pnoise(T, 256, 2.0, 3, fmin=1)
    low = pnoise(T, 256, 2.4, 4, fmin=1)

    def parts(x, y):
        rr = np.sin((y / T * 7 + scar.at(x, y) * 1.5) * TAU)
        ring = ss(0.9, 0.99, rr)
        split = ss(0.04, 0.0, np.abs(bund.at(x, y) - 0.5)) * ss(0.5, 0.65, low.at(x, y))
        return ring, split, fib.at(x, y)

    def H(x, y):
        ring, split, f = parts(x, y)
        ridge = 1 - np.abs(f - 0.5) * 2
        return ridge * 0.006 + (bund.at(x, y) - 0.5) * 0.012 + ring * 0.004 - split * 0.008 + (low.at(x, y) - 0.5) * 0.008
    t.ground = Ground(H)
    t.heightfield("rind", H, n=int(1200 * n), loc=parts)
    m = GM(t, "rind")
    ring, split, f = m.sep(m.loc)
    a = m.tn(0.25, 3, aspect=5.0).fac * 0.6 + m.tn(0.03, 3, seed=2, aspect=4.0).fac * 0.4
    col = m.pal(a, [(0.1, "#3e1a14"), (0.4, "#5e271b"), (0.7, "#7f3a26"), (1.0, "#9a5032")])
    col = col * (0.8 + f * 0.35)
    col = m.mixc(col, m.pal(m.tn(0.02, 2, seed=3).fac, [(0, "#b98a64"), (1, "#d6ad84")]), split * 0.8)
    col = m.mixc(col, lin("#2a120e"), ring * 0.5)
    crust = m.smooth(0.64, 0.8, m.tn(0.25, 4, seed=5).fac)
    col = m.mixc(col, m.pal(m.tn(0.01, 2, seed=6).fac, [(0, "#556a5c"), (1, "#7d8f7c")]), crust * 0.6)
    m.set(col, 0.7 + crust * 0.15 - split * 0.1, bump=f * 0.5 + m.tn(0.004, 2, seed=7, aspect=6.0).fac * 0.3 + crust * 0.2, bump_dist=0.0006)
    return t


@gset("vd_barkset", 2.4)
def vd_barkset(T, n):
    """Verdantis bark: deep interlacing furrows between corky ridges (the ridges split and rejoin), dark and wet in
    the furrows where moss and green algae grow, pale grey-green on the ridge tops, a few lichen rosettes"""
    t = Tile("vd_barkset", T, seed=2301, zr=(-0.03, 0.02))
    a1 = pnoise(T, 512, 1.9, 1, fmin=4, aniso=(1.0, 5.0))
    a2 = pnoise(T, 512, 1.9, 2, fmin=4, aniso=(1.0, 5.0))
    low = pnoise(T, 256, 2.4, 3, fmin=1)
    cross = pnoise(T, 256, 2.0, 4, fmin=3, aniso=(4.0, 1.0))

    def parts(x, y):
        # interlacing ridges: where either of two stretched fields is near its middle, broken by a cross field
        r = np.maximum(ss(0.16, 0.0, np.abs(a1.at(x, y) - 0.5)), ss(0.16, 0.0, np.abs(a2.at(x, y) - 0.5)))
        r = r * ss(0.25, 0.45, cross.at(x, y))
        return r

    def H(x, y):
        r = parts(x, y)
        return r * 0.022 + (low.at(x, y) - 0.5) * 0.006
    def moss(x, y):
        return ss(0.5, 0.15, parts(x, y)) * ss(0.35, 0.6, low.at(x, y))
    t.ground = Ground(H)
    t.heightfield("cork", H, n=int(1200 * n), var=moss)
    blades(t, "sprig", int(30000 * n), (0.003, 0.008), (0.0006, 0.0011), lambda x, y: ss(0.3, 0.7, moss(x, y)), upright=(0.5, 1.0), droop=0.3, lift=(0, 0), n=4, wtip=0.3)
    m = GM(t, "cork")
    hz = m.sep(m.P)[2]
    mo = m.var
    top = m.smooth(0.004, 0.016, hz)
    a = m.tn(0.2, 3, aspect=4.0).fac * 0.5 + m.tn(0.02, 3, seed=2).fac * 0.5
    col = m.pal(a, [(0.1, "#283027"), (0.5, "#3a4434"), (0.9, "#4d5745")])
    col = m.mixc(col, m.pal(m.tn(0.03, 2, seed=3).fac, [(0, "#8c9884"), (1, "#b6c0a8")]), top * 0.85)
    col = m.mixc(col, m.pal(m.tn(0.02, 3, seed=4).fac, [(0, "#16301d"), (1, "#2e5734")]), m.smooth(0.15, 0.5, mo))
    lv = m.tv(0.05, seed=3.0)
    lich = m.smooth(0.42 + m.tn(0.004, 2, seed=8).fac * 0.25, 0.3, lv.dist) * m.smooth(0.7, 0.75, m.sep(lv.col)[0]) * top
    col = m.mixc(col, lin("#a3ab8e"), lich * 0.7)
    g = m.tn(0.002, 2, seed=5).fac
    m.set(col * (0.9 + g * 0.2), 0.78 - (1 - top) * 0.25 + lich * 0.1, bump=g * 0.4 + m.tn(0.006, 3, seed=6, aspect=3.0).fac * 0.4 + lich * 0.2, bump_dist=0.0007)
    s2 = GM(t, "sprig")
    s2.set(s2.pal(s2.var, [(0, "#18342a"), (0.6, "#2a5244"), (1, "#4f7048")]), 0.7)
    return t


# ============================================================================================================ main
def main(argv):
    res, sss, names = 2048, 2, []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--res":
            res = int(argv[i + 1]); i += 2; continue
        if a == "--ss":
            sss = int(argv[i + 1]); i += 2; continue
        names.append(a); i += 1
    names = names or list(SETS)
    for nm in names:
        T, fn = SETS[nm]
        reset()
        t0 = time.time()
        # pieces are scattered at their full counts whatever the resolution (so a quick low-resolution test shows
        # the real coverage); the height-field's grid follows the resolution
        Tile.HF = res / 2048.0
        tile = fn(T, 1.0)
        print(f"{nm}: built in {time.time() - t0:.0f} s")
        bake_set(tile, res=res, ss=sss)


if __name__ == "__main__":
    main(sys.argv[1:])
