import * as THREE from 'three';
import { BODY, SystemId } from './Bodies';
import { state } from './Ephemeris';
import { add, dot, norm, propagate, scale, stateToElements, sub, unit, V3 } from './Kepler';
import { ASTERION, asterionOffset, LY } from './Asterion';
import { clamp } from '../core/math';

/*
 * The WSV-1 Halcyon in flight (Part 2 directive, sections 08-10).
 *
 * Near a world the ship flies real orbital mechanics: its state is kept in the orbital zone's frame (local vertical /
 * local horizontal axes on the reference circular orbit: the Endurance's in Earth orbit, the Halcyon's own parking
 * slot round an Asterion world) and integrated with the exact relative equations of motion (two-body gravity,
 * Coriolis and centrifugal terms of the rotating frame), so a pilot can back out of the cradle, climb a thousand
 * kilometres and plan an apoapsis the same way. The conventional drive is a fictional high-exhaust-velocity fusion
 * drive of 0.4 g; reaction control and the inertia tensor are sized for an 8,600-tonne ship.
 *
 * The warp drive is speculative physics and is treated as a fictional engineering assumption: an Alcubierre-style
 * field shaped by the two rings needs negative energy density that nobody knows how to make. The game gives it a
 * consistent operating envelope (field charge, symmetry, stability, alignment, interlocks) and flies the real
 * 4.24-light-year distance at a chosen "warp factor" (a cruise duration); inside the bubble the ship is in free fall,
 * so the crew's clock and the Earth's run together. The route is a straight line through a hierarchical frame:
 * Solar-System coordinates until half way, then the Asterion system's (same axes, origin moved 4.24 ly).
 */

export const HALCYON_SPEC = {
  mass: 8.6e6,
  /** conventional drive thrust along the bow (N): 0.4 g */
  main: 3.4e7,
  /** reaction control force per translation axis (N) */
  rcs: 1.3e6,
  /** torque per rotation axis: pitch (x), yaw (y), roll (z), N m */
  torque: [5.4e8, 5.4e8, 1.0e8] as [number, number, number],
  /** moments of inertia about the ship axes (kg m^2): the long hull and the two 60 m rings */
  inertia: [6.2e10, 6.4e10, 8.4e9] as [number, number, number],
  /** rate limits under Stability Assist (rad/s) */
  maxRate: [0.035, 0.035, 0.05] as [number, number, number],
};

/** warp factor -> cruise duration (days) for the 4.24 ly crossing: the operator's choice of field strength */
export const WARP_FACTORS: { wf: number; days: number }[] = [
  { wf: 1, days: 60 }, { wf: 2, days: 40 }, { wf: 3, days: 24 }, { wf: 4, days: 14 }, { wf: 5, days: 9 },
  { wf: 6, days: 6 }, { wf: 7, days: 4 }, { wf: 8, days: 2.5 }, { wf: 9, days: 1.5 },
];

/** drop-out distance before the target world, and the sublight approach acceleration */
const DROP_DIST = 3.0e9;
const APPROACH_ACC = 3.0;
/** the field's spin-up and spin-down inside the bubble (s) */
const RAMP_T = 90;
/** charge time of the field from zero to full at the standard ramp rate (s) */
const CHARGE_T = 24;

export type HalPhase = 'berthed' | 'release' | 'free' | 'warp' | 'approach';
export type HalProgram = 'none' | 'clear' | 'climb' | 'stage' | 'hold' | 'berth';

/** what the flight needs from the orbital zone (its frame, the body, conversions) */
export interface HalCtx {
  /** radius (m) and mean motion of the frame's reference circular orbit, the body's GM and radius */
  R0: number; n: number; GM: number; Rb: number; bodyId: string; system: SystemId; jd: number;
  /** body-centred inertial state (system axes) of a zone-frame position / velocity, tOff seconds from now */
  toInertial(p: THREE.Vector3, v: THREE.Vector3, tOff?: number): { r: V3; v: V3 };
  /** zone-frame position of a body-centred inertial position */
  fromInertial(r: V3, out: THREE.Vector3, tOff?: number): THREE.Vector3;
  /** zone-frame position and velocity (relative to the turning frame) of an inertial state */
  fromInertialState(r: V3, v: V3, outP: THREE.Vector3, outV: THREE.Vector3, tOff?: number): void;
  /** zone-frame direction of a system-frame direction, and back */
  dirToZone(d: V3, out: THREE.Vector3, tOff?: number): THREE.Vector3;
  dirToSystem(d: THREE.Vector3, tOff?: number): V3;
  /** the cradle's pose in the zone frame (Earth orbit only), or null */
  cradle(pos: THREE.Vector3, quat: THREE.Quaternion): boolean;
  /** the parking-orbit point (relative to the body, system axes) the approach ends on */
  parkingPoint(id: string, jd: number): V3;
  /** the approach is over: put the ship in its parking orbit at the target (the frame becomes the ship's) */
  arrive(id: string): void;
  /** the frame leaves the world (the bubble formed): the zone's mode follows the ship */
  depart(): void;
}

/** what the flight needs from the ship's own systems */
export interface HalHooks {
  dorsalOpen(): boolean;
  reactorLevel(): number;
  /** ask engineering to bring the reactor to full output (start-up first when cold) */
  reactorToFull(): void;
  /** pods away from their bays */
  podsAway(): number;
}

export interface Route {
  from: SystemId; to: SystemId; target: string;
  /** start (FROM-system frame) and unit direction; length to the drop-out point (m) */
  r0: V3; dir: V3; D: number;
  /** the TO system's origin in FROM coordinates */
  offset: V3;
  /** cruise duration (s), time in the bubble (s), warp factor */
  T: number; t: number; wf: number;
  /** the pilot's exit: requested (manual), and the window for it (s into the cruise) */
  exitAsked: boolean; exitWindow: [number, number];
  /** cross-track error (m, two axes) and its drift rate (m/s) */
  xt: [number, number]; xtv: [number, number];
}

/**
 * A sublight leg to a world's parking orbit (eased start and stop): after the drop-out (rel0 relative to the target),
 * or an in-system transfer under the conventional drive (rel0 relative to the world left, `from`): the path blends
 * from the departure world's frame into the target's, so the ship leaves with the one's motion and arrives with the
 * other's; `bend` pushes it outward at mid-course.
 */
export interface Approach { target: string; rel0: V3; rel1: V3; T: number; t: number; bend?: V3; from?: string; jd0?: number }

/** an orbital survey of the world the ship is parked at (mission time, s) */
export interface Survey { id: string; t: number; T: number }

const _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _v = new THREE.Vector3(), _w = new THREE.Vector3(), _a = new THREE.Vector3();
const _e = new THREE.Vector3(), _f = new THREE.Vector3();
const FWD = new THREE.Vector3(0, 0, -1), UP = new THREE.Vector3(0, 1, 0);

