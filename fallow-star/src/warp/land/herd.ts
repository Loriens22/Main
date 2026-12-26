import * as THREE from 'three';
import { clone as cloneSkin } from 'three/examples/jsm/utils/SkeletonUtils.js';
import { clamp, damp, profile, settings, smooth } from '../../core/globals';
import { raw } from '../../deep/parts';
import { W as DEEP } from '../../deep/medium';
import { Body, AX, type Chain, type Joint, type SkinLook } from '../../deep/beast';
import { Legs } from '../../deep/legs';
import { voice } from '../../deep/voice';
import type { Surface } from '../../space/surface';
import type { Field } from './field';
import { hideMat, type Hide } from './skin';
import { ARG } from './cry';
/** The animals of an open country: bands with a home, a day and a mood; bodies that keep their feet where they put them, see what comes, and tell each other. What each kind does is in kinds.ts */
const V3 = THREE.Vector3, TAU = Math.PI * 2; export const V = (x = 0, y = 0, z = 0) => new V3(x, y, z); const _a = V(), _b = V(), _c = V(), _q = new THREE.Quaternion(), _m = new THREE.Matrix4(), UP = V(0, 1, 0), _z = V(), _x = V();
export const wrap = (a: number) => { a = (a + Math.PI) % TAU; return a < 0 ? a + Math.PI : a - Math.PI; };
export const rnd = (seed: number) => { let s = (Math.imul(seed ^ 0x9e3779b9, 0x85ebca6b) >>> 0) || 1; return () => { s ^= s << 13; s ^= s >>> 17; s ^= s << 5; return ((s >>> 0) % 1000003) / 1000003; }; };
/** the ground, asked the way feet ask it */
export class Soil { constructor(public h: (x: number, z: number) => number) { }
  ray(x: number, y: number, z: number, dx: number, dy: number, dz: number, L: number) { if (dy > -.15) return -1; let d = (y - this.h(x, z)) / -dy; for (let i = 0; i < 2; i++) d = (y - this.h(x + dx * d, z + dz * d)) / -dy; return d > L ? -1 : Math.max(0, d); }
  grad(x: number, _y: number, z: number, o: { x: number; y: number; z: number }, e = .25) { const a = (this.h(x - e, z) - this.h(x + e, z)) / (2 * e), b = (this.h(x, z - e) - this.h(x, z + e)) / (2 * e), l = Math.hypot(a, 1, b); o.x = a / l; o.y = 1 / l; o.z = b / l; return o; }
}
export type Fx = 'shove' | 'slime' | 'noise' | 'flash' | 'lash' | 'pulse';
export interface Env { s: Surface; soil: Soil; /** height of standing water, -1e9 where none */ wet: (x: number, z: number) => number; ripple: (x: number, z: number, r: number) => void; me: THREE.Vector3; on: boolean; mv: number; crouch: boolean; still: number; look: THREE.Vector3; lamp: boolean; cam: THREE.Vector3; t: number; sun: number; night: number; storm: number; feed: boolean; loud: { p: THREE.Vector3; k: number }; herd: Herd; safe: boolean; fx: (k: Fx, v: number, from: THREE.Vector3) => void; touch: (p: THREE.Vector3, k?: number) => void; }
export interface Spec { id: string; file: string; hide: Hide; clear?: boolean; k: [number, number]; r: number; tall: number; /** gait */ walk: number; run: number; turn: number; slope: number; swims?: boolean; legs?: string[]; lego?: any; mk: (sp: Spec, band: Band, seed: number) => Beast; }
export interface Band { id: string; kind: string; x: number; z: number; r: number; n: number; /** same place, same mind */ L: Beast[]; on: boolean; goal: THREE.Vector3; gt: number; mood: string; mt: number; trust: number; alarm: number; mem: [number, number, number][] | null; wait: boolean; }
interface Obst { x: number; z: number; r: number; }
const lay = new Map<string, THREE.Vector3>();
export abstract class Beast {
  p = V(); yaw = 0; v = 0; tv = 0; vel = V(); st = 'idle'; ts = 0; fear = 0; heed = 0; dP = 1e9; dC = 1e9; goal: THREE.Vector3 | null = null; b!: Body; legs: Legs | null = null; up = V(0, 1, 0); R: () => number; k = 1; ready = false; obst: Obst[] = []; private ot = 0; private acc = 0; private tick = 0; private yT = 0; private yS = 1e9; hy = 0; hp = 0; private bt = 2; shut = 0; sink = 0; stuck = 0; /** what it is seen to be doing, for the notebook */ doing = ''; tell = 0; dead = false; lift = 0; turnK = 1; born = 0; hush = 0; pin = false; side = 1;
  constructor(public sp: Spec, public band: Band, public seed: number) { this.seed = seed = seed >>> 0; this.R = rnd(seed); this.k = sp.k[0] + (sp.k[1] - sp.k[0]) * this.R(); this.side = this.R() < .5 ? -1 : 1; }
  get rad() { return this.sp.r * this.k; } get tall() { return this.sp.tall * this.k; } mid(o: THREE.Vector3) { return o.copy(this.p).addScaledVector(UP, this.tall * .55 + this.lift); } fwd(o = _a) { return o.set(-Math.sin(this.yaw), 0, -Math.cos(this.yaw)); }
  async wake(E: Env) {
    const sp = this.sp, look: SkinLook = sp.clear ? { glass: 1.4 } : {}, src = cloneSkin(await raw('b_' + sp.file)) as THREE.Group; if (this.dead) return; const w = DEEP.uAirK.value, x0 = w.x; w.x = 0; try { this.b = new Body(sp.file, src, look, this.k, (part, same) => hideMat(sp.file, { ...sp.hide, glass: sp.clear ? 1 : 0 }, part, same)); } finally { w.x = x0; }
    this.b.root.name = 'animal ' + sp.id; if (sp.legs) { this.legs = new Legs(this.b, sp.legs, sp.lego || {}); this.legs.onStep = p => this.footfall(p); } this.p.y = E.soil.h(this.p.x, this.p.z); this.b.mat.userData.u.uFade.value = 0; this.setup(E); E.s.root.add(this.b.root); this.ready = true; this.place(0, E); }
  setup(_E: Env) { } footfall(_p: THREE.Vector3) { } abstract mind(dt: number, E: Env): void; abstract pose(dt: number, E: Env): void;
  to(st: string) { if (this.st !== st) { this.st = st; this.ts = 0; } } say(n: string, v = 1, far = 45) { if (this.dC < far * 2.2) { const i = n.indexOf(':'); if (i > 0) { ARG.f = +n.slice(i + 1); n = n.slice(0, i); } voice.play(n, v, this.mid(_c), far); } }
  /** somewhere to go near a place, dry and not steep */
  spot(E: Env, x: number, z: number, r: number, o = V()) { for (let i = 0; i < 9; i++) { const a = this.R() * TAU, d = Math.sqrt(this.R()) * r, X = x + Math.cos(a) * d, Z = z + Math.sin(a) * d; if (!this.bad(E, X, Z)) return o.set(X, 0, Z); } return o.set(x, 0, z); }
  bad(E: Env, x: number, z: number) { const h = E.soil.h(x, z); if (!this.sp.swims && E.wet(x, z) > h + .10) return true; const e = .8, g = Math.hypot(E.soil.h(x + e, z) - E.soil.h(x - e, z), E.soil.h(x, z + e) - E.soil.h(x, z - e)) / (2 * e); return g > this.sp.slope; }
  private dodge = 0; private dt2 = 0;
  /** walks towards its goal, round what stands in the way */
  move(dt: number, E: Env, rate = 1) {
    const sp = this.sp, p = this.p; if ((this.ot -= dt) < 0) { this.ot = 1.1 + this.R() * .5; this.obst = E.herd.solid(p.x, p.z, 11 + this.rad * 2); }
    let dx = -Math.sin(this.yaw), dz = -Math.cos(this.yaw), dist = 0; if (this.goal) { dx = this.goal.x - p.x; dz = this.goal.z - p.z; dist = Math.hypot(dx, dz) || 1e-6; dx /= dist; dz /= dist; if (dist < .35 + this.rad * .4) { this.goal = null; this.arrive(E); } } else this.tv = this.pin ? this.tv : Math.min(this.tv, 0);
    let ax = dx, az = dz; const push = (x: number, z: number, r: number, w0: number) => { const ex = p.x - x, ez = p.z - z, d = Math.hypot(ex, ez) || .01, lim = r + this.rad + .5 + this.v * .7; if (d >= lim) return; const w = (lim - d) / (lim - r) * w0; let tx = -ez / d, tz = ex / d; if (tx * dx + tz * dz < 0) { tx = -tx; tz = -tz; } const ahead = -(ex * dx + ez * dz) / d; ax += ex / d * w + (ahead > 0 ? tx * w * 1.2 : 0); az += ez / d * w + (ahead > 0 ? tz * w * 1.2 : 0); const hard = r + this.rad * .85; if (d < hard) { p.x += ex / d * (hard - d) * Math.min(1, dt * 6); p.z += ez / d * (hard - d) * Math.min(1, dt * 6); } };
    for (const o of this.obst) push(o.x, o.z, o.r, 2.2); for (const a of E.herd.near(p.x, p.z, 7)) if (a !== this && Math.abs(a.p.y - p.y) < 2 && !a.lift) push(a.p.x, a.p.z, a.rad * (this.st === 'nuzzle' || this.st === 'sleep' ? .55 : .9), 1.3);
    if (this.tv > .02) { if ((this.dt2 -= dt) < 0) { this.dt2 = .28; const l = Math.hypot(ax, az) || 1, r = .8 + this.rad + this.v * 1.1, bx = ax / l, bz = az / l; this.dodge = 0; if (this.bad(E, p.x + bx * r, p.z + bz * r)) for (const a of [.6, -.6, 1.2, -1.2, 1.9, -1.9, 2.8]) { const q = a * this.side, c = Math.cos(q), s = Math.sin(q); if (!this.bad(E, p.x + (bx * c - bz * s) * r, p.z + (bx * s + bz * c) * r)) { this.dodge = q; break; } } } if (this.dodge) { const c = Math.cos(this.dodge), s = Math.sin(this.dodge), x = ax * c - az * s; az = ax * s + az * c; ax = x; } }
    const want = Math.atan2(-ax, -az), e = wrap(want - this.yaw), tr = sp.turn * rate * this.turnK * (.45 + .55 * Math.min(1, this.tv / sp.walk)); if (this.goal || this.tv > .02) this.yaw = wrap(this.yaw + clamp(e * 3.2, -tr, tr) * dt); const vT = this.tv * smooth(1.9, .5, Math.abs(e)); this.v = damp(this.v, vT, vT > this.v ? 2.6 : 5, dt); const w0 = this.v * dt; p.x -= Math.sin(this.yaw) * w0; p.z -= Math.cos(this.yaw) * w0; this.vel.set(-Math.sin(this.yaw) * this.v, 0, -Math.cos(this.yaw) * this.v); this.stuck = this.tv > .05 && this.v < this.tv * .3 ? this.stuck + dt : Math.max(0, this.stuck - dt * 2);
  }
  arrive(_E: Env) { }
  /** turns on the spot to look at something */
  face(dt: number, x: number, z: number, k = 1) { const e = wrap(Math.atan2(-(x - this.p.x), -(z - this.p.z)) - this.yaw), t = this.sp.turn * k; this.yaw = wrap(this.yaw + clamp(e * 2.6, -t, t) * dt); return e; }
  /** the head follows a point, as far as a neck goes */
  gaze(dt: number, at: THREE.Vector3 | null, my = .8, mp = .5, eye = .8) { let y = 0, q = 0; if (at) { _a.copy(at).sub(this.p); const d = Math.hypot(_a.x, _a.z); y = clamp(wrap(Math.atan2(-_a.x, -_a.z) - this.yaw), -my, my); q = clamp(Math.atan2(_a.y - this.tall * eye - this.lift, Math.max(.3, d)), -mp, mp); } this.hy = damp(this.hy, y, 4.5, dt); this.hp = damp(this.hp, q, 4.5, dt); }
  private lid: { j: Joint; ax: 'x' | 'z' }[] | null = null;
  /** eyes: `shut` 1 asleep; blinks by itself */
  blink(dt: number) { this.bt -= dt; if (this.bt < -.16) this.bt = 1.6 + this.R() * 4.5; const k = Math.max(this.shut, this.bt < 0 ? Math.sin(Math.min(1, -this.bt / .16) * Math.PI) : 0); if (!this.lid) this.lid = ['R', 'L'].map(s => this.b.j['eye_' + s]).filter(Boolean).map(j => { const X = _a.set(1, 0, 0).applyQuaternion(j.w), a = Math.abs(X.y); return { j, ax: a > .7 ? 'x' : 'z' }; }); for (const l of this.lid) l.j.b.scale[l.ax] = 1 - .93 * k; }
  place(dt: number, E: Env) {
    const p = this.p, r = Math.max(.25, this.rad * .7), s = -Math.sin(this.yaw), c = -Math.cos(this.yaw), h = E.soil.h, wet = this.sp.swims ? E.wet(p.x, p.z) : -1e9, g = Math.max(h(p.x, p.z), wet - this.tall * .32); if (this.yS > 1e8 || dt === 0) this.yS = g; this.yS = damp(this.yS, g, 12, dt || 1); p.y = this.yS;
    if (this.dC < 90) { const f = h(p.x + s * r, p.z + c * r), b = h(p.x - s * r, p.z - c * r), R = h(p.x - c * r, p.z + s * r), L = h(p.x + c * r, p.z - s * r); _a.set(s * 2 * r, f - b, c * 2 * r).normalize(); _b.set(-c * 2 * r, R - L, s * 2 * r).normalize(); _c.crossVectors(_b, _a).normalize(); if (_c.y < 0) _c.negate(); this.up.lerp(_c, 1 - Math.exp(-dt * 6)).normalize(); if (this.sp.legs && this.sp.legs.length === 1) this.up.lerp(UP, .8).normalize(); } const root = this.b.root; _z.set(-s, 0, -c); _x.crossVectors(this.up, _z).normalize(); _z.crossVectors(_x, this.up); _m.makeBasis(_x, this.up, _z); root.quaternion.setFromRotationMatrix(_m); root.position.copy(p).addScaledVector(this.up, this.lift - this.sink);
  }
  update(dt: number, E: Env) {
    this.born += dt; this.ts += dt; this.dP = Math.hypot(this.p.x - E.me.x, this.p.z - E.me.z, (this.p.y - E.me.y) * .8); this.dC = this.mid(_a).distanceTo(E.cam); this.tell = Math.max(0, this.tell - dt); this.hush = Math.max(0, this.hush - dt); if (!E.on) this.dP = 1e9; this.mind(dt, E); if (this.v < .02 && this.tv < .02 && !this.goal) this.v = 0; this.move(dt, E); if (!this.ready) return; const u = this.b.mat.userData.u; u.uFade.value = Math.min(1, u.uFade.value + dt * .9); this.place(dt, E);
    /* far off, bones are moved less often */ this.acc += dt; const ev = this.dC < 34 ? 1 : this.dC < 80 ? 2 : 4; this.tick++; if (this.tick % ev) return; const d = Math.min(.12, this.acc); this.acc = 0; const e = E.s.e; this.b.detail(this.tall / Math.max(1, this.dC) * e.h / (2 * Math.tan(e.cam.fov * Math.PI / 360)), this.dC); _a.copy(this.p).sub(E.cam); const behind = this.dC > 26 && _a.dot(E.look) < -4 - this.rad; if (behind) return; this.b.rest(); this.pose(d, E); this.blink(d);
  }
  /** its feet, after the rest has been posed */
  walkOn(dt: number, E: Env, busy: Set<string> | null = null) { if (this.legs && this.dC < 120) this.legs.step(dt, E.soil as any, this.vel, this.up, busy); }
  drop() { this.dead = true; if (this.ready) this.b.dispose(); this.ready = false; }
  shut_(dt: number, k: number) { this.shut = damp(this.shut, k, 2.2, dt); }
  /** how frightened: sudden steps, running, noise, the shadow with the veils */
  scare(dt: number, E: Env, near: number, o = 1) { let f = 0; const T = this.band.trust, quiet = E.crouch ? .5 : 1, d = this.dP / Math.max(.35, 1 - T * .5); if (E.on) { f = Math.max(f, smooth(near, near * .35, d) * (.25 + .75 * smooth(.6, 4, E.mv)) * quiet); if (E.mv > 3.2) f = Math.max(f, smooth(near * 2.1, near * .8, d) * .9 * quiet); } if (E.loud.k > .02) f = Math.max(f, E.loud.k * smooth(260, 40, Math.hypot(this.p.x - E.loud.p.x, this.p.z - E.loud.p.z)) * 1.3); f = Math.max(f, this.band.alarm * .8) * o; const calm = E.herd.calm(this.p.x, this.p.z); f *= 1 - .6 * calm; this.fear = f > this.fear ? damp(this.fear, f, 7, dt) : damp(this.fear, f, .35 + calm * .8, dt); this.heed = damp(this.heed, E.on ? smooth(near * 2.6, near, this.dP) : 0, 1.5, dt); return this.fear; }
  /** a way off, away from what frightens */
  away(E: Env, d: number, from: THREE.Vector3) { const a = Math.atan2(this.p.z - from.z, this.p.x - from.x); for (const q of [0, .5, -.5, 1, -1, 1.6, -1.6]) { const x = this.p.x + Math.cos(a + q) * d, z = this.p.z + Math.sin(a + q) * d; if (!this.bad(E, x, z)) return V(x, 0, z); } return V(this.p.x + Math.cos(a) * d, 0, this.p.z + Math.sin(a) * d); }
}
export const chain = (b: Body, n: string): Chain | undefined => b.chains[n];
export { AX, clamp, damp, smooth, lay };
/** Who lives where, who is about just now, and what lies between them and you */
export class Herd {
  bands: Band[] = []; live: Beast[] = []; env!: Env; private cell = new Map<number, Beast[]>(); private wt = 0; cap: number; rocks: Obst[] = []; /** the one in front of you */ near1: Beast | null = null; private calmL: Beast[] = [];
  constructor(public s: Surface, public specs: Record<string, Spec>, sites: [string, string, number, number, number, number][], private woods: () => { f: Field; r: (n: string, s: number) => number }[]) { this.cap = Math.round(14 + 16 * Math.min(1, profile().veg + .15)); for (const [id, kind, x, z, r, n] of sites) this.bands.push({ id, kind, x, z, r, n, L: [], on: false, goal: V(x, 0, z), gt: 0, mood: 'calm', mt: 0, trust: 0, alarm: 0, mem: null, wait: false }); }
  solid(x: number, z: number, r: number) { const L: Obst[] = this.rocks.filter(o => Math.hypot(o.x - x, o.z - z) < r + o.r); for (const w of this.woods()) w.f.each(x, z, r + 6, (k, X, _y, Z, s) => { const q = w.r(k.n, s); if (q > 0 && Math.hypot(X - x, Z - z) < r + q) L.push({ x: X, z: Z, r: q }); }); return L; }
  private key(x: number, z: number) { return (Math.floor(x / 8) + 4096) * 8192 + Math.floor(z / 8) + 4096; }
  near(x: number, z: number, r: number) { const L: Beast[] = [], n = Math.ceil(r / 8); for (let i = -n; i <= n; i++) for (let j = -n; j <= n; j++) for (const a of this.cell.get(this.key(x + i * 8, z + j * 8)) || []) if (Math.hypot(a.p.x - x, a.p.z - z) < r) L.push(a); return L; }
  /** near a singer nobody is afraid for long */
  calm(x: number, z: number) { let k = 0; for (const a of this.calmL) k = Math.max(k, smooth(24, 7, Math.hypot(a.p.x - x, a.p.z - z))); return k; }
  of(kind: string) { return this.live.filter(a => a.sp.id === kind); }
  open(b: Band) { b.on = true; const sp = this.specs[b.kind]; let h = 7; for (const c of b.id) h = h * 31 + c.charCodeAt(0) | 0; const R = rnd(h); const n = Math.max(1, Math.round(b.n * clamp(.5 + profile().veg * .6, .5, 1))); for (let i = 0; i < n; i++) { const a = sp.mk(sp, b, h + i * 7919), m = b.mem?.[i]; if (m) { a.p.set(m[0], 0, m[1]); a.yaw = m[2]; } else { const q = R() * TAU, d = b.r * (.15 + .55 * Math.sqrt(R())); a.p.set(b.x + Math.cos(q) * d, 0, b.z + Math.sin(q) * d); a.yaw = R() * TAU; for (let t = 0; t < 12 && a.bad(this.env, a.p.x, a.p.z); t++) { const q2 = R() * TAU, d2 = b.r * R(); a.p.set(b.x + Math.cos(q2) * d2, 0, b.z + Math.sin(q2) * d2); } } a.p.y = this.env.soil.h(a.p.x, a.p.z); b.L.push(a); this.live.push(a); a.wake(this.env).catch(e => { console.warn('animal', sp.id, e); this.lose(a); }); } }
  private lose(a: Beast) { a.drop(); const i = this.live.indexOf(a); if (i >= 0) this.live.splice(i, 1); const j = a.band.L.indexOf(a); if (j >= 0) a.band.L.splice(j, 1); }
  shutBand(b: Band) { b.mem = b.L.map(a => [a.p.x, a.p.z, a.yaw]); for (const a of [...b.L]) this.lose(a); b.on = false; b.alarm = 0; }
  update(dt: number, E: Env) {
    this.env = E; const c = E.on ? E.me : E.cam; if ((this.wt -= dt) < 0) { this.wt = .7; const L = this.bands.map(b => ({ b, d: Math.hypot(b.x - c.x, b.z - c.z) - b.r })).sort((p, q) => p.d - q.d); let n = 0; const high = E.cam.y - E.soil.h(E.cam.x, E.cam.z) > 160; for (const { b, d } of L) { const lim = b.on ? 230 : 185; n += b.n; const ok = !high && d < lim && (n <= this.cap || d < 25); if (ok && !b.on) { this.open(b); break; } if (!ok && b.on && (d > lim || high || n > this.cap + 6)) this.shutBand(b); } }
    this.cell.clear(); for (const a of this.live) { const k = this.key(a.p.x, a.p.z); (this.cell.get(k) || this.cell.set(k, []).get(k)!).push(a); } this.calmL = this.live.filter(a => a.sp.id === 'chorister' && a.ready); for (const b of this.bands) if (b.on) { b.alarm = Math.max(0, b.alarm - dt * .12); b.trust = clamp(b.trust + (E.on && E.still > 4 && b.L.some(a => a.dP < 14 && a.fear < .2) ? dt * .012 : 0), 0, 1); b.mt += dt; b.gt -= dt; }
    const d = Math.min(dt, .1); for (const a of [...this.live]) a.update(d, E); this.crowd(d, E);
  }
  /** a body is a body: you cannot stand in one, and it gives way slowly */
  private crowd(dt: number, E: Env) { this.near1 = null; if (!E.on) return; let best = 1e9; for (const a of this.live) { if (!a.ready) continue; const dx = E.me.x - a.p.x, dz = E.me.z - a.p.z, d = Math.hypot(dx, dz) || .01, r = a.rad * .8 + .28, up = E.me.y - a.p.y - a.lift; if (!a.sp.clear && d < r && up < a.tall * .8 && up > -1.7) { const w = (r - d) * Math.min(1, dt * 14); E.me.x += dx / d * w; E.me.z += dz / d * w; } if (a.dP < 34) { const v = a.mid(_a).sub(E.cam), l = v.length(), k = v.dot(E.look) / l; if (k > .93 || l < 3 && k > .7) { const q = l * (1.6 - k); if (q < best) { best = q; this.near1 = a; } } } } }
  dispose() { for (const a of [...this.live]) this.lose(a); this.bands.forEach(b => b.on = false); }
}
void _q; void settings;
