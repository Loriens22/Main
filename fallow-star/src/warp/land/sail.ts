import './sail.css';
import { h } from '../../game/ui';
import { audio } from '../../core/audio';
import { smooth } from '../../core/globals';
import type { Petrel } from './petrel';
import { DOOR, DOOR2 } from './seramap';
/** What the one at the wheel can read: speed, heading, height, the lever, where the wind is. And the question in front of the door */
export class SailStrip {
  private r = h('div', 'sail'); private b: Record<string, HTMLElement> = {}; private lev: HTMLElement; private wd: SVGElement; private ask: HTMLElement; private chk: HTMLElement; private say: HTMLElement; private last: Record<string, string> = {}; private t = 0;
  constructor(public P: Petrel) {
    const s = h('div', 'strip'), cell = (k: string, n: string) => { const v = h('b'); this.b[k] = v; const c = h('div', 'c', [h('i', '', n), v]); s.append(c); return c; }; const l = h('div', 'c lev'); l.innerHTML = '<u></u><s></s>'; this.lev = l.firstChild as HTMLElement; s.append(l); cell('spd', 'Speed'); cell('hdg', 'Heading'); cell('hgt', 'Under her'); const c = h('div', 'c'); c.innerHTML = '<svg class="rose" viewBox="0 0 46 46"><circle cx="23" cy="23" r="20"/><path class="d" d="M23 17v12"/><path d="M23 14l-4.500 7h9z" fill="#ffd9a4" stroke="none"/><g class="g"><path class="w" d="M23 1l5 9h-10z"/></g></svg>'; this.wd = c.querySelector('.g')!; s.append(c); cell('wnd', 'Wind'); this.say = h('div', 'say'); this.chk = h('div'); this.ask = h('button', 'ask', [h('strong', '', 'ENTER STILLWATER FOLD'), this.chk]); this.ask.onpointerdown = e => { e.stopPropagation(); audio.init(); this.P.answer(); }; this.r.append(s, this.say, this.ask); P.g.ui.el.hud.append(this.r);
  }
  private set(k: string, v: string) { if (this.last[k] === v) return; this.last[k] = v; this.b[k].innerHTML = v; }
  update(dt: number) {
    const P = this.P, g = P.g, on = P.on && !g.ui.panel && !g.ui.menuOn && !g.freeCam; this.r.classList.toggle('on', on); if (!on) { this.ask.classList.remove('go'); return; } const H = P.hull, L = P.L; if ((this.t -= dt) > 0) return; this.t = .1;
    const deg = Math.round(((180 - H.h * 57.2958) % 360 + 360) % 360) % 360; this.set('spd', `${Math.abs(H.knots).toFixed(0)}<small>kn</small>`); this.set('hdg', `${String(deg).padStart(3, '0')}<small>${['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW'][Math.round(deg / 45) % 8]}</small>`); const air = H.medium === 'air'; this.set('hgt', air ? `${Math.max(0, H.p.y).toFixed(0)}<small>m of air</small>` : `${Math.max(0, H.p.y - P.bottom()).toFixed(0)}<small>m of water</small>`); this.set('wnd', `${L.wind.toFixed(0)}<small>m/s</small>`); const a = Math.atan2(L.dir.x, L.dir.z); this.wd.setAttribute('transform', `rotate(${(-(a - H.h) * 57.2958 + 180).toFixed(0)} 23 23)`);
    const k = H.helm.thr, z = 71.4; this.lev.style.top = (k > 0 ? z - k * z : z) + '%'; this.lev.style.height = Math.abs(k) * (k > 0 ? z : 100 - z) + '%'; const D = P.side ? DOOR2 : DOOR, d = Math.hypot(H.p.x - D.x, H.p.z - D.z); const t = P.thru ? P.thru.t < 3 ? 'Link is good. Hands off the wheel, if you like' : P.thru.t > 22 ? 'Coming out' : 'In the Fold' : P.moored ? 'Made fast. Push forward to cast off, or ask the autopilot' : P.goal === 'song' ? 'Autopilot: following the leviathan' : P.goal ? `Autopilot: ${P.goal === (P.side ? 'cloud' : 'sea') ? P.side ? 'to Quiet Haven' : 'to Halcyon Platform' : `through the Fold, ${d > 950 ? (d / 1000).toFixed(1) + ' km' : Math.round(d / 10) * 10 + ' m'} to the door`}` : P.canDock >= 0 ? 'Slow enough to be made fast' : !P.side && P.canFly && H.medium === 'sea' && H.vaneTo === 0 ? 'The field would carry her here. Vanes out?' : ''; if (t !== this.last.say) { this.last.say = t; this.say.textContent = t; }
    const q = P.asked; this.ask.classList.toggle('go', q); if (q) { const c = P.check(), s = c.map(x => +x[1]).join(''); if (s !== this.last.chk) { this.last.chk = s; this.chk.replaceChildren(...c.map(([n, ok]) => h('span', ok ? 'ok' : '', n))); } } void smooth;
  }
  dispose() { this.r.remove(); }
}