export class HalcyonFlight {
  phase: HalPhase = 'berthed';
  /** who flies: the pilot, or the ship's full autopilot */
  mode: 'manual' | 'auto' = 'manual';
  program: HalProgram = 'none';
  /** zone-frame state while free */
  p = new THREE.Vector3();
  v = new THREE.Vector3();
  q = new THREE.Quaternion();
  w = new THREE.Vector3();
  /** controls (pilot or autopilot): rotation -1..1 (pitch, yaw, roll), translation -1..1, main throttle 0..1 */
  rot = new THREE.Vector3();
  trans = new THREE.Vector3();
  throttle = 0;
  /** Stability Assist: rate damping, attitude hold and field-symmetry trim */
  assist = true;
  /** the warp field (fictional): charge 0..1, symmetry, stability, pilot trim and the drift it fights */
  field = 0;
  fieldCmd = 0;
  symmetry = 1;
  stability = 1;
  trim = 0;
  drift = 0;
  /** sequence of the ring segments lighting (0..1), and the bubble's visible strength in cruise (0..1) */
  sweep = 0;
  bubble = 0;
  /** chosen destination and warp factor */
  target = 'lyravia';
  wf = 6;
  route: Route | null = null;
  approach: Approach | null = null;
  /** the staging waypoint (body-centred inertial) while climbing to it */
  stagePoint: V3 | null = null;
  /** the zone frame has left the Earth with the ship (the Endurance stays behind) */
  away = false;
  /** whether the ship is at the Earth (its home frame) or somewhere at Asterion */
  releaseT = 0;
  collapseT = 0;
  /** a short transient at engagement / exit for the visuals and sound (counts down, s) */
  transient = 0;
  transientKind: 'engage' | 'exit' | 'abort' = 'engage';
  /** status messages for the displays */
  status = 'BERTHED · cradle clamps closed';
  /** free flight is integrated in body-centred inertial coordinates (exact gravity, stable under time compression);
   *  the zone-frame p / v are derived from it */
  ri: V3 | null = null;
  vi: V3 = [0, 0, 0];
  /** seconds into the current step (the zone frame turns during a long step) */
  private tOff = 0;
  private t = 0;
  private notes = new Set<string>();

  constructor(public ctx: HalCtx, public hooks: HalHooks) {}

  /** the orbital survey under way */
  survey: Survey | null = null;
  /** a survey finished (the zone records it) */
  onSurvey: (id: string) => void = () => {};

  /** spoken / shown once per event key */
  onNote: (text: string, kind: 'info' | 'warn' | 'good') => void = () => {};
  onSound: (id: string, gain?: number) => void = () => {};
  private note(key: string, text: string, kind: 'info' | 'warn' | 'good' = 'info', once = true) {
    if (once && this.notes.has(key)) return;
    this.notes.add(key);
    this.onNote(text, kind);
  }

  // ------------------------------------------------------------------------------------------- derived values
  get mass() { return HALCYON_SPEC.mass; }
  get warpDays() { return WARP_FACTORS.find((w) => w.wf === this.wf)!.days; }
  /** apparent speed of the crossing at a warp factor, in multiples of light speed (fiction) */
  effectiveC(wf = this.wf) { return (ASTERION.distanceLy * 365.25) / WARP_FACTORS.find((w) => w.wf === wf)!.days; }

  /** altitude above the body (m) while free */
  get altitude() {
    if (this.ri) return norm(this.ri) - this.ctx.Rb;
    const R = _v.set(this.p.x, this.ctx.R0 + this.p.y, this.p.z);
    return R.length() - this.ctx.Rb;
  }
  /** staging altitude: clear of the world and its traffic */
  get stagingAlt() { return Math.max(1.8e6, this.ctx.Rb * 0.3); }

  /** the direction of the route from here (system frame): toward the other system */
  routeDir(): V3 {
    const o = asterionOffset();
    return this.ctx.system === 'asterion' ? unit(scale(o, -1)) : unit(o);
  }

  /** angle between the bow and the route (deg) */
  alignError() {
    const d = this.ctx.dirToZone(this.routeDir(), _v, this.tOff);
    const bow = _w.copy(FWD).applyQuaternion(this.q);
    return THREE.MathUtils.radToDeg(Math.acos(clamp(bow.dot(d), -1, 1)));
  }

  /** the reasons warp may not be engaged now ('' when clear) */
  interlocks(): string[] {
    const out: string[] = [];
    if (this.phase === 'berthed' || this.phase === 'release') out.push('Berthed at the platform: release the cradle and depart first');
    if (this.hooks.dorsalOpen()) out.push('Dorsal airlock open');
    if (this.hooks.podsAway() > 0) out.push(`${this.hooks.podsAway()} pod(s) away from their bays`);
    if (this.phase === 'free') {
      if (this.altitude < this.stagingAlt) out.push(`Below the staging altitude (${(this.stagingAlt / 1000).toFixed(0)} km)`);
      const c = new THREE.Vector3(), cq = new THREE.Quaternion();
      if (this.ctx.cradle(c, cq) && c.distanceTo(this.p) < 5e5) out.push('Within 500 km of the Meridian platform');
      // the route must leave the world without crossing it
      if (!this.routeClear()) out.push('The route crosses the planet: wait for the far side of the orbit');
    }
    if (this.hooks.reactorLevel() < 0.95) out.push('Reactor not at full output');
    return out;
  }

  /** seconds until the route clears the planet on the present orbit (0 now, Infinity within an orbit: never) */
  routeWindowIn(margin = 1.15) {
    if (this.routeClear(margin)) return 0;
    if (!this.ri) return Infinity;
    const o = this.orbit();
    const period = o.a > 0 ? 2 * Math.PI * Math.sqrt(o.a ** 3 / this.ctx.GM) : 0;
    if (!period) return Infinity;
    const d = this.routeDir();
    let r = this.ri, v = this.vi;
    const step = period / 180;
    for (let k = 1; k <= 180; k++) {
      const st = propagate(r, v, this.ctx.GM, step);
      r = st.r; v = st.v;
      const along = dot(r, d), perp = norm(sub(r, scale(d, along)));
      if (!(along < 0 && perp < this.ctx.Rb * margin)) return k * step;
    }
    return Infinity;
  }

  /** whether a straight route from here leaves the world without crossing it (margin in planet radii) */
  routeClear(margin = 1.15) {
    const R = this.ri ?? this.ctx.toInertial(this.p, this.v).r;
    const d = this.routeDir();
    const along = dot(R, d), perp = norm(sub(R, scale(d, along)));
    return !(along < 0 && perp < this.ctx.Rb * margin);
  }

  // ------------------------------------------------------------------------------------------- commands
  /** open the cradle clamps (Earth, berthed): the ship floats free a few seconds later */
  release(): string | null {
    if (this.phase !== 'berthed') return 'Not in the cradle.';
    if (this.hooks.dorsalOpen()) return 'Close the dorsal airlock first (the gangway is sealed to it).';
    this.phase = 'release';
    this.releaseT = 4;
    this.status = 'CRADLE RELEASE · clamps opening';
    this.onSound('clamp', 0.9);
    this.note('release', 'Meridian, Halcyon: cradle release. Clamps A and B opening.', 'info', false);
    return null;
  }

