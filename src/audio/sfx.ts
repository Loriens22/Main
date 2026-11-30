/**
 * Procedural one-shot sound effects. Every sound is synthesised from oscillators and filtered noise at
 * play time: nothing is sampled, so there is no third-party audio in the game.
 */
export interface SfxEnv { ctx: AudioContext; noise: AudioBuffer; brown: AudioBuffer }
export type Recipe = (e: SfxEnv, out: AudioNode, t: number, v: number) => number;

interface NoiseOpt { type?: BiquadFilterType; f?: number; f1?: number; q?: number; gain?: number; a?: number; d?: number; brown?: boolean; hold?: number }
interface ToneOpt { type?: OscillatorType; f?: number; f1?: number; gain?: number; a?: number; d?: number; hold?: number; curve?: 'exp' | 'lin' }

export function noise(e: SfxEnv, out: AudioNode, t: number, o: NoiseOpt) {
  const { ctx } = e;
  const src = ctx.createBufferSource();
  src.buffer = o.brown ? e.brown : e.noise;
  src.loop = true;
  src.loopStart = Math.random() * 1.5;
  const f = ctx.createBiquadFilter();
  f.type = o.type ?? 'bandpass';
  f.frequency.setValueAtTime(o.f ?? 1000, t);
  const dur = (o.a ?? 0.002) + (o.hold ?? 0) + (o.d ?? 0.1);
  if (o.f1) f.frequency.exponentialRampToValueAtTime(o.f1, t + dur);
  f.Q.value = o.q ?? 1;
  const g = ctx.createGain();
  const peak = o.gain ?? 0.5;
  g.gain.setValueAtTime(0.0001, t);
  g.gain.linearRampToValueAtTime(peak, t + (o.a ?? 0.002));
  if (o.hold) g.gain.setValueAtTime(peak, t + (o.a ?? 0.002) + o.hold);
  g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  src.connect(f).connect(g).connect(out);
  src.start(t, Math.random() * 1.5);
  src.stop(t + dur + 0.02);
  return dur;
}

export function tone(e: SfxEnv, out: AudioNode, t: number, o: ToneOpt) {
  const { ctx } = e;
  const osc = ctx.createOscillator();
  osc.type = o.type ?? 'sine';
  osc.frequency.setValueAtTime(o.f ?? 440, t);
  const dur = (o.a ?? 0.002) + (o.hold ?? 0) + (o.d ?? 0.1);
  if (o.f1) {
    if (o.curve === 'lin') osc.frequency.linearRampToValueAtTime(o.f1, t + dur);
    else osc.frequency.exponentialRampToValueAtTime(o.f1, t + dur);
  }
  const g = ctx.createGain();
  const peak = o.gain ?? 0.3;
  g.gain.setValueAtTime(0.0001, t);
  g.gain.linearRampToValueAtTime(peak, t + (o.a ?? 0.002));
  if (o.hold) g.gain.setValueAtTime(peak, t + (o.a ?? 0.002) + o.hold);
  g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  osc.connect(g).connect(out);
  osc.start(t);
  osc.stop(t + dur + 0.02);
  return dur;
}

const r = (a: number, b: number) => a + Math.random() * (b - a);

