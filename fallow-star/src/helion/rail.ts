import { CIVIC, DECK_H, HIGH, N2, NH, TRACKS, BOUGH_STOPS } from './lines.ts';
import * as THREE from 'three';
import { DECKS, FIRST, frameOf, sectorAt } from './band.ts';
/** The Aurelia Maglev as numbers only: lines, stops, trains, doors and the clock of every departure. Nothing here draws, so that a test can run a whole day of it in a second.
 *  A train is where its law of motion says it is: jerk, acceleration and speed all stay under their limits, and it comes to rest exactly at the mark. */
export const FLOOR = 4600, DECK = 17.5, RUN = FLOOR - DECK, PITCH = 22.6, CARS = 4, TRACK = 3.55, HALF = PITCH * 1.5 + 14.6;
/** a journey of length D from rest to rest: seven stretches, each with constant jerk */
export class Leg {
  T: number; private p: { t: number; j: number; a: number; v: number; s: number }[] = []; top: number; D: number;
  constructor(D: number, V: number, A: number, J: number) { this.D = D;
    const ramp = (v: number) => { const tj = v < A * A / J ? Math.sqrt(v / J) : A / J, ta = v < A * A / J ? 0 : v / A - tj; return { tj, ta, d: v * (2 * tj + ta) / 2 }; }; let v = V; if (2 * ramp(V).d > D) { let a = 0, b = V; for (let i = 0; i < 60; i++) { v = (a + b) / 2; if (2 * ramp(v).d > D) b = v; else a = v; } v = a; } const r = ramp(v), tc = Math.max(0, (D - 2 * r.d) / v); this.top = v;
    let t = 0, a = 0, w = 0, s = 0; for (const [T, j] of [[r.tj, J], [r.ta, 0], [r.tj, -J], [tc, 0], [r.tj, -J], [r.ta, 0], [r.tj, J]] as [number, number][]) { this.p.push({ t, j, a, v: w, s }); s += w * T + a * T * T / 2 + j * T ** 3 / 6; w += a * T + j * T * T / 2; a += j * T; t += T; } this.T = t;
  }
  at(t: number, o: { s: number; v: number; a: number }) { if (t <= 0) { o.s = o.v = o.a = 0; return o; } if (t >= this.T) { o.s = this.D; o.v = o.a = 0; return o; } let q = this.p[0]; for (const e of this.p) { if (e.t > t) break; q = e; } const x = t - q.t; o.a = q.a + q.j * x; o.v = Math.max(0, q.v + q.a * x + q.j * x * x / 2); o.s = q.s + q.v * x + q.a * x * x / 2 + q.j * x ** 3 / 6; return o; }
}
const N0 = { s: 0, v: 0, a: 0 };
export interface Stop { /** the station */ id: string; /** place of the middle of the train, in the sense of the outward track */ s: number; /** the platform lies to the right of the outward way (1) or to the left */ side?: 1 | -1 }
export interface LineDef { id: string; name: string; color: string; len: number; stops: Stop[]; v: number; a: number; j: number; /** trains each way */ n: number; /** a line with two ends: trains go there and back on it without turning, and change to the other rail behind each end. Its track, see lines.ts */ shuttle?: string }
/** seconds: doors open, standing, the warning, doors shut */ export const OPEN = 1.7, STAND = 21, WARN = 2.6, SHUT = 2.0, REST = .7, HOLD = OPEN + STAND + WARN + SHUT + REST;
export type Phase = 'open' | 'stand' | 'warn' | 'shut' | 'hold' | 'run';
export class Train {
  /** the last stop it was at */ i = 0; ph: Phase = 'stand'; t = 0; /** doors 0 shut .. 1 open */ k = 1; m = { s: 0, v: 0, a: 0 }; /** 1: to the timetable; less: held back, because the platform ahead is not free yet */ rate = 1; /** seconds behind the timetable; made good by shorter stops */ late = 0; /** how often the doors have found somebody in the way */ tries = 0; extra = 0; /** people aboard, for the boards */ load = 0; /** kept standing or hurried on by somebody with the right to */ order: '' | 'stay' | 'go' = '';
  id: string; line: Line; dir: 1 | -1; n: number;
  constructor(id: string, line: Line, dir: 1 | -1, n: number) { this.id = id; this.line = line; this.dir = dir; this.n = n; }
  get stop() { return this.line.way(this.dir)[this.i]; } get next() { const w = this.line.way(this.dir); return w[(this.i + 1) % w.length]; }
  /** the platform it stands at or has left: 1 to the right of the outward way */ get side(): 1 | -1 { return this.stop.side ?? this.dir; } /** does it run outward now, or set out that way next */ get out() { return this.line.shuttle ? this.i < this.line.ends[1] : this.dir > 0; }
  /** along its own way, metres from the start of the line */ get s() { return this.stop.s + this.m.s; } get at() { return this.ph !== 'run'; } get leg() { return this.line.legs[this.dir > 0 ? 0 : 1][this.i]; }
  /** seconds until it stands at the next stop */ get left() { return this.ph === 'run' ? Math.max(this.leg.T - this.t, this.rate < .995 ? this.free + 17 : 0) : this.wait + this.leg.T; } /** seconds until whoever stands in front has cleared the next platform */ free = 0;
  get haste() { return this.extra < 0 ? 0 : Math.min(this.late, 9); }
  /** seconds until it leaves */ get wait() { const p = this.ph; return p === 'open' ? HOLD - this.t + this.extra - this.haste : p === 'stand' ? Math.max(0, HOLD - OPEN - this.t + this.extra - this.haste) : p === 'warn' ? WARN + SHUT + REST - this.t : p === 'shut' ? SHUT + REST - this.t : Math.max(0, REST - this.t); }
}
export class Line implements LineDef {
  id: string; name: string; color: string; len: number; stops: Stop[]; v: number; a: number; j: number; n: number; shuttle?: string; /** of a line with two ends: the numbers of its last stops in the round */ ends: [number, number] = [-1, -1]; /** from end to end */ D = 0; private back: Stop[]; legs: [Leg[], Leg[]]; trains: Train[] = []; /** once round, seconds */ round: number;
  constructor(d: LineDef) { ({ id: this.id, name: this.name, color: this.color, len: this.len, stops: this.stops, v: this.v, a: this.a, j: this.j, n: this.n, shuttle: this.shuttle } = d); if (d.shuttle) { /* there and back is one round: every stop between the ends comes twice, once on each side */ const N = d.stops.length, D = this.D = d.stops[N - 1].s; this.ends = [0, N - 1]; this.len = 2 * D; this.stops = [...d.stops.map((q, i) => ({ id: q.id, s: q.s, side: (i ? 1 : -1) as 1 | -1 })), ...d.stops.slice(1, -1).reverse().map(q => ({ id: q.id, s: 2 * D - q.s, side: -1 as const }))]; d = { ...d, stops: this.stops, len: 2 * D }; } this.back = d.shuttle ? this.stops : [...d.stops].reverse().map(q => ({ id: q.id, s: d.len - q.s })); const L = (w: Stop[]) => w.map((q, i) => { const D = (w[(i + 1) % w.length].s - q.s + d.len) % d.len || d.len; return new Leg(D, d.v, d.a, d.j); }); this.legs = [L(this.stops), L(this.back)]; this.round = this.legs[0].reduce((a, l) => a + l.T + HOLD, 0); for (const dir of (d.shuttle ? [1] : [1, -1]) as (1 | -1)[]) for (let k = 0; k < d.n; k++) this.trains.push(new Train(`${d.id}-${d.shuttle ? k + 1 : dir > 0 ? 1 + k * 2 : 2 + k * 2}`.replace(/-(\d)$/, '-0$1'), this, dir, k)); }
  way(dir: 1 | -1) { return dir > 0 ? this.stops : this.back; }
  /** of a line with two ends: metres along its track, from a place in the round */ u(s: number) { s = ((s % this.len) + this.len) % this.len; const t = TRACKS[this.shuttle!]; return t.u0 + (s <= this.D ? s : 2 * this.D - s); }
  /** everybody where the timetable wants them at the time t: evenly spread over the round */
  seed(t: number) { for (const q of this.trains) { let x = ((t + this.round * q.n / this.n + (q.dir < 0 ? this.round / this.n * .5 : 0)) % this.round + this.round) % this.round; const L = this.legs[q.dir > 0 ? 0 : 1]; q.i = 0; for (; ;) { const T = HOLD + L[q.i].T; if (x < T) break; x -= T; q.i = (q.i + 1) % L.length; } q.tries = q.extra = 0; q.rate = 1; q.order = ''; q.m.s = q.m.v = q.m.a = 0; if (x >= HOLD) { q.ph = 'run'; q.t = x - HOLD; q.k = 0; q.leg.at(q.t, q.m); } else if (x < OPEN) { q.ph = 'open'; q.t = x; q.k = x / OPEN; } else if (x < OPEN + STAND) { q.ph = 'stand'; q.t = x - OPEN; q.k = 1; } else if (x < OPEN + STAND + WARN) { q.ph = 'warn'; q.t = x - OPEN - STAND; q.k = 1; } else if (x < HOLD - REST) { q.ph = 'shut'; q.t = x - OPEN - STAND - WARN; q.k = 1 - q.t / SHUT; } else { q.ph = 'hold'; q.t = x - HOLD + REST; q.k = 0; } q.late = 0; q.load = this.crowd(q); } }
  /** how many travel on it: a slow tide, never empty, never more than there are places */
  crowd(q: Train) { const h = Math.sin(q.n * 12.9898 + q.i * 4.1 + (q.dir > 0 ? 1 : 2.2)) * 43758.5453; return Math.round(18 + (h - Math.floor(h)) * 74); }
  /** the train in front, on the same way */
  ahead(q: Train) { let best: Train | null = null, bd = 1e9; for (const o of this.trains) if (o !== q && o.dir === q.dir) { const d = ((o.s - q.s) % this.len + this.len) % this.len; if (d < bd) { bd = d; best = o; } } return { o: best, d: bd }; }
  /** seconds until the platform `q` is bound for will be free again: 0 if nobody is in the way */
  busy(q: Train) { const { o } = this.ahead(q); if (!o) return 0; const N = this.way(q.dir).length, nx = (q.i + 1) % N, GONE = nx === this.ends[0] || nx === this.ends[1] ? 31 : 12.5; /* behind the last stop everybody has to cross over first */ if (o.i === q.i && o.ph === 'run') return o.left + HOLD + GONE; if (o.i === nx) return o.at ? o.wait + GONE : Math.max(0, GONE - o.t); return 0; }
  /** may it leave: only if whoever is in front will be gone from the next platform before it gets there */
  clear(q: Train) { return this.busy(q) + 17 < q.leg.T; }
  /** on the way: slow down in time, and wait outside if it must */
  regulate(q: Train, h: number) { const f = q.free = this.busy(q), L = q.leg.T - q.t, room = L - 17, v = q.leg.at(q.t, N0).v; let want = f <= 0 ? 1 : room <= 0 ? 0 : Math.min(1, room / f);
    /* and never nearer to the train in front than it takes to stop */ const { o, d } = this.ahead(q); if (o && o.i === q.i && o.ph === 'run' && v > .5) want = Math.min(want, Math.sqrt(o.m.v * o.m.v + 2 * 1.1 * Math.max(0, d - 2 * HALF - 35)) / v); const e = want - q.rate, V = h / Math.max(v, 5), slow = Math.max(.5, 2.3 + Math.min(0, N0.a) * q.rate * q.rate) * V; q.rate = Math.max(0, Math.min(1, q.rate + Math.max(-slow, Math.min(V, e)))); }
}
export interface Hop { line: string; from: string; to: string; side: 1 | -1; stops: number; t: number }
export class Rail {
  lines: Line[]; by = new Map<string, Line>(); /** is somebody standing in the doors of this train */ inDoor: ((q: Train) => boolean) | null = null; say: ((q: Train, what: 'open' | 'opened' | 'warn' | 'shut' | 'closed' | 'go' | 'near' | 'stop' | 'blocked') => void) | null = null;
  constructor(d: LineDef[]) { this.lines = d.map(l => new Line(l)); for (const l of this.lines) this.by.set(l.id, l); }
  seed(t: number) { for (const l of this.lines) l.seed(t); }
  *all() { for (const l of this.lines) yield* l.trains; }
  step(dt: number) { if (dt <= 0) return; if (dt > 60) { for (const l of this.lines) for (const q of l.trains) void q; } for (let x = dt; x > 1e-9;) { const h = Math.min(x, .25); x -= h; for (const l of this.lines) for (const q of l.trains) this.one(l, q, h); } }
  private one(l: Line, q: Train, h: number) {
    if (q.ph === 'run') { l.regulate(q, h); q.late += h * (1 - q.rate); h *= q.rate; } q.t += h; const S = (w: Parameters<NonNullable<Rail['say']>>[1]) => this.say?.(q, w); switch (q.ph) {
      case 'open': q.k = Math.min(1, q.k + h / OPEN); if (q.k >= 1) { q.ph = 'stand'; q.t = 0; S('opened'); } break;
      case 'stand': if (q.order === 'go' || q.order !== 'stay' && q.t >= STAND + q.extra - q.haste) { q.late -= q.haste; q.ph = 'warn'; q.t = 0; q.order = ''; S('warn'); } break;
      case 'warn': if (q.t >= WARN) { q.ph = 'shut'; q.t = 0; S('shut'); } break;
      case 'shut': if (q.k > .12 && this.inDoor?.(q)) { /* nobody is squeezed: open again, wait a little, try again */ q.ph = 'open'; q.t = 0; q.tries++; q.extra = -STAND + 4; q.late += OPEN + 4 + WARN + SHUT; S('blocked'); break; } q.k = Math.max(0, q.k - h / SHUT); if (q.k <= 0) { q.ph = 'hold'; q.t = 0; S('closed'); } break;
      case 'hold': if (q.order === 'stay') break; if (q.t > REST + 1e-9) q.late += h; if (q.t > REST - 1e-9 && l.clear(q)) { q.ph = 'run'; q.t = 0; q.tries = q.extra = 0; S('go'); } break;
      case 'run': { const L = q.leg, was = L.T - q.t + h; L.at(q.t, q.m); q.m.v *= q.rate; q.m.a *= q.rate * q.rate; if (was > 14 && L.T - q.t <= 14) S('near'); if (q.t >= L.T) { q.i = (q.i + 1) % l.way(q.dir).length; q.m.s = q.m.v = q.m.a = 0; q.ph = 'open'; q.t = 0; q.k = 0; q.load = l.crowd(q); S('stop'); S('open'); } }
    }
  }
  /** the next trains at a station: line, way, seconds until it stands there (0: it is there), seconds until it leaves */
  board(st: string, n = 6, line?: string, side?: 1 | -1) {
    const R: { q: Train; in: number; out: number; to: string; via: string[]; side: 1 | -1 }[] = []; for (const l of this.lines) { if (line && l.id !== line) continue; for (const q of l.trains) { const w = l.way(q.dir), L = l.legs[q.dir > 0 ? 0 : 1], N = w.length, sd = (i: number) => w[i].side ?? q.dir, fits = (i: number) => w[i].id === st && (!side || sd(i) === side); if (q.at && fits(q.i)) { R.push({ q, in: 0, out: q.wait, side: sd(q.i), ...this.whither(l, q.dir, q.i) }); } let e = q.left, i = (q.i + 1) % N; for (let k = 0; k < N; k++) { if (fits(i)) { R.push({ q, in: e, out: e + HOLD, side: sd(i), ...this.whither(l, q.dir, i) }); if (!l.shuttle || side) break; } e += HOLD + L[i].T; i = (i + 1) % N; } } } return R.sort((a, b) => a.in - b.in || a.out - b.out).slice(0, n);
  }
  /** where a train goes from the stop i of its round, and by way of what */
  whither(l: Line, dir: 1 | -1, i: number) { const w = l.way(dir), N = w.length; if (l.shuttle) { const e = i < l.ends[1] ? l.ends[1] : N, L: string[] = []; for (let k = i + 1; k < e; k++) L.push(w[k].id); return { to: w[e % N].id, via: L }; } const via = [1, 2, 3].map(k => w[(i + k) % N].id); return { to: via[2], via: via.slice(0, 2) }; }
  /** seconds until somebody aboard of q, or standing by it, is at a station; 1e9: it does not go there */
  until(q: Train, id: string) { let t = q.at ? q.wait : 0, i = q.i; const w = q.line.way(q.dir), L = q.line.legs[q.dir > 0 ? 0 : 1], N = w.length; if (q.at && w[i].id === id) return 0; for (let k = 0; k < N; k++) { t += q.ph === 'run' && !k ? q.left : L[i].T; i = (i + 1) % N; if (w[i].id === id) return t; t += HOLD; } return 1e9; }
  /** from one stop to another on the same line, the shorter way: side of the platform, stops, seconds on the way */
  hop(line: string, a: string, b: string): Hop | null { const k = line + a + b, had = this.hops.get(k); if (had !== undefined) return had; const l = this.by.get(line)!; let best: Hop | null = null; for (const dir of l.shuttle ? [1] as const : [1, -1] as const) { const w = l.way(dir), N = w.length, L = l.legs[dir > 0 ? 0 : 1]; for (let i = 0; i < N; i++) if (w[i].id === a) { let t = 0, m = 0; for (let j = i; m < N; j = (j + 1) % N) { if (w[j].id === b && m) { if (!best || t < best.t) best = { line, from: a, to: b, side: w[i].side ?? dir, stops: m, t }; break; } if (m && w[j].id === a) break; t += L[j].T + (m ? HOLD : 0); m++; } } } this.hops.set(k, best); return best; } private hops = new Map<string, Hop | null>();
  /** the quickest way through the whole network, with changes: a line after another */
  route(a: string, b: string): Hop[] { const k = a + '>' + b, had = this.ways.get(k); if (had) return had; const T = new Map<string, { t: number; r: Hop[] }>([[a, { t: 0, r: [] }]]), done = new Set<string>(); for (; ;) { let c = '', ct = 1e18; for (const [n, e] of T) if (!done.has(n) && e.t < ct) { ct = e.t; c = n; } if (!c || c === b) break; done.add(c); const e = T.get(c)!; for (const l of this.lines) if (l.stops.some(q => q.id === c)) for (const q of l.stops) { const h = q.id === c ? null : this.hop(l.id, c, q.id); if (!h) continue; const t = e.t + h.t + l.round / l.trains.length / (l.shuttle ? 1 : 1) * .5 + 75; if (!T.has(q.id) || t < T.get(q.id)!.t) T.set(q.id, { t, r: [...e.r, h] }); } } const r = T.get(b)?.r || []; this.ways.set(k, r); return r; } private ways = new Map<string, Hop[]>();
  save() { return this.lines.map(l => l.trains.map(q => [q.i, 'open,stand,warn,shut,hold,run'.split(',').indexOf(q.ph), +q.t.toFixed(2), +q.k.toFixed(2), +q.rate.toFixed(3)])); }
  load(o: any, t: number) { this.seed(t); if (!Array.isArray(o)) return; this.lines.forEach((l, a) => l.trains.forEach((q, b) => { const r = o[a]?.[b]; if (!r || r[0] >= l.stops.length) return; q.i = r[0]; q.ph = (['open', 'stand', 'warn', 'shut', 'hold', 'run'] as Phase[])[r[1]] || 'stand'; q.t = +r[2] || 0; q.k = +r[3] || 0; q.rate = r[4] ?? 1; q.m.s = q.m.v = q.m.a = 0; if (q.ph === 'run') q.leg.at(q.t, q.m); })); }
}
const A1 = Math.PI / 180, M1 = 2 * Math.PI * RUN;
/** where the stations are: band (0 girdle, 1 bough), sector */
export interface Station { id: string; name: string; short: string; /** ground: 0 the Girdle, 1 the Bough, 2 the decks */ w: 0 | 1 | 2; s: number; roof: 'A' | 'B' | 'C'; lines: string[]; near: string }
export const STATIONS: Station[] = [
  { id: 'arrival', name: 'Arrival Commons', short: 'Arrival', w: 0, s: 0, roof: 'A', lines: ['M1', 'M2'], near: 'Port of Aurelia, berth AUR-B07, visitor desk, First Cup' },
  { id: 'exchange', name: 'Orbital Exchange', short: 'Exchange', w: 0, s: 50, roof: 'B', lines: ['M1'], near: 'Exchange Tower, sunken pools, Long Meridian' },
  { id: 'canal', name: 'Canal Gardens', short: 'Canal', w: 0, s: 100, roof: 'C', lines: ['M1'], near: 'The Long Water, round court house, Low Water' },
  { id: 'helix', name: 'Helix Central', short: 'Helix', w: 0, s: 150, roof: 'B', lines: ['M1', 'M2', 'M3'], near: 'The great hall under the blades, control room' },
  { id: 'homes', name: 'Residential Arc', short: 'Homes', w: 0, s: 200, roof: 'C', lines: ['M1', 'M2'], near: 'Courts, clinic, grocery, common rooms' },
  { id: 'civic', name: 'Civic and Energy Quarter', short: 'Civic', w: 0, s: CIVIC, roof: 'A', lines: ['M1', 'M3'], near: 'Civic Hall, control gallery of the power net, museum' },
  { id: 'orchard', name: 'Orchard Walk', short: 'Orchard', w: 1, s: BOUGH_STOPS.orchard, roof: 'C', lines: ['M2'], near: 'Fruit gardens on the Bough, the high rim, workshops' },
  { id: 'prism', name: 'Prism Galleria', short: 'Prism', w: 1, s: BOUGH_STOPS.prism, roof: 'A', lines: ['M2'], near: 'Nine shops, the food court, the Skylight' },
  { id: 'verdure', name: 'Verdure Terraces', short: 'Verdure', w: 1, s: BOUGH_STOPS.verdure, roof: 'B', lines: ['M2'], near: 'The Long Glasshouse, the Open School, lunch among the leaves' },
  { id: 'watch', name: 'Energy Observation', short: 'Watch', w: 2, s: DECKS[0].s, roof: 'A', lines: ['M3'], near: 'The gallery of the power net, telescopes, Perihelion' },
  { id: 'axis', name: 'Axis Transfer Hub', short: 'Axis', w: 2, s: DECKS[1].s, roof: 'A', lines: ['M3'], near: 'The Float Court, where you weigh a seventh, and the Still Lounge' },
  { id: 'garden', name: 'Upper Gardens', short: 'Gardens', w: 2, s: DECKS[2].s, roof: 'C', lines: ['M3'], near: 'Lily water, rose walk, Slow Leaf tea house' }];
