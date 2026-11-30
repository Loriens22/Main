import * as THREE from 'three';
import { lifeSlot } from './lifeStore';
import type { SurfaceZone } from '../../world/space/SurfaceZone';
import { RAPIER, GROUP, groups } from '../../physics/Physics';
import { hashRand, type Creature, type Habitat } from '../Creature';
import { LYRAVIA_SPECIES } from '../species';
import { codex } from '../Codex';
import { makeLyBrains, type LyAct, type LyWorld } from '../lyravia/brains';
import { WorldLife } from './WorldLife';
import { LY_LAKE, LY_PADS, LY_POOLS, biomes, lyHabitats, lyHeight, lyWater } from '../../world/lyravia/LyraviaMap';
import { ui } from '../../ui/store';
import { bus } from '../../core/events';
import { clamp } from '../../core/math';
import { mission } from '../../mission/Mission';
import { story } from '../../core/Story';
import type { Flight } from '../../vehicles/Flight';

const _v = new THREE.Vector3(), _w = new THREE.Vector3(), _u = new THREE.Vector3(), _q = new THREE.Quaternion();
const UP = new THREE.Vector3(0, 1, 0);

/** what stays of each landing zone's animals between visits */
const SAVED = lifeSlot<Record<string, any>>('lyravia');

/** collision volumes (half extents and the height of their centre, as built) */
const BODY: Record<string, { half: [number, number, number]; y: number }> = {
  bloomback: { half: [0.44, 0.42, 0.66], y: 0.5 },
  chorister: { half: [0.3, 1.45, 0.25], y: 1.45 },
  monolith: { half: [0.32, 0.6, 0.28], y: 0.6 },
  veilwalker: { half: [0.62, 0.62, 0.24], y: 2.4 },
  slabber: { half: [0.38, 0.3, 0.55], y: 0.3 },
};

/** the materials each species carries per individual (light organs, wet skin) */
const OWN_MATS: Record<string, string[]> = {
  monolith: ['ly_mono_cube', 'ly_mono_core', 'ly_glow'],
  veilwalker: ['ly_tendril', 'ly_glow', 'ly_eye_glow'],
  slabber: ['cr_slabber'],
};

interface Ev { kind: string; pos: THREE.Vector3; t: number; k: number; r: number; life: number }
type Mat = THREE.MeshStandardMaterial;

const HALO_VERT = /* glsl */ `
varying float vF;
void main() {
  vec4 mv = modelViewMatrix * vec4( position, 1.0 );
  vec3 n = normalize( normalMatrix * normal );
  vF = 1.0 - abs( dot( n, normalize( -mv.xyz ) ) );
  gl_Position = projectionMatrix * mv;
}`;
const HALO_FRAG = /* glsl */ `
uniform float uK;
uniform float uT;
varying float vF;
void main() {
  float flick = 0.75 + 0.25 * sin( uT * 31.0 ) * sin( uT * 17.0 + 1.3 );
  gl_FragColor = vec4( vec3( 0.35, 1.0, 0.86 ) * pow( vF, 2.5 ) * uK * flick, 1.0 );
}`;

/**
 * The life of Lyravia (Part 2 directive, sections 14-21): the six original species round the landing zone the crew
 * came down at, in the habitats of its country (lyHabitats), with their own brains (life/lyravia/brains.ts), and the
 * field work that is the heart of a visit: observing, scanning, photographing, offering food, recording calls,
 * tapping the ground for the Monoliths. Their defensive acts touch the crew only lightly and recoverably: a shove, a
 * fouled visor to wipe, jammed suit sensors for a few seconds.
 */
export class LyraviaLife extends WorldLife {
  planet = 'lyravia';
  private ox: number; private oz: number; private oy: number;
  private W: LyWorld;
  private events: Ev[] = [];
  private ems: Ev[] = [];
  private offerAt: { pos: THREE.Vector3; t: number; who: string } | null = null;
  private tapAt: { pos: THREE.Vector3; t: number } | null = null;
  private hums = new Map<string, { pos: THREE.Vector3; t: number }>();
  private bodies = new Map<string, RAPIER.RigidBody>();
  private push: { v: THREE.Vector3; left: number } | null = null;
  private foul = 0;
  private jamT = 0;
  private target: Creature | null = null;
  private obs: { c: Creature; t: number } | null = null;
  private rec: { until: number } | null = null;
  private pending: { at: number; fn: () => void }[] = [];
  private lightCache = new Map<string, number>();
  private spray: { pts: THREE.Points; pos: Float32Array; vel: Float32Array; age: Float32Array; mat: THREE.ShaderMaterial };
  private haloGeo = new THREE.SphereGeometry(1, 24, 16);
  private blastT = 0;
  private introduced = false;

  constructor(zone: SurfaceZone, public site: string) {
    super(zone, 'lyravia-life');
    const [px, pz] = LY_PADS[site] ?? LY_PADS.lz1;
    this.ox = px; this.oz = pz; this.oy = lyHeight(px, pz);
    this.W = this.makeWorld();
    this.layout();
    this.startEcosystem(SAVED[site]);
    this.eco.brains = { ...this.eco.brains, ...makeLyBrains(this.W) };
    const off = this.eco.onDespawn;
    this.eco.onDespawn = (c) => { off?.(c); this.undecorate(c); };
    // the mucus spray: a short-lived spray of droplets
    const N = 160;
    const pos = new Float32Array(N * 3).fill(-1e5), vel = new Float32Array(N * 3), age = new Float32Array(N).fill(9);
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    // round, soft droplets whose size on screen is limited (they fly at the camera)
    const mat = new THREE.ShaderMaterial({
      vertexShader: /* glsl */ `
        void main() {
          vec4 mv = modelViewMatrix * vec4( position, 1.0 );
          gl_Position = projectionMatrix * mv;
          gl_PointSize = clamp( 40.0 / max( 0.2, -mv.z ), 1.0, 14.0 );
        }`,
      fragmentShader: /* glsl */ `
        void main() {
          float r = length( gl_PointCoord - 0.5 ) * 2.0;
          if ( r > 1.0 ) discard;
          gl_FragColor = vec4( 0.8, 0.95, 0.84, 0.75 * ( 1.0 - r * r ) );
        }`,
      transparent: true, depthWrite: false,
    });
    const pts = new THREE.Points(g, mat);
    pts.frustumCulled = false;
    this.root.add(pts);
    this.spray = { pts, pos, vel, age, mat };
    this.ready = true;
  }

