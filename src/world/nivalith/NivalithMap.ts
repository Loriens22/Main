import { clamp, fbm2, hash2, smoothstep, vnoise } from '../../core/math';
import { levelPads, type RegionMap, type RegionPlace, type RegionWater } from '../region/Region';
import { bands, ridged } from '../region/noise';

/*
 * Nivalith's explorable region (Part 2 directive, section 24: an original world, no reference image), round its two
 * landing zones:
 *
 *   LZ1 MIRROR GLACIER     smooth miles-wide ice, glossy, cut by long sharp blue fractures (none near the pad)
 *   AURORA SHELF (LZ2)     an ice plateau 52 m above the glacier to the north-east, its edge a brittle cliff with
 *                          crevasses behind it (the pods keep clear of it); a long ramp of ice climbs it from the
 *                          south-east; the magnetometer mast that watches the polar curtains
 *   AMETHYST SCAR          a purple-black canyon to the south, stepped jagged walls of obsidian, translucent violet
 *                          crystal in clusters on its floor and ledges; a side ravine leads down into it
 *   SHIVER DUNES           pale silica sand in thin sharp-crested ridges to the south-west, across the wind
 *   THERMAL HALO           to the east, a low rise of frost-darkened stone round warm vents: steam plumes, small
 *                          warm pools, the only ground here not under ice
 *   SALT MIRROR            a frozen salt plain to the north-west, glazed: the sky lies in it
 *
 * Between them: wind-carved crystal pinnacles and storm-carved glass fins lying along the wind, and on the horizon
 * ridges of glass and an old impact basin's rim. No life of any kind (the directive's rule for this phase).
 */

export const NV_PADS: Record<string, [number, number]> = { lz1: [0, 0], lz2: [420, -1150] };

/** the prevailing wind's heading (radians, x toward z): from the west-south-west */
export const NV_WIND = 0.25;

const GLACIER = { x: -80, z: -260, rx: 1150, rz: 1000 };
const SHELF = { x: 420, z: -1150, r: 430, top: 52 };
/** the ramp's direction from the shelf's centre (atan2(z, x)): east-south-east */
const SHELF_RAMP = 0.62;
const SALT = { x: -900, z: -420, r: 390 };
const SALT_LEVEL = -0.9;
const DUNES = { x: -1250, z: 430, r: 640 };
const HALO = { x: 1060, z: 140, r: 250 };
/** the Amethyst Scar: centre line, half floor width, depth, ends */
export const scarZ = (x: number) => 700 + 90 * Math.sin(x / 430 + 0.6) + 28 * Math.sin(x / 150 + 1.1);
const SCAR = { w: 30, d: 46, x0: -700, x1: 1350, ramp: 150 };

/** the warm pools of the Thermal Halo (levels found on first use) */
const POOLS = [{ x: 1015, z: 112, r: 15 }, { x: 1104, z: 186, r: 10 }, { x: 1066, z: 58, r: 8 }];

const angDiff = (a: number, b: number) => Math.abs(Math.atan2(Math.sin(a - b), Math.cos(a - b)));
const wn = (x: number, y: number) => fbm2(x, y, 2);

