import { describe, expect, it } from 'vitest';
import { articles, BASIS, GROUPS } from '../src/science/encyclopedia';
import { ASTERION, G_EARTH } from '../src/space/Asterion';

/*
 * The science database (Part 2 directive, sections 33 and 36): every statement is labelled observed, estimate, fiction
 * or speculative; the warp drive is never presented as demonstrated; the four worlds' pages carry the values the game
 * flies with, and those values hang together.
 */

const all = articles();

describe('science database', () => {
  it('labels every statement with one of the four kinds, and uses all four', () => {
    const kinds = new Set<string>();
    for (const a of all) {
      expect(a.claims.length).toBeGreaterThan(2);
      expect(GROUPS.map(([g]) => g)).toContain(a.group);
      for (const c of a.claims) {
        expect(Object.keys(BASIS)).toContain(c.b);
        expect(c.t.length).toBeGreaterThan(20);
        expect(c.t).not.toMatch(/undefined|NaN/);
        kinds.add(c.b);
      }
    }
    expect([...kinds].sort()).toEqual(['estimate', 'fiction', 'observed', 'speculative']);
    expect(new Set(all.map((a) => a.id)).size).toBe(all.length);
  });

  it('keeps the warp drive speculative: nothing observed claims it works', () => {
    const warp = all.find((a) => a.id === 'warp')!;
    expect(warp.claims.some((c) => c.b === 'speculative' && /negative energy/.test(c.t))).toBe(true);
    expect(warp.claims.some((c) => c.b === 'fiction' && /warp factor/.test(c.t))).toBe(true);
    for (const c of all.flatMap((a) => a.claims).filter((c) => c.b === 'observed')) {
      expect(c.t).not.toMatch(/warp (field|drive) (works|was (made|built|demonstrated))/i);
    }
    const d = all.find((a) => a.id === 'distance')!;
    expect(d.claims.some((c) => c.b === 'observed' && /4\.24 light-years/.test(c.t))).toBe(true);
    expect(d.claims.some((c) => c.b === 'fiction' && /Asterion/.test(c.t))).toBe(true);
    expect(d.claims.some((c) => /TRAPPIST-1/.test(c.t) && /different/.test(c.t))).toBe(true);
  });

  it('has a page for exactly the four Asterion worlds, labelled fiction, with consistent gravity', () => {
    const worlds = all.filter((a) => a.group === 'worlds');
    expect(worlds.map((a) => a.id)).toEqual(ASTERION.planets.map((p) => p.id));
    expect(worlds).toHaveLength(4);
    for (const p of ASTERION.planets) {
      const a = worlds.find((w) => w.id === p.id)!;
      expect(a.claims[0].b).toBe('fiction');
      // surface gravity from mass and radius (within the rounding of the published values)
      expect(Math.abs((G_EARTH * p.mass) / p.radius ** 2 - p.gravity)).toBeLessThan(0.06);
      expect(a.claims.some((c) => c.b === 'estimate' && c.t.includes(p.gravity.toFixed(2)))).toBe(true);
      expect(a.claims.some((c) => c.b === 'observed')).toBe(true);
    }
    expect(worlds.find((w) => w.id === 'lyravia')!.claims.some((c) => /Six native animal species/.test(c.t))).toBe(true);
    for (const id of ['cindervale', 'verdantis', 'nivalith']) expect(worlds.find((w) => w.id === id)!.claims.some((c) => /no animal life/.test(c.t))).toBe(true);
  });
});
