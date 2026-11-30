import * as THREE from 'three';
import type { Contact, Creature, Habitat } from '../Creature';
import { hashRand } from '../Creature';
import type { Brain } from '../brains';

/**
 * The six animals of Lyravia (Part 2 directive, sections 15-21). Each decides a few times a second from what it has
 * sensed and what it needs. Frightened and alert states have hysteresis (they set in quickly and wear off slowly);
 * every defensive act is preceded by readable body language and is never lethal; the Azure Blub never attacks.
 */

/** what Lyravia's animals can know of their world beyond their own senses */
export interface LyWorld {
  /** water depth at a ground point (0: dry) */
  depth(x: number, z: number): number;
  /** daylight 0..1, and the sun high overhead 0..1 (the midday heat) */
  day(): number;
  noon(): number;
  /** shade under trees near the animal */
  shade(c: Creature): THREE.Vector3 | null;
  /** cover from a threat: behind plants, away from it */
  cover(c: Creature, from: THREE.Vector3): THREE.Vector3;
  /** the water margin nearest the animal's home */
  pool(c: Creature): { x: number; z: number; r: number } | null;
  /** conductive crystal ground near the animal */
  mineral(c: Creature): THREE.Vector3 | null;
  /** electromagnetic activity felt at a point 0..1 (the pod's systems, a scanner at work, a discharge) */
  em(p: THREE.Vector3): number;
  /** the loudest recent sudden sound heard at a point: strength 0..1, where and what */
  alarm(p: THREE.Vector3): { k: number; from: THREE.Vector3; kind: string } | null;
  /** a calm Chorister humming within earshot */
  calmer(p: THREE.Vector3): boolean;
  /** food held out by the crew near a point */
  offer(p: THREE.Vector3): THREE.Vector3 | null;
  /** a rhythm tapped on the ground near a point */
  tapped(p: THREE.Vector3): THREE.Vector3 | null;
  /** an act with consequences beyond the animal (sounds, effects on the crew, calls heard by others) */
  act(c: Creature, what: LyAct): void;
}

export type LyAct =
  | 'bleat' | 'click' | 'shove' | 'flick' | 'stamp' | 'eat'
  | 'chirp' | 'squeak'
  | 'call' | 'warncall' | 'bellow' | 'hum' | 'sidepush'
  | 'monohum' | 'flicker' | 'reply' | 'monotone'
  | 'veilhum' | 'lash' | 'discharge' | 'glide' | 'moan'
  | 'croak' | 'spray' | 'slabshove' | 'shellclick';

const _v = new THREE.Vector3(), _w = new THREE.Vector3();
const UP = new THREE.Vector3(0, 1, 0);

const rnd = (c: Creature, H: Habitat, k: number) => hashRand(c.id, Math.floor(H.time * 4) * 31 + k);
const player = (c: Creature) => c.sensed.find((s) => s.c.kind === 'player') ?? null;
const sensedSpecies = (c: Creature, id: string) => c.sensed.find((s) => s.c.species === id) ?? null;
const trust = (c: Creature) => c.memory.get('player')?.val ?? 0;

/** is a ground point fit for this animal to stand on (dry enough, not too steep from here) */
function fit(c: Creature, H: Habitat, W: LyWorld, x: number, z: number, wade = c.def.nav?.wade ?? 0.3) {
  if (W.depth(x, z) > wade) return false;
  const d = Math.hypot(x - c.pos.x, z - c.pos.z);
  if (d < 0.5) return true;
  return Math.abs(H.floor(x, z) - H.floor(c.pos.x, c.pos.z)) / d < (c.def.nav?.slope ?? 0.6);
}

/** a new goal at a ring round a point, fit for the animal (a few tries; otherwise stay) */
function goalNear(c: Creature, H: Habitat, W: LyWorld, around: THREE.Vector3, r0: number, r1: number, k = 0) {
  for (let i = 0; i < 6; i++) {
    const a = rnd(c, H, 10 + i + k) * Math.PI * 2, r = r0 + (r1 - r0) * Math.sqrt(rnd(c, H, 20 + i + k));
    const x = around.x + Math.cos(a) * r, z = around.z + Math.sin(a) * r;
    if (fit(c, H, W, x, z)) { c.goal.set(x, H.floor(x, z), z); return true; }
  }
  c.goal.copy(c.pos);
  return false;
}

/** away from a point, a fit place `dist` metres off (bending left or right if straight away is blocked) */
function away(c: Creature, H: Habitat, W: LyWorld, from: THREE.Vector3, dist: number) {
  _v.copy(c.pos).sub(from).setY(0);
  if (_v.lengthSq() < 1e-4) _v.copy(c.fwd).negate();
  _v.normalize();
  for (const a of [0, 0.5, -0.5, 1.0, -1.0, 1.6, -1.6]) {
    _w.copy(_v).applyAxisAngle(UP, a);
    const x = c.pos.x + _w.x * dist, z = c.pos.z + _w.z * dist;
    if (fit(c, H, W, x, z)) { c.goal.set(x, H.floor(x, z), z); return; }
  }
  c.goal.copy(c.pos).addScaledVector(_v, dist);
}

