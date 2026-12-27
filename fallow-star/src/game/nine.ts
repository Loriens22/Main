import * as THREE from 'three';
import type { Game } from './game';
import type { Thing } from './things';
import type { Space } from '../core/physics';
import type { Surface } from '../space/surface';
import type { Vehicle } from '../world/vehicle';
import { body } from '../space/bodies';
import { model, type Model } from '../core/assets';
import { audio } from '../core/audio';
import { clamp, smooth } from '../core/globals';
/** Tray nine and everything that can be done with it: taken from its cradle on Loam, carried in both hands, set down anywhere, taken up again, belted into a seat, and planted in one of the two places that are waiting for it.
 *  Where it stands is written down (`story.f.trayAt`), so it is still there after the ship has been away or the page has been closed */
export interface Spot { /** body */ b: string; p: [number, number, number]; y: number }
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0), HALF = .035, SX = .205, SZ = .145;
/** the bench on Loam, the cabinet behind it, and the row at Harrow End: where they stand */
const BENCH = V(0, 0, -12.7), CAB = V(0, 0, -16.06), CRADLE = V(0, .883 + HALF, -12.7), ROW = { x: -6.4, z: 9.1, yaw: 0 };
const KINDS = ['OAT, forty envelopes. The dates are in three colours of ink.', 'LENTIL. Somebody has drawn a small face on the first one.', 'BARLEY. “Do not mix with the other barley.”', 'SQUASH. The seeds rattle. They have been counted, twice.', 'RYE, from a farm eleven kilometres from Harrow End.', 'POPPY. One envelope. It weighs less than the ink on it.', 'APPLE. “Not for us. For whoever is here in thirty years.”', 'PINE. “They like a hard winter first.”'];
export class Nine {
  private lab: Model | null = null; private labS: Surface | null = null; private row: Model | null = null; private busy = false; private move: { t: number; T: number; to: Spot | null; from: { p: THREE.Vector3; q: THREE.Quaternion } | null; up: boolean } | null = null; private look: { p: THREE.Vector3; y: number } | null = null; private lookT = 0; private dr: { o: THREE.Object3D; z: number; k: number; to: number }[] = []; private dn = 0; private seen_: Space | null = null; private told = false; private shoot = 0;
  constructor(private g: Game) { }
  private get f() { return this.g.story.f; }
  /** planted, in one place or the other */ get done() { return this.f.end === 'home' || this.f.end === 'settle'; }
  /** it has been taken from its place on Loam and is not in the ground yet */ get out() { return !!this.f.tray9 && !this.done; }
  private body(s: Space | null) { const g = this.g; return !s ? '' : s === g.earth.space ? 'earth' : g.surf && s === g.surf.space ? g.surf.b.id : ''; }
  /** where it stands in this world, or nothing */
  spot(b: string): Spot | null { if (this.done || this.f.end === 'beyond') return null; const a = this.f.trayAt as Spot | null; if (a) return a.b === b ? a : null; return !this.f.tray9 && b === 'loam' ? { b, p: CRADLE.toArray(), y: 0 } : null; }
  /** both hands are full */ get held() { const g = this.g; return this.out && !this.f.trayAt && g.loc === 'world' && !g.pilot && !g.drive && !g.p.fly && this.f.end !== 'beyond'; }
  /** what the hint says when nothing else is in reach */
  offer(): string | null { const g = this.g; if (!this.held || this.move || !g.p.grounded || g.p.frozen || g.acts.busy) return null; return 'Set tray nine down'; }
  /** looking down at a free place with full hands means the place, not something at the edge of the view */ rather(th: Thing) { const p = this.g.p; if (p.pitch > -.42 || !this.offer()) return false; const d = th.at(V()).sub(p.eye).normalize(); return d.dot(p.look) < .88; }
  /* ---------------------------------------------------------------- a level place for it */
  private level(p: THREE.Vector3, yaw: number): THREE.Vector3 | null {
    const S = this.g.p.space, c = Math.cos(yaw), s = Math.sin(yaw); let lo = 1e9, hi = -1e9; const q = V(), D = V(0, -1, 0);
    for (const [x, z] of [[0, 0], [-SX, -SZ], [SX, -SZ], [-SX, SZ], [SX, SZ]]) { q.set(p.x + x * c + z * s, p.y + .30, p.z - x * s + z * c); const h = S.raycast(q, D, .62); if (!h || h.normal.y < .8) return null; lo = Math.min(lo, h.point.y); hi = Math.max(hi, h.point.y); }
    return hi - lo < .075 ? V(p.x, hi, p.z) : null;
  }
  find(): { p: THREE.Vector3; y: number } | null {
    const g = this.g, P = g.p, S = P.space, eye = P.eye, look = P.look.clone(), yaw = P.yaw, fw = V(-Math.sin(yaw), 0, -Math.cos(yaw)), rt = V(fw.z * -1, 0, fw.x); const T: THREE.Vector3[] = [];
    /* first what one is looking at: the floor, a table, the bonnet of a truck */ const h = S.raycast(eye, look, 2.3); if (h) { if (h.normal.y > .8) T.push(h.point.clone()); else T.push(h.point.clone().addScaledVector(look, -.30).setY(h.point.y + .1)); }
    for (const [a, b] of [[.72, 0], [.62, .35], [.62, -.35], [.5, 0], [.1, .55], [.1, -.55], [1.0, 0], [-.6, 0]]) { const q = P.pos.clone().addScaledVector(fw, a).addScaledVector(rt, b); /* nothing in the way at knee height */ const w = q.clone().sub(P.pos), l = w.length(); if (S.raycast(P.pos.clone().setY(P.pos.y + .45), w.divideScalar(l), l + .2)) continue; q.y += .2; T.push(q); }
    for (const q of T) { if (Math.hypot(q.x - P.pos.x, q.z - P.pos.z) < .34 || Math.hypot(q.x - P.pos.x, q.z - P.pos.z) > 1.75 || q.y > P.pos.y + 1.25) continue; const k = this.level(q, yaw); if (k) return { p: k, y: yaw }; } return null;
  }
  /* ---------------------------------------------------------------- hands */
  put(at?: Spot) {
    const g = this.g; if (this.move || !this.held) return; let to = at || null; if (!to) { const s = this.find(); if (!s) { g.ui.toast('It would tip over here. Try a more level spot.'); audio.play('deny', .6); return; } to = { b: this.body(g.p.space), p: [s.p.x, s.p.y + HALF, s.p.z], y: s.y }; }
    const low = to.p[1] - g.p.pos.y < .62; if (low) g.p.stoop = 1.5; const q = V(...to.p); g.p.focus = { s: g.p.space, at: o => o.copy(q), t: 1.05 }; this.move = { t: 0, T: low ? .92 : .62, to, from: null, up: false };
  }
  take() {
    const g = this.g, at = this.spot(this.body(g.p.space)); if (this.move || !at) return; const first = !this.f.tray9; const low = at.p[1] - g.p.pos.y < .62; if (low) g.p.stoop = 1.4; this.move = { t: 0, T: low ? .95 : .70, to: at, from: null, up: true }; audio.play('rustle', .22);
    if (first) { this.f.done.loam = true; g.story.note('Tray nine: green, rooted, clean. You are holding it with both hands.'); g.story.say('noor', 'Do not breathe on it. Do not breathe near it. Oh, that is beautiful.', 2); } this.f.tray9 = true;
    if (!this.told) { this.told = true; setTimeout(() => { if (this.held) g.ui.toast(`Look at the ground or a table and press ${g.input.label('interact')} to set it down. It waits for you where you leave it.`); }, 3400); }
    if (first && ['worlds', 'gate', 'furrow', 'free'].includes(this.f.stage)) g.story.go('decide');
  }
  /** every picture; answers whether it has seen to the tray itself */
  tick(dt: number): boolean {
    const g = this.g, A = g.acts, m = this.move; this.stage(dt); if (this.done || !g.running) return false; const sp = g.p.space, b = g.loc === 'world' ? this.body(sp) : '';
    if (m) { if (b !== m.to!.b || g.p.frozen && !g.job) { this.move = null; this.f.trayAt = m.up ? null : m.to; } else { m.t += dt; const k = clamp(m.t / m.T), e = smooth(0, 1, k); A.carry('hands', dt); const t = A.tray!; if (t.parent) { t.parent.updateWorldMatrix(true, false); const M = t.parent.matrixWorld.clone().invert().multiply(sp.root.matrixWorld), wp = V(...m.to!.p), wq = new THREE.Quaternion().setFromAxisAngle(UP, m.to!.y), s = V(), T = new THREE.Matrix4().compose(wp, wq, V(1, 1, 1)).premultiply(M), tp = V(), tq = new THREE.Quaternion(); T.decompose(tp, tq, s); const x = m.up ? 1 - e : e, lift = Math.sin(Math.PI * x) * .035; t.position.lerp(tp, x); t.position.y += lift; t.quaternion.slerp(tq, x); } if (k >= 1) { if (!m.up) audio.play('stop', .55); this.f.trayAt = m.up ? null : m.to; this.move = null; } return true; } }
    const s = b ? this.spot(b) : null; if (s) { A.carry({ root: sp.root, p: V(...s.p), q: new THREE.Quaternion().setFromAxisAngle(UP, s.y) }, dt); this.thing(sp); return true; }
    if (this.f.trayAt || !this.f.tray9) { A.carry('away', dt); return true; } return false;
  }
  /** the hand finds it wherever it stands */
  private thing(s: Space) { const T = this.g.things; if (this.seen_ === s && T.list.some(t => t.id === 'nine' && t.space === s)) return; this.seen_ = s; T.remove(t => t.id === 'nine'); T.add({ id: 'nine', space: s, at: o => { const q = this.spot(this.body(s)); return q ? o.set(...q.p).setY(q.p[1] + .06) : o.set(0, -1e5, 0); }, r: 2.3, cone: .80, label: () => this.move || !this.spot(this.body(s)) ? null : this.f.tray9 ? 'Pick up tray nine' : 'Take tray nine', act: () => this.take() }); }
  /* ---------------------------------------------------------------- the two places */
  private solid(s: Space, L: [number, number, number, number, number, number, number?][]) { const M = new THREE.MeshBasicMaterial(), G = new THREE.Group(); s.root.add(G); const ms = L.map(([x, y, z, w, h, d, r]) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), M); m.position.set(x, y, z); m.rotation.y = r || 0; G.add(m); return m; }); G.updateMatrixWorld(true); s.addStatic(ms, 'nine'); G.removeFromParent(); }
  /** Harrow End: one row, turned over and kept empty */
  async farm() {
    if (this.row || this.busy) return; this.busy = true; const g = this.g, m = await model('ninerow'); this.row = m; const s = g.earth.space, y = g.earth.space.ground!(ROW.x, ROW.z) - .01; m.root.position.set(ROW.x, y, ROW.z); m.root.rotation.y = ROW.yaw; g.earth.root.add(m.root); m.nodes.ROWPLANTS.visible = false;
    this.solid(s, [[ROW.x, y + .07, ROW.z, 5.72, .15, 1.02], [ROW.x - 2.68, y + .45, ROW.z, .05, .9, .05], [ROW.x + 2.68, y + .45, ROW.z, .05, .9, .05], [ROW.x - 2.38, y + .28, ROW.z + .64, .48, .56, .06, -.1], [ROW.x + 2.25, y + .11, ROW.z + .74, .25, .22, .25]]); this.busy = false;
    g.things.add({ id: 'nine.row', space: s, pos: V(ROW.x, y + .25, ROW.z), at: o => { /* anywhere along it */ const x = clamp(g.p.pos.x, ROW.x - 2.4, ROW.x + 2.4); return o.set(x, y + .22, ROW.z); }, r: 2.2, cone: .72, label: () => this.f.end === 'home' ? 'Look at the row' : this.near(s) ? 'Plant tray nine' : this.f.tray9 ? null : 'Read the board', act: () => this.plant('home') });
  }
  /** it stands somewhere, and the story is waiting for it */ missing(): { n: string; at?: { s: Space; p: THREE.Vector3 } } | null { const a = this.out && this.f.trayAt as Spot | null; if (!a) return null; const g = this.g, s = a.b === 'earth' ? g.earth.space : g.surf?.b.id === a.b ? g.surf.space : null; return { n: body(a.b).name, at: s && g.loc === 'world' && g.p.space === s ? { s, p: V(...a.p).setY(a.p[1] + .7) } : undefined }; }
  /** on the seat beside the driver, if there is one */ seat(v: Vehicle): THREE.Vector3 | null { const k = this.seats.get(v); if (k !== undefined) return k; let r: THREE.Vector3 | null = null; const s = v.seat; if (Math.abs(s.x) > .22) { v.m.root.updateWorldMatrix(true, true); const M = v.m.root.matrixWorld, o = V(-s.x, s.y - .05, s.z - .06).applyMatrix4(M), d = V(0, -1, 0).transformDirection(M), h = new THREE.Raycaster(o, d, 0, 1.3).intersectObject(v.m.root, true).find(h => h.object.visible); if (h) r = v.m.root.worldToLocal(h.point.clone()).add(V(0, HALF + .004, 0)); } this.seats.set(v, r); return r; } private seats = new Map<Vehicle, THREE.Vector3 | null>();
  /** it is in the hands, or stands within a few steps */ near(s: Space) { if (!this.out) return false; if (this.held) return true; const q = this.spot(this.body(s)); return !!q && V(...q.p).distanceTo(this.g.p.pos) < 6; }
  /** Loam: its bench, and the cabinet with two hundred and six drawers */
  async loam(s: Surface) {
    const g = this.g, m = await model('ninelab'); if (g.surf !== s) return; this.lab = m; this.labS = s; const r = V(0, 0, 0); m.nodes.BENCH.position.copy(BENCH); const c = new THREE.Group(); c.position.copy(CAB); c.add(m.nodes.VAULT); this.dr = []; for (let i = 0; i < 8; i++) { const d = m.nodes['A_dr' + i]; c.add(d); this.dr.push({ o: d, z: d.position.z, k: 0, to: this.f.end === 'settle' ? .5 + .5 * ((i * 5) % 4) / 3 : 0 }); } m.root.add(c); m.root.position.copy(r); s.root.add(m.root); m.root.traverse(o => { if ((o as THREE.Mesh).isMesh) o.castShadow = o.receiveShadow = true; });
    this.solid(s.space, [[BENCH.x, .45, BENCH.z, 1.34, .90, .62], [BENCH.x, 1.64, BENCH.z, 1.3, .08, .18], [BENCH.x - .64, 1.25, BENCH.z - .28, .04, .8, .04], [BENCH.x + .64, 1.25, BENCH.z - .28, .04, .8, .04], [CAB.x, .87, CAB.z, 3.02, 1.76, .50]]);
    g.things.add({ id: 'nine.cradle', space: s.space, pos: CRADLE.clone().setY(CRADLE.y - .02), r: 2.2, cone: .84, label: () => this.held && !this.move ? 'Put tray nine back in its cradle' : null, act: () => this.put({ b: 'loam', p: CRADLE.toArray(), y: 0 }) });
    g.things.add({ id: 'nine.vault', space: s.space, pos: V(0, 1.15, CAB.z + .24), at: o => o.set(clamp(g.p.pos.x, -1.2, 1.2), 1.15, CAB.z + .24), r: 2.3, cone: .74, label: () => this.near(s.space) || this.f.stage === 'settle' && !this.done ? 'Open the vault and plant' : 'Pull out a drawer', act: () => { if (this.near(s.space) || this.f.stage === 'settle' && !this.done) this.plant('settle'); else this.drawer(); } }); s.space.root.updateMatrixWorld(true); void this.lab; void this.labS;
  }
  private drawer() { const i = this.dn++ % 8; this.dr.forEach((d, k) => { d.to = k === i ? 1 : 0; }); audio.play('latch', .5); this.g.ui.toast(KINDS[i]); }
  /** it is an ending: ask first */
  private plant(k: 'home' | 'settle') {
    const g = this.g, f = this.f; if (f.end === 'home' && k === 'home') { g.ui.toast('Fourteen plants. Clean leaves. The board still says KEEP EMPTY; nobody has had the heart to change it.'); return; } if (k === 'home' && !this.near(g.earth.space)) { g.ui.toast('KEEP EMPTY UNTIL SPRING. A.M.'); return; }
    g.ui.info({ title: k === 'home' ? 'One row, turned over and kept empty' : 'The vault', text: k === 'home' ? ['The soil has been raked today. Somebody rakes it every day.', 'Fourteen plants, one hand apart. Once they are in the ground, they stay there.'] : ['Two hundred and six drawers. Behind the wall, forty hectares of soil that nobody has asked anything of yet.', 'Tray nine goes in first. Once it is in the ground, it stays there.'], acts: [{ t: k === 'home' ? 'Plant tray nine here' : 'Plant it here, on Loam', f: () => { g.ui.close(); this.f.trayAt = null; if (k === 'settle' && f.stage !== 'settle') f.stage = 'settle'; f.tray9 = true; g.acts.carry('away', 0); g.story.finish(k); if (k === 'settle') this.dr.forEach((d, i) => { d.to = .5 + .5 * ((i * 5) % 4) / 3; }); } }, { t: 'Not yet', f: () => g.ui.close() }] });
  }
  private stage(dt: number) { for (const [i, d] of this.dr.entries()) { if (Math.abs(d.to - d.k) < .001) continue; const v = dt / (.8 + .12 * i); d.k += clamp(d.to - d.k, -v, v); d.o.position.z = d.z + .30 * smooth(0, 1, d.k); } if (this.row) { const p = this.row.nodes.ROWPLANTS, on = this.f.end === 'home'; if (on && !p.visible) { p.visible = true; this.shoot = .35; } if (on && this.shoot < 1) { this.shoot = Math.min(1, this.shoot + dt / 40); p.scale.set(1, this.shoot, 1); } } }
  /** once a game has been read in, or somebody has gone somewhere else in one stride */ reset() { this.move = null; this.told = false; }
  /** where the marker points */ rowAt() { return { s: this.g.earth.space, p: V(ROW.x, (this.g.earth.space.ground?.(ROW.x, ROW.z) ?? 0) + 1.2, ROW.z) }; } vaultAt() { return V(0, 1.5, CAB.z + .3); }
}