export function nvZones(x: number, z: number) {
  const dG = Math.hypot((x - GLACIER.x) / GLACIER.rx, (z - GLACIER.z) / GLACIER.rz) + (fbm2(x / 260, z / 260, 3) - 0.5) * 0.22;
  const glacier = 1 - smoothstep(0.82, 1.05, dG);
  // the shelf: a wavering edge, a cliff except along the ramp
  const sdx = x - SHELF.x, sdz = z - SHELF.z, sd = Math.hypot(sdx, sdz), sa = Math.atan2(sdz, sdx);
  const edge = SHELF.r * (1 + (fbm2(Math.cos(sa) * 2.2 + 4, Math.sin(sa) * 2.2 - 3, 3) - 0.5) * 0.35);
  const ramp = 1 - smoothstep(0.16, 0.36, angDiff(sa, SHELF_RAMP));
  const shelf = 1 - smoothstep(edge, edge + 20, sd);
  const dS = Math.hypot(x - SALT.x, z - SALT.z) / SALT.r + (fbm2(x / 150 + 9, z / 150, 3) - 0.5) * 0.25;
  const salt = 1 - smoothstep(0.78, 1.0, dS);
  const dD = Math.hypot(x - DUNES.x, z - DUNES.z) / DUNES.r + (fbm2(x / 240 - 4, z / 240, 3) - 0.5) * 0.3;
  const dunes = 1 - smoothstep(0.72, 1.05, dD);
  const dH = Math.hypot(x - HALO.x, z - HALO.z) / HALO.r + (fbm2(x / 90 + 2, z / 90, 3) - 0.5) * 0.25;
  const halo = 1 - smoothstep(0.75, 1.1, dH);
  // the canyon: across distance from its centre line, along its length
  const xin = smoothstep(SCAR.x0 - 80, SCAR.x0 + 160, x) * (1 - smoothstep(SCAR.x1 - 160, SCAR.x1 + 80, x));
  const halfW = SCAR.w * (0.75 + 0.5 * fbm2(x / 210, 3.3, 2)) * xin;
  const scarD = Math.abs(z - scarZ(x));
  const scar = xin * (1 - smoothstep(halfW + 18, halfW + 60, scarD));
  return { glacier, dG, shelf, sd, sa, edge, ramp, salt, dS, dunes, dD, halo, dH, scar, scarD, halfW, xin };
}

/** the Thermal Halo's rise of stone, without its pools */
function haloRise(x: number, z: number, dH: number) {
  const rise = (1 - smoothstep(0.15, 1.0, dH)) * 7;
  let knobs = Math.pow(ridged(x / 14, z / 14, 3), 2) * 2.6 + (vnoise(x / 4, z / 4) - 0.5) * 0.5;
  for (const p of POOLS) knobs *= smoothstep(p.r * 0.9, p.r * 2.2, Math.hypot(x - p.x, z - p.z));
  return rise + knobs;
}

const poolLevel: number[] = [];
function poolAt(i: number) {
  if (poolLevel[i] === undefined) {
    const p = POOLS[i];
    poolLevel[i] = rawBase(p.x, p.z) - 0.25;
  }
  return poolLevel[i];
}

/** the fractures of the glacier and the shelf: depth 0..1 */
function fractures(x: number, z: number) {
  // two families of long straight-ish cracks, each broken into segments
  const c1 = bands(x, z, 74, 0.55, 0.011, 40, 3.1, wn);
  const v1 = -x * Math.sin(0.55) + z * Math.cos(0.55), u1 = x * Math.cos(0.55) + z * Math.sin(0.55);
  const m1 = smoothstep(0.46, 0.58, vnoise(v1 / 95 + 1.7, u1 / 74 * 0.93));
  const c2 = bands(x, z, 118, 2.15, 0.008, 60, 8.3, wn);
  const v2 = -x * Math.sin(2.15) + z * Math.cos(2.15), u2 = x * Math.cos(2.15) + z * Math.sin(2.15);
  const m2 = smoothstep(0.55, 0.66, vnoise(v2 / 70 - 4.2, u2 / 118 * 0.91));
  return Math.max(c1 * m1, c2 * m2);
}

