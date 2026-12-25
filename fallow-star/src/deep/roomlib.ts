import * as THREE from 'three';
import type { Dive } from './dive';
import type { PutOpt } from './land';
import type { Glow } from './deep';
import type { Solid } from './ground';
import { crowd, type Ctx, type Field, type Tick } from './fields';
import { OV, OVER, W } from './medium';
import { KEEP, inRm, type Rm } from './realm_mars_far';
/** Tools for furnishing a turned room: places in its own measure (u across, v up, w along), many of a thing with a cheap one far off, a fire, things that move while nobody looks */
export const V3 = THREE.Vector3, M4 = THREE.Matrix4, UP = new V3(0, 1, 0), ONE = new V3(1, 1, 1), V = (x = 0, y = 0, z = 0) => new V3(x, y, z), YA = (a: number) => new THREE.Quaternion().setFromAxisAngle(UP, a);
const _a = V(), _b = V(), PI = Math.PI;
export type Put = PutOpt & { /** height over the room's nought; without it, on the ground */ v?: number; /** where to start looking for the ground */ h?: number; /** up from the ground */ up?: number };
export interface Room {
  r: Rm; P: (u: number, v: number, w: number) => THREE.Vector3; G: (u: number, w: number, h?: number) => THREE.Vector3; M: (p: THREE.Vector3, a?: number, s?: number) => THREE.Matrix4; put: (n: string, u: number, w: number, a?: number, o?: Put) => THREE.Group;
  /** a place in the room's own measure */ at: (p: THREE.Vector3) => THREE.Vector3; /** the nearest place where something `m` across and `h` high has room, to stand it there */ free: (u: number, w: number, m: number, h: number) => [number, number]; /** open for `m` metres round? */ open: (u: number, v: number, w: number, m: number) => boolean; glow: (u: number, v: number, w: number, c: number, i: number, d: number, pri?: number) => Glow; wash: (u: number, v: number, w: number, c: number, i: number, r: number, on?: number) => void; find: (id: string, u: number, v: number, w: number, R: number, name: string, say: string) => void; /** places picked at random, `gap` apart, and off what is already there */ strew: (n: number, gap: number, clear: number, ok?: (u: number, w: number) => boolean) => [number, number][]; taken: [number, number, number][];
}
export function room(C: Ctx, r: Rm): Room {
  const { d, L } = C, R = d.view.realm, taken: [number, number, number][] = (KEEP.get(r) || []).map(q => [...q]), P = (u: number, v: number, w: number) => V(...inRm(r, u, v, w)), G = (u: number, w: number, h = 14) => { const p = P(u, h, w); return L.on(p.x, p.z, p.y); };
  const at = (p: THREE.Vector3) => { const c = Math.cos(r.yaw), s = Math.sin(r.yaw), a = p.x - r.x, b = p.z - r.z; return V(a * c - b * s, p.y - r.y, a * s + b * c); };
  const open = (u: number, v: number, w: number, m: number) => { const p = P(u, v, w); return R.d(p.x, p.y, p.z) > m; };
  const free = (u: number, w: number, m: number, h: number): [number, number] => { for (let q = 0; q < 40; q += 1.5) for (let k = 0; k < (q ? 16 : 1); k++) { const a = u + q * Math.cos(k * PI / 8), b = w + q * Math.sin(k * PI / 8); if ([m + 1, h * .5, h].every(v => open(a, Math.max(m + 1, v), b, m))) return [a, b]; } return [u, w]; };
  return { r, P, G, at, open, free, taken, M: (p, a = 0, s = 1) => new M4().compose(p, YA(r.yaw + a), V(s, s, s)),
    put: (n, u, w, a = 0, o = {}) => { const p = o.v !== undefined ? P(u, o.v, w) : G(u, w, o.h); if (o.up) p.y += o.up; const g = L.put(n, p, { far: 260, ...o, yaw: r.yaw + a }); return g as unknown as THREE.Group; },
    glow: (u, v, w, c, i, dd, pri = 1) => L.glow(P(u, v, w), c, i, dd, pri), wash: (u, v, w, c, i, R0, on = 1.6) => L.wash(P(u, v, w), c, i, R0, on), find: (id, u, v, w, R0, name, say) => L.find(id, P(u, v, w), R0, name, say),
    strew: (n, gap, clear, ok) => { const O: [number, number][] = []; for (let t = 0; t < n * 60 && O.length < n; t++) { const u = (C.r() * 2 - 1) * r.hx * .96, w = (C.r() * 2 - 1) * r.hz * .96; if (ok && !ok(u, w)) continue; if (O.some(q => Math.hypot(q[0] - u, q[1] - w) < gap) || taken.some(q => Math.hypot(q[0] - u, q[1] - w) < q[2] + clear)) continue; const p = G(u, w); if (p.y > r.y + r.H * .5 || !open(u, p.y - r.y + clear + 1, w, clear)) continue; O.push([u, w]); taken.push([u, w, clear]); } return O; },
  };
}
/** a room as a field that is fetched when one comes near */
export const field = (id: string, kit: string, r: Rm, make: Field['make']): Field => ({ id, kit, c: [r.x, r.z], r: Math.hypot(r.hx, r.hz) * 1.05, y: [r.y - 10, r.y + r.H], make });
export interface Spot { m: THREE.Matrix4; k: string; }
/** many of several things: the full ones close to, one plain one for the rest */
export function shelves(C: Ctx, S: Spot[], plain: string, R = 150, o: { far?: number; solid?: boolean; c: THREE.Vector3; r: number }) {
  const { d, L, tick } = C, names = [...new Set(S.map(s => s.k))], P = S.map(s => V().setFromMatrixPosition(s.m)), full = new Map(names.map(n => [n, crowd(d, L.src(n), S.filter(s => s.k === n).length, undefined, /^(?!COL)/)])), low = crowd(d, L.src(plain), S.length, undefined, /^(?!COL)/);
  for (const c of [...full.values(), low]) for (const m of c.meshes) { m.castShadow = c !== low; L.items.push({ o: m, p: o.c, r: o.r, far: o.far ?? 260 }); } if (o.solid !== false) for (const s of S) L.shape(s.k, L.src(s.k), /./, s.m);
  let f = 0; const fill = () => { const e = d.h.e.cam.position, n = new Map(names.map(k => [k, 0])); let q = 0; S.forEach((s, i) => { if (P[i].distanceTo(e) < R) { const k = n.get(s.k)!; full.get(s.k)!.set(k, s.m); n.set(s.k, k + 1); } else low.set(q++, s.m); }); for (const k of names) { const c = full.get(k)!; for (const m of c.meshes) m.count = n.get(k)!; c.done(); } for (const m of low.meshes) m.count = q; low.done(); };
  fill(); tick.push((_d, _t, near) => { if (near < 300 && f++ % 24 === 0) fill(); });
}
const kept = new WeakMap<object, Map<string, Solid>>();
/** a thing that goes about: solid where it is now. Call what comes back when it has moved */
export function mover(d: Dive, name: string, o: THREE.Object3D, only = /^(?!A_|N_)/) { let K = kept.get(d); if (!K) kept.set(d, K = new Map()); o.updateMatrixWorld(true); const k = K.get(name), s = k ? d.g.again(k, name, o.matrixWorld, true) : d.g.add(name, o, only, true); if (s && !k) K.set(name, s); return () => { o.updateMatrixWorld(true); if (s) d.g.move(s, o.matrixWorld); }; }
const NOISE = 'float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1.,0.)),f.x),mix(h2(i+vec2(0.,1.)),h2(i+vec2(1.,1.)),f.x),f.y);}float fb(vec2 p){return vn(p)*.55+vn(p*2.1+3.)*.29+vn(p*4.3+7.)*.16;}';
/** a fire: tongues that turn to whoever looks. `R` across the bed, `h` high */
export function blaze(C: Ctx, p: THREE.Vector3, R: number, h: number, n = 16, far = 300) {
  const c: number[] = [], u: number[] = [], z: number[] = [], I: number[] = []; for (let i = 0; i < n; i++) { const a = i * 2.39996, q = Math.sqrt((i + .3) / n) * R, H = h * (1.12 - .62 * q / R) * (.75 + .5 * C.r()), wd = H * (.52 + .16 * C.r()), s = C.r() * 50; for (const [x, y] of [[0, 0], [1, 0], [1, 1], [0, 1]]) { c.push(Math.cos(a) * q, 0, Math.sin(a) * q); u.push(x, y); z.push(wd, H, s); } const k = i * 4; I.push(k, k + 1, k + 2, k, k + 2, k + 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(c, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); g.setAttribute('sz', new THREE.Float32BufferAttribute(z, 3)); g.setIndex(I); const k = { value: 1 };
  const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, toneMapped: false, uniforms: { ...W, ...OV, uI: k }, vertexShader: 'attribute vec3 sz;varying vec3 vU,w;uniform float uT;void main(){vec3 c=(modelMatrix*vec4(position,1.)).xyz,f=cameraPosition-c;vec3 r=normalize(vec3(f.z,0.,-f.x));float q=.86+.14*sin(uT*(3.1+fract(sz.z)*2.)+sz.z)+.08*sin(uT*9.+sz.z*3.);vec3 P=c+r*(uv.x-.5)*sz.x+vec3(0.,uv.y*sz.y*q,0.);vU=vec3(uv,sz.z);w=P-cameraPosition;gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}',
    fragmentShader: OVER + NOISE + 'varying vec3 vU,w;uniform float uT,uI;uniform vec3 uKc;void main(){vec2 p=vec2((vU.x-.5)*2.,vU.y);float s=vU.z,n=fb(vec2(p.x*1.7+s,p.y*2.3-uT*1.35+s*7.)),n2=fb(vec2(p.x*4.+s*3.,p.y*4.6-uT*2.4));float wd=.66*sqrt(max(0.,1.-p.y))*(.40+.60*smoothstep(0.,.22,p.y));float d=1.-abs(p.x+(n-.5)*1.5*p.y+.10*sin(uT*2.+s+p.y*5.))/(wd+.001);float k=smoothstep(.02,.62,d+(n-.5)*1.5+(n2-.5)*.5)*smoothstep(1.02,.42,p.y+(n-.5)*.7)*smoothstep(0.,.08,p.y);vec3 c=mix(vec3(1.3,.13,.012),vec3(2.7,1.15,.24),smoothstep(.25,1.,k*(1.25-p.y*.8)));c=mix(c,vec3(.5,.6,1.6),.25*smoothstep(.16,0.,p.y));gl_FragColor=vec4(c*k*uI*exp(-uKc*length(w))*over(3.),1.);}' }));
  m.position.copy(p); m.frustumCulled = false; m.renderOrder = 7; C.d.view.scene.add(m); C.L.items.push({ o: m, p: p.clone(), r: R + h, far }); return { m, k };
}
/** soft light standing in the air: sheets of it, from a slit. Each is a quad a-b (above) to c-d (below) */
export function sheets(C: Ctx, Q: [THREE.Vector3, THREE.Vector3, THREE.Vector3, THREE.Vector3][], col: [number, number, number], o: { c: THREE.Vector3; r: number; far?: number; frag?: string; pars?: string; uniforms?: Record<string, any> }) {
  const p: number[] = [], u: number[] = [], I: number[] = []; Q.forEach(([a, b, c, e], i) => { for (const [q, x, y] of [[a, 0, 0], [b, 1, 0], [e, 1, 1], [c, 0, 1]] as [THREE.Vector3, number, number][]) { p.push(q.x, q.y, q.z); u.push(x, y); } const k = i * 4; I.push(k, k + 1, k + 2, k, k + 2, k + 3); });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); g.setIndex(I); const k = { value: 1 };
  const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, toneMapped: false, uniforms: { ...W, ...OV, uI: k, col: { value: new V3(...col) }, ...o.uniforms }, vertexShader: 'varying vec3 P;varying vec2 u;void main(){u=uv;P=position;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}', fragmentShader: OVER + NOISE + 'varying vec3 P;varying vec2 u;uniform float uT,uI;uniform vec3 uKc,col;' + (o.pars || '') + 'void main(){vec3 w=P-cameraPosition;float L=length(w);float k=pow(1.-u.y,1.35);k*=.72+.56*fb(P.xz*.11+vec2(uT*.05,P.y*.14-uT*.10));k*=smoothstep(1.5,9.,L);{/* it is thin: seen flat on there is hardly any of it */vec3 nn=normalize(cross(dFdx(P),dFdy(P)));float c=abs(dot(nn,w/L));k*=.16+.84*exp(-c*3.2);k*=smoothstep(0.,.10,u.x)*smoothstep(1.,.90,u.x);k*=.45+.55*smoothstep(-.35,.45,fb(vec2(u.x*3.1+P.x*.37,P.z*.09+uT*.03)));}' + (o.frag || '') + 'gl_FragColor=vec4(col*k*uI*exp(-uKc*L)*over(3.),1.);}' }));
  m.frustumCulled = false; m.renderOrder = 7; C.d.view.scene.add(m); C.L.items.push({ o: m, p: o.c, r: o.r, far: o.far ?? 200 }); return { m, k };
}
/** which way from one place to another, in the room */
export const facing = (r: Rm, from: THREE.Vector3, to: THREE.Vector3) => Math.atan2(to.x - from.x, to.z - from.z) - r.yaw;
/** the smallest turn from a to b */
export const turn = (a: number, b: number) => Math.atan2(Math.sin(b - a), Math.cos(b - a));
/** does somebody see it, or could they */
export const watched = (d: Dive, p: THREE.Vector3, w = .5, far = 230) => { const c = d.h.e.cam; _a.copy(p).sub(c.position); const l = _a.length(); return l < 14 || l < far && _a.dot(c.getWorldDirection(_b)) / l > w; };
export type { Ctx, Field, Tick };
