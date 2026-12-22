// Character shading: skin with wrapped red scattering, two-lobe strand hair, wet eyes, detail-mapped cloth with fuzz.
import * as THREE from 'three'; import { U } from './materials.js';
const C = THREE.ShaderChunk;
const direct = (fn) => { const s = C.lights_physical_pars_fragment; const r = fn(s); if (r === s) console.warn('charmats: chunk changed'); return r; };
const SKIN_PARS = direct(s => s
  .replace('vec3 irradiance = dotNL * directLight.color;', `vec3 irradiance = dotNL * directLight.color;
	float nlRaw = dot( geometryNormal, directLight.direction ); vec3 wrapK = vec3( .34, .13, .07 ) * uSss;
	vec3 skinIrr = pow( saturate( ( vec3( nlRaw ) + wrapK ) / ( 1. + wrapK ) ), vec3( 1.15 ) ) * directLight.color;`)
  .replace(/reflectedLight\.directDiffuse \+= irradiance/, 'reflectedLight.directDiffuse += skinIrr'));
const HAIR_PARS = direct(s => s
  .replace('float dotNL = saturate( dot( geometryNormal, directLight.direction ) );', 'float dotNL = saturate( dot( geometryNormal, directLight.direction ) * .72 + .28 );')
  .replace('vec3 specularBRDF = BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );', `vec3 hh = normalize( directLight.direction + geometryViewDir );
	vec3 t1 = normalize( gHairT + geometryNormal * ( gHairShift - .06 ) ), t2 = normalize( gHairT + geometryNormal * ( gHairShift + .14 ) );
	float a1 = dot( t1, hh ), a2 = dot( t2, hh ), s1 = sqrt( max( 0., 1. - a1 * a1 ) ), s2 = sqrt( max( 0., 1. - a2 * a2 ) );
	vec3 specularBRDF = vec3( .055 ) * pow( s1, 90. ) + ( gHairC * .9 + .015 ) * .32 * pow( s2, 22. );`));
