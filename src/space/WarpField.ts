import * as THREE from 'three';
import { assets } from '../render/Assets';
import type { Renderer } from '../render/Renderer';

/*
 * The HALCYON's warp field made visible (Part 11), from the Blender-built geometry in warp_field.glb and
 * warp_fabric.glb (blender/assets/warp_field.py): the bubble's wall and a sheet of space-time under the ship, both
 * animated by blending their shape keys with the field's state.
 *
 *  - Charging: the field forms first in the rings' apertures (the wall in its `seed` shape: a film across each ring
 *    and a sheath between them, glimmering) and the sheet sags under the rings.
 *  - Engagement: the films balloon out into the bubble (the `seed` key released with an elastic overshoot), waves run
 *    over the new wall (`ripple_*`), a wavefront leaves the ship, and the sheet takes the shape of the Alcubierre
 *    metric's York time (`warp`: sunk ahead where space contracts, raised behind where it expands, grid lines crowded
 *    into the forward wall and thinned through the aft wall) with ring waves running out across it (`wave_*`).
 *  - Cruise: the wall bends the light of what lies behind it (a screen-space lens over the background: a bright
 *    Einstein-like ring in the wall, a gentle lens through the middle, chromatic at the edge), a slow iridescent
 *    flow runs over it bow to stern, and the sheet's grid streams aft (space moving past the bubble).
 *  - Exit or abort: the bubble collapses back into the rings, a burst wave leaves, the sheet snaps flat and rings.
 *
 * The comfort settings are honoured: reduced flashing caps the peaks, motion comfort removes the ringing.
 */

// ship frame (three): bow -Z, dorsal +Y; the bubble's rest spheroid
const AXES = new THREE.Vector3(150, 125, 170);
const CENTRE = new THREE.Vector3(0, 0, -4);

export interface FieldState {
  field: number;
  bubble: number;
  transient: number;
  transientKind: 'engage' | 'exit' | 'abort';
  /** speed in the bubble, fraction of cruise */
  speed: number;
}

const NOISE = /* glsl */ `
float wfHash(vec3 p) { return fract(sin(dot(p, vec3(12.9898, 78.233, 37.719))) * 43758.5453); }
float wfNoise(vec3 p) {
  vec3 i = floor(p), f = fract(p);
  f = f * f * (3.0 - 2.0 * f);
  float a = mix(mix(wfHash(i), wfHash(i + vec3(1,0,0)), f.x), mix(wfHash(i + vec3(0,1,0)), wfHash(i + vec3(1,1,0)), f.x), f.y);
  float b = mix(mix(wfHash(i + vec3(0,0,1)), wfHash(i + vec3(1,0,1)), f.x), mix(wfHash(i + vec3(0,1,1)), wfHash(i + vec3(1,1,1)), f.x), f.y);
  return mix(a, b, f.z);
}`;

const SHELL_VERT = /* glsl */ `
#include <common>
#include <morphtarget_pars_vertex>
varying vec3 vN;
varying vec3 vW;
varying vec3 vRest;
varying vec2 vUv;
void main() {
  vUv = uv;
  vRest = position;
  #include <beginnormal_vertex>
  #include <morphnormal_vertex>
  #include <begin_vertex>
  #include <morphtarget_vertex>
  vN = normalize(mat3(modelMatrix) * objectNormal);
  vec4 w = modelMatrix * vec4(transformed, 1.0);
  vW = w.xyz;
  gl_Position = projectionMatrix * viewMatrix * w;
}`;

