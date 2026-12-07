"""The HALCYON's warp field made visible (Part 11): the geometry of the bubble and of the space-time around it, built
here and animated in the engine by blending the shape keys (glTF morph targets) with the field's state.

Two files, both in the ship's frame (+Y bow, +Z dorsal, +X starboard; origin on the axis between the rings):

  warp_field.glb
    * `wf_shell` - the bubble wall: a spheroid round the ship (semi-axes 150 x 170 x 125 m, poles on the travel axis)
      with its shape keys:
        - `seed`   the field as it first forms: a membrane across each ring's aperture and a sheath between the rings
                   (the shell inflates from this into the bubble at engagement and collapses back into it at exit),
        - `cruise` the bubble under way: blunted ahead (space contracted in the forward wall) and drawn out behind
                   (expanded in the aft wall),
        - `ripple_s`, `ripple_c` a standing wave of 6 crests along the wall, sine and cosine parts (blended
                   cos/sin in time they make the travelling waves that run over the wall while it settles);
  warp_fabric.glb
    * `wf_fabric` - a sheet of space-time under the ship (2 x 2 km, 140 m below the axis, clear of the shell), the classic picture of the
      Alcubierre metric: its rest grid is the flat space, its shape keys
        - `warp`   the York time of the bubble: the sheet sinks ahead (contraction) and rises behind (expansion), and
                   space outside the bubble is carried aft relative to the inside, so the grid lines crowd in the
                   forward wall and thin out through the aft wall,
        - `sag`    the field charging: a dip under each ring,
        - `wave_s`, `wave_c` an outward ring wave (sine and cosine parts) for the ringing at engagement and the
                   gravitational burst at exit.
      Its UVs are the rest position in hectometres, so the engine's grid lines are drawn in the sheet's own
      coordinates and are carried with every deformation. (Positions only: no normals are needed.)

The Alcubierre shape function f(r) = [tanh(s(r + R)) - tanh(s(r - R))] / (2 tanh(sR)) and the York time
theta = v (x/r) df/dr (Alcubierre 1994) give the sheet's warp key; the scale of the picture is artistic.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from bl import *  # noqa: E402,F403
from mathutils import Vector  # noqa: E402

# the bubble (Blender frame)
AX, AY, AZ = 150.0, 170.0, 125.0     # semi-axes: starboard, forward, dorsal
CY = 4.0                              # centre on the axis
# the field rings (warpship.py): their planes along the axis and the radius of the tube centre
Y_RF, Y_RA = 30.0, -45.0
R_RING = 55.0
NLAT, NLON = 96, 128

# the sheet
FAB_Z = -140.0
FAB_HALF = 1000.0
NF = 150
R_B, SIG = 190.0, 0.014               # Alcubierre bubble radius (m) and wall steepness (1/m): just outside the shell
# (a soft wall: at 0.035 the York-time ridge was ~30 m wide for an 85 m rise and the grid lines crossing it read as
# spikes from the chase camera)
H_WARP = 70.0                         # the sheet's largest excursion (m: the rise stays clear of the shell)
B_SHIFT = 38.0                        # space outside carried aft by (m)


def f_shape(r):
    return (math.tanh(SIG * (r + R_B)) - math.tanh(SIG * (r - R_B))) / (2 * math.tanh(SIG * R_B))


def df_shape(r):
    s = lambda u: 1.0 / math.cosh(u) ** 2  # noqa: E731
    return SIG * (s(SIG * (r + R_B)) - s(SIG * (r - R_B))) / (2 * math.tanh(SIG * R_B))


def smooth(e0, e1, x):
    t = max(0.0, min(1.0, (x - e0) / (e1 - e0)))
    return t * t * (3 - 2 * t)


# ----------------------------------------------------------------------------- the bubble wall
def shell():
    """UV spheroid with the poles on the travel axis (vertex rows run bow -> stern)."""
    verts, keys = [], {"seed": [], "cruise": [], "ripple_s": [], "ripple_c": []}
    # the seed spool: front membrane (radius 0 -> R_RING in the forward ring's plane), sheath, aft membrane
    L_SHEATH = Y_RF - Y_RA
    tot = 2 * R_RING + L_SHEATH
    pa, pb = math.pi * R_RING / tot, math.pi * (R_RING + L_SHEATH) / tot
    for i in range(NLAT + 1):
        phi = math.pi * i / NLAT
        for j in range(NLON):
            lam = 2 * math.pi * j / NLON
            c, s = math.cos(lam), math.sin(lam)
            sp = math.sin(phi)
            p = Vector((AX * sp * c, CY + AY * math.cos(phi), AZ * sp * s))
            verts.append(p)
            # seed
            if phi <= pa:
                r, y = R_RING * phi / pa, Y_RF
            elif phi <= pb:
                r, y = R_RING, Y_RF - L_SHEATH * (phi - pa) / (pb - pa)
            else:
                r, y = R_RING * (math.pi - phi) / (math.pi - pb), Y_RA
            # (the membranes bow a little, like films across the rings)
            if phi <= pa:
                y += 6.0 * (1 - (r / R_RING) ** 2)
            elif phi > pb:
                y -= 6.0 * (1 - (r / R_RING) ** 2)
            keys["seed"].append(Vector((r * c, y, r * s)))
            # cruise: the forward half pulled in, the aft half drawn out, the waist a little slimmer
            cphi = math.cos(phi)
            ay = AY * (0.86 if cphi > 0 else 1.2)
            waist = 1.0 - 0.06 * math.exp(-((phi - math.pi * 0.55) / 0.5) ** 2)
            keys["cruise"].append(Vector((AX * waist * sp * c, CY + ay * cphi, AZ * waist * sp * s)))
            # ripples along the wall (normal of the spheroid), vanishing at the poles
            n = Vector((p.x / AX ** 2, (p.y - CY) / AY ** 2, p.z / AZ ** 2)).normalized()
            amp = 7.0 * sp
            keys["ripple_s"].append(p + n * amp * math.sin(6 * phi))
            keys["ripple_c"].append(p + n * amp * math.cos(6 * phi))
    faces = []
    for i in range(NLAT):
        for j in range(NLON):
            a, b = i * NLON + j, i * NLON + (j + 1) % NLON
            faces.append((a, a + NLON, b + NLON, b))
    me = bpy.data.meshes.new("wf_shell")
    me.from_pydata([tuple(v) for v in verts], [], faces)
    uvl = me.uv_layers.new(name="UVMap")
    for p in me.polygons:
        for li in p.loop_indices:
            vi = me.loops[li].vertex_index
            i, j = divmod(vi, NLON)
            # u round the axis (seam-free value is computed in the engine), v bow 0 -> stern 1
            uvl.data[li].uv = (j / NLON, i / NLAT)
    for p in me.polygons:
        p.use_smooth = True
    ob = bpy.data.objects.new("wf_shell", me)
    me.materials.append(mat("warp_glow"))      # (a name the engine knows; its own shaders replace it)
    link(ob)
    ob.shape_key_add(name="Basis")
    for name, pts in keys.items():
        sk = ob.shape_key_add(name=name)
        sk.slider_min = -1.0
        sk.slider_max = 2.0
        for k, v in enumerate(pts):
            sk.data[k].co = v
    props(ob, part="shell", dynamic=1, shadow=0, col=0)
    return ob


# ----------------------------------------------------------------------------- the space-time sheet
def fabric():
    """A square sheet, finer near the ship (the deformation lives there), coarser toward its fading edges."""
    def warp_u(u):           # -1..1 -> metres, slope 0.35 at the centre
        return FAB_HALF * u * (0.35 + 0.65 * u * u)
    xs = [warp_u(-1 + 2 * k / NF) for k in range(NF + 1)]
    verts, keys = [], {"warp": [], "sag": [], "wave_s": [], "wave_c": []}
    dmax = max(abs(df_shape(r)) for r in [k * 1.0 for k in range(1, 600)])
    kw = 2 * math.pi / 150.0
    for yv in xs:
        for xv in xs:
            p = Vector((xv, CY + yv, FAB_Z))
            verts.append(p)
            xsft, rho = yv, xv                    # along the travel axis (ahead +), across it
            r = max(1e-3, math.hypot(xsft, rho))
            th = (xsft / r) * df_shape(r) / dmax  # York time, normalised: -1 ahead .. +1 behind
            dz = H_WARP * th
            dy = -B_SHIFT * (1 - f_shape(r))
            keys["warp"].append(p + Vector((0, dy, dz)))
            sag = 0.0
            for yr in (Y_RF, Y_RA):
                sag -= 40.0 * math.exp(-(((CY + yv) - yr) ** 2 + xv ** 2) / 100.0 ** 2)
            keys["sag"].append(p + Vector((0, 0, sag)))
            env = smooth(40.0, 220.0, r) * math.exp(-r / 700.0)
            keys["wave_s"].append(p + Vector((0, 0, 34.0 * env * math.sin(kw * r))))
            keys["wave_c"].append(p + Vector((0, 0, 34.0 * env * math.cos(kw * r))))
    n = NF + 1
    faces = []
    for a in range(NF):
        for b in range(NF):
            i = a * n + b
            faces.append((i, i + 1, i + n + 1, i + n))
    me = bpy.data.meshes.new("wf_fabric")
    me.from_pydata([tuple(v) for v in verts], [], faces)
    uvl = me.uv_layers.new(name="UVMap")
    for p in me.polygons:
        for li in p.loop_indices:
            v = verts[me.loops[li].vertex_index]
            # hectometres: x across, y along the axis (relative to the bubble centre)
            uvl.data[li].uv = (v.x / 100.0, (v.y - CY) / 100.0)
    ob = bpy.data.objects.new("wf_fabric", me)
    me.materials.append(mat("warp_glow"))
    link(ob)
    ob.shape_key_add(name="Basis")
    for name, pts in keys.items():
        sk = ob.shape_key_add(name=name)
        sk.slider_min = -1.0
        sk.slider_max = 2.0
        for k, v in enumerate(pts):
            sk.data[k].co = v
    props(ob, part="fabric", dynamic=1, shadow=0, col=0)
    return ob


def export(name, obj, normals):
    for o in bpy.context.scene.objects:
        o.select_set(o is obj)
    path = os.path.join(MODELS, name + ".glb")
    bpy.ops.export_scene.gltf(
        filepath=path, export_format="GLB", use_selection=True, export_apply=False, export_extras=True,
        export_yup=True, export_texcoords=True, export_normals=normals, export_tangents=False,
        export_materials="EXPORT", export_image_format="NONE", export_cameras=False, export_lights=False, export_animations=False,
        export_skins=False, export_morph=True, export_morph_normal=normals, export_vertex_color="NONE",
    )
    print(f"  exported {path}  ({os.path.getsize(path) / 1e6:.2f} MB)")


def previews():
    """Cycles stills of the keys (an emissive wire look) to check the shapes (the ship built first, for scale)."""
    sh, fb = bpy.data.objects["wf_shell"], bpy.data.objects["wf_fabric"]
    m = bpy.data.materials.new("wf_prev")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    wire = nt.nodes.new("ShaderNodeWireframe")
    wire.inputs[0].default_value = 0.6
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = (0.35, 0.7, 1.0, 1)
    em.inputs[1].default_value = 6.0
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(wire.outputs[0], mix.inputs[0])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    for o in (sh, fb):
        o.data.materials.append(m)
    kb_s, kb_f = sh.data.shape_keys.key_blocks, fb.data.shape_keys.key_blocks
    for tag, s_vals, f_vals in (("rest", {}, {}), ("seed", {"seed": 1.0}, {"sag": 1.0}),
                                ("cruise", {"cruise": 1.0}, {"warp": 1.0}), ("ring", {"ripple_s": 1.0}, {"warp": 1.0, "wave_s": 1.0})):
        for kb in list(kb_s)[1:]:
            kb.value = s_vals.get(kb.name, 0.0)
        for kb in list(kb_f)[1:]:
            kb.value = f_vals.get(kb.name, 0.0)
        preview(f"warp_field_{tag}", (520.0, -620.0, 300.0), (0.0, 0.0, -40.0), res=(1400, 900), lens=30, samples=16,
                sun=1.5, sky=(0.0, 0.0, 0.0), sky_strength=0.0)


if __name__ == "__main__":
    if "--preview" in sys.argv:
        import warpship
        warpship.build()        # (resets the scene)
        shell()
        fabric()
        previews()
        sys.exit(0)
    reset()
    s = shell()
    f = fabric()
    export("warp_field", s, True)
    export("warp_fabric", f, False)
