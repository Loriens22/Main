#!/usr/bin/env python3
"""Generates every tileable PBR texture set used by the game into public/assets/textures.

Usage: python3 tools/textures/build_textures.py [name ...] [--size 1024]
Deterministic (fixed seeds). No external image sources are used.
"""
from __future__ import annotations

import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from texlib import *  # noqa: F401,F403

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "public", "assets", "textures")
REG = {}


def tex(name, size=1024):
    def deco(fn):
        REG[name] = (fn, size)
        return fn
    return deco


def tone(base, var, amount):
    """Multiply a colour layer by (1 + (var-0.5)*amount)."""
    return np.clip(base * (1.0 + (var[..., None] - 0.5) * amount), 0, 1)


def mix(a, b, m):
    return a * (1 - m[..., None]) + b * m[..., None]


# ============================================================================= WOOD / HOUSE
@tex("siding_white")
def siding_white(t):
    n = t.n
    u, v = grid_uv(n)
    boards = 16
    fy = v * boards
    row = np.floor(fy)
    lv = fy - row
    # Lap siding: each board tilts outwards toward its lower edge, with a shadowed butt edge.
    h = lv * 0.75 + 0.1
    lip = smoothstep(0.93, 0.99, lv)
    h = h * (1 - lip) + 0.0 * lip
    g = grain(n, 3, horizontal=True)
    rnd = cell_random(row.astype(int), 5)
    # vertical butt joints, staggered per row
    joint_pos = cell_random(row.astype(int), 11)
    ju = (u + joint_pos) % 1.0
    joint = 1 - smoothstep(0.0, 0.004, np.abs(ju - 0.5))
    wood = mix(solid(n, rgb("#6f685d")), solid(n, rgb("#8e877a")), g)
    wood = tone(wood, fbm(n, 2.2, 21), 0.5)
    paint = solid(n, rgb("#d9d6cc")) * (0.93 + 0.1 * rnd[..., None])
    paint = tone(paint, fbm(n, 2.6, 4), 0.12)
    # peeling: elongated along the grain, concentrated near lower board edges
    pe = fbm(n, 1.5, 9, fmin=3, aniso=(1.0, 0.25)) * 0.7 + fbm(n, 1.0, 10, fmin=20, aniso=(1.0, 0.3)) * 0.3
    pe = pe + (lv - 0.5) * 0.22 + (rnd - 0.5) * 0.25
    peel = smoothstep(0.56, 0.6, pe)
    alb = mix(paint, wood, peel)
    dirt = np.clip(streaks(n, 31) * 0.5 + lv * 0.35, 0, 1)
    alb = mix(alb, alb * rgb("#9a917f"), dirt * 0.45)
    alb = alb * (1 - lip[..., None] * 0.55) * (1 - joint[..., None] * 0.5)
    t.albedo = alb
    t.height = np.clip(h + g * 0.03 * peel - peel * 0.02 - joint * 0.1, 0, 1)
    t.rough = np.clip(0.72 + peel * 0.2 + dirt * 0.08, 0, 1)
    t.normal_strength = 9.0


@tex("shingles")
def shingles(t):
    n = t.n
    T = tiles(n, 9, 14, gap=0.035, bevel=0.03, offset_rows=0.5, seed=3)
    u, v = grid_uv(n)
    lv = T["v"]
    # Each course overlaps the one below: ramp up toward the lower edge.
    h = T["mask"] * (0.35 + 0.55 * lv)
    g = fbm(n, 1.4, 5, fmin=8)
    base = mix(solid(n, rgb("#6b6a66")), solid(n, rgb("#8a8780")), T["rnd"])
    base = tone(base, g, 0.5)
    moss = smoothstep(0.62, 0.8, fbm(n, 2.4, 8))
    base = mix(base, base * rgb("#8f8468"), moss * 0.5)
    dust = fbm(n, 2.8, 12)
    base = mix(base, solid(n, rgb("#a39a86")), dust * 0.25)
    t.albedo = base * (0.45 + 0.55 * T["mask"][..., None]) * (0.8 + 0.2 * lv[..., None])
    t.height = np.clip(h + g * 0.06, 0, 1)
    t.rough = np.clip(0.88 + g * 0.1, 0, 1)
    t.normal_strength = 8.0


@tex("wood_planks")
def wood_planks(t):
    n = t.n
    T = tiles(n, 2, 14, gap=0.012, bevel=0.012, offset_rows=0.37, seed=7)
    g = grain(n, 13, horizontal=True)
    base = mix(solid(n, rgb("#6e6558")), solid(n, rgb("#9a8f7c")), g)
    base = base * (0.82 + 0.3 * T["rnd"][..., None])
    wear = fbm(n, 2.2, 19)
    base = mix(base, solid(n, rgb("#b0a590")), smoothstep(0.55, 0.8, wear) * 0.35)
    t.albedo = base * (0.3 + 0.7 * T["mask"][..., None])
    t.height = np.clip(T["height"] * 0.8 + g * 0.12 + (T["rnd"] - 0.5) * 0.08, 0, 1)
    t.rough = np.clip(0.8 + g * 0.12, 0, 1)
    t.normal_strength = 6.0


@tex("wood_painted")
def wood_painted(t):
    n = t.n
    g = grain(n, 23, horizontal=True)
    chip = smoothstep(0.66, 0.7, fbm(n, 1.3, 29, fmin=4, aniso=(1.0, 0.3)))
    paint = tone(solid(n, rgb("#e8e6e0")), fbm(n, 2.5, 3), 0.1)
    wood = mix(solid(n, rgb("#7b7366")), solid(n, rgb("#9b927f")), g)
    t.albedo = mix(paint, wood, chip)
    t.height = np.clip(0.5 + g * 0.05 - chip * 0.08, 0, 1)
    t.rough = np.clip(0.62 + chip * 0.25, 0, 1)
    t.normal_strength = 3.0


@tex("floor_wood")
def floor_wood(t):
    n = t.n
    T = tiles(n, 2, 20, gap=0.006, bevel=0.006, offset_rows=0.43, seed=41)
    g = grain(n, 43, horizontal=True)
    base = mix(solid(n, rgb("#5a3d27")), solid(n, rgb("#8a623f")), g)
    base = base * (0.8 + 0.35 * T["rnd"][..., None])
    sc = scratches(n, 220, 47, length=(0.02, 0.12))
    base = mix(base, solid(n, rgb("#a98c6a")), sc * 0.35)
    t.albedo = base * (0.45 + 0.55 * T["mask"][..., None])
    t.height = np.clip(T["height"] * 0.6 + g * 0.06 + 0.2, 0, 1)
    t.rough = np.clip(0.42 + sc * 0.3 + fbm(n, 2.4, 49) * 0.2, 0, 1)
    t.normal_strength = 3.0


@tex("plaster")
def plaster(t):
    n = t.n
    f = fbm(n, 1.6, 51, fmin=6)
    lf = fbm(n, 2.8, 53)
    t.albedo = tone(solid(n, rgb("#e3e1dc")), lf, 0.16) * (0.97 + 0.06 * f[..., None])
    cr = scratches(n, 14, 55, length=(0.1, 0.4), blur_sigma=0.6)
    t.albedo = t.albedo * (1 - cr[..., None] * 0.35)
    t.height = np.clip(0.5 + (f - 0.5) * 0.25 - cr * 0.3, 0, 1)
    t.rough = np.clip(0.86 + f * 0.1, 0, 1)
    t.normal_strength = 2.5


# ============================================================================= CONCRETE / STONE
@tex("concrete")
def concrete(t):
    n = t.n
    lf, mf, hf = fbm(n, 2.6, 61), fbm(n, 1.8, 62, fmin=6), fbm(n, 0.8, 63, fmin=40)
    f1, f2, _ = voronoi(n, 900, 64)
    pores = smoothstep(0.16, 0.05, f1) * smoothstep(0.55, 0.75, mf)
    base = tone(solid(n, rgb("#8f8d87")), lf, 0.35)
    base = tone(base, mf, 0.2) * (0.94 + 0.12 * hf[..., None])
    stain = streaks(n, 66)
    base = mix(base, base * rgb("#7a7468"), smoothstep(0.6, 0.95, stain) * 0.3)
    cr = scratches(n, 10, 67, length=(0.15, 0.5), angle_spread=math.pi, blur_sigma=0.5)
    t.albedo = base * (1 - pores[..., None] * 0.5) * (1 - cr[..., None] * 0.5)
    t.height = np.clip(0.55 + (mf - 0.5) * 0.2 + (hf - 0.5) * 0.08 - pores * 0.35 - cr * 0.3, 0, 1)
    t.rough = np.clip(0.82 + hf * 0.12, 0, 1)
    t.normal_strength = 4.0


@tex("concrete_panels")
def concrete_panels(t):
    n = t.n
    T = tiles(n, 2, 3, gap=0.006, bevel=0.004, offset_rows=0.0, seed=71)
    lf, mf, hf = fbm(n, 2.6, 72), fbm(n, 1.8, 73, fmin=6), fbm(n, 0.8, 74, fmin=40)
    base = tone(solid(n, rgb("#86847f")), lf, 0.3) * (0.9 + 0.2 * T["rnd"][..., None])
    base = base * (0.94 + 0.12 * hf[..., None])
    # formwork tie holes: 2 x 2 per panel
    lu, lv = T["u"], T["v"]
    hole = np.zeros((n, n))
    for a in (0.2, 0.8):
        for b in (0.25, 0.75):
            d = np.sqrt(((lu - a) * 2.0) ** 2 + ((lv - b) * 1.333) ** 2)
            hole = np.maximum(hole, 1 - smoothstep(0.012, 0.02, d))
    leak = np.clip(streaks(n, 76, 1.3), 0, 1)
    leakm = smoothstep(0.55, 0.95, leak)
    base = mix(base, base * rgb("#6c665b"), leakm * 0.6)
    efflo = smoothstep(0.7, 0.95, streaks(n, 77))
    base = mix(base, solid(n, rgb("#b5b2aa")), efflo * 0.2)
    t.albedo = base * (0.5 + 0.5 * T["mask"][..., None]) * (1 - hole[..., None] * 0.7)
    t.height = np.clip(0.5 * T["mask"] + 0.25 + (mf - 0.5) * 0.12 - hole * 0.4, 0, 1)
    t.rough = np.clip(0.8 + hf * 0.12 - leakm * 0.12, 0, 1)
    t.normal_strength = 5.0


@tex("asphalt")
def asphalt(t):
    n = t.n
    hf, mf, lf = fbm(n, 0.4, 81, fmin=30), fbm(n, 1.6, 82, fmin=5), fbm(n, 2.8, 83)
    f1, f2, ids = voronoi(n, 60, 84)
    crack = smoothstep(0.03, 0.0, f2 - f1) * smoothstep(0.52, 0.7, fbm(n, 2.2, 85, fmin=2))
    agg = smoothstep(0.7, 0.85, hf)
    base = tone(solid(n, rgb("#4a4947")), lf, 0.5)
    base = mix(base, solid(n, rgb("#8a8780")), agg * 0.5)
    dust = smoothstep(0.45, 0.85, mf)
    base = mix(base, solid(n, rgb("#8f8674")), dust * 0.45)
    t.albedo = base * (1 - crack[..., None] * 0.75)
    t.height = np.clip(0.5 + (hf - 0.5) * 0.3 - crack * 0.5, 0, 1)
    t.rough = np.clip(0.88 + hf * 0.1, 0, 1)
    t.normal_strength = 5.0


@tex("rock")
def rock(t):
    n = t.n
    lf, mf, hf = fbm(n, 2.4, 91), fbm(n, 1.7, 92, fmin=4), fbm(n, 1.0, 93, fmin=24)
    f1, f2, ids = voronoi(n, 40, 94)
    crack = smoothstep(0.045, 0.0, f2 - f1) * smoothstep(0.42, 0.62, fbm(n, 2.0, 97, fmin=2))
    strata = _strata(n, 95)
    h = np.clip(lf * 0.5 + mf * 0.3 + hf * 0.12 + strata * 0.15 - crack * 0.25, 0, 1)
    base = mix(solid(n, rgb("#5f5a52")), solid(n, rgb("#9a9488")), h)
    base = tone(base, blur(cell_random(ids, 96), 14), 0.5)
    t.albedo = base * (1 - crack[..., None] * 0.5)
    t.height = h
    t.rough = np.clip(0.86 + hf * 0.1, 0, 1)
    t.normal_strength = 9.0


def _strata(n, seed):
    u, v = grid_uv(n)
    w = fbm(n, 2.6, seed) * 0.12
    return _norm_(np.sin((v + w) * math.tau * 9) * 0.5 + np.sin((v + w * 1.7) * math.tau * 23) * 0.3)


def _norm_(x):
    return (x - x.min()) / (x.max() - x.min() + 1e-12)


# ============================================================================= GROUND
@tex("dirt")
def dirt(t):
    n = t.n
    lf, mf, hf = fbm(n, 2.6, 101), fbm(n, 1.6, 102, fmin=5), fbm(n, 0.7, 103, fmin=30)
    f1, f2, ids = voronoi(n, 1600, 104)
    peb = smoothstep(0.38, 0.2, f1) * smoothstep(0.55, 0.7, cell_random(ids, 105))
    base = mix(solid(n, rgb("#6d5c47")), solid(n, rgb("#9c8b70")), _norm_(lf * 0.6 + mf * 0.4))
    base = base * (0.9 + 0.2 * hf[..., None])
    base = mix(base, solid(n, rgb("#a39c8f")) * (0.7 + 0.5 * cell_random(ids, 106)[..., None]), peb * 0.8)
    t.albedo = base
    t.height = np.clip(0.4 + (mf - 0.5) * 0.4 + (hf - 0.5) * 0.15 + peb * 0.3, 0, 1)
    t.rough = np.clip(0.93 + hf * 0.06, 0, 1)
    t.normal_strength = 6.0


