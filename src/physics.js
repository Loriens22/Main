// Rapier world: static level mesh, player controller, doors, loose props and joint-driven ragdolls.
import RAPIER from '@dimforge/rapier3d-compat'; import * as THREE from 'three';
const G = (member, filter) => (member << 16) | filter, ST = 1, AC = 2, PR = 4, VE = 8, RG = 16; const v = new THREE.Vector3(), v2 = new THREE.Vector3(), q = new THREE.Quaternion(), q2 = new THREE.Quaternion(), q3 = new THREE.Quaternion();
export class Physics {
  static async init() { await RAPIER.init(); }
  constructor() { this.w = new RAPIER.World({ x: 0, y: -9.81, z: 0 }); this.w.timestep = 1 / 60; this.acc = 0; this.props = new Set(); this.rags = new Set(); this.ev = new RAPIER.EventQueue(true); this.onHit = new Map(); }
  addMesh(P, T, tr) { const b = this.w.createRigidBody(RAPIER.RigidBodyDesc.fixed()); const c = this.w.createCollider(RAPIER.ColliderDesc.trimesh(P, T).setFriction(.8).setCollisionGroups(G(ST, 0xffff)), b); this.static = c; return c; }
  addBox(c, h, yaw = 0, o = {}) { const b = this.w.createRigidBody((o.kin ? RAPIER.RigidBodyDesc.kinematicPositionBased() : RAPIER.RigidBodyDesc.fixed()).setTranslation(...c).setRotation(q.setFromAxisAngle(v.set(0, 1, 0), yaw))); const k = this.w.createCollider(RAPIER.ColliderDesc.cuboid(...h).setFriction(.5).setCollisionGroups(G(o.g || VE, 0xffff)), b); return { b, c: k }; }
  removeBody(x) { if (x?.b && this.w.getRigidBody(x.b.handle)) this.w.removeRigidBody(x.b); }
  player(p, r = .27, h = 1.55) { if (this.pl) this.w.removeRigidBody(this.pl.b); const b = this.w.createRigidBody(RAPIER.RigidBodyDesc.kinematicPositionBased().setTranslation(p.x, p.y + h / 2 + .02, p.z)), c = this.w.createCollider(RAPIER.ColliderDesc.capsule(h / 2 - r, r).setCollisionGroups(G(AC, ST | VE | PR)), b); if (!this.kcc) { const k = this.kcc = this.w.createCharacterController(.02); k.setMaxSlopeClimbAngle(.95); k.setMinSlopeSlideAngle(1.1); k.enableAutostep(.34, .12, false); k.enableSnapToGround(.32); k.setApplyImpulsesToDynamicBodies(true); k.setCharacterMass(70); } this.pl = { b, c, h, r }; }
  dropPlayer() { if (this.pl) { this.w.removeRigidBody(this.pl.b); this.pl = null; } }
  // moves the player capsule, returns { x, y, z, grounded }
  move(pos, d) { const P = this.pl, k = this.kcc; P.b.setTranslation({ x: pos.x, y: pos.y + P.h / 2 + .02, z: pos.z }, true); this.w.propagateModifiedBodyPositionsToColliders?.(); k.computeColliderMovement(P.c, d, RAPIER.QueryFilterFlags.EXCLUDE_SENSORS, G(AC, ST | VE | PR)); const m = k.computedMovement(); const n = { x: pos.x + m.x, y: pos.y + m.y, z: pos.z + m.z, grounded: k.computedGrounded() }; P.b.setNextKinematicTranslation({ x: n.x, y: n.y + P.h / 2 + .02, z: n.z }); return n; }
  ray(o, d, max, g = ST | VE) { const h = this.w.castRay(new RAPIER.Ray(o, d), max, true, undefined, G(0xffff, g)); return h ? h.timeOfImpact : null; }
  sphere(o, d, max, r = .16, g = ST) { const h = this.w.castShape(o, { x: 0, y: 0, z: 0, w: 1 }, d, new RAPIER.Ball(r), 0, max, true, undefined, G(0xffff, g)); return h ? h.time_of_impact ?? h.toi : null; }
  groundRay(x, z, y, up = .6, down = 3) { const t = this.ray({ x, y: y + up, z }, { x: 0, y: -1, z: 0 }, up + down, ST); return t === null ? null : y + up - t; }
  los(a, b) { v.copy(b).sub(a); const L = v.length(); if (L < .05) return true; v.divideScalar(L); const t = this.ray(a, v, L - .05, ST); return t === null; }
  prop(o, half, opt = {}) {   // dynamic body driving an Object3D that lives directly in the scene
    o.updateWorldMatrix(true, false); o.getWorldPosition(v); o.getWorldQuaternion(q); const c = opt.off || [0, 0, 0]; const b = this.w.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(v.x, v.y, v.z).setRotation(q).setCcdEnabled(!!opt.ccd).setLinearDamping(opt.ld ?? .1).setAngularDamping(opt.ad ?? .4)); const d = opt.ball ? RAPIER.ColliderDesc.ball(half) : RAPIER.ColliderDesc.cuboid(...half); d.setTranslation(...c).setDensity(opt.den ?? 200).setFriction(opt.fr ?? .7).setRestitution(opt.re ?? .15).setCollisionGroups(G(PR, ST | VE | PR | (opt.ac ? AC : 0))); if (opt.hit) d.setActiveEvents(RAPIER.ActiveEvents.COLLISION_EVENTS); const col = this.w.createCollider(d, b); const x = { b, c: col, o, life: opt.life ?? 1e9, hit: opt.hit, n: 0 }; if (opt.v) b.setLinvel({ x: opt.v[0], y: opt.v[1], z: opt.v[2] }, true); if (opt.w) b.setAngvel({ x: opt.w[0], y: opt.w[1], z: opt.w[2] }, true); if (opt.hit) this.onHit.set(col.handle, x); this.props.add(x); return x;
  }
  dropProp(x, hide) { if (!this.props.delete(x)) return; this.onHit.delete(x.c.handle); this.w.removeRigidBody(x.b); if (hide) x.o.removeFromParent(); }
  step(dt) {
    // the step follows the frame, so bodies move evenly at any refresh rate and in slow motion
    this.acc = Math.min(this.acc + dt, .1); const n = this.acc < 1 / 400 ? 0 : Math.max(1, Math.ceil(this.acc * 60 - .1)); this.w.timestep = n ? this.acc / n : 1 / 60; if (n) this.acc = 0; for (let i = 0; i < n; i++) { this.w.step(this.ev); this.ev.drainCollisionEvents((a, b, s) => { if (!s) return; for (const h of [a, b]) { const x = this.onHit.get(h); if (x) { x.n++; const L = x.b.linvel(); x.hit(x, Math.hypot(L.x, L.y, L.z)); } } }); }
    for (const x of this.props) { const t = x.b.translation(), r = x.b.rotation(); x.o.position.set(t.x, t.y, t.z); x.o.quaternion.set(r.x, r.y, r.z, r.w); if ((x.life -= dt) < 0 || t.y < -30) this.dropProp(x, true); } for (const r of this.rags) r.t += dt;
  }
  ragdoll(actor, imp = [0, 0, 0], spin = 0) { if (this.rags.size > 5) { const o = [...this.rags].sort((a, b) => b.t - a.t)[0]; o.actor.endRag(0); } return new Ragdoll(this, actor, imp, spin); }
  dispose() { for (const r of [...this.rags]) r.free(); this.w.free(); }
}
// [body, bone, child-end bone, radius, parent body, joint kind]
const RB = [['pel', 'hips', 'chest', .13], ['che', 'chest2', 'neck', .15, 'pel', 's'], ['hea', 'head', null, .11, 'che', 's'], ['uaL', 'armL', 'foreL', .05, 'che', 's'], ['faL', 'foreL', 'handL', .045, 'uaL', 'e'], ['uaR', 'armR', 'foreR', .05, 'che', 's'], ['faR', 'foreR', 'handR', .045, 'uaR', 'e'], ['thL', 'thighL', 'shinL', .075, 'pel', 's'], ['shL', 'shinL', 'footL', .055, 'thL', 'k'], ['thR', 'thighR', 'shinR', .075, 'pel', 's'], ['shR', 'shinR', 'footR', .055, 'thR', 'k']];
class Ragdoll {
  constructor(ph, a, imp, spin) {
    this.ph = ph; this.actor = a; this.t = 0; this.B = {}; const w = ph.w; a.o.updateMatrixWorld(true); a.halt(); const pos = n => a.b[n].getWorldPosition(new THREE.Vector3()); const den = 985;
    for (const [k, bn, ch, r, par, jt] of RB) {
      const p = pos(bn), e = ch ? pos(ch) : p.clone().add(v.set(0, .16 * a.scale, .02).applyQuaternion(a.b[bn].getWorldQuaternion(q))); a.b[bn].getWorldQuaternion(q); const iq = q.clone().invert(), le = e.clone().sub(p).applyQuaternion(iq), L = le.length(), mid = le.clone().multiplyScalar(.5), dir = le.clone().normalize(); q2.setFromUnitVectors(v.set(0, 1, 0), dir); const rr = r * a.scale;
      const b = w.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(p.x, Math.max(p.y, a.pos.y + rr), p.z).setRotation(q).setLinearDamping(.25).setAngularDamping(k[0] === 'f' || k[0] === 's' ? 2.4 : 3.2).setCcdEnabled(k === 'pel')); w.createCollider(RAPIER.ColliderDesc.capsule(Math.max(.01, L / 2 - rr * .5), rr).setTranslation(mid.x, mid.y, mid.z).setRotation(q2).setDensity(den).setFriction(.75).setRestitution(.12).setCollisionGroups(G(RG, ST | VE | PR)), b); this.B[k] = { b, bn, p, q: q.clone() };
      b.setLinvel({ x: imp[0] * (.85 + Math.random() * .3), y: imp[1], z: imp[2] * (.85 + Math.random() * .3) }, true); b.setAngvel({ x: imp[2] * spin, y: (Math.random() - .5) * 3, z: -imp[0] * spin }, true);
      if (par) { const P = this.B[par], a1 = p.clone().sub(P.p).applyQuaternion(P.q.clone().invert()); let jd; if (jt === 's') jd = RAPIER.JointData.spherical(a1, { x: 0, y: 0, z: 0 }); else { const ax = jt === 'k' ? { x: 1, y: 0, z: 0 } : (() => { const u = pos(ch).sub(p).applyQuaternion(iq).normalize(); return v2.set(u.z, 0, -u.x).normalize().clone(); })(); jd = RAPIER.JointData.revolute(a1, { x: 0, y: 0, z: 0 }, ax); jd.limitsEnabled = true; jd.limits = jt === 'k' ? [-.05, 2.3] : [-2.3, .15]; } w.createImpulseJoint(jd, P.b, b, true); }
    }
    ph.rags.add(this); a.rag = this;
  }
  get speed() { const l = this.B.pel.b.linvel(); return Math.hypot(l.x, l.y, l.z); }
  push(x, y, z) { for (const k in this.B) { const b = this.B[k].b, l = b.linvel(); b.setLinvel({ x: l.x + x, y: l.y + y, z: l.z + z }, true); } }
  write(a) {
    const P = this.B.pel, t = P.b.translation(), r = P.b.rotation(); a.pos.set(t.x, a.pos.y, t.z); const g = a.ragGround?.(t.x, t.z, t.y); a.pos.y = g ?? t.y - .2; a.o.rotation.y = a.yaw; for (let i = 0; i < 22; i++) a.bone[i].quaternion.set(a.P[i * 4], a.P[i * 4 + 1], a.P[i * 4 + 2], a.P[i * 4 + 3]); a.o.updateMatrixWorld(true); const H = a.b.hips; H.position.copy(v.set(t.x, t.y, t.z)); H.parent.worldToLocal(H.position);
    for (const [k, bn] of RB) { const x = this.B[k], b = a.b[bn], w = x.b.rotation(); q.set(w.x, w.y, w.z, w.w); b.parent.getWorldQuaternion(q3).invert(); b.quaternion.copy(q3.multiply(q)); b.updateMatrixWorld(true); }
    a.expr(.016, a.lod === 0);
  }
  free() { if (!this.ph.rags.delete(this)) return; for (const k in this.B) this.ph.w.removeRigidBody(this.B[k].b); this.actor.rag = null; }
}
export { RAPIER };
