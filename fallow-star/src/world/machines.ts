import * as THREE from 'three';
import { patch, Probe, type Model } from '../core/assets';
import { audio } from '../core/audio';
import { clamp } from '../core/globals';
/**
 * Small machinery that runs by itself: ceiling fans, extractors, clocks, tape drives, the lab centrifuge and shaker, the
 * workshop hoist and lathe, the camera over the greenhouse beds, the pendulum clock, strips at the air grilles, warning beacons.
 * The parts are nodes called A_m_<room>_<name>; what they do comes from custom properties written by tools/blender/lively.py.
 */
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), TAU = Math.PI * 2;
const AX: Record<string, THREE.Vector3> = { x: V(1, 0, 0), y: V(0, 0, -1), z: V(0, 1, 0) };
interface Mc { room: string; name: string; o: THREE.Object3D; kind: string; ax: THREE.Vector3; w: number; r: number; p0: THREE.Vector3; q0: THREE.Quaternion; a: number; v: number; t: number; k: number; i: number; st: number; to: number; ch: Record<string, Mc>; }
const rnd = (a: number, b: number) => a + Math.random() * (b - a), q = new THREE.Quaternion(), p = V(), wp = V();
export class Machines {
  all: Mc[] = []; private t = Math.random() * 50; private sec = -1; private tock = 0;
  /** true while the beacons should turn */ alarm: () => boolean = () => false;
  constructor(public m: Model, public hour: () => number, private tag: string) {
    for (const [n, o] of Object.entries(m.nodes)) { const g = n.match(/^A_m_([a-z]+)_(.+)/); if (!g) continue; const u = o.userData; this.all.push({ room: g[1], name: g[2], o, kind: u.anim || '', ax: (AX[u.ax] || AX.z).clone().multiplyScalar(u.anim?.[0] === 'c' && u.anim.length === 2 ? u.s ?? 1 : 1), w: u.w ?? 0, r: u.r ?? 0, p0: o.position.clone(), q0: o.quaternion.clone(), a: /^(rail|crab)$/.test(u.anim) ? 0 : Math.random() * TAU, v: /^(rail|crab|rope|hook|eye)$/.test(u.anim) ? 0 : u.w ?? 0, t: rnd(1, 6), k: u.b ?? 0, i: u.i ?? 0, st: 0, to: 0, ch: {} }); }
    for (const c of this.all) if (c.kind === 'crab' || c.kind === 'rail') for (const d of this.all) if (d.o.parent === c.o) c.ch[d.kind] = d; for (const c of this.all) if (c.kind === 'reel' && !c.k) { const d = this.all.find(d => d.kind === 'reel' && d.k && d.i === c.i && d.room === c.room); if (d) c.ch.b = d; }
  }
  rooms() { return [...new Set(this.all.map(c => c.room))]; }
  of(room: string) { return this.all.filter(c => c.room === room && !/^(rope|hook|eye)$/.test(c.kind)).map(c => c.o); }
  private turn(c: Mc, a: number) { c.o.quaternion.copy(c.q0).premultiply(q.setFromAxisAngle(c.ax, a)); }
  /** eye: where the listener is, in the coordinates of the model's parent */
  update(dt: number, eye: THREE.Vector3 | null) {
    const t = this.t += dt, h = this.hour(), s = Math.floor(h * 3600), beat = s !== this.sec; if (beat) { this.sec = s; this.tock = 0; } this.tock += dt; const near = (c: Mc, r: number) => { if (!eye) return 0; c.o.getWorldPosition(wp); this.m.root.worldToLocal(wp); return clamp(1 - wp.distanceTo(eye) / r); }; const hum: Record<string, number> = {}; const say = (k: string, v: number) => { hum[k] = Math.max(hum[k] || 0, v); };
    for (const c of this.all) {
      if (!c.o.visible && c.kind !== 'reel') { continue; }
      switch (c.kind) {
        case 'spin': c.a += c.w * dt; this.turn(c, c.a); if (c.w > 6.5 || c.w < -6.5) say('fan', near(c, 7) * .5); break;
        /* the second hand jumps and quivers like a slave clock */
        case 'ch': this.turn(c, -(h / 12 % 1) * TAU); break; case 'cm': this.turn(c, -(h % 1) * TAU); break;
        case 'cs': { const e = this.tock; this.turn(c, -((this.sec % 60) - Math.exp(-e * 16) * Math.cos(e * 62)) / 60 * TAU); break; }
        case 'reel': { if (c.k) break; /* tape: short bursts, stops, now and then a long rewind */ c.t -= dt; if (c.t < 0) { c.st = c.st === 0 ? (Math.random() < .16 ? 2 : Math.random() < .25 ? 3 : 1) : 0; c.t = c.st === 0 ? rnd(.25, 2.2) : c.st === 2 ? rnd(2, 5) : rnd(.18, 1.3); c.to = [0, 10, -26, -9][c.st]; } c.v += clamp(c.to - c.v, -90 * dt, 90 * dt); c.a += c.v * dt; this.turn(c, c.a); const d = c.ch.b; if (d) { d.a += c.v * 1.4 * dt; this.turn(d, d.a); } if (Math.abs(c.v) > 1) say('tape', near(c, 5) * .35); break; }
        case 'lathe': c.t -= dt; if (c.t < 0) { c.st = c.st ? 0 : 1; c.t = c.st ? rnd(18, 34) : rnd(9, 20); } c.v += ((c.st ? c.w : 0) - c.v) * Math.min(1, dt * (c.st ? 1.4 : .8)); c.a += c.v * dt; this.turn(c, c.a); say('lathe', near(c, 10) * .7 * c.v / c.w); break;
        case 'centri': c.t -= dt; if (c.t < 0) { c.st = c.st ? 0 : 1; c.t = c.st ? rnd(22, 40) : rnd(14, 24); } c.v += clamp((c.st ? c.w : 0) - c.v, -9 * dt, 14 * dt); c.a += c.v * dt; this.turn(c, c.a); say('centri', near(c, 6) * .5 * c.v / c.w); break;
        case 'shake': c.t -= dt; if (c.t < 0) { c.st = c.st ? 0 : 1; c.t = c.st ? rnd(16, 40) : rnd(4, 10); } c.v += ((c.st ? 1 : 0) - c.v) * Math.min(1, dt * 1.6); c.a += (4 + 12 * c.v) * dt; c.o.position.copy(c.p0).add(p.set(Math.cos(c.a), 0, Math.sin(c.a)).multiplyScalar(c.r * c.v)); break;
        case 'pend': { const a = Math.sin(t * Math.PI), b = Math.sin((t - dt) * Math.PI); this.turn(c, .085 * a); if (a > 0 !== b > 0) { const n = near(c, 9); if (n > .02) audio.play('tick', n * n * .5, a > 0 ? 1 : .86); } break; }
        case 'flutter': { const f = c.i * 1.7, g = .55 + .45 * Math.sin(t * .37 + f); c.o.rotation.set(.34 * g + .16 * Math.sin(t * 9.3 + f * 3) * g + .07 * Math.sin(t * 17.1 + f), .5 * Math.sin(t * 5.1 + f), .14 * Math.sin(t * 7.7 + f * 2)); break; }
        case 'beacon': { const on = this.alarm(); c.o.visible = true; if (on) { c.a += c.w * dt; this.turn(c, c.a); } c.o.children.forEach(o => { if (/EMIT/.test(((o as THREE.Mesh).material as THREE.Material)?.name || '')) o.visible = on; }); break; }
        case 'rail': this.rail(c, dt, t); break;
        case 'crab': this.crab(c, dt, near(c, 14), say); break;
      }
    }
    const L: [string, string, number][] = [['fan', 'vent', .5], ['tape', 'motorhum', .9], ['lathe', 'motorhum', .42], ['centri', 'motorhum', .8], ['hoist', 'motorhum', .34]]; for (const [k, s, f] of L) audio.set('m.' + this.tag + k, s, (hum[k] || 0) * .3, f, 'sfx');
  }
  silence() { for (const k of ['fan', 'tape', 'lathe', 'centri', 'hoist']) audio.set('m.' + this.tag + k, k === 'fan' ? 'vent' : 'motorhum', 0, .3, 'sfx'); }
  /** camera car over the beds: rolls to the next plant, swings its head down and looks */
  private rail(c: Mc, dt: number, t: number) {
    const x = c.a; c.t -= dt; if (c.st === 0 && c.t < 0) { c.st = 1; c.to = rnd(-c.r, c.r); } if (c.st === 1) { const d = c.to - x, tv = Math.sign(d) * Math.min(.42, Math.sqrt(2 * .22 * Math.abs(d))); c.v += clamp(tv - c.v, -.3 * dt, .3 * dt); c.a = x + c.v * dt; if (Math.abs(d) < .012) { c.st = 0; c.v = 0; c.t = rnd(4, 9); const e = c.ch.eye; if (e) { e.to = (Math.random() < .5 ? 0 : Math.PI) + rnd(-.5, .5); e.k = rnd(.25, .75); } } } c.o.position.copy(c.p0).addScaledVector(c.ax, c.a);
    const e = c.ch.eye; if (e) { const want = c.st ? (c.v * c.ax.x >= 0 ? -Math.PI / 2 : Math.PI / 2) : e.to + .18 * Math.sin(t * .8), tl = c.st ? .1 : e.k + .08 * Math.sin(t * 1.3); let d = (want - e.a) % TAU; if (d > Math.PI) d -= TAU; if (d < -Math.PI) d += TAU; e.v += (clamp(d * 2.4, -1.3, 1.3) - e.v) * Math.min(1, dt * 5); e.a += e.v * dt; e.st += (tl - e.st) * Math.min(1, dt * 2.2); e.o.rotation.set(-e.st, e.a, 0, 'YXZ'); }
  }
  /** the hoist: lift, travel with the load swinging behind, settle, lower, wait */
  private crab(c: Mc, dt: number, n: number, say: (k: string, v: number) => void) {
    const R = c.ch.rope, H = c.ch.hook; if (!R || !H) return; if (!H.k) { H.k = 1; H.a = 1; R.a = 0; c.t = 6; } let run = 0, acc = 0; c.t -= dt;
    const wind = (to: number) => { const d = to - H.a, tv = Math.sign(d) * Math.min(.16, Math.sqrt(2 * .12 * Math.abs(d))); H.v += clamp(tv - H.v, -.2 * dt, .2 * dt); H.a += H.v * dt; run = Math.abs(H.v) / .16; if (Math.abs(d) < .004) { H.v = 0; return true; } return false; };
    if (c.st === 0 && c.t < 0) c.st = 1; else if (c.st === 1) { if (wind(.18)) { c.st = 2; c.to = c.a < -c.r / 2 ? 0 : -c.r; } } else if (c.st === 2) { const d = c.to - c.a, tv = Math.sign(d) * Math.min(.32, Math.sqrt(2 * .14 * Math.abs(d))), v0 = c.v; c.v += clamp(tv - c.v, -.22 * dt, .22 * dt); acc = (c.v - v0) / Math.max(dt, 1e-3); c.a += c.v * dt; run = .5 + Math.abs(c.v); if (Math.abs(d) < .006) { c.v = 0; c.st = 3; c.t = 4; } } else if (c.st === 3 && c.t < 0) { if (wind(1)) { c.st = 0; c.t = rnd(14, 30); } }
    /* one swinging mass: rope plus the metre down to the middle of the pump */ const L = H.a + .75, g = 9.81 / L; R.v += (-g * Math.sin(R.a) - acc / L * Math.cos(R.a) - .22 * R.v) * dt; R.a += R.v * dt; c.o.position.copy(c.p0).addScaledVector(AX.x, c.a); const s = Math.sin(R.a), k = Math.cos(R.a); R.o.rotation.z = R.a; R.o.scale.y = Math.max(.05, H.a); H.o.position.set(R.p0.x + s * H.a, R.p0.y - k * H.a, R.p0.z); H.o.rotation.z = R.a; H.o.rotation.y = .12 * Math.sin(this.t * .23); say('hoist', n * .8 * clamp(run));
  }
}
/** enamelled dial with hands for the tall case clock; faces +X */
export function caseDial(M: Machines, room: string, at: THREE.Vector3, light: Probe) {
  const c = document.createElement('canvas'); c.width = c.height = 512; const g = c.getContext('2d')!; g.fillStyle = '#b08d48'; g.fillRect(0, 0, 512, 512); g.fillStyle = '#ece5d0'; g.beginPath(); g.arc(256, 256, 236, 0, 7); g.fill(); g.strokeStyle = '#2a251c'; g.lineWidth = 3; for (const r of [232, 214]) { g.beginPath(); g.arc(256, 256, r, 0, 7); g.stroke(); } g.fillStyle = '#1d1a14'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '600 50px Georgia,"Times New Roman",serif';
  ['XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'].forEach((n, i) => { g.save(); g.translate(256, 256); g.rotate(i * Math.PI / 6); g.fillText(n, 0, -178); g.restore(); }); for (let i = 0; i < 60; i++) { g.save(); g.translate(256, 256); g.rotate(i * Math.PI / 30); g.fillRect(i % 5 ? -1 : -3, -232, i % 5 ? 2 : 6, 18); g.restore(); } g.font = 'italic 24px Georgia,serif'; g.fillText('Longacre', 256, 330);
  const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 8; const m = new THREE.MeshStandardMaterial({ map: T, roughness: .5 }), k = new THREE.MeshStandardMaterial({ color: 0x15130f, roughness: .45 }); for (const x of [m, k]) patch(x, { bake: 'none', dust: false, probe: light }); const o = new THREE.Group(); o.position.copy(at); o.rotation.y = Math.PI / 2; o.add(new THREE.Mesh(new THREE.PlaneGeometry(.34, .34), m));
  for (const [n, L, w, z] of [['ch', .088, .011, .004], ['cm', .128, .007, .007]] as const) { const h = new THREE.Group(), b = new THREE.Mesh(new THREE.BoxGeometry(w, L * 1.18, .002), k), d = new THREE.Mesh(new THREE.CylinderGeometry(w, w, .003, 14).rotateX(Math.PI / 2), k); b.position.y = L * .41; h.position.z = z; h.add(b, d); o.add(h); M.all.push({ room, name: 'case' + n, o: h, kind: n, ax: V(0, 0, 1), w: 0, r: 0, p0: h.position.clone(), q0: h.quaternion.clone(), a: 0, v: 0, t: 0, k: 0, i: 0, st: 0, to: 0, ch: {} }); }
  return o;
}
/* ---- the globe in the director's office ---- */
const LAND: [string, number[]][] = [
  ['#b9a06a', [-168, 66, -156, 71, -128, 70, -110, 68, -95, 69, -82, 68, -78, 62, -94, 59, -92, 56, -82, 52, -79, 54, -78, 60, -66, 59, -56, 52, -66, 45, -70, 42, -76, 36, -81, 31, -80, 25, -83, 29, -90, 29, -97, 27, -97, 21, -90, 20, -87, 21, -88, 16, -83, 14, -82, 9, -78, 8, -84, 10, -92, 14, -105, 20, -110, 24, -114, 31, -120, 34, -124, 41, -124, 48, -134, 57, -148, 60, -160, 56, -164, 60]],
  ['#a98d58', [-78, 8, -72, 12, -62, 10, -51, 4, -50, 0, -35, -6, -39, -16, -48, -26, -57, -36, -65, -42, -69, -52, -74, -52, -73, -38, -70, -20, -80, -6, -80, 2]],
  ['#c2a872', [-6, 35, 10, 37, 20, 32, 32, 31, 43, 12, 51, 12, 40, -4, 40, -16, 33, -26, 27, -34, 18, -34, 12, -18, 13, -6, 9, 4, -8, 4, -17, 14, -16, 24]],
  ['#b39862', [-9, 43, -9, 37, -2, 37, 4, 42, 15, 39, 18, 40, 24, 37, 28, 41, 36, 36, 35, 30, 43, 13, 52, 17, 59, 23, 57, 26, 66, 25, 73, 20, 77, 8, 80, 15, 88, 22, 94, 17, 99, 8, 104, 1, 103, 10, 109, 13, 107, 21, 121, 29, 119, 37, 126, 35, 129, 43, 140, 50, 137, 54, 156, 57, 163, 61, 179, 65, 178, 69, 140, 73, 105, 77, 80, 73, 68, 68, 44, 67, 40, 65, 28, 71, 14, 67, 5, 61, 11, 58, 17, 62, 22, 60, 13, 55, 5, 53, -2, 48]],
  ['#c79f62', [114, -22, 122, -17, 130, -12, 137, -12, 141, -17, 143, -11, 150, -23, 153, -30, 149, -38, 140, -38, 131, -32, 116, -35]], ['#d8d2c0', [-55, 60, -44, 60, -22, 70, -20, 80, -40, 83, -62, 81, -68, 76]], ['#ded9ca', [-180, -90, -180, -78, -150, -77, -100, -73, -65, -66, -60, -74, -10, -70, 40, -69, 90, -66, 140, -66, 170, -72, 180, -78, 180, -90]],
  ['#b0955e', [-5, 50, 1, 51, 0, 53, -3, 58, -5, 58, -3, 54]], ['#b0955e', [130, 32, 136, 34, 141, 36, 142, 43, 139, 39, 132, 35]], ['#b39862', [44, -25, 50, -16, 47, -25]], ['#a98d58', [109, 1, 117, 6, 118, 0, 114, -4]], ['#a98d58', [96, 5, 105, -5, 114, -8, 104, -7]], ['#a98d58', [132, -1, 145, -5, 150, -10, 139, -8]], ['#b0955e', [173, -35, 178, -38, 170, -46, 167, -46, 173, -41]]];
