import * as THREE from 'three';
import { tex } from '../core/assets';
import { Body, BODIES, body, posOf, spinQ, sunAt } from './bodies';
import { profile, settings, clamp } from '../core/globals';
/** Everything astronomical. Drawn by the far camera, which sits at the origin; all vectors are camera-relative and computed in doubles. */
const VERT = `varying vec3 rd;uniform mat4 iP;uniform mat3 iV;void main(){vec4 p=iP*vec4(position.xy,.5,1.);rd=iV*(p.xyz/p.w);gl_Position=vec4(position.xy,.5,1.);}`;
const HASH = `vec3 h33(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx);}float h13(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h13(i),h13(i+vec3(1,0,0)),f.x),mix(h13(i+vec3(0,1,0)),h13(i+vec3(1,1,0)),f.x),f.y),mix(mix(h13(i+vec3(0,0,1)),h13(i+vec3(1,0,1)),f.x),mix(h13(i+vec3(0,1,1)),h13(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
/* star field and Milky Way as a pure function of direction, so lensing can bend it */
const STARS = `uniform sampler2D skyT;uniform float px,skyK;const mat3 GAL=mat3(-.0548,.4941,-.8677,-.8734,-.4448,-.1981,-.4838,.7470,.4560);
vec3 starLayer(vec3 d,float N,float dens,float br){vec3 a=abs(d);float m=max(a.x,max(a.y,a.z));vec3 q=d/m;vec2 u;float f;if(a.x==m){u=q.yz;f=d.x>0.?1.:2.;}else if(a.y==m){u=q.xz;f=d.y>0.?3.:4.;}else{u=q.xy;f=d.z>0.?5.:6.;}vec2 g=(u*.5+.5)*N,c=floor(g);vec3 r=vec3(0.);
 for(int i=0;i<4;i++){vec2 o=c+vec2(float(i&1),float(i>>1))*sign(fract(g)-.5)*vec2(1.);vec3 h=h33(vec3(o,f*17.+N));if(h.z>dens)continue;vec3 k=h33(vec3(o+7.7,f*3.+N));vec2 p=(o+.2+.6*h.xy)/N*2.-1.;float s=length(u-p);float mag=pow(k.x,5.)*br+.05*br;float w=px*(.85+.42*sqrt(mag));float e=exp(-s*s/(w*w));vec3 col=mix(vec3(1.,.72,.46),vec3(.66,.80,1.),smoothstep(.1,.9,k.y));r+=col*mag*e;}return r;}
