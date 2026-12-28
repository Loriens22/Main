import * as THREE from 'three';
import { Craft, Jets, Plume, type Ctl, type Env } from '../space/craft';
import { model, type Duo, type Model, Probe } from '../core/assets';
import type { Mover, Space } from '../core/physics';
import { clamp, damp, smooth } from '../core/globals';
import { audio } from '../core/audio';
import { Door, type Things, type Thing } from '../game/things';
import { type Path, Frame, rho } from '../space/sim';
import { W } from './state';
import type { Zone } from './zones';
import { Shade } from './shade';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), QQ = () => new THREE.Quaternion(), X = V(1, 0, 0), UP = V(0, 1, 0);
/** what one of the four is doing. Only STOWED means that it hangs in its own cradle with everything shut and fast */
export type PodState = 'STOWED' | 'OPEN' | 'SEALING' | 'COUNTDOWN' | 'RELEASE' | 'DESCENT' | 'APPROACH' | 'LANDED' | 'LIFT-OFF' | 'ASCENT' | 'RENDEZVOUS' | 'RECOVERY' | 'FREE FLIGHT' | 'COASTING';
/** the steps hang this steeply, radians */ const TH = 48.5 * Math.PI / 180;
/** air that needs no helmet: a filter clipped under the nose is enough */ export const BREATHE = new Set(['earth', 'loam', 'lyravia', 'verdantis']);
/** pressure outside, as a share of what is kept inside */ export const PRESS: Record<string, number> = { lyravia: .99, verdantis: 1.02, cindervale: .18, nivalith: .06, vespera: .31, serenara: 1.04 };
const INNER = /^(R_|F_|A_door_in|A_lever|A_stick|A_throt)/, SETB = /^EMIT_(9fd4ff|86ecff|2f9a62|eafff2)/;
let duoN = 900;
/** One LADYBIRD: a landing pod with two window wheels, an air lock on its port side, four engines in the tray, six wheels and a foot. Four of them exist, 01 to 04; none is ever made or thrown away. */
export class Pod extends Craft {
  /** hanging in its cradle aboard SOLSTICE */ bay = true; st: PodState = 'STOWED'; lo: Model | null = null;
  /** outer door, 0 shut to 1 open; platform and steps */ dk = 0; dTo = 0; private doorV = 0; steps = 0; hatch!: Door; /** pressure in the lock and beyond it, 1 = cabin */ air = 1; outP = 1; private want: '' | 'out' | 'in' = ''; private pumped = 0;
  /** landing place, the way the windows should look down there, and what the autopilot still has to do */ zone: Zone | null = null; yawTo = 0; belts = false; pax = ''; /** more than 1 when a slow machine has to catch up with the clock on the wall */ haste = 1; armed = 0;
  /** how far each corner has to reach further down on uneven ground: fl fr rl rr foot */ fit = [0, 0, 0, 0, 0]; private fitTo = [0, 0, 0, 0, 0];
  duo: Duo = { id: duoN++, a: { value: new THREE.Color(1, .97, .92) }, b: { value: new THREE.Color(.85, .9, 1) } }; private glows: { m: THREE.MeshStandardMaterial; b: boolean }[] = []; private px = new Probe(.3, .3, .3); private inn: THREE.Object3D[] = []; private base = new Map<THREE.Object3D, THREE.Vector3>(); private moved: Record<string, THREE.Object3D[]> = {}; private ld: Promise<this> | null = null; private outM: Mover[] = []; private th: Thing[] = []; private sink2 = 0;
  /** cabin mood: how much of the working lamps and of the guide lights */ mood: 'bright' | 'flight' | 'alert' | 'dim' = 'bright'; /** 0 nobody near, 1 in sight, 2 close by, 3 inside */ level = 0;
  /** the winches' hooks are in the rings on the roof */ hooked = true; /** a word for the big screen */ note = ''; /** seconds since something was last touched */ private lampK = 0;
  constructor(public i: number, things: Things) { super('pod' + (i + 1), 'LADYBIRD 0' + (i + 1), 'ladybird', things); this.gear = this.gearTo = 0; this.hover = false; this.mode = 'docked'; this.space.surface = p => p.x < -1.7 ? 'grate' : 'rubber'; this.pb.out.value = 0; }
  get rec() { return W.pods[this.i]; }
  /** flying by hand or by itself, neither in the cradle nor standing on anything */ get aloft() { return !this.bay && this.mode !== 'landed'; }
  override get canEgress() { return this.bay ? this.outP > .96 : this.mode === 'landed'; }
  /** both doors may stand open together: the same air on either side */ get same() { return Math.abs(this.outP - 1) < .05 && (this.bay || BREATHE.has(this.b.id)); }
  override load() { return this.ld ||= this.fetch(); }
  private async fetch() {
    const cabin = (n: string) => INNER.test(n), pr = (n: string) => /^(A_door_in|A_lever|A_stick|A_throt)/.test(n) ? this.pb : cabin(n) ? null : this.px;
    const lo = this.lo = await model('ladybird_lo', { probe: () => this.px }); this.root.add(lo.root); const m = this.m = await model('ladybird', { casts: /^R_/, indoor: cabin, probe: pr, duo: n => /^[RF]_/.test(n) ? this.duo : null, setb: s => SETB.test(s) }); this.root.add(m.root); this.root.updateMatrixWorld(true);
    this.space.addStatic(m.cols.filter(c => !/_x_X_shackles|_x_A_no/.test(c.name)), 'cab'); this.bounds = new THREE.Box3(V(-3.9, -1.7, -2.6), V(3.9, 1.9, 2.0)); const N = m.nodes, S = m.shapes;
    for (let k = 1; k < 5; k++) for (const M of [m, lo]) { const o = M.nodes['A_no' + k]; if (o) o.visible = k === this.i + 1; }
    for (const [n, o] of Object.entries(N)) { if (cabin(n)) this.inn.push(o); if (/^A_(?!no)/.test(n)) { this.moved[n] = [o]; this.base.set(o, o.position.clone()); } } for (const [n, o] of Object.entries(lo.nodes)) if (/^A_(?!no)/.test(n)) { (this.moved[n] ||= []).push(o); this.base.set(o, o.position.clone()); }
    /* the inner door runs aft along the partition, on the cabin side of it */ this.hatch = new Door(N.A_door_in, this.space, { amt: .76, axis: 'slide', dir: V(0, 0, -1), speed: 1.3, snd: 'poddoor', shape: S.A_door_in }); this.hatch.name = 'A_door_in'; this.doors = []; for (const k of ['A_door_out', 'A_plat', 'A_steps', 'A_stepx']) if (S[k]) this.outM.push(this.space.addMoverMesh(N[k], S[k])); this.stepM = this.outM[2] || null;
    for (let k = 0; k < 4; k++) { const p = N['P_eng' + k].position; this.plumes.push({ p: new Plume(this.root, V(p.x, p.y - .02, p.z), V(0, -1, 0), .27, 0xa9c8ff), k: 'main' }); }
    { const L: { p: THREE.Vector3; d: THREE.Vector3 }[] = []; for (let k = 0; k < 8; k++) { const p = N['P_rcs' + k].position, o = V(0, p.y, p.z).normalize(), s = Math.sign(p.x); for (const d of [o, V(s, 0, 0), V(-s, 0, 0), V(0, o.z, -o.y), V(0, -o.z, o.y)]) L.push({ p: p.clone().addScaledVector(o, .07).addScaledVector(d, .04), d: d.clone() }); } this.jets = new Jets(this.root, L, .62); }
    this.envelope(4.3, 3.1, 3.2); const seen = new Set<THREE.Material>(); m.root.traverse(o => { const q = (o as THREE.Mesh).material as THREE.MeshStandardMaterial; if (q?.userData?.duo && !seen.has(q)) { seen.add(q); this.glows.push({ m: q, b: q.userData.setb }); } }); this.inside(); this.loaded = true; this.pose(); this.show(0); return this;
  }
  /* ------------------------------------------------------------------ things to touch */
  /** the player at one of the seats */ onSit: ((seat: string) => void) | null = null; /** what the locker by the inner door has to give, if anything */ onLarder: { label: () => string | null; act: () => void } | null = null; onDoor: ((k: 'out' | 'in', open: boolean) => boolean) | null = null; busy: () => boolean = () => false; free: () => boolean = () => true;
  private inside() {
    const T = this.things, N = this.m.nodes, P = (n: string) => N[n].position.clone(), id = this.id + '.', s = this.space; for (const [k, lab] of [['pilot', 'Sit at the controls'], ['pax0', 'Sit down'], ['pax1', 'Sit down'], ['pax2', 'Sit down']]) T.add({ id: id + 'seat.' + k, space: s, pos: P('P_' + k).add(V(0, -.36, .08)), r: 1.9, cone: .55, label: () => this.free() ? lab : null, act: () => this.onSit?.(k) });
    T.add({ id: id + 'larder', space: s, pos: P('P_pax2').add(V(0, -.74, .20)), r: 1.6, cone: .62, label: () => this.free() ? this.onLarder?.label() ?? null : null, act: () => this.onLarder?.act() });
    const inn = () => this.free() ? this.hatch.open ? 'Close the inner door' : 'Open the inner door' : null, inA = () => this.set('in', !this.hatch.open); T.add({ id: id + 'ina', space: s, pos: P('S_pod_ina'), r: 1.7, cone: .72, label: inn, act: inA }); T.add({ id: id + 'inb', space: s, pos: P('S_pod_inb'), r: 1.7, cone: .72, label: inn, act: inA });
    T.add({ id: id + 'out', space: s, pos: P('S_pod_out'), r: 1.7, cone: .70, label: () => !this.free() ? null : this.dTo ? 'Close the outer door' : this.canEgress ? 'Open the outer door' : 'Outer door: locked in flight', act: () => this.set('out', !this.dTo) });
  }
  /** the switch beside the door, for somebody who stands outside it in space `s` */
  outside(s: Space | null) { if (this.th.length) { this.things.remove(t => this.th.includes(t)); this.th = []; } if (!s) return; const p = this.m.nodes.S_pod_ext.position, at = V(p.x, p.y, p.z - .02), o = this.root; this.th.push(this.things.add({ id: this.id + '.ext', space: s, obj: o, off: at, r: 2.3, cone: .66, label: () => this.free() ? this.dTo ? 'Close the pod' : this.canEgress ? `Open pod 0${this.i + 1}` : null : null, act: () => this.set('out', !this.dTo) })); }
  /** asks for a door. The lock sees to it that never more than one stands open between two different airs, and pumps before it lets go */
  set(k: 'out' | 'in', open: boolean): boolean {
    if (open && this.busy()) { audio.play('deny'); return false; } if (this.onDoor && !this.onDoor(k, open)) return false; audio.play('press', .6); if (!open) { if (k === 'out') this.shut(); else this.hatch.set(false); if (this.want === k) this.want = ''; return true; }
    if (k === 'out' && !this.canEgress) { audio.play('deny'); return false; } if (!this.same) { if (k === 'out') this.hatch.set(false); else this.shut(); } this.want = k; this.pumped = 0; return true;
  }
  shut() { if (this.dTo) { this.dTo = 0; audio.play('poddoor', .8, 1.9); } } get tight() { return this.dk < .003 && !this.dTo; }
  private lock(dt: number) {
    if (this.dk > .06) this.air = this.outP; else if (this.hatch.t > .06) this.air = 1; if (!this.want) return; const to = this.want === 'out' ? this.outP : 1, clear = this.same || (this.want === 'out' ? this.hatch.t < .004 : this.dk < .004); if (!clear) return;
    if (Math.abs(this.air - to) > .02) { if (!this.pumped) audio.play('pump', .7, clamp(Math.abs(this.air - to) * 2.6, .6, 3)); this.pumped += dt; this.air += clamp(to - this.air, -dt * .42, dt * .42); return; } if (this.want === 'out') { this.dTo = 1; audio.play('poddoor', .9, 1.9); } else this.hatch.set(true); this.want = '';
  }
  /* ------------------------------------------------------------------ every frame, on the clock on the wall */
  tick(dt: number) {
    if (!this.loaded) return; this.lock(dt); const goal = this.dTo, sg = Math.sign(goal - this.dk); if (sg) { const v = Math.min(.62, Math.sqrt(2 * .9 * Math.abs(goal - this.dk)) + .02); this.doorV = damp(this.doorV, v, 6, dt); const n = this.dk + sg * this.doorV * dt; this.dk = (goal - n) * sg <= 0 ? goal : n; if (this.dk === goal) { this.doorV = 0; audio.play(goal ? 'stop' : 'latch', .7); } }
    const out = !this.bay && this.mode === 'landed' && this.dk > .45 && this.dTo ? 1 : 0; if (this.steps !== out) { if (this.steps === 1 - out) audio.play('servo', .6, 2.3); this.steps = clamp(this.steps + Math.sign(out - this.steps) * dt / 2.4); if (this.steps === out && out) audio.play('stop', .5); }
    for (let i = 0; i < 5; i++) this.fit[i] = damp(this.fit[i], this.mode === 'landed' ? this.fitTo[i] : 0, 3.4, dt); this.light(dt); this.pose(); if (this.shade) this.shade.lift(this.sink2); this.shade?.show(damp(this.shade.k, this.mode === 'landed' && !this.bay ? 1 : 0, 5, dt)); if (this.bay) { this.jets?.tick(dt); this.shell.visible = false; } const R = this.rec; R.door = this.dk > .02 ? 'open' : this.want === 'out' ? 'pumping' : 'shut'; R.gear = this.gear > .97 ? 'down' : this.gear < .03 ? 'up' : 'moving'; R.air = this.air; R.fuel = this.fuel / this.s.cap; R.health = this.health;
  }
  private light(dt: number) { const [a, b] = this.mood === 'bright' ? [[1, .97, .92], [.85, .90, 1]] : this.mood === 'flight' ? [[.30, .31, .34], [1.25, 1.40, 1.6]] : this.mood === 'alert' ? [[.34, .07, .04], [.9, .16, .10]] : [[.05, .05, .055], [.30, .36, .46]], f = 1 - Math.exp(-dt * 2.4), A = this.duo.a.value, B = this.duo.b.value; A.lerp(_c.setRGB(a[0], a[1], a[2]), f); B.lerp(_c.setRGB(b[0], b[1], b[2]), f); if (this.level > 1) for (const l of this.glows) l.m.emissive.copy(l.m.userData.c0).multiply(l.b ? B : A); this.pb.v.value.set(A.r * .42 + B.r * .05, A.g * .42 + B.g * .08, A.b * .42 + B.b * .11); this.pb.up.value.set(0, 1, 0).applyQuaternion(this.root.quaternion); }
  /** light on the hull from lamps round about: the bay's while it hangs there, none outside */ lit_(c: THREE.Vector3 | null) { if (c) { this.px.v.value.copy(c); this.px.out.value = 0; } else { this.px.v.value.set(0, 0, 0); this.px.out.value = 1; } this.px.up.value.set(0, 1, 0).applyQuaternion(this.root.quaternion); }
  /** light in the cabin, for people */ glow(o: THREE.Vector3) { const A = this.duo.a.value, B = this.duo.b.value; return o.set(A.r * .40 + B.r * .05, A.g * .40 + B.g * .07, A.b * .40 + B.b * .10); }
  /** how much of it is worth drawing: nothing, the plain copy, the real thing, the real thing with its cabin */
  show(l: number) { this.level = l; if (!this.loaded) return; this.lo!.root.visible = l === 1; this.m.root.visible = l > 1; for (const o of this.inn) o.visible = l > 2 || l === 2; }
  private shade: Shade | null = null;
  /** every moving part in its place */
  private pose() {
    const at = (n: string, f: (o: THREE.Object3D, b: THREE.Vector3) => void) => { const L = this.moved[n]; if (L) for (const o of L) f(o, this.base.get(o)!); }; const g = smooth(0, 1, this.gear), up = 1 - g, k = this.sink2;
    ['fl', 'fr', 'rl', 'rr'].forEach((c, i) => { const f = this.fit[i] * g; at('A_gear_' + c, (o, b) => { o.position.y = b.y + 1.2 * up + k + f; }); at('A_gearm_' + c, (o, b) => { o.position.y = b.y + .6 * up + (k + f) * .5; }); }); { const f = this.fit[4] * g; at('A_leg_a', (o, b) => { o.position.y = b.y + .6 * up + (k + f) * .5; }); at('A_leg_b', (o, b) => { o.position.y = b.y + 1.2 * up + k + f; }); }
    /* the door lifts off its seat by a hand, then runs forward along the hull */ const d1 = smooth(0, .26, this.dk), d2 = smooth(.2, 1, this.dk); at('A_door_out', (o, b) => o.position.set(b.x - 1.02 * d2, b.y, b.z - .16 * d1)); const s = this.steps; at('A_plat', (o, b) => { o.position.z = b.z - .68 * smooth(0, .4, s); });
    /* steps: out of the tray, down on their hinge, then the lower half slides on */ const s1 = smooth(0, .45, s), s2 = smooth(.38, .80, s), s3 = smooth(.72, 1, s), a = -TH * s2, z = .15 - 2.21 * s1; at('A_steps', o => { o.position.set(-1.66, -1.5, z); o.rotation.x = a; }); at('A_stepx', o => { const e = 1.28 * (1 - s3); o.position.set(-1.66, -1.5 - Math.sin(a) * e, z + Math.cos(a) * e); o.rotation.x = a; });
    at('A_links', o => { o.visible = this.hooked; }); const ant = this.bay ? 1 : 0; this.lampK = damp(this.lampK, ant, 2, .016); at('A_ant_l', o => { o.rotation.z = 1.45 * this.lampK; }); at('A_ant_r', o => { o.rotation.z = -1.45 * this.lampK; });
    const N = this.m.nodes; if (N.A_lever_gear) { N.A_lever_gear.rotation.x = -.5 + 1.0 * this.gearTo; N.A_lever_abort.rotation.x = .35 * this.armed; }
  }
  /* ------------------------------------------------------------------ flight */
  override update(e: Env, c: Ctl | null) { if (this.pax) c = null; super.update(e, c); if (this.bay) { this.felt.set(0, -9.81, 0); this.gforce = 1; this.alt = 0; } }
  /** the windows look down at the world while the engines hold her up against it, and along the way as she stands up; near the ground she turns the way she is wanted */
  protected override face(u: THREE.Vector3, _head: THREE.Vector3, up: THREE.Vector3, hz: THREE.Vector3, _k: number, p: Path, togo: number, F: Frame) {
    const land = p.kind === 'land', H = V(-Math.sin(this.yawTo), 0, -Math.cos(this.yawTo)).applyQuaternion(F.qi); H.addScaledVector(up, -H.dot(up)).normalize(); const al = hz.lengthSq() > 9 ? hz.clone().normalize().multiplyScalar(land ? -1 : 1) : H.clone(), c = u.dot(al), s = u.dot(up); const f = al.multiplyScalar(s).addScaledVector(up, -c); if (f.lengthSq() < 1e-6) f.copy(H); f.normalize();
    const w = land ? smooth(34, 13, togo) : 1 - smooth(5, 22, this.pathS); if (w > 0) { const x = V().crossVectors(up, H), a = Math.atan2(f.dot(x), f.dot(H)); f.applyAxisAngle(up, -a * w); } return _b.lookAt(O, f, u).decompose(_p, _q, _s), _q.clone();
  }
  protected override strut(dt: number) { if (this.mode !== 'landed') { this.sink = damp(this.sink, 0, 4, dt); this.sinkV = 0; } else { const w = 6.2, h = Math.min(dt, .05); this.sinkV += (-(this.sink - .06) * w * w - 2 * .34 * w * this.sinkV) * h; this.sink = clamp(this.sink + this.sinkV * h, -.05, .42); } this.sink2 = this.sink; }
  protected override animate(e: Env) {
    if (!this.loaded) return; const dt = e.dt, air = clamp(rho(e.b, this.alt) * 1.4); for (const p of this.plumes) p.p.set((this.mainK + this.vtK * .9) * (.94 + Math.random() * .06), air, Math.min(dt, .1)); if (this.gear !== this.gearTo) { const d = clamp(dt, 0, .1) * .45; this.gear = clamp(this.gear + clamp(this.gearTo - this.gear, -d, d)); if (this.gear === this.gearTo) audio.play('stop', .6); } this.jets?.tick(Math.min(dt, .1)); this.strut(dt);
    const u = (this.shell.material as THREE.ShaderMaterial).uniforms; this.shell.visible = this.heat > .02; u.k.value = this.heat; if (this.shell.visible) { const rv = this.v.clone().sub(V().crossVectors(e.surf.w, this.r)).normalize().applyQuaternion(_q.copy(this.q).invert()); u.d.value.copy(rv); } const N = this.m.nodes; if (N.A_stick) { const a = this.stickA; N.A_stick.rotation.set(-a.x * .26, 0, -a.y * .26); N.A_throt.rotation.x = .40 - .8 * a.z; }
  }
  override setGear(o: boolean) { if (this.bay || this.mode === 'landed' || this.contact) return; this.gearTo = o ? 1 : 0; audio.play('servo', .8, 2.1); }
  /** the way the windows look now, as an angle on the ground */ yawNow() { const f = V(0, 0, -1).applyQuaternion(this.lq); return Math.atan2(-f.x, -f.z); }
  /** each wheel feels for its own piece of ground */
  settleOn(h: (x: number, z: number) => number) { this.shade ||= new Shade(this.root, 9, 8, [[0, 0, 3.0, 2.2, .5], [0, -1.55, .46, .46, .9], ...this.s.pads.flatMap(p => [[p.x - .43, p.z, .30, .62, .92], [p.x + .43, p.z, .30, .62, .92]] as [number, number, number, number, number][])]); this.shade.drape(this.lp, this.lq, h); const y0 = this.lp.y; const q = this.lq; this.fitTo = [...this.s.pads, V(0, -3.62, -1.5)].map(p => { const w = p.clone().applyQuaternion(q).add(this.lp); return clamp(h(w.x, w.z) - (y0 + p.y), -.5, .5); }); }
  /** doors, wheels and lights as they are when it hangs ready in its cradle */
  home() { this.bay = true; this.mode = 'docked'; this.st = 'STOWED'; this.path = null; this.onPathEnd = null; this.gear = this.gearTo = 0; this.steps = 0; this.dk = this.dTo = 0; this.want = ''; this.air = this.outP = 1; this.hooked = true; this.on = false; this.throttle = 0; this.hover = false; this.mainK = this.vtK = this.heat = 0; this.sink = this.sinkV = this.sink2 = 0; this.fit.fill(0); this.fitTo.fill(0); this.zone = null; this.mood = 'dim'; this.haste = 1; this.v.set(0, 0, 0); this.w.set(0, 0, 0); this.lamps = false; if (this.loaded) { this.hatch.set(false, true); this.hatch.t = 0; this.hatch.apply(); } const R = this.rec; R.s = 'STOWED'; R.at = 'bay'; R.busy = false; R.site = R.phase = ''; R.left = R.k = 0; }
  keep() { return { ...this.save(), bay: this.bay, st: this.st, dk: this.dTo, inn: !!this.hatch?.open, zone: this.zone, air: this.air, yaw: this.yawTo, pax: this.pax }; }
  recall(o: any) { this.home(); this.fuel = o.fuel; this.health = o.health; if (o.bay) { return; } this.restore(o); this.bay = false; this.hooked = false; this.st = o.st; this.zone = o.zone; this.yawTo = o.yaw || 0; this.air = o.air ?? 1; this.dk = this.dTo = o.dk ? 1 : 0; this.steps = this.dk; if (o.inn && this.loaded) { this.hatch.to = this.hatch.t = 1; this.hatch.apply(); } this.mood = 'bright'; this.sink = .06; }
}
const _c = new THREE.Color(), _q = QQ(), _p = V(), _s = V(), O = V(); const _b = Object.assign(new THREE.Matrix4(), {}); void X; void UP;
