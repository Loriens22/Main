import { describe, expect, it } from 'vitest';
import * as THREE from 'three';
import { HalcyonFlight, HalCtx } from '../src/space/HalcyonFlight';
import { asterionOffset, LY } from '../src/space/Asterion';
import { state } from '../src/space/Ephemeris';
import { V3 } from '../src/space/Kepler';

const GM = 3.986004418e14, Rb = 6371e3, R0 = Rb + 400e3, n = Math.sqrt(GM / R0 ** 3);

/** a reference orbit in the system xy plane; the LVLH axes turn with it */
function makeCtx(clock: { t: number }): HalCtx {
  const ax = () => {
    const th = n * clock.t, c = Math.cos(th), s = Math.sin(th);
    return { X: [-s, c, 0] as V3, Y: [c, s, 0] as V3, Z: [0, 0, -1] as V3 };
  };
  const d3 = (a: V3, b: V3) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  return {
    R0, n, GM, Rb, bodyId: 'earth', system: 'sol', get jd() { return 2470000 + clock.t / 86400; },
    toInertial(p, v) {
      const { X, Y, Z } = ax();
      const rel: V3 = [X[0] * p.x + Y[0] * p.y + Z[0] * p.z, X[1] * p.x + Y[1] * p.y + Z[1] * p.z, X[2] * p.x + Y[2] * p.y + Z[2] * p.z];
      const vr: V3 = [X[0] * v.x + Y[0] * v.y + Z[0] * v.z, X[1] * v.x + Y[1] * v.y + Z[1] * v.z, X[2] * v.x + Y[2] * v.y + Z[2] * v.z];
      const w: V3 = [0, 0, n];
      const wx: V3 = [w[1] * rel[2] - w[2] * rel[1], w[2] * rel[0] - w[0] * rel[2], w[0] * rel[1] - w[1] * rel[0]];
      return { r: [Y[0] * R0 + rel[0], Y[1] * R0 + rel[1], rel[2]], v: [X[0] * n * R0 + vr[0] + wx[0], X[1] * n * R0 + vr[1] + wx[1], vr[2] + wx[2]] };
    },
    fromInertial(r, out) { const { X, Y, Z } = ax(); const rel: V3 = [r[0] - Y[0] * R0, r[1] - Y[1] * R0, r[2]]; return out.set(d3(rel, X), d3(rel, Y), d3(rel, Z)); },
    dirToZone(d, out) { const { X, Y, Z } = ax(); return out.set(d3(d, X), d3(d, Y), d3(d, Z)); },
    cradle(pos, quat) { pos.set(1600, 0, 0); quat.setFromAxisAngle(new THREE.Vector3(0, 1, 0), -Math.PI / 2); return true; },
    parkingPoint(id, jd) { void jd; return [BODY_R(id) + 450e3, 0, 0]; },
    arrive() {}, depart() {},
  } as HalCtx;
}
const BODY_R = (id: string) => (id === 'lyravia' ? 1.08 * 6371e3 : 6371e3);
const hooks = { dorsalOpen: () => false, reactorLevel: () => 1, reactorToFull: () => {}, podsAway: () => 0 };

describe('WSV-1 Halcyon flight', () => {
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
