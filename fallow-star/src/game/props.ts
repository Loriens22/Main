import * as THREE from 'three';
import { patch, Probe } from '../core/assets';
import { clamp } from '../core/globals';
import type { Space } from '../core/physics';
import type { Things } from './things';
/** Small things that people hold. Built here, because each one is a handful of turned shapes. All sizes in metres, upright along +Y, middle at the origin. */
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), P2 = (x: number, y: number) => new THREE.Vector2(x, y);
const hash = (s: string) => { let h = 2166136261; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619); return h >>> 0; };
const gen = (h: number) => () => { h = Math.imul(h ^ h >>> 15, 2246822519) + 0x9e3779b9 | 0; return ((h ^ h >>> 13) >>> 0) / 4294967296; };
/** light where the player is: the same that falls on their hands */ export const heldLight = new Probe();
const mats = new Map<string, THREE.MeshStandardMaterial>();
const plain = (k: string, o: THREE.MeshStandardMaterialParameters) => { let m = mats.get(k); if (!m) { m = new THREE.MeshStandardMaterial(o); patch(m, { bake: 'none', dust: false, probe: heldLight }); mats.set(k, m); } return m; };
/** what a sample looks like, from its name: colour, darker second mineral, roughness, share of the second mineral */
const LOOK: [RegExp, number[], number[], number, number][] = [
  [/clay|dirt|soil|loam|iron|oxide|rust|jarosite/i, [.42, .22, .12], [.28, .15, .09], .9, .3], [/orange|glass/i, [.52, .22, .07], [.20, .08, .03], .28, .35], [/red s|allotrope/i, [.46, .15, .08], [.62, .42, .12], .7, .3], [/sulph|sulf/i, [.80, .68, .25], [.60, .42, .12], .6, .35],
  [/ice|frost|snow|clathrate|hydrate|nitrogen|methane|ammon|brine|pressure/i, [.80, .89, .95], [.58, .74, .84], .22, .4], [/silica|salt|carbonate/i, [.80, .78, .72], [.62, .58, .52], .6, .3],
  [/graphite|lava|basalt|plume|carbon/i, [.105, .10, .098], [.20, .19, .18], .78, .30], [/anorthosite|breccia/i, [.62, .61, .58], [.33, .32, .31], .85, .45], [/tholin|organic|foam/i, [.30, .15, .06], [.16, .08, .04], .8, .3], 
];
/** a hand specimen: a broken pebble with flat fracture faces and grains of two minerals */
export function chip(name: string, tint?: [number, number, number]) {
  const r = gen(hash(name)), L = LOOK.find(l => l[0].test(name)), a = L ? L[1] : tint ? tint.map(v => clamp(v * .5)) : [.4, .37, .33], b = L ? L[2] : a.map(v => v * .6), g = new THREE.IcosahedronGeometry(1, 24), p = g.attributes.position as THREE.BufferAttribute, c = new Float32Array(p.count * 3), v = V(), n: [THREE.Vector3, number][] = [];
  for (let i = 0; i < 11; i++) { const z = 1 - 2 * r(), t = r() * 6.283, q = Math.sqrt(1 - z * z); n.push([V(q * Math.cos(t), z, q * Math.sin(t)), .52 + r() * .34]); }
  const ns = (x: number, y: number, z: number, f: number) => Math.sin(x * f + Math.sin(y * f * 1.3) * 1.7) * Math.sin(y * f * .9 + Math.sin(z * f * 1.1) * 1.9) * Math.sin(z * f * 1.05 + Math.sin(x * f * .8) * 1.6);
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).normalize(); let d = 1; for (const [m, h] of n) { const k = v.dot(m); if (k > .05) d = Math.min(d, h / k); } d = Math.min(d, 1.02) * (1 + ns(v.x, v.y, v.z, 9) * .022 + ns(v.z, v.x, v.y, 23) * .009); const k = clamp((ns(v.x + 3, v.y, v.z, 15) + ns(v.y, v.z + 1, v.x, 34) * .8 - .12) * 6) * (L ? L[4] * 2 : .7), sh = .86 + .14 * ns(v.z, v.y, v.x, 47); p.setXYZ(i, v.x * d * .046, v.y * d * .034, v.z * d * .038); for (let j = 0; j < 3; j++) c[i * 3 + j] = (a[j] + (b[j] - a[j]) * k) * sh; }
  g.setAttribute('color', new THREE.BufferAttribute(c, 3)); g.computeVertexNormals(); const m = new THREE.Mesh(g, plain('chip' + (L ? L[3] : .85), { vertexColors: true, roughness: L ? L[3] : .85 })); m.castShadow = true; m.name = 'chip'; return m;
}
const lathe = (pts: [number, number][], m: THREE.Material, n = 32) => new THREE.Mesh(new THREE.LatheGeometry(pts.map(q => P2(q[0], q[1])), n), m);
/** clear sample bag, open at the top, with a numbered tag */
export function bag() {
  const g = new THREE.Group(), film = plain('film', { color: 0xdfe6e8, roughness: .18, metalness: 0, transparent: true, opacity: .34, side: THREE.DoubleSide, depthWrite: false }), b = lathe([[.004, -.085], [.030, -.080], [.050, -.062], [.056, -.02], [.055, .04], [.058, .075]], film, 28); b.scale.z = .55; b.renderOrder = 6; const lip = new THREE.Mesh(new THREE.TorusGeometry(.0575, .0022, 6, 40), plain('lip', { color: 0xd8a02c, roughness: .5 })); lip.rotation.x = Math.PI / 2; lip.position.y = .075; lip.scale.y = .55; const tag = new THREE.Mesh(new THREE.PlaneGeometry(.05, .026), plain('tag', { color: 0xe9e4d4, roughness: .7 })); tag.position.set(0, -.028, .0312); const bar = new THREE.Mesh(new THREE.PlaneGeometry(.036, .007), plain('ink', { color: 0x1c1c1c, roughness: .8 })); bar.position.set(0, -.031, .0316); g.add(b, lip, tag, bar); g.userData.lip = lip; g.userData.film = b; return g;
}
/** enamel mug with something hot in it */
export function mug(col = 0xe8e2d2, drink = 0x20120a) {
  const g = new THREE.Group(), e = plain('mug' + col, { color: col, roughness: .28 }), b = lathe([[0, -.045], [.034, -.045], [.038, -.041], [.040, .0], [.041, .045], [.0425, .047], [.0405, .0485], [.038, .046], [.0365, .0], [.034, -.038], [0, -.040]], e, 36), h = new THREE.Mesh(new THREE.TorusGeometry(.024, .0050, 10, 26, Math.PI * 1.12), e); h.rotation.z = -Math.PI * .56; h.position.set(.040, .002, 0); const rim = new THREE.Mesh(new THREE.TorusGeometry(.0412, .0013, 6, 40), plain('rim', { color: 0x2b3a52, roughness: .3 })); rim.rotation.x = Math.PI / 2; rim.position.y = .0482; const s = new THREE.Mesh(new THREE.CircleGeometry(.0378, 30), plain('drink' + drink, { color: drink, roughness: .06 })); s.rotation.x = -Math.PI / 2; s.position.y = .030; g.add(b, h, rim, s); g.userData.drink = s; g.traverse(o => { if ((o as THREE.Mesh).isMesh) o.castShadow = true; }); return g;
}
/** three rising wisps over a hot cup */
export function steam() { const g = new THREE.Group(), T = (() => { const c = document.createElement('canvas'); c.width = 32; c.height = 64; const x = c.getContext('2d')!; const q = x.createRadialGradient(16, 34, 1, 16, 34, 16); q.addColorStop(0, 'rgba(255,255,255,.55)'); q.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = q; x.fillRect(0, 0, 32, 64); return new THREE.CanvasTexture(c); })(); for (let i = 0; i < 3; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: T, transparent: true, depthWrite: false, opacity: 0, color: 0xb9b2a6 })); s.renderOrder = 7; g.add(s); } let t = Math.random() * 9; g.userData.tick = (dt: number, k = 1) => { t += dt; g.children.forEach((o, i) => { const u = (t * .42 + i / 3) % 1, s = o as THREE.Sprite; s.position.set(Math.sin(t * 1.3 + i * 2 + u * 3) * .010, .05 + u * .13, Math.cos(t * 1.1 + i) * .006); s.scale.set(.035 + u * .05, .06 + u * .08, 1); (s.material as THREE.SpriteMaterial).opacity = Math.sin(Math.PI * u) * .16 * k; }); }; return g; }
/** cups that stand about on tables, steaming, for whoever wants one */
export const cups: { s: Space; o: THREE.Object3D; v: THREE.Object3D }[] = [];
export function serve(T: Things, s: Space, at: THREE.Vector3, up: THREE.Vector3, id: string, may: () => boolean, col = 0xe8e2d2, what = 'coffee') {
  if (cups.some(c => c.o.name === id)) return; const o = mug(col, what === 'tea' ? 0x5a2708 : 0x20120a), v = steam(); o.name = id; o.position.copy(at).addScaledVector(up, .0455); o.quaternion.setFromUnitVectors(V(0, 1, 0), up).multiply(new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), Math.random() * 6.283)); s.root.add(o); v.position.copy(o.position); v.quaternion.copy(o.quaternion); s.root.add(v); cups.push({ s, o, v });
  T.add({ id, space: s, pos: o.position.clone(), r: 1.9, cone: .93, take: { k: 'cup', o, name: what }, label: () => may() ? 'Drink ' + what : null, act: () => { } });
}
