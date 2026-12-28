import * as THREE from 'three';
import { settings } from '../core/globals';
import { PRIME, body } from '../space/bodies';
/** HELION PRIME: a fire the size of a small star's heart, and round it a broken shell of forty thousand collectors. Everything is worked out per pixel from the ray, so it stays sharp from sixty million kilometres down to the edge of the zone nobody may enter.
 *  In units of the shell's radius: the fire .11, the shell 1, smooth guide bands 1.07, and the thin containment arcs from 1.3 to 2.7. */
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), T = (1 + Math.sqrt(5)) / 2;
/** the twenty faces of the grid the collectors stand on */
const ICO = [[-1, T, 0], [1, T, 0], [-1, -T, 0], [1, -T, 0], [0, -1, T], [0, 1, T], [0, -1, -T], [0, 1, -T], [T, 0, -1], [T, 0, 1], [-T, 0, -1], [-T, 0, 1]].map(p => V(...p as [number, number, number]).normalize()), FACE = [[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8], [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9], [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1]];
const v3 = (v: THREE.Vector3) => `vec3(${v.x.toFixed(7)},${v.y.toFixed(7)},${v.z.toFixed(7)})`, arr = (n: string, L: string[], t = 'vec3') => `const ${t} ${n}[${L.length}]=${t}[${L.length}](${L.join(',')});`;
/** the lattice, also used where the shell is seen from a window of the city as a small bright coin */
export const LATTICE = `${arr('IV', ICO.map(v3))}${arr('IF', FACE.map(f => `ivec3(${f})`), 'ivec3')}${arr('IC', FACE.map(f => v3(f.reduce((a, i) => a.add(ICO[i]), V()).normalize())))}
  /* xyz: middle of the cell on the sphere, w: how far in from its edge, 0..1, and which way up it stands by the sign */
  vec4 cell(vec3 q,float N){int f=0;float m=-2.;for(int i=0;i<20;i++){float k=dot(q,IC[i]);if(k>m){m=k;f=i;}}vec3 A=IV[IF[f].x],B=IV[IF[f].y],K=IV[IF[f].z];vec3 b=vec3(dot(q,cross(B,K)),dot(q,cross(K,A)),dot(q,cross(A,B)));b/=b.x+b.y+b.z;vec3 g=b*N,i=floor(g),r=g-i;bool up=i.x+i.y+i.z>N-1.5;vec3 c=(i+(up?1./3.:2./3.))/N;if(!up)r=1.-r;return vec4(normalize(A*c.x+B*c.y+K*c.z),min(r.x,min(r.y,r.z))*3.*(up?1.:-1.));}`;