@tex("gravel")
def gravel(t):
    n = t.n
    f1, f2, ids = voronoi(n, 5200, 111)
    f1b, f2b, idsb = voronoi(n, 600, 112)
    stone = smoothstep(0.55, 0.15, f1)
    big = smoothstep(0.5, 0.2, f1b) * smoothstep(0.7, 0.8, cell_random(idsb, 113))
    r = cell_random(ids, 114)
    base = mix(solid(n, rgb("#7d7466")), solid(n, rgb("#b3aa9a")), r)
    base = mix(base, solid(n, rgb("#958d80")), big)
    lf = fbm(n, 2.6, 115)
    base = tone(base, lf, 0.3) * (0.45 + 0.55 * np.maximum(stone, big)[..., None])
    t.albedo = base
    t.height = np.clip(stone * 0.5 + big * 0.5, 0, 1)
    t.rough = np.clip(0.9 + r * 0.08, 0, 1)
    t.normal_strength = 7.0


@tex("grass_dry")
def grass_dry(t):
    n = t.n
    lf, mf = fbm(n, 2.6, 121), fbm(n, 1.6, 122, fmin=5)
    bl = fbm(n, 0.9, 123, fmin=30, aniso=(1.0, 0.35)) * 0.6 + fbm(n, 0.9, 124, fmin=30, aniso=(0.35, 1.0)) * 0.4
    base = mix(solid(n, rgb("#6f6a3c")), solid(n, rgb("#a89f63")), _norm_(bl))
    base = mix(base, solid(n, rgb("#7d6f52")), smoothstep(0.55, 0.8, lf) * 0.7)
    base = mix(base, solid(n, rgb("#58652f")), smoothstep(0.55, 0.85, mf) * 0.4)
    t.albedo = base * (0.75 + 0.5 * bl[..., None])
    t.height = np.clip(bl * 0.7 + mf * 0.3, 0, 1)
    t.rough = np.clip(0.9 + bl * 0.08, 0, 1)
    t.normal_strength = 6.0


@tex("soil_rows")
def soil_rows(t):
    n = t.n
    u, v = grid_uv(n)
    rows = 4
    w = fbm(n, 2.4, 131) * 0.02
    ridge = 0.5 + 0.5 * np.cos((u + w) * math.tau * rows)
    mf, hf = fbm(n, 1.6, 132, fmin=5), fbm(n, 0.7, 133, fmin=30)
    f1, f2, ids = voronoi(n, 2500, 134)
    clod = smoothstep(0.4, 0.15, f1) * smoothstep(0.5, 0.7, cell_random(ids, 135))
    base = mix(solid(n, rgb("#5b4a38")), solid(n, rgb("#8d7a60")), _norm_(ridge * 0.5 + mf * 0.5))
    base = base * (0.88 + 0.24 * hf[..., None])
    base = mix(base, solid(n, rgb("#9a8a70")), clod * 0.5)
    t.albedo = base
    t.height = np.clip(ridge * 0.6 + (mf - 0.5) * 0.2 + clod * 0.2, 0, 1)
    t.rough = np.clip(0.94 + hf * 0.05, 0, 1)
    t.normal_strength = 7.0


@tex("sand")
def sand(t):
    n = t.n
    u, v = grid_uv(n)
    w = fbm(n, 2.4, 141)
    rip = 0.5 + 0.5 * np.sin((v * 22 + w * 3.0) * math.tau)
    hf = fbm(n, 0.4, 142, fmin=40)
    base = tone(solid(n, rgb("#b9a583")), fbm(n, 2.6, 143), 0.25) * (0.92 + 0.16 * hf[..., None])
    t.albedo = base * (0.92 + 0.08 * rip[..., None])
    t.height = np.clip(rip * 0.35 + w * 0.5 + hf * 0.08, 0, 1)
    t.rough = np.clip(0.9 + hf * 0.08, 0, 1)
    t.normal_strength = 4.0


@tex("desert_rock")
def desert_rock(t):
    n = t.n
    lf, mf, hf = fbm(n, 2.4, 151), fbm(n, 1.7, 152, fmin=4), fbm(n, 1.0, 153, fmin=24)
    f1, f2, ids = voronoi(n, 70, 154)
    crack = smoothstep(0.05, 0.0, f2 - f1) * smoothstep(0.4, 0.6, fbm(n, 2.0, 158, fmin=2))
    h = np.clip(lf * 0.45 + mf * 0.3 + hf * 0.15 + blur(cell_random(ids, 155), 10) * 0.25 - crack * 0.3, 0, 1)
    base = mix(solid(n, rgb("#6e5a47")), solid(n, rgb("#b59a79")), h)
    base = tone(base, blur(cell_random(ids, 156), 12), 0.5)
    varn = smoothstep(0.6, 0.85, fbm(n, 2.2, 157))
    base = mix(base, base * rgb("#7d5f4c"), varn * 0.5)
    t.albedo = base * (1 - crack[..., None] * 0.55)
    t.height = h
    t.rough = np.clip(0.88 + hf * 0.1, 0, 1)
    t.normal_strength = 9.0


@tex("desert_gravel")
def desert_gravel(t):
    n = t.n
    f1, f2, ids = voronoi(n, 4200, 161)
    f1b, f2b, idsb = voronoi(n, 260, 162)
    stone = smoothstep(0.5, 0.12, f1) * smoothstep(0.35, 0.5, cell_random(ids, 163))
    big = smoothstep(0.55, 0.15, f1b) * smoothstep(0.72, 0.8, cell_random(idsb, 164))
    lf, hf = fbm(n, 2.6, 165), fbm(n, 0.5, 166, fmin=40)
    ground = tone(solid(n, rgb("#a48d6f")), lf, 0.3) * (0.92 + 0.16 * hf[..., None])
    r = cell_random(ids, 167)
    st = mix(solid(n, rgb("#7a6957")), solid(n, rgb("#b8a48a")), r)
    base = mix(ground, st, stone)
    base = mix(base, solid(n, rgb("#8a7663")) * (0.8 + 0.4 * cell_random(idsb, 168)[..., None]), big)
    t.albedo = base
    t.height = np.clip(0.25 + stone * 0.35 + big * 0.6 + (lf - 0.5) * 0.2, 0, 1)
    t.rough = np.clip(0.9 + r * 0.08, 0, 1)
    t.normal_strength = 7.0


@tex("regolith")
def regolith(t):
    """Lunar mare regolith: fine grey dust, small fresh craterlets with bright rims, scattered angular clasts."""
    n = t.n
    lf, mf, hf = fbm(n, 2.6, 401), fbm(n, 1.7, 402, fmin=5), fbm(n, 0.6, 403, fmin=40)
    f1, f2, ids = voronoi(n, 2600, 404)
    clast = smoothstep(0.30, 0.12, f1) * smoothstep(0.80, 0.9, cell_random(ids, 405))
    c1, c2, cid = voronoi(n, 22, 406)
    rad = 0.45 * (0.3 + 0.7 * cell_random(cid, 407) ** 2)
    keep = smoothstep(0.72, 0.8, cell_random(cid, 408))
    pit = smoothstep(rad, rad * 0.2, c1) * keep * 0.6
    rim = np.exp(-((c1 - rad) / (rad * 0.25 + 1e-6)) ** 2) * keep * 0.5
    base = mix(solid(n, rgb("#4f4d4a")), solid(n, rgb("#77746f")), _norm_(lf * 0.6 + mf * 0.4))
    base = base * (0.92 + 0.16 * hf[..., None])
    base = base * (1 - pit[..., None] * 0.1) + rim[..., None] * 0.03
    base = mix(base, solid(n, rgb("#8e8b86")) * (0.75 + 0.45 * cell_random(ids, 409)[..., None]), clast * 0.85)
    t.albedo = base
    t.height = np.clip(0.45 + (mf - 0.5) * 0.25 + (hf - 0.5) * 0.12 - pit * 0.3 + rim * 0.15 + clast * 0.35, 0, 1)
    t.rough = np.clip(0.94 + hf * 0.05, 0, 1)
    t.normal_strength = 6.0


@tex("mars_soil")
def mars_soil(t):
    """Martian surface: rust-coloured dust over darker basaltic sand and pebbles, wind ripples."""
    n = t.n
    u, v = grid_uv(n)
    lf, mf, hf = fbm(n, 2.6, 411), fbm(n, 1.6, 412, fmin=5), fbm(n, 0.6, 413, fmin=40)
    w = fbm(n, 2.4, 414)
    rip = 0.5 + 0.5 * np.sin((v * 30 + w * 4.0) * math.tau)
    f1, f2, ids = voronoi(n, 3000, 415)
    peb = smoothstep(0.36, 0.15, f1) * smoothstep(0.58, 0.72, cell_random(ids, 416))
    dust = mix(solid(n, rgb("#8a5232")), solid(n, rgb("#b8794d")), _norm_(lf * 0.6 + mf * 0.4))
    sand = solid(n, rgb("#4e3a2e"))
    base = mix(dust, sand, smoothstep(0.55, 0.8, mf) * 0.45 * (1 - rip[..., None][..., 0] * 0.5))
    base = base * (0.92 + 0.16 * hf[..., None]) * (0.95 + 0.07 * rip[..., None])
    base = mix(base, solid(n, rgb("#3f3530")) * (0.8 + 0.5 * cell_random(ids, 417)[..., None]), peb * 0.9)
    t.albedo = base
    t.height = np.clip(0.4 + rip * 0.2 + (mf - 0.5) * 0.25 + peb * 0.35, 0, 1)
    t.rough = np.clip(0.9 + hf * 0.08, 0, 1)
    t.normal_strength = 5.5


# ============================================================================= LYRAVIA (Part 2, IMAGES 10-14)
@tex("ly_meadow")
def ly_meadow(t):
    """Lyravia's meadow soil (IMAGE 10): luminous salmon-pink fibrous mat of fine rootlets and fallen grass blades
    over rose earth, with paler dry tufts and small darker pits."""
    n = t.n
    lf, mf, hf = fbm(n, 2.6, 901), fbm(n, 1.6, 902, fmin=5), fbm(n, 0.7, 903, fmin=40)
    fib = fbm(n, 0.8, 904, fmin=48, aniso=(1.0, 0.3)) * 0.55 + fbm(n, 0.8, 905, fmin=48, aniso=(0.3, 1.0)) * 0.45
    f1, f2, ids = voronoi(n, 2200, 906)
    pit = smoothstep(0.16, 0.05, f1) * smoothstep(0.85, 0.95, cell_random(ids, 907))
    tuft = smoothstep(0.58, 0.8, mf)
    base = mix(solid(n, rgb("#d9606e")), solid(n, rgb("#f08a8f")), _norm_(fib * 0.7 + lf * 0.3))
    base = mix(base, solid(n, rgb("#f6b3b0")), tuft * 0.55 * _norm_(fib)[..., None][..., 0])
    base = mix(base, solid(n, rgb("#b84a5c")), smoothstep(0.6, 0.85, lf) * 0.35)
    base = base * (0.86 + 0.28 * hf[..., None]) * (1 - pit[..., None] * 0.12)
    t.albedo = base
    t.height = np.clip(fib * 0.55 + mf * 0.3 + hf * 0.1 - pit * 0.3, 0, 1)
    t.rough = np.clip(0.86 + hf * 0.1, 0, 1)
    t.normal_strength = 6.5


@tex("ly_turf")
def ly_turf(t):
    """Dark teal moss turf of Lyravia's ridges and woods (IMAGE 11): dense cushions of teal and green-teal moss with
    paler cyan tips, darker hollows between the cushions."""
    n = t.n
    lf, mf, hf = fbm(n, 2.6, 911), fbm(n, 1.5, 912, fmin=6), fbm(n, 0.6, 913, fmin=56)
    f1, f2, ids = voronoi(n, 900, 914)
    cush = smoothstep(0.62, 0.05, f1)
    r = cell_random(ids, 915)
    base = mix(solid(n, rgb("#1f5a57")), solid(n, rgb("#2f7f74")), _norm_(r * 0.6 + lf * 0.4))
    base = mix(base, solid(n, rgb("#5fb5a8")), smoothstep(0.62, 0.92, hf * 0.6 + cush * 0.4) * 0.5)
    base = mix(base, solid(n, rgb("#123634")), (1 - cush) * 0.55)
    base = base * (0.85 + 0.3 * mf[..., None])
    t.albedo = base
    t.height = np.clip(cush * 0.6 + hf * 0.25 + mf * 0.15, 0, 1)
    t.rough = np.clip(0.88 + hf * 0.1, 0, 1)
    t.normal_strength = 7.0


@tex("ly_mineral")
def ly_mineral(t):
    """Turquoise mineral crust of Lyravia's flats and pool margins (IMAGES 10-14 turquoise patches): polygonal
    evaporite plates with brighter crystalline rims and small glinting facets."""
    n = t.n
    lf, mf, hf = fbm(n, 2.4, 921), fbm(n, 1.6, 922, fmin=5), fbm(n, 0.6, 923, fmin=60)
    f1, f2, ids = voronoi(n, 140, 924)
    edge = smoothstep(0.05, 0.0, f2 - f1)
    f1c, f2c, idc = voronoi(n, 6000, 925)
    glint = smoothstep(0.2, 0.05, f1c) * smoothstep(0.82, 0.95, cell_random(idc, 926))
    r = cell_random(ids, 927)
    base = mix(solid(n, rgb("#2fb7b0")), solid(n, rgb("#62d9cf")), _norm_(r * 0.5 + lf * 0.5))
    base = mix(base, solid(n, rgb("#b7f1e8")), edge * 0.6 + glint * 0.8)
    base = mix(base, solid(n, rgb("#1d8a88")), smoothstep(0.55, 0.85, mf) * 0.3)
    t.albedo = base * (0.9 + 0.2 * hf[..., None])
    t.height = np.clip(0.55 + r * 0.15 - edge * 0.25 + glint * 0.2 + hf * 0.08, 0, 1)
    t.rough = np.clip(0.55 + hf * 0.2 - glint * 0.4 + edge * 0.1, 0, 1)
    t.normal_strength = 6.0


