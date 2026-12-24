import * as THREE from 'three';
import { Person } from '../game/people';
import { deepen } from './medium';
/** somebody from upstairs, in the light of downstairs: the same body and the same living face, lit by the lamps of the deep and dimmed by its air */
export async function folk(id: string) {
  const p = new Person(id); await p.load(); const done = new Map<THREE.Material, THREE.Material>();
  p.root.traverse(o => {
    const m = o as THREE.Mesh; if (!m.isMesh) return; const a = m.material as THREE.MeshStandardMaterial; let b = done.get(a) as THREE.MeshStandardMaterial | undefined;
    if (!b) {
      b = a.clone(); b.userData = a.userData; const f = a.onBeforeCompile, k = a.customProgramCacheKey; deepen(b); const g = b.onBeforeCompile, q = b.customProgramCacheKey;
      /* the light of the surface is taken out again; the light of the deep takes its place */
      b.onBeforeCompile = (s, r) => { f.call(b!, s, r); s.fragmentShader = s.fragmentShader.replace('outgoingLight=applyFog(outgoingLight,vWPos);', ''); s.vertexShader = s.vertexShader.replace('gl_Position=projectionMatrix*mvPosition;', 'gl_Position=projectionMatrix*mvPosition;vDP=wpp.xyz;'); s.uniforms.uDust = { value: 0 }; s.uniforms.uCurve = { value: 0 }; g.call(b!, s, r); }; b.customProgramCacheKey = () => 'folk|' + k.call(a) + q.call(b!); b.envMapIntensity = 0; b.needsUpdate = true; done.set(a, b);
    }
    m.material = b; m.castShadow = m.receiveShadow = true;
  });
  p.probe.v.value.set(0, 0, 0); return p;
}
