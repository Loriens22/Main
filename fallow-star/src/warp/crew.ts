import * as THREE from 'three';
import type { Trip } from './trip';
import type { Space } from '../core/physics';
import { Npc, NavGraph } from '../game/npc';
import { TALK, type Talk } from '../game/dialogue';
import { body } from '../space/bodies';
import { W } from './state';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0);
type Box = [number, number, number, number];
/** a net of places where a person can stand, found by trying: floor underfoot, room for the shoulders, a free step to the next one */
export function floorNet(s: Space, boxes: Box[], y: number, step: number): NavGraph {
  const g = new NavGraph(), at = new Map<string, number>(), out = V(), dn = V(0, -1, 0); const was = s.movers.map(m => m.on); s.movers.forEach(m => { m.on = false; }); const free = (x: number, z: number) => { out.set(0, 0, 0); return !s.capsule(V(x, y + .06, z), UP, .27, 1.7, out) || out.length() < .015; };
  for (const [x0, x1, z0, z1] of boxes) for (let x = Math.ceil(x0 / step); x * step <= x1; x++) for (let z = Math.ceil(z0 / step); z * step <= z1; z++) { const k = x + ',' + z; if (at.has(k)) continue; const p = V(x * step, y, z * step), h = s.raycast(p.clone().setY(y + 1.1), dn, 1.5); if (!h || Math.abs(h.point.y - y) > .12 || !free(p.x, p.z)) continue; at.set(k, g.add(p)); }
  for (const [k, i] of at) { const [x, z] = k.split(',').map(Number); for (const [a, b] of [[1, 0], [0, 1], [1, 1], [1, -1]]) { const j = at.get((x + a) + ',' + (z + b)); if (j === undefined) continue; if (a && b && (at.get((x + a) + ',' + z) === undefined || at.get(x + ',' + (z + b)) === undefined)) continue; if (free((x + a * .5) * step, (z + b * .5) * step)) g.link(i, j); } }
  s.movers.forEach((m, i) => { m.on = was[i]; }); return g;
}
/** one thing somebody does: where, which way they look, how they stand, for how long, and what it says over their head */
type Job = [p: [number, number] | string, face: [number, number], pose: 'work' | 'stand', sec: number, task: string];
const JOBS: Record<string, Job[]> = {
  abara: [['yo5', [0, 0], 'work', 90, 'Running the yard'], [[-63.1, -7], [-1, 0], 'stand', 26, 'Reading the big board'], ['yo4', [0, 0], 'work', 60, 'Running the yard'], [[-52.0, -8], [1, 0], 'stand', 30, 'Looking at the ship']],
  salazar: [[[-51.2, -13], [1, 0], 'work', 34, 'Checking the forward ring'], ['yg1', [0, 0], 'work', 46, 'Balancing the rings'], [[-51.2, 6.5], [1, 0], 'stand', 24, 'Watching the arms'], [[-55.9, -22], [-1, 0], 'work', 28, 'Reading the breakers']],
  varga: [[[-63.0, -19.6], [0, 1], 'work', 40, 'At the bench'], [[-66.0, -30.4], [0, -1], 'work', 36, 'Sorting couplings'], [[-60.2, -25], [-1, 0], 'stand', 20, 'Thinking about coil 5']],
  tanaka: [['eng1', [0, 0], 'work', 70, 'At the reactor board'], [[-1.2, 20.5], [-1, 0], 'work', 26, 'Reading the breakers'], ['mess2', [0, 0], 'work', 50, 'Having a coffee'], ['op1', [0, 0], 'work', 55, 'Going over the field logs'], [[1.2, -4.5], [1, 0], 'work', 22, 'Checking a valve'], ['eng2', [0, 0], 'work', 60, 'At the reactor board']],
};
const PEOPLE: [string, string, string, number][] = [['abara', 'Ruth Abara', 'Yard master, High Yard', 5], ['salazar', 'Mateo Salazar', 'Field rings, High Yard', 1], ['varga', 'Pál Varga', 'Workshop, High Yard', 4], ['tanaka', 'Emi Tanaka', 'Flight engineer, SOLSTICE', 6]];
/** The people who built her, and the one who goes along. */
export class Crew {
  all: Npc[] = []; private net = new Map<Space, NavGraph>(); private at: Record<string, number> = {}; private wait: Record<string, number> = {}; private lost: Record<string, number> = {}; ready = false; private hidden = false; told: Record<string, any> = {};
  constructor(public t: Trip) { }
  async load() {
    if (this.all.length) return; const g = this.t.g; for (const [id, n, r, v] of PEOPLE) { const p = new Npc(id, n, r, v); p.mode = 'gone'; this.all.push(p); g.npcs.push(p); } for (const n of this.all) await n.load().catch(e => console.error(e));
    const Y = this.t.yard.space, S = this.t.sol.space; this.net.set(Y, floorNet(Y, [[-56.7, -50.2, -40, 20], [-70, -56.6, -14, 0], [-70, -56.6, -34, -16], [-55, -51.5, -73.5, -40]], -1.6, .75)); this.net.set(S, floorNet(S, [[-1.8, 1.8, -50, 27.6], [-6.4, 6.4, 27.6, 38.2], [-11.2, -1.6, -10, 0], [-8.2, -1.6, -49, -38]], -1.6, .75)); this.ready = true; this.home();
  }
  private space(id: string) { return id === 'tanaka' ? this.t.sol.space : this.t.yard.space; }
  /** everybody to their first place */
  home() { for (const n of this.all) { if (!n.loaded) continue; const s = this.space(n.id), j = JOBS[n.id][0]; this.at[n.id] = 0; this.wait[n.id] = 0; n.done = null; const c = typeof j[0] === 'string' ? this.chair(j[0]) : null; const p = c ? this.beside(c) : V((j[0] as number[])[0], -1.57, (j[0] as number[])[1]); n.put(s, p, V(j[1][0], 0, j[1][1] || (j[1][0] ? 0 : -1))); n.mode = 'idle'; if (c) { n.sit(s, this.seat(c)); n.task = j[4]; this.wait[n.id] = j[3]; } } this.hidden = false; }
  gone() { for (const n of this.all) { n.unseat(); n.mode = 'gone'; n.p.root.visible = false; } this.hidden = true; }
  private chair(n: string) { return this.t.ab.chairs.find(c => c.n === n) || null; }
  private seat(c: { p: THREE.Vector3; q: THREE.Quaternion }) { return (p: THREE.Vector3, q: THREE.Quaternion) => { p.copy(c.p); q.copy(c.q); }; }
  /** the nearest place on the net next to a chair */
  private beside(c: { p: THREE.Vector3; s: Space }) { const N = this.net.get(c.s); if (!N || !N.n.length) return c.p.clone().setY(-1.57); return N.n[N.near(c.p.clone().setY(-1.6))].clone(); }
  update(dt: number) {
    if (!this.ready) return; const t = this.t, g = t.g; if (this.hidden) return; const far = !t.berthed && t.near > 4000;
    for (const n of this.all) {
      if (n.id !== 'tanaka') { if (far) { if (n.mode !== 'gone') { n.unseat(); n.mode = 'gone'; } continue; } if (n.mode === 'gone') { n.mode = 'idle'; this.wait[n.id] = 0; } }
      if (g.story.who === n) continue; const w = this.wait[n.id] = (this.wait[n.id] || 0) - dt; const J = JOBS[n.id];
      /* while the field is being raised and brought down she belongs at her board */ if (n.id === 'tanaka' && /spool|form|collapse|charge/.test(W.phase)) { if (n.mode === 'seat' && n.task !== 'At the reactor board') this.wait[n.id] = 0; if (n.task === 'At the reactor board') { if (n.mode === 'seat') { this.wait[n.id] = Math.max(w, 8); continue; } } else if (n.mode !== 'goto' || this.at[n.id] !== 0) { this.start(n, 0); continue; } }
      if (n.mode === 'goto') { this.lost[n.id] = (this.lost[n.id] || 0) + dt; if (this.lost[n.id] > 75) { const j = J[this.at[n.id]]; n.path = []; const c = typeof j[0] === 'string' ? this.chair(j[0]) : null; if (!n.seen(g.p)) n.put(n.space!, c ? this.beside(c) : V((j[0] as number[])[0], -1.57, (j[0] as number[])[1])); } continue; }
      if (w > 0) continue; this.start(n, (this.at[n.id] + 1) % J.length);
    }
  }
  private start(n: Npc, i: number) {
    const j = JOBS[n.id][i], s = this.space(n.id), N = this.net.get(s) || null, c = typeof j[0] === 'string' ? this.chair(j[0]) : null; if (c && this.t.ab.seat === c) { this.wait[n.id] = 4; this.at[n.id] = i; return; } this.at[n.id] = i; this.lost[n.id] = 0; this.wait[n.id] = 1e9; if (n.mode === 'seat') { const b = this.seatOut(n); n.unseat(); if (b) n.pos.copy(b); } n.mode = 'idle'; n.pose = 'stand'; n.face = null; n.task = j[4]; const to = c ? this.beside(c) : V((j[0] as number[])[0], -1.6, (j[0] as number[])[1]);
    n.goto(N, to, () => { if (c) { if (this.t.ab.seat === c) { this.wait[n.id] = 2; return; } n.sit(s, this.seat(c)); } else { n.face = V(j[1][0], 0, j[1][1]); n.work(1e9, j[2]); } n.task = j[4]; this.wait[n.id] = j[3] * (.8 + Math.random() * .5); }, 1.3);
  }
  private seatOut(n: Npc) { const c = this.t.ab.chairs.find(c => c.s === n.space && c.p.distanceTo(n.pos) < .3); return c ? this.beside(c) : null; }
  /** a chair somebody else is sitting in */ taken(c: { p: THREE.Vector3; s: Space }) { return this.all.some(n => n.mode === 'seat' && n.space === c.s && n.pos.distanceTo(c.p) < .5); }
  save() { return { told: this.told }; } restore(o: any) { this.told = o?.told || {}; if (this.ready) this.home(); }
}
const bye = (s = 'Later.'): [string, null] => [s, null];
const talk = (T: Record<string, Talk>) => Object.assign(TALK, T);
const T_ = (x: any) => x.g.trip as Trip, M = (x: any) => T_(x).crew.told;
talk({
  abara: { root: x => !T_(x).berthed ? 'away' : M(x).abara ? 'again' : 'hi', n: {
    hi: { s: 'So you are the one they are giving her to. Ruth Abara. I have been hanging on to that ship with four arms and a gangway for six years, and now I am supposed to let go because a form says so.', e: x => { M(x).abara = 1; }, c: [['Is she ready?', 'ready'], ['Tell me about the ship.', 'ship'], ['What is wrong with her?', 'wrong'], bye('I will bring her back.')] },
    ready: { s: 'Tanks closed, reactor at a third, rings balanced to four hundredths of a millimetre. She was ready last week. We only kept her because nobody wanted to be the one to say so.', c: [['What do I have to do?', 'todo'], ['What is wrong with her?', 'wrong'], bye('Then I will take her.')] },
    todo: { s: 'Down the gangway, port lock, forward along the spine, up the stair, left-hand chair. Press the big key. She backs out sideways by herself. If you want to fly her out by hand I cannot stop you, but I will be standing at that window with my hands over my face.', c: [['Tell me about the ship.', 'ship'], bye('Left-hand chair. Got it.')] },
    ship: { s: 'Two rings that never touch her. They squeeze the space in front and let it out again behind, and she sits in the quiet bit between. The ship herself does not go anywhere near as fast as light. The quiet bit does. Do not ask me why it is allowed. I only do the bolts.', c: [['Has anyone been inside the field?', 'who'], ['What is wrong with her?', 'wrong'], bye()] },
    who: { s: 'Eleven people, eleven weeks, out past Neptune and back. They all said the same thing. It is very quiet, and then you notice you have been holding a cup for ten minutes. Drink the coffee while it is hot, that is my advice.', c: [bye('I will remember that.')] },
    wrong: { s: 'Segment seventeen, forward ring. It passes every test and I do not like it. If it trips, go to ring access and reset it at the breaker, by hand. And pump two sulks when it is cold. Everything else is perfect, which is what worries me.', c: [['Segment seventeen. Ring access.', null], ['Tell me about the ship.', 'ship']] },
    again: { s: x => M(x).abara === 1 && W.at === 'earth' && T_(x).met0 ? 'She is still here and so are you. One of those is a problem.' : 'Coffee is in the ship, not here. I had it moved. That should tell you how sure I was that you would go.', c: [['What do I have to do?', 'todo'], ['Remind me what is wrong with her.', 'wrong'], bye()] },
    away: { s: 'You are standing in my yard and my ship is not. I should like somebody to explain that to me slowly.', c: [bye('It is a long story.')] } } },
  salazar: { root: x => M(x).salazar ? 'again' : 'hi', n: {
    hi: { s: 'Careful, that glass is colder than it looks. I am Mateo. I look after the rings. Seventy-two pieces each, and I have named none of them, whatever Varga says.', e: x => { M(x).salazar = 1; }, c: [['Which one is seventeen?', 'seven'], ['What will I see when they light?', 'light'], ['What is out there, at Asterion?', 'ast'], bye()] },
    seven: { s: 'Forward ring, a little below the top, on the side you cannot see from here. That is Gertrude. I mean seventeen.', c: [['What will I see when they light?', 'light'], bye('Goodbye, Gertrude.')] },
    light: { s: 'It starts at the top and runs down both sides until it meets itself. Then the stars go strange. Not streaks, everyone expects streaks. It is more like looking up through moving water. Go to the gallery by the core once, if you can. But do not stand there when it lets go.', c: [['Why not?', 'why'], bye('I will look.')] },
    why: { s: 'Because you will want to do it again. We had to send a man home.', c: [bye()] },
    ast: { s: 'Two small red suns, going round each other every eleven days. Four planets. The first one has rings and is pink. Properly pink, I have seen the plates. The other three are not places I would take my mother.', c: [['And the first one?', 'lyr'], bye()] },
    lyr: { s: 'Lyravia. The plates show five kinds of country and something moving in at least two of them. After that they show the inside of a lens cap, because the probe was sat on. That is the official wording. Sat on.', e: x => { x.note('Salazar says the probe on Lyravia was sat on by something.'); }, c: [['By what?', 'what'], bye()] },
    what: { s: 'Something with a very large behind. Take a camera.', c: [bye()] },
    again: { s: () => ['Rings are quiet. I keep looking anyway.', 'Segment seventeen says hello. I did not name it.', 'See the crane? That is me, on a good day.'][Math.floor(Date.now() / 4e4) % 3], c: [['What will I see when they light?', 'light'], ['What is out there, at Asterion?', 'ast'], bye()] } } },
  varga: { root: x => M(x).varga ? 'again' : 'hi', n: {
    hi: { s: 'Do not touch the coil. It is not dangerous, I have only just cleaned it.', e: x => { M(x).varga = 1; }, c: [['What is it for?', 'coil'], ['You built the pods?', 'pods'], ['Any advice?', 'adv'], bye('Not touching.')] },
    coil: { s: 'Spare for the forward ring. Nine hundred and forty kilos, wound by hand, because the machine did it too neatly. Too neat, and it sings. You want a little disorder in a coil. In people also.', c: [['You built the pods?', 'pods'], bye()] },
    pods: { s: 'Ladybirds. Four of them, all the same, except number three, which smells of paint. Two big windows so that you see what you are about to hit. Ten seconds to change your mind, then the clamps open. Down in two minutes, up in two minutes. The legs forgive a great deal. The windows forgive nothing.', c: [['What if one breaks down there?', 'broke'], bye('Number three. Noted.')] },
    broke: { s: 'Then you mend it, there is a kit under the back seat. Or you call, and the ship sends another down by itself. She will not leave the orbit without you. I soldered that rule into her myself. There is no switch for it.', c: [['Thank you for that.', null], ['Any advice?', 'adv']] },
    adv: { s: 'Keep your boots dry, count your people, and if something on that planet looks soft, assume it has thought about it longer than you have.', c: [bye()] },
    again: { s: 'Still clean. Still not for touching.', c: [['Tell me about the pods.', 'pods'], ['Any advice?', 'adv'], bye()] } } },
  tanaka: { root: x => W.phase === 'cruise' ? 'cruise' : /spool|form|collapse/.test(W.phase) ? 'busy' : !M(x).tanaka ? 'hi' : T_(x).b.id !== 'earth' ? 'orbit' : 'again', n: {
    hi: { s: 'Emi Tanaka, flight engineer. I come with the reactor. If you hear me swearing, it is going well. If I go quiet, put your suit on.', e: x => { M(x).tanaka = 1; }, c: [['Show me what I need to know.', 'know'], ['Where do I find you?', 'where'], ['Why did you sign up?', 'why'], bye('Good to have you.')] },
    know: { s: 'Engineering control is aft, end of the main spine. Two red handles: either one kills the reactor. The gallery behind the engine has shutters, close them if the light bothers you. Hibernation is on the starboard side, amidships, if you would rather miss the trip. I would not. But I am strange that way.', c: [['How long is the trip?', 'long'], ['What if something fails under way?', 'fail'], bye()] },
    long: { s: 'About a month on the clock on the wall. For you it is as long as you like. Sleep all of it, sleep half of it, or walk about and read the names people have scratched into things.', c: [['What if something fails under way?', 'fail'], bye()] },
    fail: { s: 'Most of it I mend before you notice. Two things need a person in the right place: segment seventeen, at the breaker in ring access, and coolant pump two, at the engineering board. WREN will tell you. She is very calm about it. It is maddening.', c: [bye('Ring access. Engineering board. Right.')] },
    where: { s: 'At my board, at the field desks, or in the mess with a cup I am not supposed to carry past the bulkhead.', c: [['Why did you sign up?', 'why'], bye()] },
    why: { s: 'My grandmother kept bees until there was nothing left for them to visit. She used to say a flower is a promise somebody else keeps. The Lyravia plates have flowers in them. Fields of something, anyway. I should like to see who is keeping it.', e: x => { x.trust('tanaka', .15); }, c: [bye('So would I.')] },
    busy: { s: 'Not now! Lovely timing. Not now.', c: [bye('Sorry.')] },
    cruise: { s: () => W.faults.length ? `${W.faults[0].name}. ${W.faults[0].fix} I can get to it, but you are closer.` : `Under way. ${W.dist.toFixed(2)} light-years to go and nothing is on fire. Listen to the floor. That note is the two rings agreeing with each other.`, c: [['What if they stop agreeing?', 'dis'], ['Why did you sign up?', 'why'], bye()] },
    dis: { s: 'Then the field lets go, politely, and we are a quiet ship in a very empty place. We start it again. It is not the end of anything. It only looks like it out of the window.', c: [bye('Comforting.')] },
    orbit: { s: x => `${body(T_(x).b.id).name}. Look at it. The orbit is good for as long as you like, WREN trims it. Take a pod, take your time. I will keep the coffee and the reactor going, in that order.`, c: [['Come down with me?', 'come'], ['What is the ground like?', 'ground'], bye()] },
    come: { s: 'Somebody has to be here when you need something. I will be the voice that says you should have come up an hour ago.', c: [bye('Fair.')] },
    ground: { s: x => ({ lyravia: 'Soft, wet and alive. A little lighter than home. The air is thick enough to carry a smell, and I am told there is one. Suits stay shut.', cindervale: 'Hot stone, black lakes that are not water, and a wind that gets up without asking. Nothing lives there. When the lamps on the stakes turn red, sit down behind something.', verdantis: 'Quiet. You will like it. Then the mist comes up and you cannot see your boots. Follow the stakes, and do not wade past your knees.', nivalith: 'Ice, glass, wind. It hums. Fill your lamps before you go.', vespera: 'Red ash over rock, and under the rock halls, and in the halls somebody. The nav computer calls it hazardous, and I would not argue with it. Walk slowly. Stay on the stone and off the ash. If the ground shivers, be somewhere else. And there are three doors down there that have never been opened by anybody but us.' } as Record<string, string>)[T_(x).b.id] || 'You know this one. You were born on it.', c: [bye('I will be careful.')] },
    again: { s: 'Reactor is idling. She hates idling. Shall we?', c: [['Show me what I need to know.', 'know'], ['Why did you sign up?', 'why'], bye('Soon.')] } } },
});
