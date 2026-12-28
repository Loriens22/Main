import * as THREE from 'three';
import { letGo, model, type Model } from '../core/assets';
import { clamp, damp, smooth } from '../core/globals';
import { glow, washed } from './glow';
import { W } from './state';
import { launder } from '../helion/laundry';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), _q = new THREE.Quaternion(), Z = V(0, 0, 1);
/** SOLSTICE from outside. One ring was modelled; the second is the same ring again, eighty-three metres further aft. A plain copy stands in when she is far away or only seen past a window frame */
class Shell {
  nodes: Record<string, THREE.Object3D> = {}; base = new Map<THREE.Object3D, { p: THREE.Vector3; q: THREE.Quaternion }>();
  constructor(public m: Model, root: THREE.Object3D, R: { f: { value: number }; a: { value: number }; fld: { value: number }; way: { value: number } }) {
    root.add(m.root); this.nodes = m.nodes; const two: THREE.Object3D[] = []; for (const k of ['XR', 'XRL']) { const o = m.nodes[k]; if (!o) continue; const c = o.clone(true); c.position.z += 83; o.parent!.add(c); two.push(c); m.nodes[k + '2'] = c; } root.updateWorldMatrix(true, true); void two;
    const bad = { value: 0 }; if (m.nodes.XRL) { glow(root, m.nodes.XRL, 'ring', { run: R.f, fld: R.fld, way: R.way, bad }); m.nodes.XRL2.traverse(o => { const q = o as THREE.Mesh; if (q.isMesh) q.geometry = q.geometry.clone(); }); glow(root, m.nodes.XRL2, 'ring', { run: R.a, fld: R.fld, way: R.way, bad }); }
    washed(root, m.root, R, /XRL/); launder(m.root);
    for (const [n, o] of Object.entries(m.nodes)) if (/^A_/.test(n)) this.base.set(o, { p: o.position.clone(), q: o.quaternion.clone() });
    letGo(m.root);
  }
}
export class Hull {
  root = new THREE.Group(); hi: Shell | null = null; lo: Shell | null = null; /** from kilometres away: all of her in one piece */ far: Shell | null = null; private dist = 0; R = { f: { value: 0 }, a: { value: 0 }, fld: { value: 0 }, way: { value: 0 } }; /** outer hatches and the four pairs of belly doors: 0 shut, 1 open */ hatch = [0, 0]; hatchTo = [0, 0]; belly = [0, 0, 0, 0]; bellyTo = [0, 0, 0, 0]; private fan = 0; private fw = 0; private bub: THREE.Mesh; private bu = { k: { value: 0 }, w: { value: 0 }, n: { value: 0 }, p: { value: 0 } };
  constructor() { this.root.name = 'hull'; this.bub = this.bubble(); this.root.add(this.bub); }
  /** the skin of the field: next to nothing face on, a thin bright edge where one looks along it, and slow light crawling over it like the bottom of a pool */
  private bubble() {
    const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: this.bu, vertexShader: 'varying vec3 vP,vN,vE;\n#include <common>\n#include <logdepthbuf_pars_vertex>\nvoid main(){vP=position;vec4 w=modelViewMatrix*vec4(position,1.);vN=normalMatrix*normalize(position/vec3(1.));vE=-w.xyz;gl_Position=projectionMatrix*w;\n#include <logdepthbuf_vertex>\n}',
      fragmentShader: `varying vec3 vP,vN,vE;uniform float k,w,n,p;\n#include <common>\n#include <logdepthbuf_pars_fragment>\n
vec3 h3(vec3 q){q=vec3(dot(q,vec3(127.1,311.7,74.7)),dot(q,vec3(269.5,183.3,246.1)),dot(q,vec3(113.5,271.9,124.6)));return fract(sin(q)*43758.5453);}
float cell(vec3 q){vec3 i=floor(q),f=fract(q);float a=9.,b=9.;for(int x=-1;x<2;x++)for(int y=-1;y<2;y++)for(int z=-1;z<2;z++){vec3 g=vec3(x,y,z),o=h3(i+g);o=.5+.42*sin(w*.9+6.28*o);vec3 r=g+o-f;float d=dot(r,r);if(d<a){b=a;a=d;}else if(d<b)b=d;}return sqrt(b)-sqrt(a);}
void main(){\n#include <logdepthbuf_fragment>\nfloat c=abs(dot(normalize(vN),normalize(vE)));float e=pow(1.-c,3.4);vec3 q=vP*vec3(3.1,3.1,2.4)+vec3(0.,0.,w*.8);float l=cell(q);float web=smoothstep(.13,.0,l);float fr=.5+.5*vP.z;/* bright where the rings hold it, thin at bow and stern */float hold=exp(-pow((vP.z+.21)/.10,2.))+exp(-pow((vP.z-.49)/.10,2.));float z=smoothstep(-1.02,-.55,vP.z)*smoothstep(1.02,.62,vP.z);float a=e*(.34+.5*web+.35*hold)+web*(.018+.05*hold)+hold*.014;a*=(.4+.6*z);vec3 col=mix(vec3(.16,.55,1.),vec3(.45,.95,1.),web*.6+hold*.3);col=mix(col,vec3(1.,.55,.35),n*.5*web);gl_FragColor=vec4(col*a*k*(1.+p*2.2),1.);}` });
    const o = new THREE.Mesh(new THREE.IcosahedronGeometry(1, 24), m); o.scale.set(47, 47, 118); o.position.set(0, 0, 2); o.renderOrder = 40; o.frustumCulled = false; o.visible = false; return o;
  }
  /** how much of the skin is there, how restless, how fresh the stroke */ skin(k: number, unrest: number, pulse: number) { this.bu.k.value = k; this.bu.n.value = unrest; this.bu.p.value = pulse; this.bub.visible = k > .004; const g = .80 + .20 * Math.min(1, k * 1.3) + pulse * .06; this.bub.scale.set(47 * g, 47 * g, 118 * g); }
  async loadLo() { if (!this.lo) this.lo = new Shell(await model('solstice_lo', {}), this.root, this.R); return this; }
  async loadFar() { if (!this.far) { this.far = new Shell(await model('solstice_far', {}), this.root, this.R); this.far.m.root.visible = false; } return this; }
  async loadHi() { if (!this.hi) { this.hi = new Shell(await model('solstice', {}), this.root, this.R); this.hi.m.root.visible = false; } return this; }
  /** d: how far the eye is from the nearest part of her */
  show(on: boolean, fine: boolean, d = 0) { this.root.visible = on; const far = !!this.far && !fine && d > (this.dist ? 1500 : 1750); this.dist = far ? 1 : 0; if (this.far) this.far.m.root.visible = far; if (this.hi) this.hi.m.root.visible = fine || !this.lo; if (this.lo) this.lo.m.root.visible = !far && !(this.hi && fine); }
  /** the saucer's shell runs right through the spine: from the rooms behind it nothing of it may be drawn */ disc(on: boolean) { for (const S of [this.hi, this.lo]) if (S) for (const k of ['XB', 'XBC', 'XN']) { const o = S.nodes[k]; if (o) o.visible = on; } }
  get tight() { return this.hatch.every(h => h < .004) && this.belly.every(h => h < .004); }
  update(dt: number) {
    const R = this.R; R.f.value = damp(R.f.value, W.ringF, 6, dt); R.a.value = damp(R.a.value, W.ringA, 6, dt); R.fld.value = damp(R.fld.value, W.field, 3, dt); R.way.value += dt * (.5 + 3 * R.fld.value); this.fw = damp(this.fw, W.field * 1.4 + (W.phase === 'spool' ? .5 : 0), .5, dt); this.fan += this.fw * dt; this.bu.w.value += dt * (.35 + .5 * R.fld.value);
    for (let i = 0; i < 2; i++) this.hatch[i] += clamp(this.hatchTo[i] - this.hatch[i], -dt * .34, dt * .34); for (let i = 0; i < 4; i++) this.belly[i] += clamp(this.bellyTo[i] - this.belly[i], -dt * .22, dt * .22);
    for (const S of [this.hi, this.lo]) if (S) for (const [o, b] of S.base) { const n = o.name;
      /* the hatch draws in a hand's breadth, then runs aft along the skin */ if (n.startsWith('A_xh_')) { const i = n.endsWith('p') ? 0 : 1, s = i ? 1 : -1, k = this.hatch[i], a = smooth(0, .25, k), c = smooth(.22, 1, k); o.position.copy(b.p); o.position.x -= s * .30 * a; o.position.z += 2.05 * c; }
      else if (n.startsWith('A_pd')) { const i = +n[4] - 1, s = n.endsWith('p') ? 1 : -1, k = smooth(0, 1, this.belly[i]); o.quaternion.copy(b.q).premultiply(_q.setFromAxisAngle(Z, -s * 1.72 * k)); }
      else if (n === 'A_xfan') o.quaternion.copy(b.q).premultiply(_q.setFromAxisAngle(Z, this.fan)); }
  }
}
