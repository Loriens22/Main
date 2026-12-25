import * as THREE from 'three';
import type { Dive } from './dive';
import { prop } from './jobs';
import { deepMat } from './parts';
/** What the Haywain has on its cart, and the thirty-one families in their baskets, for a craft that wants to look nice. None of it does anything */
export type Wear = 'paint' | 'gel' | 'fig';
export interface Trim { n: string; w: string; c: number; hex?: number; /** not for sale: it comes with this job */ j?: string; }
export const PAINTS: Trim[] = [{ n: 'Coot black', w: 'It is what coots are', c: 0, hex: 0x34393d }, { n: 'Pillar red', w: 'It came off a pillar', c: 60, hex: 0xa62a20 }, { n: 'Bathroom green', w: 'Every bathroom, once', c: 60, hex: 0x6f9c86 }, { n: 'Somebody’s blue', w: 'They want it back', c: 80, hex: 0x2f5a86 }, { n: 'Cream, with age', w: 'It was white', c: 80, hex: 0xd9ceb0 }, { n: 'Plum', w: 'It is still wet', c: 120, hex: 0x5c2848 }, { n: 'Taxi', w: 'People will wave at you', c: 160, hex: 0xc89a22 }];
export const GELS: Trim[] = [{ n: 'Plain glass', w: 'As issued', c: 0 }, { n: 'Barley sugar', w: 'Like coming home', c: 50, hex: 0xffc27a }, { n: 'Bottle', w: 'Medicinal', c: 50, hex: 0x9affb4 }, { n: 'Moon', w: 'Ours, not theirs', c: 80, hex: 0x9cc4ff }, { n: 'Darkroom', w: 'Shy things mind it less', c: 120, hex: 0xff5a40 }, { n: 'Boiled violet', w: 'It is a mistake. Everybody has one', c: 120, hex: 0xc79aff }];
export const FIGS: Trim[] = [{ n: 'Nothing', w: 'Plain is not a crime', c: 0 }, { n: 'A brass duck', w: 'It looks where you look', c: 90 }, { n: 'A galloper', w: 'Off the carousel. Paid for', c: 140 }, { n: 'A weathercock', w: 'Points at the sky. Down there it is guessing', c: 90 }, { n: 'A china dog', w: 'There is another. It is looking for it', c: 140 }, { n: 'A teapot', w: 'With its cosy on', c: 180 }];
/** and what is let down in baskets on a Thursday, for a motor car */
const PAINTS_M: Trim[] = [{ n: 'Lodge cream', w: 'Two coats. Dot did the wheels', c: 0, hex: 0xe6e1d2 }, { n: 'Pantry door', w: 'It was a door', c: 60, hex: 0x4c7a60 }, { n: 'Boiler red', w: 'It is always a little warm', c: 60, hex: 0xa22c1e }, { n: 'Airmail', w: 'It arrives sooner', c: 80, hex: 0x3c68a0 }, { n: 'Custard', w: 'With a skin on', c: 80, hex: 0xdcb044 }, { n: 'Aubergine', w: 'Moths like it. Do not ask what for', c: 120, hex: 0x4c2442 }, { n: 'Soot', w: 'They will not see you. You will not see you', c: 160, hex: 0x222428 }];
const FIGS_M: Trim[] = [{ n: 'Nothing', w: 'One keeps a tidy bonnet', c: 0 }, { n: 'A tin drummer', w: 'Drums when it is shaken', c: 90 }, { n: 'A white knight', w: 'Two along and one across', c: 140 }, { n: 'A snow globe', w: 'There is a house in it. There is a light on', c: 180 }, { n: 'A brass bell', w: 'So that they hear one coming, and can go in', c: 90 }, { n: 'A gnome', w: 'It asked to come', c: 140 }, { n: 'A paper hat', w: 'It was on the table, with your name by it', c: 0, j: 'birthday' }];
export const trims = (d: Dive): Record<Wear, Trim[]> => d.w.id === 'mars' ? { paint: PAINTS_M, gel: GELS, fig: FIGS_M } : { paint: PAINTS, gel: GELS, fig: FIGS };
const SEAT: Record<string, [string, number, number, number, number, number]> = { sub: ['hull#34393d', 1.47, -1.40, 1.25, 0, 0], rover: ['hull#e6e1d2', .705, -2.0, 1.35, 5, -.24] };
/** puts on what has been chosen */
export function dress(d: Dive) {
  const c = d.craft, w = d.s.wear, T = c && SEAT[c.kind]; if (!c?.kit || !T) return; const P = trims(d).paint, hex = P[w.paint || 0]?.hex ?? P[0].hex!; c.kit.root.traverse(o => { const m = o as THREE.Mesh; if (!m.isMesh) return; const u = m.userData; if (u.pn === undefined) { const n = (m.material as THREE.Material).name; u.pn = n === T[0] ? 1 : 0; } if (u.pn) m.material = deepMat('hull#' + hex.toString(16).padStart(6, '0'), !!m.geometry.attributes.aBake); });
  const old = c.kit.root.getObjectByName('FIG'); if (old) old.removeFromParent(); if (w.fig) { const g = new THREE.Group(); g.name = 'FIG'; const f = prop('fig' + (w.fig + T[4])); f.traverse(o => { o.castShadow = true; }); g.add(f); g.position.set(0, T[1], T[2]); g.scale.setScalar(T[3]); g.rotation.x = T[5]; c.kit.root.add(g); }
}
/** what a job leaves one with to put on; and it is put on */
export function trimmed(d: Dive, job: string) { for (const [k, L] of Object.entries(trims(d)) as [Wear, Trim[]][]) L.forEach((x, i) => { if (x.j !== job || d.s.own.includes(k + i)) return; d.s.own.push(k + i); d.s.wear[k] = i; dress(d); }); }
/** where the great ones are just now, for the chart: those that have been looked at by name, the rest as a question */
export function whoIsAbout(d: Dive) { return d.fauna.spots.filter(s => s.sp.giant && s.gone < d.fauna.now).map(s => ({ name: (d.s.guide[s.sp.id] || 0) >= 1 ? s.sp.name : '?', x: s.p.x, z: s.p.z, k: 'giant' })); }