const ARCS: [number, number, number, number, number, number][] = [/* lean about x, about z, radius, from, to, brightness */[.42, .20, 1.31, .3, 3.5, 1], [.40, .22, 1.36, .5, 2.9, .5], [.47, .15, 1.58, .2, 3.7, .8], [.45, .17, 1.63, .9, 3.2, .4], [.36, .26, 1.86, .1, 2.8, .7], [.38, .24, 1.93, 1.3, 3.9, .45], [.52, .10, 2.24, .6, 3.4, .6], [.30, .30, 2.62, .9, 3.0, .7], [-.95, .5, 1.22, 3.6, 5.2, .9], [-.9, .55, 1.44, 3.9, 5.4, .5]];
const FRAG = (HASH: string, VN: string) => `precision highp float;varying vec3 rd;uniform vec3 C;uniform mat3 M;uniform float px,tm,k,fl;${HASH}${VN}${LATTICE}
  ${arr('AN', ARCS.map(a => v3(V(0, 1, 0).applyEuler(new THREE.Euler(a[0], 0, a[1])))))}${arr('AU', ARCS.map(a => v3(V(1, 0, 0).applyEuler(new THREE.Euler(a[0], 0, a[1])))))}${arr('AP', ARCS.map(a => `vec4(${a[2].toFixed(3)},${a[3].toFixed(3)},${a[4].toFixed(3)},${a[5].toFixed(3)})`), 'vec4')}
  const vec3 DEEP=vec3(.012,.070,.26),MID=vec3(.12,.36,1.),HOT=vec3(.86,.94,1.);
  vec3 haze(float m){return HOT*(2.6*exp(-m*7.5)+.42*exp(-m*3.4))+MID*(.50*exp(-m*1.9))+DEEP*(.55*exp(-m*.9));}
  float dark(vec3 c){float y=c.y+.16*(vn(c*2.6+4.)-.5);float open_=exp(-y*y/.017);return vn(c*2.05+vec3(1.7,0.,3.1))*.62+vn(c*5.3)*.26+vn(c*17.)*.12+.045*smoothstep(.2,.6,abs(c.y))-.26*open_;}
  void main(){vec3 d=normalize(rd);float L=length(C),b=dot(d,C);if(b<0.&&L>3.)discard;vec3 per=C-d*b;float m=length(per);if(m>3.1)discard;vec3 c=vec3(0.);float al=0.,p1=px*max(b,.2);
   /* across the way to the fire: two axes, so that things may run in towards it */ vec3 w=C/L,ux=normalize(cross(vec3(.12,1.,.2),w)),uy=cross(w,ux);vec2 sp=vec2(dot(per,ux),dot(per,uy));float an=atan(sp.y,sp.x);
   /* the light in the thin gas all round, never quite nothing */ float far=smoothstep(9.,26.,L);c+=(DEEP*.30*exp(-m*1.25)+MID*.022*exp(-m*1.6))*k*smoothstep(3.1,2.2,m)*mix(1.,.42,far);
   float disc=1.-m*m;if(disc>-p1*2.&&(L<1.||b>0.)){float t=b-sqrt(max(disc,0.)),cov=smoothstep(-p1*1.4,p1*1.4,disc);if(L<1.)t=b+sqrt(max(disc,0.));vec3 n=normalize(d*t-C),q=M*n;float nd=max(abs(dot(n,d)),.06),fp=t*px/nd;const float N=46.;vec4 g=cell(q,N);float w1=fp*N*1.9,e=abs(g.w);
     float det=smoothstep(1.5,.45,w1),aa=clamp(w1,.02,.5);
     /* each collector: a dark three-cornered frame, clear in the middle, with its receiver in the centre. Every second place between them is left open */
     float fr=smoothstep(.10-aa,.10+aa,e)*(1.-smoothstep(.40-aa,.40+aa,e)),dot_=smoothstep(.86-aa,.90+aa,e),lat=g.w>0.?1.-.93*max(fr,dot_*.85)-.10*smoothstep(.4,.5,e):1.-.05*step(e,.1);lat=mix(.66,lat,det);
     float dk0=dark(g.xyz),edge=dk0-.535,blk=smoothstep(-.004,.004,edge);if(w1>1.)blk=smoothstep(-.03,.03,dark(q)-.535);
     float lone=step(.985,h13(floor(g.xyz*190.)+.5))*det;lat*=1.-.9*lone;
     float limb=pow(nd,.55),rim=smoothstep(1.,.62,m);vec3 hz=haze(m)*mix(.26,1.,rim);vec3 s=hz*lat*(.55+.45*limb)*1.45;
     /* the dark sectors: plates standing on edge, one behind the other, and the light that gets through between them */
     float fa=an*34.+2.2*vn(q*4.)+m*3.,slit=smoothstep(.80,.97,vn(vec3(fa,m*7.,1.)))*smoothstep(.35,.7,vn(vec3(an*6.,m*13.,9.))),slit2=smoothstep(.86,.98,vn(vec3(an*120.,m*16.,5.)))*smoothstep(.4,.75,vn(vec3(an*9.,m*24.,2.)));float spk=smoothstep(.93,1.,h13(floor(q*230.)+7.))*smoothstep(1.4,.5,w1*230./N*.35);
     vec3 pl=DEEP*(.030+.07*vn(q*9.)*exp(-m*1.4)+.035*vn(q*41.)*det)+haze(m)*(slit*.50+slit2*.34+spk*.36)*mix(1.,.30,far)*exp(-m*.6)+MID*.10*exp(-abs(edge)*46.)*exp(-m*2.2)*(.35+.65*vn(q*60.));
     s=mix(s,pl,blk);
     /* ribs that carry the whole of it, seen as thin dark lines */ {vec4 G=cell(q,5.);float wr=fp*5.*1.9;s*=1.-.80*(1.-smoothstep(.016,.016+max(wr,.004)*1.6,abs(G.w)))*smoothstep(.5,.1,wr)*(1.-blk*.6);}
     c=mix(c,s*k,cov*.97);al=max(al,cov*.97);
     /* the fire, where the lattice lets it through */ float thr=mix(mix(.86,1.,far)*(g.w>0.?1.-.55*max(fr,dot_)*det*(1.-far):1.),.0,blk*(1.-far*.75));float rc=.1116;float zc=smoothstep(rc+p1*1.2,rc-p1*1.2,m);float gr=.86+.28*vn(vec3(sp*70.,tm*.02))*smoothstep(.02,.004,p1);c+=HOT*(zc*mix(34.,150.,far)*gr*(.72+.28*sqrt(max(0.,1.-m*m/(rc*rc))))+3.4*exp(-max(m-rc,0.)*17.)*mix(1.,.55,far))*thr*(1.+fl)*k;
     /* long rays that stand on the fire where an edge of a dark sector cuts it */ float ray=pow(vn(vec3(an*9.,2.,tm*.03)),5.)*2.4+pow(vn(vec3(an*31.,7.,tm*.05)),7.)*3.;c+=HOT*ray*exp(-m*9.)*(1.-far)*k*1.3*(1.-.6*blk);
   }
   else{/* past the edge of the shell the fire is hidden and only its glow is left */c+=MID*.16*exp(-(m-1.)*16.)*k*(1.-far*.6);}
   /* smooth guide bands close over the shell */ {const float R=1.075;float D2=R*R-m*m;if(D2>0.&&L>R){float t=b-sqrt(D2);vec3 n=(d*t-C)/R,q=M*n;for(int i=0;i<3;i++){vec3 a=i==0?normalize(vec3(.93,.30,.18)):i==1?normalize(vec3(-.35,.52,.78)):normalize(vec3(.22,.86,-.46));float y=dot(q,a),wd=i==1?.060:.085,ph=atan(dot(q,cross(a,vec3(0.,1.,.01))),dot(q,vec3(0.,1.,.01)-a*a.y)),lim=abs(ph-(i==0?.4:i==1?-1.1:2.0));lim=min(lim,6.2832-lim);float ln=i==1?.75:.55,f2=t*px/max(abs(dot(n,d)),.1),cv=(1.-smoothstep(wd-f2,wd+f2,abs(y)))*(1.-smoothstep(ln-f2,ln+f2,lim));if(cv>0.){float ed=smoothstep(wd-.006-f2,wd-.003,abs(y)),pn=smoothstep(.0,.0025+f2,abs(fract(ph*7.)-.5)*.14);vec3 k2=mix(vec3(.020,.062,.17),vec3(.10,.26,.62),pow(1.-abs(dot(n,d)),1.6))*(.75+.25*pn)*(.5+.9*exp(-m*1.1))+vec3(.55,.78,1.)*ed*.55*smoothstep(.02,.002,f2);c=mix(c,k2*k*.62,cv*.96);al=max(al,cv*.96);}}}}
   /* containment arcs: hair-thin, never closed, some of them strings of single sparks */
   for(int i=0;i<${ARCS.length};i++){vec3 nn=AN[i]*M;float dn=dot(d,nn);if(abs(dn)<1e-4)continue;float t=dot(C,nn)/dn;if(t<0.)continue;vec3 p=(d*t-C);float r=length(p),R=AP[i].x;if(abs(r-R)>.2)continue;/* behind the shell */if(m<1.&&t>b)continue;vec3 u=AU[i]*M;float a=atan(dot(p,cross(nn,u)),dot(p,u));if(a<0.)a+=6.2831853;float in_=smoothstep(AP[i].y,AP[i].y+.35,a)*smoothstep(AP[i].z,AP[i].z-.35,a);if(in_<=0.)continue;float w0=.0022,pw=t*px/max(abs(dn),.12)*mix(1.,abs(dn),.6),W=max(w0,pw*.8);float ln=exp(-pow((r-R)/W,2.))*min(1.,w0/W*2.2);
     float seg=smoothstep(.34,.60,vn(vec3(a*7.+float(i)*9.,float(i),tm*.004))),sk=smoothstep(.90,.99,vn(vec3(a*160.,floor((r-R)*46.),float(i)*3.)))*exp(-pow((r-R)/.055,2.))*smoothstep(.55,.75,vn(vec3(a*3.,float(i)*5.,1.)))*smoothstep(.02,.004,pw);c+=(vec3(.50,.72,1.)*ln*(.25+.95*seg)*AP[i].w*.85+vec3(.75,.88,1.)*sk*1.1)*in_*k*mix(1.,.35,far);}
   if(!(dot(abs(c),vec3(1.))<1e7))c=vec3(0.);gl_FragColor=vec4(c,al);}`;
