/** What a car says, if it was never told that cars say nothing. On its own here, because DORMOUSE says it above ground as well */
const R = Math.random; type T = (f: number, a: number, d: number, v: number, type?: OscillatorType, f2?: number, t?: number) => void; type B = (f: number, q: number, a: number, d: number, v: number, type?: BiquadFilterType, brown?: boolean, f2?: number, t?: number) => void;
export const PEEPS: Record<string, (T: T, B: B, v: number, r: () => number) => void> = {
  peep: (T, B, v) => { T(1480, .006, .09, v * .30, 'sine', 2350); T(2960, .006, .07, v * .06, 'sine', 4100); B(3600, 5, .004, .05, v * .10, 'bandpass', false, 5200); },
  yawn: (T, B, v) => { T(620, .22, .75, v * .20, 'sine', 1240); T(1240, .30, .60, v * .05, 'triangle', 2300); B(1500, 1.8, .25, .7, v * .22, 'bandpass', false, 2600); T(1180, .05, .30, v * .12, 'sine', 520, .72); B(700, 3, .01, .05, v * .16, 'bandpass', true, 500, 1.05); B(760, 3, .01, .05, v * .12, 'bandpass', true, 520, 1.20); },
  chitter: (T, B, v) => { for (let i = 0; i < 9; i++) { const f = 2100 + R() * 700; T(f, .002, .035, v * .16, 'triangle', f * .72, i * .058 + R() * .012); B(4300, 6, .001, .018, v * .22, 'bandpass', false, 3300, i * .058); } },
  /* asleep: in, and out through a wet nose */ snore: (T, B, v) => { B(520, 2.2, .7, .5, v * .30, 'bandpass', true, 900); B(1500, 3, .9, .9, v * .10, 'bandpass', false, 760, 1.35); T(310, .25, .55, v * .05, 'sine', 214, 1.4); },
  /* one more bracket has come out of the stump */ pop: (T, B, v) => { T(210, .002, .09, v * .5, 'sine', 460); B(900, 2, .002, .05, v * .35, 'bandpass', true, 1500); },
  /* a sheet of moss lands */ flop: (T, B, v) => { B(240, .9, .002, .22, v * 1.1, 'lowpass', true, 80); B(1500, .8, .004, .16, v * .28, 'bandpass', false, 700); },
};
