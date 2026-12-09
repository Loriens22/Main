import * as THREE from 'three';
import type { FloraConfig } from '../region/RegionFlora';
import type { EnvConfig, RegionEnv } from '../region/RegionEnv';
import type { RegionWorld } from '../region/worlds';
import type { SurveyConfig } from '../region/Survey';
import { CINDERVALE, CV_GIANTS, CV_STATION, CV_VENTS, cvFlora, cvSplat, cvZones } from './CindervaleMap';
import { clamp } from '../../core/math';

/*
 * Cindervale's surface (Part 2 directive, section 22; IMAGES 23-24): the rock and set pieces, the brines, the rose
 * dust in the air and the gusts that carry it, the fumaroles, the glowing cliff facings and the survey beacon.
 */

export const CV_FLORA: FloraConfig = {
  name: 'cindervale',
  kinds: [
    { name: 'spire', density: 'spire', spacing: 17, near: ['spire_a', 'spire_b', 'spire_c', 'spire_d', 'spire_e'], far: ['spire_far_a', 'spire_far_b'],
      r0: 280, r1: 1500, scale: [0.45, 2.6], trunk: [1.7, 18], tilt: 0.12, stretch: [0.85, 1.35],
      detail: { ids: ['spire_a_hd', 'spire_b_hd', 'spire_c_hd', 'spire_d_hd', 'spire_e_hd'], r: 95, replace: true } },
    { name: 'slab', density: 'slab', spacing: 30, near: ['slab_a', 'slab_b'], far: [], r0: 320, r1: 320, scale: [0.6, 1.4], trunk: [3.6, 2] },
    { name: 'rubble', density: 'rubble', spacing: 5, near: ['rubble_a', 'rubble_b', 'rubble_c'], far: [], r0: 60, r1: 60, scale: [0.6, 1.8], shadow: false },
    { name: 'precip', density: 'precip', spacing: 7, near: ['precip_a', 'precip_b'], far: [], r0: 100, r1: 100, scale: [0.6, 1.7], shadow: false },
    // ground cover round the feet (asterion_cover), turned to the slope
    { name: 'grit', density: 'grit', spacing: 1.45, near: ['cvc_grit_a', 'cvc_grit_b'], far: [], shadow: false, conform: true, fade: true, r0: 24, r1: 24, scale: [0.8, 1.3], seed: 501 },
    { name: 'saltc', density: 'saltc', spacing: 2.0, near: ['cvc_salt'], far: [], shadow: false, conform: true, fade: true, r0: 24, r1: 24, scale: [0.7, 1.3], seed: 502 },
    { name: 'glassc', density: 'glassc', spacing: 2.2, near: ['cvc_glass'], far: [], shadow: false, conform: true, fade: true, r0: 26, r1: 26, scale: [0.8, 1.4], seed: 503 },
    { name: 'facet', density: 'facet', spacing: 9, near: ['facet'], far: [], r0: 450, r1: 450, scale: [0.8, 2.2] },
  ],
  density: cvFlora,
  pieces(place, height, oy, ox, oz) {
    for (const g of CV_GIANTS) place(['giant_a', 'giant_b', 'giant_c'][g.seed % 3], g.x, height(g.x - ox, g.z - oz) - 4, g.z, g.h / 100, g.seed * 2.3);
    for (const v of CV_VENTS) place('vent', v.x, height(v.x - ox, v.z - oz) - 0.15, v.z, v.s, v.x * 0.01);
    place('station', CV_STATION.x, height(CV_STATION.x - ox, CV_STATION.z - oz), CV_STATION.z, 1, CV_STATION.yaw);
    void oy;
  },
};

