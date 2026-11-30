import { describe, expect, it } from 'vitest';
import { ASTERION, PLANET } from '../src/space/Asterion';
import { BODIES, BODY } from '../src/space/Bodies';
import { pods, POD_IDS, POD_SPEC, RECALL_S } from '../src/space/Pods';

/*
 * Acceptance tests of the Part 2 directive (section 35) that need no browser: I (the system map's content) and R (the
 * fail-safe aids that keep a damaged or empty pod from stranding anyone), and the section 30 invariants the pod
 * registry enforces. The others are covered by their own test files and by the browser runs in docs/TESTS.md.
 */

describe('test I: the Asterion system map', () => {
  it('has both red suns, with dynamic positions and stellar properties', () => {
    expect(ASTERION.stars.map((s) => s.id)).toEqual(['asterionA', 'asterionB']);
    for (const s of ASTERION.stars) { expect(s.spectral).toMatch(/^M\d/); expect(s.teff).toBeLessThan(4000); }
    const stars = BODIES.filter((b) => b.system === 'asterion' && b.kind === 'star' && b.parent === 'asterion');
    expect(stars.map((b) => b.id)).toEqual(['asterion_a', 'asterion_b']);
    for (const b of stars) expect(b.orbit?.period).toBeGreaterThan(0);
  });

  it('has exactly four planet entries, 4.24 light-years from the Earth, kept apart from the Sun\'s system', () => {
    expect(ASTERION.distanceLy).toBeCloseTo(4.24, 2);
    expect(ASTERION.planets.map((p) => p.id)).toEqual(['lyravia', 'cindervale', 'verdantis', 'nivalith']);
    const planets = BODIES.filter((b) => b.system === 'asterion' && b.parent === 'asterion' && b.kind !== 'star');
    expect(planets.map((b) => b.id).sort()).toEqual(['cindervale', 'lyravia', 'nivalith', 'verdantis']);
    for (const p of ASTERION.planets) {
      // each entry: radius, mass, gravity, air, temperatures, landing zones, fauna, points of interest
      expect(p.radius).toBeGreaterThan(0); expect(p.mass).toBeGreaterThan(0); expect(p.gravity).toBeGreaterThan(0);
      expect(p.atmosphere.length).toBeGreaterThan(3); expect(p.temp[0]).toBeLessThan(p.temp[1]);
      expect(p.sites.length).toBeGreaterThanOrEqual(2); expect(p.poi.length).toBeGreaterThanOrEqual(4);
      expect(PLANET[p.id]).toBe(p);
      expect(BODY[p.id].system).toBe('asterion');
    }
    // only Lyravia has animals
    expect(ASTERION.planets.filter((p) => p.fauna).map((p) => p.id)).toEqual(['lyravia']);
    // the Sun's system and Asterion's never share a body
    expect(BODIES.filter((b) => b.system === 'sol').some((b) => b.parent === 'asterion')).toBe(false);
  });
});

describe('test R and section 30: no dead ends', () => {
  it('repairs and refuels a pod in its station, and in the field only with Creative Mode\'s automatic repair', () => {
    pods.deserialize(null);
    const r = pods.get(1);
    r.condition = 0.2; r.fuel = 0; r.energy = 0.1;
    expect(pods.repair(1, false)).toBeNull();
    expect([r.condition, r.fuel, r.energy]).toEqual([1, POD_SPEC.fuelMax, 1]);
    // landed on a world with a damaged hull and empty tanks
    Object.assign(r, { state: 'landed', docked: false, body: 'nivalith', site: 'lz1', condition: 0.3, fuel: 0 });
    expect(pods.repair(1, false)).toMatch(/bay/);
    expect(r.condition).toBe(0.3);
    expect(pods.repair(1, true)).toBeNull();
    expect(r.condition).toBe(1);
  });

  it('RETURN TO STARSHIP never strands a pod with low tanks: the sealed reserve brings them to 60 %', () => {
    const r = pods.get(2);
    Object.assign(r, { state: 'landed', docked: false, body: 'cindervale', site: 'lz2', fuel: POD_SPEC.fuelMax * 0.05 });
    expect(pods.emergencyReserve(2, false)).toBe(true);
    expect(r.fuel).toBeCloseTo(POD_SPEC.fuelMax * 0.6, 6);
    // enough already: the reserve is not touched
    expect(pods.emergencyReserve(2, false)).toBe(false);
  });

  it('keeps the parent ship\'s orbit while any pod is away, and four unique pods throughout', () => {
    pods.deserialize(null);
    expect(pods.away()).toBe(0);
    Object.assign(pods.get(0), { state: 'landed', docked: false, body: 'lyravia', site: 'lz2' });
    expect(pods.away()).toBe(1);
    expect(pods.check()).toEqual([]);
    expect(pods.pods.map((p) => p.id)).toEqual(POD_IDS);
    // a hatch open in flight is flagged
    Object.assign(pods.get(3), { state: 'descent', docked: false, hatch: 'open' });
    expect(pods.check().some((m) => /hatch open in flight/.test(m))).toBe(true);
  });

  it('RECALL POD (bridge) brings an unmanned landed pod home, never one with the commander aboard', () => {
    pods.deserialize(null);
    const r = pods.get(1);
    Object.assign(r, { state: 'landed', docked: false, body: 'verdantis', site: 'lz1', occupants: ['player'], fuel: POD_SPEC.fuelMax * 0.2 });
    expect(pods.recall(1, false)).toMatch(/aboard/);
    r.occupants = [];
    expect(pods.recall(1, false)).toBeNull();
    // low tanks: the sealed reserve first (60 %), then the climb spends its share
    expect(r.state).toBe('ascent');
    expect(r.hatch).toBe('locked');
    expect(pods.recall(1, false)).toMatch(/on its way/);
    expect(pods.tickRecalls(RECALL_S - 1, false)).toEqual([]);
    expect(pods.away()).toBe(1);
    expect(pods.tickRecalls(2, false)).toEqual([1]);
    expect(r.fuel).toBeGreaterThan(0);
    expect(r.fuel).toBeLessThan(POD_SPEC.fuelMax * 0.6);
    expect(pods.recall(0, false)).toMatch(/in its station/);
  });
});