@tex("ly_litter")
def ly_litter(t):
    """The bioluminescent forest's floor (IMAGES 12-13): red-brown and plum leaf litter over dark soil, fibrous root
    strands, scattered pale spore dust."""
    n = t.n
    lf, mf, hf = fbm(n, 2.6, 931), fbm(n, 1.6, 932, fmin=5), fbm(n, 0.7, 933, fmin=40)
    f1, f2, ids = voronoi(n, 1400, 934)
    leaf = smoothstep(0.55, 0.12, f1)
    r = cell_random(ids, 935)
    root = smoothstep(0.08, 0.0, np.abs(fbm(n, 2.0, 936, fmin=3, aniso=(1.0, 0.25)) - 0.5)) * 0.8
    base = mix(solid(n, rgb("#3a1d24")), solid(n, rgb("#7a3b35")), _norm_(r * 0.6 + lf * 0.4) * leaf[..., None][..., 0])
    base = mix(base, solid(n, rgb("#5b2a4a")), smoothstep(0.6, 0.9, mf) * 0.35)
    base = mix(base, solid(n, rgb("#2b1416")), root[..., None][..., 0] * 0.8)
    dust = smoothstep(0.86, 0.97, hf)
    base = mix(base, solid(n, rgb("#bfe8e2")), dust * 0.25)
    t.albedo = base
    t.height = np.clip(leaf * 0.45 + root * 0.35 + mf * 0.2, 0, 1)
    t.rough = np.clip(0.8 + hf * 0.12, 0, 1)
    t.normal_strength = 7.0


@tex("ly_rock")
def ly_rock(t):
    """Lyravia's rock: banded mauve and rose sandstone with darker plum strata, weathered smooth on the bands."""
    n = t.n
    u, v = grid_uv(n)
    lf, mf, hf = fbm(n, 2.4, 941), fbm(n, 1.5, 942, fmin=5), fbm(n, 0.6, 943, fmin=50)
    w = fbm(n, 2.2, 944)
    band = 0.5 + 0.5 * np.sin((v * 9 + w * 2.5) * math.tau)
    f1, f2, ids = voronoi(n, 260, 945)
    crack = smoothstep(0.04, 0.0, f2 - f1)
    base = mix(solid(n, rgb("#8c5a72")), solid(n, rgb("#c48a95")), _norm_(band * 0.6 + lf * 0.4))
    base = mix(base, solid(n, rgb("#57304a")), smoothstep(0.75, 0.95, band) * 0.4)
    base = base * (0.88 + 0.24 * hf[..., None]) * (1 - crack[..., None] * 0.45)
    t.albedo = base
    t.height = np.clip(band * 0.35 + mf * 0.4 + hf * 0.15 - crack * 0.3, 0, 1)
    t.rough = np.clip(0.8 + hf * 0.15, 0, 1)
    t.normal_strength = 8.0


@tex("ly_foliage")
def ly_foliage(t):
    """Lyravia's pale crowns (IMAGES 10, 12, 14): overlapping rounded leaves in clusters, white with cyan and pale
    lilac tints, darker gaps between the clusters. Neutral-bright: tint with the material colour."""
    n = t.n
    lf, mf = fbm(n, 2.4, 951), fbm(n, 1.4, 952, fmin=6)
    f1, f2, ids = voronoi(n, 2600, 953)
    leaf = smoothstep(0.62, 0.0, f1)
    r = cell_random(ids, 954)
    g1, g2, gids = voronoi(n, 120, 955)
    gap = smoothstep(0.0, 0.08, g2 - g1)
    base = mix(solid(n, rgb("#d7e8ea")), solid(n, rgb("#ffffff")), _norm_(r * 0.7 + lf * 0.3))
    base = mix(base, solid(n, rgb("#bfe9ef")), smoothstep(0.6, 0.85, mf) * 0.5)
    base = mix(base, solid(n, rgb("#e6dcf2")), smoothstep(0.75, 0.95, r) * 0.4)
    base = base * (0.55 + 0.45 * leaf[..., None]) * (0.6 + 0.4 * gap[..., None])
    t.albedo = base
    t.height = np.clip(leaf * 0.6 + gap * 0.3 + r * 0.1, 0, 1)
    t.rough = np.clip(0.7 + (1 - leaf) * 0.2, 0, 1)
    t.normal_strength = 7.0


# ============================================================================= CINDERVALE (Part 2, IMAGES 23-24)
@tex("cv_dust")
def cv_dust(t):
    """Cindervale's dry ground: rose-grey volcanic dust and ash in faint wind ripples, scattered dark basalt grit and
    pebbles, a few pale salt flecks."""
    n = t.n
    lf, mf, hf = fbm(n, 2.6, 1201), fbm(n, 1.6, 1202, fmin=5), fbm(n, 0.7, 1203, fmin=40)
    rip = 0.5 + 0.5 * np.sin((grid_uv(n)[0] * 22 + fbm(n, 2.0, 1204) * 3.0) * math.tau)
    f1, f2, ids = voronoi(n, 1800, 1205)
    peb = smoothstep(0.42, 0.1, f1) * smoothstep(0.55, 0.8, cell_random(ids, 1206))
    fleck = smoothstep(0.15, 0.03, f1) * smoothstep(0.93, 0.99, cell_random(ids, 1207))
    base = mix(solid(n, rgb("#7d6a70")), solid(n, rgb("#a58b8d")), _norm_(lf * 0.6 + mf * 0.4))
    base = base * (0.92 + 0.12 * rip[..., None]) * (0.9 + 0.2 * hf[..., None])
    base = mix(base, solid(n, rgb("#2b2c36")), peb * 0.85)
    base = mix(base, solid(n, rgb("#e4e0da")), fleck * 0.7)
    t.albedo = base
    t.height = np.clip(rip * 0.25 + mf * 0.3 + peb * 0.4 + hf * 0.08, 0, 1)
    t.rough = np.clip(0.9 + hf * 0.08 - peb * 0.2, 0, 1)
    t.normal_strength = 6.0


@tex("cv_flats")
def cv_flats(t):
    """The Needle Sea's wet flats (IMAGE 24): near-black blue-brown basalt mud under a film of brine, smooth and
    glossy, combed into low ripples by the wind, with faint pale salt tide lines and a few darker puddled hollows."""
    n = t.n
    u, v = grid_uv(n)
    lf, mf, hf = fbm(n, 2.4, 1211), fbm(n, 1.5, 1212, fmin=6), fbm(n, 0.6, 1213, fmin=50)
    warp = fbm(n, 2.0, 1214)
    rip = 0.5 + 0.5 * np.sin((u * 26 + warp * 4.0) * math.tau)
    rip2 = 0.5 + 0.5 * np.sin((u * 61 + v * 9 + warp * 6.0) * math.tau)
    tide = smoothstep(0.04, 0.0, np.abs(fbm(n, 2.4, 1215, fmin=2) - 0.5)) * 0.8
    wet = smoothstep(0.4, 0.62, lf * 0.7 + mf * 0.3)
    base = mix(solid(n, rgb("#211f24")), solid(n, rgb("#34303a")), _norm_(mf * 0.6 + rip * 0.4))
    base = mix(base, solid(n, rgb("#0e0d12")), wet * 0.75)
    base = mix(base, solid(n, rgb("#8a8590")), tide * (1 - wet) * 0.5)
    t.albedo = base * (0.92 + 0.14 * hf[..., None])
    t.height = np.clip(0.5 + rip * 0.12 * (1 - wet) + rip2 * 0.05 - wet * 0.12 + tide * 0.05 + hf * 0.04, 0, 1)
    # damp rather than mirror-smooth: the standing brine (the game's liquid surfaces) does the mirroring
    t.rough = np.clip(0.62 - wet * 0.36 + tide * 0.2 + hf * 0.08, 0.24, 1)
    t.normal_strength = 3.2


@tex("cv_crust")
def cv_crust(t):
    """Bright mineral precipitates (the Rift of Mirrors, the brine margins): polygonal salt plates with raised
    ridged rims, chalky white to pale cream, glinting crystal faces."""
    n = t.n
    lf, mf, hf = fbm(n, 2.4, 1221), fbm(n, 1.6, 1222, fmin=5), fbm(n, 0.6, 1223, fmin=60)
    f1, f2, ids = voronoi(n, 110, 1224)
    rim = smoothstep(0.05, 0.0, f2 - f1)
    f1c, f2c, idc = voronoi(n, 5000, 1225)
    glint = smoothstep(0.18, 0.04, f1c) * smoothstep(0.8, 0.95, cell_random(idc, 1226))
    r = cell_random(ids, 1227)
    base = mix(solid(n, rgb("#cfc9bf")), solid(n, rgb("#ece8e1")), _norm_(r * 0.5 + lf * 0.5))
    base = mix(base, solid(n, rgb("#e6dbbd")), smoothstep(0.6, 0.85, mf) * 0.45)
    base = mix(base, solid(n, rgb("#fbfaf7")), rim * 0.7 + glint * 0.6)
    t.albedo = base * (0.9 + 0.12 * hf[..., None])
    t.height = np.clip(0.45 + r * 0.1 + rim * 0.4 + glint * 0.1 + hf * 0.08, 0, 1)
    t.rough = np.clip(0.6 - glint * 0.4 + hf * 0.15, 0, 1)
    t.normal_strength = 7.0


@tex("cv_redglass")
def cv_redglass(t):
    """Redglass Basin's crust: glassy red-orange evaporite over dark iron-rich mud, veined darker, smooth and
    reflective with small gas bubbles."""
    n = t.n
    lf, mf, hf = fbm(n, 2.4, 1231), fbm(n, 1.5, 1232, fmin=6), fbm(n, 0.6, 1233, fmin=50)
    vein = smoothstep(0.06, 0.0, np.abs(fbm(n, 2.2, 1234, fmin=2) - 0.5)) * 0.9
    f1, f2, ids = voronoi(n, 3000, 1235)
    bub = smoothstep(0.25, 0.08, f1) * smoothstep(0.75, 0.9, cell_random(ids, 1236))
    base = mix(solid(n, rgb("#8a2c16")), solid(n, rgb("#d2622c")), _norm_(lf * 0.7 + mf * 0.3))
    base = mix(base, solid(n, rgb("#e8874a")), smoothstep(0.65, 0.9, mf) * 0.4)
    base = mix(base, solid(n, rgb("#3a140d")), vein * 0.8)
    base = base * (1 - bub[..., None] * 0.35)
    t.albedo = base
    t.height = np.clip(0.55 + lf * 0.1 - vein * 0.25 - bub * 0.2 + hf * 0.04, 0, 1)
    t.rough = np.clip(0.14 + hf * 0.1 + vein * 0.3, 0, 1)
    t.normal_strength = 3.5


@tex("cv_rock")
def cv_rock(t):
    """Cindervale's spires and cliffs: blue-black basalt glass and dark grey lava rock, conchoidal fracture facets,
    faint flow strata, dusty rose in the hollows."""
    n = t.n
    u, v = grid_uv(n)
    lf, mf, hf = fbm(n, 2.4, 1241), fbm(n, 1.5, 1242, fmin=5), fbm(n, 0.6, 1243, fmin=50)
    w = fbm(n, 2.2, 1244)
    strata = 0.5 + 0.5 * np.sin((v * 7 + w * 2.0) * math.tau)
    f1, f2, ids = voronoi(n, 180, 1245)
    crack = smoothstep(0.035, 0.0, f2 - f1)
    facet = cell_random(ids, 1246)
    crack = crack * smoothstep(0.35, 0.6, fbm(n, 2.0, 1247, fmin=2))
    base = mix(solid(n, rgb("#232733")), solid(n, rgb("#454b5c")), _norm_(facet * 0.2 + lf * 0.5 + mf * 0.3))
    base = mix(base, solid(n, rgb("#151821")), smoothstep(0.7, 0.95, strata) * 0.4)
    base = mix(base, solid(n, rgb("#7d6568")), smoothstep(0.62, 0.85, mf) * 0.25)
    base = base * (0.84 + 0.28 * hf[..., None]) * (1 - crack[..., None] * 0.35)
    t.albedo = base
    t.height = np.clip(facet * 0.35 + strata * 0.15 + mf * 0.3 + hf * 0.1 - crack * 0.35, 0, 1)
    t.rough = np.clip(0.62 + hf * 0.2 - smoothstep(0.75, 0.95, facet) * 0.35, 0, 1)
    t.normal_strength = 8.0


# ============================================================================= VERDANTIS (Part 2, IMAGES 25-26)
@tex("vd_moss")
def vd_moss(t):
    """Verdantis's ground mat (IMAGE 26): dense dark blue-green moss and fine grass, paler tips catching the mist's
    light, dark wet gaps between the cushions."""
    n = t.n
    lf, mf, hf = fbm(n, 2.6, 1301), fbm(n, 1.5, 1302, fmin=6), fbm(n, 0.6, 1303, fmin=56)
    blades = fbm(n, 0.6, 1304, fmin=80, aniso=(1.0, 0.35))
    f1, f2, ids = voronoi(n, 700, 1305)
    cush = smoothstep(0.6, 0.05, f1)
    r = cell_random(ids, 1306)
    base = mix(solid(n, rgb("#17302b")), solid(n, rgb("#2a5246")), _norm_(r * 0.5 + lf * 0.5))
    base = mix(base, solid(n, rgb("#5e8f73")), smoothstep(0.62, 0.9, blades * 0.6 + cush * 0.4) * 0.45)
    base = mix(base, solid(n, rgb("#0b1715")), (1 - cush) * 0.55)
    t.albedo = base * (0.85 + 0.3 * mf[..., None])
    t.height = np.clip(cush * 0.55 + blades * 0.3 + mf * 0.15, 0, 1)
    t.rough = np.clip(0.72 + hf * 0.15 - (1 - cush) * 0.25, 0, 1)
    t.normal_strength = 7.0


