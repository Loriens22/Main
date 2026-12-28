import * as THREE from 'three';
import { G, clamp, smooth, damp, profile } from '../../core/globals';
import { prime } from '../../core/assets';
import type { Surface } from '../../space/surface';
import { kit, merge } from './flora';
import type { Kind } from './field';
import { vespMats, meltMat } from './vespmats';
import { Flames } from './flames';
import { holds, hole, DOORS, EYE } from './vespmap';
import D from './vespcave.json';
/** THE ROOMS UNDER THE DRUM. The rock is one piece out of Blender (tools/warp/vespcave.py), cut into cells of forty metres; what stands and hangs in it, its fires, and the map of its floor and light come from the same workshop */
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), P3 = V(), S3 = V();
/** distances at which a thing gives way to its coarser grades */
const NEAR: Record<string, [number, number]> = { hearth: [16, 60], fang_a: [11, 40], fang_b: [11, 40], cairn: [9, 34], cord_a: [9, 40], cord_b: [9, 40], cord_c: [9, 40], star: [12, 46], shed: [10, 36], horn: [36, 130], lume_a: [16, 60], lume_b: [9, 36], boul_a: [7, 26], boul_b: [7, 26], round_a: [7, 26], round_b: [7, 26], col_b: [20, 80] };
/** things in their places, each drawn in the grade its distance asks for; two grades dissolve into one another */
class Placed {
  group = new THREE.Group(); private L: { k: Kind; at: Float32Array; n: number; rows: { im: THREE.InstancedMesh[]; f: THREE.InstancedBufferAttribute }[]; M: THREE.Matrix4[] }[] = []; private last = V(1e9, 0, 0); solid: THREE.BufferGeometry[] = [];
  constructor(kinds: Record<string, Kind>, puts: number[][], names: string[], base: number, private sway: Set<string>) {
    names.forEach((nm, ki) => { const k = kinds[nm]; if (!k) return; const L = puts.filter(p => p[0] === ki); if (!L.length) return; const M = L.map(p => new THREE.Matrix4().compose(V(p[1], p[2] - base, p[3]), new THREE.Quaternion(p[4], p[5], p[6], p[7]), V(p[8], p[8], p[8]))), at = new Float32Array(L.length * 4); L.forEach((p, i) => { at.set([p[1], p[2] - base, p[3], p[8]], i * 4); });
      const rows = k.g.map((ms, j) => { const f = new THREE.InstancedBufferAttribute(new Float32Array(L.length * 4), 4); f.setUsage(THREE.DynamicDrawUsage); return { f, im: ms.map(m => { const g = new THREE.BufferGeometry(); for (const a in m.geometry.attributes) g.setAttribute(a, m.geometry.attributes[a]); g.setIndex(m.geometry.index); g.setAttribute('aF', f); const im = new THREE.InstancedMesh(g, m.material, L.length); im.frustumCulled = false; im.count = 0; im.castShadow = j === 1 && !/^cord|^lume/.test(nm); im.receiveShadow = true; im.name = nm + '_' + j; this.group.add(im); return im; }) }; });
      this.L.push({ k, at, n: L.length, rows, M }); if (k.solid && !/^cord|^star|^shed/.test(nm)) M.forEach((m, i) => { if (/^round|^boul/.test(nm) && L[i][8] < .42) return; const g = k.solid!.clone(); for (const a of Object.keys(g.attributes)) if (a !== 'position') g.deleteAttribute(a); g.applyMatrix4(m); this.solid.push(g); }); });
  }
  update(c: THREE.Vector3, far: number) {
    if (this.last.distanceToSquared(c) < .25) return; this.last.copy(c); for (const e of this.L) { const [a, b] = NEAR[e.k.n] || [12, 44], cnt = [0, 0, 0]; const put = (j: number, i: number, k: number) => { const r = e.rows[j]; if (!r) return; const n = cnt[j]++; r.im[0]?.instanceMatrix.array.set(e.M[i].elements, n * 16); r.f.setXYZW(n, k, (i * .618) % 1, 0, 0); }; for (let i = 0; i < e.n; i++) { const s = e.at[i * 4 + 3], d = Math.hypot(e.at[i * 4] - c.x, e.at[i * 4 + 1] - c.y, e.at[i * 4 + 2] - c.z); if (d > far) continue; const A = a * s, B = b * s, k0 = smooth(A * 1.12, A * .88, d), k1 = smooth(B * 1.12, B * .88, d); if (k0 > 0) put(0, i, k0 >= 1 ? 1 : k0); if (k0 < 1 && k1 > 0) put(1, i, k0 > 0 ? -k0 : k1 >= 1 ? 1 : k1); if (k1 < 1) put(2, i, k1 > 0 ? -k1 : 1); }
      e.rows.forEach((r, j) => { r.f.needsUpdate = true; r.im.forEach((im, q) => { if (q) im.instanceMatrix = r.im[0].instanceMatrix; im.count = cnt[j]; im.visible = cnt[j] > 0; im.instanceMatrix.needsUpdate = true; }); }); }
    void this.sway;
  }
  dispose() { this.group.removeFromParent(); this.group.traverse(o => { const m = o as THREE.InstancedMesh; if (m.isInstancedMesh) m.dispose(); }); }
}
export class Cavern {
  group = new THREE.Group(); nx = D.grid[3]; nz = D.grid[4]; x0 = D.grid[0]; z0 = D.grid[1]; st = D.grid[2]; /** height of the floor (absolute, metres), 0: none */ h!: Uint16Array; /** decimetres to the next wall or edge */ wall!: Uint8Array; sky!: Uint8Array; fire!: Uint8Array; private lt!: Uint8Array; tex!: THREE.DataTexture; flames!: Flames; things!: Placed; melt!: THREE.Mesh; /** how deep the eye is under the roof, 0..1 */ in = 0; private cells: THREE.Object3D[] = []; /** where light comes from, for the haze and the shine: x y z strength */ src: THREE.Vector4[] = []; hearths: THREE.Vector4[] = []; lumes = D.lumes.map(p => V(p[0], p[1], p[2])); sheds = D.sheds.map(p => V(p[0], p[1], p[2]));
  constructor(private s: Surface) { }
  async load() {
    const s = this.s, mt = vespMats(s.w.layers), B = s.base; const [g, buf] = await Promise.all([prime('vespcave'), fetch('nav/vespera.bin').then(r => { if (!r.ok) throw new Error('vespera.bin ' + r.status); return new Response(r.body!.pipeThrough(new DecompressionStream('deflate'))).arrayBuffer(); })]);
    const n = this.nx * this.nz; this.h = new Uint16Array(buf, 0, n); const U = (k: number) => new Uint8Array(buf, n * (2 + k), n); this.wall = U(0); this.sky = U(1); this.fire = U(2); const a = U(3), b = U(4), c = U(5), t = this.lt = new Uint8Array(n * 4); for (let i = 0; i < n; i++) { t[i * 4] = a[i]; t[i * 4 + 1] = b[i]; t[i * 4 + 2] = c[i]; t[i * 4 + 3] = 255; }
    this.tex = new THREE.DataTexture(t, this.nx, this.nz); this.tex.magFilter = this.tex.minFilter = THREE.LinearFilter; this.tex.needsUpdate = true; G.uCavT.value = this.tex; G.uCavB.value.set(this.x0, this.z0, 1 / (this.nx * this.st), 1 / (this.nz * this.st)); G.uCavX.value.set(this.x0 + 8, this.z0 + 10, this.x0 + this.nx * this.st - 12, this.z0 + this.nz * this.st - 12);
    /* the rock */ g.updateMatrixWorld(true); const L: THREE.Mesh[] = []; g.traverse(o => { if ((o as THREE.Mesh).isMesh) L.push(o as THREE.Mesh); }); let col: THREE.Mesh | null = null; const W = this.group; W.name = 'cavern'; W.position.y = -B; for (const o of L) { const e = o.geometry; const nm = o.name || o.parent!.name; if (/^COL/.test(nm)) { col = o; continue; } if (e.attributes.color) { e.setAttribute('aBake', e.attributes.color); e.deleteAttribute('color'); } const m = new THREE.Mesh(e, nm.startsWith('melt') ? meltMat() : mt.VECAVE); m.name = nm; if (nm.startsWith('melt')) this.melt = m; else { e.computeBoundingSphere(); const q = e.boundingSphere!.center; m.castShadow = DOORS.some(d => Math.hypot(q.x - d.x, q.z - d.z) < 46) || Math.hypot(q.x - EYE.x, q.z - EYE.z) < 30; m.receiveShadow = true; this.cells.push(m); } W.add(m); } s.root.add(W);
    if (col) { const c_ = new THREE.Mesh(col.geometry); c_.position.y = -B; s.root.add(c_); s.space.addStatic([c_], 'cave'); c_.removeFromParent(); } s.space.groundOn = p => holds(p.x, p.y + B, p.z);
    /* what stands in it */ const want: Record<string, Partial<Kind>> = {}; for (const k of D.kinds) want[k] = {}; const K = await kit('verock', mt, want); this.things = new Placed(K, D.put, D.kinds, B, new Set()); s.root.add(this.things.group); if (this.things.solid.length) { const m = new THREE.Mesh(merge(this.things.solid.map(q => { if (!q.index) q.setIndex([...Array(q.attributes.position.count).keys()]); return q; }))); s.root.add(m); s.space.addStatic([m], 'cave things'); m.removeFromParent(); }
    this.hearths = D.hearths.map(p => new THREE.Vector4(p[0], p[1] - B, p[2], p[3])); this.flames = new Flames(this.hearths.map(p => new THREE.Vector4(p.x, p.y, p.z, .78 + .22 * p.w))); s.root.add(this.flames.group);
    this.src = [...this.hearths.map(p => new THREE.Vector4(p.x, p.y + .7, p.z, p.w)), ...D.melt.filter((_, i) => i % 2 === 0).map(p => new THREE.Vector4(p[0], p[1] - B + .3, p[2], .75)), ...D.crack.filter((_, i) => i % 4 === 1).map(p => new THREE.Vector4(p[0], p[1] - B - 1.5, p[2], .55))];
  }
  private i(x: number, z: number) { const a = Math.floor((x - this.x0) / this.st), b = Math.floor((z - this.z0) / this.st); return a < 0 || b < 0 || a >= this.nx || b >= this.nz ? -1 : b * this.nx + a; }
  /** height of the lowest floor there (scene), or null */
  floor(x: number, z: number): number | null { const i = this.i(x, z); return i < 0 || !this.h[i] ? null : this.h[i] / 200 - 40 - this.s.base; }
  /** metres to the next wall or step */ room(x: number, z: number) { const i = this.i(x, z); return i < 0 ? 0 : this.wall[i] / 10; }
  /** is this place (scene) under the roof */ under(p: THREE.Vector3) { const i = this.i(p.x, p.z); return i >= 0 && this.lt[i * 4 + 2] > 0 && p.y < this.lt[i * 4 + 2] / 4 - 40 - this.s.base + .4; }
  /** how much of the sky gets to a place, 0..1 */ skyAt(p: THREE.Vector3) { if (!this.under(p)) return 1; const v = this.lt[this.i(p.x, p.z) * 4] / 255; return v * v; }
  private srt: { l: THREE.Vector4; d: number; i: number }[] = [];
  update(dt: number, cam: THREE.Vector3) {
    const B = this.s.base, d = Math.hypot(Math.max(this.x0 - cam.x, 0, cam.x - this.x0 - this.nx * this.st), Math.max(this.z0 - cam.z, 0, cam.z - this.z0 - this.nz * this.st)), on = d < 320 && cam.y < 420; this.group.visible = this.things.group.visible = on; this.flames.group.visible = on && d < 60; G.uCavF.value.set(1.55, .56, .165, on ? 40 + B : 0).multiplyScalar(1); if (on) G.uCavF.value.w = 40 + B;
    const inn = this.under(cam) ? smooth(.92, .35, this.skyAt(cam)) : 0; this.in = damp(this.in, inn, 5, dt); G.uCavI.value.set(this.under(cam) ? Math.max(.02, this.in) : 0, .0085, 0, 0); G.uCavH.value.setRGB(.085, .021, .012); G.uCavK.value.setRGB(.105, .034, .0085); if (!on) return;
    /* deep inside nothing of the land outside is seen, far from it nothing of the rooms */ const cut = this.in > .97 ? 95 : 260; for (const c of this.cells) { const q = (c as THREE.Mesh).geometry.boundingSphere!; c.visible = Math.hypot(q.center.x - cam.x, q.center.z - cam.z) < cut + q.radius; } this.things.update(cam, this.in > .05 ? 130 : 70); this.flames.update(this.s.e.h);
    /* the nearest fires: the last ones fade away before others take their place */ const S = this.srt; if (!S.length) for (let i = 0; i < this.src.length; i++) S.push({ l: this.src[i], d: 0, i }); for (const e of S) e.d = Math.hypot(e.l.x - cam.x, e.l.y - cam.y, e.l.z - cam.z) / Math.sqrt(e.l.w); S.sort((a, b) => a.d - b.d); const R = Math.max(S[6]?.d ?? 99, 12), O = this.s.e.shift; for (let i = 0; i < 6; i++) { const e = S[i], q = G.uCavL.value[i]; if (!e) { q.w = 0; continue; } q.set(e.l.x - O.x, e.l.y - O.y, e.l.z - O.z, e.l.w * smooth(R, R * .72, e.d) * (e.i < this.flames.k.length ? this.flames.k[e.i] : 1)); }
    void clamp; void profile; void M4; void Q; void P3; void S3; void hole;
  }
  dispose() { G.uCavF.value.w = 0; G.uCavI.value.x = 0; this.s.space.groundOn = null; this.flames?.dispose(); this.things?.dispose(); this.group.removeFromParent(); this.tex?.dispose(); G.uCavT.value = null; (this.melt?.material as THREE.Material)?.dispose(); }
}
