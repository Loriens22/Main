import * as THREE from 'three';
import DB from '../../shared/materials.json';
import { patchWorldMaterial, SurfaceParams } from './patch';

interface MatSpec {
  tex?: string;
  tile?: number;
  color?: string;
  rough?: number;
  metal?: number;
  kind?: 'glass' | 'ice';
  opacity?: number;
  emissive?: string;
  emissiveIntensity?: number;
  alphaTest?: number;
  side?: 'double';
  uvMode?: 'native';
  /** thin-film colour shift (organic iridescence: shells, plates, wing films) */
  iridescence?: number;
  /** soft sheen for wet or velvety tissue */
  sheen?: number;
  /** kind 'ice' (ice, crystal, glass blades): light through the solid (transmission), its index of refraction, the
   *  thickness the light crosses (m), the colour it turns after `attenDist` m inside, the rainbow split (dispersion) */
  ior?: number;
  thickness?: number;
  atten?: string;
  attenDist?: number;
  dispersion?: number;
  /** kind 'ice': the share of light that passes through (1 clear; less for frosted ice, whose surface scatters the
   *  rest and shows its facets in the sun) */
  trans?: number;
  /** a coat on the upward faces: colour, reach down the sides 0..1, roughness */
  deposit?: [string, number, number?];
  /** thin foliage: sunlight through the leaf 0..1 */
  transl?: number;
  /** a clear wet coat over the surface (eyes, gel skin): 0..1 */
  coat?: number;
}

const SPECS = DB as unknown as Record<string, MatSpec>;
const TEX_URL = (set: string, map: string) => `${import.meta.env.BASE_URL}assets/textures/${set}_${map}.webp`;

/** Per texture-set surface behaviour: how baked convexity / cavity data is used. */
const SURFACE: Record<string, SurfaceParams> = {
  metal_painted: { wear: 0.6, dirt: 0.6, edgeColor: 0x9a9c9f },
  metal_bare: { wear: 0.25, dirt: 0.7, edgeColor: 0xdcdfe2 },
  metal_dark: { wear: 0.6, dirt: 0.6, edgeColor: 0xa8abae },
  rust: { wear: 0.2, dirt: 0.8, edgeColor: 0x8a4a22 },
  corrugated: { wear: 0.2, dirt: 0.8, edgeColor: 0xb8bcc0 },
  tread_plate: { wear: 0.5, dirt: 0.8, edgeColor: 0xd0d3d6 },
  plastic_panel: { wear: 0.35, dirt: 0.8, edgeColor: 0xf2f1ec },
  hull_white: { wear: 0.3, dirt: 0.9, edgeColor: 0x8f9296 },
  hull_blanket: { wear: 0.0, dirt: 0.9 },
  hull_black: { wear: 0.55, dirt: 0.5, edgeColor: 0x9a9da2 },
  hull_tiles: { wear: 0.4, dirt: 0.5, edgeColor: 0x7d7f83 },
  radiator: { wear: 0.4, dirt: 0.6, edgeColor: 0x9a9da2 },
  thruster_metal: { wear: 0.2, dirt: 0.6, edgeColor: 0xc8cacc },
  siding_white: { wear: 0.35, dirt: 0.9, edgeColor: 0x7c766a },
  wood_painted: { wear: 0.45, dirt: 0.9, edgeColor: 0x8b8475 },
  wood_planks: { wear: 0.2, dirt: 0.9, edgeColor: 0xb3a995 },
  floor_wood: { wear: 0.3, dirt: 0.8, edgeColor: 0xb89a74 },
  concrete: { wear: 0.25, dirt: 0.9, edgeColor: 0xb5b3ad },
  concrete_panels: { wear: 0.25, dirt: 0.9, edgeColor: 0xb5b3ad },
  floor_panel: { wear: 0.5, dirt: 0.8, edgeColor: 0xc4c7ca },
  padding: { wear: 0.0, dirt: 0.7 },
  tile_white: { wear: 0.0, dirt: 0.9 },
};

/**
 * Builds and caches shared PBR materials from shared/materials.json.
 * Two flavours per name: with and without baked vertex AO (geometry-dependent).
 */
export class MaterialLibrary {
  private cache = new Map<string, THREE.Material>();
  private texBase = new Map<string, THREE.Texture>();
  private texVariants = new Map<string, THREE.Texture>();
  private loader = new THREE.TextureLoader();
  anisotropy = 8;
  envIntensity = 1.0;

  has(name: string) { return name in SPECS; }

