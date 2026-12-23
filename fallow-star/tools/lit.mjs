// node tools/lit.mjs NAME...: repairs light baked at mesh corners, in raw/*.glb, before packing.
// A corner sample taken exactly on a seam can start inside its neighbour and come back dark. Corners that share a point and a surface are
// brought together (keeping the brighter half), lone dark points take their neighbours' value, and the result is eased along short edges
import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions'; import path from 'node:path';
const root = path.resolve(import.meta.dirname, '..'), io = new NodeIO().registerExtensions(ALL_EXTENSIONS);
for (const name of process.argv.slice(2)) {
  const f = `${root}/raw/${name}.glb`, d = await io.read(f); let nm = 0, before = 0, after = 0, seen = new Set(); if (d.getRoot().getExtras().lit) { console.log(name, 'already repaired'); continue; }
  for (const mesh of d.getRoot().listMeshes()) {
    // one surface is split into primitives by material, so every primitive is treated on its own
    for (const p of mesh.listPrimitives()) {
      const cs = p.listSemantics().filter(s => s.startsWith('COLOR')); if (!cs.length || !p.getIndices()) continue; const P = p.getAttribute('POSITION').getArray(), N = p.getAttribute('NORMAL').getArray(), ix = p.getIndices().getArray(), n = P.length / 3, id = new Int32Array(n), by = new Map(), C = [];
      for (let i = 0; i < n; i++) { const k = `${Math.round(P[i * 3] * 5e3)},${Math.round(P[i * 3 + 1] * 5e3)},${Math.round(P[i * 3 + 2] * 5e3)}`; let L = by.get(k); if (!L) by.set(k, L = []); const a = N[i * 3], b = N[i * 3 + 1], c = N[i * 3 + 2]; let g = L.find(q => C[q].n[0] * a + C[q].n[1] * b + C[q].n[2] * c > .72); if (g === undefined) { g = C.length; C.push({ n: [a, b, c], v: [], p: [P[i * 3], P[i * 3 + 1], P[i * 3 + 2]], e: new Map() }); L.push(g); } C[g].v.push(i); id[i] = g; }
      for (let t = 0; t < ix.length; t += 3) for (let e = 0; e < 3; e++) { const a = id[ix[t + e]], b = id[ix[t + (e + 1) % 3]]; if (a === b || C[a].e.has(b)) continue; const w = Math.exp(-Math.hypot(C[a].p[0] - C[b].p[0], C[a].p[1] - C[b].p[1], C[a].p[2] - C[b].p[2]) / .11); C[a].e.set(b, w); C[b].e.set(a, w); }
      for (const s of cs) {
        const at = p.getAttribute(s); if (seen.has(at)) continue; seen.add(at); const src = at.getArray(), z = at.getElementSize(), one = src instanceof Uint8Array ? 255 : src instanceof Uint16Array ? 65535 : 1; const lum = i => src[i * z] * .3 + src[i * z + 1] * .6 + src[i * z + 2] * .1;
        let V = C.map(c => { const L = c.v.slice().sort((a, b) => lum(b) - lum(a)), m = Math.max(1, Math.ceil(L.length / 2)), o = [0, 0, 0]; for (let i = 0; i < m; i++) for (let k = 0; k < 3; k++) o[k] += src[L[i] * z + k] / m; return o; }); const Y = o => o[0] * .3 + o[1] * .6 + o[2] * .1;
        for (let it = 0; it < 3; it++) V = V.map((o, i) => { let W = 0; const q = [0, 0, 0], l = []; for (const [j, w] of C[i].e) { W += w; for (let k = 0; k < 3; k++) q[k] += V[j][k] * w; if (w > .2) l.push(Y(V[j])); } if (W < .05) return o; for (let k = 0; k < 3; k++) q[k] /= W; l.sort((a, b) => a - b); const lone = l.length > 2 && Y(o) < l[l.length >> 1] * .72, m = lone ? .9 : .5 * Math.min(1, W / 1.5); return o.map((x, k) => x + (q[k] - x) * m); });
        const out = new src.constructor(src); for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) { before += src[i * z + k] / one; out[i * z + k] = one > 1 ? Math.round(V[id[i]][k]) : V[id[i]][k]; after += out[i * z + k] / one; } at.setArray(out); nm++;
      }
    }
  }
  d.getRoot().setExtras({ ...d.getRoot().getExtras(), lit: 1 }); await io.write(f, d); console.log(name, nm, 'light sets, mean', (after / before).toFixed(3));
}
