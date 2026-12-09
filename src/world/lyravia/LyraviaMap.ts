import { clamp, fbm2, hash2, smoothstep, vnoise } from '../../core/math';

/*
 * Lyravia's explorable region (Part 2 directive, sections 12-13, IMAGES 10-14), as pure functions of map position
 * (metres; x east, z south, y up) shared by the terrain worker, the vegetation scatter, the water, the animals'
 * habitats and the landing-zone preview. One coherent piece of country holds every biome of the references within
 * walking distance, and each of the world's three certified landing zones is a levelled clearing in it:
 *
 *   LZ1 MEADOW BASIN (IMAGE 10)  a long pink meadow valley running north, terraced in low ledges, walled on both
 *                                sides by the white-crowned teal-trunk woods; Azure Blubs and Bloombacks graze it
 *   north: CRIMSON CANOPY (IMAGES 12-13)  a raised forest of giant red-brown stalks under flat dark caps, cyan-white
 *                                crowns between them, neon undergrowth and spores; red rock towers beyond
 *   east: THE TWO-TONE HILLS (IMAGE 11)  dark-teal ridges over pink valleys, a sculpted riverbed, scattered red-capped
 *                                stalks and drifting motes
 *   LZ2 TEAL FOREST EDGE         a clearing on the western edge of the teal woods, facing the turquoise mineral flats
 *                                and the shallow Glowmere pools (glow on contact at night)
 *   LZ3 FLOATING ISLES (IMAGE 14) a stable plateau on the rim of a wide basin holding a still, iridescent shallow
 *                                lake under terraced pink hillsides, with floating islands above it (a fictional
 *                                levitating mineral confined to this basin; see the codex)
 */

export type Biome = 'meadow' | 'woods' | 'crimson' | 'hills' | 'basin' | 'flats';

/** the landing clearings (map coordinates, m) */
export const LY_PADS: Record<string, [number, number]> = { lz1: [0, 0], lz2: [-700, -260], lz3: [-470, 470] };
const PAD = 45, PAD_BLEND = 90;

/** the floating-isle basin's lake: centre, radius (m, before the shoreline wobble), water level (m) */
export const LY_LAKE = { x: -900, z: 880, r: 380, level: -3.4 };
/** the Glowmere pools in the western flats: centre, radius, water level */
export const LY_POOLS: { x: number; z: number; r: number; level: number }[] = [];
const FLATS_POOLS = 9;
for (let i = 0; i < FLATS_POOLS; i++) {
  const a = i * 2.39996 + 0.7, d = 60 + 230 * Math.sqrt((i + 0.5) / 9);
  LY_POOLS.push({ x: -1180 + Math.cos(a) * d, z: -300 + Math.sin(a) * d * 0.8, r: 9 + 15 * hash2(i, 77), level: -0.55 });
}

/** the valley's centre line (it meanders a little) */
const valleyX = (z: number) => 55 * Math.sin(z / 380 + 0.6) + 25 * Math.sin(z / 140);
/** the river through the hills */
const riverX = (z: number) => 1380 + 190 * Math.sin(z / 520 + 1.3) + 40 * Math.sin(z / 150);

/** biome weights at a map point (sum is not normalised; the strongest wins for labels) */
export function biomes(x: number, z: number) {
  const vx = valleyX(z);
  const dv = Math.abs(x - vx);
  const north = smoothstep(-470, -640, z + (vnoise(x / 160, 3.1) - 0.5) * 90 + (vnoise(x / 620, 8.4) - 0.5) * 380);
  const lake = Math.hypot(x - LY_LAKE.x, (z - LY_LAKE.z) * 0.9);
  const basin = 1 - smoothstep(560, 760, lake);
  const hills = smoothstep(620, 860, x + (vnoise(z / 200, 7.7) - 0.5) * 120 + (vnoise(z / 700, 2.9) - 0.5) * 420) * (1 - north * 0.4);
  // the mineral flats: a bounded plain west of the woods round the Glowmere pools
  const fl = Math.hypot((x + 1250) / 560, (z + 260) / 520) + (vnoise(x / 150, z / 150) - 0.5) * 0.25;
  const flats = smoothstep(-640, -800, x) * (1 - smoothstep(0.85, 1.1, fl)) * (1 - basin) * (1 - north);
  const meadow = (1 - smoothstep(190, 260, dv + (vnoise(z / 90, 1.3) - 0.5) * 50)) * (1 - north) * (1 - basin) * (1 - hills);
  const woods = Math.max(0, 1 - meadow - north - basin - hills - flats);
  return { meadow, woods, crimson: north * (1 - hills * 0.6), hills, basin, flats, lake, dv };
}

