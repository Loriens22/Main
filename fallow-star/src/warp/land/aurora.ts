import * as THREE from 'three';
import { clamp, smooth, lerp, damp } from '../../core/globals';
import { DEPTH } from '../../core/post';
import type { Sky } from '../../core/sky';
/** The aurora of Nivalith, and what ice in high air makes of the light of two suns.
 *  Curtains of light stand on the field of the planet between ninety and three hundred kilometres up. Each is a sheet, folded and never at rest. For every direction the line of sight is followed through all of them, and where it meets a sheet edge-on it gathers more light: that is what draws the bright folds.
 *  The picture is painted a strip at a time into a map of the sky, so that the sky itself, the ice below it and every crystal can look things up in it. */
const W = 2048, H = 640, TILES = 32;
/** the same map of the sky as Sky uses */
const MAP = 'const float aPI=3.14159265;const float aE0=-.14;vec3 aDir(vec2 u){float az=u.x*2.*aPI,el=aE0+(aPI*.5-aE0)*pow(u.y,1.7);return vec3(cos(el)*cos(az),sin(el),cos(el)*sin(az));}';
export const AU_GL = 'uniform sampler2D auA,auB;uniform float auM,auN;vec3 auroraAt(vec3 d){float el=asin(clamp(d.y,-1.,1.));vec2 u=vec2(atan(d.z,d.x)/6.2831853,pow(clamp((el+.14)/1.7107963,0.,1.),1./1.7));return mix(textureLod(auA,u,0.).rgb,textureLod(auB,u,0.).rgb,auM)*auN;}';
const PAINT = /*glsl*/`varying vec2 v;uniform float t,act;${MAP}
float h1(float n){return fract(sin(n*127.1+3.7)*43758.5453);}float n1(float x){float i=floor(x),f=x-i;f=f*f*(3.-2.*f);return mix(h1(i),h1(i+1.),f);}
/* km from sheet i, measured towards the north; east in x, north in y. The last wave is steep enough to curl over */
float sheet(int i,vec2 p){float a=float(i);vec2 q=p+vec2(26.*sin(p.y*.021+t*.017+a*1.9),0.);float n0=a<.5?55.:a<1.5?148.:270.;return p.y-n0-34.*sin(q.x*.0083+t*.0071+a*2.3)-(15.+5.*a)*sin(q.x*.024+q.y*.013-t*.019+a*4.1)-10.*sin(q.x*.071+q.y*.052+t*.041*(1.-.6*a)+a)-3.6*sin(q.x*.19+q.y*.16-t*.085+a*2.7);}
void main(){vec3 d=aDir(v);vec3 c=vec3(0.);if(d.y>-.02){float se=max(d.y,.0),ce=sqrt(max(0.,1.-d.y*d.y));vec2 dir=vec2(d.x,-d.z)/max(length(d.xz),1e-4)*ce;const float R=4700.;
 /* along the line of sight through each sheet by itself: long strides while it is far, short ones inside of it */
 for(int i=0;i<3;i++){float a=float(i),w=2.4+1.*a,h=91.,l=-R*se+sqrt(R*R*se*se+2.*R*h+h*h);for(int j=0;j<110;j++){vec2 p=dir*l;float f=sheet(i,p),st=min(max(.62*w,(abs(f)-2.4*w)*.36)/max(ce,.02),(2.6+(h-90.)*.09)/max((l+R*se)/(R+h),.01));
   if(abs(f)<2.5*w){float x=p.x+a*71.+h*.10,m=n1(x*.013+t*.008+a*5.)*.65+n1(x*.045-t*.021+a)*.35,b=smoothstep(.62-.42*act,.95-.30*act,m);if(b>0.){/* threads of light run up along the field, which leans to the south; they drift along the sheet */ float px=l*.0032,r=.45*n1(x*.21+t*.05)+.33*mix(.5,n1(x*.62-t*.13+a*3.),smoothstep(1.5,.6,px))+.22*mix(.5,n1(x*1.7+t*.31),smoothstep(.6,.2,px));r=mix(.42,r*1.35,.80);
     float u=h-99.-3.5*n1(x*.021+t*.012+a*7.),pr=smoothstep(-6.,7.,u)*exp(-max(u,0.)/(20.+78.*r*r+22.*b)),hi=smoothstep(18.,120.,u);
     vec3 co=mix(vec3(.075,1.,.60),vec3(.20,.24,.95),hi*.86)+vec3(.65,.12,.70)*exp(-pow((u+1.)/3.6,2.))*smoothstep(.45,.95,act*b)*1.1;c+=co*pr*b*(.25+r*r*2.4)*exp(-f*f/(w*w))*st*(a<.5?1.:a<1.5?.85:.65);}}
   l+=st;h=sqrt(R*R+l*l+2.*R*l*se)-R;if(h>335.)break;}}
 /* the oval itself glows faintly, in patches that breathe */ {float l=-R*se+sqrt(R*R*se*se+2.*R*112.+12544.);vec2 p=dir*l;float o=exp(-pow((p.y-190.)/130.,2.)),pa=n1(p.x*.021+n1(p.y*.03)*4.+t*.01)*n1(p.y*.034+7.+t*.006);c+=vec3(.06,.80,.58)*o*(.35+1.6*pa*(.6+.4*sin(t*.5+n1(p.x*.016+3.)*9.+n1(p.y*.02)*5.)))*min(l/112.,5.)*2.1*act;}
 c*=.0105*(.35+.9*act)*smoothstep(-.02,.10,d.y);}gl_FragColor=vec4(min(c,vec3(8.)),1.);}`;
