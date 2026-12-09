import * as THREE from 'three';
import type { FloraConfig } from '../region/RegionFlora';
import type { EnvConfig, RegionEnv } from '../region/RegionEnv';
import type { RegionWorld } from '../region/worlds';
import type { SurveyConfig } from '../region/Survey';
import { VERDANTIS, vdFlora, vdSplat, vdZones } from './VerdantisMap';
import { clamp } from '../../core/math';

/*
 * Verdantis's surface (Part 2 directive, section 23; IMAGES 25-26): the plants, the black water, the mist and the
 * spores drifting in it, the dim diffuse light of a red star through dense fog. Plants only: no animals; the plants
 * only flex in the wind and glow.
 */

export const VD_FLORA: FloraConfig = {
  name: 'verdantis',
  kinds: [
    { name: 'spirefern', density: 'spirefern', spacing: 26, near: ['spirefern_a', 'spirefern_b'], far: ['spirefern_far'], r0: 280, r1: 1500, scale: [0.7, 1.3], trunk: [2.1, 24], tilt: 0.04,
      detail: { ids: ['spirefern_a_lf', 'spirefern_b_lf'], r: 90 }, imp: { r: 110 } },
    { name: 'jawtree', density: 'jawtree', spacing: 15, near: ['jawtree'], far: [], r0: 240, r1: 240, scale: [0.7, 1.35], trunk: [0.75, 9], tilt: 0.05, detail: { ids: ['jawtree_lf'], r: 70 }, imp: { r: 90 } },
    { name: 'spinebush', density: 'spinebush', spacing: 9, near: ['spinebush'], far: [], r0: 160, r1: 160, scale: [0.6, 1.4], trunk: [0.45, 2], imp: { r: 70 } },
    { name: 'glassleaf', density: 'glassleaf', spacing: 10, near: ['glassleaf'], far: [], r0: 190, r1: 190, scale: [0.8, 1.35], trunk: [0.32, 6], imp: { r: 80 } },
    { name: 'grass', density: 'grass', spacing: 0.9, near: ['grass'], far: ['grass_far'], r0: 24, r1: 60, scale: [0.8, 1.5], sway: 0.8, shadow: false },
    { name: 'broadleaf', density: 'broadleaf', spacing: 3.2, near: ['broadleaf'], far: [], r0: 70, r1: 70, scale: [0.6, 1.4], sway: 0.35 },
    { name: 'lumps', density: 'lumps', spacing: 3.4, near: ['lumps'], far: [], r0: 80, r1: 80, scale: [0.7, 1.7], shadow: false },
    { name: 'orbs', density: 'orbs', spacing: 2.4, near: ['orbs'], far: [], r0: 55, r1: 55, scale: [0.8, 1.6], shadow: false, sway: 0.3 },
    { name: 'roots', density: 'roots', spacing: 6, near: ['roots'], far: [], r0: 80, r1: 80, scale: [0.7, 1.6] },
    { name: 'stone', density: 'stone', spacing: 9, near: ['stone'], far: [], r0: 140, r1: 140, scale: [0.5, 2.2], trunk: [0.8, 1] },
    // ground cover round the feet (asterion_cover), turned to the slope
    { name: 'mossc', density: 'mossc', spacing: 1.35, near: ['vdc_moss_a', 'vdc_moss_b'], far: [], shadow: false, conform: true, fade: true, r0: 22, r1: 22, scale: [0.8, 1.25], sway: 0.5, seed: 601 },
    { name: 'litter', density: 'litter', spacing: 2.4, near: ['vdc_litter'], far: [], shadow: false, conform: true, fade: true, r0: 22, r1: 22, scale: [0.8, 1.3], seed: 602 },
    { name: 'reeds', density: 'reeds', spacing: 2.2, near: ['reeds'], far: [], r0: 50, r1: 50, scale: [0.8, 1.4], sway: 0.6, shadow: false },
  ],
  density: vdFlora,
};

export const VD_ENV: EnvConfig = {
  waters: {
    // black, still marsh water (IMAGE 26)
    marsh: { color: [0.008, 0.016, 0.014], rough: 0.05, opacity: 0.93, ripple: 0.05, env: 1.1 },
    // Lumen Glen's pool, faintly lit by the sporebeds round it
    glow: { color: [0.02, 0.09, 0.08], rough: 0.04, opacity: 0.85, ripple: 0.04, env: 1.0, tint: [0.2, 1.0, 0.85] },
  },
  // droplets in the mist and drifting spores, a few glowing (IMAGE 26's motes)
  particles: { count: 1200, radius: 50, colors: [[0.55, 1.0, 0.85], [0.95, 0.9, 0.55], [0.75, 0.85, 0.8]], alpha: 0.5, size: 0.45, additive: true, drift: 0.4, rise: 0.04, swirl: 1.6, height: 14 },
  // local mist turbulence: banks of thicker fog drift through now and then
  gusts: { every: [90, 200], last: [15, 30], fog: 1.2 },
  wind: { speed: 1.2, dir: 0.7 },
};

