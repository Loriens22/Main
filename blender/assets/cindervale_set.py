"""Cindervale's rock and set pieces (Part 2 directive, section 22; IMAGES 23-24).

IMAGE 24: a volcanic-mineral desert under heavy rose dust: long irregular jagged spires, blade-like and leaning,
fractured stone slabs on dark wet flats, huge sharp silhouettes on the far horizon. No plants, no animals.

  spire_a..e            the Needle Sea's spires, built about 20 m tall (scaled 0.4-2.8 in the game): a needle, a
                        leaning blade, a twin, a broken stump, a cluster of small shards; rubble at their feet
  spire_far_a/b         reduced spires for the distant tier
  giant_a/b/c           the horizon's giants, built 100 m tall (scaled 1.1-3.4)
  slab_a/b              fractured tabular slabs of the flats (about 10 m across)
  rubble_a/b/c          loose angular stones
  precip_a/b            white mineral precipitate clusters (salt hoppers, needles) of the Rift of Mirrors
  vent                  a fumarole: a low crusted cone round a dark throat (the plume is drawn by the game)
  facet                 glassy red mineral blades on the Twinflare cliffs (they glow when both stars light them)
  station               Faint Horizon Station: an automated survey beacon (mast and beacon lamp, solar panel,
                        instrument case, anemometer and vane, radiation sensor, survey plate, guy lines, flags)

Every part stands on its own origin at ground level (+Z up, Blender); the spires' bases go a little below it.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from bl import *  # noqa: E402,F403
import bmesh  # noqa: E402
from mathutils import Vector, noise  # noqa: E402

TAU = math.tau


# ============================================================================================ helpers
def stone(P, at, size, seed, mat, sub=1, rough=0.28):
    """An angular stone: an icosphere pushed about by noise and flattened facets."""
    tb = bmesh.new()
    bmesh.ops.create_icosphere(tb, subdivisions=sub, radius=1.0)
    rnd = random.Random(seed)
    sx, sy, sz = size
    cut = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.3, 1))).normalized()
    for v in tb.verts:
        p = v.co.copy()
        n = noise.noise(p * 1.7 + Vector((seed, seed * 0.3, 0)))
        p *= 1 + rough * n
        # a fracture plane through one side
        d = p.dot(cut)
        if d > 0.45:
            p -= cut * (d - 0.45)
        v.co = Vector((p.x * sx, p.y * sy, p.z * sz))
    verts = [tuple(v.co) for v in tb.verts]
    faces = [tuple(v.index for v in f.verts) for f in tb.faces]
    tb.free()
    rot = (rnd.uniform(-20, 20), rnd.uniform(-20, 20), rnd.uniform(0, 360))
    P.mesh(verts, faces, mat=mat, at=at, rot=rot, bevel=0)


def densify(out, edge_sub, ring_sub):
    """Finer rings between and along the given ones (the shape's facets kept: straight interpolation)."""
    rings = []
    for j in range(len(out) - 1):
        for f in range(ring_sub):
            t = f / ring_sub
            rings.append([a.lerp(b, t) for a, b in zip(out[j], out[j + 1])])
    rings.append(out[-1])
    res = []
    for ring in rings:
        k = len(ring)
        res.append([ring[i].lerp(ring[(i + 1) % k], e / edge_sub) for i in range(k) for e in range(edge_sub)])
    return res


def fbm(p, octaves=4):
    a, f, t = 1.0, 1.0, 0.0
    for _ in range(octaves):
        t += a * noise.noise(p * f)
        a *= 0.5
        f *= 2.07
    return t


def carve(out, R, seed, joints=7, layer=1.3):
    """Weather a spire's dense rings: columnar joints (narrow vertical grooves that wander), the lava's flow layers
    (a step every ~layer metres, undercut beneath it, the steps warped), pitting and scaly spall."""
    rnd = random.Random(seed)
    ga = [rnd.uniform(0, TAU) for _ in range(joints)]
    off = Vector((seed * 1.31, seed * 0.77, seed * 2.03))
    res = []
    for ring in out:
        c = sum(ring, Vector()) / len(ring)
        new = []
        for p in ring:
            d = Vector((p.x - c.x, p.y - c.y, 0))
            r = d.length
            if r < 1e-4:
                new.append(p)
                continue
            d /= r
            a = math.atan2(d.y, d.x)
            z = p.z
            w = noise.noise(Vector((z * 0.06, 0.5, 0)) + off) * 0.25
            gr = 0.0
            for g in ga:
                da = (a + w - g + math.pi) % TAU - math.pi
                gr = max(gr, math.exp(-(da / 0.06) ** 2))
            q = z / layer + 0.35 * noise.noise(Vector((math.cos(a) * 1.2, math.sin(a) * 1.2, z * 0.1)) + off * 0.7)
            fr = q - math.floor(q)
            step = (fr ** 3) * 0.6 + (0.4 if fr > 0.88 else 0.0) * (fr - 0.88) / 0.12
            sp = fbm(Vector((p.x, p.y, z * 0.6)) * 1.3 + off, 3)
            bed = 0.5 + 0.5 * math.sin(z * TAU / 0.3 + 2.0 * noise.noise(Vector((a * 0.5, z * 0.2, 3.0)) + off))
            k = 1.0 - 0.13 * gr - 0.1 * step - 0.012 * bed + 0.05 * sp + 0.02 * noise.noise(p * 4.0 + off)
            rr = r * k
            new.append(Vector((c.x + d.x * rr, c.y + d.y * rr, z)))
        res.append(new)
    return res


def shard(P, rnd, base, H, R, aspect, mat, lean=(0.0, 0.0), sides=7, rings=12, tip=0.35, broken=False, sink=None, hd=0):
    """A jagged spire: stacked irregular cross-sections tapering, with notches, flattened fracture faces and a
    sharp off-centre tip (or a broken, jagged top). hd > 0: the close-up model, its rings made finer (hd x along
    each face) and carved (see carve)."""
    a0 = rnd.uniform(0, TAU)
    prof = []
    for k in range(sides):
        a = a0 + k * TAU / sides + rnd.uniform(-0.22, 0.22)
        rr = rnd.uniform(0.72, 1.12)
        prof.append((math.cos(a) * rr * aspect, math.sin(a) * rr))
    # two fracture faces: their vertices pulled flat
    flats = [rnd.randrange(sides) for _ in range(2)]
    tipdir = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), 0)).normalized()
    z0 = -(sink if sink is not None else R * 0.6)
    out = []
    sc_prev = 1.0
    # columnar: the sides stay steep and the top narrows quickly to its point (IMAGE 24)
    pw, qw = rnd.uniform(1.5, 2.3), rnd.uniform(0.55, 0.8)
    ox = oy = 0.0
    for j in range(rings):
        t = j / (rings - 1)
        sc = (1 - t ** pw) ** qw * (1 + 0.1 * math.sin(t * 7 + a0))
        if 0 < j < rings - 1 and rnd.random() < 0.32:
            # a fracture step: the column narrows and shifts a little at a ledge
            sc *= rnd.uniform(0.76, 0.92)
            ox += rnd.uniform(-0.12, 0.12) * R
            oy += rnd.uniform(-0.12, 0.12) * R
        sc = min(sc, sc_prev * 1.03)
        sc_prev = sc
        tw = 0.18 * math.sin(t * 3 + a0) + rnd.uniform(-0.05, 0.05)
        cx = base[0] + ox * t + lean[0] * (z0 + (H - z0) * t) + tipdir.x * R * tip * t ** 3
        cy = base[1] + oy * t + lean[1] * (z0 + (H - z0) * t) + tipdir.y * R * tip * t ** 3
        z = base[2] + z0 + (H - z0) * t
        ring = []
        for k, (px, py) in enumerate(prof):
            j2 = 1 + rnd.uniform(-0.07, 0.07)
            if k in flats:
                j2 *= 0.82
            x = (px * math.cos(tw) - py * math.sin(tw)) * R * sc * j2
            y = (px * math.sin(tw) + py * math.cos(tw)) * R * sc * j2
            dz = rnd.uniform(-0.04, 0.04) * H / rings
            if broken and j == rings - 1:
                dz += rnd.uniform(-0.12, 0.05) * H
            ring.append(Vector((cx + x, cy + y, z + dz)))
        out.append(ring)
    if not broken:
        # the last ring closes to the tip
        last = out[-1]
        c = sum(last, Vector()) / len(last)
        out[-1] = [c.copy() for _ in last]
    if hd:
        out = carve(densify(out, hd, max(2, int(round(H / rings / 0.2)))), R, int(base[0] * 100 + base[1] * 37 + H * 11) + sides, layer=0.9 + 0.7 * ((int(H * 1000) + sides * 7) % 97) / 97)
    P.loft(out, mat=mat, closed=True, cap_a=True, cap_b=broken, bevel=0)


