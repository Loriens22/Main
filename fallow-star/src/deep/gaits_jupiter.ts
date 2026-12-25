import * as THREE from 'three';
import { clamp, smooth } from '../core/globals';
import { AX, beat, undulate } from './beast';
import { POSE, curl, drag, ea, each, gaze, type Living, type Pose } from './gaits';
/** How things move that have air under them, and those that came with the washing */
const V3 = THREE.Vector3, _v = new V3(), _w = new V3(), sin = Math.sin, cos = Math.cos, TAU = Math.PI * 2;
const volt = POSE.voltdrifter, jelly = POSE.skyjelly, grazer = POSE.gasgrazer, skim = POSE.skimmer;
const P: Record<string, Pose> = {
  /** two fingers go over what it has found, the other arms keep out of the way */
  voltdrifter(a, dt) { volt(a, dt); const b = a.b, h = a.hand ? a.handK : 0; if (h > .02 && a.hand) each((d, n) => { const w = a.t * 2.6 + d; _v.set(d * .10 * a.k + .06 * a.k * sin(w), .07 * a.k * cos(w * 1.3), .05 * a.k * sin(w * .7)).applyQuaternion(a.q).add(a.hand!); b.reach(b.chains['arm0_' + n], _v, null, h, 8); for (const c of ['arm1_' + n]) b.chains[c]?.j.forEach((j, q) => b.turn(j, AX.x, .05 * h * (q ? 1 : 2) + .03 * sin(a.t * 1.7 - q * .6))); }); if (a.shut > .02) for (const n in b.chains) if (/^arm/.test(n)) b.chains[n].j.forEach((j, q) => b.turn(j, AX.y, (n.endsWith('R') ? -1 : 1) * a.shut * (q ? .18 : .9))); },
  skyjelly(a, dt) { jelly(a, dt); const b = a.b, p = a.ph % TAU; a.m.jet = p < 2 ? smooth(0, 2, p) : 1 - smooth(2, TAU, p); const s = a.m.st || 0; if (s > .02 && a.hand) for (let i = 0; i < 6; i += 2) { _v.set(sin(i * 1.7 + a.t) * .4, cos(i * 2.3 + a.t * .8) * .3, sin(i + a.t * 1.1) * .4).multiplyScalar(a.k * .5).add(a.hand); b.reach(b.chains['arm' + i], _v, null, s * .8, 4); } },
  gasgrazer(a, dt) { grazer(a, dt); const b = a.b, k = a.m.shake || 0; if (k > .01) { const w = sin(a.t * 17) * k; b.turn(b.j.head, AX.z, .10 * w); b.turn(b.j.head, AX.x, .05 * sin(a.t * 13) * k); b.turn(b.j.jaw, AX.x, .06 * w); } },
  /** closed up like an umbrella while it falls */
  skimmer(a, dt) { skim(a, dt); const b = a.b, f = ea(a, 'fold', a.st === 'recover' || a.st === 'flee' ? 1 : 0, 2.6, dt); if (f > .01) each((d, n) => { b.chains['wing_' + n]?.j.forEach((j, i) => { b.turn(j, AX.y, -d * f * (i ? .20 : .42)); b.turn(j, AX.z, d * f * .10); }); }); if (a.st === 'warn') each((d, n) => b.chains['wing_' + n]?.j.forEach((j, i) => b.turn(j, AX.z, d * .05 * sin(a.t * 31 - i)))); },
  /** a shaving for a wing: rolls up when it is not wanted, and beats in a hurry when it is */
  pegmartin(a, dt) {
    const b = a.b, u = a.shut, f = 1 - u; b.rest(); a.ph += dt * TAU * (1.5 + 3.1 * a.effort) * f / Math.pow(a.k / 2, .4); const gl = smooth(.35, .1, a.effort) * smooth(-.4, .5, sin(a.t * .9 + a.seed)), am = (.30 + .40 * a.effort) * f * (1 - .75 * gl);
    each((d, n) => { const c = b.chains['wing_' + n]; c?.j.forEach((j, i) => { const p = a.ph - i * .42; b.turn(j, AX.z, d * (am * (i ? .26 : .95) * sin(p) + .10 * f * (i ? .3 : 1) + u * (i ? .92 : .30) + .012 * sin(a.t * 9 + i * 2 + a.seed) * f)); b.turn(j, AX.x, -am * .30 * cos(p) * f); b.turn(j, AX.y, -d * .16 * a.effort * f); }); /* legs: astride the rope, or steering */ b.turn(b.j['prong_' + n], AX.y, d * (.42 * u + f * (.035 + .05 * clamp(Math.abs(a.yr)))) + .16 * clamp(a.yr, -1, 1) * f); b.turn(b.j['prong_' + n], AX.x, f * .10 * clamp(a.pr, -1, 1)); });
    /* looks about, with a face that was not made to */ const k = Math.floor(a.t * .5 + a.seed), r = Math.abs(sin(k * 91.7)) * 2 - 1, e = smooth(0, .12, (a.t * .5 + a.seed) % 1), r0 = Math.abs(sin((k - 1) * 91.7)) * 2 - 1; gaze(a, u ? .2 : .3, .3, dt); b.turn(b.j.head, AX.z, u * (r0 + (r - r0) * e) * .75); b.turn(b.j.head, AX.x, u * .10 * sin(k * 3.3)); b.turn(b.j.root, AX.z, f * .10 * sin(a.t * 2.1));
  },
  /** breathes, tumbles, and spreads itself on whatever it has caught */
  lint(a, dt) { const b = a.b, u = a.shut; b.rest(); const t = a.t, s = clamp(a.v.length() / Math.max(a.vmax, 1)); a.m.tu = (a.m.tu || 0) + dt * (.22 + 1.9 * s) * (1 - u); b.turn(b.j.root, AX.x, -a.m.tu); b.turn(b.j.root, AX.z, a.m.tu * .37 + a.seed); for (let i = 0; i < 6; i++) { const j = b.chains.lobe?.j[i]; if (!j) continue; const w = t * (1.1 + .13 * i) + i * 2.1 + a.seed; b.turn(j, AX.x, .16 * sin(w) + .5 * u * sin(i * 1.9) * .5); b.turn(j, AX.z, .16 * cos(w * .9) + .10 * s * sin(t * 19 + i)); } },
  /** a wire that has learned one gesture */
  hangeron(a, dt) {
    const b = a.b, u = a.shut, f = 1 - u; b.rest(); a.ph += dt * TAU * (.55 + 1.1 * a.effort) * f; const am = (.10 + .20 * a.effort) * f, op = ea(a, 'op', u > .8 && !a.m.on ? 1 : a.coil > .3 || a.strike > .3 ? .8 : 0, 4, dt); each((d, n) => { b.chains['wing_' + n]?.j.forEach((j, i) => { const p = a.ph - i * .5; b.turn(j, AX.z, d * (am * (i ? .45 : .8) * sin(p) + .012 * sin(a.t * 6.1 + i + d) - .30 * a.strike * (i ? .4 : 1))); b.turn(j, AX.x, -am * .4 * cos(p)); }); }); /* the hook opens for the rail and shuts on a wing */ b.chains.hook?.j.forEach((j, i) => { b.turn(j, AX.y, -(i ? .33 : .12) * op + .30 * (a.m.on ? 1 : 0) * (i ? .5 : 0) + .02 * sin(a.t * 1.9 - i) * f); }); drag(a, a.near ? /^(film|tag)/ : /^film[03]/, dt, { stiff: .05, drag: 2.6, sink: 1.5, wave: .14 });
  },
};
Object.assign(POSE, P);
void undulate; void beat; void curl; void cos; void _w;
export type { Living };
