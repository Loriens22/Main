import * as THREE from 'three';
import { MeshoptSimplifier } from 'meshoptimizer/simplifier';
import { crowd, type Ctx } from './fields';
/** Fewer triangles for what is far off, worked out here on the same corners, so that nothing more has to be fetched */
export const thinReady = MeshoptSimplifier.ready;
const made = new WeakMap<THREE.BufferGeometry, Map<number, THREE.BufferGeometry>>();
export function thin(g: THREE.BufferGeometry, k: number): THREE.BufferGeometry {
  let M = made.get(g); if (!M) made.set(g, M = new Map()); const h = M.get(k); if (h) return h; const P = g.attributes.position, I = g.index; if (!I || I.count < 180) { M.set(k, g); return g; }
  const pos = new Float32Array(P.count * 3); for (let i = 0; i < P.count; i++) { pos[i * 3] = P.getX(i); pos[i * 3 + 1] = P.getY(i); pos[i * 3 + 2] = P.getZ(i); } const ix = new Uint32Array(I.array), want = Math.max(36, Math.floor(ix.length * k / 3) * 3);
  let [r] = MeshoptSimplifier.simplify(ix, pos, 3, want, .06, ['Prune']); if (r.length > want * 1.7) { const [q] = MeshoptSimplifier.simplifySloppy(ix, pos, 3, null, want, .12); if (q.length > want * .3) r = q; }
  const o = new THREE.BufferGeometry(); for (const n in g.attributes) o.setAttribute(n, g.attributes[n]); o.setIndex(new THREE.BufferAttribute(P.count < 65536 ? new Uint16Array(r) : r, 1)); if (!g.boundingSphere) g.computeBoundingSphere(); o.boundingSphere = g.boundingSphere; o.boundingBox = g.boundingBox; M.set(k, o); return o;
}
export interface Stand { k: string; m: THREE.Matrix4; }
/** many of several things. Within `R` of the eye all of it is there; further off a tenth of the corners, and past `far` nothing. Call `move(i)` when one has been moved */
export function stands(C: Ctx, S: Stand[], o: { R?: number; k?: number; far?: number; solid?: RegExp | false; every?: number } = {}) {
  S = S.slice(); const { d, L, tick } = C, R = o.R ?? 90, far = o.far ?? 340, names = [...new Set(S.map(s => s.k))], BS = new Map(names.map(n => { const o = L.src(n), b = new THREE.Box3(); o.updateWorldMatrix(true, true); const inv = o.matrixWorld.clone().invert(); o.traverse(q => { const m = q as THREE.Mesh; if (m.isMesh && !/^COL/.test(m.name)) { m.geometry.boundingBox || m.geometry.computeBoundingBox(); b.union(m.geometry.boundingBox!.clone().applyMatrix4(m.matrixWorld).applyMatrix4(inv)); } }); return [n, b.getBoundingSphere(new THREE.Sphere())]; })), P = S.map(s => BS.get(s.k)!.center.clone().applyMatrix4(s.m)), RR = S.map(s => BS.get(s.k)!.radius * s.m.getMaxScaleOnAxis() * .8), only = /^(?!COL)/;
  const N = names.map(n => { const src = L.src(n), c = S.filter(s => s.k === n).length, full = crowd(d, src, c, undefined, only), low = crowd(d, src, c, undefined, only); for (const m of low.meshes) m.geometry = thin(m.geometry, o.k ?? .12); for (const m of full.meshes) m.castShadow = true; return { n, full, low, a: 0, b: 0 }; }), by = new Map(N.map(q => [q.n, q]));
  if (o.solid !== false) for (const s of S) L.shape(s.k, L.src(s.k), o.solid || /^(?!N_|A_)/, s.m);
  let f = 0; const fill = () => { const e = d.h.e.cam.position; for (const q of N) q.a = q.b = 0; S.forEach((s, i) => { const D = P[i].distanceTo(e) - RR[i]; if (D > far) return; const q = by.get(s.k)!; if (D < R) q.full.set(q.a++, s.m); else q.low.set(q.b++, s.m); }); for (const q of N) { for (const m of q.full.meshes) { m.count = q.a; m.visible = q.a > 0; } for (const m of q.low.meshes) { m.count = q.b; m.visible = q.b > 0; } q.full.done(); q.low.done(); } };
  fill(); tick.push((_d, _t, near) => { if (near < far && f++ % (o.every ?? 20) === 0) fill(); });
  return { fill, move(i: number) { P[i].copy(BS.get(S[i].k)!.center).applyMatrix4(S[i].m); }, P };
}
