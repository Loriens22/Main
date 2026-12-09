import type { PhysicsWorld } from '../../physics/Physics';
import { LY_ISLES, LY_LAKE, LY_TOWERS, lyFlora } from './LyraviaMap';
import { RegionFlora, type FloraConfig, type FloraKind, type PartSource } from '../region/RegionFlora';

/*
 * Lyravia's plants round the viewer (Part 2 directive, section 13: "non-repeating procedural populations", LODs),
 * as a configuration of the shared region flora (world/region/RegionFlora.ts): the kinds, their densities from the
 * region map, and the set pieces (the floating islands over the basin, the red towers beyond the crimson canopy).
 */

const KINDS: FloraKind[] = [
  { name: 'grass', density: 'grass', spacing: 1.15, near: ['grass_a', 'grass_b', 'grass_c'], far: ['grass_far'], r0: 26, r1: 70, scale: [0.8, 1.35], sink: 0.03, sway: 1, shadow: false },
  { name: 'bluebud', density: 'bluebud', spacing: 3.2, near: ['bluebud'], far: [], r0: 45, r1: 45, scale: [0.8, 1.6], sway: 0, shadow: false },
  { name: 'fern', density: 'neon', spacing: 3.4, near: ['fern', 'blueflower'], far: [], r0: 55, r1: 55, scale: [0.8, 1.5], sway: 0.6, k: 0.8 },
  { name: 'broadleaf', density: 'neon', spacing: 4.6, near: ['broadleaf', 'umbrella'], far: [], r0: 60, r1: 60, scale: [0.8, 1.5], sway: 0.5, k: 0.7 },
  { name: 'crystal', density: 'mineral', spacing: 11, near: ['crystal_a', 'crystal_b'], far: [], r0: 160, r1: 160, scale: [0.7, 2.2], sink: 0.1 },
  { name: 'cyan', density: 'canopy', spacing: 15, near: ['cyan_a', 'cyan_b'], far: ['cyan_far'], r0: 160, r1: 700, scale: [0.8, 1.3], sink: 0.2, trunk: [0.4, 6], detail: { ids: ['cyan_a_hd', 'cyan_b_hd'], r: 40, replace: true }, imp: { r: 80 } },
  { name: 'wtree', density: 'whiteTree', spacing: 12.5, near: ['wtree_a', 'wtree_b'], far: ['wtree_far'], r0: 170, r1: 1100, scale: [0.85, 1.25], sink: 0.3, trunk: [1.0, 14], detail: { ids: ['wtree_a_hd', 'wtree_b_hd'], r: 50, replace: true }, imp: { r: 90 } },
  // ground cover round the feet (asterion_cover): the feather-grass mat and rose pebbles, turned to the slope
  { name: 'turf', density: 'turf', spacing: 1.25, near: ['lyc_turf_a', 'lyc_turf_b'], far: [], shadow: false, conform: true, fade: true, r0: 22, r1: 22, scale: [0.85, 1.2], sway: 0.7, seed: 401 },
  { name: 'pebbles', density: 'pebbles', spacing: 2.6, near: ['lyc_stones'], far: [], shadow: false, conform: true, fade: true, r0: 24, r1: 24, scale: [0.7, 1.3], seed: 402 },
  { name: 'stalk', density: 'stalk', spacing: 24, near: ['stalk_a', 'stalk_b', 'stalk_c'], far: ['stalk_far'], r0: 260, r1: 1600, scale: [0.75, 1.3], sink: 0.4, trunk: [1.5, 30], imp: { r: 140 } },
];

export const LY_FLORA: FloraConfig = {
  name: 'lyravia',
  kinds: KINDS,
  density: (mx, mz) => lyFlora(mx, mz),
  pieces(place, height, oy, ox, oz) {
    for (const s of LY_ISLES) {
      place(['isle_a', 'isle_b', 'isle_c'][s.seed % 3], s.x, LY_LAKE.level - oy + s.y, s.z, s.r, s.seed * 1.7);
      // a pale tree or a stalk on the bigger isles
      if (s.r > 9) place(s.seed % 2 ? 'wtree_far' : 'stalk_far', s.x, LY_LAKE.level - oy + s.y + 0.05 * s.r, s.z, s.r / 22, s.seed);
    }
    for (const t of LY_TOWERS) place(t.seed % 2 ? 'tower_a' : 'tower_b', t.x, height(t.x - ox, t.z - oz) - 2, t.z, t.h / 60, t.seed * 2.1);
  },
};

export class LyraviaFlora extends RegionFlora {
  constructor(model: PartSource, height: (x: number, z: number) => number, ox: number, oz: number, oy: number, phys: PhysicsWorld, vegetation: number) {
    super(LY_FLORA, model, height, ox, oz, oy, phys, vegetation);
  }
}