/** the glowing plants breathe slowly (bioluminescence) */
export function vdTick(env: RegionEnv, ctx: { t: number; sunA: THREE.Vector3 }) {
  const a = env as RegionEnv & { _vd?: { m: THREE.MeshStandardMaterial; base: number; ph: number }[] };
  if (!a._vd && env.flora) {
    const list: { m: THREE.MeshStandardMaterial; base: number; ph: number }[] = [];
    env.flora.group.traverse((o) => {
      const m = (o as THREE.Mesh).material as THREE.MeshStandardMaterial | undefined;
      if (!m || !(o as THREE.Mesh).isMesh || !['vd_lump', 'vd_orb', 'vd_glassleaf'].includes(m.name) || list.some((x) => x.m === m)) return;
      list.push({ m, base: m.emissiveIntensity, ph: list.length * 1.7 });
    });
    a._vd = list;
  }
  // brighter in the dark (the eye adapts; the plants glow the same)
  const dark = 1 + 1.5 * THREE.MathUtils.clamp(0.15 - ctx.sunA.y, 0, 0.3) / 0.3;
  for (const x of a._vd ?? []) x.m.emissiveIntensity = x.base * dark * (0.8 + 0.2 * Math.sin(ctx.t * 0.7 + x.ph));
}


/** the field survey: the directive's surface work on Verdantis (section 23): quiet walks, flora scans, soil and air
 *  samples, fluorescence experiments, marsh routes, journal entries. Plants only. */
const _w = [0, 0, 0, 0];
const PLANT = (name: string, cls: string, size: number, extra: Partial<import('../region/Survey').SurveySubject> & { notes: string[]; composition: string; structure: string }) =>
  ({ name, cls, kind: 'flora' as const, size, hazard: 'None known (do not ingest)', ...extra });
