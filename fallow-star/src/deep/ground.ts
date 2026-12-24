import * as THREE from 'three';
import { MeshBVH } from 'three-mesh-bvh';
import type { Realm } from './field';
/** Everything solid: the rock (a function) and built things (meshes). One question: how far is it to the nearest wall, and which way is out */
const V3 = THREE.Vector3; const _v = new V3(), _h: any = { point: new V3(), distance: 0, faceIndex: 0 }, _g = { x: 0, y: 0, z: 0 };
export interface Solid { name: string; bvh: MeshBVH; geo: THREE.BufferGeometry; inv: THREE.Matrix4; mat: THREE.Matrix4; box: THREE.Box3; on: boolean; k: number; }
export class Ground {
  solids: Solid[] = []; constructor(public realm: Realm) { }
  /** a mesh that can be bumped into; it may move: call `move` */
  add(name: string, src: THREE.Object3D, only?: RegExp): Solid | null {
    src.updateWorldMatrix(true, true); const inv = src.matrixWorld.clone().invert(), pos: number[] = []; const v = new V3(), M = new THREE.Matrix4(); src.traverse(o => { const m = o as THREE.Mesh; if (!m.isMesh || (m as any).isSkinnedMesh) return; const nm = m.name || '', col = /^COL/.test(nm) || /^COL/.test(m.parent?.name || ''); if (only ? !only.test(nm) && !only.test(m.parent?.name || '') : !col) return; M.multiplyMatrices(inv, m.matrixWorld); const P = m.geometry.attributes.position, I = m.geometry.index; const n = I ? I.count : P.count; for (let i = 0; i < n; i++) { v.fromBufferAttribute(P as THREE.BufferAttribute, I ? I.getX(i) : i).applyMatrix4(M); pos.push(v.x, v.y, v.z); } }); if (!pos.length) return null;
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(pos), 3)); const bvh = new MeshBVH(geo); const s: Solid = { name, bvh, geo, mat: src.matrixWorld.clone(), inv, box: new THREE.Box3(), on: true, k: src.matrixWorld.getMaxScaleOnAxis() }; geo.computeBoundingBox(); s.box.copy(geo.boundingBox!).applyMatrix4(s.mat); this.solids.push(s); return s;
  }
  move(s: Solid, m: THREE.Matrix4) { s.mat.copy(m); s.inv.copy(m).invert(); s.box.copy(s.geo.boundingBox!).applyMatrix4(m); }
  /** distance to the nearest solid thing (rock counts as signed) and the way out of it; looks no further than `far` for built things */
  near(p: THREE.Vector3, n: THREE.Vector3, far = 6) {
    let d = this.realm.grad(p.x, p.y, p.z, _g); n.set(_g.x, _g.y, _g.z);
    for (const s of this.solids) { if (!s.on || s.box.distanceToPoint(p) > Math.min(far, Math.max(d, 0))) continue; _v.copy(p).applyMatrix4(s.inv); const h = s.bvh.closestPointToPoint(_v, _h, 0, far / s.k) as any; if (!h) continue; const e = h.distance * s.k; if (e < d) { d = e; n.copy(_v).sub(h.point); if (n.lengthSq() < 1e-10) n.set(0, 1, 0); n.transformDirection(s.mat); } } return d;
  }
  d(p: THREE.Vector3) { return this.realm.d(p.x, p.y, p.z); }
  private ray3 = new THREE.Ray();
  /** first wall along a line, or -1 */
  ray(p: THREE.Vector3, dir: THREE.Vector3, far: number, r = 0) { let t = this.realm.ray(p.x, p.y, p.z, dir.x, dir.y, dir.z, far, r); for (const s of this.solids) { if (!s.on) continue; this.ray3.origin.copy(p); this.ray3.direction.copy(dir); const lim = t < 0 ? far : t; if (!s.box.containsPoint(p)) { const q = this.ray3.intersectBox(s.box, _v); if (!q || q.distanceTo(p) > lim) continue; } this.ray3.applyMatrix4(s.inv); const L = this.ray3.direction.length() || 1; this.ray3.direction.divideScalar(L); const h = s.bvh.raycastFirst(this.ray3, THREE.DoubleSide) as any; if (h && h.distance * s.k < lim) t = h.distance * s.k; } return t; }
  /** can one see from a to b? */
  sees(a: THREE.Vector3, b: THREE.Vector3) { _v.copy(b).sub(a); const L = _v.length(); if (L < .01) return true; const d = _v.clone().divideScalar(L); return this.ray(a, d, L) < 0; }
}