/** the ground before the pads are levelled and the pools cut */
function rawBase(x: number, z: number) {
  const Z = nvZones(x, z);
  // rolling ice plain
  let h = (fbm2(x / 2200, z / 2200, 4) - 0.5) * 14 + (fbm2(x / 320, z / 320, 3) - 0.5) * 2.2;
  // Mirror Glacier: smoother still, glossy, the fractures cut in (none near the landing zones)
  const gl = (fbm2(x / 1800, z / 1800, 3) - 0.5) * 6 + (fbm2(x / 420, z / 420, 2) - 0.5) * 0.9;
  h = h + (gl - h) * Z.glacier;
  let padFar = 1;
  for (const id in NV_PADS) { const [px, pz] = NV_PADS[id]; padFar = Math.min(padFar, smoothstep(110, 170, Math.hypot(x - px, z - pz))); }
  h -= fractures(x, z) * 2.2 * Math.max(Z.glacier, 0.35 * (1 - Z.salt) * (1 - Z.dunes) * (1 - Z.halo)) * padFar * (1 - Z.scar);
  // the Salt Mirror: a dead-flat basin floor
  h = h + (SALT_LEVEL + (vnoise(x / 9, z / 9) - 0.5) * 0.04 - h) * Z.salt;
  // Shiver Dunes: thin sharp crests across the wind, gentle windward slopes, steep lee faces
  if (Z.dunes > 0) {
    const u = x * Math.cos(NV_WIND) + z * Math.sin(NV_WIND) + (fbm2(x / 300, z / 300, 3) - 0.5) * 90;
    const f = u / 42 - Math.floor(u / 42);
    const saw = f < 0.78 ? f / 0.78 : (1 - f) / 0.22;
    const amp = 2.5 + 4.5 * fbm2(x / 220 + 5, z / 220, 2);
    h += Math.pow(saw, 1.8) * amp * Z.dunes;
  }
  // the Aurora Shelf: a plateau 52 m up, a brittle cliff round it but for the ramp; crevasses behind the edge
  if (Z.sd < Z.edge + 520) {
    const jag = (ridged(x / 28, z / 28, 3) - 0.5) * 9 * (1 - Z.ramp);
    const W = 16 + 470 * Z.ramp;
    const d = Z.sd + jag;
    const top = SHELF.top + (fbm2(x / 150, z / 150, 2) - 0.5) * 3;
    let k = 1 - smoothstep(Z.edge, Z.edge + W, d);
    // a broken step half way down the cliff
    k = k > 0.02 && k < 0.98 && Z.ramp < 0.5 ? k * 0.85 + 0.15 * smoothstep(0.35, 0.65, k) : k;
    let sh = top * k;
    const inside = Z.edge - Z.sd;
    if (inside > 4 && inside < 80) {
      const e = inside + (vnoise(Z.sa * 30, 1.3) - 0.5) * 8;
      const fr = e / 17 - Math.floor(e / 17);
      const cr = Math.exp(-((fr - 0.5) ** 2) / (2 * 0.03 * 0.03)) * smoothstep(0.42, 0.6, vnoise(Z.sa * 22 + 3, e / 40));
      sh -= cr * 3.2 * (1 - Z.ramp) * smoothstep(4, 14, inside);
    }
    h = Math.max(h, h * (1 - k) + sh);
  }
  // the Amethyst Scar: stepped jagged walls, a rubble floor, a side ravine down from the north rim
  if (Z.scar > 0 || (Z.xin > 0 && Math.abs(x - SCAR.ramp) < 40 && z - scarZ(x) > -Z.halfW - 260 && z < scarZ(x))) {
    const jag = (ridged(x / 24, z / 24, 3) - 0.5) * 9;
    const wall = 16;
    let k = 1 - smoothstep(Z.halfW, Z.halfW + wall, Z.scarD + jag);
    // terraces: ledges and risers
    const t = k * 3;
    k = (Math.floor(t) + smoothstep(0.7, 1.0, t - Math.floor(t))) / 3;
    let depth = SCAR.d * k * Z.xin;
    const dz = z - scarZ(x);
    if (Math.abs(x - SCAR.ramp) < 40 && dz < 0) {
      const rk = 1 - smoothstep(10, 22, Math.abs(x - SCAR.ramp + (vnoise(z / 30, 2.2) - 0.5) * 8));
      const along = smoothstep(-Z.halfW - 230, -Z.halfW + 4, dz);
      depth = Math.max(depth, SCAR.d * along * rk * Z.xin);
    }
    h = h - depth + (fbm2(x / 30, z / 30, 2) - 0.5) * 1.4 * k;
  }
  // the Thermal Halo: a low rise of knobbly stone
  if (Z.halo > 0) h += haloRise(x, z, Z.dH) * Z.halo;
  // far out: ridges of glass and obsidian, and an old impact basin's rim to the south-east
  const out = smoothstep(2300, 4300, Math.max(Math.abs(x), Math.abs(z)));
  if (out > 0) {
    const far = ridged(x / 900, z / 900, 4) * 240 - 40 + (fbm2(x / 1500, z / 1500, 3) - 0.5) * 70;
    const rim = Math.exp(-(((Math.hypot(x - 3700, z - 3000) - 1750) / 280) ** 2)) * 150;
    h = h * (1 - out) + out * (far + rim);
  }
  return h;
}

