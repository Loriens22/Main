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


def blob(P, c, radii, seed, mat, subdiv=2, amp=0.22, freq=1.6, flat_bottom=0.0, out=None):
    """A lumpy leaf mass: an icosphere pushed out by noise (and flattened underneath if asked). With `out`, the
    mass's centre, radii and surface points (position, outward normal) are appended there for the single leaves."""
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
    if out is not None:
        tb.normal_update()
        out.append({"c": Vector(c), "r": tuple(radii), "pts": [(v.co.copy(), v.normal.copy()) for v in tb.verts]})
    P._emit(tb, mat, uv_mode="box")


def _inside(p, blobs, skip, k=0.86):
    """Is p inside one of the other masses (their ellipsoids, shrunk a little)?"""
    for i, b in enumerate(blobs):
        if i == skip:
            continue
        c, r = b["c"], b["r"]
        if ((p.x - c.x) / r[0]) ** 2 + ((p.y - c.y) / r[1]) ** 2 + ((p.z - c.z) / r[2]) ** 2 < k * k:
            return True
    return False


def _leaf(acc, base, d, ref, L, w, rnd):
    """One folded, pointed leaf into acc = (verts, faces, uvs): base, the two edges, the raised midrib, the tip
    (u across, v base->tip); `ref` is the side the leaf's face turns toward."""
    side = d.cross(ref)
    if side.length < 1e-5:
        side = d.cross(Vector((1, 0, 0)) if abs(d.x) < 0.9 else Vector((0, 1, 0)))
    side.normalize()
    up = side.cross(d).normalized()
    if up.dot(ref) < 0:
        up = -up
    fold = w * rnd.uniform(0.12, 0.3)
    curl = up * (-L * rnd.uniform(0.05, 0.2))
    V, F, U = acc
    o = len(V)
    V.extend([base, base + d * L * 0.42 - side * w / 2, base + d * L * 0.45 + up * fold, base + d * L * 0.42 + side * w / 2, base + d * L + curl])
    U.extend([(0.5, 0.0), (0.0, 0.42), (0.5, 0.45), (1.0, 0.42), (0.5, 1.0)])
    F.extend([(o, o + 1, o + 2), (o, o + 2, o + 3), (o + 1, o + 4, o + 2), (o + 2, o + 4, o + 3)])


def _pick(mats, rnd):
    r = rnd.uniform(0, sum(w for _, w in mats))
    for m, wt in mats:
        r -= wt
        if r <= 0:
            return m
    return mats[-1][0]


def leaves(P, blobs, n, rnd, mats, size=(0.3, 0.55), aspect=(0.32, 0.45), out_k=0.45, sink=0.1, acc=None):
    """Single leaves over the outside of leaf masses, laid like shingles: each springs from the mass's surface and
    points down the slope of it (or any way on the flat top), tilted out a little, so they overlap and hide the
    mass; points buried inside a neighbouring mass get none. One mesh per shade (or into `acc` by shade)."""
    # by mass, weighted by its surface area (big masses get their share), then a free point on it
    cand, wts = [], []
    for bi, b in enumerate(blobs):
        pts = [(p, nrm, bi) for p, nrm in b["pts"] if not _inside(p, blobs, bi)]
        if pts:
            r = b["r"]
            cand.append(pts)
            wts.append((r[0] * r[1] + r[1] * r[2] + r[0] * r[2]) * len(pts) / len(b["pts"]))
    if not cand:
        return 0
    tw = sum(wts)
    per = acc if acc is not None else {}
    down = Vector((0, 0, -1))
    for _ in range(n):
        x = rnd.uniform(0, tw)
        for ci, w in enumerate(wts):
            x -= w
            if x <= 0:
                break
        p0, n0, bi = cand[ci][rnd.randrange(len(cand[ci]))]
        t1 = n0.cross(Vector((0.31, 0.83, 0.47))).normalized()
        t2 = n0.cross(t1)
        jit = (t1 * rnd.uniform(-1, 1) + t2 * rnd.uniform(-1, 1)) * min(q * 0.22 for q in blobs[bi]["r"])
        base = p0 + jit - n0 * sink
        td = down - n0 * down.dot(n0)
        a = rnd.uniform(0, math.tau)
        tr = t1 * math.cos(a) + t2 * math.sin(a)
        td = td.normalized() if td.length > 0.3 else tr
        d = (td * 0.75 + tr * 0.3 + n0 * out_k).normalized()
        L = rnd.uniform(*size)
        m = _pick(mats, rnd)
        _leaf(per.setdefault(m, ([], [], [])), base, d, n0, L, L * rnd.uniform(*aspect), rnd)
    if acc is None:
        for m, (V, F, U) in per.items():
            if V:
                P.mesh(V, F, mat=m, uvs=U, recalc=False, bevel=0)
    return n