# ============================================================================================ spires
def spire(name, seed, kind, far=False, hd=0):
    """hd: the close-up version (the same shapes from the same seed, finer and carved)."""
    rnd = random.Random(seed)
    P = Part(name + ("_hd" if hd else ""))
    sides, rings = (5, 6) if far else (7, 13)
    if kind == "needle":
        shard(P, rnd, (0, 0, 0), 20.0, 2.3, 1.25, "cv_basalt", lean=(0.05, -0.03), sides=sides, rings=rings, tip=0.25, hd=hd)
        if not far:
            shard(P, rnd, (1.8, 0.9, 0), 5.5, 1.1, 1.4, "cv_basalt", lean=(0.22, 0.1), sides=6, rings=6, hd=hd)
    elif kind == "blade":
        # a leaning slab-like blade with an off-centre point (IMAGE 24's big shard)
        shard(P, rnd, (0, 0, 0), 17.0, 2.6, 2.5, "cv_basalt", lean=(0.12, 0.03), sides=sides, rings=rings, tip=0.5, hd=hd)
        if not far:
            shard(P, rnd, (-2.6, 0.6, 0), 7.0, 1.4, 1.8, "cv_basalt", lean=(-0.12, 0.05), sides=6, rings=7, tip=0.5, hd=hd)
    elif kind == "twin":
        shard(P, rnd, (0, 0, 0), 19.0, 2.0, 1.4, "cv_basalt", lean=(0.06, 0.04), sides=sides, rings=rings, hd=hd)
        shard(P, rnd, (2.2, -0.8, 0), 12.5, 1.6, 1.6, "cv_basalt", lean=(0.14, -0.08), sides=sides, rings=rings - 2, hd=hd)
    elif kind == "stump":
        shard(P, rnd, (0, 0, 0), 8.0, 3.0, 1.5, "cv_basalt", lean=(0.03, 0.02), sides=8, rings=7, broken=True, hd=hd)
        shard(P, rnd, (0.8, 0.5, 5.6), 2.8, 1.0, 1.3, "cv_basalt", sides=6, rings=5, sink=0.8, hd=hd)
    elif kind == "cluster":
        for k, (dx, dy, h, r) in enumerate(((0, 0, 9.5, 1.5), (1.9, 0.9, 7.0, 1.2), (-1.4, 1.5, 5.4, 1.0), (0.6, -1.8, 4.2, 0.9))):
            shard(P, rnd, (dx, dy, 0), h, r, 1.5, "cv_basalt", lean=(dx * 0.05, dy * 0.05), sides=6, rings=8, tip=0.4, hd=hd)
    if not far:
        # fallen pieces and grit at the foot
        for k in range(rnd.randint(4, 8)):
            a = rnd.uniform(0, TAU)
            d = rnd.uniform(2.4, 5.0)
            s = rnd.uniform(0.25, 0.9)
            stone(P, (math.cos(a) * d, math.sin(a) * d, s * 0.25), (s * 1.3, s, s * 0.7), seed * 31 + k, "cv_basalt_dark", sub=2 if hd else 1)
    return P.finish(sharp=18, part=name + ("_hd" if hd else ""))


