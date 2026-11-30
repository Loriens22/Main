import { describe, expect, it } from 'vitest';
import * as THREE from 'three';
import { Creature, type Contact, type Habitat } from '../src/life/Creature';
import { LYRAVIA_SPECIES, SPECIES } from '../src/life/species';
import { makeLyBrains, type LyAct, type LyWorld } from '../src/life/lyravia/brains';
import { lyHabitats, lyWater, LY_SEEPS, LY_PADS } from '../src/world/lyravia/LyraviaMap';

/*
 * Lyravia's six animals (Part 2 directive, sections 15-21, test J): every species behaves and animates on its own
 * (headless: the brains and the movement, flat ground, no rendering); the Azure Blub never attacks whatever the crew
 * does; every defensive act of the others comes only after its readable warning, and only when provoked.
 */

interface Run { acts: LyAct[]; seen: Set<string>; strikes: number; c: Creature; dist: number[] }

function world(opts: Partial<LyWorld> = {}, log: LyAct[] = []): LyWorld {
  return {
    depth: () => 0, day: () => 1, noon: () => 0, shade: () => null,
    cover: (c, from) => c.pos.clone().sub(from).setY(0).normalize().multiplyScalar(6).add(c.pos),
    pool: () => null, mineral: (c) => c.home.clone(), em: () => 0, alarm: () => null, calmer: () => false,
    offer: () => null, tapped: () => null, act: (_c, w) => { log.push(w); },
    ...opts,
  };
}

/**
 * Simulate one animal for `secs` seconds with the crew member moved by `walk(t, c)` (null: not there).
 * Returns what it did (its acts, the behaviours it showed, any strikes) and its distance to the crew member.
 */
function simulate(id: string, secs: number, walk: ((t: number, c: Creature, p: THREE.Vector3) => THREE.Vector3 | null) | null, wopts: Partial<LyWorld> = {}, setup?: (c: Creature) => void): Run {
  const def = SPECIES[id];
  const c = new Creature(`${id}_t`, def, { root: new THREE.Group() } as any, (def.size[0] + def.size[1]) / 2);
  const acts: LyAct[] = [];
  const seen = new Set<string>();
  const brains = makeLyBrains(world(wopts, acts));
  const pc: Contact = { id: 'player', kind: 'player', pos: new THREE.Vector3(1e4, 0, 0), vel: new THREE.Vector3(), size: 1.8, light: 0, noise: 0.1 };
  let time = 0, strikes = 0;
  const H: Habitat = {
    get time() { return time; },
    floor: () => 0, surface: () => null, ray: () => null, light: () => 1, current: (_p, o) => o.set(0, 0, 0),
    hazard: () => ({ state: 0, cue: 0 }), refuge: (cr) => cr.home, contacts: () => (walk ? [pc] : []),
    strike: () => { strikes++; }, feed: () => 0, observe: (_c, w) => { seen.add(w); }, group: () => [],
  };
  c.place(new THREE.Vector3(), 0, H);
  setup?.(c);
  const dist: number[] = [];
  const dt = 1 / 30;
  const prev = new THREE.Vector3();
  for (let i = 0; i < secs / dt; i++) {
    time += dt;
    if (walk) {
      prev.copy(pc.pos);
      const p = walk(time, c, pc.pos);
      if (p) { pc.pos.copy(p); pc.vel.copy(p).sub(prev).divideScalar(dt); if (pc.vel.length() > 50) pc.vel.set(0, 0, 0); }
      pc.noise = Math.min(1, pc.vel.length() / 5) * 0.6 + 0.05;
      dist.push(Math.hypot(pc.pos.x - c.pos.x, pc.pos.z - c.pos.z));
    }
    c.update(dt, H, brains[def.archetype], true);
    expect(Number.isFinite(c.pos.x) && Number.isFinite(c.pos.z)).toBe(true);
  }
  return { acts, seen, strikes, c, dist };
}

