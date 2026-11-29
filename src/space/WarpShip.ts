import * as THREE from 'three';
import { assets, Model } from '../render/Assets';
import { materials } from '../render/Materials';
import { GROUP, PhysicsWorld, RAPIER } from '../physics/Physics';

/**
 * The warp starship WSV-1 HALCYON as a place in a zone: the Blender model (hull, the two field rings as separate
 * objects, glass), a kinematic rigid body carrying its collision boxes, and the idle look of the field rings (their
 * light channels breathing slowly while the drive is on standby). The zone positions `root`.
 */
export class WarpShip {
  name = 'WSV-1 Halcyon';
  root = new THREE.Group();
  model!: Model;
  body!: RAPIER.RigidBody;
  /** the field-ring light channels (a private copy of warp_glow, so the rings can breathe and later spool up) */
  glow!: THREE.MeshStandardMaterial;
  /** 0 standby .. 1 field fully up */
  field = 0;
  /** the rings' segments lighting in sequence as the field charges (0..1) */
  sweep = 0;
  /** the warp bubble's visible boundary (0 none .. 1 cruise) */
  bubble = 0;
  /** each ring's light channels, lit segment by segment (a private copy per ring) */
  private rings: { node: THREE.Object3D; mat: THREE.MeshStandardMaterial; u: { uInv: { value: THREE.Matrix4 }; uSweep: { value: number }; uPulse: { value: number }; uTime: { value: number } } }[] = [];
  /** the bubble's boundary: a faint caustic shell round the ship */
  bubbleMesh: THREE.Mesh | null = null;
  private time = 0;

  /** collide: false where the ship is walked through from inside (its exterior hulls would wall in the rooms) */
  constructor(private phys: PhysicsWorld, private collide = true) { this.root.name = 'warpship'; }

