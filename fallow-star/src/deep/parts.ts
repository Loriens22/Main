import * as THREE from 'three';
import { clone as cloneSkin } from 'three/examples/jsm/utils/SkeletonUtils.js';
import { again, decal, gl, tex, track } from '../core/assets';
import { deepen, W } from './medium';
const base = import.meta.env.BASE_URL, cache = new Map<string, Promise<THREE.Group>>(), mats = new Map<string, THREE.Material>();
export const deepScreens = new Map<string, THREE.Texture>();
const AO = { vertPars: 'attribute vec4 aBake;varying float vBk;', vert: 'vBk=aBake.r;', fragPars: 'varying float vBk;' }, black = new THREE.DataTexture(new Uint8Array([2, 6, 6, 255]), 1, 1); black.needsUpdate = true;
/** the same names as in the rest of the game ("hull#dcd8cb", "EMIT_fff0d6_6", "GLASS_clear"), lit by the water */
export function deepMat(name: string, ao = true): THREE.Material {
  const k = name + (ao ? '|ao' : ''); let m = mats.get(k) as THREE.MeshStandardMaterial; if (m) return m; const p = name.split('_'), c = (h: string) => new THREE.Color('#' + h.slice(0, 6)), a = ao ? AO : {}, f = ao ? 'dAO=vBk;' : '';
  if (name.startsWith('EMIT')) m = deepen(new THREE.MeshStandardMaterial({ color: 0, emissive: c(p[1]), emissiveIntensity: +(p[2] || 4), roughness: 1 }), { key: 'em' });
  else if (name.startsWith('GLASS')) { m = new THREE.MeshStandardMaterial({ color: 0x0a1210, roughness: .04, metalness: 0, transparent: true, opacity: 1, side: THREE.DoubleSide, depthWrite: false, premultipliedAlpha: true }); deepen(m, { key: 'gl', glow: `{vec3 gv=normalize(vViewPosition);float fr=pow(1.-abs(dot(gv,normalize(vNormal))),4.);diffuseColor.a=clamp(.03+.45*fr,0.,1.);vec3 r=reflect(rd,normalize(inverseTransformDirection(normal,viewMatrix)));outgoingLight+=murk(vDP,r,60.,uOpen)*(.05+fr*.8);}` }); }
  else if (name.startsWith('PLAIN')) m = deepen(new THREE.MeshStandardMaterial({ color: c(p[1]), roughness: +(p[2] ?? .5), metalness: +(p[3] ?? 0) * .85 }), { ...a, frag: f, key: 'pl' + ao });
  else if (name.startsWith('DECAL')) m = deepen(new THREE.MeshStandardMaterial({ map: decal(name.slice(6).replace('~', '')), color: 0xe8e2d2, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, roughness: .7 }), name.endsWith('~') ? { key: 'dk', frag: 'diffuseColor.rgb=vec3(.045,.04,.035);' } : { key: 'dc', frag: 'diffuseColor.rgb=vec3(.80,.77,.68);' });
  else if (name.startsWith('SCR')) { m = deepen(new THREE.MeshStandardMaterial({ color: 0x050709, roughness: .4, emissive: 0xffffff, emissiveIntensity: 1.1, emissiveMap: deepScreens.get(name) || black }), { key: 'sc' }); }
  else { const [full, sn] = name.split('@s'), [b, t] = full.split('#'), silt = (+(sn || 0)) / 10; m = new THREE.MeshStandardMaterial({ map: tex(`tex/${b}_a.webp`, true), normalMap: tex(`tex/${b}_n.webp`), roughnessMap: tex(`tex/${b}_o.webp`), roughness: 1, metalness: .8 }); m.metalnessMap = m.roughnessMap; const tint = { value: t ? c(t) : new THREE.Color(1, 1, 1) }; deepen(m, { ...a, key: 'tx' + (t ? 't' : '') + ao + (silt ? 's' : ''), uniforms: { uTint: tint, uSilt: { value: silt }, uSiltC: W.uSiltC }, fragPars: (ao ? AO.fragPars : '') + 'uniform vec3 uTint,uSiltC;uniform float uSilt;float dSl;',
    /* what has lain a long time has a coat on: thick where it faces up, none where it hangs */
    frag: (t ? 'diffuseColor.rgb=texture2D(map,vMapUv).rgb*mix(vec3(1.),uTint,texture2D(map,vMapUv).a);' : '') + f + (silt ? 'dSl=0.;{vec3 gn=normalize(cross(dFdx(vDP),dFdy(vDP)));float sq=texture2D(map,vDP.xz*.071).g*.6+texture2D(map,vDP.xz*.313).g*.5;dSl=smoothstep(.40,.86,gn.y+(sq-.35)*.55)*uSilt*1.25;dSl=clamp(dSl,0.,.94);diffuseColor.rgb=mix(diffuseColor.rgb,uSiltC*(.72+sq*.55),dSl);}' : ''), rough: silt ? 'roughnessFactor=mix(roughnessFactor,.96,dSl);metalnessFactor*=1.-dSl;' : '' }); }
  m.name = name; mats.set(k, m); return m;
}
export function deepScreen(name: string, t: THREE.Texture) { deepScreens.set(name, t); mats.forEach(m => { if (m.name === name) { (m as THREE.MeshStandardMaterial).emissiveMap = t; m.needsUpdate = true; } }); }
export const raw = (name: string) => { if (!cache.has(name)) cache.set(name, track(again(() => gl.loadAsync(`${base}models/${name}.glb`)).then(g => { const r = g.scene as unknown as THREE.Group; r.userData.clips = g.animations; return r; }).catch(e => { cache.delete(name); throw e; }))); return cache.get(name)!; };
export interface Kit { root: THREE.Group; n: Record<string, THREE.Object3D>; }
/** loads a hard model (vehicles, landmarks) and gives it deep materials */
export async function deepModel(name: string, remap: (n: string) => string = n => n): Promise<Kit> {
  const root = cloneSkin(await raw(name)) as THREE.Group, n: Record<string, THREE.Object3D> = {}; root.traverse(o => { if (!(o.parent && o.parent !== root && n[o.parent.name] && o.name.replace(/_\d+$/, '') === o.parent.name)) n[o.name] ||= o; const m = o as THREE.Mesh; if (!m.isMesh) return; if (/^COL/.test(m.name) || /^COL/.test(m.parent?.name || '')) { m.visible = false; return; } const g = m.geometry; if (g.attributes.color) { g.setAttribute('aBake', g.attributes.color); g.deleteAttribute('color'); } const nm = remap((m.material as THREE.Material).name); m.material = deepMat(nm, !!g.attributes.aBake && !/^(EMIT|GLASS|DECAL|SCR)/.test(nm)); const gls = nm.startsWith('GLASS'); m.castShadow = !/^(GLASS|EMIT|DECAL|SCR)/.test(nm); m.receiveShadow = !gls; if (gls) m.renderOrder = 6; });
  return { root, n };
}
void W;
