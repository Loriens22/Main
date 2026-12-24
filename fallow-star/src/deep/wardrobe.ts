import * as THREE from 'three';
import type { Dive } from './dive';
import { prop } from './jobs';
import { deepMat } from './parts';
/** What the Haywain has on its cart for a boat that wants to look nice. None of it does anything */
export type Wear = 'paint' | 'gel' | 'fig';
export interface Trim { n: string; w: string; c: number; hex?: number; }
export const PAINTS: Trim[] = [{ n: 'Coot black', w: 'It is what coots are', c: 0, hex: 0x34393d }, { n: 'Pillar red', w: 'It came off a pillar', c: 60, hex: 0xa62a20 }, { n: 'Bathroom green', w: 'Every bathroom, once', c: 60, hex: 0x6f9c86 }, { n: 'Somebody’s blue', w: 'They want it back', c: 80, hex: 0x2f5a86 }, { n: 'Cream, with age', w: 'It was white', c: 80, hex: 0xd9ceb0 }, { n: 'Plum', w: 'It is still wet', c: 120, hex: 0x5c2848 }, { n: 'Taxi', w: 'People will wave at you', c: 160, hex: 0xc89a22 }];
export const GELS: Trim[] = [{ n: 'Plain glass', w: 'As issued', c: 0 }, { n: 'Barley sugar', w: 'Like coming home', c: 50, hex: 0xffc27a }, { n: 'Bottle', w: 'Medicinal', c: 50, hex: 0x9affb4 }, { n: 'Moon', w: 'Ours, not theirs', c: 80, hex: 0x9cc4ff }, { n: 'Darkroom', w: 'Shy things mind it less', c: 120, hex: 0xff5a40 }, { n: 'Boiled violet', w: 'It is a mistake. Everybody has one', c: 120, hex: 0xc79aff }];
export const FIGS: Trim[] = [{ n: 'Nothing', w: 'Plain is not a crime', c: 0 }, { n: 'A brass duck', w: 'It looks where you look', c: 90 }, { n: 'A galloper', w: 'Off the carousel. Paid for', c: 140 }, { n: 'A weathercock', w: 'Points at the sky. Down there it is guessing', c: 90 }, { n: 'A china dog', w: 'There is another. It is looking for it', c: 140 }, { n: 'A teapot', w: 'With its cosy on', c: 180 }];
const BODY = 'hull#34393d';
/** puts on what has been chosen */
export function dress(d: Dive) {
  const c = d.craft, w = d.s.wear; if (!c?.kit || c.kind !== 'sub') return; const hex = PAINTS[w.paint || 0]?.hex ?? PAINTS[0].hex!; c.kit.root.traverse(o => { const m = o as THREE.Mesh; if (!m.isMesh) return; const u = m.userData; if (u.pn === undefined) { const n = (m.material as THREE.Material).name; u.pn = n === BODY ? 1 : 0; } if (u.pn) m.material = deepMat('hull#' + hex.toString(16).padStart(6, '0'), !!m.geometry.attributes.aBake); });
  const old = c.kit.root.getObjectByName('FIG'); if (old) old.removeFromParent(); if (w.fig) { const g = new THREE.Group(); g.name = 'FIG'; const f = prop('fig' + w.fig); f.traverse(o => { o.castShadow = true; }); g.add(f); g.position.set(0, 1.47, -1.40); g.scale.setScalar(1.25); c.kit.root.add(g); }
}
/** where the great ones are just now, for the chart: those that have been looked at by name, the rest as a question */
export function whoIsAbout(d: Dive) { return d.fauna.spots.filter(s => s.sp.giant && s.gone < d.fauna.now).map(s => ({ name: (d.s.guide[s.sp.id] || 0) >= 1 ? s.sp.name : '?', x: s.p.x, z: s.p.z, k: 'giant' })); }
