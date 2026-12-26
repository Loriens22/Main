import * as THREE from 'three';
import { G } from '../../core/globals';
import { patch } from '../../core/assets';
import { POOLS, pool, type Pool } from './lyramap';
import { FU } from './flora';
import type { Surface } from '../../space/surface';
/** The rainbow pools: a hand to a yard of warm, still water with a living film on it. The film lies in bands by depth, like the colours of a soap bubble, and shivers where something wades */
export class Pools {
  group = new THREE.Group(); mat: THREE.MeshPhysicalMaterial; private u = { uW: { value: Array.from({ length: 8 }, () => new THREE.Vector4(1e6, 0, 0, 0)) } }; private wi = 0; private last = new THREE.Vector3(1e9, 0, 0);
  constructor(private s: Surface) {
    const m = this.mat = new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: .07, metalness: 0, transparent: true, envMapIntensity: 1.25, specularIntensity: 1 });
    patch(m, { bake: 'none', dust: false, uniforms: { ...FU, ...this.u }, vertPars: 'attribute vec2 aD;varying vec2 vD;', vert: 'vD=aD;', fragPars: `varying vec2 vD;uniform vec4 uMe,uW[8];uniform float uNt;vec2 gR=vec2(0.);
      float ph(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}float pn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(ph(i),ph(i+vec2(1,0)),f.x),mix(ph(i+vec2(0,1)),ph(i+vec2(1,1)),f.x),f.y);}
      vec3 film(float x){vec3 c=.5+.5*cos(6.2831853*(x+vec3(.02,.36,.66)));c=mix(vec3(dot(c,vec3(.333))),c,1.25);return mix(c,c*c*(3.-2.*c),.5);}`,
      frag: `{vec2 P=(vWPos+uOrg).xz;float t=uTime;float d=vD.x,q=vD.y;for(int i=0;i<8;i++){vec4 w=uW[i];if(w.w<.01)continue;vec2 e=P-w.xy;float r=length(e),R=(1.-w.w)*w.z;float a=exp(-pow((r-R)/(.10+R*.10),2.))*w.w;gR+=e/max(r,.05)*a*cos((r-R)*18.);}
        vec2 z=vec2(pn(P*.045+t*.006),pn(P*.045+7.3-t*.005));float x=q*1.55+pn(P*.028+z*1.6)*1.5+pn(P*.062+z*2.)*.62+pn(P*.16+z*3.)*.22+pn(P*.42-t*.02)*.07+dot(gR,vec2(.25));vec3 c=film(x);float band=smoothstep(.0,.35,abs(fract(x*2.)-.5)*2.);c*=.80+.25*band;
        float tl=max(abs(fract(P.x*.5+.5*floor(P.y*1.0))-.5),abs(fract(P.y*1.0)-.5)*.5);c*=mix(1.,.93+.14*ph(floor(vec2(P.x*.5+.5*floor(P.y),P.y))),.5);float edge=smoothstep(1.02,.90,q);diffuseColor.rgb=mix(vec3(.75,.85,.84),c,.92)*.54;diffuseColor.a=mix(.0,mix(.72,.93,smoothstep(.0,.45,d)),smoothstep(.0,.055,d))*edge;float foam=smoothstep(.07,.02,d)*smoothstep(.35,.75,pn(P*3.));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.,.96,.94),foam*.45);}` });
    const f = m.onBeforeCompile, ck = m.customProgramCacheKey; m.onBeforeCompile = (s, r) => { f.call(m, s, r); s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_maps>', `{vec2 P=(vWPos+uOrg).xz;float t=uTime;vec2 g=vec2(pn(P*2.1+t*.20)-pn(P*2.1+vec2(.35,0.)+t*.20),pn(P*2.1+5.-t*.17)-pn(P*2.1+5.+vec2(0.,.35)-t*.17))*.030+gR*.22;vec3 wn=normalize(vec3(g.x,1.,g.y));normal=normalize((viewMatrix*vec4(wn,0.)).xyz);}`).replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\ntotalEmissiveRadiance+=diffuseColor.rgb*(uNt*.25+.02+length(gR)*uNt*1.2);`); }; m.customProgramCacheKey = () => ck.call(m) + 'pool';
    for (const p of POOLS) this.group.add(this.sheet(p)); s.root.add(this.group);
  }
  private sheet(p: Pool) { this.s.height(p.x, p.z); const nr = 30, na = 96, P: number[] = [], D: number[] = [], I: number[] = [], c = Math.cos(p.rot), n = Math.sin(p.rot), y = p.y - this.s.base; void c; void n;
    for (let i = 0; i <= nr; i++) for (let j = 0; j <= na; j++) { const a = j / na * Math.PI * 2, r = (i / nr) ** .8 * 1.46; const u = Math.cos(a) * r * p.a, v = Math.sin(a) * r * p.b, x = p.x + u * c - v * n, z = p.z + u * n + v * c; P.push(x - p.x, 0, z - p.z); D.push(Math.max(0, y - this.s.height(x, z)), pool(x, z)[1]); if (i < nr && j < na) { const k = i * (na + 1) + j; I.push(k, k + 1, k + na + 1, k + 1, k + na + 2, k + na + 1); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('aD', new THREE.Float32BufferAttribute(D, 2)); g.setAttribute('normal', new THREE.Float32BufferAttribute(P.map((_, i) => i % 3 === 1 ? 1 : 0), 3)); g.setIndex(I); const m = new THREE.Mesh(g, this.mat); m.position.set(p.x, y, p.z); m.renderOrder = 4; m.receiveShadow = true; m.name = 'pool ' + p.n; return m; }
  /** rings spread from here; reach in metres */
  ring(x: number, z: number, reach = 4) { this.u.uW.value[this.wi++ % 8].set(x, z, reach, 1); }
  update(dt: number, p: THREE.Vector3, wade: boolean) { for (const w of this.u.uW.value) if (w.w > 0) w.w = Math.max(0, w.w - dt * .55); if (wade && this.last.distanceTo(p) > .7) { this.last.copy(p); this.ring(p.x, p.z, 3.4); } }
  /** height of the water over this place, or -1e9 */
  level(x: number, z: number) { const [p, q] = pool(x, z); return p && q < 1.02 ? p.y - this.s.base : -1e9; }
  dispose() { this.group.traverse(o => { const m = o as THREE.Mesh; if (m.isMesh) m.geometry.dispose(); }); this.mat.dispose(); this.group.removeFromParent(); }
}
void G;
