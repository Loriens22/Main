import { clamp, smooth, lerp } from '../../core/globals';
import { fbm, n2, ridged, cell } from '../../core/terrain';
import type { Flat } from './lyramap';
/** The land of Cindervale round Redglass Basin. x east, z south, metres; both suns stand low in the west and never go far from there. The world keeps one face to them, and this is the edge of evening.
 *  Everything low lies about one level, that of the brine: where the ground dips under it there is a pool or a channel. */
/** the level of the brine on the flats, and of the lake in the rift */
export const BRINE = 0, RIFT_Y = -70;
/** the middle of the light: towards the suns, on the ground */ export const SUNV: [number, number] = [-.9992, .040];
export const FLATS: Flat[] = [{ x: 0, z: 0, r: 23, y: 1.05 }, /* the shelf before the needles, by the station */ { x: -655, z: 372, r: 20, y: 1.35 }, /* on top of the escarpment */ { x: 1392, z: -262, r: 21, y: 0 }, /* rim of the rift */ { x: -196, z: 1004, r: 21, y: 0 }, /* among the rings */ { x: -716, z: -1126, r: 20, y: 1.1 }];
/** Faint Horizon: the survey beacon, on a tongue of rock that points at the suns */
export const STATION = { x: -742, z: 318, r: 13, y: 1.9 };
/** where people were meant to stop and look: id, place, what is looked at */
export const POSTS2: { id: string; x: number; z: number; vx: number; vz: number; y: number }[] = ([['peaks', -56, 3, -300, 13], ['scarp', 720, -140, 960, -230], ['lip', -118, 1092, -500, 1290], ['ring', -640, -1210, -760, -1190], ['vent', 268, -690, 330, -770]] as [string, number, number, number, number][]).map(([id, x, z, vx, vz]) => ({ id, x, z, vx, vz, y: 0 }));
/** the ways, a stake every twenty-odd metres, on dry ground. They end at a landing place, the station or a view */
export const TRAILS: { id: string; p: [number, number][] }[] = [
  { id: 'station', p: [[-16, 8], [-44, 16], [-44, 32], [-60, 56], [-76, 76], [-104, 84], [-136, 84], [-164, 88], [-196, 100], [-224, 108], [-252, 104], [-276, 84], [-304, 80], [-332, 84], [-360, 88], [-388, 84], [-416, 84], [-436, 104], [-448, 136], [-464, 156], [-488, 176], [-512, 192], [-536, 212], [-564, 228], [-588, 252], [-604, 280], [-624, 304], [-648, 316], [-676, 324], [-704, 320], [-712, 332], [-688, 352], [-672, 364]] },
  { id: 'scarp', p: [[16, 4], [28, -24], [40, -48], [68, -68], [96, -80], [116, -100], [144, -120], [164, -148], [176, -172], [180, -200], [192, -232], [208, -252], [232, -268], [260, -268], [288, -268], [316, -268], [344, -272], [364, -252], [384, -232], [412, -224], [440, -224], [464, -212], [492, -200], [516, -180], [540, -168], [568, -168], [596, -160], [624, -172], [652, -176], [684, -168], [708, -152], [716, -136]] },
  { id: 'vent', p: [[172, -232], [176, -260], [164, -284], [144, -312], [148, -340], [156, -368], [172, -396], [184, -420], [192, -448], [204, -472], [216, -500], [228, -528], [236, -556], [248, -584], [256, -612], [264, -640], [264, -668], [264, -680]] },
  { id: 'rift', p: [[-188, 1020], [-164, 1044], [-140, 1056], [-120, 1076], [-132, 1096], [-140, 1120], [-148, 1148], [-156, 1176], [-156, 1208], [-152, 1236], [-148, 1264]] },
  { id: 'ring', p: [[-704, -1140], [-688, -1164], [-668, -1184], [-644, -1204]] },
  { id: 'top', p: [[1376, -260], [1348, -260], [1320, -260]] },
];
/** distance to the nearest way */
export function wayD(x: number, z: number) { let b = 1e9; for (const t of TRAILS) for (let i = 1; i < t.p.length; i++) { const [ax, az] = t.p[i - 1], [bx, bz] = t.p[i]; if (Math.min(ax, bx) - x > b || x - Math.max(ax, bx) > b) continue; const dx = bx - ax, dz = bz - az, k = clamp(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz)); b = Math.min(b, Math.hypot(ax + dx * k - x, az + dz * k - z)); } return b; }
/** ponds inside rings of stone-white crust: x, z, radius, how much of an island is left of the vent */
export const RINGS: [number, number, number, number][] = [[-790, -1206, 34, .55], [-640, -1290, 21, 0], [-905, -1100, 46, .8], [-860, -1330, 26, 0], [-560, -1150, 17, .4], [-1010, -1260, 30, .5], [-700, -1390, 38, .7], [-1080, -1090, 19, 0], [-600, -1010, 24, 0], [-820, -980, 28, .6], [-960, -940, 16, 0], [-500, -1290, 27, .5], [-1150, -1190, 25, .4], [-930, -1440, 33, 0], [-770, -1100, 9, 0], [-690, -1225, 8, 0], [-735, -1300, 12, .5], [-1010, -1010, 12, 0]];
export const riftZ = (x: number) => 1300 + 84 * Math.sin(x / 610 + .4) + 34 * Math.sin(x / 233 + 1);
const cap = (x: number) => smooth(-1950, -1500, x) * smooth(1980, 1560, x);
export const R2 = { red: 1, needle: 0, scarp: 0, rift: 0, ring: 0, vent: 0, far: 0, /** distance from the middle of the rift, and how far up the escarpment, 0..3 */ d: 0, up: 0 };
export function region(x: number, z: number) {
  const q = n2(x / 240 + 3.1, z / 240) * 95 + n2(x / 80, z / 80 + 7) * 24, r = R2; r.far = smooth(2900, 4600, Math.hypot(x, z)); r.d = Math.abs(z - riftZ(x)) + n2(x / 60 + 2, z / 60) * 13; r.rift = smooth(330, 230, r.d + q * .2) * cap(x);
  r.ring = smooth(560, 400, Math.hypot(x + 800, (z + 1190) * 1.1) + q) * (1 - r.rift); r.vent = smooth(330, 200, Math.hypot(x - 330, (z + 770) * 1.05) + q * .8) * (1 - r.ring); r.scarp = smooth(720, 960, x + q * .5 + Math.max(0, z - 600) * .9) * (1 - r.rift); const rest = Math.max(0, 1 - Math.max(r.rift, r.ring, r.vent, r.scarp)); r.needle = rest * smooth(-270, -430, x + q * .7); r.red = rest - r.needle; return r;
}
/** pancakes of old melt with rounded fronts, lapping over one another, about the level of the brine */
function skins(x: number, z: number) {
  const wx = n2(x / 88 + 3, z / 88) * 30, wz = n2(x / 88, z / 88 + 8) * 30, X = x + wx, Z = z + wz, fr = n2(x / 6.1, z / 6.1) * .055 + n2(x / 2.3, z / 2.3 + 5) * .018;
  const a = n2(X / 78, Z / 50) + fr, b = n2(X / 43 + 5, Z / 27 + 2) + fr * 1.6, c = n2(X / 21 + 9, Z / 14 + 4) + fr * 2.2;
  return -.52 + smooth(-.30, .42, a) * 1.15 + smooth(-.045, .035, a + .06) * .42 + smooth(-.03, .035, b) * .34 + smooth(-.06, .06, c - .06) * .17 + a * .55 + fbm(x / 3.4, z / 3.4, 2) * .05;
}
/** the escarpment: three risers of forty-odd to sixty metres, gullied, facing the suns */
const RISE: [number, number][] = [[0, 44], [168, 58], [372, 62]];
function scarpH(x: number, z: number, o = R2) {
  const w = n2(z / 330 + 2, x / 900) * 120 + n2(z / 118 + 7, x / 420) * 46, gu = ridged(z / 46 + 3, x / 210, 3) * 30, s = x - 930 - w * .8 - Math.max(0, z - 600) * .9; let h = 0, u = 0; RISE.forEach(([at, up], i) => { const e = s - at - gu * (i === 1 ? 1.15 : .9) + n2(x / 9, z / 9) * 2.4 + 14, k = smooth(0, 17 + i * 3, e), ta = smooth(-46, 4, e) * .20; h += up * (k * .84 + ta * (1 - k) + .16 * smooth(8, 90, e) * k); u += k; }); o.up = u; const b = 2.6; /* beds of rock: ledges along the risers */ const j = h / b + n2(x / 37, z / 37) * .5, f = Math.floor(j), t = j - f; return lerp(h, (f + smooth(.35, .92, t)) * b, .55 * smooth(.02, .2, u % 1 * (1 - u % 1) * 4)) + 1.2 + fbm(x / 120, z / 120, 3) * 7 * smooth(0, 1, u) + fbm(x / 9, z / 9, 2) * .16;
}
/** the long break in the ground, full of white crust */
function riftH(x: number, z: number, d: number, top: number) {
  const D = -RIFT_Y * cap(x); /* a slide of old rubble makes a way down */ const sl = Math.exp(-(((x + 150) / 120) ** 2)) * smooth(0, 40, riftZ(x) - z), a = lerp(56 + 15 * n2(x / 150, 3.3), 34, sl), b = lerp(118 + 22 * n2(x / 120 + 5, 7.1), 262, sl), t = clamp((d - a) / (b - a)); const st = 5, j = t * st + n2(x / 26, z / 26) * .22 * (1 - sl), f = Math.floor(j), g = (f + smooth(.42, .95, j - f)) / st, w = lerp(clamp(g), t + n2(x / 14, z / 14) * .02 * smooth(0, .2, t) * smooth(1, .8, t), sl * .9);
  const fl = -.75 + smooth(12, 50, d + n2(x / 21, z / 21) * 26) * 2.2 + n2(x / 17 + 3, z / 11) * .8 + n2(x / 47, z / 60) * 1.1 + fbm(x / 4, z / 4, 2) * .09; return lerp(-D + fl, top + 7 * Math.exp(-(((d - b - 26) / 46) ** 2)), w);
}
/** the way the light comes in from the west, seen from the landing place: 1 in the middle of it */
const way = (x: number, z: number) => smooth(-31, -36, x + n2(z / 9, 2.2) * 3) * smooth(-620, -380, x) * smooth(50 + -x * .16, 20 + -x * .10, Math.abs(z - .04 * x + n2(x / 40, 5.5) * 16));
let ready = false;
function raw(x: number, z: number): number {
  const r = region(x, z), sk = skins(x, z), v = way(x, z); let h = sk + .20 * r.red; if (v > 0) { /* the road of light: long low swells across it, brine between them */ const wz = z + n2(x / 13, z / 30 + 8) * 5, u = n2(x / 9.5 + 1.3, wz / 27 + 2) + .55 * n2(x / 4.6 + 4, wz / 12) + .5 * n2(x / 31, z / 44 + 5), k = smooth(-.34, .30, u) * .78 + smooth(.12, .62, u) * .42 - .44 + n2(x / 2.6, z / 5.5) * .055; h = lerp(h, k, v); }
  if (r.needle > 0) h += r.needle * (smooth(.05, .5, fbm(x / 210 + 2, z / 210, 3)) * 5 + .06);
  if (r.vent > 0) h += r.vent * (2.6 + fbm(x / 60, z / 60, 3) * 7);
  if (r.ring > 0) { let k = .95 + sk * .22 + fbm(x / 70, z / 70, 2) * .5; for (const [a, b, R, is] of RINGS) { const e = Math.hypot(x - a, z - b); if (e > R * 1.9) continue; const n = 1 + .14 * n2(x / (R * .5) + a, z / (R * .5)) + .05 * n2(x / (R * .13), z / (R * .13)), q = e / R * n, rim = .62 * Math.exp(-(((q - 1.06) / .13) ** 2)) + .24 * Math.exp(-(((q - 1.34) / .11) ** 2)); const bed = -.55 - .5 * smooth(.92, .55, q) + is * 1.75 * smooth(.42, .14, q); k = lerp(k, q < 1.0 ? lerp(bed, k * .3, smooth(.88, 1.02, q)) : k, smooth(1.9, 1.5, q)) + rim; } h = lerp(h, k, r.ring); }
  if (r.scarp > 0) h = lerp(h, scarpH(x, z, r), r.scarp); else r.up = 0;
  if (r.rift > 0) h = riftH(x, z, r.d, lerp(h, Math.max(h, 1.6) + 1, r.rift)); if (r.far > 0) h += r.far * (ridged(x / 2100 + 4, z / 2100 + 1, 4) * 480 + 14) * smooth(-.55, .35, (x + z * .2) / (Math.hypot(x, z) + 1e-6)); return h;
}
export function land(x: number, z: number): number {
  if (!ready) { ready = true; for (const f of FLATS) if (!f.y) f.y = Math.max(1.2, raw(f.x, f.z)); for (const p of POSTS2) p.y = Math.max(p.id === 'peaks' ? .42 : .9, raw(p.x, p.z)); }
  let h = raw(x, z); const up = R2.up;
  for (const f of FLATS) { const d = Math.hypot(x - f.x, z - f.z); const o = f === FLATS[0] ? 1.45 : 2.4; if (d < f.r * o) h = lerp(h, f.y + fbm(x / 9, z / 9, 2) * .10 + n2(x / 21, z / 21) * .10, smooth(f.r * o, f.r * .98, d + n2(x / 7, z / 7) * 3)); }
  for (const f of POSTS2) { const d = Math.hypot(x - f.x, z - f.z); const R = f.id === 'peaks' ? 1.9 : 11; if (d < R) h = lerp(h, f.y + fbm(x / 5, z / 5, 2) * .05, smooth(R, R * .3, d)); }
  { const S = STATION, dx = x - S.x, dz = z - S.z, d = Math.hypot(dx * .72, dz * (1.25)); if (d < 40) h = lerp(h, S.y + fbm(x / 9, z / 9, 2) * .08, smooth(34, 11, d + n2(x / 8, z / 8) * 3)); }
  R2.up = up; return h;
}
/** the country round about, as one sees it from a pod: plains of lava about the level of the brine with lakes in them, long steps, ranges away from the suns. Broad shapes only; the folds are drawn by the shader */
export function wide(x: number, z: number): number {
  const r = Math.hypot(x, z), f1 = smooth(24e3, 9e3, r), f2 = smooth(80e3, 28e3, r), f3 = smooth(300e3, 100e3, r), X = x + n2(x / 9100 + 2, z / 9100) * 2600, Z = z + n2(x / 8300, z / 8300 + 5) * 2600, west = smooth(-.30, -.85, x / r);
  const a = n2(X / 14500 + 4, Z / 8200), b = n2(X / 5200, Z / 3100 + 6), c = n2(x / 1500 + 2, z / 1150), t = a * 1.6 + b * .5 * f2, m = smooth(-.02, .34, n2(x / 21000 + 9, z / 21000 + 3)), g = ridged(X / 7600 + 1, Z / 5200, 3);
  return 2.4 + (a * 24 + b * 13 * f2 + c * 4 * f1) * f3 + ((smooth(.13, .20, t) * 85 + smooth(.40, .48, t) * 120) * (1 - west * .85) + m * g * g * 900 * (1 - west * .94)) * f3;
}
/** the level of the brine that could stand here: the rift has its own */
export const levelAt = (x: number, z: number) => { const d = Math.abs(z - riftZ(x)); return d < 300 && cap(x) > .02 ? RIFT_Y : BRINE; };
/** cover: glass, rock, salt, ash; the rest is wrinkled slab */
export function cover(x: number, z: number, h: number, ny: number, w: Float32Array) {
  const r = region(x, z), a = n2(x / 64 + 3, z / 41 + 6), b = n2(x / 17, z / 13 + 4), c = n2(x / 5.3 + 1, z / 5.3), L = r.rift > .5 && r.d < 150 ? h - RIFT_Y : h; const low = smooth(1.9, .35, L);
  let glass = r.red * smooth(.02, .20, a + b * .34) * smooth(2.6, 1.2, L) + r.needle * smooth(.18, .36, a + b * .30) * .9 + r.vent * smooth(.10, .3, b + a * .4) * .7, salt = r.ring * smooth(-.45, -.10, a * .5 + b * .3 + .1) * .96 + r.rift * smooth(200, 90, r.d) * smooth(-.55, -.2, a * .4 + b * .4) + r.vent * smooth(.22, .42, n2(x / 31 + 9, z / 31)) * .8, ash = r.scarp * smooth(.90, .985, ny) * smooth(-.2, .1, a + b * .4 + .1) * .95 + (r.red + r.needle) * smooth(.20, .40, n2(x / 120 + 8, z / 95) + c * .10 + b * .1) * smooth(.8, 1.6, L) * .85, rock = Math.max(smooth(.86, .70, ny), r.scarp * smooth(.93, .80, ny), r.far * smooth(.95, .82, ny));
  /* a line of crystals along every shore */ salt = Math.max(salt, smooth(.13, .06, Math.abs(L - .15 - c * .06)) * smooth(-.25, .15, b + .1) * (1 - r.scarp) * .85 * (low > 0 ? 1 : 0)); rock = clamp(rock); if (r.rift > .5) { rock *= 1 - .45 * smooth(-.1, .3, b + a * .5) * smooth(-10, -50, h); }
  salt = clamp(salt) * (1 - rock); ash = clamp(ash) * (1 - rock) * (1 - salt); glass = clamp(glass) * (1 - rock) * (1 - salt) * (1 - ash); w[0] = glass; w[1] = rock; w[2] = salt; w[3] = ash;
  const f = smooth(5200, 7000, Math.hypot(x, z)); if (f > 0) { const R = Math.max(smooth(.97, .86, ny), smooth(140, 420, h) * .6), S = smooth(.02, .22, n2(x / 4300 + 2, z / 3300 + 7)) * smooth(16, 5, h) * (1 - R) * .9, V = smooth(-.05, .25, n2(x / 6100 + 5, z / 5200)) * (1 - R) * (1 - S) * .8, L4 = [.16 * (1 - R) * (1 - S) * (1 - V), R, S, V]; for (let i = 0; i < 4; i++) w[i] = lerp(w[i], L4[i], f); }
}
/** the same line for a shader: distance from the middle of the rift; 1e4 beyond its ends */
export const RIFT_GL = 'float rift(vec2 p){float x=p.x;if(x<-1945.||x>1975.)return 1e4;return abs(p.y-(1300.+84.*sin(x/610.+.4)+34.*sin(x/233.+1.)));}';
/** what a pod's radar warns of */
export function danger(x: number, z: number): [number, string] { const r = region(x, z); for (const f of FLATS) if (Math.hypot(x - f.x, z - f.z) < f.r * 1.1) return [0, '']; if (Math.hypot(x - STATION.x, z - STATION.z) < STATION.r + 9) return [1, 'over a survey station']; if (raw(x, z) < levelAt(x, z) + .12) return [1, 'over brine']; if (r.vent > .4) return [.95, 'hot vents']; if (r.needle > .5) return [.9, 'rock needles']; if (r.rift > .4 && r.d < 240) return [.95, 'broken ground']; return [0, '']; }
void cell;
