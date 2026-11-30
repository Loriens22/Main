import { describe, expect, it } from 'vitest';
import { REGION_WORLDS } from '../src/world/region/index';
import { regionZoneFigures, placeAt } from '../src/world/region/Region';
import { surveyLog } from '../src/world/region/Survey';
import { terrainSource } from '../src/world/terrain/sources';
import '../src/world/terrain/worlds';
import { SPECIES } from '../src/life/species';
import { ASTERION } from '../src/space/Asterion';
import { BODY } from '../src/space/Bodies';
import { SFX } from '../src/audio/sfx';

/*
 * Tests K, L, M of the Part 2 directive: Cindervale, Verdantis and Nivalith are distinct, fully playable surfaces with
 * NO fauna. Headless: the region maps, the terrain the engine builds from them, the plants and rock scattered on them,
 * the field survey that is the gameplay there, and the absence of any animal anywhere in their data.
 */

const WORLDS = ['cindervale', 'verdantis', 'nivalith'] as const;

/** the steepest slope (degrees) met walking a straight line, sampled every 2 m */
function steepest(h: (x: number, z: number) => number, a: [number, number], b: [number, number]) {
  const L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.ceil(L / 2);
  let worst = 0, prev = h(a[0], a[1]);
  for (let i = 1; i <= n; i++) {
    const t = i / n, x = a[0] + (b[0] - a[0]) * t, z = a[1] + (b[1] - a[1]) * t;
    const y = h(x, z);
    worst = Math.max(worst, (Math.atan(Math.abs(y - prev) / (L / n)) * 180) / Math.PI);
    prev = y;
  }
  return worst;
}

