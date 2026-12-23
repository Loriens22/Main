// Collision made from what is drawn. For every node of a model: split into connected pieces, drop what is too small to bump into
// or already inside a hand-placed collision box, simplify the rest to about 1.5 cm, and store it as one hidden mesh.
//   still things   -> COL_x_NODE            (perennial: COL_wheel_x_NODE / COL_node_x_NODE, yard pieces: COL_NODE_x)
//   moving things  -> COLM_NODE, a child of the node, so it travels with it
import { MeshoptSimplifier } from 'meshoptimizer';
await MeshoptSimplifier.ready;
const SKIP = /^(DECAL|CARD|corn|drygrass|soil|EMIT_fff6e0|GLASS_water)/;
const mul = (m, p) => [m[0] * p[0] + m[4] * p[1] + m[8] * p[2] + m[12], m[1] * p[0] + m[5] * p[1] + m[9] * p[2] + m[13], m[2] * p[0] + m[6] * p[1] + m[10] * p[2] + m[14]];
/** oriented boxes of the hand-made collision mesh: every group of 8 joined corners */
function boxes(doc) {
  const B = []; for (const n of doc.getRoot().listNodes()) { if (!/^COL/.test(n.getName()) || !n.getMesh() || /_x(_|$)|^COLM/.test(n.getName())) continue; const W = n.getWorldMatrix(); for (const p of n.getMesh().listPrimitives()) for (const q of pieces([p], W)) { if (q.v.length > 30) continue; const c = q.v.reduce((a, v) => a.map((x, i) => x + v[i] / q.v.length), [0, 0, 0]); const N = []; for (let t = 0; t < q.t.length; t += 3) { const [a, b, d] = [q.v[q.t[t]], q.v[q.t[t + 1]], q.v[q.t[t + 2]]], u = b.map((x, i) => x - a[i]), w = d.map((x, i) => x - a[i]); const k = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]], l = Math.hypot(...k); if (l < 1e-8) continue; const nn = k.map(x => x / l); if (!N.some(o => Math.abs(o.n[0] * nn[0] + o.n[1] * nn[1] + o.n[2] * nn[2]) > .999)) N.push({ n: nn }); } if (N.length !== 3) continue; for (const o of N) { const d = q.v.map(v => (v[0] - c[0]) * o.n[0] + (v[1] - c[1]) * o.n[1] + (v[2] - c[2]) * o.n[2]); o.h = Math.max(...d.map(Math.abs)); } B.push({ c, N }); } }
  return B;
}
const inside = (b, v, e) => b.N.every(o => Math.abs((v[0] - b.c[0]) * o.n[0] + (v[1] - b.c[1]) * o.n[1] + (v[2] - b.c[2]) * o.n[2]) < o.h + e);
/** joins corners closer than 1 mm and returns the separate pieces */
function pieces(prims, W) {
  const key = new Map(), V = [], T = []; for (const p of prims) { const P = p.getAttribute('POSITION'), I = p.getIndices(), e = [0, 0, 0], id = new Int32Array(P.getCount()); for (let i = 0; i < id.length; i++) { P.getElement(i, e); const v = W ? mul(W, e) : e.slice(), k = v.map(x => Math.round(x * 1000)).join(); let j = key.get(k); if (j === undefined) { j = V.length; V.push(v); key.set(k, j); } id[i] = j; } const n = I ? I.getCount() : P.getCount(); for (let t = 0; t < n; t += 3) { const a = id[I ? I.getScalar(t) : t], b = id[I ? I.getScalar(t + 1) : t + 1], c = id[I ? I.getScalar(t + 2) : t + 2]; if (a !== b && b !== c && a !== c) T.push(a, b, c); } }
  const f = Int32Array.from(V.keys()), find = i => { while (f[i] !== i) i = f[i] = f[f[i]]; return i; }; for (let t = 0; t < T.length; t += 3) { f[find(T[t])] = find(T[t + 1]); f[find(T[t + 1])] = find(T[t + 2]); }
  const G = new Map(); for (let t = 0; t < T.length; t += 3) { const r = find(T[t]); let g = G.get(r); if (!g) G.set(r, g = { m: new Map(), v: [], t: [] }); for (let k = 0; k < 3; k++) { const i = T[t + k]; let j = g.m.get(i); if (j === undefined) { j = g.v.length; g.v.push(V[i]); g.m.set(i, j); } g.t.push(j); } } return [...G.values()];
}
const span = v => { const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (const p of v) for (let i = 0; i < 3; i++) { lo[i] = Math.min(lo[i], p[i]); hi[i] = Math.max(hi[i], p[i]); } return { lo, hi, d: hi.map((x, i) => x - lo[i]) }; };
export function solidify(doc, name, o = {}) {
  const B = boxes(doc), root = doc.getRoot(), buf = root.listBuffers()[0], scene = root.listScenes()[0]; let nIn = 0, nOut = 0, made = 0; const E = o.error || .015;
  for (const n of [...root.listNodes()]) {
    const nm = n.getName(); if (!n.getMesh() || /^(COL|P_|S_)/.test(nm) || n.getSkin() || o.skip?.test(nm)) continue; const move = /^A_/.test(nm) || !!o.move?.test(nm), coarse = /^X/.test(nm) ? 4 : 1, pr = n.getMesh().listPrimitives().filter(p => !SKIP.test(p.getMaterial()?.getName() || '')); if (!pr.length) continue; const W = n.getWorldMatrix(); const pos = [], idx = [];
    for (const g of pieces(pr, null)) {
      const s = span(g.v), d = [...s.d].sort((a, b) => a - b); nIn += g.t.length / 3; if (d[2] < .14 * coarse || d[1] < .03 || d[2] * d[1] < .006) continue; if (!move && !o.all) { const w = g.v.map(v => mul(W, v)); if (B.some(b => w.every(v => inside(b, v, .025)))) continue; }
      let t = new Uint32Array(g.t); if (t.length > 36) { const P = new Float32Array(g.v.flat()); const [q] = MeshoptSimplifier.simplify(t, P, 3, 12, Math.min(E * coarse, d[2] * .06), ['ErrorAbsolute', 'Prune']); if (q.length >= 12) t = q; } const base = pos.length / 3, used = new Map(); for (const i of t) { let j = used.get(i); if (j === undefined) { j = base + used.size; used.set(i, j); pos.push(...g.v[i]); } idx.push(j); }
    }
    if (!idx.length) continue; nOut += idx.length / 3; made++; const A = doc.createAccessor().setType('VEC3').setArray(new Float32Array(pos)).setBuffer(buf), I = doc.createAccessor().setType('SCALAR').setArray(pos.length / 3 > 65535 ? new Uint32Array(idx) : new Uint16Array(idx)).setBuffer(buf); const label = move ? 'COLM_' + nm : name === 'perennial' ? (/^(XN|XS|R_node|F_node|GLASS_\w+_cup)$/.test(nm) ? 'COL_node_x_' : 'COL_wheel_x_') + nm : o.each ? `COL_${nm}_x` : 'COL_x_' + nm;
    const m = doc.createMesh(label).addPrimitive(doc.createPrimitive().setAttribute('POSITION', A).setIndices(I)), q = doc.createNode(label).setMesh(m); if (move) n.addChild(q); else { if (!o.each) q.setMatrix(W); scene.addChild(q); }
  }
  return `solid ${made} nodes, ${nIn} -> ${nOut} triangles`;
}
