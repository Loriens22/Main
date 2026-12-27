import * as THREE from 'three';
import { G, smooth } from '../../core/globals';
import { FOG_PARS } from '../../core/assets';
import type { Surface, LandLike } from '../../space/surface';
import type { Player } from '../../core/player';
import { Brine, type Liquid } from './brine';
import { Aurora } from './aurora';
import { cracks } from './cracks';
import { NI } from './nivalith';
import { land, cover, ICE } from './nivalmap';
/** Everything that stands, hangs and drifts on Nivalith, put together when the world is entered. Nothing here is alive */
const W4 = new Float32Array(4);
/** the hills and the edge of the shelf, as the ice shows them: a coarse sheet of the land from two hundred metres outwards */
function hills(base: number, mu: any) {
  const A = 220, R = 64, P: number[] = [], C: number[] = [], I: number[] = []; for (let j = 0; j <= R; j++) { const r = 150 * Math.pow(5200 / 150, j / R); for (let i = 0; i < A; i++) { const a = i / A * Math.PI * 2, x = Math.cos(a) * r, z = Math.sin(a) * r, h = land(x, z), e = Math.max(2, r * .012), ny = 1 / Math.hypot(1, (land(x + e, z) - h) / e, (land(x, z + e) - h) / e); cover(x, z, h, ny, W4); const ic = Math.max(0, 1 - W4[0] - W4[1] - W4[2] - W4[3]); P.push(x, h - base, z); const c = [.10, .20, .28].map((v, k) => v * ic + [.72, .76, .88][k] * W4[0] + [.05, .035, .075][k] * W4[1] + [.70, .64, .66][k] * W4[2] + [.48, .50, .62][k] * W4[3]); C.push(...c); if (j < R) { const b = j * A + i, d = j * A + (i + 1) % A; I.push(b, d, b + A, d, d + A, b + A); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('col', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I); g.computeVertexNormals();
  const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { uFogCol: G.uFogCol, uFogSun: G.uFogSun, uSunDir: G.uSunDir, uOrg: G.uOrg, uFog: G.uFog, uFogK: G.uFogK, uMist: G.uMist, uIn: G.uIn, uDay: G.uDay, uSunCol: G.uSunCol, uAuC: NI.uAuC, uB: NI.uB, uBc: NI.uBc, ...mu }, vertexShader: 'uniform float uY;uniform vec3 uOrg;attribute vec3 col;varying vec3 vC,vWPos,vN;varying float vH;void main(){vC=col;vN=normal;vH=position.y-uY;vWPos=position-uOrg;gl_Position=projectionMatrix*viewMatrix*vec4(vec3(position.x,2.*uY-position.y,position.z)-uOrg,1.);}', fragmentShader: `${FOG_PARS}uniform vec3 uDay,uSunCol,uAuC,uB,uBc;varying vec3 vC,vN;varying float vH;void main(){if(vH<1.2)discard;vec3 n=normalize(vN);vec3 c=vC*(uDay*(.6+.4*n.y)+uSunCol*max(dot(n,uSunDir),0.)+uBc*max(dot(n,uB),0.)+uAuC*.8);gl_FragColor=vec4(applyFog(c,vWPos),1.);}` })); m.frustumCulled = false; return m;
}
export async function nivalLand(s: Surface): Promise<LandLike> {
  const r = s.e.r as THREE.WebGLRenderer; NI.uCk.value = cracks(r); NI.uIc.value = ICE - s.base; const au = new Aurora(r, s.sky);
  const GLASS: Liquid = { land, level: () => ICE, top: ICE, sheets: [], pars: '', cut: '', hot: '', body: 'vec3(0.)', tint: 'vec3(1.)', rip: 1, base: 1, hide: [0, 0], skip: /^$/, dark: [.34, .42, .56] }; const ice = new Brine(s, GLASS); { const h = hills(s.base, ice.mu); ice.scene.add(h); ice.still.push(h); }
  const su = s.sky.mat.uniforms;
  /* the same objects, whoever looks at them */ const link = () => { NI.auA.value = au.u.auA.value; NI.auB.value = au.u.auB.value; NI.auM.value = au.u.auM.value; NI.auN.value = au.u.auN.value; NI.uAuC.value.copy(au.light.value); NI.uAuD.value.copy(au.from.value); NI.mT.value = ice.u.mT.value; NI.mP.value.copy(ice.u.mP.value); NI.mOn.value = ice.u.mOn.value; NI.sA.value = su.a.value; NI.sB.value = su.b.value; NI.sK.value = su.k.value; NI.sL.value = su.lit.value; const c = s.sky.cor; NI.cW.value.copy(c.cW.value); NI.cA.value.copy(c.cA.value); NI.cB.value.copy(c.cB.value); NI.cM.value.copy(c.cM.value); NI.cC.value.copy(c.cC.value); };
  s.e.before = (q, c) => { ice.mirror(q, c); link(); }; const at = new THREE.Vector3();
  const L_: LandLike = {
    aurora: au, ice, work: null as any, posts: null as any,
    update(dt, cam, _yaw, p: Player) {
      at.copy(p.space === s.space ? p.pos : cam); NI.uLt.value += dt; const hi = cam.y - s.height(cam.x, cam.z); au.update(dt, L_.act ?? .6, hi); ice.group.visible = hi < 260;
      { const L = s.sky.cor.cB.value; NI.uB.value.set(L.x, L.y, L.z); NI.uBc.value.copy(s.sky.sunColor).multiplyScalar(L.w * smooth(-.02, .06, L.y)); }
    },
    dispose() { s.e.before = null; au.dispose(); ice.dispose(); }
  }; return L_;
}
