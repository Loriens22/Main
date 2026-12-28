import * as THREE from 'three';
import { G } from '../core/globals';
import { FOG_PARS } from '../core/assets';
import { LATTICE } from './prime';
/** The glass of AURELIA SPHERE (picture 01): twelve thousand six-sided panes, each of them flat, in frames four metres deep; one in four closed with white plates; twelve five-sided knots where the grid closes. Worked out per dot from the place on the ball, so no pane is too small and none too near.
 *  Two halves are drawn: first the one behind everything, then the one in front */
export const SHELL_R = 5000, CELLS = 35;
const HEX = `vec3 lat_(vec3 A,vec3 B,vec3 K,vec3 c){return normalize(A*c.x+B*c.y+K*c.z);}
/* the pane a direction falls into. c: its middle, o: middle of the one across the nearest edge, returns metres from the edge, metres from the nearest corner along it, five-sidedness */
vec3 pane(vec3 q,float N,out vec3 c,out vec3 o){int f=0;float m=-2.;for(int i=0;i<20;i++){float k=dot(q,IC[i]);if(k>m){m=k;f=i;}}vec3 A=IV[IF[f].x],B=IV[IF[f].y],K=IV[IF[f].z];vec3 b=vec3(dot(q,cross(B,K)),dot(q,cross(K,A)),dot(q,cross(A,B)));b/=b.x+b.y+b.z;vec3 g=b*N,i=floor(g),r=g-i;bool up=i.x+i.y+i.z>N-1.5;vec3 w=up?r:1.-r;
 vec3 e1,e2;float a1,a2,a3;if(w.x>=w.y&&w.x>=w.z){e1=vec3(1,0,0);a1=w.x;if(w.y>=w.z){e2=vec3(0,1,0);a2=w.y;a3=w.z;}else{e2=vec3(0,0,1);a2=w.z;a3=w.y;}}else if(w.y>=w.z){e1=vec3(0,1,0);a1=w.y;if(w.x>=w.z){e2=vec3(1,0,0);a2=w.x;a3=w.z;}else{e2=vec3(0,0,1);a2=w.z;a3=w.x;}}else{e1=vec3(0,0,1);a1=w.z;if(w.x>=w.y){e2=vec3(1,0,0);a2=w.x;a3=w.y;}else{e2=vec3(0,1,0);a2=w.y;a3=w.x;}}
 vec3 c1=up?i+e1:i+1.-e1,c2=up?i+e2:i+1.-e2;c=lat_(A,B,K,c1);o=lat_(A,B,K,c2);float s=length(c-o)*${SHELL_R}.;return vec3((a1-a2)*.5*s,(a2-a3)*.866*s,step(N-.5,max(c1.x,max(c1.y,c1.z))));}`;
