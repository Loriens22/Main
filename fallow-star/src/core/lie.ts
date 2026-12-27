import * as THREE from 'three';
/** Big soft sheets of mist and dust stand across the view. Where one of them meets the ground it has to fade out, or one sees a line there as if cut with a knife. So every sheet is told how high the land lies under its left edge, its middle and its right edge, and works out for each point how far above the land it is. */
export const LIE_V = 'attribute vec3 gh;varying vec3 vGh;varying vec2 vLy;';
/** in the vertex shader, once gl_PointSize is known. `y`: height of the middle in the world, `z`: distance along the view, `H`: height of the picture */
export const lieV = (y: string, z: string) => `vGh=gh;vLy=vec2(${y},gl_PointSize*${z}*2./(H*projectionMatrix[1][1])*viewMatrix[1][1]);`;
/** in the fragment shader: metres above the land at the place `c` of the sheet, -.5 to .5 */
export const LIE_F = 'varying vec3 vGh;varying vec2 vLy;float over(vec2 c){return vLy.x-c.y*vLy.y-mix(vGh.y,c.x<0.?vGh.x:vGh.z,abs(c.x)*2.);}';
const _p = new THREE.Vector3();
export class Lie {
  private at: THREE.BufferAttribute; private i = 0; private fresh = true;
  /** `place` gives the sheet's position against the eye (its height is not needed) and returns its size */
  constructor(g: THREE.BufferGeometry, private n: number, private place: (i: number, o: THREE.Vector3) => number) { this.at = new THREE.BufferAttribute(new Float32Array(n * 3), 3); this.at.setUsage(THREE.DynamicDrawUsage); g.setAttribute('gh', this.at); }
  /** an eighth of the sheets per picture: the land under them does not change fast */
  update(cam: THREE.PerspectiveCamera, eye: THREE.Vector3, land: (x: number, z: number) => number, seen = true) {
    if (!seen) { this.fresh = true; return; } const m = cam.matrixWorld.elements, w = 1 / cam.projectionMatrix.elements[5], a = this.at.array as Float32Array, c = this.fresh ? this.n : Math.ceil(this.n / 8); this.fresh = false;
    for (let k = 0; k < c; k++) { const i = this.i = (this.i + 1) % this.n, S = this.place(i, _p), z = Math.max(.2, -(_p.x * m[8] + _p.z * m[10])), h = Math.min(S, z * .75) * w, x = eye.x + _p.x, y = eye.z + _p.z; a[i * 3] = land(x - m[0] * h, y - m[2] * h); a[i * 3 + 1] = land(x, y); a[i * 3 + 2] = land(x + m[0] * h, y + m[2] * h); }
    this.at.needsUpdate = true;
  }
}
/** the same wrapping as in the shaders: a box of `b` metres round the eye */
export const wrap = (v: number, b: number) => ((v % b) + b) % b - b * .5;
