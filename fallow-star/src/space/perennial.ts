import * as THREE from 'three';
import { model, Model, Probe } from '../core/assets';
import { Space } from '../core/physics';
import { clamp, damp, smooth } from '../core/globals';
import { audio } from '../core/audio';
import { Things, Door, wire, litGroups } from '../game/things';
import { Nav, V, navState, St, Orbit, orbitNormal, FUEL, DRY } from './sim';
import { Plume, basisQ } from './craft';
import { Person } from '../game/people';
import { live } from '../game/screens';
import type { Player } from '../core/player';
/** PERENNIAL: a 64 m wheel turning around a despun docking node. Ship axes: -Z towards the node, wheel spins about Z. */
export const MODULES = ['command', 'quarters', 'commons', 'cryo', 'engineering', 'lab', 'seed', 'stores'];
export const MOD_NAME: Record<string, string> = { command: 'Command', quarters: 'Quarters', commons: 'Commons', cryo: 'Cryo and medical', engineering: 'Engineering', lab: 'Laboratory', seed: 'Seed vault', stores: 'Stores and suits' };
export const RIM = 32, RPM0 = 5.28;
export class Perennial {
  root = new THREE.Group(); wheel = new THREE.Group(); hull = new THREE.Group(); wspace: Space; nspace: Space; m: Model; q = new THREE.Quaternion(); nav: Nav; rpm = RPM0; rpmTo = RPM0; ang = 0; fuel = FUEL * .92; loaded = false; doors: Door[] = []; portDoor: Door[] = []; lit: Record<string, { value: number }> = {}; plumes: Plume[] = []; thrust = 0; lights: () => void = () => { }; ext: THREE.Object3D[] = []; int: Record<string, THREE.Object3D[]> = {}; anchors: Record<string, THREE.Vector3> = {}; lifts: { o: THREE.Object3D; a: number; base: THREE.Vector3 }[] = []; hubI: THREE.Object3D[] = []; nodeI: THREE.Object3D[] = []; press: number[] = [0, 0, 0, 0]; power = 1; st: St = { r: V(), v: V() }; vis = ''; seen = '';
  private mine: THREE.Object3D | null = null;
  constructor(public things: Things) { this.root.name = 'perennial'; this.root.add(this.wheel, this.hull); this.wspace = new Space(this.wheel, 'wheel'); this.nspace = new Space(this.hull, 'node'); this.wspace.gravity = (p, o) => { const r = Math.hypot(p.x, p.y), w = this.omega; if (r < 2.4) return o.set(0, 0, 0); return o.set(p.x, p.y, 0).multiplyScalar(w * w); }; this.nspace.gravity = (_p, o) => o.set(0, 0, 0); this.wspace.surface = () => 'metal'; this.nspace.surface = () => 'metal'; }
  get omega() { return this.rpm * Math.PI / 30; } get g() { return this.omega ** 2 * RIM; } get mass() { return DRY + this.fuel; }
  async load() {
    if (this.loaded) return this; this.loaded = true; const pb = new Probe(.40, .38, .34), m = this.m = await model('perennial', { probe: n => n.startsWith('A_') ? pb : null, groupOf: n => { const k = n.match(/^[RF]_(.+)/); return k ? k[1].replace(/^tun\d/, 'tun').replace('spokes', 'hub') : null; } }); this.root.add(m.root); this.root.updateMatrixWorld(true); this.lit = m.groups; const lg = litGroups(m); this.lights = lg; const mv = (n: string, to: THREE.Group) => { const o = m.nodes[n]; if (o) to.add(o); return o; }; const kids = [...m.root.children].flatMap(c => c.children.length && !/_/.test(c.name) && !c.name.startsWith('X') ? [c, ...c.children] : [c]);
    for (const [n, o] of Object.entries(m.nodes)) { if (/^P_/.test(n)) { this.anchors[n.slice(2)] = o.getWorldPosition(V()).applyMatrix4(this.root.matrixWorld.clone().invert()); continue; } if (/^(XN|XS|R_node|F_node|A_door_port\d|COL_node)$/.test(n)) mv(n, this.hull); else if (/^(XM_\d|XH|R_|F_|A_spokelift|COL_wheel)/.test(n) && /^(XM_\d|XH|R_[a-z]+\d?|F_[a-z]+|A_spokelift\d|COL_wheel)$/.test(n)) mv(n, this.wheel); } void kids;
    this.wspace.addStatic(m.cols.filter(c => (c.parent?.name || '').startsWith('COL_wheel') || c.name.startsWith('COL_wheel')), 'wheel'); this.nspace.addStatic(m.cols.filter(c => (c.parent?.name || '').startsWith('COL_node') || c.name.startsWith('COL_node')), 'node');
    for (const [n, o] of Object.entries(m.nodes)) { if (/^(XM_\d|XH|XN|XS)$/.test(n)) this.ext.push(o); const k = n.match(/^[RF]_([a-z]+\d?)$/); if (k) { if (k[1] === 'node') this.nodeI.push(o); else if (k[1] === 'hub' || k[1] === 'spokes') this.hubI.push(o); else (this.int[k[1]] ||= []).push(o); } const l = n.match(/^A_spokelift(\d)$/); if (l) this.lifts.push({ o, a: +l[1], base: o.position.clone() }); }
    { /* four suits in the Stores lockers, standing on the rim with their heads towards the hub; the second is yours */ const W = new THREE.Group(); W.name = 'suitlockers'; this.wheel.add(W); (this.int.stores ||= []).push(W); for (let i = 0; i < 4; i++) { const a = 7 * Math.PI / 4 + (-5.2 + i * 1.45) / RIM, p = new Person('locker' + i); void p.setSuit(true, true); p.probe = pb; p.root.position.set(RIM * Math.sin(a), -RIM * Math.cos(a), -2.72); p.root.quaternion.setFromAxisAngle(V(0, 0, 1), a).multiply(new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), Math.PI)); W.add(p.root); for (let k = 0; k < 30; k++) p.update(.05, 0); if (i === 1) this.mine = p.root; } }
    this.doors = wire(m, this.wspace, this.things, { prefix: 'per.', filter: n => /^(S_light|A_door_(?!port))/.test(n) }); for (let i = 0; i < 4; i++) { const o = m.nodes['A_door_port' + i]; const d = new Door(o, this.nspace, { axis: 'slide', amt: 1.12, dir: V(0, 0, 1), speed: .55, snd: 'hatch' }); this.portDoor.push(d); }
    for (const k of ['eng0', 'eng1', 'eng2']) this.plumes.push(new Plume(this.hull, this.anchors[k], V(0, 0, 1), 1.9, 0x9fb8ff)); return this;
  }
  portDir(i: number) { const p = this.anchors['port' + i]; return V(p.x, p.y, 0).normalize(); }
  /** axis along the orbit normal: a spinning wheel keeps its axis fixed in inertial space */
  align() { if (this.nav.k === 'orbit') { const n = orbitNormal(this.nav as Orbit); basisQ(n, V(1, .2, .1), this.q); } else if (this.nav.k === 'hold') { const o = this.nav.o; basisQ(V(-o[0], -o[1], -o[2]), V(.25, 1, .1), this.q); } }
  state(t: number) { const s = navState(this.nav, t, this.st); return s; }
  modAt(p: THREE.Vector3) { const r = Math.hypot(p.x, p.y); if (r < 6) return p.z < -5.1 ? 'node' : 'hub'; const a = Math.atan2(p.x, -p.y); const k = ((Math.round(a / (Math.PI / 4)) % 8) + 8) % 8; return MODULES[k]; }
  /** interior rooms are only submitted near the viewer; the hull only when it can be seen */
  setVisible(where: 'out' | 'wheel' | 'node' | 'off', p?: THREE.Vector3) {
    const key = where + (where === 'wheel' ? this.modAt(p!) + (Math.hypot(p!.x, p!.y) > 28 ? 'r' : 's') : ''); if (key === this.vis) return; this.vis = key; this.root.visible = where !== 'off'; if (where === 'off') return; const mod = where === 'wheel' ? this.modAt(p!) : '', hub = where === 'wheel' && Math.hypot(p!.x, p!.y) < 28; const i = MODULES.indexOf(mod); const near = (k: number, d = 1) => { const e = Math.abs(k - i); return Math.min(e, 8 - e) <= d; }; MODULES.forEach((m, k) => { const v = where === 'wheel' && i >= 0 && near(k); (this.int[m] || []).forEach(o => o.visible = v); const t = where === 'wheel' && i >= 0; (this.int['tun' + k] || []).forEach(o => o.visible = t && (near(k) || near(k + 1))); }); const h = where === 'wheel' && (hub || mod === 'hub' || i === 0 || i === 2 || i === 4 || i === 6); this.hubI.forEach(o => o.visible = h || where === 'node'); this.nodeI.forEach(o => o.visible = where === 'node' || (where === 'wheel' && (mod === 'hub' || mod === 'node'))); this.ext.forEach(o => { const k = o.name.match(/^XM_(\d)/); o.visible = where !== 'wheel' ? true : k ? !near(+k[1], 0) : true; });
  }
  update(dt: number, t: number, p: Player) { if (this.mine) this.mine.visible = !live.suited; const k = .02; if (Math.abs(this.rpmTo - this.rpm) > 1e-4) this.rpm += clamp(this.rpmTo - this.rpm, -k * dt * 8, k * dt * 8); this.ang = (this.ang + this.omega * dt) % (Math.PI * 2); this.wheel.rotation.z = this.ang; for (const d of this.doors) d.update(dt, p); for (const d of this.portDoor) d.update(dt, p); this.lights(); for (const u of this.plumes) u.set(this.thrust, 0, dt); void t; const on = p.space === this.wspace || p.space === this.nspace; audio.set('hum', 'ship', on ? .16 + this.thrust * .3 : 0, .4 + this.rpm / 20); audio.set('vent', 'vent', on ? .10 : 0, .5); if (this.ride) this.rideStep(dt, p); }
  /* ---- spoke lift: a scripted car that carries the rider between hub and rim, gravity building with radius ---- */
  ride: { a: number; t: number; up: boolean; T: number } | null = null; rideR = 0;
  liftDir(a: number) { const l = this.lifts.find(l => l.a === a)!; return V(l.base.x, l.base.y, 0).normalize(); }
  board(a: number, up: boolean, p: Player) { if (this.ride) return; this.ride = { a, t: 0, up, T: 13 }; p.frozen = false; audio.play('gear', .5); }
  private rideStep(dt: number, p: Player) { const r = this.ride!, l = this.lifts.find(l => l.a === r.a)!, d = this.liftDir(r.a); r.t += dt; const k = smooth(0, 1, r.t / r.T), R0 = 3.4, R1 = RIM - .02; const R = r.up ? R1 + (R0 - R1) * k : R0 + (R1 - R0) * k; this.rideR = R; l.o.position.copy(d).multiplyScalar(R); p.space = this.wspace; p.pos.copy(d).multiplyScalar(R - .02); p.vel.set(0, 0, 0); if (r.t >= r.T) { this.ride = null; audio.play('press', .5); if (r.up) { p.pos.copy(d).multiplyScalar(1.1); p.pos.z = 0; p.vel.set(0, 0, 0); } else { p.pos.addScaledVector(V(-d.y, d.x, 0), 0); } } }
}
void smooth; void damp;
