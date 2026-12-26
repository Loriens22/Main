import * as THREE from 'three';
import type { Dive } from './dive';
import type { Animal } from './minds';
import type { LyraState } from './land_lyra';
import { R_ as RM, inR } from './realm_lyra';
import { voice } from './voice';
import { clamp, smooth } from '../core/globals';
/** What the Understorey does to the car, and for it */
const V3 = THREE.Vector3, _a = new V3(), _b = new V3(), _c = new V3(), UP = new V3(0, 1, 0), R = Math.random;
/** being taken to the Compost: seconds since the lid went down */
interface Bag { t: number; done: boolean } const BAGS = new WeakMap<LyraState, Bag>();
/** what an Understudy finds worth looking at */
const BITS = ['the aerial', 'a wheel nut', 'one of the mirrors', 'the sound of your horn', 'a square inch of paint', 'the small lamp by the number plate'];
const joint = (a: Animal, n: string, o: THREE.Vector3) => { const j = a.b?.j[n]; return j ? j.b.getWorldPosition(o) : o.copy(a.p); };
/** a hint, once ever */
const once = (d: Dive, k: string, s: string) => { const S = d.s as any; S.hints ??= {}; if (S.hints[k]) return; S.hints[k] = 1; d.hud.small(s); };
export function folk(d: Dive, e: string, a: Animal) {
  const s = d.s, c = d.craft, S = d.set.state as LyraState, id = a.sp.id; const give = (h: number, q: number) => { if (h) c.hull = Math.min(100, c.hull + h); if (q) c.charge = Math.min(c.spec.charge, c.charge + c.spec.charge * q); };
  switch (e) {
    case 'planted': d.fx.silt(a.p, 5, .5, .3); d.line('planted', 140); break;
    case 'settled': d.line('settled', 160); break;
    case 'wafted': d.fx.silt(_a.copy(c.p).add(_b.set((R() - .5) * 9, -.8, (R() - .5) * 9)), 2, 1.4, .5); break;
    case 'smoked': { joint(a, 'cens_04', _a); d.fx.puff({ n: 1, at: _a, r: .2, v: _b.set(0, .25, 0), s: .3, life: 7, size: .7, grow: 3, k: 0, col: 0xffd070, a: .24, rise: .1, drag: .8 }); d.fx.puff({ n: 1, at: _a, r: .5, s: .5, life: 5, size: .05, k: 2, col: 0xffd880, a: .9, drag: .6 }); if (a.p.distanceTo(c.p) < 30) d.line('sexton', 200); break; }
    case 'censed': d.h.toast(`${a.sp.name}: has forgotten what it came for`, 'log'); d.line('censed', 120); break;
    case 'foamed': if (a.hand) d.fx.puff({ n: 2, at: _a.copy(a.hand).lerp(a.p, .25), r: .3, v: _b.set(0, .3, 0), s: .5, life: 2.6, size: .13, grow: 1.4, k: 3, col: 0xfff2f4, a: .8, rise: .1, drag: 1.4 }); if (R() < .16) voice.play('squelch', .3, a.p, 30); break;
    case 'washed': give(26, 0); d.h.toast('Washed, dried and waxed. Hull +26', 'log'); d.line('washed', 200); d.h.save(); break;
    case 'told': d.startle = Math.max(d.startle, .7); d.h.toast('It has told everybody', 'bad'); d.line('told', 90); once(d, 'eyeseed', 'Eyeseeds cry out when something goes past them fast'); break;
    case 'woken': d.quake = Math.max(d.quake, .22); d.line('woken', 160); break;
    case 'copied': d.line('copied', 160); break; case 'knocked': voice.play('thud', .5, a.p, 60); d.quake = Math.max(d.quake, .03); break;
    case 'cutting': { const n = Math.min(2, s.parts); s.parts -= n; voice.play('grab', .8); d.h.toast('It has taken a cutting: ' + BITS[Math.floor(R() * BITS.length)] + (n ? `. And ${n} seeds` : ''), 'bad'); d.line('cutting', 160); break; }
    case 'unfolded': voice.play('unfold', 1.1, a.p, 80); d.line('bride', 160); once(d, 'bride', 'A Bride will leave anything for a bee'); break; case 'danced': d.line('danced', 120); break;
    case 'noticed': if (id === 'gardener') { d.line('gardener', 90); once(d, 'gardener', 'Lamps out, stand still: he takes you for something planted'); } else if (id === 'weaver') { d.line('weaver', 120); once(d, 'weaver', 'The flower turns to light. Yours'); } else if (id === 'bramblehound') { d.line('hounds', 120); once(d, 'hounds', 'Hounds lie down for the beat. Be standing still when they get up'); } break;
    case 'forgot': d.h.toast('They have forgotten which one you were', 'log'); d.line('forgot', 100); break; case 'blind': d.line('blind', 90); break;
    case 'spun': for (let i = 0; i < 3; i++) d.fx.puff({ n: 8, at: c.p, r: 1.6, s: .6, life: 3, size: .5, k: 0, col: 0xf4f0ea, a: .35, drag: 1.6 }); voice.play('shuttle', 1, a.p, 60); break;
    /* bark comes off first */ case 'crumbled': case 'shed': _a.copy(a.p0).addScaledVector(a.s.n, .5); d.fx.grit(_a, e === 'shed' ? 3 : 16, 1.6 * a.k, 2.2, .09, 0x6a4a30); if (e === 'crumbled') { d.fx.silt(_a, 8, 1.4, .6); once(d, 'radicle', 'It hears wheels. Stop, and mean it'); d.line('radicle', 130); d.quake = Math.max(d.quake, .10 * (1 - clamp(a.p0.distanceTo(c.p) / 40))); } break;
    case 'burstwall': _a.copy(a.p0).addScaledVector(a.s.n, .6); d.fx.grit(_a, 90, 1.5 * a.k, 7, .16, 0x5a3c26); d.fx.puff({ n: 30, at: _a, r: 1.4 * a.k, v: _b.copy(a.s.n).multiplyScalar(6), s: 3, life: 3.4, size: 1.1, k: 0, col: 0x8a6a4a, a: .5, rise: .1, drag: 1.5 }); voice.play('rock', 1.3, a.p0, 140); d.quake = Math.max(d.quake, .4 * (1 - clamp(a.p0.distanceTo(c.p) / 60))); break;
    case 'watered': give(16, .25); d.fx.puff({ n: 60, at: _a.copy(c.p).addScaledVector(UP, 4), r: 1.6, v: _b.set(0, -5, 0), s: 1, life: 1.5, size: .09, k: 2, col: 0xbfe4ff, a: .8, drag: .1 }); voice.play('splash', .8, c.p, 60); d.h.toast('Watered. Hull +16, charge +25 %', 'log'); d.line('watered', 200); d.h.save(); break;
    case 'snipped': voice.play('clink', 1.2, c.p, 90); d.fx.grit(_a.copy(c.p), 24, 1.6, 5, .08, 0x8a8a7a); break;
    case 'picked': d.h.toast('Drive hard, or boost, to get out of the glove', 'bad'); d.line('picked', 60); break; case 'dropped': d.h.toast('Dropped. Mind the landing', 'log'); break;
    case 'basket': if (S && !BAGS.get(S)) { BAGS.set(S, { t: 0, done: false }); voice.play('grab', 1.2); d.line('basket', 30); } break;
    case 'asked': d.line('asked', 160); once(d, 'mother', 'She does not like noise. Come slowly, stop by the hand'); break;
    case 'fed': give(30, 1); d.h.toast('You have eaten. Hull +30, charge full', 'log'); d.line('fed', 200); d.h.save(); break; case 'lulled': d.line('lulled', 120); break;
    case 'putback': voice.play('thud', .9); d.kick(.6); d.h.toast(id === 'mothermould' ? 'Not that. Put it back' : 'Put back', 'bad'); d.line('putback', 90); break;
  }
}
/** what the animals are told, every frame; and the way to the Compost */
export function tendLyra(d: Dive, S: LyraState, dt: number) {
  const F = d.fauna; F.dive = d; /* one note of the sounder is a hum, near enough */ const hum = d.son.age < 7 && !d.docked ? 1 : 0; F.music = hum; const B = BAGS.get(S); if (B) { B.t += dt; const c = d.craft; d.h.black(B.t < 1 ? smooth(0, .9, B.t) : smooth(3.4, 2.1, B.t)); if (!B.done) { c.v.set(0, 0, 0); if (B.t > 1.2) { B.done = true; const q = inR(RM.comp, 66, 30, 44), f = d.view.realm.floor(q[0], q[1], q[2], 60); c.place(_c.set(q[0], (f ?? RM.comp.y) + 2.6, q[2]), 2.2); d.harm(9, 'fall', null); voice.play('thud', 1.2); d.jobs.event('composted', null as any); } } if (B.t > 3.6) { d.h.black(0); BAGS.delete(S); d.hud.note('The Compost', 'What did not grow here comes here. It is where everything else comes from.'); } }
}
