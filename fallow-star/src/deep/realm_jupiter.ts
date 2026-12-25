import { Realm, clamp, hash, lerp, n3, smooth, type Col, type Feature } from './field';
/** The air of Jupiter, folded: one metre here stands for about fifteen there. No floor, no walls, nothing to stand on.
 *  What there is instead: weather, and somebody's washing. */
export const HALF = 4600, TOP = -40, BOT = -5400;
export type P3 = [number, number, number];
/** the way to the sun, low in the south-west: a good drying light */
export const SUN: P3 = [-.60, .56, .57];
/** the forked poles that hold the line up: foot far below, fork at y */
export const PROPS: P3[] = [[-2500, -640, 330], [-1650, -560, 40], [-760, -520, 60], [130, -500, -40], [1010, -540, 90], [1850, -610, -120], [2560, -760, -60]];
/** the line between two poles hangs in a curve */
export const SAG = 150;
export const lineAt = (s: number): P3 => { const n = PROPS.length - 1, u = clamp(s, 0, n - 1e-6), i = Math.floor(u), t = u - i, a = PROPS[i], b = PROPS[i + 1]; return [lerp(a[0], b[0], t), lerp(a[1], b[1], t) - SAG * 4 * t * (1 - t), lerp(a[2], b[2], t)]; };
/** nearest place on the line, as poles and a fraction */
export const lineNear = (x: number) => { for (let i = 0; i < PROPS.length - 1; i++) if (x < PROPS[i + 1][0] || i === PROPS.length - 2) return i + clamp((x - PROPS[i][0]) / (PROPS[i + 1][0] - PROPS[i][0])); return 0; };
export const STATION: P3 = [-1240, -1010, 470], MANGLE = { x: 3060, y: -1480, z: -80, r: 122, gap: 46, half: 420 }, COPPER = { x: -380, y: -4640, z: 1500, r: 330 }, COLONY: P3 = [-2300, -900, -2300], BASKET: P3 = [640, -2350, 1250], WRECK: P3 = [1500, -2560, -1750], IRON = { y: -2905, x0: -2600, x1: 2300, z: -520 }, AIRER: P3 = [-2900, -2150, 1900];
/** the middle of the room in the steam */
export const NOBODY: P3 = [-380, -3890, 1500];
/** bar, kelvin: what the instruments say at a height */
export const bar = (y: number) => .62 * Math.exp(-y / 1450), kelvin = (y: number) => 165 * Math.pow(bar(y), .31);
const ell = (x: number, y: number, z: number, c: P3, rx: number, ry: number, rz = rx) => 1 - Math.sqrt(((x - c[0]) / rx) ** 2 + ((y - c[1]) / ry) ** 2 + ((z - c[2]) / rz) ** 2);
const f2 = (x: number, z: number, k: number) => n3(x, k, z) * .6 + n3(x * 2.1 + 9, k + 3, z * 2.1) * .28 + n3(x * 4.3, k + 7, z * 4.3 + 5) * .14;
/** how much cloud wants to be here, 0..1, and which colour it takes: 0 white, .33 cream, .66 rust, 1 slate and violet */
export function weather(x: number, y: number, z: number, o: { c: number; t: number }) {
  let c = 0, t = .1; const put = (v: number, tint: number) => { if (v > c) { t = tint; c = v; } };
  /* thin high ice, combed out by the wind */ if (y > -520) { const w = smooth(-470, -330, y) * smooth(-60, -190, y); if (w > 0) put(w * (.10 + .52 * f2(x / 2300, z / 420, 2.2)), .06); }
  /* fair-weather heaps: flat below, round above, none of them in the way of the line */
  if (y > -1720 && y < -640) { const G = 760, X = Math.floor(x / G), Z = Math.floor(z / G); for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) { const i = X + a, k = Z + b, h = hash(i, k, 5); if (h > .62) continue; const cx = (i + .2 + .6 * hash(i, k, 6)) * G, cz = (k + .2 + .6 * hash(i, k, 7)) * G, r = 150 + 270 * hash(i, k, 8), H = 120 + 330 * hash(i, k, 9) ** 1.5, by = -1560 + 330 * hash(i, k, 10); const l = lineAt(lineNear(cx)); if (Math.abs(cz - l[2]) < 330 + r * .8 && by + H > -1360) continue; if (Math.hypot(cx - STATION[0], cz - STATION[2]) < 520 + r) continue; const dy = y - by, e = Math.sqrt(((x - cx) ** 2 + (z - cz) ** 2) / (r * r) + (dy > 0 ? dy / H : dy / 46) ** 2); put(1.12 - e * .86, .05 + .1 * hash(i, k, 11)); } }
  /* the towers of the Hem and the canyons between them */
  if (y < -900 && y > -3010) { const q = f2(x / 1500 + 3.1, z / 1500 - 1.7, 11.3), wall = smooth(-.10, .30, q), top = -2020 + 1080 * smooth(.02, .62, q) ** 1.4 + 90 * n3(x / 330, 4.4, z / 330); const e = (top - y) / 230; let v = clamp(e, -1, 1.1) * wall + (wall - .82) * .5; v -= .35 * smooth(-2350, -2900, y) * smooth(.5, -.2, q); /* swept-out rooms where something hangs or lies */ v -= Math.max(0, ell(x, y, z, BASKET, 460, 420)) * 2.6 + Math.max(0, ell(x, y, z, WRECK, 420, 330)) * 2.6 + Math.max(0, ell(x, y, z, AIRER, 560, 420)) * 2.6; if (y > -1500) v -= Math.max(0, 1 - Math.abs(z - lineAt(lineNear(x))[2]) / 420) * 1.4 + Math.max(0, ell(x, y, z, [STATION[0], STATION[1] - 150, STATION[2]], 620, 560)) * 2; put(v, .42 + .24 * smooth(-1500, -2600, y) + .12 * n3(x / 700, y / 300, z / 700)); }
  /* the deck that has been pressed flat, with creases in it and holes scorched through */
  if (y < -2860 && y > -3260) { const hole = Math.max(0, 1 - Math.hypot(x + 900, z - 900) / 520, 1 - Math.hypot(x - 1500, z + 900) / 430, 1 - Math.hypot(x + 2700, z + 1300) / 480, 1 - Math.hypot(x - COPPER.x, z - COPPER.z) / 700), crease = Math.abs(n3(x / 2600, 8.8, z / 130)), sw = Math.abs(z - IRON.z) < 260 ? 1 : 0; const fl = -2950 - (sw ? 6 : 34 * n3(x / 260, 2, z / 260)); put(clamp((fl - y) / 60, -1, 1) * smooth(-3230, -3090, y) * 1.05 - hole * 2.4 - (1 - smooth(0, .06, crease)) * .55 * (1 - sw), .80); }
  /* rain that never arrives */ if (y < -3180 && y > -3900) put(smooth(-3860, -3300, y) * (n3(x / 330, y / 2600, z / 330) * 1.5 - .16) * .62, .74);
  /* steam off the Copper */ if (y < -2700) { const cx = COPPER.x + 130 * Math.sin(y / 420), cz = COPPER.z + 110 * Math.cos(y / 510), r = Math.hypot(x - cx, z - cz), R = lerp(230, 640, smooth(-4600, -3000, y)), e = r / R; /* she has a room to herself in it, and a way in from the south */ const ny = y - NOBODY[1], nr = Math.hypot((x - cx) / 330, ny / 270, (z - cz) / 330), lane = z > cz ? Math.max(Math.abs(x - cx) / 150, Math.abs(ny + 20) / 210) : 9; put((1.02 - Math.abs(e - .78) * 2.3) * smooth(-4640, -4480, y) * smooth(-2760, -3040, y) * .92 - Math.max(0, 1.12 - nr) * 3 - Math.max(0, 1 - lane) * 2.2, .52); if (y < -4560) { /* a room round the fire, with a floor of cloud that it shines on */ const q = Math.hypot(x - COPPER.x, z - COPPER.z) + 90 * n3(x / 210, y / 240, z / 210), room = clamp(2.6 * (1.16 - q / 640)) * (1 - .92 * smooth(-5190, -5320, y + 40 * n3(x / 160, 3, z / 160))); put(smooth(-4600, -4980, y) * (.66 + .5 * n3(x / 420, y / 260, z / 420)) - room * 1.7, .66); } }
  /* the storm that turns the rollers */
  if (x > 900 && y > -3400 && y < -200) { const M = MANGLE, cx = M.x + 900, dx = x - cx, dz = z - M.z, a = Math.atan2(dz, dx), up = smooth(-3300, -500, y), wob = 150 * n3(x / 620, y / 900, z / 620) + 60 * n3(x / 210, y / 260, z / 210), r = Math.hypot(dx, dz) + wob; /* narrow where it stands, terraced as it turns, and an anvil on top blown out to one side */ const an = smooth(-900, -520, y), R = lerp(620, 1080, up) + 700 * an + 85 * Math.sin(y / 74 + a * 2 + r / 260) * (1 - an); const rr = an > 0 ? Math.hypot(dx + 420 * an, dz * 1.15) + wob * 1.4 : r; let v = clamp((R - rr) / 260, -1, 1.1) * smooth(-3350, -2950, y) * smooth(-255 - 60 * n3(x / 420, 3, z / 420), -400, y); v = Math.max(v, .62 * smooth(R + 620, R + 200, r) * smooth(.35, .95, Math.cos(a * 2 + r / 300 + y / 700)) * (1 - an) * smooth(-2300, -1900, y)); /* the slot the rollers stand in, open to the west */ const s = Math.max(0, 1 - Math.max(Math.abs(y - M.y) / 430, Math.abs(z - M.z) / 760, x < M.x ? 0 : (x - M.x) / 330)); v -= s * 3.2; if (x < M.x + 60) v -= smooth(M.x + 60, M.x - 500, x) * 1.6 * smooth(900, 560, Math.abs(z - M.z)) * smooth(620, 380, Math.abs(y - M.y)); /* what is being fed in from behind */ if (x > M.x + 30 && Math.abs(z - M.z) < M.half * 1.05) { const h = lerp(20, 320, smooth(M.x + 30, M.x + 520, x)); v = Math.max(v, 1.1 - Math.abs(y - M.y) / h * .9); } put(v, .90 + .1 * an); }
  /* the colony keeps its own air clean */ c -= Math.max(0, ell(x, y, z, COLONY, 1250, 420)) * 2; o.c = clamp(c); o.t = clamp(t); return o;
}
/** the whole sky as a block of numbers: how much cloud, how much sun gets there, how much sky, which colour */
export function bakeSky(nx: number, ny: number, nz: number): Uint8Array<ArrayBuffer> {
  const D = new Uint8Array(nx * ny * nz * 4), o = { c: 0, t: 0 }, dx = 2 * HALF / nx, dy = (TOP - BOT) / ny, dz = 2 * HALF / nz, I = (i: number, j: number, k: number) => (((k + nz) % nz) * ny + j) * nx + ((i + nx) % nx);
  for (let k = 0; k < nz; k++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const x = -HALF + (i + .5) * dx, z = -HALF + (k + .5) * dz; weather(x, BOT + (j + .5) * dy, z, o); const q = I(i, j, k) * 4; D[q] = o.c * 255; D[q + 3] = o.t * 255; }
  /* light walks down through the layers: along the sun's way, and straight from above, spreading */
  const l = Math.hypot(...SUN), sx = SUN[0] / l, sy = SUN[1] / l, sz = SUN[2] / l, ox = sx / sy * dy / dx, oz = sz / sy * dy / dz, ds = dy / sy, S = new Float32Array(nx * nz), S2 = new Float32Array(nx * nz), A = new Float32Array(nx * nz), A2 = new Float32Array(nx * nz); S.fill(1); A.fill(1); const w = (i: number, n: number) => ((i % n) + n) % n;
  for (let j = ny - 1; j >= 0; j--) {
    const tau = (i: number, k: number) => { const c = D[I(i, j, k) * 4] / 255; return smooth(.22, .80, c); };
    for (let k = 0; k < nz; k++) for (let i = 0; i < nx; i++) { const u = i + ox, v = k + oz, a = Math.floor(u), b = Math.floor(v), f = u - a, g = v - b, p = w(a, nx), p1 = w(a + 1, nx), q = w(b, nz), q1 = w(b + 1, nz), s = (S[q * nx + p] * (1 - f) + S[q * nx + p1] * f) * (1 - g) + (S[q1 * nx + p] * (1 - f) + S[q1 * nx + p1] * f) * g; const m = q; void m; const t = tau(i, k); S2[k * nx + i] = Math.max(.0, s * Math.exp(-t * ds * .0125) + (1 - s) * .012); let e = 0; for (let a1 = -2; a1 < 3; a1++) for (let b1 = -2; b1 < 3; b1++) e += A[w(k + b1, nz) * nx + w(i + a1, nx)]; A2[k * nx + i] = e / 25 * Math.exp(-t * dy * .0062) * .985 + .015; }
    for (let k = 0; k < nz; k++) for (let i = 0; i < nx; i++) { const q = I(i, j, k) * 4, n = k * nx + i; D[q + 1] = Math.sqrt(clamp(S2[n])) * 255; D[q + 2] = Math.sqrt(clamp(A2[n])) * 255; } S.set(S2); A.set(A2);
  } return D;
}
export class JupiterRealm extends Realm {
  id = 'jupiter'; /** nothing to walk on, nothing to bump into but what has been hung up */ empty = true; sky: { d: Uint8Array; n: P3 } | null = null;
  constructor() {
    super(); this.half = HALF; this.top = TOP; this.bottom = BOT; this.zones = [
      { name: 'The Smock', note: 'Thin ice, high wind, and more light than you will see again today', flora: {} }, { name: 'The Washing Line', note: 'Somebody has pegs the size of trawlers. The knots are very good', flora: {} }, { name: 'The Hem', note: 'Brown weather in towers. Things get dropped down here', flora: {} }, { name: 'The Pressed Deck', note: 'Forty miles of cloud, ironed. It is still warm', flora: {} }, { name: 'The Undersides', note: 'Rain that turns back halfway. Nothing up there knows about down here', flora: {} }, { name: 'The Copper', note: 'It has come to the boil', flora: {} }, { name: 'The Mangle', note: 'Mind your fingers', flora: {} }, { name: 'The Floating Colony', note: 'Four thousand of them, holding very nearly still', flora: {} }];
    this.nodes = [{ id: 'line', p: [...lineAt(1.5)] as P3, r: 150, name: 'The Washing Line', zone: 1 }, { id: 'mangle', p: [MANGLE.x, MANGLE.y, MANGLE.z], r: 320, name: 'The Mangle', zone: 6 }, { id: 'copper', p: [COPPER.x, COPPER.y, COPPER.z], r: 420, name: 'The Copper', zone: 5 }, { id: 'colony', p: COLONY, r: 700, name: 'The Floating Colony', zone: 7 }, { id: 'basket', p: BASKET, r: 200, name: 'The Peg Basket', zone: 2 }, { id: 'wreck', p: WRECK, r: 160, name: 'PIPIT', zone: 2 }, { id: 'airer', p: AIRER, r: 260, name: 'The Airer', zone: 2 }];
    this.marks = [];
  }
  col(_x: number, _z: number, c: Col) { c.h = 1e4; c.a = 0; c.s = 0; } base() { return 1e3; } mat() { } grow() { return null; }
  at(_x: number, _y: number, _z: number, _c: Col, _L: Feature[]) { return 1e3; }
  d() { return 1e3; } grad(_x: number, _y: number, _z: number, o: { x: number; y: number; z: number }) { o.x = 0; o.y = 1; o.z = 0; return 1e3; } ray() { return -1; } floor() { return null; }
  /** how much cloud there is here, 0..1 */
  cloud(x: number, y: number, z: number) { const S = this.sky; if (!S) return 0; const [nx, ny, nz] = S.n, w = (i: number, n: number) => ((i % n) + n) % n, i = w(Math.floor((x + HALF) / (2 * HALF) * nx), nx), j = clamp(Math.floor((y - BOT) / (TOP - BOT) * ny), 0, ny - 1), k = w(Math.floor((z + HALF) / (2 * HALF) * nz), nz); return smooth(.3, .75, S.d[((k * ny + j) * nx + i) * 4] / 255); }
  zoneAt(x: number, y: number, z: number) { if (Math.hypot(x - MANGLE.x - 300, z - MANGLE.z) < 1250 && y > -3000 && y < -400) return 6; if (Math.hypot(x - COLONY[0], z - COLONY[2]) < 1100 && Math.abs(y - COLONY[1]) < 420) return 7; return y > -420 ? 0 : y > -1620 ? 1 : y > -2840 ? 2 : y > -3240 ? 3 : y > -4180 ? 4 : 5; }
}
