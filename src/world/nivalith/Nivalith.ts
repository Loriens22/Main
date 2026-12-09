import * as THREE from 'three';
import type { FloraConfig } from '../region/RegionFlora';
import type { EnvConfig, RegionEnv } from '../region/RegionEnv';
import type { RegionWorld } from '../region/worlds';
import type { SurveyConfig } from '../region/Survey';
import { NIVALITH, NV_GIANTS, NV_MAST, NV_VENTS, NV_WATERS, NV_WIND, nvAux, nvFlora, nvSplat, nvZones } from './NivalithMap';
import { clamp } from '../../core/math';

/*
 * Nivalith's surface (Part 2 directive, section 24: an original world): the crystal, glass, obsidian and ice, the
 * glazed salt and the warm pools, ice glitter in the thin wind and the snow gusts that blind it, the vents' steam,
 * the blue-green aurora after dark, and the magnetometer's beacon. No life of any kind.
 */

/** wind-carved shapes lie along the wind: the parts' +x turned to the wind's heading */
const ALONG = -NV_WIND;

export const NV_FLORA: FloraConfig = {
  name: 'nivalith',
  kinds: [
    { name: 'pinnacle', density: 'pinnacle', spacing: 24, near: ['pinnacle_a', 'pinnacle_b', 'pinnacle_c', 'pinnacle_d'], far: ['pinnacle_far'],
      r0: 300, r1: 1100, scale: [0.5, 2.0], trunk: [1.5, 12], tilt: 0.06, stretch: [0.85, 1.3],
      detail: { ids: ['pinnacle_a_hd', 'pinnacle_b_hd', 'pinnacle_c_hd', 'pinnacle_d_hd'], r: 95, replace: true } },
    { name: 'fin', density: 'fin', spacing: 60, near: ['fin_a', 'fin_b'], far: [], r0: 700, r1: 700, scale: [0.6, 1.6], box: [12.5, 3.2, 1.1], align: ALONG },
    { name: 'amethyst', density: 'amethyst', spacing: 5, near: ['amethyst_a', 'amethyst_b'], far: [], r0: 90, r1: 90, scale: [0.6, 1.7], shadow: false },
    { name: 'obsidian', density: 'obsidian', spacing: 9, near: ['obsidian_a', 'obsidian_b', 'obsidian_c'], far: [], r0: 170, r1: 170, scale: [0.6, 1.8], trunk: [1.0, 1.3] },
    { name: 'iceblock', density: 'iceblock', spacing: 14, near: ['iceblock_a', 'iceblock_b'], far: [], r0: 280, r1: 280, scale: [0.6, 1.8], trunk: [2.0, 2.4] },
    { name: 'froststone', density: 'froststone', spacing: 3.5, near: ['froststone'], far: [], r0: 70, r1: 70, scale: [0.6, 1.5], shadow: false },
    { name: 'sastrugi', density: 'sastrugi', spacing: 7, near: ['sastrugi'], far: [], r0: 60, r1: 60, scale: [0.7, 1.4], shadow: false, align: ALONG },
    // ground cover round the feet (asterion_cover), turned to the slope
    { name: 'shardc', density: 'shardc', spacing: 2.0, near: ['nvc_shards_a', 'nvc_shards_b'], far: [], shadow: false, conform: true, fade: true, r0: 24, r1: 24, scale: [0.8, 1.3], seed: 701 },
    { name: 'scree', density: 'scree', spacing: 1.6, near: ['nvc_scree'], far: [], shadow: false, conform: true, fade: true, r0: 24, r1: 24, scale: [0.8, 1.4], seed: 702 },
    { name: 'shard', density: 'shard', spacing: 4, near: ['shard_a'], far: [], r0: 40, r1: 40, scale: [0.45, 1.0], shadow: false },
  ],
  density: nvFlora,
  pieces(place, height, oy, ox, oz) {
    for (const g of NV_GIANTS) place(['giant_a', 'giant_b', 'giant_c'][g.seed % 3], g.x, height(g.x - ox, g.z - oz) - 4, g.z, g.h / 100, g.seed * 2.3 + (g.seed % 3 !== 1 ? 0 : 0));
    for (const v of NV_VENTS) place('vent', v.x, height(v.x - ox, v.z - oz) - 0.2, v.z, v.s, v.x * 0.01);
    place('mast', NV_MAST.x, height(NV_MAST.x - ox, NV_MAST.z - oz), NV_MAST.z, 1, NV_MAST.yaw);
    void oy;
  },
};

