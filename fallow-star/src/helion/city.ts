import * as THREE from 'three';
import { G, clamp, damp, settings, smooth } from '../core/globals';
import { model } from '../core/assets';
import type { Space } from '../core/physics';
import { type Ark, boughAt, girdleAt } from './ark';
import { Lots, bits, type Bit } from './lots';
import { mega } from './mega';
import { bld } from './bld';
import { installSigns } from './signs';
import BLOCKS from './blocks.json';
import STREET from './street.json';
import STATION from './station.json';
import { PLACES } from './places';
import { STATIONS } from './rail';
/** The city on the two bands: which house stands where, streets, gardens, trees, and which of it is solid at the moment. Everything is laid out from fixed numbers, so the same house stands at the same place on every visit. */
const R_ = Math.PI / 180, NAMES = Object.keys(BLOCKS), KIND = Object.fromEntries(NAMES.map((n, i) => [n, i])) as Record<string, number>, TALL = [240, 210, 262, 178, 334, 38, 60, 220, 30, 136, 46, 286, 54, 46, 316, 14, 48, 76];
type Loaded = Awaited<ReturnType<typeof model>>;
type T5 = [number, number, number, number, number, number];
const hash = (a: number, b = 0) => { let h = Math.imul(a + 71, 374761393) ^ Math.imul(b + 13, 668265263); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
/** quarters of the main band: from, to (sectors of 1.2 degrees), what is built there, what the middle strip is */
export const QUARTERS = [
  { id: 'arrival', name: 'Arrival Commons', a: -6, b: 9, k: 'round office sails park resi dome hexter glass', m: [2, 0, 3] }, { id: 'exchange', name: 'Orbital Exchange', a: 36, b: 64, k: 'twins hextwin spire glass blade braid check twins glass office', m: [2, 0, 2] },
  { id: 'canal', name: 'Canal Gardens', a: 86, b: 114, k: 'terr round resi park glass terr spiral office rib', m: [1] }, { id: 'helix', name: 'Helix Central', a: 139, b: 161, k: 'sails spiral hexter blade glass twins park rib', m: [0, 2] },
  { id: 'homes', name: 'Residential Arc', a: 186, b: 214, k: 'resi terr check park resi round terr office resi', m: [0, 3, 0] }, { id: 'civic', name: 'Civic and Energy Quarter', a: 236, b: 264, k: 'dome office tech hextwin rib park braid office', m: [2, 0] }];
const BETWEEN = 'resi office glass terr check park twins tech blade resi round office braid hexter spiral hextwin park spire'.split(' ');
export const wrap = (s: number) => ((s % 300) + 300) % 300, quarterAt = (s: number) => QUARTERS.find(q => { const d = wrap(s - q.a); return d <= q.b - q.a; });
export interface Plot { /** 0 girdle, 1 bough */ w: 0 | 1; s: number; n: number; k: number; m: THREE.Matrix4; /** turned half round */ half: boolean }
/** what is not built on: sectors with something of their own */
const FREE = new Set<string>();
export class City {
  ready = false; plots: Plot[] = []; lots: Lots[] = []; private p: Promise<void> | null = null; group = new THREE.Group(); private trees: { m: THREE.Matrix4; k: number; x: number; y: number; z: number }[][] = []; private grove: { im: THREE.InstancedMesh[][] }[] = []; private near: { m: THREE.Matrix4; k: number; x: number; y: number; z: number }[] = []; /** street lamps by rows: matrices of the pools of light at their feet, and where the lamp itself hangs */ private lampsR: { m: THREE.Matrix4; p: THREE.Vector3 }[][] = []; private pools!: THREE.InstancedMesh; private nearL: { m: THREE.Matrix4; p: THREE.Vector3 }[] = []; /** lamps under a roof near a place */ inner: (p: THREE.Vector3) => THREE.Vector3[] = () => []; /** the nearest of them as real lights, places in the axes of the city */ bulbs: { p: THREE.Vector3; at: THREE.Vector3; c: number; i: number; d: number; trip: boolean }[] = []; private last = new THREE.Vector3(1e9, 0, 0); private cols: { id: string; c: THREE.Vector3; r: number; m: THREE.Mesh[]; at: THREE.Matrix4 }[] = []; private solid = new Set<string>(); private rows: number[][] = [];
  /** hour of the city's day, 0..24; hold: kept there by the console or the settings */ hour = 11; hold: number | null = null;
  constructor(private ark: Ark, public space: Space) { ark.city.add(this.group); }
  load() { return this.p ||= this.build().catch(e => { this.p = null; throw e; }); }
  private async build() {
    installSigns();
    const [B, S, T, Z] = await Promise.all(['hel_blocks', 'hel_street', 'hel_trees', 'hel_station'].map(n => model(n, { shadow: true }))) as Loaded[]; const g = this.group, b = (M: Loaded, n: string) => bits(M.nodes[n]);
    const colOf = (M: Loaded, n: string) => M.cols.filter(c => (c.name + (c.parent?.name || '')).startsWith('COL_' + n)); const add = (l: Lots) => { g.add(l.group); this.lots.push(l); return l; };
    this.lay(); const by: Plot[][] = NAMES.map(() => []); for (const p of this.plots) by[p.k].push(p);
    NAMES.forEach((nm, k) => { const id = 'B' + String(k).padStart(2, '0'), h = TALL[k]; if (!by[k].length) return; add(new Lots([b(B, id + '_0'), b(B, id + '_1'), b(B, id + '_2')], by[k].map(p => p.m), [250, 1150, Infinity], Math.hypot(66, h / 2), { shadow: 1, lift: h / 2, keep: 190 })); const m = colOf(B, id); for (const p of by[k]) this.col(`b${p.w}.${p.s}.${p.n}`, p.m, 70, m); });
    /* streets of the main band, the middle strips, the viaduct */ const st: THREE.Matrix4[] = [], md: THREE.Matrix4[][] = [[], [], [], []], vi: THREE.Matrix4[] = [], vb: THREE.Matrix4[] = []; const cs = colOf(S, 'STR'), cm = [0, 1, 2, 3].map(i => colOf(S, 'MD' + i)), cv = colOf(S, 'VIA');
    for (let s = 0; s < 300; s++) { const m = girdleAt((s + .5) * 1.2 * R_); if (!FREE.has('st' + s)) { st.push(m); this.col('s' + s, m, 280, cs); } if (!FREE.has('md' + s)) { const k = this.mid(s); md[k].push(m); this.col('m' + s, m, 70, cm[k]); } if (!FREE.has('vi' + s)) { vi.push(m); this.col('v' + s, m, 60, cv); } }
    const three = (n: string) => [b(S, n + '_0'), b(S, n + '_1'), b(S, n + '_2')]; add(new Lots(three('STR'), st, [230, 1200, Infinity], 285, { shadow: 0, keep: 60 })); for (let k = 0; k < 4; k++) add(new Lots(three('MD' + k), md[k], [230, 1000, Infinity], 66, { shadow: 0, keep: 120 })); add(new Lots(three('VIA'), vi, [260, 1500, Infinity], 52, { shadow: 1, lift: 10, keep: 150 }));
    /* the round stalls of the squares: hundreds of small wares, so they come in full only when somebody stands before them */ { const L: THREE.Matrix4[][] = [[], [], [], []], one = new THREE.Vector3(1, 1, 1); for (let s = 0; s < 300; s++) if (!FREE.has('md' + s)) { const m = girdleAt((s + .5) * 1.2 * R_); for (const [x, y, a, k] of (STREET as any)['MD' + this.mid(s)].k as number[][]) L[k].push(m.clone().multiply(new THREE.Matrix4().compose(new THREE.Vector3(x, 0, -y), new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), a), one))); } L.forEach((q, k) => add(new Lots(three('SK' + k), q, [34, 240, Infinity], 4.6, { shadow: 1, lift: 1.8, keep: 30 }))); }
    /* the stations: hall and platforms, one of three roofs, and the ends of the platforms from which no bridge leads anywhere yet */ const zt = (n: string) => [b(Z, n + '_0'), b(Z, n + '_1'), b(Z, n + '_2')], at = STATIONS.map(s => girdleAt((s.s + .5) * 1.2 * R_)); add(new Lots(zt('STB'), at, [240, 1100, Infinity], 60, { shadow: 1, lift: 8, keep: 150 })); at.forEach((m, i) => this.col('z' + i, m, 60, colOf(Z, 'STB')));
    for (const r of ['A', 'B', 'C'] as const) { const L = STATIONS.map((s, i) => ({ s, i })).filter(e => e.s.roof === r); add(new Lots(zt('RF' + r), L.map(e => at[e.i]), [240, 1100, Infinity], 56, { shadow: 1, lift: 22, keep: 150 })); for (const e of L) this.col('r' + e.i, at[e.i], 60, colOf(Z, 'RF' + r)); }
    const cl: THREE.Matrix4[] = []; at.forEach((m, i) => { for (const side of [1, -1]) if (!OPEN_.has(STATIONS[i].id + side)) { const k = side > 0 ? m.clone().multiply(HALF) : m.clone(); cl.push(k); this.col('k' + i + side, k, 24, colOf(Z, 'CLO')); } }); add(new Lots(zt('CLO'), cl, [240, 700, 1200], 6, { shadow: 1, lift: 18 }));
    /* public buildings */ await Promise.all(PLACES.map(async p => { const K = await model(p.kit, { shadow: true }) as Loaded; this.kits.set(p.id, K); for (const n of p.parts) { add(new Lots([0, 1, 2].map(q => b(K, n + '_' + q)), [p.m], p.far, p.r, { shadow: 1, lift: p.lift, keep: 260 })); this.col('p' + p.id + n, p.m, p.r, colOf(K, n)); } }));
    void vb; this.plant(T); /* no strip of light at the foot of a wall that stands in its own shade */ g.traverse(o => { const m = (o as THREE.Mesh).material as THREE.Material; if (m && !m.transparent) m.shadowSide = THREE.DoubleSide; }); this.ready = true;
  }
  /** the models of the public buildings, by name */ kits = new Map<string, Loaded>();
  private col(id: string, at: THREE.Matrix4, r: number, m: THREE.Mesh[]) { if (m.length) this.cols.push({ id, c: new THREE.Vector3().setFromMatrixPosition(at), r, m, at }); }
  /** kind of the middle strip in a sector: long runs of one kind, so that a canal is a canal */
  mid(s: number) { const q = quarterAt(s); if (q) return q.m[Math.floor(wrap(s - q.a) / 3) % q.m.length]; const run = Math.floor(s / 6); return [0, 1, 0, 3, 1, 2][Math.floor(hash(run, 5) * 6)]; }
  /** street, middle strip and viaduct of a sector, for those who walk there */ laid(s: number) { const L: [string, number, boolean][] = []; if (!FREE.has('st' + s)) L.push(['STR', 0, false]); if (!FREE.has('md' + s)) L.push(['MD' + this.mid(s), 0, false]); if (!FREE.has('vi' + s)) L.push(['VIA', 0, false]); return L; }
  /** the sides of a station whose platform ends in a wall */ shut(id: string) { return [1, -1].filter(e => !OPEN_.has(id + e)); } kindOf(k: number) { return NAMES[k]; } quarter(s: number) { const q = quarterAt(s); return q ? QUARTERS.indexOf(q) : -1; }
  /** which block stands where */
  private lay() {
    let last: number[] = []; for (let s = 0; s < 300; s++) { const q = quarterAt(s), L = q ? q.k.split(' ') : BETWEEN, now: number[] = []; if (FREE.has('all' + s)) { last = []; continue; } [-200, -90, 90, 200].forEach((n, r) => { if (FREE.has(`b${s}.${n}`)) return; let k = 0; for (let t = 0; t < 9; t++) { k = KIND[L[Math.floor(hash(s * 7 + t * 131, n) * L.length)]]; if (!now.includes(k) && last[r] !== k) break; } now[r] = k; const m = girdleAt((s + .5) * 1.2 * R_, n); const half = (n > 0) !== (hash(s, n + 5) < .12); if (half) m.multiply(HALF); this.plots.push({ w: 0, s, n, k, m, half }); }); last = now; }
    const LB = 'glass terr hexter park blade office round resi spiral rib check braid'.split(' '); let l2: number[] = []; for (let s = 0; s < 150; s++) { const now: number[] = []; [-98, 98].forEach((n, r) => { if (FREE.has(`o${s}.${n}`)) return; let k = 0; for (let t = 0; t < 9; t++) { k = KIND[LB[Math.floor(hash(s * 11 + t * 97, n + 3) * LB.length)]]; if (!now.includes(k) && l2[r] !== k) break; } now[r] = k; const m = boughAt((180 + (s + .5) * 1.2) * R_, n); if (n > 0) m.multiply(HALF); this.plots.push({ w: 1, s, n, k, m, half: n > 0 }); }); l2 = now; }
  }
  /* ------------------------------------------------------------------ trees */
  private plant(T: Loaded) {
    const cap = settings.quality === 'performance' ? 700 : 1600; for (let k = 0; k < 5; k++) { const im = [0, 1].map(q => bits(T.nodes[`TR${k}_${q}`]).map((b: Bit) => { const m = new THREE.InstancedMesh(b.geo, b.mat, cap); m.count = 0; m.frustumCulled = false; m.castShadow = q === 0; m.receiveShadow = true; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); this.group.add(m); return m; })); this.grove.push({ im }); }
    this.trees = Array.from({ length: 450 }, () => []); const put = (row: number, at: THREE.Matrix4, L: T5[]) => { for (const [k, x, y, z, s, a] of L) { const m = new THREE.Matrix4().makeRotationY(a).scale(_s.set(s, s, s)).setPosition(x, z, -y).premultiply(at); this.trees[row].push({ m, k, x: m.elements[12], y: m.elements[13], z: m.elements[14] }); } };
    for (const p of this.plots) put(p.w ? 300 + p.s : p.s, p.m, (BLOCKS as any)[NAMES[p.k]].t); const X = STREET as any; for (let s = 0; s < 300; s++) { const m = girdleAt((s + .5) * 1.2 * R_); if (!FREE.has('st' + s)) put(s, m, X.STR.t); if (!FREE.has('md' + s)) put(s, m, X['MD' + this.mid(s)].t); } for (const q of STATIONS) put(q.s, girdleAt((q.s + .5) * 1.2 * R_), (STATION as any).STB.t); for (const p of PLACES) put(p.row, p.m, p.book.t as any);
    this.lampsR = Array.from({ length: 450 }, () => []); const hang = (row: number, at: THREE.Matrix4, L: number[][] | undefined, z0: number) => { for (const [x, y, z] of L || []) this.lampsR[row].push({ m: new THREE.Matrix4().setPosition(x, z0 + (Math.abs(y) > 250 ? .04 : 0) + .035, -y).premultiply(at), p: new THREE.Vector3(x, z, -y).applyMatrix4(at) }); };
    for (const p of this.plots) hang(p.w ? 300 + p.s : p.s, p.m, (BLOCKS as any)[NAMES[p.k]].l, .16); for (let s = 0; s < 300; s++) { const m = girdleAt((s + .5) * 1.2 * R_); if (!FREE.has('st' + s)) hang(s, m, X.STR.l, 0); if (!FREE.has('md' + s)) hang(s, m, X['MD' + this.mid(s)].l, 0); } for (const q of STATIONS) hang(q.s, girdleAt((q.s + .5) * 1.2 * R_), (STATION as any).STB.l, 0); for (const p of PLACES) hang(p.row, p.m, p.book.l as any, 0);
    const g = new THREE.PlaneGeometry(30, 30).rotateX(-Math.PI / 2); this.pools = new THREE.InstancedMesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -40, uniforms: { uK: { value: 0 } }, blending: THREE.CustomBlending, blendSrc: THREE.DstColorFactor, blendDst: THREE.OneFactor, vertexShader: 'varying vec3 q;void main(){vec4 p=modelMatrix*instanceMatrix*vec4(position,1.);q=vec3(position.xz,fract(dot(instanceMatrix[3].xyz,vec3(.37,.71,.53))));gl_Position=projectionMatrix*viewMatrix*p;}', fragmentShader: 'varying vec3 q;uniform float uK;void main(){float r=length(q.xy),f=pow(1.+r*r/23.,-1.6)*smoothstep(15.,8.,r);gl_FragColor=vec4(mix(vec3(1.,.80,.56),vec3(.92,.95,1.),step(.72,q.z))*f*uK,1.);}' }), 700); this.pools.frustumCulled = false; this.pools.renderOrder = -6; this.pools.count = 0; this.group.add(this.pools);
    for (let i = 0; i < 6; i++) this.bulbs.push({ p: new THREE.Vector3(), at: new THREE.Vector3(), c: 0xffd9a6, i: 0, d: 26, trip: true });
  }
  private groves(eye: THREE.Vector3, planes: THREE.Plane[], k: number) {
    const far = 330 * Math.min(1.3, k); if (this.last.distanceToSquared(eye) > 900) { this.last.copy(eye); this.near = []; const R2 = (far + 34) ** 2; for (let i = 0; i < 450; i++) { const L = this.trees[i]; if (!L.length) continue; const c = L[0]; if ((c.x - eye.x) ** 2 + (c.y - eye.y) ** 2 + (c.z - eye.z) ** 2 > (far + 640) ** 2) continue; for (const t of L) if ((t.x - eye.x) ** 2 + (t.y - eye.y) ** 2 + (t.z - eye.z) ** 2 < R2) this.near.push(t); }
      this.nearL = []; for (let i = 0; i < 450; i++) { const L = this.lampsR[i]; if (!L.length || L[0].p.distanceTo(eye) > 1100) continue; for (const l of L) if (l.p.distanceToSquared(eye) < 420 * 420) this.nearL.push(l); } }
    { const P = this.pools, K = mega.night.value; (P.material as THREE.ShaderMaterial).uniforms.uK.value = 20 * K; const on = K > .03; let j = 0; if (on) for (const l of this.nearL) { if (j >= 700) break; let out = false; for (const p of planes) if (p.distanceToPoint(l.p) < -18) { out = true; break; } if (!out) (P.instanceMatrix.array as Float32Array).set(l.m.elements, 16 * j++); } P.count = j; P.visible = j > 0; if (j) { P.instanceMatrix.clearUpdateRanges(); P.instanceMatrix.addUpdateRange(0, j * 16); P.instanceMatrix.needsUpdate = true; }
      /* the few real lights go to the nearest lamps: those of the street at night, those under a roof always */ const B = this.bulbs, L = (on ? this.nearL.map(l => ({ p: l.p, k: 32 * K, c: 0xffd9a6, d: l.p.distanceToSquared(eye) })) : []).concat(this.inner(eye).map(p => ({ p, k: 26, c: 0xfff3e4, d: p.distanceToSquared(eye) }))).sort((a, b) => a.d - b.d); B.forEach((b, i) => { const e = L[i]; b.i = e && e.d < 3600 ? e.k : 0; if (e) { b.at.copy(e.p); b.c = e.c; } }); }
    const n = this.grove.map(() => [0, 0]), f0 = 58 * Math.min(1.5, k); for (const t of this.near) { const d = Math.hypot(t.x - eye.x, t.y - eye.y, t.z - eye.z); if (d > far) continue; if (d > 40) { let out = false; for (const p of planes) if (p.normal.x * t.x + p.normal.y * t.y + p.normal.z * t.z + p.constant < -13) { out = true; break; } if (out) continue; } const q = d < f0 ? 0 : 1, G = this.grove[t.k].im[q], j = n[t.k][q]; if (!G.length || j >= G[0].instanceMatrix.count) continue; for (const m of G) (m.instanceMatrix.array as Float32Array).set(t.m.elements, j * 16); n[t.k][q]++; }
    this.grove.forEach((g, kk) => g.im.forEach((L, q) => { for (const m of L) { const c = n[kk][q]; m.count = c; m.visible = c > 0; if (c) { m.instanceMatrix.clearUpdateRanges(); m.instanceMatrix.addUpdateRange(0, c * 16); m.instanceMatrix.needsUpdate = true; } } }));
  }
  /* ------------------------------------------------------------------ what one can walk on */
  /** makes solid what lies near p, one piece a call (or all at once), and lets go what lies far behind */
  firm(p: THREE.Vector3, all = false) {
    const S = this.space; let best = null as null | (typeof this.cols)[0], bd = 1e9; for (const c of this.cols) { const d = Math.hypot(c.c.x - p.x, c.c.y - p.y, c.c.z - p.z) - c.r, has = this.solid.has(c.id); if (has) { if (d > 190) { S.remove(c.id); this.solid.delete(c.id); } } else if (d < 110) { if (all) this.set(c); else if (d < bd) { bd = d; best = c; } } } if (best) this.set(best);
  }
  private set(c: (typeof this.cols)[0]) { const L = c.m.map(m => { const q = new THREE.Mesh(m.geometry); q.matrixAutoUpdate = false; q.matrix.copy(c.at).multiply(m.matrix); return q; }); const g = new THREE.Group(); g.add(...L); this.space.root.add(g); this.space.addStatic(L, c.id); this.space.root.remove(g); this.solid.add(c.id); }
  /** is the ground under a place there already */
  has(p: THREE.Vector3) { return this.cols.every(c => c.c.distanceTo(p) - c.r > 25 || this.solid.has(c.id)); }
  /* ------------------------------------------------------------------ */
  /** strength of the day 0..1, night 0..1 and height of the city's sun follow the hour */
  time(t: number, dt: number) { const h = this.hold ?? settings.arkHour ?? ((t / 300 + 9) % 24); const d = ((h - this.hour + 36) % 24) - 12; this.hour = Math.abs(d) > 1 ? h : (this.hour + d * Math.min(1, dt * 2) + 24) % 24; const H = this.hour, day = smooth(5.2, 7.4, H) * (1 - smooth(18.6, 20.8, H)); this.day = day; mega.night.value = damp(mega.night.value, 1 - day, 3, dt); const N = mega.night.value; /* who is up, who is at work, who has gone to bed */ const eve = smooth(17, 19.5, H) * (1 - smooth(21.8, 24, H)), morn = smooth(5, 6.5, H) * (1 - smooth(7.5, 9, H)); bld.lit.value = .10 + .16 * day + .52 * eve + .30 * morn; mega.lit.value = .3 + .4 * N; G.uArkN.value = .30 * N; }
  day = 1; /** lowest at dawn and dusk */ get high() { return Math.sin(clamp((this.hour - 5) / 15, .06, .94) * Math.PI); } get turn() { return (this.hour - 12.5) / 7.5; }
  /** colour of the air and of the light above, by the hour. L: strength of the star's light outside */
  air(eye: THREE.Vector3, L: number) {
    const in_ = eye.length() < 4990, S = this.ark.shell.u; if (!in_) { S.uGlow.value.w = S.uDisc.value.w = 0; return; } const d = this.day, low = d * (1 - smooth(.18, .75, this.high)), H = G.uArkH.value, W = G.uArkS.value; const mix = (a: number, b: number, c: number) => (a * (1 - low) + b * low) * d * L + c;
    H.set(mix(.150, .235, .0150), mix(.228, .172, .0180), mix(.300, .150, .0290), 1.5e-4 + .9e-4 * d); W.setRGB(mix(.050, .20, 0), mix(.046, .115, 0), mix(.036, .045, 0)); S.uGlow.value.set(H.x * 1.12, H.y * 1.12, H.z * 1.12, .04 + .96 * d); S.uDisc.value.set(1.05, 1 - .28 * low, .92 - .5 * low, d * L * .3); S.uIns.value.setRGB(H.x * 1.25 + .004, H.y * 1.2 + .005, H.z * 1.15 + .008);
  }
  update(eye: THREE.Vector3, planes: THREE.Plane[], k: number, on: boolean) { this.group.visible = on && this.ready; if (!this.group.visible) return; let n = 0; for (const l of this.lots) { l.update(eye, planes, k); n += l.tris; } this.tris = n; this.groves(eye, planes, k); } tris = 0;
}
const HALF = new THREE.Matrix4().makeRotationY(Math.PI), _s = new THREE.Vector3();
/* the berth takes the whole of sector 1; its trees and blocks are left out. The great spokes come down in the others */
for (const x of ['all1', 'st1', 'md1']) FREE.add(x);
/* a station takes the place of the middle strip and of the viaduct */ for (const s of STATIONS) if (!s.w) { FREE.add('md' + s.s); FREE.add('vi' + s.s); }
/** platforms with a bridge at their side: station and side (1: towards the ships) */ const OPEN_ = new Set<string>(['arrival1']); for (const p of PLACES) for (const f of p.free) FREE.add(f);
for (const s of [62, 99, 100, 137, 174, 175, 212, 249, 250, 287, 24, 25]) { FREE.add(`b${s}.-90`); FREE.add(`b${s}.90`); FREE.add('md' + s); }
