import { useEffect, useState } from 'preact/hooks';
import * as THREE from 'three';
import type { Game } from '../../core/Game';
import { bus } from '../../core/events';
import { PanelFrame } from '../App';
import { ASTERION_DESTINATIONS, BODY } from '../../space/Bodies';
import { ASTERION, LY } from '../../space/Asterion';
import { fmtDays, WARP_FACTORS } from '../../space/HalcyonFlight';
import { HELM_CAMS } from '../../world/space/HalcyonHelm';
import { fmtClock } from '../../world/space/OrbitZone';
import { ui } from '../store';

const KV = ({ k, v, warn, good }: { k: string; v: any; warn?: boolean; good?: boolean }) =>
  <div class="kv"><span>{k}</span><b style={warn ? { color: 'var(--warn)' } : good ? { color: 'var(--good, #7fe08a)' } : {}}>{v}</b></div>;
const Bar = ({ f, warn }: { f: number; warn?: boolean }) => <div class="bar"><i style={{ width: `${Math.max(0, Math.min(1, f)) * 100}%`, background: warn ? 'var(--warn)' : undefined }} /></div>;
const TABS: [string, string][] = [['flight', 'Helm'], ['warp', 'Warp field'], ['route', 'Route · clocks'], ['view', 'Cameras · comfort']];
const WARPS = [1, 10, 100, 1000, 10000, 86400];

/**
 * The Halcyon's helm computer (bridge): MANUAL CONTROL or FULL AUTOPILOT, the flight programs, the speculative warp
 * field's controls (destination, warp factor, alignment, symmetry trim, ramp, engagement, exit, emergency
 * termination), the route with its clocks, and the cinematic cameras.
 */
export function HelmPanel({ game, close, tab: first }: { game: Game; close: () => void; tab?: string }) {
  const [tab, setTab] = useState(first ?? 'flight');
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

  if (tab === 'flight') {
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
