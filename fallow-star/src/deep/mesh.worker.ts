import { Mesher, type Job, type Mesh } from './mesher';
import { makeRealm } from './realms';
import { MeshoptSimplifier as Z } from 'meshoptimizer/simplifier'; let ready = false; void Z.ready.then(() => { ready = true; });
/** the same piece with a third of the triangles, for when it is further off than a dot can tell: nowhere more than .08 of a cell astray, and its edges left as they are, so that it still meets its neighbours */
export const ASTRAY = .08;
function thin(r: Mesh, v: number) {
  if (!ready || r.idx.length < 900) return; const n = r.pos.length / 3, W = [r.wa, r.wb, r.wc, r.wd].filter(w => w) as Uint8Array[], na = 4 + 4 * W.length, A = new Float32Array(n * na), sc = Z.getScale(r.pos, 3) || 1, E = ASTRAY * v / sc; for (let i = 0; i < n; i++) { const k = i * na; for (let j = 0; j < 3; j++) A[k + j] = r.nor[i * 4 + j] / 127; A[k + 3] = r.ao[i * 4] / 255; for (let q = 0; q < W.length; q++) for (let j = 0; j < 4; j++) A[k + 4 + q * 4 + j] = W[q][i * 4 + j] / 255; }
  const [q] = Z.simplifyWithAttributes(new Uint32Array(r.idx), r.pos, 3, A, na, [1, 1, 1, .6, ...Array(4 * W.length).fill(.3)].map(w => w * E), null, 0, E, ['LockBorder']); if (q.length < r.idx.length * .8) r.thin = r.idx instanceof Uint16Array ? new Uint16Array(q) : q.slice();
}
let M: Mesher | null = null; const post = self as unknown as { postMessage: (m: any, t: any[]) => void };
self.onmessage = (e: MessageEvent) => { const d = e.data; if (d.realm) { M = new Mesher(makeRealm(d.realm)); return; } const r = M!.run(d as Job); if (!r.empty) thin(r, d.v); post.postMessage(r, r.empty ? [] : [r.pos.buffer, r.nor.buffer, r.wa.buffer, r.wb.buffer, r.ao.buffer, r.idx.buffer, ...(r.thin ? [r.thin.buffer] : []), ...(r.wc ? [r.wc.buffer, r.wd!.buffer] : []), ...r.things.map(t => t.m.buffer)]); };
