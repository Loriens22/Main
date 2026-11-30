import type { CraftSpec } from '../vehicles/Spacecraft';
import { planDescent, type Perf, type SiteFn } from './Descent';
import type { BodyDef } from './Bodies';
import type { V3 } from './Kepler';
import { PLANET, type Site } from './Asterion';

/*
 * The WSV-1 Halcyon's four landing pods (Part 2 directive, sections 25-30): a persistent registry the ship can never
 * lose track of. Each pod has its identity, assigned bay slot, propellant and energy, maintenance condition,
 * occupants, hatch and gear state, the harnesses, where it is (in its bay, flying, landed: which world, which site)
 * and its docking state. One pod flies at a time in this version; the registry and its invariants allow several.
 */

export type PodState = 'bay' | 'sealing' | 'countdown' | 'launch' | 'descent' | 'landed' | 'ascent' | 'capture';

export interface PodRecord {
  /** 'POD 01' .. 'POD 04' */
  id: string;
  /** its own bay station (0..3); a pod may be recovered to another free station */
  slot: number;
  state: PodState;
  /** propellant (kg) and battery (0..1), maintenance condition (0..1) */
  fuel: number;
  energy: number;
  condition: number;
  /** who is aboard: 'player' and crew ids */
  occupants: string[];
  hatch: 'open' | 'closed' | 'locked';
  gear: 'down' | 'up';
  harness: boolean;
  /** the world it is on or flying to, the chosen site there */
  body: string | null;
  site: string | null;
  docked: boolean;
}

/** Performance: a 9.4-tonne pod with the same kind of fictional high-exhaust-velocity drive as the Ranger (needed to
 *  land on and climb back from a 1.1 g world with 3 t of propellant): four descent/ascent engines in the base,
 *  two small orbital manoeuvring nozzles at the rear, reaction control on the tube. */
export const POD_SPEC: CraftSpec = {
  name: 'Landing pod',
  dryMass: 6400,
  fuelMax: 3000,
  main: { thrust: 12000, isp: 4000 },
  lift: { thrust: 168000, isp: 4200 },
  rcs: { thrust: 1800, torque: [9000, 12000, 11000], isp: 230 },
  inertia: [1.4, 2.7, 2.8],
  dragArea: [8.5, 16, 15],
  liftSlope: 3,
};

/** how long an unseen automatic return takes from a recall on the bridge (s), and the share of full tanks it burns */
export const RECALL_S = 95;
const ASCENT_SHARE = 0.37;

/** the guided-flight model of a pod: belly-first capsule entry (L/D 0.3), the base engines for the burns */
export function podPerf(fuel = POD_SPEC.fuelMax): Perf {
  const s = POD_SPEC;
  const T = s.main.thrust + s.lift.thrust;
  const isp = T / (s.main.thrust / s.main.isp + s.lift.thrust / s.lift.isp);
  return { thrust: T * 0.92, ve: isp * 9.80665, dry: s.dryMass, fuel, cdA: 16, cdANose: 15, cdAEntry: 20, ld: 0.3 };
}

/**
 * The deorbit plan of a pod's automatic landing. A belly-first capsule (L/D 0.3) steers out only a few kilometres of
 * cross-range in the entry, so the deorbit burn carries a plane change that brings the site under the descent (its
 * cost is small on the pods' high-exhaust-velocity drive). It waits (up to two days, time-compressed) for a pass
 * within 60 km of the site, in daylight there if there is one; then takes the first daylight pass of the day within
 * 500 km; then any pass.
 */
export function planPodDescent(b: BodyDef, r: V3, v: V3, perf: Perf, sf: SiteFn, daylight?: (t: number) => boolean) {
  const km = (x: number) => (x * 1000) / b.R, days = (d: number) => d * 86400;
  const o = { lateral: true };
  return (daylight ? planDescent(b, r, v, perf, sf, { ...o, ok: daylight, maxCross: km(60), horizon: days(2) }) : null)
    ?? planDescent(b, r, v, perf, sf, { ...o, maxCross: km(60), horizon: days(2) })
    ?? (daylight ? planDescent(b, r, v, perf, sf, { ...o, ok: daylight, maxCross: km(500), horizon: days(1) }) : null)
    ?? planDescent(b, r, v, perf, sf, o);
}

export const POD_IDS = ['POD 01', 'POD 02', 'POD 03', 'POD 04'];

function fresh(i: number): PodRecord {
  return { id: POD_IDS[i], slot: i, state: 'bay', fuel: POD_SPEC.fuelMax, energy: 1, condition: 1, occupants: [], hatch: 'closed', gear: 'up', harness: false, body: null, site: null, docked: true };
}

export class PodRegistry {
  pods: PodRecord[] = POD_IDS.map((_, i) => fresh(i));
  /** the pod the player is in (or flying), if any */
  active: number | null = null;

