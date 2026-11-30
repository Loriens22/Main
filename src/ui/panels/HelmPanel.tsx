import { useEffect, useState } from 'preact/hooks';
import * as THREE from 'three';
import type { Game } from '../../core/Game';
import { bus } from '../../core/events';
import { PanelFrame } from '../App';
import { ASTERION_DESTINATIONS, BODY } from '../../space/Bodies';
import { ASTERION, asterionActivity, LY, PLANET, starFlare } from '../../space/Asterion';
import { equatorBasis, state } from '../../space/Ephemeris';
import { story } from '../../core/Story';
import { fmtDays, WARP_FACTORS } from '../../space/HalcyonFlight';
import { HELM_CAMS } from '../../world/space/HalcyonHelm';
import { fmtClock } from '../../world/space/OrbitZone';
import { ui } from '../store';
import { SciLink } from '../Science';
import { pods, POD_SPEC } from '../../space/Pods';
import { mission } from '../../mission/Mission';

const KV = ({ k, v, warn, good }: { k: string; v: any; warn?: boolean; good?: boolean }) =>
  <div class="kv"><span>{k}</span><b style={warn ? { color: 'var(--warn)' } : good ? { color: 'var(--good, #7fe08a)' } : {}}>{v}</b></div>;
const Bar = ({ f, warn }: { f: number; warn?: boolean }) => <div class="bar"><i style={{ width: `${Math.max(0, Math.min(1, f)) * 100}%`, background: warn ? 'var(--warn)' : undefined }} /></div>;
const TABS: [string, string][] = [['commands', 'Bridge commands'], ['flight', 'Helm'], ['warp', 'Warp field'], ['route', 'Route · clocks'], ['system', 'Asterion'], ['view', 'Cameras · comfort']];
const AU_M = 1.495978707e11;
const PCOL: Record<string, string> = { lyravia: '#9fe6c8', cindervale: '#6f8fd8', verdantis: '#3fd0a6', nivalith: '#d6d2f4' };

/** the ASTERION BINARY SYSTEM map: the pair, the four orbits and worlds where they are now, the ship and its course */
function SystemMap({ o, h }: { o: any; h: any }) {
  const jd = o.jd, B = equatorBasis('asterion');
  const S = 150 / 0.27;
  const xy = (r: number[]) => [(r[0] * B.e1[0] + r[1] * B.e1[1] + r[2] * B.e1[2]) / AU_M * S, -(r[0] * B.e2[0] + r[1] * B.e2[1] + r[2] * B.e2[2]) / AU_M * S];
  const ship = h.phase === 'approach' && h.approach && BODY[h.approach.target].system === 'asterion' ? h.sysPos(jd).r : o.body.system === 'asterion' ? state(o.body.id, jd).r : null;
  let path = '';
  if (h.phase === 'approach' && h.approach) {
    const a = { ...h.approach }, pts: string[] = [];
    for (let i = 0; i <= 40; i++) {
      a.t = (i / 40) * a.T;
      const jdi = jd + (a.t - h.approach.t) / 86400, rel = h.approachRelOf(a, jdi);
      const p = xy(state(a.target, jdi).r.map((x: number, k: number) => x + rel[k]));
      pts.push(`${p[0].toFixed(1)},${p[1].toFixed(1)}`);
    }
    path = pts.join(' ');
  }
  const sp = ship ? xy(ship) : null;
  return (
    <svg viewBox="-175 -175 350 350" style={{ width: '100%', maxWidth: '340px', display: 'block', margin: '0 auto', background: '#05070a', border: '1px solid var(--line)' }}>
      <text x="0" y="-160" fill="#e8eef2" font-size="11" text-anchor="middle" letter-spacing="2">ASTERION BINARY SYSTEM</text>
      {ASTERION.planets.map((p) => <circle cx="0" cy="0" r={p.a * S} fill="none" stroke="#2a3a44" stroke-width="0.8" />)}
      <circle cx="0" cy="0" r={0.048 * S} fill="none" stroke="#5a2a20" stroke-width="0.6" stroke-dasharray="2 3" />
      {['asterion_a', 'asterion_b'].map((id, i) => { const p = xy(state(id, jd).r); return <circle cx={p[0]} cy={p[1]} r={i ? 2.6 : 3.4} fill={i ? '#ff8e5c' : '#ffb27a'} />; })}
      {ASTERION.planets.map((p) => {
        const q = xy(state(p.id, jd).r);
        return <g><circle cx={q[0]} cy={q[1]} r={p.id === o.body.id ? 4.5 : 3.5} fill={PCOL[p.id]} stroke={p.id === o.body.id ? '#fff' : 'none'} />
          <text x={q[0] + 7} y={q[1] - 6} fill="#cfd8de" font-size="9.5">{p.name.toUpperCase()}</text></g>;
      })}
      {path && <polyline points={path} fill="none" stroke="#f2c14e" stroke-width="1" stroke-dasharray="3 2" />}
      {sp && <path d={`M ${sp[0]} ${sp[1] - 6} L ${sp[0] + 4} ${sp[1] + 4} L ${sp[0] - 4} ${sp[1] + 4} Z`} fill="none" stroke="#f2c14e" stroke-width="1.2" />}
      <text x="-168" y="166" fill="#6d7c86" font-size="8">0.1 AU</text>
      <line x1="-168" y1="158" x2={-168 + 0.1 * S} y2="158" stroke="#6d7c86" stroke-width="1" />
      <text x="168" y="166" fill="#6d7c86" font-size="8" text-anchor="end">dashed: binary stability limit</text>
    </svg>
  );
}
const WARPS = [1, 10, 100, 1000, 10000, 86400];

