import * as THREE from 'three';
import { groundArrays } from '../core/terrain';
import { deepen, W } from './medium';
/** What has grown in one piece and is still at it: petals, stems, caps, seeds, silk. Painted with the grounds of the Understorey, seen through where it is thin, swaying where it is free, and lit from within when the beat goes by */
export const LYRA_LAYERS = ['loam', 'bark', 'moss', '=ly_teal', '=ly_pink', '=ly_rock', 'gill', 'resin', 'felt', 'litter', 'leaf', 'wood', 'fluff', 'mould', 'petal', 'tallow'];
/** where whoever comes is: some of it reaches */ export const COMER = { value: new THREE.Vector3(0, 1e5, 0) };
const PARS = `precision highp sampler2DArray;varying vec3 vLB;varying vec2 vLU;uniform sampler2DArray gA,gP;uniform vec3 uL0,uL1,uLT,uLK;vec4 lP;float lB=0.;`;
/** LIVE_layer_colour_tip_through_glow_options. Options, in any order: s2 sways two metres where it is freest, r14 reaches for what comes within 14 m, b1 how much the beat shows, w wet, f3 flutters */
export function liveMat(name: string): THREE.MeshStandardMaterial {
  const q = name.split('_'), L = Math.max(0, LYRA_LAYERS.indexOf(q[1] === 'ly' ? '=ly_teal' : q[1])), c = (h: string) => new THREE.Color('#' + h.slice(0, 6)), o = (k: string, d = 0) => { const x = q.slice(6).find(v => v[0] === k); return x === undefined ? d : +x.slice(1) || 1; }, ar = groundArrays(LYRA_LAYERS.map(n => n[0] === '=' ? n.slice(1) : 'd_' + n)), sw = o('s'), re = o('r'), fl = o('f'), wet = o('w');
  const m = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, side: THREE.DoubleSide });
  const move = sw || re || fl;
  return deepen(m, { key: 'live' + (move ? 'm' : '') + (re ? 'r' : '') + (fl ? 'f' : ''), sss: true, soft: 'form', uniforms: { gA: { value: ar.a }, gP: { value: ar.p }, uL0: { value: c(q[2]) }, uL1: { value: c(q[3] || q[2]) }, uLT: { value: c(q[4] || q[2]) }, uLK: { value: new THREE.Vector3(L, +(q[5] || 0), o('b', .6)) }, uLM: { value: new THREE.Vector4(sw, re, fl, 0) }, uLW: { value: wet ? .35 : 1 }, uCome: COMER },
    vertPars: 'attribute vec4 aBake;varying vec3 vLB;varying vec2 vLU;' + (move ? 'uniform vec4 uLM;uniform vec3 uCome;' : ''),
    vert: 'vLB=aBake.rgb;vLU=uv;' + (move ? `{float fx=aBake.b*aBake.b;
#ifdef USE_INSTANCING
mat4 lM=modelMatrix*instanceMatrix;
#else
mat4 lM=modelMatrix;
#endif
vec3 lO=(lM*vec4(transformed,1.)).xyz;float ls=length(lM[0].xyz);float ph=dot(lM[3].xyz,vec3(.13,.07,.11));vec3 lv=vec3(sin(uT*.61+ph)+.35*sin(uT*1.37+ph*2.+lO.y*.09),.25*sin(uT*.83+ph*1.7),cos(uT*.47+ph*1.3)+.3*sin(uT*1.13+lO.x*.08))*uLM.x*.5;${fl ? 'lv+=vec3(sin(uT*2.1+lO.y*.55+lO.z*.21),.2*sin(uT*1.7+lO.x*.4),cos(uT*1.9+lO.y*.48+lO.x*.23))*uLM.z*.16;' : ''}${re ? 'vec3 lt=uCome-lO;float ll=length(lt);lv+=lt/max(ll,.1)*min(ll*.6,uLM.y*.34)*smoothstep(uLM.y,uLM.y*.3,ll);' : ''}transformed+=(transpose(mat3(lM))*lv)/(ls*ls)*fx;}` : ''),
    fragPars: PARS + 'uniform float uLW;',
    frag: `{float li=uLK.x,ld=length(vDP-cameraPosition),lf=smoothstep(10.,70.,ld);vec4 a=texture(gA,vec3(vLU,li));lP=texture(gP,vec3(vLU,li));if(lf>0.){vec2 u2=mat2(.8,.6,-.6,.8)*vLU*.21;a=mix(a,texture(gA,vec3(u2,li)),lf*.55);lP=mix(lP,texture(gP,vec3(u2,li)),lf*.45);}
      vec3 me=max(textureLod(gA,vec3(.5,.5,li),9.).rgb,vec3(.01));float lm=dot(a.rgb,vec3(.3,.5,.2))/dot(me,vec3(.3,.5,.2));vec3 rel=mix(vec3(lm),a.rgb/me,.45);float n=texture(gA,vec3(vLU*.11+.31,12.)).a;float g=clamp(vLB.g+(n-.5)*.55*(1.-abs(vLB.g*2.-1.)*.6)+(a.a-.5)*.18,0.,1.);
      diffuseColor.rgb=mix(uL0,uL1,g)*clamp(rel,0.,2.6)*(.80+.42*n);dAO=vLB.r*vLB.r*mix(1.,lP.w,.5);lB=bloomAt(vDP)*(1.-lf);vec2 lF=vec2(0.);if(lB>.01){float fk=0.;vec3 fc=vec3(0.);for(int z=0;z<2;z++){vec2 fu=vLU*(z==0?17.:29.)+float(z)*7.7,fi=floor(fu);float h1=fract(sin(dot(fi,vec2(12.9898,78.233)))*43758.5453),h2=fract(h1*91.7),h3=fract(h1*47.3);float cl=smoothstep(.42,.62,texture(gA,vec3(fi*.0115+.17,12.)).a);vec2 fq=fract(fu)-.5-(vec2(h2,h3)-.5)*.34;float fr=length(fq),fa=atan(fq.y,fq.x)+h1*6.28,np=h2>.5?5.:7.,pt=.5+.5*cos(fa*np),pe=(.22+.12*h3)*(.60+.40*sqrt(pt))*smoothstep(0.,1.,lB*2.2-h1*1.1),e=smoothstep(pe,pe*.88,fr)*step(.03,pe)*step(h1,.80*cl);float sh=smoothstep(pe*1.45,pe*.8,fr)*step(.03,pe)*step(h1,.80*cl);diffuseColor.rgb*=1.-.55*sh*(1.-e);vec3 pc=h2<.3?vec3(1.,.50,.64):h2<.55?vec3(1.,.95,.86):h2<.8?vec3(.70,.56,1.):vec3(1.,.66,.26);float ey=smoothstep(pe*.34,pe*.22,fr),in_=smoothstep(pe,0.,fr);pc=mix(pc*mix(1.,.55+.45*pt,.7),pc*pc*.8,in_*.5);pc=mix(pc,vec3(1.,.74,.16),ey);fc=mix(fc,pc,e);fk=max(fk,e);lF=mix(lF,fq/max(fr,.01)*(ey>.5?.5:-.55*(1.-in_)-.1)+vec2(-sin(fa),cos(fa))*sin(fa*np)*.28,e);}diffuseColor.rgb=mix(diffuseColor.rgb,fc*.75,fk);lP.z=mix(lP.z,.5,fk);lB=lB*fk;}lP.xy=(lP.xy*2.-1.)*(1.-.3*lf);if(lB>.01)lP.xy=lF;}`,
    rough: 'roughnessFactor=clamp(lP.z*uLW,.05,1.);',
    normal: '{vec3 e0=dFdx(-vViewPosition),e1=dFdy(-vViewPosition);vec2 s0=dFdx(vLU),s1=dFdy(vLU);vec3 a1=cross(e1,normal),a0=cross(normal,e0),T=a1*s0.x+a0*s1.x,B=a1*s0.y+a0*s1.y;float dt=max(dot(T,T),dot(B,B)),k=dt<1e-20?0.:inversesqrt(dt);normal=normalize(T*(lP.x*k)-B*(lP.y*k)+normal*sqrt(max(.12,1.-dot(lP.xy,lP.xy))));}',
    ao: 'reflectedLight.directDiffuse+=dTr*uLT*diffuseColor.rgb*RECIPROCAL_PI*1.5;reflectedLight.indirectDiffuse+=uLT*diffuseColor.rgb*glowAt(-normalize(inverseTransformDirection(normal,viewMatrix)))*.55*dAO;',
    glow: '{float rm=pow(1.-abs(dot(normal,normalize(vViewPosition))),2.);outgoingLight+=diffuseColor.rgb*uLT*(uLK.y*(.35+.65*vLB.g)*(.7+.6*rm)+beatAt(vDP)*uLK.z*(.25+.75*vLB.g));outgoingLight+=diffuseColor.rgb*lB*.22;}' });
}
void W;