export class Prime {
  mesh: THREE.Mesh; u: any;
  constructor(iP: any, iV: any, px: any, VERT: string, HASH: string, VN: string) {
    this.u = { iP, iV, px, C: { value: V() }, M: { value: new THREE.Matrix3() }, tm: { value: 0 }, k: { value: 1 }, fl: { value: 0 } };
    this.mesh = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ transparent: true, depthTest: false, depthWrite: false, toneMapped: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, uniforms: this.u, vertexShader: VERT, fragmentShader: FRAG(HASH, VN) })); this.mesh.frustumCulled = false; this.mesh.visible = false; this.mesh.renderOrder = -1e5;
  }
  /** cam: where the eye is, km from the star; frame: from those axes to the picture's */
  update(cam: THREE.Vector3, frame: THREE.Quaternion, t: number) { const u = this.u; u.C.value.copy(cam).multiplyScalar(-1 / PRIME.shell).applyQuaternion(frame); const b = body('prime'), a = t % b.rot / b.rot * Math.PI * 2; _q.copy(frame).multiply(_r.setFromAxisAngle(_y, a)).invert(); u.M.value.setFromMatrix4(_m.makeRotationFromQuaternion(_q)); u.tm.value = t % 1e5; u.k.value = 1; u.fl.value = settings.flash === false ? 0 : .06 * Math.sin(t * .7) * Math.sin(t * .23); }
}
const _q = new THREE.Quaternion(), _r = new THREE.Quaternion(), _m = new THREE.Matrix4(), _y = V(0, 1, 0);
