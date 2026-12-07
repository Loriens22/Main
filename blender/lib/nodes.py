"""A small expression builder for Blender shader node trees, so procedural maps can be written like array code:

    nb = NB(material)
    P = nb.sphere_from_uv()                       # unit-sphere position of each texel of an equirectangular map
    h = nb.noise(P, 3.0, detail=8).fac * 0.7 + 0.2
    col = nb.ramp(h, [(0, (0.1, 0.2, 0.3)), (1, (0.9, 0.9, 0.8))])
    nb.emit(col)

Values are `X` wrappers round node sockets: kind 'f' (float) or 'v' (vector / colour, treated as vectors). The
arithmetic operators make Math or Vector Math nodes (a float times a vector is a SCALE); python numbers and 3-tuples
are constants. Everything is evaluated by Cycles when the material is baked (see bake_equirect).
"""
import math

import bpy


class X:
    __slots__ = ("nb", "s", "k")

    def __init__(self, nb, sock, kind):
        self.nb, self.s, self.k = nb, sock, kind

    # arithmetic -------------------------------------------------------------------------------------------------
    def __add__(self, o): return self.nb.bin("ADD", self, o)
    def __radd__(self, o): return self.nb.bin("ADD", o, self)
    def __sub__(self, o): return self.nb.bin("SUBTRACT", self, o)
    def __rsub__(self, o): return self.nb.bin("SUBTRACT", o, self)
    def __mul__(self, o): return self.nb.bin("MULTIPLY", self, o)
    def __rmul__(self, o): return self.nb.bin("MULTIPLY", o, self)
    def __truediv__(self, o): return self.nb.bin("DIVIDE", self, o)
    def __rtruediv__(self, o): return self.nb.bin("DIVIDE", o, self)
    def __neg__(self): return self.nb.bin("MULTIPLY", self, -1.0)
    def __pow__(self, o): return self.nb.fn("POWER", self, o)

    @property
    def x(self): return self.nb.sep(self)[0]
    @property
    def y(self): return self.nb.sep(self)[1]
    @property
    def z(self): return self.nb.sep(self)[2]


def kind_of(v):
    if isinstance(v, X):
        return v.k
    if isinstance(v, (tuple, list)):
        return "v"
    return "f"


