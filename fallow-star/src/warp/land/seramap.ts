import { clamp, lerp, smooth } from '../../core/globals';
import { fbm, n2, ridged } from '../../core/terrain';
/** SERENARA. Two places on opposite sides of one planet, and the door between them. x east, z south, metres; heights over the quiet sea (tide) and over the floor of the field (cloud).
 *  The far side has its own origin: everything there is OFF further south in the same space, so that one step through the door is one shift of the axes and nothing is loaded. */
export const OFF = 16384;
/** the platform on its reef, and what lies round it */
export const DECK = 15.2, PLAT = { x: 0, z: 0 }, POOL = { x: 34, z: 6 };
/** where one can put a pod down */
export const FLATS = [{ x: 0, z: 0, y: DECK, r: 13 }, { x: 0, z: OFF, y: 0, r: 13 }];
/** the door over the sea: middle, radius of the dark part, how far the bands reach; it looks south towards the platform and leans back a little */
export const DOOR = { x: 260, y: 960, z: -3350, r: 620, reach: 4600, lean: .10 };
/** the same door, seen from the far side */
export const DOOR2 = { x: 0, y: 800, z: OFF - 3000, r: 620, reach: 4200, lean: .06 };
/** the lane of lights one follows to it: the craft leaves the water at the third pair */
export const LANE = [[88, -330], [128, -760], [168, -1190], [200, -1620], [226, -2050], [246, -2480], [256, -2850]] as [number, number][];
/** the reef: a crescent open to the south-west that takes the swell; inside it the bay */
export const REEF = { x: 26, z: -34, r: 265 };
/** THE GAP: the way through the reef, and out along the lane */
export const GAP = [[30, -34], [52, -110], [74, -240], [96, -400], [116, -640]] as [number, number][];
export const segD = (L: [number, number][], x: number, z: number) => { let d = 1e9; for (let i = 0; i < L.length - 1; i++) { const [a, b] = L[i], [c, e] = L[i + 1], u = c - a, v = e - b, t = clamp(((x - a) * u + (z - b) * v) / (u * u + v * v)); d = Math.min(d, Math.hypot(x - a - u * t, z - b - v * t)); } return d; };
const ang = (a: number, b: number) => Math.atan2(Math.sin(a - b), Math.cos(a - b));
/** how high the ground stands: the floor of the sea with the reef in it */
export function bed(x: number, z: number) {
  const dx = x - REEF.x, dz = z - REEF.z, d = Math.hypot(dx, dz), a = Math.atan2(dx, -dz) /* 0 north, clockwise */; let h = -150 - 60 * smooth(700, 2600, d) + 34 * fbm(x / 420, z / 420, 4) + 9 * fbm(x / 74, z / 74, 3);
  /* the shelf of the bay */ const wob = 34 * n2(x / 150, z / 150) + 12 * n2(x / 46, z / 46), sh = smooth(430, 250, d + wob); h = lerp(h, -23 + 5.5 * fbm(x / 60, z / 60, 4), sh);
  /* the crescent */ const open = smooth(2.1, 1.35, Math.abs(ang(a, .35))), q = (d - REEF.r - wob * .8) / 46, cr = Math.exp(-q * q) * open; h = Math.max(h, lerp(-160, -1.0 + 5.4 * n2(x / 90, z / 90 + 5) + 8.5 * ridged(x / 34, z / 34, 4) * smooth(-.2, .35, n2(x / 70 + 8, z / 70)) + 1.5 * n2(x / 8, z / 8) + .7 * n2(x / 3.1, z / 3.1), clamp(cr * 1.22)));
  /* heads of rock beyond it, over which the open sea breaks */ for (const [X, Z, R, H] of [[-420, -560, 60, 13], [520, -420, 46, 9], [640, 210, 74, 17], [-240, -900, 38, 7], [900, -980, 90, 24], [-1150, -260, 120, 31]]) { const l = Math.hypot(x - X, z - Z) + 9 * n2(x / 26, z / 26); if (l < R * 2.4) { /* stacks: ridges that run together, steep on the side of the swell, broken by clefts */ const w = ridged(x / (R * .9) + X, z / (R * .9), 4), c = 1 - Math.abs(n2(x / 17 + Z, z / 17)) * 2.4, up = H * (.30 + 1.05 * w) * (1 - .55 * smooth(R * .2, R, l)) + H * .16 * c + 2.6 * n2(x / 6.5, z / 6.5) + 1.1 * n2(x / 2.6, z / 2.6); h = Math.max(h, lerp(h, up, smooth(R * 1.7, R * .72, l + 14 * n2(x / 19 + 4, z / 19)) ** .6)); } }
  /* the Gap: a channel somebody cleared, or the tide did */ if (h > -17 && x > -40 && x < 220 && z < 20 && z > -760) { const l = segD(GAP, x, z) + 7 * n2(x / 31, z / 31); h = Math.min(h, lerp(-17.5 + 1.6 * n2(x / 19, z / 19), Math.max(h, -17), smooth(19, 40, l))); }
  /* where the platform's legs stand the rock is level */ const p = Math.hypot(x, z); if (p < 60) h = lerp(h, -21, smooth(60, 34, p)); return h;
}
/** how much of the open swell gets to a place: 1 the open sea. The same few lines stand in the shader (SWAY) */
export function sway(x: number, z: number) {
  const dx = x - REEF.x, dz = z - REEF.z, d = Math.hypot(dx, dz), a = Math.atan2(dx, -dz), lee = smooth(2.5, 1.2, Math.abs(ang(a, .35))) * smooth(170, 330, d) + smooth(300, 200, d) - smooth(170, 330, d) * smooth(300, 200, d) * smooth(2.5, 1.2, Math.abs(ang(a, .35)));
  const bay = lerp(1, .16, smooth(430, 235, d) * clamp(.55 + .45 * lee)), stormy = smooth(1500, 3300, Math.hypot(x + 2600, z - 700)) , D = Math.hypot(x - DOOR.x, z - DOOR.z), still = lerp(.12, 1, smooth(500, 1500, D)); return bay * still * (1 + .75 * (1 - stormy));
}
export const SWAY = `float sm(float a,float b,float x){float t=clamp((x-a)/(b-a),0.,1.);return t*t*(3.-2.*t);}float sway(vec2 p){vec2 q=p-vec2(${REEF.x}.,${REEF.z}.);float d=length(q),a=atan(q.x,-q.y)-.35;a=abs(atan(sin(a),cos(a)));float A=1.-sm(1.2,2.5,a),B=sm(170.,330.,d),C=1.-sm(200.,300.,d),lee=A*B+C-A*B*C;float bay=mix(1.,.16,(1.-sm(235.,430.,d))*clamp(.55+.45*lee,0.,1.));float st=sm(1500.,3300.,length(p-vec2(-2600.,700.))),D=length(p-vec2(${DOOR.x}.,${DOOR.z}.)),still=mix(.12,1.,sm(500.,1500.,D));return bay*still*(1.+.75*(1.-st));}`;
/** the held cloud round the haven: how it stands under the feet. It is even near the deck and heaped farther out, and ends where the last post stands */
export const HELD_R = 176;
/** what else the posts hold: the Feather Islands in the east, the bank of the Luminous Stream in the west, Rose Horizon in the south. x, z from the haven, radius, how high they are heaped */
export const ISLES: [number, number, number, number][] = [[0, 0, HELD_R - 8, 0], [262, -66, 56, 4.6], [356, 12, 47, 7.4], [290, 104, 41, 3.2], [404, -88, 34, 10.5], [-292, 46, 47, 1.2], [-24, 268, 45, 5.2]];
/** backs of cloud one can walk along between them: from, to, half width */
export const RIDGES: [number, number, number, number, number][] = [[140, -52, 218, -66, 9.5], [300, -34, 330, -10, 8.5], [338, 50, 312, 80, 8], [378, -26, 394, -60, 7.5], [-140, 20, -256, 42, 9.5], [-14, 150, -22, 234, 9.5]];
/** how far inside the field a place is: negative within, metres */
export function edge(x: number, z: number) { let d = 1e9; for (const [X, Z, r] of ISLES) d = Math.min(d, Math.hypot(x - X, z - Z) - r); for (const [a, b, c, e, w] of RIDGES) { const u = c - a, v = e - b, t = clamp(((x - a) * u + (z - b) * v) / (u * u + v * v)); d = Math.min(d, Math.hypot(x - a - u * t, z - b - v * t) - w); } return d + 2.2 * n2(x / 15, z / 15) * smooth(60, 120, Math.hypot(x, z)); }
/** the islands are heaped up: how much, before the small unevenness */
export function rise(x: number, z: number) { let h = 0, s = 0; for (const [X, Z, r, H] of ISLES) { if (!H) continue; const q = smooth(r * 1.5, r * .25, Math.hypot(x - X, z - Z)); h += H * q * q; s += q; } return s > 1 ? h / s : h; }
/** the middle of the stream, and how near to it a place is: 1 in it */
export const streamX = (z: number) => -352 - 46 * Math.sin(z / 210) - 15 * Math.sin(z / 78 + 1);
export const stream = (x: number, z: number) => Math.exp(-Math.pow((x - streamX(z)) / 21, 2));
export function held(x: number, z: number) { const r = Math.hypot(x, z), k = smooth(26, 90, r); return -1.62 + .05 * n2(x / 3.7, z / 3.7) + k * (heads(x, z) - 1.2) + rise(x, z) - 26 * smooth(-4, 24, edge(x, z)); }
/** how near to the middle of the nearest of many round heads, s apart: 1 on its crown, 0 in the fold; k: how sharp the folds are */
const hs_ = (i: number, j: number, k: number) => { let h = Math.imul(i, 374761393) + Math.imul(j, 668265263) + Math.imul(k, 1274126177) | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
function dome(x: number, z: number, s: number, o: number, k: number) { x /= s; z /= s; const X = Math.floor(x), Z = Math.floor(z); let w = 0; for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) { const a = X + i + .1 + .8 * hs_(X + i, Z + j, o) - x, b = Z + j + .1 + .8 * hs_(X + i, Z + j, o + 7) - z; w += Math.exp(-k * Math.sqrt(a * a + b * b)); } const d = Math.max(0, -Math.log(w) / k) / .78; return Math.max(0, 1 - d * d); }
/** round heads that lean against each other, with folds between them: hills of them, and smaller ones upon those. This is what bears one's weight */
function heads(x: number, z: number) { const u = x + 5 * n2(x / 31, z / 31 + 9), v = z + 5 * n2(x / 31 + 5, z / 31); return 3.1 * dome(u, v, 37, 1, 7) * (.35 + .65 * smooth(-.35, .35, n2(x / 71, z / 71 + 2))) + 1.7 * dome(u, v, 13.5, 2, 9) + .95 * Math.sqrt(dome(u + 3, v, 6.6, 3, 12)); }
/** the face one sees: on what bears lie heads as big as a pillow, and the foot goes into them. Written to FACE: height, and how deep in a fold (1 on top) */
export const FACE = { h: 0, f: 0 };
export function face(x: number, z: number, H = held(x, z)) { const u = x + .5 * n2(x / 2.9, z / 2.9), v = z + .5 * n2(x / 2.9 + 7, z / 2.9), a = dome(u, v, 2.7, 4, 15), b = dome(u + a * .3, v, 1.06, 5, 13); FACE.h = H - .28 + .70 * Math.sqrt(a) * (.72 + .28 * b) + .15 * b * (.3 + .7 * a); FACE.f = Math.min(1, .66 * Math.sqrt(a) + .34 * b); return FACE.h; }
/** the whole floor, both sides: what divers and walkers stand on */
export const floor = (x: number, z: number) => z > OFF / 2 ? held(x, z - OFF) : bed(x, z);
