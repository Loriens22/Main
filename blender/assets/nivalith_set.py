"""Nivalith's ice, glass and stone (Part 2 directive, section 24: an original world, no reference image).

A violet-white glacial and silica world: towering ridges of translucent crystalline material, wind-shaped crystal
pinnacles, storm-carved glass ridges, purple-black obsidian, salt-cemented sands, warm vents in frost-darkened stone.
No life of any kind. The crystal is drawn as two layers: a coloured core and a thin glossy see-through shell round it,
so the light catches the shell's faces and the colour sits inside it.

  pinnacle_a..d         wind-shaped crystal pinnacles, built about 14 m tall (scaled 0.5-2.2 in the game):
                        hexagonal columns with sand-blasted waists and faceted tips, single, clustered, a needle, a
                        broken stump regrown
  pinnacle_far          a reduced pinnacle for the distant tier
  fin_a/b               storm-carved glass ridges: long fins with a blunt upwind head, a tapering tail, knife crests
                        and wind flutes along their flanks (they lie along the wind in the game), about 26 m long
  giant_a/b/c           the horizon's glass ridges, built 100 m tall
  amethyst_a/b          clusters of violet crystal on obsidian (the Amethyst Scar)
  obsidian_a/b/c        obsidian boulders with conchoidal fracture faces
  iceblock_a/b          broken ice blocks from the shelf's brittle edge
  froststone            low frost-capped dark stones of the Thermal Halo
  vent                  a warm vent: a chimney of dark stone, mineral-stained, rimed with frost (the steam is the game's)
  sastrugi              wind-carved ridges of hard snow (they lie along the wind in the game)
  shard_a               small fragments of glass and crystal on the ground
  mast                  the Aurora Shelf magnetometer: an automated mast with a fluxgate boom, an all-sky camera, a
                        solar panel and a beacon lamp (equipment only)

Every part stands on its own origin at ground level (+Z up, Blender); +X is downwind for the wind-carved forms.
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
def stone(P, at, size, seed, mat, sub=1, rough=0.28, cuts=1, rot=None):
    """An angular stone: an icosphere pushed about by noise, with flat fracture planes cut through it."""
    tb = bmesh.new()
    bmesh.ops.create_icosphere(tb, subdivisions=sub, radius=1.0)
    rnd = random.Random(seed)
    sx, sy, sz = size
    planes = [Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.3, 1))).normalized() for _ in range(cuts)]
    lim = [rnd.uniform(0.35, 0.6) for _ in range(cuts)]
    for v in tb.verts:
        p = v.co.copy()
        n = noise.noise(p * 1.7 + Vector((seed, seed * 0.3, 0)))
        p *= 1 + rough * n
        for c, l in zip(planes, lim):
            d = p.dot(c)
            if d > l:
                p -= c * (d - l)
        v.co = Vector((p.x * sx, p.y * sy, p.z * sz))
    verts = [tuple(v.co) for v in tb.verts]
    faces = [tuple(v.index for v in f.verts) for f in tb.faces]
    tb.free()
    if rot is None:
        rot = (rnd.uniform(-20, 20), rnd.uniform(-20, 20), rnd.uniform(0, 360))
    P.mesh(verts, faces, mat=mat, at=at, rot=rot, bevel=0)


def frame(d):
    d = d.normalized()
    up = Vector((0, 0, 1)) if abs(d.z) < 0.95 else Vector((1, 0, 0))
    u = d.cross(up).normalized()
    v = d.cross(u).normalized()
    return d, u, v


def column(P, rnd, base, axis, H, R, core, shell=None, sides=6, rings=10, neck=0.0, term=0.22, sink=0.5, flat=0.0, twist=0.0, gap=0.06, hd=False):
    """A crystal column: a hexagonal prism along `axis` from `base`, slightly irregular, with a faceted pyramidal tip,
    optionally a sand-blasted waist low down (`neck`, fraction narrowed) and a windward face planed flat (`flat`).
    `shell`: the glossy see-through outer layer's material (drawn `gap` of R outside the core).
    hd: the close-up model: the prism's edges chamfered (narrow facets that catch the light), fine horizontal growth
    striations, and feathers of rime ice grown into the wind (-X) on the windward faces."""
    d, u, v = frame(Vector(axis))
    a0 = rnd.uniform(0, TAU)
    prof = []
    for k in range(sides):
        a = a0 + k * TAU / sides + rnd.uniform(-0.08, 0.08)
        rr = rnd.uniform(0.9, 1.08)
        x, y = math.cos(a) * rr, math.sin(a) * rr
        # the windward (-X) side planed by the wind
        if flat and x < 0:
            x *= 1 - flat
        prof.append((x, y))
    apex = (rnd.uniform(-0.25, 0.25), rnd.uniform(-0.25, 0.25))
    b = Vector(base)
    nr = rings
    if hd:
        k = len(prof)
        ch = []
        for i in range(k):
            c, pv, nx = Vector(prof[i]), Vector(prof[i - 1]), Vector(prof[(i + 1) % k])
            ch += [tuple(c.lerp(pv, 0.07)), tuple(c.lerp(nx, 0.07))]
        prof = ch
        nr = max(rings, int((H + sink) / 0.16))
    fr = random.Random(int(H * 1000 + R * 100 + base[0] * 7 + base[1] * 13))
    soff = fr.uniform(0, 100)

    def build(Rs, mat, lift):
        out = []
        for j in range(nr):
            t = j / (nr - 1)
            s = 1.0
            if neck:
                s *= 1 - neck * math.exp(-((t - 0.1) / 0.06) ** 2)
            if t > 1 - term:
                s *= max(0.0, (1 - t) / term)
            tw = twist * t
            z = -sink + (H + sink + lift) * t
            if hd and s > 1e-4:
                s *= 1 + 0.008 * math.sin(z * 38 + 3 * noise.noise(Vector((z * 0.7, soff, 0))))
            c = b + d * z
            ring = []
            for (px, py) in prof:
                x = px * math.cos(tw) - py * math.sin(tw)
                y = px * math.sin(tw) + py * math.cos(tw)
                if s <= 1e-4:
                    x, y = apex
                    ring.append(c + (u * x + v * y) * Rs * 0.15)
                else:
                    ring.append(c + (u * x + v * y) * Rs * s)
            out.append(ring)
        P.loft(out, mat=mat, closed=True, cap_a=True, cap_b=False, bevel=0)

    # the tip's facets: the termination as a separate few rings (sharp edges)
    build(R, core, 0.0)
    if shell:
        build(R * (1 + gap), shell, R * gap * 1.5)
    if hd:
        # rime feathers: thin vanes of white ice standing out into the wind from the windward faces and edges,
        # thickest high up and on the corners
        V, F = [], []
        nf = int(120 * (H / 14.0) * (R / 1.9) + 16)
        for _ in range(nf):
            t = fr.uniform(0.15, 1 - term * 0.6) ** 0.7
            i = fr.randrange(len(prof))
            px, py = prof[i]
            if px > 0.25:
                continue
            z = -sink + (H + sink) * t
            sc = 1.0 - (neck * math.exp(-((t - 0.1) / 0.06) ** 2) if neck else 0.0)
            if t > 1 - term:
                sc *= max(0.0, (1 - t) / term)
            q = b + d * z + (u * px + v * py) * R * (1 + gap) * sc
            wv = Vector((-1, 0, 0))
            L = fr.uniform(0.18, 0.6) * min(1.6, R / 1.2) * (0.6 + 0.6 * t)
            h = L * fr.uniform(0.5, 0.9)
            up = d.copy()
            sd = wv.cross(up).normalized() * fr.uniform(-0.25, 0.25)
            tip = q + (wv + Vector((0, fr.uniform(-0.35, 0.35), fr.uniform(-0.1, 0.25)))).normalized() * L
            o = len(V)
            V += [q - up * h * 0.5, q + up * h * 0.5, tip + up * h * 0.1 + sd * L * 0.2, q + sd * 0.02]
            F += [(o, o + 1, o + 2), (o + 2, o + 1, o), (o, o + 3, o + 1)]
        if V:
            P.mesh(V, F, mat="nv_rime", bevel=0)


def fin(P, rnd, L, Hm, W, core, shell=None, n=28, m=7, flutes=True, gap=0.05, sink=0.6, at=(0, 0, 0), rot=(0, 0, 0), jag=0.05):
    """A storm-carved glass ridge along +X (downwind): a blunt steep head upwind, the crest highest a quarter of the
    way along, a long tapering tail; a knife-edged crest; horizontal wind flutes along the flanks."""
    ph = rnd.uniform(0, TAU)
    # the crest's serration: alternate teeth and notches, the knife edge broken by the storms
    crest_j = [rnd.uniform(-jag, jag) + (jag * 1.4 if i % 2 else -jag * 0.6) * (1 if jag > 0.06 else 0) for i in range(n)]

    def build(grow, mat, lift):
        out = []
        for i in range(n):
            t = i / (n - 1)
            head = 1 - (1 - min(1.0, t / 0.2)) ** 2.6
            tail = (1 - max(0.0, (t - 0.24) / 0.76)) ** 1.25
            h = max(0.05, Hm * head * tail * (1 + crest_j[i])) + lift
            w = max(0.05, W * (0.35 + 0.65 * (1 - (1 - min(1.0, t / 0.12)) ** 2)) * (1 - 0.75 * max(0.0, (t - 0.3) / 0.7)) ) * grow
            x = -L * 0.35 + L * t
            ring = []
            # up the left flank, over the crest, down the right flank
            for j in range(m + 1):
                z = -sink + (h + sink) * (j / m)
                q = max(0.0, z) / h if h > 0 else 0
                y = w * (1 - q ** 1.5) * (1 + (0.07 * math.sin(z * 2.4 + ph + t * 3) if flutes else 0))
                ring.append(Vector((x, -max(0.02, y), z)))
            for j in range(m - 1, -1, -1):
                z = -sink + (h + sink) * (j / m)
                q = max(0.0, z) / h if h > 0 else 0
                y = w * (1 - q ** 1.5) * (1 + (0.07 * math.sin(z * 2.4 + ph * 1.3 + t * 3) if flutes else 0))
                ring.append(Vector((x, max(0.02, y), z)))
            out.append(ring)
        P.loft(out, mat=mat, closed=True, cap_a=True, cap_b=True, bevel=0, at=at, rot=rot)

    build(1.0, core, 0.0)
    if shell:
        build(1 + gap * 2.5, shell, Hm * gap * 0.5)


# ============================================================================================ crystal pinnacles
def pinnacle(name, seed, kind, far=False, hd=False):
    """hd: the close-up version (same shapes from the same seed; see column)."""
    rnd = random.Random(seed)
    P = Part(name + ("_hd" if hd else ""))
    core, shell = ("nv_crystal_core", None) if far else ("nv_crystal_core", "nv_crystal_shell")
    sides, rings = (6, 6) if far else (6, 12)
    if kind == "single":
        column(P, rnd, (0, 0, 0), (0.08, 0.02, 1), 14.0, 1.9, core, shell, sides=sides, rings=rings, neck=0.38, flat=0.3, term=0.2, hd=hd)
        if not far:
            column(P, rnd, (1.3, 0.8, 0), (0.35, 0.2, 1), 4.2, 0.6, core, shell, rings=8, neck=0.2, term=0.3, hd=hd)
    elif kind == "cluster":
        for k, (dx, dy, h, r, lx, ly) in enumerate(((0, 0, 12, 1.6, 0.06, 0.0), (1.7, 0.9, 8.5, 1.2, 0.22, 0.12), (-1.1, 1.4, 6.0, 1.0, -0.18, 0.2), (0.6, -1.6, 4.4, 0.8, 0.1, -0.3))):
            column(P, rnd, (dx, dy, 0), (lx, ly, 1), h, r, core, shell, sides=sides, rings=rings if k == 0 else max(6, rings - 3), neck=0.3 if k < 2 else 0.1, flat=0.25, term=0.24, hd=hd)
    elif kind == "needle":
        column(P, rnd, (0, 0, 0), (0.14, 0.04, 1), 19.0, 1.3, core, shell, sides=sides, rings=rings + 2, neck=0.3, flat=0.35, term=0.32, twist=0.4, hd=hd)
    elif kind == "stump":
        # an old broken column, the wind's waist cut deep, new crystal grown from its top
        column(P, rnd, (0, 0, 0), (0.03, 0.03, 1), 6.5, 2.6, core, shell, sides=sides, rings=8, neck=0.42, term=0.04, hd=hd)
        for k in range(4 if not far else 2):
            a = rnd.uniform(0, TAU)
            column(P, rnd, (math.cos(a) * 0.9, math.sin(a) * 0.9, 6.0), (math.cos(a) * 0.5, math.sin(a) * 0.5, 1), rnd.uniform(2.0, 4.5), rnd.uniform(0.4, 0.7),
                   core, shell, rings=6, term=0.35, sink=0.3, hd=hd)
    if not far:
        # fallen crystal and grit at the foot
        for k in range(rnd.randint(4, 7)):
            a = rnd.uniform(0, TAU)
            dd = rnd.uniform(2.2, 4.5)
            s = rnd.uniform(0.2, 0.6)
            stone(P, (math.cos(a) * dd, math.sin(a) * dd, s * 0.2), (s * 1.5, s, s * 0.6), seed * 31 + k, "nv_crystal_core", rough=0.1, cuts=2)
    return P.finish(sharp=20, part=name + ("_hd" if hd else ""))


def glass_fin(name, seed, L, H, W):
    rnd = random.Random(seed)
    P = Part(name)
    fin(P, rnd, L, H, W, "nv_glass_core", "nv_glass_shell")
    # spalled chips under the flanks
    for k in range(rnd.randint(5, 9)):
        x = rnd.uniform(-L * 0.3, L * 0.5)
        y = rnd.choice((-1, 1)) * rnd.uniform(W * 1.2, W * 2.6)
        s = rnd.uniform(0.2, 0.7)
        stone(P, (x, y, s * 0.15), (s * 1.6, s, s * 0.5), seed * 13 + k, "nv_glass_core", rough=0.12, cuts=2)
    return P.finish(sharp=22, part=name)


def giant(name, seed, kind):
    """The horizon's glass ridges, 100 m tall: fins and columns fused."""
    rnd = random.Random(seed)
    P = Part(name)
    if kind == "a":
        fin(P, rnd, 220, 100, 22, "nv_glass_core", None, n=34, m=6, jag=0.16)
        fin(P, rnd, 150, 64, 16, "nv_glass_core", None, n=26, m=6, jag=0.18, at=(30, 26, 0), rot=(0, 0, 14))
        for k in range(5):
            column(P, rnd, (-60 + k * 28, rnd.uniform(-14, 14), 0), (rnd.uniform(-0.08, 0.12), rnd.uniform(-0.1, 0.1), 1), rnd.uniform(40, 85), rnd.uniform(6, 10),
                   "nv_crystal_core", None, rings=8, neck=0.15, term=0.25, flat=0.2)
    elif kind == "b":
        for k, (dx, dy, h, r) in enumerate(((0, 0, 100, 12), (16, 6, 74, 9), (-12, 10, 62, 8), (6, -14, 50, 7), (-18, -8, 36, 6))):
            column(P, rnd, (dx, dy, 0), (dx * 0.004, dy * 0.004, 1), h, r, "nv_crystal_core", None, rings=8, neck=0.15, term=0.22, flat=0.2)
    else:
        fin(P, rnd, 160, 70, 16, "nv_glass_core", None, n=30, m=6, jag=0.18)
        fin(P, rnd, 120, 100, 14, "nv_glass_core", None, n=30, m=6, jag=0.2, at=(10, -18, 0), rot=(0, 0, -10))
        for k in range(4):
            column(P, rnd, (-30 + k * 24, rnd.uniform(-10, 10), 0), (rnd.uniform(-0.1, 0.1), rnd.uniform(-0.1, 0.1), 1), rnd.uniform(30, 70), rnd.uniform(5, 8),
                   "nv_crystal_core", None, rings=8, neck=0.15, term=0.25)
    return P.finish(sharp=20, part=name)


