import * as THREE from 'three';
import type { PlatformZone } from './PlatformZone';
import type { OrbitZone } from './OrbitZone';
import { ui, HudGauge } from '../../ui/store';
import { bus } from '../../core/events';
import { clamp } from '../../core/math';
import { BODY } from '../../space/Bodies';
import { fmtDays, HalcyonFlight } from '../../space/HalcyonFlight';

export type HelmCam = 'bridge' | 'chase' | 'ring' | 'stern';
export const HELM_CAMS: [HelmCam, string][] = [['bridge', 'Bridge'], ['chase', 'External chase'], ['ring', 'Starboard ring inspection'], ['stern', 'Stern · engine']];

/**
 * The Halcyon's helm on the bridge: the pilot and co-pilot seats fly her (the captain's chair has the computer), with
 * the established control style of the Ranger tuned to an 8,600-tonne ship (attitude W/S A/D Q/E, translation
 * I/K J/L U/O, throttle Shift / Ctrl, Z / X), Stability Assist (R), the cinematic cameras (V), the flight data on the
 * HUD and the helm computer (M or Y). On a phone the same touch flight cluster as the Ranger's drives it.
 */
export class HalcyonHelm {
  /** a station that flies the ship (pilot or co-pilot), the captain's chair (computer only), or not seated */
  seat: 'pilot' | 'captain' | null = null;
  cam: HelmCam = 'bridge';
  private pos = new THREE.Vector3();
  private look = new THREE.Vector3();
  private init = false;
  private hudT = 0;
  private t = 0;

  constructor(private z: PlatformZone) {}

  get o() { return this.z.game.zones.get('orbit') as OrbitZone; }
  get hal(): HalcyonFlight { return this.o.hal; }
  get active() { return this.seat !== null; }
  get external() { return this.cam !== 'bridge'; }

  sit(id: string) {
    this.seat = /pilot/.test(id) ? 'pilot' : 'captain';
    const g = this.z.game;
    g.interactions.suspended = true;
    bus.emit('sfx', { id: 'servo', ui: true, gain: 0.7 });
    ui.set({ mode: this.seat === 'pilot' ? 'fly' : 'seat', hints: this.hints() });
    const h = this.hal;
    ui.toast(this.seat === 'pilot'
      ? `WSV-1 Halcyon · helm${h.phase === 'berthed' ? ' · berthed in the Meridian cradle' : ''}. The helm computer (M) has manual control, the full autopilot, the warp field and the route.`
      : 'Captain\'s chair: the helm computer (M) shows the ship, the route and the warp field.', 'info', 6);
  }

  stand() {
    this.seat = null;
    this.setCam('bridge');
    this.z.game.interactions.suspended = false;
    // a pilot leaving the controls in free flight: the ship holds (she never drifts off unattended)
    const h = this.hal;
    if (h.phase === 'free' && h.mode === 'manual' && h.program === 'none') { h.setProgram('hold'); h.throttle = 0; }
    ui.set({ gauges: [], alert: '' });
  }

  hints() {
    return this.seat === 'pilot'
      ? ['W/S · A/D · Q/E  pitch · yaw · roll', 'I/K · J/L · U/O  translate (reaction control)', 'Shift / Ctrl  throttle · Z max · X cut', 'R  Stability Assist · V  camera', 'M or Y  helm computer · F  stand up']
      : ['M or Y  helm computer · V  camera · F  stand up'];
  }

  setCam(c: HelmCam) {
    const g = this.z.game;
    this.cam = c;
    this.init = false;
    this.z.showBackdrops(c !== 'bridge');
    if (c === 'bridge') {
      if (g.cameraDriver) g.cameraDriver = null;
      const cam = g.renderer.camera;
      if (cam.fov !== 70) { cam.fov = 70; cam.updateProjectionMatrix(); }
      return;
    }
    g.cameraDriver = (dt) => this.drive(dt);
  }

  cycleCamera() {
    const i = HELM_CAMS.findIndex(([c]) => c === this.cam);
    const next = HELM_CAMS[(i + 1) % HELM_CAMS.length];
    this.setCam(next[0]);
    ui.toast(`Camera: ${next[1]}`, 'info', 2);
    bus.emit('sfx', { id: 'beep', ui: true });
  }

