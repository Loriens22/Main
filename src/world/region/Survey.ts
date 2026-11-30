import * as THREE from 'three';
import type { RegionEnv } from './RegionEnv';
import { placeAt } from './Region';
import { assets, type Model } from '../../render/Assets';
import { ui } from '../../ui/store';
import { bus } from '../../core/events';
import { clamp, hash2 } from '../../core/math';
import { mission } from '../../mission/Mission';
import type { Flight } from '../../vehicles/Flight';
import type { SurfaceZone } from '../space/SurfaceZone';

/*
 * The field survey of a lifeless world (Part 2 directive, sections 22-24: Cindervale, Verdantis, Nivalith): what the
 * crew member can do there on foot, besides walking it. Looking at a rock formation, a plant, the ground, a liquid,
 * a piece of equipment, one of the two stars or the aurora puts the field actions on offer:
 *
 *   1  survey: three seconds of measurement (a formation's height and lean, a mineral layer's sequence, a plant's
 *      pigment; the two stars' spectra side by side; the aurora's photometry), logged as a field note
 *   2  photograph, kept in the survey log
 *   3  take a sample (rock chip, crust, sand, ice core, soil, brine, water), run a fluorescence test on a glowing
 *      plant, read a station's logged data; with nothing in view, drop an emergency beacon
 *   R  scan: the instrument card of what is in view
 *
 * Instruments read radiation, wind and visibility all the time (the HUD), and a weather reading or an air sample
 * (1 with nothing in view). Gusts that lower the visibility bring up the bearing to the pod and the beacons'
 * lights; the world's objectives (scan mineral layers, sample, survey the spires, compare the stars...) are ticked
 * off in the survey log (the codex's survey pages). No animals: none are generated here.
 */

export type SurveyKind = 'formation' | 'mineral' | 'flora' | 'liquid' | 'sky' | 'equipment' | 'ice';
export interface SurveySubject {
  name: string;
  /** classification (the scan card's second line) */
  cls: string;
  kind: SurveyKind;
  composition: string;
  /** structure, growth or setting (the card's third line) */
  structure: string;
  hazard: string;
  /** field notes; one is logged per survey ({h} height m, {lean} degrees, {t} temperature, {rad} dose rate) */
  notes: string[];
  /** a sample can be taken: what goes in the bag */
  sample?: string;
  /** a glowing plant: the fluorescence test is on offer */
  glow?: boolean;
  /** equipment: its logged data, line by line */
  data?: string[];
  /** height of the model at scale 1 (m), for the measurements */
  size?: number;
}
export type SurveyEvent = 'scan' | 'survey' | 'sample' | 'photo' | 'visit' | 'stars' | 'aurora' | 'fluor' | 'data' | 'beacon' | 'route' | 'air';
export interface SurveyObjective { id: string; text: string; on: SurveyEvent; need: number; subjects?: string[]; distinct?: boolean }
export interface SurveyConfig {
  subjects: Record<string, SurveySubject>;
  /** scatter kinds (RegionFlora) → subject */
  props: Record<string, string>;
  /** fixed pieces (map coordinates): subject, radius and height (m) */
  fixed: { subject: string; x: number; z: number; r: number; h: number }[];
  /** the ground (or rock face) at a map point → subject; slope 0 flat .. 1 vertical */
  ground(x: number, z: number, slope: number): string;
  /** the liquids by water kind → subject */
  liquids: Record<string, string>;
  objectives: SurveyObjective[];
  /** the instruments at a map point: dose rate (µSv/h) and air temperature (°C) */
  readings(x: number, z: number, ctx: { sunY: number; gust: number; activity: number }): { rad: number; temp: number };
  /** air pressure (bar) for the weather reading */
  pressure: number;
  /** footstep sound by ground subject */
  steps: Record<string, string>;
  /** ambient one-shots round the listener: effect id, mean interval (s), gain, distance (m) */
  ambience: { id: string; every: number; gain: [number, number]; dist: [number, number] }[];
  /** the landmarks to visit (place ids) */
  landmarks: string[];
  /** a route to map by walking it: the places it runs through and its length (m) */
  route?: { places: string[]; length: number; label: string };
  /** what the gusts carry (for the warnings): dust, mist, snow */
  gustOf: string;
  intro: string;
}

// ================================================================================================= the survey log
interface SubjectRec { scans: number; surveys: number; samples: number; photos: number; photo?: string; notes: string[]; tests?: number }
interface WorldRec { subjects: Record<string, SubjectRec>; events: Partial<Record<SurveyEvent, string[]>>; done: string[] }

