import * as THREE from 'three';
import type { Game } from '../core/Game';
import { bus } from '../core/events';
import { story } from '../core/Story';
import { saveStore } from '../core/SaveStore';
import { migrate, SAVE_VERSION, type SaveAnchor, type SaveData } from '../core/SaveSchema';
import { mission } from '../mission/Mission';
import { seatRangerCrew } from '../mission/crew';
import { codex } from '../life/Codex';
import { deserializeLife, serializeLife } from '../life/worlds/lifeStore';
import { surveyLog } from './region/Survey';
import { pods } from '../space/Pods';
import { BODY } from '../space/Bodies';
import { PLANET } from '../space/Asterion';
import { hasTerrainSource } from './terrain/sources';
import { ui } from '../ui/store';
import type { Flight } from '../vehicles/Flight';

/*
 * Saved games (Part 2 directive, sections 30 and 36: "pod states, player location, planet region, parent-ship orbit and
 * NPC crew presence survive save/load"; "compatibility-preserving save migration").
 *
 * A save is made where the game is at rest: on foot on the Earth (the farm, the road, NASA), on a world's surface, aboard
 * the Meridian platform or the warp ship (in her cradle or holding orbit at another world), aboard the Endurance. It keeps
 * where the commander stands, the mission clock and the ships' orbits, the warp ship's flight state, the four pods (which
 * are in their bays, which is landed where), the Ranger at its port, the story and mission log, the field codex with its
 * photographs, the survey log and what each living world remembers. During a flight, a launch, a warp transit or a pod
 * sortie the game says why it cannot save yet; the autosave waits for the next quiet moment.
 *
 * Loading restarts the page and rebuilds the saved moment from a clean start (the same way the game is entered), rather
 * than unwinding whatever is going on: the saved ships, pods and crew are placed, then the commander.
 */

const PENDING = 'ibe-load';
const AUTOSAVE_EVERY = 120;

const z = (g: Game, id: string) => g.zones.get(id) as any;

/** why the game cannot be saved right now, or null when it can */
export function saveBlocker(g: Game): string | null {
  if (g.state !== 'playing' && g.state !== 'paused') return 'Start or continue a game first.';
  const zone = g.zone as any;
  if (!zone || !['earth', 'surface', 'platform', 'endurance'].includes(zone.id)) return 'Saving resumes once you are on foot: landed, docked or aboard a ship.';
  const fl = g.services.flight as Flight | undefined;
  if (fl?.craft) return 'Unbuckle first: saving works on foot.';
  if (g.player.mode === 'seated') return 'Stand up first: saving works on foot.';
  if (g.player.mode === 'frozen') return 'Not while asleep or in a scripted moment.';
  const launch = g.services.launch;
  if (launch && ['prep', 'countdown', 'liftoff', 'ascent'].includes(launch.state)) return 'Not during the launch.';
  const o = z(g, 'orbit');
  if (o?.loaded) {
    if (o.mode !== 'orbit') return o.mode === 'warp' ? 'Saving is paused during the warp transit.' : 'Saving is paused while the ship is under way.';
    if (o.hal && (o.hal.phase === 'warp' || o.hal.phase === 'approach' || o.hal.program !== 'none' && o.hal.phase !== 'berthed' && o.hal.phase !== 'free')) return 'Saving is paused during the warp transit.';
  }
  if (pods.pods.some((p) => ['sealing', 'countdown', 'launch', 'descent', 'ascent', 'capture'].includes(p.state))) return 'A pod is in flight: save once it has landed or docked.';
  if (zone.id === 'surface' && (!zone.landed || zone.program)) return 'Not while the craft is flying.';
  if (zone.id === 'platform' && zone.podSeat) return 'Leave the pod first.';
  return null;
}

