import * as THREE from 'three';
import { material, model, Probe } from '../core/assets';
import { clamp, damp, smooth, lerp } from '../core/globals';
/** The player's own arms. tools/blender/arms.py builds a right arm (bare in a flight-suit sleeve, and suited with a glove that comes off);
 *  the left one is its mirror image. Everything is solved in camera space: a two-bone arm, a wrist, five fingers. */
type V3 = THREE.Vector3; const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
/** thumb across the palm, thumb bend, index, middle, ring, little, spread */
export type Fingers = readonly number[];
export const FP: Record<string, Fingers> = {
  rest: [.12, .18, .22, .28, .33, .40, .02], flat: [-.15, -.05, -.10, -.14, -.14, -.10, .06], point: [.75, .75, -.06, 1.35, 1.45, 1.5, 0], fist: [.85, .85, 1.38, 1.42, 1.44, 1.46, 0], grip: [.75, .55, 1.02, 1.08, 1.12, 1.18, 0], bar: [.8, .45, .92, .98, 1.02, 1.08, 0], wheel: [.35, .30, .88, .96, 1.0, 1.04, .02], /* pads of thumb and forefinger measured on the mesh: they meet at PINCH */ pinch: [.30, .475, .45, .50, .62, .75, .04], /* two to four centimetres between the pads */ hold: [.08, .625, .30, .35, .42, .52, .04], /* the size of an apple */ round: [-.05, .82, .05, .09, .14, .22, .06], claw: [.02, .62, .12, .16, .22, .30, .08], stick: [.45, .5, .55, 1.0, 1.06, 1.1, 0], cup: [.5, .3, .6, .66, .72, .8, .03],
};
/** where on the hand the target lies, in hand coordinates (wrist at 0, fingers -Y, palm -X, thumb -Z) */
export const TIP = V(-.006, -.151, -.037), PALM = V(-.036, -.088, -.004), HEEL = V(-.020, -.060, 0), PINCH = V(-.051, -.097, -.032), WRIST = V();
/** where a hand is meant to be: point of contact, palm normal and finger direction, all in camera space */
export interface Aim { p: V3; n: V3; f: V3; o?: V3; }
export interface Key { T: number; to: (hand: Hand) => Aim; pose?: string | Fingers; ease?: 'io' | 'out' | 'in' | 'lin'; arc?: number; on?: () => void; while?: () => boolean; }
const J: [number, V3][] = (() => { // parent and rest position of every bone, game axes
  const C = [[[-.01, .026, -.03], [-.0165, .0475, -.056], [-.0205, .055, -.08]], [[.003, .0335, -.0822], [0, .035, -.1122], [-.0079, .0365, -.129]], [[.003, .0115, -.087], [-.0021, .0118, -.121], [-.013, .0121, -.1391]], [[.003, -.0105, -.0842], [-.0033, -.0114, -.1155], [-.0151, -.0123, -.1313]], [[.003, -.031, -.0794], [-.0041, -.0331, -.1032], [-.0156, -.0352, -.1135]]];
  const L: [number, V3][] = [[-1, V(0, .545, 0)], [0, V(0, .255, 0)], [1, V()]]; C.forEach((q, k) => q.forEach((p, j) => L.push([j ? 2 + k * 3 + j : 2, V(p[0], p[2], -p[1])]))); return L;
})();
const L1 = .29, L2 = .255, TA = V(0, .64, -.77).normalize();
const done = new WeakSet<THREE.BufferGeometry>();
const prep = (g: THREE.BufferGeometry) => { if (done.has(g)) return; done.add(g); const a = g.attributes.aBake1 as THREE.BufferAttribute, n = a.count, si = new Uint16Array(n * 4), sw = new Float32Array(n * 4); for (let i = 0; i < n; i++) { si[i * 4] = Math.min(17, Math.round(a.getX(i) * 255)); si[i * 4 + 1] = Math.min(17, Math.round(a.getY(i) * 255)); const m = clamp(a.getZ(i)); sw[i * 4] = 1 - m; sw[i * 4 + 1] = m; } g.setAttribute('skinIndex', new THREE.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(sw, 4)); g.deleteAttribute('aBake1'); };
const _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _m = new THREE.Matrix4(), _x = V(), _y = V(), _z = V(), _a = V(), _b = V(), UP = V(0, 1, 0);
/** rotation that has -Y along f and -X along the part of n square to it */
export function handQ(n: V3, f: V3, o = new THREE.Quaternion()) { _y.copy(f).normalize().negate(); _x.copy(n).negate(); _x.addScaledVector(_y, -_x.dot(_y)); if (_x.lengthSq() < 1e-6) _x.set(1, 0, 0).addScaledVector(_y, -_y.x); _x.normalize(); _z.crossVectors(_x, _y); return o.setFromRotationMatrix(_m.makeBasis(_x, _y, _z)); }
export class Hand {
  root = new THREE.Group(); bones: THREE.Bone[] = []; sk: THREE.Skeleton; bare: THREE.Object3D[] = []; suit: THREE.Object3D[] = []; glove: THREE.SkinnedMesh[] = []; watch: THREE.Object3D[] = [];
  /** wrist in this arm's own mirrored camera space */ p = V(.30, -.70, -.10); q = new THREE.Quaternion(); f = [...FP.rest]; private sh = V(.19, -.27, .04); private p0 = V(); private q0 = new THREE.Quaternion(); private f0: number[] = []; private keys: Key[] = []; private t = 0; private fresh = true; end: (() => void) | null = null;
  /** posture when nothing is being done; null puts the arm away */ base: ((h: Hand) => { a: Aim; pose: string | Fingers; k?: number }) | null = null; private away = 1;
  /** a glove or sleeve slid along the arm, metres towards the fingertips, and the turn of its lock */ gloveOff = 0; gloveOn = false; twist = 0;
  constructor(public side: 1 | -1) { J.forEach(([p, r]) => { const b = new THREE.Bone(); if (p >= 0) { b.position.copy(r).sub(J[p][1]); this.bones[p].add(b); } else b.position.copy(r); this.bones.push(b); }); this.root.add(this.bones[0]); this.root.updateMatrixWorld(true); this.sk = new THREE.Skeleton(this.bones); this.root.scale.x = side; }
  /** the glove has bones of its own: a loose glove keeps its shape and only takes the bend of the wrist and fingers once it is on */ gsk: THREE.Skeleton | null = null; private gb: THREE.Bone[] = [];
  gloveSk() { if (!this.gsk) { this.gb = this.bones.map(b => { const c = new THREE.Bone(); c.matrixAutoUpdate = c.matrixWorldAutoUpdate = false; c.matrixWorld.copy(b.matrixWorld); return c; }); this.gsk = new THREE.Skeleton(this.gb, this.sk.boneInverses); } return this.gsk; }
  gloveFit() {
    if (!this.gsk || !this.gloveOn) return; const k = smooth(.15, .015, this.gloveOff), R = this.root.matrixWorld, inv = _gi.copy(R).invert(), H = _gh.copy(this.bones[2].matrixWorld).premultiply(inv); /* the hand, in the mirrored space of the arm */ H.decompose(_a, _q, _gs); const hp = _a.clone(), hq = _q.clone(), h0 = J[2][1];
    this.gb.forEach((c, i) => { if (k >= 1) { c.matrixWorld.copy(this.bones[i].matrixWorld); return; } const r = J[i][1], p = _b.copy(r).sub(h0).applyQuaternion(hq).add(hp); if (k > 0) { _gm.copy(this.bones[i].matrixWorld).premultiply(inv).decompose(_a, _q2, _gs); p.lerp(_a, k); _q.copy(hq).slerp(_q2, k); } else _q.copy(hq); c.matrixWorld.compose(p, _q, _gs.set(1, 1, 1)).premultiply(R); });
  }
  get busy() { return this.keys.length > 0; }
  /** queue of moves; whatever was going on is dropped */
  play(keys: Key[], end: (() => void) | null = null) { const e = this.end; this.end = null; this.keys = keys; this.t = 0; this.fresh = true; this.end = end; e?.(); }
  stop() { this.keys = []; const e = this.end; this.end = null; e?.(); }
  private aim(a: Aim, q: THREE.Quaternion, w: V3) { const s = this.side; handQ(_a.set(a.n.x * s, a.n.y, a.n.z), _b.set(a.f.x * s, a.f.y, a.f.z), q); w.copy(a.o || PALM).applyQuaternion(q).negate(); w.x += a.p.x * s; w.y += a.p.y; w.z += a.p.z; }
  update(dt: number, sway: V3) {
    const w = V(), q = new THREE.Quaternion(); let guard = 0, want: Fingers = FP.rest;
    if (this.keys.length) {
      this.away = 0; this.t += dt; while (this.keys.length && guard++ < 8) {
        const k = this.keys[0]; if (this.fresh) { this.fresh = false; this.p0.copy(this.p); this.q0.copy(this.q); this.f0 = [...this.f]; }
        this.aim(k.to(this), q, w); want = typeof k.pose === 'string' ? FP[k.pose] : k.pose || this.f0; const u = clamp(this.t / Math.max(.001, k.T)), e = k.ease === 'lin' ? u : k.ease === 'out' ? 1 - (1 - u) ** 2.4 : k.ease === 'in' ? u ** 2 : u * u * u * (u * (u * 6 - 15) + 10);
        this.p.lerpVectors(this.p0, w, e); if (k.arc) this.p.y += Math.sin(e * Math.PI) * k.arc; this.q.slerpQuaternions(this.q0, q, e); const fe = smooth(.15, .95, u); for (let i = 0; i < 7; i++) this.f[i] = lerp(this.f0[i], want[i], fe);
        if (u < 1 || k.while?.()) break; this.keys.shift(); this.t -= Math.min(this.t, k.T); this.t = Math.min(this.t, .05); this.fresh = true; k.on?.(); if (!this.keys.length) { const c = this.end; this.end = null; c?.(); }
      }
    } else {
      const b = this.base?.(this) || null; if (b) { this.away = 0; this.aim(b.a, q, w); want = typeof b.pose === 'string' ? FP[b.pose] : b.pose; } else { this.away = Math.min(3, this.away + dt); w.set(.30, -.72, -.02); q.setFromEuler(_e.set(-.9, .2, .1)); }
      const k = b?.k ?? 7; this.p.lerp(w, 1 - Math.exp(-dt * k)); this.q.slerp(q, 1 - Math.exp(-dt * k)); for (let i = 0; i < 7; i++) this.f[i] = damp(this.f[i], want[i], 9, dt);
    }
    const show = this.away < 1.2 && this.p.y > -.70; this.root.visible = show; if (show) this.solve(sway);
  }
  private solve(sway: V3) {
    const s = this.side, W = _a.copy(this.p); W.x += sway.x * s; W.y += sway.y; const S = _b.copy(this.sh); const d = W.distanceTo(S), R = L1 + L2 - .012; if (d > R) S.lerp(W, (d - R) / d); /* the shoulder follows a long reach */
    const bend = () => { const dir = _x.copy(W).sub(S), D = Math.max(.06, dir.length()); dir.divideScalar(D); const c = clamp((L1 * L1 + D * D - L2 * L2) / (2 * L1 * D), -1, 1), h = Math.sqrt(1 - c * c) * L1; const pole = _y.set(.55, -1, .28); pole.addScaledVector(dir, -pole.dot(dir)).normalize(); return _z.copy(S).addScaledVector(dir, c * L1).addScaledVector(pole, h).clone(); }; let E = bend(); /* a hand close to the body puts the elbow behind the shoulder, and then the open end of the sleeve would point into the picture: such an arm starts further back */ { const o = smooth(-.06, .10, E.z - S.z); if (o > 0) { S.z += .24 * o; E = bend(); } }
    const Wc = W.clone(), Sc = S.clone(); const fr = (a: V3, b: V3, hx: V3 | null, o: THREE.Quaternion) => { const y = a.clone().sub(b).normalize(), x = V(1, 0, .15); if (hx) x.lerp(hx, .72); x.addScaledVector(y, -x.dot(y)); if (x.lengthSq() < 1e-5) x.set(0, 0, 1).addScaledVector(y, -y.z); x.normalize(); return o.setFromRotationMatrix(_m.makeBasis(x, y, V().crossVectors(x, y))); };
    const hx = V(1, 0, 0).applyQuaternion(this.q); const u = fr(Sc, E, null, new THREE.Quaternion()), f = fr(E, Wc, hx, new THREE.Quaternion()), B = this.bones;
    B[0].position.copy(Sc); B[0].quaternion.copy(u); B[1].quaternion.copy(_q.copy(u).invert().multiply(f)); B[2].quaternion.copy(_q2.copy(f).invert().multiply(this.q)); const F = this.f;
    B[3].quaternion.setFromAxisAngle(UP, F[0] * .95).multiply(_q.setFromAxisAngle(TA, F[1] * .35)); B[4].quaternion.setFromAxisAngle(TA, F[1] * .75); B[5].quaternion.setFromAxisAngle(TA, F[1] * .85);
    for (let i = 0; i < 4; i++) { const k = F[2 + i], sp = (1.5 - i) * F[6]; B[6 + i * 3].rotation.set(sp, 0, -k * .88); B[7 + i * 3].rotation.set(0, 0, -k * 1.08); B[8 + i * 3].rotation.set(0, 0, -k * .66); }
    for (const g of this.glove) { g.visible = this.gloveOn; if (this.gloveOn) g.bindMatrix.makeRotationY(this.twist).setPosition(0, -this.gloveOff, 0); }
  }
}
const _e = new THREE.Euler(), _gi = new THREE.Matrix4(), _gh = new THREE.Matrix4(), _gm = new THREE.Matrix4(), _gs = V();
export class Arms {
  root = new THREE.Group(); R = new Hand(1); L = new Hand(-1); probe = new Probe(); ok = false; private loading = false; suited = false; private yaw0 = 0; private pit0 = 0; sway = V(); private vy = 0; t = 0; on = true;
  constructor() { this.root.name = 'arms'; this.root.matrixAutoUpdate = false; this.root.add(this.R.root, this.L.root); this.root.visible = false; }
  async load() { if (this.loading) return; this.loading = true; const m = await model('p_arms', { probe: () => this.probe });
    for (const h of [this.R, this.L]) { m.root.traverse(o => { const q = o as THREE.Mesh; if (!q.isMesh) return; const host = (q.parent && q.parent !== m.root && (q.parent as any).isGroup) ? q.parent.name : q.name; prep(q.geometry); const s = new THREE.SkinnedMesh(q.geometry, q.material); s.bind(h.sk, new THREE.Matrix4()); s.frustumCulled = false; s.castShadow = false; s.receiveShadow = true; const L = /^BARE/.test(host) ? h.bare : /^WATCH/.test(host) ? h.watch : /^SUIT/.test(host) ? h.suit : h.glove; if (L === h.glove) s.bind(h.gloveSk(), new THREE.Matrix4()); if (L === h.watch && h.side > 0) return; h.root.add(s); (L as THREE.Object3D[]).push(s); }); }
    this.ok = true; this.dress(this.suited); }
  /** a coat or a shirt over the flight suit: its colour on the sleeves; null is the flight suit itself */
  wear(hex: string | null) { const shade = (k: number) => '#' + [0, 2, 4].map(i => Math.min(255, Math.round(parseInt(hex!.slice(i, i + 2), 16) * k)).toString(16).padStart(2, '0')).join(''), K: Record<string, number> = { 'cloth#46584f': 1, 'cloth#3a4a42': .78, 'cloth#3f5048': .9 }; for (const h of [this.R, this.L]) for (const o of h.bare) { const m = o as THREE.Mesh, own = (m.userData.own ||= m.material) as THREE.Material; m.material = hex && K[own.name] ? material('cloth' + shade(K[own.name]), { probe: this.probe }) : own; } }
  /** sleeve 0 none of the suit, 1 its torso and sleeves are on; gloves are separate */
  dress(suit: boolean, gl = suit, gr = suit) { this.suited = suit; for (const [h, g] of [[this.L, gl], [this.R, gr]] as const) { /* a suited arm without its glove shows the bare hand in the sleeve's cuff */ h.bare.forEach(o => { o.visible = !suit || !g && !!((o as THREE.Mesh).material as THREE.Material).userData.face; }); h.suit.forEach(o => o.visible = suit); h.watch.forEach(o => o.visible = !suit); h.gloveOn = suit && g; h.gloveOff = 0; h.glove.forEach(o => o.visible = h.gloveOn); } }
  get busy() { return this.R.busy || this.L.busy; }
  /** called once the camera of this picture is known */
  update(dt: number, cam: THREE.Camera, show: boolean) {
    this.t += dt; this.root.visible = this.ok && show && this.on; if (!this.ok) return; cam.updateMatrixWorld(); this.root.matrix.copy(cam.matrixWorld); this.root.matrixWorldNeedsUpdate = true; _e.setFromQuaternion(cam.quaternion, 'YXZ'); if (dt > 0) { const dy = Math.atan2(Math.sin(_e.y - this.yaw0), Math.cos(_e.y - this.yaw0)) / dt, dp = (_e.x - this.pit0) / dt; this.sway.x = damp(this.sway.x, clamp(dy * .012, -.05, .05), 9, dt); this.sway.y = damp(this.sway.y, clamp(-dp * .010, -.04, .04) + Math.sin(this.t * 1.6) * .0022, 9, dt); } this.yaw0 = _e.y; this.pit0 = _e.x; void this.vy;
    for (const h of [this.R, this.L]) h.update(dt, this.sway); if (this.root.visible) { this.root.updateMatrixWorld(true); this.R.gloveFit(); this.L.gloveFit(); }
  }
}
/** a point and two directions fixed to a moving thing, seen from the camera */
export function fixed(o: THREE.Object3D, cam: THREE.Camera, p: V3, n: V3, f: V3, off?: V3): (h: Hand) => Aim { const M = new THREE.Matrix4(); return () => { M.copy(cam.matrixWorld).invert().multiply(o.matrixWorld); return { p: p.clone().applyMatrix4(M), n: n.clone().transformDirection(M), f: f.clone().transformDirection(M), o: off }; }; }