  /** a full automatic departure: release, clear the platform, climb to staging, form the field and go */
  autoDepart(): string | null {
    if (this.phase === 'warp' || this.phase === 'approach') return 'Already under way.';
    this.mode = 'auto';
    this.hooks.reactorToFull();
    if (this.phase === 'berthed') { const e = this.release(); if (e) { this.mode = 'manual'; return e; } this.program = 'clear'; return null; }
    this.program = this.altitude >= this.stagingAlt * 0.98 ? 'stage' : 'climb';
    return null;
  }

  setProgram(p: HalProgram): string | null {
    if (this.phase !== 'free' && p !== 'none') return 'Programs run in free flight.';
    if (p === 'berth') {
      const c = new THREE.Vector3(), cq = new THREE.Quaternion();
      if (!this.ctx.cradle(c, cq)) return 'The Meridian cradle is at the Earth.';
      if (c.distanceTo(this.p) > 60000) return 'Bring the ship within 60 km of the platform first.';
    }
    if (p === 'climb' || p === 'stage') this.hooks.reactorToFull();
    this.program = p;
    if (p === 'climb') { this.stagePoint = null; this.climb = 0; }
    if (p === 'hold') this.holdAt = null;
    return null;
  }

  /** begin charging the field toward full (manual ramp command) */
  ramp(on: boolean) { this.fieldCmd = on ? 1 : this.field; }

  /** approve the transition: the bubble forms around the ship and the route begins */
  engage(): string | null {
    if (this.phase !== 'free') return 'The ship is not in free flight.';
    const lock = this.interlocks();
    if (lock.length) return lock[0];
    if (this.field < 0.98) return `Field charge ${(this.field * 100).toFixed(0)} %: ramp to full first.`;
    if (this.stability < 0.85) return `Envelope stability ${(this.stability * 100).toFixed(0)} %: trim the field symmetry.`;
    if (this.alignError() > 0.5) return `Bubble alignment ${this.alignError().toFixed(2)}°: align the bow with the route (0.5° or better).`;
    this.planRoute();
    this.phase = 'warp';
    this.program = 'none';
    this.transient = 3.5;
    this.transientKind = 'engage';
    this.onSound('warp_engage', 1);
    this.ctx.depart();
    this.away = true;
    this.status = 'WARP · field engaged';
    this.note('engage' + this.route!.to, `Field engaged. ${this.route!.to === 'asterion' ? 'Asterion' : 'Sol'}: ${ASTERION.distanceLy.toFixed(2)} light-years, warp factor ${this.wf}, ${fmtDays(this.route!.T)} in the bubble.`, 'good', false);
    return null;
  }

  /** the pilot's controlled exit (manual), allowed inside the exit window */
  exitWarp(): string | null {
    const r = this.route;
    if (this.phase !== 'warp' || !r) return 'Not in warp.';
    if (r.t < r.exitWindow[0]) return `Exit window opens in ${fmtDays(r.exitWindow[0] - r.t)}.`;
    r.exitAsked = true;
    return null;
  }

  /** emergency field termination: back to conventional flight wherever the ship is */
  terminate(): string | null {
    if (this.field <= 0.001 && this.phase !== 'warp') return 'The field is down.';
    this.transient = 2;
    this.transientKind = 'abort';
    this.onSound('warp_abort', 1);
    if (this.phase === 'warp' && this.route) {
      // the bubble collapses: the ship coasts in interstellar space; the route is re-planned from here
      const r = this.route;
      const s = this.routeS(r, r.t);
      r.r0 = add(r.r0, scale(r.dir, s));
      r.D -= s;
      const left = Math.max(0, r.T - r.t);
      r.T = Math.max(2 * RAMP_T + 60, left);
      r.t = 0;
      r.exitWindow = [Math.max(0, r.T - RAMP_T - r.T * 0.08), r.T - RAMP_T];
      this.drop = true;
      this.status = 'FIELD TERMINATED · coasting in interstellar space';
      this.note('term' + this.t.toFixed(0), 'Emergency field termination: the bubble has collapsed, the ship is coasting. Re-form the field to continue.', 'warn', false);
    } else this.status = 'FIELD TERMINATED';
    this.field = 0;
    this.fieldCmd = 0;
    this.collapseT = 0;
    return null;
  }
  /** coasting between systems after a termination (the field must be re-formed to go on) */
  drop = false;

  /** re-engage from a coast between systems */
  reEngage(): string | null {
    if (!this.drop || !this.route) return null;
    if (this.field < 0.98) return 'Ramp the field to full first.';
    if (this.stability < 0.85) return 'Trim the field symmetry first.';
    this.drop = false;
    this.transient = 3.5;
    this.transientKind = 'engage';
    this.onSound('warp_engage', 1);
    this.status = 'WARP · field engaged';
    return null;
  }

  // ------------------------------------------------------------------------------------------- simulation
  /** natural acceleration in the rotating frame of the reference orbit (exact two-body relative motion) */
  relAccel(p: THREE.Vector3, v: THREE.Vector3, out: THREE.Vector3) {
    const { R0, n, GM } = this.ctx;
    const x = p.x, y = R0 + p.y, z = p.z;
    const r = Math.hypot(x, y, z), k = -GM / (r * r * r);
    return out.set(k * x + n * n * x - 2 * n * v.y, k * y + n * n * y + 2 * n * v.x, k * z);
  }

  /** advance by dt seconds of mission time (real dt x time compression) */
  step(dt: number) {
    this.t += dt;
    if (this.transient > 0) this.transient = Math.max(0, this.transient - dt);
    switch (this.phase) {
      case 'berthed': this.hold(); break;
      case 'release':
        this.hold();
        this.releaseT -= dt;
        if (this.releaseT <= 0) {
          this.phase = 'free';
          this.ri = null;
          this.status = 'FREE FLIGHT · clear of the cradle';
          this.onSound('blast', 0.6);
          this.note('free', 'Cradle clear. The Halcyon is in free flight.', 'good', false);
        }
        break;
      case 'free': this.freeStep(dt); break;
      case 'warp': this.warpStep(dt); break;
      case 'approach': this.approachStep(dt); break;
    }
    this.fieldStep(dt);
    const sv = this.survey;
    if (sv) {
      if (this.phase !== 'free' || this.ctx.bodyId !== sv.id) { this.survey = null; this.note('svx' + this.t.toFixed(0), 'Orbital survey interrupted.', 'warn', false); }
      else if ((sv.t += dt) >= sv.T) { this.survey = null; this.onSurvey(sv.id); }
    }
  }