  species() { return LYRAVIA_SPECIES; }

  // ============================================================================================ habitats
  private layout() {
    const h = lyHabitats(this.site);
    for (const tag of Object.keys(h) as (keyof typeof h)[]) {
      for (const s of h[tag]) {
        const x = s.x - this.ox, z = s.z - this.oz;
        this.addSpot(tag, { pos: new THREE.Vector3(x, this.ground(x, z), z), heading: s.heading });
      }
    }
  }

  // ============================================================================================ the physical world
  protected ground(x: number, z: number) { return this.zone.terrain ? this.zone.terrain.source.height(x, z) : 0; }

  surface(x: number, z: number): number | null {
    const w = lyWater(x + this.ox, z + this.oz);
    return w === null ? null : w - this.oy;
  }

  private canopy(x: number, z: number) {
    const key = `${Math.floor(x / 16)}:${Math.floor(z / 16)}`;
    let k = this.lightCache.get(key);
    if (k === undefined) {
      k = biomes(x + this.ox, z + this.oz).crimson;
      if (this.lightCache.size > 4000) this.lightCache.clear();
      this.lightCache.set(key, k);
    }
    return k;
  }

  /** daylight (the dim red-dwarf light under the crimson canopy), never quite dark: aurora and glowing plants */
  lightAt(p: THREE.Vector3) {
    const sun = this.zone.sky.sunDir.y;
    return clamp(sun * 3 + 0.25, 0.1, 1) * (1 - 0.45 * this.canopy(p.x, p.z));
  }

  protected current(_p: THREE.Vector3, out: THREE.Vector3) { return out.set(0, 0, 0); }
  protected hazard() { return { state: 0, cue: 0 }; }
  protected refuge(c: Creature) { return c.home; }
  protected override obstacleAt(x: number, z: number, r: number) { return this.zone.ly?.flora?.trunkNear(x, z, r) ?? null; }
  /** the meadows and groves are gently rolling: a sight line is checked every few metres */
  protected override raySamples(max: number) { return Math.max(2, Math.min(8, Math.ceil(max / 5))); }
  protected override scanRange() { return 20; }
  protected override sightScale() { return 1.3; }
  protected override scanBlocked() { return this.jamT > 0 ? `Scanner offline: field interference (${Math.ceil(this.jamT)} s)` : ''; }

  private depthAt(x: number, z: number) {
    const s = this.surface(x, z);
    return s === null ? 0 : Math.max(0, s - this.ground(x, z));
  }

  private makeWorld(): LyWorld {
    const self = this;
    const sunY = () => this.zone.sky.sunDir.y;
    return {
      depth: (x, z) => this.depthAt(x, z),
      day: () => clamp((sunY() + 0.05) / 0.3, 0, 1),
      noon: () => clamp((sunY() - 0.6) / 0.3, 0, 1),
      shade(c) {
        const fl = self.zone.ly?.flora;
        if (!fl) return null;
        let best: THREE.Vector3 | null = null, bd = 1e9;
        const sd = self.zone.sky.sunDir;
        for (const p of fl.plants(['wtree', 'cyan', 'stalk'], c.home.x, c.home.z, 45)) {
          const d = Math.hypot(p.x - c.pos.x, p.z - c.pos.z);
          if (d >= bd) continue;
          // on the trunk's shadow side
          _v.set(-sd.x, 0, -sd.z);
          if (_v.lengthSq() < 1e-4) _v.set(1, 0, 0);
          _v.normalize().multiplyScalar(p.r + 2.2);
          const x = p.x + _v.x, z = p.z + _v.z;
          if (self.depthAt(x, z) > 0.1) continue;
          bd = d; best = new THREE.Vector3(x, self.ground(x, z), z);
        }
        return best;
      },
      cover(c, from) {
        const fl = self.zone.ly?.flora;
        let best: THREE.Vector3 | null = null, bs = 1e9;
        if (fl) for (const p of fl.plants(['broadleaf', 'fern', 'wtree', 'cyan', 'crystal'], c.pos.x, c.pos.z, 12)) {
          // the far side of the plant from the threat
          _v.set(p.x - from.x, 0, p.z - from.z);
          if (_v.lengthSq() < 1e-4) continue;
          _v.normalize().multiplyScalar(p.r + 0.5);
          const x = p.x + _v.x, z = p.z + _v.z;
          const s = Math.hypot(x - c.pos.x, z - c.pos.z) - 0.5 * Math.hypot(x - from.x, z - from.z);
          if (s < bs && self.depthAt(x, z) < 0.05) { bs = s; best = new THREE.Vector3(x, self.ground(x, z), z); }
        }
        if (best) return best;
        _v.copy(c.pos).sub(from).setY(0);
        if (_v.lengthSq() < 1e-4) _v.set(1, 0, 0);
        _v.normalize().multiplyScalar(7);
        return new THREE.Vector3(c.pos.x + _v.x, 0, c.pos.z + _v.z).setY(self.ground(c.pos.x + _v.x, c.pos.z + _v.z));
      },
      pool(c) {
        let best: { x: number; z: number; r: number } | null = null, bd = 60;
        for (const p of LY_POOLS) {
          const x = p.x - self.ox, z = p.z - self.oz, d = Math.hypot(x - c.home.x, z - c.home.z) - p.r;
          if (d < bd) { bd = d; best = { x, z, r: p.r }; }
        }
        return best;
      },
      mineral(c) {
        const fl = self.zone.ly?.flora;
        if (!fl) return null;
        let best: THREE.Vector3 | null = null, bd = 1e9;
        for (const p of fl.plants(['crystal'], c.home.x, c.home.z, 40)) {
          const d = Math.hypot(p.x - c.pos.x, p.z - c.pos.z);
          if (d < bd) { bd = d; _v.set(c.pos.x - p.x, 0, c.pos.z - p.z).normalize().multiplyScalar(p.r + 0.9); best = new THREE.Vector3(p.x + _v.x, 0, p.z + _v.z); best.y = self.ground(best.x, best.z); }
        }
        return best;
      },
      em(p) {
        let k = 0;
        for (const e of self.ems) { const d = e.pos.distanceTo(p); if (d < e.r) k = Math.max(k, e.k * (1 - d / e.r)); }
        return k;
      },
      alarm(p) {
        let best: { k: number; from: THREE.Vector3; kind: string } | null = null;
        for (const e of self.events) {
          const d = e.pos.distanceTo(p);
          if (d > e.r) continue;
          const k = e.k * (1 - d / e.r);
          if (!best || k > best.k) best = { k, from: e.pos, kind: e.kind };
        }
        return best;
      },
      calmer(p) { for (const h of self.hums.values()) if (self.time - h.t < 10 && h.pos.distanceTo(p) < 35) return true; return false; },
      offer(p) { const o = self.offerAt; return o && o.pos.distanceTo(p) < 14 ? o.pos : null; },
      tapped(p) { const t = self.tapAt; return t && self.time - t.t < 20 && t.pos.distanceTo(p) < 30 ? t.pos : null; },
      act: (c, what) => this.act(c, what),
    };
  }