/** a small picture of the view for the slot list (null if the frame cannot be read back) */
function thumbnail(g: Game): Promise<string | undefined> {
  return new Promise((res) => {
    let done = false;
    const t = setTimeout(() => { if (!done) { done = true; res(undefined); } }, 1500);
    try {
      g.renderer.capture((canvas: HTMLCanvasElement) => {
        if (done) return;
        done = true; clearTimeout(t);
        try {
          const cv = document.createElement('canvas');
          cv.width = 192; cv.height = 108;
          const W = canvas.width, H = canvas.height, sw = Math.min(W, (H * 16) / 9), sh = (sw * 9) / 16;
          cv.getContext('2d')!.drawImage(canvas, (W - sw) / 2, (H - sh) / 2, sw, sh, 0, 0, 192, 108);
          res(cv.toDataURL('image/jpeg', 0.7));
        } catch { res(undefined); }
      });
      // draw a frame now (the pause menu may be open, or the page throttled): the picture is read right after it
      g.renderer.render(0);
    } catch { clearTimeout(t); if (!done) { done = true; res(undefined); } }
  });
}

/** the game as it is now, as a save file */
export async function capture(g: Game, slot: string, kind: 'manual' | 'auto'): Promise<SaveData> {
  const zone = g.zone as any;
  zone?.life?.flush?.();
  const player = g.player.serialize();
  let anchor: SaveAnchor;
  if (zone.id === 'surface') {
    const pi: number | null = zone.podIdx ?? null;
    anchor = { zone: 'surface', body: zone.body.id, site: pi !== null ? pods.get(pi).site : null, pod: pi, player };
  } else anchor = { zone: zone.id, player };
  const o = z(g, 'orbit'), earth = z(g, 'earth');
  return {
    version: SAVE_VERSION,
    meta: {
      slot, version: SAVE_VERSION, time: Date.now(), build: __BUILD__, kind, where: zone.locationName?.() ?? zone.id, zone: zone.id,
      met: o?.loaded ? o.met : 0, thumb: await thumbnail(g),
    },
    anchor,
    story: story.serialize(),
    mission: mission.serialize(),
    codex: codex.serialize(),
    survey: surveyLog.serialize(),
    life: serializeLife(),
    orbit: o?.loaded ? o.serialize() : null,
    earth: earth?.loaded ? earth.serialize() : null,
    pods: pods.serialize(),
  };
}

/** save now (null: saved; otherwise why not) */
export async function saveGame(g: Game, slot: string, kind: 'manual' | 'auto' = 'manual'): Promise<string | null> {
  const why = saveBlocker(g);
  if (why) return why;
  const f = await capture(g, slot, kind);
  const where = await saveStore.put(f);
  if (where === 'failed') return 'The browser refused to store the save (storage full or blocked).';
  bus.emit('game:saved', { slot, kind, where });
  return null;
}

/** load a slot: the page restarts and rebuilds the saved moment */
export function loadGame(slot: string) {
  try { sessionStorage.setItem(PENDING, slot); } catch { /* none */ }
  // a clean start (any developer parameters dropped)
  location.href = location.pathname;
}

/** a load requested before this page started (or null) */
export function pendingLoad(): string | null {
  try {
    const s = sessionStorage.getItem(PENDING);
    if (s) sessionStorage.removeItem(PENDING);
    return s;
  } catch { return null; }
}

const tick = async (g: Game, n: number) => { for (let k = 0; k < n; k++) g.tick(1 / 60, k === n - 1); await new Promise((r) => setTimeout(r, 0)); };
const until = (fn: () => boolean, ms = 20000) => new Promise<void>((res, rej) => {
  const t0 = performance.now();
  const h = setInterval(() => { if (fn()) { clearInterval(h); res(); } else if (performance.now() - t0 > ms) { clearInterval(h); rej(new Error('timed out')); } }, 50);
});

/**
 * Rebuild a saved moment on a fresh page: the stores, then the space state, then the zone and the commander's place.
 * The crew who flew up with the commander are seated in the Ranger again (they climb out with the commander).
 */
