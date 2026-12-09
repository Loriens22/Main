import * as THREE from 'three';
import { materials } from '../../render/Materials';
import { patchWorldMaterial } from '../../render/patch';
import { GROUP, groups, PhysicsWorld, RAPIER } from '../../physics/Physics';
import { buildChunk, ChunkData, ChunkRequest } from './chunk';
import { terrainSource, TerrainSource } from './sources';

export interface TerrainLayers {
  /** texture set names for the four splat layers + the slope (rock) layer */
  sets: [string, string, string, string, string];
  /** metres per texture repeat for each */
  tiles: [number, number, number, number, number];
  /** colour multipliers */
  tints?: [number, number, number][];
  /** what the aux channel means: distant crop canopy on Earth; on Nivalith the second rock tint (blue ice cliffs and
   *  fracture walls where aux is 1, the first tint's obsidian elsewhere); none elsewhere */
  aux?: 'crop' | 'rock2' | 'none';
  /** the crop canopy's colour, or the second rock tint */
  cropColor?: [number, number, number];
  rockSlope?: [number, number];
  /**
   * height-based blending (0..1): the layers' baked heights (ORM blue, the Asterion sets baked in Blender) decide
   * which shows where they meet (sand settles between the stones, moss tops rise over the mud); 0 for the older
   * sets whose blue channel is not a height
   */
  heightBlend?: number;
}

export interface TerrainOptions {
  source: string;
  layers: TerrainLayers;
  rootSize?: number;
  minSize?: number;
  resolution?: number;
  /** distance / size ratio below which a node splits */
  detail?: number;
  maxBuildsPerFrame?: number;
}

interface Node {
  x0: number; z0: number; size: number; level: number;
  children: Node[] | null;
  mesh: THREE.Mesh | null;
  pending: number; // request id or 0
  minY: number; maxY: number;
  visible: boolean;
  lastUsed: number;
}

/** A placeholder texture array: one texel of a neutral value per layer */
function neutralArray(rgba: [number, number, number, number], layers: number, srgb: boolean) {
  const d = new Uint8Array(4 * layers);
  for (let i = 0; i < layers; i++) d.set(rgba, i * 4);
  const t = new THREE.DataArrayTexture(d, 1, 1, layers);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
  t.needsUpdate = true;
  return t;
}

const TEX = (set: string, map: string) => `${import.meta.env.BASE_URL}assets/textures/${set}_${map}.webp`;

/**
 * Drops a layer array's CPU copy once it is on the GPU. Defined here, outside the loader, on purpose: a callback made
 * inside the loop would keep that loop's whole scope alive, the pixel array with it (the five 2048-px layers of each
 * map kind are 80 MB).
 */
function dropCpuCopy(t: THREE.Texture) { (t.image as { data: unknown }).data = null; }

/** Quadtree level-of-detail terrain streamed around the camera, meshed in a worker. */
export class Terrain {
  group = new THREE.Group();
  /** an opening in the rendered ground: (x, z, radius, only above this height); radius 0 = none */
  hole = new THREE.Vector4(0, 0, 0, 0);
  source: TerrainSource;
  material: THREE.MeshStandardMaterial;
  private root: Node;
  private worker: Worker;
  private nextId = 1;
  private requests = new Map<number, Node>();
  private inFlight = 0;
  private opts: Required<Omit<TerrainOptions, 'layers' | 'source'>> & { layers: TerrainLayers; source: string };
  private frame = 0;
  private cam = new THREE.Vector3();
  private uniforms: Record<string, THREE.IUniform> = {};
  // collision
  private colTiles = new Map<string, { collider: RAPIER.Collider; used: number }>();
  readonly colSize = 48;
  readonly colStep = 2;
  ready = false;

  constructor(private phys: PhysicsWorld, o: TerrainOptions) {
    this.opts = { rootSize: 32768, minSize: 64, resolution: 32, detail: 1.55, maxBuildsPerFrame: 4, ...o };
    this.source = terrainSource(o.source);
    this.worker = new Worker(new URL('./terrainWorker.ts', import.meta.url), { type: 'module' });
    this.worker.onmessage = (e: MessageEvent<ChunkData>) => this.onChunk(e.data);
    const R = this.opts.rootSize;
    this.root = this.makeNode(-R / 2, -R / 2, R, 0);
    this.material = this.makeMaterial();
    this.group.name = 'terrain';
  }

