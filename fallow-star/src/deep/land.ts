import * as THREE from 'three';
import type { Dive } from './dive';
import type { Glow, Wash } from './deep';
import type { Solid } from './ground';
import { deepMat, type Kit } from './parts';
/** Setting built things down in a deep place: on the floor, tilted with it, solid, and gone from the picture when far away */
const V3 = THREE.Vector3, M4 = THREE.Matrix4, UP = new V3(0, 1, 0), _q = new THREE.Quaternion(), _n = new V3();
export interface PutOpt { yaw?: number; s?: number; /** how much it leans with the ground, 0..1 */ lean?: number; roll?: number; pitch?: number; /** which meshes can be bumped into; false for none */ solid?: RegExp | false; far?: number; paint?: [string, string]; sink?: number; }
export interface Find { id: string; p: THREE.Vector3; r: number; name: string; say: string; }
interface Item { o: THREE.Object3D; p: THREE.Vector3; far: number; r: number; }
export class Land {
  items: Item[] = []; finds: Find[] = []; private shapes = new Map<string, Solid | null>(); private n = 0; glows: Glow[] = [];
  constructor(public d: Dive, public kit: Kit, private pre = 'L_') { }
  get R() { return this.d.view.realm; }
  src(name: string) { const o = this.kit.n[this.pre + name]; if (!o) throw new Error('nothing called ' + name); return o; }
  /** a point on the ground; `from` is a height known to be open */
  on(x: number, z: number, from?: number) { const R = this.R; let y0 = from ?? R.column(x, z).h + 26; /* not from inside a beam or a boulder: the nearest open place below it, or above */ if (R.d(x, y0, z) < .3) for (let i = 1; i < 60; i++) { const h = i % 2 ? -(i + 1) / 2 : i / 2; if (R.d(x, y0 + h, z) >= .3) { y0 += h; break; } } const y = R.floor(x, y0, z, 400); return new V3(x, y ?? y0, z); }
  /** which way the ground faces, over a footprint of `r` metres */
  up(p: THREE.Vector3, r = 4) { const h = (a: number, b: number) => this.R.floor(p.x + a, p.y + r * 1.6 + 3, p.z + b, r * 5 + 10) ?? p.y; return new V3(h(-r, 0) - h(r, 0), 2 * r, h(0, -r) - h(0, r)).normalize(); }
  frame(p: THREE.Vector3, o: PutOpt, r = 4) { const q = new THREE.Quaternion().setFromAxisAngle(UP, o.yaw || 0); if (o.pitch) q.multiply(_q.setFromAxisAngle(new V3(1, 0, 0), o.pitch)); if (o.roll) q.multiply(_q.setFromAxisAngle(new V3(0, 0, 1), o.roll)); if (o.lean) { _n.copy(UP).lerp(this.up(p, r), o.lean).normalize(); q.premultiply(_q.setFromUnitVectors(UP, _n)); } return new M4().compose(p.clone().setY(p.y - (o.sink || 0)), q, new V3().setScalar(o.s || 1)); }
  put(name: string, p: THREE.Vector3, o: PutOpt = {}) {
    const S = this.src(name), c = S.clone(true); c.visible = true; const M = this.frame(p, o); c.matrixAutoUpdate = true; M.decompose(c.position, c.quaternion, c.scale); if (o.paint) c.traverse(q => { const m = q as THREE.Mesh; if (!m.isMesh) return; const n = (m.material as THREE.Material).name; if (n.includes(o.paint![0])) m.material = deepMat(n.replace(o.paint![0], o.paint![1]), !!m.geometry.attributes.aBake); });
    this.d.view.scene.add(c); c.updateMatrixWorld(true); const box = new THREE.Box3().setFromObject(c), sp = box.getBoundingSphere(new THREE.Sphere()); this.items.push({ o: c, p: sp.center.clone(), r: sp.radius, far: o.far ?? 260 }); if (o.solid !== false) this.shape(name, S, o.solid || /^(?!N_|A_)/, c.matrixWorld); return c;
  }
  /** makes a part of a thing solid at a place; the same shape is measured only once */
  shape(name: string, S: THREE.Object3D, only: RegExp, m: THREE.Matrix4) { const k = name + only.source; if (!this.shapes.has(k)) { const c = S.clone(true); c.position.set(0, 0, 0); c.quaternion.identity(); c.scale.setScalar(1); c.updateMatrixWorld(true); this.shapes.set(k, this.d.g.add(name, c, only, false)); const s = this.shapes.get(k); if (s) { this.d.g.drop(s); } } const s = this.shapes.get(k); return s ? this.d.g.again(s, name + this.n++, m) : null; }
  /** one part that swings: solid too, and to be moved with `sync` */
  limb(o: THREE.Object3D, name: string) { const m = o.getObjectByName(name)!; const s = this.d.g.add(name, m, /./, true); return { m, s, sync: () => { m.updateWorldMatrix(true, true); if (s) this.d.g.move(s, m.matrixWorld); } }; }
  /** many of one thing */
  many(name: string, L: THREE.Matrix4[], o: { far?: number; solid?: boolean | RegExp } = {}) {
    if (!L.length) return null; const S = this.src(name), g = new THREE.Group(); const inv = new M4(); S.updateWorldMatrix(true, true); inv.copy(S.matrixWorld).invert(); const T = new M4(); S.traverse(q => { const m = q as THREE.Mesh; if (!m.isMesh) return; const I = new THREE.InstancedMesh(m.geometry, m.material, L.length); T.multiplyMatrices(inv, m.matrixWorld); L.forEach((k, i) => I.setMatrixAt(i, new M4().multiplyMatrices(k, T))); I.castShadow = m.castShadow; I.receiveShadow = true; I.computeBoundingSphere(); g.add(I); }); this.d.view.scene.add(g); const b = new THREE.Box3(); for (const c of g.children) b.union(new THREE.Box3().setFromObject(c)); const sp = b.getBoundingSphere(new THREE.Sphere()); this.items.push({ o: g, p: sp.center, r: sp.radius, far: o.far ?? 260 }); if (o.solid !== false) for (const m of L) this.shape(name, S, o.solid instanceof RegExp ? o.solid : /^(?!N_|A_)/, m); return g;
  }
  /** a rope or chain between two points */
  line(a: THREE.Vector3, b: THREE.Vector3, r: number, mat = 'rustmetal@s2', far = 160, sag = 0) { const L = a.distanceTo(b), n = sag ? 14 : 1; const c = new THREE.CatmullRomCurve3(Array.from({ length: n + 1 }, (_, i) => { const t = i / n, p = a.clone().lerp(b, t); p.y -= sag * 4 * t * (1 - t); return p; })); const g = sag ? new THREE.TubeGeometry(c, 28, r, 6) : new THREE.CylinderGeometry(r, r, L, 7, 1, true); if (!sag) { g.translate(0, L / 2, 0); g.applyQuaternion(_q.setFromUnitVectors(UP, _n.copy(b).sub(a).normalize())); g.translate(a.x, a.y, a.z); } const U = g.attributes.uv; for (let i = 0; i < U.count; i++) U.setXY(i, sag ? U.getY(i) * .3 : U.getX(i) * .3, sag ? U.getX(i) * L : U.getY(i) * L); const m = new THREE.Mesh(g, deepMat(mat, false)); m.castShadow = true; this.d.view.scene.add(m); this.items.push({ o: m, p: a.clone().add(b).multiplyScalar(.5), r: L / 2, far }); return m; }
  glow(p: THREE.Vector3, c: number, i: number, d: number, pri = 1) { const g: Glow = { p: p.clone(), c: new THREE.Color(c), i, d, on: true, pri }; this.glows.push(g); this.d.view.glows.add(g); return g; }
  /** a great soft light, for things too big to be lit by a lamp */ wash(p: THREE.Vector3, c: number, i: number, r: number, on = 1.6) { const w: Wash = { p: p.clone(), c: new THREE.Color(c), i, r, on }; this.d.view.washes.add(w); return w; }
  find(id: string, p: THREE.Vector3, r: number, name: string, say: string) { this.finds.push({ id, p: p.clone(), r, name, say }); }
  tick(frame: number) {
    const d = this.d, e = d.h.e.cam.position; if (frame % 12 === 0) for (const i of this.items) i.o.visible = !i.o.userData.off && e.distanceTo(i.p) - i.r < i.far; if (frame % 20 === 7 && !d.docked && !d.dead_) for (const f of this.finds) { const k = 'f:' + f.id; if (d.s.got.includes(k) || f.p.distanceTo(d.craft.p) > f.r) continue; d.s.got.push(k); d.hud.note(f.name, 'Found'); d.s.parts += 8; d.h.toast(`8 ${d.w.coin}, for the finding`); d.say(f.say); break; }
  }
}
