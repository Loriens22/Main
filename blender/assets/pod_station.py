"""WSV-1 HALCYON pod launch and recovery station (Part 2 directive, section 06 item 12): the moving hardware of one of
the four stations in the pod bay, instanced at each `podbay` marker of the ship (interior and exterior share it).

  * the ventral doors: two leaves 0.48 m thick that are both the bay floor and the ship's outer skin; they part
    sideways into pockets in the hull (`door_p`, `door_s`);
  * the docking column from the bay ceiling down to the pod's dome collar, with four latch claws that close round the
    pod's handling brackets (`claw_0..3`, hinged at the column's flange);
  * the access bridge from the crew walkway to the pod's hatch, which retracts under the walkway (`bridge`).
(The glass pressure wall and its gate door, the walkway and the station's displays are part of the interior.)

Frame (station-local, the ship's axes): origin on the bay floor at the station centre (ship z -6.6); +X starboard
(toward the walkway and the pod's hatch), +Y along the ship, +Z up. The pod hangs with its floor at the walkway
level (local z 3.0), its front window to port.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from bl import *  # noqa: E402,F403
from fac import T, RX, RY, RZ  # noqa: E402
from mathutils import Vector  # noqa: E402

ZW = 3.0             # walkway (and pod floor) above the bay floor
ZC_ = 6.0            # bay ceiling
POD_BELLY = ZW - 0.62
POD_TOP = POD_BELLY + 2.86 + 0.10    # the pod's collar face
DOOR_T = 0.48
DOOR_W, DOOR_L = 2.95, 7.2
BRIDGE_X0, BRIDGE_X1 = 1.40, 2.92


def doors():
    out = []
    for s, nm in ((-1, "door_p"), (1, "door_s")):
        P = Part(nm)
        cx = s * DOOR_W / 2
        # the slab: deck plates on top (the bay floor), hull plating underneath, a pressure seal along the meeting edge
        P.box((DOOR_W, DOOR_L, DOOR_T - 0.04), at=(cx, 0, -DOOR_T / 2 - 0.02), mat="hull_gray", bevel=0.03)
        P.box((DOOR_W - 0.06, DOOR_L - 0.06, 0.04), at=(cx, 0, -0.02), mat="floor_panel_dark", bevel=0.005)
        for k in range(6):
            P.box((DOOR_W - 0.2, 0.03, 0.006), at=(cx, -DOOR_L / 2 + 0.6 + k * 1.2, 0.002), mat="metal_dark", bevel=0)
        P.box((0.06, DOOR_L, DOOR_T), at=(s * 0.03, 0, -DOOR_T / 2), mat="rubber", bevel=0.01)
        for k in range(12):
            P.box((0.16, 0.5, 0.006), at=(s * 0.12, -DOOR_L / 2 + 0.3 + k * 0.6, 0.003), mat="paint_yellow" if k % 2 else "paint_black", bevel=0)
        # the outer face: hull seams and the station number's backing band
        P.box((DOOR_W - 0.3, 0.08, 0.02), at=(cx, 0, -DOOR_T - 0.005), mat="hull_seam", bevel=0)
        ob = P.finish(sharp=40, col=0, part=nm, dynamic=1)
        props(ob, axis=[s, 0, 0], travel=DOOR_W + 0.05)
        out.append(ob)
    return out


def column():
    """The docking column: a flange on the ceiling, a sleeve down to the pod's collar, the capture ring and lights."""
    P = Part("station_column")
    h = ZC_ - POD_TOP
    P.cyl(1.05, 0.10, at=(0, 0, ZC_ - 0.05), mat="metal_gunmetal", segs=40, bevel=0.02)
    P.tube(0.66, 0.50, h, at=(0, 0, POD_TOP + h / 2), mat="metal_gunmetal", segs=40, bevel=0.02)
    P.tube(0.70, 0.46, 0.08, at=(0, 0, POD_TOP + 0.04), mat="pod_trim", segs=40, bevel=0.01)
    for k in range(6):
        a = k * 60
        P.box((0.08, 0.08, 0.06), M=T((0, 0, POD_TOP + 0.02)) @ RZ(a) @ T((0.58, 0, 0)), mat="paint_yellow", bevel=0.01)
    for k in range(8):
        P.box((0.06, 0.12, h - 0.1), M=T((0, 0, POD_TOP + h / 2)) @ RZ(k * 45 + 22.5) @ T((0.68, 0, 0)), mat="metal_dark", bevel=0.01)
    # umbilical arm with a hose to the pod's service panel side
    P.pipe([Vector((0.6, 0.0, ZC_ - 0.3)), Vector((1.2, 0.0, ZC_ - 0.5)), Vector((1.4, 0.0, POD_TOP - 0.6))], 0.05, mat="rubber", segs=10)
    P.box((0.3, 0.2, 0.18), at=(0.95, 0, ZC_ - 0.2), mat="metal_dark", bevel=0.02)
    light("station_flood", at=(0, -1.0, ZC_ - 0.25), color=(1.0, 0.96, 0.88), power=10, dist=7, group="hal", room="podbay")
    return P.finish(sharp=40, part="station_column")