# ============================================================================================ ground pieces
def amethyst(name, seed, big):
    """Violet crystal radiating from a lump of obsidian (the Scar's floor and ledges)."""
    rnd = random.Random(seed)
    P = Part(name)
    s0 = 1.0 if big else 0.6
    stone(P, (0, 0, 0.1 * s0), (1.1 * s0, 0.9 * s0, 0.55 * s0), seed, "nv_obsidian", sub=2, rough=0.18, cuts=3)
    for k in range(11 if big else 6):
        a = rnd.uniform(0, TAU)
        el = rnd.uniform(0.35, 1.3)
        d = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
        b = Vector((math.cos(a) * 0.35 * s0, math.sin(a) * 0.3 * s0, 0.35 * s0))
        h = rnd.uniform(0.6, 2.4 if big else 1.3) * s0
        column(P, rnd, tuple(b), tuple(d), h, h * rnd.uniform(0.1, 0.16), "nv_amethyst_core", "nv_amethyst_shell", rings=6, term=0.3, sink=0.25, gap=0.1)
    return P.finish(sharp=20, part=name)


def obsidian(name, seed, s):
    rnd = random.Random(seed)
    P = Part(name)
    stone(P, (0, 0, s * 0.35), (s * 1.3, s, s * 0.8), seed, "nv_obsidian", sub=2, rough=0.22, cuts=4)
    for k in range(rnd.randint(2, 5)):
        a = rnd.uniform(0, TAU)
        d = rnd.uniform(s * 1.2, s * 2.0)
        q = rnd.uniform(0.15, 0.4) * s
        stone(P, (math.cos(a) * d, math.sin(a) * d, q * 0.25), (q * 1.4, q, q * 0.6), seed * 7 + k, "nv_obsidian", rough=0.2, cuts=2)
    return P.finish(sharp=24, part=name)


