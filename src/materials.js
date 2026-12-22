// World materials. The whole static world is drawn with one array-textured shader (WORLD) plus a few special surfaces;
// per-vertex: COLOR_0 = baked light (r sky visibility, g warm lamp light, b mask), _MAT = layer/rough/metal/flags, _TINT = colour.
import * as THREE from 'three';
export const LAYERS = 'amber asphalt bark brick carpet carpet_brown cast_iron cloth_woven concrete coral_knit corrugated fabric filth fleece fleece_mottle floor_planks floral_robe floral_scarf galvanised ice knit lino mud nylon organic paint_metal parquet pavers planks_blue planks_ceil planks_green planks_grey planks_teal plaster_clean plaster_old plaster_worn rooftile roughcast rubber_mat rusty shingle slush snow snow_packed stone_clad stripes_teal stucco_drag tablecloth tile_white twill upholstery velvet wallpaper wood_dark wood_light wood_varnish'.split(' ');
export const L = Object.fromEntries(LAYERS.map((n, i) => [n, i]));
const f = (v) => { const s = String(+v); return /[.e]/.test(s) ? s : s + '.'; }, l = (n) => f(L[n]);
export const U = {   // shared by every world material
  uTime: { value: 0 }, uLamp: { value: new THREE.Color(1, .76, .50).multiplyScalar(1.6) }, uSnow: { value: 1 }, uSnowCol: { value: new THREE.Color(.80, .85, .93) }, uWet: { value: .4 }, uSkyIn: { value: 1 }, uLampIn: { value: 1 },
  uTrack: { value: null }, uTrackBox: { value: new THREE.Vector4(0, 0, 64, 0) }, uWinLit: { value: 1 }, uHaze: { value: new THREE.Color() }, uSunD: { value: new THREE.Vector3(0, 1, 0) }, uSunC: { value: new THREE.Color() }, uSkyC: { value: new THREE.Color() }, tA: { value: null }, tN: { value: null }, tO: { value: null }
};
const NOISE = `
float h21( vec2 p ){ p = fract( p * vec2( 123.34, 456.21 ) ); p += dot( p, p + 45.32 ); return fract( p.x * p.y ); }
float vn2( vec2 p ){ vec2 i = floor( p ), f = fract( p ); f = f * f * ( 3. - 2. * f ); return mix( mix( h21( i ), h21( i + vec2( 1., 0. ) ), f.x ), mix( h21( i + vec2( 0., 1. ) ), h21( i + 1. ), f.x ), f.y ); }
float fb2( vec2 p ){ return vn2( p ) * .55 + vn2( p * 2.13 + 7.1 ) * .3 + vn2( p * 4.7 + 3.3 ) * .15; }
`;
export const ARR = `uniform highp sampler2DArray tA, tN, tO;
vec3 aA( vec2 u, float l ){ return texture( tA, vec3( u.x, - u.y, l ) ).rgb; }
vec3 aO( vec2 u, float l ){ return texture( tO, vec3( u.x, - u.y, l ) ).rgb; }
vec3 aN( vec2 u, float l ){ vec2 n = texture( tN, vec3( u.x, - u.y, l ) ).ra * 2. - 1.; return vec3( n, sqrt( max( 0., 1. - dot( n, n ) ) ) ); }
mat3 tbnOf( vec3 P, vec3 N, vec2 u ){ vec3 q0 = dFdx( P ), q1 = dFdy( P ); vec2 s0 = dFdx( u ), s1 = dFdy( u ); vec3 a = cross( q1, N ), b = cross( N, q0 ); vec3 T = a * s0.x + b * s1.x, B = a * s0.y + b * s1.y; float d = max( dot( T, T ), dot( B, B ) ); float k = d == 0. ? 0. : inversesqrt( d ); return mat3( T * k, B * k, N ); }
`;
const PARS = `
uniform float uTime, uSnow, uWet, uWinLit, uSkyIn, uLampIn; uniform vec3 uLamp, uSnowCol, uSunC; varying vec3 vWP, vWN; ${ARR}
float gSnow = 0., gBSky = 1., gBLamp = 0., gCav = 1.; ${NOISE}
`;
const VPARS = 'varying vec3 vWP, vWN;\n';
const VMAIN = `
{ vec4 wq = vec4( transformed, 1. ); vec3 wn = objectNormal;
#ifdef USE_INSTANCING
 wq = instanceMatrix * wq; wn = mat3( instanceMatrix ) * wn;
#endif
 vWP = LOCALP; vWN = LOCALN; }
`;
// opts: snow (dusting on upward faces), local (use object space), col / rough / normal / light / emi: extra GLSL
export function bake(m, o = {}) {
  const uni = { ...o.uniforms };
  m.onBeforeCompile = (sh) => {
    for (const k in U) sh.uniforms[k] = U[k]; for (const k in uni) sh.uniforms[k] = uni[k]; m.userData.sh = sh;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n' + VPARS + (o.vpars || '')).replace('#include <project_vertex>', (o.vmain || '') + '\n#include <project_vertex>\n' + (o.local ? VMAIN.replace('LOCALP', 'wq.xyz').replace('LOCALN', 'wn') : VMAIN.replace('LOCALP', '( modelMatrix * wq ).xyz').replace('LOCALN', 'normalize( mat3( modelMatrix ) * wn )')));
    let s = sh.fragmentShader.replace('#include <common>', '#include <common>\n' + PARS + (o.pars || ''));
    s = s.replace('#include <color_fragment>', `
#ifdef USE_COLOR_ALPHA
 gBSky = vColor.r; gBLamp = vColor.g;
#endif
${o.col || ''}
${o.snow ? `{ float nn = fb2( vWP.xz * 3.1 ) ; gSnow = smoothstep( .52, .80, normalize( vWN ).y + ( nn - .5 ) * .5 ) * uSnow * smoothstep( .30, .62, gBSky ) * float( ${o.snow} ); diffuseColor.rgb = mix( diffuseColor.rgb, uSnowCol * ( .92 + .12 * nn ), gSnow ); }` : ''}`);
    s = s.replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>\n${o.rough || ''}\n roughnessFactor = mix( roughnessFactor, .82, gSnow );`)
      .replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>\n${o.metal || ''}\n metalnessFactor *= 1. - gSnow;`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\n${o.normal || ''}\n normal = normalize( mix( normal, nonPerturbedNormal, gSnow * .75 ) );`)
      .replace('#include <lights_physical_fragment>', `#include <lights_physical_fragment>\n${o.phys || ''}`)
      .replace('#include <aomap_fragment>', `#include <aomap_fragment>\n${o.light || ''}
 { float so = gBSky; reflectedLight.indirectDiffuse *= so * gCav; reflectedLight.directDiffuse *= mix( 1., gCav, .6 ); reflectedLight.indirectSpecular *= saturate( pow( saturate( dot( geometryNormal, geometryViewDir ) ) + so, exp2( - 16. * material.roughness - 1. ) ) - 1. + so );
#ifdef USE_CLEARCOAT
 clearcoatSpecularIndirect *= mix( .25, 1., so );
#endif
 reflectedLight.indirectDiffuse += material.diffuseColor * uLamp * gBLamp * gCav; }`)
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n' + (o.emi || ''));
    sh.fragmentShader = s; if (o.after) o.after(sh);
  };
  const key = 'b' + JSON.stringify([o.snow, o.local, o.pars, o.col, o.rough, o.normal, o.light, o.emi, o.vmain, o.metal, o.phys, o.key]); m.customProgramCacheKey = () => key; m.vertexColors = true; return m;
}
const std = (o) => new THREE.MeshStandardMaterial(o);
const SPARK = `{ vec2 g = vWP.xz * 260. + vWP.y * 91.; float px = length( fwidth( vWP ) ) * 260.; vec2 id = floor( g ); float h = h21( id ); vec3 dir = normalize( vec3( h - .5, .7, h21( id + 7.7 ) - .5 ) ); vec3 V = normalize( cameraPosition - vWP ); float s = pow( saturate( dot( reflect( - V, dir ), normalize( vec3( .35, .65, .4 ) ) ) ), 60. ) * step( .93, h21( id + 3.1 ) ) * smoothstep( 1.1, .25, px ); reflectedLight.directSpecular += vec3( 2.4, 2.5, 2.7 ) * s * gBSky * SPK; }`;
const NS = LAYERS.map(n => f({ roughcast: 1.5, stucco_drag: 1.4, stone_clad: 1.4, brick: 1.3, rooftile: 1.3, bark: 1.4 }[n] || 1));
const MV = { vpars: 'attribute vec4 _mat, _tint; flat varying vec4 vMt; varying vec3 vTn; varying vec2 vUvw;\n', vmain: 'vMt = _mat; vTn = pow( _tint.rgb, vec3( 2.2 ) ); vUvw = uv;\n', pars: 'flat varying vec4 vMt; varying vec3 vTn; varying vec2 vUvw; vec3 gOrm = vec3( 1. );\n' };
let propId = 0;
export class Materials {
  constructor(arr, opt = {}) { this.opt = opt; this.cache = new Map(); U.tA.value = arr.a; U.tN.value = arr.n; U.tO.value = arr.o; }
  has(n) { return !!SPECIAL[n]; }
  get(n, ctx = {}) { const k = n + (ctx.indoor ? '#i' : '') + (ctx.local ? '#l' : '') + (ctx.uni ? '#' + (ctx.uni.id ??= ++propId) : ''); let m = this.cache.get(k); if (!m) { m = (SPECIAL[n] || SPECIAL.DEFAULT)(this, ctx); m.name = n; this.cache.set(k, m); } return m; }
}
export const SPECIAL = {
  DEFAULT: () => bake(std({ color: 0x888888, roughness: .7 }), {}),
  WORLD: (M, ctx) => bake(std({ color: 0xffffff, roughness: 1, metalness: 1 }), {
    ...MV, local: ctx.local, uniforms: ctx.uni, snow: ctx.indoor || ctx.local ? 0 : '1. - step( .5, vMt.w ) + step( 100., vMt.w )',
    pars: MV.pars + (ctx.uni ? 'uniform vec2 uAmb; uniform float uHot;' : '') + `const float NSC[ ${NS.length} ] = float[]( ${NS.join(', ')} );`,
    col: `bool tx = vMt.x < 200.; float ly = min( vMt.x, ${f(LAYERS.length - 1)} ); { vec3 a = aA( vUvw, ly ); vec3 o = aO( vUvw, ly ); if ( tx ) { gOrm = o; gCav = o.r; diffuseColor.rgb = a * vTn * ( .86 + .28 * fb2( vWP.xz * .37 + vWP.y * .31 ) ); } else diffuseColor.rgb = vTn; }${ctx.uni ? ' gBLamp = uAmb.y * gBSky; gBSky *= uAmb.x;' : ' if ( vMt.w > .5 && vMt.w < 100. ) gBLamp *= uLampIn;'}`,
    rough: 'roughnessFactor = clamp( tx ? gOrm.g * vMt.y / 255. : vMt.y / 255., .04, 1. );', metal: 'metalnessFactor = tx ? gOrm.b * vMt.z / 255. : vMt.z / 255.;',
    normal: M.opt.low ? '' : `{ vec3 mn = aN( vUvw, ly ); if ( tx ) { mn.xy *= NSC[ int( ly + .5 ) ]; normal = normalize( tbnOf( - vViewPosition, normal, vUvw ) * mn ); } }`,
    emi: 'if ( vMt.w > 127.5 ) totalEmissiveRadiance = vTn * ( vMt.w - 128. ) / 16. * ' + (ctx.uni ? '1.; totalEmissiveRadiance += vec3( 1., .72, .25 ) * uHot;' : 'uWinLit;') }),
  SIGN: (M) => { const m = bake(std({ color: 0xffffff, map: M.signs, roughness: .5, metalness: .1 }), { snow: 0, light: 'reflectedLight.indirectDiffuse += diffuseColor.rgb * ( .10 + .5 * uWinLit * ( 1. - uSkyIn ) );' }); return m; },
  COLONY: (M, ctx) => bake(std({ color: 0xffffff, roughness: .3 }), { local: 1, uniforms: ctx.uni, vpars: 'varying vec2 vUvw; uniform float uTime;', vmain: 'vUvw = uv; transformed += normal * ( .5 + .5 * sin( uTime * 1.9 + position.x * 23. + position.y * 17. ) ) * .010 * smoothstep( 0., .03, position.z );\n', pars: 'varying vec2 vUvw; uniform vec2 uAmb; uniform float uHot;', col: `vec3 ca = aA( vUvw * 1.9, ${l('amber')} ); diffuseColor.rgb = ca; gBLamp = uAmb.y * gBSky; gBSky *= uAmb.x;`, rough: 'roughnessFactor = .18 + .3 * ca.r;', normal: `normal = normalize( tbnOf( - vViewPosition, normal, vUvw * 1.9 ) * ( aN( vUvw * 1.9, ${l('amber')} ) * vec3( 1.3, 1.3, 1. ) ) );`, emi: 'totalEmissiveRadiance = ca * ca * ( .30 + .22 * sin( uTime * 1.9 + vWP.x * 23. + vWP.y * 17. ) + uHot );' }),
  SNOW: (M) => bake(std({ color: 0xffffff, roughness: .74 }), { col: ' { float n = fb2( vWP.xz * .8 ); diffuseColor.rgb = uSnowCol * ( .95 + .08 * n ); diffuseColor.rgb = mix( diffuseColor.rgb, diffuseColor.rgb * vec3( .80, .88, 1. ), saturate( 1. - gBSky ) * .5 ); }',
    normal: `{ vec3 wN = normalize( vWN ); vec3 b = abs( wN ); vec2 uvs = b.y > .6 ? vWP.xz : ( b.x > b.z ? vWP.zy : vWP.xy ); vec3 tn = aN( uvs * .7, ${l('snow')} ); vec3 t2 = aN( uvs * 3.1, ${l('snow')} ); vec2 q = tn.xy * .55 + t2.xy * .35; vec3 d = b.y > .6 ? vec3( q.x, 0., q.y ) : ( b.x > b.z ? vec3( 0., q.y, q.x ) : vec3( q.x, q.y, 0. ) ); normal = normalize( ( viewMatrix * vec4( normalize( wN + d ), 0. ) ).xyz ); }`, light: (M.opt.low ? '' : SPARK.replace('SPK', '1.')) + ' reflectedLight.indirectDiffuse += vec3( .012, .02, .035 ) * gBSky;' }),
  GROUND: (M) => bake(std({ color: 0xffffff, roughness: .8 }), {
    vpars: 'varying vec3 vMask;', vmain: 'vMask = vec3( uv, color.b );\n',
    pars: 'uniform sampler2D uTrack; uniform vec4 uTrackBox; varying vec3 vMask; float gPk, gSl, gIc, gTr, gRd = 0., gPv = 0.; vec2 gTg;',
    col: `{ vec2 uv = vWP.xz; float n = fb2( uv * 1.7 ), n2 = fb2( uv * 6.3 + 11. ); gTr = 0.; gTg = vec2( 0. );
 vec2 tu = ( uv - uTrackBox.xy ) / uTrackBox.z + .5; if ( uTrackBox.w > 0. && all( greaterThan( tu, vec2( .002 ) ) ) && all( lessThan( tu, vec2( .998 ) ) ) ) { vec4 tk = textureLod( uTrack, tu, 0. ); float e = 1. / 1024.; gTr = tk.r; gTg = vec2( textureLod( uTrack, tu + vec2( e, 0. ), 0. ).r - textureLod( uTrack, tu - vec2( e, 0. ), 0. ).r, textureLod( uTrack, tu + vec2( 0., e ), 0. ).r - textureLod( uTrack, tu - vec2( 0., e ), 0. ).r ); }
 gPk = smoothstep( .35, .65, vMask.x + ( n - .5 ) * .7 + gTr * .55 ); gSl = smoothstep( .38, .62, vMask.y + ( n2 - .5 ) * .55 + ( n - .5 ) * .4 + gTr * vMask.x * .25 ); gIc = smoothstep( .45, .7, vMask.z + ( n - .5 ) * .6 );
 vec3 fresh = uSnowCol * ( .95 + .09 * n ), pk = aA( uv * .45, ${l('snow_packed')} ) * mix( vec3( 1. ), aA( uv * .11, ${l('snow_packed')} ) * 1.25, .5 ), sl = aA( uv * .42, ${l('slush')} ), as = aA( uv * .33, ${l('asphalt')} ) * vec3( .62, .64, .68 );
 float bare = smoothstep( .62, .95, vMask.y + ( n2 - .5 ) * .5 ); vec3 c = mix( fresh, pk, gPk ); c = mix( c, mix( sl, as, bare ), gSl ); c = mix( c, vec3( .42, .50, .56 ) * ( .8 + .4 * n ), gIc * .75 ); c *= 1. - gTr * .16 * ( 1. - gSl ); diffuseColor.rgb = c;
 if ( uSnow < .5 ) { float zc = 1.8 + ( uv.x > 28. ? .02 * ( uv.x - 28. ) * ( uv.x - 28. ) : 0. ), d = abs( uv.y - zc ) + ( n2 - .5 ) * .05; gRd = smoothstep( 3.10, 3.02, d ); gPv = smoothstep( 5.03, 4.95, d ) * ( 1. - gRd ); gPv = max( gPv, ( 1. - gRd ) * smoothstep( .38, .55, vMask.x + ( n2 - .5 ) * .22 ) ); gTr = 0.; gTg = vec2( 0. );
  vec3 a0 = aA( uv * .33, ${l('asphalt')} ), ro = mix( a0, vec3( .115, .116, .118 ), .5 ) * vec3( 1.18, 1.16, 1.12 ) * ( .80 + .40 * n ) * ( .90 + .20 * h21( floor( uv * 140. ) ) ); float pt = step( .62, vn2( floor( uv * vec2( .23, .6 ) ) + 5. ) ) * step( .12, fract( uv.x * .23 ) ) * step( .16, fract( uv.y * .6 ) ); ro *= 1. - pt * .17; float ck = smoothstep( .008, .001, abs( fb2( uv * .62 + 3. ) - .5 ) ) * smoothstep( .56, .62, vn2( uv * .19 + 9. ) ); ro *= 1. - ck * .5; ro = mix( ro, aA( uv * .5, ${l('mud')} ) * vec3( 1.5, 1.35, 1.1 ), smoothstep( 2.35, 3.05, d ) * ( .30 + .5 * n2 ) );
  vec2 pu = uv * .72; vec3 pv = aA( pu, ${l('pavers')} ) * ( .84 + .34 * n ); float ws = smoothstep( .60, .82, n2 * .6 + ( 1. - aO( pu, ${l('pavers')} ).r ) * .9 ); pv = mix( pv, vec3( .075, .115, .028 ), ws * .8 );
  float g3 = fb2( uv * 23. ), dry = smoothstep( .46, .78, fb2( uv * .31 + 4. ) + ( n2 - .5 ) * .5 ); vec3 gr = mix( vec3( .050, .098, .018 ), vec3( .125, .185, .040 ), g3 ); gr = mix( gr, mix( vec3( .20, .19, .065 ), vec3( .30, .26, .11 ), g3 ), dry * .55 ); gr *= .78 + .44 * vn2( uv * 61. ); float earth = smoothstep( .66, .80, fb2( uv * .83 + 17. ) + ( g3 - .5 ) * .35 ); gr = mix( gr, aA( uv * .5, ${l('mud')} ) * vec3( 1.25, 1.1, .85 ), earth * .75 );
  diffuseColor.rgb = mix( mix( gr, pv, gPv ), ro, gRd ); gPk = gSl = gIc = 0.; } }`,
    rough: 'roughnessFactor = mix( mix( .82, .62, gPk ), .30 + .25 * fb2( vWP.xz * 4. ), gSl ); roughnessFactor = mix( roughnessFactor, .10, gIc * .85 ); if ( uSnow < .5 ) roughnessFactor = mix( .96, .84, max( gRd, gPv ) );',
    normal: `{ vec2 uv = vWP.xz; vec3 a = aN( uv * .7, ${l('snow')} ), a2 = aN( uv * 2.9, ${l('snow')} ), b = aN( uv * .45, ${l('snow_packed')} ), c = aN( uv * .42, ${l('slush')} ); vec2 d = mix( mix( a.xy * .6 + a2.xy * .35, b.xy * 1.1, gPk ), c.xy * 1.2, gSl ); d *= 1. - gIc * .85; d -= gTg * 2.6 * ( 1. - gSl * .6 ); if ( uSnow < .5 ) d = mix( mix( a2.xy * 1.1 + aN( uv * 6.3, ${l('snow')} ).xy * .9, aN( uv * .72, ${l('pavers')} ).xy * 1.1, gPv ), aN( uv * .33, ${l('asphalt')} ).xy * .55, gRd ); normal = normalize( ( viewMatrix * vec4( normalize( normalize( vWN ) + vec3( d.x, 0., d.y ) ), 0. ) ).xyz ); }`,
    light: M.opt.low ? '' : SPARK.replace('SPK', '( 1. - gPk * .7 ) * ( 1. - gSl ) * ( 1. - gIc ) * uSnow') }),
  GLASSW: () => { const m = bake(std({ color: 0x1d2426, roughness: .05, metalness: 0, transparent: true, opacity: .32, depthWrite: false }), {}); m.envMapIntensity = 1.6; return m; },
  GLASSD: () => { const m = bake(std({ color: 0x0a0c0d, roughness: .08 }), { col: 'diffuseColor.rgb *= .6 + .8 * fb2( vWP.xy * 2. );' }); m.envMapIntensity = 1.4; return m; },
  FAKEWIN: () => { const m = bake(std({ color: 0xffffff, roughness: .5 }), { col: ' { float id = h21( floor( vWP.xz * .8 ) + floor( vWP.y * .4 ) ); vec2 q = vec2( vWP.x + vWP.z, vWP.y ); float fold = .5 + .5 * sin( q.x * 26. + sin( q.y * 2. ) ); float lace = step( .35, id ) * smoothstep( .1, .9, fold ); diffuseColor.rgb = mix( vec3( .012, .014, .018 ), vec3( .20, .21, .22 ), lace * .8 ); }' }); m.envMapIntensity = .6; return m; },
  FAKELIT: () => bake(std({ color: 0x000000, roughness: .6 }), { emi: ' { float id = h21( floor( vWP.xz * .7 ) + floor( vWP.y * .4 ) ); vec2 q = vec2( vWP.x + vWP.z, vWP.y ); float fold = .72 + .28 * sin( q.x * 24. + sin( q.y * 2. ) ) ; float g = .55 + .45 * fb2( q * 1.3 + id * 9. ); totalEmissiveRadiance = mix( vec3( 1., .56, .22 ), vec3( 1., .78, .50 ), id ) * fold * g * 1.15 * uWinLit; }' }),
  CURTAIN_LACE: () => bake(std({ color: 0xe9e6dc, roughness: .9, side: THREE.DoubleSide, transparent: true, opacity: .86 }), { vpars: 'varying vec2 vUvw;', vmain: 'vUvw = uv;', pars: 'varying vec2 vUvw;', col: 'vec2 lq = vUvw * vec2( 16., 16. ); vec2 lf = fract( lq + vec2( .5 * mod( floor( lq.y ), 2. ), 0. ) ) - .5; float lr = length( lf ), lt = atan( lf.y, lf.x ); float fl = smoothstep( .03, .0, abs( lr - .30 * ( 1. + .28 * cos( 5. * lt ) ) ) - .05 ) + smoothstep( .11, .08, lr ); float px = length( fwidth( lq ) ); float lc = mix( saturate( fl ), .45, smoothstep( .25, .9, px ) ); diffuseColor.a *= .62 + .38 * lc;', light: 'reflectedLight.indirectDiffuse += diffuseColor.rgb * .10 * gBSky;' }),
  CURTAIN_GREEN: () => bake(std({ color: 0xa8c9a0, roughness: .9, side: THREE.DoubleSide, transparent: true, opacity: .80 }), { light: 'reflectedLight.indirectDiffuse += diffuseColor.rgb * .16 * gBSky;' }),
  CABLE: () => bake(std({ color: 0x141414, roughness: .7 }), {}),
  ICICLE: () => { const m = bake(new THREE.MeshPhysicalMaterial({ color: 0xcfe2ee, roughness: .08, transparent: true, opacity: .55, clearcoat: 1 }), {}); m.envMapIntensity = 1.5; return m; },
  TVSCREEN: () => bake(std({ color: 0x050607, roughness: .08 }), { vpars: 'varying vec2 vUvw;', vmain: 'vUvw = uv;', pars: 'varying vec2 vUvw; uniform float uTv;', uniforms: { uTv: { value: 1 } }, emi: `{ vec2 q = vUvw; float t = uTime; vec3 bg = mix( vec3( .10, .02, .20 ), vec3( .55, .08, .12 ), q.y + .2 * sin( t * .7 ) ); float b = 0.; for ( int i = 0; i < 5; i ++ ) { float fi = float( i ); vec2 c = vec2( .12 + fi * .19, .30 + .05 * abs( sin( t * 5. + fi * 1.3 ) ) ); float body = smoothstep( .075, .055, length( ( q - c ) * vec2( 1., .42 ) ) ), hd = smoothstep( .05, .035, length( q - c - vec2( 0., .24 ) ) ); bg = mix( bg, vec3( .75, .7 - .1 * fi, .25 + .15 * fi ), body ); bg = mix( bg, vec3( .8, .55, .4 ), hd ); } bg += step( .985, h21( floor( q * vec2( 60., 45. ) ) + floor( t * 6. ) ) ) * vec3( 1., .9, .5 ); bg *= .82 + .18 * sin( q.y * 520. ); float vg = smoothstep( .0, .08, q.x ) * smoothstep( 1., .92, q.x ) * smoothstep( 0., .08, q.y ) * smoothstep( 1., .92, q.y ); totalEmissiveRadiance = bg * vg * 1.5 * uTv; }` }),
  FAR: () => new THREE.ShaderMaterial({ uniforms: U, vertexShader: 'varying vec3 vWP, vWN; void main(){ vec4 p = modelMatrix * vec4( position, 1. ); vWP = p.xyz; vWN = normalize( mat3( modelMatrix ) * normal ); gl_Position = projectionMatrix * viewMatrix * p; }',
    fragmentShader: `varying vec3 vWP, vWN; uniform vec3 uHaze, uSunD, uSunC, uSkyC, uSnowCol; uniform float uSnow; ${NOISE} void main(){ vec3 n = normalize( vWN ); float a = atan( vWP.x, vWP.z ) * 40.; float f = fb2( vec2( a, vWP.y * .045 ) ), f2 = fb2( vec2( a * 5., vWP.y * .22 ) ); float wood = smoothstep( .75, .35, vWP.y / 260. + ( f - .5 ) * 1.1 ); vec3 c = mix( uSnowCol, mix( vec3( .035, .05, .055 ), vec3( .16, .19, .21 ), f2 ), wood * .92 ); if ( uSnow < .5 ) c = mix( mix( vec3( .13, .17, .05 ), vec3( .24, .23, .13 ), f2 ), mix( vec3( .022, .050, .018 ), vec3( .060, .105, .030 ), f2 ), wood ); vec3 col = c * ( uSkyC + uSunC * saturate( dot( n, uSunD ) ) * .8 ); float hz = mix( .82, .46, smoothstep( 0., 190., vWP.y ) ); if ( uSnow < .5 ) hz *= .72; gl_FragColor = vec4( mix( col, uHaze, hz ), 1. );
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`.replaceAll('saturate(', 'clamp01(').replace('void main(){ vec3 n', 'float clamp01( float x ){ return clamp( x, 0., 1. ); } void main(){ vec3 n') }),
  // needles / leaves: cards cut in the shader, with frost on the upper side
  LEAF: () => bake(std({ color: 0x2c4a24, roughness: .75, side: THREE.DoubleSide }), { ...MV, snow: '.8', col: 'diffuseColor.rgb = vTn * ( .7 + .6 * h21( floor( vUvw * 3. ) ) );', light: 'reflectedLight.indirectDiffuse += diffuseColor.rgb * .05 * gBSky; if ( uSnow < .5 ) reflectedLight.indirectDiffuse += diffuseColor.rgb * vec3( 1.1, 1.25, .55 ) * uSunC * .16 * gBSky;' })
};
// ---------------------------------------------------------------- vehicles
const DIRT = (amt, ext = '1.') => `{ float n = fb2( vWP.xy * 3.3 + vWP.z * 2.1 ), n2 = fb2( vec2( vWP.z * 9. + vWP.x * 7., vWP.y * 2.2 ) ); float low = smoothstep( .92, .10, vWP.y + ( n - .5 ) * .35 ); gDirt = saturate( low * ( .35 + .65 * n2 ) * uDirt * ${amt} ); vec3 dc = mix( vec3( .15, .14, .125 ), vec3( .33, .325, .32 ), n * .7 ); diffuseColor.rgb = mix( diffuseColor.rgb, dc, gDirt );
 float sn = smoothstep( .55, .86, normalize( vWN ).y + ( fb2( vWP.xz * 4. ) - .5 ) * .5 ) * uRoof * ${ext}; gSnow = max( gSnow, sn * smoothstep( .3, .6, gBSky ) ); diffuseColor.rgb = mix( diffuseColor.rgb, uSnowCol, gSnow ); }`;
