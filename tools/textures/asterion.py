"""Surface, cloud and ring maps for the four worlds of the Asterion binary system (game fiction, Part 2).

Reference images (Part 2 numbering): IMAGE 09 Lyravia from orbit (pastel cyan / teal / mint / lilac / magenta
bands painted in fine marbled flow lines, a polygonal polar vortex of concentric rings, slender pink-violet
ringlets); IMAGE 23 Cindervale (a deep navy world, dark blue shapes under whitish haze, an icy pale-blue limb);
IMAGE 25 Verdantis (turquoise and teal, mottled blue-green land, crinkled pale cloud swirls, a green upper
atmosphere); Nivalith has no reference: an original violet-white glacial silica world (indigo terrain, white salt
plains, black glass canyons, dusty storm belts, no rings).

The colours are what an eye adapted to red-dwarf light would see: the starlight is warm, so the maps lean a little
toward blue to keep the references' pastels after lighting (see Worlds.ts, ASTERION_TINT).

Outputs (public/assets/textures):
  planet_<id>_albedo.webp   RGBA: surface colour, A = glossiness (wet flats, brines, ice, lakes)
  planet_<id>_normal.webp   tangent-space relief (x east, y north)
  planet_<id>_clouds.webp   RGBA cloud / haze deck, A = cover (2048 px; Lyravia also _hi at 4096 for close views)
  ring_lyravia.webp         radial ring profile: RGB particle colour, A optical depth / 4
  planet_<id>_preview.png   (blender/previews) an orthographic look at the globe for checking against the refs
Usage: python3 tools/textures/asterion.py [lyravia cindervale verdantis nivalith rings preview]
"""
import math
import os
import sys
import time

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from earth import fbm3, smoothstep  # noqa: E402
from planets import Grid, normal_from_height, palette, save_normal, soften, OUT  # noqa: E402


def save_rgba(name, a, q=88):
    # exact: keep the colour under transparent texels (lossy WebP otherwise discards it, and the gloss / cover alpha
    # is zero over most of these maps)
    Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8), "RGBA").save(os.path.join(OUT, name), quality=q, method=6, exact=True)

PREV = os.path.join(os.path.dirname(__file__), "..", "..", "blender", "previews")
RNG = np.random.RandomState

# landing sites and named regions (lon east, lat), shared with src/space/Asterion.ts
SITES = {
    "lyravia": [(38.0, 14.0), (47.0, 9.0), (25.0, 22.0)],
    "cindervale": [(-62.0, -8.0), (-52.0, -14.0)],
    "verdantis": [(118.0, 6.0), (126.0, 12.0)],
    "nivalith": [(-150.0, 38.0), (-140.0, 64.0)],
}


def _down(self, a, w):
    h = w // 2
    if a.ndim == 2:
        return np.asarray(Image.fromarray(a.astype(np.float32), "F").resize((w, h), Image.LANCZOS), dtype=np.float32)
    return np.stack([_down(self, a[..., i], w) for i in range(a.shape[-1])], -1)


Grid.downsample = _down


def wrapd(a):
    return (a + 180.0) % 360.0 - 180.0


def zonal(la, stops):
    """Colour of a zonal profile: stops [(lat, (r, g, b)), ...] from south to north, linear between them."""
    ls = np.array([s[0] for s in stops], np.float32)
    out = np.zeros(la.shape + (3,), np.float32)
    for c in range(3):
        out[..., c] = np.interp(la, ls, np.array([s[1][c] for s in stops], np.float32))
    return out


def mix(a, b, t):
    t = np.asarray(t, np.float32)
    if t.ndim == a.ndim - 1:
        t = t[..., None]
    return a * (1 - t) + b * t


def clearing(g, sites, r, soft=0.6):
    m = np.zeros((g.H, g.W), np.float32)
    for lo, la in sites:
        m = np.maximum(m, smoothstep(r * (1 + soft), r * (1 - soft), g.ang(lo, la)))
    return m


