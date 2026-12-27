import type { Bit } from './station';
import { STATION, POSTS2, CHOIR, WALK, land, WATER } from './verdmap';
/** What stands where at Dry Foot, along the ways and beside the round pool; and what has grown over it. The plants (verdland) and the instruments (verdwork) both go by this list, so that they fit together */
const H = Math.PI / 2, S = STATION;
export const NIM = { x: CHOIR.x + 8.6, z: CHOIR.z + 17.6, yaw: Math.atan2(-8.6, -17.6) + .12 };
export const FBED = { x: -1.6, z: -8.2 };
/** each plaque stands at the right hand of whoever looks, and looks back */
const plaque = (p: (typeof POSTS2)[number]): Bit => { const a = Math.atan2(p.vx - p.x, p.vz - p.z) - (p.id === 'pool' ? 1.15 : .80), d = p.id === 'pool' ? 2.1 : 2.3; return { n: 'sign', id: 'sign.' + p.id, far: true, x: p.x + Math.sin(a) * d, z: p.z + Math.cos(a) * d, yaw: a + Math.PI }; };
export const BITS: Bit[] = [
  { n: 'shell', x: -7.4, z: 3.8, yaw: H }, { n: 'mast', x: 7.2, z: -6.4, yaw: H - .15 }, { n: 'herb', x: -5.2, z: -3.6, yaw: .55 }, { n: 'tubes', x: .6, z: 7.6, yaw: Math.PI - .12 }, { n: 'sonde', x: 5.6, z: 5.2, yaw: -2.36 + Math.PI },
  { n: 'fbed', x: FBED.x, z: FBED.z, yaw: 0 }, { n: 'uv', x: FBED.x + .1, z: FBED.z + 2.55, yaw: 0 }, { n: 'gas', x: 2.6, z: -7.6, yaw: .25 }, { n: 'sol', x: 9.0, z: .9, yaw: H }, { n: 'crate', x: -3.4, z: 7.6, yaw: 2.9, id: 'crate1' }, { n: 'crate', x: -4.7, z: 8.0, yaw: 3.6, id: 'crate2' }, { n: 'crate', x: 7.3, z: 7.4, yaw: -1.9, id: 'crate3' },
  { n: 'nim2', far: true, x: NIM.x, z: NIM.z, yaw: NIM.yaw }, ...POSTS2.map(plaque),
];
/** the footbridge over the fen: floats on the water, lies on whatever is higher. Heights over the water level of the map */
export const bridge = (): { x: number; z: number; yaw: number; y: number }[] => {
  const { a, b } = WALK, L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.round(L / 2.42), dx = (b[0] - a[0]) / L, dz = (b[1] - a[1]) / L, Y: number[] = []; for (let i = 0; i < n; i++) { let y = WATER + .05; for (let u = -1.2; u <= 1.21; u += .3) for (const v of [-.45, 0, .45]) { const q = (i + .5) * 2.42 + u; y = Math.max(y, land(a[0] + dx * q - dz * v, a[1] + dz * q + dx * v) + .02); } Y.push(y); }
  for (let k = 0; k < 6; k++) for (let i = 1; i < n - 1; i++) Y[i] = Math.max(Y[i], (Y[i - 1] + Y[i + 1]) / 2 - .015); return Y.map((y, i) => ({ x: a[0] + dx * (i + .5) * 2.42, z: a[1] + dz * (i + .5) * 2.42, yaw: Math.atan2(-dz, dx), y }));
};
/** a thing stands as low as the lowest ground under it */
const REACH: Record<string, number> = { shell: 1.6, mast: .8, walk: 0, herb: .7, fbed: .8, sonde: .6, nim2: .6, sign: .12 };
export const foot = (n: string, x: number, z: number, h: (x: number, z: number) => number) => { const R = REACH[n] ?? .35; let y = 1e9; for (const [i, j] of [[0, 0], [R, R], [R, -R], [-R, R], [-R, -R]]) y = Math.min(y, h(x + i, z + j)); return y; };
export const place = (b: Bit): [number, number] => b.far ? [b.x, b.z] : [S.x + b.x, S.z + b.z];
/** plants fitted to a thing: which, on what */
export const OVER: [string, string][] = [['over_a', 'shell'], ['over_b', 'nim2'], ['over_d', 'mast'], ...POSTS2.map(p => ['over_c', 'sign.' + p.id] as [string, string])];
/** six kinds in the tray: name, size, where along it */
export const TRAY: [string, number, number][] = [['finger_b', .80, -.80], ['bean_b', .36, -.48], ['caps_c', .42, -.16], ['moss_a', .23, .16], ['bubble_b', .92, .48], ['curl_b', .34, .80]];
export const TRAY_Y = .492;