def vine(P, p0, L, out, rnd, mats, acc, stem="ly_stem", sway=0.3, every=0.2, size=(0.22, 0.4)):
    """A hanging leafy vine: a thin stem curving down from p0 (bowing toward `out`), leaves alternating along it,
    smaller toward the tip."""
    out = Vector((out.x, out.y, 0)).normalized()
    sd = Vector((-out.y, out.x, 0))
    pts = [p0 + Vector((0, 0, -L * t)) + out * sway * math.sin(t * 2.2) for t in [0, 0.2, 0.4, 0.6, 0.8, 1.0]]
    strip(P, pts, [0.05, 0.045, 0.04, 0.035, 0.03, 0.02], sd, stem)
    k = 0
    t = every / L
    while t < 0.98:
        c = p0 + Vector((0, 0, -L * t)) + out * sway * math.sin(t * 2.2)
        sgn = 1 if k % 2 else -1
        d = (out * 0.55 + sd * sgn * 0.7 + Vector((0, 0, -0.45)) + Vector((rnd.uniform(-0.2, 0.2), rnd.uniform(-0.2, 0.2), rnd.uniform(-0.2, 0.1)))).normalized()
        Ls = rnd.uniform(*size) * (1.0 - 0.45 * t)
        _leaf(acc.setdefault(_pick(mats, rnd), ([], [], [])), c, d, out, Ls, Ls * rnd.uniform(0.35, 0.5), rnd)
        k += 1
        t += every / L * rnd.uniform(0.8, 1.2)


def emit_leaves(P, acc):
    for m, (V, F, U) in acc.items():
        if V:
            P.mesh(V, F, mat=m, uvs=U, recalc=False, bevel=0)


