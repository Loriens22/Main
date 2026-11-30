import * as THREE from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import type { Model } from '../../render/Assets';
import { W } from '../../render/patch';
import { hash2 } from '../../core/math';
import type { PhysicsWorld } from '../../physics/Physics';
import { GROUP, groups, RAPIER } from '../../physics/Physics';

/*
 * The plants and loose rock round the viewer of a region (Part 2 directive: "non-repeating procedural
 * populations", LODs): every kind is planted on a world-aligned jittered lattice from the region's density maps, so
 * the same plant always stands in the same place, and drawn as instances in distance tiers (full models near,
 * reduced ones further out). The lattice cells round the camera are rebuilt only when the camera moves into another
 * cell. Trunks (and rock spires) near the player are solid. Fixed set pieces (floating islands, giant far spires)
 * are placed once.
 */

export interface FloraKind {
  name: string;
  /** the density map it follows */
  density: string;
  /** lattice spacing (m) and the density at which every lattice point is planted */
  spacing: number;
  /** variants by tier: [near ids, far ids]; tier radii (m) */
  near: string[]; far: string[];
  r0: number; r1: number;
  scale: [number, number];
  /** sink into the ground (m, at scale 1) */
  sink?: number;
  /** solid trunk radius (m, at scale 1) and height, for those near the player (and the animals' paths) */
  trunk?: [number, number];
  /** or a solid box for long shapes (glass fins): half-extents (m, at scale 1) along the part's x, y, z, turned with it */
  box?: [number, number, number];
  /** a prevailing heading (radians) the shapes are turned to (wind-carved forms lie along the wind), jittered */
  align?: number;
  /** wind sway of the tips (uv.y up the plant) */
  sway?: number;
  /** extra density factor */
  k?: number;
  /** casts shadows when near (default true) */
  shadow?: boolean;
  /** random lean (radians) and a random vertical stretch range */
  tilt?: number;
  stretch?: [number, number];
  /** extra lattice seed (kinds whose names would otherwise share a lattice) */
  seed?: number;
}

export interface FloraConfig {
  name: string;
  kinds: FloraKind[];
  /** densities 0..1 by map name at a map point */
  density(mx: number, mz: number): Record<string, number>;
  /** fixed set pieces: place(part id, map x, y (zone), map z, scale, yaw) */
  pieces?(place: (id: string, mx: number, y: number, mz: number, s: number, yaw: number, opts?: { tilt?: [number, number]; stretch?: number }) => void,
    height: (zx: number, zz: number) => number, oy: number, ox: number, oz: number): void;
}

/** a variant's geometry, one merged piece per material */
interface Variant { parts: { geo: THREE.BufferGeometry; mat: THREE.Material }[] }
interface Plant { x: number; y: number; z: number; yaw: number; s: number; v: number; tx: number; tz: number; sy: number }

const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _p = new THREE.Vector3(), _s = new THREE.Vector3(),
  _Y = new THREE.Vector3(0, 1, 0), _ax = new THREE.Vector3();

export class RegionFlora {
  group = new THREE.Group();
  private variants = new Map<string, Variant>();
  /** per kind and tier: one InstancedMesh per (variant, material) */
  private meshes = new Map<string, THREE.InstancedMesh[]>();
  private lastCell = new Map<string, string>();
  private colliders: RAPIER.Collider[] = [];
  private colCell = '';
  private swayMats = new Set<THREE.Material>();
  private density: number;
  private kinds: FloraKind[];
  private trunkKinds: string[];
  private plantCache = new Map<string, { x: number; y: number; z: number; r: number; kind: string; s: number }[]>();

  constructor(private cfg: FloraConfig, model: Model, private height: (x: number, z: number) => number, private ox: number, private oz: number, private oy: number,
    private phys: PhysicsWorld, vegetation: number) {
    this.group.name = `${cfg.name}-flora`;
    this.kinds = cfg.kinds;
    this.trunkKinds = cfg.kinds.filter((k) => k.trunk).map((k) => k.name);
    this.density = Math.max(0.35, Math.min(1.4, vegetation));
    for (const k of this.kinds) for (const id of [...k.near, ...k.far]) if (!this.variants.has(id)) this.variants.set(id, this.variant(model, id, k.sway ?? 0));
    cfg.pieces?.((id, mx, y, mz, s, yaw, o) => this.place(model, id, mx, y, mz, s, yaw, o), height, oy, ox, oz);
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
    } else console.warn(`flora: no part ${id}`);
    const parts: Variant['parts'] = [];
    for (const [mat, geos] of byMat) {
      const g = mergeGeometries(geos, false);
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
    m.customProgramCacheKey = () => (mat.customProgramCacheKey?.() ?? mat.name) + '|rgsway' + amp;
    this.swayMats.add(m);
    return m;
  }

  /** a fixed set piece at a map position */
  private place(model: Model, id: string, mx: number, y: number, mz: number, s: number, yaw: number, o?: { tilt?: [number, number]; stretch?: number }) {
    const n = model.part(id);
    if (!n) return;
    const c = n.clone(true);
    c.position.set(mx - this.ox, y, mz - this.oz);
    c.rotation.set(o?.tilt?.[0] ?? 0, yaw, o?.tilt?.[1] ?? 0);
    c.scale.set(s, s * (o?.stretch ?? 1), s);
    c.traverse((x) => { if ((x as THREE.Mesh).isMesh) { x.castShadow = false; x.receiveShadow = true; } });
    this.group.add(c);
  }

