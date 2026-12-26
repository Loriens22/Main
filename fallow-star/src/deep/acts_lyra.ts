import * as THREE from 'three';
import type { Dive } from './dive';
import type { LyraState } from './land_lyra';
import type { Rover } from './craft';
import { W } from './medium';
import { voice } from './voice';
import { R_ as RM } from './realm_lyra';
import { BATH_Y, DOMES, waterL } from './rooms_lyra_a';
import { CLOTH, DRAWERS, EYES, FIGS, HEART, PIPES, STAGE, TAPS, sing } from './rooms_lyra_b';
import { clamp, damp, smooth } from '../core/globals';
/** What the rooms of the Understorey do when somebody does something in them. Everything here is told to the jobs by name: note, tune, drawer, woven, curtain, applause, bathed, tapped, breathed, seen, watched, bounced, hush, stroke, took */
const V3 = THREE.Vector3, _a = new V3(), _b = new V3(), UP = new V3(0, 1, 0), R = Math.random;
/** hardest five: nothing here survives a change of car, and nothing needs to */
interface Acts { ping: number; run: number; last: number; dr: Set<number>; cloth: number; row: number; stage: boolean; soak: number; tap: number; tapped: boolean; lie: number; eye: number; fig: number; hop: boolean; fin: number; bloom: number; front: number; petal: number; end: boolean }
const ACTS = new WeakMap<LyraState, Acts>();
const fresh = (done: boolean): Acts => ({ ping: 99, run: 0, last: -1, dr: new Set(), cloth: 0, row: 0, stage: false, soak: 0, tap: 0, tapped: false, lie: 0, eye: 0, fig: 0, hop: false, fin: -1, bloom: done ? 1 : 0, front: done ? 4000 : 0, petal: 0, end: done });
export const actsOf = (S: LyraState) => ACTS.get(S);
const room = (id: string, p: THREE.Vector3, k = 1) => { const r = RM[id]; return Math.hypot((p.x - r.x) / r.hx, (p.z - r.z) / r.hz) < k && p.y > r.y - 12 && p.y < r.y + 90; };
/** at the start: is it before or after the graft? */
export function beginActs(d: Dive, S: LyraState) { const done = d.s.done.includes('graft'); ACTS.set(S, fresh(done)); HEART.stop = done; if (done) void d.flora.more('lyrc'); W.uBeat.value.set(0, 0, done ? 1 : 0, done ? 4000 : 0); }
/** the beat has got to where the car is */
export function beatHere(d: Dive) { const s = d.craft.speed, J = d.jobs; if (d.docked) return; J.event('beat', null); if (s < .7) { J.event('hush', null); if (!d.lamps) J.event('hushdark', null); } }
/** something has been set down: the graft, at the foot of the seed */
export function gaveLyra(d: Dive, m: string) { const A = ACTS.get(d.set.state as LyraState); if (m === 'graft' && A && A.fin < 0 && !A.end) { A.fin = 0; d.line('fin0', 0); void d.flora.more('lyrc'); } }
export function tickActs(d: Dive, S: LyraState, dt: number) {
  const A = ACTS.get(S); if (!A) return; const c = d.craft as Rover, p = c.p, J = d.jobs, say = (k: string, w = 120) => d.line(k, w), ev = (e: string) => J.event(e, null), still = c.speed < .6 && !d.docked;
  /* ---- one note of the sounder: whatever is hollow answers */
  if (d.son.age < A.ping && !d.docked) {
    if (room('choir', p, 1.05) && PIPES.length) { let b = -1, bd = 52; PIPES.forEach((q, i) => { const D = Math.hypot(q.p.x - p.x, q.p.z - p.z); if (D < bd) { bd = D; b = i; } }); if (b >= 0) { const n = PIPES[b].n; sing(b, 4.2); if (b !== A.last) { ev('note'); A.run = n === A.run ? A.run + 1 : n === 0 ? 1 : 0; A.last = b; d.hud.small(['Low', 'Lower middle', 'Middle', 'Upper middle', 'High'][n] + (A.run > 1 ? `. ${A.run} in order` : '')); if (A.run === 5) { A.run = 0; ev('tune'); say('tune'); PIPES.forEach((_, i) => { if (i % 2) setTimeout(() => sing(i, 5.5), 1600 + i * 60); }); } } } }
    else if (A.stage) { STAGE.clap = 7; setTimeout(() => voice.play('applause', 1.5, STAGE.p, 260), 1300); ev('applause'); say('applause'); }
    else if (room('vault', p)) say('shh');
  }
  A.ping = d.son.age;
  /* ---- drawers, behind one's back */
  DRAWERS.forEach((q, i) => { if (q.a > .9) { if (!A.dr.has(i)) { A.dr.add(i); ev('drawer'); say('drawer', 200); } } else if (q.a < .1) A.dr.delete(i); });
  /* ---- a picture is finished */
  if (CLOTH.row >= 56 && A.row < 56) { ev('woven'); say('woven' + CLOTH.n, 0); } A.row = CLOTH.row;
  /* ---- the curtain is up */
  { const up = STAGE.open > .9; if (up && !A.stage) { ev('curtain'); say('curtain', 200); } A.stage = up; }
  /* ---- thirty-eight degrees */
  { const l = waterL(p.x, p.y, p.z), In = l !== null && Math.abs(l - BATH_Y) < .5 && p.y < l + 1 && room('bath', p); A.soak = In && c.speed < 1 ? A.soak + dt : 0; if (A.soak > 0) { c.hull = Math.min(100, c.hull + dt * 2.2); if (A.soak - dt < 7 && A.soak >= 7) { ev('bathed'); say('bathed', 200); d.h.toast('Warm through', 'log'); } } }
  /* ---- a tap in the wall, and what comes out of it burns like anything */
  { let near = false; for (const t of TAPS) if (t.distanceTo(p) < 6.5) { near = true; if (still && c.charge < c.spec.charge - .2) { A.tap += dt; if (A.tap - dt < .4 && A.tap >= .4) { voice.play('gulp2', .8, t, 40); d.hud.small('Sap. Filling the cells'); say('tap', 300); } c.charge = Math.min(c.spec.charge, c.charge + dt * c.spec.charge * .07); if (R() < dt * 5) d.fx.puff({ n: 1, at: _a.copy(t).addScaledVector(UP, 1.2), r: .08, v: _b.set(0, -1.6, 0), s: .1, life: .7, size: .10, k: 2, col: 0xffa020, a: .95, drag: .1 }); if (A.tap > 4 && !A.tapped) { A.tapped = true; ev('tapped'); } } break; } if (!near) { A.tap = 0; A.tapped = false; } }
  /* ---- dark, and still: the ones on the shelves breathe */
  A.lie = still && !d.lamps && room('vault', p) ? A.lie + dt : 0; if (A.lie >= 14 && A.lie - dt < 14) { ev('breathed'); say('breathed', 200); }
  /* ---- being looked at, and not minding */
  A.eye = still && !d.lamps && room('mead', p) && EYES.n > 2 ? A.eye + dt : 0; if (A.eye >= 9 && A.eye - dt < 9) { ev('seen'); say('seen', 200); }
  A.fig = room('cut', p) && still && FIGS.filter(f => f.p.distanceTo(p) < 60 && Math.cos(Math.atan2(-(p.x - f.p.x), -(p.z - f.p.z)) + Math.PI - f.o.rotation.y) > .9).length > 4 ? A.fig + dt : 0; if (A.fig >= 5 && A.fig - dt < 5) { ev('watched'); say('watched', 200); }
  /* ---- moss, with springs in it */
  { const on = room('quilt', p) && DOMES.some(q => { const r = RM.quilt, cs = Math.cos(r.yaw), sn = Math.sin(r.yaw); return Math.hypot(r.x + q[0] * cs + q[1] * sn - p.x, r.z - q[0] * sn + q[1] * cs - p.z) < q[2] * .9; }); if (c.air > .9 && on) A.hop = true; else if (A.hop && c.air === 0) { A.hop = false; if (on) { ev('bounced'); voice.play('unfold', .7, p, 60); c.v.y += 3.2; d.fx.silt(_a.copy(p).addScaledVector(UP, -.8), 14, 1.6, .7); say('bounced', 200); } } }
  /* ---- her stroke, felt from near by */
  if (!HEART.stop && S.t < dt * 1.01 && room('heart', p)) { ev('stroke'); say('stroke', 240); }
  /* ---- after the graft. She lifts the hammer, and does not let it fall */
  if (A.fin >= 0 && !A.end) {
    const t0 = A.fin; A.fin += dt; const at = (t: number) => t0 < t && A.fin >= t; if (at(4)) say('fin1', 0); if (at(11)) { HEART.stop = true; say('fin2', 0); } if (at(17)) S.t = 21; /* twenty seconds of nothing at all */ if (at(24)) say('fin3', 0); if (at(37)) { S.t = 0; A.bloom = .01; d.quake = .5; d.h.toast('It beats', 'log'); } if (at(41)) { ev('took'); say('fin4', 0); } if (A.fin > 80) A.end = true;
  }
  /* it comes up from below, room by room, at a walking pace; then faster */
  if (A.bloom > 0) { A.bloom = Math.min(1, A.bloom + dt * .25); A.front = Math.min(4000, A.front + dt * (26 + A.front * .06)); const D = Math.hypot(p.x, p.y + 1330, p.z), k = A.bloom * smooth(0, 60, A.front - D); d.mood.dusk = -.60 * k; if (k > .1 && !d.docked) { A.petal -= dt; if (A.petal < 0) { A.petal = .10; const e = d.h.e.cam.position; d.fx.puff({ n: 1, at: _a.set(e.x + (R() - .5) * 34, e.y + 6 + R() * 8, e.z + (R() - .5) * 34), r: .4, v: _b.set(.3, -.55, .1), s: .3, life: 9, size: .07 + R() * .06, k: 2, col: [0xffc0d0, 0xfff0d8, 0xffd890, 0xd8c0ff][Math.floor(R() * 4)], a: .95 * k, drag: .6 }); } } }
  W.uBeat.value.z = A.bloom; W.uBeat.value.w = A.front; void clamp; void damp;
}