def vortex(g, lat_sign, rings, sides, twist, rot, scale=1.0, wobble=1.0):
    """A polygonal polar vortex: concentric rings (radius in deg from the pole, colour) of a `sides`-gon whose
    corners rotate with radius (a spiral twist). Returns (colour, weight)."""
    lat = g.lat * lat_sign
    rr0 = (90.0 - lat) * scale
    phi = np.radians(g.lon) + rot + twist * rr0
    seg = 2 * np.pi / sides
    poly = rr0 * np.cos(seg / 2) / np.cos(((phi % seg) - seg / 2))
    # wobble the outline (the reference's rings are hand-drawn, slightly jagged)
    wob = (fbm3(g.X * 3, g.Y * 3, g.Z * 3, 2.6, 3, seed=11.0 + lat_sign) - 0.5) * 2.2 * wobble
    rr = poly + wob * smoothstep(0, 4, rr0)
    col = np.zeros((g.H, g.W, 3), np.float32)
    w = np.zeros((g.H, g.W), np.float32)
    prev = 0.0
    for r1, c in rings:
        m = smoothstep(r1 + 0.35, r1 - 0.35, rr) * (smoothstep(prev - 0.35, prev + 0.35, rr) if prev > 0 else 1)
        col += np.array(c, np.float32) * m[..., None]
        w += m
        prev = r1
    return col, np.clip(w, 0, 1), rr


