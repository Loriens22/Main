import * as THREE from 'three';
import { profile } from '../../core/globals';
import { Drift, FAR_, PASS, lumps } from '../../deep/clouds';
import type { Sky } from '../../core/sky';
import { DOOR, DOOR2, OFF } from './seramap';
/** THE TWO SKIES OF SERENARA. One text for both: banks of cloud over the sea, the cloud that is a sea, the torn bands of light that turn round the door, and what lies between the two ends of it. The big picture walks through it at part size (Drift); the small round picture that the water and all shining things look at walks through the same, in bigger steps. */
const v3 = (a: number, b: number, c: number) => `vec3(${a.toFixed(1)},${b.toFixed(1)},${c.toFixed(1)})`;
/** floor of the held cloud near the haven: how deep below the deck, and how far out it is kept even */
export const HELD = { y: -1.62, r0: 92, r1: 210 };
export const SKY_U = {
  /** 0 over the sea, 1 over the cloud, 2 on the way */ uSide: { value: 0 }, /** seconds, for all that drifts */ uDt: { value: 0 }, /** the door on this side: middle; which way it looks; to its right; up along it */ uDo: { value: new THREE.Vector3() }, uDn: { value: new THREE.Vector3(0, 0, 1) }, uDx: { value: new THREE.Vector3(1, 0, 0) }, uDy: { value: new THREE.Vector3(0, 1, 0) }, /** radius, reach of the bands, brightness of them, how awake it is (it opens before one goes through) */ uDr: { value: new THREE.Vector4(330, 1500, 1, 0) },
  /** the way between: 0..1 along it; how far one has come, metres; how strongly it is drawn; 0 blue to rose, 1 back */ uWay: { value: new THREE.Vector4(0, 0, 1, 0) }, uSun: { value: new THREE.Vector3(0, 1, 0) }, uSc: { value: new THREE.Color() }, uAh: { value: new THREE.Color() }, uAz: { value: new THREE.Color() }, uAs: { value: new THREE.Color() }, uL: { value: null as THREE.Data3DTexture | null }, uCam: { value: new THREE.Vector3() },
};
/** the text. NB steps through banks, NC through the cloud sea, NR through the bands */
export const SKYT = `precision highp sampler3D;uniform sampler3D uL;uniform float uSide,uDt;uniform vec3 uDo,uDn,uDx,uDy,uSun,uSc,uAh,uAz,uAs;uniform vec4 uDr,uWay;
#define OF ${OFF}.
float sm(float a,float b,float x){float t=clamp((x-a)/(b-a),0.,1.);return t*t*(3.-2.*t);}
float hg(float c,float g){float a=1.+g*g-2.*g*c;return(1.-g*g)/(a*sqrt(a))*.25;}
vec3 horiz(vec3 d){return mix(uAh,uAs,pow(max(dot(normalize(vec3(d.x,.0,d.z)+1e-5),normalize(vec3(uSun.x,0.,uSun.z)+1e-5)),0.),5.)*.8);}
/* ---- banks of cloud that rest on the sea: where they are, seen from above */
float cov(vec2 p){float n=texture(uL,vec3(p/9400.+uDt*.00001,.31)).r,m=texture(uL,vec3(p.yx/3300.+uDt*.00003,.73)).r;float st=1.-sm(700.,3300.,length(p-vec2(-2900.,900.))),l=1.-sm(300.,4200.,length((p-vec2(-4700.,-5000.))*vec2(.62,1.))),r=1.-sm(200.,3700.,length((p-vec2(4700.,-3900.))*vec2(1.,.75))),f=sm(6200.,11500.,length(p))*.60;float c=max(max(st*.95,l*.82),max(r*1.12,f));return c+(n-.52)*.62+(m-.5)*.34*step(.02,c);}
float bank(vec3 p,float nr,out float h){float c=cov(p.xz);h=0.;if(c<.05)return 0.;float top=mix(90.,1250.,clamp(c,0.,1.));h=(p.y+6.)/top;if(h<0.||h>1.)return 0.;vec3 q=p+vec3(uDt*3.,0.,uDt*1.4);float n=texture(uL,q/vec3(1650.,1250.,1650.)).r;float d=min(c*1.6,1.)*sm(0.,.05,h)*(1.-h*h*.85)-(1.-n)*.92;if(d<=0.)return 0.;float f=texture(uL,q/390.+n*.2).g;d-=(1.-f)*.30;if(nr>.05&&d>0.){float g=texture(uL,q/97.).g;d-=(1.-g)*.16*nr;}return sm(0.,.16,d);}
/* ---- the cloud that is a sea: how high it stands. Heaps on heaps; round the haven it is held level; far out it towers */
float heap(vec2 p){vec2 q=vec2(p.x,p.y-OF);float r=length(q),a=texture(uL,vec3(q/1150.+vec2(uDt*.00035,0.),.2+uDt*.0004)).r,b=texture(uL,vec3(q.yx/330.+.3,.6+uDt*.0011)).r,big=texture(uL,vec3(q/7600.+.13,.42)).r;float A=mix(26.,74.,sm(300.,1700.,r)),tw=sm(1700.,4200.,r)*pow(sm(.48,.92,big),1.5)*430.;float h=-34.+A*(a*a*1.55-.15)+22.*(b-.45)+tw*(.55+.45*a);
 /* a furrow under the door, as if something had been drawn through */ h-=26.*(1.-sm(40.,520.,abs(q.x-uDo.x)))*sm(-300.,-1500.,q.y)*(1.-sm(-2300.,-4200.,q.y)*0.);
 /* four islands of feathers to the east, a stream that shines to the west */ vec2 fe=q-vec2(1250.,-420.);h+=54.*exp(-dot(fe,fe)/1.1e5)*(.5+b)+44.*exp(-dot(fe-vec2(420.,300.),fe-vec2(420.,300.))/6.e4);float s=q.x+820.+170.*sin(q.y/520.)+60.*sin(q.y/190.+1.);h-=30.*exp(-s*s/4200.);return mix(${HELD.y.toFixed(2)}-1.1,h,sm(${HELD.r0}.,${HELD.r1}.,r+30.*(b-.5)));}
float sea(vec3 p,float H,float nr){float e=(H-p.y)/mix(26.,9.,nr);if(e<=-.35)return 0.;vec3 q=vec3(p.x,p.y*1.15,p.z-OF)+vec3(uDt*.5,-uDt*.22,uDt*.2);float n=texture(uL,q/118.).r;float d=min(e,1.2)+.55-(1.-n)*1.15;if(nr>.02){float f=texture(uL,q/31.+n*.15).g;d-=(1.-f)*.34*nr;if(nr>.55){float g=texture(uL,q/8.3).g;d-=(1.-g)*.20*(nr-.55)*2.2;}}return sm(0.,.30,d);}
/* ---- the bands: torn rings of light that turn about the dark, the nearer to it the faster and the thinner */
vec4 rings(vec3 ro,vec3 rd,float L,float ig,out float tB){tB=1e5;float n=dot(rd,uDn),d=dot(uDo-ro,uDn);const float W=300.;if(abs(n)<.004)n=.004*(n<0.?-1.:1.);float t0=(d-W)/n,t1=(d+W)/n;if(t0>t1){float q=t0;t0=t1;t1=q;}t0=max(t0,0.);t1=min(t1,L);if(t1<=t0||t0>9000.)return vec4(0.,0.,0.,1.);
 {/* nothing of it anywhere near this line of sight */vec3 m=ro+rd*(d/n)-uDo;if(d/n>0.&&length(m)>uDr.y*1.9+W/abs(n)*.6)return vec4(0.,0.,0.,1.);}
 float dt=(t1-t0)/float(NR);vec3 S=vec3(0.);float T=1.,sd=0.,sw=0.;float cs=dot(rd,uSun);vec3 cold=mix(vec3(.16,.86,.98),vec3(1.05,.86,.74),step(.5,uSide)),pale=mix(vec3(.80,1.05,1.08),vec3(1.25,1.10,.94),step(.5,uSide));
 for(int i=0;i<NR;i++){float t=t0+(float(i)+ig)*dt;vec3 q=ro+rd*t-uDo;float x=dot(q,uDx),y=dot(q,uDy),z=dot(q,uDn);y*=y>0.?.80:.92;x*=1.06;float r=length(vec2(x,y)),k=(r-uDr.x)/(uDr.y-uDr.x);if(k<-.02||k>1.25)continue;vec2 a=vec2(x,y)/r;float tu=uDt*.0045*(1.-.7*min(k,1.))+k*.9;a=vec2(a.x*cos(tu)-a.y*sin(tu),a.x*sin(tu)+a.y*cos(tu));
  float w=texture(uL,vec3(a*.42,r/2300.+z/1400.+uDt*.0004)).r-.5,rr=r+w*330.*(.12+k);float to=texture(uL,vec3(a*.52+.2,rr/560.)).r,tf=texture(uL,vec3(a*1.55+z/900.,rr/190.)).g,ff=texture(uL,vec3(a*4.6+z/400.,rr/64.)).g;float ring=.5+.5*sin(pow(max(k,0.),.72)*31.+w*5.);
  float pr=exp(-pow(z/(34.+190.*min(k,1.)),2.)),D=(ring*.46+to*.62)-(1.-tf)*.44-(1.-ff)*.20;D=sm(.16+.34*k,.62+.30*k,D)*pr*(1.-sm(.55,1.15,k+w*.4))*sm(-.004,.012,k);
  float rim=exp(-max(r-uDr.x,0.)/(17.+18.*uDr.w))*exp(-z*z/900.);D=max(D,rim*.55);if(D<.004)continue;float ex=D*mix(.0105,.0030,sm(0.,.8,k));float al=1.-exp(-ex*dt);
  float li=uDr.z*(1.+1.4*uDr.w);vec3 e=mix(pale,cold,sm(0.,.30,k))*mix(.62,.085,sm(0.,.62,k))*(.5+.5*D+.5*ring)*li;e+=pale*rim*2.2*li;/* and the light of the sun and of the sky, as any cloud has it */e+=uSc*(.24+1.1*hg(cs,.55))*.42+mix(uAh,uAz,.5)*.42;S+=e*al*T;sd+=t*al*T;sw+=al*T;T*=1.-al;}
 if(sw>.001)tB=sd/sw;float hz=exp(-min(tB,1e4)/${'15000.'});return vec4(S*hz+horiz(rd)*(1.-hz)*(1.-T),T);}
/* ---- the disc itself, for the small picture; in the big one it is a thing of its own */
float disc(vec3 ro,vec3 rd,out float t){float n=dot(rd,uDn);t=dot(uDo-ro,uDn)/n;if(t<=0.||abs(n)<1e-4)return 9.;vec3 q=ro+rd*t-uDo;return length(vec2(dot(q,uDx),dot(q,uDy)))/uDr.x;}
/* ---- on the way: a throat of light, blue where the sea is and rose where the cloud is */
vec4 throat(vec3 ro,vec3 rd,float L,float ig){vec3 S=vec3(0.);float T=1.;vec3 q0=ro-uDo;/* here uDo is the traveller's place on the axis */float ax=dot(rd,uDn);float p=mix(uWay.x,1.-uWay.x,uWay.w);
 vec3 c0=mix(vec3(.020,.105,.30),vec3(.10,.50,.86),sm(.0,.35,p)),c1=mix(vec3(.95,.66,.74),vec3(1.05,.93,.80),sm(.55,1.,p));vec3 cc=mix(c0,c1,sm(.22,.74,p));
 float t=2.5;for(int i=0;i<NW;i++){float dt=3.+t*.17;float s=t+dt*ig;if(s>L)break;vec3 x=q0+rd*s;float z=dot(x,uDn);vec3 r3=x-uDn*z;float r=length(r3);vec2 a=vec2(dot(r3,uDx),dot(r3,uDy))/max(r,.01);float ph=(z+uWay.y);float tw=ph*.0032+uDt*.05;a=vec2(a.x*cos(tw)-a.y*sin(tw),a.x*sin(tw)+a.y*cos(tw));
  float n=texture(uL,vec3(a*.55,ph/520.)).r,f=texture(uL,vec3(a*1.7+r/300.,ph/150.)).g;float R=74.+46.*(n-.5)*2.;float wall=sm(R-34.,R+40.,r+(f-.5)*44.);/* sheets that hang across the way and part before one */float ve=sm(.72,.95,texture(uL,vec3(r3.xy/260.+n*.2,ph/340.)).r)*.10*sm(16.,60.,r);float D=wall*(.35+.75*f)+ve;float al=1.-exp(-D*dt*.021);float br=.55+.9*pow(f,2.)+1.5*exp(-pow((r-R)/9.,2.))*n;vec3 e=mix(cc*.75,mix(cc,vec3(1.),.35)*1.7,clamp(br-.5,0.,1.))*br*.62;S+=e*al*T;T*=1.-al;t+=dt;if(T<.01||t>900.)break;}
 /* the light at the other end */ float g=max(ax,0.);vec3 en=mix(vec3(.12,.52,.80),vec3(1.25,1.02,.84),sm(.25,.85,p));S+=T*(en*(.16+.55*pow(g,18.)+2.2*pow(g,260.)*(.3+p))+cc*.25);return vec4(S*uWay.z,L<1e4?T:0.);}
/* ---- the walk: light that comes, share that gets through, how far off it mostly is */
vec4 sky(vec3 ro,vec3 rd,float L,float ig,out float far){far=min(L,9000.);if(uSide>1.5){return throat(ro,rd,L,ig);}
 float tB;vec4 B=rings(ro,rd,L,ig,tB);vec3 S=vec3(0.);float T=1.,sd=0.,sw=0.;float cs=dot(rd,uSun);float ph=mix(hg(cs,.66),hg(cs,-.15),.55)*2.1+.62;vec3 H=horiz(rd);
 if(uSide<.5){/* over the sea */
  float t0=max(700.,0.),t1=min(L,14500.);if(rd.y>0.)t1=min(t1,(1250.-ro.y)/max(rd.y,1e-4));if(ro.y>1250.&&rd.y<0.)t0=max(t0,(1250.-ro.y)/rd.y);if(t1>t0){float g=pow(t1/t0,1./float(NB)),t=t0;for(int i=0;i<NB;i++){float dt=t*(g-1.),s=t+dt*ig;t*=g;vec3 p=ro+rd*s;p.y+=dot(p.xz-ro.xz,p.xz-ro.xz)*7.5e-8;float h,D=bank(p,sm(5200.,1500.,s),h);if(D<.004)continue;float h1,ls=bank(p+uSun*95.,0.,h1)*95.+bank(p+uSun*300.,0.,h1)*250.+bank(p+uSun*720.,0.,h1)*420.;float be=exp(-ls*.0105)+.20*exp(-ls*.0021),al=1.-exp(-D*dt*.0125);
   vec3 e=uSc*be*ph*(1.-.5*exp(-D*4.))*1.05+mix(uAh*.30,uAz*.95,sm(0.,.8,h))*(.38+.62*h);/* the glow of the bands falls on their heads */vec3 l=uDo-p;e+=vec3(.05,.24,.27)*uDr.z*exp(-length(l)/2600.)*(.3+.7*h)*.5;float hz=exp(-s/8200.);e=mix(H,e,hz);S+=e*al*T;sd+=s*al*T;sw+=al*T;T*=1.-al;if(T<.012)break;}}
 }else{/* over the cloud */
  float top=mix(60.,540.,sm(900.,2600.,length(ro.xz-vec2(0.,OF)))+.0);top=540.;float t=.6,D0=0.;if(ro.y>top&&rd.y<0.)t=(top-ro.y)/rd.y;bool in_=false;vec3 vio=mix(uAz,uAh,.35);
  for(int i=0;i<NC;i++){vec3 p=ro+rd*t;float cu=dot(p.xz-ro.xz,p.xz-ro.xz)*7.5e-8;p.y+=cu;if(p.y>top&&rd.y>=0.)break;float He=heap(p.xz),gap=p.y-He;float mn=.45+t*(in_?.034:.075);float dt=max(mn,(gap-10.)*(rd.y<0.?.62:.8));if(!in_&&gap<14.)dt=mn;float s=t+dt*ig;if(s>L||s>13500.)break;t+=dt;if(gap-dt*max(-rd.y,0.)>26.)continue;p=ro+rd*s;p.y+=cu;He=heap(p.xz);float nr=sm(620.,30.,s),D=sea(p,He,nr);if(D<.004)continue;in_=true;
   float h1=heap(p.xz+uSun.xz*34.),h2=heap(p.xz+uSun.xz*150.),l1=sea(p+uSun*13.,He,nr*.5);float occ=l1*13.+max(h1-(p.y+uSun.y*34.),0.)*.9+max(h2-(p.y+uSun.y*150.),0.)*1.1;float be=exp(-occ*.040)+.30*exp(-occ*.0085),dep=max(He-p.y,0.);float up=exp(-dep*.050);float al=1.-exp(-D*dt*mix(.075,.21,nr));
   vec3 e=uSc*be*ph*(1.-.45*exp(-D*3.))*.98+(mix(vio*.52,uAz*1.0,up)+uAh*.30*up);e*=vec3(1.,.975,.985);vec3 l=uDo-p;e+=vec3(.20,.155,.12)*uDr.z*exp(-length(l)/1500.)*up;float hz=exp(-s/7200.);e=mix(H,e,hz);S+=e*al*T;sd+=s*al*T;sw+=al*T;T*=1.-al;if(T<.012)break;}
  /* where the walk ends far out there is nothing but cloud */ if(rd.y<-.004&&L>9000.){float a=sm(-.004,-.03,rd.y);S+=T*a*mix(H,uAz*.8,.25);T*=1.-a;}
 }
 float me=sw>.001?sd/sw:1e5;if(sw>.001)far=me;if(tB<1e4)far=sw>.001?min(tB,me):tB;vec3 o;if(tB<me)o=B.rgb+B.a*S;else o=S+T*B.rgb;return vec4(o,T*B.a);}
`;
export class Cumuli extends Drift {
  protected m: THREE.ShaderMaterial; readonly lum: THREE.Data3DTexture;
  /** the small round picture of all of it */ cube: THREE.WebGLCubeRenderTarget; private cc: THREE.CubeCamera; private cs = new THREE.Scene(); lid: THREE.Mesh; private face = 0; private fm: THREE.Mesh; readonly mips: number;
  constructor(private sky: Sky) {
    super(14000); const q = profile(), n = q.msaa === 0 ? [15, 34, 7, 20] : q.msaa === 2 ? [20, 46, 9, 26] : [26, 60, 12, 34], D = FAR_(), df = (k: number[]) => `#define NB ${k[0]}\n#define NC ${k[1]}\n#define NR ${k[2]}\n#define NW ${k[3]}\n`; this.lum = lumps(q.msaa === 0 ? 40 : 56); this.lum.minFilter = THREE.LinearFilter; SKY_U.uL.value = this.lum;
    this.m = new THREE.ShaderMaterial({ ...PASS, uniforms: { ...SKY_U, d: { value: null }, Pi: { value: new THREE.Matrix4() }, Cw: { value: new THREE.Matrix4() }, cp: { value: new THREE.Vector3() }, fr: { value: 0 } }, fragmentShader: D + df(n) + SKYT + `layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;varying vec2 v;uniform sampler2D d;uniform mat4 Pi,Cw;uniform vec3 uCam;uniform float fr;
      void main(){float z=texture2D(d,v).r;vec4 q=Pi*vec4(v*2.-1.,SKY(z)?.5:NZ(z),1.);q.xyz/=q.w;float M=SKY(z)?1e5:length(q.xyz);vec3 rd=normalize(mat3(Cw)*q.xyz);float ig=fract(52.9829189*fract(dot(gl_FragCoord.xy+fr*5.588238,vec2(.06711056,.00583715))));float f;vec4 c=sky(uCam,rd,M,ig,f);if(!(dot(abs(c),vec4(1.))<1e4))c=vec4(0.,0.,0.,1.);o0=c;o1=vec4(f/1000.,min(M,14000.)/1000.,0.,1.);}` });
    const sz = q.msaa === 0 ? 96 : q.msaa === 2 ? 128 : 192; this.mips = Math.log2(sz) - 1; this.cube = new THREE.WebGLCubeRenderTarget(sz, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter, depthBuffer: false }); this.cc = new THREE.CubeCamera(.1, 10, this.cube);
    /* laid over a painted sky: first the sky, then this over it */ const om = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, side: THREE.BackSide, depthTest: false, depthWrite: false, transparent: true, toneMapped: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.SrcAlphaFactor, blendEquation: THREE.AddEquation, uniforms: SKY_U, vertexShader: 'varying vec3 dr;void main(){dr=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: df([9, 26, 5, 12]) + SKYT + `layout(location=0) out vec4 o0;varying vec3 dr;uniform vec3 uCam;void main(){vec3 rd=normalize(dr);float f,t;vec4 c=sky(uCam,rd,1e5,.5,f);if(uSide<1.5){float k=disc(uCam,rd,t);if(k<1.){float r=sm(.955,1.,k);vec3 dk=mix(uAz,uAh,.5)*vec3(.12,.17,.20)+r*mix(vec3(.5,1.,1.05),vec3(1.2,1.02,.84),uSide)*.6*uDr.z;if(f<t)c=vec4(c.rgb+c.a*dk,0.);else c=vec4(dk,0.);}}if(!(dot(abs(c),vec4(1.))<1e4))c=vec4(0.,0.,0.,1.);o0=c;}` });
    this.lid = new THREE.Mesh(new THREE.SphereGeometry(5, 32, 16), om); this.lid.frustumCulled = false; this.lid.renderOrder = 20; this.fm = new THREE.Mesh(sky.envDome.geometry, sky.envDome.material); this.fm.frustumCulled = false; this.fm.renderOrder = -1; this.cs.add(this.fm, this.lid); this.cs.add(this.cc);
  }
  protected set() { }
  /** the sky's light and the eye for this picture; one side of the small picture is made anew every time */
  tick(r: THREE.WebGLRenderer, cam: THREE.Vector3, dt: number, sunC: THREE.Color, all = false) {
    const u = SKY_U, S = this.sky; u.uDt.value += dt; u.uCam.value.copy(cam); u.uSun.value.copy(S.sunDir); u.uSc.value.copy(sunC); u.uAh.value.copy(S.fogH); u.uAs.value.copy(S.fogS); u.uAz.value.copy(S.ambient).multiplyScalar(.9);
    const old = r.getRenderTarget(), ac = r.autoClear, y = u.uCam.value.y; r.autoClear = false; u.uCam.value.y = Math.max(3, y); const L = this.cc.children as THREE.PerspectiveCamera[]; if (this.cc.coordinateSystem !== r.coordinateSystem) { this.cc.coordinateSystem = r.coordinateSystem; this.cc.updateCoordinateSystem(); } this.cc.updateMatrixWorld(true);
    for (let n = all ? 6 : 1; n > 0; n--) { this.face = (this.face + 1) % 6; const g = this.cube.texture.generateMipmaps; this.cube.texture.generateMipmaps = this.face === 5 || all && n === 1; r.setRenderTarget(this.cube, this.face); r.clear(true, false, false); r.render(this.cs, L[this.face]); this.cube.texture.generateMipmaps = g; } r.setRenderTarget(old); r.autoClear = ac; u.uCam.value.y = y;
  }
  /** which door one sees from here */
  static door(side: number) { const u = SKY_U, D = side ? DOOR2 : DOOR; u.uSide.value = side; u.uDo.value.set(D.x, D.y, D.z); const c = Math.cos(D.lean), s = Math.sin(D.lean); u.uDn.value.set(0, -s, c); u.uDx.value.set(1, 0, 0); u.uDy.value.set(0, c, s); u.uDr.value.set(D.r, D.reach, side ? 1.15 : 1, 0); }
  dispose() { super.dispose(); this.lum.dispose(); this.cube.dispose(); (this.lid.material as THREE.Material).dispose(); this.lid.geometry.dispose(); }
}
void v3;
