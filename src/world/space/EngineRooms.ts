import * as THREE from 'three';
import type { Model } from '../../render/Assets';
import type { Building } from '../Building';
import { bus } from '../../core/events';
import { clamp } from '../../core/math';
import { ui } from '../../ui/store';
import { story } from '../../core/Story';
import { mission } from '../../mission/Mission';

/** cold → warming → standby ⇄ (raising → online → lowering) → cooling → cold; scram from anywhere */
export type ReactorState = 'cold' | 'warming' | 'standby' | 'raising' | 'online' | 'lowering' | 'cooling' | 'scram';

/** reactor output at the stable states (0..1) */
const LEVEL = { cold: 0, standby: 0.38, online: 1 } as const;

const NAMES: Record<ReactorState, string> = {
  cold: 'COLD STANDBY', warming: 'START-UP', standby: 'STANDBY', raising: 'RAISING OUTPUT', online: 'FULL OUTPUT',
  lowering: 'REDUCING OUTPUT', cooling: 'CONTROLLED SHUTDOWN', scram: 'EMERGENCY SHUTDOWN',
};

/** a material of the model's, made private so its glow can be driven */
function own(m: THREE.Material) {
  const c = m.clone() as THREE.MeshStandardMaterial;
  c.onBeforeCompile = m.onBeforeCompile;
  c.customProgramCacheKey = m.customProgramCacheKey;
  (c as any).defines = { ...(m as any).defines };
  c.name = m.name;
  return c;
}

function partOf(o: THREE.Object3D, root: THREE.Object3D): string | undefined {
  for (let a: THREE.Object3D | null = o; a && a !== root; a = a.parent) if (a.userData.part) return a.userData.part;
  return undefined;
}

/**
 * The Halcyon's two engine rooms brought to life (blender/assets/halcyon_eng.py): the reactor in its hall and the
 * field core on deck 2. One state machine drives both: the reactor's output lights the orange grilles and lamps,
 * spins the coolant pumps and charges the field core, whose column carries a travelling wave of light up its
 * twelve segments while the emitter's bands pulse in phase. Start-up, full output, controlled shutdown and the
 * guarded emergency shutdown (scram) are run from the gallery desk, the field-core console and engineering.
 */
export class EngineRooms {
  state: ReactorState = 'cold';
  /** reactor output 0..1 */
  level = 0;
  /** the warp field's charge (0..1, set by the flight): grilles and core pulse in step with it */
  field = 0;
  /** the bridge asked for full output: carry on to it once standby is reached */
  wantFull = false;

  /** from the bridge: bring the plant to full output by whatever steps it needs */
  requestFull() {
    this.wantFull = true;
    if (this.state === 'cold' && !this.locked) this.startUp();
    else if (this.state === 'standby') this.raise();
  }
  /** isolation shutter between the gallery and the hall: closed = raised */
  shutterClosed = false;
  private ramp: { from: number; to: number; dur: number; k: number; end: ReactorState; steps: [number, string][] } | null = null;
  private grid: THREE.MeshStandardMaterial | null = null;
  private red: THREE.MeshStandardMaterial | null = null;
  private windows: THREE.MeshStandardMaterial | null = null;
  private segs: THREE.MeshStandardMaterial[] = [];
  private bands: THREE.MeshStandardMaterial[] = [];
  private pumps: THREE.Object3D[] = [];
  /** the light tubes (energy conduits) and the status LEDs: private copies, driven */
  private conduit: THREE.MeshStandardMaterial | null = null;
  private leds: { m: THREE.MeshStandardMaterial; base: number; kind: string }[] = [];
  private shutter: { node: THREE.Object3D; base: THREE.Vector3; dir: THREE.Vector3; travel: number; t: number } | null = null;
  private coreLights: { f: { power: number }; base: number }[] = [];
  private t = 0;
  private alarm = 0;
  private lockout = 0;
  /** the emergency shutdown's guard: lifted for a few seconds by the first press */
  private guard = 0;
  /** where the machine is (zone frame), for sounds */
  readonly reactorPos: THREE.Vector3;
  readonly corePos: THREE.Vector3;

