// Versioned saves, separate per edition; writes never throw and never touch other keys.
import { CFG, TIERS } from './config.js';
const K = { ny: 'lelyaGosha.newYear.save', og: 'lelyaGosha.original.save', set: 'lelyaGosha.settings' };
export const DEFSET = { master: .9, music: .7, voice: 1, sfx: .85, sens: 1, invert: false, subs: 'bg', subSize: 1, shake: 1, flash: 1, motion: 0, blood: 0, horror: 1, tier: 'auto', touchScale: 1, touchOp: .8, lefty: false, steer: 'stick', cue: 'song', haptic: 1, full: 1, seen: {}, toggleRun: false, keys: {} };
const get = k => { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } }, put = (k, v) => { try { const t = JSON.stringify(v); localStorage.setItem(k + '.tmp', t); localStorage.setItem(k, t); localStorage.removeItem(k + '.tmp'); return true; } catch { return false; } };
const tidy = s => { if (s.tier !== 'auto' && !TIERS[s.tier]) s.tier = 'auto'; for (const k in DEFSET) if (s[k] === null || typeof s[k] !== typeof DEFSET[k]) s[k] = DEFSET[k]; return s; };
export const loadSettings = () => tidy({ ...DEFSET, ...get(K.set) }), saveSettings = s => put(K.set, s);
export const fresh = () => ({ edition: 'ny', saveVersion: CFG.version, stage: 'ny01', heroes: ['marga'], hero: 'marga', flags: {}, route: 0, car: { dents: 0, crack: 0, doorFL: 0, luggage: 0, dirt: .5, health: 100 }, party: {}, war: { won: 0, lost: 0, draw: 0, best: 0 }, siege: { level: 0, unlocked: 1, best: [0, 0, 0], done: 0 }, clean: [], chapters: [], seed: (Math.random() * 1e9) | 0, time: 0 });
export class Save {
  constructor() { this.k = K.ny; this.d = null; }
  use(ed) { this.k = K[ed]; this.d = null; }
  peek() { const d = get(this.k) || get(this.k + '.tmp'); if (!d) return null; if (typeof d !== 'object' || !d.stage || d.saveVersion > CFG.version) return null; const f = fresh(), r = { ...f, ...d }; for (const k of ['flags', 'car', 'party', 'war', 'siege']) r[k] = { ...f[k], ...(d[k] || {}) }; for (const k of ['heroes', 'clean', 'chapters']) if (k in f && !Array.isArray(r[k])) r[k] = f[k]; if (!Array.isArray(r.siege.best)) r.siege.best = [0, 0, 0]; return r; }
  start() { this.d = fresh(); this.write(); return this.d; }
  load() { this.d = this.peek() || fresh(); return this.d; }
  write() { if (this.d) this.ok = put(this.k, this.d); return this.ok; }
  stage(s) { this.d.stage = s; this.write(); }
  flag(k, v = 1) { this.d.flags[k] = v; this.write(); }
  chapter(id) { if (!this.d.chapters.includes(id)) this.d.chapters.push(id); }
  unlock(...h) { for (const x of h) if (!this.d.heroes.includes(x)) this.d.heroes.push(x); }
}
