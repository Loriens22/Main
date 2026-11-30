import { describe, expect, it } from 'vitest';
import { migrate, SAVE_VERSION, SLOTS, validate } from '../src/core/SaveSchema';
import { pods, POD_IDS } from '../src/space/Pods';
import { deserializeLife, lifeSlot, serializeLife } from '../src/life/worlds/lifeStore';
import { surveyLog } from '../src/world/region/Survey';

/*
 * Saved games (Part 2 directive, sections 30, 35 test Q and 36): the format, its migration from the Part 1 layout, and
 * the stores a save carries (pods, survey log, the living worlds' memory). The browser round trip (save on Cindervale
 * with a pod landed and the warp ship holding orbit, reload, same moment) is recorded in docs/TESTS.md.
 */

const player = { pos: [12, 1.7, -40], yaw: 0.5, pitch: 0, up: [0, 1, 0], suited: true };

describe('save format', () => {
  it('is at the current version, with an autosave slot and three manual slots', () => {
    expect(SAVE_VERSION).toBe(2);
    expect(SLOTS.map((s) => s.id)).toEqual(['auto', 'slot1', 'slot2', 'slot3']);
  });

  it('migrates a Part 1 layout (no warp ship, pods or survey) to the current one', () => {
    const v1 = {
      version: 1, zone: 'endurance', player, story: { entered_endurance: true }, mission: { phase: 'docked', choice: 'endurance', countdown: -1, log: [], clock: 10 },
      codex: { tidecrawler: { level: 2, sightings: 3, scans: 1, seen: [], individuals: [], maxSize: 1.2 } },
      orbit: { met: 5400, earthOffset: 0, body: 'earth', docked: true, endurance: { angle: 0, rate: 0.35 } },
    };
    const d = migrate(v1);
    expect(d.version).toBe(SAVE_VERSION);
    expect(d.anchor.zone).toBe('endurance');
    expect(d.anchor.player.pos).toEqual(player.pos);
    expect(d.orbit.dock).toEqual({ host: 'endurance', port: 'axial_fwd' });
    expect(d.orbit.halcyon).toBeNull();
    expect(d.survey).toEqual({});
    expect(d.life).toEqual({});
    expect(d.codex.tidecrawler.sightings).toBe(3);
    // the pods are not in a Part 1 save: four fresh ones in their bays
    pods.deserialize(d.pods ?? d.orbit.pods);
    expect(pods.pods.map((p) => p.id)).toEqual(POD_IDS);
    expect(pods.pods.every((p) => p.state === 'bay' && p.docked)).toBe(true);
  });

  it('keeps a current save as it is, and refuses files that are not saves or come from a newer build', () => {
    const v2 = {
      version: 2, meta: { slot: 'slot2', version: 2, time: 1, build: 'x', kind: 'manual', where: 'Cindervale', zone: 'surface', met: 9 },
      anchor: { zone: 'surface', body: 'cindervale', site: 'lz2', pod: 0, player }, story: {}, mission: null, codex: {}, survey: { cindervale: { subjects: {}, events: { sample: ['dust'] }, done: [] } },
      life: {}, orbit: { met: 9, body: 'cindervale', halcyon: { phase: 'free', away: true } }, earth: null, pods: null,
    };
    const d = migrate(v2);
    expect(d.anchor).toMatchObject({ zone: 'surface', body: 'cindervale', site: 'lz2', pod: 0 });
    expect(d.survey.cindervale.events.sample).toEqual(['dust']);
    expect(() => migrate(null)).toThrow();
    expect(() => migrate({ version: 3, anchor: { zone: 'earth', player } })).toThrow(/newer build/);
    expect(() => validate({ anchor: { zone: 'moonbase', player } })).toThrow();
    expect(() => validate({ anchor: { zone: 'surface', player } })).toThrow();
    expect(() => validate({ anchor: { zone: 'platform', player } })).toThrow(/orbital state/);
    expect(() => validate({ anchor: { zone: 'earth', player: { ...player, pos: [0, NaN, 0] } } })).toThrow(/position/);
  });

  it('never resumes a pod mid-launch or mid-capture: it is back in its station', () => {
    pods.deserialize({ pods: POD_IDS.map((id, i) => ({ id, slot: i, state: ['countdown', 'launch', 'capture', 'landed'][i], body: i === 3 ? 'lyravia' : null, site: i === 3 ? 'lz1' : null, docked: false, occupants: [] })), active: 3 });
    expect(pods.pods.slice(0, 3).every((p) => p.state === 'bay' && p.docked)).toBe(true);
    expect(pods.pods[3]).toMatchObject({ state: 'landed', body: 'lyravia', site: 'lz1' });
    expect(pods.active).toBe(3);
  });

  it('carries the survey log and the living worlds\' memory through a save', () => {
    surveyLog.deserialize({});
    surveyLog.event('nivalith', [], 'sample', 'ice');
    surveyLog.rec('nivalith', 'ice').samples = 2;
    const slot = lifeSlot<{ eco?: any }>('mars');
    slot.eco = { inds: [{ id: 'm1' }] };
    const saved = JSON.parse(JSON.stringify({ survey: surveyLog.serialize(), life: serializeLife() }));
    surveyLog.deserialize({});
    deserializeLife({});
    expect(slot.eco).toBeUndefined();
    surveyLog.deserialize(saved.survey);
    deserializeLife(saved.life);
    expect(surveyLog.world('nivalith').subjects.ice.samples).toBe(2);
    // the world's own reference to its slot sees the restored memory (restored in place)
    expect(slot.eco).toEqual({ inds: [{ id: 'm1' }] });
  });
});