class NB:
    def __init__(self, mat):
        mat.use_nodes = True
        self.nt = mat.node_tree
        self.nt.nodes.clear()
        self.out = self.nt.nodes.new("ShaderNodeOutputMaterial")
        self.em = self.nt.nodes.new("ShaderNodeEmission")
        self.em.inputs["Strength"].default_value = 1.0
        self.nt.links.new(self.em.outputs[0], self.out.inputs[0])
        self._sep = {}
        self.n = 0

    # plumbing ---------------------------------------------------------------------------------------------------
    def node(self, t, **props):
        n = self.nt.nodes.new(t)
        for k, v in props.items():
            setattr(n, k, v)
        self.n += 1
        return n

    def put(self, sock, v):
        if isinstance(v, X):
            self.nt.links.new(v.s, sock)
        elif isinstance(v, (tuple, list)):
            dv = sock.default_value
            if len(dv) == 4 and len(v) == 3:
                v = tuple(v) + (1.0,)
            sock.default_value = v
        else:
            sock.default_value = float(v)

    def setin(self, n, name, v):
        """set an input by name, skipping it when the node's current mode does not use it (Blender hides those)"""
        for sk in n.inputs:
            if sk.name == name and not getattr(sk, "is_unavailable", False):
                self.put(sk, v)
                return

    def inp(self, n, ident):
        for s in n.inputs:
            if s.identifier == ident:
                return s
        return n.inputs[ident]

    def const(self, v):
        if kind_of(v) == "v":
            return self.vec(*v)
        n = self.node("ShaderNodeValue")
        n.outputs[0].default_value = float(v)
        return X(self, n.outputs[0], "f")

    # maths --------------------------------------------------------------------------------------------------------
    def bin(self, op, a, b):
        ka, kb = kind_of(a), kind_of(b)
        if ka == "f" and kb == "f":
            n = self.node("ShaderNodeMath", operation=op)
            self.put(n.inputs[0], a)
            self.put(n.inputs[1], b)
            return X(self, n.outputs[0], "f")
        # vector forms: a scalar times / over a vector is a scale
        if op in ("MULTIPLY", "DIVIDE") and (ka == "f" or kb == "f"):
            v, s = (b, a) if ka == "f" else (a, b)
            if op == "DIVIDE":
                if ka == "f":           # scalar / vector: per component
                    return self.bin("DIVIDE", (a, a, a) if not isinstance(a, X) else self.vec(a, a, a), b)
                s = 1.0 / s if not isinstance(s, X) else self.bin("DIVIDE", 1.0, s)
            n = self.node("ShaderNodeVectorMath", operation="SCALE")
            self.put(n.inputs[0], v)
            self.put(n.inputs["Scale"], s)
            return X(self, n.outputs[0], "v")
        if ka == "f":
            a = self.vec(a, a, a) if isinstance(a, X) else (a, a, a)
        if kb == "f":
            b = self.vec(b, b, b) if isinstance(b, X) else (b, b, b)
        n = self.node("ShaderNodeVectorMath", operation=op)
        self.put(n.inputs[0], a)
        self.put(n.inputs[1], b)
        return X(self, n.outputs[0], "v")

    def fn(self, op, a, b=0.0, c=0.0):
        n = self.node("ShaderNodeMath", operation=op)
        self.put(n.inputs[0], a)
        self.put(n.inputs[1], b)
        self.put(n.inputs[2], c)
        return X(self, n.outputs[0], "f")

    def vfn(self, op, a, b=(0, 0, 0)):
        n = self.node("ShaderNodeVectorMath", operation=op)
        self.put(n.inputs[0], a)
        self.put(n.inputs[1], b)
        return X(self, n.outputs[1 if op in ("DOT_PRODUCT", "LENGTH", "DISTANCE") else 0], "f" if op in ("DOT_PRODUCT", "LENGTH", "DISTANCE") else "v")

    def abs(self, a): return self.fn("ABSOLUTE", a)
    def sin(self, a): return self.fn("SINE", a)
    def cos(self, a): return self.fn("COSINE", a)
    def exp(self, a): return self.fn("EXPONENT", a)
    def sqrt(self, a): return self.fn("SQRT", a)
    def atan2(self, y, x): return self.fn("ARCTAN2", y, x)
    def acos(self, a): return self.fn("ARCCOSINE", a)
    def asin(self, a): return self.fn("ARCSINE", a)
    def fract(self, a): return self.fn("FRACT", a)
    def floor(self, a): return self.fn("FLOOR", a)
    def mod(self, a, b): return self.fn("FLOORED_MODULO", a, b)
    def min(self, a, b): return self.fn("MINIMUM", a, b)
    def max(self, a, b): return self.fn("MAXIMUM", a, b)
    def sign(self, a): return self.fn("SIGN", a)
    def smin(self, a, b, k): return self.fn("SMOOTH_MIN", a, b, k)
    def clamp(self, a, lo=0.0, hi=1.0): return self.min(self.max(a, lo), hi)
    def dot(self, a, b): return self.vfn("DOT_PRODUCT", a, b)
    def length(self, a): return self.vfn("LENGTH", a)
    def normalize(self, a): return self.vfn("NORMALIZE", a)
    def cross(self, a, b): return self.vfn("CROSS_PRODUCT", a, b)

    def smooth(self, e0, e1, x):
        """smoothstep(e0, e1, x) (e0 > e1 gives the falling form)"""
        n = self.node("ShaderNodeMapRange", data_type="FLOAT", interpolation_type="SMOOTHSTEP", clamp=True)
        self.put(n.inputs["Value"], x)
        lo, hi, a, b = (e0, e1, 0.0, 1.0) if not (isinstance(e0, (int, float)) and isinstance(e1, (int, float)) and e0 > e1) else (e1, e0, 1.0, 0.0)
        self.put(self.inp(n, "From Min"), lo)
        self.put(self.inp(n, "From Max"), hi)
        self.put(self.inp(n, "To Min"), a)
        self.put(self.inp(n, "To Max"), b)
        return X(self, n.outputs[0], "f")

    def remap(self, x, a0, a1, b0, b1, clamp=True):
        n = self.node("ShaderNodeMapRange", data_type="FLOAT", interpolation_type="LINEAR", clamp=clamp)
        self.put(n.inputs["Value"], x)
        self.put(self.inp(n, "From Min"), a0)
        self.put(self.inp(n, "From Max"), a1)
        self.put(self.inp(n, "To Min"), b0)
        self.put(self.inp(n, "To Max"), b1)
        return X(self, n.outputs[0], "f")

    def lerp(self, a, b, t):
        """a + (b - a) t for floats or vectors (t a float)"""
        if kind_of(a) == "f" and kind_of(b) == "f":
            return a + (b - a) * t
        return a + (b - a) * t if isinstance(t, X) or isinstance(t, (int, float)) else None

    def vec(self, x, y, z):
        n = self.node("ShaderNodeCombineXYZ")
        for i, v in enumerate((x, y, z)):
            self.put(n.inputs[i], v)
        return X(self, n.outputs[0], "v")

    def sep(self, v):
        # (keyed by the socket's own address: Python socket wrappers are transient, and the id() of a collected one
        # gets reused, which handed one vector's components to another)
        key = v.s.as_pointer() if isinstance(v, X) else None
        if key in self._sep:
            return self._sep[key]
        n = self.node("ShaderNodeSeparateXYZ")
        self.put(n.inputs[0], v)
        r = tuple(X(self, n.outputs[i], "f") for i in range(3))
        if key is not None:
            self._sep[key] = r
        return r

    def lum(self, c): return self.dot(c, (0.3, 0.59, 0.11))

    # coordinates --------------------------------------------------------------------------------------------------
    def uv(self):
        n = self.node("ShaderNodeTexCoord")
        return X(self, n.outputs["UV"], "v")

    def sphere_from_uv(self):
        """(P, lon, lat): unit-sphere position (x lon 0, y lon 90 E, z north) and lon / lat in radians of each texel of
        an equirectangular map (u = lon / 360 + 0.5, v = lat / 180 + 0.5)."""
        u, v, _ = self.sep(self.uv())
        lon = (u - 0.5) * (2 * math.pi)
        lat = (v - 0.5) * math.pi
        cl = self.cos(lat)
        P = self.vec(cl * self.cos(lon), cl * self.sin(lon), self.sin(lat))
        return P, lon, lat

    @staticmethod
    def dir_of(lon_deg, lat_deg):
        lo, la = math.radians(lon_deg), math.radians(lat_deg)
        return (math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la))

    def ang(self, P, lon_deg, lat_deg):
        """angular distance (degrees) from a place"""
        return self.acos(self.clamp(self.dot(P, self.dir_of(lon_deg, lat_deg)), -1.0, 1.0)) * (180 / math.pi)

    # textures -----------------------------------------------------------------------------------------------------
    def noise(self, P, scale, detail=6.0, rough=0.5, lac=2.0, kind="FBM", offset=0.0, gain=1.0, dist=0.0, w=None):
        """Noise texture: .fac (0..1 for FBM), .col (vector); kind FBM, MULTIFRACTAL, RIDGED_MULTIFRACTAL,
        HYBRID_MULTIFRACTAL, HETERO_TERRAIN"""
        n = self.node("ShaderNodeTexNoise", noise_dimensions="4D" if w is not None else "3D", noise_type=kind, normalize=kind == "FBM")
        self.put(n.inputs["Vector"], P)
        if w is not None:
            self.put(n.inputs["W"], w)
        for k, v in (("Scale", scale), ("Detail", detail), ("Roughness", rough), ("Lacunarity", lac), ("Offset", offset), ("Gain", gain), ("Distortion", dist)):
            self.setin(n, k, v)
        return _Tex(X(self, n.outputs[0], "f"), X(self, n.outputs[1], "v"))

    def voronoi(self, P, scale, feature="F1", detail=0.0, rough=0.5, rand=1.0, smooth=1.0, metric="EUCLIDEAN"):
        n = self.node("ShaderNodeTexVoronoi", voronoi_dimensions="3D", feature=feature, distance=metric)
        self.put(n.inputs["Vector"], P)
        for k, v in (("Scale", scale), ("Detail", detail), ("Roughness", rough), ("Randomness", rand), ("Smoothness", smooth)):
            self.setin(n, k, v)
        o = {sk.name: sk for sk in n.outputs if not getattr(sk, "is_unavailable", False)}
        g = lambda k, t: X(self, o[k], t) if k in o else None          # (DISTANCE_TO_EDGE has only a distance)
        return _Vor(g("Distance", "f"), g("Color", "v"), g("Position", "v"))

    def wave(self, P, scale, dist=0.0, detail=2.0, dscale=1.0, drough=0.5, axis="Z", kind="BANDS", profile="SIN", phase=0.0):
        n = self.node("ShaderNodeTexWave", wave_type=kind, wave_profile=profile)
        if kind == "BANDS":
            n.bands_direction = axis
        else:
            n.rings_direction = axis
        self.put(n.inputs["Vector"], P)
        for k, v in (("Scale", scale), ("Distortion", dist), ("Detail", detail), ("Detail Scale", dscale), ("Detail Roughness", drough), ("Phase Offset", phase)):
            self.put(n.inputs[k], v)
        return X(self, n.outputs["Factor"], "f")

    def gabor(self, P, scale, freq=2.0, aniso=1.0, orient=(1, 0, 0)):
        n = self.node("ShaderNodeTexGabor", gabor_type="3D")
        self.put(n.inputs["Vector"], P)
        self.put(n.inputs["Scale"], scale)
        self.put(n.inputs["Frequency"], freq)
        self.put(n.inputs["Anisotropy"], aniso)
        self.put(self.inp(n, "Orientation 3D"), orient)
        return _Gab(X(self, n.outputs["Value"], "f"), X(self, n.outputs["Intensity"], "f"))

    def rotate(self, v, center, axis, angle):
        n = self.node("ShaderNodeVectorRotate", rotation_type="AXIS_ANGLE")
        self.put(n.inputs["Vector"], v)
        self.put(n.inputs["Center"], center)
        self.put(n.inputs["Axis"], axis)
        self.put(n.inputs["Angle"], angle)
        return X(self, n.outputs[0], "v")

    def ramp(self, x, stops, interp="LINEAR"):
        """colour ramp: stops [(pos, (r, g, b)), ...] (up to 32)"""
        n = self.node("ShaderNodeValToRGB")
        cr = n.color_ramp
        cr.interpolation = interp
        els = cr.elements
        while len(els) > 1:
            els.remove(els[-1])
        els[0].position = stops[0][0]
        els[0].color = tuple(stops[0][1]) + (1.0,)
        for p, c in stops[1:]:
            e = els.new(p)
            e.color = tuple(c) + (1.0,)
        self.put(n.inputs[0], x)
        return X(self, n.outputs[0], "v")

    def framp(self, x, stops):
        """float ramp: stops [(pos, value), ...]"""
        r = self.ramp(x, [(p, (v, v, v)) for p, v in stops])
        return self.sep(r)[0]

    # higher-level -------------------------------------------------------------------------------------------------
    def warp(self, P, scale, amp, detail=4.0, rough=0.5, seed=0.0):
        """domain warp: P displaced by a vector noise (centred)"""
        c = self.noise(P + (seed, seed * 1.7, -seed * 0.6), scale, detail, rough).col
        return P + (c - (0.5, 0.5, 0.5)) * amp

    def swirl(self, P, scale, strength, radius=0.5, seed=0.0, rand=1.0, frac=1.0, edge=0.3, hemi=False, zwin=None):
        """Vortices: Voronoi cells of `scale` (a fraction `frac` of them) turn the space round their centres (axis =
        the local vertical), strongest at the centre, fading over `radius` of a cell and to nothing `edge` short of
        the cell walls (so the field stays continuous); each cell spins its own way and strength.
        hemi: every vortex turns the way a cyclone does in its hemisphere (anticlockwise seen from above in the north,
        clockwise in the south: the pattern is carried round, so the sampled space turns the other way).
        zwin: (sin lat0, sin lat1): only vortices centred in that band of |latitude| turn."""
        off = (seed, -seed, seed * 0.3)
        v = self.voronoi(P + off, scale, "F1", rand=rand)
        e = self.voronoi(P + off, scale, "DISTANCE_TO_EDGE", rand=rand).dist
        C = v.pos - off                                    # (Position is in input space)
        d = self.length(P - C) * scale
        cr, cg, _ = self.sep(v.col)
        if hemi:
            cz = self.sep(self.normalize(C))[2]
            sgn = (0.3 + cr * 0.4) * -self.sign(cz)
            if zwin is not None:
                sgn = sgn * self.smooth(zwin[0] - 0.06, zwin[0] + 0.06, self.abs(cz)) * self.smooth(zwin[1] + 0.06, zwin[1] - 0.06, self.abs(cz))
        else:
            sgn = cr - 0.5
        if frac < 1.0:
            sgn = sgn * self.smooth(1.0 - frac - 0.04, 1.0 - frac + 0.04, cg)
        ang = self.exp(-(d / radius) * (d / radius)) * self.smooth(0.0, edge, e) * sgn * (2.0 * strength)
        return self.rotate(P, C, self.normalize(C), ang)

    def emit(self, col):
        self.put(self.em.inputs["Color"], col if kind_of(col) == "v" else (self.vec(col, col, col) if isinstance(col, X) else (col, col, col)))