/** what has been surveyed on each lifeless world (kept with the save) */
class SurveyLog {
  worlds: Record<string, WorldRec> = {};
  world(id: string) { return (this.worlds[id] ??= { subjects: {}, events: {}, done: [] }); }
  rec(world: string, subject: string) { return (this.world(world).subjects[subject] ??= { scans: 0, surveys: 0, samples: 0, photos: 0, notes: [] }); }

  /** how far along an objective is */
  progress(world: string, o: SurveyObjective) {
    const list = (this.world(world).events[o.on] ?? []).filter((k) => !o.subjects || o.subjects.includes(k));
    return Math.min(o.need, o.distinct ? new Set(list).size : list.length);
  }

  /** something done in the field: counted toward the objectives */
  event(world: string, objectives: SurveyObjective[], on: SurveyEvent, key: string) {
    const w = this.world(world);
    (w.events[on] ??= []).push(key);
    if ((w.events[on]!.length) > 400) w.events[on] = w.events[on]!.slice(-400);
    for (const o of objectives) {
      if (o.on !== on || w.done.includes(o.id)) continue;
      if (this.progress(world, o) >= o.need) {
        w.done.push(o.id);
        ui.toast(`Survey objective complete: ${o.text}`, 'good', 5);
        mission.note(`Survey objective complete (${world[0].toUpperCase() + world.slice(1)}): ${o.text}.`);
        bus.emit('sfx', { id: 'chime', ui: true });
      }
    }
    bus.emit('survey', { world, on, key });
  }

  serialize() { return this.worlds; }
  deserialize(d: any) { this.worlds = d && typeof d === 'object' ? d : {}; }
}
export const surveyLog = new SurveyLog();

// ================================================================================================= in the field
interface Target { type: 'prop' | 'fixed' | 'ground' | 'liquid' | 'stars' | 'aurora'; subject: string; key: string; pos: THREE.Vector3; dist: number; height: number; lean: number }
interface Beacon { root: THREE.Object3D; glow: THREE.Sprite; t0: number }

const _v = new THREE.Vector3(), _d = new THREE.Vector3(), _p = new THREE.Vector3(), _q = new THREE.Vector3();
const COMPASS = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW'];
const fmtD = (m: number) => (m < 1000 ? `${Math.round(m)} m` : `${(m / 1000).toFixed(1)} km`);

let glowTex: THREE.Texture | null = null;
function glowTexture() {
  if (glowTex) return glowTex;
  const c = document.createElement('canvas'); c.width = c.height = 64;
  const x = c.getContext('2d')!;
  const g = x.createRadialGradient(32, 32, 0, 32, 32, 32);
  g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.15, 'rgba(255,240,220,0.7)'); g.addColorStop(0.45, 'rgba(255,200,150,0.15)'); g.addColorStop(1, 'rgba(255,180,120,0)');
  x.fillStyle = g; x.fillRect(0, 0, 64, 64);
  glowTex = new THREE.CanvasTexture(c);
  return glowTex;
}

export class RegionSurvey {
  private target: Target | null = null;
  private hold: { key: string; act: 'survey' | 'stars' | 'aurora' | 'fluor'; t: number; need: number; tg: Target } | null = null;
  private beacons: Beacon[] = [];
  private beaconModel: Model | null = null;
  private podGlow: THREE.Sprite;
  private group = new THREE.Group();
  private sndT: number[];
  private t = 0;
  private placeT = 0;
  private gusting = false;
  private gpsSet = false;
  private routeLen = 0;
  private routeLast: THREE.Vector3 | null = null;
  private introduced = false;
  private fluor: { m: THREE.MeshStandardMaterial; t: number; base: number } | null = null;