# ============================================================================================ Lyravia
def lyravia():
    W = int(os.environ.get("LYR_W", "4096"))
    g = Grid(W)
    lat, lon = g.lat, g.lon
    X, Y, Z = g.X, g.Y, g.Z
    t0 = time.time()
    # --- flow: large meanders, eddies stretched along the bands, and the fine marbled flow lines
    big = fbm3(X, Y, Z * 1.4, 1.1, 4, seed=301.0) - 0.5
    ed = fbm3(X + big * 1.2, Y - big * 1.2, Z * 4.0, 2.2, 5, gain=0.58, seed=302.0) - 0.5
    la = lat + big * 15.0 + ed * 9.0
    # the marbling: flow lines combed along the bands and dragged by the eddies (sampled on a sphere squashed
    # along the pole, so features stretch east-west), strongest where two bands meet
    fine = fbm3(X * 1.1 + ed * 2.6, Y * 1.1 - ed * 2.6, Z * 34.0 + big * 6.0, 1.5, 5, gain=0.64, seed=303.0) - 0.5
    hair = fbm3(X * 1.6 + ed * 3.0, Y * 1.6 - ed * 3.0, Z * 120.0 + big * 9.0, 1.3, 4, gain=0.62, seed=304.0) - 0.5
    la2 = la + fine * 6.0 + hair * 2.4
    print(f"    flow {time.time() - t0:.1f}s", flush=True)
    # --- zonal palette (IMAGE 09, north pole = the great vortex): lilac-white zones, mint and lime bands, a narrow
    #     maroon band, teal and deep green-teal belts, pastel blue and lavender in the south
    stops = [
        (-90, (0.74, 0.86, 0.80)), (-80, (0.70, 0.84, 0.80)), (-74, (0.16, 0.44, 0.40)), (-69, (0.62, 0.86, 0.74)),
        (-62, (0.10, 0.36, 0.30)), (-55, (0.36, 0.80, 0.82)), (-47, (0.74, 0.70, 0.96)), (-40, (0.66, 0.62, 0.92)),
        (-34, (0.08, 0.40, 0.40)), (-27, (0.12, 0.46, 0.46)), (-22, (0.58, 0.74, 1.00)), (-15, (0.52, 0.70, 0.98)),
        (-10, (0.18, 0.60, 0.60)), (-4, (0.30, 0.68, 0.66)), (1, (0.84, 0.80, 1.00)), (6, (0.88, 0.86, 1.00)),
        (10, (0.56, 0.90, 0.74)), (16, (0.50, 0.86, 0.70)), (21, (0.90, 0.90, 1.00)), (28, (0.84, 0.86, 0.99)),
        (33, (0.72, 0.96, 0.64)), (39, (0.66, 0.94, 0.58)), (43, (0.44, 0.22, 0.38)), (45.5, (0.50, 0.26, 0.42)),
        (48, (0.70, 0.92, 0.80)), (53, (0.82, 0.80, 1.00)), (58, (0.90, 0.88, 1.00)), (63, (0.86, 0.82, 1.00)),
        (67, (0.66, 0.90, 0.82)), (71, (0.06, 0.32, 0.32)), (90, (0.06, 0.32, 0.32)),
    ]
    col = zonal(la2, stops)
    # soft magenta and pink washes inside the pale zones (IMAGE 09's rose tints)
    pinkz = smoothstep(0.6, 0.78, fbm3(X * 1.5, Y * 1.5, Z * 9.0 + ed * 2, 2.0, 4, seed=305.0)) * smoothstep(0.82, 0.9, col.mean(-1))
    col = mix(col, np.array([0.92, 0.74, 0.94], np.float32), pinkz * 0.35)
    # flow-line shading: thin darker and lighter streaks along the flow
    col *= (1.0 + hair * 0.42 + fine * 0.22)[..., None]
    print(f"    bands {time.time() - t0:.1f}s", flush=True)
    # --- the great north polar vortex: an octagon of concentric rings, lime centre, dark green and deep teal rings
    vc, vw, vr = vortex(g, 1, [(3.2, (0.84, 0.95, 0.62)), (4.6, (0.70, 0.92, 0.48)), (5.6, (0.90, 0.97, 0.66)), (7.4, (0.12, 0.42, 0.24)),
                               (9.6, (0.70, 0.93, 0.50)), (10.8, (0.86, 0.96, 0.62)), (12.0, (0.40, 0.72, 0.42)), (16.4, (0.05, 0.30, 0.28)),
                               (18.0, (0.22, 0.56, 0.48)), (19.6, (0.58, 0.86, 0.74))],
                        8, 0.028, 0.4, wobble=0.7)
    vring = np.sin(vr * 9.0 + hair * 5.0) * 0.5 + 0.5
    vc *= (0.88 + 0.2 * vring)[..., None]
    col = mix(col, vc, vw)
    # --- a smaller southern vortex (hexagonal, paler)
    sc, sw, sr = vortex(g, -1, [(2.0, (0.80, 0.92, 0.86)), (3.4, (0.30, 0.60, 0.56)), (5.0, (0.78, 0.86, 0.96)), (6.6, (0.20, 0.50, 0.50)),
                               (8.0, (0.66, 0.84, 0.80))], 6, -0.05, 1.1, wobble=0.6)
    col = mix(col, sc, sw * 0.85)
    # --- storms: a few soft, elongated pale ovals dragged along the band edges
    rs = RNG(306)
    for _ in range(9):
        lo0 = rs.uniform(-180, 180)
        la0 = rs.choice([-31.0, -18.0, -7.0, 18.5, 30.0, 47.0, 61.0])
        a, b = rs.uniform(3.0, 7.0), rs.uniform(1.0, 2.0)
        dl = wrapd(lon - lo0) * np.cos(np.radians(la0))
        e = np.sqrt((dl / a) ** 2 + ((la2 - la0) / b) ** 2)
        core = smoothstep(1.1, 0.3, e) * (0.75 + 0.5 * (hair + 0.5))
        col = mix(col, np.array([0.93, 0.95, 1.0], np.float32), np.clip(core, 0, 1) * 0.6)
    col = np.clip(col, 0, 1)
    # --- cover: a thick, high deck (the photochemical haze); thinner in streaks, and a broad clear window over the
    #     landing country (IMAGES 10-14 need the surface)
    cover = 0.95 - 0.12 * smoothstep(0.1, 0.35, hair + fine * 0.5)
    # the window: the deck thins to a veil over the landing country (the haze breaks up in streaks, not a hole)
    win = clearing(g, SITES["lyravia"], 8.0, 0.8) * (0.75 + 0.5 * (fine + 0.5))
    cover = cover * (1 - 0.55 * np.clip(win, 0, 1))
    deck = np.concatenate([col, np.clip(cover, 0, 1)[..., None]], -1)
    save_rgba("planet_lyravia_clouds_hi.webp", deck)
    save_rgba("planet_lyravia_clouds.webp", g.downsample(deck, 2048) if W > 2048 else deck)
    print(f"    clouds {time.time() - t0:.1f}s", flush=True)
    # --- the surface under the deck (IMAGES 10-14): seas and rainbow shallows, pink meadows, teal and red forests,
    #     pale uplands with floating-island country
    g2 = Grid(2048)
    cont = g2.fbm(1.6, 7, 311.0, gain=0.55, warp=0.5)
    h = (cont - 0.48) * 7.0 + (g2.fbm(6.0, 5, 312.0, ridged=True) - 0.4) * 1.6 * smoothstep(0.5, 0.6, cont)
    land = smoothstep(0.47, 0.5, cont)
    veg = g2.fbm(5.0, 5, 313.0, warp=0.6)
    alb = palette(smoothstep(0.3, 0.72, veg), [(0, (0.12, 0.46, 0.44)), (0.35, (0.20, 0.56, 0.52)), (0.5, (0.86, 0.44, 0.66)),
                                              (0.75, (0.92, 0.52, 0.72)), (1, (0.58, 0.14, 0.22))])
    up = smoothstep(0.62, 0.72, cont)
    alb = mix(alb, np.array([0.90, 0.88, 0.94], np.float32), up * 0.7)
    sea = palette(smoothstep(0.30, 0.47, cont), [(0, (0.04, 0.20, 0.32)), (0.7, (0.08, 0.40, 0.48)), (1, (0.20, 0.72, 0.74))])
    alb = mix(sea, alb, land)
    gloss = (1 - land) * 0.9 + land * smoothstep(0.66, 0.74, g2.fbm(9.0, 3, 314.0)) * 0.6
    save_rgba("planet_lyravia_albedo.webp", np.concatenate([np.clip(alb, 0, 1), np.clip(gloss, 0, 1)[..., None]], -1))
    save_normal("planet_lyravia_normal.webp", normal_from_height(g2, soften(h * land + (1 - land) * -0.5), 1.4))
    print(f"    surface {time.time() - t0:.1f}s", flush=True)


