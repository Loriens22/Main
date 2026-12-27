import * as THREE from 'three';
import { prime, tex, patch } from '../../core/assets';
import { groundArrays } from '../../core/terrain';
import type { Kind } from './field';
import { blocky } from './blocks';
/** what every plant is told: who walks there (place, how fast), how far night has come, season, wind stir; the last few places that were touched (x, y, z, strength) */
export const FU = { uMe: { value: new THREE.Vector4(1e6, 0, 0, 0) }, uNt: { value: 0 }, uSeas: { value: .5 }, uFl: { value: 0 }, uTc: { value: Array.from({ length: 6 }, () => new THREE.Vector4(1e6, 0, 0, 0)) }, uSty: { value: 0 } };
export interface Look { /** texture stem */ t: string; cut?: number; two?: boolean; /** metres of sway at full weight */ sway?: number; /** gives way to whoever pushes through */ push?: number; /** light let through */ thru?: number; glow?: number; day?: number; rough?: number; frag?: string; frags?: string; repeat?: boolean; uni?: any; key?: string; nrm?: number; mip?: number; own?: boolean; /** for stuff with `own`: more for the vertex stage (declarations, code), slopes (may change `normal`), roughness */ vp?: string; vt?: string; nor?: string; ro?: string; }
const VP = 'attribute vec4 aF;varying vec4 vF;varying float vTch;uniform vec4 uMe,uTc[6];uniform float uFl;';
const vert = (l: Look) => `vF=aF;vTch=0.;${l.push ? 'vBk.r=mix(.5,1.,vBk.r);' : ''}{vec3 ip=instanceMatrix[3].xyz;float s2=max(dot(instanceMatrix[0].xyz,instanceMatrix[0].xyz),1e-6),k=aBake.g;
  vec3 wq=(instanceMatrix*vec4(transformed,1.)).xyz,off=vec3(0.);
  ${l.sway ? `{float ph=dot(ip.xz,vec2(.047,.061))+aF.y*5.,sc=${l.sway.toFixed(3)}*sqrt(s2)*(.35+uWind.z*1.9);float a=sin(uTime*.62+ph+wq.y*.05)*.62+sin(uTime*1.37+ph*1.7+wq.x*.11)*.30,b=sin(uTime*.9+wq.z*.16+wq.y*.21+ph)*.4+sin(uTime*2.6+position.x*1.3+position.y*.9+ph)*.12;off+=(vec3(uWind.x,0.,uWind.y)*(a+.35*uWind.w)+vec3(-uWind.y,.10,uWind.x)*b)*sc*k;}` : ''}
  ${l.push ? `{vec2 q=wq.xz-uMe.xz;float r=length(q),e=smoothstep(1.05,.12,r)*step(abs(ip.y-uMe.y),2.4)*k;off+=vec3(q/max(r,.05)*e*.42,-e*.20).xzy*${l.push.toFixed(2)};vTch=smoothstep(1.5,.1,r)*uMe.w*step(abs(ip.y-uMe.y),2.6);}` : ''}
  for(int i=0;i<6;i++){vec4 q=uTc[i];if(q.w>.01){float r=length(wq-q.xyz),R=(1.-q.w)*9.;vTch=max(vTch,q.w*q.w*exp(-pow((r-R)/(.5+R*.22),2.)));}}
  if(aF.z>0.)off.y+=sin(uTime*.21+aF.w)*aF.z;
  transformed+=(vec4(off,0.)*instanceMatrix).xyz/s2;}`;
