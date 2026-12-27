import * as THREE from 'three';
import { G, clamp, smooth } from '../../core/globals';
import { n2, fbm } from '../../core/terrain';
import type { Surface, LandLike } from '../../space/surface';
import type { Player } from '../../core/player';
import { Field, type Kind, type Seed } from './field';
import { kit } from './flora';
import { cinderMats } from './cindermats';
import { Brine, sheet } from './brine';
import { CI } from './cindervale';
import { land, region, cover, levelAt, FLATS, STATION, POSTS2, RINGS, riftZ, wayD, BRINE, RIFT_Y } from './cindermap';
import { Dust } from './dust';
import { Fumes } from './fumes';
/** Everything that stands on the face of Cindervale, put together when the world is entered. Nothing here is alive */
const W4 = new Float32Array(4), frac = (x: number) => x - Math.floor(x), H = Math.PI / 2;
/** distance to the nearest place kept free: landing flats, the station, viewpoints */
const clear = (x: number, z: number) => { let d = Math.hypot(x - STATION.x, z - STATION.z) - STATION.r; for (const f of FLATS) d = Math.min(d, Math.hypot(x - f.x, z - f.z) - f.r); for (const f of POSTS2) d = Math.min(d, Math.hypot(x - f.x, z - f.z) - 5); return Math.min(d, wayD(x, z) - 1.6); };
/** the view from the landing place to the suns is kept as it was found: a horn on the left, a beak on the right, and the double peak in the light */
const VIEW: [string, number, number, number, number, number?][] = [['horn_a', -131, 41, 1.0, H], ['horn_b', -254, 9, 1.16, H], ['horn_c', -148, -44, 1, H], ['horn_f', -372, 48, .72, H + .3], ['horn_d', -384, -60, .62, H], ['horn_f', -352, -76, .42, 1.1], ['horn_d', -330, 70, .45, 2.2], ['horn_e', -430, 96, .60, H + .5], ['horn_d', -455, -30, .55, .3], ['horn_f', -236, -83, .34, 2.4], ['horn_e', -420, -128, .66, H - .4]];
const inView = (x: number, z: number) => x < -20 && x > -470 && Math.abs(z) < 34 + (-x) * .36;
/** cold air that comes over from the night side when enough of it has piled up */
const GUST = { calm: [380, 760] as [number, number], warn: 32, last: [85, 150] as [number, number], fog: [.021, .0118] as [number, number], wind: [2.6, 26] as [number, number], push: 3.4, sky: .85, grain: { n: 2400, s: [.006, .034] as [number, number], long: 16, c: ['c8837a', 'a35a55', 'e0b0a0'] as [string, string, string], rest: .10, fall: .10 }, roll: { rest: .10, full: .95, s: [4, 13] as [number, number], tint: [1.10, .92, .88] as [number, number, number], h: 2.4 }, from: Math.PI, snd: .62 };
const SALT: [number, number, number] = [.50, .40, .375];
/** the land as the brine shows it: the walls of the rift for the lake down there, and all that rises round the flats for the pools on them */
function walls(base: number, mu: any) {
  const row = (P: number[], C: number[], x: number, z: number, e: number) => { const h = land(x, z), ny = 1 / Math.hypot(1, (land(x + e, z) - h) / e, (land(x, z + e) - h) / e); cover(x, z, h, ny, W4); const o = Math.max(0, 1 - W4[0] - W4[1] - W4[2] - W4[3]); P.push(x, h - base, z); const u = lit(x, h, z); for (let k = 0; k < 3; k++) C.push([.028, .025, .030][k] * W4[0] + [.082, .066, .066][k] * W4[1] + [.52, .42, .40][k] * W4[2] + [.105, .072, .064][k] * W4[3] + [.092, .060, .053][k] * o); L.push(u); }; const L: number[] = []; /* the suns hang low in the west for ever: does the land before it leave them in sight of this place */ const lit = (x: number, h: number, z: number) => { let k = 1; for (const d of [14, 40, 100, 240, 520, 1000]) k = Math.min(k, 1 - (land(x - d, z) - h - d * .10) / (d * .10)); return Math.max(0, Math.min(1, k)); };
  const D = [12, 26, 38]; for (let d = 48; d < 176; d += 7) D.push(d); D.push(190, 220, 262, 320); const Q = [...D.slice().reverse().map(d => -d), 0, ...D], P: number[] = [], C: number[] = []; for (let x = -1980; x <= 2010; x += 21) { const z = riftZ(x); for (const d of Q) row(P, C, x, z + d, 3); }
  const A = 180, R = 52, P2: number[] = [], C2: number[] = []; for (let j = 0; j <= R; j++) { const r = 130 * Math.pow(5400 / 130, j / R); for (let i = 0; i < A; i++) { const a = i / A * Math.PI * 2; row(P2, C2, Math.cos(a) * r, Math.sin(a) * r, Math.max(2, r * .012)); } }
  return [sheet(P, C, Q.length, mu, { second: CI, level: RIFT_Y, low: .5, lit: L.slice(0, P.length / 3) }), sheet(P2, C2, A, mu, { second: CI, level: BRINE, round: true, lit: L.slice(P.length / 3) })];
}
export async function cinderLand(s: Surface): Promise<LandLike> {
  const height = s.height, mt = cinderMats(s.w.layers), brine = new Brine(s); CI.uLv.value.set(BRINE - s.base, RIFT_Y - s.base);
  const big = await kit('cirock', mt, { horn_a: { d: [85, 380], shade: 2 }, horn_b: { d: [100, 440], shade: 2 }, horn_c: { d: [80, 340], shade: 2 }, horn_d: { d: [62, 260], shade: 2 }, horn_e: { d: [70, 320], shade: 2 }, horn_f: { d: [60, 260], shade: 2 }, arch_a: { d: [90, 420], shade: 2 }, crag_a: { d: [110, 520], shade: 2 }, vent_a: { d: [26, 120], shade: 2 }, vent_b: { d: [22, 100], shade: 2 }, salt_c: { d: [30, 130], shade: 2 }, slab_a: { d: [30, 130], shade: 2 } });
  const mid = await kit('cirock', mt, { slab_a: { d: [24, 90], shade: 1 }, boul_a: { d: [12, 44], shade: 1 }, boul_b: { d: [12, 44], shade: 1 }, pane_a: { d: [16, 60], shade: 1 }, pane_c: { d: [24, 90], shade: 1 }, salt_a: { d: [16, 64], shade: 1 }, horn_f: { d: [40, 180], shade: 1 } });
  const low = await kit('cirock', mt, { boul_a: { d: [7, 22], shade: 1 }, boul_b: { d: [7, 22], shade: 1 }, pane_b: { d: [9, 26], shade: 1 }, salt_b: { d: [9, 28], shade: 1 } });
  /* ---- the needles, the walls of the escarpment, the chimneys */
  const BK = Object.values(big), bi = Object.fromEntries(BK.map((k, i) => [k.n, i])) as Record<string, number>, S = (k: string, sc: number, o: Partial<Seed> = {}): Seed | null => k in bi ? { k: bi[k], s: sc, ...o } : null; type Put = Seed & { x: number; z: number }; const fixed: Put[] = []; const put = (k: string, x: number, z: number, sc: number, yaw: number, o: Partial<Seed> = {}) => { const q = S(k, sc, { yaw, sink: .6, ...o }); if (q) fixed.push({ ...q, x, z }); };
  for (const [k, x, z, sc, yaw] of VIEW) put(k, x, z, sc, yaw); /* the Needle's Eye, set so that the suns look through it from the station */ put('arch_a', STATION.x - 118, STATION.z + 6, 1, H, { sink: 1 }); put('arch_a', -1460, -420, 1.25, H - .5, { sink: 1 });
  /* walls: where a riser of the escarpment begins, a length of torn rock stands before it */ for (let i = 0; i < 3; i++) for (let z = -1650; z < 1000; z += 78 + 9 * i) { let px = 0; region(840, z); for (let x = 850; x < 1900; x += 7) { const h = land(x, z), e = land(x + 7, z); if (e - h > 3.2 && h > [-1, 34, 92][i] && h < [22, 72, 138][i]) { px = x; break; } } if (!px || region(px, z).scarp < .6 || region(px, z).rift > .1 || clear(px, z) < 45) continue; const u = frac(Math.sin(z * 12.9 + i * 7) * 4375.5); if (u < .16) continue; put('crag_a', px + 9, z, .62 + u * .55, -H + (u - .5) * .5, { sink: 4 + u * 5 }); }
  for (const [x, z, r, is] of RINGS) if (is > .45) put('vent_b', x + r * .03, z, .8 + is * .6, r, { sink: .2 });
  const spires = new Field({
    name: 'spires', kinds: BK, bed: 200, step: 31, range: 1750, height, thin: false, fixed, caps: 900, budget: 2.4, grow: (x, z, a, b) => {
      const r = region(x, z), c = clear(x, z); if (c < 26 || inView(x, z)) return null; const h = land(x, z), L = h - levelAt(x, z), wall = Math.hypot(land(x + 4, z) - h, land(x, z + 4) - h) > 4.4, cl = n2(x / 190 + 3, z / 150) + .35 * n2(x / 70, z / 70 + 2);
      if (r.vent > .35) { if (a < .24) return S('vent_a', .7 + frac(b * 13) * .9, { sink: .1 }); if (a < .52) return S('vent_b', .6 + frac(b * 17) * 1.1, { sink: .1 }); return null; }
      if (r.rift > .5) { if (r.d < 100 && a < .30) return S('salt_c', .5 + frac(b * 13) * 1.05, { sink: .3, lean: .7 }); if (r.d > 150 && a > .95) return S('slab_a', .8 + b, { sink: .3, lean: .8 }); return null; }
      if (r.needle > .45 && Math.hypot(x - STATION.x + 60, z - STATION.z) > 74) { const p = .10 + .62 * smooth(-.02, .36, cl) * r.needle; if (a > p || c < 30) return null; const g = frac(b * 29.7), k = b < .16 ? 'horn_a' : b < .24 ? 'horn_b' : b < .37 ? 'horn_c' : b < .62 ? 'horn_d' : b < .79 ? 'horn_e' : 'horn_f'; const sz = .20 + .30 * frac(b * 53.1) + .78 * g * g * g + .28 * smooth(.2, .5, cl); return S(k, k === 'horn_b' ? sz * .8 : sz, { sink: .8, yaw: frac(b * 7.3) * 6.283 }); }
      if (r.scarp > .5) { if (r.up > .9 && a < .018) return S(b < .5 ? 'horn_f' : 'horn_e', .3 + frac(b * 9) * .4, { sink: .8 }); if (a > .975 && !wall) return S('slab_a', .8 + b, { sink: .3, lean: .8 }); return null; }
      if (r.ring > .4) return null; if (a < .012 && L > .5) return S(b < .5 ? 'horn_f' : 'horn_d', .22 + frac(b * 9) * .4, { sink: .8 }); if (a > .972) return S('slab_a', .7 + b * 1.1, { sink: .35, lean: .8 }); return null;
    }
  });
  /* ---- what has fallen from them: slabs, blocks, panes of red glass on edge, blades of selenite */
  const MK = [mid.slab_a, mid.boul_a, mid.boul_b, mid.pane_a, mid.pane_c, mid.salt_a, mid.horn_f].filter(Boolean), foot = (x: number, z: number) => { let k = 0; spires.each(x, z, 46, (q, X, _y, Z, sc) => { if (/^salt|^vent/.test(q.n)) return; const d = Math.hypot(X - x, Z - z) / (q.r * sc); k = Math.max(k, smooth(2.0, .8, d)); }); return k; };
  const blocks = new Field({
    name: 'blocks', kinds: MK, bed: 48, step: 4.6, range: 300, height, caps: 1300, budget: 1.6, grow: (x, z, a, b) => {
      const r = region(x, z), c = clear(x, z); if (c < 2) return null; const h = land(x, z), L = h - levelAt(x, z), e = 1.5, ny = 1 / Math.hypot(1, (land(x + e, z) - h) / e, (land(x, z + e) - h) / e); cover(x, z, h, ny, W4); if (ny < .70) return null; /* nothing loose lies on a wall */ const gl = W4[0], ro = W4[1], sa = W4[2], f = foot(x, z), g = n2(x / 31 + 1, z / 31 + 6), q = frac(b * 13.7);
      if (L < -.35) return null; if (r.vent > .3) return a < .05 ? { k: 2, s: .3 + q * .5, lean: .5, sink: .2 } : null; if (f > .1 && a < f * .34) return { k: b < .34 ? 0 : b < .7 ? 1 : 2, s: (b < .34 ? .16 + q * .34 : .25 + q * q * 1.15), lean: .7, sink: .25 };
      if (ro > .5 && a < .10) return { k: b < .5 ? 1 : 2, s: .3 + q * q * 1.1, lean: .4, sink: .3 }; if (gl > .45 && L > .1) { if (a < .055 + .13 * Math.max(0, g)) return { k: 3, s: .35 + q * .8, sink: .05, lean: .6 }; if (a > .987) return { k: 4, s: .5 + q * .7, sink: .1, lean: .5 }; }
      if (sa > .5) { if (r.rift > .5 && a < .16 + .2 * Math.max(0, g)) return { k: 5, s: .5 + q * 1.1, sink: .04, lean: .9 }; if (a < .02) return { k: 5, s: .25 + q * .4, sink: .04, lean: .9 }; } if (a > .985 && L > .2 && MK[6]) return { k: 6, s: .045 + q * .10, sink: 2, lean: .4 }; if (a > .955) return { k: b < .3 ? 0 : b < .65 ? 1 : 2, s: b < .3 ? .12 + q * .2 : .14 + q * .4, lean: .8, sink: .25 }; return null;
    }
  });
  const grit = new Field({
    name: 'grit', kinds: [low.boul_a, low.boul_b, low.pane_b, low.salt_b], bed: 13, step: .92, range: 52, height, caps: 2600, budget: 1.6, grow: (x, z, a, b) => {
      const h = land(x, z), L = h - levelAt(x, z); if (L < -.2) return null; const e = .6, ny = 1 / Math.hypot(1, (land(x + e, z) - h) / e, (land(x, z + e) - h) / e); cover(x, z, h, ny, W4); if (ny < .74) return null; const gl = W4[0], sa = W4[2], as = W4[3], g = n2(x / 7.5 + 2, z / 7.5), q = frac(b * 13.7), c = clear(x, z); if (c < -6 && a > .06) return null;
      if (sa > .45) { if (a < .10 + .22 * g) return { k: 3, s: .22 + q * q * .9, lean: .9, sink: .02 }; return a > .985 ? { k: 1, s: .03 + q * .06, sink: .2 } : null; } if (gl > .5 && a < .05 + .14 * g) return { k: 2, s: .16 + q * q * .62, lean: .7, sink: .05 }; if (a > .88 - .15 * g - .25 * as) return { k: b < .5 ? 0 : 1, s: .018 + q * q * .085 + (b > .96 ? .1 : 0), lean: .8, sink: .3 }; return null;
    }
  });
  brine.twin(spires); /* salt is as pale down there as up here */ brine.twin(spires, /^salt/, SALT); brine.twin(blocks, /^salt/, SALT); for (const m of walls(s.base, brine.mu)) { brine.scene.add(m); brine.still.push(m); } s.e.before = (r, c) => brine.mirror(r, c); const F = [spires, blocks, grit]; F.forEach(f => s.root.add(f.group)); for (let i = 0; i < 40 && !spires.grow(s.focus, 24); i++) await new Promise(r => setTimeout(r));
  s.space.water = q => { const y = brine.level(q.x, q.z); return y > -1e8 && q.y < y + 3 ? y : -1e9; }; const at = new THREE.Vector3(), D = new THREE.Vector3();
  const haze = new Dust(s, GUST), fumes = new Fumes(s, { up: 34, wide: 9, tint: [1.02, .98, .92], dens: .62 }); let vt = 0, who: Player | null = null; const mouths: [number, number, number, number][] = [], ME = new THREE.Vector3();
  const L_: LandLike = {
    brine, spires, blocks, grit, haze, giants: spires, shrubs: blocks, meadow: grit, pools: brine, work: null as any, posts: null as any, /** instruments and jobs, once there is somebody to do them */ open: async (g: any) => { const { CinderWork } = await import('./cinderwork'); return new CinderWork(g, s, haze, () => mouths); },
    update(dt, cam, _yaw, p: Player) {
      const on = p.space === s.space; at.copy(on ? p.pos : cam); CI.uLt.value += dt; /* the puffs hang high up in the haze: from below one hardly sees them */ s.sky.cover = .23 * smooth(300, 2600, s.sky.camH); D.set(0, 0, -1).applyQuaternion(s.e.cam.quaternion);
      const high = cam.y - height(cam.x, cam.z), half = Math.atan(Math.tan(s.e.cam.fov * Math.PI / 360) * s.e.cam.aspect); spires.group.visible = high < 1.6e4; blocks.group.visible = high < 420; grit.group.visible = high < 60; if (spires.group.visible) spires.update(cam, D, half); if (blocks.group.visible) blocks.update(cam, D, half); if (grit.group.visible) grit.update(cam, D, half);
      const gy = height(cam.x, cam.z); haze.update(dt, cam, gy, on && L_.posts?.ready ? L_.posts.shut(p.pos) : 0, on); CI.uGu.value = haze.k; who = p; if (on) haze.lean(p.wind); else p.wind.set(0, 0, 0); if ((vt -= dt) < 0) { vt = 1.2; mouths.length = 0; if (high < 900) spires.each(cam.x, cam.z, 460, (k, x, y, z, sc) => { if (k.n.startsWith('vent')) mouths.push([x, y + k.h * sc * .90, z, k.r * sc * .55]); }); mouths.sort((a, b) => Math.hypot(a[0] - cam.x, a[2] - cam.z) - Math.hypot(b[0] - cam.x, b[2] - cam.z)); fumes.at(mouths.map(m => [m[0], m[1], m[2]])); } fumes.update(dt, ME.copy(haze.dir).multiplyScalar(.35 + haze.speed * .10)); L_.work?.update(dt);
      const wet = brine.level(at.x, at.z); brine.update(dt, at, on && at.y < wet && at.y > wet - 1.5, CI.uGu.value); { const L = s.sky.cor.cB.value; CI.uB.value.set(L.x, L.y, L.z); CI.uBc.value.copy(s.sky.sunColor).multiplyScalar(L.w * smooth(-.02, .06, L.y)); }
      if (high < 400) { spires.solids(s.space, at, 30); blocks.solids(s.space, at, 9); }
    },
    dispose() { L_.work?.dispose(); haze.dispose(); fumes.dispose(); who?.wind.set(0, 0, 0); s.e.before = null; F.forEach(f => f.dispose()); brine.dispose(); }
  };
  void G; void clamp; void fbm; void riftZ; return L_;
}
export type { Kind };