/** face a point without walking to it */
function face(c: Creature, p: THREE.Vector3) {
  _v.copy(p).sub(c.pos).setY(0);
  if (_v.lengthSq() < 1e-4) return;
  c.goal.copy(c.pos).addScaledVector(_v.normalize(), 0.05);
  c.speedWant = 0.05;
}

/** the centre of a group (the animal itself when alone) */
function centroid(c: Creature, list: Creature[], out: THREE.Vector3) {
  out.copy(c.pos);
  for (const m of list) out.add(m.pos);
  return out.divideScalar(list.length + 1);
}

/** a player approaching quickly, or close: how much it worries the animal this tick */
function pressure(p: { c: Contact; d: number } | null, c: Creature, near: number, far: number) {
  if (!p) return 0;
  _v.copy(c.pos).sub(p.c.pos).setY(0).normalize();
  const closing = p.c.vel.dot(_v);
  let k = 0;
  if (p.d < near) k += (near - p.d) / near;
  if (p.d < far && closing > 1.8) k += 0.5;
  if (p.d < far && p.c.noise > 0.6) k += 0.25;
  return k;
}

/** a one-off act in the middle of a short state: done once, after `at` seconds */
function once(c: Creature, at: number, fn: () => void) {
  if (c.stateT >= at && !c.aux.done) { c.aux.done = true; fn(); }
}
function begin(c: Creature, s: Parameters<Creature['setState']>[0], doing: string) { c.aux.done = false; c.state = s; c.stateT = 0; c.doing = doing; }