def giant(name, seed, kind):
    """The horizon's giants: 100 m tall, several shards fused, steps and buttresses."""
    rnd = random.Random(seed)
    P = Part(name)
    if kind == "a":
        shard(P, rnd, (0, 0, 0), 100.0, 11.0, 1.5, "cv_basalt", lean=(0.04, 0.02), sides=8, rings=16, tip=0.3)
        shard(P, rnd, (10, 4, 0), 55.0, 7.0, 1.7, "cv_basalt", lean=(0.1, 0.05), sides=7, rings=11)
        shard(P, rnd, (-8, -6, 0), 38.0, 6.0, 1.4, "cv_basalt", lean=(-0.12, -0.04), sides=7, rings=9)
    elif kind == "b":
        shard(P, rnd, (0, 0, 0), 100.0, 14.0, 2.7, "cv_basalt", lean=(0.08, 0.0), sides=8, rings=16, tip=0.5)
        shard(P, rnd, (-14, 3, 0), 46.0, 8.0, 2.0, "cv_basalt", lean=(-0.08, 0.04), sides=7, rings=10, tip=0.6)
    else:
        for k, (dx, dy, h, r) in enumerate(((0, 0, 100, 9), (12, 6, 72, 8), (-10, 8, 64, 7), (4, -12, 48, 6), (-14, -8, 34, 5))):
            shard(P, rnd, (dx, dy, 0), h, r, 1.4, "cv_basalt", lean=(dx * 0.006, dy * 0.006), sides=7, rings=13, tip=0.4)
    return P.finish(sharp=18, part=name)


