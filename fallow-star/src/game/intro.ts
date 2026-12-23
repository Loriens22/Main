import * as THREE from 'three';
import type { Game } from './game';
import * as M from '../world/earthmap';
import { smooth, bus } from '../core/globals';
import { audio } from '../core/audio';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
type Shot = { T: number; a: THREE.Vector3; b: THREE.Vector3; la: THREE.Vector3; lb: THREE.Vector3; t?: [string, string] };
const g_ = (x: number, z: number, y: number) => V(x, M.height(x, z) + y, z);
/** camera moves are plain data: start, end, look start, look end */
const shots = (): Shot[] => { const F = M.FIELDS.find(f => f.type === 'corn')!, cx = Math.max(F.x0 + 30, Math.min(F.x1 - 30, 90)), cz = Math.max(F.z0 + 20, Math.min(F.z1 - 20, 20)); const r = M.road[Math.round(M.road.length * .06)]; return [
  { T: 7.5, a: g_(cx + 46, cz + 6, 2.55), b: g_(cx + 24, cz + 3, 3.3), la: g_(cx - 60, cz - 6, 2.0), lb: g_(cx - 60, cz - 6, 4.2), t: ['', ''] },
  { T: 6.5, a: g_(r.x + 3, r.z + 30, .7), b: g_(r.x + 1.5, r.z + 12, 1.15), la: g_(r.x - 4, r.z - 60, 3), lb: g_(0, 0, 6), t: ['', ''] },
  { T: 6.5, a: g_(33, -27, 3.2), b: g_(27.5, -13, 2.4), la: g_(26, -22, 11), lb: g_(0, 0, 6.2), t: ['', ''] },
  { T: 7, a: g_(-9, 31, 1.4), b: g_(-6, 21, 1.9), la: g_(2, 4, 3.0), lb: g_(2, 0, 4.4), t: ['', ''] }]; };
export const MENU = { p: () => g_(-3.5, 25, 1.65), l: () => g_(-3.2, 0, 4.9) };
const look = (g: Game, p: THREE.Vector3, l: THREE.Vector3) => { g.cw.copy(p); g.cq.setFromRotationMatrix(new THREE.Matrix4().lookAt(p, l, V(0, 1, 0))); };
/** opening sequence; any key, click or tap ends it. Resolves when the menu framing is reached */
export async function intro(g: Game, skip: boolean) {
  const ui = g.ui; let sk = skip; const off = bus.on('skip', () => sk = true), t0 = () => { audio.init(); sk = true; }; addEventListener('pointerdown', t0, { once: true }); audio.mood = 'menu'; const L = shots(); g.introT = 0; if (!sk) ui.bars(true);
  await new Promise<void>(done => { let i = 0, t = 0; g.onIntro = dt => { if (sk || i >= L.length) { g.onIntro = null; done(); return; } t += dt; const s = L[i], k = smooth(-.12, 1.12, t / s.T); look(g, s.a.clone().lerp(s.b, k), s.la.clone().lerp(s.lb, k)); const e = Math.min(t / .7, (s.T - t) / .7, 1); ui.black(1 - Math.max(0, e)); if (t >= s.T) { i++; t = 0; } }; }); off(); removeEventListener('pointerdown', t0); ui.bars(false); ui.black(0);
  let t = 0; const p = MENU.p(), l = MENU.l(); g.onIntro = dt => { t += dt; look(g, p.clone().add(V(Math.sin(t * .05) * 1.6, Math.sin(t * .037) * .22, Math.cos(t * .041) * .9)), l.clone().add(V(Math.sin(t * .031) * .8, 0, 0))); }; g.onIntro(0);
}
export const endIntro = (g: Game) => { g.onIntro = null; g.introT = -1; };
