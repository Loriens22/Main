"""WSV-1 HALCYON landing pod (Part 2 directive, sections 26-27; IMAGES 27-28). One model, four pods (their numbers
are decals drawn at run time on the `decal` markers).

Reading of the references:
  * IMAGE 28 (front, orthographic): a short body lying across the view — a red-orange core in the middle whose front
    face is almost all window: a wide brushed-aluminium rim round a dark wheel of eight broad radial panes about a
    small central pane (a thin red ring round it); the orange wraps round and above the window; white cylindrical
    sections left and right, a small black porthole up on the left one, a technical panel with a red arrow on the
    right; a dark grey base under the core; four rugged wheels on chunky gold-and-chrome shock struts at the corners;
    a narrow central support leg with a round foot under the window; a white "01" on the orange.
  * IMAGE 27 (three-quarter, orbit): the white sections are the ends of a lateral pressure tube, each closed by a big
    window wheel in a silver rim (white spokes, blue panes); the orange core bulges forward of the tube and its top
    is a smooth dome with four attachment brackets (the four cables of the picture are a handling rig: in the bay the
    collar's latches take those brackets); a round porthole on the white section next to the core.
Proportions are taken from IMAGE 28 (width : height : window diameter ~ 1.9 : 1.1 : 0.9) at a 5.0 m span.

Engineering added for flight (directive: practical fiction without changing the look): the base is the heat shield
(entry belly-first) with four descent/ascent engines in recessed bays, two orbital manoeuvring nozzles beside the
rear hatch, four reaction-control clusters on the tube, a docking collar on the dome; the gear retracts inward
under the base. Inside: one pressure volume shaped like the hull — the lateral tube (passenger seats facing the end
windows) crossed by the core's nose (pilot seat, touchscreen console under the front window) and its vestibule
(the entrance hatch, lockers, life support). Pilot plus two passengers.

Frame: Blender +X right (pod's starboard), +Y forward (the front window), +Z up; origin on the base's underside
(the belly); the ground is at z = GROUND with the gear down. Movable parts: `pod_hatch` (hinged at its left edge,
opens outward), gear legs (kind `gear`). Markers: seats, `hatch` (outer and inner handles), `screen` (the MFD and
an auxiliary display), `dock` (top collar), engines, rcs, `decal` (pod number), `cog`, `vehicle`, lights.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from bl import *  # noqa: E402,F403
from fac import T, RX, RY, RZ  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402
import veh  # noqa: E402

ZC = 1.50            # axis of the lateral tube and centre of the windows
RB, RBI = 1.18, 1.08  # tube outer / inner radius
XB0, XE = 1.10, 2.50  # tube: where it emerges from the core, its end
RCX = 1.36           # core half-width (its dome top at ZC + RCX)
CB = 0.20            # core bottom
LC = 1.35            # core half-length (front face at +LC, rear face at -LC)
RF = 0.14            # core edge fillet
FLOOR = 0.62         # cabin floor
GROUND = -1.00       # ground with the gear down
RW_F, RW_E = 1.22, 0.98   # front and end window rims (outer radius)
HATCH = (0.45, FLOOR, 2.50)   # half-width, sill, head of the entrance (1.88 m clear: walked through upright)
TOP = ZC + RCX


def smooth_poly(pts, iters=2):
    """Chaikin corner cutting on a closed polygon (rounded slot corners)."""
    for _ in range(iters):
        out = []
        n = len(pts)
        for i in range(n):
            a, b = pts[i], pts[(i + 1) % n]
            out.append((0.75 * a[0] + 0.25 * b[0], 0.75 * a[1] + 0.25 * b[1]))
            out.append((0.25 * a[0] + 0.75 * b[0], 0.25 * a[1] + 0.75 * b[1]))
        pts = out
    return pts


def circle(cx, cy, r, n=48, start=0.0):
    return [(cx + r * math.cos(start + math.tau * i / n), cy + r * math.sin(start + math.tau * i / n)) for i in range(n)]


def core_prof(off, n_arc=28, n_side=3, n_c=6):
    """The core's cross-section (x, z), shrunk by off: a dome on straight sides, rounded bottom corners."""
    hw, zb = RCX - off, CB + off
    rc = max(0.08, 0.36 - off)
    pts = []
    for i in range(n_side):
        pts.append((hw, zb + rc + (ZC - zb - rc) * i / n_side))
    for i in range(n_arc + 1):
        a = math.pi * i / n_arc
        pts.append((hw * math.cos(a), ZC + hw * math.sin(a)))
    for i in range(1, n_side + 1):
        pts.append((-hw, ZC - (ZC - zb - rc) * i / n_side))
    for i in range(1, n_c + 1):
        a = math.pi + 0.5 * math.pi * i / n_c
        pts.append((-hw + rc + rc * math.cos(a), zb + rc + rc * math.sin(a)))
    for i in range(1, n_c):
        a = 1.5 * math.pi + 0.5 * math.pi * i / n_c
        pts.append((hw - rc + rc * math.cos(a), zb + rc + rc * math.sin(a)))
    return pts