  /**
   * Mission time passing while the ship is not being flown in this zone (a pod's flight, a stay on the surface): in
   * free flight she coasts on her orbit exactly (two-body); berthed or in warp nothing moves here.
   */
  coast(dt: number) {
    if (dt <= 0 || this.phase !== 'free') return;
    if (!this.ri) { const st = this.ctx.toInertial(this.p, this.v); this.ri = st.r; this.vi = st.v; }
    const st = propagate(this.ri, this.vi, this.ctx.GM, dt);
    this.ri = st.r; this.vi = st.v;
    this.t += dt;
    if (this.survey && (this.survey.t += dt) >= this.survey.T) { const id = this.survey.id; this.survey = null; this.onSurvey(id); }
  }

  /** her inertial (body-centred) orbit from now: where a pod's ascent must meet her */
  orbitFn(): ((t: number) => { r: V3; v: V3 }) | null {
    if (this.phase !== 'free') return null;
    if (!this.ri) { const st = this.ctx.toInertial(this.p, this.v); this.ri = st.r; this.vi = st.v; }
    const r0 = this.ri, v0 = this.vi, GM = this.ctx.GM;
    return (t: number) => propagate(r0, v0, GM, t);
  }

  // ------------------------------------------------------------------------------------------- in-system flight
  /** time (s) and distance (m) of a transfer to another world of this system, if begun now */
  transferEstimate(target: string) {
    const c = this.ctx;
    const ins = this.ri ? { r: this.ri } : c.toInertial(this.p, this.v);
    const P0 = add(state(c.bodyId, c.jd).r, ins.r);
    let T = 2 * Math.sqrt(norm(sub(state(target, c.jd).r, P0)) / APPROACH_ACC), D = 0;
    for (let k = 0; k < 3; k++) {
      D = norm(sub(add(state(target, c.jd + T / 86400).r, c.parkingPoint(target, c.jd + T / 86400)), P0));
      T = 2 * Math.sqrt(D / APPROACH_ACC);
    }
    return { T, D, P0 };
  }

  /**
   * Fly to another world of the system on the conventional drive (the same fictional 0.3 g torch as the approach):
   * accelerate to the half-way point, turn, brake, and insert into the parking orbit. The straight course is bent
   * outward where it would pass within 0.06 au of the binary (radiation and heat).
   */
  transfer(target: string): string | null {
    const c = this.ctx;
    if (this.phase !== 'free') return 'Transfers start from orbit (free flight).';
    if (c.system !== 'asterion' || BODY[target]?.system !== 'asterion') return 'In-system transfers are flown between the Asterion worlds.';
    if (target === c.bodyId) return `Already at ${BODY[target].name}.`;
    if (this.hooks.podsAway() > 0) return 'A pod is away from its bay: recover it first.';
    if (this.hooks.dorsalOpen()) return 'The dorsal airlock is open.';
    if (this.field > 0.01 || this.fieldCmd > 0) return 'Bring the warp field down first.';
    const { T, P0 } = this.transferEstimate(target);
    const jd = c.jd;
    const rel0 = sub(P0, state(c.bodyId, jd).r);
    const rel1 = c.parkingPoint(target, jd + T / 86400);
    const a: Approach = { target, rel0, rel1, T, t: 0, from: c.bodyId, jd0: jd };
    // keep clear of the pair: sample the inertial path, push its closest point out to 0.06 au
    const AUm = 1.495978707e11, clear = 0.06 * AUm;
    for (let it = 0; it < 3; it++) {
      let best = Infinity, bu = 0.5, bp: V3 = [0, 0, 0];
      for (let i = 1; i < 48; i++) {
        const u = i / 48;
        a.t = u * T;
        const p = add(state(target, jd + a.t / 86400).r, this.approachRelOf(a, jd + a.t / 86400));
        const d = norm(p);
        if (d < best) { best = d; bu = u; bp = p; }
      }
      if (best >= clear) break;
      const h = bu < 0.5 ? 2 * bu * bu : 1 - 2 * (1 - bu) ** 2, w = Math.max(0.2, 4 * h * (1 - h));
      let out = best > 1e3 ? unit(bp) : unit([-(rel1[1] - rel0[1]), rel1[0] - rel0[0], 0]);
      out = unit([out[0], out[1], out[2] * 0.2]);
      a.bend = add(a.bend ?? [0, 0, 0], scale(out, (clear * 1.15 - best) / w));
    }
    a.t = 0;
    this.approach = a;
    this.phase = 'approach';
    this.program = 'none';
    this.survey = null;
    this.ri = null;
    this.throttle = 0;
    c.depart();
    this.away = true;
    this.status = `TRANSFER · ${BODY[target].name}`;
    this.onSound('blast', 0.8);
    this.note('xfer' + target + Math.floor(this.t), `Departure burn: transfer to ${BODY[target].name}, ${fmtDays(T)} at 0.3 g with a turnover half way${a.bend ? ' (course bent clear of the binary)' : ''}.`, 'good', false);
    return null;
  }

  /** begin an orbital survey of the world the ship is parked at (half an hour of mission time, mapping swaths) */
  startSurvey(): string | null {
    if (this.phase !== 'free') return 'Survey from orbit (free flight).';
    if (this.ctx.system !== 'asterion') return 'The survey suite is set for the Asterion worlds.';
    if (this.survey) return 'Survey already under way.';
    this.survey = { id: this.ctx.bodyId, t: 0, T: 1800 };
    this.note('sv' + this.ctx.bodyId + Math.floor(this.t), `Orbital survey of ${BODY[this.ctx.bodyId].name} begun: spectrometers, radar and magnetometer.`, 'info', false);
    return null;
  }

  /** in the cradle: pose from the zone */
  private hold() {
    if (this.ctx.cradle(this.p, this.q)) { this.v.set(0, 0, 0); this.w.set(0, 0, 0); }
  }

  /** the zone-frame state from the inertial one, at tOff into the step */
  private derive(tOff: number) {
    this.ctx.fromInertialState(this.ri!, this.vi, this.p, this.v, tOff);
  }

