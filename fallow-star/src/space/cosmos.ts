import * as THREE from 'three';
import { onShelf, tex, texLo } from '../core/assets';
import { Body, BODIES, ASTERION, HELION, DWARF, body, posOf, spinQ, sunAt, dwarfs, flare, headTo, TO_ASTERION, type Sys, type Seen } from './bodies';
import { Prime } from '../helion/prime';
import { profile, settings, clamp } from '../core/globals';
/** Everything astronomical. Drawn by the far camera, which sits at the origin; all vectors are camera-relative and computed in doubles. */
const VERT = `varying vec3 rd;uniform mat4 iP;uniform mat3 iV;void main(){vec4 p=iP*vec4(position.xy,.5,1.);rd=iV*(p.xyz/p.w);gl_Position=vec4(position.xy,.5,1.);}`;
const HASH = `vec3 h33(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.xxy+p.yxx)*p.zyx);}float h13(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h13(i),h13(i+vec3(1,0,0)),f.x),mix(h13(i+vec3(0,1,0)),h13(i+vec3(1,1,0)),f.x),f.y),mix(mix(h13(i+vec3(0,0,1)),h13(i+vec3(1,0,1)),f.x),mix(h13(i+vec3(0,1,1)),h13(i+vec3(1,1,1)),f.x),f.y),f.z);}
/* value noise with its exact gradient in .yzw */
vec4 vd(vec3 x){vec3 i=floor(x),w=x-i;vec3 u=w*w*(3.-2.*w),du=6.*w*(1.-w);float a=h13(i),b=h13(i+vec3(1,0,0)),c=h13(i+vec3(0,1,0)),d=h13(i+vec3(1,1,0)),e=h13(i+vec3(0,0,1)),f=h13(i+vec3(1,0,1)),g=h13(i+vec3(0,1,1)),h=h13(i+vec3(1,1,1));float k1=b-a,k2=c-a,k3=e-a,k4=a-b-c+d,k5=a-c-e+g,k6=a-b-e+f,k7=-a+b+c-d+e-f-g+h;return vec4(a+k1*u.x+k2*u.y+k3*u.z+k4*u.x*u.y+k5*u.y*u.z+k6*u.z*u.x+k7*u.x*u.y*u.z,du*vec3(k1+k4*u.y+k6*u.z+k7*u.y*u.z,k2+k5*u.z+k4*u.x+k7*u.z*u.x,k3+k6*u.x+k5*u.y+k7*u.x*u.y));}`;
/* star field and Milky Way as a pure function of direction, so lensing can bend it */
const STARS = `uniform sampler2D skyT;uniform float px,skyK;uniform vec4 lone;uniform vec3 loneC;const mat3 GAL=mat3(-.0548,.4941,-.8677,-.8734,-.4448,-.1981,-.4838,.7470,.4560);
vec3 starLayer(vec3 d,float N,float dens,float br){vec3 a=abs(d);float m=max(a.x,max(a.y,a.z));vec3 q=d/m;vec2 u;float f;if(a.x==m){u=q.yz;f=d.x>0.?1.:2.;}else if(a.y==m){u=q.xz;f=d.y>0.?3.:4.;}else{u=q.xy;f=d.z>0.?5.:6.;}vec2 g=(u*.5+.5)*N,c=floor(g);vec3 r=vec3(0.);
 for(int i=0;i<4;i++){vec2 o=c+vec2(float(i&1),float(i>>1))*sign(fract(g)-.5)*vec2(1.);vec3 h=h33(vec3(o,f*17.+N));if(h.z>dens)continue;vec3 k=h33(vec3(o+7.7,f*3.+N));vec2 p=(o+.2+.6*h.xy)/N*2.-1.;float s=length(u-p);float mag=pow(k.x,9.)*br+.03*br;float w=px*(.72+.30*sqrt(mag));float e=exp(-s*s/(w*w));vec3 col=mix(vec3(1.,.72,.46),vec3(.66,.80,1.),smoothstep(.1,.9,k.y));r+=col*mag*e;}return r;}
vec3 cosmos(vec3 d,float lodb){vec3 g=GAL*d;vec2 uv=vec2(atan(g.z,g.x)/6.2831853+.5,.5-asin(clamp(g.y,-1.,1.))/3.14159265);vec3 m=textureLod(skyT,uv,lodb).rgb;m*=m;return (m*.13+starLayer(d,17.,.15,1.9)+starLayer(d,60.,.18,.36)+starLayer(d,150.,.26,.10)+loneC*lone.w*exp(-dot(d-lone.xyz,d-lone.xyz)/(px*px*2.2)))*skyK;}`;
const quad = new THREE.PlaneGeometry(2, 2), ALL = [...BODIES, ...ASTERION, ...HELION];
/** The field of SOLSTICE seen from within and without: an egg of folded space round the hull. A ray that crosses its skin is turned aside, most where it only grazes it; ahead the sky is drawn together, astern it thins out and goes dark. Qualitative, and labelled so aboard */
const WARP = `uniform vec4 wq;uniform vec3 wo,wc;uniform float wk,wt,wn;
      vec3 qr(vec4 q,vec3 v){return v+2.*cross(q.xyz,cross(q.xyz,v)+q.w*v);}
      /* height of the folds on the skin, travelling aft, and their slope */
      vec4 fold(vec3 p){vec3 a=p*vec3(1.7,1.7,2.3)+vec3(0.,0.,-wt*.55);vec4 u=vd(a);vec4 w=vd(p*vec3(4.1,4.1,3.1)+vec3(wt*.13,0.,-wt*1.1)+u.x*1.4);return vec4(u.x*.65+w.x*.35,u.yzw*vec3(1.7,1.7,2.3)*.65+w.yzw*vec3(4.1,4.1,3.1)*.35);}
      vec3 bend(vec3 d,out vec3 add){add=vec3(0.);vec3 v=qr(wq,d),E=vec3(82.,82.,132.),o=wo/E,r=v/E;float a=dot(r,r),b=dot(o,r),c=dot(o,o)-1.,h=b*b-a*c;
       if(h>0.){h=sqrt(h);for(int i=0;i<2;i++){float t=(i==0?-b-h:-b+h)/a;if(t<0.)continue;vec3 p=o+r*t,n=normalize(p/E);float g=abs(dot(normalize(v),n)),fr=pow(1.-g,3.);vec4 f=fold(p);vec3 gr=f.yzw-n*dot(f.yzw,n);
          /* the two rings hold the skin: it is tightest above them */ float hold=exp(-pow((p.z*E.z+22.)/15.,2.))+exp(-pow((p.z*E.z-61.)/15.,2.));
          float k=wk*(i==0?-1.:1.);v=normalize(v+n*(.10+.62*fr)*k+gr*(.030+.050*wn+.05*fr)*wk);
          float ca=pow(clamp(1.-abs(f.x*2.-1.)*2.6,0.,1.),5.);add+=(vec3(.10,.55,.80)*fr*.55+mix(vec3(.14,.62,.86),vec3(.58,.36,.95),smoothstep(-.7,.7,p.z))*(ca*(.05+.55*fr)+hold*(.03+.30*fr)))*wk*(.35+.65*wn+.25);}}
       /* the sky ahead (-z) is drawn together */ float ct=-v.z,D=1.+wk*wk*1.9;vec2 q=v.xy;float s=length(q),th=atan(s,ct),t2=2.*atan(min(tan(min(th,3.1414)*.5)*D,1e5));vec3 nv=vec3(s>1e-6?q/s*sin(t2):vec2(0.),-cos(t2));vec4 iq=vec4(-wq.xyz,wq.w);float aft=smoothstep(2.1,3.1,t2)*wk;add+=vec3(.05,.10,.20)*pow(max(ct,0.),18.)*wk*.55;wcol=mix(vec3(1.),mix(vec3(.80,.95,1.30)*(1.+.7*wk),vec3(1.2,.55,.30)*(1.-.92*aft),smoothstep(.8,2.4,t2)),wk);return qr(iq,nv);}`;
