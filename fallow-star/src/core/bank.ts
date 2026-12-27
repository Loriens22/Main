import index from './bank.json';
/** The sounds themselves. They are worked out ahead of time by tools/sound (struck plates, stick and slip, bubbles, one bang of an engine after another) and come in five packs; a take is unpacked when it is first wanted, and those everybody needs are unpacked early */
interface Entry { p: string; v: [number, number, number, number][]; l?: number; m?: number }
const IX = (index as unknown as { s: Record<string, Entry>; v: Record<string, string>; pre: number }), PRE = IX.pre;
export interface Take { b: AudioBuffer; /** loudness it was made for */ g: number; /** where the first of it is, past what the packing put in front */ at: number; /** a loop runs between these */ a: number; z: number }
export class Bank {
  private raw = new Map<string, Promise<ArrayBuffer | null>>(); private takes = new Map<string, Take | Promise<Take | null>>(); private last = new Map<string, number>(); private used = new Map<string, number>(); ctx!: BaseAudioContext; private n = 0; /** how many may lie unpacked at once */ cap = 190;
  has(n: string) { return n in IX.s; } loops(n: string) { return !!IX.s[n]?.l; }
  pack(p: string) { let r = this.raw.get(p); if (!r) { r = fetch(`${import.meta.env.BASE_URL}snd/${p}.bin?v=${IX.v[p]}`).then(q => q.ok ? q.arrayBuffer() : null).catch(() => null).then(q => { if (!q) this.raw.delete(p); return q; }); this.raw.set(p, r); } return r; }
  private async unpack(n: string, i: number): Promise<Take | null> {
    const e = IX.s[n], q = await this.pack(e.p); if (!q) return null; const [o, l, g, d] = e.v[i]; const b = await new Promise<AudioBuffer | null>(r => { try { const p = this.ctx.decodeAudioData(q.slice(o, o + l), r, () => r(null)); (p as any)?.catch?.(() => { }); } catch { r(null); } }); if (!b) return null;
    if (e.l) return { b, g, at: 0, a: PRE - .02, z: PRE - .02 + d }; const x = b.getChannelData(0), y = b.numberOfChannels > 1 ? b.getChannelData(1) : x; let k = 0; while (k < x.length && Math.abs(x[k]) < .004 && Math.abs(y[k]) < .004) k++; return { b, g, at: Math.max(0, k / b.sampleRate - .0015), a: 0, z: 0 };
  }
  /** a take that is ready now, or else a promise of it */
  get(n: string, i = this.next(n)): Take | Promise<Take | null> { const k = n + '/' + i; this.used.set(k, ++this.n); let t = this.takes.get(k); if (!t) { t = this.unpack(n, i).then(r => { if (r) this.takes.set(k, r); else this.takes.delete(k); return r; }); this.takes.set(k, t); if (this.takes.size > this.cap) this.tidy(); } return t; }
  /** never the same take twice running */
  private next(n: string) { const m = IX.s[n].v.length; if (m < 2) return 0; const l = this.last.get(n) ?? -1; let i = Math.floor(Math.random() * (l < 0 ? m : m - 1)); if (l >= 0 && i >= l) i++; this.last.set(n, i); return i; }
  /** what has not been heard for longest goes back in its box */
  private tidy() { const L = [...this.takes.entries()].filter(([, t]) => !(t instanceof Promise)).sort((a, b) => (this.used.get(a[0]) ?? 0) - (this.used.get(b[0]) ?? 0)); for (let i = 0; i < 40 && i < L.length - this.cap / 2; i++) this.takes.delete(L[i][0]); }
  /** unpacks a list a little at a time, while nothing is waiting for it */
  async ready(L: string[], all = false) { for (const n of L) { const e = IX.s[n]; if (!e) continue; for (let i = 0; i < (all ? e.v.length : Math.min(2, e.v.length)); i++) { await this.get(n, i); if (!all) await new Promise(r => setTimeout(r, 12)); } } }
  names(p?: string) { return Object.keys(IX.s).filter(n => !p || IX.s[n].p === p); }
  forget() { this.takes.clear(); }
  /** the instruments: which of its notes lies nearest */
  note(pre: string, midi: number) { let b = '', d = 1e9; for (const n in IX.s) { const m = IX.s[n].m; if (m === undefined || !n.startsWith(pre)) continue; const q = Math.abs(m - midi); if (q < d) { d = q; b = n; } } return { n: b, m: IX.s[b]?.m ?? 60 }; }
}
