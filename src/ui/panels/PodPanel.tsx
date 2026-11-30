import { useEffect, useRef, useState } from 'preact/hooks';
import type { Game } from '../../core/Game';
import { bus } from '../../core/events';
import { PanelFrame } from '../App';
import { BODY } from '../../space/Bodies';
import { PLANET } from '../../space/Asterion';
import { pods, POD_SPEC } from '../../space/Pods';
import { terrainSource } from '../../world/terrain/sources';
import { lyZoneFigures } from '../../world/lyravia/LyraviaMap';
import { REGION_WORLDS } from '../../world/region/index';
import { regionZoneFigures } from '../../world/region/Region';
import { hasTerrainSource } from '../../world/terrain/sources';
import { fmtClock } from '../../world/space/OrbitZone';
import { ui } from '../store';

const KV = ({ k, v, warn, good }: { k: string; v: any; warn?: boolean; good?: boolean }) =>
  <div class="kv"><span>{k}</span><b style={warn ? { color: 'var(--warn)' } : good ? { color: 'var(--good, #7fe08a)' } : {}}>{v}</b></div>;
const Bar = ({ f, warn }: { f: number; warn?: boolean }) => <div class="bar"><i style={{ width: `${Math.max(0, Math.min(1, f)) * 100}%`, background: warn ? 'var(--warn)' : undefined }} /></div>;
const TABS: [string, string][] = [['mission', 'Mission'], ['nav', 'Navigation'], ['auto', 'Auto land'], ['manual', 'Manual descent'], ['radar', 'Terrain radar'], ['systems', 'Systems'],
  ['env', 'Environment'], ['fuel', 'Fuel · energy'], ['comms', 'Comms'], ['autopilot', 'Autopilot'], ['dock', 'Docking'], ['repair', 'Repair'], ['creative', 'Creative assist']];

/**
 * Hazard and pad figures for a landing zone, from the ground model itself: the steepest slope in the touchdown
 * footprint (60 m round the pad, over 6 m baselines), the relief of the surroundings out to 400 m, and the surface
 * radiation of the world (quiet stars). 0 % is a flat pad in open country; 100 % is not landable.
 */
function zonePreview(body: string, siteIdx: number, siteId?: string) {
  let slope = 0, relief = 0;
  const rw = REGION_WORLDS[body];
  if (body === 'lyravia' && siteId) {
    // Lyravia's region model has each clearing at its own place
    const f = lyZoneFigures(siteId);
    slope = (f.slope * Math.PI) / 180; relief = f.relief;
  } else if (rw && siteId && rw.map.pads[siteId]) {
    const f = regionZoneFigures(rw.map, siteId);
    slope = (f.slope * Math.PI) / 180; relief = f.relief;
  } else try {
    const src = terrainSource(`surface:${body}`);
    const h0 = src.height(0, 0);
    for (let r = 10; r <= 60; r += 10) for (let a = 0; a < 12; a++) {
      const c = Math.cos((a * Math.PI) / 6), sn = Math.sin((a * Math.PI) / 6);
      const x = r * c, z = r * sn;
      slope = Math.max(slope, Math.atan(Math.abs(src.height(x + 6 * c, z + 6 * sn) - src.height(x, z)) / 6));
    }
    for (let r = 80; r <= 400; r += 40) for (let a = 0; a < 12; a++) {
      const x = r * Math.cos((a * Math.PI) / 6), z = r * Math.sin((a * Math.PI) / 6);
      relief = Math.max(relief, Math.abs(src.height(x, z) - h0));
    }
  } catch { /* no ground model */ }
  const deg = (slope * 180) / Math.PI;
  const air = PLANET[body];
  const c01 = (x: number) => Math.max(0, Math.min(1, x));
  const hazard = c01(0.5 * c01(deg / 15) + 0.3 * c01(relief / 250) + 0.2 * c01((air?.radiation ?? 0) / 1.5) + siteIdx * 0.02);
  return { slope: deg, rough: relief, hazard, pad: 'levelled 90 m pad, 45 m flat radius', note: (siteId && rw?.padNotes?.[siteId]) || '' };
}

/**
 * The landing pod's modern control display (directive section 27): the touchscreen in front of the pilot, opened with
 * the Computer key or button from the pod's seats. Every button calls the ship's real services: the bay's launch
 * sequence (AUTO LAND, with its exact ten-second countdown), the surface return, the recovery aids.
 */
