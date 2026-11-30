import { describe, expect, it } from 'vitest';
import * as THREE from 'three';
import { HalcyonFlight, HalCtx } from '../src/space/HalcyonFlight';
import { asterionOffset, LY } from '../src/space/Asterion';
import { state } from '../src/space/Ephemeris';
import { V3 } from '../src/space/Kepler';

const GM = 3.986004418e14, Rb = 6371e3, R0 = Rb + 400e3, n = Math.sqrt(GM / R0 ** 3);

/** a reference orbit in the system xy plane; the LVLH axes turn with it */
function makeCtx(clock: { t: number }): HalCtx {
  const ax = (tOff = 0) => {
    const th = n * (clock.t + tOff), c = Math.cos(th), s = Math.sin(th);
    return { X: [-s, c, 0] as V3, Y: [c, s, 0] as V3, Z: [0, 0, -1] as V3 };
  };
  const d3 = (a: V3, b: V3) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  return {
    R0, n, GM, Rb, bodyId: 'earth', system: 'sol', get jd() { return 2470000 + clock.t / 86400; },
    toInertial(p, v, tOff) {
      const { X, Y, Z } = ax(tOff);
      const rel: V3 = [X[0] * p.x + Y[0] * p.y + Z[0] * p.z, X[1] * p.x + Y[1] * p.y + Z[1] * p.z, X[2] * p.x + Y[2] * p.y + Z[2] * p.z];
      const vr: V3 = [X[0] * v.x + Y[0] * v.y + Z[0] * v.z, X[1] * v.x + Y[1] * v.y + Z[1] * v.z, X[2] * v.x + Y[2] * v.y + Z[2] * v.z];
      const w: V3 = [0, 0, n];
      const wx: V3 = [w[1] * rel[2] - w[2] * rel[1], w[2] * rel[0] - w[0] * rel[2], w[0] * rel[1] - w[1] * rel[0]];
      return { r: [Y[0] * R0 + rel[0], Y[1] * R0 + rel[1], rel[2]], v: [X[0] * n * R0 + vr[0] + wx[0], X[1] * n * R0 + vr[1] + wx[1], vr[2] + wx[2]] };
    },
    fromInertial(r, out, tOff) { const { X, Y, Z } = ax(tOff); const rel: V3 = [r[0] - Y[0] * R0, r[1] - Y[1] * R0, r[2]]; return out.set(d3(rel, X), d3(rel, Y), d3(rel, Z)); },
    fromInertialState(r, v, outP, outV, tOff) {
      const { X, Y, Z } = ax(tOff);
      const rel: V3 = [r[0] - Y[0] * R0, r[1] - Y[1] * R0, r[2]];
      outP.set(d3(rel, X), d3(rel, Y), d3(rel, Z));
      const ve: V3 = [X[0] * n * R0, X[1] * n * R0, 0];
      const wx: V3 = [-n * rel[1], n * rel[0], 0];
      const vr: V3 = [v[0] - ve[0] - wx[0], v[1] - ve[1] - wx[1], v[2] - ve[2] - wx[2]];
      outV.set(d3(vr, X), d3(vr, Y), d3(vr, Z));
    },
    dirToZone(d, out, tOff) { const { X, Y, Z } = ax(tOff); return out.set(d3(d, X), d3(d, Y), d3(d, Z)); },
    dirToSystem(d, tOff) { const { X, Y, Z } = ax(tOff); return [X[0] * d.x + Y[0] * d.y + Z[0] * d.z, X[1] * d.x + Y[1] * d.y + Z[1] * d.z, X[2] * d.x + Y[2] * d.y + Z[2] * d.z]; },
    cradle(pos, quat) { pos.set(1600, 0, 0); quat.setFromAxisAngle(new THREE.Vector3(0, 1, 0), -Math.PI / 2); return true; },
    parkingPoint(id, jd) { void jd; return [BODY_R(id) + 450e3, 0, 0]; },
    arrive() {}, depart() {},
  } as HalCtx;
}
const BODY_R = (id: string) => (id === 'lyravia' ? 1.08 * 6371e3 : 6371e3);
const hooks = { dorsalOpen: () => false, reactorLevel: () => 1, reactorToFull: () => {}, podsAway: () => 0 };