export const CV_ENV: EnvConfig = {
  waters: {
    // chloride-sulphate brines: dark, mirror-smooth, the sun laid across them in streaks (IMAGE 24)
    brine: { color: [0.025, 0.03, 0.045], rough: 0.03, opacity: 0.9, ripple: 0.12, env: 1.5 },
    // the Redglass basin's channels: a red-orange film over the crust
    redglass: { color: [0.3, 0.07, 0.03], rough: 0.04, opacity: 0.86, ripple: 0.1, env: 1.4 },
    // the rift's mirror pools over white precipitates
    mirror: { color: [0.35, 0.36, 0.37], rough: 0.02, opacity: 0.7, ripple: 0.05, env: 1.6 },
  },
  // rose dust and grit in the air (IMAGE 24's heavy dusty fog), much more of it in a gust
  particles: { count: 1400, radius: 70, colors: [[0.78, 0.6, 0.58], [0.62, 0.5, 0.52], [0.9, 0.74, 0.66]], alpha: 0.18, size: 0.9, additive: false, drift: 1.6, rise: 0.02, swirl: 2.2, height: 18 },
  plumes: { at: CV_VENTS, color: [0.92, 0.88, 0.74], height: 22 },
  gusts: { every: [55, 120], last: [14, 24], fog: 3.2 },
  wind: { speed: 5, dir: 2.6 },
};

/** each frame: the beacon lamp's flash, the cliff facings glowing when both stars light them */
export function cvTick(env: RegionEnv, ctx: { t: number; sunA: THREE.Vector3; sunB: THREE.Vector3 | null }) {
  const a = env as RegionEnv & { _cv?: { lamp: THREE.MeshStandardMaterial[]; facet: THREE.MeshStandardMaterial[] } };
  if (!a._cv && env.flora) {
    const lamp: THREE.MeshStandardMaterial[] = [], facet: THREE.MeshStandardMaterial[] = [];
    env.flora.group.traverse((o) => {
      const m = (o as THREE.Mesh).material as THREE.MeshStandardMaterial | undefined;
      if (!m || !(o as THREE.Mesh).isMesh) return;
      if (m.name === 'cv_lamp' && !lamp.includes(m)) lamp.push(m);
      if (m.name === 'cv_facet' && !facet.includes(m)) facet.push(m);
    });
    a._cv = { lamp, facet };
  }
  const k = a._cv;
  if (!k) return;
  // the beacon: a short bright flash every two seconds
  const ph = ctx.t % 2;
  for (const m of k.lamp) m.emissiveIntensity = ph < 0.18 ? 9 : 0.25;
  // Twinflare: the glassy facings glow when both red stars are up and lighting the west-facing cliffs
  const up = (d: THREE.Vector3 | null) => (d ? THREE.MathUtils.smoothstep(d.y, 0.0, 0.12) * THREE.MathUtils.clamp(0.4 - d.x * 0.6, 0, 1) : 0);
  const both = up(ctx.sunA) * up(ctx.sunB);
  for (const m of k.facet) m.emissiveIntensity = 0.25 + 3.2 * both;
}