@tex("vd_mud")
def vd_mud(t):
    """Black peat mud of the marsh margins: near-black and glossy where it is wet, a little paler and duller on the
    raised crumbs, small sunk pebbles, a film of standing water in the hollows."""
    n = t.n
    lf, mf, hf = fbm(n, 2.4, 1311), fbm(n, 1.5, 1312, fmin=6), fbm(n, 0.6, 1313, fmin=50)
    f1, f2, ids = voronoi(n, 2200, 1314)
    peb = smoothstep(0.35, 0.1, f1) * smoothstep(0.7, 0.9, cell_random(ids, 1315))
    wet = smoothstep(0.42, 0.6, lf * 0.7 + mf * 0.3)
    base = mix(solid(n, rgb("#1a1f1c")), solid(n, rgb("#2b302a")), _norm_(mf))
    base = mix(base, solid(n, rgb("#0a0d0c")), wet * 0.7)
    base = mix(base, solid(n, rgb("#4a4c46")), peb * 0.6)
    t.albedo = base * (0.9 + 0.16 * hf[..., None])
    t.height = np.clip(0.5 + mf * 0.25 - wet * 0.2 + peb * 0.3 + hf * 0.05, 0, 1)
    t.rough = np.clip(0.6 - wet * 0.45 + hf * 0.1, 0.08, 1)
    t.normal_strength = 4.5


@tex("vd_roots")
def vd_roots(t):
    """Root mats: interwoven olive-brown and grey root strands over dark peat, fallen dark fronds."""
    n = t.n
    lf, mf, hf = fbm(n, 2.4, 1321), fbm(n, 1.5, 1322, fmin=6), fbm(n, 0.6, 1323, fmin=50)
    s1 = smoothstep(0.08, 0.0, np.abs(fbm(n, 1.6, 1324, fmin=4, aniso=(1.0, 0.25)) - 0.5))
    s2 = smoothstep(0.07, 0.0, np.abs(fbm(n, 1.6, 1325, fmin=4, aniso=(0.3, 1.0)) - 0.5))
    s3 = smoothstep(0.06, 0.0, np.abs(fbm(n, 1.8, 1326, fmin=6) - 0.5))
    root = np.clip(s1 + s2 * 0.8 + s3 * 0.6, 0, 1)
    base = mix(solid(n, rgb("#121512")), solid(n, rgb("#22261f")), _norm_(mf))
    rootc = mix(solid(n, rgb("#4a4630")), solid(n, rgb("#6e6a52")), _norm_(lf))
    base = mix(base, rootc, root * 0.9)
    base = mix(base, solid(n, rgb("#1f3a2e")), smoothstep(0.65, 0.85, hf) * (1 - root) * 0.5)
    t.albedo = base
    t.height = np.clip(root * 0.7 + mf * 0.2 + hf * 0.08, 0, 1)
    t.rough = np.clip(0.7 + hf * 0.15 - (1 - root) * 0.2, 0, 1)
    t.normal_strength = 8.0


@tex("vd_spore")
def vd_spore(t):
    """Lumen Glen's floor: dark teal-black soil dusted with glowing spores, pale yellow and cyan specks clustered in
    drifts, tiny caps."""
    n = t.n
    lf, mf, hf = fbm(n, 2.4, 1331), fbm(n, 1.4, 1332, fmin=6), fbm(n, 0.6, 1333, fmin=50)
    f1, f2, ids = voronoi(n, 5000, 1334)
    r = cell_random(ids, 1335)
    drift = smoothstep(0.5, 0.75, mf)
    speck = smoothstep(0.22, 0.05, f1) * smoothstep(0.55, 0.85, r) * (0.3 + 0.7 * drift)
    yel = speck * (r > 0.72)
    cy = speck * (r <= 0.72)
    base = mix(solid(n, rgb("#0b1716")), solid(n, rgb("#16302c")), _norm_(lf))
    base = mix(base, solid(n, rgb("#e8e08a")), yel * 0.9)
    base = mix(base, solid(n, rgb("#7ff0dc")), cy * 0.8)
    t.albedo = base
    t.height = np.clip(0.45 + mf * 0.3 + speck * 0.25 + hf * 0.05, 0, 1)
    t.rough = np.clip(0.85 - speck * 0.3, 0, 1)
    t.normal_strength = 5.0


@tex("vd_rock")
def vd_rock(t):
    """Verdantis's stone: dark wet grey-green rock, rounded and weathered, moss in the hollows, pale lichen rosettes."""
    n = t.n
    lf, mf, hf = fbm(n, 2.4, 1341), fbm(n, 1.5, 1342, fmin=5), fbm(n, 0.6, 1343, fmin=50)
    f1, f2, ids = voronoi(n, 160, 1344)
    crack = smoothstep(0.03, 0.0, f2 - f1) * smoothstep(0.4, 0.6, fbm(n, 2.0, 1345, fmin=2))
    f1l, f2l, idl = voronoi(n, 1800, 1346)
    lich = smoothstep(0.3, 0.1, f1l) * smoothstep(0.8, 0.95, cell_random(idl, 1347))
    moss = smoothstep(0.55, 0.75, mf)
    base = mix(solid(n, rgb("#2a302e")), solid(n, rgb("#4b524e")), _norm_(lf))
    base = mix(base, solid(n, rgb("#22402f")), moss * 0.7)
    base = mix(base, solid(n, rgb("#a9b49a")), lich * 0.6)
    base = base * (0.88 + 0.2 * hf[..., None]) * (1 - crack[..., None] * 0.4)
    t.albedo = base
    t.height = np.clip(lf * 0.4 + mf * 0.3 + moss * 0.15 + hf * 0.1 - crack * 0.3, 0, 1)
    t.rough = np.clip(0.55 + hf * 0.2 + moss * 0.2, 0, 1)
    t.normal_strength = 7.0


# ============================================================================= NIVALITH (Part 2, section 24: original)
@tex("nv_ice")
def nv_ice(t):
    """Mirror Glacier: smooth glossy pale violet-blue ice, a network of fine sharp blue fractures under the surface,
    trapped air bubbles in faint layers, a few wind-polished frost streaks."""
    n = t.n
    u, v = grid_uv(n)
    lf, mf, hf = fbm(n, 2.6, 1401), fbm(n, 1.6, 1402, fmin=5), fbm(n, 0.6, 1403, fmin=50)
    f1, f2, ids = voronoi(n, 26, 1404)
    crack = smoothstep(0.016, 0.0, f2 - f1) * smoothstep(0.55, 0.72, fbm(n, 2.0, 1405, fmin=2))
    f1b, f2b, _ = voronoi(n, 420, 1406)
    fine = smoothstep(0.018, 0.0, f2b - f1b) * smoothstep(0.5, 0.7, fbm(n, 1.8, 1407, fmin=3))
    f1c, f2c, idc = voronoi(n, 6000, 1408)
    bub = smoothstep(0.2, 0.05, f1c) * smoothstep(0.6, 0.85, cell_random(idc, 1409)) * smoothstep(0.45, 0.7, mf)
    streak = smoothstep(0.62, 0.85, fbm(n, 1.6, 1410, fmin=3, aniso=(1.0, 0.2)))
    base = mix(solid(n, rgb("#9fa9d6")), solid(n, rgb("#c9cfee")), _norm_(lf * 0.7 + mf * 0.3))
    # fractures seen inside clear ice: a bright blue plane with a darker hairline at the surface
    base = mix(base, solid(n, rgb("#7d9ff0")), smoothstep(0.05, 0.0, f2 - f1) * smoothstep(0.55, 0.72, fbm(n, 2.0, 1405, fmin=2)) * 0.35)
    base = mix(base, solid(n, rgb("#4d6fd0")), crack * 0.45)
    base = mix(base, solid(n, rgb("#8fa6ec")), fine * 0.22)
    base = mix(base, solid(n, rgb("#eef0fb")), bub * 0.6 + streak * 0.35)
    t.albedo = base * (0.94 + 0.1 * hf[..., None])
    t.height = np.clip(0.55 + lf * 0.08 - crack * 0.3 - fine * 0.1 + streak * 0.05 + hf * 0.02, 0, 1)
    t.rough = np.clip(0.07 + hf * 0.06 + streak * 0.3 + bub * 0.1, 0.04, 1)
    t.normal_strength = 2.6


@tex("nv_crust")
def nv_crust(t):
    """The Salt Mirror's and the shelf's crust: white salt-and-frost plates with raised pressure-ridge rims, a faint
    lilac cast, sparkling crystal faces."""
    n = t.n
    lf, mf, hf = fbm(n, 2.4, 1411), fbm(n, 1.6, 1412, fmin=5), fbm(n, 0.6, 1413, fmin=60)
    f1, f2, ids = voronoi(n, 90, 1414)
    # pressure ridges of uneven height and width, broken in places; smaller plates inside the big ones
    rw = 0.02 + 0.07 * fbm(n, 1.4, 1418, fmin=4)
    rim = smoothstep(rw, 0.0, f2 - f1) * (0.35 + 0.65 * smoothstep(0.3, 0.6, fbm(n, 1.6, 1419, fmin=3)))
    f1s, f2s, _ = voronoi(n, 700, 1420)
    rim = np.maximum(rim, smoothstep(0.02, 0.0, f2s - f1s) * 0.35 * smoothstep(0.45, 0.7, mf))
    f1c, f2c, idc = voronoi(n, 7000, 1415)
    glint = smoothstep(0.2, 0.04, f1c) * smoothstep(0.82, 0.96, cell_random(idc, 1416))
    r = cell_random(ids, 1417)
    base = mix(solid(n, rgb("#d6d4e4")), solid(n, rgb("#f1f0f8")), _norm_(r * 0.4 + lf * 0.6))
    base = mix(base, solid(n, rgb("#c3bedb")), smoothstep(0.6, 0.85, mf) * 0.35)
    base = mix(base, solid(n, rgb("#ffffff")), rim * 0.32 + glint * 0.7)
    t.albedo = base * (0.93 + 0.1 * hf[..., None])
    t.height = np.clip(0.45 + r * 0.08 + rim * 0.22 + glint * 0.08 + hf * 0.08, 0, 1)
    t.rough = np.clip(0.42 - glint * 0.32 - (1 - rim) * 0.1 + hf * 0.15, 0.05, 1)
    t.normal_strength = 6.0


@tex("nv_sand")
def nv_sand(t):
    """Shiver Dunes: pale silica sand, off-white with a lilac cast, combed into fine wind ripples; dark glass grains
    gathered in the ripple troughs, bright glints of crystal."""
    n = t.n
    u, v = grid_uv(n)
    lf, mf, hf = fbm(n, 2.6, 1421), fbm(n, 1.5, 1422, fmin=6), fbm(n, 0.6, 1423, fmin=60)
    warp = fbm(n, 2.0, 1424)
    rip = 0.5 + 0.5 * np.sin((u * 30 + warp * 3.5) * math.tau)
    trough = smoothstep(0.25, 0.0, rip)
    f1, f2, ids = voronoi(n, 9000, 1425)
    grain = smoothstep(0.3, 0.08, f1)
    gr = cell_random(ids, 1426)
    dark = grain * smoothstep(0.75, 0.9, gr) * (0.3 + 0.7 * trough)
    glint = grain * smoothstep(0.96, 0.995, gr)
    base = mix(solid(n, rgb("#c9c0d2")), solid(n, rgb("#e6e0ea")), _norm_(lf * 0.6 + mf * 0.4))
    base = base * (0.9 + 0.12 * rip[..., None])
    base = mix(base, solid(n, rgb("#4a4258")), dark * 0.85)
    base = mix(base, solid(n, rgb("#ffffff")), glint * 0.8)
    t.albedo = base * (0.95 + 0.08 * hf[..., None])
    t.height = np.clip(rip * 0.35 + mf * 0.2 + hf * 0.08, 0, 1)
    t.rough = np.clip(0.82 + hf * 0.1 - glint * 0.6, 0, 1)
    t.normal_strength = 5.5


@tex("nv_scree")
def nv_scree(t):
    """The Scar's floor and the Halo's frost-darkened stone: purple-black obsidian and basalt gravel, glassy chips,
    white frost rime on the upper edges, dark wet patches where the vents' steam has frozen and thawed."""
    n = t.n
    lf, mf, hf = fbm(n, 2.4, 1431), fbm(n, 1.5, 1432, fmin=6), fbm(n, 0.6, 1433, fmin=50)
    f1, f2, ids = voronoi(n, 1400, 1434)
    stone = smoothstep(0.55, 0.15, f1)
    r = cell_random(ids, 1435)
    edge = smoothstep(0.08, 0.0, f2 - f1)
    rime = smoothstep(0.55, 0.85, fbm(n, 1.2, 1436, fmin=8)) * (0.4 + 0.6 * stone)
    base = mix(solid(n, rgb("#1b1822")), solid(n, rgb("#2f2a3a")), _norm_(r * 0.6 + lf * 0.4))
    base = mix(base, solid(n, rgb("#41385a")), smoothstep(0.8, 0.95, r) * stone * 0.6)
    base = mix(base, solid(n, rgb("#0f0e13")), (1 - stone) * 0.5)
    base = mix(base, solid(n, rgb("#d9dbe8")), rime * 0.75)
    t.albedo = base * (0.9 + 0.16 * hf[..., None]) * (1 - edge[..., None] * 0.3)
    t.height = np.clip(stone * 0.6 + r * 0.15 + mf * 0.15 + hf * 0.08 - edge * 0.2, 0, 1)
    t.rough = np.clip(0.42 + hf * 0.2 + rime * 0.35 - smoothstep(0.7, 0.9, r) * 0.25, 0, 1)
    t.normal_strength = 8.0


