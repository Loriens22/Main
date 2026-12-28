import * as THREE from 'three';
import { AIR, W } from './medium';
import { BOT, HALF, SUN, TOP, type JupiterRealm, type P3 } from './realm_jupiter';
import { profile, settings } from '../core/globals';
import { DEPTH, type Post } from '../core/post';
/** Clouds with weight to them. Their shapes and the light in them are worked out once for the whole sky (realm_jupiter); here a line of sight is walked through that block and fine noise eats at the edges.
 *  Reduced size, kept steady from picture to picture by looking up where each bit of cloud was before. */
const F = (x: number) => x.toFixed(1);
/** noise that repeats: heaped, and fine */
export function lumps(n: number) {
  let s = 77; const R = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }, C = (c: number) => { const p = new Float32Array(c * c * c * 3); for (let i = 0; i < p.length; i++) p[i] = R(); return { c, p }; }; const d = new Uint8Array(n * n * n * 2), wrap = (v: number, c: number) => ((v % c) + c) % c;
  const wor = (G: { c: number; p: Float32Array }, x: number, y: number, z: number) => { const c = G.c, p = G.p; x *= c; y *= c; z *= c; const X = Math.floor(x), Y = Math.floor(y), Z = Math.floor(z); let m = 9; for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) for (let k = -1; k < 2; k++) { const o = (wrap(X + i, c) * c * c + wrap(Y + j, c) * c + wrap(Z + k, c)) * 3, a = X + i + p[o] - x, b = Y + j + p[o + 1] - y, e = Z + k + p[o + 2] - z, q = a * a + b * b + e * e; if (q < m) m = q; } return 1 - Math.min(1, Math.sqrt(m)); };
  const a = C(3), b = C(6), c = C(12), e = C(20); for (let z = 0, i = 0; z < n; z++) for (let y = 0; y < n; y++) for (let x = 0; x < n; x++, i += 2) { const u = (x + .5) / n, v = (y + .5) / n, w = (z + .5) / n, q = wor(b, u, v, w); d[i] = Math.min(255, (wor(a, u, v, w) * .56 + q * .30 + wor(c, u, v, w) * .14) * 255 * 1.25); d[i + 1] = Math.min(255, (q * .3 + wor(c, u, v, w) * .42 + wor(e, u, v, w) * .28) * 255 * 1.3); }
  const t = new THREE.Data3DTexture(d, n, n, n); t.format = THREE.RGFormat; t.wrapS = t.wrapT = t.wrapR = THREE.RepeatWrapping; t.minFilter = THREE.LinearFilter; t.magFilter = THREE.LinearFilter; t.unpackAlignment = 1; t.needsUpdate = true; return t;
}
export const block = (d: Uint8Array<ArrayBuffer>, n: P3) => { const t = new THREE.Data3DTexture(d, n[0], n[1], n[2]); t.format = THREE.RGBAFormat; t.wrapS = t.wrapR = THREE.RepeatWrapping; t.wrapT = THREE.ClampToEdgeWrapping; t.minFilter = t.magFilter = THREE.LinearFilter; t.unpackAlignment = 1; t.needsUpdate = true; return t; };
const PASS = { depthTest: false, depthWrite: false, toneMapped: false, glslVersion: THREE.GLSL3, vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}' } as const;
/** how a depth is read: the same for all */ export const FAR_ = () => DEPTH.rev ? '#define NZ(z) (z)\n#define SKY(z) (z<=1e-9)\n' : '#define NZ(z) (z*2.-1.)\n#define SKY(z) (z>=.9999999)\n';
export { PASS };
/** Something thin that fills the air, worked out at a part of the picture's size (by `m`, which writes light and what gets through, and how far off it is), steadied over time and laid over the picture */
export abstract class Drift {
  protected a: THREE.WebGLRenderTarget; protected h: THREE.WebGLRenderTarget[]; protected out: THREE.WebGLRenderTarget; protected abstract m: THREE.ShaderMaterial; private r: THREE.ShaderMaterial; private c: THREE.ShaderMaterial; private w = 0; private hh = 0; private flip = 0; private fresh = true; private pv = new THREE.Matrix4(); private n = 0; /** 1 is the usual share of the picture's width */ static div = () => profile().msaa === 0 ? 4 : profile().msaa === 2 ? 3 : 2;
  constructor(cap = 9000) {
    const o = { type: THREE.HalfFloatType, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter } as const, D = FAR_(), P = PASS; this.a = new THREE.WebGLRenderTarget(4, 4, { ...o, count: 2, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }); this.h = [0, 1].map(() => new THREE.WebGLRenderTarget(4, 4, { ...o, count: 2 })); this.out = new THREE.WebGLRenderTarget(4, 4, o);
    this.r = new THREE.ShaderMaterial({ ...P, uniforms: { t: { value: null }, u: { value: null }, h: { value: null }, h1: { value: null }, d: { value: null }, Pi: { value: new THREE.Matrix4() }, Cw: { value: new THREE.Matrix4() }, cp: { value: new THREE.Vector3() }, pv: { value: this.pv }, k: { value: 1 }, px: { value: new THREE.Vector2() } }, fragmentShader: `layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;varying vec2 v;uniform sampler2D t,u,h,h1;uniform mat4 Pi,Cw,pv;uniform vec3 cp;uniform float k;uniform vec2 px;
      void main(){vec4 c=texture2D(t,v);vec2 D2=texture2D(u,v).rg;float D=D2.x;vec4 lo=c,hi=c,me=c;float n=1.;/* only neighbours that look equally far: a wing must not be smeared with the sky behind it */for(int x=-1;x<2;x++)for(int y=-1;y<2;y++){if(x==0&&y==0)continue;vec2 o=v+vec2(x,y)*px;float g=texture2D(u,o).g;if(abs(g-D2.y)>.22*min(g,D2.y)+.002)continue;vec4 q=texture2D(t,o);lo=min(lo,q);hi=max(hi,q);me+=q;n+=1.;}me/=n;
        vec4 q=Pi*vec4(v*2.-1.,.5,1.);vec3 rd=normalize(mat3(Cw)*(q.xyz/q.w));vec4 w=pv*vec4(cp+rd*D*1000.,1.);vec2 s=w.xy/w.w*.5+.5;float K=k;if(w.w<=0.||any(lessThan(s,vec2(0.)))||any(greaterThan(s,vec2(1.))))K=1.;vec4 H=texture2D(h,s);vec4 r=hi-lo;H=clamp(H,lo-r*.35,hi+r*.35);/* the grain of the steps is even over any three by three, so the mean of those is clean */o0=mix(H,mix(c,me,.88),K);if(!(dot(abs(o0),vec4(1.))<1e5))o0=vec4(0.,0.,0.,1.);o1=vec4(D,0.,0.,1.);}` });
    this.c = new THREE.ShaderMaterial({ ...P, uniforms: { t: { value: null }, t1: { value: null }, d: { value: null }, s: { value: null }, ao: { value: null }, uAO: { value: 0 }, px: { value: new THREE.Vector2() }, Pi: { value: new THREE.Matrix4() } }, fragmentShader: D + `layout(location=0) out vec4 o0;varying vec2 v;uniform sampler2D t,t1,d,s,ao;uniform float uAO;uniform vec2 px;uniform mat4 Pi;
      float ds(vec2 u){float z=texture2D(d,u).r;if(SKY(z))return ${cap}.;vec4 q=Pi*vec4(u*2.-1.,NZ(z),1.);return min(-q.z/q.w,${cap}.);}
      void main(){vec3 c=texture2D(s,v).rgb;if(!(dot(abs(c),vec3(1.))<1e6))c=vec3(0.);if(uAO>0.)c*=mix(1.,texture2D(ao,v).r,uAO);float D=ds(v);vec2 g=v/px-.5,b=floor(g),f=g-b;vec4 S=vec4(0.);float W=0.,B=9.;for(int i=0;i<4;i++){vec2 o=vec2(float(i&1),float(i>>1)),u=(b+o+.5)*px;float w=abs(o.x-1.+f.x)*abs(o.y-1.+f.y)+.002;float e=ds(clamp(u,vec2(0.),vec2(1.)));w*=1./(.004+abs(e-D)/max(min(e,D),1.));vec4 q=texture2D(t,u);/* a sample that looks past this thing into the sky has cloud in it that is behind the thing: leave that out, or everything thin gets a pale rim */if(e>D*1.15){float cd=texture2D(t1,u).r*1000.;float k=1.-smoothstep(D*.55,D*1.05,cd);q=mix(vec4(0.,0.,0.,1.),q,k);}S+=q*w;W+=w;B=min(B,abs(e-D)/max(min(e,D),1.));}/* nothing here is as far off as this is (sky seen past the edge of something): look a little further round */if(B>.25&&D>60.){S*=.02;W*=.02;for(int i=0;i<12;i++){float a=float(i)*.5236*(i<6?2.:1.)+(i<6?0.:.4);vec2 u=clamp(v+vec2(cos(a),sin(a))*px*(i<6?1.6:3.2),vec2(0.),vec2(1.));float e=ds(u),r=abs(e-D)/max(min(e,D),1.);if(r<.25){float w=(i<6?1.:.35)/(.02+r);S+=texture2D(t,u)*w;W+=w;}}}S/=W;o0=vec4(max(c*S.a+S.rgb,vec3(0.)),1.);}` });
  }
  /** whatever changes from picture to picture */ protected abstract set(m: Record<string, THREE.IUniform>): void;
  /** the finished picture with the clouds in it. `ao` is laid under them, not over */
  run(post: Post, cam: THREE.PerspectiveCamera, dt: number, ao: number): THREE.Texture | null {
    const v = Drift.div(), w = Math.max(1, Math.ceil(post.w / v)), h = Math.max(1, Math.ceil(post.h / v)); if (w !== this.w || h !== this.hh || this.out.width !== post.w || this.out.height !== post.h) { this.w = w; this.hh = h; this.a.setSize(w, h); this.h.forEach(t => t.setSize(w, h)); this.out.setSize(post.w, post.h); this.fresh = true; }
    const cp = new THREE.Vector3().setFromMatrixPosition(cam.matrixWorld); const m = this.m.uniforms; m.d.value = post.main.depthTexture; m.Pi.value.copy(cam.projectionMatrixInverse); m.Cw.value.copy(cam.matrixWorld); m.cp.value.copy(cp); this.set(m); m.fr.value = this.n = (this.n + 1) % 64; post.pass(this.m, this.a);
    const A = this.h[this.flip], B = this.h[1 - this.flip], r = this.r.uniforms; r.t.value = this.a.textures[0]; r.u.value = this.a.textures[1]; r.h.value = A.textures[0]; r.Pi.value.copy(cam.projectionMatrixInverse); r.Cw.value.copy(cam.matrixWorld); r.cp.value.copy(cp); r.px.value.set(1 / w, 1 / h); r.k.value = this.fresh ? 1 : Math.min(1, Math.max(.10, 1 - Math.exp(-dt * 7))); post.pass(this.r, B); this.flip = 1 - this.flip; this.fresh = false; this.pv.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse);
    const c = this.c.uniforms; c.t.value = B.textures[0]; c.t1.value = B.textures[1]; c.d.value = post.main.depthTexture; c.s.value = post.main.texture; c.ao.value = post.aoB.texture; c.uAO.value = ao; c.px.value.set(1 / w, 1 / h); c.Pi.value.copy(cam.projectionMatrixInverse); post.pass(this.c, this.out); return this.out.texture;
  }
  /** the clouds of the last picture and how far off they are; the finished picture */ get seen() { const h = this.h[this.flip]; return [h.textures[0], h.textures[1]]; } get over() { return this.out; }
  /** the picture jumped: forget the last one */ cut() { this.fresh = true; }
  dispose() { this.a.dispose(); this.h.forEach(t => t.dispose()); this.out.dispose(); [this.m, this.r, this.c].forEach(m => m.dispose()); }
}
export class Clouds extends Drift {
  protected m: THREE.ShaderMaterial; private lum: THREE.Data3DTexture;
  /** lightning: where, how strong. The clouds round it light up from inside */ bolts = [new THREE.Vector4(), new THREE.Vector4()]; /** things that push the cloud aside or stir it: where and how far */ press = [new THREE.Vector4(0, 0, 0, 0), new THREE.Vector4(0, 0, 0, 0)]; /** a lid of rain cloud over the line, 0..1 */ lid = 0; /** two fires: where and how bright; their colour and how soon it is lost. The first is under the Copper, the second walks about */ fire = [new THREE.Vector4(0, 0, 0, 0), new THREE.Vector4(0, 0, 0, 0)]; fcol = [new THREE.Vector4(1, .30, .075, .0000125), new THREE.Vector4(1, .34, .10, .00011)]; steps: number;
  constructor(public realm: JupiterRealm, public vol: THREE.Data3DTexture) {
    super(); const q = profile(); this.steps = q.msaa === 0 ? 40 : q.msaa === 2 ? 52 : 68; this.lum = lumps(q.msaa === 0 ? 40 : 56);
    const D = FAR_(), P = PASS; const sl = Math.hypot(...SUN), S = SUN.map(v => v / sl);
    this.m = new THREE.ShaderMaterial({ ...P, uniforms: { ...W, ...AIR, d: { value: null }, Pi: { value: new THREE.Matrix4() }, Cw: { value: new THREE.Matrix4() }, cp: { value: new THREE.Vector3() }, uL: { value: this.lum }, fr: { value: 0 }, bolt: { value: this.bolts }, press: { value: this.press }, fire: { value: this.fire }, fcol: { value: this.fcol }, lid: { value: 0 } }, fragmentShader: D + `precision highp sampler3D;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;varying vec2 v;uniform sampler2D d;uniform sampler3D uVol,uL;uniform mat4 Pi,Cw;uniform vec3 cp;uniform float fr,uT;uniform vec4 bolt[2],press[2],fire[2],fcol[2];uniform vec3 uKc,uAirSun,uAirH,uAirZ,uAirN,uAirL[8],uAirU[8];uniform vec4 uAirK;uniform vec4 uFlow;uniform float lid;
      const vec3 SN=vec3(${S.map(x => x.toFixed(4)).join(',')});
      vec3 band(vec3 L[8],float y){float t=clamp(-y/${F(-BOT)},0.,1.)*7.;int i=int(min(floor(t),6.));return mix(L[i],L[i+1],t-float(i));}
      vec4 blk(vec3 p){return texture(uVol,vec3((p.x+${F(HALF)})/${F(2 * HALF)},(p.y-(${F(BOT)}))/${F(TOP - BOT)},(p.z+${F(HALF)})/${F(2 * HALF)}));}
      /* what the noise leaves of it. near: how fine a look is worth it */
      float dens(vec3 p,float c,float near){if(c<.12)return 0.;vec3 q=p+vec3(uT*2.2,-uT*.55,uT*.7);float n=texture(uL,q/520.).r;float e=(1.-n)*.74;float k=c-e;if(k<=0.)return 0.;if(near>.02){float f=texture(uL,q/93.+n*.2).g;k-=(1.-f)*.26*near;if(near>.6){float g=texture(uL,q/21.).g;k-=(1.-g)*.10*(near-.6)*2.5;}}return smoothstep(0.,.15,k);}
      float hg(float c,float g){float a=1.+g*g-2.*g*c;return(1.-g*g)/(a*sqrt(a))*.25;}
      vec3 tint(float t,float y){vec3 a=vec3(.97,.95,.92),b=vec3(.95,.80,.58),c=vec3(.74,.42,.24),e=vec3(.44,.42,.52);return t<.33?mix(a,b,t*3.):t<.66?mix(b,c,(t-.33)*3.):mix(c,e,(t-.66)*2.95);}
      void main(){float z=texture2D(d,v).r;vec4 q=Pi*vec4(v*2.-1.,SKY(z)?NZ(${DEPTH.rev ? '1e-6' : '.999999'}):NZ(z),1.);q.xyz/=q.w;float M=SKY(z)?1e5:length(q.xyz);vec3 rd=normalize(mat3(Cw)*q.xyz);float FARV=uAirK.z,L=min(M,FARV);float ig=fract(52.9829189*fract(dot(gl_FragCoord.xy+fr*5.588238,vec2(.06711056,.00583715))));
        float cs=dot(rd,SN),ph=mix(hg(cs,.62),hg(cs,-.18),.55)*1.9+.55+hg(cs,.93)*.05;vec3 airD=rd.y>0.?mix(uAirH,uAirZ,sqrt(rd.y)):mix(uAirH,uAirN,sqrt(-rd.y));vec3 sunGlow=uAirSun*(.05+.16*pow(max(cs,0.),6.));
        vec3 S=vec3(0.);float T=1.,t=0.,sd=0.,sw=0.;float N=${this.steps}.;float g=pow(FARV/9.+1.,1./N);float prev=0.;float hz=0.;
        for(float i=0.;i<N;i++){float t1=9.*(pow(g,i+1.)-1.),t0=9.*(pow(g,i)-1.);if(t0>L||T<.012)break;t1=min(t1,L);float dt=t1-t0;t=t0+dt*ig;vec3 p=cp+rd*t;if(p.y>${F(TOP + 30)}&&rd.y>0.)break;if(p.y<${F(BOT)}&&rd.y<0.)break;vec4 b=blk(p);if(lid>.01&&p.y>-420.){float h=smoothstep(-405.,-300.,p.y+90.*texture(uL,vec3(p.xz/900.,uT*.004)).r)*smoothstep(-70.,-190.,p.y)*lid;b.r=max(b.r,h*(.70+.40*texture(uL,vec3(p.x/2600.+uT*.0016,p.y/1300.,p.z/2100.)).r));b.a=mix(b.a,.94,h);b.g*=1.-.8*h;}float su=b.g*b.g;vec3 fade=exp(-uKc*t);
          /* shafts: the thin air itself is dark where the sun is kept from it */ S-=(sunGlow+airD*.30)*uKc*dt*fade*T*(1.-su);
          for(int k=0;k<2;k++)if(press[k].w>0.){vec3 e=p-press[k].xyz;b.r-=.8*smoothstep(press[k].w,press[k].w*.25,length(e));}
          float nr=smoothstep(2600.,120.,t);float D=dens(p,b.r,nr);if(D<=.003)continue;
          float ex=D*mix(.018,.034,smoothstep(500.,40.,t))*uAirK.y;float a=1.-exp(-ex*dt);
          /* its own near shadow, one look towards the sun and one up */ float h1=dens(p+SN*26.,blk(p+SN*26.).r,nr*.5),h2=dens(p+SN*85.,blk(p+SN*85.).r,0.);float sh=exp(-(h1*30.+h2*70.)*.017);float pw=1.-.55*exp(-D*3.2);
          vec3 al=tint(b.a,p.y);vec3 sun=band(uAirL,p.y)*su*sh*ph*pw;vec3 amb=band(uAirU,p.y);float up=b.b*b.b;vec3 c=al*(sun+amb*(.30+.70*up)+sun*.18*al);
          for(int k=0;k<2;k++)if(bolt[k].w>0.){vec3 e=bolt[k].xyz-p;float r2=dot(e,e);c+=vec3(.72,.78,1.)*bolt[k].w/(r2*.00006+.4)*exp(-sqrt(r2)*.0016);}
          if(fire[0].w>0.){vec3 e=p-fire[0].xyz;float r2=dot(e,e),r1=sqrt(r2);/* the pot stands in its light */c+=al*fcol[0].rgb*fire[0].w/(1.+r2*fcol[0].a)*exp(-r1*.0010)*(1.-.88*smoothstep(.42,.72,e.y/(r1+1.)));}
          if(fire[1].w>0.){vec3 e=p-fire[1].xyz;float r2=dot(e,e);c+=al*fcol[1].rgb*fire[1].w/(1.+r2*fcol[1].a)*exp(-sqrt(r2)*.0030);}
          c=c*fade+airD*(1.-fade);S+=c*a*T;sd+=t*a*T;sw+=a*T;T*=1.-a;}
        float last=smoothstep(FARV*.55,FARV,L);if(sw<=.001){sd=min(L,2500.);sw=1.;}if(!(dot(S,vec3(1.))<1e4))S=vec3(0.);o0=vec4(S,T);o1=vec4(sd/sw/1000.,min(M,9000.)/1000.,0.,1.);}` });
  }
  protected set(m: Record<string, THREE.IUniform>) { m.lid.value = this.lid; }
  dispose() { super.dispose(); this.lum.dispose(); this.vol.dispose(); }
}
void settings;
