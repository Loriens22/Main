import * as THREE from 'three';
import { fbm, n2, ridged } from '../core/terrain';
import { clamp, smooth, lerp } from '../core/globals';
/** Harrow End, its fields, the 6.0 km county road and the ridge that hides Longacre. X east, Z south, metres. */
const CP: [number, number][] = [[10, 22], [10, 58], [34, 92], [150, 108], [520, 62], [900, -160], [1250, -520], [1700, -640], [2200, -900], [2550, -1400], [2950, -1700], [3500, -1750], [3900, -2080], [3980, -2320], [3980, -2560]];
export const ROAD_LEN = 6000; export interface RP { x: number; z: number; s: number; tx: number; tz: number; y: number; }
export const road: RP[] = []; export const ROAD_W = 3.7;
const cr = (a: number, b: number, c: number, d: number, t: number) => .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t);
function sample(k: number) { const P = CP.map(([x, z], i) => i <= 3 ? [x, z] : [150 + (x - 150) * k, 108 + (z - 108) * k]); const o: [number, number][] = []; for (let i = 0; i < P.length - 1; i++) { const a = P[Math.max(0, i - 1)], b = P[i], c = P[i + 1], d = P[Math.min(P.length - 1, i + 2)]; const n = Math.ceil(Math.hypot(c[0] - b[0], c[1] - b[1]) / 1.5); for (let j = 0; j < n; j++)o.push([cr(a[0], b[0], c[0], d[0], j / n), cr(a[1], b[1], c[1], d[1], j / n)]); } o.push(P[P.length - 1] as any); let L = 0; for (let i = 1; i < o.length; i++)L += Math.hypot(o[i][0] - o[i - 1][0], o[i][1] - o[i - 1][1]); return { o, L }; }
{ let a = .5, b = 2; for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if (sample(m).L < ROAD_LEN) a = m; else b = m; } const { o } = sample((a + b) / 2); let s = 0, acc = 0; road.push({ x: o[0][0], z: o[0][1], s: 0, tx: 0, tz: 1, y: 0 }); for (let i = 1; i < o.length; i++) { const dx = o[i][0] - o[i - 1][0], dz = o[i][1] - o[i - 1][1], l = Math.hypot(dx, dz); s += l; acc += l; if (acc >= 4 || i === o.length - 1) { road.push({ x: o[i][0], z: o[i][1], s, tx: dx / l, tz: dz / l, y: 0 }); acc = 0; } } road[0].tx = road[1].tx; road[0].tz = road[1].tz; }
export const END = road[road.length - 1];
/** Longacre portal frame: origin at the gate threshold, +Z' pointing out of the hill towards the road */
export const GATE = { x: END.x + END.tx * 14, z: END.z + END.tz * 14, a: Math.atan2(-END.tx, -END.tz), y: 0 };
export const SILO = { x: GATE.x + END.tx * 236, z: GATE.z + END.tz * 236, r: 11 };
export interface Field { id: string; x0: number; x1: number; z0: number; z1: number; type: 'corn' | 'dead' | 'soil'; along: 'x' | 'z'; }
export const FIELDS: Field[] = [{ id: 'West Forty', x0: -420, x1: -66, z0: -260, z1: 44, type: 'corn', along: 'x' }, { id: 'North Field', x0: -54, x1: 130, z0: -330, z1: -58, type: 'corn', along: 'z' }, { id: 'East Quarter', x0: 62, x1: 330, z0: -46, z1: 62, type: 'corn', along: 'x' }, { id: 'South Ruin', x0: -300, x1: 360, z0: 136, z1: 420, type: 'dead', along: 'x' }];
export const fieldAt = (x: number, z: number, m = 0) => { for (const f of FIELDS) if (x > f.x0 - m && x < f.x1 + m && z > f.z0 - m && z < f.z1 + m) return f; return null; };
const CELL = 64, buck = new Map<number, number[]>(); const key = (i: number, j: number) => (i + 512) * 1024 + j + 512; road.forEach((r, i) => { const a = Math.floor(r.x / CELL), b = Math.floor(r.z / CELL); for (let p = -1; p < 2; p++)for (let q = -1; q < 2; q++) { const k = key(a + p, b + q); (buck.get(k) || buck.set(k, []).get(k)!).push(i); } });
const out = { d: 1e9, lat: 1e9, s: 0, y: 0 };
/** nearest point on the road: distance, signed lateral offset, arc length, profile height */
export function roadAt(x: number, z: number) { out.d = 1e9; out.lat = 1e9; const l = buck.get(key(Math.floor(x / CELL), Math.floor(z / CELL))); if (!l) return out; let bi = -1, bd = 1e12; for (const i of l) { const r = road[i], d = (r.x - x) ** 2 + (r.z - z) ** 2; if (d < bd) { bd = d; bi = i; } } for (let k = Math.max(0, bi - 1); k <= Math.min(road.length - 2, bi); k++) { const a = road[k], b = road[k + 1], ux = b.x - a.x, uz = b.z - a.z, L2 = ux * ux + uz * uz, t = clamp(((x - a.x) * ux + (z - a.z) * uz) / L2), px = a.x + ux * t, pz = a.z + uz * t, d = Math.hypot(x - px, z - pz); if (d < out.d) { out.d = d; out.s = a.s + (b.s - a.s) * t; out.y = a.y + (b.y - a.y) * t; out.lat = ((x - px) * uz - (z - pz) * ux) / Math.sqrt(L2); } } return out; }
export const toGate = (x: number, z: number): [number, number] => { const c = Math.cos(GATE.a), s = Math.sin(GATE.a), dx = x - GATE.x, dz = z - GATE.z; return [dx * c - dz * s, dx * s + dz * c]; };
export const gateLocal = toGate; export const gateWorld = (lx: number, lz: number): [number, number] => { const c = Math.cos(GATE.a), s = Math.sin(GATE.a); return [GATE.x + lx * c + lz * s, GATE.z - lx * s + lz * c]; };
function raw(x: number, z: number) {
  const d = Math.hypot(x, z), far = smooth(250, 2600, d); let h = fbm(x / 900 + 3.1, z / 900 - 1.7, 4) * lerp(3.2, 34, far) + fbm(x / 170, z / 170, 3) * lerp(.55, 3.2, far) + n2(x / 34, z / 34) * .12;
  const g = Math.hypot(x - GATE.x, z - GATE.z); h += ridged(x / 2600 + 5, z / 2600 + 2, 5) * 95 * smooth(1500, 5200, d); const [lx, lz] = toGate(x, z); const hill = Math.exp(-Math.pow(lx / 330, 2) - Math.pow((lz + 210) / 200, 2)); h += hill * (52 + fbm(x / 120, z / 120, 4) * 16) * (g < 1400 ? 1 : 0); return h;
}
{ const ys = road.map(r => raw(r.x, r.z)), n = ys.length; const w = 26; const sm = ys.map((_, i) => { let s = 0, t = 0; for (let k = -w; k <= w; k++) { const j = clamp(i + k, 0, n - 1), q = 1 - Math.abs(k) / (w + 1); s += ys[j] * q; t += q; } return s / t; }); road.forEach((r, i) => r.y = lerp(0, sm[i], smooth(20, 260, r.s))); const e = road[n - 1].y; for (let i = Math.max(0, n - 22); i < n; i++)road[i].y = lerp(road[i].y, e, smooth(n - 22, n - 8, i)); GATE.y = e; }
const YX0 = -58, YX1 = 48, YZ0 = -48, YZ1 = 60;
export function height(x: number, z: number) {
  let h = raw(x, z); const yd = Math.max(YX0 - x, x - YX1, YZ0 - z, z - YZ1, 0); h = lerp(n2(x / 11, z / 11) * .06, h, smooth(0, 70, yd));
  const r = roadAt(x, z); if (r.d < 40) { const crown = .10 - Math.min(r.d, 5) * .024, k = smooth(5.4, 32, r.d); let y = r.y + crown; if (r.d > 5 && r.d < 9) y -= Math.sin((r.d - 5) / 4 * Math.PI) * .38; h = lerp(y, h, k); }
  const [lx, lz] = toGate(x, z); if (lz > -390 && lz < 60 && Math.abs(lx) < 152) { // forecourt cut, portal notch, silo apron
    const fc = Math.max(Math.abs(lx) - 17, lz < 0 ? 99 : 0, lz - 26, 0); if (fc < 30) h = lerp(GATE.y - .02, h, smooth(0, 26, fc)); if (lz <= 0) { const tg = GATE.y + 7.4 * smooth(0, -2.2, lz) + 9 * (1 - Math.exp(-Math.max(0, -lz - 2) * .036)) - (q => q * q / (q + 16))(Math.max(0, Math.abs(lx) - 12)) * .17; h = Math.max(h, lerp(h, tg, smooth(-95, -45, lz) * smooth(88, 40, Math.abs(lx)))); } const sd = Math.hypot(lx, lz + 236); if (sd < 150) h = lerp(GATE.y + 40, h, smooth(30, 150, sd)); }
  return h;
}
export const SILO_TOP = GATE.y + 40;
export const inTunnel = (x: number, z: number) => { const [lx, lz] = toGate(x, z); return Math.abs(lx) < 4.4 && lz < 1.2 && lz > -10; };
export const hole = (x: number, z: number) => { const [lx, lz] = toGate(x, z); return (Math.abs(lx) < 5.0 && lz < .4 && lz > -2.5) || Math.hypot(lx, lz + 236) < 12.5; };
/** GPU map: R signed road offset (m), G worn-track distance, B field code, A free */
export function infraTexture() {
  const S = 2048, B = 8192, d = new Uint16Array(S * S * 4), H = THREE.DataUtils.toHalfFloat, far = H(40); for (let i = 0; i < d.length; i += 4) { d[i] = far; d[i + 1] = far; } const cx = 2048, cz = -1024, m = B / S; const box = new THREE.Vector4(cx - B / 2, cz - B / 2, B, 0);
  const put = (x: number, z: number, R: number, f: (px: number, pz: number, i: number) => void) => { const a = Math.floor((x - box.x) / m), b = Math.floor((z - box.y) / m), r = Math.ceil(R / m); for (let j = b - r; j <= b + r; j++)for (let i = a - r; i <= a + r; i++)if (i >= 0 && j >= 0 && i < S && j < S) f(box.x + (i + .5) * m, box.y + (j + .5) * m, (j * S + i) * 4); };
  const done = new Uint8Array(S * S); for (let k = 0; k < road.length; k += 2)put(road[k].x, road[k].z, 40, (x, z, i) => { if (done[i >> 2]) return; done[i >> 2] = 1; const r = roadAt(x, z); d[i] = H(clamp(r.d > 40 ? 40 * Math.sign(r.lat || 1) : r.lat, -40, 40)); });
  const t = new THREE.DataTexture(d, S, S, THREE.RGBAFormat, THREE.HalfFloatType); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; t.onUpdate = () => { (t.image as any).data = new Uint16Array(0); (t as any).onUpdate = null; }; return { tex: t, box };
}
export const HARV = { x: -432, z: -342, s: 800, n: 1024 };
