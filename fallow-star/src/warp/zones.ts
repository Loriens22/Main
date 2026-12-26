import type { Surface } from '../space/surface';
import { clamp } from '../core/globals';
/** Places where a landing pod may come down. Each world has a handful with names; what the ground there is like is measured, not written down. */
export interface Zone { id: string; n: string; x: number; z: number; /** which way the windows should look, radians, 0 = north */ yaw?: number; note?: string; }
export const ZONES: Record<string, Zone[]> = {
  lyravia: [{ id: 'sift', n: 'Sift Meadow', x: 0, z: 0, note: 'A valley of pink petal-crust between walls of white trees. Bloombacks and Blubs.' }, { id: 'rib', n: 'Rib Hills', x: 1390, z: -240, yaw: 1.2, note: 'A shelf above the rust rivers. Long views, cap towers, monoliths.' }, { id: 'lantern', n: 'Lantern Hollow', x: -1010, z: 190, yaw: .4, note: 'A clearing in the deep forest. Beautiful after dark. Choristers.' }, { id: 'still', n: 'Stillwater', x: -372, z: -1392, yaw: -.5, note: 'Firm shore beside the drifting islands. Weight is less than half beyond the cairns.' }, { id: 'oil', n: 'Oilglass Shallows', x: 236, z: 872, yaw: 2.6, note: 'Warm pools the colour of a soap bubble. Slabbers.' }],
  cindervale: [{ id: 'red', n: 'Redglass Basin', x: 0, z: 0, note: 'Black glass and brine under a low sun.' }],
  verdantis: [{ id: 'mist', n: 'Mistroot Marsh', x: 0, z: 0, note: 'Warm fog, still water, tall fronds.' }],
  nivalith: [{ id: 'mirror', n: 'Mirror Glacier', x: 0, z: 0, note: 'Old ice as clear as a window.' }],
};
export const zonesOf = (id: string): Zone[] => ZONES[id] || [{ id: 'pad', n: 'Landing site', x: 0, z: 0 }];
export interface Survey { /** steepest tilt under the wheels, degrees */ slope: number; /** biggest bump, metres */ rough: number; water: number; /** 0 safe, 1 hopeless */ score: number; ok: boolean; why: string; }
/** what the radar finds under the four wheels and six metres round them */
export function survey(s: Surface | null, x: number, z: number): Survey {
  if (!s || !s.terrain) return { slope: 0, rough: 0, water: 0, score: 0, ok: false, why: 'no radar picture yet' }; const h = s.height; const P: [number, number, number][] = []; for (let a = 0; a < 12; a++) for (const r of [2.2, 3.6, 6]) { const px = x + Math.cos(a * .5236) * r, pz = z + Math.sin(a * .5236) * r; P.push([px, h(px, pz), pz]); } P.push([x, h(x, z), z]);
  /* a flat plate laid over the points */ let sx = 0, sz = 0, sy = 0, xx = 0, zz = 0, xy = 0, zy = 0, xz = 0; const n = P.length; for (const p of P) { const a = p[0] - x, b = p[2] - z; sx += a; sz += b; sy += p[1]; xx += a * a; zz += b * b; xz += a * b; xy += a * p[1]; zy += b * p[1]; } const D = xx * zz - xz * xz || 1, m = sy / n, gx = (xy * zz - zy * xz) / D, gz = (zy * xx - xy * xz) / D; void sx; void sz; let rough = 0, low = 1e9; for (const p of P) { rough = Math.max(rough, Math.abs(p[1] - (m + gx * (p[0] - x) + gz * (p[2] - z)))); low = Math.min(low, p[1]); }
  const slope = Math.atan(Math.hypot(gx, gz)) * 57.3, sea = s.w.sea ? s.w.sea.y - s.base : -1e9, water = Math.max(0, sea - low), near = hazard(s, x, z); const score = clamp(Math.max(slope / 11, rough / .9, water / .35, near.k)); const why = water > .3 ? 'under water' : slope > 9 ? 'too steep' : rough > .8 ? 'too rough' : near.k > .8 ? near.n : ''; return { slope, rough, water, score, ok: score < .8, why };
}
/** things a world warns of beyond the shape of its ground: spires, vents, thin ice, protected plants, herds */
function hazard(s: Surface, x: number, z: number): { k: number; n: string } { const f = (s.w as any).danger as ((x: number, z: number) => [number, string]) | undefined; if (!f) return { k: 0, n: '' }; const [k, n] = f(x, z); return { k, n }; }
/** the wanted place if it is any good, else the nearest that is */
export function safe(s: Surface | null, x: number, z: number): { x: number; z: number; s: Survey; moved: number } {
  let b = survey(s, x, z); if (b.ok || !s?.terrain) return { x, z, s: b, moved: 0 }; let bx = x, bz = z, bd = 0; for (let r = 14; r < 900; r *= 1.22) for (let a = 0; a < 14; a++) { const t = a * .4488 + r, px = x + Math.cos(t) * r, pz = z + Math.sin(t) * r, q = survey(s, px, pz); if (q.ok && q.score < .55) return { x: px, z: pz, s: q, moved: r }; if (q.score < b.score) { b = q; bx = px; bz = pz; bd = r; } } return { x: bx, z: bz, s: b, moved: bd };
}
