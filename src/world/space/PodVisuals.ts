import * as THREE from 'three';
import type { Model } from '../../render/Assets';

/** Blender direction (x right, y forward, z up) -> three (x, z, -y) */
export const bdir = (d: number[]) => new THREE.Vector3(d[0], d[2], -d[1]);

const decalCache = new Map<string, THREE.Texture>();
function numberTexture(text: string, color: string) {
  const k = text + color;
  let t = decalCache.get(k);
  if (t) return t;
  const c = document.createElement('canvas');
  c.width = 256; c.height = 184;
  const x = c.getContext('2d')!;
  x.clearRect(0, 0, 256, 184);
  x.fillStyle = color;
  x.font = 'bold 150px "Helvetica Neue", Arial, sans-serif';
  x.textAlign = 'center';
  x.textBaseline = 'middle';
  x.fillText(text, 128, 98);
  t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  decalCache.set(k, t);
  return t;
}

/** the pod's number painted on its `decal` markers (one model, four pods) */
export function podDecals(m: Model, num: string) {
  // (repainted when the model changes pods: the old numbers go)
  const old: THREE.Object3D[] = [];
  m.root.traverse((o) => { if (o.userData.podDecal) old.push(o); });
  for (const o of old) o.removeFromParent();
  for (const d of m.ofKind('decal')) {
    const w = d.data.w ?? 0.4, h = d.data.h ?? 0.3;
    const mat = new THREE.MeshStandardMaterial({ map: numberTexture(num, d.data.color ?? '#d8401c'), transparent: true, roughness: 0.55, metalness: 0, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3, depthWrite: false });
    const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat);
    const n = bdir(d.data.face ?? [0, 1, 0]).normalize(), r = bdir(d.data.right ?? [-1, 0, 0]).normalize();
    r.addScaledVector(n, -r.dot(n)).normalize();
    const u = new THREE.Vector3().crossVectors(n, r);
    mesh.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(r, u, n));
    // the marker's parent is the model root (markers carry no rotation): place in that frame
    mesh.position.copy(d.node.position);
    d.node.parent?.add(mesh);
    mesh.renderOrder = 2;
    mesh.userData.podDecal = true;
  }
}

/** gear legs of a static (non-flying) pod model: down or stowed */
export function setPodGear(m: Model, down: number) {
  const e = down * down * (3 - 2 * down);
  for (const g of m.ofKind('gear')) {
    const n = g.node;
    if (!n.userData.__q0) n.userData.__q0 = n.quaternion.clone();
    const axis = bdir(g.data.axis ?? [1, 0, 0]).normalize();
    n.quaternion.copy(n.userData.__q0).multiply(new THREE.Quaternion().setFromAxisAngle(axis, ((g.data.angle ?? 90) * Math.PI) / 180 * (1 - e)));
  }
}

export interface PodHatch { node: THREE.Object3D; q0: THREE.Quaternion; open: number }
export function podHatch(m: Model): PodHatch | null {
  const n = m.part('pod_hatch');
  return n ? { node: n, q0: n.quaternion.clone(), open: 0 } : null;
}
/** t 0 closed .. 1 open: the plug swings outward about its hinge */
export function setPodHatch(h: PodHatch, t: number) {
  h.open = t;
  const e = t * t * (3 - 2 * t);
  const deg = Number(h.node.userData.open_deg ?? -105);
  h.node.quaternion.copy(h.q0).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), (deg * Math.PI) / 180 * e));
}
