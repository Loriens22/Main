import * as THREE from 'three';
import { clamp, smooth } from '../../core/globals';
import { patch } from '../../core/assets';
import type { Surface } from '../../space/surface';
import { FACE, OFF, face, held } from './seramap';
import { FIELD, field } from './fieldmap';
import { SKY_U } from './cumuli';
/** THE GROUND OF THE CLOUD SIDE. Where the posts hold it the cloud has a face: a surface that bears, modelled head by head, lit by the sun, with violet in its folds, and on which whatever stands throws a shadow.
 *  Round it the same cloud goes on as air one can see into (cumuli.ts), and a hand's breadth of it lies on the face as mist. */
const BIG = 24, FINE = 12, CELL = .25;
/** the face of the cloud. Three sizes of heads, cut in the same foam as the clouds; what lies lower is darker and more violet; the sun shines a little way into it */
const PARS = /*glsl*/`precision highp sampler3D;uniform sampler3D uL;uniform float uDt;uniform vec3 uTop,uDeep;uniform vec4 uTn;varying vec3 vLq;varying float vEd;vec3 gCn;float gCl,gSh;
float cfH(vec3 p,float f){float a=texture(uL,p/3.3).r,b=texture(uL,p/1.17+a*.08).r;float h=(1.-a*a)*.215+(1.-b)*.075*min(1.,f*3.);if(f>.01)h+=(1.-texture(uL,p/.53+.37).g)*.012*f;return h;}`;
const FRAG = /*glsl*/`{vec3 q=vLq+vec3(uDt*.012,uDt*.028,-uDt*.009);float D=length(cameraPosition-vWPos),f=1.-smoothstep(3.,22.,D),e=.045+D*.0030;
 if(vEd>7.&&smoothstep(7.,23.,vEd)>fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))))discard;
 float h=cfH(q,f),hx=cfH(q+vec3(e,0.,0.),f),hz=cfH(q+vec3(0.,0.,e),f);vec3 N0=normalize(vWN);gCn=normalize(N0-vec3(hx-h,0.,hz-h)/e*uTn.x);
 /* heads stand in each other's light */ vec2 sd=uSunDir.xz/max(length(uSunDir.xz),1e-3);float te=max(uSunDir.y,.02)/max(length(uSunDir.xz),.05);float s1=cfH(q+vec3(sd.x,0.,sd.y)*.16,0.)-h-te*.16,s2=cfH(q+vec3(sd.x,0.,sd.y)*.45,0.)-h-te*.45;gSh=1.-.62*smoothstep(-.01,.085,max(s1,s2));
 float cl=smoothstep(.07,.235,h);gCl=(.45+.55*cl)*vBk.r;diffuseColor.rgb=mix(uDeep,uTop,smoothstep(.12,.95,gCl));vBk_=mix(.50,1.,cl)*vBk.r;
 /* light that goes in on the far side and comes out here */ vec3 V=normalize(vWPos-cameraPosition);float th=pow(clamp(dot(V,uSunDir),0.,1.),3.),gz=1.-abs(dot(V,N0));/* it scatters: the side turned away is not dark, the crowns are brightest */float wr=clamp(dot(gCn,uSunDir)*.5+.5,0.,1.);totalEmissiveRadiance+=uSunCol*mix(uDeep,uTop,gCl)*(uTn.y*wr*wr*vBk_*(.45+.55*gSh)+uTn.z*th*gz*gz*cl);}`;