export const VD_SURVEY: SurveyConfig = {
  subjects: {
    spirefern: PLANT('Spirefern', 'Giant thorned phototroph (field name; no Earth relative)', 30, {
      sample: 'bark core', hazard: 'Thorns 20-40 cm; limbs flex in the wind',
      composition: 'Lignin-like woody tissue, dark pigments absorbing 600-1000 nm (tuned to the red stars)',
      structure: 'A trunk to 20 m and long spined limbs with pale serrated undersides: from afar they look like open jaws. A plant: it only flexes in the wind',
      notes: ['Spirefern: {h} m; eight jaw-limbs in three tiers, the pale serrated undersides are leaf-scale rows, not teeth.', 'Spirefern: the crown fronds turn toward the brighter patch of mist through the day (slow phototropism, a few degrees an hour).', 'Spirefern: water drips from every thorn tip; the trunk is cold and wet to the glove.'] }),
    jawtree: PLANT('Jawtree', 'Spined limb-tree (field name)', 9, { sample: 'limb tissue', composition: 'Woody tissue, red-dwarf-tuned pigments', structure: 'A smaller relative of the spirefern: a few jaw-limbs, a crown of spikes',
      notes: ['Jawtree: {h} m, four spined limbs; the spines are modified leaves that shed water.'] }),
    spinebush: PLANT('Spinebush', 'Spiny ground crown (field name)', 1.6, { sample: 'spine', composition: 'Fibrous spines, waxy cuticle', structure: 'A low rosette of stiff spines', notes: ['Spinebush: a rosette of waxy spines; mist beads on every tip.'] }),
    glassleaf: PLANT('Glassleaf', 'Membrane-leaved tree (field name)', 6, { sample: 'leaf membrane disc', glow: true, composition: 'Transparent cellulose-like membranes, faint teal fluorescence', structure: 'Thin clear leaf membranes on a slender trunk; water runs down and drips from their edges',
      notes: ['Glassleaf: membranes 0.2 mm thick, nearly transparent; the veins carry water to the drip tips.'] }),
    grass: PLANT('Mat grass', 'Blue-green turf (field name)', 0.4, { sample: 'turf plug', composition: 'Fine blades, dense roots', structure: 'Mats of short blue-green blades', notes: ['Mat grass: blades 10-30 cm, pale tips; the mat holds a lot of water.'] }),
    broadleaf: PLANT('Broadleaf', 'Broad-leaved herb (field name)', 1.2, { sample: 'leaf punch', composition: 'Waxy leaves, dark pigments', structure: 'Large smooth leaves with pale veins', notes: ['Broadleaf: leaves to 1.5 m, the wax sheds the drizzle in sheets.'] }),
    lumps: PLANT('Sporelump', 'Glowing spore body (field name)', 0.6, { sample: 'spore swab', glow: true, composition: 'Spongy tissue, amber luminescence', structure: 'Soft yellow-orange lumps on the sporebeds; they glow in the dim light', notes: ['Sporelump: soft, cool, faintly glowing amber; the glow brightens as the light fades.'] }),
    orbs: PLANT('Lantern orb', 'Bioluminescent bladder (field name)', 0.5, { sample: 'orb fluid swab', glow: true, composition: 'Fluid-filled bladder, teal luminescence', structure: 'Small glowing teal spheres on thin stalks', notes: ['Lantern orb: the teal light pulses slowly, about once a minute.'] }),
    roots: PLANT('Mistroot', 'Aerial root mat (field name)', 0.8, { sample: 'root section', composition: 'Woody roots, breathing pores', structure: 'Knobby roots arching over the water', notes: ['Mistroot: roots arch out of the water with breathing pores along their tops.'] }),
    stone: { name: 'Mossed stone', cls: 'Weathered basalt boulder', kind: 'mineral', size: 1.2, sample: 'rock chip', composition: 'Basalt under moss and lichen rosettes', structure: 'Rounded by water and weather', hazard: 'Slippery', notes: ['Stone: rounded basalt, moss in the hollows, pale lichen rosettes on top.'] },
    reeds: PLANT('Reedstalk', 'Marsh reed (field name)', 1.8, { sample: 'reed stem', composition: 'Hollow stems', structure: 'Tall stalks in the shallows', notes: ['Reedstalk: hollow stems to 2 m, standing in black water.'] }),
    moss: { name: 'Moss mat soil', cls: 'Organic loam under moss', kind: 'mineral', sample: 'soil core', composition: 'Peat-rich loam, roots, fungal threads', structure: 'A spongy mat over wet ground', hazard: 'None', notes: ['Soil: 30 cm of dark loam under the moss, saturated, rich in fine roots.'] },
    mud: { name: 'Black peat', cls: 'Waterlogged peat', kind: 'mineral', sample: 'peat core', composition: 'Plant remains, little oxygen', structure: 'Black, soft, glossy where wet', hazard: 'Boots sink a little', notes: ['Peat: black and fibrous, smells of sulphur when cut; bubbles of marsh gas rise from the hole.'] },
    rootmat: { name: 'Root mat', cls: 'Interwoven root layer', kind: 'mineral', sample: 'root-mat core', composition: 'Roots and litter over peat', structure: 'A floating mat that gives underfoot', hazard: 'Gaps over water', notes: ['Root mat: 20 cm of woven roots floating on the peat; it bounces under a step.'] },
    sporesoil: { name: 'Spore soil', cls: 'Spore-dusted humus', kind: 'mineral', sample: 'spore soil', glow: true, composition: 'Humus dusted with glowing spores', structure: 'The Lumen Glen\'s floor', hazard: 'None (filter on)', notes: ['Spore soil: humus dusted with yellow and cyan spores that glow when disturbed.'] },
    bank: { name: 'Wet rock bank', cls: 'Basalt outcrop', kind: 'mineral', sample: 'rock chip', composition: 'Basalt, algal film', structure: 'Steep wet rock', hazard: 'Slippery', notes: ['Bank: basalt with a green algal film, water seeping from the joints.'] },
    marsh: { name: 'Marsh water', cls: 'Shallow humic water', kind: 'liquid', sample: 'marsh water (sealed)', composition: 'Fresh water dark with humic acids, pH 5.2', structure: 'Black still water over peat', hazard: 'None (do not drink)', notes: ['Marsh water: {t} °C, tea-dark, a sheen of pollen-like spores on the surface.'] },
    glowpool: { name: 'Glen pool', cls: 'Spring pool', kind: 'liquid', sample: 'pool water', composition: 'Clear spring water, luminous microbes', structure: 'A small clear pool lit by the sporebeds', hazard: 'None', notes: ['Glen pool: clear, cool; faint luminous microbes in the water.'] },
    stars: { name: 'Asterion A and B', cls: 'Red dwarf binary (M3.5 V + M5 V)', kind: 'sky', composition: '', structure: '', hazard: '', notes: ['Through the mist the pair is a single smudge of red light; the spectrometer still splits them.'] },
  },
  props: { spirefern: 'spirefern', jawtree: 'jawtree', spinebush: 'spinebush', glassleaf: 'glassleaf', broadleaf: 'broadleaf', lumps: 'lumps', orbs: 'orbs', roots: 'roots', stone: 'stone', reeds: 'reeds' },
  fixed: [],
  ground(x, z, slope) {
    if (slope > 0.5) return 'bank';
    vdSplat(x, z, _w);
    const i = _w.indexOf(Math.max(..._w));
    return ['moss', 'mud', 'rootmat', 'sporesoil'][i];
  },
  liquids: { marsh: 'marsh', glow: 'glowpool' },
  objectives: [
    { id: 'flora', text: 'Scan four different plants', on: 'scan', need: 4, distinct: true, subjects: ['spirefern', 'jawtree', 'spinebush', 'glassleaf', 'grass', 'broadleaf', 'lumps', 'orbs', 'roots', 'reeds'] },
    { id: 'soil', text: 'Take two soil samples', on: 'sample', need: 2, subjects: ['moss', 'mud', 'rootmat', 'sporesoil'] },
    { id: 'air', text: 'Sample the atmosphere', on: 'air', need: 1 },
    { id: 'fluor', text: 'Run fluorescence experiments on two glowing plants', on: 'fluor', need: 2 },
    { id: 'route', text: 'Map a marsh route on foot (400 m)', on: 'route', need: 1 },
    { id: 'journal', text: 'Write five natural-history journal entries (surveys)', on: 'survey', need: 5 },
    { id: 'stars', text: 'Observe the two stars through the mist', on: 'stars', need: 1 },
    { id: 'biomes', text: 'Walk the five biomes: Mistroot Marsh, Spirefern Cathedral, Lumen Glen, Glassleaf Fen, Crescent Lookout', on: 'visit', need: 5, distinct: true },
  ],
  readings(x, z, c) {
    const Z = vdZones(x, z);
    const day = clamp(c.sunY * 3, 0, 1);
    // a thick wet atmosphere and a fair magnetic field: very little radiation
    const rad = 0.33 * (0.8 + 0.2 * day) * (1 + 0.3 * c.activity) * (1 - 0.2 * Z.ridge);
    const temp = 19 + 21 * Math.pow(day, 0.9) - 6 * Z.ridge - 2 * c.gust;
    return { rad, temp };
  },
  pressure: 2.3,
  steps: { moss: 'crop', mud: 'mud', rootmat: 'wood', sporesoil: 'dirt', bank: 'concrete' },
  ambience: [
    { id: 'water_drop', every: 5, gain: [0.3, 0.7], dist: [3, 14] },
    { id: 'bubble', every: 12, gain: [0.3, 0.6], dist: [4, 20] },
    { id: 'frond_creak', every: 16, gain: [0.3, 0.7], dist: [12, 60] },
    { id: 'spine_wind', every: 28, gain: [0.25, 0.5], dist: [20, 80] },
  ],
  landmarks: ['marsh', 'cathedral', 'glen', 'fen', 'lookout'],
  route: { places: ['marsh', 'fen'], length: 400, label: 'Marsh route' },
  gustOf: 'mist',
  intro: 'Field survey: look at a plant, the ground or the water for actions · 1 survey · 2 photograph · 3 sample or UV test · R scan · nothing in view: 1 air sample, 3 beacon · J survey log',
};

