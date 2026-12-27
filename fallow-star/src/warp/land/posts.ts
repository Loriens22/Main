import * as THREE from 'three';
import type { Game } from '../../game/game';
import type { Surface } from '../../space/surface';
import { model, patch } from '../../core/assets';
import { audio } from '../../core/audio';
import { G, settings, smooth, damp, clamp } from '../../core/globals';
import { sunAt, posOf } from '../../space/bodies';
import { voice } from '../../deep/voice';
import { h } from '../../game/ui';
import { POSTS, type Post } from './lyramap';
/** The viewpoints that JUNIPER, the crawler that was sent ahead, put up on her way: a place to stand or to hide, a telescope, a bench for two, a lamp, and a board with what she had to say. */
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = V(0, 1, 0), _q = new THREE.Quaternion(), _a = V(), _b = V();
type Bit = [string, number, number, number, number?];
/** what stands where: name, to the right, behind (looking along the view), turned, lifted */
const SET: Record<Post['set'], Bit[]> = {
  look: [['scope', 0, -.75, 0], ['board', -1.95, -.35, .35], ['bench', 1.55, .75, Math.PI + .12], ['lamp', -1.15, 1.45, .4], ['case', 1.9, -1.05, -.5]],
  hide: [['hide', 0, 0, Math.PI], ['scope', 0, -.62, 0, .13], ['case', -1.0, .82, Math.PI, .13], ['bench', 2.95, -.7, Math.PI], ['board', -3.05, .75, 2.5], ['lamp', 2.75, 1.25, -.3], ['peg', .9, 3.6, 0], ['peg', 1.7, 6.0, 0], ['peg', 2.1, 8.6, 0]],
  camp: [['hide', -2.6, -.4, Math.PI + .28], ['hide', 2.9, -.2, Math.PI - .25], ['scope', .1, -3.5, 0], ['board', -1.35, 2.6, .3], ['bench', .15, -1.7, Math.PI], ['case', -3.33, .69, Math.PI + .28, .13], ['case', 3.66, .87, Math.PI - .25, .13], ['lamp', .15, .25, 0], ['lamp', 5.4, 1.2, .8], ['mast', -5.6, 1.4, .3], ['peg', -.6, 4.6, 0], ['peg', .8, 7.2, 0]],
};
interface Set_ { p: Post; y: number; g: THREE.Group; lamps: { l: any; k: number }[]; emi: THREE.Material[]; yaw: THREE.Object3D | null; nod: THREE.Object3D | null; }
/** the text on every board */
export const BOARDS: Record<string, { t: string; d: string; x: string[] }> = {
  sift: { t: 'Post 1. Sift Meadow', d: 'Day 12', x: ['Ground carries eleven tonnes. Set out bench. The instructions say it seats two, so somebody is expected.', 'Green grazers come within thirty metres when I switch off my drill. I now switch off my drill.'] },
  edge: { t: 'Post 2. Forest edge', d: 'Day 31', x: ['White crowns, forty metres. They reflect four fifths of the light. Under them it is eight degrees cooler.', 'Something small and blue has slept on my bonnet for three nights. I have moved the work to the afternoon.'] },
  camp: { t: 'Post 3. Camp', d: 'Day 58', x: ['Two shelters, a mast, water from the air: nine litres a day. Enough for four people or for one of me.', 'The tall ones sing at dusk. I have no use for music. I have recorded 212 hours of it.', 'All deliveries from orbit have stopped. That is according to plan. It is quieter than the plan said.'] },
  lant: { t: 'Post 4. Lantern Deep', d: 'Day 103', x: ['Hide built. Behind it you are a bush. The Veilwalker passes at the same hour each night and does not hurry.', 'The stone ones beat in time. At 41-second intervals all of them stop, as if to listen. I have checked my clock.', 'The stop comes from under the ground. West of here the roots go down and do not come up again.'] },
  rib: { t: 'Post 5. Rib Hills', d: 'Day 177', x: ['From this height the wind comes in lanes. The combs all lean one way, except here. Here they lean towards a hole.', 'Tremor every 41 seconds, very small. It is not the hills. Hills do not keep time.'] },
  oil: { t: 'Post 6. Oil Flats', d: 'Day 240', x: ['Three slabbers, one named after me by my own error log. It sprayed my lens. The lens has never been cleaner.', 'Water in the pools falls by a finger every night and is back by morning. Something below drinks and gives it back.'] },
  still: { t: 'Post 7. Stillwater', d: 'Day 366', x: ['One year. Weight here falls to a third under the islands. I weighed myself for pleasure.', 'I have finished everything on the list. I was built to go ahead, and there is only one direction left.', 'I will follow the roots down at Lantern Deep. I leave the lamps on. If you read this, take the car.'] },
};
export class Posts {
  root = new THREE.Group(); list: Set_[] = []; private t = 0; private cups: { a: THREE.Object3D; b: THREE.Object3D }[] = []; private pics: { c: HTMLCanvasElement; t: THREE.CanvasTexture; f: (x: CanvasRenderingContext2D) => void }[] = []; private pt = 0; /** at the eyepiece */ eye: { s: Set_; yaw: number; pit: number; zoom: number } | null = null; private mask: HTMLElement | null = null; private bench: Set_ | null = null;
  constructor(public g: Game, public s: Surface) { this.root.name = 'posts'; }
  async load() {
    const s = this.s, m = await model('lyprops', {}), T = (n: string) => m.nodes[n]; const sol: Record<string, THREE.Mesh> = {}; m.root.traverse(o => { if (/^SOL_/.test(o.name)) { o.visible = false; const q = (o as THREE.Mesh).isMesh ? o as THREE.Mesh : o.children.find(c => (c as THREE.Mesh).isMesh) as THREE.Mesh; if (q) sol[o.name.slice(4)] = q; } });
    const cols: THREE.Mesh[] = []; for (const P of POSTS) {
      const y = s.height(P.x, P.z), g = new THREE.Group(), S: Set_ = { p: P, y, g, lamps: [], emi: [], yaw: null, nod: null }; const f = Math.atan2(-(P.vx - P.x), -(P.vz - P.z)); g.position.set(P.x, 0, P.z); g.rotation.y = f; this.root.add(g); this.list.push(S); S.g.userData.f = f;
      for (const [n, x, z, r, up] of SET[P.set]) {
        const src = T('V_' + n); if (!src) continue; const o = src.clone(true); const w = V(x, 0, z).applyAxisAngle(UP, f), gy = up !== undefined ? s.height(P.x, P.z) + up : s.height(P.x + w.x, P.z + w.z); o.position.set(x, gy - (n === 'peg' ? 0 : .015), z); o.rotation.set(0, r, 0); o.visible = true; g.add(o); this.dress(o, P); o.traverse(q => { q.castShadow = true; q.receiveShadow = true; });
        if (n === 'scope') { const a = T('A_yaw').clone(true), b = T('A_nod').clone(true); a.position.set(x, gy + 1.145, z); a.rotation.set(0, 0, 0); b.position.set(0, .175, 0); b.rotation.set(0, 0, 0); a.add(b); g.add(a); this.dress(a, P); a.traverse(q => { q.castShadow = true; }); S.yaw = a; S.nod = b; }
        if (n === 'mast') { const a = T('A_cups').clone(true), b = T('A_vane').clone(true); a.position.set(.36, 3.09, 0); b.position.set(-.32, 3.09, 0); o.add(a, b); this.cups.push({ a, b }); }
        if (sol[n]) { const c = new THREE.Mesh(sol[n].geometry, sol[n].material); c.matrixAutoUpdate = false; g.updateWorldMatrix(true, false); o.updateMatrixWorld(true); c.matrixWorld.copy(o.matrixWorld); c.updateWorldMatrix = () => true; cols.push(c); }
        if (n === 'lamp') { const w = V(x, .4, z).applyAxisAngle(UP, f); S.lamps.push({ l: s.lamp(V(P.x + w.x, gy + .75, P.z + w.z), 0xffefc0, 0, 17), k: 26 }); } if (n === 'hide') { const w = V(x, 0, z).applyAxisAngle(UP, f); S.lamps.push({ l: s.lamp(V(P.x + w.x, gy + 1.95, P.z + w.z), 0xffd8a0, 0, 8), k: 9 }); }
      }
      this.things(S);
    }
    s.root.add(this.root); this.root.updateMatrixWorld(true); s.space.addStatic(cols, 'posts'); s.lighten(...this.list.map(q => q.g));
  }
  /** glass, print and little screens */
  private dress(o: THREE.Object3D, P: Post) {
    o.traverse(q => { const k = q as THREE.Mesh; if (!k.isMesh) return; const M = (Array.isArray(k.material) ? k.material[0] : k.material) as THREE.Material, n = M.name; if (n === 'SCR_board') k.material = this.print(P); else if (n === 'SCR_mast') k.material = this.live(256, 192, x => this.mastPic(x)); else if (n === 'SCR_tele') k.material = this.live(160, 96, x => { x.fillStyle = '#071412'; x.fillRect(0, 0, 160, 96); x.fillStyle = '#7df0d0'; x.font = '600 26px "Saira Condensed"'; x.fillText('READY', 12, 36); x.font = '500 18px "IBM Plex Mono"'; x.fillText(`${(this.t % 41).toFixed(0).padStart(2, '0')} s`, 12, 74); }); else if (n === 'SCR_case') k.material = this.live(192, 104, x => { x.fillStyle = '#0a1214'; x.fillRect(0, 0, 192, 104); x.fillStyle = '#ffd27a'; x.font = '600 24px "Saira Condensed"'; x.fillText('SAMPLES 21', 12, 34); x.fillStyle = '#7df0d0'; x.font = '500 17px "IBM Plex Mono"'; x.fillText('SEALED', 12, 66); x.fillRect(12, 80, 168 * .86, 7); }); });
  }
  private live(w: number, hh: number, f: (x: CanvasRenderingContext2D) => void) { const c = document.createElement('canvas'); c.width = w; c.height = hh; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; f(c.getContext('2d')!); this.pics.push({ c, t, f }); return new THREE.MeshBasicMaterial({ map: t, color: 0xb8b8b8 }); }
  private mastPic(x: CanvasRenderingContext2D) { const g = this.g, w = this.wind(), sy = this.s.sky.sunDir.y; void g; x.fillStyle = '#071412'; x.fillRect(0, 0, 256, 192); x.fillStyle = '#7df0d0'; x.font = '600 24px "Saira Condensed"'; [['Wind', w.toFixed(1) + ' m/s'], ['Air', (14 + 9 * sy - (this.storm > .3 ? 3 : 0)).toFixed(1) + ' °C'], ['Pressure', (164 - this.storm * 5).toFixed(0) + ' kPa'], ['Haze', this.storm > .5 ? 'STORM' : this.storm > .1 ? 'RISING' : 'CLEAR']].forEach(([a, b], i) => { x.fillStyle = '#5fa79a'; x.fillText(a, 14, 40 + i * 42); x.fillStyle = i === 3 && this.storm > .1 ? '#ffb070' : '#d9fff4'; x.textAlign = 'right'; x.fillText(b, 242, 40 + i * 42); x.textAlign = 'left'; }); }
  storm = 0; private wind() { return 2.6 + 1.4 * Math.sin(this.t * .37) + .6 * Math.sin(this.t * 1.9) + this.storm * 14; }
  /** a printed board: heading, what she wrote, and a drawing of the place */
  private print(P: Post) {
    const B = BOARDS[P.id], c = document.createElement('canvas'), W = 1024, H = 640; c.width = W; c.height = H; const x = c.getContext('2d')!; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.anisotropy = 8; const draw = () => {
      x.fillStyle = '#e9e3d2'; x.fillRect(0, 0, W, H); x.fillStyle = '#17191b'; x.fillRect(0, 0, W, 104); for (let i = 0; i < 9; i++) { x.fillStyle = i % 2 ? '#17191b' : '#e0ac2c'; x.beginPath(); x.moveTo(W - 250 + i * 34, 0); x.lineTo(W - 216 + i * 34, 0); x.lineTo(W - 250 + i * 34, 104); x.lineTo(W - 284 + i * 34, 104); x.fill(); } x.fillStyle = '#f4efdf'; x.font = '600 60px "Saira Condensed"'; x.fillText(B.t, 34, 73); x.fillStyle = '#7b3b1e'; x.font = '600 32px "Saira Condensed"'; x.fillText('JUNIPER, forerunner crawler. ' + B.d, 34, 152);
      x.fillStyle = '#24282a'; x.font = '500 31px "Saira Condensed"'; let y = 204; for (const p of B.x) { let l = ''; for (const w of p.split(' ')) { if (x.measureText(l + w).width > 560) { x.fillText(l, 34, y); y += 38; l = ''; } l += w + ' '; } x.fillText(l, 34, y); y += 56; }
      /* sketch: rings of height, water, and where one stands */ x.save(); x.beginPath(); x.rect(640, 130, 350, 476); x.clip(); x.fillStyle = '#dcd4bd'; x.fillRect(640, 130, 350, 476); const N = 58, M = 78, k = 260 / N, L: number[] = []; for (let j = 0; j < M; j++) for (let i = 0; i < N; i++) L.push(this.s.height(P.x + (i - N / 2) * k, P.z + (j - M / 2) * k)); let a = 1e9, b = -1e9; L.forEach(v => { a = Math.min(a, v); b = Math.max(b, v); }); const st = Math.max(.8, (b - a) / 9); x.fillStyle = 'rgba(126,84,44,.75)'; for (let j = 0; j < M - 1; j++) for (let i = 0; i < N - 1; i++) { const q = Math.floor(L[j * N + i] / st); if (q !== Math.floor(L[j * N + i + 1] / st) || q !== Math.floor(L[(j + 1) * N + i] / st)) x.fillRect(640 + i * 350 / N, 130 + j * 476 / M, 3.4, 3.4); } x.fillStyle = 'rgba(47,127,120,.55)'; const wl = this.s.land?.pools?.level; if (wl) for (let j = 0; j < M; j++) for (let i = 0; i < N; i++) if (wl.call(this.s.land.pools, P.x + (i - N / 2) * k, P.z + (j - M / 2) * k) > L[j * N + i]) x.fillRect(640 + i * 350 / N, 130 + j * 476 / M, 350 / N + .5, 476 / M + .5);
      x.strokeStyle = '#d1573a'; x.lineWidth = 7; x.beginPath(); x.arc(815, 368, 15, 0, 7); x.stroke(); const d = Math.atan2(P.vz - P.z, P.vx - P.x); x.lineWidth = 4; for (const s of [-.26, .26]) { x.beginPath(); x.moveTo(815 + Math.cos(d) * 20, 368 + Math.sin(d) * 20); x.lineTo(815 + Math.cos(d + s) * 128, 368 + Math.sin(d + s) * 128); x.stroke(); } x.restore(); x.strokeStyle = '#17191b'; x.lineWidth = 3; x.strokeRect(640, 130, 350, 476); t.needsUpdate = true;
    }; draw(); (document as any).fonts?.ready?.then(draw); setTimeout(draw, 4000); const m = new THREE.MeshStandardMaterial({ map: t, roughness: .55, metalness: 0 }); m.name = 'print ' + P.id; patch(m, {}); return m;
  }
  private world(S: Set_, x: number, y: number, z: number) { return V(x, 0, z).applyAxisAngle(UP, S.g.userData.f).add(V(S.p.x, S.y + y, S.p.z)); }
  private things(S: Set_) {
    const g = this.g, s = this.s, sp = s.space, P = S.p, B = BOARDS[P.id]; const at = (n: string) => SET[P.set].find(b => b[0] === n), pt = (n: string, y: number, dz = 0) => { const b = at(n); return b ? this.world(S, b[1], y + (b[4] || 0), b[2] + dz) : null; };
    const a = pt('scope', 1.36, .5), b = pt('board', .95), c = pt('bench', .5); if (a) g.things.add({ id: 'post.scope', space: sp, pos: a, r: 1.9, label: () => this.eye || g.p.seated ? null : 'Look through the telescope', act: () => this.look(S) }); if (b) g.things.add({ id: 'post.board', space: sp, pos: b, r: 2.4, label: () => g.p.seated ? null : 'Read the board', act: () => { const st = g.wild.st as any, L: string[] = st.posts ||= []; if (!L.includes(P.id)) { L.push(P.id); voice.play('ly_note', 1); if (L.length === POSTS.length) g.acts.later(2.5, () => { voice.play('ly_done', 1); g.ui.toast('You have read all seven boards. Her tracks lead to Lantern Deep, and down', 'log'); }); } g.ui.info({ title: B.t, rows: [['Written', 'JUNIPER, ' + B.d], ['Boards read', `${L.length} of ${POSTS.length}`]], text: B.x }); } });
    if (c) { g.things.add({ id: 'post.bench', space: sp, pos: c, r: 2.2, label: () => g.p.seated ? null : 'Sit down', act: () => this.sit(S) }); }
  }
  /* ---------------------------------------------------------------- the bench: sit, and let the hours go by */
  private sit(S: Set_) {
    const g = this.g, p = g.p, b = SET[S.p.set].find(q => q[0] === 'bench')!; if (p.seated || p.frozen) return; const f = S.g.userData.f + b[3] + Math.PI, c = this.world(S, b[1], 1.18 + (b[4] || 0) + (this.s.height(0, 0) * 0), b[2]); const side = V(-.34, 0, 0).applyAxisAngle(UP, f); c.add(side); const w = this.s.height(c.x, c.z); if (!b[4]) c.y = w + 1.18; c.add(V(0, 0, -.06).applyAxisAngle(UP, f)); const q = new THREE.Quaternion().setFromAxisAngle(UP, f); p.swoop(1.5, this.s.space, c.clone().add(V(0, .25, -.55).applyQuaternion(q))); p.pos.copy(c).add(V(0, -1.2, 0)); p.vel.set(0, 0, 0); p.seated = { yawLim: 2.2, get: (a, r) => { a.copy(c); r.copy(q); } } as any; p.yaw = 0; p.pitch = -.04; p.third = false; this.bench = S; audio.play('cloth', .5); if (!this.told) { this.told = true; g.ui.toast(`Look round as long as you like. ${g.input.touch ? 'Use' : g.input.label('interact')} to wait for another hour or get up`); }
  } private told = false;
  get seated() { return !!this.bench && !!this.g.p.seated; }
  up() { const g = this.g, p = g.p, S = this.bench; if (!S) return; this.bench = null; const b = SET[S.p.set].find(q => q[0] === 'bench')!, f = S.g.userData.f + b[3] + Math.PI, w = this.world(S, b[1], 0, b[2]).add(V(-.34, 0, -.62).applyAxisAngle(UP, f)); p.swoop(1.2, this.s.space, V(w.x, Math.max(this.s.height(w.x, w.z), S.y + (b[4] || 0)) + 1.45, w.z)); p.seated = null; p.pos.set(w.x, Math.max(this.s.height(w.x, w.z), S.y + (b[4] || 0)) + .02, w.z); p.vel.set(0, 0, 0); p.yaw = f; }
  /* ---------------------------------------------------------------- the telescope */
  private look(S: Set_) { const g = this.g; if (this.eye || g.p.frozen) return; this.eye = { s: S, yaw: S.yaw?.rotation.y || 0, pit: S.nod?.rotation.x || 0, zoom: 11 }; g.p.frozen = true; g.p.vel.set(0, 0, 0); audio.play('press', .3); if (!this.mask) { this.mask = h('div', 'lens hide', [h('i'), h('b')]); g.ui.root.prepend(this.mask); } this.mask.classList.remove('hide'); }
  leave() { const g = this.g; if (!this.eye) return; this.eye = null; g.p.frozen = false; g.cine = null; this.mask?.classList.add('hide'); audio.play('press', .3); }
  /** hands on the telescope: what the look keys and the mouse do while an eye is at it. True if it took the input */
  keys(dt: number) {
    const g = this.g, I = g.input, E = this.eye; if (this.seated && !E) { if (I.pressed('interact') || I.pressed('jump') || I.pressed('exit')) g.ui.open('wait'); return false; } if (!E) return false; const k = E.zoom / 60; E.yaw = E.yaw - (I.lx * k + I.mx * dt * .35 * k * 4); E.pit = clamp(E.pit - I.ly * k + I.my * dt * .3 * k * 4, -.42, 1.15); I.lx = I.ly = 0; const lim = E.s.p.set === 'look' ? 9 : 1.15; E.yaw = clamp(E.yaw, -lim, lim); if (I.held('run') || I.held('scan')) E.zoom = damp(E.zoom, 4.2, 4, dt); else E.zoom = damp(E.zoom, 11, 4, dt); if (I.pressed('interact') || I.pressed('jump') || I.pressed('exit') || I.pressed('crouch')) this.leave(); return true;
  }
  update(dt: number, cam: THREE.Vector3, night: number, storm: number) {
    this.t += dt; this.storm = storm; for (const c of this.cups) { c.a.rotation.y -= dt * this.wind() * 1.1; c.b.rotation.y = 1.1 + .5 * Math.sin(this.t * .23) + .12 * Math.sin(this.t * 1.7); } const lit = smooth(.05, .5, night) * .92 + .08; for (const S of this.list) { const near = Math.hypot(S.p.x - cam.x, S.p.z - cam.z); S.g.visible = near < 900; for (const L of S.lamps) L.l.k = near < 90 ? L.k * lit : 0; const E = this.eye?.s === S ? this.eye : null; if (S.yaw && S.nod && E) { S.yaw.rotation.y = E.yaw; S.nod.rotation.x = E.pit; } }
    if ((this.pt -= dt) < 0) { this.pt = .5; if (this.list.some(S => S.g.visible && Math.hypot(S.p.x - cam.x, S.p.z - cam.z) < 14)) for (const p of this.pics) { p.f(p.c.getContext('2d')!); p.t.needsUpdate = true; } }
    const E = this.eye; if (E && E.s.nod) { E.s.nod.updateWorldMatrix(true, false); _q.setFromRotationMatrix(E.s.nod.matrixWorld); _a.set(0, .02, -.62).applyMatrix4(E.s.nod.matrixWorld); _b.set(0, 0, -1).applyQuaternion(_q); const inv = this.s.root.matrixWorld.clone().invert(); this.g.cine = { s: this.s.space, p: _a.clone().applyMatrix4(inv), t: _a.clone().add(_b.multiplyScalar(10)).applyMatrix4(inv), up: V(0, 1, 0), fov: E.zoom }; this.g.p.yaw += 0; }
  }
  /** 1 for somebody behind canvas */
  shut(p: THREE.Vector3) { for (const S of this.list) { if (S.p.set === 'look' || Math.abs(p.x - S.p.x) > 9 || Math.abs(p.z - S.p.z) > 9) continue; for (const [n, x, z, r] of SET[S.p.set]) if (n === 'hide') { const w = this.world(S, x, 0, z), q = _a.set(p.x - w.x, 0, p.z - w.z).applyAxisAngle(UP, -(S.g.userData.f + r)); if (Math.abs(q.x) < 1.6 && Math.abs(q.z) < 1.35 && p.y < S.y + 2.4) return 1; } } return 0; }
  /** direction and place of the look while at the eyepiece */
  sight(o: THREE.Vector3, d: THREE.Vector3) { const c = this.g.cine; if (!this.eye || !c) return false; o.copy(c.p); d.copy(c.t).sub(c.p).normalize(); return true; }
  dispose() { this.leave(); this.g.things.remove(t => t.id.startsWith('post.')); this.pics.forEach(p => p.t.dispose()); this.root.removeFromParent(); this.mask?.remove(); }
}
/** sine of the height of the suns at some other time */
export function sunY(g: Game, t: number) { const b = g.b, F = g.frameOf(b), t0 = g.clock.t, o = V(); F.at(t); sunAt(b.sys, posOf(b, t).clone(), o, t); const y = o.applyQuaternion(F.q).y; F.at(t0); return y; }
/** seconds until the sun next stands as asked: at a height, going up or down; `noon` and `midnight` are the extremes */
export function until(g: Game, what: 'dawn' | 'noon' | 'dusk' | 'night') {
  const b = g.b, F = g.frameOf(b), t0 = g.clock.t, T = Math.abs(b.rot), y = (t: number) => { F.at(t); const p = posOf(b, t).clone(), o = V(); sunAt(b.sys, p, o, t); return o.applyQuaternion(F.q).y; }; const N = 480; let best = 0, bv = what === 'night' ? 9 : -9, y0 = y(t0); let hit = -1; for (let i = 1; i <= N; i++) { const t = t0 + i / N * T * 1.02, a = y(t); if (what === 'dawn' && y0 < .05 && a >= .05 || what === 'dusk' && y0 > .03 && a <= .03) { hit = t; break; } if (what === 'noon' && a > bv || what === 'night' && a < bv) { bv = a; best = t; } y0 = a; } F.at(t0); return Math.max(60, (hit > 0 ? hit : best || t0 + T * .5) - t0);
}
void G; void settings;
