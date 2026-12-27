import * as THREE from 'three';
import { profile, settings, clamp } from '../../core/globals';
import type { Space, Mover } from '../../core/physics';
/** Plants by the ten thousand. The land is cut into square beds; a bed is planted once, a few beds each frame, nearest first, and always the same way. What is drawn is chosen from the beds in view:
 *  a close grade, a middling one and a speck, which dissolve into one another. What is solid can be walked into, stood on and climbed. */
export interface Kind { n: string; /** grades: near, middle, far */ g: THREE.Mesh[][]; /** distances at which one grade gives way to the next, for size 1 */ d: [number, number]; solid?: THREE.BufferGeometry | null; /** how far it reaches from its root at size 1, and how high */ r: number; h: number; /** throws a shadow: 1 with its own shape, 2 with the middling one */ shade?: 0 | 1 | 2; }
export interface Seed { k: number; s: number; y?: number; yaw?: number; sink?: number; /** leans with the ground: 0 upright, 1 square to it */ lean?: number; /** rides up and down by this much, all things of one phase together */ bob?: number; ph?: number; }
export interface FieldOpt { name: string; kinds: Kind[]; bed: number; step: number; range: number; height: (x: number, z: number) => number; /** what grows here, given two numbers drawn for the spot */ grow: (x: number, z: number, a: number, b: number) => Seed | null; /** things with a place of their own */ fixed?: (Seed & { x: number; z: number })[]; caps?: number; /** room for how many in the close grade */ near?: number; budget?: number; /** beds behind the back that still throw shadows forward */ back?: number; thin?: boolean; }
const h2 = (x: number, z: number, s: number) => { let h = Math.imul(x | 0, 374761393) + Math.imul(z | 0, 668265263) + Math.imul(s, 144665); h = Math.imul(h ^ (h >>> 13), 1274126177); h = Math.imul(h ^ (h >>> 15), 0x2c1b3c6d); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
interface Bed { x: number; z: number; n: number; m: Float32Array; k: Uint8Array; v: Float32Array; s: Float32Array; lo: number; hi: number; }
interface Row { i: THREE.InstancedMesh[]; a: THREE.InstancedBufferAttribute; m: Float32Array; f: Float32Array; n: number; cap: number; }
const Q = new THREE.Quaternion(), Q2 = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), N = new THREE.Vector3(), M4 = new THREE.Matrix4(), S3 = new THREE.Vector3(), P3 = new THREE.Vector3();
export class Field {
  group = new THREE.Group(); beds = new Map<number, Bed>(); rows: Row[][] = []; private cast: (Row | null)[] = []; private last = new THREE.Vector3(1e9, 0, 0); private ly = 9; private lp = 9; private dirty = true; private far: number; private pool = new Map<THREE.BufferGeometry, { o: THREE.Object3D; m: Mover }[]>(); private sl = new THREE.Vector3(1e9, 0, 0); private fx = new Map<number, (Seed & { x: number; z: number })[]>(); full = false; shown = 0; private lastR = 0; private step: number;
  constructor(public o: FieldOpt) {
    const v = profile().veg; this.far = o.range * (o.thin === false ? 1 : clamp(.55 + v * .5, .6, 1.25)); this.step = o.step; this.group.name = 'field ' + o.name;
    for (const f of o.fixed || []) { const k = this.key(Math.floor(f.x / o.bed), Math.floor(f.z / o.bed)); (this.fx.get(k) || this.fx.set(k, []).get(k)!).push(f); }
    const mk = (ms: THREE.Mesh[], cap: number, cast: boolean, only: boolean): Row => { /* what is clear as a window throws no shadow */ if (only) ms = ms.filter(m => !(m.material as THREE.Material).transparent); const a = new THREE.InstancedBufferAttribute(new Float32Array(cap * 4), 4); a.setUsage(THREE.DynamicDrawUsage); let m0: THREE.InstancedBufferAttribute | null = null; const i = ms.map(m => { const g = new THREE.BufferGeometry(); for (const k in m.geometry.attributes) g.setAttribute(k, m.geometry.attributes[k]); g.setIndex(m.geometry.index); g.setAttribute('aF', a); const im = new THREE.InstancedMesh(g, only ? ghost(m.material as THREE.MeshStandardMaterial) : m.material, cap); if (m0) im.instanceMatrix = m0; else m0 = im.instanceMatrix; im.count = 0; im.frustumCulled = false; const cl = (m.material as THREE.Material).transparent; im.castShadow = cast && !cl; im.receiveShadow = !only; if (cl) im.renderOrder = (m.material as THREE.Material).userData.order || 5; im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); im.name = m.name; this.group.add(im); return im; }); return { i, a, m: m0!.array as Float32Array, f: a.array as Float32Array, n: 0, cap }; };
    const C = o.caps || 1200; o.kinds.forEach(k => { this.rows.push(k.g.map((g, j) => mk(g, Math.ceil(j === 0 ? Math.min(C, o.near || 260) : j === 1 ? C : C * 2), k.shade === 1 && j === 0, false))); this.cast.push(k.shade === 2 && k.g[1].some(m => !(m.material as THREE.Material).transparent) ? mk(k.g[1], 90, true, true) : null); });
  }
  private key(a: number, b: number) { return (a + 4096) * 8192 + b + 4096; }
  private plant(a: number, b: number): Bed {
    const o = this.o, B = o.bed, st = this.step, n = Math.max(1, Math.round(B / st)), q = B / n, L: { x: number; z: number; y: number; s: Seed; r: number }[] = [], sd = o.name.length * 7 + 3;
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const ix = a * n + i, iz = b * n + j, r1 = h2(ix, iz, sd), r2 = h2(iz, ix, sd + 1), r3 = h2(ix, iz, sd + 2), r4 = h2(iz, ix, sd + 5), x = (ix + .5 + (r1 - .5) * .96) * q, z = (iz + .5 + (r2 - .5) * .96) * q, s = o.grow(x, z, r3, r4); if (s) L.push({ x, z, y: s.y ?? o.height(x, z), s, r: r1 }); }
    for (const f of this.fx.get(this.key(a, b)) || []) L.push({ x: f.x, z: f.z, y: f.y ?? o.height(f.x, f.z), s: f, r: h2(f.x * 10, f.z * 10, 3) });
    const e: Bed = { x: (a + .5) * B, z: (b + .5) * B, n: L.length, m: new Float32Array(L.length * 16), k: new Uint8Array(L.length), v: new Float32Array(L.length * 3), s: new Float32Array(L.length), lo: 1e9, hi: -1e9 };
    L.forEach((p, i) => { const s = p.s, K = o.kinds[s.k], yaw = s.yaw ?? h2(p.x * 97, p.z * 89, 11) * 6.2832; Q.setFromAxisAngle(UP, yaw); let y = p.y; if (s.y === undefined) { const w = Math.min(2.5, K.r * s.s * .35 + .1), hx = o.height(p.x + w, p.z) - y, hz = o.height(p.x, p.z + w) - y; if (s.lean) { N.set(-hx / w * s.lean, 1, -hz / w * s.lean).normalize(); Q2.setFromUnitVectors(UP, N); Q.premultiply(Q2); } y -= Math.min(3.5, (Math.abs(hx) + Math.abs(hz)) * .55 * (1 - .6 * (s.lean || 0))); } y -= (s.sink || 0) * s.s; M4.compose(P3.set(p.x, y, p.z), Q, S3.setScalar(s.s)); e.m.set(M4.elements, i * 16); e.k[i] = s.k; e.s[i] = s.s; e.v[i * 3] = p.r; e.v[i * 3 + 1] = s.bob || 0; e.v[i * 3 + 2] = s.ph || 0; e.lo = Math.min(e.lo, y); e.hi = Math.max(e.hi, y + K.h * s.s); });
    return e;
  }
  /** plants the beds round p, for at most `ms` thousandths of a second; true when all are there */
  grow(p: THREE.Vector3, ms: number) {
    const B = this.o.bed, R = this.far + B * .71, a0 = Math.floor((p.x - R) / B), a1 = Math.floor((p.x + R) / B), b0 = Math.floor((p.z - R) / B), b1 = Math.floor((p.z + R) / B), t = performance.now(), want: [number, number, number][] = [];
    for (let a = a0; a <= a1; a++) for (let b = b0; b <= b1; b++) { const d = Math.hypot((a + .5) * B - p.x, (b + .5) * B - p.z); if (d < R && !this.beds.has(this.key(a, b))) want.push([d, a, b]); }
    if (want.length) { want.sort((x, y) => x[0] - y[0]); for (const [, a, b] of want) { this.beds.set(this.key(a, b), this.plant(a, b)); this.dirty = true; if (performance.now() - t > ms) break; } }
    /* what is far behind is given back */ if (this.beds.size > (a1 - a0 + 3) * (b1 - b0 + 3) * 1.6) for (const [k, e] of this.beds) if (Math.hypot(e.x - p.x, e.z - p.z) > R * 1.5) this.beds.delete(k);
    return this.full = want.length === 0 || performance.now() - t < ms;
  }
  update(p: THREE.Vector3, dir: THREE.Vector3, half: number) {
    const moved = this.last.distanceTo(p), o = this.o; if (moved > this.o.bed * .12 || !this.full) this.grow(p, moved > 60 ? 30 : o.budget ?? 1.6); const yaw = Math.atan2(-dir.x, -dir.z), pit = dir.y; let dy = Math.abs(yaw - this.ly) % 6.2832; if (dy > Math.PI) dy = 6.2832 - dy;
    if (!this.dirty && moved < Math.min(2.5, o.step * .5) && dy < .06 && Math.abs(pit - this.lp) < .06) return; this.last.copy(p); this.ly = yaw; this.lp = pit; this.dirty = false;
    for (const r of this.rows) for (const g of r) g.n = 0; for (const c of this.cast) if (c) c.n = 0; const B = o.bed, rb = B * .71, fl = Math.hypot(dir.x, dir.z), fx = fl > .05 ? dir.x / fl : 0, fz = fl > .05 ? dir.z / fl : 0, wide = Math.min(Math.PI, half * 1.12 + .10 + Math.abs(pit) * 1.2), cw = Math.cos(wide), far = this.far, sr = profile().shadowRange, dk = clamp(.62 + profile().veg * .42, .7, 1.2) * clamp(75 / settings.fov, .7, 1.3); let shown = 0;
    for (const e of this.beds.values()) {
      if (!e.n) continue; const ex = e.x - p.x, ez = e.z - p.z, ed = Math.hypot(ex, ez); if (ed > far + rb) continue; const seen = ed < rb * 1.5 + 4 || fl < .2 || (ex * fx + ez * fz) > cw * ed - rb * 1.35; const casts = this.cast.length && ed < sr + rb + 30; if (!seen && !casts) continue;
      for (let i = 0; i < e.n; i++) {
        const j = i * 16, x = e.m[j + 12] - p.x, y = e.m[j + 13] - p.y, z = e.m[j + 14] - p.z, h = Math.hypot(x, z), k = e.k[i], K = o.kinds[k], s = e.s[i]; if (h > far) continue; const c = this.cast[k]; if (c && c.n < c.cap && h < sr + K.h * s * 1.1) put(c, e, i, j, 1);
        if (!seen || h > 6 + K.r * s && fl >= .2 && (x * fx + z * fz) < cw * h - K.r * s) continue; const d = Math.max(0, Math.hypot(h, y) - K.r * s * .4), D0 = K.d[0] * s * dk, D1 = K.d[1] * s * dk, R = this.rows[k]; shown++;
        const edge = h > far * .86 ? 1 - (h - far * .86) / (far * .14) : 1;
        if (d < D0 * .86) put(R[0], e, i, j, 1); else if (d < D0) { const t = 1 - (d - D0 * .86) / (D0 * .14); put(R[0], e, i, j, t); put(R[1], e, i, j, -t); } else if (d < D1 * .86) put(R[1], e, i, j, edge); else if (d < D1) { const t = 1 - (d - D1 * .86) / (D1 * .14); put(R[1], e, i, j, t); put(R[2], e, i, j, -t); } else put(R[2], e, i, j, edge);
      }
    }
    this.shown = shown; const up = (r: Row) => { for (const im of r.i) { im.count = r.n; im.visible = r.n > 0; } if (r.n) { const m = r.i[0].instanceMatrix; m.clearUpdateRanges(); m.addUpdateRange(0, r.n * 16); m.needsUpdate = true; r.a.clearUpdateRanges(); r.a.addUpdateRange(0, r.n * 4); r.a.needsUpdate = true; } }; this.rows.forEach(r => r.forEach(up)); this.cast.forEach(c => c && up(c));
  }
  /** makes solid whatever stands within r of p */
  solids(space: Space, p: THREE.Vector3, r: number) {
    if (this.sl.distanceTo(p) < r * .22 && this.lastR === this.beds.size) return; this.sl.copy(p); this.lastR = this.beds.size; const used = new Map<THREE.BufferGeometry, number>(), B = this.o.bed;
    for (const e of this.beds.values()) { if (Math.abs(e.x - p.x) > r + 40 + B * .5 || Math.abs(e.z - p.z) > r + 40 + B * .5) continue; for (let i = 0; i < e.n; i++) { const K = this.o.kinds[e.k[i]], g = K.solid; if (!g || e.v[i * 3 + 1]) continue; const j = i * 16; if (Math.hypot(e.m[j + 12] - p.x, e.m[j + 14] - p.z) > r + K.r * e.s[i]) continue; const L = this.pool.get(g) || this.pool.set(g, []).get(g)!, n = used.get(g) || 0; used.set(g, n + 1); let q = L[n]; if (!q) { const ob = new THREE.Object3D(), me = new THREE.Mesh(g); ob.matrixAutoUpdate = false; ob.name = 'plant ' + K.n; const m = space.addMoverMesh(ob, me, me); space.root.add(ob); q = { o: ob, m }; L.push(q); } const E = q.o.matrix.elements; for (let c = 0; c < 16; c++) E[c] = e.m[j + c]; q.o.matrixWorldNeedsUpdate = true; q.m.on = true; } }
    this.pool.forEach((L, g) => { for (let i = used.get(g) || 0; i < L.length; i++) L[i].m.on = false; });
  }
  /** calls back for everything planted within r of a place */
  each(x: number, z: number, r: number, f: (k: Kind, x: number, y: number, z: number, s: number) => void) { for (const e of this.beds.values()) { if (Math.abs(e.x - x) > r + this.o.bed * .5 || Math.abs(e.z - z) > r + this.o.bed * .5) continue; for (let i = 0; i < e.n; i++) { const j = i * 16; if (Math.hypot(e.m[j + 12] - x, e.m[j + 14] - z) < r) f(this.o.kinds[e.k[i]], e.m[j + 12], e.m[j + 13], e.m[j + 14], e.s[i]); } } }
  dispose() { this.group.traverse(o => { const m = o as THREE.InstancedMesh; if (m.isInstancedMesh) { m.geometry.dispose(); m.dispose(); } }); this.group.removeFromParent(); this.beds.clear(); }
}
function put(r: Row, e: Bed, i: number, j: number, f: number) { if (r.n >= r.cap) return; const n = r.n++, a = n * 16, m = r.m, s = e.m; for (let c = 0; c < 16; c++) m[a + c] = s[j + c]; const b = n * 4; r.f[b] = f; r.f[b + 1] = e.v[i * 3]; r.f[b + 2] = e.v[i * 3 + 1]; r.f[b + 3] = e.v[i * 3 + 2]; }
const gh = new Map<THREE.Material, THREE.Material>();
/** only ever seen by the sun: its shadow falls, it does not */
function ghost(m: THREE.MeshStandardMaterial) { let g = gh.get(m); if (!g) { g = new THREE.MeshBasicMaterial({ map: m.alphaTest > 0 ? m.map : null, alphaTest: m.alphaTest, side: m.side, colorWrite: false, depthWrite: false }); gh.set(m, g); } return g; }
