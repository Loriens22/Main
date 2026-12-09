import * as THREE from 'three';
import type { Sky } from '../../render/Sky';
import { clamp, hash2 } from '../../core/math';
import { LY_LAKE, LY_PADS, LY_POOLS, lyHeight } from './LyraviaMap';
import { LyraviaFlora } from './LyraviaFlora';
import type { PartSource } from '../region/RegionFlora';
import type { PhysicsWorld } from '../../physics/Physics';

/*
 * Lyravia's sky and the things in its air and water (Part 2 directive, sections 12-13, IMAGES 10-14):
 *
 *  - the sky: a bright turquoise day (IMAGE 10) from the upper haze's green-blue scattering (a photochemical aerosol
 *    of the game world, not an observed atmosphere), paler violet under thin overcast and at the turn of the day
 *    (IMAGE 11), a deep violet night lit by the airglow of the same haze (IMAGE 14); flat-based white clouds
 *  - the two red dwarfs: A is the sky's sun, B a second light with its own direction and colour
 *  - aurora curtains at night (IMAGE 14), brighter after the stars' flares
 *  - drifting luminous motes (IMAGES 10, 11, 14: spores and small aerial organisms)
 *  - still, shallow, iridescent water: the floating-isle lake and the Glowmere pools (a thin-film sheen from the
 *    oil-like films of their microbial mats, IMAGE 14)
 */

const AURORA_VERT = /* glsl */ `
varying vec2 vUv;
void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 ); }`;
const AURORA_FRAG = /* glsl */ `
uniform float uT, uK, uSeed;
varying vec2 vUv;
float h1( float x ) { return fract( sin( x * 127.1 + uSeed ) * 43758.5453 ); }
float n1( float x ) { float i = floor( x ), f = fract( x ); f = f * f * ( 3.0 - 2.0 * f ); return mix( h1( i ), h1( i + 1.0 ), f ); }
void main() {
  // u along the band, v up the curtain: a sharp bright lower hem, rays rising and fading into violet
  float u = vUv.x, v = vUv.y;
  float fold = n1( u * 7.0 + uT * 0.05 ) * 0.6 + n1( u * 19.0 - uT * 0.11 ) * 0.4;
  float hem = 0.12 + 0.1 * fold;
  float lower = smoothstep( hem - 0.05, hem + 0.02, v );
  float rays = 0.55 + 0.45 * n1( u * 160.0 + uT * 0.35 ) * n1( u * 47.0 - uT * 0.2 );
  float up = exp( -max( v - hem, 0.0 ) * ( 2.4 + 1.5 * ( 1.0 - rays ) ) );
  float ends = smoothstep( 0.0, 0.12, u ) * ( 1.0 - smoothstep( 0.88, 1.0, u ) );
  float a = lower * up * rays * ends;
  vec3 green = vec3( 0.25, 1.0, 0.72 ), teal = vec3( 0.2, 0.85, 0.95 ), violet = vec3( 0.55, 0.25, 0.95 );
  vec3 c = mix( mix( green, teal, fold ), violet, smoothstep( 0.25, 0.75, v ) );
  gl_FragColor = vec4( c * a * uK, 1.0 );
}`;

const MOTE_VERT = /* glsl */ `
attribute vec3 seed;
uniform float uT, uR;
uniform vec3 uCam;
varying vec3 vC;
varying float vA;
void main() {
  // a cube of air round the camera, each mote drifting and bobbing; wrapped so the field follows the viewer
  vec3 p = seed.xyz * uR;
  p += vec3( sin( uT * 0.21 + seed.x * 40.0 ), sin( uT * 0.37 + seed.y * 30.0 ) * 0.6, cos( uT * 0.17 + seed.z * 50.0 ) ) * 1.6;
  p.x += uT * 0.35; p.z += uT * 0.12;
  vec3 rel = mod( p - uCam + uR * 0.5, uR ) - uR * 0.5;
  vec4 mv = modelViewMatrix * vec4( uCam + rel, 1.0 );
  gl_Position = projectionMatrix * mv;
  float d = length( rel );
  vA = smoothstep( uR * 0.5, uR * 0.25, d ) * ( 0.55 + 0.45 * sin( uT * 1.3 + seed.x * 90.0 ) );
  float k = fract( seed.y * 13.7 );
  vC = k < 0.55 ? vec3( 0.45, 1.0, 0.95 ) : k < 0.8 ? vec3( 1.0, 0.55, 0.75 ) : vec3( 1.0, 0.95, 0.7 );
  gl_PointSize = clamp( 160.0 / -mv.z, 1.5, 9.0 );
}`;
const MOTE_FRAG = /* glsl */ `
uniform float uK;
varying vec3 vC;
varying float vA;
void main() {
  vec2 q = abs( gl_PointCoord - 0.5 ) * 2.0;
  // soft rounded squares (the references' square motes, as glowing spores)
  float s = 1.0 - smoothstep( 0.55, 1.0, max( q.x, q.y ) );
  gl_FragColor = vec4( vC * s * vA * uK, 1.0 );
}`;

