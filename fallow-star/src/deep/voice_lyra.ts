import { SFX, VOX } from './voice';
/** The Understorey, heard: wet wood, breath in hollow stems, silk, and a hammer a long way down. All of it is worked out, none of it is recorded */
const R = Math.random, seq = (n: number, f: (i: number) => void) => { for (let i = 0; i < n; i++) f(i); };
/* five stems: a chord that is nearly a chord */ [65.4, 98, 130.8, 164.8, 220].forEach((f, k) => SFX['pipe' + k] = (T, B, v) => { T(f, .7, 3.4, v * .55, 'sine', f * 1.003); T(f * 2.004, .9, 2.8, v * .20, 'triangle', f * 2); T(f * 3.01, 1.1, 2.0, v * .10, 'sine', f * 3); T(f * 1.004, 1.0, 3.0, v * .22, 'sine', f * .998, .1); B(f * 6, 3, .25, 3.0, v * .34, 'bandpass', false, f * 5.4); B(f * 14, 1.6, .02, .35, v * .20, 'bandpass', false, f * 9); });
Object.assign(SFX, {
  husk: (T, B, v) => { B(1700, 3, .002, .05, v * .8, 'bandpass', false, 900); T(520, .002, .16, v * .2, 'triangle', 360); seq(4, i => B(2600 + R() * 900, 4, .003, .04, v * .3, 'bandpass', false, 1900, .06 + i * .05)); },
  fruit: (T, B, v) => { T(174, .003, .34, v * .55, 'sine', 118); B(520, 2.2, .003, .12, v * .6, 'bandpass', true, 260); T(392, .002, .20, v * .12, 'triangle', 330); },
  drawer: (T, B, v) => { B(430, 3, .10, .7, v * .8, 'bandpass', true, 620); seq(5, i => B(1500 + R() * 500, 6, .001, .02, v * .4, 'bandpass', false, 1100, .08 + i * .13)); T(146, .001, .18, v * .5, 'triangle', 118, .74); },
  briar: (T, B, v) => { seq(16, i => B(700 + R() * 1500, 5, .001, .05, v * .8, 'bandpass', true, 420, R() * 1.6)); B(210, 2, .5, 1.4, v * 1.1, 'bandpass', true, 130); T(71, .4, 1.1, v * .4, 'sawtooth', 54); },
  shuttle: (T, B, v) => { B(2300, 2.4, .05, .20, v * .5, 'bandpass', false, 3400); B(620, 5, .001, .06, v * .9, 'bandpass', true, 420, .26); T(240, .001, .09, v * .3, 'triangle', 190, .26); },
  squelch: (T, B, v) => { B(620, 5, .02, .22, v * .9, 'bandpass', false, 1500); T(210, .02, .20, v * .35, 'sine', 420); B(1900, 6, .001, .05, v * .5, 'bandpass', false, 800, .20); T(500, .001, .07, v * .2, 'sine', 210, .22); },
  curtain: (T, B, v) => { B(900, .9, .9, 2.4, v * .55, 'bandpass', false, 1500); B(260, 1.2, .7, 2.2, v * .5, 'bandpass', true, 200); seq(10, i => T(1400 + R() * 500, .001, .10, v * .06, 'triangle', 1100, .2 + i * .17)); },
  sleepers: (T, B, v) => { B(190, 1.1, 1.9, 1.3, v * .9, 'bandpass', true, 300); B(420, .9, 1.7, .6, v * .30, 'bandpass', false, 640); B(170, 1.1, .9, 2.2, v * .6, 'bandpass', true, 90, 3.0); },
  gulp2: (T, B, v) => { T(92, .06, .40, v * .9, 'sine', 48); B(300, 4, .05, .36, v * .8, 'bandpass', true, 700); T(150, .02, .22, v * .4, 'sine', 330, .34); B(900, 5, .002, .08, v * .5, 'bandpass', false, 420, .40); },
  /* a casting of eighty kilos on a root as thick as a bus */ ram: (T, B, v) => { T(41, .002, 2.6, v * 1.5, 'sine', 29); T(82, .001, .9, v * .8, 'triangle', 52); B(150, 1.2, .001, .5, v * 1.6, 'bandpass', true, 70); B(1300, 4, .001, .05, v * .5, 'bandpass', false, 700); T(620, .001, .5, v * .12, 'triangle', 604); B(320, 2, .20, 1.2, v * .3, 'bandpass', true, 200, .5); },
  /* the same, when it has come up through half a mile of wood */ thrum: (T, B, v) => { T(36, .5, 3.2, v * 1.2, 'sine', 31); T(54, .7, 2.4, v * .35, 'sine', 48); B(110, 1.6, .6, 2.4, v * .5, 'bandpass', true, 70); },
  splash: (T, B, v) => { B(900, .8, .004, .5, v * 1.0, 'bandpass', false, 380); B(3000, .7, .01, .7, v * .5, 'bandpass', false, 1800, .05); T(140, .01, .30, v * .5, 'sine', 70); seq(6, i => T(500 + R() * 800, .002, .05, v * .12, 'sine', 900 + R() * 700, .25 + R() * .6)); },
  /* petals, opening */ unfold: (T, B, v) => { B(2100, 1.6, .5, .9, v * .30, 'bandpass', false, 3300); seq(5, i => T(660 * [1, 1.25, 1.5, 1.875, 2.25][i], .01, 1.4, v * .07, 'sine', undefined, i * .16)); },
} satisfies typeof SFX); void VOX;