const STEAM = [...NV_VENTS, ...NV_WATERS.filter((w) => w.kind === 'warm').map((w) => ({ x: w.x, z: w.z, s: w.r / 14 }))];

export const NV_ENV: EnvConfig = {
  waters: {
    // the Salt Mirror's glaze: a thin sheet of frozen brine over the crust, mirror-smooth (the sky lies in it)
    glaze: { color: [0.58, 0.6, 0.78], rough: 0.015, opacity: 0.58, ripple: 0.0, env: 1.8 },
    // the Thermal Halo's warm pools: dark, clear, steaming
    warm: { color: [0.02, 0.08, 0.1], rough: 0.03, opacity: 0.9, ripple: 0.08, env: 1.2 },
  },
  // ice glitter: tiny crystals riding the thin wind, catching the light; far more of them in a snow gust
  particles: { count: 1500, radius: 60, colors: [[0.96, 0.97, 1.0], [0.8, 0.85, 1.0], [0.9, 0.82, 1.0]], alpha: 0.4, size: 0.32, additive: true, drift: 2.2, rise: -0.05, swirl: 1.2, height: 10 },
  // soft continuous steam: many faint particles per vent
  plumes: { at: STEAM, color: [0.93, 0.94, 0.98], height: 26, per: 130, alpha: 0.09 },
  gusts: { every: [70, 150], last: [12, 22], fog: 5 },
  wind: { speed: 7, dir: NV_WIND },
  // the polar ovals' curtains across the northern sky after dark: green hems, blue-green folds, violet tops
  aurora: {
    arcs: [
      { az0: -2.0, az1: 1.7, el: 0.32, h: 0.4, seed: 3 },
      { az0: -1.2, az1: 2.4, el: 0.14, h: 0.26, seed: 9 },
      { az0: -2.7, az1: 0.5, el: 0.62, h: 0.3, seed: 5 },
    ],
    hem: [0.28, 1.0, 0.72], hem2: [0.22, 0.78, 1.0], top: [0.55, 0.32, 1.0], k: 0.55, glow: [0.25, 0.9, 0.75, 0.01],
  },
};

/** each frame: the magnetometer's beacon flash */
export function nvTick(env: RegionEnv, ctx: { t: number }) {
  const a = env as RegionEnv & { _nv?: THREE.MeshStandardMaterial[] };
  if (!a._nv && env.flora) {
    const lamp: THREE.MeshStandardMaterial[] = [];
    env.flora.group.traverse((o) => {
      const m = (o as THREE.Mesh).material as THREE.MeshStandardMaterial | undefined;
      if (m && (o as THREE.Mesh).isMesh && m.name === 'nv_mast_lamp' && !lamp.includes(m)) lamp.push(m);
    });
    a._nv = lamp;
  }
  const ph = ctx.t % 3;
  for (const m of a._nv ?? []) m.emissiveIntensity = ph < 0.2 ? 10 : 0.3;
}


/** the field survey: an original world's surface work (directive section 24): ice and mineral samples, crystal
 *  formations, the vents' heat, the shelf's fractures, the aurora, the two stars. No life. */