function raw(x: number, z: number) {
  let h = rawBase(x, z);
  // the warm pools: bowls under their level
  for (let i = 0; i < POOLS.length; i++) {
    const p = POOLS[i], d = Math.hypot(x - p.x, z - p.z);
    if (d < p.r * 1.6) {
      const lv = poolAt(i);
      const bowl = lv - 0.9 * (1 - (d / p.r) ** 2) + smoothstep(p.r * 0.9, p.r * 1.6, d) * 0.6;
      h = Math.min(h, d < p.r ? bowl : h * smoothstep(p.r, p.r * 1.6, d) + bowl * (1 - smoothstep(p.r, p.r * 1.6, d)));
    }
  }
  return h;
}

export const nvHeight = levelPads(NV_PADS, raw);

/** ground layers: 0 glacier ice, 1 salt and frost crust, 2 silica sand, 3 dark frosted scree (rock by slope) */
export function nvSplat(x: number, z: number, out: Float32Array | number[]) {
  const Z = nvZones(x, z);
  const n = fbm2(x / 60, z / 60, 3), m = fbm2(x / 260 + 4, z / 260 - 2, 3);
  const plain = (1 - Z.glacier) * (1 - Z.shelf) * (1 - Z.salt) * (1 - Z.dunes) * (1 - Z.halo) * (1 - Z.scar);
  let ice = Z.glacier * (1 - Z.salt) * (1.2 - 0.6 * smoothstep(0.6, 0.72, n)) + Z.shelf * (0.5 + 0.6 * smoothstep(0.45, 0.65, m)) + plain * (0.5 + 0.4 * m);
  let crust = Z.glacier * 0.6 * smoothstep(0.6, 0.72, n) + Z.shelf * 1.2 + Z.salt * 1.8 + plain * (0.5 - 0.3 * m) + Z.halo * 0.7 * smoothstep(0.7, 1.0, Z.dH);
  let sand = Z.dunes * 1.8 + plain * 0.25 * smoothstep(0.5, 0.7, n) + Z.glacier * 0.15 * smoothstep(0.7, 0.8, m);
  let scree = Z.scar * 1.6 + Z.halo * 1.6 * (1 - smoothstep(0.7, 1.0, Z.dH));
  // the sand thins into wind-streaks over the ice at the dune field's edge
  sand *= 1 - Z.salt;
  ice *= 1 - Z.scar * 0.9; crust *= 1 - Z.scar * 0.7;
  const s = ice + crust + sand + scree + 1e-6;
  out[0] = ice / s; out[1] = crust / s; out[2] = sand / s; out[3] = scree / s;
}

/** the rock's tint: 1 blue ice (glacier fractures, the shelf's cliffs), 0 obsidian (the Scar, the Halo, dark ridges) */
export function nvAux(x: number, z: number) {
  const Z = nvZones(x, z);
  const out = smoothstep(2300, 4300, Math.max(Math.abs(x), Math.abs(z)));
  const farIce = smoothstep(0.45, 0.6, fbm2(x / 1300 + 3, z / 1300, 3));
  const near = clamp(1 - Z.scar - Z.halo, 0, 1);
  return near * (1 - out) + out * farIce;
}

