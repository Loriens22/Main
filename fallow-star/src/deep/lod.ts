import * as THREE from 'three';
import type { Ctx } from './fields';
import type { Dive } from './dive';
/** Fewer triangles for what is small on the screen, worked out on the player's own machine from the same corners, so that nothing more has to be fetched. A step is taken only when nobody could tell: when what it leaves out is thinner than a dot of the picture */
/** how far each step may stray, in metres of the model's own measure */ export const STRAY = [.008, .024, .07, .2, .55];
/** dots of the picture to a metre one metre away; how many dots may be left out */ export const PIX = { k: 900, tol: 1.15 };
export const look = (e: { h: number; cam: THREE.PerspectiveCamera }) => { PIX.k = e.h / (2 * Math.tan(e.cam.fov * Math.PI / 360)); };
/** 0 all of it … 5, for something `D` metres off and `s` times as big as it was built */
export const stepAt = (D: number, s = 1) => { const m = PIX.tol * Math.max(D, .1) / (PIX.k * s); let l = 0; while (l < STRAY.length && STRAY[l] < m) l++; return l; };
export class Chain { /** by step; the same one twice where nothing was gained */ g: THREE.BufferGeometry[]; ok = false; soup = false; constructor(public base: THREE.BufferGeometry, /** metres to one of its own measures */ public unit = 1) { this.g = [base, ...STRAY.map(() => base)]; } }
const made = new WeakMap<THREE.BufferGeometry, Chain>(), wait = new Map<number, Chain>(); let W0: Worker | null | undefined, n0 = 0, /** sent for, not here yet */ again = false;
/** takes on the helper. If it never turned up (the server was busy) it is sent for again, and what it had been asked for is asked for again; a shape it falls over keeps all its corners */
const hire = (n = 0): Worker | null => {
  if (W0 !== undefined) return W0; let here = false; const give = () => { W0 = null; for (const c of wait.values()) c.ok = true; wait.clear(); };
  try {
    const w = W0 = new Worker(new URL('./thin.worker.ts', import.meta.url), { type: 'module' }); w.onmessage = e => { here = true; const c = wait.get(e.data.id); wait.delete(e.data.id); if (c) take(c, e.data.out); };
    w.onerror = e => { if (W0 !== w) return; w.terminate(); if (here) { const [id, c] = wait.entries().next().value || []; if (c) { c.ok = true; wait.delete(id!); } } if (n >= 5) { console.warn('thin worker', e.message); give(); return; } W0 = null; again = true; setTimeout(() => { again = false; W0 = undefined; const L = [...wait]; if (hire(n + 1)) for (const [id, c] of L) send(id, c); else give(); }, here ? 50 : 400 * 2 ** n); };
  } catch { give(); } return W0!;
};
function take(c: Chain, out: (Uint32Array | null)[]) {
  const b = c.base, P = b.attributes.position; let g = b; out.forEach((r, i) => { if (r) { g = new THREE.BufferGeometry(); for (const n in b.attributes) g.setAttribute(n, b.attributes[n]); g.setIndex(new THREE.BufferAttribute(P.count < 65536 ? new Uint16Array(r) : r, 1)); g.boundingSphere = b.boundingSphere; g.boundingBox = b.boundingBox; } c.g[i + 1] = g; }); c.ok = true;
}
/** `soup`: leaves and hairs, none of which may be dropped for being small */
export function chain(g: THREE.BufferGeometry, soup = false, unit = 1): Chain {
  let c = made.get(g); if (c) return c; made.set(g, c = new Chain(g, unit)); if (!g.boundingSphere) g.computeBoundingSphere(); if (!g.boundingBox) g.computeBoundingBox(); const P = g.attributes.position, I = g.index; if (!I || I.count < 540 || Object.keys(g.morphAttributes).length || g.drawRange.count !== Infinity) { c.ok = true; return c; } const id = ++n0; if (W0 === undefined) hire(); wait.set(id, c); c.soup = soup; if (W0) send(id, c); else if (!again) { c.ok = true; wait.delete(id); } return c;
}
function send(id: number, c: Chain) {
  const g = c.base, P = g.attributes.position, I = g.index!, { unit, soup } = c, n = P.count, pos = new Float32Array(n * 3), N = g.attributes.normal, U = g.attributes.uv, B = g.attributes.aBake || g.attributes.color, A = new Float32Array(n * 6); for (let i = 0; i < n; i++) { pos[i * 3] = P.getX(i); pos[i * 3 + 1] = P.getY(i); pos[i * 3 + 2] = P.getZ(i); const k = i * 6; if (N) { A[k] = N.getX(i); A[k + 1] = N.getY(i); A[k + 2] = N.getZ(i); } if (U) { A[k + 3] = U.getX(i); A[k + 4] = U.getY(i); } if (B) A[k + 5] = B.getX(i); }
  const idx = new Uint32Array(I.array); W0!.postMessage({ id, pos, idx, att: A, na: 6, w: [2, 2, 2, 5, 5, 3], err: STRAY.map(e => e / unit), soup }, [pos.buffer, idx.buffer, A.buffer]);
}
export const SOUP = /^LIVE_(leaf|fluff|petal|moss|mould)/;
const plain = (m: THREE.Mesh) => m.isMesh && !(m as any).isSkinnedMesh && !(m as any).isInstancedMesh && !(m.geometry as any).isInstancedBufferGeometry && !!m.geometry.index;
/** one thing of many parts: every part gets lighter by its own distance */
export class Lighter {
  private L: { m: THREE.Mesh; c: Chain; l: number }[] = []; constructor(private o: THREE.Object3D) { o.traverse(q => { const m = q as THREE.Mesh; if (plain(m) && m.visible && m.geometry.index!.count >= 540) this.L.push({ m, c: null as any, l: 0 }); }); }
  tick(eye: THREE.Vector3) { for (const q of this.L) { const g = q.m.geometry; if (!q.c) q.c = chain(g, SOUP.test((q.m.material as THREE.Material).name), q.m.matrixWorld.getMaxScaleOnAxis() / this.o.matrixWorld.getMaxScaleOnAxis()); if (!q.c.ok) continue; const s = q.m.matrixWorld.getMaxScaleOnAxis(), b = q.c.base.boundingSphere!, D = _a.copy(b.center).applyMatrix4(q.m.matrixWorld).distanceTo(eye) - b.radius * s, l = stepAt(D, s / q.c.unit); if (l === q.l && g === q.c.g[l]) continue; /* it has been given another shape by whoever looks after it */ if (g !== q.c.g[q.l]) { q.c = null as any; q.l = 0; continue; } q.l = l; q.m.geometry = q.c.g[l]; } }
}
const _a = new THREE.Vector3(), _m = new THREE.Matrix4(), _s = new THREE.Sphere(), FR = new THREE.Frustum(), CP = new THREE.PerspectiveCamera();
/** what the eye takes in, and a hand's breadth round it, so that turning does not uncover holes */
export function wide(cam: THREE.PerspectiveCamera, more = 16) { CP.fov = Math.min(150, cam.fov + more); CP.aspect = cam.aspect * 1.06; CP.near = .1; CP.far = 4000; CP.updateProjectionMatrix(); CP.position.copy(cam.position); CP.quaternion.copy(cam.quaternion); CP.up.copy(cam.up); CP.updateMatrixWorld(); return FR.setFromProjectionMatrix(_m.multiplyMatrices(CP.projectionMatrix, CP.matrixWorldInverse), CP.coordinateSystem, (CP as any).reversedDepth); }
/** many of one thing, each as fine as it needs to be */
export class Crowd {
  private parts: { src: THREE.Mesh; T: THREE.Matrix4; c: Chain; I: Map<THREE.BufferGeometry, THREE.InstancedMesh> }[] = []; ball: THREE.Sphere;
  constructor(private at: THREE.Object3D, src: THREE.Object3D, private n: number, only: RegExp = /^(?!COL)/) {
    src.updateWorldMatrix(true, true); const inv = src.matrixWorld.clone().invert(), box = new THREE.Box3(); src.traverse(q => { const m = q as THREE.Mesh; if (!m.isMesh || !m.visible || !only.test(m.parent!.name + ' ' + m.name) || /^COL/.test(m.name)) return; const T = inv.clone().multiply(m.matrixWorld); if (!m.geometry.boundingBox) m.geometry.computeBoundingBox(); box.union(m.geometry.boundingBox!.clone().applyMatrix4(T)); this.parts.push({ src: m, T, c: chain(m.geometry, SOUP.test((m.material as THREE.Material).name), T.getMaxScaleOnAxis()), I: new Map() }); }); this.ball = box.getBoundingSphere(new THREE.Sphere());
  }
  private inst(p: typeof this.parts[0], g: THREE.BufferGeometry) { let I = p.I.get(g); if (!I) { I = new THREE.InstancedMesh(g, p.src.material, this.n); I.frustumCulled = false; I.castShadow = p.src.castShadow; I.receiveShadow = true; I.renderOrder = p.src.renderOrder; I.name = 'crowd'; this.at.add(I); p.I.set(g, I); } return I; }
  /** `L`: where they stand and how plain each may be */
  fill(L: { m: THREE.Matrix4; l: number }[]) { for (const p of this.parts) { for (const I of p.I.values()) I.count = 0; for (const q of L) { const I = this.inst(p, p.c.g[q.l]); I.setMatrixAt(I.count++, _m.multiplyMatrices(q.m, p.T)); } for (const [g, I] of p.I) { I.visible = I.count > 0; I.castShadow = p.src.castShadow && (g !== p.c.g[5] || g === p.c.g[3]); I.instanceMatrix.needsUpdate = true; } } }
  get meshes() { return this.parts.flatMap(p => [...p.I.values()]); }
}
export interface Stand { k: string; m: THREE.Matrix4; }
/** many of several things: only those in the picture, each as plain as it may be, and past `far` none. Call `move(i)` when one has been moved */
export function stands(C: Ctx, S: Stand[], o: { R?: number; k?: number; far?: number; solid?: RegExp | false; every?: number } = {}) {
  S = S.slice(); const { d, L, tick } = C, far = o.far ?? 340, names = [...new Set(S.map(s => s.k))], N = names.map(n => ({ n, c: new Crowd(d.view.scene, L.src(n), S.filter(s => s.k === n).length), L: [] as { m: THREE.Matrix4; l: number }[] })), by = new Map(N.map(q => [q.n, q])), P = S.map(s => by.get(s.k)!.c.ball.center.clone().applyMatrix4(s.m)), RR = S.map(s => by.get(s.k)!.c.ball.radius * s.m.getMaxScaleOnAxis());
  if (o.solid !== false) for (const s of S) L.shape(s.k, L.src(s.k), o.solid || /^(?!N_|A_)/, s.m);
  const fill = (hide = false) => { const cam = d.h.e.cam, e = cam.position, F = wide(cam); for (const q of N) q.L.length = 0; if (!hide) S.forEach((s, i) => { const D = P[i].distanceTo(e) - RR[i]; if (D > far) return; /* a little more than itself: its shadow reaches further */ _s.center.copy(P[i]); _s.radius = RR[i] * 1.25 + 7; if (D > 14 && !F.intersectsSphere(_s)) return; by.get(s.k)!.L.push({ m: s.m, l: stepAt(D, s.m.getMaxScaleOnAxis()) }); }); for (const q of N) q.c.fill(q.L); };
  const g = gaze(d, o.every ?? 20); let on = true; fill(); tick.push((_d, _t, near) => { if (near >= far) { if (on) { on = false; fill(true); } return; } if (g(!on)) { on = true; fill(); } });
  return { fill, move(i: number) { P[i].copy(by.get(S[i].k)!.c.ball.center).applyMatrix4(S[i].m); }, P };
}
/** says when it is time to look again: every so many pictures, or when the eye has turned or gone on */
export function gaze(d: Dive, every = 20) { const p = new THREE.Vector3(1e9, 0, 0), f = new THREE.Vector3(), q = new THREE.Vector3(); let n = Math.floor(Math.random() * every); return (must = false) => { const c = d.h.e.cam; c.getWorldDirection(q); if (!must && ++n < every && q.dot(f) > .9945 && p.distanceToSquared(c.position) < 16) return false; n = 0; p.copy(c.position); f.copy(q); return true; }; }