def lyravia_rings():
    """Slender ringlets 1.55-2.10 planetary radii (IMAGE 09: pink-violet threads) over a faint dusty sheet, so the ring
    reads as an arch across the sky from the surface. Ice-and-silicate particles; colour from photochemical
    tholin-like coatings (fiction)."""
    N = 2048
    r = 1.55 + (np.arange(N) + 0.5) / N * (2.10 - 1.55)
    tau = 0.0012 + 0.0035 * np.exp(-((r - 1.76) / 0.09) ** 2)
    col = np.zeros((N, 3), np.float32)
    col[:] = (0.80, 0.62, 0.86)
    lets = [(1.640, 0.0035, 0.30, (0.66, 0.50, 0.92)), (1.668, 0.0020, 0.45, (0.74, 0.54, 0.94)), (1.700, 0.0060, 0.55, (0.86, 0.56, 0.88)),
            (1.728, 0.0022, 0.35, (0.94, 0.60, 0.78)), (1.772, 0.0045, 0.40, (0.96, 0.62, 0.70)), (1.800, 0.0080, 0.65, (0.98, 0.64, 0.62)),
            (1.836, 0.0018, 0.30, (0.96, 0.66, 0.70)), (1.905, 0.0120, 0.03, (0.90, 0.70, 0.80))]
    for c, w, t, cc in lets:
        m = np.exp(-((r - c) / w) ** 2)
        tau = tau + t * m
        col = col * (1 - m[:, None]) + np.array(cc, np.float32) * m[:, None]
    tau *= smoothstep(1.55, 1.58, r) * smoothstep(2.10, 2.04, r)
    img = np.zeros((8, N, 4), np.float32)
    img[..., :3] = col[None]
    img[..., 3] = (np.clip(tau, 0, 4) / 4.0)[None]
    save_rgba("ring_lyravia.webp", img, q=96)


