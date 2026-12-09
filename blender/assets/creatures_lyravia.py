"""Lyravia: the six native species (Part 2 directive, sections 14-21; IMAGES 15-22). ORIGINAL SPECIES of this game,
closely following the silhouettes and palette of the reference images: compact, blocky proportions kept exactly,
rendered as living animals (rounded edges, fibrous pelts, gel skin, stone plates, translucent tissue), skinned to
named rigs (blender/lib/bio.py), skins sculpted and baked (blender/lib/skin.py). Built at adult size in metres,
facing +Y, up +Z; exported to public/assets/creatures/lyravia/<id>.glb.

  bloomback   Floridorsum pratense     1.1 m long    IMAGES 15, 22  meadow grazer, a living moss mat and three
                                                                    partner flowers on its back, long pink tongue
  blub        Saltipes caeruleus       0.46 m        IMAGES 16, 17  tiny hopping gel-skinned herbivore, tall ears
  chorister   Cervicantor lyravianus   2.9 m tall    IMAGE 18       tall upright acoustic communicator: column neck,
                                                                    lateral antler resonators, fibre mantle
  monolith    Lithophos cubiceps       1.05 m tall   IMAGE 19       slow electrochemical mineral walker under a
                                                                    glowing silica cube
  veilwalker  Velambulans violaceus    3.3 m tall    IMAGE 20       buoyant hovering filter-feeder: violet body,
                                                                    branched antennae, long glowing tendrils
  slabber     Scutirostrum glaucum     1.15 m long   IMAGE 21       squat pool-edge mineral grazer under a slanted
                                                                    forehead plate, pale boxy snout
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from bl import *  # noqa: E402,F403
from bio import *  # noqa: E402,F403
from skin import Look  # noqa: E402
from mathutils import Matrix, Vector, noise  # noqa: E402
import bpy  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "public", "assets", "creatures", "lyravia")


def export(name):
    export_glb(name, out_dir=OUT, images=True)


def blk(P, size, at, mat, bev=0.035, rot=(0, 0, 0)):
    """a rounded block (bevelled box; the rig's subdivision rounds it further)"""
    P.box(size, at=at, rot=rot, mat=mat, bevel=min(bev, min(size) * 0.45))


def leg_chain(R, name, hip, foot, parent, knee_fwd=0.0):
    knee = Vector(hip).lerp(Vector(foot), 0.5) + Vector((0, knee_fwd, 0))
    return R.chain(name, [Vector(hip), knee, Vector(foot)], parent=parent)


# ================================================================================================ BLOOMBACK
BLOOM_LOOK = {
    # the living mat over the back: fine fibrous moss in emerald, teal and darker patches running down the flanks
    "bloom_pelt": Look("#3f8d6a", belly="#2f6a57", counter=0.0, mottle=0.45, mottle_size=0.07, spots=0.55, spot_size=0.09, spot_color="#24504a",
                       rough=0.85, rough_var=0.1, disp="wrinkles", amp=0.006, size=0.018, stretch=(1.0, 1.0, 0.35), groove=0.45, rim=0.2, seed=301),
    "bloom_face": Look("#2c4a44", mottle=0.35, mottle_size=0.05, spots=0.35, spot_size=0.05, spot_color="#3b2a3e", rough=0.6, disp="pores", amp=0.0015,
                       size=0.012, seed=302),
    "bloom_leg": Look("#3c3a48", belly="#2c2a36", mottle=0.35, mottle_size=0.05, spots=0.3, spot_size=0.04, spot_color="#2b4f47", rough=0.7,
                      disp="wrinkles", amp=0.002, size=0.02, seed=303),
    "bloom_drip": Look("#2e5a50", mottle=0.3, mottle_size=0.03, rough=0.8, disp="wrinkles", amp=0.001, size=0.01, stretch=(1.0, 1.0, 0.3), seed=305),
    "bloom_tongue": Look("#d98aa6", belly="#c06e8e", mottle=0.15, mottle_size=0.03, rough=0.28, disp="pores", amp=0.0008, size=0.006, seed=304),
}


def build_bloomback():
    """IMAGES 15, 22: a squat, nearly cubic moss-green body on four short dark legs; a slightly narrower dark-green
    head block set into the front, pale rectangular eyes with a blue inner half, a long soft pink tongue hanging from
    the mouth; three yellow-petalled flowers on dark red-brown stalks growing straight out of the back."""
    reset()
    rnd = random.Random(15)
    R = Rig("bloomback")
    L, W, H, z0 = 1.05, 0.95, 0.74, 0.32          # body length, width, height, belly height
    zc = z0 + H / 2
    sp = R.chain("sp", [Vector((0, 0.82, zc - 0.05)), Vector((0, 0.42, zc)), Vector((0, -0.1, zc)), Vector((0, -0.52, zc))])
    # body and its moss mat (the top half bulges a little: the mat is thick)
    B = Part("bb_body")
    blk(B, (W, L, H), (0, -0.05, zc), "bloom_pelt", bev=0.09)
    # the mat's overhanging edge and drips down the flanks (IMAGE 22's darker streaks)
    for k in range(16):
        side = rnd.choice((-1, 1))
        along = rnd.uniform(-L / 2 + 0.08, L / 2 - 0.12)
        if rnd.random() < 0.6:
            x, y = side * (W / 2 + 0.002), along - 0.05
            sz = (0.008, rnd.uniform(0.03, 0.07), rnd.uniform(0.06, 0.24))
        else:
            x, y = rnd.uniform(-W / 2 + 0.08, W / 2 - 0.08), -L / 2 - 0.05 - 0.002
            sz = (rnd.uniform(0.03, 0.07), 0.008, rnd.uniform(0.06, 0.22))
        blk(B, sz, (x, y, z0 + H - sz[2] / 2 - 0.05), "bloom_drip", bev=0.003)
    R.add(B, [sp[1], sp[2]], power=2.5)
    # the head block: set into the front, its top a little below the body's
    Hd = Part("bb_head")
    hw, hl, hh = 0.56, 0.36, 0.5
    hc = Vector((0, L / 2 - 0.05 + hl * 0.32, z0 + H - hh / 2 - 0.08))
    blk(Hd, (hw, hl, hh), hc[:], "bloom_face", bev=0.06)
    # the moss crown running onto the head (IMAGE 22: the pelt spills over its top)
    blk(Hd, (hw * 0.95, hl * 0.85, 0.07), (hc.x, hc.y - 0.02, hc.z + hh / 2 + 0.005), "bloom_pelt", bev=0.03)
    # eyes: pale rectangles with a blue inner half, at the head's front corners
    for s in (-1, 1):
        ex = hc.x + s * (hw / 2 - 0.07)
        ey = hc.y + hl / 2 + 0.004
        Hd.box((0.075, 0.012, 0.055), at=(ex + s * 0.02, ey, hc.z - 0.06), mat="ly_eye_pale", bevel=0.004)
        Hd.box((0.04, 0.014, 0.055), at=(ex - s * 0.035, ey + 0.001, hc.z - 0.06), mat="ly_eye_blue", bevel=0.004)
    R.add(Hd, sp[0])
    # tongue: from the mouth under the face, hanging down and a little forward
    mouth = Vector((hc.x - 0.05, hc.y + hl / 2 - 0.02, hc.z - hh / 2 + 0.03))
    tg = R.chain("tongue", [mouth, mouth + Vector((0, 0.05, -0.13)), mouth + Vector((0, 0.08, -0.26)), mouth + Vector((0.01, 0.1, -0.36))], parent=sp[0])
    T = Part("bb_tongue")
    sheet(T, mouth + Vector((-0.07, 0, 0)), mouth + Vector((0.07, 0, 0)), mouth + Vector((-0.06, 0.1, -0.36)), mouth + Vector((0.08, 0.1, -0.36)),
          "bloom_tongue", nu=6, nv=8, thick=0.02, camber=0.02, round_tip=0.4, normal=(0, 1, 0.3))
    R.add(T, tg, power=3.0)
    # legs: short, square, darker (IMAGE 22)
    for i, y in ((1, 0.3), (2, -0.4)):
        for sname, s in (("L", 1), ("R", -1)):
            x = s * (W / 2 - 0.15)
            ch = leg_chain(R, f"leg{sname}{i}_", (x, y, z0 + 0.06), (x, y + 0.01, 0.0), parent=sp[1] if i == 1 else sp[2])
            Lg = Part(f"bb_leg{sname}{i}")
            blk(Lg, (0.24, 0.24, z0 + 0.1), (x, y, (z0 + 0.1) / 2), "bloom_leg", bev=0.03)
            R.add(Lg, ch, power=3.0)
    # three partner flowers: dark red-brown stalks, layered yellow petals, a warm brown centre
    for k, (fx, fy, h) in enumerate(((-0.2, 0.14, 0.31), (0.24, -0.16, 0.28), (-0.04, -0.33, 0.22))):
        base = Vector((fx, fy, z0 + H))
        top = base + Vector((rnd.uniform(-0.03, 0.03), rnd.uniform(-0.03, 0.03), h))
        ch = R.chain(f"flw{'ABC'[k]}", [base, base.lerp(top, 0.5), top], parent=sp[1] if fy > 0 else sp[2])
        F = Part(f"bb_flower{k}")
        tube(F, [base, base.lerp(top, 0.5), top], [(0, 0.03), (1, 0.024)], "ly_stem_red", segs=6)
        for layer, (rr, zz, n, mat) in enumerate(((0.25, 0.0, 8, "ly_petal"), (0.19, 0.018, 8, "ly_petal_light"), (0.12, 0.034, 6, "ly_petal"))):
            for j in range(n):
                a = j * math.tau / n + layer * 0.35
                d = Vector((math.cos(a), math.sin(a), 0))
                sheet(F, top + d * 0.02 + Vector((0, 0, zz)), top + d * 0.02 + Vector((0, 0, zz)) + d.cross(Vector((0, 0, 1))) * 0.02,
                      top + d * rr + Vector((0, 0, zz + 0.02)) - d.cross(Vector((0, 0, 1))) * 0.085, top + d * rr + Vector((0, 0, zz + 0.02)) + d.cross(Vector((0, 0, 1))) * 0.085,
                      mat, nu=3, nv=3, thick=0.004, camber=0.006, round_tip=0.7, normal=(0, 0, 1))
        F.cyl(0.07, 0.035, at=(top + Vector((0, 0, 0.045)))[:], mat="ly_flower_core", segs=12)
        R.add(F, ch, power=3.0)
    # short green blades of the mat standing up between the flowers
    # (in tufts round a shared root, as moss and grass grow, with loose blades between; a few pale seed stems)
    G = Part("bb_grass")
    roots = []
    for k in range(34):
        cx, cy = rnd.uniform(-W / 2 + 0.07, W / 2 - 0.07), rnd.uniform(-L / 2 + 0.02, L / 2 - 0.16)
        roots += [(cx + rnd.gauss(0, 0.012), cy + rnd.gauss(0, 0.012), 1.0) for _ in range(rnd.randint(7, 12))]
    roots += [(rnd.uniform(-W / 2 + 0.06, W / 2 - 0.06), rnd.uniform(-L / 2, L / 2 - 0.15), 0.6) for _ in range(90)]
    for x, y, big in roots:
        b = Vector((x, y - 0.05, z0 + H - 0.008))
        a = rnd.uniform(0, math.tau)
        d = Vector((math.cos(a), math.sin(a), 0))
        tip = b + d * rnd.uniform(0.01, 0.045) + Vector((0, 0, rnd.uniform(0.025, 0.085) * big))
        w = rnd.uniform(0.004, 0.008)
        sheet(G, b - d.cross(Vector((0, 0, 1))) * w, b + d.cross(Vector((0, 0, 1))) * w, tip, tip,
              "ly_moss_blade" if rnd.random() < 0.7 else "ly_moss_blade_dark", nu=1, nv=2, thick=0.0, round_tip=0.0)
    for k in range(12):
        b = Vector((rnd.uniform(-W / 2 + 0.08, W / 2 - 0.08), rnd.uniform(-L / 2, L / 2 - 0.15) - 0.05, z0 + H - 0.008))
        tip = b + Vector((rnd.uniform(-0.03, 0.03), rnd.uniform(-0.03, 0.03), rnd.uniform(0.1, 0.16)))
        sheet(G, b + Vector((-0.002, 0, 0)), b + Vector((0.002, 0, 0)), tip + Vector((-0.004, 0, 0)), tip + Vector((0.004, 0, 0)),
              "ly_plume", nu=1, nv=3, thick=0.0, round_tip=0.6)
    R.add(G, [sp[1], sp[2]], power=2.5)
    arm, ob = R.finish(subdiv=1, looks=BLOOM_LOOK, tex=2048)
    return arm


# ================================================================================================ AZURE BLUB
BLUB_LOOK = {
    "blub_skin": Look("#7ec6f2", belly="#68aee0", counter=0.0, mottle=0.12, mottle_size=0.05, rough=0.22, rough_var=0.08, disp="membrane",
                      amp=0.0012, size=0.02, rim=0.25, seed=401),
    "blub_ear": Look("#9fd8f8", belly="#7cbfe8", mottle=0.15, mottle_size=0.03, rough=0.25, disp="membrane", amp=0.0008, size=0.012, rim=0.3, seed=402),
    "blub_muzzle": Look("#3f6fc8", mottle=0.1, mottle_size=0.02, rough=0.3, disp="pores", amp=0.0004, size=0.004, seed=403),
}


def build_blub():
    """IMAGES 16, 17: a tiny plump sky-blue block of a body on four short square feet; two tall flat squared ears
    standing straight up from the top front; small dark purple rectangular eyes, a darker blue block of a muzzle.
    Its skin is gel-like and faintly translucent (sheen and a lighter rim)."""
    reset()
    R = Rig("blub")
    W, L, H, z0 = 0.42, 0.46, 0.34, 0.1
    zc = z0 + H / 2
    sp = R.chain("sp", [Vector((0, 0.23, zc)), Vector((0, 0.0, zc)), Vector((0, -0.23, zc))])
    B = Part("bl_body")
    blk(B, (W, L, H), (0, 0, zc), "blub_skin", bev=0.05)
    R.add(B, [sp[0], sp[1]], power=2.0)
    # face (on the front, +Y): eyes and the darker block muzzle (IMAGE 16)
    F = Part("bl_face")
    fy = L / 2 + 0.003
    for s in (-1, 1):
        F.box((0.085, 0.012, 0.038), at=(s * 0.1, fy, zc + 0.045), mat="ly_eye_purple", bevel=0.004)
    F.box((0.07, 0.03, 0.035), at=(0, fy + 0.008, zc - 0.035), mat="blub_muzzle", bevel=0.008)
    R.add(F, sp[0])
    # ears: tall flat squared plates with a darker inner stripe (IMAGE 17)
    for sname, s in (("L", 1), ("R", -1)):
        base = Vector((s * 0.095, 0.07, z0 + H - 0.01))
        ch = R.chain(f"ear{sname}", [base, base + Vector((0, 0, 0.11)), base + Vector((0, -0.01, 0.22))], parent=sp[0])
        E = Part(f"bl_ear{sname}")
        blk(E, (0.085, 0.04, 0.23), (base.x, base.y, base.z + 0.11), "blub_ear", bev=0.016)
        E.box((0.035, 0.008, 0.15), at=(base.x, base.y + 0.021, base.z + 0.12), mat="blub_skin", bevel=0.004)
        R.add(E, ch, power=3.0)
    for i, y in ((1, 0.13), (2, -0.13)):
        for sname, s in (("L", 1), ("R", -1)):
            x = s * (W / 2 - 0.075)
            ch = leg_chain(R, f"leg{sname}{i}_", (x, y, z0 + 0.03), (x, y, 0.0), parent=sp[0] if i == 1 else sp[1])
            Lg = Part(f"bl_leg{sname}{i}")
            blk(Lg, (0.095, 0.1, z0 + 0.05), (x, y, (z0 + 0.05) / 2), "blub_skin", bev=0.02)
            R.add(Lg, ch, power=3.0)
    arm, ob = R.finish(subdiv=1, looks=BLUB_LOOK, tex=2048)
    return arm


# ================================================================================================ ANTLERED CHORISTER
CHOR_LOOK = {
    # the mantle and the column of the neck: long overlapping teal fibres, paler tips
    "chor_mantle": Look("#6cc2b4", belly="#4f9e94", mottle=0.35, mottle_size=0.06, spots=0.35, spot_size=0.05, spot_color="#9ee6d8", rough=0.82,
                        disp="wrinkles", amp=0.008, size=0.03, stretch=(1.0, 1.0, 0.18), groove=0.5, rim=0.3, seed=501),
    "chor_body": Look("#4f7b86", belly="#3c626e", mottle=0.3, mottle_size=0.06, spots=0.25, spot_size=0.04, spot_color="#2c4c58", rough=0.75,
                      disp="wrinkles", amp=0.005, size=0.03, stretch=(1.0, 1.0, 0.3), groove=0.4, seed=502),
    "chor_pale": Look("#efe3cf", mottle=0.2, mottle_size=0.03, spots=0.3, spot_size=0.02, spot_color="#b49478", rough=0.6, disp="pores",
                      amp=0.0015, size=0.01, seed=503),
    "chor_antler": Look("#ece2cc", mottle=0.25, mottle_size=0.05, spots=0.2, spot_size=0.03, spot_color="#c8b496", rough=0.55, disp="plates",
                        amp=0.002, size=0.03, seed=504),
}


def build_chorister():
    """IMAGE 18: tall and upright: a long column of a neck and head clad in teal fibres, a small pale face, broad
    off-white antlers branching sideways; a heavy shaggy teal mantle over the shoulders and upper arms; the torso
    below darker blue-grey with a pale diamond on the chest; long simple arms and legs, pale feet streaked dark."""
    reset()
    rnd = random.Random(18)
    R = Rig("chorister")
    sp = R.chain("sp", [Vector((0, 0.02, 2.82)), Vector((0, 0.0, 2.35)), Vector((0, -0.02, 1.85)), Vector((0, -0.02, 1.3)), Vector((0, -0.02, 0.85)), Vector((0, -0.02, 0.62))])
    # head-and-neck column
    N = Part("ch_neck")
    blk(N, (0.4, 0.38, 1.25), (0, 0.02, 2.22), "chor_mantle", bev=0.06)
    R.add(N, [sp[0], sp[1], sp[2]], power=2.0)
    Fc = Part("ch_face")
    Fc.box((0.22, 0.03, 0.17), at=(0, 0.215, 2.6), mat="chor_pale", bevel=0.02)
    for s in (-1, 1):
        Fc.box((0.05, 0.012, 0.012), at=(s * 0.05, 0.232, 2.63), mat="ly_eye_dark", bevel=0.003)
    Fc.box((0.08, 0.012, 0.01), at=(0, 0.232, 2.56), mat="ly_eye_dark", bevel=0.003)
    R.add(Fc, sp[0])
    # antlers: from the head's upper sides, sweeping out and up, tines rising from the beam (the left one taller)
    for sname, s, reach, tall in (("L", 1, 0.62, 0.55), ("R", -1, 0.5, 0.42)):
        root = Vector((s * 0.2, 0.02, 2.66))
        tip = root + Vector((s * reach, 0.0, tall))
        ch = R.chain(f"ant{sname}", [root, root.lerp(tip, 0.5), tip], parent=sp[0])
        A = Part(f"ch_ant{sname}")
        tube(A, [root, root + Vector((s * reach * 0.45, 0, tall * 0.2)), tip], [(0, 0.06), (1, 0.03)], "chor_antler", segs=7)
        for j in range(5):
            t = 0.22 + 0.16 * j
            b = root.lerp(tip, t) + Vector((0, 0, -tall * 0.15 * (1 - t)))
            cone(A, b, b + Vector((s * 0.05, rnd.uniform(-0.03, 0.03), 0.16 + 0.08 * (1 - t))), 0.03, "chor_antler", segs=6)
        R.add(A, ch, power=3.0)
    # the mantle: a heavy block over the shoulders with long fibre cards hanging from its edge
    M = Part("ch_mantle")
    blk(M, (1.12, 0.52, 0.62), (0, -0.02, 1.62), "chor_mantle", bev=0.08)
    for k in range(70):
        a = rnd.uniform(0, math.tau)
        x = math.cos(a) * 0.58
        y = math.sin(a) * 0.28 - 0.02
        z = rnd.uniform(1.3, 1.36)
        L_ = rnd.uniform(0.12, 0.3)
        d = Vector((math.cos(a), math.sin(a) * 0.5, 0)).normalized()
        p0 = Vector((x, y, z))
        sheet(M, p0 - d.cross(Vector((0, 0, 1))) * 0.035, p0 + d.cross(Vector((0, 0, 1))) * 0.035, p0 + d * 0.02 + Vector((0, 0, -L_)) - d.cross(Vector((0, 0, 1))) * 0.02,
              p0 + d * 0.02 + Vector((0, 0, -L_)) + d.cross(Vector((0, 0, 1))) * 0.02, "chor_mantle", nu=2, nv=3, thick=0.006, round_tip=0.5, normal=d)
    R.add(M, [sp[2], sp[3]], power=2.0)
    # torso and its pale chest diamond
    T = Part("ch_torso")
    blk(T, (0.74, 0.44, 0.62), (0, -0.02, 1.05), "chor_body", bev=0.06)
    T.prism([(0, 0.13), (0.06, 0.0), (0, -0.13), (-0.06, 0.0)], 0.02, plane="XZ", M=Matrix.Translation((0, 0.21, 1.08)), mat="chor_pale", bevel=0)
    R.add(T, [sp[3], sp[4]], power=2.0)
    # arms: hanging from the mantle, fibre-clad above, blue-grey below, pale three-fingered ends
    for sname, s in (("L", 1), ("R", -1)):
        sh = Vector((s * 0.62, -0.02, 1.72))
        hand = Vector((s * 0.66, 0.02, 0.62))
        ch = R.chain(f"arm{sname}", [sh, sh.lerp(hand, 0.5) + Vector((0, 0.03, 0)), hand], parent=sp[2])
        Ar = Part(f"ch_arm{sname}")
        blk(Ar, (0.27, 0.3, 0.6), (sh.x, sh.y, 1.38), "chor_mantle", bev=0.05)
        blk(Ar, (0.22, 0.24, 0.55), (hand.x, hand.y, 0.92), "chor_body", bev=0.04)
        for j in range(3):
            Ar.box((0.05, 0.06, 0.12), at=(hand.x + (j - 1) * 0.065, hand.y + 0.02, 0.6), mat="chor_pale", bevel=0.015)
        R.add(Ar, ch, power=2.5)
    # legs: blue-grey, pale feet with dark streaks
    for sname, s in (("L", 1), ("R", -1)):
        hip = Vector((s * 0.2, -0.02, 0.8))
        ch = leg_chain(R, f"leg{sname}1_", hip, (s * 0.2, 0.0, 0.0), parent=sp[4], knee_fwd=0.04)
        Lg = Part(f"ch_leg{sname}")
        blk(Lg, (0.27, 0.3, 0.72), (hip.x, hip.y, 0.42), "chor_body", bev=0.04)
        blk(Lg, (0.3, 0.36, 0.12), (hip.x, 0.02, 0.06), "chor_pale", bev=0.03)
        R.add(Lg, ch, power=2.5)
    arm, ob = R.finish(subdiv=1, looks=CHOR_LOOK, tex=2048)
    return arm


# ================================================================================================ LUMEN MONOLITH
def mono_marks(p, n, mat):
    """IMAGE 19's pale etched linework on the dark stone: square spirals (meanders) and bands, as raised pale lines"""
    if mat != "mono_stone":
        return None
    # unfold onto the face the point is on
    ax = max(range(3), key=lambda i: abs(n[i]))
    u, v = (p.y, p.z) if ax == 0 else (p.x, p.z) if ax == 1 else (p.x, p.y)
    cell = 0.11
    cu, cv = math.floor(u / cell), math.floor(v / cell)
    fu, fv = u / cell - cu, v / cell - cv
    # a square spiral in each cell, turning alternately
    if (cu + cv) % 2:
        fu = 1 - fu
    d = min(fu, fv, 1 - fu, 1 - fv)
    k = 0.0
    for ring in (0.08, 0.24, 0.4):
        k = max(k, 1.0 - min(1.0, abs(d - ring) / 0.035))
    gap = 1.0 if (fv > 0.45 and fu < 0.25) else 0.0
    line = k * (1 - gap)
    # (the pale lines keep the tissue's colour; the stone between them is darkened to a deep charcoal-teal)
    return (0.0012 * line, 0.0 if line > 0.5 else 1.42)


MONO_LOOK = {
    "mono_stone": Look("#a9d6d2", mottle=0.25, mottle_size=0.05, spots=0.3, spot_size=0.03, spot_color="#5e8e8c", rough=0.62, rough_var=0.12,
                       disp="plates", amp=0.0015, size=0.05, groove=0.3, seed=601),
    "mono_collar": Look("#3d5d61", mottle=0.3, mottle_size=0.04, rough=0.5, disp="plates", amp=0.0012, size=0.04, seed=602),
}


def build_monolith():
    """IMAGE 19: a short, dark charcoal-teal stone body carved with pale spiral linework, a collar of layered
    plates with cyan light slits, and riding on it a large translucent mint-cyan glowing cube; below the collar a
    face of small pale blocks and a protruding white nose block; squared stub arms, two short legs."""
    reset()
    R = Rig("monolith")
    sp = R.chain("sp", [Vector((0, 0, 1.02)), Vector((0, 0, 0.62)), Vector((0, 0, 0.25)), Vector((0, 0, 0.12))])
    B = Part("mo_body")
    blk(B, (0.46, 0.42, 0.52), (0, 0, 0.4), "mono_stone", bev=0.03)
    R.add(B, [sp[1], sp[2]], power=2.0)
    C = Part("mo_collar")
    blk(C, (0.66, 0.6, 0.12), (0, 0, 0.69), "mono_collar", bev=0.02)
    blk(C, (0.58, 0.54, 0.06), (0, 0, 0.6), "mono_collar", bev=0.015)
    for s in (-1, 1):
        C.box((0.08, 0.012, 0.022), at=(s * 0.25, 0.302, 0.69), mat="ly_glow", bevel=0.003)
        C.box((0.012, 0.08, 0.022), at=(s * 0.332, 0.18, 0.69), mat="ly_glow", bevel=0.003)
    R.add(C, sp[1])
    # the glowing cube (a silica shell over light-making tissue)
    Q = Part("mo_cube")
    blk(Q, (0.5, 0.5, 0.5), (0, 0, 1.0), "ly_mono_cube", bev=0.025)
    blk(Q, (0.34, 0.34, 0.34), (0, 0, 1.0), "ly_mono_core", bev=0.03)
    R.add(Q, sp[0])
    # the face: pale eye blocks with dark slits, the white nose block
    F = Part("mo_face")
    for s in (-1, 1):
        F.box((0.1, 0.02, 0.05), at=(s * 0.1, 0.215, 0.52), mat="ly_eye_pale", bevel=0.005)
        F.box((0.06, 0.022, 0.014), at=(s * 0.1, 0.222, 0.52), mat="ly_eye_dark", bevel=0.002)
    F.box((0.12, 0.1, 0.09), at=(0, 0.25, 0.44), mat="ly_eye_pale", bevel=0.015)
    F.box((0.04, 0.012, 0.018), at=(0.0, 0.302, 0.42), mat="ly_eye_dark", bevel=0.002)
    R.add(F, sp[1])
    for sname, s in (("L", 1), ("R", -1)):
        sh = Vector((s * 0.25, 0.02, 0.35))
        ch = R.chain(f"arm{sname}", [sh, sh + Vector((s * 0.06, 0.12, -0.02))], parent=sp[2])
        A = Part(f"mo_arm{sname}")
        blk(A, (0.13, 0.22, 0.13), (sh.x + s * 0.06, sh.y + 0.08, sh.z), "mono_collar", bev=0.02)
        R.add(A, ch)
        hip = Vector((s * 0.12, 0, 0.16))
        lc = leg_chain(R, f"leg{sname}1_", hip, (s * 0.12, 0.01, 0.0), parent=sp[2])
        Lg = Part(f"mo_leg{sname}")
        blk(Lg, (0.14, 0.16, 0.18), (hip.x, hip.y, 0.09), "mono_stone", bev=0.02)
        R.add(Lg, lc, power=3.0)
    arm, ob = R.finish(subdiv=1, looks=MONO_LOOK, tex=2048, extra=mono_marks)
    return arm


# ================================================================================================ VEILWALKER
VEIL_LOOK = {
    "veil_body": Look("#2a2238", belly="#3c2c48", mottle=0.3, mottle_size=0.06, spots=0.35, spot_size=0.025, spot_color="#4ad0b0", rough=0.55,
                      disp="pores", amp=0.002, size=0.02, groove=0.3, seed=701),
    "veil_lower": Look("#4a3450", belly="#3a2c44", mottle=0.35, mottle_size=0.04, spots=0.45, spot_size=0.02, spot_color="#3fb39a", rough=0.5,
                       disp="pores", amp=0.0015, size=0.015, seed=702),
}


def build_veilwalker():
    """IMAGE 20: tall, hovering: a dark violet block of a body between two tall square shoulder plates, a narrow
    head with one pale horizontal eye, branched upright antennae tipped in teal, and from the underside long
    vertical semi-translucent turquoise tendrils hanging almost to the ground (one darker and thinner)."""
    reset()
    rnd = random.Random(20)
    R = Rig("veilwalker")
    sp = R.chain("sp", [Vector((0, 0.06, 3.0)), Vector((0, 0.02, 2.55)), Vector((0, 0, 2.0)), Vector((0, 0, 1.72))])
    B = Part("ve_body")
    blk(B, (0.66, 0.46, 0.8), (0, 0, 2.2), "veil_body", bev=0.04)
    blk(B, (0.66, 0.46, 0.12), (0, 0, 1.76), "veil_lower", bev=0.03)
    for s in (-1, 1):
        blk(B, (0.3, 0.52, 0.82), (s * 0.5, -0.02, 2.12), "veil_body", bev=0.035)
        blk(B, (0.3, 0.52, 0.12), (s * 0.5, -0.02, 1.68), "veil_lower", bev=0.025)
    R.add(B, [sp[1], sp[2]], power=2.0)
    Hd = Part("ve_head")
    blk(Hd, (0.3, 0.3, 0.36), (0, 0.06, 2.78), "veil_body", bev=0.03)
    Hd.box((0.16, 0.012, 0.03), at=(0.0, 0.215, 2.8), mat="ly_eye_glow", bevel=0.003)
    R.add(Hd, sp[0])
    # antennae: L-shaped branched prongs rising from the head and the back, teal tips
    for k, (bx, by, bz, ox, h) in enumerate(((-0.1, 0.05, 2.96, -0.12, 0.42), (0.1, 0.05, 2.96, 0.0, 0.55), (0.24, -0.06, 2.62, 0.2, 0.5), (-0.26, -0.08, 2.62, -0.14, 0.32))):
        b = Vector((bx, by, bz))
        knee = b + Vector((ox, 0, 0.06))
        tip = knee + Vector((0, 0, h))
        ch = R.chain(f"ant{k}_", [b, knee, tip], parent=sp[0] if bz > 2.9 else sp[1])
        A = Part(f"ve_ant{k}")
        A.box((abs(ox) + 0.05, 0.05, 0.05), at=((b + knee) / 2)[:], mat="veil_body", bevel=0.01)
        A.box((0.05, 0.05, h), at=(knee + Vector((0, 0, h / 2)))[:], mat="veil_body", bevel=0.01)
        A.box((0.054, 0.054, 0.08), at=(tip - Vector((0, 0, 0.04)))[:], mat="ly_glow", bevel=0.01)
        R.add(A, ch, power=3.0)
    # tendrils: three broad translucent turquoise ribbons and a thin dark one, hanging almost to the ground
    for k, (tx, ty, w, L, mat) in enumerate(((0.12, 0.04, 0.16, 1.55, "ly_tendril"), (0.3, 0.02, 0.14, 1.45, "ly_tendril"), (-0.05, 0.06, 0.13, 1.5, "ly_tendril"),
                                               (-0.48, 0.0, 0.05, 1.7, "veil_lower"))):
        top = Vector((tx, ty, 1.72))
        pts = [top + Vector((0, 0, -L * t)) for t in (0, 0.25, 0.5, 0.75, 1.0)]
        ch = R.chain(f"ten{k}_", pts, parent=sp[2])
        Tn = Part(f"ve_ten{k}")
        sheet(Tn, top + Vector((-w / 2, 0, 0)), top + Vector((w / 2, 0, 0)), pts[-1] + Vector((-w * 0.35, 0, 0)), pts[-1] + Vector((w * 0.35, 0, 0)),
              mat, nu=3, nv=10, thick=0.03 if mat == "ly_tendril" else 0.04, round_tip=0.2, normal=(0, 1, 0))
        R.add(Tn, ch, power=3.0)
    arm, ob = R.finish(subdiv=1, looks=VEIL_LOOK, tex=2048)
    return arm


# ================================================================================================ CERULEAN SLABBER
SLAB_LOOK = {
    "slab_shell": Look("#46c2bf", belly="#3aa5a8", mottle=0.25, mottle_size=0.06, spots=0.35, spot_size=0.07, spot_color="#86d8cf", rough=0.35,
                       rough_var=0.12, disp="plates", amp=0.002, size=0.06, groove=0.3, rim=0.25, seed=801),
    "slab_belly": Look("#52c95c", belly="#3aa84a", mottle=0.3, mottle_size=0.05, spots=0.3, spot_size=0.05, spot_color="#2c8a3e", rough=0.4,
                       disp="wrinkles", amp=0.0015, size=0.02, seed=802),
    "slab_snout": Look("#9fe0e6", belly="#7fd0d8", mottle=0.15, mottle_size=0.03, rough=0.3, disp="pores", amp=0.0006, size=0.006, seed=803),
}


def build_slabber():
    """IMAGE 21: squat and ground-hugging: a large turquoise block of a body over a lime-green underside band; a
    big slanted plate over the forehead; a dark horizontal line of a mouth/eye seam along the side, small dark eyes;
    a protruding pale-blue boxy snout low at the front; small front limbs."""
    reset()
    R = Rig("slabber")
    W, L, H, z0 = 0.78, 0.82, 0.58, 0.05
    zc = z0 + H / 2
    sp = R.chain("sp", [Vector((0, 0.5, zc)), Vector((0, 0.2, zc)), Vector((0, -0.3, zc)), Vector((0, -0.45, zc))])
    B = Part("sl_body")
    blk(B, (W, L, H * 0.66), (0, -0.02, z0 + H * 0.33 + H * 0.34), "slab_shell", bev=0.05)
    blk(B, (W * 0.98, L * 0.98, H * 0.36), (0, -0.02, z0 + H * 0.18), "slab_belly", bev=0.04)
    # dark seam along the side and front (IMAGE 21's black line), small eyes at its front end
    for s in (-1, 1):
        B.box((0.012, L * 0.6, 0.03), at=(s * (W / 2 + 0.004), 0.05, z0 + H * 0.38), mat="ly_eye_dark", bevel=0.004)
    B.box((W * 0.55, 0.012, 0.03), at=(0.08, L / 2 - 0.02 + 0.004, z0 + H * 0.38), mat="ly_eye_dark", bevel=0.004)
    for s in (-1, 1):
        B.box((0.012, 0.05, 0.07), at=(s * (W / 2 + 0.006), L / 2 - 0.14, z0 + H * 0.58), mat="ly_eye_dark", bevel=0.004)
        B.box((0.014, 0.022, 0.04), at=(s * (W / 2 + 0.008), L / 2 - 0.125, z0 + H * 0.6), mat="ly_eye_pale", bevel=0.003)
    R.add(B, [sp[1], sp[2]], power=2.0)
    # the forehead plate: thick, slanted forward and down over the front
    Hd = Part("sl_head")
    blk(Hd, (W * 0.62, 0.5, 0.12), (-W * 0.12, L / 2 - 0.02, z0 + H * 0.78), "slab_shell", bev=0.025, rot=(-34, 0, 0))
    Hd.box((W * 0.3, 0.012, 0.05), at=(-W * 0.12, L / 2 + 0.16, z0 + H * 0.7), mat="slab_snout", bevel=0.01, rot=(-34, 0, 0))
    # the snout: a pale boxy block protruding low at the front
    blk(Hd, (0.24, 0.22, 0.2), (W * 0.22, L / 2 + 0.07, z0 + 0.12), "slab_belly", bev=0.03)
    blk(Hd, (0.24, 0.22, 0.1), (W * 0.22, L / 2 + 0.07, z0 + 0.22), "slab_snout", bev=0.025)
    R.add(Hd, sp[0])
    for i, y in ((1, 0.25), (2, -0.28)):
        for sname, s in (("L", 1), ("R", -1)):
            x = s * (W / 2 - 0.12)
            ch = leg_chain(R, f"leg{sname}{i}_", (x, y, z0 + 0.06), (x, y + 0.02, 0.0), parent=sp[1] if i == 1 else sp[2])
            Lg = Part(f"sl_leg{sname}{i}")
            blk(Lg, (0.14, 0.16, 0.1), (x, y + 0.02, 0.05), "slab_belly", bev=0.02)
            R.add(Lg, ch, power=3.0)
    arm, ob = R.finish(subdiv=1, looks=SLAB_LOOK, tex=2048)
    return arm


BUILD = {
    "bloomback": build_bloomback,
    "blub": build_blub,
    "chorister": build_chorister,
    "monolith": build_monolith,
    "veilwalker": build_veilwalker,
    "slabber": build_slabber,
}

if __name__ == "__main__":
    pv = "--preview" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("-")]
    os.makedirs(OUT, exist_ok=True)
    for name, fn in BUILD.items():
        if only and name not in only:
            continue
        fn()
        if pv:
            review(name)
        export(name)
