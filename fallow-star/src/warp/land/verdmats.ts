import * as THREE from 'three';
import { groundArrays } from '../../core/terrain';
import { plantMat, type Look } from './flora';
import { VE } from './verdantis';
/** The skins of Verdantis' plants. Wet things all of them, most of them nearly black against the light; what light there is comes through the leaves, or out of them. */
/** both suns stand close together. The weaker one throws no shadow of its own and is reckoned here, together with the water that hangs on everything */
function second<T extends THREE.Material>(m: T, tag = '', /** share of the sky's light that is left close to the ground */ low = .36, spec = '') { const f = m.onBeforeCompile, ck = m.customProgramCacheKey; m.onBeforeCompile = (s, r) => { f.call(m, s, r); s.uniforms.uB = VE.uB; s.uniforms.uBc = VE.uBc; s.uniforms.uLv = VE.uLv;  s.fragmentShader = s.fragmentShader.replace('void main() {', 'uniform vec3 uB,uBc;' + (/uniform float uLv;/.test(s.fragmentShader) ? '' : 'uniform float uLv;') + '\nvoid main() {').replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n{vec3 nw=inverseTransformDirection(normal,viewMatrix);totalEmissiveRadiance+=diffuseColor.rgb*uBc*max(dot(nw,uB),0.)*vBk.r*.8;}').replace('#include <aomap_fragment>', '#include <aomap_fragment>\n{float oc=mix(' + low.toFixed(2) + ',1.,smoothstep(.25,5.,vWPos.y+uOrg.y-uLv));reflectedLight.indirectDiffuse*=oc;reflectedLight.indirectSpecular*=oc*oc;' + spec + '}'); }; m.customProgramCacheKey = () => ck.call(m) + 'v2' + tag; return m; }
/** the valves of a pod open and shut by a hand's breadth, once in a couple of minutes, each tree at its own time */
const FLEX = '{float k=(aBake.g-.5)*2.;if(abs(k)>.004){float o=sin(uTime*.047+aF.y*6.2832)*.5+sin(uTime*.021+aF.y*17.)*.5;o=o*o*o*.5+o*.5;transformed.y+=k*o*.85;transformed.y+=k*sin(uTime*.9+aF.y*40.+position.x*.3)*.018;}}';
const WET = '{float tp=smoothstep(.15,.9,normalize(vWN).y);diffuseColor.rgb*=.80+.34*vF.y;diffuseColor.rgb*=mix(1.,.80,tp);}';
const WIDE = `{vec3 wp=vWPos+uOrg;float g=texture2D(map,vec2(wp.x+wp.z,wp.y)*.023).g+texture2D(map,vec2(wp.z-wp.x*.3,wp.y*.7)*.0071).g;diffuseColor.rgb*=.50+g*GAIN;}`;
const TRI = (L: string, s: string) => `(texture(gA,vec3(P.zy*${s},${L}))*b.x+texture(gA,vec3(P.xz*${s},${L}))*b.y+texture(gA,vec3(P.xy*${s},${L}))*b.z)`;
const RP = `precision highp sampler2DArray;uniform sampler2DArray gA,gP;uniform float uLv;float gRo=.8,gCv=1.;vec3 gDn=vec3(0.);
vec3 triN(vec3 P,vec3 b,float L){vec4 x=texture(gP,vec3(P.zy,L)),y=texture(gP,vec3(P.xz,L)),z=texture(gP,vec3(P.xy,L));gRo=x.z*b.x+y.z*b.y+z.z*b.z;gCv=x.w*b.x+y.w*b.y+z.w*b.z;vec2 a=x.xy*2.-1.,c=y.xy*2.-1.,d=z.xy*2.-1.;return vec3(0.,-a.y,a.x)*b.x+vec3(c.x,0.,-c.y)*b.y+vec3(d.x,-d.y,0.)*b.z;}`;
const ROCK = `{vec3 P=vWPos+uOrg,n=normalize(vWN+1e-5),b=pow(abs(n),vec3(5.));b/=b.x+b.y+b.z;float ds=length(vWPos-cameraPosition),L=vWPos.y+uOrg.y-uLv;
  vec4 c=${TRI('3.', '.31')},c2=${TRI('3.', '.047')},m=${TRI('1.', '.42')};vec3 q=c.rgb*(.40+1.5*c2.g);gDn=triN(P*.31,b,3.)*(1.-smoothstep(40.,160.,ds)*.6);
  /* crisp pale faces where it broke, moss on what looks up, slime where the water has stood */ float mo=smoothstep(.30,.62,vBk.g*1.15+(m.a-.5)*.55+(c2.a-.5)*.4);q=mix(q*1.12,m.rgb*vec3(.85,1.,.88),mo);gRo=mix(gRo*.55+.10,.72,mo);float w=smoothstep(.55,.06,L+(c.a-.5)*.35);q*=mix(1.,.34,w);gRo=mix(gRo,.12,w);diffuseColor.rgb=q*mix(1.,gCv,.8);gEm=0.;}`;
const RNOR = '{vec3 wn=inverseTransformDirection(normal,viewMatrix);wn=normalize(wn+gDn*.80);normal=normalize((viewMatrix*vec4(wn,0.)).xyz);}';
/** thin clear stuff: hardly there where one looks straight through it, bright along its edge and its ribs */
function clearSkin(l: Look, tag: string, gain: number, order = 5) {
  const m = second(plantMat(l), tag); m.transparent = true; m.depthWrite = false; m.alphaTest = 0; m.side = THREE.DoubleSide; const f = m.onBeforeCompile; m.onBeforeCompile = (s, r) => { f.call(m, s, r); s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', `{vec3 v=normalize(cameraPosition-vWPos);float fr=pow(1.-abs(dot(v,normalize(vWN))),2.5);diffuseColor.a=clamp(diffuseColor.a*${gain.toFixed(2)}+.05+fr*.60,0.,.96);outgoingLight+=(uDay*.30+uSunCol*.07)*fr+uDay*diffuseColor.rgb*.16;}\n#include <opaque_fragment>`); }; m.userData.order = order; return m;
}
let mats: Record<string, THREE.Material> | null = null;
export function verdMats(layers: string[]) {
  if (mats) return mats; const ar = groundArrays(layers), gu = { gA: { value: ar.a }, gP: { value: ar.p }, uLv: VE.uLv };
  return mats = {
    VDHORN: second(plantMat({ t: 'vdhorn', vt: FLEX, thru: .22, glow: 0, day: 0, nrm: 1.25, frag: WET + 'diffuseColor.rgb*=.82;', key: 'h' }), 'h'),
    VDTHROAT: second(plantMat({ t: 'card_vdleaf', vt: FLEX, two: true, thru: .75, glow: .55, day: .06, nrm: .8, repeat: false, frag: '{float lu=dot(diffuseColor.rgb,vec3(.3,.6,.1)),e=smoothstep(.55,.98,abs(fract(vMapUv.x*8.)-.5)*2.);diffuseColor.rgb=lu*mix(vec3(.40,.56,.34),vec3(1.05,1.02,.62),max(e,1.-vBk.b))*mix(.45,1.,smoothstep(.15,.85,vMapUv.y));}', key: 't' }), 't'),
    VDBARK: second(plantMat({ t: 'vdbark', sway: .5, glow: .5, day: .02, nrm: 1.3, frag: WIDE.replace('GAIN', '1.5') + WET, key: 'b' }), 'b'),
    VDSHELL: second(plantMat({ t: 'vdshell', two: true, sway: .10, thru: .80, glow: .12, day: .01, nrm: 1.0, frag: 'diffuseColor.rgb*=mix(vec3(.30,.38,.44),vec3(.50,.50,.46),vF.y);', key: 's' }), 's'),
    VDLEAF: second(plantMat({ t: 'card_vdleaf', cut: .42, mip: .06, two: true, sway: .22, push: 1, thru: .85, glow: 1.25, day: .07, repeat: false, frag: 'diffuseColor.rgb*=mix(vec3(.32,.42,.44),vec3(.56,.54,.46),vF.y)*mix(.16,1.12,smoothstep(.02,.62,vBk.g));', ro: 'clamp(texture2D(roughnessMap,vRoughnessMapUv).g*.8+.30,.1,1.)', key: 'l' }), 'l', .36, /* only the tips glint */ 'float gl=smoothstep(.35,1.,vBk.g);{vec3 ds=reflectedLight.directSpecular;reflectedLight.directSpecular=ds/(1.+3.*max(ds.r,max(ds.g,ds.b)))*(.05+.75*gl*gl);}reflectedLight.indirectSpecular*=.05+.60*gl*gl;reflectedLight.directDiffuse*=mix(.35,1.,smoothstep(.0,.6,vBk.g));'),
    VDFRUIT: second(plantMat({ t: 'vdfruit', thru: .60, glow: .20, day: .02, nrm: .6, frag: 'diffuseColor.rgb*=vec3(.74,.80,.70)*(.84+.32*vF.y);', key: 'f' }), 'f'),
    VDROCK: second(plantMat({ t: 'vdrock', own: true, glow: 0, day: 0, rough: 1, uni: gu, frags: RP, frag: ROCK, nor: RNOR, ro: 'clamp(gRo,.08,1.)', key: 'r' }), 'r'),
    VDGLASS: clearSkin({ t: 'card_vdglass', two: true, sway: .30, push: 1, thru: .9, glow: .30, day: .02, repeat: false, frag: 'diffuseColor.rgb*=mix(vec3(.80,1.,.96),vec3(1.05,1.05,.90),vF.y);', key: 'g' }, 'g', 1.7, 5.2),
    VDBUB: clearSkin({ t: 'vdbub', own: true, sway: .16, push: 1, rough: .06, thru: 0, glow: .5, day: .02, frag: `{vec3 v=normalize(cameraPosition-vWPos),n=normalize(vWN);float f=pow(1.-abs(dot(v,n)),2.);diffuseColor.rgb=mix(vec3(.05,.34,.20),vec3(.42,.95,.62),f);diffuseColor.a=.26+.5*f;gEm=.30+.7*f;gThru=.9;}`, key: 'u' }, 'u', 1, 5.1),
  };
}