def tube_path(P, pts, radii, mat, segs=10, cap=True, sub=1, rough=0.0, seed=0, ridges=9):
    """A tube along a polyline with per-point radii (rotation-minimising frames). sub > 1 smooths the path
    (Catmull-Rom) into more rings; rough > 0 carves bark: long furrows that wander round the trunk, and knots."""
    pts = [Vector(p) for p in pts]
    if sub > 1 and len(pts) > 2:
        P2, R2 = [], []
        n = len(pts)
        for i in range(n - 1):
            p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
            for k in range(sub):
                t = k / sub
                t2, t3 = t * t, t * t * t
                P2.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
                R2.append(radii[i] + (radii[i + 1] - radii[i]) * t)
        P2.append(pts[-1])
        R2.append(radii[-1])
        pts, radii = P2, R2
    rings = []
    T0 = (pts[1] - pts[0]).normalized()
    L = UP.cross(T0)
    if L.length < 1e-6:
        L = Vector((1, 0, 0))
    L.normalize()
    acc = 0.0
    off = Vector((seed * 1.7, seed * 2.9, seed * 0.37))
    for i, p in enumerate(pts):
        if i:
            acc += (pts[i] - pts[i - 1]).length
        T = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        L = (L - T * L.dot(T)).normalized()
        N = T.cross(L)
        r = radii[i]
        ring = []
        for k in range(segs):
            a = math.tau * k / segs
            rr = r
            if rough:
                w = noise.noise(Vector((acc * 0.08, a * 0.3, 0)) + off) * 2.2
                fur = abs(math.sin(a * ridges * 0.5 + w + acc * 0.03))
                knot = max(0.0, noise.noise(Vector((math.cos(a) * 1.3, math.sin(a) * 1.3, acc * 0.35)) + off * 1.3) - 0.35) * 2.0
                rr = r * (1 + rough * (0.55 * fur - 0.3 + 0.35 * noise.noise(Vector((math.cos(a) * 3, math.sin(a) * 3, acc * 1.1)) + off) + knot))
            ring.append(p + (L * math.cos(a) + N * math.sin(a)) * rr)
        rings.append(ring)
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
def white_tree(name, seed, H=22.0, crown=9.5, far=False, hd=False):
    """IMAGE 10: a wall of gigantic white/cyan-leaved trees on very dark teal trunks; IMAGE 14: drooping fringes.
    The trunk is carved with wandering bark furrows and knots and flares into buttress roots; limbs fork into the
    crown's lobes. Three versions from one seed (each part of the tree draws from its own random stream, so they
    match): far (light), near (the crown's masses, ribbon fringes) and hd, drawn instead of the near one close to the
    viewer (<name>_hd: finer masses covered with ~5,000 single leaves, the fringes leafy vines)."""
    rT, rC, rF, rL = (random.Random(seed * m + k) for m, k in ((1, 0), (31, 7), (53, 11), (97, 13)))
    nm = name + ("_hd" if hd else "")
    T = Part(nm + "_trunk")
    C = Part(nm + "_crown")
    lean = Vector((rT.uniform(-0.4, 0.4), rT.uniform(-0.4, 0.4), 0))
    th = H * 0.62
    trunk = [Vector((0, 0, -0.4)) + lean * (z / th) ** 2 * 1.4 + Vector((0, 0, z)) for z in [0, th * 0.25, th * 0.5, th * 0.75, th]]
    radii = [1.25, 0.95, 0.82, 0.72, 0.62]
    if far:
        tube_path(T, trunk, radii, "ly_trunk", segs=8)
    else:
        tube_path(T, trunk, radii, "ly_trunk", segs=22, sub=5, rough=0.1, seed=seed, ridges=11)
    # buttress roots: flattened flanges that run out and dive into the ground
    if not far:
        for k in range(6):
            a = k * math.tau / 6 + rT.uniform(-0.3, 0.3)
            d = Vector((math.cos(a), math.sin(a), 0))
            L = rT.uniform(2.2, 3.4)
            tube_path(T, [Vector((0, 0, 2.2)) + d * 0.35, Vector((0, 0, 1.0)) + d * 1.2, Vector((0, 0, 0.1)) + d * L * 0.75, Vector((0, 0, -0.5)) + d * L],
                      [0.5, 0.4, 0.24, 0.08], "ly_trunk", segs=9, sub=3, rough=0.12, seed=seed * 3 + k, ridges=5)
    top = trunk[-1]
    # limbs to the crown's lobes, each forking once
    nl = 5 if far else 7
    for k in range(nl):
        a = k * math.tau / nl + rT.uniform(-0.3, 0.3)
        rr = crown * rT.uniform(0.45, 0.75)
        end = top + Vector((math.cos(a) * rr, math.sin(a) * rr, H * 0.18 + rT.uniform(-0.8, 1.2)))
        if not far:
            mid = top.lerp(end, 0.5) + Vector((0, 0, 1.2))
            tube_path(T, [top + Vector((0, 0, -1.6)), top.lerp(mid, 0.5) + Vector((0, 0, 0.2)), mid, end], [0.52, 0.42, 0.3, 0.14], "ly_trunk", segs=10, cap=False, sub=3,
                      rough=0.08, seed=seed * 7 + k, ridges=7)
            for j in range(2):
                b = a + rT.uniform(-0.9, 0.9)
                tip = mid + Vector((math.cos(b) * rr * 0.45, math.sin(b) * rr * 0.45, rT.uniform(1.0, 2.6)))
                tube_path(T, [mid, mid.lerp(tip, 0.5) + Vector((0, 0, 0.3)), tip], [0.2, 0.13, 0.05], "ly_trunk", segs=7, cap=False, sub=2)
    # the crown: a broad, full dome of many lumpy masses (IMAGE 10's dense white-cyan crowns)
    sub = 1 if far else (4 if hd else 2)
    blobs = []
    zc = top.z + H * 0.2
    blob(C, (top.x, top.y, zc), (crown * 0.7, crown * 0.7, H * 0.2), seed, "ly_leaf_w", subdiv=sub, amp=0.18, freq=2.2, flat_bottom=0.5, out=blobs)
    nb = 16 if not far else 6
    for k in range(nb):
        a = k * 2.39996 + seed
        q = math.sqrt((k + 0.5) / nb)
        rr = crown * 0.78 * q
        z = zc + H * 0.16 * (1 - q * q) * rC.uniform(0.8, 1.3) + rC.uniform(-0.5, 0.5)
        r = crown * rC.uniform(0.28, 0.4) * (1.15 - 0.3 * q)
        blob(C, (top.x + math.cos(a) * rr, top.y + math.sin(a) * rr, z), (r, r, r * 0.75), seed * 11 + k, "ly_leaf_w" if (k + seed) % 4 else "ly_leaf_c",
             subdiv=sub, amp=0.3, freq=2.6, flat_bottom=0.4, out=blobs)
    # hanging fringes under the crown's rim (IMAGE 14): leafy vines close up, ribbons further off
    LM = [("ly_leaflet_w", 5), ("ly_leaflet_c", 2), ("ly_leaflet_s", 2)]
    acc = {}
    for k in range(46 if not far else 20):
        a = rF.uniform(0, math.tau)
        rr = crown * rF.uniform(0.5, 0.95)
        p0 = top + Vector((math.cos(a) * rr, math.sin(a) * rr, H * 0.13 + rF.uniform(-0.6, 0.4)))
        L = rF.uniform(1.2, 4.2)
        out = Vector((math.cos(a), math.sin(a), 0))
        sw = rF.uniform(0.15, 0.4)
        if hd:
            vine(C, p0, L, out, rF, LM, acc, sway=sw)
        elif far:
            pts = [p0 + Vector((0, 0, -L * t)) + out * sw * math.sin(t * 2.2) for t in (0.0, 0.5, 1.0)]
            strip(C, pts, [0.12, 0.08, 0.02], Vector((-math.sin(a), math.cos(a), 0)), "ly_stem")
        else:
            # seen from 40 m and more, the close-range vines read as dark strands knotted with leaf clusters: a thin
            # twisting ribbon in the stem's colour, lumpy along its length (a pale straight one read as an icicle)
            n = 9
            ts = [i / (n - 1) for i in range(n)]
            pts = [p0 + Vector((0, 0, -L * t)) + out * sw * math.sin(t * 2.2) for t in ts]
            sides = [Vector((-math.sin(a + 1.1 * i), math.cos(a + 1.1 * i), 0)) for i in range(n)]
            ws = [(0.17 if i % 2 else 0.06) * (1.0 - 0.4 * t) + 0.015 for i, t in enumerate(ts)]
            ws[-1] = 0.015
            strip(C, pts, ws, sides, "ly_stem")
    if hd:
        leaves(C, blobs, int(5000 * (crown / 9.5) ** 2), rL, LM, size=(0.34, 0.62), acc=acc)
        emit_leaves(C, acc)
    t = T.finish(sharp=60, part=nm)
    c = C.finish(sharp=70, parent=t, part=nm + "_leaves")
    return t, c