/** the wall's own light: a thin iridescent rim, caustic filaments and flow bands running bow to stern */
const GLOW_FRAG = /* glsl */ `
uniform float uGlow, uTime, uFlow, uSeed, uWarm;
varying vec3 vN;
varying vec3 vW;
varying vec3 vRest;
varying vec2 vUv;
${NOISE}
void main() {
  vec3 V = normalize(cameraPosition - vW);
  float ndv = abs(dot(normalize(vN), V));
  float fr = pow(1.0 - ndv, 4.0);
  float s = 1.0 - vUv.y;                       // bow 0 .. stern 1
  float bands = pow(0.5 + 0.5 * sin(s * 58.0 - uFlow * 5.0), 6.0);
  vec3 q = vRest * 0.017;
  float n1 = wfNoise(q + vec3(0.0, uTime * 0.11, 0.0));
  float n2 = wfNoise(q * 2.3 - vec3(uTime * 0.07, 0.0, uTime * 0.05));
  float caust = pow(1.0 - abs(n1 + n2 - 1.0), 14.0);
  vec3 iri = 0.5 + 0.5 * cos(6.2831853 * (vec3(0.0, 0.33, 0.67) + ndv * 1.4 + s * 0.5 + uTime * 0.025));
  vec3 base = mix(vec3(0.32, 0.62, 1.0), iri, 0.42 + 0.3 * uSeed);
  base = mix(base, vec3(1.0, 0.55, 0.3), uWarm);
  float k = fr * 0.9 + caust * (0.16 + 0.5 * uSeed) * (0.25 + fr) + bands * 0.07 * (0.15 + fr) + 0.008 + 0.05 * uSeed;
  gl_FragColor = vec4(base * k * uGlow, 1.0);
}`;

/** the wall seen from outside bending the background behind it (the far side of the shell, behind the ship) */
const LENS_FRAG = /* glsl */ `
uniform sampler2D uSpace;
uniform mat4 uProj, uInvModel;
uniform mat3 uRot;
uniform vec3 uAxes, uCen;
uniform float uLens, uTime;
varying vec3 vW;
${NOISE}
vec2 project(vec3 dLocal, vec2 fallback) {
  vec3 v = mat3(viewMatrix) * normalize(uRot * dLocal);
  vec4 c = uProj * vec4(v, 0.0);
  if (c.w <= 1e-4) return fallback;
  return clamp(c.xy / c.w * 0.5 + 0.5, vec2(0.001), vec2(0.999));
}
void main() {
  vec3 camL = (uInvModel * vec4(cameraPosition, 1.0)).xyz;
  vec3 pL = (uInvModel * vec4(vW, 1.0)).xyz;
  vec3 dL = normalize(pL - camL);
  // impact parameter of the ray in the spheroid's normalised space (0 centre .. 1 the wall)
  vec3 c = (camL - uCen) / uAxes;
  vec3 dn = normalize(dL / uAxes);
  vec3 cl = c - dn * dot(c, dn);
  float b = length(cl);
  // the wall's shimmer moves the ring a little
  float sh = wfNoise(vec3(cl.xy * 9.0, uTime * 0.35)) - 0.5;
  float bb = b + sh * 0.025;
  float wall = exp(-pow((bb - 0.9) / 0.07, 2.0));
  float alpha = uLens * (0.12 * wall + 0.03 * bb * (1.0 - smoothstep(0.82, 1.0, bb)));
  vec3 eL = normalize(cl * uAxes + 1e-6);
  eL = normalize(eL - dL * dot(eL, dL) + 1e-6);
  vec2 here = project(dL, vec2(0.5));
  vec3 col;
  vec3 ab = alpha * vec3(0.955, 1.0, 1.05);
  col.r = texture2D(uSpace, project(normalize(dL * cos(ab.r) - eL * sin(ab.r)), here)).r;
  col.g = texture2D(uSpace, project(normalize(dL * cos(ab.g) - eL * sin(ab.g)), here)).g;
  col.b = texture2D(uSpace, project(normalize(dL * cos(ab.b) - eL * sin(ab.b)), here)).b;
  // light gathered in the ring (the caustic): brighter where the deflection changes fastest
  col *= 1.0 + 2.2 * uLens * wall;
  float w = smoothstep(0.0004, 0.004, alpha);
  gl_FragColor = vec4(col, w);
}`;

/** a wavefront leaving the ship: a thin bright edge */
const WAVE_FRAG = /* glsl */ `
uniform float uK, uWarm;
varying vec3 vN;
varying vec3 vW;
varying vec3 vRest;
varying vec2 vUv;
void main() {
  vec3 V = normalize(cameraPosition - vW);
  float ndv = abs(dot(normalize(vN), V));
  float rim = pow(1.0 - ndv, 8.0) * 1.6 + pow(1.0 - ndv, 2.5) * 0.08;
  vec3 col = mix(vec3(0.55, 0.78, 1.0), vec3(1.0, 0.72, 0.42), uWarm);
  gl_FragColor = vec4(col * rim * uK, 1.0);
}`;

