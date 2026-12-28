import * as THREE from 'three';
/** Programs for the graphics card are made beside the game, never while a picture waits for them. Windows translates each one for Direct3D first: a tenth of a second apiece and more, and a new place needs dozens.
 *  Every single thing that is drawn passes here. If its program is not ready it stays out of the picture, the program is ordered, and it appears as soon as it is there. Before a curtain rises, `room` orders everything in a place at once. */
type Any = any; interface Ask { m: THREE.Material; o: Any; g: Any; s: THREE.Scene }
interface Made { ok: boolean; at: number; mp: Any }
export const programsOf = (r: THREE.WebGLRenderer, m: THREE.Material): Map<string, { isReady(): boolean; name: string }> | undefined => (r as Any).properties.get(m).programs;
const ready = (P: Map<string, { isReady(): boolean }> | undefined) => { if (P) for (const p of P.values()) if (!p.isReady()) return false; return true; };
/** true as soon as the card has finished with it. Where the browser cannot tell, it counts as finished */
export const isMade = (r: THREE.WebGLRenderer, m: THREE.Material) => ready(programsOf(r, m));
/** what of a thing goes into its program */
const kind = (g: Any, m: Any, o: Any) => { const A = g.attributes, M = g.morphAttributes; return (o.isSkinnedMesh ? 1 : 0) | (o.isInstancedMesh ? 2 : 0) | (o.instanceColor ? 4 : 0) | (o.isBatchedMesh ? 8 : 0) | (o._colorsTexture ? 16 : 0) | (m.vertexColors === true && A.color?.itemSize === 4 ? 32 : 0) | (A.tangent ? 64 : 0) | (M.position ? 128 * (1 + M.position.length) : 0) | (M.normal ? 65536 : 0) | (M.color ? 131072 : 0); };
/** the programs a thing keeps for passes of its own */
export const passes = (...O: (object | null | undefined)[]) => O.flatMap(o => o ? Object.values(o).map(v => v?.isMesh ? v.material : v).filter(v => v?.isShaderMaterial || v?.isRawShaderMaterial) as THREE.Material[] : []);
export class Warm {
  /** the browser can say when a program is done; without that they are finished one after the other, a few hundredths of a second in each picture */ readonly par: boolean; private made = new WeakMap<THREE.Material, Map<number, Made>>(); private asked: Ask[] = []; private open = new Set<Made>(); private scene: THREE.Scene | null = null; private cam: THREE.Camera = new THREE.PerspectiveCamera(); private quiet = 0; /** pictures taken */ n = 0;
  /** programs that were made in the middle of a picture after all: name, milliseconds. For the test bench */ late: string[] = []; /** things left out of a picture so far, because their program was not there yet */ out = 0;
  constructor(private r: THREE.WebGLRenderer) {
    this.par = !!r.getContext().getExtension('KHR_parallel_shader_compile'); const R = r as Any, draw = R.renderBufferDirect.bind(r), info = r.info.programs!;
    R.renderBufferDirect = (c: Any, s: Any, g: Any, m: Any, o: Any, gr: Any) => {
      if (this.scene && !this.fit(g, m, o)) { this.out++; return; }
      const a = info.length; if (this.late.length > 400) { draw(c, s, g, m, o, gr); return; } const t = performance.now(); draw(c, s, g, m, o, gr); if (info.length > a) this.late.push(`${m.name || m.type}${o.name ? ' ' + o.name : ''} ${Math.round(performance.now() - t)} ${this.scene ? 'in' : 'own'}`); };
  }
  /** things still being made */ get pending() { return this.open.size + this.asked.length; }
  /** two-sided glass is drawn back first, then front, and counts as new each time: its number says nothing */ private key(g: Any, m: Any, o: Any) { return kind(g, m, o) + (m.transparent && !m.forceSinglePass ? 0 : m.version * 262144); }
  private fit(g: Any, m: Any, o: Any) {
    let M = this.made.get(m); if (!M) this.made.set(m, M = new Map()); const k = this.key(g, m, o); const e = M.get(k); if (e) return e.ok; 
    /* it has been drawn before and was changed since: most of the time that is only another picture on it */ if (M.size) { for (const [q, v] of M) if (v.ok && q % 262144 === k % 262144) { M.delete(q); M.set(k, v); return true; } }
    const n: Made = { ok: false, at: performance.now(), mp: null }; M.set(k, n); this.open.add(n); this.asked.push({ m, o, g, s: this.scene! }); (n as Any).a = m; return false;
  }
  /** from here on this scene is being drawn */ begin(s: THREE.Scene, c: THREE.Camera) { this.scene = s; this.cam = c; }
  /** the picture is done: now order what was missing in it */
  end() { this.scene = null; this.n++; this.order(12); this.look(this.par ? 8 : 30); if (this.pending) this.quiet = 0; else this.quiet++; }
  /** takes in what is done; the first question to a new program is asked here too, `ms` of them at the most */
  private look(ms: number) { if (!this.open.size) return; const t0 = performance.now(); for (const e of this.open) { const m = (e as Any).a as THREE.Material, P = programsOf(this.r, m); if (!P) { if (t0 - e.at > 20000) { e.ok = true; this.open.delete(e); } continue; } if (!ready(P) && t0 - e.at < 60000) continue; for (const p of P.values() as Any) p.getUniforms(); e.ok = true; this.open.delete(e); if (performance.now() - t0 > ms) break; } }
  private order(ms: number) {
    if (!this.asked.length) return; const t0 = performance.now(), by = new Map<THREE.Scene, Ask[]>(); const L = this.asked; let i = 0; while (i < L.length && (i < 24 || performance.now() - t0 < ms)) { const part = L.slice(i, i + 24); i += 24; by.clear(); for (const a of part) { let q = by.get(a.s); if (!q) by.set(a.s, q = []); q.push(a); }
      for (const [s, q] of by) { const all = { traverseVisible() { }, traverse(f: (o: Any) => void) { for (const a of q) { const p = a.o.material === a.m ? a.o : Object.create(a.o, { material: { value: a.m }, geometry: { value: a.g } }); try { f(p); } catch (e) { console.warn('warm', a.m.name, e); } } } }; try { (this.r as Any).compile(all, this.cam, s); } catch (e) { console.warn('warm', e); } } }
    this.asked = L.slice(i);
  }
  /** orders everything there is in a place, seen or not, and waits until it is made. `say` hears how far it is */
  async room(s: THREE.Scene, c: THREE.Camera, say?: (k: number, n: number) => void, max = 90000) {
    const old = this.scene; this.scene = s; this.cam = c; s.traverse((o: Any) => { if (!(o.isMesh || o.isPoints || o.isLine || o.isSprite) || !o.material || !o.geometry) return; for (const m of Array.isArray(o.material) ? o.material : [o.material]) if (m && m.visible) this.fit(o.geometry, m, o); }); this.scene = old; await this.wait(say, max);
  }
  /** orders the programs of things that will come into the picture soon, and does not wait */ ahead(s: THREE.Scene, c: THREE.Camera, ...O: THREE.Object3D[]) { const old = this.scene; this.scene = s; this.cam = c; for (const r of O) r.traverse((o: Any) => { if ((o.isMesh || o.isPoints || o.isSprite) && o.material && o.geometry) for (const m of Array.isArray(o.material) ? o.material : [o.material]) if (m && m.visible) this.fit(o.geometry, m, o); }); this.scene = old; }
  /** single programs for work of its own (a mirror, clouds, a copy): made with whatever it is drawn with */
  async alone(M: THREE.Material[], geo?: THREE.BufferGeometry, max = 60000) { const s = new THREE.Scene(), g = geo || new THREE.PlaneGeometry(2, 2); for (const m of M) s.add(new THREE.Mesh(g, m)); (this.r as Any).compile(s, new THREE.Camera()); const t0 = performance.now(); while (!M.every(m => isMade(this.r, m)) && performance.now() - t0 < max) await new Promise(r => setTimeout(r, 12)); for (const m of M) { for (const p of (programsOf(this.r, m)?.values() || []) as Any) p.getUniforms(); if (!this.par) await new Promise(r => setTimeout(r, 0)); } }
  private async wait(say?: (k: number, n: number) => void, max = 90000) { const t0 = performance.now(), n = this.pending; while (this.pending && performance.now() - t0 < max) { this.order(14); this.look(40); say?.(n - this.pending, n); await new Promise(r => setTimeout(r, 12)); } }
  /** until a few pictures in a row have lacked nothing. Call it while the picture is running behind the curtain */
  async calm(say?: (k: number, n: number) => void, max = 60000) { this.quiet = 0; const t0 = performance.now(), n0 = this.n; let top = 1; while (performance.now() - t0 < max && (this.quiet < 2 || this.n < n0 + 3)) { top = Math.max(top, this.pending); say?.(top - this.pending, top); await new Promise(r => setTimeout(r, 16)); if (this.n === n0 && performance.now() - t0 > 1500) return; } }
}