const step = (e: SfxEnv, out: AudioNode, t: number, v: number, kind: string) => {
  switch (kind) {
    case 'wood':
      noise(e, out, t, { type: 'lowpass', f: r(380, 520), q: 1.5, gain: 0.5 * v, d: 0.09, brown: true });
      tone(e, out, t, { f: r(95, 120), f1: 60, gain: 0.35 * v, d: 0.11 });
      if (Math.random() < 0.25) tone(e, out, t + 0.03, { type: 'triangle', f: r(600, 900), f1: r(380, 500), gain: 0.03 * v, a: 0.02, d: 0.16 });
      return 0.2;
    case 'crop':
      noise(e, out, t, { type: 'bandpass', f: r(2600, 4200), q: 0.8, gain: 0.2 * v, a: 0.02, d: 0.22 });
      noise(e, out, t + 0.02, { type: 'lowpass', f: 300, gain: 0.25 * v, d: 0.08, brown: true });
      return 0.3;
    case 'metal':
      noise(e, out, t, { type: 'lowpass', f: 700, gain: 0.3 * v, d: 0.05, brown: true });
      tone(e, out, t, { type: 'triangle', f: r(240, 300), gain: 0.14 * v, d: 0.25 });
      tone(e, out, t, { f: r(820, 1150), gain: 0.05 * v, d: 0.18 });
      return 0.3;
    case 'grate':
      noise(e, out, t, { type: 'bandpass', f: r(1800, 2600), q: 3, gain: 0.16 * v, d: 0.07 });
      tone(e, out, t, { type: 'triangle', f: r(420, 520), gain: 0.1 * v, d: 0.3 });
      tone(e, out, t, { f: r(1500, 2100), gain: 0.035 * v, d: 0.22 });
      return 0.3;
    case 'concrete':
      noise(e, out, t, { type: 'bandpass', f: r(900, 1300), q: 1.2, gain: 0.3 * v, d: 0.05 });
      tone(e, out, t, { f: 110, f1: 70, gain: 0.2 * v, d: 0.07 });
      return 0.15;
    case 'snow':
      noise(e, out, t, { type: 'bandpass', f: r(1400, 2200), q: 2.5, gain: 0.34 * v, a: 0.015, d: 0.16 });
      noise(e, out, t + 0.05, { type: 'bandpass', f: r(700, 1000), q: 3, gain: 0.2 * v, a: 0.01, d: 0.1 });
      return 0.3;
    case 'water':
      noise(e, out, t, { type: 'bandpass', f: r(700, 1100), f1: 2400, q: 1.4, gain: 0.4 * v, a: 0.01, d: 0.3 });
      noise(e, out, t + 0.06, { type: 'highpass', f: 2800, gain: 0.12 * v, a: 0.03, d: 0.3 });
      return 0.4;
    case 'sand':
      noise(e, out, t, { type: 'bandpass', f: r(1100, 1700), q: 0.7, gain: 0.24 * v, a: 0.012, d: 0.14 });
      return 0.2;
    case 'ice':
      // a hard glassy knock conducted up through the boot, a little granular crunch of frost on top
      noise(e, out, t, { type: 'lowpass', f: 420, gain: 0.32 * v, d: 0.06, brown: true });
      tone(e, out, t, { type: 'triangle', f: r(180, 230), f1: 120, gain: 0.12 * v, d: 0.09 });
      noise(e, out, t + 0.01, { type: 'bandpass', f: r(3200, 4400), q: 2.2, gain: 0.08 * v, a: 0.008, d: 0.07 });
      return 0.2;
    case 'mud':
      // a wet squelch and the suck of the boot coming out
      noise(e, out, t, { type: 'lowpass', f: r(500, 700), q: 2.5, gain: 0.4 * v, a: 0.02, d: 0.14, brown: true });
      tone(e, out, t + 0.06, { f: r(160, 220), f1: r(380, 460), gain: 0.05 * v, a: 0.02, d: 0.1 });
      noise(e, out, t + 0.1, { type: 'bandpass', f: r(900, 1300), q: 3, gain: 0.08 * v, a: 0.02, d: 0.08 });
      return 0.3;
    case 'gravel':
      for (let i = 0; i < 4; i++) noise(e, out, t + i * r(0.012, 0.03), { type: 'bandpass', f: r(1800, 3600), q: 4, gain: 0.12 * v, d: 0.03 });
      noise(e, out, t, { type: 'lowpass', f: 380, gain: 0.3 * v, d: 0.07, brown: true });
      return 0.2;
    case 'crust':
      // salt plates crunching and cracking under the weight
      noise(e, out, t, { type: 'bandpass', f: r(2200, 3200), q: 1.6, gain: 0.22 * v, a: 0.006, d: 0.09 });
      noise(e, out, t + r(0.02, 0.05), { type: 'highpass', f: 3500, gain: 0.08 * v, d: 0.03 });
      noise(e, out, t, { type: 'lowpass', f: 320, gain: 0.28 * v, d: 0.06, brown: true });
      return 0.2;
    case 'suit':
      noise(e, out, t, { type: 'lowpass', f: 260, gain: 0.5 * v, d: 0.09, brown: true });
      noise(e, out, t + 0.02, { type: 'bandpass', f: 1500, q: 2, gain: 0.05 * v, a: 0.02, d: 0.1 });
      return 0.2;
    default: // dirt / gravel
      noise(e, out, t, { type: 'lowpass', f: r(420, 560), gain: 0.5 * v, d: 0.07, brown: true });
      noise(e, out, t + 0.012, { type: 'bandpass', f: r(2200, 3600), q: 1.1, gain: 0.1 * v, a: 0.01, d: 0.09 });
      return 0.15;
  }
};

