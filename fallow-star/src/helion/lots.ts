import * as THREE from 'three';
/** The same piece many times over, each copy in the grade its distance asks for. A grade is a list of (shape, material); copies out of the picture are not handed to the graphics card at all */
export type Bit = { geo: THREE.BufferGeometry; mat: THREE.Material; shade?: boolean };
/** the meshes under one node of a model, ready to be used in numbers */
const got = new WeakMap<THREE.Object3D, Bit[]>();
export function bits(o: THREE.Object3D | undefined): Bit[] { const L: Bit[] = []; if (!o) return L; const old = got.get(o); if (old) return old.map(b => ({ ...b })); got.set(o, L); o.updateWorldMatrix(true, true); const inv = o.matrixWorld.clone().invert(); o.traverse(c => { const m = c as THREE.Mesh; if (!m.isMesh) return; const k = inv.clone().multiply(m.matrixWorld); let geo = m.geometry; if (!near1(k)) { geo = geo.clone(); geo.applyMatrix4(k); geo.userData.cut = 1; } L.push({ geo, mat: m.material as THREE.Material, shade: m.castShadow }); }); return L.map(b => ({ ...b })); }
const near1 = (m: THREE.Matrix4) => { const I = _i.elements; return m.elements.every((x, i) => Math.abs(x - I[i]) < 1e-7); };
export class Lots {
  group = new THREE.Group(); private im: THREE.InstancedMesh[][] = []; private c: Float32Array; private last = new Int16Array(0); n: number; /** how many triangles went out with the last picture */ tris = 0; private keep: Uint8Array; hidden = new Set<number>();
  /** far: up to which distance each grade is used; the last may be Infinity. r: size of a piece */
  constructor(grades: Bit[][], private at: THREE.Matrix4[], private far: number[], private r: number, o: { shadow?: number; order?: number; tint?: THREE.Color[]; /** the middle of a piece lies this far above its foot */ lift?: number; /** nearer than this it is never left out, because its shadow may fall into the picture */ keep?: number; /** the middle of a piece that is not built round its foot */ off?: THREE.Vector3 } = {}) { this.off = o.off; this.lift = o.lift || 0; this.near = o.keep || 0;
    this.n = at.length; this.c = new Float32Array(this.n * 3); this.keep = new Uint8Array(this.n); at.forEach((_, i) => this.mid(i)); this.last = new Int16Array(this.n * grades.length).fill(-1);
    grades.forEach((g, k) => { this.im.push(g.map(b => { const m = new THREE.InstancedMesh(b.geo, b.mat, this.n); m.count = 0; m.frustumCulled = false; m.castShadow = !!b.shade && k <= (o.shadow ?? -1); m.receiveShadow = k <= (o.shadow ?? -1) + 1; if (o.order) m.renderOrder = o.order; if (o.tint) { m.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(this.n * 3), 3); m.instanceColor.setUsage(THREE.DynamicDrawUsage); } m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); this.group.add(m); return m; })); }); this.tint = o.tint;
  }
  private tint?: THREE.Color[]; /** a copy has been given a new place */
  move(i: number, m: THREE.Matrix4) { this.at[i].copy(m); this.mid(i); this.dirty = true; } dirty = true; private lift: number; private near: number; private off?: THREE.Vector3;
  private mid(i: number) { const e = this.at[i].elements, h = this.lift; const o = this.off; for (let k = 0; k < 3; k++) this.c[i * 3 + k] = e[12 + k] + e[4 + k] * h + (o ? e[k] * o.x + e[4 + k] * o.y + e[8 + k] * o.z : 0); }
  /** eye and planes in the axes of the group. k: how far out the fine grades reach (1 = as built) */
  update(eye: THREE.Vector3, planes: THREE.Plane[] | null, k = 1) {
    const G = this.im.length, cnt = new Array(G).fill(0); let change = this.dirty; const c = this.c, L = this.last, n = this.n; this.tris = 0;
    for (let i = 0; i < n; i++) { const x = c[i * 3], y = c[i * 3 + 1], z = c[i * 3 + 2]; let seen = !this.hidden.has(i); const d = Math.hypot(x - eye.x, y - eye.y, z - eye.z) - this.r * .5; if (seen && planes && d > this.near) for (let q = 0; q < planes.length; q++) { const p = planes[q]; if (p.normal.x * x + p.normal.y * y + p.normal.z * z + p.constant < -this.r) { seen = false; break; } } if (!seen) continue; let g = 0; while (g < G && d > this.far[g] * k) g++; if (g >= G) continue; const j = cnt[g]++; const s = g * n + j; if (L[s] !== i) { L[s] = i; change = true; } }
    for (let g = 0; g < G; g++) for (const m of this.im[g]) { if (m.count !== cnt[g]) { m.count = cnt[g]; change = true; } m.visible = cnt[g] > 0; this.tris += cnt[g] * ((m.geometry.index?.count || m.geometry.attributes.position.count) / 3); }
    if (!change) return; this.dirty = false;
    for (let g = 0; g < G; g++) for (const m of this.im[g]) { const A = m.instanceMatrix.array as Float32Array, T = m.instanceColor?.array as Float32Array | undefined; for (let j = 0; j < cnt[g]; j++) { const i = L[g * n + j]; A.set(this.at[i].elements, j * 16); if (T && this.tint) { const t = this.tint[i]; T[j * 3] = t.r; T[j * 3 + 1] = t.g; T[j * 3 + 2] = t.b; } } m.instanceMatrix.clearUpdateRanges(); m.instanceMatrix.addUpdateRange(0, Math.max(1, cnt[g]) * 16); m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; }
  }
  dispose() { for (const g of this.im) for (const m of g) m.dispose(); this.group.removeFromParent(); }
}
const _i = new THREE.Matrix4();
