"""Lyravia's plants and set pieces (Part 2 directive, section 13; IMAGES 10-14).

The references are voxel-styled; these are their silhouettes and palette rebuilt as organic, high-detail forms
("Cinematic Xenobiology", the directive's default look):

  grass_a/b/c, grass_far    pink feather-grass tufts with pale plumes (IMAGES 10, 14)
  wtree_a/b, wtree_far      white-crowned trees on very dark teal trunks, broad flattened crowns with hanging
                            fringes (IMAGE 10's tree walls, IMAGE 14's pale trees)
  stalk_a/b/c, stalk_far    giant red-brown stalks under flattened dark caps (IMAGES 11-13), b crowned with white
                            tufts (IMAGE 13), c with a second, lower cap
  cyan_a/b, cyan_far        cyan-white canopy clumps of the bioluminescent forest (IMAGE 12)
  fern, broadleaf, umbrella, blueflower, bluebud
                            the undergrowth: neon cyan fronds, broad green leaves, yellow star-leaf umbrellas
                            (IMAGE 13), violet-blue flower spikes, the meadow's small blue glistening plants (IMAGE 10)
  crystal_a/b               turquoise mineral clusters (IMAGE 13)
  isle_a/b/c                floating islands: red-rock undersides tapering to a point, pink turf tops, a pale tree
                            or a stalk on some (IMAGE 14) -- unit radius, scaled in the game
  tower_a/b                 red rock towers, b pierced by an arch (IMAGE 13's distant towers) -- 60 m tall

Every part stands on its own origin at ground level (+Z up, Blender). UVs on blades and fronds: u across, v along
(0 base .. 1 tip), which the engine's foliage shader uses for the colour gradient and the wind.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from bl import *  # noqa: E402,F403
import bmesh  # noqa: E402
from mathutils import Matrix, Vector, noise  # noqa: E402

UP = Vector((0, 0, 1))


# ============================================================================================ helpers
def strip(P, pts, widths, side, mat, normal_tilt=None, uv_v=None):
    """A flat ribbon along pts (each with its width), 'side' the across direction at each point."""
    verts, uvs, faces = [], [], []
    n = len(pts)
    for i in range(n):
        s = side[i] if isinstance(side, list) else side
        w = widths[i]
        verts += [pts[i] - s * w / 2, pts[i] + s * w / 2]
        v = uv_v[i] if uv_v else i / (n - 1)
        uvs += [(0.0, v), (1.0, v)]
    for i in range(n - 1):
        a = i * 2
        faces.append((a, a + 1, a + 3, a + 2))
    P.mesh(verts, faces, mat=mat, uvs=uvs, recalc=False, bevel=0)


def blade(P, base, azim, L, w, a0, a1, segs, mat, rnd, droop=1.25, tw=0.0):
    """A curving grass blade from angle a0 (from vertical) to a1, tapering to a point."""
    d = Vector((math.cos(azim), math.sin(azim), 0))
    sd = Vector((-d.y, d.x, 0))
    p = Vector(base)
    pts, sides, ws = [], [], []
    for i in range(segs + 1):
        t = i / segs
        th = math.radians(a0 + (a1 - a0) * t ** droop)
        tan = d * math.sin(th) + UP * math.cos(th)
        pts.append(p.copy())
        tws = sd * math.cos(tw * t) + UP.cross(sd) * math.sin(tw * t)
        sides.append(tws.normalized())
        ws.append(w * (1 - t ** 1.6) * (0.55 + 0.45 * math.sin(min(1.0, t * 3) * math.pi / 2)) + 0.002)
        p = p + tan * (L / segs)
    strip(P, pts, ws, sides, mat)
    return pts[-1]


def plume(P, base, top, rnd, mat="ly_plume", n=7):
    """A feathery plume: a thin stem, and along its top third short soft barbs angled up and out."""
    stem = [Vector(base).lerp(Vector(top), i / 5) for i in range(6)]
    d = (Vector(top) - Vector(base)).normalized()
    sd = d.cross(UP).normalized() if abs(d.dot(UP)) < 0.99 else Vector((1, 0, 0))
    strip(P, stem, [0.014] * 6, sd, "ly_grass_deep")
    for k in range(n * 2):
        t = 0.6 + 0.4 * k / (n * 2 - 1)
        c = Vector(base).lerp(Vector(top), t)
        a = rnd.uniform(0, math.tau)
        ax = Vector((math.cos(a), math.sin(a), 0))
        L = 0.09 * (1.2 - t * 0.6)
        tip = c + (ax * 0.7 + d * 0.7).normalized() * L
        strip(P, [c, c.lerp(tip, 0.5), tip], [0.03, 0.025, 0.004], ax.cross(d).normalized(), mat, uv_v=[0.55, 0.8, 1.0])


def blob(P, c, radii, seed, mat, subdiv=2, amp=0.22, freq=1.6, flat_bottom=0.0):
    """A lumpy leaf mass: an icosphere pushed out by noise (and flattened underneath if asked)."""
    tb = bmesh.new()
    bmesh.ops.create_icosphere(tb, subdivisions=subdiv, radius=1.0)
    off = Vector((seed * 7.31, seed * 3.17, seed * 1.93))
    for v in tb.verts:
        dn = v.co.normalized()
        k = 1 + amp * noise.noise(dn * freq + off) + amp * 0.5 * noise.noise(dn * freq * 2.7 + off * 1.3)
        p = Vector((dn.x * radii[0], dn.y * radii[1], dn.z * radii[2])) * k
        if flat_bottom and p.z < -radii[2] * flat_bottom:
            p.z = -radii[2] * flat_bottom + (p.z + radii[2] * flat_bottom) * 0.25
        v.co = p + Vector(c)
    P._emit(tb, mat, uv_mode="box")


def tube_path(P, pts, radii, mat, segs=10, cap=True):
    """A tube along a polyline with per-point radii (rotation-minimising frames)."""
    pts = [Vector(p) for p in pts]
    rings = []
    T0 = (pts[1] - pts[0]).normalized()
    L = UP.cross(T0)
    if L.length < 1e-6:
        L = Vector((1, 0, 0))
    L.normalize()
    for i, p in enumerate(pts):
        T = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        L = (L - T * L.dot(T)).normalized()
        N = T.cross(L)
        r = radii[i]
        rings.append([p + (L * math.cos(a) + N * math.sin(a)) * r for a in [math.tau * k / segs for k in range(segs)]])
    P.loft(rings, mat=mat, closed=True, cap_a=cap, cap_b=cap, bevel=0)


# ============================================================================================ grass
def grass(name, seed, nblades, nplume, h=0.62, spread=0.12, far=False):
    rnd = random.Random(seed)
    P = Part(name)
    for i in range(nblades):
        a = rnd.uniform(0, math.tau)
        r = rnd.uniform(0, spread)
        base = (math.cos(a) * r, math.sin(a) * r, 0)
        L = h * rnd.uniform(0.6, 1.05)
        blade(P, base, a + rnd.uniform(-0.5, 0.5), L, rnd.uniform(0.045, 0.075) * (1.6 if far else 1), rnd.uniform(5, 18), rnd.uniform(40, 85),
              3 if far else 5, "ly_grass" if rnd.random() < 0.75 else "ly_grass_deep", rnd, tw=rnd.uniform(-0.6, 0.6))
    for i in range(nplume):
        a = rnd.uniform(0, math.tau)
        top = (math.cos(a) * h * 0.22, math.sin(a) * h * 0.22, h * rnd.uniform(1.05, 1.35))
        plume(P, (0, 0, 0), top, rnd, n=4 if far else 7)
    return P.finish(sharp=80, weighted=False, part=name)


# ============================================================================================ white-crowned tree
def white_tree(name, seed, H=22.0, crown=9.5, far=False):
    """IMAGE 10: a wall of gigantic white/cyan-leaved trees on very dark teal trunks; IMAGE 14: drooping fringes."""
    rnd = random.Random(seed)
    T = Part(name + "_trunk")
    C = Part(name + "_crown")
    lean = Vector((rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), 0))
    th = H * 0.62
    trunk = [Vector((0, 0, -0.4)) + lean * (z / th) ** 2 * 1.4 + Vector((0, 0, z)) for z in [0, th * 0.25, th * 0.5, th * 0.75, th]]
    radii = [1.25, 0.95, 0.82, 0.72, 0.62]
    tube_path(T, trunk, radii, "ly_trunk", segs=8 if far else 14)
    # buttress roots
    if not far:
        for k in range(5):
            a = k * math.tau / 5 + rnd.uniform(-0.3, 0.3)
            d = Vector((math.cos(a), math.sin(a), 0))
            tube_path(T, [Vector((0, 0, 1.6)) + d * 0.3, Vector((0, 0, 0.6)) + d * 1.4, Vector((0, 0, -0.3)) + d * 2.6], [0.45, 0.35, 0.12], "ly_trunk", segs=7)
    top = trunk[-1]
    # limbs to the crown's lobes
    lobes = []
    nl = 5 if far else 7
    for k in range(nl):
        a = k * math.tau / nl + rnd.uniform(-0.3, 0.3)
        rr = crown * rnd.uniform(0.45, 0.75)
        end = top + Vector((math.cos(a) * rr, math.sin(a) * rr, H * 0.18 + rnd.uniform(-0.8, 1.2)))
        if not far:
            mid = top.lerp(end, 0.5) + Vector((0, 0, 1.2))
            tube_path(T, [top + Vector((0, 0, -1.0)), mid, end], [0.5, 0.32, 0.16], "ly_trunk", segs=7, cap=False)
        lobes.append(end)
    # the crown: a broad, full dome of many lumpy masses (IMAGE 10's dense white-cyan crowns)
    zc = top.z + H * 0.2
    blob(C, (top.x, top.y, zc), (crown * 0.7, crown * 0.7, H * 0.2), seed, "ly_leaf_w", subdiv=2 if not far else 1, amp=0.18, freq=2.2, flat_bottom=0.5)
    nb = 16 if not far else 6
    for k in range(nb):
        a = k * 2.39996 + seed
        q = math.sqrt((k + 0.5) / nb)
        rr = crown * 0.78 * q
        z = zc + H * 0.16 * (1 - q * q) * rnd.uniform(0.8, 1.3) + rnd.uniform(-0.5, 0.5)
        r = crown * rnd.uniform(0.28, 0.4) * (1.15 - 0.3 * q)
        blob(C, (top.x + math.cos(a) * rr, top.y + math.sin(a) * rr, z), (r, r, r * 0.75), seed * 11 + k, "ly_leaf_w" if (k + seed) % 4 else "ly_leaf_c",
             subdiv=2 if not far else 1, amp=0.26, freq=2.4, flat_bottom=0.4)
    # hanging fringes under the crown's rim (IMAGE 14)
    if not far:
        for k in range(34):
            a = rnd.uniform(0, math.tau)
            rr = crown * rnd.uniform(0.55, 0.95)
            p0 = top + Vector((math.cos(a) * rr, math.sin(a) * rr, H * 0.13 + rnd.uniform(-0.6, 0.4)))
            L = rnd.uniform(1.2, 3.6)
            d = Vector((-math.sin(a), math.cos(a), 0))
            pts = [p0 + Vector((0, 0, -L * t)) + Vector((math.cos(a), math.sin(a), 0)) * 0.25 * math.sin(t * 2) for t in [0, 0.33, 0.66, 1.0]]
            strip(C, pts, [0.45, 0.35, 0.22, 0.05], d, "ly_leaf_w")
    t = T.finish(sharp=60, part=name)
    c = C.finish(sharp=70, parent=t, part=name + "_leaves")
    return t, c


# ============================================================================================ red-brown stalk with a cap
def stalk(name, seed, H=26.0, R=1.6, cap=6.5, crown=False, second=False, far=False):
    """IMAGES 11-13: thick dark red-brown stalks grow upward into giant flattened dark caps."""
    rnd = random.Random(seed)
    S = Part(name)
    G = Part(name + "_cap")
    n = 10 if far else 26
    prof = []
    for i in range(n + 1):
        t = i / n
        z = H * t
        # knotted segments and a slight bulge, flaring at the foot
        r = R * (1.0 - 0.28 * t) * (1 + 0.08 * math.sin(t * 31 + seed) + 0.35 * max(0, 0.12 - t) / 0.12)
        prof.append((r, z))
    prof = [(0.0, -0.5)] + [(prof[0][0] * 1.15, -0.5)] + prof
    S.lathe(prof, mat="ly_stalk", segs=10 if far else 18, bevel=0)
    if not far:
        # bark rings
        for k in range(1, 7):
            z = H * k / 7 + rnd.uniform(-0.4, 0.4)
            S.tube(R * (1 - 0.28 * z / H) * 1.07, R * (1 - 0.28 * z / H) * 0.9, 0.35, at=(0, 0, z), mat="ly_cap", segs=18, bevel=0)

    def capdisc(zc, rc, thick):
        # a flattened cap: dark top gently domed, a down-turned rim, glowing gills under it
        top = [(0.0, zc + thick), (rc * 0.35, zc + thick * 0.95), (rc * 0.7, zc + thick * 0.75), (rc * 0.95, zc + thick * 0.35), (rc * 1.02, zc - thick * 0.05),
               (rc * 0.98, zc - thick * 0.35)]
        G.lathe(top, mat="ly_cap", segs=12 if far else 28, bevel=0)
        G.lathe([(rc * 0.98, zc - thick * 0.35), (rc * 0.6, zc - thick * 0.2), (R * 0.9, zc - thick * 0.05)], mat="ly_gill", segs=12 if far else 28, bevel=0)

    capdisc(H, cap, 1.2)
    if second:
        capdisc(H * 0.58, cap * 0.62, 0.8)
    if crown:
        for k in range(6 if not far else 3):
            a = k * math.tau / 6 + rnd.uniform(-0.3, 0.3)
            rr = cap * rnd.uniform(0.15, 0.55)
            r = rnd.uniform(1.0, 2.0)
            blob(G, (math.cos(a) * rr, math.sin(a) * rr, H + 1.2 + r * 0.6), (r, r, r * 0.8), seed * 5 + k, "ly_leaf_w", subdiv=2 if not far else 1, amp=0.25)
    s = S.finish(sharp=50, part=name)
    G.finish(sharp=50, parent=s, part=name + "_cap")
    return s


# ============================================================================================ cyan-white canopy clump
def cyan_clump(name, seed, H=9.0, far=False):
    """IMAGE 12: massive cyan-white leaf clusters / pastel fungal canopy shapes, stacked in tiers."""
    rnd = random.Random(seed)
    T = Part(name)
    C = Part(name + "_leaves")
    tube_path(T, [(0, 0, -0.3), (0.2, 0.1, H * 0.35), (-0.1, 0.25, H * 0.6)], [0.42, 0.32, 0.24], "ly_trunk", segs=8)
    tiers = 3
    for k in range(tiers):
        t = k / (tiers - 1)
        z = H * (0.45 + 0.28 * t)
        rr = (1 - 0.45 * t) * H * 0.34
        for j in range(4 - k if not far else 2):
            a = j * math.tau / max(1, 4 - k) + rnd.uniform(-0.4, 0.4) + k
            off = rr * 0.45 * (1 if j else 0)
            blob(C, (math.cos(a) * off, math.sin(a) * off, z), (rr, rr, rr * 0.6), seed * 13 + k * 5 + j, "ly_leaf_c" if (j + k) % 2 else "ly_leaf_w",
                 subdiv=2 if not far else 1, amp=0.25, flat_bottom=0.3)
    if not far:
        for k in range(16):
            a = rnd.uniform(0, math.tau)
            rr = H * 0.32 * rnd.uniform(0.6, 1.0)
            p0 = Vector((math.cos(a) * rr, math.sin(a) * rr, H * 0.42))
            L = rnd.uniform(0.8, 2.2)
            strip(C, [p0, p0 + Vector((0, 0, -L * 0.5)), p0 + Vector((0, 0, -L))], [0.3, 0.2, 0.04], Vector((-math.sin(a), math.cos(a), 0)), "ly_leaf_c")
    t = T.finish(sharp=60, part=name)
    C.finish(sharp=70, parent=t, part=name + "_leaves")
    return t


# ============================================================================================ undergrowth
def fern(name, seed):
    """Neon cyan fronds, their tips lit (the forest floor of IMAGE 12)."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(9):
        a = k * math.tau / 9 + rnd.uniform(-0.2, 0.2)
        L = rnd.uniform(0.7, 1.2)
        tip = blade(P, (0, 0, 0), a, L, 0.16, rnd.uniform(15, 30), rnd.uniform(70, 110), 6, "ly_glow", rnd, droop=1.6)
    return P.finish(sharp=80, weighted=False, part=name)


