import * as THREE from 'three';
import { Space, Mover } from '../core/physics';
import { Model } from '../core/assets';
import { audio } from '../core/audio';
import { clamp } from '../core/globals';
import type { Player } from '../core/player';
/** Anything the player can use. `at` is in the coordinates of `space`. */
export interface Thing { id: string; space: Space; at: (o: THREE.Vector3) => THREE.Vector3; r: number; label: () => string | null; act: () => void; hold?: number; cone?: number; /** what it sits on, if it is a real object */ obj?: THREE.Object3D; /** a small object the hand takes: a stone to bag, a cup to drink from */ take?: { k: 'chip' | 'cup' | 'loose'; o: THREE.Object3D; name: string }; }
export class Things {
  list: Thing[] = []; cur: Thing | null = null; private v = new THREE.Vector3(); private d = new THREE.Vector3(); hold = 0;
  add(t: Partial<Thing> & { space: Space; label: Thing['label'] | string; act: () => void; obj?: THREE.Object3D; pos?: THREE.Vector3; off?: THREE.Vector3 }): Thing {
    const m = new THREE.Matrix4(); const o = t.obj, off = t.off || new THREE.Vector3(); const at = t.at || (o ? (v: THREE.Vector3) => { o.updateWorldMatrix(true, false); m.copy(t.space.root.matrixWorld).invert().multiply(o.matrixWorld); return v.copy(off).applyMatrix4(m); } : (v: THREE.Vector3) => v.copy(t.pos!)); const lab = t.label; const th: Thing = { id: t.id || (o?.name ?? 'thing'), space: t.space, at, r: t.r || 2.1, obj: o, label: typeof lab === 'string' ? () => lab : lab, act: t.act, hold: t.hold, cone: t.cone, take: t.take }; this.list.push(th); return th;
  }
  remove(f: (t: Thing) => boolean) { this.list = this.list.filter(t => !f(t)); }
  find(p: Player): Thing | null { let best: Thing | null = null, bs = -1; const eye = p.seated ? (() => { const a = new THREE.Vector3(), q = new THREE.Quaternion(); p.seated!.get(a, q); return a; })() : p.eye; for (const t of this.list) { if (t.space !== p.space) continue; t.at(this.v); this.d.copy(this.v).sub(eye); const l = this.d.length(); if (l > t.r) continue; const c = this.d.multiplyScalar(1 / Math.max(l, .001)).dot(p.look); const need = t.cone ?? (l < .8 ? .55 : .86); if (c < need) continue; const s = c * 1.5 - l * .12; if (s > bs && t.label()) { bs = s; best = t; } } return this.cur = best; }
}
const doorList = new WeakMap<Space, Door[]>();
export const doorsOf = (s: Space) => doorList.get(s) || [];
/** the first closed door somebody walking along `d` would run into */
export function doorAhead(s: Space, pos: THREE.Vector3, d: THREE.Vector3, up: THREE.Vector3, reach = 1.15): Door | null {
  for (const q of doorsOf(s)) { if (q.locked || q.t > .7) continue; const c = _dv.copy(q.centre).sub(pos), h = c.dot(up); if (h < -1 || h > 3) continue; c.addScaledVector(up, -h); const a = c.dot(d); if (a < -.1 || a > reach) continue; if (c.addScaledVector(d, -a).length() < Math.max(.55, q.wide * .5)) return q; } return null;
}
const _dv = new THREE.Vector3(), _da = new THREE.Vector3(), _dq = new THREE.Quaternion(), _de = new THREE.Euler(), _dm = new THREE.Matrix4(), _di = new THREE.Matrix4(), ONE = new THREE.Vector3(1, 1, 1);
/** A leaf that swings or slides. It is driven like a real one: it gathers speed, runs, and is braked before the stop. Automatic doors watch the doorway itself,
 *  not the moving leaf, stay open for a moment after the last person, and never close on anybody. */
