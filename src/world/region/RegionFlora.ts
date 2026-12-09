import * as THREE from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import { W } from '../../render/patch';
import { setRefract } from '../../render/Refraction';
import { hash2 } from '../../core/math';
import type { PhysicsWorld } from '../../physics/Physics';
import { GROUP, groups, RAPIER } from '../../physics/Physics';
import { materials } from '../../render/Materials';
import { Impostor } from './Impostor';

/*
 * The plants and loose rock round the viewer of a region (Part 2 directive: "non-repeating procedural
 * populations", LODs): every kind is planted on a world-aligned jittered lattice from the region's density maps, so
 * the same plant always stands in the same place, and drawn as instances in distance tiers (full models near,
 * reduced ones further out). The lattice cells round the camera are rebuilt only when the camera moves into another
 * cell. Trunks (and rock spires) near the player are solid. Fixed set pieces (floating islands, giant far spires)
 * are placed once.
 *
 * What a frame draws is kept small (Part 13):
 *  - every instance list is sorted each time the view turns or moves a little: the plants inside the view (with a
 *    margin) first, the main pass draws only those; the shadow pass draws the whole list (a tree behind the camera
 *    still throws its shadow into view);
 *  - trees and other tall kinds are drawn as impostors (Impostor.ts) beyond the shadow map's reach: one card each;
 *  - the close-up models (single leaves, carved rock) cast their shadows with the plain near model;
 *  - ground cover keeps a third of its pieces (blades, stones) beyond a few metres: the others shrink away into the
 *    ground, a few at a time, before the lighter model takes over;
 *  - a level-of-detail factor (the frame-rate governor's) pulls the tiers in when the GPU falls behind.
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
  /** wind sway of the tips (by height up the plant) */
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
  /** turned to the slope of the ground under it (ground-cover patches) */
  conform?: boolean;
  /** shrinks smoothly into the ground toward the edge of its radius (ground cover: no hard edge, no popping) */
  fade?: boolean;
  /**
   * close-up versions within r (m) of the viewer, ids by near variant: extras drawn on the near plants (a crown's
   * single leaves), or with `replace` finer models drawn instead of the near ones (carved rock, bevelled crystal)
   */
  detail?: { ids: string[]; r: number; replace?: boolean };
  /**
   * drawn as impostors (pictures of the near models, one card each) beyond r (m; never nearer than the shadow map's
   * reach for a kind that casts), out to r1; px: frame size in the atlas at high texture quality (default 128)
   */
  imp?: { r: number; px?: number };
}

/** where the parts come from: a loaded model, or several looked up in turn */
export interface PartSource { part(id: string): THREE.Object3D | undefined }

export interface FloraConfig {
  name: string;
  kinds: FloraKind[];
  /** densities 0..1 by map name at a map point */
  density(mx: number, mz: number): Record<string, number>;
  /** fixed set pieces: place(part id, map x, y (zone), map z, scale, yaw) */
  pieces?(place: (id: string, mx: number, y: number, mz: number, s: number, yaw: number, opts?: { tilt?: [number, number]; stretch?: number }) => void,
    height: (zx: number, zz: number) => number, oy: number, ox: number, oz: number): void;
}

/** a variant's geometry, one merged piece per material (src: the shared material it was made from); its bounding
 *  sphere in its own frame (centre, radius) */
interface Variant { parts: { geo: THREE.BufferGeometry; mat: THREE.Material; src: THREE.Material }[]; sphere: THREE.Vector4 }
interface Plant { x: number; y: number; z: number; yaw: number; s: number; v: number; hv: number; tx: number; tz: number; sy: number; d: number }
/** a planted lattice cell (everything but its tier), cached: the density maps and the ground height are not cheap */
interface Cell { x: number; z: number; y: number; yaw: number; s: number; hv: number; tx: number; tz: number; sy: number }

/**
 * One instance list (a kind's tier and variant): a mesh per material sharing one matrix buffer. The plants' matrices
 * are kept in gather order with their bounding spheres; the buffer the GPU reads holds those in view first (`vis` of
 * them: the main pass), then the rest and any shadow-only stand-ins (`all`: the shadow pass).
 */
