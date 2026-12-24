import * as THREE from 'three';
import type { Dive } from './dive';
import { BRINE } from './realm_tarn';
import { Sub } from './craft';
/** things that stand on the floor of the Low Field and were not grown there */
export async function buildTarn(d: Dive) { (d.craft as Sub).brine = (x, y, z) => { const q = Math.hypot((x - BRINE.x) / 170, (z - BRINE.z) / 132); return q < 1 && y < BRINE.y + 6 && y > BRINE.y - 14 ? BRINE.y + .5 + .22 * Math.sin(x * .13 + d.time * .8) + .16 * Math.sin(z * .19 - d.time * .6) : null; }; }
export function tickTarn(d: Dive, dt: number) { void d; void dt; }
void THREE;