def rounded_rect(x0, z0, x1, z1, r, n=5):
    pts = []
    for (cx, cz, a0) in ((x1 - r, z0 + r, -90), (x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    return pts


def align_z(n):
    """Rotation taking local +Z to the direction n."""
    return Vector((0, 0, 1)).rotation_difference(Vector(n).normalized()).to_matrix().to_4x4()


def surf(p, n, r):
    """Frame on a surface at p with outward normal n, reading direction r (projected): local +X along r, +Y up the
    surface, +Z out of it (text and decals lie in local XY)."""
    n = Vector(n).normalized()
    r = Vector(r)
    r = (r - n * r.dot(n)).normalized()
    u = n.cross(r)
    M = Matrix((r, u, n)).transposed().to_4x4()
    return T(Vector(p)) @ M


def on_tube(x, phi, out=0.012):
    """A point on the tube's outer surface at angle phi above the front horizontal (deg), and its normal."""
    a = math.radians(phi)
    n = Vector((0, math.cos(a), math.sin(a)))
    return Vector((x, 0, ZC)) + n * (RB + out), n


# ============================================================================================ window wheels
def wheel_slots(R, r_c, n=8, spoke=0.11):
    """The eight broad radial panes of a window wheel: rounded annular sectors between spokes of a fixed width."""
    r1, r2 = r_c + 0.09, R - 0.07
    out = []
    for k in range(n):
        c = math.tau * k / n + math.pi / n
        pts = []
        for i in range(9):
            r = r2
            a = c + (i / 8 - 0.5) * 2 * (math.pi / n - math.asin(min(0.9, spoke / 2 / r)))
            pts.append((r * math.cos(a), r * math.sin(a)))
        for i in range(7):
            r = r1
            a = c + (0.5 - i / 6) * 2 * (math.pi / n - math.asin(min(0.9, spoke / 2 / r)))
            pts.append((r * math.cos(a), r * math.sin(a)))
        out.append(smooth_poly(pts, 2))
    return out


def window_wheel(P, G, M, R, style="light", F=None):
    """A wheel window, facing local +Z: brushed rim, rubber gasket, the spoke frame with eight panes and a hub pane.
    style 'light': silver spokes, blue panes (the end windows); 'dark': black frame, red ring (the front window).
    F: the part for the spoke frame (kept out of the AO bake: its caps are long fan triangles, and per-corner
    occlusion across them would shade in a saw-tooth pattern)."""
    F = F or P
    Ri = R - 0.22                          # the frame inside the rim
    rim = [(R - 0.20, -0.06), (R - 0.03, -0.06), (R, -0.02), (R - 0.005, 0.04), (R - 0.05, 0.085), (R - 0.15, 0.08), (R - 0.20, 0.05)]
    P.lathe(rim, M=M, mat="pod_trim", segs=72, closed=True, bevel=0)
    P.tube(R - 0.195, Ri, 0.05, M=M @ T((0, 0, 0.0)), mat="rubber", segs=72, bevel=0)
    r_c = Ri * (0.30 if style == "dark" else 0.27)
    slots = wheel_slots(Ri, r_c)
    hub = circle(0, 0, r_c, 36)
    frame_mat = "hull_black" if style == "dark" else "hull_silver"
    F.prism(circle(0, 0, Ri, 72), 0.05, M=M @ T((0, 0, -0.02)), mat=frame_mat, holes=[h[::-1] for h in slots] + [hub[::-1]], exact_holes=True, bevel=0)
    # spokes catch the light on their front edges (a raised rib down each)
    for k in range(8):
        a = math.tau * k / 8
        P.box((0.035, Ri - r_c - 0.06, 0.02), M=M @ RZ(math.degrees(a) - 90) @ T((0, r_c + (Ri - r_c) / 2, 0.035)), mat="pod_trim" if style == "light" else "metal_dark", bevel=0.006)
    if style == "dark":
        P.tube(r_c + 0.05, r_c + 0.005, 0.04, M=M @ T((0, 0, 0.03)), mat="pod_orange", segs=36, bevel=0)
    else:
        P.tube(r_c + 0.03, r_c, 0.035, M=M @ T((0, 0, 0.025)), mat="pod_trim", segs=36, bevel=0)
    for h in slots + [hub]:
        G.prism(h, 0.012, M=M @ T((0, 0, 0.004)), mat="pod_glass", bevel=0)


# ============================================================================================ hull
def hull():
    P = Part("pod_hull")
    G = Part("pod_glazing")
    Fr = Part("pod_frames")
    # --- the core: lofted section with filleted ends, open where the face plates go
    rings = []
    steps = [math.radians(a) for a in (90, 67.5, 45, 22.5, 0)]
    for s, seq in ((-1, steps), (1, steps[::-1])):
        for th in seq:
            y = s * (LC - RF + RF * math.sin(th))
            off = RF * (1 - math.cos(th))
            rings.append([(x, y, z) for (x, z) in core_prof(off)])
    P.loft(rings, mat="pod_orange", closed=True, cap_a=False, cap_b=False, bevel=0)
    face = core_prof(RF)
    # front face plate with the window opening, rear face plate with the entrance
    # (the face plates' caps are long fan triangles round the openings: kept out of the AO bake with the frames)
    Fr.prism(face, 0.05, plane="XZ", M=T((0, LC - 0.05, 0)), mat="pod_orange", holes=[circle(0, ZC, RW_F - 0.18, 72)[::-1]], exact_holes=True, bevel=0)
    hx, hz0, hz1 = HATCH
    Fr.prism(face, 0.05, plane="XZ", M=T((0, -LC, 0)), mat="pod_orange", holes=[rounded_rect(-hx, hz0, hx, hz1, 0.2)[::-1]], exact_holes=True, bevel=0)
    window_wheel(P, G, T((0, LC + 0.01, ZC)) @ RX(-90), RW_F, "dark", Fr)
    # the entrance frame: a gasketed surround and a hazard-striped sill
    Fr.prism(rounded_rect(-hx - 0.09, hz0 - 0.09, hx + 0.09, hz1 + 0.09, 0.28), 0.03, plane="XZ", M=T((0, -LC - 0.03, 0)), mat="pod_trim",
            holes=[rounded_rect(-hx, hz0, hx, hz1, 0.2)[::-1]], exact_holes=True, bevel=0)
    P.box((2 * hx + 0.1, 0.12, 0.05), at=(0, -LC - 0.04, hz0 - 0.03), mat="paint_yellow", bevel=0.01)
    for k in range(5):
        P.box((0.07, 0.125, 0.052), at=(-hx + 0.08 + k * 0.2, -LC - 0.04, hz0 - 0.03), rot=(0, 0, 0), mat="paint_black", bevel=0)
    # --- the lateral tube: white end sections with filleted ends, each closed by an end window wheel
    RFB = 0.16
    for s in (-1, 1):
        rings = []
        xs = [(XB0, 0.0), (XE - RFB, 0.0)] + [(XE - RFB + RFB * math.sin(math.radians(a)), RFB * (1 - math.cos(math.radians(a)))) for a in (30, 60, 90)]
        for (x, off) in xs:
            r = RB - off
            rings.append([(s * x, r * math.cos(math.tau * i / 64), ZC + r * math.sin(math.tau * i / 64)) for i in range(64)])
        P.loft(rings, mat="pod_white", closed=True, cap_a=False, cap_b=False, bevel=0)
        Me = T((s * (XE - 0.02), 0, ZC)) @ RY(90 * s)
        P.tube(RB - RFB + 0.005, RW_E - 0.16, 0.04, M=Me, mat="pod_white", segs=64, bevel=0)
        window_wheel(P, G, T((s * XE, 0, ZC)) @ RY(90 * s), RW_E, "light", Fr)
        # the seam where the tube leaves the core, and a dark band on the tube
        P.tube(RB + 0.012, RB - 0.03, 0.035, M=T((s * (RCX + 0.03), 0, ZC)) @ RY(90), mat="hull_seam", segs=64, bevel=0)
        P.tube(RB + 0.006, RB - 0.02, 0.06, M=T((s * (XE - 0.55), 0, ZC)) @ RY(90), mat="pod_trim", segs=64, bevel=0)
        # the porthole next to the core (IMAGE 27) and an auxiliary porthole aft
        for (x, ang, yaw) in ((s * 1.78, 38, 0), (s * 1.95, 30, 180)):
            n = Vector((0, math.cos(math.radians(ang)) * (1 if yaw == 0 else -1), math.sin(math.radians(ang))))
            p = Vector((x, 0, ZC)) + n * (RB + 0.005)
            Mp = T(p) @ align_z(n)
            P.tube(0.21, 0.15, 0.05, M=Mp, mat="pod_trim", segs=32, bevel=0.01)
            P.tube(0.155, 0.13, 0.04, M=Mp @ T((0, 0, 0.005)), mat="rubber", segs=32, bevel=0)
            G.cyl(0.14, 0.01, M=Mp @ T((0, 0, 0.004)), mat="pod_glass", segs=32, bevel=0)
        # reaction-control clusters on top and underneath, toward each end
        for zs in (1, -1):
            c = Vector((s * 2.08, 0, ZC + zs * (RB + 0.06)))
            P.box((0.34, 0.30, 0.14), at=c[:], mat="hull_gray", bevel=0.03)
            for (dx, dy) in ((0.18, 0), (-0.18, 0), (0, 0.16), (0, -0.16)):
                P.cyl(0.035, 0.07, M=T((c.x + dx, c.y + dy, c.z)) @ align_z((dx, dy, 0) if (dx or dy) else (0, 0, 1)), mat="thruster", segs=10, bevel=0)
            P.cyl(0.04, 0.05, M=T((c.x, c.y, c.z + zs * 0.07)) @ align_z((0, 0, zs)), mat="thruster", segs=10, bevel=0)
    # --- the base unit (heat shield underneath) the tube and core sit in
    P.box((4.62, 1.96, 0.40), at=(0, 0, 0.27), mat="hull_gray", bevel=0.09)
    P.box((4.74, 2.06, 0.08), at=(0, 0, 0.04), mat="hull_tiles", bevel=0.035)
    P.box((4.5, 0.06, 0.06), at=(0, 1.0, 0.45), mat="hull_seam", bevel=0.01)
    # the triangular fairing under the window (IMAGE 28)
    P.prism([(-0.32, 0.44), (0.32, 0.44), (0.0, 0.16)], 0.10, plane="XZ", M=T((0, 1.0, 0)), mat="hull_black", bevel=0.01)
    # descent engines in recessed bays, and the gear wells
    for sx in (-1, 1):
        for sy in (-1, 1):
            c = (sx * 1.22, sy * 0.52, 0.0)
            P.tube(0.27, 0.22, 0.05, at=(c[0], c[1], 0.025), mat="hull_black", segs=28, bevel=0)
            P.lathe([(0.20, -0.06), (0.12, 0.06), (0.09, 0.10), (0.06, 0.12)], at=(c[0], c[1], 0.0), mat="thruster", segs=24, bevel=0)
            P.box((0.5, 0.36, 0.03), at=(sx * 1.85, sy * 0.72, 0.005), mat="metal_dark", bevel=0.01)
    # --- the dome: docking collar, four handling brackets with loops, beacon and antenna
    P.tube(0.60, 0.44, 0.16, at=(0, 0, TOP + 0.02), mat="pod_trim", segs=48, bevel=0.015)
    P.cyl(0.44, 0.05, at=(0, 0, TOP + 0.05), mat="hull_gray", segs=48, bevel=0.01)
    for k in range(6):
        P.box((0.07, 0.07, 0.05), M=T((0, 0, TOP + 0.11)) @ RZ(k * 60) @ T((0.52, 0, 0)), mat="paint_yellow", bevel=0.01)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * 0.80, sy * 0.66
            z = ZC + math.sqrt(max(0.0, RCX ** 2 - x * x))
            P.box((0.18, 0.14, 0.12), at=(x, y, z + 0.02), mat="hull_gray", bevel=0.025)
            P.tube(0.085, 0.05, 0.035, M=T((x, y, z + 0.14)) @ RX(90) @ RZ(0), mat="gear_silver", segs=20, bevel=0.005)
    P.cyl(0.05, 0.08, at=(0.55, -0.95, TOP - 0.35), mat="metal_dark", segs=12)
    P.cyl(0.012, 0.6, at=(0.55, -0.95, TOP - 0.03), mat="metal_bare", segs=8, bevel=0)
    # --- rear: orbital manoeuvring nozzles beside the hatch, umbilical panel, a boarding step
    for sx in (-1, 1):
        P.box((0.30, 0.10, 0.30), at=(sx * 0.95, -LC - 0.03, 0.58), mat="hull_gray", bevel=0.03)
        P.lathe([(0.11, 0.0), (0.075, 0.08), (0.05, 0.13)], M=T((sx * 0.95, -LC - 0.08, 0.58)) @ RX(90), mat="thruster", segs=20, bevel=0)
    P.box((0.34, 0.04, 0.24), at=(-0.95, -LC - 0.03, 1.55), mat="metal_dark", bevel=0.01)
    for k in range(3):
        P.cyl(0.03, 0.03, M=T((-1.03 + k * 0.08, -LC - 0.055, 1.55)) @ RX(90), mat="pod_gold", segs=10, bevel=0)
    P.box((0.9, 0.34, 0.05), at=(0, -LC - 0.15, 0.40), mat="tread_plate", bevel=0.01)
    # --- markings (the number is a decal; the rest is the same on all four pods)
    for s in (-1, 1):
        p, n = on_tube(s * 1.95, -40)
        P.text("WSV-1 HALCYON", 0.085, M=surf(p, n, (-1, 0, 0)), mat="paint_black", depth=0.004)
        p, n = on_tube(s * 1.72, 180 + 12)
        P.text("LANDING POD", 0.075, M=surf(p, n, (1, 0, 0)), mat="paint_black", depth=0.004)
    # technical insignia on the left section (an original patch: survey ring and the twin stars)
    Mi = T((-1.95, RB * math.cos(math.radians(8)) + 0.01, ZC + RB * math.sin(math.radians(8)))) @ align_z((0, math.cos(math.radians(8)), math.sin(math.radians(8))))
    P.tube(0.20, 0.16, 0.008, M=Mi, mat="paint_red", segs=36, bevel=0)
    P.cyl(0.16, 0.006, M=Mi, mat="ship_blue", segs=36, bevel=0)
    P.cyl(0.045, 0.012, M=Mi @ T((-0.04, 0.02, 0.004)), mat="pod_orange", segs=16, bevel=0)
    P.cyl(0.03, 0.012, M=Mi @ T((0.05, -0.02, 0.004)), mat="paint_red", segs=16, bevel=0)
    # the technical panel with the red arrow on the right section (IMAGE 28)
    Mt = T((1.95, RB * math.cos(math.radians(10)) + 0.012, ZC + RB * math.sin(math.radians(10)))) @ align_z((0, math.cos(math.radians(10)), math.sin(math.radians(10))))
    P.box((0.42, 0.26, 0.006), M=Mt, mat="paint_white", bevel=0)
    P.box((0.30, 0.018, 0.01), M=Mt @ T((0.0, -0.04, 0.003)), mat="paint_red", bevel=0)
    P.prism([(0.15, -0.075), (0.21, -0.04), (0.15, -0.005)], 0.01, M=Mt @ T((0, 0, 0.003)), mat="paint_red", bevel=0)
    P.box((0.36, 0.02, 0.008), M=Mt @ T((0, 0.08, 0.003)), mat="paint_black", bevel=0)
    # the pod number (IMAGE 27: beside the core on the white section; drawn at run time): front-facing on both
    # sections, and on the tube's top for the view from the bay walkway
    for s in (-1, 1):
        for (nm, x, phi, w) in (("num", 1.55, -14, 0.40), ("num_top", 1.75, 62, 0.46)):
            p, n = on_tube(s * x, phi, 0.006)
            marker("decal", f"{nm}_{'l' if s < 0 else 'r'}", at=p[:], w=w, h=w * 0.72, face=list(n), right=[-1, 0, 0], color="#d8401c" if nm == "num" else "#d8401c")
    return P, G, Fr


# ============================================================================================ hatch
def hatch():
    """The entrance door: a curved-edge plug hinged at its left edge (seen from outside), with a port and handles."""
    hx, hz0, hz1 = HATCH
    H = Part("pod_hatch")
    hinge = Vector((-hx - 0.05, -LC - 0.05, (hz0 + hz1) / 2))
    rel = lambda x, y, z: (x - hinge.x, y - hinge.y, z - hinge.z)  # noqa: E731
    pts = [(x - hinge.x, z - hinge.z) for (x, z) in rounded_rect(-hx - 0.04, hz0 - 0.04, hx + 0.04, hz1 + 0.04, 0.22)]
    H.prism(pts, 0.09, plane="XZ", M=T((0, -0.02, 0)), mat="pod_orange", bevel=0.015)
    H.prism([(x - hinge.x, z - hinge.z) for (x, z) in rounded_rect(-hx + 0.06, hz0 + 0.06, hx - 0.06, hz1 - 0.06, 0.16)], 0.02, plane="XZ",
            M=T((0, 0.07, 0)), mat="padding_light", bevel=0.005)
    Mw = T(rel(0, -LC - 0.07, hz1 - 0.42)) @ RX(90)
    H.tube(0.17, 0.12, 0.05, M=Mw, mat="pod_trim", segs=28, bevel=0.008)
    H.cyl(0.12, 0.012, M=Mw, mat="pod_glass", segs=28, bevel=0)
    H.box((0.06, 0.05, 0.36), at=rel(hx - 0.14, -LC - 0.10, (hz0 + hz1) / 2), mat="handle_yellow", bevel=0.015)
    H.box((0.05, 0.06, 0.28), at=rel(hx - 0.14, -LC + 0.08, (hz0 + hz1) / 2), mat="handle_yellow", bevel=0.015)
    for z in (hz0 + 0.3, hz1 - 0.3):
        H.cyl(0.05, 0.16, M=T(rel(-hx - 0.02, -LC - 0.06, z)), mat="metal_dark", segs=12, bevel=0.01)
    H.text("PUSH · ROTATE", 0.04, M=surf(rel(0.05, -LC - 0.075, hz0 + 0.35), (0, -1, 0), (1, 0, 0)), mat="paint_black", depth=0.003)
    ob = H.finish(sharp=40, at=hinge[:], part="pod_hatch", dynamic=1)
    props(ob, hinge_axis=[0, 0, 1], open_deg=-105)
    return ob


# ============================================================================================ gear
def strut(P, a, b, r, mat, segs=14):
    a, b = Vector(a), Vector(b)
    d = b - a
    q = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix().to_4x4()
    P.cyl(r, d.length, M=T((a + b) / 2) @ q, mat=mat, segs=segs, bevel=min(0.01, r * 0.3))


def wheel_leg(sx, sy):
    """A corner leg: a black housing at the base, the gold shock body and chrome rod (IMAGE 28's chunky struts), a
    trailing fork and a rugged wheel outboard. Retracts inward under the base (about the long axis)."""
    H = Vector((sx * 1.85, sy * 0.72, 0.08))
    P = Part(f"gear_{'r' if sx > 0 else 'l'}{'f' if sy > 0 else 'b'}")
    rw, ww = 0.42, 0.30
    axle = Vector((sx * 2.12, sy * 0.72, GROUND + rw))
    rel = lambda v: Vector(v) - H  # noqa: E731
    P.box((0.30, 0.34, 0.20), at=rel((H.x, H.y, H.z - 0.04)), mat="hull_black", bevel=0.03)
    strut(P, rel((H.x, H.y, H.z - 0.12)), rel((H.x, H.y, H.z - 0.48)), 0.095, "pod_gold", 18)
    for k in range(4):
        P.tube(0.112, 0.09, 0.025, at=rel((H.x, H.y, H.z - 0.18 - k * 0.08)), mat="metal_dark", segs=18, bevel=0)
    strut(P, rel((H.x, H.y, H.z - 0.48)), rel((H.x, H.y, axle.z + 0.10)), 0.055, "metal_chrome", 14)
    # fork: from the rod foot out to the axle
    P.box((0.12, 0.16, 0.12), at=rel((H.x, H.y, axle.z + 0.08)), mat="metal_dark", bevel=0.02)
    strut(P, rel((H.x, H.y, axle.z + 0.08)), rel((axle.x - sx * 0.17, axle.y, axle.z)), 0.045, "gear_metal", 12)
    P.cyl(0.07, 0.10, M=T(rel((axle.x - sx * 0.19, axle.y, axle.z))) @ RY(90), mat="metal_dark", segs=16, bevel=0.01)
    W = Part("_w")
    veh.tyre(W, rw, ww, 0.25, tread="ag", lugs=20)
    veh.rim(W, 0.25, ww, mat="pod_trim", outer=sx)
    P.add_part(W, M=T(rel(axle)))
    ob = P.finish(sharp=40, col=0)
    ob.location = H
    # retracts inward under the base: a rotation about the long axis, toward the centre line
    props(ob, kind="gear", id=f"{'r' if sx > 0 else 'l'}{'f' if sy > 0 else 'b'}", part=ob.name, dynamic=1, axis=[0, 1 if sx > 0 else -1, 0], angle=82, travel=0)
    return ob


def nose_leg():
    """The narrow central support leg under the window (IMAGE 28): white telescopic strut with an orange band and a
    round footpad. Folds back under the base."""
    H = Vector((0, 1.02, 0.06))
    P = Part("gear_nose")
    rel = lambda v: Vector(v) - H  # noqa: E731
    P.box((0.24, 0.22, 0.14), at=rel((0, H.y, H.z - 0.02)), mat="hull_black", bevel=0.02)
    strut(P, rel((0, H.y, H.z - 0.08)), rel((0, H.y, GROUND + 0.42)), 0.07, "pod_white", 16)
    P.tube(0.075, 0.06, 0.08, at=rel((0, H.y, GROUND + 0.62)), mat="pod_orange", segs=16, bevel=0)
    strut(P, rel((0, H.y, GROUND + 0.42)), rel((0, H.y, GROUND + 0.10)), 0.045, "metal_chrome", 12)
    P.lathe([(0.0, 0.0), (0.24, 0.0), (0.24, 0.03), (0.16, 0.07), (0.06, 0.10), (0.0, 0.10)], at=rel((0, H.y, GROUND)), mat="hull_black", segs=28, bevel=0)
    P.cyl(0.235, 0.012, at=rel((0, H.y, GROUND + 0.006)), mat="rubber", segs=28, bevel=0)
    ob = P.finish(sharp=40, col=0)
    ob.location = H
    props(ob, kind="gear", id="nose", part="gear_nose", dynamic=1, axis=[1, 0, 0], angle=-86, travel=0)
    return ob


# ============================================================================================ cabin
def seat(P, M, harness=True):
    """A cabin seat (local +Y forward): padded shell, headrest, armrests, five-point harness."""
    veh.seat(P, M, w=0.56, mat="padding_gray", frame="metal_dark", back_h=0.66, base_h=0.40)
    if harness:
        for s in (-1, 1):
            P.box((0.05, 0.012, 0.62), M=M @ T((s * 0.12, -0.17, 0.78)) @ RX(10), mat="fabric_orange", bevel=0)
        P.box((0.05, 0.012, 0.22), M=M @ T((0, -0.02, 0.56)) @ RX(-60), mat="fabric_orange", bevel=0)
        P.cyl(0.04, 0.02, M=M @ T((0, -0.12, 0.68)) @ RX(80), mat="metal_chrome", segs=12, bevel=0)


def cabin():
    """The pressure volume: liner, floor, seats, the pilot's console, lockers, life support, lights."""
    C = Part("pod_cabin")         # walls, floor, console, seats: the walkable shell (colliders)
    Dt = Part("pod_cabin_detail")  # small things
    E = Part("pod_cabin_glow")    # task and emergency lighting
    # --- the tube's liner (inward), opened toward the nose and the vestibule
    xs = [-(XE - 0.12) + k * (2 * (XE - 0.12)) / 24 for k in range(25)]
    n = 48
    rings = [[(x, RBI * math.cos(math.tau * i / n), ZC + RBI * math.sin(math.tau * i / n)) for i in range(n)] for x in xs]
    L = Part("_liner")
    L.loft(rings, mat="padding_light", closed=True, cap_a=False, cap_b=False, bevel=0, flip=True)
    L.cut_faces(lambda c: abs(c.x) < 1.06 and c.y > 0.28)
    L.cut_faces(lambda c: abs(c.x) < 0.56 and c.y < -0.28)
    L.cut_faces(lambda c: c.z < FLOOR - 0.02)
    C.add_part(L)
    # nose and vestibule: lined tunnels from the tube out to the face plates
    def tunnel(x0, x1, z1, y0, y1, r):
        prof = rounded_rect(x0, FLOOR - 0.05, x1, z1, r, 6)
        rings = [[(x, y, z) for (x, z) in prof] for y in (y0, y1)]
        C.loft(rings, mat="padding_light", closed=True, cap_a=False, cap_b=False, bevel=0, flip=True)
    tunnel(-1.04, 1.04, ZC + 1.12, 0.26, LC - 0.06, 0.5)
    tunnel(-0.56, 0.56, HATCH[2] + 0.06, -0.26, -LC + 0.06, 0.24)
    # orange structural frames round the openings and at the tube ends
    for (y, w, z1) in ((0.27, 1.06, ZC + 1.12), (-0.27, 0.57, HATCH[2] + 0.06)):
        pts = rounded_rect(-w - 0.06, FLOOR - 0.04, w + 0.06, z1 + 0.06, 0.5 if w > 1 else 0.26, 6)
        C.prism(pts, 0.05, plane="XZ", M=T((0, y - 0.025, 0)), mat="pod_orange", holes=[rounded_rect(-w + 0.02, FLOOR - 0.03, w - 0.02, z1 - 0.02, 0.46 if w > 1 else 0.22, 6)[::-1]], exact_holes=True, bevel=0)
    for s in (-1, 1):
        C.tube(RBI + 0.01, RBI - 0.07, 0.08, M=T((s * (XE - 0.2), 0, ZC)) @ RY(90), mat="pod_orange", segs=48, bevel=0)
        C.tube(RBI + 0.01, RBI - 0.05, 0.06, M=T((s * 1.15, 0, ZC)) @ RY(90), mat="pod_orange", segs=48, bevel=0)
    # floor: anti-slip plates on a single level, nose and vestibule included
    hw = math.sqrt(RBI ** 2 - (ZC - FLOOR) ** 2)
    C.box((2 * (XE - 0.14), 2 * hw, 0.06), at=(0, 0, FLOOR - 0.03), mat="tread_plate", bevel=0.005)
    C.box((2.08, LC - 0.06 - hw, 0.06), at=(0, (hw + LC - 0.06) / 2, FLOOR - 0.03), mat="tread_plate", bevel=0.005)
    C.box((1.12, LC - 0.06 - hw, 0.06), at=(0, -(hw + LC - 0.06) / 2, FLOOR - 0.03), mat="tread_plate", bevel=0.005)
    for x in (-1.15, 1.15):
        Dt.box((0.06, 2 * hw, 0.012), at=(x, 0, FLOOR + 0.006), mat="paint_yellow", bevel=0)
    # --- the pilot's station: console under the front window, the touchscreen, tactile buttons, side stick
    yc = LC - 0.42
    C.box((1.7, 0.36, 0.56), at=(0, yc + 0.06, FLOOR + 0.28), mat="padding_gray", bevel=0.04)
    C.box((1.7, 0.5, 0.06), M=T((0, yc - 0.02, FLOOR + 0.6)) @ RX(-8), mat="plastic_dark", bevel=0.02)
    Ms = T((0, yc - 0.06, FLOOR + 0.98)) @ RX(-22)          # the MFD (faces the pilot, -Y)
    C.box((0.74, 0.05, 0.46), M=Ms @ T((0, 0.03, 0)), mat="plastic_dark", bevel=0.012)
    Dt.box((0.66, 0.004, 0.38), M=Ms @ T((0, -0.003, 0)), mat="screen", bevel=0)
    loc, rot, _ = (Ms @ T((0, -0.008, 0))).decompose()
    e = rot.to_euler("XYZ")
    marker("screen", "pod_mfd", at=loc[:], rot=(math.degrees(e.x), math.degrees(e.y), math.degrees(e.z)), w=0.66, h=0.38)
    C.box((0.1, 0.36, 0.42), at=(-0.82, yc - 0.05, FLOOR + 0.82), mat="plastic_dark", bevel=0.02)
    Ma = T((-0.77, yc - 0.06, FLOOR + 0.86)) @ RZ(-28) @ RX(-12)
    Dt.box((0.26, 0.004, 0.2), M=Ma, mat="screen", bevel=0)
    loc, rot, _ = (Ma @ T((0, -0.004, 0))).decompose()
    e = rot.to_euler("XYZ")
    marker("screen", "pod_aux", at=loc[:], rot=(math.degrees(e.x), math.degrees(e.y), math.degrees(e.z)), w=0.26, h=0.2)
    for i in range(10):
        for row in range(2):
            x = -0.62 + i * 0.138
            Dt.box((0.06, 0.03, 0.025), M=T((x, yc - 0.17 - row * 0.07, FLOOR + 0.65 - row * 0.012)) @ RX(-8), mat="emit_amber" if (i + row) % 4 == 0 else "plastic_black", bevel=0.004)
    Dt.box((0.12, 0.1, 0.04), at=(0.62, yc - 0.18, FLOOR + 0.66), mat="paint_red", bevel=0.01)
    Dt.text("ABORT", 0.025, M=surf((0.62, yc - 0.18, FLOOR + 0.682), (0, 0, 1), (1, 0, 0)), mat="paint_white", depth=0.002)
    Dt.cyl(0.03, 0.2, at=(0.48, yc - 0.12, FLOOR + 0.72), mat="plastic_black", segs=12)
    Dt.sphere(0.04, at=(0.48, yc - 0.12, FLOOR + 0.84), mat="plastic_black", segs=12, rings=8)
    # overhead switch panel in the nose
    Mo = T((0, LC - 0.62, ZC + 1.06)) @ RX(25)
    Dt.box((0.9, 0.3, 0.04), M=Mo, mat="plastic_dark", bevel=0.01)
    for i in range(12):
        Dt.box((0.02, 0.02, 0.05), M=Mo @ T((-0.38 + i * 0.07, 0.04 if i % 2 else -0.06, -0.04)), mat="metal_chrome", bevel=0)
    # seats: the pilot facing the front window, two passengers facing the end windows
    seat(C, T((0, 0.30, FLOOR)))
    marker("seat", "pod_pilot", at=(0, 0.32, FLOOR + 0.46), eye=0.74, label="Pilot seat · pod", role="pilot")
    for s in (-1, 1):
        seat(C, T((s * 1.70, 0, FLOOR)) @ RZ(-90 * s))
        marker("seat", f"pod_p{'1' if s < 0 else '2'}", at=(s * 1.72, 0, FLOOR + 0.46), rot=(0, 0, -90 * s), eye=0.74, label="Passenger seat · pod", role="crew")
    # --- equipment: lockers either side of the vestibule, life support, suits rack, first aid
    for s in (-1, 1):
        x0 = s * 0.80
        C.box((0.46, 0.34, 1.26), at=(x0, -0.80, FLOOR + 0.70), mat="padding_gray", bevel=0.03)
        for k in range(3):
            Dt.box((0.40, 0.02, 0.38), at=(x0, -0.62, FLOOR + 0.30 + k * 0.42), mat="plastic_white", bevel=0.01)
            Dt.box((0.12, 0.03, 0.025), at=(x0, -0.61, FLOOR + 0.44 + k * 0.42), mat="handle_yellow", bevel=0.006)
    Dt.text("O2 · CO2 SCRUB", 0.03, M=surf((-0.80, -0.605, FLOOR + 1.36), (0, 1, 0), (-1, 0, 0)), mat="paint_black", depth=0.002)
    Dt.text("SUIT · TOOLS", 0.03, M=surf((0.80, -0.605, FLOOR + 1.36), (0, 1, 0), (-1, 0, 0)), mat="paint_black", depth=0.002)
    # the life-support unit and air filters in the tube's upper wall, with vents
    for s in (-1, 1):
        for x in (s * 0.75, s * 1.95):
            M = T((x, 0, ZC)) @ RX(-28) @ T((0, 0, RBI - 0.06))
            Dt.box((0.36, 0.30, 0.08), M=M, mat="plastic_white", bevel=0.015)
            for k in range(5):
                Dt.box((0.30, 0.015, 0.02), M=M @ T((0, -0.1 + k * 0.05, -0.045)), mat="metal_dark", bevel=0)
    # service lines along the ceiling with clips, hand grips, the hatch's inner lever
    for y in (-0.34, 0.34):
        Dt.pipe([Vector((-(XE - 0.3), y, ZC + math.sqrt(RBI ** 2 - y * y) - 0.06)), Vector((XE - 0.3, y, ZC + math.sqrt(RBI ** 2 - y * y) - 0.06))], 0.022, mat="metal_bare", segs=8)
        for k in range(7):
            x = -(XE - 0.5) + k * (2 * (XE - 0.5)) / 6
            Dt.box((0.04, 0.06, 0.05), at=(x, y, ZC + math.sqrt(RBI ** 2 - y * y) - 0.06), mat="metal_dark", bevel=0.005)
    for s in (-1, 1):
        Dt.pipe([Vector((s * 0.6, -0.5, ZC + 0.86)), Vector((s * 0.6, -0.18, ZC + 0.98)), Vector((s * 1.0, -0.18, ZC + 0.98))], 0.016, mat="handle_yellow", segs=8)
    Dt.box((0.05, 0.06, 0.5), at=(HATCH[0] + 0.12, -LC + 0.14, (HATCH[1] + HATCH[2]) / 2), mat="handle_yellow", bevel=0.012)
    marker("hatch", "pod_in", at=(HATCH[0] + 0.1, -LC + 0.25, (HATCH[1] + HATCH[2]) / 2), label="Pod hatch")
    marker("hatch", "pod_out", at=(0, -LC - 0.45, 1.3), label="Pod hatch")
    # lighting: cool-white task strips along the ceiling, cyan accents, red emergency lamps by the hatch
    for y in (-0.18, 0.18):
        E.box((2 * (XE - 0.6), 0.05, 0.02), at=(0, y, ZC + math.sqrt(RBI ** 2 - y * y) - 0.03), mat="emit_white", bevel=0)
    for s in (-1, 1):
        E.box((0.02, 0.6, 0.02), at=(s * 1.04, LC - 0.6, FLOOR + 1.8), mat="emit_cyan", bevel=0)
        E.box((0.06, 0.03, 0.06), at=(s * 0.5, -LC + 0.12, HATCH[2] + 0.12), mat="emit_red", bevel=0.005)
    light("pod_c1", at=(0, 0, ZC + 0.9), color=(0.88, 0.95, 1.0), power=7, dist=4.0, group="ranger_cabin")
    light("pod_c2", at=(0, LC - 0.5, ZC + 0.85), color=(0.85, 0.96, 1.0), power=5, dist=3.0, group="ranger_cabin")
    for s in (-1, 1):
        light(f"pod_c{'3' if s < 0 else '4'}", at=(s * 1.8, 0, ZC + 0.75), color=(0.9, 0.95, 1.0), power=4, dist=3.0, group="ranger_cabin")
    return C, Dt, E


# ============================================================================================ lights, markers, collision
def fixtures():
    P = Part("pod_lamps")
    for s, col, mtl in ((-1, (1.0, 0.1, 0.05), "emit_red"), (1, (0.1, 1.0, 0.3), "emit_green")):
        at_ = (s * (XE - 0.35), 0, ZC + RB + 0.02)
        P.sphere(0.045, at=at_, mat=mtl, segs=12, rings=8)
        light(f"nav_{'l' if s < 0 else 'r'}", at=at_, color=col, power=5, dist=7, group="ranger_nav")
    P.cyl(0.06, 0.08, at=(-0.55, 0.95, TOP - 0.36), mat="emit_amber", segs=12)
    light("beacon", at=(-0.55, 0.95, TOP - 0.28), color=(1.0, 0.6, 0.2), power=5, dist=8, group="ranger_nav")
    for sx in (-1, 1):
        for sy in (-1, 1):
            at_ = (sx * 0.55, sy * 0.85, 0.02)
            P.cyl(0.09, 0.03, at=at_, mat="emit_white", segs=16, bevel=0)
            light(f"land_{sx}{sy}", at=(at_[0], at_[1], -0.05), color=(1.0, 0.97, 0.9), power=90, dist=45, kind="spot", rot=(0, 0, 0), group="ranger_land")
    light("dock_top", at=(0, 0.7, TOP + 0.1), color=(0.95, 0.97, 1.0), power=40, dist=20, kind="spot", rot=(180, 0, 0), group="ranger_dock")
    return P


def markers():
    for sx in (-1, 1):
        for sy in (-1, 1):
            marker("engine", f"lift_{'r' if sx > 0 else 'l'}{'f' if sy > 0 else 'b'}", at=(sx * 1.22, sy * 0.52, -0.06), dir=[0, 0, -1], thrust=21000, w=0.42, h=0.5)
    for sx in (-1, 1):
        marker("engine", f"main_{'r' if sx > 0 else 'l'}", at=(sx * 0.95, -LC - 0.22, 0.58), dir=[0, -1, 0], thrust=6000, w=0.22, h=0.3)
    k = 0
    for s in (-1, 1):
        for zs in (1, -1):
            c = (s * 2.08, 0, ZC + zs * (RB + 0.06))
            for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, zs)):
                marker("rcs", f"r{k}", at=(c[0] + d[0] * 0.2, c[1] + d[1] * 0.18, c[2] + d[2] * 0.08), dir=list(d))
                k += 1
    marker("dock", "top", at=(0, 0, TOP + 0.10), dir=[0, 0, 1], up=[0, 1, 0], label="Docking collar")
    marker("cog", "pod", at=(0, 0, 1.15))
    marker("vehicle", "pod", at=(0, 0, 0), length=2 * LC, span=2 * XE, mass=7400, ground=GROUND, s0=0.5)


