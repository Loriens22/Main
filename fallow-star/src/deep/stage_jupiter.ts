import * as THREE from 'three';
import type { Dive } from './dive';
import type { Animal } from './minds';
import type { Person } from '../game/people';
import type { JupiterState } from './land_jupiter';
import type { Step } from './jobtypes';
import type { Garment } from './washing';
import type { Glow } from './deep';
import type { Solid } from './ground';
import type { Tool } from './species/types';
import { folk } from './folk';
import { prop } from './jobs';
import { voice, SFX } from './voice';
import { deepMat, deepModel, type Kit } from './parts';
import { bulb, held } from './colossi';
import { AIRER, BASKET, COPPER, IRON, MANGLE, NOBODY, lineAt } from './realm_jupiter';
import { clamp, damp, smooth } from '../core/globals';
/** What the story keeps in the air of Jupiter: a walnut on two threads inside a pillowcase, and in the walnut, under a postage stamp, a man who only shut his eyes */
const V3 = THREE.Vector3, V = (x = 0, y = 0, z = 0) => new V3(x, y, z), _a = V(), _b = V(), _c = V(), _e = V(), _q = new THREE.Quaternion(), _m = new THREE.Matrix4(), UP = V(0, 1, 0), PI = Math.PI;
const seq = (n: number, f: (i: number) => void) => { for (let i = 0; i < n; i++) f(i); };
Object.assign(SFX, {
  /* cat and ebonite */ static: (T, B, v) => { seq(9, i => B(3400 + Math.random() * 3800, 3, .0006, .012 + Math.random() * .02, v * (1.2 - i * .08), 'bandpass', false, 2400, Math.random() * .22)); T(96, .002, .16, v * .3, 'sawtooth', 52); },
  /* six o'clock: five short and one long */ pip: (T, _B, v) => T(1000, .004, .10, v * .30, 'sine'), pipl: (T, _B, v) => T(1000, .004, .62, v * .30, 'sine'),
  /* somebody asleep a good way inside a walnut */ doze: (T, B, v) => { B(190, 2.2, .55, .75, v * 1.4, 'bandpass', true, 260); T(74, .4, .55, v * .28, 'sawtooth', 92, .10); B(520, 1.4, .30, 1.0, v * .45, 'bandpass', false, 300, 1.5); T(610, .10, .5, v * .035, 'sine', 470, 1.7); },
  /* red thread and good wood */ nuthinge: (T, B, v) => { seq(9, i => T(210 + i * 17 + Math.random() * 30, .01, .10, v * .30, 'sawtooth', 240 + i * 14, i * .19 + Math.random() * .06)); B(420, 2, .05, 1.5, v * .5, 'bandpass', true, 700); T(120, .002, .3, v * .9, 'triangle', 70, 1.9); },
  /* what one says before anything else */ yawn1: (T, B, v) => { T(150, .5, 1.1, v * .35, 'triangle', 118); T(302, .5, .9, v * .12, 'sine', 236); B(700, 1.2, .5, 1.0, v * .55, 'bandpass', false, 380); },
} as typeof SFX);
/** the stamp, as cloth: it lies on whoever is under it, goes up and down with his breath, and is turned back over his knees when he sits up. In the bed's own measure, z towards his feet */
class Quilt {
  private L: { a: THREE.BufferAttribute; P: Float32Array; g: THREE.BufferGeometry }[] = []; private last = -9; private u = -1;
  constructor(s: THREE.Object3D) { s.updateWorldMatrix(true, true); const I = s.matrixWorld.clone().invert(), O = s.position; const M: THREE.Mesh[] = []; s.traverse(o => { if ((o as THREE.Mesh).isMesh) M.push(o as THREE.Mesh); }); for (const m of M) { const A = m.geometry.attributes.position, K = _m.multiplyMatrices(I, m.matrixWorld), P = new Float32Array(A.count * 3); for (let i = 0; i < A.count; i++) { _a.fromBufferAttribute(A as any, i).applyMatrix4(K).add(O); P.set([_a.x, _a.y, _a.z], i * 3); } const g = m.geometry.clone(), a = new THREE.BufferAttribute(new Float32Array(P), 3); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute('position', a); g.deleteAttribute('normal'); if (g.getAttribute('tangent')) g.deleteAttribute('tangent'); g.computeVertexNormals(); m.geometry = g; m.frustumCulled = false; s.attach(m); m.position.copy(O).negate(); m.quaternion.identity(); m.scale.set(1, 1, 1); this.L.push({ a, P, g }); } }
  /* what lies under it, as it was laid: a chest; two legs and a pair of feet */
  private chest(x: number, y: number) { const hw = .27 + .04 * smooth(-.9, .2, y); return (.265 * smooth(-.40, .18, y) + .205 * smooth(.18, -.40, y) * smooth(-1.02, -.86, y)) * Math.exp(-Math.pow(Math.abs(x) / hw, 3.4)); }
  private bed(x: number, y: number) { const c = this.chest(x, y), t = .270 * Math.exp(-((Math.max(0, Math.abs(x) - .15) / .10) ** 2) - Math.pow(Math.abs(y + .95) / .16, 2.6)) * (1 - .24 * Math.exp(-((x / .055) ** 2))); return -.35 + (c + t) * 1.02 + .30 * Math.pow(Math.max(0, Math.abs(x) - .42), 1.5); }
  update(u: number, t: number) { if (u === this.u && t - this.last < .045) return; this.u = u; this.last = t; const br = .012 * Math.sin(t * 1.35) * (1 - u), yf = -.16, ro = .05, a = Math.min(PI * .985, PI * smooth(0, .62, u)), s0 = a * ro, sa = Math.sin(a), ca = Math.cos(a), dn = smooth(.1, .8, u);
    for (const { a: A, P, g } of this.L) { const o = A.array as Float32Array; for (let i = 0; i < o.length; i += 3) { const x = P[i], y = -P[i + 2]; let Y = y, Z = P[i + 1]; if (y > yf - .25) { const c = this.chest(x, y); Z += c * 1.02 * (br / .26); } if (u > 0 && y > yf) { const s = y - yf, off = clamp(P[i + 1] - this.bed(x, y), -.03, .03), h = this.bed(x, yf) - .05 * dn; if (s < s0) { const f = s / ro; Y = yf + ro * Math.sin(f) - off * Math.sin(f); Z = h + ro * (1 - Math.cos(f)) + off * Math.cos(f); } else { Y = yf + ro * sa + (s - s0) * ca - off * sa; Z = h + ro * (1 - ca) + (s - s0) * sa + off * ca; } if (a > PI * .5) { const w = smooth(PI * .5, PI, a); Z = Math.max(Z, (this.bed(x, Y) + .055 - off + .015 * Math.sin(x * 9 + Y * 5)) * w + Z * (1 - w)); } } else if (u > 0 && y > yf - .3) Z -= .05 * dn * smooth(yf - .3, yf, y); o[i] = x; o[i + 1] = Z; o[i + 2] = -Y; } A.needsUpdate = true; g.computeVertexNormals(); } }
}
/** things that hang on a thread */
interface Hung { g: THREE.Group; line: THREE.Mesh; }
export interface JStage {
  kit: Kit; nut: Hung; shelf: Hung; lid: THREE.Object3D; stamp: THREE.Object3D; quilt: Quilt; spare: { g: THREE.Group; line: THREE.Mesh } | null; case: Garment | null; sol: Solid | null; lsol: Solid | null; p: Person | null; load: boolean; mode: 'shut' | 'pips' | 'open' | 'up' | 'tow' | 'home' | 'gone'; t: number; wait: number; beat: number; open: number; up: number; vel: THREE.Vector3; at: THREE.Vector3; yaw: number; sway: { x: number; z: number; vx: number; vz: number }; glow: Glow; lampG: Glow; snore: number; hold: number; said: Set<string>; ride: number; rt: number; z: number; sw: THREE.Object3D; swG: Glow; nip: { o: THREE.Object3D; t: number; hum: boolean } | null; btn: THREE.Object3D | null; sockT: number; 
}
const KNOT = 5.16, SHELF = V(3.05, -.35, -.2), CX = 6, CY = -98;
/** what Aldous says on the way up, all of it */
const RIDE = ['I can see the house from here. No. That is a towel.', 'I dreamt about an egg. It went on for some time.', 'They were very kind. They hummed. One of them tucked my feet in and said something. I think that it was “Tuesday”.', 'Is she well? Is she still lying down?', 'It is a good walnut, this. I should like to keep the walnut.', 'I did say six. I did not say which six. That was careless.', 'Eleven years. [A pause.] I feel marvellous.'];
const thread = (mat: THREE.Material) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(.035, .035, 1, 7).translate(0, .5, 0), mat); m.castShadow = true; return m; };
const between = (m: THREE.Mesh, a: THREE.Vector3, b: THREE.Vector3) => { _e.copy(b).sub(a); const l = _e.length() || 1; m.position.copy(a); m.quaternion.setFromUnitVectors(UP, _e.divideScalar(l)); m.scale.set(1, l, 1); };
export async function dressJupiter(d: Dive, S: JupiterState) {
  const R = d.view.realm, scene = d.view.scene, P = R.spots, live = S.live, hemp = deepMat('hemp#e8dcc0', false); const sp = (k: string, p: THREE.Vector3) => { P[k] = [p.x, p.y, p.z]; };
  /* ---- places */ { const yaw = .55, at = (x: number, y: number, z: number) => V(x, y, z).applyAxisAngle(UP, yaw).add(_a.set(...AIRER)); sp('air0', at(28, 12.1, 48.2)); sp('air1', at(-28, -53.8, 66.6)); sp('air2', at(84, -53.8, 66.6)); }
  sp('nipin', V(MANGLE.x + 400, MANGLE.y + 14, MANGLE.z + 60)); sp('nipout', V(MANGLE.x - 330, MANGLE.y - 6, MANGLE.z + 60)); { const p = lineAt(3.037); sp('peg0', V(p[0], p[1] - 4, p[2])); } sp('fender', V(COPPER.x - 118, COPPER.y - 476.9, COPPER.z - 317));
  live.bskt = o => o.set(0, -1500, 0).applyMatrix4(S.basket.g.matrixWorld); live.switch = o => o.set(0, 38, 35).applyMatrix4(S.iron.o.matrixWorld); live.wreck = o => o.set(-55, -74, 0).applyMatrix4(S.hangers[4].o.matrixWorld);
  live.gown = o => { const a = lady(d); a ? o.copy(a.p) : o.set(...NOBODY); }; live.seventh = o => { const a = lady(d); if (a) held(a, 'root', 0, 1.42, 3.18, o); else o.set(NOBODY[0], NOBODY[1] + 66, NOBODY[2] + 40); };
  for (const k of ['bskt', 'switch', 'gown', 'seventh', 'wreck']) { live[k](_b); sp(k, _b); }
  /* ---- the switch of the iron: brass, with a red eye */ const sw = new THREE.Group(); { const b = new THREE.Mesh(new THREE.CylinderGeometry(3.0, 3.6, 3, 26), deepMat('brass#c08a4a', false)), c = new THREE.Mesh(new THREE.SphereGeometry(2.1, 24, 14), deepMat('EMIT_ff2a12_6', false)), l = new THREE.Mesh(new THREE.BoxGeometry(1.1, 5.5, 1.5), deepMat('enamel#1c1a18', false)); c.position.y = 1.6; c.name = 'eye'; l.position.set(0, 3.6, 3.4); l.rotation.x = -.5; l.name = 'lever'; sw.add(b, c, l); sw.position.set(0, 34.5, 33); sw.rotation.x = .25; sw.traverse(o => { o.castShadow = true; }); S.iron.o.add(sw); }
  /* ---- the walnut */ const kit = await deepModel('nap'), g = new THREE.Group(), sg = new THREE.Group(); g.add(kit.root); const lid = kit.n.A_lid, stamp = kit.n.A_stamp, sh = kit.n.N_shelf; kit.root.updateMatrixWorld(true); sh.position.set(0, 0, 0); sg.add(sh); const l1 = thread(hemp), l2 = thread(hemp); scene.add(g, sg, l1, l2);
  const C = S.wash.all.find(q => q.name === 'case' && q.pegs.length) || null; const T: JStage = { kit, nut: { g, line: l1 }, shelf: { g: sg, line: l2 }, lid, stamp, quilt: new Quilt(stamp), spare: null, case: C, sol: null, lsol: null, p: null, load: false, mode: 'shut', t: 0, wait: 0, beat: 0, open: 0, up: 0, vel: V(), at: V(), yaw: 0, sway: { x: 0, z: 0, vx: 0, vz: 0 }, glow: { p: V(), c: new THREE.Color(0xffc070), i: 3, d: 12, on: true, pri: 5 }, lampG: { p: V(), c: new THREE.Color(0xffe8c8), i: 0, d: 9, on: false, pri: 6 }, snore: 2, hold: 0, said: new Set(), ride: 0, rt: 0, z: 0, sw, swG: { p: V(), c: new THREE.Color(0xff3a18), i: 60, d: 46, on: true, pri: 4 }, nip: null, btn: null, sockT: -1 };
  S.stage = T; d.view.glows.add(T.glow).add(T.lampG).add(T.swG); live.nap0 = o => T.shelf.g.localToWorld(o.set(.10, .10, -.62)); live.nap1 = o => T.shelf.g.localToWorld(o.set(-.52, .10, -.45)); live.nut = o => o.copy(T.nut.g.position);
  live.nipout = o => { const t = T.nip ? T.nip.t : 99, u = smooth(4.6, 12, t); o.set(MANGLE.x + 6 - 336 * u, MANGLE.y - 6 + 3 * Math.sin(d.time * .9) * u, MANGLE.z + 60); };
  hang(d, S, T, 0); for (const k of ['nap0', 'nap1', 'nut']) { live[k](_b); sp(k, _b); } T.sol = d.g.add('walnut', kit.n.N_bed, /./, true); T.lsol = d.g.add('walnut2', lid, /./, true); d.g.add('shelf', sh, /./, true);
  if (d.s.done.includes('sock')) sock(S); if (done(d, 'six')) { T.mode = 'home'; T.open = 1; T.up = done(d, 'breakfast') ? 0 : 1; }
}
const done = (d: Dive, id: string) => d.s.done.includes(id);
const lady = (d: Dive) => d.fauna?.live.find(a => a.sp.id === 'nobody' && a.b) || null;
function sock(S: JupiterState) { if (!S.sock) S.sock = S.wash.hang('sock', 3.037, [], { hollow: true, amp: .05, drop: 1.5 }); return S.sock; }
/** where it hangs in the pillowcase, half way between the two cloths, whatever the wind does with them */
function hang(d: Dive, S: JupiterState, T: JStage, dt: number) {
  const G = T.case; if (!G) return; const s = S.wash.skins(G, CX, CY), mid = s ? (s[0] + s[1]) / 2 : 0; T.z = dt ? damp(T.z, mid, .7, dt) : mid; const w = T.sway, c = d.craft, h = Math.min(dt, .04);
  if (dt) { /* a long thread is a slow clock; a wing going by is a push */ const near = c.p.distanceTo(T.at); if (near < 12 && T.mode !== 'tow') { _a.copy(T.at).sub(c.p).divideScalar(Math.max(near, 1)); const k = (12 - near) * .035 * Math.min(1, c.speed / 6) * h; w.vx += _a.x * k; w.vz += _a.z * k; } w.vx += (-w.x * .098 - w.vx * .11 + .012 * Math.sin(d.time * .43)) * h; w.vz += (-w.z * .098 - w.vz * .11 + .009 * Math.sin(d.time * .37 + 1)) * h; w.x = clamp(w.x + w.vx * h, -2.4, 2.4); w.z = clamp(w.z + w.vz * h, -1.6, 1.6); }
  const M = G.g.matrixWorld, top = _b.set(CX, -3, 0).applyMatrix4(M); T.at.set(CX, CY, T.z).applyMatrix4(M); T.at.x += w.x; T.at.z += w.z; T.at.y += .5 * (w.x * w.x + w.z * w.z) / 90; const yaw = G.g.rotation.y + PI / 2 + .10 * Math.sin(d.time * .21);
  if (T.mode !== 'tow' && T.mode !== 'home') { const g = T.nut.g; g.position.copy(T.at); g.rotation.set(-w.z * .02, yaw, w.x * .02, 'YXZ'); T.yaw = yaw; g.updateMatrixWorld(true); between(T.nut.line, _a.set(0, KNOT, 0).applyMatrix4(g.matrixWorld), top); }
  const q = T.shelf.g; q.position.copy(SHELF).applyAxisAngle(UP, yaw).add(T.at); q.position.y += .03 * Math.sin(d.time * .9); q.rotation.set(.012 * Math.sin(d.time * .7), yaw, .012 * Math.sin(d.time * .53)); q.updateMatrixWorld(true); between(T.shelf.line, _a.set(0, 3.1, 0).applyMatrix4(q.matrixWorld), top.setX(top.x + SHELF.x * Math.cos(yaw)).setZ(top.z - SHELF.x * Math.sin(yaw)));
}
/** every frame, after the washing has moved */
export function stageJupiter(d: Dive, S: JupiterState, dt: number) {
  const T = S.stage; if (!T) return; const J = d.jobs.job?.id || '', k = J ? d.s.step : -1, c = d.craft, eye = d.h.e.cam.position, W = S.wx; const say = (id: string, t: string, who?: string) => { if (T.said.has(id)) return false; T.said.add(id); d.say(t, who); return true; };
  /* it does not rain on this */ if (J === 'six' || J === 'eight') { if (W.st) { W.st = 0; W.t = 60; } W.t = Math.min(W.t, 120); }
  const out = !!T.case && T.case.off > 0; hang(d, S, T, dt); const near = eye.distanceTo(T.nut.g.position), show = near < 900 && (!out || T.mode === 'tow' || T.mode === 'home'); T.nut.g.visible = show; T.nut.line.visible = show && (T.mode !== 'home'); { const q = eye.distanceTo(T.shelf.g.position) < 700 && !out; T.shelf.g.visible = T.shelf.line.visible = q; }
  walnut(d, S, T, dt, J, k, near, say); spare(d, S, T, J, out);
  /* ---- the voice from below, at six */ if (J === 'eggs' && k === 1 && d.jobs.count >= 6 && say('eggs', 'All well. Make it six.', 'Aldous Pipit')) voice.play('static', .5);
  if (J === 'whisper' && k > 0 && k < 4 && d.jobs.count >= 5) { const L = ['', 'Make it six. Make it six. Make it six.', 'Wake it... at six. Wake it, six.', 'Nan. All well. I am going to lie down for a bit. Wake me at six.']; if (say('wh' + k, L[k], k === 3 ? 'Aldous Pipit, passed on' : 'The Colony')) for (let i = 0; i < 9; i++) S.colony?.cry(Math.floor(Math.random() * 900)); } if (J !== 'whisper') for (const q of ['wh1', 'wh2', 'wh3']) T.said.delete(q); if (J !== 'eggs') T.said.delete('eggs');
  /* ---- the iron: its eye goes out */ { const off = done(d, 'iron') || J === 'iron' && k >= 2; if (off && S.iron.on) { S.iron.on = false; if (!d.s.got.includes('iron.off')) d.s.got.push('iron.off'); voice.play('steam', 1.2, S.iron.o.position, 700); d.kick(.2); } const e = T.sw.getObjectByName('eye')!, l = T.sw.getObjectByName('lever')!; e.visible = S.iron.on; l.rotation.x = damp(l.rotation.x, S.iron.on ? -.5 : .5, 8, dt); live(S, 'switch', T.swG.p); T.swG.on = S.iron.on && eye.distanceTo(T.swG.p) < 900; T.swG.i = (J === 'iron' && k === 1 ? 130 : 50) * (.75 + .25 * Math.sin(d.time * 5)); }
  /* ---- a handkerchief goes through */ if (T.nip) { const n = T.nip, o = n.o; n.t += dt; const t = n.t; if (t < 4.6) { const u = clamp(t / 4.4); o.position.set(MANGLE.x + 400 - 398 * u * u, MANGLE.y + 14 * (1 - u), MANGLE.z + 60); o.rotation.set(t * 2.1, t * 1.3, t * .7); const sq = smooth(.90, 1, u); o.scale.set(1.6 - .4 * sq, 1.6 * (1 - .95 * sq), 1.6); o.visible = u < .995; if (!n.hum && u > .93) { n.hum = true; voice.play('mangle', 1.4, o.position, 900); voice.play('steam', .7, o.position, 600); d.kick(.25); S.roll.v *= .55; } } else o.visible = false; for (const q of d.jobs.things) if (q.m === 'pressed') { q.o.visible = t > 4.9; q.o.rotation.set(.12 * Math.sin(d.time), t * .12, .10 * Math.sin(d.time * 1.4)); } }
  /* ---- her button, where it was always meant to be */ if (done(d, 'seventh') || T.btn) { const a = lady(d); if (a && !T.btn) { T.btn = prop('button1', 0); T.btn.scale.setScalar(6.6); d.view.scene.add(T.btn); } if (T.btn) { T.btn.visible = !!a; if (a) { if (done(d, 'seventh')) seventh(a, d); held(a, 'root', 0, 1.32, 3.18, T.btn.position); T.btn.quaternion.copy(a.q).multiply(_q.setFromAxisAngle(_a.set(1, 0, 0), -PI / 2)); } } }
  /* ---- a sock comes out of a ball */ if (T.sockT >= 0) { T.sockT += dt; const q = sock(S), u = clamp(T.sockT / 1.6); S.wash.fold(q, u < 1 ? Math.max(.001, .84 * (1 - u)) : 0); if (u >= 1) { T.sockT = -1; voice.play('flump', .7, q.p, 300); } }
}
const live = (S: JupiterState, k: string, o: THREE.Vector3) => { S.live[k](o); return o; };
function walnut(d: Dive, S: JupiterState, T: JStage, dt: number, J: string, k: number, near: number, say: (id: string, t: string, who?: string) => boolean) {
  const c = d.craft, g = T.nut.g, six = J === 'six', mode = (m: JStage['mode']) => { T.mode = m; T.t = 0; T.beat = 0; }; T.t += dt; const dc = c.p.distanceTo(g.position); const F = d.fauna;
  /* nobody interferes */ for (const id of ['stormhunter', 'gloves', 'hangeron', 'lint']) { if (six && k >= 0) F.ban.add(id); else if (T.mode !== 'tow') F.ban.delete(id); }
  if (!six && T.mode !== 'home' && T.mode !== 'shut') { mode('shut'); T.open = T.up = 0; T.wait = 0; } if (six && T.mode === 'home') mode('shut'); /* picked up again half way */ if (six && k === 3 && (T.mode === 'shut' || T.mode === 'home')) { mode('up'); T.t = 30; T.open = 1; } if (six && k === 4 && T.mode !== 'tow' && !d.docked) { mode('tow'); T.open = 1; T.up = 1; g.position.copy(c.p).y -= 9; T.vel.copy(c.v); }
  /* whoever is in there */ const want = six || T.mode === 'home' && !done(d, 'breakfast'); if (want && !T.p && !T.load && near < 700) { T.load = true; folk('aldous').then(p => { if (d.fauna) { T.p = p; g.add(p.root); p.act = pose(T, p); p.actK = 5; } }).catch(e => { console.warn('Aldous is not in:', e); T.load = false; }); }
  if (T.p) T.p.root.visible = want;
  /* asleep: it can be heard through the shell */ if (T.mode === 'shut' && !done(d, 'six') && near < 60 && (T.snore -= dt) < 0) { T.snore = 4.9; voice.play('doze', .7, g.position, 60); }
  switch (T.mode) {
    case 'shut': if (six && k === 2) { const ok = dc < 17 && !d.lamps && c.speed < 1.8; T.wait = Math.max(0, T.wait + (ok ? dt : -dt)); if (dc < 26 && d.lamps && !T.said.has('lamps')) say('lamps', 'The lamps. Put the lamps out.'); if (T.wait > 5) { mode('pips'); T.wait = 0; } } break;
    case 'pips': { /* it is coming up to six o'clock */ const n = Math.floor(T.t); if (n > T.beat && n <= 6) { T.beat = n; voice.play(n === 6 ? 'pipl' : 'pip', 1, live(S, 'nap0', _a), 160); d.h.toast(n === 6 ? 'Six o’clock' : '·'.repeat(n), 'log'); } if (T.t > 7.6) say('call', 'Aldous. [A pause.] It is six.', 'Nan, on the wireless'); if (T.t > 11.4) { mode('open'); voice.play('nuthinge', 1, g.position, 120); } break; }
    case 'open': T.open = smooth(0, 3.4, T.t); if (T.t > 3.8 && T.beat < 1) { T.beat = 1; voice.play('yawn1', .9, g.position, 90); } if (T.t > 4.6) mode('up'); break;
    case 'up': { T.open = 1; T.up = Math.max(T.up, smooth(.4, 4.2, T.t)); if (T.t > 5.2 && T.t < 29) say('is', 'Is it six already?', 'Aldous Pipit'); if (T.t > 8.8 && T.t < 29) say('is2', 'It has been six four thousand and fifteen times.', 'Nan, on the wireless'); if (T.t > 13 && T.t < 29) say('is3', 'Oh. [He looks at the slippers.] Oh, you found them.', 'Aldous Pipit'); if (T.t > 15.5 && six && k === 2) { d.jobs.event('woke', null); T.t = 30; } if (T.p) T.p.talking = T.t > 5.2 && T.t < 7 || T.t > 13 && T.t < 15.6 ? 1 : 0;
      if (six && k === 3) { /* the thread goes over the hook */ _a.set(0, KNOT + 2.6, 0).applyMatrix4(g.matrixWorld); const e = _a.distanceTo(c.p); T.hold = e < 6.5 && c.speed < 3.4 ? T.hold + dt : Math.max(0, T.hold - dt); if (T.hold > 1.2) { T.hold = 0; mode('tow'); T.vel.set(0, 0, 0); T.rt = 0; T.ride = 0; voice.play('latch', 1); voice.play('ropecreak', .8); d.kick(.35); if (!T.said.has('hup')) say('hup', 'I have got my hat. Off you go.', 'Aldous Pipit'); d.jobs.event('slung', null); } } break; }
    case 'tow': tow(d, S, T, dt); if (d.docked && !six) { mode('home'); break; } if (d.dead_) { g.visible = false; } if (!d.docked && !d.dead_) { T.rt += dt; if (T.ride < RIDE.length && T.rt > 7 + T.ride * 15 && d.danger < .4) { d.say(RIDE[T.ride], 'Aldous Pipit'); T.ride++; if (T.p) T.p.talking = 3; } } break;
    case 'home': home(d, S, T, dt); T.open = 1; T.up = damp(T.up, done(d, 'breakfast') ? 0 : 1, 1, dt); break;
  }
  /* the lid, the stamp, the lamp */ T.lid.rotation.z = 2.02 * T.open + (T.mode === 'tow' ? .05 * Math.sin(d.time * 3.1) * smooth(4, 24, c.speed) : 0); T.stamp.visible = want || T.mode === 'home';
  if (T.sol && near < 500) { T.kit.n.N_bed.updateWorldMatrix(true, false); d.g.move(T.sol, T.mode === 'tow' ? _m.makeTranslation(0, 9000, 0) : T.kit.n.N_bed.matrixWorld); T.lid.updateWorldMatrix(true, false); d.g.move(T.lsol!, T.mode === 'tow' ? _m.makeTranslation(0, 9000, 0) : T.lid.matrixWorld); }
  T.glow.on = near < 260 && g.visible; g.updateMatrixWorld(true); T.glow.p.set(1.62, .06, -1.02).applyMatrix4(g.matrixWorld); T.glow.i = (2.2 + 3.5 * T.open) * (.92 + .08 * Math.sin(d.time * 9) * Math.sin(d.time * 5.3)); T.lampG.on = T.glow.on && T.open > .05; T.lampG.p.set(.1, 1.25, -.5).applyMatrix4(g.matrixWorld); T.lampG.i = 3.2 * T.open;
  if (T.open > .02 && near < 160) T.quilt.update(T.up, d.time); if (T.p && T.p.root.visible && near < 260) sleeper(d, T, dt, c.p, say);
}
/** lying: on the back, head by the pillow. Then he sits up out of it, and stretches, and looks about */
function pose(T: JStage, p: Person) {
  return (s: (b: number, x: number, y?: number, z?: number) => void, t: number) => {
    const u = T.up, br = Math.sin(t * 1.35), w = T.mode === 'up' ? T.t : 30, st = smooth(3.6, 5.0, w) * smooth(9.2, 7.4, w), stir = smooth(0, .5, w) * smooth(2.4, 1.2, w), wave = T.mode === 'up' ? smooth(10, 10.6, w) * smooth(13, 12.3, w) : 0, ride = T.mode === 'tow' ? 1 : 0;
    s(0, -.52 * u, 0, .05 * Math.sin(t * .6) * u); s(11, .52 * u + .02, .05, -.05); s(14, .52 * u + .02, -.05, .05); s(12, -.04); s(15, -.04); s(13, -.28); s(16, -.28); s(1, -.50 * u + .012 * br * (1 - u) + .12 * st, .10 * stir); s(2, -.32 * u + .02 * br + .22 * st); s(3, .10 * u); s(4, .16 * u - .10 * (1 - u) + .22 * st + .06 * Math.sin(t * .7) * u, .28 * stir - .10 * (1 - u));
    /* arms: along the sides; up over the head; then on the edge of the shell, or holding a hat */ const lie = 1 - u, sit = u * (1 - st); s(5, .06 * lie + 2.75 * st + sit * (.55 + .08 * ride), 0, -.10 * lie - .35 * st - .62 * sit); s(6, .10 * lie + .55 * st + .55 * sit); s(8, .06 * lie + 2.75 * st + sit * (.55 * (1 - wave) + 2.5 * wave), 0, .10 * lie + .35 * st + sit * (.62 * (1 - wave) + .25 * wave)); s(9, .10 * lie + .55 * st + sit * (.55 * (1 - wave) + (.75 + .35 * Math.sin(t * 9)) * wave)); void p; return 0;
  };
}
function sleeper(d: Dive, T: JStage, dt: number, cp: THREE.Vector3, say: (id: string, t: string, who?: string) => boolean) {
  const p = T.p!; void say; p.root.position.set(0, -.285, .93 * p.scale); p.root.quaternion.setFromAxisAngle(_a.set(1, 0, 0), -PI / 2).multiply(_q.setFromAxisAngle(_b.set(0, 1, 0), PI)); const w = T.mode === 'up' ? T.t : 30;
  /* he looks at whoever it is */ if (T.up > .7) { _a.copy(cp); T.nut.g.worldToLocal(_a); const y = Math.atan2(_a.x, _a.z + .1); p.lookY = damp(p.lookY, T.mode === 'tow' ? .5 * Math.sin(d.time * .23) : clamp(y, -1.1, 1.1) * (w > 6 ? 1 : 0), 2.5, dt); p.lookP = damp(p.lookP, T.mode === 'tow' ? 0 : clamp(Math.atan2(_a.y - .6, Math.hypot(_a.x, _a.z)), -.5, .6) * (w > 6 ? 1 : 0), 2.5, dt); } else { p.lookY = damp(p.lookY, 0, 3, dt); p.lookP = 0; }
  p.update(Math.min(dt, .05), 0, 2.5); const shut = T.up < .3 ? 1 : w < 9 ? .55 * smooth(7.5, 5, w) : 0, yawn = T.mode === 'up' ? smooth(3.4, 4.4, w) * smooth(7, 5.8, w) : 0; for (const f of p.faces) { f.value.x = Math.max(f.value.x, shut, .8 * yawn); f.value.y = Math.max(f.value.y, .95 * yawn); }
}
/** a load on a thread: it hangs back when you go and comes on when you stop */
function tow(d: Dive, S: JupiterState, T: JStage, dt: number) {
  const g = T.nut.g, c = d.craft, L = KNOT + 3.4, n = Math.max(1, Math.ceil(dt / .02)), h = dt / n, hook = c.at([0, -.9, .4], _c); for (let i = 0; i < n; i++) { T.vel.y -= 9 * h; _a.copy(T.vel).sub(c.flow); const s = _a.length(); T.vel.addScaledVector(_a, -Math.min(.8, (.020 * s + .10) * h)); g.position.addScaledVector(T.vel, h); _b.copy(g.position).sub(hook); const l = _b.length(); if (l > L) { _b.divideScalar(l); g.position.copy(hook).addScaledVector(_b, L); const v = _a.copy(T.vel).sub(c.v).dot(_b); if (v > 0) T.vel.addScaledVector(_b, -v); } }
  if (g.position.distanceTo(hook) > L + 4) { g.position.copy(hook).y -= L; T.vel.copy(c.v); } /* he faces the way he is going */ const y = c.speed > 3 ? Math.atan2(-c.v.x, -c.v.z) : T.yaw - PI; let e = y + PI - T.yaw; e = Math.atan2(Math.sin(e), Math.cos(e)); T.yaw += e * (1 - Math.exp(-dt * .9)); _b.copy(hook).sub(g.position).normalize(); g.quaternion.slerp(_q.setFromUnitVectors(UP, _b).multiply(new THREE.Quaternion().setFromAxisAngle(UP, T.yaw)), 1 - Math.exp(-dt * 7)); g.updateMatrixWorld(true); T.nut.line.visible = !d.dead_; between(T.nut.line, _a.set(0, KNOT, 0).applyMatrix4(g.matrixWorld), hook); /* it is heavier than it looks */ if (!d.docked) { c.v.y -= dt * .35; c.v.multiplyScalar(Math.exp(-dt * .035)); } void S;
}
/** afterwards it hangs under the station, off the end of the gangway, where she can see it from bed */
/** under the belly of the envelope and off the bow, where whoever comes home sees him first */ const HOME = V(14.6, -1.3, -3.6); function home(d: Dive, S: JupiterState, T: JStage, dt: number) { const D = d.set.dock.p, g = T.nut.g, t = d.time; g.position.set(D[0] + HOME.x + .25 * Math.sin(t * .5), D[1] + HOME.y, D[2] + HOME.z + .2 * Math.sin(t * .43)); g.rotation.set(.02 * Math.sin(t * .43), 1.3 + .1 * Math.sin(t * .17), .02 * Math.sin(t * .5)); g.updateMatrixWorld(true); T.nut.line.visible = g.visible; between(T.nut.line, _a.set(0, KNOT, 0).applyMatrix4(g.matrixWorld), _b.set(D[0] + HOME.x, D[1] + 9.2, D[2] + HOME.z)); void S; void dt; }
/** and when all that is over, there is another one in the pillowcase. It is open. It is about your size */
function spare(d: Dive, S: JupiterState, T: JStage, J: string, out: boolean) {
  const on = done(d, 'breakfast') && !out; if (!on) { if (T.spare) T.spare.g.visible = T.spare.line.visible = false; return; } if (!T.spare) { T.spare = { g: new THREE.Group(), line: thread(deepMat('hemp#e8dcc0', false)) }; d.view.scene.add(T.spare.g, T.spare.line); deepModel('nap').then(k => { k.n.N_shelf.visible = false; k.n.A_lid.rotation.z = 2.02; new Quilt(k.n.A_stamp).update(1, 0); k.root.scale.setScalar(2.1); T.spare!.g.add(k.root); }); }
  const q = T.spare, near = d.h.e.cam.position.distanceTo(T.at) < 900; q.g.visible = q.line.visible = near; q.g.position.copy(T.at); q.g.position.y -= 6; q.g.rotation.set(0, T.shelf.g.rotation.y, .012 * Math.sin(d.time * .5)); q.g.updateMatrixWorld(true); if (T.case) between(q.line, _a.set(0, KNOT * 2.1, 0).applyMatrix4(q.g.matrixWorld), _b.set(CX, -3, 0).applyMatrix4(T.case.g.matrixWorld)); void J; void S;
}
/** what a step brings with it */
export function layJupiter(d: Dive, st: Step) {
  const S = d.set.state as JupiterState, T = S.stage, J = d.jobs.job?.id || '', k = d.s.step, W = S.wx; if (!T) return;
  /* a forecast */ if (J === 'wet' && k === 0) { if (W.st === 0) W.t = Math.max(W.t, 190); else { W.st = 0; W.t = 190; } } if (J === 'wet' && k === 1 && W.st > 2) { W.st = 1; W.t = 20; }
  for (const t of d.jobs.things) { if (t.m === 'wireless') t.o.scale.setScalar(.42); if (t.m === 'slippers') t.o.scale.setScalar(J === 'six' ? .34 : 6); if (t.m === 'eggs' || t.m === 'docket') t.o.scale.setScalar(1.3); if (t.m === 'crease' || t.m === 'pressed') t.o.scale.setScalar(1.6); if (t.m === 'reel') t.o.scale.setScalar(2.2); if (t.m === 'button1') t.o.scale.setScalar(t.kind === 'put' ? 6.6 : 5); if (t.m === 'name') { t.o.scale.setScalar(2.4); t.o.rotation.set(1.35, .12, .08); } if (t.m === 'airing') t.o.scale.setScalar(1.5); if (t.m === 'sock') t.o.scale.setScalar(2.6); }
  if (T.nip && !(J === 'mangle' && k === 1)) { T.nip.o.removeFromParent(); T.nip = null; } void st;
}
export function gaveJupiter(d: Dive, m: string, i: number) {
  const S = d.set.state as JupiterState, T = S.stage; if (!T) return; if (m === 'crease') { const o = prop('crease', 0); d.view.scene.add(o); T.nip = { o, t: 0, hum: false }; o.position.set(MANGLE.x + 400, MANGLE.y + 14, MANGLE.z + 60); for (const t of d.jobs.things) if (t.m === 'crease') t.o.visible = false; }
  if (m === 'sock') { for (const t of d.jobs.things) if (t.m === 'sock') t.o.visible = false; T.sockT = 0; voice.play('pegclick', 1.2); }
  if (m === 'button1') { const a = lady(d); for (const t of d.jobs.things) if (t.m === 'button1') t.o.visible = false; if (a) { T.btn = prop('button1', 0); T.btn.scale.setScalar(6.6); d.view.scene.add(T.btn); seventh(a, d); a.F.say(a, 'sigh'); d.kick(.2); } } void i;
}
/** the light in the third gap from the top */
export function seventh(a: Animal, d: Dive) { if ((a.m as any).sv) return; (a.m as any).sv = 1; bulb(a, d, ['root', 0, 1.62, 3.18], 0xfff0d0, 60, 70, 3).halo = 1.6; }
/** what the animals do, as the story hears it */
export function heardJupiter(d: Dive, e: string, a: Animal) { const id = a.sp.id; if (id === 'stormbeast' && (e === 'missed' || e === 'fooled')) d.jobs.event('beastpast', null); if (id === 'stormhunter' && (e === 'unsure' || e === 'fooled' || e === 'gaveup')) d.jobs.event('gone', null); if (id === 'nobody' && e === 'noticed' && done(d, 'seventh')) seventh(a, d); }
export function struckJupiter(d: Dive, p: THREE.Vector3, t: Tool) { const S = d.set.state as JupiterState; if (t === 'arc') S.cling.shed = 1.2; void p; }
void IRON; void BASKET;
