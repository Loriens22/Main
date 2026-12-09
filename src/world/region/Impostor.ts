import * as THREE from 'three';
import { patchWorldMaterial, W, DEPOSIT_NOISE_GLSL } from '../../render/patch';

/*
 * Impostors: a plant far off drawn as a single picture of itself (two triangles) instead of its thousands.
 *
 * When a world's plants are set up, each tree's full model is photographed from 64 directions over the upper
 * hemisphere (a hemi-octahedral grid: the directions are spread evenly by folding the hemisphere onto a square, 8 x 8
 * frames) into two atlases: its colour (with the baked occlusion, dirt and deposits of its materials) and its surface
 * normals (with how much sunlight its leaves let through). Far off, each tree is a card turned toward the camera that
 * shows the frame taken from the nearest direction, and is lit like any other surface from the stored normals: by
 * the two stars as they move, the sky, the fog, sunlight through the leaves. Nothing has to be downloaded: the
 * pictures are taken on the player's own GPU in a few milliseconds, from the same models and textures.
 *
 * The frames sit on a vertex-centred grid (its edge frames look exactly along the horizon, the common view from the
 * ground); the colour is stored premultiplied by coverage so that its smaller mip levels keep the right colour at
 * the edges, and the alpha test is widened with the mip level so that small far trees keep their coverage.
 */

let GL: THREE.WebGLRenderer | null = null;
/** the renderer that takes the pictures (set once at start) */
export function setImpostorRenderer(r: THREE.WebGLRenderer) { GL = r; }

export interface BakePart { geo: THREE.BufferGeometry; mat: THREE.Material }

/** frames per side of the atlas */
export const IMP_FRAMES = 8;

/** a frame's direction (unit, y >= 0) from its grid position */
export function frameDir(i: number, j: number, n = IMP_FRAMES, out = new THREE.Vector3()) {
  const u = (i / (n - 1)) * 2 - 1, v = (j / (n - 1)) * 2 - 1;
  const x = (u + v) * 0.5, z = (u - v) * 0.5;
  return out.set(x, Math.max(0, 1 - Math.abs(x) - Math.abs(z)), z).normalize();
}

/** the grid position of the frame nearest to a direction (y below 0 is taken as the horizon) */
export function frameOf(d: THREE.Vector3, n = IMP_FRAMES): [number, number] {
  const y = Math.max(0, d.y), s = Math.abs(d.x) + y + Math.abs(d.z) || 1;
  const ax = d.x / s, az = d.z / s;
  const u = ax + az, v = ax - az, k = n - 1;
  const f = (t: number) => Math.min(k, Math.max(0, Math.floor((t * 0.5 + 0.5) * k + 0.5)));
  return [f(u), f(v)];
}

/** the camera basis of a frame: x right, y up, z toward the camera */
export function frameBasis(d: THREE.Vector3, x: THREE.Vector3, y: THREE.Vector3) {
  const ref = Math.abs(d.y) > 0.999 ? _ref.set(0, 0, -1) : _ref.set(0, 1, 0);
  x.crossVectors(ref, d).normalize();
  y.crossVectors(d, x);
}
const _ref = new THREE.Vector3();

const CAP_VERT = /* glsl */ `
attribute vec4 color;
uniform mat3 uUvT;
varying vec2 vUv;
varying vec3 vN;
varying vec3 vP;
varying vec4 vC;
void main() {
  vUv = ( uUvT * vec3( uv, 1.0 ) ).xy;
  vN = normal;
  vP = position;
  vC = color;
  vec4 p = vec4( position, 1.0 );
  #ifdef USE_INSTANCING
    p = instanceMatrix * p;
  #endif
  gl_Position = projectionMatrix * modelViewMatrix * p;
}
`;

const OCT_GLSL = /* glsl */ `
vec2 impOctEnc( vec3 n ) {
  n /= abs( n.x ) + abs( n.y ) + abs( n.z );
  vec2 e = n.xy;
  if ( n.z < 0.0 ) e = ( 1.0 - abs( e.yx ) ) * vec2( e.x >= 0.0 ? 1.0 : -1.0, e.y >= 0.0 ? 1.0 : -1.0 );
  return e;
}
vec3 impOctDec( vec2 e ) {
  vec3 n = vec3( e, 1.0 - abs( e.x ) - abs( e.y ) );
  float t = max( -n.z, 0.0 );
  n.x += n.x >= 0.0 ? -t : t;
  n.y += n.y >= 0.0 ? -t : t;
  return normalize( n );
}
`;

