import { AU, BODY, BodyDef, SystemId, R_G } from './Bodies';
import type { V3 } from './Kepler';
import { state } from './Ephemeris';
import { AtmosphereParams, EARTH_ATMOSPHERE } from '../render/Sky';

/** the Asterion pair's luminosities (suns) */
export const ASTERION_LUM: Record<string, number> = { asterion_a: 0.011, asterion_b: 0.0035 };
/**
 * Colour of Asterion light as seen by an eye adapted to it: a 3350 K star and a 3050 K one. Chromatic adaptation
 * takes most of the orange out of a single dominant light (a 3300 K lamp looks warm, not orange, after a while);
 * what is left is a warm cast, stronger in B's light. The combined tint is for sky and ship lighting.
 */
export const ASTERION_TINTS: Record<string, [number, number, number]> = { asterion_a: [1.0, 0.93, 0.86], asterion_b: [1.0, 0.84, 0.72] };
export const ASTERION_TINT: [number, number, number] = [1.0, 0.91, 0.83];

/** Each star's light at a point of the Asterion system: the vector to it (m), irradiance (Sun at 1 au = 1), tint. */
export function asterionLights(pos: V3, jd: number) {
  return Object.keys(ASTERION_LUM).map((id) => {
    const s = state(id, jd).r;
    const v: V3 = [s[0] - pos[0], s[1] - pos[1], s[2] - pos[2]];
    return { id, v, irr: ASTERION_LUM[id] * (AU / Math.hypot(v[0], v[1], v[2])) ** 2, tint: ASTERION_TINTS[id] };
  });
}

/** Starlight at a point of the Asterion system (system frame, m) relative to the Sun's at 1 au. */
export function asterionIrradiance(pos: V3, jd: number) {
  let e = 0;
  for (const id in ASTERION_LUM) {
    const s = state(id, jd).r;
    e += ASTERION_LUM[id] * (AU / Math.hypot(s[0] - pos[0], s[1] - pos[1], s[2] - pos[2])) ** 2;
  }
  return e;
}

/** Sunlight at a body relative to the Sun's at 1 au (the Gargantua system: light from the accretion disk). */
export function irradianceAt(id: string, jd: number) {
  const b = BODY[id];
  if (b.system === 'gargantua') return b.insolation ?? 0.5;
  const r = state(id, jd).r;
  if (b.system === 'asterion') return asterionIrradiance(r, jd);
  return (AU / Math.hypot(r[0], r[1], r[2])) ** 2;
}

/** Apparent angular radius of the light source seen from a body (rad); 0 where it is not a star. */
export function sunAngularRadius(id: string, jd: number) {
  const b = BODY[id];
  if (b.system === 'asterion') {
    const r = state(id, jd).r, a = state('asterion_a', jd).r;
    return BODY.asterion_a.R / Math.hypot(r[0] - a[0], r[1] - a[1], r[2] - a[2]);
  }
  if (b.system !== 'sol') return 0;
  const r = state(id, jd).r;
  return BODY.sun.R / Math.hypot(r[0], r[1], r[2]);
}

/** The eye's adaptation to the light level: keeps a sunlit scene readable from Mercury to Neptune. */
export function exposureFor(irr: number, base = 0.95) {
  return base * Math.min(150, Math.pow(1 / Math.max(irr, 1e-4), 0.85));
}

/** Sky-model parameters for a body (vacuum for airless ones). */
export function atmosphereFor(b: BodyDef, jd: number, opts: { clouds?: boolean } = {}): AtmosphereParams {
  const irr = irradianceAt(b.id, jd);
  const sunR = sunAngularRadius(b.id, jd);
  const a = b.atmosphere;
  // beyond the wormhole the light comes from Gargantua's disk, which has its own renderer: no sun disc
  const disc = b.system !== 'gargantua' ? Math.max(sunR, 0.0006) : 1e-5;
  if (!a) {
    return {
      ...EARTH_ATMOSPHERE, planetRadius: b.R, atmosphereHeight: 1000, betaR: [0, 0, 0], betaM: 0, betaD: [0, 0, 0], betaDAbs: [0, 0, 0],
      HR: 8000, HM: 1200, HD: 1000, sunE: 20 * irr, ambient: [0.05, 0.05, 0.05], cloudCoverage: 0, cirrus: 0, sunRadius: disc, fogDensity: 0, fogFalloff: 0.001,
      ...(b.system === 'asterion' ? { sunDisc: [1.0, 0.42, 0.16] as [number, number, number], sunDiscGain: 0.11 } : {}),
    };
  }
  return {
    ...EARTH_ATMOSPHERE,
    planetRadius: b.R, atmosphereHeight: Math.min(a.top, 12 * a.HR),
    betaR: a.betaR, betaM: a.betaM, betaD: a.betaD ?? [0, 0, 0], betaDAbs: a.betaDAbs ?? [0, 0, 0],
    HR: a.HR, HM: a.HM, HD: a.HD ?? 2000, g: a.g, sunE: 20 * irr,
    sunTint: b.system === 'gargantua' ? [1.0, 0.93, 0.82] : b.system === 'asterion' ? ASTERION_TINT : EARTH_ATMOSPHERE.sunTint,
    // the pair's discs: vivid red-orange (their light, to the adapted eye, is only warm)
    ...(b.system === 'asterion' ? { sunDisc: [1.0, 0.42, 0.16] as [number, number, number], sunDiscGain: 0.11 } : {}),
    cloudCoverage: opts.clouds ? EARTH_ATMOSPHERE.cloudCoverage : 0, cirrus: opts.clouds ? 0.4 : 0,
    sunRadius: disc,
  };
}

/**
 * Where the light comes from, for an observer at pos (system frame): the Sun at the origin; in the Gargantua
 * system the brightest part of the accretion disk as seen from there, the inner disk on the side whose gas moves
 * toward the observer (Doppler beaming), at ~4 M from the hole. Returns the vector from pos to the source.
 */
export function toLight(pos: V3, system: SystemId | string, jd?: number): V3 {
  if (system === 'asterion') {
    // two suns: the light-weighted direction of the pair (the brighter A dominates), at the barycentre's distance
    if (jd === undefined) return [-pos[0], -pos[1], -pos[2]];
    const out: V3 = [0, 0, 0];
    for (const id in ASTERION_LUM) {
      const s = state(id, jd).r;
      const d: V3 = [s[0] - pos[0], s[1] - pos[1], s[2] - pos[2]];
      const l = Math.hypot(d[0], d[1], d[2]), w = ASTERION_LUM[id] / (l * l * l);
      out[0] += d[0] * w; out[1] += d[1] * w; out[2] += d[2] * w;
    }
    const k = Math.hypot(pos[0], pos[1], pos[2]) / Math.max(1e-30, Math.hypot(out[0], out[1], out[2]));
    return [out[0] * k, out[1] * k, out[2] * k];
  }
  if (system !== 'gargantua') return [-pos[0], -pos[1], -pos[2]];
  const phc = Math.atan2(pos[1], pos[0]);
  const psi = phc - Math.PI / 2;
  const src: V3 = [4 * R_G * Math.cos(psi), 4 * R_G * Math.sin(psi), 0];
  return [src[0] - pos[0], src[1] - pos[1], src[2] - pos[2]];
}
