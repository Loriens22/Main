import * as THREE from 'three';
import { MeshBVH } from 'three-mesh-bvh';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
/** A Space is a rigid reference frame with its own static collision mesh, movers, ground and gravity.
 *  Earth surface, a shuttle cabin and the rotating wheel are each a Space; the player lives in exactly one. */
export interface Mover { obj: THREE.Object3D; half: THREE.Vector3; off: THREE.Vector3; on: boolean; /** exact shape in the object's own coordinates; without it the box is used */ mesh?: MeshBVH; }
const flat = (a: THREE.BufferAttribute | THREE.InterleavedBufferAttribute) => { const f = new Float32Array(a.count * 3); for (let i = 0; i < a.count; i++) { f[i * 3] = a.getX(i); f[i * 3 + 1] = a.getY(i); f[i * 3 + 2] = a.getZ(i); } return new THREE.BufferAttribute(f, 3); };
const shapes = new WeakMap<THREE.BufferGeometry, MeshBVH>();
const _mi = new THREE.Matrix4(), _s2 = new THREE.Line3(), _bx = new THREE.Box3();
/** moves a capsule axis out of every triangle it touches */
function push(bvh: MeshBVH, seg: THREE.Line3, r: number): boolean {
  let hit = false; _b.makeEmpty(); _b.expandByPoint(seg.start); _b.expandByPoint(seg.end); _b.min.addScalar(-r); _b.max.addScalar(r);
  bvh.shapecast({ intersectsBounds: (box) => box.intersectsBox(_b), intersectsTriangle: (tri) => { const d = tri.closestPointToSegment(seg, _t, _c); if (d < r) { const k = r - d; _d.copy(_c).sub(_t); if (_d.lengthSq() < 1e-12) tri.getNormal(_d); _d.normalize(); seg.start.addScaledVector(_d, k); seg.end.addScaledVector(_d, k); hit = true; } } }); return hit;
}
const _b = new THREE.Box3(), _s = new THREE.Line3(), _t = new THREE.Vector3(), _c = new THREE.Vector3(), _m = new THREE.Matrix4(), _v = new THREE.Vector3(), _d = new THREE.Vector3(), _ray = new THREE.Ray();
export class Space {
  bvhs: { bvh: MeshBVH; tag: string; on: boolean }[] = []; movers: Mover[] = []; ground: ((x: number, z: number) => number) | null = null; groundOn: ((p: THREE.Vector3) => boolean) | null = null; /** legs are as strong where weight is little: the pull they are used to */ leap?: number; gravity: (p: THREE.Vector3, out: THREE.Vector3) => THREE.Vector3 = (_p, o) => o.set(0, -9.81, 0); surface: (p: THREE.Vector3) => string = () => 'dirt'; /** a floor that moves under the feet of whoever stands at p: metres a second */ belt: ((p: THREE.Vector3, o: THREE.Vector3) => boolean) | null = null; water: ((p: THREE.Vector3) => number) | null = null;
  constructor(public root: THREE.Object3D, public name = '') { }
  /** add collision meshes; matrices are taken relative to `root` */
  addStatic(ms: THREE.Mesh[], tag = 'static') { if (!ms.length) return; this.root.updateWorldMatrix(true, true); const inv = _m.copy(this.root.matrixWorld).invert().clone(); const gs = ms.map(m => { m.updateWorldMatrix(true, false); const g = new THREE.BufferGeometry(); g.setAttribute('position', (m.geometry.attributes.position as any).isInterleavedBufferAttribute || (m.geometry.attributes.position as any).normalized ? (() => { const a = m.geometry.attributes.position, f = new Float32Array(a.count * 3); for (let i = 0; i < a.count; i++) { f[i * 3] = a.getX(i); f[i * 3 + 1] = a.getY(i); f[i * 3 + 2] = a.getZ(i); } return new THREE.BufferAttribute(f, 3); })() : m.geometry.attributes.position.clone()); g.setIndex(m.geometry.index ? m.geometry.index.clone() : null); const M = inv.clone().multiply(m.matrixWorld); g.applyMatrix4(M); return g.index ? g : g; }); const g = gs.length > 1 ? mergeGeometries(gs, false)! : gs[0]; const e = { bvh: new MeshBVH(g), tag, on: true }; this.bvhs.push(e); return e; }
  addMover(obj: THREE.Object3D, half: THREE.Vector3, off = new THREE.Vector3()) { const m = { obj, half, off, on: true }; this.movers.push(m); return m; }
  /** a moving thing with its real shape. `cols` are meshes at rest in the coordinates of `obj` (or of `from`) */
  addMoverMesh(obj: THREE.Object3D, cols: THREE.Mesh | THREE.Mesh[], from: THREE.Object3D = obj) {
    const L = Array.isArray(cols) ? cols : [cols]; const key = L[0].geometry; let bvh = L.length === 1 ? shapes.get(key) : undefined;
    if (!bvh) { from.updateWorldMatrix(true, false); const inv = from.matrixWorld.clone().invert(); const gs = L.map(m => { m.updateWorldMatrix(true, false); let g = new THREE.BufferGeometry(); g.setAttribute('position', flat(m.geometry.attributes.position as THREE.BufferAttribute)); if (m.geometry.index) g.setIndex(m.geometry.index.clone()); g = g.index ? g.toNonIndexed() : g; return g.applyMatrix4(inv.clone().multiply(m.matrixWorld)); }); const g = mergeGeometries(gs)!; g.computeBoundingBox(); bvh = new MeshBVH(g); if (L.length === 1) shapes.set(key, bvh); }
    const b = bvh.geometry.boundingBox!; const m: Mover = { obj, half: b.getSize(new THREE.Vector3()).multiplyScalar(.5), off: b.getCenter(new THREE.Vector3()), on: true, mesh: bvh }; this.movers.push(m); return m;
  }
  drop(m: Mover | null) { if (m) this.movers = this.movers.filter(q => q !== m); }
  remove(tag: string) { this.bvhs = this.bvhs.filter(b => b.tag !== tag); }
  /** resolves a capsule (segment p0..p1 along `up`, radius r); mutates pos; returns summed push */
  capsule(pos: THREE.Vector3, up: THREE.Vector3, r: number, h: number, out: THREE.Vector3): boolean {
    out.set(0, 0, 0); let hit = false; const seg = _s; const upd = () => { seg.start.copy(pos).addScaledVector(up, r); seg.end.copy(pos).addScaledVector(up, h - r); }; upd();
    for (const { bvh, on } of this.bvhs) if (on && push(bvh, seg, r)) hit = true;
    for (const m of this.movers) { if (!m.on || !m.obj.visible) continue; m.obj.updateWorldMatrix(true, false); _m.copy(this.root.matrixWorld).invert().multiply(m.obj.matrixWorld); const inv = _mi.copy(_m).invert(); if (m.mesh) { _s2.start.copy(seg.start).applyMatrix4(inv); _s2.end.copy(seg.end).applyMatrix4(inv); _bx.makeEmpty(); _bx.expandByPoint(_s2.start); _bx.expandByPoint(_s2.end); _bx.expandByScalar(r); if (_bx.intersectsBox(m.mesh.geometry.boundingBox!) && push(m.mesh, _s2, r)) { hit = true; seg.start.copy(_s2.start.applyMatrix4(_m)); seg.end.copy(_s2.end.applyMatrix4(_m)); } continue; }
      for (let k = 0; k <= 4; k++) { const p = _v.copy(seg.start).lerp(seg.end, k / 4).applyMatrix4(inv).sub(m.off); const q = _t.copy(p).clamp(_c.copy(m.half).negate(), m.half); let d = p.distanceTo(q); if (d < r) { _d.copy(p).sub(q); if (d < 1e-5) { const ax = Math.abs(Math.abs(p.x) - m.half.x), ay = Math.abs(Math.abs(p.y) - m.half.y), az = Math.abs(Math.abs(p.z) - m.half.z); if (ax <= ay && ax <= az) _d.set(Math.sign(p.x) || 1, 0, 0); else if (az <= ay) _d.set(0, 0, Math.sign(p.z) || 1); else _d.set(0, Math.sign(p.y) || 1, 0); d = -Math.min(ax, ay, az); } _d.normalize().transformDirection(_m); seg.start.addScaledVector(_d, r - d); seg.end.addScaledVector(_d, r - d); hit = true; } } }
    _v.copy(seg.start).addScaledVector(up, -r); out.copy(_v).sub(pos); pos.copy(_v);
    if (this.ground && (!this.groundOn || this.groundOn(pos))) { const g = this.ground(pos.x, pos.z); if (pos.y < g) { out.y += g - pos.y; pos.y = g; hit = true; } } return hit;
  }
  raycast(o: THREE.Vector3, d: THREE.Vector3, far: number): { dist: number; point: THREE.Vector3; normal: THREE.Vector3; mover: Mover | null } | null {
    let best = far, n = new THREE.Vector3(), mv: Mover | null = null, any = false; _ray.origin.copy(o); _ray.direction.copy(d); for (const { bvh, on } of this.bvhs) { if (!on) continue; const h = bvh.raycastFirst(_ray, THREE.DoubleSide); if (h && h.distance < best) { best = h.distance; n.copy(h.face!.normal); if (n.dot(d) > 0) n.negate(); any = true; mv = null; } }
    for (const m of this.movers) { if (!m.on || !m.obj.visible) continue; m.obj.updateWorldMatrix(true, false); _m.copy(this.root.matrixWorld).invert().multiply(m.obj.matrixWorld).invert(); const r2 = new THREE.Ray(o.clone().applyMatrix4(_m), d.clone().transformDirection(_m)); const bx = new THREE.Box3(m.off.clone().sub(m.half), m.off.clone().add(m.half)); const p = r2.intersectBox(bx, new THREE.Vector3()); if (p && m.mesh) { const h = m.mesh.raycastFirst(r2, THREE.DoubleSide); if (h && h.distance < best) { best = h.distance; mv = m; any = true; n.copy(h.face!.normal).transformDirection(_m.clone().invert()); if (n.dot(d) > 0) n.negate(); } } else if (p) { const dd = p.distanceTo(r2.origin); if (dd < best) { best = dd; mv = m; any = true; n.copy(d).negate(); } } }
    if (this.ground) { let t = 0; const p = new THREE.Vector3(); for (let i = 0; i < 90 && t < best; i++) { p.copy(o).addScaledVector(d, t); if (this.groundOn && !this.groundOn(p)) { t += 1; continue; } const g = p.y - this.ground(p.x, p.z); if (g < .02) { best = t; any = true; mv = null; n.set(0, 1, 0); break; } t += Math.max(.05, g * .5); } }
    return any && best < far ? { dist: best, point: o.clone().addScaledVector(d, best), normal: n, mover: mv } : null;
  }
}
