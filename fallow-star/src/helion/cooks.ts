import * as THREE from 'three';
import { audio } from '../core/audio';
import { clamp } from '../core/globals';
import { bits, type Bit } from './lots';
/** The jointed arms of the city's kitchens and workshops. Blender (ht.py, arm and arm_part) leaves the post standing in the house and gives three links, AR0 upper arm, AR1 fore arm, AR2 the head with its three tools;
 *  here they get work to do: from pan to pan, from the belt to the counter, and a wave for whoever waves first. */
const L1 = .52, L2 = .46, /** from the wrist to the tips of the tools */ TIP = .27, M4 = () => new THREE.Matrix4(), RX = (a: number) => M4().makeRotationZ(-a);
type Pose = [number, number, number, number]; /** a place to go to: yaw, distance from the post, height of the tips, how long one stays, radius of the stirring */ type Aim = [number, number, number, number, number];
export type Mode = 'hob' | 'pass' | 'near' | 'show';
const WORK: Record<Exclude<Mode, 'show'>, Aim[]> = {
  hob: [[-.46, .90, .985, 3.2, .055], [0, .84, .985, 2.4, .05], [.46, .90, .985, 3.6, .06], [Math.PI - .32, .90, .93, 1.0, 0], [.18, .84, 1.00, 2.0, .04], [Math.PI + .30, .90, .93, 1.1, 0]],
  pass: [[Math.PI - .34, .86, .93, .9, 0], [-.42, .84, 1.17, 1.3, .012], [Math.PI + .34, .86, .93, .9, 0], [.38, .84, 1.17, 1.5, .012], [0, .62, 1.24, .7, 0]],
  near: [[-.62, .46, .12, 2.6, .05], [.10, .40, .12, 2.2, .045], [.72, .48, .12, 3.0, .05], [0, .55, .30, .8, 0]],
};
/** the joints that bring the tips to a place, tools hanging straight down. s, e from upright, w bends the head back */
export function reach(h: number, yaw: number, r: number, z: number): Pose { const dz = z + TIP - (h + .08), D = Math.min(L1 + L2 - .012, Math.max(.12, Math.hypot(r, dz))), g = Math.atan2(r, dz), a = Math.acos(clamp((L1 * L1 + D * D - L2 * L2) / (2 * L1 * D), -1, 1)), s = g - a, t = Math.atan2(D * Math.sin(g) - L1 * Math.sin(s), D * Math.cos(g) - L1 * Math.cos(s)); return [yaw, s, t - s, Math.PI - t]; }
interface Arm { m: THREE.Matrix4; c: THREE.Vector3; a: number; h: number; mode: Mode; q: Pose; from: Pose; to: Pose; k: number; u: number; T: number; stay: number; stir: number; aim: Aim; wave: number; off: number }
const near = (a: number, b: number) => { let d = (b - a) % (2 * Math.PI); if (d > Math.PI) d -= 2 * Math.PI; if (d < -Math.PI) d += 2 * Math.PI; return a + d; };
export class Cooks {
  arms: Arm[] = []; private im: { m: THREE.InstancedMesh; k: number }[] = []; private busy = 0;
  constructor(parent: THREE.Object3D, nodes: Record<string, THREE.Object3D>, L: { m: THREE.Matrix4; h: number; mode: Mode }[], private id = 'cooks') {
    this.arms = L.map((l, i) => { const q: Pose = [0, .3, 1.2, 1.4]; return { ...l, c: new THREE.Vector3().setFromMatrixPosition(l.m), a: i, q, from: [...q] as Pose, to: [...q] as Pose, k: i % 3, u: 1, T: 1, stay: .3 + i * .37 % 1.4, stir: 0, aim: [0, .5, 1, 1, 0], wave: 0, off: i * 1.7 }; });
    for (let k = 0; k < 3; k++) for (const b of bits(nodes[`AR${k}_0`]) as Bit[]) { const m = new THREE.InstancedMesh(b.geo, b.mat, Math.max(1, L.length)); m.frustumCulled = false; m.castShadow = m.receiveShadow = true; m.matrixAutoUpdate = false; parent.add(m); this.im.push({ m, k }); } this.put();
  }
  /** everybody who hears the question puts a hand up */ wave() { this.arms.forEach((a, i) => { if (a.mode !== 'show') a.wave = 3.4 + (i % 4) * .22; }); audio.one('note', .16, { r: 1.5 }); audio.one('note', .14, { r: 1.9, t: .2 }); }
  private next(a: Arm) {
    a.from = [...a.q] as Pose; a.u = 0; if (a.mode === 'show') { const r = (n: number) => Math.sin(a.k * 12.9898 + n * 78.233 + a.off) * .5 + .5; a.k++; a.to = [a.q[0] + (r(1) - .5) * 2.2, .1 + r(2) * .7, .3 + r(3) * 1.2, -.4 + r(4) * 1.4]; a.T = 1.4 + r(5); a.stay = .4 + r(6); a.stir = 0; return; }
    const W = WORK[a.mode]; a.k = (a.k + 1) % W.length; const w = a.aim = W[a.k]; a.to = reach(a.h, w[0], w[1], w[2]); a.to[0] = near(a.q[0], a.to[0]); a.T = Math.max(.55, Math.max(Math.abs(a.to[0] - a.q[0]) / 2.1, Math.abs(a.to[1] - a.q[1]) / 1.9, Math.abs(a.to[2] - a.q[2]) / 2.2) + .25); a.stay = w[3]; a.stir = 0;
  }
  update(dt: number, eye: THREE.Vector3 | null, face: THREE.Vector3 | null = eye) {
    if (!eye || !this.arms.length) return; let d = 1e9; for (const a of this.arms) d = Math.min(d, a.c.distanceTo(eye)); const on = d < 70; for (const i of this.im) i.m.visible = on; if (!on) { if (this.busy) { this.busy = 0; audio.set(this.id, 'motorhum', 0, 1, 'robots'); } return; } let v = 0;
    for (const a of this.arms) {
      const q0 = [...a.q]; if (a.wave > 0) { a.wave -= dt; const t = a.wave, p = _v.copy(face || eye).applyMatrix4(_i.copy(a.m).invert()), yaw = near(a.q[0], Math.atan2(-p.z, p.x)), K = 1 - Math.exp(-dt * 5), up: Pose = [yaw, .16, .20 + .05 * Math.sin(t * 9), .55 * Math.sin(t * 9)]; for (let i = 0; i < 4; i++) a.q[i] += (up[i] - a.q[i]) * K; if (a.wave <= 0) { a.u = 1; a.stay = 0; } }
      else if (a.u < 1) { a.u = Math.min(1, a.u + dt / a.T); const u = a.u, e = u * u * u * (u * (u * 6 - 15) + 10); for (let i = 0; i < 4; i++) a.q[i] = a.from[i] + (a.to[i] - a.from[i]) * e; /* over the edge, not through it: the elbow lifts on the way */ if (a.mode !== 'show') { const l = Math.sin(e * Math.PI) * .30; a.q[1] -= l; a.q[3] += l; } }
      else if (a.stay > 0) { a.stay -= dt; a.stir += dt; const w = a.aim; if (a.mode !== 'show' && w[4]) { const k = Math.min(1, a.stir * 2, a.stay * 2 + .001), t = a.stir * 5.2, x = w[1] + Math.cos(t) * w[4] * k, y = Math.sin(t) * w[4] * k, p = reach(a.h, near(a.q[0], w[0] + Math.atan2(y, x)), x, w[2]); for (let i = 0; i < 4; i++) a.q[i] += (p[i] - a.q[i]) * (1 - Math.exp(-dt * 14)); } } else this.next(a);
      for (let i = 0; i < 4; i++) v = Math.max(v, Math.abs(a.q[i] - q0[i]) / Math.max(dt, 1e-3));
    }
    this.busy += (Math.min(1, v / 2) - this.busy) * (1 - Math.exp(-dt * 8)); const nearBy = clamp(1 - d / 14); audio.set(this.id, 'motorhum', this.busy * nearBy * nearBy * .05, .9 + this.busy * .35, 'robots'); this.put();
  }
  private put() { this.arms.forEach((a, i) => { const [y, s, e, w] = a.q; _a.copy(a.m).multiply(_b.makeRotationY(y)).multiply(_b.makeTranslation(0, a.h + .08, 0)).multiply(RX(s)); const M = [_a.clone(), _a.multiply(_b.makeTranslation(0, L1, 0)).multiply(RX(e)).clone(), _a.multiply(_b.makeTranslation(0, L2, 0)).multiply(RX(w)).clone()]; for (const j of this.im) j.m.setMatrixAt(i, M[j.k]); }); for (const j of this.im) j.m.instanceMatrix.needsUpdate = true; }
  /** where the tips of a pair of tools are, for the tests: axes of the building */ tip(i: number) { const a = this.arms[i], [y, s, e, w] = a.q; return new THREE.Vector3(0, TIP, 0).applyMatrix4(M4().copy(a.m).multiply(M4().makeRotationY(y)).multiply(M4().makeTranslation(0, a.h + .08, 0)).multiply(RX(s)).multiply(M4().makeTranslation(0, L1, 0)).multiply(RX(e)).multiply(M4().makeTranslation(0, L2, 0)).multiply(RX(w))); }
  dispose() { for (const i of this.im) { i.m.removeFromParent(); i.m.dispose(); } audio.set(this.id, 'motorhum', 0, 1, 'robots'); }
}
const _a = M4(), _b = M4(), _i = M4(), _v = new THREE.Vector3();