export const NV_WATERS: RegionWater[] = [
  // the salt plain's glaze: frozen brine, mirror-smooth
  { x: SALT.x, z: SALT.z, r: SALT.r * 0.92, level: SALT_LEVEL + 0.035, kind: 'glaze' },
];
// the Thermal Halo's warm pools, steaming
for (let i = 0; i < POOLS.length; i++) NV_WATERS.push({ x: POOLS[i].x, z: POOLS[i].z, r: POOLS[i].r * 1.25, level: poolAt(i), kind: 'warm' });

export function nvWater(x: number, z: number): number | null {
  for (let i = 0; i < POOLS.length; i++) {
    const p = POOLS[i];
    if (Math.hypot(x - p.x, z - p.z) < p.r && nvHeight(x, z) < poolAt(i)) return poolAt(i);
  }
  return null;
}

/** the Thermal Halo's vents (map coordinates, plume scale) */
export const NV_VENTS: { x: number; z: number; s: number }[] = [];
for (let i = 0; i < 7; i++) {
  const a = i * 2.4 + hash2(i, 91) * 0.8, d = 40 + hash2(i, 92) * 120;
  NV_VENTS.push({ x: HALO.x + Math.cos(a) * d, z: HALO.z + Math.sin(a) * d, s: 0.6 + hash2(i, 93) * 0.8 });
}
/** ridges of glass on the horizon (2.6-5.6 km out) */
export const NV_GIANTS: { x: number; z: number; h: number; seed: number }[] = [];
for (let i = 0; i < 22; i++) {
  const a = hash2(i, 81) * Math.PI * 2, d = 2600 + hash2(i, 82) * 3000;
  NV_GIANTS.push({ x: Math.cos(a) * d, z: Math.sin(a) * d, h: 90 + Math.pow(hash2(i, 83), 1.4) * 260, seed: i });
}
/** the magnetometer mast on the shelf (equipment watching the aurora) */
export const NV_MAST = { x: 520, z: -1225, yaw: 0.8 };

/** the props' densities 0..1 (rock, ice and crystal; the scatter thins them with distance) */
export function nvFlora(x: number, z: number) {
  const Z = nvZones(x, z);
  const n = fbm2(x / 50, z / 50, 2), m = fbm2(x / 230 + 7, z / 230 - 3, 3);
  let pad = 1;
  for (const id in NV_PADS) { const [px, pz] = NV_PADS[id]; pad = Math.min(pad, smoothstep(65, 100, Math.hypot(x - px, z - pz))); }
  const mast = smoothstep(10, 20, Math.hypot(x - NV_MAST.x, z - NV_MAST.z));
  const k = pad * mast;
  const pools = nvWater(x, z) !== null ? 0 : 1;
  // the ground cover round the feet comes right up to the pads (not onto the pools, nor the mast's base)
  let padD = 1e9;
  for (const id in NV_PADS) { const [px, pz] = NV_PADS[id]; padD = Math.min(padD, Math.hypot(x - px, z - pz)); }
  const kc = pools * smoothstep(9, 16, padD) * smoothstep(8, 14, Math.hypot(x - NV_MAST.x, z - NV_MAST.z));
  // the ring round the salt plain, the shelf's foot, the canyon's rims
  const saltEdge = Math.exp(-(((Z.dS - 1.02) / 0.12) ** 2));
  const foot = Z.shelf < 0.5 ? Math.exp(-(((Z.sd - Z.edge - 30) / 40) ** 2)) * (1 - Z.ramp) : 0;
  const rim = Z.xin * Math.exp(-(((Z.scarD - Z.halfW - 34) / 26) ** 2));
  const open = (1 - Z.scar) * (1 - Z.halo) * (1 - Z.salt);
  return {
    pinnacle: k * clamp(0.018 * open + saltEdge * 0.45 + Z.dunes * 0.3 * smoothstep(0.45, 0.65, m) + rim * 0.25 + Z.glacier * 0.015, 0, 1),
    fin: k * clamp(open * (0.05 + 0.25 * smoothstep(0.55, 0.7, m)) * (1 - Z.glacier * 0.8) * (1 - Z.shelf) + Z.dunes * 0.3 + saltEdge * 0.25, 0, 1),
    // violet crystal belongs to the canyon (its floor and ledges); a few at the rim where the walls break away
    amethyst: k * pools * clamp(Z.scar * (0.45 + 0.4 * n) + rim * 0.03 + Z.halo * 0.03, 0, 1),
    obsidian: k * pools * clamp(Z.scar * 0.6 + Z.halo * 0.25 + rim * 0.2 + 0.02, 0, 1),
    iceblock: k * clamp(foot * 0.9 + Z.glacier * 0.03 + Z.shelf * 0.04, 0, 1),
    froststone: k * pools * clamp(Z.halo * 0.95, 0, 1),
    sastrugi: k * clamp((Z.glacier * 0.12 + Z.shelf * 0.25 + Z.salt * 0.06 + open * 0.12) * (1 - Z.dunes) * (1 - Z.scar), 0, 1),
    shard: k * pools * clamp(0.06 + 0.14 * smoothstep(0.55, 0.75, n) + Z.scar * 0.2 + saltEdge * 0.15, 0, 1),
    // ground cover: clear ice shards and hoarfrost everywhere, volcanic scree in the canyon, the halo and on the rims
    shardc: kc * clamp(0.3 + 0.35 * smoothstep(0.45, 0.7, n) + Z.glacier * 0.15 + saltEdge * 0.3 - Z.dunes * 0.2, 0, 1),
    scree: kc * clamp(Z.scar * 0.8 + Z.halo * 0.7 + rim * 0.6 + open * 0.15 * smoothstep(0.5, 0.7, m), 0, 1),
  };
}

