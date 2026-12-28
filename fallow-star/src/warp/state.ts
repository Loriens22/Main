/** what the expedition ship is doing right now: written by the drive, the helm and the crew, read by lamps, machines, screens and sounds */
export type Mood = 'off' | 'standby' | 'day' | 'night' | 'alert' | 'warp';
export type Phase = 'cold' | 'prep' | 'aim' | 'balance' | 'charge' | 'ready' | 'spool' | 'form' | 'cruise' | 'collapse' | 'cooling' | 'safe';
export interface Fault { id: string; name: string; room: string; sev: 1 | 2 | 3; text: string; fix: string; }
export const W = {
  t: 0, date: new Date(), mood: 'day' as Mood,
  /** reactor output 0..1, pumps, and heat in kelvin */ power: .32, pumps: .4, heat: 312, coolant: .97, water: .94, o2: .99, co2: .038, air: 101.3,
  /** energy in the ring capacitors 0..1, field strength of the two rings, how far they are out of step (radians), stability 0..1 */ charge: 0, ringF: 0, ringA: 0, slip: 0, stab: 1, field: 0, phase: 'cold' as Phase, note: '', scram: false, iso: false,
  /** shutters over the service openings of the machine, and over the gallery's windows: 0 shut, 1 open */ shut: 0, galF: 1, galA: 1, turret: 0,
  auto: true, /** light-years gone and to go, apparent rate in light-years per ship hour */ gone: 0, dist: 4.24, rate: 0, eta: 0, elapsed: 0,
  /** the stretch between two stars that is being crossed, or would be crossed next: from, to, light-years, share done, light-years to the Sun */ leg: { a: 'sol', b: 'asterion', ly: 4.24, k: 0, home: 0 },
  dest: 'lyravia', at: 'earth', from: 'sol', where: 'High Yard', berthed: true, /** the berth in Aurelia that is kept for her */ berth: '', orbit: null as null | { alt: number; v: number; P: number; a: number; inc: number; stable: number },
  v: 0, thr: 0, pitch: 0, roll: 0, yaw: 0, fuel: .98, err: 0, hdg: 0, /** the stick is in a hand, not in the computer's; near the yard: place, speed, slant and heading in its axes */ hand: false, moor: null as null | { p: number[]; v: number[]; a: number; yaw: number }, dock: null as any,
  pods: [0, 1, 2, 3].map(i => ({ n: i + 1, s: 'STOWED', at: 'bay', fuel: 1, health: 1, crew: 0, busy: false, /** landing place, what it is doing, how far along, seconds left, height, speed, door, gear */ site: '', phase: '', k: 0, left: 0, alt: 0, v: 0, vs: 0, door: 'shut', gear: 'up', air: 1, checks: [] as [string, number][] })), pod: -1, /** air in the pod bay: 1 full, 0 none */ bay: 1,
  faults: [] as Fault[], doors: { ext: 0, open: [] as string[] }, crew: [] as { name: string; task: string; room: string }[], log: [] as string[], say: '',
  /** High Yard, as its own displays see it */ yd: { arm: 1, gang: 1, clamp: 0, press: 1, outer: false, inner: false, lock: 'air in', kest: 'away' as 'away' | 'come' | 'deck', kp: [0, 0, 0] as number[], kv: 0, per: 'ahead' },
  sleep: null as null | { berth: number; wake: number; mode: string }, room: 'bridge', mission: '', site: '', science: {} as Record<string, any>, sample: '', dose: .11, tide: 0,
  /** star system we are in, and whatever is close by, in ship axes: filled in by the trip */ sys_: () => 'sol' as string, near_: () => [] as { n: string; x: number; z: number; c?: string }[],
};
export const say = (s: string) => { W.say = s; W.log.push(s); if (W.log.length > 80) W.log.shift(); };
