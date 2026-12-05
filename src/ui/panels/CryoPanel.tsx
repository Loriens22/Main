import { useEffect, useRef, useState } from 'preact/hooks';
import type { Game } from '../../core/Game';
import { bus } from '../../core/events';
import { BODY } from '../../space/Bodies';
import { calendarDate } from '../../space/Ephemeris';
import { distanceRemaining, fmtDistance, fmtDuration } from '../../space/Voyage';
import { fmtClock } from '../../world/space/OrbitZone';
import { mission } from '../../mission/Mission';

const KV = ({ k, v }: { k: string; v: any }) => <div class="kv"><span>{k}</span><b>{v}</b></div>;
const date = (jd: number) => { const c = calendarDate(jd); return `${c.year}-${String(c.month).padStart(2, '0')}-${String(c.day).padStart(2, '0')}`; };
const DAY = 86400;

/** a long coast the crew can sleep through: the Endurance's transfer, or the Halcyon's warp crossing */
interface Trip {
  ship: 'endurance' | 'halcyon';
  /** destination name, total duration (s) and the time into it now */
  name: string; tof: number; t(): number;
  /** propagate to time x of the trip (analytic) */
  skipTo(x: number): void;
  /** still under way (false once in orbit at the destination) */
  active(): boolean;
  left(): string;
  arrivalJd(): number;
}

function enduranceTrip(o: any): Trip | null {
  const v = o.voyage;
  if (!v) return null;
  return {
    ship: 'endurance', name: BODY[v.to].name, tof: v.tof, t: () => o.voyageT, skipTo: (x) => o.skipTo(x), active: () => !!o.voyage,
    left: () => (o.voyage ? fmtDistance(distanceRemaining(o.voyage, o.voyageT)) : 'arrived'), arrivalJd: () => v.jdDepart + v.tof / DAY,
  };
}

function halcyonTrip(o: any): Trip | null {
  const h = o.hal;
  if (!h || !h.route || h.drop || (h.phase !== 'warp' && h.phase !== 'approach')) return null;
  const r = h.route;
  const tApp = () => (h.approach ? h.approach.T : 2 * Math.sqrt(3e9 / 3));
  return {
    ship: 'halcyon', name: BODY[r.target].name, tof: r.T + tApp(),
    t: () => (h.phase === 'warp' ? r.t : h.phase === 'approach' && h.approach ? r.T + h.approach.t : r.T + tApp()),
    // the ship and the mission clock skip together (the orbital zone keeps them in step)
    skipTo: (x) => { o.halSkipTo(x); },
    active: () => h.phase === 'warp' || h.phase === 'approach',
    left: () => (h.phase === 'warp' ? `${h.lyToGo.toFixed(3)} ly` : h.phase === 'approach' ? 'sublight approach' : 'arrived'),
    arrivalJd: () => o.jd + h.eta / DAY,
  };
}

/**
 * Hibernation: the crew sleeps through the long coast. Opened at a capsule, it offers the sleep (the capsule then plays
 * its sequence: lid, climbing in, film, lid); once the lid has closed it is opened again in `sleep` mode, where the
 * voyage is propagated analytically to the wake time while the display counts the time, distance and arrival down.
 * Closing it wakes the crew (the capsules play their sequence backward). On the Halcyon the choices are SLEEP TO
 * ARRIVAL, WAKE AT THE WAYPOINT (half way) or a custom interval; hibernation is never required.
 */
