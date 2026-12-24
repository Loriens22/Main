import * as THREE from 'three';
import { tex } from '../core/assets';
import { profile } from '../core/globals';
/** What fills a deep place: sea water on Tarn, dusty air on Mars. Every material down there is lit through it.
 *  Kd: how fast daylight fades with depth. Kc: what a line of sight loses. Kl: what a lamp's light loses on its way to the wall. All per metre, red green blue. */
export const W = {
  uKd: { value: new THREE.Vector3(.075, .0195, .0155) }, uKc: { value: new THREE.Vector3(.078, .031, .027) }, uKl: { value: new THREE.Vector3(.040, .012, .0105) }, uE0: { value: new THREE.Vector3(1, 1, 1) }, uSca: { value: new THREE.Vector3(.0065, .0098, .0108) }, uAmb: { value: new THREE.Vector3(.0006, .0009, .0012) }, uGlow: { value: new THREE.Vector3(0, 0, 0) }, /** the same overhead and underfoot */ uGlowU: { value: new THREE.Vector3(0, 0, 0) }, uGlowN: { value: new THREE.Vector3(0, 0, 0) }, /** how thick the lamp's own beam looks */ uHaze: { value: 1 },
  /** what has settled on everything */ uSiltC: { value: new THREE.Vector3(.235, .225, .185) },
  uSurf: { value: 0 }, uOpen: { value: 1 }, uSunW: { value: new THREE.Vector3(.2, .95, .2).normalize() }, uT: { value: 0 }, uCaus: { value: 1 },
  /** last call of the sounder: where from and how far it has run; strength, spacing of the contour lines */
  uSon: { value: new THREE.Vector4(0, 0, 0, -1) }, uSonK: { value: new THREE.Vector4(0, 4, 0, 0) }, uSonC: { value: new THREE.Vector3(1.0, .78, .46) }, uFlow: { value: new THREE.Vector4(1, 0, .3, 0) },
  /** open air instead of a dark medium (Jupiter): on, how thick the clouds are, how far they are drawn. Then the block of weather, and the colours of the sky: level, overhead, underfoot, round the sun */
  uAirK: { value: new THREE.Vector4(0, 1, 6500, 0) }, uVol: { value: null as THREE.Data3DTexture | null }, uAirH: { value: new THREE.Vector3() }, uAirZ: { value: new THREE.Vector3() }, uAirN: { value: new THREE.Vector3() }, uAirSun: { value: new THREE.Vector3() }, /** sun and sky on a cloud, by height */ uAirL: { value: Array.from({ length: 8 }, () => new THREE.Vector3()) }, uAirU: { value: Array.from({ length: 8 }, () => new THREE.Vector3()) }, uAirB: { value: new THREE.Vector4(4600, 5400, 5360, 0) },
};
{ const t = new THREE.Data3DTexture(new Uint8Array([0, 255, 255, 0]), 1, 1, 1); t.needsUpdate = true; W.uVol.value = t; }
export const AIR = W;
/** What is thin (mist, sparks, rain, bubbles, glass) is laid over the finished sky, or the clouds behind it would be painted over it. It has to find out for itself what stands in front: depth of the picture, the clouds and how far they are */
export const OV = { uOvD: { value: null as THREE.Texture | null }, uOvC: { value: null as THREE.Texture | null }, uOvT: { value: null as THREE.Texture | null }, uOvP: { value: new THREE.Vector4(0, 0, 0, 0) }, uOvI: { value: new THREE.Matrix4() } };
export const OVER = /*glsl*/`uniform sampler2D uOvD,uOvC,uOvT;uniform vec4 uOvP;uniform mat4 uOvI;
float over(float soft){if(uOvP.z<.5)return 1.;float Z=1./gl_FragCoord.w;vec2 u=gl_FragCoord.xy*uOvP.xy;float z=texture2D(uOvD,u).r;float w=9000.;if(uOvP.w>.5?z>1e-9:z<.9999999){vec4 q=uOvI*vec4(u*2.-1.,uOvP.w>.5?z:z*2.-1.,1.);w=-q.z/q.w;}float k=smoothstep(0.,soft,w-Z);vec4 c=texture2D(uOvC,u);float d=texture2D(uOvT,u).r*1000.;return k*mix(1.,c.a,smoothstep(d*.6,d*1.25,Z));}`;
export const PARS = /*glsl*/`uniform vec3 uKd,uKc,uKl,uE0,uSca,uAmb,uSunW,uSonC,uGlow,uGlowU,uGlowN;uniform float uSurf,uOpen,uT,uCaus;uniform vec4 uSon,uSonK,uFlow,uAirK;uniform vec3 uAirH,uAirZ,uAirN,uAirSun;
/* the sky in a direction, as seen from the height of the eye */
vec3 airAt(vec3 d){vec3 c=d.y>0.?mix(uAirH,uAirZ,sqrt(d.y)):mix(uAirH,uAirN,sqrt(-d.y));float s=max(dot(d,uSunW),0.);return c+uAirSun*(.10*pow(s,6.)+.34*pow(s,70.));}
/* what the dark is made of, by direction */
vec3 glowAt(vec3 d){return d.y>0.?mix(uGlow,uGlowU,smoothstep(0.,.85,d.y)):mix(uGlow,uGlowN,smoothstep(0.,.75,-d.y));}
vec3 dayAt(float y){return uE0*exp(-uKd*max(0.,uSurf-y));}
/* daylight scattered into a line of sight, summed exactly along it */
vec3 murk(vec3 ro,vec3 rd,float L,float open){if(uAirK.x>.5)return airAt(rd)*(1.-exp(-uKc*L))+(uAmb+uGlow)*(1.-exp(-uKc*L));vec3 k=max(uKc-uKd*rd.y,vec3(.0008));float c=dot(rd,uSunW);float ph=.62+.5*pow(max(c,0.),3.)+1.5*pow(max(c,0.),24.);return uSca*dayAt(ro.y)*open*ph*(1.-exp(-k*L))/k+(uAmb*.6+glowAt(rd))*(1.-exp(-uKc*L));}`;
const LF = (sss = false) => { let s = THREE.ShaderChunk.lights_fragment_begin; const need = (a: string) => { if (!s.includes(a)) console.warn('light loop changed', a); };
  const pt = 'getPointLightInfo( pointLight, geometryPosition, directLight );', sp = 'getSpotLightInfo( spotLight, geometryPosition, directLight );', di = 'getDirectionalLightInfo( directionalLight, directLight );'; [pt, sp, di].forEach(need);
  if (sss) { const rd = 'RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );'; need(rd); s = 'vec3 dTr=vec3(0.);' + s.split(rd).join(rd + 'dTr+=directLight.color*(max(0.,dot(-geometryNormal,directLight.direction))*.8+.35*pow(max(0.,dot(-geometryViewDir,normalize(directLight.direction+geometryNormal*.25))),4.));'); }
  return s.replace(pt, pt + 'directLight.color*=exp(-uKl*length(pointLight.position-geometryPosition));').replace(sp, sp + 'directLight.color*=exp(-uKl*length(spotLight.position-geometryPosition));').replace(di, di + 'directLight.color*=dSun;'); };
