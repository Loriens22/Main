import * as THREE from 'three';
import { G, profile, settings, clamp } from '../core/globals';
import type { Space, Mover } from '../core/physics';
/** Camera-centred instancing: plants on a deterministic lattice, rebuilt when the camera moves or turns, culled to the view cone. */
export interface Layer { meshes: THREE.Mesh[]; step: number; stepZ?: number; r0: number; r1: number; cap: number; keep: (x: number, z: number) => boolean; scale?: [number, number]; jitter?: number; yawFree?: boolean; sink?: number; tilt?: number; align?: (x: number, z: number) => number; shadow?: boolean; dens?: number; cross?: 'x' | 'z'; }
const VAR = 48, tab: { m: Float32Array }[] = [];
{ let s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; for (let i = 0; i < VAR; i++) { const m = new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler((r() - .5) * .16, r() * 6.283, (r() - .5) * .16)); tab.push({ m: new Float32Array(m.elements) }); } }
export const hash2 = (x: number, z: number) => { let h = Math.imul(x | 0, 374761393) + Math.imul(z | 0, 668265263); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
export class Scatter {
  inst: THREE.InstancedMesh[][] = []; group = new THREE.Group(); last = new THREE.Vector3(1e9, 0, 0); ly = 9; dirty = true;
  constructor(public layers: Layer[], public height: (x: number, z: number) => number, public moveStep = 2.5) { const v = profile().veg; for (const l of layers) { const cap = Math.ceil(l.cap * Math.min(1.35, v * 1.1)); l.cap = cap; this.inst.push(l.meshes.map(m => { const i = new THREE.InstancedMesh(m.geometry, m.material, Math.ceil(cap / Math.max(1, l.dens ? 1 : 1))); i.count = 0; i.frustumCulled = false; i.castShadow = !!l.shadow; i.receiveShadow = true; i.instanceMatrix.setUsage(THREE.DynamicDrawUsage); this.group.add(i); return i; })); } }
  update(p: THREE.Vector3, yaw: number) {
    let dy = Math.abs(yaw - this.ly) % 6.283; if (dy > Math.PI) dy = 6.283 - dy; if (!this.dirty && this.last.distanceToSquared(p) < this.moveStep * this.moveStep && dy < .28) return; this.last.copy(p); this.ly = yaw; this.dirty = false; const fx = -Math.sin(yaw), fz = -Math.cos(yaw), cc = -.05 + Math.cos(clamp(settings.fov * .013 + .75, .9, 1.7)), v = profile().veg;
    this.layers.forEach((l, li) => { const M = this.inst[li], nM = groupsOf(l.meshes), per = new Array(nM.n).fill(0); const kr = Math.sqrt(clamp(v, .25, 1.4)), r1 = l.r1 * (l.r0 > 0 ? kr : 1), r0 = l.r0, st = l.step, sz = l.stepZ || st, x0 = Math.floor((p.x - r1) / st), x1 = Math.ceil((p.x + r1) / st), z0 = Math.floor((p.z - r1) / sz), z1 = Math.ceil((p.z + r1) / sz), j = l.jitter ?? .4, s0 = l.scale?.[0] ?? .85, s1 = l.scale?.[1] ?? 1.15; const thin = v < .5 ? .55 : v < .9 ? .8 : 1; let tot = 0;
      for (let a = z0; a <= z1; a++)for (let b = x0; b <= x1; b++) { const h = hash2(b, a); if (thin < 1 && h > thin && !l.cross) continue; const h2 = hash2(a + 91, b - 57); const x = (b + (h - .5) * j) * st, z = (a + (h2 - .5) * j) * sz, dx = x - p.x, dz = z - p.z, d = Math.hypot(dx, dz); if (d >= r1 || d < r0) continue; if (d > 7 && (dx * fx + dz * fz) / d < cc) continue; if (!l.keep(x, z)) continue; const k = Math.floor(h * 977) % nM.n; if (per[k] >= M[0].instanceMatrix.count || tot++ > l.cap) continue; const s = s0 + (s1 - s0) * h2, t = tab[Math.floor(h2 * 7919) % VAR].m, y = this.height(x, z) - (l.sink || 0), o = per[k]++ * 16;
        for (const mi of nM.g[k]) { const e = M[mi].instanceMatrix.array as Float32Array; if (l.cross) { const c = l.cross === 'x'; e[o] = c ? s : 0; e[o + 1] = 0; e[o + 2] = c ? 0 : s; e[o + 3] = 0; e[o + 4] = 0; e[o + 5] = s; e[o + 6] = 0; e[o + 7] = 0; e[o + 8] = c ? 0 : -s; e[o + 9] = 0; e[o + 10] = c ? s : 0; e[o + 11] = 0; } else { for (let q = 0; q < 12; q++)e[o + q] = t[q] * s; } e[o + 12] = x; e[o + 13] = y; e[o + 14] = z; e[o + 15] = 1; } }
      nM.g.forEach((g, k) => g.forEach(mi => { const i = M[mi]; i.count = per[k]; i.instanceMatrix.clearUpdateRanges(); i.instanceMatrix.addUpdateRange(0, per[k] * 16); i.instanceMatrix.needsUpdate = true; })); });
  }
}
/** Boulders are drawn as copies by the thousand; the ones within reach also get their exact shape as something to bump into, climb, or set a landing leg on */
export class Boulders {
  private pool = new Map<THREE.BufferGeometry, { o: THREE.Object3D; m: Mover; c: THREE.Vector3; r: number }[]>(); private last = new THREE.Vector3(1e9, 0, 0); private live: { o: THREE.Object3D; m: Mover; c: THREE.Vector3; r: number }[] = [];
  constructor(private space: Space, private scat: Scatter, /** smallest that counts, metres */ private min = .26) { }
  update(p: THREE.Vector3, r = 11, step = 2.5) {
    if (Math.hypot(p.x - this.last.x, p.z - this.last.z) < step) return; this.last.copy(p); const S = this.scat, used = new Map<THREE.BufferGeometry, number>(); this.live = []; const v = profile().veg, thin = v < .5 ? .55 : v < .9 ? .8 : 1;
    for (const l of S.layers) { const s0 = l.scale?.[0] ?? 1, s1 = l.scale?.[1] ?? 1; if (s1 < this.min) continue; const nM = groupsOf(l.meshes), st = l.step, j = l.jitter ?? .4, R = r + s1; for (let a = Math.floor((p.z - R) / st) - 1; a <= Math.ceil((p.z + R) / st) + 1; a++) for (let b = Math.floor((p.x - R) / st) - 1; b <= Math.ceil((p.x + R) / st) + 1; b++) {
      const h = hash2(b, a); if (thin < 1 && h > thin) continue; const h2 = hash2(a + 91, b - 57), s = s0 + (s1 - s0) * h2; if (s < this.min) continue; const x = (b + (h - .5) * j) * st, z = (a + (h2 - .5) * j) * st; if (Math.hypot(x - p.x, z - p.z) > r + s || !l.keep(x, z)) continue; const y = S.height(x, z) - (l.sink || 0), t = tab[Math.floor(h2 * 7919) % VAR].m;
      for (const mi of nM.g[Math.floor(h * 977) % nM.n]) { const g = l.meshes[mi].geometry, L = this.pool.get(g) || this.pool.set(g, []).get(g)!, n = used.get(g) || 0; used.set(g, n + 1); let e = L[n]; if (!e) { const o = new THREE.Object3D(), q = new THREE.Mesh(g); o.matrixAutoUpdate = false; o.name = 'boulder'; const m = this.space.addMoverMesh(o, q, q); this.space.root.add(o); e = { o, m, c: new THREE.Vector3(), r: 1 }; L.push(e); }
        const M = e.o.matrix.elements; for (let q = 0; q < 12; q++) M[q] = t[q] * s; M[12] = x; M[13] = y; M[14] = z; M[15] = 1; e.o.matrixWorldNeedsUpdate = true; e.m.on = true; e.c.set(x, y, z); e.r = e.m.half.length() * s + e.m.off.length() * s; this.live.push(e); } } }
    this.pool.forEach((L, g) => { for (let i = used.get(g) || 0; i < L.length; i++) L[i].m.on = false; });
  }
  /** height of the ground or of the stone lying on it */
  top(x: number, z: number, h: number) { for (const e of this.live) if (Math.hypot(x - e.c.x, z - e.c.z) < e.r) { const y = e.c.y + e.r + .5; _im.copy(e.o.matrix).invert(); _ray.origin.set(x, y, z).applyMatrix4(_im); _ray.direction.set(0, -1, 0).transformDirection(_im); const q = e.m.mesh!.raycastFirst(_ray, THREE.DoubleSide); if (q) h = Math.max(h, q.point.applyMatrix4(e.o.matrix).y); } return h; }
}
const _im = new THREE.Matrix4(), _ray = new THREE.Ray();
/** meshes of one plant share userData.v (variant index) */
const gc = new WeakMap<THREE.Mesh[], { n: number; g: number[][] }>();
function groupsOf(ms: THREE.Mesh[]) { let r = gc.get(ms); if (r) return r; const g: number[][] = []; ms.forEach((m, i) => { const v = m.userData.v || 0; (g[v] ||= []).push(i); }); r = { n: g.length, g }; gc.set(ms, r); return r; }
void G;
