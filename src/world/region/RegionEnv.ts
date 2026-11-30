import * as THREE from 'three';
import type { Sky } from '../../render/Sky';
import type { Model } from '../../render/Assets';
import type { PhysicsWorld } from '../../physics/Physics';
import { W } from '../../render/patch';
import { clamp, hash2 } from '../../core/math';
import type { RegionMap } from './Region';
import { RegionFlora, type FloraConfig } from './RegionFlora';

/*
 * The air and liquids of an explorable region (Cindervale, Verdantis, Nivalith): the liquid surfaces of the map
 * (brines, marsh water) as flat sheets with a moving ripple normal map, particles carried by the wind (dust, mist
 * droplets and spores, ice glitter), plumes over vents, gusts that thicken the air and lower the visibility, and the
 * plants and rocks of the region (RegionFlora). Each world sets them through an EnvConfig.
 */

export interface WaterLook { color: [number, number, number]; rough: number; opacity: number; ripple: number; tint?: [number, number, number]; env?: number }
export interface ParticleLook {
  count: number;
  /** cube of air round the camera (m) */
  radius: number;
  /** colours picked per particle, alpha, size (px at 10 m), additive glow */
  colors: [number, number, number][];
  alpha: number;
  size: number;
  additive: boolean;
  /** how fast they ride the wind (m/s per unit wind), their own rise or fall (m/s), swirl (m) */
  drift: number;
  rise: number;
  swirl: number;
  /** stay near the ground (vertical extent, m) */
  height: number;
}
export interface EnvConfig {
  waters: Record<string, WaterLook>;
  particles?: ParticleLook;
  /** plume columns over vents (map coordinates, scale) */
  plumes?: { at: { x: number; z: number; s: number }[]; color: [number, number, number]; height: number; per?: number; alpha?: number };
  /** gusts: seconds between them (range), how long they last, how much thicker the air gets */
  gusts?: { every: [number, number]; last: [number, number]; fog: number };
  /** the wind (m/s at rest, direction radians) */
  wind: { speed: number; dir: number };
  /**
   * auroral curtains (drawn with the sky, after dark): arcs across the sky (azimuth range from the zone's -z, the
   * elevation of the lower hem and the curtain's height, radians), the hem's two colours and the tops', the strength;
   * and the night airglow they light (rgb, strength at full night)
   */
  aurora?: { arcs: { az0: number; az1: number; el: number; h: number; seed: number }[]; hem: [number, number, number]; hem2: [number, number, number]; top: [number, number, number]; k: number; glow?: [number, number, number, number] };
}

const AURORA_VERT = /* glsl */ `
varying vec2 vUv;
void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 ); }`;
const AURORA_FRAG = /* glsl */ `
uniform float uT, uK, uSeed;
uniform vec3 uHem, uHem2, uTop;
varying vec2 vUv;
float h1( float x ) { return fract( sin( x * 127.1 + uSeed ) * 43758.5453 ); }
float n1( float x ) { float i = floor( x ), f = fract( x ); f = f * f * ( 3.0 - 2.0 * f ); return mix( h1( i ), h1( i + 1.0 ), f ); }
void main() {
  // u along the band, v up the curtain: a sharp bright lower hem folding slowly, rays rising and fading upward
  float u = vUv.x, v = vUv.y;
  float fold = n1( u * 7.0 + uT * 0.05 ) * 0.6 + n1( u * 19.0 - uT * 0.11 ) * 0.4;
  float hem = 0.1 + 0.12 * fold;
  float lower = smoothstep( hem - 0.05, hem + 0.015, v );
  float rays = 0.2 + 0.8 * n1( u * 170.0 + uT * 0.4 ) * n1( u * 53.0 - uT * 0.23 );
  float up = exp( -max( v - hem, 0.0 ) * ( 2.2 + 1.6 * ( 1.0 - rays ) ) );
  // a brighter seam where the curtain folds toward the viewer, pulsing slowly
  float seam = 1.0 + 0.8 * smoothstep( 0.62, 0.9, fold ) * ( 0.6 + 0.4 * sin( uT * 0.7 + u * 30.0 ) );
  float ends = smoothstep( 0.0, 0.1, u ) * ( 1.0 - smoothstep( 0.9, 1.0, u ) );
  float a = lower * up * rays * ends * seam;
  vec3 c = mix( mix( uHem, uHem2, fold ), uTop, smoothstep( 0.22, 0.8, v ) );
  gl_FragColor = vec4( c * a * uK, 1.0 );
}`;