/** dissolve between grades: a fixed grain in screen space, one grade takes the dots the other leaves */
const FADE = 'if(abs(vF.x)<.999){float ig=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))));if(vF.x>=0.?ig>vF.x:ig<-vF.x)discard;}';
export function plantMat(l: Look) {
  const S = (n: string) => `tex/${l.t}_${n}.webp`, m = new THREE.MeshStandardMaterial(l.own ? { roughness: l.rough ?? .8 } : { map: tex(S('a'), true, l.repeat !== false), normalMap: tex(S('n'), false, l.repeat !== false), roughnessMap: tex(S('o'), false, l.repeat !== false), roughness: l.rough ?? 1, metalness: 0 }); if (l.cut) m.alphaTest = l.cut; if (l.two) m.side = THREE.DoubleSide; m.normalScale.setScalar(l.nrm ?? 1);
  patch(m, { bake: 'ao', dust: false, vertPars: VP + (l.vp || ''), vert: vert(l) + (l.vt || ''), uniforms: { ...FU, ...(l.uni || {}) }, fragPars: `varying vec4 vF;varying float vTch;uniform float uNt,uSeas,uSty;float gEm=0.,gThru=0.;${l.frags || ''}`, frag: `${FADE}${l.cut ? `{vec2 q=fwidth(vMapUv)*vec2(textureSize(map,0));diffuseColor.a*=1.+clamp(log2(max(max(q.x,q.y),1.)),0.,5.)*${(l.mip ?? .10).toFixed(3)};}` : ''}${l.frag || ''}` });
  const f = m.onBeforeCompile, ck = m.customProgramCacheKey; m.onBeforeCompile = (s, r) => {
    f.call(m, s, r); let g = s.fragmentShader;
    if (!l.own) g = g.replace('#include <normal_fragment_maps>', `{vec3 mn=texture2D(normalMap,vNormalMapUv).xyz;gEm=mn.z;vec3 q=vec3(mn.xy*2.-1.,0.);q.z=sqrt(max(1.-dot(q.xy,q.xy),.04));q.xy*=normalScale;normal=normalize(tbn*q);}`);
    if (l.nor) g = g.replace('#include <normal_fragment_maps>', l.nor); if (l.ro) g = g.replace('#include <roughnessmap_fragment>', `float roughnessFactor=${l.ro};`);
    /* leaves carry their crown's roundness in their normals: the back of one is not the back of the tree */ if (l.two) g = g.replace('#include <normal_fragment_begin>', THREE.ShaderChunk.normal_fragment_begin.replace(/gl_FrontFacing \? 1\.0 : - ?1\.0/, '1.0'));
    g = g.replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
      {${l.own ? '' : `gThru=texture2D(roughnessMap,vRoughnessMapUv).b;`}float tr=gThru*vBk.b*${(l.thru ?? 0).toFixed(2)};vec3 vd=normalize(vWPos-cameraPosition);float tl=.07+.60*pow(clamp(dot(vd,uSunDir)*.5+.5,0.,1.),3.5);vec3 dc=diffuseColor.rgb;
      totalEmissiveRadiance+=dc*(uSunCol*tl*(.3+.7*vBk.r)+uDay*.55*(.4+.6*vBk.r))*tr;
      float em=gEm*(${(l.day ?? .05).toFixed(2)}+uNt*${(l.glow ?? 1).toFixed(2)});totalEmissiveRadiance+=dc*em*(.75+.35*sin(uTime*.8+vF.y*40.))+mix(dc,vec3(.35,1.,.92),.45)*vTch*(.12+.88*uNt)*(${l.push ? '1.1*vBk.g+.15' : '.10+gEm*1.8'});}`);
    s.fragmentShader = g;
  };
  m.customProgramCacheKey = () => ck.call(m) + 'pl' + JSON.stringify([l.t, l.cut, l.two, l.sway, l.push, l.thru, l.glow, l.day, l.key]); m.name = l.t; return m;
}
const WIDE = `{vec3 wp=vWPos+uOrg;float g=texture2D(map,vec2(wp.x+wp.z,wp.y)*.021).g+texture2D(map,vec2(wp.z-wp.x*.3,wp.y*.7)*.0067).g;diffuseColor.rgb*=.62+g*GAIN;diffuseColor.rgb*=.86+.28*vF.y;}`;
let mats: Record<string, THREE.Material> | null = null;
/** the skins of Lyravia's plants, by the names they have in the workshop */
export function lyraMats(layers: string[]) {
  return mats ||= {
    LYBARK: blocky(plantMat({ t: 'lybark', glow: 1.7, day: .10, frag: WIDE.replace('GAIN', '2.0'), key: 'w', nrm: 1.3 }), .42, 40),
    LYSTALK: blocky(plantMat({ t: 'lystalk', glow: 1.3, day: .05, frag: WIDE.replace('GAIN', '1.6'), key: 'w', nrm: 1.4 }), .10, 40),
    LYCAP: blocky(plantMat({ t: 'lycap', frag: WIDE.replace('GAIN', '.8'), key: 'w', nrm: 1.1 }), .42, 40),
    LYLACE: blocky(plantMat({ t: 'card_lylace', cut: .40, two: true, sway: .75, thru: 1.15, glow: .85, day: .03, repeat: false, frag: 'diffuseColor.rgb*=mix(vec3(.80,.93,.92),vec3(1.05,1.02,1.),vF.y);', key: 'l' }), 0, 44, false),
    LYLEAF: blocky(plantMat({ t: 'card_lyleaf', cut: .40, mip: .05, two: true, sway: .15, push: 1, thru: 1.2, glow: 1.5, day: .05, repeat: false, frag: '{float s=smoothstep(.2,.8,uSeas+(vF.y-.5)*.8);diffuseColor.rgb*=mix(vec3(1.04,1.,.95),vec3(.97,.90,1.10),s)*(1.08+.34*vF.y);}', key: 'f' }), 0, 34, false),
    LYROCK: blocky(plantMat({ t: 'isle', own: true, rough: .92, uni: { gA: { value: groundArrays(layers).a } }, frags: 'precision highp sampler2DArray;uniform sampler2DArray gA;', frag: `{vec3 P=(vWPos+uOrg),n=normalize(vWN+1e-5),b=pow(abs(n),vec3(4.));b/=b.x+b.y+b.z;vec3 p=P*.17,p2=P*.043;vec4 c=texture(gA,vec3(p.zy,2.))*b.x+texture(gA,vec3(p.xz,2.))*b.y+texture(gA,vec3(p.xy,2.))*b.z;vec4 c2=texture(gA,vec3(p2.zy,2.))*b.x+texture(gA,vec3(p2.xz,2.))*b.y+texture(gA,vec3(p2.xy,2.))*b.z;vec3 q=c.rgb*(.45+1.5*c2.g)*vec3(1.05,.95,.98);vec4 d=texture(gA,vec3(P.xz*.30,0.));q=mix(q,d.rgb*1.08,smoothstep(.38,.62,vBk.g+(c.a-.5)*.35));diffuseColor.rgb=q;gEm=smoothstep(.72,.95,c2.a)*(1.-vBk.g)*.35;}`, glow: 1.2, key: 'r' }), .5, 40),
    LYGEM: blocky(plantMat({ t: 'gem', own: true, rough: .10, thru: 0, glow: 1.6, day: .10, frag: `{vec3 v=normalize(cameraPosition-vWPos),n=normalize(vWN);float f=pow(1.-abs(dot(v,n)),2.);float z=vBk.b;vec3 a=vec3(.02,.20,.26),c=vec3(.30,.95,.92);diffuseColor.rgb=mix(a,c,z*z*.8+f*.35)*(.8+.4*vF.y);gEm=.15+.85*z*z+f*.4;}`, key: 'g' }), .10, 40),
  };
}
/** reads a kit made by tools/warp/lyragiants.py or lyraflora.py: NAME_0, _1, _2 and the solid NAME_c */
export async function kit(name: string, mt: Record<string, THREE.Material>, want: Record<string, Partial<Kind>>): Promise<Record<string, Kind>> {
  const g = await prime(name), by: Record<string, THREE.Mesh[]> = {}; g.updateMatrixWorld(true); g.children.forEach(c => { const L: THREE.Mesh[] = []; c.traverse(o => { if ((o as THREE.Mesh).isMesh) L.push(o as THREE.Mesh); }); by[c.name] = L; }); const out: Record<string, Kind> = {};
  for (const k in want) {
    const gr = [0, 1, 2].map(i => (by[`${k}_${i}`] || []).map(o => { const e = o.geometry; if (e.attributes.color) { e.setAttribute('aBake', e.attributes.color); e.deleteAttribute('color'); } if (e.attributes.uv1) { e.setAttribute('aLm', e.attributes.uv1); e.deleteAttribute('uv1'); } const m = new THREE.Mesh(e, mt[(o.material as THREE.Material).name] || Object.values(mt)[0]); m.name = `${k}_${i}`; return m; })); if (!gr[0].length) { console.warn('no plant', k); continue; }
    const bx = new THREE.Box3(); gr[0].forEach(m => { m.geometry.computeBoundingBox(); bx.union(m.geometry.boundingBox!); }); const c = by[k + '_c']?.map(o => o.geometry) || []; out[k] = { n: k, g: gr, d: [14, 45], r: Math.max(bx.max.x, -bx.min.x, bx.max.z, -bx.min.z), h: bx.max.y, solid: c.length ? merge(c) : null, ...want[k] };
  }
  return out;
}
export function merge(L: THREE.BufferGeometry[]) { if (L.length === 1) return L[0]; let n = 0, t = 0; for (const g of L) { n += g.attributes.position.count; t += g.index!.count; } const P = new Float32Array(n * 3), I = new Uint32Array(t); let a = 0, b = 0; for (const g of L) { const p = g.attributes.position; for (let i = 0; i < p.count; i++) { P[(a + i) * 3] = p.getX(i); P[(a + i) * 3 + 1] = p.getY(i); P[(a + i) * 3 + 2] = p.getZ(i); } for (let i = 0; i < g.index!.count; i++) I[b++] = g.index!.getX(i) + a; a += p.count; } const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.BufferAttribute(P, 3)); o.setIndex(new THREE.BufferAttribute(I, 1)); return o; }