const DOME = /*glsl*/`varying vec3 d;${AU_GL}uniform sampler2D a,b;uniform float k,lit,storm,hz;uniform vec4 cA,cB;uniform vec3 cC;uniform vec2 uHa;const float PI2=6.2831853;
/* flat six-sided splinters of ice turn light aside by twenty-two degrees and no less: a ring about each sun, red within; and where they float level, a bright patch to either side */
vec3 halo(vec3 n,vec4 s){if(s.w<=0.||s.y<-.08)return vec3(0.);float a=acos(clamp(dot(n,s.xyz),-1.,1.))*57.2958;vec3 e=a-vec3(21.7,22.15,22.6);vec3 r=smoothstep(-.35,.30,e)*(.75*exp(-max(e,0.)/1.1)+.25*exp(-max(e,0.)/5.5));float el=asin(clamp(n.y,-1.,1.)),es=asin(s.y),off=22.3/max(cos(es),.3)*.01745,az=abs(atan(n.x*s.z-n.z*s.x,dot(n.xz,s.xz)))-off;float lv=exp(-pow((el-es)/.011,2.));vec3 dg=smoothstep(vec3(-.006,-.003,0.),vec3(.004,.007,.010),vec3(az))*exp(-max(az,0.)*vec3(38.,24.,17.))*lv;
 /* a pillar over a low sun */ float pl=exp(-pow(atan(n.x*s.z-n.z*s.x,dot(n.xz,s.xz))/.0085,2.))*exp(-max(el-es,0.)*11.)*smoothstep(es-.05,es,el)*smoothstep(.20,.0,s.y);return cC*s.w*(r*uHa.x+dg*uHa.y+pl*uHa.x*2.2);}
void main(){vec3 n=normalize(d);if(n.y<-.03)discard;float el=asin(clamp(n.y,-1.,1.));vec2 u=vec2(atan(n.z,n.x)/PI2,pow(clamp((el+.14)/1.7107963,0.,1.),1./1.7));float tr=mix(texture2D(a,u).a,texture2D(b,u).a,k);vec3 c=auroraAt(n)*smoothstep(.02,.65,tr);c+=(halo(n,cA)+halo(n,cB))*smoothstep(.0,.05,n.y)*(.35+.65*tr);gl_FragColor=vec4(c*lit*(1.-storm*.96),0.);}`;
export class Aurora {
  private rt: THREE.WebGLRenderTarget[] = []; private i = 0; private tile = 0; private q = new THREE.Scene(); private cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); dome: THREE.Mesh; private pm: THREE.ShaderMaterial; private t = 0; private first = true;
  /** for anything that wants to show it */ u = { auA: { value: null as any }, auB: { value: null as any }, auM: { value: 0 }, auN: { value: 0 } };
  /** light it throws on the land, before what the land makes of it; and where most of it comes from */ light = { value: new THREE.Color(0, 0, 0) }; from = { value: new THREE.Vector3(.1, .8, -.6).normalize() }; /** ring and side suns */ ha = { value: new THREE.Vector2(.05, .30) }; /** how lively, 0..1; how dark it is */ act = .5; night = 0; /** set by a test or a director: overrides `act` */ force = -1;
  constructor(private r: THREE.WebGLRenderer, private sky: Sky) {
    for (let i = 0; i < 3; i++) this.rt.push(new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, depthBuffer: false, wrapS: THREE.RepeatWrapping, minFilter: THREE.LinearFilter }));
    this.pm = new THREE.ShaderMaterial({ uniforms: { t: { value: 0 }, act: { value: .5 } }, depthTest: false, depthWrite: false, toneMapped: false, vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: PAINT }); const m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.pm); m.frustumCulled = false; this.q.add(m);
    const su = sky.mat.uniforms, dm = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.BackSide, toneMapped: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, uniforms: { ...this.u, a: su.a, b: su.b, k: su.k, lit: su.lit, storm: su.storm, hz: { value: 0 }, cA: sky.cor.cA, cB: sky.cor.cB, cC: sky.cor.cC, uHa: this.ha }, vertexShader: 'varying vec3 d;void main(){d=(modelMatrix*vec4(position,0.)).xyz;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(d,1.);gl_Position=vec4(p.xy,' + (DEPTH.rev ? '0.' : 'p.w') + ',p.w);}', fragmentShader: DOME });
    this.dome = new THREE.Mesh(sky.dome.geometry, dm); this.dome.frustumCulled = false; this.dome.renderOrder = 10.4; this.dome.name = 'aurora'; sky.dome.add(this.dome); this.u.auA.value = this.rt[0].texture; this.u.auB.value = this.rt[1].texture;
  }
  private paint(n: number) { const r = this.r, t = this.rt[(this.i + 2) % 3], old = r.getRenderTarget(), ac = r.autoClear, w = W / TILES; r.autoClear = false; t.scissorTest = true; for (let j = 0; j < n && this.tile < TILES; j++, this.tile++) { t.scissor.set(this.tile * w, 0, w, H); r.setRenderTarget(t); r.render(this.q, this.cam); } t.scissorTest = false; r.setRenderTarget(old); r.autoClear = ac; }
  /** `act` is what the field of the world is doing just now; `hi` metres over the ground */
  update(dt: number, act: number, hi: number) {
    const s = this.sky, y = Math.max(s.cor.cA.value.w > 0 ? s.cor.cA.value.y : -1, s.cor.cB.value.w > 0 ? s.cor.cB.value.y : -1, s.sunDir.y); this.act = this.force >= 0 ? this.force : damp(this.act, act, .5, dt); this.night = smooth(.05, -.17, y); this.t += dt; const P = this.pm.uniforms;
    this.dome.visible = hi < 6e4; if (this.night > .001 || this.first) { if (this.tile === 0) { P.t.value = this.t; P.act.value = this.act; } if (this.first) { for (let k = 0; k < 2; k++) { this.tile = 0; this.paint(TILES); this.i = (this.i + 1) % 3; } this.tile = 0; this.first = false; } else this.paint(dt > .08 ? 3 : 1); this.u.auM.value = clamp(this.tile / TILES); if (this.tile >= TILES) { this.tile = 0; this.i = (this.i + 1) % 3; this.u.auM.value = 0; } this.u.auA.value = this.rt[this.i % 3].texture; this.u.auB.value = this.rt[(this.i + 1) % 3].texture; }
    this.u.auN.value = this.night * (1 - .9 * s.storm); const k = this.u.auN.value * (.20 + .95 * this.act * this.act) * (.86 + .10 * Math.sin(this.t * .37) + .06 * Math.sin(this.t * 1.13)); this.light.value.setRGB(.010 * k, .066 * k, .050 * k); this.from.value.set(.25 * Math.sin(this.t * .021), .82, -lerp(.75, .35, this.act)).normalize();
  }
  /** all of it at once, for a picture */
  still() { this.first = true; }
  dispose() { this.dome.removeFromParent(); (this.dome.material as THREE.Material).dispose(); this.pm.dispose(); this.rt.forEach(t => t.dispose()); }
}
