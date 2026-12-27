import * as THREE from 'three';
import { TRIW, tex } from '../../core/assets';
import { groundArrays } from '../../core/terrain';
import { plantMat } from './flora';
import { CI } from './cindervale';
/** The skins of Cindervale's rocks. All of them are painted with the covers of the ground itself, laid on from three sides, so that a needle is of the same stuff as the land it stands in. The near grade also has its own picture of chips and cracks. */
const TRI = (L: string, s: string) => `(texture(gA,vec3(P.zy*${s},${L}))*b.x+texture(gA,vec3(P.xz*${s},${L}))*b.y+texture(gA,vec3(P.xy*${s},${L}))*b.z)`;
const PARS = `precision highp sampler2DArray;uniform sampler2DArray gA,gP;uniform vec2 uLv;uniform vec3 uB,uBc;float gRo=.8,gCv=1.,gFa=.5;vec3 gDn=vec3(0.);
vec3 triN(vec3 P,vec3 n,vec3 b,float L){vec4 x=texture(gP,vec3(P.zy,L)),y=texture(gP,vec3(P.xz,L)),z=texture(gP,vec3(P.xy,L));gRo=x.z*b.x+y.z*b.y+z.z*b.z;gCv=x.w*b.x+y.w*b.y+z.w*b.z;vec2 a=x.xy*2.-1.,c=y.xy*2.-1.,d=z.xy*2.-1.;return vec3(0.,-a.y,a.x)*b.x+vec3(c.x,0.,-c.y)*b.y+vec3(d.x,-d.y,0.)*b.z;}`;
const FRAG = (bake: boolean) => `{vec3 P=vWPos+uOrg,n=normalize(vWN+1e-5),b;${TRIW(5)}float ds=length(vWPos-cameraPosition),sk=vBk.b;P.y+=(P.x*.11+P.z*.07);
  vec4 c=${TRI('2.', '.155')},c2=${TRI('2.', '.021')},m=${TRI('0.', '.047')};vec3 q=c.rgb*(.42+1.35*c2.g*2.2)*mix(vec3(.80,.76,.80),vec3(1.10,.94,.88),vF.y);q*=.55+1.1*m.a;
  /* within arm's reach: grain, chips and pores */ float nr=1.-smoothstep(9.,30.,ds);if(nr>0.){vec4 f=${TRI('2.', '.83')};q*=mix(1.,.30+1.5*f.a,nr*.75);gFa=f.a;}
  /* red glass has run down some of the faces and set */ float gl=smoothstep(.58,.74,c2.a+(m.a-.5)*.5)*(1.-sk);vec4 g=${TRI('1.', '.21')};q=mix(q,g.rgb*1.1,gl*.55);
  gDn=triN(P*.155,n,b,2.)*(1.-smoothstep(60.,260.,ds)*.6);if(nr>0.){float ro=gRo,cv=gCv;gDn+=triN(P*.83,n,b,2.)*.7*nr;gRo=mix(ro,ro*(.7+.6*gFa),nr);gCv=cv;}gRo=mix(gRo,.30,gl*.7);
  /* dust lies on what faces the sky */ vec4 d=texture(gA,vec3(P.xz*.21,4.));float du=smoothstep(.52,.80,vBk.g*.9+n.y*.25+(c.a-.5)*.45)*(1.-sk);q=mix(q,d.rgb*1.05,du*.86);gRo=mix(gRo,.93,du);
  /* the crust of the vents: salt and sulphur, burnt at the lips */ if(sk>.5){vec4 s=${TRI('3.', '.36')};vec3 y=mix(vec3(.70,.36,.10),vec3(.66,.56,.46),smoothstep(.30,.62,m.a+(s.a-.5)*.4));q=s.rgb*y*(.30+.62*vBk.r)*(.55+.9*c2.g*2.);q=mix(q,vec3(.16,.07,.05),smoothstep(.55,.15,vBk.r)*.7);gRo=.62;gDn=triN(P*.36,n,b,3.);}
  /* the brine has stood at its foot: black and shining below, a white line above */ float yw=vWPos.y+uOrg.y,L=yw-(abs(yw-uLv.y)<14.?uLv.y:uLv.x)+(c.a-.5)*.5;q*=mix(1.,.42,smoothstep(.75,.15,L));gRo=mix(gRo,.14,smoothstep(.55,.10,L));vec4 s=texture(gA,vec3(P.xz*.4+P.y,3.));q=mix(q,s.rgb*.75,smoothstep(.16,.05,abs(L-.72))*smoothstep(.35,.6,c2.a+.1)*.6);
  ${bake ? 'vec3 bk=texture2D(uBake,vUb).xyz;gCv*=clamp(.35+1.25*bk.z,0.,1.15);gRo=clamp(gRo+(bk.z-.5)*.35,.08,1.);' : ''}diffuseColor.rgb=q*mix(1.,gCv,.8);}`;