describe('WSV-1 Halcyon flight', () => {
  it('will not jump while a pod is away or the dorsal airlock is open (directive section 30)', () => {
    const clock = { t: 0 };
    let away = 1, dorsal = false;
    const h = new HalcyonFlight(makeCtx(clock), { ...hooks, podsAway: () => away, dorsalOpen: () => dorsal });
    h.phase = 'free';
    expect(h.interlocks().some((m) => /pod\(s\) away/.test(m))).toBe(true);
    expect(h.engage()).toMatch(/pod\(s\) away|staging|route|Meridian/);
    expect(h.phase).toBe('free');
    away = 0; dorsal = true;
    expect(h.interlocks()).toContain('Dorsal airlock open');
    // berthed: never
    h.phase = 'berthed';
    expect(h.engage()).toMatch(/not in free flight/);
  });

  it('rests at the frame origin with no thrust (exact relative dynamics)', () => {
    const clock = { t: 0 };
    const h = new HalcyonFlight(makeCtx(clock), hooks);
    h.phase = 'free';
    for (let k = 0; k < 600; k++) { h.step(1); clock.t += 1; }
    expect(h.p.length()).toBeLessThan(1e-3);
  });

  it('flies the two-burn climb to a circular staging orbit', () => {
    const clock = { t: 0 };
    const h = new HalcyonFlight(makeCtx(clock), hooks);
    h.phase = 'free';
    h.p.set(1600, -320, 0);
    h.q.setFromAxisAngle(new THREE.Vector3(0, 1, 0), -Math.PI / 2);
    h.setProgram('climb');
    let t = 0;
    while (h.program === 'climb' && t < 30000) { h.step(0.5); clock.t += 0.5; t += 0.5; }
    expect(h.program).toBe('stage');
    const o = h.orbit();
    const rs = Rb + h.stagingAlt * 1.08;
    expect(o.rp).toBeGreaterThan(rs * 0.98);
    expect(o.ra).toBeLessThan(rs * 1.06);
    expect(t).toBeLessThan(12000);
  });

  it('climbs the same way under heavy time compression (steps of 16 s)', () => {
    const clock = { t: 0 };
    const h = new HalcyonFlight(makeCtx(clock), hooks);
    h.phase = 'free';
    h.p.set(1600, -320, 0);
    h.q.setFromAxisAngle(new THREE.Vector3(0, 1, 0), -Math.PI / 2);
    h.setProgram('climb');
    let t = 0;
    while (h.program === 'climb' && t < 30000) { const dt = Math.min(1000, h.maxWarp()) / 60; h.step(dt); clock.t += dt; t += dt; }
    expect(h.program).toBe('stage');
    const o = h.orbit(), rs = Rb + h.stagingAlt * 1.08;
    expect(o.rp).toBeGreaterThan(rs * 0.98);
    expect(o.ra).toBeLessThan(rs * 1.06);
    // and then a long coast stays on its orbit
    h.setProgram('none');
    h.rot.set(0, 0, 0); h.w.set(0, 0, 0);
    for (let k = 0; k < 400; k++) { h.step(1000 / 60); clock.t += 1000 / 60; }
    const o2 = h.orbit();
    expect(Math.abs(o2.a - o.a) / o.a).toBeLessThan(1e-6);
  });

  it('returns to the cradle from 25 km and captures', () => {
    const clock = { t: 0 };
    const h = new HalcyonFlight(makeCtx(clock), hooks);
    h.phase = 'free';
    h.p.set(1600 + 25000, 0, 0);
    h.q.setFromAxisAngle(new THREE.Vector3(0, 1, 0), -Math.PI / 2);
    expect(h.setProgram('berth')).toBeNull();
    let t = 0;
    while (h.phase === 'free' && t < 40000) { const dt = Math.min(1000, h.maxWarp()) / 60; h.step(dt); clock.t += dt; t += dt; }
    expect(h.phase).toBe('berthed');
    expect(t).toBeLessThan(20000);
  });

  it('crosses 4.24 light-years in the chosen time and drops out short of the target', () => {
    const clock = { t: 0 };
    const h = new HalcyonFlight(makeCtx(clock), hooks);
    h.phase = 'free';
    h.p.set(0, 2.2e6, 0);
    h.wf = 6;
    (h as any).planRoute();
    h.phase = 'warp';
    const r = h.route!;
    expect(r.D / LY).toBeGreaterThan(4.2);
    expect(r.D / LY).toBeLessThan(4.3);
    expect(r.T).toBeCloseTo(6 * 86400, 0);
    // half way the position is given in the Asterion frame
    r.t = r.T * 0.75;
    const mid = h.sysPos(clock.t);
    expect(mid.system).toBe('asterion');
    r.t = r.T;
    const end = h.sysPos(clock.t);
    const jdArr = 2470000 + (r.T + 2 * Math.sqrt(3e9 / 3)) / 86400;
    const tgt = state('lyravia', jdArr).r;
    const d = Math.hypot(end.r[0] - tgt[0], end.r[1] - tgt[1], end.r[2] - tgt[2]);
    expect(d).toBeGreaterThan(2.9e9);
    expect(d).toBeLessThan(3.2e9);
    expect(asterionOffset().length).toBe(3);
  });
});