export class Door {
  private out = false;
  /** 0 shut, 1 open */ t = 0; to = 0; private v = 0; m: Mover | null = null; speed: number; locked = ''; auto = 0; base = new THREE.Vector3(); snd = 'door'; axis: 'rot' | 'slide' | 'up' = 'rot'; amt = 1.5; onChange: ((open: boolean) => void) | null = null; onStop: ((open: boolean) => void) | null = null; dirv = new THREE.Vector3(1, 0, 0); ry = 0; name = '';
  /** middle of the doorway in the coordinates of its space, and its size */ centre = new THREE.Vector3(); wide = 1; private box = new THREE.Box3(); private hold = 0; private folk = 0; private lent = false; /** keeps the leaf shut whatever the sensor says (lifts, airlocks) */ hush = false; private me: Player | null = null; private vmax: number; private ramp: number; blocked = 0;
  constructor(public obj: THREE.Object3D, public space: Space, o: { amt?: number; axis?: Door['axis']; dir?: THREE.Vector3; speed?: number; snd?: string; auto?: number; solid?: boolean; shape?: THREE.Mesh; /** a leaf that hangs outside the wall is still in the way when it is open */ outside?: boolean } = {}) { this.out = !!o.outside;
    this.amt = o.amt ?? 1.5; this.axis = o.axis ?? 'rot'; this.snd = o.snd ?? 'door'; this.auto = o.auto ?? 0; this.name = obj.name; if (o.dir) this.dirv.copy(o.dir); this.base.copy(obj.position); this.ry = obj.rotation.y;
    /* 2.1 rad/s for a hinged leaf, 1.35 m/s for a sliding one, or whatever slower speed its motor allows */ const way = Math.max(.05, Math.abs(this.amt)); this.speed = o.speed ?? 9; this.vmax = Math.min(this.speed, (this.axis === 'rot' ? 2.1 : 1.35) / way); this.ramp = clamp(.24 / this.vmax, .26, 1.3);
    const b = this.box.copy(boundsLocal(obj)); if (o.solid !== false) this.m = o.shape ? space.addMoverMesh(obj, o.shape, o.shape.parent!) : space.addMover(obj, b.getSize(new THREE.Vector3()).multiplyScalar(.5).max(new THREE.Vector3(.03, .03, .03)), b.getCenter(new THREE.Vector3()));
    const z = b.getSize(new THREE.Vector3()); this.wide = Math.max(z.x, z.z); b.getCenter(this.centre).applyMatrix4(this.pose(0, _dm)); let l = doorList.get(space); if (!l) doorList.set(space, l = []); l.push(this);
  }
  get open() { return this.to > .5; }
  get moving() { return this.t !== this.to; }
  /** place of the leaf at opening k, in the coordinates of its space */
  private pose(k: number, o: THREE.Matrix4) { _dv.copy(this.base); _de.set(this.obj.rotation.x, this.ry, this.obj.rotation.z); if (this.axis === 'rot') _de.y += this.amt * k; else _dv.addScaledVector(this.dirv, this.amt * k); o.compose(_dv, _dq.setFromEuler(_de), ONE); const P = this.obj.parent; if (P && P !== this.space.root) { P.updateWorldMatrix(true, false); this.space.root.updateWorldMatrix(true, false); o.premultiply(P.matrixWorld).premultiply(_di.copy(this.space.root.matrixWorld).invert()); } return o; }
  private loud(v: number) { const p = this.me; if (!p || p.space !== this.space) return 0; return v * clamp(1.15 - p.pos.distanceTo(this.centre) / 18); }
  set(o: boolean, quiet = false) { if (this.locked && o) { audio.play('deny'); return; } this.lent = false; if ((this.to > .5) === o) return; this.to = o ? 1 : 0; const l = this.me ? this.loud(.6) : .6; if (!quiet && l > .02) audio.play(this.snd, l); this.onChange?.(o); }
  toggle() { this.set(!this.open); }
  /** somebody other than the player is at the door */
  get asked() { return this.folk > 0; }
  ask() { if (this.locked) return; this.folk = 1.5; if (!this.open && !this.auto && !this.hush) { this.set(true); this.lent = true; } }
  /** depth to which the player's body would sit in the leaf at opening k */
  private inside(p: Player, k: number) { const b = this.box; _dm.copy(this.pose(k, _dm)).invert(); let deep = -9; for (let i = 0; i <= 4; i++) { _da.copy(p.pos).addScaledVector(p.up, p.r + (p.h - 2 * p.r) * i / 4).applyMatrix4(_dm); const x = Math.max(b.min.x - _da.x, _da.x - b.max.x, 0), y = Math.max(b.min.y - _da.y, _da.y - b.max.y, 0), z = Math.max(b.min.z - _da.z, _da.z - b.max.z, 0); deep = Math.max(deep, p.r - Math.hypot(x, y, z)); } return deep; }
  /** horizontal distance from the doorway, less what the player will cover in the next half second */
  private off(p: Player) { const c = _da.copy(p.pos).sub(this.centre), h = c.dot(p.up); if (h > 1.5 || h < -3.2) return 99; c.addScaledVector(p.up, -h); const l = c.length(); return l + Math.min(0, l > .3 ? p.vel.dot(c) / l * .55 : 0); }
  update(dt: number, p?: Player) {
    this.me = p || null; const here = !!p && p.space === this.space; if (this.folk > 0) this.folk -= dt;
    if (this.auto && !this.locked && !this.hush && p) { const d = here ? this.off(p) : 99, want = this.folk > 0 || d < this.auto + (this.open ? .7 : 0); if (want) this.hold = 1; else this.hold -= dt; if (want && !this.open) this.set(true); else if (this.open && this.hold <= 0) this.set(false); }
    else if (this.lent && this.folk <= 0 && this.open && (!here || this.off(p!) > 1.6)) this.set(false);
    if (this.t === this.to) return; const left = this.to - this.t, sg = Math.sign(left), acc = this.vmax / this.ramp; const body = here && !p!.seated && !p!.fly ? p! : null;
    const want = sg * Math.min(this.vmax, Math.sqrt(2 * acc * .8 * Math.abs(left))); this.v += clamp(want - this.v, -acc * 1.6 * dt, acc * dt * (sg > 0 || want * this.v < 0 ? 1 : 1)); let n = this.t + this.v * dt; if ((this.to - n) * sg <= 0 || Math.abs(this.to - n) < 6e-4 && Math.abs(this.v) < .03) n = this.to;
    if (body) { const b = this.inside(body, n); if (b > .012 && b > this.inside(body, this.t) + 1e-5) { if (body.zeroG && this.axis === 'rot') { /* afloat, the leaf simply moves them along */ const m = this.box.getCenter(new THREE.Vector3()), a = m.clone().applyMatrix4(this.pose(this.t, _dm)), z = m.applyMatrix4(this.pose(clamp(this.t + sg * .05), _dm)).sub(a).normalize(); const v = body.vel.dot(z); if (v < .7) body.vel.addScaledVector(z, Math.min(.7 - v, dt * 5)); this.v *= Math.exp(-dt * 5); } if (this.axis !== 'rot') { if (sg < 0) { this.hold = 1.4; this.v = 0; this.to = 1; this.onChange?.(true); return; } } else if (b > .06) { /* pinned: the leaf rests against them */ this.v = 0; this.blocked += dt; return; } else { this.v *= Math.exp(-dt * 7); } } else this.blocked = 0; }
    this.t = clamp(n); if (this.t === this.to) { this.v = 0; const l = this.loud(.5); if (l > .02) audio.play(this.axis === 'rot' ? (this.t ? 'stop' : 'latch') : 'stop', l); this.onStop?.(this.t > .5); } this.apply();
  }
  apply() { if (this.axis === 'rot') this.obj.rotation.y = this.ry + this.amt * this.t; else this.obj.position.copy(this.base).addScaledVector(this.dirv, this.amt * this.t); if (this.m) this.m.on = this.axis === 'rot' || this.out || this.t < .985; }
  /** puts the leaf somewhere at once */
  jam(k: number) { this.t = this.to = k; this.v = 0; this.apply(); }
}
const AX: Record<string, THREE.Vector3> = { x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 0, -1), z: new THREE.Vector3(0, 1, 0) };
/** Pressure hatch: the handwheel is spun, the dogs draw back, then the leaf swings. Closing runs the other way round */
export class Hatch extends Door {
  /** 1 dogs driven home, 0 withdrawn */ dog = 1; private wheel: THREE.Object3D | null; private cam: THREE.Object3D | null; private wq = new THREE.Quaternion(); private cq = new THREE.Quaternion(); private ax: THREE.Vector3; private tick = 0; /** seconds the wheel takes */ wind = 1.9;
  constructor(obj: THREE.Object3D, space: Space, wheel: THREE.Object3D | undefined, cam: THREE.Object3D | undefined, o: ConstructorParameters<typeof Door>[2] = {}) { super(obj, space, { snd: 'hinge', speed: .62, ...o }); this.wheel = wheel || null; this.cam = cam || null; if (wheel) this.wq.copy(wheel.quaternion); if (cam) this.cq.copy(cam.quaternion); this.ax = AX[wheel?.userData.ax || 'y']; }
  get wheelAt() { return this.wheel; }
  private turn() { const k = this.dog; if (this.wheel) this.wheel.quaternion.copy(this.wq).multiply(_dq.setFromAxisAngle(this.ax, (1 - k) * 9.6)); if (this.cam) this.cam.quaternion.copy(this.cq).multiply(_dq.setFromAxisAngle(this.ax, (1 - k * k * (3 - 2 * k)) * -.32)); }
  update(dt: number, p?: Player) {
    const go = this.to > this.t && this.dog > 0 ? -1 : this.to === 0 && this.t === 0 && this.dog < 1 ? 1 : 0; if (go) { const was = this.dog; this.dog = clamp(this.dog + go * dt / this.wind); const n = Math.floor(this.dog * 9); if (n !== this.tick) { this.tick = n; if (p && p.space === this.space) audio.play('ratchet', .5 * clamp(1.15 - p.pos.distanceTo(this.centre) / 12)); } if (go > 0 && this.dog === 1 && was < 1) { if (p && p.space === this.space) audio.play('clunk', .7); } this.turn(); if (go < 0) return; }
    super.update(dt, p);
  }
  jam(k: number) { super.jam(k); this.dog = k ? 0 : 1; this.turn(); }
}
/** Two doors that are never open together. The chamber between them takes `sec` seconds to change from one side's air to the other's. */
export class Airlock {
  /** 0 outside air, 1 inside air */ air: number; to: number; k = 1; msg: ((s: string) => void) | null = null; private from = 0; private said = 0; private crew = 0;
  constructor(public outer: Door, public inner: Door, public sec = 3.4, start = 1) { this.air = this.to = start; outer.hush = inner.hush = true; }
  get busy() { return this.air !== this.to; }
  private near(d: Door, p: Player, r: number) { return p.space === d.space && _da.copy(p.pos).sub(d.centre).setY(0).length() < r; }
  update(dt: number, p: Player) {
    const O = this.outer, I = this.inner, here = p.space === O.space; const ax = _dv.copy(O.centre).sub(I.centre).setY(0), L = ax.length(); ax.normalize(); const rel = _da.copy(p.pos).sub(I.centre).setY(0), s = rel.dot(ax), lat = rel.addScaledVector(ax, -s).length(), on = here && lat < 1.6 && Math.abs(p.pos.y - I.centre.y) < 3; const isIn = on && s > .05 && s < L - .05;
    let want = this.to; if (isIn) want = s < L * .5 ? 1 : 0; else if (on && s <= .05 && s > -2.1) want = 1; else if (on && s >= L - .05 && s < L + 2.3) want = 0;
    if (isIn && !this.said) { /* stepping in from one side means going to the other */ this.said = 1; this.from = s < L * .5 ? 1 : 0; } if (!isIn) this.said = 0; if (isIn && Math.abs(s - L * .5) < L * .22) want = 1 - this.from;
    /* someone else is waiting: their turn, unless the player is in the chamber */ if (!isIn && !this.busy) { if (O.asked) want = 0; else if (I.asked) want = 1; else if (this.crew > 0) want = this.to; } this.crew = O.asked || I.asked ? 1.5 : this.crew - dt;
    if (want !== this.to && !this.busy) { this.to = want; this.k = 0; this.msg?.(want ? 'in' : 'out'); }
    if (this.busy) { O.set(false); I.set(false); if (O.t === 0 && I.t === 0) { if (this.k === 0) audio.play('press', .7); this.k = Math.min(1, this.k + dt / this.sec); if (this.k >= 1) { this.air = this.to; audio.play('beep', .6); this.msg?.('ok'); } } return; }
    const d = this.air ? I : O, e = this.air ? O : I; e.set(false); const r = isIn || d.asked || this.near(d, p, d.open ? 3 : 2.3); if (r) d.set(true); else d.set(false);
  }
}
export function boundsLocal(o: THREE.Object3D) { const b = new THREE.Box3(); o.updateWorldMatrix(true, true); const inv = o.matrixWorld.clone().invert(); o.traverse(c => { const m = c as THREE.Mesh; if (m.isMesh) { m.geometry.computeBoundingBox(); b.union(m.geometry.boundingBox!.clone().applyMatrix4(inv.clone().multiply(m.matrixWorld))); } }); return b; }
/** wires hinged doors, sliding doors and light switches found by naming convention */
export function wire(m: Model, space: Space, things: Things, o: { prefix?: string; lights?: (room: string, on: boolean) => void; filter?: (n: string) => boolean; /** may put something in front of opening a door */ before?: (d: Door) => boolean } = {}) {
  const doors: Door[] = []; for (const [n, ob] of Object.entries(m.nodes)) {
    if (o.filter && !o.filter(n)) continue; const u = ob.userData;
    if (n.startsWith('A_door') && u.door !== undefined) { const d = new Door(ob, space, { amt: u.door, shape: m.shapes[n] }); doors.push(d); const c = boundsLocal(ob).getCenter(new THREE.Vector3()); things.add({ id: (o.prefix || '') + n, space, obj: ob, off: c, r: 2.0, label: () => d.locked ? `Locked: ${d.locked}` : d.open ? 'Close door' : 'Open door', act: () => { if (!d.open && o.before?.(d)) return; d.toggle(); } }); }
    else if (u.slide !== undefined) { const d = new Door(ob, space, { amt: u.slide, axis: 'slide', dir: new THREE.Vector3(u.sx ?? 1, u.sy ?? 0, u.sz ?? 0), speed: u.speed ?? .55, snd: u.snd ?? 'door', auto: u.auto ?? 0, shape: m.shapes[n] }); doors.push(d); }
    else if (n.startsWith('S_light_')) { const room = n.slice(8), g = m.groups[room]; things.add({ id: (o.prefix || '') + n, space, obj: ob, r: 1.9, cone: .9, label: () => g && g.value > .5 ? 'Lights off' : 'Lights on', act: () => { audio.play('switch', .6); if (g) { g.value = g.value > .5 ? 0 : 1; o.lights?.(room, g.value > .5); } } }); }
  } return doors;
}
/** emissive lamp meshes follow their room group */
export function litGroups(m: Model) { const s = new Set<THREE.MeshStandardMaterial>(); m.root.traverse(o => { const k = (o as THREE.Mesh).material as THREE.MeshStandardMaterial; if (k?.userData?.grp) s.add(k); }); return () => s.forEach(k => k.emissiveIntensity = k.userData.e0 * k.userData.grp.value); }
