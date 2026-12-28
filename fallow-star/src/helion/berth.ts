/** The landing of SOLSTICE in AURELIA, worked out as numbers only: where she is, and how every joint of the machines stands, at each second of the timetable. Nothing here draws or listens, so that a test can walk through all of it and see that nothing touches anything it should not.
 *
 *  Angles are those of the city: the direction D(a) = (cos a, 0, -sin a), +Y is the axle and points outwards through the port.
 *  Time s runs from 0 (at rest in the open cage) to END (gangway at the hatch). Leaving runs it backwards. */
export type P3 = [number, number, number];
const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x)), sm = (a: number, b: number, x: number) => { const t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t); };
/** from rest to rest with no jolt at either end */ export const q5 = (t: number) => { t = cl(t); return t * t * t * (t * (6 * t - 15) + 10); };
const mixA = (a: number, b: number, k: number) => a + (b - a) * k, R_ = Math.PI / 180;
/** the berth: AUR-B07, in the second piece of the main band */ export const THB = 1.8 * R_, NB = 175, HB = 16, FLOOR_ = 4600;
/** how the ship lies inside: her middle, seen from the joint in the yokes, and the reach of the parts */
export const PIV = 17, YCAP = 4830, YDRUM = 4083, YOUT = 4350, BACK = 150, HOOPS = [-37.5, 46.5], ARCHY = [4752, 4680, 4608], ARMS = [0, 45, 135, 180, 225, 315], RAILX = 39.5, RAILD = 48, POD = 25.0;
/** her outline, radius in half metres every two metres of length from z -82 on: starboard and port, the high quarters, top, the low quarters, keel */
const PROF = ['0ELPTWZ[]^_____^][ZWTPLEDDuwxxxxwuG__^]`aabbbbbbbbbbbbbbbba^X__DDDDDuwxxxxwuHJJF???@@', '0045689<>?@AAAAABBBCCDDDDDuwxxxxwuGJJJJJJJJJJJJJJJJJJJJJJJJJJJJDDDDDuwxxxxwuHJJ????@@', '0045679;<=>?????@ABBCCDDDDuwxxxxwuGJJJS[_`_\\UJJJJJJJJJJJJJJJJJJDDDDDuwxxxxwuHJJF???@@', '67;>>AC0BDFFFFFDB@CBCCDDDDuwxxxxwuGJJJJJJJJJJJJJJJJJJJJJJJJJJKKHEDDDuwxxxxwuHJJ????@@', '46789:0==0@CDC@>?@ABCCDDDDuwxxxxwuGJX]_`_[NJJJJJJJJJJJJJJJJJJJJDD0DDuwxxxxwuHJJF???@@'].map(s => Float32Array.from(s, c => (c === '?' ? 73 : c.charCodeAt(0) - 48) / 2));
/** radius of the hull at z in the direction b of the ship (0 starboard, a quarter turn is up) */
export function hullR(z: number, b: number, w = 0) { let k = Math.round(b / (Math.PI / 4)) % 8; if (k < 0) k += 8; const c = PROF[[0, 1, 2, 1, 0, 3, 4, 3][k]]; let m = 0; const a = Math.floor((z - w + 82) / 2), e = Math.ceil((z + w + 82) / 2); for (let i = Math.max(0, a); i <= Math.min(c.length - 1, e); i++) m = Math.max(m, c[i]); return m; }
/* ------------------------------------------------------------------ timetable */
/** contact, jaws, pull; pace under the arches */ const V1 = 6.5, RAMP = 3, YF = 4552, TF = 27, FR = 41.5;
export const T = (() => { const pull = 5.5, wash = pull + RAMP + (YCAP - YF - V1 * RAMP / 2) / V1, drum = wash + TF, free = drum + 3.4, back0 = free + 4, back1 = back0 + 7, fall = back1 + 1.2, land = fall + FR, end = land + 8.5; return { contact: 3, jaw: 4.6, pull, /** the last arch lets go of the stern */ wash, drum, yoke: drum, free, back0, back1, fall, land, end }; })();
export const END = T.end;
/** from ten metres a second to rest in the drum: a curve of the fifth degree whose start keeps the pace she has */
const yF = (t: number) => { const D = YDRUM - YF, v = -V1 * TF, k = t; return YF + v * k + (10 * D - 6 * v) * k ** 3 + (-15 * D + 8 * v) * k ** 4 + (6 * D - 3 * v) * k ** 5; };
/** how far out on the axle the ship's middle is */
export function shipY(s: number) { if (s <= T.pull) return YCAP; const t = s - T.pull; if (t < RAMP) { const k = t / RAMP; return YCAP - V1 * RAMP * (k ** 3 - k ** 4 / 2); } if (s < T.wash) return YCAP - V1 * (t - RAMP / 2); return yF(cl((s - T.wash) / TF)); }
/** the moment she has come so far in (only while she moves along the axle) */
export function whenY(y: number) { let a = T.pull, b = T.drum; for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if (shipY(m) > y) a = m; else b = m; } return (a + b) / 2; }
export const SPIN0 = T.wash + .3, SPIN1 = whenY(4352); /** share of the city's turning that the cage has taken on */ export const spinK = (s: number) => q5((s - SPIN0) / (SPIN1 - SPIN0));
/* ------------------------------------------------------------------ the Long Descent: polar about the middle of the sphere, l = 0 on the axle */
export const R0 = 4100, R1 = Math.hypot(FLOOR_ - HB, NB + PIV), L1 = Math.atan2(FLOOR_ - HB, NB + PIV), LF = 86 * R_;
export const rho = (l: number) => R0 + (R1 - R0) * q5(l / LF);
/** r is outwards from the axle, y along it; tr ty the way it goes; the rail lies on the side (dr, dy) */
export function path(l: number) { const e = 1e-4, a = rho(l - e), b = rho(l + e), r = rho(l), ra = a * Math.sin(l - e), rb = b * Math.sin(l + e), ya = a * Math.cos(l - e), yb = b * Math.cos(l + e), n = Math.hypot(rb - ra, yb - ya), tr = (rb - ra) / n, ty = (yb - ya) / n; return { r: r * Math.sin(l), y: r * Math.cos(l), tr, ty, dr: -ty, dy: tr }; }
/** the angle on the path at the time s, and the little she sinks into the cradles at the end */
export const fallK = (s: number) => q5((s - T.fall) / FR), lam = (s: number) => L1 * fallK(s), sink = (s: number) => .32 * (1 - sm(T.land + 4.2, T.land + 5.8, s));
/** where the ship's middle is, in the axes of the turning city, the berth's meridian ahead: r outwards, y along the axle. Before the drum that is on the axle itself */
export function ship(s: number) { if (s <= T.fall) return { r: 0, y: shipY(s) }; const p = path(lam(s)); return { r: p.r - sink(s) * sm(0, .3, fallK(s)), y: p.y - PIV }; }
/* ------------------------------------------------------------------ the cage and its arms */
export const cageY = (s: number) => shipY(s) + BACK * q5((s - T.back0) / (T.back1 - T.back0)), carriageY = (s: number) => Math.max(YOUT, shipY(s));
export const CU = 22, CF = 19, CG = 3.85, SH = 46, HULL = 9.8;
/** two bars from (x0,y0) that end in (x1,y1); side: on which side the elbow stands out. Gives both angles */
export function ik(x0: number, y0: number, x1: number, y1: number, A: number, B: number, side: number): [number, number] { const dx = x1 - x0, dy = y1 - y0, d = cl(Math.hypot(dx, dy), Math.abs(A - B) + 1e-3, A + B - 1e-3), a = Math.atan2(dy, dx), c = Math.acos(cl((A * A + d * d - B * B) / (2 * A * d), -1, 1)); const t1 = a + side * c, ex = x0 + A * Math.cos(t1), ey = y0 + A * Math.sin(t1); return [t1, Math.atan2(y0 + d * Math.sin(a) - ey, x0 + d * Math.cos(a) - ex)]; }
const FOLD: [number, number, number] = [103.9 * R_, (180 + 87.3) * R_, 268 * R_];
/** 0 folded inside the hoop so that the rings can pass, 1 stretched out over the hull, 2 on it */
export function capA(s: number) { const on = 1 + q5(s / T.contact), off = 2 - q5((s - T.free) / 1.2); if (s <= 0) return q5((s + 5.5) / 5.5); return s < T.free ? on : off - q5((s - T.free - .8) / (T.back0 + .6 - T.free - .8)); }
/** the jaws at the ends of the arms: 0 open, 1 round the hull */ export const jawK = (s: number) => s < T.drum ? sm(T.contact - .1, T.jaw, s) : 1 - sm(T.free - .9, T.free, s);
/** the three angles of the arm on the positive side of the cage, about the axle; the other one is the same half a turn on */
export function armAt(a: number): { t: [number, number, number]; w: P3 } {
  const rd = ik(SH, 0, 24, 0, CU, CF, -1); let t: [number, number, number]; if (a >= 1) { const w = 24 + (HULL + CG - 24) * (a - 1), q = ik(SH, 0, w, 0, CU, CF, -1); t = [q[0], q[1], Math.PI]; } else t = [mixA(FOLD[0], up(rd[0]), a), mixA(FOLD[1], up(rd[1]), a), mixA(FOLD[2], Math.PI, a)];
  return { t, w: [SH + CU * Math.cos(t[0]) + CF * Math.cos(t[1]), CU * Math.sin(t[0]) + CF * Math.sin(t[1]), 0] };
}
const up = (a: number) => a < 0 ? a + 2 * Math.PI : a;
/* ------------------------------------------------------------------ the washing booms: six to each arch, each in a plane with the axle. No elbow: a housing on a swivel, three lengths that slide out of it, and a head that turns. An elbow would swing into the hoops of the cage */
export const WN = 3, WFOLD = 65, WM = 66, WOFF = 6.5;
const DT = .2, N = Math.ceil(T.drum / DT) + 1; const tab = new Map<string, Float32Array>();
/** how far from the axle the wrist of arm j on arch i has to stay at the time s; q: the cage's quarter, so that a table can be kept for each. Whatever comes by is known, so each boom is out of the way in time and comes back in without haste */
export function wristR(i: number, j: number, q: number, s: number) {
  q = ((q % 4) + 4) % 4; const key = i + '.' + j + '.' + q; let W = tab.get(key); if (!W) {
    const need = new Float32Array(N), b = ARMS[j] * R_ - q * Math.PI / 2 - Math.PI / 2; for (let n = 0; n < N; n++) { const s = n * DT, y = shipY(s), z = ARCHY[i] + WOFF - y; let w = WFOLD; if (z > -83 && z < 88 && s < SPIN0 && s > T.jaw + 2) { w = Math.max(20, hullR(z, b, 6) + 3.8) + WN; for (const h of HOOPS) if (Math.abs(z - h) < 8) w = WFOLD; } need[n] = w; }
    const F = Math.round(1.7 / DT), mx = new Float32Array(N), at = (n: number) => Math.min(N - 1, Math.max(0, n)); for (let n = 0; n < N; n++) { let m = 0; for (let k = -F; k <= F; k++) m = Math.max(m, need[at(n + k)]); mx[n] = m; } W = new Float32Array(N); let ws = 0; const g = Array.from({ length: 2 * F + 1 }, (_, k) => { const t = (k - F) / (F + .5), v = (1 - t * t) ** 2; ws += v; return v; }); for (let n = 0; n < N; n++) { let v = 0; for (let k = -F; k <= F; k++) v += g[k + F] * mx[at(n + k)]; W[n] = v / ws; } tab.set(key, W);
  } const x = cl(s / DT, 0, N - 1.001), n = Math.floor(x); return W[n] + (W[n + 1] - W[n]) * (x - n);
}
/** e: how far the boom is out; tilt: its swivel, positive outwards along the axle; W: the wrist's distance from the axle, dw its place along it */
export function washAt(i: number, j: number, q: number, s: number) { const W = wristR(i, j, q, s), k = cl((WFOLD - W) / 20), z = ARCHY[i] + WOFF - shipY(s), dw = k * 2.4 * Math.sin(s * .8 + j * 1.7 + i), d = WM - W, L = Math.hypot(d, dw); return { e: L - 1, tilt: Math.atan2(dw, d), W, dw, /** share of being at work */ on: k > .55 && z > -84 && z < 89 ? cl((k - .55) / .2) : 0, z }; }
/* ------------------------------------------------------------------ the gondola */
/** the hub is drawn out of its bearing, 0 to 1; the jaws swing from flat against the arm to the side pods */
export const hubK = (s: number) => q5((s - T.drum - .1) / 1.3), biteK = (s: number) => q5((s - T.drum - .7) / 2.4), HUBX = 1.3, HINGE: [number, number] = [-2.6, 5], JAWL = 11.3, PADT = .96;
export const jawA = (s: number) => { const dx = (RAILX - POD - PADT + HINGE[0]); return Math.PI / 2 + Math.asin(cl(dx / JAWL, -1, 1)) * biteK(s); };
/** the lengths of rail that close the gate behind the cage: 1 laid, 0 standing up */ export const flapK = (s: number) => q5((s - T.back1 + 1.3) / 2.3);
/* ------------------------------------------------------------------ the berth */
/** cradles 0..1, their heads 0..1, supply boom 0..1, gangway 0..1 */
export const cradleK = (s: number) => q5((s - T.land + 1.2) / 5.2), headK = (s: number) => q5((s - T.land - 1.6) / 2.6), umbK = (s: number) => q5((s - T.land - 3.4) / 3.6), gangK = (s: number) => q5((s - T.land - 4) / 3.8);
/** heights of the three lengths that slide out of the foot in the pit, and the angle of the heads. Hinge at HX; a cushion's middle lies 4.3 along and 1.32 up from it and has to press square on a circle of 9.86 round the ship's middle */
const HX = 5.2, HZ = 16.4, HC = [4.3, 1.32], RC = 9.86; export const PIT = -47.5, CANG = (() => { let a = .3, b = 1.4; for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if (HX + HC[0] * Math.cos(m) > (RC + HC[1]) * Math.sin(m)) a = m; else b = m; } return a; })(), CTOP = HB - HC[0] * Math.sin(CANG) - (RC + HC[1]) * Math.cos(CANG) - HZ;
export const cradle = (s: number) => { const k = cradleK(s), a = PIT - 1.4, d = (CTOP - (a + 1.7 + 2.9)) / 3; return { z: [a + d * k, a + 1.7 + 2 * d * k, a + 4.6 + 3 * d * k], a: headK(s) * CANG }; };