export const LAMPS = { head: 0, tail: 1, ind: 2, rev: 3, blue: 4, beacon: 5, radio: 6, warm: 7 };
export function setupVehicle(root, M, o = {}) {
  // returns { uPaint, uDirt, uRoof, uLampI (Float32Array 8), uAmb (sky, lamp) } shared by all meshes of this vehicle
  const uni = { uDirt: { value: o.dirt ?? .6 }, uRoof: { value: o.snow ?? 0 }, uPaint: { value: new THREE.Color(o.color || '#fff') }, uOwn: { value: o.color ? 0 : 1 }, uLampI: { value: new Float32Array(8) }, uAmb: { value: new THREE.Vector2(1, 0) } }, mats = {};
  const pars = 'uniform float uDirt, uRoof, uOwn; uniform vec3 uPaint; uniform float uLampI[ 8 ]; uniform vec2 uAmb; float gDirt = 0.;', AMB = 'gBLamp = uAmb.y * gBSky; gBSky *= uAmb.x;';
  root.traverse(q => {
    if (!q.isMesh) return; const s = q.material, n = s.name; if (mats[n]) { q.material = mats[n]; return; } let m;
    if (n === 'VEH') {
      m = bake(M.opt.low ? std({ roughness: 1, metalness: 1 }) : new THREE.MeshPhysicalMaterial({ roughness: 1, metalness: 1, clearcoat: 1, clearcoatRoughness: .06 }), { local: 1, uniforms: uni, ...MV, pars: MV.pars + pars + ' float gKind;',
        col: `if ( vMt.w < 25. ) gBSky = max( gBSky, .34 ); ${AMB} gKind = vMt.x; diffuseColor.rgb = vTn; bool isP = gKind > .5 && gKind < 2.5; if ( abs( gKind - 1. ) < .3 ) diffuseColor.rgb = mix( uPaint, vTn, uOwn );
 if ( gKind > 3.5 && gKind < 4.5 ) diffuseColor.rgb = aA( vUvw / .4, ${l('upholstery')} ) * vTn * 3. * mix( .55, 1.1, smoothstep( .25, .6, fb2( vWP.xz * 5. + vWP.y * 3. ) ) ); else if ( gKind > 4.5 && gKind < 5.5 ) diffuseColor.rgb = aA( vUvw / .6, ${l('wood_varnish')} ); ${DIRT('vMt.w / 255.', 'step( .1, vMt.w / 255. )')}`,
        rough: 'roughnessFactor = vMt.y / 255.; if ( isP ) roughnessFactor = .42; roughnessFactor = clamp( mix( roughnessFactor, .85, gDirt ), .04, 1. );', metal: 'metalnessFactor = isP ? .3 : vMt.z / 255.; metalnessFactor *= 1. - gDirt;',
        normal: M.opt.low ? '' : `if ( gKind > 2.5 && gKind < 5.5 ) { vec3 mn = aN( vUvw / ( gKind < 3.5 ? .4 : .5 ), gKind < 3.5 ? ${l('fabric')} : gKind < 4.5 ? ${l('upholstery')} : ${l('wood_varnish')} ); normal = normalize( tbnOf( - vViewPosition, normal, vUvw ) * mn ); } else if ( isP ) { vec2 fp = floor( ( vWP.xz + vWP.y ) * 900. ); normal = normalize( normal + ( vec3( h21( fp ), h21( fp + 3. ), .5 ) - .5 ) * .05 ); }`,
        phys: M.opt.low ? '' : 'material.clearcoat = isP ? 1. - max( gDirt, gSnow ) : gKind > 9.5 ? .8 : 0.;',
        emi: 'if ( gKind > 9.5 ) { int li = int( gKind - 9.5 ); totalEmissiveRadiance = ( li == 0 ? vec3( 1., .93, .78 ) : vTn ) * uLampI[ li ] * ( 1. - gDirt * .6 ); }' }); m.envMapIntensity = 1.1;
    } else if (n === 'VGLASS') { m = bake(std({ color: 0xffffff, roughness: .04, metalness: 0, transparent: true, opacity: 1, depthWrite: false }), { local: 1, uniforms: uni, ...MV, pars: MV.pars + pars, col: AMB + ' float gk = vMt.x; diffuseColor = gk < .5 ? vec4( .014, .021, .023, .26 ) : gk < 1.5 ? vec4( .002, .002, .003, .88 ) : vec4( 1., 1., 1., .18 ); ' + DIRT('.4') + ' diffuseColor.a = max( diffuseColor.a, max( gDirt * .26, gSnow * .12 ) );' }); m.envMapIntensity = 1.05; }
    else if (/^GLASS_REAR|^CRACK/.test(n)) { m = bake(std({ color: n === 'CRACK' ? 0xffffff : 0x20282a, map: s.map, roughness: .05, transparent: true, opacity: n === 'CRACK' ? 1 : .26, depthWrite: false }), { local: 1, uniforms: uni, pars, col: AMB }); m.envMapIntensity = 1.7; }
    else { if (s.map) s.map.anisotropy = 8; m = bake(std({ color: s.map ? 0xffffff : s.color, map: s.map, roughness: .45, transparent: s.transparent, depthWrite: !s.transparent, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }), { local: 1, uniforms: uni, pars, col: AMB + (n === 'GAUGE' ? '' : DIRT('.35')), emi: n === 'GAUGE' ? 'totalEmissiveRadiance = diffuseColor.rgb * vec3( 1., .75, .5 ) * uLampI[ 7 ];' : '' }); }
    m.name = n; mats[n] = m; q.material = m;
  });
  uni.uLampI.value[7] = .15; return { mats, ...uni };
}
// free props: own ambient (sky, lamp) and highlight; returns the uniforms
export function applyProp(root, M) { const uni = { uAmb: { value: new THREE.Vector2(1, 0) }, uHot: { value: 0 } }; Object.defineProperty(uni, 'id', { value: ++propId, enumerable: false }); applyWorld(root, M, { local: 1, uni }); return uni; }
export function applyWorld(root, M, ctx = {}) {
  root.traverse(q => { if (!q.isMesh) return; const n = q.material.name; q.material = M.get(n, { ...ctx, indoor: ctx.indoor || /^in_/.test(q.parent?.name || '') || /^in_/.test(q.name) });
    const t = q.material.transparent; q.castShadow = !t && !/^(GROUND|FAKE|CABLE)/.test(n); q.receiveShadow = true; if (t) q.renderOrder = 3; });
  return root;
}