# ============================================================================================ red-brown stalk with a cap
def stalk(name, seed, H=26.0, R=1.6, cap=6.5, crown=False, second=False, far=False):
    """IMAGES 11-13: thick dark red-brown stalks grow upward into giant flattened dark caps. Near versions: a fluted
    stalk (shallow vertical ribs that wander, knotted bark rings), a cap with a warty, scaly top, a rolled rim and
    radial gills hanging under it."""
    rnd = random.Random(seed)
    S = Part(name)
    G = Part(name + "_cap")
    n = 10 if far else 40
    segs = 10 if far else 36
    off = Vector((seed * 3.1, seed * 1.3, 0.7))

    def rad(t):
        return R * (1.0 - 0.28 * t) * (1 + 0.08 * math.sin(t * 31 + seed) + 0.35 * max(0, 0.12 - t) / 0.12)

    rings = []
    for i in range(n + 1):
        t = i / n
        z = H * t - (0.5 if i == 0 else 0)
        r0 = rad(t) * (1.15 if i == 0 else 1)
        ring = []
        for k in range(segs):
            a = math.tau * k / segs
            rr = r0
            if not far:
                w = noise.noise(Vector((t * 2.5, 0.3, 0)) + off) * 1.6
                rib = math.cos(a * 14 + w + t * 2.0)
                knot = sum(max(0.0, 1 - abs(z - H * j / 7) / 0.55) for j in range(1, 7)) * 0.07
                rr = r0 * (1 + 0.035 * rib + 0.03 * noise.noise(Vector((math.cos(a) * 2.5, math.sin(a) * 2.5, t * 18)) + off) + knot)
            ring.append(Vector((math.cos(a) * rr, math.sin(a) * rr, z)))
        rings.append(ring)
    S.loft(rings, mat="ly_stalk", closed=True, cap_a=True, cap_b=True, bevel=0)

    def capdisc(zc, rc, thick):
        # a flattened cap: dark top gently domed, a down-turned rolled rim, glowing gills under it
        top = [(0.0, zc + thick), (rc * 0.35, zc + thick * 0.95), (rc * 0.7, zc + thick * 0.75), (rc * 0.95, zc + thick * 0.35), (rc * 1.02, zc - thick * 0.05),
               (rc * 0.98, zc - thick * 0.35)]
        if far:
            G.lathe(top, mat="ly_cap", segs=12, bevel=0)
            G.lathe([(rc * 0.98, zc - thick * 0.35), (rc * 0.6, zc - thick * 0.2), (R * 0.9, zc - thick * 0.05)], mat="ly_gill", segs=12, bevel=0)
            return
        # the cap top as rings, wavy at the rim and lumpy
        cs = 56
        rows = []
        for j, (pr, pz) in enumerate(top):
            row = []
            for k in range(cs):
                a = math.tau * k / cs
                wav = 1 + 0.035 * math.sin(a * 7 + seed) * (pr / rc) ** 2
                lump = 0.12 * thick * noise.noise(Vector((math.cos(a) * pr * 0.6, math.sin(a) * pr * 0.6, seed)))
                row.append(Vector((math.cos(a) * pr * wav, math.sin(a) * pr * wav, pz + lump - 0.15 * thick * math.sin(a * 7 + seed) * (pr / rc) ** 3)))
            rows.append(row)
        G.loft(rows, mat="ly_cap", closed=True, cap_a=False, cap_b=False, bevel=0)
        G.lathe([(rc * 0.97, zc - thick * 0.33), (rc * 0.6, zc - thick * 0.22), (R * 0.9, zc - thick * 0.05)], mat="ly_gill", segs=cs, bevel=0)
        # gills: thin radial plates hanging under the cap, every third one short
        ng = 96
        for k in range(ng):
            a = math.tau * (k + 0.5) / ng
            d = Vector((math.cos(a), math.sin(a), 0))
            r_in = (R * 1.0) if k % 3 == 0 else rc * rnd.uniform(0.45, 0.6)
            r_out = rc * 0.95
            pts, ws = [], []
            for t in (0.0, 0.33, 0.66, 1.0):
                rr = r_in + (r_out - r_in) * t
                zz = zc - thick * (0.05 + 0.28 * (rr / rc) ** 1.5)
                pts.append(d * rr + Vector((0, 0, zz)))
                ws.append(thick * (0.18 + 0.32 * math.sin(math.pi * min(1.0, t * 1.15)) ) * 1.6)
            # a vertical ribbon: its 'width' runs downward from the cap's underside
            V, F, U = [], [], []
            for i, (p, w) in enumerate(zip(pts, ws)):
                V += [p, p - Vector((0, 0, w))]
                U += [(0.0, i / 3), (1.0, i / 3)]
            for i in range(3):
                F.append((i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1))
            G.mesh(V, F, mat="ly_gill", uvs=U, recalc=False, bevel=0)
        # warts and torn scales on the top
        for k in range(46):
            a = rnd.uniform(0, math.tau)
            q = math.sqrt(rnd.uniform(0.02, 0.85))
            pr = rc * q
            zz = zc + thick * (1.0 - 0.75 * q ** 2.2)
            rw = rnd.uniform(0.12, 0.32) * (1.2 - q * 0.5)
            G.sphere(rw, at=(math.cos(a) * pr, math.sin(a) * pr, zz - rw * 0.2), mat="ly_cap_wart", segs=8, rings=5, scale=(1, 1, 0.45))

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
def cyan_clump(name, seed, H=9.0, far=False, hd=False):
    """IMAGE 12: massive cyan-white leaf clusters / pastel fungal canopy shapes, stacked in tiers. hd (<name>_hd, close
    to the viewer instead of the near version): finer masses under single leaves, leafy vines for the fringes."""
    rT, rC, rF, rL = (random.Random(seed * m + k) for m, k in ((1, 0), (31, 7), (53, 11), (97, 13)))
    nm = name + ("_hd" if hd else "")
    T = Part(nm)
    C = Part(nm + "_leaves")
    if far:
        tube_path(T, [(0, 0, -0.3), (0.2, 0.1, H * 0.35), (-0.1, 0.25, H * 0.6)], [0.42, 0.32, 0.24], "ly_trunk", segs=8)
    else:
        tube_path(T, [(0, 0, -0.3), (0.2, 0.1, H * 0.35), (-0.1, 0.25, H * 0.6)], [0.42, 0.32, 0.24], "ly_trunk", segs=14, sub=4, rough=0.08, seed=seed, ridges=7)
    blobs = []
    sub = 1 if far else (4 if hd else 2)
    tiers = 3
    for k in range(tiers):
        t = k / (tiers - 1)
        z = H * (0.45 + 0.28 * t)
        rr = (1 - 0.45 * t) * H * 0.34
        for j in range(4 - k if not far else 2):
            a = j * math.tau / max(1, 4 - k) + rC.uniform(-0.4, 0.4) + k
            off = rr * 0.45 * (1 if j else 0)
            blob(C, (math.cos(a) * off, math.sin(a) * off, z), (rr, rr, rr * 0.6), seed * 13 + k * 5 + j, "ly_leaf_c" if (j + k) % 2 else "ly_leaf_w",
                 subdiv=sub, amp=0.25, flat_bottom=0.3, out=blobs)
    LM = [("ly_leaflet_c", 4), ("ly_leaflet_w", 2), ("ly_leaflet_s", 1)]
    acc = {}
    if not far:
        for k in range(22):
            a = rF.uniform(0, math.tau)
            rr = H * 0.32 * rF.uniform(0.6, 1.0)
            p0 = Vector((math.cos(a) * rr, math.sin(a) * rr, H * 0.42))
            L = rF.uniform(0.8, 2.4)
            if hd:
                vine(C, p0, L, Vector((math.cos(a), math.sin(a), 0)), rF, LM, acc, sway=0.15, every=0.16, size=(0.16, 0.28))
            else:
                strip(C, [p0, p0 + Vector((0, 0, -L * 0.33)), p0 + Vector((0, 0, -L * 0.66)), p0 + Vector((0, 0, -L))], [0.3, 0.24, 0.14, 0.03],
                      Vector((-math.sin(a), math.cos(a), 0)), "ly_leaflet_c")
    if hd:
        leaves(C, blobs, int(2000 * (H / 9.0) ** 2), rL, LM, size=(0.22, 0.4), acc=acc)
        emit_leaves(C, acc)
    t = T.finish(sharp=60, part=nm)
    C.finish(sharp=70, parent=t, part=nm + "_leaves")
    return t