export function makeLyBrains(W: LyWorld): Record<string, Brain> {
  // ============================================================================================ Bloomback Grazer
  const bloomback: Brain = (c, H) => {
    const a = c.aux, cr = c.def.speed.cruise;
    const herd = H.group?.(c) ?? [];
    const p = player(c);
    // blossoms open in good light and close at night or under stress (the pose follows `display`)
    c.display = W.day() > 0.3 && c.stress < 0.55 ? 1 : 0;
    a.tongue = 0.25;
    if (W.calmer(c.pos)) c.stress = Math.max(0, c.stress - 0.06);
    // a defensive act in progress: face, act once, then flee
    if (c.state === 'attack') {
      if (p) face(c, p.c.pos);
      once(c, 0.55, () => { W.act(c, a.act); H.observe(c, 'defend'); });
      if (c.stateT > 1.3) { c.learn('player', -0.5, H); a.defT = H.time; a.crowd = 0; begin(c, 'flee', 'trotting away after a warning'); away(c, H, W, p?.c.pos ?? c.pos, 16); c.speedWant = c.def.speed.burst * 0.8; }
      return;
    }
    if (c.state === 'flee' && c.stateT < 7 && c.pos.distanceTo(c.goal) > 1) return;
    // sudden noise, an engine blast, a Chorister's warning: the herd moves off together
    const al = W.alarm(c.pos);
    if (al && al.k > 0.45) {
      c.stress = 1;
      begin(c, 'flee', al.kind === 'warn' ? 'moving off at a Chorister\'s warning' : 'startled: moving off with the herd');
      away(c, H, W, al.from, 22);
      c.speedWant = cr * 3;
      return;
    }
    const veil = sensedSpecies(c, 'veilwalker');
    if (veil && veil.d < 14) { c.stress = Math.max(c.stress, 0.5); begin(c, 'flee', 'moving away from a Veilwalker'); away(c, H, W, veil.c.pos, 16); c.speedWant = cr * 1.8; return; }
    // the crew: wariness at speed or close, crowding (blocking its way or pressing at its back) answered once;
    // someone standing still holding out food is no threat
    const offered = c.stress < 0.5 && trust(c) > -0.4 ? W.offer(c.pos) : null;
    const patient = !!offered && !!p && p.c.vel.length() < 0.4;
    c.stress = Math.min(1, c.stress + pressure(p, c, patient ? 0 : 3, 12) * 0.25);
    if (p && p.d < 1.6 && !patient) {
      _v.copy(p.c.pos).sub(c.pos).setY(0).normalize();
      const front = _v.dot(c.fwd);
      a.crowd = (a.crowd ?? 0) + (front < -0.2 && p.d < 1.3 ? 0.5 : 0.25);
      if (a.crowd > 2.5 && H.time - (a.defT ?? -1e9) > 20) {
        a.act = front > 0.4 ? (c.bold > 0.5 ? 'shove' : 'flick') : 'stamp';
        begin(c, 'attack', a.act === 'shove' ? 'lowering its head: a warning shove' : a.act === 'flick' ? 'a tongue flick: back off' : 'a short stamp: back off');
        c.speedWant = 0;
        return;
      }
    } else a.crowd = Math.max(0, (a.crowd ?? 0) - 0.25);
    if (c.stress > 0.6 && p) {
      // a soft call to the herd and they all move away
      if (H.time - (a.callT ?? -1e9) > 10) { a.callT = H.time; W.act(c, 'bleat'); H.observe(c, 'herdcall'); for (const m of herd) if (m.pos.distanceTo(c.pos) < 25) m.stress = Math.max(m.stress, 0.65); }
      begin(c, 'flee', 'calling softly to its herd and moving away');
      away(c, H, W, p.c.pos, 14);
      c.speedWant = cr * 2.2;
      return;
    }
    // food held out: a calm animal comes for it
    const food = offered;
    if (food) {
      _v.copy(c.pos).sub(food).setY(0).normalize();
      const d = Math.hypot(food.x - c.pos.x, food.z - c.pos.z);
      if (d > 1.15) { c.setState('investigate', 'coming for the offered food'); c.goal.copy(food).addScaledVector(_v, 0.85); c.speedWant = cr; return; }
      if (c.state !== 'feed' || a.feeding !== 'offer') { begin(c, 'feed', 'taking the food with its tongue'); a.feeding = 'offer'; }
      face(c, food);
      a.tongue = 1;
      once(c, 2.4, () => { W.act(c, 'eat'); c.learn('player', 0.4, H); c.energy = Math.min(1, c.energy + 0.2); H.observe(c, 'accepts'); });
      return;
    }
    a.feeding = '';
    // night: resting with the herd; the heat of midday: shade
    if (W.day() < 0.2) {
      if (c.state !== 'rest') { centroid(c, herd, _w); goalNear(c, H, W, _w, 0.8, 2.5); }
      c.setState('rest', 'resting through the night, blossoms closed');
      c.speedWant = c.pos.distanceTo(c.goal) > 0.8 ? cr * 0.7 : 0;
      H.observe(c, 'sleep'); H.observe(c, 'blooms');
      return;
    }
    if (W.noon() > 0.75) {
      const sh = W.shade(c);
      if (sh) {
        if (c.state !== 'rest') { c.goal.copy(sh); }
        c.setState('rest', c.pos.distanceTo(c.goal) > 2 ? 'walking to shade' : 'resting in shade at midday');
        c.speedWant = c.pos.distanceTo(c.goal) > 1.2 ? cr : 0;
        if (c.speedWant === 0) H.observe(c, 'shade');
        return;
      }
    }
    // keeping with the herd
    centroid(c, herd, _w);
    if (herd.length && c.pos.distanceTo(_w) > 10) { c.setState('forage', 'rejoining its herd'); goalNear(c, H, W, _w, 1, 4); c.speedWant = cr * 1.4; return; }
    // nuzzling a herd member now and then
    if (c.state === 'investigate' && a.nuzzle) {
      const m = herd.find((x) => x.id === a.nuzzle);
      if (m && c.stateT < 9) {
        _v.copy(m.fwd).multiplyScalar(m.length * 0.5).add(m.pos);
        if (c.pos.distanceTo(_v) > c.length * 0.75) { c.goal.copy(_v); c.speedWant = cr * 0.8; }
        else { c.speedWant = 0; c.doing = 'nuzzling a herd member'; H.observe(c, 'nuzzle'); }
        return;
      }
      a.nuzzle = '';
    }
    if (c.state !== 'investigate' && herd.length && rnd(c, H, 1) < 0.02) {
      const m = herd[Math.floor(rnd(c, H, 2) * herd.length)];
      if (m.pos.distanceTo(c.pos) < 7) { a.nuzzle = m.id; begin(c, 'investigate', 'going to nuzzle a herd member'); return; }
    }
    // grazing: lick the ground for a while, then step on a few metres
    if (c.state === 'feed' && c.stateT < (a.feedFor ?? 10)) { c.speedWant = 0; a.tongue = 1; c.energy = Math.min(1, c.energy + 0.003); H.observe(c, 'lick'); if (herd.length) H.observe(c, 'herd'); return; }
    if (c.state !== 'forage' || c.pos.distanceTo(c.goal) < 0.6 || c.stateT > 20) {
      if (c.state === 'forage') { begin(c, 'feed', 'grazing: licking minerals and dew from the ground'); a.feedFor = 7 + rnd(c, H, 3) * 14; c.speedWant = 0; return; }
      begin(c, 'forage', 'ambling to fresh grazing');
      goalNear(c, H, W, herd.length ? _w : c.home, 3, 9);
    }
    c.speedWant = cr;
  };

  // ============================================================================================ Azure Blub
  const blub: Brain = (c, H) => {
    const a = c.aux, cr = c.def.speed.cruise;
    const fam = H.group?.(c) ?? [];
    const p = player(c);
    c.wadeMax = -1;
    if (W.calmer(c.pos)) c.stress = Math.max(0, c.stress - 0.08);
    // hiding: still and small until the fright wears off (hysteresis)
    if (c.state === 'hide') {
      c.hidden = 1;
      if (c.stateT < 0.8) { c.speedWant = 0; return; }
      if (c.pos.distanceTo(c.goal) > 0.3 && c.stateT < 5) { c.speedWant = c.def.speed.burst; return; }
      c.speedWant = 0;
      if (c.stress > 0.25 || c.stateT < 6) return;
      c.hidden = 0;
      c.setState('idle', 'peeking out again');
    }
    if (c.state === 'flee' && c.stateT < 2.5 && c.pos.distanceTo(c.goal) > 0.4) return;
    c.hidden = Math.max(0, c.hidden - 0.25);
    // fright: a sudden noise, an engine blast, a warning call, a looming Veilwalker, a running astronaut
    const al = W.alarm(c.pos);
    const veil = sensedSpecies(c, 'veilwalker');
    let from: THREE.Vector3 | null = null;
    if (al && al.k > 0.3) from = al.from;
    else if (veil && veil.d < 18) from = veil.c.pos;
    else if (p && p.d < 14 && p.c.noise > 0.55 && trust(c) < 0.6) from = p.c.pos;
    if (from) {
      c.stress = 1;
      W.act(c, 'chirp');
      H.observe(c, 'alarmchirp');
      begin(c, 'hide', 'crouched with a warning chirp, then a dash behind the plants');
      c.goal.copy(W.cover(c, from));
      c.speedWant = 0;
      for (const m of fam) if (m.state !== 'hide' && m.pos.distanceTo(c.pos) < 12) { m.stress = 1; begin(m, 'hide', 'crouched at its family\'s warning chirp'); m.goal.copy(W.cover(m, from)); m.speedWant = 0; }
      return;
    }
    // cornered: a startling leap away with a squeak (never an attack); a still person holding out a tablet is fine
    const holding = !!W.offer(c.pos) && !!p && p.c.vel.length() < 0.4;
    if (p && p.d < 0.95 && !holding) {
      _v.copy(c.pos).sub(p.c.pos).setY(0).normalize();
      a.close = (a.close ?? 0) + (p.c.vel.dot(_v) > 0.35 ? 1 : 0.25);
      if (a.close >= 1 && trust(c) < 0.5) {
        a.close = 0;
        c.leap = 1;
        c.stress = Math.max(c.stress, 0.7);
        W.act(c, 'squeak');
        H.observe(c, 'leapaway');
        begin(c, 'flee', 'a startling leap away');
        away(c, H, W, p.c.pos, 4.5);
        c.speedWant = c.def.speed.burst;
        return;
      }
    } else a.close = 0;
    // food held out (the kit's mineral tablets only)
    const food = c.stress < 0.4 ? W.offer(c.pos) : null;
    if (food) {
      const d = Math.hypot(food.x - c.pos.x, food.z - c.pos.z);
      if (d > 0.45) { c.setState('investigate', 'hopping over to the offered tablet'); _v.copy(c.pos).sub(food).setY(0).normalize(); c.goal.copy(food).addScaledVector(_v, 0.3); c.speedWant = cr; return; }
      if (c.state !== 'feed' || a.feeding !== 'offer') { begin(c, 'feed', 'nibbling the mineral tablet'); a.feeding = 'offer'; }
      face(c, food);
      once(c, 2.0, () => { W.act(c, 'eat'); c.learn('player', 0.5, H); H.observe(c, 'accepts'); a.bootT = -1e9; });
      return;
    }
    a.feeding = '';
    // curiosity: a still astronaut's boot, gentle light at night
    const still = p && p.c.vel.length() < 0.3;
    const drawn = c.bold > 0.35 || trust(c) > 0.3 || (W.day() < 0.3 && (p?.c.light ?? 0) > 0.5);
    if (p && c.state === 'investigate' && a.boot) {
      if (!still && p.d < 2.5) { a.boot = false; a.bootT = H.time; begin(c, 'flee', 'hopping back from the moving boot'); away(c, H, W, p.c.pos, 2.5); c.speedWant = cr * 1.6; return; }
      _v.copy(c.pos).sub(p.c.pos).setY(0);
      if (_v.lengthSq() < 1e-4) _v.set(1, 0, 0);
      _v.normalize();
      if (p.d > 0.75) { c.goal.copy(p.c.pos).addScaledVector(_v, 0.55); c.goal.y = H.floor(c.goal.x, c.goal.z); c.speedWant = cr * 0.8; c.doing = 'hopping up to look at your boot'; return; }
      face(c, p.c.pos);
      c.doing = 'inspecting your boot, nose twitching';
      H.observe(c, 'boot');
      if (c.stateT > 5 + rnd(c, H, 4) * 3) { a.boot = false; a.bootT = H.time; begin(c, 'forage', 'hopping back to its family'); goalNear(c, H, W, c.home, 1, 3); c.speedWant = cr; }
      return;
    }
    if (p && still && p.d < 9 && c.stress < 0.3 && drawn && H.time - (a.bootT ?? -1e9) > 35) { a.boot = true; begin(c, 'investigate', 'hopping up to look at your boot'); return; }
    // night: huddled with the family
    if (W.day() < 0.2) {
      centroid(c, fam, _w);
      if (c.pos.distanceTo(_w) > 0.6) { c.setState('rest', 'hopping to its family for the night'); c.goal.copy(_w); c.speedWant = cr; return; }
      c.setState('rest', 'huddled with its family');
      c.speedWant = 0;
      c.hidden = 0.6;
      H.observe(c, 'huddle');
      return;
    }
    // pausing to listen, nosing the ground, hopping about the pool; now and then bouncing across the water
    if (c.state === 'idle' && c.stateT < (a.pause ?? 2)) { c.speedWant = 0; c.doing = 'pausing, ears swivelling'; H.observe(c, 'listen'); return; }
    if (c.state === 'feed' && c.stateT < (a.feedFor ?? 5)) { c.speedWant = 0; H.observe(c, 'nosing'); return; }
    if (c.state === 'forage' && c.pos.distanceTo(c.goal) > 0.3 && c.stateT < 12) { c.speedWant = a.across ? cr * 1.3 : cr; if (a.across) c.wadeMax = 0.6; H.observe(c, 'hop'); return; }
    a.across = false;
    const k = rnd(c, H, 5);
    if (k < 0.3) { begin(c, 'idle', 'pausing, ears swivelling'); a.pause = 1.5 + rnd(c, H, 6) * 2.5; c.speedWant = 0; return; }
    if (k < 0.62) { begin(c, 'feed', 'nosing mineral crusts'); a.feedFor = 3 + rnd(c, H, 7) * 5; c.speedWant = 0; return; }
    const pool = W.pool(c);
    if (pool && k > 0.95) {
      // across the shallow water to the far side
      _v.set(pool.x - c.pos.x, 0, pool.z - c.pos.z);
      const d = _v.length();
      if (d < pool.r * 2.2) { a.across = true; c.goal.set(pool.x + (_v.x / d) * pool.r * 1.35, 0, pool.z + (_v.z / d) * pool.r * 1.35); c.goal.y = H.floor(c.goal.x, c.goal.z); begin(c, 'forage', 'bouncing across the water'); c.wadeMax = 0.6; return; }
    }
    centroid(c, fam, _w);
    begin(c, 'forage', 'hopping about near its family');
    goalNear(c, H, W, c.pos.distanceTo(c.home) > 7 ? c.home : _w, 1.2, 4.5);
  };

  // ============================================================================================ Antlered Chorister
  const chorister: Brain = (c, H) => {
    const a = c.aux, cr = c.def.speed.cruise;
    const p = player(c);
    c.display = Math.max(0, c.display - 0.25);
    // something to warn of: a Veilwalker near, an engine blast; and its own unease about a crowding astronaut
    const al = W.alarm(c.pos);
    const veil = sensedSpecies(c, 'veilwalker');
    const warnOf = (veil && veil.d < 30 ? veil.c.pos : null) ?? (al && al.k > 0.5 && al.kind === 'blast' ? al.from : null);
    if (warnOf && H.time - (a.warnT ?? -1e9) > 25) { a.warnT = H.time; W.act(c, 'warncall'); H.observe(c, 'warncall'); }
    if (c.state === 'warn') {
      c.display = 1;
      if (p) face(c, p.c.pos);
      if (H.time - (a.bellowT ?? -1e9) > 6) { a.bellowT = H.time; W.act(c, 'bellow'); H.observe(c, 'bellow'); }
      // trapped close: one sideways push, then it walks off
      if (p && p.d < 1.7) a.trap = (a.trap ?? 0) + 0.25; else a.trap = 0;
      if (a.trap > 2) { a.trap = 0; W.act(c, 'sidepush'); H.observe(c, 'sidepush'); c.learn('player', -0.4, H); begin(c, 'flee', 'striding away from the crowding'); away(c, H, W, p!.c.pos, 20); c.speedWant = cr * 1.8; return; }
      if (!p || p.d > 7) { a.calmT = (a.calmT ?? 0) + 0.25; if (a.calmT > 3) { a.calmT = 0; c.setState('investigate', 'watching you, wary'); } }
      else a.calmT = 0;
      return;
    }
    if (c.state === 'flee' && c.stateT < 9 && c.pos.distanceTo(c.goal) > 1.5) return;
    if (p && (p.d < 4.5 || (p.d < 10 && pressure(p, c, 0, 10) >= 0.5))) { begin(c, 'warn', 'a warning bellow and a sweep of its antlers'); c.speedWant = 0; a.bellowT = -1e9; c.stress = Math.max(c.stress, 0.5); return; }
    // calming the small animals that are frightened round it
    const scared = c.stress < 0.3 && c.sensed.some((s) => s.d < 30 && (s.c.species === 'blub' || s.c.species === 'bloomback') && (s.c.ref as Creature).stress > 0.5);
    if (scared) {
      if (H.time - (a.humT ?? -1e9) > 8) { a.humT = H.time; W.act(c, 'hum'); H.observe(c, 'calming'); }
      c.setState('idle', 'humming low to calm the frightened animals');
      c.speedWant = 0;
      return;
    }
    // wary curiosity about the crew: it watches, keeping its distance
    if (p && p.d < 25) {
      if (p.d < 8) { c.setState('investigate', 'stepping back, watching you'); away(c, H, W, p.c.pos, 6); c.speedWant = cr * 0.8; return; }
      c.setState('investigate', 'watching you, wary but curious');
      face(c, p.c.pos);
      return;
    }
    // contact calls, answered by others far off (the world relays them)
    if (a.callAt === undefined) a.callAt = H.time + 8 + rnd(c, H, 1) * 20;
    if (H.time >= a.callAt) { a.callAt = H.time + 25 + rnd(c, H, 2) * 35; W.act(c, 'call'); H.observe(c, 'calls'); }
    // standing still, listening to the wind
    if (c.state === 'idle' && c.stateT < (a.listen ?? 10)) { c.speedWant = 0; H.observe(c, 'listening'); return; }
    if (c.state === 'patrol' && c.pos.distanceTo(c.goal) > 1.5 && c.stateT < 90) { c.speedWant = cr; return; }
    if (rnd(c, H, 3) < 0.35) { begin(c, 'idle', 'standing still, listening to the wind'); a.listen = 8 + rnd(c, H, 4) * 10; c.speedWant = 0; return; }
    // on between the groves
    begin(c, 'patrol', 'walking quietly between the groves');
    goalNear(c, H, W, c.home, 20, 70);
    c.speedWant = cr;
  };

  // ============================================================================================ Lumen Monolith
  const monolith: Brain = (c, H) => {
    const a = c.aux, cr = c.def.speed.cruise;
    const p = player(c);
    a.em = W.em(c.pos);
    // pestering adds up (close, bumping into it, scanning it again and again); keeping away lets it settle
    if (p && p.d < 1.7) a.annoy = (a.annoy ?? 0) + 0.25 * (p.d < 0.9 ? 3 : 1);
    else if (!p || p.d > 3) a.annoy = Math.max(0, (a.annoy ?? 0) - 0.1);
    if (a.scanned && H.time - a.scanned < 0.3) a.annoy = (a.annoy ?? 0) + 1.2;
    if (c.state === 'warn') {
      c.speedWant = 0;
      a.warn = Math.min(1, c.stateT / 3);
      if (p && p.d > 3.2) { a.annoy = 1.5; a.warn = 0; c.setState('idle', 'the hum fading: settling again'); return; }
      if (c.stateT > 3.2) {
        W.act(c, 'flicker');
        H.observe(c, 'flicker');
        a.annoy = 0; a.warn = 0;
        c.learn('player', -0.4, H);
        begin(c, 'flee', 'retreating slowly into cover');
        const m = W.mineral(c);
        if (m && m.distanceTo(p?.c.pos ?? c.pos) > 6) c.goal.copy(m); else away(c, H, W, p?.c.pos ?? c.pos, 10);
        c.speedWant = c.def.speed.burst;
      }
      return;
    }
    a.warn = 0;
    if ((a.annoy ?? 0) > 5) { W.act(c, 'monohum'); begin(c, 'warn', 'cube brightening, a rising hum: a warning'); return; }
    if (c.state === 'flee' && c.stateT < 25 && c.pos.distanceTo(c.goal) > 1) return;
    // drained: it stops where it stands until the ground recharges it
    if (c.state === 'rest' && a.dormant) {
      c.speedWant = 0;
      c.energy = Math.min(1, c.energy + 0.0025);
      if (c.energy > 0.32) { a.dormant = false; c.setState('idle', 'stirring: the cube kindling again'); }
      return;
    }
    if (c.energy < 0.12) { a.dormant = true; c.setState('rest', 'dormant: drained, waiting for charge'); c.speedWant = 0; H.observe(c, 'dormant'); return; }
    // electromagnetic activity: the cube flutters and it holds still
    if (a.em > 0.3) { c.setState('idle', 'cube fluttering at electromagnetic activity'); c.speedWant = 0; H.observe(c, 'empulse'); return; }
    // a rhythm tapped on the ground: it comes and answers with light
    const tap = W.tapped(c.pos);
    if (tap) {
      const d = Math.hypot(tap.x - c.pos.x, tap.z - c.pos.z);
      if (d > 2.2) { c.setState('investigate', 'walking toward the patterned vibration'); _v.copy(c.pos).sub(tap).setY(0).normalize(); c.goal.copy(tap).addScaledVector(_v, 2); c.speedWant = c.def.speed.burst; a.replied = false; return; }
      if (!a.replied) { a.replied = true; face(c, tap); W.act(c, 'reply'); H.observe(c, 'reply'); begin(c, 'display', 'answering the rhythm with light'); }
      return;
    }
    if (c.state === 'display' && c.stateT < 3) { c.speedWant = 0; return; }
    // watching the small animals that come near
    const small = c.sensed.find((s) => s.d < 10 && (s.c.species === 'blub' || s.c.species === 'bloomback' || s.c.species === 'slabber'));
    if (small && (c.state !== 'idle' || c.stateT < 5) && rnd(c, H, 1) < 0.5) {
      face(c, small.c.pos);
      c.setState('idle', `watching a ${(small.c.ref as Creature).def.name.split(' ').pop()!.toLowerCase()}`);
      H.observe(c, 'watching');
      return;
    }
    // charging against conductive minerals when low, otherwise slow wandering
    if (c.state === 'rest' && c.stateT < (a.chargeFor ?? 30)) { c.speedWant = 0; c.energy = Math.min(1, c.energy + 0.006); H.observe(c, 'charging'); return; }
    if (c.energy < 0.6) {
      const m = W.mineral(c);
      if (m) {
        if (Math.hypot(m.x - c.pos.x, m.z - c.pos.z) > 1.4) { c.setState('forage', 'walking slowly to conductive ground'); c.goal.copy(m); c.speedWant = cr; return; }
        begin(c, 'rest', 'resting against conductive minerals, the cube glowing softly'); a.chargeFor = 25 + rnd(c, H, 2) * 30; c.speedWant = 0; return;
      }
    }
    if (c.state === 'forage' && c.pos.distanceTo(c.goal) > 0.6 && c.stateT < 60) { c.speedWant = cr; return; }
    if (c.state === 'idle' && c.stateT < (a.pause ?? 8)) { c.speedWant = 0; return; }
    if (rnd(c, H, 3) < 0.45) { begin(c, 'idle', 'standing, the cube pulsing'); a.pause = 6 + rnd(c, H, 4) * 12; c.speedWant = 0; return; }
    begin(c, 'forage', 'stepping slowly over the crystal ground');
    goalNear(c, H, W, c.home, 3, 14);
    c.speedWant = cr;
  };

  // ============================================================================================ Veilwalker
  const veilwalker: Brain = (c, H) => {
    const a = c.aux, cr = c.def.speed.cruise * (W.day() < 0.3 ? 1.3 : 1);
    const p = player(c);
    a.splay = 0;
    // a retreating vertical glide in progress
    if (c.state === 'flee' && a.glide) {
      if (c.stateT > 14) { a.glide = false; c.liftWant = 0; c.setState('recover', 'settling back down'); }
      else { c.liftWant = 4.5; c.speedWant = cr * 1.6; }
      return;
    }
    // a defensive act in progress (the warning came first)
    if (c.state === 'attack') {
      c.display = 1;
      if (p) face(c, p.c.pos);
      if (a.act === 'lash') {
        once(c, 0.5, () => { W.act(c, 'lash'); H.observe(c, 'lash'); });
        if (c.stateT > 1.2) { begin(c, 'recover', 'drawing its tendrils back'); a.recoverFor = 10; }
      } else {
        a.splay = Math.min(1, c.stateT / 1.8);
        once(c, 1.9, () => { W.act(c, 'discharge'); H.observe(c, 'discharge'); });
        if (c.stateT > 2.6) { begin(c, 'recover', 'its field fading'); a.recoverFor = 12; }
      }
      return;
    }
    if (c.state === 'recover' && c.stateT < (a.recoverFor ?? 10)) {
      c.display = Math.max(0, c.display - 0.1);
      if (p && p.d < 9) { away(c, H, W, p.c.pos, 8); c.speedWant = cr; } else c.speedWant = 0;
      return;
    }
    // electromagnetic activity: it pauses, antennae half raised
    if (W.em(c.pos) > 0.3) { c.setState('idle', 'paused at electromagnetic activity'); c.speedWant = 0; c.display = Math.max(c.display, 0.4); H.observe(c, 'empause'); return; }
    // its territory pressed: warning posture first (antennae up, tendril tips lit, a hum), then one act
    const inside = p && p.c.pos.distanceTo(c.home) < 28;
    const feeding = c.state === 'feed';
    if (c.state === 'warn') {
      c.display = Math.min(1, c.display + 0.25);
      if (p) face(c, p.c.pos);
      if (H.time - (a.humT ?? -1e9) > 4) { a.humT = H.time; W.act(c, 'veilhum'); }
      H.observe(c, 'vwarn');
      if (!p || p.d > 8) { a.calmT = (a.calmT ?? 0) + 0.25; if (a.calmT > 3) { a.calmT = 0; c.setState('idle', 'lowering its antennae'); } return; }
      a.calmT = 0;
      if (c.stateT > 2.5 && p.d < 4.2) {
        c.learn('player', -0.5, H);
        if (c.injury > 0.3 || c.bold < 0.3) { a.glide = true; W.act(c, 'glide'); H.observe(c, 'vglide'); begin(c, 'flee', 'rising in a slow vertical glide'); away(c, H, W, p.c.pos, 26); c.liftWant = 4.5; return; }
        a.act = p.d < 2.7 ? 'lash' : 'discharge';
        begin(c, 'attack', a.act === 'lash' ? 'a tendril lash' : 'building a slow discharge field');
        c.speedWant = 0;
      }
      return;
    }
    c.display = Math.max(0, c.display - 0.1);
    if (p && ((inside && p.d < 6.5) || (feeding && p.d < 5) || p.d < 3.2)) { begin(c, 'warn', 'warning posture: antennae raised, tendril tips lit'); a.humT = -1e9; c.speedWant = 0; return; }
    // sampling the air with spread tendrils
    if (c.state === 'feed' && c.stateT < (a.feedFor ?? 8)) { c.speedWant = 0; a.splay = 0.7; H.observe(c, 'sampling'); return; }
    if (rnd(c, H, 1) < 0.06) { begin(c, 'feed', 'spreading its tendrils to sample the air'); a.feedFor = 6 + rnd(c, H, 2) * 6; c.speedWant = 0; return; }
    if (rnd(c, H, 9) < 0.004) W.act(c, 'moan');
    // gliding slowly about its grove
    if (c.state === 'patrol' && c.pos.distanceTo(c.goal) > 1.5 && c.stateT < 80) { c.speedWant = cr; return; }
    begin(c, 'patrol', 'gliding slowly through the grove');
    goalNear(c, H, W, c.home, 6, 26);
    c.speedWant = cr;
  };

  // ============================================================================================ Cerulean Slabber
  const slabber: Brain = (c, H) => {
    const a = c.aux, cr = c.def.speed.cruise;
    const p = player(c);
    // the snout crowded again and again (each approach counted once): a shove or a mucus spray, then retreat
    if (p && p.d < 1.45) {
      _v.copy(p.c.pos).sub(c.pos).setY(0).normalize();
      const front = _v.dot(c.fwd) > 0.55;
      if (front && !a.inFront) { a.inFront = true; a.snout = (a.snout ?? 0) + 1; a.snoutT = H.time; }
      if (front) a.frontT = (a.frontT ?? 0) + 0.25;
    } else if (!p || p.d > 2.6) { a.inFront = false; a.frontT = 0; }
    if (H.time - (a.snoutT ?? -1e9) > 60) a.snout = 0;
    if (c.state === 'attack') {
      if (p) face(c, p.c.pos);
      once(c, 0.6, () => { W.act(c, a.act); H.observe(c, a.act === 'spray' ? 'mucus' : 'territorial'); });
      if (c.stateT > 1.4) { a.defT = H.time; a.snout = 0; a.frontT = 0; c.learn('player', -0.5, H); begin(c, 'flee', 'retreating, croaking'); away(c, H, W, p?.c.pos ?? c.pos, 7); c.speedWant = c.def.speed.burst * 0.8; W.act(c, 'croak'); }
      return;
    }
    if (((a.snout ?? 0) >= 3 || (a.frontT ?? 0) > 3.5) && H.time - (a.defT ?? -1e9) > 25 && p) {
      a.act = c.bold > 0.55 ? 'slabshove' : 'spray';
      begin(c, 'attack', a.act === 'spray' ? 'snout raised: a mucus spray' : 'head lowered: a shove');
      c.speedWant = 0;
      return;
    }
    if (c.state === 'flee' && c.stateT < 6 && c.pos.distanceTo(c.goal) > 0.8) return;
    // startled: it hunches into its shell and waits
    const al = W.alarm(c.pos);
    const startle = (al && al.k > 0.35) || (p && p.d < 6 && p.c.noise > 0.6) || pressure(p, c, 1.2, 4) >= 0.5;
    if (startle && c.state !== 'hide') { c.stress = 1; W.act(c, 'shellclick'); H.observe(c, 'hunch'); begin(c, 'hide', 'hunched into its shell'); c.speedWant = 0; }
    if (c.state === 'hide') {
      c.hidden = 1; c.speedWant = 0;
      if (c.stress > 0.3 || c.stateT < 5) return;
      c.hidden = 0; c.setState('idle', 'cautiously raising its head');
    }
    c.hidden = Math.max(0, c.hidden - 0.2);
    // half-buried and motionless for a long while
    if (c.state === 'rest' && c.stateT < (a.restFor ?? 30)) { c.speedWant = 0; c.hidden = 0.55; H.observe(c, 'halfburied'); return; }
    if (c.state === 'feed' && c.stateT < (a.feedFor ?? 8)) { c.speedWant = 0; a.head = 1; H.observe(c, 'grazing'); return; }
    a.head = 0;
    if (c.state === 'forage' && c.pos.distanceTo(c.goal) > 0.5 && c.stateT < (a.burst ? 3 : 40)) {
      c.speedWant = a.burst ? c.def.speed.burst : cr;
      if (W.depth(c.pos.x, c.pos.z) > 0.1) H.observe(c, 'wading'); else H.observe(c, 'grasspush');
      if (a.burst) H.observe(c, 'burst');
      return;
    }
    a.burst = false;
    if (c.state === 'idle' && c.stateT < (a.pause ?? 4)) { c.speedWant = 0; return; }
    const k = rnd(c, H, 1);
    if (k < 0.06) { begin(c, 'rest', 'half-buried and motionless'); a.restFor = 20 + rnd(c, H, 2) * 40; c.speedWant = 0; W.act(c, 'croak'); return; }
    if (k < 0.4) { begin(c, 'feed', 'sampling minerals and algae'); a.feedFor = 5 + rnd(c, H, 3) * 8; c.speedWant = 0; return; }
    if (k < 0.5) { begin(c, 'idle', 'resting its snout on the ground'); a.pause = 3 + rnd(c, H, 4) * 5; c.speedWant = 0; return; }
    a.burst = k > 0.9;
    begin(c, 'forage', a.burst ? 'a short, heavy walking burst' : 'pushing slowly through the grass');
    if (a.burst) { c.goal.copy(c.pos).addScaledVector(c.fwd, 4); if (!fit(c, H, W, c.goal.x, c.goal.z)) goalNear(c, H, W, c.pos, 2, 4); }
    else goalNear(c, H, W, c.home, 2, 14);
    c.speedWant = a.burst ? c.def.speed.burst : cr;
  };

  return { bloomback, blub, chorister, monolith, veilwalker, slabber };
}
