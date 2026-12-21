// Final asset packing: attribute-aware simplification, quantisation, meshopt compression, KTX2 textures.
// node pack_final.mjs KIND in.glb out.glb [tier]     KIND: level | veh | char | far | shadow | cr | kit
import { createRequire } from 'module'; import fs from 'fs'; import os from 'os'; import path from 'path'; import { execFileSync } from 'child_process';
const NM = process.env.NM; const req = createRequire(NM + '/x.js'); const imp = async n => import(req.resolve(n));
const { NodeIO, Accessor } = await imp('@gltf-transform/core'); const { ALL_EXTENSIONS, KHRTextureBasisu } = await imp('@gltf-transform/extensions'); const F = await imp('@gltf-transform/functions'); const { MeshoptEncoder, MeshoptDecoder, MeshoptSimplifier: S } = await imp('meshoptimizer'); const sharp = (await imp('sharp')).default;
await MeshoptEncoder.ready; await MeshoptDecoder.ready; await S.ready; S.useExperimentalFeatures = true;
const [kind, src, dst, tier = 'hi'] = process.argv.slice(2); const lo = tier === 'lo';
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder }); io.setLogger({ debug() {}, info() {}, warn() {}, error: console.error });
const doc = await io.read(src), root = doc.getRoot(); if (kind !== 'level') await doc.transform(F.weld()); let t0 = 0, t1 = 0;
const float = (acc, n) => { const c = acc.getCount(), o = new Float32Array(c * n), e = []; for (let i = 0; i < c; i++) { acc.getElement(i, e); for (let k = 0; k < n; k++) o[i * n + k] = e[k]; } return o; };
function simplify(p, ratio, err, { weights = {}, min = 40, flags = [] } = {}) {
  const pos = p.getAttribute('POSITION'), idx = p.getIndices(); if (!idx) return; const I = new Uint32Array(idx.getArray()), n = I.length / 3; t0 += n; if (n <= min) { t1 += n; return; }
  const P = float(pos, 3), at = [], w = []; for (const [k, dim, ww] of [['NORMAL', 3, weights.n ?? .35], ['COLOR_0', 2, weights.c ?? .25], ['TEXCOORD_0', 2, weights.uv ?? 0]]) { const a = p.getAttribute(k); if (a && ww) { at.push([float(a, a.getElementSize()), a.getElementSize(), dim]); for (let i = 0; i < dim; i++) w.push(ww); } }
  const st = w.length, c = pos.getCount(), A = new Float32Array(c * st); for (let i = 0; i < c; i++) { let o = i * st; for (const [d, sz, dim] of at) for (let k = 0; k < dim; k++) A[o++] = d[i * sz + k]; }
  const [out] = st ? S.simplifyWithAttributes(I, P, 3, A, st, w, null, Math.max(3, Math.floor(n * ratio) * 3), err, ['ErrorAbsolute', ...flags]) : S.simplify(I, P, 3, Math.max(3, Math.floor(n * ratio) * 3), err, ['ErrorAbsolute', ...flags]);
  t1 += out.length / 3; if (!out.length) { p.dispose(); return; } p.setIndices(doc.createAccessor().setType('SCALAR').setArray(new Uint32Array(out)).setBuffer(root.listBuffers()[0])); idx.listParents().length <= 1 && idx.dispose();
}
// loose leaf cards: keep every k-th connected card and grow it
function thinCards(p, keep, grow) {
  const I = p.getIndices().getArray(), pos = p.getAttribute('POSITION'), c = pos.getCount(), par = new Int32Array(c).map((_, i) => i), f = i => { while (par[i] !== i) i = par[i] = par[par[i]]; return i; }; for (let i = 0; i < I.length; i += 3) { par[f(I[i + 1])] = f(I[i]); par[f(I[i + 2])] = f(I[i]); }
  const id = new Map(), cen = [], e = []; for (let i = 0; i < c; i++) { const r = f(i); let k = id.get(r); if (k === undefined) { k = cen.length; id.set(r, k); cen.push([0, 0, 0, 0]); } pos.getElement(i, e); const q = cen[k]; q[0] += e[0]; q[1] += e[1]; q[2] += e[2]; q[3]++; }
  const ok = k => ((k * 0.6180339887) % 1) < keep, P = pos.getArray().slice(); for (let i = 0; i < c; i++) { const k = id.get(f(i)), q = cen[k]; if (!ok(k)) continue; for (let a = 0; a < 3; a++) { const m = q[a] / q[3]; P[i * 3 + a] = m + (P[i * 3 + a] - m) * grow; } } pos.setArray(P); const o = []; for (let i = 0; i < I.length; i += 3) if (ok(id.get(f(I[i])))) o.push(I[i], I[i + 1], I[i + 2]); t0 += I.length / 3; t1 += o.length / 3; p.setIndices(doc.createAccessor().setType('SCALAR').setArray(new Uint32Array(o)).setBuffer(root.listBuffers()[0]));
}
const prims = () => root.listMeshes().flatMap(m => m.listPrimitives().map(p => [p, m])), mat = p => p.getMaterial()?.getName() || '';
const uvround = q => { for (const [p] of prims()) { const a = p.getAttribute('TEXCOORD_0'); if (a && a.getComponentType() === 5126) { const d = a.getArray().slice(); for (let i = 0; i < d.length; i++) d[i] = Math.round(d[i] * q) / q; a.setArray(d); } } };
if (kind === 'level') {
  for (const [p] of prims()) { const n = mat(p); const nodeNames = p.listParents().flatMap(x => x.listParents?.() || []).map(x => x.getName?.()); if (/^LEAF/.test(n)) { lo ? thinCards(p, .42, 1.5) : thinCards(p, .85, 1.08); continue; } if (/^SIGN|^CURTAIN/.test(n)) { t0 += 1; continue; } const B = lo ? [.22, .022] : [.50, .0045]; simplify(p, B[0], n === 'GROUND' || n === 'SNOW' ? B[1] * 1.5 : B[1], { weights: { n: lo ? .012 : .010, c: lo ? .05 : .04, uv: /WORLD|GROUND/.test(n) ? (lo ? .02 : .015) : 0 }, flags: lo ? ['Prune'] : [] }); }
} else if (kind === 'kit') { for (const [p] of prims()) { const n = mat(p); if (/^LEAF/.test(n)) { thinCards(p, lo ? .4 : .7, lo ? 1.6 : 1.2); continue; } if (/^SIGN/.test(n)) continue; simplify(p, lo ? .4 : .7, lo ? .01 : .002, { weights: { n: .005, c: .03, uv: .01 } }); }
} else if (kind === 'veh') { for (const [p] of prims()) simplify(p, lo ? .18 : .5, lo ? .014 : .0022, { weights: { n: lo ? .010 : .008, uv: .004 }, flags: lo ? ['Prune'] : [] });
} else if (kind === 'title') { for (const [p] of prims()) simplify(p, lo ? .06 : .12, .004, { weights: { n: .004 } });
} else if (kind === 'cr') { for (const [p] of prims()) simplify(p, mat(p) === 'CEYE' ? .6 : lo ? .10 : .30, lo ? .02 : .006, { weights: { n: .02, c: .03 } });
} else if (kind === 'char' || kind === 'far') {
  const far = kind === 'far', H = { HAIR: 1 };
  for (const [p, m] of prims()) { const n = mat(p); if (far && /NAILS|TEETH|TONGUE|LASHES|BROWS/.test(n)) { p.dispose(); continue; } if (/HAIR/.test(n)) { thinCards(p, far ? .22 : lo ? .5 : .75, far ? 1.5 : lo ? 1.15 : 1.05); simplify(p, far ? .3 : .6, far ? .012 : .0035, { weights: { n: .002, uv: .010 } }); if (process.env.V) console.log(n, Math.round(t1)); continue; } if (p.listTargets().length && far) for (const t of p.listTargets()) { p.removeTarget(t); }
    const k = far ? .10 : n === 'SKIN' ? (lo ? .55 : .85) : n === 'TEETH' ? .15 : lo ? .32 : .50; const hd = n === 'SKIN' ? .5 : 1; const a0 = t1; simplify(p, k, (far ? .014 : lo ? .0055 : .0028) * hd, { weights: { n: far ? .002 : .003, uv: .008, c: .004 } }); if (process.env.V) console.log(n, Math.round(t1 - a0)); }
  if (far) for (const m of root.listMeshes()) { m.setWeights([]); m.setExtras({}); }
} else if (kind === 'shadow') {   // one skinned blob that only casts
  const Q = [], keep = /SKIN|HANDS|CLOTH|MHHAIR|HAIR/; const buf = root.listBuffers()[0]; const P = [], J = [], W = [], I = []; let off = 0, skin = null, any = null;
  for (const nd of root.listNodes()) { const m = nd.getMesh(); if (!m) continue; skin ||= nd.getSkin(); any ||= nd; for (const p of m.listPrimitives()) { if (!keep.test(mat(p))) continue; if (/^HAIR/.test(mat(p))) thinCards(p, .3, 1.5); const a = float(p.getAttribute('POSITION'), 3), j = p.getAttribute('JOINTS_0').getArray(), w = float(p.getAttribute('WEIGHTS_0'), 4); for (const x of a) P.push(x); for (const x of j) J.push(x); for (const x of w) W.push(x); for (const i of p.getIndices().getArray()) I.push(i + off); off += a.length / 3; } }
  const V = new Float32Array(P); t0 = I.length / 3; const rm = S.simplifySloppy ? null : null; let [o] = S.simplify(new Uint32Array(I), V, 3, 7000 * 3, .02, ['ErrorAbsolute', 'Permissive'].filter(x => x !== 'Permissive')); if (o.length > 9000 * 3) [o] = S.simplifySloppy(new Uint32Array(I), V, 3, null, 8000 * 3, .05); t1 = o.length / 3;
  const pr = doc.createPrimitive().setIndices(doc.createAccessor().setType('SCALAR').setArray(new Uint32Array(o)).setBuffer(buf)).setAttribute('POSITION', doc.createAccessor().setType('VEC3').setArray(V).setBuffer(buf)).setAttribute('JOINTS_0', doc.createAccessor().setType('VEC4').setArray(new Uint8Array(J)).setBuffer(buf)).setAttribute('WEIGHTS_0', doc.createAccessor().setType('VEC4').setArray(new Float32Array(W)).setBuffer(buf)).setMaterial(doc.createMaterial('SHADOW'));
  for (const nd of root.listNodes()) if (nd.getMesh() && nd !== any) { nd.setSkin(null); nd.dispose(); } for (const m of root.listMeshes()) m.dispose(); for (const m of root.listMaterials()) if (m.getName() !== 'SHADOW') m.dispose(); for (const t of root.listTextures()) t.dispose(); any.setMesh(doc.createMesh('shadow').addPrimitive(pr)).setName('m_shadow');
}
for (const m of root.listMeshes()) if (!m.listPrimitives().length) { for (const n of root.listNodes()) if (n.getMesh() === m) n.setMesh(null); m.dispose(); }
uvround(kind === 'level' || kind === 'kit' ? 1024 : 4096);
await doc.transform(F.dedup({ propertyTypes: ['Accessor', 'Mesh', 'Texture'].filter(x => kind !== 'level' || x !== 'Mesh') }), F.prune({ keepAttributes: true, keepLeaves: true, keepExtras: true }));
for (const [p] of prims()) F.compactPrimitive(p);
if ((kind === 'char' || kind === 'far' || kind === 'veh') && root.listTextures().length) {   // textures -> KTX2
  const KTX = process.env.KTX, tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ktx-')); doc.createExtension(KHRTextureBasisu).setRequired(true);
  for (const [i, t] of root.listTextures().entries()) {
    const img = sharp(Buffer.from(t.getImage())), md = await img.metadata(); const slots = F.listTextureSlots(t).join(), col = /baseColor|emissive|sheenColor/.test(slots), nrm = /normal/.test(slots), alpha = md.hasAlpha && col; let cap = far_() ? 256 : lo ? 512 : 1024; let s = Math.min(cap, 2 ** Math.round(Math.log2(Math.max(md.width, md.height)))), h = Math.max(4, Math.min(s, 2 ** Math.round(Math.log2(s * md.height / md.width))));
    const png = path.join(tmp, i + '.png'), out = path.join(tmp, i + '.ktx2'); let q = img.resize(s, h, { fit: 'fill' }); q = alpha ? q.ensureAlpha() : q.removeAlpha().toColourspace('srgb'); await q.png().toFile(png);
    execFileSync(KTX, ['create', '--encode', 'basis-lz', '--clevel', '2', '--qlevel', nrm ? '210' : '190', '--generate-mipmap', '--format', alpha ? 'R8G8B8A8_SRGB' : col ? 'R8G8B8_SRGB' : 'R8G8B8_UNORM', '--assign-tf', col ? 'srgb' : 'linear', png, out], { stdio: 'pipe' }); t.setImage(new Uint8Array(fs.readFileSync(out))).setMimeType('image/ktx2');
  } fs.rmSync(tmp, { recursive: true });
}
function far_() { return kind === 'far'; }
await doc.transform(F.quantize({ pattern: /^(POSITION|NORMAL|WEIGHTS_0|COLOR_0)$/, patternTargets: /^(POSITION|NORMAL)$/, quantizePosition: kind === 'level' || kind === 'char' || kind === 'far' || kind === 'shadow' ? 16 : 14, quantizeNormal: 8, quantizeColor: 8, quantizeWeight: 8, quantizationVolume: kind === 'char' || kind === 'far' || kind === 'shadow' ? 'scene' : 'mesh' }), F.meshopt({ encoder: MeshoptEncoder, level: 'high', pattern: /^$/, patternTargets: /^$/ }));
await io.write(dst, doc); console.log(path.basename(dst), 'tris', Math.round(t0), '->', Math.round(t1), (fs.statSync(dst).size / 1e6).toFixed(2) + ' MB');
