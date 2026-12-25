import * as THREE from 'three';
/** SWIFT's four bracing wires, from the belly to the underside of the wings: [side, wire, where it leaves the hull, where it takes hold of the wing while that is spread]. Printed by tools/deep/swift.py. */
const WIRES: [number, number, number[], number[]][] = [[1, 0, [1.167, -.534, -.35], [2.405, .633, -.609]], [1, 1, [1.101, -.504, .35], [2.405, .661, .047]]];
const a = new THREE.Vector3(), b = new THREE.Vector3(), UP = new THREE.Vector3(0, 1, 0);
/** the wires go where the wings go: each is a metre of wire, turned and stretched */
export function brace(n: Record<string, THREE.Object3D>) {
  for (const s of ['l', 'r']) { const k = s === 'l' ? -1 : 1, W = n['A_wing_' + s]; if (!W) continue; for (const [, i, h, w] of WIRES) { const o = n[`A_wire_${s}${i}`]; if (!o) continue; a.set(k * h[0], h[1], h[2]); b.set(k * w[0], w[1], w[2]).sub(W.position).applyQuaternion(W.quaternion).add(W.position).sub(a); const l = b.length(); o.position.copy(a); o.quaternion.setFromUnitVectors(UP, b.divideScalar(l)); o.scale.set(1, l, 1); } }
}
