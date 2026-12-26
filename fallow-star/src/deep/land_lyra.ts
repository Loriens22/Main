import * as THREE from 'three';
import type { Dive } from './dive';
import type { Rover } from './craft';
import { W } from './medium';
import { Fields } from './fields';
import { Land } from './land';
import { COMER } from './live';
import { thinReady } from './lod';
import { ROOMS_LA, waterL, BATH_Y, LAKE_Y } from './rooms_lyra_a';
import { HEART, ROOMS_LB } from './rooms_lyra_b';
import { voice } from './voice';
import { tendLyra } from './folk_lyra';
import { loadProps } from './jobs';
import { beatHere, beginActs, tickActs } from './acts_lyra';
import { damp, lerp } from '../core/globals';
/** a beat every forty-one seconds, from the bottom up. It runs through the roots at 170 metres in one */
export const BEAT = 41, PACE = 170;
type P3 = [number, number, number];
export interface LyraState { t: number; n: number; L: Land; rooms: Fields; med: number; col: P3; }
const _a = new THREE.Vector3();
/** what one sees with the head under: lake, bath, sap */
const UNDER: Record<string, { k: P3; g: P3 }> = { lake: { k: [.115, .038, .034], g: [.004, .040, .046] }, bath: { k: [.05, .12, .11], g: [.09, .045, .040] }, sap: { k: [.03, .16, .60], g: [.16, .062, .008] } };
export async function buildLyra(d: Dive) {
  await Promise.all([thinReady, loadProps('underkit')]); const L = new Land(d, { n: {} } as any); const S: LyraState = { t: 0, n: 0, L, rooms: new Fields(d, L, [...ROOMS_LA, ...ROOMS_LB]), med: 0, col: [0, 0, 0] }; d.set.state = S; (d.craft as Rover).water = waterL; d.fauna.level = waterL; d.fauna.dive = d; d.fx.dry = true; { const c = d.craft as Rover; c.g = 8.8; c.push = 14.6; } beginActs(d, S);
  await S.rooms.want('taproot'); void S.rooms.want('shed');
}
export function tickLyra(d: Dive, dt: number) {
  const S = d.set.state as LyraState; const t0 = S.t; S.t = (S.t + dt) % BEAT; { /* when it gets to whoever listens */ const D = Math.hypot(d.craft.p.x, d.craft.p.y + 1330, d.craft.p.z) / PACE; if (t0 < D && S.t >= D) { if (D > .6) voice.play(HEART.stop ? 'thrum2' : 'thrum', 1.1, null); beatHere(d); } } W.uBeat.value.set(S.t * PACE, Math.exp(-S.t / 9), W.uBeat.value.z, W.uBeat.value.w); COMER.value.copy(d.craft.p); S.L.tick(S.n++); S.rooms.tick(dt); tendLyra(d, S, dt); tickActs(d, S, dt);
  { const e = d.h.e.cam.position, lv = waterL(e.x, e.y, e.z), wet = lv !== null && e.y < lv - .05 ? 1 : 0; S.med = damp(S.med, wet, 8, dt); const m = d.view.med as any, k = S.med; m.Kc0 ||= m.Kc; if (wet) { const q = UNDER[Math.abs(lv! - LAKE_Y) < 1 ? 'lake' : Math.abs(lv! - BATH_Y) < 1 ? 'bath' : 'sap']; S.col = q.g; m.Kw = q.k; } if (m.Kw) m.Kc = <P3>[0, 1, 2].map(i => lerp(m.Kc0[i], m.Kw[i], k)); if (k > .3) { W.uGlow.value.lerp(_a.set(...S.col), k * .6); W.uGlowU.value.lerp(_a.set(S.col[0] * 2.4, S.col[1] * 2.4, S.col[2] * 2.4), k * .6); W.uGlowN.value.lerp(_a.set(S.col[0] * .3, S.col[1] * .3, S.col[2] * .3), k * .6); } }
}
