/** test bench for the deep places, not part of the published game: /deep.html?p=tarn */
import * as THREE from 'three';
import { Engine } from '../core/engine';
import { settings } from '../core/globals';
import { DeepView } from './deep';
import { deepModel } from './parts';
import { Body, undulate, beat } from './beast';
import { Flora } from './flora';
import { Fauna, Animal } from './minds';
import { Ground } from './ground';
import { TARN, TARN_OWN } from './species/tarn';
import { bench } from './brood/bench';

const q = new URLSearchParams(location.search); settings.quality = (q.get('q') || 'high') as any; settings.adaptive = false; settings.scale = +(q.get('s') || 1); const e = new Engine(document.getElementById('c') as HTMLCanvasElement), v = new DeepView(e, q.get('p') || 'tarn'); v.enter(); const L: any = (window as any).L = { e, v, THREE, W: null };
bench(L, e, v); let lampK = 260; const eye = new THREE.Vector3(0, -12, 90), rot = new THREE.Euler(0, 0, 0, 'YXZ');
L.lamp = (k: number) => lampK = k;
/** place the camera: at, looking at */
L.look = (x: number, y: number, z: number, a: number, b: number, c: number) => { eye.set(x, y, z); const d = new THREE.Vector3(a - x, b - y, c - z).normalize(); rot.set(Math.asin(d.y), Math.atan2(-d.x, -d.z), 0); };
const box = new THREE.Group(); v.scene.add(box); deepModel('coot').then(k => { box.add(k.root); L.k = k; for (const n in k.n) if (/^T_/.test(n) && n !== 'T_flash' || /^U_/.test(n)) k.n[n].visible = false; }); L.back = 13; L.side = 0; L.up = .28;
/** eye is where the boat is; the camera hangs behind and above it */
const fl = L.fl = new Flora(q.get('p') || 'tarn', v.rock, v.scene); const zero = new THREE.Vector3(); L.B = null; L.anim = null; L.undulate = undulate; L.beat = beat;
/** a specimen: name, look, scale, place, heading */
L.beast = async (n: string, look: any, sc: number, at: number[], yaw = 0, pitch = 0) => { if (L.B) L.B.dispose(); const b = L.B = await Body.load(n, look, sc); b.root.position.set(at[0], at[1], at[2]); b.root.rotation.set(pitch, yaw, 0, 'YXZ'); v.scene.add(b.root); await new Promise(r => setTimeout(r, 600)); return b.size; };
/** one animal with a mind of its own, or held in a pose: L.put('stalker', [x,y,z], size) */
const gd = L.gd = new Ground(v.realm), fa = L.fa = new Fauna(v.scene, gd, v.glows); L.Q = { p: new THREE.Vector3(0, 900, 0), v: new THREE.Vector3(), fwd: new THREE.Vector3(0, 0, -1), q: new THREE.Quaternion(), r: 2, loud: 0, lamp: 1, lampDir: new THREE.Vector3(0, 0, -1), hidden: 0, safe: false, dead: false, heat: 0, mass: 1 }; const SP = L.SP = Object.fromEntries([...TARN, ...TARN_OWN].map(s => [s.id, s]));
L.put = async (id: string, at: number[], k = 0, yaw = 0, n = [0, 1, 0]) => { const s = SP[id], p = new THREE.Vector3(at[0], at[1], at[2]); const a = new Animal({ id, sp: s, p, n: new THREE.Vector3(n[0], n[1], n[2]), k: k || s.k[1], seed: .37, zone: 0, lead: null, gone: 0, a: null, busy: false, mem: {} }, fa); a.s.a = a; await a.wake(); a.yaw = yaw; (a as any).orient(0, true); fa.live.push(a); await new Promise(r => setTimeout(r, 500)); L.a = a; return a; };
/** runs the animals without drawing */
L.live = (sec: number, d = 1 / 30) => { for (let t = 0; t < sec; t += d) { fa.cam.copy(e.cam.position); L.tick?.(d); for (const a of fa.live) a.step(d, L.Q); } }; L.clear = () => fa.clear();
/** free camera, not tied to the boat */
L.free = null;
const step = (dt: number) => { const Q = new THREE.Quaternion().setFromEuler(rot); e.shift.set(0, 0, 0); const f = new THREE.Vector3(0, 0, -1).applyQuaternion(Q), r = new THREE.Vector3(1, 0, 0).applyQuaternion(Q), u = new THREE.Vector3(0, 1, 0).applyQuaternion(Q); const cp = eye.clone().addScaledVector(f, -L.back * Math.cos(L.side)).addScaledVector(r, -L.back * Math.sin(L.side)).addScaledVector(u, L.back * L.up); let cq = L.side ? new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().lookAt(cp, eye, u)) : Q; if (L.free) { const [x, y, z, a, b, c] = L.free; cp.set(x, y, z); cq.setFromRotationMatrix(new THREE.Matrix4().lookAt(cp, new THREE.Vector3(a, b, c), new THREE.Vector3(0, 1, 0))); } e.setCam(cp, cq); L.anim?.(dt, v.t); e.cam.updateMatrixWorld(); box.position.copy(eye); box.quaternion.copy(Q); box.visible = L.back > 3; for (let i = 0; i < 2; i++) { const s = i ? 1 : -1, p = eye.clone().addScaledVector(r, s * 1.5).addScaledVector(u, -.6).addScaledVector(f, 2.6), d = f.clone().addScaledVector(r, s * .10).addScaledVector(u, -.06).normalize(); v.lamp(i, p, d, lampK); } v.update(dt); fl.update(e.cam.position, L.back > 3 ? eye : e.cam.position, zero, 3); };
L.step = step; L.draw = (dt = .016) => { step(dt); e.render(dt); };
/** wait until the rock near by is finished */
L.wait = async (sec = 30) => { const t = performance.now(); for (;;) { step(.016); if (v.ready && v.rock.pending() < 2 || performance.now() - t > sec * 1000) break; await new Promise(r => setTimeout(r, 30)); } return Math.round(performance.now() - t) + ' ms, drawn ' + v.rock.drawn.length; };
L.shot = async (sec = 30, n = 6) => { const w = await L.wait(sec); for (let i = 0; i < n; i++) L.draw(.12); return w; }; if (q.get('p') === 'jupiter') { await v.brew(); v.enter(); } L.ok = true;
if (q.has('live')) { let last = 0; const f = (t: number) => { requestAnimationFrame(f); L.draw(Math.min(.1, (t - last) / 1000)); last = t; }; requestAnimationFrame(f); }
