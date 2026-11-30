/**
 * The saved-game format and its migrations (pure data: no game objects, so it can be tested on its own).
 *
 * Version history
 *   1  the Part 1 layout: zone, player, story, mission, codex, orbit (Endurance, Ranger), earth. Kept readable so a
 *      file written by a Part 1 build (or by hand from one) still loads.
 *   2  the warp expansion: an anchor (where the commander is, by zone: earth, surface, platform, endurance; on a surface
 *      the world, the landing site and the pod), the warp ship and the four pods inside orbit, the field survey log,
 *      the living worlds' memory (life), the codex's photographs.
 */
export const SAVE_VERSION = 2;

export type AnchorZone = 'earth' | 'surface' | 'platform' | 'endurance';
export interface SavedPlayer { pos: number[]; yaw: number; pitch: number; up: number[]; suited: boolean; crouching?: boolean }
export interface SaveAnchor { zone: AnchorZone; player: SavedPlayer; body?: string; site?: string | null; pod?: number | null }
export interface SaveData {
  version: number;
  meta: { slot: string; version: number; time: number; build: string; kind: 'manual' | 'auto'; where: string; zone: string; met: number; thumb?: string };
  anchor: SaveAnchor;
  story: Record<string, unknown>;
  mission: any;
  codex: Record<string, any>;
  survey: Record<string, any>;
  life: Record<string, any>;
  orbit: any | null;
  earth: any | null;
  /** the save's own record of the four pods (also inside orbit; this one wins) */
  pods: any | null;
}

const ZONES: AnchorZone[] = ['earth', 'surface', 'platform', 'endurance'];

/** a fresh player record (the farmhouse porch) when a file lacks one */
const DEFAULT_PLAYER: SavedPlayer = { pos: [0, 2, 0], yaw: 0, pitch: 0, up: [0, 1, 0], suited: false };

/** bring any known version up to the current one; throws on a file that is not a save */
export function migrate(raw: any): SaveData {
  if (!raw || typeof raw !== 'object') throw new Error('not a saved game');
  let d = JSON.parse(JSON.stringify(raw));
  let v = Number(d.version ?? d.meta?.version ?? 1);
  if (!Number.isFinite(v) || v < 1) throw new Error('not a saved game');
  if (v > SAVE_VERSION) throw new Error(`this save was written by a newer build (version ${v})`);
  if (v === 1) { d = fromV1(d); v = 2; }
  d.version = SAVE_VERSION;
  d.meta = { ...d.meta, version: SAVE_VERSION };
  return validate(d);
}

/** Part 1 layout -> 2: the zone and player become the anchor; the warp expansion's stores start empty */
function fromV1(d: any): any {
  const zone: AnchorZone = ZONES.includes(d.zone) ? d.zone : d.zone === 'orbit' ? 'endurance' : 'earth';
  const orbit = d.orbit ?? null;
  return {
    version: 2,
    meta: { slot: d.meta?.slot ?? d.slot ?? 'slot1', version: 2, time: d.meta?.time ?? d.time ?? 0, build: d.meta?.build ?? 'part1', kind: d.meta?.kind ?? 'manual', where: d.meta?.where ?? '', zone, met: orbit?.met ?? 0 },
    anchor: { zone, player: d.player ?? DEFAULT_PLAYER, body: d.body ?? orbit?.body, site: null, pod: null },
    story: d.story ?? {},
    mission: d.mission ?? null,
    codex: d.codex ?? {},
    survey: {},
    life: {},
    // the warp ship is in her cradle at the platform and the four pods in their bays (pods.deserialize fills them)
    orbit: orbit ? { ...orbit, halcyon: orbit.halcyon ?? null, pods: orbit.pods ?? null, dock: orbit.dock ?? (orbit.docked ? { host: 'endurance', port: 'axial_fwd' } : null) } : null,
    earth: d.earth ?? null,
    pods: null,
  };
}

/** fill what a file may lack and check what it must have */
export function validate(d: any): SaveData {
  if (!d.anchor || !ZONES.includes(d.anchor.zone)) throw new Error('saved game has no valid location');
  const p = d.anchor.player ?? DEFAULT_PLAYER;
  if (!Array.isArray(p.pos) || p.pos.length !== 3 || !p.pos.every((x: unknown) => typeof x === 'number' && Number.isFinite(x))) throw new Error('saved game has an invalid position');
  d.anchor.player = { ...DEFAULT_PLAYER, ...p };
  if (d.anchor.zone === 'surface' && !d.anchor.body) throw new Error('saved game on a surface without its world');
  if (d.anchor.zone !== 'earth' && !d.orbit) throw new Error('saved game in space without the orbital state');
  d.story ??= {}; d.codex ??= {}; d.survey ??= {}; d.life ??= {};
  d.mission ??= null; d.orbit ??= null; d.earth ??= null; d.pods ??= d.orbit?.pods ?? null;
  return d as SaveData;
}

/** the slots a player sees (the autosave first) */
export const SLOTS: { id: string; label: string }[] = [
  { id: 'auto', label: 'Autosave' }, { id: 'slot1', label: 'Slot 1' }, { id: 'slot2', label: 'Slot 2' }, { id: 'slot3', label: 'Slot 3' },
];
