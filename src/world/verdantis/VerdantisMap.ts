import { clamp, fbm2, hash2, smoothstep, vnoise } from '../../core/math';
import { levelPads, type RegionMap, type RegionPlace, type RegionWater } from '../region/Region';
import { bands, ridged } from '../region/noise';

/*
 * Verdantis's explorable region (Part 2 directive, section 23; IMAGES 25-26), round its two landing zones:
 *
 *   LZ1 MISTROOT MARSH      a root-mat shelf above black shallow water: wide spongy root mats, knobby roots,
 *                           rounded stones, channels of still dark water, mist lying on everything
 *   SPIREFERN CATHEDRAL     (north-west) a stand of giant thorned botanical towers whose long spined limbs, with
 *                           their pale serrated undersides, look from a distance like great open jaws (IMAGE 26):
 *                           plants, immobile but for a slow flex in the wind
 *   LUMEN GLEN              (south-east) a sheltered hollow of glowing sporebeds, yellow lumps and teal orbs
 *   GLASSLEAF FEN           (south-west) a fen of pools under trees with transparent leaf membranes, dripping
 *   LZ2 CRESCENT LOOKOUT    the high ridge to the north-east, above the mist, with the moons Ostra and Pell
 *
 * Plants only: no animals of any kind (the directive's rule for this phase).
 */

export const VD_PADS: Record<string, [number, number]> = { lz1: [0, 0], lz2: [880, -640] };

const CATHEDRAL = { x: -560, z: -420, r: 420 };
const GLEN = { x: 430, z: 380, r: 170 };
/** Lumen Glen's floor stands above the marsh's water table: its own small pool */
const GLEN_FLOOR = 1.3;
const FEN = { x: -620, z: 520, r: 360 };
/** the Crescent Lookout ridge: its crest line and half-width (m) */
const ridgeD = (x: number, z: number) => {
  // distance from a line through LZ2 running north-west to south-east, wavering
  const u = (x - 880) * 0.707 - (z + 640) * 0.707, v = (x - 880) * 0.707 + (z + 640) * 0.707;
  return { across: u + (fbm2(v / 300, 3.3, 3) - 0.5) * 80, along: v };
};
const MARSH_LEVEL = 0;

export function vdZones(x: number, z: number) {
  const dM = Math.hypot(x / 760, z / 700) + (fbm2(x / 220, z / 220, 3) - 0.5) * 0.3;
  const marsh = 1 - smoothstep(0.75, 1.05, dM);
  const dC = Math.hypot((x - CATHEDRAL.x) / CATHEDRAL.r, (z - CATHEDRAL.z) / CATHEDRAL.r) + (fbm2(x / 180 + 2, z / 180, 3) - 0.5) * 0.35;
  const cathedral = 1 - smoothstep(0.8, 1.1, dC);
  const dG = Math.hypot((x - GLEN.x) / GLEN.r, (z - GLEN.z) / GLEN.r) + (fbm2(x / 90, z / 90, 2) - 0.5) * 0.25;
  const glen = 1 - smoothstep(0.85, 1.15, dG);
  const dF = Math.hypot((x - FEN.x) / FEN.r, (z - FEN.z) / FEN.r) + (fbm2(x / 160 + 6, z / 160, 3) - 0.5) * 0.3;
  const fen = 1 - smoothstep(0.8, 1.05, dF);
  const R = ridgeD(x, z);
  const ridge = 1 - smoothstep(120, 260, Math.abs(R.across)) ;
  return { marsh, cathedral, glen, fen, ridge, dG, across: R.across, along: R.along };
}

