import { useEffect, useState } from 'preact/hooks';
import type { Game } from '../../core/Game';
import { bus } from '../../core/events';
import { PanelFrame } from '../App';
import { SciLink } from '../Science';
import { ASTERION, asterionHZ } from '../../space/Asterion';

const KV = ({ k, v, warn, good }: { k: string; v: any; warn?: boolean; good?: boolean }) =>
  <div class="kv"><span>{k}</span><b style={warn ? { color: 'var(--warn)' } : good ? { color: 'var(--good, #7fe08a)' } : {}}>{v}</b></div>;
const TABS: [string, string][] = [['halcyon', 'Yard status'], ['traffic', 'Traffic · berth'], ['gangway', 'Gangway · route'], ['ship', 'WSV-1 Halcyon'], ['engine', 'Engine rooms'], ['astro', 'Target system']];

/**
 * Meridian platform consoles: the warp ship's readiness as the yard sees it, traffic and the Ranger berth, and the
 * walking route from the berth to the ship's dorsal hatch.
 */
export function PlatformPanel({ game, close, tab: first }: { game: Game; close: () => void; tab?: string }) {
  const [tab, setTab] = useState(first ?? 'halcyon');
  const [, setN] = useState(0);
  useEffect(() => { const t = setInterval(() => setN((n) => n + 1), 500); return () => clearInterval(t); }, []);
  const o: any = game.zones.get('orbit');
  const pz: any = game.zones.get('platform');
  const ship = pz?.ship ?? o?.warpShip;
  const glow = ship?.glow?.emissiveIntensity ?? 0;
  const c = o?.ranger;
  const link = c ? o.docking.linkOf(c) : null;
  const berthed = !!link && link.port.host === o.platform;
  const eng = pz?.eng;
  const rs = eng ? `${eng.stateName} · ${eng.readings.output.toFixed(0)} %` : 'COLD STANDBY';
  const act = (f: () => void) => () => { bus.emit('ui:click'); f(); setN((n) => n + 1); };
  let body: any = null;
  if (tab === 'halcyon') {
    body = (
      <div class="grid2">
        <div>
          <h4>WSV-1 Halcyon · yard status</h4>
          <KV k="Position" v="Cradle A + B, Meridian platform" />
          <KV k="Field ring A (forward)" v={`STANDBY · coil channels ${(glow * 45).toFixed(0)} % luminance`} good />
          <KV k="Field ring B (aft)" v="STANDBY · charge holding" good />
          <KV k="Reactor" v={rs} good={!!eng && eng.level > 0.3} />
          <KV k="Hull · cradle clamps" v="NOMINAL · A 41 MPa · B 39 MPa" good />
          <KV k="Gangway" v="PRESSURISED · sealed to the dorsal collar" good />
          <KV k="Landing pods 01–04" v="SECURED in the ventral bays" good />
          <KV k="Life support" v="ON · 101.3 kPa, 21 % O₂" good />
        </div>
        <div>
          <h4>About the drive</h4>
          <p>The Halcyon's two field rings are built to shape a warp field: space contracted ahead of the ship and expanded behind it, the ship itself at rest inside a bubble. This is <b>speculative physics</b> — an Alcubierre-style metric needs negative energy density and nobody has shown it can be built. The game treats it as a fictional engineering assumption; orbital flight around it stays real.</p>
          <p class="note">Departure, the warp flight and the pods are flown from the ship's bridge.</p>
          <SciLink id="warp" label="the warp drive" />
        </div>
      </div>
    );
  } else if (tab === 'ship') {
    const d = pz?.dorsal;
    body = (
      <div class="grid2">
        <div>
          <h4>WSV-1 Halcyon · ship computer</h4>
          <KV k="State" v="BERTHED · Meridian cradle" />
          <KV k="Helm" v="COLD · warp inhibited (berthed)" warn />
          <KV k="Dorsal airlock" v={d?.open ? 'OPEN to the gangway' : 'CLOSED'} warn={!!d?.open} />
          <KV k="Field rings A / B" v="STANDBY · symmetry 99.94 %" good />
          <KV k="Reactor · field core" v={rs} good={!!eng && eng.level > 0.3} />
          <KV k="Life support" v="101.3 kPa · O₂ 21.1 kPa · CO₂ 0.28 kPa" good />
          <KV k="Hibernation" v="4 capsules ready" good />
          <KV k="Pods 01–04" v="SECURED · propellant 100 %" good />
        </div>
        <div>
          <h4>Deck plan</h4>
          <p><b>Saucer</b>: bridge (up the stair from the central hall), astrometry centre, warp-field operations, science lab B. <b>Spine</b>, bow to stern: medical bay and life support, crew cabins, mess and galley, hibernation and stores, science lab A and the pod-bay stair, field-ring access and the dorsal airlock, engineering. <b>Deck 2</b>: the pod launch and recovery bay.</p>
          <p class="note">Deck gravity comes from the field coils in deck mode — the same speculative technology as the drive. The dorsal airlock shaft is weightless.</p>
        </div>
      </div>
    );
  } else if (tab === 'engine') {
    const r = eng?.readings;
    const st = eng?.state ?? 'cold';
    body = !eng ? <p>The engine rooms are aboard the Halcyon.</p> : (
      <div class="grid2">
        <div>
          <h4>Main reactor</h4>
          <KV k="State" v={rs} good={eng.level > 0.3} warn={st === 'scram'} />
          <div class="bar"><i style={{ width: `${(eng.level * 100).toFixed(1)}%` }} /></div>
          <KV k="Thermal output" v={`${r.thermalMW.toFixed(0)} MW`} />
          <KV k="Inner shroud" v={`${r.coreK.toFixed(0)} K`} />
          <KV k="Primary coolant" v={`${r.coolantKpa.toFixed(0)} kPa · pumps ${r.pumpRpm.toFixed(0)} rpm`} />
          <KV k="Isolation shutter" v={r.shutter} warn={eng.shutterClosed} />
          <h4>Field core</h4>
          <KV k="Column charge" v={`${r.columnCharge.toFixed(0)} %`} good={eng.level > 0.3} />
          <KV k="Emitter phase · ring drum" v={eng.level > 0.05 ? `${r.emitterPhase.toFixed(2)} % · ${r.ringSync.toFixed(2)} %` : 'IDLE'} />
          <KV k="Emergency shutdown" v={eng.locked ? `LOCKOUT · ${Math.ceil(eng.lockoutLeft)} s` : 'GUARDED · READY'} warn={eng.locked} />
        </div>
        <div>
          <h4>Controls</h4>
          <div class="row" style={{ display: 'flex', flexWrap: 'wrap', gap: '8px' }}>
            <button class="btn" disabled={st !== 'cold' || eng.locked} onClick={act(() => eng.startUp())}>Start-up → standby</button>
            <button class="btn" disabled={st !== 'standby'} onClick={act(() => eng.raise())}>Full output</button>
            <button class="btn" disabled={st !== 'online'} onClick={act(() => eng.lower())}>Reduce to standby</button>
            <button class="btn" disabled={!(st === 'standby' || st === 'online' || st === 'warming' || st === 'raising' || st === 'lowering')} onClick={act(() => eng.shutdown())}>Controlled shutdown</button>
            <button class="btn" onClick={act(() => eng.setShutter(!eng.shutterClosed))}>{eng.shutterClosed ? 'Open the isolation shutter' : 'Close the isolation shutter'}</button>
            <button class="btn warn" disabled={st === 'cold' || st === 'scram'} onClick={act(() => eng.scram())}>EMERGENCY SHUTDOWN</button>
          </div>
          <p class="note">The reactor in the hall aft of engineering feeds the field core on deck 2: the column brightens and its wave of light quickens with output, the emitter's bands pulse in phase. Start-up takes about half a minute from cold; the field rings themselves are run from the bridge and stay inhibited while the ship is berthed.</p>
          <p class="note">The red pedestal in engineering is the same emergency shutdown, guarded: use it once to lift the guard, again to scram.</p>
        </div>
      </div>
    );
  } else if (tab === 'astro') {
    const hz = asterionHZ();
    body = (
      <div>
        <div class="grid2">
          <div>
            <h4>Earth system → {ASTERION.name}</h4>
            <KV k="Distance" v={`${ASTERION.distanceLy.toFixed(2)} light-years · ≈ ${(ASTERION.distanceLy * 63241).toFixed(0)} AU`} />
            <KV k="Stars" v={ASTERION.stars.map((x) => `${x.name} (${x.spectral}, ${x.teff} K)`).join(' · ')} />
            <KV k="Binary" v={`${ASTERION.binary.separationAu} AU apart · ${ASTERION.binary.periodDays} d orbit`} />
            <KV k="Habitable zone" v={`${hz.inner.toFixed(3)}–${hz.outer.toFixed(3)} AU`} />
          </div>
          <div>
            <p class="note">Game fiction: the names, the stars and the planets are invented for this story. The distance is real-world scale (4.24 ly) and is flown as such; the drive that covers it is speculative.</p>
            <SciLink id="distance" label="4.24 light-years" />
          </div>
        </div>
        <div class="grid2">
          {ASTERION.planets.map((pl) => (
            <div class="card">
              <h4>{pl.index} · {pl.name}</h4>
              <p>{pl.look}.</p>
              <KV k="Radius · mass · gravity" v={`${pl.radius.toFixed(2)} R⊕ · ${pl.mass.toFixed(2)} M⊕ · ${pl.gravity.toFixed(1)} m/s²`} />
              <KV k="Atmosphere" v={`${pl.pressure} bar · ${pl.atmosphere}`} />
              <KV k="Temperature" v={`${pl.temp[0]} … ${pl.temp[1]} °C`} />
              <KV k="Orbit" v={`${pl.a.toFixed(3)} AU · ${pl.period.toFixed(1)} d`} />
              <KV k="Fauna" v={pl.faunaNote} good={pl.fauna} />
              <KV k="Landing zones" v={pl.landing.join(' · ')} />
              <KV k="Points of interest" v={pl.poi.join(' · ')} />
              <KV k="Pods available" v="4 of 4" />
            </div>
          ))}
        </div>
      </div>
    );
  } else if (tab === 'traffic') {
    body = (
      <div class="grid2">
        <div>
          <h4>Berth 1 · Ranger</h4>
          <KV k="Ranger 1" v={berthed ? 'HARD DOCK · restraints closed' : link ? 'Docked to the Endurance' : 'In free flight'} good={berthed} />
          <KV k="Landing deck" v="Clear · flood lights on" />
          <KV k="Refuelling boom" v={c ? `${(c.fuel / 1000).toFixed(2)} t aboard` : '—'} />
          <KV k="Endurance" v="1.60 km aft, same orbit · holding" />
        </div>
        <div>
          <h4>Leaving the platform</h4>
          <p>Back in Ranger 1's pilot seat, the flight computer (Y) offers the transfer to the Endurance — undocking, a short back-off and the automatic rendezvous and docking — or a manual departure. "AUTO LAND — ORBITAL PLATFORM" brings Ranger 1 back here from anywhere in Earth orbit.</p>
        </div>
      </div>
    );
  } else {
    body = (
      <div>
        <h4>From berth 1 to the Halcyon</h4>
        <ol class="steps">
          <li>Ranger 1 cabin → rear hatch → berth tunnel (weightless)</li>
          <li>Berth vestibule — windows over the landing deck</li>
          <li>Airlock 1 — the doors are interlocked; the chamber equalises toward the door you walk to</li>
          <li>Station corridor — deck plating, windows on the ship</li>
          <li>Operations — the access arm door</li>
          <li>Access arm and inspection gallery — glazed between the two field rings; pressure bulkhead half way</li>
          <li>Gangway head — the well in the floor</li>
          <li>Gangway shaft — weightless, ten metres down to the Halcyon's dorsal hatch</li>
        </ol>
        <div class="row" style={{ display: 'flex', gap: '8px', marginTop: '10px' }}>
          <button class="btn" onClick={() => { bus.emit('ui:click'); bus.emit('platform:shiphatch'); }}>Dorsal hatch status</button>
        </div>
      </div>
    );
  }
  const onShip = tab === 'ship' || tab === 'astro' || tab === 'engine';
  return <PanelFrame title={onShip ? 'WSV-1 Halcyon' : 'Meridian platform'} sub={onShip ? 'ship computer' : 'NASA orbital platform · operations'} close={close} tabs={TABS} tab={tab} setTab={setTab}>{body}</PanelFrame>;
}
