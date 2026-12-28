import * as THREE from 'three';
import { G, clamp, smooth, lerp, damp } from '../../core/globals';
import { voice } from '../../deep/voice';
import { n2 } from '../../core/terrain';
import type { Surface, LandLike } from '../../space/surface';
import type { Player } from '../../core/player';
import { Field, type Seed } from './field';
import { kit } from './flora';
import { vespMats } from './vespmats';
import { VE, VESPERA } from './vespera';
import { land, region, cover, drum, hole, holds, FLATS, STATION, POSTS2, REFUGE, DOORS, EYE, wayD } from './vespmap';
import { Dust } from './dust';
import { Fumes } from './fumes';
import { Cavern } from './cavern';
import { settle } from './keras';
/** Everything that stands on the face of Vespera and under it, put together when the world is entered. What moves by itself is not made here */
const W4 = new Float32Array(4), frac = (x: number) => x - Math.floor(x);
/** distance to the nearest place kept free: landing flats, shelters, viewpoints, the ways in */
const clear = (x: number, z: number) => { let d = Math.hypot(x - STATION.x, z - STATION.z) - STATION.r; for (const f of FLATS) d = Math.min(d, Math.hypot(x - f.x, z - f.z) - f.r); for (const f of POSTS2) d = Math.min(d, Math.hypot(x - f.x, z - f.z) - 5); for (const r of REFUGE) if (!r.below) d = Math.min(d, Math.hypot(x - r.x, z - r.z) - 9); for (const q of DOORS) { const u = (x - q.x) * q.ix + (z - q.z) * q.iz, v = Math.abs((x - q.x) * q.iz - (z - q.z) * q.ix); if (u > -46 && u < 12) d = Math.min(d, v - q.w * .72); } d = Math.min(d, Math.hypot(x - EYE.x, z - EYE.z) - 14); return Math.min(d, wayD(x, z) - 1.8); };
/** ash that comes down out of a red sky, with sparks in it when the vents are awake */
const ASH = { calm: [300, 620] as [number, number], warn: 34, last: [80, 140] as [number, number], fog: [.026, .0105] as [number, number], wind: [3.4, 24] as [number, number], push: 3.0, sky: .88, grain: { n: 2600, s: [.006, .030] as [number, number], long: 12, c: ['b0665a', '7a3a32', 'ffb070'] as [string, string, string], rest: .22, fall: .16, glow: .5 }, roll: { rest: .16, full: .95, s: [4, 14] as [number, number], tint: [1.10, .90, .86] as [number, number, number], h: 2.2 }, from: 2.1, snd: .60 };
export async function vespLand(s: Surface): Promise<LandLike> {
  const height = s.height, mt = vespMats(s.w.layers), cave = new Cavern(s); await cave.load();
  const big = await kit('verock', mt, { pill_a: { d: [46, 190], shade: 2 }, pill_b: { d: [40, 170], shade: 2 }, pill_c: { d: [54, 230], shade: 2 }, col_a: { d: [60, 260], shade: 2 }, col_b: { d: [40, 160], shade: 2 }, horn: { d: [70, 300], shade: 2 }, slab_a: { d: [40, 170], shade: 2 } });
  const mid = await kit('verock', mt, { slab_a: { d: [24, 90], shade: 1 }, boul_a: { d: [12, 44], shade: 1 }, boul_b: { d: [12, 44], shade: 1 }, round_a: { d: [12, 44], shade: 1 }, col_b: { d: [24, 90], shade: 1 }, pill_b: { d: [24, 90], shade: 1 }, fang_b: { d: [14, 50], shade: 1 } });
  const low = await kit('verock', mt, { boul_a: { d: [7, 22], shade: 1 }, boul_b: { d: [7, 22], shade: 1 }, round_b: { d: [7, 22], shade: 1 } });
  const BK = Object.values(big), bi = Object.fromEntries(BK.map((k, i) => [k.n, i])) as Record<string, number>, S = (k: string, sc: number, o: Partial<Seed> = {}): Seed | null => k in bi ? { k: bi[k], s: sc, ...o } : null; type Put = Seed & { x: number; z: number }; const fixed: Put[] = [], put = (k: string, x: number, z: number, sc: number, yaw: number, o: Partial<Seed> = {}) => { const q = S(k, sc, { yaw, sink: .6, ...o }); if (q) fixed.push({ ...q, x, z }); };
  /* the way in through the east goes between two horns; two more look over the southern stair */ put('horn', 224, -431, 1.25, 2.2, { sink: 1 }); put('horn', 226, -386, 1.1, 3.9, { sink: 1 }); put('horn', 24, -181, .8, 5.6, { sink: 1 }); put('horn', 57, -180, .72, 3.6, { sink: 1 });
  /* the great ones of the Hollow Field stand by the way, so that one walks between them */ [[330, -52, 1.9, 'pill_a'], [368, -96, 2.4, 'pill_c'], [392, -56, 1.7, 'pill_a'], [418, -112, 2.1, 'pill_a'], [428, -64, 2.7, 'pill_c'], [446, -48, 1.8, 'pill_a'], [452, -82, 1.5, 'pill_b'], [470, -118, 2.3, 'pill_c'], [478, -70, 2.0, 'pill_a'], [404, -30, 2.2, 'pill_c'], [512, -70, 2.5, 'pill_a'], [526, -112, 1.8, 'pill_c'], [386, -132, 1.6, 'pill_a'], [548, -66, 2.0, 'pill_c']].forEach(([x, z, k, n], i) => put(n as string, x as number, z as number, k as number, i * 2.4, { sink: .3 }));
  /* heads of columns crown the edge of the Drum */ for (let i = 0; i < 150; i++) { const a = i / 150 * Math.PI * 2, u = frac(Math.sin(i * 12.9) * 4375.5); let r = 60, x = 0, z = 0; for (; r < 230; r += 2) { x = 80 + Math.cos(a) * r; z = -332 + Math.sin(a) * r; if (drum(x, z) > -3) break; } if (u < .22 || clear(x, z) < 6 || hole(x, z, 6)) continue; put(u < .62 ? 'col_a' : 'col_b', x - Math.cos(a) * 3, z - Math.sin(a) * 3, .55 + u * .55, u * 40, { sink: 3.4 }); }
  const spires = new Field({
    name: 'spires', kinds: BK, bed: 160, step: 11, range: 1500, height, thin: false, fixed, caps: 900, budget: 2.4, grow: (x, z, a, b) => {
      const r = region(x, z), c = clear(x, z); if (c < 7) return null; const h = land(x, z), sl = Math.hypot(land(x + 3, z) - h, land(x, z + 3) - h) / 3;
      /* THE HOLLOW FIELD: pale pillars as high as a house, in groups, all of them with a waist and a head */ if (r.pale > .35) { const cl = n2(x / 46 + 3, z / 46) + .4 * n2(x / 19, z / 19 + 2), p = (.20 + .55 * smooth(-.12, .30, cl)) * smooth(.35, .75, r.pale); if (a > p || sl > .55) return null; const g = frac(b * 29.7), sz = .42 + .55 * g + .95 * g * g * smooth(-.1, .3, cl); return S(b < .56 ? 'pill_a' : b < .82 ? 'pill_c' : 'pill_b', sz, { sink: .25, lean: .3, yaw: frac(b * 7.3) * 6.283 }); }
      if (r.lane > .02 && r.lane < .9 && a < .55 && r.ld > 1.5) return S(b < .5 ? 'col_a' : 'col_b', .32 + frac(b * 9) * .45, { sink: 2.2, lean: .3 }); if (r.lane > .5 || r.dd < 10 && r.dd > -7) return a < .10 && r.lane < .1 ? S('slab_a', .5 + b * .8, { sink: .3, lean: .8 }) : null;
      if (sl > .75 && a < .42) return S(b < .6 ? 'col_a' : 'col_b', .30 + frac(b * 9) * .55, { sink: 2.4, lean: .25 }); if (r.rows > .4) return a < .02 ? S('horn', .22 + b * .25, { sink: .8 }) : a > .975 ? S('slab_a', .5 + b * .7, { sink: .3, lean: .8 }) : null;
      const cl = n2(x / 120 + 7, z / 120); if (cl > .16 && a < .10) return S('col_b', .5 + frac(b * 11) * .9, { sink: .9, lean: .4 }); if (a < .004) return S('horn', .30 + b * .5, { sink: 1 }); if (a > .990) return S('slab_a', .6 + b * .9, { sink: .35, lean: .8 }); if (r.far > .2 && a < .05) return S('col_a', .8 + b, { sink: 1.5 }); return null;
    }
  });
  const MK = [mid.slab_a, mid.boul_a, mid.boul_b, mid.round_a, mid.col_b, mid.pill_b, mid.fang_b].filter(Boolean), foot = (x: number, z: number) => { let k = 0; spires.each(x, z, 40, (q, X, _y, Z, sc) => { const d = Math.hypot(X - x, Z - z) / (q.r * sc); k = Math.max(k, smooth(2.0, .8, d)); }); return k; };
  const blocks = new Field({
    name: 'blocks', kinds: MK, bed: 48, step: 4.2, range: 290, height, caps: 1300, budget: 1.6, grow: (x, z, a, b) => {
      const r = region(x, z), c = clear(x, z); if (c < 1.2) return null; const h = land(x, z), e = 1.5, ny = 1 / Math.hypot(1, (land(x + e, z) - h) / e, (land(x, z + e) - h) / e); if (ny < .72 || hole(x, z, 3)) return null; cover(x, z, h, ny, W4); const ro = W4[1], pa = W4[2], f = foot(x, z), q = frac(b * 13.7);
      if (r.pale > .3) { if (f > .1 && a < f * .30) return { k: 5, s: .06 + q * .13, lean: .9, sink: .2 }; if (a > .982) return { k: 5, s: .10 + q * .16, lean: .9, sink: .15 }; if (pa > .4 && a < .016) return { k: 6, s: .3 + q * .5, sink: .1, lean: .6 }; return null; }
      if (f > .1 && a < f * .36) return { k: b < .3 ? 0 : b < .68 ? 1 : 2, s: b < .3 ? .12 + q * .28 : .22 + q * q * 1.1, lean: .7, sink: .25 }; if (r.lane > .3) return a < .09 ? { k: b < .55 ? 3 : 1, s: .2 + q * q * .8, lean: .6, sink: .25 } : null; if (r.dd > -2 && r.dd < 20 && a < .22 * smooth(20, 4, r.dd)) return { k: b < .22 ? 0 : b < .4 ? 4 : b < .72 ? 1 : 2, s: b < .22 ? .14 + q * .26 : b < .4 ? .12 + q * .24 : .3 + q * q * 1.3, lean: .7, sink: .25 };
      if (ro > .5 && a < .10) return { k: b < .5 ? 1 : 2, s: .3 + q * q * 1.1, lean: .4, sink: .3 }; if (a > .966) return { k: b < .22 ? 0 : b < .6 ? 1 : 2, s: b < .22 ? .10 + q * .2 : .14 + q * .45, lean: .8, sink: .28 }; return null;
    }
  });
  const grit = new Field({
    name: 'grit', kinds: [low.boul_a, low.boul_b, low.round_b].filter(Boolean), bed: 13, step: .92, range: 50, height, caps: 2600, budget: 1.6, grow: (x, z, a, b) => { const h = land(x, z), e = .6, ny = 1 / Math.hypot(1, (land(x + e, z) - h) / e, (land(x, z + e) - h) / e); if (ny < .74 || hole(x, z, 2)) return null; cover(x, z, h, ny, W4); const as = W4[0], g = n2(x / 7.5 + 2, z / 7.5), q = frac(b * 13.7), c = clear(x, z); if (c < -4 && a > .05) return null; if (a > .90 - .15 * g + .07 * as) return { k: b < .45 ? 0 : b < .85 ? 1 : 2, s: .018 + q * q * .085 + (b > .96 ? .1 : 0), lean: .8, sink: .3 }; return null; }
  });
  const F = [spires, blocks, grit]; F.forEach(f => s.root.add(f.group)); for (let i = 0; i < 40 && !spires.grow(s.focus, 24); i++) await new Promise(r => setTimeout(r));
  const haze = new Dust(s, ASH), fumes = new Fumes(s, { up: 46, wide: 11, tint: [.92, .74, .70], dens: .72 }); let who: Player | null = null; const mouths: [number, number, number][] = [], at = new THREE.Vector3(), D = new THREE.Vector3(), W = new THREE.Vector3(); let vt = 0;
  /* the cones of the Cinder Rows smoke, and one mouth on top of the Drum over the crack in the Nave */ const VENTS: [number, number][] = []; for (let u = -8; u <= 8; u++) for (let v = -14; v <= 6; v++) { /* where the rows cross: worked out backwards from the shape of the land */ const U = u * 86, X = v * 47, x = (U * .42 + X * .91), z = (-U * .91 + X * .42); if (Math.hypot(x + 690, z + 250) < 330) VENTS.push([x, z]); } VENTS.push([48, -290], [214, -402]);
  const kera = settle(s, cave, mt.VEASH, {}, () => [{ f: spires, r: (_n: string, k: number) => .62 * k * 1.5 }, { f: blocks, r: (n: string, k: number) => /^boul|^round|^slab/.test(n) && k > .35 ? k * .8 : 0 }]), px = new THREE.Vector3(1e9, 0, 0), right = new THREE.Vector3(), lit = new THREE.Color();
  const L_: LandLike = {
    kera, herd: kera.herd, env: kera.env, holds,
    cave, spires, blocks, grit, haze, giants: spires, shrubs: blocks, meadow: grit, vents: VENTS, work: null as any, posts: null as any, herds: null as any,
    open: async (g: any) => { const { VespWork } = await import('./vespwork'); return new VespWork(g, s, haze, cave, kera); },
    update(dt, cam, _yaw, p: Player) {
      const on = p.space === s.space; at.copy(on ? p.pos : cam); D.set(0, 0, -1).applyQuaternion(s.e.cam.quaternion); cave.update(dt, cam); const deep = cave.in, under = deep > .6;
      /* the eye gets used to the dark, and to the light again */ VESPERA.grade![0] = lerp(.60, 1.02, deep); VESPERA.grade![3] = lerp(.15, .21, deep);
      VE.uHot.value = .55 + .25 * Math.sin(G.uTime.value * .11) + .20 * Math.sin(G.uTime.value * .037 + 2); VE.uAsh.value = haze.k;
      const high = cam.y - height(cam.x, cam.z), half = Math.atan(Math.tan(s.e.cam.fov * Math.PI / 360) * s.e.cam.aspect), shut = deep > .985 && !DOORS.some(q => Math.hypot(cam.x - q.x, cam.z - q.z) < 130) /* near a mouth one looks out over the land, however dark it is where one stands */; spires.group.visible = high < 1.6e4 && !shut; blocks.group.visible = high < 420 && !shut; grit.group.visible = high < 60 && !under; if (spires.group.visible) spires.update(cam, D, half); if (blocks.group.visible) blocks.update(cam, D, half); if (grit.group.visible) grit.update(cam, D, half); if (s.terrain) s.terrain.group.visible = !shut;
      const gy = height(cam.x, cam.z), roof = on ? Math.max(deep, L_.posts?.ready ? L_.posts.shut(p.pos) : 0) : 0; haze.update(dt, cam, under ? -1e4 : gy, roof, on); who = p; if (on && roof < .5) haze.lean(p.wind); else p.wind.set(0, 0, 0);
      if ((vt -= dt) < 0) { vt = 1.2; mouths.length = 0; if (high < 1400 && !shut) for (const [x, z] of VENTS) if (Math.hypot(x - cam.x, z - cam.z) < 520) mouths.push([x, height(x, z) + .5, z]); mouths.sort((a, b) => Math.hypot(a[0] - cam.x, a[2] - cam.z) - Math.hypot(b[0] - cam.x, b[2] - cam.z)); fumes.at(mouths); } fumes.pts.visible &&= !shut; fumes.update(dt, W.copy(haze.dir).multiplyScalar(.35 + haze.speed * .10)); { /* what the animals are told: where one is, how one walks, what one carries */ const E = kera.env; E.t += dt; E.cam.copy(cam); E.look.copy(D); E.on = on; E.storm = haze.k; if (on) { E.me = p.pos; E.crouch = p.h < 1.4; const m = Math.hypot(p.pos.x - px.x, p.pos.z - px.z) / Math.max(dt, .001); E.mv = m > 60 ? 0 : damp(E.mv, m, 9, dt); E.still = E.mv < .15 ? E.still + dt : 0; px.copy(p.pos); } else { E.me = E.cam; E.mv = 0; E.still = 0; } E.loud.k = Math.max(0, E.loud.k - dt * .6); voice.dry = 1; voice.ear.copy(cam); voice.right.copy(right.set(1, 0, 0).applyQuaternion(s.e.cam.quaternion)); if (high < 420 || under) { kera.herd.update(dt, E); kera.rite.update(dt, E, kera.herd, kera); } kera.update(dt); lit.setRGB(.20, .075, .055).multiplyScalar(lerp(1, .55, deep)); kera.fx.update(dt, lit); } L_.work?.update(dt); if (high < 400 && !shut) { spires.solids(s.space, at, 26); blocks.solids(s.space, at, 9); }
    },
    dispose() { L_.work?.dispose(); kera.herd.dispose(); kera.dispose(); haze.dispose(); fumes.dispose(); who?.wind.set(0, 0, 0); F.forEach(f => f.dispose()); cave.dispose(); }
  };
  void clamp; return L_;
}