const NOR = (bake: boolean) => `{${bake ? `vec3 bk=texture2D(uBake,vUb).xyz;vec2 xy=bk.xy*2.-1.;vec3 q0=dFdx(-vViewPosition),q1=dFdy(-vViewPosition);vec2 s0=dFdx(vUb),s1=dFdy(vUb);vec3 a=cross(q1,normal),e=cross(normal,q0);vec3 T=a*s0.x+e*s1.x,B=a*s0.y+e*s1.y;float dt=max(dot(T,T),dot(B,B)),k=dt==0.?0.:inversesqrt(dt);normal=normalize(T*k*xy.x+B*k*xy.y+normal*sqrt(max(1.-dot(xy,xy),.04)));` : ''}vec3 wn=inverseTransformDirection(normal,viewMatrix);wn=normalize(wn+gDn*.85);normal=normalize((viewMatrix*vec4(wn,0.)).xyz);}`;
const LIT = `gEm=0.;`;
let mats: Record<string, THREE.Material> | null = null;
export function cinderMats(layers: string[]) {
  if (mats) return mats; const ar = groundArrays(layers), uni = { gA: { value: ar.a }, gP: { value: ar.p }, uLv: CI.uLv, uB: CI.uB, uBc: CI.uBc }; const bk = tex('tex/ci_bake_n.webp', false, false); bk.flipY = false;
  const rock = (bake: boolean) => second(plantMat({ t: bake ? 'cibake' : 'cirock', own: true, glow: 0, day: 0, rough: 1, uni: bake ? { ...uni, uBake: { value: bk } } : uni, frags: PARS + (bake ? 'uniform sampler2D uBake;varying vec2 vUb;' : ''), frag: FRAG(bake) + LIT, vp: bake ? 'varying vec2 vUb;' : '', vt: bake ? 'vUb=uv;' : '', nor: NOR(bake), ro: 'clamp(gRo,.07,1.)', key: bake ? 'b' : 'r' }));
  return mats = {
    CIROCK: rock(false), CIBAKE: rock(true),
    CIGEM: second(plantMat({ t: 'cigem', own: true, rough: .16, thru: .95, glow: 0, day: 0, uni, frags: PARS, frag: `{vec3 P=vWPos+uOrg,n=normalize(vWN+1e-5),b;${TRIW(5)}vec4 c=${TRI('3.', '.55')};float z=vBk.b;vec3 v=normalize(cameraPosition-vWPos);float f=pow(1.-abs(dot(v,n)),3.);diffuseColor.rgb=mix(vec3(.62,.50,.56),vec3(.95,.90,.96),z*.8+f*.3)*(.55+.55*c.g)*mix(vec3(1.,.86,.80),vec3(.92,.94,1.06),vF.y);gRo=.10+.35*(1.-c.a)*(1.-z*.6);gDn=triN(P*.55,n,b,3.)*.35;gThru=.35+.65*z;}`, nor: NOR(false), ro: 'clamp(gRo,.07,1.)', key: 'g' })),
    CIGLASS: second(plantMat({ t: 'ciglass', own: true, two: true, rough: .08, thru: .9, glow: 0, day: 0, uni, frags: PARS, frag: `{vec3 P=vWPos+uOrg,n=normalize(vWN+1e-5),b;${TRIW(5)}vec4 c=${TRI('1.', '.30')};vec3 v=normalize(cameraPosition-vWPos);float f=pow(1.-abs(dot(v,n)),2.);diffuseColor.rgb=mix(vec3(.040,.003,.004),vec3(.20,.016,.010),clamp(vBk.b*.45+f*.75+(c.a-.5)*.7,0.,1.));gRo=.06+.10*(1.-c.a);gDn=triN(P*.30,n,b,1.)*.12;gThru=(.15+.85*c.a)*(.30+.70*f)*.8;}`, nor: NOR(false), ro: 'clamp(gRo,.06,1.)', key: 'p' })),
  };
}
/** the light of the smaller sun, which throws no shadow of its own */
function second<T extends THREE.Material>(m: T) { const f = m.onBeforeCompile, ck = m.customProgramCacheKey; m.onBeforeCompile = (s, r) => { f.call(m, s, r); s.fragmentShader = s.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n{vec3 nw=inverseTransformDirection(normal,viewMatrix);totalEmissiveRadiance+=diffuseColor.rgb*uBc*max(dot(nw,uB),0.)*vBk.r*.8;}'); }; m.customProgramCacheKey = () => ck.call(m) + 's2'; return m; }
