import type { Cavern } from './cavern';
import { drum, REFUGE, FLATS, hole } from './vespmap';
import type { Surface } from '../../space/surface';
/** How a body finds its way about the Drum: squares of two metres, inside and round it. What lies farther off is open country and needs no map */
const X0 = -150, Z0 = -640, S = 2, W = 240, H = 292; type P2 = { x: number; z: number };
export class Nav {
  private c = new Int8Array(W * H).fill(-1); private g = new Float32Array(W * H); private from = new Int32Array(W * H); private seen = new Int32Array(W * H); private run = 0; private heap: number[] = []; private key: number[] = [];
  constructor(private s: Surface, private cave: Cavern) { }
  inside(x: number, z: number) { return x > X0 + S && z > Z0 + S && x < X0 + (W - 1) * S && z < Z0 + (H - 1) * S; }
  /** height of the ground a body walks on: the floor of a room if there is one */
  h = (x: number, z: number) => this.cave.floor(x, z) ?? this.s.height(x, z);
  /** places nothing that hunts may enter: shelters, and the ground round a landing place */
  static haven(x: number, z: number, more = 0) { for (const r of REFUGE) if (Math.hypot(x - r.x, z - r.z) < (r.below ? 11.5 : 9.5) + more) return true; for (const f of FLATS) if (Math.hypot(x - f.x, z - f.z) < f.r + 9 + more) return true; return false; }
  /** can a body of this width stand there */
  free(x: number, z: number, r: number) { const f = this.cave.floor(x, z); if (f !== null) return this.cave.room(x, z) > r && !Nav.haven(x, z); return drum(x, z) > 2.5 && !hole(x, z, 4) && !Nav.haven(x, z); }
  private at(i: number) { let v = this.c[i]; if (v < 0) { const x = X0 + (i % W + .5) * S, z = Z0 + (Math.floor(i / W) + .5) * S, f = this.cave.floor(x, z); if (f !== null) v = Nav.haven(x, z) ? 0 : Math.min(3, Math.floor(this.cave.room(x, z) / .75)); else if (drum(x, z) < 2.5 || Nav.haven(x, z)) v = 0; else { const a = this.s.height(x, z), e = 1.2; v = Math.hypot(this.s.height(x + e, z) - a, this.s.height(x, z + e) - a) / e > 1.05 ? 0 : 3; } this.c[i] = v; } return v; }
  private id(x: number, z: number) { return Math.floor((z - Z0) / S) * W + Math.floor((x - X0) / S); }
  /** is there a straight way over the floor between two places */
  los(ax: number, az: number, bx: number, bz: number, need = 1) { const d = Math.hypot(bx - ax, bz - az), n = Math.ceil(d / 1.4); for (let i = 1; i < n; i++) { const x = ax + (bx - ax) * i / n, z = az + (bz - az) * i / n; if (this.inside(x, z) && this.at(this.id(x, z)) < need) return false; } return true; }
  /** the shortest way, a list of corners; null when there is none */
  way(ax: number, az: number, bx: number, bz: number, need = 1): P2[] | null {
    if (!this.inside(ax, az) || !this.inside(bx, bz)) return null; const near = (x: number, z: number) => { const i = this.id(x, z); if (this.at(i) >= need) return i; for (let r = 1; r < 5; r++) for (let a = -r; a <= r; a++) for (let b = -r; b <= r; b++) if (Math.max(Math.abs(a), Math.abs(b)) === r && this.at(i + a + b * W) >= need) return i + a + b * W; return -1; };
    const A = near(ax, az), B = near(bx, bz); if (A < 0 || B < 0) return null; const q = ++this.run, bxI = B % W, bzI = Math.floor(B / W), est = (i: number) => { const a = Math.abs(i % W - bxI), b = Math.abs(Math.floor(i / W) - bzI); return Math.max(a, b) + .414 * Math.min(a, b); }; const Hp = this.heap, K = this.key; Hp.length = K.length = 0; const push = (i: number, k: number) => { let n = Hp.length; Hp.push(i); K.push(k); while (n) { const p = (n - 1) >> 1; if (K[p] <= k) break; Hp[n] = Hp[p]; K[n] = K[p]; n = p; } Hp[n] = i; K[n] = k; }, pop = () => { const r = Hp[0], i = Hp.pop()!, k = K.pop()!; if (Hp.length) { let n = 0; for (; ;) { let c = 2 * n + 1; if (c >= Hp.length) break; if (c + 1 < Hp.length && K[c + 1] < K[c]) c++; if (K[c] >= k) break; Hp[n] = Hp[c]; K[n] = K[c]; n = c; } Hp[n] = i; K[n] = k; } return r; };
    this.g[A] = 0; this.seen[A] = q; this.from[A] = -1; push(A, est(A)); let n = 0; while (Hp.length && n++ < 9000) { const i = pop(); if (i === B) break; const x = i % W, z = Math.floor(i / W); for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) { if (!a && !b || x + a < 1 || z + b < 1 || x + a > W - 2 || z + b > H - 2) continue; const j = i + a + b * W, v = this.at(j); if (v < need || a && b && (this.at(i + a) < need || this.at(i + b * W) < need)) continue; const c = this.g[i] + (a && b ? 1.414 : 1) * (v < 2 ? 1.7 : v < 3 ? 1.2 : 1); if (this.seen[j] !== q || c < this.g[j] - 1e-4) { this.seen[j] = q; this.g[j] = c; this.from[j] = i; push(j, c + est(j)); } } }
    if (this.seen[B] !== q) return null; const L: P2[] = []; for (let i = B; i >= 0; i = this.from[i]) L.push({ x: X0 + (i % W + .5) * S, z: Z0 + (Math.floor(i / W) + .5) * S }); L.reverse(); /* corners only */ const O: P2[] = [L[0]]; let k = 0; while (k < L.length - 1) { let m = Math.min(L.length - 1, k + 14); while (m > k + 1 && !this.los(L[k].x, L[k].z, L[m].x, L[m].z, need)) m--; O.push(L[m]); k = m; } O.shift(); return O;
  }
}