export function floorGlobe(R: number, light: Probe) {
  const c = document.createElement('canvas'); c.width = 1024; c.height = 512; const g = c.getContext('2d')!, X = (l: number) => (l + 180) / 360 * 1024, Y = (l: number) => (90 - l) / 180 * 512; g.fillStyle = '#54706e'; g.fillRect(0, 0, 1024, 512); for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(${Math.random() < .5 ? '20,40,42' : '190,190,160'},.035)`; g.fillRect(Math.random() * 1024, Math.random() * 512, rnd(4, 40), rnd(1, 5)); }
  for (const [col, P] of LAND) { g.beginPath(); for (let i = 0; i < P.length; i += 2) g.lineTo(X(P[i]), Y(P[i + 1])); g.closePath(); g.lineJoin = 'round'; g.lineWidth = 9; g.strokeStyle = 'rgba(214,206,170,.22)'; g.stroke(); g.fillStyle = col; g.fill(); g.lineWidth = 1.6; g.strokeStyle = '#4c3d22'; g.stroke(); }
  g.lineWidth = 1; g.strokeStyle = 'rgba(40,32,18,.38)'; for (let l = -180; l < 180; l += 15) { g.beginPath(); g.moveTo(X(l), 0); g.lineTo(X(l), 512); g.stroke(); } for (let l = -75; l <= 75; l += 15) { g.beginPath(); g.moveTo(0, Y(l)); g.lineTo(1024, Y(l)); g.stroke(); } g.lineWidth = 2.4; g.strokeStyle = 'rgba(120,40,24,.7)'; g.beginPath(); g.moveTo(0, 256); g.lineTo(1024, 256); g.stroke();
  const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 8; const m = new THREE.MeshStandardMaterial({ map: T, roughness: .38 }); patch(m, { bake: 'none', dust: false, probe: light }); const o = new THREE.Mesh(new THREE.SphereGeometry(R, 48, 32), m); o.name = 'globe'; return o;
}
