// Cinematic runner: staged async scenes with shots, dialogue and a skip that always lands on the committed end state.
import * as THREE from 'three'; import { clamp, smooth, damp, lerp } from './actor.js'; import { LINES } from './lines.js'; import { BARKS } from './barks.js';
export const SKIP = Symbol('skip'); const V = () => new THREE.Vector3(); const a1 = V(), b1 = V(), UP = new THREE.Vector3(0, 1, 0);
export const line = id => LINES[id] || BARKS[id];
const GEST = { shout: ['bigtalk', 'argue1', 'argue3'], rage: ['argue2', 'argue4', 'slam_table'], scold: ['argue1', 'argue4', 'bigtalk2'], angry: ['argue2', 'argue3'], panic: ['argue3', 'bigtalk'], triumph: ['bigtalk', 'dance'], laugh: ['laugh'], joy: ['talk2', 'bigtalk2'], calm: ['talk1', 'talk2'], dry: ['shrug', 'talk1'], sly: ['talk2'], smug: ['talk1'], stern: ['point', 'talk1'], disgust: ['argue1'], cry: ['cry'], lazy: ['talk1'] };
export class Cine {
  constructor(G) { this.G = G; this.active = false; this.waits = new Set(); this.shotS = null; this.cam = G.engine.camera; this.hand = 0; this.id = null; this.skipped = false; }
  async run(id, fn, commit, o = {}) {
    if (this.active) await this.abort(); const G = this.G; this.active = true; this.id = id; this.skipped = false; this.skippable = o.skip !== false; this.keep = o.keep; G.mode = 'cine'; G.input.clear(); G.input.unlock(); G.ui.cine(true, this.skippable); G.phase = o.phase || G.phase; this.shotS = null; let err = null; const mine = this.token = {};
    try { await fn(this); } catch (e) { if (e !== SKIP) { err = e; console.error('scene ' + id, e); } }
    if (this.token !== mine) return false; this.flush(); G.ui.subtitle(null); G.ui.card(null); for (const h of G.audio.voices || []) h.stop(); const alive = !this.dead; this.dead = false; if (alive) { try { await commit?.(this.skipped || !!err); } catch (e) { console.error('commit ' + id, e); } } if (this.token !== mine) return false; this.active = false; this.skipped = false; this.shotS = null; G.engine.dofOn = 0; if (!o.keep) { G.ui.cine(false); G.mode = 'play'; } if (alive) { G.save.d && G.save.chapter(id); G.save.write(); } if (G.engine.fx.fade > 0 && !o.black) G.ui.fade(0, .5); return alive;
  }
  flush() { const w = [...this.waits]; this.waits.clear(); for (const x of w) x.no(SKIP); }
  skip() { if (this.active && this.skippable && !this.skipped) { this.skipped = true; this.flush(); } }
  async abort() { if (!this.active) return; this.dead = true; this.skipped = true; this.token = {}; this.flush(); this.active = false; this.skipped = false; this.shotS = null; this.dead = false; this.G.ui.cine(false); this.G.ui.subtitle(null); this.G.ui.card(null); }
  chk() { if (this.skipped) throw SKIP; }
  wait(s) { this.chk(); return new Promise((ok, no) => this.waits.add({ t: s, ok, no })); }
  until(p, max = 20) { this.chk(); return new Promise((ok, no) => { const w = { t: max, ok, no }; this.waits.add(w); Promise.resolve(p).then(() => { if (this.waits.delete(w)) ok(); }); }); }
  tween(d, u, e = smooth) { this.chk(); return new Promise((ok, no) => this.waits.add({ t: d, d, u, e, ok, no })); }
  when(f, max = 20) { this.chk(); return new Promise((ok, no) => this.waits.add({ t: max, f, ok, no })); }
  all(l) { return Promise.all(l); }
  async card(t, sub, s = 2.4) { this.chk(); this.G.ui.fade(1, .45); await this.wait(.5); this.G.ui.card(t, sub); await this.wait(s); this.G.ui.card(null); await this.wait(.25); }
  async fadeIn(s = .8) { this.G.ui.fade(0, s); await this.wait(s * .6); }
  async fadeOut(s = .6) { this.G.ui.fade(1, s); await this.wait(s); }
  // dialogue: subtitles, mouth, face and a fitting gesture
  async say(id, o = {}) {
    this.chk(); const G = this.G, L = line(id), who = o.actor || G.actor(L[0]), S = G.settings; const au = G.audio.voice(id, { pos: null, loud: /shout|rage|panic|triumph/.test(L[1]), phone: o.phone, muf: o.muf, gain: o.gain, text: L[2] }); if (who) { who.voice = au; if (!o.keepFace) who.face(o.face || L[1], 1); if (o.look) who.look(o.look); if (o.others !== false) for (const a of G.actors) if (a !== who && a.cineLook !== false && !a.lookLock) a.look(who, .8); const g = o.gest === undefined ? GEST[L[1]] : o.gest; if (g && !who.seat && !o.noGest) { const n = Array.isArray(g) ? g[(Math.random() * g.length) | 0] : g; who.play(n, { mask: o.mask || (who.path ? 'upper' : 'upper'), fade: .35, out: .5, speed: o.gs || 1 }); } else if (g && who.seat && o.gest) who.play(o.gest, { mask: 'upper', fade: .3 }); }
    G.ui.subtitle(L[0], o.sub || L[2], L[3], o.phone, au.dur); const d = au.dur + (o.gap ?? .28); if (o.nowait) return au; await this.when(() => au.ended(), d + .6); await this.wait(o.gap ?? .22); if (who && !o.holdFace) who.face(o.after || 'calm', .6); G.ui.subtitle(null); return au;
  }
  walk(a, to, o = {}) { const L = this.G.level, m = typeof to === 'string' ? L.mark(to) : to; const pts = o.direct ? [m] : L.path(a.pos, m) || [m]; const face = o.face ?? (m.length > 3 && o.face !== null ? m[3] * Math.PI / 180 : undefined); const p = a.follow(pts, { ...o, face }); return o.nowait ? p : this.until(p, o.max || 14); }
  play(a, clip, o = {}) { const t = a.play(clip, o); return o.nowait ? t : this.until(t.done, (t.end / Math.abs(t.sp || 1)) + 1); }
  // ---------- camera
  shot(s) { if (this.skipped) return; this.shotS = { ...s, t0: 0 }; this.hand = s.hand ?? .35; this.applyShot(0, true); }
  pt(p, out) { if (!p) return out; if (typeof p === 'function') p = p(); if (Array.isArray(p)) return out.set(p[0], p[1], p[2]); if (p.headPos) return p.headPos(out); if (p.isObject3D) return p.getWorldPosition(out); return out.copy(p); }
  clearPos(t, p) { const ph = this.G.phys; if (!ph) return p; const d = a1.copy(p).sub(t), L = d.length(); if (L < .01) return p; d.divideScalar(L); const h = ph.sphere(t, d, L, .14, 1); if (h !== null && h < L) p.copy(t).addScaledVector(d, Math.max(.35, h - .05)); return p; }
  framed(target, dist, yaw, pitch) { const p = V(); let best = null, bs = -1; for (const o of [0, .35, -.35, .7, -.7, 1.1, -1.1, 1.6, -1.6]) { const y = yaw + o; p.set(Math.sin(y) * Math.cos(pitch), Math.sin(pitch), Math.cos(y) * Math.cos(pitch)); const h = this.G.phys?.sphere(target, p, dist, .16, 1); const f = h === null || h === undefined ? dist : h; const s = f - Math.abs(o) * .25; if (s > bs) { bs = s; best = V().copy(target).addScaledVector(p, Math.min(dist, f) - .02); } if (f >= dist * .98) break; } return best; }
  close(a, o = {}) { const h = a.headPos(V()); const y = a.yaw + (o.yaw ?? .45), d = o.dist ?? 1.15; const p = this.framed(h, d, y, o.pitch ?? .02); p.y += o.dy ?? 0; this.shot({ p, t: o.t || a, fov: o.fov ?? 32, dof: o.dof ?? 1, hand: o.hand ?? .3, push: o.push ?? .10, dy: o.ty ?? -.04, ...(o.x || {}) }); }
  two(a, b, o = {}) { const p = a.headPos(V()), q = b.headPos(V()), m = p.clone().lerp(q, o.k ?? .5); m.y -= o.drop ?? .25; const y = Math.atan2(q.x - p.x, q.z - p.z) + (o.side ?? 1) * (o.ang ?? 1.35), d = o.dist ?? Math.max(2.1, p.distanceTo(q) * 1.5 + .8); const c = this.framed(m, d, y, o.pitch ?? .06); this.shot({ p: c, t: m, fov: o.fov ?? 38, dof: o.dof ?? .5, hand: o.hand ?? .35, push: o.push ?? .06 }); }
  ots(a, b, o = {}) { const p = a.headPos(V()), q = b.headPos(V()), d = b1.copy(p).sub(q).setY(0).normalize(), s = V().crossVectors(d, UP); const c = p.clone().addScaledVector(d, o.back ?? .75).addScaledVector(s, (o.side ?? 1) * .38); c.y += o.dy ?? .12; this.clearPos(p, c); this.shot({ p: c, t: b, fov: o.fov ?? 34, dof: o.dof ?? .8, hand: o.hand ?? .3, push: o.push ?? .08, dy: -.05 }); }
  wide(p, t, o = {}) { this.shot({ p, t, fov: 45, dof: 0, hand: .3, ...o }); }
  applyShot(dt, cut) {
    const s = this.shotS, c = this.cam; if (!s) return; s.t0 += dt; const G = this.G; const P = this.pt(s.p, a1.clone()), T = this.pt(s.t, b1.clone()); if (s.dy) T.y += s.dy; let fov = s.fov || 40; if (s.to) { const k = (s.ease || smooth)(clamp(s.t0 / (s.dur || 4), 0, 1)); if (s.to.p) P.lerp(this.pt(s.to.p, V()), k); if (s.to.t) T.lerp(this.pt(s.to.t, V()), k); if (s.to.fov) fov = lerp(fov, s.to.fov, k); } if (s.push) { const d = V().copy(T).sub(P); P.addScaledVector(d, Math.min(.35, s.push * s.t0 * .12)); }
    if (s.follow) { const f = this.pt(s.follow, V()); P.x += f.x; P.y += f.y; P.z += f.z; } this.T ||= T.clone(); if (cut) this.T.copy(T); else this.T.lerp(T, 1 - Math.exp(-dt * (s.stiff || 7))); const h = this.hand * (G.settings.shake ?? 1), t = G.time; P.x += Math.sin(t * .9) * .008 * h; P.y += Math.sin(t * 1.27 + 1) * .009 * h; c.position.copy(P); c.up.set(Math.sin(s.roll || 0), Math.cos(s.roll || 0), 0); c.lookAt(this.T); c.up.set(0, 1, 0); c.rotation.x += (Math.sin(t * 1.7) + Math.sin(t * 2.9)) * .0009 * h; c.rotation.y += (Math.sin(t * 1.3 + 2) + Math.sin(t * 2.3)) * .0010 * h; const asp = G.engine.w / G.engine.h, f = asp < 1.2 ? Math.min(78, fov * Math.pow(1.55 / asp, .75)) : fov; if (Math.abs(c.fov - f) > .01) { c.fov = f; c.updateProjectionMatrix(); } G.engine.dofOn = s.dof || 0; G.engine.focusDist = P.distanceTo(T); G.engine.focus.copy(T);
  }
  update(dt) { for (const w of [...this.waits]) { w.t -= dt; if (w.u) w.u(w.e(clamp(1 - w.t / w.d, 0, 1))); if (w.f ? (w.f() || w.t <= 0) : w.t <= 0) { this.waits.delete(w); w.ok(); } } }
  late(dt) { if (this.active && this.shotS) this.applyShot(dt); }
}
