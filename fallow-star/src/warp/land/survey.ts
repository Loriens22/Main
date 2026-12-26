import type { Game } from '../../game/game';
import { voice } from '../../deep/voice';
import { W } from '../state';
/** The survey of a world without animals: a handful of things to find out, in any order, with instruments that work. What has been measured stays in the notebook and goes home with the ship. */
export interface Job { id: string; n: string; of: number; /** what to do */ how: string; /** the same in a few words, for the corner of the picture */ short: string; /** what it told us, once it is done */ told: string; /** nice to have */ extra?: boolean; }
/** one reading: what or where, the value, and when (seconds of the mission clock) */
export interface Rec { n: string; v: string; t: number; k: string; x?: number; z?: number; d?: any; }
export interface Book { r: Record<string, Rec[]>; done: Record<string, number>; end?: number; log?: string[]; }
export interface Plan { t: string; intro: string; jobs: Job[]; /** said when everything is measured */ full: string; /** the finding, for the ship's records */ end: string; /** what the forerunner machine wrote down: day and line */ log: [string, string][]; }
export const PLANS: Record<string, Plan> = {
  cindervale: {
    t: 'Cindervale survey', intro: 'Nothing lives here and nothing has. That makes it a quiet place to find out how a small world under two red suns works. Every reading below was made with the instruments at Faint Horizon or with the meter in your hand.',
    jobs: [
      { id: 'station', n: 'Faint Horizon', of: 1, short: 'Follow the stakes west to Faint Horizon and read the mast', how: 'Follow the line of stakes from Redglass Basin westwards, or set the pod down on the shelf beside the station. Then read the cabinet on the mast.', told: 'The station has run by itself since a machine put it up. Eleven instruments, all of them alive.' },
      { id: 'beds', n: 'Read the beds', of: 3, short: 'Scan rock in three places a hundred metres apart', how: 'Point the scanner at a needle, a wall or a fallen slab. Do it in three places at least a hundred metres apart, and see whether the layers agree.', told: 'The same five layers everywhere, thinner towards the west. The red glass on top arrived in one night, still liquid, from the side where it is always noon.' },
      { id: 'core', n: 'Drill a core', of: 1, short: 'Start the drill at Faint Horizon', how: 'The rig stands ready on the south side of the station. It needs one push of the orange button and about forty seconds.', told: 'Four metres of rock, and 212 thin bands of dust in them. One band for each great storm, and about one storm in three hundred years.' },
      { id: 'dose', n: 'Radiation', of: 4, short: 'Measure in four different regions', how: 'Take the meter in your hand and stand still for three seconds. One reading in each of four different regions will do.', told: 'Low behind any needle, high in the open, and it follows the flares. Whoever builds here should build in a shadow.' },
      { id: 'wind', n: 'Wind', of: 2, short: 'Read the mast once in calm air and once in a gust', how: 'Read the mast at Faint Horizon in quiet air. Then wait for a gust and read it again while it blows. The shelter is open to the west and out of the wind.', told: 'The night side pulls cold air under the warm. When enough has piled up it comes through all at once, and four minutes later it is over.' },
      { id: 'needles', n: 'Needles', of: 12, short: 'Measure twelve different needles with the scanner', how: 'Hold the scanner on a needle until it has its height. Twelve different ones are enough for the statistics.', told: 'No two alike, and hardly one higher than eighty metres. Above that the wind takes them down as fast as it carves them.' },
      { id: 'suns', n: 'The two suns', of: 2, short: 'Two exposures at the photometer, six hours apart', how: 'The twin photometer looks at both suns at once. Make one exposure, let at least six hours go by, for instance on the bench, and make another.', told: 'Four fifths of the light come from the larger one. Every second day the smaller goes behind it, and once in every turn it crosses in front.' },
      { id: 'samples', n: 'Samples', of: 5, short: 'Red glass, basalt, selenite, vent crust, brine', how: 'Take a piece of red glass, basalt, selenite and vent crust with the scanner’s chisel, and fill a vial with brine. No living thing was hurt.', told: 'Iron, sulphur, salt and water. Everything a living cell needs, in the wrong order.', extra: true },
      { id: 'eclipse', n: 'One shadow', of: 1, short: 'Stand outside when the two suns pass one another', how: 'The photometer knows when the suns next stand in one line. Be out of doors when it happens. The bench in the shelter passes the time.', told: 'For a few minutes every needle had one shadow instead of two, and the light on the ground went down by a fifth.', extra: true },
    ],
    full: 'The survey of Cindervale is complete. Take it up to the ship when you are ready', end: 'Cindervale: five beds of rock, one of them glass; brine that neither boils nor freezes; no trace of life. Recommended for anybody who likes the evening.',
    log: [['Day 4', 'Ground is iron glass over basalt. It carries twenty tonnes. The sun has not gone down since I arrived. I have checked the manual. It will not.'], ['Day 19', 'Shelter up, open to the west. There is no weather from the west worth a name.'], ['Day 20', 'I was wrong. Dust, 31 metres a second, four minutes. I have set out stakes with lamps. The light runs towards the landing place, whichever one you used.'], ['Day 77', 'Both suns in one line. The light fell by a fifth, and for eleven minutes every needle had one shadow. I had not planned to watch.'], ['Day 140', 'Two pairs of boots unpacked for whoever comes. One mug. I was only sent one mug.'], ['Day 203', 'Everything runs. The drill is ready. Read the instructions before you press the orange button. There are no instructions. NIMBUS 1, going on to the next job.']],
  },
};
export class Surveyor {
  plan: Plan; constructor(public g: Game, public world: string) { this.plan = PLANS[world]; }
  get book(): Book { const st = this.g.wild.st as any; const S = st.sv ||= {}; return S[this.world] ||= { r: {}, done: {} }; }
  job(id: string) { return this.plan.jobs.find(j => j.id === id)!; }
  recs(id: string): Rec[] { return this.book.r[id] || []; }
  n(id: string) { return Math.min(this.recs(id).length, this.job(id)?.of || 1); }
  done(id: string) { return !!this.book.done[id]; }
  get count() { return this.plan.jobs.filter(j => this.done(j.id) && !j.extra).length; } get all() { return this.plan.jobs.filter(j => !j.extra).length; }
  get full() { return this.count >= this.all; }
  /** what to do next: the first one that is not done */
  get next(): Job | null { return this.plan.jobs.find(j => !j.extra && !this.done(j.id)) || null; }
  /** writes a reading down. Each key counts once. True if it was new */
  add(id: string, r: Omit<Rec, 't'>, quiet = false): boolean {
    const J = this.job(id), g = this.g; if (!J) return false; const L = this.book.r[id] ||= []; if (L.some(q => q.k === r.k)) return false; if (L.length >= 24) return false; L.push({ ...r, t: g.clock.ship }); const n = L.length; if (n <= J.of && !quiet) { voice.play('ly_note', 1); g.ui.toast(`${r.n}: ${r.v}${J.of > 1 ? `. ${n} of ${J.of}` : ''}`, 'log'); }
    if (n >= J.of && !this.book.done[id]) { this.book.done[id] = Date.now(); W.science[`sv.${this.world}.${id}`] = Date.now() as any; g.acts.later(2.2, () => { voice.play('ly_done', 1); g.ui.toast(`${J.n}: ${J.told}`, 'log'); }); if (this.full && !this.book.end) { this.book.end = Date.now(); W.science[`sv.${this.world}`] = Date.now() as any; g.story.log.push(this.plan.end); g.acts.later(9, () => { voice.play('ly_done', 1); g.ui.toast(this.plan.full, 'log'); }); } }
    return true;
  }
}
/** what a world without animals adds to the naturalist's trade: its instruments, its names, and what a reading means there */
export interface Work {
  sv: Surveyor; /** name of the place under somebody's feet */ where(x: number, z: number): string; /** the sheet for what is under the crosshair on the ground, or for a direction in the sky */ ground(x: number, y: number, z: number): string | null; sky(d: import('three').Vector3): string | null;
  /** a scan has been finished */ scanned(id: string, a: { key?: string; hgt?: number; at: import('three').Vector3 }): void; /** the hand meter: rows for its screen; and what a finished reading is written down as */ meter(): { t: string; rows: [string, string, string?][]; /** clicks a second */ tick: number }; measured(): void; /** let time pass: what is on offer */ waits(): [string, () => number][]; goal(): { t: string; d: string; at?: import('three').Vector3 }; update(dt: number): void; dispose(): void;
}