# ============================================================================================ ground pieces
def slab(name, seed):
    """A fractured tabular slab (IMAGE 24's 'fractured stone plateaus'): an irregular block 10 m across with a slightly
    tilted top, split by cracks into separate blocks, chipped edges."""
    rnd = random.Random(seed)
    P = Part(name)
    n = 9
    outline = []
    for k in range(n):
        a = k * TAU / n + rnd.uniform(-0.2, 0.2)
        r = rnd.uniform(3.6, 5.4)
        outline.append((math.cos(a) * r, math.sin(a) * r))
    # split along two crack lines into blocks (each a convex-ish piece of the outline)
    cuts = [rnd.uniform(-1.2, 1.2), rnd.uniform(-1.0, 1.4)]
    ang = rnd.uniform(0, math.pi)
    cdir = (math.cos(ang), math.sin(ang))
    groups = [[], [], []]
    for (x, y) in outline:
        u = x * cdir[0] + y * cdir[1]
        gi = 0 if u < cuts[0] - 0.8 else (1 if u < cuts[1] + 1.2 else 2)
        groups[gi].append((x, y))
    h = rnd.uniform(1.4, 2.3)
    for gi, pts in enumerate(groups):
        if len(pts) < 2:
            continue
        # close each block against its crack lines
        u0 = -9 if gi == 0 else (cuts[0] - 0.8 + 0.15)
        u1 = (cuts[0] - 0.8 - 0.15) if gi == 0 else (cuts[1] + 1.2 - 0.15 if gi == 1 else 9)
        poly = []
        for (x, y) in pts:
            u = x * cdir[0] + y * cdir[1]
            u = max(u0, min(u1, u))
            v = -x * cdir[1] + y * cdir[0]
            poly.append((u * cdir[0] - v * cdir[1], u * cdir[1] + v * cdir[0]))
        # two points on the crack to close the block
        cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly)
        poly.sort(key=lambda p: math.atan2(p[1] - cy, p[0] - cx))
        if len(poly) < 3:
            continue
        hh = h * rnd.uniform(0.8, 1.1)
        P.prism(poly, hh, at=(0, 0, -0.4), rot=(rnd.uniform(-3, 3), rnd.uniform(-3, 3), 0), mat="cv_slab", bevel=0.12)
    for k in range(rnd.randint(5, 9)):
        a = rnd.uniform(0, TAU); d = rnd.uniform(4.5, 7)
        s = rnd.uniform(0.3, 1.0)
        stone(P, (math.cos(a) * d, math.sin(a) * d, s * 0.2), (s * 1.4, s, s * 0.6), seed * 17 + k, "cv_slab")
    return P.finish(sharp=25, part=name)


def rubble(name, seed, n):
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(n):
        a = rnd.uniform(0, TAU); d = rnd.uniform(0, 1.2)
        s = rnd.uniform(0.08, 0.38)
        stone(P, (math.cos(a) * d, math.sin(a) * d, s * 0.25), (s * rnd.uniform(1, 1.6), s, s * rnd.uniform(0.5, 0.9)), seed * 13 + k,
              "cv_basalt_dark" if k % 3 else "cv_dustrock", sub=1)
    return P.finish(sharp=25, part=name)


