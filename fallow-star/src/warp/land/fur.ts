import * as THREE from 'three';
import { G, isTouch, profile } from '../../core/globals';
import type { Body } from '../../deep/beast';
import { hideMat, type Hide } from './skin';
/** FUR. The skin is drawn again and again, each time a little farther out, and of every layer only the places are kept where a hair is that tall. How long it is stands in the skin itself (green), so that a nose stays a nose. */
let PILE: THREE.DataTexture | null = null;
/** a tile of hairs looked at from above: red how tall the one is that stands here, green its own shade, blue the lock it belongs to */
function pile() {
  if (PILE) return PILE; const N = 256, H = new Float32Array(N * N), T = new Float32Array(N * N), L = new Float32Array(N * N); let s = 7717; const R = () => { s = Math.imul(s ^ s >>> 15, 0x2c1b3c6d) + 0x9e37 | 0; s ^= s >>> 12; return (s >>> 0) / 4294967296; };
  /* locks: hairs near the middle of one stand taller and lean together */ const C = Array.from({ length: 74 }, () => [R() * N, R() * N, R()]), wrap = (a: number) => a - N * Math.round(a / N);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { let d = 1e9, e = 1e9, k = 0; for (const c of C) { const q = Math.hypot(wrap(x - c[0]), wrap(y - c[1])); if (q < d) { e = d; d = q; k = c[2]; } else if (q < e) e = q; } L[y * N + x] = Math.min(1, (e - d) / 15) * (.75 + .25 * k); }
  for (let i = 0; i < 4300; i++) { const X = R() * N, Y = R() * N, r = 1.7 + R() * 1.5, h = (.50 + .50 * Math.pow(R(), .6)) * (.66 + .34 * L[(Y | 0) * N + (X | 0)]), t = R(); for (let y = Math.floor(Y - r); y <= Y + r; y++) for (let x = Math.floor(X - r); x <= X + r; x++) { const q = Math.hypot(x - X, y - Y) / r; if (q >= 1) continue; const j = ((y % N + N) % N) * N + (x % N + N) % N, v = h * Math.pow(1 - q, .55); if (v > H[j]) { H[j] = v; T[j] = t; } } }
  const d = new Uint8Array(N * N * 4); for (let i = 0; i < N * N; i++) { d[i * 4] = H[i] * 255; d[i * 4 + 1] = T[i] * 255; d[i * 4 + 2] = L[i] * 255; d[i * 4 + 3] = 255; } const t = PILE = new THREE.DataTexture(d, N, N); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t;
}
export interface Pelt extends Hide { /** longest hair, in the workshop's units */ len: number; /** tiles across the atlas */ rep: number; /** colour the tips turn to, and how much */ tip: THREE.Color; tipK?: number; }
const MAX = 20;
/** the triangles of a skin that bear fur, ready to be drawn many times over */
function bearing(g: THREE.BufferGeometry) {
  const o = new THREE.InstancedBufferGeometry(); for (const k in g.attributes) o.setAttribute(k, g.attributes[k]); const I = g.index!, B = g.attributes.aBake || g.attributes.color, L: number[] = []; for (let i = 0; i < I.count; i += 3) { const a = I.getX(i), b = I.getX(i + 1), c = I.getX(i + 2); if (Math.max(B.getY(a), B.getY(b), B.getY(c)) > .035) L.push(a, b, c); } o.setIndex(L);
  const n = new Float32Array(MAX); for (let i = 0; i < MAX; i++) n[i] = i + 1; o.setAttribute('aSh', new THREE.InstancedBufferAttribute(n, 1)); o.instanceCount = MAX; o.boundingSphere = g.boundingSphere; o.boundingBox = g.boundingBox; return o;
}
const made = new WeakMap<THREE.BufferGeometry, THREE.InstancedBufferGeometry>(); const got = (g: THREE.BufferGeometry) => { let o = made.get(g); if (!o) made.set(g, o = bearing(g)); return o; };
export function furMat(name: string, o: Pelt, same: any) {
  const m = hideMat(name, { ...o, cell: 0 }, 0, same) as THREE.MeshPhysicalMaterial, soft = profile().msaa > 0, u = { uPile: { value: pile() }, uFurN: { value: 16 }, uFurL: { value: o.len }, uTip: { value: o.tip }, uLean: { value: new THREE.Vector3() }, uRep: { value: o.rep } }; m.userData.f = u; m.side = THREE.FrontSide; m.alphaToCoverage = soft;
  const f = m.onBeforeCompile, ck = m.customProgramCacheKey; m.onBeforeCompile = (s, r) => {
    f.call(m, s, r); Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', 'attribute float aSh;uniform float uFurN,uFurL;uniform vec3 uLean;varying float vSh;\n#include <common>').replace('#include <skinning_vertex>', `#include <skinning_vertex>
      {vSh=aSh/uFurN;vec3 fn=normalize(objectNormal),cb=uLean+vec3(0.,-.34,.95);cb-=fn*dot(cb,fn);float fl=aBake.g*uFurL;transformed+=(fn*vSh*(1.-.22*vSh*length(cb))+cb*(.62*vSh*vSh))*fl;}`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', 'varying float vSh;uniform sampler2D uPile;uniform vec3 uTip;uniform float uRep;vec4 fuP;\n#include <common>').replace(/vec4 diffuseColor\s*=\s*vec4\(\s*diffuse,\s*opacity\s*\);/, x => `${x}
      if(vBk.g<.03)discard;{fuP=texture2D(uPile,vMapUv*uRep);vec2 fw=fwidth(vMapUv*uRep*256.);float wd=clamp(max(fw.x,fw.y)*.55,.10,1.);float fa=clamp((fuP.r-vSh*.94+.02)/(.34*wd)+.5,0.,1.);fa*=smoothstep(.03,.09,vBk.g);
      float ign=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy)+vSh*37.,vec2(.06711056,.00583715))));${soft ? 'if(fa<.03)discard;diffuseColor.a=fa;' : 'if(fa<=ign)discard;'}}`)
      .replace('float roughnessFactor=', `/* deep between the hairs it is dark, at the tips it is light */ diffuseColor.rgb*=mix(.46,1.10,pow(vSh,.75))*(.88+.24*fuP.g)*mix(.90,1.04,fuP.b);diffuseColor.rgb=mix(diffuseColor.rgb,uTip,${(o.tipK ?? .35).toFixed(2)}*vSh*vSh);float roughnessFactor=`)
      .replace('#include <opaque_fragment>', `{vec3 vd=normalize(vWPos-cameraPosition);float fr=pow(1.-clamp(abs(dot(normal,normalize(vViewPosition))),0.,1.),2.2),b=pow(max(dot(vd,uSunDir),0.),3.);outgoingLight+=diffuseColor.rgb*vSh*fr*(uSunCol*(.10+1.15*b)+uDay*.30)*cavAt().x;}\n#include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => ck.call(m) + 'fur' + (soft ? 's' : 'h') + (o.tipK ?? .35); m.name = 'fur ' + name; return m;
}
/** the coat of one animal */
export class Coat {
  m: THREE.SkinnedMesh; mat: THREE.MeshPhysicalMaterial; private lag = new THREE.Vector3(); private near: THREE.BufferGeometry; private far: THREE.BufferGeometry; u: any;
  constructor(public b: Body, name: string, o: Pelt) {
    this.mat = furMat(name, o, b.mat.userData.u); this.u = this.mat.userData.f; this.near = b.near.geometry; this.far = (b.far || b.near).geometry; const m = this.m = new THREE.SkinnedMesh(got(this.far), this.mat); m.castShadow = false; m.receiveShadow = true; m.frustumCulled = false; m.name = 'coat'; b.near.parent!.add(m); m.position.copy(b.near.position); m.quaternion.copy(b.near.quaternion); m.scale.copy(b.near.scale); m.updateMatrixWorld(true); m.bind(b.near.skeleton, b.near.bindMatrix); m.renderOrder = 1;
  }
  /** `vel` in the animal's own frame, units a second; d: how far off one looks at it */
  tick(dt: number, d: number, vel: THREE.Vector3, wind = .1) {
    const n = d < 1.6 ? MAX : d < 5 ? 16 : d < 14 ? 11 : d < 34 ? 7 : 0; this.m.visible = n > 0; if (!n) return; const g = got(d < 1.9 && !isTouch() ? this.near : this.far); if (this.m.geometry !== g) this.m.geometry = g; (g as THREE.InstancedBufferGeometry).instanceCount = n; this.u.uFurN.value = n;
    this.lag.lerp(vel, 1 - Math.exp(-dt * 7)); const t = G.uTime.value; this.u.uLean.value.copy(this.lag).multiplyScalar(-.055).clampLength(0, 1.1); this.u.uLean.value.x += wind * Math.sin(t * 2.3 + this.b.root.position.x * 3); this.u.uLean.value.z += wind * .6 * Math.sin(t * 1.7 + 1.3);
  }
  dispose() { this.mat.dispose(); this.m.removeFromParent(); }
}
