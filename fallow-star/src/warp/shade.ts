import * as THREE from 'three';
/** The soft dark under something that stands on the ground, where the sky is hidden from it: painted once for a craft, and draped over the terrain wherever it comes to stand. */
export class Shade {
  mesh: THREE.Mesh; private pos: THREE.BufferAttribute; private mat: THREE.MeshBasicMaterial; k = 0;
  /** size of the sheet, and dark spots: x, z, half width, half length, strength */
  constructor(parent: THREE.Object3D, private w: number, private l: number, spots: [number, number, number, number, number][], private nx = 28, private nz = 24) {
    const S = 256, c = document.createElement('canvas'); c.width = c.height = S; const x = c.getContext('2d')!, D = new Float32Array(S * S); for (const [px, pz, a, b, k] of spots) for (let j = 0; j < S; j++) for (let i = 0; i < S; i++) { const u = ((i + .5) / S - .5) * w - px, v = ((j + .5) / S - .5) * l - pz; const d = Math.hypot(Math.max(0, Math.abs(u) - a * .55) / (a * .75), Math.max(0, Math.abs(v) - b * .55) / (b * .75)); if (d < 1) { const q = k * (1 - d) ** 2 * (1 + 2 * d); D[j * S + i] = 1 - (1 - D[j * S + i]) * (1 - q); } }
    const I = x.createImageData(S, S); for (let i = 0; i < S * S; i++) { I.data[i * 4 + 3] = Math.round(D[i] * 255); } x.putImageData(I, 0, 0); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.NoColorSpace; t.anisotropy = 4;
    const g = new THREE.PlaneGeometry(w, l, nx, nz); g.rotateX(-Math.PI / 2); this.pos = g.attributes.position as THREE.BufferAttribute; this.mat = new THREE.MeshBasicMaterial({ color: 0x000000, map: t, transparent: true, depthWrite: false, opacity: 0, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, toneMapped: false, fog: false }); this.mesh = new THREE.Mesh(g, this.mat); this.mesh.renderOrder = 1; this.mesh.visible = false; this.mesh.matrixAutoUpdate = false; this.mesh.frustumCulled = false; this.mesh.name = 'shade'; parent.add(this.mesh);
  }
  /** lies down on the ground h under a craft that stands at p with attitude q; the sheet belongs to the craft */
  drape(p: THREE.Vector3, q: THREE.Quaternion, h: (x: number, z: number) => number) { const a = new THREE.Vector3(), inv = q.clone().invert(), n = (this.nx + 1) * (this.nz + 1); for (let i = 0; i < n; i++) { a.set((i % (this.nx + 1) / this.nx - .5) * this.w, 0, (Math.floor(i / (this.nx + 1)) / this.nz - .5) * this.l).applyQuaternion(q).add(p); a.y = h(a.x, a.z) + .012; a.sub(p).applyQuaternion(inv); this.pos.setXYZ(i, a.x, a.y, a.z); } this.pos.needsUpdate = true; }
  /** the craft has settled by y: the sheet stays where the ground is */ lift(y: number) { if (this.mesh.position.y !== y) { this.mesh.position.y = y; this.mesh.updateMatrix(); } }
  show(k: number) { this.k = k; this.mesh.visible = k > .01; this.mat.opacity = k; }
}
