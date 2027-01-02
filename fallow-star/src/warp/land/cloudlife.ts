import * as THREE from 'three';
import { clamp, damp, smooth } from '../../core/globals';
import type { Player } from '../../core/player';
import { voice } from '../../deep/voice';
import type { Surface } from '../../space/surface';
import { Herd, Soil, V, type Env } from './herd';
import { HARE, Hare } from './hares';
import { Kites, Puffs, StreamLights } from './drifters';
import { OFF, face } from './seramap';
import type { SeraLand } from './seraland';
/** Everything that lives over the cloud, and what it knows of you */
export class CloudLife {
  herd: Herd; env: Env; kites: Kites; puffs: Puffs; lights: StreamLights; group = new THREE.Group(); private px = V(1e9); private look = V(0, 0, -1); private right = V(); /** a biscuit in the hand */ biscuit = false;
  constructor(public s: Surface, public L: SeraLand) {
    this.group.name = 'cloud life'; s.root.add(this.group); const z = (v: number) => OFF + v; this.herd = new Herd(s, { nimbushare: HARE }, [['bridge', 'nimbushare', 52, z(20), 15, 6], ['meadow', 'nimbushare', -84, z(66), 17, 7], ['north', 'nimbushare', 34, z(-104), 14, 5], ['feather', 'nimbushare', 262, z(-62), 24, 8], ['feather2', 'nimbushare', 352, z(14), 20, 7], ['rose', 'nimbushare', -24, z(262), 20, 6], ['bank', 'nimbushare', -282, z(42), 17, 6]], () => []);
    this.env = this.herd.env = { s, soil: new Soil((x, z_) => face(x, z_ - OFF)), wet: () => -1e9, ripple: () => { }, me: V(), on: false, mv: 0, crouch: false, still: 0, look: this.look, lamp: false, cam: V(), t: 0, sun: 1, night: 0, storm: 0, feed: false, loud: { p: V(), k: 0 }, herd: this.herd, safe: false, fx: () => { }, touch: () => { } }; Hare.puff = (x, y, zz, a, b, c, q, l, k) => L.spray.throw(x, y, zz, a, b, c, q, l, k);
    this.kites = new Kites(this.group); this.puffs = new Puffs(this.group); this.lights = new StreamLights(this.group);
  }
  /** a noise: how loud 0..1 and where */ noise(p: THREE.Vector3, k: number) { const l = this.env.loud; if (k > l.k) { l.k = k; l.p.copy(p); } }
  update(dt: number, cam: THREE.Vector3, p: Player, aboard: boolean) {
    const E = this.env, s = this.s, e = s.e; this.group.visible = true; E.t += dt; E.cam.copy(cam); E.look.set(0, 0, -1).applyQuaternion(e.cam.quaternion); const on = E.on = p.space === s.space && !aboard; if (on) { E.me = p.pos; E.crouch = p.h < 1.4 || !!p.seated; const m = Math.hypot(p.pos.x - this.px.x, p.pos.z - this.px.z) / Math.max(dt, .001); E.mv = m > 60 ? 0 : damp(E.mv, m, 9, dt); E.still = E.mv < .15 ? E.still + dt : 0; this.px.copy(p.pos); if (!p.grounded && p.vel.y < -7) this.noise(p.pos, .5); } else { E.me = E.cam; E.mv = 0; E.still = 0; }
    E.feed = this.biscuit; E.loud.k = Math.max(0, E.loud.k - dt * .6); voice.dry = 1; voice.ear.copy(cam); voice.right.copy(this.right.set(1, 0, 0).applyQuaternion(e.cam.quaternion)); this.herd.update(dt, E); this.kites.update(dt, E.t, cam, on ? p.pos : null, E.still); const u = this.puffs.u; u.sun.value.copy(s.sky.sunDir); u.sc.value.copy(s.sky.sunColor); u.am.value.copy(s.sky.ambient); this.puffs.update(dt, E.t, cam, on ? p.pos : null, E.mv, E.still); this.lights.update(E.t, cam, e.h); void clamp; void smooth;
  }
  private best(r: number): Hare | null { let b: Hare | null = null, bd = r; for (const a of this.herd.live) { if (!(a instanceof Hare) || !a.ready || a.hidden || a.st === 'start' || a.st === 'sink') continue; if (a.dP < bd) { bd = a.dP; b = a; } } return b; }
  /** the mouth one could hold something out to */ hand(o: THREE.Vector3) { const h = this.best(1.9); return h ? h.mouth(o) : null; }
  treat() { const h = this.best(2.1); if (!h) return false; h.feed(); return true; }
  /** what the hare at a place is doing */ mood(p: THREE.Vector3) { let b = '', d = 4; for (const a of this.herd.live) { const q = a.mid(this.right).distanceTo(p); if (q < d) { d = q; b = a.doing; } } return b || null; }
  aimed(o: THREE.Vector3, d: THREE.Vector3, until: number) { const a = this.puffs.aimed(o, d, until), b = this.kites.aimed(o, d, until); return a && (!b || a.t < b.t) ? a : b; }
  hide() { this.group.visible = false; }
  dispose() { Hare.puff = null; this.herd.dispose(); this.kites.dispose(); this.puffs.dispose(); this.lights.dispose(); this.group.removeFromParent(); }
}
