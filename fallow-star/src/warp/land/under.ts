import * as THREE from 'three';
import { tex } from '../../core/assets';
import { profile } from '../../core/globals';
import { FAR_, PASS } from '../../deep/clouds';
import type { Post } from '../../core/post';
import { SKY_U } from './cumuli';
import { WATER, type SeaWater } from './seawater';
/** What one sees with the head under water: every metre takes its share of the light and gives back some of its own, shafts lean away from the sun, nets of light run over the floor. A room of glass down there is dry: water only counts from where the line of sight leaves it */
export class Under {
  private out: THREE.WebGLRenderTarget; private m: THREE.ShaderMaterial; /** the lamp in one's hand: how strong */ lamp = 0;
  constructor(public sea: SeaWater) {
    this.out = new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter }); const N = profile().msaa === 0 ? 7 : 12;
    this.m = new THREE.ShaderMaterial({ ...PASS, uniforms: { uCam: SKY_U.uCam, uDt: SKY_U.uDt, d: { value: null }, s: { value: null }, ao: { value: null }, uAO: { value: 0 }, tC: { value: tex('tex/caustic.webp') }, Pi: { value: new THREE.Matrix4() }, Cw: { value: new THREE.Matrix4() }, uLv: { value: 0 }, sunD: sea.u.sunD, sunC: sea.u.sunC, skyC: sea.u.skyC, uTake: { value: new THREE.Vector3(...WATER.take) }, uBack: { value: new THREE.Vector3(...WATER.back) }, uDry: sea.u.uDry, nDry: sea.u.nDry, uFl: { value: 0 }, uDr: SKY_U.uDr, uDo: SKY_U.uDo }, fragmentShader: FAR_() + `layout(location=0) out vec4 o0;varying vec2 v;uniform sampler2D d,s,ao,tC;uniform mat4 Pi,Cw,uDry[4];uniform int nDry;uniform vec3 uCam,sunD,sunC,skyC,uTake,uBack;uniform float uAO,uLv,uDt,uFl;uniform vec4 uDr;uniform vec3 uDo;
      float net(vec2 p,float b){return textureLod(tC,p*.061+uDt*vec2(.0061,.0033),b).r*textureLod(tC,p.yx*.047-uDt*vec2(.0039,.0052),b).r;}
      /* how far the line runs through dry rooms, from the eye on */ float dry(vec3 ro,vec3 rd,float L){float e=0.;for(int i=0;i<4;i++){if(i>=nDry)break;vec4 o=uDry[i]*vec4(ro,1.);vec3 r=mat3(uDry[i])*rd;bool cyl=o.w>1.5;vec2 ty=vec2(-1.-o.y,1.-o.y)/(abs(r.y)<1e-5?1e-5:r.y);float a=min(ty.x,ty.y),b=max(ty.x,ty.y);if(cyl){float A=dot(r.xz,r.xz),B=dot(o.xz,r.xz),C=dot(o.xz,o.xz)-1.,h=B*B-A*C;if(h<=0.)continue;h=sqrt(h);a=max(a,(-B-h)/max(A,1e-6));b=min(b,(-B+h)/max(A,1e-6));}else{vec3 q0=(-1.-o.xyz)/r,q1=(1.-o.xyz)/r;vec3 mn=min(q0,q1),mx=max(q0,q1);a=max(mn.x,max(mn.y,mn.z));b=min(mx.x,min(mx.y,mx.z));}a=max(a,0.);if(b>a)e+=max(min(b,L)-min(a,L),0.);}return e;}
      void main(){vec3 c=texture2D(s,v).rgb;if(!(dot(abs(c),vec3(1.))<1e6))c=vec3(0.);if(uAO>0.)c*=mix(1.,texture2D(ao,v).r,uAO);float z=texture2D(d,v).r;vec4 q=Pi*vec4(v*2.-1.,SKY(z)?.5:NZ(z),1.);q.xyz/=q.w;float M=SKY(z)?600.:min(length(q.xyz),600.);vec3 rd=normalize(mat3(Cw)*q.xyz);
        /* above the skin the skin itself has already done the work */ float up=rd.y>1e-4?(uLv-uCam.y)/rd.y:1e5;float L=min(M,max(up*1.25,0.)),e=dry(uCam,rd,L),W=max(L-e,0.);vec3 P=uCam+rd*M;float dep=max(uLv-P.y,0.),dc=max(uLv-uCam.y,0.);
        /* and by night the door stands over the water like a moon of twelve hundred metres */vec3 base=skyC*1.05+sunC*max(sunD.y,0.)*.55,glow=vec3(.034,.125,.140)*uDr.z,day=base+glow;/* daylight has come down through the water as well */vec3 dn=exp(-uTake*dep*.62);
        if(!SKY(z)&&dep>.05){vec2 f=P.xz+sunD.xz/max(sunD.y,.25)*dep;float n=net(f,clamp(log2(1.+M*.03),0.,5.));float k=smoothstep(26.,1.,dep)*smoothstep(.02,.30,sunD.y);
          /* what the door lights: as much as the thing gives back of the sky's light, on the side that is turned to it, with the ripples drawn on it */ vec3 nn=normalize(cross(dFdx(P),dFdy(P))+vec3(0.,1e-5,0.));if(dot(nn,rd)>0.)nn=-nn;float lt=.42+1.05*max(dot(nn,normalize(vec3(uDo.x-P.x,2600.,uDo.z-P.z))),0.)+.25*nn.y;c+=min(c,base*1.4)*glow/max(base,vec3(.0015))*lt*2.1*(1.+smoothstep(24.,1.,dep)*(smoothstep(.02,.30,n)*1.5-.35));c*=dn*(1.+k*(smoothstep(.02,.30,n)*2.3-.45));}
        vec3 T=exp(-uTake*W*1.05);vec3 K=max(uTake*(1.05-.62*rd.y),vec3(.004));float cs=max(dot(rd,sunD),0.);vec3 own=uBack*1.05*day*exp(-uTake*dc*.62)*(1.-exp(-K*W))*(.62+.85*pow(.5+.5*rd.y,2.)+1.4*pow(cs,5.));
        /* shafts */ float sh=smoothstep(.0,.25,sunD.y);if(sh>0.&&W>.3){float ig=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))),S=0.,R=min(W,60.);vec3 ld=normalize(vec3(sunD.x,max(sunD.y,.35)*1.4,sunD.z));for(int i=0;i<${N};i++){float t=e+R*(float(i)+ig)/${N}.;vec3 p=uCam+rd*t;float dp=max(uLv-p.y,0.);vec2 f=p.xz+ld.xz/ld.y*dp;S+=smoothstep(.03,.24,net(f*.42,2.4))*exp(-.070*(dp+t))*smoothstep(0.,1.5,dp);}own+=vec3(.10,.44,.50)*sunC*S*R/${N}.*.0105*sh*(1.+4.*pow(cs,4.));}
        o0=vec4(max(c*T+own,0.),1.);}` });
  }
  run(p: Post, cam: THREE.PerspectiveCamera, _dt: number, ao: number) { if (this.out.width !== p.w || this.out.height !== p.h) this.out.setSize(p.w, p.h); const u = this.m.uniforms; u.d.value = p.main.depthTexture; u.s.value = p.main.texture; u.ao.value = p.aoB.texture; u.uAO.value = ao; u.Pi.value.copy(cam.projectionMatrixInverse); u.Cw.value.copy(cam.matrixWorld); u.uLv.value = this.sea.level; u.uFl.value = this.lamp; p.pass(this.m, this.out); return this.out.texture; }
  dispose() { this.out.dispose(); this.m.dispose(); }
}
