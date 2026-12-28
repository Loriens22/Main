import * as THREE from 'three';
const V = () => new THREE.Vector3();
/** the places of the twenty-four collectors, in the sphere's own axes that stand still: two rings of twelve */
export const slotAt = (i: number, t: number, o = V()) => { const in_ = i < 12, R = in_ ? 18000 : 26000, T = in_ ? 9400 : 16300, a = (i % 12) * Math.PI / 6 + (in_ ? 0 : .26) + Math.PI * 2 * (t % T) / T * (in_ ? 1 : -1), k = in_ ? .30 : -.42; return o.set(Math.cos(a) * R, Math.sin(a) * Math.sin(k) * R, Math.sin(a) * Math.cos(k) * R); };
