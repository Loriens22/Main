import * as THREE from 'three';
import { FU } from './flora';
/** The other way to look at Lyravia: everything as if it were built of blocks. Corners go to a lattice, faces turn to the nearest of six directions, pictures are cut into squares. One switch (FU.uSty), no second set of shaders to wait for.
 *  `cell`: size of the lattice in the thing's own metres, 0 leaves corners where they are; `n`: squares along one picture; `side`: faces keep their light */
export function blocky<T extends THREE.Material>(m: T, cell: number, n: number, side = true): T {
  const f = m.onBeforeCompile, ck = m.customProgramCacheKey; m.onBeforeCompile = (s, r) => {
    f.call(m, s, r); s.uniforms.uSty = FU.uSty; const dec = (c: string) => /uniform[^;]*\buSty\b/.test(c) ? c : 'uniform float uSty;\n' + c;
    if (cell > 0) { const v = s.vertexShader, a = 'vec4 mvPosition=vec4(transformed,1.);', b = '#include <project_vertex>', at = v.includes(a) ? a : b; s.vertexShader = dec(v.replace(at, `if(uSty>.5)transformed=(floor(transformed/${cell.toFixed(4)})+.5)*${cell.toFixed(4)};\n${at}`)); }
    let g = s.fragmentShader.replace('#include <map_fragment>', THREE.ShaderChunk.map_fragment); for (const [t, u] of [['map', 'vMapUv'], ['normalMap', 'vNormalMapUv'], ['roughnessMap', 'vRoughnessMapUv']]) g = g.replace(new RegExp(`texture2D\\(\\s*${t}\\s*,\\s*${u}\\s*\\)`, 'g'), `textureGrad(${t},bkU(${u}),dFdx(${u}),dFdy(${u}))`);
    if (side) g = g.replace('#include <lights_physical_fragment>', `if(uSty>.5){vec3 bw=inverseTransformDirection(normal,viewMatrix),ba=abs(bw);bw=ba.y>max(ba.x,ba.z)*.85?vec3(0.,sign(bw.y),0.):ba.x>ba.z?vec3(sign(bw.x),0.,0.):vec3(0.,0.,sign(bw.z));normal=normalize((viewMatrix*vec4(bw,0.)).xyz);}\n#include <lights_physical_fragment>`);
    g = dec(g); const i = g.indexOf('void main()'); s.fragmentShader = g.slice(0, i) + `vec2 bkU(vec2 u){return uSty>.5?(floor(u*${n.toFixed(1)})+.5)/${n.toFixed(1)}:u;}\n` + g.slice(i);
  };
  m.customProgramCacheKey = () => ck.call(m) + `bk${cell}_${n}_${side ? 1 : 0}`; return m;
}