const FABRIC_VERT = /* glsl */ `
#include <common>
#include <morphtarget_pars_vertex>
varying vec2 vUv;
varying float vH;
varying vec3 vW;
void main() {
  vUv = uv;
  #include <begin_vertex>
  #include <morphtarget_vertex>
  vH = transformed.y - position.y;
  vec4 w = modelMatrix * vec4(transformed, 1.0);
  vW = w.xyz;
  gl_Position = projectionMatrix * viewMatrix * w;
}`;

/** the sheet: a glowing grid in its own (rest) coordinates, streaming aft, tinted by the York time */
const FABRIC_FRAG = /* glsl */ `
uniform float uI, uFlow, uWarm, uTime;
varying vec2 vUv;
varying float vH;
varying vec3 vW;
float grid(vec2 p, float w) {
  // (lines never thinner than ~0.75 px: thinner ones are dimmed in proportion instead of shimmering)
  vec2 fw = max(fwidth(p), vec2(1e-5));
  vec2 we = max(vec2(w), fw * 0.75);
  vec2 d = abs(fract(p - 0.5) - 0.5);
  vec2 l = (1.0 - smoothstep(we, we + fw * 1.25, d)) * (w / we);
  vec2 fade = 1.0 - smoothstep(0.12, 0.45, fw);
  return max(l.x * fade.x, l.y * fade.y);
}
void main() {
  float across = vUv.x, along = 1.0 - vUv.y;          // hectometres from the bubble's centre (ahead +)
  vec2 p = vec2(across, along + uFlow);
  float major = grid(p, 0.009);
  float minor = grid(p * 4.0, 0.022) * 0.4;
  // seen edge-on the sheet's lines pile up into bright bands: fade them as the view grazes the sheet
  vec3 nS = normalize(cross(dFdx(vW), dFdy(vW)));
  float graze = smoothstep(0.04, 0.3, abs(dot(nS, normalize(cameraPosition - vW))));
  float rr = length(vec2(across, along)) * 100.0;
  float edge = 1.0 - smoothstep(520.0, 960.0, rr);
  float h = clamp(vH / 85.0, -1.6, 1.6);
  vec3 base = vec3(0.26, 0.6, 1.0);
  vec3 col = mix(base, vec3(0.5, 0.42, 1.0), smoothstep(0.0, 0.8, -h));
  col = mix(col, vec3(1.0, 0.52, 0.26), smoothstep(0.0, 0.8, h));
  col = mix(col, vec3(1.0, 0.7, 0.45), uWarm);
  float k = ((major + minor) * (0.35 + 1.3 * abs(h)) + 0.03 * abs(h)) * mix(0.35, 1.0, graze);
  gl_FragColor = vec4(col * k * edge * uI, 1.0);
}`;

const additive = (m: THREE.ShaderMaterial) => { m.transparent = true; m.depthWrite = false; m.blending = THREE.AdditiveBlending; return m; };
const ease = (x: number) => { const t = Math.min(1, Math.max(0, x)); return t * t * (3 - 2 * t); };
const smooth = (a: number, b: number, x: number) => ease((x - a) / (b - a));
/** 1 at u <= 0, decaying to 0 with one overshoot (an elastic release) */
const elastic = (u: number, k = 2.2, w = 4.2) => (u <= 0 ? 1 : Math.exp(-k * u) * Math.cos(w * u));

export class WarpField {
  root = new THREE.Group();
  private glow!: THREE.Mesh;
  private lens!: THREE.Mesh;
  private wave!: THREE.Mesh;
  private fabric!: THREE.Mesh;
  private glowU!: Record<string, THREE.IUniform>;
  private lensU!: Record<string, THREE.IUniform>;
  private waveU!: Record<string, THREE.IUniform>;
  private fabU!: Record<string, THREE.IUniform>;
  private ev: { kind: FieldState['transientKind']; t: number } | null = null;
  private lastTr = 0;
  private time = 0;
  private flow = 0;
  private gridFlow = 0;
  private cruiseK = 0;
  private ready = false;
  /** where the background copy and the camera come from; comfort settings */
  env: { renderer: Renderer | null; reducedFlashing: boolean; motionComfort: boolean } = { renderer: null, reducedFlashing: false, motionComfort: false };