  private freeStep(dt: number) {
    const c = this.ctx, S = HALCYON_SPEC, I = S.inertia;
    if (!this.ri) { const st = c.toInertial(this.p, this.v); this.ri = st.r; this.vi = st.v; }
    const busy = this.mode === 'auto' || this.program !== 'none' || this.throttle > 0.001 || this.trans.lengthSq() > 1e-6 || this.rot.lengthSq() > 1e-6 || this.w.lengthSq() > 1e-12;
    if (!busy) {
      // a coast: the exact two-body propagation over the whole step
      const st = propagate(this.ri, this.vi, c.GM, dt);
      this.ri = st.r; this.vi = st.v;
      this.derive(dt);
    } else {
      // powered (or steering): sub-steps of a quarter second, the autopilot deciding at each
      const n = Math.max(1, Math.min(6000, Math.ceil(dt / 0.25)));
      const h = dt / n;
      for (let k = 0; k < n; k++) {
        this.tOff = k * h;
        if (k > 0) this.derive(this.tOff);
        if (this.mode === 'auto' || this.program !== 'none') this.autopilot(h);
        if (this.phase !== 'free') { this.tOff = 0; return; }
        // attitude: commanded torque, or rate damping when Stability Assist has nothing to do
        for (let i = 0; i < 3; i++) {
          const cm = i === 0 ? this.rot.x : i === 1 ? this.rot.y : this.rot.z;
          const w = i === 0 ? this.w.x : i === 1 ? this.w.y : this.w.z;
          let tq = cm * S.torque[i];
          if (this.assist && Math.abs(cm) < 0.02) tq = clamp(-w * I[i] * 1.4, -S.torque[i], S.torque[i]);
          let nw = w + (tq / I[i]) * h;
          if (this.assist) nw = clamp(nw, -S.maxRate[i], S.maxRate[i]);
          if (i === 0) this.w.x = nw; else if (i === 1) this.w.y = nw; else this.w.z = nw;
        }
        const ang = this.w.length() * h;
        if (ang > 0) { _q.setFromAxisAngle(_a.copy(this.w).normalize(), ang); this.q.multiply(_q).normalize(); }
        // forces: reaction control on three axes, the main drive along the bow; gravity of the body
        const fz = _f.set(this.trans.x * S.rcs, this.trans.y * S.rcs, -this.trans.z * S.rcs - this.throttle * S.main).applyQuaternion(this.q);
        // gravity exactly (a Kepler drift over the sub-step), the thrust added to it: small relative motions near the
        // cradle stay true to the centimetre while the ship moves at 7.7 km/s round the planet
        const fs = c.dirToSystem(fz, this.tOff), im = 1 / S.mass;
        const st = propagate(this.ri!, this.vi, c.GM, h);
        this.ri = [st.r[0] + 0.5 * fs[0] * im * h * h, st.r[1] + 0.5 * fs[1] * im * h * h, st.r[2] + 0.5 * fs[2] * im * h * h];
        this.vi = [st.v[0] + fs[0] * im * h, st.v[1] + fs[1] * im * h, st.v[2] + fs[2] * im * h];
      }
      this.tOff = 0;
      this.derive(dt);
    }
    // the ground: a ship that low is lost; the game keeps it safe (fiction: an emergency climb)
    const alt = this.altitude;
    if (alt < 150e3) {
      const u = unit(this.ri!), vr = dot(this.vi, u);
      if (vr < 0) { this.vi = sub(this.vi, scale(u, vr)); this.derive(dt); }
      this.note('low', 'Proximity to the atmosphere: emergency climb (the Halcyon is not built for entry).', 'warn');
    }
    this.status = this.program === 'climb' ? `CLIMB TO STAGING · ${(alt / 1000).toFixed(0)} km` : this.program === 'berth' ? 'APPROACH TO THE CRADLE' : this.program === 'stage' ? (this.routeClear(1.2) ? 'STAGING · field preparation' : 'STAGING · waiting for the route to clear the planet') : this.drop ? this.status : `FREE FLIGHT · ${(alt / 1000).toFixed(0)} km`;
  }

  /** field charge, symmetry and stability (fiction with a consistent envelope) */
  private fieldStep(dt: number) {
    const canCharge = (this.phase === 'free' || (this.phase === 'warp' && this.drop)) && this.hooks.reactorLevel() >= 0.95;
    const target = this.phase === 'warp' && !this.drop ? 1 : canCharge ? this.fieldCmd : 0;
    const rate = (target > this.field ? 1 / CHARGE_T : 1 / 6) * dt;
    const was = this.field;
    this.field = clamp(this.field + clamp(target - this.field, -rate, rate), 0, 1);
    // the build-up: layered swells and relay clicks as the field starts to form
    if (was < 0.02 && this.field >= 0.02 && this.phase !== 'warp') this.onSound('warp_build', 0.9);
    // symmetry drifts with charge; the pilot (or the assist) trims it
    this.drift = this.field * (0.018 * Math.sin(this.t * 0.31) + 0.011 * Math.sin(this.t * 0.83 + 1.3) + 0.006 * Math.sin(this.t * 2.1));
    if (this.assist) this.trim += (this.drift - this.trim) * Math.min(1, dt * 2.5);
    this.symmetry = 1 - Math.abs(this.trim - this.drift);
    const align = this.phase === 'free' ? this.alignError() : 0;
    const ramping = Math.abs(target - this.field) > 0.01 && target > this.field;
    this.stability = clamp(1 - (1 - this.symmetry) * 18 - (this.phase === 'free' ? Math.max(0, align - 0.5) * 0.02 : 0) - (ramping ? 0.03 : 0), 0, 1);
    // an envelope that cannot hold collapses safely before it does damage
    if (this.field > 0.2 && this.stability < 0.6) {
      this.collapseT += dt;
      if (this.collapseT > 2.5) {
        this.collapseT = 0;
        this.note('collapse' + Math.floor(this.t), 'Field symmetry lost: the envelope collapsed safely. Trim the symmetry and ramp again.', 'warn', false);
        if (this.phase === 'warp' && !this.drop) this.terminate();
        else { this.field = 0; this.fieldCmd = 0; this.onSound('warp_abort', 0.8); }
      }
    } else this.collapseT = 0;
    // the rings light segment by segment as the field charges, then hold full
    this.sweep = clamp(this.field * 1.25, 0, 1);
    const target2 = this.phase === 'warp' && !this.drop ? 1 : 0;
    this.bubble += (target2 - this.bubble) * Math.min(1, dt * (target2 > this.bubble ? 0.6 : 1.2));
  }

  // ------------------------------------------------------------------------------------------- the route
  private planRoute() {
    const c = this.ctx;
    const from = c.system, to: SystemId = from === 'asterion' ? 'sol' : 'asterion';
    const target = to === 'sol' ? 'earth' : this.target;
    const off = asterionOffset();
    const offset: V3 = to === 'asterion' ? off : scale(off, -1);
    const ins = this.ri ? { r: this.ri } : c.toInertial(this.p, this.v);
    const bp = state(c.bodyId, c.jd).r;
    const r0 = add(bp, ins.r);
    const T = this.warpDays * 86400;
    const Tapp = 2 * Math.sqrt(DROP_DIST / APPROACH_ACC);
    const jdArr = c.jd + (T + Tapp) / 86400;
    let dir = unit(offset);
    let drop: V3 = [0, 0, 0];
    for (let k = 0; k < 2; k++) {
      const tb = state(target, jdArr).r;
      drop = add(sub(tb, scale(dir, DROP_DIST)), offset);
      dir = unit(sub(drop, r0));
    }
    const D = norm(sub(drop, r0));
    this.route = { from, to, target, r0, dir, D, offset, T, t: 0, wf: this.wf, exitAsked: false, exitWindow: [Math.max(0, T - RAMP_T - T * 0.08), T - RAMP_T], xt: [0, 0], xtv: [0, 0] };
  }

