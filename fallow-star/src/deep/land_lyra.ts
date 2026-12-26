import type { Dive } from './dive';
import { W } from './medium';
/** a beat every forty-one seconds, from the bottom up. It runs through the roots at 170 metres in one */
export const BEAT = 41, PACE = 170;
export async function buildLyra(d: Dive) { d.set.state = { t: 0 }; }
export function tickLyra(d: Dive, dt: number) { const S = d.set.state; S.t = (S.t + dt) % BEAT; W.uBeat.value.set(S.t * PACE, Math.exp(-S.t / 9), W.uBeat.value.z, 0); }
