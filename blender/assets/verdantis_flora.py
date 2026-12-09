"""Verdantis's plants (Part 2 directive, section 23; IMAGES 25-26). Plants only: no animals.

IMAGE 26: very tall jagged silhouettes rising to enormous branched tops; long spined limbs whose split ends, with
pale serrated inner edges, read from a distance like great open jaws (they are plant limbs: immobile, flexing a
little in the wind); spiny crowns; broad curled leaves; yellow glowing lumps and teal orbs near the ground; dense
blue-green grass; knobby roots, rounded stones, reeds in the black water.

  spirefern_a/b, spirefern_far   giant thorned botanical towers (the Spirefern Cathedral), about 45 m tall
  jawtree                        a curved trunk with one great jaw limb (14 m)
  spinebush                      a spiny crown on a short trunk (6 m)
  glassleaf                      a tree hung with transparent leaf membranes (Glassleaf Fen)
  broadleaf                      a rosette of broad curled leaves with pale veins
  lumps                          bioluminescent yellow lumps (Lumen Glen)
  orbs                           teal glowing orbs on thin stalks
  grass, grass_far               dense blue-green grass with pale tips
  roots                          knobby root arches
  stone                          rounded stones with moss
  reeds                          reeds standing in the marsh water

Every part stands on its own origin at ground level (+Z up). Blades and leaves: uv.v along the blade (0 base, 1 tip).
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
sys.path.insert(0, os.path.dirname(__file__))
from bl import *  # noqa: E402,F403
import bmesh  # noqa: E402
from mathutils import Vector, noise  # noqa: E402
from lyravia_flora import strip, blade, blob, tube_path  # noqa: E402

UP = Vector((0, 0, 1))
TAU = math.tau


# ============================================================================================ helpers
def frame(T):
    """side and up vectors across a direction"""
    S = T.cross(UP)
    if S.length < 1e-6:
        S = Vector((1, 0, 0))
    S.normalize()
    U = S.cross(T).normalized()
    return S, U


def flat_tube(P, pts, rv, rh, mat, segs=10):
    """A tube with an elliptical cross-section (rh across, rv up) along a path; radii per point."""
    rings = []
    for i, p in enumerate(pts):
        T = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        S, U = frame(T)
        ring = []
        for k in range(segs):
            a = k * TAU / segs
            ring.append(p + S * math.cos(a) * rh[i] + U * math.sin(a) * rv[i])
        rings.append(ring)
    last = pts[-1]
    rings.append([last.copy() for _ in range(segs)])
    P.loft(rings, mat=mat, closed=True, cap_a=True, cap_b=False, bevel=0)


def spine(P, base, d, L, r, mat):
    """a thorn: a thin cone"""
    d = d.normalized()
    S, U = frame(d)
    ring = [base + S * math.cos(a) * r + U * math.sin(a) * r for a in [k * TAU / 5 for k in range(5)]]
    tip = base + d * L
    P.loft([ring, [tip.copy() for _ in ring]], mat=mat, closed=True, cap_a=False, cap_b=False, bevel=0)


def path(start, d, L, n, bend=(0.0, 0.0), wob=0.0, seed=0):
    """a curving path of n+1 points: bend[0] pitches it down/up along the way, bend[1] turns it sideways"""
    pts = []
    p = Vector(start)
    dd = Vector(d).normalized()
    for i in range(n + 1):
        pts.append(p.copy())
        t = i / n
        S, U = frame(dd)
        dd = (dd + U * bend[0] / n * 2 * (t - 0.3) + S * bend[1] / n + S * wob * noise.noise(Vector((t * 4, seed, 0))) / n).normalized()
        p = p + dd * (L / n)
    return pts


def jaw_limb(P, rnd, C, azim, elev, L, R0, far=False, jaw=True):
    """A long spined limb from the crown, its far end split into two prongs (the 'jaw') with pale serrated inner
    edges; a pale ribbon along its underside."""
    d = Vector((math.cos(azim) * math.cos(elev), math.sin(azim) * math.cos(elev), math.sin(elev)))
    n = 5 if far else 14
    split = 0.62
    pts = path(C, d, L * split, int(n * split) + 1, bend=(-0.25, rnd.uniform(-0.2, 0.2)), wob=0.3, seed=rnd.random() * 9)
    rv = [R0 * (1 - 0.55 * i / (len(pts) - 1)) for i in range(len(pts))]
    rh = [r * 1.45 for r in rv]
    flat_tube(P, pts, rv, rh, "vd_frond", segs=4 if far else 10)
    end = pts[-1]
    T = (pts[-1] - pts[-2]).normalized()
    S, U = frame(T)
    R1 = rv[-1]
    if jaw:
        # the two prongs: the upper carries on and curls up at its tip, the lower drops away
        up_d = (T + U * 0.18).normalized()
        lo_d = (T - U * rnd.uniform(0.35, 0.55)).normalized()
        L2 = L * (1 - split)
        upper = path(end, up_d, L2, 8 if not far else 3, bend=(0.35, 0.0), seed=rnd.random())
        lower = path(end - U * R1 * 0.3, lo_d, L2 * rnd.uniform(0.75, 0.95), 7 if not far else 3, bend=(0.25, 0.0), seed=rnd.random())
        for prong, sign in ((upper, -1), (lower, 1)):
            rr = [R1 * (1 - 0.85 * i / (len(prong) - 1)) for i in range(len(prong))]
            flat_tube(P, prong, rr, [r * 1.3 for r in rr], "vd_frond", segs=4 if far else 9)
            if not far:
                # teeth along the inner edge (toward the other prong): pale serrations
                for i in range(1, len(prong) - 1):
                    q = prong[i]
                    Tq = (prong[i + 1] - prong[i - 1]).normalized()
                    Sq, Uq = frame(Tq)
                    for side in (-1, 1):
                        b = q + Uq * sign * rr[i] * 0.8 + Sq * side * rr[i] * 0.5
                        spine(P, b, Uq * sign + Tq * 0.35, rr[i] * 1.6 + 0.12, rr[i] * 0.18 + 0.02, "vd_tooth")
    else:
        tip = path(end, T, L * (1 - split), 6, bend=(0.2, 0.0))
        rr = [R1 * (1 - 0.9 * i / 5) for i in range(len(tip))]
        flat_tube(P, tip, rr, [r * 1.3 for r in rr], "vd_frond", segs=8)
    if far:
        return
    # thorns along the top and the flanks
    for i in range(1, len(pts) - 1):
        q = pts[i]
        Tq = (pts[i + 1] - pts[i - 1]).normalized()
        Sq, Uq = frame(Tq)
        for k in range(rnd.randint(2, 4)):
            a = rnd.uniform(-1.3, 1.3)
            dirn = (Uq * math.cos(a) + Sq * math.sin(a) + Tq * 0.3).normalized()
            b = q + (Uq * math.cos(a) * rv[i] + Sq * math.sin(a) * rh[i]) * 0.9
            spine(P, b, dirn, rnd.uniform(0.4, 1.3) * (0.6 + rv[i]), 0.08 + rv[i] * 0.14, "vd_spine")
    # the pale serrated ribbon along the underside (IMAGE 26's light undersides)
    rib, ws = [], []
    for i in range(len(pts)):
        Tq = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        Sq, Uq = frame(Tq)
        rib.append(pts[i] - Uq * rv[i] * 0.95)
        ws.append(rh[i] * (1.5 + 0.35 * (i % 2)))
    sides = []
    for i in range(len(pts)):
        Tq = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        sides.append(frame(Tq)[0])
    strip(P, rib, ws, sides, "vd_frond_pale")


def frond_spike(P, rnd, base, d, L, R0, mat="vd_frond", spines=True):
    """a stiff spiny frond pointing up and out (the crowns' upper growth); without spines (the far stand-in) it is
    a plain four-sided spike"""
    n = 6 if spines else 3
    pts = path(base, d, L, n, bend=(rnd.uniform(-0.2, 0.3), 0.0))
    rv = [R0 * (1 - 0.92 * i / n) for i in range(n + 1)]
    flat_tube(P, pts, rv, [r * 1.2 for r in rv], mat, segs=7 if spines else 4)
    if spines:
        for i in range(1, 6):
            Tq = (pts[i + 1] - pts[i - 1]).normalized()
            Sq, Uq = frame(Tq)
            for side in (-1, 1):
                spine(P, pts[i] + Sq * side * rv[i], (Sq * side + Tq * 0.6).normalized(), rnd.uniform(0.25, 0.8) * (0.5 + R0), 0.04 + rv[i] * 0.12, "vd_spine")


def trunk(P, rnd, H, R0, R1, lean=(0.0, 0.0), curve=0.0, ridges=7, mat="vd_bark", segs=14, rings=12, knobs=True):
    """a tapering trunk with vertical ridges, a slight curve and knobs; returns its top point and direction"""
    out = []
    pts = []
    for j in range(rings + 1):
        t = j / rings
        c = Vector((lean[0] * H * t + curve * H * math.sin(t * math.pi) * 0.12, lean[1] * H * t, H * t))
        pts.append(c)
        r = R0 + (R1 - R0) * t ** 0.8
        if j == 0:
            r *= 1.35
        ring = []
        for k in range(segs):
            a = k * TAU / segs
            if segs >= 20:
                # deep furrowed bark: ridges that split and rejoin up the trunk, with fine fissures between
                w = 1.4 * noise.noise(Vector((t * 2.2, R0, 0.5)))
                rid = abs(math.sin(a * ridges * 0.5 + w + t * 3))
                fis = abs(math.sin(a * ridges * 1.5 + 2.5 * noise.noise(Vector((math.cos(a) * 1.5, math.sin(a) * 1.5, t * H * 0.15)))))
                rr = r * (1 + 0.13 * (rid ** 0.6 - 0.6) + 0.035 * (fis ** 0.5 - 0.7) + 0.06 * noise.noise(Vector((math.cos(a) * 2, math.sin(a) * 2, t * 5 + R0))))
            else:
                rr = r * (1 + 0.09 * math.sin(a * ridges + t * 3) + 0.06 * noise.noise(Vector((math.cos(a) * 2, math.sin(a) * 2, t * 5 + R0))))
            ring.append(c + Vector((math.cos(a) * rr, math.sin(a) * rr, 0)))
        out.append(ring)
    # the base flares into buttress roots below ground level
    base = [Vector((p.x * 1.25, p.y * 1.25, -0.8)) for p in out[0]]
    P.loft([base] + out, mat=mat, closed=True, cap_a=True, cap_b=True, bevel=0)
    if knobs:
        for k in range(int(H / 3)):
            t = rnd.uniform(0.1, 0.9)
            a = rnd.uniform(0, TAU)
            c = pts[int(t * rings)]
            r = R0 + (R1 - R0) * t
            blob(P, (c.x + math.cos(a) * r, c.y + math.sin(a) * r, c.z), (r * 0.35, r * 0.35, r * 0.5), k + int(R0 * 10), mat, subdiv=1, amp=0.3)
    top = pts[-1]
    d = (pts[-1] - pts[-2]).normalized()
    return top, d


def epiphytes(D, src, rnd, n_beard, n_moss, zmin=3.0, size=1.0):
    """What grows on the trees of a wet world, sampled from the built tree (`src`, a Part still open): beards of
    pale hanging moss from the undersides of limbs and fronds (clusters of thin strands, the longest swaying a
    little out), and cushions of moss on the upper sides of limbs and in the forks."""
    down, up = [], []
    for f in src.bm.faces:
        c = f.calc_center_median()
        if c.z < zmin:
            continue
        a = f.calc_area()
        if a < 1e-4:
            continue
        if f.normal.z < -0.45:
            down.append((c, a, f.normal.copy()))
        elif f.normal.z > 0.6:
            up.append((c, a, f.normal.copy()))

    def pick(lst, n):
        if not lst:
            return []
        tot = sum(a for _, a, _ in lst)
        out = []
        for _ in range(n):
            x = rnd.uniform(0, tot)
            for c, a, nn in lst:
                x -= a
                if x <= 0:
                    break
            out.append((c, nn))
        return out

    V, F, U = [], [], []
    for c, nn in pick(down, n_beard):
        for k in range(rnd.randint(3, 7)):
            L = rnd.uniform(0.4, 2.6) * size * (1.0 if k else 1.3)
            p0 = c + Vector((rnd.uniform(-0.15, 0.15), rnd.uniform(-0.15, 0.15), 0.02))
            a = rnd.uniform(0, TAU)
            sd = Vector((math.cos(a), math.sin(a), 0))
            bow = Vector((-sd.y, sd.x, 0)) * rnd.uniform(-0.25, 0.25) * L
            o = len(V)
            m = 6
            for i in range(m + 1):
                t = i / m
                q = p0 + Vector((0, 0, -L * t)) + bow * math.sin(t * math.pi * 0.8) + sd * 0.04 * math.sin(t * 9 + k)
                w = (0.055 * (1 - t) + 0.008) * size
                V += [q - sd * w, q + sd * w]
                U += [(0.0, t), (1.0, t)]
            for i in range(m):
                F.append((o + i * 2, o + i * 2 + 1, o + i * 2 + 3, o + i * 2 + 2))
    if V:
        D.mesh(V, F, mat="vd_beard", uvs=U, recalc=False, bevel=0)
    for c, nn in pick(up, n_moss):
        r = rnd.uniform(0.18, 0.5) * size
        blob(D, (c.x, c.y, c.z + r * 0.05), (r * 1.3, r, r * 0.35), rnd.randrange(10000), "vd_moss_c", subdiv=1, amp=0.35, freq=2.0)


# ============================================================================================ the plants
def spirefern(name, seed, H=45.0, far=False):
    rnd = random.Random(seed)
    P = Part(name)
    th = H * rnd.uniform(0.52, 0.6)
    top, d = trunk(P, rnd, th, 2.3, 1.3, lean=(rnd.uniform(-0.04, 0.04), rnd.uniform(-0.04, 0.04)), curve=rnd.uniform(-1, 1),
                   segs=6 if far else 28, rings=5 if far else 30, knobs=not far, ridges=9)
    # the great jaw limbs, in three tiers, reaching out level and a little down: an enormous crown (IMAGE 26)
    nl = rnd.randint(8, 10)
    for k in range(nl):
        a = k * TAU / nl + rnd.uniform(-0.25, 0.25)
        tier = k % 3
        c = top + Vector((0, 0, [-3.5, 0.0, 3.0][tier]))
        jaw_limb(P, rnd, c, a, math.radians(rnd.uniform(-8, 14) + tier * 6), rnd.uniform(15, 23) * (1 - tier * 0.18), rnd.uniform(1.3, 1.8) * (1 - tier * 0.2),
                 far=far, jaw=rnd.random() < 0.7)
    # the upper crown: a dense mass of stiff spiny fronds up and out
    for k in range(rnd.randint(16, 22) if not far else 5):
        a = rnd.uniform(0, TAU)
        e = math.radians(rnd.uniform(20, 78))
        dd = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
        frond_spike(P, rnd, top + Vector((math.cos(a) * 1.5, math.sin(a) * 1.5, rnd.uniform(1, 5))), dd, rnd.uniform(6, 13), rnd.uniform(0.5, 0.9), spines=not far)
    # a cluster of the pale serrated leaves at the crown's heart (IMAGE 26 top right)
    if not far:
        for k in range(6):
            a = rnd.uniform(0, TAU)
            base = top + Vector((math.cos(a) * 0.8, math.sin(a) * 0.8, 0.5))
            blade(P, base, a, rnd.uniform(4, 7), rnd.uniform(0.7, 1.1), 30, 80, 8, "vd_frond_pale", rnd, droop=1.4)
        D = Part(name + "_lf")
        epiphytes(D, P, random.Random(seed * 77), 260, 70, zmin=th * 0.5, size=1.3)
        D.finish(sharp=60, weighted=False, part=name + "_lf")
    return P.finish(sharp=40, part=name)


def jawtree(name, seed):
    rnd = random.Random(seed)
    P = Part(name)
    top, d = trunk(P, rnd, 11.0, 0.8, 0.45, lean=(0.08, 0.0), curve=1.4, segs=22, rings=24, ridges=7)
    jaw_limb(P, rnd, top, 0.1, math.radians(12), 9.0, 0.6, jaw=True)
    jaw_limb(P, rnd, top - Vector((0, 0, 2.5)), math.pi * 0.8, math.radians(5), 5.0, 0.4, jaw=False)
    for k in range(4):
        a = rnd.uniform(0, TAU)
        frond_spike(P, rnd, top, Vector((math.cos(a) * 0.5, math.sin(a) * 0.5, 0.85)), rnd.uniform(2.5, 4.5), 0.25)
    D = Part(name + "_lf")
    epiphytes(D, P, random.Random(seed * 77), 90, 24, zmin=3.0, size=0.8)
    D.finish(sharp=60, weighted=False, part=name + "_lf")
    return P.finish(sharp=40, part=name)


def spinebush(name, seed):
    rnd = random.Random(seed)
    P = Part(name)
    top, d = trunk(P, rnd, 2.2, 0.45, 0.35, segs=10, rings=5, knobs=False)
    for k in range(rnd.randint(12, 16)):
        a = rnd.uniform(0, TAU)
        e = math.radians(rnd.uniform(-5, 55))
        dd = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)))
        frond_spike(P, rnd, top + Vector((0, 0, rnd.uniform(-0.3, 0.5))), dd, rnd.uniform(2.2, 4.0), rnd.uniform(0.18, 0.3))
    for k in range(5):
        a = rnd.uniform(0, TAU)
        blade(P, top, a, rnd.uniform(1.6, 2.6), 0.45, 40, 95, 6, "vd_frond_pale", rnd, droop=1.3)
    return P.finish(sharp=40, part=name)


def glassleaf(name, seed):
    """a slender tree hung with transparent leaf membranes; drips beading on their tips"""
    rnd = random.Random(seed)
    P = Part(name)
    top, d = trunk(P, rnd, 8.0, 0.35, 0.18, lean=(0.03, 0.02), curve=0.6, segs=10, rings=8, knobs=False)
    for k in range(5):
        a = k * TAU / 5 + rnd.uniform(-0.3, 0.3)
        b0 = Vector((0, 0, rnd.uniform(4.5, 7.5)))
        br = path(b0, Vector((math.cos(a), math.sin(a), 0.5)), rnd.uniform(2.5, 4.0), 5, bend=(-0.4, 0.0))
        tube_path(P, br, [0.12 * (1 - i / 6) + 0.02 for i in range(len(br))], "vd_bark", segs=6)
        for i in (2, 4, 5):
            q = br[i]
            la = a + rnd.uniform(-0.8, 0.8)
            # a broad membrane leaf hanging down from the branch
            L = rnd.uniform(1.4, 2.6)
            w = L * rnd.uniform(0.5, 0.7)
            dd = Vector((math.cos(la) * 0.5, math.sin(la) * 0.5, -1)).normalized()
            pts = [q + dd * L * t for t in (0, 0.25, 0.5, 0.75, 1.0)]
            S = Vector((-math.sin(la), math.cos(la), 0))
            ws = [w * math.sin(math.pi * min(0.95, t + 0.08)) + 0.02 for t in (0, 0.25, 0.5, 0.75, 1.0)]
            strip(P, pts, ws, S, "vd_glassleaf")
            # a vein down the middle and a drip at the tip
            strip(P, pts, [0.025] * 5, S, "vd_vein")
            P.sphere(0.035, at=tuple(pts[-1] - Vector((0, 0, 0.04))), mat="vd_drip", segs=8, rings=5)
    return P.finish(sharp=40, part=name)


def broadleaf(name, seed):
    """a rosette of broad, curling leaves with pale veins (IMAGE 26 right)"""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(rnd.randint(5, 8)):
        a = k * TAU / 7 + rnd.uniform(-0.3, 0.3)
        L = rnd.uniform(1.3, 2.3)
        W = L * rnd.uniform(0.45, 0.6)
        d = Vector((math.cos(a), math.sin(a), 0))
        S = Vector((-d.y, d.x, 0))
        n = 8
        pts, ws, sides = [], [], []
        for i in range(n + 1):
            t = i / n
            # rising then arching over, the tip curling down
            pts.append(d * L * t * 0.9 + UP * (L * 0.75 * math.sin(t * math.pi * 0.62) - L * 0.15 * t ** 3))
            ws.append(W * math.sin(math.pi * min(0.97, t * 0.9 + 0.08)) + 0.02)
            # the blade cupped: its side vector tilted up
            sides.append((S + UP * 0.35 * math.sin(t * math.pi)).normalized())
        strip(P, pts, ws, sides, "vd_leaf")
        strip(P, [p + UP * 0.01 for p in pts], [0.035] * (n + 1), sides, "vd_vein")
    return P.finish(sharp=50, part=name)


def lumps(name, seed):
    """bioluminescent yellow lumps: soft rounded masses stacked in a cluster (Lumen Glen)"""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(rnd.randint(4, 8)):
        a = rnd.uniform(0, TAU); dd = rnd.uniform(0, 0.45)
        s = rnd.uniform(0.14, 0.32)
        blob(P, (math.cos(a) * dd, math.sin(a) * dd, s * 0.8), (s * 1.3, s, s * 0.95), seed * 9 + k, "vd_lump", subdiv=2, amp=0.15, freq=1.2, flat_bottom=0.6)
    for k in range(10):
        a = rnd.uniform(0, TAU)
        blade(P, (math.cos(a) * 0.4, math.sin(a) * 0.4, 0), a, rnd.uniform(0.25, 0.45), 0.03, 10, 50, 4, "vd_grass", rnd)
    return P.finish(sharp=60, part=name)


def orbs(name, seed):
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(rnd.randint(3, 7)):
        a = rnd.uniform(0, TAU); dd = rnd.uniform(0, 0.25)
        h = rnd.uniform(0.18, 0.5)
        base = Vector((math.cos(a) * dd, math.sin(a) * dd, 0))
        top = base + Vector((rnd.uniform(-0.05, 0.05), rnd.uniform(-0.05, 0.05), h))
        tube_path(P, [base, base.lerp(top, 0.5), top], [0.012, 0.01, 0.008], "vd_grass", segs=5)
        P.sphere(rnd.uniform(0.05, 0.09), at=tuple(top), mat="vd_orb", segs=10, rings=7)
    return P.finish(sharp=60, part=name)


def grass(name, seed, far=False):
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(10 if far else 34):
        a = rnd.uniform(0, TAU); r = rnd.uniform(0, 0.22)
        base = (math.cos(a) * r, math.sin(a) * r, 0)
        blade(P, base, rnd.uniform(0, TAU), rnd.uniform(0.35, 0.75), rnd.uniform(0.02, 0.035) * (1.6 if far else 1), rnd.uniform(0, 15), rnd.uniform(25, 70), 3 if far else 5,
              "vd_grass", rnd, droop=1.3)
    return P.finish(sharp=60, part=name)


def roots(name, seed):
    """knobby root arches looping out of the mat"""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(rnd.randint(3, 6)):
        a = rnd.uniform(0, TAU)
        L = rnd.uniform(1.2, 3.2)
        h = rnd.uniform(0.25, 0.7)
        s = Vector((math.cos(a) * rnd.uniform(0, 0.8), math.sin(a) * rnd.uniform(0, 0.8), -0.1))
        dd = Vector((math.cos(a + rnd.uniform(-0.5, 0.5)), math.sin(a + rnd.uniform(-0.5, 0.5)), 0))
        pts = [s + dd * L * t + UP * (h * math.sin(t * math.pi) - 0.1 * t) for t in [i / 8 for i in range(9)]]
        tube_path(P, pts, [0.09 + 0.04 * math.sin(i * 1.7) for i in range(9)], "vd_bark", segs=7)
        for i in (2, 5):
            blob(P, tuple(pts[i]), (0.13, 0.13, 0.12), seed * 3 + k * 7 + i, "vd_bark", subdiv=1, amp=0.3)
    return P.finish(sharp=50, part=name)


def stone(name, seed):
    rnd = random.Random(seed)
    P = Part(name)
    blob(P, (0, 0, 0.25), (rnd.uniform(0.7, 1.1), rnd.uniform(0.5, 0.8), 0.55), seed, "vd_stone", subdiv=3, amp=0.12, freq=1.1, flat_bottom=0.4)
    blob(P, (0.8, 0.3, 0.1), (0.35, 0.3, 0.25), seed + 5, "vd_stone", subdiv=2, amp=0.15, flat_bottom=0.3)
    return P.finish(sharp=60, part=name)


def reeds(name, seed):
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(18):
        a = rnd.uniform(0, TAU); r = rnd.uniform(0, 0.4)
        blade(P, (math.cos(a) * r, math.sin(a) * r, -0.3), rnd.uniform(0, TAU), rnd.uniform(1.0, 1.7), 0.025, 0, rnd.uniform(5, 18), 4, "vd_reed", rnd)
    return P.finish(sharp=60, part=name)


def build():
    reset()
    spirefern("spirefern_a", 1)
    spirefern("spirefern_b", 2, H=52.0)
    spirefern("spirefern_far", 3, far=True)
    jawtree("jawtree", 11)
    spinebush("spinebush", 12)
    glassleaf("glassleaf", 13)
    broadleaf("broadleaf", 21)
    lumps("lumps", 22)
    orbs("orbs", 23)
    grass("grass", 31)
    grass("grass_far", 32, far=True)
    roots("roots", 41)
    stone("stone", 42)
    reeds("reeds", 43)
    bake_ao_parts(local_dist=1.8)


def layout_preview():
    xs = {"spirefern_a": (0, 60), "spirefern_b": (45, 60), "spirefern_far": (90, 60), "jawtree": (-30, 20), "spinebush": (-15, 10), "glassleaf": (-2, 12),
          "broadleaf": (8, 0), "lumps": (11, 0), "orbs": (12.5, 0), "grass": (14, 0), "grass_far": (15, 0), "roots": (17, 0), "stone": (20, 0), "reeds": (23, 0),
          "spirefern_a_lf": (0, 60), "spirefern_b_lf": (45, 60), "jawtree_lf": (-30, 20)}
    for o in bpy.context.scene.objects:
        if o.parent is None and o.type == "MESH" and o.get("part") in xs:
            x, y = xs[o["part"]]
            o.location = (x, y, 0)


if __name__ == "__main__":
    build()
    if "--preview" in sys.argv:
        if "--export" in sys.argv:
            export_glb("verdantis_flora")
        layout_preview()
        preview("vd_crown", (14, 46, 20), (0, 60, 27), res=(1400, 700), lens=30, samples=24, sky=(0.55, 0.75, 0.72), sky_strength=1.2, sun=3.0, sun_rot=(55, 0, 30))
        preview("vd_big", (25, -60, 25), (35, 60, 28), res=(1400, 700), lens=35, samples=24, sky=(0.55, 0.75, 0.72), sky_strength=1.2, sun=3.0, sun_rot=(55, 0, 30))
        preview("vd_small", (12, -9, 2.5), (10, 4, 1.5), res=(1400, 700), lens=40, samples=24, sky=(0.55, 0.75, 0.72), sky_strength=1.2, sun=3.0, sun_rot=(55, 0, 30))
        sys.exit(0)
    export_glb("verdantis_flora")
    save_blend("verdantis_flora")
