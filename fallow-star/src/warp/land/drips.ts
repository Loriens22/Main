import * as THREE from 'three';
import { G, profile } from '../../core/globals';
import { voice } from '../../deep/voice';
import type { Surface } from '../../space/surface';
import type { Kind } from './field';
/** Water that gathers on leaves and falls. Each drop starts under the edge of a crown near by, falls as fast as the world pulls it, and where it meets water a ring spreads */
type Each = (x: number, z: number, r: number, f: (k: Kind, x: number, y: number, z: number, s: number) => void) => void;
/** how many a minute fall from one of these, how far out, from how high up (shares of its size) */
const RATE: Record<string, [number, number, number]> = { glass: [34, .75, .80], horn: [16, .95, .62], spire: [14, .16, .42], root: [9, .8, .8], shell: [5, .85, .7], bell: [6, .7, .6] };
export class Drips {
  private n = profile().veg < .4 ? 40 : 90; private m: THREE.LineSegments; private P: Float32Array; private d: { x: number; y: number; z: number; v: number; to: number; w: boolean; on: boolean }[] = []; private t = 0; private src: [number, number, number, number, number][] = []; private i = 0; private g = new THREE.BufferGeometry(); private acc = 0; count = 0;
  constructor(private s: Surface, private each: Each, private level: (x: number, z: number) => number, private ring: (x: number, z: number, k: number) => void) {
    this.P = new Float32Array(this.n * 6); for (let i = 0; i < this.n; i++) this.d.push({ x: 0, y: -1e5, z: 0, v: 0, to: 0, w: false, on: false }); this.g.setAttribute('position', new THREE.BufferAttribute(this.P, 3)); const a = new Float32Array(this.n * 2); for (let i = 0; i < this.n; i++) a[i * 2 + 1] = 1; this.g.setAttribute('e', new THREE.BufferAttribute(a, 1));
    this.m = new THREE.LineSegments(this.g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, toneMapped: false, blending: THREE.AdditiveBlending, uniforms: { c: G.uDay, s: G.uFogSun }, vertexShader: 'attribute float e;varying float a;varying float b;void main(){vec4 v=modelViewMatrix*vec4(position,1.);a=smoothstep(24.,8.,-v.z)*smoothstep(.3,1.2,-v.z);b=e;gl_Position=projectionMatrix*v;}', fragmentShader: 'varying float a,b;uniform vec3 c,s;void main(){gl_FragColor=vec4((c*.5+s*.9)*a*(1.-b*.8),1.);}' })); this.m.frustumCulled = false; this.m.renderOrder = 14.1; s.root.add(this.m);
  }
  update(dt: number, cam: THREE.Vector3, near: boolean) {
    this.m.visible = near; if (!near) return; const s = this.s; if ((this.t -= dt) < 0) { this.t = 1.4; this.src.length = 0; this.each(cam.x, cam.z, 24, (k, x, y, z, sc) => { const r = RATE[k.n.split('_')[0]]; if (r && this.src.length < 60) this.src.push([x, y + k.h * sc * r[2], z, k.r * sc * r[1], r[0] / 60]); }); }
    let sum = 0; for (const q of this.src) sum += q[4]; this.acc += Math.min(sum, 30) * dt; while (this.acc > 1) { this.acc--; let u = Math.random() * sum, k = 0; while (k < this.src.length - 1 && (u -= this.src[k][4]) > 0) k++; const q = this.src[k]; if (!q) break; const e = this.d[this.i++ % this.n], a = Math.random() * 6.283, r = q[3] * (.35 + .65 * Math.random()); e.x = q[0] + Math.cos(a) * r; e.z = q[2] + Math.sin(a) * r; e.y = q[1] * 1; const h = s.height(e.x, e.z), w = this.level(e.x, e.z); e.w = w > h; e.to = Math.max(h, w); e.y = Math.max(e.to + .4, e.y - Math.random() * 1.5); e.v = 0; e.on = true; }
    const P = this.P; this.d.forEach((e, i) => { const j = i * 6; if (!e.on) { P[j + 1] = P[j + 4] = -1e5; return; } e.v = Math.min(8.6, e.v + s.g * dt); e.y -= e.v * dt; if (e.y < e.to) { e.on = false; this.count++; const d = Math.hypot(e.x - cam.x, e.z - cam.z); if (e.w && d < 18) this.ring(e.x, e.z, .7); if (d < 9 && Math.random() < .5) voice.play(e.w ? 'wd_drop' : 'wd_drip', .5 * (1 - d / 9) * (e.w ? 1 : .6)); P[j + 1] = P[j + 4] = -1e5; return; } P[j] = P[j + 3] = e.x; P[j + 2] = P[j + 5] = e.z; P[j + 1] = e.y; P[j + 4] = e.y + .03 + e.v * .022; }); (this.g.attributes.position as THREE.BufferAttribute).needsUpdate = true;
  }
  dispose() { this.g.dispose(); (this.m.material as THREE.Material).dispose(); this.m.removeFromParent(); }
}