export function biomeAt(x: number, z: number): Biome {
  const b = biomes(x, z);
  let best: Biome = 'meadow', w = -1;
  for (const k of ['meadow', 'woods', 'crimson', 'hills', 'basin', 'flats'] as Biome[]) if (b[k] > w) { w = b[k]; best = k; }
  return best;
}

/** soft terraces: flat treads and short rounded risers (IMAGE 10's stepped meadow ledges) */
function terrace(h: number, step: number, sharp = 0.78) {
  const t = h / step, f = Math.floor(t), fr = t - f;
  return (f + smoothstep(sharp, 1, fr)) * step;
}

/** the unlevelled ground without the meadow seeps (m) */
function rawBase(x: number, z: number) {
  const b = biomes(x, z);
  const n1 = fbm2(x / 260, z / 260, 3), n2 = fbm2(x / 70, z / 70, 2);
  let h = (n1 - 0.5) * 5 + (n2 - 0.5) * 1.2;
  // the meadow valley: low, rising gently toward the woods on both flanks, terraced
  const meadowH = terrace(1.5 + (n1 - 0.5) * 7 + smoothstep(60, 260, b.dv) * 3.5, 0.95);
  // the woods: slightly raised forest floor with low mounds
  const woodsH = 4 + (fbm2(x / 90, z / 90, 3) - 0.5) * 5;
  // the crimson canopy: a raised plateau with root ridges and hollows
  const crimsonH = 6 + smoothstep(-560, -900, z) * 12 + (fbm2(x / 55, z / 55, 3) - 0.5) * 4
    + Math.pow(1 - Math.abs(vnoise(x / 34, z / 34) * 2 - 1), 4) * 1.4;
  // the hills: dark ridges over pink valleys, the riverbed winding through
  const rid = 1 - Math.abs(fbm2(x / 520 + 3.3, z / 520 - 1.7, 4) * 2 - 1);
  let hillsH = 8 + Math.pow(rid, 1.6) * 52 + (n2 - 0.5) * 3;
  const dr = Math.abs(x - riverX(z));
  hillsH = hillsH * smoothstep(18, 140, dr) + (1 - smoothstep(18, 140, dr)) * 1.0 - (1 - smoothstep(6, 22, dr)) * 3.5;
  // the basin: a level shore, the shallow lake floor, terraced pink hillsides rising beyond (highest to the SW)
  const lk = b.lake + (vnoise(x / 120, z / 120) - 0.5) * 70;
  const far = clamp(((LY_LAKE.x - x) * 0.6 + (z - LY_LAKE.z) * 0.8) / LY_LAKE.r, -1, 1);
  const rim = terrace(smoothstep(LY_LAKE.r + 30, LY_LAKE.r + 420, lk) * (10 + 26 * smoothstep(-0.4, 0.8, far)), 1.6, 0.72);
  const basinH = LY_LAKE.level - 0.9 + smoothstep(LY_LAKE.r - 40, LY_LAKE.r + 20, lk) * 3.6 + rim;
  // the flats: low, smooth mineral plain with the pools sunk into it
  let flatsH = -0.2 + (n1 - 0.5) * 1.2;
  for (let i = 0; i < FLATS_POOLS; i++) {
    const p = LY_POOLS[i];
    const d = Math.hypot(x - p.x, z - p.z) / p.r;
    if (d < 1.6) flatsH -= (1 - smoothstep(0.6, 1.25, d)) * 1.15;
  }
  const w = b.meadow + b.woods + b.crimson + b.hills + b.basin + b.flats + 1e-6;
  h = (meadowH * b.meadow + woodsH * b.woods + crimsonH * b.crimson + hillsH * b.hills + basinH * b.basin + flatsH * b.flats) / w + h * 0.15;
  // far out (beyond the mapped region) the country rolls on in the same mixture
  const out = smoothstep(2600, 4200, Math.max(Math.abs(x), Math.abs(z)));
  if (out > 0) h = h * (1 - out) + out * ((fbm2(x / 1600, z / 1600, 4) - 0.5) * 90 + Math.pow(1 - Math.abs(fbm2(x / 700, z / 700, 3) * 2 - 1), 2) * 40);
  return h;
}

