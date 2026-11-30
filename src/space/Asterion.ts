/**
 * The ASTERION BINARY SYSTEM (game fiction, Part 2 directive): two red dwarfs 4.24 light-years from the Sun and
 * exactly four planets on circumbinary orbits. Names and values are fictional but kept physically consistent (the
 * habitable zone follows the pair's combined luminosity; surface gravity follows mass and radius). One data file:
 * nothing about these worlds is improvised elsewhere.
 */
export const LY = 9.4607304725808e15;
export const AU_M = 1.495978707e11;
export const G_EARTH = 9.80665;

export interface StarDef { id: string; name: string; spectral: string; mass: number; radius: number; teff: number; lum: number; color: string }
export interface Site { id: string; name: string; lon: number; lat: number; note: string }
export interface PlanetDef {
  id: string; name: string; index: number;
  /** semi-major axis (AU, round the pair's barycentre), orbital period (days) */
  a: number; period: number;
  /** radius and mass relative to the Earth; surface gravity (m/s^2) */
  radius: number; mass: number; gravity: number;
  atmosphere: string; pressure: number; temp: [number, number];
  fauna: boolean; faunaNote: string;
  look: string; poi: string[]; landing: string[];
  /** solar day (h), axial tilt (deg), Bond albedo, equilibrium temperature (K, from the pair's light and the albedo) */
  dayHours: number; tilt: number; albedo: number; teq: number;
  /** surface magnetic field (microtesla) and the surface radiation dose (mSv/day, quiet stars; flares add) */
  magnetic: number; radiation: number;
  crust: string; climate: string; sky: string; moons: string;
  /** landing zones (the pods' targets; lon east, lat) and named regions */
  sites: Site[]; regions: Site[];
  /** what the orbital survey reports, line by line */
  scan: string[];
}

