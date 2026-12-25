import * as THREE from 'three';
import type { Dive } from './dive';
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
/** hangs something flat, 2 hw by 2 hh, on a wall that is not: feels the wall all over, leans it along, and in front of whatever sticks out furthest */
export function hang(d: Dive, from: THREE.Vector3, yaw: number, hw: number, hh: number, out = .3) {
  const R = d.view.realm, sx = Math.sin(yaw), cz = Math.cos(yaw), P: number[][] = []; for (let i = -4; i <= 4; i++) for (let j = -3; j <= 3; j++) { const a = i / 4 * hw, b = j / 3 * hh, t = R.ray(from.x + a * cz, from.y + b, from.z - a * sx, -sx, 0, -cz, 60); if (t > 0) P.push([a, b, t]); }
  const n = P.length || 1, m = P.reduce((q, e) => q + e[2], 0) / n; let aa = 1e-3, bb = 1e-3, at = 0, bt = 0; for (const [a, b, t] of P) { aa += a * a; bb += b * b; at += a * (t - m); bt += b * (t - m); }
  const ka = Math.max(-.3, Math.min(.3, at / aa)), kb = Math.max(-.3, Math.min(.12, bt / bb)); let c = m; for (const [a, b, t] of P) c = Math.min(c, t - ka * a - kb * b); c -= out;
  const X = V(cz - sx * ka, 0, -sx - cz * ka).normalize(), Y = V(-sx * kb, 1, -cz * kb).normalize(), Z = X.clone().cross(Y).normalize(); Y.copy(Z).cross(X); return { p: V(from.x - sx * c, from.y, from.z - cz * c), q: new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(X, Y, Z)), n: Z };
}
export function wall(d: Dive, from: THREE.Vector3, yaw: number, out = .35) { const R = d.view.realm, dx = -Math.sin(yaw), dz = -Math.cos(yaw); let t = 400; for (const [a, b] of [[0, 0], [2, 0], [-2, 0], [0, 2], [0, -2]]) { const k = R.ray(from.x + a * dz, from.y + b, from.z - a * dx, dx, 0, dz, 400); if (k > 0) t = Math.min(t, k); } return V(from.x + dx * (t - out), from.y, from.z + dz * (t - out)); }
/** a place on the wall for something small that is screwed to it, `r` across: looks a little to either side for where the wall is flattest */
export function screw(d: Dive, from: THREE.Vector3, yaw: number, r: number, out = .1) {
  const R = d.view.realm, sx = Math.sin(yaw), cz = Math.cos(yaw); let b = 1e9, P = V(), n = yaw;
  for (const a of [0, 3, -3, 6, -6, 9, -9]) { const T: [number, number, number][] = []; for (const [x, y] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1], [.7, .7], [-.7, .7], [.7, -.7], [-.7, -.7]]) { const q = a + x * r, t = R.ray(from.x + q * cz, from.y + y * r, from.z - q * sx, -sx, 0, -cz, 400); if (t > 0) T.push([x * r, y * r, t]); } if (T.length < 9) continue;
    const m = T.reduce((q, e) => q + e[2], 0) / 9, k = Math.max(-.5, Math.min(.5, T.reduce((q, e) => q + e[0] * (e[2] - m), 0) / T.reduce((q, e) => q + e[0] * e[0], 0))), e = T.map(q => q[2] - m - k * q[0]), lo = Math.min(...e), sp = Math.max(...e) - lo + Math.abs(a) * .03; if (sp < b) { b = sp; const t = m + lo * .5 - out; P = V(from.x + a * cz - sx * t, from.y, from.z - a * sx - cz * t); n = yaw + Math.atan(k); } }
  return b < 1e8 ? { p: P, yaw: n } : { p: wall(d, from, yaw, out), yaw };
}