  /** a sudden sound or a field that animals react to */
  private event(kind: string, pos: THREE.Vector3, k: number, r: number, life = 1.5) { this.events.push({ kind, pos: pos.clone(), t: this.time, k, r, life }); }
  private emAt(pos: THREE.Vector3, k: number, r: number, life = 1.5) { this.ems.push({ kind: 'em', pos: pos.clone(), t: this.time, k, r, life }); }
  private later(s: number, fn: () => void) { this.pending.push({ at: this.time + s, fn }); }
  private sfx(id: string, at: THREE.Vector3, gain = 1) { bus.emit('sfx', { id, pos: at.clone(), gain }); }
  private name(c: Creature) { return codex.level(c.def.id) >= 2 ? `The ${c.def.name}` : 'The animal'; }
  private get protectedSuit() { return this.game.settings.creative.damageProtection; }

  /** move the crew member a little, over a few frames, stopping short of anything solid */
  private shove(from: THREE.Vector3, dist: number, sideways = 0) {
    const p = this.game.player.pos;
    _v.copy(p).sub(from).setY(0);
    if (_v.lengthSq() < 1e-4) _v.set(1, 0, 0);
    _v.normalize();
    if (sideways) _v.applyAxisAngle(UP, sideways);
    this.push = { v: _v.clone().multiplyScalar(dist), left: 0.3 };
    this.game.renderer.shake = 0.018;
  }

  private act(c: Creature, what: LyAct) {
    const g = this.game, P = g.player.pos;
    const near = c.pos.distanceTo(P);
    const head = c.centre(_u).clone();
    switch (what) {
      case 'bleat': this.sfx('bloom_bleat', head); break;
      case 'click': this.sfx('bloom_click', head); break;
      case 'shove':
        this.sfx('thud', head, 0.6);
        if (near < 2) { this.shove(c.pos, 0.7); ui.toast(`${this.name(c)} gives you a low head shove: back off.`, 'warn', 4); mission.note(`Shoved by a ${c.def.name} on Lyravia (no injury).`); }
        break;
      case 'flick':
        this.sfx('bloom_click', head);
        if (near < 2) { this.foul = Math.max(this.foul, 0.18); ui.toast(`${this.name(c)} flicks its tongue across your visor: a warning, nothing more.`, 'warn', 4); }
        break;
      case 'stamp':
        this.sfx('thud', c.pos, 0.8);
        g.renderer.shake = 0.012;
        if (near < 3) ui.toast(`${this.name(c)} stamps: a warning. Give it room.`, 'warn', 4);
        break;
      case 'eat': {
        this.sfx(c.def.id === 'blub' ? 'plip' : 'bloom_click', head);
        codex.fed(c.def.id);
        mission.note(`Fed a ${c.def.name} a mineral tablet from the sample kit.`);
        ui.toast(`${this.name(c)} takes the mineral tablet.`, 'good', 4);
        this.offerAt = null;
        break;
      }
      case 'chirp': this.sfx('blub_chirp', head); break;
      case 'squeak': this.sfx('blub_squeak', head); break;
      case 'call': {
        this.sfx('chor_call', head);
        this.heard(c);
        // another Chorister answers from far off (wherever it is, loaded or not)
        const others = this.eco.of('chorister').filter((i) => i.alive && i.id !== c.id && i.pos.distanceTo(c.pos) < 1400);
        if (others.length) {
          const o = others[Math.floor(hashRand(c.id, Math.floor(this.time)) * others.length)];
          this.later(1.8 + hashRand(o.id, Math.floor(this.time)) * 2.5, () => {
            const live = this.eco.live.get(o.id);
            const at = live ? live.centre(_w).clone() : o.pos.clone().setY(o.pos.y + 2);
            this.sfx('chor_answer', at);
            if (live) { this.heard(live); if (this.time - live.seenT < 2) codex.observe('chorister', 'answer'); }
            else if (this.time - c.seenT < 5 || c.centre(_w).distanceTo(P) < 300) codex.observe('chorister', 'answer');
          });
        }
        break;
      }
      case 'warncall': {
        this.sfx('chor_warn', head);
        this.event('warn', c.pos, 0.8, 150, 4);
        this.heard(c);
        const o = this.eco.of('chorister').find((i) => i.alive && i.id !== c.id && i.pos.distanceTo(c.pos) < 1400);
        if (o) this.later(2.5, () => { const live = this.eco.live.get(o.id); this.sfx('chor_warn', live ? live.centre(_w).clone() : o.pos.clone()); if (live) this.event('warn', live.pos, 0.8, 150, 4); });
        break;
      }
      case 'bellow': this.sfx('chor_bellow', head); this.event('bellow', c.pos, 0.5, 25); this.heard(c); break;
      case 'hum': this.sfx('chor_hum', head); this.hums.set(c.id, { pos: c.pos.clone(), t: this.time }); break;
      case 'sidepush':
        if (near < 2.4) { this.shove(c.pos, 0.8, Math.PI / 2 * (hashRand(c.id, Math.floor(this.time)) < 0.5 ? 1 : -1)); ui.toast(`${this.name(c)} pushes you aside with a long arm and steps away.`, 'warn', 4); }
        break;
      case 'monohum': this.sfx('mono_hum', head); break;
      case 'monotone': this.sfx('mono_tone', head, 0.6); break;
      case 'reply':
        c.aux.replyT = this.time;
        for (let i = 0; i < 3; i++) this.later(i * 0.4, () => this.sfx('mono_tone', c.centre(_w).clone()));
        ui.toast(`${this.name(c)} answers your rhythm with three pulses of light.`, 'good', 4);
        break;
      case 'flicker': {
        this.sfx('mono_pulse', head);
        c.aux.flashT = this.time;
        this.event('pulse', c.pos, 0.6, 15);
        this.emAt(c.pos, 0.6, 40, 2);
        // a bright flicker: dazzling if looked at from close by
        const cam = g.renderer.camera;
        cam.getWorldDirection(_v);
        _w.copy(head).sub(cam.getWorldPosition(new THREE.Vector3()));
        const dist = _w.length();
        const looking = _w.normalize().dot(_v) > 0.7;
        if (dist < 12 && looking && !g.settings.comfort?.reducedFlashing) g.renderer.flash.set(0.55, 0.9, 0.8).multiplyScalar(clamp(1.4 - dist / 10, 0.3, 1.2));
        if (near < 2.3) {
          if (this.protectedSuit) ui.toast(`${this.name(c)} sends a grounded pulse · Creative Mode: no effect`, 'warn', 4);
          else { this.jamT = Math.max(this.jamT, 4); g.renderer.shake = 0.01; ui.toast(`A grounded pulse tingles through your boots: suit insulation held. Sensors resetting.`, 'warn', 5); mission.note(`A ${c.def.name} answered persistent disturbance with a grounded pulse (no injury).`); }
        }
        break;
      }
      case 'veilhum': this.sfx('veil_hum', head); this.sfx('veil_crackle', head, 0.5); break;
      case 'moan': this.sfx('veil_moan', head); break;
      case 'glide': this.sfx('veil_moan', head); this.event('pulse', c.pos, 0.4, 20); break;
      case 'lash': {
        this.sfx('veil_lash', head);
        c.aux.lashT = this.time;
        if (Math.hypot(P.x - c.pos.x, P.z - c.pos.z) < 3.1) {
          if (this.protectedSuit) ui.toast(`${this.name(c)} lashes out with a tendril · Creative Mode: no injury`, 'warn', 4);
          else {
            this.shove(c.pos, 0.9);
            g.renderer.shake = 0.03;
            this.jamT = Math.max(this.jamT, 3);
            ui.toast(`${this.name(c)}'s tendril lashes your suit. No breach: back away from it.`, 'warn', 5);
            mission.note(`Lashed by a ${c.def.name} after its warning posture (suit intact).`);
          }
        } else ui.toast(`${this.name(c)} lashes the air where you stood.`, 'info', 3);
        break;
      }
      case 'discharge': {
        this.sfx('veil_discharge', head);
        c.aux.dischargeT = this.time;
        this.emAt(c.pos, 1, 30, 3);
        this.event('pulse', c.pos, 0.5, 25);
        if (near < 6.5) {
          if (this.protectedSuit) ui.toast(`${this.name(c)} releases a discharge field · Creative Mode: no effect`, 'warn', 4);
          else { this.jamT = Math.max(this.jamT, 12); ui.toast('Discharge field: suit sensors jammed for a few seconds. Back away.', 'warn', 5); mission.note(`Caught in a ${c.def.name}'s discharge field: suit sensors jammed for 12 s.`); }
        }
        break;
      }
      case 'croak': this.sfx('slab_croak', head); break;
      case 'shellclick': this.sfx('slab_click', head); break;
      case 'slabshove':
        this.sfx('thud', head, 0.5);
        if (near < 1.9) { this.shove(c.pos, 0.5); ui.toast(`${this.name(c)} shoves you with its forehead plate.`, 'warn', 4); }
        break;
      case 'spray': {
        this.sfx('slab_spray', head);
        // the droplets fly from the snout toward the crew member
        c.centre(_v).addScaledVector(c.fwd, c.length * 0.55);
        _w.copy(g.player.pos).setY(g.player.pos.y + 1.5).sub(_v).normalize();
        this.emitSpray(_v, _w);
        _u.copy(P).sub(c.pos).setY(0).normalize();
        if (near < 2.7 && _u.dot(c.fwd) > 0.3) {
          this.foul = Math.max(this.foul, 0.88);
          ui.toast('Mucus across your visor: wipe it clean (Z, or the Wipe button).', 'warn', 5);
          mission.note(`Sprayed with defensive mucus by a ${c.def.name} (harmless; visor fouled).`);
        }
        break;
      }
    }
  }