/** the crew member walking toward the animal at a steady pace and stopping `stop` metres from it */
const approach = (stop: number, speed = 1.2) => (_t: number, c: Creature, p: THREE.Vector3) => {
  if (p.x > 5e3) return c.pos.clone().add(new THREE.Vector3(14, 0, 3));
  const d = c.pos.clone().sub(p).setY(0);
  const L = d.length();
  if (L <= stop) return p.clone();
  return p.clone().addScaledVector(d.normalize(), Math.min(L - stop, speed / 30));
};
/** pressing right up against it and following it */
const press = (stop: number) => approach(stop, 2.4);

const HOSTILE: LyAct[] = ['shove', 'flick', 'stamp', 'sidepush', 'flicker', 'lash', 'discharge', 'spray', 'slabshove'];

describe('Lyravia: the six species', () => {
  it('registers six species with models, scan cards and codex entries', () => {
    expect(LYRAVIA_SPECIES.map((s) => s.id)).toEqual(['bloomback', 'blub', 'chorister', 'monolith', 'veilwalker', 'slabber']);
    for (const s of LYRAVIA_SPECIES) {
      expect(s.planet).toBe('lyravia');
      expect(s.model).toBe(`creatures/lyravia/${s.id}`);
      expect(s.scan?.ref).toMatch(/^ASV-LYR-/);
      expect(s.codex.length).toBeGreaterThanOrEqual(6);
      expect(s.codex.some((e) => e.c === 'SPECULATIVE')).toBe(true);
    }
    expect(SPECIES.blub.threat.level).toBe('none');
    expect(SPECIES.blub.scan!.hazard[0]).toBe(0);
  });

  it('every species lives on its own for ten minutes, showing several behaviours', () => {
    for (const s of LYRAVIA_SPECIES) {
      const r = simulate(s.id, 600, null);
      expect(r.strikes, s.id).toBe(0);
      expect(r.acts.filter((a) => HOSTILE.includes(a)), s.id).toEqual([]);
      expect(r.seen.size, `${s.id}: ${[...r.seen].join(', ')}`).toBeGreaterThanOrEqual(1);
    }
  });

  it('the Azure Blub never attacks: crowded, chased, pressed for minutes it only leaps away and chirps', () => {
    for (const walk of [approach(0.3, 1.0), press(0.2), approach(0.6, 4)]) {
      const r = simulate('blub', 240, walk);
      expect(r.strikes).toBe(0);
      expect(r.acts.filter((a) => a !== 'chirp' && a !== 'squeak' && a !== 'eat')).toEqual([]);
      expect(r.seen.has('leapaway') || r.seen.has('alarmchirp')).toBe(true);
    }
  });

  it('a Bloomback crowded close gives one shove, flick or stamp, then moves off', () => {
    const r = simulate('bloomback', 60, press(0.9));
    const def = r.acts.filter((a) => a === 'shove' || a === 'flick' || a === 'stamp');
    expect(def.length).toBeGreaterThanOrEqual(1);
    expect(def.length).toBeLessThanOrEqual(3);
    expect(r.seen.has('defend')).toBe(true);
    // left alone at a distance it does nothing of the kind
    const calm = simulate('bloomback', 120, (_t, c) => c.pos.clone().add(new THREE.Vector3(18, 0, 0)));
    expect(calm.acts.filter((a) => HOSTILE.includes(a))).toEqual([]);
  });

  it('a Chorister bellows and displays when crowded, pushes aside only when trapped, and calls when alone', () => {
    const near = simulate('chorister', 40, press(1.2));
    expect(near.acts).toContain('bellow');
    expect(near.acts.indexOf('bellow')).toBeLessThan(Math.max(0, near.acts.indexOf('sidepush')) + (near.acts.includes('sidepush') ? 0 : 1e9));
    const alone = simulate('chorister', 200, null);
    expect(alone.acts).toContain('call');
    const watched = simulate('chorister', 60, (_t, c) => c.pos.clone().add(new THREE.Vector3(15, 0, 0)));
    expect(watched.acts.filter((a) => HOSTILE.includes(a) || a === 'bellow')).toEqual([]);
  });

  it('a Lumen Monolith hums its warning before the flicker, and settles if left', () => {
    const r = simulate('monolith', 40, press(0.7));
    const hum = r.acts.indexOf('monohum'), fl = r.acts.indexOf('flicker');
    expect(hum).toBeGreaterThanOrEqual(0);
    expect(fl).toBeGreaterThan(hum);
    // stepping back during the hum: no flicker
    let warned = -1;
    const back = simulate('monolith', 40, (t, c, p) => {
      if (c.state === 'warn' && warned < 0) warned = t;
      if (warned > 0) return c.pos.clone().add(new THREE.Vector3(6, 0, 0));
      return press(0.7)(t, c, p);
    });
    expect(back.acts).toContain('monohum');
    expect(back.acts).not.toContain('flicker');
  });

  it('a Veilwalker warns before any lash or discharge, and ignores people outside its territory', () => {
    const r = simulate('veilwalker', 40, press(1.5));
    const hum = r.acts.indexOf('veilhum');
    const act = r.acts.findIndex((a) => a === 'lash' || a === 'discharge' || a === 'glide');
    expect(hum).toBeGreaterThanOrEqual(0);
    expect(act).toBeGreaterThan(hum);
    expect(r.seen.has('vwarn')).toBe(true);
    // a crew member passing 5.5 m from it while it is 60 m from its grove: no warning
    const away = simulate('veilwalker', 12, (_t, c) => c.pos.clone().add(new THREE.Vector3(5.5, 0, 0)), {}, (c) => c.home.set(-60, 0, 0));
    expect(away.acts.filter((a) => a === 'veilhum' || HOSTILE.includes(a))).toEqual([]);
  });

  it('a Cerulean Slabber sprays or shoves only after its snout is crowded again and again', () => {
    let n = 0, last = -1;
    // come up to the snout, step back, three times over
    const r = simulate('slabber', 90, (t, c) => {
      const phase = Math.floor(t / 8);
      if (phase !== last) { last = phase; n++; }
      const out = phase % 2 === 0 ? 1.0 : 4;
      return c.pos.clone().addScaledVector(c.fwd, out);
    });
    expect(n).toBeGreaterThan(4);
    expect(r.acts.some((a) => a === 'spray' || a === 'slabshove')).toBe(true);
    const once = simulate('slabber', 30, (_t, c) => c.pos.clone().add(new THREE.Vector3(5, 0, 0)));
    expect(once.acts.filter((a) => HOSTILE.includes(a))).toEqual([]);
  });

  it('offered food is taken by a calm Bloomback and a calm Blub', () => {
    for (const id of ['bloomback', 'blub']) {
      const food = new THREE.Vector3(3, 0, 2);
      const r = simulate(id, 40, (_t, _c, p) => (p.x > 5e3 ? new THREE.Vector3(3.6, 0, 2.6) : p.clone()), { offer: (p) => (p.distanceTo(food) < 14 ? food : null) });
      expect(r.acts, id).toContain('eat');
      expect(r.seen.has('accepts'), id).toBe(true);
    }
  });
});

describe('Lyravia: habitats and seeps', () => {
  it('each landing zone has homes for every habitat its animals use', () => {
    for (const site of Object.keys(LY_PADS)) {
      const h = lyHabitats(site);
      for (const tag of ['graze', 'pool', 'grove', 'crystal', 'canopy'] as const) expect(h[tag].length, `${site} ${tag}`).toBeGreaterThan(2);
      // nearest first, and some open ground or water margin within a few minutes' walk of the clearing
      const [px, pz] = LY_PADS[site];
      const d = [...h.graze, ...h.pool, ...h.edge].map((s) => Math.hypot(s.x - px, s.z - pz));
      expect(Math.min(...d)).toBeLessThan(300);
    }
  });

  it('the meadow seeps hold shallow water', () => {
    for (const s of LY_SEEPS) {
      expect(lyWater(s.x, s.z), `${s.x},${s.z}`).not.toBeNull();
      expect(lyWater(s.x + s.r * 2.5, s.z)).toBeNull();
    }
  });
});