def broadleaf(name, seed):
    """Big broad green leaves on curving stems (IMAGES 12-13 foreground)."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(6):
        a = k * math.tau / 6 + rnd.uniform(-0.3, 0.3)
        d = Vector((math.cos(a), math.sin(a), 0))
        stem_top = d * rnd.uniform(0.3, 0.6) + Vector((0, 0, rnd.uniform(0.6, 1.3)))
        tube_path(P, [Vector((0, 0, 0)), d * 0.1 + Vector((0, 0, stem_top.z * 0.6)), stem_top], [0.025, 0.02, 0.015], "ly_stem", segs=5, cap=False)
        # the leaf blade: wide oval, tilted outward
        L = rnd.uniform(0.6, 0.95)
        pts = [stem_top + d * L * t + Vector((0, 0, -0.25 * L * t * t)) for t in [0, 0.25, 0.5, 0.75, 1.0]]
        strip(P, pts, [0.05, 0.42 * L, 0.55 * L, 0.42 * L, 0.04], d.cross(UP).normalized(), "ly_leaf_g")
    return P.finish(sharp=80, weighted=False, part=name)


def umbrella(name, seed):
    """Yellow star-shaped leaf umbrellas on thin dark stems (IMAGE 13's foreground plants)."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(3):
        a = rnd.uniform(0, math.tau)
        base = Vector((math.cos(a) * 0.2, math.sin(a) * 0.2, 0))
        h = rnd.uniform(0.7, 1.4)
        top = base + Vector((rnd.uniform(-0.15, 0.15), rnd.uniform(-0.15, 0.15), h))
        tube_path(P, [base, base.lerp(top, 0.5), top], [0.02, 0.016, 0.012], "ly_stem", segs=5, cap=False)
        for j in range(6):
            b = j * math.tau / 6 + a
            d = Vector((math.cos(b), math.sin(b), 0))
            strip(P, [top, top + d * 0.18 + Vector((0, 0, 0.03)), top + d * 0.34 - Vector((0, 0, 0.05))], [0.03, 0.17, 0.02], d.cross(UP).normalized(), "ly_leaf_y")
    return P.finish(sharp=80, weighted=False, part=name)


def blueflower(name, seed):
    """Violet-blue flower spikes (IMAGES 12-13)."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(5):
        a = rnd.uniform(0, math.tau)
        base = Vector((math.cos(a) * 0.15, math.sin(a) * 0.15, 0))
        h = rnd.uniform(0.4, 0.8)
        top = base + Vector((0, 0, h))
        tube_path(P, [base, top], [0.012, 0.008], "ly_leaf_g", segs=4, cap=False)
        for j in range(5):
            z = h * (0.55 + 0.09 * j)
            r = 0.05 * (1 - j * 0.12)
            P.sphere(r, at=(base.x, base.y, z), mat="ly_flower_b", segs=6, rings=4, scale=(1, 1, 0.7))
        blade(P, base, a, h * 0.6, 0.04, 20, 60, 3, "ly_leaf_g", rnd)
    return P.finish(sharp=80, weighted=False, part=name)


def bluebud(name, seed):
    """The meadow's small blue glistening plants (IMAGE 10): plump translucent rosettes."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(7):
        a = k * math.tau / 7 + rnd.uniform(-0.2, 0.2)
        d = Vector((math.cos(a), math.sin(a), 0))
        c = d * 0.07 + Vector((0, 0, 0.05))
        P.sphere(0.055, at=c[:], mat="ly_bud", segs=8, rings=6, scale=(1.4, 0.8, 0.7), rot=(0, 0, math.degrees(a)))
    P.sphere(0.05, at=(0, 0, 0.09), mat="ly_bud", segs=8, rings=6)
    return P.finish(sharp=80, part=name)


# ============================================================================================ crystals
def crystals(name, seed, n=7):
    """Turquoise mineral clusters: hexagonal prisms with pointed tips, splayed from a common root."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(n):
        h = rnd.uniform(0.5, 1.6)
        r = rnd.uniform(0.08, 0.2)
        tilt = (rnd.uniform(-35, 35), rnd.uniform(-35, 35), rnd.uniform(0, 360))
        prof = [(0.0, -0.2), (r, -0.2), (r, h * 0.8), (0.0, h)]
        P.lathe(prof, mat="ly_crystal", segs=6, rot=tilt, bevel=0)
    P.sphere(0.35, at=(0, 0, -0.05), mat="ly_rock_dark", segs=10, rings=6, scale=(1.3, 1.1, 0.5))
    return P.finish(sharp=30, part=name)


# ============================================================================================ floating islands
def isle(name, seed, tree=None):
    """IMAGE 14: a floating island of unit radius: a flat turf top, a red-rock underside tapering to a point, roots
    and rubble hanging from it. (Held up by the basin's fictional levitating mineral; see the codex.)"""
    rnd = random.Random(seed)
    R = Part(name)
    Tp = Part(name + "_top")
    n = 24
    rim = []
    for k in range(n):
        a = k * math.tau / n
        rr = 1.0 + 0.16 * math.sin(a * 3 + seed) + 0.08 * math.sin(a * 7 + seed * 2)
        rim.append(Vector((math.cos(a) * rr, math.sin(a) * rr, 0)))
    # underside: rings narrowing down to a point, lumpy
    rings = []
    depth = rnd.uniform(1.1, 1.7)
    for j, t in enumerate([0.0, 0.18, 0.4, 0.62, 0.82, 0.95]):
        sc = (1 - t) ** 1.1 * (1.0 + 0.1 * math.sin(j * 2.3 + seed))
        z = -depth * t
        ring = []
        for p in rim:
            nx = 0.08 * noise.noise(p * 3 + Vector((j, seed, 0)))
            ny = 0.08 * noise.noise(p * 3.3 + Vector((seed, j, 1)))
            ring.append(Vector((p.x * sc + nx, p.y * sc + ny, z)))
        rings.append(ring)
    rings.append([Vector((0.05, 0.02, -depth * 1.08))] * n)
    R.loft(rings[:-1], mat="ly_rock_red", closed=True, cap_a=False, cap_b=True, bevel=0)
    # the top: a slightly domed turf surface
    top = [(0.0, 0.08), (0.5, 0.07), (0.85, 0.04), (1.0, 0.0)]
    tb = bmesh.new()
    verts = [tb.verts.new((0, 0, 0.08))]
    for k, p in enumerate(rim):
        verts.append(tb.verts.new((p.x, p.y, 0.0)))
    for k in range(n):
        tb.faces.new((verts[0], verts[1 + k], verts[1 + (k + 1) % n]))
    Tp._emit(tb, "ly_turf_top", uv_mode="box")
    # hanging roots
    for k in range(10):
        a = rnd.uniform(0, math.tau)
        rr = rnd.uniform(0.2, 0.75)
        p0 = Vector((math.cos(a) * rr, math.sin(a) * rr, -depth * (1 - rr) * 0.7))
        L = rnd.uniform(0.25, 0.7)
        tube_path(R, [p0, p0 + Vector((0.05, 0.03, -L * 0.5)), p0 + Vector((0.02, -0.04, -L))], [0.035, 0.022, 0.006], "ly_root", segs=5, cap=False)
    r = R.finish(sharp=40, part=name)
    Tp.finish(sharp=40, parent=r, part=name + "_top")
    return r


# ============================================================================================ red rock towers
def tower(name, seed, H=60.0, arch=False):
    """IMAGE 13: tall red rock towers with ledges; one with an arch through it."""
    rnd = random.Random(seed)
    P = Part(name)
    n = 14
    rings = []
    for j in range(n + 1):
        t = j / n
        z = H * t
        rr = 7.0 * (1 - 0.35 * t) * (1 + 0.25 * math.sin(t * 9 + seed)) * (1.25 if j % 4 == 0 else 1.0)
        ring = []
        for k in range(16):
            a = k * math.tau / 16
            q = rr * (1 + 0.12 * noise.noise(Vector((math.cos(a) * 2, math.sin(a) * 2, t * 6 + seed))))
            ring.append(Vector((math.cos(a) * q, math.sin(a) * q, z)))
        rings.append(ring)
    P.loft(rings, mat="ly_rock_red", closed=True, cap_a=True, cap_b=True, bevel=0)
    # ledges
    for j in range(3):
        z = H * (0.3 + 0.22 * j)
        P.cyl(7.5 * (1 - 0.3 * z / H), 1.2, at=(0, 0, z), mat="ly_rock_dark", segs=16, bevel=0)
    if arch:
        P.cut_faces(lambda c: abs(c.y) < 4.5 and H * 0.42 < c.z < H * 0.62)
        P.lathe([(4.6, -6.0), (4.6, 6.0)], mat="ly_rock_dark", segs=14, rot=(90, 0, 0), at=(0, 0, H * 0.52), closed=False, bevel=0)
    # white crowns on the top (IMAGE 13)
    for k in range(4):
        a = k * math.tau / 4 + rnd.uniform(-0.4, 0.4)
        blob(P, (math.cos(a) * 2.5, math.sin(a) * 2.5, H + 2), (2.6, 2.6, 2.0), seed * 9 + k, "ly_leaf_w", subdiv=2, amp=0.25)
    return P.finish(sharp=40, part=name)


def build():
    reset()
    objs = []
    for nm, sd, nb, npl, h in (("grass_a", 1, 26, 3, 0.8), ("grass_b", 2, 22, 2, 0.66), ("grass_c", 3, 30, 4, 0.95)):
        objs.append(grass(nm, sd, nb, npl, h, spread=0.2))
    objs.append(grass("grass_far", 4, 10, 1, 0.8, spread=0.2, far=True))
    for nm, sd, H, cr in (("wtree_a", 11, 22.0, 9.5), ("wtree_b", 12, 18.0, 8.0)):
        objs += list(white_tree(nm, sd, H, cr))
    objs += list(white_tree("wtree_far", 13, 21.0, 9.0, far=True))
    objs.append(stalk("stalk_a", 21, 26.0, 1.6, 6.5))
    objs.append(stalk("stalk_b", 22, 34.0, 2.0, 7.5, crown=True))
    objs.append(stalk("stalk_c", 23, 22.0, 1.4, 5.5, second=True))
    objs.append(stalk("stalk_far", 24, 28.0, 1.7, 6.5, far=True))
    objs.append(cyan_clump("cyan_a", 31, 9.0))
    objs.append(cyan_clump("cyan_b", 32, 12.0))
    objs.append(cyan_clump("cyan_far", 33, 10.0, far=True))
    objs.append(fern("fern", 41))
    objs.append(broadleaf("broadleaf", 42))
    objs.append(umbrella("umbrella", 43))
    objs.append(blueflower("blueflower", 44))
    objs.append(bluebud("bluebud", 45))
    objs.append(crystals("crystal_a", 51, 7))
    objs.append(crystals("crystal_b", 52, 11))
    for nm, sd in (("isle_a", 61), ("isle_b", 62), ("isle_c", 63)):
        objs.append(isle(nm, sd))
    objs.append(tower("tower_a", 71, 60.0))
    objs.append(tower("tower_b", 72, 72.0, arch=True))
    # spread the parts out for the preview (the engine reads each part from its own origin)
    x = 0.0
    for o in bpy.context.scene.objects:
        if o.parent is None and o.type == "MESH" and not o.get("colonly"):
            o.location.x = 0.0
    bake_ao([o for o in bpy.context.scene.objects if o.type == "MESH"], local_dist=1.5)
    return objs


def layout_preview():
    """Arrange the parts in a row for the preview renders (export keeps them at their origins)."""
    xs = {"grass_a": (0, 0), "grass_b": (1, 0), "grass_c": (2, 0), "fern": (3, 0), "broadleaf": (4.5, 0), "umbrella": (6, 0), "blueflower": (7, 0), "bluebud": (8, 0),
          "crystal_a": (9.5, 0), "crystal_b": (11.5, 0)}
    big = {"wtree_a": (-30, 30), "wtree_b": (0, 30), "stalk_a": (30, 30), "stalk_b": (50, 30), "stalk_c": (70, 30), "cyan_a": (-10, 10), "cyan_b": (-25, 10),
           "isle_a": (20, 5), "isle_b": (24, 5), "isle_c": (28, 5), "tower_a": (100, 60), "tower_b": (140, 60), "wtree_far": (-60, 30), "stalk_far": (90, 30), "cyan_far": (-40, 10), "grass_far": (13, 0)}
    for o in bpy.context.scene.objects:
        if o.parent is None and o.type == "MESH":
            p = o.get("part")
            if p in xs:
                o.location = (xs[p][0], xs[p][1], 0)
            elif p in big:
                o.location = (big[p][0], big[p][1], 0)
                if p.startswith("isle"):
                    o.scale = (3, 3, 3)
                    o.location.z = 4


if __name__ == "__main__":
    build()
    if "--preview" in sys.argv:
        layout_preview()
        preview("lyflora_small", (6, -7, 2.0), (6, 0, 0.5), res=(1200, 600), lens=35, samples=32, sky=(0.35, 0.75, 0.8), sky_strength=1.2, sun=4.0, sun_rot=(50, 0, 30))
        preview("lyflora_big", (20, -70, 25), (20, 30, 15), res=(1400, 700), lens=35, samples=32, sky=(0.35, 0.75, 0.8), sky_strength=1.2, sun=4.0, sun_rot=(50, 0, 30))
        sys.exit(0)
    export_glb("lyravia_flora")
    save_blend("lyravia_flora")