export class LyraviaEnv {
  group = new THREE.Group();
  /** map position of the zone origin (the pad) and its height */
  readonly ox: number; readonly oz: number; readonly oy: number;
  private auroras: THREE.Mesh[] = [];
  private auroraMat: THREE.ShaderMaterial[] = [];
  private motes: THREE.Points;
  private moteMat: THREE.ShaderMaterial;
  private water: THREE.Mesh[] = [];
  private waterMat: THREE.MeshPhysicalMaterial;
  private t = 0;
  /** 0 day .. 1 full night (from the light of the stars) */
  night = 0;
  /** aurora strength now (night, and the stars' activity) */
  aurora = 0;

  constructor(public site: string, private sky: Sky, spaceScene: THREE.Scene, private activity: () => number) {
    const [px, pz] = LY_PADS[site] ?? LY_PADS.lz1;
    this.ox = px; this.oz = pz; this.oy = lyHeight(px, pz);
    this.group.name = 'lyravia-env';
    // --- aurora: two long arcs of curtains across the sky (drawn in the space scene, as part of the sky)
    const arcs: { az0: number; az1: number; el: number; h: number; seed: number }[] = [
      { az0: -1.9, az1: 1.4, el: 0.42, h: 0.42, seed: 1 },
      { az0: -0.6, az1: 2.6, el: 0.17, h: 0.3, seed: 7 },
    ];
    for (const a of arcs) {
      const nu = 160, nv = 2, R = 4.0e4;
      const pos: number[] = [], uv: number[] = [], idx: number[] = [];
      for (let i = 0; i <= nu; i++) {
        const u = i / nu, az = a.az0 + (a.az1 - a.az0) * u;
        // the band sags toward its ends (a curtain arc seen from below)
        const el = a.el + 0.12 * Math.sin(u * Math.PI) + 0.03 * Math.sin(u * 17 + a.seed);
        for (let j = 0; j <= nv; j++) {
          const v = j / nv, e = el + a.h * v;
          pos.push(Math.cos(e) * Math.sin(az) * R, Math.sin(e) * R, -Math.cos(e) * Math.cos(az) * R);
          uv.push(u, v);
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
        uniforms: { uT: { value: 0 }, uK: { value: 0 }, uSeed: { value: a.seed * 13.1 } },
        vertexShader: AURORA_VERT, fragmentShader: AURORA_FRAG,
        transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
      });
      const mesh = new THREE.Mesh(g, m);
      mesh.frustumCulled = false;
      mesh.renderOrder = -900;
      mesh.visible = false;
      spaceScene.add(mesh);
      this.auroras.push(mesh);
      this.auroraMat.push(m);
    }
    // --- motes
    const N = 900;
    const seeds = new Float32Array(N * 3);
    for (let i = 0; i < N * 3; i++) seeds[i] = hash2(i, 911);
    const mg = new THREE.BufferGeometry();
    mg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N * 3), 3));
    mg.setAttribute('seed', new THREE.BufferAttribute(seeds, 3));
    this.moteMat = new THREE.ShaderMaterial({
      uniforms: { uT: { value: 0 }, uR: { value: 90 }, uCam: { value: new THREE.Vector3() }, uK: { value: 1 } },
      vertexShader: MOTE_VERT, fragmentShader: MOTE_FRAG,
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    });
    this.motes = new THREE.Points(mg, this.moteMat);
    this.motes.frustumCulled = false;
    this.group.add(this.motes);
    // --- water: still, shallow, with a thin-film sheen
    this.waterMat = new THREE.MeshPhysicalMaterial({
      name: 'ly_water', color: new THREE.Color(0.08, 0.2, 0.26), roughness: 0.06, metalness: 0,
      iridescence: 1, iridescenceIOR: 1.33, iridescenceThicknessMinimum: 180, iridescenceThicknessMaximum: 900, iridescenceThicknessMap: filmTexture(),
      transparent: true, opacity: 0.82, envMapIntensity: 1.2, clearcoat: 0.3,
    });
    const disc = (x: number, z: number, r: number, level: number) => {
      const m = new THREE.Mesh(new THREE.CircleGeometry(r, 96), this.waterMat);
      m.rotation.x = -Math.PI / 2;
      m.position.set(x - this.ox, level - this.oy + 0.01, z - this.oz);
      m.receiveShadow = true;
      m.renderOrder = 2;
      this.group.add(m);
      this.water.push(m);
    };
    disc(LY_LAKE.x, LY_LAKE.z, LY_LAKE.r + 140, LY_LAKE.level);
    for (const p of LY_POOLS) disc(p.x, p.z, p.r * 1.45, p.level);
  }

  flora: LyraviaFlora | null = null;
  /** the plants (once their models are loaded) */
  addFlora(model: PartSource, height: (x: number, z: number) => number, phys: PhysicsWorld, vegetation: number) {
    this.flora = new LyraviaFlora(model, height, this.ox, this.oz, this.oy, phys, vegetation);
    this.group.add(this.flora.group);
  }

  /** map position of a zone point */
  toMap(x: number, z: number): [number, number] { return [x + this.ox, z + this.oz]; }

  /**
   * The sky's look for the hour: called with the sun's elevation (sine) each frame. Day turquoise, violet at the
   * turn of the day and at night (airglow), the aurora after dark.
   */
  update(dt: number, cam: THREE.Vector3, sunY: number) {
    this.t += dt;
    const night = clamp((0.08 - sunY) / 0.22, 0, 1);
    this.night = night;
    const act = clamp(this.activity(), 0, 1);
    this.aurora = night * (0.55 + 0.45 * act);
    // the violet airglow of the upper haze: strongest in full night, a hint in twilight
    const glow = 0.011 * Math.pow(night, 1.3) + 0.0015 * (1 - Math.abs(sunY) / 0.25) * (sunY < 0.25 ? 1 : 0) * (1 - night);
    this.sky.setNightGlow(0.5, 0.24, 1.0, glow);
    for (let i = 0; i < this.auroras.length; i++) {
      const m = this.auroraMat[i];
      m.uniforms.uT.value = this.t;
      m.uniforms.uK.value = this.aurora * (i === 0 ? 1.6 : 1.0);
      this.auroras[i].visible = this.aurora > 0.01;
    }
    this.moteMat.uniforms.uT.value = this.t;
    (this.moteMat.uniforms.uCam.value as THREE.Vector3).copy(cam);
    // the motes glow: faint by day, bright at night
    this.moteMat.uniforms.uK.value = 0.35 + 1.6 * night;
  }

  /** out of the surface zone: the aurora (drawn with the sky) goes until the next update */
  hide() { for (const a of this.auroras) a.visible = false; }

  dispose() {
    this.flora?.dispose();
    for (const a of this.auroras) { a.removeFromParent(); a.geometry.dispose(); }
    for (const m of this.auroraMat) m.dispose();
    this.motes.geometry.dispose();
    this.moteMat.dispose();
    for (const w of this.water) w.geometry.dispose();
    this.waterMat.iridescenceThicknessMap?.dispose();
    this.waterMat.dispose();
    this.group.removeFromParent();
    this.sky.setNightGlow(0, 0, 0, 0);
  }
}

/** a soft banded thickness map for the water's thin film (rainbow swirls, IMAGE 14) */
function filmTexture() {
  const n = 256, d = new Uint8Array(n * n * 4);
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
    const u = i / n, v = j / n;
    const s = 0.5 + 0.22 * Math.sin((u * 3.1 + Math.sin(v * 6.28 * 2) * 0.35) * 6.28) + 0.18 * Math.sin((v * 2.3 + Math.sin(u * 6.28 * 3) * 0.25) * 6.28)
      + 0.1 * Math.sin((u + v) * 6.28 * 5);
    const k = (j * n + i) * 4, val = Math.round(clamp(s, 0, 1) * 255);
    d[k] = d[k + 1] = d[k + 2] = val; d[k + 3] = 255;
  }
  const t = new THREE.DataTexture(d, n, n, THREE.RGBAFormat);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(9, 9);
  t.magFilter = THREE.LinearFilter;
  t.minFilter = THREE.LinearMipmapLinearFilter;
  t.generateMipmaps = true;
  t.needsUpdate = true;
  return t;
}
