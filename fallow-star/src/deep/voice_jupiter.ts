import { SFX, VOX } from './voice';
/** Washing day, heard: big cloth, big wood, and weather */
const R = Math.random, seq = (n: number, f: (i: number) => void) => { for (let i = 0; i < n; i++) f(i); };
Object.assign(SFX, {
  /* a wing into a sheet */ flump: (T, B, v) => { B(210, .7, .012, .55, v * 2.2, 'lowpass', true, 90); B(900, .6, .01, .28, v * .7, 'bandpass', false, 320); T(58, .004, .34, v * 1.1, 'sine', 34); seq(3, i => B(420, .8, .02, .22, v * .5, 'bandpass', true, 260, .16 + i * .11)); },
  /* a sheet cracking in the wind */ sail: (T, B, v) => { const n = 2 + (R() * 3 | 0); seq(n, i => { const t = i * (.17 + R() * .12); B(1500 + R() * 700, .7, .002, .06, v * 1.5, 'bandpass', false, 480, t); B(260, .8, .004, .24, v * 1.6, 'lowpass', true, 110, t); }); B(620, .5, .4, .9, v * .35, 'bandpass', true, 900); },
  rip: (T, B, v) => { seq(14, i => B(1700 + i * 130 + R() * 500, 1.4, .001, .035, v * (1.1 - i * .04), 'bandpass', false, 1500 + i * 120, i * .021 + R() * .008)); B(420, .7, .01, .3, v * .9, 'bandpass', true, 200); },
  pop: (T, B, v) => { B(2600, .8, .0008, .03, v * 1.6, 'bandpass', false, 900); T(420, .001, .10, v * .8, 'sine', 90); B(5200, 1.2, .01, .22, v * .25, 'bandpass', false, 7000, .02); },
  /* far bolts roll, near ones crack first */ thunder: (T, B, v) => { if (v > .55) { seq(5, i => B(2600 - i * 300, .7, .001, .08, v * 1.6, 'bandpass', false, 700, i * .035 + R() * .02)); T(74, .001, .6, v * 1.4, 'sawtooth', 28); } B(150, .5, .05, 3.4, v * 3.2, 'lowpass', true, 48, .05); seq(6, i => B(110 + R() * 70, .8, .12, .9 + R() * .8, v * 1.8 * (1 - i * .12), 'lowpass', true, 50, .35 + i * (.34 + R() * .25))); },
  /* iron teeth, wet wood, and the water going out of something */ mangle: (T, B, v) => { seq(3, i => { T(62 - i * 4, .004, .55, v * 1.1, 'triangle', 45, i * .46); B(480, 6, .002, .12, v * .9, 'bandpass', true, 330, i * .46); }); seq(5, i => T(86 + R() * 30, .10, .5, v * .22, 'sawtooth', 70 + R() * 30, .2 + i * .27)); B(900, .5, .6, 2.6, v * .45, 'bandpass', false, 520, .3); },
  posser: (T, B, v) => { B(150, .7, .02, .9, v * 2.4, 'lowpass', true, 60); B(700, .5, .03, 1.1, v * .9, 'bandpass', false, 240); seq(12, i => T(140 + R() * 190, .02, .10, v * .35, 'sine', 330 + R() * 260, .25 + i * .10 + R() * .06)); T(41, .01, .9, v * 1.2, 'sine', 27); },
  hanger: (T, B, v) => { const f = 1100 + R() * 500; T(f, .001, 1.6, v * .20, 'sine', f * .998); T(f * 2.76, .001, .9, v * .10, 'sine'); T(f * 5.4, .001, .4, v * .05); B(3600, 4, .001, .02, v * .7); },
  steam: (T, B, v) => { B(2600, .6, .08, 2.6, v * 1.0, 'bandpass', false, 1500); B(5200, .7, .02, 1.8, v * .5, 'highpass', false, 4200); T(210, .3, 1.5, v * .06, 'sawtooth', 190); },
  iron: (T, B, v) => { B(300, .6, .5, 2.4, v * 1.2, 'lowpass', true, 180); B(3200, .6, .3, 2.2, v * .30, 'bandpass', false, 2400); },
  pegclick: (T, B, v) => { B(1500, 4, .001, .04, v * 1.4, 'bandpass', false, 900); T(310, .001, .12, v * .7, 'triangle', 190); },
  creakline: (T, B, v) => seq(4, i => T(52 + R() * 12, .14, .6, v * .35, 'sawtooth', 44 + R() * 18, i * .38)),
  fold: (T, B, v) => { seq(3, i => { B(300, .7, .03, .5, v * 1.7, 'lowpass', true, 110, i * .62); B(1100, .6, .06, .34, v * .5, 'bandpass', false, 420, i * .62); }); },
  drops: (T, B, v) => seq(9, i => B(1800 + R() * 1600, 3, .001, .03, v * .4, 'bandpass', false, 900, R() * .7)),
} as typeof SFX);
void VOX;