export function CryoPanel({ game, close, mode, until, pod }: { game: Game; close: () => void; mode?: 'sleep'; until?: number | null; pod?: number }) {
  const o: any = game.zones.get('orbit');
  const onHalcyon = game.zone?.id === 'platform';
  const trip = useRef<Trip | null>(onHalcyon ? halcyonTrip(o) : enduranceTrip(o));
  const v = trip.current;
  const [phase, setPhase] = useState<'brief' | 'sleep' | 'awake'>(mode === 'sleep' ? 'sleep' : 'brief');
  const [custom, setCustom] = useState({ n: 12, unit: 'h' as 'h' | 'd' });
  const [, setN] = useState(0);
  const run = useRef<{ t0: number; from: number; to: number; slept: number; arrived: string | null; rest: boolean } | null>(
    mode === 'sleep' ? { t0: performance.now(), from: v ? v.t() : 0, to: until ?? (v ? v.t() : 0), slept: 0, arrived: null, rest: until === null || until === undefined || !v } : null);
  // into the pod: the panel closes and the pod's sequence runs (the sleep display comes back when the lid is shut)
  const enter = (u: number | null) => () => {
    bus.emit('ui:click');
    o.setWarp(1);
    close();
    bus.emit('cryo:sleep', { pod: pod ?? 0, until: u });
  };

  useEffect(() => {
    if (phase !== 'sleep') return;
    let raf = 0;
    const r0 = run.current!;
    if (!r0.rest) mission.note(`Crew in hibernation for ${fmtDuration(r0.to - r0.from)}.`);
    const DUR = r0.rest ? 3500 : 7000;
    const step = () => {
      const r = run.current!, tr = trip.current;
      const f = Math.min(1, (performance.now() - r.t0) / DUR);
      // ease in and out: the readouts start slowly, race, and settle
      const e = f < 0.5 ? 4 * f * f * f : 1 - Math.pow(-2 * f + 2, 3) / 2;
      const target = r.from + (r.to - r.from) * e;
      const was = !!tr && tr.active();
      if (tr && was && !r.rest) tr.skipTo(target);
      if (tr && was && !tr.active()) r.arrived = tr.name;
      setN((n) => n + 1);
      // (the Halcyon's drop-out and orbit insertion happen in the ship's own steps: wait for them at the end)
      const pending = !!tr && !r.rest && tr.active() && tr.t() < r.to - 1 && r.to >= tr.tof - 1;
      // (a slow device gets longer for those last steps: the display waits up to half a minute for the arrival)
      if ((f < 1 || pending) && tr?.active() && performance.now() - r.t0 < DUR + 30000) raf = requestAnimationFrame(step);
      else {
        if (tr && !tr.active()) r.arrived = tr.name;
        r.slept = (tr && tr.active() ? tr.t() : r.to) - r.from;
        setPhase('awake');
        bus.emit('sfx', { id: 'door_slide', gain: 0.4 });
      }
    };
    raf = requestAnimationFrame(step);
    return () => cancelAnimationFrame(raf);
  }, [phase]);

  if (!v && phase === 'brief') {
    return (
      <div class="layer cryo interactive"><div class="pod">
        <h2>{onHalcyon ? 'Hibernation capsule' : 'Hypersleep pod'}</h2>
        <p>{onHalcyon
          ? 'Hibernation is for the warp crossing: once the field is engaged (helm computer, bridge) you can sleep here until arrival, wake at the half-way waypoint, or after an interval of your choosing. You can also stay awake and watch the crossing from the bridge.'
          : 'Hibernation is for the long coasts between worlds: lay in a course on the navigation console (command module, or any ship terminal) and make the departure burn, then sleep here until arrival.'}</p>
        <div class="actions"><button class="btn" onClick={enter(null)}>Rest in the {onHalcyon ? 'capsule' : 'pod'}</button><button class="btn" onClick={close}>Close</button></div>
      </div></div>
    );
  }

  const status = () => {
    const tr = trip.current;
    const h = o.hal;
    const craft = onHalcyon
      ? `WSV-1 Halcyon · ${h ? h.status.toLowerCase() : 'berthed'} · hull nominal`
      : `${o.voyage ? 'coasting · drive cold' : 'in parking orbit'} · ring ${o.endurance.rpm.toFixed(1)} rpm · hull nominal`;
    return (
      <>
        <KV k="Mission elapsed time" v={fmtClock(o.met)} />
        <KV k="Earth reference" v={`${fmtClock(o.earthT)} · ${date(o.jd)}`} />
        <KV k="Destination" v={tr && tr.active() ? tr.name : run.current?.arrived ?? o.body.name} />
        <KV k="Distance remaining" v={tr && tr.active() ? tr.left() : run.current?.arrived ? 'arrived' : 'no voyage under way'} />
        <KV k="Estimated arrival" v={tr && tr.active() ? `${fmtDuration(Math.max(0, tr.tof - tr.t()))} · ${date(tr.arrivalJd())}` : run.current?.arrived ? 'arrived' : '—'} />
        <KV k="Spacecraft status" v={craft} />
        <KV k="Crew status" v={phase === 'sleep' ? (run.current?.rest ? 'Commander resting · capsule sealed' : '4 in hibernation · 3.5 °C · vitals stable') : '4 awake · vitals nominal'} />
      </>
    );
  };

  if (phase === 'brief') {
    const left = v!.tof - v!.t();
    const sleep = (u: number) => enter(Math.min(v!.tof, u));
    const cust = custom.n * (custom.unit === 'h' ? 3600 : DAY);
    return (
      <div class="layer cryo interactive"><div class="pod">
        <h2>Hibernation · {v!.name}</h2>
        {status()}
        <div class="actions">
          <button class="btn" onClick={sleep(v!.tof)}>Sleep to arrival</button>
          {v!.t() < v!.tof / 2 && <button class="btn" onClick={sleep(v!.tof / 2)}>Wake at the {v!.ship === 'halcyon' ? 'waypoint (half way)' : 'halfway point'}</button>}
          {v!.ship === 'endurance' && left > 60 * DAY && <button class="btn" onClick={sleep(v!.t() + 30 * DAY)}>Sleep 30 days</button>}
          <button class="btn" onClick={close}>Stay awake</button>
        </div>
        <div class="actions" style={{ alignItems: 'center' }}>
          <span>Wake after</span>
          <input type="number" min={1} max={999} value={custom.n} style={{ width: '64px' }} onInput={(e) => setCustom({ ...custom, n: Math.max(1, Number((e.target as HTMLInputElement).value) || 1) })} />
          <button class={`btn ${custom.unit === 'h' ? 'on' : ''}`} onClick={() => setCustom({ ...custom, unit: 'h' })}>hours</button>
          <button class={`btn ${custom.unit === 'd' ? 'on' : ''}`} onClick={() => setCustom({ ...custom, unit: 'd' })}>days</button>
          <button class="btn" onClick={sleep(v!.t() + cust)}>Sleep {custom.n} {custom.unit === 'h' ? 'h' : 'd'}</button>
        </div>
        <p>{v!.ship === 'halcyon'
          ? `The capsules cool the body to a few degrees and slow its metabolism ten-fold. The ship's autopilot flies the exit and the orbit insertion; the crew wakes in orbit at ${v!.name} with a full medical check.`
          : `The pods cool the body to a few degrees and slow its metabolism ten-fold: the crew ages a little over a month a year. The ship's computer flies the capture burn; the crew wakes in orbit at ${v!.name}.`}</p>
      </div></div>
    );
  }

  const r = run.current!;
  const tr = trip.current;
  const f = r.to > r.from ? Math.min(1, ((tr && tr.active() ? tr.t() : r.to) - r.from) / (r.to - r.from)) : 1;
  return (
    <div class={'layer cryo interactive' + (phase === 'sleep' ? ' deep' : '')}><div class="pod">
      <h2>{phase === 'sleep' ? (r.rest ? 'Resting' : 'Hibernation') : r.arrived ? `Arrived · ${r.arrived}` : 'Revival complete'}</h2>
      {status()}
      <div class="bar"><i style={{ width: `${(f * 100).toFixed(1)}%` }} /></div>
      {phase === 'awake' && <>
        <p>{r.rest ? 'The capsule has kept you a while.' : `Slept ${fmtDuration(r.slept)}.`}{r.arrived ? (tr?.ship === 'halcyon' ? ' The Halcyon dropped out of warp and is in a parking orbit. Revival checks: heart rate, core temperature and reflexes nominal.' : ' The ship made its capture burn and is in orbit.') : ''} The lid opens when you wake.</p>
        <div class="actions"><button class="btn" onClick={() => { bus.emit('ui:click'); close(); }}>Wake up</button></div>
      </>}
    </div></div>
  );
}