  /** plants of one kind in the lattice cells within radius r of a zone point */
  private gather(k: FloraKind, cx: number, cz: number, r0: number, r1: number) {
    const out: Plant[][] = [[], []];
    const sp = k.spacing / Math.sqrt(this.density);
    const i0 = Math.floor((cx - r1 + this.ox) / sp), i1 = Math.ceil((cx + r1 + this.ox) / sp);
    const j0 = Math.floor((cz - r1 + this.oz) / sp), j1 = Math.ceil((cz + r1 + this.oz) / sp);
    const nv = k.near.length, nf = k.far.length;
    const seed = k.name.length * 131 + k.name.charCodeAt(0) + (k.seed ?? 0);
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const mx = (i + 0.15 + 0.7 * hash2(i * 3 + seed, j * 7 - seed)) * sp, mz = (j + 0.15 + 0.7 * hash2(i * 5 - seed, j * 11 + seed)) * sp;
      const x = mx - this.ox, z = mz - this.oz;
      const d = Math.hypot(x - cx, z - cz);
      if (d > r1) continue;
      const dens = (this.cfg.density(mx, mz)[k.density] ?? 0) * (k.k ?? 1);
      if (hash2(i * 13 + seed * 3, j * 17 - seed) >= dens) continue;
      const tier = d <= r0 ? 0 : 1;
      if (tier === 1 && !nf) continue;
      const h = hash2(i * 19 - seed, j * 23 + seed);
      const s = k.scale[0] + (k.scale[1] - k.scale[0]) * hash2(i + seed * 7, j - seed * 5);
      const t = k.tilt ?? 0;
      const tx = t ? (hash2(i * 37 + seed, j * 41) - 0.5) * 2 * t : 0, tz = t ? (hash2(i * 43, j * 47 + seed) - 0.5) * 2 * t : 0;
      const sy = k.stretch ? k.stretch[0] + (k.stretch[1] - k.stretch[0]) * hash2(i * 53 - seed, j * 59) : 1;
      const yaw = k.align !== undefined ? k.align + (h - 0.5) * 0.5 + (hash2(i * 61, j * 67 + seed) < 0.5 ? Math.PI : 0) : h * Math.PI * 2;
      out[tier].push({ x, y: this.height(x, z) - (k.sink ?? 0) * s, z, yaw, s, v: Math.floor(hash2(i * 29, j * 31 + seed) * (tier ? nf : nv)), tx, tz, sy });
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
    for (const k of this.kinds) {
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
          const list = this.ensure(`${k.name}:${tier}:${id}`, v, mine.length, tier === 0 && k.shadow !== false);
          for (const m of list) {
            for (let i = 0; i < mine.length; i++) {
              const p = mine[i];
              _q.setFromAxisAngle(_Y, p.yaw);
              if (p.tx || p.tz) { _ax.set(p.tx, 0, p.tz); const a = _ax.length(); _q2.setFromAxisAngle(_ax.divideScalar(a), a); _q.premultiply(_q2); }
              _m.compose(_p.set(p.x, p.y, p.z), _q, _s.set(p.s, p.s * p.sy, p.s));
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
   * ground, scan targets): position, ground height, trunk radius. Results per lattice cell are cached.
   */
  plants(kinds: string[], x: number, z: number, r: number) {
    const out: { x: number; y: number; z: number; r: number; kind: string; s: number }[] = [];
    for (const k of this.kinds) {
      if (!kinds.includes(k.name)) continue;
      const key = `${k.name}:${Math.floor(x / 24)}:${Math.floor(z / 24)}:${Math.ceil(r / 8)}`;
      let list = this.plantCache.get(key);
      if (!list) {
        const cx = (Math.floor(x / 24) + 0.5) * 24, cz = (Math.floor(z / 24) + 0.5) * 24;
        const [near] = this.gather(k, cx, cz, r + 18, r + 18);
        list = near.map((p) => ({ x: p.x, y: p.y + (k.sink ?? 0) * p.s, z: p.z, r: (k.trunk?.[0] ?? 0.4) * p.s, kind: k.name, s: p.s * p.sy }));
        if (this.plantCache.size > 600) this.plantCache.clear();
        this.plantCache.set(key, list);
      }
      for (const p of list) if (Math.hypot(p.x - x, p.z - z) < r + p.r) out.push(p);
    }
    return out;
  }

  /** a trunk (or spire) whose circle comes within r of a ground point */
  trunkNear(x: number, z: number, r: number) {
    for (const p of this.plants(this.trunkKinds, x, z, r + 1.5)) if (Math.hypot(p.x - x, p.z - z) < r + p.r) return p;
    return null;
  }

  /** trunks within 40 m of the player are solid (cylinders), rebuilt as the player crosses 16 m cells */
  private solid(player: THREE.Vector3) {
    const ck = `${Math.floor(player.x / 16)}:${Math.floor(player.z / 16)}`;
    if (ck === this.colCell) return;
    this.colCell = ck;
    for (const c of this.colliders) this.phys.world.removeCollider(c, false);
    this.colliders = [];
    for (const k of this.kinds) {
      if (k.box) {
        const [near] = this.gather(k, player.x, player.z, 60, 60);
        for (const p of near) {
          const [hx, hy, hz] = k.box, s = p.s;
          _q.setFromAxisAngle(_Y, p.yaw);
          const d = RAPIER.ColliderDesc.cuboid(hx * s, hy * s * p.sy, hz * s).setTranslation(p.x, p.y + hy * s * p.sy, p.z)
            .setRotation({ x: _q.x, y: _q.y, z: _q.z, w: _q.w }).setCollisionGroups(groups(GROUP.WORLD, 0xffff));
          this.colliders.push(this.phys.world.createCollider(d));
        }
        continue;
      }
      if (!k.trunk) continue;
      const [near] = this.gather(k, player.x, player.z, 40, 40);
      for (const p of near) {
        const r = k.trunk[0] * p.s, h = k.trunk[1] * p.s * p.sy;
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
export function floatGeometry(src: THREE.BufferGeometry) {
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
