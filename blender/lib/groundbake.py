"""Tileable ground texture sets baked in Blender from real micro-geometry (Part 12).

A ground set is a square tile of the ground at its in-game size (the metres one texture repeat covers): a periodic
height-field (the soil, the crust, the ice) and thousands of scattered pieces on it (stones, grit, fibres, fallen
blades and leaves, roots, crystals, spores), every piece that crosses an edge copied across it so the tile wraps.
Each piece carries its own random value and its own local coordinates as mesh attributes, so its procedural shading
is identical in every copy; the ground's shading uses 4-D noise on a torus (x and y round two circles), which is
periodic over the tile as well.

Cycles bakes the tile onto a flat plane above it (selected to active, rays straight down):
  albedo     the shader's surface colour (emission bake, linear -> sRGB)
  normal     the tangent-space shading normal of whatever the ray hits (geometry + bump)
  height     the hit point's height (emission bake of the world z)
  rough      the shader's roughness
  ao         ambient occlusion of the micro-geometry
Colour, normal, height and roughness are baked at twice the resolution and averaged down (4 rays a texel: the
fibres and grit do not alias); occlusion at the final resolution with many samples.

Outputs (public/assets/textures):
  <set>_albedo.webp   RGB colour
  <set>_normal.webp   RGB tangent-space normal (x = +u, y = +v)
  <set>_orm.webp      R occlusion, G roughness, B height (for height-blended terrain layers), at half resolution
                      (natural ground is never metallic: the engine reads no metalness from these sets; and the
                      height is not kept in an alpha channel, which the browser's image decoding premultiplies)
and a lit 2 x 2 preview in blender/previews/ground_<set>.png.
"""
import math
import os
import random
import sys
import time

import bmesh
import bpy
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "textures"))
from texlib import fbm, voronoi, cell_random  # noqa: E402,F401
from nodes import NB, X  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.environ.get("GB_OUT") or os.path.join(ROOT, "public", "assets", "textures")
PREV = os.path.join(ROOT, "blender", "previews")
TAU = math.tau


def lin(hexc):
    """sRGB hex -> linear rgb tuple"""
    h = hexc.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


def nrm01(a):
    lo, hi = float(a.min()), float(a.max())
    return (a - lo) / (hi - lo + 1e-12)


def ss(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0 + 1e-12), 0, 1)
    return t * t * (3 - 2 * t)


# ===================================================================================================== periodic fields
class Field:
    """an n x n periodic array over the tile (row = y, column = x), sampled bilinearly with wrap at metres (x, y)"""

    def __init__(self, a, T):
        self.a = np.asarray(a, np.float64)
        self.n = self.a.shape[0]
        self.T = T

    def at(self, x, y):
        n = self.n
        fx = np.asarray(x, np.float64) / self.T * n - 0.5
        fy = np.asarray(y, np.float64) / self.T * n - 0.5
        x0 = np.floor(fx).astype(np.int64)
        y0 = np.floor(fy).astype(np.int64)
        tx, ty = fx - x0, fy - y0
        x0 %= n
        y0 %= n
        x1, y1 = (x0 + 1) % n, (y0 + 1) % n
        a = self.a
        return (a[y0, x0] * (1 - tx) + a[y0, x1] * tx) * (1 - ty) + (a[y1, x0] * (1 - tx) + a[y1, x1] * tx) * ty

    def __add__(self, o): return Field(self.a + (o.a if isinstance(o, Field) else o), self.T)
    def __mul__(self, o): return Field(self.a * (o.a if isinstance(o, Field) else o), self.T)
    __radd__ = __add__
    __rmul__ = __mul__


def pnoise(T, n, beta, seed, fmin=1.0, fmax=None, aniso=(1.0, 1.0)):
    """periodic 1/f noise 0..1 over the tile (fmin / fmax in cycles per tile)"""
    return Field(fbm(n, beta, seed, fmin, fmax, aniso), T)


def pvoronoi(T, n, cells, seed, jitter=1.0):
    """periodic Voronoi over the tile: (f1, f2, ids) as Fields / array (distances in cell sizes)"""
    f1, f2, ids = voronoi(n, cells, seed, jitter)
    return Field(f1, T), Field(f2, T), ids