describe('Asterion: transfers between the worlds, flares', () => {
  const WORLDS = ['cindervale', 'lyravia', 'verdantis', 'nivalith'];
  const AUm = 1.495978707e11;
  /** a ship parked at a world: the frame's own position is the world's parking point */
  function atWorld(id: string, jd: number) {
    const clock = { t: 0 };
    const ctx = makeCtx(clock);
    const c: any = Object.create(ctx);
    Object.defineProperties(c, { bodyId: { value: id }, system: { value: 'asterion' }, jd: { get: () => jd + clock.t / 86400 } });
    c.toInertial = () => ({ r: [7e6, 0, 0], v: [0, 7e3, 0] });
    c.parkingPoint = (_: string) => [7e6, 0, 0];
    const h = new HalcyonFlight(c, hooks);
    h.phase = 'free';
    return { h, clock };
  }
  it('flies every pair of worlds on several dates, clear of the binary, ending in the parking orbit', () => {
    for (const jd of [2470000, 2470013.7, 2470041.2]) {
      for (const from of WORLDS) for (const to of WORLDS) {
        if (from === to) continue;
        const { h } = atWorld(from, jd);
        expect(h.transfer(to)).toBeNull();
        const a = h.approach!;
        expect(a.T).toBeGreaterThan(12 * 3600);
        expect(a.T).toBeLessThan(5 * 86400);
        let minD = Infinity, prev: number[] | null = null, maxJump = 0;
        for (let i = 0; i <= 200; i++) {
          a.t = (i / 200) * a.T;
          const jdi = jd + a.t / 86400;
          const p = state(to, jdi).r.map((x, k) => x + h.approachRelOf(a, jdi)[k]);
          minD = Math.min(minD, Math.hypot(p[0], p[1], p[2]));
          if (prev) maxJump = Math.max(maxJump, Math.hypot(p[0] - prev[0], p[1] - prev[1], p[2] - prev[2]));
          prev = p;
          if (i === 0) {
            // starts where the ship is, riding with the world it leaves
            const s0 = state(from, jd).r;
            expect(Math.hypot(p[0] - s0[0] - 7e6, p[1] - s0[1], p[2] - s0[2])).toBeLessThan(1);
          }
          if (i === 200) {
            const s1 = state(to, jdi).r;
            expect(Math.hypot(p[0] - s1[0] - 7e6, p[1] - s1[1], p[2] - s1[2])).toBeLessThan(1);
          }
        }
        expect(minD / AUm).toBeGreaterThan(0.055);
        // smooth: no step of the sampled path longer than a few times the average
        expect(maxJump).toBeLessThan((4 * 1.6 * Math.hypot(...state(to, jd).r.map((x, k) => x - state(from, jd).r[k]))) / 200 + 2e9);
      }
    }
  });
  it('leaves with the departure world and arrives with the target (velocities match at both ends)', () => {
    const jd = 2470005;
    const { h } = atWorld('lyravia', jd);
    h.transfer('nivalith');
    const a = h.approach!;
    const v0 = h.sysPos(jd).v, vl = state('lyravia', jd).v;
    expect(Math.hypot(v0[0] - vl[0], v0[1] - vl[1], v0[2] - vl[2])).toBeLessThan(50);
    a.t = a.T - 10;
    const jd1 = jd + a.t / 86400;
    const v1 = h.sysPos(jd1).v, vn = state('nivalith', jd1).v;
    expect(Math.hypot(v1[0] - vn[0], v1[1] - vn[1], v1[2] - vn[2])).toBeLessThan(500);
  });
  it('arrives: the leg ends in free flight at the target', () => {
    const jd = 2470005;
    const { h, clock } = atWorld('verdantis', jd);
    let arrived = '';
    (h.ctx as any).arrive = (id: string) => { arrived = id; };
    h.transfer('cindervale');
    const T = h.approach!.T;
    for (let t = 0; t <= T + 120; t += 60) { h.step(60); clock.t += 60; }
    expect(h.phase).toBe('free');
    expect(arrived).toBe('cindervale');
  });
  it('red-dwarf flares: deterministic, a few a day, brief', async () => {
    const { starFlare, asterionActivity } = await import('../src/space/Asterion');
    let peaks = 0, on = 0;
    const N = 30 * 24 * 12;
    for (let i = 0; i < N; i++) {
      const jd = 2470000 + i / (24 * 12);
      const f = starFlare('asterion_b', jd).level;
      if (f > 0.02) on++;
      if (f > 0.5) peaks++;
    }
    expect(starFlare('asterion_a', 2470000.123).level).toBe(starFlare('asterion_a', 2470000.123).level);
    expect(on / N).toBeGreaterThan(0.01);
    expect(on / N).toBeLessThan(0.4);
    expect(peaks).toBeGreaterThanOrEqual(0);
    const act = asterionActivity(2470010);
    expect(act).toBeGreaterThanOrEqual(0.22);
    expect(act).toBeLessThanOrEqual(1.6);
  });
});