/** quiet: water drops, saturated rustle, a little wind in the spines */
function vdSound(o: import('../../audio/Audio').Soundscape, env: RegionEnv) {
  o.rustle = Math.max(o.rustle, 0.32);
  o.water = Math.max(o.water, 0.22);
  o.wind = Math.min(o.wind, 0.22 + 0.15 * env.gust);
  o.dust = 0;
}

export const VERDANTIS_WORLD: RegionWorld = {
  map: VERDANTIS,
  flora: VD_FLORA,
  env: VD_ENV,
  model: 'verdantis_flora',
  // dense water fog lying low (thinner up on the Crescent Lookout), a turquoise diffuse sky, the red star's light
  // reaching the ground mostly scattered: the low haze of droplets and spores scatters green and blue and absorbs red
  // (IMAGE 26's pale turquoise mist over near-black teal ground), a thin even overcast above it
  sky: { betaR: [2.2e-6, 13e-6, 14e-6], betaM: 1.5e-5, HM: 2600, g: 0.8, betaD: [2.4e-5, 5.0e-5, 4.6e-5], betaDAbs: [5.0e-5, 0.2e-5, 0.8e-5], HD: 1800,
    ambient: [0.6, 1.0, 0.95], cloudCoverage: 0.2, cloudDensity: 0.55, cloudAltitude: 1400, cirrus: 0.2, fogDensity: 3.0e-3, fogFalloff: 0.011 },
  look: { sets: ['vd_moss', 'vd_mud', 'vd_roots', 'vd_spore', 'vd_rock'], tiles: [2.6, 3.2, 3.0, 2.4, 6], rockSlope: [0.6, 0.9], ground: [0.06, 0.12, 0.1] },
  fogSun: 3.5,
  sunK: 0.4,
  exposureK: 1.1,
  tick: vdTick,
  survey: VD_SURVEY,
  padNotes: {
    lz1: 'A botanical clearing on the root-mat shelf: no protected flora under the footprint; black water 100 m out.',
    lz2: 'Ridge-top clearing above the mist; spirefern stands kept clear on the flanks.',
  },
  sound: vdSound,
};
