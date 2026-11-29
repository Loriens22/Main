import { describe, expect, it } from 'vitest';
import { ASTERION_DESTINATIONS, BODY } from '../src/space/Bodies';
import { LAUNCH_JD, state } from '../src/space/Ephemeris';
import { add, cross, dot, norm, scale, sub, unit } from '../src/space/Kepler';
import { GuidedFlight, HANDOVER_ALT, planAscent, spinVector } from '../src/space/Descent';
import { behindTarget, FlightProgram, siteFunction } from '../src/space/FlightProgram';
import { PLANET } from '../src/space/Asterion';
import { planPodDescent, podPerf, PodRegistry, POD_IDS, POD_SPEC } from '../src/space/Pods';

/*
 * The Halcyon's landing pods (Part 2 directive, sections 25-30): the registry's invariants, and the automatic
 * landing and return flown exactly as the game steps them (1/60 s frames, the programs' own time compression), each
 * within two minutes of real time including the bay sequence.
 */

/** the bay's part of the landing: seal 1.6 s, the ten-second countdown, the drop clear of the hull, separation */
const BAY_LAUNCH_S = 1.6 + 10 + 2.4 + 2.6;
/** the bay's part of the return: the capture approach (16 + 7 s) and the rise into the station with the reset */
const BAY_RECOVERY_S = 23 + 3.2 + 1.2 + 4 + 3.5 + 1.5;

function orbitOver(id: string, site: string, offDeg = 0) {
  const b = BODY[id];
  const s = PLANET[id].sites.find((x) => x.id === site)!;
  b.landing = { zone: `surface:${id}`, lat: s.lat, lon: s.lon, site: s.name };
  const sf = siteFunction(b, LAUNCH_JD);
  const sv = unit(sf(0).r);
  const w = spinVector(b);
  const E = unit(cross(unit(norm(w) > 0 ? w : [0, 0, 1]), sv));
  // the orbit plane passing offDeg to the side of the site (the planner waits for the world's turn to bring it under)
  const N = unit(cross(sv, E)), o = (offDeg * Math.PI) / 180;
  const U = add(scale(sv, Math.cos(o)), scale(N, Math.sin(o)));
  const rE = b.R + b.parkingAlt, n = Math.sqrt(b.GM / rE ** 3);
  const park = (t: number) => {
    const ph = -0.6 + n * t;
    return { r: add(scale(U, rE * Math.cos(ph)), scale(E, rE * Math.sin(ph))), v: add(scale(U, -rE * n * Math.sin(ph)), scale(E, rE * n * Math.cos(ph))) };
  };
  return { b, sf, park };
}

describe('pod registry', () => {
  it('holds exactly four pods with unique identities and stations', () => {
    const r = new PodRegistry();
    expect(r.pods.length).toBe(4);
    expect(r.pods.map((p) => p.id)).toEqual(POD_IDS);
    expect(r.check()).toEqual([]);
    expect(r.away()).toBe(0);
  });
  it('flags a hatch open in flight and two pods in one station', () => {
    const r = new PodRegistry();
    r.pods[1].state = 'descent'; r.pods[1].docked = false; r.pods[1].hatch = 'open';
    expect(r.check().some((x) => x.includes('hatch open'))).toBe(true);
    expect(r.away()).toBe(1);
    r.pods[1].hatch = 'locked';
    r.pods[2].slot = 0;
    expect(r.check()).toContain('two pods in one station');
  });
  it('recovers a pod into a free station when its own is taken', () => {
    const r = new PodRegistry();
    r.pods[0].docked = false; r.pods[0].state = 'ascent';
    r.pods[3].slot = 0;
    expect(r.slotFor(0)).toBe(3);
  });
  it('round-trips through a save and resumes a launch interrupted by the save safely in its bay', () => {
    const r = new PodRegistry();
    r.pods[2].state = 'landed'; r.pods[2].docked = false; r.pods[2].body = 'lyravia'; r.pods[2].fuel = 1234;
    r.pods[1].state = 'countdown';
    const s = JSON.parse(JSON.stringify(r.serialize()));
    const q = new PodRegistry();
    q.deserialize(s);
    expect(q.pods[2]).toMatchObject({ state: 'landed', docked: false, body: 'lyravia', fuel: 1234 });
    expect(q.pods[1]).toMatchObject({ state: 'bay', docked: true });
    // an older save without pods: four fresh pods
    const o = new PodRegistry();
    o.deserialize(undefined);
    expect(o.pods.every((p) => p.state === 'bay' && p.docked && p.fuel === POD_SPEC.fuelMax)).toBe(true);
  });
});