  constructor(public model: Model, public bld: Building, B: (x: number, y: number, z: number) => THREE.Vector3) {
    this.reactorPos = B(0, -55, -1.7);
    this.corePos = B(0, -40, -2.6);
    const root = model.root;
    // private copies of the driven materials (each column segment and emitter band its own)
    root.traverse((o) => {
      const m = o as THREE.Mesh;
      if (!m.isMesh) return;
      const part = partOf(o, root);
      const swap = (mat: THREE.Material): THREE.Material => {
        if (part?.startsWith('core_seg_')) return (this.segs[Number(part.slice(9))] ??= own(mat));
        if (part?.startsWith('emitter_band_')) return (this.bands[Number(part.slice(13))] ??= own(mat));
        if (mat.name === 'emit_orange_grid') return (this.grid ??= own(mat));
        if (mat.name === 'emit_red') return (this.red ??= own(mat));
        if (mat.name === 'emitter_white') return (this.windows ??= own(mat));
        if (mat.name === 'conduit_glow') return (this.conduit ??= own(mat));
        if (mat.name === 'emit_green' || mat.name === 'emit_amber' || mat.name === 'emit_blue') {
          let e = this.leds.find((l) => l.kind === mat.name);
          if (!e) { const m = own(mat); e = { m, base: m.emissiveIntensity, kind: mat.name }; this.leds.push(e); }
          return e.m;
        }
        return mat;
      };
      m.material = Array.isArray(m.material) ? m.material.map(swap) : swap(m.material);
      if (o.userData.kind === 'pump' && !this.pumps.includes(o)) this.pumps.push(o);
    });
    root.traverse((o) => { if (o.userData.kind === 'pump' && !this.pumps.includes(o)) this.pumps.push(o); });
    const sh = model.part('shutter');
    if (sh) {
      const a = (sh.userData.axis as number[]) ?? [0, 0, 1];
      this.shutter = { node: sh, base: sh.position.clone(), dir: new THREE.Vector3(a[0], a[2], -a[1]).normalize(), travel: Number(sh.userData.travel ?? 2.4), t: 0 };
    }
    for (const f of bld.fixtures as any[]) if (f.room === 'core') this.coreLights.push({ f, base: f.power });
    // the state the ship was left in
    const s = story.get<string>('halcyon_reactor', 'cold');
    if (s === 'standby' || s === 'online') { this.state = s; this.level = LEVEL[s]; }
    this.shutterClosed = story.has('halcyon_shutter');
    if (this.shutter) this.shutter.t = this.shutterClosed ? 1 : 0;
    this.apply(0);
  }

  get stateName() { return NAMES[this.state]; }
  get busy() { return !!this.ramp; }
  get locked() { return this.lockout > 0; }
  get lockoutLeft() { return this.lockout; }
  /** derived plant readings for the displays */
  get readings() {
    const L = this.level, w = Math.sin(this.t * 0.7) * 0.5;
    return {
      output: L * 100,
      thermalMW: L * 2840 + (L > 0 ? w * 6 : 0),
      coreK: 291 + L * 1180 + (L > 0 ? w * 3 : 0),
      coolantKpa: 412 + L * 690 + w,
      pumpRpm: L * 3400,
      columnCharge: clamp(L / LEVEL.standby, 0, 1) * 100 * (0.6 + 0.4 * L),
      emitterPhase: L > 0.05 ? 99.2 + w * 0.4 : 0,
      ringSync: L > 0.05 ? 99.94 : 0,
      shutter: this.shutterClosed ? 'CLOSED' : 'OPEN',
    };
  }

  private begin(to: number, dur: number, end: ReactorState, via: ReactorState, steps: [number, string][] = []) {
    this.ramp = { from: this.level, to, dur, k: 0, end, steps };
    this.state = via;
    bus.emit('reactor:state', this.state);
  }

  private finish(s: ReactorState) {
    this.ramp = null;
    this.state = s;
    if (s === 'cold' || s === 'standby' || s === 'online') story.set('halcyon_reactor', s);
    bus.emit('reactor:state', s);
  }

