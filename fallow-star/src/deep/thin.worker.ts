import { MeshoptSimplifier as M } from 'meshoptimizer/simplifier';
/** One shape in, the same shape with fewer and fewer triangles out: each step may stray no further from the original than it is told (metres in the model's own measure) */
export interface ThinJob { id: number; pos: Float32Array; idx: Uint32Array; att: Float32Array; na: number; w: number[]; err: number[]; soup: boolean; }
const post = self as unknown as { postMessage: (m: any, t?: any[]) => void };
/** how far the loose pieces may stray: a part of their own size, and of their thickness. A card on a plate on the front of a drawer must stay in front of both, however far off it is. The answer suits all but the smallest third of them */
export function piece(pos: Float32Array, idx: Uint32Array) {
  const n = pos.length / 3, R = M.generatePositionRemap(pos, 3), F = new Uint32Array(n); for (let i = 0; i < n; i++) F[i] = i; const top = (i: number) => { while (F[i] !== i) { F[i] = F[F[i]]; i = F[i]; } return i; }; for (let i = 0; i < idx.length; i += 3) { const a = top(R[idx[i]]), b = top(R[idx[i + 1]]), c = top(R[idx[i + 2]]); if (b !== a) F[b] = a; const c2 = top(c); if (c2 !== a) F[c2] = a; }
  const B = new Map<number, number[]>(); for (let i = 0; i < idx.length; i++) { const v = idx[i], t = top(R[v]); let b = B.get(t); if (!b) B.set(t, b = [1e9, 1e9, 1e9, -1e9, -1e9, -1e9, 0]); for (let k = 0; k < 3; k++) { const p = pos[v * 3 + k]; if (p < b[k]) b[k] = p; if (p > b[k + 3]) b[k + 3] = p; } b[6]++; }
  const L = [...B.values()].map(b => { const x = b[3] - b[0], y = b[4] - b[1], z = b[5] - b[2]; return [Math.min(Math.hypot(x, y, z) * .055, Math.min(x, y, z) * .3), b[6]]; }).sort((a, b) => a[0] - b[0]); let s = 0; for (const [r, k] of L) { s += k; if (s >= idx.length * .3) return r; } return L.length ? L[L.length - 1][0] : 1;
}
self.onmessage = async (e: MessageEvent<ThinJob>) => {
  await M.ready; const { id, pos, idx, att, na, w, err, soup } = e.data, out: (Uint32Array | null)[] = []; try {
    const scale = M.getScale(pos, 3) || 1, cap = soup ? 1e9 : piece(pos, idx); let cur = idx, last = 0; for (const E0 of err) { const E = Math.min(E0, cap); if (E <= last) { out.push(null); continue; } last = E; /* a crease or a colour may stray, too, but by no more than that much */ let [r] = M.simplifyWithAttributes(cur, pos, 3, att, na, w.map(v => v * E / scale), null, 0, Math.min(.5, E / scale), soup ? [] : ['Permissive']);
      if (r.length < 36 && cur.length > 300) r = cur; if (r.length < cur.length * .84) { cur = r; out.push(r.slice()); } else out.push(null); }
  } catch (x) { console.warn('thin', x); } post.postMessage({ id, out }, out.filter(o => o).map(o => o!.buffer));
};