# ============================================================================================ Cindervale
def cindervale():
    """IMAGE 23: navy-blue crust (iron-rich basalt glass and dark mineral flats) in large dark shapes and mottled
    slate-blue lowlands, whitish photochemical haze in organic swirls, a pale polar haze; the Needle Sea and Redglass
    Basin small and dark from orbit. IMAGE 24's surface colours come from the red starlight through the pink dust."""
    g = Grid(2048)
    X, Y, Z = g.X, g.Y, g.Z
    lon, lat = g.lon, g.lat
    t0 = time.time()
    cont = g.fbm(1.3, 8, 401.0, gain=0.56, warp=0.8)
    rid = g.fbm(4.5, 6, 402.0, ridged=True)
    h = (cont - 0.5) * 6.0 + (rid - 0.35) * 2.4 * smoothstep(0.45, 0.6, cont)
    mot = g.fbm(9.0, 5, 409.0, warp=0.6)
    t = np.clip(smoothstep(0.3, 0.7, cont) * 0.8 + (mot - 0.5) * 0.5, 0, 1)
    alb = palette(t, [(0, (0.07, 0.11, 0.24)), (0.3, (0.12, 0.19, 0.36)), (0.5, (0.20, 0.30, 0.48)), (0.7, (0.30, 0.40, 0.58)), (1, (0.42, 0.52, 0.68))])
    # reflective mineral flats (brines; too hot for water): smooth, glossy, slightly paler
    flats = smoothstep(0.52, 0.6, g.fbm(3.0, 5, 404.0, warp=0.5)) * smoothstep(0.55, 0.4, cont)
    alb = mix(alb, np.array([0.30, 0.38, 0.54], np.float32), flats * 0.45)
    # Redglass Basin: red-orange crust, and the Rift of Mirrors: a long bright fracture valley
    red = g.blob(-40.0, 4.0, 6.5, 0.6) * smoothstep(0.4, 0.6, g.fbm(8.0, 4, 405.0))
    alb = mix(alb, np.array([0.42, 0.16, 0.12], np.float32), red * 0.65)
    rift_c = 10.0 + 6.0 * np.sin(np.radians(lon) * 3.0)
    rift = np.exp(-((lat - rift_c) / 0.9) ** 2) * smoothstep(-120, -95, lon) * smoothstep(-10, -35, lon)
    alb = mix(alb, np.array([0.62, 0.68, 0.78], np.float32), rift * 0.7)
    h -= rift * 1.5
    gloss = np.clip(flats * 0.85 + rift * 0.6 + red * 0.3, 0, 1)
    save_rgba("planet_cindervale_albedo.webp", np.concatenate([np.clip(alb, 0, 1), gloss[..., None]], -1))
    save_normal("planet_cindervale_normal.webp", normal_from_height(g, soften(h), 1.8))
    # whitish haze: sulphate smog in organic swirls and filaments (mildly stretched east-west by the slow rotation)
    big = fbm3(X, Y, Z * 1.3, 1.4, 4, seed=406.0) - 0.5
    hz = fbm3(X + big * 1.3, Y - big * 1.3, Z * 1.8 + big, 3.0, 7, gain=0.6, seed=407.0)
    fil = fbm3(X * 1.2 + big * 2, Y * 1.2 - big * 2, Z * 4.0, 7.0, 4, seed=408.0, ridged=True)
    cov = smoothstep(0.5, 0.74, hz) * (0.45 + 0.45 * fil)
    cov = np.maximum(cov, smoothstep(58, 82, np.abs(lat + big * 10)) * (0.35 + 0.3 * fil))
    cov = np.clip(cov * 0.85, 0, 0.6) * (1 - 0.8 * clearing(g, SITES["cindervale"], 5.0))
    cc = np.ones(cov.shape + (3,), np.float32) * np.array([0.74, 0.82, 0.94], np.float32)
    save_rgba("planet_cindervale_clouds.webp", np.concatenate([cc, cov[..., None]], -1))
    print(f"    cindervale {time.time() - t0:.1f}s", flush=True)


