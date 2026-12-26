import { part } from '../core/assets';
import * as THREE from 'three';
import { PIX } from './lod';
import { deepen } from './medium';
import { groundArrays } from '../core/terrain';
import { settings, profile } from '../core/globals';
import type { Realm } from './field';
import type { Mesh } from './mesher';
export interface RockLook { layers: string[]; /** metres one tile covers */ scale: number[]; tint?: [number, number, number][]; /** colour of light that some ground gives off itself, by layer */ glow?: string; view: number; /** where the finest pieces are wanted */ near?: number; }
interface Node { /** all its triangles, and a third of them */ fine?: THREE.BufferGeometry; thin?: THREE.BufferGeometry; k: string; l: number; x: number; y: number; z: number; s: number; st: 0 | 1 | 2 | 3; mesh: THREE.Mesh | null; void: boolean; things: Mesh['things']; seen: number; kids: Node[] | null; pr: number; /** how often it was given to somebody who did not bring it back */ lost?: number; }
/** The rock around the camera, cut into cubes: fine near by, coarse far away. The cubes are made in workers from the realm's function */
export class Rock {
  group = new THREE.Group(); mat: THREE.MeshStandardMaterial; private work: Worker[] = []; private busy: number[] = []; private roots = new Map<string, Node>(); private all = new Map<string, Node>(); private wait = new Map<number, Node>(); private wants: Node[] = []; private id = 0; private frame = 0; drawn: Node[] = []; private last: Node[] = []; low: number; top = 4; split = 2.35; made = 0; onThings: ((L: Node[]) => void) | null = null; private solo: any = null; dead = false; private sig = '';
  constructor(public realm: Realm, public look: RockLook, public workers = Math.max(1, Math.min(4, (navigator.hardwareConcurrency || 4) - 1))) {
    const p = profile(); this.low = p.msaa === 0 ? 1 : p.msaa === 2 ? 1 : 0; this.split = p.msaa === 0 ? 1.75 : 2.35; this.mat = this.material();
    try { for (let i = 0; i < workers; i++) this.hire(i); } catch (e) { console.warn('no workers, making rock here', e); this.work = []; }
  }
  private hand: number[][] = []; private out = 0;
  /** takes on a worker. One that never turned up (the server was busy) is sent for again, and what it had been given goes back on the pile: otherwise that piece of wall would be missing for good */
  private hire(i: number, n = 0) {
    const w = this.work[i] = new Worker(new URL('./mesh.worker.ts', import.meta.url), { type: 'module' }), mine: number[] = this.hand[i] = []; let here = false; this.busy[i] = 0;
    const back = (id: number) => { const q = this.wait.get(id); if (!q) return; this.wait.delete(id); q.lost = (q.lost || 0) + 1; if (q.lost < 9) q.st = 0; };
    w.onmessage = e => { here = true; const k = mine.indexOf(e.data.id); if (k >= 0) mine.splice(k, 1); this.busy[i]--; this.got(e.data); };
    w.onerror = e => { console.warn('rock worker', i, e.message || 'did not come'); if (this.dead || this.work[i] !== w) return; if (here) { /* it is well, but that piece was too much for it */ const id = mine.shift(); if (id !== undefined) { this.busy[i]--; back(id); } return; } w.terminate(); for (const id of mine.splice(0)) back(id); this.busy[i] = 99; if (n < 5) setTimeout(() => { if (!this.dead) this.hire(i, n + 1); }, 400 * 2 ** n); else if (++this.out >= this.workers) this.work = []; };
    w.postMessage({ realm: this.realm.id });
  }
  /** side of one cell at a level: .5, 1, 2, 4, 8 m; a cube has 32 of them along each side */
  static v = (l: number) => .5 * Math.pow(2, l);
  private material() {
    const L = this.look, NL = L.layers.length, two = NL > 8, ar = groundArrays(L.layers.map(n => n[0] === '=' ? n.slice(1) : 'd_' + n)); const m = new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, envMapIntensity: .0 });
    return deepen(m, { key: 'rock' + NL + (L.glow || '').length, son: 1, open: 'vAo.y', vertPars: `attribute vec4 aA,aB,aO${two ? ',aC,aD' : ''};varying vec4 vA,vB${two ? ',vC,vD' : ''};varying vec2 vAo;varying vec3 vRN;`, vert: `vA=aA;vB=aB;${two ? 'vC=aC;vD=aD;' : ''}vAo=aO.xy;vRN=normal;`, uniforms: { gA: { value: ar.a }, gP: { value: ar.p }, gS: { value: L.scale.map(s => 1 / s) }, gT: { value: Array.from({ length: NL }, (_, i) => new THREE.Vector3(...(L.tint?.[i] || [1, 1, 1]))) } },
      fragPars: `precision highp sampler2DArray;varying vec4 vA,vB${two ? ',vC,vD' : ''};varying vec2 vAo;varying vec3 vRN;uniform sampler2DArray gA,gP;uniform float gS[${NL}];uniform vec3 gT[${NL}];vec3 gN;vec4 gR;
        vec2 hx(vec2 p){return fract(sin(vec2(dot(p,vec2(127.1,311.7)),dot(p,vec2(269.5,183.3))))*43758.5453);}`,
      frag: `{vec3 N=normalize(vRN+1e-5),an=pow(abs(N),vec3(4.));an/=an.x+an.y+an.z;float dist=length(vDP-cameraPosition),far=smoothstep(9.,60.,dist);
        float w[${NL}];w[0]=vA.x;w[1]=vA.y;w[2]=vA.z;w[3]=vA.w;w[4]=vB.x;w[5]=vB.y;w[6]=vB.z;w[7]=vB.w;${two ? 'w[8]=vC.x;w[9]=vC.y;w[10]=vC.z;w[11]=vC.w;w[12]=vD.x;w[13]=vD.y;w[14]=vD.z;w[15]=vD.w;' : ''}vec3 C=vec3(0.),Q=vec3(0.);float R=0.,O=0.,S=0.,H=0.;
        for(int i=0;i<${NL};i++){if(w[i]<.03)continue;float s=gS[i];vec4 a=vec4(0.),p=vec4(0.);vec3 q=vec3(0.);
          if(an.y>.05){vec2 u=vDP.xz*s;vec4 a1=texture(gA,vec3(u,float(i))),p1=texture(gP,vec3(u,float(i)));if(far>0.){vec2 u2=mat2(.8,.6,-.6,.8)*u*.173;a1=mix(a1,texture(gA,vec3(u2,float(i))),far*.55);p1=mix(p1,texture(gP,vec3(u2,float(i))),far*.45);}a+=a1*an.y;p+=p1*an.y;vec2 t=p1.xy*2.-1.;q+=vec3(t.x,0.,-t.y)*an.y;}
          if(an.x>.05){vec2 u=vec2(vDP.z,-vDP.y)*s+.37;vec4 a1=texture(gA,vec3(u,float(i))),p1=texture(gP,vec3(u,float(i)));if(far>0.){vec2 u2=u*.173;a1=mix(a1,texture(gA,vec3(u2,float(i))),far*.55);p1=mix(p1,texture(gP,vec3(u2,float(i))),far*.45);}a+=a1*an.x;p+=p1*an.x;vec2 t=p1.xy*2.-1.;q+=vec3(0.,t.y,t.x)*an.x;}
          if(an.z>.05){vec2 u=vec2(vDP.x,-vDP.y)*s+.71;vec4 a1=texture(gA,vec3(u,float(i))),p1=texture(gP,vec3(u,float(i)));if(far>0.){vec2 u2=u*.173;a1=mix(a1,texture(gA,vec3(u2,float(i))),far*.55);p1=mix(p1,texture(gP,vec3(u2,float(i))),far*.45);}a+=a1*an.z;p+=p1*an.z;vec2 t=p1.xy*2.-1.;q+=vec3(t.x,t.y,0.)*an.z;}
          float k=w[i]*(.10+a.a*1.7);k=k*k*k;C+=a.rgb*gT[i]*k;Q+=q*k;R+=p.z*k;O+=p.w*k;H+=a.a*k;S+=k;}
        S=max(S,1e-6);C/=S;Q/=S;R/=S;O/=S;H/=S;float big=texture(gA,vec3(vDP.xz*.0061+vDP.y*.0043,0.)).a*.6+texture(gA,vec3(vDP.zx*.0019+.3+vDP.y*.0011,2.)).a*.6;diffuseColor.rgb=C*(.62+.62*big)*mix(1.,O,.62);gN=normalize(N+(Q-N*dot(Q,N))*(1.02-.3*far));gR=vec4(R,O,H,0.);dAO=vAo.x*vAo.x*mix(1.,O,.5);}`,
      rough: 'roughnessFactor=clamp(gR.x,.08,1.);', normal: 'normal=normalize((viewMatrix*vec4(gN,0.)).xyz);', glow: L.glow }); 
  }
  private node(l: number, x: number, y: number, z: number): Node { const k = l + ':' + x + ',' + y + ',' + z; let n = this.all.get(k); if (!n) this.all.set(k, n = { k, l, x, y, z, s: 32 * Rock.v(l), st: 0, mesh: null, void: false, things: [], seen: 0, kids: null, pr: 0 }); return n; }
  private dist(n: Node, c: THREE.Vector3) { const s = n.s, f = (v: number, a: number) => Math.max(a - v, 0, v - a - s); return Math.hypot(f(c.x, n.x * s), f(c.y, n.y * s), f(c.z, n.z * s)); }
  /** @param wait keep only what is ready; true when the walls close by are all there at their finest */
  update(c: THREE.Vector3) {
    this.frame++; this.drawn = []; const G: Node[] = []; this.wants.length = 0; const T = this.top, S = 32 * Rock.v(T), V = this.look.view; let near = true;
    const visit = (n: Node, d: number) => { n.seen = this.frame; if (n.st === 0) { n.pr = d / n.s - (T - n.l) * -.4; this.wants.push(n); } if (n.void) return; /* what grows belongs to the half-fine pieces, and stays when they are taken apart into finer ones */ if (n.l === 1 && n.things.length) G.push(n); const near1 = d < n.s * this.split * (n.l === 1 ? 1.12 : 1); if (n.l > this.low && near1 && (n.l > 1 || d < (this.look.near ?? 20))) { const s = n.l - 1, K = n.kids ||= [0, 1, 2, 3, 4, 5, 6, 7].map(i => this.node(s, n.x * 2 + (i & 1), n.y * 2 + (i >> 1 & 1), n.z * 2 + (i >> 2))); let ok = true; for (const k of K) { k.seen = this.frame; if (k.st === 0) { k.pr = this.dist(k, c) / k.s; this.wants.push(k); } if (k.st < 2) ok = false; } if (ok) { for (const k of K) visit(k, this.dist(k, c)); return; } if (d < 40) near = false; } if (n.st === 2 && n.mesh) this.drawn.push(n); else if (n.st < 2 && d < 60) near = false; };
    const a = (v: number) => Math.floor((v - V) / S), b = (v: number) => Math.floor((v + V) / S); for (let x = a(c.x); x <= b(c.x); x++) for (let y = a(c.y); y <= b(c.y); y++) for (let z = a(c.z); z <= b(c.z); z++) { const n = this.node(T, x, y, z), d = this.dist(n, c); if (d < V) visit(n, d); }
    this.wants.sort((p, q) => p.pr - q.pr); this.feed(); for (const n of this.last) if (n.seen !== this.frame || !this.drawn.includes(n)) n.mesh!.visible = false; for (const n of this.drawn) { const m = n.mesh!; m.visible = true; if (n.fine) { const g = this.dist(n, c) > .08 * Rock.v(n.l) * PIX.k / PIX.tol ? n.thin! : n.fine; if (m.geometry !== g) m.geometry = g; } } this.last = this.drawn;
    const sig = G.map(n => n.k).join(); if (sig !== this.sig) { this.sig = sig; this.onThings?.(G); }
    if (this.frame % 120 === 0 && this.all.size > 700) { const old = [...this.all.values()].filter(n => n.st !== 1 && this.frame - n.seen > 900); for (const n of old) this.drop(n); } return near;
  }
  private job(n: Node) { return { id: 0, x: n.x * n.s, y: n.y * n.s, z: n.z * n.s, v: Rock.v(n.l), n: 32, grow: n.l === 1 }; }
  private feed() { if (!this.work.length) { const n = this.wants.shift(); if (n) { if (!this.solo) { this.solo = 1; part(() => import('./mesher')).then(M => this.solo = new M.Mesher(this.realm)); } else if (this.solo !== 1) { n.st = 1; const i = ++this.id; this.wait.set(i, n); this.got({ ...this.solo.run(this.job(n)), id: i }); } } return; } for (;;) { let b = 0; for (let i = 1; i < this.busy.length; i++) if (this.busy[i] < this.busy[b]) b = i; if (this.busy[b] >= 2) return; const n = this.wants.shift(); if (!n) return; n.st = 1; const i = ++this.id; this.wait.set(i, n); this.busy[b]++; this.hand[b].push(i); this.work[b].postMessage({ ...this.job(n), id: i }); } }
  private got(r: Mesh & { far?: boolean }) {
    const n = this.wait.get(r.id)!; this.wait.delete(r.id); if (this.dead || !n) return; n.st = 2; this.made++; if (r.empty) { n.void = !!r.far; return; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(r.pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(r.nor, 4, true)); g.setAttribute('aA', new THREE.BufferAttribute(r.wa, 4, true)); g.setAttribute('aB', new THREE.BufferAttribute(r.wb, 4, true)); if (r.wc) { g.setAttribute('aC', new THREE.BufferAttribute(r.wc, 4, true)); g.setAttribute('aD', new THREE.BufferAttribute(r.wd!, 4, true)); } g.setAttribute('aO', new THREE.BufferAttribute(r.ao, 4, true)); g.setIndex(new THREE.BufferAttribute(r.idx, 1));
    const s = n.s; g.boundingBox = new THREE.Box3(new THREE.Vector3(n.x * s - 1, r.y0, n.z * s - 1), new THREE.Vector3(n.x * s + s + 1, r.y1, n.z * s + s + 1)); g.boundingSphere = g.boundingBox.getBoundingSphere(new THREE.Sphere()); const m = n.mesh = new THREE.Mesh(g, this.mat); n.fine = n.thin = undefined; if (r.thin) { const t = n.thin = new THREE.BufferGeometry(); for (const k in g.attributes) t.setAttribute(k, g.attributes[k]); t.setIndex(new THREE.BufferAttribute(r.thin, 1)); t.boundingBox = g.boundingBox; t.boundingSphere = g.boundingSphere; n.fine = g; } m.castShadow = n.l < 3; m.receiveShadow = true; m.matrixAutoUpdate = false; m.visible = false; n.things = r.things; this.group.add(m);
  }
  private drop(n: Node) { if (n.mesh) { this.group.remove(n.mesh); n.mesh.geometry.dispose(); n.fine?.dispose(); n.thin?.dispose(); n.fine = n.thin = undefined; n.mesh = null; } n.st = 0; n.kids = null; this.all.delete(n.k); for (const p of this.all.values()) if (p.kids?.includes(n)) p.kids = null; }
  pending() { return this.wait.size + this.wants.length; }
  dispose() { this.dead = true; this.work.forEach(w => w.terminate()); for (const n of this.all.values()) { n.mesh?.geometry.dispose(); n.fine?.dispose(); n.thin?.dispose(); } this.all.clear(); this.mat.dispose(); this.group.removeFromParent(); }
}
void settings;
