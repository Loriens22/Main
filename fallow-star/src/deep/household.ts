import * as THREE from 'three';
import type { Dive } from './dive';
import type { Animal } from './minds';
import type { MarsState } from './land_mars';
import { LAKE } from './realm_mars';
import { voice } from './voice';
import { clamp } from '../core/globals';
/** What the household does to the car, and what comes of it */
const V3 = THREE.Vector3, _a = new V3(), _b = new V3(), _c = new V3(), UP = new V3(0, 1, 0), R = Math.random;
/** things on a tray: what it says, what it is worth */
const TRAY: [string, { pins?: number; hull?: number; charge?: number }][] = [['five pins, in a row', { pins: 5 }], ['a wheel nut, polished. It is yours', { hull: 8 }], ['a cup of hot oil, two sugars', { charge: .3 }], ['seven pins and a bill for the carpet', { pins: 7 }], ['your left mirror', { hull: 10, pins: 1 }], ['a fuse, on a doily', { charge: .4 }], ['four pins and a mint', { pins: 4 }], ['a letter for the car. It is a compliment', { hull: 6, pins: 3 }]];
/** where the bristles touch the ground */
export function household(d: Dive, e: string, a: Animal) {
  const s = d.s, c = d.craft, S = d.set.state as MarsState;
  switch (e) {
    case 'toll': d.line('toll', 90); d.hud.small('Hold still to pay three pins'); break;
    case 'paid': { const n = Math.min(3, s.parts); s.parts -= n; voice.play('latch', .5, a.p, 60); d.h.toast(n ? `${n} pins. It steps aside` : 'You have no pins. It takes your word for it', n ? 'log' : ''); break; }
    case 'putback': voice.play('thud', .8); d.kick(.3); d.h.toast('Put back where it found you', 'bad'); d.line('putback', 90); break;
    case 'served': { const i = (S.trays = (S.trays ?? Math.floor(R() * TRAY.length)) + 1) % TRAY.length, [t, g] = TRAY[i]; if (g.pins) s.parts += g.pins; if (g.hull) c.hull = Math.min(100, c.hull + g.hull); if (g.charge) c.charge = Math.min(c.spec.charge, c.charge + c.spec.charge * g.charge); voice.play('take', .7); d.h.toast('On the tray: ' + t, 'log'); d.line('served', 200); d.h.save(); break; }
    /* it sweeps where you drove */ case 'dusted': _a.copy(a.p).addScaledVector(a.fwd(_b), -1.7 * a.k); d.fx.silt(_a, 2, .7, .22); if (R() < .3) voice.play('scratch', .25, _a, 40); break;
    case 'steam': { const j = a.b?.j.spout; if (!j) break; j.b.getWorldPosition(_a); const h = clamp(a.m.heat || 0), f = a.fwd(_b); _a.addScaledVector(f, .45 * a.k).y += .35 * a.k; d.fx.puff({ n: h > .9 ? 3 : 1, at: _a, r: .06, v: _c.copy(f).multiplyScalar(1 + 3 * h).setY(1 + 2.5 * h), s: .3, life: 1.6 + h, size: .18 + .2 * h, grow: 3, k: 3, col: 0xd8dcdc, a: .12 + .22 * h, rise: .5, drag: 1.4 }); break; }
    case 'whistled': d.line('whistle', 60); break; case 'shadow': d.line('shadow', 120); break;
    case 'ram': S.ice.ram(a.p, a.k); d.quake = Math.max(d.quake, .5); break;
    /* the swell of gravel over its back */ case 'furrow': d.fx.grit(_a.copy(a.p0).addScaledVector(UP, .1), 4, .5 * a.k, 1.7, .10); d.fx.silt(a.p0, 2, .8 * a.k, .35); if (R() < .4) voice.play('rock', .22, a.p0, 70); if (a.p0.distanceTo(c.p) < 14) d.quake = Math.max(d.quake, .07); break;
    case 'burst': d.fx.grit(_a.copy(a.p0).addScaledVector(UP, .3), 110, .9 * a.k, 7.5, .20); d.fx.puff({ n: 34, at: _a, r: 1.1 * a.k, v: _b.set(0, 7, 0), s: 4, life: 3.4, size: 1.1, k: 0, col: 0xa8754e, a: .55, rise: .1, drag: 1.5 }); d.fx.silt(a.p0, 26, 2 * a.k, 1); voice.play('rock', 1.6, a.p0, 160); d.quake = Math.max(d.quake, .45 * (1 - clamp(a.p0.distanceTo(c.p) / 60))); break;
    case 'exposed': d.line('exposed', 90); break; case 'windcome': d.line('windcome', 200); break;
    case 'turned': voice.play('winch', 1.4, a.hand || a.p, 260); voice.animal(a, 'tap', .8); d.quake = Math.max(d.quake, .06); break;
    case 'wound': S.wound = Math.max(S.wound, .2); break;
    case 'missed': if (a.sp.id === 'wallpaper') voice.play('rustle', 1, a.p, 60); break;
  }
}
/** what the animals are told of the house, every frame */
export function tend(d: Dive, S: MarsState, dt: number) { const F = d.fauna; F.level ||= S.ice.level; F.music = S.tune * (S.horn.distanceTo(d.craft.p) < 420 ? 1 : 0); d.Q.wet = d.craft.p.y < LAKE.y + .6 && S.ice.level(d.craft.p.x, d.craft.p.y, d.craft.p.z) !== null; d.fx.dry = !d.Q.wet; /* the light of the great chandelier hangs where it does */ if (S.ballG) for (const a of F.live) if (a.sp.id === 'chandelier' && a.k > 2.2 && a.b) { S.ballG.p.set(a.p.x, a.p.y - 3.2 * a.k - 13, a.p.z); S.ballG.halo = 0; } /* moths at the lamp drink a little of it each */ if (F.moths && d.lamps) { d.dimmed = 1 - .11 * Math.min(6, F.moths); d.craft.charge = Math.max(0, d.craft.charge - dt * .10 * F.moths); d.line('moths', 400); } else d.dimmed = 1; }