class PVor:
    """periodic Voronoi cells over the tile with known centres (metres): query returns, per point, the distance to the
    nearest and second centres, the nearest cell's index and the offset from its centre (wrapped)"""

    def __init__(self, T, cells, seed, jitter=0.9):
        from scipy.spatial import cKDTree
        rng = np.random.default_rng(seed)
        g = max(1, int(round(math.sqrt(cells))))
        gx, gy = np.meshgrid(np.arange(g), np.arange(g))
        pts = np.stack([gx.ravel(), gy.ravel()], 1).astype(np.float64) + 0.5 + (rng.random((g * g, 2)) - 0.5) * jitter
        self.c = (pts / g % 1.0) * T
        self.T = T
        self.n = len(self.c)
        self.rnd = rng.random((self.n, 8))          # per-cell random values
        self.tree = cKDTree(self.c, boxsize=T)

    def query(self, x, y):
        x = np.asarray(x, np.float64)
        sh = x.shape
        q = np.stack([np.mod(x.ravel(), self.T), np.mod(np.asarray(y, np.float64).ravel(), self.T)], 1)
        d, idx = self.tree.query(q, k=2)
        off = q - self.c[idx[:, 0]]
        off = (off + self.T / 2) % self.T - self.T / 2
        return d[:, 0].reshape(sh), d[:, 1].reshape(sh), idx[:, 0].reshape(sh), off[:, 0].reshape(sh), off[:, 1].reshape(sh)


# ===================================================================================================== mesh templates
_ICO = {}


def ico(sub):
    """unit icosphere (vertices, triangles) as numpy arrays"""
    if sub not in _ICO:
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)
        V = np.array([v.co[:] for v in bm.verts], np.float64)
        F = np.array([[v.index for v in f.verts] for f in bm.faces], np.int64)
        bm.free()
        _ICO[sub] = (V, F)
    return _ICO[sub]


def rot_mat(rng, tilt=math.pi):
    """a random rotation: yaw any, pitch / roll up to tilt"""
    a, b, c = rng.uniform(0, TAU), rng.uniform(-tilt, tilt), rng.uniform(-tilt, tilt)
    ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c)
    Rz = np.array([[ca, -sa, 0], [sa, ca, 0], [0, 0, 1]])
    Rx = np.array([[1, 0, 0], [0, cb, -sb], [0, sb, cb]])
    Ry = np.array([[cc, 0, sc], [0, 1, 0], [-sc, 0, cc]])
    return Rz @ Rx @ Ry


def yaw_mat(a):
    ca, sa = math.cos(a), math.sin(a)
    return np.array([[ca, -sa, 0], [sa, ca, 0], [0, 0, 1]])


def lumpy(V, rng, amp, k=6, fmin=1.2, fmax=3.5):
    """displace a unit-sphere-ish point set radially by a sum of random plane waves (a lumpy pebble)"""
    r = np.ones(len(V))
    for _ in range(k):
        d = rng.normal(size=3)
        d /= np.linalg.norm(d)
        f = rng.uniform(fmin, fmax)
        r += amp / k * 2 * np.sin(V @ d * f * math.pi + rng.uniform(0, TAU))
    return V * r[:, None]


def chip(V, rng, cuts, depth=(0.55, 0.85)):
    """flatten the point set against random planes (fracture facets: angular clasts and blocks)"""
    for _ in range(cuts):
        n = rng.normal(size=3)
        n /= np.linalg.norm(n)
        o = rng.uniform(*depth) * np.max(V @ n)
        s = V @ n - o
        V = V - np.maximum(s, 0)[:, None] * n
    return V


def stone(rng, size, sub=2, flat=0.55, lump=0.25, cuts=0, cut_depth=(0.55, 0.85)):
    """a pebble / clast: (V, F) centred, size = (rx, ry, rz) before flattening"""
    V, F = ico(sub)
    V = lumpy(V.copy(), rng, lump)
    if cuts:
        V = chip(V, rng, cuts, cut_depth)
    V = V * np.array([size[0], size[1], size[2] * flat])
    return V, F


