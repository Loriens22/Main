import * as THREE from 'three';
import { audio } from '../core/audio';
import { clamp, settings } from '../core/globals';
import { W } from './state';
/** The small sounds of SOLSTICE and the High Yard, each where it belongs: a console that ticks to itself, a pump two rooms on, a crane outside the wall. You hear them from the side they are on, duller the further off, and through whatever room you stand in. */
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), R = Math.random, pick = <T>(a: T[]) => a[Math.floor(R() * a.length)];
type T = (f: number, a: number, d: number, v: number, ty?: OscillatorType, f2?: number, t?: number) => void;
type B = (f: number, q: number, a: number, d: number, v: number, ty?: BiquadFilterType, brown?: boolean, f2?: number, t?: number) => void;
/** a sound out of the workshop: which, how strong, how fast, how much later */
type P = (n: string, v?: number, r?: number, t?: number) => void;
/** somebody talking on a set */
type Q = (f0: number, n: number, v: number) => void;
type Make = (T: T, B: B, v: number, P: P, Q: Q) => void;
interface Spot { s: 'sol' | 'yard'; r: string; p: THREE.Vector3; e: [number, number]; far: number; b: string; f: Make; v?: number; on?: () => number; next: number }
/* ------------------------------------------------------------------ what there is to hear */
/** a desk that reports: small struck notes, never a bare tone */
const pips = (base: number, steps: number[], n: [number, number], gap: number): Make => (_T, _B, v, P) => { const k = n[0] + Math.floor(R() * (n[1] - n[0] + 1)); for (let i = 0; i < k; i++) P('beep', v * .16, clamp(base / 1250, .6, 1.25) * Math.pow(2, pick(steps) / 24), i * gap * 1.4); };
const relay: Make = (_T, _B, v, P) => { const k = 1 + Math.floor(R() * 3); for (let i = 0; i < k; i++) P('switch', v * .30, .92 + R() * .2, i * (.05 + R() * .16)); };
const contactor: Make = (_T, _B, v, P) => { P('latch', v * .45, .72); P('switch', v * .35, .8, .06); };
const drives: Make = (_T, _B, v, P) => { const n = 5 + Math.floor(R() * 9); let t = 0; for (let i = 0; i < n; i++) { t += .03 + R() * .09; P('scratch', v * (.16 + .16 * R()), .8 + R() * .3, t); } };
/** a pump that turns over: a push, the valve, water going away through a pipe */
const thump = (f: number): Make => (_T, B, v, P) => { P('thud', v * .34, f / 62); P('jet', v * .22, .8, .05); P('tick', v * .25, .7, .19); B(420, 1, .09, .42, v * .05, 'bandpass', true, 300, .20); };
const gurgle: Make = (_T, _B, v, P) => { P('blub', v * .5, .8 + R() * .2); if (R() < .6) P('boil', v * .35, .9, .3); };
const steam: Make = (_T, _B, v, P) => P('steam', v * .26, .9 + R() * .25);
const groan: Make = (_T, _B, v, P) => P(R() < .35 ? 'groan' : 'hcreak', v * .55, .75 + R() * .25);
const settle: Make = (_T, _B, v, P) => { P('rivet', v * .16, 1 + R() * .3); if (R() < .4) P('tick', v * .4, .7, .16 + R() * .3); };
const chirp: Make = (_T, _B, v, P) => { P('beep2', v * .12, .9); P('beep2', v * .10, .9, .17); };
const monitor: Make = (_T, _B, v, P) => P('beep', v * .10, .82);
const breathe: Make = (_T, B, v) => { B(520, .8, .9, .7, v * .10, 'bandpass', false, 760); B(420, .8, .2, 1.3, v * .08, 'bandpass', false, 300, 1.9); };
const drip: Make = (_T, _B, v, P) => P('drip', v * .5);
/** a rotor that runs up, holds, and is braked */
const spin: Make = (T, B, v, P) => { T(62, 1.4, 1.5, v * .09, 'triangle', 148); T(148, .1, 1.6, v * .09, 'triangle', 150, 1.6); T(150, .05, 1.8, v * .08, 'triangle', 52, 3.2); B(520, .9, 1.2, 1.9, v * .06, 'bandpass', false, 900); P('switch', v * .5, .8, 5); };
const crane: Make = (_T, B, v, P) => { const d = 1.6 + R() * 2.4; contactor(_T, B, v * .8, P, () => { }); P('motor:' + d.toFixed(2), v * .34, 1, .12); P('hook', v * .5, .8, d + .3); P('thud', v * .4, .8, d + .32); };
const impact: Make = (_T, _B, v, P) => P('ratchet', v * .6, 1.1);
const clank: Make = (_T, _B, v, P) => P(R() < .5 ? 'clunk' : 'hit', v * .4, .9 + R() * .2);
const vent: Make = (_T, B, v) => { B(900, .7, .5, 1.8, v * .05, 'bandpass', false, 700); B(330, .8, .4, 1.9, v * .12, 'bandpass', true, 300); };
const babble: Make = (_T, _B, v, _P, Q) => Q(95 + R() * 85, 7 + Math.floor(R() * 10), v * .5);
/* ------------------------------------------------------------------ where */
const hot = () => W.scram ? .1 : .25 + W.power, warp = () => W.field;
const S = (s: 'sol' | 'yard', r: string, p: [number, number, number], e: [number, number], far: number, b: string, f: Make, v = 1, on?: () => number): Spot => ({ s, r, p: V(...p), e, far, b, f, v, on, next: R() * e[1] });
const SPOTS: Spot[] = [
  /* the bridge: every desk has its own note */
  S('sol', 'bridge', [-3.4, 3.2, -62.4], [5, 14], 12, 'ambience', pips(1175, [0, 5, 7], [1, 3], .10)), S('sol', 'bridge', [3.2, 3.2, -62.2], [6, 17], 12, 'ambience', pips(1568, [0, 3], [2, 4], .075)), S('sol', 'bridge', [5.4, 3.1, -56], [7, 19], 12, 'ambience', drives), S('sol', 'bridge', [-5.4, 3.1, -56], [6, 16], 12, 'ambience', relay), S('sol', 'bridge', [0, 6.2, -60], [16, 40], 16, 'ambience', vent),
  S('sol', 'astro', [0, -.2, -57], [6, 15], 9, 'ambience', drives), S('sol', 'astro', [4.4, -.5, -60], [9, 22], 9, 'ambience', pips(880, [0, 7, 12], [3, 5], .12)), S('sol', 'ops', [-5.5, -.4, -45], [4, 12], 9, 'ambience', drives), S('sol', 'ops', [-3.1, -.4, -40], [10, 26], 9, 'ambience', relay),
  /* where people live */
  S('sol', 'mess', [-9.8, -.6, -7.4], [5, 12], 7, 'ambience', drip), S('sol', 'mess', [-9.6, -1.2, -2], [18, 44], 9, 'ambience', contactor, .5), S('sol', 'med', [8.6, -.5, -6], [1.05, 1.06], 6, 'ambience', monitor), S('sol', 'hib', [9.4, -.9, 5.6], [4.6, 5.6], 7, 'ambience', breathe), S('sol', 'hib', [3.8, -.9, 9], [5.0, 6.2], 6, 'ambience', breathe, .8), S('sol', 'hib', [6.6, .2, 11.6], [9, 21], 8, 'ambience', chirp), S('sol', 'lab', [10.4, -.5, 17], [24, 60], 10, 'ambience', spin), S('sol', 'lab', [4, -.5, 25], [8, 20], 9, 'ambience', chirp, .8),
  S('sol', 'life', [-9.6, -.8, 16], [2.2, 2.6], 9, 'engines', thump(74), .55), S('sol', 'life', [-9.4, -.6, 24], [5, 13], 9, 'ambience', gurgle), S('sol', 'life', [-4, .6, 20], [14, 30], 9, 'ambience', steam, .6), S('sol', 'stores', [6, -4.6, -2], [22, 60], 10, 'ambience', settle), S('sol', 'wash', [-4.4, -.6, 3], [9, 24], 5, 'ambience', drip),
  /* the machine. The pumps keep time with the heat */
  S('sol', 'engc', [0, -.4, 36.6], [5, 13], 11, 'ambience', relay), S('sol', 'engc', [-5.6, -.4, 33], [9, 24], 11, 'ambience', contactor, .8), S('sol', 'eng', [-6.2, -4.2, 44], [.95, .95], 26, 'engines', thump(58), 1, hot), S('sol', 'eng', [6.2, -4.2, 51], [.95, .95], 26, 'engines', thump(63), .9, hot), S('sol', 'eng', [5.8, 1.5, 41], [9, 26], 22, 'engines', steam, 1, hot), S('sol', 'eng', [-5, 2.6, 54], [6, 18], 22, 'engines', contactor, 1, hot), S('sol', 'gal', [-4.4, -.8, 60], [7, 19], 14, 'ambience', relay, 1, hot), S('sol', 'core', [0, -4.8, 68], [6, 15], 20, 'engines', groan, .8, hot),
  S('sol', 'bay', [6.6, -7, 12], [11, 28], 20, 'ambience', contactor), S('sol', 'bay', [-6.4, -4, 24], [16, 40], 20, 'ambience', steam, .7), S('sol', 'bay', [0, -4, 18], [20, 52], 24, 'ambience', settle), S('sol', 'tube', [0, 20, -22], [7, 18], 34, 'ambience', groan, .55), S('sol', 'tube', [0, 31, -22], [3.8, 4.2], 24, 'engines', thump(41), .4),
  /* the hull itself: a tick when the sun moves on, a long note when the field leans on it */
  S('sol', '', [-3, 1.4, -24], [26, 70], 40, 'ambience', settle), S('sol', '', [2, 1.4, 8], [30, 80], 40, 'ambience', settle), S('sol', '', [0, 2, -36], [6, 15], 60, 'ambience', groan, .75, warp), S('sol', '', [0, 2, 22], [7, 17], 60, 'ambience', groan, .75, warp),
  /* High Yard */
  S('yard', 'yops', [-66, -.6, -10], [5, 13], 11, 'dialogue', babble, .8), S('yard', 'yops', [-58, -.6, -4], [6, 16], 10, 'ambience', pips(1047, [0, 4, 9], [1, 3], .1)), S('yard', 'yops', [-68, 0, -3], [4, 12], 11, 'ambience', drives), S('yard', 'yops', [-60, .4, -12], [8, 20], 11, 'ambience', relay),
  S('yard', 'ygal', [-46, 9, -46], [15, 34], 46, 'engines', crane), S('yard', 'ygal', [-46, 9, 46], [18, 40], 46, 'engines', crane, .9), S('yard', 'ygal', [-42, 0, 8], [12, 34], 30, 'ambience', clank, .5), S('yard', 'ygal', [-54, 2.2, -20], [16, 38], 20, 'ambience', vent), S('yard', 'ygal', [-55.6, .4, -8], [22, 50], 16, 'dialogue', babble, .55),
  S('yard', 'ywsh', [-64, 0, -22], [9, 24], 16, 'ambience', impact), S('yard', 'ywsh', [-67, -.4, -30], [14, 32], 16, 'engines', spin, 1.2), S('yard', 'ywsh', [-59, -.6, -18], [7, 18], 14, 'ambience', settle), S('yard', 'ywsh', [-68, .4, -18], [16, 40], 14, 'ambience', steam),
  S('yard', 'ycor', [-53, .8, -58], [14, 34], 26, 'ambience', settle), S('yard', 'ytrs', [-53.5, .6, 38], [12, 30], 30, 'ambience', groan, .4), S('yard', 'ylock', [-53, .6, -78], [10, 24], 12, 'ambience', steam, .6), S('yard', 'ygw', [-36, .6, -31], [8, 20], 24, 'ambience', groan, .45)
];
/** how a room answers: how long it rings, and how much of it you hear */
const ROOM: [RegExp, string, number][] = [[/^(eng|core|bay|tube)$/, 'hall', .50], [/^(gal|stores|ywsh|ygal|ycup)$/, 'hall', .28], [/^(sp[abc]|st[fl]|hallq|ringl|ycor|ytrs|ygw|ygt)$/, 'tube', .42], [/^(lock[ps]|ylock)$/, 'tube', .55], [/./, 'room', .20]];
/* ------------------------------------------------------------------ what they say to each other out there. None of it is for you. */
const TALK: [string, string, number][] = [
  ['Yard traffic', 'Crane two, your load is swinging. Let it hang a minute.', 3], ['Crane two', 'Letting it hang.', 1], ['Yard traffic', 'Tug four, that is the wrong side of the truss again.', 3], ['Tug four', 'It is the side with the view.', 6], ['Ruth Abara', 'Who has the big torque wrench? It is not in the shop and it is not floating past my window.', 5], ['Rigger', 'Arm three greased. My gloves too.', 1], ['Yard traffic', 'Sunrise in two minutes. Visors down outside.', 3], ['Yard traffic', 'Sunset in two minutes. Tie down what you cannot see.', 3], ['Crane one', 'Panel nineteen is home. Twenty is not shy, send it.', 0], ['Rigger', 'There is a bolt out here with nobody’s name on it.', 1], ['Ruth Abara', 'Coolant line six is dry at the coupling. I want eyes on it, not opinions.', 5], ['Yard traffic', 'Welding on the after ring. Do not look at it because I told you not to.', 3], ['Tug four', 'Passing under SOLSTICE. She is bigger from down here.', 6], ['Yard traffic', 'Shift two, your soup is getting cold. It is a figure of speech.', 3], ['Rigger', 'Tether checked. Checked again.', 1], ['Ruth Abara', 'Eleven years I have been bolting that ship together. Nobody scratch her.', 5]
];
const LOUD: [string, string][] = [['gang', 'Gangway is moving. Stand clear of the end door.'], ['arm', 'Berthing arms are moving. Keep all tethers clear.'], ['lock', 'Pressure is changing in the deck lock. Check your seals.'], ['clamp', 'Deck clamps live. Keep your feet off the ring.']];
export class Sounds {
  private ch: { g: GainNode; f: BiquadFilterNode; p: StereoPannerNode | null; s: GainNode; o: AudioNode | null }[] = []; private i = 0; private n = 0; private talkT = 24; private heard = -1; private saidT: Record<string, number> = {}; private power = 0; private strainT = 0; count = 0; last = '';
  private channel(p: THREE.Vector3, far: number, bus: string, ear: THREE.Vector3, right: THREE.Vector3, wall: number) {
    const c = audio.c; if (!this.ch.length) for (let i = 0; i < 10; i++) { const g = c.createGain(), f = c.createBiquadFilter(), s = c.createGain(), P = c.createStereoPanner ? c.createStereoPanner() : null; f.type = 'lowpass'; g.connect(f); if (P) { f.connect(P); P.connect(s); } else f.connect(s); s.connect(audio.roomIn); audio.bus['sm' + i] = g; this.ch.push({ g, f, p: P, s, o: null }); }
    this.i = (this.i + 1) % this.ch.length; const C = this.ch[this.i], end = C.p || C.f, t = c.currentTime, d = p.distanceTo(ear); if (C.o !== audio.bus[bus]) { if (C.o) end.disconnect(C.o); end.connect(audio.bus[bus]); C.o = audio.bus[bus]; } C.f.frequency.setValueAtTime(clamp(15000 * Math.exp(-d / (far * .7)) * wall, 240, 15000), t); C.p?.pan.setValueAtTime(d > .4 ? clamp(p.clone().sub(ear).normalize().dot(right) * .85, -.85, .85) : 0, t); C.s.gain.setValueAtTime(clamp(.25 + d / far * .5, .25, .8), t); return { b: 'sm' + this.i, v: Math.max(0, 1 - Math.pow(d / far, 1.3)) / (1 + d / far * 2) };
  }
  private make(s: Spot, ear: THREE.Vector3, right: THREE.Vector3, k: number, wall: number) {
    const C = this.channel(s.p, s.far, s.b, ear, right, wall); if (C.v * k < .01) return; const near = C.v * k; s.f((f, a, d, v, ty = 'sine', f2, t = 0) => audio.tone(f, a, d, v * near, ty, f2 ?? f, t, C.b), (f, q, a, d, v, ty = 'bandpass', br = false, f2, t = 0) => audio.burst(f, q, a, d, v * near, ty, br ? audio.brown : audio.noise, f2 ?? f, t, C.b), s.v ?? 1, (n, v = 1, r = 1, t = 0) => { if (n.startsWith('motor:')) audio.run('servo', v * near, +n.slice(6), C.b); else audio.one(n, v, { b: C.b, r, t, k: near }); }, (f0, n, v) => audio.mumble(C.b, v * near, f0, n)); this.count++; this.last = s.r;
  }
  /** where: 'sol', 'yard' or '' (outside, or somewhere else altogether). `near`: the rooms whose doors stand open to yours */
  update(dt: number, where: 'sol' | 'yard' | '', room: string, ear: THREE.Vector3, right: THREE.Vector3, near: Set<string>) {
    if (!audio.ready) return; if (!where) { audio.room('', 0); return; } const q = ROOM.find(r => r[0].test(room || 'x'))!; audio.room(q[1], q[2]);
    for (const s of SPOTS) { if (s.s !== where) continue; if ((s.next -= dt) > 0) continue; const k = s.on ? s.on() : 1; /* a pump goes round faster the more heat there is */ s.next = (s.e[0] + (s.e[1] - s.e[0]) * R()) / (s.on && s.e[0] === s.e[1] ? clamp(.45 + k * .7, .4, 1.5) : 1); if (k < .04) continue; const here = !s.r || s.r === room, open = here || near.has(s.r); if (!open && s.b !== 'engines') continue; this.make(s, ear, right, k * (here ? 1 : open ? .6 : .22), here ? 1 : open ? .55 : .10); }
    if (where === 'sol') { /* the steel follows the reactor up and down */ const d = Math.abs(W.power - this.power); this.power += clamp(W.power - this.power, -dt * .2, dt * .2); if (d > .06 && (this.strainT -= dt) < 0) { this.strainT = 1.2 + 2.2 * R(); const z = room === 'bridge' ? -30 : 30; this.make({ s: 'sol', r: '', p: V((R() - .5) * 8, 2, z + R() * 18), e: [1, 1], far: 70, b: 'engines', f: groan, v: .9, next: 0 }, ear, right, clamp(d * 3), .8); } }
  }
  /** the yard goes about its work, and warns before anything heavy moves */
  yard(dt: number, on: boolean, free: boolean, m: { gang: boolean; arm: boolean; clamp: boolean; lock: boolean }, say: (who: string, s: string, voice: number, loud: boolean) => void) {
    if (!on) return; for (const [k, s] of LOUD) { this.saidT[k] = (this.saidT[k] ?? 0) - dt; if ((m as any)[k] && this.saidT[k] <= 0) { this.saidT[k] = 40; audio.play('chime', .5); say('High Yard', s, 5, true); this.talkT = Math.max(this.talkT, 14); return; } if ((m as any)[k]) this.saidT[k] = Math.max(this.saidT[k], 12); }
    if (!free || settings.dialogue < .02) { this.talkT = Math.max(this.talkT, 9); return; } if ((this.talkT -= dt) > 0) return; const again = TALK[(this.n + 1) % TALK.length], [who, s, v] = TALK[this.n]; this.n = (this.n + 1) % TALK.length; this.talkT = /^(Crane two|Tug four)$/.test(again[0]) && /^Yard/.test(who) ? 5 : 38 + 40 * R(); say(who, s, v, false);
  }
}
