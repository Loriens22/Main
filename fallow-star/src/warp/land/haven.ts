import * as THREE from 'three';
import type { Game } from '../../game/game';
import type { Surface } from '../../space/surface';
import { Door, Airlock } from '../../game/things';
import { audio } from '../../core/audio';
import { clamp, damp } from '../../core/globals';
import { REFUGE } from './vespmap';
import type { Station } from './station';
import { VOICE } from './keravox';
/** A SEALED SHELTER. Two doors that are never open together, a lamp that is always on, warm water, a place to lie down. Nothing on Vespera has ever got into one */
type V3 = THREE.Vector3; const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0), _a = V();
export class Haven {
  outer!: Door; inner!: Door; lock!: Airlock; private fan: THREE.Object3D | null = null; at = V(); yaw = 0; o!: THREE.Object3D; /** ash still in the lock, 0..1 */ ash = 0; private li: { l: any; k: number }[] = []; private hiss = 0; ok = false; visits = 0; private was = false;
  constructor(public g: Game, public s: Surface, public q: typeof REFUGE[number]) { }
  /** a place in the shelter's own axes: x to the right as one comes in, y up, z towards the door */
  w(x: number, y: number, z: number) { return V(x, y, z).applyAxisAngle(UP, this.yaw).add(this.at); }
  mine(p: V3, o = _a) { return o.copy(p).sub(this.at).applyAxisAngle(UP, -this.yaw); }
  put(st: Station) {
    const q = st.things[this.q.id], s = this.s; if (!q || !st.kitOf) return; this.o = q.o; this.yaw = q.b.yaw; this.at.copy(q.w); const leaf = (z: number, n: string) => { const l = st.kitOf!('A_hdoor').clone(true); l.name = n; l.position.set(0, 0, z); l.rotation.set(0, 0, 0); q.o.add(l); l.updateMatrixWorld(true); return new Door(l, s.space, { axis: 'slide', dir: V(1, 0, 0), amt: 1.02, speed: .95, snd: 'hatch' }); };
    this.outer = leaf(3.065, 'vh.out.' + this.q.id); this.inner = leaf(1.505, 'vh.in.' + this.q.id); this.lock = new Airlock(this.outer, this.inner, 3.0, 1); this.lock.msg = k => { if (k === 'ok') return; const near = this.g.p.pos.distanceTo(this.at) < 9; if (!near) return; this.hiss = 2.6; audio.play(k === 'in' ? 'podvac' : 'podhiss', .5); };
    const f = st.kitOf('A_hfan')?.clone(true); if (f) { f.position.set(-.72, 1.52, -3.705); f.rotation.set(0, 0, 0); q.o.add(f); this.fan = f; } const L = (x: number, y: number, z: number, c: number, k: number, d: number) => this.li.push({ l: s.lamp(this.w(x, y, z), c, 0, d, true), k }); L(-.1, 2.35, -.9, 0xffdcb0, 15, 8.5); L(0, 2.4, 2.4, 0xcfe2ff, 6, 4.2); L(0, 2.35, 4.0, 0xffd2a0, 22, 15); this.ok = true;
  }
  /** 0 outside, 1 in the lock, 2 in the room */
  where(p: V3): 0 | 1 | 2 { if (!this.ok) return 0; const a = this.mine(p); if (Math.abs(a.x) > 1.72 || a.y < -.3 || a.y > 2.7 || a.z > 3.2 || a.z < -3.2) return 0; return a.z > 1.58 ? 1 : 2; }
  update(dt: number, cam: V3) {
    if (!this.ok) return; const p = this.g.p, d = cam.distanceTo(this.at); for (const l of this.li) l.l.k = d < 60 ? l.k : 0; if (this.fan && d < 30) this.fan.rotation.z -= dt * 7; const here = p.space === this.s.space && p.pos.distanceTo(this.at) < 14; const outP = here ? p : p; if (d < 40) { this.lock.update(dt, outP); this.outer.update(dt, p); this.inner.update(dt, p); } const w = here ? this.where(p.pos) : 0; if (this.hiss > 0) { this.hiss -= dt; if (w === 1) this.ash = damp(this.ash, 0, .9, dt); } if (!w) this.ash = 1; const inn = w === 2; if (inn && !this.was) { this.visits++; VOICE('gr_ready', .7); } this.was = inn; void clamp;
  }
  dispose() { for (const l of this.li) l.l.k = 0; }
}
