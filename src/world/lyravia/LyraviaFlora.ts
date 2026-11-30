import * as THREE from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import type { Model } from '../../render/Assets';
import { W } from '../../render/patch';
import { hash2 } from '../../core/math';
import type { PhysicsWorld } from '../../physics/Physics';
import { GROUP, groups, RAPIER } from '../../physics/Physics';
import { LY_ISLES, LY_LAKE, LY_TOWERS, lyFlora } from './LyraviaMap';

/*
 * Lyravia's plants round the viewer (Part 2 directive, section 13: "non-repeating procedural populations", LODs):
 * every kind is planted on a world-aligned jittered lattice from the region's density maps, so the same plant
 * always stands in the same place, and drawn as instances in distance tiers (full models near, reduced ones
 * further out). The lattice cells round the camera are rebuilt only when the camera moves into another cell.
 * Trunks near the player are solid. The floating islands and the red towers are fixed set pieces.
 */

type Density = 'grass' | 'whiteTree' | 'stalk' | 'canopy' | 'neon' | 'mineral' | 'bluebud';
interface Kind {
  name: string;
  density: Density;
  /** lattice spacing (m) and the density at which every lattice point is planted */
  spacing: number;
  /** variants by tier: [near ids, far ids]; tier radii (m) */
  near: string[]; far: string[];
  r0: number; r1: number;
  scale: [number, number];
  /** sink into the ground (m) */
  sink?: number;
  /** solid trunk radius (m, at scale 1) and height, for those near the player */
  trunk?: [number, number];
  sway?: number;
  /** extra density factor */
  k?: number;
}

const KINDS: Kind[] = [
  { name: 'grass', density: 'grass', spacing: 1.15, near: ['grass_a', 'grass_b', 'grass_c'], far: ['grass_far'], r0: 26, r1: 70, scale: [0.8, 1.35], sink: 0.03, sway: 1 },
  { name: 'bluebud', density: 'bluebud', spacing: 3.2, near: ['bluebud'], far: [], r0: 45, r1: 45, scale: [0.8, 1.6], sway: 0 },
  { name: 'fern', density: 'neon', spacing: 3.4, near: ['fern', 'blueflower'], far: [], r0: 55, r1: 55, scale: [0.8, 1.5], sway: 0.6, k: 0.8 },
  { name: 'broadleaf', density: 'neon', spacing: 4.6, near: ['broadleaf', 'umbrella'], far: [], r0: 60, r1: 60, scale: [0.8, 1.5], sway: 0.5, k: 0.7 },
  { name: 'crystal', density: 'mineral', spacing: 11, near: ['crystal_a', 'crystal_b'], far: [], r0: 160, r1: 160, scale: [0.7, 2.2], sink: 0.1 },
  { name: 'cyan', density: 'canopy', spacing: 15, near: ['cyan_a', 'cyan_b'], far: ['cyan_far'], r0: 160, r1: 700, scale: [0.8, 1.3], sink: 0.2, trunk: [0.4, 6] },
  { name: 'wtree', density: 'whiteTree', spacing: 12.5, near: ['wtree_a', 'wtree_b'], far: ['wtree_far'], r0: 170, r1: 1100, scale: [0.85, 1.25], sink: 0.3, trunk: [1.0, 14] },
  { name: 'stalk', density: 'stalk', spacing: 24, near: ['stalk_a', 'stalk_b', 'stalk_c'], far: ['stalk_far'], r0: 260, r1: 1600, scale: [0.75, 1.3], sink: 0.4, trunk: [1.5, 30] },
];

/** a variant's geometry, one merged piece per material */
interface Variant { parts: { geo: THREE.BufferGeometry; mat: THREE.Material }[] }
interface Plant { x: number; y: number; z: number; yaw: number; s: number; v: number }

const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _p = new THREE.Vector3(), _s = new THREE.Vector3(), _Y = new THREE.Vector3(0, 1, 0);

export class LyraviaFlora {
  group = new THREE.Group();
  private variants = new Map<string, Variant>();
  /** per kind and tier: one InstancedMesh per (variant, material) */
  private meshes = new Map<string, THREE.InstancedMesh[]>();
  private lastCell = new Map<string, string>();
  private colliders: RAPIER.Collider[] = [];
  private colCell = '';
  private swayMats = new Set<THREE.Material>();
  private density: number;