export async function restoreGame(g: Game, raw: unknown) {
  const d = migrate(raw);
  g.services.restoring = true;
  const progress = (f: number, label: string) => ui.set({ loading: { active: true, label, f } });
  progress(0.05, 'Loading saved game');
  story.deserialize(d.story);
  mission.deserialize(d.mission);
  codex.deserialize(d.codex);
  surveyLog.deserialize(d.survey);
  deserializeLife(d.life);
  const a = d.anchor, o = z(g, 'orbit');
  const launched = !['earth', 'prep', 'boarding', 'countdown'].includes(mission.phase);
  const inSpace = a.zone !== 'earth' || (d.orbit && (d.orbit.met > 0 || d.orbit.halcyon?.away));
  if (inSpace && d.orbit) {
    await g.gotoZone('orbit', { fade: false });
    o.restore(d.orbit);
    if (d.pods) pods.deserialize(d.pods);
  }
  if (a.zone === 'earth') {
    await g.gotoZone('earth', { fade: false });
    if (d.earth) z(g, 'earth').deserialize(d.earth);
    g.setState('playing');
    g.player.deserialize(a.player);
  } else if (a.zone === 'surface') {
    const bd = BODY[a.body!], P = PLANET[bd.id];
    if (P) {
      const st = P.sites.find((x) => x.id === (a.site ?? 'lz1')) ?? P.sites[0];
      const zid = `surface:${bd.id}@${st.id}`;
      bd.landing = { zone: hasTerrainSource(zid) ? zid : `surface:${bd.id}`, lat: st.lat, lon: st.lon, site: `${st.name} (${st.id.toUpperCase()})` };
      if (a.pod !== null && a.pod !== undefined) pods.active = a.pod;
    }
    if (o.body.id !== bd.id) o.setBody(bd.id);
    // with the Ranger on the ground the orbital zone keeps it out of the picture (as after a landing)
    if (!P || a.pod === null || a.pod === undefined) { o.ranger.setCarried(true); o.ranger.root.visible = false; }
    await g.gotoZone('surface', { fade: false, onEnter: (zz) => { const s = zz as any; s.setBody(bd.id); s.landed = true; if (P && a.pod !== null && a.pod !== undefined) s.useCraft(a.pod); } });
    g.setState('playing');
    await tick(g, 4);
    g.player.suited = true;
    g.player.deserialize(a.player);
  } else {
    // the platform or the Endurance: from the Ranger at its berth or port, as after docking, then the saved place
    if (launched) await seatRangerCrew(o);
    progress(0.8, a.zone === 'platform' ? 'Meridian platform · Halcyon' : 'Endurance');
    await g.preload(a.zone);
    g.setState('playing');
    await tick(g, 30);
    const fl = g.services.flight as Flight;
    if (fl.craft) fl.leave(true);
    await until(() => g.zone?.id === a.zone);
    await tick(g, 2);
    g.player.deserialize(a.player);
  }
  ui.set({ mode: 'foot', loading: { active: false, label: '', f: 1 } });
  g.player.lookEnabled = true;
  await tick(g, 2);
  setTimeout(() => { g.services.restoring = false; }, 1500);
  const when = d.meta?.time ? new Date(d.meta.time).toLocaleString() : '';
  ui.toast(`Game loaded · ${d.meta?.where ?? ''}${when ? ` · saved ${when}` : ''}`, 'good', 6);
}

/** autosaves, the pause menu's save / load / main-menu commands, the save on leaving the page */
export function installSaves(g: Game) {
  let last = performance.now();
  let busy = false;
  const auto = async (why: string) => {
    if (busy || saveBlocker(g)) return;
    busy = true;
    try {
      const r = await saveGame(g, 'auto', 'auto');
      if (!r) { last = performance.now(); if (why !== 'hidden' && why !== 'menu') ui.toast('Autosaved', 'info', 2); }
    } finally { busy = false; }
  };
  setInterval(() => { if (g.state === 'playing' && performance.now() - last > AUTOSAVE_EVERY * 1000) void auto('timer'); }, 5000);
  // after the milestones, once things have settled
  const soon = () => setTimeout(() => void auto('event'), 8000);
  bus.on('halcyon:arrive', soon);
  bus.on('mission:phase', soon);
  bus.on('pod:landed', soon);
  bus.on('pod:docked', soon);
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden' && g.state === 'playing') void auto('hidden'); });
  bus.on('ui:mainmenu', async () => { await auto('menu'); location.href = location.pathname; });
  g.services.save = { saveGame: (slot: string) => saveGame(g, slot), loadGame, blocker: () => saveBlocker(g), list: () => saveStore.list(), remove: (s: string) => saveStore.remove(s) };
  void THREE;
}