export function PodPanel({ game, close, pod, tab: first }: { game: Game; close: () => void; pod?: number; tab?: string }) {
  const [tab, setTab] = useState(first ?? 'auto');
  const [, setN] = useState(0);
  useEffect(() => { const t = setInterval(() => setN((n) => n + 1), 250); return () => clearInterval(t); }, []);
  const o: any = game.zones.get('orbit');
  const pz: any = game.zones.get('platform');
  const sz: any = game.zones.get('surface');
  const i = pod ?? pods.active ?? 0;
  const r = pods.get(i);
  const zid = game.zone?.id;
  const where: 'bay' | 'orbit' | 'surface' = zid === 'surface' ? 'surface' : zid === 'orbit' ? 'orbit' : 'bay';
  const body = where === 'surface' ? sz.body.id : o.body.id;
  const P = PLANET[body];
  const atAsterion = BODY[body]?.system === 'asterion';
  const seated = where === 'bay' ? pz?.podSeat?.pod === i && pz?.podSeat?.pilot : true;
  const [sel, setSel] = useState<string>(r.site ?? P?.sites[0]?.id ?? 'lz1');
  const act = (f: () => string | null | void) => () => { bus.emit('ui:click'); const e = f(); if (e) ui.toast(e, 'warn', 5); setN((n) => n + 1); };
  const h = o.hal;
  const cd = pz?.bay?.seq?.i === i ? pz.bay.countdown : null;
  let content: any = null;

  if (tab === 'mission') {
    content = (
      <div class="grid2">
        <div>
          <h4>{r.id} · WSV-1 Halcyon</h4>
          <KV k="State" v={r.state.toUpperCase()} good={r.state === 'bay' || r.state === 'landed'} />
          <KV k="World" v={atAsterion ? `${BODY[body].name} (${where === 'surface' ? 'on the surface' : 'in orbit'})` : `${BODY[body]?.name ?? body} — not an Asterion world`} />
          <KV k="Landing zone" v={r.site ? `${P?.sites.find((s) => s.id === r.site)?.name ?? r.site}` : 'not chosen'} />
          <KV k="Occupants" v={r.occupants.length ? r.occupants.join(', ') : 'none'} />
          <KV k="Mission time" v={fmtClock(o.met)} />
        </div>
        <div>
          <h4>The Halcyon</h4>
          <KV k="Status" v={h ? h.status : '—'} />
          <KV k="Standing order" v="HOLD PLANETARY ORBIT WHILE ANY POD IS AWAY" good />
          <KV k="Pods away" v={`${pods.away()} of 4`} />
          <p class="note">The ship stays in her parking orbit until every pod is back aboard: departure, transfers and warp are interlocked.</p>
        </div>
      </div>
    );
  } else if (tab === 'nav') {
    content = (
      <div>
        <h4>Landing zones · {BODY[body]?.name}</h4>
        {P ? P.sites.map((s, k) => {
          const pv = zonePreview(body, k, s.id);
          return (
            <div style={{ borderTop: '1px solid var(--faint)', padding: '6px 0' }}>
              <div class="row" style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
                <button class={`btn ${sel === s.id ? 'on' : ''}`} onClick={act(() => { setSel(s.id); r.site = s.id; })}>{s.id.toUpperCase()} · {s.name}</button>
                <span class="note" style={{ margin: 0 }}>{s.lat.toFixed(1)}°, {s.lon.toFixed(1)}°</span>
              </div>
              <div class="note">{s.note}. Footprint slope {pv.slope.toFixed(1)}° · relief {pv.rough.toFixed(0)} m within 400 m · hazard {(pv.hazard * 100).toFixed(0)} % · {pv.pad}.{pv.note ? ` ${pv.note}` : ''}</div>
            </div>
          );
        }) : <p class="note">No certified zones here: the pods land on the Asterion worlds.</p>}
        {P && <p class="note">Atmosphere {P.pressure} bar ({P.atmosphere}); {P.temp[0]}…{P.temp[1]} °C; surface dose {P.radiation} mSv/day.</p>}
      </div>
    );
  } else if (tab === 'auto') {
    const lock = where === 'bay' && pz?.bay ? pz.bay.interlocks(i, seated) as string[] : [];
    if (where === 'bay' && !atAsterion) lock.unshift('The Halcyon is not in orbit at an Asterion world.');
    if (where === 'bay' && h && h.phase !== 'free') lock.unshift('The Halcyon is not in a parking orbit.');
    content = (
      <div class="grid2">
        <div>
          {where === 'bay' && cd === null && r.state === 'bay' && <>
            <h4>Automatic planetary landing</h4>
            <KV k="Target" v={`${BODY[body]?.name} · ${P?.sites.find((s) => s.id === sel)?.name ?? '—'}`} />
            <div class="seg" style={{ margin: '6px 0' }}>{P?.sites.map((s) => <button class={sel === s.id ? 'on' : ''} onClick={act(() => { setSel(s.id); r.site = s.id; })}>{s.id.toUpperCase()}</button>)}</div>
            {lock.length ? lock.map((x) => <KV k="⚠" v={x} warn />) : <KV k="Interlocks" v="CLEAR · hatch, harness, pressure, controls" good />}
            <button class="btn warn" style={{ marginTop: '8px' }} disabled={lock.length > 0} onClick={act(() => {
              const e = pz.bay.launch(i, sel, seated);
              if (!e) setTimeout(() => close(), 300);
              return e;
            })}>AUTOMATIC PLANETARY LANDING · CONFIRM</button>
            <p class="note">The hatch closes and locks, the checks run, then an exact ten-second countdown; at zero the pod drops out of the bay and flies itself down: within two minutes of confirming, it is on the ground.</p>
          </>}
          {cd !== null && <>
            <h4>Countdown</h4>
            <div style={{ fontSize: '48px', fontFamily: 'var(--mono)', color: '#ffb347' }}>T-{Math.ceil(cd)}</div>
            <button class="btn warn" onClick={act(() => pz.bay.abort())}>ABORT</button>
          </>}
          {where === 'bay' && cd === null && r.state !== 'bay' && <KV k="Sequence" v={r.state.toUpperCase()} />}
          {where === 'orbit' && <>
            <h4>In flight</h4>
            <KV k="Program" v={o.flightProg ? o.flightProg.status() : o.podOps ? o.podOps.stage : '—'} />
            {o.flightProg && <KV k="Altitude" v={`${(o.flightProg.f.alt / 1000).toFixed(1)} km`} />}
            {o.flightProg && <KV k="Orbital velocity" v={`${(Math.hypot(...o.flightProg.f.v) / 1000).toFixed(3)} km/s`} />}
          </>}
          {where === 'surface' && <>
            <h4>Automatic return</h4>
            <KV k="Status" v={sz.program ? sz.program.status() : r.state === 'landed' ? 'ON THE GROUND · ready' : r.state.toUpperCase()} />
            {r.state === 'landed' && !sz.program && <button class="btn warn" onClick={act(() => { const e = sz.launch(); if (!e) setTimeout(() => close(), 300); return e; })}>AUTOMATIC RETURN / DOCK WITH WARP STARSHIP</button>}
            <p class="note">The hatch seals, gear, propellant and the target are checked; the pod climbs to a rendezvous behind the Halcyon, matches her velocity, rises into its station and the bay closes round it: within two minutes.</p>
          </>}
        </div>
        <div>
          <h4>Descent profile</h4>
          <KV k="Separation" v="drop through the bay doors, 25 m clear" />
          <KV k="Deorbit burn" v="base engines, retrograde" />
          <KV k="Entry" v="belly first, heat shield, L/D 0.3" />
          <KV k="Powered descent" v="four base engines · terminal from the 1.2 km gate" />
          <KV k="Touchdown" v="gear down at 400 m · < 2 m/s" />
          <p class="note">Long quiet phases (waiting for the window, the coast) run under time compression; burns and the last metres in near real time.</p>
        </div>
      </div>
    );
  } else if (tab === 'manual') {
    content = (
      <div>
        <h4>Manual descent</h4>
        <p class="note">After separation the pod can be flown by hand with the flight controls (pitch, yaw, roll, translation, throttle, gear): the automatic programs stand back while you do (Y re-engages them). Manual flights take as long as they take: the two-minute limits apply to the automatic modes.</p>
        <KV k="Controls" v="W/S A/D Q/E attitude · I/K J/L U/O translate · Shift/Ctrl throttle · N gear" />
        <KV k="Stability Assist" v={where !== 'bay' && game.services.flight && (game.services.flight as any).craft ? (game.services.flight as any).craft.sas.toUpperCase() : '—'} />
      </div>
    );
  } else if (tab === 'radar') {
    content = <Radar body={body} site={sel} />;
  } else if (tab === 'systems') {
    content = (
      <div class="grid2">
        <div>
          <KV k="Hatch" v={r.hatch.toUpperCase()} warn={r.hatch === 'open' && where !== 'surface'} />
          <KV k="Harness" v={r.harness ? 'FASTENED' : 'OPEN'} warn={!r.harness} />
          <KV k="Landing gear" v={r.gear.toUpperCase()} />
          <KV k="Condition" v={`${(r.condition * 100).toFixed(0)} %`} warn={r.condition < 0.6} />
          <KV k="Docked" v={r.docked ? `station 0${r.slot + 1}` : 'no'} />
        </div>
        <div>
          <KV k="Descent engines" v="4 · base bays · nominal" good />
          <KV k="Manoeuvring" v="2 · rear · nominal" good />
          <KV k="Reaction control" v="4 clusters · nominal" good />
          <KV k="Heat shield" v="base tiles · nominal" good />
          <KV k="Emergency beacon" v="armed" good />
        </div>
      </div>
    );
  } else if (tab === 'env') {
    content = (
      <div class="grid2">
        <div>
          <h4>Cabin</h4>
          <KV k="Pressure" v={r.hatch === 'open' && where === 'surface' ? `${P?.pressure ?? 0} bar (outside air)` : '101 kPa'} />
          <KV k="O₂ · CO₂" v="21.0 % · 0.04 %" />
          <KV k="Temperature" v="21 °C" />
          <KV k="Scrubber · filters" v="nominal" good />
        </div>
        <div>
          <h4>Outside · {BODY[body]?.name}</h4>
          {P ? <>
            <KV k="Air" v={`${P.pressure} bar · ${P.atmosphere}`} />
            <KV k="Temperature" v={`${P.temp[0]} … ${P.temp[1]} °C`} />
            <KV k="Radiation" v={`${P.radiation} mSv/day`} warn={P.radiation > 0.3} />
            <KV k="Breathable" v={BODY[body]?.atmosphere?.breathable ? 'yes (suit advised)' : 'no: suit sealed'} />
          </> : <KV k="Air" v="vacuum" />}
        </div>
      </div>
    );
  } else if (tab === 'fuel') {
    const ve = POD_SPEC.lift.isp * 9.80665, m0 = POD_SPEC.dryMass + r.fuel;
    content = (
      <div>
        <KV k="Propellant" v={`${r.fuel.toFixed(0)} kg of ${POD_SPEC.fuelMax} kg`} warn={r.fuel < POD_SPEC.fuelMax * 0.5} />
        <Bar f={r.fuel / POD_SPEC.fuelMax} warn={r.fuel < POD_SPEC.fuelMax * 0.5} />
        <KV k="Δv remaining" v={`${((ve * Math.log(m0 / POD_SPEC.dryMass)) / 1000).toFixed(1)} km/s (Isp ${POD_SPEC.lift.isp} s, fictional drive)`} />
        <KV k="Battery" v={`${(r.energy * 100).toFixed(0)} %`} />
        <Bar f={r.energy} />
        <p class="note">A landing and the climb back take about half the tanks at the heavier worlds; the bay refuels a docked pod (REPAIR · or Creative Mode's automatic refuel).</p>
      </div>
    );
  } else if (tab === 'comms') {
    content = (
      <div>
        <KV k="Link" v="HALCYON · S-band · locked" good />
        <KV k="Halcyon orbit" v={h ? `${(o.body.parkingAlt / 1000).toFixed(0)} km circular round ${o.body.name}` : '—'} />
        <KV k="Orbital period" v={o.n > 0 ? `${(2 * Math.PI / o.n / 60).toFixed(1)} min` : '—'} />
        <KV k="Beacon locator" v="Halcyon transponder · pod beacons" good />
        <button class="btn" onClick={act(() => { ui.toast('Halcyon: "We have you, pod. Holding orbit until you are home."', 'info', 5); })}>Call the Halcyon</button>
      </div>
    );
  } else if (tab === 'autopilot') {
    const fl: any = game.services.flight;
    content = (
      <div>
        <KV k="Automatic program" v={fl?.autopilot ? `${fl.autopilot.name} · ${fl.autopilot.status?.() ?? ''}` : 'none'} />
        <KV k="Stabilisation" v={fl?.craft ? fl.craft.sas.toUpperCase() : 'cradle'} />
        {fl?.craft && <button class="btn" onClick={act(() => { fl.craft.sas = fl.craft.sas === 'off' ? 'hold' : 'off'; })}>Stability assist {fl.craft.sas === 'off' ? 'on' : 'off'}</button>}
      </div>
    );
  } else if (tab === 'dock') {
    content = (
      <div>
        <KV k="Assigned station" v={`0${r.slot + 1}`} />
        <KV k="Recovery" v={r.state === 'capture' ? 'CAPTURE APPROACH' : r.docked ? 'DOCKED · claws closed' : 'ready: doors open on approach'} good={r.docked} />
        <KV k="Docking collar" v="dome · 4 brackets · latch claws" />
        <p class="note">Recovery: the pod comes up through its station's open doors to the docking column; the claws take the dome brackets, the doors close, the well repressurises, the bridge extends and the hatch unlocks.</p>
      </div>
    );
  } else if (tab === 'repair') {
    content = (
      <div>
        <KV k="Condition" v={`${(r.condition * 100).toFixed(0)} %`} warn={r.condition < 0.6} />
        <div class="row" style={{ display: 'flex', gap: '8px', flexWrap: 'wrap', marginTop: '6px' }}>
          <button class="btn" onClick={act(() => { if (!r.docked && !game.settings.creative.autoRepair) return 'Repairs are done in the bay (or with Creative Mode\'s automatic repair).'; r.condition = 1; r.fuel = POD_SPEC.fuelMax; r.energy = 1; return null; })}>REPAIR NOW · refuel</button>
          <button class="btn" onClick={act(() => (where === 'orbit' ? o.podRecoverAssist() : where === 'surface' ? sz.launch() : 'The pod is in its station.'))}>RECOVER POD</button>
          <button class="btn" onClick={act(() => { if (!h) return null; h.setProgram('hold'); ui.toast('Halcyon: orbit held (station-keeping)', 'info', 4); return null; })}>RESTORE SAFE ORBIT</button>
          <button class="btn" onClick={act(() => (where === 'surface' ? (r.fuel < POD_SPEC.fuelMax * 0.3 && !game.settings.creative.unlimitedResources ? (r.fuel = POD_SPEC.fuelMax * 0.6, sz.launch()) : sz.launch()) : 'Already in space: use RECOVER POD.'))}>RETURN TO STARSHIP</button>
        </div>
        <p class="note">Fail-safe aids: nobody is stranded. RECOVER POD flies the pod home from wherever it is; RETURN TO STARSHIP launches from the surface (with an emergency propellant reserve if the tanks are low).</p>
      </div>
    );
  } else if (tab === 'creative') {
    const cr = game.settings.creative;
    const tog = (k: 'autoRefuel' | 'autoRepair' | 'unlimitedResources') => act(() => { (cr as any)[k] = !(cr as any)[k]; game.settings.changed('creative'); });
    content = (
      <div>
        <button class={`btn ${cr.autoRefuel ? 'on' : ''}`} onClick={tog('autoRefuel')}>Automatic refuel</button>{' '}
        <button class={`btn ${cr.autoRepair ? 'on' : ''}`} onClick={tog('autoRepair')}>Automatic repair</button>{' '}
        <button class={`btn ${cr.unlimitedResources ? 'on' : ''}`} onClick={tog('unlimitedResources')}>Unlimited propellant</button>
        <p class="note">Creative assists are labelled as such: they are conveniences, not engineering.</p>
      </div>
    );
  }
  return <PanelFrame title={`${r.id}`} sub="pod control display" close={close} tabs={TABS} tab={tab} setTab={setTab}>{content}</PanelFrame>;
}

/** a shaded relief of the ground round the landing zone, from the ground model (north up, 400 m across) */
function Radar({ body, site }: { body: string; site?: string }) {
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const c = ref.current;
    if (!c) return;
    const x = c.getContext('2d')!;
    const N = 96, S = 400;
    let src: any = null;
    const id = site && hasTerrainSource(`surface:${body}@${site}`) ? `surface:${body}@${site}` : `surface:${body}`;
    try { src = terrainSource(id); } catch { src = null; }
    const img = x.createImageData(N, N);
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
      const px = (i / N - 0.5) * S, pz = (j / N - 0.5) * S;
      const h = src ? src.height(px, pz) : 0, hx = src ? src.height(px + 2, pz) : 0, hz = src ? src.height(px, pz + 2) : 0;
      const shade = Math.max(0, Math.min(1, 0.55 + ((h - hx) - (h - hz)) * 0.25));
      const k = (j * N + i) * 4;
      img.data[k] = 20 + 60 * shade; img.data[k + 1] = 60 + 160 * shade; img.data[k + 2] = 70 + 120 * shade; img.data[k + 3] = 255;
    }
    x.putImageData(img, 0, 0);
    x.strokeStyle = '#ffb347'; x.lineWidth = 1;
    x.beginPath(); x.arc(N / 2, N / 2, (45 / S) * N, 0, Math.PI * 2); x.stroke();
  }, [body, site]);
  return (
    <div class="grid2">
      <canvas ref={ref} width={96} height={96} style={{ width: '100%', maxWidth: '300px', imageRendering: 'pixelated', border: '1px solid var(--line)' }} />
      <div><p class="note">Terrain radar: 400 m round the landing zone, north up; the ring is the levelled pad (45 m). The ground model is the one the pod lands on.</p></div>
    </div>
  );
}