@tex("nv_rock")
def nv_rock(t):
    """Nivalith's cliffs (tinted in the game: obsidian purple-black in the Scar, blue ice on the shelf and in the
    fractures): a mid-grey glassy face of conchoidal fracture facets with sharp lighter edges, faint layering."""
    n = t.n
    u, v = grid_uv(n)
    lf, mf, hf = fbm(n, 2.4, 1441), fbm(n, 1.5, 1442, fmin=5), fbm(n, 0.6, 1443, fmin=50)
    w = fbm(n, 2.2, 1444)
    layer = 0.5 + 0.5 * np.sin((v * 6 + w * 1.8) * math.tau)
    f1, f2, ids = voronoi(n, 150, 1445)
    facet = cell_random(ids, 1446)
    edge = smoothstep(0.03, 0.0, f2 - f1)
    # conchoidal ripples: rings round each facet's origin
    conch = (0.5 + 0.5 * np.sin(f1 * 55 + facet * 6 + fbm(n, 1.6, 1447, fmin=3) * 9)) * smoothstep(0.4, 0.7, fbm(n, 2.0, 1448, fmin=2))
    base = mix(solid(n, rgb("#5a5c66")), solid(n, rgb("#8d909c")), _norm_(facet * 0.5 + lf * 0.42 + conch * 0.08))
    base = mix(base, solid(n, rgb("#41434c")), smoothstep(0.72, 0.95, layer) * 0.35)
    base = mix(base, solid(n, rgb("#c4c7d2")), edge * 0.55)
    t.albedo = base * (0.9 + 0.16 * hf[..., None])
    t.height = np.clip(facet * 0.35 + conch * 0.06 + layer * 0.12 + mf * 0.25 - edge * 0.2 + hf * 0.06, 0, 1)
    t.rough = np.clip(0.2 + hf * 0.15 + edge * 0.15 + smoothstep(0.6, 0.9, mf) * 0.2, 0.06, 1)
    t.normal_strength = 7.0


@tex("ice")
def ice(t):
    n = t.n
    lf, mf, hf = fbm(n, 2.6, 171), fbm(n, 1.8, 172, fmin=4), fbm(n, 1.0, 173, fmin=24)
    f1, f2, ids = voronoi(n, 45, 174)
    crack = smoothstep(0.06, 0.0, f2 - f1) * smoothstep(0.4, 0.6, fbm(n, 2.0, 177, fmin=2))
    f1c, f2c, _ = voronoi(n, 500, 175)
    fine = smoothstep(0.05, 0.0, f2c - f1c) * 0.5
    # flow ridges: dark dirt bands like the glacier surface in the reference
    band = _norm_(np.abs(fbm(n, 2.2, 176, aniso=(0.25, 1.0)) - 0.5))
    ridge = 1 - smoothstep(0.0, 0.12, band)
    h = np.clip(lf * 0.5 + mf * 0.3 + hf * 0.1 - crack * 0.35 - fine * 0.1 + ridge * 0.1, 0, 1)
    base = mix(solid(n, rgb("#8f9499")), solid(n, rgb("#dfe3e6")), _norm_(h))
    base = mix(base, solid(n, rgb("#5d6064")), ridge * 0.55)
    base = base * (1 - crack[..., None] * 0.6) * (1 - fine[..., None] * 0.3)
    t.albedo = base
    t.height = h
    t.rough = np.clip(0.55 + hf * 0.25 + ridge * 0.2 - smoothstep(0.6, 0.9, lf) * 0.25, 0, 1)
    t.normal_strength = 9.0


@tex("snow")
def snow(t):
    n = t.n
    lf, mf, hf = fbm(n, 2.8, 181), fbm(n, 1.9, 182, fmin=4), fbm(n, 0.6, 183, fmin=40)
    u, v = grid_uv(n)
    sast = _norm_(fbm(n, 2.0, 184, aniso=(0.3, 1.0)))
    base = tone(solid(n, rgb("#d7dade")), lf, 0.12)
    base = mix(base, solid(n, rgb("#a9adb2")), smoothstep(0.55, 0.9, sast) * 0.35)
    t.albedo = base * (0.96 + 0.08 * hf[..., None])
    t.height = np.clip(lf * 0.5 + sast * 0.35 + hf * 0.06, 0, 1)
    t.rough = np.clip(0.8 + hf * 0.15, 0, 1)
    t.normal_strength = 5.0


# ============================================================================= METAL / PAINT
@tex("metal_painted")
def metal_painted(t):
    """Neutral light paint over steel. Tint with material colour. Scratches expose metal."""
    n = t.n
    lf, mf, hf = fbm(n, 2.6, 201), fbm(n, 1.8, 202, fmin=5), fbm(n, 0.6, 203, fmin=40)
    sc = np.clip(scratches(n, 260, 204, length=(0.01, 0.14)) * 1.2, 0, 1)
    chip = smoothstep(0.74, 0.78, fbm(n, 1.2, 205, fmin=8))
    expose = np.clip(sc * 0.8 + chip, 0, 1)
    paint = tone(solid(n, rgb("#e6e6e6")), lf, 0.1) * (0.97 + 0.06 * hf[..., None])
    dirt = smoothstep(0.5, 0.9, mf) * 0.5 + smoothstep(0.55, 0.95, streaks(n, 206)) * 0.4
    paint = mix(paint, paint * rgb("#a89c88"), np.clip(dirt, 0, 1) * 0.6)
    metal = solid(n, rgb("#77777a")) * (0.85 + 0.3 * hf[..., None])
    t.albedo = mix(paint, metal, expose)
    t.height = np.clip(0.55 + (hf - 0.5) * 0.05 - expose * 0.12 + (mf - 0.5) * 0.04, 0, 1)
    t.rough = np.clip(0.5 + dirt * 0.3 - expose * 0.12 + hf * 0.08, 0, 1)
    t.metal = expose * 0.9
    t.normal_strength = 2.5


@tex("metal_bare")
def metal_bare(t):
    n = t.n
    br = fbm(n, 0.9, 211, fmin=10, aniso=(1.0, 0.012))
    lf = fbm(n, 2.6, 212)
    sc = scratches(n, 120, 213, length=(0.02, 0.2))
    spots = smoothstep(0.7, 0.9, fbm(n, 1.6, 214, fmin=4))
    base = tone(solid(n, rgb("#c2c4c6")), br, 0.25)
    base = tone(base, lf, 0.12)
    base = mix(base, solid(n, rgb("#8b877f")), spots * 0.5)
    t.albedo = base * (1 + sc[..., None] * 0.15)
    t.height = np.clip(0.5 + (br - 0.5) * 0.12 - sc * 0.1, 0, 1)
    t.rough = np.clip(0.34 + br * 0.14 + spots * 0.3 + sc * 0.1, 0, 1)
    t.metal = np.clip(1 - spots * 0.5, 0, 1)
    t.normal_strength = 2.0


@tex("metal_dark")
def metal_dark(t):
    n = t.n
    lf, hf = fbm(n, 2.6, 221), fbm(n, 0.6, 222, fmin=40)
    sc = scratches(n, 200, 223, length=(0.01, 0.16))
    wear = smoothstep(0.6, 0.85, fbm(n, 1.6, 224, fmin=4))
    base = tone(solid(n, rgb("#3c3d40")), lf, 0.3) * (0.92 + 0.16 * hf[..., None])
    base = mix(base, solid(n, rgb("#8d8e90")), np.clip(sc * 0.7 + wear * 0.15, 0, 1))
    dust = smoothstep(0.5, 0.9, fbm(n, 2.2, 225))
    base = mix(base, solid(n, rgb("#6e675b")), dust * 0.25)
    t.albedo = base
    t.height = np.clip(0.5 + (hf - 0.5) * 0.06 - sc * 0.1, 0, 1)
    t.rough = np.clip(0.52 + dust * 0.25 - sc * 0.15 + hf * 0.08, 0, 1)
    t.metal = np.clip(0.75 + sc * 0.25 - dust * 0.3, 0, 1)
    t.normal_strength = 2.0


@tex("rust")
def rust(t):
    n = t.n
    lf, mf, hf = fbm(n, 2.4, 231), fbm(n, 1.5, 232, fmin=5), fbm(n, 0.7, 233, fmin=30)
    m = _norm_(lf * 0.5 + mf * 0.5)
    r1 = mix(solid(n, rgb("#5a2f1a")), solid(n, rgb("#a05a2a")), mf)
    r2 = mix(r1, solid(n, rgb("#c98a4a")), smoothstep(0.6, 0.9, hf) * 0.5)
    paint = tone(solid(n, rgb("#d5d3cc")), fbm(n, 2.6, 234), 0.15)
    pm = smoothstep(0.52, 0.58, m + (hf - 0.5) * 0.15)
    streak = smoothstep(0.5, 0.9, streaks(n, 235))
    paint = mix(paint, solid(n, rgb("#9a5a30")), streak * 0.55)
    t.albedo = mix(r2, paint, pm)
    t.height = np.clip(0.4 + pm * 0.15 + (hf - 0.5) * 0.3 * (1 - pm), 0, 1)
    t.rough = np.clip(0.9 - pm * 0.3 + hf * 0.08, 0, 1)
    t.metal = (1 - pm) * 0.25
    t.normal_strength = 5.0


@tex("corrugated")
def corrugated(t):
    n = t.n
    u, v = grid_uv(n)
    wave = 0.5 + 0.5 * np.sin(u * math.tau * 13)
    lf, hf = fbm(n, 2.6, 241), fbm(n, 0.6, 242, fmin=40)
    rustm = smoothstep(0.55, 0.8, fbm(n, 1.8, 243, fmin=3) * 0.6 + streaks(n, 244) * 0.4)
    base = tone(solid(n, rgb("#aeb1b3")), lf, 0.2) * (0.94 + 0.12 * hf[..., None])
    base = mix(base, mix(solid(n, rgb("#6b3b20")), solid(n, rgb("#a2622f")), hf), rustm * 0.85)
    t.albedo = base * (0.8 + 0.2 * wave[..., None])
    t.height = wave * 0.9 + hf * 0.05
    t.rough = np.clip(0.45 + rustm * 0.45 + hf * 0.08, 0, 1)
    t.metal = np.clip(0.9 - rustm * 0.8, 0, 1)
    t.normal_strength = 10.0


@tex("tread_plate")
def tread_plate(t):
    n = t.n
    u, v = grid_uv(n)
    k = 12
    h = np.zeros((n, n))
    for ox, oy, ang in ((0.0, 0.0, 0.6), (0.5, 0.5, -0.6)):
        cu, cv = ((u * k + ox) % 1.0) - 0.5, ((v * k + oy) % 1.0) - 0.5
        ru = cu * math.cos(ang) - cv * math.sin(ang)
        rv = cu * math.sin(ang) + cv * math.cos(ang)
        d = np.sqrt((ru / 0.34) ** 2 + (rv / 0.09) ** 2)
        h = np.maximum(h, 1 - smoothstep(0.75, 1.0, d))
    hf, lf = fbm(n, 0.6, 251, fmin=40), fbm(n, 2.6, 252)
    wear = smoothstep(0.45, 0.8, lf)
    base = tone(solid(n, rgb("#7d7f82")), lf, 0.25) * (0.93 + 0.14 * hf[..., None])
    base = mix(base, solid(n, rgb("#b9bbbe")), h * (0.35 + wear * 0.4))
    grime = (1 - h) * smoothstep(0.4, 0.8, fbm(n, 2.0, 253))
    base = mix(base, solid(n, rgb("#4b463e")), grime * 0.5)
    t.albedo = base
    t.height = h * 0.8 + hf * 0.04
    t.rough = np.clip(0.5 - h * 0.15 + grime * 0.35, 0, 1)
    t.metal = np.clip(0.9 - grime * 0.5, 0, 1)
    t.normal_strength = 7.0


@tex("grating", 512)
def grating(t):
    n = t.n
    u, v = grid_uv(n)
    k = 16
    bu = np.abs(((u * k) % 1.0) - 0.5)
    bv = np.abs(((v * (k / 4)) % 1.0) - 0.5)
    bar = np.maximum(smoothstep(0.34, 0.38, bu), smoothstep(0.44, 0.46, bv))
    hf = fbm(n, 0.6, 261, fmin=20)
    t.albedo = tone(solid(n, rgb("#5d5f62")), hf, 0.3)
    t.alpha = bar
    t.height = bar * 0.8
    t.rough = np.clip(0.55 + hf * 0.2, 0, 1)
    t.metal = np.ones((n, n)) * 0.85
    t.normal_strength = 4.0


@tex("chainlink", 512)
def chainlink(t):
    n = t.n
    u, v = grid_uv(n)
    k = 14
    a = np.abs((((u + v) * k) % 1.0) - 0.5)
    b = np.abs((((u - v) * k) % 1.0) - 0.5)
    wire = np.maximum(1 - smoothstep(0.035, 0.07, a), 1 - smoothstep(0.035, 0.07, b))
    t.albedo = tone(solid(n, rgb("#8d9092")), fbm(n, 1.5, 271), 0.3)
    t.alpha = wire
    t.height = wire
    t.rough = np.ones((n, n)) * 0.5
    t.metal = np.ones((n, n)) * 0.9
    t.normal_strength = 3.0


