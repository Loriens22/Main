// Renderer, post chain, sun shadows, adaptive resolution and the single frame loop.
import * as THREE from 'three';
import { EffectComposer, RenderPass, EffectPass, BloomEffect, DepthOfFieldEffect, ToneMappingEffect, ToneMappingMode, VignetteEffect, Effect, BlendFunction, NoiseEffect } from 'postprocessing';
import { N8AOPostPass } from 'n8ao';
import { TIERS } from './config.js'; import { U } from './materials.js'; import { Sky, SKY, mixSky } from './sky.js';
class GradeEffect extends Effect {   // colour grade, cinematic lens and status tints in one pass
  constructor() { super('Grade', `uniform vec3 uLift, uGain; uniform float uSat, uHurt, uSick, uFade, uCold, uWarp, uT; 
float gh( vec2 p ){ return fract( sin( dot( p, vec2( 12.98, 78.23 ) ) ) * 43758.54 ); }
void mainUv( inout vec2 uv ){ if ( uWarp > 0. ) { vec2 q = uv - .5; float r = length( q ); uv += q * sin( r * 26. - uT * 5. ) * .012 * uWarp + vec2( sin( uv.y * 9. + uT * 2.1 ), cos( uv.x * 8. + uT * 1.7 ) ) * .006 * uWarp; } }
void mainImage( const in vec4 i, const in vec2 uv, out vec4 o ){ vec3 c = i.rgb * uGain + uLift; float l = dot( c, vec3( .2126, .7152, .0722 ) ); c = mix( vec3( l ), c, uSat ); c = mix( c, c * vec3( .86, .97, 1.13 ), uCold );
 vec2 q = uv - .5; float v = dot( q, q ); c = mix( c, c * vec3( 1.1, .34, .28 ), saturate( v * 3.2 * uHurt ) ); c = mix( c, l * vec3( .86, .98, .38 ), saturate( ( .12 + v * 2.4 ) * uSick ) ); c += ( gh( uv * 917. + uT ) - .5 ) * .012; o = vec4( c * ( 1. - uFade ), 1. ); }`, { blendFunction: BlendFunction.NORMAL, uniforms: new Map([['uLift', new THREE.Uniform(new THREE.Vector3())], ['uGain', new THREE.Uniform(new THREE.Vector3(1, 1, 1))], ['uSat', new THREE.Uniform(1.06)], ['uHurt', new THREE.Uniform(0)], ['uSick', new THREE.Uniform(0)], ['uFade', new THREE.Uniform(0)], ['uCold', new THREE.Uniform(0)], ['uWarp', new THREE.Uniform(0)], ['uT', new THREE.Uniform(0)]]) }); }
}
// Multisampled edges can extrapolate varyings and hand one invalid or absurdly bright texel to the bloom, which would then flood the frame: every lit material ends with this guard.
THREE.ShaderChunk.tonemapping_fragment = '{ float gs = dot( gl_FragColor.rgb, vec3( 1. ) ); if ( ! ( gs > -1. && gs < 1e5 ) ) gl_FragColor.rgb = vec3( .02 ); gl_FragColor.rgb = clamp( gl_FragColor.rgb, vec3( 0. ), vec3( 48. ) ); }\n' + THREE.ShaderChunk.tonemapping_fragment;
export class Engine {
  constructor(canvas, tier) {
    this.canvas = canvas; const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: tier === 'performance', powerPreference: 'high-performance', stencil: false }); this.gl = r.getContext(); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.outputColorSpace = THREE.SRGBColorSpace; r.info.autoReset = false;
    this.camera = new THREE.PerspectiveCamera(55, 1, .08, 1400); this.sky = new Sky(r); this.sun = new THREE.DirectionalLight(); this.sun.castShadow = true; this.sun.shadow.bias = -.00025; this.sun.shadow.normalBias = .035; this.focus = new THREE.Vector3(); this.scene = null; this.skyName = 'overcast'; this.scale = 1; this.fx = { hurt: 0, sick: 0, fade: 0, warp: 0 }; this.dofOn = 0; this.focusDist = 4; this.fps = 60; this.acc = 0; this.nf = 0; this.setTier(tier);
    addEventListener('resize', () => this.resize()); this.lost = false; canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); this.lost = true; this.onLost?.(); }); canvas.addEventListener('webglcontextrestored', () => { this.lost = false; this.onRestored?.(); });
  }
  setTier(n) { this.tierName = n; const t = this.T = TIERS[n]; const s = this.sun.shadow; if (s.map) { s.map.dispose(); s.map = null; } s.mapSize.set(t.shadow, t.shadow); const c = s.camera, S = t.cast; c.left = c.bottom = -S; c.right = c.top = S; c.near = 1; c.far = 170; c.updateProjectionMatrix(); this.scale = 1; this.buildPost(); this.resize(); }
  buildPost() {
    if (this.comp) { this.comp.dispose(); this.comp = null; } const t = this.T; this.grade = null; this.dof = null; this.aoPass = null;
    if (!t.bloom) { this.r.toneMapping = THREE.ACESFilmicToneMapping; return; }
    this.r.toneMapping = THREE.NoToneMapping; const c = this.comp = new EffectComposer(this.r, { frameBufferType: THREE.HalfFloatType, multisampling: Math.min(t.msaa, this.r.capabilities.maxSamples) }); const S = this.scene || new THREE.Scene(); this.rp = new RenderPass(S, this.camera); c.addPass(this.rp);
    if (t.ao) { const a = this.aoPass = new N8AOPostPass(S, this.camera, 8, 8); Object.assign(a.configuration, { aoRadius: .9, distanceFalloff: .8, intensity: 2.2, halfRes: !!t.aohalf, gammaCorrection: false, aoSamples: t.aohalf ? 8 : 12, denoiseSamples: 4, denoiseRadius: 8, color: new THREE.Color(.02, .025, .04) }); c.addPass(a); }
    this.grade = new GradeEffect(); const bloom = this.bloom = new BloomEffect({ intensity: .55, luminanceThreshold: .95, luminanceSmoothing: .3, mipmapBlur: true, radius: .62 }); const tm = new ToneMappingEffect({ mode: ToneMappingMode.ACES_FILMIC });
    if (t.dof) { this.dof = new DepthOfFieldEffect(this.camera, { focusDistance: 4, focusRange: 3, bokehScale: 3, resolutionScale: .5 }); this.dofPass = new EffectPass(this.camera, this.dof); this.dofPass.enabled = false; c.addPass(this.dofPass); }
    c.addPass(new EffectPass(this.camera, bloom, tm, this.grade, new VignetteEffect({ darkness: .42, offset: .28 })));
  }
  setScene(s) { this.scene = s; if (!this.sun.parent || this.sun.parent !== s) { s.add(this.sun, this.sun.target, this.sky.mesh); } if (this.comp) { this.rp.mainScene = s; if (this.aoPass) this.aoPass.scene = s; } this.setSky(this.skyName); }
  // the eye adapts to lamplight indoors
  room(inn, dt, cut) { const p = this.skyP; if (!p) return; const t = inn ? .80 / Math.max(1.05, p.lamp) : p.exp; const e = this.r.toneMappingExposure; this.r.toneMappingExposure = cut ? t : e + (t - e) * (1 - Math.exp(-dt * 2.6)); }
  setSky(n, b, k) { let p = typeof n === 'string' ? SKY[n] : n; if (typeof n === 'string') this.skyName = n; if (b) p = mixSky(p, SKY[b], k); this.skyP = p; this.sky.set(p, this.scene, this.sun); this.r.toneMappingExposure = p.exp; this.sky.bakeEnv(this.scene); U.uLamp.value.setRGB(1, .69, .42).multiplyScalar(1.6 * p.lamp); U.uLampIn.value = Math.max(1, 1.05 / p.lamp); U.uWinLit.value = p.lamp; U.uSkyIn.value = p.stars > .3 ? 0 : 1; }
  resize() { const w = innerWidth, h = innerHeight, d = Math.min(devicePixelRatio || 1, 2), pr = Math.min(d, this.T.pr) * this.scale; this.w = w; this.h = h; this.r.setPixelRatio(pr); this.r.setSize(w, h, false); this.canvas.style.width = w + 'px'; this.canvas.style.height = h + 'px'; if (this.comp) this.comp.setSize(w, h, false); this.camera.aspect = w / h; this.camera.updateProjectionMatrix(); this.onResize?.(w, h); }
  adapt(dt) { this.acc += dt; this.nf++; if (this.acc < 1.5) return; this.fps = this.nf / this.acc; this.acc = this.nf = 0; if (this.noAdapt) return; const lo = this.T.low || this.T.mesh === 'lo' ? 28 : 42; if (this.fps < lo && this.scale > .55) { this.scale = Math.max(.55, this.scale - .1); this.resize(); } else if (this.fps > lo + 16 && this.scale < 1) { this.scale = Math.min(1, this.scale + .05); this.resize(); } }
  render(dt, t = U.uTime.value) {
    if (this.lost || !this.scene) return; const f = this.focus, S = this.T.cast, tx = 2 * S / this.T.shadow, d = this.sky.sunDir; this.sky.u.t.value = t; U.uTime.value = t;
    // snap the shadow frustum to texels so shadows do not crawl
    const L = this._L ||= new THREE.Matrix4(), v = this._v ||= new THREE.Vector3(), up = this._up ||= new THREE.Vector3(0, 1, 0), o = this._o ||= new THREE.Vector3(); L.lookAt(o.set(0, 0, 0), v.copy(d).negate(), up); const Li = (this._Li ||= new THREE.Matrix4()).copy(L).invert(); v.copy(f).applyMatrix4(Li); v.x = Math.round(v.x / tx) * tx; v.y = Math.round(v.y / tx) * tx; v.applyMatrix4(L); this.sun.target.position.copy(v); this.sun.position.copy(v).addScaledVector(d, 80); this.sky.mesh.position.copy(this.camera.position);
    this.r.info.reset(); if (this.comp) { const g = this.grade.uniforms, x = this.fx; g.get('uHurt').value = x.hurt; g.get('uSick').value = x.sick; g.get('uFade').value = x.fade; g.get('uWarp').value = x.warp; g.get('uT').value = t % 100; g.get('uCold').value = this.skyP.stars > .3 ? .35 : .12; if (this.dof) { this.dofPass.enabled = this.dofOn > .01; const c = this.dof.cocMaterial; c.focusDistance = Math.max(.3, this.focusDist); c.focusRange = Math.max(1.1, this.focusDist * 1.5); this.dof.bokehScale = 2.4 * this.dofOn; } this.comp.render(dt); }
    else this.r.render(this.scene, this.camera);
  }
}
export function disposeTree(o, keep = new Set()) { o.traverse(m => { if (m.geometry && !keep.has(m.geometry)) m.geometry.dispose(); }); }
