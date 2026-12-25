import * as THREE from 'three';
import type { Realm } from './field';
import type { Dive } from './dive';
import type { At, Step, World } from './jobtypes';
import type { Animal } from './minds';
import './minds_mars';
import './gaits_mars';
import './voice_mars';
import { MARS_HERDS } from './herds_mars';
import { household } from './household';
import { MARS, MARS_OWN } from './species/mars';
import type { Species, Tool } from './species/types';
import { TARN, TARN_OWN } from './species/tarn';
import { COLOSSI } from './species/colossi';
import { COLOSSI_MARS } from './species/colossi_mars';
import './colossi_mars';
import './colossi_mars2';
import './colossi_mars3';
import './colossi_mars4';
import './colossi_mars5';
import './colossi_mars6';
import './voice_colossi_mars';
import { SHOW } from './colossi';
import { giants } from './colossi';
import './colossi2';
import './colossi3';
import './voice_colossi'; import './voice_brood';
import { TARN_WORLD } from './jobs_tarn';
import { MARS_WORLD } from './jobs_mars';
import { buildTarn, tickTarn } from './land_tarn';
import { buildMars, tickMars } from './land_mars';
import { jupiter } from './set_jupiter';
import { BRINE } from './realm_tarn';
import { TARN_CENSUS } from './brood/tarn';
import { MARS_CENSUS } from './brood/mars';
import { POOLS } from './realm_mars';
import type { Sheet } from './brood/census';
import { gaveMars, layMars, lidMars } from './stage_mars';
import { clamp, smooth } from '../core/globals';
export interface Herd { sp: string; n: number; seed: number; at?: At[]; zone?: number; spread?: number; lift?: number; /** size, when it is not left to the depth */ k?: number; /** for what hangs: how far above the floor */ low?: number; }
/** what makes one deep place itself, apart from its shape */
export interface Setting { /** brings on the great ones */ giants?: (d: Dive) => void; /** how the chart shows a place that has no floor */ chart?: (d: Dive, g: CanvasRenderingContext2D, X: (x: number) => number, Z: (z: number) => number, vis: (x: number, z: number) => boolean, mpp: number, r: () => number) => void; /** where loose bits drift, where there is no ground for them to lie on */ loose?: (d: Dive, r: () => number) => THREE.Vector3; /** a place that moves: things put there go with it */ live?: (d: Dive, name: string, o: THREE.Vector3) => boolean; /** the faint light of each region, by its number: what the dark there is made of */ glow?: number[][]; /** whatever the place keeps for itself */ state?: any; world: World; /** the thousand others */ census?: Sheet; /** how they are to be dealt out: see brood/census.ts */ deal?: { dens?: number; grow?: number; deep?: Set<number>; pools?: [number, number, number, number, number, number, number][]; }; /** regions with daylight in them, where the beds grow paler */ day?: number[]; species: Species[]; herds: Herd[]; dock: { p: [number, number, number]; yaw: number; /** moored: the camera stands this far round to the side */ turn?: number }; build: (d: Dive) => Promise<void>; tick: (d: Dive, dt: number) => void; wind: (d: Dive) => number; dust: number; lampCol: number; sonCol: [number, number, number]; top: number; open: boolean; crushWord: string; lossWord: string; /** where one wakes after losing */ topName: string; hideHull?: boolean; pick: (R: Realm, zone: number, r: () => number, lift: number) => THREE.Vector3 | null; tide?: (d: Dive, dt: number) => number; flow?: (d: Dive, o: THREE.Vector3, dt: number) => void; floating?: (d: Dive) => boolean; floatGoal?: { p: THREE.Vector3; r: number }; downGoal?: (m: number, d: Dive) => { p: THREE.Vector3; r: number } | null; rock?: (d: Dive, p: THREE.Vector3, t: Tool) => void; stepBegun?: (d: Dive, s: Step) => void; /** something has been picked up, set down, finished */ took?: (d: Dive, m: string, i: number) => void; gave?: (d: Dive, m: string, i: number) => void; finished?: (d: Dive, id: string) => void; /** what the animals do, for the place to answer */ on?: (d: Dive, e: string, a: Animal) => void; }
/** a random open place in a region: on the plain by its share of the map, underground by its halls */
export const pickIn = (R: Realm, zone: number, r: () => number, lift: number) => { const N = R.nodes.filter(n => n.r > 0 && n.zone === zone); if (N.length) { const n = N[Math.floor(r() * N.length)], e = n.e || [n.r, n.r, n.r]; return new THREE.Vector3(n.p[0] + (r() - .5) * 1.5 * e[0], n.p[1] + (r() - .5) * .8 * e[1], n.p[2] + (r() - .5) * 1.5 * e[2]); } for (let i = 0; i < 300; i++) { const x = (r() - .5) * R.half * 1.8, z = (r() - .5) * R.half * 1.8, c = R.column(x, z); if (Math.hypot(x, z) > R.half * .84) continue; let b = 0; for (let k = 1; k < 14; k++) if (c.w[k] > c.w[b]) b = k; if (b !== zone || c.w[b] < .4) continue; return new THREE.Vector3(x, c.h + lift * (.5 + r()) + 2, z); } return null; };
const tarn: Setting = {
  /* Duckwalk, Stonerows, Stalls, Kettle Row, Hayloft, Drop, Threshing Floor, Pantry, Rib, Lost Property, Stair, Well, slope, Undercroft */
  glow: [[0, 0, 0], [0, .001, .001], [.003, .002, .010], [.017, .0065, .002], [.0015, .012, .011], [.001, .0045, .013], [.0055, .0095, .0085], [.0055, .012, .014], [.012, .0060, .0040], [.010, .0085, .0050], [.0042, .0040, .013], [.0022, .0028, .0085], [.002, .0062, .0088], [.0042, .0088, .0030]],
  world: TARN_WORLD, census: TARN_CENSUS, species: [...TARN, ...TARN_OWN, ...COLOSSI], giants, dock: { p: [0, -7.5, 70], yaw: Math.PI }, build: buildTarn, tick: tickTarn, dust: 0x8b8268, lampCol: 0xffecd2, sonCol: [1.0, .78, .46], top: 0, open: true, crushWord: 'Crushed', topName: 'the hoist, in a blanket', lossWord: 'COOT came up on the winch. What you were carrying did not.', pick: pickIn, wind: d => [0, .10, .5, 1, .3][d.tide] * Math.exp(-d.depth / 200),
  floating: d => { const c = d.craft.p; return c.y > BRINE.y - 1.6 && c.y < BRINE.y + 4.2 && d.craft.speed < 3 && Math.hypot(c.x - BRINE.x, c.z - BRINE.z) < 150; }, floatGoal: { p: new THREE.Vector3(BRINE.x + 30, BRINE.y + 1, BRINE.z), r: 40 }, downGoal: m => m < 1000 ? { p: new THREE.Vector3(250, -m - 9, -900), r: 30 } : m < 2400 ? { p: new THREE.Vector3(500, -m - 9, 1720), r: 40 } : { p: new THREE.Vector3(300, -m - 9, 3120), r: 80 },
  herds: [
    { sp: 'ferracaris', n: 9, zone: 0, seed: 1, lift: 6 }, { sp: 'ferracaris', n: 4, seed: 2, spread: 30, at: [['g', 95, 150, 1], ['g', 210, 20, 1], ['g', -120, 130, 1], ['g', 160, -90, 1]] }, { sp: 'ferracaris', n: 6, zone: 1, seed: 3, lift: 8 }, { sp: 'ferracaris', n: 3, zone: 3, seed: 4, lift: 6 },
    { sp: 'breaker', n: 7, zone: 0, seed: 5, lift: 6 }, { sp: 'breaker', n: 3, seed: 6, spread: 24, at: [['g', 230, 110, 1], ['g', 40, 260, 1], ['g', -170, 60, 1]] }, { sp: 'breaker', n: 4, zone: 1, seed: 7, lift: 6 },
    { sp: 'maw', n: 3, seed: 8, spread: 8, at: [['g', 428, 316, 1], ['g', 446, 280, 1], ['g', 400, 262, 1]] }, { sp: 'maw', n: 5, zone: 0, seed: 9, lift: 4 }, { sp: 'maw', n: 4, zone: 1, seed: 10, lift: 4 }, { sp: 'maw', n: 3, zone: 6, seed: 11, lift: 4 },
    { sp: 'mimic', n: 1, seed: 12, at: [['c', 'rr2', 8, -4, 1]] }, { sp: 'mimic', n: 1, seed: 13, at: [['c', 'rr4', 6, 4, 1]] }, { sp: 'mimic', n: 5, seed: 14, spread: 14, at: [['c', 'lost', 20, 10, 1], ['c', 'lost', -26, 12, 1], ['c', 'lost', 6, -24, 1], ['c', 'lost', -10, 26, 1], ['c', 'lost', 40, -8, 1]] }, { sp: 'mimic', n: 3, zone: 1, seed: 15, lift: 6 },
    { sp: 'architect', n: 3, seed: 16, spread: 8, at: [['c', 'rr5', 4, 4, 1], ['c', 'rr3', 4, 4, 1], ['c', 'rr4', -10, -6, 1]] }, { sp: 'architect', n: 4, seed: 17, spread: 16, at: [['g', -960, -1130, 1], ['g', -1170, -1120, 1], ['g', -820, -1210, 1], ['g', -1360, -940, 1]] }, { sp: 'architect', n: 1, seed: 18, spread: 6, at: [['p', 318, -690, -880]] },
    { sp: 'stalker', n: 2, seed: 20, spread: 30, at: [['g', -960, -190, 26], ['g', -1100, -60, 30]] }, { sp: 'stalker', n: 3, seed: 21, spread: 40, at: [['g', -500, -720, 30], ['g', 600, 560, 40], ['g', -900, 300, 50]] }, { sp: 'stalker', n: 2, seed: 22, spread: 30, at: [['p', 250, -420, -900], ['g', 1200, 300, 60]] },
    { sp: 'chorus', n: 3, seed: 24, spread: 30, at: [['p', -560, -430, 640], ['p', -140, -480, 860], ['p', 320, -300, 520]] }, { sp: 'cathedral', n: 2, seed: 26, spread: 40, at: [['p', -380, -640, 900], ['p', -820, -700, 760]] },
    { sp: 'siren', n: 2, seed: 28, spread: 20, at: [['c', 'loft', 60, 40, 24], ['c', 'loft', -80, -40, 24]] }, { sp: 'siren', n: 4, seed: 29, spread: 16, at: [['c', 'loftm', 0, 0, 12], ['c', 'drain1', 0, 0, 14], ['c', 'croft', 60, 50, 24], ['c', 'pan1', 0, 0, 14]] },
    { sp: 'crown', n: 4, seed: 30, spread: 60, at: [['p', -640, -830, 1080], ['g', 700, 1150, 110], ['g', 200, 1300, 90], ['g', 1200, 800, 130]] },
    { sp: 'ewe', n: 2, seed: 32, spread: 20, at: [['g', -650, 470, 46], ['g', -760, 640, 40]] }, { sp: 'shepherd', n: 1, seed: 33, spread: 10, at: [['g', -680, 520, 50]] }, { sp: 'plough', n: 1, seed: 34, spread: 10, at: [['g', -560, 1060, 3]] }, { sp: 'sower', n: 1, seed: 35, spread: 20, at: [['g', -620, 1040, 34]] },
    { sp: 'scarecrow', n: 1, seed: 36, spread: 20, at: [['g', -420, 1160, 24]] }, { sp: 'scarecrow', n: 1, seed: 37, spread: 20, at: [['g', 1150, 1050, 28]] }, { sp: 'stillwife', n: 4, seed: 38, spread: 20, at: [['g', 820, 960, 7], ['g', 1060, 900, 7], ['c', 'croft', -50, 60, 7], ['g', 300, 1240, 8]] },
    { sp: 'undertaker', n: 1, seed: 40, spread: 20, at: [['c', 'croft', 30, 20, 2]] }, { sp: 'undertaker', n: 2, seed: 41, spread: 20, at: [['g', 190, 1420, 2], ['g', -300, 1260, 2]] }, { sp: 'harvest', n: 1, seed: 42, spread: 10, at: [['p', 500, -2130, 1720]] },
  ],
};
const mars: Setting = {
  /* doorstep, corridor, wallpaper, coal, pantry, glasshouse, nursery, ballroom, chapel, bathroom, boiler, under the stairs, Grandfather, passages, attic */
  glow: [[.0130, .0111, .0097], [.0128, .0090, .0063], [.0127, .0145, .0099], [.0060, .0064, .0080], [.0221, .0187, .0170], [.0285, .0285, .0209], [.0114, .0162, .0285], [.0240, .0173, .0125], [.0264, .0096, .0062], [.0100, .0190, .0250], [.0408, .0149, .0048], [.0110, .0096, .0082], [.0168, .0129, .0084], [.0056, .0048, .0045], [.0252, .0182, .0126]],
  world: MARS_WORLD, census: MARS_CENSUS, deal: { grow: 1.7, deep: new Set([3, 8, 11, 13, 15, 17, 18, 19, 21, 24]), pools: POOLS }, day: [0, 5, 6, 7], species: [...MARS, ...MARS_OWN, ...COLOSSI_MARS.filter(s => SHOW[s.id])], giants, dock: { p: [0, -116.86, 20], yaw: 0 }, build: buildMars, tick: tickMars, on: household, gave: gaveMars, stepBegun: layMars, downGoal: (_m, d) => lidMars(d), rock: (d, p, t) => { const S = d.set.state; if (t === 'thumper' && Math.abs(p.y - S.ice.y) < 3) S.ice.knock(p); }, dust: 0xa06a48, lampCol: 0xfff0d8, sonCol: [1.0, .62, .36], top: -14, open: false, crushWord: 'Cooked', topName: 'the lift', lossWord: '', pick: pickIn, wind: () => .1, herds: MARS_HERDS,
};
const ALL: Record<string, Setting> = { tarn, mars, jupiter };
export const setting = (id: string) => { const s = ALL[id]; if (!s) throw new Error('no such place below: ' + id); return s; };
void clamp; void smooth;
