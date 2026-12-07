"""WSV-1 HALCYON: the engine rooms (Part 2 directive, section 07, images 06-08), in the ship's frame (warpship.py).

Two linked machines in adjacent engineering zones, never merged:
  * REACTOR HALL (images 06 and 07: one machine seen from two places), in the stern block behind engineering's aft
    door. A long horizontal machine lying on the ship's axis: a rounded, slightly flattened body tapering to the
    stern, its broad front face toward the observation gallery with a thick rim, two orange-lit grilles left and right
    (their outer edges following the rim), the protruding monitor housing between them with a button panel, framing
    pillars and two raised shoulder housings, and the curved bank of control panels across the bottom of the face.
    On top: a central spine with a light, a row of orange lamps in a dark channel round the shoulders just behind the
    rim, raised triangular plates on the flanks, cover seams, removable access covers with fasteners, perforated vents.
    The hall: the observation gallery across the near end (console, glazed safety barrier, isolation shutter), paired
    side catwalks with guardrails, stairs to the lower maintenance level (pumps, tanks, pipes, an inspection platform
    in front of the face), X-braced side walls, overhead bracing and suspended tube lights, two diagonal light tubes
    from the machine's shoulders to the ceiling above the gallery, and the slatted light wall at the far end.
  * FIELD-CORE CHAMBER (image 08), on deck 2 under engineering, through the door under the gallery: the tall column
    of stacked luminous segments (12, `core_seg_*`, driven by the engine at run time) inside a cage of bars, rising
    from the pit through the chamber ceiling and an open well in engineering's deck; the dark ring drum round it with
    its band of light windows, belt ridges and the round aperture housing; the horizontal emitter to port, ribbed and
    banded white to magenta (`emitter_band_*`), running into a red-lit niche in the wall; the knurled secondary column
    with its clamp collar; the circular walkway over the pit with red guardrails; vents, tall service panels, an alarm
    light, a blue metal room.
Exported as halcyon_eng.glb (Fac sections `reactor`, `core`), with markers for the terminals, the shutter and the pumps
(`pump` parts). The orange grilles and lamps use `emit_orange_grid`, which the engine swaps for its own animated copy.
"""
import math
import os
import sys

HERE = os.path.dirname(__file__)
sys.path.insert(0, os.path.join(HERE, "..", "lib"))
sys.path.insert(0, HERE)
from bl import *  # noqa: E402,F403
from fac import Fac, T, RX, RY, RZ  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
from meridian import wall_y, wall_x, rect, circle  # noqa: E402

Z1 = 0.0                  # deck 1 (gallery, catwalks; engineering's deck)
ZL = -4.2                 # lower level of the reactor hall
ZC = 4.0                  # reactor hall ceiling
HY0, HY1 = -46.0, -63.4   # reactor hall: engineering's aft bulkhead to the light wall
HX_F, HX_A = 5.0, 6.6     # half width in the spine part (y > -50) and in the stern block
GAL = (-46.0, -48.4)      # observation gallery along y
CW = (2.9, 4.3)           # catwalks: inner and outer x
MY0, MY1 = -51.4, -61.6   # the machine along y (front face at MY0)
MZ = -1.75                # its axis height
MA, MB, MN = 2.65, 1.95, 2.6   # half width, half height and exponent of its rounded (super-elliptic) section
SECT = [(MY0, 0.93), (MY0 - 0.35, 1.0), (MY0 - 3.6, 1.03), (MY0 - 6.8, 0.96), (MY1 + 1.6, 0.74), (MY1, 0.52)]
CORE = (0.0, -40.0)       # field-core column axis
CY0, CY1, CXW = HY0, -35.2, 4.6   # field-core chamber: y range and half width
ZK = -4.9                 # field-core walkway (three steps below the door)
ZCK = -0.7                # field-core chamber ceiling (under engineering's deck)
CZ0, CZ1 = -6.3, 2.8      # column: pit floor to engineering's ceiling
RZ0 = ZK + 2.45           # ring drum centre (the emitter clears a walker on the ring)
RP = 2.95                 # pit radius
WELL = 1.35               # the open well round the column in engineering's deck


# ------------------------------------------------------------------------------------------------ the super-ellipse
def se(t, a, b, n=MN):
    c, s = math.cos(t), math.sin(t)
    return a * math.copysign(abs(c) ** (2 / n), c), b * math.copysign(abs(s) ** (2 / n), s)


def se_x(z, a, b, n=MN):
    return a * (1 - min(1.0, abs(z / b)) ** n) ** (1 / n)


def se_z(x, a, b, n=MN):
    return b * (1 - min(1.0, abs(x / a)) ** n) ** (1 / n)


def se_normal(x, z, a, b, n=MN):
    nx = math.copysign(abs(x) ** (n - 1), x) / a ** n
    nz = math.copysign(abs(z) ** (n - 1), z) / b ** n
    L = math.hypot(nx, nz)
    return nx / L, nz / L


def scale_at(y):
    for (ya, sa), (yb, sb) in zip(SECT[:-1], SECT[1:]):
        if yb <= y <= ya:
            return sa + (sb - sa) * (ya - y) / (ya - yb)
    return SECT[-1][1] if y < SECT[-1][0] else SECT[0][1]


def ring(y, s, n=64, grow=0.0):
    out = []
    for i in range(n):
        x, z = se(2 * math.pi * i / n, MA * s + grow, MB * s + grow)
        out.append(Vector((x, y, MZ + z)))
    return out


def on_body(t_deg, y, lift=0.0):
    """A point on the body's surface at section angle t (0 = starboard, 90 = top) and its outward normal angle
    (degrees, for RY: +Z turned onto the normal)."""
    s = scale_at(y)
    a, b = MA * s, MB * s
    x, z = se(math.radians(t_deg), a, b)
    nx, nz = se_normal(x, z, a, b)
    return Vector((x + nx * lift, y, MZ + z + nz * lift)), math.degrees(math.atan2(nx, nz))


def ccw(poly):
    area = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))
    return poly if area > 0 else poly[::-1]


