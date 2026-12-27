import { clamp, smooth, lerp } from '../../core/globals';
import { fbm, n2, ridged } from '../../core/terrain';
import type { Flat } from './lyramap';
/** The land of Nivalith round the Mirror Glacier. x east, z south, metres. An old impact basin, filled to the brim with clear ice; the hills on the horizon are its rim.
 *  The glacier lies at height 0 and is so flat that it mirrors. North of it stands the edge of a higher sheet of ice, east of it ridges of glass and behind them a canyon, west dunes of silica, south a hill of warm stone. */
export const ICE = 0, SCAR_Y = -118, SHELF_Y = 116;
export const FLATS: Flat[] = [{ x: 0, z: 0, r: 22, y: .10 }, /* on the floor of the Scar */ { x: 1168, z: -260, r: 22, y: SCAR_Y + .4 }, /* on the Aurora Shelf */ { x: 150, z: -1080, r: 22, y: 0 }, /* a salt pan between dunes */ { x: -1130, z: 470, r: 21, y: .5 }, /* beside the vents */ { x: 452, z: 1016, r: 20, y: 0 }];
/** NIMBUS 3: Cold Lantern, on the last stones before the ramp up to the shelf */
export const STATION = { x: -318, z: -392, r: 13, y: 3.1 };
/** the edge of the shelf: ice south of it is a hundred and sixteen metres lower */
export const edgeZ = (x: number) => -770 + 58 * Math.sin(x / 263 + .3) + 23 * Math.sin(x / 91 + 1) + 9 * Math.sin(x / 37);
/** the way up: a tongue of old ice that has crept down over the edge */
export const RAMP = { x: -286, w: 74, z0: -432, z1: -980 };
/** where the machine sat down */
export const NIM = { x: 74, z: edgeZ(74) - 14.5 };
/** a splinter of pressure ice as high as a house of fifteen floors: the thing one steers by */
export const KEEL = { x: 92, z: 176, yaw: .5, s: 1 };
export const POSTS2: { id: string; x: number; z: number; vx: number; vz: number; y: number }[] = ([['keel', 17, 40, KEEL.x, KEEL.z], ['blue', -172, -243, -120, -238], ['fins', 470, -34, 660, -60], ['rim', 1046, 92, 1190, 60], ['edge', NIM.x - 7, NIM.z + 2, 60, 0]] as [string, number, number, number, number][]).map(([id, x, z, vx, vz]) => ({ id, x, z, vx, vz, y: 0 }));
/** the ways, a stake every twenty-odd metres */
export const TRAILS: { id: string; p: [number, number][] }[] = [
  { id: 'station', p: [[-12,-12],[-24,-44],[-40,-68],[-52,-92],[-68,-116],[-88,-140],[-104,-164],[-124,-184],[-144,-204],[-160,-232],[-184,-252],[-204,-272],[-224,-292],[-244,-312],[-264,-332],[-284,-352],[-304,-372]] },
  { id: 'shelf', p: [[-312,-408],[-324,-436],[-324,-464],[-324,-492],[-324,-520],[-324,-548],[-324,-576],[-324,-604],[-324,-632],[-324,-660],[-324,-688],[-324,-716],[-324,-744],[-324,-772],[-324,-800],[-328,-828],[-340,-852],[-348,-880],[-332,-900],[-304,-900],[-276,-900],[-248,-904],[-220,-904],[-192,-904],[-164,-892],[-144,-864],[-120,-848],[-96,-836],[-72,-812],[-48,-792],[-24,-772],[0,-756],[24,-740],[48,-728],[60,-720]] },
  { id: 'pad', p: [[84,-724],[104,-748],[116,-776],[124,-808],[132,-836],[144,-864],[152,-892],[148,-920],[144,-948],[136,-976],[144,-1004],[148,-1032],[152,-1056]] },
  { id: 'fins', p: [[16,12],[44,16],[72,16],[100,16],[128,12],[156,8],[184,8],[212,8],[244,8],[272,4],[300,-4],[328,-4],[356,-4],[384,-8],[416,-20],[444,-20],[472,-32],[500,-40],[528,-48],[556,-52],[584,-48],[616,-52],[644,-60],[672,-64],[696,-56],[724,-52],[752,-52],[780,-52],[808,-56],[836,-64],[864,-64],[892,-64],[920,-64],[948,-60],[976,-52],[996,-32],[1008,-8],[1020,24],[1028,52],[1040,76],[1048,92]] },
  { id: 'scar', p: [[1044,100],[1028,128],[1012,152],[1000,176],[980,196],[960,224],[940,248],[916,264],[896,288],[880,304],[904,292],[932,292],[960,284],[988,280],[1020,276],[1048,272],[1076,268],[1104,264],[1132,252],[1160,244],[1184,240],[1212,236],[1224,212],[1236,184],[1236,156],[1240,128],[1244,96],[1248,68],[1248,36],[1240,8],[1232,-24],[1232,-52],[1220,-84],[1212,-112],[1204,-140],[1192,-164],[1176,-192],[1172,-220],[1168,-236]] },
  { id: 'dunes', p: [[-20,8],[-48,0],[-76,-8],[-104,-12],[-136,-20],[-164,-20],[-192,-16],[-220,-16],[-248,-12],[-276,-12],[-304,-12],[-332,-12],[-360,-12],[-388,-12],[-420,-4],[-448,0],[-476,0],[-504,4],[-532,12],[-560,16],[-588,16],[-616,16],[-644,16],[-672,16],[-700,20],[-732,16],[-760,16],[-788,16],[-816,16],[-848,24],[-868,48],[-884,76],[-904,96],[-924,116],[-944,136],[-960,164],[-972,188],[-984,212],[-1004,240],[-1016,264],[-1028,288],[-1040,312],[-1052,336],[-1064,360],[-1076,384],[-1088,408],[-1096,436],[-1104,464]] },
  { id: 'halo', p: [[8,24],[16,56],[28,88],[40,116],[44,144],[44,172],[52,204],[64,232],[76,256],[88,280],[100,304],[120,332],[132,356],[144,380],[160,408],[172,436],[184,460],[196,484],[208,508],[220,536],[236,560],[252,588],[264,616],[276,640],[288,664],[300,688],[312,712],[324,736],[336,764],[348,788],[364,816],[376,840],[388,868],[396,896],[408,924],[420,948],[428,976],[440,996]] },
  { id: 'vents', p: [[468,1036],[492,1052],[508,1080]] },
];
/** distance to the nearest way, if there is one within forty metres or so */
const CELL = 48; let ways: Map<number, number[]> | null = null; const ck = (a: number, b: number) => (a + 512) * 1024 + b + 512;
export function wayD(x: number, z: number) {
  if (!ways) { ways = new Map(); TRAILS.forEach((t, k) => { for (let i = 1; i < t.p.length; i++) { const [ax, az] = t.p[i - 1], [bx, bz] = t.p[i]; for (let a = Math.floor((Math.min(ax, bx) - 40) / CELL); a <= Math.floor((Math.max(ax, bx) + 40) / CELL); a++) for (let b = Math.floor((Math.min(az, bz) - 40) / CELL); b <= Math.floor((Math.max(az, bz) + 40) / CELL); b++) { const q = ck(a, b); (ways!.get(q) || ways!.set(q, []).get(q)!).push(k, i); } } }); }
  const L = ways.get(ck(Math.floor(x / CELL), Math.floor(z / CELL))); let m = 1e9; if (L) for (let j = 0; j < L.length; j += 2) { const p = TRAILS[L[j]].p, [ax, az] = p[L[j + 1] - 1], [bx, bz] = p[L[j + 1]], dx = bx - ax, dz = bz - az, k = clamp(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz)); m = Math.min(m, Math.hypot(ax + dx * k - x, az + dz * k - z)); } return m;
}
/** the Scar runs north and south */
export const scarX = (z: number) => 1168 + 88 * Math.sin((z + 260) / 415) + 27 * Math.sin((z + 260) / 128); const scarW = (z: number) => 31 + 13 * n2(z / 88, 3.3) + 58 * Math.exp(-(((z + 260) / 92) ** 2)); const scarC = (z: number) => smooth(-1950, -1500, z) * smooth(1330, 900, z);
/** a gully leads down into it from the west */ export const GULLY = 214;
/** the ridges of glass: five of them, side by side, combed by the wind; and the gaps one can walk through */
export const FINS = 5, finX = (i: number, z: number) => 556 + i * 82 + 27 * Math.sin(z / 143 + i * 1.7) + 11 * Math.sin(z / 47 + i * 2.9), finZ: [number, number] = [-700, 560]; const GAPS = [-54, 236, -390];
/** how much of a ridge stands here, 0 in a gap */
export const finK = (i: number, z: number) => { const a = finZ[0] + 105 * Math.sin(i * 2.3 + .4), b = finZ[1] + 120 * Math.sin(i * 1.9 + 1); let k = smooth(a, a + 150, z) * smooth(b, b - 170, z); for (const g of GAPS) k *= 1 - Math.exp(-(((z - g - (g === GAPS[0] ? 9 : 52) * Math.sin(i * 2.1 + g)) / 21) ** 2)); return k * clamp(.78 + .8 * n2(z / 74 + i * 5.1, i * 3.3)); };
/** warm mouths in the stone: x, z, radius of the ring of bare rock round each */
export const VENTS: [number, number, number][] = [[560, 1130, 46], [618, 1060, 27], [505, 1192, 31], [648, 1182, 36], [548, 1040, 17], [690, 1108, 21], [592, 1246, 26], [470, 1118, 19], [724, 1220, 24]];
/** open fractures of the glacier: along which way, from, to, where, half width, depth */
interface Frac { v: 0 | 1; a: number; b: number; f: (t: number) => number; w: number; d: number; plug: number[]; }
export const FRACS: Frac[] = [
  { v: 0, a: -600, b: 520, f: t => -240 + 36 * Math.sin(t / 171 + 1.2) + 13 * n2(t / 41, 1.7) + 4 * n2(t / 11, 6.1), w: 3.1, d: 17, plug: [-196, 88, 330] },
  { v: 1, a: -236, b: 470, f: t => 268 + 30 * Math.sin(t / 121) + 12 * n2(t / 37, 5.2) + 3.5 * n2(t / 9, 2.4), w: 2.1, d: 11, plug: [-30, 208] },
  { v: 1, a: -190, b: 560, f: t => -452 + 42 * Math.sin(t / 150 + 2) + 11 * n2(t / 43, 8.8) + 3.5 * n2(t / 10, 4.4), w: 2.5, d: 13, plug: [70, 330] },
  { v: 0, a: -470, b: 280, f: t => 372 + .16 * t + 26 * Math.sin(t / 97) + 9 * n2(t / 33, 3.9) + 3 * n2(t / 9, 9.1), w: 1.8, d: 9, plug: [-250, 60] },
];
/** where the nearest fracture runs: distance from its middle in half widths, how deep it is here */
export const FR = { e: 9, d: 0, m: 1e9 };
function fracture(x: number, z: number) { FR.e = 9; FR.d = 0; FR.m = 1e9; for (const f of FRACS) { const t = f.v ? z : x, s = f.v ? x : z; if (t < f.a || t > f.b) continue; const o = s - f.f(t); if (Math.abs(o) > 24) continue; const c = smooth(f.a, f.a + 130, t) * smooth(f.b, f.b - 130, t); let k = c * (.72 + .5 * n2(t / 64, f.w)); for (const q of f.plug) k *= smooth(5, 40, Math.abs(t - q)); const w = f.w * (.35 + .65 * c) * (.75 + .5 * n2(t / 27, f.d + 2)) * smooth(0, .10, k) + .02; const e = Math.abs(o) / w; FR.m = Math.min(FR.m, Math.abs(o)); if (k > .01 && e < FR.e) { FR.e = e; FR.d = f.d * k; } } }
export const R4 = { ice: 1, shelf: 0, scar: 0, dune: 0, halo: 0, fin: 0, salt: 0, far: 0, /** half widths from the middle of the Scar's floor; 1 is the foot of the wall, 2 the rim */ s: 9, /** height above the edge: 0 foot, 1 top */ up: 0, /** warmth of the ground, 0..1 */ hot: 0 };
export function region(x: number, z: number) {
  const q = n2(x / 230 + 5.1, z / 230) * 78 + n2(x / 71, z / 71 + 3) * 24, r = R4; r.far = smooth(2500, 4100, Math.hypot(x, z));
  { const d = Math.abs(x - scarX(z)) + n2(x / 31, z / 31) * 6, W = scarW(z); r.s = d < W ? d / W : 1 + (d - W) / 66; r.scar = Math.max(smooth(3.5, 2.7, r.s), smooth(64, 40, Math.abs(z - GULLY - .42 * Math.max(0, Math.abs(x - scarX(z)) - 40))) * smooth(-396, -340, x - scarX(z)) * smooth(0, -20, x - scarX(z))) * scarC(z); }
  { const e = edgeZ(x) - z, t = clamp((RAMP.z0 - z) / (RAMP.z0 - RAMP.z1)), rw = smooth(RAMP.w * 1.55, RAMP.w * .72, Math.abs(x - RAMP.x + n2(x / 40, z / 40) * 14 + 22 * Math.sin(z / 120))) * smooth(-420, -470, z); const wall = smooth(-13, 9, e + ridged(x / 23 + 2, z / 90, 2) * 11 - 5); r.up = lerp(wall, Math.max(wall * smooth(-700, -900, z), t * t * (3 - 2 * t)), rw); r.shelf = Math.max(smooth(-60, 40, e), rw * smooth(-430, -500, z)) * (1 - r.scar); }
  r.dune = smooth(640, 500, Math.hypot(x + 1230, (z - 420) * .96) + q * 1.7) * (1 - r.shelf); { const d = Math.hypot(x - 580, z - 1130); r.halo = smooth(430, 300, d + q * .7) * (1 - r.dune); }
  r.fin = smooth(470, 570, x + q) * smooth(1010, 930, x + q * .3) * smooth(finZ[0] - 170, finZ[0] + 60, z + q) * smooth(finZ[1] + 170, finZ[1] - 50, z + q) * (1 - r.shelf) * (1 - r.scar) * (1 - r.halo);
  r.salt = Math.max(smooth(560, 690, z + q * .8), smooth(-640, -760, x + q * .6), smooth(900, 1000, x) * .9) * (1 - Math.max(r.shelf, r.dune, r.halo, r.scar)); r.hot = 0; if (r.halo > 0) for (const [a, b, R] of VENTS) { const d = Math.hypot(x - a, z - b) * (1 + .16 * n2(x / 17 + a, z / 17)) / R; r.hot = Math.max(r.hot, smooth(1.5, .55, d)); }
  r.ice = Math.max(0, 1 - Math.max(r.shelf, r.scar, r.dune, r.halo, r.fin, r.salt)); return r;
}
/** rock that stands in beds */
const beds = (h: number, x: number, z: number, b: number, k: number) => { const j = h / b + n2(x / 36, z / 36) * .7 + n2(x / 9, z / 9) * .15, f = Math.floor(j), t = j - f; return lerp(h, h + (f + smooth(.46, .95, t) - j) * b, k); };
/** wind-packed snow of silica: low plates with a sharp edge on the side the wind comes from */
/** wide places where the wind keeps the ice bare */ export const bare = (x: number, z: number) => Math.max(smooth(.10, -.14, n2(x / 300 + 1.3, z / 250 + 4.1) + .35 * n2(x / 90, z / 90 + 2)), smooth(125, 70, Math.hypot(x - 40, z - 70)));
const drift = (x: number, z: number) => { const u = x * .82 + z * .57, v = -x * .57 + z * .82, a = n2(u / 38 + 3, v / 17), b = n2(u / 11, v / 4.6 + 6); return (1 - .97 * bare(x, z)) * (smooth(.10, .34, a + b * .34) * .24 + smooth(.32, .60, a + b * .3) * .20 + fbm(x / 2.6, z / 1.7, 2) * .012); };
/** ripples and dunes of silica: long blades that lean over, thin as a wall at the top */
function duneH(x: number, z: number) {
  const wx = x + n2(x / 170 + 2, z / 170) * 46, wz = z + n2(x / 150, z / 150 + 6) * 40, u = (wx * .86 + wz * .51) / 92, v = (-wx * .51 + wz * .86), f = u - Math.floor(u), c = .62 /* the gentle side is longer than the steep one */, p = f < c ? f / c : (1 - f) / (1 - c); const top = 15.5 * clamp(.62 + .72 * n2(v / 118 + Math.floor(u) * 3.7, Math.floor(u) * 1.9)), body = Math.pow(p, 1.7) * top;
  const u2 = (wx * .28 - wz * .96) / 41, f2 = u2 - Math.floor(u2), p2 = f2 < .6 ? f2 / .6 : (1 - f2) / .4; return Math.max(0, body - .9) + Math.pow(p2, 2.1) * 2.3 * smooth(.6, 5, body) + .32;
}
let ready = false;
function raw(x: number, z: number): number {
  const r = region(x, z); fracture(x, z); let h = .10 * n2(x / 190 + 4, z / 170) + drift(x, z) * smooth(2, 9, FR.m); FR.d *= r.ice;
  if (r.salt > 0) { const y = .30 + .16 * n2(x / 60, z / 60) + fbm(x / 7, z / 7, 2) * .05; h = lerp(h, y, r.salt); }
  if (r.fin > 0) { let y = .55 + fbm(x / 28, z / 28, 3) * .9; for (let i = 0; i < FINS; i++) { const d = Math.abs(x - finX(i, z)); if (d < 46) { const k = finK(i, z); y += k * (7.5 * Math.exp(-((d / 13) ** 2)) + 2.2 * Math.exp(-((d / 27) ** 2))); } } h = lerp(h, y, r.fin); }
  if (r.dune > 0) h = lerp(h, duneH(x, z), smooth(0, .8, r.dune));
  if (r.halo > 0) { const d = Math.hypot(x - 580, z - 1130) + n2(x / 60, z / 60) * 30; let y = 1.2 + 17 * smooth(330, 40, d) + fbm(x / 46, z / 46, 3) * 5.5 * smooth(360, 220, d) + fbm(x / 8, z / 8, 2) * .35; y = beds(y, x, z, 2.6, .62 * smooth(1.5, 5, y)); for (const [a, b, R] of VENTS) { const e = Math.hypot(x - a, z - b); if (e > R * 1.7) continue; const n = 1 + .13 * n2(x / (R * .35) + a, z / (R * .35)), t = e / (R * .30) * n; /* pans of sinter that step down to the mouth */ y += lerp(0, 1.5 * smooth(5.2, 1.2, t) - 1.9 * smooth(1.15, .55, t), 1) + .22 * Math.exp(-(((t - 1.35) / .16) ** 2)) + .16 * Math.exp(-(((t - 2.15) / .18) ** 2)) + .12 * Math.exp(-(((t - 3.1) / .2) ** 2)); } h = lerp(h, y, r.halo); }
  if (r.shelf > 0) { const top = SHELF_Y + fbm(x / 210, z / 210, 3) * 11 * smooth(0, 160, edgeZ(x) - z) + smooth(0, 1400, edgeZ(x) - z) * 34 + drift(x + 700, z) * 1.6, foot = .5 + 5.5 * smooth(-60, -8, edgeZ(x) - z) * (.5 + .5 * ridged(x / 31, z / 31, 2)); h = lerp(h, foot, smooth(0, .5, r.shelf) * (1 - r.up)); h = lerp(h, top + fbm(x / 9, z / 9, 2) * .25, r.up); }
  if (r.scar > 0) { const rim = 13 * smooth(3.5, 2.2, r.s) * smooth(.2, 1, r.scar) + 1, t = clamp(r.s - 1), D = (rim - SCAR_Y) * scarC(z), d2 = Math.abs(x - scarX(z)), g = smooth(74, 34, Math.abs(z - GULLY - .42 * Math.max(0, d2 - 40) + n2(x / 40, z / 40) * 12)) * smooth(0, -20, x - scarX(z)), t2 = clamp((d2 - scarW(z) * .8) / 296); let w = beds(D * Math.pow(t * t * (3 - 2 * t), .9), x, z, 11.5, .80 * smooth(0, .10, t) * smooth(1, .9, t)); w = lerp(w, D * t2 + fbm(x / 17, z / 17, 2) * .9 * smooth(0, .1, t2) * smooth(1, .9, t2), g); const fl = .5 + fbm(x / 19, z / 19, 3) * 1.3 + smooth(.30, 1.05, r.s) * 1.9 * (.8 + .3 * n2(x / 37, z / 37)); h = lerp(h, lerp(rim, SCAR_Y + fl * smooth(1.1, .8, t) + w, scarC(z)), smooth(0, .35, r.scar)); }
  if (FR.d > 0) { /* clean walls, a floor of drifted snow */ const k = smooth(1.12, .80, FR.e); h = lerp(h, -FR.d + 1.1 * n2(x / 6, z / 6) + 1.6 * FR.e * FR.e, k) + .16 * smooth(2.2, 1.1, FR.e) * (1 - k); }
  if (r.far > 0) { const a = Math.atan2(z, x); h += r.far * (Math.pow(ridged(x / 1900 + 3, z / 1900 + 8, 4), 1.4) * 640 + 16) * (1 - .62 * smooth(.75, .2, Math.abs(a - .15))) * smooth(9500, 5200, Math.hypot(x, z)); } return h;
}
export function land(x: number, z: number): number {
  if (!ready) { ready = true; for (const f of FLATS) if (!f.y) f.y = raw(f.x, f.z) + .1; for (const p of POSTS2) p.y = raw(p.x, p.z); }
  let h = raw(x, z);
  for (const f of FLATS) { const d = Math.hypot(x - f.x, z - f.z), o = f === FLATS[0] ? 1.5 : f === FLATS[1] ? 1.5 : 2.2; if (d < f.r * o) h = lerp(h, f.y + (f === FLATS[0] ? 0 : fbm(x / 9, z / 9, 2) * .10 + n2(x / 21, z / 21) * .08), smooth(f.r * o, f.r * .98, d + n2(x / 7, z / 7) * 3)); }
  for (const f of POSTS2) { const d = Math.hypot(x - f.x, z - f.z), R = 6; if (d < R) h = lerp(h, f.y + fbm(x / 5, z / 5, 2) * .04, smooth(R, R * .35, d)); }
  { const d = Math.hypot(x - NIM.x, z - NIM.z); if (d < 9) h = lerp(h, POSTS2[4].y, smooth(9, 4, d)); }
  { const S = STATION, dx = x - S.x, dz = z - S.z, d = Math.hypot(dx * .8, dz * 1.1); if (d < 46) h = lerp(h, S.y + fbm(x / 9, z / 9, 2) * .10 + fbm(x / 2.6, z / 2.6, 2) * .05, smooth(40, 13, d + n2(x / 8, z / 8) * 4)); }
  return h;
}
/** the country round about, as one sees it from a pod: ice fields cut by long fractures, dark upland of glass, ranges */
export function wide(x: number, z: number): number {
  const r = Math.hypot(x, z) + 1e-6, f1 = smooth(24e3, 9e3, r), f2 = smooth(80e3, 28e3, r), f3 = smooth(300e3, 100e3, r), X = x + n2(x / 9100 + 2, z / 9100) * 3000, Z = z + n2(x / 8300, z / 8300 + 5) * 3000;
  const a = n2(X / 16500 + 4, Z / 14200), b = n2(X / 5200, Z / 4700 + 6), c = n2(x / 1500 + 2, z / 1300), g = ridged(X / 8800 + 1, Z / 7900, 3), m = smooth(.02, .30, n2(x / 26000 + 9, z / 26000 + 3) + .04);
  return 3 + (a * 46 + b * 17 * f2 + c * 5 * f1) * f3 + (smooth(.12, .20, a + b * .25) * 95 + m * g * g * 1150) * f3;
}
/** cover: packed frost, obsidian, silica sand, salt; the rest is clear ice */
export function cover(x: number, z: number, h: number, ny: number, w: Float32Array) {
  const r = region(x, z), a = n2(x / 44 + 3, z / 44 + 6), b = n2(x / 14, z / 14 + 4), c = n2(x / 4.1 + 1, z / 4.1); fracture(x, z); const dr = drift(x, z), inF = r.ice * smooth(1.6, 1.0, FR.e) * (FR.d > .4 ? 1 : 0);
  let firn = r.ice * Math.max(smooth(.05, .16, dr + c * .03), smooth(.16, .42, a + b * .3 + c * .1) * .55 * (1 - .9 * bare(x, z))) * smooth(1.5, 4.5, FR.m), rock = 0, sand = 0, salt = r.salt * smooth(-.16, .10, a * .5 + b * .3 + n2(x / 410 + 7, z / 360) * 1.1 + .14);
  if (inF > 0) firn = Math.max(firn * (1 - inF), smooth(.86, .97, ny) * inF * .95);
  if (r.shelf > .02) { const up = r.up, f = smooth(-.34, -.05, a * .8 + b * .4 + c * .12) * smooth(.80, .95, ny); firn = lerp(firn, lerp(smooth(.72, .92, ny) * .9, f, smooth(.8, .97, up)), smooth(0, .3, r.shelf)); }
  if (r.fin > .02) { let k = 0; for (let i = 0; i < FINS; i++) { const d = Math.abs(x - finX(i, z)); if (d < 44) k = Math.max(k, finK(i, z) * smooth(34, 9, d + b * 7)); } sand = Math.max(sand, r.fin * smooth(.05, .55, k + a * .25) * .96); firn = Math.max(firn * (1 - r.fin), r.fin * (1 - sand) * smooth(-.2, .1, a + b * .4)); }
  if (r.dune > .02) { const pan = smooth(1.5, .55, h + b * .5); sand = Math.max(sand, r.dune * (1 - pan)); salt = Math.max(salt, r.dune * pan); firn *= 1 - r.dune; }
  if (r.halo > .02) { rock = Math.max(rock, r.halo * smooth(.12, .42, r.hot + b * .14 + c * .07)); const ring = r.halo * (1 - rock); firn = Math.max(firn * (1 - r.halo), ring * smooth(.7, .9, ny) * smooth(-.5, -.15, a + b * .5)); salt = Math.max(salt * (1 - r.halo), r.halo * smooth(.52, .85, r.hot) * smooth(-.15, .20, b + a * .4) * .9); rock *= 1 - salt * .9; }
  if (r.scar > .02) { const k = smooth(.05, .5, r.scar) * scarC(z); rock = Math.max(rock, k * Math.max(smooth(2.7, 2.1, r.s + b * .2), smooth(-1, -8, h + b * 4))); firn = lerp(firn, smooth(.86, .975, ny) * smooth(-.15, .2, a + b * .5) * .8, k * smooth(3, 2.2, r.s)); rock *= 1 - firn * .9; salt *= 1 - k; }
  if (r.far > .02) { const k = r.far * smooth(8, 60, h); rock = Math.max(rock, k * smooth(.94, .78, ny)); firn = Math.max(firn, k * smooth(.80, .95, ny) * .85); }
  rock = clamp(rock); firn = clamp(firn) * (1 - rock); salt = clamp(salt) * (1 - rock) * (1 - firn); sand = clamp(sand) * (1 - rock) * (1 - firn) * (1 - salt); w[0] = firn; w[1] = rock; w[2] = sand; w[3] = salt;
  const f = smooth(5200, 7000, Math.hypot(x, z)); if (f > 0) { const R = Math.max(smooth(.96, .86, ny), smooth(140, 420, h) * .55), F = smooth(-.14, .14, n2(x / 4700 + 2, z / 4100 + 7)) * (1 - R) * .75, V = smooth(.06, .30, n2(x / 6100 + 5, z / 5400)) * (1 - R) * (1 - F) * .7, L4 = [F, R, V * .4, V * .6]; for (let i = 0; i < 4; i++) w[i] = lerp(w[i], L4[i], f); }
}
/** what a pod's radar warns of */
export function danger(x: number, z: number): [number, string] { const r = region(x, z); for (const f of FLATS) if (Math.hypot(x - f.x, z - f.z) < f.r * 1.05) return [0, '']; if (Math.hypot(x - STATION.x, z - STATION.z) < STATION.r + 9) return [1, 'over a survey station']; fracture(x, z); if (r.ice > .5 && FR.m < 9) return [1, 'open fracture in the ice']; if (Math.hypot(x - KEEL.x, z - KEEL.z) < 40) return [1, 'splinter of ice, 46 metres']; if (r.hot > .15) return [1, 'hot vents']; if (r.fin > .4) return [1, 'ridges of glass up to 50 metres']; if (r.scar > .3 && r.s < 2.4) return [.95, 'walls of the Scar']; if (r.shelf > .3 && r.up < .97) return [.95, 'edge of the shelf']; if (r.dune > .5) return [.8, 'soft dunes']; return [0, '']; }