def iceblock(name, seed):
    """Blocks fallen from the shelf's edge: angular, glassy blue, fracture faces."""
    rnd = random.Random(seed)
    P = Part(name)
    stone(P, (0, 0, 1.2), (2.6, 2.0, 1.6), seed, "nv_iceblock", sub=3, rough=0.1, cuts=7)
    for k in range(rnd.randint(3, 6)):
        a = rnd.uniform(0, TAU)
        d = rnd.uniform(2.6, 4.6)
        q = rnd.uniform(0.3, 1.1)
        stone(P, (math.cos(a) * d, math.sin(a) * d, q * 0.4), (q * 1.3, q, q * 0.8), seed * 11 + k, "nv_iceblock", sub=2, rough=0.1, cuts=4)
    return P.finish(sharp=24, part=name)


def froststone(name, seed):
    """Low dark stones of the Thermal Halo, each capped with white rime."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(rnd.randint(4, 7)):
        a = rnd.uniform(0, TAU)
        d = rnd.uniform(0, 1.6)
        s = rnd.uniform(0.25, 0.7)
        rot = (rnd.uniform(-8, 8), rnd.uniform(-8, 8), rnd.uniform(0, 360))
        at = (math.cos(a) * d, math.sin(a) * d, s * 0.12)
        stone(P, at, (s * 1.4, s * 1.1, s * 0.42), seed * 5 + k, "nv_froststone", sub=2, rough=0.25, cuts=1, rot=rot)
        stone(P, (at[0], at[1], at[2] + s * 0.3), (s * 1.15, s * 0.85, s * 0.14), seed * 5 + k, "nv_frost", sub=2, rough=0.25, cuts=1, rot=rot)
    return P.finish(sharp=30, part=name)


def vent(name, seed):
    """A warm vent: a chimney of frost-darkened stone round a dark throat, stained, rimed with frost at its foot."""
    rnd = random.Random(seed)
    P = Part(name)
    # the chimney: an irregular stack of fused stone round the throat, its lip stained by the minerals the steam carries
    rings = []
    for j, (r, z) in enumerate(((0.95, -0.4), (0.9, 0.2), (0.7, 0.7), (0.55, 1.15), (0.5, 1.45), (0.56, 1.58))):
        ring = []
        for k in range(14):
            a = k * TAU / 14
            rr = r * (1 + 0.18 * noise.noise(Vector((math.cos(a) * 1.3, math.sin(a) * 1.3, z * 1.7 + seed))))
            ring.append(Vector((math.cos(a) * rr, math.sin(a) * rr, z + 0.06 * noise.noise(Vector((a * 2, z, seed))))))
        rings.append(ring)
    # the lip turns inward and down into the throat
    rings.append([Vector((p.x * 0.62, p.y * 0.62, 1.5)) for p in rings[-1]])
    rings.append([Vector((p.x * 0.6, p.y * 0.6, 0.6)) for p in rings[-2]])
    P.loft(rings[:5], mat="nv_vent", closed=True, cap_a=True, cap_b=False, bevel=0)
    P.loft(rings[4:], mat="nv_vent_stain", closed=True, cap_a=False, cap_b=True, bevel=0)
    # the mound of frost-darkened stone round it
    for k in range(14):
        a = rnd.uniform(0, TAU)
        d = rnd.uniform(0.7, 2.4)
        s = rnd.uniform(0.25, 0.6) * (1.2 - d * 0.25)
        stone(P, (math.cos(a) * d, math.sin(a) * d, 0.35 - d * 0.18), (s * 1.4, s * 1.1, s * 0.7), seed * 7 + k, "nv_vent", sub=2, rough=0.3, cuts=2)
    # rime in patches on the stones' tops away from the warm throat; stain on a few near it
    for k in range(7):
        a = rnd.uniform(0, TAU)
        d = rnd.uniform(1.6, 2.8)
        s = rnd.uniform(0.25, 0.5)
        stone(P, (math.cos(a) * d, math.sin(a) * d, 0.12 - d * 0.1), (s * 1.6, s * 1.2, s * 0.18), seed * 3 + k, "nv_frost", sub=2, rough=0.2, cuts=1)
    for k in range(4):
        a = rnd.uniform(0, TAU)
        s = rnd.uniform(0.12, 0.22)
        stone(P, (math.cos(a) * 0.75, math.sin(a) * 0.75, 0.75), (s * 1.4, s, s * 0.6), seed * 11 + k, "nv_vent_stain", cuts=2)
    return P.finish(sharp=30, part=name)


def sastrugi(name, seed):
    """Wind-carved ridges of hard snow: sharp prows upwind, tapering tails downwind (+X)."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(6):
        y = rnd.uniform(-2.5, 2.5)
        x = rnd.uniform(-2.0, 2.0)
        L = rnd.uniform(2.2, 5.0)
        H = rnd.uniform(0.1, 0.26)
        fin(P, rnd, L, H, H * rnd.uniform(3.5, 6.0), "nv_snowpack", None, n=12, m=4, flutes=False, sink=0.08, at=(x, y, 0), rot=(0, 0, rnd.uniform(-8, 8)))
    return P.finish(sharp=40, part=name)