// the material's look without light: colour x texture, the baked cavity dirt, edge wear and occlusion of the world
// shading (render/patch.ts), the coat on upward faces; written premultiplied by coverage (mode 0: colour, stored as
// its square root for precision in the dark; mode 1: the normal, octahedron-encoded, and the leaf translucency)
const CAP_FRAG = /* glsl */ `
uniform float uMode;
uniform vec3 uColor;
uniform float uOpacity;
uniform float uAlphaTest;
uniform vec4 uWearP;
uniform vec3 uEdge;
uniform vec4 uDeposit;
uniform float uTransl;
#ifdef HAS_MAP
uniform sampler2D uMap;
#endif
#ifdef HAS_AO
uniform sampler2D uAo;
uniform float uAoK;
#endif
varying vec2 vUv;
varying vec3 vN;
varying vec3 vP;
varying vec4 vC;
${DEPOSIT_NOISE_GLSL}
${OCT_GLSL}
void main() {
  vec4 base = vec4( uColor, 1.0 );
  #ifdef HAS_MAP
    base *= texture2D( uMap, vUv );
  #endif
  if ( base.a < uAlphaTest ) discard;
  vec3 n = normalize( vN ) * ( gl_FrontFacing ? 1.0 : -1.0 );
  float occ = 1.0;
  #ifdef HAS_AO
    occ *= mix( 1.0, texture2D( uAo, vUv ).r, uAoK );
  #endif
  #ifdef USE_VAO
  {
    float cvx = vC.g * 2.0 - 1.0;
    float cav = clamp( -cvx * 1.6, 0.0, 1.0 ) * 0.55 + ( 1.0 - vC.r ) * 0.75;
    float dirtAmt = clamp( cav * uWearP.y, 0.0, 0.85 );
    base.rgb = mix( base.rgb, base.rgb * vec3( 0.42, 0.38, 0.33 ), dirtAmt );
    base.rgb = mix( base.rgb, uEdge, smoothstep( 0.1, 0.45, cvx ) * uWearP.x );
    occ *= vC.r * mix( 0.5, 1.0, vC.b );
  }
  #endif
  #ifdef USE_DEPOSIT
  {
    float nz = depN( vP * 0.7 ) * 0.55 + depN( vP * 3.1 ) * 0.3 + depN( vP * 11.0 ) * 0.15;
    float lo = mix( 0.95, 0.1, uDeposit.w ) - ( nz - 0.5 ) * 0.8;
    base.rgb = mix( base.rgb, uDeposit.rgb * ( 0.8 + nz * 0.4 ), smoothstep( lo, lo + 0.2, n.y ) );
  }
  #endif
  vec3 alb = base.rgb * mix( 1.0, occ, 0.6 );
  float a = uOpacity;
  if ( uMode < 0.5 ) gl_FragColor = vec4( sqrt( max( alb, vec3( 0.0 ) ) ) * a, a );
  else gl_FragColor = vec4( impOctEnc( n ) * 0.5 + 0.5, uTransl, 1.0 ) * a;
}
`;

