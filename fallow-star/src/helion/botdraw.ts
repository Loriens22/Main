import * as THREE from 'three';
import { model, patch } from '../core/assets';
import BOOK from './bots.json';
/** Draws the robots of the city and what they work at. Every robot is one skin on stiff joints; the joints of each are worked out here and handed to the graphics card as a row of a small picture */
export const FAM = ['BRUSH', 'MULE', 'COURTESY', 'ANVIL', 'USHER', 'LINDEN', 'MOTE', 'DOCK', 'PARCEL', 'NODE', 'HATCH'] as const; export type Fam = typeof FAM[number];
export interface Joint { n: string; p: number; o: number[]; a: string; lo: number; hi: number }
export const JOINTS = FAM.map(f => (BOOK as any)[f] as Joint[]);
const IX = JOINTS.map(L => new Map(L.map((j, i) => [j.n, i]))); /** number of a joint */ export const jx = (f: number, n: string) => IX[f].get(n) ?? -1;
const NJ = 40, ROWS = 224; /** shape of the screen that carries the face */ const ASP = [4., 1.64, 1.55, 3.4, 1.78, 1.47, 1, 1.64, 1, 1.74, 2.5];
export const MOOD = { calm: 0, glad: 1, busy: 2, talk: 3, alert: 4, power: 5, lead: 6, good: 7, bad: 8, dark: 9 };
const VP = `attribute vec4 aTint,aBone,iBot,iCol;attribute vec2 aUv;uniform highp sampler2D uJoint;varying vec4 vTn,vBn;varying vec2 vUvB;flat varying vec4 vBot,vCol;vec4 jk0,jk1,jk2;
void joint(){int x=int(aBone.x*255.+.5)*3,y=int(iBot.x+.5);jk0=texelFetch(uJoint,ivec2(x,y),0);jk1=texelFetch(uJoint,ivec2(x+1,y),0);jk2=texelFetch(uJoint,ivec2(x+2,y),0);}
vec3 moved(vec3 p){vec4 q=vec4(p,1.);return vec3(dot(jk0,q),dot(jk1,q),dot(jk2,q));}
`;
const FP = `varying vec4 vTn,vBn;varying vec2 vUvB;flat varying vec4 vBot,vCol;uniform sampler2D uBoard;uniform float uAsp;float bRough,bMetal,bKind;
float sBox(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return min(max(q.x,q.y),0.)+length(max(q,0.))-r;}
float ink(float d,float w){return 1.-smoothstep(-w,w,d);}
/* what the robot shows of itself. p: middle is 0, half height .5 */
vec3 face(vec2 uv,vec4 b){vec2 p=(uv-.5)*vec2(uAsp,1.);float w=max(fwidth(p.y),.004),t=uTime+b.w*17.;int m=int(b.y+.5);vec3 c=vec3(.42,.86,1.),r=vec3(.004,.010,.014);if(m==9)return r*.4;float wide=min(1.,uAsp*.62);float ex=.34*wide;float k=0.;
 float bl=fract(t*.23);float lid=1.-.94*smoothstep(.022,.0,abs(bl-.5));vec2 g=vec2(b.z*.13,.03*sin(t*.31));
 if(m<=3||m==6&&uAsp<1.4){vec2 q=vec2(abs(p.x-g.x)-ex,p.y-g.y-(m==3?.09:.02));if(m==1){float a=abs(length(q-vec2(0.,-.07))-.145)-.034;k=ink(max(a,-(q.y+.045)),w);}else if(m==2){k=ink(sBox(q-vec2(0.,-.03),vec2(.105,.060),.05),w);k=max(k,ink(sBox(p-vec2((fract(t*.45)-.5)*uAsp*.55,-.34),vec2(.10,.018),.018),w)*.7);}else k=ink(sBox(q,vec2(.085,.150*lid),.08*min(1.,lid*1.5)),w);
  if(m==3){float s=.055*(.35+.65*abs(sin(t*9.)))*exp(-p.x*p.x*22.);k=max(k,ink(abs(p.y+.27+s*sin(p.x*46.+t*12.))-.016,w)*step(abs(p.x),.30*wide));}if(m==0)k=max(k,0.);}
 else if(m==4){c=vec3(1.,.62,.16);float o=.55+.45*sin(t*7.);k=max(ink(sBox(p-vec2(0.,.08),vec2(.045,.20),.04),w),ink(length(p-vec2(0.,-.27))-.055,w))*o;k=max(k,ink(abs(sBox(p,vec2(uAsp*.44,.43),.12))-.014,w)*.6);}
 else if(m==5){float L=clamp(b.z,0.,1.);c=mix(vec3(1.,.45,.15),vec3(.35,1.,.62),smoothstep(.15,.5,L));vec2 h=vec2(min(uAsp*.36,.62),.24);k=ink(abs(sBox(p,h,.07))-.018,w);k=max(k,ink(sBox(p-vec2(h.x+.05,0.),vec2(.022,.08),.02),w));float x=(p.x+h.x-.05)/(2.*h.x-.10);float fl=step(0.,x)*step(x,L)*ink(abs(p.y)-h.y+.055,w);fl*=smoothstep(.02,.05,abs(fract(x*6.)-.5)*1.0+.02)*.0+1.;k=max(k,fl*(.55+.25*sin(x*9.-t*3.)));}
 else if(m==6){c=vec3(.45,1.,.75);float s=p.x*2.2-t*1.1;float a=abs(fract(s+abs(p.y)*1.7)-.5);k=ink(a-.13,w*2.2)*ink(abs(p.y)-.27,w)*ink(abs(p.x)-uAsp*.42,w);}
 else if(m==7){c=vec3(.35,1.,.66);float x=p.x/uAsp;float s=fract(x*1.-t*.25);float y=.20*exp(-pow((s-.5)*22.,2.))-.10*exp(-pow((s-.56)*26.,2.))+.012*sin(s*40.);k=ink(abs(p.y-y+.06)-.014-fwidth(y)*.4,w)*.9;k=max(k,ink(sBox(p-vec2(0.,-.36),vec2(uAsp*.40,.014),.01),w)*.35);}
 else{c=vec3(1.,.28,.18);float n=fract(sin(floor(p.x*26.)*12.9+floor(t*11.)*78.2)*43758.5);k=ink(abs(p.y-(n-.5)*.34*step(.55,fract(t*.7+n*.2)))-.018,w)*.9;k=max(k,ink(abs(sBox(p,vec2(uAsp*.44,.43),.06))-.014,w)*(.4+.6*step(.5,fract(t*1.3))));}
 /* the fine grid of the light dots, seen only from close by */vec2 e=fract(uv*vec2(uAsp,1.)*64.)-.5;float gr=smoothstep(.52,.22,max(abs(e.x),abs(e.y)));gr=mix(gr,.62,smoothstep(.15,.6,fwidth(uv.y)*64.));return r+c*k*(.45+.9*gr)*2.1;}
`;
interface Row { f: number; g: number; m: THREE.Matrix4 }
export class BotDraw {
  group = new THREE.Group(); ready = false; count = 0; tris = 0; private p: Promise<void> | null = null; private im: THREE.InstancedMesh[][] = []; private B: Float32Array[][] = []; private C: Float32Array[][] = []; private n: number[][] = []; private rows = 0; private cap = [26, 60, 90];
  private data = new Float32Array(NJ * 3 * ROWS * 4); private tex = new THREE.DataTexture(this.data, NJ * 3, ROWS, THREE.RGBAFormat, THREE.FloatType); board: { value: THREE.Texture | null } = { value: null }; private W = new Float64Array(NJ * 12);
  load() { return this.p ||= this.build().catch(e => { this.p = null; throw e; }); }
  private async build() {
    const M = await model('hel_bots', {}); this.tex.minFilter = this.tex.magFilter = THREE.NearestFilter; this.tex.needsUpdate = true;
    FAM.forEach((nm, f) => {
      const u: any = { uJoint: { value: this.tex }, uBoard: this.board, uAsp: { value: ASP[f] } }; const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .5, metalness: 1 });
      patch(m, { dust: false, uniforms: u, vertPars: VP, vert: 'vTn=aTint;vBn=aBone;vUvB=vec2(aUv.x,1.-aUv.y);vBot=iBot;vCol=iCol;transformed=moved(position);', fragPars: FP, frag: 'bRough=vBn.y;bMetal=vBn.z;bKind=floor(vBn.w*255./32.+.5);diffuseColor.rgb=bKind>.5?vec3(.01):vTn.rgb*vTn.rgb*mix(.45,1.,vTn.a);' } as any);
      const F = m.onBeforeCompile, k = m.customProgramCacheKey(); m.customProgramCacheKey = () => k + '|bot'; m.onBeforeCompile = (s, r) => { F.call(m, s, r); s.vertexShader = s.vertexShader.replace('#include <beginnormal_vertex>', 'joint();vec3 objectNormal=normalize(vec3(dot(jk0.xyz,normal),dot(jk1.xyz,normal),dot(jk2.xyz,normal))+1e-6);');
        s.fragmentShader = s.fragmentShader.replace('#include <roughnessmap_fragment>', 'float roughnessFactor=bKind>2.5&&bKind<4.5?.10:max(.04,bRough);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=bMetal;').replace('#include <emissivemap_fragment>', 'if(bKind>4.5)totalEmissiveRadiance=vTn.rgb*vTn.rgb*2.6;else if(bKind>3.5)totalEmissiveRadiance=texture2D(uBoard,vUvB).rgb*1.5;else if(bKind>2.5)totalEmissiveRadiance=face(vUvB,vBot);else if(bKind>1.5)totalEmissiveRadiance=vec3(.90,.96,1.)*5.;else if(bKind>.5)totalEmissiveRadiance=vCol.rgb*vCol.a;').replace('#include <aomap_fragment>', '#include <aomap_fragment>\nreflectedLight.indirectDiffuse*=vTn.a;reflectedLight.indirectSpecular*=mix(vTn.a,1.,.25);'); };
      const dm = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking }); dm.onBeforeCompile = s => { Object.assign(s.uniforms, u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + VP.replace(/varying[^;]*;|flat varying[^;]*;/g, '')).replace('#include <begin_vertex>', 'joint();vec3 transformed=moved(position);'); }; dm.customProgramCacheKey = () => 'botdepth';
      this.im.push([]); this.B.push([]); this.C.push([]); this.n.push([0, 0, 0]); for (let g = 0; g < 3; g++) {
        const src = find(M.nodes[`${nm}_${g}`]), S = src.geometry, G = new THREE.BufferGeometry(); G.setIndex(S.index); G.setAttribute('position', S.attributes.position); G.setAttribute('normal', S.attributes.normal); G.setAttribute('aUv', S.attributes.uv || new THREE.BufferAttribute(new Float32Array(S.attributes.position.count * 2), 2)); G.setAttribute('aTint', S.attributes.aBake || S.attributes.color); G.setAttribute('aBone', S.attributes.aBake1 || S.attributes.color_1);
        const c = this.cap[g], a = new Float32Array(c * 4), l = new Float32Array(c * 4), ia = new THREE.InstancedBufferAttribute(a, 4), il = new THREE.InstancedBufferAttribute(l, 4); ia.setUsage(THREE.DynamicDrawUsage); il.setUsage(THREE.DynamicDrawUsage); G.setAttribute('iBot', ia); G.setAttribute('iCol', il); const o = new THREE.InstancedMesh(G, m, c); o.instanceMatrix.setUsage(THREE.DynamicDrawUsage); o.count = 0; o.visible = false; o.frustumCulled = false; o.castShadow = g < 2; o.receiveShadow = true; o.customDepthMaterial = dm; this.group.add(o); this.im[f].push(o); this.B[f].push(a); this.C[f].push(l);
      }
    }); this.ready = true;
  }
  begin() { for (const n of this.n) n[0] = n[1] = n[2] = 0; this.rows = 0; }
  /** the joints of one robot turned as q says (off: parts that are not there); world: 12 numbers for each joint, rows of the matrix */
  bend(f: number, q: ArrayLike<number>, off?: Uint8Array | null, W: Float64Array | Float32Array = this.W) {
    const L = JOINTS[f]; for (let i = 0; i < L.length; i++) { const j = L[i], x = j.o[0], y = j.o[2], z = -j.o[1], o = i * 12; let a = 1, b = 0, c = 0, d = 0, e = 1, g = 0, h = 0, k = 0, l = 1, tx = 0, ty = 0, tz = 0; const v = q[i] || 0;
      switch (j.a) { case 'x': { const C = Math.cos(v), S = Math.sin(v); e = C; g = -S; k = S; l = C; break; } case 'y': { /* about -z */ const C = Math.cos(v), S = -Math.sin(v); a = C; b = -S; d = S; e = C; break; } case 'z': { const C = Math.cos(v), S = Math.sin(v); a = C; c = S; h = -S; l = C; break; } case 'tx': tx = v; break; case 'ty': tz = -v; break; case 'tz': ty = v; break; case 'sz': e = v; break; }
      tx += x - (a * x + b * y + c * z); ty += y - (d * x + e * y + g * z); tz += z - (h * x + k * y + l * z);
      if (j.p < 0) { W[o] = a; W[o + 1] = b; W[o + 2] = c; W[o + 3] = tx; W[o + 4] = d; W[o + 5] = e; W[o + 6] = g; W[o + 7] = ty; W[o + 8] = h; W[o + 9] = k; W[o + 10] = l; W[o + 11] = tz; } else { const P = j.p * 12; for (let r = 0; r < 3; r++) { const A = W[P + r * 4], B = W[P + r * 4 + 1], C = W[P + r * 4 + 2], D = W[P + r * 4 + 3], s = o + r * 4; W[s] = A * a + B * d + C * h; W[s + 1] = A * b + B * e + C * k; W[s + 2] = A * c + B * g + C * l; W[s + 3] = A * tx + B * ty + C * tz + D; } } }
    /* what is not there shrinks to a point; what hangs on it stays */ if (off) for (let i = 0; i < L.length; i++) if (off[i]) for (let r = 0; r < 3; r++) W[i * 12 + r * 4] = W[i * 12 + r * 4 + 1] = W[i * 12 + r * 4 + 2] = 0; return W;
  }
  /** where a place of the resting robot (Blender's axes) is now that its joints are turned: joint i, in the axes of the robot */
  at(f: number, q: ArrayLike<number>, i: number, x: number, y: number, z: number, o: THREE.Vector3) { const W = this.bend(f, q), k = i * 12, X = x, Y = z, Z = -y; return o.set(W[k] * X + W[k + 1] * Y + W[k + 2] * Z + W[k + 3], W[k + 4] * X + W[k + 5] * Y + W[k + 6] * Z + W[k + 7], W[k + 8] * X + W[k + 9] * Y + W[k + 10] * Z + W[k + 11]); }
  put(f: number, g: number, m: THREE.Matrix4, q: ArrayLike<number>, off: Uint8Array | null, col: THREE.Color, glow: number, mood: number, val: number, seed: number) {
    if (this.rows >= ROWS) return; const n = this.n[f]; while (g < 2 && n[g] >= this.cap[g]) g++; if (n[g] >= this.cap[g]) return; const i = n[g]++, r = this.rows++; const W = this.bend(f, q, off), D = this.data, L = JOINTS[f].length * 12, o = r * NJ * 12; for (let k = 0; k < L; k++) D[o + k] = W[k]; m.toArray(this.im[f][g].instanceMatrix.array as any, i * 16); const B = this.B[f][g], C = this.C[f][g], j = i * 4; B[j] = r; B[j + 1] = mood; B[j + 2] = val; B[j + 3] = seed; C[j] = col.r; C[j + 1] = col.g; C[j + 2] = col.b; C[j + 3] = glow;
  }
  end() { this.count = this.rows; this.tris = 0; if (this.rows) { this.tex.needsUpdate = true; } this.im.forEach((q, f) => q.forEach((o, g) => { const n = this.n[f][g]; o.count = n; o.visible = n > 0; if (!n) return; this.tris += n * o.geometry.index!.count / 3; for (const a of [o.instanceMatrix, o.geometry.attributes.iBot, o.geometry.attributes.iCol] as THREE.InstancedBufferAttribute[]) { a.clearUpdateRanges(); a.addUpdateRange(0, n * a.itemSize); a.needsUpdate = true; } })); }
}
const find = (o: THREE.Object3D): THREE.Mesh => { let r: THREE.Mesh | null = null; o.traverse(c => { if (!r && (c as THREE.Mesh).isMesh) r = c as THREE.Mesh; }); return r!; }; void (0 as unknown as Row);
/* ------------------------------------------------------------------ dirt, water and the tracks of the brushes */
/** Flat things on the ground: dust, spilt coffee, leaves and paper, wet stone. Each has a kind (0 dust, 1 spill, 2 litter, 3 wet), an amount and a wetness */
export class Marks {
  mesh: THREE.InstancedMesh; private a: Float32Array; private n = 0; constructor(private cap = 420) {
    const G = new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2); this.a = new Float32Array(cap * 4); const ia = new THREE.InstancedBufferAttribute(this.a, 4); ia.setUsage(THREE.DynamicDrawUsage); G.setAttribute('iMark', ia); const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .8, metalness: 0, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -30 });
    patch(m, { dust: false, vertPars: 'attribute vec4 iMark;varying vec2 vMq;varying vec2 vMg;flat varying vec4 vMk;', vert: 'vMq=position.xz*2.;vMk=iMark;{vec4 g=instanceMatrix*vec4(position,1.);vMg=vec2(atan(g.x,g.z)*4600.,g.y);}', fragPars: `varying vec2 vMq;varying vec2 vMg;flat varying vec4 vMk;float mRough;float mh(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}float mn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mh(i),mh(i+vec2(1,0)),f.x),mix(mh(i+vec2(0,1)),mh(i+1.),f.x),f.y);}`,
      frag: `{int kd=int(vMk.x+.5);float am=vMk.y,wt=vMk.z,sd=vMk.w*37.;vec2 p=vMq;float r=length(p),f=mn(p*2.2+sd)*.6+mn(p*5.3+sd)*.4;vec3 C=vec3(.0);float A=0.;mRough=.85;
if(kd==0){float a=(1.-smoothstep(.25,1.,r+f*.55-.2));A=a*(.30+.5*mn(p*17.+sd)*mn(p*41.+sd)*2.)*am*.62;C=mix(vec3(.16,.13,.10),vec3(.30,.25,.18),mn(p*9.+sd));}
else if(kd==1){float a=atan(p.y,p.x),e=.50+.16*sin(a*3.+sd)+.09*sin(a*7.+sd*2.)+.12*mn(vec2(cos(a),sin(a))*1.7+sd);float b=(1.-smoothstep(e-.03,e,r));vec2 q=p-vec2(.62*cos(sd),.62*sin(sd));b=max(b,(1.-smoothstep(.08,.10,length(q))));q=p-vec2(.74*cos(sd+.6),.70*sin(sd+.6));b=max(b,(1.-smoothstep(.04,.055,length(q))));A=b*am*(.74+.2*smoothstep(e-.12,e,r));C=vec3(.050,.022,.010);mRough=.10;}
else if(kd==2){for(int i=0;i<7;i++){float k=float(i);vec2 c=vec2(mh(vec2(k,sd)),mh(vec2(sd,k+3.)))*1.5-.75;float an=mh(vec2(k+7.,sd))*6.28,s=sin(an),co=cos(an);vec2 q=mat2(co,-s,s,co)*(p-c);bool lf=mh(vec2(k+1.7,sd))<.55;float d=lf?length(vec2(q.x*2.1,q.y))-.125*(1.-.4*q.y*q.y*60.):max(abs(q.x)-.105,abs(q.y)-.072);float b=step(k+.5,am*7.5)*(1.-smoothstep(-.006,.006,d));C=mix(C,lf?mix(vec3(.45,.22,.03),vec3(.30,.32,.05),mh(vec2(k,1.)))*(.7+.5*step(.0,q.x)):vec3(.74,.72,.66)*(.8+.2*step(0.,q.x+q.y)),b);A=max(A,b*.96);}}
else{vec2 q=abs(p);float b=1.-smoothstep(.70+.14*f,.98,q.y);A=b*wt*(.36+.10*mn(vMg*2.));C=vec3(.035,.038,.040);mRough=.07+.2*(1.-wt);}
if(kd<3&&wt>0.){A=max(A,wt*.34*(1.-smoothstep(.62,1.,r+f*.2-.1)));mRough=mix(mRough,.08,wt);}diffuseColor=vec4(C,A);if(A<.004)discard;}` } as any);
    const F = m.onBeforeCompile, k = m.customProgramCacheKey(); m.customProgramCacheKey = () => k + '|mark'; m.onBeforeCompile = (s, r) => { F.call(m, s, r); s.fragmentShader = s.fragmentShader.replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mRough;'); };
    this.mesh = new THREE.InstancedMesh(G, m, cap); this.mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage); this.mesh.frustumCulled = false; this.mesh.renderOrder = -5; this.mesh.count = 0; this.mesh.receiveShadow = true;
  }
  begin() { this.n = 0; } put(m: THREE.Matrix4, kind: number, amount: number, wet: number, seed: number) { if (this.n >= this.cap) return; const i = this.n++; m.toArray(this.mesh.instanceMatrix.array as any, i * 16); this.a.set([kind, amount, wet, seed], i * 4); }
  end() { const o = this.mesh; o.count = this.n; o.visible = this.n > 0; if (!this.n) return; for (const a of [o.instanceMatrix, o.geometry.attributes.iMark] as THREE.InstancedBufferAttribute[]) { a.clearUpdateRanges(); a.addUpdateRange(0, this.n * a.itemSize); a.needsUpdate = true; } }
}
/** The dark under things that stand on the ground: what a shadow map of a whole street is too coarse for. Each: a rounded shape as long and wide as the foot, softest at its rim */
export class Contact {
  mesh: THREE.InstancedMesh; private a: Float32Array; private n = 0; constructor(private cap = 520) {
    const G = new THREE.PlaneGeometry(2, 2).rotateX(-Math.PI / 2); this.a = new Float32Array(cap * 2); const ia = new THREE.InstancedBufferAttribute(this.a, 2); ia.setUsage(THREE.DynamicDrawUsage); G.setAttribute('iC', ia); const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -40, blending: THREE.CustomBlending, blendSrc: THREE.ZeroFactor, blendDst: THREE.SrcColorFactor, vertexShader: 'attribute vec2 iC;varying vec2 q;flat varying vec2 c;void main(){q=position.xz;c=iC;gl_Position=projectionMatrix*viewMatrix*modelMatrix*instanceMatrix*vec4(position,1.);}', fragmentShader: 'varying vec2 q;flat varying vec2 c;void main(){vec2 a=pow(abs(q),vec2(c.y));float r=pow(a.x+a.y,1./c.y);float k=c.x*(1.-smoothstep(.50,1.,r));gl_FragColor=vec4(vec3(1.-k),1.);}' });
    this.mesh = new THREE.InstancedMesh(G, m, cap); this.mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage); this.mesh.frustumCulled = false; this.mesh.renderOrder = -4; this.mesh.count = 0;
  }
  begin() { this.n = 0; } /** m: place on the ground, x ahead; half length and half width of the dark; how dark; 2 round … 5 square */ put(m: THREE.Matrix4, l: number, w: number, k: number, p: number) { if (this.n >= this.cap) return; const i = this.n++, A = this.mesh.instanceMatrix.array, e = m.elements, o = i * 16; for (let j = 0; j < 16; j++) A[o + j] = e[j] * (j < 3 ? l : j > 7 && j < 11 ? w : 1); this.a[i * 2] = k; this.a[i * 2 + 1] = p; }
  end() { const o = this.mesh; o.count = this.n; o.visible = this.n > 0; if (!this.n) return; for (const a of [o.instanceMatrix, o.geometry.attributes.iC] as THREE.InstancedBufferAttribute[]) { a.clearUpdateRanges(); a.addUpdateRange(0, this.n * a.itemSize); a.needsUpdate = true; } }
}