  /** the optical extras of a library tissue (thin-film iridescence, sheen, emission) for a baked creature skin */
  extras(name: string) {
    const sp = (SPECS as Record<string, MatSpec>)[name];
    if (!sp) return null;
    const e = { iridescence: sp.iridescence ?? 0, sheen: sp.sheen ?? 0, emissive: (sp as any).emissive as string | undefined, emissiveIntensity: (sp as any).emissiveIntensity as number | undefined };
    return e.iridescence || e.sheen || e.emissive ? e : null;
  }

  private tex(set: string, map: 'albedo' | 'normal' | 'orm', tile: number): THREE.Texture {
    const baseKey = `${set}_${map}`;
    const key = `${baseKey}@${tile}`;
    const hit = this.texVariants.get(key);
    if (hit) return hit;
    let base = this.texBase.get(baseKey);
    const configure = (t: THREE.Texture) => {
      t.wrapS = t.wrapT = THREE.RepeatWrapping;
      t.anisotropy = this.anisotropy;
      t.colorSpace = map === 'albedo' ? THREE.SRGBColorSpace : THREE.NoColorSpace;
      t.repeat.set(1 / tile, 1 / tile);
    };
    if (!base) {
      const clones: THREE.Texture[] = [];
      base = this.loader.load(TEX_URL(set, map), () => { for (const c of clones) c.needsUpdate = true; });
      (base as any).__clones = clones;
      this.texBase.set(baseKey, base);
      configure(base);
      this.texVariants.set(key, base);
      (base as any).__tile = tile;
      return base;
    }
    const c = base.clone();
    // copying marks a texture for upload: a copy made before the image has loaded must wait for it (the load
    // callback marks it), or the renderer warns that it has no image data
    if (!base.image) c.version = 0;
    configure(c);
    ((base as any).__clones as THREE.Texture[]).push(c);
    if (base.image) c.needsUpdate = true;
    this.texVariants.set(key, c);
    return c;
  }

  /** the texture-quality setting (0 low, 1 medium, 2 high): the terrain's layer resolution follows it */
  texQuality = 2;

  setAnisotropy(a: number) {
    this.anisotropy = a;
    for (const t of this.texVariants.values()) { t.anisotropy = a; t.needsUpdate = !!t.image; }
  }