/** id -> recipe. Returns the sound's duration in seconds. */
export const SFX: Record<string, Recipe> = {
  ui_tick: (e, o, t, v) => tone(e, o, t, { f: 1900, f1: 1500, gain: 0.05 * v, d: 0.04 }),
  ui_click: (e, o, t, v) => { tone(e, o, t, { f: 1250, gain: 0.05 * v, d: 0.05 }); return tone(e, o, t + 0.03, { f: 1880, gain: 0.03 * v, d: 0.07 }); },
  ui_open: (e, o, t, v) => { tone(e, o, t, { f: 520, f1: 780, gain: 0.06 * v, a: 0.01, d: 0.16 }); return noise(e, o, t, { type: 'highpass', f: 5000, gain: 0.02 * v, a: 0.03, d: 0.15 }); },
  ui_close: (e, o, t, v) => tone(e, o, t, { f: 760, f1: 480, gain: 0.05 * v, a: 0.01, d: 0.14 }),
  ui_confirm: (e, o, t, v) => { tone(e, o, t, { f: 660, gain: 0.06 * v, d: 0.12 }); return tone(e, o, t + 0.09, { f: 990, gain: 0.06 * v, d: 0.22 }); },
  ui_deny: (e, o, t, v) => { tone(e, o, t, { type: 'square', f: 180, gain: 0.05 * v, d: 0.1 }); return tone(e, o, t + 0.12, { type: 'square', f: 150, gain: 0.05 * v, d: 0.16 }); },
  switch: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 3200, q: 3, gain: 0.3 * v, d: 0.018 }); return tone(e, o, t, { type: 'triangle', f: 1100, f1: 500, gain: 0.07 * v, d: 0.04 }); },
  button: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 2400, q: 4, gain: 0.2 * v, d: 0.02 }); return tone(e, o, t + 0.015, { f: 2200, gain: 0.02 * v, d: 0.05 }); },
  toggle: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 1800, q: 5, gain: 0.35 * v, d: 0.025 }); return tone(e, o, t, { type: 'triangle', f: 640, f1: 300, gain: 0.12 * v, d: 0.05 }); },
  door_open: (e, o, t, v) => {
    noise(e, o, t, { type: 'bandpass', f: 1500, q: 4, gain: 0.25 * v, d: 0.03 });
    tone(e, o, t + 0.05, { type: 'sawtooth', f: r(280, 340), f1: r(420, 520), gain: 0.018 * v, a: 0.1, d: 0.5 });
    return noise(e, o, t + 0.05, { type: 'bandpass', f: 800, f1: 1300, q: 6, gain: 0.05 * v, a: 0.1, d: 0.5 });
  },
  door_close: (e, o, t, v) => { tone(e, o, t, { type: 'sawtooth', f: r(420, 480), f1: 300, gain: 0.012 * v, a: 0.08, d: 0.4 }); return 0.5; },
  door_latch: (e, o, t, v) => {
    noise(e, o, t, { type: 'lowpass', f: 600, gain: 0.7 * v, d: 0.09, brown: true });
    tone(e, o, t, { f: 90, f1: 55, gain: 0.4 * v, d: 0.14 });
    return noise(e, o, t + 0.01, { type: 'bandpass', f: 2400, q: 3, gain: 0.18 * v, d: 0.03 });
  },
  door_locked: (e, o, t, v) => { for (let i = 0; i < 2; i++) noise(e, o, t + i * 0.11, { type: 'bandpass', f: 1700, q: 5, gain: 0.3 * v, d: 0.035 }); return 0.25; },
  window: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 500, f1: 900, q: 3, gain: 0.25 * v, a: 0.05, d: 0.5, brown: false }); return noise(e, o, t + 0.5, { type: 'lowpass', f: 500, gain: 0.5 * v, d: 0.06, brown: true }); },
  hatch: (e, o, t, v) => {
    // pressure door: seal release, servo, heavy stop
    noise(e, o, t, { type: 'highpass', f: 3500, gain: 0.16 * v, a: 0.02, d: 0.5 });
    tone(e, o, t + 0.12, { type: 'sawtooth', f: 70, f1: 110, gain: 0.07 * v, a: 0.08, hold: 0.5, d: 0.2, curve: 'lin' });
    noise(e, o, t + 0.82, { type: 'lowpass', f: 380, gain: 0.8 * v, d: 0.16, brown: true });
    return tone(e, o, t + 0.82, { f: 62, f1: 40, gain: 0.5 * v, d: 0.3 });
  },
  door_slide: (e, o, t, v) => {
    noise(e, o, t, { type: 'bandpass', f: 900, f1: 1500, q: 2.5, gain: 0.12 * v, a: 0.05, hold: 0.45, d: 0.2 });
    tone(e, o, t, { type: 'sawtooth', f: 120, f1: 170, gain: 0.025 * v, a: 0.05, hold: 0.45, d: 0.15, curve: 'lin' });
    return noise(e, o, t + 0.68, { type: 'lowpass', f: 500, gain: 0.4 * v, d: 0.07, brown: true });
  },
  blast: (e, o, t, v) => {
    // heavy door on rollers: warning tone, motor, grinding mass, final stop
    for (let i = 0; i < 2; i++) tone(e, o, t + i * 0.35, { type: 'square', f: 620, gain: 0.05 * v, a: 0.01, hold: 0.16, d: 0.04 });
    tone(e, o, t + 0.7, { type: 'sawtooth', f: 52, f1: 64, gain: 0.12 * v, a: 0.4, hold: 5.0, d: 0.6, curve: 'lin' });
    noise(e, o, t + 0.7, { type: 'lowpass', f: 260, gain: 0.9 * v, a: 0.5, hold: 4.8, d: 0.7, brown: true });
    noise(e, o, t + 0.7, { type: 'bandpass', f: 1400, q: 3, gain: 0.05 * v, a: 0.5, hold: 4.8, d: 0.5 });
    noise(e, o, t + 6.4, { type: 'lowpass', f: 300, gain: 1.1 * v, d: 0.25, brown: true });
    return tone(e, o, t + 6.4, { f: 46, f1: 30, gain: 0.8 * v, d: 0.6 });
  },
  airlock: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 5200, f1: 900, q: 0.8, gain: 0.3 * v, a: 0.15, hold: 1.2, d: 2.2 }); return noise(e, o, t, { type: 'lowpass', f: 180, gain: 0.35 * v, a: 0.3, hold: 1.4, d: 1.6, brown: true }); },
  clamp: (e, o, t, v) => {
    // docking latches closing through the hull
    for (let i = 0; i < 3; i++) {
      const tt = t + i * 0.22;
      noise(e, o, tt, { type: 'lowpass', f: 420, gain: 0.9 * v, d: 0.12, brown: true });
      tone(e, o, tt, { f: 58, f1: 36, gain: 0.6 * v, d: 0.35 });
      tone(e, o, tt, { type: 'triangle', f: r(310, 360), gain: 0.06 * v, d: 0.4 });
    }
    return 1.1;
  },
  contact: (e, o, t, v) => { noise(e, o, t, { type: 'lowpass', f: 260, gain: 1.0 * v, d: 0.22, brown: true }); return tone(e, o, t, { f: 44, f1: 30, gain: 0.7 * v, d: 0.5 }); },
  thud: (e, o, t, v) => { noise(e, o, t, { type: 'lowpass', f: 300, gain: 0.8 * v, d: 0.12, brown: true }); return tone(e, o, t, { f: 70, f1: 42, gain: 0.5 * v, d: 0.2 }); },
  rcs: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 1400, f1: 700, q: 0.6, gain: 0.32 * v, a: 0.006, hold: 0.07, d: 0.12 }); return noise(e, o, t, { type: 'lowpass', f: 220, gain: 0.3 * v, a: 0.006, hold: 0.07, d: 0.1, brown: true }); },
  engine_start: (e, o, t, v) => {
    for (let i = 0; i < 7; i++) tone(e, o, t + i * 0.12, { type: 'sawtooth', f: 46 + i * 2, gain: 0.16 * v, a: 0.01, d: 0.1 });
    noise(e, o, t, { type: 'bandpass', f: 900, q: 2, gain: 0.08 * v, a: 0.05, hold: 0.7, d: 0.1 });
    return tone(e, o, t + 0.85, { type: 'sawtooth', f: 38, f1: 30, gain: 0.25 * v, a: 0.02, d: 0.5 });
  },
  engine_stop: (e, o, t, v) => { tone(e, o, t, { type: 'sawtooth', f: 30, f1: 12, gain: 0.2 * v, a: 0.01, d: 0.7 }); return noise(e, o, t + 0.5, { type: 'bandpass', f: 2600, q: 6, gain: 0.03 * v, a: 0.02, d: 0.6 }); },
  horn: (e, o, t, v) => { tone(e, o, t, { type: 'sawtooth', f: 310, gain: 0.1 * v, a: 0.02, hold: 0.5, d: 0.1 }); return tone(e, o, t, { type: 'sawtooth', f: 392, gain: 0.08 * v, a: 0.02, hold: 0.5, d: 0.1 }); },
  alarm_soft: (e, o, t, v) => { for (let i = 0; i < 3; i++) tone(e, o, t + i * 0.42, { type: 'triangle', f: 880, gain: 0.07 * v, a: 0.01, hold: 0.16, d: 0.08 }); return 1.3; },
  alarm: (e, o, t, v) => { for (let i = 0; i < 4; i++) { tone(e, o, t + i * 0.5, { type: 'square', f: 740, gain: 0.05 * v, a: 0.005, hold: 0.2, d: 0.03 }); tone(e, o, t + i * 0.5 + 0.24, { type: 'square', f: 590, gain: 0.05 * v, a: 0.005, hold: 0.2, d: 0.03 }); } return 2; },
  caution: (e, o, t, v) => { for (let i = 0; i < 2; i++) tone(e, o, t + i * 0.3, { type: 'triangle', f: 1180, gain: 0.07 * v, a: 0.005, hold: 0.12, d: 0.05 }); return 0.6; },
  chime: (e, o, t, v) => { tone(e, o, t, { f: 880, gain: 0.07 * v, d: 0.5 }); return tone(e, o, t + 0.16, { f: 1318.5, gain: 0.06 * v, d: 0.8 }); },
  comm: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 2600, q: 1, gain: 0.07 * v, a: 0.005, hold: 0.07, d: 0.04 }); return tone(e, o, t + 0.1, { f: 1480, gain: 0.03 * v, d: 0.07 }); },
  repair: (e, o, t, v) => { for (let i = 0; i < 9; i++) { const tt = t + i * 0.19 + Math.random() * 0.04; noise(e, o, tt, { type: 'bandpass', f: r(2600, 3400), q: 5, gain: 0.25 * v, d: 0.02 }); tone(e, o, tt, { type: 'triangle', f: r(700, 900), gain: 0.04 * v, d: 0.05 }); } return 1.8; },
  refuel: (e, o, t, v) => {
    // ten seconds of pump and flow
    tone(e, o, t, { type: 'sawtooth', f: 96, gain: 0.035 * v, a: 0.3, hold: 9.2, d: 0.5 });
    tone(e, o, t, { type: 'triangle', f: 192.6, gain: 0.02 * v, a: 0.3, hold: 9.2, d: 0.5 });
    noise(e, o, t, { type: 'bandpass', f: 1300, f1: 2100, q: 0.9, gain: 0.08 * v, a: 0.4, hold: 9.0, d: 0.6 });
    noise(e, o, t + 9.9, { type: 'bandpass', f: 2000, q: 4, gain: 0.35 * v, d: 0.03 });
    return 10.1;
  },
  siren: (e, o, t, v) => {
    // hand-cranked storm siren rising, holding and winding down
    const { ctx } = e;
    const g = ctx.createGain();
    g.gain.setValueAtTime(0.0001, t);
    g.gain.linearRampToValueAtTime(0.11 * v, t + 3);
    g.gain.setValueAtTime(0.11 * v, t + 13);
    g.gain.exponentialRampToValueAtTime(0.0001, t + 19);
    const lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 1500;
    for (const [mul, type] of [[1, 'sawtooth'], [1.5, 'triangle']] as [number, OscillatorType][]) {
      const osc = ctx.createOscillator(); osc.type = type;
      osc.frequency.setValueAtTime(140 * mul, t);
      osc.frequency.exponentialRampToValueAtTime(470 * mul, t + 4);
      for (let k = 0; k < 3; k++) { osc.frequency.linearRampToValueAtTime(410 * mul, t + 6 + k * 3); osc.frequency.linearRampToValueAtTime(470 * mul, t + 7.5 + k * 3); }
      osc.frequency.exponentialRampToValueAtTime(110 * mul, t + 19);
      osc.connect(lp); osc.start(t); osc.stop(t + 19.2);
    }
    lp.connect(g).connect(o);
    return 19.2;
  },
  land: (e, o, t, v) => { noise(e, o, t, { type: 'lowpass', f: 420, gain: 0.8 * v, d: 0.12, brown: true }); return tone(e, o, t, { f: 80, f1: 45, gain: 0.4 * v, d: 0.16 }); },
  jump: (e, o, t, v) => noise(e, o, t, { type: 'bandpass', f: 1600, q: 1, gain: 0.07 * v, a: 0.01, d: 0.1 }),
  seat: (e, o, t, v) => { noise(e, o, t, { type: 'lowpass', f: 500, gain: 0.4 * v, a: 0.02, d: 0.18, brown: true }); return noise(e, o, t + 0.1, { type: 'bandpass', f: 2500, q: 2, gain: 0.04 * v, a: 0.02, d: 0.12 }); },
  buckle: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 3800, q: 6, gain: 0.3 * v, d: 0.02 }); return tone(e, o, t + 0.01, { type: 'triangle', f: 2400, gain: 0.03 * v, d: 0.05 }); },
  splash: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 800, f1: 3000, q: 0.7, gain: 0.6 * v, a: 0.02, d: 0.9 }); return noise(e, o, t, { type: 'lowpass', f: 220, gain: 0.7 * v, a: 0.01, d: 0.4, brown: true }); },
  ice_crack: (e, o, t, v) => { noise(e, o, t, { type: 'highpass', f: 2600, gain: 0.5 * v, d: 0.05 }); tone(e, o, t, { type: 'triangle', f: 1900, f1: 400, gain: 0.1 * v, d: 0.25 }); return noise(e, o, t + 0.04, { type: 'lowpass', f: 300, gain: 0.6 * v, d: 0.5, brown: true }); },
  explosion: (e, o, t, v) => {
    noise(e, o, t, { type: 'lowpass', f: 2400, f1: 90, gain: 1.4 * v, a: 0.004, d: 2.6, brown: true });
    noise(e, o, t, { type: 'bandpass', f: 1800, f1: 300, q: 0.5, gain: 0.6 * v, a: 0.004, d: 0.9 });
    return tone(e, o, t, { f: 68, f1: 24, gain: 1.0 * v, a: 0.004, d: 2.2 });
  },
  cryo: (e, o, t, v) => { noise(e, o, t, { type: 'highpass', f: 4200, gain: 0.18 * v, a: 0.4, hold: 1.5, d: 2.5 }); return tone(e, o, t, { f: 180, f1: 60, gain: 0.08 * v, a: 0.5, hold: 1, d: 2.6 }); },
  // distant thunder: a low rolling rumble (several strokes), the highs lost on the way
  thunder: (e, o, t, v) => {
    for (let i = 0; i < 4; i++) noise(e, o, t + i * r(0.35, 0.8), { type: 'lowpass', f: r(90, 160), f1: 50, gain: r(0.5, 0.9) * v, a: 0.25, hold: r(0.2, 0.8), d: r(1.8, 3.2), brown: true });
    return 4.5;
  },
  whoosh: (e, o, t, v) => noise(e, o, t, { type: 'bandpass', f: 300, f1: 2400, q: 0.8, gain: 0.3 * v, a: 0.5, d: 0.9 }),
  // ---- the warp field (all synthesised): layered swells, subsystem clicks, a deep activation pulse
  warp_build: (e, o, t, v) => {
    // progressive harmonic swell: a fifth and an octave rising over the low hum, relay clicks
    for (const [f, k] of [[55, 1], [82.5, 0.7], [110, 0.55], [165, 0.35], [220, 0.22]] as [number, number][]) tone(e, o, t, { type: 'sine', f, f1: f * 1.06, gain: 0.07 * k * v, a: 2.2, hold: 2.5, d: 2.0, curve: 'lin' });
    for (let i = 0; i < 6; i++) noise(e, o, t + 0.4 + i * 0.55 + r(0, 0.15), { type: 'highpass', f: 3000, gain: 0.05 * v, a: 0.001, d: 0.02 });
    return 6.8;
  },
  warp_engage: (e, o, t, v) => {
    // relay chatter, a sub-bass activation pulse, a transient bloom, then the sustained cabin vibration
    for (let i = 0; i < 4; i++) noise(e, o, t + i * 0.09, { type: 'highpass', f: 2600, gain: 0.07 * v, a: 0.001, d: 0.025 });
    tone(e, o, t + 0.35, { type: 'sine', f: 34, f1: 22, gain: 0.55 * v, a: 0.02, hold: 0.25, d: 2.4 });
    tone(e, o, t + 0.35, { type: 'triangle', f: 68, f1: 41, gain: 0.25 * v, a: 0.01, d: 1.6 });
    noise(e, o, t + 0.35, { type: 'lowpass', f: 700, f1: 90, gain: 0.35 * v, a: 0.01, hold: 0.2, d: 2.6, brown: true });
    for (const f of [146.8, 220, 293.7, 440]) tone(e, o, t + 0.6, { type: 'sine', f, f1: f * 0.5, gain: 0.05 * v, a: 0.05, hold: 0.6, d: 2.5 });
    return tone(e, o, t + 1.2, { type: 'sine', f: 41, gain: 0.12 * v, a: 1.0, hold: 1.5, d: 2.5 });
  },
  warp_exit: (e, o, t, v) => {
    // the reverse: the hum falls away through a descending swell to a soft thud and silence
    for (const [f, k] of [[220, 0.3], [165, 0.45], [110, 0.6], [55, 1]] as [number, number][]) tone(e, o, t, { type: 'sine', f, f1: f * 0.55, gain: 0.08 * k * v, a: 0.3, hold: 1.2, d: 2.2 });
    noise(e, o, t + 2.4, { type: 'lowpass', f: 300, gain: 0.25 * v, a: 0.01, d: 1.2, brown: true });
    return tone(e, o, t + 2.4, { type: 'sine', f: 38, f1: 26, gain: 0.35 * v, a: 0.01, d: 1.4 });
  },
  warp_abort: (e, o, t, v) => {
    for (let i = 0; i < 3; i++) tone(e, o, t + i * 0.3, { type: 'square', f: 880, gain: 0.05 * v, a: 0.005, hold: 0.12, d: 0.03 });
    noise(e, o, t + 0.1, { type: 'lowpass', f: 1200, f1: 80, gain: 0.3 * v, a: 0.005, d: 1.5, brown: true });
    return tone(e, o, t + 0.1, { type: 'sawtooth', f: 90, f1: 30, gain: 0.18 * v, a: 0.01, d: 1.4 });
  },
  beep: (e, o, t, v) => tone(e, o, t, { f: 1046, gain: 0.05 * v, a: 0.004, hold: 0.08, d: 0.04 }),

  // ---------------------------------------------------------------------------------------- Lyravia's animals
  blub_chirp: (e, o, t, v) => { tone(e, o, t, { f: r(2300, 2600), f1: 3400, gain: 0.07 * v, a: 0.005, d: 0.06 }); return tone(e, o, t + 0.08, { f: r(2700, 3000), f1: 3900, gain: 0.06 * v, a: 0.005, d: 0.07 }); },
  blub_squeak: (e, o, t, v) => { tone(e, o, t, { type: 'triangle', f: r(1600, 1900), f1: 2600, gain: 0.06 * v, a: 0.01, d: 0.12 }); return tone(e, o, t + 0.11, { type: 'triangle', f: 2600, f1: r(1800, 2000), gain: 0.05 * v, a: 0.01, d: 0.1 }); },
  blub_hop: (e, o, t, v) => { noise(e, o, t, { type: 'lowpass', f: 900, gain: 0.16 * v, d: 0.04, brown: true }); return tone(e, o, t, { f: r(280, 330), f1: r(560, 640), gain: 0.025 * v, a: 0.004, d: 0.09 }); },
  plip: (e, o, t, v) => { tone(e, o, t, { f: r(800, 1000), f1: r(1500, 1800), gain: 0.05 * v, a: 0.002, d: 0.05 }); return noise(e, o, t, { type: 'bandpass', f: 2500, q: 3, gain: 0.06 * v, d: 0.04 }); },
  bloom_bleat: (e, o, t, v) => {
    const f0 = r(150, 175);
    for (let i = 0; i < 6; i++) tone(e, o, t + i * 0.07, { type: 'triangle', f: f0 - i * 3, gain: 0.06 * v, a: 0.02, d: 0.09 });
    noise(e, o, t, { type: 'bandpass', f: 420, q: 3, gain: 0.05 * v, a: 0.05, hold: 0.25, d: 0.2 });
    return 0.6;
  },
  bloom_click: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 3000, q: 6, gain: 0.22 * v, d: 0.015 }); return tone(e, o, t, { f: 1200, f1: 600, gain: 0.03 * v, d: 0.03 }); },
  chor_call: (e, o, t, v) => {
    const notes: [number, number, number][] = [[110, 150, 0.8], [150, 132, 0.7], [132, 98, 1.3]];
    let tt = t;
    for (const [a, b, d] of notes) {
      tone(e, o, tt, { f: a, f1: b, gain: 0.16 * v, a: 0.12, hold: d * 0.5, d: d * 0.6 });
      tone(e, o, tt, { f: a * 2, f1: b * 2, gain: 0.05 * v, a: 0.15, hold: d * 0.4, d: d * 0.6 });
      tone(e, o, tt, { type: 'triangle', f: a * 3, f1: b * 3, gain: 0.015 * v, a: 0.2, hold: d * 0.3, d: d * 0.5 });
      tt += d;
    }
    noise(e, o, t, { type: 'bandpass', f: 300, q: 2, gain: 0.03 * v, a: 0.4, hold: 2, d: 0.6 });
    return tt - t + 0.6;
  },
  chor_answer: (e, o, t, v) => {
    const notes: [number, number, number][] = [[98, 124, 0.9], [124, 116, 0.6], [116, 147, 0.9]];
    let tt = t;
    for (const [a, b, d] of notes) {
      tone(e, o, tt, { f: a, f1: b, gain: 0.15 * v, a: 0.14, hold: d * 0.5, d: d * 0.6 });
      tone(e, o, tt, { f: a * 2, f1: b * 2, gain: 0.045 * v, a: 0.16, hold: d * 0.4, d: d * 0.6 });
      tt += d;
    }
    return tt - t + 0.6;
  },
  chor_warn: (e, o, t, v) => { for (let i = 0; i < 3; i++) { tone(e, o, t + i * 0.75, { f: 185, f1: 118, gain: 0.17 * v, a: 0.05, hold: 0.3, d: 0.35 }); tone(e, o, t + i * 0.75, { f: 370, f1: 236, gain: 0.05 * v, a: 0.05, hold: 0.3, d: 0.35 }); } return 2.4; },
  chor_bellow: (e, o, t, v) => {
    tone(e, o, t, { type: 'sawtooth', f: 72, f1: 60, gain: 0.12 * v, a: 0.15, hold: 1.0, d: 0.5 });
    tone(e, o, t, { f: 144, f1: 118, gain: 0.08 * v, a: 0.15, hold: 1.0, d: 0.5 });
    return noise(e, o, t, { type: 'lowpass', f: 420, gain: 0.35 * v, a: 0.2, hold: 0.9, d: 0.6, brown: true });
  },
  chor_hum: (e, o, t, v) => { tone(e, o, t, { f: 92, gain: 0.08 * v, a: 0.6, hold: 1.6, d: 0.9 }); return tone(e, o, t, { f: 184, gain: 0.025 * v, a: 0.7, hold: 1.4, d: 0.9 }); },
  mono_hum: (e, o, t, v) => { tone(e, o, t, { f: 220, f1: 330, gain: 0.07 * v, a: 2.0, hold: 0.5, d: 0.3 }); return tone(e, o, t, { f: 440, f1: 660, gain: 0.03 * v, a: 2.2, hold: 0.3, d: 0.3 }); },
  mono_tone: (e, o, t, v) => { tone(e, o, t, { f: 1318.5, gain: 0.03 * v, d: 1.2 }); tone(e, o, t, { f: 1975.5, gain: 0.018 * v, d: 1.0 }); return tone(e, o, t, { f: 2637, gain: 0.01 * v, d: 0.8 }); },
  mono_pulse: (e, o, t, v) => {
    noise(e, o, t, { type: 'highpass', f: 3000, gain: 0.35 * v, d: 0.08 });
    tone(e, o, t, { type: 'triangle', f: 2600, f1: 800, gain: 0.08 * v, d: 0.25 });
    return tone(e, o, t, { f: 60, f1: 38, gain: 0.3 * v, d: 0.35 });
  },
  mono_step: (e, o, t, v) => { noise(e, o, t, { type: 'lowpass', f: 260, gain: 0.3 * v, d: 0.08, brown: true }); return noise(e, o, t + 0.02, { type: 'bandpass', f: 2200, q: 8, gain: 0.12 * v, d: 0.012 }); },
  veil_hum: (e, o, t, v) => {
    for (let i = 0; i < 16; i++) tone(e, o, t + i * 0.09, { type: 'sawtooth', f: 52 + i * 0.6, gain: 0.05 * v, a: 0.02, d: 0.08 });
    return tone(e, o, t, { f: 110, f1: 128, gain: 0.06 * v, a: 0.3, hold: 1.0, d: 0.4 });
  },
  veil_crackle: (e, o, t, v) => { for (let i = 0; i < 12; i++) noise(e, o, t + Math.random() * 1.0, { type: 'highpass', f: 4000, gain: 0.12 * v, d: 0.012 }); return 1.1; },
  veil_lash: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 1200, f1: 4200, q: 1, gain: 0.4 * v, a: 0.01, d: 0.15 }); return noise(e, o, t + 0.12, { type: 'lowpass', f: 500, gain: 0.3 * v, d: 0.12, brown: true }); },
  veil_discharge: (e, o, t, v) => {
    noise(e, o, t, { type: 'bandpass', f: 900, q: 0.8, gain: 0.12 * v, a: 0.8, hold: 1.2, d: 0.6 });
    for (let i = 0; i < 18; i++) noise(e, o, t + 0.4 + Math.random() * 2.0, { type: 'highpass', f: 3500, gain: 0.16 * v, d: 0.015 });
    return tone(e, o, t, { f: 60, f1: 40, gain: 0.1 * v, a: 0.6, hold: 1.2, d: 0.8 });
  },
  veil_moan: (e, o, t, v) => { tone(e, o, t, { f: 70, f1: 58, gain: 0.09 * v, a: 0.8, hold: 1.5, d: 1.0 }); return tone(e, o, t, { f: 140, f1: 116, gain: 0.025 * v, a: 0.9, hold: 1.3, d: 1.0 }); },
  slab_croak: (e, o, t, v) => { tone(e, o, t, { type: 'triangle', f: r(90, 105), f1: 78, gain: 0.14 * v, a: 0.02, d: 0.28 }); return noise(e, o, t, { type: 'bandpass', f: 320, q: 5, gain: 0.12 * v, a: 0.02, d: 0.25 }); },
  slab_spray: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 2000, q: 0.6, gain: 0.3 * v, a: 0.02, hold: 0.35, d: 0.35 }); return noise(e, o, t + 0.05, { type: 'lowpass', f: 600, gain: 0.25 * v, d: 0.2, brown: true }); },
  slab_click: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 1800, q: 10, gain: 0.25 * v, d: 0.02 }); return noise(e, o, t + 0.07, { type: 'bandpass', f: 1600, q: 10, gain: 0.2 * v, d: 0.02 }); },
  shutter: (e, o, t, v) => { noise(e, o, t, { type: 'highpass', f: 2500, gain: 0.25 * v, d: 0.025 }); tone(e, o, t, { type: 'square', f: 900, gain: 0.02 * v, d: 0.02 }); return noise(e, o, t + 0.09, { type: 'highpass', f: 2000, gain: 0.2 * v, d: 0.03 }); },
  wipe: (e, o, t, v) => { tone(e, o, t, { type: 'triangle', f: 900, f1: 1450, gain: 0.03 * v, a: 0.03, d: 0.2 }); return noise(e, o, t, { type: 'bandpass', f: 3000, q: 1.5, gain: 0.08 * v, a: 0.04, hold: 0.12, d: 0.1 }); },
  tap_ground: (e, o, t, v) => { for (const dt of [0, 0.32, 0.48, 0.96]) { noise(e, o, t + dt, { type: 'lowpass', f: 300, gain: 0.5 * v, d: 0.07, brown: true }); tone(e, o, t + dt, { f: 85, f1: 55, gain: 0.25 * v, d: 0.1 }); } return 1.1; },
  // ---- ships and stations (Part 2 directive, section 31)
  // a seat or helm servo: a short geared motor whine rising and settling
  servo: (e, o, t, v) => { tone(e, o, t, { type: 'sawtooth', f: r(140, 180), f1: r(260, 320), gain: 0.025 * v, a: 0.05, hold: 0.25, d: 0.2 }); return noise(e, o, t, { type: 'bandpass', f: 1800, f1: 2600, q: 6, gain: 0.04 * v, a: 0.05, hold: 0.25, d: 0.2 }); },
  // relay switches: a quick double click with a little ring
  relay: (e, o, t, v) => { noise(e, o, t, { type: 'bandpass', f: 3200, q: 9, gain: 0.18 * v, d: 0.012 }); tone(e, o, t + 0.004, { type: 'square', f: 1100, gain: 0.012 * v, d: 0.03 }); return noise(e, o, t + r(0.05, 0.09), { type: 'bandpass', f: 2600, q: 9, gain: 0.14 * v, d: 0.012 }); },
  // gangway or berth hydraulics: a pump surge, the ram moving, the stop
  hydraulic: (e, o, t, v) => {
    tone(e, o, t, { type: 'sawtooth', f: 62, f1: 78, gain: 0.06 * v, a: 0.15, hold: 1.1, d: 0.3 });
    noise(e, o, t, { type: 'bandpass', f: 520, q: 2, gain: 0.12 * v, a: 0.2, hold: 1.0, d: 0.3 });
    return noise(e, o, t + 1.45, { type: 'lowpass', f: 380, gain: 0.35 * v, d: 0.12, brown: true });
  },
  // pressure check or equalisation: a valve's hiss settling
  hiss: (e, o, t, v) => noise(e, o, t, { type: 'highpass', f: 2400, f1: 5200, gain: 0.16 * v, a: 0.08, hold: 0.6, d: 0.9 }),
  // landing gear: the doors' clunk, the legs running out, the lock
  gear: (e, o, t, v) => {
    noise(e, o, t, { type: 'lowpass', f: 420, gain: 0.3 * v, d: 0.08, brown: true });
    tone(e, o, t + 0.1, { type: 'sawtooth', f: 90, f1: 140, gain: 0.04 * v, a: 0.1, hold: 0.9, d: 0.2 });
    return noise(e, o, t + 1.25, { type: 'bandpass', f: 900, q: 3, gain: 0.3 * v, d: 0.05 });
  },
  // the warp transition motif (original): on engaging, four notes rising in fifths over a swell; on dropping out the
  // same figure falling back, slower
  warp_motif_in: (e, o, t, v) => {
    const notes = [146.8, 220, 329.6, 493.9];
    notes.forEach((f, i) => { tone(e, o, t + i * 0.22, { type: 'triangle', f, gain: 0.05 * v, a: 0.04, hold: 0.5 - i * 0.05, d: 1.4 }); tone(e, o, t + i * 0.22, { f: f * 2, gain: 0.012 * v, a: 0.04, d: 1.0 }); });
    return noise(e, o, t, { type: 'bandpass', f: 400, f1: 3200, q: 1.2, gain: 0.06 * v, a: 0.9, d: 0.8 });
  },
  warp_motif_out: (e, o, t, v) => {
    const notes = [493.9, 329.6, 220, 146.8];
    notes.forEach((f, i) => { tone(e, o, t + i * 0.32, { type: 'triangle', f, gain: 0.05 * v, a: 0.04, hold: 0.4, d: 1.6 }); });
    return noise(e, o, t, { type: 'bandpass', f: 3200, f1: 300, q: 1.2, gain: 0.05 * v, a: 0.1, d: 1.6 });
  },
  // ---- the lifeless worlds' ambience (no animal voices)
  // Cindervale: distant geological crackle (thermal cracking of rock), loose stones settling
  geo_crackle: (e, o, t, v) => {
    for (let i = 0; i < 7; i++) noise(e, o, t + Math.random() * 0.9, { type: 'bandpass', f: r(600, 1400), q: 2, gain: r(0.1, 0.3) * v, d: r(0.02, 0.06) });
    return noise(e, o, t + 0.1, { type: 'lowpass', f: 160, gain: 0.35 * v, a: 0.05, d: 0.9, brown: true });
  },
  gravel_settle: (e, o, t, v) => {
    let d = 0;
    for (let i = 0; i < 9; i++) { d += r(0.04, 0.16); noise(e, o, t + d, { type: 'bandpass', f: r(1500, 3200), q: 5, gain: r(0.06, 0.16) * v * (1 - i / 11), d: 0.025 }); }
    return d + 0.1;
  },
  // Verdantis: drops off the thorns and leaves, gas bubbling out of the peat, fronds creaking, wind through spines
  water_drop: (e, o, t, v) => { tone(e, o, t, { f: r(900, 1400), f1: r(1800, 2600), gain: 0.06 * v, a: 0.002, d: 0.06 }); return noise(e, o, t + 0.005, { type: 'bandpass', f: r(2500, 3500), q: 4, gain: 0.05 * v, d: 0.03 }); },
  bubble: (e, o, t, v) => {
    let d = 0;
    for (let i = 0; i < 3; i++) { d += r(0.08, 0.3); tone(e, o, t + d, { f: r(180, 320), f1: r(420, 700), gain: 0.07 * v, a: 0.005, d: 0.07 }); }
    return d + 0.1;
  },
  frond_creak: (e, o, t, v) => {
    const f0 = r(70, 110);
    tone(e, o, t, { type: 'sawtooth', f: f0, f1: f0 * r(1.1, 1.4), gain: 0.018 * v, a: 0.3, hold: 0.5, d: 0.5 });
    return noise(e, o, t, { type: 'bandpass', f: r(500, 800), f1: r(700, 1100), q: 8, gain: 0.05 * v, a: 0.3, hold: 0.5, d: 0.5 });
  },
  spine_wind: (e, o, t, v) => { tone(e, o, t, { f: r(500, 760), f1: r(560, 820), gain: 0.012 * v, a: 0.8, hold: 0.6, d: 1.0 }); return noise(e, o, t, { type: 'bandpass', f: r(900, 1400), q: 12, gain: 0.05 * v, a: 0.8, hold: 0.6, d: 1.0 }); },
  // Nivalith: the ice shelf groaning far off (conducted through the ice), crystal shards tinkling in the wind
  ice_groan: (e, o, t, v) => {
    tone(e, o, t, { type: 'sawtooth', f: r(38, 55), f1: r(28, 40), gain: 0.05 * v, a: 0.6, hold: 0.9, d: 1.2 });
    noise(e, o, t, { type: 'lowpass', f: 120, gain: 0.3 * v, a: 0.5, hold: 0.8, d: 1.2, brown: true });
    return noise(e, o, t + r(0.8, 1.6), { type: 'highpass', f: 2400, gain: 0.12 * v, d: 0.05 });
  },
  crystal_tink: (e, o, t, v) => {
    let d = 0;
    for (let i = 0; i < 4; i++) { d += r(0.05, 0.25); tone(e, o, t + d, { f: r(2600, 5200), gain: r(0.012, 0.03) * v, a: 0.002, d: r(0.2, 0.5) }); }
    return d + 0.5;
  },
};

/** how far the sounds carry: the reference distance (m) of the positional ones that are meant to be heard far off */
export const SFX_REACH: Record<string, number> = {
  siren: 60, horn: 12, explosion: 12, chor_call: 90, chor_answer: 90, chor_warn: 110, chor_bellow: 40, chor_hum: 6,
  veil_moan: 25, veil_hum: 6, veil_discharge: 8, mono_hum: 4, mono_pulse: 6, bloom_bleat: 6, slab_croak: 5,
  geo_crackle: 120, gravel_settle: 12, water_drop: 3, bubble: 4, frond_creak: 20, spine_wind: 30, ice_groan: 200, ice_crack: 60, crystal_tink: 6,
};

for (const k of ['dirt', 'wood', 'crop', 'metal', 'grate', 'concrete', 'snow', 'water', 'sand', 'suit', 'ice', 'mud', 'gravel', 'crust']) {
  SFX[`step_${k}`] = (e, o, t, v) => step(e, o, t, v, k);
}
