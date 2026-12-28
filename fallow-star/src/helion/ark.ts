import * as THREE from 'three';
import { G, clamp, settings } from '../core/globals';
import { model } from '../core/assets';
import { Lots, bits } from './lots';
import { Shell } from './shell';
import { mega } from './mega';
import './bld';
/** AURELIA SPHERE as a thing in space: what stands still, what turns, the glass round it and the collectors about it.
 *  City axes H: +Y is the axle and points to the port; a place on the equator at angle a is (R cos a, y, -R sin a), and a grows the way the city turns. */
export const TURN = 137.5, OMEGA = Math.PI * 2 / TURN, FLOOR = 4600, BOUGH = 4380, LEAN = 50 * Math.PI / 180, SPOKES = [75, 120, 165, 210, 255, 300, 345, 30];
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), R_ = Math.PI / 180, basis = (x: THREE.Vector3, y: THREE.Vector3, z: THREE.Vector3, p: THREE.Vector3) => new THREE.Matrix4().makeBasis(x, y, z).setPosition(p);
/** a place on the main band: along x spinwards, y up (towards the axle), z towards the port */
export const girdleAt = (a: number, n = 0, h = 0) => { const c = Math.cos(a), s = Math.sin(a), r = FLOOR - h; return basis(V(-s, 0, -c), V(-c, 0, s), V(0, 1, 0), V(c * r, n, -s * r)); };
const E1 = V(1, 0, 0), E2 = V(0, -Math.sin(LEAN), -Math.cos(LEAN)); /** the second band runs from a half turn to a whole one, leaning towards the port */
export const boughAt = (a: number, n = 0, h = 0) => { const c = Math.cos(a), s = Math.sin(a), r = BOUGH - h, o = V().addScaledVector(E1, c).addScaledVector(E2, s), x = V().addScaledVector(E1, -s).addScaledVector(E2, c), y = o.clone().negate(), z = V().crossVectors(x, y); return basis(x, y, z, o.multiplyScalar(r).addScaledVector(z, n)); };
/** the places of the twenty-four collectors, in the sphere's own axes that stand still: two rings of twelve */
export const slotAt = (i: number, t: number, o = V()) => { const in_ = i < 12, R = in_ ? 18000 : 26000, T = in_ ? 9400 : 16300, a = (i % 12) * Math.PI / 6 + (in_ ? 0 : .26) + Math.PI * 2 * (t % T) / T * (in_ ? 1 : -1), k = in_ ? .30 : -.42; return o.set(Math.cos(a) * R, Math.sin(a) * Math.sin(k) * R, Math.sin(a) * Math.cos(k) * R); };
export class Ark {
  /** stands still in space: the port's outer frames, the collectors */ root = new THREE.Group(); /** turns */ city = new THREE.Group(); shell = new Shell(); lots: Lots[] = []; sats!: Lots; private satM: THREE.Matrix4[] = []; ready = false; private p: Promise<void> | null = null; ang = 0; knot: THREE.Object3D[] = []; arch: THREE.Object3D[] = []; tris = 0;
  /** hooks for the parts that are built elsewhere: port, city */ more: ((eye: THREE.Vector3, planes: THREE.Plane[], k: number, dt: number) => void)[] = [];
  constructor() { this.root.add(this.city); this.city.add(this.shell.group); this.root.visible = false; }
  load(on: (s: string) => void = () => { }) { return this.p ||= this.build(on); }
  private async build(on: (s: string) => void) {
    on('Aurelia Sphere'); const [F, B, S, P] = await Promise.all(['hel_frame', 'hel_bones', 'hel_grid', 'hel_port'].map(n => model(n, { shadow: false }))), f = (n: string) => bits(F.nodes[n]);
    const add = (l: Lots, to: THREE.Object3D = this.city) => { to.add(l.group); if (to === this.city) this.lots.push(l); return l; };
    add(new Lots([f('GIRD0'), f('GIRD1'), f('GIRD2')], Array.from({ length: 300 }, (_, i) => girdleAt((i + .5) * 1.2 * R_)), [1100, 4600, Infinity], 320));
    add(new Lots([f('BOUG0'), f('BOUG1'), f('BOUG2')], Array.from({ length: 150 }, (_, i) => boughAt((180 + (i + .5) * 1.2) * R_)), [900, 3600, Infinity], 190));
    const sp: THREE.Matrix4[] = [], hd: THREE.Matrix4[] = []; for (const a of SPOKES) { const c = Math.cos(a * R_), s = Math.sin(a * R_), out = V(c, 0, -s), x = V(0, 1, 0), z = V().crossVectors(out, x); /* the pieces stand along their own z in Blender, which is y here */ const at = (r: number) => basis(V().crossVectors(out, z), out, z, out.clone().multiplyScalar(r)); for (let r = 250; r < 4460; r += 120) sp.push(at(r)); sp.push(at(4770)); hd.push(at(5000)); if (a === 75 || a === 255) { const l = B.nodes.LONG; if (l) { const o = l.clone(); o.quaternion.setFromRotationMatrix(basis(out, V(0, 1, 0), V().crossVectors(out, V(0, 1, 0)), V())); this.city.add(o); this.knot.push(o); } } }
    add(new Lots([f('SPOK0'), f('SPOK1'), f('SPOK2')], sp, [700, 3000, Infinity], 80)); add(new Lots([f('HEAD0'), f('HEAD1')], hd, [2600, Infinity], 400));
    const ms: THREE.Matrix4[] = []; for (let y = -4950; y < 3900; y += 100) if (y < -640 || y > 690) ms.push(new THREE.Matrix4().setPosition(0, y, 0)); add(new Lots([f('MAST0'), f('MAST1'), f('MAST2')], ms, [600, 2600, Infinity], 80));
    for (const n of ['ARC', 'ARC2', 'FIN0', 'FIN1', 'FIN2', 'FIN3', 'HOOP']) { const o = B.nodes[n]; if (o) { this.city.add(o); this.knot.push(o); } } add(new Lots([bits(B.nodes.KNOT0), bits(B.nodes.KNOT1)], [new THREE.Matrix4()], [settings.quality === 'performance' ? 900 : 7000, Infinity], 1000));
    /* the port keeps still, its chamber turns; the three arches run along the throat */ for (const n of ['FRAM', 'HOUS', 'THRO']) if (P.nodes[n]) this.root.add(P.nodes[n]); for (let i = 0; i < 3; i++) { const o = P.nodes['ARCH' + i]; if (o) { this.root.add(o); this.arch.push(o); o.position.y = [4752, 4680, 4608][i]; } } if (P.nodes.DRUM) { this.city.add(P.nodes.DRUM); }
    this.satM = Array.from({ length: 24 }, () => new THREE.Matrix4()); this.sats = new Lots([bits(S.nodes.SAT0), bits(S.nodes.SAT1), bits(S.nodes.SAT2)], this.satM, [2200, 9000, Infinity], 260); this.root.add(this.sats.group);
    this.city.traverse(o => { o.updateMatrix(); if (o !== this.city) o.matrixAutoUpdate = false; }); this.ready = true;
  }
  /** t: seconds of the game's clock. Everything has been placed already; cam: the camera that will draw. px: height of the picture in dots */
  turn(t: number) { this.ang = (t % TURN) / TURN * Math.PI * 2; this.city.rotation.y = this.ang; }
  update(dt: number, t: number, cam: THREE.PerspectiveCamera, sunL: THREE.Vector3, col: THREE.Color, h: number) {
    if (!this.ready) return; const root = this.root; root.updateWorldMatrix(true, false); this.city.updateWorldMatrix(false, false); const eyeW = cam.getWorldPosition(_a), inv = _m.copy(this.city.matrixWorld).invert(), eye = _b.copy(eyeW).applyMatrix4(inv); _pm.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); _f.setFromProjectionMatrix(_pm, THREE.WebGLCoordinateSystem, (cam as any).reversedDepth);
    const planes = _f.planes.map((p, i) => _pl[i].copy(p).applyMatrix4(inv)).slice(0, 4), k = (settings.quality === 'performance' ? .5 : settings.quality === 'cinematic' ? 1.5 : 1) * clamp(h / 1080, .6, 1.6) * 60 / Math.max(10, cam.fov); this.tris = 0; for (const l of this.lots) { l.update(eye, planes, k); this.tris += l.tris; }
    /* each collector shows its wings to the star and its dish to the south pole of the sphere */ const s = _c.copy(sunL); for (let i = 0; i < 24; i++) { const p = slotAt(i, t, _d), to = _e.set(0, -5200, 0).sub(p).normalize(), x = _x.crossVectors(to, s).normalize(), y = _y.crossVectors(x, to.negate()).normalize(); this.satM[i].makeBasis(x, y, to).setPosition(p); this.sats.move(i, this.satM[i]); }
    _m2.copy(root.matrixWorld).invert(); this.sats.update(_eS.copy(eyeW).applyMatrix4(_m2), _f.planes.slice(0, 4).map((p, i) => _pS[i].copy(p).applyMatrix4(_m2)), k); this.tris += this.sats.tris;
    const dist = eyeW.distanceTo(_a2.setFromMatrixPosition(root.matrixWorld)), in_ = dist < 5000; G.uArk.value.set(_a2.x, _a2.y, _a2.z, 4990); const L = col.r + col.g + col.b; const K = in_ ? .30 : .022; G.uArkH.value.set(.080 * L * K, .140 * L * K, .175 * L * K, in_ ? 1.15e-4 : 4.5e-5); G.uArkS.value.copy(col).multiplyScalar(in_ ? .05 : .010); mega.out.value = in_ ? 0 : 1;
    this.shell.update(2 * Math.tan(cam.fov * Math.PI / 360) / h, col, _col.setRGB(col.r * .16, col.g * .17, col.b * .175).multiplyScalar(in_ ? 1 : .22), 0); for (const f of this.more) f(eye, planes, k, dt);
  }
  hide() { this.root.visible = false; G.uArk.value.w = 0; }
}
const _eS = V(), _pS = Array.from({ length: 4 }, () => new THREE.Plane()), _a = V(), _a2 = V(), _b = V(), _c = V(), _d = V(), _e = V(), _x = V(), _y = V(), _m = new THREE.Matrix4(), _m2 = new THREE.Matrix4(), _pm = new THREE.Matrix4(), _f = new THREE.Frustum(), _pl = Array.from({ length: 6 }, () => new THREE.Plane()), _col = new THREE.Color();