  private makeNode(x0: number, z0: number, size: number, level: number): Node {
    return { x0, z0, size, level, children: null, mesh: null, pending: 0, minY: -50, maxY: 400, visible: false, lastUsed: 0 };
  }

  // ---------------------------------------------------------------------------------- material
  /**
   * The five layers of each map kind (colour, normal, occlusion-roughness) as one texture array each: three texture
   * units instead of fifteen. (Fifteen separate textures plus the shadow and environment maps came to 18 units, more
   * than the 16 most GPUs allow a shader, mobile and desktop browsers alike: there the ground did not draw at all.)
   * Until the images arrive the arrays hold one neutral texel per layer.
   */
  private makeMaterial() {
    const L = this.opts.layers;
    const tints = (L.tints ?? [[1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1]]).map((c) => new THREE.Vector3(...c));
    const n = L.sets.length;
    this.uniforms = {
      tA: { value: neutralArray([150, 140, 125, 255], n, true) },
      tN: { value: neutralArray([128, 128, 255, 255], n, false) },
      tO: { value: neutralArray([255, 230, 0, 255], n, false) },
      uTile: { value: L.tiles.map((t) => 1 / t) },
      uTint: { value: tints },
      uCrop: { value: new THREE.Vector4(...(L.cropColor ?? [0.19, 0.3, 0.09]), L.aux === 'crop' ? 1 : L.aux === 'rock2' ? 2 : 0) },
      uRock: { value: new THREE.Vector2(...(L.rockSlope ?? [0.5, 0.72])) },
      uHole: { value: this.hole },
      uHB: { value: L.heightBlend ?? 0 },
    };
    const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 1, metalness: 0 });
    // high texture quality: the anti-tiling second frame and the close-up detail normal
    const hq = materials.texQuality >= 2;
    if (hq) m.defines = { ...(m.defines ?? {}), TERRAIN_HQ: '' };
    patchWorldMaterial(m, { dirt: 0, wear: 0, dust: 1 }, { vao: false });
    const prev = m.onBeforeCompile;
    m.onBeforeCompile = (shader, renderer) => {
      prev.call(m, shader, renderer);
      Object.assign(shader.uniforms, this.uniforms);
      shader.vertexShader = shader.vertexShader
        .replace('#include <common>', '#include <common>\nattribute vec4 splat;\nattribute float aux;\nvarying vec4 vSplat;\nvarying float vAux;\nvarying vec3 vWN;')
        .replace('#include <project_vertex>', '#include <project_vertex>\nvSplat = splat;\nvAux = aux;\nvWN = normalize( mat3( modelMatrix ) * normal );');
      shader.fragmentShader = shader.fragmentShader
        .replace('#include <common>', '#include <common>\n' + TERRAIN_PARS)
        .replace('#include <map_fragment>', TERRAIN_ALBEDO)
        .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = terrRough;')
        .replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n' + TERRAIN_NORMAL);
    };
    m.customProgramCacheKey = () => 'terrain|' + L.sets.join(',') + (L.aux ?? '') + (hq ? '|hq' : '');
    // if this shader cannot run on a device, the renderer swaps in the plain version below for every chunk
    m.userData.fallback = () => this.fallbackMaterial();
    m.userData.onFallback = (fb: THREE.MeshStandardMaterial) => { this.material = fb; };
    void this.loadLayers();
    return m;
  }

  /** Plain stand-in: the five layers' average colours blended by the same weights, rock on steep slopes. */
  private fallbackMaterial() {
    const L = this.opts.layers;
    const tints = (L.tints ?? [[1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1]]);
    const cols = this.layerAvg.map((c, i) => new THREE.Vector3(c.r * tints[i][0], c.g * tints[i][1], c.b * tints[i][2]));
    const m = new THREE.MeshStandardMaterial({ name: 'terrain (fallback)', color: 0xffffff, roughness: 0.95, metalness: 0 });
    m.onBeforeCompile = (shader) => {
      shader.uniforms.uCol = { value: cols };
      shader.uniforms.uRock = { value: new THREE.Vector2(...(L.rockSlope ?? [0.5, 0.72])) };
      shader.vertexShader = shader.vertexShader
        .replace('#include <common>', '#include <common>\nattribute vec4 splat;\nvarying vec4 vSplat;\nvarying float vUpN;')
        .replace('#include <project_vertex>', '#include <project_vertex>\nvSplat = splat;\nvUpN = normalize( mat3( modelMatrix ) * normal ).y;');
      shader.fragmentShader = shader.fragmentShader
        .replace('#include <common>', '#include <common>\nuniform vec3 uCol[5];\nuniform vec2 uRock;\nvarying vec4 vSplat;\nvarying float vUpN;')
        .replace('#include <map_fragment>', `{
          float rock = smoothstep( uRock.x, uRock.y, 1.0 - clamp( vUpN, 0.0, 1.0 ) );
          vec4 w = vSplat * ( 1.0 - rock );
          float ws = w.x + w.y + w.z + w.w + rock + 1e-4;
          diffuseColor.rgb = ( uCol[0] * w.x + uCol[1] * w.y + uCol[2] * w.z + uCol[3] * w.w + uCol[4] * rock ) / ws;
        }`);
    };
    m.customProgramCacheKey = () => 'terrain-fallback';
    return m;
  }

  private disposed = false;
  /** average colour of each layer (linear), for the fallback material */
  private layerAvg = [0, 1, 2, 3, 4].map(() => new THREE.Color(0.45, 0.4, 0.33));

  /** Load each map kind's five images and pack them, full size, into a texture array (rows flipped as flipY would). */
  private async loadLayers() {
    const L = this.opts.layers;
    const loader = new THREE.ImageLoader();
    for (const [key, map, srgb] of [['tA', 'albedo', true], ['tN', 'normal', false], ['tO', 'orm', false]] as [string, string, boolean][]) {
      let imgs: HTMLImageElement[];
      try { imgs = await Promise.all(L.sets.map((set) => loader.loadAsync(TEX(set, map)))); } catch (e) { console.warn('terrain textures', e); continue; }
      if (this.disposed) return;
      // the layer resolution follows the texture-quality setting (2048-px sets are drawn at 1024 on medium, 512 on
      // low; the occlusion-roughness-height maps at half that)
      const q = materials.texQuality;
      const cap = (q >= 2 ? 2048 : q === 1 ? 1024 : 512) / (key === 'tO' ? 2 : 1);
      const size = Math.min(cap, Math.max(...imgs.map((im) => im.width)));
      const cv = document.createElement('canvas');
      cv.width = cv.height = size;
      const ctx = cv.getContext('2d', { willReadFrequently: true })!;
      ctx.imageSmoothingQuality = 'high';
      const row = size * 4, data = new Uint8Array(row * size * imgs.length);
      imgs.forEach((im, layer) => {
        ctx.clearRect(0, 0, size, size);
        ctx.drawImage(im, 0, 0, size, size);
        const px = ctx.getImageData(0, 0, size, size).data;
        const base = layer * row * size;
        for (let y = 0; y < size; y++) data.set(px.subarray(y * row, (y + 1) * row), base + (size - 1 - y) * row);
        if (key === 'tA') {
          // the layer's average colour, for the plain stand-in material
          let r = 0, g = 0, b = 0, n = 0;
          for (let i = 0; i < px.length; i += 4 * 61) { r += px[i]; g += px[i + 1]; b += px[i + 2]; n++; }
          this.layerAvg[layer].setRGB(r / n / 255, g / n / 255, b / n / 255, THREE.SRGBColorSpace);
        }
      });
      const t = new THREE.DataArrayTexture(data, size, size, imgs.length);
      t.format = THREE.RGBAFormat;
      t.type = THREE.UnsignedByteType;
      t.wrapS = t.wrapT = THREE.RepeatWrapping;
      t.magFilter = THREE.LinearFilter;
      t.minFilter = THREE.LinearMipmapLinearFilter;
      t.generateMipmaps = true;
      t.anisotropy = materials.anisotropy;
      t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
      // once on the GPU the CPU copy is not needed
      t.onUpdate = dropCpuCopy;
      t.needsUpdate = true;
      const old = this.uniforms[key].value as THREE.Texture;
      this.uniforms[key].value = t;
      old.dispose();
    }
  }

  // ---------------------------------------------------------------------------------- streaming
  private onChunk(d: ChunkData) {
    const node = this.requests.get(d.id);
    this.requests.delete(d.id);
    this.inFlight--;
    if (!node || node.pending !== d.id) return;
    node.pending = 0;
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(d.positions, 3));
    g.setAttribute('normal', new THREE.BufferAttribute(d.normals, 3));
    g.setAttribute('splat', new THREE.BufferAttribute(d.splat, 4, true));
    g.setAttribute('aux', new THREE.BufferAttribute(d.aux, 1, true));
    g.setIndex(new THREE.BufferAttribute(d.index, 1));
    const cy = (d.minY + d.maxY) / 2;
    g.boundingSphere = new THREE.Sphere(new THREE.Vector3(node.size / 2, cy, node.size / 2), Math.hypot(node.size * 0.7072, (d.maxY - d.minY) / 2 + 1));
    g.boundingBox = new THREE.Box3(new THREE.Vector3(0, d.minY, 0), new THREE.Vector3(node.size, d.maxY, node.size));
    const mesh = new THREE.Mesh(g, this.material);
    mesh.position.set(node.x0, 0, node.z0);
    mesh.receiveShadow = true;
    mesh.castShadow = false;
    mesh.matrixAutoUpdate = false;
    mesh.updateMatrix();
    mesh.visible = false;
    node.mesh = mesh;
    node.minY = d.minY;
    node.maxY = d.maxY;
    this.group.add(mesh);
  }

  private request(node: Node) {
    if (node.pending || node.mesh) return;
    const id = this.nextId++;
    node.pending = id;
    this.requests.set(id, node);
    this.inFlight++;
    const req: ChunkRequest = { id, source: this.opts.source, x0: node.x0, z0: node.z0, size: node.size, n: this.opts.resolution, skirt: node.size * 0.04 + 0.5 };
    this.worker.postMessage(req);
  }

  private dist(node: Node) {
    const c = this.cam;
    const dx = Math.max(node.x0 - c.x, 0, c.x - (node.x0 + node.size));
    const dz = Math.max(node.z0 - c.z, 0, c.z - (node.z0 + node.size));
    const dy = Math.max(node.minY - c.y, 0, c.y - node.maxY);
    return Math.hypot(dx, dy, dz);
  }

  private disposeNode(node: Node, self: boolean) {
    if (node.children) {
      for (const ch of node.children) this.disposeNode(ch, true);
      node.children = null;
    }
    if (self) {
      if (node.mesh) {
        this.group.remove(node.mesh);
        node.mesh.geometry.dispose();
        node.mesh = null;
      }
      if (node.pending) { this.requests.delete(node.pending); node.pending = 0; }
    }
  }

  private want: { node: Node; pri: number }[] = [];

  private ask(node: Node) {
    if (node.pending || node.mesh) return;
    // coarse tiles first (fast full coverage), then nearest
    this.want.push({ node, pri: this.dist(node) / node.size - node.size * 1e-4 });
  }

  /** Returns true if this node (or its descendants) fully covers its area with ready meshes. */
  private select(node: Node, budget: { n: number }): boolean {
    node.lastUsed = this.frame;
    const wantSplit = node.size > this.opts.minSize && this.dist(node) < node.size * this.opts.detail;
    if (wantSplit) {
      if (!node.children) {
        const h = node.size / 2;
        node.children = [
          this.makeNode(node.x0, node.z0, h, node.level + 1), this.makeNode(node.x0 + h, node.z0, h, node.level + 1),
          this.makeNode(node.x0, node.z0 + h, h, node.level + 1), this.makeNode(node.x0 + h, node.z0 + h, h, node.level + 1),
        ];
        for (const ch of node.children) { ch.minY = node.minY; ch.maxY = node.maxY; }
      }
      let all = true;
      for (const ch of node.children) if (!this.select(ch, budget)) all = false;
      if (all) {
        if (node.mesh) node.mesh.visible = false;
        return true;
      }
      // children not ready: keep showing this node (if available) and hide the children for now
      for (const ch of node.children) this.hide(ch);
      if (node.mesh) { node.mesh.visible = true; return true; }
      this.ask(node);
      return false;
    }
    // leaf at this distance
    if (node.children) {
      // collapse once our own mesh is ready
      if (node.mesh) this.disposeNode(node, false);
      else {
        let all = true;
        for (const ch of node.children) if (!this.selectAsIs(ch)) all = false;
        this.ask(node);
        return all;
      }
    }
    if (node.mesh) { node.mesh.visible = true; return true; }
    this.ask(node);
    return false;
  }

  private selectAsIs(node: Node): boolean {
    if (node.children) {
      let all = true;
      for (const ch of node.children) if (!this.selectAsIs(ch)) all = false;
      if (all) { if (node.mesh) node.mesh.visible = false; return true; }
    }
    if (node.mesh) { node.mesh.visible = true; return true; }
    return false;
  }

  private hide(node: Node) {
    if (node.mesh) node.mesh.visible = false;
    if (node.children) for (const ch of node.children) this.hide(ch);
  }

  update(camPos: THREE.Vector3) {
    this.frame++;
    this.cam.copy(camPos);
    const budget = { n: Math.max(0, this.opts.maxBuildsPerFrame - this.inFlight) };
    this.want.length = 0;
    const covered = this.select(this.root, budget);
    if (this.want.length && budget.n > 0) {
      this.want.sort((a, b) => a.pri - b.pri);
      for (let i = 0; i < this.want.length && budget.n > 0; i++) { this.request(this.want[i].node); budget.n--; }
    }
    if (covered && this.inFlight === 0 && this.want.length === 0) this.ready = true;
  }

  /** Fraction of streaming work still outstanding (for the loading screen). */
  get busy() { return this.inFlight; }

  setDetail(mult: number) { this.opts.detail = 1.55 * mult; }

  // ---------------------------------------------------------------------------------- collision
  /** Make sure exact-resolution collision exists around a point (player, vehicles). Synchronous. */
  ensureCollision(x: number, z: number, radius = 30) {
    const S = this.colSize;
    const i0 = Math.floor((x - radius) / S), i1 = Math.floor((x + radius) / S);
    const j0 = Math.floor((z - radius) / S), j1 = Math.floor((z + radius) / S);
    for (let i = i0; i <= i1; i++) for (let j = j0; j <= j1; j++) {
      const key = i + ',' + j;
      const t = this.colTiles.get(key);
      if (t) { t.used = this.frame; continue; }
      const d = buildChunk(this.source, { id: 0, source: '', x0: i * S, z0: j * S, size: S, n: S / this.colStep, skirt: 0 });
      const verts = d.positions;
      for (let k = 0; k < verts.length; k += 3) { verts[k] += i * S; verts[k + 2] += j * S; }
      if (d.index.length < 3) continue;
      const desc = RAPIER.ColliderDesc.trimesh(verts, Uint32Array.from(d.index)).setFriction(1.0).setCollisionGroups(groups(GROUP.WORLD, 0xffff));
      const collider = this.phys.world.createCollider(desc);
      this.colTiles.set(key, { collider, used: this.frame });
    }
    if (this.colTiles.size > 80) {
      for (const [k, t] of this.colTiles) {
        if (this.frame - t.used > 600) { this.phys.world.removeCollider(t.collider, false); this.colTiles.delete(k); }
      }
    }
  }

  height(x: number, z: number) { return this.source.height(x, z); }

  normal(x: number, z: number, out: THREE.Vector3) {
    const e = 0.6;
    const hx = this.source.height(x + e, z) - this.source.height(x - e, z);
    const hz = this.source.height(x, z + e) - this.source.height(x, z - e);
    return out.set(-hx, 2 * e, -hz).normalize();
  }

  dispose() {
    this.disposed = true;
    for (const k of ['tA', 'tN', 'tO']) (this.uniforms[k]?.value as THREE.Texture | undefined)?.dispose();
    this.worker.terminate();
    this.disposeNode(this.root, true);
    for (const t of this.colTiles.values()) this.phys.world.removeCollider(t.collider, false);
    this.colTiles.clear();
    this.material.dispose();
  }
}