  constructor(model: Model, private height: (x: number, z: number) => number, private ox: number, private oz: number, private oy: number,
    private phys: PhysicsWorld, vegetation: number) {
    this.group.name = 'lyravia-flora';
    this.density = Math.max(0.35, Math.min(1.4, vegetation));
    for (const k of KINDS) for (const id of [...k.near, ...k.far]) if (!this.variants.has(id)) this.variants.set(id, this.variant(model, id, k.sway ?? 0));
    this.setPieces(model);
  }

  /** a part's meshes, merged per material, in the part's own frame */
  private variant(model: Model, id: string, sway: number): Variant {
    const node = model.part(id);
    const byMat = new Map<THREE.Material, THREE.BufferGeometry[]>();
    if (node) {
      node.updateMatrixWorld(true);
      const inv = new THREE.Matrix4().copy(node.matrixWorld).invert();
      node.traverse((o) => {
        const m = o as THREE.Mesh;
        if (!m.isMesh) return;
        const g = floatGeometry(m.geometry);
        g.applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv, m.matrixWorld));
        for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'uv', 'color'].includes(k)) g.deleteAttribute(k);
        if (!g.attributes.color) {
          const n = g.attributes.position.count, c = new Float32Array(n * 4).fill(1);
          g.setAttribute('color', new THREE.BufferAttribute(c, 4));
        }
        const mats = Array.isArray(m.material) ? m.material : [m.material];
        if (mats.length > 1 && g.groups.length) {
          for (const gr of g.groups) {
            const sub = g.clone();
            sub.setIndex(Array.from((g.index!.array as Uint32Array).slice(gr.start, gr.start + gr.count)));
            sub.clearGroups();
            const mm = mats[gr.materialIndex ?? 0];
            if (!byMat.has(mm)) byMat.set(mm, []);
            byMat.get(mm)!.push(sub);
          }
        } else {
          if (!byMat.has(mats[0])) byMat.set(mats[0], []);
          byMat.get(mats[0])!.push(g);
        }
      });
    }
    const parts: Variant['parts'] = [];
    for (const [mat, geos] of byMat) {
      const g = mergeGeometries(geos.map((x) => (x.index ? x : x)), false);
      if (!g) continue;
      parts.push({ geo: g, mat: sway ? this.swaying(mat, sway) : mat });
    }
    return { parts };
  }

  /** the wind moves the tips of grass and fronds (uv.y = 0 at the base, 1 at the tip) */
  private swaying(mat: THREE.Material, amp: number) {
    const m = mat.clone() as THREE.MeshStandardMaterial;
    const prev = m.onBeforeCompile;
    m.onBeforeCompile = (sh, r) => {
      prev?.call(m, sh, r);
      sh.uniforms.uWind = W.uWind;
      sh.vertexShader = sh.vertexShader
        .replace('#include <common>', '#include <common>\nuniform vec4 uWind;')
        .replace('#include <begin_vertex>', `#include <begin_vertex>
          #ifdef USE_INSTANCING
          {
            vec3 org = ( instanceMatrix * vec4( 0.0, 0.0, 0.0, 1.0 ) ).xyz;
            float ph = org.x * 0.21 + org.z * 0.17;
            float tip = uv.y * uv.y;
            float gust = sin( uWind.z * 1.4 + ph ) * 0.6 + sin( uWind.z * 3.1 + ph * 2.3 ) * 0.25;
            transformed.x += ( uWind.x * ( 0.5 + gust ) + sin( uWind.z * 5.0 + ph * 3.0 ) * 0.15 ) * tip * ${(0.09 * amp).toFixed(3)} * ( 0.4 + uWind.w * 2.0 );
            transformed.z += ( uWind.y * ( 0.5 + gust ) + cos( uWind.z * 4.3 + ph * 2.0 ) * 0.15 ) * tip * ${(0.09 * amp).toFixed(3)} * ( 0.4 + uWind.w * 2.0 );
          }
          #endif`);
    };
    m.customProgramCacheKey = () => (mat.customProgramCacheKey?.() ?? mat.name) + '|lysway' + amp;
    this.swayMats.add(m);
    return m;
  }

  /** the floating islands over the basin and the red towers beyond the crimson canopy */
  private setPieces(model: Model) {
    const place = (id: string, x: number, y: number, z: number, s: number, yaw: number) => {
      const n = model.part(id);
      if (!n) return;
      const c = n.clone(true);
      c.position.set(x - this.ox, y, z - this.oz);
      c.rotation.set(0, yaw, 0);
      c.scale.setScalar(s);
      c.traverse((o) => { if ((o as THREE.Mesh).isMesh) { o.castShadow = false; o.receiveShadow = true; } });
      this.group.add(c);
    };
    for (const s of LY_ISLES) {
      place(['isle_a', 'isle_b', 'isle_c'][s.seed % 3], s.x, LY_LAKE.level - this.oy + s.y, s.z, s.r, s.seed * 1.7);
      // a pale tree or a stalk on the bigger isles
      if (s.r > 9) place(s.seed % 2 ? 'wtree_far' : 'stalk_far', s.x, LY_LAKE.level - this.oy + s.y + 0.05 * s.r, s.z, s.r / 22, s.seed);
    }
    for (const t of LY_TOWERS) place(t.seed % 2 ? 'tower_a' : 'tower_b', t.x, this.height(t.x - this.ox, t.z - this.oz) - 2, t.z, t.h / 60, t.seed * 2.1);
  }

  /** plants of one kind in the lattice cells within radius r of the camera (zone coordinates) */
  private gather(k: Kind, cx: number, cz: number, r0: number, r1: number) {
    const out: Plant[][] = [[], []];
    const sp = k.spacing / Math.sqrt(this.density);
    const i0 = Math.floor((cx - r1 + this.ox) / sp), i1 = Math.ceil((cx + r1 + this.ox) / sp);
    const j0 = Math.floor((cz - r1 + this.oz) / sp), j1 = Math.ceil((cz + r1 + this.oz) / sp);
    const nv = k.near.length, nf = k.far.length;
    const seed = k.name.length * 131 + k.name.charCodeAt(0);
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const mx = (i + 0.15 + 0.7 * hash2(i * 3 + seed, j * 7 - seed)) * sp, mz = (j + 0.15 + 0.7 * hash2(i * 5 - seed, j * 11 + seed)) * sp;
      const x = mx - this.ox, z = mz - this.oz;
      const d = Math.hypot(x - cx, z - cz);
      if (d > r1) continue;
      const dens = lyFlora(mx, mz)[k.density] * (k.k ?? 1);
      if (hash2(i * 13 + seed * 3, j * 17 - seed) >= dens) continue;
      const tier = d <= r0 ? 0 : 1;
      if (tier === 1 && !nf) continue;
      const h = hash2(i * 19 - seed, j * 23 + seed);
      const s = k.scale[0] + (k.scale[1] - k.scale[0]) * hash2(i + seed * 7, j - seed * 5);
      out[tier].push({ x, y: this.height(x, z) - (k.sink ?? 0) * s, z, yaw: h * Math.PI * 2, s, v: Math.floor(hash2(i * 29, j * 31 + seed) * (tier ? nf : nv)) });
    }
    return out;
  }

  private ensure(key: string, v: Variant, n: number, shadow: boolean): THREE.InstancedMesh[] {
    let list = this.meshes.get(key);
    if (list && list[0] && list[0].instanceMatrix.count >= n) return list;
    if (list) for (const m of list) { m.removeFromParent(); m.dispose(); }
    const cap = Math.max(16, Math.ceil(n * 1.3));
    list = v.parts.map((p) => {
      const m = new THREE.InstancedMesh(p.geo, p.mat, cap);
      m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
      m.castShadow = shadow; m.receiveShadow = true;
      m.frustumCulled = false;
      this.group.add(m);
      return m;
    });
    this.meshes.set(key, list);
    return list;
  }

  update(cam: THREE.Vector3, player: THREE.Vector3) {
    for (const k of KINDS) {
      // rebuild when the camera has moved a fraction of the near radius
      const cs = Math.max(4, k.r0 * 0.25);
      const ck = `${Math.floor(cam.x / cs)}:${Math.floor(cam.z / cs)}`;
      if (this.lastCell.get(k.name) === ck) continue;
      this.lastCell.set(k.name, ck);
      const r0 = k.r0 * Math.sqrt(this.density), r1 = Math.max(r0, k.r1 * Math.sqrt(this.density));
      const [near, far] = this.gather(k, cam.x, cam.z, r0, r1);
      for (const [tier, plants, ids] of [[0, near, k.near], [1, far, k.far]] as [number, Plant[], string[]][]) {
        ids.forEach((id, vi) => {
          const v = this.variants.get(id)!;
          const mine = plants.filter((p) => p.v === vi);
          const list = this.ensure(`${k.name}:${tier}:${id}`, v, mine.length, tier === 0 && k.name !== 'grass' && k.name !== 'bluebud');
          for (const m of list) {
            for (let i = 0; i < mine.length; i++) {
              const p = mine[i];
              _q.setFromAxisAngle(_Y, p.yaw);
              _m.compose(_p.set(p.x, p.y, p.z), _q, _s.setScalar(p.s));
              m.setMatrixAt(i, _m);
            }
            m.count = mine.length;
            m.instanceMatrix.needsUpdate = true;
          }
        });
      }
    }
    this.solid(player);
  }

  /**
   * Plants of the named kinds within r of a zone point (the animals' trunks to walk round, shade, cover, crystal
   * ground): position, ground height, trunk radius. Results per lattice cell are cached.
   */
  plants(kinds: string[], x: number, z: number, r: number) {
    const out: { x: number; y: number; z: number; r: number; kind: string }[] = [];
    for (const k of KINDS) {
      if (!kinds.includes(k.name)) continue;
      const key = `${k.name}:${Math.floor(x / 24)}:${Math.floor(z / 24)}:${Math.ceil(r / 8)}`;
      let list = this.plantCache.get(key);
      if (!list) {
        const cx = (Math.floor(x / 24) + 0.5) * 24, cz = (Math.floor(z / 24) + 0.5) * 24;
        const [near] = this.gather(k, cx, cz, r + 18, r + 18);
        list = near.map((p) => ({ x: p.x, y: p.y + (k.sink ?? 0) * p.s, z: p.z, r: (k.trunk?.[0] ?? 0.4) * p.s, kind: k.name }));
        if (this.plantCache.size > 600) this.plantCache.clear();
        this.plantCache.set(key, list);
      }
      for (const p of list) if (Math.hypot(p.x - x, p.z - z) < r + p.r) out.push(p);
    }
    return out;
  }
  private plantCache = new Map<string, { x: number; y: number; z: number; r: number; kind: string }[]>();

  /** a trunk whose circle comes within r of a ground point */
  trunkNear(x: number, z: number, r: number) {
    for (const p of this.plants(['wtree', 'stalk', 'cyan'], x, z, r + 1.5)) if (Math.hypot(p.x - x, p.z - z) < r + p.r) return p;
    return null;
  }

  /** trunks within 40 m of the player are solid (cylinders), rebuilt as the player crosses 16 m cells */
  private solid(player: THREE.Vector3) {
    const ck = `${Math.floor(player.x / 16)}:${Math.floor(player.z / 16)}`;
    if (ck === this.colCell) return;
    this.colCell = ck;
    for (const c of this.colliders) this.phys.world.removeCollider(c, false);
    this.colliders = [];
    for (const k of KINDS) {
      if (!k.trunk) continue;
      const [near] = this.gather(k, player.x, player.z, 40, 40);
      for (const p of near) {
        const r = k.trunk[0] * p.s, h = k.trunk[1] * p.s;
        const d = RAPIER.ColliderDesc.cylinder(h / 2, r).setTranslation(p.x, p.y + h / 2, p.z).setCollisionGroups(groups(GROUP.WORLD, 0xffff));
        this.colliders.push(this.phys.world.createCollider(d));
      }
    }
  }

  dispose() {
    for (const c of this.colliders) this.phys.world.removeCollider(c, false);
    this.colliders = [];
    for (const list of this.meshes.values()) for (const m of list) m.dispose();
    for (const v of this.variants.values()) for (const p of v.parts) p.geo.dispose();
    for (const m of this.swayMats) m.dispose();
    this.group.removeFromParent();
  }
}

/**
 * A copy of a geometry with plain float attributes. (The optimised models store positions and normals as normalised
 * 16-bit integers dequantised by their node's transform: transformed as they are, they would be clamped to +-1.)
 */
function floatGeometry(src: THREE.BufferGeometry) {
  const g = new THREE.BufferGeometry();
  for (const [name, a] of Object.entries(src.attributes)) {
    const at = a as THREE.BufferAttribute | THREE.InterleavedBufferAttribute;
    const n = at.count, k = at.itemSize, out = new Float32Array(n * k);
    for (let i = 0; i < n; i++) for (let c = 0; c < k; c++) out[i * k + c] = c === 0 ? at.getX(i) : c === 1 ? at.getY(i) : c === 2 ? at.getZ(i) : at.getW(i);
    g.setAttribute(name, new THREE.BufferAttribute(out, k));
  }
  if (src.index) g.setIndex(new THREE.BufferAttribute(new Uint32Array(src.index.array), 1));
  for (const gr of src.groups) g.addGroup(gr.start, gr.count, gr.materialIndex);
  return g;
}