/**
 * Mineral seeps: small shallow pools in the meadows round the landing clearings, where the Azure Blub families live
 * (directive 16: "family groups near mineral-rich pools"). Each sits a little below the lowest ground round it.
 */
export const LY_SEEPS: { x: number; z: number; r: number; level: number }[] = [];
for (const [x, z, r] of [[96, -168, 7], [-88, 158, 9], [150, 305, 6], [-64, -372, 8], [44, 520, 7.5], [-168, -36, 6.5], [-560, 300, 7], [-640, -120, 8]] as [number, number, number][]) {
  let lo = 1e9;
  for (let a = 0; a < 16; a++) lo = Math.min(lo, rawBase(x + Math.cos(a * 0.3927) * r * 1.6, z + Math.sin(a * 0.3927) * r * 1.6));
  const seep = { x, z, r, level: lo - 0.12 };
  LY_SEEPS.push(seep);
  LY_POOLS.push(seep);
}

/** the unlevelled ground (m): the seeps carved into it */
function raw(x: number, z: number) {
  let h = rawBase(x, z);
  for (const p of LY_SEEPS) {
    const d = Math.hypot(x - p.x, z - p.z) / p.r;
    if (d < 1.4) h -= (1 - smoothstep(0.55, 1.3, d)) * Math.max(0, h - (p.level - 0.45));
  }
  return h;
}

const padH: Record<string, number> = {};
/** the ground of the region (m): the landing clearings are levelled */
export function lyHeight(x: number, z: number) {
  let h = raw(x, z);
  for (const id in LY_PADS) {
    const [px, pz] = LY_PADS[id];
    const d = Math.hypot(x - px, z - pz);
    if (d > PAD + PAD_BLEND) continue;
    const h0 = padH[id] ?? (padH[id] = raw(px, pz));
    h = h0 + (h - h0) * smoothstep(PAD, PAD + PAD_BLEND, d);
  }
  return h;
}