# ============================================================================================ Verdantis
def verdantis():
    """IMAGE 25: turquoise-cyan seas, land mottled in teal-green and deep green under a crinkled texture of small
    cumulus everywhere, long thin arcs of pale cloud; the green upper atmosphere is the limb shell (Bodies.ts)."""
    g = Grid(2048)
    X, Y, Z = g.X, g.Y, g.Z
    t0 = time.time()
    cont = g.fbm(1.4, 9, 501.0, gain=0.58, warp=1.0)
    land = smoothstep(0.495, 0.515, cont)
    h = (cont - 0.5) * 5.0 + (g.fbm(6.0, 5, 502.0, ridged=True) - 0.4) * 1.2 * land
    mott = g.fbm(7.0, 6, 503.0, warp=0.7)
    alb_l = palette(mott, [(0, (0.08, 0.27, 0.22)), (0.4, (0.13, 0.38, 0.30)), (0.6, (0.19, 0.48, 0.40)), (0.8, (0.28, 0.58, 0.48)), (1, (0.38, 0.66, 0.54))])
    wet = smoothstep(0.55, 0.7, g.fbm(4.0, 4, 504.0)) * land
    alb_l = mix(alb_l, np.array([0.10, 0.36, 0.40], np.float32), wet * 0.6)
    depth = smoothstep(0.30, 0.50, cont)
    sea = palette(depth, [(0, (0.04, 0.30, 0.46)), (0.55, (0.10, 0.52, 0.62)), (0.85, (0.20, 0.70, 0.74)), (1, (0.30, 0.78, 0.76))])
    alb = mix(sea, alb_l, land)
    gloss = (1 - land) * 0.85 + wet * 0.6
    save_rgba("planet_verdantis_albedo.webp", np.concatenate([np.clip(alb, 0, 1), gloss[..., None]], -1))
    save_normal("planet_verdantis_normal.webp", normal_from_height(g, soften(h * land), 1.2))
    # clouds: a crinkled field of small cumulus over everything (thin), and long swirled arcs (thicker)
    big = fbm3(X, Y, Z * 1.5, 1.2, 4, seed=505.0) - 0.5
    arc = fbm3(X + big * 1.6, Y - big * 1.6, Z * 3.0, 2.0, 6, gain=0.55, seed=506.0)
    # small cumulus: puffs of a high-frequency field, gathered where a medium field is high (cloud streets)
    puff = fbm3(X + big * 0.5, Y - big * 0.5, Z * 1.2, 58.0, 4, gain=0.55, seed=507.0)
    street = fbm3(X * 1.2 + big, Y * 1.2 - big, Z * 5.0, 5.0, 4, seed=509.0)
    streak = fbm3(X * 1.3 + big * 2, Y * 1.3 - big * 2, Z * 10.0, 3.0, 4, seed=508.0)
    cum = smoothstep(0.56, 0.7, puff + (street - 0.5) * 0.5) * (0.12 + 0.3 * land)
    cov = smoothstep(0.55, 0.72, arc) * (0.35 + 0.45 * smoothstep(0.4, 0.8, streak)) + cum * (1 - smoothstep(0.55, 0.72, arc))
    cov = np.clip(cov, 0, 0.85) * (1 - 0.75 * clearing(g, SITES["verdantis"], 4.5))
    cc = np.ones(cov.shape + (3,), np.float32) * np.array([0.84, 0.97, 0.96], np.float32)
    save_rgba("planet_verdantis_clouds.webp", np.concatenate([cc, cov[..., None]], -1))
    print(f"    verdantis {time.time() - t0:.1f}s", flush=True)


