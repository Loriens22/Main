import { clamp, smooth, lerp } from '../../core/globals';
import { fbm, n2, ridged } from '../../core/terrain';
import type { Flat } from './lyramap';
/** The land of Verdantis round Mistroot Marsh. x east, z south, metres. Halm hangs in the east for ever; both suns pass behind it once a day.
 *  All low ground lies about one level, that of the black water. */
export const WATER = 0;
export const FLATS: Flat[] = [{ x: 0, z: 0, r: 22, y: .95 }, /* before the grove of towers */ { x: -150, z: -1150, r: 22, y: 3.2 }, /* on the floor of the glen */ { x: -1050, z: 620, r: 20, y: 1.5 }, /* a raft of roots in the fen */ { x: 950, z: 780, r: 20, y: .75 }, /* a shoulder of the ridge */ { x: -1322, z: -420, r: 20, y: 166 }];
/** where picture and world are the same thing: a few steps east of the landing place, looking at Halm across a pool */
export const VIEW = { x: 27, z: 3.4, yaw: -97 * Math.PI / 180 };
/** a point seen from there: how far right of the middle (degrees), how far away */
export const seen = (deg: number, d: number): [number, number] => { const a = VIEW.yaw - deg * Math.PI / 180; return [VIEW.x - Math.sin(a) * d, VIEW.z - Math.cos(a) * d]; };
/** NIMBUS 2: a forerunner station on a rise in the marsh, half taken back by the roots */
export const STATION = { x: -392, z: -268, r: 13, y: 1.7 };
/** where people were meant to stop and look: id, place, what is looked at */
export const POSTS2: { id: string; x: number; z: number; vx: number; vz: number; y: number }[] = ([['pool', VIEW.x, VIEW.z, 90, 11], ['nave', -150, -1196, -150, -1420], ['bells', -1150, 550, -1250, 560], ['panes', 1010, 806, 1090, 850], ['edge', -1301.5, -411, 0, -270]] as [string, number, number, number, number][]).map(([id, x, z, vx, vz]) => ({ id, x, z, vx, vz, y: 0 }));
/** the ways, a stake every twenty-odd metres, dry nearly all along */
export const TRAILS: { id: string; p: [number, number][] }[] = [
  { id: 'station', p: [[-16,-4],[-36,16],[-60,16],[-72,-8],[-84,-40],[-80,-68],[-72,-96],[-76,-120],[-88,-148],[-92,-172],[-80,-204],[-72,-232],[-80,-260],[-96,-284],[-104,-312],[-120,-332],[-148,-332],[-176,-340],[-204,-356],[-232,-364],[-256,-344],[-280,-324],[-304,-304],[-328,-292],[-348,-276],[-372,-264]] },
  { id: 'look', p: [[-404,-272],[-436,-280],[-464,-288],[-496,-288],[-520,-280],[-540,-252],[-560,-232],[-572,-208],[-592,-188],[-604,-160],[-600,-132],[-608,-104],[-592,-76],[-580,-48],[-572,-20],[-576,12],[-576,44],[-592,72],[-592,100],[-600,128],[-612,152],[-624,180],[-652,200],[-680,212],[-708,220],[-740,208],[-768,208],[-800,200],[-828,188],[-856,176],[-884,172],[-912,180],[-940,172],[-968,176],[-992,188],[-1020,188],[-1048,180],[-1076,180],[-1104,172],[-1132,172],[-1160,180],[-1184,192],[-1212,200],[-1236,212],[-1260,224],[-1284,236],[-1288,212],[-1296,184],[-1300,152],[-1300,124],[-1300,96],[-1300,68],[-1300,40],[-1312,12],[-1316,-16],[-1324,-48],[-1324,-76],[-1336,-104],[-1340,-132],[-1336,-160],[-1336,-188],[-1336,-216],[-1344,-248],[-1336,-280],[-1336,-308],[-1344,-336],[-1340,-364],[-1324,-388]] },
  { id: 'nave', p: [[4,-16],[-20,0],[-40,20],[-64,12],[-72,-16],[-84,-40],[-80,-68],[-72,-96],[-76,-120],[-88,-148],[-92,-172],[-80,-204],[-72,-232],[-80,-260],[-96,-284],[-104,-312],[-116,-340],[-108,-372],[-104,-400],[-104,-428],[-108,-456],[-108,-480],[-112,-508],[-104,-536],[-100,-564],[-92,-592],[-88,-624],[-84,-648],[-76,-676],[-84,-708],[-92,-736],[-100,-764],[-112,-788],[-124,-820],[-136,-848],[-144,-876],[-140,-904],[-136,-936],[-140,-964],[-140,-992],[-152,-1024],[-156,-1048],[-156,-1076],[-152,-1104],[-148,-1128]] },
  { id: 'aisle', p: [[-148,-1172],[-148,-1196]] },
  { id: 'glen', p: [[-12,16],[-40,20],[-64,12],[-80,-8],[-100,-36],[-128,-48],[-156,-56],[-184,-56],[-212,-48],[-236,-36],[-256,-8],[-276,12],[-280,36],[-264,56],[-272,76],[-276,108],[-292,132],[-304,156],[-324,172],[-352,164],[-376,160],[-400,148],[-428,140],[-460,144],[-480,172],[-496,196],[-520,208],[-552,212],[-584,220],[-612,224],[-640,228],[-668,244],[-680,268],[-676,292],[-664,324],[-648,348],[-624,352],[-596,368],[-576,388],[-556,408],[-540,436],[-532,464],[-528,492],[-520,520],[-520,548],[-528,576],[-540,604],[-552,628],[-556,656],[-576,664],[-604,664],[-628,676],[-656,672],[-684,668],[-712,676],[-736,684],[-768,692],[-796,700],[-820,700],[-848,700],[-872,692],[-896,680],[-924,680],[-952,680],[-980,668],[-1004,656],[-1024,636],[-1032,620]] },
  { id: 'bells', p: [[-1068,612],[-1088,592],[-1112,572],[-1136,560],[-1144,552]] },
  { id: 'fen', p: [[16,12],[48,8],[80,4],[100,-12],[104,-40],[116,-64],[148,-60],[172,-56],[204,-56],[232,-56],[260,-56],[292,-52],[316,-40],[332,-16],[348,8],[364,32],[384,56],[400,76],[404,104],[412,132],[428,160],[448,180],[444,208],[464,232],[488,244],[516,256],[544,268],[564,284],[572,308],[604,320],[624,340],[648,356],[676,372],[704,380],[724,404],[752,412],[756,436],[748,460],[752,488],[760,516],[772,548],[760,576],[772,600],[788,624],[800,644],[820,660],[844,668],[868,680],[868,700],[892,712],[908,732],[928,748],[936,768]] },
  { id: 'panes', p: [[968,792],[956,764],[972,744],[996,740],[1016,756],[1012,784],[1008,804]] },
];
/** a footbridge of floats, from the raft one lands on to the panes */
export const WALK: { a: [number, number]; b: [number, number] } = { a: [968.4, 788], b: [1005.4, 804] };
/** distance to the nearest way, if there is one within forty metres or so */
const CELL = 48; let ways: Map<number, number[]> | null = null; const ck = (a: number, b: number) => (a + 512) * 1024 + b + 512;
export function wayD(x: number, z: number) {
  if (!ways) { ways = new Map(); TRAILS.forEach((t, k) => { for (let i = 1; i < t.p.length; i++) { const [ax, az] = t.p[i - 1], [bx, bz] = t.p[i]; for (let a = Math.floor((Math.min(ax, bx) - 40) / CELL); a <= Math.floor((Math.max(ax, bx) + 40) / CELL); a++) for (let b = Math.floor((Math.min(az, bz) - 40) / CELL); b <= Math.floor((Math.max(az, bz) + 40) / CELL); b++) { const q = ck(a, b); (ways!.get(q) || ways!.set(q, []).get(q)!).push(k, i); } } }); }
  const L = ways.get(ck(Math.floor(x / CELL), Math.floor(z / CELL))); let m = 1e9; if (L) for (let j = 0; j < L.length; j += 2) { const p = TRAILS[L[j]].p, [ax, az] = p[L[j + 1] - 1], [bx, bz] = p[L[j + 1]], dx = bx - ax, dz = bz - az, k = clamp(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz)); m = Math.min(m, Math.hypot(ax + dx * k - x, az + dz * k - z)); } return m;
}
/** the nave: two rows of towers that lead north to a round black pool */
export const NAVE = { x: -150, z0: -1190, z1: -1590, w: 21, step: 38 }; export const CHOIR = { x: -150, z: -1650, r: 26 };
export const naveX = (z: number) => NAVE.x + 16 * Math.sin((z + 1190) / 150);
/** the middle of the glen, and of its stream */
export const glenZ = (x: number) => 620 + 78 * Math.sin((x + 1050) / 185) + 30 * Math.sin((x + 1050) / 71); const wideG = (x: number) => 19 + 12 * n2(x / 90, 4.4) + 24 * Math.exp(-(((x + 1050) / 62) ** 2)) + 26 * smooth(-1480, -1560, x);
export const brookZ = (x: number) => glenZ(x) + 7 * Math.sin(x / 31 + 1) + 5 * Math.sin(x / 13) + 27 * Math.exp(-(((x + 1050) / 70) ** 2));
/** the crest of the ridge, and how high it stands */
export const crestX = (z: number) => -1312 + 34 * Math.sin(z / 230 + .6) + 13 * Math.sin(z / 67); const crestH = (z: number) => 168 * smooth(330, -300, z) * smooth(-1420, -900, z);
export const R3 = { marsh: 1, nave: 0, glen: 0, fen: 0, ridge: 0, far: 0, /** half the way from the middle of the glen to its wall is .5, the foot of the wall 1 */ g: 9, /** knolls out in the marsh */ k: 0 };
export function region(x: number, z: number) {
  const q = n2(x / 210 + 3.1, z / 210) * 90 + n2(x / 73, z / 73 + 7) * 26, r = R3; r.far = smooth(2700, 4300, Math.hypot(x, z));
  { const c = crestX(z), e = x - c, w = smooth(520, 250, z + q * .9) * smooth(-1500, -1250, z + q * 1.3); r.ridge = w * (e > 0 ? smooth(255, 170, e + q * .35) : smooth(-560, -330, e + q * .5)); }
  r.glen = smooth(1.12, .74, Math.hypot((x + 1090) / 580, (z - 640) / 420) + q * .0019) * (1 - r.ridge); r.g = Math.abs(z - glenZ(x)) / wideG(x);
  r.nave = smooth(560, 420, Math.hypot(x + 150, (z + 1400) * .92) + q) * (1 - r.ridge); r.fen = smooth(600, 450, Math.hypot(x - 1010, z - 830) + q * .9); r.marsh = Math.max(0, 1 - Math.max(r.ridge, r.glen, r.nave, r.fen)); return r;
}
/** wet ground: peat cut up by water. The edges are steep little banks that hold by their roots; between them it lies in cushions */
function marshH(x: number, z: number, wet: number) {
  const X = x + n2(x / 88 + 3, z / 88) * 27 + n2(x / 17, z / 17 + 3) * 3.4, Z = z + n2(x / 88, z / 88 + 8) * 27 + n2(x / 17 + 9, z / 17) * 3.4, ch = Math.abs(n2(X / 165 + 5, Z / 138 + 1)) * 3.6, a = n2(X / 66, Z / 58 + 4), b = n2(X / 23 + 2, Z / 21), c = n2(x / 6.4, z / 6.4 + 3);
  const v = Math.min(a * 1.15 + b * .55 + .20 - wet, ch - .17 - wet * .3) + c * .075, k = smooth(-.055, .075, v), hu = smooth(-.05, .34, n2(x / 3.1 + 7, z / 3.1)) * .20 + smooth(.0, .4, n2(x / 1.35, z / 1.35 + 5)) * .075;
  return lerp(-.86 + .56 * smooth(-.75, -.055, v) + c * .06, .30 + .72 * smooth(.05, .95, v) + hu, k) + fbm(x / 1.1, z / 1.1, 2) * .022;
}
/** the knolls beyond the pool, and those anywhere else in the marsh */
const KN: [number, number, number, number, number][] = [[430, -34, 120, 74, 21], [372, 178, 96, 70, 15], [560, 78, 170, 90, 30], [300, -205, 90, 60, 13], [208, 96, 44, 26, 3.2], [96, -44, 40, 22, 1.7]];
function knolls(x: number, z: number) { let h = 0; const w = n2(x / 41, z / 41) * .30 + n2(x / 13 + 3, z / 13) * .10; for (const [a, b, u, v, t] of KN) { const d = Math.hypot((x - a) / u, (z - b) / v) + w; if (d < 1) h = Math.max(h, t * smooth(1, .12, d) ** 1.25); } const n = n2(x / 330 + 6.2, z / 290 + 1.7) * 1.25 + n2(x / 96, z / 96 + 9) * .22; return Math.max(h, 34 * smooth(.30, .95, n) * smooth(260, 420, Math.hypot(x, z)) * smooth(60, 170, Math.hypot(x - STATION.x, z - STATION.z))); }
/** rock that stands in beds: a slope broken into steps, whose edges wander */
const beds = (h: number, x: number, z: number, b: number, k: number) => { const j = h / b + n2(x / 34, z / 34) * .8 + n2(x / 9, z / 9) * .16, f = Math.floor(j), t = j - f; return lerp(h, h + (f + smooth(.50, .96, t) - j) * b, k); };
let ready = false;
function raw(x: number, z: number): number {
  const r = region(x, z); let h = 0; r.k = 0;
  if (r.marsh > 0 || r.fen > 0 || r.glen > 0) { h = marshH(x, z, 0); const k = knolls(x, z) * (1 - r.fen); r.k = k; h += k > .02 ? k + smooth(0, 1.2, k) * (.9 - h) * .8 + fbm(x / 21, z / 21, 3) * 1.6 * smooth(2, 9, k) : 0; }
  if (r.fen > 0) { const a = n2(x / 37 + 2, z / 33), b = n2(x / 12, z / 12 + 6), v = a * 1.1 + b * .5 - .13; h = lerp(h, lerp(-.42 + .14 * b, .22 + .16 * smooth(.1, .7, v) + smooth(0, .4, n2(x / 2.4, z / 2.4)) * .10, smooth(-.05, .10, v)) + fbm(x / 1.3, z / 1.3, 2) * .02, r.fen); }
  if (r.nave > 0) { /* firm ground between the towers: soft swells, a black pool here and there */ const p = smooth(.34, .46, n2(x / 52 + 11, z / 52)) * smooth(26, 44, Math.abs(x - naveX(z))), e = Math.hypot(x - CHOIR.x, z - CHOIR.z) + n2(x / 9, z / 9) * 3, y = 2.9 + fbm(x / 95, z / 95, 3) * 4.2 * smooth(12, 60, Math.abs(x - naveX(z))) + smooth(0, .42, n2(x / 6.4, z / 6.4)) * .30 + fbm(x / 2.1, z / 2.1, 2) * .07; h = lerp(h, lerp(lerp(y, -.75, p), -1.05 + smooth(0, 9, 13 - e) * 0, smooth(CHOIR.r - 9, CHOIR.r - 15, e)), r.nave); }
  if (r.glen > 0) { const top = 44 + fbm(x / 150 + 4, z / 150, 3) * 17 + fbm(x / 23, z / 23, 3) * 2.6, s = Math.abs(z - glenZ(x)) - wideG(x) + n2(x / 24, z / 24) * 5 + n2(x / 8, z / 8 + 4) * 1.2, open = smooth(-690, -560, x), w = clamp(s / lerp(46, 230, open)), wall = beds(top * (w * w * (3 - 2 * w)) ** .86, x, z, 7.5, .72 * smooth(0, .12, w) * smooth(1, .85, w) * (1 - open)); const st = Math.abs(z - brookZ(x) - n2(x / 5, z / 5) * .8), W = 2.0 + .9 * n2(x / 22, 7.7); let fl = 1.35 + .9 * smooth(.3, 1, r.g) + smooth(-.1, .4, n2(x / 7, z / 7)) * .34 + fbm(x / 1.7, z / 1.7, 2) * .05; fl = lerp(-.62, fl, smooth(W * .7, W + 3.2, st)); h = lerp(h, Math.max(fl, fl + wall - .02) * (1 - .55 * smooth(-600, -540, x)), r.glen); }
  if (r.ridge > 0) { const e = x - crestX(z) + n2(x / 70, z / 70) * 12, H = crestH(z); let y: number; if (e > 0) { const g = ridged(z / 58 + 3, x / 260, 3) * 26, t = clamp((e + g * smooth(20, 90, e) - 26) / 178); y = H * (1 - (t * t * (3 - 2 * t)) ** .82); y = beds(y, x, z, 11, .78 * smooth(0, .10, t) * smooth(1, .9, t) * smooth(15, 60, H)); } else y = H * (1 - smooth(20, 520, -e)) + fbm(x / 60, z / 60, 3) * 7 * smooth(10, 90, -e); y += 2.4 * smooth(0, 30, H) * (1 - smooth(0, 14, Math.abs(e - 6))) + fbm(x / 7, z / 7, 2) * .30 * smooth(4, 30, H) + .9; h = lerp(h, Math.max(h, y), r.ridge); }
  if (r.far > 0) h += r.far * (smooth(.1, .7, ridged(x / 2300 + 4, z / 2300 + 1, 4)) * 260 + 8) * smooth(.75, -.45, x / (Math.hypot(x, z) + 1e-6)); return h;
}
export function land(x: number, z: number): number {
  if (!ready) { ready = true; for (const f of FLATS) if (!f.y) f.y = Math.max(1.0, raw(f.x, f.z)); for (const p of POSTS2) p.y = Math.max(.7, raw(p.x, p.z)); POSTS2[0].y = .82; }
  let h = raw(x, z); const k = R3.k;
  /* the pool of the picture: five metres ahead of where one stands, a bank on the left, a ledge on the right */ { const c = Math.cos(VIEW.yaw), s = Math.sin(VIEW.yaw), dx = x - VIEW.x, dz = z - VIEW.z, f = -dx * s - dz * c, l = dx * c - dz * s /* to the right */; if (f > -14 && f < 62 && Math.abs(l) < 34) { const n = n2(x / 3.1, z / 3.1) * .55 + n2(x / 1.2, z / 1.2) * .16, w = smooth(-14, -4, f) * smooth(62, 36, f) * smooth(34, 20, Math.abs(l)); const y = .62 + .16 * n + smooth(13, 30, f) * .55 * (1 + n * .4) + .26 * smooth(2.4, 6, Math.abs(l + .4)) * smooth(14, 9, f) + fbm(x / 1.1, z / 1.1, 2) * .03; const e = Math.hypot((f - 7.0) / 2.75, (l + .75 - (f - 7) * .22) / 2.35) + n * .42, e2 = Math.hypot((f - 17) / 3.4, (l + 6.5) / 6.5) + n * .5; h = lerp(h, Math.min(lerp(-.62, y, smooth(.82, 1.14, e)), lerp(-.6, y, smooth(.84, 1.12, e2))), w); } }
  for (const f of FLATS) { const d = Math.hypot(x - f.x, z - f.z); const o = f === FLATS[0] ? 1.28 : f === FLATS[4] ? 1.8 : 1.9; if (d < f.r * o) h = lerp(h, f.y + fbm(x / 9, z / 9, 2) * .10 + n2(x / 21, z / 21) * .08 + smooth(.05, .4, n2(x / 2.8, z / 2.8)) * .035, smooth(f.r * o, f.r * .98, d + n2(x / 7, z / 7) * 3)); }
  for (const f of POSTS2) { const d = Math.hypot(x - f.x, z - f.z), R = f.id === 'pool' ? 2.6 : 6; if (d < R) h = lerp(h, f.y + fbm(x / 5, z / 5, 2) * .04, smooth(R, R * .35, d)); }
  { const S = STATION, dx = x - S.x, dz = z - S.z, d = Math.hypot(dx * .8, dz * 1.1); if (d < 46) h = lerp(h, S.y + fbm(x / 9, z / 9, 2) * .10 + smooth(.1, .4, n2(x / 3, z / 3)) * .06, smooth(40, 13, d + n2(x / 8, z / 8) * 4)); }
  const w = wayD(x, z); if (w < 5) h = Math.max(h, lerp(h, .30 + fbm(x / 3, z / 3, 2) * .09, smooth(4.6, 1.5, w))); R3.k = k; return h;
}
/** the country round about, as one sees it from a pod: plates of swamp with lakes between them, winding rivers, soft ranges in the west */
export function wide(x: number, z: number): number {
  const r = Math.hypot(x, z) + 1e-6, f1 = smooth(24e3, 9e3, r), f2 = smooth(80e3, 28e3, r), f3 = smooth(300e3, 100e3, r), X = x + n2(x / 9100 + 2, z / 9100) * 3400, Z = z + n2(x / 8300, z / 8300 + 5) * 3400, west = smooth(.45, -.6, x / r);
  const a = n2(X / 15500 + 4, Z / 12200), b = n2(X / 4700, Z / 4100 + 6), c = n2(x / 1400 + 2, z / 1300), g = ridged(X / 8200 + 1, Z / 7100, 3), m = smooth(.0, .34, n2(x / 24000 + 9, z / 24000 + 3) + .10);
  return 1.6 + (a * 34 + b * 15 * f2 + c * 5 * f1) * f3 + m * g * g * 780 * west * f3;
}
/** cover: moss, roots, rock, spores; the rest is black mud */
export function cover(x: number, z: number, h: number, ny: number, w: Float32Array) {
  const r = region(x, z), a = n2(x / 41 + 3, z / 41 + 6), b = n2(x / 13, z / 13 + 4), c = n2(x / 3.7 + 1, z / 3.7), L = h - WATER;
  let moss = smooth(.10, .52, L + b * .16 + c * .10) * (.90 - .35 * smooth(.15, .5, a + b * .4)), root = r.nave * smooth(.15, -.25, a + b * .5) * .9 + r.marsh * smooth(.08, .34, b + a * .5 - .06) * smooth(1.6, .3, L) * .85, rock = Math.max(smooth(.80, .62, ny) * (1 - .5 * smooth(1.5, .3, L)), r.ridge * smooth(.90, .74, ny), r.glen * smooth(.88, .72, ny) * smooth(1.2, 3, L)), spore = r.glen * smooth(1.35, .8, r.g) * smooth(.4, .8, L) * smooth(-.30, .18, b + a * .5 + .12) + r.marsh * smooth(.36, .52, a * .6 + b * .7) * smooth(.2, .5, L) * .8 + r.nave * smooth(.26, .46, n2(x / 27 + 5, z / 27) + c * .15) * .9;
  rock = clamp(rock); spore = clamp(spore) * (1 - rock); root = clamp(root) * (1 - rock) * (1 - spore); moss = clamp(moss) * (1 - rock) * (1 - spore) * (1 - root * .8); if (r.fen > .1) { root *= 1 - r.fen * .3; moss = Math.max(moss, r.fen * smooth(.05, .22, L) * .8); }
  w[0] = moss; w[1] = root; w[2] = rock; w[3] = spore;
  const f = smooth(5200, 7000, Math.hypot(x, z)); if (f > 0) { const R = Math.max(smooth(.95, .84, ny), smooth(300, 620, h) * .5), S = smooth(.10, .30, n2(x / 3900 + 2, z / 3500 + 7)) * (1 - R) * .5, V = smooth(-.10, .18, n2(x / 5200 + 5, z / 4600)) * (1 - R) * (1 - S) * .7, L4 = [(1 - R) * (1 - S) * (1 - V) * .85, V, R, S]; for (let i = 0; i < 4; i++) w[i] = lerp(w[i], L4[i], f); }
}
/** what a pod's radar warns of */
export function danger(x: number, z: number): [number, string] { const r = region(x, z); for (const f of FLATS) if (Math.hypot(x - f.x, z - f.z) < f.r * 1.05) return [0, '']; if (Math.hypot(x - STATION.x, z - STATION.z) < STATION.r + 9) return [1, 'over a survey station']; if (raw(x, z) < WATER + .12) return [1, 'over open water']; if (r.nave > .4) return [1, 'towers up to 68 metres']; if (r.glen > .4) return [.95, 'walls of the glen']; if (r.ridge > .4) return [.9, 'steep ridge']; if (r.fen > .5) return [.8, 'ground may not carry']; return [0, '']; }