/**
 * The Halcyon's helm computer (bridge): MANUAL CONTROL or FULL AUTOPILOT, the flight programs, the speculative warp
 * field's controls (destination, warp factor, alignment, symmetry trim, ramp, engagement, exit, emergency
 * termination), the route with its clocks, and the cinematic cameras.
 */
export function HelmPanel({ game, close, tab: first }: { game: Game; close: () => void; tab?: string }) {
  const [tab, setTab] = useState(first ?? 'commands');
  const [monitor, setMonitor] = useState(false);
  const [, setN] = useState(0);
  useEffect(() => { const t = setInterval(() => setN((n) => n + 1), 250); return () => clearInterval(t); }, []);
  const o: any = game.zones.get('orbit');
  const pz: any = game.zones.get('platform');
  const h = o?.hal;
  if (!h) return <PanelFrame title="WSV-1 Halcyon" sub="helm" close={close}><p>The helm is aboard the Halcyon.</p></PanelFrame>;
  const eng = pz?.eng;
  const act = (f: () => string | null | void) => () => { bus.emit('ui:click'); const e = f(); if (e) ui.toast(e, 'warn', 4); setN((n) => n + 1); };
  const phase: string = h.phase;
  const atEarth = o.body.id === 'earth' && !o.halcyonAway;
  let body: any = null;

  if (tab === 'commands') {
    // the bridge's command list (Part 2 directive, section 33), each wired to the systems the other pages run
    const world: string | null = PLANET[o.body.id] && o.body.system === 'asterion' ? o.body.id : null;
    const sites = world ? PLANET[world].sites : [];
    const home = o.body.system === 'asterion' || o.halcyonAway;
    const bay = pz?.bay;
    const unl = !!game.settings.creative.unlimitedResources;
    const cmd = (label: string, f: () => string | null | void, ok?: string, warn?: boolean) =>
      <button class={`btn ${warn ? 'warn' : ''}`} onClick={act(() => { const e = f(); if (!e && ok) ui.toast(ok, 'info', 5); return e; })}>{label}</button>;
    const dispatch = (i: number) => {
      const r = pods.get(i), bp = bay?.pods?.[i];
      if (!world) return 'Pods fly to the Asterion worlds: enter a parking orbit there first.';
      if (phase !== 'free') return 'Hold a parking orbit first.';
      if (!bp) return 'The pod bay is aboard the Halcyon.';
      if (r.state !== 'bay' || !r.docked) return `${r.id} is not in its station.`;
      if (bay.seq || bay.rec) return 'A launch or recovery is under way in the bay.';
      if (r.condition < 0.4 || (r.fuel < POD_SPEC.fuelMax * 0.55 && !unl)) return `${r.id} needs servicing first: REPAIR SYSTEMS.`;
      if (!sites.some((x) => x.id === r.site)) r.site = sites[0].id;
      if (bp.gate) { bp.gate.enabled = true; bp.gate.setOpen(true); }
      const e = bay.setHatch(bp, true);
      if (e) return e;
      const st = sites.find((x) => x.id === r.site)!;
      mission.note(`${r.id} dispatched for ${PLANET[world].name}, ${st.name}: gate and hatch open.`);
      ui.toast(`${r.id} ready for ${PLANET[world].name} · ${st.name} (${st.id.toUpperCase()}): board it in station ${r.slot + 1}, take the pilot seat and confirm AUTOMATIC PLANETARY LANDING`, 'info', 9);
      return null;
    };
    const openBay = () => {
      if (!bay?.pods?.length) return 'The pod bay is aboard the Halcyon.';
      if (bay.seq || bay.rec) return 'A launch or recovery is under way in the bay.';
      let n = 0;
      for (const bp of bay.pods) {
        const r = pods.get(bp.i);
        if (bp.gate && r.docked && r.state === 'bay' && bp.well === 'pressurised') { bp.gate.enabled = true; bp.gate.setOpen(true); n++; }
      }
      return n ? null : 'No station is ready to open.';
    };
    const recall = () => {
      const landed = pods.pods.map((r, i) => [r, i] as const).filter(([r]) => r.state === 'landed');
      if (!landed.length) return pods.recalls.size ? 'The recalled pod is already on its way back.' : 'No pod is on a surface.';
      for (const [, i] of landed) { const e = pods.recall(i, unl); if (e) return e; }
      return null;
    };
    const repair = () => {
      const fixed = pods.pods.map((r, i) => [r, i] as const).filter(([r]) => r.docked && r.state === 'bay' && (r.condition < 1 || r.fuel < POD_SPEC.fuelMax || r.energy < 1));
      for (const [, i] of fixed) pods.repair(i, false);
      const reactor = eng ? (eng.state === 'off' || eng.level < 0.05 ? 'reactor cold (start it from engineering)' : `reactor ${(eng.level * 100).toFixed(0)} %`) : 'reactor nominal';
      ui.toast(`Systems check: ${fixed.length ? `${fixed.map(([r]) => r.id).join(', ')} serviced and refuelled` : 'pods serviced'} · ${reactor} · field ${h.field > 0.01 ? (h.field * 100).toFixed(0) + ' %' : 'off'} · life support nominal`, 'good', 6);
      return null;
    };
    const fmtPod = (r: any, i: number) => {
      const away = pods.recalls.get(i);
      const where = away !== undefined ? `returning · docks in ${Math.ceil(away)} s` : r.state === 'bay' ? `station ${r.slot + 1}` : r.state === 'landed' ? `landed · ${BODY[r.body]?.name ?? r.body} ${String(r.site ?? '').toUpperCase()}` : r.state;
      const crew = r.occupants.length ? r.occupants.map((x: string) => (x === 'player' ? 'Commander (you)' : x)).join(', ') : 'nobody aboard';
      return <KV k={r.id} v={`${where} · ${crew} · propellant ${(r.fuel / POD_SPEC.fuelMax * 100).toFixed(0)} % · condition ${(r.condition * 100).toFixed(0)} %`} warn={r.state !== 'bay' && r.state !== 'landed'} good={r.state === 'bay'} />;
    };
    const onSurface = pods.pods.filter((r) => r.state === 'landed');
    body = (
      <div class="grid2">
        <div>
          <h4>Departure and warp</h4>
          <div class="btnrow cmds">
            {cmd('DEPART PLATFORM', () => { if (phase !== 'berthed') return 'Not in the Meridian cradle.'; const e = h.release(); if (e) return e; h.program = 'clear'; return null; }, 'Cradle release: the ship clears the platform on thrusters.')}
            {cmd('SET TARGET SYSTEM', () => { if (home) { ui.toast('Target system: Sol · the Earth and the Meridian cradle', 'info', 5); return null; } h.target = h.target && ASTERION_DESTINATIONS.includes(h.target) ? h.target : 'lyravia'; setTab('warp'); return null; }, home ? undefined : `Target system: Asterion binary, 4.24 ly · arrival world ${BODY[h.target]?.name ?? 'Lyravia'}`)}
            {cmd('ENGAGE WARP PREPARATION', () => { if (phase === 'warp') return 'Already in warp.'; o.halHooks.reactorToFull(); const e = h.setProgram('stage'); if (e) return e; if (o.halHooks.reactorLevel() >= 0.95) h.ramp(true); return null; }, 'Warp preparation: reactor to full, aligning with the route; the field charges at full output.')}
            {cmd('MANUAL WARP CONTROL', () => { h.mode = 'manual'; h.program = 'none'; setTab('warp'); return null; })}
            {cmd('FULL AUTOPILOT', () => h.autoDepart(), home ? 'Full autopilot: the ship flies home and berths in the cradle.' : 'Full autopilot: departure, field, warp and orbit insertion.')}
            {cmd('SLEEP TO ARRIVAL', () => (phase === 'warp' || phase === 'approach' || h.program !== 'none' ? null : 'Set a course first: the capsules sleep the crew through a crossing or a transfer.'), 'Hibernation capsules amidships, port side: lie down in one and choose Sleep to arrival.')}
            {cmd('ENTER PLANETARY ORBIT', () => { if (phase === 'approach' || phase === 'warp') { h.mode = 'auto'; return null; } if (!world) return 'Enter orbit at an Asterion world: the warp crossing ends in one.'; if (h.target && h.target !== o.body.id && ASTERION_DESTINATIONS.includes(h.target)) return h.transfer(h.target); return h.setProgram('hold'); }, 'Orbit insertion programmed: parking orbit held.')}
            {cmd('RETURN TO EARTH', () => { if (!home) return 'Already in Earth orbit.'; if (pods.away()) return 'Recover every pod first.'; return h.autoDepart(); }, 'Course for Sol: field, warp and the approach to the Meridian cradle on autopilot.')}
          </div>
          <h4>Pods and surface crew</h4>
          <div class="btnrow cmds">
            {cmd('OPEN POD BAY', openBay, 'Pod bay open: gates open onto the walkway.')}
            {[0, 1, 2, 3].map((i) => cmd(`DISPATCH POD 0${i + 1}`, () => dispatch(i)))}
            {cmd('MONITOR SURFACE CREW', () => { setMonitor(!monitor); return null; })}
            {cmd('RECALL POD', recall, `Recall: automatic return under way (about ${Math.round(95 / 60 * 10) / 10} minutes).`)}
            {cmd('REPAIR SYSTEMS', repair)}
          </div>
        </div>
        <div>
          <h4>Status</h4>
          <KV k="Ship" v={`${phase.toUpperCase()} · ${h.mode === 'auto' ? 'FULL AUTOPILOT' : 'MANUAL'}${h.program !== 'none' ? ' · program ' + h.program.toUpperCase() : ''}`} />
          <KV k="Orbit" v={world ? `${PLANET[world].name} parking orbit${pods.away() ? ' · held while a pod is away' : ''}` : atEarth ? 'Earth · Meridian platform' : o.body.name ?? '—'} />
          <KV k="Surface crew" v={onSurface.length ? onSurface.map((r) => `${r.id}: ${r.occupants.length ? r.occupants.map((x) => (x === 'player' ? 'Commander' : x)).join(', ') : 'unmanned'}`).join(' · ') : 'nobody on a surface'} />
          {(monitor || onSurface.length > 0 || pods.recalls.size > 0) && pods.pods.map(fmtPod)}
          <p class="note">These are the bridge's standing commands. The Helm, Warp field, Route and Asterion pages hold the detailed controls; each pod is flown from its own pilot seat (AUTOMATIC PLANETARY LANDING, AUTOMATIC RETURN, RECOVER POD, RETURN TO STARSHIP). Nothing here bypasses the warp interlocks: no warp with a pod away or the dorsal airlock open.</p>
        </div>
      </div>
    );
  } else if (tab === 'flight') {
    const free = phase === 'free';
    const orb = free ? h.orbit() : null;
    const R = o.body.R;
    const cr = new THREE.Vector3(), cq = new THREE.Quaternion();
    const hasCradle = free && h.ctx.cradle(cr, cq);
    const maxW = h.maxWarp();
    body = (
      <div class="grid2">
        <div>
          <h4>Control</h4>
          <div class="row" style={{ display: 'flex', gap: '8px', flexWrap: 'wrap' }}>
            <button class={`btn ${h.mode === 'manual' ? 'on' : ''}`} onClick={act(() => { h.mode = 'manual'; h.program = 'none'; })}>Manual control</button>
            <button class={`btn ${h.mode === 'auto' ? 'on' : ''}`} onClick={act(() => h.autoDepart())}>Full autopilot</button>
            <button class={`btn ${h.assist ? 'on' : ''}`} onClick={act(() => { h.assist = !h.assist; })}>Stability Assist {h.assist ? 'on' : 'off'}</button>
          </div>
          <p class="note">{h.mode === 'auto'
            ? 'Full autopilot: the navigator releases the cradle, clears the platform, climbs to a staging orbit clear of traffic and on the route\'s side, aligns the ship, brings the reactor to full output, forms the field, flies the route, drops out short of the target and puts her in a parking orbit. Any program can be cancelled with Manual control.'
            : 'Manual control from the pilot or co-pilot seat: W/S A/D Q/E attitude, I/K J/L U/O translation, Shift/Ctrl throttle (Z/X), R Stability Assist. On a phone the flight cluster drives the same controls.'}</p>
          <h4>State</h4>
          <KV k="Phase" v={h.status} />
          {free && <>
            <KV k="Altitude" v={`${(h.altitude / 1000).toFixed(1)} km above ${o.body.name}`} />
            <KV k="Apoapsis · periapsis" v={`${isFinite(orb.ra) ? ((orb.ra - R) / 1000).toFixed(0) : '∞'} · ${((orb.rp - R) / 1000).toFixed(0)} km`} warn={orb.rp - R < 200e3} />
            <KV k="Speed relative to the frame" v={`${h.v.length().toFixed(2)} m/s`} />
            <KV k="Inertial speed" v={`${(Math.hypot(...orb.v) / 1000).toFixed(3)} km/s`} />
            {hasCradle && <KV k="Meridian cradle" v={`${(cr.distanceTo(h.p) / 1000).toFixed(2)} km`} />}
            <KV k="Throttle · drive" v={`${(h.throttle * 100).toFixed(0)} % · 0.4 g fusion drive (fiction)`} />
          </>}
          <KV k="Reactor" v={eng ? `${eng.stateName} · ${(eng.level * 100).toFixed(0)} %` : '—'} good={eng?.level > 0.95} warn={eng && eng.level < 0.95} />
          {eng && eng.level < 0.95 && <button class="btn" onClick={act(() => o.halHooks.reactorToFull())}>Request full power from engineering</button>}
        </div>
        <div>
          <h4>Programs</h4>
          <div class="row" style={{ display: 'flex', gap: '8px', flexWrap: 'wrap' }}>
            {phase === 'berthed' && <button class="btn" onClick={act(() => h.release())}>Release the cradle</button>}
            {free && hasCradle && cr.distanceTo(h.p) < 2000 && <button class="btn" onClick={act(() => h.setProgram('clear'))}>Clear the platform</button>}
            {free && <button class="btn" onClick={act(() => h.setProgram('climb'))}>Climb to staging orbit</button>}
            {free && <button class="btn" onClick={act(() => h.setProgram('stage'))}>Align with the route</button>}
            {free && <button class="btn" onClick={act(() => h.setProgram('hold'))}>Hold</button>}
            {free && atEarth && <button class="btn" onClick={act(() => h.setProgram('berth'))}>Return to the cradle</button>}
            {free && h.program !== 'none' && <button class="btn warn" onClick={act(() => h.setProgram('none'))}>Cancel program</button>}
          </div>
          <h4>Time compression</h4>
          <div class="seg">{WARPS.map((w) => <button class={o.warp === w ? 'on' : ''} disabled={w > maxW && w !== 1} onClick={act(() => o.setWarp(w))}>{w === 86400 ? '1 d/s' : `×${w}`}</button>)}</div>
          <p class="note">The flight allows up to ×{maxW >= 86400 ? '86400 (1 day per second)' : maxW} now: burns, the field's charge and the spin-up and spin-down of the bubble are flown in real time.</p>
          <h4>Interlocks</h4>
          {h.interlocks().length ? h.interlocks().map((x: string) => <KV k="⚠" v={x} warn />) : <KV k="Warp interlocks" v="CLEAR" good />}
        </div>
      </div>
    );
  } else if (tab === 'warp') {
    const home = o.body.system === 'asterion' || o.halcyonAway;
    const r = h.route;
    const inWarp = phase === 'warp';
    body = (
      <div class="grid2">
        <div>
          <h4>Destination</h4>
          {home
            ? <KV k="Route" v="Asterion → Sol · the Earth and the Meridian cradle" />
            : <div class="seg">{ASTERION_DESTINATIONS.map((id) => <button class={h.target === id ? 'on' : ''} disabled={inWarp} onClick={act(() => { h.target = id; })}>{BODY[id].name}</button>)}</div>}
          <h4>Warp factor (fictional)</h4>
          <div class="seg">{WARP_FACTORS.map((w) => <button class={h.wf === w.wf ? 'on' : ''} disabled={inWarp} onClick={act(() => { h.wf = w.wf; })}>{w.wf}</button>)}</div>
          <KV k="Crossing in the bubble" v={`${h.warpDays} days · effective ${h.effectiveC().toFixed(0)}× light speed`} />
          <KV k="Distance" v={`${ASTERION.distanceLy.toFixed(2)} ly (${((ASTERION.distanceLy * LY) / 1.495978707e11).toFixed(0)} AU)`} />
          <h4>Envelope</h4>
          <KV k="Field charge" v={`${(h.field * 100).toFixed(1)} %`} good={h.field > 0.98} />
          <Bar f={h.field} />
          <KV k="Field symmetry" v={`${(h.symmetry * 100).toFixed(2)} %`} warn={h.symmetry < 0.985} />
          <KV k="Envelope stability" v={`${(h.stability * 100).toFixed(0)} %`} warn={h.stability < 0.85} />
          <Bar f={h.stability} warn={h.stability < 0.85} />
          {phase === 'free' && <KV k="Bubble alignment (bow to route)" v={`${h.alignError().toFixed(2)}°`} warn={h.alignError() > 0.5} good={h.alignError() <= 0.5} />}
          {phase === 'free' && (() => { const w = h.routeWindowIn(); return <KV k="Route window" v={w === 0 ? 'OPEN · the route clears the planet' : isFinite(w) ? `opens in ${fmtDays(w)}` : 'not on this orbit: climb higher'} good={w === 0} warn={w > 0} />; })()}
          <div class="row" style={{ display: 'flex', alignItems: 'center', gap: '10px', marginTop: '6px' }}>
            <span style={{ fontSize: '11px', letterSpacing: '0.12em' }}>SYMMETRY TRIM</span>
            <input type="range" min={-0.05} max={0.05} step={0.0005} value={h.trim} disabled={h.assist} onInput={(e) => { h.trim = Number((e.target as HTMLInputElement).value); }} style={{ flex: 1 }} />
          </div>
          <p class="note">{h.assist ? 'Stability Assist is trimming the symmetry (turn it off on the Helm page to trim by hand).' : 'Trim by hand: keep the symmetry above 98.5 %; below 60 % stability the envelope collapses safely.'}</p>
        </div>
        <div>
          <h4>Sequence</h4>
          <div class="row" style={{ display: 'flex', gap: '8px', flexWrap: 'wrap' }}>
            {!inWarp && <button class={`btn ${h.fieldCmd > 0 ? 'on' : ''}`} onClick={act(() => { if (o.halHooks.reactorLevel() < 0.95) return 'Reactor not at full output: request full power first.'; h.ramp(h.fieldCmd <= 0); })}>{h.fieldCmd > 0 ? 'Hold the charge' : 'Ramp up the field'}</button>}
            {!inWarp && <button class="btn" onClick={act(() => h.setProgram('stage'))}>Auto-align</button>}
            {!inWarp && <button class="btn warn" onClick={act(() => h.engage())}>Approve transition · ENGAGE</button>}
            {inWarp && h.drop && <button class="btn" onClick={act(() => h.ramp(true))}>Ramp up the field</button>}
            {inWarp && h.drop && <button class="btn warn" onClick={act(() => h.reEngage())}>Re-engage</button>}
            {inWarp && !h.drop && <button class="btn" onClick={act(() => h.exitWarp())}>Controlled warp EXIT</button>}
            <button class="btn warn" onClick={act(() => h.terminate())}>EMERGENCY FIELD TERMINATION</button>
          </div>
          {inWarp && r && <>
            <KV k="Exit window" v={r.t < r.exitWindow[0] ? `opens in ${fmtDays(r.exitWindow[0] - r.t)}` : r.exitAsked ? 'EXIT COMMANDED' : 'OPEN'} warn={r.t >= r.exitWindow[0] && !r.exitAsked} />
            <KV k="Trajectory error" v={`${(Math.hypot(r.xt[0], r.xt[1]) / 1e6).toFixed(2)} thousand km${h.assist ? ' · assist trimming' : ' · trim with yaw / pitch'}`} warn={Math.hypot(r.xt[0], r.xt[1]) > 5e6} />
          </>}
          <h4>Interlocks</h4>
          {h.interlocks().length && !inWarp ? h.interlocks().map((x: string) => <KV k="⚠" v={x} warn />) : <KV k="Warp interlocks" v={inWarp ? 'IN WARP' : 'CLEAR'} good />}
          <p class="note">The warp drive is speculative physics: an Alcubierre-style field needs negative energy density that nobody knows how to make. The game treats it as a fictional engineering assumption with a consistent envelope; the 4.24 light-years are real. Warp is inhibited while berthed, with the dorsal airlock open, with a pod away, below the staging altitude or within 500 km of the platform.</p>
          <SciLink id="warp" label="the warp drive" />
        </div>
      </div>
    );
  } else if (tab === 'route') {
    const r = h.route;
    const flown = r ? (h.routeS(r, r.t) / LY) : 0;
    body = (
      <div class="grid2">
        <div>
          <h4>Route</h4>
          {r ? <>
            <KV k="From · to" v={`${r.from === 'sol' ? 'Sol (Earth)' : 'Asterion'} → ${BODY[r.target].name}`} />
            <KV k="Flown · to go" v={`${flown.toFixed(3)} ly · ${h.lyToGo.toFixed(3)} ly`} />
            <Bar f={h.progress} />
            <KV k="Warp factor · effective" v={`${r.wf} · ${h.effectiveC(r.wf).toFixed(0)}× c (fiction)`} />
            <KV k="Frame" v={h.progress < 0.5 ? 'Solar System (heliocentric ecliptic)' : 'Asterion system (barycentric, same axes)'} />
            <KV k="Arrival in orbit" v={fmtDays(h.eta)} />
            <KV k="Energy demand" v={eng ? `${eng.readings.thermalMW.toFixed(0)} MW thermal` : '—'} />
          </> : <KV k="Route" v={phase === 'approach' ? `sublight approach to ${BODY[h.approach.target].name}` : 'no route under way'} />}
          {phase === 'approach' && <KV k="Insertion in" v={fmtDays(h.eta)} />}
        </div>
        <div>
          <h4>Clocks</h4>
          <KV k="Ship (proper) time" v={fmtClock(o.met)} />
          <KV k="Earth reference" v={fmtClock(o.earthT)} />
          <p class="note">Inside the bubble the ship is in free fall: in this fiction no time dilation separates the two clocks (and no known physics allows the trip at all).</p>
          <h4>Hibernation</h4>
          <p class="note">The capsules amidships (port side) sleep the crew through the crossing: SLEEP TO ARRIVAL, WAKE AT THE WAYPOINT (half way) or a custom interval. Hibernation is optional: stay awake and watch from the bridge if you like.</p>
        </div>
      </div>
    );
  } else if (tab === 'system') {
    const here = o.body.system === 'asterion' && phase === 'free';
    const sv = h.survey;
    const cur = PLANET[o.body.id];
    const fa = starFlare('asterion_a', o.jd), fb = starFlare('asterion_b', o.jd), mag = asterionActivity(o.jd);
    body = (
      <div class="grid2">
        <div>
          <SystemMap o={o} h={h} />
          <h4>The pair</h4>
          <KV k="Asterion A · B" v={`${ASTERION.stars[0].spectral} ${ASTERION.stars[0].teff} K · ${ASTERION.stars[1].spectral} ${ASTERION.stars[1].teff} K`} />
          <KV k="Binary" v={`${ASTERION.binary.separationAu} AU apart · ${ASTERION.binary.periodDays} d orbit`} />
          <KV k="Flare activity" v={`A ${fa.level > 0.01 ? `+${(fa.level * 100).toFixed(0)} %` : 'quiet'} · B ${fb.level > 0.01 ? `+${(fb.level * 100).toFixed(0)} %` : 'quiet'}`} warn={fa.level > 0.3 || fb.level > 0.3} />
          <KV k="Magnetospheric activity" v={mag > 0.8 ? `STORM (${mag.toFixed(2)})` : mag > 0.45 ? `active (${mag.toFixed(2)})` : `quiet (${mag.toFixed(2)})`} warn={mag > 0.8} />
        </div>
        <div>
          <h4>Worlds</h4>
          {ASTERION.planets.map((p) => {
            const est = here && p.id !== o.body.id ? h.transferEstimate(p.id) : null;
            return (
              <div style={{ borderTop: '1px solid var(--faint)', padding: '6px 0' }}>
                <KV k={`${p.index} · ${p.name}`} v={here && p.id === o.body.id ? 'IN ORBIT' : h.approach?.target === p.id ? `EN ROUTE · ${fmtDays(h.eta)}` : est ? `${(est.D / AU_M).toFixed(3)} AU away · ${fmtDays(est.T)}` : `orbit ${p.a} AU · ${p.period} d`} good={(here && p.id === o.body.id) || h.approach?.target === p.id} />
                <div class="note" style={{ marginTop: '2px' }}>{p.look}. {p.pressure} bar, {p.temp[0]}…{p.temp[1]} °C, {p.gravity.toFixed(1)} m/s².</div>
                {est && <button class="btn" style={{ marginTop: '4px' }} onClick={act(() => h.transfer(p.id))}>Transfer to {p.name}</button>}
              </div>
            );
          })}
          <h4>Orbital survey{cur ? ` · ${cur.name}` : ''}</h4>
          {cur && here ? <>
            {sv ? <><KV k="Mapping" v={`${((sv.t / sv.T) * 100).toFixed(0)} %`} /><Bar f={sv.t / sv.T} /></>
              : <button class="btn" disabled={!here} onClick={act(() => h.startSurvey())}>{story.has('survey_' + cur.id) ? 'Run the survey again' : 'Run orbital survey'}</button>}
            {story.has('survey_' + cur.id) && <>
              <KV k="Day · tilt · albedo" v={`${cur.dayHours} h · ${cur.tilt}° · ${cur.albedo}`} />
              <KV k="Equilibrium temperature" v={`${cur.teq} K`} />
              <KV k="Magnetic field · surface dose" v={`${cur.magnetic} µT · ${cur.radiation} mSv/day`} warn={cur.radiation > 0.3} />
              <KV k="Moons" v={cur.moons} />
              <KV k="Landing zones" v={cur.sites.map((x) => `${x.name} (${x.lat}°, ${x.lon}°)`).join(' · ')} />
              {cur.scan.map((x) => <div class="note" style={{ marginTop: '3px' }}>• {x}</div>)}
            </>}
          </> : <p class="note">The survey suite maps an Asterion world from its parking orbit{phase === 'approach' ? ' (under way now)' : ''}.</p>}
          <p class="note">Transfers between the worlds are flown on the conventional drive (a fictional 0.3 g fusion torch): accelerate, turn over half way, brake into the parking orbit. Time compression up to ×2000.</p>
          <SciLink id={cur ? cur.id : 'binary'} label={cur ? cur.name : 'planets of two suns'} />
        </div>
      </div>
    );
  } else {
    const cf = game.settings.comfort;
    const set = (k: 'reducedFlashing' | 'motionComfort' | 'scientificSilence') => () => { bus.emit('ui:click'); cf[k] = !cf[k]; game.settings.changed('comfort'); setN((n) => n + 1); };
    body = (
      <div class="grid2">
        <div>
          <h4>Cinematic warp camera</h4>
          <div class="seg">{HELM_CAMS.map(([c, l]) => <button class={pz?.helm.cam === c ? 'on' : ''} onClick={act(() => pz?.helm.setCam(c))}>{l}</button>)}</div>
          <p class="note">V cycles the cameras from the helm. External views keep the ship's real geometry in view.</p>
        </div>
        <div>
          <h4>Comfort</h4>
          <button class={`btn ${cf.reducedFlashing ? 'on' : ''}`} onClick={set('reducedFlashing')}>Reduced flashing</button>{' '}
          <button class={`btn ${cf.motionComfort ? 'on' : ''}`} onClick={set('motionComfort')}>Motion-sickness reduction</button>{' '}
          <button class={`btn ${cf.scientificSilence ? 'on' : ''}`} onClick={set('scientificSilence')}>Scientific external silence</button>
        </div>
      </div>
    );
  }
  return <PanelFrame title="WSV-1 Halcyon" sub="helm computer" close={close} tabs={TABS} tab={tab} setTab={setTab}>{body}</PanelFrame>;
}