/** the ground layers: 0 pink meadow soil, 1 teal turf, 2 turquoise mineral, 3 red forest litter (rock by slope) */
export function lySplat(x: number, z: number, out: Float32Array | number[]) {
  const b = biomes(x, z);
  const n = fbm2(x / 45, z / 45, 3), m = fbm2(x / 160 + 4.1, z / 160 - 2.2, 3);
  let pink = b.meadow, teal = b.woods * 0.85, turq = b.flats * 0.85, red = b.crimson * 0.75;
  // meadow: turquoise organism patches and teal edges (IMAGE 10)
  turq += b.meadow * smoothstep(0.66, 0.74, n) * 0.8;
  teal += b.meadow * smoothstep(160, 250, b.dv) * 0.6;
  // woods: pink clearings
  pink += b.woods * smoothstep(0.6, 0.7, m) * 0.9;
  // crimson forest: teal and turquoise patches on the litter (IMAGE 12)
  teal += b.crimson * smoothstep(0.55, 0.68, n) * 0.6;
  turq += b.crimson * smoothstep(0.72, 0.8, m) * 0.5;
  // hills: teal ridges, pink valleys, red-brown riverbed (IMAGE 11)
  // (the same ridge field as the height: the crests and upper slopes teal, the valleys and lower slopes pink)
  const rid = Math.pow(1 - Math.abs(fbm2(x / 520 + 3.3, z / 520 - 1.7, 4) * 2 - 1), 1.6);
  const crest = smoothstep(0.6, 0.7, rid + (n - 0.5) * 0.18);
  teal += b.hills * crest;
  pink += b.hills * (1 - crest);
  const dr = Math.abs(x - riverX(z));
  red += b.hills * (1 - smoothstep(8, 40, dr));
  // basin: pink terraces, mineral shore and lake floor
  const lk = b.lake + (vnoise(x / 120, z / 120) - 0.5) * 70;
  const shore = 1 - smoothstep(LY_LAKE.r - 10, LY_LAKE.r + 60, lk);
  turq += b.basin * shore;
  pink += b.basin * (1 - shore) * 0.9;
  teal += b.basin * (1 - shore) * smoothstep(0.62, 0.72, m) * 0.6;
  // flats: pink islands in the mineral, pool margins brighter
  pink += b.flats * smoothstep(0.62, 0.72, n) * 0.7;
  // the seeps: a turquoise mineral crust round each
  for (const p of LY_SEEPS) {
    const d = Math.hypot(x - p.x, z - p.z) / p.r;
    if (d < 2.2) turq += (1 - smoothstep(1.0, 2.1 + (n - 0.5) * 0.6, d)) * 1.6;
  }
  const s = pink + teal + turq + red + 1e-6;
  out[0] = pink / s; out[1] = teal / s; out[2] = turq / s; out[3] = red / s;
}

/** water at a map point: the level, or null (the lake and the pools) */
export function lyWater(x: number, z: number): number | null {
  const lk = Math.hypot(x - LY_LAKE.x, (z - LY_LAKE.z) * 0.9);
  if (lk < LY_LAKE.r + 120 && lyHeight(x, z) < LY_LAKE.level) return LY_LAKE.level;
  for (const p of LY_POOLS) if (Math.hypot(x - p.x, z - p.z) < p.r * 1.5 && lyHeight(x, z) < p.level) return p.level;
  return null;
}

// ------------------------------------------------------------------------------------------- set pieces
/** floating islands over the basin (IMAGE 14): position (y above the lake), radius (m), and a seed */
export const LY_ISLES: { x: number; y: number; z: number; r: number; seed: number }[] = [];
for (let i = 0; i < 46; i++) {
  const a = hash2(i, 11) * Math.PI * 2, d = Math.sqrt(hash2(i, 12)) * (LY_LAKE.r + 380);
  const big = Math.pow(hash2(i, 13), 3);
  LY_ISLES.push({ x: LY_LAKE.x + Math.cos(a) * d, z: LY_LAKE.z + Math.sin(a) * d * 0.9, y: 28 + hash2(i, 14) * 150 + big * 40, r: 3 + big * 34 + hash2(i, 15) * 4, seed: i });
}
/** the red rock towers beyond the crimson canopy (IMAGE 13 "distant red towers") */
export const LY_TOWERS: { x: number; z: number; h: number; r: number; seed: number }[] = [];
for (let i = 0; i < 14; i++) {
  const x = -1300 + hash2(i, 21) * 2600, z = -900 - hash2(i, 22) * 1500;
  LY_TOWERS.push({ x, z, h: 45 + hash2(i, 23) * 90, r: 7 + hash2(i, 24) * 10, seed: i });
}

