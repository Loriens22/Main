import * as THREE from 'three';
import { G, profile, settings } from '../core/globals';
import type { Engine } from '../core/engine';
/** Image-based light where there is no sky: black space, a lit planet or ground below, and nothing else.
 *  The picture is painted once with the bright body straight down and then turned with it, so the light follows it without steps. */
export class SpaceEnv {
  sc = new THREE.Scene(); m: THREE.ShaderMaterial; pm: THREE.PMREMGenerator; rt: THREE.WebGLRenderTarget | null = null; age = 99; private last = [9, 9, 9, 9, 9]; private q = new THREE.Quaternion(); private static DOWN = new THREE.Vector3(0, -1, 0);
  constructor(public e: Engine) { this.m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthTest: false, toneMapped: false, uniforms: { D: { value: new THREE.Vector3(0, -1, 0) }, A: { value: 1 }, C: { value: new THREE.Color() }, B: { value: new THREE.Color() } }, vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);}', fragmentShader: 'varying vec3 d;uniform vec3 D,C,B;uniform float A;void main(){float c=dot(normalize(d),D);gl_FragColor=vec4(B+C*smoothstep(cos(A)-.04,cos(A)+.04,c),1.);}' }); const o = new THREE.Mesh(new THREE.SphereGeometry(5, 32, 16), this.m); o.frustumCulled = false; this.sc.add(o); this.pm = new THREE.PMREMGenerator(e.r); }
  /** down: direction to the bright body, ang: its angular radius, col: its radiance; base: faint fill */
  update(dt: number, down: THREE.Vector3, ang: number, col: THREE.Color, _sun: THREE.Vector3, base = .012, force = false) {
    const N = this.e.near; this.age += dt; N.environmentRotation.setFromQuaternion(this.q.setFromUnitVectors(SpaceEnv.DOWN, down));
    const now = [col.r, col.g, col.b, base, ang * .5], big = Math.max(.02, col.r, col.g, col.b), ch = now.some((v, i) => Math.abs(v - this.last[i]) > (i === 4 ? .02 : .03 * big)); if (!force && this.rt && N.environment === this.rt.texture && (!ch || this.age < .12)) return;
    this.age = 0; this.last = now; const u = this.m.uniforms; u.A.value = ang; u.C.value.copy(col); u.B.value.setScalar(base); const old = this.rt; this.rt = this.pm.fromScene(this.sc, 0, .1, 10, { /* the same size as a sky's: the size is written into every program, and another one would mean making them all again at each landing */ size: profile().reflect } as any); N.environment = this.rt.texture; old?.dispose();
  }
  /** a painted sky is already the right way up */
  off() { this.e.near.environmentRotation.set(0, 0, 0); }
  private dark: THREE.WebGLRenderTarget | null = null; /** no light from anywhere, but still a picture: programs without one would be other programs */ none() { if (!this.dark) { const u = this.m.uniforms, c = u.C.value.clone(), b = u.B.value.clone(); u.C.value.setScalar(0); u.B.value.setScalar(0); this.dark = this.pm.fromScene(this.sc, 0, .1, 10, { size: profile().reflect } as any); u.C.value.copy(c); u.B.value.copy(b); } return this.dark.texture; }
}
void G; void settings;