  /** Get the shared material for a glTF material name. `vao` selects the baked-AO shader variant. */
  get(name: string, vao = false): THREE.Material {
    const key = name + (vao ? '|ao' : '');
    const hit = this.cache.get(key);
    if (hit) return hit;
    const spec = SPECS[name];
    let m: THREE.Material;
    if (!spec) {
      m = new THREE.MeshStandardMaterial({ color: 0xff00ff, roughness: 0.7 });
      console.warn(`[materials] unknown material "${name}"`);
    } else if (spec.kind === 'glass') {
      const g = new THREE.MeshPhysicalMaterial({
        color: new THREE.Color(spec.color ?? '#ffffff'), roughness: spec.rough ?? 0.05, metalness: spec.metal ?? 0.0,
        transparent: true, opacity: spec.opacity ?? 0.25, depthWrite: false, side: THREE.DoubleSide,
        envMapIntensity: 1.4, specularIntensity: 1.0, ior: 1.5,
      });
      if (spec.tex) {
        // a textured film (crumpled plastic): its creases catch the light
        const tile = spec.tile ?? 1;
        g.normalMap = this.tex(spec.tex, 'normal', tile);
        g.normalScale.set(0.45, 0.45);
        g.roughnessMap = this.tex(spec.tex, 'orm', tile);
        g.envMapIntensity = 0.7;
      }
      m = patchWorldMaterial(g, { glass: true, dust: 1, dirt: 0 }, { vao: false });
    } else if (spec.kind === 'ice') {
      // ice and crystal (Part 12): solid, light refracted through it and turned the crystal's colour with the
      // distance it travels inside (Beer-Lambert attenuation), a slight rainbow split at the edges, on high texture
      // quality (the renderer then draws the scene a second time, behind the ice); below it a plain see-through surface
      const col = new THREE.Color(spec.color ?? '#ffffff');
      const q = this.texQuality;
      const g = q >= 2
        ? new THREE.MeshPhysicalMaterial({
          color: col, roughness: spec.rough ?? 0.06, metalness: 0, transmission: spec.trans ?? 1, thickness: spec.thickness ?? 0.5,
          attenuationColor: new THREE.Color(spec.atten ?? spec.color ?? '#ffffff'), attenuationDistance: spec.attenDist ?? 1.2,
          ior: spec.ior ?? 1.31, dispersion: spec.dispersion ?? 0, specularIntensity: 1, envMapIntensity: 1.3,
          iridescence: spec.iridescence ?? 0, iridescenceIOR: 1.35, iridescenceThicknessMinimum: 120, iridescenceThicknessMaximum: 480,
          side: spec.side === 'double' ? THREE.DoubleSide : THREE.FrontSide,
        })
        : new THREE.MeshPhysicalMaterial({
          color: col, roughness: spec.rough ?? 0.06, metalness: 0, transparent: true, opacity: spec.opacity ?? 0.5, depthWrite: false,
          side: THREE.DoubleSide, envMapIntensity: 1.4, ior: spec.ior ?? 1.31, iridescence: spec.iridescence ?? 0,
        });
      if (spec.tex) {
        // inner fractures and frosted patches from a ground set: its normals and roughness
        const tile = spec.tile ?? 1;
        g.normalMap = this.tex(spec.tex, 'normal', tile);
        g.normalScale.set(0.6, 0.6);
        g.roughnessMap = this.tex(spec.tex, 'orm', tile);
      }
      if (spec.emissive) { g.emissive = new THREE.Color(spec.emissive); g.emissiveIntensity = spec.emissiveIntensity ?? 1; }
      // clear crystal casts no black shadow
      g.userData.noShadow = true;
      // refraction is switched on only while a crystal is near the camera (RefractionGate); further off the same
      // material is drawn see-through
      if (q >= 2) Object.assign(g.userData, { refract: true, refractOn: true, trans: spec.trans ?? 1, liteOpacity: spec.opacity ?? 0.55, side: g.side });
      m = patchWorldMaterial(g, { dust: 0.5, dirt: 0 }, { vao });
    } else {
      const tile = spec.uvMode === 'native' ? 1 : spec.tile ?? 1;
      // the Asterion ground sets (baked in Blender, Part 12) carry the height in the ORM map's blue channel, not
      // metalness: natural ground is never metallic
      const natural = !!spec.tex && /^(ly|cv|vd|nv)_/.test(spec.tex);
      const p: THREE.MeshStandardMaterialParameters = {
        color: new THREE.Color(spec.color ?? '#ffffff'),
        roughness: spec.tex ? spec.rough ?? 1.0 : spec.rough ?? 0.6,
        metalness: spec.tex && !natural ? spec.metal ?? 1.0 : spec.metal ?? 0.0,
      };
      if (spec.tex) {
        p.map = this.tex(spec.tex, 'albedo', tile);
        p.normalMap = this.tex(spec.tex, 'normal', tile);
        const orm = this.tex(spec.tex, 'orm', tile);
        p.roughnessMap = orm;
        if (!natural) p.metalnessMap = orm;
        p.aoMap = orm;
        p.aoMapIntensity = 0.8;
      }
      if (spec.emissive) {
        p.emissive = new THREE.Color(spec.emissive);
        p.emissiveIntensity = spec.emissiveIntensity ?? 1;
      }
      if (spec.alphaTest) { p.alphaTest = spec.alphaTest; }
      if (spec.side === 'double') p.side = THREE.DoubleSide;
      if (spec.opacity !== undefined) { p.transparent = true; p.opacity = spec.opacity; p.depthWrite = false; p.side = THREE.DoubleSide; }
      const sm = spec.iridescence || spec.sheen || spec.coat
        ? new THREE.MeshPhysicalMaterial({ ...p, iridescence: spec.iridescence ?? 0, iridescenceIOR: 1.6, iridescenceThicknessMinimum: 180, iridescenceThicknessMaximum: 620, sheen: spec.sheen ?? 0, sheenRoughness: 0.5, sheenColor: new THREE.Color(1, 1, 1),
          clearcoat: spec.coat ?? 0, clearcoatRoughness: 0.04 })
        : new THREE.MeshStandardMaterial(p);
      if (p.roughness! > 1) { sm.roughness = 1; }
      const surf: SurfaceParams = { ...(spec.tex ? SURFACE[spec.tex] : undefined) };
      if (spec.emissive) { surf.dust = 0; surf.dirt = 0; }
      if (spec.deposit) surf.deposit = { color: spec.deposit[0], amount: spec.deposit[1], rough: spec.deposit[2] };
      if (spec.transl) surf.translucency = spec.transl;
      m = patchWorldMaterial(sm, surf, { vao });
    }
    m.name = name;
    this.cache.set(key, m);
    return m;
  }

  /** A private (unshared) copy, for parts whose appearance animates (screens, indicator lamps...). */
  unique(name: string, vao = false): THREE.Material {
    const src = this.get(name, vao) as THREE.MeshStandardMaterial;
    const c = src.clone();
    c.onBeforeCompile = src.onBeforeCompile;
    c.customProgramCacheKey = src.customProgramCacheKey;
    c.defines = { ...(src as any).defines };
    c.name = name;
    return c;
  }

  all() { return this.cache.values(); }
}

export const materials = new MaterialLibrary();