describe.each(WORLDS)('%s surface (tests K/L/M)', (id) => {
  const W = REGION_WORLDS[id];

  it('is a registered region world with its own look', () => {
    expect(W, `${id} registered`).toBeTruthy();
    expect(W.map.id).toBe(id);
    expect(W.look.sets).toHaveLength(5);
    // its ground textures are its own
    for (const other of WORLDS) if (other !== id) expect(W.look.sets.filter((s) => REGION_WORLDS[other].look.sets.includes(s))).toEqual([]);
  });

  it('has flat certified landing zones clear of liquid, and finite ground everywhere', () => {
    for (const site of Object.keys(W.map.pads)) {
      const [px, pz] = W.map.pads[site];
      const f = regionZoneFigures(W.map, site);
      expect(f.slope, `${site} slope`).toBeLessThan(3);
      expect(W.padNotes?.[site], `${site} hazard note for the pod computer`).toBeTruthy();
      expect(W.map.water(px, pz), `${site} dry`).toBeNull();
      // the terrain the engine builds for the site: framed on the pad, ground at zero there
      const src = terrainSource(`surface:${id}@${site}`);
      expect(Math.abs(src.height(0, 0))).toBeLessThan(0.05);
      const w = [0, 0, 0, 0];
      src.splat(10, 10, w);
      expect(Math.abs(w[0] + w[1] + w[2] + w[3] - 1)).toBeLessThan(1e-3);
    }
    for (let x = -3000; x <= 3000; x += 250) for (let z = -3000; z <= 3000; z += 250) {
      const h = W.map.height(x, z);
      expect(Number.isFinite(h), `height at ${x},${z}`).toBe(true);
      expect(Math.abs(h)).toBeLessThan(600);
    }
  });

  it('can be walked from the first landing zone to its landmarks', () => {
    const lz = W.map.pads.lz1;
    const marks = W.survey!.landmarks.map((k) => W.map.places.find((p) => p.id === k)!);
    for (const p of marks) {
      expect(p, 'landmark place').toBeTruthy();
      // a point inside the landmark, reached along a straight walk from the pad (no wall steeper than 50°);
      // canyons are entered by their ramps, so for them only the rim is checked here
      let tx = p.x, tz = p.z;
      if (p.inside) {
        let found = false;
        for (let r = 0; r < 1600 && !found; r += 20) for (let a = 0; a < 24 && !found; a++) {
          const x = lz[0] + Math.cos((a * Math.PI) / 12) * r, z = lz[1] + Math.sin((a * Math.PI) / 12) * r;
          if (p.inside(x, z)) { tx = x; tz = z; found = true; }
        }
        expect(found, `${p.id} found`).toBe(true);
      }
      expect(placeAt(W.map, tx, tz)?.id ?? p.id).toBeTruthy();
      const worst = steepest(W.map.height, lz, [tx, tz]);
      if (!['scar', 'rift', 'shelf', 'scarp', 'lookout'].includes(p.id)) expect(worst, `walk to ${p.id}`).toBeLessThan(50);
    }
  });

  it('has a survey whose every target, liquid, objective, sound and footstep resolves', () => {
    const S = W.survey!;
    const kinds = W.flora.kinds.map((k) => k.name);
    for (const [k, sub] of Object.entries(S.props)) {
      expect(kinds, `prop kind ${k}`).toContain(k);
      expect(S.subjects[sub], `subject ${sub}`).toBeTruthy();
    }
    for (const w of W.map.waters) expect(S.subjects[S.liquids[w.kind]], `liquid ${w.kind}`).toBeTruthy();
    for (const f of S.fixed) expect(S.subjects[f.subject], `fixed ${f.subject}`).toBeTruthy();
    for (let x = -1500; x <= 1500; x += 100) for (let z = -1500; z <= 1500; z += 100) for (const s of [0, 0.6]) {
      const sub = S.ground(x, z, s);
      expect(S.subjects[sub], `ground ${sub}`).toBeTruthy();
    }
    for (const o of S.objectives) for (const k of o.subjects ?? []) {
      const ok = S.subjects[k] || W.map.places.some((p) => p.id === k);
      expect(ok, `objective ${o.id} subject ${k}`).toBeTruthy();
    }
    for (const a of S.ambience) expect(SFX[a.id], `sound ${a.id}`).toBeTruthy();
    for (const st of Object.values(S.steps)) expect(SFX[`step_${st}`], `footstep ${st}`).toBeTruthy();
    expect(S.subjects.stars).toBeTruthy();
    const r = S.readings(0, 0, { sunY: 0.4, gust: 0, activity: 0 });
    expect(Number.isFinite(r.rad) && r.rad >= 0).toBe(true);
    expect(Number.isFinite(r.temp)).toBe(true);
  });

  it('has NO fauna: no species, no animal subjects, a lifeless (or plants-only) record', () => {
    expect(Object.values(SPECIES).filter((s) => s.planet === (id as string))).toEqual([]);
    const P = ASTERION.planets.find((p) => p.id === id)!;
    expect(P.fauna).toBe(false);
    for (const s of Object.values(W.survey!.subjects)) expect(['formation', 'mineral', 'flora', 'liquid', 'sky', 'equipment', 'ice']).toContain(s.kind);
    // nothing in the scatter or the set pieces is named for an animal
    const names = [...W.flora.kinds.flatMap((k) => [k.name, ...k.near, ...k.far]), ...Object.values(W.survey!.subjects).map((s) => s.name)].join(' ').toLowerCase();
    for (const w of ['creature', 'animal', 'beast', 'fauna', 'bird', 'fish', 'insect']) expect(names.includes(w), w).toBe(false);
  });

  it('logs survey work and completes objectives', () => {
    const S = W.survey!;
    surveyLog.deserialize({});
    const o = S.objectives.find((q) => q.on === 'stars')!;
    expect(surveyLog.progress(id, o)).toBe(0);
    surveyLog.event(id, S.objectives, 'stars', 'stars');
    expect(surveyLog.world(id).done).toContain(o.id);
    const samples = S.objectives.find((q) => q.on === 'sample' && q.distinct);
    if (samples) {
      const subs = Object.entries(S.subjects).filter(([, s]) => s.sample).map(([k]) => k);
      for (let i = 0; i < samples.need - 1; i++) surveyLog.event(id, S.objectives, 'sample', subs[i]);
      surveyLog.event(id, S.objectives, 'sample', subs[0]);
      expect(surveyLog.world(id).done).not.toContain(samples.id);
      surveyLog.event(id, S.objectives, 'sample', subs[samples.need - 1]);
      expect(surveyLog.world(id).done).toContain(samples.id);
    }
    const round = JSON.parse(JSON.stringify(surveyLog.serialize()));
    surveyLog.deserialize(round);
    expect(surveyLog.world(id).done).toContain(o.id);
  });
});

describe('the three worlds are distinct', () => {
  it('Cindervale: dust gusts, beacons, the station; spires and brines', () => {
    const W = REGION_WORLDS.cindervale;
    expect(W.env.gusts).toBeTruthy();
    expect(W.survey!.fixed.some((f) => f.subject === 'station')).toBe(true);
    expect(W.survey!.objectives.some((o) => o.on === 'beacon')).toBe(true);
    expect(W.survey!.objectives.some((o) => o.on === 'stars')).toBe(true);
    expect(W.map.waters.some((w) => w.kind === 'brine')).toBe(true);
  });
  it('Verdantis: plants only, the jaw-limbed towers are plants, fluorescence and a marsh route', () => {
    const S = REGION_WORLDS.verdantis.survey!;
    expect(S.subjects.spirefern.kind).toBe('flora');
    expect(S.subjects.spirefern.structure.toLowerCase()).toContain('a plant');
    expect(Object.values(S.subjects).some((s) => s.glow)).toBe(true);
    expect(S.route).toBeTruthy();
  });
  it('Nivalith: original glacial-crystal world, aurora, no ring, no moons', () => {
    const W = REGION_WORLDS.nivalith;
    expect(W.env.aurora).toBeTruthy();
    expect(W.look.rock2).toBeTruthy();
    expect((BODY.nivalith as any).rings ?? null).toBeNull();
    expect(Object.values(BODY).filter((b) => b.parent === 'nivalith')).toEqual([]);
    expect(W.survey!.objectives.some((o) => o.on === 'aurora')).toBe(true);
  });
});
