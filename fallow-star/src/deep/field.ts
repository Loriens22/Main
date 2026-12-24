/** Noise and signed-distance pieces. No three.js here: the same code runs in the workers that build the rock and in the game that bumps into it.
 *  Convention: a positive value is open (water, air), a negative one is rock, roughly in metres. */
export const clamp = (x: number, a = 0, b = 1) => x < a ? a : x > b ? b : x;
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const smooth = (a: number, b: number, x: number) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const P = new Uint8Array(512), GX = new Float32Array(256), GY = new Float32Array(256), GZ = new Float32Array(256);
{ let s = 1337; const r = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; const a = Array.from({ length: 256 }, (_, i) => i); for (let i = 255; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } for (let i = 0; i < 512; i++) P[i] = a[i & 255]; for (let i = 0; i < 256; i++) { const u = r() * 2 - 1, t = r() * 6.2831853, q = Math.sqrt(1 - u * u); GX[i] = q * Math.cos(t); GY[i] = u; GZ[i] = q * Math.sin(t); } }
/** a fixed number from 0 to 1 for a lattice point */
export const hash = (x: number, y: number, z = 0, w = 0) => { let h = Math.imul(x | 0, 374761393) ^ Math.imul(y | 0, 668265263) ^ Math.imul(z | 0, 2147483647 - 94906249) ^ Math.imul(w | 0, 1274126177); h = Math.imul(h ^ (h >>> 13), 1274126177); h = Math.imul(h ^ (h >>> 15), 2246822519); return ((h ^ (h >>> 14)) >>> 0) / 4294967296; };
/** gradient noise, about -1 to 1 */
export function n3(x: number, y: number, z: number) {
  const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z), a = x - X, b = y - Y, c = z - Z, xi = X & 255, yi = Y & 255, zi = Z & 255, u = a * a * a * (a * (a * 6 - 15) + 10), v = b * b * b * (b * (b * 6 - 15) + 10), w = c * c * c * (c * (c * 6 - 15) + 10);
  const A = P[xi] + yi, B = P[(xi + 1) & 255] + yi, i0 = P[P[A] + zi], i1 = P[P[B] + zi], i2 = P[P[A + 1] + zi], i3 = P[P[B + 1] + zi], i4 = P[P[A] + zi + 1], i5 = P[P[B] + zi + 1], i6 = P[P[A + 1] + zi + 1], i7 = P[P[B + 1] + zi + 1], a1 = a - 1, b1 = b - 1, c1 = c - 1;
  const x0 = GX[i0] * a + GY[i0] * b + GZ[i0] * c, x1 = GX[i1] * a1 + GY[i1] * b + GZ[i1] * c, x2 = GX[i2] * a + GY[i2] * b1 + GZ[i2] * c, x3 = GX[i3] * a1 + GY[i3] * b1 + GZ[i3] * c, x4 = GX[i4] * a + GY[i4] * b + GZ[i4] * c1, x5 = GX[i5] * a1 + GY[i5] * b + GZ[i5] * c1, x6 = GX[i6] * a + GY[i6] * b1 + GZ[i6] * c1, x7 = GX[i7] * a1 + GY[i7] * b1 + GZ[i7] * c1;
  const p = x0 + (x1 - x0) * u, q = x2 + (x3 - x2) * u, r = x4 + (x5 - x4) * u, s = x6 + (x7 - x6) * u, m = p + (q - p) * v, n = r + (s - r) * v; return (m + (n - m) * w) * 1.55;
}
export const n2 = (x: number, z: number) => n3(x, 17.31, z);
export function fbm2(x: number, z: number, o = 4) { let s = 0, a = .5; for (let i = 0; i < o; i++) { s += a * n3(x, 3.7 + i * 11.3, z); const t = x * 1.6 + z * 1.2; z = -x * 1.2 + z * 1.6; x = t; a *= .5; } return s; }
export function fbm3(x: number, y: number, z: number, o = 3) { let s = 0, a = .5; for (let i = 0; i < o; i++) { s += a * n3(x, y, z); x = x * 2.03 + 19.1; y = y * 2.03 + 7.7; z = z * 2.03 + 3.3; a *= .5; } return s; }
export function ridge2(x: number, z: number, o = 4) { let s = 0, a = .55, p = 1; for (let i = 0; i < o; i++) { const v = 1 - Math.abs(n3(x, 5.1 + i * 7.9, z)) * 1.6, q = v > 0 ? v * v : 0; s += a * q * p; p = q; const t = x * 1.6 + z * 1.2; z = -x * 1.2 + z * 1.6; x = t; a *= .5; } return s; }
/** cells: distance to the nearest edge between two cells, and the nearest cell's number */
const CE = { e: 0, id: 0, cx: 0, cz: 0, d: 0 };
export function cells(x: number, z: number, j = .8) { const X = Math.floor(x), Z = Math.floor(z); let b = 9, bx = 0, bz = 0, ix = 0, iz = 0; for (let a = -1; a < 2; a++) for (let c = -1; c < 2; c++) { const u = a + X + .5 + (hash(X + a, Z + c, 1) - .5) * j - x, v = c + Z + .5 + (hash(X + a, Z + c, 2) - .5) * j - z, d = u * u + v * v; if (d < b) { b = d; bx = u; bz = v; ix = X + a; iz = Z + c; } } let e = 9; for (let a = -2; a < 3; a++) for (let c = -2; c < 3; c++) { const I = ix + a, K = iz + c; if (!a && !c) continue; const u = I + .5 + (hash(I, K, 1) - .5) * j - x, v = K + .5 + (hash(I, K, 2) - .5) * j - z, du = u - bx, dv = v - bz, l = Math.hypot(du, dv); if (l < 1e-6) continue; const q = ((bx + u) * du + (bz + v) * dv) * .5 / l; if (q < e) e = q; } CE.e = e; CE.id = hash(ix, iz, 3); CE.cx = bx + x; CE.cz = bz + z; CE.d = Math.sqrt(b); return CE; }
/** rounded joins */
export const smin = (a: number, b: number, k: number) => { const h = k - Math.abs(a - b); return h > 0 ? Math.min(a, b) - h * h * .25 / k : Math.min(a, b); };
export const smax = (a: number, b: number, k: number) => { const h = k - Math.abs(a - b); return h > 0 ? Math.max(a, b) + h * h * .25 / k : Math.max(a, b); };
export type F3 = (x: number, y: number, z: number) => number;
/** one thing in the ground: hollowed out of it, or added to it. Later ones act on the result of earlier ones */
export interface Feature { box: [number, number, number, number, number, number]; add: boolean; k: number; f: F3; tag?: string; }
export interface Col { h: number; a: number; s: number; w: Float32Array; }
export interface Node3 { id: string; p: [number, number, number]; r: number; /** half sizes of a hall; a plain round chamber without it */ e?: [number, number, number]; name?: string; zone?: number; /** share of the height below which the floor is levelled, 0 to 1 */ floor?: number; rough?: number; /** its shape is drawn by hand elsewhere */ own?: boolean; /** a doorway: the height of its sill */ sill?: number; }
export interface Link { a: string; b: string; r: number; r2?: number; via?: [number, number, number][]; floor?: number; rough?: number; }
/** a hall: an egg with rough walls and, if wanted, a level floor */
export function hall(n: Node3): Feature {
  const [X, Y, Z] = n.p, [ex, ey, ez] = n.e || [n.r, n.r, n.r], m = Math.min(ex, ey, ez), fl = n.floor ? Y - ey * (1 - n.floor) : -1e9, g = n.rough ?? 1, A = Math.min(m * .22, 9) * g;
  return { box: [X - ex - A, Y - ey - A, Z - ez - A, X + ex + A, Y + ey + A, Z + ez + A], add: false, k: Math.min(9, m * .3), tag: n.id, f: (x, y, z) => { const a = (x - X) / ex, b = (y - Y) / ey, c = (z - Z) / ez, l = Math.sqrt(a * a + b * b + c * c); let d = (1 - l) * m * (l > .2 ? 1 : 1); if (d < -A - 12) return d; const t = m > 30 ? 26 : 11; d += A * (n3(x / t, y / t * 1.3, z / t) * .75 + n3(x / t * 2.6 + 5, y / t * 2.6, z / t * 2.6) * .3); if (fl > -1e8) { const q = y - fl - n3(x / 21, 1.7, z / 21) * 1.5 * g - n3(x / 6, 9.1, z / 6) * .3 * g; d = smin(d, q, 2.6); } return d; } };
}
/** a room with straight walls: rounded corners, a flat floor, a little unevenness. `p` is the middle of the floor */
export function room(id: string, p: [number, number, number], hx: number, hy: number, hz: number, o: { yaw?: number; r?: number; rough?: number; /** how much the ceiling is vaulted, metres */ vault?: number; k?: number } = {}): Feature {
  const [X, Y, Z] = p, c = Math.cos(o.yaw || 0), s = Math.sin(o.yaw || 0), R = o.r ?? 8, g = o.rough ?? 1, A = 2.4 * g, q = Math.hypot(hx, hz), V = o.vault || 0, H = hy / 2; return { box: [X - q - A, Y - A - 2, Z - q - A, X + q + A, Y + hy + V + A, Z + q + A], add: false, k: o.k ?? 3, tag: id, f: (x, y, z) => { const a = x - X, b = z - Z, u = a * c - b * s, w = a * s + b * c, v = y - Y - H - V * (y > Y + H ? (y - Y - H) / H * (1 - Math.min(1, (u * u) / (hx * hx))) : 0) * .5, qx = Math.abs(u) - hx + R, qy = Math.abs(v) - H + R, qz = Math.abs(w) - hz + R, e = Math.hypot(Math.max(qx, 0), Math.max(qy, 0), Math.max(qz, 0)) + Math.min(Math.max(qx, qy, qz), 0) - R; let d = -e; if (d < -A - 12) return d; d += A * (n3(x / 15, y / 15, z / 15) * .7 + n3(x / 4.5, y / 4.5, z / 4.5) * .22) * (y < Y + 3 ? .35 : 1); return d; } };
}
/** a passage along a bent line, wider here and narrower there */
export function passage(pts: [number, number, number][], r0: number, r1: number, floor = 0, rough = 1, /** how uneven the floor is */ ruts = rough, /** how softly the pieces melt together */ melt = 0): Feature[] {
  const out: Feature[] = []; let L = 0; const D: number[] = [0]; for (let i = 1; i < pts.length; i++) D.push(L += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1], pts[i][2] - pts[i - 1][2]));
  const level = (i: number, x: number, z: number) => { let b = 1e12, h = 0; for (let k = Math.max(1, i - 2); k <= Math.min(pts.length - 1, i + 2); k++) { const p = pts[k - 1], q = pts[k], dx = q[0] - p[0], dz = q[2] - p[2], t = clamp(((x - p[0]) * dx + (z - p[2]) * dz) / (dx * dx + dz * dz || 1)), X = p[0] + dx * t - x, Z = p[2] + dz * t - z, e = X * X + Z * Z; if (e < b) { b = e; h = p[1] + (q[1] - p[1]) * t; } } return h; };
  for (let i = 1; i < pts.length; i++) {
    const [ax, ay, az] = pts[i - 1], [bx, by, bz] = pts[i], ux = bx - ax, uy = by - ay, uz = bz - az, ll = ux * ux + uy * uy + uz * uz, ra = lerp(r0, r1, D[i - 1] / L), rb = lerp(r0, r1, D[i] / L), R = Math.max(ra, rb), A = R * .32 * rough;
    out.push({ box: [Math.min(ax, bx) - R - A, Math.min(ay, by) - R - A, Math.min(az, bz) - R - A, Math.max(ax, bx) + R + A, Math.max(ay, by) + R + A, Math.max(az, bz) + R + A], add: false, k: melt || R * .35, tag: 'way', f: (x, y, z) => { let t = ((x - ax) * ux + (y - ay) * uy + (z - az) * uz) / ll; t = t < 0 ? 0 : t > 1 ? 1 : t; const px = ax + ux * t - x, py = ay + uy * t - y, pz = az + uz * t - z, r = ra + (rb - ra) * t; let d = r - Math.sqrt(px * px + py * py * 1.15 + pz * pz); if (d < -A - 10) return d; d += A * (n3(x / 13, y / 11, z / 13) * .8 + n3(x / 5 + 3, y / 5, z / 5) * .26); if (floor) { /* for wheels the floor is one ribbon: the height of the nearest place on the whole path, not on this piece of it */ const fy = melt ? y - level(i, x, z) : -py; const q = fy + r * (1 - floor) - n3(x / 17, 1.7, z / 17) * 1.1 * ruts - n3(x / 5, 9.1, z / 5) * .22 * ruts; d = smin(d, q, 2.2); } return d; } });
  } return out;
}
/** turns a drawn route into a winding one: every stretch is bent at its middle, twice, always the same way */
export function wind(a: [number, number, number], b: [number, number, number], via: [number, number, number][] = [], seed = 1, k = .16, up = .5): [number, number, number][] {
  let L: [number, number, number][] = [a, ...via, b]; for (let g = 0; g < 2; g++) { const o: typeof L = [L[0]]; for (let i = 1; i < L.length; i++) { const p = L[i - 1], q = L[i], l = Math.hypot(q[0] - p[0], q[1] - p[1], q[2] - p[2]), w = l * k * (g ? .6 : 1), h = (n: number) => hash(seed, i, g, n) * 2 - 1; if (l > 34) o.push([(p[0] + q[0]) / 2 + h(1) * w, (p[1] + q[1]) / 2 + h(2) * w * up, (p[2] + q[2]) / 2 + h(3) * w]); o.push(q); } L = o; } return L;
}
export interface Mark { id: string; name: string; p: [number, number, number]; r: number; zone: number; }
export interface Zone { name: string; note: string; /** share of each scattered kind */ flora: Record<string, number>; }
/** A whole underground or undersea region */
export abstract class Realm {
  abstract id: string; /** places known by what has been put there */ spots: Record<string, [number, number, number]> = {}; feats: Feature[] = []; nodes: Node3[] = []; links: Link[] = []; ways: { a: string; b: string; pts: [number, number, number][]; r: number }[] = []; marks: Mark[] = []; zones: Zone[] = []; half = 2200; top = 40; bottom = -2700; private grid = new Map<number, Feature[]>(); G = 96;
  /** solid rock everywhere except where something was dug: distances away from the holes say nothing */ closed = false;
  /** number of ground textures */ nl = 8;
  /** the ground before anything was dug: height, how craggy, and the share of each region */
  abstract col(x: number, z: number, c: Col): void;
  /** the ground at a point, given its column and the features that can reach it */
  at(x: number, y: number, z: number, c: Col, L: Feature[]) { let d = this.base(x, y, z, c); for (let i = 0; i < L.length; i++) { const F = L[i], b = F.box, m = F.k; if (x < b[0] - m || x > b[3] + m || y < b[1] - m || y > b[4] + m || z < b[2] - m || z > b[5] + m) continue; d = F.add ? smin(d, F.f(x, y, z), F.k) : smax(d, F.f(x, y, z), F.k); } return d; }
  abstract base(x: number, y: number, z: number, c: Col): number;
  /** shares of the eight ground textures at a point of the surface */
  abstract mat(x: number, y: number, z: number, nx: number, ny: number, nz: number, c: Col, ao: number, o: Float32Array): void;
  /** what grows or lies at a point of the surface: kind and size, or nothing */
  abstract grow(x: number, y: number, z: number, ny: number, c: Col, r: number, r2: number, ao: number): [string, number] | null;
  inside(x0: number, y0: number, z0: number, x1: number, y1: number, z1: number) { return this.feats.filter(({ box: b, k }) => x1 > b[0] - k && x0 < b[3] + k && y1 > b[1] - k && y0 < b[4] + k && z1 > b[2] - k && z0 < b[5] + k); }
  private bucket(x: number, y: number, z: number) { const G = this.G, a = Math.floor(x / G), b = Math.floor(y / G), c = Math.floor(z / G), k = (a + 512) * 1048576 + (b + 512) * 1024 + c + 512; let L = this.grid.get(k); if (!L) this.grid.set(k, L = this.inside(a * G, b * G, c * G, a * G + G, b * G + G, c * G + G)); return L; }
  private c: Col = { h: 0, a: 0, s: 0, w: new Float32Array(26) }; private cx = 1e9; private cz = 1e9;
  column(x: number, z: number) { if (x !== this.cx || z !== this.cz) { this.col(x, z, this.c); this.cx = x; this.cz = z; } return this.c; }
  /** open (positive) or rock, about how many metres to the wall */
  d(x: number, y: number, z: number) { return this.at(x, y, z, this.column(x, z), this.bucket(x, y, z)); }
  /** which way is away from the rock; returns how far */
  grad(x: number, y: number, z: number, o: { x: number; y: number; z: number }, e = .6) { const d = this.d(x, y, z), a = this.d(x + e, y, z) - this.d(x - e, y, z), b = this.d(x, y + e, z) - this.d(x, y - e, z), c = this.d(x, y, z + e) - this.d(x, y, z - e), l = Math.hypot(a, b, c) || 1; o.x = a / l; o.y = b / l; o.z = c / l; /* where the measure jumps the slope means nothing: never let it turn open water into a wall */ return d / Math.min(1.5, Math.max(.45, l / (2 * e))); }
  /** marches along a ray; returns the distance to the rock or -1 */
  ray(x: number, y: number, z: number, dx: number, dy: number, dz: number, far: number, r = 0) { let t = 0; for (let i = 0; i < 160 && t < far; i++) { const d = this.d(x + dx * t, y + dy * t, z + dz * t) - r; if (d < .05) return t; t += Math.max(.12, d * .62); } return -1; }
  /** the floor under a point, or null */
  floor(x: number, y: number, z: number, far = 400) { const t = this.ray(x, y, z, 0, -1, 0, far); return t < 0 ? null : y - t; }
  protected build(rough = 1) {
    const N = new Map(this.nodes.map(n => [n.id, n])); let i = 0; const halls = () => { for (const n of this.nodes) if (n.r > 0 && !n.own) this.feats.push(hall(n)); }; if (this.closed) halls(); const rooms = this.feats.slice();
    for (const l of this.links) {
      const a = N.get(l.a)!, b = N.get(l.b)!; if (!a || !b) throw new Error('no such place: ' + l.a + ' / ' + l.b); const fl = (n: Node3): [number, number, number] => n.sill !== undefined ? [n.p[0], n.sill + l.r * (1 - (l.floor || 0)), n.p[2]] : n.floor && n.e ? [n.p[0], n.p[1] - n.e[1] * (1 - n.floor) + (l.r * (1 - (l.floor || 0))), n.p[2]] : n.p; let pts = wind(fl(a), fl(b), l.via, ++i, l.floor ? .13 : .16, l.floor ? .25 : .5);
      if (this.closed) { /* one even slope from door to door, level where it is still inside a room, with a few swells in it */
        const D = [0]; for (let k = 1; k < pts.length; k++) D.push(D[k - 1] + Math.hypot(pts[k][0] - pts[k - 1][0], pts[k][2] - pts[k - 1][2])); const L = D[D.length - 1], y0 = pts[0][1], y1 = pts[pts.length - 1][1], P = pts; const at = (s: number): [number, number] => { let k = 1; while (k < P.length - 1 && D[k] < s) k++; const t = clamp((s - D[k - 1]) / (D[k] - D[k - 1] || 1)); return [lerp(P[k - 1][0], P[k][0], t), lerp(P[k - 1][2], P[k][2], t)]; };
        const inside = (s: number, y: number) => { const [x, z] = at(s); return rooms.some(f => !f.add && x > f.box[0] && x < f.box[3] && z > f.box[2] && z < f.box[5] && f.f(x, y, z) > -7); }; let e0 = 0, e1 = 0; while (e0 < L * .4 && inside(e0, y0)) e0 += 1.5; while (e1 < L * .4 && inside(L - e1, y1)) e1 += 1.5; if (e0) e0 = Math.min(e0 + 6, L * .4); if (e1) e1 = Math.min(e1 + 6, L * .4);
        const n = Math.max(2, Math.round(L / 17)), S = [...Array.from({ length: n + 1 }, (_, k) => k / n * L)].filter(s => !s || s === L || Math.abs(s - e0) > 6 && Math.abs(s - L + e1) > 6); if (e0 > 6) S.push(e0); if (e1 > 6) S.push(L - e1); S.sort((p, q) => p - q); pts = S.map(s => { const t = clamp((s - e0) / (L - e0 - e1)), [x, z] = at(s); return [x, y0 + (y1 - y0) * t + Math.sin(t * Math.PI) * 3 * n3(s / 70, i * 3.7, 1.5), z]; });
      }
      this.ways.push({ a: l.a, b: l.b, pts, r: l.r }); const q = l.rough ?? rough; this.feats.push(...passage(pts, l.r, l.r2 ?? l.r, l.floor || 0, q, this.closed ? q * .45 : q, this.closed ? 1 : 0));
    }
    if (!this.closed) halls();
  }
}
