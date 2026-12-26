import * as THREE from 'three';
import { G, profile, settings, smooth } from '../../core/globals';
import { DEPTH } from '../../core/post';
import type { Surface } from '../../space/surface';
import { sites } from '../../space/sim';
/** What stands in Lyravia's sky besides clouds: the ring, a bridge of rose salt from horizon to horizon, and the curtains of the northern light. Drawn at infinity, behind the clouds */
const FAR = DEPTH.rev ? 'gl_Position.z=max(gl_Position.z,1.2e-9*gl_Position.w);' : 'gl_Position.z=min(gl_Position.z,.99999985*gl_Position.w);';
const add = { transparent: true, depthWrite: false, side: THREE.DoubleSide, toneMapped: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor };
export class Heaven {
  group = new THREE.Group(); private ring: THREE.Mesh | null = null; private veil: THREE.Mesh; private u = { sun: { value: new THREE.Vector3(0, 1, 0) }, day: { value: 1 }, nt: { value: 0 }, t: { value: 0 }, amp: { value: 1 }, hz: { value: 1 } };
  /** does this look meet the rings? The eye stands on the ground at its latitude, the rings lie over the equator */
  on(_o: THREE.Vector3, d: THREE.Vector3) { const b = this.s.b; if (!b.ring || d.y < .02) return false; const la = (sites[b.id]?.lat ?? b.site[0]) * Math.PI / 180, S = Math.sin(la), C = Math.cos(la), dn = -d.z * C + d.y * S; if (Math.abs(dn) < 1e-4) return false; const t = -S / dn; if (t <= 0) return false; const x = d.x * t, y = 1 + d.y * t, z = d.z * t, r = Math.hypot(x, y, z); return r > b.ring[0] * .985 && r < b.ring[1] * 1.015; }
  constructor(public s: Surface) {
    const b = s.b; if (b.ring) {
      const la = (sites[b.id]?.lat ?? b.site[0]) * Math.PI / 180, R = 1, N = 220, M = 1, P: number[] = [], U: number[] = [], I: number[] = [], e1 = new THREE.Vector3(1, 0, 0), e2 = new THREE.Vector3(0, Math.cos(la), Math.sin(la)), q = new THREE.Vector3();
      for (let i = 0; i <= N; i++) { const l = (i / N - .5) * 2.36; for (let j = 0; j <= M; j++) { const r = b.ring[0] + (b.ring[1] - b.ring[0]) * j / M; q.copy(e2).multiplyScalar(Math.cos(l) * r).addScaledVector(e1, Math.sin(l) * r); P.push(q.x, q.y - R, q.z); U.push(j / M, l); if (i < N && j < M) { const a = i * (M + 1) + j; I.push(a, a + 1, a + M + 1, a + 1, a + M + 2, a + M + 1); } } }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setIndex(I);
      this.ring = new THREE.Mesh(g, new THREE.ShaderMaterial({ ...add, uniforms: this.u, vertexShader: `varying vec2 v;varying vec3 p;void main(){v=uv;p=position;gl_Position=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position*1e4,1.);${FAR}}`, fragmentShader: `varying vec2 v;varying vec3 p;uniform vec3 sun;uniform float day,nt,hz;
        float h(float x){return fract(sin(x*127.1)*43758.5453);}float n(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h(i),h(i+1.),f);}
        void main(){float x=v.x,w=fwidth(x);float d=.30+.30*n(x*9.)+.25*mix(n(x*46.),.5,clamp(w*46.,0.,1.))+.22*mix(n(x*190.),.5,clamp(w*190.,0.,1.));d*=smoothstep(0.,.05+w,x)*smoothstep(1.,.94-w,x);d*=1.-.85*smoothstep(.030+w,.010,abs(x-.62));d*=1.-.7*smoothstep(.018+w,.006,abs(x-.27));
          vec3 c=mix(vec3(1.,.60,.66),vec3(.80,.70,1.),smoothstep(.2,.8,n(x*6.+2.)));c=mix(c,vec3(1.,.93,.88),smoothstep(.55,.95,n(x*23.+7.))*.7);c*=.86+.28*n(v.y*60.+x*3.)*nt;
          /* where the world stands between it and the suns the ring goes dark */ vec3 P=p+vec3(0.,1.,0.);float a=dot(P,sun);float sh=a<0.?smoothstep(.97,1.03,length(P-sun*a)):1.;vec3 r=normalize(p);float up=smoothstep(.0,.16,r.y)*(.35+.65*smoothstep(.0,.55,r.y));
          float k=mix(.95,.42,day);float A=clamp(d*1.15,0.,1.)*up*mix(.90,.52,day);gl_FragColor=vec4(c*A*(sh*mix(.62,1.75,day)+.025),A*mix(.55,.35,day)*(.25+.75*sh)*k)*hz;}` })); this.ring.renderOrder = 10.2; this.ring.frustumCulled = false; this.group.add(this.ring);
    }
    /* the curtains hang from about 240 km down to 95, and wander */
    const P: number[] = [], U: number[] = [], I: number[] = []; let o = 0; const path = [(a: number) => [-250 + a * 620, -60 - 210 * a + 70 * Math.sin(a * 5.2)], (a: number) => [-420 + a * 900, -330 - 60 * a + 60 * Math.sin(a * 6.3 + 1)], (a: number) => [260 - a * 500, 120 + 160 * a + 50 * Math.sin(a * 7)], (a: number) => [-560 + a * 1200, -560 + 70 * Math.sin(a * 5 + 2)]];
    path.forEach((f, k) => { const n = 260; for (let i = 0; i <= n; i++) { const [x, z] = f(i / n); for (let j = 0; j < 2; j++) { P.push(x, 92 + j * 165, z); U.push(i / n * 4 + k * 7, j); } if (i < n) { const a = o + i * 2; I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } } o += (n + 1) * 2; });
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setIndex(I);
    this.veil = new THREE.Mesh(g, new THREE.ShaderMaterial({ ...add, uniforms: this.u, vertexShader: `varying vec2 v;varying vec3 p;varying float e;uniform float t;void main(){v=uv;e=mod(uv.x,7.)/4.;vec3 q=position;float a=v.x*2.1+q.x*.004;q.x+=26.*sin(a*1.3+t*.021)+9.*sin(a*4.1-t*.043);q.z+=30.*sin(a+t*.017)+8.*sin(a*5.3+t*.051);q.y-=dot(q.xz,q.xz)/14200.;p=q;gl_Position=projectionMatrix*mat4(mat3(viewMatrix))*vec4(q*100.,1.);${FAR}}`, fragmentShader: `varying vec2 v;varying vec3 p;varying float e;uniform float t,nt,amp,hz;
      float h(float x){return fract(sin(x*127.1)*43758.5453);}float n(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h(i),h(i+1.),f);}
      void main(){float s=v.x*26.,y=v.y;/* rays: each its own height and its own hour */ float r=.35*n(s*2.3+t*.07)+.40*n(s*9.-t*.16)+.25*n(s*31.+t*.31);float w=n(s*.55+t*.030);float H=.34+.62*n(s*4.-t*.05);float body=exp(-y/(H*.42))*(.30+1.0*r*r*1.7)*(.15+.85*smoothstep(.22,.75,w));
        float foot=smoothstep(0.,.022,y);float edge=exp(-pow((y-.030)/.020,2.))*(.45+.55*w);vec3 lo=vec3(.10,1.,.66),mi=vec3(.16,.72,.80),hi=vec3(.62,.22,.92);vec3 c=mix(lo,mi,smoothstep(.02,.30,y));c=mix(c,hi,smoothstep(.16,.62,y));vec3 q=normalize(p);float up=smoothstep(.02,.16,q.y);
        gl_FragColor=vec4(c*(body+edge*.55)*foot*up*smoothstep(0.,.16,e)*smoothstep(1.,.84,e)*nt*amp*hz*.42,0.);}` })); this.veil.renderOrder = 10.1; this.veil.frustumCulled = false; this.group.add(this.veil); s.root.add(this.group);
  }
  update(dt: number) { const y = this.s.sky.sunDir.y, u = this.u; u.sun.value.copy(this.s.sky.sunDir); u.day.value = smooth(-.06, .16, y); u.hz.value = 1 - this.s.sky.storm; u.nt.value = smooth(-.02, -.16, y); u.t.value += settings.flash ? dt : dt * .3; this.veil.visible = u.nt.value > .01; }
  dispose() { this.group.traverse(o => { const m = o as THREE.Mesh; if (m.isMesh) { m.geometry.dispose(); (m.material as THREE.Material).dispose(); } }); this.group.removeFromParent(); }
}
/** lights adrift in the air: they keep to the walker's surroundings and come round again on the other side */
export class Motes {
  pts: THREE.Points; u = { t: { value: 0 }, c: { value: new THREE.Vector3() }, nt: { value: 0 }, px: { value: 500 }, many: { value: 1 }, sq: { value: 0 }, gy: { value: 0 } };
  constructor(private s: Surface, public L = 64) {
    const n = Math.round(1500 * Math.min(1, .55 + profile().veg * .5)), P = new Float32Array(n * 3), C = new Float32Array(n * 4), pal = [[.25, 1, .85], [.35, .9, 1], [.75, 1, 1], [.3, 1, .6], [1, .48, .42], [1, .78, .30], [1, 1, 1], [.62, .5, 1]]; let r = 7; const R = () => (r = (r * 16807) % 2147483647) / 2147483647;
    for (let i = 0; i < n; i++) { P[i * 3] = R(); P[i * 3 + 1] = R(); P[i * 3 + 2] = R(); const k = pal[Math.floor(R() ** 1.5 * pal.length)]; C[i * 4] = k[0]; C[i * 4 + 1] = k[1]; C[i * 4 + 2] = k[2]; C[i * 4 + 3] = R(); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('kol', new THREE.BufferAttribute(C, 4));
    this.pts = new THREE.Points(g, new THREE.ShaderMaterial({ ...add, uniforms: this.u, vertexShader: `attribute vec4 kol;varying vec4 k;varying float a;uniform float t,nt,px,many,gy;uniform vec3 c;void main(){float L=${this.L.toFixed(1)},H=26.;vec3 b=position*vec3(L,H,L);b+=vec3(sin(t*.23+position.z*40.)*1.4+t*.22,sin(t*.41+position.x*60.)*.9+t*.05*(position.y-.4),cos(t*.19+position.y*50.)*1.4+t*.13);vec3 o=vec3(c.x,gy+H*.36,c.z);vec3 q=mod(b-o+vec3(L,H,L)*.5,vec3(L,H,L))-vec3(L,H,L)*.5+o;vec4 m=modelViewMatrix*vec4(q,1.);gl_Position=projectionMatrix*m;float d=-m.z;float big=pow(kol.w,14.);float s=mix(.028,.085,kol.w)+big*.26;float f=smoothstep(L*.5,L*.34,length(q.xz-c.xz))*smoothstep(.35,1.6,d);float on=step(position.y*7.3-floor(position.y*7.3),many*mix(.30,1.,nt));
      gl_PointSize=clamp(s*px/max(d,.1),1.6,64.);float z=min(1.,s*px/max(d,.1)/1.6);a=f*on*z*(.45+.55*sin(t*(.7+kol.w*1.6)+kol.w*50.))*mix(.30,1.,nt);k=kol;}`, fragmentShader: `varying vec4 k;varying float a;uniform float nt,sq;void main(){if(a<.004)discard;vec2 p=gl_PointCoord*2.-1.;float r=mix(length(p),max(abs(p.x),abs(p.y)),sq);float c=mix(exp(-r*r*7.)*1.5+exp(-r*r*1.8)*.28*(1.-smoothstep(.7,1.,r)),step(r,.62)*1.1+.16*step(r,.98),sq);gl_FragColor=vec4(mix(k.rgb,vec3(1.),exp(-r*r*16.)*.6)*c*a*mix(1.5,2.3,nt),0.);}` })); this.pts.frustumCulled = false; this.pts.renderOrder = 14; s.root.add(this.pts);
  }
  update(dt: number, cam: THREE.Vector3, ground: number, nt: number, many: number) { const u = this.u, e = this.s.e; u.t.value += dt; u.c.value.copy(cam); u.nt.value = nt; u.many.value = many; u.gy.value = Math.max(ground, cam.y - 9); u.px.value = e.h / (2 * Math.tan(e.cam.fov * Math.PI / 360)); this.pts.visible = cam.y - ground < 90; }
  dispose() { this.pts.geometry.dispose(); (this.pts.material as THREE.Material).dispose(); this.pts.removeFromParent(); }
}
void G;
