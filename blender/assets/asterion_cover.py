"""The ground cover of the four Asterion worlds (Part 12): the small things round the player's feet, made as patches
about a metre and a half across that the game scatters densely within some thirty metres of the viewer, turned to
the slope of the ground under each.

  Lyravia     lyc_turf_a/b    a mat of pink feather-grass blades of every length, pale dry blades among them,
                              low teal moss tufts, a rose pebble or two
              lyc_stones      rose and dark-red pebbles and grit, a few blades between them
  Cindervale  cvc_grit_a/b    angular basalt gravel of every size, wind-faceted ventifacts (sharp keels, polished
                              faces), salt flecks
              cvc_salt        salt: stepped hopper cubes and egg-shaped crust domes (Dallol), clear crystal
              cvc_glass       blades of red mineral glass standing out of black chips
  Verdantis   vdc_moss_a/b    domed moss cushions (textured with the baked moss set), short sprigs, fallen needles
              vdc_litter      fallen twigs and fronds, a troop of small pale-capped fungi
  Nivalith    nvc_shards_a/b  clusters of clear ice shards (light through them in the game), hoarfrost plates,
                              obsidian chips
              nvc_scree       obsidian and frosted basalt gravel

Each part stands on its own origin at ground level (+Z up); everything is rooted a little below the ground so a
patch turned to a slope never floats. Blades carry UVs u across, v along (0 at the root, 1 at the tip).

Usage: python3 blender/assets/asterion_cover.py [--preview]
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
UP = Vector((0, 0, 1))


class Acc:
    """vertices and faces per material for one part (one Part.mesh call per material at the end)"""

    def __init__(self, name):
        self.name = name
        self.d = {}

    def add(self, mat, verts, faces, uvs=None):
        b = self.d.setdefault((mat, uvs is not None), dict(V=[], F=[], UV=[]))
        n = len(b["V"])
        b["V"] += [tuple(v) for v in verts]
        b["F"] += [tuple(i + n for i in f) for f in faces]
        if uvs is not None:
            b["UV"] += list(uvs)

    def finish(self):
        P = Part(self.name)
        for (mat, has_uv), b in self.d.items():
            P.mesh(b["V"], b["F"], mat=mat, uvs=b["UV"] if has_uv else None, recalc=not has_uv, bevel=0)
        return P.finish(sharp=60, weighted=False, part=self.name)


def scatter_in(rnd, R):
    """a point in a disc of radius R (uniform)"""
    a, r = rnd.uniform(0, TAU), R * math.sqrt(rnd.random())
    return math.cos(a) * r, math.sin(a) * r


# ============================================================================================ pieces
def blade(A, mat, x, y, L, w, rnd, lean=(0.2, 1.1), curl=0.3, segs=3, z0=-0.03):
    """a grass blade rising from (x, y): leaning over and curving, tapering to a point; a twist across it"""
    az = rnd.uniform(0, TAU)
    d = Vector((math.cos(az), math.sin(az), 0))
    side = Vector((-d.y, d.x, 0))
    a0, a1 = rnd.uniform(*lean) * 0.35, rnd.uniform(*lean)
    p = Vector((x, y, z0))
    verts, uvs, faces = [], [], []
    step = (L + abs(z0)) / segs
    for i in range(segs + 1):
        t = i / segs
        a = a0 + (a1 - a0) * t * t
        if i:
            p = p + (d * math.sin(a) + UP * math.cos(a)) * step + side * (curl * step * t * rnd.uniform(-1, 1) * 0.3)
        ww = w * (1 - t ** 1.5 * 0.92)
        tw = side * math.cos(t * curl * 2) + d * math.sin(t * curl * 2) * 0.3
        verts += [p - tw * ww / 2, p + tw * ww / 2]
        uvs += [(0.0, t), (1.0, t)]
    for i in range(segs):
        faces.append((i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2))
    A.add(mat, verts, faces, uvs)


def lumpy_ico(rnd, size, sub=1, flat=0.6, lump=0.25, cuts=0, seed=0):
    """an angular stone: icosphere roughened by noise, flattened below, cut by fracture planes"""
    tb = bmesh.new()
    bmesh.ops.create_icosphere(tb, subdivisions=sub, radius=1.0)
    off = Vector((seed * 1.3, seed * 0.7, seed * 2.1))
    planes = [(Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.4, 1))).normalized(), rnd.uniform(0.45, 0.8)) for _ in range(cuts)]
    for v in tb.verts:
        p = v.co.copy()
        p *= 1 + lump * noise.noise(p * 1.6 + off)
        for n, dd in planes:
            k = p.dot(n)
            if k > dd:
                p -= n * (k - dd)
        v.co = Vector((p.x * size[0], p.y * size[1], p.z * size[2] * flat))
    V = [tuple(v.co) for v in tb.verts]
    F = [tuple(v.index for v in f.verts) for f in tb.faces]
    tb.free()
    return V, F


def place(V, at, yaw=0.0, tilt=(0.0, 0.0), scale=1.0):
    """move a piece made at the origin: tilt about x and y, turn about z, then put it at `at`"""
    cx, sx = math.cos(tilt[0]), math.sin(tilt[0])
    cy, sy = math.cos(tilt[1]), math.sin(tilt[1])
    cz, sz = math.cos(yaw), math.sin(yaw)
    out = []
    for x, y, z in V:
        x, y, z = x * scale, y * scale, z * scale
        y, z = y * cx - z * sx, y * sx + z * cx
        x, z = x * cy + z * sy, -x * sy + z * cy
        x, y = x * cz - y * sz, x * sz + y * cz
        out.append((x + at[0], y + at[1], z + at[2]))
    return out


def stone(A, mat, rnd, x, y, r, sink=(0.3, 0.5), sub=1, flat=(0.5, 0.8), lump=0.25, cuts=(1, 4)):
    V, F = lumpy_ico(rnd, (r, r * rnd.uniform(0.65, 1.0), r), sub=sub, flat=rnd.uniform(*flat), lump=lump,
                     cuts=rnd.randint(*cuts) if cuts else 0, seed=rnd.uniform(0, 99))
    A.add(mat, place(V, (x, y, -r * rnd.uniform(*sink) * 0.7), rnd.uniform(0, TAU), (rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3))), F)


def prism(rnd, sides, r, h, tip=0.3, taper=0.85):
    """a crystal: an n-sided prism, its faces uneven, its top a pyramid point (or nearly flat)"""
    a0 = rnd.uniform(0, TAU)
    ring = []
    for k in range(sides):
        a = a0 + k * TAU / sides + rnd.uniform(-0.15, 0.15)
        rr = r * rnd.uniform(0.8, 1.1)
        ring.append((math.cos(a) * rr, math.sin(a) * rr))
    V = [(x, y, -h * 0.15) for x, y in ring] + [(x * taper, y * taper, h * (1 - tip)) for x, y in ring]
    V.append((rnd.uniform(-0.2, 0.2) * r, rnd.uniform(-0.2, 0.2) * r, h))
    F = []
    for k in range(sides):
        j = (k + 1) % sides
        F.append((k, j, sides + j, sides + k))
        F.append((sides + k, sides + j, 2 * sides))
    F.append(tuple(reversed(range(sides))))
    return V, F


def dome(rnd, r, h, segs=10, rings=5, lump=0.12, seed=0):
    """a low dome (moss cushion, salt egg): its rim tucked just below the ground"""
    V, F = [], []
    off = Vector((seed, seed * 0.5, 0))
    for j in range(rings + 1):
        t = j / rings
        ph = t * math.pi / 2
        for i in range(segs):
            a = i * TAU / segs
            p = Vector((math.cos(a) * math.cos(ph), math.sin(a) * math.cos(ph), math.sin(ph)))
            k = 1 + lump * noise.noise(p * 2.2 + off)
            V.append((p.x * r * k, p.y * r * k, p.z * h * k - h * 0.12))
    for j in range(rings):
        for i in range(segs):
            a, b = j * segs + i, j * segs + (i + 1) % segs
            F.append((a, b, b + segs, a + segs))
    return V, F


def tube(path, radii, segs=5):
    V, F = [], []
    n = len(path)
    for i in range(n):
        p = Vector(path[i])
        t = (Vector(path[min(i + 1, n - 1)]) - Vector(path[max(i - 1, 0)])).normalized()
        a = t.cross(UP if abs(t.z) < 0.9 else Vector((1, 0, 0))).normalized()
        b = t.cross(a)
        for k in range(segs):
            ang = k * TAU / segs
            q = p + (a * math.cos(ang) + b * math.sin(ang)) * radii[i]
            V.append(tuple(q))
    for i in range(n - 1):
        for k in range(segs):
            j = (k + 1) % segs
            F.append((i * segs + k, i * segs + j, (i + 1) * segs + j, (i + 1) * segs + k))
    return V, F


# ============================================================================================ LYRAVIA
def ly_turf(name, seed):
    rnd = random.Random(seed)
    A = Acc(name)
    R = 0.75
    # tussocks: blades from a shared root crown, the tallest in the middle, leaning out; loose blades between them
    roots = []
    for _ in range(rnd.randint(11, 15)):
        cx, cy = scatter_in(rnd, R * 0.85)
        big = rnd.uniform(0.7, 1.3)
        for _ in range(rnd.randint(12, 20)):
            roots.append((cx + rnd.gauss(0, 0.03), cy + rnd.gauss(0, 0.03), big))
    for _ in range(80):
        x, y = scatter_in(rnd, R)
        roots.append((x, y, 0.6))
    for x, y, big in roots:
        k = rnd.random()
        L = (0.05 + 0.2 * rnd.random() ** 1.4) * big
        mat = "ly_grass" if k < 0.5 else "ly_grass_deep" if k < 0.85 else "ly_plume"
        blade(A, mat, x, y, L, rnd.uniform(0.007, 0.014), rnd, lean=(0.3, 1.3) if mat != "ly_plume" else (0.9, 1.45), curl=0.4)
    for _ in range(rnd.randint(3, 5)):
        cx, cy = scatter_in(rnd, R * 0.8)
        for _ in range(14):
            x, y = cx + rnd.gauss(0, 0.025), cy + rnd.gauss(0, 0.025)
            blade(A, "ly_moss_blade", x, y, rnd.uniform(0.015, 0.035), 0.004, rnd, lean=(0.1, 0.6), segs=2, z0=-0.01)
    for _ in range(rnd.randint(0, 2)):
        x, y = scatter_in(rnd, R * 0.9)
        stone(A, "ly_rock_red", rnd, x, y, rnd.uniform(0.02, 0.05), cuts=(0, 2))
    return A.finish()


def ly_stones(name, seed):
    rnd = random.Random(seed)
    A = Acc(name)
    R = 0.8
    for _ in range(12):
        x, y = scatter_in(rnd, R)
        stone(A, "ly_rock_red" if rnd.random() < 0.6 else "ly_rock_dark", rnd, x, y, 0.015 + 0.06 * rnd.random() ** 2, sub=2 if rnd.random() < 0.3 else 1)
    for _ in range(50):
        x, y = scatter_in(rnd, R)
        stone(A, "ly_rock_dark" if rnd.random() < 0.5 else "ly_rock_red", rnd, x, y, rnd.uniform(0.004, 0.012), sub=1, cuts=(0, 1))
    for _ in range(18):
        x, y = scatter_in(rnd, R)
        blade(A, "ly_grass_deep", x, y, rnd.uniform(0.04, 0.1), 0.008, rnd)
    return A.finish()


# ============================================================================================ CINDERVALE
def ventifact(A, mat, rnd, x, y, r):
    """a wind-cut stone: two or three flat polished faces meeting in sharp keels, facing the wind"""
    V, F = lumpy_ico(rnd, (r * 1.3, r, r), sub=2, flat=0.75, lump=0.12, cuts=0, seed=rnd.uniform(0, 99))
    planes = [(Vector((1, rnd.uniform(-0.6, 0.6), 0.55)).normalized(), 0.35), (Vector((1, rnd.uniform(-0.3, 0.3), -0.1)).normalized(), 0.55),
              (Vector((-0.3, 1, 0.6)).normalized(), 0.5)]
    out = []
    for v in V:
        p = Vector(v)
        for n, d in planes:
            k = p.dot(n) / r
            if k > d:
                p -= n * (k - d) * r
        out.append(tuple(p))
    A.add(mat, place(out, (x, y, -r * 0.25), rnd.uniform(-0.4, 0.4)), F)


def cv_grit(name, seed):
    rnd = random.Random(seed)
    A = Acc(name)
    R = 0.8
    for _ in range(34):
        x, y = scatter_in(rnd, R)
        r = 0.012 + 0.05 * rnd.random() ** 2.0
        stone(A, "cv_basalt_dark" if rnd.random() < 0.7 else "cv_basalt", rnd, x, y, r, sub=2 if r > 0.035 else 1, cuts=(2, 5), lump=0.15)
    for _ in range(90):
        x, y = scatter_in(rnd, R)
        stone(A, "cv_basalt_dark" if rnd.random() < 0.6 else "cv_basalt", rnd, x, y, rnd.uniform(0.004, 0.011), sub=1, cuts=(1, 3), lump=0.2)
    for _ in range(rnd.randint(1, 3)):
        x, y = scatter_in(rnd, R * 0.8)
        ventifact(A, "cv_basalt_dark", rnd, x, y, rnd.uniform(0.05, 0.09))
    for _ in range(10):
        x, y = scatter_in(rnd, R)
        V, F = prism(rnd, 4, rnd.uniform(0.002, 0.005), rnd.uniform(0.004, 0.01), tip=0.0, taper=1.0)
        A.add("cv_saltcrystal", place(V, (x, y, -0.002), rnd.uniform(0, TAU), (rnd.uniform(-1, 1), rnd.uniform(-1, 1))), F)
    return A.finish()


def hopper(A, mat, rnd, x, y, s):
    """a hopper crystal: a cube whose faces step inward in a stair toward their centres (fast growth at the edges)"""
    steps = 3
    V, F = [], []
    for k in range(steps):
        t = 1 - k * 0.22
        h = s * (1 - k * 0.12)
        Vb, Fb = prism(rnd, 4, s * 0.7 * t, h, tip=0.0, taper=1.0)
        Vb = [(vx, vy, vz + k * s * 0.05) for vx, vy, vz in Vb]
        n = len(V)
        V += Vb
        F += [tuple(i + n for i in f) for f in Fb]
    A.add(mat, place(V, (x, y, -s * 0.2), rnd.uniform(0, TAU), (rnd.uniform(-0.25, 0.25), rnd.uniform(-0.25, 0.25))), F)


def cv_salt(name, seed):
    rnd = random.Random(seed)
    A = Acc(name)
    R = 0.65
    for _ in range(rnd.randint(4, 7)):
        x, y = scatter_in(rnd, R)
        V, F = dome(rnd, rnd.uniform(0.05, 0.16), rnd.uniform(0.03, 0.08), seed=rnd.uniform(0, 50))
        A.add("cv_precip", place(V, (x, y, 0.0), rnd.uniform(0, TAU)), F)
    for _ in range(rnd.randint(10, 18)):
        x, y = scatter_in(rnd, R)
        hopper(A, "cv_saltcrystal", rnd, x, y, rnd.uniform(0.01, 0.04))
    for _ in range(14):
        x, y = scatter_in(rnd, R)
        stone(A, "cv_basalt_dark", rnd, x, y, rnd.uniform(0.006, 0.02), cuts=(2, 4))
    return A.finish()


def cv_glass(name, seed):
    rnd = random.Random(seed)
    A = Acc(name)
    R = 0.6
    for _ in range(rnd.randint(11, 17)):
        x, y = scatter_in(rnd, R * 0.8)
        V, F = prism(rnd, rnd.choice((3, 4, 5)), rnd.uniform(0.01, 0.025), rnd.uniform(0.04, 0.16), tip=rnd.uniform(0.2, 0.5), taper=rnd.uniform(0.5, 0.8))
        V = [(vx * 1.8, vy * 0.6, vz) for vx, vy, vz in V]                 # flattened blades
        A.add("cv_facet", place(V, (x, y, -0.01), rnd.uniform(0, TAU), (rnd.uniform(-0.5, 0.5), rnd.uniform(-0.5, 0.5))), F)
    for _ in range(24):
        x, y = scatter_in(rnd, R)
        stone(A, "cv_basalt_dark", rnd, x, y, 0.006 + 0.03 * rnd.random() ** 2, cuts=(3, 6), lump=0.1)
    return A.finish()


# ============================================================================================ VERDANTIS
def vd_moss(name, seed):
    rnd = random.Random(seed)
    A = Acc(name)
    R = 0.7
    for _ in range(rnd.randint(6, 10)):
        x, y = scatter_in(rnd, R * 0.85)
        r = 0.05 + 0.2 * rnd.random() ** 1.5
        V, F = dome(rnd, r, r * rnd.uniform(0.25, 0.45), segs=12, rings=5, lump=0.15, seed=rnd.uniform(0, 50))
        A.add("vd_moss_c", place(V, (x, y, 0.0), rnd.uniform(0, TAU)), F)
        for _ in range(int(r * 160)):
            a, rr = rnd.uniform(0, TAU), r * math.sqrt(rnd.random()) * 0.9
            hz = r * 0.35 * math.sqrt(max(0.0, 1 - (rr / r) ** 2))
            blade(A, "vd_grass" if rnd.random() < 0.7 else "vd_reed", x + math.cos(a) * rr, y + math.sin(a) * rr, rnd.uniform(0.012, 0.03), 0.003, rnd,
                  lean=(0.1, 0.7), segs=2, z0=hz - 0.008)
    for _ in range(30):
        x, y = scatter_in(rnd, R)
        blade(A, "vd_twig", x, y, rnd.uniform(0.02, 0.05), 0.0025, rnd, lean=(1.45, 1.55), segs=2, z0=0.002)
    for _ in range(18):
        x, y = scatter_in(rnd, R)
        blade(A, "vd_grass", x, y, rnd.uniform(0.06, 0.16), 0.006, rnd, lean=(0.2, 1.1))
    return A.finish()


def vd_litter(name, seed):
    rnd = random.Random(seed)
    A = Acc(name)
    R = 0.7
    for _ in range(rnd.randint(3, 6)):
        x, y = scatter_in(rnd, R)
        a = rnd.uniform(0, TAU)
        L = rnd.uniform(0.15, 0.5)
        pts, rr = [], rnd.uniform(0.004, 0.012)
        for i in range(6):
            t = i / 5
            a += rnd.uniform(-0.3, 0.3)
            pts.append((x + math.cos(a) * L * t, y + math.sin(a) * L * t, rr * 0.6 + 0.01 * math.sin(t * math.pi) * rnd.random()))
        V, F = tube(pts, [rr * (1 - 0.5 * i / 5) for i in range(6)], 5)
        A.add("vd_twig", V, F)
    for _ in range(rnd.randint(4, 8)):
        x, y = scatter_in(rnd, R)
        blade(A, "vd_frond_pale", x, y, rnd.uniform(0.08, 0.2), rnd.uniform(0.01, 0.025), rnd, lean=(1.4, 1.55), segs=3, z0=0.003, curl=0.6)
    if rnd.random() < 0.8:
        cx, cy = scatter_in(rnd, R * 0.7)
        for _ in range(rnd.randint(3, 8)):
            x, y = cx + rnd.gauss(0, 0.05), cy + rnd.gauss(0, 0.05)
            h = rnd.uniform(0.02, 0.07)
            r = h * rnd.uniform(0.35, 0.6)
            lean = (rnd.uniform(-0.2, 0.2), rnd.uniform(-0.2, 0.2))
            V, F = tube([(0, 0, -0.01), (0, 0, h * 0.5), (0, 0, h)], [r * 0.2, r * 0.17, r * 0.15], 6)
            A.add("vd_capstem", place(V, (x, y, 0), 0, lean), F)
            Vc, Fc = dome(rnd, r, r * 0.55, segs=10, rings=4, lump=0.05, seed=rnd.uniform(0, 50))
            Vc = [(vx, vy, vz + h) for vx, vy, vz in Vc]
            A.add("vd_cap", place(Vc, (x, y, 0), 0, lean), Fc)
    for _ in range(16):
        x, y = scatter_in(rnd, R)
        blade(A, "vd_grass", x, y, rnd.uniform(0.05, 0.14), 0.006, rnd)
    return A.finish()


# ============================================================================================ NIVALITH
def nv_shards(name, seed):
    rnd = random.Random(seed)
    A = Acc(name)
    R = 0.7
    for _ in range(rnd.randint(3, 6)):
        cx, cy = scatter_in(rnd, R * 0.75)
        for _ in range(rnd.randint(4, 10)):
            x, y = cx + rnd.gauss(0, 0.045), cy + rnd.gauss(0, 0.045)
            V, F = prism(rnd, rnd.choice((4, 5, 6)), rnd.uniform(0.008, 0.028), rnd.uniform(0.03, 0.2), tip=rnd.uniform(0.15, 0.45), taper=rnd.uniform(0.6, 0.9))
            A.add("nv_ice_clear", place(V, (x, y, -0.01), rnd.uniform(0, TAU), (rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6))), F)
    for _ in range(45):
        x, y = scatter_in(rnd, R)
        s = rnd.uniform(0.008, 0.028)
        V = [(-s, -s * 0.15, 0), (s, -s * 0.15, 0), (s * 0.6, s * 0.15, s * 1.4), (-s * 0.6, s * 0.15, s * 1.4)]
        A.add("nv_frost", place(V, (x, y, -0.003), rnd.uniform(0, TAU), (rnd.uniform(-0.5, 0.5), 0)), [(0, 1, 2, 3)])
    for _ in range(40):
        x, y = scatter_in(rnd, R)
        stone(A, "nv_obsidian" if rnd.random() < 0.7 else "nv_froststone", rnd, x, y, 0.005 + 0.03 * rnd.random() ** 2, sub=1 if rnd.random() < 0.6 else 2, cuts=(3, 6), lump=0.1)
    return A.finish()


def nv_scree(name, seed):
    rnd = random.Random(seed)
    A = Acc(name)
    R = 0.8
    for _ in range(40):
        x, y = scatter_in(rnd, R)
        r = 0.012 + 0.055 * rnd.random() ** 2.0
        stone(A, "nv_obsidian" if rnd.random() < 0.6 else "nv_froststone", rnd, x, y, r, sub=2 if r > 0.035 else 1, cuts=(3, 6), lump=0.12)
    for _ in range(80):
        x, y = scatter_in(rnd, R)
        stone(A, "nv_obsidian" if rnd.random() < 0.5 else "nv_froststone", rnd, x, y, rnd.uniform(0.004, 0.011), sub=1, cuts=(2, 4), lump=0.15)
    return A.finish()


def build():
    reset()
    objs = []
    objs += [ly_turf("lyc_turf_a", 1), ly_turf("lyc_turf_b", 2), ly_stones("lyc_stones", 3)]
    objs += [cv_grit("cvc_grit_a", 11), cv_grit("cvc_grit_b", 12), cv_salt("cvc_salt", 13), cv_glass("cvc_glass", 14)]
    objs += [vd_moss("vdc_moss_a", 21), vd_moss("vdc_moss_b", 22), vd_litter("vdc_litter", 23)]
    objs += [nv_shards("nvc_shards_a", 31), nv_shards("nvc_shards_b", 32), nv_scree("nvc_scree", 33)]
    bake_ao_parts(local_dist=0.3, sky_dist=4.0, ground_z=0.0)
    return objs


if __name__ == "__main__":
    objs = build()
    if "--preview" in sys.argv:
        grounds = ["#6e2a36"] * 3 + ["#3a3540"] * 4 + ["#2d3a22"] * 3 + ["#c9c6da"] * 2 + ["#4a4656"]
        for i, o in enumerate(objs):
            o.location = ((i % 4) * 1.8, (i // 4) * 1.8, 0)
            bpy.ops.mesh.primitive_circle_add(vertices=48, radius=0.85, fill_type="NGON", location=(o.location.x, o.location.y, -0.004))
            g = bpy.context.object
            gm = bpy.data.materials.new(f"g{i}")
            gm.use_nodes = True
            h = grounds[i].lstrip("#")
            c = [((int(h[k:k + 2], 16) / 255 + 0.055) / 1.055) ** 2.4 for k in (0, 2, 4)]
            gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*c, 1)
            gm.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.9
            g.data.materials.append(gm)
        preview("asterion_cover", (2.7, -4.2, 2.6), (2.7, 1.8, 0), res=(1400, 900), lens=35, samples=24, sky=(0.6, 0.65, 0.75), sky_strength=1.0, sun=4.0, sun_rot=(50, 0, 30))
        sys.exit(0)
    export_glb("asterion_cover")
    save_blend("asterion_cover")