def precip(name, seed, big):
    """White precipitates: hopper cubes of salt, stepped and stacked, with needle sprays."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(7 if big else 4):
        s = rnd.uniform(0.12, 0.42 if big else 0.25)
        a = rnd.uniform(0, TAU); d = rnd.uniform(0, 0.6 if big else 0.35)
        at = (math.cos(a) * d, math.sin(a) * d, s * 0.35)
        rot = (rnd.uniform(-25, 25), rnd.uniform(-25, 25), rnd.uniform(0, 90))
        P.box((s, s, s), at=at, rot=rot, mat="cv_precip", bevel=s * 0.06)
        # the hopper step: a smaller cube sunk into the face
        P.box((s * 0.7, s * 0.7, s * 0.25), at=(at[0], at[1], at[2] + s * 0.5), rot=rot, mat="cv_precip", bevel=s * 0.03)
    for k in range(9 if big else 5):
        h = rnd.uniform(0.25, 0.8 if big else 0.45)
        tilt = (rnd.uniform(-40, 40), rnd.uniform(-40, 40), rnd.uniform(0, 360))
        P.lathe([(0.0, 0.0), (0.03, 0.0), (0.03, h * 0.85), (0.0, h)], mat="cv_precip", segs=4, rot=tilt, bevel=0)
    return P.finish(sharp=30, part=name)


def vent(name, seed):
    """A fumarole: a low cone of sulphur-crusted rock round a dark throat."""
    rnd = random.Random(seed)
    P = Part(name)
    prof = [(0.0, -0.6), (0.22, -0.6), (0.26, 0.2), (0.38, 0.55), (0.62, 0.62), (1.1, 0.42), (1.8, 0.16), (2.5, -0.05), (2.8, -0.3)]
    P.lathe(prof, mat="cv_sulphur", segs=20, bevel=0)
    P.cyl(0.25, 0.9, at=(0, 0, -0.3), mat="cv_vent_throat", segs=14, caps=True, bevel=0)
    for k in range(10):
        a = rnd.uniform(0, TAU); d = rnd.uniform(0.7, 2.4)
        s = rnd.uniform(0.12, 0.35)
        stone(P, (math.cos(a) * d, math.sin(a) * d, 0.25 - d * 0.1), (s * 1.4, s, s * 0.6), seed * 7 + k, "cv_sulphur" if k % 2 else "cv_basalt_dark")
    return P.finish(sharp=30, part=name)


def facet(name, seed):
    """Glassy red mineral blades growing from a rock on the escarpment's face."""
    rnd = random.Random(seed)
    P = Part(name)
    stone(P, (0, 0, 0.3), (1.0, 0.8, 0.6), seed, "cv_basalt", sub=2)
    for k in range(9):
        h = rnd.uniform(0.6, 1.9)
        tilt = (rnd.uniform(-55, 55), rnd.uniform(-55, 55), rnd.uniform(0, 360))
        w = rnd.uniform(0.06, 0.16)
        P.lathe([(0.0, 0.0), (w, 0.05), (w * 0.8, h * 0.8), (0.0, h)], mat="cv_facet", segs=5, rot=tilt, at=(rnd.uniform(-0.4, 0.4), rnd.uniform(-0.3, 0.3), 0.4), bevel=0)
    return P.finish(sharp=20, part=name)