  get(i: number) { return this.pods[i]; }
  /** pods away from their bays (the parent ship's orbit is held while any is) */
  away() { return this.pods.filter((p) => !p.docked || p.state !== 'bay').length; }
  /** a free station to recover a pod into: its own, else another empty one */
  slotFor(i: number) {
    const own = this.pods[i].slot;
    const taken = new Set(this.pods.filter((p, k) => k !== i && p.docked).map((p) => p.slot));
    if (!taken.has(own)) return own;
    for (let s = 0; s < 4; s++) if (!taken.has(s)) return s;
    return own;
  }
  /**
   * REPAIR NOW (fail-safe aid): hull, propellant and power restored. In its station any pod is serviced; away from it
   * only with Creative Mode's automatic repair (the documented physics mode does not mend hulls in the field).
   * Returns why it could not, or null.
   */
  repair(i: number, creativeRepair: boolean): string | null {
    const r = this.pods[i];
    if (!r.docked && !creativeRepair) return 'Repairs are done in the bay (or with Creative Mode\'s automatic repair).';
    r.condition = 1; r.fuel = POD_SPEC.fuelMax; r.energy = 1;
    return null;
  }
  /**
   * The emergency reserve RETURN TO STARSHIP draws on when a landed pod's tanks are too low for the climb (the pods
   * carry a sealed reserve for exactly this): the tanks are brought to 60 %, enough for the ascent and the capture.
   */
  emergencyReserve(i: number, unlimited: boolean) {
    const r = this.pods[i];
    if (!unlimited && r.fuel < POD_SPEC.fuelMax * 0.3) { r.fuel = POD_SPEC.fuelMax * 0.6; return true; }
    return false;
  }
  /** pods recalled from the bridge, on their way home (pod index -> seconds until the bay receives it) */
  recalls = new Map<number, number>();
  /**
   * RECALL POD (bridge command): a pod standing on the surface with nobody aboard climbs back on its automatic return
   * program (the same ascent and capture as a crewed return, flown unseen) and the bay receives it RECALL_S seconds
   * later. With low tanks it draws on its sealed reserve, as RETURN TO STARSHIP does. Returns why not, or null.
   */
  recall(i: number, unlimited: boolean): string | null {
    const r = this.pods[i];
    if (!r) return 'No such pod.';
    if (this.recalls.has(i)) return `${r.id} is already on its way back.`;
    if (r.state !== 'landed') return r.state === 'bay' ? `${r.id} is in its station.` : `${r.id} is in flight.`;
    if (r.occupants.includes('player')) return `You are aboard ${r.id}: use AUTOMATIC RETURN in the pod.`;
    this.emergencyReserve(i, unlimited);
    r.state = 'ascent'; r.hatch = 'locked'; r.gear = 'up';
    this.recalls.set(i, RECALL_S);
    return null;
  }
  /** advance the recalled pods: the ones reaching the ship now (their propellant spent on the climb) */
  tickRecalls(dt: number, unlimited: boolean): number[] {
    const done: number[] = [];
    for (const [i, t] of this.recalls) {
      if (t - dt > 0) { this.recalls.set(i, t - dt); continue; }
      this.recalls.delete(i);
      const r = this.pods[i];
      if (!unlimited) r.fuel = Math.max(0, r.fuel - POD_SPEC.fuelMax * ASCENT_SHARE);
      r.body = null;
      done.push(i);
    }
    return done;
  }
  /** the landing sites of a world, for the pods' navigation */
  sites(body: string): Site[] { return PLANET[body]?.sites ?? []; }

  /** the mission invariants (directive section 30), as a list of violations (empty: all hold) */
  check(): string[] {
    const out: string[] = [];
    if (this.pods.length !== 4) out.push(`${this.pods.length} pods (exactly four required)`);
    const ids = new Set(this.pods.map((p) => p.id));
    if (ids.size !== this.pods.length) out.push('pod identities are not unique');
    const slots = this.pods.filter((p) => p.docked).map((p) => p.slot);
    if (new Set(slots).size !== slots.length) out.push('two pods in one station');
    for (const p of this.pods) {
      if (p.hatch === 'open' && (p.state === 'descent' || p.state === 'ascent' || p.state === 'launch' || p.state === 'countdown' || p.state === 'capture')) out.push(`${p.id}: hatch open in flight`);
      if (p.fuel < 0 || p.fuel > POD_SPEC.fuelMax + 1e-6) out.push(`${p.id}: propellant out of range`);
    }
    return out;
  }

  serialize() { return { pods: this.pods.map((p) => ({ ...p, occupants: [...p.occupants] })), active: this.active }; }
  /** older saves have no pods: four fresh ones in their bays */
  deserialize(d: any) {
    const ok = d && Array.isArray(d.pods) && d.pods.length === 4;
    this.pods = POD_IDS.map((_, i) => ({ ...fresh(i), ...(ok ? d.pods[i] : {}) }));
    this.active = ok ? d.active ?? null : null;
    // a save made mid-launch or mid-capture resumes the pod safely in its station (the countdown is not resumed)
    for (const p of this.pods) {
      if (p.state === 'sealing' || p.state === 'countdown' || p.state === 'launch' || p.state === 'capture') { p.state = 'bay'; p.docked = true; p.body = null; }
    }
  }
}

export const pods = new PodRegistry();