# ============================================================================================ undergrowth
def leaf_blade(P, base, d, L, W, rnd, mat, fold=0.22, droop=0.35, wave=0.04, nu=4, nv=8):
    """A broad leaf as a small grid: an elliptical outline with a pointed tip, folded along the midrib, drooping
    toward the tip and a little wavy at the edges (u across 0..1, v base->tip)."""
    d = Vector(d).normalized()
    sd = d.cross(UP)
    if sd.length < 1e-5:
        sd = Vector((1, 0, 0))
    sd.normalize()
    up = sd.cross(d).normalized()
    ph = rnd.uniform(0, math.tau)
    V, U, F = [], [], []
    for j in range(nv + 1):
        t = j / nv
        half = W * 0.5 * math.sin(math.pi * min(1.0, t ** 0.8)) ** 0.9 * (1 - 0.25 * t)
        c = Vector(base) + d * (L * t) - up * (droop * L * t * t)
        for i in range(nu + 1):
            u = i / nu
            x = (u - 0.5) * 2
            q = c + sd * (x * half) + up * (abs(x) * fold * half + wave * L * math.sin(t * 9 + ph + x * 2) * abs(x))
            V.append(q)
            U.append((u, t))
    for j in range(nv):
        for i in range(nu):
            a0 = j * (nu + 1) + i
            F.append((a0, a0 + 1, a0 + nu + 2, a0 + nu + 1))
    P.mesh(V, F, mat=mat, uvs=U, recalc=False, bevel=0)


