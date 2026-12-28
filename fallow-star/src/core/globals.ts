import * as THREE from 'three';
export const V3 = THREE.Vector3, Q4 = THREE.Quaternion, M4 = THREE.Matrix4;
export type Vec3 = THREE.Vector3;
export const clamp = (x: number, a = 0, b = 1) => x < a ? a : x > b ? b : x;
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const smooth = (a: number, b: number, x: number) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const damp = (a: number, b: number, k: number, dt: number) => lerp(a, b, 1 - Math.exp(-k * dt));
export const rnd = (seed: number) => { let s = seed >>> 0 || 1; return () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
/** uniforms shared by every material */
export const G = {
  uTime: { value: 0 }, uPx: { value: 2 / 720 }, uWind: { value: new THREE.Vector4(1, 0, 0.3, 1) }, // dir.xz, strength, gust
  /** how the haze takes the sun: how narrow its glow is, how much of it, and from how far off it begins to gather */ uFogK: { value: new THREE.Vector3(6, .75, 0) },
  uFogCol: { value: new THREE.Color(0.6, 0.62, 0.6) }, uFogSun: { value: new THREE.Color(1, 0.8, 0.55) }, uFog: { value: new THREE.Vector4(0.0002, 0.002, 0, 0) }, // density, height falloff, base height, max
  uSunDir: { value: new THREE.Vector3(0.3, 0.8, 0.4).normalize() }, uSunCol: { value: new THREE.Color(1, 1, 1) },
  uIn: { value: 0 }, uDay: { value: new THREE.Color(1, 1, 1) }, uDust: { value: 0 }, uMist: { value: 0 }, uWet: { value: 0 }, uCurve: { value: 0 }, uArk: { value: new THREE.Vector4() }, uArkH: { value: new THREE.Vector4() }, uArkS: { value: new THREE.Color(0, 0, 0) }, /** AURELIA: her axle (w: the lamp that casts shadows is the city's own sun), outwards at the eye, towards the city's sun there, towards the star, light of the city's sky (w: how far the reflections already show it), strength of her sun */ uArkX: { value: new THREE.Vector4(0, 1, 0, 0) }, uArkO: { value: new THREE.Vector3(1, 0, 0) }, uArkD: { value: new THREE.Vector3(0, 1, 0) }, uArkE: { value: new THREE.Vector3(0, 1, 0) }, uArkA: { value: new THREE.Vector4() }, uArkL: { value: new THREE.Color(1, 1, 1) }, /** light of windows and shops down in the streets */ uArkN: { value: 0 }, /** rooms with their lamps on (see arkRoom) */ uArkB: { value: [new THREE.Vector4(1, 0, 0, 1), new THREE.Vector4(1, 0, 0, 1)] }, uArkC: { value: [new THREE.Vector4(), new THREE.Vector4()] }, uArkU: { value: [new THREE.Vector4(0, 1, 0, 0), new THREE.Vector4(0, 1, 0, 0)] }, uArkF: { value: [new THREE.Vector3(1, 0, 0), new THREE.Vector3(1, 0, 0)] }, /** across the leaning band of the city, see band.ts */ uArkM: { value: new THREE.Vector3(0, 1, 0) }, uOrg: { value: new THREE.Vector3() }, /** a hollow under open country, lit by fires: see CAV_PARS. Map of its light (sky, fire, height of the roof), where the map lies (corner, one over its size), colour of the fire (w: 0 there is none), how deep one is in it and how thick its haze, colour of the haze, the box it fills, the nearest flames (w strength) and their colour */ uCavT: { value: null as THREE.Texture | null }, uCavB: { value: new THREE.Vector4(0, 0, 1, 1) }, uCavF: { value: new THREE.Vector4() }, uCavI: { value: new THREE.Vector4() }, uCavH: { value: new THREE.Color(0, 0, 0) }, uCavX: { value: new THREE.Vector4() }, uCavL: { value: Array.from({ length: 6 }, () => new THREE.Vector4(0, 0, 0, 0)) }, uCavK: { value: new THREE.Color(0, 0, 0) }, uHarv: { value: null as THREE.Texture | null }, uHarvBox: { value: new THREE.Vector4(0, 0, 1, 1) },
};
export type Quality = 'performance' | 'medium' | 'high' | 'ultra' | 'cinematic';
export interface GfxProfile { scale: number; msaa: number; shadow: number; shadowRange: number; ao: number; bloom: boolean; volumetric: number; clouds: number; veg: number; view: number; texLo: boolean; water: number; terrain: number; reflect: number; }
export const PROFILES: Record<Quality, GfxProfile> = {
  performance: { scale: 0.8, msaa: 0, shadow: 1024, shadowRange: 38, ao: 0, bloom: true, volumetric: 0, clouds: 16, veg: 0.25, view: 0.45, texLo: true, water: 0, terrain: 24, reflect: 64 },
  medium: { scale: 0.85, msaa: 2, shadow: 1536, shadowRange: 48, ao: 6, bloom: true, volumetric: 0, clouds: 24, veg: 0.5, view: 0.7, texLo: true, water: 1, terrain: 32, reflect: 128 },
  high: { scale: 1, msaa: 4, shadow: 2048, shadowRange: 60, ao: 10, bloom: true, volumetric: 1, clouds: 32, veg: 0.8, view: 0.9, texLo: false, water: 1, terrain: 40, reflect: 128 },
  ultra: { scale: 1, msaa: 4, shadow: 4096, shadowRange: 75, ao: 14, bloom: true, volumetric: 1, clouds: 44, veg: 1, view: 1.1, texLo: false, water: 2, terrain: 48, reflect: 256 },
  cinematic: { scale: 1.25, msaa: 4, shadow: 4096, shadowRange: 90, ao: 20, bloom: true, volumetric: 1, clouds: 64, veg: 1.35, view: 1.4, texLo: false, water: 2, terrain: 56, reflect: 256 },
};
export const isTouch = () => typeof window !== 'undefined' && (matchMedia('(pointer:coarse)').matches || 'ontouchstart' in window);
export const settings = {
  quality: (isTouch() ? 'performance' : 'high') as Quality, scale: 1, texture: 'auto', shadow: 'auto', ao: true, volumetric: true, clouds: 'auto', water: 'auto', view: 1, aa: true, motionBlur: false, grain: 0.35, fpsCap: 0, reflections: true, fov: 68, cinematicFx: true, adaptive: true,
  sens: 1, padSens: 1, invertY: false, touchScale: 1, bob: 0.6, shake: 1, hints: true, subtitles: true, /** shorter holds, no surprises while docking */ quickDock: false, /** Creative: the port of Aurelia works three times as fast */ quickPort: false, /** hour kept in Aurelia, null: the city's own day */ arkHour: null as number | null, /** Vespera: 0 gentle, 1 as it is, 2 without mercy */ threat: 1, /** fewer sudden things */ mild: false,
  master: 0.8, music: 0.6, sfx: 0.9, dialogue: 0.9, ambience: 0.8, engines: 0.9, creatures: 0.9, alarms: 0.9, robots: 0.9, transit: 0.9, uiVol: 0.8, /** bright flashes and camera travel, for people who bear neither */ flash: true, sway: true, /** Lyravia in blocks, after the reference sheets */ blocks: false, /** nothing at all is heard outside a hull */ hush: false, /** the whole screen, if it was wanted last time; and lying down with it */ wide: false, lie: true, keys: {} as Record<string, string>,
};
export function loadSettings() { try { Object.assign(settings, JSON.parse(localStorage.getItem('fallow.settings') || '{}')); } catch { } }
export function saveSettings() { try { localStorage.setItem('fallow.settings', JSON.stringify(settings)); } catch { } }
export const profile = (): GfxProfile => PROFILES[settings.quality];
type Fn = (...a: any[]) => void; const L: Record<string, Fn[]> = {};
export const bus = { on(k: string, f: Fn) { (L[k] ||= []).push(f); return () => { L[k] = L[k].filter(g => g !== f); }; }, emit(k: string, ...a: any[]) { (L[k] || []).forEach(f => f(...a)); } };