const FS = `precision highp float;${FOG_PARS}varying vec3 vL;varying vec3 vC;uniform vec3 uSunCol,uIns;uniform vec4 uGlow,uDisc;uniform float uTime,uNight,uFar;uniform mat3 uTurn;uniform vec4 uHole;
float h1(vec3 p){p=fract(p*vec3(443.897,441.423,437.195)*.137);p+=dot(p,p.yzx+19.19);return fract((p.x+p.y)*p.z);}float n1(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}
${LATTICE}${HEX}
void main(){vec3 q=normalize(vL);if(q.y>uHole.x||q.y<uHole.y)discard;vec3 V=cameraPosition-vWPos;float D=length(V);V/=D;vec3 n=normalize(uTurn*q);bool in_=dot(n,V)<0.;
 vec3 c,o;vec3 g=pane(q,${CELLS}.,c,o);float px=D*uFar/max(abs(dot(n,V)),.10);float id=h1(floor(c*911.)+.5),id2=h1(floor(c*911.)+7.5);
 /* thick beams run along every seventh row and round the twelve knots */ vec3 C2,O2;float kn=0.;for(int i=0;i<12;i++)kn=max(kn,dot(q,IV[i]));float kd=acos(min(kn,1.))*${SHELL_R}.;
 float W=mix(1.7,3.2,smoothstep(420.,60.,kd))+1.2*smoothstep(16.,3.,g.y);float e=g.x;float fr=1.-smoothstep(W-px*.6,W+px*.6,e);if(px>W)fr=min(fr*1.,W/px*1.35)*smoothstep(px*2.2,px*.2,e)+W/79.*smoothstep(14.,40.,px);
 /* which panes are closed, in drifts and singly */ float cl=n1(c*3.1+3.)*.62+n1(c*9.+1.)*.38+(id-.5)*.22;float shut=step(.70,cl)*step(.18,id)+step(.985,id2);shut=min(shut,1.)*(1.-g.z);if(kd<70.)shut=1.;float dk=step(.86,id2)*shut;
 vec3 ed=normalize(o-c-n*0.);ed=normalize(uTurn*ed);
 /* light */ vec3 S=uSunDir;float sun=max(dot(n,S),0.);vec3 amb=uIns*(in_?1.:.12)+uSunCol*.010;
 /* the pane itself, flat, and never two quite alike */ vec3 pn=normalize(uTurn*(c+(vec3(id,id2,h1(c*77.))-.5)*.010));vec3 N=in_?-pn:pn;float ct=max(dot(N,V),0.);float fres=.04+.96*pow(1.-ct,5.);vec3 R=reflect(-V,N);float rs=max(dot(R,S),0.);
 vec3 env=mix(vec3(.010,.016,.020),vec3(.030,.052,.060)*dot(uSunCol,vec3(.16)),smoothstep(-.6,.9,dot(R,S)));vec3 glint=uSunCol*(pow(rs,2600.)*30.+pow(rs,160.)*.55+pow(rs,18.)*.030);
 float ts=max(dot(-n,S),0.);vec3 scat=(sun*.011+ts*.007)*uSunCol*vec3(.62,.86,1.);if(in_){float sd_=.5+.5*dot(-V,uSunDir);scat=uGlow.rgb*uGlow.w*(.94+.09*id+.04*id2)*mix(vec3(.74,.88,1.10),vec3(1.22,1.05,.84),sd_*sd_*sd_);}
 float a=in_?mix(.05,.86,uGlow.w):.075;a+=(1.-a)*fres;vec3 gl=env*fres+(in_?vec3(0.):glint*mix(.35,1.,fres))+scat;
 /* a fine mesh of wires in the glass, seen from close by */ {float m=min(abs(fract(e/3.2)-.5)*3.2,9.);float w=smoothstep(.08+px,.02,abs(m-.0))*smoothstep(.6,.1,px);a=mix(a,.6,w*.5);gl=mix(gl,vec3(.30)*(sun*uSunCol+amb),w*.5);}
 /* closed ones: white plates in rings, screwed on */ {float r1=e;float wp=max(px,.12);float ln=1.-smoothstep(.10,.10+wp,abs(r1-12.))*smoothstep(.10,.10+wp,abs(r1-27.))*smoothstep(.10,.10+wp,abs(r1-46.));ln*=smoothstep(6.,1.,px);float sec=floor(r1/15.);float tn=.92+.14*h1(vec3(sec,id,3.))-.10*n1(q*900.);vec3 al=mix(vec3(.46,.49,.50),vec3(.040,.055,.080),dk)*tn*(1.-.45*ln);vec3 lp=al*((sun*uSunCol*1.0+amb*.9));if(in_)lp=al*uIns*.75;lp+=al*glint*.02;float lam=smoothstep(1.4+px,.6,length(vec2(e-(8.),g.y-10.)))*step(.8,id)*min(1.,2.4/px);lp+=mix(vec3(1.,.34,.16),vec3(.6,.86,1.),step(.8,id2))*lam*1.6*(1.-smoothstep(1.,6.,px)*.8);gl=mix(gl,lp,shut);a=mix(a,1.,shut);}
 /* frames: a beam with a rounded back */ {float t=clamp(e/W,0.,1.);vec3 bn=normalize((in_?-n:n)*(1.-.75*t*t)-ed*t*(in_?.9:.9)*step(px,W));float nl=max(dot(bn,S),0.);vec3 H=normalize(V+S);float sp=pow(max(dot(bn,H),0.),60.)*.35;float jt=smoothstep(.15+px,.02,abs(fract(g.y/11.)-.5)*11.)*smoothstep(2.,.4,px);vec3 al=vec3(.34,.37,.39)*(1.-.35*jt)*(.93+.12*id);vec3 fc=al*(nl*uSunCol+amb*(in_?1.25:1.))+uSunCol*sp*nl;if(in_)fc=al*uIns*1.05;
  /* lamps on the corners */ float cr=length(vec2(e,g.y));float hc=h1(floor((c+o)*300.));float on=step(.90,hc);float l=smoothstep(.55+px*.7,.25,cr)*on*min(1.,1.2/px)*min(1.,2.6/px);fc+=mix(vec3(1.,.22,.10),vec3(.75,.92,1.),step(.93,hc))*l*(5.+4.*step(.96,hc)*step(.5,fract(uTime*.7+hc*9.)));gl=mix(gl,fc,fr);a=mix(a,1.,fr);}
 if(in_&&uDisc.w>0.){float sd=dot(-V,uSunDir);gl+=uDisc.rgb*uDisc.w*(smoothstep(.99955,.99975,sd)*26.+pow(max(sd,0.),1400.)*3.+pow(max(sd,0.),90.)*.35)*(1.-.75*fr);}
 if(uArk.w>0.){vec4 f=arkAir(-V,D);gl=gl*(1.-f.a)+f.rgb*f.a;a=1.-(1.-a)*(1.-f.a);}
 if(!(dot(gl,vec3(1.))<4e3))gl=vec3(0.);gl_FragColor=vec4(gl,a);}`;
