import * as THREE from 'three';
import { glb, deeds, cool } from './assets';
/** The attic. Whoever is eighty light-years from home carries the farm, the base, the ring ship and the yard along in memory for nothing. Their shapes are put away while the traveller is under another sun, and fetched again (from the browser's own store) on the way home, before anything of them can be seen */
const data = (a: any) => a.isInterleavedBufferAttribute ? a.data : a;
export class Attic {
  /** what is put away: model, and the shapes of it by their number in the file */ private away = new Map<string, Set<number>>(); private roots: THREE.Object3D[] = []; private busy: Promise<void> | null = null; bytes = 0;
  get empty() { return !this.away.size; }
  /** `roots`: places that cannot be seen now. What they share with the rest of the `world` stays */
  put(roots: THREE.Object3D[], world: THREE.Object3D[]) {
    if (!this.empty || this.busy) return 0; const R = new Set(roots.filter(r => !shown(r))); if (!R.size) return 0; const here = new Set<THREE.BufferGeometry>(), gone = new Set<THREE.BufferGeometry>(), mh = new Set<THREE.Material>(), mg = new Set<THREE.Material>();
    const walk = (o: THREE.Object3D, inn: boolean, fix: boolean) => { inn ||= R.has(o); fix ||= /^COL|^person/.test(o.name); const m = o as THREE.Mesh; if (m.geometry) { const own = inn && !fix && m.isMesh && !(m as any).isSkinnedMesh && !Object.keys(m.geometry.morphAttributes).length; (own ? gone : here).add(m.geometry); for (const x of Array.isArray(m.material) ? m.material : [m.material]) (inn ? mg : mh).add(x); } for (const c of o.children) walk(c, inn, fix); }; for (const w of world) walk(w, false, false);
    let n = 0; for (const [name, L] of deeds) { const S = new Set<number>(); L.forEach((d, i) => { if (!gone.has(d.g) || here.has(d.g)) return; S.add(i); d.g.dispose(); for (const [, a] of d.a) { const q = data(a); if (q.array) { n += q.array.byteLength; q.array = new q.array.constructor(0); } } }); if (S.size) this.away.set(name, S); }
    /* and the pictures only they are painted with */ cool(mg, mh); this.roots = [...R]; this.bytes = n; return n;
  }
  /** everything back in its place. Safe to call at any time, and twice */
  open(): Promise<void> { if (this.empty) return Promise.resolve(); return this.busy ||= this.back().finally(() => { this.busy = null; }); }
  private async back() {
    for (const [name, S] of [...this.away]) { let g: any = null; for (let i = 0; !g; i++) try { g = await glb(name); } catch (e) { if (i > 5) console.error('not in the attic', name, e); await new Promise(r => setTimeout(r, Math.min(8000, 400 * 2 ** i))); } const F: THREE.BufferGeometry[] = []; g.scene.traverse((o: any) => { if (o.isMesh) F.push(o.geometry); }); const L = deeds.get(name)!; for (const i of S) { const d = L[i], f = F[i]; if (!f) continue; for (const [k, a] of d.a) { const b = k === 'index' ? f.index : f.attributes[k]; if (b) { const q = data(a); q.array = data(b).array; q.needsUpdate = true; } } } this.away.delete(name); await new Promise(r => setTimeout(r, 0)); }
    this.roots = []; this.bytes = 0;
  }
}
const shown = (o: THREE.Object3D | null) => { while (o) { if (!o.visible) return false; o = o.parent; } return true; };
export const attic = new Attic();
