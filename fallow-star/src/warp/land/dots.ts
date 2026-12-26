import * as THREE from 'three';
import { smooth } from '../../core/globals';
import { DEPTH } from '../../core/post';
import type { Surface } from '../../space/surface';
import type { Game } from '../../game/game';
import { ASTERION, posOf, sunAt, type Body } from '../../space/bodies';
/** The other worlds of Asterion as wandering lights in the sky of this one: where they really are, as bright as they really stand to the suns, strong enough to be seen through the evening glow */
const FAR = DEPTH.rev ? 'gl_Position.z=max(gl_Position.z,1.3e-9*gl_Position.w);' : 'gl_Position.z=min(gl_Position.z,.99999982*gl_Position.w);';
const HUE: Record<string, number> = { cindervale: 0xa8b8ff, lyravia: 0xffc4cf, verdantis: 0xb0f2f0, nivalith: 0xcfd6ff };
export class Dots {
  pts: THREE.Points; list: { b: Body; dir: THREE.Vector3; k: number }[]; private u = { H: { value: 720 }, k: { value: 1 } }; private t = 0;
  constructor(private g: Game, private s: Surface, private gain = 1, /** machines that keep still between this world and its suns: degrees to the right of them and above */ private still: [number, number][] = []) {
    this.list = ASTERION.filter(b => b.kind !== 'star' && !b.parent && b.id !== s.b.id).map(b => ({ b, dir: new THREE.Vector3(0, -1, 0), k: 0 })); const n = this.list.length + still.length, q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); q.setAttribute('c', new THREE.BufferAttribute(new Float32Array(n * 4), 4));
    this.pts = new THREE.Points(q, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, toneMapped: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, uniforms: this.u, vertexShader: `attribute vec4 c;uniform float H,k;varying vec3 v;void main(){gl_Position=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position*1e4,1.);${FAR}gl_PointSize=clamp(H*.026*(.45+.55*c.a),7.,64.);v=c.rgb*c.a*k;}`, fragmentShader: 'varying vec3 v;void main(){float d=length(gl_PointCoord-.5)*2.;if(d>1.)discard;gl_FragColor=vec4(v*(smoothstep(.30,.12,d)*7.+pow(1.-d,3.2)*1.1),0.);}' })); this.pts.frustumCulled = false; this.pts.renderOrder = 10.4; s.root.add(this.pts);
  }
  private rel: THREE.Vector3[] = []; onStill(d: THREE.Vector3) { return this.rel.some(q => q.angleTo(d) < .035); }
  /** the light somebody looks at */
  on(d: THREE.Vector3) { for (const q of this.list) if (q.k > .1 && q.dir.y > 0 && q.dir.angleTo(d) < .05) return q.b; return null; }
  update(dt: number, veil = 0) {
    this.u.H.value = this.s.e.h; this.u.k.value = this.gain * (1 - veil); if ((this.t -= dt) > 0) return; this.t = .5; const g = this.g, t = g.clock.t, me = posOf(this.s.b, t, new THREE.Vector3()), F = g.frameOf(this.s.b), s0 = new THREE.Vector3(), P = this.pts.geometry.attributes.position as THREE.BufferAttribute, C = this.pts.geometry.attributes.c as THREE.BufferAttribute, c = new THREE.Color();
    this.list.forEach((q, i) => { const p = posOf(q.b, t, new THREE.Vector3()), r = p.length(); q.dir.copy(p).sub(me); const d = q.dir.length(); q.dir.divideScalar(d); sunAt('asterion', p, s0, t); const ph = .5 - .5 * s0.dot(q.dir), lit = (q.b.R / 6000) ** 2 * (1 - ph * .85) * (2.0e7 / r) ** 2 * (2.6e7 / d) ** 2; q.dir.applyQuaternion(F.q); q.k = Math.min(1.6, .35 + .55 * Math.pow(Math.max(0, lit), .35)); const a = q.k * smooth(-.004, .05, q.dir.y); P.setXYZ(i, q.dir.x, q.dir.y, q.dir.z); c.set(HUE[q.b.id] || 0xffffff); C.setXYZW(i, c.r, c.g, c.b, a); }); /* seen from here the relays swing slowly round one spot beside the suns */ this.still.forEach(([az, el], i) => { const m = me.clone().negate().normalize().applyQuaternion(F.q), y = Math.atan2(-m.x, -m.z) - (az + .5 * Math.sin(t / 41000)) * Math.PI / 180, e = Math.asin(m.y) + (el + .4 * Math.cos(t / 41000)) * Math.PI / 180, r = this.rel[i] ||= new THREE.Vector3(); r.set(-Math.sin(y) * Math.cos(e), Math.sin(e), -Math.cos(y) * Math.cos(e)); const j = this.list.length + i; P.setXYZ(j, r.x, r.y, r.z); C.setXYZW(j, 1, .95, .82, i ? .95 : 1.25); }); P.needsUpdate = C.needsUpdate = true;
  }
  dispose() { this.pts.geometry.dispose(); (this.pts.material as THREE.Material).dispose(); this.pts.removeFromParent(); }
}