def ribbon(path, widths, side, twist=None):
    """a flat strip along a polyline (N x 3), widths per point, 'side' the strip's width direction per point (N x 3)
    -> (V, F quads); a tip width of 0 gives a point"""
    P = np.asarray(path, np.float64)
    S = np.asarray(side, np.float64)
    w = np.asarray(widths, np.float64)[:, None] * 0.5
    V = np.concatenate([P - S * w, P + S * w])
    N = len(P)
    i = np.arange(N - 1)
    F = np.stack([i, i + 1, N + i + 1, N + i], 1)
    return V, F


def tube(path, radii, segs=6):
    """a tube along a polyline (N x 3) with radii per point (closed at neither end) -> (V, F quads)"""
    P = np.asarray(path, np.float64)
    N = len(P)
    T = np.gradient(P, axis=0)
    T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-12
    up = np.array([0.0, 0.0, 1.0])
    rings = []
    ref = np.cross(T[0], up if abs(T[0][2]) < 0.9 else np.array([1.0, 0, 0]))
    ref /= np.linalg.norm(ref)
    for k in range(N):
        a = ref - T[k] * (ref @ T[k])
        a /= np.linalg.norm(a) + 1e-12
        b = np.cross(T[k], a)
        ref = a
        ang = np.arange(segs) / segs * TAU
        rings.append(P[k] + radii[k] * (np.cos(ang)[:, None] * a + np.sin(ang)[:, None] * b))
    V = np.concatenate(rings)
    F = []
    for k in range(N - 1):
        for s in range(segs):
            s2 = (s + 1) % segs
            F.append((k * segs + s, k * segs + s2, (k + 1) * segs + s2, (k + 1) * segs + s))
    return V, np.array(F, np.int64)


def prism(sides, r, h, tip=0.3, taper=0.85, rng=None):
    """a crystal: an n-sided prism of radius r and height h (base at z = 0), narrowing by `taper` and ending in a
    pyramid `tip` of its height -> (V, F)"""
    ang = np.arange(sides) / sides * TAU + (rng.uniform(0, TAU) if rng else 0.0)
    rr = r * (1 + (rng.uniform(-0.15, 0.15, sides) if rng else 0))
    ring0 = np.stack([np.cos(ang) * rr, np.sin(ang) * rr, np.zeros(sides)], 1)
    hb = h * (1 - tip)
    ring1 = np.stack([np.cos(ang) * rr * taper, np.sin(ang) * rr * taper, np.full(sides, hb)], 1)
    V = np.concatenate([ring0, ring1, [[0, 0, h]], [[0, 0, 0]]])
    F = []
    for s in range(sides):
        s2 = (s + 1) % sides
        F.append((s, s2, sides + s2, sides + s))
        F.append((sides + s, sides + s2, 2 * sides, 2 * sides))
        F.append((s2, s, 2 * sides + 1, 2 * sides + 1))
    F = [f if f[2] != f[3] else f[:3] for f in F]
    return V, F


