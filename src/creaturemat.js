// Wet organic skin (bind-space triplanar, so wrinkles never swim) and independently tracking eyes for the outhouse creatures.
import * as THREE from 'three';
import { L, U, ARR } from './materials.js';
const inject = (m, key, uni, v, f) => { m.onBeforeCompile = (sh) => { for (const k of ['tA', 'tN', 'tO', 'uTime', 'uSkyC']) sh.uniforms[k] = U[k]; Object.assign(sh.uniforms, uni); v(sh); f(sh); }; m.customProgramCacheKey = () => key; return m; };
export const SHARED = { uDis: 0, uFlash: 0, uGlow: 1, uCharge: 0 };
export function creatureMaterials(info, low) {
  const u = { uDis: { value: 0 }, uFlash: { value: 0 }, uGlow: { value: info.glow }, uCharge: { value: 0 }, uDeq: { value: new THREE.Vector4(0, 0, 0, 1) } }, ue = { ...u, uDeq: { value: new THREE.Vector4(0, 0, 0, 1) }, uGaze: { value: info.eyes.map(e => new THREE.Vector4(...e.n, 0)) }, uIris: { value: new THREE.Color('#' + info.eye[0]) }, uPup: { value: new THREE.Color('#' + info.eye[1]) }, uLid: { value: new THREE.Color('#4a4436') } };
  while (ue.uGaze.value.length < 16) ue.uGaze.value.push(new THREE.Vector4(0, 0, 1, 0));
  const dis = `{ vec3 q = floor( vBP * 46. ); float n = fract( sin( dot( q, vec3( 12.99, 78.23, 37.7 ) ) ) * 43758.5 ) * .5 + .5 * fract( sin( dot( floor( vBP * 11. ), vec3( 9.1, 47.3, 21.7 ) ) ) * 9421.3 ); if ( n < uDis ) discard; gEdge = smoothstep( uDis + .10, uDis, n ) * step( .001, uDis ); }`;
  const skin = inject(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .5 }), 'cr-skin' + (low ? 'l' : 'h'), u, (sh) => {
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 _tint; uniform vec4 uDeq; varying vec3 vTn, vBP, vBN; varying mat3 vNR;').replace('#include <skinnormal_vertex>', '#include <skinnormal_vertex>\n vTn = pow( _tint.rgb / 255., vec3( 2.2 ) ); vBP = position * uDeq.w + uDeq.xyz; vBN = normal;\n#ifdef USE_SKINNING\n vNR = normalMatrix * mat3( bindMatrixInverse * ( skinWeight.x * boneMatX + skinWeight.y * boneMatY + skinWeight.z * boneMatZ + skinWeight.w * boneMatW ) * bindMatrix );\n#else\n vNR = normalMatrix;\n#endif');
  }, (sh) => {
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>\n${ARR}\nuniform float uTime, uDis, uFlash, uGlow, uCharge; uniform vec3 uSkyC; varying vec3 vTn, vBP, vBN; varying mat3 vNR; float gEdge = 0.; vec3 gW;`)
      .replace('#include <color_fragment>', `${dis}
 gW = pow( abs( normalize( vBN ) ), vec3( 4. ) ); gW /= gW.x + gW.y + gW.z; vec3 ta = aA( vBP.zy * 1.6, ${L.organic}. ) * gW.x + aA( vBP.xz * 1.6, ${L.organic}. ) * gW.y + aA( vBP.xy * 1.6, ${L.organic}. ) * gW.z;
 diffuseColor.rgb = vTn * ( .45 + 1.15 * ta ); diffuseColor.rgb = mix( diffuseColor.rgb, vec3( 1., .92, .8 ), uFlash * .6 );`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = mix( .66, .20, vColor.b ) * ( .8 + .4 * ta.r );')
      .replace('#include <normal_fragment_maps>', `{ vec3 bn = normalize( vBN ); vec3 d = vec3( 0. ); { vec2 a = aN( vBP.zy * 1.6, ${L.organic}. ).xy, b = aN( vBP.xz * 1.6, ${L.organic}. ).xy, c = aN( vBP.xy * 1.6, ${L.organic}. ).xy; d = vec3( 0., a.y, a.x ) * gW.x + vec3( b.x, 0., b.y ) * gW.y + vec3( c.x, c.y, 0. ) * gW.z; }
 ${low ? '' : `{ vec2 a = aN( vBP.zy * 5.3, ${L.organic}. ).xy, b = aN( vBP.xz * 5.3, ${L.organic}. ).xy, c = aN( vBP.xy * 5.3, ${L.organic}. ).xy; d += .55 * ( vec3( 0., a.y, a.x ) * gW.x + vec3( b.x, 0., b.y ) * gW.y + vec3( c.x, c.y, 0. ) * gW.z ); }`} vec3 q = normalize( vNR * normalize( bn + d * .85 ) ); normal = normalize( mix( normal, q, .85 ) ); }`)
      .replace('#include <aomap_fragment>', `{ float ao = vColor.r; reflectedLight.indirectDiffuse *= ao; reflectedLight.directDiffuse *= mix( 1., ao, .5 ); reflectedLight.indirectSpecular *= ao * ao; reflectedLight.directSpecular *= ao; vec3 V = normalize( vViewPosition ); float fr = pow( 1. - saturate( dot( normal, V ) ), 3. ); reflectedLight.indirectDiffuse += uSkyC * fr * .35 * ao;
#if NUM_DIR_LIGHTS > 0
 reflectedLight.directDiffuse += directionalLights[ 0 ].color * vTn * vColor.g * pow( saturate( dot( - V, directionalLights[ 0 ].direction ) ), 2. ) * .5;
#endif
 }`)
      .replace('#include <emissivemap_fragment>', `totalEmissiveRadiance += vTn * vColor.g * uGlow * ( .28 + .16 * sin( uTime * 2.1 + vBP.y * 7. + vBP.z * 4. ) + uCharge * 1.6 ) + vec3( 1., .55, .12 ) * gEdge * 2.5 + vec3( 1., .8, .6 ) * uFlash * .25;`);
  });
  const eye = inject(new THREE.MeshStandardMaterial({ roughness: .06 }), 'cr-eye' + info.eye[2], ue, (sh) => {
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 _eye; uniform vec4 uDeq, uGaze[ 16 ]; varying vec3 vED, vBP; flat varying vec4 vGz;').replace('#include <begin_vertex>', '#include <begin_vertex>\n vBP = position * uDeq.w + uDeq.xyz; vED = vBP - _eye.xyz; vGz = uGaze[ int( _eye.w + .5 ) ];');
  }, (sh) => {
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uTime, uDis, uGlow; uniform vec3 uIris, uPup, uLid; varying vec3 vED, vBP; flat varying vec4 vGz; float gEdge = 0., gLid = 0., gIr = 0.; vec3 gI;')
      .replace('#include <color_fragment>', `${dis}
 { vec3 d = normalize( vED ), g = normalize( vGz.xyz ); vec3 r = normalize( cross( vec3( .02, 1., .03 ), g ) ), u = cross( g, r ); float x = dot( d, r ), y = dot( d, u ), z = dot( d, g ); float a = atan( y, x ), q = length( vec2( x, y ) ) + step( z, 0. ) * 2.;
 float fib = .5 + .5 * sin( a * 23. + sin( a * 7. ) * 2.5 + q * 14. ); gIr = smoothstep( .64, .60, q ); float pu = ${['length( vec2( x * 3.4, y * .95 ) )', 'length( vec2( x, y ) ) * 1.5', 'length( vec2( x * .85, y * 3. ) )'][info.eye[2]]}; float pp = smoothstep( .36, .42, pu );
 vec3 sc = mix( vec3( .62, .56, .40 ), vec3( .45, .12, .08 ), smoothstep( .55, 1., fract( sin( floor( a * 9. ) ) * 43. ) ) * smoothstep( .6, 1., q ) * .7 ); gI = uIris * ( .45 + .75 * fib ) * mix( 1.25, .35, smoothstep( .30, .62, q ) ); vec3 c = mix( sc * .6, gI, gIr ); c = mix( uPup * .4, c, mix( 1., pp, gIr ) ); gI *= pp * gIr;
 float up = d.y; float op = 1. - vGz.w; gLid = smoothstep( op - .05, op, abs( up + .08 ) ); c = mix( c, uLid * ( .7 + .3 * sin( up * 60. ) ), gLid ); diffuseColor.rgb = c; }`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = mix( .07, .45, gLid );').replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance += gI * uGlow * ( 1. - gLid ) * .9 + vec3( 1., .55, .12 ) * gEdge * 2.;');
  });
  return { skin, eye, u, ue };
}
export function setupCreature(root, info, low) {
  const m = creatureMaterials(info, low); root.traverse(o => { if (!o.isMesh) return; const eye = o.name.startsWith('eyes'); o.material = eye ? m.eye : m.skin; o.frustumCulled = false; o.castShadow = o.receiveShadow = !eye;
    // packed meshes store positions as 16-bit fractions; the skin matrices undo that, the pattern and gaze maths need the same transform
    const k = o.skeleton, b = k && info.bones.find(q => q[0] === k.bones[0].name); if (b) { const e = k.boneInverses[0].elements; (eye ? m.ue : m.u).uDeq.value.set(e[12] + b[2][0], e[13] + b[2][1], e[14] + b[2][2], e[0]); } }); return m;
}
