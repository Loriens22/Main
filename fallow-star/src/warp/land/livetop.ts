import * as THREE from 'three';
import { patch, hooks } from '../../core/assets';
import { groundArrays } from '../../core/terrain';
import { LYRA_LAYERS } from '../../deep/lyralayers';
import { FU } from './flora';
/** What grew below, seen by daylight: the same grounds and colours as `liveMat` in src/deep/live.ts, lit by the sky of the surface. Down a shaft, where no day comes, its own light is what there is */
/** 0 in the day .. 1 where it is dark */ export const DARK = { value: 0 };
/** how much light comes through a sheet of it */ const THRU: Record<string, number> = { leaf: .55, petal: .60, fluff: .40, gill: .45, resin: .45, felt: .12, moss: .16, litter: .2, tallow: .35 };
const made = new Map<string, THREE.MeshStandardMaterial>();
export function liveTop(name: string): THREE.MeshStandardMaterial {
  const was = made.get(name); if (was) return was;
  const q = name.split('_'), L = Math.max(0, LYRA_LAYERS.indexOf(q[1] === 'ly' ? '=ly_teal' : q[1])), c = (h: string) => new THREE.Color('#' + h.slice(0, 6)), o = (k: string) => { const x = q.slice(6).find(v => v[0] === k); return x === undefined ? 0 : +x.slice(1) || 1; }, ar = groundArrays(LYRA_LAYERS.map(n => n[0] === '=' ? n.slice(1) : 'd_' + n)), sw = o('s');
  const m = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, side: o('F') ? THREE.FrontSide : THREE.DoubleSide }); /* F: both faces are drawn, and lit alike */
  patch(m, {
    bake: 'ao', dust: false, vertPars: 'varying vec2 vLU;' + (sw ? 'uniform vec4 uLM;' : ''), uniforms: { gA: { value: ar.a }, gP: { value: ar.p }, uL0: { value: c(q[2]) }, uL1: { value: c(q[3] || q[2]) }, uLT: { value: c(q[4] || q[2]) }, uLK: { value: new THREE.Vector4(L, +(q[5] || 0), o('b'), THRU[q[1]] || 0) }, uLM: { value: new THREE.Vector4(sw, 0, 0, 0) }, uLW: { value: o('w') ? .35 : 1 }, uNt: FU.uNt, uDk: DARK },
    vert: 'vLU=uv;' + (sw ? '{float fx=aBake.b*aBake.b*uLM.x*(.4+uWind.z);vec3 lO=(modelMatrix*vec4(transformed,1.)).xyz;transformed+=vec3(sin(uTime*.9+lO.y*.4),.2*sin(uTime*1.3),cos(uTime*.7+lO.x*.3))*fx*.5;}' : ''),
    fragPars: 'precision highp sampler2DArray;varying vec2 vLU;uniform sampler2DArray gA,gP;uniform vec3 uL0,uL1,uLT;uniform vec4 uLK;uniform float uLW,uNt,uDk;vec4 lP;',
    frag: `{float li=uLK.x,lf=smoothstep(10.,70.,length(vWPos-cameraPosition));vec4 a=texture(gA,vec3(vLU,li));lP=texture(gP,vec3(vLU,li));if(lf>0.){vec2 u2=mat2(.8,.6,-.6,.8)*vLU*.21;a=mix(a,texture(gA,vec3(u2,li)),lf*.55);lP=mix(lP,texture(gP,vec3(u2,li)),lf*.45);}
      vec3 me=max(textureLod(gA,vec3(.5,.5,li),9.).rgb,vec3(.01));float lm=dot(a.rgb,vec3(.3,.5,.2))/dot(me,vec3(.3,.5,.2));vec3 rel=mix(vec3(lm),a.rgb/me,.45);float n=texture(gA,vec3(vLU*.11+.31,12.)).a,g=clamp(vBk.g+(n-.5)*.55*(1.-abs(vBk.g*2.-1.)*.6)+(a.a-.5)*.18,0.,1.);
      diffuseColor.rgb*=mix(uL0,uL1,g)*clamp(rel,0.,2.6)*(.80+.42*n);lP.xy=(lP.xy*2.-1.)*(1.-.3*lf);}`
  });
  const f = m.onBeforeCompile, ck = m.customProgramCacheKey; m.onBeforeCompile = (s, r) => {
    f.call(m, s, r); s.fragmentShader = s.fragmentShader.replace('#include <roughnessmap_fragment>', 'float roughnessFactor=clamp(lP.z*uLW,.05,1.);')
      .replace('#include <normal_fragment_maps>', '{vec3 e0=dFdx(-vViewPosition),e1=dFdy(-vViewPosition);vec2 s0=dFdx(vLU),s1=dFdy(vLU);vec3 a1=cross(e1,normal),a0=cross(normal,e0),T=a1*s0.x+a0*s1.x,B=a1*s0.y+a0*s1.y;float dt=max(dot(T,T),dot(B,B)),k=dt<1e-20?0.:inversesqrt(dt);normal=normalize(T*(lP.x*k)-B*(lP.y*k)+normal*sqrt(max(.12,1.-dot(lP.xy,lP.xy))));}')
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
      {vec3 vd=normalize(vWPos-cameraPosition),dc=diffuseColor.rgb;float ao=vBk.r*lP.w,tl=.07+.60*pow(clamp(dot(vd,uSunDir)*.5+.5,0.,1.),3.5);totalEmissiveRadiance+=dc*uLT*(uSunCol*tl*(.3+.7*ao)+uDay*.55*(.4+.6*ao))*uLK.w;
      float bt=pow(.5+.5*cos(6.2832*fract(uTime/41.)),60.);totalEmissiveRadiance+=dc*uLT*(uLK.y*(.35+.65*vBk.g)+uLK.z*.22*bt)*(.20+1.3*max(uNt,uDk));}`);
  };
  m.customProgramCacheKey = () => ck.call(m) + 'lt' + (sw ? 's' : ''); m.name = name; made.set(name, m); return m;
}
hooks.live = liveTop;
/** one blade of moss, a metre long and one wide until it is scaled: five corners */
const blade = (() => { let g: THREE.BufferGeometry | null = null; return () => { if (g) return g; g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, 0, 0, 1, 0, 0, -.7, .5, .06, .7, .5, .06, 0, 1, .26], 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute([0, .9, .3, 0, .9, .3, 0, .92, .35, 0, .92, .35, 0, .85, .5], 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute([0, 0, .002, 0, 0, .01, .002, .01, .001, .02], 2)); g.setAttribute('aBake', new THREE.Float32BufferAttribute([.5, .30, 0, 1, .5, .30, 0, 1, .8, .55, 0, 1, .8, .55, 0, 1, 1, .85, 0, 1], 4)); g.setIndex([0, 1, 3, 0, 3, 2, 2, 3, 4, 0, 3, 1, 0, 2, 3, 2, 4, 3]); return g; }; })();
/** a coat of short moss, grown on every mossy face of `root` when the place is built: so many blades to the square metre, so long, so wide. `keep`: where it may grow (in the measure of the part) */
export function turf(root: THREE.Object3D, per: number, len: [number, number], w: number, keep?: (p: THREE.Vector3, n: THREE.Vector3) => boolean) {
  const out: THREE.InstancedMesh[] = [], L: THREE.Mesh[] = []; root.traverse(o => { const m = o as THREE.Mesh; if (m.isMesh && !(m as any).isInstancedMesh && /^LIVE_moss/.test((m.material as THREE.Material).name)) L.push(m); });
  let sd = 4711; const R = () => (sd = (sd * 16807) % 2147483647) / 2147483647; const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), n = new THREE.Vector3(), na = new THREE.Vector3(), nb = new THREE.Vector3(), nc = new THREE.Vector3(), p = new THREE.Vector3(), d = new THREE.Vector3(), x = new THREE.Vector3(), z = new THREE.Vector3(), M = new THREE.Matrix4(), col = new THREE.Color();
  for (const m of L) {
    const g = m.geometry, P = g.attributes.position, N = g.attributes.normal, A = g.attributes.aBake, I = g.index!, T = I.count / 3, cum = new Float32Array(T); let S = 0; for (let i = 0; i < T; i++) { a.fromBufferAttribute(P, I.getX(i * 3)); b.fromBufferAttribute(P, I.getX(i * 3 + 1)); c.fromBufferAttribute(P, I.getX(i * 3 + 2)); /* leaves of fern and the like are not ground */ const ar = b.sub(a).cross(c.sub(a)).length() * .5; cum[i] = S += ar; }
    const k = Math.min(60000, Math.round(S * per)); if (k < 20) continue; const G = new THREE.InstancedMesh(blade(), liveTop((m.material as THREE.Material).name.split('_').concat(['0', 'F']).filter((v, i, A) => !(v === '0' && A.length > 7)).join('_')), k); let j = 0;
    for (let i = 0; i < k; i++) {
      const s = (i + R()) / k * S; let lo = 0, hi = T - 1; while (lo < hi) { const h = lo + hi >> 1; if (cum[h] < s) lo = h + 1; else hi = h; } const u = Math.sqrt(R()), v = R(), k0 = 1 - u, k1 = u * (1 - v), k2 = u * v, i0 = I.getX(lo * 3), i1 = I.getX(lo * 3 + 1), i2 = I.getX(lo * 3 + 2);
      p.set(0, 0, 0).addScaledVector(a.fromBufferAttribute(P, i0), k0).addScaledVector(b.fromBufferAttribute(P, i1), k1).addScaledVector(c.fromBufferAttribute(P, i2), k2); n.set(0, 0, 0).addScaledVector(na.fromBufferAttribute(N, i0), k0).addScaledVector(nb.fromBufferAttribute(N, i1), k1).addScaledVector(nc.fromBufferAttribute(N, i2), k2).normalize(); if (keep && !keep(p, n)) continue;
      d.set(R() - .5, R() - .5, R() - .5).multiplyScalar(1.1).add(n).normalize(); x.set(R() - .5, R() - .5, R() - .5).cross(d).normalize(); z.crossVectors(x, d); const l = len[0] + (len[1] - len[0]) * R(); M.makeBasis(x.multiplyScalar(w * (.7 + .6 * R())), d.multiplyScalar(l), z.multiplyScalar(l)); p.addScaledVector(n, -.004); M.setPosition(p); G.setMatrixAt(j, M);
      const ao = A ? A.getX(i0) * k0 + A.getX(i1) * k1 + A.getX(i2) * k2 : 1, gr = A ? A.getY(i0) : .5, t = (.45 + .55 * ao) * (.78 + .30 * gr + .24 * R()); G.setColorAt(j, col.setRGB(t * (1 + .22 * (R() - .4)), t, t * (1 - .25 * R()))); j++;
    }
    G.count = j; G.receiveShadow = true; G.castShadow = false; G.userData.keep = true; G.computeBoundingSphere(); m.add(G); out.push(G);
  }
  return out;
}
