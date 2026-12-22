// Winter sky dome with layered cloud, low sun glow, stars at night; also feeds image-based lighting.
import * as THREE from 'three'; import { U } from './materials.js';
export const SKY = {   // zen, hor, gnd: sky colours; sun: colour x intensity; amb: environment strength; fog density
  day: { zen: [.40, .50, .64], hor: [.78, .82, .87], cloud: [.86, .88, .91], dark: [.50, .55, .62], gnd: [.70, .74, .80], sun: [1, .93, .82], sunI: 2.3, elev: 24, az: 38, cover: .55, amb: .95, exp: 1.0, fog: .0042, fogc: [.74, .79, .85], lamp: .35, stars: 0 },
  overcast: { zen: [.52, .57, .64], hor: [.76, .79, .83], cloud: [.80, .82, .85], dark: [.54, .58, .64], gnd: [.70, .74, .80], sun: [1, .96, .9], sunI: .75, elev: 30, az: 50, cover: .92, amb: 1.05, exp: 1.02, fog: .0075, fogc: [.74, .78, .83], lamp: .45, stars: 0 },
  gold: { zen: [.24, .33, .52], hor: [.93, .66, .46], cloud: [.95, .74, .62], dark: [.38, .38, .50], gnd: [.48, .52, .64], sun: [1, .62, .34], sunI: 2.7, elev: 9, az: 58, cover: .55, amb: .72, exp: 1.08, fog: .0052, fogc: [.72, .62, .62], lamp: .8, stars: 0 },
  dusk: { zen: [.075, .115, .24], hor: [.46, .36, .42], cloud: [.36, .33, .43], dark: [.12, .15, .25], gnd: [.17, .21, .32], sun: [.52, .62, 1], sunI: .55, elev: 32, az: -50, cover: .65, amb: .62, exp: 1.25, fog: .0065, fogc: [.24, .25, .34], lamp: 1.15, stars: .4 },
  summer: { zen: [.16, .34, .66], hor: [.66, .77, .88], cloud: [.95, .95, .96], dark: [.60, .66, .74], gnd: [.34, .33, .27], sun: [1, .92, .76], sunI: 3.6, elev: 46, az: 36, cover: .36, amb: .95, exp: .92, fog: .0022, fogc: [.70, .79, .88], lamp: .12, stars: 0 },
  sgold: { zen: [.20, .32, .56], hor: [.98, .70, .44], cloud: [1, .80, .62], dark: [.46, .42, .50], gnd: [.30, .26, .20], sun: [1, .66, .36], sunI: 3.2, elev: 13, az: 66, cover: .34, amb: .78, exp: 1.0, fog: .0026, fogc: [.80, .68, .56], lamp: .6, stars: 0 },
  snight: { zen: [.014, .024, .060], hor: [.07, .10, .16], cloud: [.07, .08, .12], dark: [.015, .02, .04], gnd: [.030, .038, .045], sun: [.50, .64, 1], sunI: .8, elev: 42, az: -40, cover: .28, amb: .46, exp: 1.4, fog: .0042, fogc: [.05, .07, .11], lamp: 1.3, stars: 1 },
  // the open road: clearer air, stronger contrast
  rday: { zen: [.17, .32, .60], hor: [.62, .73, .86], cloud: [.93, .94, .96], dark: [.50, .57, .68], gnd: [.55, .62, .74], sun: [1, .88, .70], sunI: 3.1, elev: 19, az: 62, cover: .42, amb: .62, exp: .90, fog: .0017, fogc: [.60, .70, .82], lamp: .35, stars: 0 },
  rover: { zen: [.36, .41, .48], hor: [.56, .61, .67], cloud: [.60, .64, .69], dark: [.36, .40, .46], gnd: [.50, .55, .62], sun: [1, .95, .9], sunI: .7, elev: 30, az: 50, cover: .94, amb: .92, exp: .96, fog: .0058, fogc: [.55, .60, .66], lamp: .6, stars: 0 },
  rgold: { zen: [.20, .29, .50], hor: [.95, .64, .42], cloud: [.98, .72, .56], dark: [.36, .35, .48], gnd: [.42, .46, .60], sun: [1, .60, .32], sunI: 3.1, elev: 8, az: 70, cover: .50, amb: .62, exp: 1.02, fog: .0024, fogc: [.70, .58, .56], lamp: .8, stars: 0 },
  rdusk: { zen: [.075, .115, .24], hor: [.50, .36, .40], cloud: [.36, .32, .42], dark: [.12, .15, .25], gnd: [.17, .21, .32], sun: [.52, .62, 1], sunI: .55, elev: 32, az: -50, cover: .6, amb: .60, exp: 1.22, fog: .0040, fogc: [.23, .24, .33], lamp: 1.15, stars: .4 },
  // Pernik: late sun reaching over the opposite roofs, then the blue hour of the family war
  pern: { zen: [.20, .33, .57], hor: [.80, .66, .56], cloud: [.94, .82, .74], dark: [.42, .44, .55], gnd: [.56, .58, .68], sun: [1, .78, .52], sunI: 3.3, elev: 27, az: 24, cover: .46, amb: .80, exp: 1.0, fog: .0036, fogc: [.66, .64, .68], lamp: .6, stars: 0 },
  blue: { zen: [.10, .17, .36], hor: [.62, .46, .46], cloud: [.50, .44, .54], dark: [.18, .22, .36], gnd: [.27, .33, .48], sun: [1, .66, .50], sunI: 1.15, elev: 22, az: 34, cover: .52, amb: .82, exp: 1.22, fog: .0050, fogc: [.34, .36, .47], lamp: 1.05, stars: .2 },
  night: { zen: [.012, .020, .050], hor: [.060, .075, .125], cloud: [.075, .085, .125], dark: [.015, .02, .04], gnd: [.04, .055, .10], sun: [.50, .64, 1], sunI: .75, elev: 38, az: -45, cover: .5, amb: .42, exp: 1.45, fog: .0085, fogc: [.055, .07, .115], lamp: 1.35, stars: 1 }
};
const lerpA = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
export function mixSky(a, b, t) { const o = {}; for (const k in a) o[k] = Array.isArray(a[k]) ? lerpA(a[k], b[k], t) : a[k] + (b[k] - a[k]) * t; return o; }
export class Sky {
  constructor(renderer) {
    this.r = renderer; this.pm = new THREE.PMREMGenerator(renderer); this.sunDir = new THREE.Vector3(0, 1, 0);
    this.u = { zen: { value: new THREE.Vector3() }, hor: { value: new THREE.Vector3() }, cloud: { value: new THREE.Vector3() }, dark: { value: new THREE.Vector3() }, gnd: { value: new THREE.Vector3() }, sunc: { value: new THREE.Vector3() }, sd: { value: new THREE.Vector3() }, cover: { value: .5 }, stars: { value: 0 }, t: { value: 0 }, env: { value: 0 }, oct: { value: 5 } };
    this.mat = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: true, fog: false, uniforms: this.u,
      vertexShader: 'varying vec3 d; void main(){ d = position; vec4 p = projectionMatrix * mat4( mat3( modelViewMatrix ) ) * vec4( position, 1. ); gl_Position = p.xyww; }',
      fragmentShader: `varying vec3 d; uniform vec3 zen, hor, cloud, dark, gnd, sunc, sd; uniform float cover, stars, t, env;
float h( vec2 p ){ p = fract( p * vec2( 123.34, 456.21 ) ); p += dot( p, p + 45.32 ); return fract( p.x * p.y ); }
float n( vec2 p ){ vec2 i = floor( p ), f = fract( p ); f = f * f * ( 3. - 2. * f ); return mix( mix( h( i ), h( i + vec2( 1., 0. ) ), f.x ), mix( h( i + vec2( 0., 1. ) ), h( i + 1. ), f.x ), f.y ); }
float fb( vec2 p ){ float a = .5, s = 0.; for( int i = 0; i < 5; i ++ ){ s += a * n( p ); p = p * 2.07 + 3.1; a *= .5; } return s; }
void main(){ vec3 v = normalize( d ); float y = v.y; vec3 c;
 float up = max( y, 0. ); c = mix( hor, zen, pow( up, .55 ) ); float mu = max( dot( v, sd ), 0. );
 c += sunc * ( pow( mu, 6. ) * .10 + pow( mu, 40. ) * .22 + ( smoothstep( .99990, .99996, mu ) * 16. + pow( mu, 2600. ) * 1.3 + pow( mu, 260. ) * .28 ) * ( 1. - cover ) * ( 1. - env ) );
 if ( stars > 0. && y > 0. && env < .5 ){ vec2 q = v.xz / ( y + .35 ) * 160.; vec2 id = floor( q ); float s = h( id ); vec2 o = fract( q ) - .5; c += step( .987, s ) * smoothstep( .16, .0, length( o ) ) * stars * ( .5 + .5 * s ) * up; }
 if ( y > -.02 ){ vec2 q = v.xz / ( up + .16 ); vec2 w = vec2( t * .006, t * .0025 ); float a = fb( q * .9 + w ), b = fb( q * 2.3 - w * 1.4 + a * 1.2 ); float m = smoothstep( 1. - cover, 1.25 - cover * .75, a * .65 + b * .5 + .12 ); float den = smoothstep( .35, .85, b + a * .4 ); vec3 cc = mix( cloud, dark, den * ( .35 + .5 * up ) ) + sunc * pow( mu, 5. ) * .16 * ( 1. - den ); c = mix( c, cc, m * smoothstep( -.02, .14, y ) * .95 ); }
 c = mix( c, mix( hor, gnd, .7 ), smoothstep( .015, -.10, y ) ); gl_FragColor = vec4( c, 1. );
 #include <colorspace_fragment>
}` });
    this.mesh = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), this.mat); this.mesh.frustumCulled = false; this.mesh.renderOrder = -10; this.mesh.scale.setScalar(500); this.scene = new THREE.Scene(); this.envMesh = new THREE.Mesh(this.mesh.geometry, this.mat); this.envMesh.scale.setScalar(5);
  }
  set(p, scene, sun) {
    this.p = p; const u = this.u; for (const k of ['zen', 'hor', 'cloud', 'dark', 'gnd']) u[k].value.fromArray(p[k]); u.sunc.value.fromArray(p.sun).multiplyScalar(p.sunI * .5); u.cover.value = p.cover; u.stars.value = p.stars;
    const e = p.elev * Math.PI / 180, a = p.az * Math.PI / 180; this.sunDir.set(Math.cos(e) * Math.sin(a), Math.sin(e), Math.cos(e) * Math.cos(a)); u.sd.value.copy(this.sunDir);
    if (sun) { sun.color.setRGB(...p.sun); sun.intensity = p.sunI; }
    if (scene) { if (!scene.fog) scene.fog = new THREE.FogExp2(0xffffff, .004); scene.fog.color.setRGB(...p.fogc); scene.fog.density = p.fog; scene.environmentIntensity = p.amb; }
    U.uHaze.value.setRGB(...p.fogc); U.uSunD.value.copy(this.sunDir); U.uSunC.value.setRGB(...p.sun).multiplyScalar(p.sunI / Math.PI); U.uSkyC.value.setRGB(...p.zen).lerp(new THREE.Color(...p.hor), .5).multiplyScalar(p.amb);
  }
  bakeEnv(scene) { this.u.env.value = 1; this.scene.add(this.envMesh); const rt = this.pm.fromScene(this.scene, 0, .1, 10); this.u.env.value = 0; if (this.rt) this.rt.dispose(); this.rt = rt; scene.environment = rt.texture; }
}