export class Shell {
  group = new THREE.Group(); back: THREE.Mesh; front: THREE.Mesh; u: any;
  constructor() {
    this.u = { uFogCol: G.uFogCol, uFogSun: G.uFogSun, uFog: G.uFog, uFogK: G.uFogK, uMist: G.uMist, uIn: { value: 0 }, uSunDir: G.uSunDir, uOrg: G.uOrg, uArk: G.uArk, uArkH: G.uArkH, uArkS: G.uArkS, uSunCol: { value: new THREE.Color() }, uIns: { value: new THREE.Color(.2, .24, .27) }, uTime: G.uTime, uNight: { value: 0 }, /** the lit air seen in the glass; w: how much of the dark behind it that hides */ uGlow: { value: new THREE.Vector4(0, 0, 0, 0) }, uDisc: { value: new THREE.Vector4(0, 0, 0, 0) }, uFar: G.uPx ? { value: .001 } : { value: .001 }, uTurn: { value: new THREE.Matrix3() }, uHole: { value: new THREE.Vector4(Math.cos(520 / SHELL_R), -Math.cos(210 / SHELL_R), 0, 0) } };
    const geo = new THREE.IcosahedronGeometry(SHELL_R * 1.0002, 44); geo.deleteAttribute('uv'); geo.deleteAttribute('normal'); const mk = (side: THREE.Side, order: number) => { const m = new THREE.Mesh(geo, new THREE.ShaderMaterial({ uniforms: this.u, side, transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, vertexShader: 'varying vec3 vL,vWPos;void main(){vL=position;vec4 w=modelMatrix*vec4(position,1.);vWPos=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}', fragmentShader: FS.replace('varying vec3 vC;', '') })); m.renderOrder = order; m.frustumCulled = false; this.group.add(m); return m; };
    this.back = mk(THREE.BackSide, -40); this.front = mk(THREE.FrontSide, 60);
  }
  /** px: how wide one dot of the picture is at a metre's distance */
  update(px: number, sun: THREE.Color, inside: THREE.Color, night: number) { this.group.updateWorldMatrix(true, false); this.u.uTurn.value.setFromMatrix4(this.group.matrixWorld); this.u.uFar.value = px; this.u.uSunCol.value.copy(sun); this.u.uIns.value.copy(inside); this.u.uNight.value = night; }
}
