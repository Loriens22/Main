import * as THREE from 'three';
import type { Realm } from './field';
import type { Animal } from './minds';
/** Whoever stands on the other side of a wall need not be drawn. A few of its joints are looked for, from the eye and from the craft; when rock has been in the way of all of them for a while it is left out, and the first of them that comes clear brings it back at once */
interface Look { j: THREE.Object3D[]; n: number; hid: boolean; was: boolean; at: number; }
const p = new THREE.Vector3(), seen = new WeakMap<Animal, Look>();
export class Unseen {
  private f = 0; hidden = 0;
  /** before they move: as they would be if nothing were left out */
  back(live: Animal[]) { for (const a of live) { const l = seen.get(a); if (l?.hid) a.b.root.visible = l.was; } }
  /** goes home, and its body to somebody else, who will want to be seen */ free(a: Animal) { const l = seen.get(a); if (l?.hid) a.b.root.visible = l.was; seen.delete(a); }
  after(live: Animal[], R: Realm, eye: THREE.Vector3, craft: THREE.Vector3) {
    this.f++; this.hidden = 0; const from = [eye, craft].filter(q => R.d(q.x, q.y, q.z) > .15);
    for (let i = 0; i < live.length; i++) {
      const a = live[i]; let l = seen.get(a); if (!l) { const B: THREE.Object3D[] = []; a.b.root.traverse(o => { if ((o as THREE.Bone).isBone) B.push(o); }); const k = Math.max(1, Math.floor(B.length / 11)); l = { j: B.filter((_, n) => n % k === 0).slice(0, 14), n: 0, hid: false, was: true, at: i % 12 }; if (!l.j.length) l.j.push(a.b.root); seen.set(a, l); }
      if ((this.f + l.at) % (l.hid ? 4 : 12) === 0) { if (!from.length || this.clear(a, l, R, from)) { l.n = 0; l.hid = false; } else if (++l.n >= 3) l.hid = true; }
      if (l.hid) { l.was = a.b.root.visible; a.b.root.visible = false; this.hidden++; }
    }
  }
  private clear(a: Animal, l: Look, R: Realm, from: THREE.Vector3[]) {
    const r = Math.max(1.5, a.r * 1.2); if (a.dist < 14 + r * 2) return true;
    for (const e of from) for (let i = 0; i < l.j.length; i++) { p.setFromMatrixPosition(l.j[i].matrixWorld); if (i & 1) p.y += r * .8; const x = p.x - e.x, y = p.y - e.y, z = p.z - e.z, d = Math.hypot(x, y, z); if (d < r) return true; const h = R.ray(e.x, e.y, e.z, x / d, y / d, z / d, d); if (h < 0 || h > d - r) return true; }
    return false;
  }
}