const RIPPLE_VERT = /* glsl */ `
attribute vec3 seed;
uniform float uT, uR, uDrift, uRise, uSwirl, uH, uPx, uGust;
uniform vec3 uCam;
uniform vec2 uWind;
varying vec3 vC;
varying float vA;
uniform vec3 uC0, uC1, uC2;
void main() {
  // a cube of air round the camera: each particle carried by the wind, swirling, wrapped so the field follows the viewer
  vec3 p = seed.xyz * vec3( uR, uH, uR );
  p.xz += uWind * uT * uDrift * ( 0.7 + 0.6 * seed.y );
  p.y += uRise * uT * ( 0.6 + 0.8 * seed.z );
  p += vec3( sin( uT * 0.31 + seed.x * 40.0 ), sin( uT * 0.47 + seed.y * 30.0 ) * 0.5, cos( uT * 0.23 + seed.z * 50.0 ) ) * uSwirl;
  vec3 rel = mod( p - uCam + vec3( uR, uH, uR ) * 0.5, vec3( uR, uH, uR ) ) - vec3( uR, uH, uR ) * 0.5;
  vec4 mv = modelViewMatrix * vec4( uCam + rel, 1.0 );
  gl_Position = projectionMatrix * mv;
  float d = length( rel.xz );
  vA = smoothstep( uR * 0.5, uR * 0.3, d ) * smoothstep( 0.4, 1.2, -mv.z ) * ( 0.6 + 0.4 * sin( uT * 1.7 + seed.x * 90.0 ) );
  float k = fract( seed.y * 13.7 );
  vC = k < 0.45 ? uC0 : k < 0.8 ? uC1 : uC2;
  gl_PointSize = clamp( uPx * ( 1.0 + uGust * 0.6 ) / -mv.z, 1.0, 7.0 );
}`;
const RIPPLE_FRAG = /* glsl */ `
uniform float uK, uAdd;
varying vec3 vC;
varying float vA;
void main() {
  float r = length( gl_PointCoord - 0.5 ) * 2.0;
  if ( r > 1.0 ) discard;
  float a = vA * uK * ( 1.0 - r * r );
  gl_FragColor = uAdd > 0.5 ? vec4( vC * a, 1.0 ) : vec4( vC, a );
}`;

const PLUME_VERT = /* glsl */ `
attribute vec4 seed;
uniform float uT, uH, uPx;
uniform vec2 uWind;
varying float vA;
void main() {
  // each particle rises from its vent, spreading and bending downwind, and fades
  float age = fract( uT * ( 0.08 + 0.05 * seed.y ) + seed.x );
  vec3 p = position;
  float s = seed.w;
  p.y += age * uH * s * ( 0.7 + 0.5 * seed.z );
  float spread = ( 0.4 + age * 4.0 ) * s;
  p.x += sin( seed.z * 40.0 + uT * 0.6 ) * spread + uWind.x * age * age * uH * 0.6 * s;
  p.z += cos( seed.y * 37.0 + uT * 0.5 ) * spread + uWind.y * age * age * uH * 0.6 * s;
  vec4 mv = modelViewMatrix * vec4( p, 1.0 );
  gl_Position = projectionMatrix * mv;
  vA = smoothstep( 0.0, 0.08, age ) * ( 1.0 - age ) * ( 1.0 - smoothstep( 600.0, 1400.0, -mv.z ) );
  gl_PointSize = clamp( uPx * ( 0.8 + age * 3.0 ) * s / -mv.z, 1.0, 160.0 );
}`;
const PLUME_FRAG = /* glsl */ `
uniform vec3 uColor;
uniform float uAlpha;
varying float vA;
void main() {
  float r = length( gl_PointCoord - 0.5 ) * 2.0;
  if ( r > 1.0 ) discard;
  gl_FragColor = vec4( uColor, vA * uAlpha * ( 1.0 - r ) * ( 1.0 - r ) );
}`;

/** a tiling ripple normal map (small wind ripples on still liquid) */
function rippleNormals() {
  const n = 128, d = new Uint8Array(n * n * 4);
  const h = (x: number, y: number) => {
    let v = 0;
    for (let k = 0; k < 4; k++) {
      const a = k * 1.7 + 0.3, f = (k + 2) * 2;
      v += Math.sin(((x * Math.cos(a) + y * Math.sin(a)) / n) * Math.PI * 2 * f + k * 1.3) / (k + 1);
    }
    return v;
  };
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
    const dx = h(x + 1, y) - h(x - 1, y), dy = h(x, y + 1) - h(x, y - 1);
    const nx = -dx * 0.5, ny = -dy * 0.5, nz = 1, l = Math.hypot(nx, ny, nz);
    const k = (y * n + x) * 4;
    d[k] = ((nx / l) * 0.5 + 0.5) * 255; d[k + 1] = ((ny / l) * 0.5 + 0.5) * 255; d[k + 2] = ((nz / l) * 0.5 + 0.5) * 255; d[k + 3] = 255;
  }
  const t = new THREE.DataTexture(d, n, n, THREE.RGBAFormat);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.magFilter = THREE.LinearFilter;
  t.minFilter = THREE.LinearMipmapLinearFilter;
  t.generateMipmaps = true;
  t.needsUpdate = true;
  return t;
}

