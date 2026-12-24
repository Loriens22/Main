import * as THREE from 'three';
import type { Dive } from './dive';
import type { Animal } from './minds';
import type { Person } from '../game/people';
import type { MarsState } from './land_mars';
import type { Land } from './land';
import type { Glow } from './deep';
import { folk } from './folk';
import { prop } from './jobs';
import { voice } from './voice';
import { deepMat } from './parts';
import { FRONT, GRAND, LAKE, MIRROR, PANTRY, PAPER, UNDER, inRoom } from './realm_mars';
import { clamp, damp, smooth } from '../core/globals';
/** Where the things of the story lie in the house, and what the house does when they are moved */
const V3 = THREE.Vector3, V = (x = 0, y = 0, z = 0) => new V3(x, y, z), _a = new V3(), _b = new V3(), _c = new V3(), UP = V(0, 1, 0);
type Wall = (d: Dive, from: THREE.Vector3, yaw: number, out?: number) => THREE.Vector3;
/** the pieces of furniture the story leans on */
export interface Furniture { coat: THREE.Object3D; button: THREE.Object3D; trap: THREE.Object3D; gram: THREE.Object3D; cup: THREE.Object3D; pots: THREE.Object3D[]; door: THREE.Object3D; }
export interface Stage { bait: THREE.Object3D; button: THREE.Object3D; sewn: THREE.Object3D; sister: THREE.Object3D; hook: THREE.Object3D; toast: THREE.Object3D; tcup: THREE.Object3D | null; cupY: number; arbor: THREE.Vector3; wy: number[]; run: number; door: THREE.Object3D; pell: { o: Person | null; load: boolean; st: 'in' | 'out' | 'greet' | 'walk' | 'gone'; t: number; case: THREE.Object3D; lamp: THREE.Object3D; g?: Glow; said: number; tt: number; side: number }; scr: number; sink: { o: THREE.Object3D; t: number; y: number }[]; ft: number; home: number; steps: { n: number; rise: number; z: number; d: number }; }
export function dressMars(d: Dive, S: MarsState, L: Land, F: Furniture, wall: Wall) {
  const R = d.view.realm, P = R.spots, sp = (k: string, p: THREE.Vector3) => { P[k] = [p.x, p.y, p.z]; }, add = (m: string, p: THREE.Vector3, yaw = 0, s = 1) => { const o = prop(m); o.position.copy(p); o.rotation.y = yaw; o.scale.setScalar(s); d.view.scene.add(o); L.items.push({ o, p: p.clone(), r: 2 * s, far: 120 }); return o; };
  const face = (o: THREE.Object3D, x: number, y: number) => { o.updateMatrixWorld(true); const a = o.localToWorld(V(x, y, 14)), b = o.localToWorld(V(x, y, 0)), h = new THREE.Raycaster(a, b.clone().sub(a).normalize(), 0, 20).intersectObject(o, true)[0]; return h ? h.point : b; };
  /* the coat: its left pocket, and the place where a button is missing */ sp('button', F.button.position.clone().setY(F.button.position.y + .02)); { const q = face(F.coat, -2.7, -10.0); const n = F.coat.localToWorld(V(0, 0, 1)).sub(F.coat.localToWorld(V())); sp('pocket', q.clone().addScaledVector(n, .35)); }
  const bq = face(F.coat, .35, -9.4), sewn = add('button', bq, 0); { const n = F.coat.localToWorld(V(0, 0, 1)).sub(F.coat.localToWorld(V())).normalize(); sewn.quaternion.setFromUnitVectors(UP, n); sewn.position.copy(bq).addScaledVector(n, .02); }
  /* the trap: what lies on its plate */ const tq = F.trap.localToWorld(V(0, .72, 1.05)); sp('bait', tq); const bait = add('bait', tq, 1); bait.quaternion.copy(F.trap.quaternion).multiply(new THREE.Quaternion().setFromAxisAngle(UP, .4));
  /* the wallpaper, and what holds one corner of it up */ { const w = wall(d, V(...inRoom(PAPER, 34, 5.2, 0)), PAPER.yaw, .75); sp('needle', w); }
  sp('gram', F.gram.localToWorld(V(1.45, 4.55, .6)));
  F.pots.forEach((o, i) => sp('pot' + i, o.localToWorld(V(-1.0 + i * .3, 5.45, 1.5)))); for (const [i, x, z] of [[0, .36, .22], [1, -.30, -.26]] as P3[]) sp('cup' + i, F.cup.localToWorld(V(x, 1.22, z)));
  /* the Pantry's hatch */ { const s = S.stops[1], n = s.p.clone().sub(s.cab).setY(0).normalize(), k = V(n.z, 0, -n.x); for (let i = 0; i < 3; i++) { const q = s.p.clone().addScaledVector(k, (i - 1) * 2.3).addScaledVector(n, -.6 + (i === 1 ? .8 : 0)); sp('hatch' + i, L.on(q.x, q.z, s.p.y + 3)); } }
  /* the boots: small ones at the end of the row */ { const q = inRoom(UNDER, 15, 0, 50); sp('boots', L.on(q[0], q[2], UNDER.y + 8)); }
  sp('mirror', V(MIRROR.x, MIRROR.y + 1.5, MIRROR.z)); { const q = L.on(MIRROR.x - 3.4, MIRROR.z - 4.5, MIRROR.y + 5); sp('plate', q); }
  /* what was put down on this side stands on that one */ const sister = add('plate', V(MIRROR.x + 3.4, (P.plate[1] || MIRROR.y), MIRROR.z - 4.5), 0); sister.scale.x = -1; sister.rotation.y = Math.PI / 2;
  /* the very small door */ const D = F.door; D.updateMatrixWorld(true); const at = (x: number, y: number, z: number) => D.localToWorld(V(x, y, z)), fl = (x: number, z: number) => { const q = at(x, 1.2, z), y = R.floor(q.x, q.y + 1.5, q.z, 12); return q.setY(y ?? q.y - 1.2); }; /* steps down from it, for somebody two metres high */ const st = { n: 0, rise: 0, z: .58, d: .30 }; { const q = at(0, 0, 2.2), y = R.floor(q.x, q.y + 1.5, q.z, 12) ?? q.y, h = D.position.y + .11 - y; if (h > .24) { st.n = Math.round(h / .19); st.rise = h / st.n; const M = deepMat('concrete@s2', false); for (let i = 1; i < st.n; i++) { const H = .7 + (st.n - i) * st.rise, g = new THREE.BoxGeometry(1.5 + i * .16, H, st.d + .06), U = g.attributes.uv; for (let k = 0; k < U.count; k++) U.setXY(k, U.getX(k) * 1.2, U.getY(k) * H * .6); const b = new THREE.Mesh(g, M); b.position.copy(at(0, .11 - i * st.rise - H / 2, st.z + (i - .5) * st.d)); b.quaternion.copy(D.quaternion); b.castShadow = b.receiveShadow = true; b.name = 'step'; d.view.scene.add(b); b.updateMatrixWorld(true); L.items.push({ o: b, p: b.position.clone(), r: 1.2, far: 110 }); d.g.add('step', b, /./, false); } /* and the front of the sill */ const g = new THREE.BoxGeometry(1.7, h + .6, .5), b = new THREE.Mesh(g, M); b.position.copy(at(0, .04 - (h + .6) / 2, .33)); b.quaternion.copy(D.quaternion); b.castShadow = b.receiveShadow = true; b.name = 'step'; d.view.scene.add(b); b.updateMatrixWorld(true); L.items.push({ o: b, p: b.position.clone(), r: 1.2, far: 110 }); d.g.add('step', b, /./, false); } }
  sp('tiny', at(0, 1.2, 5)); sp('note', at(.05, .12, -.85)); sp('toast', fl(-.75, st.z + st.n * st.d + 1.1)); sp('pell', at(0, 1.2, 6));
  { const q = inRoom(GRAND, -20, 0, -16); sp('key', L.on(q[0], q[2], GRAND.y + 9)); }
  /* the winding square, high on the wall, and the mark under it */ const w = wall(d, V(...inRoom(GRAND, -14, 27, 30)), GRAND.yaw + Math.PI, .12), n = V(Math.sin(GRAND.yaw + Math.PI), 0, Math.cos(GRAND.yaw + Math.PI)); add('arbor', w, GRAND.yaw + Math.PI, 1.5); L.items.at(-1)!.far = 300; L.glow(w.clone().addScaledVector(n, 5).setY(w.y + 3), 0xffd9a0, 60, 40, 1.4); { const q = w.clone().addScaledVector(n, 5.5); sp('arbor', L.on(q.x, q.z, GRAND.y + 10)); }
  /* by the front door, afterwards */ const hw = wall(d, V(FRONT.x + 12.5, FRONT.y + 5, FRONT.z + 16), 0, .25), hy = R.floor(hw.x, FRONT.y + 6, hw.z + 2, 14) ?? FRONT.y; const hook = add('hook', hw.clone().setY(hy + 1.1), 0, 1.9), toast = add('toast', L.on(-11.5, -19.5, -112), .7);
  const tcup = F.cup.getObjectByName('A_tcup') || null; const T: Stage = { bait, button: F.button, sewn, sister, hook, toast, tcup, cupY: tcup?.position.y || 0, arbor: w.clone().addScaledVector(n, 1.2), wy: S.weights.map(o => o.position.y), run: 0, door: D, pell: { o: null, load: false, st: 'in', t: 0, case: prop('case'), lamp: prop('lantern'), said: 0, tt: 0, side: 1 }, scr: 0, sink: [], ft: 0, home: 0, steps: st }; S.stage = T;
}
type P3 = [number, number, number];
/** what Pell says on the way up, the whole of it */
const RIDE = ['Is that Edmund? He sounds just the same. He sounds like a man with a ruler.', 'Mind the third stair. No, I know there are not stairs. You will feel it.', 'I kept the lantern going. It is not that it is dark. It is so that somebody can see that one is up.', 'It read to me. I do not know in what language. It did all the voices.', 'You are very well sprung. Is this Dot’s work? Oh, it is. There is a cup-holder.'];
/** every frame */
export function stageMars(d: Dive, S: MarsState, dt: number) {
  const T = S.stage; if (!T) return; const s = d.s, J = d.jobs.job?.id || '', k = J ? s.step : -1, D = s.done, R = d.view.realm, c = d.craft, eye = d.h.e.cam.position, first = S.f < 4; const done = (id: string) => D.includes(id), on = (id: string, n: number) => J === id && k >= n;
  if (S.f % 6 === 0 || first) {
    /* L.tick hides what is far off; this hides what is not there */ const vis = (o: THREE.Object3D, y: boolean) => { if (!y) o.visible = false; else if (first) o.visible = true; o.userData.off = !y; };
    vis(T.bait, !done('king') && !on('king', 1)); vis(T.button, !done('button') && J !== 'button'); vis(T.sewn, done('button')); vis(T.sister, done('twin')); vis(T.hook, done('wind')); vis(T.toast, done('wind'));
  }
  /* the trap goes off when it is robbed, and stays sprung */ { const Q = S.trap; if ((done('king') || on('king', 2)) && Q.sprung === 0) { if (first || Q.p.distanceTo(c.p) > 90) { Q.sprung = 1; Q.b.rotation.x = Math.PI; Q.r.visible = false; } else { Q.sprung = 1e-3; voice.play('snap', 2, Q.p, 120); d.kick(.8); d.fx.silt(Q.p, 14, 1.4, .8); d.quake = Math.max(d.quake, .3); } } }
  /* the needle */ { const q = S.horn.distanceTo(c.p), has = done('waltz') || on('waltz', 2); S.play = has && S.wound > .5 && c.p.y < -440 && q < 170 && (J === 'waltz' || s.got.includes('f:gram')); /* without one it goes round, and that is all it does */ if (!has && q < 130) { S.disc.rotation.y -= dt * 8.17 * .5; T.scr -= dt; if (T.scr < 0) { T.scr = 1.54; voice.play('scratch', .5, S.horn, 110); } } }
  /* the other one is late, exactly as late as he says */ if (J === 'twin' && k === 1) S.twin.seen = 37;
  /* the vanes all point the same way */ for (const t of d.jobs.things) if (t.m === 'vane' && t.i < 0) t.o.rotation.y = -.12 + .16 * Math.sin(d.time * 1.3 + t.p.x) + .06 * Math.sin(d.time * 4.1 + t.p.z);
  for (const q of T.sink) { q.t += dt; q.o.position.y = q.y - .35 * smooth(0, 1.6, q.t); q.o.scale.setScalar(1 - .5 * smooth(.8, 3, q.t)); q.o.visible = q.t < 3; } if (T.sink.length && T.sink[0].t > 4) T.sink.shift();
  /* washed, and upside down */ if (T.tcup) { const y = done('tea') ? 1 : 0; T.tcup.rotation.x = Math.PI * y; T.tcup.position.y = T.cupY + 1.64 * y; }
  /* ---- the clock, when it has stopped */ { const stop = J === 'wind' && k < 4, w = stop ? 0 : 1; S.wound = first ? w : damp(S.wound, w, stop ? .9 : .5, dt); if (S.wound > .995) S.wound = 1; const turns = J === 'wind' && k === 3 ? clamp(d.jobs.count / 8) : 0, low = stop ? 1 - turns : 0; T.run = first ? low : damp(T.run, low, .7, dt); S.weights.forEach((o, i) => o.position.y = T.wy[i] - (T.wy[i] - GRAND.y - 26 - i * 7) * T.run); const F = d.fauna; F.arbor = J === 'wind' && k === 3 ? T.arbor : null;
    /* whoever has the key must be about the place */ if (F.arbor && S.f % 60 === 0 && !F.live.some((a: Animal) => a.sp.id === 'winder' && a.p.distanceTo(T.arbor) < 260)) for (const q of F.spots) if (q.sp.id === 'winder' && q.p.distanceTo(T.arbor) < 320) q.gone = Math.min(q.gone, F.now); }
  pell(d, S, T, dt, J === 'wind' ? k : -1, R, c.p, eye);
}
/** nine years, and then somebody comes out of a small door with a suitcase */
function pell(d: Dive, S: MarsState, T: Stage, dt: number, k: number, R: any, cp: THREE.Vector3, eye: THREE.Vector3) {
  const Q = T.pell, c = d.craft, far = T.door.position.distanceTo(cp); if (k === 6) { /* aboard */ T.home += dt; const n = Q.said; if (n < RIDE.length && T.home > 9 + n * 26 && !d.docked && d.danger < .3 && S.f % 30 === 0) { d.say(RIDE[n], 'Pell'); Q.said++; } }
  if (k < 2 || k > 5) { if (Q.o?.root.parent) { Q.o.root.removeFromParent(); Q.case.removeFromParent(); Q.lamp.removeFromParent(); if (Q.g) d.view.glows.delete(Q.g); } if (k !== 6) { T.home = 0; Q.said = 0; } Q.st = 'in'; return; }
  if (!Q.o) { if (!Q.load) { Q.load = true; folk('pell').then(p => { if (d.fauna) Q.o = p; }).catch(e => { console.warn('Pell is not in:', e); Q.load = false; }); } if (k === 5 && (Q.tt += dt) > 25) { d.jobs.event('aboard', null); } return; }
  const p = Q.o, D = T.door, at = (x: number, z: number, y = 0) => D.localToWorld(_c.set(x, y, z)); if (!p.root.parent) { d.view.scene.add(p.root, Q.case, Q.lamp); if (!Q.g) Q.g = { p: V(), c: new THREE.Color(0xffb060), i: 5, d: 9, on: true, pri: 7 }; d.view.glows.add(Q.g); Q.st = 'in'; Q.t = 0; p.root.position.copy(at(.15, -1.75, .13)); p.root.rotation.set(0, D.rotation.y + Math.PI, 0); p.pose = 'stand'; Q.case.scale.setScalar(.92); Q.case.position.copy(at(-.42, -1.35, .13)); Q.case.rotation.y = D.rotation.y + .2; Q.lamp.position.copy(at(.52, -1.3, .13)); }
  if (far > 130) return; Q.t += dt; let v = 0; const P = p.root.position, turn = (y: number, r = 5) => { let e = y - p.root.rotation.y; e = Math.atan2(Math.sin(e), Math.cos(e)); p.root.rotation.y += e * (1 - Math.exp(-dt * r)); }, still = c.speed < .8, look = () => { _a.copy(cp).sub(P); let e = Math.atan2(-_a.x, -_a.z) - p.root.rotation.y; e = Math.atan2(Math.sin(e), Math.cos(e)); p.lookY = damp(p.lookY, clamp(e, -1.0, 1.0), 4, dt); };
  const go = (to: THREE.Vector3, sp: number) => { _a.copy(to).sub(P).setY(0); const l = _a.length(); if (l < .12) return true; _a.divideScalar(l); turn(Math.atan2(-_a.x, -_a.z)); v = Math.min(sp, l * 3 + .25) * clamp(1.15 - Math.abs(Math.atan2(Math.sin(Math.atan2(-_a.x, -_a.z) - p.root.rotation.y), Math.cos(Math.atan2(-_a.x, -_a.z) - p.root.rotation.y)))); P.addScaledVector(_a, v * dt); return false; };
  const ground = () => { _b.copy(P); D.worldToLocal(_b); const Z = T.steps, i = Math.max(0, Math.ceil((_b.z - Z.z) / Z.d)), y = i === 0 ? D.position.y + .12 : i < Z.n && Math.abs(_b.x) < 1 ? D.position.y + .11 - i * Z.rise : R.floor(P.x, P.y + 1.2, P.z, 6) ?? P.y; P.y = damp(P.y, y, 9, dt); };
  if (k === 5) switch (Q.st) {
    case 'in': look(); if (Q.t > 1.2 && still && far < 30) { Q.st = 'out'; Q.t = 0; voice.play('latch', .4, P, 40); } break;
    case 'out': if (go(at(.12, T.steps.z + T.steps.n * T.steps.d + .5), .8)) { Q.st = 'greet'; Q.t = 0; } break;
    case 'greet': _a.copy(cp).sub(P); turn(Math.atan2(-_a.x, -_a.z), 3); if (Q.t > .8 && Q.t - dt <= .8) p.greet(); if (Q.t > 1.6 && Q.t - dt <= 1.6) d.say('Oh, you came. And you have brought toast.', 'Pell'); p.talking = Q.t > 1.6 && Q.t < 4.2 ? 1 : 0; if (Q.t > 5.2 && still) { Q.st = 'walk'; Q.t = 0; Q.side = Math.sign(_b.copy(P).sub(cp).dot(_a.set(1, 0, 0).applyQuaternion(c.q))) || 1; } break;
    case 'walk': { /* waits, politely, while the car is moving */ if (c.speed > 1.6 || far > 34) { look(); v = 0; break; } _b.set(Q.side * 1.75, 0, -.5).applyQuaternion(c.q).add(cp); if (go(_b.clone(), 1.25)) { Q.st = 'gone'; voice.play('latch', .9); voice.play('thud', .35); d.kick(.12); p.root.removeFromParent(); Q.case.removeFromParent(); Q.lamp.removeFromParent(); if (Q.g) d.view.glows.delete(Q.g); d.jobs.event('aboard', null); return; } break; }
    case 'gone': return;
  } else look();
  if (Q.st !== 'in') { p.lookY = damp(p.lookY, 0, 3, dt); } ground(); p.update(dt, v, .38);
  /* the case in one hand, the lantern in the other, once the walking starts */ if (Q.st === 'out' || Q.st === 'walk' || Q.st === 'greet') { p.root.updateMatrixWorld(true); const hold = (o: THREE.Object3D, b: number, dy: number) => { p.bones[b].getWorldPosition(_b); o.position.copy(_b).setY(_b.y - dy); o.rotation.y = p.root.rotation.y + Math.PI / 2; }; hold(Q.case, 7, .74); if (!(Q.st === 'greet' && Q.t < 3.4)) hold(Q.lamp, 10, .52); } /* it lights whoever carries it from below */ if (Q.g) { Q.g.p.copy(Q.lamp.position).y += .32; Q.g.p.addScaledVector(_a.set(0, 0, -1).applyQuaternion(p.root.quaternion), .22); Q.g.i = 5 + .5 * Math.sin(d.time * 11) * Math.sin(d.time * 7.3); } void eye;
}
/** things that do not simply lie about */
export function layMars(d: Dive) { for (const t of d.jobs.things) if (t.m === 'needle' && t.kind === 'take') { t.o.scale.setScalar(1.7); t.o.rotation.set(0, PAPER.yaw - Math.PI / 2, -.22, 'YXZ'); } }
/** something has been picked up or set down */
export function gaveMars(d: Dive, m: string) { const S = d.set.state as MarsState, T = S.stage; if (!T) return; if (m === 'sugar') { const L = d.jobs.things.filter(t => t.m === 'sugar' && t.i < 0), t = L[L.length - 1]; if (t) { T.sink.push({ o: t.o, t: 0, y: t.o.position.y }); voice.play('drip', 1.2, t.p, 60); d.fx.puff({ n: 16, at: t.p, r: .2, v: V(0, 2.4, 0), s: 1.2, life: .8, size: .06, k: 1, col: 0x8a4a20, a: .9, rise: -4 }); } } if (m === 'button') voice.play('latch', .4); }
/** the nearest way under the ice, and the bed below it */
export function lidMars(d: Dive) { const c = d.craft.p; if (c.y < LAKE.y - 2) return { p: V(LAKE.x + 40, LAKE.y - 34, LAKE.z - 60), r: 40 }; let b: P3 | null = null, bd = 1e9; for (const q of [[MIRROR.x - 34, MIRROR.z - 34], [LAKE.x + 90, LAKE.z - 200], [LAKE.x - 150, LAKE.z + 170], [LAKE.x - 262, LAKE.z - 20], [LAKE.x + 30, LAKE.z + 212], [LAKE.x - 40, LAKE.z + 30], [LAKE.x + 120, LAKE.z + 70]]) { const e = Math.hypot(q[0] - c.x, q[1] - c.z); if (e < bd) { bd = e; b = [q[0], LAKE.y - 1, q[1]]; } } return { p: V(...b!), r: 10 }; }
void PANTRY;
