import * as THREE from 'three';
import type { Realm } from './field';
import type { Animal } from './minds';
/** Whoever stands on the other side of a wall need not be drawn. A few of its joints are looked for, from the eye and from the craft; when rock has been in the way of every one of them it is left out, and the first of them that comes clear brings it back at once. There are only so many glances to a picture, and everybody has a turn */
interface Look { j: THREE.Object3D[]; /** which joint is next */ i: number; /** how many in a row were hidden */ miss: number; hid: boolean; was: boolean; t: number; }
const p = new THREE.Vector3(), seen = new WeakMap<Animal, Look>(), GLANCES = 20;
export class Unseen {
  private f = 0; private c = 0; hidden = 0;
  /** before they move: as they would be if nothing were left out */
  back(live: Animal[]) { for (const a of live) { const l = seen.get(a); if (l?.hid) a.b.root.visible = l.was; } }
  /** goes home, and its body to somebody else, who will want to be seen */ free(a: Animal) { const l = seen.get(a); if (l?.hid) a.b.root.visible = l.was; seen.delete(a); }
  after(live: Animal[], R: Realm, eye: THREE.Vector3, craft: THREE.Vector3) {
    this.f++; this.hidden = 0; const N = live.length, from = [eye, craft].filter(q => R.d(q.x, q.y, q.z) > .15); let left = GLANCES;
    for (let n = 0; n < N; n++) {
      const a = live[(this.c + n) % N]; let l = seen.get(a); if (!l) seen.set(a, l = this.meet(a)); const r = Math.max(1.5, a.r * 1.2);
      if (!from.length || a.dist < 14 + r * 2) { l.hid = false; l.miss = 0; continue; } if (left <= 0 || !l.hid && !l.miss && this.f - l.t < 14) continue;
      l.t = this.f; const all = l.j.length * from.length; for (let k = l.hid || l.miss ? 4 : 1; k > 0 && left > 0; k--) { left--; if (this.clear(l.j[l.i % l.j.length], from[Math.floor(l.i / l.j.length) % from.length], r, l.i & 1, R)) { l.hid = false; l.miss = 0; break; } l.i = (l.i + 1) % all; if (++l.miss >= all) { l.hid = true; l.miss = all; } } if (left <= 0) this.c = (this.c + n) % N;
    }
    for (const a of live) { const l = seen.get(a)!; if (l?.hid) { l.was = a.b.root.visible; a.b.root.visible = false; this.hidden++; } }
  }
  private meet(a: Animal): Look { const B: THREE.Object3D[] = []; a.b.root.traverse(o => { if ((o as THREE.Bone).isBone) B.push(o); }); const k = Math.max(1, Math.floor(B.length / 11)), j = B.filter((_, n) => n % k === 0).slice(0, 14); return { j: j.length ? j : [a.b.root], i: 0, miss: 0, hid: false, was: true, t: -99 }; }
  private clear(j: THREE.Object3D, e: THREE.Vector3, r: number, high: number, R: Realm) { p.setFromMatrixPosition(j.matrixWorld); if (high) p.y += r * .8; const x = p.x - e.x, y = p.y - e.y, z = p.z - e.z, d = Math.hypot(x, y, z); if (d < r) return true; const h = R.ray(e.x, e.y, e.z, x / d, y / d, z / d, d); return h < 0 || h > d - r; }
}
