import * as THREE from 'three';
import { G, clamp, smooth, damp, lerp } from '../../core/globals';
import { model, type Model } from '../../core/assets';
import { Probe } from '../../core/assets';
import { Reef } from './reef';
import { CloudLife } from './cloudlife';
import { CloudFloor } from './cloudfloor';
import type { Surface, LandLike } from '../../space/surface';
import type { Player } from '../../core/player';
import type { Mover } from '../../core/physics';
import { sites, standAt } from '../../space/sim';
import { audio } from '../../core/audio';
import { AIR0, AIR1, GRADE_, SERENARA } from './serenara';
import { OFF, DECK, LANE, HELD_R, bed, held } from './seramap';
import { Swell } from './swell';
import { SeaWater } from './seawater';
import { Cumuli, SKY_U } from './cumuli';
import { DarkDoor } from './door';
import { Under } from './under';
import { Wake, Spray } from './wake';
import type { Petrel } from './petrel';
/** Everything on Serenara that does not think: the sea and the platform in it, the sky and the door, the cloud and the haven on it */
type V3 = THREE.Vector3; const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0), _q = new THREE.Quaternion(), _e = new THREE.Euler();
/** the foot of the gangway hangs here, and the dock swims there (game axes) */
export const HINGE = V(1.75, 4.0, 19.55), DOCK = V(3.0, .95, 30.95), SHAFT = { x: 21.5, z: 5.5, top: 12.4, low: -11.2, r: 1.42 };
export class SeraLand implements LandLike {
  [k: string]: any;
  swell = new Swell(); sea: SeaWater; cum: Cumuli; door = new DarkDoor(); under: Under; /** 0 the sea, 1 the cloud */ side = 0; deck!: Model; haven!: Model; craftM!: Model; part: Record<string, THREE.Object3D> = {}; movers: Record<string, Mover> = {}; buoys: { o: THREE.Object3D; x: number; z: number; lane: number; m?: Mover }[] = []; /** where the lift stands: 0 up, 1 down; where it is going */ lift = 0; liftTo = 0; liftV = 0; /** the wind: m/s and where to */ wind = 6; dir = V(.35, 0, -.94).normalize(); /** the eye is under the water */ wet = false; /** how deep, metres */ deep = 0; work: any = null; /** the water that remembers what has gone through it, and what is thrown up */ wake = new Wake(); spray = new Spray(); /** PETREL */ boat: Petrel | null = null; /** something else that stirs the water just now */ stir: V3 | null = null; private again = 0; private tide = { dock: 0, r: 0, p: 0 }; private first = true; private lamps: { l: any; k: number; side: number }[] = []; private t = 0; /** 1 while the sky of the other side is being painted for the first time */ private paint = 0;
  /** the gardens under the platform */ reef: Reef | null = null; /** who lives over the cloud */ life: CloudLife | null = null; /** the face of the cloud */ face: CloudFloor | null = null; get herd() { return this.side ? this.life?.herd : undefined; }
  constructor(public s: Surface) { this.sea = new SeaWater(s.e, this.swell); this.cum = new Cumuli(s.sky); this.under = new Under(this.sea); }
  async load() {
    this.reef = new Reef(this.s, this); const s = this.s, room = (n: string) => /^D_(lab|below|lift)/.test(n) || /^A_lab/.test(n); const [d, c, h] = await Promise.all([model('seradeck', { probe: n => room(n) ? new Probe(.42, .40, .36) : null, indoor: n => /^D_lab/.test(n) }), model('seracraft', {}), model('serahaven', {})]); this.deck = d; this.craftM = c; this.haven = h;
    h.root.position.z = OFF; for (const m of [d, c, h]) { s.root.add(m.root); m.root.updateMatrixWorld(true); } const N = this.part; for (const m of [d, c, h]) for (const [n, o] of Object.entries(m.nodes)) if (/^[A-Z]_/.test(n)) N[n] = o;
    const col = (m: Model, n: string) => m.cols.filter(o => o.name === n || o.parent?.name === n || o.name.startsWith(n + '_')); s.space.addStatic(col(d, 'COL_deck'), 'deck'); s.space.addStatic([...col(h, 'COL_haven')], 'haven');
    const mv = (n: string, c0: THREE.Mesh[]) => { if (N[n] && c0.length) this.movers[n] = s.space.addMoverMesh(N[n], c0); else console.warn('serenara: no', n); }; mv('D_dock', col(d, 'COL_dock')); mv('D_gang', col(d, 'COL_gang')); mv('D_lift', col(d, 'COL_lift'));
    /* the hook hangs from its boom */ if (N.D_hook && N.D_boom) { N.D_boom.add(N.D_hook); N.D_hook.position.set(0, 3.6, 14.05); }
    /* buoys: one of each is in the kit; the lane has seven pairs */ const lane = N.B_lane, wave = N.B_wave, bc = col(d, 'COL_buoy'); if (lane && wave) {
      const put = (src: THREE.Object3D, x: number, z: number, k: number) => { const o = src.clone(true); o.position.set(x, 0, z); s.root.add(o); const b = { o, x, z, lane: k } as SeraLand['buoys'][number]; this.buoys.push(b); return b; };
      const P = [[34, -52], ...LANE] as [number, number][]; P.forEach(([x, z], i) => { const a = P[Math.max(0, i - 1)], b = P[Math.min(P.length - 1, i + 1)], dx = b[0] - a[0], dz = b[1] - a[1], l = Math.hypot(dx, dz), w = i === 0 ? 13 : 17 + i * 2.2; for (const q of [-1, 1]) put(lane, x - dz / l * w * q, z + dx / l * w * q, i); }); for (const [x, z] of [[-96, 118], [188, 96], [-150, -186]]) put(wave, x, z, -1); void bc; lane.visible = wave.visible = false;
    }
    /* the posts that hold the cloud, and the look-out at its edge */ { const post = N.Q_post, look = N.Q_look; if (post) { for (let i = 0; i < 9; i++) { const a = i / 9 * 6.283 + .35, x = Math.cos(a) * 104, z = Math.sin(a) * 104; const o = i ? post.clone(true) : post; o.position.set(x, held(x, z) - .05, z); o.rotation.y = -a; if (i) h.root.add(o); (this.stakes ||= []).push(o); } const pc = col(h, 'COL_post'); for (const o of this.stakes) { const m = pc[0]?.clone(); if (!m) continue; m.position.copy(o.position); m.quaternion.copy(o.quaternion); h.root.add(m); m.updateMatrixWorld(true); s.space.addStatic([m], 'posts'); } } if (look) { const x = 128, z = -58; look.position.set(x, held(x, z), z); look.rotation.y = -.9; const m = col(h, 'COL_look')[0]; if (m) { m.position.copy(look.position); m.quaternion.copy(look.quaternion); m.updateMatrixWorld(true); s.space.addStatic([m], 'look'); } } }
    s.root.add(this.sea.mesh, this.door.mesh, this.cum.ground, this.spray.pts); this.sea.u.tW.value = this.wake.tex; s.space.swim = (k, v) => this.dip(k, v); for (const m of [d, c, h]) s.lighten(m.root); s.space.ground = s.height; s.space.water = p => this.side || this.dry(p) ? -1e9 : this.sea.at(p.x, p.z); s.space.surface = p => this.side ? p.y > -.9 ? 'wood' : 'soft' : p.y > .2 ? 'metal' : 'gravel';
    /* rooms with air in them under the sea: the shaft, the round room */ const cyl = (x: number, y0: number, y1: number, z: number, rx: number, rz: number) => { const m = new THREE.Matrix4().makeScale(1 / rx, 2 / (y1 - y0), 1 / rz).multiply(new THREE.Matrix4().makeTranslation(-x, -(y0 + y1) / 2, -z)); /* the last number tells the shader that it is round */ m.elements[15] = 2; m.elements[3] = m.elements[7] = m.elements[11] = 0; return m; }; this.sea.dry = [cyl(SHAFT.x, -8.2, 12.6, SHAFT.z, 1.62, 1.62), cyl(SHAFT.x, SHAFT.low - .1, -7.85, SHAFT.z, 4.3, 4.3)]; this.dryC = cyl;
    const L = (x: number, y: number, z: number, c: number, k: number, r: number, side = 0) => this.lamps.push({ l: s.lamp(V(x, y, side ? z + OFF : z), c, 0, r, true), k, side }); L(-9.6, 19.4, -9.6, 0xffe2b8, 44, 34); L(9.6, 19.4, 9.6, 0xffe2b8, 44, 34); L(29.5, 15.0, 1.6, 0xffd9ae, 14, 9); L(36.4, 15.0, -.6, 0xffd9ae, 14, 9); L(21.5, 14.6, 4.6, 0xffcf98, 7, 6); L(21.5, -8.3, 5.5, 0xbfeaff, 5.5, 7.5); L(3, 4.2, 27, 0xffc88a, 26, 20); L(-11, 3.0, 5.2, 0xffd2a0, 24, 18, 1); L(8, 2.4, -9, 0xffd2a0, 16, 15, 1);
    this.face = new CloudFloor(s); void audio.bank.pack('sera'); this.turn(sites.serenara?.at ?? 0, true); s.pad.set(0, DECK, 0);
  }
  stakes?: THREE.Object3D[]; dryC!: (x: number, y0: number, y1: number, z: number, rx: number, rz: number) => THREE.Matrix4;
  /** inside a room that keeps the water out */
  dry(p: V3) { for (const m of this.sea.dry) { const e = m.elements, y = e[5] * p.y + e[13]; if (Math.abs(y) > 1) continue; const x = e[0] * p.x + e[8] * p.z + e[12], z = e[2] * p.x + e[10] * p.z + e[14]; if (x * x + z * z < 1.02) return true; } return false; }
  /** from here on this side is the world: its air, its light, its door */
  turn(k: number, now = false) {
    if (k === this.side && !now) return; this.side = k; standAt('serenara', k); this.s.b.siteName = k ? 'Quiet Haven' : 'Halcyon Platform'; Cumuli.door(k); const s = this.s; s.w.atmo = k ? AIR1 : AIR0; Object.assign(SERENARA.grade!, GRADE_[k]); s.w.fog = k ? [.00012, .0030] : [.000055, .0011]; s.w.haze = k ? [5, .9, 200] : [7, .8, 300]; if (this.live) s.enter(); if (s.terrain) s.terrain.group.visible = !k; this.sea.mesh.visible = !k; this.deck.root.visible = !k; this.haven.root.visible = !!k; for (const b of this.buoys) b.o.visible = !k; this.cum.cut(); this.first = true; this.again = 1;
  }
  /** on the way through the door neither side is there; `on` false: out again, and the side one has come to is the world */
  way(on: boolean) { this.hold = on; if (on) this.hush(); else { Cumuli.door(this.side); this.door.mesh.visible = true; const k = this.side; if (this.s.terrain) this.s.terrain.group.visible = !k; this.sea.mesh.visible = !k; this.deck.root.visible = !k; this.haven.root.visible = !!k; for (const b of this.buoys) b.o.visible = !k; this.cum.cut(); this.first = true; } }
  private hush() { SKY_U.uSide.value = 2; this.door.mesh.visible = this.sea.mesh.visible = this.deck.root.visible = this.haven.root.visible = false; if (this.s.terrain) this.s.terrain.group.visible = false; for (const b of this.buoys) b.o.visible = false; }
  /** a pod is on its way to this side, or up from it: the sky, the frame and the radar go by that, until somebody stands there */ face_(z: number | null) { if (z === null) { this.hold = false; return; } const k = z > OFF / 2 ? 1 : 0; this.hold = true; this.turn(k); }
  /** half way */
  swap(to: number) { this.turn(to); this.hush(); }
  /** the water answers a body in it */
  private dip(k: string, v: number) { const p = this.s.space && this.pl; if (!p) return; const y = this.sea.at(p.x, p.z); if (k === 'in') { audio.play('splash', clamp(.25 + v * .09, .2, 1)); for (let i = 0; i < 26 + v * 9; i++) { const a = Math.random() * 6.283, r = .2 + Math.random() * .3; this.spray.throw(p.x + Math.cos(a) * r, y + .05, p.z + Math.sin(a) * r, Math.cos(a) * (.6 + Math.random() * 1.6), 1.2 + Math.random() * (1.4 + v * .5), Math.sin(a) * (.6 + Math.random() * 1.6), .02 + Math.random() * .03, 1.2, 0); } this.wake.push(p.x, p.z, .8, -.25 - v * .08, .8); } else if (k === 'stroke') { this.wake.push(p.x, p.z, .7, -.05 * v, .10 * v); if (this.sea.at(p.x, p.z) - p.y < 1.9) audio.play('stroke', .35 * v); } else if (k === 'up') audio.play('stroke', .5); this.work?.swam?.(k); }
  private pl: V3 | null = null;
  /** every step of time, before anybody walks: the water rises, what floats goes with it, PETREL sails, the lift runs */
  move(dt: number, p: Player) {
    const s = this.s, on = p.space === s.space; this.pl = p.pos; if (!this.side) { this.swell.step(dt); this.afloat(dt, p.eye); this.liftStep(dt, p, on); } this.boat?.step_(dt);
  }
  /** before the camera is set */ view(dt: number) { this.boat?.camera(dt); } nextCam() { return !!this.boat?.nextCam(); }
  /** the light on the clouds: they stand high and still have sun when the water has none */
  private sunC = new THREE.Color(); private light() { const S = this.s.sky, d = S.sunDir, e = Math.max(d.y, .012), n = Math.sqrt(1 - e * e) / Math.max(1e-4, Math.hypot(d.x, d.z)), t = S.trans(900, V(d.x * n, e, d.z * n)), c = S.cfg.sun, k = smooth(-.20, .02, d.y) * .155; return this.sunC.setRGB(t[0] * c[0] * k, t[1] * c[1] * k, t[2] * c[2] * k); }
  update(dt: number, cam: V3, _yaw: number, p: Player) {
    const s = this.s, on = p.space === s.space, N = this.part; this.t += dt; if (this.again) { this.again = 0; s.sky.ready = false; } if (on && cam.y < 2500 && !this.boat?.thru) { const k = cam.z > OFF / 2 ? 1 : 0; if (k !== this.side && !this.hold && !this.boat?.aboard /* who is aboard goes where the ship goes */) this.turn(k); } const k = this.side, near = k ? Math.hypot(cam.x, cam.z - OFF) : Math.hypot(cam.x, cam.z);
    if (!k) { this.water(dt, cam); this.sea.update(cam); const u = this.sea.u; u.sunD.value.copy(s.sky.sunDir); u.sunC.value.copy(s.sky.sunColor); u.skyC.value.copy(s.sky.ambient); u.tS.value = this.cum.cube.texture; u.uSx.value = this.cum.mips; } this.spray.u.H.value = s.e.h; { /* water in the air has the light of the sky, of the sun, and here that of the door */ const A = s.sky.ambient, C = s.sky.sunColor, d = k ? 0 : SKY_U.uDr.value.z; this.spray.u.c.value.setRGB(A.r * .9 + C.r * .20 + .030 * d, A.g * .9 + C.g * .20 + .105 * d, A.b * .9 + C.b * .20 + .118 * d); } this.spray.g = k ? 1.1 : 9; this.spray.update(dt, this.dir.x * this.wind, this.dir.z * this.wind);
    /* ventilation and machines of the platform */ if (!k && near < 900) { const w = this.wind * (1 + .22 * Math.sin(this.t * .7) + .10 * Math.sin(this.t * 2.3)), a = Math.atan2(this.dir.x, this.dir.z); if (N.D_sock) { N.D_sock.rotation.y = a + Math.PI + .12 * Math.sin(this.t * 1.7) + .05 * Math.sin(this.t * 4.1); N.D_sock.rotation.x = -.42 * smooth(9, 2, w) + .05 * Math.sin(this.t * 5.3); } if (N.D_boom && !this.boomHeld) N.D_boom.rotation.y = .05 * Math.sin(this.t * .13); }
    this.deep = k ? 0 : this.sea.at(cam.x, cam.z) - cam.y; this.wet = !k && cam.y < 60 && this.deep > 0 && !this.dry(cam) || !k && cam.y < SHAFT.top - 13 && this.dry(cam);
    this.cum.tick(s.e.r, cam, dt, this.light(), this.first); this.first = false; if (this.live) { s.e.post.veil = (q, c, d, ao) => this.wet ? this.under.run(q, c, d, ao) : this.cum.run(q, c, d, ao); }
    { const D = SKY_U.uDo.value, u = SKY_U.uDr.value, h = this.sh, n = smooth(.16, -.04, s.sky.sunDir.y); h.d.copy(D).sub(cam); const l = h.d.length(); h.d.divideScalar(l); h.d.y = Math.max(h.d.y, .16); h.d.normalize(); h.c.setRGB(k ? .30 : .042, k ? .25 : .165, k ? .21 : .20).multiplyScalar((k ? .55 : 1.05) * n * u.z * (1 + .5 * u.w) * smooth(9000, 1500, l)); this.shine = this.live && n > .01 ? h : undefined; s.sky.cube = this.live ? this.cum.cube.texture as any : null; if (!k && this.shine) { const w = this.sea.u; w.sunD.value.copy(h.d); w.sunC.value.copy(h.c); } }
    for (const l of this.lamps) l.l.k = l.side === k && near < 500 ? l.k * (l.l.p.y < 0 ? 1 : lerp(.22, 1, smooth(.30, .02, s.sky.sunDir.y))) : 0; this.work?.update(dt); this.work?.levi?.update(dt, cam, p.pos); this.reef?.update(dt, cam, p.pos, s.e.cam); this.face?.update(cam, !!k && !this.boat?.thru && near < 5200); if (k && !this.boat?.thru) { const l = this.life ||= new CloudLife(s, this); if (this.work) { this.work.hares = l; l.biscuit = !!this.work.biscuit; } l.update(dt, cam, p, !!this.boat?.on); } else this.life?.hide(); this.hum(p, cam); this.boat?.update(dt); void damp; void lerp; void clamp; void HELD_R; void bed; void UP;
  }
  /** the sound of a place, as far as it is not wind or waves */
  private hum(p: Player, cam: V3) { const on = this.live && p.space === this.s.space, thru = !!this.boat?.thru, l = SKY_U.uDo.value.distanceTo(cam), k = this.side; audio.set('sr.cloud', 'cloudair', on && k && !thru ? .34 : 0, .5); audio.set('sr.deep', 'seadeep', on && !k && this.wet ? .42 + .12 * smooth(0, 14, this.deep) : 0, .5); audio.set('sr.fold', 'foldhum', on ? thru ? .55 : .30 * smooth(2900, 700, l) : 0, thru ? 1 : .3); const g = !!this.wet && on; if (g !== this.wasWet) { this.wasWet = g; audio.room(g ? 'tube' : '', g ? .22 : 0); } } private wasWet = false;
  /** the light of the bands: when the sun is gone it is what one sees by */ shine: { d: V3; c: THREE.Color } | undefined = undefined; private sh = { d: V(0, 1, 0), c: new THREE.Color() };
  private live = false; /** nobody else decides which side it is */ hold = false; boomHeld = false;
  enter() { this.live = true; this.cum.cut(); } leave() { this.live = false; for (const q of [['sr.cloud', 'cloudair'], ['sr.deep', 'seadeep'], ['sr.fold', 'foldhum'], ['pt.hull', 'hull'], ['pt.foil', 'foil'], ['pt.sail', 'sail']]) audio.set(q[0], q[1], 0); this.s.e.post.veil = null; this.shine = undefined; this.s.sky.cube = null; }
  /** the square of remembered water lies where something moves */
  private water(dt: number, cam: V3) { const W = this.wake, B = this.boat, u = this.sea.u.uWk.value; if (this.stir) W.follow(this.stir.x, this.stir.z); else if (B && B.side === 0 && B.hull.p.distanceTo(cam) < 420) { const f = B.hull.fwd, k = smooth(1, 8, B.hull.u) * 46; W.follow(B.hull.p.x - f.x * k, B.hull.p.z - f.z * k); } else W.follow(cam.x, cam.z); W.step(dt); u.set(W.x, W.z, W.size, W.live > 0 ? 1 : 0); }
  /** what swims goes with the water: buoys lean and bob, the dock rides on the mean of what is under it */
  private afloat(dt: number, cam: V3) {
    const S = this.swell, N = this.part, T = this.tide; for (const b of this.buoys) { const d = Math.hypot(b.x - cam.x, b.z - cam.z); b.o.visible = d < 5000; if (d > 900 && (this.t * 7 + b.x) % 1 > .3) continue; const y = S.height(b.x, b.z, d < 160), n = S.normal(b.x, b.z, 3.2, V()); b.o.position.set(b.x, y * .96, b.z); const k = 1 - Math.exp(-dt * 2.4); _q.setFromUnitVectors(UP, V(n.x * 1.25, n.y, n.z * 1.25).normalize()); b.o.quaternion.slerp(_q, k); }
    const D = N.D_dock; if (D) { let h = 0, r = 0, p = 0; for (const x of [-9, -3, 3, 9]) for (const z of [-1.7, 1.7]) { const y = S.height(DOCK.x + x, DOCK.z + z, false); h += y / 8; r += y * x / 360; p += y * z / 23; } const k = 1 - Math.exp(-dt * 1.7); T.dock += (h - T.dock) * k; T.r += (r * .55 - T.r) * k; T.p += (p * .35 - T.p) * k; D.position.set(DOCK.x, DOCK.y + T.dock, DOCK.z); D.rotation.set(-T.p, 0, T.r);
      const g = N.D_gang; if (g) { g.position.copy(HINGE); const dy = DOCK.y + T.dock + .16 - HINGE.y; g.rotation.set(Math.asin(clamp(-dy / 9.6, -1, 1)), 0, 0); } }
    void _e;
  }
  /** the round lift down to the glass room */
  private liftStep(dt: number, p: Player, on: boolean) { const o = this.part.D_lift; if (!o) return; const H = SHAFT.top - SHAFT.low, want = this.liftTo - this.lift, v = clamp(want * H * 1.1, -1.7, 1.7); this.liftV = damp(this.liftV, Math.abs(want) < 1e-4 ? 0 : v, 2.4, dt); this.lift = clamp(this.lift + this.liftV * dt / H); if (Math.abs(this.liftTo - this.lift) * H < .01) { this.lift = this.liftTo; this.liftV = 0; } const y = SHAFT.top - this.lift * H, was = o.position.y; o.position.set(SHAFT.x, y, SHAFT.z); /* whoever stands in it goes with it */ if (on && Math.hypot(p.pos.x - SHAFT.x, p.pos.z - SHAFT.z) < 1.5 && Math.abs(p.pos.y - was) < 1.2) p.pos.y += y - was; }
  open = async (g: any) => { const { SeraWork } = await import('./serawork'); return new SeraWork(g, this.s, this); };
  dispose() { this.leave(); this.reef?.dispose(); this.reef = null; this.life?.dispose(); this.face?.dispose(); this.life = null; this.work?.dispose(); this.boat?.dispose(); this.wake.tex.dispose(); this.spray.pts.geometry.dispose(); this.sea.dispose(); this.cum.dispose(); this.door.dispose(); this.under.dispose(); SKY_U.uL.value = null; }
}
export async function seraLand(s: Surface): Promise<LandLike> { const L = new SeraLand(s); await L.load(); return L; }
void G;
