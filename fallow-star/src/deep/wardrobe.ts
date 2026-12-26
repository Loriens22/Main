import type * as THREE from 'three';
import type { Dive } from './dive';
import { prop } from './jobs';
import { deepMat } from './parts';
import { SEAT, coatOf, figOf, seat, trimsOf, type Trim, type Wear } from './coats';
export { GELS, type Trim, type Wear } from './coats';
export const trims = (d: Dive): Record<Wear, Trim[]> => trimsOf(d.w.id);
/** puts on what has been chosen */
export function dress(d: Dive) {
  const c = d.craft, w = d.s.wear, T = SEAT[d.w.id]; if (!c?.kit || !T) return; c.kit.root.traverse(o => { const m = o as THREE.Mesh; if (!m.isMesh) return; const n = m.userData.bare ??= (m.material as THREE.Material).name, to = coatOf(d.w.id, w, n); if (to) m.material = deepMat(to, !!m.geometry.attributes.aBake); });
  seat(d.w.id, c.kit.root, w.fig ? prop(figOf(d.w.id, w.fig)) : null);
}
/** what a job leaves one with to put on; and it is put on */
export function trimmed(d: Dive, job: string) { for (const [k, L] of Object.entries(trims(d)) as [Wear, Trim[]][]) L.forEach((x, i) => { if (x.j !== job || d.s.own.includes(k + i)) return; d.s.own.push(k + i); d.s.wear[k] = i; dress(d); }); }
/** where the great ones are just now, for the chart: those that have been looked at by name, the rest as a question */
export function whoIsAbout(d: Dive) { return d.fauna.spots.filter(s => s.sp.giant && s.gone < d.fauna.now).map(s => ({ name: (d.s.guide[s.sp.id] || 0) >= 1 ? s.sp.name : '?', x: s.p.x, z: s.p.z, k: 'giant' })); }
