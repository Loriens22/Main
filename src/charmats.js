// Character shading: skin with wrapped red scattering, two-lobe strand hair, wet eyes, detail-mapped cloth with fuzz.
import * as THREE from 'three';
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
	{ vec2 ts = vec2( textureSize( map, 0 ) ); vec2 dx = dFdx( vMapUv * ts ), dy = dFdy( vMapUv * ts ); float lod = max( 0., .5 * log2( max( dot( dx, dx ), dot( dy, dy ) ) ) ); diffuseColor.a *= 1. + lod * .32; }`);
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
            .replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n{ float fz = pow( 1. - saturate( dot( normal, geometryViewDir ) ), 3. ) * dF; reflectedLight.indirectDiffuse += ( diffuseColor.rgb * .6 + .05 ) * fz * irradiance; }');
        };
        m.customProgramCacheKey = () => 'cloth' + (u.detail === 'nylon');
      }
    }
    m.needsUpdate = true; done.set(src, m); o.material = m;
  });
  return root;
}
