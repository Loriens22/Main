import * as THREE from 'three';
import { sites, Body, BODIES, body, posOf, velOf, spinQ, spinRate, siteQ, siteDir, tiltQ, lambert, kepler, sunAt, DAY, J2000 } from './bodies';
import { clamp, smooth, lerp } from '../core/globals';
/** Navigation core. SI units, body-centred inertial (BCI) vectors in double precision. Rendering frames are derived, never integrated. */
export const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const UP = V(0, 1, 0);
export const mu = (b: Body) => b.GM * 1e9;
/** three clocks: `t` local proper time (also drives ephemerides), `earth` coordinate time at Earth, `ship` aboard PERENNIAL */
export class Clock {
  t: number; earth: number; ship: number; met = 0; start: number; rate = 1;
  constructor(d = Date.UTC(2071, 8, 14, 13, 5)) { this.t = this.start = (d - J2000) / 1000; this.earth = this.t; this.ship = 0; }
  /** dil: Earth seconds per local second; shipDil: ship seconds per local second */
  step(dt: number, dil = 1, shipDil = 1) { this.t += dt; this.met += dt; this.earth += dt * dil; this.ship += dt * shipDil; }
  earthDate() { return new Date(J2000 + this.earth * 1000); }
  get slip() { return this.earth - this.t; }
}
export { sites };
/** a world with two places: which of them the axes stand on. Nothing may be in flight there when this is called */
export function standAt(id: string, i: number) { const s = sites[id]; if (!s?.two || s.at === i) return; s.at = i; [s.lat, s.lon] = s.two[i]; }
/** the first time a world is approached its landing site is fixed on the morning side; afterwards it never moves */
export function siteOf(b: Body, t: number) {
  if (sites[b.id]) return sites[b.id]; if (b.lock) { /* a world that keeps one face to its suns: the site stands where the middle of the two is always `lock` degrees high, in the west */ const D = Math.PI / 180, p = posOf(b, t).negate().normalize().applyQuaternion(spinQ(b, t).invert()), sl = Math.atan2(-p.z, p.x) / D, la = b.site[0], c = Math.sin(b.lock * D) / Math.cos(la * D); return sites[b.id] = { lat: la, lon: +(sl + Math.acos(c) / D).toFixed(3) }; }
  if (b.twin) { /* a world with a moon that never moves: the site lies where that moon stands at the height asked for, in the east; and the pair is turned so that the suns have just come up */ const D = Math.PI / 180, [id, alt, el] = b.twin, m = body(id), la = b.site[0] * D, k = b.R / m.a!; { /* and it is the northern midsummer: the axis leans towards the suns, so they come up far to the left of the moon and light it from the side */ const u = V(); sunAt(b.sys, posOf(b, t), u, t); sites[b.id] = { lat: b.site[0], lon: 0, pole: +(Math.atan2(-u.x, -u.z) + 1e-4).toFixed(5) }; } const pole = sites[b.id].pole!; let c = 0; for (let i = 0; i < 40; i++) { const u = (i + .5) * Math.PI / 80, a = Math.atan2(Math.cos(u) - k, Math.sin(u)); if (a < alt * D) { c = u; break; } } const lon = (m.ph || 0) - Math.acos(Math.cos(c) / Math.cos(la)) / D, s = V(); sunAt(b.sys, posOf(b, t), s, t); s.applyQuaternion(spinQ(b, t).invert()); const de = Math.asin(s.y), sl = Math.atan2(-s.z, s.x), h = Math.acos((Math.sin(el * D) - Math.sin(la) * Math.sin(de)) / (Math.cos(la) * Math.cos(de))); let q = (sl - lon * D - h) % (2 * Math.PI); if (q < 0) q += 2 * Math.PI; const o = body('spelt'), rv = (x: Body) => (x.ph || 0) * D + 2 * Math.PI * ((t / x.P!) % 1); /* the small one is met a hand's breadth above the great one and to its right, at the southern end of its path */ return sites[b.id] = { lat: b.site[0], lon: +lon.toFixed(3), pole, turn: +q.toFixed(5), slip: { spelt: [+(-Math.PI / 2 - rv(o) - q).toFixed(5), +(rv(m) + q - 12 * D + Math.PI / 2).toFixed(5)] } }; }
  if (b.north) { /* the axis leans towards the sun, so in the far north it goes round without setting: at midnight it is just under the northern horizon. It is a few hours before that when somebody first comes */ const D = Math.PI / 180, u = V(); sunAt(b.sys, posOf(b, t), u, t); const pole = +(Math.atan2(-u.x, -u.z) + 1e-4).toFixed(5); sites[b.id] = { lat: b.site[0], lon: 0, pole }; const s = V(); sunAt(b.sys, posOf(b, t), s, t); s.applyQuaternion(spinQ(b, t).invert()); const de = Math.asin(s.y), sl = Math.atan2(-s.z, s.x) / D, [hrs, la2, el] = b.north, w = (x: number) => +(((x + 540) % 360 + 360) % 360 - 180).toFixed(3), l1 = w(sl + 180 - hrs * 3600 / b.rot * 360), l2 = w(sl - Math.acos((Math.sin(el * D) - Math.sin(la2 * D) * Math.sin(de)) / (Math.cos(la2 * D) * Math.cos(de))) / D); return sites[b.id] = { lat: b.site[0], lon: l1, pole, two: [[b.site[0], l1], [la2, l2]], at: 0 }; }
  const lat = b.site[0], q = spinQ(b, t).invert(), s = V(); sunAt(b.sys, posOf(b, t), s, t); s.applyQuaternion(q); const sl = Math.atan2(-s.z, s.x) * 180 / Math.PI; let lon = Math.round(sl + (b.rot > 0 ? -44 : 44)); const el = () => siteDir(la, lon).dot(s); let la = lat; for (let i = 0; i < 30 && el() < .42; i++) { la *= .85; if (el() < .42) lon += (sl - lon) * .12; } return sites[b.id] = { lat: +la.toFixed(3), lon: +lon.toFixed(3) };
}
export interface St { r: THREE.Vector3; v: THREE.Vector3; }
/** A rendering / contact frame. Surface frames rotate with the world: x east, y up, z south, origin on the reference sphere at the site. */
export class Frame {
  q = new THREE.Quaternion(); qi = new THREE.Quaternion(); o = V(); vo = V(); w = V(); surf: boolean; alt0 = 0;
  constructor(public b: Body, surf: boolean) { this.surf = surf; }
  at(t: number) { const b = this.b, s = siteOf(b, t); this.qi.copy(spinQ(b, t)).multiply(siteQ(s.lat, s.lon)); this.q.copy(this.qi).invert(); this.o.copy(UP).applyQuaternion(this.qi).multiplyScalar(b.R * 1000 + this.alt0); this.w.set(0, 1, 0).applyQuaternion(tiltQ(b, new THREE.Quaternion())).multiplyScalar(spinRate(b)); this.vo.crossVectors(this.w, this.o); return this; }
  pos(r: THREE.Vector3, o = V()) { return o.copy(r).sub(this.o).applyQuaternion(this.q); }
  vel(r: THREE.Vector3, v: THREE.Vector3, o = V()) { if (this.surf) { const k = V().crossVectors(this.w, r); return o.copy(v).sub(k).applyQuaternion(this.q); } return o.copy(v).sub(this.vo).applyQuaternion(this.q); }
  rot(q: THREE.Quaternion, o = new THREE.Quaternion()) { return o.copy(this.q).multiply(q); }
  back(p: THREE.Vector3, o = V()) { return o.copy(p).applyQuaternion(this.qi).add(this.o); }
  backV(p: THREE.Vector3, v: THREE.Vector3, o = V()) { const r = this.back(p); o.copy(v).applyQuaternion(this.qi); if (this.surf) o.add(V().crossVectors(this.w, r)); else o.add(this.vo); return o; }
}
/* ---- azimuthal chart of a surface frame: (x, z) = arc length east / south, y = altitude; exact radial distances, C-infinity away from the antipode ---- */
export function toChart(p: THREE.Vector3, R: number, o = V()) { const x = p.x, y = p.y + R, z = p.z, L = Math.hypot(x, y, z), h = Math.hypot(x, z), a = Math.atan2(h, y); const k = h > 1e-9 ? a * R / h : 1; return o.set(x * k, L - R, z * k); }
export function fromChart(c: THREE.Vector3, R: number, o = V()) { const h = Math.hypot(c.x, c.z), a = h / R, L = R + c.y, s = h > 1e-9 ? Math.sin(a) * L / h : 1; return o.set(c.x * s, Math.cos(a) * L - R, c.z * s); }
/* ---- quintic with full boundary state ---- */
export class Quintic {
  c: number[]; constructor(public T: number, p0: number, v0: number, a0: number, p1: number, v1: number, a1: number) { const T2 = T * T, T3 = T2 * T, h = p1 - p0; this.c = [p0, v0, a0 / 2, (20 * h - (8 * v1 + 12 * v0) * T - (3 * a0 - a1) * T2) / (2 * T3), (-30 * h + (14 * v1 + 16 * v0) * T + (3 * a0 - 2 * a1) * T2) / (2 * T3 * T), (12 * h - 6 * (v1 + v0) * T + (a1 - a0) * T2) / (2 * T3 * T2)]; }
  p(t: number) { const c = this.c; return c[0] + t * (c[1] + t * (c[2] + t * (c[3] + t * (c[4] + t * c[5])))); }
  v(t: number) { const c = this.c; return c[1] + t * (2 * c[2] + t * (3 * c[3] + t * (4 * c[4] + t * 5 * c[5]))); }
  a(t: number) { const c = this.c; return 2 * c[2] + t * (6 * c[3] + t * (12 * c[4] + t * 20 * c[5])); }
}
export class Q3 { x: Quintic; y: Quintic; z: Quintic; constructor(public T: number, p0: THREE.Vector3, v0: THREE.Vector3, a0: THREE.Vector3, p1: THREE.Vector3, v1: THREE.Vector3, a1: THREE.Vector3) { const f = (k: 'x' | 'y' | 'z') => new Quintic(T, p0[k], v0[k], a0[k], p1[k], v1[k], a1[k]); this.x = f('x'); this.y = f('y'); this.z = f('z'); } p(t: number, o = V()) { return o.set(this.x.p(t), this.y.p(t), this.z.p(t)); } v(t: number, o = V()) { return o.set(this.x.v(t), this.y.v(t), this.z.v(t)); } }
/* ---- PERENNIAL's trajectory: everything about it is a closed-form function of time ---- */
export interface Orbit { k: 'orbit'; b: string; R: number; u: number[]; w: number[]; t0: number; }
export interface Leg { k: 'leg'; from: string; to: string; c: string; t0: number; t1: number; r: number[]; v: number[]; o0: number[]; o1: number[]; dv0: number; dv1: number; ex?: number[][]; }
export interface Hold { k: 'hold'; b: string; o: number[]; }
export interface Burn { k: 'burn'; b: string; t0: number; T: number; a: number[][]; next: Nav; dv: number; }
export interface Gate { k: 'gate'; t0: number; T: number; back: boolean; }
export type Nav = Orbit | Leg | Hold | Burn | Gate;
const arr = (v: THREE.Vector3) => [v.x, v.y, v.z], vec = (a: number[]) => V(a[0], a[1], a[2]);
/** position (m) relative to body `b` */
export function navState(n: Nav, t: number, o: St = { r: V(), v: V() }): St & { b: Body } {
  if (n.k === 'orbit') { const b = body(n.b), w = Math.sqrt(mu(b) / n.R ** 3), a = w * (t - n.t0), u = vec(n.u), q = vec(n.w); o.r.copy(u).multiplyScalar(Math.cos(a) * n.R).addScaledVector(q, Math.sin(a) * n.R); o.v.copy(u).multiplyScalar(-Math.sin(a) * n.R * w).addScaledVector(q, Math.cos(a) * n.R * w); return { ...o, b }; }
  if (n.k === 'hold') { o.r.copy(vec(n.o)); o.v.set(0, 0, 0); return { ...o, b: body(n.b) }; }
  if (n.k === 'gate') { const s = clamp((t - n.t0) / n.T), l = lerp(18, -18, smoothT(s)); const b = body(l >= 0 !== n.back ? 'furrow' : 'gate2'); o.r.set(0, 0, 0).addScaledVector(V(.6, .1, .79).normalize(), Math.max(3, Math.abs(l)) * 1000); o.v.set(0, 0, 0); return { ...o, b }; }
  if (n.k === 'burn') { const q = new Q3(n.T, ...(n.a.map(vec) as [any, any, any, any, any, any])), s = clamp(t - n.t0, 0, n.T); if (t > n.t0 + n.T) return navState(n.next, t, o); o.r.copy(q.p(s)); o.v.copy(q.v(s)); return { ...o, b: body(n.b) }; }
  const b = body(n.c), s = clamp((t - n.t0) / (n.t1 - n.t0)), off = vec(n.o0).lerp(vec(n.o1), smoothT(s)); if (n.ex) { const [p0, v0, p1, v1] = n.ex.map(vec), T = n.t1 - n.t0, d = t - n.t0; const q = new Q3(T, p0, v0, V(), p1, v1, V()); q.p(d, o.r); q.v(d, o.v); } else { const k = kepler(vec(n.r), vec(n.v), t - n.t0, b.GM); o.r.copy(k.r).multiplyScalar(1000); o.v.copy(k.v).multiplyScalar(1000); } o.r.add(off); return { ...o, b };
}
const smoothT = (s: number) => s * s * s * (s * (s * 6 - 15) + 10);
export const VE = 981000, DRY = 4.2e6, FUEL = 5.8e6;
export interface Plan { to: Body; tof: number; dv: number; fuel: number; ok: boolean; r: THREE.Vector3; v: THREE.Vector3; c: Body; vi0: THREE.Vector3; vi1: THREE.Vector3; dv0: number; dv1: number; ex?: THREE.Vector3[]; arrive: number; }
const root = (b: Body): Body => b.parent ? body(b.parent) : b;
/** patched-conic plan. Within a planet's family the planet is the focus, otherwise the Sun. Beyond the Furrow: guided path, flat cost table */
export function plan(from: Body, to: Body, t: number, tof: number, mass: number, fuel: number): Plan | null {
  const burn = (dv: number) => mass * (1 - Math.exp(-dv / VE)); const esc = (b: Body, vi: number) => { if (b.kind === 'gate') return vi; const R = (b.R + b.orbit) * 1000, vc = Math.sqrt(mu(b) / R); return Math.abs(Math.sqrt(vi * vi + 2 * vc * vc) - vc); };
  if (from.sys !== to.sys) return null; if (from.sys === 'thresher') { const p0 = posOf(from, t).multiplyScalar(1000), v0 = velOf(from, t).multiplyScalar(1000), p1 = posOf(to, t + tof).multiplyScalar(1000), v1 = velOf(to, t + tof).multiplyScalar(1000); const dv = 46000 * Math.sqrt(12 * DAY / tof); const f = burn(dv); return { to, tof, dv, fuel: f, ok: f < fuel, r: p0, v: v0, c: body('thresher'), vi0: v0, vi1: v1, dv0: dv / 2, dv1: dv / 2, ex: [p0, v0, p1, v1], arrive: t + tof }; }
  const same = root(from).id === root(to).id && from.id !== to.id, c = same ? root(from) : body('sun'); const rel = (b: Body, q: number, o = V()) => c.id === 'sun' ? posOf(b, q, o) : b === c ? o.set(0, 0, 0) : posOf(b, q, o).sub(posOf(c, q)); const vr = (b: Body, q: number) => c.id === 'sun' ? velOf(b, q) : b === c ? V() : velOf(b, q).sub(velOf(c, q));
  let r1 = rel(from, t), r2 = rel(to, t + tof); const rot = (v: THREE.Vector3, a: number) => v.clone().applyAxisAngle(V(0, 1, 0), a); if (from === c) r1 = rot(r2, -2.75).setLength(c.R + c.orbit); if (to === c) r2 = rot(r1, 2.75).setLength(c.R + c.orbit); const l = lambert(r1, r2, tof, c.GM); if (!l) return null; const v0 = vr(from, t), v1 = vr(to, t + tof); const w0 = l.v1.clone().sub(v0).multiplyScalar(1000), w1 = l.v2.clone().sub(v1).multiplyScalar(1000); const vc = Math.sqrt(mu(c) / ((c.R + c.orbit) * 1000)); const dv0 = from === c ? Math.abs(w0.length() - vc) : esc(from, w0.length()), dv1 = to === c ? Math.abs(w1.length() - vc) : esc(to, w1.length()); const dv = dv0 + dv1, f = burn(dv); return { to, tof, dv, fuel: f, ok: f < fuel, r: r1, v: l.v1, c, vi0: w0, vi1: w1, dv0, dv1, arrive: t + tof };
}
/** three offers per destination: economical, balanced, fast */
export function offers(from: Body, to: Body, t: number, mass: number, fuel: number): Plan[] {
  const same = root(from).id === root(to).id && from.sys === 'sol'; const d = posOf(from, t).distanceTo(posOf(to, t)); let base: number[]; if (from.sys === 'thresher') base = [30, 12, 5].map(x => x * DAY); else if (same) { const a = to.a || from.a || 4e5, c = root(from); const P = 2 * Math.PI * Math.sqrt(a ** 3 / c.GM); base = [P * .34, P * .18, P * .07]; } else { const AUd = d / 1.496e8, k = Math.max(.35, Math.sqrt(AUd)); base = [310 * k, 170 * k, 80 * k].map(x => x * DAY); }
  const o: Plan[] = []; for (const T of base) { let b: Plan | null = null; for (const m of [.7, .85, 1, 1.18, 1.4]) { const p = plan(from, to, t, T * m, mass, fuel); if (p && (!b || p.dv * (.6 + .4 * m) < b.dv * (.6 + .4 * b.tof / T))) b = p; } if (b) o.push(b); } return o;
}
/** circular parking orbit that crosses above the landing site at time tPass */
export function parking(b: Body, tPass: number, hint: THREE.Vector3): Orbit {
  const R = (b.R + b.orbit) * 1000; const s = new Frame(b, true).at(tPass).o.clone().normalize(); if (!b.land) s.copy(hint).normalize(); let n = hint.clone().addScaledVector(s, -hint.dot(s)); if (n.lengthSq() < 1e-6) n = V(0, 1, 0).addScaledVector(s, -s.y); n.normalize(); const w = V().crossVectors(n, s).normalize(); return { k: 'orbit', b: b.id, R, u: arr(s), w: arr(w), t0: tPass };
}
/** same orbit, phased so the ship is over the lit side at time t, half an hour before the terminator */
export function dayside(o: Orbit, t: number, lead = .75): Orbit { const b = body(o.b), d = V(); sunAt(b.sys, posOf(b, t), d, t); const w = Math.sqrt(b.GM * 1e9 / o.R ** 3), th = Math.atan2(d.dot(vec(o.w)), d.dot(vec(o.u))) - lead; return { ...o, t0: t - th / w }; }
/** station-keeping offset from either mouth of the Furrow, metres */
export const HOLD: [number, number, number] = [10.8e3, 1.8e3, 14.22e3];
export const orbitNormal = (o: Orbit) => V().crossVectors(vec(o.u), vec(o.w)).normalize();
export const period = (o: Orbit) => 2 * Math.PI * Math.sqrt(o.R ** 3 / mu(body(o.b)));
export const vecArr = arr; export const arrVec = vec;
/* ---- atmosphere and gravity ---- */
const RHO: Record<string, [number, number]> = { earth: [1.225, 8400], mars: [.02, 11100], venus: [65, 15900], titan: [5.4, 21000], tarn: [.92, 9000], rime: [.8, 9500], loam: [1.02, 9000], jupiter: [.9, 27000], saturn: [.7, 59000], uranus: [.9, 27700], neptune: [.95, 20000], lyravia: [1.18, 9800], cindervale: [.24, 10400], verdantis: [1.36, 9400], nivalith: [.105, 11800], vespera: [.42, 8800], serenara: [1.24, 9700] };
export const rho = (b: Body, h: number) => { const a = RHO[b.id]; return a ? a[0] * Math.exp(-Math.max(-2000, h) / a[1]) : 0; };
export const sound = (b: Body) => ({ venus: 410, titan: 194, jupiter: 900, saturn: 780, uranus: 700, neptune: 680, mars: 240, cindervale: 262, nivalith: 248 } as any)[b.id] || 340;
export function gravAt(b: Body, r: THREE.Vector3, o = V()) { const d = r.length(); return o.copy(r).multiplyScalar(-mu(b) / (d * d * d)); }
/* ---- powered guidance ---- */
export interface Path { T: number; b: Body; st: (s: number, o: St) => St; phase: (s: number) => string; kind: 'land' | 'ascend' | 'dock' | 'undock' | 'launch' | 'hop'; /** clock factor at s: long burns run faster than real time, both ends run at real time */ rate?: (s: number) => number; /** end of each booster burn, seconds */ stage?: number[]; }
/** seconds a burn needs to change speed by v and height by h at about four g */
export const burnT = (v: number, h: number, min: number) => clamp(Math.max(v / 20, Math.sqrt(h * .2)), min, 1100);
/** speed of a circular orbit over the turning ground */
export const relV = (o: Orbit) => { const b = body(o.b), w = Math.sqrt(mu(b) / o.R ** 3); return Math.abs(o.R * w - spinRate(b) * o.R * Math.sign(orbitNormal(o).dot(V(0, 1, 0).applyQuaternion(tiltQ(b, new THREE.Quaternion()))))); };
/** drops back to real time around each of the moments in `at`, so that they can be watched */
export const linger = (f: (s: number) => number, at: number[], before = 3, after = 9) => (s: number) => { let k = 1; for (const a of at) k *= 1 - smooth(a - before - 5, a - before, s) * (1 - smooth(a + after, a + after + 10, s)); return 1 + (f(s) - 1) * k; };
/** fits T seconds of flight into `real` seconds of play, with the first `head` and last `tail` seconds in real time */
export function pace(T: number, head: number, tail: number, real: number): (s: number) => number {
  if (T <= real) return () => 1; const rm = Math.min(70, .2 * (T - head - tail)), w = (s: number) => smooth(head, head + rm, s) * (1 - smooth(T - tail - rm, T - tail, s)); const f = (N: number, s: number) => Math.exp(Math.log(N) * w(s)); const dur = (N: number) => { let a = 0; for (let i = 0; i < 400; i++) a += T / 400 / f(N, (i + .5) * T / 400); return a; }; let lo = 1, hi = 400; for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; if (dur(m) > real) lo = m; else hi = m; } return s => f(hi, s);
}
/** descent: arrive over the pad at t0+T1, then a vertical leg. s = seconds since t0 */
export function descent(b: Body, t0: number, r0: THREE.Vector3, v0: THREE.Vector3, pad: THREE.Vector3, T1 = 96, T2 = 14, hover = 70, real = 107): Path {
  const f = new Frame(b, true), R = b.R * 1000, chart = (s: number, r: THREE.Vector3) => toChart(f.at(t0 + s).pos(r), R); const h = .05, g = gravAt(b, r0); const P = (s: number) => r0.clone().addScaledVector(v0, s).addScaledVector(g, s * s / 2); const c0 = chart(0, r0), cp = chart(h, P(h)), cm = chart(-h, P(-h)); const cv = cp.clone().sub(cm).multiplyScalar(1 / (2 * h)), ca = cp.add(cm).addScaledVector(c0, -2).multiplyScalar(1 / (h * h)); const pc = toChart(pad, R); const A = new Q3(T1, c0, cv, ca, pc.clone().setY(pc.y + hover), V(0, -hover * .55 / T2, 0), V()), B = new Q3(T2, pc.clone().setY(pc.y + hover), V(0, -hover * .55 / T2, 0), V(), pc, V(0, -.35, 0), V());
  return mk(b, t0, T1 + T2, s => s < T1 ? A.p(s) : B.p(Math.min(T2, s - T1)), s => s < 9 ? 'Deorbit attitude' : s < T1 - 25 ? 'Braking burn' : s < T1 ? 'Approach' : 'Vertical descent', 'land', T1 > 96 ? pace(T1 + T2, 8, T2 + 24, real) : undefined);
}
/** ascent from a pad to a moving inertial target state */
export function ascent(b: Body, t0: number, pad: THREE.Vector3, target: (s: number) => THREE.Vector3, T = 72, T0 = 8, rise = 60, real = 72): Path {
  const f = new Frame(b, true), R = b.R * 1000, chart = (s: number) => toChart(f.at(t0 + s).pos(target(s)), R); const h = .05, c1 = chart(T), cp = chart(T + h), cm = chart(T - h), cv = cp.clone().sub(cm).multiplyScalar(1 / (2 * h)), ca = cp.add(cm).addScaledVector(c1, -2).multiplyScalar(1 / (h * h)); const pc = toChart(pad, R); const v1 = rise * 1.9 / T0; const A = new Q3(T0, pc, V(), V(), pc.clone().setY(pc.y + rise), V(0, v1, 0), V(0, 6, 0)), B = new Q3(T - T0, pc.clone().setY(pc.y + rise), V(0, v1, 0), V(0, 6, 0), c1, cv, ca);
  return mk(b, t0, T, s => s < T0 ? A.p(Math.max(0, s)) : B.p(Math.min(T - T0, s - T0)), s => s < T0 ? 'Lift-off' : s < Math.min(T * .3, 40) ? 'Climb out' : s < T - 15 ? 'Orbital insertion burn' : 'Rendezvous trim', 'ascend', T > 72 ? pace(T, 12, 12, real) : undefined);
}
export function mk(b: Body, t0: number, T: number, c: (s: number) => THREE.Vector3, phase: (s: number) => string, kind: Path['kind'], rate?: Path['rate']): Path { const f = new Frame(b, true), R = b.R * 1000; const at = (s: number, o: THREE.Vector3) => { fromChart(c(s), R, o); return f.at(t0 + s).back(o, o); }; const a = V(), d = V(); return { T, b, kind, phase, rate, st: (s, o) => { const h = .02; at(s, o.r); if (s < h) { at(s + h, a); o.v.copy(a).sub(o.r).multiplyScalar(1 / h); } else if (s > T - h) { at(s - h, d); o.v.copy(o.r).sub(d).multiplyScalar(1 / h); } else { at(s + h, a); at(s - h, d); o.v.copy(a).sub(d).multiplyScalar(1 / (2 * h)); } return o; } }; }
/** how far uprange the braking burn starts for a given closing speed */
export const lead = (v: number, T1 = 96) => .43 * v * T1;
/** seconds until PERENNIAL's orbit next passes `ahead` metres before (land) or after (return) the site; also the plane trim that needs */
export function window_(o: Orbit, t: number, mode: 'land' | 'return', T: number, far = 0): { wait: number; orbit: Orbit; dv: number } {
  const b = body(o.b), P = period(o), w = 2 * Math.PI / P, vrel = relV(o), T1 = T, ahead = (far || lead(vrel, T1)) / o.R, f = new Frame(b, true), n0 = orbitNormal(o), now = navState(o, t).r.clone().normalize();
  const at = (W: number) => { const s = f.at(t + W + T1).o.clone().normalize(), n = n0.clone().addScaledVector(s, -n0.dot(s)); if (n.lengthSq() < 1e-8) n.copy(n0); n.normalize(); const u = now.clone().addScaledVector(n, -now.dot(n)).normalize(), q = V().crossVectors(n, u); const site = Math.atan2(s.dot(q), s.dot(u)); /* where PERENNIAL is at t+W+T1, minus where it should be */ const d = mode === 'land' ? w * W - (site - ahead) : w * (W + T1) - (site + ahead); return { d: Math.atan2(Math.sin(d), Math.cos(d)), u, q, n }; };
  const N = 96, span = P * 2.2; let W = 0, p = at(0); for (let i = 1; i <= N; i++) { const W2 = span * i / N, q = at(W2); if (p.d <= 0 && q.d > 0 && q.d - p.d < 2) { let lo = W2 - span / N, hi = W2; for (let k = 0; k < 40; k++) { const m = (lo + hi) / 2; if (at(m).d > 0) hi = m; else lo = m; } W = hi; break; } p = q; }
  const e = at(W); const orbit: Orbit = { k: 'orbit', b: o.b, R: o.R, u: arr(e.u), w: arr(e.q), t0: t }; return { wait: W, orbit, dv: 2 * o.R * w * Math.sin(Math.acos(clamp(n0.dot(e.n), -1, 1)) / 2) };
}
void BODIES; void lerp;
