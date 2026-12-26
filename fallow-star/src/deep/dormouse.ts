import * as THREE from 'three';
import { Rover } from './craft';
import { clamp, damp, smooth } from '../core/globals';
import type { Dive } from './dive';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _a = V();
/** the hinge of each eyelid, along the lid */ const HINGE = { l: V(.939, 0, -.345), r: V(.939, 0, .345) };
/** DORMOUSE drives like a BADGER, and that is where it ends. It was grown, and it blinks: lids, ears, lashes and a tail that say what it thinks of all this */
export class Dormouse extends Rover {
  /** how much light comes from its eyes, 0..1 */ lit = 1; /** 0 fast asleep .. 1 awake */ wake = 0; /** what it is afraid of: how much, and where */ fear = 0; what = V(); /** what it listens to */ hear = V(); hearK = 0; private lid = 1; private blink = 0; private next = 2; private twice = false; private ear = { l: { x: 0, y: 0, k: 0 }, r: { x: 0, y: 0, k: 0 } }; private twitch = 1.5; private fluff = 1; private eyes: THREE.MeshStandardMaterial[] = []; private slow = 0; onPeep: (what: 'peep' | 'yawn' | 'chitter', v: number) => void = () => { }; private said = 0; private was = 0;
  constructor() { super('dormouse'); }
  async init() {
    await super.init(); for (const k of ['LAMP_l', 'LAMP_r', 'LAMP_bar']) this.kit.n[k]?.traverse(o => { const m = o as THREE.Mesh; if (!m.isMesh) return; const c = (m.material as THREE.MeshStandardMaterial).clone(); c.onBeforeCompile = (m.material as THREE.Material).onBeforeCompile; c.customProgramCacheKey = (m.material as THREE.Material).customProgramCacheKey; c.userData.e = c.emissiveIntensity; m.material = c; this.eyes.push(c); });
  }
  /** what it knows about the world, told once a frame by the dive */
  feel(d: Dive, dt: number) {
    /* the label hangs with its blank side out until somebody has read the other */ const lb = this.kit?.n.A_label; if (lb) lb.visible = d.s.done.includes('label') || (d.s.job === 'label' && d.s.step > 0); this.lit = d.lampLevel; let f = 0, h = 0; if (!d.docked && !this.dead) for (const a of d.fauna.live) { const D = a.p.distanceTo(this.p); if (D > 90) continue; const s = a.st as string, hunts = s === 'stalk' || s === 'coil' || s === 'strike' || s === 'hold', k = hunts ? smooth(80, 14, D) * (s === 'strike' || s === 'hold' ? 1 : .75) : 0; if (k > f) { f = k; this.what.copy(a.p); } const l = smooth(60, 10, D) * .8; if (l > h) { h = l; this.hear.copy(a.p); } }
    if (this.held) f = 1; this.fear = damp(this.fear, f, f > this.fear ? 6 : .7, dt); this.hearK = damp(this.hearK, h, 2, dt); this.wake = damp(this.wake, d.docked ? 0 : 1, d.docked ? .8 : 1.6, dt); this.said -= dt;
    if (this.wake > .5 && this.was <= .5) this.onPeep('yawn', .5); this.was = this.wake; if (this.said < 0 && this.fear > .7 && f > .5) { this.onPeep('chitter', .6); this.said = 7; } else if (this.said < 0 && this.landed > 4.5) { this.onPeep('peep', .7); this.said = 1.2; }
  }
  protected show2(dt: number) {
    super.show2(dt); const n = this.kit.n, t = this.t, h = Math.min(dt, .05); for (const m of this.eyes) m.emissiveIntensity = m.userData.e * (.02 + .98 * this.lit);
    /* lids: heavy when at rest, wide when afraid; a blink takes a sixth of a second, and now and then there are two */ this.next -= dt; if (this.next < 0) { this.blink = 1; this.next = this.twice ? .26 : 2.2 + 5 * Math.random(); this.twice = !this.twice && Math.random() < .22; } this.blink = Math.max(0, this.blink - h * 6); const sleepy = 1 - this.wake, hurt = smooth(.5, 0, this.t - this.hurtAt); this.slow = damp(this.slow, this.speed < .3 && this.fear < .1 ? 1 : 0, .15, dt); const rest = .10 + .20 * this.slow - .42 * this.fear + 1.10 * sleepy + (this.dead ? 1.1 : 0); this.lid = damp(this.lid, rest, this.fear > .4 ? 14 : 5, dt); const shut = clamp(Math.max(this.lid, 1.18 * Math.sin(Math.PI * Math.min(1, this.blink)) * (1 - .5 * this.fear), 1.0 * hurt), -.32, 1.18);
    for (const s of ['l', 'r'] as const) { const o = n['A_lid_' + s]; if (o) o.quaternion.copy(o.userData.q || _q2.identity()).premultiply(_q.setFromAxisAngle(HINGE[s], -shut)); }
    /* ears: towards what there is to hear, flat when it is afraid, and a flick for a fly that is not there */ this.twitch -= dt; if (this.twitch < 0) { this.twitch = 1.2 + 4 * Math.random(); this.ear[Math.random() < .5 ? 'l' : 'r'].k = 1; } _a.copy(this.fear > .3 ? this.what : this.hear).sub(this.p).applyQuaternion(_q.copy(this.q).invert()); const to = Math.atan2(-_a.x, -_a.z);
    for (const s of ['l', 'r'] as const) { const E = this.ear[s], o = n['A_ear_' + s], g = s === 'l' ? 1 : -1; E.k = Math.max(0, E.k - h * 3.2); E.x = damp(E.x, .95 * this.fear + .55 * sleepy + .03 * this.speed * .5 + (this.jet > .3 ? .3 : 0), 5, dt); E.y = damp(E.y, clamp(to * .45, -.7, .7) * this.hearK * (1 - this.fear) + g * .5 * this.fear, 4, dt); if (o) o.rotation.set(E.x + .05 * Math.sin(t * 1.7 + g) + .10 * Math.sin(t * 31) * this.fear, E.y + g * .45 * Math.sin(E.k * 9.4) * E.k, g * -.25 * this.fear - g * .06 * Math.sin(t * 1.1), 'YXZ'); }
    /* and a tail that stands on end */ const w = n.A_whip; if (w) { this.fluff = damp(this.fluff, 1 + .42 * this.fear - .06 * sleepy, 6, dt); w.scale.set(this.fluff, 1 + .06 * this.fear, this.fluff); w.rotation.x += .10 * Math.sin(t * .9) * (1 - this.fear) - .55 * sleepy + .25 * this.fear; w.rotation.z += .16 * Math.sin(t * .63) * (1 - this.fear) + .09 * Math.sin(t * 38) * this.fear; }
  }
}
