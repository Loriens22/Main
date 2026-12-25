import * as THREE from 'three';
import { model, Model, Probe } from '../core/assets';
import { clamp, damp, lerp, smooth } from '../core/globals';
import { audio } from '../core/audio';
import type { Craft } from '../space/craft';
import { Diagram } from './diagram';
import { extra, live, kitPaint } from './screens';
/** The folding instrument beside the pilot. It rises out of its cradle between the consoles, turns to the pilot, opens its two leaves and lights up.
 *  Two real links and a wrist: the joints are solved, nothing is stretched. */
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const A1 = .40, A2 = .37;
/** shoulder joint and working place of the display from the pilot's eyes (x right, y up, z back), height of the arm at its highest, turret angle in the cradle and while it rises */
const PLACE: Record<string, { s: THREE.Vector3; w: THREE.Vector3; rise: number; mid: number }> = { kestrel: { s: V(.50, -.26, -1.50), w: V(.60, -.19, -.82), rise: .46, mid: 1.5 }, drover: { s: V(.655, -.23, -1.32), w: V(.585, -.185, -.77), rise: .70, mid: 2.4 } };
export type KitMode = 'dock' | 'undock' | 'land' | 'launch';
export interface Step { n: string; s: 0 | 1 | 2 | 3; }
export class Kit {
  m: Model | null = null; root = new THREE.Group(); probe = new Probe(); c: Craft | null = null; /** 0 stowed, 1 in place */ k = 0; to = 0; lum = 0; dg = new Diagram(); mode: KitMode = 'dock'; steps: Step[] = []; sw = Array.from({ length: 6 }, () => ({ v: 0, to: 0 })); private loading = false; private scr: THREE.MeshStandardMaterial[] = []; private T = 5.6; private cue = 0; private n = 0; private pt = 0; private jolt = V(); private jv = V(); shown = 0;
  constructor() { this.root.visible = false; extra.set('SCR_x_3d', this.dg.rt.texture); }
  async load() { if (this.loading) return; this.loading = true; /* it lives in a cabin */ this.probe.out.value = 0; const m = await model('dockkit', { probe: () => this.probe }); m.root.traverse(o => { const q = (o as THREE.Mesh).material as THREE.MeshStandardMaterial; if (q?.name?.startsWith('SCR_x')) this.scr.push(q); o.frustumCulled = false; }); this.root.add(m.root); this.m = m; }
  get ready() { return !!this.m; } get up() { return this.k > .98; } get moving() { return this.k !== this.to; }
  deploy(c: Craft, mode: KitMode, steps: string[]) { if (!this.m) this.load(); if (this.c !== c) { this.c = c; this.k = 0; this.cue = 0; c.root.add(this.root); } this.mode = mode; this.steps = steps.map(n => ({ n, s: 0 })); this.to = 1; this.n = 0; this.sw.forEach(s => s.to = 0); live.kit = this.info = { mode, steps: this.steps, craft: c.name, force: [], pf: [], hooks: [], press: 0, note: '', go: 0 }; }
  stow() { this.to = 0; } info: any = null;
  /** marks step i as running (1), done (2) or in trouble (3); everything before it is done */
  mark(i: number, s: 1 | 2 | 3 = 1) { this.steps.forEach((q, j) => { if (j < i && q.s !== 2) q.s = 2; }); const q = this.steps[i]; if (q && q.s !== s) { q.s = s; if (this.lum > .3) audio.play(s === 3 ? 'warn' : 'beep', s === 3 ? .7 : .35, s === 2 ? 1320 : 990); } }
  flip(i: number, on = true) { this.sw[i].to = on ? 1 : 0; }
  bump(v: number) { this.jv.set((Math.random() - .5) * v, (Math.random() - .5) * v, v * .6); }
  /** joints for opening u */
  private pose(u: number) {
    const N = this.m!.nodes, P = PLACE[this.c!.s.kind], e = this.c!.m.nodes.P_pilot.position, S = V().addVectors(e, P.s), Wt = V().addVectors(e, P.w), D = Wt.clone().sub(S); const psi1 = Math.atan2(D.x, -D.z), r1 = Math.hypot(D.x, D.z), y1 = D.y; const a = smooth(.02, .36, u), b = smooth(.36, .66, u), psi = lerp(lerp(0, P.mid, smooth(.14, .40, u)), psi1, smooth(.36, .60, u)), r = lerp(lerp(.02, .06, a), r1, b), y = lerp(lerp(-.055, P.rise, a), y1, b);
    const h = V(Math.sin(psi), 0, -Math.cos(psi)), up = V(0, 1, 0), d = clamp(Math.hypot(r, y), .04, A1 + A2 - .004), t0 = Math.atan2(y, r), t1 = t0 + Math.acos(clamp((A1 * A1 + d * d - A2 * A2) / (2 * A1 * d), -1, 1)), Er = Math.cos(t1) * A1, Ey = Math.sin(t1) * A1, t2 = Math.atan2(y - Ey, r - Er); const M = new THREE.Matrix4(); const put = (n: string, p: THREE.Vector3, t: number) => { const X = h.clone().multiplyScalar(Math.cos(t)).addScaledVector(up, Math.sin(t)), Y = h.clone().multiplyScalar(-Math.sin(t)).addScaledVector(up, Math.cos(t)), Z = V().crossVectors(X, Y); const o = N[n]; o.position.copy(p); o.quaternion.setFromRotationMatrix(M.makeBasis(X, Y, Z)); };
    N.dk_base.position.copy(S); put('dk_yaw', S, 0); put('dk_l1', S, t1); const E = S.clone().addScaledVector(h, Er).addScaledVector(up, Ey), W = S.clone().addScaledVector(h, r).addScaledVector(up, y); put('dk_l2', E, t2);
    const H = N.dk_head, q0 = new THREE.Quaternion().setFromAxisAngle(up, Math.PI / 2), f = V().subVectors(e, W).add(V(0, .02, 0)).normalize(), rx = V().crossVectors(up, f).normalize(), q1 = new THREE.Quaternion().setFromRotationMatrix(M.makeBasis(rx, V().crossVectors(f, rx), f)); H.position.copy(W).add(this.jolt); H.quaternion.copy(q0).slerp(q1, smooth(.34, .68, u)); const wr = smooth(.62, .80, u), wl = smooth(.70, .88, u), hd = smooth(.80, .92, u); N.dk_wr.rotation.y = lerp(-Math.PI + .04, -.36, wr); N.dk_wl.rotation.y = lerp(Math.PI - .02, .36, wl); N.dk_hood.rotation.x = lerp(1.45, -.10, hd);
    for (let i = 0; i < 6; i++) N['dk_sw' + i].rotation.x = lerp(.42, -.42, this.sw[i].v);
  }
  update(dt: number, r: THREE.WebGLRenderer | null, every: number) {
    if (!this.m || !this.c) return; const was = this.k; this.k = clamp(this.k + clamp(this.to - this.k, -dt / (this.T * .8), dt / this.T)); for (const s of this.sw) s.v = damp(s.v, s.to, 26, dt);
    /* sounds of the mechanism as each joint starts and seats */ const cues: [number, string, number][] = [[.012, 'latch', .8], [.03, 'servo', .8], [.36, 'servo', .7], [.62, 'latch', .5], [.70, 'latch', .5], [.80, 'switch', .5], [.92, 'boot', .8]]; for (const [u, s, v] of cues) if (was < u && this.k >= u) audio.play(s, v, s === 'servo' ? this.T * .34 : undefined); else if (was > u && this.k <= u && s !== 'boot') audio.play(s, v * .8, s === 'servo' ? this.T * .28 : undefined);
    const w = 26; this.jv.addScaledVector(this.jolt, -w * w * dt).multiplyScalar(Math.exp(-dt * 5)); this.jolt.addScaledVector(this.jv, dt); if (this.jolt.length() > .02) this.jolt.setLength(.02); this.pose(this.k); const on = this.k > .93; this.lum = damp(this.lum, on ? 1 : 0, on ? 2.4 : 14, dt); const fl = on && this.lum < .8 ? (Math.random() < .25 ? .25 : 1) : 1; for (const s of this.scr) s.emissiveIntensity = 1.5 * this.lum * fl; this.root.visible = true; this.shown = damp(this.shown, this.to, 5, dt);
    if (this.info) { this.info.lum = this.lum; this.info.sw = this.sw.map(s => s.to); } this.pt += dt; if (this.lum > .02 && this.pt > 1 / 15) { this.pt = 0; kitPaint(); } if (r && this.lum > .02 && ++this.cue % every === 0) this.dg.render(r);
  }
  /** a point on the display head, for hands */
  head(p: THREE.Vector3) { const o = this.m!.nodes.dk_head; return { o, p }; }
}