# ============================================================================================ Nivalith
def nivalith():
    """Original world: pale silver-blue silica ice and violet-white glaciers with a fine crystalline ridge texture,
    irregular deep-indigo terrain, white salt mirrors, black glass canyons in connected fracture networks, the
    purple Amethyst Scar; broad white dusty storm belts and sparse cirrus. No rings."""
    g = Grid(2048)
    X, Y, Z = g.X, g.Y, g.Z
    lat, lon = g.lat, g.lon
    t0 = time.time()
    cont = g.fbm(1.7, 8, 601.0, gain=0.55, warp=0.6)
    ridges = g.fbm(6.0, 6, 602.0, ridged=True, warp=0.4)
    h = (cont - 0.5) * 5.0 + ridges * 1.6
    alb = palette(smoothstep(0.3, 0.75, cont), [(0, (0.70, 0.76, 0.90)), (0.4, (0.74, 0.80, 0.94)), (0.6, (0.80, 0.82, 0.96)), (1, (0.90, 0.92, 0.99))])
    alb *= (0.9 + 0.16 * ridges)[..., None]
    ind_n = g.fbm(2.4, 7, 603.0, gain=0.6, warp=1.1)
    indigo = smoothstep(0.58, 0.64, ind_n + (ridges - 0.5) * 0.08)
    alb = mix(alb, np.array([0.16, 0.15, 0.38], np.float32) * (0.75 + 0.5 * ridges)[..., None], indigo * 0.9)
    salt = smoothstep(0.62, 0.7, g.fbm(3.5, 5, 605.0, warp=0.5)) * (1 - indigo)
    alb = mix(alb, np.array([0.95, 0.96, 0.99], np.float32), salt * 0.85)
    # black glass canyons: thin connected fractures (the zero set of a smooth noise), and the Amethyst Scar
    # fractures: ragged (domain-warped), of varying width, gathered in a few fracture provinces
    wx = fbm3(X, Y, Z, 6.0, 3, seed=612.0) - 0.5
    fn = fbm3(X + wx * 0.25, Y - wx * 0.25, Z + wx * 0.15, 3.0, 5, gain=0.55, seed=606.0) - 0.5
    width = 0.004 + 0.012 * fbm3(X, Y, Z, 4.0, 3, seed=613.0) ** 2
    prov = smoothstep(0.5, 0.62, fbm3(X, Y, Z, 1.6, 4, seed=614.0))
    crack = smoothstep(width, width * 0.3, np.abs(fn)) * prov * smoothstep(0.3, 0.55, cont)
    # the Amethyst Scar: a jagged rift of varying width
    jag = (fbm3(X, Y, Z, 5.0, 4, seed=615.0) - 0.5) * 7.0
    sc_c = -12 + 4 * np.sin(np.radians(lon) * 1.6) + jag
    sw = 1.0 + 1.6 * fbm3(X, Y, Z, 3.0, 3, seed=616.0)
    scar = np.exp(-((lat - sc_c) / sw) ** 2) * smoothstep(30, 55, lon) * smoothstep(135, 110, lon)
    alb = mix(alb, np.array([0.07, 0.05, 0.11], np.float32), np.clip(crack * 0.75, 0, 1))
    halo = np.clip(scar * 1.6, 0, 1) * smoothstep(0.35, 0.65, fbm3(X, Y, Z, 16.0, 3, seed=617.0))
    alb = mix(alb, np.array([0.36, 0.22, 0.52], np.float32), halo * 0.55)
    alb = mix(alb, np.array([0.10, 0.06, 0.16], np.float32) * (0.7 + 0.6 * ridges)[..., None], smoothstep(0.45, 0.9, scar))
    h -= (crack * 1.2 + scar * 2.0)
    cap = smoothstep(74, 80, np.abs(lat + (cont - 0.5) * 8))
    alb = mix(alb, np.array([0.93, 0.95, 0.99], np.float32), cap)
    gloss = np.clip(salt * 0.9 + (1 - indigo) * 0.3 + cap * 0.4 + crack * 0.5 + scar * 0.6, 0, 1)
    save_rgba("planet_nivalith_albedo.webp", np.concatenate([np.clip(alb, 0, 1), gloss[..., None]], -1))
    save_normal("planet_nivalith_normal.webp", normal_from_height(g, soften(h), 2.0))
    # dusty storm belts at mid-latitudes (white, broad, swirled), sparse cirrus elsewhere
    big = fbm3(X, Y, Z * 2.0, 1.5, 4, seed=608.0) - 0.5
    belt = np.exp(-((np.abs(lat + big * 10) - 30) / 8.0) ** 2)
    dust = fbm3(X + big * 1.4, Y - big * 1.4, Z * 6.0, 2.6, 6, gain=0.58, seed=609.0)
    cirr = fbm3(X * 1.0 + big, Y * 1.0 - big, Z * 12.0, 4.0, 4, seed=610.0)
    cov = np.clip(belt * smoothstep(0.36, 0.66, dust) * 0.8 + smoothstep(0.66, 0.8, cirr) * 0.28, 0, 0.85)
    cov = cov * (1 - 0.8 * clearing(g, SITES["nivalith"], 5.0))
    cc = np.ones(cov.shape + (3,), np.float32) * np.array([0.93, 0.93, 0.97], np.float32)
    save_rgba("planet_nivalith_clouds.webp", np.concatenate([cc, cov[..., None]], -1))
    print(f"    nivalith {time.time() - t0:.1f}s", flush=True)