  /** a recording in progress catches a call within earshot */
  private heard(c: Creature) {
    if (!this.rec || this.time > this.rec.until) return;
    if (c.pos.distanceTo(this.game.player.pos) > 700) return;
    this.rec = null;
    codex.recording(c.def.id);
    codex.observe(c.def.id, 'calls');
    ui.toast(`Call recorded: ${c.def.name}, ${(c.pos.distanceTo(this.game.player.pos)).toFixed(0)} m away`, 'good', 5);
    mission.note(`Recorded a ${c.def.name} call on Lyravia.`);
    bus.emit('sfx', { id: 'chime', ui: true });
  }

  private emitSpray(from: THREE.Vector3, dir: THREE.Vector3) {
    const s = this.spray;
    let n = 0;
    for (let i = 0; i < s.age.length && n < 70; i++) {
      if (s.age[i] < 1.2) continue;
      n++;
      s.age[i] = 0;
      s.pos.set([from.x, from.y, from.z], i * 3);
      const sp = 3 + Math.random() * 3;
      s.vel.set([(dir.x + (Math.random() - 0.5) * 0.5) * sp, (dir.y + 0.15 + (Math.random() - 0.5) * 0.4) * sp, (dir.z + (Math.random() - 0.5) * 0.5) * sp], i * 3);
    }
  }