export const STN = Object.fromEntries(STATIONS.map(s => [s.id, s])) as Record<string, Station>;
/** all lines; the stops of those with two ends are measured from the first of them */
const ends = (id: string) => { const t = TRACKS[id]; return t.halts.map(h => ({ id: h.id, s: h.u - t.u0 })); };
export const LINES: LineDef[] = [{ id: 'M1', name: 'Equatorial Express', color: '#3aa0dc', len: M1, v: 140, a: 2.0, j: 1.0, n: 9, stops: STATIONS.filter(s => !s.w).sort((a, b) => a.s - b.s).map(s => ({ id: s.id, s: (s.s + .5) * 1.2 * A1 * RUN })) },
  { id: 'M2', name: 'Terrace Connector', color: '#58b368', len: 0, v: 95, a: 1.5, j: .8, n: 7, stops: ends('M2'), shuttle: 'M2' }, { id: 'M3', name: 'Axis Link', color: '#e0913a', len: 0, v: 62, a: 1.2, j: .7, n: 5, stops: ends('M3'), shuttle: 'M3' }];
/** A PAIR OF PLATFORMS with the track of one line between them. The sides of a kit: its own y points away from the port */
export interface Plat { /** the building it stands in: the station, or station and line where that has a house of its own */ site: string; st: string; line: string; w: 0 | 1 | 2; s: number; n: number; /** of the platforms over the ground */ h: number; /** 1: outward is spinwards here, the way the kits count */ flip: 1 | -1; /** the number of the first of the two */ no: number }
export const PLATS: Plat[] = STATIONS.flatMap(st => st.lines.map((line, k): Plat => { if (line === 'M1') return { site: st.id, st: st.id, line, w: 0, s: st.s, n: 0, h: DECK_H, flip: 1, no: 1 }; const t = TRACKS[line], h = t.halts.find(e => e.id === st.id)!, own = st.id === 'helix', m = sectorAt(st.w, st.s)!.elements, i = Math.min(t.n - 1, Math.round(h.u / 4)) * 3, dot = t.T[i] * m[0] + t.T[i + 1] * m[1] + t.T[i + 2] * m[2]; return { site: own || st.w ? st.id : st.id + '.' + line, st: st.id, line, w: st.w, s: st.s, n: own ? (line === 'M2' ? NH : -NH) : st.w ? 0 : st.id === 'homes' ? N2 : -N2, h: own ? HIGH : DECK_H, flip: dot > 0 ? 1 : -1, no: 1 + k * 2 }; }));
/** THE HOUSES of the stations: a frame each, and who stops in them. Those of Helix Central and on the decks are built into something greater */
export interface Haus { id: string; st: string; w: 0 | 1 | 2; s: number; /** the sector in the count of all grounds */ g: number; n: number; roof: 'A' | 'B' | 'C'; own: boolean; plats: Plat[] }
export const HOUSES: Haus[] = [...new Set(PLATS.map(p => p.site))].map(id => { const L = PLATS.filter(p => p.site === id), p = L[0], st = STN[p.st], own = st.id === 'helix' || st.w === 2; return { id, st: st.id, w: st.w, s: st.s, g: FIRST[st.w] + st.s, n: own ? 0 : p.n, roof: ({ 'arrival.M2': 'C', 'homes.M2': 'A', 'civic.M3': 'B' } as Record<string, 'A' | 'B' | 'C'>)[id] || st.roof, own, plats: L }; });
/** the frame of a house */ export const houseAt = (h: Haus) => h.n ? frameOf(h.g).clone().multiply(new THREE.Matrix4().makeTranslation(0, 0, h.n)) : frameOf(h.g).clone();
/** which pair of platforms a place in a house belongs to: y across as the kits count it, z above its floor */ export const platAt = (id: string, y: number, z: number): Plat => { const L = platsOf(id); if (L.length < 2) return L[0]; const up = L.filter(p => p.h > 26 === z > 26); return up.reduce((a, b) => Math.abs(y + b.n) < Math.abs(y + a.n) ? b : a, up[0] || L[0]); };
/** one line for everybody who waits on one side of a pair */ export const qkey = (st: string, line: string, lane: number) => `${st}|${line}|${lane > 0 ? 1 : -1}`;
/** the platforms of a building */ export const platsOf = (site: string) => PLATS.filter(p => p.site === site);
/** the side of a train's outward way on which the platform at the kit's side y (its sign) lies */ export const laneOf = (p: Plat, y: number): 1 | -1 => (y * p.flip < 0 ? 1 : -1);
/** the number over a platform, from the side of the outward way it lies on. At the end of a line only one of the two is served, and that is the first */
export const numberOf = (p: Plat, lane: 1 | -1) => { const L = LINES.find(l => l.id === p.line)!; if (!L.shuttle) return lane > 0 ? 1 : 2; const e = TRACKS[p.line].halts, first = e[0].id === p.st; return p.no + (first === lane < 0 ? 0 : 1); };
/** does any train ever call there */ export const served = (p: Plat, lane: 1 | -1) => { const L = LINES.find(l => l.id === p.line)!; if (!L.shuttle) return true; const e = TRACKS[p.line].halts; return e[0].id === p.st ? lane < 0 : e[e.length - 1].id === p.st ? lane > 0 : true; };
