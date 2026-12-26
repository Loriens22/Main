import * as THREE from 'three';
import { G } from '../core/globals';
/** light inside the machine that wanders: every lamp knows where in the ship it sits, and a small formula says how bright it is there */
export interface Run { /** reactor 0..1 */ run: { value: number }; /** field 0..1 */ fld: { value: number }; /** distance the light has travelled, metres */ way: { value: number }; /** trouble: 1 flickers */ bad: { value: number }; }
export const newRun = (): Run => ({ run: { value: .3 }, fld: { value: 0 }, way: { value: 0 }, bad: { value: 0 } });
const F: Record<string, string> = {
  /* the orange grid fills cell by cell, amidships first, and breathes along its length */
  grid: 'float c=hash1(floor(vG*vec3(6.,6.,5.)+.5));float d=abs(vG.z-51.5)/7.6;float on=smoothstep(d*.62+c*.16-.02,d*.62+c*.16+.05,uRun);k=on*(.62+.30*sin(vG.z*1.9-uWay*.9)+.16*sin(vG.y*7.+uWay*1.7+c*5.))*(.55+.75*uRun)+.02;',
  wall: 'float i=floor((vG.z-39.)/3.9);float on=smoothstep(i*.055,i*.055+.06,uRun);k=on*(.7+.3*uRun)*(.94+.06*sin(uWay*.7+i*2.1));',
  tubes: 'float p=fract((vG.z*.21-uWay*.11));k=.18+uRun*(.55+1.1*pow(1.-abs(p*2.-1.),9.));',
  /* the segmented column: rings of light climb it, faster the more the field takes */
  col: 'float s=floor(vG.y*2.6);float a=fract(s*.077-uWay*.16),b=fract(s*.031-uWay*.043+.5);k=.30*uRun+.10+(1.25*pow(1.-a,5.)+.55*pow(1.-b,9.))*(.35+.65*uRun)+uFld*.55;',
  knurl: 'float s=floor(vG.y*4.);float a=fract(-s*.05-uWay*.1);k=.16+.5*uRun+.8*pow(1.-a,7.)*uRun+uFld*.4;',
  drum: 'float a=atan(vG.x,vG.z-68.2);float p=fract(a/6.2832*3.-uWay*.06);k=.30+.45*uRun+.7*pow(p,6.)*uRun+uFld*.5;',
  beam: 'k=(.25+.75*uRun)*(.82+.13*sin(vG.y*5.+uWay*4.)+.07*sin(vG.y*17.-uWay*9.))+uFld*.9;',
};
export function glow(root: THREE.Object3D, o: THREE.Object3D, kind: string, r: Run) {
  const inv = root.matrixWorld.clone().invert(); o.traverse(c => { const m = c as THREE.Mesh; if (!m.isMesh) return; const g = m.geometry, P = g.attributes.position, A = new Float32Array(P.count * 3), M = inv.clone().multiply(m.matrixWorld), v = new THREE.Vector3(); for (let i = 0; i < P.count; i++) v.fromBufferAttribute(P, i).applyMatrix4(M).toArray(A, i * 3); g.setAttribute('aG', new THREE.BufferAttribute(A, 3));
    const k = (m.material as THREE.MeshStandardMaterial).clone(); k.name = kind; k.userData = { e0: k.emissiveIntensity }; const f = F[kind] || 'k=1.;'; k.onBeforeCompile = s => { Object.assign(s.uniforms, { uRun: r.run, uFld: r.fld, uWay: r.way, uBad: r.bad, uTime: G.uTime });
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec3 aG;varying vec3 vG;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvG=aG;');
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vG;uniform float uRun,uFld,uWay,uBad,uTime;float hash1(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}').replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\n{float k=1.;${f}k*=1.-uBad*step(.55,fract(sin(floor(uTime*13.)+floor(vG.z*2.))*43758.5))*.85;totalEmissiveRadiance*=max(k,.0);}`); }; k.customProgramCacheKey = () => 'glow' + kind; m.material = k; m.castShadow = false; });
}