describe('pod automatic landing and return', () => {
  for (const [id, off] of ASTERION_DESTINATIONS.flatMap((x) => [[x, 0], [x, 2.5]] as [string, number][])) {
    it(`lands at ${id} (orbit ${off} deg off the site) and climbs back to the Halcyon, each within two minutes`, () => {
      const { b, sf, park } = orbitOver(id, PLANET[id].sites[0].id, off);
      // --- AUTOMATIC PLANETARY LANDING (the separation leaves the pod 25 m under the ship)
      const p0 = park(0);
      const r0 = sub(p0.r, scale(unit(p0.r), 25)), v0 = p0.v;
      const perf = podPerf();
      // as the orbit zone plans it (a pass close over the site first, in daylight there if one comes soon)
      const daylight = (t: number) => {
        const jd = LAUNCH_JD + t / 86400, st = sf(t), bp = state(b.id, jd).r;
        return dot(unit(scale(add(bp, st.r), -1)), st.up) > Math.sin((4 * Math.PI) / 180) && t < 2 * 86400;
      };
      const plan = planPodDescent(b, r0, v0, perf, sf, daylight)!;
      expect(plan).not.toBeNull();
      const f = new GuidedFlight(b, r0, v0, perf, 'descent', sf);
      f.armDescent(plan.tDeorbit, plan.rp, plan.latDv);
      const pr = new FlightProgram('descent', f, b, LAUNCH_JD, 0);
      pr.pod = true;
      let ticks = 0, brake: { range: number; h: number } | null = null;
      const phases: Record<string, number> = {};
      while (f.phase !== 'landed' && ticks < 60 * 400) {
        phases[f.phase] = (phases[f.phase] ?? 0) + 1 / 60;
        pr.step(1 / 60);
        ticks++;
        if (f.phase === 'braking' && !brake) brake = { range: f.rangeTo(sf(f.t).r), h: f.height };
      }
      const landS = BAY_LAUNCH_S + ticks / 60;
      const miss = norm(sub(f.r, add(sf(f.t).r, scale(sf(f.t).up, f.touchH))));
      const out: any = { id, off, wait_h: +(plan.tDeorbit / 3600).toFixed(1), cross_km: +(plan.cross * b.R / 1000).toFixed(0), latDv: +plan.latDv.toFixed(0), planMiss_km: +(plan.missM / 1000).toFixed(1), land_s: +landS.toFixed(1), brakeRange_km: +((brake?.range ?? 0) / 1000).toFixed(1), brakeH_km: +((brake?.h ?? 0) / 1000).toFixed(1), miss_m: +miss.toFixed(0), fuel: +(f.fuel / perf.fuel).toFixed(2), phases: Object.fromEntries(Object.entries(phases).map(([k, v]) => [k, +v.toFixed(1)])) };
      expect(f.phase).toBe('landed');
      expect(miss).toBeLessThan(60);
      // the deorbit plane change brings the site under the descent: the powered phase starts close to the pad, not
      // a long traverse away (the braking distance itself is a few tens of kilometres at most)
      expect(brake!.range).toBeLessThan(40000);
      expect(landS).toBeLessThan(110);
      // --- AUTOMATIC RETURN: from the pad to 600 m behind the Halcyon
      const jd1 = LAUNCH_JD + f.t / 86400;
      const sf1 = siteFunction(b, jd1);
      const halcyon = (t: number) => park(f.t + t);
      const target = behindTarget(halcyon, 600);
      const perf2 = podPerf(f.fuel);
      const ap = planAscent(b, sf1, target, perf2)!;
      expect(ap).not.toBeNull();
      expect(ap.fuelOk).toBe(true);
      const s0 = sf1(0);
      const g = new GuidedFlight(b, add(s0.r, scale(s0.up, f.touchH)), s0.v, perf2, 'ascent', sf1, target);
      g.touchH = f.touchH;
      g.phase = 'landed';
      const pa = new FlightProgram('ascent', g, b, jd1, 0);
      pa.launchAt = ap.tLaunch;
      pa.pod = true;
      let t2 = 0;
      const ph2: Record<string, number> = {};
      while ((g.phase as string) !== 'done' && t2 < 60 * 400) { ph2[g.phase] = (ph2[g.phase] ?? 0) + 1 / 60; pa.step(1 / 60); t2++; }
      out.phases2 = Object.fromEntries(Object.entries(ph2).map(([k, v]) => [k, +v.toFixed(1)]));
      const tg = target(g.t);
      const retS = t2 / 60 + BAY_RECOVERY_S;
      Object.assign(out, { return_s: +retS.toFixed(1), rendezvous_m: +norm(sub(g.r, tg.r)).toFixed(0), relV: +norm(sub(g.v, tg.v)).toFixed(1), fuelLeft: +(g.fuel / POD_SPEC.fuelMax).toFixed(2) });
      if (process.env.TRACE) require('fs').appendFileSync(process.env.TRACE, JSON.stringify(out) + '\n');
      expect(g.phase).toBe('done');
      expect(norm(sub(g.r, tg.r))).toBeLessThan(3000);
      expect(retS).toBeLessThan(110);
      void HANDOVER_ALT;
    }, 120000);
  }
});