export const NV_PLACES: RegionPlace[] = [
  { id: 'lz1', name: 'Mirror Glacier (LZ-1)', x: 0, z: 0, r: 140 },
  { id: 'lz2', name: 'Aurora Shelf (LZ-2)', x: NV_PADS.lz2[0], z: NV_PADS.lz2[1], r: 150 },
  { id: 'scar', name: 'Amethyst Scar', x: 300, z: 700, r: 1100, note: 'Purple-black canyon with translucent crystal walls', inside: (x, z) => nvZones(x, z).scar > 0.3 },
  { id: 'halo', name: 'Thermal Halo', x: HALO.x, z: HALO.z, r: HALO.r, note: 'Steam plumes and frost-darkened stone round warm vents' },
  { id: 'dunes', name: 'Shiver Dunes', x: DUNES.x, z: DUNES.z, r: DUNES.r, note: 'Pale silica sand in thin ridges' },
  { id: 'salt', name: 'Salt Mirror', x: SALT.x, z: SALT.z, r: SALT.r, note: 'A frozen, glazed salt plain' },
  { id: 'shelf', name: 'Aurora Shelf', x: SHELF.x, z: SHELF.z, r: 900, note: 'Ice plateau under the polar curtains', inside: (x, z) => nvZones(x, z).shelf > 0.5 },
  { id: 'glacier', name: 'Mirror Glacier', x: GLACIER.x, z: GLACIER.z, r: 1200, note: 'Smooth miles-wide ice with sharp blue fractures', inside: (x, z) => { const Z = nvZones(x, z); return Z.glacier > 0.5 && Z.salt < 0.3 && Z.shelf < 0.5 && Z.scar < 0.3; } },
];

export const NIVALITH: RegionMap = {
  id: 'nivalith', pads: NV_PADS, height: nvHeight, splat: nvSplat, water: nvWater, waters: NV_WATERS, flora: nvFlora, places: NV_PLACES, aux: nvAux,
};

/** whether a map point is in the canyon (the scans' mineral layers, the sounds' echo) */
export function inScar(x: number, z: number) { return nvZones(x, z).scar > 0.5; }