# ============================================================================= RUBBER / PLASTIC / FABRIC
@tex("tire_tread", 512)
def tire_tread(t):
    """Agricultural lug tread. U runs around the circumference, V across the width."""
    n = t.n
    u, v = grid_uv(n)
    k = 8
    vv = np.abs(v - 0.5) * 2.0
    lug_u = ((u * k + vv * 0.9) % 1.0)
    lug = smoothstep(0.0, 0.06, lug_u) * (1 - smoothstep(0.42, 0.48, lug_u))
    lug *= smoothstep(0.04, 0.1, vv) + (1 - smoothstep(0.0, 0.05, vv)) * 0.0
    lug *= 1 - smoothstep(0.9, 0.98, vv)
    hf = fbm(n, 0.7, 281, fmin=20)
    mud = smoothstep(0.45, 0.8, fbm(n, 2.0, 282)) * (1 - lug * 0.6)
    base = tone(solid(n, rgb("#262626")), hf, 0.3)
    base = mix(base, solid(n, rgb("#6e6250")), mud * 0.75)
    t.albedo = base
    t.height = lug * 0.9 + hf * 0.05
    t.rough = np.clip(0.85 + mud * 0.1, 0, 1)
    t.normal_strength = 12.0


@tex("rubber", 512)
def rubber(t):
    n = t.n
    hf, lf = fbm(n, 0.8, 291, fmin=20), fbm(n, 2.6, 292)
    dust = smoothstep(0.45, 0.9, fbm(n, 2.0, 293))
    base = tone(solid(n, rgb("#2b2b2c")), lf, 0.3) * (0.9 + 0.2 * hf[..., None])
    t.albedo = mix(base, solid(n, rgb("#6b6253")), dust * 0.45)
    t.height = 0.5 + (hf - 0.5) * 0.2
    t.rough = np.clip(0.8 + dust * 0.15, 0, 1)
    t.normal_strength = 2.0


@tex("floor_stud", 512)
def floor_stud(t):
    n = t.n
    u, v = grid_uv(n)
    k = 16
    cu, cv = ((u * k) % 1.0) - 0.5, ((v * k) % 1.0) - 0.5
    d = np.sqrt(cu * cu + cv * cv)
    stud = 1 - smoothstep(0.24, 0.32, d)
    dome = np.sqrt(np.clip(1 - (d / 0.32) ** 2, 0, 1)) * stud
    hf = fbm(n, 0.7, 301, fmin=20)
    grime = smoothstep(0.5, 0.85, fbm(n, 2.0, 302)) * (1 - stud * 0.7)
    base = tone(solid(n, rgb("#1f2022")), hf, 0.3)
    base = mix(base, solid(n, rgb("#3a3b3d")), stud * 0.45)
    base = mix(base, solid(n, rgb("#565046")), grime * 0.4)
    t.albedo = base
    t.height = dome * 0.9 + hf * 0.03
    t.rough = np.clip(0.72 - stud * 0.12 + grime * 0.2, 0, 1)
    t.normal_strength = 10.0


@tex("deck_grid")
def deck_grid(t):
    """Spacecraft deck covering (references 11, 14, 15): charcoal rubber with a fine grid of raised square pads,
    worn paler along the walkways."""
    n = t.n
    u, v = grid_uv(n)
    k = 24
    cu, cv = ((u * k) % 1.0) - 0.5, ((v * k) % 1.0) - 0.5
    pad = (1 - smoothstep(0.30, 0.36, np.abs(cu))) * (1 - smoothstep(0.30, 0.36, np.abs(cv)))
    hf, lf = fbm(n, 0.7, 431, fmin=20), fbm(n, 2.6, 432)
    wear = smoothstep(0.45, 0.85, fbm(n, 1.6, 433, fmin=2))
    grime = smoothstep(0.55, 0.9, fbm(n, 2.2, 434)) * (1 - pad * 0.6)
    base = tone(solid(n, rgb("#3b3d40")), lf, 0.18) * (0.92 + 0.12 * hf[..., None])
    base = mix(base, solid(n, rgb("#55585b")), pad * (0.35 + 0.35 * wear))
    base = mix(base, solid(n, rgb("#4e483f")), grime * 0.35)
    t.albedo = base * (0.82 + 0.18 * pad[..., None])
    t.height = np.clip(pad * 0.7 + hf * 0.04, 0, 1)
    t.rough = np.clip(0.78 - pad * wear * 0.18 + grime * 0.12, 0, 1)
    t.normal_strength = 6.0


@tex("plastic_panel")
def plastic_panel(t):
    n = t.n
    hf, lf = fbm(n, 0.4, 311, fmin=60), fbm(n, 2.6, 312)
    sc = scratches(n, 160, 313, length=(0.01, 0.1))
    scuff = smoothstep(0.62, 0.85, fbm(n, 1.6, 314, fmin=4))
    grime = smoothstep(0.5, 0.9, fbm(n, 2.3, 315)) * 0.6 + smoothstep(0.6, 0.95, streaks(n, 316)) * 0.3
    base = tone(solid(n, rgb("#e2e0da")), lf, 0.08) * (0.97 + 0.06 * hf[..., None])
    base = mix(base, base * rgb("#a79d8b"), np.clip(grime, 0, 1) * 0.55)
    base = mix(base, solid(n, rgb("#f3f2ee")), sc * 0.3)
    t.albedo = base
    t.height = np.clip(0.5 + (hf - 0.5) * 0.08 - sc * 0.08, 0, 1)
    t.rough = np.clip(0.48 + scuff * 0.25 + grime * 0.2 + hf * 0.06, 0, 1)
    t.normal_strength = 1.6


@tex("fabric", 512)
def fabric(t):
    n = t.n
    u, v = grid_uv(n)
    k = 64
    wu = 0.5 + 0.5 * np.sin(u * math.tau * k)
    wv = 0.5 + 0.5 * np.sin(v * math.tau * k)
    chk = ((np.floor(u * k) + np.floor(v * k)) % 2)
    weave = np.where(chk > 0, wu, wv)
    hf, lf = fbm(n, 0.8, 321, fmin=30), fbm(n, 2.6, 322)
    wr = fbm(n, 2.2, 323, fmin=2)
    base = tone(solid(n, rgb("#d8d6d0")), lf, 0.15) * (0.82 + 0.25 * weave[..., None]) * (0.95 + 0.1 * hf[..., None])
    stain = smoothstep(0.55, 0.9, fbm(n, 2.4, 324))
    t.albedo = mix(base, base * rgb("#a99f8c"), stain * 0.45)
    t.height = np.clip(weave * 0.35 + wr * 0.5, 0, 1)
    t.rough = np.clip(0.9 + hf * 0.08, 0, 1)
    t.normal_strength = 4.0


@tex("leather_ribbed", 512)
def leather_ribbed(t):
    n = t.n
    u, v = grid_uv(n)
    ribs = 10
    lv = (v * ribs) % 1.0
    rib = np.sqrt(np.clip(1 - ((lv - 0.5) * 2.0) ** 2, 0, 1))
    f1, f2, ids = voronoi(n, 4000, 331)
    pore = smoothstep(0.1, 0.0, f2 - f1)
    lf, hf = fbm(n, 2.6, 332), fbm(n, 0.8, 333, fmin=30)
    wear = smoothstep(0.5, 0.85, fbm(n, 2.0, 334)) * rib
    base = tone(solid(n, rgb("#d9d4d2")), lf, 0.18) * (0.6 + 0.4 * rib[..., None])
    base = mix(base, solid(n, rgb("#f1eeec")), wear * 0.35)
    t.albedo = base * (1 - pore[..., None] * 0.2)
    t.height = np.clip(rib * 0.8 - pore * 0.06 + hf * 0.03, 0, 1)
    t.rough = np.clip(0.55 - wear * 0.15 + hf * 0.1, 0, 1)
    t.normal_strength = 7.0


@tex("padding")
def padding(t):
    """Quilted padded wall panels, 8 x 8 squares per tile. Neutral; tint with colour."""
    n = t.n
    u, v = grid_uv(n)
    k = 8
    cu, cv = ((u * k) % 1.0) - 0.5, ((v * k) % 1.0) - 0.5
    pil = np.clip(1 - (np.abs(cu) * 2) ** 2.6, 0, 1) * np.clip(1 - (np.abs(cv) * 2) ** 2.6, 0, 1)
    pil = pil ** 0.45
    seam = 1 - smoothstep(0.0, 0.035, np.minimum(0.5 - np.abs(cu), 0.5 - np.abs(cv)))
    hf, lf = fbm(n, 0.8, 341, fmin=40), fbm(n, 2.6, 342)
    wk = fbm(n, 1.8, 343, fmin=6)
    grime = smoothstep(0.5, 0.9, fbm(n, 2.2, 344))
    base = tone(solid(n, rgb("#dcdad5")), lf, 0.14) * (0.9 + 0.12 * hf[..., None])
    base = mix(base, base * rgb("#9c9588"), grime * 0.4)
    t.albedo = base * (0.8 + 0.2 * pil[..., None]) * (1 - seam[..., None] * 0.22)
    t.height = np.clip(pil * 0.85 + (wk - 0.5) * 0.08, 0, 1)
    t.rough = np.clip(0.86 + hf * 0.1, 0, 1)
    t.normal_strength = 7.0


@tex("pod_paint")
def pod_paint(t):
    """The hypersleep pods' worn white paint (film prop finish): off-white enamel over steel, black scuffs and
    rub marks, fine scratches, small dark chips and a grey haze of handling grime."""
    n = t.n
    lf, mf, hf = fbm(n, 2.6, 901), fbm(n, 1.8, 902, fmin=4), fbm(n, 0.7, 903, fmin=40)
    paint = tone(solid(n, rgb("#dddbd5")), lf, 0.08) * (0.975 + 0.05 * hf[..., None])
    # handling grime: soft grey patches, a little warmer where it collects
    grime = smoothstep(0.48, 0.92, fbm(n, 2.1, 904, fmin=2)) * 0.55 + smoothstep(0.6, 0.95, streaks(n, 905)) * 0.25
    paint = mix(paint, paint * rgb("#a7a49c"), np.clip(grime, 0, 1) * 0.55)
    # black rub marks (boots, trolleys): short, soft, mostly horizontal smears
    rub = np.clip(scratches(n, 70, 906, length=(0.02, 0.09), width=4, angle=0.0, angle_spread=0.7, blur_sigma=2.2) * 1.4, 0, 1)
    rub = rub * smoothstep(0.35, 0.65, fbm(n, 1.6, 907, fmin=3))
    paint = mix(paint, solid(n, rgb("#3a3a3c")), rub * 0.55)
    # fine scratches: lighter where the enamel is scored, darker where they reach the primer
    sc = np.clip(scratches(n, 420, 908, length=(0.006, 0.07)) * 1.3, 0, 1)
    paint = mix(paint, solid(n, rgb("#8e8d89")), sc * 0.45)
    # chips down to dark primer and steel
    chip = smoothstep(0.78, 0.82, fbm(n, 1.1, 909, fmin=14)) + smoothstep(0.86, 0.9, white(n, 910) * 0.25 + fbm(n, 0.9, 911, fmin=30) * 0.75)
    chip = np.clip(chip, 0, 1)
    paint = mix(paint, solid(n, rgb("#2d2e30")), chip * 0.85)
    t.albedo = paint
    t.height = np.clip(0.6 + (hf - 0.5) * 0.04 - sc * 0.08 - chip * 0.2 + (mf - 0.5) * 0.03, 0, 1)
    t.rough = np.clip(0.42 + grime * 0.25 + rub * 0.15 + sc * 0.1 + chip * 0.2 + hf * 0.05, 0, 1)
    t.metal = chip * 0.35
    t.normal_strength = 3.0


@tex("quilt")
def quilt(t):
    """Diamond-quilted black vinyl (the pods' padded band): 4 x 6 diamonds per tile (wider than tall), stitched
    seams with visible stitches, puffy cells with a soft vinyl sheen and dust in the seams."""
    n = t.n
    u, v = grid_uv(n)
    ku, kv = 4, 6
    a, b = u * ku + v * kv, u * ku - v * kv
    fa, fb = (a % 1.0) - 0.5, (b % 1.0) - 0.5
    pil = np.clip(1 - (np.abs(fa) * 2) ** 3.0, 0, 1) * np.clip(1 - (np.abs(fb) * 2) ** 3.0, 0, 1)
    pil = pil ** 0.4
    d = np.minimum(0.5 - np.abs(fa), 0.5 - np.abs(fb))
    seam = 1 - smoothstep(0.0, 0.045, d)
    # stitches: dashes along the seams
    along = np.where(0.5 - np.abs(fa) < 0.5 - np.abs(fb), b, a)
    stitch = seam * smoothstep(0.25, 0.4, np.abs(((along * 9.0) % 1.0) - 0.5)) * (1 - smoothstep(0.012, 0.03, d))
    hf, lf = fbm(n, 0.8, 921, fmin=40), fbm(n, 2.4, 922)
    wr = fbm(n, 1.6, 923, fmin=10)
    base = tone(solid(n, rgb("#1b1c1f")), lf, 0.25) * (0.75 + 0.4 * pil[..., None])
    dust = smoothstep(0.45, 0.85, fbm(n, 2.0, 924, fmin=3)) * (0.3 + 0.7 * seam)
    base = mix(base, solid(n, rgb("#5d5b57")), dust * 0.35)
    base = mix(base, solid(n, rgb("#4a4b4f")), stitch * 0.6)
    t.albedo = base * (1 - seam[..., None] * 0.35)
    t.height = np.clip(pil * 0.8 + (wr - 0.5) * 0.06 - stitch * 0.05, 0, 1)
    t.rough = np.clip(0.38 + (1 - pil) * 0.3 + dust * 0.25 + hf * 0.06, 0, 1)
    t.normal_strength = 6.0


