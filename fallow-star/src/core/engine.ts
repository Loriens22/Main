import * as THREE from 'three';
import { Post, DEPTH } from './post';
import { mirror } from './mirror';
import { Warm } from './warm';
import { G, settings, profile, clamp, damp } from './globals';
/** Renderer, two-layer scene (far = astronomy, near = metres around the camera) and a floating origin.
 *  Everything local lives under `world`, whose offset keeps the camera within a few km of the float origin. */
/* the shadow lookup steps away from the surface by a texel or two, more the flatter the light lies on it: no combed edges on round hulls */
{ const a = 'shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );', C = THREE.ShaderChunk as any; if (!C.shadowmap_vertex.includes(a)) console.warn('shadow chunk changed'); C.shadowmap_vertex = C.shadowmap_vertex.replace(a, '{ vec3 sd_=normalize(vec3(directionalShadowMatrix[i][0][2],directionalShadowMatrix[i][1][2],directionalShadowMatrix[i][2][2]));float cs_=dot(sd_,shadowWorldNormal);shadowWorldPosition=worldPosition+vec4(shadowWorldNormal*directionalLightShadows[i].shadowNormalBias*(.12+1.0*sqrt(max(0.,1.-cs_*cs_))),0.); }'); }
/* and is filtered with a smooth 5x5 tent (nine hardware taps) in place of a turning five point disk, which left grain and steps */
/* lamps with a soft falloff (helmet, headlamps) are wide sources: close by they do not grow without end, so the wearer's own hands are not burnt out */
{ const C = THREE.ShaderChunk as any, a = 'max( pow( lightDistance, decayExponent ), 0.01 )'; if (!C.lights_pars_begin.includes(a)) console.warn('light falloff changed'); C.lights_pars_begin = C.lights_pars_begin.replace(a, 'max( pow( lightDistance, decayExponent ), decayExponent < 1.7 ? 2.4 : 0.01 )'); }
/* what lies beyond the far end of the shadow's box is not in shadow: with the depths reversed that end is nought (else a dark square travels over the ground under everything that comes down) */
{ const C = THREE.ShaderChunk as any, a = 'bool frustumTest = inFrustum && shadowCoord.z <= 1.0;'; if (!C.shadowmap_pars_fragment.includes(a)) console.warn('shadow box changed'); C.shadowmap_pars_fragment = C.shadowmap_pars_fragment.replaceAll(a, 'bool frustumTest = inFrustum && shadowCoord.z <= 1.0 && shadowCoord.z >= 0.0;'); }
{ const C = THREE.ShaderChunk as any, re = /vec2 radius = shadowRadius \* texelSize;[\s\S]*?\) \* 0\.2;/; if (!re.test(C.shadowmap_pars_fragment)) console.warn('shadow filter changed'); C.shadowmap_pars_fragment = C.shadowmap_pars_fragment.replace(re, `vec2 uv_=shadowCoord.xy*shadowMapSize,b_=floor(uv_+.5),f_=uv_+.5-b_;b_-=.5;float z_=shadowCoord.z;
vec2 w0=4.-3.*f_,w1=vec2(7.),w2=1.+3.*f_,o0=(3.-2.*f_)/w0-2.,o1=(3.+f_)/w1,o2=f_/w2+2.;
#define SH_(X,Y) texture(shadowMap,vec3((b_+vec2(X,Y))*texelSize,z_))
shadow=(w0.y*(w0.x*SH_(o0.x,o0.y)+w1.x*SH_(o1.x,o0.y)+w2.x*SH_(o2.x,o0.y))+w1.y*(w0.x*SH_(o0.x,o1.y)+w1.x*SH_(o1.x,o1.y)+w2.x*SH_(o2.x,o1.y))+w2.y*(w0.x*SH_(o0.x,o2.y)+w1.x*SH_(o1.x,o2.y)+w2.x*SH_(o2.x,o2.y)))/144.;
#undef SH_
`); }
export class Engine {
  r: THREE.WebGLRenderer; /** sees to it that no picture ever waits for a program */ warm: Warm; post: Post; near = new THREE.Scene(); far = new THREE.Scene(); world = new THREE.Group(); cam = new THREE.PerspectiveCamera(68, 1, .05, 1.3e6); farCam = new THREE.PerspectiveCamera(68, 1, .01, 1e5); shift = new THREE.Vector3(); camW = new THREE.Vector3(); sun = new THREE.DirectionalLight(0xffffff, 1); fill = new THREE.HemisphereLight(0xffffff, 0x444444, 0); spot = new THREE.SpotLight(0xfff2dc, 0, 90, .5, .55, 1.4); spot2 = new THREE.SpotLight(0xfff2dc, 0, 110, .55, .6, 1.3); pts: THREE.PointLight[] = []; farOn = false; w = 1; h = 1; dyn = 1; ft = 16; fps = 60; frames = 0; time = 0; shadowFocus = new THREE.Vector3(); shadowOn = true; shadowScale = 1; last = 0; paused = false; onFrame: (dt: number) => void = () => { }; env: THREE.Texture | null = null; spotTarget = new THREE.Object3D(); fovMul = 1; private sdir = new THREE.Vector3(); lampPos: { p: THREE.Vector3; c: number; i: number; d: number }[] = []; stats = { calls: 0, tris: 0 };
  constructor(public canvas: HTMLCanvasElement) {
    const q = new URLSearchParams(location.search); const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance', reversedDepthBuffer: !q.has('norev'), stencil: false, alpha: false } as any); DEPTH.rev = !!(r.capabilities as any).reversedDepthBuffer; r.toneMapping = THREE.NoToneMapping; r.outputColorSpace = THREE.LinearSRGBColorSpace; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.autoClear = false; r.info.autoReset = false; this.warm = new Warm(r); this.post = new Post(r);
    this.near.add(this.world); this.sun.castShadow = true; this.near.add(this.sun, this.sun.target, this.fill, this.spot, this.spot2, this.spotTarget); this.spot.target = this.spotTarget; this.spot2.target = this.spotTarget; for (let i = 0; i < 3; i++) { const p = new THREE.PointLight(0xffd9a0, 0, 18, 1.8); this.pts.push(p); this.near.add(p); } this.quality(); addEventListener('resize', () => this.resize()); this.resize();
  }
  quality() { const p = profile(), s = this.sun.shadow; const sz = settings.shadow === 'auto' ? p.shadow : settings.shadow === 'off' ? 0 : +settings.shadow; this.shadowOn = sz > 0; this.sun.castShadow = this.shadowOn; if (sz && s.mapSize.x !== sz) { s.mapSize.set(sz, sz); s.map?.dispose(); s.map = null as any; } s.bias = -.00022; s.normalBias = .05; s.radius = 1.6; }
  resize() { const p = profile(), pr = Math.min(devicePixelRatio || 1, settings.quality === 'cinematic' ? 2 : settings.quality === 'performance' ? 1.6 : 1.5); const w = innerWidth, h = innerHeight, s = p.scale * settings.scale * this.dyn * pr; this.w = Math.max(320, Math.round(w * s)); this.h = Math.max(180, Math.round(h * s)); G.uPx.value = 2 / this.h; this.r.setPixelRatio(1); this.r.setSize(this.w, this.h, false); this.post.resize(this.w, this.h); this.cam.aspect = this.farCam.aspect = w / h; }
  start() { const f = (t: number) => { requestAnimationFrame(f); if (settings.fpsCap && t - this.last < 1000 / settings.fpsCap - 1.5) return; const dt = Math.min(.1, (t - this.last) / 1000 || .016); this.ft = this.ft * .93 + (t - this.last) * .07; this.last = t; this.fps = 1000 / this.ft; this.tick(dt); }; requestAnimationFrame(f); }
  tick(dt: number) { this.frames++; this.time += dt; G.uTime.value = this.time; if (settings.adaptive && this.frames % 90 === 0 && !document.hidden) { const target = settings.fpsCap || 60, f = this.fps; let d = this.dyn; if (f < target * .62) d -= .12; else if (f < target * .82) d -= .06; else if (f > target * .97 && d < 1) d += .05; d = clamp(d, .5, 1); if (Math.abs(d - this.dyn) > .01) { this.dyn = d; this.resize(); } } this.onFrame(dt); }
  /** choose a snapped origin so GPU floats stay precise far from the frame origin */
  rebase(p: THREE.Vector3) { const S = 2048, f = (v: number) => Math.abs(v) < 9000 ? 0 : Math.round(v / S) * S; this.shift.set(f(p.x), f(p.y), f(p.z)); this.world.position.copy(this.shift).negate(); this.world.updateMatrixWorld(true); G.uOrg.value.copy(this.shift); }
  /** p, q in frame coordinates */
  setCam(p: THREE.Vector3, q: THREE.Quaternion) { this.camW.copy(p); this.cam.position.copy(p).sub(this.shift); this.cam.quaternion.copy(q); }
  lights(sunDir: THREE.Vector3, col: THREE.Color, focus: THREE.Vector3) {
    this.sdir.copy(sunDir); const R = profile().shadowRange * this.shadowScale, s = this.sun; s.color.copy(col); const m = Math.max(col.r, col.g, col.b, 1e-6); s.color.multiplyScalar(1 / m); s.intensity = m * Math.PI; const c = s.shadow.camera; if (c.right !== R) { c.left = c.bottom = -R; c.right = c.top = R; c.near = 1; c.far = 700; c.updateProjectionMatrix(); }
    const tx = 2 * R / s.shadow.mapSize.x; s.shadow.normalBias = tx * 2.2; /* a finer map needs less slack; too much of it lets the sun creep in under floors and along the foot of walls */ s.shadow.bias = -.00022 * Math.min(1, this.shadowScale); const up = Math.abs(sunDir.y) > .98 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0), z = sunDir.clone(), x = up.clone().cross(z).normalize(), y = z.clone().cross(x); const f = focus.clone().sub(this.shift); const a = Math.round(f.dot(x) / tx) * tx, b = Math.round(f.dot(y) / tx) * tx, d = f.dot(z); f.set(0, 0, 0).addScaledVector(x, a).addScaledVector(y, b).addScaledVector(z, d); s.target.position.copy(f); s.position.copy(f).addScaledVector(z, 320); s.target.updateMatrixWorld(); s.updateMatrixWorld();
    /* it counts as casting a shadow by night too, or every program in the world would have to be made anew at dusk; only the drawing of the shadow stops */ s.castShadow = this.shadowOn; s.shadow.autoUpdate = m > .004;
  }
  lamps(near: THREE.Vector3) { const L = this.lampPos.map(l => ({ l, d: l.p.distanceTo(near) })).filter(e => e.l.i > 0 && e.d < Math.max(80, e.l.d)).sort((a, b) => a.d - b.d); this.pts.forEach((p, i) => { const e = L[i]; if (e) { p.position.copy(e.l.p).sub(this.shift); p.color.setHex(e.l.c); p.intensity = e.l.i; p.distance = e.l.d; } else p.intensity = 0; }); }
  /** small pictures that the big one needs (a mirror), drawn just before it */ before: ((r: THREE.WebGLRenderer, c: THREE.PerspectiveCamera) => void) | null = null;
  /** another place altogether, drawn instead of the usual two layers (the deep) */
  alt: THREE.Scene | null = null; /** once, right after the next picture, while it can still be read */ after: (() => void) | null = null;
  render(dt: number) {
    const r = this.r, c = this.cam; r.info.reset(); const fov = settings.fov * this.fovMul; c.fov = innerHeight > innerWidth ? Math.min(92, fov * 1.22) : fov; c.updateProjectionMatrix(); c.updateMatrixWorld(); this.before?.(r, c); r.setRenderTarget(this.post.main); r.setClearColor(0, 1); r.clear(true, true, false);
    const W = this.warm; if (this.alt) { W.begin(this.alt, c); r.render(this.alt, c); W.end(); this.stats.calls = r.info.render.calls; this.stats.tris = r.info.render.triangles; this.post.render(c, dt, null); const f = this.after; this.after = null; f?.(); return; }
    if (this.farOn) { const f = this.farCam; f.fov = c.fov; f.quaternion.copy(c.quaternion); f.position.set(0, 0, 0); f.updateProjectionMatrix(); f.updateMatrixWorld(); W.begin(this.far, f); r.render(this.far, f); r.setRenderTarget(this.post.main); r.clearDepth(); }
    if (mirror.k.value && !mirror.org.equals(G.uOrg.value)) { /* the numbers of places have moved since that picture */ const d = G.uOrg.value.clone().sub(mirror.org); mirror.vp.value.multiply(new THREE.Matrix4().makeTranslation(d.x, d.y, d.z)); mirror.org.copy(G.uOrg.value); }
    this.cull(); W.begin(this.near, c); r.render(this.near, c); W.end(); this.stats.calls = r.info.render.calls; this.stats.tris = r.info.render.triangles; let ss: THREE.Vector3 | null = null; const v = this.sdir.clone().multiplyScalar(1000).add(c.position).project(c); const fd = new THREE.Vector3(0, 0, -1).applyQuaternion(c.quaternion).dot(this.sdir); if (fd > 0 && Math.abs(v.x) < 1.4 && Math.abs(v.y) < 1.4) ss = new THREE.Vector3(v.x, v.y, clamp((1.4 - Math.max(Math.abs(v.x), Math.abs(v.y))) * 2)); this.post.render(c, dt, ss); { const f = this.after; this.after = null; f?.(); }
  }
  /** Leaves out whatever would cover less than a couple of pixels, from the picture and the shadow map alike. `userData.cut` on a group makes the test stricter for everything in it (furniture seen from the yard) */
  private cullN = 0; private cullAt = new THREE.Vector3(1e9, 0, 0); private cc = new THREE.Vector3();
  /** something has just been shown or hidden: sort the scene again before the next picture, not some frames later */
  recull() { this.cullN = 0; }
  private cull() {
    const c = this.cam, at = c.position; if (--this.cullN > 0 && at.distanceToSquared(this.cullAt) < 9) return; this.cullN = 14; this.cullAt.copy(at); const cut = .0019 / profile().view * Math.max(.2, this.fovMul), R = profile().shadowRange * this.shadowScale * 2.2, p = this.cc;
    const walk = (o: THREE.Object3D, k: number) => {
      if (!o.visible) return; const u = o.userData; if (u.cut) k *= u.cut; const m = o as THREE.Mesh;
      if (m.isMesh && m.frustumCulled && !(m as any).isInstancedMesh && !u.keep) { const G = m.geometry; if (!G.boundingSphere) G.computeBoundingSphere(); const s = G.boundingSphere!, d = p.copy(s.center).applyMatrix4(m.matrixWorld).distanceTo(at), r = s.radius * m.matrixWorld.getMaxScaleOnAxis(), q = r / Math.max(.05, d); m.layers.mask = q < cut * k ? 0 : 1; if (u.cs === undefined) u.cs = m.castShadow; if (u.cs) m.castShadow = q > cut * k * 2.2 && d < R + r; }
      const L = o.children; for (let i = 0; i < L.length; i++) walk(L[i], k);
    }; walk(this.near, 1);
  }
  shot() { return this.canvas.toDataURL('image/jpeg', .8); }
}
export const dampv = (a: THREE.Vector3, b: THREE.Vector3, k: number, dt: number) => { a.x = damp(a.x, b.x, k, dt); a.y = damp(a.y, b.y, k, dt); a.z = damp(a.z, b.z, k, dt); return a; };
