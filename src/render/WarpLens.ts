import * as THREE from 'three';

/*
 * The warp field seen from inside the bubble (fiction made to look physically inspired, Part 2 directive section 10).
 * The distant sky (a cube map of the star field in system axes) is re-sampled through a smooth analytic mapping:
 *
 *  - forward compression: an apparent angle θ from the direction of motion shows the sky at 2·atan(D·tan(θ/2)),
 *    the mapping of aberration, with a "Doppler-like" factor D that grows with the field (stars crowd ahead and the
 *    sky behind thins out); D is fiction (no real ship moves the stars like this at sub-light speed, and nobody
 *    knows what a warp bubble would show) but the mapping is smooth and conformal, so nothing is merely stretched;
 *  - graded chromatic separation and differential brightness (bluer and brighter ahead, redder and dimmer behind),
 *    restrained;
 *  - a lensing gradient strongest at the bubble's boundary ring, with caustic-looking shimmer from smooth noise;
 *  - short-lived anisotropic bands (radial smear toward the direction of motion) only at engagement and exit;
 *  - a reduced-flash mode that removes the transient bands and limits the brightness swing.
 */

const VERT = /* glsl */ `
varying vec3 vDir;
void main() {
  vDir = normalize((modelMatrix * vec4(position, 1.0)).xyz);
  vec4 p = projectionMatrix * viewMatrix * modelMatrix * vec4(position, 1.0);
  gl_Position = p.xyww;
}`;

const FRAG = /* glsl */ `
uniform samplerCube uSky;
uniform mat3 uZoneToSys;
uniform float uField, uSpeed, uTransient, uTime, uFlash, uGain;
varying vec3 vDir;

float hash(vec3 p) { return fract(sin(dot(p, vec3(12.9898, 78.233, 37.719))) * 43758.5453); }
float noise(vec3 p) {
  vec3 i = floor(p), f = fract(p);
  f = f * f * (3.0 - 2.0 * f);
  float a = mix(mix(hash(i), hash(i + vec3(1,0,0)), f.x), mix(hash(i + vec3(0,1,0)), hash(i + vec3(1,1,0)), f.x), f.y);
  float b = mix(mix(hash(i + vec3(0,0,1)), hash(i + vec3(1,0,1)), f.x), mix(hash(i + vec3(0,1,1)), hash(i + vec3(1,1,1)), f.x), f.y);
  return mix(a, b, f.z);
}

// the zone frame's direction of motion is -Z: map an apparent direction to the sky direction it shows
vec3 warpDir(vec3 d, float D) {
  float th = acos(clamp(-d.z, -1.0, 1.0));
  vec2 az = normalize(d.xy + vec2(1e-6));
  float th2 = 2.0 * atan(D * tan(th * 0.5));
  return vec3(az * sin(th2), -cos(th2));
}

vec3 sky(vec3 dz) { return textureCube(uSky, uZoneToSys * dz).rgb; }

void main() {
  vec3 d = normalize(vDir);
  float s = clamp(0.06 * uField + 0.9 * uSpeed, 0.0, 0.98);
  float D = 1.0 + 7.0 * s;
  float th = acos(clamp(-d.z, -1.0, 1.0));
  // caustic shimmer: smooth noise perturbing the mapping, strongest near the boundary ring (th ~ 70-110 deg)
  float ring = exp(-pow((th - 1.55) / 0.35, 2.0));
  vec3 n3 = vec3(noise(d * 7.0 + uTime * 0.25), noise(d * 7.0 + 17.3 - uTime * 0.21), noise(d * 7.0 + 41.7 + uTime * 0.17)) - 0.5;
  vec3 dd = normalize(d + n3 * (0.012 * uField + 0.05 * ring * s));
  // graded chromatic separation
  float cs = 0.003 * s;
  vec3 col;
  col.r = sky(warpDir(dd, D * (1.0 - cs))).r;
  col.g = sky(warpDir(dd, D)).g;
  col.b = sky(warpDir(dd, D * (1.0 + cs))).b;
  // anisotropic bands at engagement and exit: a short radial smear toward the direction of motion
  float tr = uTransient * (1.0 - uFlash);
  if (tr > 0.001) {
    vec3 acc = vec3(0.0);
    for (int i = 1; i <= 6; i++) {
      float k = float(i) / 6.0;
      acc += sky(warpDir(dd, D * (1.0 + 1.6 * tr * k)));
    }
    col = mix(col, acc / 6.0 * (1.0 + 2.0 * tr), tr);
  }
  // differential brightness and tint: ahead bluer and brighter, behind redder and dimmer (restrained)
  float fwd = -dd.z;
  float g = mix(1.0, pow(D, 1.2 * fwd), s);
  g = mix(g, clamp(g, 0.6, 1.8), uFlash);
  vec3 tint = mix(vec3(1.0), fwd > 0.0 ? vec3(0.82, 0.92, 1.18) : vec3(1.18, 0.86, 0.72), s * abs(fwd));
  // the bubble boundary: a faint luminous lensing ring
  float edge = ring * s * (0.035 + 0.02 * sin(th * 40.0 - uTime * 3.0)) * (1.0 - 0.5 * uFlash);
  gl_FragColor = vec4(col * g * tint * uGain + vec3(0.35, 0.6, 1.0) * edge, 1.0);
}`;

export class WarpLens {
  mesh: THREE.Mesh;
  mat: THREE.ShaderMaterial;

  constructor() {
    this.mat = new THREE.ShaderMaterial({
      vertexShader: VERT, fragmentShader: FRAG, side: THREE.BackSide, depthTest: false, depthWrite: false,
      uniforms: {
        uSky: { value: null }, uZoneToSys: { value: new THREE.Matrix3() },
        uField: { value: 0 }, uSpeed: { value: 0 }, uTransient: { value: 0 }, uTime: { value: 0 }, uFlash: { value: 0 }, uGain: { value: 1 },
      },
    });
    this.mesh = new THREE.Mesh(new THREE.SphereGeometry(4e6, 64, 32), this.mat);
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = -1001;
  }

  set(sky: THREE.Texture, zoneToSys: THREE.Matrix3, field: number, speed: number, transient: number, t: number, reducedFlash: boolean, gain = 1) {
    const u = this.mat.uniforms;
    u.uSky.value = sky;
    (u.uZoneToSys.value as THREE.Matrix3).copy(zoneToSys);
    u.uField.value = field;
    u.uSpeed.value = speed;
    u.uTransient.value = transient;
    u.uTime.value = t;
    u.uFlash.value = reducedFlash ? 1 : 0;
    u.uGain.value = gain;
  }

  dispose() { this.mesh.geometry.dispose(); this.mat.dispose(); this.mesh.removeFromParent(); }
}