/** the capture stand-in of a world material (its unlit look, or its normals) */
function captureMaterial(src: THREE.Material, mode: { value: number }): THREE.ShaderMaterial {
  const s = src as THREE.MeshPhysicalMaterial;
  const surf = (s.userData.surf ?? {}) as { deposit?: { color: THREE.ColorRepresentation; amount: number }; translucency?: number; edgeColor?: THREE.ColorRepresentation };
  const defines: Record<string, string> = {};
  const map = s.map ?? null, ao = s.aoMap ?? null;
  if (map) defines.HAS_MAP = '';
  if (ao) defines.HAS_AO = '';
  if ((s as unknown as { defines?: Record<string, string> }).defines?.USE_VAO !== undefined) defines.USE_VAO = '';
  if (surf.deposit) defines.USE_DEPOSIT = '';
  // see-through materials (ice, glass leaves, drips) keep their see-through share; ice is drawn as it looks
  // further off than its refraction reaches
  const ice = s.userData.refract !== undefined || (s.transmission ?? 0) > 0;
  const opacity = ice ? (s.userData.liteOpacity ?? 0.55) : s.transparent ? s.opacity : 1;
  const uvT = new THREE.Matrix3();
  const t = map ?? ao;
  if (t) { t.updateMatrix(); uvT.copy(t.matrix); }
  const wear = (s.userData.wearP as THREE.Vector4 | undefined) ?? new THREE.Vector4(0, 0.6, 1, 0);
  const dep = surf.deposit ? new THREE.Color(surf.deposit.color) : new THREE.Color();
  const m = new THREE.ShaderMaterial({
    vertexShader: CAP_VERT, fragmentShader: CAP_FRAG, defines,
    uniforms: {
      uMode: mode, uColor: { value: (s.color ?? new THREE.Color(1, 1, 1)).clone() }, uOpacity: { value: opacity },
      uAlphaTest: { value: s.alphaTest || 0 }, uWearP: { value: wear }, uEdge: { value: new THREE.Color(surf.edgeColor ?? 0x9a9a9a) },
      uDeposit: { value: new THREE.Vector4(dep.r, dep.g, dep.b, surf.deposit?.amount ?? 0) }, uTransl: { value: surf.translucency ?? 0 },
      uMap: { value: map }, uAo: { value: ao }, uAoK: { value: s.aoMapIntensity ?? 1 }, uUvT: { value: uvT },
    },
    side: s.side, transparent: opacity < 1, depthWrite: opacity >= 1,
    blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor,
    blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
  });
  return m;
}

function texReady(t: THREE.Texture | null | undefined) {
  if (!t) return true;
  const im = t.image as { width?: number; data?: unknown } | null;
  return !!im && ((im.width ?? 0) > 0 || !!im.data);
}

/** the billboard: turned to the nearest frame's direction in the plant's own frame, the instance placing it */
const VERT_PARS = /* glsl */ `
uniform vec4 uImpS;
uniform float uImpN;
varying vec2 vImpUv;
varying vec3 vImpC0;
varying vec3 vImpC1;
varying vec3 vImpC2;
`;
const VERT_MAIN = /* glsl */ `
vec3 transformed;
{
  mat4 im = mat4( 1.0 );
  #ifdef USE_INSTANCING
    im = instanceMatrix;
  #endif
  // the camera seen from the plant (in its own frame: turned, tilted and stretched with it)
  vec3 camL = ( inverse( modelMatrix * im ) * vec4( cameraPosition, 1.0 ) ).xyz;
  vec3 d = camL - uImpS.xyz;
  d.y = max( d.y, 0.0 );
  d = dot( d, d ) > 1e-8 ? normalize( d ) : vec3( 0.0, 0.0, 1.0 );
  vec3 a = d / ( abs( d.x ) + abs( d.y ) + abs( d.z ) );
  float k = uImpN - 1.0;
  vec2 f = clamp( floor( ( vec2( a.x + a.z, a.x - a.z ) * 0.5 + 0.5 ) * k + 0.5 ), 0.0, k );
  vec2 oc = f / k * 2.0 - 1.0;
  vec3 df = vec3( ( oc.x + oc.y ) * 0.5, 0.0, ( oc.x - oc.y ) * 0.5 );
  df.y = max( 0.0, 1.0 - abs( df.x ) - abs( df.z ) );
  df = normalize( df );
  vec3 rf = abs( df.y ) > 0.999 ? vec3( 0.0, 0.0, -1.0 ) : vec3( 0.0, 1.0, 0.0 );
  vec3 xa = normalize( cross( rf, df ) );
  vec3 ya = cross( df, xa );
  transformed = uImpS.xyz + ( xa * position.x + ya * position.y ) * uImpS.w;
  vImpUv = ( f + position.xy * 0.5 + 0.5 ) / uImpN;
  // the stored normals are in the plant's own frame: into view space (inverse transpose of the instance's scale)
  vec3 c0 = im[ 0 ].xyz, c1 = im[ 1 ].xyz, c2 = im[ 2 ].xyz;
  mat3 nm = mat3( modelViewMatrix ) * mat3( c0 / dot( c0, c0 ), c1 / dot( c1, c1 ), c2 / dot( c2, c2 ) );
  vImpC0 = nm[ 0 ];
  vImpC1 = nm[ 1 ];
  vImpC2 = nm[ 2 ];
}
`;
const FRAG_PARS = /* glsl */ `
uniform sampler2D uImpA;
uniform sampler2D uImpNm;
uniform vec3 uImpSun;
varying vec2 vImpUv;
varying vec3 vImpC0;
varying vec3 vImpC1;
varying vec3 vImpC2;
${OCT_GLSL}
`;
const FRAG_MAP = /* glsl */ `
vec4 impA = texture2D( uImpA, vImpUv );
{
  // coverage kept at a distance: the alpha test widens with the mip level (smaller mips average the edge away)
  vec2 ts = vImpUv * vec2( textureSize( uImpA, 0 ) );
  vec2 dx = dFdx( ts ), dy = dFdy( ts );
  float lod = max( 0.0, 0.5 * log2( max( dot( dx, dx ), dot( dy, dy ) ) ) );
  if ( impA.a * ( 1.0 + lod * 0.3 ) < 0.5 ) discard;
}
vec3 impC = impA.rgb / max( impA.a, 1e-3 );
diffuseColor.rgb *= impC * impC;
vec4 impNm = texture2D( uImpNm, vImpUv );
impNm.rgb /= max( impNm.a, 1e-3 );
float impTransl = impNm.b;
`;
const FRAG_NORMAL = /* glsl */ `
normal = normalize( mat3( vImpC0, vImpC1, vImpC2 ) * impOctDec( impNm.rg * 2.0 - 1.0 ) );
nonPerturbedNormal = normal;
`;
const FRAG_TRANSL = /* glsl */ `
{
  // sunlight through the leaves (as the near crowns: render/patch.ts)
  vec3 wnF = inverseTransformDirection( normal, viewMatrix );
  vec3 Vf = normalize( vWPos - cameraPosition );
  float back = max( dot( -wnF, uSunDir ), 0.0 );
  float thru = pow( max( dot( Vf, uSunDir ), 0.0 ), 5.0 );
  reflectedLight.directDiffuse += material.diffuseColor * uImpSun * ( back * 0.5 + thru * 0.85 ) * impTransl;
}
`;

