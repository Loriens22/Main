import * as THREE from 'three';
import { G } from '../core/globals';
/** What a voyage leaves on the hull and what the port does about it: a film of dust that lies thickest on what faces forward, the line of the scanner, water that sheets and beads, and the clean dry paint behind it.
 *  Places are counted along the ship: each washing arch stands at some z, and everything ahead of it has been through already. */
export const wash = { /** z of the scanning, the washing and the drying arch along the ship; how much of all this is going on */ z: { value: new THREE.Vector4(-999, -999, -999, 0) }, /** dust on her, 0..1 */ dirt: { value: 0 } };
const PARS = `uniform vec4 uLa;uniform float uDirt;float lq(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}float lr(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(lq(i),lq(i+vec2(1,0)),f.x),mix(lq(i+vec2(0,1)),lq(i+vec2(1,1)),f.x),f.y);}vec3 laG;float laW;`;
const BODY = `{vec3 h=vWPos+uOrg;laG=vec3(0.);laW=0.;float an=atan(h.y,h.x)*12.;vec2 c=vec2(h.z,an);float film=uDirt*(.35+.65*lr(c*.45)*lr(c*vec2(.13,.9)))*(.55+.45*smoothstep(.2,-.9,normalize(vWN).z));
float ragged=(lr(c*1.3)-.5)*1.6;float done=uLa.w*smoothstep(uLa.y+1.5,uLa.y-1.5,h.z+ragged);film*=1.-done;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.30,.27,.235)*(.5+.5*dot(diffuseColor.rgb,vec3(.333))),film*.55);roughnessFactor=mix(roughnessFactor,.92,film*.7);
if(uLa.w>0.){float wet=uLa.w*smoothstep(uLa.y+1.2,uLa.y-.6,h.z+ragged)*smoothstep(uLa.z-1.,uLa.z+7.,h.z+ragged);if(wet>.001){float run=lr(vec2(h.z*2.2+uTime*1.9,an*1.7));float bead=smoothstep(.62,.80,lr(c*vec2(9.,9.)))*smoothstep(uLa.y,uLa.y-14.,h.z);laW=wet;diffuseColor.rgb*=1.-.30*wet;roughnessFactor=mix(roughnessFactor,.05+.16*run+.10*bead,wet*.92);}
float d=h.z-uLa.x;float ln=exp(-d*d*60.)+.35*exp(-abs(d)*3.)*step(d,0.)*(.6+.4*step(.5,fract(an*1.6+h.z*2.)));laG+=vec3(.16,.75,1.)*ln*uLa.w*1.5;}}`;
/** gives the hull's materials these extra steps */
export function launder(o: THREE.Object3D) {
  const seen = new Set<THREE.Material>(); o.traverse(c => { const m = c as THREE.Mesh; if (!m.isMesh || Array.isArray(m.material)) return; const q = m.material as THREE.MeshStandardMaterial; if (!q.isMeshStandardMaterial || q.transparent || seen.has(q) || q.userData.laun) return; seen.add(q); q.userData = { ...q.userData, laun: true }; const was = q.onBeforeCompile, key = q.customProgramCacheKey?.call(q) || '';
    q.onBeforeCompile = (s, r) => { was?.call(q, s, r); if (!/varying vec3 vWN/.test(s.fragmentShader)) return; Object.assign(s.uniforms, { uLa: wash.z, uDirt: wash.dirt, uTime: G.uTime }); s.fragmentShader = s.fragmentShader.replace('void main() {', PARS + '\nvoid main() {').replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\n' + BODY).replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance+=laG;'); }; q.customProgramCacheKey = () => key + 'laun'; q.needsUpdate = true; });
}
