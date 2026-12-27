import { bus, settings, saveSettings } from './globals';
/** The whole screen for the picture. A browser gives it only to a finger or a key, and takes it back when it likes; an iPhone gives it to no page at all, only to one that was put on the home screen. */
const D = document as any, E = document.documentElement as any;
class Wide {
  /** opened from the home screen: there is no browser round it any more */
  app = matchMedia('(display-mode: fullscreen), (display-mode: standalone)').matches || (navigator as any).standalone === true;
  can = !!(E.requestFullscreen || E.webkitRequestFullscreen) && D.fullscreenEnabled !== false && D.webkitFullscreenEnabled !== false;
  ios = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  private lamp: any = null; private want = false;
  get on() { return !!(D.fullscreenElement || D.webkitFullscreenElement); }
  constructor() { for (const n of ['fullscreenchange', 'webkitfullscreenchange']) document.addEventListener(n, () => { bus.emit('wide', this.on); if (this.on) this.turn(); }); document.addEventListener('visibilitychange', () => { if (!document.hidden && this.want) this.awake(true); }); }
  /** must be called from a tap or a key */
  async set(on: boolean) { if (!this.can || on === this.on) return this.on; try { if (on) await (E.requestFullscreen ? E.requestFullscreen({ navigationUI: 'hide' }) : E.webkitRequestFullscreen()); else await (D.exitFullscreen ? D.exitFullscreen() : D.webkitExitFullscreen()); settings.wide = on; saveSettings(); } catch { /* not now: the button is still there */ } return this.on; }
  /** lying down is how the hands fit best; whoever plays upright says so in the settings */
  turn() { const o = (screen as any).orientation; try { if (settings.lie && this.on) o?.lock?.('landscape')?.catch?.(() => { }); else o?.unlock?.(); } catch { /* a computer has nothing to turn */ } }
  /** a phone that is not touched for half a minute goes dark, and a landing takes longer than that */
  async awake(on: boolean) { this.want = on; try { if (on) { if (!this.lamp && !document.hidden) { this.lamp = await (navigator as any).wakeLock?.request('screen') ?? null; this.lamp?.addEventListener('release', () => { this.lamp = null; }); } } else { const l = this.lamp; this.lamp = null; await l?.release(); } } catch { this.lamp = null; } }
}
export const wide = new Wide();