# ===================================================================================================== the tile
class Tile:
    """the micro-scene: a periodic height-field and the pieces scattered on it, per material"""
    HF = 1.0                 # height-field grid scale (the bake resolution / 2048)

    def __init__(self, name, T, seed=1, zr=(-0.05, 0.1)):
        self.name, self.T = name, T
        self.rng = np.random.default_rng(seed)
        self.r = random.Random(seed)
        self.zr = zr
        self.buf = {}            # mat -> dict(V=[], F=[], var=[], loc=[], n=0)
        self.mats = {}
        self.ground = None       # Field: ground height

    # ----------------------------------------------------------------------------------------------- geometry
    def _put(self, mat, V, F, var, loc):
        b = self.buf.setdefault(mat, dict(V=[], F=[], var=[], loc=[], n=0))
        b["V"].append(V)
        b["F"].append([[i + b["n"] for i in f] for f in F] if not isinstance(F, np.ndarray) else F + b["n"])
        b["var"].append(np.full(len(V), var, np.float32) if np.isscalar(var) else np.asarray(var, np.float32))
        b["loc"].append(loc)
        b["n"] += len(V)

    def piece(self, mat, V, F, var=None, loc=None, margin=None):
        """add a piece (world coordinates); copies across the tile edges it crosses"""
        V = np.asarray(V, np.float64)
        var = self.r.random() if var is None else var
        if loc is None:
            c = V.mean(0)
            loc = (V - c) + np.array([self.r.uniform(-50, 50), self.r.uniform(-50, 50), self.r.uniform(-50, 50)])
        T = self.T
        lo, hi = V[:, :2].min(0), V[:, :2].max(0)
        m = 0.0 if margin is None else margin
        for dx in (-T, 0.0, T):
            for dy in (-T, 0.0, T):
                if hi[0] + dx < -m - 0.02 * T or lo[0] + dx > T + m + 0.02 * T:
                    continue
                if hi[1] + dy < -m - 0.02 * T or lo[1] + dy > T + m + 0.02 * T:
                    continue
                self._put(mat, V + np.array([dx, dy, 0.0]), F, var, loc)

    def place(self, mat, V, F, x, y, z=None, R=None, sink=0.0, var=None, scale=1.0, loc=None):
        """a piece made at the origin, rotated by R, set at (x, y) on the ground (z = ground - sink); loc (per vertex)
        overrides the local shading coordinates"""
        V = np.asarray(V, np.float64) * scale
        if R is not None:
            V = V @ R.T
        zz = (self.ground.at(x, y) if self.ground is not None else 0.0) - sink if z is None else z
        if loc is None:
            loc = np.asarray(V) / max(scale, 1e-6) + np.array([self.r.uniform(-50, 50), self.r.uniform(-50, 50), self.r.uniform(-50, 50)])
        self.piece(mat, V + np.array([x, y, zz]), F, var=var, loc=loc)

    def heightfield(self, mat, H, n=600, margin=0.04, var=None, loc=None):
        """the ground: a grid over the tile (and a margin round it) at heights H(x, y) (vectorised); var(x, y) -> 0..1
        and loc(x, y) -> (a, b, c) optionally carry per-vertex masks computed here (crack, rim, plate id, ...) to the
        shader as pvar / ploc (default 0)"""
        T = self.T
        m = margin * T
        n = max(64, int(n * Tile.HF))
        k = int(n * (1 + 2 * margin))
        xs = np.linspace(-m, T + m, k + 1)
        X, Y = np.meshgrid(xs, xs)
        Z = H(X, Y)
        V = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1)
        i = np.arange(k)
        a = (i[None, :] + i[:, None] * (k + 1)).ravel()
        F = np.stack([a, a + 1, a + k + 2, a + k + 1], 1)
        vv = np.zeros(len(V), np.float32) if var is None else np.clip(var(X, Y), 0.0, 1.0).ravel().astype(np.float32)
        ll = np.zeros_like(V) if loc is None else np.stack([np.broadcast_to(c, X.shape).ravel() for c in loc(X, Y)], 1)
        self._put(mat, V, F, vv, ll)

    def scatter(self, count, fn, region=None):
        """call fn(x, y, i) at `count` random points of the tile (region(x, y) -> 0..1 thins them)"""
        n = 0
        for i in range(count):
            x, y = self.r.uniform(0, self.T), self.r.uniform(0, self.T)
            if region is not None and self.r.random() > float(region(x, y)):
                continue
            fn(x, y, i)
            n += 1
        return n

    # ----------------------------------------------------------------------------------------------- build
    def build(self):
        objs = []
        for mat, b in self.buf.items():
            V = np.concatenate(b["V"]).astype(np.float32)
            Fl = []
            for f in b["F"]:
                if isinstance(f, np.ndarray):
                    Fl.extend(f.tolist())
                else:
                    Fl.extend(f)
            var = np.concatenate(b["var"]).astype(np.float32)
            loc = np.concatenate(b["loc"]).astype(np.float32)
            me = bpy.data.meshes.new(f"{self.name}_{mat}")
            me.vertices.add(len(V))
            me.vertices.foreach_set("co", V.ravel())
            tot = np.array([len(f) for f in Fl], np.int64)
            loops = np.fromiter((i for f in Fl for i in f), np.int64, int(tot.sum()))
            me.loops.add(len(loops))
            me.loops.foreach_set("vertex_index", loops)
            me.polygons.add(len(Fl))
            me.polygons.foreach_set("loop_start", np.concatenate([[0], np.cumsum(tot)[:-1]]))
            me.polygons.foreach_set("loop_total", tot)
            me.update(calc_edges=True)
            me.attributes.new("pvar", "FLOAT", "POINT").data.foreach_set("value", var)
            me.attributes.new("ploc", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", loc.ravel())
            me.shade_smooth()
            me.materials.append(self.mats[mat].mat)
            ob = bpy.data.objects.new(me.name, me)
            bpy.context.scene.collection.objects.link(ob)
            objs.append(ob)
            print(f"  {mat}: {len(V):,} verts, {len(Fl):,} faces")
        return objs


# ===================================================================================================== materials
class GM(NB):
    """a ground material: Principled BSDF (colour, roughness, bump) for the normal / occlusion bakes, and an emission
    switch for the colour, roughness and height bakes"""

    def __init__(self, tile, name):
        self.mat = bpy.data.materials.new(f"{tile.name}_{name}")
        super().__init__(self.mat)
        self.tile = tile
        tile.mats[name] = self
        self.bsdf = self.node("ShaderNodeBsdfPrincipled")
        geo = self.node("ShaderNodeNewGeometry")
        self.P = X(self, geo.outputs["Position"], "v")
        self.N = X(self, geo.outputs["Normal"], "v")
        self._col = self._rough = self._h = None

    # inputs -------------------------------------------------------------------------------------------------
    def attr(self, name, kind="f"):
        n = self.node("ShaderNodeAttribute", attribute_name=name, attribute_type="GEOMETRY")
        return X(self, n.outputs["Fac" if kind == "f" else "Vector"], kind)

    @property
    def var(self): return self.attr("pvar")
    @property
    def loc(self): return self.attr("ploc", "v")

    def tn(self, size, detail=4.0, rough=0.5, seed=0.0, kind="FBM", dist=0.0, aspect=1.0):
        """periodic noise over the tile with features of `size` metres (4-D noise on a torus); aspect > 1 stretches
        the features along y (streaks), by giving the y circle a smaller radius (no repetition); .fac, .col"""
        T = self.tile.T
        R = T / (TAU * size)
        Ry = R / aspect
        x, y, _ = self.sep(self.P)
        u, v = x * (TAU / T), y * (TAU / T)
        vec = self.vec(self.cos(u) * R + seed, self.sin(u) * R - seed * 0.7, self.cos(v) * Ry + seed * 0.3)
        return self.noise(vec, 1.0, detail, rough, kind=kind, dist=dist, w=self.sin(v) * Ry + seed * 1.3)

    def tv(self, size, feature="F1", seed=0.0, rand=1.0):
        """periodic Voronoi over the tile with cells of `size` metres (4-D, on the flat torus: undistorted);
        .dist (in cells), .col, .pos"""
        T = self.tile.T
        R = T / (TAU * size)
        x, y, _ = self.sep(self.P)
        u, v = x * (TAU / T), y * (TAU / T)
        vec = self.vec(self.cos(u) * R + seed, self.sin(u) * R - seed * 0.7, self.cos(v) * R + seed * 0.3)
        n = self.node("ShaderNodeTexVoronoi", voronoi_dimensions="4D", feature=feature)
        self.put(n.inputs["Vector"], vec)
        self.setin(n, "W", self.sin(v) * R + seed * 1.3)
        self.setin(n, "Scale", 1.0)
        self.setin(n, "Randomness", rand)
        o = {sk.name: sk for sk in n.outputs if not getattr(sk, "is_unavailable", False)}
        from nodes import _Vor
        return _Vor(X(self, o["Distance"], "f"), X(self, o["Color"], "v") if "Color" in o else None, None)

    def ln(self, scale, detail=4.0, rough=0.5, seed=0.0, kind="FBM"):
        """noise in each piece's own local coordinates (identical in every wrapped copy)"""
        return self.noise(self.loc + (seed, -seed, seed * 0.5), scale, detail, rough, kind=kind)

    def hsv(self, col, h=0.5, s=1.0, v=1.0):
        n = self.node("ShaderNodeHueSaturation")
        self.put(n.inputs["Hue"], h)
        self.put(n.inputs["Saturation"], s)
        self.put(n.inputs["Value"], v)
        self.put(n.inputs["Color"], col)
        return X(self, n.outputs[0], "v")

    def mixc(self, a, b, t):
        """mix two colours (vectors) by a float"""
        n = self.node("ShaderNodeMix", data_type="RGBA", blend_type="MIX")
        self.put(self.inp(n, "Factor_Float"), t)
        self.put(self.inp(n, "A_Color"), a)
        self.put(self.inp(n, "B_Color"), b)
        return X(self, n.outputs[2], "v")

    def pal(self, x, stops):
        """colour ramp with sRGB hex stops"""
        return self.ramp(x, [(p, lin(c)) for p, c in stops])

    # outputs ------------------------------------------------------------------------------------------------
    def set(self, color, rough, bump=None, bump_dist=0.002, bump_strength=1.0):
        self._col, self._rough = color, rough
        self.put(self.bsdf.inputs["Base Color"], color)
        self.put(self.bsdf.inputs["Roughness"], rough)
        if bump is not None:
            b = self.node("ShaderNodeBump")
            self.put(b.inputs["Height"], bump)
            self.put(b.inputs["Distance"], bump_dist)
            self.put(b.inputs["Strength"], bump_strength)
            self.nt.links.new(b.outputs[0], self.bsdf.inputs["Normal"])
        z0, z1 = self.tile.zr
        self._h = self.clamp((self.sep(self.P)[2] - z0) * (1.0 / (z1 - z0)))
        return self

    def show(self, kind):
        lk = self.nt.links
        for l in list(self.out.inputs[0].links):
            lk.remove(l)
        if kind in ("normal", "ao"):
            lk.new(self.bsdf.outputs[0], self.out.inputs[0])
            return
        v = {"albedo": self._col, "rough": self._rough, "height": self._h}[kind]
        self.emit(v)
        lk.new(self.em.outputs[0], self.out.inputs[0])


# ===================================================================================================== baking
def _setup(threads=0):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.use_denoising = False
    if threads:
        sc.render.threads_mode = "FIXED"
        sc.render.threads = threads
    if sc.world is None:
        sc.world = bpy.data.worlds.new("w")
    return sc


def _plane(T, z, res_img):
    me = bpy.data.meshes.new("gb_plane")
    me.from_pydata([(0, 0, z), (T, 0, z), (T, T, z), (0, T, z)], [], [(0, 1, 2, 3)])
    uvl = me.uv_layers.new(name="UVMap")
    for li, uv in zip(range(4), ((0, 0), (1, 0), (1, 1), (0, 1))):
        uvl.data[li].uv = uv
    ob = bpy.data.objects.new("gb_plane", me)
    bpy.context.scene.collection.objects.link(ob)
    m = bpy.data.materials.new("gb_target")
    m.use_nodes = True
    me.materials.append(m)
    return ob, m


def _bake(plane, pmat, objs, kind, size, extr, dist, samples):
    sc = bpy.context.scene
    sc.cycles.samples = samples
    img = bpy.data.images.new(f"gb_{kind}", size, size, alpha=True, float_buffer=True)
    img.colorspace_settings.name = "Non-Color"
    nt = pmat.node_tree
    tn = nt.nodes.new("ShaderNodeTexImage")
    tn.image = img
    for n in nt.nodes:
        n.select = False
    tn.select = True
    nt.nodes.active = tn
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    plane.select_set(True)
    bpy.context.view_layer.objects.active = plane
    bt = {"albedo": "EMIT", "rough": "EMIT", "height": "EMIT", "normal": "NORMAL", "ao": "AO"}[kind]
    kw = dict(type=bt, use_selected_to_active=True, cage_extrusion=extr, max_ray_distance=dist, margin=0, use_clear=True)
    if bt == "NORMAL":
        kw.update(normal_space="TANGENT")
    bpy.ops.object.bake(**kw)
    a = np.empty(size * size * 4, np.float32)
    img.pixels.foreach_get(a)
    nt.nodes.remove(tn)
    bpy.data.images.remove(img)
    return a.reshape(size, size, 4)


def _down(a, k):
    if k == 1:
        return a
    n = a.shape[0] // k
    return a.reshape(n, k, n, k, -1).mean((1, 3))


def _srgb(x):
    x = np.clip(x, 0, 1)
    return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.power(x, 1 / 2.4) - 0.055)