  async load() {
    this.model = await assets.load('warpship');
    this.root.add(this.model.root);
    this.glow = materials.unique('warp_glow') as THREE.MeshStandardMaterial;
    const ringOf = (o: THREE.Object3D) => { for (let a: THREE.Object3D | null = o; a && a !== this.model.root; a = a.parent) if (a.userData.part === 'ring_fwd' || a.userData.part === 'ring_aft') return a; return null; };
    const ringMat = (node: THREE.Object3D) => {
      let r = this.rings.find((x) => x.node === node);
      if (!r) {
        const mat = materials.unique('warp_glow') as THREE.MeshStandardMaterial;
        const u = { uInv: { value: new THREE.Matrix4() }, uSweep: { value: 0 }, uPulse: { value: 0 }, uTime: { value: 0 } };
        const prev = mat.onBeforeCompile, prevKey = mat.customProgramCacheKey;
        mat.onBeforeCompile = (sh, rr) => {
          prev?.call(mat, sh, rr);
          Object.assign(sh.uniforms, u);
          sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform mat4 uInv;\nvarying vec3 vRing;')
            .replace('#include <begin_vertex>', '#include <begin_vertex>\nvRing = (uInv * modelMatrix * vec4(position, 1.0)).xyz;');
          sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uSweep, uPulse, uTime;\nvarying vec3 vRing;')
            .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
              {
                // the ring's light channels light up segment by segment as the field charges, then carry a running pulse
                float a = atan(vRing.y, vRing.x) / 6.2831853 + 0.5;
                float seg = floor(a * 24.0) / 24.0;
                float lit = smoothstep(seg - 0.02, seg + 0.02, uSweep * 1.04 - 0.02);
                float run = 0.5 + 0.5 * sin(a * 6.2831853 * 6.0 - uTime * 7.0);
                float k = mix(1.0, 0.35 + 1.9 * lit, step(0.001, uSweep)) * (1.0 + uPulse * (0.6 * run - 0.1));
                totalEmissiveRadiance *= k;
              }`);
        };
        mat.customProgramCacheKey = () => 'warp_ring' + (prevKey ? prevKey.call(mat) : '');
        r = { node, mat, u };
        this.rings.push(r);
      }
      return r.mat;
    };
    this.model.root.traverse((o) => {
      const m = o as THREE.Mesh;
      if (!m.isMesh) return;
      const rn = ringOf(o);
      const swap = (x: THREE.Material) => (x.name === 'warp_glow' ? (rn ? ringMat(rn) : this.glow) : x);
      if (Array.isArray(m.material)) m.material = m.material.map(swap);
      else if (m.material) m.material = swap(m.material);
    });
    // the bubble boundary: a thin, faint shell with caustic shimmer (seen from inside and out)
    const bm = new THREE.ShaderMaterial({
      uniforms: { uK: { value: 0 }, uT: { value: 0 } },
      vertexShader: /* glsl */ `varying vec3 vN; varying vec3 vV; varying vec3 vP;
        void main() { vP = position; vec4 mv = modelViewMatrix * vec4(position, 1.0); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix * mv; }`,
      fragmentShader: /* glsl */ `uniform float uK, uT; varying vec3 vN; varying vec3 vV; varying vec3 vP;
        void main() {
          float f = 1.0 - abs(dot(normalize(vN), normalize(vV)));
          float rim = pow(f, 7.0);
          float c = sin(vP.x * 0.11 + uT * 1.3) * sin(vP.y * 0.13 - uT * 0.9) * sin(vP.z * 0.07 + uT * 0.7);
          float caust = pow(abs(c), 6.0) * 2.5;
          vec3 col = mix(vec3(0.35, 0.7, 1.0), vec3(1.0, 0.6, 0.95), 0.5 + 0.5 * sin(vP.z * 0.02 + uT * 0.4));
          gl_FragColor = vec4(col * (rim * 0.16 + caust * 0.025) * uK, 1.0);
        }`,
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    });
    this.bubbleMesh = new THREE.Mesh(new THREE.SphereGeometry(1, 64, 32), bm);
    this.bubbleMesh.scale.set(150, 125, 170);
    this.bubbleMesh.position.set(0, 0, -4);
    this.bubbleMesh.visible = false;
    this.bubbleMesh.frustumCulled = false;
    this.root.add(this.bubbleMesh);
    this.root.updateMatrixWorld(true);
    this.body = this.phys.world.createRigidBody(RAPIER.RigidBodyDesc.kinematicPositionBased());
    const inv = new THREE.Matrix4().copy(this.root.matrixWorld).invert();
    if (this.collide) this.phys.addTrimesh(this.model.colliders, { body: this.body, frameInv: inv, friction: 0.6, group: GROUP.WORLD });
    this.sync(true);
    return this;
  }

  /** a marker's pose in zone space */
  marker(kind: string, id: string) { return this.model.markerPose(kind, id); }

  private sync(now = false) {
    this.root.updateMatrixWorld(true);
    const p = this.root.position, q = this.root.quaternion;
    if (now) { this.body.setTranslation(p, true); this.body.setRotation(q, true); }
    else { this.body.setNextKinematicTranslation(p); this.body.setNextKinematicRotation(q); }
  }

  /** place the ship (zone frame); `snap` teleports the body instead of sweeping it */
  place(pos: THREE.Vector3, quat: THREE.Quaternion, snap = false) {
    this.root.position.copy(pos);
    this.root.quaternion.copy(quat);
    this.sync(snap);
  }

  setVisible(v: boolean) {
    this.root.visible = v;
    this.body.setEnabled(v);
  }

  update(dt: number) {
    this.time += dt;
    // standby: a slow breath in the light channels; with the field up they burn steadily and brighter
    const breath = 0.5 + 0.5 * Math.sin(this.time * 0.9);
    const k = (1 - this.field) * (1.1 + 0.9 * breath) + this.field * 4.5;
    this.glow.emissiveIntensity = k;
    for (const r of this.rings) {
      r.mat.emissiveIntensity = k;
      r.u.uInv.value.copy(r.node.matrixWorld).invert();
      r.u.uSweep.value = this.sweep;
      r.u.uPulse.value = this.bubble;
      r.u.uTime.value = this.time;
    }
    if (this.bubbleMesh) {
      const u = (this.bubbleMesh.material as THREE.ShaderMaterial).uniforms;
      u.uK.value = Math.min(1, this.bubble * 1.2 + this.field * 0.15);
      u.uT.value = this.time;
      this.bubbleMesh.visible = u.uK.value > 0.003;
    }
  }

  dispose() {
    if (this.phys.world.bodies.contains(this.body.handle)) this.phys.world.removeRigidBody(this.body);
  }
}
