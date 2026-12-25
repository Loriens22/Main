import * as THREE from 'three';
import { clamp } from '../core/globals';
import { AX, type Body, type Chain } from './beast';
import type { Realm } from './field';
/** Feet that stay where they are put. Each leg keeps its foot planted on the rock until the body has moved on too far, then lifts it, swings it over and sets it down ahead; neighbours never lift together */
const V3 = THREE.Vector3; interface Foot { c: Chain; rest: THREE.Vector3; at: THREE.Vector3; from: THREE.Vector3; to: THREE.Vector3; n: THREE.Vector3; t: number; grp: number; ph: number; set: boolean; /** how its joints stood the last time */ q?: THREE.Quaternion[]; }
const _a = new V3(), _b = new V3(), _g = { x: 0, y: 1, z: 0 };
export class Legs {
  feet: Foot[] = []; /** the body above its soles */ height = 0; /** the origin of the model above its soles */ sole = 0; stride: number; private y0 = 0; private sw = { r: 0, p: 0, b: 0 }; ground = true; onStep: ((p: THREE.Vector3) => void) | null = null; private cy = 0;
  constructor(public b: Body, names: string[], public o: { stride?: number; lift?: number; dur?: number; groups?: number; splay?: number; sway?: number } = {}) {
    names.forEach((n, i) => { for (const s of ['R', 'L']) { const c = b.chains[`${n}_${s}`]; if (!c) continue; const r = b.restTip(c); r.x *= o.splay ?? 1; this.feet.push({ c, rest: r, at: new V3(), from: new V3(), to: new V3(), n: new V3(0, 1, 0), t: 1, grp: (i + (s === 'L' ? 1 : 0)) % (o.groups || 2), ph: 0, set: false }); } }); const m = this.feet.reduce((s, f) => s + f.rest.y, 0) / Math.max(1, this.feet.length); this.y0 = b.j.root?.b.position.y || 0; this.sole = -m; this.height = Math.max(.15 * b.scale, this.y0 * b.scale - m); this.stride = (o.stride ?? .55) * this.height;
  }
  /** the rock under a point, looking along the animal's own "down" */
  private land(r: Realm, p: THREE.Vector3, up: THREE.Vector3, o: THREE.Vector3, n: THREE.Vector3) { const h = this.height, q = _b.copy(p).addScaledVector(up, h * 1.1); let d = r.ray(q.x, q.y, q.z, -up.x, -up.y, -up.z, h * 2.6); if (d < 0) { o.copy(p).addScaledVector(up, -h * .3); n.copy(up); return false; } o.copy(q).addScaledVector(up, -d); r.grad(o.x, o.y, o.z, _g, .25); n.set(_g.x, _g.y, _g.z); return true; }
  /** call after the root of the body has been placed and its bones posed */
  step(dt: number, r: Realm, vel: THREE.Vector3, up: THREE.Vector3, busy: Set<string> | null = null) {
    const root = this.b.root, sp = vel.length(), dur = (this.o.dur ?? .34) / (1 + sp / Math.max(.3, this.height * 1.6)); let lifted = -1; { /* the body sinks a little to the side whose feet are off the ground, and rises as they come through */ let r = 0, p = 0, up2 = 0; for (const f of this.feet) if (f.t < 1) { lifted = f.grp; const w = Math.sin(Math.PI * f.t); r -= Math.sign(f.rest.x) * w; p += Math.sign(f.rest.z) * w; up2 += w; } const n = Math.max(1, this.feet.length / 2), k = 1 - Math.exp(-dt * 9), a = .045 * (this.o.sway ?? 1); this.sw.r += (r / n * a - this.sw.r) * k; this.sw.p += (p / n * a * .8 - this.sw.p) * k; this.sw.b += (up2 / n * .035 * this.height / this.b.scale * (this.o.sway ?? 1) - this.sw.b) * k; const J = this.b.j.root; if (J) { J.b.position.y = this.y0 + this.sw.b; this.b.turn(J, AX.z, this.sw.r); this.b.turn(J, AX.x, this.sw.p); } } root.updateMatrixWorld(true);
    for (const f of this.feet) {
      if (busy?.has(f.c.name)) { f.set = false; f.q = undefined; continue; } const want = _a.copy(f.rest).applyQuaternion(root.quaternion).add(root.position); if (!f.set) { this.land(r, want.clone(), up, f.at, f.n); f.to.copy(f.at); f.t = 1; f.set = true; }
      if (f.t >= 1) { const e = f.at.distanceTo(want); const lim = this.stride * (sp > .02 ? 1 : .8), must = e > this.stride * 2.1; if ((e > lim && (lifted < 0 || lifted === f.grp)) || must) { f.from.copy(f.at); f.t = 0; lifted = f.grp; const lead = want.clone().addScaledVector(vel, dur * 1.0).addScaledVector(vel, this.stride * .55 / Math.max(sp, .4)); this.land(r, lead, up, f.to, f.n); } }
      if (f.t < 1) { f.t = Math.min(1, f.t + dt / dur); const t = f.t, s = t * t * (3 - 2 * t); f.at.copy(f.from).lerp(f.to, s).addScaledVector(up, Math.sin(Math.PI * Math.pow(t, .8)) * (this.o.lift ?? .35) * this.height); if (f.t >= 1) { f.at.copy(f.to); if (sp > .1) this.onStep?.(f.at); } }
      this.b.reach(f.c, f.at, up); /* a knee that would snap to the other side takes a moment over it */ const J = f.c.j, m = 2.1 * dt / dur + .01; if (!f.q || f.q.length !== J.length) f.q = J.map(j => j.b.quaternion.clone()); else J.forEach((j, i) => { const q = f.q![i], e = q.angleTo(j.b.quaternion); if (e > m && dt < .2) j.b.quaternion.copy(q.slerp(j.b.quaternion, m / e)); else q.copy(j.b.quaternion); });
    }
  }
  /** how high, and how tilted, the feet hold the body */
  mean(o: THREE.Vector3) { o.set(0, 0, 0); let n = 0; for (const f of this.feet) if (f.set) { o.add(f.at); n++; } return n ? o.divideScalar(n) : null; } reset() { for (const f of this.feet) { f.set = false; f.q = undefined; } } get lifted() { return clamp(this.feet.filter(f => f.t < 1).length / Math.max(1, this.feet.length)); } get cycle() { return this.cy; }
}