# ============================================================================================ preview
def load(name):
    return np.asarray(Image.open(os.path.join(OUT, name)).convert("RGBA"), np.float32) / 255.0


def preview(id_, pole=(-0.78, 0.35, 0.52), sun=(-0.35, 0.55, 0.76), size=900, tint=(1.0, 0.93, 0.86), ring=None):
    """Orthographic look at the globe (view along -z), pole direction and sun in view space, a soft Lambert, the
    cloud deck over the surface and the ringlets; a check against the reference image, not the game's renderer."""
    A = load(f"planet_{id_}_albedo.webp")
    C = load(f"planet_{id_}_clouds.webp")
    H, W = A.shape[:2]
    s = size
    ys, xs = np.mgrid[0:s, 0:s]
    R = s * (0.30 if ring else 0.42)
    x = (xs - s / 2) / R
    y = -(ys - s / 2) / R
    r2 = x * x + y * y
    inside = r2 < 1
    z = np.sqrt(np.clip(1 - r2, 0, 1))
    n = np.stack([x, y, z], -1)
    P = np.array(pole, np.float64); P /= np.linalg.norm(P)
    E = np.cross([0, 0, 1.0], P); E /= np.linalg.norm(E)
    Nn = np.cross(P, E)
    la = np.degrees(np.arcsin(np.clip(n @ P, -1, 1)))
    lo = np.degrees(np.arctan2(n @ Nn, n @ E))
    def at(T):
        h, w = T.shape[:2]
        return T[np.clip(((90 - la) / 180 * h).astype(int), 0, h - 1), ((lo + 180) / 360 * w).astype(int) % w]
    alb = at(A)[..., :3] ** 2.2
    cl = at(C)
    Ls = np.array(sun); Ls /= np.linalg.norm(Ls)
    mu = np.clip(n @ Ls, 0, 1)[..., None]
    col = alb * mu
    col = col * (1 - cl[..., 3:]) + (cl[..., :3] ** 2.2) * (mu * 0.92 + 0.03) * cl[..., 3:]
    col = col * np.array(tint) * 1.35
    img = np.zeros((s, s, 3))
    img[inside] = col[inside]
    if ring:
        RT = load(ring)
        # ring plane through the centre, normal P: intersect view rays (orthographic along -z)
        pz = P[2] if abs(P[2]) > 1e-3 else 1e-3
        zr = -(x * P[0] + y * P[1]) / pz
        rr = np.sqrt(x * x + y * y + zr * zr)
        k = ((rr - 1.55) / 0.55 * RT.shape[1]).astype(int)
        ok = (k >= 0) & (k < RT.shape[1])
        kk = np.clip(k, 0, RT.shape[1] - 1)
        tau = RT[0, kk, 3] * 4 * ok
        alpha = 1 - np.exp(-tau / max(abs(P[2]), 0.05))
        front = (zr > z) | ~inside
        rc = (RT[0, kk, :3] ** 2.2) * 0.9 * np.array(tint)
        a = (alpha * front)[..., None]
        img = img * (1 - a) + rc * a
    out = np.clip(img, 0, 1) ** (1 / 2.2)
    Image.fromarray((out * 255).astype(np.uint8)).save(os.path.join(PREV, f"planet_{id_}_preview.png"))


JOBS = {
    "lyravia": lyravia, "rings": lyravia_rings, "cindervale": cindervale, "verdantis": verdantis, "nivalith": nivalith,
    "preview": lambda: [preview("lyravia", ring="ring_lyravia.webp"), preview("cindervale", pole=(0.1, 0.9, 0.4), sun=(0.55, 0.75, 0.2)),
                        preview("verdantis", pole=(0.2, 0.9, 0.3), sun=(-0.75, 0.45, 0.45)), preview("nivalith", pole=(0.1, 0.85, 0.5), sun=(0.6, 0.2, 0.7))],
}

if __name__ == "__main__":
    which = sys.argv[1:] or ["lyravia", "rings", "cindervale", "verdantis", "nivalith", "preview"]
    for k in which:
        t0 = time.time()
        JOBS[k]()
        print(f"  {k:12s} {time.time() - t0:6.1f}s", flush=True)