vec3 cosmos(vec3 d,float lodb){vec3 g=GAL*d;vec2 uv=vec2(atan(g.z,g.x)/6.2831853+.5,.5-asin(clamp(g.y,-1.,1.))/3.14159265);vec3 m=textureLod(skyT,uv,lodb).rgb;m*=m;return (m*.16+starLayer(d,17.,.16,2.4)+starLayer(d,60.,.20,.42)+starLayer(d,150.,.30,.13))*skyK;}`;
const quad = new THREE.PlaneGeometry(2, 2);
export class Cosmos {
  scene: THREE.Scene; t = 0; sys: 'sol' | 'thresher' = 'sol'; cam = new THREE.Vector3(); bg: THREE.ShaderMaterial; globes = new Map<string, Globe>(); sun: THREE.Mesh; sunDir = new THREE.Vector3(1, 0, 0); sunK = 1; fq = new THREE.Quaternion(); fqi = new THREE.Quaternion(); hidden = new Set<string>(); wh = { on: false, l: 60, a: 2.4, side: 0 }; near: Body | null = null; spinBH = 0;
  constructor(scene: THREE.Scene) {
    this.scene = scene; const S = tex('tex/planets/sky.webp', false); S.wrapT = THREE.ClampToEdgeWrapping;
    this.bg = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, toneMapped: false, uniforms: { iP: { value: new THREE.Matrix4() }, iV: { value: new THREE.Matrix3() }, skyT: { value: S }, px: { value: .001 }, skyK: { value: 1 }, F: { value: new THREE.Matrix3() }, bh: { value: new THREE.Vector4(0, 0, 0, 0) }, bhN: { value: new THREE.Vector3(.18, .95, .25).normalize() }, tm: { value: 0 }, NS: { value: 90 }, wh: { value: new THREE.Vector4(0, 0, -1, 0) }, whL: { value: 60 }, whA: { value: 2.4 }, side: { value: 0 } }, vertexShader: VERT, fragmentShader: `precision highp float;varying vec3 rd;uniform mat3 F;uniform vec4 bh,wh;uniform vec3 bhN;uniform float tm,NS,whL,whA,side;${HASH}${STARS}
      vec3 disc(vec3 p,vec3 v,out float al){float r=length(p);float x=(r-2.1)/6.6;vec3 u=normalize(cross(bhN,vec3(0.,.3,1.)));vec3 w=cross(bhN,u);float a=atan(dot(p,w),dot(p,u));float om=1.6*pow(r,-1.5);float n=0.,am=.5;for(int i=0;i<4;i++){float k=pow(2.,float(i));n+=am*vn(vec3(r*3.2*k,cos(a-om*tm)*r*.9*k,sin(a-om*tm)*r*.9*k));am*=.5;}float d=smoothstep(0.,.10,x)*smoothstep(1.,.35,x)*(.25+1.1*n*n*1.6);vec3 tv=normalize(cross(bhN,p));float be=sqrt(.5/r);float D=1./(1.+be*dot(tv,v)*1.35);float g=sqrt(max(0.,1.-1.05/r))*D;float T=pow(2.4/r,.62)*g;vec3 c=vec3(1.,.50*T+.22*T*T,.10*T+.32*T*T*T);al=clamp(d*1.25,0.,.97);return c*d*pow(g,3.2)*pow(2.6/r,1.7)*9.5;}
      float KK(float k){float a=1.,g=sqrt(max(1e-7,1.-k*k));for(int i=0;i<5;i++){float t=.5*(a+g);g=sqrt(a*g);a=t;}return 1.5707963/a;}
      float inc(float k,float a,float b){float s=0.;const float n=20.;for(float i=0.;i<n;i++){float th=mix(a,b,(i+.5)/n);float c=cos(th);s+=k/sqrt(max(1e-5,1.-k*k*c*c));}return s*(b-a)/n;}
      vec3 beyond(vec3 d){vec3 q=vec3(-d.z,d.x,-d.y);vec3 c=cosmos(q,0.)*vec3(1.15,.95,.85);vec3 b=normalize(vec3(.35,.18,-.92));float m=acos(clamp(dot(d,b),-1.,1.));vec3 u=normalize(cross(b,vec3(.1,1.,.2))),w=cross(b,u);vec2 p=vec2(dot(d,u),dot(d,w))*22.;float r=length(p);float e=length(p*vec2(1.,5.));c+=step(dot(-d,b),0.)*(vec3(1.,.62,.30)*(exp(-pow((e-2.4)/1.0,2.))*2.6+exp(-pow((r-1.25)/.09,2.))*2.4)*step(.95,max(r,e*.42)));return c+vec3(.30,.14,.06)*exp(-m*m*18.)*.35;}
      void main(){vec3 d=normalize(rd);vec3 col=vec3(0.);float T=1.;
       if(wh.w>.5){vec3 n=-wh.xyz;float ca=dot(d,n);vec3 t=d-n*ca;float sa=length(t);t/=max(sa,1e-5);float R=sqrt(whL*whL+whA*whA);float k=R*sa/whA;float thc=atan(whL,whA);float ph;bool oth=false;const float H=1.5707963;if(ca>0.){ph=inc(k,thc,H);if(whL<0.){if(k<1.)ph=inc(k,thc,H);else{ph=2.*KK(1./k)*1.-inc(min(k,1e4),-H,thc);oth=true;}}}else{if(whL>=0.){if(k<1.){ph=inc(k,-H,thc);oth=true;}else ph=2.*KK(1./k)-inc(k,thc,H);}else{ph=inc(k,-H,thc);oth=true;}}
         vec3 o=n*cos(ph)+t*sin(ph);bool far=oth!=(side>.5);float ring=exp(-pow((k-1.)/.012,2.));vec3 c=far?beyond(o):cosmos(F*o,0.);gl_FragColor=vec4(c+vec3(.75,.85,1.)*ring*.05,1.);return;}
       if(bh.w>.5){float D=length(bh.xyz);vec3 x=-bh.xyz;vec3 v=d;float b=length(cross(x,v));if(b<16.||D<16.){if(D>24.){float t0=-dot(x,v)-sqrt(max(0.,24.*24.-b*b));if(t0>0.)x+=v*t0;}float h2=dot(cross(x,v),cross(x,v));bool in_=false;float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
          for(float i=0.;i<160.;i++){if(i>=NS)break;float r2=dot(x,x),r=sqrt(r2);if(r<1.){in_=true;break;}if(r>26.&&dot(x,v)>0.)break;float dt=clamp((r-.92)*.17,.03,1.9);if(i<1.)dt*=.4+.6*j;float s0=dot(x,bhN);vec3 a=-1.5*h2*x/(r2*r2*r);vec3 x1=x+v*dt+.5*a*dt*dt;float s1=dot(x1,bhN);v+=a*dt;if(s0*s1<0.){vec3 p=mix(x,x1,s0/(s0-s1));float pr=length(p);if(pr>2.1&&pr<8.7){float al;vec3 c=disc(p,normalize(v),al);col+=T*c;T*=1.-al;if(T<.03)break;}}x=x1;}
          if(in_)T=0.;d=normalize(v);}else{vec3 p=x-v*dot(x,v);d=normalize(v-p/b*(2./b));}}
       if(T>.01)col+=T*(side>.5?beyond(d)*.0+cosmos(F*d.zxy,0.)*vec3(1.1,.96,.9):cosmos(F*d,0.));gl_FragColor=vec4(col,1.);}` });
    const m = new THREE.Mesh(quad, this.bg); m.frustumCulled = false; m.renderOrder = -1e6; scene.add(m);
    const sm = new THREE.ShaderMaterial({ transparent: true, depthTest: false, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false, uniforms: { iP: this.bg.uniforms.iP, iV: this.bg.uniforms.iV, s: { value: new THREE.Vector3() }, a: { value: .0047 }, k: { value: 1 } }, vertexShader: VERT, fragmentShader: `varying vec3 rd;uniform vec3 s;uniform float a,k;void main(){vec3 d=normalize(rd);float m=length(cross(d,s));if(dot(d,s)<0.)discard;float e=smoothstep(a*1.06,a*.94,m);float l=sqrt(max(0.,1.-m*m/(a*a)));float g=.0009/(m*m*22.+.004)*.35+exp(-m*42.)*.22;gl_FragColor=vec4(vec3(1.,.95,.86)*(e*(.45+.55*l)*160.+g*k),1.);}` }); this.sun = new THREE.Mesh(quad, sm); this.sun.frustumCulled = false; this.sun.renderOrder = -1e5; scene.add(this.sun);
  }
  globe(id: string) { let g = this.globes.get(id); if (!g) { g = new Globe(body(id), this); this.globes.set(id, g); this.scene.add(g.mesh); } return g; }
  /** cam: camera position in km (system inertial). frame: rotation inertial -> render frame */
  update(t: number, sys: 'sol' | 'thresher', camKm: THREE.Vector3, frame: THREE.Quaternion, c: THREE.PerspectiveCamera, h: number, fovDeg: number, focus: Body | null, dt = .016) {
    this.t = t; this.sys = sys; this.cam.copy(camKm); this.fq.copy(frame); this.fqi.copy(frame).invert(); this.near = focus; const u = this.bg.uniforms; c.updateMatrixWorld(); u.iP.value.copy(c.projectionMatrixInverse); u.iV.value.setFromMatrix4(c.matrixWorld); u.F.value.setFromMatrix4(new THREE.Matrix4().makeRotationFromQuaternion(this.fqi)); u.px.value = 2 * Math.tan(fovDeg * Math.PI / 360) / h; this.spinBH += dt * 1.6; u.tm.value = this.spinBH; u.NS.value = ({ performance: 56, medium: 80, high: 104, ultra: 130, cinematic: 160 })[settings.quality]; u.side.value = sys === 'sol' ? 0 : 1; void profile;
    this.sunK = sunAt(sys, camKm, this.sunDir); this.sunDir.applyQuaternion(frame); const v = new THREE.Vector3(); if (sys === 'thresher') { const r = camKm.length() / 2.95e8, D = 4.5 + r * 1.6; v.copy(camKm).negate().normalize().applyQuaternion(frame).multiplyScalar(D); u.bh.value.set(v.x, v.y, v.z, 1); u.bhN.value.set(.18, .95, .25).normalize().applyQuaternion(frame); } else u.bh.value.w = 0;
    const s = (this.sun.material as THREE.ShaderMaterial).uniforms; this.sun.visible = sys === 'sol'; s.s.value.copy(this.sunDir); s.a.value = 695700 / camKm.length(); s.k.value = 1;
    const gate = body(sys === 'sol' ? 'furrow' : 'gate2'); if (this.wh.on) { u.wh.value.w = 1; u.whL.value = this.wh.l; u.whA.value = this.wh.a; } else { const p = posOf(gate, t, v).sub(camKm), d = p.length(); if (d < 5000) { p.normalize().applyQuaternion(frame); u.wh.value.set(p.x, p.y, p.z, 1); u.whL.value = Math.sqrt(Math.max(0, d * d - gate.R * gate.R)); u.whA.value = gate.R; } else u.wh.value.w = 0; }
    for (const b of BODIES) { if (b.kind === 'star' || b.kind === 'hole' || b.kind === 'gate') continue; const old = this.globes.get(b.id); if (b.sys !== sys || this.hidden.has(b.id) || this.wh.on) { if (old) old.mesh.visible = false; continue; } const p = posOf(b, t, v).sub(camKm), d = p.length(); const ang = b.R / d; if (ang < 2.2e-5 && b.parent) { if (old) old.mesh.visible = false; continue; } this.globe(b.id).update(p, d, frame, c, h, fovDeg); }
  }
}
export class Globe {
  mesh: THREE.Mesh; u: any; alt = 0; fade = 1;
  constructor(public b: Body, public co: Cosmos) {
    const a = b.atmo, bg = co.bg.uniforms; const T = tex(`tex/planets/${b.map}.webp`, true); T.wrapT = THREE.ClampToEdgeWrapping; T.anisotropy = 4; const er = b.id === 'earth'; this.u = { iP: bg.iP, iV: bg.iV, C: { value: new THREE.Vector3() }, c2: { value: 1 }, nr: { value: 0 }, M: { value: new THREE.Matrix3() }, map: { value: T }, cl: { value: er ? tex('tex/planets/earth_c.webp') : T }, S: { value: new THREE.Vector3() }, I: { value: 1 }, px: bg.px, AC: { value: new THREE.Vector4(...(a?.col || [0, 0, 0]), a?.dens || 0) }, AH: { value: (a?.h || 1) / b.R }, rg: { value: new THREE.Vector2(...(b.ring || [0, 0])) }, tm: { value: 0 }, vis: { value: 1 } };
    const m = new THREE.ShaderMaterial({ transparent: true, depthTest: false, depthWrite: false, toneMapped: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, uniforms: this.u, defines: { KIND: b.kind === 'gas' ? 1 : 0, ...(er ? { EARTH: 1 } : {}), ...(b.id === 'tarn' || b.id === 'titan' ? { SEA: 1 } : {}), ...(b.ring ? { RING: 1 } : {}), ...(a ? { ATM: 1 } : {}), OCT: settings.quality === 'performance' ? 4 : 7 }, vertexShader: VERT, fragmentShader: `precision highp float;varying vec3 rd;uniform vec3 C,S;uniform float c2,nr,I,px,AH,tm,vis;uniform mat3 M;uniform sampler2D map,cl;uniform vec4 AC;uniform vec2 rg;${HASH}
      vec4 smp(sampler2D t,vec3 q,float fp){vec2 uv=vec2(atan(-q.z,q.x)/6.2831853+.5,.5-asin(clamp(q.y,-1.,1.))/3.14159265);return textureLod(t,uv,max(0.,log2(fp*326.)));}
      vec4 ring(vec3 p){float r=length(p);float x=(r-rg.x)/(rg.y-rg.x);if(x<0.||x>1.)return vec4(0.);if(rg.y-rg.x<.2)return vec4(vec3(.5,.55,.58),.25*smoothstep(0.,.3,x)*smoothstep(1.,.7,x));float n=vn(vec3(x*90.,3.,1.))*.5+vn(vec3(x*310.,7.,1.))*.35+vn(vec3(x*900.,9.,1.))*.15;float d=mix(.16,.22,smoothstep(0.,.14,x));d=mix(d,.95,smoothstep(.27,.31,x));d*=1.-.93*smoothstep(.665,.675,x)*smoothstep(.735,.725,x);d=mix(d,d*.62,smoothstep(.73,.74,x));d*=1.-.9*smoothstep(.925,.928,x)*smoothstep(.936,.933,x);d*=smoothstep(1.,.985,x);return vec4(mix(vec3(.62,.54,.42),vec3(.93,.84,.68),n),d*(.55+.6*n));}
      vec2 ss2(vec3 p,vec3 d,float r){float b=dot(p,d),h=b*b-dot(p,p)+r*r;return h<0.?vec2(1e9,-1e9):vec2(-b-sqrt(h),-b+sqrt(h));}
      void main(){vec3 d=normalize(rd);float b=dot(d,C);vec3 per=C-d*b;float disc=nr>.5?b*b-c2:1.-dot(per,per);float L=length(C);float t=1e9;vec3 col=vec3(0.);float al=0.;float hit=0.;float aa=L*px;
       if(disc>-aa*2.&&b>0.){float cov=nr>.5&&c2<.5?step(0.,disc):smoothstep(-aa,aa,disc);float sq=sqrt(max(disc,0.));t=b-sq;if(cov>0.&&t>0.){hit=1.;vec3 n=normalize(d*t-C);vec3 q=M*n;float ndv=max(dot(-d,n),.04);float fp=t*px/ndv;vec3 A=smp(map,q,fp).rgb;float ndl=dot(n,S);
         #if KIND==0
         float f=22.,am=.5,s=0.;vec3 g=vec3(0.);for(int i=0;i<OCT;i++){float fd=smoothstep(.6,.12,fp*f);if(fd<=0.)break;float e=.16;vec3 p=q*f+float(i)*3.7;float v=vn(p);s+=(v-.5)*am*fd;g+=(vec3(vn(p+vec3(e,0,0)),vn(p+vec3(0,e,0)),vn(p+vec3(0,0,e)))-v)*am*fd;f*=3.1;am*=.72;}A*=1.+s*.85;vec3 bn=normalize(n-(g-dot(g,q)*q)*M*1.5);
         #else
         vec3 bn=n;{float fd=smoothstep(.5,.1,fp*60.);if(fd>0.){vec3 p=q*vec3(60.,240.,60.)+vec3(tm*.002,0.,0.);A*=1.+(vn(p)+.5*vn(p*2.7)-.75)*.22*fd;}}
         #endif
         float nl=max(dot(bn,S),0.)*smoothstep(-.03,.05,ndl);
         #ifdef EARTH
         float sea=smoothstep(.02,.07,A.b-A.r);nl=mix(nl,max(ndl,0.),sea);vec3 hv=normalize(S-d);float sp=pow(max(dot(n,hv),0.),160.)*sea*2.6;
         #elif defined(SEA)
         float sea=smoothstep(.16,.06,A.r);vec3 hv=normalize(S-d);float sp=pow(max(dot(n,hv),0.),120.)*sea*1.4;
         #else
         float sp=0.;
         #endif
         float sh=1.;
         #ifdef RING
         {vec3 N=transpose(M)*vec3(0.,1.,0.);float dn=dot(S,N);float tt=-dot(n,N)/dn;if(tt>0.)sh=1.-ring(n+S*tt).a*.85;}
         #endif
         col=(A*nl+sp*nl)*I*sh+A*I*.0012;
         #ifdef EARTH
         {float a0=tm*.0000009;vec3 qc=vec3(q.x*cos(a0)-q.z*sin(a0),q.y,q.x*sin(a0)+q.z*cos(a0));vec3 qs=normalize(qc+M*S*.004);float cf=fp;float c=smp(cl,qc,cf).r;float nn=vn(qc*70.)*.5+vn(qc*230.)*.3+vn(qc*760.)*.2;c=smoothstep(.12,.72,c*(.62+.78*nn));float cs=smp(cl,qs,cf).r;col*=1.-.45*cs*vis;float cl_=max(ndl,0.)*smoothstep(-.06,.12,ndl);col=mix(col,vec3(.92,.94,.96)*cl_*I*(.62+.38*nn),c*.93*vis);}
         #endif
         al=cov;col*=cov;}}
       #ifdef ATM
       {float At=1.+AH*9.;vec2 h2;float bb=b*b-((nr>.5?c2+1.:L*L)-At*At);if(bb>0.){float q=sqrt(bb);float a0=max(0.,b-q),a1=min(b+q,hit>.5?t:1e9);if(a1>a0){vec3 bt=AC.rgb*AC.w*.075;vec3 od=vec3(0.),R=vec3(0.);float mu=dot(d,S);float ph=.75*(1.+mu*mu)+1.6*pow(max(mu,0.),24.)*.5;const int N=12;float ds=(a1-a0)/float(N);float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));for(int i=0;i<N;i++){vec3 p=d*(a0+(float(i)+.25+.5*j)*ds)-C;float r=length(p);float h=r-1.;float dn=exp(-max(h,0.)/AH)*ds/AH;vec3 nn=p/r;float ms=dot(nn,S);float kk=sqrt(1.27*AH);float ch=1./(max(ms,0.)+kk*exp(-max(ms,0.)*6.)+.02);float hz=ms+sqrt(max(0.,1.-1./(r*r)));float lit=smoothstep(-.05,.06,hz);vec3 to=bt*exp(-max(h,0.)/AH)*ch;od+=bt*dn*.5;R+=exp(-od-to)*lit*dn;od+=bt*dn*.5;}vec3 Tt=exp(-od);vec3 sc=R*bt*ph*I*.62;col=col*Tt+sc;al=al+(1.-al)*(1.-dot(Tt,vec3(.333)));}}}
       #endif
       #ifdef RING
       {vec3 N=transpose(M)*vec3(0.,1.,0.);float dn=dot(d,N);float tr=dot(C,N)/dn;if(tr>0.&&(hit<.5||tr<t)){vec3 p=d*tr-C;vec4 r=ring(p);if(r.a>0.){vec2 sd=ss2(p,S,1.);float lit=(sd.x<1e8&&sd.x>0.)?.02:1.;float side=dot(S,N)*dot(-d,N)>0.?1.:.42;vec3 c=r.rgb*I*.62*lit*side*(.35+.65*abs(dot(S,N))+.2);col=mix(col,c,r.a);al=al+(1.-al)*r.a;}}}
       #endif
       gl_FragColor=vec4(col,al)*vis;}` });
    this.mesh = new THREE.Mesh(quad, m); this.mesh.frustumCulled = false;
  }
  update(p: THREE.Vector3, d: number, frame: THREE.Quaternion, c: THREE.PerspectiveCamera, h: number, fov: number) {
    const b = this.b, u = this.u, R = b.R; this.alt = d - R; const cc = p.clone().multiplyScalar(1 / R).applyQuaternion(frame); u.C.value.copy(cc); const dd = d / R; u.nr.value = dd < 4 ? 1 : 0; u.c2.value = (dd - 1) * (dd + 1); const q = spinQ(b, this.co.t).invert().multiply(this.co.fqi); u.M.value.setFromMatrix4(new THREE.Matrix4().makeRotationFromQuaternion(q)); const pb = new THREE.Vector3().copy(p).add(this.co.cam), sd = new THREE.Vector3(); const k = sunAt(b.sys, pb, sd); u.S.value.copy(sd.applyQuaternion(frame)); u.I.value = 3.3 * Math.pow(k, .22); u.tm.value = this.co.t % 1e7; this.mesh.renderOrder = -Math.log(d) * 100; u.vis.value = this.fade;
    // scissored quad: only shade pixels the disc (plus air and rings) can touch
    const ext = (b.ring ? b.ring[1] : 1 + (b.atmo ? b.atmo.h * 9 / R : 0)) * 1.02, ang = ext / dd; const f = new THREE.Vector3(0, 0, -1).applyQuaternion(c.quaternion), ca = cc.clone().normalize().dot(f); const half = fov * Math.PI / 360, diag = Math.atan(Math.tan(half) * Math.hypot(1, c.aspect)); this.mesh.visible = this.fade > .004 && (dd < 1.6 || Math.acos(clamp(ca, -1, 1)) < diag + Math.asin(Math.min(1, ang)) + .02) && ang * h / (2 * Math.tan(half)) > .15;
    const pos = (this.mesh.geometry as THREE.BufferGeometry); if (ang < .25 && this.mesh.visible) { const v = cc.clone().applyQuaternion(c.quaternion.clone().invert()), tz = -v.z, sx = v.x / tz / (Math.tan(half) * c.aspect), sy = v.y / tz / Math.tan(half), r = ang * 1.12 / Math.tan(half) + 3 / h; if (pos === quad) this.mesh.geometry = new THREE.PlaneGeometry(2, 2); const a = this.mesh.geometry.attributes.position as THREE.BufferAttribute, rx = r / c.aspect; [[-1, 1], [1, 1], [-1, -1], [1, -1]].forEach(([i, j], q) => a.setXY(q, clamp(sx + i * rx, -1, 1), clamp(sy + j * r, -1, 1))); a.needsUpdate = true; } else if (pos !== quad) { const a = pos.attributes.position as THREE.BufferAttribute;[[-1, 1], [1, 1], [-1, -1], [1, -1]].forEach(([i, j], q) => a.setXY(q, i, j)); a.needsUpdate = true; }
  }
}
