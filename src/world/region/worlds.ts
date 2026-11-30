import type * as THREE from 'three';
import type { AtmosphereParams } from '../../render/Sky';
import type { RegionMap } from './Region';
import type { FloraConfig } from './RegionFlora';
import type { EnvConfig, RegionEnv } from './RegionEnv';
import type { SurveyConfig } from './Survey';
import type { Soundscape } from '../../audio/Audio';

/** an explorable world built on the region framework: its map, rock and plants, air, sky and ground look */
export interface RegionWorld {
  map: RegionMap;
  flora: FloraConfig;
  env: EnvConfig;
  /** the GLB of its plants and set pieces */
  model: string;
  /** sky parameters over the world's atmosphere */
  sky: Partial<AtmosphereParams>;
  /** the terrain layers: 4 splat sets and the rock (by slope), tiles, the ground colour seen from far */
  look: { sets: string[]; tiles: number[]; rockSlope: [number, number]; ground: [number, number, number]; tints?: [number, number, number][]; rock2?: [number, number, number] };
  /** environment light (sky reflections and fill) relative to the sky model's (dark wet ground under a glaring haze) */
  envK?: number;
  /** the direct starlight relative to the sky model's (dense fog scattering most of it) */
  sunK?: number;
  /** the eye's adaptation relative to the light level (below 1: a darker, moodier scene) */
  exposureK?: number;
  /** how tightly the fog's glow gathers round the star (lower: broader) */
  fogSun?: number;
  /** what the pod computer's landing-zone preview says of each site's surroundings (the hazards it keeps clear of) */
  padNotes?: Record<string, string>;
  /** the field survey (scans, samples, objectives, instruments, beacons) */
  survey?: SurveyConfig;
  /** the world's sound on foot (over the zone's own: wind, grit, water, rustle) */
  sound?(o: Soundscape, env: RegionEnv): void;
  /** each frame (beacons, glows, aurora) */
  tick?(env: RegionEnv, ctx: { t: number; sunA: THREE.Vector3; sunB: THREE.Vector3 | null }): void;
}

/** the worlds, by body id (filled by each world's module: see world/region/index.ts) */
export const REGION_WORLDS: Record<string, RegionWorld> = {};