def _save(name, a, mode, q=90):
    """a: rows bottom-up (v = 0 first); saved top-down"""
    img = Image.fromarray((np.clip(a[::-1], 0, 1) * 255 + 0.5).astype(np.uint8), mode)
    img.save(os.path.join(OUT, name), quality=q, method=6, exact=True)


def bake_set(tile, res=2048, ss=2, ao_dist=None, ao_samples=24, threads=0, orm_res=None, normal_gain=1.0, preview=True):
    """build the tile's meshes, bake its maps and save the set"""
    t0 = time.time()
    _setup(threads)
    objs = tile.build()
    T = tile.T
    z0, z1 = tile.zr
    zlo = z0 - 0.02 * T
    plane, pmat = _plane(T, zlo, res)
    extr = (z1 - zlo) + 0.02 * T
    dist = extr + 0.02 * T
    bpy.context.scene.world.light_settings.distance = ao_dist or 0.08 * T
    maps = {}
    for kind in ("albedo", "rough", "height", "normal", "ao"):
        for gm in tile.mats.values():
            gm.show(kind)
        size = res if kind == "ao" else res * ss
        t1 = time.time()
        a = _bake(plane, pmat, objs, kind, size, extr, dist, ao_samples if kind == "ao" else 1)
        maps[kind] = _down(a, 1 if kind == "ao" else ss)
        print(f"  baked {kind} {size}px in {time.time() - t1:.0f} s")
    alb = _srgb(maps["albedo"][..., :3])
    nm = maps["normal"][..., :3] * 2 - 1
    if normal_gain != 1.0:
        nm[..., :2] *= normal_gain
    nm /= np.linalg.norm(nm, axis=-1, keepdims=True) + 1e-9
    h = np.clip(maps["height"][..., 0], 0, 1)
    rough = np.clip(maps["rough"][..., 0], 0.02, 1)
    ao = np.clip(maps["ao"][..., 0], 0, 1)
    _save(f"{tile.name}_albedo.webp", alb, "RGB", 90)
    _save(f"{tile.name}_normal.webp", nm * 0.5 + 0.5, "RGB", 92)
    orm_res = orm_res or res // 2
    k = res // orm_res
    orm = np.stack([_down(ao[..., None], k)[..., 0], _down(rough[..., None], k)[..., 0], _down(h[..., None], k)[..., 0]], -1)
    _save(f"{tile.name}_orm.webp", orm, "RGB", 90)
    if preview:
        L = np.array([-0.45, 0.35, 0.82])
        L /= np.linalg.norm(L)
        sh = np.clip(nm @ L, 0, 1) * 0.8 + 0.22
        lit = _srgb(maps["albedo"][..., :3] * (sh * (0.4 + 0.6 * ao))[..., None] * 1.4)
        tiled = np.tile(lit, (2, 2, 1))
        im = Image.fromarray((np.clip(tiled[::-1], 0, 1) * 255).astype(np.uint8), "RGB").resize((1024, 1024), Image.LANCZOS)
        os.makedirs(PREV, exist_ok=True)
        im.save(os.path.join(PREV, f"ground_{tile.name}.png"))
    print(f"{tile.name}: done in {time.time() - t0:.0f} s (height range {tile.zr})")
    return maps