def claws():
    """Four latch claws, hinged on the flange, closing on the pod's handling brackets (pod at +-0.80 along the ship,
    +-0.66 across)."""
    out = []
    k = 0
    for sx in (-1, 1):
        for sy in (-1, 1):
            bx, by = sx * 0.66, sy * 0.80
            hinge = Vector((bx * 1.75, by * 1.45, ZC_ - 0.12))
            tip = Vector((bx, by, POD_TOP + 0.08))
            P = Part(f"claw_{k}")
            rel = lambda v: Vector(v) - hinge  # noqa: E731
            d = tip - hinge
            q = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix().to_4x4()
            P.box((0.14, 0.14, d.length), M=T(rel((hinge + tip) / 2)) @ q, mat="paint_yellow", bevel=0.025)
            P.box((0.22, 0.16, 0.16), at=rel(hinge), mat="metal_dark", bevel=0.03)
            P.box((0.16, 0.2, 0.08), at=rel(tip + Vector((0, 0, -0.02))), mat="metal_gunmetal", bevel=0.02)
            P.cyl(0.035, 0.24, M=T(rel(tip)) @ RY(90), mat="metal_chrome", segs=10)
            ob = P.finish(sharp=40, col=0, part=f"claw_{k}", dynamic=1)
            ob.location = hinge
            # opening swings the tip outward (about the horizontal axis normal to the claw's plane)
            ax = Vector((0, 0, 1)).cross(Vector((bx, by, 0)).normalized()).normalized()
            props(ob, axis=list(ax), angle=-38)
            out.append(ob)
            k += 1
    return out


def bridge():
    """The access bridge from the walkway gate to the pod's hatch: a grated deck with yellow edges and kick plates;
    it retracts under the walkway grating."""
    P = Part("bridge")
    L = BRIDGE_X1 - BRIDGE_X0
    cx = (BRIDGE_X0 + BRIDGE_X1) / 2
    P.box((L, 1.1, 0.07), at=(cx, 0, ZW - 0.05), mat="grating", bevel=0.01)
    for s in (-1, 1):
        P.box((L, 0.05, 0.14), at=(cx, s * 0.56, ZW - 0.02), mat="paint_yellow", bevel=0.01)
    P.box((0.08, 1.1, 0.09), at=(BRIDGE_X0 + 0.04, 0, ZW - 0.045), mat="rubber", bevel=0.01)
    for k in range(4):
        P.box((0.05, 1.0, 0.012), at=(BRIDGE_X0 + 0.25 + k * 0.38, 0, ZW - 0.012), mat="paint_yellow", bevel=0)
    ob = P.finish(sharp=40, part="bridge", dynamic=1)
    props(ob, axis=[1, 0, 0], travel=L + 0.08)
    return ob


def build():
    reset()
    doors()
    column()
    claws()
    bridge()
    marker("pod", "seat", at=(0, 0, POD_BELLY))


if __name__ == "__main__":
    build()
    if "--preview" in sys.argv:
        preview("station", (6.5, -7.5, 5.0), (0, 0, 2.5), res=(1000, 760), lens=30, samples=32)
        sys.exit(0)
    export_glb("pod_station")
    save_blend("pod_station")