  /** start-up from cold to standby (about half a minute) */
  startUp() {
    if (this.lockout > 0) { ui.toast(`Reactor: emergency-shutdown lockout · ${Math.ceil(this.lockout)} s until a restart is allowed`, 'warn', 4); return false; }
    if (this.state !== 'cold') { ui.toast(`Reactor: ${this.stateName.toLowerCase()} — start-up is only possible from cold standby`, 'info', 3); return false; }
    this.begin(LEVEL.standby, 28, 'standby', 'warming', [
      [0.04, 'Reactor start-up: coolant pumps to speed · primary loop pressurising'],
      [0.28, 'Reactor: injector purge complete · ignition'],
      [0.55, 'Field core: column charging · emitter coming into phase'],
      [0.85, 'Field core: ring drum synchronised'],
    ]);
    bus.emit('sfx', { id: 'engine_start', pos: this.reactorPos, gain: 0.9 });
    ui.toast('Reactor start-up sequence initiated', 'info', 3);
    if (!story.has('reactor_started')) {
      story.set('reactor_started');
      mission.note('The Halcyon\'s reactor is coming up from cold standby. Watch it from the observation gallery aft of engineering, or go down to the field-core chamber under the hall.');
    }
    return true;
  }

  /** standby → full output (warp drive power available; the field itself stays the bridge's business) */
  raise() {
    if (this.state !== 'standby') { ui.toast('Reactor: full output needs the reactor at standby first', 'info', 3); return false; }
    this.begin(LEVEL.online, 14, 'online', 'raising', [[0.5, 'Reactor: output passing 70 % · field core at full charge']]);
    bus.emit('sfx', { id: 'engine_start', pos: this.reactorPos, gain: 0.6 });
    return true;
  }

  /** full output → standby */
  lower() {
    if (this.state !== 'online') return false;
    this.begin(LEVEL.standby, 10, 'standby', 'lowering');
    return true;
  }

  /** controlled shutdown to cold standby */
  shutdown() {
    this.wantFull = false;
    if (this.state === 'cold' || this.state === 'cooling' || this.state === 'scram') return false;
    this.begin(0, 18, 'cold', 'cooling', [[0.5, 'Reactor: output below 20 % · field core discharging'], [0.95, 'Reactor: cold standby · pumps stopping']]);
    bus.emit('sfx', { id: 'engine_stop', pos: this.reactorPos, gain: 0.8 });
    ui.toast('Reactor: controlled shutdown', 'info', 3);
    return true;
  }

  /** the guarded emergency shutdown: first press lifts the guard, the second (within 4 s) scrams the core */
  estop() {
    if (this.level <= 0.001 && this.state === 'cold') { ui.toast('EMERGENCY FIELD SHUTDOWN: guarded. The core is cold — nothing to shut down.', 'info', 4); return; }
    if (this.state === 'scram') return;
    if (this.guard <= 0) {
      this.guard = 4;
      bus.emit('sfx', { id: 'switch', pos: this.corePos, gain: 0.7 });
      ui.toast('EMERGENCY SHUTDOWN · guard lifted — use again within 4 s to scram the field core', 'warn', 4);
      return;
    }
    this.scram();
  }

  scram() {
    this.guard = 0;
    this.wantFull = false;
    this.begin(0, 2.6, 'cold', 'scram');
    this.alarm = 12;
    this.lockout = 25;
    this.setShutter(true);
    bus.emit('sfx', { id: 'alarm', pos: this.reactorPos, gain: 1 });
    bus.emit('sfx', { id: 'alarm', pos: this.corePos, gain: 1 });
    ui.toast('EMERGENCY FIELD SHUTDOWN · core scrammed · isolation shutter closing', 'warn', 6);
  }

  setShutter(closed: boolean) {
    if (this.shutterClosed === closed) return;
    this.shutterClosed = closed;
    story.set('halcyon_shutter', closed);
    if (this.shutter) bus.emit('sfx', { id: 'blast', node: this.shutter.node, gain: 0.7 });
  }