  /** distance travelled along the route at time t (trapezoid speed: spin-up, cruise, spin-down) */
  routeS(r: Route, t: number) {
    const tau = RAMP_T, V = r.D / (r.T - tau);
    if (t <= 0) return 0;
    if (t < tau) return (V * t * t) / (2 * tau);
    if (t < r.T - tau) return V * (t - tau / 2);
    const u = Math.min(r.T, t);
    return r.D - (V * (r.T - u) ** 2) / (2 * tau);
  }
  /** speed in the bubble as a fraction of the cruise speed */
  routeSpeed(r: Route, t: number) {
    const tau = RAMP_T;
    return t < tau ? t / tau : t < r.T - tau ? 1 : Math.max(0, (r.T - t) / tau);
  }

  private warpStep(dt: number) {
    const r = this.route!;
    if (this.drop) { this.status = this.field > 0.98 ? 'COAST · field charged · ready to re-engage' : 'COAST · field down'; return; }
    // manual: a slow drift off the line, trimmed by the pilot's yaw and pitch (the assist trims it itself)
    if (this.mode === 'manual' && !this.assist) {
      for (const i of [0, 1]) {
        r.xtv[i] += (Math.sin(this.t * (0.013 + i * 0.007) + i) * 2e3 - r.xtv[i] * 0.01) * dt * 1e-3;
        r.xtv[i] -= (i === 0 ? this.rot.y : this.rot.x) * 4 * dt;
        r.xt[i] += r.xtv[i] * dt;
      }
    } else { r.xt[0] *= Math.exp(-dt * 0.05); r.xt[1] *= Math.exp(-dt * 0.05); r.xtv[0] = r.xtv[1] = 0; }
    r.t += dt;
    const late = r.t >= r.exitWindow[1];
    if (r.t >= r.exitWindow[0] && !r.exitAsked) {
      if (this.mode === 'auto') r.exitAsked = true;
      else this.note('exitwin' + r.to, 'Exit window open: initiate the controlled warp exit (EXIT) from the helm.', 'info');
    }
    if (late && !r.exitAsked) {
      r.exitAsked = true;
      this.note('exitlate' + r.to, 'Exit window closing: the safety interlock initiates the warp exit.', 'warn');
    }
    if (r.exitAsked && !this.notes.has('exiting' + r.to + Math.floor(r.T))) {
      this.notes.add('exiting' + r.to + Math.floor(r.T));
      this.onSound('warp_exit', 1);
    }
    this.status = r.t < RAMP_T ? 'WARP · field spin-up' : r.t < r.exitWindow[1] ? 'WARP · cruise' : 'WARP · controlled exit';
    if (r.t >= r.T) {
      // drop-out: the field collapses into conventional flight short of the target; the approach begins
      this.transient = 3;
      this.transientKind = 'exit';
      this.field = 0;
      this.fieldCmd = 0;
      const xtErr = Math.hypot(r.xt[0], r.xt[1]);
      const rel0 = scale(r.dir, -(DROP_DIST + xtErr));
      const Tapp = 2 * Math.sqrt((DROP_DIST + xtErr) / APPROACH_ACC);
      const rel1 = this.ctx.parkingPoint(r.target, this.ctx.jd + Tapp / 86400);
      this.approach = { target: r.target, rel0, rel1, T: Tapp, t: 0 };
      this.phase = 'approach';
      this.status = 'SUBLIGHT APPROACH';
      this.note('dropout' + r.to + Math.floor(r.T), `Drop-out ${(DROP_DIST / 1e9).toFixed(1)} million km from ${BODY[r.target].name}${xtErr > 1e6 ? ` (${(xtErr / 1e6).toFixed(0)} thousand km off the line)` : ''}. Conventional approach and orbit insertion: ${fmtDays(Tapp)}.`, 'good', false);
    }
  }

  private approachStep(dt: number) {
    const a = this.approach!;
    a.t += dt;
    const u = a.t / a.T;
    this.status = a.from
      ? `TRANSFER · ${BODY[a.target].name} · ${u < 0.5 ? 'accelerating' : 'braking'} · ${fmtDays(Math.max(0, a.T - a.t))}`
      : `SUBLIGHT APPROACH · ${BODY[a.target].name} · ${fmtDays(Math.max(0, a.T - a.t))}`;
    if (a.from && u >= 0.5 && !this.notes.has('turn' + a.target + Math.floor(a.T))) {
      this.notes.add('turn' + a.target + Math.floor(a.T));
      this.onSound('blast', 0.5);
    }
    if (a.t >= a.T) {
      this.phase = 'free';
      this.approach = null;
      this.route = null;
      this.ri = null;
      this.p.set(0, 0, 0); this.v.set(0, 0, 0); this.w.set(0, 0, 0);
      this.program = 'hold';
      this.ctx.arrive(a.target);
      if (a.target === 'earth') {
        this.away = false;
        this.mode = 'manual';
      } else this.mode = 'manual';
      this.status = `PARKING ORBIT · ${BODY[a.target].name}`;
      this.note('arrive' + a.target + Math.floor(this.t), `Orbit insertion complete: the Halcyon is in a ${(BODY[a.target].parkingAlt / 1000).toFixed(0)} km parking orbit round ${BODY[a.target].name}.`, 'good', false);
    }
  }

  /** the ship relative to the approach target (system axes) and its fractional progress */
  approachRel(jd: number): V3 { return this.approachRelOf(this.approach!, jd); }
  /** the ship relative to the target at time a.t of the leg (jd: the date at that time) */
  approachRelOf(a: Approach, jd: number): V3 {
    const u = clamp(a.t / a.T, 0, 1), h = u < 0.5 ? 2 * u * u : 1 - 2 * (1 - u) * (1 - u);
    let r: V3;
    if (a.from) {
      // blend of "riding with the world left" and "riding with the target"
      const dep = add(state(a.from, jd).r, a.rel0), arr = add(state(a.target, jd).r, a.rel1);
      r = sub(add(scale(dep, 1 - h), scale(arr, h)), state(a.target, jd).r);
    } else r = add(a.rel0, scale(sub(a.rel1, a.rel0), h));
    return a.bend ? add(r, scale(a.bend, 4 * h * (1 - h))) : r;
  }

  /** where the ship is in the system the zone draws now (in warp and on the approach) */
  sysPos(jd: number): { system: SystemId; r: V3; v: V3 } {
    if (this.phase === 'approach' && this.approach) {
      const a = this.approach, tb = state(a.target, jd);
      const rel = this.approachRel(jd);
      // velocity: a central difference along the path (10 s either side)
      const at = (dt: number) => { const b = { ...a, t: a.t + dt }; return add(state(a.target, jd + dt / 86400).r, this.approachRelOf(b, jd + dt / 86400)); };
      const pa = at(-10), pb = at(10);
      return { system: BODY[a.target].system, r: add(tb.r, rel), v: scale(sub(pb, pa), 1 / 20) };
    }
    const r = this.route!;
    const s = this.routeS(r, r.t);
    const p = add(r.r0, scale(r.dir, s));
    const vel = scale(r.dir, (this.routeSpeed(r, r.t) * r.D) / (r.T - RAMP_T));
    // half way the frame moves to the other system (same axes, origin 4.24 ly on)
    if (s > r.D / 2) return { system: r.to, r: sub(p, r.offset), v: vel };
    return { system: r.from, r: p, v: vel };
  }

