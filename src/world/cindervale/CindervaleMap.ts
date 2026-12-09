import { clamp, fbm2, hash2, smoothstep, vnoise } from '../../core/math';
import { levelPads, type RegionMap, type RegionPlace, type RegionWater } from '../region/Region';
import { bands, ridged } from '../region/noise';

/*
 * Cindervale's explorable region (Part 2 directive, section 22; IMAGES 23-24), round its two certified landing zones:
 *
 *   LZ1 NEEDLE SEA SHELF     a raised tabular rock shelf at the edge of the Needle Sea: hundreds of eroded black
 *                            spires standing out of dark, wet, reflective flats with shallow brine films and pools
 *   LZ2 TWINFLARE ESCARPMENT the top of the wide plateau to the east; its west-facing cliffs carry glassy mineral
 *                            facings that glow when both red stars light them
 *   REDGLASS BASIN           (south-west) red-orange reflective crust with shallow conductive brine channels
 *   RIFT OF MIRRORS          (north) a long fracture valley floored with bright mineral precipitates, mirror pools
 *                            and fumaroles
 *   FAINT HORIZON STATION    a small automated survey beacon beside the shelf (a research prop: no crew)
 *
 * Huge sharp spires stand on the far horizon. The pools are chloride-sulphate brines: at 40-160 °C and 0.45 bar open
 * water would boil away, brines stay liquid (a documented choice, see the data file). No plants, no animals.
 */

export const CV_PADS: Record<string, [number, number]> = { lz1: [0, 0], lz2: [820, 560] };

const NEEDLE = { x: -380, z: -260, r: 820 };
const REDGLASS = { x: -880, z: 1080, r: 400 };
const SHELF = { x: 20, z: -10, r: 160 };
export const CV_STATION = { x: 150, z: -96, yaw: 2.3 };
/** the rift's centre line, its half-width and depth */
const riftZ = (x: number) => -1380 + 140 * Math.sin(x / 520 + 0.4) + 38 * Math.sin(x / 170);
const RIFT_W = 36, RIFT_D = 26;
/** the escarpment's signed distance (m, positive on the plateau) */
const scarp = (x: number, z: number) => x * 0.83 + z * 0.56 + (fbm2(x / 300 + 5.1, z / 300 - 2.2, 3) - 0.5) * 120 - 540;

/** the brine table of the Needle Sea flats, the Redglass basin's, the rift floor's mirror pools */
const NEEDLE_LEVEL = -0.22, REDGLASS_LEVEL = -1.95;
const RIFT_FLOOR = -RIFT_D + 0.8;

/** region weights at a map point */
export function cvZones(x: number, z: number) {
  const dN = Math.hypot((x - NEEDLE.x) / NEEDLE.r, ((z - NEEDLE.z) / NEEDLE.r) * 1.1) + (fbm2(x / 260, z / 260, 3) - 0.5) * 0.3;
  const needle = 1 - smoothstep(0.75, 1.05, dN);
  const dR = Math.hypot((x - REDGLASS.x) / REDGLASS.r, (z - REDGLASS.z) / REDGLASS.r) + (fbm2(x / 180 + 3, z / 180, 3) - 0.5) * 0.3;
  const red = 1 - smoothstep(0.8, 1.1, dR);
  const s = scarp(x, z);
  const plateau = smoothstep(-8, 8, s);
  const rz = Math.abs(z - riftZ(x)) + (fbm2(x / 90, z / 90, 2) - 0.5) * 12;
  const rift = 1 - smoothstep(RIFT_W * 0.55, RIFT_W, rz);
  const dS = Math.hypot(x - SHELF.x, z - SHELF.z) / SHELF.r + (fbm2(x / 70 + 9, z / 70, 3) - 0.5) * 0.25;
  const shelf = 1 - smoothstep(0.88, 1.0, dS);
  return { needle, red, plateau, s, rift, rz, shelf };
}

