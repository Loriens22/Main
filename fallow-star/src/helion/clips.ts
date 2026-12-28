import * as THREE from 'three';
import { Person, REST, type SetPose } from '../game/people';
import { smooth } from '../core/globals';
/** Movements of the crowd. The same procedural body that moves the named people of the game is run through each movement once, and its joints are written into a picture the graphics card can read: 17 joints wide, a row for every twentieth of a second */
export interface Clip { n: string; row: number; frames: number; T: number; /** ground covered in one round, in metres (walks) */ way: number }
export const FPS = 20; const N = 17;
const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z); type Hold = { p: THREE.Vector3; w: number; pitch?: number; pole?: THREE.Vector3 };
const PL = V(-.55, -.8, .45), PR = V(.55, -.8, .45), grip = (p: Person, i: number, x: number, y: number, z: number, w = 1) => { const h = p.grip[i] as Hold | null; if (h) { h.p.set(x, y, z); h.w = w; } else p.grip[i] = { p: V(x, y, z), w, pole: i ? PR : PL }; };
/** how far down a seat lets the hips: root stays on the floor */ export const SIT = -.415; const S = Math.sin, TAU = Math.PI * 2;
const legs = (s: SetPose, k = 0) => { s(11, 1.5 + k * .02, .06, -.06); s(14, 1.5 - k * .02, -.06, .06); s(12, -1.42 - k * .12); s(15, -1.42 + k * .10); s(13, -.05 + k * .1); s(16, -.05); };
type Act = (p: Person, s: SetPose, u: number, t: number) => number;
/** movements made for this city: u runs once from 0 to 1 */
const ACTS: Record<string, [number, Act]> = {
  sit: [8, (p, s, u) => { legs(s, S(u * TAU)); s(1, .03 + .008 * S(u * TAU * 3)); s(2, -.02); grip(p, 0, -.12, .70, -.30 + .01 * S(u * TAU)); grip(p, 1, .11, .705, -.29); s(4, -.05 + .04 * S(u * TAU), .30 * S(u * TAU) * Math.abs(S(u * Math.PI))); return SIT; }],
  sitread: [8, (p, s, u) => { legs(s, .5); s(1, -.10); s(2, -.12); s(3, -.18); s(4, -.30, .05 * S(u * TAU)); const w = smooth(.40, .44, u) * smooth(.52, .47, u); grip(p, 0, -.075, .80, -.33); grip(p, 1, .075 + .05 * w, .80 + .03 * w, -.33 - .02 * w); return SIT; }],
  sittalk: [8, (p, s, u) => { legs(s, S(u * TAU + 1)); s(1, -.06 + .03 * S(u * TAU * 2)); s(4, -.02 + .05 * S(u * TAU * 5), .22 + .12 * S(u * TAU)); const a = .5 + .5 * S(u * TAU * 3), b = smooth(.45, .6, u) * smooth(.95, .8, u); grip(p, 1, .16 + .05 * a, .86 + .13 * a, -.33 - .04 * a); grip(p, 0, -.15 - .05 * b * a, .70 + .16 * b, -.30 - .05 * b); return SIT; }],
  siteat: [7, (p, s, u) => { legs(s, 0); s(1, -.16); s(2, -.08); const w = smooth(.10, .26, u) * smooth(.52, .38, u) + smooth(.60, .72, u) * smooth(.96, .84, u); s(4, -.24 + .14 * w); grip(p, 0, -.15, .775, -.42); grip(p, 1, .12 - .10 * w, .785 + .335 * w, -.42 + .16 * w); return SIT; }],
  sitwork: [7, (p, s, u) => { legs(s, .3); s(1, -.10); s(3, -.08); s(4, -.10 + .05 * S(u * TAU), .16 * S(u * TAU)); grip(p, 0, -.13 + .03 * S(u * TAU * 3), .775 + .012 * Math.max(0, S(u * TAU * 11)), -.44); grip(p, 1, .13 + .04 * S(u * TAU * 2 + 1), .775 + .012 * Math.max(0, S(u * TAU * 13 + 2)), -.43); return SIT; }],
  counter: [8, (p, s, u) => { s(1, -.09, .10 * S(u * TAU)); s(3, -.10); s(4, -.16 + .16 * smooth(.62, .70, u) * smooth(.95, .86, u), .22 * S(u * TAU)); s(11, .02); s(14, -.02); const k = smooth(.15, .30, u) * smooth(.60, .45, u); grip(p, 0, -.13 - .06 * S(u * TAU * 2), 1.04 + .02 * S(u * TAU * 4), -.36); grip(p, 1, .15 + .20 * k + .03 * S(u * TAU * 3), 1.05 + .16 * k, -.36 - .05 * k); return -.006; }],
  phone: [7, (p, s, u) => { s(3, -.16); s(4, -.30, .04 * S(u * TAU)); s(1, 0, 0, .02 * S(u * TAU)); s(0, 0, 0, .03); s(11, .01, 0, -.05); s(14, .06, -.10, .02); s(15, -.10); grip(p, 1, .075, 1.24, -.30); grip(p, 0, -.02 + .035 * S(u * TAU * 4), 1.255 + .02 * S(u * TAU * 3), -.31); return -.006; }],
  call: [7, (p, s, u) => { s(4, .02, .20 * S(u * TAU), .10); s(2, 0, .06 * S(u * TAU * 2)); grip(p, 1, .095, 1.62, -.035); const a = .5 + .5 * S(u * TAU * 2); grip(p, 0, -.24 + .08 * a, 1.00 + .18 * a, -.16 - .10 * a, .9); s(11, .02, 0, -.03); s(14, -.02, 0, .03); return -.005; }],
  rail: [9, (p, s, u) => { s(1, -.26); s(2, -.10); s(3, .06); s(4, .02, .40 * S(u * TAU)); s(11, .10); s(14, .16); s(12, -.06); s(15, -.16); s(13, .02); grip(p, 0, -.16, 1.045, -.42); grip(p, 1, .14, 1.05, -.42); return -.018; }],
  tray: [0, () => 0],
};
export class Clips {
  list: Record<string, Clip> = {}; tex!: THREE.DataTexture; rows = 0; private data: number[] = []; private inv = REST.map(p => new THREE.Matrix4().makeTranslation(-p.x, -p.y, -p.z));
  constructor() {
    for (const [n, v] of [['stroll', .95], ['walk', 1.32], ['brisk', 1.62], ['run', 3.3]] as [string, number][]) this.walk(n, v); this.walk('walktray', 1.15, 'carry'); for (const n in ACTS) if (ACTS[n][0]) this.act(n, ACTS[n][0], ACTS[n][1]);
    this.free('stand', 9, () => { }); for (const [n, h] of [['hips', 9], ['crossed', 10], ['back', 10], ['watch', 3.4], ['chin', 8], ['neck', 3.6], ['look', 5], ['shift', 8], ['wave', 2.3]] as [string, number][]) this.free(n, h, (p, t) => { if (!t) { (p as any).hab = n; (p as any).habT = 0; } });
    this.free('talk', 9, p => { p.talking = 1; }, 1); this.free('talk2', 9, p => { p.talking = 1; }, 21); this.free('work', 9, p => { p.pose = 'work'; }, 2); this.free('point', 3, p => { p.pose = 'point'; });
    const h = this.rows, d = new Uint16Array(N * 3 * h * 4); for (let i = 0; i < this.data.length; i++) d[i] = THREE.DataUtils.toHalfFloat(this.data[i]); this.tex = new THREE.DataTexture(d, N * 3, h, THREE.RGBAFormat, THREE.HalfFloatType); this.tex.minFilter = this.tex.magFilter = THREE.NearestFilter; this.tex.generateMipmaps = false; this.tex.needsUpdate = true; this.data = [];
  }
  private pic(p: Person) { p.root.updateMatrixWorld(true); const o: number[] = [], m = new THREE.Matrix4(); for (let i = 0; i < N; i++) { const e = m.multiplyMatrices(p.bones[i].matrixWorld, this.inv[i]).elements; o.push(e[0], e[4], e[8], e[12], e[1], e[5], e[9], e[13], e[2], e[6], e[10], e[14]); } return o; }
  /** writes frames; the last stretch runs over into the first, so that the round has no seam */
  private put(n: string, F: number[][], K: number, way = 0) { const over = F.length - K; for (let i = 0; i < over; i++) { const w = (i + 1) / (over + 1); F[i] = F[i].map((v, j) => v * w + F[K + i][j] * (1 - w)); } for (let i = 0; i < K; i++) for (const v of F[i]) this.data.push(v); for (const v of F[0]) this.data.push(v); this.list[n] = { n, row: this.rows, frames: K, T: K / FPS, way }; this.rows += K + 1; }
  private person(pose: Person['pose'] = 'stand', t = 5) { const p = new Person('crowd'); p.pose = pose; p.t = t; p.ph = 0; (p as any).habN = 1e9; return p; }
  private run(p: Person, T: number, f: (t: number) => void, v = 0) { const sub = 4, dt = 1 / FPS / sub, F: number[][] = [], n = Math.round(T * FPS); for (let i = 0; i < n; i++) { F.push(this.pic(p)); for (let k = 0; k < sub; k++) { f((i + k / sub) / FPS); p.update(dt, v); } } return F; }
  private free(n: string, T: number, f: (p: Person, t: number) => void, t0 = 5) { const p = this.person('stand', t0); f(p, 1); for (let i = 0; i < 40; i++) p.update(.05, 0); f(p, 0); const hold = n === 'talk' || n === 'talk2' ? 2 : 0; const F = this.run(p, T + (HABITLIKE.has(n) ? 0 : .6), () => { if (hold) p.talking = hold; }); this.put(n, F, Math.round(T * FPS)); }
  private walk(n: string, v: number, pose: Person['pose'] = 'stand') { const p = this.person(pose); for (let i = 0; i < 80; i++) p.update(.025, v); const p0 = p.ph; let t = 0; while (p.ph - p0 < TAU * 2) { p.update(.002, v); t += .002; } /* two double steps */ const K = Math.max(8, Math.round(t * FPS)), F: number[][] = [], dt = t / K / 4; for (let i = 0; i < K; i++) { F.push(this.pic(p)); for (let k = 0; k < 4; k++) p.update(dt, v); } this.put(n, F, K, v * t); this.list[n].T = t; }
  private act(n: string, T: number, f: Act) { const p = this.person('stand'); let u = 0; p.actK = 60; p.act = (s, t) => f(p, s, u, t); for (let i = 0; i < 40; i++) p.update(.05, 0); const F = this.run(p, T, t => { u = (t / T) % 1; }); this.put(n, F, F.length); }
}
const HABITLIKE = new Set(['watch', 'neck', 'look', 'wave', 'point']);