export const ASTERION = {
  name: 'ASTERION BINARY SYSTEM',
  distanceLy: 4.24,
  /** direction from the Sun (J2000 equatorial, deg): a fictional placement in the southern sky (Ara), clear of any
   *  real nearby star */
  ra: 254.3, dec: -48.7,
  /** a close pair: the planets all orbit outside the binary's critical stability radius (~2.4 separations) */
  binary: { separationAu: 0.020, periodDays: 1.49 },
  stars: [
    { id: 'asterionA', name: 'Asterion A', spectral: 'M3.5 V', mass: 0.31, radius: 0.30, teff: 3350, lum: 0.0110, color: '#ffb27a' },
    { id: 'asterionB', name: 'Asterion B', spectral: 'M5 V', mass: 0.17, radius: 0.19, teff: 3050, lum: 0.0035, color: '#ff8e5c' },
  ] as StarDef[],
  planets: [
    {
      id: 'lyravia', name: 'Lyravia', index: 1, a: 0.118, period: 21.3, radius: 1.08, mass: 1.12, gravity: 9.42,
      atmosphere: 'N₂ 77 % · O₂ 19 % · Ar · CO₂ 0.06 %', pressure: 1.1, temp: [-5, 31],
      fauna: true, faunaNote: 'Six native animal species confirmed',
      look: 'Iridescent ringed world under a thick, banded high haze: pink and teal forests, floating-island uplands, shallow rainbow-tinted lakes',
      poi: ['Bloomrise Meadows', 'Tealwood Edge', 'Floating Isles', 'Crimson Canopy', 'Glowmere Pools'],
      landing: ['Meadow Basin (LZ-1)', 'Teal Forest Edge (LZ-2)', 'Floating Isles (LZ-3)'],
      dayHours: 29.5, tilt: 16, albedo: 0.38, teq: 250, magnetic: 41, radiation: 0.012,
      crust: 'Granitic continents and basalt seafloor; 61 % ocean; soils rich in iron-poor clays',
      climate: 'Temperate, humid; a 1.1-bar air under a high photochemical haze deck (8-14 km) whose aerosol sizes paint the pastel bands; the deck thins to a veil over the equatorial highlands',
      sky: 'Cyan by day under the veil, violet at dusk; the ring a pale arch across the southern sky; the two stars move together, never more than ten degrees apart as they circle each other every day and a half',
      moons: 'None; slender ringlets of ice and silicate at 1.64-1.84 radii (coloured by tholin-like coatings)',
      sites: [
        { id: 'lz1', name: 'Meadow Basin', lon: 38, lat: 14, note: 'Pink meadow plain, firm ground, open sky; under the ring arch' },
        { id: 'lz2', name: 'Teal Forest Edge', lon: 47, lat: 9, note: 'Clearing between teal woods and turquoise flats' },
        { id: 'lz3', name: 'Floating Isles', lon: 25, lat: 22, note: 'Plateau below the floating-island uplands' },
      ],
      regions: [
        { id: 'r1', name: 'Bloomrise Meadows', lon: 38, lat: 14, note: 'White-crowned and pink vegetation over turquoise ground patches' },
        { id: 'r2', name: 'Crimson Canopy', lon: 52, lat: 16, note: 'Elevated red forest structures' },
        { id: 'r3', name: 'Floating Isles', lon: 24, lat: 23, note: 'Rock masses held aloft on gas-filled root cushions (see the codex)' },
        { id: 'r4', name: 'Glowmere Pools', lon: 44, lat: 4, note: 'Shallow iridescent pools that glow on contact at night' },
      ],
      scan: [
        'Haze deck: photochemical aerosols in three size modes; cyan/mint bands are 0.2-0.4 µm sulphate-organic particles, lilac zones coarser',
        'North polar vortex: octagonal, 2 400 km across, stable for the whole survey',
        'Surface: 39 % land; chlorophyll-like pigments absorbing at 700-900 nm (tuned to red-dwarf light)',
        'Rings: 8 ringlets, optical depth up to 0.65, particle colour from tholin-like coatings',
        'Biosignatures: O₂ with CH₄ in disequilibrium; six large animal species tracked from orbit',
        'Landing: three certified zones under the equatorial veil',
      ],
    },
    {
      id: 'cindervale', name: 'Cindervale', index: 2, a: 0.072, period: 10.2, radius: 0.94, mass: 0.83, gravity: 9.21,
      atmosphere: 'CO₂ 68 % · N₂ 29 % · SO₂ haze (photochemical smog)', pressure: 0.45, temp: [40, 160],
      fauna: false, faunaNote: 'No fauna (none in this survey phase)',
      look: 'Dark blue world: reflective volcanic-mineral flats, brine pools, jagged spires, a red-lit horizon',
      poi: ['The Needle Sea', 'Redglass Basin', 'Twinflare Escarpment', 'Rift of Mirrors', 'Faint Horizon Station'],
      landing: ['Needle Sea Shelf (LZ-1)', 'Twinflare Escarpment (LZ-2)'],
      dayHours: 86, tilt: 4, albedo: 0.18, teq: 343, magnetic: 4, radiation: 0.6,
      crust: 'Iron-rich basalt glass and dark silicates (the blue cast), mineral flats of chloride-sulphate brines; local fumaroles',
      climate: 'Hot and dusty; strong day-night contrast over the 86-hour day; dust gusts lower the visibility; the brines stay liquid where water would boil',
      sky: 'Hazy blue-grey with rose dust near the horizon; the pair overwhelming, reddish-white through the haze',
      moons: 'None',
      sites: [
        { id: 'lz1', name: 'Needle Sea Shelf', lon: -62, lat: -8, note: 'Certified rock shelf beside the spire flats' },
        { id: 'lz2', name: 'Twinflare Escarpment', lon: -52, lat: -14, note: 'Plateau top; the cliffs glow when both stars light them' },
      ],
      regions: [
        { id: 'r1', name: 'The Needle Sea', lon: -60, lat: -6, note: 'Hundreds of eroded black spires along reflective flats' },
        { id: 'r2', name: 'Redglass Basin', lon: -40, lat: 4, note: 'Red-orange reflective crust with shallow conductive channels' },
        { id: 'r3', name: 'Twinflare Escarpment', lon: -52, lat: -15, note: 'Wide plateaus' },
        { id: 'r4', name: 'Rift of Mirrors', lon: -70, lat: 12, note: 'Long fracture valley of bright mineral precipitates' },
        { id: 'r5', name: 'Faint Horizon Station', lon: -61, lat: -9, note: 'A small human survey beacon (no crew)' },
      ],
      scan: [
        'Crust: basaltic glass with Fe²⁺ absorption (the deep blue); dark mineral flats with high specular reflectance',
        'Liquids: chloride-sulphate brines (too hot for open water at 0.45 bar); a few metres deep at most',
        'Haze: SO₂ photochemistry makes sulphate smog; whitish in reflected light, rose-pink seen against the stars',
        'Magnetic field weak (4 µT): surface dose 0.6 mSv/day, more during flares — suits and short stays',
        'No biosignatures. Geothermal outgassing at 14 sites',
      ],
    },
    {
      id: 'verdantis', name: 'Verdantis', index: 3, a: 0.155, period: 32.0, radius: 1.21, mass: 1.6, gravity: 10.72,
      atmosphere: 'N₂ 71 % · CO₂ 4 % · O₂ 22 % · H₂O (humid)', pressure: 2.3, temp: [18, 42],
      fauna: false, faunaNote: 'No fauna (plants only)',
      look: 'Teal and green humid world: mist, marshes, bioluminescent vegetation, immense silent fronds',
      poi: ['Mistroot Marsh', 'Spirefern Cathedral', 'Lumen Glen', 'Glassleaf Fen', 'Crescent Lookout'],
      landing: ['Mistroot Marsh (LZ-1)', 'Crescent Lookout (LZ-2)'],
      dayHours: 41, tilt: 9, albedo: 0.30, teq: 225, magnetic: 22, radiation: 0.008,
      crust: 'Continental shields under deep soils and marsh peat; shallow warm seas',
      climate: 'Hot, humid and still; dense fog with smooth visibility gradients; a strong greenhouse (2.3 bar, 4 % CO₂, water vapour)',
      sky: 'Cyan-green diffuse sky; low red starlight through the fog; the moons Ostra and Pell as pale crescents',
      moons: 'Ostra (2 600 km radius, 34 000 km: 8.8° of sky) and Pell (900 km, 64 000 km)',
      sites: [
        { id: 'lz1', name: 'Mistroot Marsh', lon: 118, lat: 6, note: 'Root-mat shelf above black shallow water' },
        { id: 'lz2', name: 'Crescent Lookout', lon: 126, lat: 12, note: 'High ridge with a view of the moons' },
      ],
      regions: [
        { id: 'r1', name: 'Mistroot Marsh', lon: 118, lat: 6, note: 'Black shallow water and wide root mats' },
        { id: 'r2', name: 'Spirefern Cathedral', lon: 121, lat: 9, note: 'Giant thorned botanical towers' },
        { id: 'r3', name: 'Lumen Glen', lon: 115, lat: 10, note: 'Sheltered glowing sporebeds' },
        { id: 'r4', name: 'Glassleaf Fen', lon: 122, lat: 3, note: 'Transparent leaf membranes, dripping canopies' },
        { id: 'r5', name: 'Crescent Lookout', lon: 126, lat: 12, note: 'Ridge-top view of Ostra and Pell' },
      ],
      scan: [
        'Vegetation over 58 % of the land; pigments absorbing across 600-1000 nm (red-dwarf-tuned): dark teal-green from orbit',
        'Upper atmosphere: green airglow and a deep scattering haze (the green limb)',
        'Fog: liquid water droplets 4-12 µm, thickest at dawn',
        'Moons: Ostra (pale, icy) and Pell (dark)',
        'No animal life detected: no motion, no thermal signatures of fauna',
      ],
    },
    {
      id: 'nivalith', name: 'Nivalith', index: 4, a: 0.26, period: 69.7, radius: 0.86, mass: 0.62, gravity: 8.22,
      atmosphere: 'N₂ 88 % · Ar 9 % · CH₄ traces (thin)', pressure: 0.08, temp: [-160, -70],
      fauna: false, faunaNote: 'No fauna',
      look: 'Violet-white glacial silica world: glass ridges, salt plains, obsidian canyons, blue-green polar auroras',
      poi: ['Mirror Glacier', 'Amethyst Scar', 'Aurora Shelf', 'Shiver Dunes', 'Thermal Halo'],
      landing: ['Mirror Glacier (LZ-1)', 'Aurora Shelf (LZ-2)'],
      dayHours: 19, tilt: 23, albedo: 0.55, teq: 155, magnetic: 55, radiation: 0.9,
      crust: 'Water-ice glaciers and silica-rich glass (impact and volcanic), salt-cemented sands, obsidian',
      climate: 'Thin, cold air with strong particulate winds in storms; a deep night; warm geothermal vents locally',
      sky: 'Black-blue by day with brilliant stars; a low red star paints the dawn pink; blue-green auroral curtains at night',
      moons: 'None; no ring',
      sites: [
        { id: 'lz1', name: 'Mirror Glacier', lon: -150, lat: 38, note: 'Smooth miles-wide ice; firm, flat' },
        { id: 'lz2', name: 'Aurora Shelf', lon: -140, lat: 64, note: 'Elevated plateau under the polar curtains' },
      ],
      regions: [
        { id: 'r1', name: 'Mirror Glacier', lon: -150, lat: 38, note: 'Smooth ice with sharp blue fractures' },
        { id: 'r2', name: 'Amethyst Scar', lon: 80, lat: -12, note: 'Purple-black canyon with translucent crystal walls' },
        { id: 'r3', name: 'Aurora Shelf', lon: -140, lat: 64, note: 'Ice plateau under the polar ovals' },
        { id: 'r4', name: 'Shiver Dunes', lon: -120, lat: 30, note: 'Pale silica sand in thin ridges' },
        { id: 'r5', name: 'Thermal Halo', lon: -160, lat: 44, note: 'Steam plumes and frost-darkened stone round vents' },
      ],
      scan: [
        'Surface: water ice and silica glass; salt plains of sodium and magnesium sulphates',
        'Magnetic field 55 µT, dipole tilted 9°: auroral ovals at 68° magnetic latitude, brightening a day after each flare',
        'Atmosphere 0.08 bar: suits pressurised; sound carries poorly',
        'Subsurface water indicators beneath the Mirror Glacier (radar)',
        'No biosignatures',
      ],
    },
  ] as PlanetDef[],
};