/** the field survey: the directive's surface work on Cindervale (section 22) */
const _w = [0, 0, 0, 0];
export const CV_SURVEY: SurveyConfig = {
  subjects: {
    spire: { name: 'Needle spire', cls: 'Columnar basalt-glass erosion spire', kind: 'formation', size: 20, sample: 'basalt-glass chip',
      composition: 'Basaltic glass and columnar basalt over a welded-tuff base; iron and titanium oxides on the faces',
      structure: 'Eroded remnant of a lava-flow column field; wind-cut flutes on the windward face, fracture steps every 3-4 m',
      hazard: 'Unstable: spalling slabs, do not climb; keep 1.5 × its height clear when landing',
      notes: ['Spire survey: {h} m tall, leaning {lean}°; columnar basalt glass on a rose tuff plinth, wind flutes on the west face.', 'Spire survey: {h} m, lean {lean}°; three fracture steps, the uppermost spalled recently (fresh black faces, no dust).', 'Spire survey: {h} m; a sand-blasted waist half a metre above the flats, the column above it intact.'] },
    slab: { name: 'Fractured slab', cls: 'Tabular basalt, thermally cracked', kind: 'formation', size: 2, sample: 'slab chip',
      composition: 'Vesicular basalt with sulphate infill in the cracks', structure: 'A flow lobe broken by daily heating and cooling into blocks', hazard: 'Sharp edges',
      notes: ['Slab: {h} m thick, split into blocks along cooling joints; white sulphate fills the cracks.', 'Slab: the surface pitted by wind; dust packed in the vesicles.'] },
    rubble: { name: 'Loose rubble', cls: 'Basalt and tuff clasts', kind: 'mineral', size: 0.4, sample: 'basalt pebbles',
      composition: 'Angular basalt, rose tuff, a little glass', structure: 'Fallen from the spires, rounded slightly by the wind', hazard: 'Uneven footing',
      notes: ['Rubble: angular clasts 5-30 cm, most from the nearest spire; desert varnish on the upper faces.'] },
    precip: { name: 'Salt hoppers', cls: 'Halite-thenardite hopper crystals', kind: 'mineral', size: 0.6, sample: 'salt hopper crystals',
      composition: 'Sodium chloride and sodium sulphate', structure: 'Stepped cubic crystals grown from evaporating brine', hazard: 'None (do not taste)',
      notes: ['Precipitates: stepped hopper cubes to 40 cm, grown in the last dry season; needle sprays of thenardite.'] },
    facet: { name: 'Glassy facing', cls: 'Hematite-stained obsidian blades', kind: 'mineral', size: 1.8, sample: 'glassy blade fragment',
      composition: 'Obsidian with hematite films', structure: 'Blades grown on the cliff; they glow under both stars (thin-film interference in the hematite)', hazard: 'Razor edges',
      notes: ['Facing: obsidian blades with a hematite film; the glow comes from interference when the two stars light them from slightly different angles.'] },
    fumarole: { name: 'Fumarole', cls: 'Sulphurous gas vent', kind: 'formation', size: 1.2, sample: 'sulphur crust',
      composition: 'SO₂, H₂S, steam; native sulphur on the rim', structure: 'A crusted cone over a fracture of the rift floor', hazard: 'Hot gas ~95 °C, corrosive: keep 3 m away',
      notes: ['Fumarole: outlet gas {t} °C at the rim, sulphur needles on the crust, the plume bending downwind.'] },
    station: { name: 'Faint Horizon Station', cls: 'Automated survey beacon ASV-05', kind: 'equipment', size: 3.6,
      composition: 'Mast, beacon, anemometer, radiation sensor, solar panel', structure: 'Logs wind, dust, radiation and both stars every 10 min', hazard: 'None',
      data: ['Dose rate now {rad} µSv/h', '24 h mean 25 µSv/h, peak 61 µSv/h in the last flare', 'Wind 4-19 m/s, gusts 31 m/s', 'Dust events: 6 in 24 h, visibility down to 40 m'],
      notes: ['Station logs downloaded: radiation, wind, dust and both stars every 10 minutes since landing day.'] },
    dust: { name: 'Rose volcanic dust', cls: 'Wind-sorted basaltic ash', kind: 'mineral', sample: 'dust (sealed vial)',
      composition: 'Basaltic ash, tuff fines, a little sulphate', structure: 'Wind ripples a few cm high', hazard: 'Abrasive: keep it out of seals',
      notes: ['Dust: fine rose ash in ripples, grains 30-200 µm; it gets into everything.'] },
    flats: { name: 'Brine-soaked mud', cls: 'Basaltic mud under a brine film', kind: 'mineral', sample: 'mud core',
      composition: 'Basaltic clay, chloride-sulphate brine', structure: 'Wind-combed ripples, salt tide lines', hazard: 'Slippery; brine is corrosive',
      notes: ['Flats: dark mud under a millimetre of brine, salt lines of the last dry-out; brine at {t} °C.'] },
    crust: { name: 'Mineral precipitate crust', cls: 'Evaporite pavement', kind: 'mineral', sample: 'crust plate',
      composition: 'Halite, gypsum, thenardite', structure: 'Polygonal plates with raised rims', hazard: 'Thin in places over brine',
      notes: ['Crust: polygon plates 30-80 cm with raised rims; under them, damp salt.'] },
    redglass: { name: 'Redglass crust', cls: 'Iron-rich evaporite glaze', kind: 'mineral', sample: 'red evaporite',
      composition: 'Hematite, jarosite and halite glaze', structure: 'A smooth red-orange film over iron mud; conductive brine channels', hazard: 'Conductive brine (electrical gear stays dry)',
      notes: ['Redglass: a hematite-jarosite glaze 2-5 mm thick, the channels below it conductive (0.4 S/m).'] },
    strata: { name: 'Mineral layers', cls: 'Interbedded basalt, tuff and evaporite', kind: 'mineral', sample: 'layer core',
      composition: 'Basalt flows, rose welded tuff, white evaporite seams', structure: 'A layered sequence exposed by the wind and the faults', hazard: 'Loose blocks above',
      notes: ['Mineral layers: 11 beds in the exposed face, basalt flows between rose tuffs, two white evaporite seams (dry seasons).', 'Mineral layers: a tuff bed with glass shards, cross-bedded by old winds; above it a basalt flow with a red baked contact.'] },
    brine: { name: 'Brine pool', cls: 'Chloride-sulphate brine', kind: 'liquid', sample: 'brine (sealed)',
      composition: 'Na-Mg chloride-sulphate brine, 31 % dissolved salts', structure: 'Shallow standing liquid; stays liquid at 0.45 bar and up to 160 °C because of its salts', hazard: 'Corrosive, hot by day',
      notes: ['Brine: {t} °C, pH 4.1, mirror-smooth until a gust ripples it.'] },
    redbrine: { name: 'Redglass channel', cls: 'Iron-rich brine', kind: 'liquid', sample: 'channel brine',
      composition: 'Iron chloride brine, hematite colloids', structure: 'Shallow conductive channels under the glaze', hazard: 'Conductive, corrosive',
      notes: ['Channel brine: red colloidal iron, conductive; it stains the sampling scoop.'] },
    mirror: { name: 'Mirror pool', cls: 'Saturated brine over precipitates', kind: 'liquid', sample: 'mirror-pool brine',
      composition: 'Saturated halite brine', structure: 'Still pools over white crust on the rift floor', hazard: 'Hot near the fumaroles',
      notes: ['Mirror pool: saturated brine over white crust; crystals growing at the edge as it evaporates.'] },
    stars: { name: 'Asterion A and B', cls: 'Red dwarf binary (M3.5 V + M5 V)', kind: 'sky', composition: '', structure: '', hazard: 'Do not look at them unfiltered for long',
      notes: ['Through the dust the pair looks redder and the gap between them blurs.', 'Both discs sharp at the horizon in clear air: B is fainter, redder and a little smaller.'] },
  },
  props: { spire: 'spire', slab: 'slab', rubble: 'rubble', precip: 'precip', facet: 'facet' },
  fixed: [...CV_VENTS.map((v) => ({ subject: 'fumarole', x: v.x, z: v.z, r: 1.6 * v.s, h: 1.2 })), { subject: 'station', x: CV_STATION.x, z: CV_STATION.z, r: 1.4, h: 3.6 }],
  ground(x, z, slope) {
    if (slope > 0.42) return 'strata';
    cvSplat(x, z, _w);
    const i = _w.indexOf(Math.max(..._w));
    return ['dust', 'flats', 'crust', 'redglass'][i];
  },
  liquids: { brine: 'brine', redglass: 'redbrine', mirror: 'mirror' },
  objectives: [
    { id: 'layers', text: 'Scan mineral layers and formations (3 scans)', on: 'scan', need: 3, subjects: ['strata', 'spire', 'slab', 'facet', 'crust', 'redglass'] },
    { id: 'samples', text: 'Collect four kinds of abiotic sample', on: 'sample', need: 4, distinct: true },
    { id: 'readings', text: 'Measure radiation and wind (3 readings)', on: 'air', need: 3 },
    { id: 'spires', text: 'Survey three spire formations', on: 'survey', need: 3, subjects: ['spire'] },
    { id: 'station', text: 'Download Faint Horizon Station\'s logs', on: 'data', need: 1, subjects: ['station'] },
    { id: 'stars', text: 'Compare the two star sources', on: 'stars', need: 1 },
    { id: 'beacon', text: 'Place an emergency beacon', on: 'beacon', need: 1 },
    { id: 'landmarks', text: 'Reach the Needle Sea, Redglass Basin, Twinflare Escarpment, the Rift of Mirrors and the station', on: 'visit', need: 5, distinct: true, subjects: ['needle', 'redglass', 'scarp', 'rift', 'station'] },
  ],
  readings(x, z, c) {
    const Z = cvZones(x, z);
    const day = clamp(c.sunY * 3, 0, 1);
    // thin magnetosphere, thin air: a high dose; more over the uranium-bearing evaporites of Redglass, more in a flare
    const rad = 25 * (0.55 + 0.45 * day) * (1 + 0.6 * c.activity) * (1 + 0.6 * Z.red + 0.2 * Z.rift);
    const temp = 45 + 95 * Math.pow(day, 0.8) - 6 * c.gust + 30 * Z.rift * 0.3;
    return { rad, temp };
  },
  pressure: 0.45,
  steps: { dust: 'sand', flats: 'mud', crust: 'crust', redglass: 'crust', strata: 'gravel' },
  ambience: [
    { id: 'geo_crackle', every: 35, gain: [0.3, 0.7], dist: [150, 700] },
    { id: 'gravel_settle', every: 22, gain: [0.3, 0.6], dist: [15, 70] },
  ],
  landmarks: ['needle', 'redglass', 'scarp', 'rift', 'station'],
  gustOf: 'dust',
  intro: 'Field survey: look at a spire, the ground or a pool for actions · 1 survey · 2 photograph · 3 sample · R scan · nothing in view: 1 weather, 3 beacon · J survey log',
};