export interface DeepOpt { /** extra code */ vertPars?: string; vert?: string; fragPars?: string; /** after the colour has been read */ frag?: string; /** changes roughness, metal and the normal */ rough?: string; normal?: string; glow?: string; uniforms?: Record<string, any>; key?: string; open?: string; ao?: string; /** 1 rock drawn with contour lines by the sounder, 2 a living thing: only its outline */ son?: 1 | 2; lampless?: boolean; /** light that shines through thin parts from behind is gathered in dTr */ sss?: boolean; }
/** makes any standard material live in the medium */
export function deepen<T extends THREE.MeshStandardMaterial>(m: T, o: DeepOpt = {}): T {
  m.fog = false; const key = 'deep|' + (o.key || '') + '|' + (o.son || '') + '|' + (o.vert?.length || 0) + '|' + (o.frag?.length || 0) + '|' + (o.glow?.length || 0) + (o.open || '') + (o.ao || '') + (o.sss ? 'sss' : '') + (o.normal || '').length; m.customProgramCacheKey = () => key;
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, W, { uCausT: { value: tex('tex/caustic.webp') } }, o.uniforms || {}); m.userData.shader = s;
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\nvarying vec3 vDP;uniform float uT;uniform vec4 uFlow;${o.vertPars || ''}`).replace('#include <begin_vertex>', `#include <begin_vertex>\n${o.vert || ''}`).replace('#include <project_vertex>', `#include <project_vertex>\nvDP=(mvPosition.xyz)*mat3(viewMatrix)+cameraPosition;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec3 vDP;uniform sampler2D uCausT;uniform highp sampler3D uVol;uniform vec4 uAirB;${PARS}vec4 airBlk(vec3 p){return texture(uVol,vec3((p.x+uAirB.x)/(2.*uAirB.x),(p.y+uAirB.y)/uAirB.z,(p.z+uAirB.x)/(2.*uAirB.x)));}${o.fragPars || ''}`)
      .replace('#include <color_fragment>', `#include <color_fragment>\nfloat dOpen=${o.open || 'uOpen'},dAO=1.;${o.frag || ''}`)
      .replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>\n${o.rough || ''}`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\n${o.normal || ''}`)
      .replace('#include <lights_fragment_begin>', `vec3 dSun=vec3(0.);{float dp=max(0.,uSurf-vDP.y);if(uAirK.x>.5){float s=airBlk(vDP).g;dSun=exp(-uKd*dp)*s*s;}else if(dOpen>0.&&dp<260.){dSun=exp(-uKd*dp)*dOpen;if(uCaus>0.){vec2 cu=(vDP.xz-uSunW.xz*(vDP.y-uSurf)/max(uSunW.y,.2));float sh=exp(-dp*.030);float a=texture2D(uCausT,cu*.083+uT*vec2(.031,.017)).r,b=texture2D(uCausT,cu*mat2(.8,.6,-.6,.8)*.061-uT*vec2(.019,.027)).r;float c=min(a,b);float s2=smoothstep(.0,.35,dp/8.);dSun*=mix(1.,.38+c*c*13.,sh*s2*uCaus);}}}\n${LF(o.sss)}`)
      .replace('#include <aomap_fragment>', `#include <aomap_fragment>\n${o.ao || ''}{vec3 wn=inverseTransformDirection(normal,viewMatrix);if(uAirK.x>.5){float up=airBlk(vDP).b;up=.22+.78*up*up;reflectedLight.indirectDiffuse+=material.diffuseColor*((wn.y>0.?mix(uAirH,uAirZ,wn.y*.7):mix(uAirH,uAirN,-wn.y*.9))*up*.86+(uAmb+uGlow*1.5))*dAO;reflectedLight.directDiffuse*=mix(1.,dAO,.35);}else reflectedLight.indirectDiffuse+=material.diffuseColor*(dayAt(vDP.y)*dOpen*(.10+.42*(.5+.5*wn.y))+uAmb*(.62+.55*wn.y+.25*wn.y*wn.y)+glowAt(normalize(wn+vec3(0.,.12,0.)))*.85)*dAO;if(uAirK.x<=.5)reflectedLight.directDiffuse*=mix(1.,dAO,.45);reflectedLight.directSpecular*=dAO;}`)
      .replace('#include <opaque_fragment>', `{vec3 vv=vDP-cameraPosition;float L=length(vv);vec3 rd=vv/max(L,1e-3);${o.glow || ''}
        outgoingLight=outgoingLight*exp(-uKc*L)+murk(cameraPosition,rd,L,uOpen);
        if(uSonK.x>.001){float sd=distance(vDP,uSon.xyz),fr=uSon.w-sd;if(fr>0.){float ring=exp(-fr*fr/9.)*1.6,tr=exp(-fr/70.)*.55;${o.son === 2 ? `float rim=pow(1.-abs(dot(normal,normalize(vViewPosition))),1.6);float ln=rim*1.8+.12;` : `vec3 g=vec3(vDP.y/uSonK.y,vDP.xz/(uSonK.y*8.));vec3 fw=max(fwidth(g),vec3(1e-5)),a=abs(fract(g-.5)-.5)/fw;vec3 l3=(1.-smoothstep(vec3(.55),vec3(1.5),a))*(1.-smoothstep(vec3(.16),vec3(.42),fw));float big=1.-smoothstep(.9,2.1,abs(fract(vDP.y/uSonK.y/5.-.5)-.5)/fwidth(vDP.y/uSonK.y/5.));float ln=max(max(l3.x*.55,big*step(fw.x,2.)),max(l3.y,l3.z)*.16)+.03;`}outgoingLight+=uSonC*ln*(ring+tr)*uSonK.x*exp(-L*.006);}}
        if(!(dot(outgoingLight,vec3(1.))<4e3))outgoingLight=vec3(0.);}\n#include <opaque_fragment>`);
  }; return m;
}
export const pointCount = () => profile().msaa === 0 ? 3 : profile().msaa === 2 ? 5 : 8;