const _w = [0, 0, 0, 0];
export const NV_SURVEY: SurveyConfig = {
  subjects: {
    pinnacle: { name: 'Crystal pinnacle', cls: 'Wind-shaped silica crystal (cristobalite and ice)', kind: 'formation', size: 14, sample: 'crystal flake',
      composition: 'Cristobalite and opaline silica with ice in the cleavages; violet from trace iron', structure: 'Hexagonal columns sand-blasted at the waist, faceted tips, the windward faces planed',
      hazard: 'Brittle: falling shards; keep pods clear of crystal towers',
      notes: ['Pinnacle survey: {h} m tall, leaning {lean}°; the waist cut 40 % by blown sand a metre above the ground.', 'Pinnacle survey: {h} m; the windward faces planed flat and frosted, the lee faces still glassy.', 'Pinnacle survey: {h} m; a hollow ring when tapped: inner cleavages filled with ice.'] },
    fin: { name: 'Glass ridge', cls: 'Storm-carved silica glass (yardang form)', kind: 'formation', size: 7, sample: 'glass chip',
      composition: 'Impact-melt silica glass, flow-banded', structure: 'A blunt head facing the wind, a long tapering tail, a knife crest, wind flutes along the flanks', hazard: 'Sharp crest',
      notes: ['Glass ridge: {h} m high, its head to the west-south-west: the storms carve it from one direction.', 'Glass ridge: flow banding in the glass, bubbles stretched along it; the flutes are a hand-width apart.'] },
    amethyst: { name: 'Amethyst cluster', cls: 'Iron-bearing violet quartz', kind: 'mineral', size: 2, sample: 'crystal tip',
      composition: 'Quartz with Fe³⁺ colour centres', structure: 'Crystals radiating from a vug in the obsidian', hazard: 'Sharp tips',
      notes: ['Amethyst: prisms to 2.4 m grown into an old gas cavity of the obsidian; colour zoned from violet tips to clear roots.'] },
    obsidian: { name: 'Obsidian boulder', cls: 'Volcanic glass', kind: 'mineral', size: 1.6, sample: 'obsidian flake',
      composition: 'Rhyolitic glass, 74 % SiO₂', structure: 'Conchoidal fracture faces, purple sheen', hazard: 'Razor edges',
      notes: ['Obsidian: shell-shaped fracture faces, a violet sheen from tiny magnetite needles.'] },
    iceblock: { name: 'Shelf ice block', cls: 'Calved shelf ice', kind: 'ice', size: 3, sample: 'ice core',
      composition: 'Water ice with silica dust layers', structure: 'Fallen from the shelf\'s brittle edge; blue where the air bubbles are squeezed out', hazard: 'The shelf edge above still calves',
      notes: ['Ice block: annual dust layers in the ice, 3 cm apart; blue where it is bubble-free.'] },
    froststone: { name: 'Frost-darkened stone', cls: 'Basalt with frost rime', kind: 'mineral', size: 0.4, sample: 'rimed stone',
      composition: 'Basalt, ice rime', structure: 'Dark stones rimed by the vents\' frozen steam', hazard: 'None', notes: ['Stones: dark basalt capped with rime from the vents\' steam; bare and wet on the side toward the vent.'] },
    sastrugi: { name: 'Sastrugi', cls: 'Wind-carved snow ridges', kind: 'ice', size: 0.3, sample: 'snow pack', composition: 'Hard wind-packed snow', structure: 'Prows facing the wind, tails downwind', hazard: 'Trip hazard',
      notes: ['Sastrugi: hard ridges 20-40 cm high, prows to the west-south-west, packed hard enough to stand on.'] },
    shard: { name: 'Glass shards', cls: 'Silica fragments', kind: 'mineral', size: 0.3, sample: 'shard', composition: 'Silica glass and crystal fragments', structure: 'Broken from the pinnacles and ridges', hazard: 'Sharp',
      notes: ['Shards: glass fragments, edges still sharp: the wind has not worn them yet.'] },
    vent: { name: 'Warm vent', cls: 'Low-temperature geothermal vent', kind: 'formation', size: 1.6, sample: 'mineral rime',
      composition: 'Steam with CO₂ and traces of H₂S; iron and sulphur stains on the lip', structure: 'A chimney of frost-darkened stone over a fracture', hazard: 'Steam: scalding at the throat',
      notes: ['Vent survey: steam at the throat 38 °C, the stone round it {t} °C; rime begins a metre out.', 'Vent survey: the plume rises 20-30 m in calm air; mineral stains (iron, sulphur) on the lip.'] },
    mast: { name: 'Aurora Shelf magnetometer', cls: 'Automated research mast ASV-07', kind: 'equipment', size: 7.3,
      composition: 'Fluxgate magnetometer on a 2.6 m boom, all-sky camera, solar panel, beacon', structure: 'Logs the field and the aurora every minute', hazard: 'None',
      data: ['Field 55 µT, dipping 74°', 'Last substorm: field swing 340 nT', 'Aurora on 9 of the last 12 nights', 'Dose rate now {rad} µSv/h'],
      notes: ['Magnetometer logs downloaded.'] },
    ice: { name: 'Glacier ice', cls: 'Polished glacier ice', kind: 'ice', sample: 'ice core', composition: 'Water ice, silica dust, air bubbles', structure: 'Smooth, glossy, fractured in long sharp lines', hazard: 'Slippery; fractures can be deep',
      notes: ['Glacier ice: polished by blown crystals; a core shows bubble layers and fine silica dust bands.'] },
    crust: { name: 'Salt-frost crust', cls: 'Evaporite and frost pavement', kind: 'mineral', sample: 'salt crust', composition: 'Halite, mirabilite and frost', structure: 'Polygon plates with pressure ridges', hazard: 'None',
      notes: ['Crust: salt and frost plates, pressure ridges a few centimetres high; the glaze reflects the sky.'] },
    sand: { name: 'Silica sand', cls: 'Salt-cemented quartz-glass sand', kind: 'mineral', sample: 'sand', composition: 'Quartz and glass grains, salt cement', structure: 'Thin sharp dune ridges, ripples', hazard: 'Soft on the lee faces',
      notes: ['Sand: pale quartz and glass grains cemented by salt below the surface; dark glass grains in the ripple troughs.'] },
    scree: { name: 'Obsidian scree', cls: 'Volcanic glass gravel', kind: 'mineral', sample: 'scree', composition: 'Obsidian and basalt chips, frost rime', structure: 'Loose gravel on the canyon floor and round the vents', hazard: 'Sharp',
      notes: ['Scree: obsidian chips and basalt, frost on the upper faces.'] },
    icecliff: { name: 'Ice fracture wall', cls: 'Shelf and glacier fracture face', kind: 'ice', sample: 'wall ice core', composition: 'Blue bubble-free ice', structure: 'Sharp fracture faces in the glacier and the shelf\'s brittle edge', hazard: 'Brittle edges: calving, crevasses behind the edge',
      notes: ['Fracture survey: a fresh face, blue and bubble-free; crevasses run parallel to the edge 15-20 m back.', 'Fracture survey: the crack walls show annual dust bands; the fracture is still opening (fresh frost-free edges).'] },
    scarwall: { name: 'Amethyst Scar wall', cls: 'Obsidian and rhyolite canyon wall', kind: 'mineral', sample: 'wall chip', composition: 'Obsidian flows over rhyolite tuff, quartz veins', structure: 'Stepped jagged walls, crystal in the ledges', hazard: 'Falling glass',
      notes: ['Scar wall: three obsidian flows stacked on rhyolite tuff; amethyst grown in the cavities between them.'] },
    warm: { name: 'Warm pool', cls: 'Geothermal pool', kind: 'liquid', sample: 'warm water', composition: 'Fresh water with dissolved CO₂, 34 °C', structure: 'Small clear steaming pools in the stone', hazard: 'Scalding near the vents',
      notes: ['Warm pool: 34 °C at the surface, CO₂ bubbles rising, the only liquid water for kilometres.'] },
    aurora: { name: 'Polar aurora', cls: 'Auroral oval (magnetospheric)', kind: 'sky', composition: 'Atomic oxygen (557.7 nm green), N₂ (blue-violet)', structure: 'Curtains along the auroral oval, driven by the pair\'s flares', hazard: '',
      notes: ['Aurora photometry: green 557.7 nm line dominant, blue-violet N₂⁺ above it; the curtains fold and brighten for a minute, then dim.', 'Aurora photometry: the lower hem moves east at a few hundred metres a second; the tops violet against the stars.'] },
    stars: { name: 'Asterion A and B', cls: 'Red dwarf binary (M3.5 V + M5 V)', kind: 'sky', composition: '', structure: '', hazard: '', notes: ['In the thin air both discs are sharp; the pair stays close together all day.'] },
  },
  props: { pinnacle: 'pinnacle', fin: 'fin', amethyst: 'amethyst', obsidian: 'obsidian', iceblock: 'iceblock', froststone: 'froststone', sastrugi: 'sastrugi', shard: 'shard' },
  fixed: [...NV_VENTS.map((v) => ({ subject: 'vent', x: v.x, z: v.z, r: 1.0 * v.s + 0.4, h: 1.6 * v.s })), { subject: 'mast', x: NV_MAST.x, z: NV_MAST.z, r: 1.5, h: 7.3 }],
  ground(x, z, slope) {
    if (slope > 0.42) return nvAux(x, z) > 0.5 ? 'icecliff' : 'scarwall';
    nvSplat(x, z, _w);
    const i = _w.indexOf(Math.max(..._w));
    return ['ice', 'crust', 'sand', 'scree'][i];
  },
  liquids: { warm: 'warm', glaze: 'crust' },
  objectives: [
    { id: 'samples', text: 'Collect four kinds of ice and mineral sample', on: 'sample', need: 4, distinct: true },
    { id: 'crystal', text: 'Survey three crystal or glass formations', on: 'survey', need: 3, subjects: ['pinnacle', 'fin', 'amethyst'] },
    { id: 'vents', text: 'Measure a Thermal Halo vent', on: 'survey', need: 1, subjects: ['vent'] },
    { id: 'fractures', text: 'Survey the ice fractures (a fracture wall or a calved block)', on: 'survey', need: 1, subjects: ['icecliff', 'iceblock'] },
    { id: 'aurora', text: 'Record the aurora after dark', on: 'aurora', need: 1 },
    { id: 'magnet', text: 'Read the Aurora Shelf magnetometer', on: 'data', need: 1, subjects: ['mast'] },
    { id: 'stars', text: 'Compare the two stars in the thin air', on: 'stars', need: 1 },
    { id: 'biomes', text: 'Reach the Mirror Glacier, Amethyst Scar, Aurora Shelf, Shiver Dunes and Thermal Halo', on: 'visit', need: 5, distinct: true, subjects: ['glacier', 'scar', 'shelf', 'dunes', 'halo'] },
  ],
  readings(x, z, c) {
    const Z = nvZones(x, z);
    const day = clamp(c.sunY * 3, 0, 1);
    // thin air: a high dose, higher still up on the shelf and in a flare (particles funnelled down the field lines)
    const rad = 37 * (0.7 + 0.3 * day) * (1 + 0.8 * c.activity) * (1 + 0.15 * Z.shelf);
    let vent = 0;
    for (const v of NV_VENTS) vent = Math.max(vent, Math.exp(-((Math.hypot(x - v.x, z - v.z) / 12) ** 2)));
    const temp = -150 + 62 * Math.pow(day, 0.7) - 10 * Z.shelf - 8 * c.gust + 30 * Z.halo + 60 * vent;
    return { rad, temp };
  },
  pressure: 0.08,
  steps: { ice: 'ice', crust: 'snow', sand: 'sand', scree: 'gravel', icecliff: 'ice', scarwall: 'gravel' },
  ambience: [
    { id: 'ice_crack', every: 30, gain: [0.25, 0.6], dist: [60, 300] },
    { id: 'ice_groan', every: 55, gain: [0.3, 0.7], dist: [200, 700] },
    { id: 'crystal_tink', every: 14, gain: [0.2, 0.45], dist: [5, 25] },
  ],
  landmarks: ['glacier', 'scar', 'shelf', 'dunes', 'halo', 'salt'],
  gustOf: 'snow',
  intro: 'Field survey: look at a crystal, the ice or a vent for actions · 1 survey · 2 photograph · 3 sample · R scan · after dark look up at the aurora · nothing in view: 1 weather, 3 beacon · J survey log',
};