function floorMat() {
  const m = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0 }); m.name = 'cloudfloor'; const u = { uL: SKY_U.uL, uDt: SKY_U.uDt, uTop: { value: new THREE.Color(.90, .915, .985) }, uDeep: { value: new THREE.Color(.335, .285, .535) }, uTn: { value: new THREE.Vector4(1.15, .12, .20, 0) } };
  patch(m, { bake: 'ao', dust: false, uniforms: u, vertPars: 'attribute float aEd;varying vec3 vLq;varying float vEd;uniform vec3 uOrg;', vert: `{vec3 o=modelMatrix[3].xyz+uOrg;vLq=position+vec3(o.x,o.y,o.z-${OFF}.);vEd=aEd;}`, fragPars: PARS + 'float vBk_=1.;', frag: FRAG });
  const f = m.onBeforeCompile, ck = m.customProgramCacheKey; m.onBeforeCompile = (s, r) => { f.call(m, s, r); s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_maps>', 'normal=normalize((viewMatrix*vec4(gCn,0.)).xyz);').replace('float bkao=vBk.r;', 'float bkao=vBk_;reflectedLight.directDiffuse*=gSh;reflectedLight.indirectSpecular=vec3(0.);reflectedLight.directSpecular=vec3(0.);'); }; m.customProgramCacheKey = () => ck.call(m) + 'cfl'; m.userData.u = u; return m;
}
interface Tile { x: number; z: number; far: THREE.Mesh; near: THREE.Mesh[]; want: number; used: number }
export class CloudFloor {
  group = new THREE.Group(); mat = floorMat(); tiles: Tile[] = []; private n = 0; private was = new THREE.Vector3(0, -1e6, 0); private job: { t: Tile; g: Generator<void, THREE.Mesh> } | null = null;
  constructor(private s: Surface) {
    const { e } = field(), { n, step, x0, z0 } = FIELD, c = BIG / step; this.group.name = 'cloudfloor';
    for (let j = 0; j + c < n; j += c) for (let i = 0; i + c < n; i += c) { let lo = 99; for (let b = 0; b <= c; b += 2) for (let a = 0; a <= c; a += 2) lo = Math.min(lo, e[(j + b) * n + i + a]); if (lo > 23) continue; const x = x0 + i * step, z = z0 + j * step; const m = this.mesh(x, z, c, step, false); this.tiles.push({ x, z, far: m, near: [], want: 0, used: 0 }); }
    s.root.add(this.group); this.group.visible = false;
  }
  /** the field between its numbers */
  private at(A: Float32Array, x: number, z: number) { const { n, step, x0, z0 } = FIELD, u = clamp((x - x0) / step, 0, n - 1.001), v = clamp((z - z0) / step, 0, n - 1.001), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * n + i; return (A[k] * (1 - a) + A[k + 1] * a) * (1 - b) + (A[k + n] * (1 - a) + A[k + n + 1] * a) * b; }
  private mesh(x: number, z: number, c: number, d: number, fine: boolean) { const g = this.make(x, z, c, d, fine); for (;;) { const r = g.next(); if (r.done) return r.value; } }
  private *make(x: number, z: number, c: number, d: number, fine: boolean): Generator<void, THREE.Mesh> {
    const N = c + 1, W = N + 2, hs = new Float32Array(W * W), fo = new Float32Array(W * W), { h, e } = field(); for (let b = 0; b < W; b++) { for (let a = 0; a < W; a++) { const X = x + (a - 1) * d, Z = z + (b - 1) * d; hs[b * W + a] = face(X, Z, fine ? undefined : this.at(h, X, Z)); fo[b * W + a] = FACE.f; } if (fine) yield; }
    const M = N * N, sk = 4 * c, P = new Float32Array((M + sk) * 3), Q = new Float32Array((M + sk) * 3), K = new Float32Array((M + sk) * 4), E = new Float32Array(M + sk); for (let b = 0; b < N; b++) { for (let a = 0; a < N; a++) { const k = b * N + a, w = (b + 1) * W + a + 1, y = hs[w], X = x + a * d, Z = z + b * d; P[k * 3] = a * d; P[k * 3 + 1] = y; P[k * 3 + 2] = b * d; const gx = (hs[w - 1] - hs[w + 1]) / (2 * d), gz = (hs[w - W] - hs[w + W]) / (2 * d), l = 1 / Math.hypot(gx, 1, gz); Q[k * 3] = gx * l; Q[k * 3 + 1] = l; Q[k * 3 + 2] = gz * l;
      /* how deep between its neighbours */ const H = this.at(h, X, Z); let o = 0; for (const [r, g] of [[3, .6], [7.5, .55]]) { let s = 0; for (const [p, q] of [[r, 0], [-r, 0], [0, r], [0, -r]]) s += Math.max(-r * .8, this.at(h, X + p, Z + q) - H); o += g * s / (4 * r); } const ao = clamp(1 - 2.4 * Math.max(0, o + .01), .25, 1) * (.16 + .84 * smooth(.02, .80, fo[w])); K[k * 4] = ao; K[k * 4 + 1] = K[k * 4 + 2] = ao; K[k * 4 + 3] = 1; E[k] = this.at(e, X, Z); } if (fine) yield; }
    /* a hem, so that no gap shows where two sizes of net meet */ const I: number[] = []; for (let b = 0; b < c; b++) for (let a = 0; a < c; a++) { const k = b * N + a; I.push(k, k + N, k + 1, k + 1, k + N, k + N + 1); } let s = M; const rim: number[] = []; for (let a = 0; a < c; a++) rim.push(a); for (let b = 0; b < c; b++) rim.push(b * N + c); for (let a = c; a > 0; a--) rim.push(c * N + a); for (let b = c; b > 0; b--) rim.push(b * N); for (const k of rim) { P.set([P[k * 3], P[k * 3 + 1] - (fine ? .35 : .9), P[k * 3 + 2]], s * 3); Q.set(Q.subarray(k * 3, k * 3 + 3), s * 3); K.set(K.subarray(k * 4, k * 4 + 4), s * 4); E[s] = E[k]; s++; } for (let i = 0; i < sk; i++) { const a = rim[i], b = rim[(i + 1) % sk], A = M + i, B = M + (i + 1) % sk; I.push(a, b, A, b, B, A); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(Q, 3)); g.setAttribute('aBake', new THREE.BufferAttribute(K, 4)); g.setAttribute('aEd', new THREE.BufferAttribute(E, 1)); g.setIndex(I); g.computeBoundingSphere(); g.computeBoundingBox(); const m = new THREE.Mesh(g, this.mat); m.position.set(x, 0, OFF + z); m.receiveShadow = true; m.castShadow = fine; m.userData.keep = true; this.group.add(m); m.updateMatrixWorld(true); m.visible = false; return m;
  }
  /** near the eye the net is fine: at most one piece of it is made in a picture (or as long as `ms` allows) */
  update(cam: THREE.Vector3, on: boolean, ms = 2.5) {
    if (on && (!this.group.visible || this.was.distanceToSquared(cam) > 400)) ms = 160; this.was.copy(cam); /* one has just come: what lies at one's feet is there at once */ this.group.visible = on; if (!on) return; this.n++; const cx = cam.x, cz = cam.z - OFF, t0 = performance.now(); const d = (t: Tile) => Math.hypot(Math.max(t.x - cx, 0, cx - t.x - BIG), Math.max(t.z - cz, 0, cz - t.z - BIG)); const near = this.tiles.filter(t => (t.want = d(t)) < 30).sort((a, b) => a.want - b.want);
    for (const t of near) t.used = this.n; while (performance.now() - t0 < ms) { if (!this.job) { const t = near.find(t => t.near.length < 4); if (!t) break; const q = t.near.length; this.job = { t, g: this.make(t.x + (q & 1) * FINE, t.z + (q >> 1) * FINE, FINE / CELL, CELL, true) }; } const r = this.job.g.next(); if (r.done) { this.job.t.near.push(r.value); this.job = null; } }
    for (const t of this.tiles) { const f = t.want < 30 && t.near.length === 4; for (const m of t.near) m.visible = f; t.far.visible = !f; if (t.near.length && this.n - t.used > 1800) { for (const m of t.near) { m.removeFromParent(); m.geometry.dispose(); } t.near.length = 0; } }
  }
  dispose() { this.group.traverse(o => (o as THREE.Mesh).geometry?.dispose()); this.group.removeFromParent(); this.mat.dispose(); }
}