const TERRAIN_PARS = /* glsl */ `
uniform mediump sampler2DArray tA;
uniform mediump sampler2DArray tN;
uniform mediump sampler2DArray tO;
uniform float uTile[5];
uniform vec3 uTint[5];
uniform vec4 uCrop;
uniform vec2 uRock;
uniform vec4 uHole;   // x, z, radius, minimum height: an opening in the ground (launch silo mouth)
uniform float uHB;    // height-based blending of the layers (0: by weight only)
varying vec4 vSplat;
varying float vAux;
varying vec3 vWN;
float terrRough;
vec3 terrNW;          // the shading normal (world space)
float tHash( vec2 p ) { p = fract( p * vec2( 123.34, 456.21 ) ); p += dot( p, p + 45.32 ); return fract( p.x * p.y ); }
float tNoise( vec2 p ) {
  vec2 i = floor( p ), f = fract( p ); vec2 u = f * f * ( 3.0 - 2.0 * f );
  return mix( mix( tHash( i ), tHash( i + vec2( 1, 0 ) ), u.x ), mix( tHash( i + vec2( 0, 1 ) ), tHash( i + vec2( 1, 1 ) ), u.x ), u.y );
}
// the anti-tiling frame: the texture turned by ~126 degrees and shifted
vec2 tRot( vec2 v ) { return vec2( v.x * -0.5885 - v.y * 0.8085, v.x * 0.8085 - v.y * 0.5885 ); }
vec2 tRotInv( vec2 v ) { return vec2( v.x * -0.5885 + v.y * 0.8085, -v.x * 0.8085 - v.y * 0.5885 ); }
struct TS { vec3 a; vec3 n; vec3 o; };
// one layer: colour, tangent normal, occlusion-roughness-height. Explicit gradients (the samples sit in branches).
// st: how much of the second (turned) frame shows there; where both do, the higher surface of the two wins.
TS tSample( float L, vec2 uv, vec2 gx, vec2 gy, float farK, float st ) {
  TS s;
  if ( st < 0.99 ) {
    s.a = textureGrad( tA, vec3( uv, L ), gx, gy ).rgb;
    s.n = textureGrad( tN, vec3( uv, L ), gx, gy ).xyz * 2.0 - 1.0;
    s.o = textureGrad( tO, vec3( uv, L ), gx, gy ).rgb;
  }
  if ( st > 0.01 ) {
    vec2 uv2 = tRot( uv ) + vec2( 0.37, 0.61 ), gx2 = tRot( gx ), gy2 = tRot( gy );
    vec3 a2 = textureGrad( tA, vec3( uv2, L ), gx2, gy2 ).rgb;
    vec3 n2 = textureGrad( tN, vec3( uv2, L ), gx2, gy2 ).xyz * 2.0 - 1.0;
    vec3 o2 = textureGrad( tO, vec3( uv2, L ), gx2, gy2 ).rgb;
    n2.xy = tRotInv( n2.xy );
    if ( st >= 0.99 ) { s.a = a2; s.n = n2; s.o = o2; }
    else {
      float k = clamp( ( st - 0.5 ) * 5.0 + ( o2.b - s.o.b ) * 4.0 * uHB + 0.5, 0.0, 1.0 );
      s.a = mix( s.a, a2, k ); s.n = mix( s.n, n2, k ); s.o = mix( s.o, o2, k );
    }
  }
  if ( farK > 0.01 ) {
    vec3 af = textureGrad( tA, vec3( uv * 0.137 + 0.31, L ), gx * 0.137, gy * 0.137 ).rgb;
    s.a = mix( s.a, af, farK );
  }
  return s;
}
`;

