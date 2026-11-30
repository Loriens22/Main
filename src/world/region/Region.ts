import type { TerrainSource } from '../terrain/sources';

/**
 * An explorable region of a world (Part 2 directive, sections 22-24): one coherent piece of country, in map
 * coordinates (metres; x east, z south, y up), holding the world's named landmarks within walking distance of its
 * certified landing zones. The terrain worker, the plant scatter, the water, the scan targets and the pod
 * computer's landing-zone preview all read the same pure functions.
 */
export interface RegionMap {
  /** the world (body id) */
  id: string;
  /** the landing clearings (levelled pads) */
  pads: Record<string, [number, number]>;
  /** the ground (m), pads levelled */
  height(x: number, z: number): number;
  /** the four ground layers (rock is added by slope) */
  splat(x: number, z: number, out: Float32Array | number[]): void;
  /** the liquid surface at a point (its level), or null */
  water(x: number, z: number): number | null;
  /** the liquid surfaces to draw: flat discs at their levels, by kind (brine, redglass, marsh...) */
  waters: RegionWater[];
  /** plant and rock densities 0..1 by kind (the scatter thins them by distance) */
  flora(x: number, z: number): Record<string, number>;
  /** named places: the landmarks of the directive and the landing zones (for the location label and the scans) */
  places: RegionPlace[];
  /** the terrain's aux channel 0..1 (the second rock tint where the world's look uses one) */
  aux?(x: number, z: number): number;
}

export interface RegionWater { x: number; z: number; r: number; level: number; kind: string }
export interface RegionPlace { id: string; name: string; x: number; z: number; r: number; note?: string; inside?: (x: number, z: number) => boolean }

const PAD = 45, PAD_BLEND = 90;

/** level the ground of the clearings (the pad radius flat, blended out over PAD_BLEND) */
export function levelPads(pads: Record<string, [number, number]>, raw: (x: number, z: number) => number) {
  const padH: Record<string, number> = {};
  return (x: number, z: number) => {
    let h = raw(x, z);
    for (const id in pads) {
      const [px, pz] = pads[id];
      const d = Math.hypot(x - px, z - pz);
      if (d > PAD + PAD_BLEND) continue;
      const h0 = padH[id] ?? (padH[id] = raw(px, pz));
      const t = Math.min(1, Math.max(0, (d - PAD) / PAD_BLEND));
      h = h0 + (h - h0) * (t * t * (3 - 2 * t));
    }
    return h;
  };
}

/** the ground model of a landing zone: the region framed on its pad (origin at the pad, ground at 0) */
export function regionSource(map: RegionMap, site: string): TerrainSource {
  const [px, pz] = map.pads[site] ?? Object.values(map.pads)[0];
  const h0 = map.height(px, pz);
  return {
    height: (x, z) => map.height(x + px, z + pz) - h0,
    splat: (x, z, out) => map.splat(x + px, z + pz, out),
    aux: map.aux ? (x, z) => map.aux!(x + px, z + pz) : () => 0,
  };
}

/** what a landing zone looks like from the ground model (the pod computer's hazard preview) */
export function regionZoneFigures(map: RegionMap, site: string) {
  const [px, pz] = map.pads[site] ?? [0, 0];
  let slope = 0, relief = 0;
  const h0 = map.height(px, pz);
  for (let r = 10; r <= 60; r += 10) for (let a = 0; a < 12; a++) {
    const c = Math.cos((a * Math.PI) / 6), s = Math.sin((a * Math.PI) / 6);
    const x = px + r * c, z = pz + r * s;
    slope = Math.max(slope, Math.atan(Math.abs(map.height(x + 6 * c, z + 6 * s) - map.height(x, z)) / 6));
  }
  for (let r = 80; r <= 400; r += 40) for (let a = 0; a < 12; a++) relief = Math.max(relief, Math.abs(map.height(px + r * Math.cos((a * Math.PI) / 6), pz + r * Math.sin((a * Math.PI) / 6)) - h0));
  return { slope: (slope * 180) / Math.PI, relief };
}

/** the named place a map point lies in (the nearest whose radius covers it), or null */
export function placeAt(map: RegionMap, x: number, z: number): RegionPlace | null {
  let best: RegionPlace | null = null, bd = 1e9;
  for (const p of map.places) {
    const d = Math.hypot(x - p.x, z - p.z) / p.r;
    if (p.inside ? p.inside(x, z) && bd > 0.5 : d < 1 && d < bd) { bd = p.inside ? 0.5 : d; best = p; }
  }
  return best;
}
