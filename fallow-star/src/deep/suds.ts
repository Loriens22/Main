import * as THREE from 'three';
import type { Dive } from './dive';
import { W, PARS, OV, OVER } from './medium';
import { profile, damp } from '../core/globals';
import { jet } from './land_jupiter';
import { voice } from './voice';
/** Soap bubbles off the Copper, some of them the size of a house. Colours of a real film: it drains downwards, so it is thinnest and darkest on top just before it goes */
const V3 = THREE.Vector3, V = (x = 0, y = 0, z = 0) => new V3(x, y, z), _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _s = V(), _p = V(), TAU = Math.PI * 2;
interface Bub { p: THREE.Vector3; r: number; v: number; s: number; age: number; life: number; push: THREE.Vector3; hit: number; gone: number; }
export class Suds {
  all: Bub[] = []; m: THREE.InstancedMesh; private a: THREE.InstancedBufferAttribute; popped = 0; private mat: THREE.ShaderMaterial;
  constructor(public d: Dive, public from: THREE.Vector3) {
    const n = profile().msaa === 0 ? 44 : 96, g = new THREE.SphereGeometry(1, 44, 30); this.a = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4); this.a.setUsage(THREE.DynamicDrawUsage); g.setAttribute('q', this.a);
    this.mat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, depthTest: false, side: THREE.DoubleSide, toneMapped: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, uniforms: { ...W, ...OV }, vertexShader: /*glsl*/`attribute vec4 q;/* seed, age 0..1, wobble, unused */uniform float uT;varying vec3 vN,vW,vO;varying vec4 vQ;
      float w(vec3 n){float t=uT*(1.6/(.6+.10*length(instanceMatrix[0].xyz)))+q.x*9.;return (.030+q.z*.16)*((3.*n.y*n.y-1.)*.5*sin(t*2.1)+(n.x*n.x-n.z*n.z)*.7*sin(t*1.7+2.)+n.x*n.y*1.1*sin(t*2.6+q.x)+(5.*n.z*n.z*n.z-3.*n.z)*.28*sin(t*3.7+1.));}
      void main(){vec3 n=normalize(position);float f=w(n);vec3 a=normalize(cross(n,abs(n.y)<.9?vec3(0.,1.,0.):vec3(1.,0.,0.))),b=cross(n,a);float e=.06;vec3 p0=n*(1.+f),pa=normalize(n+a*e),pb=normalize(n+b*e);vec3 pA=pa*(1.+w(pa)),pB=pb*(1.+w(pb));vec3 N=normalize(cross(pA-p0,pB-p0));if(dot(N,n)<0.)N=-N;vO=n;vN=normalize(mat3(instanceMatrix)*N);vec4 W4=modelMatrix*instanceMatrix*vec4(p0,1.);vW=W4.xyz;vQ=q;gl_Position=projectionMatrix*viewMatrix*W4;}`,
      fragmentShader: OVER + /*glsl*/`varying vec3 vN,vW,vO;varying vec4 vQ;${PARS}
      float vh(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
      float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(vh(i),vh(i+vec3(1,0,0)),f.x),mix(vh(i+vec3(0,1,0)),vh(i+vec3(1,1,0)),f.x),f.y),mix(mix(vh(i+vec3(0,0,1)),vh(i+vec3(1,0,1)),f.x),mix(vh(i+vec3(0,1,1)),vh(i+vec3(1,1,1)),f.x),f.y),f.z);}
      void main(){vec3 v=normalize(vW-cameraPosition);float L=length(vW-cameraPosition);vec3 n=normalize(vN);bool back=dot(n,v)>0.;if(back)n=-n;float c=clamp(-dot(n,v),0.,1.);
        /* how thick the film is here, in nanometres: draining, with threads of thick stuff rising through it */
        vec3 o=vO*2.1+vec3(vQ.x*17.);float t=uT*.10;vec3 k=o+vec3(vn(o*1.3+t),vn(o*1.3+7.-t),vn(o*1.3+13.+t))*2.2;float m=vn(k*1.4)*.6+vn(k*3.3+3.)*.28+vn(k*7.1)*.12;float th=mix(640.,60.,smoothstep(-1.15,1.05+.35*(1.-vQ.y),vO.y+(m-.5)*.75))*(1.15-.55*vQ.y)+(m-.5)*250.;th=max(th,8.);
        float ct=sqrt(1.-(1.-c*c)/(1.33*1.33));vec3 ph=12.566*1.33*th*ct/vec3(630.,532.,460.);vec3 I=.5-.5*cos(ph);/* light is not one colour: thick films wash out */I=mix(vec3(.5),I,exp(-th*th*.0000016));
        float F0=.02+.98*pow(1.-c,5.);float F=min(1.,4.*F0*(1.-F0)*1.05);vec3 r=reflect(v,n);vec3 sk=airAt(r)*1.15;float s=max(dot(r,uSunW),0.);float dp=max(0.,uSurf-vW.y);vec3 sun=uAirSun*(pow(s,2600.)*95.+pow(s,240.)*2.6);vec3 col=(sk*1.6+sun)*I*F*(back?.75:1.)+sk*F*.10;
        /* the sun through the far wall, upside down and small */float a=clamp(F*dot(I,vec3(.33))*.55+pow(1.-c,7.)*.35,0.,.92);col=col*exp(-uKc*L)+airAt(v)*(1.-exp(-uKc*L))*a;float g=over(1.5)*smoothstep(1.,4.,L);gl_FragColor=vec4(col*g,a*g);if(!(dot(gl_FragColor,vec4(1.))<4e3))discard;}` });
    this.m = new THREE.InstancedMesh(g, this.mat, n); this.m.frustumCulled = false; this.m.renderOrder = 38; d.view.thin(this.m); for (let i = 0; i < n; i++) { const b = this.make(i); b.age = b.life * Math.random(); b.p.y += b.v * b.age * .9; this.drift(b, b.age * .4); this.all.push(b); }
  }
  private make(i: number): Bub { const big = i % 9 === 0, r = big ? 7 + 9 * Math.random() : .6 + 4.2 * Math.random() ** 2, a = Math.random() * TAU, q = Math.sqrt(Math.random()) * 270; return { p: V(this.from.x + Math.cos(a) * q, this.from.y + 8 + r, this.from.z + Math.sin(a) * q), r, v: 5.5 + 5 * Math.random() - (big ? 1.5 : 0), s: Math.random(), age: 0, life: 190 + 230 * Math.random(), push: V(), hit: 0, gone: 0 }; }
  private drift(b: Bub, t: number) { b.p.x += jet(b.p.y) * .22 * t; }
  update(dt: number, eye: THREE.Vector3) {
    const c = this.d.craft, on = !this.d.docked; let near = false;
    this.all.forEach((b, i) => {
      b.age += dt; const t = this.d.time + b.s * 40; b.p.x += (jet(b.p.y) * .22 + 1.6 * Math.sin(t * .13 + b.s * 9) + b.push.x) * dt; b.p.z += (1.8 * Math.sin(t * .11 + b.s * 5) + b.push.z) * dt; b.p.y += (b.v + b.push.y) * dt; b.push.multiplyScalar(Math.exp(-dt * .9)); b.hit = damp(b.hit, 0, 1.4, dt);
      const D = b.p.distanceTo(c.p); if (on && D < b.r + c.radius + 14 && D > .1) { near = true; /* the air in front of the wing pushes it away: come slowly and it rolls aside, come fast and it goes */ const s = c.speed, u = _p.copy(b.p).sub(c.p).divideScalar(D), k = Math.max(0, 1 - (D - b.r - c.radius) / 14); b.push.addScaledVector(u, (6 + s * .8) * k * dt * 3); b.hit = Math.min(1, b.hit + dt * k * 2); if (D < b.r + c.radius * .72) this.pop(b); }
      if (b.age > b.life && !b.gone) this.pop(b, true); if (b.gone) { Object.assign(b, this.make(i)); }
      const k = Math.min(1, b.age / 7); _s.setScalar(b.r * k * k * (3 - 2 * k)); _m.compose(b.p, _q, _s); this.m.setMatrixAt(i, _m); this.a.setXYZW(i, b.s, Math.min(1, b.age / b.life), b.hit, 0);
    }); void near; void eye; this.m.instanceMatrix.needsUpdate = true; this.a.needsUpdate = true;
  }
  pop(b: Bub, old = false) { const D = b.p.distanceTo(this.d.h.e.cam.position); if (D < 700) { this.d.fx.puff({ n: Math.min(70, 14 + b.r * 6 | 0), at: b.p, r: b.r, s: 2.4 + b.r * .3, life: 1.6, size: .10 + b.r * .012, k: 4, a: .8, col: 0xe8f0f6, drag: 1.1, rise: -5 }); voice.play('pop', Math.min(1.4, .3 + b.r * .09), b.p, 160 + b.r * 26); } if (!old) { this.popped++; this.d.jobs?.event('pop', null); } b.gone = 1; }
}