  /** the external cameras, in the ship's frame (bow -Z, dorsal +Y, starboard +X) */
  private drive(dt: number) {
    const g = this.z.game, cam = g.renderer.camera, h = this.hal;
    this.t += dt;
    const calm = g.settings.comfort.motionComfort;
    const sway = calm ? 0 : 1;
    const warp = h.bubble;
    const p = new THREE.Vector3(), l = new THREE.Vector3();
    let fov = 50;
    switch (this.cam) {
      case 'chase':
        p.set(Math.sin(this.t * 0.11) * 18 * sway, 78 + Math.sin(this.t * 0.07) * 6 * sway, 330 + warp * 60);
        l.set(0, 4, -40);
        fov = 48;
        break;
      case 'ring':
        // off the starboard side, level with the forward ring's rim
        p.set(112 + Math.sin(this.t * 0.09) * 5 * sway, 18 + Math.sin(this.t * 0.13) * 3 * sway, 8);
        l.set(58, 0, -30);
        fov = 42;
        break;
      case 'stern':
        p.set(26, -14 + Math.sin(this.t * 0.1) * 2 * sway, 112);
        l.set(0, 2, -6);
        fov = 52;
        break;
      default: return;
    }
    // a light buffeting of the view while the field forms (none with motion comfort)
    if (!calm && h.field > 0.05 && h.field < 0.99) p.addScaledVector(new THREE.Vector3(Math.sin(this.t * 31), Math.sin(this.t * 27 + 1), 0), 0.25 * h.field);
    const k = this.init ? 1 - Math.exp(-dt * (calm ? 1.2 : 2.5)) : 1;
    this.init = true;
    this.pos.lerp(p, k);
    this.look.lerp(l, k);
    cam.position.copy(this.pos);
    cam.up.set(0, 1, 0);
    cam.lookAt(this.look);
    if (Math.abs(cam.fov - fov) > 0.01) { cam.fov = fov; cam.updateProjectionMatrix(); }
  }

  /** the pilot's controls into the flight (fixed step, before the simulation) */
  fixed(dt: number) {
    const h = this.hal, g = this.z.game, inp = g.input;
    const flying = h.phase === 'free' || h.phase === 'warp';
    if (this.seat !== 'pilot' || h.mode !== 'manual' || h.program !== 'none' || !flying || g.uiFocus) {
      if (h.mode === 'manual' && h.program === 'none') { h.rot.set(0, 0, 0); h.trans.set(0, 0, 0); }
      return;
    }
    const inv = g.settings.c.invertFlightPitch ? -1 : 1;
    // W pushes the nose down; A yaws left; Q rolls left
    h.rot.set(-inp.axis('back', 'forward', 'moveY') * inv, -inp.axis('left', 'right', 'moveX'), inp.axis('rollRight', 'rollLeft'));
    h.trans.set(inp.axis('transLeft', 'transRight'), inp.axis('transDown', 'transUp'), inp.axis('transBack', 'transFwd'));
    if (h.phase !== 'free') { h.trans.set(0, 0, 0); h.throttle = 0; return; }
    if (inp.down('throttleUp')) h.throttle = clamp(h.throttle + dt * 0.4, 0, 1);
    if (inp.down('throttleDown')) h.throttle = clamp(h.throttle - dt * 0.4, 0, 1);
    if (inp.pressed('throttleMax')) h.throttle = 1;
    if (inp.pressed('throttleCut')) h.throttle = 0;
  }

  /** per frame: helm keys, the HUD */
  update(dt: number) {
    const g = this.z.game, inp = g.input, h = this.hal;
    if (this.seat && !g.uiFocus) {
      if (inp.pressed('camera')) this.cycleCamera();
      if (this.seat === 'pilot' && inp.pressed('sas')) {
        h.assist = !h.assist;
        ui.toast(`Stability Assist ${h.assist ? 'on: rate damping, attitude hold, field-symmetry trim' : 'off: direct control'}`, 'info', 3);
        bus.emit('sfx', { id: 'beep', ui: true });
      }
      if (inp.pressed('autopilot')) g.openPanel('helm');
    }
    this.hudT -= dt;
    if (this.hudT > 0) return;
    this.hudT = 0.2;
    if (!this.seat) return;
    ui.set({ gauges: this.gauges(), alert: this.alert() });
  }