# ============================================================================================ Faint Horizon Station
def station():
    """An automated survey beacon of the expedition (an original research prop: no crew)."""
    root = Part("station")
    # tripod and mast
    for k in range(3):
        a = k * TAU / 3
        foot = Vector((math.cos(a) * 1.1, math.sin(a) * 1.1, 0.0))
        top = Vector((0, 0, 1.6))
        d = top - foot
        L = d.length
        rot = (0, math.degrees(math.acos(d.z / L)), math.degrees(math.atan2(d.y, d.x)))
        root.cyl(0.028, L, at=tuple((foot + top) / 2), rot=rot, mat="metal_bare", segs=8, bevel=0)
        root.cyl(0.07, 0.05, at=tuple(foot), mat="metal_dark", segs=10, bevel=0)
        # guy line to a stake further out
        st = Vector((math.cos(a + 0.5) * 2.6, math.sin(a + 0.5) * 2.6, 0.05))
        tp = Vector((0, 0, 3.1))
        g = tp - st
        root.cyl(0.006, g.length, at=tuple((st + tp) / 2), rot=(0, math.degrees(math.acos(g.z / g.length)), math.degrees(math.atan2(g.y, g.x))), mat="metal_dark", segs=4, bevel=0)
        root.cyl(0.02, 0.35, at=(st.x, st.y, 0.1), mat="cv_station_orange", segs=6, bevel=0)
    root.cyl(0.045, 3.4, at=(0, 0, 1.7), mat="cv_station_white", segs=12, bevel=0)
    # the beacon housing on top (the lamp is its own piece: the game blinks it)
    root.cyl(0.1, 0.12, at=(0, 0, 3.46), mat="cv_station_white", segs=16, bevel=0.01)
    root.cyl(0.09, 0.03, at=(0, 0, 3.69), mat="metal_dark", segs=16, bevel=0)
    # anemometer on a side arm, and a wind vane
    root.box((0.7, 0.03, 0.03), at=(0.35, 0, 3.05), mat="metal_bare", bevel=0)
    root.cyl(0.012, 0.25, at=(0.7, 0, 3.17), mat="metal_bare", segs=6, bevel=0)
    for k in range(3):
        a = k * TAU / 3
        root.box((0.16, 0.01, 0.01), at=(0.7 + math.cos(a) * 0.08, math.sin(a) * 0.08, 3.3), rot=(0, 0, math.degrees(a)), mat="metal_bare", bevel=0)
        root.sphere(0.035, at=(0.7 + math.cos(a) * 0.16, math.sin(a) * 0.16, 3.3), mat="cv_station_white", segs=10, rings=6, scale=(1, 1, 0.8))
    root.box((0.6, 0.03, 0.03), at=(-0.3, 0, 2.85), mat="metal_bare", bevel=0)
    root.box((0.2, 0.01, 0.14), at=(-0.62, 0, 2.95), mat="cv_station_orange", bevel=0)
    # solar panel on its bracket
    root.box((0.05, 0.05, 0.5), at=(0, -0.25, 1.25), mat="metal_bare", bevel=0)
    root.box((1.2, 0.8, 0.035), at=(0, -0.45, 1.55), rot=(-38, 0, 0), mat="ship_solar", bevel=0.01)
    root.box((1.24, 0.84, 0.02), at=(0, -0.44, 1.535), rot=(-38, 0, 0), mat="metal_dark", bevel=0)
    # instrument case on short legs, with its screen, antenna and radiation sensor dome
    root.box((0.56, 0.4, 0.42), at=(0.55, 0.55, 0.42), mat="cv_station_white", bevel=0.02)
    for dx in (-0.22, 0.22):
        for dy in (-0.15, 0.15):
            root.cyl(0.015, 0.22, at=(0.55 + dx, 0.55 + dy, 0.1), mat="metal_bare", segs=6, bevel=0)
    root.box((0.3, 0.012, 0.18), at=(0.55, 0.344, 0.47), mat="screen", bevel=0)
    root.box((0.34, 0.01, 0.22), at=(0.55, 0.349, 0.47), mat="metal_dark", bevel=0)
    root.sphere(0.07, at=(0.7, 0.62, 0.66), mat="plastic_white", segs=14, rings=8, scale=(1, 1, 0.7))
    root.cyl(0.006, 0.7, at=(0.38, 0.68, 0.98), mat="metal_dark", segs=4, bevel=0)
    root.cyl(0.02, 0.012, at=(0.36, 0.55, 0.64), mat="emit_green", segs=8, bevel=0)
    # the survey plate and its lettering
    root.box((0.62, 0.02, 0.26), at=(0, 0.06, 1.0), mat="cv_station_orange", bevel=0.005)
    root.text("FAINT HORIZON STATION", size=0.045, at=(0, 0.072, 1.05), rot=(90, 0, 180), mat="paint_black", depth=0.002)
    root.text("ASV · CINDERVALE · 05", size=0.035, at=(0, 0.072, 0.97), rot=(90, 0, 180), mat="paint_black", depth=0.002)
    # cables from the case to the mast
    root.cyl(0.01, 0.75, at=(0.27, 0.27, 0.32), rot=(0, 75, 45), mat="rubber", segs=6, bevel=0)
    # marker flags round the site
    for k in range(4):
        a = k * TAU / 4 + 0.4
        fx, fy = math.cos(a) * 4.2, math.sin(a) * 4.2
        root.cyl(0.01, 1.1, at=(fx, fy, 0.55), mat="metal_bare", segs=5, bevel=0)
        root.box((0.22, 0.005, 0.14), at=(fx + 0.11, fy, 1.02), mat="cv_station_orange", bevel=0)
    st = root.finish(sharp=30, part="station")
    lamp = Part("station_lamp")
    lamp.cyl(0.075, 0.1, at=(0, 0, 3.6), mat="cv_lamp", segs=16, bevel=0)
    lamp.finish(sharp=30, parent=st)
    return st


