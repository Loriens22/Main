import * as THREE from 'three';
import { Model } from '../core/assets';
import { Space, Mover } from '../core/physics';
import { clamp, damp } from '../core/globals';
import { audio } from '../core/audio';
export interface VehSpec { mass: number; k: number; c: number; travel: number; maxSteer: number; force: number; brake: number; top: number; mu: number; steerRear?: boolean; kind: string; cg: number; pitchI?: number; idle?: number; /** share of the weight on the front axle */ front?: number; }
interface Wheel { o: THREE.Object3D; p: THREE.Vector3; r: number; steer: number; drive: number; comp: number; on: boolean; spin: number; vlat: number; slip: number; }
const X = new THREE.Vector3(1, 0, 0), Y = new THREE.Vector3(0, 1, 0);
/** Rigid body on four raycast spring-damper struts with a friction-circle tyre model. Forward is -Z. */
export class Vehicle {
  pos = new THREE.Vector3(); q = new THREE.Quaternion(); vel = new THREE.Vector3(); w = new THREE.Vector3(); wheels: Wheel[] = []; throttle = 0; steer = 0; brake = 0; hand = 0; st = 0; speed = 0; on = false; I = new THREE.Vector3(); seat = new THREE.Vector3(); exit = new THREE.Vector3(); lights = false; fuel = 1; odo = 0; steerObj?: THREE.Object3D; box = new THREE.Box3(); acc = 0; sleep = 0; contact = 0; damage = 0; ground: (x: number, z: number) => number; gear = 1; rpm = 0; surf = 'dirt'; cz = 0; block = 0;
  /** what is drawn: the physics state carried forward to the exact moment of the frame, so that 150 fixed steps a second look even at any frame rate */ rp = new THREE.Vector3(); rq = new THREE.Quaternion(); private p0 = new THREE.Vector3(); private q0 = new THREE.Quaternion(); cab: CabHead;
  constructor(public m: Model, public s: VehSpec, public space: Space, ground: (x: number, z: number) => number) {
    this.cab = new CabHead(this); this.ground = ground; const n = m.nodes; for (const k of ['fl', 'fr', 'rl', 'rr']) { const o = n['A_wheel_' + k]; const b = new THREE.Box3(); o.traverse(c => { const g = (c as THREE.Mesh).geometry; if (g) { g.computeBoundingBox(); b.union(g.boundingBox!); } }); const f = k[0] === 'f'; this.wheels.push({ o, p: o.position.clone(), r: b.max.y, steer: s.steerRear ? (f ? 0 : -1) : (f ? 1 : 0), drive: 1, comp: 0, on: false, spin: 0, vlat: 0, slip: 0 }); }
    { const [a, , c] = this.wheels.map(w => w.p.z); this.cz = c + (a - c) * (s.front ?? .52); }
    this.steerObj = n.A_steer; if (n.P_seat) this.seat.copy(n.P_seat.position); if (n.P_exit) this.exit.copy(n.P_exit.position); m.cols.filter(c => !/_x_|_x$/.test(c.name)).forEach(c => { c.geometry.computeBoundingBox(); this.box.union(c.geometry.boundingBox!); });
    { /* the bodywork is solid for people and for other machines */ const L = m.cols.filter(c => /_x_/.test(c.name)); if (L.length) this.solid.push(space.addMoverMesh(m.root, L, m.home || m.root)); for (const [k, q] of Object.entries(m.shapes)) if (!/wheel|steer/.test(k) && n[k]) this.solid.push(space.addMoverMesh(n[k], q, q.parent!)); } const d = this.box.getSize(new THREE.Vector3()); this.I.set((d.y * d.y + d.z * d.z), (d.x * d.x + d.z * d.z), (d.x * d.x + d.y * d.y)).multiplyScalar(s.mass / 12);
  }
  /** seconds the driver's door still stands open, and how far it is */ private dT = 0; private dK = 0; doorOpen(s: number) { this.dT = s; }
  private doorTick(dt: number) { const o = this.m.nodes.A_door_l; if (!o) return; const to = this.dT > 0 ? 1 : 0; if (this.dT > 0) this.dT -= dt; else if (this.dK <= 0) return; const was = this.dK; this.dK = clamp(this.dK + clamp((to - this.dK) * 7, -2.6, 2.6) * dt); if (!to && this.dK < .02) { this.dK = 0; if (was) audio.play('cardoor', .55); } o.rotation.y = -this.dK * 1.15 * (o.userData.open ?? 1); }
  /** own shapes, switched off while the machine itself is feeling for walls */ solid: Mover[] = [];
  place(x: number, z: number, yaw: number) { this.pos.set(x, this.ground(x, z) + .02, z); const e = 1.2, h = this.ground; const f = new THREE.Vector3(-Math.sin(yaw), 0, -Math.cos(yaw)); const n = new THREE.Vector3(h(x - e, z) - h(x + e, z), 2 * e, h(x, z - e) - h(x, z + e)).normalize(); this.q.setFromUnitVectors(Y, n).multiply(new THREE.Quaternion().setFromAxisAngle(Y, yaw)); void f; this.vel.set(0, 0, 0); this.w.set(0, 0, 0); this.sleep = 0; this.acc = 0; this.p0.copy(this.pos); this.q0.copy(this.q); this.sync(1); this.cab.reset(); }
  get yaw() { const f = new THREE.Vector3(0, 0, -1).applyQuaternion(this.q); return Math.atan2(-f.x, -f.z); }
  sync(k = clamp(this.acc * 150)) { this.rp.lerpVectors(this.p0, this.pos, k); this.rq.slerpQuaternions(this.q0, this.q, k); this.m.root.position.copy(this.rp); this.m.root.quaternion.copy(this.rq); }
  update(dt: number) {
    const s = this.s; if (!this.on && Math.abs(this.speed) < .05 && this.vel.lengthSq() < .004 && this.w.lengthSq() < .004) { this.sleep += dt; if (this.sleep > 1) { this.anim(dt); return; } } else this.sleep = 0;
    this.st = damp(this.st, this.steer * s.maxSteer * (1 / (1 + Math.max(0, Math.abs(this.speed) - 5) * .075)), 5, dt); this.acc = Math.min(.1, this.acc + dt); const h = 1 / 150; for (const m of this.solid) m.on = false; while (this.acc >= h) { this.p0.copy(this.pos); this.q0.copy(this.q); this.step(h); this.acc -= h; } for (const m of this.solid) m.on = true; this.anim(dt); this.sync(); this.cab.update(dt);
  }
  private step(h: number) {
    const s = this.s, R = new THREE.Matrix4().makeRotationFromQuaternion(this.q), up = new THREE.Vector3(0, 1, 0).applyMatrix4(R), F = new THREE.Vector3(0, -9.81 * s.mass, 0), T = new THREE.Vector3(), cg = new THREE.Vector3(0, s.cg, this.cz).applyMatrix4(R).add(this.pos); const fw = new THREE.Vector3(0, 0, -1).applyMatrix4(R), vf = this.vel.dot(fw); this.speed = vf; this.contact = 0; const on = this.on;
    const drv = this.wheels.length; const pw = on ? this.throttle * s.force * clamp(1.15 - Math.abs(vf) / s.top * (this.throttle * vf < 0 ? 0 : 1), 0, 1) : 0;
    for (const w of this.wheels) {
      const a = w.p.clone(); a.y += s.travel; const wp = a.applyMatrix4(R).add(this.pos); const gy = this.ground(wp.x, wp.z); let dist = (wp.y - gy) * up.y; if (this.space.bvhs.length) { const hh = this.space.raycast(wp.clone().addScaledVector(up, .3), up.clone().negate(), w.r + s.travel * 2 + .3); if (hh && !hh.mover && hh.dist - .3 < dist && hh.dist - .3 > w.r * .45 && hh.normal.y > .5) dist = hh.dist - .3; /* anything taller than half a wheel is a wall, not a road */ } if (up.y < .2) dist = 1e3; // on its side or roof: tyres carry nothing
      const L = s.travel + w.r, comp = clamp(L + s.travel * .5 - dist, 0, s.travel * 2.2); const cv = (comp - w.comp) / h; w.comp = comp; w.on = comp > 0; if (!w.on) { w.slip = 0; continue; } this.contact++;
      let N = s.k * comp + s.c * clamp(cv, -4, 4) + (comp > s.travel * 1.9 ? (comp - s.travel * 1.9) * s.k * 6 : 0); N = Math.max(0, N); const e = 1.2, n = new THREE.Vector3(this.ground(wp.x - e, wp.z) - this.ground(wp.x + e, wp.z), 2 * e, this.ground(wp.x, wp.z - e) - this.ground(wp.x, wp.z + e)).normalize(); const cp = wp.clone().addScaledVector(up, -dist), r = cp.clone().sub(cg), v = this.vel.clone().add(this.w.clone().cross(r));
      const an = this.st * w.steer, d = fw.clone().applyAxisAngle(up, an); d.addScaledVector(n, -d.dot(n)).normalize(); const lat = new THREE.Vector3().crossVectors(d, n); const vl = v.dot(lat), vd = v.dot(d); const share = s.mass / 4; let fl = clamp(-vl * share * 14, -N * s.mu, N * s.mu); let fd = pw / drv - vd * 9 - Math.sign(vd) * Math.min(Math.abs(vd) * 40, N * .018); const bk = Math.max(this.brake, on ? 0 : .5, w.p.z > 0 ? this.hand : 0); if (bk > 0) fd += clamp(-vd * share * 20, -s.brake * bk / 4, s.brake * bk / 4); const lim = N * s.mu, m = Math.hypot(fl, fd); w.slip = m > lim ? m / lim - 1 : 0; if (m > lim) { fl *= lim / m; fd *= lim / m; } w.vlat = vl; w.spin += vd / w.r * h * -1;
      const f = n.clone().multiplyScalar(N).addScaledVector(lat, fl).addScaledVector(d, fd); F.add(f); T.add(r.cross(f));
    }
    F.addScaledVector(this.vel, -this.vel.length() * .55 - 1.5); this.vel.addScaledVector(F, h / s.mass); const iq = this.q.clone().invert(); const tl = T.applyQuaternion(iq), wl = this.w.clone().applyQuaternion(iq); wl.x += tl.x / this.I.x * h; wl.y += tl.y / this.I.y * h; wl.z += tl.z / this.I.z * h; wl.multiplyScalar(1 - .6 * h); this.w.copy(wl.applyQuaternion(this.q)); if (this.contact >= 3 && !this.throttle && Math.abs(vf) < .12 && this.vel.length() < .15) { this.vel.multiplyScalar(.96); this.w.multiplyScalar(.96); }
    const ncg = cg.addScaledVector(this.vel, h); const wm = this.w.length(); if (wm > 1e-6) this.q.premultiply(new THREE.Quaternion().setFromAxisAngle(this.w.clone().multiplyScalar(1 / wm), wm * h)).normalize(); this.pos.copy(ncg).sub(new THREE.Vector3(0, s.cg, this.cz).applyQuaternion(this.q)); this.odo += Math.abs(vf) * h;
    this.collide();
  }
  private col = 0; private collide() {
    if (++this.col % 3) return; const b = this.box, u = new THREE.Vector3(0, 1, 0).applyQuaternion(this.q), o = new THREE.Vector3(); for (const sx of [-1, 1]) for (const z of [b.min.z + .35, 0, b.max.z - .35]) { const p = new THREE.Vector3(sx > 0 ? b.max.x - .35 : b.min.x + .35, b.min.y + .25, z).applyQuaternion(this.q).add(this.pos), p0 = p.clone(); const g = this.space.ground; this.space.ground = null; const hit = this.space.capsule(p, u, .35, Math.max(.75, (b.max.y - b.min.y) * .55), o); this.space.ground = g; if (hit) { const d = p.sub(p0); if (Math.abs(d.y) > d.length() * .8) continue; d.y = 0; const l = d.length(); if (l < 1e-4) continue; this.pos.add(d); d.multiplyScalar(1 / l); const vn = this.vel.dot(d); if (vn < 0) { this.vel.addScaledVector(d, -vn * 1.15); const imp = -vn; if (imp > 1.2) { audio.play('crash', clamp(imp / 9, .15, 1)); this.damage = clamp(this.damage + imp * .012); } const r = p0.sub(this.pos); this.w.y += (r.z * d.x - r.x * d.z) * imp * .08; } } }
    const gy = this.ground(this.pos.x, this.pos.z); if (this.pos.y < gy - .6) { this.pos.y = gy; if (this.vel.y < 0) this.vel.y *= -.1; this.vel.x *= .97; this.vel.z *= .97; this.w.multiplyScalar(.96); } const up = u; if (up.y < .25 && this.vel.length() < .6) { const y = this.yaw; this.place(this.pos.x, this.pos.z, y); }
  }
  anim(dt: number) {
    this.doorTick(dt);
    for (const w of this.wheels) { w.o.position.set(w.p.x, w.p.y + clamp(w.comp - this.s.travel * .75, -this.s.travel, this.s.travel), w.p.z); w.o.rotation.set(0, 0, 0); w.o.rotateY(this.st * w.steer); w.o.rotateX(w.spin); } if (this.steerObj) this.steerObj.rotation.set(0, 0, 0), this.steerObj.rotateOnAxis(this.steerAxis, -this.st * 7);
    const top = this.s.top, v = Math.abs(this.speed), ng = 5, g = clamp(Math.floor(v / top * ng) + 1, 1, ng); this.gear = g; const lo = (g - 1) / ng * top, r = (v - lo * .55) / (top / ng * 1.2); this.rpm = damp(this.rpm, this.on ? clamp(.16 + r * .55 + Math.abs(this.throttle) * .22) : 0, 6, dt);
  }
  steerAxis = new THREE.Vector3(0, .5, .86).normalize();
  wheelSurface() { return this.wheels.reduce((a, w) => a + (w.on ? 1 : 0), 0) / 4; }
}
void X;
/** The driver's head. It rides with the cab, leans a few centimetres against braking and cornering, and lets the neck soak up the quick pitching and rolling, as a person's does */
export class CabHead {
  off = new THREE.Vector3(); private ov = new THREE.Vector3(); private v0 = new THREE.Vector3(); private a = new THREE.Vector3(); private tilt = new THREE.Vector2(); private look = 0; private fresh = true; q = new THREE.Quaternion();
  constructor(private v: Vehicle) { }
  reset() { this.fresh = true; this.off.set(0, 0, 0); this.ov.set(0, 0, 0); this.a.set(0, 0, 0); this.look = 0; }
  update(dt: number) {
    if (dt <= 0) return; const v = this.v, e = new THREE.Euler().setFromQuaternion(v.rq, 'YXZ'); if (this.fresh) { this.fresh = false; this.v0.copy(v.vel); this.tilt.set(e.x, e.z); }
    const now = v.vel.clone().sub(this.v0).multiplyScalar(1 / dt).applyQuaternion(v.rq.clone().invert()); this.v0.copy(v.vel); if (now.length() > 60) now.setLength(60); this.a.lerp(now, 1 - Math.exp(-dt * 7));
    const to = new THREE.Vector3(clamp(-this.a.x * .0075, -.06, .06), clamp(-this.a.y * .003, -.02, .02), clamp(-this.a.z * .008, -.05, .07)); const w = 9; this.ov.addScaledVector(to.sub(this.off), w * w * dt).multiplyScalar(1 / (1 + 2 * w * dt)); this.off.addScaledVector(this.ov, dt);
    const k = 1 - Math.exp(-dt * 5); this.tilt.x += (e.x - this.tilt.x) * k; this.tilt.y += (e.z - this.tilt.y) * k; const s = Math.abs(v.speed); this.look = damp(this.look, clamp(v.st * 1.1, -.3, .3) * clamp(s / 6) * (v.speed < -.5 ? 0 : 1), 2.6, dt);
    /* slow slopes come through whole, quick rocking by a third */ const px = this.tilt.x + (e.x - this.tilt.x) * .35, rz = (this.tilt.y + (e.z - this.tilt.y) * .35) * .55; this.q.setFromEuler(new THREE.Euler(px, e.y + this.look, rz, 'YXZ'));
  }
  eye(seat: THREE.Vector3, o: THREE.Vector3) { return o.copy(seat).add(this.off).applyQuaternion(this.v.rq).add(this.v.rp); }
}
/** pure-pursuit controller used by every autonomous machine */
export class Pilot {
  path: THREE.Vector2[] = []; i = 0; done = true; speed = 3; look = 5; loop = false; rev = false; tol = 2.4; /** stuck timer, reversing timer, reversing lock */ jam = 0; back = 0; side = 1; tries = 0; replan: (() => void) | null = null;
  constructor(public v: Vehicle) { }
  go(p: THREE.Vector2[], speed: number, loop = false) { this.path = p; this.i = 0; this.done = !p.length; this.speed = speed; this.loop = loop; this.jam = this.back = this.tries = 0; this.v.on = true; }
  stop() { this.path = []; this.done = true; this.v.throttle = 0; this.v.brake = 1; }
  update(dt: number, obst: (p: THREE.Vector3, f: THREE.Vector3) => number) {
    const v = this.v; if (this.done || !this.path.length) { v.throttle = 0; v.brake = 1; v.steer *= .9; return; } const p = new THREE.Vector2(v.pos.x, v.pos.z); let t = this.path[this.i]; while (p.distanceTo(t) < Math.max(this.tol, this.look * .75)) { this.i++; if (this.i >= this.path.length) { if (this.loop) this.i = 0; else { this.done = true; v.throttle = 0; v.brake = 1; return; } } t = this.path[this.i]; if (p.distanceTo(t) > this.look) break; }
    const y = v.yaw, dx = t.x - p.x, dz = t.y - p.y, lx = dx * Math.cos(y) - dz * Math.sin(y), lz = -(dx * Math.sin(y) + dz * Math.cos(y)), ang = Math.atan2(lx, lz); v.steer = clamp(-ang * 1.9 / v.s.maxSteer * .8, -1, 1); let want = this.speed * clamp(1.15 - Math.abs(ang) * 1.1, .28, 1); const last = this.i === this.path.length - 1 && !this.loop; if (last) want = Math.min(want, Math.hypot(dx, dz) * .5 + .3); const f = new THREE.Vector3(-Math.sin(y), 0, -Math.cos(y)); want = Math.min(want, obst(v.pos, f)); if (this.back > 0) { this.back -= dt; v.steer = this.side; const w = this.back > .4 ? -1.6 : 0; v.throttle = clamp((w - v.speed) * .9, -1, 1) * (w ? 1 : 0); v.brake = w ? 0 : 1; if (this.back <= 0) { this.jam = 0; this.replan?.(); } return; } const wall = want < 0; want = Math.max(0, want); if ((wall || want > .3) && Math.abs(v.speed) < .25) this.jam += dt; else if (v.speed > .6) this.jam = Math.max(0, this.jam - dt * 2); if (this.jam > 2.2) { this.back = 3.4; this.jam = 0; this.side = v.steer > 0 ? -1 : 1; this.tries++; if (this.tries > 5) { this.tries = 0; this.i = Math.min(this.i + 1, this.path.length - 1); } } const e = want - v.speed; v.throttle = clamp(e * .7, 0, 1) * (want > .05 ? 1 : 0); v.brake = e < -.4 || want < .05 ? clamp(-e * .5 + (want < .05 ? 1 : 0)) : 0;
  }
}
