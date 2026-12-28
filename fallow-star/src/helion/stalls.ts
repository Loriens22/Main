import * as THREE from 'three';
import { audio } from '../core/audio';
import STREET from './street.json';
import { girdleAt } from './ark';
import { AT } from './lives';
import { SEC, du, mod } from './nav';
import { MENUS } from './boards';
import type { Harbour } from './harbour';
import type { Ware } from './serve';
/** THE ROUND STALLS in the squares: coffee, fruit and vegetables, noodles, flowers. Two of them cook what is ordered and put it on the counter, two sell over the counter into the bag */
export const STALLS = ['Seven Cups', 'Old Earth Seeds', 'Nova Noodle', 'Button & Bloom'];
Object.assign(MENUS, {
  'Seven Cups': { by: 'roasted on the Bough', list: [{ n: 'Short black', c: 3, k: 3, s: 'Short, black, and over far too soon.', t: 7 }, { n: 'White, large', c: 4, k: 3, s: 'Milk from the Terraces. The foam has a leaf on it, more or less.', t: 9 }, { n: 'Leaf tea, green', c: 3, k: 3, s: 'Green tea, still opening its leaves.', t: 6 }, { n: 'Dark slice', c: 4, k: 0, s: 'Dark, damp and serious. You feel better about everything.', t: 4 }] },
  'Nova Noodle': { by: 'two broths, one ladle', list: [{ n: 'Clear broth, thin noodles', c: 7, k: 1, s: 'Clear, hot and salty. You drink the last of it from the bowl.', t: 11 }, { n: 'Red broth, thick noodles', c: 8, k: 1, s: 'Hot. Then hotter. Then you want another one.', t: 12 }, { n: 'Dumplings, eight', c: 6, k: 2, s: 'Mushroom and leek. There were eight, and now there are none.', t: 10 }, { n: 'Barley tea', c: 1, k: 3, s: 'Barley tea. It tastes of toast.', t: 5 }] } });
const GOODS: Record<number, { by: string; w: Ware[] }> = {
  1: { by: 'grown under this very sun', w: [{ n: 'Red apple', c: 2, s: 'It is still cold from the night. The first bite can be heard across the square.' }, { n: 'Orange', c: 2, s: 'It smells of a warmer place.' }, { n: 'Night plums, a bag', c: 3, s: 'Dark, and sweeter than they look.' }, { n: 'Limes, three', c: 1, s: 'For the water aboard. It needs them.' }, { n: 'Quince', c: 3, s: 'Not for eating as it is, says the seller. For the cupboard, for the smell.' }] },
  3: { by: 'cut flowers, small cacti, paper', w: [{ n: 'A dozen tulips', c: 6, s: 'Wrapped in a page of last week\'s timetable.' }, { n: 'Blue anemones', c: 5, s: 'They close at night and open when you talk to them. So says the seller.' }, { n: 'Cactus, slow', c: 4, s: 'One centimetre in a good year. It will outlive the ship.' }, { n: 'Notebook', c: 5, s: 'Empty, and stitched by hand.' }] } };