/** thin air: a faint hiss, muffled; snow grains on the visor in a gust; the ice conducting distant groans */
function nvSound(o: import('../../audio/Audio').Soundscape, env: RegionEnv) {
  o.wind = 0.08 + 0.3 * env.gust;
  o.dust = 0.25 * env.gust;
  o.rumble = Math.max(o.rumble, 0.035);
  o.rustle = 0;
}

export const NIVALITH_WORLD: RegionWorld = {
  map: NIVALITH,
  flora: NV_FLORA,
  env: NV_ENV,
  model: 'nivalith_set',
  // thin, cold, clear air: a deep violet-blue sky, a little ice-crystal haze low down that turns the dawn pink, sparse
  // high cirrus; the shadows take the sky's purple
  // the low haze of ice crystals and silica dust scatters blue and absorbs a little green: at dawn the low red star's
  // light comes through it pink-red and the glow round it spreads broad and lilac; high cirrus catches it
  sky: { betaR: [1.3e-6, 2.3e-6, 6.0e-6], betaM: 3e-6, HM: 6000, g: 0.65, betaD: [1.0e-5, 1.6e-5, 2.8e-5], betaDAbs: [0.04e-5, 1.8e-5, 0.3e-5], HD: 900,
    sunTint: [1.0, 0.72, 0.66], ambient: [0.78, 0.74, 1.0], cloudCoverage: 0.2, cloudDensity: 0.4, cloudAltitude: 5200, cirrus: 0.7, fogDensity: 1.2e-4, fogFalloff: 0.002 },
  look: {
    sets: ['nv_ice', 'nv_crust', 'nv_sand', 'nv_scree', 'nv_rock'], tiles: [5.0, 5.5, 3.0, 2.6, 7], rockSlope: [0.5, 0.8], ground: [0.62, 0.64, 0.8],
    // the rock: obsidian purple-black (the Scar, the Halo), and blue ice where the aux channel says (cliffs, fractures)
    tints: [[1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1], [0.3, 0.23, 0.46]], rock2: [1.15, 1.35, 1.75],
  },
  fogSun: 4,
  envK: 0.85,
  exposureK: 0.85,
  tick: nvTick,
  survey: NV_SURVEY,
  padNotes: {
    lz1: 'Solid glacier ice, no fractures within 110 m; the crystal towers stand 500 m out and beyond.',
    lz2: 'Shelf interior 380 m from the brittle edge (crevasses behind it); magnetometer mast 125 m north-east.',
  },
  sound: nvSound,
};
