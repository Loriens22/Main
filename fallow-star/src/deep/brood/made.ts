import type * as THREE from 'three';
import { Body } from '../beast';
import { breed, frame, plan, type Bred } from './breed';
import { coat, wardrobe, type Cloth } from './wear';
import type { Kind } from './kind';
import { fill } from './terse';
/** shapes that were bred already; a species keeps its shape while anyone wears it */
const shapes = new Map<string, { b: Bred; at: number }>();
export async function shape(k: Kind): Promise<Bred> { let s = shapes.get(k.id); if (!s) { const p = await plan(k.plan); s = shapes.get(k.id); if (!s) { s = { b: breed(p, fill(p.m, k.form)), at: 0 }; shapes.set(k.id, s); if (shapes.size > 60) { const L = [...shapes].sort((a, b) => a[1].at - b[1].at); for (const [q, v] of L.slice(0, 15)) if (q !== k.id && !v.b.near.userData.used) { [v.b.near, v.b.far, v.b.min].forEach(g => g.dispose()); shapes.delete(q); } } } } s.at = performance.now(); return s.b; }
export const sheetSize = (m: number) => m > 22 ? 2048 : m > 1.6 ? 1024 : 512;
/** a whole animal of the Census; its length on the model is `len`, scale it to size */
export async function make(k: Kind, px = 0): Promise<Body> {
  const b = await shape(k); b.near.userData.used = (b.near.userData.used || 0) + 1; const t: Cloth = wardrobe.get(k.id, b, k.coat, px || sheetSize(k.size[1])); const g = frame(b, null as unknown as THREE.Material); const B = new Body('kin.' + k.id, g as THREE.Group, { ...k.fell }, 1, (part, same) => coat(t, k.fell, part, same)); B.gait = (await plan(k.plan)).m.gait; B.o0 = b.at; const d = B.dispose.bind(B); B.dispose = () => { d(); wardrobe.free(t); b.near.userData.used--; }; return B;
}