interface Entry {
  meshes: THREE.InstancedMesh[];
  attr: THREE.InstancedBufferAttribute;
  cap: number;
  mats: Float32Array;
  sph: Float32Array;
  /** plants drawn in the main pass when in view, and in all with the shadow-only ones after them */
  main: number; all: number; vis: number;
  casts: boolean;
  /** the nearest plant's distance at the last rebuild, and the camera at the last sort: a list is sorted again once
   *  the camera has moved a tenth of that distance (the view's margin then still covers it) */
  minD: number;
  sx: number; sy: number; sz: number;
  dirty: boolean;
}

/** ground cover: the share of a patch's pieces kept beyond the lighter model's radius */
const KEEP = 0.34;

const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _p = new THREE.Vector3(), _s = new THREE.Vector3(),
  _Y = new THREE.Vector3(0, 1, 0), _ax = new THREE.Vector3(), _cp = new THREE.Vector3(), _cd = new THREE.Vector3(), _pm = new THREE.Matrix4(),
  _fr = new THREE.Frustum();

export class RegionFlora {
  group = new THREE.Group();
  private variants = new Map<string, Variant>();
  /** per kind, tier and variant */
  private entries = new Map<string, Entry>();
  private lastCell = new Map<string, string>();
  private colliders: RAPIER.Collider[] = [];
  private colCell = '';
  private swayMats = new Set<THREE.Material>();
  private density: number;
  private kinds: FloraKind[];
  private trunkKinds: string[];
  private plantCache = new Map<string, { x: number; y: number; z: number; r: number; kind: string; s: number }[]>();
  private cells = new Map<string, Map<number, Cell | null>>();
  /** impostors by near model id (null until their pictures are taken) */
  private imps = new Map<string, Impostor>();
  private impPending = new Set<string>();
  /** ground cover: per kind, x fade start, y fade end, z thinning start, w thinning end (m from the camera) */
  private cover = new Map<string, { value: THREE.Vector4 }>();
  /** how far from the camera near plants cast shadows (m): the reach of the sun's shadow map, set by the zone */
  shadowR = 90;
  /** level of detail 0.5..1 (the frame-rate governor's): scales the radii of the close-up, near and cover tiers */
  private lod = 1;
  private flags = new Uint8Array(1024);
  private cullDir = new THREE.Vector3();
  private cullProj = 0;

  constructor(private cfg: FloraConfig, model: PartSource, private height: (x: number, z: number) => number, private ox: number, private oz: number, private oy: number,
    private phys: PhysicsWorld, vegetation: number) {
    this.group.name = `${cfg.name}-flora`;
    this.kinds = cfg.kinds;
    this.trunkKinds = cfg.kinds.filter((k) => k.trunk).map((k) => k.name);
    this.density = Math.max(0.35, Math.min(1.4, vegetation));
    for (const k of this.kinds) {
      let cover: { value: THREE.Vector4 } | undefined;
      if (k.fade) { cover = { value: new THREE.Vector4() }; this.cover.set(k.name, cover); }
      for (const id of [...k.near, ...k.far, ...(k.detail?.ids ?? [])]) {
        if (this.variants.has(id)) continue;
        const v = this.variant(model, id, k.sway ?? 0, cover);
        this.variants.set(id, v);
        if (cover && k.near.includes(id)) this.variants.set(id + '~lite', lite(v));
      }
      if (k.imp) {
        const px = Math.round((k.imp.px ?? 128) * [0.5, 0.75, 1][Math.max(0, Math.min(2, materials.texQuality))]);
        for (const id of k.near) if (!this.imps.has(id)) {
          const v = this.variants.get(id)!;
          this.imps.set(id, new Impostor(v.parts.map((p) => ({ geo: p.geo, mat: p.src })), px));
          this.impPending.add(id);
        }
      }
    }
    this.setCover();
    cfg.pieces?.((id, mx, y, mz, s, yaw, o) => this.place(model, id, mx, y, mz, s, yaw, o), height, oy, ox, oz);
  }

  /** the level of detail (0.5..1): the close-up, near and ground-cover radii scale with it */
  setLod(l: number) {
    l = Math.max(0.5, Math.min(1, l));
    if (Math.abs(l - this.lod) < 0.01) return;
    this.lod = l;
    this.setCover();
    this.lastCell.clear();
  }
  get lodScale() { return this.lod; }
  /** whether every impostor's pictures have been taken */
  get ready() { return this.impPending.size === 0; }