/** vegetation densities 0..1 at a map point, by kind (the scatter thins them by distance) */
export function lyFlora(x: number, z: number) {
  const b = biomes(x, z);
  const n = fbm2(x / 30, z / 30, 2), m = fbm2(x / 110 + 9.1, z / 110 - 3.3, 3);
  const water = lyWater(x, z) !== null;
  const padD = Math.min(...Object.values(LY_PADS).map(([px, pz]) => Math.hypot(x - px, z - pz)));
  const padClear = padD < 52 ? 0 : 1;
  const k = water ? 0 : padClear;
  // the ground cover round the feet comes right up to the pad
  const kc = water ? 0 : smoothstep(9, 16, padD);
  const rid = Math.pow(1 - Math.abs(fbm2(x / 520 + 3.3, z / 520 - 1.7, 4) * 2 - 1), 1.6);
  return {
    // pink grass (IMAGE 10, 14): everywhere on pink ground
    grass: k * clamp(b.meadow * (0.55 + 0.45 * n) + b.basin * 0.8 + b.hills * (1 - smoothstep(0.6, 0.7, rid)) * 0.8 + b.woods * 0.25 + b.flats * 0.2, 0, 1),
    // the white-crowned teal-trunk trees: the woods, a few on the hills and round the basin
    whiteTree: k * clamp(b.woods * (0.55 + 0.45 * smoothstep(0.3, 0.5, m + 0.15)) + b.basin * smoothstep(0.65, 0.8, m) * 0.25, 0, 1),
    // giant red-brown stalks with flat caps (IMAGES 11-13)
    stalk: k * clamp(b.crimson * 0.9 + b.hills * smoothstep(0.62, 0.75, m) * 0.35, 0, 1),
    // cyan-white canopy clumps of the crimson forest (IMAGE 12)
    canopy: k * clamp(b.crimson * smoothstep(0.4, 0.6, n + 0.1), 0, 1),
    // neon undergrowth and broad leaves
    neon: k * clamp(b.crimson * 0.8 + b.woods * 0.2 + b.flats * smoothstep(0.6, 0.7, n) * 0.4, 0, 1),
    // turquoise mineral clusters
    mineral: k * clamp(b.flats * 0.35 + b.crimson * smoothstep(0.72, 0.8, m) * 0.6 + b.basin * 0.1, 0, 1),
    // small blue glistening plants of the meadow (IMAGE 10)
    bluebud: k * clamp(b.meadow * smoothstep(0.6, 0.75, n) * 0.6, 0, 1),
    // ground cover: the feather-grass mat, and rose pebbles where the ground is stony
    turf: kc * clamp(b.meadow * 0.95 + b.basin * 0.85 + b.hills * 0.75 + b.woods * 0.55 + b.crimson * 0.35 + b.flats * 0.3, 0, 1),
    pebbles: kc * clamp(0.1 + b.flats * 0.6 + b.hills * smoothstep(0.55, 0.7, rid) * 0.6 + b.crimson * 0.2, 0, 1),
  };
}

/** what a landing zone looks like from the ground model (for the pod computer's preview) */
export function lyZoneFigures(site: string) {
  const [px, pz] = LY_PADS[site] ?? [0, 0];
  let slope = 0, relief = 0;
  const h0 = lyHeight(px, pz);
  for (let r = 10; r <= 60; r += 10) for (let a = 0; a < 12; a++) {
    const c = Math.cos((a * Math.PI) / 6), s = Math.sin((a * Math.PI) / 6);
    const x = px + r * c, z = pz + r * s;
    slope = Math.max(slope, Math.atan(Math.abs(lyHeight(x + 6 * c, z + 6 * s) - lyHeight(x, z)) / 6));
  }
  for (let r = 80; r <= 400; r += 40) for (let a = 0; a < 12; a++) relief = Math.max(relief, Math.abs(lyHeight(px + r * Math.cos((a * Math.PI) / 6), pz + r * Math.sin((a * Math.PI) / 6)) - h0));
  return { slope: (slope * 180) / Math.PI, relief, biome: biomeAt(px, pz) };
}

// ------------------------------------------------------------------------------------------- the animals' habitats
export type LyHabitat = 'graze' | 'pool' | 'edge' | 'grove' | 'crystal' | 'canopy';
export interface LySpot { x: number; z: number; heading: number }

/**
 * Where the animals of a landing zone's country live (map coordinates), nearest the clearing first and spread out:
 *   graze    open pink ground (meadow, the basin's terraces, the hills' valleys)
 *   pool     dry ground at the margin of a seep, a pool or the lake
 *   edge     the meadows' damp margins toward the woods, and the pool margins
 *   grove    the edges of the white-tree woods (and the woods' own clearings)
 *   crystal  the mineral flats, the woods' margin with the crimson forest, the crystal clusters
 *   canopy   the dim crimson groves, and the lake shore under the floating isles
 */
