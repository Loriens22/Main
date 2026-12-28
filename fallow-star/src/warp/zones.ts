import type { Surface } from '../space/surface';
import { clamp } from '../core/globals';
/** Places where a landing pod may come down. Each world has a handful with names; what the ground there is like is measured, not written down. */
export interface Zone { id: string; n: string; x: number; z: number; /** which way the windows should look, radians, 0 = north */ yaw?: number; note?: string; }
export const ZONES: Record<string, Zone[]> = {
  serenara: [
    { id: 'halcyon', n: 'Halcyon Platform', x: 0, z: 0, yaw: Math.PI, note: 'A deck fifteen metres above the sea, with a laboratory, a glass room under the water and a craft at the dock. The dark door stands in the north.' },
    { id: 'haven', n: 'Quiet Haven', x: 0, z: 16384, yaw: Math.PI, note: 'The other side of the world and of the door: a round deck on a cloud. Early light, soft air, hares.' },
  ],
  vespera: [
    { id: 'basin', n: 'Red Ash Basin', x: 0, z: 0, yaw: -.7, note: 'Recommended. A bare outcrop above the ash, away from vents and burrows. Shelter One is fifty metres off, and the way to the Stair begins here.' },
    { id: 'field', n: 'Behind the Hollow Field', x: 700, z: -96, yaw: Math.PI / 2, note: 'Pale pillars as high as a house between you and the Obsidian Throat. Some of them have feet.' },
    { id: 'north', n: 'North of the Drum', x: 96, z: -742, yaw: Math.PI, note: 'Level rock. A short walk to the north mouth, where the ground breathes.' },
    { id: 'rows', n: 'Before the Cinder Rows', x: -742, z: -286, yaw: -1.4, note: 'Lines of cones that smoke. Hot, loud and wide open.' },
    { id: 'south', n: 'South Shelf', x: -398, z: 652, yaw: .4, note: 'The quietest of the five, and the longest walk.' },
  ],
  lyravia: [{ id: 'sift', n: 'Sift Meadow', x: 0, z: 0, note: 'A valley of pink petal-crust between walls of white trees. Bloombacks and Blubs.' }, { id: 'rib', n: 'Rib Hills', x: 1390, z: -240, yaw: 1.2, note: 'A shelf above the rust rivers. Long views, cap towers, monoliths.' }, { id: 'lantern', n: 'Lantern Hollow', x: -1010, z: 190, yaw: .4, note: 'A clearing in the deep forest. Beautiful after dark. Choristers.' }, { id: 'still', n: 'Stillwater', x: -372, z: -1392, yaw: -.5, note: 'Firm shore beside the drifting islands. Weight is less than half beyond the cairns.' }, { id: 'oil', n: 'Oilglass Shallows', x: 236, z: 872, yaw: 2.6, note: 'Warm pools the colour of a soap bubble. Slabbers.' }],
  cindervale: [{ id: 'red', n: 'Redglass Basin', x: 0, z: 0, yaw: Math.PI / 2, note: 'Black glass and brine under two low suns. Stakes lead from here to the station.' }, { id: 'faint', n: 'Faint Horizon', x: -655, z: 372, yaw: 1.3, note: 'A shelf of basalt beside the survey station, at the edge of the Needle Sea.' }, { id: 'scarp', n: 'Twinflare Heights', x: 1392, z: -262, yaw: Math.PI / 2, note: 'On top of the escarpment, 160 metres up. The whole basin lies in front of you.' }, { id: 'rift', n: 'Rift of Mirrors', x: -196, z: 1004, yaw: Math.PI + .1, note: 'On the rim. A slide of old rubble leads down to the white lakes.' }, { id: 'ring', n: 'Ring Flats', x: -716, z: -1126, yaw: .9, note: 'Round ponds in walls of salt. Firm ground between them.' }],
  verdantis: [
    { id: 'mist', n: 'Mistroot Marsh', x: 0, z: 0, yaw: -1.69, note: 'Black water, root mats, warm fog. Trees with split horns stand in it.' },
    { id: 'cathedral', n: 'Spirefern Cathedral', x: -150, z: -1150, yaw: 0, note: 'Towers of thorn and frond in two rows, sixty metres high. Firm ground.' },
    { id: 'glen', n: 'Lumen Glen', x: -1050, z: 620, yaw: 1.62, note: 'A sheltered valley. Spores and bells glow along a slow stream.' },
    { id: 'fen', n: 'Glassleaf Fen', x: 950, z: 780, yaw: -2.0, note: 'Trees with leaves like window panes, over open water. It always drips.' },
    { id: 'lookout', n: 'Crescent Lookout', x: -1322, z: -420, yaw: -1.55, note: 'The crest of the ridge. Both moons, and the whole marsh below.' },
  ],
  nivalith: [
    { id: 'mirror', n: 'Mirror Glacier', x: 0, z: 0, yaw: -2.66, note: 'Old ice as clear as a window, and as flat. The Keel stands south of the pod.' },
    { id: 'scar', n: 'Amethyst Scar', x: 1168, z: -260, yaw: .12, note: 'The floor of the canyon, 118 metres down. Crystals on both walls.' },
    { id: 'shelf', n: 'Aurora Shelf', x: 150, z: -1080, yaw: .2, note: 'A plateau of ice, open to the north. Come after dark.' },
    { id: 'dunes', n: 'Shiver Dunes', x: -1130, z: 470, yaw: 1.2, note: 'A frozen salt pan between blades of white sand.' },
    { id: 'halo', n: 'Thermal Halo', x: 452, z: 1016, yaw: -2.38, note: 'Warm stone, steam, and frost in rings.' },
  ],
};
export const zonesOf = (id: string): Zone[] => ZONES[id] || [{ id: 'pad', n: 'Landing site', x: 0, z: 0 }];
export interface Survey { /** steepest tilt under the wheels, degrees */ slope: number; /** biggest bump, metres */ rough: number; water: number; /** 0 safe, 1 hopeless */ score: number; ok: boolean; why: string; }
/** what the radar finds under the four wheels and six metres round them */
export function survey(s: Surface | null, x: number, z: number): Survey {
  if (!s || !s.terrain) return { slope: 0, rough: 0, water: 0, score: 0, ok: false, why: 'no radar picture yet' }; const h = s.top; const P: [number, number, number][] = []; for (let a = 0; a < 12; a++) for (const r of [2.2, 3.6, 6]) { const px = x + Math.cos(a * .5236) * r, pz = z + Math.sin(a * .5236) * r; P.push([px, h(px, pz), pz]); } P.push([x, h(x, z), z]);
  /* a flat plate laid over the points */ let sx = 0, sz = 0, sy = 0, xx = 0, zz = 0, xy = 0, zy = 0, xz = 0; const n = P.length; for (const p of P) { const a = p[0] - x, b = p[2] - z; sx += a; sz += b; sy += p[1]; xx += a * a; zz += b * b; xz += a * b; xy += a * p[1]; zy += b * p[1]; } const D = xx * zz - xz * xz || 1, m = sy / n, gx = (xy * zz - zy * xz) / D, gz = (zy * xx - xy * xz) / D; void sx; void sz; let rough = 0, low = 1e9; for (const p of P) { rough = Math.max(rough, Math.abs(p[1] - (m + gx * (p[0] - x) + gz * (p[2] - z)))); low = Math.min(low, p[1]); }
  const slope = Math.atan(Math.hypot(gx, gz)) * 57.3, sea = s.level, water = Math.max(0, sea - low), near = hazard(s, x, z); const score = clamp(Math.max(slope / 11, rough / .9, water / .35, near.k)); const why = water > .3 ? 'under water' : slope > 9 ? 'too steep' : rough > .8 ? 'too rough' : near.k > .8 ? near.n : ''; return { slope, rough, water, score, ok: score < .8, why };
}
/** things a world warns of beyond the shape of its ground: spires, vents, thin ice, protected plants, herds */
function hazard(s: Surface, x: number, z: number): { k: number; n: string } { const f = (s.w as any).danger as ((x: number, z: number) => [number, string]) | undefined; if (!f) return { k: 0, n: '' }; const [k, n] = f(x, z); return { k, n }; }
/** the wanted place if it is any good, else the nearest that is */
export function safe(s: Surface | null, x: number, z: number): { x: number; z: number; s: Survey; moved: number } {
  let b = survey(s, x, z); if (b.ok || !s?.terrain) return { x, z, s: b, moved: 0 }; let bx = x, bz = z, bd = 0; for (let r = 14; r < 900; r *= 1.22) for (let a = 0; a < 14; a++) { const t = a * .4488 + r, px = x + Math.cos(t) * r, pz = z + Math.sin(t) * r, q = survey(s, px, pz); if (q.ok && q.score < .55) return { x: px, z: pz, s: q, moved: r }; if (q.score < b.score) { b = q; bx = px; bz = pz; bd = r; } } return { x: bx, z: bz, s: b, moved: bd };
}