const QUAD = new THREE.PlaneGeometry(2, 2);

/** one plant model's impostor: its atlases (taken once its textures have arrived) and the card material */
export class Impostor {
  /** the model's bounding sphere in its own frame: centre, radius */
  readonly sphere = new THREE.Vector4();
  /** bounding sphere for culling: centre height and radius at scale 1 */
  readonly geo = QUAD;
  material: THREE.MeshStandardMaterial | null = null;
  private targets: THREE.WebGLRenderTarget[] = [];
  private rough = 0.85;

  /**
   * @param parts the model's geometry, merged per material, in its own frame (y up, the base at 0)
   * @param px frame size in pixels (colour; the normals are taken at half that)
   */
  constructor(private parts: BakePart[], private px: number) {
    const box = new THREE.Box3();
    for (const p of parts) { p.geo.computeBoundingBox(); box.union(p.geo.boundingBox!); }
    const c = box.getCenter(new THREE.Vector3());
    let r2 = 0;
    const v = new THREE.Vector3();
    for (const p of parts) {
      const pos = p.geo.attributes.position;
      for (let i = 0; i < pos.count; i++) r2 = Math.max(r2, v.fromBufferAttribute(pos, i).distanceToSquared(c));
    }
    this.sphere.set(c.x, c.y, c.z, Math.sqrt(r2) * 1.02 + 0.01);
    // the card's roughness: the materials' own, weighted by their triangles
    let wr = 0, w = 0;
    for (const p of parts) {
      const n = (p.geo.index ? p.geo.index.count : p.geo.attributes.position.count) / 3;
      wr += ((p.mat as THREE.MeshStandardMaterial).roughness ?? 0.85) * n;
      w += n;
    }
    if (w) this.rough = Math.min(1, Math.max(0.3, wr / w));
  }

  get ready() { return !!this.material; }

  /** whether the pictures can be taken now (the renderer is set and every texture has its image) */
  canBake() {
    if (!GL) return false;
    for (const p of this.parts) {
      const m = p.mat as THREE.MeshStandardMaterial;
      if (!texReady(m.map) || !texReady(m.aoMap)) return false;
    }
    return true;
  }

