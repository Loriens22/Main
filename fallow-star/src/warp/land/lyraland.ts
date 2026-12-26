import * as THREE from 'three';
import { G, clamp, damp, profile, settings, smooth } from '../../core/globals';
import { n2, fbm } from '../../core/terrain';
import type { Surface, LandLike } from '../../space/surface';
import type { Player } from '../../core/player';
import { Field, type Kind, type Seed } from './field';
import { kit, lyraMats, FU } from './flora';
import { LY } from './lyravia';
import { Heaven, Motes } from './heaven';
import { Pools } from './pools';
import { Isles, lift } from './isles';
import { Herd, Soil, type Env } from './herd';
import { KINDS, SITES, wild } from './kinds';
import { voice } from '../../deep/voice';
import { Haze, Shafts } from './weather';
import { Monolith } from './kinds';
import { land, cover, region, pool, FLATS, POSTS, WELL } from './lyramap';

/** Everything that lives on the face of Lyravia, put together when the world is entered */
const W4 = new Float32Array(4), frac = (x: number) => x - Math.floor(x);
/** keeps clear of the landing places: distance to the nearest, less its size */
/** the path from the landing place in Lantern Hollow to the lift */ const PA = [-1010, 190, WELL.x, WELL.z] as const;
const path = (x: number, z: number) => { if (x > -1000 || x < -1090 || z < 170 || z > 236) return 1e9; const u = PA[2] - PA[0], v = PA[3] - PA[1], t = clamp(((x - PA[0]) * u + (z - PA[1]) * v) / (u * u + v * v)); return Math.hypot(x - PA[0] - u * t, z - PA[1] - v * t + 1.1 * Math.sin(t * 9)) - 2.2; };
const clear = (x: number, z: number) => { let d = path(x, z); for (const f of FLATS) d = Math.min(d, Math.hypot(x - f.x, z - f.z) - f.r); for (const f of POSTS) d = Math.min(d, Math.hypot(x - f.x, z - f.z) - f.r - (f.set === 'camp' ? 1 : 0)); return d; };
const D0 = new THREE.Vector3(0, 0, -1);
/** where herds live the ground is grazed short and trodden: 0 in the middle of a glade, 1 where nobody goes. Its edge is ragged, and paths of a sort lead into it */
function glades(L: typeof SITES) {
  const C = 64, M = new Map<number, typeof SITES>(), key = (i: number, j: number) => i * 8192 + j; for (const q of L) { const r = Math.min(26, q[4]) * 1.05 + 4; for (let i = Math.floor((q[2] - r) / C); i <= Math.floor((q[2] + r) / C); i++) for (let j = Math.floor((q[3] - r) / C); j <= Math.floor((q[3] + r) / C); j++) { const k = key(i, j); let l = M.get(k); if (!l) M.set(k, l = []); l.push(q); } }
  return (x: number, z: number) => { const l = M.get(key(Math.floor(x / C), Math.floor(z / C))); if (!l) return 1; let m = 1; for (const q of l) { const r = Math.min(26, q[4]) * .78 * (1 + .34 * n2(x / 7 + 4, z / 7)), d = Math.hypot(x - q[2], z - q[3]); m = Math.min(m, smooth(r * .55, r * 1.12, d)); } return m; };
}
type Grow = (x: number, z: number, a: number, b: number) => Seed | null;
/** fewer and lower plants in a glade. `few`: how many are left in the very middle; `low`: how high they get there */
const trod = (gl: (x: number, z: number) => number, few: number, low: number, f: Grow): Grow => (x, z, a, b) => { const g = gl(x, z); if (g < 1 && frac(b * 37.7 + a * 11.3) > few + (1 - few) * g) return null; const r = f(x, z, a, b); if (r && g < 1) r.s *= low + (1 - low) * g; return r; };
export async function lyraLand(s: Surface): Promise<LandLike> {
  const mt = lyraMats(s.w.layers), height = s.height, base = s.base; void base;
  const big = await kit('lygiants', mt, { pale_a: { d: [62, 300], shade: 2 }, pale_b: { d: [70, 340], shade: 2 }, pale_c: { d: [56, 260], shade: 2 }, cap_a: { d: [110, 520], shade: 2 }, cap_b: { d: [90, 420], shade: 2 }, cap_c: { d: [100, 480], shade: 2 }, weep_a: { d: [44, 200], shade: 2 }, weep_b: { d: [38, 170], shade: 2 }, comb_a: { d: [50, 230], shade: 2 }, comb_b: { d: [38, 170], shade: 2 }, root_a: { d: [46, 200], shade: 2 }, root_b: { d: [36, 150], shade: 2 }, rib_a: { d: [60, 300], shade: 2 }, rib_b: { d: [44, 220], shade: 2 }, gem_a: { d: [22, 110], shade: 1 } });
  const small = await kit('lyflora', mt, Object.fromEntries(['feather_a', 'feather_b', 'feather_c', 'coral_a', 'coral_b', 'broad_a', 'broad_b', 'neon_a', 'neon_b', 'fern_a', 'fern_b', 'blue_a', 'blue_b', 'lamp_a', 'lamp_b', 'puff_a'].map(k => [k, { d: /coral/.test(k) ? [8, 26] : /broad|lamp/.test(k) ? [13, 44] : [11, 28], shade: 1 } as Partial<Kind>])));
  const shard = (await kit('lygiants', mt, { gem_b: { d: [14, 60], shade: 1 }, cap_b: { d: [3.2, 11], shade: 1 } }));
  const herds = [...SITES, ...wild(region)], glade = glades(herds);
  /* ---- the giants */
  const BK = Object.values(big), bi = Object.fromEntries(BK.map((k, i) => [k.n, i])) as Record<string, number>; const S = (k: string, s: number, o: Partial<Seed> = {}): Seed => ({ k: bi[k], s, ...o });
  const giants = new Field({
    name: 'giants', kinds: BK, bed: 160, step: 17.8, range: 2700 * profile().view, height, thin: false, caps: 2600, budget: 2.2, grow: trod(glade, 0, 1, (x, z, a, b) => {
      const R = region(x, z), c = clear(x, z); if (c < 13) return null; const [, q] = pool(x, z); if (q < 1.25) return null; const cl = n2(x / 95 + 3, z / 95);
      if (R.deep > .35) { if (a < .30) return S(b < .6 ? 'weep_a' : 'weep_b', .8 + frac(b * 13) * .75, { sink: .2 }); if (c < 26) return null; if (a < .375 && c > 40) return S(b < .4 ? 'cap_a' : b < .7 ? 'cap_c' : 'cap_b', .72 + frac(b * 17) * .62, { sink: 1 }); if (a < .47) return S(b < .55 ? 'root_a' : 'root_b', .8 + frac(b * 19) * .7, { sink: .15, lean: .5 }); if (a < .56) return S('gem_a', .6 + frac(b * 23) * 1.3, { sink: .05, lean: .6 }); if (a < .60) return S('pale_c', .8 + frac(b * 7) * .4); return null; }
      if (R.wood > .5 && c > 24) { const p = (.31 + .22 * cl) * (R.isles > .2 ? .35 : 1); if (a < p) return S(b < .38 ? 'pale_a' : b < .74 ? 'pale_b' : 'pale_c', 1.12 + frac(b * 13) * .72, { sink: .4 }); if (a > .985) return S('gem_a', .5 + frac(b * 7), { lean: .6 }); if (a > .955) return S(b < .5 ? 'root_a' : 'root_b', .7 + frac(b * 19) * .5, { sink: .2, lean: .4 }); return null; }
      if (R.hills > .4) { if (a < .020 + .03 * Math.max(0, cl)) return S(b < .5 ? 'cap_b' : b < .8 ? 'cap_a' : 'cap_c', .62 + frac(b * 17) * .5, { sink: 1.2 }); if (a < .085 && cl > -.1) return S(b < .5 ? 'weep_b' : 'weep_a', .7 + frac(b * 13) * .5, { sink: .2 }); const rd = fbm(x / 70 + 8, z / 70, 2); if (a > .86 && rd > .12) return S(b < .5 ? 'comb_a' : 'comb_b', .65 + frac(b * 19) * .8, { sink: .3, lean: .7, yaw: .5 + n2(x / 160, z / 160) * 1.4 }); if (a > .845 && a < .86 && c > 40) return S(b < .5 ? 'rib_a' : 'rib_b', .7 + frac(b * 11) * .8, { sink: .8, lean: .3 }); if (a > .835 && a < .845) return S('gem_a', .6 + frac(b * 5)); return null; }
      if (R.isles > .35) { if (a < .045) return S(b < .4 ? 'weep_a' : b < .7 ? 'pale_c' : 'weep_b', .8 + frac(b * 13) * .6, { sink: .3 }); if (a > .985) return S('gem_a', .6 + frac(b * 7), { lean: .7 }); return null; }
      if (a < .004) return S('gem_a', .5 + frac(b * 9) * .5); if (a > .994) return S(b < .5 ? 'weep_b' : 'pale_c', .75); return null;
    })
  });
  /* ---- shoulder high: seen across a clearing */
  const MK = [small.broad_a, small.lamp_a, small.neon_b, small.fern_b, small.coral_a, shard.gem_b, small.broad_b, shard.cap_b, small.lamp_b].map((k, i) => i === 7 ? { ...k, n: 'cap_seed' } : k);
  const shrubs = new Field({
    name: 'shrubs', kinds: MK, bed: 42, step: 3.0, range: 165, height, caps: 1500, budget: 1.6, grow: trod(glade, .06, .6, (x, z, a, b) => {
      const R = region(x, z), c = clear(x, z); if (c < 1.5) return null; const [, q] = pool(x, z); if (q < 1.03) return null; const h = land(x, z), e = 1.4, ny = 1 / Math.hypot(1, (land(x + e, z) - h) / e, (land(x, z + e) - h) / e); cover(x, z, h, ny, W4); if (W4[1] > .55 && a > .06 && R.isles < .3) return null; const g = n2(x / 23 + 1, z / 23 + 6), s = .75 + frac(b * 13) * .6; const K = (k: number, sc = s, lean = .4): Seed => ({ k, s: sc, lean });
      if (R.deep > .35) { if (a < .13 + .10 * g) return K(0); if (a < .17) return K(1, s * 1.05, .1); if (a < .29 && g < .25) return K(2); if (a < .40) return K(3, s * 1.1); if (a < .425) return K(5, s * 1.2, .7); if (a < .455) return K(7, .022 + frac(b * 7) * .034, .3); if (a < .49) return K(8); return null; }
      if (R.wood > .5) { if (a < .06 + .07 * g) return K(3); if (a < .10 + .05 * g) return K(6, s * 1.2); if (a < .12) return K(8); if (a > .985) return K(5, s, .7); if (a > .97) return K(7, .018 + frac(b * 7) * .022, .3); return null; }
      if (R.isles > .3) { const st = smooth(.97, .86, ny); if (a < .22 + .30 * g + .55 * st) return K(4, s * (1.05 + .25 * st), .35); if (a < .325 + .35 * g && b < .3) return K(2, s * .8); return null; }
      if (R.hills > .4) { if (a < .03 + .05 * g) return K(4, s * .7); if (a < .06 + .05 * g) return K(3, s * .7); if (a > .985) return K(7, .02 + frac(b * 7) * .04, .3); if (a > .975) return K(5, s, .7); return null; }
      if (R.flats > .3) { if (q < 1.6 && a < .16) return K(2, s * .8); if (a > .982) return K(5, s, .7); return null; }
      if (a < .010 + .012 * g) return K(8, s * .9); if (a > .993) return K(5, s * .8, .7); return null;
    })
  });
  /* ---- the meadow under your boots */
  const GK = ['feather_a', 'feather_b', 'feather_c', 'coral_b', 'neon_a', 'fern_a', 'blue_a', 'blue_b', 'puff_a', 'broad_b'].map(k => small[k]);
  const thin = clamp(profile().veg * 1.05 + .15, .45, 1);
  const meadow = new Field({
    name: 'meadow', kinds: GK, bed: 14, step: .82, range: 66, height, caps: 3200, budget: 1.8, grow: trod(glade, .30, .42, (x, z, a, b) => {
      if (frac(b * 61) > thin) return null; const c = clear(x, z); if (c < -4 && a > .10) return null; if (Math.hypot(x - WELL.x, z - WELL.z) < 15.4) return null; if (c < 0 && a > .12 && path(x, z) < 0) return null; const [, q] = pool(x, z); if (q < 1.01) return null; const h = land(x, z), e = .6, ny = 1 / Math.hypot(1, (land(x + e, z) - h) / e, (land(x, z + e) - h) / e); cover(x, z, h, ny, W4); const te = W4[0], ro = W4[1], si = W4[2], pk = 1 - te - ro - si; if (ro > .5 && region(x, z).isles < .3) return a < .03 ? { k: 7, s: .8 + b * .5, lean: .6 } : null; const g = n2(x / 9.5 + 2, z / 9.5) + .45 * n2(x / 3.1, z / 3.1 + 7), R = region(x, z), s = .72 + frac(b * 13) * .62; const K = (k: number, sc = s, lean = .7): Seed => ({ k, s: sc, lean, sink: .01 });
      if (si > .5) { if (q < 1.25 && a < .10) return K(b < .5 ? 7 : 4, s * .8); return a < .03 ? K(8, s * .9) : null; }
      if (te > .5) { const F_ = R.deep > .3 ? .34 : .20; if (a < F_ + .22 * g) return K(5); if (a < F_ + .06 + .22 * g) return K(4, s * (R.deep > .3 ? 1.1 : .8)); if (R.hills > .4 && n2(x / 52 + 9, z / 52) > .18 && a > .45) return K(6, s * 1.1); if (a > .975) return K(3, s * .6); if (a > .955) return K(6); if (a > .945 && R.wood > .3) return K(9, s * .8); return null; }
      if (R.isles > .3) { if (a < .30 + .35 * g + .3 * smooth(.97, .86, ny)) return K(3, s * 1.35); if (a < .40 + .3 * g) return K(b < .6 ? 0 : 2, s * .85); if (a > .985) return K(7); return null; }
      if (pk > .4 && a < .26 + .52 * g) return K(b < .52 ? 0 : b < .62 ? 1 : 2, s * (1 + .15 * g)); if (a > .988) return K(8); if (a > .982) return K(6, s * .8); return null;
    })
  });
  /* the fuchsia turf on the wall of the bowl, seen from right across the water */
  const slope = new Field({ name: 'slope', kinds: [{ ...small.coral_a, d: [9, 26], shade: 0 }, { ...small.coral_b, d: [9, 26], shade: 0 }], bed: 90, step: 4.1, range: 620, height, caps: 5200, budget: 1.4, grow: (x, z, a, b) => { const R = region(x, z); if (R.isles < .3 || clear(x, z) < 4) return null; const [, q] = pool(x, z); if (q < 1.34) return null; const h = land(x, z), e = 2, st = Math.hypot((land(x + e, z) - h) / e, (land(x, z + e) - h) / e), g = n2(x / 23 + 1, z / 23 + 6); if (a > .20 + .34 * g + .75 * smooth(.12, .42, st)) return null; return { k: b < .7 ? 0 : 1, s: (b < .7 ? 1.8 : 2.8) + frac(b * 13) * 1.3, lean: .3 }; } });
  const isl = await kit('lygiants', mt, { isle_a: { d: [70, 360], shade: 2 }, isle_b: { d: [90, 480], shade: 2 }, isle_c: { d: [60, 260], shade: 2 }, isle_d: { d: [120, 700], shade: 2 } });
  const isles = new Isles(s, big, isl, small, shard.gem_b), pools = new Pools(s), heaven = new Heaven(s), motes = new Motes(s); LY.uBs.value = s.base; s.space.water = q => { const y = pools.level(q.x, q.z); return y > -1e8 && q.y < y + 3 ? y : -1e9; };
  /* ---- the animals. Trunks they walk round, by kind and size */
  const TR: Record<string, number> = { pale_a: 1.5, pale_b: 1.3, pale_c: .8, cap_a: 3.6, cap_b: 2.7, cap_c: 3.2, weep_a: .9, weep_b: .7, comb_a: 2.6, comb_b: 1.7, root_a: 2.2, root_b: 1.6, rib_a: 1.4, rib_b: 1.1, gem_a: 1.1, gem_b: .5 }, trunk = (n: string, k: number) => (TR[n] || 0) * k; const herd = new Herd(s, KINDS, herds, () => [{ f: giants, r: trunk }]);
  const env: Env = { s, soil: new Soil(height), wet: (x, z) => pools.level(x, z), ripple: (x, z, r) => pools.ring(x, z, r), me: new THREE.Vector3(), on: false, mv: 0, crouch: false, still: 0, look: D0, lamp: false, cam: new THREE.Vector3(), t: 0, sun: 1, night: 0, storm: 0, feed: false, loud: { p: new THREE.Vector3(), k: 0 }, herd, safe: false, fx: () => { }, touch: (p, k = 1) => { const L = FU.uTc.value; let b = L[0]; for (const q of L) if (q.w < b.w) b = q; b.set(p.x, p.y, p.z, k); } }; herd.env = env; const px = new THREE.Vector3(1e9, 0, 0), right = new THREE.Vector3();
  const F = [giants, shrubs, meadow, slope]; F.forEach(f => s.root.add(f.group)); const D = new THREE.Vector3(), at = new THREE.Vector3(), me = new THREE.Vector4(0, 0, 0, 0); let step = 0, si = 0, lx = 1e9, lz = 1e9;
  for (let i = 0; i < 60 && !giants.grow(s.focus, 24); i++) await new Promise(r => setTimeout(r)); void settings;
  const haze = new Haze(s, () => herd.live.filter(b => b instanceof Monolith) as Monolith[]), shafts = new Shafts(s);
  let who: Player | null = null; const L_: LandLike = {
    herd, env, glade, posts: null as any, haze, shafts, isles, pools, slope, giants, shrubs, meadow, motes, heaven,
    update(dt, cam, _yaw, p: Player) {
      const sy = s.sky.sunDir.y, nt = smooth(.10, -.12, sy); FU.uNt.value = LY.uNt.value = nt; FU.uSty.value = LY.uSty.value = motes.u.sq.value = settings.blocks ? 1 : 0; LY.uLt.value += dt; FU.uSeas.value = LY.uSeas.value; D.set(0, 0, -1).applyQuaternion(s.e.cam.quaternion); const on = p.space === s.space; at.copy(on ? p.pos : cam); const v = on ? Math.hypot(p.vel.x, p.vel.z) : 0; me.set(at.x, at.y, at.z, damp(me.w, on ? Math.min(1, .25 + v * .3) : 0, 4, dt)); FU.uMe.value.copy(me);
      /* the mat answers a footfall */ if (on && p.grounded && Math.hypot(at.x - lx, at.z - lz) > .78) { lx = at.x; lz = at.z; step ^= 1; const r = p.yaw, o = step ? .13 : -.13; LY.uStep.value[si++ % 14].set(at.x + Math.cos(r) * o, at.z - Math.sin(r) * o, 1, 1.1 + Math.min(1, v * .15)); } for (const q of LY.uStep.value) if (q.z > 0) q.z = Math.max(0, q.z - dt * .20); for (const q of FU.uTc.value) if (q.w > 0) q.w = Math.max(0, q.w - dt * .28);
      const high = cam.y - height(cam.x, cam.z), half = Math.atan(Math.tan(s.e.cam.fov * Math.PI / 360) * s.e.cam.aspect); giants.group.visible = high < 2.2e4; shrubs.group.visible = high < 260; meadow.group.visible = high < 70; if (giants.group.visible) giants.update(cam, D, half); if (shrubs.group.visible) shrubs.update(cam, D, half); if (meadow.group.visible) meadow.update(cam, D, half); slope.group.visible = high < 400 && Math.hypot(cam.x + 60, cam.z + 1720) < 1500; if (slope.group.visible) slope.update(cam, D, half); isles.update(cam, D, half, at); heaven.update(dt); const gy = height(cam.x, cam.z); motes.update(dt, cam, gy, nt, 1); haze.update(dt, cam, gy, on && L_.posts ? L_.posts.shut(p.pos) : 0, on); shafts.update(dt, cam, gy, haze.k, LY.uSty.value); who = p; if (on) haze.lean(p.wind); else p.wind.set(0, 0, 0); const wet = pools.level(at.x, at.z); pools.update(dt, at, on && at.y < wet && at.y > wet - 1.5); /* the air under the islands bears you up */ if (on && !p.grounded && p.vel.y < -6.5 && lift(at.x, at.z) > .3) p.vel.y += (-6.5 - p.vel.y) * Math.min(1, dt * 3 * lift(at.x, at.z)); { const E = env; E.storm = haze.k; E.t += dt; E.sun = sy; E.night = nt; E.cam.copy(cam); E.look.copy(D); E.on = on; if (on) { E.me = p.pos; E.crouch = p.h < 1.4; const m = Math.hypot(p.pos.x - px.x, p.pos.z - px.z) / Math.max(dt, .001); E.mv = m > 60 ? 0 : damp(E.mv, m, 9, dt); E.still = E.mv < .15 ? E.still + dt : 0; px.copy(p.pos); } else { E.me = E.cam; E.mv = 0; E.still = 0; } E.loud.k = Math.max(0, E.loud.k - dt * .6); voice.dry = 1; voice.ear.copy(cam); voice.right.copy(right.set(1, 0, 0).applyQuaternion(s.e.cam.quaternion)); herd.update(dt, E); L_.posts?.update(dt, cam, nt, E.storm); }
      if (high < 400 || isles.rock.group.visible && cam.y < 600) { giants.solids(s.space, at, 26); shrubs.solids(s.space, at, 7); }
    },
    dispose() { L_.posts?.dispose(); haze.dispose(); shafts.dispose(); (who as Player | null)?.wind.set(0, 0, 0); herd.dispose(); F.forEach(f => f.dispose()); isles.dispose(); pools.dispose(); heaven.dispose(); motes.dispose(); }
  };
  return L_;
}
void G;
