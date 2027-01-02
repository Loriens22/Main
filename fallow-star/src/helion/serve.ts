import * as THREE from 'three';
import { W } from '../warp/state';
import { audio } from '../core/audio';
import { mug, steam } from '../game/props';
import { MENUS, type Dish } from './boards';
import { bitsOf } from './fit';
import { material } from '../core/assets';
import type { Metro } from './metro';
/** Cafés and shops of the city: orders that are cooked, carried and eaten; shelves with a stock, a basket, a till that only says yes when it is paid */
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0);
export type { Ware, Shelf } from './wares'; import { PRISM, type Ware, type Shelf, GROVE } from './wares';
export const SHOPS: Record<string, { by: string; shelves: Shelf[] }> = { ...PRISM, ...GROVE,
  'Helix Provisions': { by: 'Between two trains', shelves: [
    { k: 'For the way', w: [{ n: 'Nut mix', c: 4, s: 'Salted. Gone before the third stop.' }, { n: 'Oat biscuits', c: 3, s: 'They crumble. The robots do not mind.' }] },
    { k: 'Kitchen', w: [{ n: 'Noodles, dried', c: 4, s: 'Wheat from the upper terraces.' }, { n: 'Red lentils', c: 5, s: 'A kilogram, enough for a week of soup.' }, { n: 'Canal salt', c: 3, s: 'From the ponds of the filter works. It really is.' }] },
    { k: 'Household', w: [{ n: 'Soap, two bars', c: 4, s: 'It smells of pine.' }, { n: 'Dish cloths', c: 5, s: 'Four of them, one with a mistake in the weave.' }] },
    { k: 'Paper', w: [{ n: 'Line map, folded', c: 3, s: 'All three lines, and where the sun stands at every stop.' }, { n: 'Notebook', c: 6, s: 'Ruled, with a pocket at the back.' }, { n: 'Pencils, three', c: 3, s: 'Cedar. Somebody grows cedar here.' }] },
    { k: 'Toys', w: [{ n: 'Wooden train', c: 12, s: 'Four cars and a round station. The bell works.' }, { n: 'Kite, small', c: 9, s: 'It flies best near the axle, where nothing weighs much.' }] },
    { k: 'Garden', w: [{ n: 'Tomato seeds', c: 3, s: 'For a balcony on the day side.' }, { n: 'Pot of basil', c: 5, s: 'Alive and hopeful.' }] },
    { k: 'Cooler', w: [{ n: 'Water, half a litre', c: 1, s: 'From the canal, filtered four times.' }, { n: 'Cold barley tea', c: 3, s: 'The drink of everybody who works on the lines.' }, { n: 'Yoghurt', c: 3, s: 'With plums at the bottom.' }] },
    { k: 'Bread', w: [{ n: 'Loaf, dark', c: 5, s: 'Baked this morning, still a little warm in the middle.' }, { n: 'Flat bread, four', c: 4, s: 'Folded in paper.' }] }] },
  'Orbit Provisions': { by: 'Everything one forgets to pack', shelves: [
    { k: 'Dry food', w: [{ n: 'Seed bars, six', c: 6, s: 'Sunflower and honey. They keep for a year.' }, { n: 'Rice crackers', c: 3, s: 'Loud in a quiet cabin.' }, { n: 'Soup cubes', c: 4, s: 'Eight evenings of soup.' }] },
    { k: 'For the cabin', w: [{ n: 'Lamp, small', c: 14, s: 'A reading lamp with a clamp. It fits the bunks of the Solstice.' }, { n: 'Hook tape', c: 5, s: 'Holds a mug to a wall when the weight goes away.' }, { n: 'Sewing kit', c: 7, s: 'Needles, thread, and a patch for a suit liner.' }] },
    { k: 'Tea and coffee', w: [{ n: 'Terrace tea, tin', c: 9, s: 'Grown on the Verdure Terraces, dried in the shafts of the lifts.' }, { n: 'Coffee beans, bag', c: 11, s: 'Roasted yesterday at First Cup.' }] },
    { k: 'Clothes', w: [{ n: 'Wool socks', c: 8, s: 'Every ship runs out of these first.' }, { n: 'Rain cape', c: 16, s: 'For Serenara. It rains sideways there.' }, { n: 'Scarf, blue', c: 12, s: 'Knitted in the Residential Arc.' }] },
    { k: 'Books and maps', w: [{ n: 'City plan, folded', c: 4, s: 'All eight districts. It never folds back the way it was.' }, { n: 'Paperback', c: 6, s: 'A story about a lighthouse, read to pieces by somebody before you.' }] },
    { k: 'Snacks', w: [{ n: 'Dried apple rings', c: 4, s: 'Sweet and a little like leather.' }, { n: 'Chocolate', c: 5, s: 'Eighty percent. The cocoa trees stand by the second lift.' }] },
    { k: 'Cooler', w: [{ n: 'Water, one litre', c: 1, s: 'From the canal, filtered four times.' }, { n: 'Plum juice', c: 3, s: 'Cloudy and cold.' }, { n: 'Lunch box', c: 7, s: 'Rice, greens, an egg.' }] },
    { k: 'Bottles and jars', w: [{ n: 'Pickled radish', c: 5, s: 'A jar of something pink and very sour.' }, { n: 'Hand cream', c: 6, s: 'For fingers that live in gloves.' }] }] },
};
type Order = { n: number; name: string; site: string; L: Dish[]; t: number; st: 'wait' | 'ready' | 'held' | 'set' | 'left'; o: THREE.Group; it: { o: THREE.Object3D; d: Dish; k: number; food: THREE.Object3D[]; gone: boolean }[]; p: THREE.Vector3; q: THREE.Quaternion; age: number };
const list = <T>(k: string, d: T): T => (W.science['aur.' + k] ??= d) as T;
export class Serve {
  orders: Order[] = []; private no = 13; private look = 0; private flat: THREE.Vector3 | null = null; private shop = ''; private set = 0;
  constructor(private m: Metro) { this.m.g.things.add({ id: 'aur.put', space: m.h.city, r: 2.4, cone: .80, at: (o: THREE.Vector3) => this.flat ? o.copy(this.flat) : o.set(1e9, 0, 0), label: () => this.held && !this.m.g.p.seated && this.flat ? 'Put the tray down' : null, act: () => { const h = this.held; if (h && this.flat) this.put(h, this.flat.clone(), this.m.g.p.fq.clone().multiply(this.m.g.p.base)); } }); }
  private get g() { return this.m.g; } get held() { return this.orders.find(o => o.st === 'held') || null; }
  /* ------------------------------------------------------------------ money */
  get cash(): number { return this.g.creative ? 1e9 : list('credits', 60); }
  /** takes the sum, or says no and takes nothing */
  pay(c: number): boolean { if (this.g.creative) return true; if (this.cash < c) { audio.play('deny'); this.g.ui.toast('Not enough credits. Nothing has been paid.'); return false; } W.science['aur.credits'] = this.cash - c; return true; }
  /** somebody pays the player */ gain(c: number) { if (!this.g.creative && c > 0) W.science['aur.credits'] = this.cash + Math.round(c); }
  private purse() { return this.g.creative ? 'Everything is free in creative mode.' : `You have ${this.cash} credits.`; }
  /* ------------------------------------------------------------------ cafés and kitchens */
  label(k: string, a: string): string | null { if (k === 'cafe') return this.orders.some(o => o.st === 'wait' && o.name === a) ? 'Your order is being made' : 'Order at ' + a; if (k === 'shelf') return null; return null; }
  menu(site: string, name: string, place?: { p: THREE.Vector3; q: THREE.Quaternion }) {
    const M = MENUS[name], g = this.g; if (!M) return; if (this.orders.some(o => o.st === 'wait' && o.name === name)) { g.ui.toast('Your order is being made.'); return; } const pick: Dish[] = []; const sum = () => pick.reduce((a, d) => a + d.c, 0);
    const open = () => g.ui.dialog(name, M.by, pick.length ? `${pick.map(d => d.n).join(', ')}. ${sum() ? `Together ${sum()} credits.` : 'It costs nothing.'}` : `What would you like? ${this.purse()}`, [...(pick.length ? [{ t: sum() ? `That is all, ${sum()} credits` : 'That is all', f: () => { g.ui.endDialog(); if (this.pay(sum())) this.order(site, name, pick, place); } }] : []), ...(pick.length < 3 ? M.list.filter(d => !pick.includes(d)).map(d => ({ t: `${d.n}, ${d.c || 'free'}`, f: () => { pick.push(d); audio.one('press', .3); open(); } })) : []), { t: 'Nothing, thank you', f: () => g.ui.endDialog() }]); open();
  }
  private order(site: string, name: string, L: Dish[], place?: { p: THREE.Vector3; q: THREE.Quaternion }) {
    const S = this.m.sites.get(site), T = place || S?.trays.find(t => t.name === name) || S?.trays[0]; if (!T) return; const n = ++this.no; const o = new THREE.Group(), it: Order['it'] = []; o.add(board()); L.forEach((d, i) => { const x = L.length === 1 ? 0 : (i - (L.length - 1) / 2) * (L.length > 2 ? .135 : .19), q = d.k === 3 ? cup(d.n) : dish(d.k); q.position.set(x, d.k === 3 ? .060 : .013, d.k === 3 ? -.045 : .01); o.add(q); it.push({ o: q, d, k: 0, food: q.userData.food || [], gone: false }); });
    const t = Math.max(...L.map(d => d.t)) + L.length * 1.5; this.orders.push({ n, name, site, L, t, st: 'wait', o, it, p: T.p.clone(), q: T.q.clone(), age: 0 }); audio.one('chime', .25, { r: 1.3 }); g_(this).ui.toast(`Order ${n} at ${name}. It takes about ${Math.round(t)} seconds.`);
  }
  private put(o: Order, p: THREE.Vector3, q: THREE.Quaternion) { this.g.acts.load = null; o.st = 'set'; o.p.copy(p); o.q.copy(q); this.m.h.city.root.add(o.o); o.o.position.copy(p); o.o.quaternion.copy(this.flatQ(p, q)); o.o.visible = true; audio.one('clunk', .22, { r: 1.5 }); this.wire(o); }
  /** level on the ground of the city at p, turned the way q looks */
  private flatQ(p: THREE.Vector3, q: THREE.Quaternion) { const y = V(-p.x, 0, -p.z).normalize(), z = V(0, 0, 1).applyQuaternion(q); z.addScaledVector(y, -z.dot(y)).normalize(); return new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(V().crossVectors(y, z), y, z)); }
  private wire(o: Order) {
    const g = this.g, id = `aur.o${o.n}.`; g.things.remove(t => t.id.startsWith(id)); const S = this.m.h.city; o.it.forEach((e, i) => { if (e.gone) return; const at = (v: THREE.Vector3) => v.copy(e.o.position).setY(e.o.position.y + .02).applyQuaternion(o.o.quaternion).add(o.o.position); const w = e.d.n.split(',')[0].toLowerCase(), free = () => o.st === 'set' && !e.gone;
      if (e.d.k === 3) { let n = 0; g.things.add({ id: id + i, space: S, at, r: 1.6, cone: .86, take: { k: 'cup', o: e.o, name: w }, label: () => free() ? 'Drink the ' + w : null, act: () => { if (++n >= 2) { e.gone = true; const d = e.o.userData.drink as THREE.Mesh; if (d) { d.position.y = -.034; d.scale.setScalar(.88); } this.done(o, e.d); } else { const d = e.o.userData.drink as THREE.Mesh; if (d) { d.position.y = -.004; d.scale.setScalar(.95); } } } }); }
      else g.things.add({ id: id + i, space: S, at, r: 1.6, cone: .86, label: () => free() ? 'Eat the ' + w : null, act: () => { audio.one('rustle', .12, { r: 1.6 }); const n = ++e.k; e.food.forEach(f => { f.scale.set(1 - n * .27, 1 - n * .16, 1 - n * .27); f.visible = n < 4; }); if (n >= 4) { e.gone = true; this.done(o, e.d); } } }); });
  }
  private done(o: Order, d: Dish) { this.g.ui.sub('', d.s); if (o.it.every(e => e.gone)) { o.st = 'left'; o.age = 0; } }
  /* ------------------------------------------------------------------ shops */
  /** the shelf of a kind in a shop: how many are left. A shelf is filled again when a new day of the city begins */
  private stock(shop: string, w: Ware): number { const S = list('stock', {} as Record<string, number>), k = shop + '|' + w.n; return S[k] ?? w.q ?? 6; }
  /** for the robots that fetch things: how many there are, and one less */ left(shop: string, w: Ware) { return this.stock(shop, w); } out(shop: string, w: Ware) { this.take(shop, w, 1); }
  private take(shop: string, w: Ware, n: number) { const S = list('stock', {} as Record<string, number>); S[shop + '|' + w.n] = this.stock(shop, w) - n; }
  shelf(shop: string, i: number) {
    const S = SHOPS[shop]?.shelves[i], g = this.g; if (!S) return; const B = list('basket', [] as { shop: string; i: number; n: string; c: number }[]);
    const open = () => g.ui.dialog(S.k, shop, `${B.length ? `In your basket: ${B.map(b => b.n.split(',')[0]).join(', ')}.` : S.w.map(w => w.s).slice(0, 1)[0]}`, [...S.w.map(w => { const n = this.stock(shop, w); return { t: n > 0 ? `${w.n}, ${w.c} ${w.c === 1 ? 'credit' : 'credits'}` : `${w.n}: sold out until tomorrow`, f: () => { if (n < 1) { audio.play('deny'); return; } if (B.length >= 8) { g.ui.toast('The basket is full.'); return; } B.push({ shop, i, n: w.n, c: w.c }); this.take(shop, w, 1); audio.one('rustle', .3); g.ui.toast(w.s); open(); } }; }), ...(B.some(b => b.i === i && b.shop === shop) ? [{ t: 'Put one back', f: () => { const k = B.findIndex(b => b.i === i && b.shop === shop), b = B.splice(k, 1)[0]; this.back(b); audio.one('rustle', .25, { r: .9 }); open(); } }] : []), { t: B.length ? 'That is all from here' : 'Only looking', f: () => g.ui.endDialog() }]); open();
  }
  private back(b: { shop: string; i: number; n: string }) { const w = SHOPS[b.shop]?.shelves[b.i]?.w.find(w => w.n === b.n); if (w) this.take(b.shop, w, -1); }
  till(shop: string) {
    const g = this.g, B = list('basket', [] as { shop: string; i: number; n: string; c: number }[]).filter(b => b.shop === shop), sum = B.reduce((a, b) => a + b.c, 0); const mine = list('bag', [] as { n: string; from: string; c: number; day: number }[]), here = mine.filter(b => b.from === shop && b.day === this.day);
    const clear = () => { W.science['aur.basket'] = (W.science['aur.basket'] as any[]).filter(b => b.shop !== shop); };
    if (!B.length) { g.ui.dialog('Till', shop, here.length ? 'Your basket is empty. Would you like to bring something back?' : 'Your basket is empty. Take what you like from the shelves.', [...here.slice(0, 4).map(b => ({ t: `Return: ${b.n}, ${b.c}`, f: () => { g.ui.endDialog(); const k = mine.indexOf(b); if (k >= 0) mine.splice(k, 1); if (!g.creative) W.science['aur.credits'] = this.cash + b.c; for (const [i, s] of (SHOPS[shop]?.shelves || []).entries()) if (s.w.some(w => w.n === b.n)) this.back({ shop, i, n: b.n }); audio.one('beep2', .3); g.ui.toast(`${b.n} is back on the shelf. ${b.c} credits returned.`); } })), { t: 'All right', f: () => g.ui.endDialog() }]); return; }
    g.ui.dialog('Till', shop, `${B.map(b => `${b.n}, ${b.c}`).join('. ')}. Together ${sum} credits. ${this.purse()}`, [{ t: `Pay ${sum} credits`, f: () => { g.ui.endDialog(); if (!this.pay(sum)) return; for (const b of B) mine.push({ n: b.n, from: shop, c: b.c, day: this.day }); clear(); audio.one('beep2', .35); audio.one('note', .3, { t: .25, r: 1.4 }); g.ui.toast(`Receipt: ${B.length} ${B.length === 1 ? 'thing' : 'things'}, ${sum} credits. In your bag now.`); } }, { t: 'Put everything back', f: () => { g.ui.endDialog(); for (const b of B) this.back(b); clear(); audio.one('rustle', .3); } }, { t: 'Not yet', f: () => g.ui.endDialog() }]);
  }
  /** over the counter, straight into the bag */
  sell(shop: string, by: string, L: Ware[]) {
    const g = this.g, mine = list('bag', [] as { n: string; from: string; c: number; day: number }[]);
    const open = (say?: string) => g.ui.dialog(shop, by, say || `What may it be? ${this.purse()}`, [...L.map(w => { const n = this.stock(shop, w); return { t: n > 0 ? `${w.n}, ${w.c}` : `${w.n}: all gone today`, f: () => { if (n < 1) { audio.play('deny'); return; } if (mine.length >= 40) { g.ui.toast('Your bag is full.'); return; } if (!this.pay(w.c)) return; this.take(shop, w, 1); mine.push({ n: w.n, from: shop, c: w.c, day: this.day }); audio.one('rustle', .3); audio.one('beep2', .25, { t: .2 }); open(`${w.s} ${g.creative ? '' : this.purse()}`); } }; }), { t: 'That is all, thank you', f: () => g.ui.endDialog() }]); open();
  }
  /** the day of the city, counted from the first */ get day() { return Math.floor((this.g.clock.t || 0) / 86400); }
  /* ------------------------------------------------------------------ one step */
  update(dt: number) {
    const g = this.g, p = g.p, city = this.m.h.city, on = p.space === city; if (this.set !== this.day) { if (this.set) W.science['aur.stock'] = {}; this.set = this.day; }
    /* out of the shop with a basket that is not paid for: it goes back by itself */ if (on) { const B = W.science['aur.basket'] as any[] | undefined; if (B?.length) { const s = this.m.shopAt(p.pos); if (s) this.shop = s; else if (this.shop) { this.shop = ''; for (const b of B) this.back(b); W.science['aur.basket'] = []; audio.play('beep'); g.ui.toast('Your basket was not paid for. It stays in the shop, and everything goes back on the shelf.'); } } }
    for (let i = this.orders.length - 1; i >= 0; i--) { const o = this.orders[i]; for (const e of o.it) e.o.userData.tick?.(dt, e.gone ? 0 : 1);
      if (o.st === 'wait') { const b = o.t; o.t -= dt; if (b > 4 && o.t <= 4) audio.one('flow', on ? .12 : 0, { r: 1.7 }); if (o.t <= 0) { o.st = 'ready'; city.root.add(o.o); o.o.position.copy(o.p); o.o.quaternion.copy(this.flatQ(o.p, o.q)); if (on && p.pos.distanceTo(o.p) < 60) { audio.one('bell', .22, { r: 1.5 }); g.ui.sub(o.name, `Order ${o.n}, please.`); } const id = `aur.o${o.n}.t`; g.things.add({ id, space: city, r: 2.6, cone: .84, at: (v: THREE.Vector3) => v.copy(o.p).addScaledVector(V(-o.p.x, 0, -o.p.z).normalize(), .05), label: () => o.st === 'ready' && !p.seated && !this.held ? 'Take the tray' : null, act: () => { o.st = 'held'; g.acts.load = o.o; g.things.remove(t => t.id === id); g.ui.toast('Sit down with it wherever you like.'); } }); } }
      else if (o.st === 'held') { if (!on && !this.m.car) { this.drop(o); continue; } if (p.seated && on) { const a = V(), q = new THREE.Quaternion(); p.seated.get(a, q); const f = V(0, 0, -1).applyQuaternion(q), u = V(-p.pos.x, 0, -p.pos.z).normalize(); let P: THREE.Vector3 | null = null; for (const r of [.50, .60, .42]) { const h = city.raycast(a.clone().addScaledVector(f, r).addScaledVector(u, .25), u.clone().negate(), 1.0); if (h && h.dist < .92 && h.normal.dot(u) > .9) { P = h.point.clone().addScaledVector(u, .004); break; } } if (!P) P = a.clone().addScaledVector(f, .34).addScaledVector(u, -.52); this.put(o, P, q); } }
      else if (o.st === 'left') { o.age += dt; if (o.age > 40 && (!on || p.pos.distanceTo(o.p) > 6 && V().copy(o.p).sub(p.eye).normalize().dot(p.look) < .5 || p.pos.distanceTo(o.p) > 45)) this.drop(o); } else if (o.st === 'set' && !on && !this.m.car) { o.age += dt; if (o.age > 120) this.drop(o); } }
    /* where a tray could be put */ this.look -= dt; if (this.look <= 0) { this.look = .16; this.flat = null; if (on && this.held && !p.seated) { const h = city.raycast(p.eye, p.look, 1.9), u = p.up; if (h && !h.mover && h.normal.dot(u) > .92) { const y = h.point.clone().sub(p.pos).dot(u); if (y > .55 && y < 1.25) this.flat = h.point.clone().addScaledVector(u, .004); } } }
  }
  private drop(o: Order) { if (this.g.acts.load === o.o) this.g.acts.load = null; o.o.removeFromParent(); this.g.things.remove(t => t.id.startsWith(`aur.o${o.n}.`)); this.orders.splice(this.orders.indexOf(o), 1); }
}
const g_ = (s: Serve) => (s as any).m.g as Metro['g'];
/* ------------------------------------------------------------------ what stands on a tray */
const mat = (c: number, r: number) => new THREE.MeshStandardMaterial({ color: c, roughness: r }); let bm: THREE.MeshStandardMaterial | null = null;
/** a tray of dark wood with a rim, as wide as the one the hands know how to hold */
function board() { const s = new THREE.Shape(), w = .214, h = .15, r = .03; s.moveTo(-w + r, -h); s.lineTo(w - r, -h); s.quadraticCurveTo(w, -h, w, -h + r); s.lineTo(w, h - r); s.quadraticCurveTo(w, h, w - r, h); s.lineTo(-w + r, h); s.quadraticCurveTo(-w, h, -w, h - r); s.lineTo(-w, -h + r); s.quadraticCurveTo(-w, -h, -w + r, -h); bm ||= material('PLAIN_4b3222_.5') as THREE.MeshStandardMaterial; const base = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: .006, bevelEnabled: false }).rotateX(-Math.PI / 2), bm); const i = new THREE.Path(), w2 = w - .009, h2 = h - .009, r2 = .022; i.moveTo(-w2 + r2, -h2); i.quadraticCurveTo(-w2, -h2, -w2, -h2 + r2); i.lineTo(-w2, h2 - r2); i.quadraticCurveTo(-w2, h2, -w2 + r2, h2); i.lineTo(w2 - r2, h2); i.quadraticCurveTo(w2, h2, w2, h2 - r2); i.lineTo(w2, -h2 + r2); i.quadraticCurveTo(w2, -h2, w2 - r2, -h2); i.lineTo(-w2 + r2, -h2); const t = s.clone(); t.holes.push(i); const rim = new THREE.Mesh(new THREE.ExtrudeGeometry(t, { depth: .018, bevelEnabled: true, bevelSize: .002, bevelThickness: .002, bevelSegments: 2, curveSegments: 6 }).rotateX(-Math.PI / 2), bm); const g = new THREE.Group(); g.add(base, rim); g.traverse(o => { o.castShadow = o.receiveShadow = true; }); return g; }
function cup(n: string) { const tea = /tea/i.test(n), o = mug(0xf1ede2, tea ? 0x8a3f10 : 0x20120a), v = steam(); o.add(v); o.rotation.y = -.7; o.userData.tick = (dt: number, k: number) => v.userData.tick(dt, k); return o; }
function dish(k: number) { const g = new THREE.Group(), f = new THREE.Group(); for (const b of bitsOf('DSH' + k)) { const m = new THREE.Mesh(b.geo, b.mat); m.castShadow = m.receiveShadow = true; const c = (b.mat as THREE.MeshStandardMaterial).name || ''; (/f1f1ec|2f4a5c|5e4630|STL|steel/i.test(c) ? g : f).add(m); } g.add(f); g.userData.food = [f]; return g; }
export { UP };