/** the unlevelled ground (m) */
function raw(x: number, z: number) {
  const Z = cvZones(x, z);
  // the open ground stands a metre or two above the brine table (only the flats and the basin hold liquid)
  let h = 1.6 + (fbm2(x / 2000, z / 2000, 4) - 0.5) * 3.2 + (fbm2(x / 260, z / 260, 3) - 0.5) * 1.1;
  // the Needle Sea: low, wet flats with ripples of mineral crust a few centimetres high, just about at the brine table
  const ripple = Math.pow(bands(x, z, 3.2, 0.6, 0.16, 14, 2.1, fbm2), 2) * 0.06;
  const flats = NEEDLE_LEVEL - 0.04 + (fbm2(x / 38, z / 38, 3) - 0.5) * 0.6 + (fbm2(x / 9, z / 9, 2) - 0.5) * 0.1 + ripple;
  h = h + (flats - h) * Z.needle;
  // the LZ1 shelf: a tabular rock shelf 1.8 m above the flats with a short broken edge
  h = h + (1.8 + (fbm2(x / 50, z / 50, 3) - 0.5) * 0.5 - h) * Z.shelf;
  // the Redglass basin: a shallow bowl; braided conductive channels cut into its crust
  const ch = Math.max(bands(x, z, 26, 1.1, 0.06, 60, 4.4, fbm2), bands(x, z, 41, -0.5, 0.05, 80, 7.7, fbm2) * 0.8);
  const basin = REDGLASS_LEVEL + 0.25 + (fbm2(x / 60, z / 60, 3) - 0.5) * 0.4 - ch * 0.55;
  h = h + (basin - h) * Z.red;
  // the Twinflare escarpment: a 42 m plateau with a second tier, a talus apron at the foot of the cliff
  const top = 42 + (fbm2(x / 220, z / 220, 3) - 0.5) * 5 + 7 * smoothstep(150, 162, Z.s) + (fbm2(x / 30, z / 30, 2) - 0.5) * 0.6;
  const apron = 4 * Math.exp(-(((Z.s + 22) / 14) ** 2)) * (0.6 + 0.4 * vnoise(x / 8, z / 8));
  h = h + apron * (1 - Z.plateau);
  h = h + (top - h) * Z.plateau;
  // the Rift of Mirrors: steep walls with a ledge, a flat floor of precipitates
  const wall = 1 - smoothstep(RIFT_W * 0.45, RIFT_W, Z.rz);
  const ledge = 1 - smoothstep(RIFT_W * 0.75, RIFT_W * 0.85, Z.rz);
  h -= RIFT_D * wall * 0.72 + RIFT_D * 0.28 * ledge * wall;
  if (Z.rift > 0) h += (fbm2(x / 20, z / 20, 2) - 0.5) * 0.7 * Z.rift;
  // far out the country rolls on, with mesas
  const out = smoothstep(2600, 4400, Math.max(Math.abs(x), Math.abs(z)));
  if (out > 0) h = h * (1 - out) + out * ((fbm2(x / 1600, z / 1600, 4) - 0.5) * 70 + smoothstep(0.55, 0.62, ridged(x / 900, z / 900, 3)) * 60);
  return h;
}

export const cvHeight = levelPads(CV_PADS, raw);