def shards(name, seed):
    """Small glass and crystal fragments lying on the ground."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(8):
        a = rnd.uniform(0, TAU)
        d = rnd.uniform(0, 1.4)
        el = rnd.uniform(0.0, 0.5)
        ax = (math.cos(a + 1.3) * math.cos(el), math.sin(a + 1.3) * math.cos(el), math.sin(el))
        h = rnd.uniform(0.15, 0.5)
        column(P, rnd, (math.cos(a) * d, math.sin(a) * d, 0.03), ax, h, h * 0.18, "nv_crystal_core" if k % 3 else "nv_glass_core", None, rings=4, term=0.35, sink=0.05)
    return P.finish(sharp=24, part=name)


# ============================================================================================ the magnetometer mast
def mast():
    """The Aurora Shelf magnetometer: an automated research mast (equipment; no crew)."""
    root = Part("mast")
    # a ballasted base frame on three feet
    for k in range(3):
        a = k * TAU / 3
        foot = Vector((math.cos(a) * 1.4, math.sin(a) * 1.4, 0.0))
        top = Vector((0, 0, 1.4))
        d = top - foot
        L = d.length
        rot = (0, math.degrees(math.acos(d.z / L)), math.degrees(math.atan2(d.y, d.x)))
        root.cyl(0.035, L, at=tuple((foot + top) / 2), rot=rot, mat="metal_bare", segs=8, bevel=0)
        root.box((0.36, 0.36, 0.08), at=(foot.x, foot.y, 0.04), mat="metal_dark", bevel=0.01)
        # guy lines from the mast's head to ice screws further out
        st = Vector((math.cos(a + 0.6) * 4.2, math.sin(a + 0.6) * 4.2, 0.05))
        tp = Vector((0, 0, 6.4))
        g = tp - st
        root.cyl(0.006, g.length, at=tuple((st + tp) / 2), rot=(0, math.degrees(math.acos(g.z / g.length)), math.degrees(math.atan2(g.y, g.x))), mat="metal_dark", segs=4, bevel=0)
        root.cyl(0.025, 0.3, at=(st.x, st.y, 0.12), mat="nv_mast_orange", segs=6, bevel=0)
    # the mast in two sections
    root.cyl(0.07, 4.0, at=(0, 0, 2.0), mat="nv_mast_white", segs=12, bevel=0)
    root.cyl(0.05, 3.2, at=(0, 0, 5.6), mat="nv_mast_white", segs=12, bevel=0)
    root.cyl(0.085, 0.12, at=(0, 0, 4.0), mat="metal_dark", segs=12, bevel=0)
    # the fluxgate magnetometer on a long non-magnetic boom, away from the electronics
    root.box((2.6, 0.04, 0.04), at=(1.3, 0, 4.6), mat="nv_mast_boom", bevel=0)
    root.cyl(0.06, 0.32, at=(2.62, 0, 4.6), rot=(0, 90, 0), mat="nv_mast_white", segs=12, bevel=0.01)
    root.cyl(0.065, 0.04, at=(2.79, 0, 4.6), rot=(0, 90, 0), mat="nv_mast_orange", segs=12, bevel=0)
    root.box((1.2, 0.02, 0.02), at=(0.6, 0, 4.35), rot=(0, -12, 0), mat="metal_bare", bevel=0)
    # the all-sky camera: a box with a glass dome looking straight up
    root.box((0.42, 0.42, 0.34), at=(-0.9, 0.0, 1.62), mat="nv_mast_white", bevel=0.02)
    root.sphere(0.15, at=(-0.9, 0.0, 1.8), mat="glass", segs=16, rings=8, scale=(1, 1, 0.85))
    root.cyl(0.17, 0.03, at=(-0.9, 0.0, 1.79), mat="metal_dark", segs=16, bevel=0)
    root.box((0.9, 0.05, 0.05), at=(-0.45, 0, 1.45), mat="metal_bare", bevel=0)
    # solar panel and battery case
    root.box((0.05, 0.05, 0.6), at=(0, 0.3, 2.6), mat="metal_bare", bevel=0)
    root.box((1.3, 0.85, 0.035), at=(0, 0.55, 2.95), rot=(52, 0, 0), mat="ship_solar", bevel=0.01)
    root.box((1.34, 0.89, 0.02), at=(0, 0.54, 2.935), rot=(52, 0, 0), mat="metal_dark", bevel=0)
    root.box((0.62, 0.42, 0.46), at=(0.5, -0.65, 0.5), mat="nv_mast_white", bevel=0.02)
    for dx in (-0.24, 0.24):
        for dy in (-0.15, 0.15):
            root.cyl(0.015, 0.3, at=(0.5 + dx, -0.65 + dy, 0.13), mat="metal_bare", segs=6, bevel=0)
    root.box((0.32, 0.012, 0.2), at=(0.5, -0.437, 0.56), mat="screen", bevel=0)
    root.box((0.36, 0.01, 0.24), at=(0.5, -0.432, 0.56), mat="metal_dark", bevel=0)
    root.cyl(0.02, 0.012, at=(0.74, -0.437, 0.72), rot=(90, 0, 0), mat="emit_green", segs=8, bevel=0)
    root.cyl(0.006, 1.1, at=(0.32, -0.75, 1.27), mat="metal_dark", segs=4, bevel=0)
    root.cyl(0.012, 0.9, at=(0.25, -0.33, 0.45), rot=(0, 70, 120), mat="rubber", segs=6, bevel=0)
    # the station plate
    root.box((0.7, 0.02, 0.28), at=(0, -0.085, 1.0), mat="nv_mast_orange", bevel=0.005)
    root.text("AURORA SHELF MAGNETOMETER", size=0.042, at=(0, -0.097, 1.05), rot=(90, 0, 0), mat="paint_black", depth=0.002)
    root.text("ASV · NIVALITH · 07", size=0.035, at=(0, -0.097, 0.97), rot=(90, 0, 0), mat="paint_black", depth=0.002)
    # marker flags round the site
    for k in range(4):
        a = k * TAU / 4 + 0.3
        fx, fy = math.cos(a) * 5.0, math.sin(a) * 5.0
        root.cyl(0.01, 1.2, at=(fx, fy, 0.6), mat="metal_bare", segs=5, bevel=0)
        root.box((0.24, 0.005, 0.15), at=(fx + 0.12, fy, 1.12), mat="nv_mast_orange", bevel=0)
    m = root.finish(sharp=30, part="mast")
    lamp = Part("mast_lamp")
    lamp.cyl(0.07, 0.1, at=(0, 0, 7.27), mat="nv_mast_lamp", segs=14, bevel=0)
    lamp.finish(sharp=30, parent=m)
    return m


def build():
    reset()
    for nm, sd, k in (("pinnacle_a", 1, "single"), ("pinnacle_b", 2, "cluster"), ("pinnacle_c", 3, "needle"), ("pinnacle_d", 4, "stump")):
        pinnacle(nm, sd, k)
        pinnacle(nm, sd, k, hd=True)
    pinnacle("pinnacle_far", 11, "single", far=True)
    glass_fin("fin_a", 21, 26.0, 7.5, 1.7)
    glass_fin("fin_b", 22, 18.0, 5.0, 1.3)
    for nm, sd, k in (("giant_a", 31, "a"), ("giant_b", 32, "b"), ("giant_c", 33, "c")):
        giant(nm, sd, k)
    amethyst("amethyst_a", 41, True)
    amethyst("amethyst_b", 42, False)
    obsidian("obsidian_a", 51, 1.0)
    obsidian("obsidian_b", 52, 1.8)
    obsidian("obsidian_c", 53, 0.5)
    iceblock("iceblock_a", 61)
    iceblock("iceblock_b", 62)
    froststone("froststone", 71)
    vent("vent", 81)
    sastrugi("sastrugi", 91)
    shards("shard_a", 101)
    mast()
    bake_ao_parts(local_dist=2.0)


def layout_preview():
    xs = {"pinnacle_a": (0, 0), "pinnacle_b": (12, 0), "pinnacle_c": (24, 0), "pinnacle_d": (34, 0), "pinnacle_far": (44, 0),
          "fin_a": (6, -22), "fin_b": (36, -22), "amethyst_a": (52, -10), "amethyst_b": (55, -8), "obsidian_a": (58, -14), "obsidian_b": (63, -10),
          "obsidian_c": (60, -6), "iceblock_a": (68, -14), "iceblock_b": (76, -10), "froststone": (54, -18), "vent": (62, -20),
          "sastrugi": (72, -22), "shard_a": (50, -14), "mast": (82, -18)}
    for k in "abcd":
        xs["pinnacle_%s_hd" % k] = (xs["pinnacle_" + k][0], 30)
    for o in bpy.context.scene.objects:
        if o.parent is None and o.type == "MESH":
            p = o.get("part")
            if p in xs:
                o.location = (xs[p][0], xs[p][1], 0)
            elif p and p.startswith("giant"):
                o.location = ({"giant_a": -260, "giant_b": 0, "giant_c": 220}[p], 420, 0)


if __name__ == "__main__":
    build()
    if "--preview" in sys.argv:
        if "--export" in sys.argv:
            export_glb("nivalith_set")
        layout_preview()
        preview("nv_pinnacles_hd", (-9, 18, 8), (2, 30, 8), res=(1400, 700), lens=30, samples=32, sky=(0.55, 0.58, 0.8), sky_strength=1.1, sun=3.0, sun_rot=(70, 0, 140))
        preview("nv_pinnacles", (30, -60, 12), (34, -8, 5), res=(1400, 700), lens=35, samples=24, sky=(0.55, 0.58, 0.8), sky_strength=1.1, sun=3.0, sun_rot=(70, 0, 140))
        preview("nv_small", (64, -36, 4), (64, -14, 0.8), res=(1400, 700), lens=40, samples=24, sky=(0.55, 0.58, 0.8), sky_strength=1.1, sun=3.0, sun_rot=(55, 0, 140))
        preview("nv_giants", (0, -300, 70), (0, 420, 60), res=(1400, 700), lens=35, samples=16, sky=(0.55, 0.58, 0.8), sky_strength=1.1, sun=3.0, sun_rot=(60, 0, 140))
        sys.exit(0)
    export_glb("nivalith_set")
    save_blend("nivalith_set")