/** combined luminosity (Suns) and the habitable zone (AU) of the pair */
export function asterionHZ() {
  const L = ASTERION.stars.reduce((s, x) => s + x.lum, 0);
  return { lum: L, inner: Math.sqrt(L / 1.1), outer: Math.sqrt(L / 0.53) };
}

/** Where the Asterion barycentre lies in the Sun's frame (heliocentric ecliptic, m), and the inverse. The Asterion
 *  system's own frame keeps the ecliptic's axes, so directions to distant stars are the same in both. */
import { eqToEcl } from './Ephemeris';
let _off: [number, number, number] | null = null;
export function asterionOffset(): [number, number, number] {
  if (!_off) { const d = eqToEcl(ASTERION.ra, ASTERION.dec), D = ASTERION.distanceLy * LY; _off = [d[0] * D, d[1] * D, d[2] * D]; }
  return _off;
}

/** a planet's data by id */
export const PLANET: Record<string, PlanetDef> = Object.fromEntries(ASTERION.planets.map((p) => [p.id, p]));

// --------------------------------------------------------------------------------------------- the stars' flares
/*
 * Red dwarfs flare: a rise of a few minutes, an exponential decline over tens of minutes, a few times a day on
 * these two (B, the smaller and more convective, more often). Deterministic in time (a hash of each hour), so the
 * whole game sees the same flares and they survive time compression and saves. Amplitude is the fractional rise in
 * visible light at the peak (the big ones double the star; most are a few per cent).
 */
