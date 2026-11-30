"""The emergency field beacon (Part 2 directive, section 22: "emergency beacons aid the return path").

A folding tripod marker the crew carry eight of and set down on the way out from the pod: a weighted orange body on
three splayed legs, retro-reflective bands, a flashing lamp head (its own piece: the game drives its light), a whip
antenna for the pod's direction finder, a spike to bite into crust or ice. About 1.3 m tall.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from bl import *  # noqa: E402,F403
from mathutils import Vector  # noqa: E402

TAU = math.tau


def build():
    reset()
    P = Part("field_beacon")
    # the legs: three splayed tubes from the body's foot, rubber feet
    for k in range(3):
        a = k * TAU / 3
        top = Vector((math.cos(a) * 0.06, math.sin(a) * 0.06, 0.42))
        foot = Vector((math.cos(a) * 0.38, math.sin(a) * 0.38, 0.0))
        d = top - foot
        L = d.length
        rot = (0, math.degrees(math.acos(d.z / L)), math.degrees(math.atan2(d.y, d.x)))
        P.cyl(0.014, L, at=tuple((foot + top) / 2), rot=rot, mat="metal_bare", segs=8, bevel=0)
        P.sphere(0.03, at=tuple(foot + Vector((0, 0, 0.015))), mat="rubber", segs=10, rings=6, scale=(1, 1, 0.6))
        # the hinge clevis on the body
        P.box((0.05, 0.03, 0.05), at=(math.cos(a) * 0.065, math.sin(a) * 0.065, 0.44), rot=(0, 0, math.degrees(a)), mat="metal_dark", bevel=0.004)
    # the ground spike
    P.lathe([(0.0, -0.18), (0.012, -0.12), (0.012, 0.42), (0.0, 0.42)], mat="metal_bare", segs=8, bevel=0)
    # the body: a weighted orange cylinder, two reflective bands, a label plate
    P.cyl(0.075, 0.62, at=(0, 0, 0.74), mat="fb_body", segs=20, bevel=0.01)
    P.cyl(0.085, 0.05, at=(0, 0, 0.45), mat="metal_dark", segs=20, bevel=0.006)
    for z in (0.62, 0.86):
        P.cyl(0.077, 0.04, at=(0, 0, z), mat="fb_stripe", segs=20, bevel=0)
    P.box((0.09, 0.01, 0.07), at=(0, -0.078, 0.74), mat="paint_white", bevel=0.002)
    P.text("SOS · ASV", size=0.016, at=(0, -0.0835, 0.75), rot=(90, 0, 0), mat="paint_black", depth=0.001)
    P.text("BEACON", size=0.012, at=(0, -0.0835, 0.725), rot=(90, 0, 0), mat="paint_black", depth=0.001)
    # the lamp housing: a cage over the lamp, a cap
    P.cyl(0.06, 0.03, at=(0, 0, 1.07), mat="metal_dark", segs=16, bevel=0.004)
    for k in range(4):
        a = k * TAU / 4 + 0.4
        P.cyl(0.006, 0.16, at=(math.cos(a) * 0.055, math.sin(a) * 0.055, 1.16), mat="metal_dark", segs=6, bevel=0)
    P.cyl(0.062, 0.025, at=(0, 0, 1.25), mat="metal_dark", segs=16, bevel=0.004)
    # the whip antenna and its base
    P.cyl(0.012, 0.04, at=(0.035, 0.035, 1.28), mat="rubber", segs=8, bevel=0)
    P.cyl(0.003, 0.42, at=(0.035, 0.035, 1.5), mat="metal_dark", segs=4, bevel=0)
    P.sphere(0.008, at=(0.035, 0.035, 1.71), mat="rubber", segs=8, rings=4)
    body = P.finish(sharp=30, part="field_beacon")
    lamp = Part("field_beacon_lamp")
    lamp.cyl(0.042, 0.13, at=(0, 0, 1.15), mat="fb_lamp", segs=14, bevel=0)
    lamp.finish(sharp=30, parent=body)
    bake_ao([o for o in bpy.context.scene.objects if o.type == "MESH"], local_dist=0.4)


if __name__ == "__main__":
    build()
    if "--preview" in sys.argv:
        preview("field_beacon", (1.6, -2.4, 1.3), (0, 0, 0.75), res=(800, 900), lens=50, samples=24)
        sys.exit(0)
    export_glb("field_beacon")
    save_blend("field_beacon")