interface Stall { m: THREE.Matrix4; inv: THREE.Matrix4; c: THREE.Vector3; k: number; u: number; n: number; posts: number[] }
export class Stalls {
  list: Stall[] = []; near: Stall | null = null; private look = 0; private wired = false; private at = new THREE.Vector3();
  constructor(private h: Harbour) {
    const T = h.town, one = new THREE.Vector3(1, 1, 1), up = new THREE.Vector3(0, 1, 0);
    for (let s = 0; s < 300; s++) for (const [nm] of T.laid(s)) { const m = girdleAt((s + .5) * 1.2 * Math.PI / 180); for (const [x, y, a, k] of ((STREET as any)[nm]?.k || []) as number[][]) { const M = m.clone().multiply(new THREE.Matrix4().compose(new THREE.Vector3(x, 0, -y), new THREE.Quaternion().setFromAxisAngle(up, a), one)); this.list.push({ m: M, inv: M.clone().invert(), c: new THREE.Vector3().setFromMatrixPosition(M), k, u: (s + .5) * SEC + x, n: -y, posts: [] }); } }
    const g = h.g; g.things.add({ id: 'aur.stall', space: h.city, r: 2.3, cone: .80, at: (o: THREE.Vector3) => this.near ? o.copy(this.at) : o.set(1e9, 0, 0), label: () => { const s = this.near; if (!s || g.p.seated && s.k !== 0 && s.k !== 2) return null; if (!this.staffed(s)) return 'Nobody at the counter'; const n = STALLS[s.k], V = h.metro.serve; return s.k === 0 || s.k === 2 ? V.label('cafe', n) : 'Buy something at ' + n; }, act: () => { const s = this.near; if (s) this.use(s); } } as any);
    g.things.add({ id: 'aur.bench', space: h.city, r: 2.4, cone: .78, at: (o: THREE.Vector3) => this.seat >= 0 ? o.copy(this.sp) : o.set(1e9, 0, 0), label: () => this.seat >= 0 && !g.p.seated && !g.p.frozen ? 'Sit down' : null, act: () => { if (this.seat < 0) return; const p = new THREE.Vector3(), q = new THREE.Quaternion(); this.pose(this.seat, p, q); p.addScaledVector(new THREE.Vector3(-p.x, 0, -p.z).normalize(), .80); h.seat(h.city, p, q, 'city'); } } as any);
  }
  /* ------------------------------------------------------------------ benches, chairs and stools of the streets */
  private seats: number[][] = []; private seat = -1; private sp = new THREE.Vector3(); private was = false;
  private pose(i: number, p: THREE.Vector3, q?: THREE.Quaternion) { const s = this.h.crowd.lives.spots[i]; this.h.crowd.pos(s.u, s.n, s.z + .47, p); if (!q) return; const th = (Math.floor(s.u / SEC) + .5) * SEC / 4600, c = Math.cos(th), k = Math.sin(th), f = new THREE.Vector3(-k * Math.cos(s.a), Math.sin(s.a), -c * Math.cos(s.a)), up = new THREE.Vector3(-c, 0, k), x = new THREE.Vector3().crossVectors(f, up); q.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, up, f.negate())); }
  private wire() { const L = this.h.crowd?.lives; if (!L?.ready) return; this.wired = true; for (const p of L.posts) { const q = L.spots[p]; if (q.site !== 'stall') continue; let b: Stall | null = null, d = 3; for (const s of this.list) { const e = Math.hypot(du(s.u, q.u), q.n - s.n); if (e < d) { d = e; b = s; } } b?.posts.push(p); } this.seats = Array.from({ length: 300 }, () => []); L.spots.forEach((s, i) => { if ((s.k === 'bench' || s.k === 'eat') && !s.site) this.seats[Math.floor(s.u / SEC)].push(i); }); }
  /** somebody stands behind the counter */ staffed(s: Stall) { const L = this.h.crowd?.lives; if (!this.wired || !L) return true; return s.posts.some(p => { const i = L.spots[p].by; return i >= 0 && L.st[i] === AT && L.at[i] === p; }); }
  /** the nearest one that cooks, for those who ask the way */ food(u: number, n: number) { let b: Stall | null = null, d = 1e9; for (const s of this.list) if (s.k === 0 || s.k === 2) { const e = Math.hypot(du(u, s.u), s.n - n); if (e < d && this.staffed(s)) { d = e; b = s; } } return b && { name: STALLS[b.k], u: b.u, n: b.n, d }; }
  private tray(s: Stall) { const t = Math.PI + (s.k === 0 ? -.92 : .32), r = 2.24, p = new THREE.Vector3(r * Math.cos(t), 1.108, -r * Math.sin(t)).applyMatrix4(s.m); /* it faces the guest */ const q = new THREE.Quaternion().setFromRotationMatrix(s.m).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), t + Math.PI / 2)); return { p, q }; }
  use(s: Stall) {
    const g = this.h.g, V = this.h.metro.serve, n = STALLS[s.k]; if (!this.staffed(s)) { audio.play('deny'); g.ui.toast('The seller will be back in a minute.'); return; }
    if (s.k === 0 || s.k === 2) { V.menu('stall', n, this.tray(s)); return; } V.sell(n, GOODS[s.k].by, GOODS[s.k].w);
  }
  update(dt: number) {
    if (!this.wired) this.wire(); const P = this.h.g.p, on = P.space === this.h.city; /* a seat that the player has is nobody else's */ if (on && !!P.seated !== this.was) { this.was = !!P.seated; if (P.seated) { P.seated.get(_v, _q); this.h.crowd.claim(_v); } else this.h.crowd.claim(null); } this.look -= dt; if (this.look > 0) return; this.look = .15; const p = this.h.g.p; this.near = null; this.seat = -1; if (!on) return; let d = 5.2 * 5.2; for (const s of this.list) { const e = s.c.distanceToSquared(p.pos); if (e < d) { d = e; this.near = s; } }
    /* the counter just before the guest, wherever they stand round it */ if (this.near) { const s = this.near, q = _v.copy(p.eye).applyMatrix4(s.inv); let t = mod(Math.atan2(-q.z, q.x), Math.PI * 2); t = Math.min(Math.PI * 2 - .85, Math.max(.85, t)); this.at.set(2.15 * Math.cos(t), 1.16, -2.15 * Math.sin(t)).applyMatrix4(s.m); }
    if (this.wired && !p.seated) { const L = this.h.crowd.lives, b = this.h.crowd.me, s0 = Math.floor(mod(b.u, SEC * 300) / SEC); let best = .78; if (b.z < 8) for (const s of [s0, (s0 + 1) % 300, (s0 + 299) % 300]) for (const i of this.seats[s]) { const q = L.spots[i]; if (q.by >= 0 || Math.abs(du(b.u, q.u)) > 2.4 || Math.abs(q.n - b.n) > 2.4) continue; this.pose(i, _v); const d = _v.sub(p.eye), l = d.length(); if (l > 2.5) continue; const c = d.dot(p.look) / l; if (c > best) { best = c; this.seat = i; } } if (this.seat >= 0) this.pose(this.seat, this.sp); }
  }
}
const _q = new THREE.Quaternion();
const _v = new THREE.Vector3();