/** the wind's grit on the visor and the distant geology */
function cvSound(o: import('../../audio/Audio').Soundscape, env: RegionEnv) {
  o.dust = 0.25 + 0.6 * env.gust;
  o.wind = Math.max(o.wind, 0.3 + 0.5 * env.gust);
  o.rumble = Math.max(o.rumble, 0.06);
}

export const CINDERVALE_WORLD: RegionWorld = {
  map: CINDERVALE,
  flora: CV_FLORA,
  env: CV_ENV,
  model: 'cindervale_set',
  fogSun: 2.2,
  envK: 0.42,
  exposureK: 0.62,
  // heavy rose dust low in the air, a hazy blue-grey sky above it (IMAGE 24)
  // the star: huge and overwhelmingly bright through the haze, reddish-white, with a wide forward-scattering glow
  sky: { betaR: [2.6e-6, 4.6e-6, 8.4e-6], betaM: 6.5e-5, HM: 2400, g: 0.86, betaD: [4.4e-5, 3.0e-5, 2.0e-5], betaDAbs: [0.25e-5, 1.2e-5, 2.8e-5], HD: 1500,
    ambient: [1.0, 0.8, 0.84], cloudCoverage: 0.0, cirrus: 0.18, fogDensity: 3.4e-4, fogFalloff: 0.0022, sunDisc: [1.0, 0.8, 0.66], sunDiscGain: 0.9,
    // the light itself rose-red (the dust takes the blue out of it)
    sunTint: [1.0, 0.74, 0.62] },
  look: { sets: ['cv_dust', 'cv_flats', 'cv_crust', 'cv_redglass', 'cv_rock'], tiles: [3.2, 4.0, 3.5, 4.5, 7], rockSlope: [0.3, 0.58], ground: [0.16, 0.14, 0.17] },
  tick: cvTick,
  survey: CV_SURVEY,
  padNotes: {
    lz1: 'Certified rock shelf; the nearest spires (spalling, unstable) stand 115 m out; the nearest fumarole 500 m.',
    lz2: 'Plateau top; the escarpment\'s edge and its glassy facings 435 m west; the nearest fumarole 490 m.',
  },
  sound: cvSound,
};