def collision():
    """Convex pieces for flight (engine builds hulls) and the glazing as its own hit boxes."""
    import bmesh as _bm  # noqa: F811
    out = []

    def hull_obj(name, pts):
        bm = _bm.new()
        for p in pts:
            bm.verts.new(p)
        _bm.ops.convex_hull(bm, input=bm.verts[:])
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
        bm.free()
        me.materials.append(mat("hull_black"))
        ob = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(ob)
        props(ob, colonly=1, hull="convex")
        ob.hide_render = True
        out.append(ob)

    hull_obj("col_cabin", [(x, y, z) for (x, z) in core_prof(0.0, 14, 2, 3) for y in (-LC, LC)])
    for s in (-1, 1):
        hull_obj(f"col_tube_{'l' if s < 0 else 'r'}", [(s * x, RB * math.cos(math.tau * i / 16), ZC + RB * math.sin(math.tau * i / 16)) for x in (XB0, XE) for i in range(16)])
        hull_obj(f"col_glass_end_{'l' if s < 0 else 'r'}", [(s * (XE + 0.09), RW_E * math.cos(math.tau * i / 16), ZC + RW_E * math.sin(math.tau * i / 16)) for i in range(16)]
                 + [(s * (XE - 0.04), 0, ZC)])
    hull_obj("col_glass_front", [(RW_F * math.cos(math.tau * i / 16), LC + 0.1, ZC + RW_F * math.sin(math.tau * i / 16)) for i in range(16)] + [(0, LC - 0.04, ZC)])
    hull_obj("col_base", [(x, y, z) for x in (-2.37, 2.37) for y in (-1.03, 1.03) for z in (0.0, 0.47)])
    hull_obj("col_dock", [(0.6 * math.cos(math.tau * i / 12), 0.6 * math.sin(math.tau * i / 12), z) for i in range(12) for z in (TOP - 0.1, TOP + 0.10)])
    return out


