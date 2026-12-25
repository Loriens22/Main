import * as THREE from 'three';
import type { Flora } from '../flora';
import { coat, wardrobe, type Cloth } from './wear';
import { shape } from './made';
import { plan } from './breed';
import type { Kind } from './kind';
/** Beds: what is rooted in the Census, planted by the hundred. The ground asks for "y4_2" (region 4, second sort); which species that is, is settled here, and it is painted when the first of them comes into sight */
const SORT = ['tubes', 'anem', 'pen', 'sponge', 'feather', 'star', 'urchin', 'scallop', 'fung', 'frond', 'spar'];
export const SORTS = 10;
export class Beds {
  private by = new Map<string, Kind | null>(); private busy = false; private queue: string[] = []; private at = new Map<string, { t: number; cloth: Cloth }>(); max: number;
  constructor(public F: Flora, public kinds: Kind[], q: string, /** regions with daylight in them */ public day: number[] = [0, 1, 2, 17, 18]) { this.max = q === 'performance' ? 8 : q === 'medium' ? 14 : 22; F.want = k => { const a = this.at.get(k); if (a) a.t = performance.now(); else if (!this.queue.includes(k)) this.queue.push(k); }; }
  /** the sorts of one region: a bit of everything before two of the same */
  kind(key: string): Kind | null { let k = this.by.get(key); if (k !== undefined) return k; const [z, n] = key.slice(1).split('_').map(Number); const L = SORT.map(p => this.kinds.filter(q => q.plan === p && q.homes.includes(z) && q.size[1] < 6)); const out: Kind[] = []; for (let r = 0; r < 6; r++) for (const l of L) if (l[r]) out.push(l[r]); for (let i = 0; i < SORTS; i++) this.by.set(`y${z}_${i}`, out.length ? out[i % out.length] : null); k = this.by.get(key) ?? null; return k; }
  /** plants one sort at a time */
  update() { if (this.busy || !this.queue.length || !this.F.ok) return; const key = this.queue.shift()!; if (this.F.has(key)) return; const k = this.kind(key); if (!k) { this.at.set(key, { t: 1e15, cloth: null as any }); return; } this.busy = true; void this.sow(key, k).catch(e => console.warn('bed', key, e)).finally(() => this.busy = false); }
  private async sow(key: string, k: Kind) {
    const b = await shape(k), P = await plan(k.plan); b.near.userData.used = (b.near.userData.used || 0) + 1; const t = wardrobe.get(k.id, b, k.coat, 512); /* where there is daylight nothing that is planted shines */ const day = this.day.includes(+key.slice(1).split('_')[0]); const m = coat(t, { ...k.fell, glow: (k.fell.glow ?? 4) * (day ? .14 : .6), tint: [1.35, 1.35, 1.35] }, 0, null) as THREE.MeshStandardMaterial; void P; const span = b.box.getSize(new THREE.Vector3()), big = Math.max(span.x, span.y, span.z), h = Math.max(.1, b.box.max.y - Math.min(0, b.box.min.y)), sink = -b.box.min.y * .88; /* what stands higher than a man is looked at from close by: the nearest few are the whole thing */ const tall = Math.min(6, (k.size[0] * .62 + k.size[1] * .38) * 1.15) > 1.9 && this.F.cap > 400; const near = new THREE.Mesh(tall ? b.near : b.far, m), far = new THREE.Mesh(b.min, m); near.updateMatrixWorld(); far.updateMatrixWorld();
    const soft = ({ pen: .32, feather: .22, anem: .10, tubes: .07, frond: .16, fung: .03 } as Record<string, number>)[k.plan] || .015, shy = ['tubes', 'anem', 'feather'].includes(k.plan) ? 2 : k.plan === 'pen' ? 1 : 0; const q = this.F.cap / 760; this.F.plant(key, { sway: soft, shy, size: Math.min(6, (k.size[0] * .62 + k.size[1] * .38) * 1.15) / big, far: 1 }, near, far, m, h, false, tall ? Math.max(2, Math.round(Math.min(9, 110000 / ((b.near.index?.count || 60000) / 3)) * q)) : Math.max(4, Math.round(14 * q)), Math.max(24, Math.round(Math.min(170, 300000 / ((b.min.index?.count || 3000) / 3)) * q)), sink); this.at.set(key, { t: performance.now(), cloth: t });
    if (this.at.size > this.max) { const L = [...this.at].filter(([q2]) => q2 !== key).sort((a, c) => a[1].t - c[1].t); for (const [o, v] of L) { if (v.t > performance.now() - 20000) break; if (v.cloth) { this.F.uproot(o); wardrobe.free(v.cloth); } this.at.delete(o); if (this.at.size <= this.max) break; } }
  }
}
