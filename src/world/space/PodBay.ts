import * as THREE from 'three';

import { assets, Model } from '../../render/Assets';
import { GROUP, groups, PhysicsWorld, RAPIER } from '../../physics/Physics';
import type { SlideDoor } from '../Building';
import type { Interactable } from '../../player/Interaction';
import type { Game } from '../../core/Game';
import { ScreenSurface } from '../../render/ScreenSurface';
import { LightPool } from '../../render/LightPool';
import { bus } from '../../core/events';
import { clamp } from '../../core/math';
import { ui } from '../../ui/store';
import { mission } from '../../mission/Mission';
import { BODY } from '../../space/Bodies';
import { pods, POD_SPEC } from '../../space/Pods';
import { bdir, podDecals, podHatch, PodHatch, setPodGear, setPodHatch } from './PodVisuals';

/** the pods' spoken countdown */
const COUNT_WORDS = ['Zero', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten'];

/*
 * The pod launch and recovery bay of the WSV-1 Halcyon (Part 2 directive, sections 06 item 12, 25-30): four
 * stations, each with its pod hanging from the docking column by the latch claws, the access bridge from the crew
 * walkway through the gate in the glass pressure wall to the pod's hatch, and the ventral door leaves under it.
 *
 * The automatic launch is the directive's exact sequence: the hatch closes and locks, harness, pressure and flight
 * controls are checked, the bridge retracts and the gate seals, then an exact ten-second countdown during which the
 * launch well is vented and the doors part; at zero the claws release and the pod drops out through the doors on
 * its reaction control, clear of the hull, where the orbit zone's flight takes over. Recovery is the same in
 * reverse. Launch is inhibited while anyone stands in a well (no one can, behind the glass) or a gate is open.
 */

const _v = new THREE.Vector3(), _q = new THREE.Quaternion(), _m = new THREE.Matrix4();

type Well = 'pressurised' | 'venting' | 'vacuum' | 'repressurising';
interface Mover { node: THREE.Object3D; base: THREE.Vector3; dir: THREE.Vector3; travel: number }
interface Claw { node: THREE.Object3D; q0: THREE.Quaternion; axis: THREE.Vector3; angle: number }

export interface BayPod {
  i: number;
  model: Model;
  station: Model;
  /** the pod's rest pose in the zone (hanging in its station) */
  rest: THREE.Vector3;
  restQ: THREE.Quaternion;
  /** how far below its rest it is now (m), and its speed downward (m/s) */
  drop: number;
  dropV: number;
  body: RAPIER.RigidBody;
  hatch: PodHatch | null;
  hatchTarget: number;
  hatchBlock: RAPIER.Collider;
  doors: Mover[];
  doorT: number; doorTarget: number;
  bridge: Mover | null;
  bridgeT: number; bridgeTarget: number;
  bridgeCol: RAPIER.Collider;
  claws: Claw[];
  clawT: number; clawTarget: number;
  well: Well;
  wellT: number;
  gate: SlideDoor | null;
  screen: ScreenSurface | null;
  aux: ScreenSurface | null;
  visible: boolean;
}

export interface BayHost {
  game: Game;
  phys: PhysicsWorld;
  root: THREE.Object3D;
  lights: LightPool;
  /** `podbay` markers of the ship interior (station origins) */
  stations: { id: string; node: THREE.Object3D }[];
  gate(i: number): SlideDoor | null;
  addI(i: Interactable): Interactable;
  /** the seat the player sits in now, if any */
  sit(node: THREE.Object3D, eye: number, label: string, pilot: boolean, pod: number): void;
  /** the launch has dropped the pod clear of the hull: hand over to the flight (zone pose and velocity) */
  depart(i: number, pos: THREE.Vector3, quat: THREE.Quaternion, vel: THREE.Vector3): void;
}

export class PodBay {
  pods: BayPod[] = [];
  /** the automatic launch under way */
  seq: { i: number; t: number; phase: 'seal' | 'count' | 'drop' | 'clear'; site: string; beeps: number } | null = null;
  /** a recovery under way: the pod rising into its station */
  rec: { i: number; t: number } | null = null;

  constructor(private h: BayHost) {}

  async load() {
    const h = this.h;
    for (let i = 0; i < 4; i++) {
      const st = h.stations.find((s) => s.id === `0${i + 1}`);
      if (!st) continue;
      const station = await assets.load('pod_station');
      const model = await assets.load('landing_pod');
      st.node.updateWorldMatrix(true, false);
      const origin = st.node.getWorldPosition(new THREE.Vector3());
      station.root.position.copy(origin);
      h.root.add(station.root);
      for (const l of station.ofKind('light')) h.lights.addFromMarker(l.node, l.data, true);
      // the pod hangs with its front window to port (its Blender +Y onto the ship's -X)
      const seat = station.marker('pod', 'seat');
      const rest = origin.clone().add(seat ? seat.node.position : new THREE.Vector3(0, 2.38, 0));
      const restQ = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), Math.PI / 2);
      model.root.position.copy(rest);
      model.root.quaternion.copy(restQ);
      h.root.add(model.root);
      model.root.updateMatrixWorld(true);
      podDecals(model, `0${i + 1}`);
      setPodGear(model, 0);
      for (const l of model.ofKind('light')) if (l.data.group === 'ranger_cabin') h.lights.addFromMarker(l.node, l.data, true);
      // walkable: the cabin, hull and glazing on a body that is re-placed when the pod moves. Nobody walks on it then
      // (the crew is strapped in), and a fixed body meets the station's fixed bridge deck seamlessly (the character
      // controller jams on the joint between a fixed and a kinematic floor)
      const body = h.phys.world.createRigidBody(RAPIER.RigidBodyDesc.fixed().setTranslation(rest.x, rest.y, rest.z).setRotation(restQ));
      const meshes: THREE.Mesh[] = [];
      model.root.traverse((o) => {
        let part: string | undefined;
        for (let a: THREE.Object3D | null = o; a && a !== model.root && part === undefined; a = a.parent) part = a.userData.part;
        if ((o as THREE.Mesh).isMesh && (part === 'pod_cabin' || part === 'pod_hull' || part === 'pod_frames' || part === 'pod_glazing')) meshes.push(o as THREE.Mesh);
      });
      const inv = new THREE.Matrix4().copy(model.root.matrixWorld).invert();
      h.phys.addTrimesh(meshes, { body, frameInv: inv });
      // the hatch plug when shut (pod frame: the rear face is +z in three)
      const hb = h.phys.world.createCollider(RAPIER.ColliderDesc.cuboid(0.5, 0.95, 0.06).setTranslation(0, 1.56, 1.38).setCollisionGroups(groups(GROUP.WORLD, 0xffff)), body);
      // a flush threshold plate across the hatch (the cabin floor, the sill and the bridge deck meet there: one
      // smooth surface to walk over instead of a lip and a seam)
      h.phys.world.createCollider(RAPIER.ColliderDesc.cuboid(0.44, 0.02, 0.32).setTranslation(0, 0.60, 1.28).setCollisionGroups(groups(GROUP.WORLD, 0xffff)), body);
      const mover = (part: string): Mover | null => {
        const n = station.part(part);
        return n ? { node: n, base: n.position.clone(), dir: bdir(n.userData.axis ?? [1, 0, 0]).normalize(), travel: Number(n.userData.travel ?? 1) } : null;
      };
      const doors = ['door_p', 'door_s'].map(mover).filter(Boolean) as Mover[];
      const bridge = mover('bridge');
      const claws: Claw[] = [];
      for (let k = 0; k < 4; k++) {
        const n = station.part(`claw_${k}`);
        if (n) claws.push({ node: n, q0: n.quaternion.clone(), axis: bdir(n.userData.axis ?? [1, 0, 0]).normalize(), angle: (Number(n.userData.angle ?? -38) * Math.PI) / 180 });
      }
      // the bridge deck to walk on (station frame: x 1.40..2.92 at the walkway level)
      // (its top level with the pod's cabin floor, 2.38 + 0.62 m above the station origin)
      const bc = h.phys.world.createCollider(RAPIER.ColliderDesc.cuboid(0.78, 0.04, 0.56).setTranslation(origin.x + 2.16, origin.y + 2.96, origin.z).setCollisionGroups(groups(GROUP.WORLD, 0xffff)));
      const rec = pods.get(i);
      const docked = rec.docked && rec.state === 'bay';
      const p: BayPod = {
        i, model, station, rest, restQ, drop: 0, dropV: 0, body, hatch: podHatch(model), hatchTarget: rec.hatch === 'open' ? 1 : 0, hatchBlock: hb,
        doors, doorT: 0, doorTarget: 0, bridge, bridgeT: docked ? 1 : 0, bridgeTarget: docked ? 1 : 0, bridgeCol: bc, claws, clawT: 0, clawTarget: 0,
        well: 'pressurised', wellT: 0, gate: h.gate(i), screen: null, aux: null, visible: docked,
      };
      if (p.hatch) setPodHatch(p.hatch, p.hatchTarget);
      // the pilot's touchscreen and the auxiliary display
      const mk = model.marker('screen', 'pod_mfd');
      if (mk) { p.screen = new ScreenSurface(mk.node, mk.data.w ?? 0.66, mk.data.h ?? 0.38, (ctx, W, H) => this.drawMfd(p, ctx, W, H), 512, 1.4); p.screen.interval = 0.25; }
      const ma = model.marker('screen', 'pod_aux');
      if (ma) { p.aux = new ScreenSurface(ma.node, ma.data.w ?? 0.26, ma.data.h ?? 0.2, (ctx, W, H) => this.drawAux(p, ctx, W, H), 256, 1.3); p.aux.interval = 0.5; }
      this.pods.push(p);
      this.interactions(p);
      this.applyAll(p, true);
    }
  }

  private interactions(p: BayPod) {
    const h = this.h, m = p.model;
    const rec = () => pods.get(p.i);
    const busy = () => !!this.seq || !!this.rec;
    for (const id of ['pod_out', 'pod_in']) {
      const mk = m.marker('hatch', id);
      if (!mk) continue;
      h.addI({
        position: (out) => mk.node.getWorldPosition(out), radius: 0.55, range: 2.6,
        enabled: () => p.visible && !busy(),
        label: () => `${p.hatchTarget > 0.5 ? 'Close' : 'Open'} the hatch · POD 0${p.i + 1}`,
        use: () => { const e = this.setHatch(p, p.hatchTarget < 0.5); if (e) ui.toast(e, 'warn', 4); },
      });
    }
    for (const s of m.ofKind('seat')) {
      const pilot = s.id === 'pod_pilot';
      h.addI({
        // (at the headrest: the cushion is hidden behind the seat back from the vestibule)
        position: (out) => s.node.getWorldPosition(out).addScaledVector(_v.set(0, 1, 0).applyQuaternion(m.root.quaternion), 0.5), radius: 0.5, range: 2.4,
        enabled: () => p.visible && !busy() && h.game.player.mode !== 'seated',
        label: () => `${pilot ? 'Take the pilot seat' : 'Take a passenger seat'} · POD 0${p.i + 1}`,
        use: () => {
          h.sit(s.node, s.data.eye ?? 0.74, pilot ? 'pilot' : 'passenger', pilot, p.i);
          const r = rec();
          if (!r.occupants.includes('player')) r.occupants.push('player');
          r.harness = true;
          pods.active = p.i;
          bus.emit('sfx', { id: 'clamp', gain: 0.4, ui: true });
          if (pilot) setTimeout(() => this.h.game.openPanel('pod', { pod: p.i }), 250);
        },
      });
    }
  }

  // ------------------------------------------------------------------------------------------- controls
  setHatch(p: BayPod, open: boolean): string | null {
    const r = pods.get(p.i);
    if (open && r.hatch === 'locked') return 'The hatch is locked for flight.';
    if (open && p.well !== 'pressurised' && p.bridgeT < 0.99) return 'Bridge retracted: no pressurised way out of the hatch.';
    p.hatchTarget = open ? 1 : 0;
    r.hatch = open ? 'open' : 'closed';
    bus.emit('sfx', { id: 'hatch', pos: p.model.root.position, gain: 0.6 });
    return null;
  }

  /** the reasons an automatic launch cannot start (the interlocks), empty when clear */
  interlocks(i: number, seated: boolean): string[] {
    const p = this.pods[i], r = pods.get(i), out: string[] = [];
    if (!p) return ['No such pod.'];
    if (this.seq || this.rec) out.push('Another launch or recovery is under way.');
    if (r.state !== 'bay' || !r.docked) out.push(`${r.id} is not in its station.`);
    if (!seated) out.push('Take the pilot seat and fasten the harness.');
    if (r.condition < 0.4) out.push(`${r.id} needs repair (condition ${(r.condition * 100).toFixed(0)} %).`);
    if (r.fuel < POD_SPEC.fuelMax * 0.55 && !this.h.game.settings.creative.unlimitedResources) out.push(`Propellant ${(r.fuel / POD_SPEC.fuelMax * 100).toFixed(0)} %: refuel before a landing.`);
    // nobody in the launch well (behind the glass, only by climbing the rail: the bay checks anyway)
    const pl = this.h.game.player.pos;
    for (const q of this.pods) {
      const o = q.station.root.position;
      if (Math.abs(pl.x - o.x) < 2.8 && Math.abs(pl.z - o.z) < 3.6 && pl.y < o.y + 2.6) { out.push('Someone is in a launch well.'); break; }
    }
    return out;
  }

  /**
   * AUTOMATIC PLANETARY LANDING, the bay's part: seal, the exact ten-second countdown, release and drop. The site is
   * the pod's chosen landing zone. Returns an error or null.
   */
  launch(i: number, site: string, seated: boolean): string | null {
    const lock = this.interlocks(i, seated);
    if (lock.length) return lock[0];
    const r = pods.get(i), p = this.pods[i];
    r.site = site;
    r.state = 'sealing';
    p.hatchTarget = 0;
    r.hatch = 'closed';
    p.bridgeTarget = 0;
    if (p.gate) { p.gate.enabled = false; p.gate.setOpen(false); }
    this.seq = { i, t: 0, phase: 'seal', site, beeps: 11 };
    bus.emit('sfx', { id: 'hatch', pos: p.model.root.position, gain: 0.7 });
    mission.note(`${r.id}: automatic landing confirmed. Hatch closing, bridge retracting.`);
    return null;
  }

  /** abort before the drop: everything back to safe (the countdown may be aborted until T-0) */
  abort(): string | null {
    const s = this.seq;
    if (!s) return 'Nothing to abort.';
    if (s.phase === 'drop' || s.phase === 'clear') return 'Released: too late to abort in the bay (the flight can be aborted from orbit).';
    const p = this.pods[s.i], r = pods.get(s.i);
    this.seq = null;
    r.state = 'bay';
    r.hatch = 'closed';
    p.doorTarget = 0;
    p.clawTarget = 0;
    p.well = 'repressurising'; p.wellT = 0;
    ui.toast(`${r.id}: launch aborted · doors closing · well repressurising`, 'warn', 5);
    mission.note(`${r.id}: launch aborted in the countdown.`);
    bus.emit('sfx', { id: 'caution', ui: true });
    return null;
  }

  /** the countdown's remaining seconds (for the displays), or null */
  get countdown() { const s = this.seq; return s && s.phase === 'count' ? Math.max(0, 10 - s.t) : null; }

  /**
   * Recovery: the pod comes up through the open doors into its station (the orbit zone has flown it under the hull
   * and opened the doors); then claws, doors, pressure, bridge, gate, hatch.
   */
  receive(i: number) {
    const p = this.pods[i], r = pods.get(i);
    if (!p) return;
    this.seq = null;
    r.slot = pods.slotFor(i);
    r.state = 'capture';
    r.hatch = 'locked';
    p.visible = true;
    p.model.root.visible = true;
    p.drop = 9;
    p.dropV = 0;
    p.hatchTarget = 0;
    if (p.hatch) setPodHatch(p.hatch, 0);
    setPodGear(p.model, 0);
    p.doorT = 1; p.doorTarget = 1;
    p.clawT = 1; p.clawTarget = 1;
    p.bridgeT = 0; p.bridgeTarget = 0;
    p.well = 'vacuum';
    if (p.gate) { p.gate.enabled = false; p.gate.setOpen(false); }
    this.rec = { i, t: 0 };
    this.applyAll(p, true);
  }

  // ------------------------------------------------------------------------------------------- the clock
  update(dt: number) {
    const s = this.seq;
    if (s) this.stepLaunch(dt, s);
    if (this.rec) this.stepRecovery(dt);
    for (const p of this.pods) {
      const ease = (t: number, target: number, rate: number) => (t === target ? t : t + Math.sign(target - t) * Math.min(Math.abs(target - t), dt * rate));
      p.doorT = ease(p.doorT, p.doorTarget, 1 / 4.0);
      p.bridgeT = ease(p.bridgeT, p.bridgeTarget, 1 / 1.5);
      p.clawT = ease(p.clawT, p.clawTarget, 1 / 1.2);
      if (p.hatch && p.hatch.open !== p.hatchTarget) setPodHatch(p.hatch, ease(p.hatch.open, p.hatchTarget, 1 / 1.1));
      // the well: venting and repressurising take a few seconds; the gate opens again once pressure is back
      if (p.well === 'venting' || p.well === 'repressurising') {
        p.wellT += dt;
        if (p.wellT > 3.5) {
          p.well = p.well === 'venting' ? 'vacuum' : 'pressurised';
          if (p.well === 'pressurised' && p.gate && !this.seq && !this.rec) p.gate.enabled = true;
        }
      }
      this.applyAll(p);
    }
  }

  private stepLaunch(dt: number, s: NonNullable<PodBay['seq']>) {
    const p = this.pods[s.i], r = pods.get(s.i);
    s.t += dt;
    if (s.phase === 'seal') {
      if (s.t > 1.15 && r.hatch !== 'locked') {
        r.hatch = 'locked';
        mission.note(`${r.id}: hatch closed and locked. Harness fastened, cabin pressure holding, flight controls checked.`);
        bus.emit('sfx', { id: 'clamp', gain: 0.6, ui: true });
        bus.emit('sfx', { id: 'buckle', gain: 0.6, ui: true });
        bus.emit('sfx', { id: 'hiss', gain: 0.5, ui: true, delay: 0.25 });
      }
      if (s.t >= 1.6) {
        s.phase = 'count';
        s.t = 0;
        r.state = 'countdown';
        p.well = 'venting'; p.wellT = 0;
        ui.toast(`${r.id} · launch in 10`, 'info', 2);
        bus.emit('sfx', { id: 'ui_confirm', ui: true, gain: 0.7 });
      }
      return;
    }
    if (s.phase === 'count') {
      // one tone per second, exactly ten seconds from T-10 to T-0
      const left = Math.ceil(10 - s.t);
      if (left < s.beeps && left >= 1) {
        s.beeps = left;
        bus.emit('sfx', { id: left <= 3 ? 'caution' : 'chime', ui: true, gain: 0.5 });
        // the spoken countdown, from ten (each word cuts off anything left of the last, so the voice keeps time)
        bus.emit('voice:alert', { text: COUNT_WORDS[left], cut: true });
      }
      if (s.t >= 4 && p.doorTarget === 0) { p.doorTarget = 1; bus.emit('sfx', { id: 'blast', pos: p.station.root.position, gain: 0.6 }); }
      if (s.t >= 9) p.clawTarget = 1;
      if (s.t >= 10) {
        s.phase = 'drop';
        s.t = 0;
        r.state = 'launch';
        r.docked = false;
        p.dropV = 0;
        bus.emit('sfx', { id: 'clamp', ui: true, gain: 0.9 });
        bus.emit('voice:alert', { text: 'Release.', cut: true });
        mission.note(`${r.id}: T-0, released. Dropping through the bay doors on reaction control.`);
      }
      return;
    }
    if (s.phase === 'drop') {
      // reaction control pushes the pod straight down out of the station (2.4 m/s^2), clear of the hull
      p.dropV += 2.4 * dt;
      p.drop += p.dropV * dt;
      if (p.drop > 2.38 + 0.48 + 4.5) {
        s.phase = 'clear';
        s.t = 0;
        // hand over to the flight in the zone frame: position, attitude and velocity
        p.model.root.updateMatrixWorld(true);
        const pos = p.model.root.position.clone(), quat = p.model.root.quaternion.clone();
        const vel = new THREE.Vector3(0, -p.dropV, 0);
        p.visible = false;
        p.model.root.visible = false;
        r.state = 'descent';
        r.body = null;
        this.h.depart(s.i, pos, quat, vel);
      }
      return;
    }
    // clear: the pod is gone; doors close, claws reset, the well repressurises
    if (s.t > 2.5 && p.doorTarget === 1) { p.doorTarget = 0; p.clawTarget = 0; bus.emit('sfx', { id: 'blast', pos: p.station.root.position, gain: 0.5 }); }
    if (s.t > 6.5) { p.well = 'repressurising'; p.wellT = 0; this.seq = null; }
  }

  private stepRecovery(dt: number) {
    const rc = this.rec!, p = this.pods[rc.i], r = pods.get(rc.i);
    rc.t += dt;
    // up into the station on reaction control, braking to rest under the column
    if (p.drop > 0) {
      const v = Math.min(3.2, Math.sqrt(2 * 1.2 * p.drop) + 0.05);
      p.drop = Math.max(0, p.drop - v * dt);
      if (p.drop === 0) { p.clawTarget = 0; bus.emit('sfx', { id: 'clamp', ui: true, gain: 0.9 }); mission.note(`${r.id}: captured by the latch claws.`); }
      return;
    }
    if (p.clawT > 0.02) return;
    if (p.doorTarget === 1) { p.doorTarget = 0; bus.emit('sfx', { id: 'blast', pos: p.station.root.position, gain: 0.5 }); }
    if (p.doorT > 0.01) return;
    if (p.well === 'vacuum') { p.well = 'repressurising'; p.wellT = 0; return; }
    if (p.well !== 'pressurised') return;
    p.bridgeTarget = 1;
    if (p.bridgeT < 0.99) return;
    r.state = 'bay';
    r.docked = true;
    r.hatch = 'closed';
    r.body = null;
    this.rec = null;
    if (p.gate) p.gate.enabled = true;
    ui.toast(`${r.id} recovered · docked in station 0${p.i + 1} · pressure equal · hatch unlocked`, 'good', 6);
    mission.note(`${r.id}: berthed in its station, well repressurised, bridge extended, hatch unlocked.`);
    bus.emit('pod:recovered', rc.i);
  }

  /** pose every moving part, the pod and its colliders */
  private applyAll(p: BayPod, snap = false) {
    for (const d of p.doors) d.node.position.copy(d.base).addScaledVector(d.dir, d.travel * smooth(p.doorT));
    if (p.bridge) p.bridge.node.position.copy(p.bridge.base).addScaledVector(p.bridge.dir, -p.bridge.travel * (1 - smooth(p.bridgeT)));
    p.bridgeCol.setEnabled(p.bridgeT > 0.98);
    for (const c of p.claws) c.node.quaternion.copy(c.q0).multiply(_q.setFromAxisAngle(c.axis, c.angle * smooth(p.clawT)));
    p.hatchBlock.setEnabled(!p.hatch || p.hatch.open < 0.5);
    p.model.root.position.copy(p.rest).y -= p.drop;
    p.model.root.visible = p.visible;
    _v.copy(p.model.root.position);
    const t = p.body.translation();
    if (snap || Math.abs(t.x - _v.x) + Math.abs(t.y - _v.y) + Math.abs(t.z - _v.z) > 1e-5) { p.body.setTranslation(_v, true); if (snap) p.body.setRotation(p.restQ, true); }
    void _m;
  }

  // ------------------------------------------------------------------------------------------- displays
  private drawMfd(p: BayPod, ctx: CanvasRenderingContext2D, W: number, H: number) {
    const r = pods.get(p.i);
    ctx.fillStyle = '#04080b'; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = '#ff7a3a'; ctx.font = `600 ${H * 0.075}px sans-serif`; ctx.textAlign = 'left';
    ctx.fillText(`${r.id} · WSV-1 HALCYON`, W * 0.04, H * 0.11);
    ctx.fillStyle = '#7fd8e6'; ctx.font = `${H * 0.055}px monospace`;
    const site = r.site ? (BODY[r.body ?? '']?.name ?? '') + ' ' + r.site : '—';
    const rows: [string, string][] = [
      ['STATE', r.state.toUpperCase()], ['HATCH', r.hatch.toUpperCase()], ['HARNESS', r.harness ? 'FASTENED' : 'OPEN'],
      ['GEAR', r.gear.toUpperCase()], ['PROPELLANT', `${(r.fuel / POD_SPEC.fuelMax * 100).toFixed(0)} %`], ['BATTERY', `${(r.energy * 100).toFixed(0)} %`],
      ['WELL', p.well.toUpperCase()], ['SITE', site],
    ];
    rows.forEach(([k, v], j) => {
      const y = H * (0.22 + j * 0.085);
      ctx.fillStyle = '#5d7480'; ctx.textAlign = 'left'; ctx.fillText(k, W * 0.04, y);
      ctx.fillStyle = '#d8eef2'; ctx.textAlign = 'right'; ctx.fillText(v, W * 0.6, y);
    });
    const cd = this.seq && this.seq.i === p.i ? this.countdown : null;
    ctx.textAlign = 'center';
    if (cd !== null) {
      ctx.fillStyle = '#ffb347'; ctx.font = `700 ${H * 0.34}px monospace`;
      ctx.fillText(`T-${Math.ceil(cd)}`, W * 0.8, H * 0.6);
      ctx.font = `${H * 0.05}px sans-serif`; ctx.fillText('AUTOMATIC LANDING', W * 0.8, H * 0.78);
    } else {
      ctx.fillStyle = r.state === 'bay' ? '#5fe08a' : '#ffb347'; ctx.font = `600 ${H * 0.07}px sans-serif`;
      ctx.fillText(r.state === 'bay' ? 'READY' : r.state.toUpperCase(), W * 0.8, H * 0.5);
      ctx.fillStyle = '#5d7480'; ctx.font = `${H * 0.045}px sans-serif`;
      ctx.fillText('COMPUTER · AUTO LAND', W * 0.8, H * 0.62);
    }
  }

  private drawAux(p: BayPod, ctx: CanvasRenderingContext2D, W: number, H: number) {
    const r = pods.get(p.i);
    ctx.fillStyle = '#05090b'; ctx.fillRect(0, 0, W, H);
    ctx.font = `${H * 0.11}px monospace`; ctx.textAlign = 'left';
    const lines: [string, string][] = [['CABIN', '101 kPa'], ['O2', '21.0 %'], ['CO2', '0.04 %'], ['TEMP', '21 °C'], ['COND', `${(r.condition * 100).toFixed(0)} %`]];
    lines.forEach(([k, v], j) => {
      ctx.fillStyle = '#6b828c'; ctx.fillText(k, W * 0.06, H * (0.2 + j * 0.17));
      ctx.fillStyle = '#cfe9ee'; ctx.fillText(v, W * 0.5, H * (0.2 + j * 0.17));
    });
  }

  screensUpdate(dt: number) {
    for (const p of this.pods) {
      if (!p.visible) continue;
      for (const s of [p.screen, p.aux]) {
        if (!s) continue;
        (s as any).__t = ((s as any).__t ?? 0) - dt;
        if ((s as any).__t <= 0) { (s as any).__t = s.interval; s.redraw(); }
      }
    }
  }
}

const smooth = (t: number) => { const x = clamp(t, 0, 1); return x * x * (3 - 2 * x); };
