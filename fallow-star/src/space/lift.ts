import * as THREE from 'three';
import type { Player } from '../core/player';
import type { Space, Mover } from '../core/physics';
import { audio } from '../core/audio';
import { clamp, damp, smooth } from '../core/globals';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), Y = V(0, 1, 0);
/** where the car stands: on the floor of a module, and with the rider's head level with the mouth of the spoke in the hub */
export const LOW = 31.98, HIGH = 3.40;
/** in the frame of the car: the two buttons, the way their plate looks, and the way up along it */
export const LIFT_BTN = { up: V(.2950, 1.0963, -.4555), down: V(.2707, 1.0459, -.4244), n: V(-.485, .616, .621), y: V(.379, .788, -.485) };
type St = 'idle' | 'in' | 'shut' | 'press' | 'run' | 'open' | 'out';
/**
 * A spoke lift: an open cage that runs 28 m between the rim, where a body has its weight, and the hub, where it has none.
 * It is one machine for everybody. The player and the crew ride in the same car, and it comes by itself to whoever waits at the other end.
 */
export class SpokeLift {
  r = LOW; v = 0; st: St = 'idle'; up = true; private t = 0; private gate = 1; private gateTo = 1; /** the player rides */ pl = false; /** a member of the crew who has asked for the car, and where it should stand */ crew: { at: 'low' | 'high'; in: boolean } | null = null;
  readonly d: THREE.Vector3; private a = V(); private q0 = new THREE.Quaternion(); private q1 = new THREE.Quaternion(); private T = 1; private vp = 0; private step = 0; private bump = 0; private lean = 0; /** half a step towards the column, to press the button */ private reach = 0; private bobA = 1; private bobV = 0; private idle = 0; private m: Mover[] = [];
  /** asks for the hand on the button; calls back at the touch */ hand: ((l: SpokeLift, up: boolean, done: () => void) => void) | null = null; /** somebody else stands in the way of the gates */ others: ((l: SpokeLift) => boolean) | null = null; /** a hand on the rail while the car runs */ rail: ((l: SpokeLift, on: boolean) => void) | null = null;
  constructor(public o: THREE.Object3D, public n: number, private space: Space, private gates: THREE.Object3D[], private bob: THREE.Object3D | null, shapes: Record<string, THREE.Mesh>, public omega: () => number) {
    this.d = V(o.position.x, o.position.y, 0).normalize(); const add = (q: THREE.Object3D, k: string) => { const s = shapes[k]; if (s) this.m.push(space.addMoverMesh(q, s, s)); }; add(o, 'A_spokelift' + n); gates.forEach((q, i) => add(q, `A_liftgate${n}${i}`)); this.pose();
  }
  /** someone is in it or it is on its way */
  get busy() { return this.st !== 'idle'; } get low() { return this.r > LOW - .01; } get high() { return this.r < HIGH + .01; }
  /** the car stands at the end where this rider is, with nothing else to do */
  ready(low: boolean) { return this.st === 'idle' && Math.abs(this.v) < .01 && (low ? this.low : this.high); }
  board(up: boolean, p: Player) {
    if (this.busy) return; this.up = up; this.pl = true; this.st = 'in'; this.t = 0; this.step = 0; p.carried = true; p.vel.set(0, 0, 0); this.crew = null; if (up) { this.a.copy(p.pos); const h = p.pos.clone().sub(this.d.clone().multiplyScalar(LOW)); this.T = clamp(h.addScaledVector(this.d, -h.dot(this.d)).length() / 1.25, .35, 2.2); }
    else { /* from floating to standing: feet outwards, the look kept as far as it goes */ this.a.copy(p.eye); this.q0.copy(p.fq); const f = V(-this.d.y, this.d.x, 0); if (f.dot(V(0, 0, -1).applyQuaternion(p.fq)) < 0) f.negate(); /* towards the nearer gate */ const u = this.d.clone().negate(), x = V().crossVectors(f, u); this.q1.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, u, f.clone().negate())); this.T = clamp(this.a.distanceTo(this.d.clone().multiplyScalar(HIGH - 1.67)) / .95, 1.2, 3.2); audio.play('rustle', .3); }
  }
  /** everything still, at the rim, nobody in it */
  reset(p: Player) { if (this.pl) p.carried = false; this.pl = false; this.crew = null; this.st = 'idle'; this.v = this.bump = this.lean = 0; this.r = LOW; this.gate = this.gateTo = 1; this.pose(); }
  /** a member of the crew stands in the car and goes */
  send(up: boolean) { if (this.busy) return false; this.up = up; this.pl = false; this.st = 'shut'; this.t = 0; this.gateTo = 0; return true; }
  private go(s: St) { this.st = s; this.t = 0; }
  private near(p: Player, r: number) { return p.space === this.space && p.pos.distanceTo(this.d.clone().multiplyScalar(this.r)) < r; }
  private snd(p: Player, k: string, v: number, rate = 1) { const s = p.space === this.space ? 1 - p.pos.distanceTo(this.d.clone().multiplyScalar(this.r)) / 14 : 0; if (s > .02) audio.play(k, v * clamp(s), rate); }
  update(dt: number, p: Player) {
    const d = this.d, w = this.omega(), rp = Math.hypot(p.pos.x, p.pos.y); this.t += dt; const was = this.gate; this.gate = this.gateTo > this.gate ? Math.min(1, this.gate + dt / 1.15) : Math.max(0, this.gate - dt / 1.05); if (was !== this.gate && (this.gate === 0 || this.gate === 1)) this.snd(p, this.gate ? 'press' : 'latch', .6);
    if (this.st === 'in') { const k = smooth(0, 1, this.t / this.T); if (this.up) { const to = d.clone().multiplyScalar(this.r - .004), n = Math.floor(this.t / .52); p.pos.lerpVectors(this.a, to, k); p.pos.addScaledVector(d, -Math.abs(Math.sin(this.t / .52 * Math.PI)) * .022 * (1 - k)); if (n !== this.step && this.t < this.T) { this.step = n; audio.step('metal', .5, p.suit); } if (this.t >= this.T && (this.t > this.T + 5 || !this.others?.(this))) { this.gateTo = 0; this.snd(p, 'lattice', .5); this.go('shut'); } }
      else { const e = d.clone().multiplyScalar(HIGH - 1.67); p.fq.slerpQuaternions(this.q0, this.q1, smooth(0, .85, this.t / this.T)); p.pos.lerpVectors(this.a, e, k).addScaledVector(V(0, 1, 0).applyQuaternion(p.fq), -.1); p.vel.set(0, 0, 0); if (this.t >= this.T) { p.fq.copy(this.q1); p.pos.copy(d).multiplyScalar(HIGH - .02); audio.step('metal', .6, p.suit); this.go('press'); this.press(); } } }
    else if (this.st === 'shut') { if (this.gate === 0) { this.go('press'); if (this.pl) this.press(); else this.start(p); } }
    else if (this.st === 'press') { if (this.t > 2.6) this.start(p); /* a hand that never came */ }
    else if (this.st === 'run') this.run(dt, p, this.up ? HIGH : LOW, 2.35);
    else if (this.st === 'open') { if (this.t > .55 && this.gate === this.gateTo) { if (this.pl && this.up) { this.go('out'); } else { if (this.pl) p.carried = false; this.pl = false; this.go('idle'); this.idle = 0; } } }
    else if (this.st === 'out') { /* a push with the toes, and there is nothing left to stand on */ p.carried = false; p.pos.copy(d).multiplyScalar(HIGH - 1.57); p.vel.copy(d).multiplyScalar(-1.15); this.snd(p, 'rustle', .3); this.pl = false; this.go('idle'); this.idle = 0; }
    else this.wait(dt, p, rp);
    if (this.pl && this.st !== 'in' && this.st !== 'idle') { /* the floor carries the rider; moving inwards in a turning wheel also pushes them sideways */ const c = 2 * w * -this.v; this.lean = damp(this.lean, clamp(c / 2.6, -1, 1) * .055, 2.6, dt); p.pos.copy(d).multiplyScalar(this.r - .004).addScaledVector(V(-d.y, d.x, 0), -this.lean); this.reach = damp(this.reach, this.st === 'shut' || this.st === 'press' ? 1 : 0, 3.4, dt); p.pos.addScaledVector(V(.616, 0, -.788).applyQuaternion(this.o.quaternion), this.reach * .15); p.vel.set(0, 0, 0); } else this.lean = this.reach = 0;
    { /* the weight on its rod: a spring balance for one's own heaviness, with a little swing left in it */ const g = w * w * this.r / 9.81; const x = clamp(g, 0, 1); this.bobV += ((x - this.bobA) * 90 - this.bobV * 4.5) * dt; this.bobA += this.bobV * dt; }
    this.bump = damp(this.bump, 0, 5, dt); this.pose(); const run = Math.abs(this.v) > .02; audio.set('spoke' + this.n, 'motorhum', run ? clamp(1 - (p.space === this.space ? p.pos.distanceTo(d.clone().multiplyScalar(this.r)) : 99) / 16) * (.13 + Math.abs(this.v) * .05) : 0, .5 + Math.abs(this.v) * .12, 'sfx');
  }
  private press() { let done = false; const f = () => { if (done || this.st !== 'press') return; done = true; this.t = 99; audio.play('switch', .6); }; if (this.hand) this.hand(this, this.up, f); else f(); }
  private start(p: Player) { this.go('run'); this.v = 0; this.vp = 0; this.bump = .6; this.snd(p, 'clunk', .5); if (this.pl) { p.shake = Math.max(p.shake, .010); this.rail?.(this, true); } }
  /** runs the car towards a radius with a gentle start and stop; the seams of the guide rails tick past */
  private run(dt: number, p: Player, to: number, vm: number) {
    const e = to - this.r, s = Math.sign(e), tv = s * Math.min(vm, Math.sqrt(2 * .85 * Math.abs(e)) + .012); this.v += clamp(tv - this.v, -1.1 * dt, 1.1 * dt); if (Math.abs(tv) < Math.abs(this.v)) this.v = tv; const st = this.v * dt; const n = Math.floor(this.r / 3.15), done = Math.abs(e) < .003 || Math.abs(st) >= Math.abs(e); this.r = done ? to : this.r + st; if (Math.floor(this.r / 3.15) !== n) { this.snd(p, 'ratchet', .35, .7); if (this.pl) p.shake = Math.max(p.shake, .0035); }
    if (done) { this.v = 0; this.bump = -.8; this.snd(p, 'stop', .5); if (this.st === 'run') { if (this.pl) { p.shake = Math.max(p.shake, .008); this.rail?.(this, false); if (to === LOW) { /* eyes go to the gate that opens in front */ const f = V(-this.d.y, this.d.x, 0); if (f.dot(p.look) < 0) f.negate(); const q = this.d.clone().multiplyScalar(LOW - 1.45).addScaledVector(f, 4); p.focus = { s: this.space, at: o => o.copy(q), t: 1.7 }; } } this.gateTo = to === LOW ? 1 : 0; if (to === LOW) this.snd(p, 'lattice', .5); this.go('open'); } }
  }
  /** nobody in it: it goes and stands where the next rider is, and stops for anyone in its way */
  private wait(dt: number, p: Player, rp: number) {
    const here = p.space === this.space; let want = this.r; if (this.crew) want = this.crew.at === 'low' ? LOW : HIGH; else if (here) want = rp < 7 ? HIGH : rp > 26 ? LOW : this.r; else if (this.v) want = this.v > 0 ? LOW : HIGH; if (this.crew?.in) { this.gateTo = 1; return; }
    if (Math.abs(want - this.r) < .003) { this.v = 0; this.idle = 0; this.gateTo = this.low ? 1 : 0; return; }
    const a = here ? p.pos.clone().addScaledVector(this.d, -p.pos.dot(this.d)).length() : 9, ahead = here && a < 1.0 && (want > this.r ? rp > this.r - .6 : rp < this.r + .3); if (ahead) { this.v = damp(this.v, 0, 6, dt); this.r += this.v * dt; this.idle = 0; return; }
    this.idle += dt; this.gateTo = 0; if (this.gate > 0 || this.idle < .8) return; if (!this.v) this.snd(p, 'clunk', .4); this.run(dt, p, want, 3.6);
  }
  private pose() { this.o.position.copy(this.d).multiplyScalar(this.r + this.bump * .006 * Math.sin(this.t * 38)); const k = 1 - Math.pow(1 - this.gate, 2) * (1 + 2 * this.gate); for (const q of this.gates) q.quaternion.setFromAxisAngle(Y, -Math.PI / 2 * k); if (this.bob) { if (!this.bob.userData.p0) this.bob.userData.p0 = this.bob.position.clone(); this.bob.position.copy(this.bob.userData.p0).addScaledVector(LIFT_BTN.y, .046 - clamp(this.bobA, 0, 1.05) * .080); } }
}
