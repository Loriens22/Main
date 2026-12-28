import * as THREE from 'three';
import { clamp, lerp } from '../../core/globals';
import { sway } from './seramap';
/** THE ONE SEA. A spectrum of waves is turned into a surface by Fourier's sum, twice: the long swell (LA metres to a tile) live at every step, the short chop (LB) and the ripples (LC) from loops worked out once at the start. Picture, boat, swimmer, buoys and beasts all read the very same numbers: nothing floats on a sea that is not drawn. */
export const N = 64, LA = 640, LB = 78, LC = 9.7, FB = 72, TB = 21, FC = 40, TC = 9, CHOP = 1.12; const g = 9;
type C2 = [Float64Array, Float64Array];
const REV = new Uint8Array(N), CO = new Float64Array(N / 2), SI = new Float64Array(N / 2); for (let i = 0; i < N; i++) { let r = 0; for (let b = 0; b < 6; b++) if (i >> b & 1) r |= 32 >> b; REV[i] = r; } for (let i = 0; i < N / 2; i++) { CO[i] = Math.cos(i / N * Math.PI * 2); SI[i] = Math.sin(i / N * Math.PI * 2); }
const lr = new Float64Array(N), li = new Float64Array(N);
/** both ways over a square of complex numbers, in place */
function fft([R, I]: C2) {
  for (let way = 0; way < 2; way++) for (let q = 0; q < N; q++) {
    const o = way ? q : q * N, st = way ? N : 1; for (let i = 0; i < N; i++) { const j = o + REV[i] * st; lr[i] = R[j]; li[i] = I[j]; }
    for (let s = 1, w = N / 2; s < N; s <<= 1, w >>= 1) for (let k = 0; k < N; k += s * 2) for (let j = 0, t = 0; j < s; j++, t += w) { const a = k + j, b = a + s, c = CO[t], d = SI[t], x = lr[b] * c - li[b] * d, y = lr[b] * d + li[b] * c; lr[b] = lr[a] - x; li[b] = li[a] - y; lr[a] += x; li[a] += y; }
    for (let i = 0; i < N; i++) { const j = o + i * st; R[j] = lr[i]; I[j] = li[i]; }
  }
}
interface Sheet { L: number; h0: Float64Array /* re,im of h(k) and of h(-k)* */; w: Float64Array; k: Float64Array }
const rnd = (s: number) => () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
/** wind sea after Pierson and Moskowitz with Hasselmann's spread, and one long old swell that comes from far away; T: the loop closes after so many seconds */
function sheet(L: number, seed: number, k0: number, k1: number, wind: number, dir: number, amp: number, T = 0, old = 0): Sheet {
  const r = rnd(seed), h0 = new Float64Array(N * N * 4), w = new Float64Array(N * N), k = new Float64Array(N * N * 2), dk = 2 * Math.PI / L, ga = () => Math.sqrt(-2 * Math.log(1 - r() * .999999)) * Math.cos(6.28318 * r()); const re = new Float64Array(N * N), im = new Float64Array(N * N), wp = .86 * g / wind;
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const n = i < N / 2 ? i : i - N, m = j < N / 2 ? j : j - N, x = n * dk, y = m * dk, K = Math.hypot(x, y), o = j * N + i; k[o * 2] = x; k[o * 2 + 1] = y; const a = ga(), b = ga(); if (K < k0 || K >= k1 || i === N / 2 || j === N / 2 || K === 0) continue; let W = Math.sqrt(g * K); const th = Math.atan2(y, x) - dir, S = .0081 * g * g / W ** 5 * Math.exp(-1.25 * (wp / W) ** 4), s = W < wp ? 5 : 5 * (W / wp) ** -1.4 + 1.2, c = Math.abs(Math.cos(th / 2)) ** (2 * s) * (.28 + .16 * Math.sqrt(s)); /* to waves per area of k: E(k) = S(w) D dw/dk / k */ let E = S * c * (g / (2 * W)) / K * dk * dk * amp * amp; if (old) { const d2 = Math.atan2(y, x) - dir - .62, q = (K - 2 * Math.PI / 215) / .0062; E += old * old * Math.exp(-q * q) * Math.abs(Math.cos(d2 / 2)) ** 60 * dk * dk * 900; } const A = Math.sqrt(E) / 2; re[o] = a * A; im[o] = b * A; if (T) W = Math.max(1, Math.round(W * T / 6.2831853)) * 6.2831853 / T; w[o] = W; }
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const o = j * N + i, q = ((N - j) % N) * N + (N - i) % N; h0[o * 4] = re[o]; h0[o * 4 + 1] = im[o]; h0[o * 4 + 2] = re[q]; h0[o * 4 + 3] = -im[q]; if (!w[o]) w[o] = w[q]; } return { L, h0, w, k };
}
const zz = (): C2 => [new Float64Array(N * N), new Float64Array(N * N)], F1 = zz(), F2 = zz(), F3 = zz();
/** the sheet at time t. F1 = height + i·shift x, F2 = shift z + i·crowding, F3 = slope x + i·slope z */
function turn(s: Sheet, t: number) {
  const { h0, w, k } = s, [ar, ai] = F1, [br, bi] = F2, [cr, ci] = F3; for (let o = 0; o < N * N; o++) {
    const W = w[o]; if (!W) { ar[o] = ai[o] = br[o] = bi[o] = cr[o] = ci[o] = 0; continue; } const c = Math.cos(W * t), d = Math.sin(W * t), a = h0[o * 4], b = h0[o * 4 + 1], e = h0[o * 4 + 2], f = h0[o * 4 + 3], hr = a * c + b * d + e * c - f * d, hi = b * c - a * d + f * c + e * d; /* travels along +k */ const x = k[o * 2], y = k[o * 2 + 1], K = Math.hypot(x, y) || 1, xr = -x / K * hi, xi = x / K * hr, zr = -y / K * hi, zi = y / K * hr; /* the shift i k/K h draws the water together under the crests: they grow sharp, the troughs wide */ const jr = hr * K, ji = hi * K;
    ar[o] = hr - xi; ai[o] = hi + xr; br[o] = zr - ji; bi[o] = zi + jr; const sxr = -x * hi, sxi = x * hr, szr = -y * hi, szi = y * hr; cr[o] = sxr - szi; ci[o] = sxi + szr;
  } fft(F1); fft(F2); fft(F3);
}
const b4 = (t: number, o: Float64Array) => { const a = 1 - t; o[0] = a * a * a / 6; o[1] = (3 * t * t * t - 6 * t * t + 4) / 6; o[2] = (3 * a * a * a - 6 * a * a + 4) / 6; o[3] = t * t * t / 6; }, wx = new Float64Array(4), wz = new Float64Array(4), out = new Float64Array(3);
export class Swell {
  private A = sheet(LA, 7, 0, 2 * Math.PI / 24, 13.5, 1.92, .92, 0, .34); /** h, dx, dz, crowding */ readonly a = new Float32Array(N * N * 4); /** slopes, foam that stays a while, a little of the crowding */ readonly a2 = new Float32Array(N * N * 4); readonly b: Float32Array; readonly c: Uint8Array; private b8: Uint8Array; private b2: Uint8Array; private kb = 1; private foam = new Float32Array(N * N); t = 0;
  ta: THREE.DataTexture; ta2: THREE.DataTexture; tb: THREE.Data3DTexture; tb2: THREE.Data3DTexture; tc: THREE.Data3DTexture; /** the sea's state: 0 calm … 1 as drawn … 1.6 a gale */ state = { value: 1 }; private due = 0;
  constructor() {
    const B = sheet(LB, 11, 2 * Math.PI / 24, 2 * Math.PI / 2.6, 9.5, 2.05, 1.0, TB), C = sheet(LC, 23, 2 * Math.PI / 2.6, 1e9, 6, 2.2, 1.3, TC), n = N * N; this.b = new Float32Array(n * FB * 3); const sl = new Float32Array(n * FB * 3); let mh = 0, ms = 0, mj = 0;
    for (let f = 0; f < FB; f++) { turn(B, f / FB * TB); for (let o = 0; o < n; o++) { const q = (f * n + o) * 3; this.b[q] = F1[0][o]; this.b[q + 1] = F1[1][o]; this.b[q + 2] = F2[0][o]; sl[q] = F3[0][o]; sl[q + 1] = F3[1][o]; sl[q + 2] = F2[1][o]; mh = Math.max(mh, Math.abs(this.b[q]), Math.abs(this.b[q + 1]), Math.abs(this.b[q + 2])); ms = Math.max(ms, Math.abs(sl[q]), Math.abs(sl[q + 1])); mj = Math.max(mj, Math.abs(sl[q + 2])); } }
    this.kb = mh; this.b8 = new Uint8Array(n * FB * 4); this.b2 = new Uint8Array(n * FB * 4); const e = (v: number, m: number) => Math.round((v / m * .5 + .5) * 255); for (let i = 0; i < n * FB; i++) { for (let k = 0; k < 3; k++) { this.b8[i * 4 + k] = e(this.b[i * 3 + k], mh); this.b[i * 3 + k] = (this.b8[i * 4 + k] / 255 * 2 - 1) * mh; } this.b8[i * 4 + 3] = 255; this.b2[i * 4] = e(sl[i * 3], ms); this.b2[i * 4 + 1] = e(sl[i * 3 + 1], ms); this.b2[i * 4 + 2] = e(sl[i * 3 + 2], mj); this.b2[i * 4 + 3] = 255; }
    this.c = new Uint8Array(n * FC * 2); const cs = new Float32Array(n * FC * 2); let mc = 0; for (let f = 0; f < FC; f++) { turn(C, f / FC * TC); for (let o = 0; o < n; o++) { const q = (f * n + o) * 2; cs[q] = F3[0][o]; cs[q + 1] = F3[1][o]; mc = Math.max(mc, Math.abs(cs[q]), Math.abs(cs[q + 1])); } } for (let i = 0; i < cs.length; i++) this.c[i] = e(cs[i], mc);
    const rp = (t: THREE.Texture) => { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t; }, d3 = (d: Uint8Array, f: number, fm: THREE.PixelFormat) => { const t = new THREE.Data3DTexture(d, N, N, f); t.format = fm; t.type = THREE.UnsignedByteType; t.wrapR = THREE.RepeatWrapping; t.unpackAlignment = 1; rp(t); return t; };
    this.ta = rp(new THREE.DataTexture(this.a, N, N, THREE.RGBAFormat, THREE.FloatType)) as THREE.DataTexture; this.ta2 = rp(new THREE.DataTexture(this.a2, N, N, THREE.RGBAFormat, THREE.FloatType)) as THREE.DataTexture; this.tb = d3(this.b8, FB, THREE.RGBAFormat); this.tb2 = d3(this.b2, FB, THREE.RGBAFormat); this.tc = d3(this.c, FC, THREE.RGFormat); this.tb2.minFilter = this.tc.minFilter = THREE.LinearFilter;
    this.uni = { sA: { value: this.ta }, sA2: { value: this.ta2 }, sB: { value: this.tb }, sB2: { value: this.tb2 }, sC: { value: this.tc }, uSt: this.state, uKb: { value: new THREE.Vector4(mh, ms, mj, mc) }, uTs: this.time }; this.step(0, true);
  }
  uni: Record<string, THREE.IUniform>; private time = { value: 0 };
  /** thirty times a second is plenty for waves longer than twenty-four metres */
  step(dt: number, now = false) {
    this.t += dt; this.time.value = this.t; this.due -= dt; if (this.due > 0 && !now) return; const el = now ? 0 : 1 / 30 - this.due; this.due = 1 / 30; turn(this.A, this.t); const a = this.a, b = this.a2, st = this.state.value, k = Math.exp(-el * .32); for (let o = 0; o < N * N; o++) { const q = o * 4, J = F2[1][o]; a[q] = F1[0][o]; a[q + 1] = F1[1][o]; a[q + 2] = F2[0][o]; a[q + 3] = J; b[q] = F3[0][o]; b[q + 1] = F3[1][o]; const f = this.foam[o] = Math.max(this.foam[o] * k, clamp((J * CHOP * st - .22) * 3.2)); b[q + 2] = f; b[q + 3] = 0; } this.ta.needsUpdate = this.ta2.needsUpdate = true;
  }
  /** height and sideways shift that belong to the point (x, z) of the sea at rest */
  private raw(x: number, z: number, o: Float64Array, fine: boolean) {
    const s = sway(x, z) * this.state.value; let h = 0, dx = 0, dz = 0; { const u = x / LA * N - .5, v = z / LA * N - .5, i = Math.floor(u), j = Math.floor(v); b4(u - i, wx); b4(v - j, wz); for (let b = 0; b < 4; b++) for (let a = 0; a < 4; a++) { const w = wx[a] * wz[b], q = (((j + b - 1) & 63) * N + ((i + a - 1) & 63)) * 4; h += this.a[q] * w; dx += this.a[q + 1] * w; dz += this.a[q + 2] * w; } h *= s; dx *= s; dz *= s; }
    if (fine) { const s2 = lerp(.34, 1, clamp(s)) * Math.min(1.2, .5 + .5 * this.state.value), F = ((this.t / TB) % 1) * FB - .5, f0 = Math.floor(F), ft = F - f0, u = x / LB * N - .5, v = z / LB * N - .5, i = Math.floor(u), j = Math.floor(v), a = u - i, b = v - j; let H = 0, X = 0, Z = 0; for (let k = 0; k < 8; k++) { const w = (k & 1 ? a : 1 - a) * (k & 2 ? b : 1 - b) * (k & 4 ? ft : 1 - ft), q = ((((f0 + (k >> 2) + FB) % FB) * N + ((j + (k >> 1 & 1)) & 63)) * N + ((i + (k & 1)) & 63)) * 3; H += this.b[q] * w; X += this.b[q + 1] * w; Z += this.b[q + 2] * w; } h += H * s2; dx += X * s2; dz += Z * s2; }
    o[0] = h; o[1] = dx * CHOP; o[2] = dz * CHOP;
  }
  /** height of the water over (x, z): the point that has been shifted there is looked for. The boat need not feel every ripple: fine = false */
  height(x: number, z: number, fine = true) { let X = x, Z = z; for (let i = 0; i < 3; i++) { this.raw(X, Z, out, fine); X = x - out[1]; Z = z - out[2]; } this.raw(X, Z, out, fine); return out[0]; }
  /** and which way it leans and moves there */
  normal(x: number, z: number, e: number, o: THREE.Vector3) { const h = this.height(x, z), a = this.height(x + e, z), b = this.height(x, z + e); return o.set((h - a) / e, 1, (h - b) / e).normalize(); }
  dispose() { [this.ta, this.ta2, this.tb, this.tb2, this.tc].forEach(t => t.dispose()); }
}
/** the same sea for the shader. shift(p): what is added to the resting point p; needs sway() */
export const SWELL = `precision highp sampler3D;uniform sampler2D sA,sA2;uniform sampler3D sB,sB2,sC;uniform float uSt,uTs;uniform vec4 uKb;
vec4 cub(sampler2D t,vec2 u){u=u*${N}.-.5;vec2 i=floor(u),f=u-i,g=1.-f;vec2 w0=g*g*g/6.,w3=f*f*f/6.,w1=(3.*f*f*f-6.*f*f+4.)/6.,w2=1.-w0-w1-w3,a=w0+w1,b=w2+w3,p=(i-1.+w1/a+.5)/${N}.,q=(i+1.+w3/b+.5)/${N}.;return(texture(t,vec2(p.x,p.y))*a.x+texture(t,vec2(q.x,p.y))*b.x)*a.y+(texture(t,vec2(p.x,q.y))*a.x+texture(t,vec2(q.x,q.y))*b.x)*b.y;}
vec3 shift(vec2 p,out float s){s=sway(p)*uSt;vec4 a=cub(sA,p/${LA}.);float s2=mix(.34,1.,clamp(s,0.,1.))*min(1.2,.5+.5*uSt);vec3 b=(texture(sB,vec3(p/${LB}.,uTs/${TB}.)).rgb*2.-1.)*uKb.x;vec3 r=a.xyz*s+b*s2;return vec3(r.y*${CHOP},r.x,r.z*${CHOP});}`;