  private setCover() {
    const s = Math.sqrt(this.density) * this.lod;
    for (const k of this.kinds) {
      const u = this.cover.get(k.name);
      if (!u) continue;
      const fr = Math.max(k.r0, k.r1) * s, rl = fr * 0.42;
      u.value.set(fr * 0.7, fr * 0.97, rl * 0.45, rl * 0.8);
    }
  }

  /** a part's meshes, merged per material, in the part's own frame */
  private variant(model: PartSource, id: string, sway: number, cover?: { value: THREE.Vector4 }): Variant {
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
    let top = 0.05;
    if (sway || cover) {
      // the sway weight: height up the plant (0 at the ground, 1 at its top), whatever its UVs hold
      for (const geos of byMat.values()) for (const g of geos) { g.computeBoundingBox(); top = Math.max(top, g.boundingBox!.max.y); }
      for (const geos of byMat.values()) for (const g of geos) {
        const pos = g.attributes.position, w = new Float32Array(pos.count);
        for (let i = 0; i < pos.count; i++) w[i] = Math.min(1, Math.max(0, pos.getY(i) / top));
        g.setAttribute('swayw', new THREE.BufferAttribute(w, 1));
      }
    }
    const parts: Variant['parts'] = [];
    let seed = 0;
    for (const [mat, geos] of byMat) {
      const g = mergeGeometries(geos, false);
      if (!g) continue;
      if (cover) islands(g, seed++);
      // (a low plant moves less far: the tips of a hand-high mat must not be laid flat)
      parts.push({ geo: g, mat: sway || cover ? this.swaying(mat, sway * Math.min(1, Math.max(0.2, top / 0.8)), cover) : mat, src: mat });
    }
    return { parts, sphere: boundSphere(parts.map((p) => p.geo)) };
  }

  /**
   * The wind moves the tips of grass and fronds (swayw: 0 at the base, 1 at the top); ground cover sinks into the
   * ground toward the edge of its radius, each patch shrinking to its root by its distance from the camera, and
   * beyond a few metres two pieces in three (by their rank) shrink to their own roots, a few at a time.
   */
  private swaying(mat: THREE.Material, amp: number, cover?: { value: THREE.Vector4 }) {
    const m = mat.clone() as THREE.MeshStandardMaterial;
    // ground cover lies everywhere round the camera: its crystal chips keep the plain see-through look (refraction
    // would make the renderer draw the whole scene twice wherever they lie)
    if (cover && m.userData.refract) { setRefract(m, false); m.userData.refract = false; }
    // (a clone keeps neither the world shading's compile hook nor its defines: carry both over)
    const prev = mat.onBeforeCompile;
    m.defines = { ...(mat as any).defines };
    m.onBeforeCompile = (sh, r) => {
      prev?.call(m, sh, r);
      sh.uniforms.uWind = W.uWind;
      if (cover) sh.uniforms.uCover = cover;
      sh.vertexShader = sh.vertexShader
        .replace('#include <common>', '#include <common>\nuniform vec4 uWind;\nattribute float swayw;' + (cover ? '\nuniform vec4 uCover;\nattribute float irank;\nattribute vec3 ipiv;' : ''))
        .replace('#include <begin_vertex>', `#include <begin_vertex>
          #ifdef USE_INSTANCING
          {
            vec3 org = ( instanceMatrix * vec4( 0.0, 0.0, 0.0, 1.0 ) ).xyz;
            float ph = org.x * 0.21 + org.z * 0.17;
            float tip = swayw * swayw;
            float gust = sin( uWind.z * 1.4 + ph ) * 0.6 + sin( uWind.z * 3.1 + ph * 2.3 ) * 0.25;
            transformed.x += ( uWind.x * ( 0.5 + gust ) + sin( uWind.z * 5.0 + ph * 3.0 ) * 0.15 ) * tip * ${(0.09 * amp).toFixed(3)} * ( 0.4 + uWind.w * 2.0 );
            transformed.z += ( uWind.y * ( 0.5 + gust ) + cos( uWind.z * 4.3 + ph * 2.0 ) * 0.15 ) * tip * ${(0.09 * amp).toFixed(3)} * ( 0.4 + uWind.w * 2.0 );
            ${cover ? `vec3 orgW = ( modelMatrix * vec4( org, 1.0 ) ).xyz;
            float dc = distance( orgW.xz, cameraPosition.xz );
            if ( irank >= ${KEEP.toFixed(2)} ) {
              float t = ( irank - ${KEEP.toFixed(2)} ) / ${(1 - KEEP).toFixed(2)};
              float a = mix( uCover.z, uCover.w, t * 0.7 );
              transformed = ipiv + ( transformed - ipiv ) * ( 1.0 - smoothstep( a, a + ( uCover.w - uCover.z ) * 0.3, dc ) );
            }
            transformed *= 1.0 - smoothstep( uCover.x, uCover.y, dc );` : ''}
          }
          #endif`);
    };
    m.customProgramCacheKey = () => (mat.customProgramCacheKey?.() ?? mat.name) + '|rgsway' + amp.toFixed(3) + (cover ? '|cover2' : '');
    this.swayMats.add(m);
    return m;
  }