  // ============================================================================================ each animal near the crew
  protected override decorate(c: Creature) {
    const own = OWN_MATS[c.def.id];
    if (own) {
      const mats: Record<string, { m: Mat; ei: number; rough: number; color: THREE.Color }> = {};
      const done = new Map<THREE.Material, THREE.Material>();
      c.root.traverse((o) => {
        const mesh = o as THREE.Mesh;
        if (!mesh.isMesh) return;
        const one = (m: THREE.Material) => {
          if (!own.includes(m.name)) return m;
          let cl = done.get(m);
          if (!cl) {
            cl = m.clone();
            cl.onBeforeCompile = m.onBeforeCompile;
            cl.customProgramCacheKey = m.customProgramCacheKey;
            done.set(m, cl);
            const sm = cl as Mat;
            mats[m.name] = { m: sm, ei: sm.emissiveIntensity ?? 1, rough: sm.roughness ?? 0.5, color: sm.color?.clone() ?? new THREE.Color(1, 1, 1) };
          }
          return cl;
        };
        mesh.material = Array.isArray(mesh.material) ? mesh.material.map(one) : one(mesh.material);
      });
      c.aux.mats = mats;
    }
    if (c.def.id === 'veilwalker') {
      const m = new THREE.ShaderMaterial({ vertexShader: HALO_VERT, fragmentShader: HALO_FRAG, uniforms: { uK: { value: 0 }, uT: { value: 0 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });
      const halo = new THREE.Mesh(this.haloGeo, m);
      halo.position.set(0, 1.9, 0);
      halo.scale.set(1.6, 2.1, 1.6);
      halo.visible = false;
      halo.frustumCulled = false;
      c.root.add(halo);
      c.aux.halo = halo;
    }
    c.aux.ph = hashRand(c.id, 77) * Math.PI * 2;
    // which side of the body each chain hangs from (rest pose): antennae and tendrils spread outward
    c.root.updateMatrixWorld(true);
    const side: Record<string, number> = {};
    for (const [prefix, chain] of c.rig.chains) side[prefix] = Math.sign(c.root.worldToLocal(chain[0].bone.getWorldPosition(new THREE.Vector3())).x) || 1;
    c.aux.side = side;
    c.pose = (cr, dt, H) => this.pose(cr, dt, H);
  }

  private undecorate(c: Creature) {
    const b = this.bodies.get(c.id);
    if (b) { this.zone.phys.world.removeRigidBody(b); this.bodies.delete(c.id); }
    const mats = c.aux.mats as Record<string, { m: Mat }> | undefined;
    if (mats) for (const k in mats) mats[k].m.dispose();
    const halo = c.aux.halo as THREE.Mesh | undefined;
    if (halo) (halo.material as THREE.Material).dispose();
    if (this.target === c) this.target = null;
  }

  /** each species' own movement on top of its walk: blossoms, tongue, ears, antlers, the cube's light, tendrils */
  private pose(c: Creature, dt: number, H: Habitat) {
    const rig = c.rig, a = c.aux, t = this.time;
    const ease = (k: string, want: number, rate: number) => (a[k] = (a[k] ?? want) + (want - (a[k] ?? want)) * Math.min(1, dt * rate));
    switch (c.def.id) {
      case 'bloomback': {
        // blossoms droop and fold at night or in fright; the tongue hangs, or licks the ground while grazing
        const open = ease('open', c.display, 0.5);
        for (const [prefix, chain] of rig.chainsLike('flw')) {
          rig.curl(prefix, (1 - open) * 1.15, 0, 0, 'right');
          chain[chain.length - 1]?.bone.scale.setScalar(0.7 + 0.3 * open);
        }
        const tg = ease('tg', a.tongue ?? 0.25, 3);
        const ch = rig.chains.get('tongue');
        if (ch) {
          ch[0].bone.scale.setScalar(0.45 + 0.55 * tg);
          rig.curl('tongue', 0.35 * tg, t * 7, 0.35 * tg, 'right');
        }
        break;
      }
      case 'blub': {
        // ears swivel toward sounds when it pauses; flattened back when it crouches
        const listen = ease('listen', c.state === 'idle' ? 1 : 0, 3);
        const crouch = ease('crouch', c.hidden, 5);
        rig.turn(rig.chains.get('earL')?.[0], 'up', listen * 0.55 * Math.sin(t * 1.7 + a.ph));
        rig.turn(rig.chains.get('earR')?.[0], 'up', listen * 0.55 * Math.sin(t * 1.3 + a.ph + 2));
        rig.curl('earL', -1.0 * crouch, 0, 0, 'right');
        rig.curl('earR', -1.0 * crouch, 0, 0, 'right');
        if (crouch > 0.01 && c.hopT === 0) c.root.scale.set(c.scale * (1 + 0.08 * crouch), c.scale * (1 - 0.2 * crouch), c.scale * (1 + 0.08 * crouch));
        // over shallow water it bounces off the surface
        const d = this.depthAt(c.pos.x, c.pos.z);
        if (d > 0.02) {
          const s = this.surface(c.pos.x, c.pos.z)!;
          c.root.position.y = Math.max(c.root.position.y, s + 0.02 + c.rise);
          if (this.time - c.seenT < 1) codex.observe('blub', 'poolhop');
        }
        if (a.landT !== a.landSeen) {
          a.landSeen = a.landT;
          if (c.pos.distanceTo(this.game.player.pos) < 14) this.sfx(d > 0.02 ? 'plip' : 'blub_hop', c.pos, 0.7);
        }
        break;
      }
      case 'chorister': {
        // arms swing against the stride; the display raises arms and sweeps the antlers; listening lifts them a little
        const k = Math.min(1, c.speed / c.def.speed.cruise);
        const disp = ease('disp', c.display, 2.5);
        const lis = ease('lis', c.state === 'idle' && /listening/.test(c.doing) ? 1 : 0, 1);
        const sw = Math.sin(H.time * c.def.motion.legs!.hz * Math.PI * Math.max(0.3, Math.min(1.5, k)));
        rig.turn(rig.chains.get('armL')?.[0], 'right', 0.28 * k * sw);
        rig.turn(rig.chains.get('armR')?.[0], 'right', -0.28 * k * sw);
        rig.turn(rig.chains.get('armL')?.[0], 'fwd', -0.9 * disp);
        rig.turn(rig.chains.get('armR')?.[0], 'fwd', 0.9 * disp);
        const sweep = disp * 0.35 * Math.sin(t * 2.4);
        rig.turn(rig.chains.get('antL')?.[0], 'up', sweep);
        rig.turn(rig.chains.get('antR')?.[0], 'up', sweep);
        rig.turn(rig.chains.get('antL')?.[0], 'fwd', -(0.25 * disp + 0.12 * lis));
        rig.turn(rig.chains.get('antR')?.[0], 'fwd', 0.25 * disp + 0.12 * lis);
        break;
      }
      case 'monolith': {
        // the cube's pulse: a slow beat that pulls into step with its group's; brighter and humming in warning,
        // fluttering at electromagnetic activity, dim when drained, three flashes in answer, a burst in the flicker
        const grp = this.eco.members(c.groupId);
        let pull = 0;
        for (const m of grp) if (m !== c && m.aux.ph !== undefined) pull += Math.sin(m.aux.ph - a.ph);
        a.ph += dt * ((Math.PI * 2) / 5.5 + 0.35 * pull);
        let k = 0.45 + 0.55 * Math.pow(Math.max(0, Math.cos(a.ph)), 4);
        if (a.dormant) k *= 0.12;
        k += (a.warn ?? 0) * (2.2 + 0.6 * Math.sin(t * 18));
        k += (a.em ?? 0) * (0.8 + 0.8 * Math.sin(t * 26));
        if (a.replyT !== undefined) { const r = t - a.replyT; if (r < 1.2) k += 3 * Math.max(0, 1 - Math.abs(((r % 0.4) - 0.1) / 0.1)); }
        if (a.flashT !== undefined) { const r = t - a.flashT; if (r < 0.6) k += 9 * Math.exp(-r * 6); }
        const mats = a.mats as Record<string, { m: Mat; ei: number }> | undefined;
        if (mats) for (const n of ['ly_mono_cube', 'ly_mono_core', 'ly_glow']) { const x = mats[n]; if (x) x.m.emissiveIntensity = x.ei * k; }
        if (grp.length > 1 && this.time - c.seenT < 1 && grp.filter((m) => this.time - m.seenT < 1).length > 1) codex.observe('monolith', 'syncpulse');
        // stone steps
        if (c.speed > 0.05) {
          a.stepT = (a.stepT ?? 0) - dt;
          if (a.stepT <= 0) { a.stepT = 1 / (c.def.motion.legs!.hz * 2); if (c.pos.distanceTo(this.game.player.pos) < 14) this.sfx('mono_step', c.pos, 0.7); }
        }
        break;
      }
      case 'veilwalker': {
        // antennae lift and spread in warning; tendril tips light; tendrils splay to sample the air or build a field;
        // one tendril whips forward in a lash
        const disp = ease('disp', c.display, 2);
        const splay = ease('spl', a.splay ?? 0, 1.5);
        const side = a.side as Record<string, number>;
        for (const [prefix, chain] of rig.chainsLike('ant')) {
          rig.turn(chain[0], 'fwd', -(side[prefix] ?? 1) * 0.35 * disp);
          rig.turn(chain[0], 'right', -0.3 * disp);
        }
        rig.chainsLike('ten').forEach(([prefix, chain], i) => {
          rig.turn(chain[0], 'fwd', -(side[prefix] ?? 1) * 0.45 * splay);
          rig.turn(chain[0], 'right', (i - 1.5) * 0.18 * splay);
        });
        if (a.lashT !== undefined && t - a.lashT < 0.7) {
          const u = (t - a.lashT) / 0.7;
          rig.curl('ten0_', 1.9 * Math.sin(u * Math.PI), 0, 0, 'right');
        }
        const mats = a.mats as Record<string, { m: Mat; ei: number }> | undefined;
        const night = 1 - clamp((this.zone.sky.sunDir.y + 0.05) / 0.3, 0, 1);
        if (mats) {
          if (mats.ly_tendril) mats.ly_tendril.m.emissiveIntensity = mats.ly_tendril.ei * (1 + 0.6 * night + 3.5 * disp + 2 * splay);
          if (mats.ly_glow) mats.ly_glow.m.emissiveIntensity = mats.ly_glow.ei * (1 + 2.5 * disp);
          if (mats.ly_eye_glow) mats.ly_eye_glow.m.emissiveIntensity = mats.ly_eye_glow.ei * (1 + 1.5 * disp);
        }
        const halo = a.halo as THREE.Mesh | undefined;
        if (halo) {
          // a faint electric halo in warning and at night; the discharge field builds up and spreads out
          let hk = 0.035 * disp + 0.015 * night;
          if (c.state === 'attack' && a.act === 'discharge') hk += 0.45 * splay;
          if (a.dischargeT !== undefined && t - a.dischargeT < 1.5) { const r = t - a.dischargeT; hk += 0.9 * Math.exp(-r * 2.5); halo.scale.setScalar(1.6 + 4 * Math.min(1, r / 1.2)); halo.scale.y *= 1.3; }
          else halo.scale.set(1.6, 2.1, 1.6);
          const m = halo.material as THREE.ShaderMaterial;
          m.uniforms.uK.value = hk;
          m.uniforms.uT.value = t;
          halo.visible = hk > 0.01;
        }
        break;
      }
      case 'slabber': {
        // hunched or half-buried: drawn down into the ground; wet and glossy after the water, drying slowly
        const down = ease('down', c.state === 'rest' ? 0.2 : c.hidden * 0.08, 2);
        c.root.position.addScaledVector(c.up, -down * c.scale);
        if (c.state === 'hide') c.root.scale.y = c.scale * 0.93;
        const wet = this.depthAt(c.pos.x, c.pos.z) > 0.05 ? 1 : Math.max(0, (a.wet ?? 0) - dt / 40);
        a.wet = wet;
        const mats = a.mats as Record<string, { m: Mat; rough: number; color: THREE.Color }> | undefined;
        const sk = mats?.cr_slabber;
        if (sk) { sk.m.roughness = sk.rough * (1 - 0.65 * wet); sk.m.color.copy(sk.color).multiplyScalar(1 - 0.22 * wet); }
        break;
      }
    }
  }

  // ============================================================================================ the scanner's card
  protected override scanned(c: Creature) {
    const s = c.def.scan!;
    const lv = codex.level(c.def.id);
    const mass = s.mass * Math.pow(c.length / c.def.built, 3);
    const conf = lv >= 4 ? 'High · species studied' : lv >= 3 ? 'Moderate · behaviour documented' : 'Low · first records';
    const hz = `${s.hazard[0]} of 4`;
    ui.set({ scanCard: {
      common: c.def.name, latin: c.def.latin, ref: s.ref, behaviour: c.doing ? c.doing[0].toUpperCase() + c.doing.slice(1) : '—',
      mass: `≈ ${mass < 20 ? mass.toFixed(1) : Math.round(mass)} kg (±25 %) · ${c.length.toFixed(c.length < 1 ? 2 : 1)} m`, niche: s.niche,
      hazard: `${hz} · ${s.hazard[1]}`, confidence: `${conf} (speculative species)`, until: performance.now() + 11000,
    } });
    c.aux.scanned = this.time;
    mission.note(`Scanned a ${c.def.name} (${s.ref}): ${c.doing}.`);
  }

  // ============================================================================================ update
  override update(dt: number) {
    super.update(dt);
    if (!this.ready) return;
    const g = this.game, flight = g.services.flight as Flight;
    // pending delayed acts (answers to calls, flashes)
    if (this.pending.length) { const due = this.pending.filter((p) => p.at <= this.time); this.pending = this.pending.filter((p) => p.at > this.time); for (const p of due) p.fn(); }
    this.events = this.events.filter((e) => this.time - e.t < e.life);
    this.ems = this.ems.filter((e) => this.time - e.t < e.life);
    // an engine burning nearby: a blast the animals hear and feel
    this.blastT -= dt;
    const craft = flight.craft;
    if (craft && g.zone === this.zone && this.blastT <= 0) {
      const k = Math.max(craft.throttle, craft.lift);
      const p = craft.root.position;
      if (k > 0.15 && p.length() < 3000) { this.blastT = 0.5; this.event('blast', p, 1, 380, 1.2); this.emAt(p, 1, 90, 1.2); }
    }
    // the scanner at work: a faint field round the crew member
    if (this.scanning) this.emAt(g.player.pos, 0.45, 12, 0.2);
    this.fieldWork(dt);
    this.suitEffects(dt);
    this.updateBodies();
    this.updateSpray(dt);
    if (!this.introduced && g.zone === this.zone && !flight.craft) {
      this.introduced = true;
      if (!story.has('lyravia_life')) {
        story.set('lyravia_life');
        mission.note('Lyravia: six native species live round the landing zones (original speculative designs). Observe, scan and photograph them; keep your distance when one warns you.');
        ui.toast('Look at an animal for field actions: 1 observe · 2 photograph · 3 offer food / record / tap · R scan · J codex', 'info', 9);
      }
    }
  }

  /** which animal the crew member is looking at, and the field actions on offer for it */
  private fieldWork(dt: number) {
    const g = this.game, flight = g.services.flight as Flight;
    const onFoot = g.zone === this.zone && !flight.craft && !g.uiFocus && g.player.mode !== 'seated';
    const cam = g.renderer.camera, camP = cam.getWorldPosition(new THREE.Vector3()), dir = cam.getWorldDirection(new THREE.Vector3());
    let best: Creature | null = null, ba = 1e9;
    if (onFoot) for (const c of this.eco.live.values()) {
      if (this.time - c.seenT > 0.8) continue;
      c.centre(_v).sub(camP);
      const d = _v.length();
      if (d > 60) continue;
      const ang = Math.acos(clamp(_v.dot(dir) / d, -1, 1));
      const tol = clamp(Math.atan2(c.length * 0.6, d), 0.06, 0.35);
      if (ang < tol && ang / tol < ba) { ba = ang / tol; best = c; }
    }
    this.target = best;
    const c = best;
    const d = c ? c.centre(_v).distanceTo(camP) : 1e9;
    const items: { key: string; label: string; action: string; short?: string }[] = [];
    if (c) {
      if (d < 30) items.push(this.obs ? { key: '1', label: `Observing ${Math.min(99, Math.round((this.obs.t / 3) * 100))} %`, short: `${Math.min(99, Math.round((this.obs.t / 3) * 100))} %`, action: 'field1' } : { key: '1', label: 'Observe', action: 'field1' });
      if (d < 50) items.push({ key: '2', label: 'Photograph', short: 'Photo', action: 'field2' });
      const third = c.def.id === 'bloomback' && d < 12 ? (this.offerAt ? 'Holding out food' : 'Offer food')
        : c.def.id === 'blub' && d < 10 ? (this.offerAt ? 'Holding out a tablet' : 'Feed safely')
        : c.def.id === 'chorister' && d < 150 ? (this.rec ? 'Recording…' : 'Record calls')
        : c.def.id === 'monolith' && d < 30 ? 'Tap the ground' : '';
      const SHORT: Record<string, string> = { 'Offer food': 'Feed', 'Feed safely': 'Feed', 'Holding out food': 'Holding', 'Holding out a tablet': 'Holding', 'Record calls': 'Record', 'Recording…': 'Listening', 'Tap the ground': 'Tap' };
      if (third) items.push({ key: '3', label: third, short: SHORT[third], action: 'field3' });
      if (d < this.scanRange() + c.length * 0.5) items.push({ key: 'R', label: 'Scan', action: 'scan' });
    }
    if (this.foul > 0.05 && onFoot) items.push({ key: 'Z', label: 'Wipe visor', short: 'Wipe', action: 'wipe' });
    ui.set({ field: items.length && onFoot ? { name: c ? (codex.level(c.def.id) >= 2 ? c.def.name : 'Unidentified animal') : 'Visor', items } : null });
    if (!onFoot) { this.obs = null; return; }
    const inp = g.input;
    if (c && inp.pressed('field1') && d < 30 && !this.obs) { this.obs = { c, t: 0 }; bus.emit('sfx', { id: 'beep', ui: true, gain: 0.4 }); }
    if (c && inp.pressed('field2') && d < 50) this.photograph(c);
    if (c && inp.pressed('field3')) this.third(c, d);
    if (inp.pressed('wipe') && this.foul > 0.02) { this.foul = Math.max(0, this.foul - 0.36); bus.emit('sfx', { id: 'wipe', ui: true }); }
    // observing: keep the animal in view for three seconds
    const o = this.obs;
    if (o) {
      if (!this.eco.live.has(o.c.id) || this.target !== o.c) { this.obs = null; ui.toast('Observation interrupted: keep the animal in view', 'warn', 3); }
      else {
        o.t += dt;
        if (o.t >= 3) {
          this.obs = null;
          const key = o.c.aux.obsKey as string | undefined;
          if (key) codex.observe(o.c.def.id, key);
          const name = codex.level(o.c.def.id) >= 2 ? o.c.def.name : 'Unidentified animal';
          mission.note(`Field note, Lyravia: ${name}, ${o.c.doing}.`);
          ui.toast(`Field note logged · ${name}: ${o.c.doing}`, 'good', 5);
          bus.emit('sfx', { id: 'chime', ui: true });
        }
      }
    }
    // food held out expires or is put away when the crew member walks off
    if (this.offerAt && (this.time - this.offerAt.t > 25 || this.offerAt.pos.distanceTo(g.player.pos) > 2.5)) { this.offerAt = null; ui.toast('You put the tablet back in the kit.', 'info', 3); }
    if (this.rec && this.time > this.rec.until) { this.rec = null; ui.toast('Recording stopped: no call heard', 'info', 3); }
  }

  private photograph(c: Creature) {
    const g = this.game;
    bus.emit('sfx', { id: 'shutter', ui: true });
    const id = c.def.id, ind = c.id, size = c.length;
    g.renderer.capture((canvas) => {
      let url = '';
      try {
        const cv = document.createElement('canvas');
        cv.width = 320; cv.height = 180;
        const W = canvas.width, H = canvas.height;
        const sw = Math.min(W, (H * 16) / 9), sh = (sw * 9) / 16;
        cv.getContext('2d')!.drawImage(canvas, (W - sw) / 2, (H - sh) / 2, sw, sh, 0, 0, 320, 180);
        url = cv.toDataURL('image/jpeg', 0.78);
      } catch { /* the picture could not be read back */ }
      codex.photograph(id, ind, size, url);
    });
    if (!g.settings.comfort?.reducedFlashing) g.renderer.flash.set(0.12, 0.12, 0.12);
    const name = codex.level(id) >= 2 ? c.def.name : 'an unidentified animal';
    ui.toast(`Photograph saved to the field codex: ${name}`, 'good', 4);
    mission.note(`Photographed ${name} on Lyravia: ${c.doing}.`);
  }

  private third(c: Creature, d: number) {
    const g = this.game, P = g.player.pos;
    if ((c.def.id === 'bloomback' && d < 12) || (c.def.id === 'blub' && d < 10)) {
      if (this.offerAt) return;
      g.player.forward(_v).setY(0);
      if (_v.lengthSq() < 1e-4) _v.set(0, 0, -1);
      _v.normalize();
      const pos = P.clone().addScaledVector(_v, 0.7);
      pos.y = this.ground(pos.x, pos.z);
      this.offerAt = { pos, t: this.time, who: c.def.id };
      bus.emit('sfx', { id: 'toggle', ui: true, gain: 0.5 });
      ui.toast(c.def.id === 'blub' ? 'You hold out a mineral tablet (safe for them: no human food). Stay still.' : 'You hold out a lick of mineral salt from the sample kit. Stay still.', 'info', 5);
      return;
    }
    if (c.def.id === 'chorister') {
      if (this.rec) return;
      this.rec = { until: this.time + 25 };
      // a calm animal is likely to call again soon
      if (c.state !== 'warn') c.aux.callAt = Math.min(c.aux.callAt ?? 1e9, this.time + 3 + hashRand(c.id, Math.floor(this.time)) * 6);
      bus.emit('sfx', { id: 'beep', ui: true, gain: 0.5 });
      ui.toast('Recording: listening for Chorister calls (25 s)', 'info', 4);
      return;
    }
    if (c.def.id === 'monolith' && d < 30) {
      this.tapAt = { pos: P.clone(), t: this.time };
      this.sfx('tap_ground', P);
      ui.toast('You tap a slow rhythm on the ground with your boot.', 'info', 4);
    }
  }

  /** the visor fouled by mucus (clearing slowly, or wiped), jammed suit sensors, a push in progress */
  private suitEffects(dt: number) {
    const g = this.game;
    this.foul = Math.max(0, this.foul - dt * 0.028);
    this.jamT = Math.max(0, this.jamT - dt);
    const jam = this.jamT > 0 ? Math.min(1, this.jamT / 2) * (0.75 + 0.25 * Math.sin(this.time * 40)) : 0;
    ui.set({ foul: Math.round(this.foul * 50) / 50, jam: Math.round(jam * 10) / 10 });
    if (g.renderer.flash.lengthSq() > 0) { g.renderer.flash.multiplyScalar(Math.exp(-dt * 3)); if (g.renderer.flash.length() < 0.003) g.renderer.flash.set(0, 0, 0); }
    const p = this.push;
    if (p) {
      const k = Math.min(1, dt / p.left);
      _v.copy(p.v).multiplyScalar(k);
      const len = _v.length();
      _w.copy(g.player.pos).setY(g.player.pos.y + 0.9);
      if (len > 1e-4 && !this.zone.phys.raycast(_w, _u.copy(_v).divideScalar(len), len + 0.45)) g.player.carry(_v);
      p.v.multiplyScalar(1 - k);
      p.left -= dt;
      if (p.left <= 0) this.push = null;
    }
  }

  /** solid bodies for the animals near the crew member (so one cannot walk through them) */
  private updateBodies() {
    const P = this.game.player.pos, world = this.zone.phys.world;
    for (const c of this.eco.live.values()) {
      const b = BODY[c.def.id];
      if (!b) continue;
      const near = c.pos.distanceTo(P) < 30;
      let body = this.bodies.get(c.id);
      if (near && !body) {
        body = world.createRigidBody(RAPIER.RigidBodyDesc.fixed());
        const s = c.scale;
        world.createCollider(RAPIER.ColliderDesc.cuboid(b.half[0] * s, b.half[1] * s, b.half[2] * s).setTranslation(0, b.y * s, 0).setCollisionGroups(groups(GROUP.NPC, 0xffff & ~GROUP.NPC)), body);
        this.bodies.set(c.id, body);
      } else if (!near && body) { world.removeRigidBody(body); this.bodies.delete(c.id); continue; }
      if (body) {
        body.setTranslation(c.root.position, false);
        _q.copy(c.root.quaternion);
        body.setRotation(_q, false);
      }
    }
  }

  private updateSpray(dt: number) {
    const s = this.spray;
    let any = false;
    for (let i = 0; i < s.age.length; i++) {
      if (s.age[i] >= 1.2) continue;
      any = true;
      s.age[i] += dt;
      const k = i * 3;
      s.vel[k + 1] -= 9.4 * dt;
      s.pos[k] += s.vel[k] * dt; s.pos[k + 1] += s.vel[k + 1] * dt; s.pos[k + 2] += s.vel[k + 2] * dt;
      if (s.age[i] >= 1.2) s.pos[k + 1] = -1e5;
    }
    if (any) (s.pts.geometry.attributes.position as THREE.BufferAttribute).needsUpdate = true;
    s.pts.visible = any;
  }

  /** the lake and the pools near this landing zone (zone coordinates), for the codex and tests */
  waters() {
    return [{ x: LY_LAKE.x - this.ox, z: LY_LAKE.z - this.oz, r: LY_LAKE.r }, ...LY_POOLS.map((p) => ({ x: p.x - this.ox, z: p.z - this.oz, r: p.r }))];
  }

  protected save() { SAVED[this.site] = this.eco.serialize(); }

  override dispose() {
    for (const b of this.bodies.values()) this.zone.phys.world.removeRigidBody(b);
    this.bodies.clear();
    this.spray.pts.geometry.dispose();
    this.spray.mat.dispose();
    this.haloGeo.dispose();
    ui.set({ field: null, foul: 0, jam: 0 });
    super.dispose();
  }
}