def build():
    reset()
    for nm, sd, k in (("spire_a", 1, "needle"), ("spire_b", 2, "blade"), ("spire_c", 3, "twin"), ("spire_d", 4, "stump"), ("spire_e", 5, "cluster")):
        spire(nm, sd, k)
        spire(nm, sd, k, hd=4)
    spire("spire_far_a", 11, "needle", far=True)
    spire("spire_far_b", 12, "blade", far=True)
    for nm, sd, k in (("giant_a", 21, "a"), ("giant_b", 22, "b"), ("giant_c", 23, "c")):
        giant(nm, sd, k)
    slab("slab_a", 31)
    slab("slab_b", 32)
    rubble("rubble_a", 41, 7)
    rubble("rubble_b", 42, 4)
    rubble("rubble_c", 43, 10)
    precip("precip_a", 51, True)
    precip("precip_b", 52, False)
    vent("vent", 61)
    facet("facet", 71)
    station()
    bake_ao_parts(local_dist=2.0)


def layout_preview():
    xs = {"spire_a": (0, 0), "spire_b": (14, 0), "spire_c": (28, 0), "spire_d": (42, 0), "spire_e": (54, 0), "spire_far_a": (66, 0), "spire_far_b": (78, 0),
          "slab_a": (0, -20), "slab_b": (14, -20), "rubble_a": (26, -16), "rubble_b": (29, -16), "rubble_c": (32, -16), "precip_a": (36, -16), "precip_b": (38, -16),
          "vent": (44, -18), "facet": (50, -16), "station": (58, -18)}
    for k in "abcde":
        xs["spire_%s_hd" % k] = (xs["spire_" + k][0], 40)
    for o in bpy.context.scene.objects:
        if o.parent is None and o.type == "MESH":
            p = o.get("part")
            if p in xs:
                o.location = (xs[p][0], xs[p][1], 0)
            elif p and p.startswith("giant"):
                o.location = ({"giant_a": -150, "giant_b": 0, "giant_c": 150}[p], 250, 0)


if __name__ == "__main__":
    build()
    if "--preview" in sys.argv:
        if "--export" in sys.argv:
            export_glb("cindervale_set")
        layout_preview()
        preview("cv_spires_hd", (20, 22, 7), (14, 40, 7), res=(1400, 700), lens=30, samples=24, sky=(0.75, 0.66, 0.7), sky_strength=1.2, sun=3.5, sun_rot=(65, 0, 120))
        preview("cv_spires", (40, -55, 14), (40, 0, 8), res=(1400, 700), lens=35, samples=24, sky=(0.75, 0.66, 0.7), sky_strength=1.2, sun=3.5, sun_rot=(65, 0, 120))
        preview("cv_small", (40, -30, 4), (44, -16, 0.8), res=(1400, 700), lens=40, samples=24, sky=(0.75, 0.66, 0.7), sky_strength=1.2, sun=3.5, sun_rot=(50, 0, 120))
        preview("cv_giants", (0, -250, 60), (0, 250, 60), res=(1400, 700), lens=35, samples=16, sky=(0.75, 0.66, 0.7), sky_strength=1.2, sun=3.5, sun_rot=(50, 0, 120))
        sys.exit(0)
    export_glb("cindervale_set")
    save_blend("cindervale_set")
