import * as THREE from 'three';
import { letGo, model, Probe, type Duo, prime } from '../core/assets';
import { Space } from '../core/physics';
import { clamp, damp, smooth } from '../core/globals';
import { audio } from '../core/audio';
import { Things, Door, Airlock, wire } from '../game/things';
import type { Player } from '../core/player';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
/** HIGH YARD: the platform in Earth orbit that built SOLSTICE and holds her in its cradle. It shares the ship's axes while she lies in her berth */
const LINKS: [string, string, string][] = [['ylock', 'ycor', 'yin'], ['ycor', 'ygal', 'ycor'], ['ygal', 'yops', 'ops'], ['ygal', 'ywsh', 'wsh'], ['ygal', 'ygw', 'gw'], ['ygw', 'ygt', '*'], ['ygal', 'ytrs', 'trs'], ['ytrs', 'ycup', '*']];
interface Room { k: string; o: THREE.Object3D[]; box: THREE.Box3; duo: Duo; }
let duoN = 700;
export class Yard {
  root = new THREE.Group(); space: Space; rooms: Record<string, Room> = {}; doors: Door[] = []; D: Record<string, Door> = {}; N: Record<string, THREE.Object3D> = {}; A: Record<string, THREE.Vector3> = {}; loaded = false; lock!: Airlock; probe = new Probe(.4, .4, .4); private lamps: { m: THREE.MeshStandardMaterial; d: Duo; b: boolean }[] = []; private gang = new THREE.Group();
  /** gangway: 1 against the ship's side, 0 drawn in; arms: 1 holding her, 0 folded back */ gangTo = 1; gangK = 1; armTo = 1; armK = 1; /** claws round the shuttle's feet */ clampTo = 0; clampK = 0; alarm = 0; last = ''; room = ''; private base = new Map<THREE.Object3D, THREE.Vector3>(); private T = 0;
  /** where the shuttle stands: middle of the ring painted on the deck */ static PAD = V(-53.3, .92, -104); static DECK = -1.6;
  constructor(public things: Things) { this.root.name = 'yard'; this.space = new Space(this.root, 'yard'); this.space.surface = p => p.z < -80.2 ? 'metal' : p.z > 20.2 ? 'grate' : p.x > -50 ? 'grate' : 'metal'; this.space.gravity = (p, o) => this.weightless(p) ? o.set(0, 0, 0) : /* plates under the open deck pull less than those indoors */ o.set(0, p.z < -80 ? -5.6 : -9.81, 0); }
  weightless(p: THREE.Vector3) { return p.z > 20.25 && p.x < -49; }
  onDeck(p: THREE.Vector3) { return p.z < -79.95; }
  private room_(k: string) { return this.rooms[k] ||= { k, o: [], box: new THREE.Box3(), duo: { id: duoN++, a: { value: new THREE.Color(1, .97, .92) }, b: { value: new THREE.Color(.85, .9, 1) } } }; }
  async load(on?: (s: string) => void) {
    if (this.loaded) return this; on?.('the corridors'); await prime('yardi'); on?.('the cradle'); await prime('yardo'); this.loaded = true; const key = (n: string) => n.match(/^[RF]_(y.+)/)?.[1] || null, SETB = /^EMIT_(9fd4ff|86ecff|2f9a62|eafff2)/; this.probe.out.value = 0;
    const out = await model('yardo', {}); this.root.add(out.root); this.root.updateMatrixWorld(true); this.space.addStatic(out.cols, 'out'); Object.assign(this.N, out.nodes);
    const m = await model('yardi', { casts: /^R_/, indoor: () => true, probe: n => /^A_/.test(n) ? this.probe : null, duo: n => { const k = key(n); return k ? this.room_(k).duo : null; }, setb: s => SETB.test(s) }); this.root.add(m.root); this.root.updateMatrixWorld(true); this.space.addStatic(m.cols, 'in'); Object.assign(this.N, m.nodes);
    for (const [n, o] of Object.entries({ ...out.nodes, ...m.nodes })) { if (/^P_/.test(n)) { this.A[n.slice(2)] = o.getWorldPosition(V()); continue; } const k = key(n); if (k) { const r = this.room_(k); r.o.push(o); if (n[0] === 'R') r.box.union(new THREE.Box3().setFromObject(o)); } }
    this.doors.push(...wire(m, this.space, this.things, { prefix: 'yard.' })); for (const d of this.doors) this.D[d.name.replace('A_door_', '')] = d;
    /* the far length of the gangway is a room like the others, but it moves */ this.root.add(this.gang); for (const o of this.rooms.ygt?.o || []) this.gang.attach(o); if (this.N.A_ygang) this.gang.attach(this.N.A_ygang); if (this.N.A_gang) this.gang.attach(this.N.A_gang);
    for (const [n, o] of Object.entries(this.N)) if (/^A_(yarm|yclamp|ycrane|crane|robot)/.test(n)) { this.base.set(o, o.position.clone()); const c = new THREE.Box3().setFromObject(o).getCenter(V()), k = this.roomOf(c); if (k && /^A_(crane|robot)/.test(n)) this.rooms[k].o.push(o); }
    for (const n in this.N) if (/^A_seat_y/.test(n)) this.rooms[n[8 + 1] === 'g' ? 'ygal' : 'yops'].o.push(this.N[n]);
    const seen = new Set<THREE.Material>(); this.root.traverse(o => { const q = (o as THREE.Mesh).material as THREE.MeshStandardMaterial; if (q?.userData?.duo && !seen.has(q)) { seen.add(q); this.lamps.push({ m: q, d: q.userData.duo, b: q.userData.setb }); } });
    letGo(this.root, [...out.cols, ...m.cols]); this.lock = new Airlock(this.D.yout, this.D.yin, 3.6, 1); return this;
  }
  roomOf(p: THREE.Vector3) { for (const [k, r] of Object.entries(this.rooms)) { const a = r.box.min, b = r.box.max; if (p.x > a.x && p.x < b.x && p.z > a.z && p.z < b.z && p.y > a.y - .3 && p.y < b.y + .3) return k; } return ''; }
  inside(p: THREE.Vector3) { return p.z > -79.9 && !!this.roomOf(p); }
  /** out: seen from outside or from the shuttle: whatever has windows is lit and furnished */
  setVisible(p: THREE.Vector3 | null, near = 0) {
    const k = p ? this.roomOf(p) : ''; this.room = k; const L = new Set<string>(); if (!k) { if (near < 260) for (const q of ['ylock', 'ycor', 'ygal', 'ygw', 'ygt', 'ytrs', 'ycup']) L.add(q); if (near > 900) L.clear(); } else { L.add(k); let e = [k]; for (let i = 0; i < 4; i++) { const n: string[] = []; for (const a of e) for (const [x, y, d] of LINKS) { const b = x === a ? y : y === a ? x : ''; if (!b || L.has(b)) continue; if (i === 0 || d === '*' || (this.D[d]?.t ?? 0) > .004) { L.add(b); n.push(b); } } e = n; } for (const q of ['ygw', 'ygt', 'ygal', 'ycor', 'ytrs', 'ycup']) if (/^y(gal|gt|gw|cor|trs|cup)$/.test(k)) L.add(q); }
    const key = [...L].join(); if (key === this.last) return; this.last = key; for (const [n, r] of Object.entries(this.rooms)) for (const o of r.o) o.visible = L.has(n); for (const [a, b, d] of LINKS) if (this.D[d]) this.D[d].obj.visible = L.has(a) || L.has(b); if (this.D.yout) this.D.yout.obj.visible = true;
  }
  glowAt(p: THREE.Vector3, o: THREE.Vector3) { return this.inside(p) ? o.set(.40, .39, .38) : o.set(.02, .02, .025); }
  /** the ship lies in the berth and the gangway is home */ get joined() { return this.gangK > .995; }
  suited = false; berthed = true;
  update(dt: number, p: Player | null) {
    if (!this.loaded) return; this.T += dt; const g0 = this.gangK; this.gangK += clamp(this.gangTo - this.gangK, -dt * .10, dt * .10); if (this.gangK !== g0) audio.set('gang', 'motor', .16, .8, 'sfx'); else audio.set('gang', 'motor', 0, .8, 'sfx'); this.gang.position.x = -13.2 * (1 - smooth(0, 1, this.gangK)); this.armK += clamp(this.armTo - this.armK, -dt * .085, dt * .085); this.clampK += clamp(this.clampTo - this.clampK, -dt * .7, dt * .7);
    for (const [o, b] of this.base) { const n = o.name, i = +n.slice(-1); if (n.startsWith('A_yarm')) o.position.x = b.x - (i === 0 || i === 3 ? 17 : 12) * (1 - smooth(clamp(i * .1), .7 + i * .1, this.armK)); else if (n.startsWith('A_yclamp')) { const c = o.children[0] || o; void c; o.scale.setScalar(1); o.position.y = b.y - .26 * (1 - smooth(0, 1, this.clampK)); } else if (n.startsWith('A_ycrane')) o.rotation.y = .55 * Math.sin(this.T * .031 + i * 2.2) + (i ? -.4 : .5); else if (n.startsWith('A_crane')) o.position.z = b.z + 3.2 * Math.sin(this.T * .05); else if (n.startsWith('A_robot')) o.rotation.y = .5 * Math.sin(this.T * .23) + .25 * Math.sin(this.T * .61); }
    const gw = this.D.gw; if (gw) { gw.locked = this.berthed && this.joined ? '' : 'the ship is not at the gangway'; const near = !!p && p.space === this.space && p.pos.distanceTo(gw.centre) < 3.4 || !!p && p.pos.x > -50 && p.pos.x < -8 && Math.abs(p.pos.z + 31) < 2 && p.pos.x < -46.5; if (!gw.locked) gw.set(near); else if (gw.open) gw.set(false); }
    for (const d of this.doors) d.update(dt, p || undefined);
    if (p) { if (!this.suited && this.lock.air === 1 && !this.lock.busy) { /* nobody is let out without a suit */ const d = p.space === this.space ? p.pos.distanceTo(this.D.yin.centre) : 99; this.D.yin.set(d < (this.D.yin.open ? 3.2 : 2.4)); this.D.yout.set(false); } else this.lock.update(dt, p); }
    for (const [k, r] of Object.entries(this.rooms)) { const a = r.duo.a.value as THREE.Color, b = r.duo.b.value as THREE.Color, w = k === 'ylock' && this.lock.busy ? .45 + .4 * Math.sin(this.T * 4) : 1; a.setRGB(1 * w, .97 * w, .92 * w); if (k === 'ylock' && this.lock.busy) b.setRGB(1.1, .62, .22); else b.setRGB(.85, .9, 1); } for (const l of this.lamps) l.m.emissive.copy(l.m.userData.c0).multiply((l.b ? l.d.b.value : l.d.a.value) as THREE.Color); void damp;
  }
}
