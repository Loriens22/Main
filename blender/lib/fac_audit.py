"""Placement audit for interiors built with Fac (set IBE_AUDIT=1 when running an asset script).

Fac records the services and fittings it places (pipes, ducts, cable trays, handrails, stairs, signs, screens) and every
wall with its openings. After Fac.finish() the checks run against the finished meshes and a report is written to
blender/previews/audit_<name>.json; the script then stops before exporting anything.

Checks
  pipe_door    a pipe, duct, tray or handrail crossing a door or wall opening (below its lintel)
  pipe_stair   a pipe, duct or tray passing through a stair's flight or its rails
  pipe_wall    a pipe, duct or tray running inside a wall slab (not just crossing it)
  sign_float   a sign with nothing behind it (corners or centre more than 6 cm from a surface)
  sign_door    a sign overlapping a door or wall opening in its own wall
  sign_buried  a sign whose face is covered by other geometry within 2 cm
  screen_wall  a screen whose face points into a surface less than 30 cm away
  screen_float a screen with nothing behind it within 15 cm (its back is the bare panel)
  overlap      two signs / screens overlapping on the same surface
"""
import json
import math
import os

import bmesh
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

ENABLED = bool(os.environ.get("IBE_AUDIT"))
CURRENT = None   # the log of the Fac being built (pipes drawn straight on a Part are recorded into it too)

if ENABLED:
    import bl as _bl

    _orig_pipe = _bl.Part.pipe

    def _pipe(self, path, r, *a, **k):
        if CURRENT is not None and r >= 0.012:
            M = k.get("M")
            at = k.get("at", (0, 0, 0))
            pts = [Vector(p) for p in path]
            if M is not None:
                pts = [M @ p for p in pts]
            elif tuple(at) != (0, 0, 0):
                pts = [p + Vector(at) for p in pts]
            CURRENT["pipes"].append({"kind": "part_pipe", "pts": [list(p) for p in pts], "r": float(r)})
        return _orig_pipe(self, path, r, *a, **k)

    _bl.Part.pipe = _pipe


def new_log():
    return {"pipes": [], "rails": [], "stairs": [], "signs": [], "screens": [], "walls": []}


def _m(M):
    return [list(r) for r in M]


def log_pipe(log, kind, pts, r):
    if ENABLED:
        log["pipes"].append({"kind": kind, "pts": [list(Vector(p)) for p in pts], "r": float(r)})


def log_box_run(log, kind, a, b, w, h):
    if ENABLED:
        log["pipes"].append({"kind": kind, "pts": [list(Vector(a)), list(Vector(b))], "r": float(max(w, h)) / 2})


def log_rail(log, pts, h):
    if ENABLED:
        # the top rail and the mid rail
        for hh in (h, h * 0.52):
            log["rails"].append({"pts": [[p[0], p[1], p[2] + hh] for p in pts], "r": 0.022})


def log_stairs(log, M, width, rise, steps, run):
    if ENABLED:
        log["stairs"].append({"M": _m(M), "length": run * steps, "width": width, "rise": rise})


def log_sign(log, kind, M, w, h, label=""):
    if ENABLED:
        log["signs" if kind == "sign" else "screens"].append({"M": _m(M), "w": w, "h": h, "label": label})


def log_wall(log, M, L, z0, z1, t, openings):
    if ENABLED:
        log["walls"].append({"M": _m(M), "L": L, "z0": z0, "z1": z1, "t": t, "openings": [list(o) for o in openings]})


# ------------------------------------------------------------------------------------------------------------- checks
def _bvh(objs):
    bm = bmesh.new()
    for ob in objs:
        if ob.type != "MESH" or ob.get("colonly") or ob.get("dynamic"):
            continue
        me = ob.data
        tmp = bmesh.new()
        tmp.from_mesh(me)
        tmp.transform(ob.matrix_world)
        tm = bpy.data.meshes.new("_audit_tmp")
        tmp.to_mesh(tm)
        bm.from_mesh(tm)
        bpy.data.meshes.remove(tm)
        tmp.free()
    bm.verts.ensure_lookup_table()
    tree = BVHTree.FromBMesh(bm)
    return tree, bm