  constructor() { this.root.name = 'warp_field'; }

  async load() {
    const [mf, mb] = await Promise.all([assets.load('warp_field'), assets.load('warp_fabric')]);
    const mesh = (root: THREE.Object3D, name: string) => {
      let r: THREE.Mesh | null = null;
      root.traverse((o) => { if (!r && (o as THREE.Mesh).isMesh && (o.name === name || o.parent?.name === name)) r = o as THREE.Mesh; });
      if (!r) throw new Error(`warp field: no mesh ${name}`);
      return r as THREE.Mesh;
    };
    const shellSrc = mesh(mf.root, 'wf_shell');
    const fabSrc = mesh(mb.root, 'wf_fabric');
    shellSrc.updateWorldMatrix(true, false);
    const base = new THREE.Matrix4().copy(shellSrc.matrixWorld).premultiply(new THREE.Matrix4().copy(mf.root.matrixWorld).invert());
    const make = (src: THREE.Mesh, mat: THREE.Material, order: number) => {
      const m = new THREE.Mesh(src.geometry, mat);
      m.morphTargetDictionary = { ...(src.morphTargetDictionary ?? {}) };
      m.morphTargetInfluences = new Array((src.morphTargetInfluences ?? []).length).fill(0);
      m.applyMatrix4(base);
      m.frustumCulled = false;
      m.renderOrder = order;
      m.visible = false;
      m.castShadow = m.receiveShadow = false;
      this.root.add(m);
      return m;
    };
    this.glowU = { uGlow: { value: 0 }, uTime: { value: 0 }, uFlow: { value: 0 }, uSeed: { value: 0 }, uWarm: { value: 0 } };
    this.glow = make(shellSrc, additive(new THREE.ShaderMaterial({ uniforms: this.glowU, vertexShader: SHELL_VERT, fragmentShader: GLOW_FRAG, side: THREE.DoubleSide })), 21);
    this.lensU = {
      uSpace: { value: null }, uProj: { value: new THREE.Matrix4() }, uInvModel: { value: new THREE.Matrix4() }, uRot: { value: new THREE.Matrix3() },
      uAxes: { value: AXES.clone() }, uCen: { value: CENTRE.clone() }, uLens: { value: 0 }, uTime: { value: 0 },
    };
    const lm = new THREE.ShaderMaterial({ uniforms: this.lensU, vertexShader: SHELL_VERT, fragmentShader: LENS_FRAG, side: THREE.BackSide, transparent: true, depthWrite: false });
    this.lens = make(shellSrc, lm, 20);
    this.waveU = { uK: { value: 0 }, uWarm: { value: 0 } };
    this.wave = make(shellSrc, additive(new THREE.ShaderMaterial({ uniforms: this.waveU, vertexShader: SHELL_VERT, fragmentShader: WAVE_FRAG, side: THREE.DoubleSide })), 23);
    this.fabU = { uI: { value: 0 }, uFlow: { value: 0 }, uWarm: { value: 0 }, uTime: { value: 0 } };
    fabSrc.updateWorldMatrix(true, false);
    const fbase = new THREE.Matrix4().copy(fabSrc.matrixWorld).premultiply(new THREE.Matrix4().copy(mb.root.matrixWorld).invert());
    this.fabric = new THREE.Mesh(fabSrc.geometry, additive(new THREE.ShaderMaterial({ uniforms: this.fabU, vertexShader: FABRIC_VERT, fragmentShader: FABRIC_FRAG, side: THREE.DoubleSide })));
    this.fabric.morphTargetDictionary = { ...(fabSrc.morphTargetDictionary ?? {}) };
    this.fabric.morphTargetInfluences = new Array((fabSrc.morphTargetInfluences ?? []).length).fill(0);
    this.fabric.applyMatrix4(fbase);
    this.fabric.frustumCulled = false;
    this.fabric.renderOrder = 22;
    this.fabric.visible = false;
    this.root.add(this.fabric);
    this.ready = true;
    return this;
  }

