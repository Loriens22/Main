import * as THREE from 'three';
import type { Ctx } from './fields';
import { deepen, W } from './medium';
/** Standing water and running sap. The ground under it is measured, so it is clear at the edge and dark in the middle; the beat goes over it as a ring, and whoever drives through it leaves one */
const RIP = 8; export const RIPS = { value: Array.from({ length: RIP }, () => new THREE.Vector4(0, 0, -99, 0)) }; let ri = 0;
/** something touches the water here */
export const ripple = (x: number, z: number, k = 1) => { RIPS.value[ri].set(x, z, W.uT.value, k); ri = (ri + 1) % RIP; };
const NOI = 'float h2(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}vec3 vnd(vec2 p){vec2 i=floor(p),f=p-i,u=f*f*(3.-2.*f),du=6.*f*(1.-f);float a=h2(i),b=h2(i+vec2(1.,0.)),c=h2(i+vec2(0.,1.)),d=h2(i+vec2(1.,1.));return vec3(a+(b-a)*u.x+(c-a)*u.y+(a-b-c+d)*u.x*u.y,du*(vec2(b-a,c-a)+(a-b-c+d)*u.yx));}';
export interface PondOpt { /** what it takes out of light, per metre */ take: [number, number, number]; /** its own colour where it is deep */ deep: number; /** light of its own */ shine?: number; /** 0 still .. 1 choppy */ chop?: number; /** runs along the strip, metres a second */ run?: number; /** dust and petals that lie on it at the edge */ scum?: number; scumC?: number; /** thick, and folds like honey */ thick?: boolean; name: string; }
function water(o: PondOpt) {
  const c = new THREE.Color(o.deep), s = new THREE.Color(o.scumC ?? 0xe8d890), t = !!o.thick;
  return deepen(new THREE.MeshStandardMaterial({ color: c, roughness: t ? .16 : .07, metalness: 0, transparent: true, depthWrite: false, side: THREE.DoubleSide }), {
    key: 'pond' + (t ? 't' : ''), uniforms: { uPk: { value: new THREE.Vector3(...o.take) }, uPs: { value: new THREE.Vector4(o.chop ?? .5, o.run ?? 0, o.scum ?? 0, o.shine ?? 0) }, uPc: { value: s }, uRip: RIPS },
    vertPars: 'attribute vec3 aP;varying vec3 vP;', vert: 'vP=aP;', fragPars: `varying vec3 vP;uniform vec3 uPk,uPc;uniform vec4 uPs,uRip[${RIP}];${NOI}`,
    normal: `{vec2 q=${t ? 'vP.yz' : 'vDP.xz'};vec2 g=vec2(0.);float fd=length(vDP-cameraPosition);${t
      ? 'vec2 r=vec2(q.x,q.y*.32-uT*uPs.y*.32);vec3 a=vnd(r*.7),b=vnd(r*1.9+a.x*2.),e=vnd(r*5.1+b.yz*.6);g=(a.yz*.35+b.yz*.32+e.yz*.10)*vec2(1.,.4);'
      : 'vec3 a=vnd(q*.21+vec2(uT*.11,uT*.05)),b=vnd(q*.63-vec2(uT*.17,-uT*.13)+a.yz*.35),e=vnd(q*2.3+vec2(-uT*.31,uT*.27)+b.yz*.3),h=vnd(q*6.1+vec2(uT*.5,uT*.4));g=(a.yz*.10+b.yz*.13+e.yz*.10*exp(-fd/90.)+h.yz*.06*exp(-fd/34.))*uPs.x;'}
      for(int i=0;i<${RIP};i++){float ag=uT-uRip[i].z;if(ag>9.||ag<0.)continue;vec2 v=vDP.xz-uRip[i].xy;float r=length(v),x=r-ag*2.6;g+=v/max(r,.2)*cos(x*2.4)*exp(-x*x*.10-ag*.45)*.34*uRip[i].w/(1.+r*.06);}
      {float b=beatAt(vDP);vec2 v=normalize(vDP.xz+.01);g+=v*sin(length(vDP-vec3(0.,-1330.,0.))*1.1)*b*.22;}
      normal=normalize(normal+(viewMatrix*vec4(-g.x,0.,-g.y,0.)).xyz*(dot(vNormal,vViewPosition)>=0.?1.:-1.));}`,
    glow: `{float dp=max(0.,vP.x);vec3 vv2=normalize(vViewPosition);float cs=clamp(dot(normal,vv2),0.,1.),fr=.02+.98*pow(1.-cs,5.);bool under=cameraPosition.y<vDP.y;vec3 wn=inverseTransformDirection(normal,viewMatrix),ry=normalize(vDP-cameraPosition),rf=reflect(ry,wn);if(!under&&rf.y<0.)rf.y=-rf.y;
      vec3 sky=glowAt(rf)*1.25+washFog(vDP,rf,240.)*1.5+uAmb;float path=min(dp/max(.30,abs(ry.y)*.75+.25),60.);vec3 left=exp(-uPk*path);float a=1.-dot(left,vec3(.3,.45,.25));
      vec3 body=(diffuse*(washOn(vDP,vec3(0.,1.,0.))*.6+glowAt(vec3(0.,1.,0.))*1.6+uAmb*2.)+diffuse*uPs.w)*(1.-left);
      ${t ? '' : 'if(!under){vec2 cu=vDP.xz+ry.xz*dp*.6;float ca=texture2D(uCausT,cu*.071+uT*vec2(.017,.011)).r,cb=texture2D(uCausT,cu*mat2(.8,.6,-.6,.8)*.053-uT*vec2(.012,.016)).r,cc=min(ca,cb);body+=uPc*cc*cc*5.*washOn(vDP,vec3(0.,1.,0.))*exp(-dp*.32)*smoothstep(.1,.9,dp);}'}
      body+=diffuse*beatAt(vDP)*.55*(1.-exp(-dp*.3));
      ${t ? 'float fo=vnd(vec2(vP.y*1.1,vP.z*.30-uT*uPs.y*.30)+vnd(vP.yz*vec2(.4,.1)).yz).x;body*=.65+.75*smoothstep(.25,.9,fo);body+=diffuse*uPs.w*.8*pow(fo,3.);' : ''}
      if(under){fr=mix(.12,1.,smoothstep(.72,.60,cs));a=fr;body=diffuse*(uPs.w+.02)*(.6+.8*vnd(vDP.xz*.4+uT*.2).x);}
      float sc=0.;if(uPs.z>0.){vec2 p=${t ? 'vP.yz*vec2(1.,.6)-vec2(0.,uT*uPs.y*.6)' : 'vDP.xz+vec2(sin(uT*.05),cos(uT*.04))*2.'};float n1=vnd(p*.13).x,n2=vnd(p*1.7).x,cl=smoothstep(.10,.9,n1+uPs.z-.75+.55*exp(-dp*1.2));vec2 k=floor(p*3.2),f=fract(p*3.2)-.5;vec2 j=vec2(h2(k),h2(k+7.))-.5;float rr=length(f-j*.55);sc=cl*smoothstep(.42,.30,rr/(.35+.65*h2(k+3.)))*step(1.-cl,h2(k+11.));sc*=exp(-length(vDP-cameraPosition)/120.)*step(.02,dp);}
      vec3 su=uPc*(washOn(vDP,vec3(0.,1.,0.))*.75+glowAt(vec3(0.,1.,0.))*1.6+uAmb+reflectedLight.directDiffuse/max(diffuse,vec3(.02)));
      vec3 sp=reflectedLight.directSpecular;float al=clamp(max(a,fr)+sc,0.,1.);al*=smoothstep(0.,.10,dp);outgoingLight=mix((body*(1.-fr)+sky*fr)/max(max(a,fr),.02)+sp,su,sc);diffuseColor.a=al;}`,
  });
}
/** water in a round or oval hollow. `edge`: how far out it is drawn; where the ground is higher it is not to be seen anyway */
export function pond(C: Ctx, c: THREE.Vector3, ex: number, ez: number, yaw: number, o: PondOpt, nr = 34, na = 96) {
  const R = C.d.view.realm, p: number[] = [], q: number[] = [], I: number[] = [], cs = Math.cos(yaw), sn = Math.sin(yaw); for (let i = 0; i <= nr; i++) { const t = i / nr, r = Math.pow(t, .82); for (let j = 0; j <= na; j++) { const a = j / na * Math.PI * 2, u = Math.cos(a) * r * ex, w = Math.sin(a) * r * ez, x = u * cs + w * sn, z = -u * sn + w * cs; p.push(x, 0, z); const X = c.x + x, Z = c.z + z, d0 = R.d(X, c.y, Z), fl = d0 < 0 ? c.y + .3 : R.floor(X, c.y + .4, Z, 60) ?? c.y - 40; q.push(Math.max(-.2, c.y - fl), u, w); } }
  const k = na + 1; for (let i = 0; i < nr; i++) for (let j = 0; j < na; j++) { const a = i * k + j; if (i) I.push(a, a + 1, a + k); I.push(a + 1, a + k + 1, a + k); }
  return body(C, p, q, I, c, Math.max(ex, ez), o);
}
/** a strip that runs: `at(s,u)` gives the place, `n` lengths of `st` metres */
export function stream(C: Ctx, len: number, half: number, at: (s: number, u: number) => THREE.Vector3, o: PondOpt, st = 2.2, nu = 14) {
  const R = C.d.view.realm, p: number[] = [], q: number[] = [], I: number[] = [], n = Math.ceil(len / st), m = at(len / 2, 0); let run = 0; let last: THREE.Vector3 | null = null; for (let i = 0; i <= n; i++) { const s = i / n * len, mid = at(s, 0); if (last) run += last.distanceTo(mid); last = mid; for (let j = 0; j <= nu; j++) { const u = (j / nu * 2 - 1) * half, v = at(s, u), d0 = R.d(v.x, v.y, v.z), fl = d0 < 0 ? v.y + .3 : R.floor(v.x, v.y + .4, v.z, 60) ?? v.y - 9; p.push(v.x - m.x, v.y - m.y, v.z - m.z); q.push(Math.max(-.2, v.y - fl), u, run); } }
  const k = nu + 1; for (let i = 0; i < n; i++) for (let j = 0; j < nu; j++) { const a = i * k + j; I.push(a, a + 1, a + k, a + 1, a + k + 1, a + k); } return body(C, p, q, I, m, len / 2, o);
}
function body(C: Ctx, p: number[], q: number[], I: number[], c: THREE.Vector3, r: number, o: PondOpt) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('aP', new THREE.Float32BufferAttribute(q, 3)); g.setIndex(I); g.computeVertexNormals(); { const N = g.attributes.normal; if (N.getY(0) < 0) { const a = N.array as Float32Array; for (let i = 0; i < a.length; i++) a[i] = -a[i]; for (let i = 0; i < I.length; i += 3) { const t = I[i]; I[i] = I[i + 1]; I[i + 1] = t; } g.setIndex(I); } } const m = new THREE.Mesh(g, water(o)); m.name = o.name; m.position.copy(c); m.renderOrder = 2; m.receiveShadow = false; C.d.view.scene.add(m); C.L.items.push({ o: m, p: c.clone(), r, far: 320 }); return m; }
