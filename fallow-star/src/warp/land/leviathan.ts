import * as THREE from 'three';
import { clamp, damp, lerp, profile, smooth } from '../../core/globals';
import { voice } from '../../deep/voice';
import { AX, Body, type Chain, type Joint } from '../../deep/beast';
import { raw } from '../../deep/parts';
import { W as DEEP } from '../../deep/medium';
import { clone as cloneSkin } from 'three/examples/jsm/utils/SkeletonUtils.js';
import { hideMat } from './skin';
import { Spray } from './wake';
import { bed, DOOR, REEF } from './seramap';
import type { SeraLand } from './seraland';
import type { Surface } from '../../space/surface';
import SONG from './song.json';
/** THE AURORAL LEVIATHAN. There is one of it. Eighty-one metres, ninety tonnes, no teeth. It goes its round through the open sea between the reef and the door, comes up to breathe, sings, and every so often leaves the water altogether. All of that is one path: the spine lies where the head has been, so it bends in its turns, lags behind them, and hangs in an arc when it jumps. */
type V3 = THREE.Vector3; const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), Q4 = THREE.Quaternion, TAU = Math.PI * 2, wrap = (a: number) => { a = (a + Math.PI) % TAU; return a < 0 ? a + Math.PI : a - Math.PI; };
const _a = V(), _b = V(), _c = V(), _d = V(), _q = new Q4(), _q0 = new Q4(), _m = new THREE.Matrix4(), UP = V(0, 1, 0), Y = V(0, 1, 0);
const SC = 10, /** where the spine's joints stand behind the middle, metres */ AT = [-4.5, 1.5, 7.5, 13.5, 19.5, 25, 30, 34.5, 38.5, 42.5], LEN = 81;
export type Tune = keyof typeof SONG; type St = 'roam' | 'rise' | 'come' | 'look' | 'dive' | 'run' | 'air' | 'after';
const len = (k: Tune) => { const L = SONG[k], q = L[L.length - 1]; return q[0] + q[1]; };
/** its round: angle about the reef, how far out. Open water all of it */
const ROUND: [number, number][] = [[-.2, 760], [.25, 1250], [.55, 1900], [.10, 2300], [-.45, 2050], [-.95, 1500], [-1.45, 1050], [-2.05, 900], [-2.75, 980], [2.75, 1080], [2.1, 1020], [1.5, 1150], [.95, 900], [.45, 700]];
export class Leviathan {
  body: Body | null = null; p = V(-300, -36, -1100); v = V(); yaw = 0; pitch = 0; roll = 0; u = 5; st: St = 'roam'; ts = 0; q = new Q4(); private f = V(0, 0, -1); private yr = 0; private pr = 0;
  private trail: V3[] = []; private i = 0; private depth = -38; private tNext = 70; private tSing = 14; private tCall = 0; private goal = V(); private ph = 0; private beat = 1; private seed = 7; private t = 0; private saveT = 0; private open = .5; private curlY = 0;
  /** what it sings now, and how far on */ tune: Tune | null = null; last: Tune = 'line'; private tt = 0; level = 0; hz = 0; private pulse = 0;
  /** the parts that go through the surface: which joint, how thick, was it above */ private pts: { j: Joint | null; r: number; o: V3; up: boolean; y: number; p: V3 }[] = []; private rain = new Spray(profile().msaa === 0 ? 700 : 1700); private bub = new Spray(260); private flash = 0; private hush = 0; /** it told somebody that it is coming up */ private told = 0; private blowT = 0; private blows = 0; private spun = 0; private ring: { x: number; z: number; t: number; k: number } | null = null; private calls = 0; private gone = false; near_ = 1e9;
  constructor(private s: Surface, private L: SeraLand, private book: any, private say: (k: string, d: number, a: number) => void) {
    const b = book.levi; if (b && Array.isArray(b.p)) { this.p.fromArray(b.p); this.yaw = b.y || 0; this.i = b.i || 0; this.tNext = b.t ?? 70; this.seed = b.s || 7; this.p.y = Math.min(-30, this.p.y); } else { this.i = 12; const [x, z] = this.way(12); this.p.set(x, -38, z); this.yaw = 1.2; }
    for (const s_ of [this.rain, this.bub]) { s.root.add(s_.pts); s_.floor = (x, z) => L.sea.at(x, z); } this.bub.g = -1.1; this.bub.floor = () => -1e9; void this.wake();
  }
  private R() { let s = this.seed; s ^= s << 13; s ^= s >>> 17; s ^= s << 5; this.seed = s >>> 0 || 7; return (this.seed % 100003) / 100003; }
  private way(i: number): [number, number] { const [a, r] = ROUND[((i % ROUND.length) + ROUND.length) % ROUND.length]; return [REEF.x + Math.sin(a) * r, REEF.z - Math.cos(a) * r]; }
  private async wake() {
    const src = cloneSkin(await raw('b_leviathan')) as THREE.Group; if (this.gone) return; const w = DEEP.uAirK.value, x0 = w.x; w.x = 0; let b: Body; try { b = new Body('leviathan', src, {}, SC, (part, same) => hideMat('leviathan', { thru: .55, day: .55, night: 2.6, rough: .92, run: [1.1, 15, .55], cell: .6, wet: .75, bump: .9 }, part, same)); } finally { w.x = x0; }
    b.root.name = 'leviathan'; this.body = b; this.s.root.add(b.root); b.root.visible = false; const J = b.j, P = (n: string | null, r: number, x = 0, y = 0, z = 0) => this.pts.push({ j: n ? J[n] || null : null, r, o: V(x, y, z), up: false, y: -99, p: V() });
    P('head', 3.2, 0, 0, -8); P('neck', 5.2); P('root', 6.2); P('spine_01', 5.6); P('spine_03', 3.8); P('spine_05', 2.4); P('spine_07', 1.5); P('peta_R_01', 1.6); P('peta_L_01', 1.6); P('winga_R_03', 1.5); P('winga_L_03', 1.5); P('wingb_R_02', 1.1); P('wingb_L_02', 1.1);
    this.trail = []; for (let i = 0; i < 100; i++) this.trail.push(this.p.clone().addScaledVector(this.f.set(-Math.sin(this.yaw), 0, -Math.cos(this.yaw)), -i));
  }
  // ---------------------------------------------------------------- asked from outside
  /** where it is, for the chart and for whoever wants to follow */ near() { return this.p; }
  /** the call one hears just now, or heard last */ phrase(): Tune { return this.tune || this.last; }
  /** somebody has sent its own line back into the water */
  call() { this.tCall = 2.6; this.calls++; }
  /** is it in the air, and in this direction from the eye */
  leaps(d: V3) { if (this.st !== 'air' || this.p.y < this.L.sea.at(this.p.x, this.p.z) + 1) return false; const c = this.eye; _a.copy(this.p).sub(c); const l = _a.length(); return l < 1800 && _a.dot(d) / l > Math.cos(.34 + Math.atan(30 / l)); }
  private eye = V();
  /** a look that meets it: the line from its brow to its tail, as thick as it is */
  aimed(o: V3, d: V3, until: number): { m: any; t: number } | null {
    if (!this.body || !this.body.root.visible) return null; const T = this.trail; let b: any = null, bt = until; for (let i = 0; i < 9; i++) { const k = i * 8 - 24, q = k <= 0 ? _a.copy(this.p).addScaledVector(this.f, -k) : _a.copy(T[Math.min(T.length - 1, k)]), r = i < 1 ? 3 : i < 5 ? 6.6 : 3.4; _b.copy(q).sub(o); const t = _b.dot(d); if (t < 1 || t > bt) continue; if (_b.addScaledVector(d, -t).length() > r) continue; bt = t; b = { id: 'leviathan', x: this.p.x, y: this.p.y - 6, z: this.p.z, r: 14, h: 13, key: 'levi' }; } return b ? { m: b, t: bt } : null;
  }
  // ---------------------------------------------------------------- the song
  private sing(k: Tune) { if (this.tune) return; this.tune = this.last = k; this.tt = 0; this.tSing = len(k) + 34 + this.R() * 46; const L = this.L, wet = L.wet || L.deep > 0; voice.play('lv_' + k, wet ? 1.25 : this.p.y > -9 ? .85 : .55, this.p, wet ? 2600 : 1500); }
  private hum(dt: number) {
    if (this.tune) { this.tt += dt; let v = 0, h = 0; for (const [t0, d, a, b, k] of SONG[this.tune]) { const x = (this.tt - t0) / d; if (x < 0 || x > 1) continue; const e = Math.sin(Math.PI * Math.min(1, x * 1.0)) ** .5 * k; if (e > v) { v = e; h = a * Math.pow(b / a, x * x * (3 - 2 * x)); } } this.level = v; if (h) this.hz = h; if (this.tt > len(this.tune) + .4) this.tune = null; } else this.level = damp(this.level, 0, 3, dt);
    this.pulse = damp(this.pulse, this.level, 5, dt); if ((this.tSing -= dt) < 0) this.sing(this.near_ > 1300 ? 'long' : this.st === 'come' || this.st === 'look' ? 'ask' : 'line'); if (this.tCall > 0 && (this.tCall -= dt) <= 0) { this.tune = null; this.sing('ask'); if (this.st === 'roam' || this.st === 'rise' || this.st === 'look') { this.to('come'); this.tNext = Math.min(this.tNext, 60); } }
  }
  // ---------------------------------------------------------------- what it wants
  private to(k: St) { this.st = k; this.ts = 0; }
  private mind(dt: number, me: V3, boat: V3 | null) {
    const p = this.p, G = this.goal; this.ts += dt; const lv = this.L.sea.at(p.x, p.z); let want = 5.4, deep = this.depth;
    if (this.st === 'roam') { const [x, z] = this.way(this.i); G.set(x, 0, z); if (Math.hypot(x - p.x, z - p.z) < 190) { this.i = (this.i + 1) % ROUND.length; this.depth = -26 - this.R() * 34; } want = 5.6 + 1.6 * Math.sin(this.t * .021); if ((this.tNext -= dt) < 0) { const far = Math.hypot(me.x - p.x, me.z - p.z); if (far < 1500 && this.room() && (this.book.leapt ?? 0) * 2 <= (this.book.blew ?? 0) + 1) this.wind(); else { this.to('rise'); this.blows = 3 + (this.R() * 3 | 0); this.blowT = 3; } } if (this.near_ < 620 && this.ts > 60 && this.R() < dt * .010) this.to('look'); }
    else if (this.st === 'rise') { /* up to breathe: the back stands out of the water, the crest first */ deep = lv - 2.9 - (this.blows > 0 ? 0 : 20); want = 4.4; if (p.y > lv - 5.4 && this.blows > 0 && (this.blowT -= dt) < 0) { this.blowT = 7 + this.R() * 5; this.blows--; this.blow(); } if (this.blows <= 0 && this.ts > 14) { this.book.blew = (this.book.blew ?? 0) + 1; this.tNext = 80 + this.R() * 90; this.depth = -30 - this.R() * 30; this.to('roam'); } }
    else if (this.st === 'come') { /* somebody has answered: as near as it is wise, which it knows better than we do */ const a = Math.atan2(p.x - REEF.x, -(p.z - REEF.z)), l = clamp(a, -1.15, 1.0), A = l + (this.calls % 2 ? .45 : -.45); G.set(REEF.x + Math.sin(A) * 520, 0, REEF.z - Math.cos(A) * 520); want = 9.5; deep = -24; const d = Math.hypot(G.x - p.x, G.z - p.z); if (d < 140 || this.ts > 210) { if (this.room() && this.calls > 0) { this.calls = 0; this.wind(); } else { this.to('rise'); this.blows = 4; this.blowT = 2; } } }
    else if (this.st === 'look') { /* it goes round what interests it, once or twice, at a distance */ const o = boat && Math.hypot(boat.x - p.x, boat.z - p.z) < 900 ? boat : me, a = Math.atan2(p.x - o.x, p.z - o.z) + .55, r = Math.max(170, Math.hypot(o.x - REEF.x, o.z - REEF.z) < 330 ? 470 : 170); const c = r > 200 ? _c.set(REEF.x, 0, REEF.z) : _c.copy(o); const A = r > 200 ? Math.atan2(p.x - c.x, p.z - c.z) + .35 : a; G.set(c.x + Math.sin(A) * r, 0, c.z + Math.cos(A) * r); want = 5; deep = -13; if (this.ts > 75) { this.to('rise'); this.blows = 3; this.blowT = 3; } }
    else if (this.st === 'dive') { want = 8.5; deep = Math.max(-88, bed(p.x, p.z) + 26); if (this.ts > 5 && this.tune === null && this.last !== 'glad') this.sing('glad'); if ((p.y < deep + 9 && this.ts > 9) || this.ts > 26) this.to('run'); }
    else if (this.st === 'run') { want = 31; }
    else if (this.st === 'after') { want = 7; deep = -34; if (this.ts > 12) { this.to('roam'); this.tNext = 150 + this.R() * 160; } }
    return [want, deep] as const;
  }
  /** enough water under it and nothing it could come down on */
  private room() { const p = this.p, r = Math.hypot(p.x - REEF.x, p.z - REEF.z); if (r < 440 || bed(p.x, p.z) > -112) return false; const B = this.L.boat; for (let k = 40; k < 330; k += 58) { const x = p.x - Math.sin(this.yaw) * k, z = p.z - Math.cos(this.yaw) * k; if (bed(x, z) > -96 || Math.hypot(x - REEF.x, z - REEF.z) < 400) return false; if (B && B.side === 0 && Math.hypot(B.hull.p.x - x, B.hull.p.z - z) < 150) return false; } return true; }
  private wind() { this.to('dive'); this.last = this.last === 'glad' ? 'line' : this.last; this.told = 1; const a = Math.atan2(this.p.x - this.eye.x, -(this.p.z - this.eye.z)); this.say('leap', Math.hypot(this.p.x - this.eye.x, this.p.z - this.eye.z), a); }
  // ---------------------------------------------------------------- how it gets there
  private swim(dt: number, me: V3) {
    const p = this.p, B = this.L.boat, bt = B && B.side === 0 && !B.moored ? B.hull.p : null; const [want, deep] = this.mind(dt, me, bt), lv = this.L.sea.at(p.x, p.z), G = this.goal, air = this.st === 'air', run = this.st === 'run' || this.st === 'dive';
    if (!air) {
      let ax = -Math.sin(this.yaw), az = -Math.cos(this.yaw); if (!run && this.st !== 'after') { ax = G.x - p.x; az = G.z - p.z; const l = Math.hypot(ax, az) || 1; ax /= l; az /= l; }
      /* stays clear of the reef, of rocks, of anything small */ const off = (x: number, z: number, r: number, w: number) => { const dx = p.x - x, dz = p.z - z, d = Math.hypot(dx, dz) || 1; if (d > r) return; const k = (1 - d / r) * w; ax += (dx / d + (-dz / d) * .5) * k; az += (dz / d + (dx / d) * .5) * k; }; off(REEF.x, REEF.z, 560, 5); if (bt) off(bt.x, bt.z, 210, 5); if (this.L.wet || me.y < 3) off(me.x, me.z, 190, 5); off(DOOR.x, DOOR.z, 700, 3);
      for (const s of [0, .7, -.7]) { const a = this.yaw + s, x = p.x - Math.sin(a) * 130, z = p.z - Math.cos(a) * 130; if (bed(x, z) > -62) { ax += Math.sin(a) * 1.6 - Math.cos(a) * .8; az += Math.cos(a) * 1.6 + Math.sin(a) * .8; } }
      const e = wrap(Math.atan2(-ax, -az) - this.yaw), lim = .030 + this.u * .0075; this.yr = damp(this.yr, clamp(e * .55, -lim, lim), .9, dt); this.yaw = wrap(this.yaw + this.yr * dt);
      const top = lv - 2.4, y = Math.min(deep, top), P = this.st === 'run' ? 1.0 : clamp((y - p.y) * .030, this.st === 'dive' ? -.95 : -.42, .34); this.pr = damp(this.pr, clamp((P - this.pitch) * 1.2, -.42, this.st === 'run' ? .50 : .20), this.st === 'run' ? 3 : 1.4, dt); this.pitch = clamp(this.pitch + this.pr * dt, -1.2, 1.25); this.u += clamp(want - this.u, -1.2, this.st === 'run' && this.pitch > .25 ? 5.2 : .75) * dt * (want > this.u ? 1 : .8);
      this.roll = damp(this.roll, clamp(-this.yr * 5.5, -.6, .6), .9, dt); this.f.set(-Math.sin(this.yaw) * Math.cos(this.pitch), Math.sin(this.pitch), -Math.cos(this.yaw) * Math.cos(this.pitch)); this.v.lerp(_a.copy(this.f).multiplyScalar(this.u), 1 - Math.exp(-dt * 2.6)); if (this.st !== 'run' && p.y > lv - 2.2) this.v.y -= 3 * dt;
      if (this.st === 'run' && p.y > lv - 5) { this.to('air'); this.spun = this.R() < .5 ? -1 : 1; this.v.copy(this.f).multiplyScalar(Math.max(24, this.u)); } if (this.st === 'run' && this.ts > 24) this.to('after');
    } else { /* thrown: only its weight has a say now, until there is water under it again */
      const out = clamp((p.y - lv + 22) / 30, 0, 1), into = p.y < lv + 3 && this.v.y < 0; this.v.y -= 9 * dt * (into ? 0 : out); if (into) { this.v.multiplyScalar(Math.exp(-dt * .85)); this.v.y += (p.y < lv - 14 ? 3.4 : 1.2) * dt; } _a.copy(this.v).normalize(); const k = 1 - Math.exp(-dt * (into ? .9 : .80)); this.f.lerp(_a, k).normalize(); this.yaw = Math.atan2(-this.f.x, -this.f.z); this.pitch = Math.asin(clamp(this.f.y, -1, 1)); this.roll += this.spun * dt * (into ? 0 : .42 * smooth(.6, 2.2, this.ts)); this.u = this.v.length();
      if (p.y < lv - 15 && this.v.y < 2 || this.ts > 14) { this.to('after'); this.book.leapt = (this.book.leapt ?? 0) + 1; this.pr = this.yr = 0; this.u = clamp(this.v.dot(this.f), 3, 9); this.roll = wrap(this.roll); }
    }
    const lo = bed(p.x, p.z) + 13; p.addScaledVector(this.v, dt); if (p.y < lo) { p.y = lo; this.v.y = Math.max(0, this.v.y); }
    /* the way it has come, a point a metre */ const T = this.trail; if (T.length) { let l = _a.copy(p).sub(T[0]).length(), n = 0; while (l >= 1 && n++ < 8) { const q = T.pop()!; q.copy(T[0]).addScaledVector(_a.normalize(), 1); T.unshift(q); l -= 1; _a.copy(p).sub(T[0]); } }
  }
  /** a point on the way it has come, `d` metres behind the middle */
  private back(d: number, o: V3) { const T = this.trail; if (d <= 0) return o.copy(this.p).addScaledVector(this.f, -d); const l = _d.copy(this.p).sub(T[0]).length(); if (d < l) return o.copy(this.p).lerp(T[0], d / Math.max(l, 1e-4)); const x = Math.min(T.length - 1.001, d - l), i = Math.floor(x); return o.copy(T[i]).lerp(T[i + 1], x - i); }
  // ---------------------------------------------------------------- the body
  private P: V3[] = AT.map(() => V());
  private lie(c: Chain) { const b = this.body!, par = c.j[0].b.parent!; par.updateWorldMatrix(true, false); const w = par.getWorldQuaternion(_q0); for (let i = 0; i < c.j.length; i++) { const j = c.j[i], q = w.clone().multiply(j.r); _a.copy(Y).applyQuaternion(q); _b.copy(this.P[Math.min(i + 1, AT.length - 1)]).sub(this.P[Math.min(i, AT.length - 2)]).normalize(); _q.setFromUnitVectors(_a, _b); const r = _q.clone().multiply(q); j.b.quaternion.copy(w).invert().multiply(r); w.copy(r); } void b; }
  private pose(dt: number) {
    const b = this.body!, J = b.j, air = this.st === 'air', fast = smooth(8, 24, this.u), t = this.t; b.rest(); const f = this.f; _c.copy(f).negate(); _a.crossVectors(UP, _c); if (_a.lengthSq() < 1e-4) _a.set(1, 0, 0); _a.normalize(); _b.crossVectors(_c, _a); _m.makeBasis(_a, _b, _c); this.q.setFromRotationMatrix(_m).multiply(_q.setFromAxisAngle(AX.z, this.roll)); b.root.quaternion.copy(this.q); b.root.position.copy(this.p);
    /* the beat: slow, from the shoulders to the flower at the end, up and down as in whales */ const hz = (.115 + .030 * this.u) * (air ? .35 : 1) * (this.st === 'rise' ? .8 : 1); this.ph += dt * hz * TAU; this.beat = damp(this.beat, air ? .45 : .75 + .9 * fast + .5 * smooth(0, .15, Math.abs(this.yr)), 1.2, dt); const amp = this.beat * 3.4; _d.set(0, 1, 0).applyQuaternion(this.q); const up = _d.clone(); this.curlY = damp(this.curlY, air ? smooth(.4, 2.4, this.ts) : 0, 1.4, dt);
    for (let i = 0; i < AT.length; i++) { const s = Math.max(0, AT[i]) / 42.5; this.back(AT[i], this.P[i]).addScaledVector(up, amp * Math.pow(s, 1.55) * Math.sin(this.ph - s * 3.9) - this.curlY * 6 * s * s); } const heave = amp * .05 * Math.sin(this.ph + .9); b.root.position.addScaledVector(up, heave); b.root.updateMatrixWorld(true); const C = b.chains; this.lie(C.spine); b.turn(J.neck, AX.x, -.05 * Math.sin(this.ph + 1.3) * this.beat + (air ? .10 : 0)); b.turn(J.head, AX.x, .04 * Math.sin(this.ph + .6) + .10 * this.pulse * Math.sin(t * .9)); b.turn(J.neck, AX.y, clamp(this.yr * 1.8, -.22, .22)); b.turn(J.head, AX.y, clamp(this.yr * 1.6, -.2, .2) + .05 * Math.sin(t * .23));
    /* four wings. They row when it wants to get on and are held out when it does not; the inner pair banks in the turns */
    const row = lerp(.34, .20, fast) * (air ? .25 : 1), fold = air ? .55 * (1 - smooth(.3, 1.8, this.ts)) : .55 * fast, lift = air ? .50 * smooth(.5, 2.2, this.ts) : .10; for (const s of [1, -1]) { const S = s > 0 ? 'R' : 'L'; [['winga_' + S, .5, 1], ['wingb_' + S, .5 - 1.35, .8]].forEach(([n, o, k]) => { const c = C[n as string]; if (!c) return; const P = this.ph * .5 + (o as number) * 2, K = k as number; for (let i = 0; i < c.j.length; i++) { const g = i / c.j.length, a = (i ? .55 : 1) * row * K * Math.sin(P - g * 2.0) + (i ? .5 : 1) * lift * .55 + (i === 0 ? s * clamp(this.yr * 2.4, -.32, .32) : 0); b.turn(c.j[i], AX.z, s * a); if (i === 0) { b.turn(c.j[i], AX.x, .42 * row * Math.cos(P) * K + (this.pitch - this.f.y * .2) * .05); } if (i < 3) b.turn(c.j[i], AX.y, -s * fold * (i ? .34 : .62)); } }); }
    /* the flower opens when it glides and shuts when it hurries */ this.open = damp(this.open, air ? .55 : lerp(.42, -.10, fast) + .20 * this.pulse, 1.1, dt); for (const [n, a] of [['peta', .10], ['petb', .86], ['petc', -.72]] as const) for (const s of [1, -1]) { const c = C[`${n}_${s > 0 ? 'R' : 'L'}`]; if (!c) continue; _a.set(-Math.sin(a), s * Math.cos(a), 0); const w = .16 * Math.sin(this.ph - 4.6 + a) * this.beat; c.j.forEach((j, i) => { b.turn(j, _b.copy(_a), this.open * (i ? .30 : .60) + .05 * Math.sin(t * .8 + a * 3 + i)); b.turn(j, AX.x, w * (.5 + i * .4)); }); } { const c = C.petd_M; if (c) c.j.forEach((j, i) => { b.turn(j, AX.x, -this.open * (i ? .25 : .5) + .16 * Math.sin(this.ph - 4.9) * this.beat * (.5 + i * .4)); }); }
    const cr = .05 * Math.sin(t * .37) + .16 * this.pulse * Math.sin(t * 1.3 + 1) - .12 * fast; b.turn(J.crest, AX.x, cr); b.turn(J.crest2, AX.x, cr * 1.4); for (const s of [1, -1]) for (let k = 0; k < 2; k++) b.turn(J[`side${k}_${s > 0 ? 'R' : 'L'}`], AX.y, s * (.05 * Math.sin(t * .51 + k) + .14 * this.pulse - .10 * fast));
    const U = b.mat.userData.u; U.uGl.value = .55 + .9 * this.pulse; U.uGx.value = this.pulse * .9 + this.flash; this.flash = damp(this.flash, 0, .8, dt); U.uWe.value = .8; b.root.updateMatrixWorld(true);
  }
  // ---------------------------------------------------------------- what it does to the water
  private blow() { const J = this.body?.j.root; if (!J) return; for (let k = 0; k < 4; k++) for (const s of [1, -1]) { this.at(_c, s * .15, .49, -(1.02 - .16 * k)); for (let i = 0; i < 9; i++) this.rain.throw(_c.x, _c.y, _c.z, this.v.x * .5 + s * (1 + Math.random() * 1.5) + (Math.random() - .5), 9 + Math.random() * 6 - k, this.v.z * .5 + (Math.random() - .5) * 2, 1.0 + Math.random() * 1.5, 2.6 + Math.random() * 2, 1); for (let i = 0; i < 6; i++) this.rain.throw(_c.x, _c.y, _c.z, this.v.x + s * Math.random() * 2, 7 + Math.random() * 6, this.v.z + (Math.random() - .5) * 2, .10 + Math.random() * .12, 2.2); } voice.play('lv_blow', 1, _c.clone(), 700); this.flash = .25; }
  /** a point of the built body (its own axes, workshop units), in the world */
  private at(o: V3, x: number, y: number, z: number) { return o.set(x, y, z).applyMatrix4(this.body!.root.matrixWorld); }
  private touch(dt: number, cam: V3) {
    const L = this.L, W = L.wake, sp = this.v, wet = L.wet; let any = 0; for (const q of this.pts) {
      if (!q.j) continue; q.p.copy(q.o).applyMatrix4(q.j.b.matrixWorld); if (q.o.lengthSq()) { q.j.b.getWorldPosition(q.p); q.p.addScaledVector(this.f, -q.o.z); } const lv = L.sea.at(q.p.x, q.p.z), y = q.p.y - lv, vy = (y - q.y) / Math.max(dt, 1e-3), first = q.y < -90; const up = y > 0; if (Math.abs(y) < q.r + 1.2) { any = 1; const k = clamp(Math.abs(vy), 0, 18) / 18, h = smooth(q.r + 1.2, 0, Math.abs(y)); W.push(q.p.x, q.p.z, q.r * .9, clamp(vy, -14, 14) * .10 * h * Math.min(1, dt * 14), (.030 + .5 * k) * h * dt * 5 * Math.min(1, this.u / 5)); if (this.u > 3 && Math.random() < dt * 30 * h * (.25 + k)) this.rain.throw(q.p.x + (Math.random() - .5) * q.r * 2, lv + .2, q.p.z + (Math.random() - .5) * q.r * 2, sp.x * .6 + (Math.random() - .5) * 3, 1.5 + 5 * k + Math.random() * 2, sp.z * .6 + (Math.random() - .5) * 3, .8 + Math.random() * 1.6 * (.4 + k), 1.6 + Math.random() * 1.6, 1); }
      if (!first && up !== q.up && Math.abs(vy) > 3) this.crash(q.p.x, lv, q.p.z, q.r, Math.abs(vy), up, cam); q.up = up; q.y = y;
      /* what runs off it in the air */ if (up && y > q.r && this.st === 'air') { const n = q.r > 3 ? 3 : 1; for (let i = 0; i < n; i++) if (Math.random() < dt * 40) this.rain.throw(q.p.x + (Math.random() - .5) * q.r * 2, q.p.y - q.r * .6, q.p.z + (Math.random() - .5) * q.r * 2, sp.x * .8 + (Math.random() - .5) * 2, sp.y * .8, sp.z * .8 + (Math.random() - .5) * 2, .10 + Math.random() * .22, 2.8); }
    }
    if (this.ring) { const r = this.ring; r.t += dt; const R = 14 + r.t * 9; if (r.t > 6) this.ring = null; else for (let i = 0; i < 10; i++) { const a = Math.random() * TAU; W.push(r.x + Math.cos(a) * R, r.z + Math.sin(a) * R, 3.2, .10 * r.k, .20 * r.k * (1 - r.t / 6)); } }
    /* air it took down with it */ if (this.st === 'after' && this.ts < 7) for (const q of this.pts) if (q.r > 2 && Math.random() < dt * 14) this.bub.throw(q.p.x + (Math.random() - .5) * 5, q.p.y, q.p.z + (Math.random() - .5) * 5, (Math.random() - .5), 1 + Math.random() * 1.5, (Math.random() - .5), .15 + Math.random() * .5, 4 + Math.random() * 3); this.bub.pts.visible &&= wet;
    /* the square of moving water goes with whoever stirs it most */ const d = this.near_, on = (any || this.ring) && d < 1400; if (on) { L.stir = this.stirAt.set(this.p.x, 0, this.p.z); if (this.ring) L.stir.set(this.ring.x, 0, this.ring.z); W.span(2.6); } else if (L.stir === this.stirAt) { if ((this.hush += dt) > 9) { L.stir = null; W.span(1); this.hush = 0; } } if (on) this.hush = 0;
  }
  private stirAt = V(); /** sound takes its time to get here */ private due: { t: number; f: () => void }[] = [];
  /** something of it goes through the surface, up or down */
  private crash(x: number, y: number, z: number, r: number, v: number, up: boolean, cam: V3) {
    const k = clamp(v / 20, .1, 1.2) * (r / 6), n = Math.min(260, (up ? 70 : 170) * k * (profile().msaa === 0 ? .5 : 1) | 0), W = this.L.wake, R = this.rain; W.push(x, z, r * 1.25, (up ? .9 : -1.9) * k * 1.6, 1.1 * Math.min(1, k * 1.6)); for (let i = 0; i < n; i++) { const a = Math.random() * TAU, o = r * (.7 + Math.random() * .5), c = Math.cos(a), s = Math.sin(a), h = (up ? .55 : .95) * v * (.25 + Math.random() * .85), s_ = (up ? 2 : 4.5) * k + Math.random() * 3; R.throw(x + c * o, y + .2, z + s * o, c * s_ + this.v.x * .35, h, s * s_ + this.v.z * .35, .14 + Math.random() * .42 * Math.min(1.4, .5 + k), 1.6 + h * .22); }
    for (let i = 0; i < n * .28; i++) { const a = Math.random() * TAU, o = r * (.3 + Math.random()), h = v * (.10 + Math.random() * .42); R.throw(x + Math.cos(a) * o, y + .6, z + Math.sin(a) * o, Math.cos(a) * 3 * k + this.v.x * .25, h, Math.sin(a) * 3 * k + this.v.z * .25, 2.2 + Math.random() * 4.2 * k, 3 + Math.random() * 3.5, 1); }
    if (r > 5 && !up && !this.ring) { this.ring = { x, z, t: 0, k: Math.min(1, k * 1.2) }; const d = cam.distanceTo(_a.set(x, y, z)); this.due.push({ t: Math.min(5, d / 340), f: () => voice.play('lv_fall', 1.2, V(x, y, z), 1700) }); } else if (r > 5 && up) voice.play('lv_burst', 1, V(x, y, z), 1400);
  }
  // ----------------------------------------------------------------
  update(dt: number, cam: V3, me: V3) {
    if (!this.body || !this.trail.length) return; this.t += dt; this.eye.copy(cam); const side = this.L.side; this.near_ = side ? 1e9 : cam.distanceTo(this.p); for (let left = Math.min(dt, .5); left > 1e-5; left -= .05) this.swim(Math.min(.05, left), side ? _d.set(0, 1e4, 1e6).clone() : me); this.hum(dt); for (const q of this.due) if ((q.t -= dt) <= 0) q.f(); this.due = this.due.filter(q => q.t > 0);
    if ((this.saveT -= dt) < 0) { this.saveT = 8; this.book.levi = { p: this.p.toArray().map(v => +v.toFixed(1)), y: +this.yaw.toFixed(3), i: this.i, t: +this.tNext.toFixed(0), s: this.seed }; }
    const b = this.body, lv = this.L.sea.at(this.p.x, this.p.z), sub = lv - this.p.y, d = this.near_, seen = !side && d < 3800 && (this.L.wet ? d < 700 : sub < 60); b.root.visible = seen; if (seen) { this.pose(dt); const e = this.s.e, px = LEN / Math.max(d, 1) * e.h * .9; b.detail(px); if (sub < 26) this.touch(dt, cam); else this.idle(dt); } else this.idle(dt); this.rain.u.H.value = this.bub.u.H.value = this.s.e.h; this.rain.u.c.value.copy(this.L.spray.u.c.value); const w = this.L; this.rain.update(dt, w.dir.x * w.wind * .8, w.dir.z * w.wind * .8); this.bub.update(dt); if (!w.wet) this.bub.pts.visible = false;
  }
  private idle(dt: number) { for (const q of this.pts) q.y = -99; if (this.L.stir === this.stirAt && (this.hush += dt) > 9) { this.L.stir = null; this.L.wake.span(1); this.hush = 0; } }
  /** for pictures and tests: do this now */
  now(k: 'leap' | 'rise' | 'come') { if (k === 'leap') this.wind(); else if (k === 'rise') { this.to('rise'); this.blows = 5; this.blowT = 2; } else { this.calls = 1; this.to('come'); } }
  dispose() { this.gone = true; this.body?.dispose(); this.rain.dispose(); this.bub.dispose(); }
}