  constructor(private zone: SurfaceZone, private env: RegionEnv, private cfg: SurveyConfig, private world: string, private activity: () => number) {
    this.group.name = `${world}-survey`;
    zone.root.add(this.group);
    this.sndT = cfg.ambience.map((a) => a.every * (0.3 + Math.random()));
    // the pod's own beacon: a light on its mast, seen through the gusts
    this.podGlow = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexture(), color: new THREE.Color(1.6, 0.9, 0.4), blending: THREE.AdditiveBlending, depthWrite: false, fog: false, toneMapped: false }));
    this.podGlow.visible = false;
    this.podGlow.renderOrder = 8;
    this.group.add(this.podGlow);
    void assets.load('field_beacon').then((m) => { this.beaconModel = m; }).catch(() => { /* beacons without their model: the light alone */ });
  }

  get game() { return this.zone.game; }

  /** the instrument readings for the HUD's clocks */
  hud(): { label: string; value: string }[] {
    const g = this.game, P = g.player.pos;
    const [mx, mz] = this.env.toMap(P.x, P.z);
    const r = this.cfg.readings(mx, mz, { sunY: this.zone.sky.sunDir.y, gust: this.env.gust, activity: this.activity() });
    const wd = this.env.windDir;
    // the wind blows toward windDir (x east, z south): it comes from the opposite heading
    const from = Math.atan2(-Math.cos(wd), Math.sin(wd));
    const comp = COMPASS[((Math.round((from / (Math.PI * 2)) * 8) % 8) + 8) % 8];
    const vis = this.env.visibility(this.zone.fogDensity());
    return [
      { label: 'RAD', value: `${r.rad < 1 ? r.rad.toFixed(2) : r.rad.toFixed(1)} µSv/h` },
      { label: 'WIND', value: `${this.env.windSpeed.toFixed(0)} m/s ${comp}` },
      { label: 'VIS', value: vis > 9000 ? '> 9 km' : fmtD(vis) },
    ];
  }

  update(dt: number) {
    this.t += dt;
    const g = this.game, flight = g.services.flight as Flight;
    // on foot and outside: not inside the pod's cabin
    const cr = this.zone.craft.root.position, P = g.player.pos;
    const inPod = Math.hypot(P.x - cr.x, P.z - cr.z) < 3.2 && P.y < cr.y + 7;
    const onFoot = g.zone === this.zone && !flight.craft && !g.uiFocus && g.player.mode !== 'seated' && !inPod;
    this.updateBeacons(dt);
    this.ambience(dt, onFoot);
    this.gusts(onFoot);
    this.updateFluor(dt);
    if (!onFoot) { this.hold = null; this.target = null; ui.set({ field: null }); return; }
    if (!this.introduced) {
      this.introduced = true;
      ui.toast(this.cfg.intro, 'info', 9);
    }
    this.footing(dt);
    this.places(dt);
    this.findTarget();
    this.actions(dt);
  }

  // ----------------------------------------------------------------------------------------------- what is in view
  private findTarget() {
    const g = this.game, env = this.env;
    const cam = g.renderer.camera;
    const P = cam.getWorldPosition(_p), D = cam.getWorldDirection(_d);
    let best: Target | null = null;
    const consider = (x: number, y: number, z: number, r: number, h: number, type: 'prop' | 'fixed', subject: string, key: string, max: number) => {
      // the closest approach of the line of sight to the object's vertical axis, between its foot and its top
      const wx = P.x - x, wy = P.y - y, wz = P.z - z;
      const b = D.y, dd = D.x * wx + D.y * wy + D.z * wz, e = wy;
      const den = Math.max(1e-4, 1 - b * b);
      const s = clamp((e - b * dd) / den, 0, h);
      const t = (x - P.x) * D.x + (y + s - P.y) * D.y + (z - P.z) * D.z;
      if (t < 0.3 || t > max) return;
      const cx = P.x + D.x * t - x, cy = P.y + D.y * t - (y + s), cz = P.z + D.z * t - z;
      const miss = Math.hypot(cx, cy, cz);
      const tol = Math.max(r * 1.25, 0.45) + t * 0.012;
      if (miss > tol || (best && t >= best.dist)) return;
      best = { type, subject, key, pos: new THREE.Vector3(x, y + Math.min(h, 1.6), z), dist: t, height: h, lean: 0 };
    };
    const fl = env.flora;
    if (fl) {
      const kinds = Object.keys(this.cfg.props);
      for (const p of fl.plants(kinds, P.x, P.z, 45)) {
        const sub = this.cfg.subjects[this.cfg.props[p.kind]];
        if (!sub) continue;
        const sc = p.s ?? 1;
        const h = (sub.size ?? 2) * sc;
        consider(p.x, p.y, p.z, Math.max(p.r, 0.35 * sc), h, 'prop', this.cfg.props[p.kind], `${p.kind}:${Math.round(p.x + env.ox)}:${Math.round(p.z + env.oz)}`, 45);
        if (best && (best as Target).key.startsWith(p.kind + ':')) (best as Target).lean = Math.round(hash2(p.x, p.z) * 9);
      }
    }
    for (const f of this.cfg.fixed) {
      const x = f.x - env.ox, z = f.z - env.oz;
      if (Math.hypot(x - P.x, z - P.z) > 60) continue;
      consider(x, this.zone.groundHeight(x, z) ?? 0, z, f.r, f.h, 'fixed', f.subject, `${f.subject}:${f.x}:${f.z}`, 60);
    }
    // the ground or a liquid within reach of the sampling arm (looking down)
    if (!best && D.y < -0.12) {
      for (let t = 0.6; t < 9; t += 0.3) {
        const x = P.x + D.x * t, y = P.y + D.y * t, z = P.z + D.z * t;
        const gy = this.zone.groundHeight(x, z) ?? 0;
        const [mx, mz] = env.toMap(x, z);
        const wl = env.map.water(mx, mz);
        const wy = wl !== null ? wl - env.oy : -1e9;
        if (y > Math.max(gy, wy)) continue;
        if (wy >= gy) {
          const w = env.map.waters.find((q) => Math.hypot(mx - q.x, mz - q.z) < q.r && Math.abs(q.level - wl!) < 0.01);
          const sub = w && this.cfg.liquids[w.kind];
          if (sub) best = { type: 'liquid', subject: sub, key: `${sub}:${Math.round(mx / 20)}:${Math.round(mz / 20)}`, pos: new THREE.Vector3(x, wy, z), dist: t, height: 0, lean: 0 };
        } else {
          const e = 0.8;
          const sl = Math.hypot((this.zone.groundHeight(x + e, z) ?? gy) - gy, (this.zone.groundHeight(x, z + e) ?? gy) - gy) / e;
          const slope = clamp(Math.atan(sl) / (Math.PI / 2), 0, 1);
          const sub = this.cfg.ground(mx, mz, slope);
          best = { type: 'ground', subject: sub, key: `${sub}:${Math.round(mx / 25)}:${Math.round(mz / 25)}`, pos: new THREE.Vector3(x, gy, z), dist: t, height: 0, lean: 0 };
        }
        break;
      }
    }
    // the sky: one of the two stars, or the aurora after dark
    if (!best && D.y > 0.02) {
      const sky = this.zone.sky;
      const a = Math.acos(clamp(D.dot(sky.sunDir), -1, 1));
      const b = sky.second ? Math.acos(clamp(D.dot(sky.second.dir), -1, 1)) : 9;
      if ((a < 0.07 && sky.sunDir.y > -0.02) || (b < 0.07 && sky.second!.dir.y > -0.02)) best = { type: 'stars', subject: 'stars', key: 'stars', pos: P.clone().addScaledVector(D, 1000), dist: 1e6, height: 0, lean: 0 };
      else if (env.aurora > 0.25 && D.y > 0.12 && this.cfg.subjects.aurora) best = { type: 'aurora', subject: 'aurora', key: 'aurora', pos: P.clone().addScaledVector(D, 1000), dist: 1e6, height: 0, lean: 0 };
    }
    this.target = best;
  }

  // ----------------------------------------------------------------------------------------------- the actions
  private actions(dt: number) {
    const g = this.game, inp = g.input, tg = this.target, cfg = this.cfg;
    const sub = tg ? cfg.subjects[tg.subject] : null;
    const items: { key: string; label: string; action: string; short?: string }[] = [];
    const h = this.hold;
    const pct = h ? `${Math.min(99, Math.round((h.t / h.need) * 100))} %` : '';
    if (tg && sub) {
      if (tg.type === 'stars') items.push(h?.act === 'stars' ? { key: '1', label: `Spectrometer ${pct}`, short: pct, action: 'field1' } : { key: '1', label: 'Compare the stars', short: 'Compare', action: 'field1' });
      else if (tg.type === 'aurora') items.push(h?.act === 'aurora' ? { key: '1', label: `Photometer ${pct}`, short: pct, action: 'field1' } : { key: '1', label: 'Record the aurora', short: 'Record', action: 'field1' });
      else items.push(h?.act === 'survey' ? { key: '1', label: `Surveying ${pct}`, short: pct, action: 'field1' } : { key: '1', label: 'Survey', action: 'field1' });
      items.push({ key: '2', label: 'Photograph', short: 'Photo', action: 'field2' });
      if (sub.glow && tg.dist < 6) items.push(h?.act === 'fluor' ? { key: '3', label: `Fluorescence ${pct}`, short: pct, action: 'field3' } : { key: '3', label: 'Fluorescence test', short: 'UV test', action: 'field3' });
      else if (sub.data && tg.dist < 6) items.push({ key: '3', label: 'Read logged data', short: 'Data', action: 'field3' });
      else if (sub.sample && tg.dist < 6) items.push({ key: '3', label: `Sample: ${sub.sample}`, short: 'Sample', action: 'field3' });
      if (tg.type !== 'stars' && tg.type !== 'aurora' && tg.dist < 30) items.push({ key: 'R', label: 'Scan', action: 'scan' });
    } else {
      items.push({ key: '1', label: this.world === 'verdantis' ? 'Air sample' : 'Weather reading', short: this.world === 'verdantis' ? 'Air' : 'Weather', action: 'field1' });
      items.push({ key: '3', label: `Drop a beacon (${this.beacons.length}/8)`, short: 'Beacon', action: 'field3' });
    }
    const name = tg && sub ? sub.name : 'Field instruments';
    ui.set({ field: { name, items } });
    // hold-to-measure in progress: keep it in view
    if (h) {
      if (!tg || tg.key !== h.key) { this.hold = null; ui.toast('Measurement interrupted: keep it in view', 'warn', 3); }
      else {
        h.t += dt;
        if (h.t >= h.need) { this.hold = null; this.complete(h.act, h.tg); }
      }
    }
    if (inp.pressed('field1')) {
      if (tg && sub && !this.hold) {
        const act = tg.type === 'stars' ? 'stars' : tg.type === 'aurora' ? 'aurora' : 'survey';
        this.hold = { key: tg.key, act, t: 0, need: act === 'aurora' ? 5 : act === 'stars' ? 4 : 3, tg };
        bus.emit('sfx', { id: 'beep', ui: true, gain: 0.4 });
      } else if (!tg) this.weather();
    }
    if (inp.pressed('field2') && tg && sub) this.photograph(tg, sub);
    if (inp.pressed('field3')) {
      if (tg && sub && tg.dist < 6) {
        if (sub.glow && !this.hold) { this.hold = { key: tg.key, act: 'fluor', t: 0, need: 3, tg }; this.startFluor(tg); bus.emit('sfx', { id: 'toggle', ui: true, gain: 0.5 }); }
        else if (sub.data) this.readData(tg, sub);
        else if (sub.sample) this.sample(tg, sub);
      } else if (!tg) this.dropBeacon();
    }
    if (inp.pressed('scan') && tg && sub && tg.type !== 'stars' && tg.type !== 'aurora' && tg.dist < 30) this.scan(tg, sub);
  }

  private reading() {
    const P = this.game.player.pos;
    const [mx, mz] = this.env.toMap(P.x, P.z);
    return this.cfg.readings(mx, mz, { sunY: this.zone.sky.sunDir.y, gust: this.env.gust, activity: this.activity() });
  }

  private fill(s: string, tg: Target) {
    const r = this.reading();
    return s.replace('{h}', tg.height.toFixed(tg.height < 3 ? 1 : 0)).replace('{lean}', String(tg.lean)).replace('{t}', r.temp.toFixed(0)).replace('{rad}', r.rad.toFixed(2));
  }

  private complete(act: 'survey' | 'stars' | 'aurora' | 'fluor', tg: Target) {
    const cfg = this.cfg, sub = cfg.subjects[tg.subject], rec = surveyLog.rec(this.world, tg.subject);
    let text = '';
    if (act === 'stars') {
      const sky = this.zone.sky;
      const sep = sky.second ? (Math.acos(clamp(sky.sunDir.dot(sky.second.dir), -1, 1)) * 180) / Math.PI : 0;
      text = `Asterion A (M3.5 V, ~3350 K) and Asterion B (M5 V, ~3050 K) ${sep.toFixed(1)}° apart; B gives ${Math.round((sky.second?.ratio ?? 0.3) * 100)} % of A's light here, redder, its spectrum deeper in titanium-oxide bands. ${sub.notes[rec.surveys % sub.notes.length]}`;
      surveyLog.event(this.world, cfg.objectives, 'stars', 'stars');
    } else if (act === 'aurora') {
      text = this.fill(sub.notes[rec.surveys % sub.notes.length], tg);
      surveyLog.event(this.world, cfg.objectives, 'aurora', 'aurora');
    } else if (act === 'fluor') {
      rec.tests = (rec.tests ?? 0) + 1;
      text = `Fluorescence test, ${sub.name}: emission under the UV pulse ${['peaks near 530 nm (green-yellow)', 'peaks near 490 nm (cyan)', 'peaks near 580 nm (amber)'][rec.tests % 3]}, decaying in ${(0.4 + hash2(tg.pos.x, tg.pos.z) * 1.2).toFixed(1)} s.`;
      surveyLog.event(this.world, cfg.objectives, 'fluor', tg.subject);
    } else {
      text = this.fill(sub.notes[rec.surveys % sub.notes.length], tg);
      surveyLog.event(this.world, cfg.objectives, 'survey', tg.subject);
    }
    rec.surveys++;
    rec.notes.push(text);
    if (rec.notes.length > 12) rec.notes.shift();
    mission.note(`Field note, ${this.title()}: ${text}`);
    ui.toast(`Field note logged · ${text.length > 120 ? text.slice(0, 117) + '…' : text}`, 'good', 7);
    bus.emit('sfx', { id: 'chime', ui: true });
  }

  private title() { return this.world[0].toUpperCase() + this.world.slice(1); }

  private photograph(tg: Target, sub: SurveySubject) {
    const g = this.game, world = this.world, id = tg.subject;
    bus.emit('sfx', { id: 'shutter', ui: true });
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
      const r = surveyLog.rec(world, id);
      r.photos++;
      if (url) r.photo = url;
      bus.emit('survey', { world, on: 'photo', key: id });
    });
    if (!g.settings.comfort?.reducedFlashing) g.renderer.flash.set(0.12, 0.12, 0.12);
    surveyLog.event(this.world, this.cfg.objectives, 'photo', id);
    ui.toast(`Photograph saved to the survey log: ${sub.name}`, 'good', 4);
  }

  private sample(tg: Target, sub: SurveySubject) {
    const rec = surveyLog.rec(this.world, tg.subject);
    rec.samples++;
    surveyLog.event(this.world, this.cfg.objectives, 'sample', tg.subject);
    const n = Object.values(surveyLog.world(this.world).subjects).reduce((a, r) => a + r.samples, 0);
    bus.emit('sfx', { id: tg.type === 'liquid' ? 'plip' : 'tap_ground', pos: tg.pos, gain: 0.5 });
    ui.toast(`Sample bagged: ${sub.sample} (kit: ${n})`, 'good', 4);
    mission.note(`Sample collected on ${this.title()}: ${sub.sample}.`);
  }

  private readData(tg: Target, sub: SurveySubject) {
    const r = this.reading();
    const lines = sub.data!.map((l) => this.fill(l, tg));
    surveyLog.event(this.world, this.cfg.objectives, 'data', tg.subject);
    const rec = surveyLog.rec(this.world, tg.subject);
    rec.notes.push(lines.join(' · '));
    if (rec.notes.length > 12) rec.notes.shift();
    bus.emit('sfx', { id: 'comm', ui: true, gain: 0.5 });
    ui.toast(`${sub.name}: ${lines.join(' · ')}`, 'info', 9);
    mission.note(`${sub.name} data read: ${lines.join('; ')} (now ${r.rad.toFixed(2)} µSv/h, ${r.temp.toFixed(0)} °C).`);
  }

  private scan(tg: Target, sub: SurveySubject) {
    const rec = surveyLog.rec(this.world, tg.subject);
    rec.scans++;
    surveyLog.event(this.world, this.cfg.objectives, 'scan', tg.subject);
    const size = tg.type === 'prop' || tg.type === 'fixed' ? `${tg.height.toFixed(tg.height < 3 ? 1 : 0)} m tall${tg.lean ? ` · leaning ${tg.lean}°` : ''} · ${fmtD(tg.dist)} away` : `${fmtD(tg.dist)} away`;
    ui.set({
      scanCard: {
        common: sub.name, latin: sub.cls, ref: `${this.title()} survey · ${tg.subject.toUpperCase()}-${String(rec.scans).padStart(2, '0')}`,
        behaviour: sub.structure, mass: size, niche: sub.composition, hazard: sub.hazard,
        confidence: rec.scans >= 3 ? 'Measured (repeated scans)' : rec.scans >= 2 ? 'Measured' : 'First scan',
        labels: ['Structure', 'Measured', 'Composition', 'Hazard', 'Confidence'], foot: sub.kind === 'flora' ? 'Original speculative plant of a fictional world · not real-world science' : 'Fictional world · values are game estimates',
        until: performance.now() + 9000,
      },
    });
    bus.emit('sfx', { id: 'beep', ui: true, gain: 0.5 });
  }

  private weather() {
    const r = this.reading(), env = this.env;
    const vis = env.visibility(this.zone.fogDensity());
    const text = this.world === 'verdantis'
      ? `Air sample: ${this.cfg.pressure.toFixed(1)} bar, ${r.temp.toFixed(0)} °C, humidity ${Math.round(92 + env.gust * 6)} %, O₂ 22 %, CO₂ 4 %; droplets 4-12 µm; spores ${Math.round(140 + hash2(this.t, 3) * 90)} per litre.`
      : `Weather: ${this.cfg.pressure.toFixed(2)} bar, ${r.temp.toFixed(0)} °C, wind ${env.windSpeed.toFixed(0)} m/s, visibility ${vis > 9000 ? 'over 9 km' : fmtD(vis)}, ${r.rad.toFixed(2)} µSv/h.`;
    surveyLog.event(this.world, this.cfg.objectives, 'air', 'air');
    mission.note(`${this.title()}: ${text}`);
    ui.toast(text, 'info', 7);
    bus.emit('sfx', { id: 'beep', ui: true, gain: 0.4 });
  }

  // ----------------------------------------------------------------------------------------------- fluorescence
  private startFluor(tg: Target) {
    // the nearest glowing plant material brightens under the UV pulse
    let mat: THREE.MeshStandardMaterial | null = null;
    this.env.flora?.group.traverse((o) => {
      const m = (o as THREE.Mesh).material as THREE.MeshStandardMaterial | undefined;
      if (!mat && m && (o as THREE.Mesh).isMesh && m.emissiveIntensity > 0 && /lump|orb|glass/.test(m.name)) mat = m;
    });
    if (mat) this.fluor = { m: mat, t: 0, base: (mat as THREE.MeshStandardMaterial).emissiveIntensity };
    void tg;
  }
  private updateFluor(dt: number) {
    const f = this.fluor;
    if (!f) return;
    f.t += dt;
    const k = f.t < 3 ? 1 + 1.5 * Math.min(1, f.t * 2) * (0.85 + 0.15 * Math.sin(f.t * 20)) : 1 + 1.5 * Math.max(0, 1 - (f.t - 3) * 1.5);
    f.m.emissiveIntensity = f.base * k;
    if (f.t > 3.8) { f.m.emissiveIntensity = f.base; this.fluor = null; }
  }

  // ----------------------------------------------------------------------------------------------- beacons and gusts
  private dropBeacon() {
    const g = this.game;
    if (this.beacons.length >= 8) { ui.toast('All eight beacons are out: pick one up on the way back (walk into it)', 'warn', 4); return; }
    g.player.forward(_v).setY(0);
    if (_v.lengthSq() < 1e-4) _v.set(0, 0, -1);
    _v.normalize();
    const pos = g.player.pos.clone().addScaledVector(_v, 1.2);
    pos.y = this.zone.groundHeight(pos.x, pos.z) ?? pos.y;
    const root = this.beaconModel ? this.beaconModel.root.clone(true) : new THREE.Group();
    root.position.copy(pos);
    root.rotation.y = Math.random() * Math.PI * 2;
    root.traverse((o) => { if ((o as THREE.Mesh).isMesh) { o.castShadow = true; o.receiveShadow = true; } });
    const glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexture(), color: new THREE.Color(1.8, 0.7, 0.25), blending: THREE.AdditiveBlending, depthWrite: false, fog: false, toneMapped: false }));
    glow.position.set(0, 1.15, 0);
    glow.renderOrder = 8;
    root.add(glow);
    this.group.add(root);
    this.beacons.push({ root, glow, t0: this.t });
    surveyLog.event(this.world, this.cfg.objectives, 'beacon', 'beacon');
    bus.emit('sfx', { id: 'clamp', pos, gain: 0.5 });
    const d = pos.distanceTo(this.zone.craft.root.position);
    ui.toast(`Emergency beacon ${this.beacons.length} placed · ${fmtD(d)} from the pod. Its light shows through ${this.cfg.gustOf}.`, 'info', 5);
  }

  private updateBeacons(_dt: number) {
    const cam = this.game.renderer.camera.getWorldPosition(_q);
    const P = this.game.player.pos;
    for (let i = this.beacons.length - 1; i >= 0; i--) {
      const b = this.beacons[i];
      const ph = (this.t - b.t0) % 1.5;
      const on = ph < 0.25;
      const d = cam.distanceTo(b.root.position);
      // the light: a fixed angular size far off, flashing
      b.glow.scale.setScalar(Math.max(0.6, d * 0.022) * (on ? 1 : 0.35));
      (b.glow.material as THREE.SpriteMaterial).opacity = on ? 1 : 0.4;
      // walk into one to pick it up (after it has been out a while)
      if (this.t - b.t0 > 8 && Math.hypot(P.x - b.root.position.x, P.z - b.root.position.z) < 0.9) {
        b.root.removeFromParent();
        b.glow.material.dispose();
        this.beacons.splice(i, 1);
        ui.toast(`Beacon picked up (${this.beacons.length}/8 out)`, 'info', 3);
        bus.emit('sfx', { id: 'toggle', ui: true, gain: 0.4 });
      }
    }
    // the pod's beacon: on during gusts and at night
    const craft = this.zone.craft.root;
    const night = this.zone.sky.sunDir.y < -0.05;
    const show = this.env.gust > 0.25 || night;
    this.podGlow.visible = show;
    if (show) {
      const ph = this.t % 2;
      this.podGlow.position.copy(craft.position).add(_v.set(0, 6.5, 0));
      const d = cam.distanceTo(this.podGlow.position);
      this.podGlow.scale.setScalar(Math.max(1, d * 0.03) * (ph < 0.3 ? 1 : 0.4));
    }
  }

  private gusts(onFoot: boolean) {
    const env = this.env, g = this.game;
    const gust = env.gust > 0.45;
    if (gust && !this.gusting && onFoot) {
      const vis = env.visibility(this.zone.fogDensity());
      ui.toast(`${this.cfg.gustOf[0].toUpperCase() + this.cfg.gustOf.slice(1)} gust: visibility ${fmtD(vis)}. Hold your bearing to the pod; the beacons flash through it.`, 'warn', 6);
      bus.emit('sfx', { id: 'caution', ui: true, gain: 0.5 });
    }
    this.gusting = gust;
    // the bearing to the pod while the air is thick, or far from it
    const craft = this.zone.craft.root.position;
    const d = Math.hypot(g.player.pos.x - craft.x, g.player.pos.z - craft.z);
    if (onFoot && (env.gust > 0.25 || d > 600)) {
      ui.set({ gps: { name: 'Pod', dist: d } });
      this.gpsSet = true;
    } else if (this.gpsSet) { ui.set({ gps: null }); this.gpsSet = false; }
  }

  // ----------------------------------------------------------------------------------------------- places, footing and sound
  private places(dt: number) {
    this.placeT -= dt;
    const P = this.game.player.pos, env = this.env;
    const [mx, mz] = env.toMap(P.x, P.z);
    const rt = this.cfg.route;
    if (rt) {
      const pl = placeAt(env.map, mx, mz);
      if (pl && rt.places.includes(pl.id)) {
        if (this.routeLast) this.routeLen += Math.min(3, Math.hypot(P.x - this.routeLast.x, P.z - this.routeLast.z));
        this.routeLast = (this.routeLast ?? new THREE.Vector3()).copy(P);
        if (this.routeLen >= rt.length) {
          this.routeLen = 0;
          surveyLog.event(this.world, this.cfg.objectives, 'route', 'route');
          ui.toast(`${rt.label} mapped (${rt.length} m walked and logged)`, 'good', 5);
          mission.note(`${this.title()}: ${rt.label.toLowerCase()} mapped on foot, ${rt.length} m.`);
        }
      } else this.routeLast = null;
    }
    if (this.placeT > 0) return;
    this.placeT = 0.5;
    for (const id of this.cfg.landmarks) {
      const pl = env.map.places.find((p) => p.id === id);
      if (!pl) continue;
      const inside = pl.inside ? pl.inside(mx, mz) : Math.hypot(mx - pl.x, mz - pl.z) < pl.r;
      if (!inside) continue;
      const w = surveyLog.world(this.world);
      if ((w.events.visit ?? []).includes(id)) continue;
      surveyLog.event(this.world, this.cfg.objectives, 'visit', id);
      ui.toast(`Landmark reached: ${pl.name}${pl.note ? ` · ${pl.note}` : ''}`, 'good', 5);
      mission.note(`${this.title()}: reached ${pl.name}.`);
    }
  }

  private footT = 0;
  private footing(dt: number) {
    if ((this.footT -= dt) > 0) return;
    this.footT = 0.25;
    const P = this.game.player.pos, env = this.env;
    const [mx, mz] = env.toMap(P.x, P.z);
    const wl = env.map.water(mx, mz);
    if (wl !== null && wl - env.oy > P.y - 0.25) { this.game.player.surface = 'water'; return; }
    const sub = this.cfg.ground(mx, mz, 0);
    this.game.player.surface = this.cfg.steps[sub] ?? 'dirt';
  }

  private ambience(dt: number, onFoot: boolean) {
    const P = this.game.player.pos;
    this.cfg.ambience.forEach((a, i) => {
      this.sndT[i] -= dt;
      if (this.sndT[i] > 0) return;
      this.sndT[i] = a.every * (0.4 + Math.random() * 1.2);
      if (!onFoot) return;
      const ang = Math.random() * Math.PI * 2, d = a.dist[0] + Math.random() * (a.dist[1] - a.dist[0]);
      const pos = _v.set(P.x + Math.cos(ang) * d, P.y + 0.5, P.z + Math.sin(ang) * d).clone();
      bus.emit('sfx', { id: a.id, pos, gain: a.gain[0] + Math.random() * (a.gain[1] - a.gain[0]) });
    });
  }

  dispose() {
    for (const b of this.beacons) b.glow.material.dispose();
    this.podGlow.material.dispose();
    this.group.removeFromParent();
    if (this.gpsSet) ui.set({ gps: null });
    ui.set({ field: null });
  }
}