  private key(m: THREE.Mesh, name: string, v: number) {
    const i = m.morphTargetDictionary?.[name];
    if (i !== undefined && m.morphTargetInfluences) m.morphTargetInfluences[i] = v;
  }

  /** advance the field's look (dt in real seconds) */
  update(dt: number, s: FieldState) {
    if (!this.ready) return;
    dt = Math.min(dt, 0.1);
    const calm = this.env.motionComfort, soft = this.env.reducedFlashing;
    this.time += dt;
    // a new engagement / exit / abort starts its own clock
    if (s.transient > this.lastTr + 0.5) this.ev = { kind: s.transientKind, t: 0 };
    this.lastTr = s.transient;
    const ev = this.ev;
    if (ev) { ev.t += dt; if (ev.t > (ev.kind === 'engage' ? 5 : 4.5)) this.ev = null; }
    const cruising = s.bubble > 0.02;
    this.cruiseK += ((cruising ? 0.35 + 0.65 * s.speed : 0) - this.cruiseK) * Math.min(1, dt * 0.8);
    // flows: the wall's bands and the sheet's grid streaming aft with the speed in the bubble
    this.flow += dt * (0.25 + 1.6 * s.speed) * (calm ? 0.5 : 1);
    this.gridFlow += dt * (0.05 + 0.9 * s.speed) * s.bubble * (calm ? 0.5 : 1);

    // ---- the state of the picture
    let seed = 0, cruise = this.cruiseK * Math.min(1, s.bubble * 1.4), ripA = 0.12 * s.bubble, glow = 0, warm = 0;
    let lens = s.bubble, waveK = 0, waveS = 1, warpW = s.bubble * (0.6 + 0.4 * s.speed), sag = 0, fabI = 0, wavA = 0, wavPh = 0;
    if (s.field > 0.003 && s.bubble < 0.02) {
      // charging: films glimmer in the rings, the sheet sags under them
      seed = 1;
      glow = 0.3 * smooth(0.15, 1.0, s.field) * (0.75 + 0.25 * Math.sin(this.time * 2.3));
      sag = s.field;
      fabI = 0.2 * s.field;
    }
    if (cruising) { glow = Math.max(glow, 0.16 * s.bubble); fabI = Math.max(fabI, 0.42 * s.bubble); }
    if (ev && ev.kind === 'engage') {
      const t = ev.t;
      seed = elastic(t - 0.55, 2.1, 4.0);
      glow = 0.3 * (1 - smooth(1.4, 3.2, t)) + 1.4 * Math.exp(-Math.pow((t - 1.1) / 0.55, 2));
      glow = Math.max(glow, 0.16 * s.bubble);
      ripA = Math.max(ripA, 1.1 * Math.exp(-1.2 * Math.max(0, t - 0.6)) * smooth(0.35, 0.8, t));
      sag = 1 - smooth(0.4, 1.3, t);
      warpW = (0.6 + 0.4 * s.speed) * (1 - elastic(t - 0.55, 1.9, 4.6));
      fabI = 0.2 + 0.22 * smooth(0.3, 1.2, t) + 0.45 * Math.exp(-Math.pow((t - 1.3) / 0.8, 2));
      lens = smooth(0.8, 2.6, t) * Math.max(0.3, s.bubble);
      if (t > 0.65) { const u = t - 0.65; waveS = 1 + u * 3.4; waveK = 1.4 * Math.exp(-u * 1.0) * smooth(0, 0.15, u); }
      if (t > 0.6) { const u = t - 0.6; wavA = 1.0 * Math.exp(-0.75 * u); wavPh = u * 3.4; }
      cruise *= smooth(1.2, 3.0, t);
    } else if (ev) {
      // exit / abort: the bubble falls back into the rings, a burst leaves, the sheet snaps flat and rings
      const t = ev.t, ab = ev.kind === 'abort';
      const T = ab ? 0.6 : 0.9;
      warm = ab ? 0.75 : 0.35;
      seed = smooth(0, T, t);
      glow = (0.16 + (ab ? 0.9 : 1.5) * Math.exp(-Math.pow((t - T) / 0.4, 2))) * (1 - smooth(T + 0.3, T + 1.4, t));
      ripA = 0.9 * Math.exp(-1.6 * t);
      cruise = this.cruiseK * (1 - smooth(0, T, t));
      lens = 1 - smooth(0.1, T, t);
      const W0 = 0.6 + 0.4 * this.cruiseK;
      warpW = W0 * Math.exp(-2.4 * t) * Math.cos(6.5 * t);
      sag = 0;
      fabI = (0.42 + 0.3 * Math.exp(-Math.pow((t - T - 0.4) / 0.7, 2))) * (1 - smooth(2.2, 4.2, t));
      if (t > T - 0.05) { const u = t - (T - 0.05); waveS = 1 + u * (ab ? 3.0 : 4.6); waveK = (ab ? 1.0 : 1.9) * Math.exp(-u * 0.9) * smooth(0, 0.12, u); }
      wavA = (ab ? 0.8 : 1.25) * Math.exp(-0.7 * t) * smooth(0, 0.3, t);
      wavPh = t * 3.6;
    }
    if (calm) { ripA *= 0.25; wavA *= 0.35; warpW = Math.max(0, warpW); }
    if (soft) { glow = Math.min(glow, 0.55); waveK = Math.min(waveK, 0.5); }

    // ---- the wall
    const sh = glow > 0.004 || lens > 0.004;
    this.glow.visible = glow > 0.004;
    this.key(this.glow, 'seed', seed);
    this.key(this.glow, 'cruise', cruise);
    const rp = this.time * 2.6;
    this.key(this.glow, 'ripple_s', ripA * Math.cos(rp));
    this.key(this.glow, 'ripple_c', -ripA * Math.sin(rp));
    const gi = this.glow.morphTargetInfluences!;
    this.lens.morphTargetInfluences!.splice(0, gi.length, ...gi);
    const gu = this.glowU;
    gu.uGlow.value = glow;
    gu.uTime.value = this.time;
    gu.uFlow.value = this.flow;
    gu.uSeed.value = seed;
    gu.uWarm.value = warm;
    // the lens: only seen from outside the bubble, and only with a copy of the background to bend
    const r = this.env.renderer;
    let lensOn = false;
    if (r && sh && lens > 0.004 && seed < 0.5) {
      this.root.updateWorldMatrix(true, true);
      const inv = this.lensU.uInvModel.value as THREE.Matrix4;
      inv.copy(this.lens.matrixWorld).invert();
      const cl = new THREE.Vector3().setFromMatrixPosition(r.camera.matrixWorld).applyMatrix4(inv).sub(CENTRE).divide(AXES);
      if (cl.length() > 1.04) {
        lensOn = true;
        r.wantSpaceCopy = true;
        const lu = this.lensU;
        lu.uSpace.value = r.spaceTexture;
        (lu.uProj.value as THREE.Matrix4).copy(r.camera.projectionMatrix);
        (lu.uRot.value as THREE.Matrix3).setFromMatrix4(new THREE.Matrix4().extractRotation(this.lens.matrixWorld));
        lu.uLens.value = lens * (calm ? 0.7 : 1);
        lu.uTime.value = calm ? 0 : this.time;
      }
    }
    this.lens.visible = lensOn;
    // the wavefront
    this.wave.visible = waveK > 0.004;
    if (this.wave.visible) {
      this.wave.scale.setScalar(waveS);
      this.wave.position.copy(CENTRE).multiplyScalar(1 - waveS);
      this.waveU.uK.value = waveK;
      this.waveU.uWarm.value = warm;
    }
    // ---- the sheet
    this.fabric.visible = fabI > 0.004;
    this.key(this.fabric, 'warp', warpW);
    this.key(this.fabric, 'sag', sag);
    this.key(this.fabric, 'wave_s', wavA * Math.cos(wavPh));
    this.key(this.fabric, 'wave_c', -wavA * Math.sin(wavPh));
    const fu = this.fabU;
    fu.uI.value = fabI * (soft ? 0.8 : 1);
    fu.uFlow.value = this.gridFlow;
    fu.uWarm.value = warm * (ev ? 1 - smooth(1.5, 4, ev.t) : 0);
    fu.uTime.value = this.time;
  }
}