class _Tex:
    __slots__ = ("fac", "col")

    def __init__(self, f, c): self.fac, self.col = f, c


class _Vor:
    __slots__ = ("dist", "col", "pos")

    def __init__(self, d, c, p): self.dist, self.col, self.pos = d, c, p


class _Gab:
    __slots__ = ("val", "inten")

    def __init__(self, v, i): self.val, self.inten = v, i


# ----------------------------------------------------------------------------------------------------- baking
def bake_setup(samples=1, threads=0):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_denoising = False
    if threads:
        sc.render.threads_mode = "FIXED"
        sc.render.threads = threads
    me = bpy.data.meshes.new("bakeplane")
    me.from_pydata([(0, 0, 0), (2, 0, 0), (2, 1, 0), (0, 1, 0)], [], [(0, 1, 2, 3)])
    uvl = me.uv_layers.new(name="UVMap")
    for li, uv in zip(range(4), ((0, 0), (1, 0), (1, 1), (0, 1))):
        uvl.data[li].uv = uv
    ob = bpy.data.objects.new("bakeplane", me)
    sc.collection.objects.link(ob)
    mat = bpy.data.materials.new("bakemat")
    me.materials.append(mat)
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    return ob, mat


def bake_equirect(ob, mat, W, H, name):
    """bake the material's emission into a W x H float image; returns a numpy array (H, W, 4), row 0 = south"""
    import numpy as np
    img = bpy.data.images.new(name, W, H, alpha=True, float_buffer=True)
    img.colorspace_settings.name = "Non-Color"
    tn = mat.node_tree.nodes.new("ShaderNodeTexImage")
    tn.image = img
    for n in mat.node_tree.nodes:
        n.select = False
    tn.select = True
    mat.node_tree.nodes.active = tn
    bpy.ops.object.bake(type="EMIT", margin=0, use_clear=True)
    a = np.empty(W * H * 4, np.float32)
    img.pixels.foreach_get(a)
    mat.node_tree.nodes.remove(tn)
    bpy.data.images.remove(img)
    return a.reshape(H, W, 4)