  update(dt: number) {
    this.t += dt;
    this.bld.update(dt);
    if (this.guard > 0) this.guard -= dt;
    if (this.lockout > 0) this.lockout = Math.max(0, this.lockout - dt);
    if (this.alarm > 0) {
      const was = Math.floor(this.alarm / 2);
      this.alarm = Math.max(0, this.alarm - dt);
      if (this.alarm > 0 && Math.floor(this.alarm / 2) !== was) bus.emit('sfx', { id: 'alarm', pos: this.reactorPos, gain: 0.7 });
    }
    const r = this.ramp;
    if (r) {
      const k0 = r.k;
      r.k = Math.min(1, r.k + dt / r.dur);
      const e = r.k * r.k * (3 - 2 * r.k);
      this.level = r.from + (r.to - r.from) * e;
      for (const [f, msg] of r.steps) if (k0 < f && r.k >= f) ui.toast(msg, 'info', 4);
      if (r.k >= 1) {
        const end = r.end;
        this.finish(end);
        if (end === 'standby') {
          bus.emit('sfx', { id: 'chime', pos: this.reactorPos, gain: 0.6 });
          ui.toast('Reactor at standby · 38 % output · field core charged', 'info', 4);
          if (this.wantFull) this.raise();
        }
        if (end === 'online') { bus.emit('sfx', { id: 'chime', pos: this.reactorPos, gain: 0.6 }); ui.toast('Reactor at full output · warp-drive power available (the field stays inhibited while berthed)', 'info', 5); }
        if (end === 'cold' && this.alarm <= 0) ui.toast('Reactor: cold standby', 'info', 3);
      }
    }
    if (this.shutter) {
      const s = this.shutter, target = this.shutterClosed ? 1 : 0;
      if (s.t !== target) {
        s.t = clamp(s.t + Math.sign(target - s.t) * dt / 3.2, 0, 1);
        if (s.t === target) bus.emit('sfx', { id: 'clamp', node: s.node, gain: 0.6 });
      }
    }
    this.apply(dt);
  }

  /** the look of the rooms at the current output */
  private apply(dt: number) {
    const L = this.level, t = this.t, F = this.field;
    const flick = 0.93 + 0.07 * Math.sin(t * 23.0) * Math.sin(t * 7.3);
    // with the field forming the grilles ramp further and beat with the core's pulse
    const beat = F > 0.01 ? 0.85 + 0.15 * Math.sin(t * (6 + 10 * F)) : 1;
    if (this.grid) this.grid.emissiveIntensity = (0.3 + 4.6 * L + 2.4 * F) * flick * beat;
    // the column: a wave of light climbing the segments, faster and brighter with output (and the field)
    const speed = 1.2 + 6.5 * L + 9 * F;
    this.segs.forEach((m, k) => {
      if (!m) return;
      const w = 0.5 + 0.5 * Math.sin(t * speed - k * 0.75);
      m.emissiveIntensity = (0.3 + 2.7 * L + 1.6 * F) * (0.5 + 0.5 * w * w);
    });
    this.bands.forEach((m, k) => {
      if (!m) return;
      const w = 0.5 + 0.5 * Math.sin(t * (1.5 + 9 * L) - k * 1.1);
      m.emissiveIntensity = (0.15 + 2.9 * L) * (0.6 + 0.4 * w);
    });
    if (this.windows) this.windows.emissiveIntensity = 0.35 + 3.0 * L;
    if (this.conduit) this.conduit.emissiveIntensity = (2.2 + 2.6 * L) * (L > 0.02 ? 0.97 + 0.03 * Math.sin(t * 50) : 1);
    // status LEDs: green steady with a slow breath, amber blinking while the plant changes state, blue flickering data
    for (const l of this.leds) {
      const k = l.kind === 'emit_green' ? 0.85 + 0.15 * Math.sin(t * 1.3)
        : l.kind === 'emit_amber' ? (this.ramp || this.alarm > 0 ? (Math.sin(t * 7) > 0 ? 1.2 : 0.15) : 0.9)
        : 0.55 + 0.45 * Math.abs(Math.sin(t * 13.1) * Math.sin(t * 5.7));
      l.m.emissiveIntensity = l.base * k * (0.6 + 0.4 * Math.min(1, L * 3 + 0.4));
    }
    if (this.red) this.red.emissiveIntensity = this.alarm > 0 ? (Math.sin(t * 9) > 0 ? 6 : 0.2) : 0.8;
    for (const c of this.coreLights) c.f.power = c.base * (0.55 + 0.7 * L * (0.85 + 0.15 * Math.sin(t * speed * 0.5)));
    for (const p of this.pumps) p.rotateY(dt * L * 16);
    if (this.shutter) {
      const s = this.shutter, e = s.t * s.t * (3 - 2 * s.t);
      s.node.position.copy(s.base).addScaledVector(s.dir, s.travel * e);
    }
  }
}