def _openings(log):
    """door / wall openings as oriented boxes: (centre, axes (u, n, z), half sizes)"""
    out = []
    for wl in log["walls"]:
        M = Matrix(wl["M"])
        for (u0, u1, zb, zt) in wl["openings"]:
            c = M @ Vector(((u0 + u1) / 2, wl["t"] / 2, (zb + zt) / 2))
            ax = [(M.to_3x3() @ Vector(v)).normalized() for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
            # a doorway reaches the floor: anything in front of it is in the way; a window is only wrong in its own plane
            door = zb - wl["z0"] < 0.3
            out.append({"c": c, "ax": ax, "he": Vector(((u1 - u0) / 2 - 0.04, wl["t"] / 2 + (0.15 if door else 0.0), (zt - zb) / 2 - 0.04)), "M": M, "wall": wl,
                        "u": (u0, u1), "z": (zb, zt), "door": door})
    return out


def _in_obb(p, box, infl=0.0):
    d = p - box["c"]
    return all(abs(d.dot(a)) <= h + infl for a, h in zip(box["ax"], box["he"]))


def _samples(pts, step=0.05):
    for a, b in zip(pts[:-1], pts[1:]):
        a, b = Vector(a), Vector(b)
        L = (b - a).length
        n = max(1, int(L / step))
        for k in range(n + 1):
            yield a + (b - a) * (k / n)


def run(name, log, objs):
    if not ENABLED:
        return
    tree, bm = _bvh(objs)
    issues = []
    opens = _openings(log)
    walls = []
    for wl in log["walls"]:
        M = Matrix(wl["M"])
        ax = [(M.to_3x3() @ Vector(v)).normalized() for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
        walls.append({"c": M @ Vector((wl["L"] / 2, wl["t"] / 2, (wl["z0"] + wl["z1"]) / 2)), "ax": ax,
                      "he": Vector((wl["L"] / 2, wl["t"] / 2 - 0.02, (wl["z1"] - wl["z0"]) / 2)), "wl": wl})
    stairs = []
    for st in log["stairs"]:
        M = Matrix(st["M"])
        ax = [(M.to_3x3() @ Vector(v)).normalized() for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
        L, w, r = st["length"], st["width"], st["rise"]
        # the flight as a slab under the treads and the rails above them (a sloped box approximated by 4 boxes)
        for k in range(4):
            u0, u1 = L * k / 4, L * (k + 1) / 4
            zc = r * (k + 0.5) / 4
            stairs.append({"c": M @ Vector(((u0 + u1) / 2, 0, zc + 0.5)), "ax": ax, "he": Vector(((u1 - u0) / 2, w / 2 + 0.03, 0.62 + r / 8)), "st": st})
    # pipes, ducts, trays, rails (a pipe drawn by a helper is logged twice: once by the helper, once by Part.pipe)
    key = lambda it: tuple(tuple(round(v, 2) for v in p) for p in it["pts"])
    known = {key(it) for it in log["pipes"] if it["kind"] != "part_pipe"} | {key(it) for it in log["rails"]}
    log["pipes"] = [it for it in log["pipes"] if it["kind"] != "part_pipe" or key(it) not in known]
    for kind, items in (("pipe", log["pipes"]), ("rail", log["rails"])):
        for it in items:
            r = it["r"]
            hit_door = hit_stair = None
            inside = 0
            run_len = 0.0
            pts = [Vector(p) for p in it["pts"]]
            for p in _samples(pts):
                if hit_door is None:
                    for ob in opens:
                        if _in_obb(p, ob, r):
                            hit_door = ob
                            break
                if kind == "pipe" and hit_stair is None and r >= 0.035:
                    for sb in stairs:
                        if _in_obb(p, sb, r * 0.5):
                            hit_stair = sb
                            break
                if kind == "pipe":
                    if any(_in_obb(p, wb, -max(0.0, r - 0.01)) and not any(_in_obb(p, ob) for ob in opens) for wb in walls):
                        inside += 1
                    else:
                        run_len = max(run_len, inside * 0.05)
                        inside = 0
            run_len = max(run_len, inside * 0.05)
            mid = pts[len(pts) // 2]
            if hit_door:
                issues.append({"type": "pipe_door", "what": it.get("kind", "rail"), "at": [round(v, 2) for v in hit_door["c"]], "pts": [[round(v, 2) for v in p] for p in pts]})
            if hit_stair:
                issues.append({"type": "pipe_stair", "what": it.get("kind", "rail"), "at": [round(v, 2) for v in hit_stair["c"]], "pts": [[round(v, 2) for v in p] for p in pts]})
            if run_len > 0.4:
                issues.append({"type": "pipe_wall", "what": it.get("kind"), "len": round(run_len, 2), "at": [round(v, 2) for v in mid], "pts": [[round(v, 2) for v in p] for p in pts]})
    # signs and screens
    def plate(entry, kind):
        M = Matrix(entry["M"])
        w, h = entry["w"], entry["h"]
        R3 = M.to_3x3()
        out = (R3 @ Vector((0, -1, 0))).normalized()   # toward the reader
        right = (R3 @ Vector((1, 0, 0))).normalized()
        up = (R3 @ Vector((0, 0, 1))).normalized()
        c = M @ Vector((0, 0, 0))
        return c, out, right, up, w, h
    placed = []
    for kind, items in (("sign", log["signs"]), ("screen", log["screens"])):
        for e in items:
            c, out, right, up, w, h = plate(e, kind)
            back_gap = 0.06 if kind == "sign" else 0.15
            depth = 0.0 if kind == "sign" else 0.045
            pts = [c] + [c + right * sx * w * 0.45 + up * sy * h * 0.45 for sx in (-1, 1) for sy in (-1, 1)]
            misses = 0
            for p in pts:
                o = p + out * 0.03
                hit = tree.ray_cast(o, -out, 0.03 + depth + back_gap + 0.02)
                # the plate itself is in the tree: skip hits on it (within its thickness)
                if hit[0] is not None and (hit[0] - o).length < 0.03 + depth + 0.013:
                    o2 = hit[0] - out * 0.002
                    hit = tree.ray_cast(o2, -out, back_gap + 0.02)
                if hit[0] is None:
                    misses += 1
            rec = {"label": e.get("label", ""), "at": [round(v, 2) for v in c], "out": [round(v, 2) for v in out], "w": w, "h": h}
            if misses >= 2:
                issues.append({"type": f"{kind}_float", "misses": misses, **rec})
            # facing: the first surface in front of the face
            o = c + out * (0.02 if kind == "sign" else 0.012)
            hit = tree.ray_cast(o, out, 0.3)
            if hit[0] is not None:
                d = (hit[0] - o).length
                if kind == "screen" or d < 0.02:
                    issues.append({"type": "screen_wall" if kind == "screen" else "sign_buried", "dist": round(d, 3), **rec})
            # over an opening in the same wall
            if kind == "sign":
                for ob in [o for o in opens if o["door"]]:
                    rel = c - ob["c"]
                    if abs(rel.dot(ob["ax"][1])) < ob["he"][1] + 0.1 and abs(rel.dot(ob["ax"][0])) < ob["he"][0] + w / 2 - 0.02 and abs(rel.dot(ob["ax"][2])) < ob["he"][2] + h / 2 - 0.02:
                        issues.append({"type": "sign_door", **rec})
                        break
            placed.append((kind, c, out, right, up, w, h, rec))
    for i in range(len(placed)):
        for j in range(i + 1, len(placed)):
            ki, ci, oi, ri, ui, wi, hi, reci = placed[i]
            kj, cj, oj, rj, uj, wj, hj, recj = placed[j]
            if oi.dot(oj) < 0.95:
                continue
            d = cj - ci
            if abs(d.dot(oi)) > 0.05:
                continue
            if abs(d.dot(ri)) < (wi + wj) / 2 - 0.01 and abs(d.dot(ui)) < (hi + hj) / 2 - 0.01:
                issues.append({"type": "overlap", "a": reci, "b": recj})
    bm.free()
    counts = {}
    for it in issues:
        counts[it["type"]] = counts.get(it["type"], 0) + 1
    report = {"name": name, "counts": counts, "logged": {k: len(v) for k, v in log.items()}, "issues": issues}
    if os.environ.get("IBE_AUDIT") == "2":
        report["log"] = log
    root = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "previews"))
    os.makedirs(root, exist_ok=True)
    path = os.path.join(root, f"audit_{name}.json")
    with open(path, "w") as f:
        json.dump(report, f, indent=1)
    print(f"AUDIT {name}: {counts} -> {path}")
    os._exit(0)
