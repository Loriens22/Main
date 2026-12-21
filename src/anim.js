// Clip library (delta-coded int16 channels) and the layered pose sampler shared by all humanoids.
export const BN = ['hips', 'spine', 'chest', 'chest2', 'neck', 'head', 'clavL', 'armL', 'foreL', 'handL', 'clavR', 'armR', 'foreR', 'handR', 'thighL', 'shinL', 'footL', 'toeL', 'thighR', 'shinR', 'footR', 'toeR'];
const NB = 22, CH = 4 + NB * 4;
export const MASK = { full: new Float32Array(NB).fill(1), upper: new Float32Array(BN.map(b => /^(chest|clav|arm|fore|hand|neck|head)/.test(b) ? 1 : b === 'spine' ? .6 : 0)), armR: new Float32Array(BN.map(b => /(clav|arm|fore|hand)R/.test(b) ? 1 : 0)), armL: new Float32Array(BN.map(b => /(clav|arm|fore|hand)L/.test(b) ? 1 : 0)), arms: new Float32Array(BN.map(b => /(clav|arm|fore|hand)/.test(b) ? 1 : 0)), lower: new Float32Array(BN.map(b => /^(hips|thigh|shin|foot|toe)/.test(b) ? 1 : 0)) };
export class AnimLib {
  constructor(buf, meta) {
    this.fps = meta.fps; this.clips = {}; for (const k in meta.clips) { const c = meta.clips[k], d = new Int16Array(buf, c.off, c.n * CH).slice(); for (let ch = 0; ch < CH; ch++) { let a = 0; const o = ch * c.n; for (let i = 0; i < c.n; i++) { a = (a + d[o + i]) << 16 >> 16; d[o + i] = a; } } this.clips[k] = { name: k, n: c.n, dur: (c.loop ? c.n : c.n - 1) / meta.fps, loop: c.loop, speed: c.speed, d }; }
  }
  get(n) { const c = this.clips[n]; if (!c) { console.warn('missing clip', n); return this.clips.idle; } return c; }
  // blend one clip sample into pose P (22 quats + 3 root) with weight w and per-bone mask
  mix(c, t, P, w, M, root = 1) {
    const n = c.n, d = c.d; let f = t * this.fps, i, j; if (c.loop) { f %= n; if (f < 0) f += n; i = f | 0; j = i + 1 === n ? 0 : i + 1; } else { f = f < 0 ? 0 : f > n - 1 ? n - 1 : f; i = f | 0; j = i + 1 < n ? i + 1 : i; } const u = f - i, k = 1 / 32767;
    for (let b = 0; b < NB; b++) {
      const wb = w * M[b]; if (wb <= .0005) continue; let o = (4 + b * 4) * n; const ax = d[o + i], bx = d[o + j]; o += n; const ay = d[o + i], by = d[o + j]; o += n; const az = d[o + i], bz = d[o + j]; o += n; const aw = d[o + i], bw = d[o + j]; const s = ax * bx + ay * by + az * bz + aw * bw < 0 ? -1 : 1; let x = (ax + (bx * s - ax) * u) * k, y = (ay + (by * s - ay) * u) * k, z = (az + (bz * s - az) * u) * k, q = (aw + (bw * s - aw) * u) * k; const p = b * 4;
      if (wb < .9995) { const g = P[p] * x + P[p + 1] * y + P[p + 2] * z + P[p + 3] * q < 0 ? -1 : 1; x = P[p] + (x * g - P[p]) * wb; y = P[p + 1] + (y * g - P[p + 1]) * wb; z = P[p + 2] + (z * g - P[p + 2]) * wb; q = P[p + 3] + (q * g - P[p + 3]) * wb; } const l = 1 / Math.sqrt(x * x + y * y + z * z + q * q); P[p] = x * l; P[p + 1] = y * l; P[p + 2] = z * l; P[p + 3] = q * l;
    }
    const wr = w * M[0] * root; if (wr > 0) for (let a = 0; a < 3; a++) { const o = a * n, v = (d[o + i] + (d[o + j] - d[o + i]) * u) / 8192; P[88 + a] += (v - P[88 + a]) * wr; }
  }
}
const E = (o) => o; // morph presets, values 0..1
export const FACE = { calm: E({}), neutral: E({}), shout: E({ browDown: .45, wide: .3, sneer: .15 }), rage: E({ browDown: 1, sneer: .55, wide: .45, frown: .3 }), scold: E({ browDown: .7, frown: .3 }), angry: E({ browDown: .85, sneer: .3, frown: .3 }), panic: E({ browUp: .9, wide: .9, browSad: .4 }), triumph: E({ smile: .7, browUp: .4, squint: .2 }), laugh: E({ smile: 1, squint: .6 }), joy: E({ smile: .85, browUp: .3, squint: .25 }), dry: E({ frown: .25, squint: .3, browDown: .15 }), quiet: E({ frown: .35, browSad: .35 }), stern: E({ browDown: .5, frown: .25, squint: .25 }), pain: E({ browSad: .9, squint: .7, frown: .4, sneer: .25 }), cry: E({ browSad: 1, frown: .6, squint: .4 }), lazy: E({ squint: .35, smile: .2 }), dizzy: E({ browUp: .5, browSad: .3, squint: .3 }), disgust: E({ sneer: 1, frown: .5, squint: .4, browDown: .3 }), sly: E({ smirk: .9, squint: .35, browUp: .25 }), smug: E({ smirk: 1, squint: .4 }), eerie: E({ wide: 1, smile: .8, browDown: .4 }), sick: E({ browSad: .8, frown: .7, puff: .35, squint: .4 }), proud: E({ smile: .5, squint: .2, browUp: .2 }), displeased: E({ frown: .55, browDown: .35, squint: .25 }), ko: E({ blinkL: 1, blinkR: 1, frown: .2 }), sleep: E({ blinkL: 1, blinkR: 1 }), blank: E({ browUp: .35, wide: .25 }) };
