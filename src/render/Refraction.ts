import * as THREE from 'three';

/**
 * Refraction through ice and crystal, only where it can be seen.
 *
 * A material with transmission makes the renderer draw every solid object a second time (the picture behind the
 * glass) whenever one such surface is on screen, however far or small. The ice materials (MaterialLibrary, kind 'ice',
 * high texture quality) carry `userData.refract`; this gate turns their transmission on while one of them is within
 * reach of the camera and gives them the plain see-through look beyond it. The switch happens on the material itself,
 * so code that animates a crystal's glow keeps its reference, and the renderer keeps both shader versions of each
 * material, so a later switch compiles nothing.
 */

/** turn refraction on a gated ice material on or off (no-op for other materials or when unchanged) */
export function setRefract(m: THREE.Material, on: boolean) {
  const u = m.userData;
  if (!u.refract || u.refractOn === on) return;
  const p = m as THREE.MeshPhysicalMaterial;
  u.refractOn = on;
  p.transmission = on ? u.trans ?? 1 : 0;
  p.transparent = !on;
  p.opacity = on ? 1 : u.liteOpacity ?? 0.55;
  p.depthWrite = on;
  p.side = on ? (u.side ?? THREE.FrontSide) : THREE.DoubleSide;
  p.needsUpdate = true;
}

const _p = new THREE.Vector3();
const _m = new THREE.Matrix4();
const _s = new THREE.Sphere();

export class RefractionGate {
  private meshes: THREE.Mesh[] = [];
  private mats = new Set<THREE.Material>();
  private frame = 0;
  on = true;
  /** distance to the nearest gated surface at the last check (m) */
  nearest = Infinity;

  /** refraction comes on inside rOn of a crystal and goes off beyond rOff (the gap stops it flickering at the edge) */
  constructor(private root: THREE.Object3D, private rOn = 28, private rOff = 38) {}

  private collect() {
    this.meshes.length = 0;
    this.mats.clear();
    this.root.traverse((o) => {
      const me = o as THREE.Mesh;
      if (!me.isMesh) return;
      const ms = Array.isArray(me.material) ? me.material : [me.material];
      let hit = false;
      for (const m of ms) if (m?.userData.refract) { this.mats.add(m); hit = true; }
      if (hit) this.meshes.push(me);
    });
  }

  private distance(cam: THREE.Vector3) {
    let best = Infinity;
    for (const me of this.meshes) {
      if (!me.visible || !me.parent) continue;
      // (a hidden parent hides it too)
      let shown = true;
      for (let p: THREE.Object3D | null = me.parent; p; p = p.parent) if (!p.visible) { shown = false; break; }
      if (!shown) continue;
      const g = me.geometry;
      if (!g.boundingSphere) g.computeBoundingSphere();
      const r0 = g.boundingSphere!.radius, c0 = g.boundingSphere!.center;
      if ((me as THREE.InstancedMesh).isInstancedMesh) {
        const im = me as THREE.InstancedMesh;
        for (let i = 0; i < im.count; i++) {
          im.getMatrixAt(i, _m);
          _m.premultiply(im.matrixWorld);
          _s.center.copy(c0).applyMatrix4(_m);
          const d = _s.center.distanceTo(cam) - r0 * _m.getMaxScaleOnAxis();
          if (d < best) best = d;
        }
      } else {
        _p.copy(c0).applyMatrix4(me.matrixWorld);
        const d = _p.distanceTo(cam) - r0 * me.matrixWorld.getMaxScaleOnAxis();
        if (d < best) best = d;
      }
    }
    return best;
  }

  update(cam: THREE.Vector3) {
    const f = this.frame++;
    // the scene's crystals change slowly (plants placed as the camera moves, animals coming and going)
    if (f % 30 === 0) this.collect();
    if (f % 6 !== 0) return;
    this.nearest = this.distance(cam);
    this.on = this.on ? this.nearest < this.rOff : this.nearest < this.rOn;
    for (const m of this.mats) setRefract(m, this.on);
  }

  /** the refracting look everywhere again (leaving the zone: the materials are shared with the next visit) */
  dispose() {
    for (const m of this.mats) setRefract(m, true);
    this.meshes.length = 0;
    this.mats.clear();
  }
}