function raw(x: number, z: number) {
  const Z = vdZones(x, z);
  // rolling wet country a few metres above the marsh
  let h = 2.4 + (fbm2(x / 1400, z / 1400, 4) - 0.5) * 8 + (fbm2(x / 160, z / 160, 3) - 0.5) * 1.6;
  // the marsh: dark root mats humped a little above still water, black pools between them, channels winding through
  const mat = MARSH_LEVEL + 0.16 + (fbm2(x / 34, z / 34, 3) - 0.5) * 0.8 + (vnoise(x / 7, z / 7) - 0.5) * 0.12;
  const pool = smoothstep(0.66, 0.8, vnoise(x / 19 + 3.1, z / 19 - 1.7)) * 0.55;
  // winding channels: the crests of a ridged field, branching like a drainage net
  const chan = smoothstep(0.8, 0.93, ridged(x / 260 + 1.3, z / 260 - 0.7, 3));
  const marsh = mat - pool - chan * 0.8;
  h = h + (marsh - h) * Z.marsh;
  // the LZ1 root-mat shelf: half a metre above the water
  const sh = 1 - smoothstep(55, 95, Math.hypot(x, z) + (vnoise(x / 20, z / 20) - 0.5) * 20);
  h = h + (0.55 + (fbm2(x / 15, z / 15, 2) - 0.5) * 0.15 - h) * sh;
  // the cathedral's floor: a raised bank of roots and old fronds
  h += Z.cathedral * (1.5 + Math.pow(1 - Math.abs(vnoise(x / 26, z / 26) * 2 - 1), 3) * 1.1);
  // Lumen Glen: a sheltered hollow in a low wooded rise, steep banks round a floor above the marsh's water table and
  // a small pool at its heart
  const bowl = GLEN_FLOOR + (fbm2(x / 40, z / 40, 2) - 0.5) * 0.8 + smoothstep(0.3, 0.95, Z.dG) * 3.2 - (1 - smoothstep(0.0, 0.22, Z.dG)) * 0.9;
  h = h + (bowl - h) * Z.glen;
  // Glassleaf Fen: low ground of pools between tussocks
  const fenH = -0.02 + (fbm2(x / 22, z / 22, 3) - 0.5) * 1.0;
  h = h + (fenH - h) * Z.fen;
  // the Crescent Lookout: a ridge rising 70 m above the marsh, its crest broken by knolls
  // a broad flat-topped crest (the lookout's landing shelf on it), knolls along it away from the pad
  const crest = 1 - smoothstep(70, 250, Math.abs(Z.across));
  h += Math.pow(crest, 1.4) * (68 + ridged(Z.along / 400, 1.7, 3) * 14 * smoothstep(150, 420, Math.abs(Z.along)) - smoothstep(600, 1400, Math.abs(Z.along)) * 40);
  // far out: hills under forest
  const out = smoothstep(2400, 4200, Math.max(Math.abs(x), Math.abs(z)));
  if (out > 0) h = h * (1 - out) + out * ((fbm2(x / 1700, z / 1700, 4) - 0.5) * 90 + 20);
  return h;
}

export const vdHeight = levelPads(VD_PADS, raw);

/** ground layers: 0 moss and grass mat, 1 black peat mud, 2 root mat and litter, 3 glowing spore soil (rock by slope) */
export function vdSplat(x: number, z: number, out: Float32Array | number[]) {
  const Z = vdZones(x, z);
  const n = fbm2(x / 30, z / 30, 3), m = fbm2(x / 120 + 4, z / 120 - 2, 3);
  const h = vdHeight(x, z);
  const nearWater = 1 - smoothstep(0.05, 0.4, h - MARSH_LEVEL);
  let moss = 0.7 + 0.3 * n, mud = (Z.marsh + Z.fen) * nearWater * 1.4, roots = Z.marsh * smoothstep(0.45, 0.65, m) * 0.9 + Z.cathedral * 0.9, spore = Z.glen * 1.4;
  moss *= 1 - 0.5 * Z.cathedral;
  mud += Z.fen * smoothstep(0.5, 0.65, n) * 0.5;
  roots += smoothstep(0.62, 0.75, n) * 0.3;
  const s = moss + mud + roots + spore + 1e-6;
  out[0] = moss / s; out[1] = mud / s; out[2] = roots / s; out[3] = spore / s;
}

export const VD_WATERS: RegionWater[] = [
  // the marsh's water table, which also fills the fen's pools and the country's low hollows
  { x: -200, z: 180, r: 1150, level: MARSH_LEVEL, kind: 'marsh' },
  { x: GLEN.x, z: GLEN.z, r: 45, level: GLEN_FLOOR - 0.35, kind: 'glow' },
];

export function vdWater(x: number, z: number): number | null {
  for (const w of VD_WATERS) if (Math.hypot(x - w.x, z - w.z) < w.r && vdHeight(x, z) < w.level) return w.level;
  return null;
}