  /** a fixed set piece at a map position */
  private place(model: PartSource, id: string, mx: number, y: number, mz: number, s: number, yaw: number, o?: { tilt?: [number, number]; stretch?: number }) {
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
    let cache = this.cells.get(k.name);
    if (!cache || cache.size > 120000) { cache = new Map(); this.cells.set(k.name, cache); }
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const key = i * 131071 + j;
      let c = cache.get(key);
      if (c === undefined) { c = this.cell(k, i, j, sp); cache.set(key, c); }
      if (!c) continue;
      const d = Math.hypot(c.x - cx, c.z - cz);
      if (d > r1) continue;
      const tier = d <= r0 ? 0 : 1;
      if (tier === 1 && !nf && !k.imp) continue;
      out[tier].push({ x: c.x, y: c.y, z: c.z, yaw: c.yaw, s: c.s, v: Math.floor(c.hv * (tier ? nf : nv)), hv: c.hv, tx: c.tx, tz: c.tz, sy: c.sy, d });
    }
    return out;
  }

  /** the plant of one lattice cell, or null where the density leaves it empty */
  private cell(k: FloraKind, i: number, j: number, sp: number): Cell | null {
    const seed = k.name.length * 131 + k.name.charCodeAt(0) + (k.seed ?? 0);
    const mx = (i + 0.15 + 0.7 * hash2(i * 3 + seed, j * 7 - seed)) * sp, mz = (j + 0.15 + 0.7 * hash2(i * 5 - seed, j * 11 + seed)) * sp;
    const dens = (this.cfg.density(mx, mz)[k.density] ?? 0) * (k.k ?? 1);
    if (hash2(i * 13 + seed * 3, j * 17 - seed) >= dens) return null;
    const x = mx - this.ox, z = mz - this.oz;
    const h = hash2(i * 19 - seed, j * 23 + seed);
    const s = k.scale[0] + (k.scale[1] - k.scale[0]) * hash2(i + seed * 7, j - seed * 5);
    const t = k.tilt ?? 0;
    let tx = t ? (hash2(i * 37 + seed, j * 41) - 0.5) * 2 * t : 0, tz = t ? (hash2(i * 43, j * 47 + seed) - 0.5) * 2 * t : 0;
    if (k.conform) {
      // turn the patch's up to the ground's normal: about the axis up x n by the angle between them
      const e = 0.6, gx = (this.height(x - e, z) - this.height(x + e, z)) / (2 * e), gz = (this.height(x, z - e) - this.height(x, z + e)) / (2 * e);
      const len = Math.hypot(gx, 1, gz), a = Math.acos(Math.min(1, 1 / len)), q = Math.hypot(gz, gx);
      if (q > 1e-6) { tx += (gz / q) * a; tz += (-gx / q) * a; }
    }
    const sy = k.stretch ? k.stretch[0] + (k.stretch[1] - k.stretch[0]) * hash2(i * 53 - seed, j * 59) : 1;
    const yaw = k.align !== undefined ? k.align + (h - 0.5) * 0.5 + (hash2(i * 61, j * 67 + seed) < 0.5 ? Math.PI : 0) : h * Math.PI * 2;
    return { x, z, y: this.height(x, z) - (k.sink ?? 0) * s, yaw, s, hv: hash2(i * 29, j * 31 + seed), tx, tz, sy };
  }

  /** the instance list of a key, grown to hold n (null if it does not exist and n is 0) */
  private ensure(key: string, v: Variant, n: number, casts: boolean): Entry | null {
    let e = this.entries.get(key);
    if (!e && n === 0) return null;
    if (e && e.cap >= n) return e;
    const cap = Math.max(16, Math.ceil(n * 1.3));
    const attr = new THREE.InstancedBufferAttribute(new Float32Array(cap * 16), 16);
    attr.setUsage(THREE.DynamicDrawUsage);
    if (e) {
      for (const m of e.meshes) { m.removeFromParent(); m.dispose(); }
      e.attr = attr; e.cap = cap; e.mats = new Float32Array(cap * 16); e.sph = new Float32Array(cap * 4);
    } else e = { meshes: [], attr, cap, mats: new Float32Array(cap * 16), sph: new Float32Array(cap * 4), main: 0, all: 0, vis: 0, casts, minD: 0, sx: 1e9, sy: 0, sz: 0, dirty: true };
    const ent = e;
    ent.meshes = v.parts.map((p) => {
      const m = new THREE.InstancedMesh(p.geo, p.mat, cap);
      m.instanceMatrix = attr;
      m.castShadow = casts && !p.mat.userData.noShadow; m.receiveShadow = !p.mat.userData.impostor;
      m.frustumCulled = false;
      m.count = 0;
      // the main pass draws the plants in view (the front of the buffer), the shadow pass all of them
      m.onBeforeRender = () => { m.count = ent.vis; };
      if (m.castShadow) m.onBeforeShadow = () => { m.count = ent.all; };
      this.group.add(m);
      return m;
    });
    this.entries.set(key, ent);
    return ent;
  }

  /** fill an instance list: the main plants, then plants drawn only into the shadow map */
  private fill(e: Entry, v: Variant, main: Plant[], shadowOnly: Plant[]) {
    const S = v.sphere;
    const cr = Math.hypot(S.x, S.z);
    let i = 0;
    for (const list of [main, shadowOnly]) for (const p of list) {
      _q.setFromAxisAngle(_Y, p.yaw);
      if (p.tx || p.tz) { _ax.set(p.tx, 0, p.tz); const a = _ax.length(); _q2.setFromAxisAngle(_ax.divideScalar(a), a); _q.premultiply(_q2); }
      _m.compose(_p.set(p.x, p.y, p.z), _q, _s.set(p.s, p.s * p.sy, p.s));
      _m.toArray(e.mats, i * 16);
      const o = i * 4;
      e.sph[o] = p.x; e.sph[o + 1] = p.y + S.y * p.s * p.sy; e.sph[o + 2] = p.z;
      e.sph[o + 3] = (S.w * Math.max(1, p.sy) + cr) * p.s;
      i++;
    }
    e.main = main.length;
    e.all = main.length + shadowOnly.length;
    let md = 1e9;
    for (const p of main) md = Math.min(md, p.d);
    e.minD = main.length ? md : 0;
    e.dirty = true;
  }

  update(cam: THREE.Vector3, player: THREE.Vector3) {
    // impostors whose textures have arrived: take their pictures (a few per frame) and redraw their kinds
    if (this.impPending.size) {
      let n = 0;
      for (const id of this.impPending) {
        if (n >= 2) break;
        if (this.imps.get(id)!.bake()) {
          this.impPending.delete(id);
          n++;
          for (const k of this.kinds) if (k.imp && k.near.includes(id)) this.lastCell.delete(k.name);
        }
      }
    }
    const sd = Math.sqrt(this.density), L = this.lod;
    for (const k of this.kinds) {
      // rebuild when the camera has moved a fraction of the near radius (ground cover: every 2 m, so that its
      // pieces have shrunk away before the lighter model takes over)
      const cs = k.fade ? 2 : Math.max(4, Math.min(k.r0, k.detail?.r ?? k.r0) * 0.25 * L);
      const ck = `${Math.floor(cam.x / cs)}:${Math.floor(cam.z / cs)}`;
      if (this.lastCell.get(k.name) === ck) continue;
      this.lastCell.set(k.name, ck);
      const lk = k.imp ? 1 : L;
      const r0 = k.r0 * sd * lk, r1 = Math.max(r0, k.r1 * sd * lk);
      const [near0, far0] = this.gather(k, cam.x, cam.z, r0, r1);
      const casts = k.shadow !== false;
      // tiers: [tier, main plants, shadow-only plants, ids, casts]
      const tiers: [number, Plant[], Plant[], string[], boolean][] = [];
      let near = near0, far = far0;
      // impostors beyond rI (once their pictures are taken; before that the far models, or the near ones)
      if (k.imp) {
        const rI = Math.max(k.imp.r * sd * L, casts ? this.shadowR : 0);
        const all = near0.concat(far0);
        for (const p of all) p.v = Math.floor(p.hv * k.near.length);
        near = all.filter((p) => p.d <= rI);
        const out = all.filter((p) => p.d > rI);
        const ready = k.near.every((id) => this.imps.get(id)!.ready);
        if (ready) {
          tiers.push([4, out, [], k.near, false]);
          far = [];
        } else if (k.far.length) {
          for (const p of out) p.v = Math.floor(p.hv * k.far.length);
          far = out;
        } else { near = all; far = []; }
      }
      let hdShadow: Plant[] = [];
      if (k.detail) {
        const rd = Math.min(r0, k.detail.r * sd * L);
        const close = near.filter((p) => p.d <= rd);
        if (k.detail.replace) {
          near = near.filter((p) => p.d > rd);
          // the close-up models cast their shadows with the near model
          if (casts) hdShadow = close;
        }
        tiers.push([2, close, [], k.detail.ids, false]);
      }
      if (k.fade) {
        // ground cover: full patches near, the lighter ones (a third of the pieces) further out
        const rl = Math.max(k.r0, k.r1) * sd * L * 0.42;
        tiers.push([0, near.filter((p) => p.d <= rl), [], k.near, false], [5, near.filter((p) => p.d > rl), [], k.near.map((id) => id + '~lite'), false]);
      } else {
        // near plants beyond the shadow map's reach are drawn without casting (tier 3): they would only be drawn a
        // second time into the shadow map, outside it
        const rs = this.shadowR;
        tiers.push(
          [0, casts ? near.filter((p) => p.d <= rs) : near, hdShadow, k.near, casts],
          [3, casts ? near.filter((p) => p.d > rs) : [], [], k.near, false],
        );
      }
      tiers.push([1, far, [], k.far, false]);
      for (const [tier, plants, shadowOnly, ids, tc] of tiers) {
        ids.forEach((id, vi) => {
          const v = tier === 4 ? this.impVariant(id) : this.variants.get(id);
          if (!v) return;
          const mine = plants.filter((p) => p.v === vi), sh = shadowOnly.filter((p) => p.v === vi);
          const e = this.ensure(`${k.name}:${tier}:${id}`, v, mine.length + sh.length, tc);
          if (e) this.fill(e, v, mine, sh);
        });
      }
    }
    this.solid(player);
  }

  private impVariants = new Map<string, Variant>();
  /** the card "variant" of an impostor */
  private impVariant(id: string): Variant | undefined {
    let v = this.impVariants.get(id);
    if (v) return v;
    const imp = this.imps.get(id);
    if (!imp?.material) return undefined;
    imp.material.userData.impostor = true;
    v = { parts: [{ geo: imp.geo, mat: imp.material, src: imp.material }], sphere: imp.sphere };
    this.impVariants.set(id, v);
    return v;
  }

  /**
   * Sort every instance list for the camera of this frame (called after the camera is final): the plants in view
   * first, the view widened by a margin of about 11 degrees and 1.5 m. A list is sorted again when it was rebuilt,
   * when the view turns more than 4 degrees or its field changes, and when the camera has moved a tenth of the
   * distance to the list's nearest plant (at least 0.75 m): together less than the margin.
   */
  cull(camera: THREE.Camera) {
    camera.getWorldPosition(_cp);
    camera.getWorldDirection(_cd);
    const pe = camera.projectionMatrix.elements, pj = pe[0] * 7 + pe[5];
    const turned = _cd.dot(this.cullDir) < 0.9976 || Math.abs(pj - this.cullProj) > 1e-4;
    if (turned) { this.cullDir.copy(_cd); this.cullProj = pj; }
    let framed = false;
    for (const e of this.entries.values()) {
      if (!e.dirty && !turned) {
        const dx = _cp.x - e.sx, dy = _cp.y - e.sy, dz = _cp.z - e.sz, lim = Math.max(0.75, e.minD * 0.1);
        if (dx * dx + dy * dy + dz * dz < lim * lim) continue;
      }
      if (!framed) { _fr.setFromProjectionMatrix(_pm.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse)); framed = true; }
      this.sortEntry(e);
    }
  }

  private sortEntry(e: Entry) {
    const pl = _fr.planes, sph = e.sph, src = e.mats, out = e.attr.array as Float32Array;
    if (this.flags.length < e.main) this.flags = new Uint8Array(e.main * 2);
    const fl = this.flags;
    const cx = _cp.x, cy = _cp.y, cz = _cp.z;
    let w = 0;
    for (let i = 0; i < e.main; i++) {
      const o = i * 4, x = sph[o], y = sph[o + 1], z = sph[o + 2];
      const dx = x - cx, dy = y - cy, dz = z - cz;
      const mg = -(sph[o + 3] + 1.5 + Math.sqrt(dx * dx + dy * dy + dz * dz) * 0.2);
      let ok = 1;
      for (let k = 0; k < 4; k++) {
        const p = pl[k], n = p.normal;
        if (n.x * x + n.y * y + n.z * z + p.constant < mg) { ok = 0; break; }
      }
      fl[i] = ok;
      if (ok) { copy16(src, i * 16, out, w * 16); w++; }
    }
    e.vis = w;
    if (e.casts) {
      for (let i = 0; i < e.main; i++) if (!fl[i]) { copy16(src, i * 16, out, w * 16); w++; }
      for (let i = e.main; i < e.all; i++) { copy16(src, i * 16, out, w * 16); w++; }
    }
    e.attr.clearUpdateRanges();
    if (w) { e.attr.addUpdateRange(0, w * 16); e.attr.needsUpdate = true; }
    for (const m of e.meshes) {
      m.count = e.vis;
      // an empty list is not drawn at all (an empty crystal list would still make the renderer draw the scene a
      // second time for refraction)
      m.visible = m.castShadow ? e.all > 0 : e.vis > 0;
    }
    e.sx = cx; e.sy = cy; e.sz = cz;
    e.dirty = false;
  }

  /** triangles the lists hold for the main pass and the shadow pass (tests and the benchmark) */
  stats() {
    let main = 0, shadow = 0, calls = 0;
    for (const e of this.entries.values()) for (const m of e.meshes) {
      const g = m.geometry, t = (g.index ? g.index.count : g.attributes.position.count) / 3;
      if (e.vis) { main += t * e.vis; calls++; }
      if (m.castShadow && e.all) shadow += t * e.all;
    }
    return { main: Math.round(main), shadow: Math.round(shadow), calls };
  }

  /** per list: key, plants in view, all, triangles in view (tests) */
  breakdown() {
    const out: [string, number, number, number][] = [];
    for (const [key, e] of this.entries) {
      let t = 0;
      for (const m of e.meshes) { const g = m.geometry; t += ((g.index ? g.index.count : g.attributes.position.count) / 3) * e.vis; }
      if (e.all) out.push([key, e.vis, e.all, Math.round(t)]);
    }
    return out.sort((a, b) => b[3] - a[3]);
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
    for (const e of this.entries.values()) for (const m of e.meshes) m.dispose();
    this.entries.clear();
    const geos = new Set<THREE.BufferGeometry>();
    for (const v of this.variants.values()) for (const p of v.parts) geos.add(p.geo);
    for (const g of geos) g.dispose();
    for (const m of this.swayMats) m.dispose();
    for (const i of this.imps.values()) i.dispose();
    this.imps.clear();
    this.group.removeFromParent();
  }
}

