import * as THREE from 'three';
import { clone as cloneSkin } from 'three/examples/jsm/utils/SkeletonUtils.js';
import { tex } from '../core/assets';
import { clamp, damp } from '../core/globals';
import { deepen } from './medium';
import { raw } from './parts';
/** How a skin answers light. Everything else is in the painted textures */
export interface SkinLook { /** colour of light that comes through thin parts */ thru?: [number, number, number]; /** strength of its own light, and how it runs along the body: speed, waves, depth 0..1 */ glow?: number; run?: [number, number, number]; glowTint?: [number, number, number]; /** 0 opaque .. 1 glassy where the skin map says it is thin */ glass?: number; /** play of colours like oil on water */ film?: number; bump?: number; rough?: number; tint?: [number, number, number]; wet?: number; }
const V3 = THREE.Vector3, Q4 = THREE.Quaternion; const _q = new Q4(), _q2 = new Q4(), _v = new V3(), _w = new V3(), Y = new V3(0, 1, 0);
export function skinMat(name: string, o: SkinLook = {}) {
  const a = tex(`tex/b_${name}_a.webp`, true, false), n = tex(`tex/b_${name}_n.webp`, false, false), r = tex(`tex/b_${name}_m.webp`, false, false); const m = new THREE.MeshStandardMaterial({ map: a, normalMap: n, roughnessMap: r, roughness: o.rough ?? 1, metalness: 0 }); if (o.glass) { m.transparent = true; m.depthWrite = true; }
  const u = { uThru: { value: new V3(...(o.thru || [.9, .5, .4])) }, uGl: { value: o.glow ?? 0 }, uRun: { value: new V3(...(o.run || [0, 0, 0])) }, uGT: { value: new V3(...(o.glowTint || [1, 1, 1])) }, uGlass: { value: o.glass || 0 }, uFilm: { value: o.film || 0 }, uBump: { value: o.bump ?? 1 }, uTin: { value: new V3(...(o.tint || [1, 1, 1])) }, uHurt: { value: 0 }, uFade: { value: 1 } }; m.userData.u = u;
  deepen(m, { key: 'skin' + (o.glass ? 'g' : '') + (o.film ? 'f' : ''), sss: true, son: 2, uniforms: u, vertPars: 'attribute vec4 aBake;varying vec3 vBk;', vert: 'vBk=aBake.rgb;', fragPars: 'varying vec3 vBk;uniform vec3 uThru,uRun,uGT,uTin;uniform float uGl,uGlass,uFilm,uBump,uHurt,uFade;float sEm;vec3 sM;',
    frag: `sM=texture2D(roughnessMap,vRoughnessMapUv).rgb;diffuseColor.rgb*=uTin*mix(.55,1.18,sM.r);dAO=vBk.r*vBk.r*mix(.7,1.,sM.r);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.55,.08,.05),uHurt*.5);`,
    normal: `{vec3 mp=texture2D(normalMap,vNormalMapUv).xyz;vec2 q=(mp.xy*2.-1.)*uBump;sEm=mp.z;normal=normalize(tbn*vec3(q,sqrt(max(.06,1.-dot(q,q)))));}`,
    ao: `reflectedLight.directDiffuse+=dTr*uThru*diffuseColor.rgb*sM.b*RECIPROCAL_PI*1.6;reflectedLight.indirectDiffuse+=dayAt(vDP.y)*dOpen*uThru*diffuseColor.rgb*sM.b*.14;`,
    glow: `${o.film ? `{float c=clamp(dot(normal,normalize(vViewPosition)),0.,1.);vec3 f=.5+.5*cos(6.2832*(vec3(0.,.33,.67)+c*1.7+vBk.g*2.3+sM.r*.5));outgoingLight+=(reflectedLight.directSpecular+reflectedLight.directDiffuse*.8)*f*uFilm*(.3+1.4*pow(1.-c,2.));}` : ''}outgoingLight+=diffuseColor.rgb*uGT*sEm*uGl*(1.-uRun.z+uRun.z*pow(.5+.5*sin(uT*uRun.x-vBk.g*uRun.y),3.));${o.glass ? `{float fr=pow(1.-abs(dot(normal,normalize(vViewPosition))),1.4);diffuseColor.a=mix(1.,clamp(.10+.75*fr+sEm*.6+dot(outgoingLight,vec3(.5)),0.,1.),sM.b*uGlass)*uFade;}` : ''}` });
  return m;
}
export interface Joint { b: THREE.Bone; /** rest: place in the parent, turn in the animal's own axes and the way back */ r: THREE.Quaternion; w: THREE.Quaternion; wi: THREE.Quaternion; len: number; name: string; }
export interface Chain { name: string; j: Joint[]; /** points of a trailing chain, in the world */ p?: THREE.Vector3[]; q?: THREE.Vector3[]; rest?: THREE.Vector3[]; }
/** A living body: a skinned mesh whose bones are turned by waves, reach and drag. Axes of the animal: -Z ahead, Y up, X right */
export class Body {
  root = new THREE.Group(); near!: THREE.SkinnedMesh; far: THREE.SkinnedMesh | null = null; j: Record<string, Joint> = {}; chains: Record<string, Chain> = {}; mat: THREE.MeshStandardMaterial; size = 1; private lod = 0; box = new THREE.Box3(); scale = 1;
  static async load(name: string, look: SkinLook = {}, scale = 1) { return new Body(name, cloneSkin(await raw('b_' + name)) as THREE.Group, look, scale); }
  constructor(public name: string, src: THREE.Group, look: SkinLook, scale: number) {
    this.mat = skinMat(name, look); this.scale = scale; this.root.add(src); this.root.scale.setScalar(scale); src.updateMatrixWorld(true); this.root.updateMatrixWorld(true); const L: Joint[] = []; src.traverse(o => { const m = o as THREE.SkinnedMesh; if ((m as any).isBone) { const b = o as THREE.Bone, w = new Q4(); w.setFromRotationMatrix(new THREE.Matrix4().extractRotation(b.matrixWorld)); const j: Joint = { b, r: b.quaternion.clone(), w, wi: w.clone().invert(), len: 0, name: b.name }; this.j[b.name] = j; L.push(j); } else if (m.isMesh) { const g = m.geometry; if (g.attributes.color) { g.setAttribute('aBake', g.attributes.color); g.deleteAttribute('color'); } m.material = this.mat; m.castShadow = !look.glass; m.receiveShadow = true; m.frustumCulled = false; if (/_far/.test(m.name) || /_far/.test(m.parent?.name || '')) { this.far = m; m.visible = false; } else this.near = m; } });
    for (const j of L) { const k = j.name.match(/^(.*)_(\d\d)$/); if (k) { (this.chains[k[1]] ||= { name: k[1], j: [] }).j.push(j); } const c = j.b.children.find(c => (c as any).isBone && (!k || c.name.startsWith(k[1] + '_'))) as THREE.Bone | undefined; j.len = c ? c.position.length() : 0; } for (const k in this.chains) { const C = this.chains[k]; C.j.sort((a, b) => a.name < b.name ? -1 : 1); C.j.forEach((j, i) => { if (!j.len) j.len = i ? C.j[i - 1].len : .3; }); }
    this.near.geometry.computeBoundingBox(); this.box.copy(this.near.geometry.boundingBox!); this.size = this.box.getSize(new V3()).length() * .5 * scale;
  }
  /** back to the pose it was built in */
  rest() { for (const k in this.j) this.j[k].b.quaternion.copy(this.j[k].r); }
  /** turns a bone about an axis of the animal, on top of what it has already done */
  turn(j: Joint | undefined, ax: THREE.Vector3, a: number) { if (!j || !a) return; _q.setFromAxisAngle(ax, a); _q2.copy(j.wi).multiply(_q).multiply(j.w); j.b.quaternion.multiply(_q2); }
  /** near or far mesh, by the size on the screen */
  detail(px: number) { const f = this.far && px < 90; if ((f ? 1 : 0) !== this.lod) { this.lod = f ? 1 : 0; this.near.visible = !f; this.far!.visible = !!f; } }
  /** a chain that trails behind: every joint keeps its distance, is slowed by the water and wants, a little, to go back to its built shape */
  trail(c: Chain | undefined, dt: number, o: { stiff?: number; drag?: number; sink?: number; flow?: THREE.Vector3; wave?: number; t?: number; seed?: number } = {}) {
    if (!c || dt <= 0) return; const n = c.j.length, st = o.stiff ?? .12, dr = o.drag ?? 3, par = c.j[0].b.parent!; par.updateWorldMatrix(true, false); const at = c.j[0].b.getWorldPosition(new V3());
    if (!c.p) { c.p = []; c.q = []; c.rest = []; let w = par.getWorldQuaternion(new Q4()); const p = at.clone(); c.p.push(p.clone()); c.q!.push(p.clone()); for (const j of c.j) { w = w.clone().multiply(j.r); p.add(_v.copy(Y).applyQuaternion(w).multiplyScalar(j.len * this.scale)); c.p.push(p.clone()); c.q!.push(p.clone()); } }
    const P = c.p, Q = c.q!; if (P[0].distanceTo(at) > 60 * this.scale + 30) { const d = at.clone().sub(P[0]); P.forEach(p => p.add(d)); Q.forEach(p => p.add(d)); } const h = Math.min(dt, 1 / 30), k = Math.exp(-dr * h); P[0].copy(at); Q[0].copy(at); const pw = par.getWorldQuaternion(new Q4()), rw = pw.clone(), rp = at.clone();
    for (let i = 1; i <= n; i++) { const p = P[i], q = Q[i]; _v.copy(p).sub(q).multiplyScalar(k); q.copy(p); p.add(_v); if (o.sink) p.y -= o.sink * h * h; if (o.flow) p.addScaledVector(o.flow, h * .6); rw.multiply(c.j[i - 1].r); rp.add(_w.copy(Y).applyQuaternion(rw).multiplyScalar(c.j[i - 1].len * this.scale)); if (o.wave) { const a = (o.t || 0) * 2.1 + i * .9 + (o.seed || 0); _w.set(Math.sin(a), Math.cos(a * .83 + 1), Math.sin(a * .7 + 2)).multiplyScalar(o.wave * j_(c, i) * this.scale); p.addScaledVector(_w, h); } p.lerp(rp, 1 - Math.exp(-st * h * 60 * (1 - i / (n + 2)))); }
    for (let g = 0; g < 3; g++) for (let i = 1; i <= n; i++) { const L = c.j[i - 1].len * this.scale; _v.copy(P[i]).sub(P[i - 1]); const d = _v.length() || 1e-6; P[i].copy(P[i - 1]).addScaledVector(_v, L / d); }
    const w = pw.clone(); for (let i = 0; i < n; i++) { const j = c.j[i], q0 = w.clone().multiply(j.r); _v.copy(Y).applyQuaternion(q0); _w.copy(P[i + 1]).sub(P[i]).normalize(); _q.setFromUnitVectors(_v, _w); const q = _q.clone().multiply(q0); j.b.quaternion.copy(w).invert().multiply(q); w.copy(q); }
  }
  /** two-bone reach (plus a foot that follows): puts the end of the chain on a point, knee towards `pole` */
  reach(c: Chain | undefined, to: THREE.Vector3, pole: THREE.Vector3, k = 1) {
    if (!c || c.j.length < 2 || k <= 0) return; const [a, b] = c.j, par = a.b.parent!; par.updateWorldMatrix(true, false); const A = a.b.getWorldPosition(new V3()), tail = c.j.slice(1).reduce((s, j) => s + j.len, 0) * this.scale, l1 = a.len * this.scale, l2 = tail; const d = to.clone().sub(A), D = clamp(d.length(), Math.abs(l1 - l2) + 1e-3, (l1 + l2) * .995); d.normalize(); const x = (l1 * l1 + D * D - l2 * l2) / (2 * D), h = Math.sqrt(Math.max(0, l1 * l1 - x * x)); const p = pole.clone().addScaledVector(d, -pole.dot(d)); if (p.lengthSq() < 1e-6) p.set(0, 1, 0); p.normalize(); const K = A.clone().addScaledVector(d, x).addScaledVector(p, h), E = A.clone().addScaledVector(d, D);
    const w = par.getWorldQuaternion(new Q4()); const aim = (j: Joint, from: THREE.Vector3, t: THREE.Vector3) => { const q0 = w.clone().multiply(j.r); _v.copy(Y).applyQuaternion(q0); _w.copy(t).sub(from).normalize(); _q.setFromUnitVectors(_v, _w); const q = _q.clone().multiply(q0), l = w.clone().invert().multiply(q); j.b.quaternion.slerp(l, k); w.multiply(j.b.quaternion); }; aim(a, A, K); aim(b, K, E); for (let i = 2; i < c.j.length; i++) { const j = c.j[i]; j.b.quaternion.slerp(j.r, k); }
  }
  dispose() { this.mat.dispose(); this.root.removeFromParent(); }
}
const j_ = (c: Chain, i: number) => c.j[Math.min(i, c.j.length) - 1].len;
export const AX = { x: new V3(1, 0, 0), y: new V3(0, 1, 0), z: new V3(0, 0, 1) };
/** a swimming spine: a wave that runs towards the tail and grows on the way; side to side (fish) or up and down (whale) */
export function undulate(b: Body, name: string, ph: number, amp: number, o: { up?: boolean; waves?: number; bend?: number; pitch?: number; grow?: number } = {}) { const c = b.chains[name]; if (!c) return; const n = c.j.length; for (let i = 0; i < n; i++) { const t = (i + 1) / n, a = amp * Math.pow(t, o.grow ?? 1.1) * Math.sin(ph - t * (o.waves ?? 1) * 6.283); b.turn(c.j[i], o.up ? AX.x : AX.y, a + (o.up ? (o.pitch || 0) / n : (o.bend || 0) / n)); if (o.up && o.bend) b.turn(c.j[i], AX.y, o.bend / n); else if (!o.up && o.pitch) b.turn(c.j[i], AX.x, o.pitch / n); } }
/** a paddle or a wing: beats about the length of the body, the outer joints a little later, and twists so that it pushes */
export function beat(b: Body, name: string, ph: number, amp: number, side: number, o: { lag?: number; twist?: number; set?: number; fold?: number } = {}) { const c = b.chains[name]; if (!c) return; const n = c.j.length; for (let i = 0; i < n; i++) { const p = ph - i * (o.lag ?? .55); b.turn(c.j[i], AX.z, side * (amp * Math.sin(p) * (i ? .55 : 1) + (i ? 0 : o.set || 0))); if (!i) { b.turn(c.j[0], AX.x, -(o.twist ?? .35) * amp * Math.cos(p)); if (o.fold) b.turn(c.j[0], AX.y, -side * o.fold); } } }
export { damp };