@tex("film")
def film(t):
    """Crumpled clear plastic film (the pods' cellophane wrap): flat facets meeting at sharp creases, three scales
    of crumpling over soft folds. Each facet of a (periodic) Voronoi layer is tilted at random; the tilts of the
    layers add up into the normal map directly. Colourless; the material makes it transparent."""
    n = t.n
    folds = fbm(n, 3.2, 931, fmin=2, fmax=10)
    gx = (np.roll(folds, -1, 1) - np.roll(folds, 1, 1)) * n * 0.02
    gy = (np.roll(folds, -1, 0) - np.roll(folds, 1, 0)) * n * 0.02
    edges = np.zeros((n, n))
    for k, (cells, amp) in enumerate(((22, 0.34), (90, 0.24), (330, 0.14))):
        f1, f2, ids = voronoi(n, cells, 940 + k, jitter=1.0)
        gx += blur((cell_random(ids, 950 + k) - 0.5) * 2 * amp, 0.7)
        gy += blur((cell_random(ids, 960 + k) - 0.5) * 2 * amp, 0.7)
        edges += (1 - smoothstep(0.0, 0.05, f2 - f1)) * amp
    l = np.sqrt(gx * gx + gy * gy + 1.0)
    t.normal = np.stack([-gx / l * 0.5 + 0.5, gy / l * 0.5 + 0.5, 1.0 / l * 0.5 + 0.5], -1)
    t.albedo = solid(n, rgb("#f2f5f6")) * (0.95 + 0.05 * folds[..., None])
    t.height = np.clip(folds * 0.6 + edges * 0.2, 0, 1)
    t.ao = np.ones((n, n))
    t.rough = np.clip(0.05 + edges * 0.35, 0, 1)


@tex("canvas_bag", 512)
def canvas_bag(t):
    n = t.n
    u, v = grid_uv(n)
    k = 90
    weave = 0.5 + 0.25 * np.sin(u * math.tau * k) + 0.25 * np.sin(v * math.tau * k)
    wr = fbm(n, 2.0, 351, fmin=2)
    cre = np.abs(fbm(n, 1.8, 352, fmin=3) - 0.5) * 2
    crease = 1 - smoothstep(0.0, 0.08, cre)
    lf = fbm(n, 2.6, 353)
    grime = smoothstep(0.5, 0.9, fbm(n, 2.2, 354))
    base = tone(solid(n, rgb("#d6d3ca")), lf, 0.14) * (0.88 + 0.16 * weave[..., None])
    base = mix(base, base * rgb("#a39a88"), grime * 0.45)
    t.albedo = base * (1 - crease[..., None] * 0.18)
    t.height = np.clip(wr * 0.6 + weave * 0.12 - crease * 0.15, 0, 1)
    t.rough = np.clip(0.9 + weave * 0.06, 0, 1)
    t.normal_strength = 6.0


@tex("cloth", 512)
def cloth(t):
    n = t.n
    u, v = grid_uv(n)
    k = 80
    tw = 0.5 + 0.5 * np.sin((u + v * 0.5) * math.tau * k)
    wr = fbm(n, 2.1, 361, fmin=2)
    lf = fbm(n, 2.6, 362)
    base = tone(solid(n, rgb("#d9d9d9")), lf, 0.2) * (0.8 + 0.25 * tw[..., None])
    fade = smoothstep(0.5, 0.9, fbm(n, 2.2, 363))
    t.albedo = mix(base, solid(n, rgb("#efefef")), fade * 0.25)
    t.height = np.clip(wr * 0.7 + tw * 0.15, 0, 1)
    t.rough = np.clip(0.92 + tw * 0.05, 0, 1)
    t.normal_strength = 5.0


@tex("suit_fabric", 512)
def suit_fabric(t):
    n = t.n
    u, v = grid_uv(n)
    k = 110
    weave = 0.5 + 0.25 * np.sin(u * math.tau * k) + 0.25 * np.sin(v * math.tau * k)
    ribs = 0.5 + 0.5 * np.sin(v * math.tau * 14)
    wr = fbm(n, 2.0, 371, fmin=2)
    lf = fbm(n, 2.6, 372)
    grime = smoothstep(0.5, 0.9, fbm(n, 2.2, 373))
    base = tone(solid(n, rgb("#e3e1dc")), lf, 0.1) * (0.9 + 0.12 * weave[..., None])
    base = mix(base, base * rgb("#b0a696"), grime * 0.4)
    t.albedo = base * (0.9 + 0.1 * ribs[..., None])
    t.height = np.clip(wr * 0.45 + ribs * 0.3 + weave * 0.08, 0, 1)
    t.rough = np.clip(0.88 + weave * 0.06, 0, 1)
    t.normal_strength = 5.0


@tex("skin", 512)
def skin(t):
    n = t.n
    f1, f2, ids = voronoi(n, 9000, 381)
    pore = smoothstep(0.12, 0.0, f2 - f1)
    lf = fbm(n, 2.6, 382)
    base = tone(solid(n, rgb("#c99a7c")), lf, 0.14)
    t.albedo = base * (1 - pore[..., None] * 0.1)
    t.height = np.clip(0.5 - pore * 0.2, 0, 1)
    t.rough = np.clip(0.6 + lf * 0.1, 0, 1)
    t.normal_strength = 2.0


# ============================================================================= TILE / INTERIOR
@tex("tile_white")
def tile_white(t):
    n = t.n
    # ~12.5 cm glazed tiles with pale grout (references 13 and 14): the grid reads as texture, not as a cage
    T = tiles(n, 8, 8, gap=0.035, bevel=0.03, seed=401)
    lf, hf = fbm(n, 2.6, 402), fbm(n, 0.8, 403, fmin=30)
    grime = smoothstep(0.5, 0.9, fbm(n, 2.2, 404))
    chip = smoothstep(0.92, 0.94, cell_random(T["ids"], 405)) * smoothstep(0.5, 0.2, T["d"] * 4)
    base = solid(n, rgb("#e6e7e4")) * (0.95 + 0.06 * T["rnd"][..., None])
    base = mix(base, base * rgb("#c4beb1"), grime * 0.25)
    grout = solid(n, rgb("#aeada7")) * (0.9 + 0.2 * hf[..., None])
    alb = mix(grout, base, T["mask"])
    t.albedo = mix(alb, solid(n, rgb("#a8a59c")), chip * 0.7)
    t.height = np.clip(T["height"] * 0.85 - chip * 0.3 + hf * 0.02, 0, 1)
    t.rough = np.clip(0.22 + (1 - T["mask"]) * 0.65 + grime * 0.18 + chip * 0.4, 0, 1)
    t.normal_strength = 5.0


@tex("tile_floor")
def tile_floor(t):
    n = t.n
    T = tiles(n, 4, 4, gap=0.02, bevel=0.02, seed=411)
    lf, hf = fbm(n, 2.6, 412), fbm(n, 0.8, 413, fmin=30)
    sc = scratches(n, 200, 414, length=(0.02, 0.15))
    grime = smoothstep(0.45, 0.9, fbm(n, 2.2, 415))
    base = solid(n, rgb("#bdbbb4")) * (0.9 + 0.14 * T["rnd"][..., None]) * (0.95 + 0.1 * hf[..., None])
    base = mix(base, base * rgb("#8d8679"), grime * 0.45)
    grout = solid(n, rgb("#5b5a55"))
    t.albedo = mix(grout, base, T["mask"])
    t.height = np.clip(T["height"] * 0.8 - sc * 0.05, 0, 1)
    t.rough = np.clip(0.4 + (1 - T["mask"]) * 0.5 + grime * 0.2 + sc * 0.2, 0, 1)
    t.normal_strength = 4.0


@tex("floor_panel")
def floor_panel(t):
    """Removable metal deck panels with recessed fasteners."""
    n = t.n
    T = tiles(n, 2, 2, gap=0.012, bevel=0.01, seed=421)
    lu, lv = T["u"], T["v"]
    bolt = np.zeros((n, n))
    for a in (0.08, 0.92):
        for b in (0.08, 0.5, 0.92):
            d = np.sqrt((lu - a) ** 2 + (lv - b) ** 2)
            bolt = np.maximum(bolt, 1 - smoothstep(0.018, 0.026, d))
    hf, lf = fbm(n, 0.6, 422, fmin=40), fbm(n, 2.6, 423)
    sc = scratches(n, 320, 424, length=(0.01, 0.2))
    scuff = smoothstep(0.45, 0.8, fbm(n, 1.8, 425, fmin=3))
    base = tone(solid(n, rgb("#77797c")), lf, 0.2) * (0.9 + 0.14 * T["rnd"][..., None]) * (0.95 + 0.1 * hf[..., None])
    base = mix(base, solid(n, rgb("#a9abad")), np.clip(sc * 0.6 + scuff * 0.2, 0, 1))
    grime = smoothstep(0.5, 0.9, fbm(n, 2.2, 426))
    base = mix(base, solid(n, rgb("#4a463f")), grime * 0.4)
    t.albedo = base * (0.4 + 0.6 * T["mask"][..., None]) * (1 - bolt[..., None] * 0.5)
    t.height = np.clip(T["height"] * 0.7 + 0.1 - bolt * 0.25 - sc * 0.05, 0, 1)
    t.rough = np.clip(0.48 + grime * 0.3 - sc * 0.1 + hf * 0.08, 0, 1)
    t.metal = np.clip(0.8 - grime * 0.5, 0, 1) * T["mask"]
    t.normal_strength = 4.5


# ============================================================================= SPACECRAFT HULL
@tex("hull_white", 2048)
def hull_white(t):
    """White aerospace composite: irregular panel seams, fasteners, dirt, streaks, discolouration."""
    n = t.n
    T = tiles(n, 4, 6, gap=0.006, bevel=0.004, offset_rows=0.31, seed=501)
    lf, mf, hf = fbm(n, 2.6, 502), fbm(n, 1.8, 503, fmin=5), fbm(n, 0.5, 504, fmin=80)
    u, v = grid_uv(n)
    k = 300
    weave = 0.5 + 0.25 * np.sin(u * math.tau * k) + 0.25 * np.sin(v * math.tau * k)
    base = solid(n, rgb("#dcdbd6")) * (0.9 + 0.13 * T["rnd"][..., None])
    base = tone(base, lf, 0.1) * (0.97 + 0.05 * weave[..., None])
    # heat / UV yellowing in patches, soot streaks from seams
    yel = smoothstep(0.55, 0.9, mf)
    base = mix(base, base * rgb("#d8cfb8"), yel * 0.35)
    soot = smoothstep(0.55, 0.95, streaks(n, 505, 1.2)) * 0.5 + smoothstep(0.6, 0.95, streaks(n, 506, 1.0, vertical=False)) * 0.25
    base = mix(base, base * rgb("#8f8a82"), np.clip(soot, 0, 1) * 0.5)
    edge_dirt = 1 - smoothstep(0.0, 0.05, T["d"])
    base = mix(base, base * rgb("#9d978c"), edge_dirt * 0.5)
    sc = scratches(n, 500, 507, length=(0.005, 0.06))
    base = mix(base, solid(n, rgb("#9a9b9d")), sc * 0.3)
    # fastener rows along the panel borders
    lu, lv = T["u"], T["v"]
    fu = np.abs(((lu * 8) % 1.0) - 0.5)
    fv = np.abs(((lv * 5) % 1.0) - 0.5)
    near_edge = (np.minimum(lu, 1 - lu) < 0.05) | (np.minimum(lv, 1 - lv) < 0.07)
    rivet = (1 - smoothstep(0.03, 0.05, np.sqrt(fu ** 2 + fv ** 2))) * near_edge
    t.albedo = base * (0.35 + 0.65 * T["mask"][..., None]) * (1 - rivet[..., None] * 0.25)
    t.height = np.clip(0.3 + T["height"] * 0.5 + (T["rnd"] - 0.5) * 0.06 + weave * 0.02 - rivet * 0.12 - sc * 0.04, 0, 1)
    t.rough = np.clip(0.55 + soot * 0.2 + edge_dirt * 0.15 + hf * 0.06 - sc * 0.1, 0, 1)
    t.normal_strength = 5.0


@tex("hull_blanket", 1024)
def hull_blanket(t):
    """Quilted thermal blanket tiles (white beta-cloth pillows) as seen on the Ranger flanks."""
    n = t.n
    T = tiles(n, 4, 4, gap=0.02, bevel=0.14, offset_rows=0.0, seed=511)
    u, v = grid_uv(n)
    lu, lv = T["u"] - 0.5, T["v"] - 0.5
    pil = (np.clip(1 - (np.abs(lu) * 2) ** 3, 0, 1) * np.clip(1 - (np.abs(lv) * 2) ** 3, 0, 1)) ** 0.5
    k = 260
    weave = 0.5 + 0.25 * np.sin(u * math.tau * k) + 0.25 * np.sin(v * math.tau * k)
    lf, mf = fbm(n, 2.6, 512), fbm(n, 1.8, 513, fmin=5)
    stitch_u = (np.abs(((u * 4 * 24) % 1.0) - 0.5) < 0.3) & (np.minimum(T["v"], 1 - T["v"]) < 0.045)
    stitch_v = (np.abs(((v * 4 * 24) % 1.0) - 0.5) < 0.3) & (np.minimum(T["u"], 1 - T["u"]) < 0.045)
    stitch = (stitch_u | stitch_v).astype(float)
    base = solid(n, rgb("#d9d7d0")) * (0.88 + 0.15 * T["rnd"][..., None]) * (0.95 + 0.07 * weave[..., None])
    dirt = smoothstep(0.45, 0.9, mf) * 0.6 + (1 - pil) * 0.5
    base = mix(base, base * rgb("#8e8a82"), np.clip(dirt, 0, 1) * 0.55)
    scorch = smoothstep(0.7, 0.95, lf)
    base = mix(base, base * rgb("#b9a98e"), scorch * 0.4)
    t.albedo = base * (0.4 + 0.6 * T["mask"][..., None]) * (1 - stitch[..., None] * 0.2)
    t.height = np.clip(pil * 0.8 * T["mask"] + weave * 0.03 + (T["rnd"] - 0.5) * 0.05, 0, 1)
    t.rough = np.clip(0.82 + weave * 0.08 + dirt * 0.06, 0, 1)
    t.normal_strength = 6.0