export function lyHabitats(site: string, radius = 1000): Record<LyHabitat, LySpot[]> {
  const [px, pz] = LY_PADS[site] ?? LY_PADS.lz1;
  const out: Record<LyHabitat, (LySpot & { d: number })[]> = { graze: [], pool: [], edge: [], grove: [], crystal: [], canopy: [] };
  const dry = (x: number, z: number) => lyWater(x, z) === null;
  const flat = (x: number, z: number, k: number) => {
    const h = lyHeight(x, z);
    return Math.abs(lyHeight(x + 4, z) - h) < 4 * k && Math.abs(lyHeight(x, z + 4) - h) < 4 * k;
  };
  const add = (tag: LyHabitat, x: number, z: number, i: number) => {
    const d = Math.hypot(x - px, z - pz);
    if (d < 58 || d > radius) return;
    out[tag].push({ x, z, heading: hash2(i, 401) * Math.PI * 2, d: d * (0.85 + 0.3 * hash2(i, 402)) });
  };
  const step = 30;
  let i = 0;
  for (let gz = pz - radius; gz <= pz + radius; gz += step) for (let gx = px - radius; gx <= px + radius; gx += step) {
    i++;
    const x = gx + (hash2(i, 403) - 0.5) * step * 0.8, z = gz + (hash2(i, 404) - 0.5) * step * 0.8;
    const b = biomes(x, z);
    if (b.meadow > 0.7 || (b.basin > 0.6 && b.lake > LY_LAKE.r + 40)) { if (dry(x, z) && flat(x, z, 0.25)) add('graze', x, z, i); }
    else if (b.meadow > 0.25 && b.woods > 0.2) { if (dry(x, z) && flat(x, z, 0.3)) add('edge', x, z, i); }
    if (b.woods > 0.5 && b.meadow > 0.04) { if (flat(x, z, 0.4)) add('grove', x, z, i); }
    if (b.flats > 0.5 || (b.crimson > 0.2 && b.crimson < 0.65 && b.woods > 0.2)) { if (dry(x, z) && flat(x, z, 0.35)) add('crystal', x, z, i); }
    if (b.crimson > 0.7 || (b.basin > 0.5 && b.lake < LY_LAKE.r + 160 && b.lake > LY_LAKE.r - 30)) { if (dry(x, z) && flat(x, z, 0.6)) add('canopy', x, z, i); }
  }
  // pool margins: round every seep and pool, along the lake shore
  for (const p of LY_POOLS) for (let a = 0; a < 8; a++) {
    const t = a * 0.785 + p.x * 0.01, rr = p.r * 1.45 + 3;
    const x = p.x + Math.cos(t) * rr, z = p.z + Math.sin(t) * rr;
    if (dry(x, z)) { add('pool', x, z, ++i); add('edge', x, z, ++i); }
  }
  for (let a = 0; a < 90; a++) {
    const t = (a / 90) * Math.PI * 2, rr = LY_LAKE.r + 70;
    const x = LY_LAKE.x + Math.cos(t) * rr, z = LY_LAKE.z + Math.sin(t) * rr / 0.9;
    if (dry(x, z)) add('pool', x, z, ++i);
  }
  // nearest first, kept apart
  const gap: Record<LyHabitat, number> = { graze: 70, pool: 22, edge: 45, grove: 90, crystal: 45, canopy: 110 };
  const res = {} as Record<LyHabitat, LySpot[]>;
  for (const tag of Object.keys(out) as LyHabitat[]) {
    const list = out[tag].sort((a, b) => a.d - b.d), kept: LySpot[] = [];
    for (const s of list) if (kept.every((k) => Math.hypot(k.x - s.x, k.z - s.z) > gap[tag])) kept.push({ x: s.x, z: s.z, heading: s.heading });
    res[tag] = kept;
  }
  return res;
}
