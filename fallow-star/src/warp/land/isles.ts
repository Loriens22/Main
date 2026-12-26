import * as THREE from 'three';
import { profile, smooth } from '../../core/globals';
import type { Surface } from '../../space/surface';
import { Field, type Kind, type Seed } from './field';
import { POOLS } from './lyramap';
/** The drifting islands above Stillwater. A salt in the rock, levitine, is pushed by the ground below it (invented: nothing known does this), so weight is little here and pieces of the bowl's old rim never came down.
 *  Eighteen of them stand still in a rising line: stepping stones to the Lookout. */
export const LIFT = { x: -20, z: -1800, in: 420, out: 520, g: .33 };
export const lift = (x: number, z: number) => smooth(LIFT.out, LIFT.in, Math.hypot(x - LIFT.x, z - LIFT.z));
type P = Seed & { x: number; z: number };
export class Isles {
  rock: Field; top: Field; /** the stepping stones and the lookout, foot of each and its half width */ steps: { x: number; y: number; z: number; r: number }[] = []; summit = new THREE.Vector3(); sr = 20;
  constructor(private s: Surface, big: Record<string, Kind>, isl: Record<string, Kind>, small: Record<string, Kind>, spare: Kind) {
    const RK = [isl.isle_a, isl.isle_b, isl.isle_c, isl.isle_d, big.pale_c, big.weep_a, big.weep_b, big.gem_a, big.pale_a], RAD = [9, 14, 6, 24], TK = [small.coral_a, small.coral_b, small.feather_a, small.neon_a, small.lamp_a, small.neon_b, small.broad_a, spare]; let q = 90217; const R = () => (q = (q * 16807) % 2147483647) / 2147483647, rock: P[] = [], top: P[] = [], y0 = POOLS[0].y - s.base;
    /* where the ground of an island is, asked of its plain body */ const ms = RK.slice(0, 4).map(k => new THREE.Mesh(k.solid!, new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }))), rc = new THREE.Raycaster(); const on = (k: number, x: number, z: number) => { rc.set(new THREE.Vector3(x, 60, z), new THREE.Vector3(0, -1, 0)); return rc.intersectObject(ms[k])[0]?.point.y ?? null; };
    const put = (k: number, x: number, y: number, z: number, sc: number, bob: number, trees: number, herbs: number, bare = false) => {
      const yaw = R() * 6.28, ph = R() * 6.28, c = Math.cos(yaw), n = Math.sin(yaw), r0 = RAD[k]; rock.push({ k, x, z, y, s: sc, yaw, bob, ph });
      const plant = (L: P[], kk: number, r: number, s2: number, sink: number) => { const a = R() * 6.28, d = Math.sqrt(R()) * r * r0 * .72, lx = Math.cos(a) * d, lz = Math.sin(a) * d, h = on(k, lx, lz); if (h === null || h < -.16 * r0) return; /* turned about the upright the way the island is */ L.push({ k: kk, x: x + (lx * c + lz * n) * sc, z: z + (-lx * n + lz * c) * sc, y: y + h * sc - sink, s: s2, bob, ph }); };
      for (let i = 0; i < trees; i++) plant(rock, [4, 5, 6, 4, 8][Math.floor(R() * 5)], bare ? 1 : .75, (r0 * sc / 26) * (.55 + R() * .6), .25); for (let i = 0; i < herbs; i++) { const a = R(); plant(top, a < .34 ? 0 : a < .62 ? 1 : a < .80 ? 2 : a < .88 ? 3 : a < .92 ? 4 : a < .97 ? 5 : 6, 1, .7 + R() * .55, .04); } if (R() < .4) plant(rock, 7, .9, .4 + R() * .5, .1);
      return y + (on(k, 0, 0) ?? 0) * sc;
    };
    /* the way up: every stone a leap from the last, round the water and inwards */ const N = 20, cx = -74, cz = -1650; let hy = y0 + 1.7, px = cx + Math.cos(2.52) * 232, pz = cz + Math.sin(2.52) * 200, pr = 0; const next = (r: number, gap: number, out: number) => { if (pr) { const a = Math.atan2((pz - cz) / .86, px - cx), tx = Math.sin(a), tz = -Math.cos(a) * .86, l = Math.hypot(tx, tz), ix = -Math.cos(a), iz = -Math.sin(a), d = pr + r + gap, dx = tx / l + ix * out, dz = tz / l + iz * out, m = Math.hypot(dx, dz); px += dx / m * d; pz += dz / m * d; } pr = r; };
    for (let i = 0; i < N; i++) { const k = i % 6 === 5 ? 0 : 2, sc = k ? .66 + .22 * Math.sin(i * 2.1) : .82, r = RAD[k] * sc * .84; next(r, 2.5 + 1.3 * Math.abs(Math.sin(i * 1.3)), .18 + .30 * Math.sin(i * 1.7)); const g = s.height(px, pz), y = Math.max(hy, i < 2 ? g + 1.5 + i * 1.3 : -1e9), t = put(k, px, y, pz, sc, 0, k === 0 || i % 5 === 2 ? 1 : 0, k ? 7 : 14, true); this.steps.push({ x: px, y: t, z: pz, r }); hy = y + 1.55 + .35 * Math.sin(i * 2.7); }
    { const sc = 1.55, r = 14 * sc * .84; next(r, 2.6, .2); const t = put(1, px, hy, pz, sc, 0, 4, 46); this.summit.set(px, t, pz); this.sr = r; }
    /* the rest wander a little */ const vg = profile().veg, near = (x: number, z: number, r: number) => this.steps.some(p => Math.hypot(p.x - x, p.z - z) < p.r + r + 14) || Math.hypot(this.summit.x - x, this.summit.z - z) < r + 46 || Math.hypot(x + 372, z + 1392) < 170 + r;
    for (let i = 0; i < 190; i++) { const far = i >= 130, A = R() * 6.28, d = far ? 560 + R() * 900 : 70 + Math.sqrt(R()) * 540, x = LIFT.x + Math.cos(A) * d, z = LIFT.z + 60 + Math.sin(A) * d; const u = R(), k = far ? (u < .35 ? 3 : u < .7 ? 1 : 0) : u < .42 ? 2 : u < .72 ? 0 : u < .92 ? 1 : 3, sc = far ? .9 + R() * 1.1 : (k === 2 ? .35 : .5) + R() ** 1.4 * 1.15; if (near(x, z, RAD[k] * sc)) continue; const g = s.height(x, z), y = Math.max(g, y0) + RAD[k] * sc * 1.5 + 9 + (far ? 50 : 12) * R() + (k === 3 ? 60 : 0) + R() ** 1.4 * (far ? 260 : 170); put(k, x, y, z, sc, .35 + R() * 1.4, k === 2 ? (R() < .5 ? 1 : 0) : k === 0 ? 1 + Math.floor(R() * 2) : k === 1 ? 2 + Math.floor(R() * 3) : 5 + Math.floor(R() * 4), Math.round((k === 3 ? 26 : 8) * vg * (far ? .3 : 1))); }
    this.rock = new Field({ name: 'isles', kinds: RK, bed: 220, step: 1e6, range: 2900 * profile().view, height: s.height, grow: () => null, fixed: rock, caps: 420, thin: false }); this.top = new Field({ name: 'islegarden', kinds: TK, bed: 60, step: 1e6, range: 300, height: s.height, grow: () => null, fixed: top, caps: 500 });
    s.root.add(this.rock.group, this.top.group); const g = s.g; s.space.leap = g; s.space.gravity = (p, o) => o.set(0, -g * (1 - (1 - LIFT.g) * lift(p.x, p.z)), 0);
  }
  update(cam: THREE.Vector3, D: THREE.Vector3, half: number, at: THREE.Vector3) { const f = Math.hypot(cam.x - LIFT.x, cam.z - LIFT.z); this.rock.group.visible = f < 4200; this.top.group.visible = f < 1200; if (f < 4200) this.rock.update(cam, D, half); if (f < 1200) this.top.update(cam, D, half); if (f < 900) this.rock.solids(this.s.space, at, 24); }
  dispose() { this.rock.dispose(); this.top.dispose(); }
}
