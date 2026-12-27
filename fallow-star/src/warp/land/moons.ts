import * as THREE from 'three';
import { tex } from '../../core/assets';
import { DEPTH } from '../../core/post';
import type { Sky } from '../../core/sky';
import { body } from '../../space/bodies';
/** Moons as they stand in the sky of a world one walks on: painted from the same maps as their globes, lit by the same suns, behind the air. The water uses the very same words to show them upside down */
export const MOON_GL = /*glsl*/`uniform vec4 mA[2];uniform mat3 mB[2];uniform sampler2D mTa,mTb;uniform vec3 mL,mC;
float mh_(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float mn_(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(mh_(i),mh_(i+vec3(1,0,0)),f.x),mix(mh_(i+vec3(0,1,0)),mh_(i+vec3(1,1,0)),f.x),f.y),mix(mix(mh_(i+vec3(0,0,1)),mh_(i+vec3(1,0,1)),f.x),mix(mh_(i+vec3(0,1,1)),mh_(i+vec3(1,1,1)),f.x),f.y),f.z);}
/** bowls in the ground: slope of the rim, one size of them */ vec3 mbowl(vec3 n,float s){vec3 p=n*s,i=floor(p),o=vec3(0.);for(int a=0;a<8;a++){vec3 c=i+vec3(float(a&1),float((a>>1)&1),float(a>>2));float h=mh_(c+3.);vec3 q=c+.25+.5*vec3(h,mh_(c+7.),mh_(c+11.))-p;float r=length(q),R=.18+.26*h*h;o+=-q/max(r,.01)*(exp(-pow((r-R*.86)/(R*.17),2.))-.85*exp(-pow((r-R*1.12)/(R*.16),2.)))*step(.35,h);}return o;}
/** colour and cover of moon i in direction d; px = width of a pixel in radians */
vec4 moonAt(int i,vec3 d,float px,float soft){vec4 m=mA[i];if(m.w<=0.)return vec4(0.);float c=dot(d,m.xyz);if(c<.8)return vec4(0.);vec3 e=(d/c-m.xyz)/tan(m.w);float r=length(e),w=px/m.w+soft;float cov=smoothstep(1.+w,1.-w,r);if(cov<=0.)return vec4(0.);
 vec3 n=normalize(e-m.xyz*sqrt(max(1.-r*r,0.))),b=mB[i]*n;vec2 uv=vec2(atan(-b.z,b.x)/6.2831853+.5,asin(clamp(b.y,-1.,1.))/3.14159265+.5);vec3 a=(i==0?textureLod(mTa,uv,0.):textureLod(mTb,uv,0.)).rgb;float g=dot(a,vec3(.33));
 vec3 sl=mbowl(b,5.)*.55+mbowl(b+4.,11.)*.42*smoothstep(.05,.012,w)+mbowl(b+9.,23.)*.30*smoothstep(.02,.006,w);vec3 q=normalize(b+sl*.42*(1.-.7*step(.5,float(i))*0.));float nl=dot(q,mB[i]*mL),nv=max(dot(n,-d),0.);float bs=dot(n,mL);
 /* dust throws light back the way it came: no darkening towards the limb */ float l=smoothstep(-.02,.05,bs)*max(nl,0.)/(max(nl,0.)+nv*.8+.10)*1.55;return vec4(mC*(mix(vec3(.30,.31,.30),a,.55)*(.72+.5*mn_(b*7.)))*l+/* the light of the world itself on its dark side */vec3(.006,.020,.020)*mC*g*nv,1.)*cov;}`;
export class Moons {
  group = new THREE.Group(); u: any;
  constructor(sky: Sky, ids: string[], at: THREE.Object3D) {
    const T = ids.map(i => { const t = tex(`tex/planets/${body(i).map}.webp`, true, false); return t; }); this.u = { mA: { value: sky.moons }, mB: { value: sky.moonB }, mTa: { value: T[0] }, mTb: { value: T[1] || T[0] }, mL: sky.mat.uniforms.sunD, mC: { value: new THREE.Color(...(sky.cfg.sun as [number, number, number])).multiplyScalar(.30) } };
    const g = new THREE.PlaneGeometry(2, 2); ids.forEach((_, i) => { const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, toneMapped: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, uniforms: this.u, defines: { I: i }, vertexShader: `uniform vec4 mA[2];varying vec3 d;void main(){vec4 m=mA[I];vec3 e=normalize(cross(vec3(0.,1.,.01),m.xyz)),f=cross(m.xyz,e);d=m.xyz+(e*position.x+f*position.y)*tan(m.w)*1.06;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(d*1e4,1.);${DEPTH.rev ? 'p.z=1.2e-9*p.w;' : 'p.z=.99999985*p.w;'}gl_Position=m.w>0.?p:vec4(2.,2.,2.,1.);}`, fragmentShader: `varying vec3 d;${MOON_GL}void main(){vec3 n=normalize(d);vec4 c=moonAt(I,n,length(fwidth(n))*.7,0.);if(c.a<.002)discard;gl_FragColor=c;}` })); m.frustumCulled = false; m.renderOrder = 9.9; m.name = 'moon ' + i; this.group.add(m); }); at.add(this.group);
  }
  dispose() { this.group.children.forEach((m: any, i) => { if (!i) m.geometry.dispose(); m.material.dispose(); }); this.group.removeFromParent(); }
}