def fern_frond(P, base, azim, L, rnd, mat, rachis="ly_stem"):
    """A fern frond: an arching stalk with paired leaflets, longest a third of the way out, shrinking to the tip."""
    d = Vector((math.cos(azim), math.sin(azim), 0))
    sd = Vector((-d.y, d.x, 0))
    n = 16
    pts = []
    p = Vector(base)
    a0, a1 = math.radians(rnd.uniform(10, 25)), math.radians(rnd.uniform(75, 110))
    for i in range(n + 1):
        t = i / n
        th = a0 + (a1 - a0) * t ** 1.5
        pts.append(p.copy())
        p = p + (d * math.sin(th) + UP * math.cos(th)) * (L / n)
    strip(P, pts, [0.03 * (1 - i / n) + 0.006 for i in range(n + 1)], sd, rachis)
    V, U, F = [], [], []
    for i in range(2, n):
        t = i / n
        T = (pts[i + 1] - pts[i - 1]).normalized()
        nrm = T.cross(sd).normalized()
        Lp = L * 0.22 * math.sin(math.pi * min(1.0, (t - 0.08) / 0.95)) ** 0.8 + 0.02
        for sg in (-1, 1):
            dirp = (sd * sg * 0.85 + T * 0.45 - nrm * 0.15).normalized()
            w = Lp * 0.28
            c = pts[i]
            o = len(V)
            V += [c, c + dirp * Lp * 0.45 + T * w * 0.5, c + dirp * Lp, c + dirp * Lp * 0.45 - T * w * 0.5 + nrm * w * 0.2]
            U += [(0.5, 0.0), (0.0, 0.5), (0.5, 1.0), (1.0, 0.5)]
            F += [(o, o + 1, o + 2), (o, o + 2, o + 3)]
    P.mesh(V, F, mat=mat, uvs=U, recalc=False, bevel=0)


