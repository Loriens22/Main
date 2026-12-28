import * as THREE from 'three';
import { tex, patch } from '../../core/assets';
import { FU } from './flora';
import { blocky } from './blocks';
/** Skins of the animals that live in the open, under the sun and the northern light. Maps from the workshop: _a colour; _n bump in red and green, its own light in blue; _m folds, roughness, how much light comes through */
export interface Hide { thru?: number; /** own light by day and by night */ day?: number; night?: number; rough?: number; tint?: [number, number, number]; /** clear as jelly or thin as a veil where the map says so */ glass?: number; /** how dense the clear part is, and its own tint */ veil?: number; tint2?: [number, number, number]; /** wet look, 0..1, can change */ wet?: number; /** lattice in the block look, metres */ cell?: number; bump?: number; /** light that runs along it: speed, waves, depth */ run?: [number, number, number]; }
export function hideMat(name: string, o: Hide = {}, part = 0, same: any = null) {
  const S = (k: string) => tex(`tex/b_${name}_${k}.webp`, k === 'a', false), m = new THREE.MeshPhysicalMaterial({ map: S('a'), normalMap: S('n'), roughnessMap: S('m'), roughness: o.rough ?? 1, metalness: 0 }); if (o.glass) { m.transparent = true; m.depthWrite = part !== 2; }
  const u = { uGl: { value: 1 }, uGx: { value: 0 }, uWe: { value: o.wet || 0 }, uFade: { value: 1 }, uNt: FU.uNt, ...(same || {}) }; m.userData.u = u; const T = (part === 2 && o.tint2) || o.tint || [1, 1, 1], R = o.run || [0, 0, 0];
  patch(m, { bake: 'ao', dust: false, uniforms: u, fragPars: 'uniform float uGl,uGx,uWe,uFade,uNt;float gEm=0.;vec3 gM=vec3(1.);', frag: `gM=texture2D(roughnessMap,vRoughnessMapUv).rgb;${part ? `if(gM.b${part === 1 ? '>' : '<='}.72)discard;` : ''}diffuseColor.rgb*=vec3(${T.map(v => v.toFixed(3)).join()})*mix(.55,1.18,gM.r);diffuseColor.rgb*=1.-.28*uWe;${part ? '' : `if(uFade<.999){float ig=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))));if(ig>uFade)discard;}`}` });
  const f = m.onBeforeCompile, ck = m.customProgramCacheKey; m.onBeforeCompile = (s, r) => {
    f.call(m, s, r); s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_maps>', `{vec3 mn=texture2D(normalMap,vNormalMapUv).xyz;gEm=mn.z;vec3 q=vec3((mn.xy*2.-1.)*${(o.bump ?? 1).toFixed(2)},0.);q.z=sqrt(max(1.-dot(q.xy,q.xy),.05));normal=normalize(tbn*q);}`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=roughness*mix(gM.g,gM.g*.22+.05,uWe);')
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
      {vec3 vd=normalize(vWPos-cameraPosition),dc=diffuseColor.rgb;float tl=.10+.55*pow(clamp(dot(vd,uSunDir)*.5+.5,0.,1.),3.);totalEmissiveRadiance+=dc*(uSunCol*tl+uDay*.40)*cavAt().x*gM.b*${(o.thru ?? .5).toFixed(2)}*(.35+.65*vBk.r);
      float ru=1.-${R[2].toFixed(2)}+${R[2].toFixed(2)}*pow(.5+.5*sin(uTime*${R[0].toFixed(2)}-vBk.g*${R[1].toFixed(2)}),3.);totalEmissiveRadiance+=dc*gEm*ru*(mix(${(o.day ?? .15).toFixed(2)},${(o.night ?? 1.4).toFixed(2)},uNt)*uGl+uGx);}`)
      .replace('#include <opaque_fragment>', `${part === 2 ? `{float fr=pow(1.-abs(dot(normal,normalize(vViewPosition))),1.5);diffuseColor.a=clamp(${(o.veil ?? .62 - (o.glass || 1) * .30).toFixed(2)}+.62*fr+gEm*.35*(uNt*uGl+uGx),.05,.97)*uFade;}` : ''}\n#include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => ck.call(m) + 'hide' + JSON.stringify([o.thru, o.day, o.night, T, o.glass, o.bump, R, part, o.veil]); m.name = 'hide ' + name; return blocky(m, part === 2 ? 0 : o.cell ?? .07, 52, part !== 2);
}