/** ground layers: 0 rose-grey dust, 1 dark wet flats, 2 white precipitate crust, 3 red glass crust (rock by slope) */
export function cvSplat(x: number, z: number, out: Float32Array | number[]) {
  const Z = cvZones(x, z);
  const n = fbm2(x / 40, z / 40, 3), m = fbm2(x / 150 + 4, z / 150 - 2, 3);
  const h = cvHeight(x, z);
  let dust = (0.4 + 0.6 * (1 - Z.needle) * (1 - Z.red)) * (1 - 0.85 * Z.needle), wet = Z.needle * (1.0 + 0.4 * n), crust = 0, red = Z.red * 1.2;
  // the flats: drier crust on the ripple tops, white salt round the waterline
  const nearBrine = 1 - smoothstep(0.03, 0.22, Math.abs(h - NEEDLE_LEVEL - 0.08));
  crust += Z.needle * nearBrine * 0.6 * smoothstep(0.45, 0.7, m);
  dust += Z.needle * smoothstep(0.7, 0.8, n) * 0.35;
  // the shelf and the plateau: dust over rock, wind-cleared patches of wet-dark glassy rock
  wet += (Z.shelf + Z.plateau) * smoothstep(0.66, 0.76, m) * 0.5;
  // the rift: precipitates on the floor and the ledge
  crust += Z.rift * 2.2 + (1 - smoothstep(RIFT_W, RIFT_W * 1.6, Z.rz)) * 0.4;
  // the basin's rim: red fading into the dust
  red += smoothstep(0.6, 0.72, m) * (1 - Z.plateau) * 0.15;
  const s = dust + wet + crust + red + 1e-6;
  out[0] = dust / s; out[1] = wet / s; out[2] = crust / s; out[3] = red / s;
}

/** liquid surfaces: the Needle Sea's brine table, the Redglass basin, the rift's mirror pools */
export const CV_WATERS: RegionWater[] = [
  { x: NEEDLE.x, z: NEEDLE.z, r: NEEDLE.r + 140, level: NEEDLE_LEVEL, kind: 'brine' },
  { x: REDGLASS.x, z: REDGLASS.z, r: REDGLASS.r + 90, level: REDGLASS_LEVEL, kind: 'redglass' },
];
for (let x = -1500; x <= 1200; x += 270) CV_WATERS.push({ x, z: riftZ(x), r: 30, level: RIFT_FLOOR - 0.35, kind: 'mirror' });

export function cvWater(x: number, z: number): number | null {
  for (const w of CV_WATERS) if (Math.hypot(x - w.x, z - w.z) < w.r && cvHeight(x, z) < w.level) return w.level;
  return null;
}

/** fumaroles: geothermal outgassing (plumes), in the rift and at the foot of the escarpment */
export const CV_VENTS: { x: number; z: number; s: number }[] = [];
for (let i = 0; i < 9; i++) {
  const x = -1400 + i * 300 + hash2(i, 61) * 120;
  CV_VENTS.push({ x, z: riftZ(x) + (hash2(i, 62) - 0.5) * 20, s: 0.8 + hash2(i, 63) * 0.8 });
}
for (let i = 0; i < 4; i++) {
  // on the apron below the cliffs (a point on the escarpment line: x*0.83 + z*0.56 = 520)
  const t = -300 + i * 260, x = 430 + t * 0.56, z = 260 - t * 0.83;
  CV_VENTS.push({ x, z, s: 0.6 + hash2(i, 64) * 0.5 });
}

/** the giant spires on the far horizon (IMAGE 24's huge silhouettes) */
export const CV_GIANTS: { x: number; z: number; h: number; seed: number }[] = [];
for (let i = 0; i < 26; i++) {
  const a = hash2(i, 71) * Math.PI * 2, d = 2400 + hash2(i, 72) * 3200;
  CV_GIANTS.push({ x: Math.cos(a) * d, z: Math.sin(a) * d, h: 110 + Math.pow(hash2(i, 73), 1.5) * 230, seed: i });
}