  /** fraction of the crossing flown (for the displays and the visuals) */
  get progress() {
    const r = this.route;
    return r ? clamp(this.routeS(r, r.t) / r.D, 0, 1) : 0;
  }
  /** light-years still to go */
  get lyToGo() {
    const r = this.route;
    return r ? ((r.D - this.routeS(r, r.t)) + DROP_DIST) / LY : 0;
  }
  /** the bubble's speed now, fraction of cruise (the lens strength) */
  get warpSpeed() { return this.phase === 'warp' && this.route && !this.drop ? this.routeSpeed(this.route, this.route.t) : 0; }
  /** seconds to arrival in orbit (route + approach) */
  get eta() {
    if (this.phase === 'approach' && this.approach) return this.approach.T - this.approach.t;
    const r = this.route;
    if (!r) return 0;
    return Math.max(0, r.T - r.t) + 2 * Math.sqrt(DROP_DIST / APPROACH_ACC);
  }
  /** jump forward to time t of the cruise (hibernation): analytic, the route is a function of time */
  skipTo(t: number) {
    const r = this.route;
    if (!r || this.phase !== 'warp' || this.drop) return;
    r.t = clamp(Math.max(r.t, t), 0, r.T);
    if (this.mode === 'manual' && r.t >= r.exitWindow[0]) r.exitAsked = true;
  }

  // ------------------------------------------------------------------------------------------- the autopilot
  private autopilot(dt: number) {
    const c = this.ctx, S = HALCYON_SPEC;
    const rcsA = S.rcs / S.mass, mainA = S.main / S.mass;
    this.rot.set(0, 0, 0); this.trans.set(0, 0, 0); this.throttle = 0;
    let goal: THREE.Vector3 | null = null, vmax = 5, useMain = false, attQ: THREE.Quaternion | null = null;
    const cradle = new THREE.Vector3(), cq = new THREE.Quaternion();
    const hasCradle = c.cradle(cradle, cq);
    switch (this.program) {
      case 'clear': {
        // straight down out of the cradle (ventral, away from the platform above), then hold
        if (!hasCradle) { this.program = 'climb'; break; }
        const down = _e.set(0, -1, 0).applyQuaternion(cq);
        goal = cradle.clone().addScaledVector(down, 320);
        vmax = 3;
        attQ = cq;
        if (this.p.distanceTo(goal) < 8 && this.v.length() < 0.3) {
          this.note('cleared', 'Clear of the platform. Climbing to the staging waypoint.', 'info');
          this.program = this.mode === 'auto' ? 'climb' : 'hold';
          this.climb = 0;
          this.holdAt = null;
        }
        break;
      }
      case 'climb': {
        // a two-burn transfer to a circular staging orbit: raise the apoapsis, coast up, circularize there
        const o = this.orbit();
        const rs = c.Rb + this.stagingAlt * 1.08;
        const pro = c.dirToZone(unit(o.v), new THREE.Vector3(), this.tOff);
        const up = c.dirToZone(unit(o.r), new THREE.Vector3(), this.tOff);
        attQ = lookQuat(pro, up);
        this.steer(attQ);
        const bow = _w.copy(FWD).applyQuaternion(this.q);
        const aligned = bow.dot(pro) > 0.9995;
        const vr = dot(o.r, o.v) / norm(o.r);
        if (this.climb === 0) {
          this.note('climb', `Climb to staging: a ${((this.stagingAlt * 1.08) / 1000).toFixed(0)} km circular orbit above ${BODY[c.bodyId].name}, clear of traffic. Burn one: raise the apoapsis.`, 'info');
          if (o.ra < rs) { if (aligned) this.throttle = clamp((rs - o.ra) / 2e5, 0.05, 1); }
          else this.climb = 1;
        } else if (this.climb === 1) {
          // coast to the apoapsis
          if (vr <= 0 && norm(o.r) > rs * 0.97) { this.climb = 2; this.note('climb2', 'Apoapsis: burn two, circularize at the staging altitude.', 'info'); }
        } else {
          if (o.rp < rs * 0.985) { if (aligned) this.throttle = clamp((rs - o.rp) / 2e5, 0.05, 1); }
          else { this.program = 'stage'; this.climb = 0; this.note('staged', 'Staging orbit reached. Aligning the bow with the route; field preparation.', 'good'); }
        }
        return;
      }
      case 'stage': {
        // in the staging orbit: the bow on the route, the field charged; engage when the route clears the planet
        const d = c.dirToZone(this.routeDir(), new THREE.Vector3(), this.tOff);
        attQ = lookQuat(d, _w.set(0, 1, 0));
        this.steer(attQ);
        if (this.mode === 'auto') {
          this.hooks.reactorToFull();
          // the field is charged only once the route clears the planet (charging holds time to real speed)
          const clear = this.routeClear(1.2);
          if (!clear) { this.fieldCmd = 0; this.status = 'STAGING · waiting for the route to clear the planet'; }
          else if (this.hooks.reactorLevel() >= 0.95 && this.alignError() < 0.4) this.fieldCmd = 1;
          if (this.field >= 0.985 && this.stability > 0.9 && this.alignError() < 0.4 && !this.interlocks().length) this.engage();
        }
        return;
      }
      case 'hold':
        // near the reference orbit: station-keep; far from it the ship simply coasts with its attitude held
        if (this.p.length() < 50e3) { goal = this.holdAt ??= this.p.clone(); vmax = 1; } else return;
        break;
      case 'berth': {
        if (!hasCradle) { this.program = 'hold'; break; }
        const down = _e.set(0, -1, 0).applyQuaternion(cq);
        const pre = cradle.clone().addScaledVector(down, 350);
        const far = this.p.distanceTo(pre) > 50;
        const qe = 2 * Math.acos(clamp(Math.abs(this.q.dot(cq)), 0, 1)) * 57.3;
        attQ = cq;
        if (far && this.p.distanceTo(cradle) > 360) { goal = pre; vmax = this.p.distanceTo(pre) > 20000 ? 1500 : 25; useMain = this.p.distanceTo(pre) > 3000; }
        else { goal = qe < 1 ? cradle : pre; vmax = 0.6; }
        if (this.p.distanceTo(cradle) < 0.4 && this.v.length() < 0.15 && qe < 0.6) {
          this.phase = 'berthed';
          this.ri = null;
          this.program = 'none';
          this.mode = 'manual';
          this.field = 0; this.fieldCmd = 0;
          this.status = 'BERTHED · cradle clamps closed';
          this.onSound('clamp', 1);
          this.note('berthed' + Math.floor(this.t), 'Cradle capture: clamps A and B closed. The Halcyon is berthed at Meridian.', 'good', false);
          return;
        }
        break;
      }
      default: break;
    }
    if (!goal) return;
    // translation: a speed profile toward the goal, the natural acceleration cancelled
    const e = _e.copy(goal).sub(this.p), d = e.length();
    const aAvail = useMain ? mainA : rcsA;
    const vdes = d > 1e-3 ? e.multiplyScalar(Math.min(vmax, Math.sqrt(2 * aAvail * 0.5 * d)) / d) : e.set(0, 0, 0);
    const acmd = _v.copy(vdes).sub(this.v).multiplyScalar(0.6).sub(this.relAccel(this.p, this.v, _a));
    const am = acmd.length();
    // attitude: along the thrust for main-drive moves, else the commanded attitude (or held)
    let tq: THREE.Quaternion | null = attQ;
    if (useMain && am > rcsA * 1.5) tq = lookQuat(acmd.clone().normalize(), _w.set(0, 1, 0).applyQuaternion(this.q));
    if (tq) this.steer(tq);
    const bow = _w.copy(FWD).applyQuaternion(this.q);
    if (useMain && am > rcsA * 1.5 && bow.dot(acmd) / am > 0.995) this.throttle = clamp(am / mainA, 0, 1);
    // reaction control for the rest, in ship axes
    const rest = acmd.clone().addScaledVector(bow, -this.throttle * mainA).applyQuaternion(_q2.copy(this.q).invert());
    this.trans.set(clamp(rest.x / rcsA, -1, 1), clamp(rest.y / rcsA, -1, 1), clamp(-rest.z / rcsA, -1, 1));
  }