/** plant densities 0..1 */
export function vdFlora(x: number, z: number) {
  const Z = vdZones(x, z);
  const n = fbm2(x / 40, z / 40, 2), m = fbm2(x / 180 + 7, z / 180 - 3, 3);
  let pad = 1;
  for (const id in VD_PADS) { const [px, pz] = VD_PADS[id]; pad = Math.min(pad, smoothstep(48, 80, Math.hypot(x - px, z - pz))); }
  const wet = vdWater(x, z) !== null;
  const k = pad * (wet ? 0 : 1);
  // the ground cover round the feet comes right up to the pads
  let padD = 1e9;
  for (const id in VD_PADS) { const [px, pz] = VD_PADS[id]; padD = Math.min(padD, Math.hypot(x - px, z - pz)); }
  const kc = (wet ? 0 : 1) * smoothstep(9, 16, padD);
  const kw = pad; // plants that stand in water
  const ridge = Z.ridge;
  return {
    // giant thorned towers: the cathedral, a few scattered over the country and along the ridge's flanks
    spirefern: kw * clamp(Z.cathedral * 0.9 + (1 - Z.cathedral) * (0.08 + 0.12 * smoothstep(0.55, 0.7, m)) * (1 - Z.glen) * (1 - ridge * 0.6), 0, 1),
    // medium jaw-limbed trees and spiny crowns
    jawtree: k * clamp(0.2 + 0.25 * m + Z.cathedral * 0.25 - Z.glen * 0.3 + ridge * 0.15, 0, 1),
    spinebush: k * clamp(0.25 + 0.3 * n + Z.marsh * 0.15, 0, 1),
    glassleaf: k * clamp(Z.fen * 0.85 + Z.glen * 0.35, 0, 1),
    // the ground cover
    grass: k * clamp(0.75 + 0.25 * n - Z.glen * 0.3 - Z.fen * 0.2, 0, 1),
    broadleaf: k * clamp(0.2 + 0.4 * smoothstep(0.5, 0.7, n) + Z.glen * 0.3 + Z.cathedral * 0.25, 0, 1),
    lumps: k * clamp(Z.glen * 0.9 + 0.08 + 0.15 * smoothstep(0.65, 0.8, n), 0, 1),
    orbs: k * clamp(Z.glen * 0.8 + Z.marsh * 0.15 * smoothstep(0.6, 0.75, m), 0, 1),
    roots: kw * clamp(Z.marsh * 0.6 + Z.cathedral * 0.5, 0, 1),
    stone: k * clamp(0.12 + Z.marsh * 0.15 + ridge * 0.3, 0, 1),
    reeds: clamp(Z.marsh * (wet ? 0.7 : 0.15) + Z.fen * (wet ? 0.5 : 0.1), 0, 1) * pad,
    // ground cover: moss cushions and sprigs everywhere damp, fallen twigs, fronds and fungi under the big plants
    mossc: kc * clamp(0.6 + 0.3 * n + Z.marsh * 0.2 + Z.glen * 0.2, 0, 1),
    litter: kc * clamp(0.12 + Z.cathedral * 0.6 + Z.glen * 0.25 + 0.2 * smoothstep(0.5, 0.7, m), 0, 1),
  };
}

export const VD_PLACES: RegionPlace[] = [
  { id: 'lz1', name: 'Mistroot Marsh (LZ-1)', x: 0, z: 0, r: 140 },
  { id: 'lz2', name: 'Crescent Lookout (LZ-2)', x: 880, z: -640, r: 150 },
  { id: 'cathedral', name: 'Spirefern Cathedral', x: CATHEDRAL.x, z: CATHEDRAL.z, r: CATHEDRAL.r, note: 'Giant thorned botanical towers' },
  { id: 'glen', name: 'Lumen Glen', x: GLEN.x, z: GLEN.z, r: GLEN.r + 30, note: 'Sheltered glowing sporebeds' },
  { id: 'fen', name: 'Glassleaf Fen', x: FEN.x, z: FEN.z, r: FEN.r, note: 'Transparent leaf membranes and dripping canopies' },
  { id: 'marsh', name: 'Mistroot Marsh', x: 0, z: 0, r: 720, note: 'Black shallow water and wide root mats' },
  { id: 'lookout', name: 'Crescent Lookout', x: 880, z: -640, r: 1400, note: 'High ridge with views of Ostra and Pell', inside: (x, z) => vdZones(x, z).ridge > 0.5 },
];

export const VERDANTIS: RegionMap = {
  id: 'verdantis', pads: VD_PADS, height: vdHeight, splat: vdSplat, water: vdWater, waters: VD_WATERS, flora: vdFlora, places: VD_PLACES,
};

/** the glowing places (Lumen Glen's light) for the scene's own lights */
export const VD_GLOW = { x: GLEN.x, z: GLEN.z, r: GLEN.r };
void hash2;