function copy16(a: Float32Array, i: number, b: Float32Array, j: number) {
  for (let k = 0; k < 16; k++) b[j + k] = a[i + k];
}

/** the bounding sphere of geometries in one frame: centre, radius */
function boundSphere(geos: THREE.BufferGeometry[]) {
  const box = new THREE.Box3();
  for (const g of geos) { g.computeBoundingBox(); box.union(g.boundingBox!); }
  if (box.isEmpty()) return new THREE.Vector4(0, 0, 0, 1);
  const c = box.getCenter(new THREE.Vector3());
  let r2 = 0;
  const v = new THREE.Vector3();
  for (const g of geos) {
    const pos = g.attributes.position;
    for (let i = 0; i < pos.count; i++) r2 = Math.max(r2, v.fromBufferAttribute(pos, i).distanceToSquared(c));
  }
  return new THREE.Vector4(c.x, c.y, c.z, Math.sqrt(r2));
}

/**
 * The separate pieces of a ground-cover patch (blades, stems, stones: the connected parts of its mesh): each gets a
 * rank (0..1, by a hash) and its root (its lowest point), as vertex attributes.
 */
function islands(g: THREE.BufferGeometry, seed: number) {
  const pos = g.attributes.position, n = pos.count;
  const parent = new Int32Array(n);
  for (let i = 0; i < n; i++) parent[i] = i;
  const find = (a: number) => { while (parent[a] !== a) { parent[a] = parent[parent[a]]; a = parent[a]; } return a; };
  const idx = g.index;
  if (idx) for (let t = 0; t < idx.count; t += 3) {
    const a = find(idx.getX(t)), b = find(idx.getX(t + 1)), c = find(idx.getX(t + 2));
    parent[b] = a; parent[find(c)] = a;
  } else for (let t = 0; t < n; t += 3) { parent[t + 1] = t; parent[t + 2] = t; }
  // vertices at the same place belong to the same piece (meshes split at seams)
  const at = new Map<string, number>();
  for (let i = 0; i < n; i++) {
    const key = `${pos.getX(i).toFixed(4)},${pos.getY(i).toFixed(4)},${pos.getZ(i).toFixed(4)}`;
    const j = at.get(key);
    if (j === undefined) at.set(key, i); else { const a = find(i), b = find(j); if (a !== b) parent[a] = b; }
  }
  // each piece's lowest vertex (it shrinks into that) and its extent
  const low = new Map<number, number>(), box = new Map<number, number[]>();
  for (let i = 0; i < n; i++) {
    const r = find(i), l = low.get(r), x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
    if (l === undefined || y < pos.getY(l)) low.set(r, i);
    const b = box.get(r);
    if (!b) box.set(r, [x, y, z, x, y, z]);
    else { b[0] = Math.min(b[0], x); b[1] = Math.min(b[1], y); b[2] = Math.min(b[2], z); b[3] = Math.max(b[3], x); b[4] = Math.max(b[4], y); b[5] = Math.max(b[5], z); }
  }
  // ranked by size, largest first (a little jitter mixes pieces of about the same size): the kept share at a distance
  // is the cushions, stones and tufts that still read there, and the small bits (sprigs, grit, single blades) go first
  const roots = [...box.keys()].map((r) => {
    const b = box.get(r)!;
    return { r, k: Math.max(b[3] - b[0], b[4] - b[1], b[5] - b[2]) * (0.8 + 0.4 * hash2(r * 7 + seed * 131, r * 13 - seed * 71)) };
  }).sort((a, b) => b.k - a.k);
  const rk = new Map<number, number>();
  roots.forEach((o, i) => rk.set(o.r, (i + 0.5) / roots.length));
  const rank = new Float32Array(n), piv = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) {
    const r = find(i), l = low.get(r)!;
    rank[i] = rk.get(r)!;
    piv[i * 3] = pos.getX(l); piv[i * 3 + 1] = pos.getY(l); piv[i * 3 + 2] = pos.getZ(l);
  }
  g.setAttribute('irank', new THREE.BufferAttribute(rank, 1));
  g.setAttribute('ipiv', new THREE.BufferAttribute(piv, 3));
}

/** the lighter model of a ground-cover patch: only the pieces kept at a distance (sharing the full model's buffers) */
function lite(v: Variant): Variant {
  const parts = v.parts.map((p) => {
    const g = new THREE.BufferGeometry();
    for (const [name, a] of Object.entries(p.geo.attributes)) g.setAttribute(name, a);
    const rank = p.geo.attributes.irank as THREE.BufferAttribute, idx = p.geo.index;
    const keep: number[] = [];
    if (idx) for (let t = 0; t < idx.count; t += 3) { if (rank.getX(idx.getX(t)) < KEEP) keep.push(idx.getX(t), idx.getX(t + 1), idx.getX(t + 2)); }
    g.setIndex(keep);
    return { geo: g, mat: p.mat, src: p.src };
  }).filter((p) => (p.geo.index?.count ?? 0) > 0);
  return { parts, sphere: v.sphere };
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