  /** transfer step of the climb (0 raise apoapsis, 1 coast, 2 circularize) and the station-keeping point */
  climb = 0;
  holdAt: THREE.Vector3 | null = null;

  /** the ship's orbit round the body: inertial state, apoapsis and periapsis radii */
  orbit() {
    const ins = this.ri ? { r: this.ri, v: this.vi } : this.ctx.toInertial(this.p, this.v);
    const el = stateToElements(ins.r, ins.v, this.ctx.GM);
    const a = el.a, e = el.e;
    return { r: ins.r, v: ins.v, ra: a > 0 ? a * (1 + e) : Infinity, rp: a * (1 - e), e, a };
  }

  /** the largest time compression the flight allows now */
  maxWarp() {
    switch (this.phase) {
      case 'berthed': return 1e9;
      case 'release': return 1;
      case 'free':
        // the field forming is watched in real time; a charged field held steady allows waiting at x100
        if (this.fieldCmd > 0 && Math.abs(this.fieldCmd - this.field) > 0.01) return 4;
        if (this.field > 0.01 || this.fieldCmd > 0) return 100;
        if (this.throttle > 0.01 || this.trans.lengthSq() > 1e-4) return this.program === 'climb' ? 50 : 4;
        if (this.program === 'berth' || this.program === 'clear') return this.p.length() < 5e3 ? 4 : 50;
        return 1000;
      case 'warp': {
        const r = this.route!;
        if (this.drop) return 4;
        return r.t < RAMP_T || r.t > r.T - RAMP_T * 1.5 ? 4 : 86400;
      }
      case 'approach': return 2000;
    }
  }

  /** PD attitude control toward a target attitude (zone frame) */
  private steer(target: THREE.Quaternion) {
    const qe = _q.copy(this.q).invert().multiply(target);
    if (qe.w < 0) { qe.x = -qe.x; qe.y = -qe.y; qe.z = -qe.z; qe.w = -qe.w; }
    const ax = _a.set(qe.x, qe.y, qe.z).multiplyScalar(2);
    const S = HALCYON_SPEC;
    for (let i = 0; i < 3; i++) {
      const e = i === 0 ? ax.x : i === 1 ? ax.y : ax.z;
      const w = i === 0 ? this.w.x : i === 1 ? this.w.y : this.w.z;
      const wdes = clamp(e * 0.25, -S.maxRate[i] * 0.9, S.maxRate[i] * 0.9);
      const u = clamp(((wdes - w) * S.inertia[i] * 1.2) / S.torque[i], -1, 1);
      if (i === 0) this.rot.x = u; else if (i === 1) this.rot.y = u; else this.rot.z = u;
    }
  }

  // ------------------------------------------------------------------------------------------- saves
  serialize() {
    return {
      phase: this.phase === 'release' ? 'berthed' : this.phase, mode: this.mode, program: this.program,
      p: this.p.toArray(), v: this.v.toArray(), q: this.q.toArray(), w: this.w.toArray(), assist: this.assist,
      field: this.field, target: this.target, wf: this.wf, route: this.route, approach: this.approach,
      stagePoint: this.stagePoint, away: this.away, drop: this.drop, ri: this.ri, vi: this.vi, climb: this.climb, survey: this.survey,
    };
  }
  deserialize(d: any) {
    if (!d) return;
    this.phase = d.phase ?? 'berthed';
    this.mode = d.mode ?? 'manual';
    this.program = d.program ?? 'none';
    this.p.fromArray(d.p ?? [0, 0, 0]); this.v.fromArray(d.v ?? [0, 0, 0]);
    this.q.fromArray(d.q ?? [0, 0, 0, 1]); this.w.fromArray(d.w ?? [0, 0, 0]);
    this.assist = d.assist ?? true;
    this.field = d.field ?? 0;
    this.fieldCmd = this.field;
    this.target = d.target ?? 'lyravia';
    this.wf = d.wf ?? 6;
    this.route = d.route ?? null;
    this.approach = d.approach ?? null;
    this.stagePoint = d.stagePoint ?? null;
    this.away = !!d.away;
    this.drop = !!d.drop;
    this.ri = d.ri ?? null;
    this.vi = d.vi ?? [0, 0, 0];
    this.climb = d.climb ?? 0;
    this.survey = d.survey ?? null;
  }
}

/** attitude whose bow (-Z) looks along dir with +Y as near to up as possible */
const _lz = new THREE.Vector3(), _lx = new THREE.Vector3(), _ly = new THREE.Vector3(), _lm = new THREE.Matrix4();
export function lookQuat(dir: THREE.Vector3, up: THREE.Vector3, out = new THREE.Quaternion()) {
  const z = _lz.copy(dir).normalize().negate();
  let x = _lx.crossVectors(up, z);
  if (x.lengthSq() < 1e-8) x = _lx.set(1, 0, 0).cross(z);
  x.normalize();
  const y = _ly.crossVectors(z, x).normalize();
  _lm.makeBasis(x, y, z);
  return out.setFromRotationMatrix(_lm);
}

export function fmtDays(s: number) {
  if (s < 120) return `${Math.max(0, s).toFixed(0)} s`;
  if (s < 7200) return `${(s / 60).toFixed(0)} min`;
  if (s < 172800) return `${(s / 3600).toFixed(1)} h`;
  return `${(s / 86400).toFixed(1)} days`;
}
void UP;
