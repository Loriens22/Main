import { clamp, smooth, lerp } from '../../core/globals';
import { fbm, n2, ridged, cell } from '../../core/terrain';
import type { Flat } from './lyramap';
/** The land of Vespera round the Red Ash Basin. x east, z south, metres.
 *  A plain of black basalt under drifts of rust-red ash. North of the landing place stands the Drum, a mesa with steep sides that is hollow: three ways lead into it (the Stair in the south, the Obsidian Throat in the east, the Long Mouth in the north) and one hole looks down into it from above.
 *  Nothing under the ground is made here; `CAVE` says where the rooms are, tools/warp/vespcave.py cuts them out of the rock */
export const FLATS: Flat[] = [{ x: 0, z: 0, r: 23, y: 7 }, /* the outcrop in the Red Ash Basin */ { x: 700, z: -96, r: 21, y: 0 }, /* behind the Hollow Field */ { x: 96, z: -742, r: 21, y: 0 }, /* north of the Drum */ { x: -742, z: -286, r: 21, y: 0 }, /* before the Cinder Rows */ { x: -398, z: 652, r: 21, y: 0 }];
/** Shelter One, half dug into the lee of the outcrop */
export const STATION = { x: -46, z: 34, r: 10, y: 4.2 };
/** the three refuges: place, height of the floor, the way the door looks (heading), what it is called. Two of them stand under the open sky */
export const REFUGE: { id: string; n: string; x: number; z: number; y: number; a: number; below?: boolean }[] = [{ id: 'one', n: 'Shelter One', x: -46, z: 34, y: 4.2, a: Math.PI * .75 }, { id: 'nave', n: 'The Side Chapel', x: 87.5, z: -266.2, y: -24, a: -Math.PI / 2, below: true }, { id: 'throat', n: 'Throat Shelter', x: 262, z: -352, y: -12.5, a: 2.5 }];
export const POSTS2: { id: string; x: number; z: number; vx: number; vz: number; y: number }[] = ([['stair', 22, -119, 40, -186], ['pale', 352, -74, 430, -60], ['throat', 262, -404, 206, -408], ['eye', 34, -372, 44, -386], ['mouth', 30, -546, 36, -478], ['rows', -560, -214, -640, -240]] as [string, number, number, number, number][]).map(([id, x, z, vx, vz]) => ({ id, x, z, vx, vz, y: 0 }));
export const TRAILS: { id: string; p: [number, number][] }[] = [
  { id: 'stair', p: [[4, -22], [10, -48], [22, -74], [34, -98], [40, -118], [40, -128]] }, { id: 'one', p: [[-18, 12], [-31, 21], [-39, 27]] },
  { id: 'pale', p: [[22, -8], [58, -22], [104, -34], [156, -42], [208, -44], [258, -52], [306, -62], [352, -74], [402, -88], [452, -96], [506, -92], [560, -88], [618, -92], [678, -96]] },
  { id: 'throat', p: [[402, -88], [408, -128], [396, -168], [372, -204], [346, -236], [330, -262], [318, -290], [302, -318], [286, -342], [272, -368], [262, -392], [244, -404], [222, -407]] },
  { id: 'mouth', p: [[36, -498], [34, -524], [30, -546], [22, -580], [30, -620], [52, -662], [80, -712], [92, -722]] },
  { id: 'west', p: [[22, -580], [-22, -588], [-70, -560], [-104, -512], [-124, -456], [-134, -396], [-132, -334], [-118, -274], [-92, -216], [-58, -160], [-30, -110], [-12, -64], [-6, -26]] },
  { id: 'rows', p: [[-132, -334], [-186, -322], [-246, -298], [-306, -276], [-370, -258], [-434, -242], [-498, -226], [-560, -214], [-624, -232], [-688, -262], [-724, -278]] },
  { id: 'south', p: [[-14, 22], [-30, 62], [-62, 116], [-102, 176], [-146, 236], [-196, 298], [-246, 362], [-292, 430], [-334, 500], [-368, 572], [-388, 632]] },
];
/** distance to the nearest way */
export function wayD(x: number, z: number) { let b = 1e9; for (const t of TRAILS) for (let i = 1; i < t.p.length; i++) { const [ax, az] = t.p[i - 1], [bx, bz] = t.p[i]; if (Math.min(ax, bx) - x > b || x - Math.max(ax, bx) > b) continue; const dx = bx - ax, dz = bz - az, k = clamp(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz)); b = Math.min(b, Math.hypot(ax + dx * k - x, az + dz * k - z)); } return b; }
/** the way in under the rock: place of the opening, the direction one walks in, height of its floor, half width and height of the opening */
export interface Door { id: string; x: number; z: number; ix: number; iz: number; y: number; w: number; h: number }
export const DOORS: Door[] = [{ id: 'stair', x: 40, z: -186, ix: 0, iz: -1, y: -22, w: 9, h: 15 }, { id: 'throat', x: 206, z: -408, ix: -1, iz: 0, y: -14, w: 15.5, h: 27 }, { id: 'mouth', x: 36, z: -478, ix: 0, iz: 1, y: -17, w: 13, h: 21 }];
/** the hole in the roof of the Resonance Vault: middle, radius */ export const EYE = { x: 44, z: -386, r: 5.2 };
/** the hollow of the Drum: where the ground above does not hold, because one is under it */
export const CAVE = { x0: -52, x1: 218, z0: -492, z1: -176 };
/** the Drum's outline: metres outside its edge, negative on top */
export function drum(x: number, z: number) {
  const X = x - 80, Z = z + 332, u = Math.abs(X) / 134, v = Math.abs(Z) / 146, q = (u ** 3.1 + v ** 3.1) ** (1 / 3.1), d = (q - 1) * 134 * (.55 + .45 * Math.min(1, q)); let k = 1; for (const D of DOORS) k = Math.min(k, smooth(16, 52, Math.hypot(x - D.x, z - D.z)));
  /* bays and buttresses, but nowhere so deep that a room would show */ const big = n2(x / 74 + 3.3, z / 74 + 1.2) * 34, bays = -Math.max(0, big) * .35 + Math.max(0, -big) * 1.05; return lerp((DOORS.reduce((m, D) => { const e = Math.abs((x - D.x) * D.ix + (z - D.z) * D.iz) , a = Math.hypot(x - D.x, z - D.z); return a < 60 ? -((x - D.x) * D.ix + (z - D.z) * D.iz) : (void e, m); }, d)), d - bays + n2(x / 29, z / 29 + 6) * 9 * (1 - .4 * Math.sign(n2(x / 29, z / 29 + 6))), k) + n2(x / 13, z / 13 + 6) * 3.6 + n2(x / 5.5 + 1, z / 5.5) * 1.3;
}
/** floors of the two canyons: middle line with heights */
const LANES: { p: [number, number, number][]; w: number[] }[] = [
  { p: [[40, -186, -22], [40, -174, -21.6], [40, -128, 1.6], [40, -110, 4.6]], w: [10.5, 9.6, 8.2, 7.5] },
  { p: [[206, -408, -14], [226, -407, -14], [262, -396, -13], [282, -350, -11], [312, -300, -6.5], [336, -250, 0], [350, -226, 3]], w: [20, 21, 24, 17, 14, 13, 13] },
  { p: [[36, -478, -17], [36, -500, -16.4], [32, -532, -9], [24, -566, 0], [22, -580, 3]], w: [17, 24, 20, 14, 12] },
];
const L_ = { d: 0, y: 0, w: 0, t: 0 };
function lane(x: number, z: number) {
  let b = 1e9; for (let l = 0; l < LANES.length; l++) { const P = LANES[l].p, W = LANES[l].w; for (let i = 1; i < P.length; i++) { const [ax, az, ay] = P[i - 1], [bx, bz, by] = P[i], dx = bx - ax, dz = bz - az, q = ((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz), k = clamp(q), d = Math.hypot(ax + dx * k - x, az + dz * k - z), w = lerp(W[i - 1], W[i], k); if (d - w < b) { b = d - w; L_.d = d; L_.w = w; L_.y = lerp(ay, by, k); L_.t = l; } } }
  /* a lane ends at the wall with its opening */ for (const D of DOORS) { const u = (x - D.x) * D.ix + (z - D.z) * D.iz; if (u > 0 && u < 60 && Math.abs((x - D.x) * D.iz - (z - D.z) * D.ix) < 40) return 1e3; } return b;
}
export const R3 = { ash: 1, pale: 0, rows: 0, drum: 0, lane: 0, far: 0, /** metres outside the Drum */ dd: 0, /** metres outside a lane's edge */ ld: 0 };
export function region(x: number, z: number) {
  const q = n2(x / 210 + 3.1, z / 210) * 70 + n2(x / 62, z / 62 + 7) * 18, r = R3; r.far = smooth(2700, 4400, Math.hypot(x, z)); r.dd = drum(x, z); r.drum = smooth(3, -6, r.dd); r.ld = lane(x, z); r.lane = smooth(5, 0, r.ld); r.pale = smooth(300, 200, Math.hypot(x - 460, (z + 66) * 1.25) + q * .7) * (1 - r.drum) * (1 - r.lane); r.rows = smooth(420, 300, Math.hypot((x + 690) * .9, z + 250) + q) * (1 - r.drum); r.ash = Math.max(0, 1 - Math.max(r.pale, r.rows, r.drum)); return r;
}
/** a dyke: a wall of black rock that stood when the ash round it blew away. from, to, how high, how thick */
const DYKES: [number, number, number, number, number, number][] = [[-210, -96, -96, 24, 9, 5], [-420, 60, -236, 118, 15, 8], [96, 74, 262, 196, 12, 6], [262, 196, 372, 330, 17, 8], [-168, 168, -34, 232, 10, 5], [-310, -420, -214, -560, 16, 7], [330, 60, 520, 118, 11, 6], [-560, 260, -420, 380, 19, 9], [180, -96, 246, -150, 8, 5], [560, -330, 720, -420, 18, 8], [120, 420, 260, 560, 20, 9], [-90, 520, 40, 640, 14, 7]];
function dykes(x: number, z: number) {
  let h = 0; for (const [ax, az, bx, bz, H, w] of DYKES) { if (x < Math.min(ax, bx) - 44 || x > Math.max(ax, bx) + 40 || z < Math.min(az, bz) - 40 || z > Math.max(az, bz) + 40) continue; const dx = bx - ax, dz = bz - az, k = clamp(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz)), d = Math.abs((x - ax) * dz - (z - az) * dx) / Math.hypot(dx, dz) * (k > 0 && k < 1 ? 1 : 0) + (k > 0 && k < 1 ? 0 : Math.hypot(ax + dx * k - x, az + dz * k - z)), sw = Math.sign((x - ax) * dz - (z - az) * dx), dq = Math.abs(d * sw + (n2(k * 3 + ax, az / 9) * 26 + n2(k * 9 + az, ax / 9) * 7) * Math.sin(k * Math.PI)) + n2(x / 13, z / 13) * 3.2 + n2(x / 4.4 + 2, z / 4.4) * 1.0, e = Math.sin(k * Math.PI) ** .4, top = H * e * (.62 + .55 * n2(k * 9 + ax, 1.3) + .30 * n2(k * 31, az)) , c = smooth(w * .5 + 2.2, w * .5 - .6, dq); h = Math.max(h, Math.max(0, top) * c + 1.9 * e * smooth(w * 3.2, w * .5, dq) * (1 - c)); } return h;
}
/** the plain: flows with rounded fronts lying over one another, ash in long low dunes between and over them */
function plain(x: number, z: number) {
  const X = x + n2(x / 96 + 3, z / 96) * 34, Z = z + n2(x / 96, z / 96 + 8) * 34, fr = n2(x / 7.1, z / 7.1) * .06 + n2(x / 2.6, z / 2.6 + 5) * .02, a = n2(X / 92, Z / 66) + fr, b = n2(X / 47 + 5, Z / 35 + 2) + fr * 1.5; const flow = 1.5 + smooth(-.045, .04, a + .05) * .85 + smooth(-.03, .04, b - .02) * .55 + a * 1.1 + fbm(x / 210 + 2, z / 210, 3) * 2.6 + fbm(x / 4.1, z / 4.1, 2) * .07;
  const u = (x * .34 + z * .94 + n2(x / 70 + 1, z / 70) * 22 + n2(x / 24, z / 24 + 4) * 5) / 31, f = u - Math.floor(u), dn = f < .72 ? (f / .72) ** 1.5 : ((1 - f) / .28) ** 1.1, m = smooth(-.12, .34, n2(x / 170 + 6, z / 130 + 1)); const ash = 1.55 + m * (dn * 1.9 + .25) + fbm(x / 210 + 2, z / 210, 3) * 2.6 + n2(x / 33, z / 33) * .35; return Math.max(flow, ash, (flow + ash) / 2 + .12);
}
/** how much of what lies on top is ash, there */ const ashOver = (x: number, z: number) => { const m = smooth(-.12, .34, n2(x / 170 + 6, z / 130 + 1)); return m; };
/** the scarp of the Drum: heads of columns in ledges, a skirt of rubble at the foot */
function drumH(x: number, z: number, d: number, low: number) {
  const top = 20.5 + n2(x / 58 + 7, z / 58) * 3.2 + fbm(x / 17, z / 17, 3) * 1.1 - 4 * smooth(26, 0, -d) * (.5 + .5 * n2(x / 23, z / 23 + 9)), [c1, , id] = cell(x / 2.1, z / 2.1), t = clamp(-d / 11 + (id - .5) * .20), st = 3, j = t * st, f = Math.floor(j), g = (f + smooth(.18, .52, j - f)) / st; void c1; const talus = low + 5.2 * smooth(16, -2, d) * (.6 + .5 * n2(x / 19, z / 19 + 3)); return d > 0 ? Math.max(low, talus) : lerp(Math.max(low, talus), top, g);
}
let ready = false;
function raw(x: number, z: number): number {
  const r = region(x, z); let h = plain(x, z);
  if (r.pale > 0) h = lerp(h, 2.2 + fbm(x / 76, z / 76, 3) * 5 + n2(x / 11, z / 11) * .25, r.pale);
  if (r.rows > 0) { /* rows of low cones along cracks in the ground */ const u = (x * .42 - z * .91) / 86 + n2(x / 140, z / 140) * .5, k = Math.abs(u - Math.round(u)) * 86, v = (x * .91 + z * .42) / 47, vi = Math.round(v), rr = 9 + 9 * Math.abs(Math.sin(vi * 12.9 + Math.round(u) * 78.2)), dc = Math.hypot(k, (v - vi) * 47), cone = Math.max(0, 1 - dc / (rr * 1.9)), cr = smooth(rr * .42, rr * .20, dc); h += r.rows * (cone * rr * .62 - cr * rr * .38 + 1.1 * smooth(14, 2, k)); }
  if (r.dd > 2) h += dykes(x, z) * (1 - r.pale) * smooth(10, 26, r.dd) * smooth(4, 14, r.ld);
  if (r.dd < 18) h = drumH(x, z, r.dd, h);
  if (r.ld < 14) { const b = n2(x / 9, z / 9) * 1.6 + n2(x / 3.1 + 5, z / 3.1) * .5, [, , id] = cell(x / 1.7 + 9, z / 1.7), e = r.ld + b, y = L_.y, fl = y + fbm(x / 7, z / 7, 3) * .30 + .9 * smooth(-4.5, .5, e) * (.5 + .5 * n2(x / 6, z / 6 + 2)); /* walls: broken heads of columns, steep */ const w = clamp((e + (id - .5) * 2.2) / 7.5), st = 4, j = w * st, f = Math.floor(j), g = Math.min(1, (f + smooth(.30, .62, j - f)) / st); h = h > fl ? lerp(fl, h, smooth(0, 1, g) * .5 + g * .5) : lerp(fl, h, smooth(-2, 10, e)); }
  if (r.far > 0) h += r.far * (ridged(x / 2300 + 4, z / 2300 + 1, 4) * 620 + 20) * smooth(-.35, .30, n2(x / 7000 + 3, z / 7000 + 2) + .22); return h;
}
export function land(x: number, z: number): number {
  if (!ready) { ready = true; for (const f of FLATS) if (!f.y) f.y = Math.max(2.4, raw(f.x, f.z) + .4); for (const p of POSTS2) p.y = raw(p.x, p.z); }
  let h = raw(x, z); const F0 = FLATS[0];
  { /* the outcrop one lands on: a low table of rock, worn flat */ const d = Math.hypot(x - F0.x, z - F0.z) + n2(x / 17, z / 17) * 6 + n2(x / 5, z / 5) * 1.6; if (d < 62) { const [, , id] = cell(x / 1.9, z / 1.9), t = clamp((58 - d) / 27 + (id - .5) * .14), st = 4, j = t * st, f = Math.floor(j), g = Math.min(1, (f + smooth(.45, .95, j - f)) / st); h = lerp(h, Math.max(h, F0.y - .25 + n2(x / 13, z / 13) * .28), g); } }
  for (const f of FLATS) { const d = Math.hypot(x - f.x, z - f.z), o = f === F0 ? 1.4 : 2.3; if (d < f.r * o) h = lerp(h, f.y + fbm(x / 9, z / 9, 2) * .08, smooth(f.r * o, f.r * .98, d + n2(x / 7, z / 7) * 2)); }
  for (const f of POSTS2) { const d = Math.hypot(x - f.x, z - f.z); if (d < 8) h = lerp(h, f.y + fbm(x / 5, z / 5, 2) * .05, smooth(8, 3, d)); }
  for (const s of REFUGE) { if (s.below) continue; const d = Math.hypot(x - s.x, z - s.z); if (d < 19) h = lerp(h, s.y - .05, smooth(19, 8.5, d + n2(x / 5, z / 5) * 1.5)); }
  if (h > -40 && R3.drum < .2 && R3.lane < .5) { const d = wayD(x, z); if (d < 5) { /* trodden: the way cuts through the crests */ const s = plain(x, z), dF = Math.hypot(x - F0.x, z - F0.z), top = dF < 74 ? lerp(F0.y, s, smooth(24, 70, dF)) : s + .1; h = lerp(h, dF < 74 ? top : Math.min(h, top), smooth(5, 1.6, d) * (dF < 74 ? 1 : .8) * smooth(8.5, 19, Math.hypot(x - STATION.x, z - STATION.z))); } }
  /* round the hole in the roof the rock stands up in a ring one has to step over */ { const d = Math.hypot(x - EYE.x, z - EYE.z); if (d < 13) h += .75 * smooth(13, EYE.r + 1.6, d) * (.8 + .3 * n2(x / 2, z / 2)); }
  return h;
}
/** is the ground cut away here? (x, z of a piece of it, and how big the piece is) */
export function hole(x: number, z: number, st = 0) {
  if (x < CAVE.x0 || x > CAVE.x1 + 6 || z < CAVE.z0 - 4 || z > CAVE.z1 + 4) return false; const g = Math.min(st * .5, 2); if (Math.hypot(x - EYE.x, z - EYE.z) < EYE.r + .5 + g) return true;
  /* the wall over an opening stands upright: it is taken away as far as the carved face reaches */ for (const d of DOORS) { const u = (x - d.x) * d.ix + (z - d.z) * d.iz, v = Math.abs((x - d.x) * d.iz - (z - d.z) * d.ix); if (Math.abs(u) < .45 + g && v < d.w + 2.5 + g) return true; } return false;
}
/** does the ground hold somebody who is at this place? Not in the holes, and not under the roof */
export function holds(x: number, y: number, z: number) { if (x < CAVE.x0 || x > CAVE.x1 || z < CAVE.z0 || z > CAVE.z1) return true; if (hole(x, z)) return false; return y > land(x, z) - 2.6; }
/** the country as one sees it from a pod: tables of old lava, black rivers, ranges, a few great cones. Broad shapes only */
export function wide(x: number, z: number): number {
  const r = Math.hypot(x, z), f1 = smooth(24e3, 9e3, r), f2 = smooth(80e3, 28e3, r), f3 = smooth(300e3, 100e3, r), X = x + n2(x / 8800 + 2, z / 8800) * 2800, Z = z + n2(x / 8800, z / 8800 + 5) * 2800, a = n2(X / 15500 + 4, Z / 12200), b = n2(X / 5600, Z / 4600 + 6), c = n2(x / 1500 + 2, z / 1350), t = a * 1.6 + b * .5 * f2, m = smooth(-.08, .32, n2(x / 24000 + 9, z / 24000 + 3)), g = ridged(X / 8200 + 1, Z / 7600, 3);
  return 3 + (a * 30 + b * 15 * f2 + c * 5 * f1) * f3 + (smooth(.12, .19, t) * 95 + smooth(.42, .50, t) * 140 + m * g * g * 1350) * f3;
}
/** cover: ash, broken rock, pale stone, glass; the rest is wrinkled basalt */
export function cover(x: number, z: number, h: number, ny: number, w: Float32Array) {
  const r = region(x, z), a = n2(x / 64 + 3, z / 51 + 6), b = n2(x / 17, z / 13 + 4), c = n2(x / 5.3 + 1, z / 5.3), st = smooth(.90, .72, ny); void h;
  let rock = Math.max(st, r.drum * smooth(.97, .86, ny), r.lane > .2 && r.ld > -1 ? .5 + .5 * smooth(-.2, .3, c) : 0), pale = r.pale * smooth(-.50, -.12, a * .5 + b * .35 + c * .15) * .95, glass = smooth(.26, .40, a * .6 + b * .5 + .05) * (1 - r.pale) * .85 * smooth(1.0, .93, r.drum * .02 + 1 - ny + .9) + r.rows * smooth(.12, .3, b) * .5, ash = (.25 + .75 * ashOver(x, z)) * smooth(-.42, .05, b * .5 + c * .25 + a * .4 + .12) * smooth(.86, .95, ny);
  if (r.drum > .5) ash *= smooth(-.2, .25, a + b * .4); const wd = wayD(x, z); if (wd < 3.5) { const k = smooth(3.5, .8, wd + c * .8); ash = lerp(ash, .72, k * .6); glass *= 1 - k; }
  for (const f of FLATS) { const d = Math.hypot(x - f.x, z - f.z); if (d < f.r * 1.4) { const k = smooth(f.r * 1.4, f.r * .8, d); ash *= 1 - k * .72; glass *= 1 - k; rock *= 1 - k; } }
  rock = clamp(rock); pale = clamp(pale) * (1 - rock); glass = clamp(glass) * (1 - rock) * (1 - pale); ash = clamp(ash) * (1 - rock) * (1 - pale * .8) * (1 - glass); w[0] = ash; w[1] = rock; w[2] = pale; w[3] = glass; const s = w[0] + w[1] + w[2] + w[3]; if (s > 1) for (let i = 0; i < 4; i++) w[i] /= s;
  const f = smooth(5200, 7000, Math.hypot(x, z)); if (f > 0) { const R = Math.max(smooth(.97, .86, ny), smooth(160, 460, h) * .6), S = smooth(.0, .24, n2(x / 4300 + 2, z / 3700 + 7)) * (1 - R) * .95, L4 = [S, R, .06 * (1 - R) * (1 - S), smooth(.05, .3, n2(x / 6100 + 5, z / 5200)) * (1 - R) * (1 - S) * .5]; for (let i = 0; i < 4; i++) w[i] = lerp(w[i], L4[i], f); }
}
/** what a pod's radar warns of */
export function danger(x: number, z: number): [number, string] { for (const f of FLATS) if (Math.hypot(x - f.x, z - f.z) < f.r * 1.1) return [0, '']; const r = region(x, z); if (r.dd < 14) return [1, 'hollow ground']; if (r.ld < 8) return [1, 'a gorge']; if (r.rows > .35) return [.95, 'hot vents']; if (r.pale > .4) return [.95, 'pillars, or not pillars']; for (const s of REFUGE) if (Math.hypot(x - s.x, z - s.z) < 22) return [1, 'over a shelter']; if (dykes(x, z) > 1.5) return [.95, 'a wall of rock']; return [0, '']; }