def fern(name, seed):
    """Neon cyan fronds, their tips lit (the forest floor of IMAGE 12): nine arching fronds of paired leaflets
    round a few young fiddleheads."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(9):
        a = k * math.tau / 9 + rnd.uniform(-0.2, 0.2)
        fern_frond(P, (0, 0, 0), a, rnd.uniform(0.8, 1.3), rnd, "ly_glow")
    for k in range(3):
        a = rnd.uniform(0, math.tau)
        c = Vector((math.cos(a) * 0.05, math.sin(a) * 0.05, 0.0))
        pts = [c + Vector((0, 0, 0.12 * t)) + Vector((math.cos(a), math.sin(a), 0)) * 0.04 * math.sin(t * 2.5) for t in (0, 0.33, 0.66, 1.0)]
        strip(P, pts, [0.03, 0.028, 0.025, 0.02], Vector((-math.sin(a), math.cos(a), 0)), "ly_stem")
        P.sphere(0.03, at=tuple(pts[-1]), mat="ly_glow", segs=8, rings=5, scale=(1, 1, 0.8))
    return P.finish(sharp=80, weighted=False, part=name)


def broadleaf(name, seed):
    """Big broad green leaves on curving stems (IMAGES 12-13 foreground): folded, drooping, wavy-edged blades."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(7):
        a = k * math.tau / 7 + rnd.uniform(-0.3, 0.3)
        d = Vector((math.cos(a), math.sin(a), 0))
        stem_top = d * rnd.uniform(0.25, 0.55) + Vector((0, 0, rnd.uniform(0.5, 1.25)))
        tube_path(P, [Vector((0, 0, 0)), d * 0.1 + Vector((0, 0, stem_top.z * 0.6)), stem_top], [0.025, 0.02, 0.015], "ly_stem", segs=6, cap=False, sub=3)
        L = rnd.uniform(0.6, 0.95)
        leaf_blade(P, stem_top, d + Vector((0, 0, rnd.uniform(0.1, 0.5))), L, L * rnd.uniform(0.5, 0.65), rnd, "ly_leaf_g", droop=rnd.uniform(0.2, 0.45))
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
        tube_path(P, [base, base.lerp(top, 0.5), top], [0.02, 0.016, 0.012], "ly_stem", segs=6, cap=False, sub=3)
        for j in range(7):
            b = j * math.tau / 7 + a
            dd = Vector((math.cos(b), math.sin(b), 0.12))
            leaf_blade(P, top, dd, 0.36, 0.13, rnd, "ly_leaf_y", fold=0.3, droop=0.25, nu=2, nv=5)
    return P.finish(sharp=80, weighted=False, part=name)