/** rock and mineral densities 0..1 (the scatter thins them with distance) */
export function cvFlora(x: number, z: number) {
  const Z = cvZones(x, z);
  const n = fbm2(x / 60, z / 60, 2), m = fbm2(x / 230 + 7, z / 230 - 3, 3);
  let pad = 1;
  for (const id in CV_PADS) { const [px, pz] = CV_PADS[id]; pad = Math.min(pad, smoothstep(60, 95, Math.hypot(x - px, z - pz))); }
  const station = smoothstep(14, 26, Math.hypot(x - CV_STATION.x, z - CV_STATION.z));
  const k = pad * station;
  const water = cvWater(x, z) !== null;
  const wet = water ? 0.6 : 1;
  // the ground cover round the feet comes right up to the pads (not onto the brine, nor the station's floor)
  let padD = 1e9;
  for (const id in CV_PADS) { const [px, pz] = CV_PADS[id]; padD = Math.min(padD, Math.hypot(x - px, z - pz)); }
  const kc = (water ? 0 : 1) * smoothstep(9, 16, padD) * smoothstep(12, 20, Math.hypot(x - CV_STATION.x, z - CV_STATION.z));
  return {
    // the Needle Sea's spires: dense in its heart, thinning toward its edge; a few out on the open ground
    spire: k * clamp(Z.needle * (0.45 + 0.55 * smoothstep(0.35, 0.65, m)) * (1 - Z.shelf) + (1 - Z.needle) * (1 - Z.plateau) * (1 - Z.red) * 0.035, 0, 1),
    // fractured tabular slabs on the flats and the plateau's edge
    slab: k * clamp(Z.needle * 0.35 * wet + Z.plateau * smoothstep(-5, 40, Z.s) * (1 - smoothstep(60, 120, Z.s)) * 0.5 + (1 - Z.needle) * 0.06, 0, 1),
    // loose stones everywhere dry, fewer on the wet flats
    rubble: k * clamp(0.35 + 0.4 * n - Z.needle * 0.25 + Z.plateau * 0.2 - Z.rift * 0.2, 0, 1),
    // white precipitate clusters on the rift floor and round the brine's margins
    precip: k * clamp(Z.rift * (0.5 + 0.5 * n) + Z.needle * 0.06, 0, 1),
    // the escarpment's glassy facings, just under the plateau edge
    facet: clamp(Math.exp(-(((Z.s + 3) / 6) ** 2)) * (0.5 + 0.5 * n), 0, 1),
    // ground cover: basalt gravel and ventifacts everywhere dry, salt on the rift floor and the brine margins, red
    // glass blades in the Redglass basin
    grit: kc * clamp(0.55 + 0.3 * n - Z.rift * 0.3 - Z.red * 0.4, 0, 1),
    saltc: kc * clamp(Z.rift * (0.6 + 0.4 * n) + (water ? 0 : 1) * Z.needle * 0.12, 0, 1),
    glassc: kc * clamp(Z.red * 0.8, 0, 1),
  };
}

/** the named places */
export const CV_PLACES: RegionPlace[] = [
  { id: 'lz1', name: 'Needle Sea Shelf (LZ-1)', x: 0, z: 0, r: 150 },
  { id: 'lz2', name: 'Twinflare Escarpment (LZ-2)', x: 820, z: 560, r: 160 },
  { id: 'station', name: 'Faint Horizon Station', x: CV_STATION.x, z: CV_STATION.z, r: 40, note: 'Automated survey beacon: wind, dust, radiation and both stars logged' },
  { id: 'needle', name: 'The Needle Sea', x: NEEDLE.x, z: NEEDLE.z, r: NEEDLE.r, note: 'Hundreds of eroded black spires along reflective flats' },
  { id: 'redglass', name: 'Redglass Basin', x: REDGLASS.x, z: REDGLASS.z, r: REDGLASS.r + 60, note: 'Red-orange reflective crust with shallow conductive channels' },
  { id: 'scarp', name: 'Twinflare Escarpment', x: 1100, z: 900, r: 900, note: 'Wide plateaus whose cliffs glow when both stars light them', inside: (x, z) => scarp(x, z) > -30 },
  { id: 'rift', name: 'Rift of Mirrors', x: 0, z: -1380, r: 1500, note: 'A fracture valley floored with bright mineral precipitates', inside: (x, z) => inRift(x, z) },
];

export const CINDERVALE: RegionMap = {
  id: 'cindervale', pads: CV_PADS, height: cvHeight, splat: cvSplat, water: cvWater, waters: CV_WATERS, flora: cvFlora, places: CV_PLACES,
};

/** is a map point in the rift (the place check above uses a broad circle) */
export function inRift(x: number, z: number) { return Math.abs(z - riftZ(x)) < RIFT_W * 1.2; }