// Replaces map_fragment: blends five PBR layers in world space (four by the splat weights, the fifth, rock, by slope
// and tri-planar), by their baked heights where the sets have them, with a turned second frame against repetition.
const TERRAIN_ALBEDO = /* glsl */ `
if ( uHole.z > 0.0 && vWPos.y > uHole.w && length( vWPos.xz - uHole.xy ) < uHole.z ) discard;
{
  vec3 wp = vWPos;
  float dist = length( wp - cameraPosition );
  float farK = smoothstep( 25.0, 220.0, dist ) * 0.75;
  vec3 Nw = normalize( vWN );
  float slope = 1.0 - clamp( Nw.y, 0.0, 1.0 );
  float rock = smoothstep( uRock.x, uRock.y, slope + ( tNoise( wp.xz * 0.11 ) - 0.5 ) * 0.12 );
  vec4 w = vSplat * ( 1.0 - rock );
  // break up straight blend lines with noise before normalising
  float nz = tNoise( wp.xz * 0.37 ) * 0.5 + tNoise( wp.xz * 1.9 ) * 0.5;
  w = max( w + ( nz - 0.5 ) * 0.35 * step( 0.02, w ) * ( 1.0 - w ), 0.0 );
  vec2 gx = dFdx( wp.xz ), gy = dFdy( wp.xz );
  vec3 dpx = dFdx( wp ), dpy = dFdy( wp );
  float st = 0.0;
  #ifdef TERRAIN_HQ
  st = smoothstep( 0.3, 0.7, tNoise( wp.xz * 0.043 + 17.0 ) * 0.7 + tNoise( wp.xz * 0.19 + 3.0 ) * 0.3 );
  #endif
  TS L0, L1, L2, L3;
  L0.a = L1.a = L2.a = L3.a = vec3( 0.0 ); L0.n = L1.n = L2.n = L3.n = vec3( 0.0, 0.0, 1.0 ); L0.o = L1.o = L2.o = L3.o = vec3( 1.0 );
  if ( w.x > 0.004 ) L0 = tSample( 0.0, wp.xz * uTile[0], gx * uTile[0], gy * uTile[0], farK, st );
  if ( w.y > 0.004 ) L1 = tSample( 1.0, wp.xz * uTile[1], gx * uTile[1], gy * uTile[1], farK, st );
  if ( w.z > 0.004 ) L2 = tSample( 2.0, wp.xz * uTile[2], gx * uTile[2], gy * uTile[2], farK, st );
  if ( w.w > 0.004 ) L3 = tSample( 3.0, wp.xz * uTile[3], gx * uTile[3], gy * uTile[3], farK, st );
  // rock: tri-planar so cliffs do not stretch; normals by the whiteout blend of the three projections
  vec3 rA = vec3( 0.0 ), rO = vec3( 1.0 ), rN = Nw;
  if ( rock > 0.004 ) {
    vec3 bw = pow( abs( Nw ), vec3( 4.0 ) ); bw /= bw.x + bw.y + bw.z;
    float t4 = uTile[ 4 ];
    vec3 nx = vec3( 0.0, 0.0, 1.0 ), ny = nx, nzz = nx;
    if ( bw.x > 0.02 ) {
      vec2 u = wp.zy * t4; vec2 ga = dpx.zy * t4, gb = dpy.zy * t4;
      rA += textureGrad( tA, vec3( u, 4.0 ), ga, gb ).rgb * bw.x; rO = textureGrad( tO, vec3( u, 4.0 ), ga, gb ).rgb * bw.x;
      nx = textureGrad( tN, vec3( u, 4.0 ), ga, gb ).xyz * 2.0 - 1.0;
    } else rO = vec3( 0.0 );
    if ( bw.y > 0.02 ) {
      vec2 u = wp.xz * t4; vec2 ga = dpx.xz * t4, gb = dpy.xz * t4;
      rA += textureGrad( tA, vec3( u, 4.0 ), ga, gb ).rgb * bw.y; rO += textureGrad( tO, vec3( u, 4.0 ), ga, gb ).rgb * bw.y;
      ny = textureGrad( tN, vec3( u, 4.0 ), ga, gb ).xyz * 2.0 - 1.0;
    }
    if ( bw.z > 0.02 ) {
      vec2 u = wp.xy * t4; vec2 ga = dpx.xy * t4, gb = dpy.xy * t4;
      rA += textureGrad( tA, vec3( u, 4.0 ), ga, gb ).rgb * bw.z; rO += textureGrad( tO, vec3( u, 4.0 ), ga, gb ).rgb * bw.z;
      nzz = textureGrad( tN, vec3( u, 4.0 ), ga, gb ).xyz * 2.0 - 1.0;
    }
    rA /= max( bw.x * step( 0.02, bw.x ) + bw.y * step( 0.02, bw.y ) + bw.z * step( 0.02, bw.z ), 1e-4 );
    rO /= max( bw.x * step( 0.02, bw.x ) + bw.y * step( 0.02, bw.y ) + bw.z * step( 0.02, bw.z ), 1e-4 );
    if ( farK > 0.01 ) rA = mix( rA, textureGrad( tA, vec3( wp.xz * t4 * 0.137, 4.0 ), dpx.xz * t4 * 0.137, dpy.xz * t4 * 0.137 ).rgb, farK * 0.6 );
    // whiteout: each projection's tangent normal swizzled into world space round the surface normal
    vec3 wx = vec3( nx.xy + Nw.zy, abs( nx.z ) * Nw.x );
    vec3 wy = vec3( ny.xy + Nw.xz, abs( ny.z ) * Nw.y );
    vec3 wz = vec3( nzz.xy + Nw.xy, abs( nzz.z ) * Nw.z );
    rN = normalize( wx.zyx * bw.x + wy.xzy * bw.y + wz.xyz * bw.z );
    vec3 rt = uCrop.w > 1.5 ? mix( uTint[ 4 ], uCrop.rgb, vAux ) : uTint[ 4 ];
    rA *= rt;
  }
  // the blend: by weight, or by weight and height (the higher surface shows where layers meet)
  float b0 = w.x, b1 = w.y, b2 = w.z, b3 = w.w, bR = rock;
  if ( uHB > 0.001 ) {
    float hk = 0.65 * uHB;
    float h0 = w.x > 0.004 ? w.x + L0.o.b * hk : -9.0, h1 = w.y > 0.004 ? w.y + L1.o.b * hk : -9.0;
    float h2 = w.z > 0.004 ? w.z + L2.o.b * hk : -9.0, h3 = w.w > 0.004 ? w.w + L3.o.b * hk : -9.0;
    float hR = rock > 0.004 ? rock + rO.b * hk : -9.0;
    float mx = max( max( max( h0, h1 ), max( h2, h3 ) ), hR ) - 0.16;
    b0 = max( h0 - mx, 0.0 ); b1 = max( h1 - mx, 0.0 ); b2 = max( h2 - mx, 0.0 ); b3 = max( h3 - mx, 0.0 ); bR = max( hR - mx, 0.0 );
  }
  float bs = b0 + b1 + b2 + b3 + bR + 1e-5;
  b0 /= bs; b1 /= bs; b2 /= bs; b3 /= bs; bR /= bs;
  vec3 alb = L0.a * uTint[0] * b0 + L1.a * uTint[1] * b1 + L2.a * uTint[2] * b2 + L3.a * uTint[3] * b3 + rA * bR;
  vec3 orm = L0.o * b0 + L1.o * b1 + L2.o * b2 + L3.o * b3 + rO * bR;
  vec2 nt = L0.n.xy * b0 + L1.n.xy * b1 + L2.n.xy * b2 + L3.n.xy * b3;
  #ifdef TERRAIN_HQ
  // close up: the dominant layer again at 3.7 times the frequency (turned), so the ground keeps its grain underfoot
  float near = 1.0 - smoothstep( 3.0, 14.0, dist );
  if ( near > 0.01 && bR < 0.9 ) {
    float Ld = 0.0, bd = b0, td = uTile[0];
    if ( b1 > bd ) { Ld = 1.0; bd = b1; td = uTile[1]; }
    if ( b2 > bd ) { Ld = 2.0; bd = b2; td = uTile[2]; }
    if ( b3 > bd ) { Ld = 3.0; bd = b3; td = uTile[3]; }
    vec2 u = tRot( wp.xz * td * 3.7 ) + 0.5;
    vec3 dn = textureGrad( tN, vec3( u, Ld ), tRot( gx * td * 3.7 ), tRot( gy * td * 3.7 ) ).xyz * 2.0 - 1.0;
    nt += tRotInv( dn.xy ) * near * 0.4 * bd;
  }
  #endif
  // large-scale tonal variation so the ground does not look uniform from the air
  float macro = tNoise( wp.xz * 0.0031 ) * 0.6 + tNoise( wp.xz * 0.017 ) * 0.4;
  alb *= 0.82 + 0.36 * macro;
  // crop canopy beyond the range where plants are drawn individually
  float crop = step( uCrop.w, 1.5 ) * uCrop.w * vAux * smoothstep( 70.0, 150.0, dist );
  if ( crop > 0.003 ) {
    float rows = 0.5 + 0.5 * sin( ( wp.x + wp.z * 0.02 ) * 8.2673 );
    float cn = tNoise( wp.xz * 0.9 ) * 0.5 + tNoise( wp.xz * 0.21 ) * 0.5;
    vec3 cc = uCrop.rgb * ( 0.7 + 0.6 * cn ) * mix( 0.85 + 0.3 * rows, 1.0, smoothstep( 150.0, 500.0, dist ) );
    cc = mix( cc, cc * vec3( 1.25, 1.12, 0.6 ), smoothstep( 0.55, 0.9, tNoise( wp.xz * 0.013 + 7.0 ) ) * 0.5 );
    alb = mix( alb, cc, crop );
    orm.g = mix( orm.g, 0.62, crop );
    nt = mix( nt, vec2( ( cn - 0.5 ) * 0.9, ( rows - 0.5 ) * 0.7 ), crop );
  }
  diffuseColor.rgb = alb;
  terrRough = clamp( orm.g, 0.03, 1.0 );
  // the flat layers' normal in a world-aligned tangent frame (u -> +X, v -> +Z), then the rock's mixed in
  vec3 Tw = normalize( vec3( 1.0, 0.0, 0.0 ) - Nw * Nw.x );
  vec3 Zw = normalize( cross( Tw, Nw ) );
  float k = 1.1 * ( 1.0 - farK * 0.8 );
  vec3 gN = normalize( Nw + ( Tw * nt.x + Zw * nt.y ) * k );
  terrNW = normalize( mix( gN, rN, bR ) );
  // texture AO feeds the cavity term of the lighting
  diffuseColor.rgb *= mix( 1.0, orm.r, 0.6 );
}
`;

const TERRAIN_NORMAL = /* glsl */ `
normal = normalize( ( viewMatrix * vec4( terrNW, 0.0 ) ).xyz );
`;