def build():
    reset()
    hul, gl, fr = hull()
    hull_ob = hul.finish(sharp=38, part="pod_hull")
    fr.finish(sharp=38, part="pod_frames")
    glass_ob = gl.finish(col=0, shadow=0, part="pod_glazing")
    hatch_ob = hatch()
    gears = [wheel_leg(sx, sy) for sx in (-1, 1) for sy in (-1, 1)] + [nose_leg()]
    C, Dt, E = cabin()
    cab = C.finish(sharp=40, part="pod_cabin")
    det = Dt.finish(sharp=40, col=0, part="pod_cabin_detail")
    glow = E.finish(col=0, shadow=0, part="pod_cabin_glow")
    lamps = fixtures().finish(col=0, part="pod_lamps")
    markers()
    collision()
    bake_ao([hull_ob, hatch_ob, cab, det] + gears, local_dist=0.9, ground_z=GROUND)
    return hull_ob, glass_ob


if __name__ == "__main__":
    build()
    if "--preview" in sys.argv:
        # the number decal, for the preview only
        P = Part("_preview_num")
        for s in (-1, 1):
            p, n = on_tube(s * 1.55, -14, 0.006)
            P.text("01", 0.34, M=surf(p, n, (-1, 0, 0)), mat="pod_orange", depth=0.004)
        ob = P.finish(col=0)
        preview("pod_front", (0, 9.0, 1.0), (0, 0, 0.85), res=(1000, 760), lens=50, samples=48, sky=(0.02, 0.02, 0.025), sky_strength=1.0, sun=4.0, sun_rot=(60, 0, 160))
        preview("pod_34", (-6.8, 7.4, 3.4), (0.2, 0, 1.2), res=(1000, 760), lens=45, samples=48, sky=(0.35, 0.5, 0.8), sky_strength=0.8, sun=4.5, sun_rot=(55, 0, 200))
        preview("pod_rear", (3.6, -6.5, 2.6), (0, 0, 1.2), res=(1000, 760), lens=45, samples=40, sun=4.5, sun_rot=(55, 0, 20))
        preview("pod_cabin", (0.0, -0.95, FLOOR + 1.62), (0.0, LC, ZC - 0.1), res=(1000, 760), lens=16, samples=40, sun=2.0, sun_rot=(40, 0, 160), sky_strength=1.0)
        preview("pod_cabin_side", (0.6, 0.6, FLOOR + 1.55), (-2.4, -0.2, ZC), res=(1000, 760), lens=16, samples=40, sun=2.0, sun_rot=(40, 0, 160), sky_strength=1.0)
        sys.exit(0)
    export_glb("landing_pod")
    save_blend("landing_pod")