def recess_walls(P, poly, y0, y1, mat):
    """Side walls of a hole through the face (poly in (x, z), counter-clockwise), facing into the hole."""
    poly = ccw(poly)
    n = len(poly)
    vs = [(x, y0, z) for (x, z) in poly] + [(x, y1, z) for (x, z) in poly]
    fs = [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    P.mesh(vs, fs, mat=mat, recalc=False)


# ------------------------------------------------------------------------------------------------------ the machine
GR_A, GR_B = MA * 0.93 - 0.2, MB * 0.93 - 0.2
GR_ZB, GR_ZT, GR_XIN = -0.62, 1.2, 0.8


def grille_poly(s):
    """One grille (s = -1 port, +1 starboard) in face coordinates (x, z above MZ)."""
    pts = [(s * GR_XIN, GR_ZB)]
    for k in range(13):
        z = GR_ZB + (GR_ZT - GR_ZB) * k / 12
        pts.append((s * se_x(z, GR_A, GR_B), z))
    pts.append((s * GR_XIN, GR_ZT))
    return pts


def machine(F):
    """The reactor (images 06/07)."""
    D, E, G = F.D, F.E, F.G
    C = F.C
    # ---- body: a loft of rounded sections, open at the front (the face closes it)
    D.loft([ring(y, s) for (y, s) in SECT], mat="reactor_hull", closed=True, cap_a=False, cap_b=True)
    C.loft([ring(y, s, n=20) for (y, s) in SECT], mat="concrete", closed=True, cap_a=True, cap_b=True)
    for y in (MY0 - 1.5, MY0 - 3.7, MY0 - 5.9, MY0 - 8.1):
        pts = ring(y, scale_at(y), n=64, grow=0.012)
        D.pipe(pts + pts[:1], 0.045, mat="metal_black", segs=6, bend=0.01)
    # ---- the front face: a plate with the two grille openings, the thick rim round it
    s0 = SECT[0][1]
    outline = [se(2 * math.pi * i / 64, MA * s0, MB * s0) for i in range(64)]
    holes = [ccw(grille_poly(s))[::-1] for s in (-1, 1)]
    D.prism(ccw(outline), 0.12, plane="XZ", M=T((0, MY0 - 0.12, MZ)), mat="reactor_hull", bevel=0, holes=holes, exact_holes=True)
    rim = [Vector((x, MY0 + 0.01, MZ + z)) for (x, z) in outline]
    D.pipe(rim + rim[:1], 0.13, mat="reactor_trim", segs=10, bend=0.01)
    for s in (-1, 1):
        gp = grille_poly(s)
        recess_walls(E, [(x, z + MZ) for (x, z) in gp], MY0, MY0 - 0.36, "emit_orange_grid")
        # the light behind the grille (the engine animates `emit_orange_grid`)
        E.prism(ccw([(x, z + MZ) for (x, z) in gp]), 0.03, plane="XZ", M=T((0, MY0 - 0.36, 0)), mat="emit_orange_grid", bevel=0)
        # the grid of bars in front of it
        x = GR_XIN + 0.06
        while x < se_x(GR_ZB, GR_A, GR_B) - 0.03:
            ztop = min(GR_ZT, se_z(x, GR_A, GR_B))
            D.box((0.024, 0.05, ztop - GR_ZB), at=(s * x, MY0 - 0.16, MZ + (GR_ZB + ztop) / 2), mat="paint_black", bevel=0)
            x += 0.085
        z = GR_ZB + 0.06
        while z < GR_ZT - 0.02:
            xo = se_x(z, GR_A, GR_B)
            D.box((xo - GR_XIN, 0.05, 0.024), at=(s * (GR_XIN + xo) / 2, MY0 - 0.2, MZ + z), mat="paint_black", bevel=0)
            z += 0.085
        # framing pillar between grille and the central housing, running up into a raised shoulder housing
        D.box((0.22, 0.34, 2.55), at=(s * 0.7, MY0 + 0.05, MZ + 0.35), mat="reactor_trim", bevel=0.03)
        prof = [(MY0 + 0.24, MZ + 0.95), (MY0 + 0.24, MZ + 1.72), (MY0 - 0.4, MZ + 2.08), (MY0 - 1.65, MZ + 1.98), (MY0 - 1.65, MZ + 0.95)]
        x0 = 0.8 if s > 0 else -1.62
        D.prism(prof, 0.82, plane="YZ", M=T((x0, 0, 0)), mat="reactor_hull", bevel=0.03)
        D.box((0.6, 0.04, 0.4), at=(s * 1.21, MY0 + 0.26, MZ + 1.36), mat="paint_gray_dark", bevel=0.01)
        for k in range(4):
            E.box((0.07, 0.02, 0.05), at=(s * 1.21 - 0.2 + k * 0.13, MY0 + 0.29, MZ + 1.45), mat=["emit_amber", "emit_green", "emit_white", "emit_amber"][k])
        D.box((0.46, 0.03, 0.14), at=(s * 1.21, MY0 + 0.285, MZ + 1.26), mat="grating", bevel=0)
    # ---- the central housing: button panel, the monitor, down to the console bank
    D.box((1.2, 0.5, 2.05), at=(0, MY0 + 0.13, MZ + 0.32), mat="reactor_trim", bevel=0.04)
    D.box((1.0, 0.08, 0.34), at=(0, MY0 + 0.4, MZ + 1.08), mat="paint_gray", bevel=0.01)
    for r in range(2):
        for c in range(7):
            m = ["emit_amber", "emit_white", "emit_green", "emit_white", "emit_amber", "emit_blue", "emit_white"][(c + r * 3) % 7]
            E.box((0.08, 0.02, 0.07), at=(-0.39 + c * 0.13, MY0 + 0.45, MZ + 1.0 + r * 0.14), mat=m)
    D.box((0.92, 0.06, 0.66), at=(0, MY0 + 0.4, MZ + 0.5), mat="plastic_dark", bevel=0.01)
    F.screen("reactor_face", T((0, MY0 + 0.435, MZ + 0.5)) @ RZ(180), w=0.78, h=0.52, depth=0.02)
    # ---- the curved bank of control panels across the bottom of the face
    rnd = F.rnd
    for i in range(-3, 4):
        x = i * 0.63
        zb = max(-1.52, -se_z(min(abs(x) + 0.3, MA * s0 - 0.01), MA * s0, MB * s0) + 0.14)
        h = -0.66 - zb
        Mp = T((x, MY0 + 0.2 - 0.035 * abs(i), MZ + zb)) @ RZ(-i * 6.0)
        D.box((0.6, 0.3, h), M=Mp @ T((0, -0.05, h / 2)), mat="paint_gray_dark" if i % 2 else "reactor_trim", bevel=0.01)
        D.box((0.6, 0.34, 0.05), M=Mp @ T((0, 0.0, h + 0.02)) @ RX(-18), mat="plastic_dark", bevel=0.01)
        for r in range(int(h / 0.16)):
            z = h - 0.14 - r * 0.16
            kind = rnd.random()
            if kind < 0.3:
                D.box((0.22, 0.02, 0.1), M=Mp @ T((rnd.uniform(-0.14, 0.14), 0.105, z)), mat="screen", bevel=0)
            elif kind < 0.6:
                for k in range(5):
                    E.box((0.05, 0.015, 0.035), M=Mp @ T((-0.2 + k * 0.1, 0.105, z)), mat=rnd.choice(["emit_amber", "emit_green", "emit_white", "emit_blue"]))
            else:
                for k in range(4):
                    D.box((0.02, 0.015, 0.11), M=Mp @ T((-0.18 + k * 0.12, 0.105, z)), mat="metal_chrome", bevel=0)
                    E.box((0.04, 0.012, 0.02), M=Mp @ T((-0.18 + k * 0.12, 0.112, z + rnd.uniform(-0.04, 0.04))), mat="emit_white")
    # ---- the top: central spine with a light; orange lamps in a channel round the shoulders; triangular plates
    sp = []
    for (y, s) in SECT[:-1]:
        top = MZ + MB * s
        sp.append([Vector((-0.34, y, top - 0.08)), Vector((0.34, y, top - 0.08)), Vector((0.25, y, top + 0.3)), Vector((-0.25, y, top + 0.3))])
    sp[0] = [p + Vector((0, 0.08, 0)) for p in sp[0]]
    D.loft(sp, mat="reactor_trim", closed=True, cap_a=True, cap_b=True)
    E.box((0.3, 0.42, 0.02), at=(0, MY0 - 0.95, MZ + MB * scale_at(MY0 - 0.95) + 0.31), mat="emit_white")
    for k in range(6):
        y = MY0 - 1.8 - k * 0.9
        D.box((0.16, 0.5, 0.02), at=(0, y, MZ + MB * scale_at(y) + 0.31), mat="metal_black", bevel=0)
    yl = MY0 - 0.55
    D.pipe([on_body(12 + k * (156 / 30), yl, 0.02)[0] for k in range(31)], 0.15, mat="metal_black", segs=10)
    for s in (-1, 1):
        for k in range(7):
            t = 20 + k * 9.5
            p, th = on_body(t if s > 0 else 180 - t, yl, 0.15)
            D.cyl(0.13, 0.04, M=T(p) @ RY(th), mat="reactor_trim", segs=14)
            E.cyl(0.095, 0.05, M=T(p) @ RY(th) @ T((0, 0, 0.02)), mat="emit_orange_grid", segs=14)
        for k in range(3):
            y0 = MY0 - 1.9 - k * 2.25
            p, th = on_body(52 if s > 0 else 128, y0)
            D.prism([(0.0, 0.0), (-1.9, 0.0), (-0.4, 0.5)], 0.12, plane="YZ", M=T(p) @ RY(th) @ T((-0.06, 0, 0)), mat="reactor_hull", bevel=0.02)
        # removable access covers with fasteners, perforated vents, conduits along the lower flanks
        p, th = on_body(0 if s > 0 else 180, MY0 - 4.8, 0.03)
        D.box((0.06, 1.7, 1.0), at=p, mat="reactor_trim", bevel=0.02)
        for (dy, dz) in ((0.75, 0.42), (-0.75, 0.42), (0.75, -0.42), (-0.75, -0.42)):
            D.cyl(0.035, 0.05, M=T(p + Vector((s * 0.035, dy, dz))) @ RY(90), mat="metal_chrome", segs=8)
        for (t, y) in ((25, MY0 - 7.4), (-25, MY0 - 7.4), (25, MY0 - 2.6)):
            p, th = on_body(t if s > 0 else 180 - t, y, 0.02)
            D.box((0.9, 1.1, 0.04), M=T(p) @ RY(th), mat="grating", bevel=0)
            D.box((1.0, 1.2, 0.03), M=T(p) @ RY(th) @ T((0, 0, -0.01)), mat="metal_black", bevel=0)
        for t in (-55, -75):
            D.pipe([on_body(t if s > 0 else -180 - t, y, 0.08)[0] for y in (MY0 - 0.6, MY0 - 9.0)], 0.07, mat="paint_gray_dark", segs=8)
    # ---- the diagonal light tubes from the shoulders to the ceiling above the gallery
    for s in (-1, 1):
        a = Vector((s * 1.5, MY0 - 1.3, MZ + 1.78))
        b = Vector((s * 3.0, HY0 - 0.9, ZC - 0.25))
        E.pipe([a.lerp(b, 0.04), a.lerp(b, 0.97)], 0.17, mat="conduit_glow", segs=14)
        q = (b - a).normalized().to_track_quat("Z", "Y").to_matrix().to_4x4()
        for (f0, f1) in ((0.03, 0.12), (0.9, 0.99)):
            D.pipe([a.lerp(b, f0), a.lerp(b, f1)], 0.21, mat="reactor_trim", segs=14)
        for f in (0.33, 0.62):
            D.pipe([a.lerp(b, f - 0.012), a.lerp(b, f + 0.012)], 0.2, mat="metal_black", segs=14)
        up = Vector((0, 0, 1))
        side = (b - a).cross(up).normalized()
        top = side.cross(b - a).normalized()
        D.pipe([a.lerp(b, 0.1) + top * 0.17, a.lerp(b, 0.92) + top * 0.17], 0.035, mat="metal_black", segs=6)
        D.box((0.55, 0.55, 0.5), M=T(a) @ q, mat="reactor_trim", bevel=0.05)
        D.box((0.5, 0.5, 0.3), M=T(b) @ q, mat="metal_black", bevel=0.04)
        for f in (0.3, 0.6, 0.9):
            p = a.lerp(b, f)
            light(F.uid("eng_t"), at=(p.x - s * 0.25, p.y, p.z - 0.35), color=(0.8, 0.88, 1.0), power=8, dist=10, bake=28, group="eng", room="reactor")
    # ---- cradle saddles under the machine
    for y in (MY0 - 1.8, MY0 - 5.6, MY1 + 2.2):
        zt = MZ - MB * scale_at(y) + 0.35
        D.box((3.6, 0.7, zt - ZL), at=(0, y, (ZL + zt) / 2), mat="paint_gray_dark", bevel=0.05)
        D.box((4.0, 0.9, 0.15), at=(0, y, ZL + 0.075), mat="metal_black", bevel=0.02)
        C.box((3.6, 0.7, zt - ZL), at=(0, y, (ZL + zt) / 2), mat="concrete")


# ------------------------------------------------------------------------------------------------- the reactor hall
def reactor_hall(F):
    D, E, G = F.D, F.E, F.G
    C = F.C
    wm = "reactor_wall"
    # ---- shell: lower floor, ceiling, side walls (narrow in the spine, wide in the stern block), end walls
    F.floor(-HX_F, -50.0, HX_F, HY0, ZL, "tread_plate")
    F.floor(-HX_A, HY1, HX_A, -50.0, ZL, "tread_plate")
    F.ceil(-HX_F, -50.0, HX_F, HY0, ZC, "padding_dark")
    F.ceil(-HX_A, HY1, HX_A, -50.0, ZC, "padding_dark")
    for s in (-1, 1):
        wall_x(F, -50.0, HY0, s * HX_F, ZL, ZC, mat=wm, into=-s)
        wall_x(F, HY1, -50.0, s * HX_A, ZL, ZC, mat=wm, into=-s)
        wall_y(F, min(s * HX_F, s * HX_A), max(s * HX_F, s * HX_A), -50.0, ZL, ZC, mat=wm, into=-1)
    # near bulkhead: under the gallery (with the door to the field-core chamber) and above engineering's ceiling
    wall_y(F, -HX_F, HX_F, HY0, ZL, Z1, [(-0.7, 0.7, ZL, ZL + 2.2)], mat=wm, into=-1)
    wall_y(F, -HX_F, HX_F, HY0, Z1 + 2.8, ZC, mat=wm, into=-1)
    F.slide("core_door", T((-0.7, HY0 - 0.12, 0)), 0.0, ZL, 1.4, 2.2, t=0.24, thick=0.1, label="Field-core chamber", auto=2.4, time=0.9)
    wall_y(F, -HX_A, HX_A, HY1, ZL, ZC, mat=wm, into=1)
    # X-braced bays on the side walls, two tiers, pilasters between
    for s in (-1, 1):
        x = s * (HX_A - 0.14)
        for k in range(4):
            y0 = -50.4 - k * 3.2
            D.box((0.16, 0.24, ZC - ZL), at=(x, y0, (ZL + ZC) / 2), mat="paint_gray_dark", bevel=0.02)
            for (za, zb) in ((ZL + 0.2, Z1 - 0.1), (Z1 + 0.2, ZC - 0.3)):
                D.box((0.1, 3.0, 0.12), at=(x, y0 - 1.6, za), mat="paint_gray_dark")
                for (p, q) in (((y0 - 0.1, za), (y0 - 3.1, zb)), ((y0 - 0.1, zb), (y0 - 3.1, za))):
                    D.pipe([(x, p[0], p[1]), (x, q[0], q[1])], 0.055, mat="paint_gray_dark", segs=6)
                D.box((0.04, 2.9, zb - za - 0.1), at=(x + s * 0.06, y0 - 1.6, (za + zb) / 2), mat="metal_gunmetal")
        D.box((0.16, 0.24, ZC - ZL), at=(x, HY1 + 0.15, (ZL + ZC) / 2), mat="paint_gray_dark")
    # overhead beams, diagonal bracing, suspended tube lights
    for k in range(5):
        y = -50.2 - k * 3.2
        D.box((2 * HX_A - 0.3, 0.3, 0.45), at=(0, y, ZC - 0.25), mat="paint_gray_dark", bevel=0.02)
        if k < 4:
            for s in (-1, 1):
                D.pipe([(s * (HX_A - 0.3), y, ZC - 0.45), (0, y - 3.2, ZC - 0.45)], 0.06, mat="paint_gray_dark", segs=6)
    D.box((2 * HX_F - 0.3, 0.3, 0.45), at=(0, -47.6, ZC - 0.25), mat="paint_gray_dark", bevel=0.02)
    for (x, y) in ((-4.6, -52.0), (4.6, -52.0), (-4.6, -57.5), (4.6, -57.5), (-4.6, -62.0), (4.6, -62.0)):
        for dx in (-0.5, 0.5):
            D.cyl(0.01, 0.6, at=(x + dx, y, ZC - 0.3), mat="metal_dark", segs=6)
        D.box((1.4, 0.16, 0.08), at=(x, y, ZC - 0.64), mat="paint_gray", bevel=0.01)
        E.box((1.3, 0.1, 0.03), at=(x, y, ZC - 0.69), mat="emit_white")
        light(F.uid("eng_l"), at=(x, y, ZC - 0.9), color=(0.66, 0.74, 1.0), power=8, dist=10, bake=24, group="eng", room="reactor")
    for y in (-53.0, -57.0):
        E.cyl(0.14, 0.03, at=(0, y, ZC - 0.48), mat="emit_cool", segs=16)
        light(F.uid("eng_l"), at=(0, y, ZC - 0.7), color=(0.62, 0.72, 1.0), power=6, dist=9, bake=20, group="eng", room="reactor")
    # ---- the far light wall: five tall panels behind horizontal slats
    for c in range(5):
        x = -2.6 + c * 1.3
        z0, z1 = 0.2, 3.4
        E.box((1.12, 0.05, z1 - z0), at=(x, HY1 + 0.17, (z0 + z1) / 2), mat="emit_white")
        D.box((1.26, 0.1, z1 - z0 + 0.14), at=(x, HY1 + 0.13, (z0 + z1) / 2), mat="metal_black")
        z = z0 + 0.06
        while z < z1 - 0.04:
            D.box((1.12, 0.03, 0.025), at=(x, HY1 + 0.21, z), mat="metal_dark", bevel=0)
            z += 0.105
    for x in (-1.6, 1.6):
        light(F.uid("eng_l"), at=(x, HY1 + 1.4, 1.8), color=(1.0, 0.97, 0.92), power=14, dist=15, bake=44, group="eng", room="reactor")
    # ---- the observation gallery: deck plate across the near end, the console, the glazed barrier, the shutter
    F.floor(-HX_F, GAL[1], HX_F, GAL[0], Z1, "tread_plate")
    D.box((2 * HX_F, 0.12, 0.3), at=(0, GAL[1] + 0.06, Z1 - 0.15), mat="paint_gray_dark")
    # the gallery's control desk: low and slanted so it does not block the view down onto the machine
    gx = -1.55
    D.box((2.5, 0.62, 0.8), at=(gx, -47.62, Z1 + 0.4), mat="paint_gray_dark", bevel=0.02)
    Mt = T((gx, -47.6, Z1 + 0.93)) @ RX(-20)
    D.box((2.6, 0.8, 0.05), M=Mt, mat="plastic_dark", bevel=0.01)
    for i in range(3):
        F.screen(f"gallery{i}", Mt @ T((-0.84 + i * 0.84, 0.05, 0.03)) @ RX(-90), w=0.66, h=0.4, depth=0.015)
        for k in range(6):
            E.box((0.05, 0.03, 0.01), M=Mt @ T((-1.08 + i * 0.84 + k * 0.08, -0.3, 0.03)), mat=["emit_amber", "emit_green", "emit_white"][(i + k) % 3])
    C.box((2.5, 0.7, 1.0), at=(gx, -47.62, Z1 + 0.5), mat="concrete")
    marker("terminal", "reactor", at=(gx, -46.95, Z1 + 1.1), label="Reactor observation gallery · reactor control")
    marker("post", "reactortech", at=(2.7, -46.6, Z1), face=[0, -1, 0])
    F.rail([(-CW[0], GAL[1] + 0.05, Z1), (CW[0], GAL[1] + 0.05, Z1)], h=1.1, mat="paint_yellow")
    G.box((2 * CW[0] - 0.1, 0.03, 1.0), at=(0, GAL[1] + 0.12, Z1 + 0.58), mat="glass")
    for s in (-1, 1):
        F.rail([(s * CW[1], GAL[1] + 0.05, Z1), (s * (HX_F - 0.15), GAL[1] + 0.05, Z1)], h=1.1, mat="paint_yellow")
    # isolation shutter: a steel curtain rising from its pocket under the gallery edge (part `shutter`)
    sh_h = 2.4
    Sh = Part("eng_shutter")
    Sh.box((2 * CW[0] - 0.1, 0.08, sh_h), at=(0, 0, sh_h / 2), mat="paint_gray_dark", bevel=0.01)
    for k in range(6):
        Sh.box((2 * CW[0] - 0.1, 0.12, 0.06), at=(0, 0, 0.2 + k * 0.42), mat="metal_dark")
    Sh.box((2 * CW[0] - 0.4, 0.13, 0.18), at=(0, 0, 1.25), mat="paint_yellow")
    sh = Sh.finish(col=0, at=(0, GAL[1] - 0.2, Z1 - sh_h - 0.06), part="shutter", travel=sh_h + 0.06, axis=[0, 0, 1])
    props(sh, section="reactor")
    F.dyn.append(sh)
    marker("shutter", "gallery", at=(0, GAL[1] - 0.2, Z1 + 1.2))
    # ---- the paired catwalks along the machine
    for s in (-1, 1):
        x0, x1 = s * CW[0], s * CW[1]
        F.floor(min(x0, x1), HY1 + 1.6, max(x0, x1), GAL[1], Z1, "grating")
        D.box((CW[1] - CW[0], GAL[1] - HY1 - 1.6, 0.06), at=(s * (CW[0] + CW[1]) / 2, (GAL[1] + HY1 + 1.6) / 2, Z1 - 0.08), mat="metal_black")
        F.rail([(x0, GAL[1], Z1), (x0, HY1 + 1.7, Z1)], h=1.05, mat="paint_gray")
        F.rail([(x1, GAL[1], Z1), (x1, -50.3, Z1)], h=1.05, mat="paint_gray")
        F.rail([(x1, -51.2, Z1), (x1, HY1 + 1.7, Z1)], h=1.05, mat="paint_gray")
        F.rail([(x0, HY1 + 1.65, Z1), (x1, HY1 + 1.65, Z1)], h=1.05, mat="paint_gray")
        for y in (-49.6, -53.4, -57.2, -61.4):
            D.box((0.14, 0.14, Z1 - ZL), at=(s * CW[1], y, (Z1 + ZL) / 2), mat="paint_gray_dark")
            D.box((0.12, 0.12, Z1 - ZL), at=(s * CW[0], y, (Z1 + ZL) / 2), mat="paint_gray_dark")
            # (the posts down to the lower level had no collision: you walked through them)
            C.box((0.14, 0.14, Z1 - ZL - 0.1), at=(s * CW[1], y, (Z1 + ZL) / 2 - 0.05), mat="concrete")
            C.box((0.12, 0.12, Z1 - ZL - 0.1), at=(s * CW[0], y, (Z1 + ZL) / 2 - 0.05), mat="concrete")
            D.box((CW[1] - CW[0], 0.1, 0.16), at=(s * (CW[0] + CW[1]) / 2, y, Z1 - 0.18), mat="paint_gray_dark")
        # stairs down to the lower level, outboard of the catwalk, from a landing off the catwalk
        F.stairs((s * (CW[1] + 0.75), -51.4 - 21 * 0.28, ZL), (0, 1), 1.3, Z1 - ZL, 21, run=0.28, rails="both")
        F.floor(s * CW[1] - (0.0 if s > 0 else 1.5), -51.45, s * CW[1] + (1.5 if s > 0 else 0.0), -50.25, Z1, "grating")
        F.rail([(s * CW[1], -50.25, Z1), (s * (CW[1] + 1.5), -50.25, Z1), (s * (CW[1] + 1.5), -51.45, Z1)], h=1.05, mat="paint_gray")
        for y in (-52.0, -56.5, -60.5):
            E.box((0.1, 1.2, 0.03), at=(s * (CW[0] + CW[1]) / 2, y, Z1 - 0.28), mat="emit_cool")
            light(F.uid("eng_l"), at=(s * (CW[0] + CW[1]) / 2, y, Z1 - 0.5), color=(0.72, 0.8, 1.0), power=6, dist=8, bake=16, group="eng", room="reactor")
    # ---- the lower level: inspection platform at the face, pumps (animated), tanks, pipes
    zp = ZL + 0.45
    F.floor(-2.4, MY0 + 0.3, 2.4, -49.3, zp, "grating", t=0.45)
    D.box((4.8, 0.06, 0.45), at=(0, -49.3, ZL + 0.225), mat="paint_gray_dark")
    F.stairs((0.0, -48.7, ZL), (0, -1), 1.4, 0.45, 2, run=0.3, rails="none")
    for s in (-1, 1):
        F.rail([(s * 2.4, MY0 + 0.35, zp), (s * 2.4, -49.3, zp), (s * 0.72, -49.3, zp)], h=1.05, mat="metal_chrome")
        for y in (-49.5, -50.5):
            D.box((0.06, 0.06, zp - ZL), at=(s * 2.35, y, (ZL + zp) / 2), mat="metal_chrome")
    for (x, y) in ((-4.7, -59.3), (4.7, -59.3), (-4.7, -62.0), (4.7, -62.0)):
        D.cyl(0.55, 1.0, at=(x, y, ZL + 0.5), mat="paint_blue", segs=24, bevel=0.03)
        D.cyl(0.35, 0.25, at=(x, y, ZL + 1.12), mat="metal_dark", segs=16)
        P = Part(F.uid("eng_pump"))
        P.cyl(0.3, 0.06, mat="metal_chrome", segs=16)
        for k in range(5):
            P.box((0.5, 0.06, 0.04), M=RZ(k * 72) @ T((0.2, 0, 0.04)), mat="paint_yellow")
        pid = F.uid("pump")
        pm = P.finish(col=0, at=(x, y, ZL + 1.28), part=pid)
        props(pm, kind="pump", id=pid, section="reactor")
        F.dyn.append(pm)
        C.cyl(0.6, 1.4, at=(x, y, ZL + 0.7), mat="concrete", segs=10)
    for s in (-1, 1):
        F.pipe([(s * 4.7, -58.7, ZL + 0.9), (s * 4.0, -58.7, ZL + 0.9), (s * 4.0, -52.6, ZL + 0.9), (s * 4.0, -52.6, ZL + 2.6), (s * 2.62, -52.6, ZL + 2.6)], r=0.12, mat="paint_orange")
        # (it runs at waist height across the lower level: solid, like the pumps it feeds)
        C.box((0.36, 6.46, 0.36), at=(s * 4.0, (-58.7 - 52.6) / 2, ZL + 0.9), mat="concrete")
        C.box((0.7, 0.36, 0.36), at=(s * 4.35, -58.7, ZL + 0.9), mat="concrete")
        C.box((0.3, 0.3, 1.7), at=(s * 4.0, -52.6, ZL + 1.75), mat="concrete")
        F.pipe([(s * 6.0, HY1 + 0.6, ZL + 2.4), (s * 6.0, -50.6, ZL + 2.4)], r=0.09, mat="paint_blue")
        F.pipe([(s * 6.2, HY1 + 0.6, ZL + 2.8), (s * 6.2, -50.6, ZL + 2.8)], r=0.07, mat="paint_orange")
        F.tank(T((s * 3.6, -47.4, ZL)), r=0.5, h=2.2, band="paint_orange", legs=False)
    F.sign(T((0.0, HY0 - 0.14, ZL + 2.5)) @ RZ(180), "FIELD-CORE CHAMBER", w=1.6, h=0.2, bg="paint_yellow")
    F.sign(T((-HX_F + 0.14, -47.2, Z1 + 2.3)) @ RZ(90), "REACTOR HALL · MAIN POWER", w=1.8, h=0.2)
    F.sign(T((0.0, HY1 + 0.25, 3.62)), "MAIN REACTOR  ·  KEEP CLEAR OF THE FIELD SHROUD", w=3.6, h=0.18, bg="paint_black", fg="paint_yellow")


# ---------------------------------------------------------------------------------------------- the field-core chamber
def core_chamber(F):
    """The field-generator / power-distribution core (image 08) on deck 2 under engineering."""
    D, E, G = F.section("core")
    C = F.C
    cx, cy = CORE
    wm = "core_wall"
    # ---- shell: walls, the red niche for the emitter, the ceiling with the column's opening
    wall_y(F, -CXW, CXW, CY1, ZK, ZCK, mat=wm, into=-1)
    wall_x(F, CY0, CY1, CXW, ZK, ZCK, mat=wm, into=-1)
    wall_x(F, CY0, CY1, -CXW, ZK, ZCK, [(cy - 1.3, cy + 1.3, RZ0 - 1.35, RZ0 + 1.35)], mat=wm, into=1)
    xn = -CXW - 0.6
    zn0, zn1 = RZ0 - 1.35, RZ0 + 1.35
    F.floor(xn, cy - 1.3, -CXW, cy + 1.3, zn0, "alcove_red")
    F.ceil(xn, cy - 1.3, -CXW, cy + 1.3, zn1, "alcove_red")
    wall_x(F, cy - 1.3, cy + 1.3, xn, zn0, zn1, mat="alcove_red", into=1)
    wall_y(F, xn, -CXW, cy - 1.3, zn0, zn1, mat="alcove_red", into=1)
    wall_y(F, xn, -CXW, cy + 1.3, zn0, zn1, mat="alcove_red", into=-1)
    light(F.uid("eng_r"), at=(xn + 0.3, cy, RZ0 + 0.9), color=(1.0, 0.22, 0.28), power=9, dist=6, bake=30, group="eng", room="core")
    sq = (-1.6, cy - 1.6, 1.6, cy + 1.6)
    for (a, b, c, d) in ((-CXW, CY0, CXW, sq[1]), (-CXW, sq[3], CXW, CY1), (-CXW, sq[1], sq[0], sq[3]), (sq[2], sq[1], CXW, sq[3])):
        F.ceil(a, b, c, d, ZCK, "padding_dark")
    F.S.prism(rect(*sq), 0.1, plane="XY", M=T((0, 0, ZCK)), mat="padding_dark", bevel=0, holes=[circle(cx, cy, WELL, 48)[::-1]], exact_holes=True)
    D.tube(WELL + 0.12, WELL, Z1 - ZCK + 0.02, at=(cx, cy, (ZCK + Z1) / 2), mat="metal_gunmetal", segs=48)
    for k in range(16):
        a = 360.0 * (k + 0.5) / 16
        E.box((0.04, 0.3, 0.03), M=T((cx, cy, ZCK - 0.02)) @ RZ(a) @ T((WELL + 0.3, 0, 0)), mat="emit_cool")
    # ---- the deck: the entry platform at the door's level, three steps down to the walkway round the pit
    F.floor(-CXW, CY0, CXW, -44.6, ZL, "floor_panel_dark")
    D.box((2 * CXW, 0.1, ZL - ZK), at=(0, -44.65, (ZL + ZK) / 2), mat="metal_gunmetal")
    C.box((2 * CXW, 1.4, ZL - ZK), at=(0, -45.3, (ZL + ZK) / 2), mat="concrete")
    # the steps down run along the starboard wall, clear of the pit
    F.stairs((3.8, -43.7, ZK), (0, -1), 1.2, ZL - ZK, 3, run=0.3, rails="both")
    F.rail([(-(CXW - 0.1), -44.65, ZL), (3.1, -44.65, ZL)], h=1.05, mat="paint_red")
    F.S.prism(rect(-CXW, -44.6, CXW, CY1), 0.1, plane="XY", M=T((0, 0, ZK - 0.1)), mat="floor_panel_dark", bevel=0, holes=[circle(cx, cy, 3.7, 48)[::-1]], exact_holes=True)
    F.S.prism(circle(cx, cy, 3.7, 48), 0.1, plane="XY", M=T((0, 0, ZK - 0.1)), mat="tread_plate", bevel=0, holes=[circle(cx, cy, RP, 48)[::-1]], exact_holes=True)
    C.prism(rect(-CXW, -44.6, CXW, CY1), 0.4, plane="XY", M=T((0, 0, ZK - 0.4)), mat="concrete", bevel=0, holes=[circle(cx, cy, RP, 24)[::-1]], exact_holes=True)
    D.tube(3.74, 3.66, 0.02, at=(cx, cy, ZK + 0.006), mat="paint_gray", segs=64)
    D.tube(RP + 0.1, RP - 0.02, 0.14, at=(cx, cy, ZK - 0.05), mat="metal_gunmetal", segs=64)
    # the pit: its wall, floor, the light ring at the bottom
    n = 48
    vs = [(cx + RP * math.cos(2 * math.pi * i / n), cy + RP * math.sin(2 * math.pi * i / n), z) for z in (CZ0, ZK) for i in range(n)]
    fs = [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    F.S.mesh(vs, fs, mat=wm, recalc=False)
    F.floor(cx - RP, cy - RP, cx + RP, cy + RP, CZ0, "metal_dark")
    E.tube(RP - 0.05, RP - 0.2, 0.05, at=(cx, cy, CZ0 + 0.3), mat="core_glow", segs=48)
    light(F.uid("eng_c"), at=(cx + 1.6, cy, CZ0 + 0.8), color=(0.35, 0.75, 1.0), power=8, dist=6, bake=30, group="eng", room="core")
    # the red guardrail round the pit on curved legs (with a tall invisible fence so nobody drops in)
    F.rail([(cx + (RP + 0.12) * math.cos(math.radians(a)), cy + (RP + 0.12) * math.sin(math.radians(a)), ZK) for a in range(0, 361, 15)], h=1.05, mat="paint_red", col=False, mid=False)
    C.tube(RP + 0.16, RP + 0.08, 1.8, at=(cx, cy, ZK + 0.9), mat="concrete", segs=24)
    for k in range(12):
        a = math.radians(k * 30 + 7.5)
        p0 = Vector((cx + (RP + 0.12) * math.cos(a), cy + (RP + 0.12) * math.sin(a), ZK))
        u = Vector((math.cos(a), math.sin(a), 0))
        D.pipe([p0 + u * 0.08 + Vector((0, 0, 0.02)), p0 + u * 0.22 + Vector((0, 0, 0.35)), p0 + Vector((0, 0, 0.8))], 0.018, mat="metal_gunmetal", segs=6)
    # ---- the column: 12 luminous stacked segments in a cage of bars, collars
    seg_h = (CZ1 - CZ0) / 12
    for k in range(12):
        P = Part(f"eng_core_seg{k}")
        P.lathe([(0.5, 0.0), (0.62, 0.03), (0.72, 0.12), (0.77, seg_h * 0.5), (0.72, seg_h - 0.12), (0.62, seg_h - 0.03), (0.5, seg_h)], mat="core_glow", segs=32, closed=False)
        P.cyl(0.5, seg_h, at=(0, 0, seg_h / 2), mat="core_glow", segs=24)
        o = P.finish(col=0, shadow=0, at=(cx, cy, CZ0 + k * seg_h), part=f"core_seg_{k}")
        props(o, section="core")
        F.dyn.append(o)
    C.cyl(0.95, CZ1 - CZ0, at=(cx, cy, (CZ0 + CZ1) / 2), mat="concrete", segs=12)
    for k in range(8):
        a = 22.5 + 45 * k
        D.box((0.07, 0.11, CZ1 - CZ0), at=(cx + 0.92 * math.cos(math.radians(a)), cy + 0.92 * math.sin(math.radians(a)), (CZ0 + CZ1) / 2), rot=(0, 0, a), mat="metal_black")
    for z in (CZ0 + 0.15, ZK - 0.6, RZ0 + 1.25, ZCK - 0.25, Z1 + 1.3, CZ1 - 0.12):
        D.tube(1.08, 0.8, 0.2, at=(cx, cy, z), mat="metal_gunmetal", segs=40, bevel=0.02)
    light(F.uid("eng_c"), at=(cx - 1.2, cy - 1.2, RZ0 + 1.6), color=(0.4, 0.82, 1.0), power=12, dist=8, bake=48, group="eng", room="core")
    # ---- the knurled secondary column behind, with its clamp collar and bracket
    kx, ky = cx + 2.45 * math.cos(math.radians(130)), cy + 2.45 * math.sin(math.radians(130))
    D.cyl(0.36, ZCK - CZ0, at=(kx, ky, (CZ0 + ZCK) / 2), mat="core_sleeve", segs=28)
    for z in (CZ0 + 0.2, ZCK - 0.15):
        D.tube(0.46, 0.34, 0.2, at=(kx, ky, z), mat="metal_gunmetal", segs=28)
    D.tube(0.46, 0.34, 0.28, at=(kx, ky, RZ0 + 1.2), mat="metal_black", segs=28)
    d = Vector((cx - kx, cy - ky, 0))
    D.box((d.length - 1.3, 0.12, 0.1), M=T(((kx + cx) / 2, (ky + cy) / 2, RZ0 + 1.2)) @ RZ(math.degrees(math.atan2(d.y, d.x))), mat="metal_black")
    C.cyl(0.42, ZCK - CZ0, at=(kx, ky, (CZ0 + ZCK) / 2), mat="concrete", segs=10)
    # ---- the ring drum: dark body with a domed shoulder, lid, belt ridges, the band of windows, the aperture
    M0 = T((cx, cy, RZ0))
    D.lathe([(0.8, -0.76), (1.84, -0.76), (1.95, -0.64), (1.95, 0.44), (1.86, 0.62), (1.55, 0.76), (0.8, 0.8)], M=M0, mat="metal_black", segs=64, closed=True)
    D.lathe([(0.8, 0.78), (1.42, 0.78), (1.36, 0.94), (0.8, 0.94)], M=M0, mat="metal_gunmetal", segs=48, closed=True)
    for z in (-0.3, 0.3):
        D.tube(2.0, 1.9, 0.07, M=M0 @ T((0, 0, z)), mat="metal_gunmetal", segs=64)
    D.tube(1.97, 1.9, 0.18, M=M0 @ T((0, 0, -0.55)), mat="metal_dark", segs=64)
    for k in range(6):
        a = -115 + k * 10
        D.box((0.05, 0.34, 0.44), M=M0 @ RZ(a) @ T((1.955, 0, 0)), mat="metal_dark", bevel=0)
        E.box((0.04, 0.29, 0.38), M=M0 @ RZ(a) @ T((1.97, 0, 0)), mat="emitter_white", bevel=0)
    Ma = M0 @ RZ(-25) @ T((1.9, 0, 0.0)) @ RY(90)
    D.cyl(0.74, 0.34, M=Ma, mat="metal_black", segs=40, bevel=0.04)
    D.tube(0.64, 0.44, 0.24, M=Ma @ T((0, 0, 0.25)), mat="metal_gunmetal", segs=40, bevel=0.02)
    E.cyl(0.44, 0.04, M=Ma @ T((0, 0, 0.2)), mat="emitter_white", segs=32)
    D.box((0.86, 0.07, 0.06), M=Ma @ T((0, 0, 0.31)), mat="metal_dark")
    D.box((0.2, 0.08, 0.1), M=Ma @ T((-0.6, 0, 0.28)), mat="paint_red")
    C.cyl(2.0, 1.75, at=(cx, cy, RZ0), mat="concrete", segs=16)
    light(F.uid("eng_c"), at=(cx + 0.6, cy - 2.6, RZ0), color=(0.85, 0.92, 1.0), power=8, dist=6, bake=30, group="eng", room="core")
    # ---- the emitter to port: a ribbed connector, then bands white to magenta (`emitter_band_*`) into the niche
    x0 = cx - 1.92
    D.cyl(0.46, 0.66, M=T((x0 - 0.33, cy, RZ0)) @ RY(90), mat="metal_gunmetal", segs=28, bevel=0.02)
    for k in range(9):
        D.tube(0.5, 0.44, 0.03, M=T((x0 - 0.06 - k * 0.07, cy, RZ0)) @ RY(90), mat="metal_dark", segs=28)
    xa, xb = x0 - 0.66, xn + 0.1
    nb = 5
    L = (xa - xb) / nb
    mats = ["emitter_white", "emitter_white", "emitter_rose", "emitter_magenta", "emitter_magenta"]
    for k in range(nb):
        P = Part(f"eng_emit{k}")
        P.cyl(0.4, L - 0.07, M=RY(90), mat=mats[k], segs=28)
        o = P.finish(col=0, shadow=0, at=(xa - (k + 0.5) * L, cy, RZ0), part=f"emitter_band_{k}")
        props(o, section="core")
        F.dyn.append(o)
        D.tube(0.47, 0.38, 0.07, M=T((xa - k * L, cy, RZ0)) @ RY(90), mat="metal_black", segs=28)
    for k in range(6):
        D.box((xa - xb, 0.06, 0.05), M=T(((xa + xb) / 2, cy, RZ0)) @ RX(k * 60 + 30) @ T((0, 0, 0.41)), mat="metal_black")
    C.box((x0 - xb, 0.95, 0.95), at=((x0 + xb) / 2, cy, RZ0), mat="concrete")
    # ---- walls: vents, tall service panels, the alarm light, ceiling lamps
    for s in (-1, 1):
        for k in range(3):
            y = -37.4 - k * 2.6
            if s < 0 and abs(y - cy) < 1.6:
                continue
            D.box((0.08, 1.3, 0.5), at=(s * (CXW - 0.1), y, ZCK - 0.55), mat="grating", bevel=0)
            D.box((0.05, 1.4, 0.6), at=(s * (CXW - 0.07), y, ZCK - 0.55), mat="metal_black", bevel=0)
    for k in range(3):
        y = -41.2 + k * 1.15
        D.box((0.06, 1.0, 2.7), at=(CXW - 0.09, y, ZK + 1.4), mat="metal_black", bevel=0.01)
        D.box((0.07, 0.94, 2.62), at=(CXW - 0.12, y, ZK + 1.4), mat="core_wall", bevel=0.01)
        D.box((0.02, 0.5, 0.06), at=(CXW - 0.16, y, ZK + 1.2), mat="metal_chrome", bevel=0)
    D.box((0.08, 0.22, 0.36), at=(CXW - 0.1, -37.6, ZK + 2.3), mat="metal_black", bevel=0.01)
    E.box((0.04, 0.12, 0.2), at=(CXW - 0.15, -37.6, ZK + 2.32), mat="emit_red")
    for (x, y) in ((-3.2, -36.4), (3.2, -36.4), (-3.4, -44.0), (3.4, -44.0)):
        E.box((1.0, 0.09, 0.03), at=(x, y, ZCK - 0.03), mat="emit_cool")
        light(F.uid("eng_c"), at=(x, y, ZCK - 0.4), color=(0.55, 0.72, 1.0), power=8, dist=8, bake=34, group="eng", room="core")
    # ---- the control station on the entry platform
    F.console(T((-3.0, -45.05, ZL)), w=1.8, sid="core_c", screens=2, chair=False)
    marker("terminal", "core", at=(-3.0, -45.5, ZL + 1.1), label="Field-core control · power distribution")
    F.sign(T((0.0, CY1 + 0.14, ZK + 3.4)) @ RZ(180), "FIELD GENERATOR · POWER DISTRIBUTION CORE", w=3.0, h=0.22, bg="paint_red", fg="paint_white")
    F.sign(T((-1.6, CY0 + 0.14, ZL + 2.5)) @ RZ(180), "REACTOR HALL", w=1.1, h=0.18)


def build():
    reset()
    F = Fac("eng", cell=1.6)
    F.section("reactor")
    machine(F)
    reactor_hall(F)
    core_chamber(F)
    return F.finish(rays=10, fill=0.015)


def preview_lamps(gain=9.0):
    """Real point lights at the light markers, so the Cycles previews show the rooms roughly as the engine lights them."""
    for o in list(bpy.data.objects):
        if o.get("kind") != "light":
            continue
        L = bpy.data.lights.new(o.name + "_pv", "POINT")
        L.energy = float(o.get("power", 10.0)) * gain
        L.color = tuple(o.get("color", (1, 1, 1)))[:3]
        L.shadow_soft_size = 0.3
        ob = bpy.data.objects.new(o.name + "_pv", L)
        bpy.context.scene.collection.objects.link(ob)
        ob.matrix_world = o.matrix_world.copy()


if __name__ == "__main__":
    build()
    if "--preview" in sys.argv:
        preview_lamps()
        dark = dict(sun=0.0, sky_strength=0.0, exposure=0.0)
        preview("eng_hall", (0.9, -47.85, Z1 + 1.7), (0.1, -53.6, -1.7), res=(1400, 800), lens=17, samples=28, **dark)
        preview("eng_hall2", (4.0, -47.1, Z1 + 2.6), (-0.6, -56.5, -0.9), res=(1400, 800), lens=17, samples=28, **dark)
        preview("eng_hall_low", (3.9, -49.0, ZL + 1.7), (-0.5, -55.0, -1.8), res=(1400, 800), lens=17, samples=28, **dark)
        preview("eng_core", (1.6, -45.4, ZL + 1.7), (-0.4, -40.0, RZ0 + 0.2), res=(1400, 800), lens=15, samples=28, **dark)
        sys.exit(0)
    export_glb("halcyon_eng")
    save_blend("halcyon_eng")