/** the path of the sun on open water: seen from high up it is not a disc but a crowd of sparks, thicker where the wind has roughened the sea and thin along the slicks */
const GLIT = `float glit(vec3 q,float fp){vec3 w=q*vec3(38.,74.,38.);w+=(vec3(vn(w*.7),vn(w*.7+9.),vn(w*.7+17.))-.5)*3.2;/* slicks, drawn out by the currents */float r=vn(w)*.6+vn(w*vec3(2.3,4.4,2.3))*.4,sl=smoothstep(.34,.60,r)*(1.-.55*smoothstep(.90,1.,1.-abs(r*2.-1.)));float s=0.,k0=0.,f=1100.,a=1.;for(int i=0;i<5;i++){float k=smoothstep(.62,.16,fp*f);if(k<=0.)break;s+=(vn(q*f+float(i)*7.3)-.5)*a*k;k0+=a*k;f*=2.6;a*=.95;}float g=exp(s*4.2/max(sqrt(k0),1.));return (.30+.95*sl)*mix(1.,g,clamp(k0,0.,1.));}`;
export class Cosmos { /** the last step, seconds */ dt = .016;
  prime!: Prime; scene: THREE.Scene; t = 0; sys: Sys = 'sol'; cam = new THREE.Vector3(); bg: THREE.ShaderMaterial; globes = new Map<string, Globe>(); sun: THREE.Mesh; /** the two suns of Asterion, and what is seen of them now */ dwarfs: THREE.Mesh[] = []; seen: Seen[] = []; /** the field round the ship: strength, unrest, the camera in the ship's axes and how the ship lies */ warp = { k: 0, n: 0, t: 0, q: new THREE.Quaternion(), o: new THREE.Vector3() }; sunDir = new THREE.Vector3(1, 0, 0); sunK = 1; fq = new THREE.Quaternion(); fqi = new THREE.Quaternion(); hidden = new Set<string>(); wh = { on: false, l: 60, a: 2.4, side: 0 }; near: Body | null = null; spinBH = 0; private sysWas: Sys = 'sol';
  constructor(scene: THREE.Scene) {
    this.scene = scene; const S = tex('tex/planets/sky.webp', false); S.wrapT = THREE.ClampToEdgeWrapping;
    this.bg = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, toneMapped: false, uniforms: { iP: { value: new THREE.Matrix4() }, iV: { value: new THREE.Matrix3() }, skyT: { value: S }, px: { value: .001 }, skyK: { value: .42 }, F: { value: new THREE.Matrix3() }, bh: { value: new THREE.Vector4(0, 0, 0, 0) }, bhN: { value: new THREE.Vector3(.18, .95, .25).normalize() }, tm: { value: 0 }, NS: { value: 90 }, wh: { value: new THREE.Vector4(0, 0, -1, 0) }, whL: { value: 60 }, whA: { value: 2.4 }, side: { value: 0 }, lone: { value: new THREE.Vector4(0, 0, 0, 0) }, loneC: { value: new THREE.Vector3(1, 1, 1) }, wq: { value: new THREE.Vector4(0, 0, 0, 1) }, wo: { value: new THREE.Vector3() }, wc: { value: new THREE.Vector3() }, wk: { value: 0 }, wt: { value: 0 }, wn: { value: 0 } }, vertexShader: VERT, fragmentShader: `precision highp float;varying vec3 rd;uniform mat3 F;uniform vec4 bh,wh;uniform vec3 bhN;uniform float tm,NS,whL,whA,side;${HASH}${STARS}vec3 wcol=vec3(1.);${WARP}
      vec3 disc(vec3 p,vec3 v,out float al){float r=length(p);float x=(r-2.1)/6.6;vec3 u=normalize(cross(bhN,vec3(0.,.3,1.)));vec3 w=cross(bhN,u);float a=atan(dot(p,w),dot(p,u));float om=1.6*pow(r,-1.5);float n=0.,am=.5;for(int i=0;i<4;i++){float k=pow(2.,float(i));n+=am*vn(vec3(r*3.2*k,cos(a-om*tm)*r*.9*k,sin(a-om*tm)*r*.9*k));am*=.5;}float d=smoothstep(0.,.10,x)*smoothstep(1.,.35,x)*(.25+1.1*n*n*1.6);vec3 tv=normalize(cross(bhN,p));float be=sqrt(.5/r);float D=1./(1.+be*dot(tv,v)*1.35);float g=sqrt(max(0.,1.-1.05/r))*D;float T=pow(2.4/r,.62)*g;vec3 c=vec3(1.,.50*T+.22*T*T,.10*T+.32*T*T*T);al=clamp(d*1.25,0.,.97);return c*d*pow(g,3.2)*pow(2.6/r,1.7)*9.5;}
      float wfr(vec3 x,vec3 v){float s=dot(x,v)/length(x);return .5-.75*(s-s*s*s/3.);}
      float KK(float k){float a=1.,g=sqrt(max(1e-7,1.-k*k));for(int i=0;i<5;i++){float t=.5*(a+g);g=sqrt(a*g);a=t;}return 1.5707963/a;}
      float incO(float k,float a){float p=asin(min(1.,k*cos(a))),q=1./k,s=0.;for(float i=0.;i<16.;i++){float z=q*sin(p*(i+.5)/16.);s+=1./sqrt(max(1e-5,1.-z*z));}return s*p/16.;}
      float inc(float k,float a,float b){float s=0.;const float n=20.;for(float i=0.;i<n;i++){float th=mix(a,b,(i+.5)/n);float c=cos(th);s+=k/sqrt(max(1e-5,1.-k*k*c*c));}return s*(b-a)/n;}
      vec3 beyond(vec3 d){vec3 q=vec3(-d.z,d.x,-d.y);vec3 c=cosmos(q,0.)*vec3(1.15,.95,.85);vec3 b=normalize(vec3(.35,.18,-.92));float m=acos(clamp(dot(d,b),-1.,1.));vec3 u=normalize(cross(b,vec3(.1,1.,.2))),w=cross(b,u);vec2 p=vec2(dot(d,u),dot(d,w))*22.;float r=length(p),e=length(p*vec2(1.,5.));if(dot(d,b)>0.&&r<12.){float sh=smoothstep(.97,1.06,r),fr=smoothstep(.04,-.04,p.y),dop=1.+.55*p.x/max(e,1.);
        float dk=smoothstep(1.25,1.75,e)*exp(-max(0.,e-1.7)*.62)*3.2*smoothstep(12.,8.,r),ar=exp(-(r-1.30)*(r-1.30)*70.)*1.9+exp(-(r-1.06)*(r-1.06)*2600.)*1.6;c*=sh;c+=mix(vec3(1.,.44,.14),vec3(1.,.86,.66),smoothstep(5.,1.6,e))*dk*dop*mix(sh,1.,fr)+vec3(1.,.72,.44)*ar*sh*(1.+.35*p.x);}return c+vec3(.30,.14,.06)*exp(-m*m*18.)*.35;}
      void main(){vec3 d=normalize(rd);vec3 col=vec3(0.);float T=1.;vec3 wadd=vec3(0.);if(wk>.0005)d=bend(d,wadd);
       if(wh.w>.5){vec3 n=-wh.xyz;float ca=dot(d,n);vec3 t=d-n*ca;float sa=length(t);t/=max(sa,1e-5);float R=sqrt(whL*whL+whA*whA);float k=R*sa/whA;float thc=atan(whL,whA);float ph;bool oth;const float H=1.5707963;if(k>=1.){float io=incO(k,abs(thc));ph=(ca>0.)==(whL>=0.)?io:2.*KK(1./k)-io;oth=whL<0.;}else if(ca>0.){ph=inc(k,thc,H);oth=false;}else{ph=inc(k,-H,thc);oth=true;}
         vec3 o=n*cos(ph)+t*sin(ph);bool far=oth!=(side>.5);float ring=exp(-(k-1.)*(k-1.)*6944.);vec3 c=far?beyond(o):cosmos(F*o,0.);c+=vec3(.75,.85,1.)*ring*.05;if(!(dot(abs(c),vec3(1.))<1e6))c=vec3(0.);gl_FragColor=vec4(c,1.);return;}
       if(bh.w>.5){float D=length(bh.xyz);vec3 x=-bh.xyz;vec3 v=d;float b=length(cross(x,v));if(b<16.||D<16.){if(D>24.){float t0=-dot(x,v)-sqrt(max(0.,24.*24.-b*b));if(t0>0.){vec3 x0=x;x+=v*t0;vec3 p=x-v*dot(x,v);v=normalize(v-p/max(b*b,1e-4)*2.*(wfr(x0,v)-wfr(x,v)));}}float h2=dot(cross(x,v),cross(x,v));bool in_=false;float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
          for(float i=0.;i<160.;i++){if(i>=NS)break;float r2=dot(x,x),r=sqrt(r2);if(r<1.){in_=true;break;}if(r>26.&&dot(x,v)>0.)break;float dt=clamp((r-.92)*.17,.03,1.9);if(i<1.)dt*=.4+.6*j;float s0=dot(x,bhN);vec3 a=-1.5*h2*x/(r2*r2*r);vec3 x1=x+v*dt+.5*a*dt*dt;float s1=dot(x1,bhN);v+=a*dt;if(s0*s1<0.){vec3 p=mix(x,x1,s0/(s0-s1));float pr=length(p);if(pr>2.1&&pr<8.7){float al;vec3 c=disc(p,normalize(v),al);col+=T*c;T*=1.-al;if(T<.03)break;}}x=x1;}
          if(in_)T=0.;v=normalize(v);{vec3 p=x-v*dot(x,v);float pb=max(length(p),2.);d=normalize(v-p/(pb*pb)*2.*wfr(x,v));}}else{vec3 p=x-v*dot(x,v);d=normalize(v-p/b*(2./b+2.945/(b*b))*wfr(x,v));}}
       if(T>.01)col+=T*(side>.5?beyond(d)*.0+cosmos(F*d.zxy,0.)*vec3(1.1,.96,.9):cosmos(F*d,0.)*wcol)+wadd;if(!(dot(abs(col),vec3(1.))<1e6))col=vec3(0.);gl_FragColor=vec4(col,1.);}` });
    const m = new THREE.Mesh(quad, this.bg); m.frustumCulled = false; m.renderOrder = -1e6; scene.add(m);
    const sm = new THREE.ShaderMaterial({ transparent: true, depthTest: false, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false, uniforms: { iP: this.bg.uniforms.iP, iV: this.bg.uniforms.iV, s: { value: new THREE.Vector3() }, a: { value: .0047 }, k: { value: 1 } }, vertexShader: VERT, fragmentShader: `varying vec3 rd;uniform vec3 s;uniform float a,k;void main(){vec3 d=normalize(rd);float m=length(cross(d,s));if(dot(d,s)<0.)discard;float e=smoothstep(a*1.06,a*.94,m);float l=sqrt(max(0.,1.-m*m/(a*a)));float g=.0009/(m*m*22.+.004)*.35+exp(-m*42.)*.22;gl_FragColor=vec4(vec3(1.,.95,.86)*(e*(.45+.55*l)*160.+g*k),1.);}` }); this.sun = new THREE.Mesh(quad, sm); this.sun.frustumCulled = false; this.sun.renderOrder = -1e5; scene.add(this.sun);
    { const U = this.bg.uniforms; this.prime = new Prime(U.iP, U.iV, U.px, VERT, HASH, ''); scene.add(this.prime.mesh); }
    for (const id of ['astA', 'astB']) { const w = DWARF[id], m = new THREE.Mesh(quad, new THREE.ShaderMaterial({ transparent: true, depthTest: false, depthWrite: false, toneMapped: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, uniforms: { iP: this.bg.uniforms.iP, iV: this.bg.uniforms.iV, px: this.bg.uniforms.px, s: { value: new THREE.Vector3() }, a: { value: .01 }, k: { value: 1 }, fl: { value: 0 }, tm: { value: 0 }, sd: { value: id === 'astA' ? 0 : 31.7 }, hot: { value: new THREE.Vector3(...w.hot) }, rim: { value: new THREE.Vector3(...w.rim) } }, vertexShader: VERT, fragmentShader: `precision highp float;varying vec3 rd;uniform vec3 s,hot,rim;uniform float a,k,fl,tm,sd,px;${HASH}
      void main(){vec3 d=normalize(rd);if(dot(d,s)<0.)discard;vec3 q=d-s*dot(d,s);float m=length(q),r=m/a;vec3 u=normalize(cross(vec3(.13,1.,.21),s)),w=cross(s,u);vec2 p=vec2(dot(q,u),dot(q,w))/a;vec3 c=vec3(0.);float al=0.,aa=max(px/a,.004),dim=smoothstep(14.,70.,a/px),big=smoothstep(60.,220.,a/px),br=mix(mix(26.,1.15,dim),.40,big);
       if(r<1.+aa*2.){float z=sqrt(max(0.,1.-r*r)),sp=tm*.000019;vec3 n=vec3(p,z),g=vec3(n.x*cos(sp)+n.z*sin(sp),n.y,n.z*cos(sp)-n.x*sin(sp))+sd;float gr=smoothstep(.30,.04,px/a*1.5);
        /* convection cells, the dark net between them, and cool spots in two belts */ float c1=vn(g*22.+vec3(0.,tm*.0009,0.)),c2=vn(g*51.+c1*2.+vec3(tm*.0016,0.,0.));float cell=mix(1.,.72+.62*(c1*.6+c2*.4),gr);vec3 gw=g+(vec3(vn(g*9.),vn(g*9.+7.),vn(g*9.+13.))-.5)*.10*gr;float b=vn(gw*2.3)*.6+vn(gw*5.1)*.4,bs=(b+(vn(gw*17.)-.5)*.10*gr+(vn(gw*43.)-.5)*.05*gr)*(.65+.5*exp(-pow((abs(n.y)-.42)/.22,2.))),pen=smoothstep(.585,.625,bs),um=smoothstep(.645,.685,bs),spot=max(pen*.42,um);cell*=1.-.86*spot*smoothstep(.5,.1,px/a*3.)*(1.-.35*pen*(1.-um)*c2*gr);float fac=smoothstep(.50,.62,b)*(1.-pen)*(1.-z)*(.5+1.3*smoothstep(.48,.62,vn(gw*31.))*gr);
        float l=mix(.28+.72*pow(z,.62),.14+.86*pow(z,.75),big);c=mix(rim,hot,pow(z,mix(.7,1.5,big)))*l*cell*(1.+fac)*br;c*=mix(vec3(1.),vec3(1.,.56,.26)*mix(1.,.8,c1),big);c=mix(c,rim*br*l*.16*(.6+.8*c2),um*big*.75);al=smoothstep(1.+aa,1.-aa,r);
        /* the bright ribbon of a flare */ vec2 fp=p-vec2(.52,.30);float fa=dot(fp,vec2(-.6,.8)),fb=dot(fp,vec2(.8,.6))+(vn(vec3(fa*9.,sd,2.))-.5)*.16+(vn(vec3(fa*34.,sd,5.))-.5)*.05*gr,kn=.35+1.3*vn(vec3(fa*52.,fb*20.,tm*.004));float rb=(exp(-pow((fb-.022)/.009,2.))+.8*exp(-pow((fb+.024)/.011,2.))+.22*exp(-pow(fb/.05,2.)))*kn*exp(-fa*fa*22.);c+=vec3(1.,.86,.78)*rb*fl*mix(130.,mix(9.,2.6,big),dim);c*=al;}
       if(r>.96&&r<2.2){float an=atan(p.y,p.x),h=r-1.;/* loops of plasma standing on the edge */ float n1=0.,n2=0.,am=.5,f=3.2;for(int i=0;i<3;i++){n1+=am*vn(vec3(cos(an)*f+sd,sin(an)*f,tm*.00022+float(i)*5.));f*=2.1;am*=.5;}
        vec3 lp=vec3(cos(an)*11.+sd,sin(an)*11.,h*30.-tm*.0007);am=.5;for(int i=0;i<4;i++){vec4 v=vd(lp);n2+=am*v.x;lp=lp*2.07+cross(v.yzw,vec3(cos(an),sin(an),.3))*.35;am*=.5;}
        float hi=.012+.15*pow(smoothstep(.46,.72,n1),2.)+.26*fl*exp(-pow((an-.52)/.13,2.));float pr=smoothstep(hi,hi*.15,h)*smoothstep(.40,.62,n2)*smoothstep(-.02,.004,h);c+=rim*vec3(1.,1.5,1.9)*pr*mix(mix(7.,1.5,dim),.42,big);c+=mix(rim,vec3(1.,.72,.62),.35)*exp(-h*7.5)*(.55+.5*n1)*mix(mix(.42,.16,dim),.050,big)*(1.+fl);}
       float mm=max(m-a,0.);c+=mix(hot,rim*vec3(1.,1.3,1.4),big)*k*mix(mix(1.,.10,dim),.045,big)*(exp(-mm*46.)*.16+.00055/(mm*mm*26.+.0032)*.30)*(1.+fl*.5);gl_FragColor=vec4(c,al);}` })); m.frustumCulled = false; m.visible = false; m.renderOrder = -1e5; this.dwarfs.push(m); scene.add(m); }
  }
  /** waits (not for ever) until a globe has its map, so that nobody arrives in front of a blank one */ async painted(id: string) { const b = body(id); if (!b?.map || b.kind === 'star' || b.kind === 'ark' || b.kind === 'hole' || b.kind === 'gate') return; const g = this.globe(id); await onShelf(`tex/planets/${b.map}.webp`, true, 9000); if (g.u.map.value.image) g.u.got.value = 1; }
  globe(id: string) { let g = this.globes.get(id); if (!g) { g = new Globe(body(id), this); this.globes.set(id, g); this.scene.add(g.mesh); } return g; }
  /** cam: camera position in km (system inertial). frame: rotation inertial -> render frame */
  update(t: number, sys: Sys, camKm: THREE.Vector3, frame: THREE.Quaternion, c: THREE.PerspectiveCamera, h: number, fovDeg: number, focus: Body | null, dt = .016) { this.dt = dt;
    this.t = t; this.sysWas = this.sys; this.sys = sys; this.cam.copy(camKm); this.fq.copy(frame); this.fqi.copy(frame).invert(); this.near = focus; const u = this.bg.uniforms; c.updateMatrixWorld(); u.iP.value.copy(c.projectionMatrixInverse); u.iV.value.setFromMatrix4(c.matrixWorld); u.F.value.setFromMatrix4(new THREE.Matrix4().makeRotationFromQuaternion(this.fqi)); u.px.value = 2 * Math.tan(fovDeg * Math.PI / 360) / h; this.spinBH += dt * 1.6; u.tm.value = this.spinBH; u.NS.value = ({ performance: 56, medium: 80, high: 104, ultra: 130, cinematic: 160 })[settings.quality]; u.side.value = sys === 'thresher' ? 1 : 0; void profile;
    this.sunK = sunAt(sys, camKm, this.sunDir, t); { const W = this.warp; u.wk.value = W.k; u.wn.value = W.n; u.wt.value = W.t; u.wo.value.copy(W.o); const iq = W.q.clone().invert(); u.wq.value.set(iq.x, iq.y, iq.z, iq.w); } { const h = TO_ASTERION; if (sys === 'asterion') { u.lone.value.set(-h.x, -h.y, -h.z, 1.5); u.loneC.value.set(1, .93, .78); } else if (sys === 'helion') { /* from out here the Sun is a star like any other, and a faint one */ const o = headTo('helion', 'sol'); u.lone.value.set(o.x, o.y, o.z, .12); u.loneC.value.set(1, .93, .78); } else { u.lone.value.set(h.x, h.y, h.z, sys === 'thresher' ? 0 : .22); u.loneC.value.set(1, .52, .34); } } this.sunDir.applyQuaternion(frame); const v = new THREE.Vector3(); if (sys === 'thresher') { const r = camKm.length() / 2.95e8, D = 4.5 + r * 1.6; v.copy(camKm).negate().normalize().applyQuaternion(frame).multiplyScalar(D); u.bh.value.set(v.x, v.y, v.z, 1); u.bhN.value.set(.18, .95, .25).normalize().applyQuaternion(frame); } else u.bh.value.w = 0;
    const s = (this.sun.material as THREE.ShaderMaterial).uniforms; this.sun.visible = sys === 'sol'; this.seen = []; if (sys === 'asterion') { dwarfs(t, camKm).forEach((w, i) => { const m = this.dwarfs[i], q = (m.material as THREE.ShaderMaterial).uniforms; w.dir.applyQuaternion(frame); this.seen.push(w); m.visible = !this.hidden.has('suns'); m.renderOrder = -1e5 - Math.log(w.d); q.s.value.copy(w.dir); q.a.value = w.ang; q.k.value = 1; q.fl.value = flare(t, i) * (settings.flash === false ? .35 : 1); q.tm.value = t % 4e6; }); } else for (const m of this.dwarfs) m.visible = false; s.s.value.copy(this.sunDir); s.a.value = 695700 / camKm.length(); s.k.value = 1;
    this.prime.mesh.visible = sys === 'helion' && !this.hidden.has('suns'); if (sys === 'helion') this.prime.update(camKm, frame, t);
    const gate = body(sys === 'thresher' ? 'gate2' : 'furrow'); if (sys === 'asterion' || sys === 'helion' || sys === 'void') u.wh.value.w = 0; else if (this.wh.on) { u.wh.value.w = 1; u.whL.value = this.wh.l; u.whA.value = this.wh.a; } else { const p = posOf(gate, t, v).sub(camKm), d = p.length(); if (d < 5000) { p.normalize().applyQuaternion(frame); u.wh.value.set(p.x, p.y, p.z, 1); u.whL.value = Math.sqrt(Math.max(0, d * d - gate.R * gate.R)); u.whA.value = gate.R; } else u.wh.value.w = 0; }
    for (const b of /asterion|helion/.test(sys + this.sysWas) ? ALL : BODIES) { if (b.kind === 'star' || b.kind === 'ark' || b.kind === 'hole' || b.kind === 'gate') continue; const old = this.globes.get(b.id); if (b.sys !== sys || this.hidden.has(b.id) || this.wh.on) { if (old) old.mesh.visible = false; continue; } const p = posOf(b, t, v).sub(camKm), d = p.length(); const ang = b.R / d; if (ang < 2.2e-5 && b.parent) { if (old) old.mesh.visible = false; continue; } this.globe(b.id).update(p, d, frame, c, h, fovDeg); }
  }
}
/** what each surface is made of when seen from low orbit: CRT crater density, CRK ice fractures, PAT volcanic paterae, RDG eroded ridges, TURB cloud turbulence */
const LOOK: Record<string, any> = { vespera: { TURB: '.85', DEEP: 'vec3(1.30,1.55,1.50)', RIM: 'vec3(.92,.17,.36)' }, serenara: { TURB: '.22', DECK: 1, DEEP: 'vec3(1.75,1.30,1.12)', RIM: 'vec3(.95,.12,.52)' }, mercury: { CRT: '.62', CRS: '1.' }, moon: { CRT: '.55', CRS: '1.', MARE: 1 }, mars: { CRT: '.30', CRS: '.62', RDG: '.30' }, io: { PAT: 1, RDG: '.12' }, europa: { CRK: 'vec3(.56,.36,.25)', CRT: '.03', CRS: '.4' }, enceladus: { CRK: 'vec3(.50,.72,.80)', CRT: '.24', CRS: '.45' }, triton: { CRT: '.92', CRS: '.24', RDG: '.10' }, rime: { CRK: 'vec3(.30,.58,.68)', CRT: '.05', CRS: '.4', RDG: '.22' }, loam: { CRT: '.10', CRS: '.45', RDG: '.24' }, jupiter: { TURB: '1.' }, saturn: { TURB: '.34' }, uranus: { TURB: '.12' }, neptune: { TURB: '.55', WISP: 1 }, lyravia: { TURB: '.30', RINGL: 1, DECK: 1 }, cindervale: { RDG: '.045', VEIL: 'vec3(.62,.74,.96)', SMOKE: 1 }, verdantis: { RDG: '.045', HIDE: 1, VEIL: 'vec3(.62,.66,.44)', SEAB: 1 }, nivalith: { CRK: 'vec3(.26,.30,.60)', CRKF: '420.', CRKM: 'smoothstep(.42,.22,A.g)', CRT: '.03', CRS: '.20', RDG: '.030', VEIL: 'vec3(.80,.83,.94)', AUR: 1 }, halm: { CRT: '.6', CRS: '1.' }, spelt: { CRT: '.6', CRS: '1.' } };
/** air as it shows from far away: how much higher and thinner than the plain figures */ const AIRS: Record<string, [number, number]> = { verdantis: [2.4, .55], cindervale: [3.7, .26] };
/** mean colour of every painted map, linear light: what a globe looks like before its map has come */
const MEAN: Record<string, [number, number, number]> = { vespera: [.36, .06, .07], serenara: [.24, .60, .76], cindervale: [.05, .07, .12], earth: [.06, .06, .06], enceladus: [.80, .85, .87], europa: [.62, .53, .44], io: [.60, .46, .17], jupiter: [.53, .39, .25], loam: [.36, .30, .17], lyravia: [.29, .37, .39], mars: [.39, .16, .07], mercury: [.21, .18, .15], moon: [.35, .33, .30], neptune: [.04, .14, .51], nivalith: [.25, .30, .45], rime: [.36, .50, .52], saturn: [.64, .53, .30], tarn: [.01, .04, .04], titan: [.70, .32, .05], triton: [.63, .52, .46], uranus: [.40, .68, .71], venus: [.73, .56, .30], verdantis: [.09, .24, .26] };
export class Globe {
  mesh: THREE.Mesh; u: any; alt = 0; fade = 1;
  constructor(public b: Body, public co: Cosmos) {
    const a = b.atmo, bg = co.bg.uniforms; const T = tex(`tex/planets/${b.map}.webp`, true); T.wrapT = THREE.ClampToEdgeWrapping; T.anisotropy = 4; const er = b.id === 'earth'; this.u = { iP: bg.iP, iV: bg.iV, C: { value: new THREE.Vector3() }, c2: { value: 1 }, nr: { value: 0 }, M: { value: new THREE.Matrix3() }, map: { value: T }, cl: { value: er || b.id === 'tarn' || b.id === 'loam' ? tex('tex/planets/earth_c.webp') : T }, hm: { value: er ? tex('tex/planets/earth_h.webp') : T }, tx: { value: (er ? 652 : 326) * (texLo() ? .5 : 1) }, S: { value: new THREE.Vector3() }, I: { value: 1 }, px: bg.px, AC: { value: new THREE.Vector4(...(a?.col || [0, 0, 0]), (a?.dens || 0) * (AIRS[b.id]?.[1] ?? 1)) }, AH: { value: (a?.h || 1) / b.R * (AIRS[b.id]?.[0] ?? 1) }, rg: { value: new THREE.Vector2(...(b.ring || [0, 0])) }, tm: { value: 0 }, vis: { value: 1 }, /** the painted map is there (0..1): until then the globe wears its mean colour */ got: { value: 0 }, base: { value: new THREE.Vector3(...(MEAN[b.map!] || [.3, .3, .3])) } };
    const m = new THREE.ShaderMaterial({ transparent: true, depthTest: false, depthWrite: false, toneMapped: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, uniforms: this.u, defines: { KIND: b.kind === 'gas' || /^(lyravia|vespera|serenara)$/.test(b.id) ? 1 : 0, ...(er ? { EARTH: 1 } : {}), ...(er || b.id === 'tarn' || b.id === 'loam' ? { CLD: 1 } : {}), ...(LOOK[b.id] || {}), CN: settings.quality === 'performance' ? 3 : settings.quality === 'medium' ? 5 : 7, ...(b.id === 'tarn' || b.id === 'titan' ? { SEA: 1 } : {}), ...(b.ring ? { RING: 1 } : {}), ...(a ? { ATM: 1 } : {}), OCT: settings.quality === 'performance' ? 4 : 7 }, vertexShader: VERT, fragmentShader: `precision highp float;varying vec3 rd;uniform vec3 C,S;uniform float c2,nr,I,px,AH,tm,vis,tx,got;uniform vec3 base;uniform mat3 M;uniform sampler2D map,cl,hm;uniform vec4 AC;uniform vec2 rg;${HASH}
      ${GLIT}
      vec4 smp(sampler2D t,vec3 q,float fp){vec2 uv=vec2(atan(-q.z,q.x)/6.2831853+.5,.5-asin(clamp(q.y,-1.,1.))/3.14159265);return textureLod(t,uv,max(0.,log2(fp*tx)));}
      #ifdef CLD
      float smpC(vec3 q,float fp){vec2 uv=vec2(atan(-q.z,q.x)/6.2831853+.5,.5-asin(clamp(q.y,-1.,1.))/3.14159265);return textureLod(cl,uv,max(0.,log2(fp*652.))).r;}
      float cloudD(vec3 q,float fp,out vec3 g,int oct){float c0=smpC(q,max(fp,.0004));g=vec3(0.);float f=95.,am=.5,s=0.;vec3 p=q;for(int i=0;i<6;i++){if(i>=oct)break;float fd=smoothstep(.7,.15,fp*f);if(fd<=0.)break;vec4 v=vd(p*f+float(i)*5.1);s+=(v.x-.5)*am*fd;g+=v.yzw*f*am*fd;p+=v.yzw*.0016*am;f*=2.7;am*=.60;}
       float x=c0*1.05+s*(.30+1.15*c0*(1.-c0)*2.4)*smoothstep(.0,.10,c0+.03);float d=smoothstep(.10,.78,x);g*=(.30+1.15*c0*(1.-c0)*2.4)*step(.001,d)*(1.-.55*d);return d;}
      #endif
      #ifdef CRT
      /* one scale of impact craters: albedo in x, slope in yzw */
      vec4 crater(vec3 p,float dens){vec3 i=floor(p-.5);vec4 o=vec4(0.);for(int k=0;k<8;k++){vec3 c=i+vec3(float(k&1),float((k>>1)&1),float(k>>2));vec3 h=h33(c+.37);if(h.x>dens)continue;float r=.13+.33*h.z*h.z;vec3 d=p-(c+.5+(h33(c+9.1)-.5)*.5);float l=length(d)/r;if(l>2.6)continue;float age=.30+.70*h.y;float sl;if(l<1.){float fl=smoothstep(.18,.55,l);sl=2.6*l*fl;o.x+=(-.30+.5*smoothstep(.75,1.,l))*age;o.x+=.35*exp(-l*l*90.)*step(.32,h.z);}else{sl=-1.0*exp(-(l-1.)*3.4);o.x+=.55*exp(-(l-1.)*2.4)*age*step(.55,h.y)*smoothstep(2.6,1.6,l);}o.yzw+=d/(l*r+1e-4)*sl*.33*age;}return o;}
      #endif
      #ifdef PAT
      vec3 pater(vec3 p){vec3 i=floor(p-.5),o=vec3(0.);for(int k=0;k<8;k++){vec3 c=i+vec3(float(k&1),float((k>>1)&1),float(k>>2));vec3 h=h33(c+3.3);if(h.x>.55)continue;float r=.10+.16*h.y;vec3 d=p-(c+.5+(h-.5)*.4);float l=length(d)/r+(vn(p*9.)-.5)*.7;o.x=max(o.x,smoothstep(.62,.45,l)*(.6+.4*h.z));o.y=max(o.y,smoothstep(3.0,1.0,l)*step(.45,h.z));o.z=max(o.z,exp(-(l-2.1)*(l-2.1)*3.)*step(h.z,.45));}return o;}
      #endif
      #ifdef EARTH
      vec3 earthS(vec3 q,float fp){return smp(hm,q,fp).rgb;}
      /* night lights: the 10 km satellite map only says how much light there is; towns, streets and lone farms are points down to a few hundred metres, strung along highways */
      vec3 city(vec3 q,float L,float fp){L=max(0.,L-.012);float cl=vn(q*210.)*.5+vn(q*560.)*.3+vn(q*1500.)*.2;float D=L*(.12+1.9*smoothstep(.30,.74,cl+L*.26));float hw=smoothstep(.030,.0,abs(vn(q*300.+7.)-.5))*smoothstep(.004,.05,L);D+=hw*.16*(1.-L);vec3 o=vec3(1.,.60,.27)*(L*.006+D*D*.05);float f=1300.;for(int k=0;k<4;k++){float fd=smoothstep(1.15,.40,fp*f);vec3 x=q*f+float(k)*5.3,i=floor(x);float r=h13(i+.5),r2=h13(i+17.31);vec3 c=i+.5+(vec3(r2,fract(r2*7.31),fract(r2*41.7))-.5)*.40;vec3 e=x-c;float pt=exp(-dot(e,e)*mix(30.,12.,smoothstep(.2,1.,fp*f)));float on=step(1.-clamp(D*(k==0?.7:1.6),0.,.95),r);vec3 tint=mix(vec3(1.,.58,.24),vec3(.92,.94,1.),step(.82,fract(r2*13.7)));o+=mix(vec3(1.,.62,.29)*D*.10,tint*on*pt*(.25+2.4*r2*r2)*(.6+D*1.5),fd);f*=2.05;}return o*.62;}
      /* sharpen the 10 km coast mask with fractal detail, down to the pixel */
      float landM(float m,float s,float fp){float w=clamp(fp*170.,.02,.42);return smoothstep(.5-w,.5+w,m+s*.55*(1.-abs(m*2.-1.))+0.);}
      vec3 earthA(vec3 q,vec3 A,vec3 hs,float s,float land,float fp){float veg=clamp((A.g-max(A.r,A.b)*.80)*9.,0.,1.);vec3 L=A*(1.+s*mix(.9,.55,hs.x));float n=vn(q*140.)*.6+vn(q*620.)*.4;L*=mix(vec3(1.),mix(vec3(.80,.90,.78),vec3(1.16,1.08,.94),n),.75);
       float ff=smoothstep(.42,.08,fp*5200.);if(ff>0.&&land>.01){float lat=asin(clamp(q.y,-1.,1.)),cl_=max(cos(floor(lat*160.)/160.),.2);vec2 u=vec2(atan(-q.z,q.x)*cl_,lat)*3980.;vec2 c=floor(u),f=u-c;float big=h13(vec3(floor(c/4.),3.)),h1=h13(vec3(c,1.)),h2=h13(vec3(c,2.));vec2 k=h1<.4?vec2(floor(f.x*2.),0.):h1<.7?vec2(0.,floor(f.y*2.)):floor(f*2.);float t=h13(vec3(c*2.+k,5.));float pv=length(f-.5);float pivot=step(h2,.28)*(1.-smoothstep(.44,.47,pv));vec3 fc=mix(vec3(.74,.70,.62),vec3(1.22,1.16,.98),t);fc=mix(fc,vec3(.62,.86,.52),step(.72,fract(t*7.3))*.8);fc=mix(fc,mix(vec3(.55,.80,.45),vec3(1.3,1.2,1.0),fract(h2*37.)),pivot);float road=1.-smoothstep(.0,.03+fp*2000.,min(min(f.x,1.-f.x),min(f.y,1.-f.y)));fc*=1.+.12*road;float flat_=(1.-smoothstep(.30,.42,hs.x))*smoothstep(.015,.05,A.g)*(1.-smoothstep(.22,.40,A.r))*smoothstep(.22,.62,big*.6+n*.6);L*=mix(vec3(1.),fc,ff*flat_*.62);}
       vec3 W=mix(vec3(.0040,.0125,.033),A,smoothstep(.02,.10,A.g)*.8);W=mix(W,vec3(.012,.060,.066),smoothstep(.05,.45,hs.z)*.5);W=A.r>.35?A:W;return mix(W*(1.+s*.12),L,land);}
      #endif
      
      #ifdef RINGL
      /* a handful of threads, each no wider than it has to be: rose, violet, a breath of green */
      vec4 thr(float x,float c,float w,float fw,vec3 k,float a){float W=max(w,fw*.7);float e=exp(-(x-c)*(x-c)/(W*W))*a*min(1.,w/W*1.25);return vec4(k*e,e);}
      #endif
      float rfw=0.;vec4 ring(vec3 p){float r=length(p);float x=(r-rg.x)/(rg.y-rg.x);if(x<0.||x>1.)return vec4(0.);
      #ifdef RINGL
      {float fw=rfw/(rg.y-rg.x);vec4 s=vec4(0.);s+=thr(x,.955,.014,fw,vec3(1.,.52,.56),.85);s+=thr(x,.90,.008,fw,vec3(.86,.40,.52),.5);s+=thr(x,.80,.007,fw,vec3(.55,.62,.42),.35);s+=thr(x,.71,.011,fw,vec3(.66,.46,.92),.62);s+=thr(x,.655,.006,fw,vec3(.86,.62,.95),.5);s+=thr(x,.52,.006,fw,vec3(.72,.50,.44),.35);s+=thr(x,.40,.010,fw,vec3(.62,.44,.88),.45);s+=thr(x,.27,.005,fw,vec3(.88,.55,.70),.35);s+=thr(x,.10,.009,fw,vec3(.95,.60,.66),.40);s+=vec4(.7,.5,.72,1.)*.035*smoothstep(0.,.1,x)*smoothstep(1.,.9,x);return vec4(s.rgb/max(s.a,1e-4)*1.25,min(s.a,.95)*clamp(.45/fw,0.,1.));}
      #endif
if(rg.y-rg.x<.2)return vec4(vec3(.5,.55,.58),.25*smoothstep(0.,.3,x)*smoothstep(1.,.7,x));float n=vn(vec3(x*90.,3.,1.))*.5+vn(vec3(x*310.,7.,1.))*.35+vn(vec3(x*900.,9.,1.))*.15;float d=mix(.16,.22,smoothstep(0.,.14,x));d=mix(d,.95,smoothstep(.27,.31,x));d*=1.-.93*smoothstep(.665,.675,x)*smoothstep(.735,.725,x);d=mix(d,d*.62,smoothstep(.73,.74,x));d*=1.-.9*smoothstep(.925,.928,x)*smoothstep(.936,.933,x);d*=smoothstep(1.,.985,x);return vec4(mix(vec3(.62,.54,.42),vec3(.93,.84,.68),n),d*(.55+.6*n));}
      #ifdef DECK
      float deck(vec3 w,vec3 q,float fp,int n,out vec3 dg){dg=vec3(0.);float hg=0.,ff=46.,fa=.46;for(int i=0;i<9;i++){if(i>=n)break;if(i==3)fa*=2.3;float fd=smoothstep(.60,.14,fp*ff*1.5);if(fd<=0.)break;bool roll=i<3;vec3 st=roll?vec3(ff,ff*1.9,ff):vec3(ff*1.1);vec4 v=vd(w*st+float(i)*5.9);float e=v.x*2.-1.,r=sqrt(e*e+.012);float m=roll?-1.:smoothstep(-.35,.30,hg)*.95+.12;hg+=(roll?.40-r:(r-.36)*m)*fa*fd;dg+=e/r*2.*v.yzw*(roll?vec3(-1.,-1.9,-1.):vec3(1.1)*m)*fa*fd;w+=cross(q,v.yzw)*(roll?.17:.05)/ff;ff*=2.05;fa*=roll?.72:.66;}return hg;}
      #endif
      vec2 ss2(vec3 p,vec3 d,float r){float b=dot(p,d),h=b*b-dot(p,p)+r*r;return h<0.?vec2(1e9,-1e9):vec2(-b-sqrt(h),-b+sqrt(h));}
      void main(){vec3 d=normalize(rd);float b=dot(d,C);vec3 per=C-d*b;float disc=nr>.5?b*b-c2:1.-dot(per,per);float L=length(C);float t=1e9;vec3 col=vec3(0.);float al=0.;float hit=0.;float aa=L*px;
       if(disc>-aa*2.&&b>0.){float cov=nr>.5&&c2<.5?step(0.,disc):smoothstep(-aa,aa,disc);float sq=sqrt(max(disc,0.));t=b-sq;if(cov>0.&&t>0.){hit=1.;vec3 n=normalize(d*t-C);vec3 q=M*n;float ndv=max(dot(-d,n),.04);float fp=t*px/ndv;vec3 A=mix(base,smp(map,q,fp).rgb,got);float ndl=dot(n,S);
         #if KIND==0
         float f=22.,am=.5,s=0.;vec3 g=vec3(0.);for(int i=0;i<OCT;i++){float fd=smoothstep(.6,.12,fp*f);if(fd<=0.)break;vec4 v=vd(q*f+float(i)*3.7);s+=(v.x-.5)*am*fd;g+=v.yzw*.16*am*fd;f*=3.1;am*=.72;}
         #ifdef EARTH
         vec3 hs=earthS(q,fp);float landK=landM(hs.z,s,fp);g*=landK*(.25+2.2*hs.x);{float e=max(.0016,fp*1.5);vec3 ea=normalize(vec3(-q.z,0.,q.x)+1e-5),no=cross(q,ea);float hx=earthS(normalize(q+ea*e),fp).x,hy=earthS(normalize(q+no*e),fp).x;float h0=hs.x*hs.x;g+=(ea*(hx*hx-h0)+no*(hy*hy-h0))/e*.0085*landK;}A=earthA(q,A,hs,s,landK,fp);
         #else
         A*=1.+s*.85;
         #endif
        
         #ifdef HIDE
         /* what the map is too coarse for: coasts frayed by the currents, the folded hide of the land with its worn golden crests, shallows, and threads of plankton out at sea */
         {float nk=smoothstep(.0040,.0011,fp);if(nk>0.){vec3 w=q;float f=52.,am=.0052;for(int i=0;i<OCT-1;i++){float fd=smoothstep(.55,.14,fp*f);if(fd<=0.)break;vec4 v=vd(w*f+float(i)*5.3);w+=cross(q,v.yzw)*am*fd;f*=2.35;am*=.45;}w=normalize(w);
          vec3 B=smp(map,w,fp).rgb;float fr=0.;f=130.;am=.5;for(int i=0;i<OCT-1;i++){float fd=smoothstep(.55,.14,fp*f);if(fd<=0.)break;fr+=(vn(w*f+float(i)*3.1)-.5)*am*fd;f*=2.4;am*=.62;}
          float m=B.b-B.r+fr*.13,wd=clamp(fp*26.,.010,.06),ld=smoothstep(.085+wd,.085-wd,m);
          float h=0.;vec3 hg=vec3(0.);f=88.;am=.55;vec3 p=w*vec3(1.,1.55,1.);for(int i=0;i<OCT;i++){float fd=smoothstep(.50,.13,fp*f*1.3);if(fd<=0.)break;vec4 v=vd(p*f+float(i)*9.7);float e=v.x*2.-1.,r=1.-abs(e);h+=(r*r-.42)*am*fd;hg+=-e/sqrt(e*e+.03)*v.yzw*am*fd;p+=v.yzw*.30/f;f*=2.15;am*=.80;}
          float gr=0.;f=190.;am=.42;for(int i=0;i<OCT-1;i++){float fd=smoothstep(.52,.13,fp*f*1.6);if(fd<=0.)break;vec4 v=vd(mix(q,w,.45)*vec3(f,f*1.6,f)+float(i)*4.9);float e=v.x*2.-1.,r=abs(e);gr+=(r-.30)*am*fd;hg+=e/sqrt(e*e+.02)*v.yzw*vec3(1.,1.6,1.)*am*fd*1.15;f*=2.05;am*=.90;}h+=gr*.75;
          vec3 L=B*mix(vec3(.50,.66,.50),vec3(1.30,1.20,.84),smoothstep(-.34,.52,h));L=mix(L,vec3(.022,.052,.040),smoothstep(-.12,-.72,h)*.58);L*=1.+fr*.55;
          float sh=smoothstep(.19,.09,m);vec3 W=B*mix(vec3(.62,.80,.94),vec3(.86,1.12,1.02),sh);float th=abs(vn(w*210.+fr*2.6)-.5);W+=vec3(.05,.13,.09)*smoothstep(.055,.0,th)*smoothstep(.45,.70,vn(w*46.+4.))*smoothstep(.45,.12,fp*210.);W*=1.+fr*.32;
          A=mix(A,mix(W,L,ld),nk);g=mix(g,g*.35+hg*.46*ld,nk);}}
         #endif
         #ifdef SMOKE
         /* fine ice and smoke, combed out by the wind that always blows from the hot side: rolls and streamers with lit crests, and holes through which the rust and the rivers of black glass show */
         {float nk=smoothstep(.0044,.0010,fp);if(nk>0.){vec3 w=q;float f=9.,am=.030;for(int i=0;i<OCT-1;i++){float fd=smoothstep(.55,.14,fp*f);if(fd<=0.)break;vec4 v=vd(w*vec3(f,f*1.5,f)+float(i)*5.3);w+=cross(q,v.yzw)*am*fd;f*=2.4;am*=.40;}
          float h=0.;vec3 hg=vec3(0.);f=24.;am=.5;vec3 p=w*vec3(1.,2.3,1.);for(int i=0;i<OCT+1;i++){float fd=smoothstep(.50,.13,fp*f*2.);if(fd<=0.)break;vec4 v=vd(p*f+float(i)*9.7);h+=(v.x-.5)*am*fd;hg+=v.yzw*vec3(1.,2.3,1.)*am*fd;p+=v.yzw*.16/f;f*=2.3;am*=.66;}
          float hole=smoothstep(-.06,-.46,h)*smoothstep(.0011,.00012,fp);vec3 A2=A*(1.+h*1.5)+vec3(.20,.25,.34)*smoothstep(.02,.44,h)*.42;
          float gl=abs(vn(q*vec3(300.,360.,300.)+vn(q*900.)*.8)-.5),gr=vn(q*1300.)*.5+vn(q*4100.)*.5;vec3 G=mix(vec3(.080,.034,.024),vec3(.034,.022,.024),gr);G=mix(G,vec3(.012,.013,.018),smoothstep(.075,.045,gl));
          A=mix(A,mix(A2,G+A*.10,hole*.86),nk);g+=hg*.17*nk*(1.-hole);}}
         #endif
         #ifdef RDG
         {float rf=26.,ra=RDG;vec3 rp=q;for(int i=0;i<5;i++){float fd=smoothstep(.5,.12,fp*rf);if(fd<=0.)break;vec4 v=vd(rp*rf+float(i)*9.1);float e=v.x*2.-1.,r=1.-abs(e);g+=-e/sqrt(e*e+.05)*v.yzw*ra*fd;A*=1.+(r*r-.42)*ra*.5*fd;rp+=v.yzw*.12/rf;rf*=2.6;ra*=.86;}}
         #endif
         #ifdef CRK
         #ifndef CRKF
         #define CRKF 5.
         #define CRKM 1.
         #endif
         {float rf=CRKF,rk=CRKM*got;for(int i=0;i<6;i++){float w=max(.016+.004*float(i),fp*rf*1.4);if(fp*rf>.5)break;vec4 v=vd(q*rf+float(i)*17.3+vn(q*rf*2.7)*.22);float e=(v.x-.5)/max(length(v.yzw),.12);float l=smoothstep(w,w*.25,abs(e))*step(.35,vn(q*rf*.8+40.+float(i)));A=mix(A,CRK*(.55+.5*A.g),l*.62*rk);g+=normalize(v.yzw+1e-4)*sign(e)*l*.22*got*smoothstep(w*.2,w*.8,abs(e));rf*=2.35;rk*=.88;}}
         #endif
         #ifdef PAT
         {vec3 c=pater(q*7.);A=mix(A,A*vec3(.92,.46,.26),c.y*.75);A=mix(A,vec3(.045,.032,.028),c.x);A=mix(A,vec3(.92,.90,.78),c.z*.5);c=pater(q*17.+5.);A=mix(A,A*vec3(.95,.60,.34),c.y*.6);A=mix(A,vec3(.05,.035,.03),c.x);}
         #endif
         #ifdef CRT
         {float cf=6.5,ck=CRS;
         #ifdef MARE
         ck*=mix(.55,1.15,smoothstep(.10,.26,A.r));
         #endif
         for(int i=0;i<CN;i++){float fd=smoothstep(.55,.10,fp*cf);if(fd<=0.)break;vec4 c=crater(q*cf+float(i)*13.7,CRT);g+=c.yzw*fd*ck*.80;A*=1.+c.x*.42*fd*ck;cf*=2.45;}
         #ifdef MARE
         /* old lava plains, wrinkle ridges and the bright rays of young craters */
         {float w=vn(q*9.)*.55+vn(q*31.)*.3+vn(q*110.)*.15;A*=.80+.42*w;float r=abs(vn(q*38.+3.)-.5)*2.,r2=abs(vn(q*150.+9.)-.5)*2.;A*=1.+.16*smoothstep(.10,.0,r)*smoothstep(.5,.1,fp*38.)+.12*smoothstep(.12,.0,r2)*smoothstep(.5,.1,fp*150.);}
         #endif
         }
         #endif
         g-=dot(g,q)*q;g/=1.+length(g)*.62;vec3 bn=normalize(n-g*M*1.5);
         #else
         vec3 bn=n;{vec3 w=q;float f=11.,am=.022*TURB;float zone=.35+1.1*vn(q*vec3(1.3,9.,1.3)+3.);for(int i=0;i<5;i++){if(fp*f>.6)break;vec4 v=vd(w*vec3(f,f*1.9,f)+vec3(tm*.00002*f*.1,0.,float(i)*4.3));w+=cross(q,v.yzw)*am*zone;f*=2.15;am*=.47;}w=normalize(w);A=smp(map,w,fp).rgb;vec3 g=vec3(0.);float s=0.,a2=.5,f2=34.;for(int i=0;i<6;i++){float fd=smoothstep(.55,.12,fp*f2*2.6);if(fd<=0.)break;vec4 v=vd(w*vec3(f2,f2*2.6,f2)+float(i)*7.7);s+=(v.x-.5)*a2*fd;g+=v.yzw*vec3(1.,2.6,1.)*a2*fd;w+=cross(q,v.yzw)*.05/f2;f2*=2.3;a2*=.66;}A*=1.+s*mix(.18,.62,TURB);
         #ifdef WISP
         A=mix(A,vec3(.80,.88,1.),smoothstep(.60,.80,vn(w*vec3(9.,46.,9.)+2.)*.7+s*.5+.12)*.7);
         #endif
         #ifdef DECK
         /* from the last few hundred kilometres on the haze is a landscape: long rolls of cloud combed by the wind, heads of cloud on them, gaps that look down into the deeper colour, and the shadow of one on the other */
         {float nk=smoothstep(.075,.014,L-1.);if(nk>0.){vec3 dg,d2,Sl=M*S;Sl-=dot(Sl,q)*q;float sl=length(Sl),lo=.0035/max(ndl,.16);float hg=deck(w,q,fp,9,dg),h1=deck(w+Sl*lo,q,max(fp,.0009),5,d2),h2=deck(w+Sl*lo*2.6,q,max(fp,.0022),4,d2);
          float op=smoothstep(-.30,.26,hg);vec3 dp=A*A*vec3(.95,.50,.95);dp=mix(dp,A*vec3(.26,.56,.64),smoothstep(.40,.62,vn(w*31.+9.))*.75);vec3 tp=mix(A,vec3(dot(A,vec3(.33))),-.25)*1.16+vec3(.05,.04,.045);A=mix(A,mix(dp,tp,op),nk*.95);
          float shd=clamp(1.-max(0.,h1-hg-.02)*1.9-max(0.,h2-hg-.10)*1.1,.30,1.);A*=mix(1.,shd*(1.+hg*.30),nk);g+=dg*nk*2.3/TURB;}}
         #endif
         bn=normalize(n-(g-dot(g,q)*q)*M*.10*TURB);}
         #endif
         float nl=max(dot(bn,S),0.)*smoothstep(-.03,.05,ndl);
         #ifdef EARTH
         float sea=1.-landK;nl=mix(nl,max(ndl,0.),sea);vec3 hv=normalize(S-d);float hn=max(dot(n,hv),0.);float sw=vn(q*vec3(260.,420.,260.))*.6+vn(q*1500.)*.4;float sp=(pow(hn,300.)*.55+pow(hn,70.)*.10)*(.45+1.1*sw)*sea*smoothstep(.0,.15,ndl);
         #elif defined(SEAB)
         float sea=smoothstep(.02,.14,A.b-A.r)*smoothstep(.62,.40,A.g);A=pow(A,vec3(1.42,1.36,1.30))*vec3(.92,.92,.96);vec3 hv=normalize(S-d);float hn=max(dot(n,hv),0.);float sp=(hn>.93?(pow(hn,420.)*.34+pow(hn,95.)*.13)*glit(q,fp):0.)*sea+pow(hn,24.)*.026*sea;
         #elif defined(SEA)
         float sea=smoothstep(.16,.06,A.r);vec3 hv=normalize(S-d);float hn=max(dot(n,hv),0.);float sp=(hn>.93?(pow(hn,380.)*.42+pow(hn,85.)*.16)*glit(q,fp):0.)*sea+pow(hn,30.)*.03*sea;
         #else
         float sp=0.;
         #endif
         float sh=1.;
         #ifdef RING
         {vec3 N=transpose(M)*vec3(0.,1.,0.);float dn=dot(S,N);dn=abs(dn)<1e-3?1e-3:dn;float tt=-dot(n,N)/dn;rfw=px*t*2./max(abs(dn),.05);if(tt>0.)sh=1.-ring(n+S*tt).a*.85;}
         #endif
         #ifdef DEEP
         A=pow(max(A,0.),DEEP)*.62;
         #endif
         vec3 sunT=vec3(1.);
         #ifdef ATM
         {float ms=max(ndl,0.);sunT=exp(-AC.rgb*AC.w*.075*(1./(ms+.10*exp(-ms*8.)+.03)-.9));}
         #endif
         #ifdef VEIL
         /* thin cloud that the map only hints at, drawn out by wind */
         {float vf=26.,va=.5,vs=0.;vec3 vp=q*vec3(1.,1.7,1.);vec3 vg=vec3(0.);for(int i=0;i<5;i++){float fd=smoothstep(.6,.12,fp*vf);if(fd<=0.)break;vec4 v=vd(vp*vf+float(i)*6.1);vs+=(v.x-.5)*va*fd;vp+=cross(q,v.yzw)*.34/vf;vf*=2.3;va*=.62;}float lm=dot(A,vec3(.33));A=mix(A,VEIL*(.75+vs),clamp(smoothstep(.16,.46,lm)*(vs*1.6+.10),0.,.8));}
         #endif
         col=(A*nl+sp)*I*sh*sunT+A*I*.0012;
         #ifdef CLD
         {float a0=tm*.0000009;mat2 rt=mat2(cos(a0),sin(a0),-sin(a0),cos(a0));vec3 qc=q;qc.xz=rt*q.xz;vec3 Sb=M*S;Sb.xz=rt*Sb.xz;vec3 cg;
          #ifndef EARTH
          qc=qc.yzx*vec3(1.,-1.,1.);Sb=Sb.yzx*vec3(1.,-1.,1.);
          #endif
          float c=cloudD(qc,fp,cg,6);vec3 qs=normalize(qc+(Sb-qc*dot(Sb,qc))/max(ndl,.18)*.0011);vec3 dg;float cs=cloudD(qs,max(fp,.0012),dg,2);col*=1.-.62*cs*smoothstep(.0,.2,ndl);
          vec3 cn=normalize(qc-(cg-dot(cg,qc)*qc)*.0030);float cl_=clamp(dot(cn,Sb)*.85+ndl*.15,0.,1.)*smoothstep(-.08,.10,ndl)*clamp(1.-(cs-c*.55)*.55,.45,1.15);vec3 cT=exp(-AC.rgb*AC.w*.05*(1./(max(ndl,0.)+.10*exp(-max(ndl,0.)*8.)+.03)-.9));
          #ifdef EARTH
          float night=smoothstep(.06,-.10,ndl);if(night>.001&&hs.y>.004)col+=city(q,pow(hs.y,1.25),fp)*night;
          #endif
          col=mix(col,vec3(.86,.88,.90)*(cl_*cT*I*.92+ndl*0.)+vec3(.10,.13,.18)*I*max(ndl+.08,0.)*.55,c*.96);}
         #endif
         #ifdef RIM
         /* the edge of the disc glows by itself where one looks along the haze, by day only */
         {float e=1.-ndv,rk=pow(e,4.2)*.55+pow(e,11.)*.8;col=mix(col,RIM*I*.62,clamp(rk,0.,1.)*smoothstep(-.16,.30,ndl)*smoothstep(1.02,1.35,L));}
         #endif
         al=cov;col*=cov;}}
       #ifdef ATM
       {float At=1.+AH*9.;vec2 h2;float bb=b*b-((nr>.5?c2+1.:L*L)-At*At);if(bb>0.){float q=sqrt(bb);float a0=max(0.,b-q),a1=min(b+q,hit>.5?t:1e9);if(a1>a0){vec3 bt=AC.rgb*AC.w*.075;vec3 od=vec3(0.),R=vec3(0.);float mu=dot(d,S);float ph=.75*(1.+mu*mu)+1.6*pow(max(mu,0.),24.)*.5;const int N=12;float ds=(a1-a0)/float(N);float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));for(int i=0;i<N;i++){vec3 p=d*(a0+(float(i)+.25+.5*j)*ds)-C;float r=length(p);float h=r-1.;float dn=exp(-max(h,0.)/AH)*ds/AH;vec3 nn=p/r;float ms=dot(nn,S);float kk=sqrt(1.27*AH);float ch=1./(max(ms,0.)+kk*exp(-max(ms,0.)*6.)+.02);float hz=ms+sqrt(max(0.,1.-1./(r*r)));float lit=smoothstep(-.05,.06,hz);vec3 to=bt*exp(-max(h,0.)/AH)*ch;od+=bt*dn*.5;R+=exp(-od-to)*lit*dn;od+=bt*dn*.5;}vec3 Tt=exp(-od);
         #ifdef EARTH
         vec3 sc=R*bt*ph*I*.34;
         #else
         vec3 sc=R*bt*ph*I*.62;
         #endif
         col=col*Tt+sc;al=al+(1.-al)*(1.-dot(Tt,vec3(.333)));}}}
       #endif
       #ifdef AUR
       /* curtains over both magnetic poles: where the shell of glowing gas is seen edge-on it is brightest */
       {float R1=1.034,h=b*b-((nr>.5?c2+1.:L*L)-R1*R1);if(h>0.){h=sqrt(h);vec3 em=vec3(0.);for(int i=0;i<2;i++){float tt=i==0?b-h:b+h;if(tt<0.||(hit>.5&&tt>t))continue;vec3 p=d*tt-C,nn=normalize(p),q=M*nn;q=normalize(q+vec3(.10,0.,.06)*sign(q.y));float co=acos(min(abs(q.y),1.)),an=atan(q.z,q.x);float n1=vn(vec3(cos(an)*2.4,sin(an)*2.4,tm*.0021)),n2=vn(vec3(cos(an)*17.+n1*3.,sin(an)*17.,tm*.006)),n3=vn(vec3(cos(an)*70.,sin(an)*70.,tm*.011+n1));float c0=.33+.10*(n1-.5),w=.020+.022*n1;float bd=exp(-pow((co-c0)/w,2.))+.45*exp(-pow((co-c0-.075-.04*n2)/(w*.7),2.));float ry=.35+1.5*n2*n2+.7*n3;float nt=.012+.988*smoothstep(.05,-.17,dot(nn,S));float ed=1./(abs(dot(nn,d))+.16);em+=mix(vec3(.10,.95,.62),vec3(.42,.28,1.),smoothstep(-.02,.05,co-c0)*.75+.2*n1)*bd*ry*nt*ed;}col+=em*.13;al=al+(1.-al)*clamp(dot(em,vec3(.03)),0.,.6);}}
       #endif
       #ifdef EARTH
       if(b>0.||nr>.5){float r0=(b>0.?length(per):L)-1.;vec3 pn=normalize(b>0.?-per:-C);float nt=smoothstep(.12,-.12,dot(pn,S));float gl=hit>.5?0.:exp(-pow((r0-.0142)/.0016,2.))+.35*smoothstep(-.002,.013,r0)*smoothstep(.0142,.013,r0);col+=vec3(.50,.66,.38)*gl*nt*.0065;}
       #endif
       #ifdef RING
       {vec3 N=transpose(M)*vec3(0.,1.,0.);float dn=dot(d,N);float hh=dot(C,N);float tr=hh/dn;
        /* seen edge-on the whole ring is thinner than a pixel: draw it as a line whose brightness is the share of the pixel it fills */
        vec3 ud=d-N*dn,c2=C-N*hh;float uu=max(dot(ud,ud),1e-6),sm=dot(c2,ud)/uu;vec3 cp=c2-ud*sm;float b2=dot(cp,cp),oo=rg.y*rg.y-b2,te=oo>0.?sm-sqrt(oo/uu):-1.,tm_=max(sm,.01),wd=te>0.?abs(hh)*(1./te-1./tm_):1.;
        if(te>0.&&wd<px*1.6){float mid=hh*.5*(1./te+1./tm_);if(hit<.5||te<t){float cv=clamp(wd/px,.16,1.)*smoothstep(px*1.25,px*.15,abs(dn-mid))*smoothstep(0.,.06,oo);col=mix(col,vec3(.80,.72,.58)*I*.22,cv);al=al+(1.-al)*cv;}}
        else if(tr>0.&&(hit<.5||tr<t)){vec3 p=d*tr-C;rfw=px*tr/max(abs(dot(normalize(p),d))>.0?mix(1.,abs(dn),abs(dot(normalize(p),d))):1.,.03);vec4 r=ring(p);if(r.a>0.){vec2 sd=ss2(p,S,1.);float lit=(sd.x<1e8&&sd.x>0.)?.02:1.;float side=dot(S,N)*dot(-d,N)>0.?1.:.42;vec3 c=r.rgb*I*.62*lit*side*(.35+.65*abs(dot(S,N))+.2);col=mix(col,c,r.a);al=al+(1.-al)*r.a;}}}
       #endif
       if(!(dot(abs(col),vec3(1.))<1e6))col=vec3(0.);if(!(al>=0.&&al<=1.001))al=clamp(hit,0.,1.);gl_FragColor=vec4(col,al)*vis;}` });
    this.mesh = new THREE.Mesh(quad, m); this.mesh.frustumCulled = false;
  }
  update(p: THREE.Vector3, d: number, frame: THREE.Quaternion, c: THREE.PerspectiveCamera, h: number, fov: number) {
    const b = this.b, u = this.u, R = b.R; this.alt = d - R; const cc = p.clone().multiplyScalar(1 / R).applyQuaternion(frame); u.C.value.copy(cc); const dd = d / R; u.nr.value = dd < 4 ? 1 : 0; u.c2.value = (dd - 1) * (dd + 1); const q = spinQ(b, this.co.t).invert().multiply(this.co.fqi); u.M.value.setFromMatrix4(new THREE.Matrix4().makeRotationFromQuaternion(q)); const pb = new THREE.Vector3().copy(p).add(this.co.cam), sd = new THREE.Vector3(); const k = sunAt(b.sys, pb, sd, this.co.t); u.S.value.copy(sd.applyQuaternion(frame)); u.I.value = 1.2 * Math.pow(k, .22); /* same sun as the ships: radiance = albedo * irradiance / pi */ /* counted from the morning the story begins, and round again when the cloud cover has gone round once, so that nothing jumps */ u.tm.value = (this.co.t - 786793) % 6981317; if (u.got.value < 1) u.got.value = u.map.value.image ? Math.min(1, u.got.value + this.co.dt / .7) : 0; this.mesh.renderOrder = -Math.log(d) * 100; u.vis.value = this.fade;
    // scissored quad: only shade pixels the disc (plus air and rings) can touch
    const ext = (b.ring ? b.ring[1] : 1 + (b.atmo ? b.atmo.h * 9 / R : 0)) * 1.02, ang = ext / dd; const f = new THREE.Vector3(0, 0, -1).applyQuaternion(c.quaternion), ca = cc.clone().normalize().dot(f); const half = fov * Math.PI / 360, diag = Math.atan(Math.tan(half) * Math.hypot(1, c.aspect)); this.mesh.visible = this.fade > .004 && (dd < 1.6 || Math.acos(clamp(ca, -1, 1)) < diag + Math.asin(Math.min(1, ang)) + .02) && ang * h / (2 * Math.tan(half)) > .15;
    const pos = (this.mesh.geometry as THREE.BufferGeometry); if (ang < .25 && this.mesh.visible) { const v = cc.clone().applyQuaternion(c.quaternion.clone().invert()), tz = -v.z, sx = v.x / tz / (Math.tan(half) * c.aspect), sy = v.y / tz / Math.tan(half), r = ang * 1.12 / Math.tan(half) + 3 / h; if (pos === quad) this.mesh.geometry = new THREE.PlaneGeometry(2, 2); const a = this.mesh.geometry.attributes.position as THREE.BufferAttribute, rx = r / c.aspect; [[-1, 1], [1, 1], [-1, -1], [1, -1]].forEach(([i, j], q) => a.setXY(q, clamp(sx + i * rx, -1, 1), clamp(sy + j * r, -1, 1))); a.needsUpdate = true; } else if (pos !== quad) { const a = pos.attributes.position as THREE.BufferAttribute;[[-1, 1], [1, 1], [-1, -1], [1, -1]].forEach(([i, j], q) => a.setXY(q, i, j)); a.needsUpdate = true; }
  }
}