  /** take the pictures and make the card material; false if not yet possible */
  bake(): boolean {
    if (this.material) return true;
    if (!this.canBake()) return false;
    const gl = GL!;
    const n = IMP_FRAMES, R = this.sphere.w;
    const c = new THREE.Vector3(this.sphere.x, this.sphere.y, this.sphere.z);
    const mode = { value: 0 };
    const scene = new THREE.Scene();
    const mats: THREE.ShaderMaterial[] = [];
    const meshes: THREE.InstancedMesh[] = [];
    // every frame at once: one copy of the model per frame, turned so that an orthographic camera looking down -z
    // sees it from that frame's direction, each in its own square of the atlas
    const d = new THREE.Vector3(), x = new THREE.Vector3(), y = new THREE.Vector3(), rc = new THREE.Vector3();
    const frames: THREE.Matrix4[] = [];
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      frameDir(i, j, n, d);
      frameBasis(d, x, y);
      const cx = (i + 0.5) * 2 * R, cy = (j + 0.5) * 2 * R;
      rc.set(x.dot(c), y.dot(c), d.dot(c));
      frames.push(new THREE.Matrix4().set(
        x.x, x.y, x.z, cx - rc.x,
        y.x, y.y, y.z, cy - rc.y,
        d.x, d.y, d.z, -rc.z,
        0, 0, 0, 1));
    }
    for (const p of this.parts) {
      const cm = captureMaterial(p.mat, mode);
      mats.push(cm);
      const im = new THREE.InstancedMesh(p.geo, cm, n * n);
      frames.forEach((f, k) => im.setMatrixAt(k, f));
      im.frustumCulled = false;
      meshes.push(im);
      scene.add(im);
    }
    const cam = new THREE.OrthographicCamera(0, n * 2 * R, n * 2 * R, 0, 0.01, 4 * R + 2);
    cam.position.set(0, 0, 2 * R + 1);
    cam.updateMatrixWorld();
    const prevRT = gl.getRenderTarget(), prevColor = gl.getClearColor(new THREE.Color()), prevAlpha = gl.getClearAlpha(), prevAuto = gl.autoClear;
    gl.setClearColor(0x000000, 0);
    gl.autoClear = false;
    const sizes = [n * this.px, n * Math.max(16, this.px >> 1)];
    const depths: THREE.DepthTexture[] = [];
    for (let k = 0; k < 2; k++) {
      // the depth is needed only while the pictures are taken: a texture of its own, freed straight after (a depth
      // buffer kept with the target would hold 1-5 MB of GPU memory per plant model for nothing)
      const depth = new THREE.DepthTexture(sizes[k], sizes[k]);
      depths.push(depth);
      const rt = new THREE.WebGLRenderTarget(sizes[k], sizes[k], {
        type: THREE.UnsignedByteType, format: THREE.RGBAFormat, generateMipmaps: true,
        minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter, depthBuffer: true, stencilBuffer: false,
        depthTexture: depth,
      });
      mode.value = k;
      gl.setRenderTarget(rt);
      gl.clear(true, true, false);
      gl.render(scene, cam);
      this.targets.push(rt);
    }
    gl.setRenderTarget(prevRT);
    for (const d of depths) d.dispose();
    gl.setClearColor(prevColor, prevAlpha);
    gl.autoClear = prevAuto;
    for (const m of mats) m.dispose();
    for (const m of meshes) m.dispose();
    this.material = this.cardMaterial();
    return true;
  }

  private cardMaterial() {
    const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: this.rough, metalness: 0 });
    patchWorldMaterial(m, { dust: 0.6, dirt: 0 }, { vao: false });
    const u = {
      uImpA: { value: this.targets[0].texture }, uImpNm: { value: this.targets[1].texture },
      uImpS: { value: this.sphere }, uImpN: { value: IMP_FRAMES }, uImpSun: W.uSunColor,
    };
    const prev = m.onBeforeCompile;
    m.onBeforeCompile = (sh, r) => {
      prev.call(m, sh, r);
      Object.assign(sh.uniforms, u);
      sh.vertexShader = sh.vertexShader
        .replace('#include <common>', '#include <common>\n' + VERT_PARS)
        .replace('#include <begin_vertex>', VERT_MAIN);
      sh.fragmentShader = sh.fragmentShader
        .replace('#include <common>', '#include <common>\n' + FRAG_PARS)
        .replace('#include <map_fragment>', FRAG_MAP)
        .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + FRAG_NORMAL)
        .replace('#include <aomap_fragment>', '#include <aomap_fragment>\n' + FRAG_TRANSL);
    };
    m.customProgramCacheKey = () => 'impostor1';
    m.name = 'impostor';
    return m;
  }

  dispose() {
    for (const t of this.targets) t.dispose();
    this.targets = [];
    this.material?.dispose();
    this.material = null;
  }
}