const FLARE = { asterion_a: { perDay: 1.6, seed: 17 }, asterion_b: { perDay: 3.2, seed: 41 } } as Record<string, { perDay: number; seed: number }>;
function hash(k: number, s: number) {
  let h = (Math.floor(k) | 0) ^ Math.imul(s, 0x9e3779b1);
  h = Math.imul(h ^ (h >>> 16), 0x85ebca6b);
  h = Math.imul(h ^ (h >>> 13), 0xc2b2ae35);
  h ^= h >>> 16;
  return (h >>> 0) / 4294967296;
}
/** the flare (if any) that starts in hour bin k of a star */
function flareIn(id: string, k: number) {
  const f = FLARE[id];
  if (hash(k, f.seed) > f.perDay / 24) return null;
  const big = hash(k, f.seed + 3);
  return {
    t0: (k + hash(k, f.seed + 1)) / 24, amp: 0.03 + 1.1 * big ** 6, rise: 2.5 / 1440, tau: (6 + 40 * hash(k, f.seed + 2)) / 1440,
    lat: (hash(k, f.seed + 4) - 0.5) * 70, lon: hash(k, f.seed + 5) * 360,
  };
}
/** a star's flare brightening now (fraction of its quiet light) and where on it the brightest one is (deg, star frame) */
export function starFlare(id: string, jd: number) {
  const k0 = Math.floor(jd * 24);
  let level = 0, best = 0, lat = 0, lon = 0;
  for (let k = k0 - 6; k <= k0; k++) {
    const f = flareIn(id, k);
    if (!f || jd < f.t0) continue;
    const dt = jd - f.t0;
    const v = f.amp * (dt < f.rise ? dt / f.rise : Math.exp(-(dt - f.rise) / f.tau));
    level += v;
    if (v > best) { best = v; lat = f.lat; lon = f.lon; }
  }
  return { level, lat, lon };
}
/** magnetospheric activity at the planets (0 quiet .. ~1.5 storm): the flares' ejecta arrive about a day later */
export function asterionActivity(jd: number) {
  let a = 0.22;
  for (const id in FLARE) {
    const k0 = Math.floor(jd * 24);
    for (let k = k0 - 72; k <= k0; k++) {
      const f = flareIn(id, k);
      if (!f || f.amp < 0.08) continue;
      const d = (jd - f.t0 - 1.1) / 0.35;
      a += f.amp * 0.9 * Math.exp(-d * d);
    }
  }
  return Math.min(1.6, a);
}
