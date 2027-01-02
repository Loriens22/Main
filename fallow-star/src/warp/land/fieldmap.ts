import * as THREE from 'three';
import { clamp } from '../../core/globals';
import { edge, held } from './seramap';
/** the whole field as numbers, one every metre and a half: height, and how far inside the edge */
export const FIELD = { n: 624, step: 1.5, x0: 50 - 468, z0: -468 };
let F: { h: Float32Array; e: Float32Array } | null = null;
export function field() {
  if (F) return F; const { n, step, x0, z0 } = FIELD, h = new Float32Array(n * n), e = new Float32Array(n * n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = x0 + i * step, z = z0 + j * step, d = edge(x, z), k = j * n + i; e[k] = d; h[k] = d < 27 ? held(x, z) : -30; } return F = { h, e };
}
let HM: THREE.DataTexture | null = null;
/** the same as a picture: r how much it is held, g how high, b how far it is from here to the edge of the field */
export function heldMap() {
  if (HM) return HM; const { h, e } = field(), N = FIELD.n, H = THREE.DataUtils.toHalfFloat, d = new Uint16Array(N * N * 4); for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const q = j * N + i, k = q * 4, rim = i === 0 || j === 0 || i === N - 1 || j === N - 1, t = clamp((34 - e[q]) / 62); d[k] = H(rim ? 0 : t * t * (3 - 2 * t)); /* beyond the field the floor falls away; the cloud there makes its own heads, from the height of the rim on */ d[k + 1] = H(Math.max(h[q], -5)); d[k + 2] = H(rim ? 0 : clamp(-e[q], 0, 400)); d[k + 3] = H(1); }
  const t = HM = new THREE.DataTexture(d, N, N, THREE.RGBAFormat, THREE.HalfFloatType); t.minFilter = t.magFilter = THREE.LinearFilter; t.generateMipmaps = false; t.needsUpdate = true; return t;
}