def blueflower(name, seed):
    """Violet-blue flower spikes (IMAGES 12-13): spikes of five-petalled florets, buds at the top, strap leaves."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(5):
        a = rnd.uniform(0, math.tau)
        base = Vector((math.cos(a) * 0.15, math.sin(a) * 0.15, 0))
        h = rnd.uniform(0.4, 0.8)
        top = base + Vector((0, 0, h))
        tube_path(P, [base, top], [0.012, 0.008], "ly_leaf_g", segs=5, cap=False)
        V, U, F = [], [], []
        nfl = 9
        for j in range(nfl):
            t = j / (nfl - 1)
            z = h * (0.5 + 0.48 * t)
            r = 0.045 * (1 - t * 0.55)
            ang = j * 2.4 + a
            c = base + Vector((math.cos(ang) * r * 0.5, math.sin(ang) * r * 0.5, z))
            if t > 0.8:
                P.sphere(r * 0.5, at=tuple(c), mat="ly_flower_b", segs=6, rings=4, scale=(1, 1, 1.3))
                continue
            o = len(V)
            V.append(c)
            U.append((0.5, 0.0))
            for pi in range(5):
                pa = ang + pi * math.tau / 5
                for e in (-0.35, 0.0, 0.35):
                    rr = r * (1.0 if e == 0 else 0.75)
                    V.append(c + Vector((math.cos(pa + e) * rr, math.sin(pa + e) * rr, r * 0.35 * (1 if e == 0 else 0.6))))
                    U.append((0.5 + e, 1.0))
            for pi in range(5):
                q = o + 1 + pi * 3
                F += [(o, q, q + 1), (o, q + 1, q + 2)]
        P.mesh(V, F, mat="ly_flower_b", uvs=U, recalc=False, bevel=0)
        blade(P, base, a, h * 0.6, 0.04, 20, 60, 3, "ly_leaf_g", rnd)
        blade(P, base, a + 2.1, h * 0.5, 0.035, 25, 70, 3, "ly_leaf_g", rnd)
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
def crystal_prism(P, rnd, base, d, h, r, mat):
    """One crystal: a hexagonal prism with chamfered edges (twelve faces, the narrow ones catching the light), faint
    growth steps up its faces, and a six-faced pyramidal tip a little off-centre."""
    d = d.normalized()
    sd = d.cross(UP if abs(d.z) < 0.95 else Vector((1, 0, 0))).normalized()
    up = sd.cross(d).normalized()
    a0 = rnd.uniform(0, math.tau)
    prof = []
    for k in range(6):
        a = a0 + k * math.tau / 6
        for e in (-0.11, 0.11):
            prof.append((math.cos(a + e) * (0.985 if e else 1), math.sin(a + e) * (0.985 if e else 1)))
    tipo = Vector((rnd.uniform(-0.2, 0.2), rnd.uniform(-0.2, 0.2)))
    rings = []
    n = 2
    for j in range(n + 1):
        t = j / n
        z = -0.2 + (h * 0.78 + 0.2) * t
        sc = r * (1 + 0.025 * math.sin(j * 2.1 + a0))
        rings.append([Vector(base) + d * z + (sd * x + up * y) * sc for x, y in prof])
    tip = Vector(base) + d * h + (sd * tipo.x + up * tipo.y) * r
    rings.append([tip.copy() for _ in prof])
    P.loft(rings, mat=mat, closed=True, cap_a=True, cap_b=False, bevel=0)


def crystals(name, seed, n=7):
    """Turquoise mineral clusters: chamfered hexagonal prisms with pointed tips splayed from a common root, a few
    small ones round the big ones, on a dark rock with chips round it."""
    rnd = random.Random(seed)
    P = Part(name)
    for k in range(n):
        h = rnd.uniform(0.5, 1.6)
        r = rnd.uniform(0.08, 0.2)
        tx, ty = math.radians(rnd.uniform(-35, 35)), math.radians(rnd.uniform(-35, 35))
        d = Vector((math.sin(ty), -math.sin(tx), math.cos(tx) * math.cos(ty)))
        crystal_prism(P, rnd, (rnd.uniform(-0.12, 0.12), rnd.uniform(-0.12, 0.12), 0.0), d, h, r, "ly_crystal")
        for j in range(1):
            dd = (d + Vector((rnd.uniform(-0.6, 0.6), rnd.uniform(-0.6, 0.6), 0.1))).normalized()
            crystal_prism(P, rnd, (rnd.uniform(-0.3, 0.3), rnd.uniform(-0.3, 0.3), 0.0), dd, h * rnd.uniform(0.2, 0.4), r * rnd.uniform(0.3, 0.5), "ly_crystal")
    blob(P, (0, 0, -0.05), (0.45, 0.38, 0.2), seed, "ly_rock_dark", subdiv=2, amp=0.3, freq=2.2)
    for k in range(6):
        a = rnd.uniform(0, math.tau)
        q = rnd.uniform(0.04, 0.1)
        blob(P, (math.cos(a) * rnd.uniform(0.5, 0.9), math.sin(a) * rnd.uniform(0.5, 0.9), q * 0.3), (q * 1.3, q, q * 0.6), seed * 9 + k, "ly_rock_dark", subdiv=1, amp=0.3)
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
        objs += list(white_tree(nm, sd, H, cr, hd=True))
    objs += list(white_tree("wtree_far", 13, 21.0, 9.0, far=True))
    objs.append(stalk("stalk_a", 21, 26.0, 1.6, 6.5))
    objs.append(stalk("stalk_b", 22, 34.0, 2.0, 7.5, crown=True))
    objs.append(stalk("stalk_c", 23, 22.0, 1.4, 5.5, second=True))
    objs.append(stalk("stalk_far", 24, 28.0, 1.7, 6.5, far=True))
    objs.append(cyan_clump("cyan_a", 31, 9.0))
    objs.append(cyan_clump("cyan_b", 32, 12.0))
    objs.append(cyan_clump("cyan_a", 31, 9.0, hd=True))
    objs.append(cyan_clump("cyan_b", 32, 12.0, hd=True))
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
    bake_ao_parts(local_dist=1.5)
    return objs


def layout_preview():
    """Arrange the parts in a row for the preview renders (export keeps them at their origins)."""
    xs = {"grass_a": (0, 0), "grass_b": (1, 0), "grass_c": (2, 0), "fern": (3, 0), "broadleaf": (4.5, 0), "umbrella": (6, 0), "blueflower": (7, 0), "bluebud": (8, 0),
          "crystal_a": (9.5, 0), "crystal_b": (11.5, 0)}
    big = {"wtree_a": (-30, 30), "wtree_b": (0, 30), "wtree_a_hd": (-30, 55), "wtree_b_hd": (0, 55), "cyan_a_hd": (-10, 40), "cyan_b_hd": (-25, 40), "stalk_a": (30, 30), "stalk_b": (50, 30), "stalk_c": (70, 30), "cyan_a": (-10, 10), "cyan_b": (-25, 10),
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
        if "--export" in sys.argv:
            export_glb("lyravia_flora")
        layout_preview()
        preview("lyflora_small", (6, -7, 2.0), (6, 0, 0.5), res=(1200, 600), lens=35, samples=32, sky=(0.35, 0.75, 0.8), sky_strength=1.2, sun=4.0, sun_rot=(50, 0, 30))
        preview("lyflora_big", (20, -70, 25), (20, 30, 15), res=(1400, 700), lens=35, samples=32, sky=(0.35, 0.75, 0.8), sky_strength=1.2, sun=4.0, sun_rot=(50, 0, 30))
        preview("lyflora_crown", (-15, 39, 9), (-30, 55, 17), res=(1200, 700), lens=30, samples=32, sky=(0.35, 0.75, 0.8), sky_strength=1.2, sun=4.0, sun_rot=(50, 0, 30))
        preview("lyflora_cap", (40, 21, 21), (30, 30, 24.5), res=(1200, 700), lens=30, samples=32, sky=(0.35, 0.75, 0.8), sky_strength=1.2, sun=4.0, sun_rot=(50, 0, 30))
        sys.exit(0)
    export_glb("lyravia_flora")
    save_blend("lyravia_flora")