@tex("hull_black", 1024)
def hull_black(t):
    """Charcoal structural composite / TPS: fine weave, dusty, scuffed edges."""
    n = t.n
    u, v = grid_uv(n)
    k = 160
    chk = ((np.floor(u * k) + np.floor(v * k)) % 2)
    wu = 0.5 + 0.5 * np.sin(u * math.tau * k * 2)
    wv = 0.5 + 0.5 * np.sin(v * math.tau * k * 2)
    weave = np.where(chk > 0, wu, wv)
    T = tiles(n, 2, 3, gap=0.004, bevel=0.003, offset_rows=0.5, seed=521)
    lf, mf, hf = fbm(n, 2.6, 522), fbm(n, 1.8, 523, fmin=4), fbm(n, 0.5, 524, fmin=60)
    sc = scratches(n, 380, 525, length=(0.005, 0.1))
    dust = smoothstep(0.45, 0.9, mf) * 0.6 + smoothstep(0.6, 0.95, streaks(n, 526)) * 0.3
    base = tone(solid(n, rgb("#2e3033")), lf, 0.3) * (0.9 + 0.14 * T["rnd"][..., None]) * (0.92 + 0.12 * weave[..., None])
    base = mix(base, solid(n, rgb("#77726a")), np.clip(dust, 0, 1) * 0.45)
    base = mix(base, solid(n, rgb("#8f9092")), sc * 0.4)
    t.albedo = base * (0.5 + 0.5 * T["mask"][..., None])
    t.height = np.clip(0.35 + T["height"] * 0.4 + weave * 0.05 - sc * 0.08, 0, 1)
    t.rough = np.clip(0.6 + dust * 0.25 - sc * 0.1 + hf * 0.06, 0, 1)
    t.metal = np.clip(0.15 + sc * 0.5, 0, 1)
    t.normal_strength = 4.0


@tex("hull_tiles", 1024)
def hull_tiles(t):
    """Dark ceramic thermal-protection tiles for under-surfaces."""
    n = t.n
    T = tiles(n, 6, 6, gap=0.03, bevel=0.02, offset_rows=0.5, seed=531)
    lf, hf = fbm(n, 2.6, 532), fbm(n, 0.6, 533, fmin=40)
    burn = smoothstep(0.45, 0.9, streaks(n, 534, 1.4))
    base = solid(n, rgb("#2a2b2d")) * (0.75 + 0.5 * T["rnd"][..., None]) * (0.92 + 0.14 * hf[..., None])
    base = mix(base, solid(n, rgb("#6d675f")), burn * 0.5)
    repl = smoothstep(0.93, 0.95, cell_random(T["ids"], 535))
    base = mix(base, solid(n, rgb("#55575a")), repl * T["mask"] * 0.7)
    t.albedo = base * (0.35 + 0.65 * T["mask"][..., None])
    t.height = np.clip(T["height"] * 0.8 + (T["rnd"] - 0.5) * 0.08, 0, 1)
    t.rough = np.clip(0.7 + hf * 0.15 + burn * 0.1, 0, 1)
    t.normal_strength = 6.0


@tex("radiator", 512)
def radiator(t):
    n = t.n
    u, v = grid_uv(n)
    k = 14
    lv = (v * k) % 1.0
    slat = smoothstep(0.0, 0.5, lv) * (1 - smoothstep(0.82, 0.9, lv))
    hf, lf = fbm(n, 0.6, 541, fmin=30), fbm(n, 2.6, 542)
    dust = smoothstep(0.4, 0.9, fbm(n, 2.0, 543))
    base = tone(solid(n, rgb("#3b3d41")), lf, 0.25) * (0.5 + 0.6 * slat[..., None])
    base = mix(base, solid(n, rgb("#726c63")), dust * 0.3)
    t.albedo = base
    t.height = slat
    t.rough = np.clip(0.5 + dust * 0.3 + hf * 0.08, 0, 1)
    t.metal = np.clip(0.7 - dust * 0.4, 0, 1)
    t.normal_strength = 11.0


@tex("thruster_metal", 1024)
def thruster_metal(t):
    """Heat-discoloured nozzle alloy: straw -> purple -> blue bands along V."""
    n = t.n
    u, v = grid_uv(n)
    w = fbm(n, 2.2, 551) * 0.25
    x = np.clip(v + w - 0.12, 0, 1)
    stops = [(0.0, "#3a3633"), (0.2, "#6a5a48"), (0.4, "#8c6a3f"), (0.55, "#7a4a5c"), (0.7, "#4a4f86"), (0.85, "#6f8290"), (1.0, "#9a9c9e")]
    alb = np.zeros((n, n, 3))
    for (a, ca), (b, cb) in zip(stops[:-1], stops[1:]):
        m = ((x >= a) & (x <= b))[..., None]
        tt = np.clip((x - a) / (b - a), 0, 1)[..., None]
        alb = np.where(m, rgb(ca) * (1 - tt) + rgb(cb) * tt, alb)
    br = fbm(n, 0.9, 552, fmin=10, aniso=(0.012, 1.0))
    soot = smoothstep(0.5, 0.95, streaks(n, 553)) * (1 - x)
    alb = tone(alb, br, 0.3)
    t.albedo = mix(alb, solid(n, rgb("#1e1c1b")), np.clip(soot + (1 - smoothstep(0.0, 0.2, x)) * 0.6, 0, 1) * 0.8)
    t.height = 0.5 + (br - 0.5) * 0.15
    t.rough = np.clip(0.38 + soot * 0.4 + br * 0.12, 0, 1)
    t.metal = np.clip(0.95 - soot * 0.6, 0, 1)
    t.normal_strength = 2.0


@tex("screen_grid", 512)
def screen_grid(t):
    """Unpowered LCD panel surface."""
    n = t.n
    hf = fbm(n, 0.5, 561, fmin=60)
    sm = smoothstep(0.55, 0.9, fbm(n, 2.2, 562))
    t.albedo = solid(n, rgb("#0c0e10")) * (0.9 + 0.2 * hf[..., None]) + sm[..., None] * 0.03
    t.height = np.ones((n, n)) * 0.5
    t.rough = np.clip(0.12 + sm * 0.25, 0, 1)
    t.normal_strength = 0.5


# ============================================================================= CREATURES (organic, neutral: tinted per species by the material colour)
@tex("bio_skin", 1024)
def bio_skin(t):
    """Wet living skin: fine pores, soft wrinkles along the body axis, mottling, a few healed scars."""
    n = t.n
    f1, f2, ids = voronoi(n, 14000, 1201)
    pore = smoothstep(0.10, 0.0, f2 - f1)
    wr = fbm(n, 1.6, 1202, fmin=6, aniso=(1.0, 6.0))
    mot = fbm(n, 2.2, 1203)
    blot = smoothstep(0.55, 0.75, fbm(n, 2.0, 1204, fmin=3))
    sc = scratches(n, 26, 1205, length=(0.05, 0.3), width=2)
    base = tone(solid(n, rgb("#a2a2a2")), mot, 0.45)
    base = base * (1 - blot[..., None] * 0.28) * (1 - pore[..., None] * 0.12)
    base = mix(base, solid(n, rgb("#c4c0ba")), sc * 0.5)
    t.albedo = base
    t.height = np.clip(0.5 + (wr - 0.5) * 0.35 - pore * 0.18 + sc * 0.15, 0, 1)
    t.rough = np.clip(0.38 + mot * 0.12 + sc * 0.15, 0, 1)
    t.normal_strength = 3.5


@tex("bio_scales", 1024)
def bio_scales(t):
    """Small overlapping rounded scales with darker margins (each scale shaded toward its trailing edge)."""
    n = t.n
    u, v = grid_uv(n)
    k = 44
    row = np.floor(v * k)
    uu = u * k + (row % 2) * 0.5
    cu = uu - np.floor(uu) - 0.5
    cv = v * k - row
    # a scale: a disc whose lower part overlaps the next row
    d = np.sqrt(cu ** 2 + (cv - 0.15) ** 2 * 0.8)
    scale = smoothstep(0.62, 0.42, d)
    shade = np.clip(1.0 - cv * 0.55, 0, 1)
    mot = fbm(n, 2.3, 1211)
    base = tone(solid(n, rgb("#9a9a9a")), mot, 0.5) * (0.72 + 0.28 * shade[..., None] * scale[..., None])
    t.albedo = base
    t.height = np.clip(scale * shade * 0.6 + mot * 0.1, 0, 1)
    t.rough = np.clip(0.36 + (1 - scale) * 0.2 + mot * 0.08, 0, 1)
    t.normal_strength = 5.0


@tex("bio_plate", 1024)
def bio_plate(t):
    """Mineralized armour: growth lines, pits, encrustation, worn raised edges."""
    n = t.n
    u, v = grid_uv(n)
    lf, mf, hf = fbm(n, 2.4, 1221), fbm(n, 1.7, 1222, fmin=4), fbm(n, 0.8, 1223, fmin=40)
    growth = 0.5 + 0.5 * np.sin((v + lf * 0.08) * math.tau * 34)
    f1, f2, ids = voronoi(n, 2200, 1224)
    pit = smoothstep(0.05, 0.0, f1) * (cell_random(ids, 1225) > 0.6)
    crust = smoothstep(0.58, 0.8, fbm(n, 2.0, 1226, fmin=3))
    base = tone(solid(n, rgb("#9c968c")), lf, 0.5) * (0.9 + 0.1 * growth[..., None])
    base = mix(base, solid(n, rgb("#cfc8b8")), crust * 0.55)
    base = base * (1 - pit[..., None] * 0.45)
    t.albedo = base
    t.height = np.clip(0.45 + growth * 0.08 + mf * 0.2 + crust * 0.2 - pit * 0.35 + hf * 0.06, 0, 1)
    t.rough = np.clip(0.62 + crust * 0.2 - mf * 0.15, 0, 1)
    t.normal_strength = 7.0


@tex("bio_membrane", 1024)
def bio_membrane(t):
    """Thin living membrane: branching veins (more opaque) over a translucent sheet."""
    n = t.n
    lf = fbm(n, 2.4, 1231)
    veins = np.zeros((n, n))
    for i, cells in enumerate((18, 70, 260)):
        f1, f2, ids = voronoi(n, cells, 1232 + i)
        veins = np.maximum(veins, smoothstep(0.035 / (1 + i * 0.6), 0.0, f2 - f1) * (1.0 - i * 0.25))
    base = tone(solid(n, rgb("#c8c8cc")), lf, 0.3)
    t.albedo = mix(base, solid(n, rgb("#f2f0f4")), veins * 0.8)
    t.alpha = np.clip(0.38 + veins * 0.55 + lf * 0.1, 0, 1)
    t.height = np.clip(0.5 + veins * 0.25, 0, 1)
    t.rough = np.clip(0.25 + lf * 0.1, 0, 1)
    t.normal_strength = 2.0


@tex("bio_sediment", 1024)
def bio_sediment(t):
    """Skin crusted with sediment: dark mineral grains and pale shell grit stuck in a biofilm."""
    n = t.n
    f1, f2, ids = voronoi(n, 9000, 1241)
    grain = smoothstep(0.5, 0.0, f1 * 30)
    r = cell_random(ids, 1242)
    dark = (r > 0.62) * grain
    pale = (r < 0.2) * grain
    lf = fbm(n, 2.2, 1243)
    base = tone(solid(n, rgb("#a49a88")), lf, 0.45)
    base = mix(base, solid(n, rgb("#2c2a28")), dark * 0.85)
    base = mix(base, solid(n, rgb("#e2dccb")), pale * 0.6)
    t.albedo = base
    t.height = np.clip(0.4 + grain * 0.4 + lf * 0.15, 0, 1)
    t.rough = np.clip(0.55 + grain * 0.25, 0, 1)
    t.normal_strength = 6.0


@tex("bio_shingle", 1024)
def bio_shingle(t):
    """Overlapping mineral shingles with thin-film colour (copper, blue, violet) that shifts plate to plate."""
    n = t.n
    T = tiles(n, 7, 11, gap=0.01, bevel=0.08, offset_rows=0.5, seed=1251)
    u, v = grid_uv(n)
    lf = fbm(n, 2.0, 1252)
    hue = (T["rnd"] * 0.7 + lf * 0.6 + v * 0.4) % 1.0
    # thin-film palette: copper -> magenta -> violet -> blue -> teal
    pal = np.array([rgb("#b8733f"), rgb("#b04a86"), rgb("#6b47b3"), rgb("#3d6fc2"), rgb("#3aa59a"), rgb("#b8733f")])
    x = hue * 5
    i0 = np.floor(x).astype(int)
    f = (x - i0)[..., None]
    col = pal[i0] * (1 - f) + pal[np.minimum(i0 + 1, 5)] * f
    sheen = 0.75 + 0.25 * np.sin((u * 3 + v * 7 + lf) * math.tau)
    t.albedo = np.clip(col * sheen[..., None] * (0.55 + 0.45 * T["mask"][..., None]), 0, 1)
    t.height = np.clip(T["height"] * 0.8 + lf * 0.1, 0, 1)
    t.rough = np.clip(0.22 + (1 - T["mask"]) * 0.5, 0, 1)
    t.normal_strength = 6.0


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    scale = 1.0
    for a in sys.argv[1:]:
        if a.startswith("--scale="):
            scale = float(a.split("=")[1])
    names = args or list(REG.keys())
    for name in names:
        fn, size = REG[name]
        t0 = time.time()
        ts = TexSet(name, int(size * scale))
        fn(ts)
        ts.save(OUT)
        print(f"  {name:18s} {ts.n}px  {time.time() - t0:5.1f}s")
    print(f"wrote {len(names)} texture sets to {OUT}")


if __name__ == "__main__":
    main()
