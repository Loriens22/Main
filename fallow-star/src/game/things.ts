import * as THREE from 'three';
import { Space, Mover } from '../core/physics';
import { Model } from '../core/assets';
import { audio } from '../core/audio';
import { damp, clamp } from '../core/globals';
import type { Player } from '../core/player';
/** Anything the player can use. `at` is in the coordinates of `space`. */
export interface Thing { id: string; space: Space; at: (o: THREE.Vector3) => THREE.Vector3; r: number; label: () => string | null; act: () => void; hold?: number; cone?: number; }
export class Things {
  list: Thing[] = []; cur: Thing | null = null; private v = new THREE.Vector3(); private d = new THREE.Vector3(); hold = 0;
  add(t: Partial<Thing> & { space: Space; label: Thing['label'] | string; act: () => void; obj?: THREE.Object3D; pos?: THREE.Vector3; off?: THREE.Vector3 }): Thing {
    const m = new THREE.Matrix4(); const o = t.obj, off = t.off || new THREE.Vector3(); const at = t.at || (o ? (v: THREE.Vector3) => { o.updateWorldMatrix(true, false); m.copy(t.space.root.matrixWorld).invert().multiply(o.matrixWorld); return v.copy(off).applyMatrix4(m); } : (v: THREE.Vector3) => v.copy(t.pos!)); const lab = t.label; const th: Thing = { id: t.id || (o?.name ?? 'thing'), space: t.space, at, r: t.r || 2.1, label: typeof lab === 'string' ? () => lab : lab, act: t.act, hold: t.hold, cone: t.cone }; this.list.push(th); return th;
  }
  remove(f: (t: Thing) => boolean) { this.list = this.list.filter(t => !f(t)); }
  find(p: Player): Thing | null { let best: Thing | null = null, bs = -1; const eye = p.seated ? (() => { const a = new THREE.Vector3(), q = new THREE.Quaternion(); p.seated!.get(a, q); return a; })() : p.eye; for (const t of this.list) { if (t.space !== p.space) continue; t.at(this.v); this.d.copy(this.v).sub(eye); const l = this.d.length(); if (l > t.r) continue; const c = this.d.multiplyScalar(1 / Math.max(l, .001)).dot(p.look); const need = t.cone ?? (l < .8 ? .55 : .86); if (c < need) continue; const s = c * 1.5 - l * .12; if (s > bs && t.label()) { bs = s; best = t; } } return this.cur = best; }
}
export class Door {
  t = 0; to = 0; m: Mover | null = null; speed = 3.2; locked = ''; auto = 0; base = new THREE.Vector3(); snd = 'door'; axis: 'rot' | 'slide' | 'up' = 'rot'; amt = 1.5; onChange: ((open: boolean) => void) | null = null; private _v = new THREE.Vector3(); dirv = new THREE.Vector3(1, 0, 0); ry = 0;
  constructor(public obj: THREE.Object3D, public space: Space, o: { amt?: number; axis?: Door['axis']; dir?: THREE.Vector3; speed?: number; snd?: string; auto?: number; solid?: boolean } = {}) { Object.assign(this, { amt: o.amt ?? this.amt, axis: o.axis ?? 'rot', speed: o.speed ?? 3.2, snd: o.snd ?? 'door', auto: o.auto ?? 0 }); if (o.dir) this.dirv.copy(o.dir); this.base.copy(obj.position); this.ry = obj.rotation.y; if (o.solid !== false) { const b = boundsLocal(obj); this.m = space.addMover(obj, b.getSize(new THREE.Vector3()).multiplyScalar(.5).max(new THREE.Vector3(.03, .03, .03)), b.getCenter(new THREE.Vector3())); } }
  get open() { return this.to > .5; }
  set(o: boolean, quiet = false) { if (this.locked && o) { audio.play('deny'); return; } if ((this.to > .5) === o) return; this.to = o ? 1 : 0; if (!quiet) audio.play(this.snd, .6); this.onChange?.(o); }
  toggle() { this.set(!this.open); }
  update(dt: number, p?: Player) { if (this.auto && p && !this.locked) { const near = p.space === this.space && p.pos.distanceTo(this._v.copy(this.base).setFromMatrixPosition(this.localM())) < this.auto; if (near !== this.open) this.set(near); } if (this.t === this.to) return; this.t = this.axis === 'rot' ? damp(this.t, this.to, this.speed, dt) : clamp(this.t + Math.sign(this.to - this.t) * dt * this.speed); if (Math.abs(this.t - this.to) < .002) this.t = this.to; this.apply(); }
  private lm = new THREE.Matrix4(); localM() { this.obj.updateWorldMatrix(true, false); return this.lm.copy(this.space.root.matrixWorld).invert().multiply(this.obj.matrixWorld); }
  apply() { const e = this.t * this.t * (3 - 2 * this.t); if (this.axis === 'rot') this.obj.rotation.y = this.ry + this.amt * this.t; else this.obj.position.copy(this.base).addScaledVector(this.dirv, this.amt * e); if (this.m) this.m.on = !(this.axis !== 'rot' && this.t > .92); }
}
export function boundsLocal(o: THREE.Object3D) { const b = new THREE.Box3(); o.updateWorldMatrix(true, true); const inv = o.matrixWorld.clone().invert(); o.traverse(c => { const m = c as THREE.Mesh; if (m.isMesh) { m.geometry.computeBoundingBox(); b.union(m.geometry.boundingBox!.clone().applyMatrix4(inv.clone().multiply(m.matrixWorld))); } }); return b; }
/** wires hinged doors, sliding doors and light switches found by naming convention */
export function wire(m: Model, space: Space, things: Things, o: { prefix?: string; lights?: (room: string, on: boolean) => void; filter?: (n: string) => boolean } = {}) {
  const doors: Door[] = []; for (const [n, ob] of Object.entries(m.nodes)) {
    if (o.filter && !o.filter(n)) continue; const u = ob.userData;
    if (n.startsWith('A_door') && u.door !== undefined) { const d = new Door(ob, space, { amt: u.door }); doors.push(d); const c = boundsLocal(ob).getCenter(new THREE.Vector3()); things.add({ id: (o.prefix || '') + n, space, obj: ob, off: c, r: 2.0, label: () => d.locked ? `Locked: ${d.locked}` : d.open ? 'Close door' : 'Open door', act: () => d.toggle() }); }
    else if (u.slide !== undefined) { const d = new Door(ob, space, { amt: u.slide, axis: 'slide', dir: new THREE.Vector3(u.sx ?? 1, u.sy ?? 0, u.sz ?? 0), speed: u.speed ?? .55, snd: u.snd ?? 'door', auto: u.auto ?? 0 }); doors.push(d); (d as any).name = n; }
    else if (n.startsWith('S_light_')) { const room = n.slice(8), g = m.groups[room]; things.add({ id: (o.prefix || '') + n, space, obj: ob, r: 1.9, cone: .9, label: () => g && g.value > .5 ? 'Lights off' : 'Lights on', act: () => { audio.play('switch', .6); if (g) { g.value = g.value > .5 ? 0 : 1; o.lights?.(room, g.value > .5); } } }); }
  } return doors;
}
/** emissive lamp meshes follow their room group */
export function litGroups(m: Model) { const s = new Set<THREE.MeshStandardMaterial>(); m.root.traverse(o => { const k = (o as THREE.Mesh).material as THREE.MeshStandardMaterial; if (k?.userData?.grp) s.add(k); }); return () => s.forEach(k => k.emissiveIntensity = k.userData.e0 * k.userData.grp.value); }
