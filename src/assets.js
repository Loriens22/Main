// Loading: KTX2 texture arrays, meshopt GLBs, JSON, with progress reporting.
import * as THREE from 'three'; import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js'; import { KTX2Loader } from 'three/examples/jsm/loaders/KTX2Loader.js'; import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js';
export class Assets {
  constructor(renderer, base, basis) { this.base = base; this.gl = new GLTFLoader(); this.ktx = new KTX2Loader().setTranscoderPath(basis).detectSupport(renderer); this.gl.setKTX2Loader(this.ktx); this.gl.setMeshoptDecoder(MeshoptDecoder); this.c = new Map(); this.total = 0; this.done = 0; this.on = null; }
  once(k, fn) { if (!this.c.has(k)) { this.total++; this.on?.(this); const p = fn(); this.c.set(k, p); p.then(() => { this.done++; this.on?.(this); }, () => this.c.delete(k)); } return this.c.get(k); }
  glb(p) { return this.once(p, () => this.gl.loadAsync(this.base + p)); }
  json(p) { return this.once(p, () => fetch(this.base + p).then(r => { if (!r.ok) throw Error(p + ' ' + r.status); return r.json(); })); }
  bin(p) { return this.once(p, () => fetch(this.base + p).then(r => { if (!r.ok) throw Error(p + ' ' + r.status); return r.arrayBuffer(); })); }
  tex(p, srgb) { return this.once(p, () => (p.endsWith('.ktx2') ? this.ktx.loadAsync(this.base + p) : new THREE.TextureLoader().loadAsync(this.base + p)).then(t => { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; return t; })); }
  async arrays(dir, size, aniso = 4) { const [a, n, o] = await Promise.all(['a', 'n', 'o'].map(k => this.tex(`${dir}/${k}${size}.ktx2`, k === 'a'))); for (const t of [a, n, o]) { t.anisotropy = aniso; t.needsUpdate = true; } return { a, n, o }; }
}
