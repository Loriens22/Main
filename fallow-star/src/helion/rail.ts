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
export interface Stop { /** the station */ id: string; /** place of the middle of the train, in the sense of the outward track */ s: number }
export interface LineDef { id: string; name: string; color: string; len: number; stops: Stop[]; v: number; a: number; j: number; /** trains each way */ n: number }
/** seconds: doors open, standing, the warning, doors shut */ export const OPEN = 1.7, STAND = 21, WARN = 2.6, SHUT = 2.0, REST = .7, HOLD = OPEN + STAND + WARN + SHUT + REST;
export type Phase = 'open' | 'stand' | 'warn' | 'shut' | 'hold' | 'run';
export class Train {
  /** the last stop it was at */ i = 0; ph: Phase = 'stand'; t = 0; /** doors 0 shut .. 1 open */ k = 1; m = { s: 0, v: 0, a: 0 }; /** 1: to the timetable; less: held back, because the platform ahead is not free yet */ rate = 1; /** seconds behind the timetable; made good by shorter stops */ late = 0; /** how often the doors have found somebody in the way */ tries = 0; extra = 0; /** people aboard, for the boards */ load = 0; /** kept standing or hurried on by somebody with the right to */ order: '' | 'stay' | 'go' = '';
  id: string; line: Line; dir: 1 | -1; n: number;
  constructor(id: string, line: Line, dir: 1 | -1, n: number) { this.id = id; this.line = line; this.dir = dir; this.n = n; }
  get stop() { return this.line.way(this.dir)[this.i]; } get next() { const w = this.line.way(this.dir); return w[(this.i + 1) % w.length]; }
  /** along its own way, metres from the start of the line */ get s() { return this.stop.s + this.m.s; } get at() { return this.ph !== 'run'; } get leg() { return this.line.legs[this.dir > 0 ? 0 : 1][this.i]; }
  /** seconds until it stands at the next stop */ get left() { return this.ph === 'run' ? Math.max(this.leg.T - this.t, this.rate < .995 ? this.free + 17 : 0) : this.wait + this.leg.T; } /** seconds until whoever stands in front has cleared the next platform */ free = 0;
  get haste() { return this.extra < 0 ? 0 : Math.min(this.late, 9); }
  /** seconds until it leaves */ get wait() { const p = this.ph; return p === 'open' ? HOLD - this.t + this.extra - this.haste : p === 'stand' ? Math.max(0, HOLD - OPEN - this.t + this.extra - this.haste) : p === 'warn' ? WARN + SHUT + REST - this.t : p === 'shut' ? SHUT + REST - this.t : Math.max(0, REST - this.t); }
}
export class Line implements LineDef {
  id: string; name: string; color: string; len: number; stops: Stop[]; v: number; a: number; j: number; n: number; private back: Stop[]; legs: [Leg[], Leg[]]; trains: Train[] = []; /** once round, seconds */ round: number;
  constructor(d: LineDef) { ({ id: this.id, name: this.name, color: this.color, len: this.len, stops: this.stops, v: this.v, a: this.a, j: this.j, n: this.n } = d); this.back = [...d.stops].reverse().map(q => ({ id: q.id, s: d.len - q.s })); const L = (w: Stop[]) => w.map((q, i) => { const D = (w[(i + 1) % w.length].s - q.s + d.len) % d.len || d.len; return new Leg(D, d.v, d.a, d.j); }); this.legs = [L(this.stops), L(this.back)]; this.round = this.legs[0].reduce((a, l) => a + l.T + HOLD, 0); for (const dir of [1, -1] as const) for (let k = 0; k < d.n; k++) this.trains.push(new Train(`${d.id}-${dir > 0 ? 1 + k * 2 : 2 + k * 2}`.replace(/-(\d)$/, '-0$1'), this, dir, k)); }
  way(dir: 1 | -1) { return dir > 0 ? this.stops : this.back; }
  /** everybody where the timetable wants them at the time t: evenly spread over the round */
  seed(t: number) { for (const q of this.trains) { let x = ((t + this.round * q.n / this.n + (q.dir < 0 ? this.round / this.n * .5 : 0)) % this.round + this.round) % this.round; const L = this.legs[q.dir > 0 ? 0 : 1]; q.i = 0; for (; ;) { const T = HOLD + L[q.i].T; if (x < T) break; x -= T; q.i = (q.i + 1) % L.length; } q.tries = q.extra = 0; q.rate = 1; q.order = ''; q.m.s = q.m.v = q.m.a = 0; if (x >= HOLD) { q.ph = 'run'; q.t = x - HOLD; q.k = 0; q.leg.at(q.t, q.m); } else if (x < OPEN) { q.ph = 'open'; q.t = x; q.k = x / OPEN; } else if (x < OPEN + STAND) { q.ph = 'stand'; q.t = x - OPEN; q.k = 1; } else if (x < OPEN + STAND + WARN) { q.ph = 'warn'; q.t = x - OPEN - STAND; q.k = 1; } else if (x < HOLD - REST) { q.ph = 'shut'; q.t = x - OPEN - STAND - WARN; q.k = 1 - q.t / SHUT; } else { q.ph = 'hold'; q.t = x - HOLD + REST; q.k = 0; } q.late = 0; q.load = this.crowd(q); } }
  /** how many travel on it: a slow tide, never empty, never more than there are places */
  crowd(q: Train) { const h = Math.sin(q.n * 12.9898 + q.i * 4.1 + (q.dir > 0 ? 1 : 2.2)) * 43758.5453; return Math.round(18 + (h - Math.floor(h)) * 74); }
  /** the train in front, on the same way */
  ahead(q: Train) { let best: Train | null = null, bd = 1e9; for (const o of this.trains) if (o !== q && o.dir === q.dir) { const d = ((o.s - q.s) % this.len + this.len) % this.len; if (d < bd) { bd = d; best = o; } } return { o: best, d: bd }; }
  /** seconds until the platform `q` is bound for will be free again: 0 if nobody is in the way */
  busy(q: Train) { const { o } = this.ahead(q); if (!o) return 0; const N = this.way(q.dir).length, nx = (q.i + 1) % N, GONE = 12.5; if (o.i === q.i && o.ph === 'run') return o.left + HOLD + GONE; if (o.i === nx) return o.at ? o.wait + GONE : Math.max(0, GONE - o.t); return 0; }
  /** may it leave: only if whoever is in front will be gone from the next platform before it gets there */
  clear(q: Train) { return this.busy(q) + 17 < q.leg.T; }
  /** on the way: slow down in time, and wait outside if it must */
  regulate(q: Train, h: number) { const f = q.free = this.busy(q), L = q.leg.T - q.t, room = L - 17, v = q.leg.at(q.t, N0).v; let want = f <= 0 ? 1 : room <= 0 ? 0 : Math.min(1, room / f);
    /* and never nearer to the train in front than it takes to stop */ const { o, d } = this.ahead(q); if (o && o.i === q.i && o.ph === 'run' && v > .5) want = Math.min(want, Math.sqrt(o.m.v * o.m.v + 2 * 1.1 * Math.max(0, d - 2 * HALF - 35)) / v); const e = want - q.rate, V = h / Math.max(v, 5), slow = Math.max(.5, 2.3 + Math.min(0, N0.a) * q.rate * q.rate) * V; q.rate = Math.max(0, Math.min(1, q.rate + Math.max(-slow, Math.min(V, e)))); }
}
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
  board(st: string, n = 6, line?: string, dir?: 1 | -1) {
    const R: { q: Train; in: number; out: number; to: string; via: string[] }[] = []; for (const l of this.lines) { if (line && l.id !== line) continue; for (const q of l.trains) { if (dir && q.dir !== dir) continue; const w = l.way(q.dir), L = l.legs[q.dir > 0 ? 0 : 1], N = w.length; if (q.at && w[q.i].id === st) { R.push({ q, in: 0, out: q.wait, ...this.whither(l, q.dir, q.i) }); } let e = q.left, i = (q.i + 1) % N; for (let k = 0; k < N; k++) { if (w[i].id === st) { R.push({ q, in: e, out: e + HOLD, ...this.whither(l, q.dir, i) }); break; } e += HOLD + L[i].T; i = (i + 1) % N; } } } return R.sort((a, b) => a.in - b.in || a.out - b.out).slice(0, n);
  }
  private whither(l: Line, dir: 1 | -1, i: number) { const w = l.way(dir), N = w.length, via = [1, 2, 3].map(k => w[(i + k) % N].id); return { to: via[2], via: via.slice(0, 2) }; }
  save() { return this.lines.map(l => l.trains.map(q => [q.i, 'open,stand,warn,shut,hold,run'.split(',').indexOf(q.ph), +q.t.toFixed(2), +q.k.toFixed(2), +q.rate.toFixed(3)])); }
  load(o: any, t: number) { this.seed(t); if (!Array.isArray(o)) return; this.lines.forEach((l, a) => l.trains.forEach((q, b) => { const r = o[a]?.[b]; if (!r || r[0] >= l.stops.length) return; q.i = r[0]; q.ph = (['open', 'stand', 'warn', 'shut', 'hold', 'run'] as Phase[])[r[1]] || 'stand'; q.t = +r[2] || 0; q.k = +r[3] || 0; q.rate = r[4] ?? 1; q.m.s = q.m.v = q.m.a = 0; if (q.ph === 'run') q.leg.at(q.t, q.m); })); }
}
const A1 = Math.PI / 180, M1 = 2 * Math.PI * RUN;
/** where the stations are: band (0 girdle, 1 bough), sector */
export interface Station { id: string; name: string; short: string; w: 0 | 1; s: number; roof: 'A' | 'B' | 'C'; lines: string[]; near: string }
export const STATIONS: Station[] = [
  { id: 'arrival', name: 'Arrival Commons', short: 'Arrival', w: 0, s: 0, roof: 'A', lines: ['M1'], near: 'Port of Aurelia, berth AUR-B07, visitor desk, First Cup' },
  { id: 'exchange', name: 'Orbital Exchange', short: 'Exchange', w: 0, s: 50, roof: 'B', lines: ['M1'], near: 'Exchange Tower, sunken pools, Long Meridian' },
  { id: 'canal', name: 'Canal Gardens', short: 'Canal', w: 0, s: 100, roof: 'C', lines: ['M1'], near: 'The Long Water, round court house, Low Water' },
  { id: 'helix', name: 'Helix Central', short: 'Helix', w: 0, s: 150, roof: 'B', lines: ['M1'], near: 'The great hall under the blades, control room' },
  { id: 'homes', name: 'Residential Arc', short: 'Homes', w: 0, s: 200, roof: 'C', lines: ['M1'], near: 'Courts, clinic, grocery, common rooms' },
  { id: 'civic', name: 'Civic and Energy Quarter', short: 'Civic', w: 0, s: 250, roof: 'A', lines: ['M1'], near: 'Civic Hall, control gallery of the power net, museum' }];
export const STN = Object.fromEntries(STATIONS.map(s => [s.id, s])) as Record<string, Station>;
export const LINES: LineDef[] = [{ id: 'M1', name: 'Equatorial Express', color: '#3aa0dc', len: M1, v: 140, a: 2.0, j: 1.0, n: 9, stops: STATIONS.map(s => ({ id: s.id, s: (s.s + .5) * 1.2 * A1 * RUN })) }];