  /** flight data on the HUD */
  gauges(): HudGauge[] {
    const h = this.hal, eng = this.z.eng;
    const out: HudGauge[] = [{ label: h.mode === 'auto' ? 'AUTOPILOT' : h.program !== 'none' ? `PROGRAM ${h.program.toUpperCase()}` : 'MANUAL', value: h.assist ? 'ASSIST' : 'DIRECT' }];
    const km = (m: number) => `${(m / 1000).toFixed(m < 1e5 ? 1 : 0)} km`;
    switch (h.phase) {
      case 'berthed': case 'release':
        out.push({ label: 'STATE', value: h.phase === 'berthed' ? 'BERTHED' : 'RELEASE' });
        out.push({ label: 'REACTOR', value: `${(eng.level * 100).toFixed(0)} %`, warn: eng.level < 0.95 });
        out.push({ label: 'DORSAL', value: this.z.dorsal.open ? 'OPEN' : 'SEALED', warn: this.z.dorsal.open });
        break;
      case 'free': {
        const o = h.orbit();
        const charging = h.field > 0.001 || h.fieldCmd > 0;
        out.push({ label: 'ALTITUDE', value: km(h.altitude) });
        if (!charging) out.push({ label: 'APO · PERI', value: `${isFinite(o.ra) ? ((o.ra - this.o.body.R) / 1000).toFixed(0) : '∞'} · ${((o.rp - this.o.body.R) / 1000).toFixed(0)} km`, warn: o.rp - this.o.body.R < 200e3 });
        const c = new THREE.Vector3(), cq = new THREE.Quaternion();
        const near = this.o.hal.ctx.cradle(c, cq) && c.distanceTo(h.p) < 20000;
        if (near) out.push({ label: 'CRADLE · V', value: `${c.distanceTo(h.p) < 2000 ? `${c.distanceTo(h.p).toFixed(1)} m` : km(c.distanceTo(h.p))} · ${h.v.length().toFixed(2)} m/s` });
        else if (!charging) out.push({ label: 'V REL', value: `${h.v.length().toFixed(h.v.length() < 10 ? 2 : 0)} m/s` });
        if (!charging) out.push({ label: 'THROTTLE', value: `${(h.throttle * 100).toFixed(0)} %` });
        else {
          out.push({ label: 'FIELD · SYM', value: `${(h.field * 100).toFixed(0)} % · ${(h.symmetry * 100).toFixed(2)} %`, warn: h.symmetry < 0.985 });
          out.push({ label: 'STABILITY', value: `${(h.stability * 100).toFixed(0)} %`, warn: h.stability < 0.85 });
          out.push({ label: 'ALIGN', value: `${h.alignError().toFixed(2)}°`, warn: h.alignError() > 0.5 });
        }
        break;
      }
      case 'warp': {
        const r = h.route!;
        out.push({ label: 'WARP', value: h.drop ? 'COAST' : `WF ${r.wf} · ${h.effectiveC(r.wf).toFixed(0)} c` });
        out.push({ label: 'TO GO', value: `${h.lyToGo.toFixed(3)} ly` });
        out.push({ label: 'ETA', value: fmtDays(h.eta) });
        out.push({ label: 'FRAME', value: h.progress < 0.02 || h.progress > 0.98 ? (h.progress < 0.5 ? 'SOL' : 'ASTERION') : 'INTERSTELLAR' });
        if (h.symmetry < 0.995) out.push({ label: 'SYMMETRY', value: `${(h.symmetry * 100).toFixed(2)} %`, warn: h.symmetry < 0.985 });
        if (Math.hypot(r.xt[0], r.xt[1]) > 1e5) out.push({ label: 'TRACK ERR', value: `${(Math.hypot(r.xt[0], r.xt[1]) / 1e6).toFixed(1)} Mm`, warn: true });
        break;
      }
      case 'approach':
        out.push({ label: h.approach!.from ? 'TRANSFER' : 'APPROACH', value: BODY[h.approach!.target].name });
        out.push({ label: 'ETA', value: fmtDays(h.eta) });
        break;
    }
    return out;
  }

  private alert() {
    const h = this.hal;
    if (h.phase === 'warp' && h.route && !h.drop && h.mode === 'manual' && h.route.t >= h.route.exitWindow[0] && !h.route.exitAsked) return 'EXIT WINDOW OPEN · initiate the warp exit (helm computer)';
    if (h.phase === 'free' && h.altitude < 250e3) return 'LOW ALTITUDE';
    if (h.phase === 'free' && h.field > 0.98 && h.mode === 'manual') {
      const w = h.routeWindowIn();
      return w === 0 ? (h.interlocks().length ? '' : 'FIELD CHARGED · ROUTE CLEAR · ready to engage') : `FIELD CHARGED · route window in ${fmtDays(w)}`;
    }
    if (h.phase === 'free' && h.stability < 0.7 && h.field > 0.2) return 'FIELD SYMMETRY · TRIM';
    return '';
  }
}
