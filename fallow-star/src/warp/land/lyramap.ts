import { clamp, smooth, lerp } from '../../core/globals';
import { fbm, n2, ridged, cell } from '../../core/terrain';
/** The land of Lyravia round the first landing place. x east, z south, metres. Nothing here draws anything: it says how high the ground is, what covers it and which of the regions a place belongs to. */
export interface Pool { x: number; z: number; a: number; b: number; rot: number; y: number; deep: number; n: string }
export interface Flat { x: number; z: number; r: number; y: number }
/** level places where a pod can stand; kept level by the height function itself */
export const FLATS: Flat[] = [{ x: 0, z: 0, r: 24, y: 0 }, { x: 1390, z: -240, r: 21, y: 0 }, { x: -1010, z: 190, r: 22, y: 0 }, { x: -372, z: -1392, r: 22, y: 0 }, { x: 236, z: 872, r: 22, y: 0 }, /* the camp at the edge of the forest */ { x: -640, z: 118, r: 12, y: 0 }, /* the lift head, where the roots go down: see Surface.WELL */ { x: -1078, z: 214, r: 17, y: 0 }];
export const WELL = FLATS[FLATS.length - 1];
/** JUNIPER's viewpoints: where, what one looks at, and what was put up there */
export interface Post { id: string; x: number; z: number; vx: number; vz: number; set: 'look' | 'hide' | 'camp'; r: number; y: number; }
export const POSTS: Post[] = ([['sift', 27, -31, -44, -52, 'look', 4.6], ['edge', 214, -330, 262, -420, 'look', 4.6], ['camp', -640, 118, -700, 60, 'camp', 8.5], ['lant', -1010, 152, -1052, 132, 'hide', 5.2], ['rib', 1362, -196, 1318, -196, 'look', 4.6], ['oil', 262, 905, 296, 960, 'hide', 5.2], ['still', -300, -1452, -150, -1700, 'look', 4.6]] as [string, number, number, number, number, Post['set'], number][]).map(([id, x, z, vx, vz, set, r]) => ({ id, x, z, vx, vz, set, r, y: 0 }));
export const POOLS: Pool[] = [
  { x: -120, z: -1580, a: 196, b: 128, rot: .25, y: 0, deep: .75, n: 'Stillwater' }, { x: 330, z: 1010, a: 92, b: 58, rot: -.4, y: 0, deep: .55, n: 'Oilglass' }, { x: 130, z: 1090, a: 60, b: 44, rot: .8, y: 0, deep: .5, n: 'Little Oilglass' }, { x: 470, z: 900, a: 48, b: 34, rot: .2, y: 0, deep: .45, n: 'Slab Pond' },
  { x: 74, z: -118, a: 26, b: 17, rot: .5, y: 0, deep: .38, n: 'Meadow Eye' }, { x: -96, z: 176, a: 19, b: 13, rot: -.3, y: 0, deep: .32, n: 'Second Eye' }, { x: -1120, z: 300, a: 44, b: 27, rot: 1.1, y: 0, deep: .5, n: 'Lamp Pool' }, { x: -860, z: 420, a: 25, b: 18, rot: .1, y: 0, deep: .42, n: 'Root Pool' }, { x: 1700, z: 30, a: 38, b: 22, rot: .7, y: 0, deep: .4, n: 'Rust Tarn' },
];
export const axis = (z: number) => 62 * Math.sin(z / 520 + .6) + 44 * Math.sin(z / 1310);
/** distance to a path between two places */
const way = (x: number, z: number, ax: number, az: number, bx: number, bz: number) => { const dx = bx - ax, dz = bz - az, t = clamp(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz)); return Math.hypot(x - ax - dx * t, z - az - dz * t); };
/** open places in the woods */
const glade = (x: number, z: number) => { const [d, , id] = cell(x / 520 + 1.7, z / 520 + 8.2); return id > .45 ? d * 520 * (1.1 + id) + n2(x / 60, z / 60) * 60 + n2(x / 150, z / 150 + 3) * 90 : 999; };
/** weights of the regions at one place */
export const R = { meadow: 1, wood: 0, hills: 0, deep: 0, isles: 0, flats: 0, v: 0, far: 0 };
export function region(x: number, z: number) {
  const q = n2(x / 260 + 3.1, z / 260) * 110 + n2(x / 90, z / 90 + 7) * 28, dF = Math.hypot(x + 1130, (z - 220) * 1.12) + q, dI = Math.hypot((x + 60) * .9, z + 1720) + q, dS = Math.hypot(x - 270, (z - 960) * 1.25) + q; R.v = Math.abs(x - axis(z)); R.far = smooth(2700, 4300, Math.hypot(x, z));
  const deep = smooth(660, 470, dF), isles = smooth(900, 660, dI) * (1 - deep), flats = smooth(400, 250, dS) * (1 - deep) * (1 - isles), hills = smooth(640, 940, x + q * 1.3) * (1 - isles) * (1 - flats), rest = Math.max(0, 1 - deep - isles - flats - hills), w = smooth(120, 215, Math.min(R.v + n2(x / 340, z / 340 + 9) * 150 + q * .3, way(x, z, 0, 60, -640, 118) * 1.9 + q * .25 + 20, way(x, z, 0, -60, 1390, -240) * 2.2 + q * .25 + 20, glade(x, z)));
  R.deep = deep; R.isles = isles; R.flats = flats; R.hills = hills; R.wood = rest * w; R.meadow = rest * (1 - w); return R;
}
const chan = (x: number, z: number) => { /* dry beds of red rock winding through the hills */ const wx = n2(x / 380 + 4, z / 380) * 190, wz = n2(x / 380, z / 380 + 8) * 120, a = Math.abs(n2((x + wx) / 1250 + 2.2, (z + wz) / 560 + 5)); return smooth(.052, .008, a); };
/** the land before it is cut into steps */
function smoothLand(x: number, z: number) {
  const r = region(x, z), d = Math.hypot(x, z), lo = fbm(x / 430, z / 430, 3), v = r.v; let h = lo * 15 + smooth(110, 560, v) * 30 * (r.meadow + r.wood) + r.far * (ridged(x / 2300 + 4, z / 2300 + 1, 4) * 620 + 30);
  if (r.hills > 0) h += r.hills * (18 + ridged(x / 820 + 6, z / 820, 4) * 128 + lo * 24 - chan(x, z) * 13 * smooth(700, 1100, x));
  if (r.deep > 0) { const m = fbm(x / 150 + 9, z / 150, 3); h += r.deep * (6 + smooth(.12, .20, m) * 9 + smooth(.27, .33, m) * 11 - smooth(-.12, -.30, m) * 6); }
  if (r.isles > 0) { /* a wide bowl; its eastern wall climbs in a hundred steps */ const u = x + (z + 1580) * .18 + lo * 46, e = smooth(96, 330, u) * .78 + smooth(300, 640, u) * .34, w = smooth(-420, -760, x), n = smooth(-1900, -2350, z); h += r.isles * (e * 118 + w * 46 + n * 74 - 4 + lo * 6); }
  if (r.flats > 0) h = lerp(h, 3 + lo * 6, r.flats * .8); return h + 0 * d;
}
let ready = false;
const poolAt = (p: Pool, x: number, z: number) => { const c = Math.cos(p.rot), s = Math.sin(p.rot), a = (x - p.x) * c + (z - p.z) * s, b = -(x - p.x) * s + (z - p.z) * c; return Math.hypot(a / p.a, b / p.b) * (1 + .16 * n2(x / (p.b * .8) + p.x, z / (p.b * .8)) + .05 * n2(x / (p.b * .22), z / (p.b * .22) + p.z)); };
/** distance measure of the nearest pool: 1 at its shore, 0 in the middle */
export function pool(x: number, z: number): [Pool | null, number] { let b: Pool | null = null, k = 9; for (const p of POOLS) { if (Math.abs(x - p.x) > p.a * 2.2 + 12 || Math.abs(z - p.z) > p.a * 2.2 + 12) continue; const q = poolAt(p, x, z); if (q < k) { k = q; b = p; } } return [b, k]; }
export function land(x: number, z: number): number {
  if (!ready) { ready = true; for (const f of [...FLATS, ...POSTS]) f.y = smoothLand(f.x, f.z); for (const p of POOLS) { let m = 1e9; for (let i = 0; i < 24; i++) { const a = i * .2618; m = Math.min(m, smoothLand(p.x + Math.cos(a) * p.a * .9, p.z + Math.sin(a) * p.b * .9)); } p.y = m - .25; } }
  let h = smoothLand(x, z); const r = R, e = 3, gx = (smoothLand(x + e, z) - h) / e, gz = (smoothLand(x, z + e) - h) / e, g = Math.hypot(gx, gz); region(x, z);
  /* steps: low and broad in the meadow, close together on the hills and on the wall of the bowl */
  const S = stepOf(r), k = (1 - r.far) * smooth(lerp(1.1, 2.6, r.isles), lerp(.6, 1.5, r.isles), g); const o = n2(x / 23, z / 23) * .16 + n2(x / 7, z / 7) * .05, q = h / S + o, f = Math.floor(q), t = q - f, wd = clamp(1.4 * g / S, .03, .8), st = (f + smooth(1 - wd, 1, t)) * S; h = lerp(h, st, k * .94);
  h += fbm(x / 9, z / 9, 2) * .07 + r.far * 0;
  for (const p of POOLS) { if (Math.abs(x - p.x) > p.a * 2.2 + 12 || Math.abs(z - p.z) > p.a * 2.2 + 12) continue; const q = poolAt(p, x, z); if (q < 1.75) { const bank = p.y + .22 + (q - 1) * p.b * .045, bed = p.y - .13 * smooth(1.03, .97, q) - (p.deep - .1) * smooth(.98, .55, q) + n2(x / 5, z / 5) * .04; const inn = lerp(bed, bank, smooth(.96, 1.05, q)); const b = smooth(1.75, 1.12, q); h = lerp(h, inn, b); } }
  for (const f of FLATS) { const d = Math.hypot(x - f.x, z - f.z); if (d < f.r * 2.3) { const b = smooth(f.r * 2.3, f.r, d); h = lerp(h, f.y + fbm(x / 11, z / 11, 2) * .10, b); } }
  for (const f of POSTS) { const dx = x - f.x, dz = z - f.z, d = dx * dx + dz * dz; if (d < f.r * f.r * 4.8) h = lerp(h, f.y, smooth(f.r * 2.19, f.r, Math.sqrt(d))); }
  return h;
}
/** how much of a riser a point at this height is: on a tread the height is a whole number of steps */
export function riserOf(x: number, z: number, h: number, r = region(x, z)) { const S = stepOf(r), q = h / S, f = q - Math.floor(q); let k = smooth(.13, .24, f) * smooth(.93, .82, f) * (1 - r.far); if (k > 0) { const [p, d] = pool(x, z); if (p) k *= smooth(1.12, 1.75, d); for (const f of FLATS) k *= smooth(f.r, f.r * 2.3, Math.hypot(x - f.x, z - f.z)); for (const f of POSTS) if (Math.abs(x - f.x) < 20 && Math.abs(z - f.z) < 20) k *= smooth(f.r, f.r * 2.19, Math.hypot(x - f.x, z - f.z)); } return k; }
const stepOf = (r: typeof R) => r.hills * 1.5 + r.isles * 1.35 + r.deep * 1.15 + (r.meadow + r.wood) * .95 + r.flats * .6 || 1;
/** cover: teal, rock, silt; the rest is pink */
export function cover(x: number, z: number, h: number, ny: number, w: Float32Array) {
  const r = region(x, z), rs = riserOf(x, z, h, r) * smooth(.992, .95, ny), a = n2(x / 470 + 3, z / 470 + 6) * .55 + fbm(x / 130 + 5, z / 130, 3) * .75, b = n2(x / 26, z / 26 + 4), [p, q] = pool(x, z); let teal = r.wood * smooth(-.04, .12, a + b * .08 + .06) * .95 + r.meadow * smooth(.30, .42, a + b * .10) * .5 + r.hills * smooth(-.16, -.02, a + b * .16 + .05) + r.deep * smooth(-.30, -.12, a + b * .2) + r.isles * smooth(.20, .34, a + b * .1) * .7, silt = r.flats * smooth(-.15, .12, a + b * .3 + .1) + r.meadow * smooth(.27, .36, -a + b * .12) * .8, rock = r.hills * chan(x, z) * smooth(700, 1100, x) * .95 + r.deep * smooth(.20, .36, -a + b * .3) * .5;
  if (p) { silt = Math.max(silt, smooth(1.5, 1.08, q)); } rock = Math.max(rock, smooth(.80, .62, ny), r.far * smooth(.94, .80, ny)); /* steps of the hills and the forest are dark moss, those of the meadow and the bowl red earth */ const rk = rs * (r.meadow + r.isles + r.flats + r.wood * .6 + r.hills * .25 + r.deep * .35); rock = Math.max(rock, rk); silt *= 1 - rs; teal = Math.max(teal * (1 - rk), rs * (r.hills * .75 + r.deep * .5)); const far = r.far; teal = lerp(teal, smooth(.0, .25, a + .1), far); teal *= 1 - rock; silt *= (1 - rock) * (1 - .6 * teal); w[0] = clamp(teal * (1 - silt)); w[1] = clamp(rock); w[2] = clamp(silt); w[3] = 0;
  const o = smooth(5600, 7200, Math.hypot(x, z)); if (o > 0) { w[0] = lerp(w[0], .3, o); w[1] = lerp(w[1], smooth(.97, .87, ny), o); w[2] = lerp(w[2], 0, o); }
}
/** the country round about, as one sees it from a pod: wide valleys with lakes, red tables of rock, ranges. Broad shapes only */
export function wide(x: number, z: number): number {
  const r = Math.hypot(x, z), f1 = smooth(24e3, 9e3, r), f2 = smooth(80e3, 28e3, r), f3 = smooth(300e3, 100e3, r), X = x + n2(x / 8700 + 6, z / 8700) * 2400, Z = z + n2(x / 7900 + 1, z / 7900 + 8) * 2400;
  const a = n2(X / 11800 + 4.4, Z / 9700 + 2), b = n2(X / 4300 + 1, Z / 3900 + 6), c = n2(x / 1700 + 2, z / 1500), m = smooth(.02, .36, n2(x / 24000 + 3, z / 24000 + 8)), g = ridged(X / 8800 + 5, Z / 7400, 3), t = n2(X / 6400 + 9, Z / 6100);
  return 10 + (a * 105 + b * 38 * f2 + c * 10 * f1) * f3 + (smooth(.20, .25, t) * 120 + smooth(.36, .41, t) * 150) * f3 * (1 - m) + m * g * g * 1050 * f3;
}
/** what a pod's radar warns of, 0 safe .. 1 hopeless */
export function danger(x: number, z: number): [number, string] { const r = region(x, z), [p, q] = pool(x, z); if (p && q < 1.12) return [1, 'over water']; for (const f of POSTS) if (Math.hypot(x - f.x, z - f.z) < f.r + 9) return [1, 'over a research post']; if (Math.hypot(x - WELL.x, z - WELL.z) < WELL.r + 5) return [1, 'over a lift']; for (const f of FLATS) if (Math.hypot(x - f.x, z - f.z) < f.r * 1.1) return [0, '']; if (r.isles > .4 && Math.hypot(x + 60, z + 1760) < 620) return [.95, 'under drifting islands']; if (r.deep > .35) return [.95, 'forest canopy']; if (r.wood > .45) return [.9, 'tall trees']; return [0, '']; }