export class RegionEnv {
  group = new THREE.Group();
  ox: number; oz: number; oy: number;
  flora: RegionFlora | null = null;
  private waterMats: THREE.MeshPhysicalMaterial[] = [];
  private ripple: THREE.DataTexture;
  private particles: THREE.Points | null = null;
  private pMat: THREE.ShaderMaterial | null = null;
  private plumes: THREE.Points | null = null;
  private plumeMat: THREE.ShaderMaterial | null = null;
  private t = 0;
  /** 0 calm .. 1 the height of a gust; when the next one comes */
  gust = 0;
  private gustNext = 30;
  private gustEnd = -1;
  private gustLen = 1;
  /** multiplier on the zone's fog (gusts); the wind now (m/s) and its direction */
  fogK = 1;
  windSpeed = 0;
  windDir = 0;
  /** aurora strength now (0 by day) */
  aurora = 0;
  private auroras: THREE.Mesh[] = [];
  private auroraMats: THREE.ShaderMaterial[] = [];

  constructor(public map: RegionMap, public site: string, private sky: Sky, private cfg: EnvConfig, spaceScene?: THREE.Scene, private activity: () => number = () => 0) {
    const [px, pz] = map.pads[site] ?? Object.values(map.pads)[0];
    this.ox = px; this.oz = pz; this.oy = map.height(px, pz);
    this.group.name = `${map.id}-env`;
    this.windDir = cfg.wind.dir;
    this.ripple = rippleNormals();
    // --- liquid surfaces
    const byKind = new Map<string, THREE.MeshPhysicalMaterial>();
    for (const w of map.waters) {
      const look = cfg.waters[w.kind];
      if (!look) continue;
      let m = byKind.get(w.kind);
      if (!m) {
        const rp = this.ripple.clone();
        rp.repeat.set(w.r / 6, w.r / 6);
        rp.needsUpdate = true;
        m = new THREE.MeshPhysicalMaterial({
          name: `${map.id}_${w.kind}`, color: new THREE.Color(...look.color), roughness: look.rough, metalness: 0,
          transparent: true, opacity: look.opacity, envMapIntensity: look.env ?? 1.3, clearcoat: 1, clearcoatRoughness: look.rough * 0.5,
          normalMap: rp, normalScale: new THREE.Vector2(look.ripple, look.ripple),
          ...(look.tint ? { sheen: 0.4, sheenColor: new THREE.Color(...look.tint) } : {}),
        });
        byKind.set(w.kind, m);
        this.waterMats.push(m);
      }
      const mesh = new THREE.Mesh(new THREE.CircleGeometry(w.r, 128), m);
      mesh.rotation.x = -Math.PI / 2;
      mesh.position.set(w.x - this.ox, w.level - this.oy + 0.005, w.z - this.oz);
      mesh.receiveShadow = true;
      mesh.renderOrder = 2;
      this.group.add(mesh);
    }
    // --- particles in the air
    const P = cfg.particles;
    if (P) {
      const seeds = new Float32Array(P.count * 3);
      for (let i = 0; i < P.count * 3; i++) seeds[i] = hash2(i, 977);
      const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P.count * 3), 3));
      g.setAttribute('seed', new THREE.BufferAttribute(seeds, 3));
      const c = P.colors;
      this.pMat = new THREE.ShaderMaterial({
        uniforms: {
          uT: { value: 0 }, uR: { value: P.radius }, uH: { value: P.height }, uCam: { value: new THREE.Vector3() }, uK: { value: P.alpha }, uAdd: { value: P.additive ? 1 : 0 },
          uDrift: { value: P.drift }, uRise: { value: P.rise }, uSwirl: { value: P.swirl }, uPx: { value: P.size * 10 }, uGust: { value: 0 }, uWind: { value: new THREE.Vector2() },
          uC0: { value: new THREE.Vector3(...c[0]) }, uC1: { value: new THREE.Vector3(...(c[1] ?? c[0])) }, uC2: { value: new THREE.Vector3(...(c[2] ?? c[0])) },
        },
        vertexShader: RIPPLE_VERT, fragmentShader: RIPPLE_FRAG,
        transparent: true, depthWrite: false, blending: P.additive ? THREE.AdditiveBlending : THREE.NormalBlending,
      });
      this.particles = new THREE.Points(g, this.pMat);
      this.particles.frustumCulled = false;
      this.particles.renderOrder = 5;
      this.group.add(this.particles);
    }
    // --- aurora: long arcs of curtains across the sky, drawn in the space scene as part of the sky
    const AU = cfg.aurora;
    if (AU && spaceScene) {
      for (const a of AU.arcs) {
        const nu = 180, nv = 2, R = 4.0e4;
        const pos: number[] = [], uv: number[] = [], idx: number[] = [];
        for (let i = 0; i <= nu; i++) {
          const u = i / nu, az = a.az0 + (a.az1 - a.az0) * u;
          // the band sags toward its ends (a curtain arc seen from below) and waves
          const el = a.el + 0.1 * Math.sin(u * Math.PI) + 0.035 * Math.sin(u * 15 + a.seed) + 0.015 * Math.sin(u * 41 + a.seed * 2);
          for (let j = 0; j <= nv; j++) {
            const e = el + a.h * (j / nv);
            pos.push(Math.cos(e) * Math.sin(az) * R, Math.sin(e) * R, -Math.cos(e) * Math.cos(az) * R);
            uv.push(u, j / nv);
          }
        }
        for (let i = 0; i < nu; i++) for (let j = 0; j < nv; j++) {
          const k = i * (nv + 1) + j;
          idx.push(k, k + nv + 1, k + 1, k + 1, k + nv + 1, k + nv + 2);
        }
        const g = new THREE.BufferGeometry();
        g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
        g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
        g.setIndex(idx);
        const m = new THREE.ShaderMaterial({
          uniforms: { uT: { value: 0 }, uK: { value: 0 }, uSeed: { value: a.seed * 13.1 }, uHem: { value: new THREE.Vector3(...AU.hem) }, uHem2: { value: new THREE.Vector3(...AU.hem2) }, uTop: { value: new THREE.Vector3(...AU.top) } },
          vertexShader: AURORA_VERT, fragmentShader: AURORA_FRAG,
          transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
        });
        const mesh = new THREE.Mesh(g, m);
        mesh.frustumCulled = false;
        mesh.renderOrder = -900;
        mesh.visible = false;
        spaceScene.add(mesh);
        this.auroras.push(mesh);
        this.auroraMats.push(m);
      }
    }
    // --- plumes over vents
    const PL = cfg.plumes;
    if (PL && PL.at.length) {
      const per = PL.per ?? 48, n = PL.at.length * per;
      const pos = new Float32Array(n * 3), seed = new Float32Array(n * 4);
      PL.at.forEach((v, i) => {
        const x = v.x - this.ox, z = v.z - this.oz, y = map.height(v.x, v.z) - this.oy + 0.4;
        for (let k = 0; k < per; k++) {
          const j = i * per + k;
          pos.set([x, y, z], j * 3);
          seed.set([hash2(j, 31), hash2(j, 32), hash2(j, 33), v.s], j * 4);
        }
      });
      const g = new THREE.BufferGeometry();
      g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
      g.setAttribute('seed', new THREE.BufferAttribute(seed, 4));
      this.plumeMat = new THREE.ShaderMaterial({
        uniforms: { uT: { value: 0 }, uH: { value: PL.height }, uPx: { value: 900 }, uWind: { value: new THREE.Vector2() }, uColor: { value: new THREE.Color(...PL.color) }, uAlpha: { value: PL.alpha ?? 0.22 } },
        vertexShader: PLUME_VERT, fragmentShader: PLUME_FRAG, transparent: true, depthWrite: false,
      });
      this.plumes = new THREE.Points(g, this.plumeMat);
      this.plumes.frustumCulled = false;
      this.plumes.renderOrder = 6;
      this.group.add(this.plumes);
    }
  }

  /** the region's plants and rocks (once their models are loaded) */
  addFlora(cfg: FloraConfig, model: Model, height: (x: number, z: number) => number, phys: PhysicsWorld, vegetation: number) {
    this.flora = new RegionFlora(cfg, model, height, this.ox, this.oz, this.oy, phys, vegetation);
    this.group.add(this.flora.group);
  }

  /** map position of a zone point */
  toMap(x: number, z: number): [number, number] { return [x + this.ox, z + this.oz]; }

  update(dt: number, cam: THREE.Vector3, pxPerRad: number) {
    this.t += dt;
    const c = this.cfg;
    // gusts: the wind rises, the air fills with what it carries, the visibility drops
    const G = c.gusts;
    if (G) {
      if (this.gustEnd < 0 && this.t >= this.gustNext) {
        this.gustLen = G.last[0] + Math.random() * (G.last[1] - G.last[0]);
        this.gustEnd = this.t + this.gustLen;
      }
      let want = 0;
      if (this.gustEnd >= 0) {
        const u = 1 - (this.gustEnd - this.t) / this.gustLen;
        want = Math.sin(clamp(u, 0, 1) * Math.PI) ** 0.6;
        if (this.t >= this.gustEnd) { this.gustEnd = -1; this.gustNext = this.t + G.every[0] + Math.random() * (G.every[1] - G.every[0]); }
      }
      this.gust += (want - this.gust) * Math.min(1, dt * 1.5);
      this.fogK = 1 + G.fog * this.gust;
    }
    // the wind veers slowly
    this.windDir = c.wind.dir + 0.35 * Math.sin(this.t / 70) + 0.15 * Math.sin(this.t / 23);
    this.windSpeed = c.wind.speed * (0.75 + 0.25 * Math.sin(this.t / 11) + 2.2 * this.gust);
    const wx = Math.cos(this.windDir), wz = Math.sin(this.windDir);
    W.uWind.value.set(wx, wz, W.uWind.value.z + dt, clamp(this.windSpeed / 14, 0.05, 1));
    for (const m of this.waterMats) {
      const nm = m.normalMap!;
      nm.offset.x += dt * 0.004 * this.windSpeed * wx;
      nm.offset.y += dt * 0.004 * this.windSpeed * wz;
    }
    if (this.pMat) {
      const u = this.pMat.uniforms;
      u.uT.value = this.t;
      (u.uCam.value as THREE.Vector3).copy(cam);
      (u.uWind.value as THREE.Vector2).set(wx * this.windSpeed * 0.2, wz * this.windSpeed * 0.2);
      u.uGust.value = this.gust;
      u.uK.value = (c.particles!.alpha) * (1 + 3 * this.gust);
      u.uPx.value = c.particles!.size * pxPerRad / 100;
    }
    // the aurora after dark (stronger when the stars are active), and the night airglow it lights
    if (c.aurora) {
      const sunY = this.sky.sunDir.y;
      const night = clamp((0.06 - sunY) / 0.2, 0, 1);
      this.aurora = night * (0.6 + 0.4 * clamp(this.activity(), 0, 1));
      for (let i = 0; i < this.auroras.length; i++) {
        const m = this.auroraMats[i];
        m.uniforms.uT.value = this.t;
        m.uniforms.uK.value = this.aurora * c.aurora.k * (i === 0 ? 1.4 : 1.0);
        this.auroras[i].visible = this.aurora > 0.01;
      }
      const gl = c.aurora.glow;
      if (gl) this.sky.setNightGlow(gl[0], gl[1], gl[2], gl[3] * Math.pow(night, 1.3) * (0.6 + 0.4 * this.aurora));
    }
    if (this.plumeMat) {
      const u = this.plumeMat.uniforms;
      u.uT.value = this.t;
      (u.uWind.value as THREE.Vector2).set(wx * this.windSpeed * 0.05, wz * this.windSpeed * 0.05);
      u.uPx.value = pxPerRad * 1.2;
    }
  }

  /** out of the surface zone: the aurora (drawn with the sky) goes until the next update */
  hide() { for (const a of this.auroras) a.visible = false; }

  /** the visibility (m) for the HUD: the fog's 5 % contrast distance */
  visibility(fogDensity: number) { return fogDensity > 0 ? 3 / (fogDensity * this.fogK) : 1e5; }

  dispose() {
    this.flora?.dispose();
    for (const m of this.waterMats) { m.normalMap?.dispose(); m.dispose(); }
    this.ripple.dispose();
    this.group.traverse((o) => { if ((o as THREE.Mesh).isMesh) (o as THREE.Mesh).geometry.dispose(); });
    this.particles?.geometry.dispose(); this.pMat?.dispose();
    this.plumes?.geometry.dispose(); this.plumeMat?.dispose();
    for (const a of this.auroras) { a.removeFromParent(); a.geometry.dispose(); }
    for (const m of this.auroraMats) m.dispose();
    if (this.cfg.aurora?.glow) this.sky.setNightGlow(0, 0, 0, 0);
    this.group.removeFromParent();
  }
}