const head = (sh, pars, a, b = '') => { sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\n' + a).replace('#include <lights_physical_pars_fragment>', pars).replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + b); };
const f90 = (sh, v) => { sh.fragmentShader = sh.fragmentShader.replace('#include <lights_physical_fragment>', `#include <lights_physical_fragment>\n\tmaterial.specularF90 = ${v};`); };
const ONE = { value: 1 };
// shared tail: interior ambient (x sky, y lamp), lamp direction, status aura rim and Simona's blue half
const tail = (m, lib, rk = 1) => {
  const f = m.onBeforeCompile, key = m.customProgramCacheKey?.() ?? ''; m.onBeforeCompile = sh => { f?.call(m, sh); sh.uniforms.uAmb = lib.amb; sh.uniforms.uLD = lib.lampD; sh.uniforms.uAura = lib.aura; sh.uniforms.uBlue = lib.blue; sh.uniforms.uGhost = lib.ghost || ONE; sh.uniforms.uLampC = U.uLamp; sh.uniforms.uT = U.uTime;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vRest;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvRest = vec3( position );').replace('#include <skinning_vertex>', '#include <skinning_vertex>\n#ifdef USE_SKINNING\n vRest = ( bindMatrix * vec4( position, 1. ) ).xyz;\n#endif');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec4 uAmb, uAura; uniform vec3 uLD, uLampC; uniform float uBlue, uT, uGhost; varying vec3 vRest; float bay2( vec2 a ) { a = floor( a ); return fract( a.x * .5 + a.y * a.y * .75 ); }').replace('#include <clipping_planes_fragment>', `#include <clipping_planes_fragment>
	if ( uGhost < .99 && bay2( gl_FragCoord.xy * .5 ) * .25 + bay2( gl_FragCoord.xy ) + .03 > uGhost ) discard;`).replace('#include <aomap_fragment>', `#include <aomap_fragment>
	{ vec3 wN = inverseTransformDirection( normal, viewMatrix ); reflectedLight.indirectDiffuse *= uAmb.x; reflectedLight.indirectSpecular *= mix( .22, 1., uAmb.x ); float wr = .38 + .85 * saturate( dot( wN, uLD ) * .72 + .28 ); reflectedLight.indirectDiffuse += material.diffuseColor * uLampC * uAmb.y * wr; }`)
    .replace('#include <opaque_fragment>', `{ float rim = pow( 1. - saturate( dot( normal, normalize( vViewPosition ) ) ), 2.2 ) * ${rk.toFixed(2)}; outgoingLight = mix( outgoingLight, outgoingLight * ( .45 + uAura.rgb ), uAura.a * .55 ) + uAura.rgb * rim * uAura.a * ( .8 + .3 * sin( uT * 6. ) ); if ( uBlue > .001 ) { float side = smoothstep( -.02, .05, vRest.x + .02 * sin( vRest.y * 40. ) ); float vn = abs( sin( vRest.y * 38. + sin( vRest.x * 55. + uT ) * 2.2 + sin( vRest.z * 47. ) * 1.7 ) ); float br = pow( 1. - vn, 9. ) * .9 + rim * .8; vec3 bl = vec3( .05, .32, 1. ); outgoingLight = mix( outgoingLight, outgoingLight * vec3( .35, .6, 1.5 ) + bl * ( .10 + br * ( 1.2 + .8 * sin( uT * 5. - vRest.y * 7. ) ) ), side * uBlue ); } }
#include <opaque_fragment>`); };
  m.customProgramCacheKey = () => key + '|t' + rk;
};
export function setupCharacterMaterials(root, lib) {
  // lib: { strands: Texture, detail: name -> normal Texture, skinDetail?: Texture }
  const done = new Map();
  root.traverse(o => {
    if (!o.isMesh) return;
    const src = o.material, n = src.name; if (done.has(src)) { o.material = done.get(src); return; }
    let m = src; const u = src.userData || {};
    if (n === 'SKIN' || n === 'HANDS') {
      m.roughness = n === 'SKIN' ? .56 : .62; m.envMapIntensity = .9;
      m.onBeforeCompile = sh => { sh.uniforms.uSss = { value: 1 }; head(sh, SKIN_PARS, 'uniform float uSss;'); };
      m.customProgramCacheKey = () => 'skin';
    } else if (n === 'HAIR' || n === 'MHHAIR') {
      if (n === 'HAIR') m.map = lib.strands; m.side = THREE.DoubleSide; m.transparent = false; m.alphaTest = .36; m.alphaToCoverage = !!lib.a2c; m.roughness = .62; m.envMapIntensity = .38; m.metalness = 0;
      m.onBeforeCompile = sh => {
        head(sh, HAIR_PARS, 'vec3 gHairT; vec3 gHairC; float gHairShift;', `{ vec3 dpx = dFdx( - vViewPosition ), dpy = dFdy( - vViewPosition ); vec2 dux = dFdx( vMapUv ), duy = dFdy( vMapUv );
	vec3 tt = dpy * dux.x - dpx * duy.x; gHairT = length( tt ) > 1e-12 ? normalize( tt ) : vec3( 0., 1., 0. ); gHairC = diffuseColor.rgb; gHairShift = ( fract( floor( vMapUv.x * 220. ) * .618 ) - .5 ) * .12; normal = normalize( mix( normal, vec3( 0., 0., 1. ), .06 ) ); }`);
        f90(sh, '.12'); sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', `#include <map_fragment>
	{ vec2 ts = vec2( textureSize( map, 0 ) ); vec2 dx = dFdx( vMapUv * ts ), dy = dFdy( vMapUv * ts ); float lod = max( 0., .5 * log2( max( dot( dx, dx ), dot( dy, dy ) ) ) ); diffuseColor.a *= 1. + lod * .32; }`).replace('#include <lights_fragment_maps>', `#include <lights_fragment_maps>
	#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )
	{ vec3 upv = normalize( ( viewMatrix * vec4( 0., 1., 0., 0. ) ).xyz + geometryNormal * .55 ), hh = normalize( upv + geometryViewDir ); vec3 t1 = normalize( gHairT + geometryNormal * ( gHairShift - .06 ) ), t2 = normalize( gHairT + geometryNormal * ( gHairShift + .14 ) );
	float a1 = dot( t1, hh ), a2 = dot( t2, hh ), s1 = sqrt( max( 0., 1. - a1 * a1 ) ), s2 = sqrt( max( 0., 1. - a2 * a2 ) ); // strand sheen from the whole sky
	reflectedLight.indirectSpecular += getIBLIrradiance( upv ) * ( vec3( .042 ) * pow( s1, 24. ) + ( gHairC * .8 + .012 ) * .30 * pow( s2, 9. ) ); }
	#endif`);
      };
      m.customProgramCacheKey = () => 'hair' + (lib.a2c ? 1 : 0);
    } else if (n === 'EYES') { m.roughness = .06; m.envMapIntensity = 1.2; }
    else if (n === 'BROWS' || n === 'LASHES') { m.transparent = true; m.depthWrite = false; m.alphaTest = .02; m.roughness = .9; m.envMapIntensity = .3; m.polygonOffset = true; m.polygonOffsetFactor = -2; m.polygonOffsetUnits = -2; o.renderOrder = 2; }
    else if (n === 'TEETH') { m.roughness = .22; m.color.setScalar(.82); } else if (n === 'TONGUE') m.roughness = .35;
    else if (n.startsWith('CLOTH_')) {
      const t = u.detail && lib.detail(u.detail); m.envMapIntensity = .8;
      if (t) {
        const sheen = u.sheen || { fleece: .35, knit: .22, fabric: .1, twill: .05, nylon: .0 }[u.detail] || 0;
        m.onBeforeCompile = sh => {
          f90(sh, u.detail === 'nylon' ? '.7' : '.35'); sh.uniforms.dN = { value: t }; sh.uniforms.dR = { value: u.rep || 8 }; sh.uniforms.dS = { value: { nylon: .35, twill: .6, fabric: .6, knit: 1.1, fleece: 1. }[u.detail] || .6 }; sh.uniforms.dF = { value: sheen };
          sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D dN; uniform float dR, dS, dF;')
            .replace('#include <normal_fragment_maps>', C.normal_fragment_maps.replaceAll('mapN.xy *= normalScale;', 'mapN.xy *= normalScale; mapN.xy += ( texture2D( dN, vNormalMapUv * dR ).xy * 2. - 1. ) * dS;'))
            .replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n{ float nv = 1. - saturate( dot( normal, geometryViewDir ) ), fz = ( .10 + .90 * nv * nv * nv ) * ( dF + .10 ); reflectedLight.indirectDiffuse += ( diffuseColor.rgb * .6 + .05 ) * fz * irradiance; }');
        };
        m.customProgramCacheKey = () => 'cloth' + (u.detail === 'nylon');
      }
    }
    if (n !== 'BROWS' && n !== 'LASHES' && lib.amb) tail(m, lib, /HAIR/.test(n) ? .12 : 1); m.needsUpdate = true; done.set(src, m); o.material = m;
  });
  return root;
}
