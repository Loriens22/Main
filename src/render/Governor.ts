/*
 * Adaptive quality (Part 13): holds the frame rate on whatever device the game runs on.
 *
 * Every rendered frame's interval is measured. Over windows of 40 frames the governor takes the 80th percentile: if
 * two windows in a row are slower than the target, it steps down one level (two if far slower); after a stretch at
 * the target it tries the level above again, and waits twice as long before the next try if that step had to be
 * undone (no back-and-forth). Each level lowers the drawing resolution and pulls in the plants' close-up and near
 * tiers (the two things that decide a frame's cost on a phone: pixels shaded and triangles drawn); the preset's other
 * choices stay as they are.
 *
 * The target is 55 frames a second (a little under a 60 Hz display's rate, so that vsync jitter does not count as
 * slow); with a frame-rate cap it is the cap. If two steps down bring no gain at all, the limit is not the GPU (a
 * phone's battery saver holding the browser at 30 frames a second, say): the governor goes back up and takes the
 * rate it sees as its target. Long hitches (loading, a tab in the background) are ignored.
 */

export interface GovLevel { res: number; lod: number }

export const GOV_LEVELS: GovLevel[] = [
  { res: 1.0, lod: 1.0 },
  { res: 0.87, lod: 1.0 },
  { res: 0.76, lod: 0.85 },
  { res: 0.67, lod: 0.72 },
  { res: 0.58, lod: 0.62 },
  { res: 0.5, lod: 0.52 },
];

export class Governor {
  level = 0;
  enabled = true;
  /** held at its level whatever the frames (the benchmark measures at fixed quality) */
  locked = false;
  /** called when the level changes */
  onChange: ((l: GovLevel, level: number) => void) | null = null;
  private win: number[] = [];
  private winT = 0;
  private slow = 0;
  private goodT = 0;
  private probeWait = 6;
  private upAt = -1e9;
  private t = 0;
  private holdT = 0;
  /** the first step of a series down: its level and the frame time that caused it */
  private series: { level: number; p80: number } | null = null;
  /** a frame time the device cannot beat whatever is drawn (ms; 0: none seen) */
  private floor = 0;
  /** the last window's 80th percentile (ms) */
  last = 0;

  get current() { return GOV_LEVELS[this.level]; }

  /** set the level directly */
  set(level: number) {
    const l = Math.max(0, Math.min(GOV_LEVELS.length - 1, level));
    if (l === this.level) return;
    this.level = l;
    this.onChange?.(GOV_LEVELS[l], l);
  }

  /** ignore the next `s` seconds of frames (loading, a zone switch) */
  hold(s: number) {
    this.holdT = Math.max(this.holdT, s);
    this.win = []; this.winT = 0; this.slow = 0;
  }

  reset() {
    this.win = []; this.winT = 0; this.slow = 0; this.goodT = 0; this.probeWait = 6; this.series = null; this.floor = 0;
    this.set(0);
  }

  /** one rendered frame: its interval (s) and the frame-rate cap (0: none) */
  frame(dt: number, cap: number) {
    this.t += dt;
    if (this.holdT > 0) { this.holdT -= dt; return; }
    if (!this.enabled || this.locked || dt <= 0 || dt > 0.25) return;
    this.win.push(dt * 1000);
    this.winT += dt;
    if (this.win.length < 40) return;
    const w = this.win.sort((a, b) => a - b);
    const p80 = w[Math.floor(w.length * 0.8)];
    this.last = p80;
    const span = this.winT;
    this.win = [];
    this.winT = 0;
    const target = Math.max(cap > 0 ? 1000 / cap : 1000 / 55, this.floor);
    if (p80 > target * 1.18) {
      this.goodT = 0;
      // two levels down and no faster: the limit is elsewhere (the display, a battery saver)
      if (this.series && this.level >= this.series.level + 2 && p80 > this.series.p80 * 0.93) {
        this.floor = p80 * 1.04;
        const back = this.series.level;
        this.series = null;
        this.slow = 0;
        this.set(back);
        return;
      }
      if (++this.slow >= 2 || p80 > target * 1.8) {
        this.slow = 0;
        // a step up that did not hold: wait longer before trying again
        if (this.t - this.upAt < 4) this.probeWait = Math.min(64, this.probeWait * 2);
        if (!this.series) this.series = { level: this.level, p80 };
        this.set(this.level + (p80 > target * 1.8 ? 2 : 1));
      }
    } else {
      this.slow = 0;
      this.series = null;
      if (p80 <= target * 1.05 && this.level > 0) {
        this.goodT += span;
        if (this.goodT >= this.probeWait) {
          this.goodT = 0;
          this.upAt = this.t;
          this.set(this.level - 1);
        }
      } else this.goodT = 0;
    }
  }
}
