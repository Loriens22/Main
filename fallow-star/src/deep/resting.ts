import * as THREE from 'three';
import { Cabin } from './cabin';
import type { Dive } from './dive';
/** What the instruments show while the vehicle hangs in the open, before anybody has gone anywhere: the same three faces as below, with nothing yet to say */
const RATE: Record<string, number[]> = { tarn: [160, 420, 800, 1700, 4200], mars: [200, 480, 900, 1200, 1700], jupiter: [2.4, 4.2, 7.6, 13, 24], lyravia: [370, 625, 910, 1200, 1500] };
const BASE: Record<string, string> = { tarn: 'the hoist', mars: 'the lift', jupiter: 'the gangway', lyravia: 'the lift' }, KIND: Record<string, string> = { tarn: 'sub', mars: 'rover', jupiter: 'skiff', lyravia: 'rover' };
export class Rest {
  private d: any; private cab: Cabin; private q = new THREE.Quaternion();
  constructor(id: string, boat: THREE.Object3D, frame = 1, sel: string | null = null, name = '') {
    const rings = (o: CanvasRenderingContext2D, S: number) => { o.clearRect(0, 0, S, S); o.lineWidth = 2; o.strokeStyle = 'rgba(240,235,200,.20)'; for (let i = 1; i < 4; i++) { o.beginPath(); o.arc(S / 2, S / 2, S * .155 * i, 0, 6.2832); o.stroke(); } o.beginPath(); o.moveTo(S / 2, S * .04); o.lineTo(S / 2, S * .96); o.moveTo(S * .04, S / 2); o.lineTo(S * .96, S / 2); o.stroke(); o.fillStyle = 'rgba(240,235,200,.85)'; o.beginPath(); o.moveTo(S / 2, S / 2 - 13); o.lineTo(S / 2 + 9, S / 2 + 10); o.lineTo(S / 2, S / 2 + 5); o.lineTo(S / 2 - 9, S / 2 + 10); o.fill(); };
    this.d = { w: { id, base: BASE[id], tools: sel ? { [sel]: [name || sel, ''] } : {}, gauge: id === 'jupiter' ? (b: number) => [b.toFixed(1), 'bar'] : undefined }, craft: { p: new THREE.Vector3(), v: new THREE.Vector3(), fwd: new THREE.Vector3(0, 0, -1), spec: { rating: (RATE[id] || RATE.tarn)[frame - 1], charge: 100 }, hull: 100, charge: 100, t: 99, hurtAt: -99, kind: KIND[id] }, depth: id === 'jupiter' ? 1 : 0, jobs: null, son: { age: 99, far: 110, draw: rings }, view: { realm: {} }, zone: '', docked: true, set: { state: { t: 0 } }, lampLevel: 0, tools: { sel, cool: {} }, cam: 'cabin' };
    this.cab = new Cabin(this.d as Dive, (n, t) => boat.traverse(o => { const m = o as THREE.Mesh, a = m.material as THREE.MeshStandardMaterial; if (!m.isMesh || a.name !== n) return; const c = a.clone(); c.onBeforeCompile = a.onBeforeCompile; c.customProgramCacheKey = a.customProgramCacheKey; c.name = n; c.emissiveMap = t; c.emissiveIntensity = 1.1; m.material = c; }));
  }
  tick(dt: number, body: THREE.Object3D, down: number, lamps: number) { const c = this.d.craft; if (this.d.w.id !== 'jupiter') this.d.depth = Math.max(0, down); c.p.y = -down; c.t += dt; body.getWorldQuaternion(this.q); c.fwd.set(0, 0, -1).applyQuaternion(this.q); this.d.lampLevel = lamps; this.d.set.state.t += dt; this.cab.tick(dt); }
  dispose() { this.cab.dispose(); }
}
