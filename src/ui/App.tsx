import { DockHud } from './DockHud';
import { Science } from './Science';
import type { SaveMeta } from '../core/SaveStore';
import { SLOTS } from '../core/SaveSchema';
import { render } from 'preact';
import { useEffect, useRef, useState } from 'preact/hooks';
import type { Game } from '../core/Game';
import { bus } from '../core/events';
import { DEFAULT_BINDINGS, PRESETS, PresetName } from '../core/Settings';
import { panels, ui, useUI } from './store';
import './styles.css';

const fmtDist = (m: number) => (m >= 1000 ? `${(m / 1000).toFixed(1)} KM` : `${Math.round(m / 10) * 10} M`);

function Loading() {
  const l = useUI((s) => s.loading);
  const [gone, setGone] = useState(false);
  useEffect(() => {
    if (!l.active) { const t = setTimeout(() => setGone(true), 1300); return () => clearTimeout(t); }
    setGone(false);
  }, [l.active]);
  if (gone) return null;
  return (
    <div class={`layer loading ${l.active ? '' : 'hidden'}`}>
      <div class="box">
        <div class="label caps">{l.label}</div>
        <div class="bar"><i style={{ width: `${Math.round(l.f * 100)}%` }} /></div>
      </div>
    </div>
  );
}

function MainMenu({ game }: { game: Game }) {
  const ready = useUI((s) => s.menuReady);
  const [view, setView] = useState<'root' | 'play' | 'settings' | 'load'>('root');
  const [latest, setLatest] = useState<SaveMeta | null>(null);
  useEffect(() => { void game.services.save?.list().then((l: SaveMeta[]) => setLatest(l[0] ?? null)); }, [view]);
  if (view === 'settings') return <div class="layer shade interactive"><Sheet game={game} title="Settings" only="settings" onClose={() => setView('root')} /></div>;
  if (view === 'load') {
    return (
      <div class="layer shade interactive">
        <div class="sheet interactive">
          <aside><h2>Load game</h2><button class="mbtn" onClick={() => { bus.emit('ui:click'); setView('root'); }}>Back</button></aside>
          <main><Saves game={game} mode="load" /></main>
        </div>
      </div>
    );
  }
  return (
    <div class={`layer menu ${ready ? 'show' : ''}`}>
      <h1>INTERSTELLAR<small>BEYOND ENDURANCE</small></h1>
      <nav>
        {latest && <button class="mbtn" onClick={() => { bus.emit('ui:click'); game.services.save.loadGame(latest.slot); }}>Continue<small class="sub-note">{latest.where}</small></button>}
        <button class="mbtn" onClick={() => { bus.emit('ui:click'); setView(view === 'play' ? 'root' : 'play'); }}>{latest ? 'New game' : 'Play'}</button>
        {view === 'play' && <button class="mbtn sub" onClick={() => { bus.emit('ui:click'); bus.emit('ui:start', 'creative'); }}>Creative Mode</button>}
        {latest && <button class="mbtn" onClick={() => { bus.emit('ui:click'); setView('load'); }}>Load game</button>}
        <button class="mbtn" onClick={() => { bus.emit('ui:click'); setView('settings'); }}>Settings</button>
      </nav>
      <div class="foot">UNOFFICIAL FAN PROJECT — NOT AFFILIATED WITH THE FILM'S RIGHTS HOLDERS<span class="build">build {__BUILD__}</span></div>
    </div>
  );
}

function Seg<T extends string | number>({ value, options, onChange }: { value: T; options: [T, string][]; onChange: (v: T) => void }) {
  return <div class="seg">{options.map(([v, label]) => <button class={v === value ? 'on' : ''} onClick={() => { bus.emit('ui:click'); onChange(v); }}>{label}</button>)}</div>;
}
function Toggle({ on, onChange }: { on: boolean; onChange: (v: boolean) => void }) {
  return <button class={`toggle ${on ? 'on' : ''}`} onClick={() => { bus.emit('ui:click'); onChange(!on); }}><i /></button>;
}
function Slider({ value, min, max, step, onChange, fmt }: { value: number; min: number; max: number; step: number; onChange: (v: number) => void; fmt?: (v: number) => string }) {
  return <><input type="range" min={min} max={max} step={step} value={value} onInput={(e) => onChange(parseFloat((e.target as HTMLInputElement).value))} /><span class="val">{fmt ? fmt(value) : value.toFixed(2)}</span></>;
}
function Row({ label, hint, children }: { label: string; hint?: string; children: any }) {
  return <div class="row"><label>{label}{hint && <small>{hint}</small>}</label>{children}</div>;
}

const LVL3: [number, string][] = [[0, 'Low'], [1, 'Medium'], [2, 'High']];
const LVL3OFF: [number, string][] = [[0, 'Off'], [1, 'On'], [2, 'High']];

function SettingsBody({ game, tab }: { game: Game; tab: string }) {
  const [, force] = useState(0);
  const s = game.settings;
  const re = () => force((n) => n + 1);
  const g = s.g, a = s.a, c = s.c, cr = s.creative;
  const setG = (k: any, v: any) => { s.setGraphics(k, v); re(); };
  const [capturing, setCapturing] = useState<string | null>(null);
  if (tab === 'graphics') return (
    <>
      <h3>Preset</h3>
      <Row label="Quality preset" hint="Sets every option below. Lower presets reduce lighting, post-processing, vegetation and view distance.">
        <Seg value={g.preset as string} options={(Object.keys(PRESETS) as PresetName[]).map((p) => [p, p] as [string, string])} onChange={(p) => { s.applyPreset(p as PresetName); re(); }} />
      </Row>
      <h3>Image</h3>
      <Row label="Resolution scale"><Slider value={g.resolutionScale} min={0.4} max={1} step={0.05} onChange={(v) => setG('resolutionScale', v)} fmt={(v) => `${Math.round(v * 100)}%`} /></Row>
      <Row label="Anti-aliasing"><Seg value={g.antialiasing} options={[[0, 'Off'], [1, 'SMAA'], [2, 'SMAA High']]} onChange={(v) => setG('antialiasing', v)} /></Row>
      <Row label="Texture quality"><Seg value={g.textureQuality} options={LVL3} onChange={(v) => setG('textureQuality', v)} /></Row>
      <Row label="Frame-rate cap"><Seg value={g.fpsCap} options={[[0, 'Display'], [30, '30'], [60, '60'], [120, '120']]} onChange={(v) => setG('fpsCap', v)} /></Row>
      <Row label="Adaptive quality" hint="When frames run slow, lowers the drawing resolution and pulls in the plants' detail, then raises them again once there is headroom. The preset's other choices stay as set."><Toggle on={g.adaptive} onChange={(v) => setG('adaptive', v)} /></Row>
      <h3>Lighting</h3>
      <Row label="Shadow quality"><Seg value={g.shadowQuality} options={[[0, 'Off'], [1, 'Low'], [2, 'Medium'], [3, 'High']]} onChange={(v) => setG('shadowQuality', v)} /></Row>
      <Row label="Reflections" hint="Environment lighting resolution and refresh rate"><Seg value={g.reflections} options={LVL3} onChange={(v) => setG('reflections', v)} /></Row>
      <Row label="Ambient occlusion"><Seg value={g.ambientOcclusion} options={LVL3OFF} onChange={(v) => setG('ambientOcclusion', v)} /></Row>
      <Row label="Bloom"><Toggle on={g.bloom} onChange={(v) => setG('bloom', v)} /></Row>
      <h3>World</h3>
      <Row label="Atmospheric quality" hint="Sky scattering samples"><Seg value={g.atmosphere} options={LVL3} onChange={(v) => setG('atmosphere', v)} /></Row>
      <Row label="Volumetric effects" hint="Dust, haze and spray density"><Seg value={g.volumetrics} options={LVL3OFF} onChange={(v) => setG('volumetrics', v)} /></Row>
      <Row label="Water quality"><Seg value={g.water} options={LVL3} onChange={(v) => setG('water', v)} /></Row>
      <Row label="View distance"><Slider value={g.viewDistance} min={0.5} max={1.5} step={0.05} onChange={(v) => setG('viewDistance', v)} fmt={(v) => `${Math.round(v * 100)}%`} /></Row>
      <Row label="Vegetation density"><Slider value={g.vegetation} min={0.3} max={1.5} step={0.05} onChange={(v) => setG('vegetation', v)} fmt={(v) => `${Math.round(v * 100)}%`} /></Row>
      <h3>Camera</h3>
      <Row label="Motion blur"><Toggle on={g.motionBlur} onChange={(v) => setG('motionBlur', v)} /></Row>
      <Row label="Film grain"><Toggle on={g.filmGrain} onChange={(v) => setG('filmGrain', v)} /></Row>
      <Row label="Lens effects" hint="Vignette and highlight halation"><Toggle on={g.lensEffects} onChange={(v) => setG('lensEffects', v)} /></Row>
    </>
  );
  if (tab === 'audio') {
    const set = (k: keyof typeof a, v: any) => { (a as any)[k] = v; s.changed('audio'); re(); };
    const pct = (v: number) => `${Math.round(v * 100)}%`;
    return (
      <>
        <h3>Volume</h3>
        <Row label="Master volume"><Slider value={a.master} min={0} max={1} step={0.01} onChange={(v) => set('master', v)} fmt={pct} /></Row>
        <Row label="Music"><Slider value={a.music} min={0} max={1} step={0.01} onChange={(v) => set('music', v)} fmt={pct} /></Row>
        <Row label="Ambience" hint="Wind, rooms, ventilation, water, the worlds' own background sounds"><Slider value={a.ambience} min={0} max={1} step={0.01} onChange={(v) => set('ambience', v)} fmt={pct} /></Row>
        <Row label="Engines and machinery" hint="Rockets, thrusters, the warp drive, the reactor, pumps, vehicles"><Slider value={a.engines} min={0} max={1} step={0.01} onChange={(v) => set('engines', v)} fmt={pct} /></Row>
        <Row label="Creature sounds" hint="The animals' calls and movements"><Slider value={a.creatures} min={0} max={1} step={0.01} onChange={(v) => set('creatures', v)} fmt={pct} /></Row>
        <Row label="Sound effects" hint="Doors, footsteps, tools, impacts, everything else in the world"><Slider value={a.sfx} min={0} max={1} step={0.01} onChange={(v) => set('sfx', v)} fmt={pct} /></Row>
        <Row label="Warnings and alarms" hint="Alarms, caution tones, environmental warnings"><Slider value={a.warnings} min={0} max={1} step={0.01} onChange={(v) => set('warnings', v)} fmt={pct} /></Row>
        <Row label="Dialogue and voice alerts"><Slider value={a.dialogue} min={0} max={1} step={0.01} onChange={(v) => set('dialogue', v)} fmt={pct} /></Row>
        <Row label="Interface and accessibility cues" hint="Clicks, confirmations, scanner and countdown tones"><Slider value={a.ui} min={0} max={1} step={0.01} onChange={(v) => set('ui', v)} fmt={pct} /></Row>
        <h3>Speech</h3>
        <Row label="Voice alerts" hint="The ship's computer voice: the pods' spoken ten-second countdown, warp and navigation alerts (the browser's speech synthesis)"><Toggle on={a.voiceAlerts} onChange={(v) => set('voiceAlerts', v)} /></Row>
        <Row label="Spoken dialogue" hint="Uses the browser's built-in speech synthesis when available. Subtitles are always shown."><Toggle on={a.voice} onChange={(v) => set('voice', v)} /></Row>
      </>
    );
  }
  if (tab === 'controls') {
    const set = (k: keyof typeof c, v: any) => { (c as any)[k] = v; s.changed('controls'); re(); };
    const names: [string, string][] = [
      ['forward', 'Move forward / accelerate / pitch down'], ['back', 'Move back / brake / pitch up'], ['left', 'Move left / steer / yaw'], ['right', 'Move right / steer / yaw'],
      ['jump', 'Jump / float up / handbrake'], ['sprint', 'Run'], ['crouch', 'Crouch / float down'], ['interact', 'Interact'], ['exit', 'Leave seat or vehicle'],
      ['camera', 'Change camera'], ['computer', 'Mission computer'], ['creative', 'Creative Mode options'], ['crew', 'Crew commands'], ['headlights', 'Lights'],
      ['throttleUp', 'Throttle up'], ['throttleDown', 'Throttle down'], ['throttleCut', 'Cut throttle'], ['rollLeft', 'Roll left'], ['rollRight', 'Roll right'],
      ['transFwd', 'Translate forward'], ['transBack', 'Translate back'], ['transLeft', 'Translate left'], ['transRight', 'Translate right'], ['transUp', 'Translate up'], ['transDown', 'Translate down'],
      ['sas', 'Attitude stabilisation'], ['gear', 'Landing gear'], ['autopilot', 'Autopilot panel'], ['vtol', 'Vertical thrust'],
      ['scan', 'Scan an animal'], ['codex', 'Field codex'], ['field1', 'Field action 1 (observe)'], ['field2', 'Field action 2 (photograph)'],
      ['field3', 'Field action 3 (offer food, record, tap the ground)'], ['wipe', 'Wipe the visor'],
    ];
    return (
      <>
        <h3>Look</h3>
        <Row label="Mouse sensitivity"><Slider value={c.mouseSensitivity} min={0.2} max={3} step={0.05} onChange={(v) => set('mouseSensitivity', v)} /></Row>
        <Row label="Gamepad sensitivity"><Slider value={c.gamepadSensitivity} min={0.2} max={3} step={0.05} onChange={(v) => set('gamepadSensitivity', v)} /></Row>
        <Row label="Invert look Y"><Toggle on={c.invertY} onChange={(v) => set('invertY', v)} /></Row>
        <Row label="Invert flight pitch"><Toggle on={c.invertFlightPitch} onChange={(v) => set('invertFlightPitch', v)} /></Row>
        <Row label="Touch control size"><Slider value={c.touchScale} min={0.7} max={1.6} step={0.05} onChange={(v) => set('touchScale', v)} fmt={(v) => `${Math.round(v * 100)}%`} /></Row>
        <h3>Key bindings</h3>
        {names.map(([id, label]) => (
          <Row label={label}>
            <button class="btn" onClick={() => { setCapturing(id); game.input.captureKey((code) => { c.bindings[id] = [code]; s.changed('controls'); setCapturing(null); }); }}>
              {capturing === id ? 'Press a key…' : (c.bindings[id] || []).map((k) => k.replace(/^Key|^Digit/, '')).join(' / ') || '—'}
            </button>
          </Row>
        ))}
        <div class="btnrow"><button class="btn" onClick={() => { c.bindings = structuredClone(DEFAULT_BINDINGS); s.changed('controls'); re(); }}>Reset bindings</button></div>
      </>
    );
  }
  if (tab === 'creative') {
    const set = (k: Exclude<keyof typeof cr, 'science'>, v: boolean) => { cr[k] = v; s.changed('creative'); re(); };
    return (
      <>
        <h3>Creative Mode assistance</h3>
        <Row label="Unlimited resource assist" hint="Fuel, power and consumables never run out."><Toggle on={cr.unlimitedResources} onChange={(v) => set('unlimitedResources', v)} /></Row>
        <Row label="Automatic refuelling" hint="Allows the 10-second refuel command from spacecraft management."><Toggle on={cr.autoRefuel} onChange={(v) => set('autoRefuel', v)} /></Row>
        <Row label="Automatic repair" hint="Damaged systems are diagnosed and repaired without the crew."><Toggle on={cr.autoRepair} onChange={(v) => set('autoRepair', v)} /></Row>
        <Row label="Autopilot assistance" hint="Stability help in manual flight; autopilots available for launch, docking, landing and return."><Toggle on={cr.autopilotAssist} onChange={(v) => set('autopilotAssist', v)} /></Row>
        <Row label="Damage protection" hint="Hazards (waves, impacts, vacuum) cannot disable you or the vehicles."><Toggle on={cr.damageProtection} onChange={(v) => set('damageProtection', v)} /></Row>
        <Row label="Fast travel" hint="Enables return-to-base and destination shortcuts."><Toggle on={cr.fastTravel} onChange={(v) => set('fastTravel', v)} /></Row>
        <Row label="Free camera" hint="Detach the camera and fly it freely (movement keys, run to speed up)."><Toggle on={cr.freeCamera} onChange={(v) => set('freeCamera', v)} /></Row>
        <h3>Comfort · warp flight</h3>
        <Row label="Reduced flashing" hint="No transient flashes or streak bands at warp engagement and exit; gentler brightness swings."><Toggle on={s.comfort.reducedFlashing} onChange={(v) => { s.comfort.reducedFlashing = v; s.changed('comfort'); re(); }} /></Row>
        <Row label="Motion-sickness reduction" hint="No camera shake; slower, steadier external camera views; a steadier warp view."><Toggle on={s.comfort.motionComfort} onChange={(v) => { s.comfort.motionComfort = v; s.changed('comfort'); re(); }} /></Row>
        <Row label="Scientific external silence" hint="External camera views of space are silent: there is no air out there to carry sound."><Toggle on={s.comfort.scientificSilence} onChange={(v) => { s.comfort.scientificSilence = v; s.changed('comfort'); re(); }} /></Row>
        <h3>Science presentation</h3>
        <Row label="Speculative biospheres" hint="On: the speculative-evolution life of Mars and Jupiter (original hypothetical species, labelled in the field codex). Off: scientific mode, as known today (no life found there); takes effect on the next landing."><Toggle on={cr.science !== 'conservative'} onChange={(v) => { cr.science = v ? 'speculative' : 'conservative'; s.changed('creative'); re(); }} /></Row>
        <h3>Recovery</h3>
        <div class="btnrow">
          <button class="btn" onClick={() => bus.emit('creative:recover')}>Recover spacecraft</button>
          <button class="btn" onClick={() => bus.emit('creative:returnBase')}>Return to base</button>
          <button class="btn warn" onClick={() => bus.emit('creative:reset')}>Mission reset</button>
        </div>
      </>
    );
  }
  return null;
}

function Sheet({ game, title, only, onClose }: { game: Game; title: string; only?: 'settings'; onClose: () => void }) {
  const [tab, setTab] = useState(() => (only ? 'graphics' : ui.get().sheetTab ?? 'root'));
  useEffect(() => { if (ui.get().sheetTab) ui.set({ sheetTab: null }); }, []);
  const skip = useUI((s) => s.skip);
  const settingsTabs: [string, string][] = [['graphics', 'Graphics'], ['audio', 'Audio'], ['controls', 'Controls']];
  const item = (id: string, label: string, fn?: () => void) => <button class={`mbtn ${tab === id || tab.startsWith(id + ':') ? 'on' : ''}`} onClick={() => { bus.emit('ui:click'); fn ? fn() : setTab(id); }}>{label}</button>;
  return (
    <div class="sheet interactive">
      <aside>
        <h2>{title}</h2>
        <div class="build">build {__BUILD__}</div>
        {!only && item('resume', 'Resume game', onClose)}
        {!only && skip && item('skip', skip, () => { onClose(); bus.emit('earth:skip'); })}
        {!only && item('graphics', 'Settings')}
        {only && settingsTabs.map(([id, l]) => item(id, l))}
        {!only && item('computer', 'Mission computer', () => { onClose(); bus.emit('ui:computer', 'computer'); })}
        {!only && item('craft', 'Spacecraft management', () => { onClose(); bus.emit('ui:computer', 'craft'); })}
        {!only && item('creative', 'Creative Mode options')}
        {!only && item('science', 'Science database')}
        {!only && item('save', 'Save game')}
        {!only && item('load', 'Load game')}
        {!only && item('exit', 'Return to main menu', () => bus.emit('ui:mainmenu'))}
        {only && item('back', 'Back', onClose)}
      </aside>
      <main>
        {!only && ['graphics', 'audio', 'controls'].includes(tab) && <div class="btnrow" style={{ marginTop: 0, marginBottom: 18 }}>{settingsTabs.map(([id, l]) => <button class="btn" style={tab === id ? { background: 'var(--ink)', color: '#0b0c0d' } : {}} onClick={() => setTab(id)}>{l}</button>)}</div>}
        {tab === 'root' ? <Help /> : tab === 'save' || tab === 'load' ? <Saves game={game} mode={tab} /> : tab === 'science' || tab.startsWith('science:') ? <Science first={tab.split(':')[1]} /> : <SettingsBody game={game} tab={tab} />}
      </main>
    </div>
  );
}

/** the save slots: save into one (pause menu) or load one (pause menu, main menu) */
function Saves({ game, mode }: { game: Game; mode: 'save' | 'load' }) {
  const svc = game.services.save;
  const [list, setList] = useState<SaveMeta[] | null>(null);
  const [msg, setMsg] = useState('');
  const [confirm, setConfirm] = useState<string | null>(null);
  const refresh = () => { void svc.list().then(setList); };
  useEffect(refresh, []);
  const blocker = mode === 'save' ? svc.blocker() : null;
  const byId = new Map((list ?? []).map((m) => [m.slot, m]));
  const fmtMet = (t: number) => { const d = Math.floor(t / 86400), h = Math.floor((t % 86400) / 3600), m = Math.floor((t % 3600) / 60); return `MET ${d}d ${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}`; };
  const save = async (slot: string) => {
    setConfirm(null); setMsg('Saving…');
    const r = await svc.saveGame(slot);
    setMsg(r ?? 'Saved.');
    if (!r) bus.emit('sfx', { id: 'ui_confirm', ui: true });
    refresh();
  };
  const slots = SLOTS.filter((s) => mode === 'load' ? byId.has(s.id) : true);
  return (
    <div class="saves">
      <h3>{mode === 'save' ? 'Save game' : 'Load game'}</h3>
      {mode === 'save' && <p class="note">{blocker ?? 'Saves keep where you stand, the ships\' orbits, the four pods, the crew, the mission log, the field codex with its photographs and the survey log. The game also autosaves every two minutes and after each milestone while it is at rest.'}</p>}
      {mode === 'load' && list && !list.length && <p class="note">No saved games yet.</p>}
      {list === null && <p class="note">Reading saves…</p>}
      {slots.map(({ id, label }) => {
        const m = byId.get(id);
        return (
          <div class="saveslot">
            {m?.thumb ? <img src={m.thumb} alt="" /> : <div class="nothumb" />}
            <div class="info">
              <b>{label}{m ? ` · ${m.where}` : ' · empty'}</b>
              {m && <small>{new Date(m.time).toLocaleString()} · {fmtMet(m.met)} · {m.kind === 'auto' ? 'autosave' : 'saved'}</small>}
            </div>
            <div class="acts">
              {mode === 'save' && id !== 'auto' && (confirm === id
                ? <><button class="btn warn" onClick={() => void save(id)}>Overwrite</button><button class="btn" onClick={() => setConfirm(null)}>Cancel</button></>
                : <button class="btn" disabled={!!blocker} onClick={() => { bus.emit('ui:click'); if (m) setConfirm(id); else void save(id); }}>Save here</button>)}
              {mode === 'load' && m && <button class="btn" onClick={() => { bus.emit('ui:click'); svc.loadGame(id); }}>Load</button>}
              {mode === 'load' && m && id !== 'auto' && <button class="btn" onClick={() => { bus.emit('ui:click'); void svc.remove(id).then(refresh); }}>Delete</button>}
            </div>
          </div>
        );
      })}
      {msg && <p class="note">{msg}</p>}
    </div>
  );
}

function Help() {
  return (
    <>
      <h3>On foot</h3>
      <div class="kv"><span>Move / look</span><b>W A S D · mouse</b></div>
      <div class="kv"><span>Run · jump · crouch</span><b>Shift · Space · C</b></div>
      <div class="kv"><span>Interact · leave seat</span><b>E · F</b></div>
      <div class="kv"><span>Crew commands · mission computer</span><b>G · M</b></div>
      <h3>Road vehicles and farm machines</h3>
      <div class="kv"><span>Accelerate / brake · steer</span><b>W / S · A / D</b></div>
      <div class="kv"><span>Handbrake · lights · camera</span><b>Space · H · V</b></div>
      <h3>Spacecraft</h3>
      <div class="kv"><span>Pitch · yaw · roll</span><b>W / S · A / D · Q / E</b></div>
      <div class="kv"><span>Throttle up / down · cut</span><b>Shift / Ctrl · X</b></div>
      <div class="kv"><span>Translate (RCS)</span><b>I K J L U O</b></div>
      <div class="kv"><span>Vertical thrust · gear · stabilise</span><b>Space · N · R</b></div>
      <div class="kv"><span>Autopilot panel · camera</span><b>Y · V</b></div>
    </>
  );
}

/** a cracked visor: a starburst of fractures from an impact point, frost creeping in from the edges */
function Visor({ k }: { k: number }) {
  const cracks: string[] = [];
  let seed = 7;
  const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
  const cx = 640, cy = 300;
  const run = (x: number, y: number, a: number, n: number, depth: number) => {
    let d = `M${x.toFixed(0)} ${y.toFixed(0)}`;
    for (let j = 0; j < n; j++) {
      a += (rnd() - 0.5) * 0.9;
      const L = 12 + rnd() * 38;
      x += Math.cos(a) * L; y += Math.sin(a) * L;
      d += ` L${x.toFixed(0)} ${y.toFixed(0)}`;
      // fractures fork as they run
      if (depth < 2 && rnd() < 0.28) run(x, y, a + (rnd() < 0.5 ? -1 : 1) * (0.5 + rnd() * 0.6), 2 + Math.floor(rnd() * 4), depth + 1);
    }
    cracks.push(d);
  };
  for (let i = 0; i < 13; i++) run(cx, cy, (i / 13) * Math.PI * 2 + rnd() * 0.4, 5 + Math.floor(rnd() * 7), 0);
  // the ring fractures round the impact
  for (let r = 0; r < 2; r++) { let d = ''; const R = 18 + r * 22; for (let k = 0; k <= 14; k++) { const t = (k / 14) * Math.PI * 2; const q = R * (0.85 + rnd() * 0.3); d += `${k ? ' L' : 'M'}${(cx + Math.cos(t) * q).toFixed(0)} ${(cy + Math.sin(t) * q).toFixed(0)}`; } cracks.push(d); }
  return (
    <svg class="visor" viewBox="0 0 1000 600" preserveAspectRatio="xMidYMid slice" style={{ opacity: Math.min(1, 0.35 + k) }}>
      <defs><radialGradient id="vfrost" cx="50%" cy="50%" r="70%"><stop offset="55%" stop-color="#cfe6ff" stop-opacity="0" /><stop offset="100%" stop-color="#e8f4ff" stop-opacity={0.25 + 0.5 * k} /></radialGradient></defs>
      <rect width="1000" height="600" fill="url(#vfrost)" />
      {cracks.map((d) => <path d={d} fill="none" stroke="#f4fbff" stroke-width="1.1" stroke-opacity="0.7" stroke-linejoin="bevel" />)}
      <circle cx={cx} cy={cy} r="9" fill="none" stroke="#f4fbff" stroke-opacity="0.8" stroke-width="2" />
    </svg>
  );
}

/** mucus smeared over the visor: the view behind it blurred and milky, thickest in the smears */
function Foul({ k }: { k: number }) {
  const blobs: [number, number, number, number][] = [[380, 250, 230, 0.9], [620, 330, 260, 1], [480, 420, 180, 0.8], [250, 380, 150, 0.6], [760, 200, 170, 0.7], [540, 150, 140, 0.55]];
  const blur = `blur(${(k * 7).toFixed(1)}px)`;
  return (
    <div class="foul" style={{ backdropFilter: blur, WebkitBackdropFilter: blur } as any}>
      <svg viewBox="0 0 1000 600" preserveAspectRatio="xMidYMid slice">
        <defs><radialGradient id="fsmear"><stop offset="0%" stop-color="#d9f2e4" stop-opacity="0.75" /><stop offset="60%" stop-color="#bfe3d2" stop-opacity="0.4" /><stop offset="100%" stop-color="#bfe3d2" stop-opacity="0" /></radialGradient></defs>
        {blobs.map(([x, y, r, o]) => <ellipse cx={x} cy={y} rx={r} ry={r * 0.72} fill="url(#fsmear)" opacity={Math.min(1, k * 1.2) * o} />)}
        <rect width="1000" height="600" fill="#cfe9dc" opacity={k * 0.16} />
      </svg>
    </div>
  );
}

/** the field scanner's card: what the survey knows of the animal just scanned */
function ScanCardView({ c, close }: { c: import('./store').ScanCard; close: () => void }) {
  return (
    <div class="scancard" onPointerDown={(e) => { e.preventDefault(); close(); }}>
      <h3>{c.common}<small><i>{c.latin}</i></small></h3>
      <div><span>Reference</span><b>{c.ref}</b></div>
      <div><span>{c.labels?.[0] ?? 'Observed behaviour'}</span><b>{c.behaviour}</b></div>
      <div><span>{c.labels?.[1] ?? 'Estimated mass'}</span><b>{c.mass}</b></div>
      <div><span>{c.labels?.[2] ?? 'Environmental niche'}</span><b>{c.niche}</b></div>
      <div><span>{c.labels?.[3] ?? 'Defensive hazard'}</span><b>{c.hazard}</b></div>
      <div><span>{c.labels?.[4] ?? 'Research confidence'}</span><b>{c.confidence}</b></div>
      <p>{c.foot ?? 'Original speculative species of a fictional world · not real-world science'}</p>
    </div>
  );
}

function Hud({ game }: { game: Game }) {
  const s = useUI((x) => x);
  if (s.screen !== 'none') return null;
  const now = performance.now();
  return (
    <div class="layer hud">
      {s.visor > 0 && <Visor k={s.visor} />}
      {s.foul > 0.01 && <Foul k={s.foul} />}
      {s.jam > 0.01 && <div class="jam" style={{ opacity: Math.min(1, s.jam) }}><span>SUIT SENSORS · FIELD INTERFERENCE</span></div>}
      {s.mode !== 'cinematic' && !s.panel && <div class="cross" />}
      {s.prompt && !s.panel && (s.touch
        ? <div class="prompt tap" onPointerDown={(e) => { e.preventDefault(); game.input.tapVirtual('interact'); }}>{s.prompt}</div>
        : <div class="prompt"><kbd>{s.promptKey}</kbd>{s.prompt}</div>)}
      {s.field && !s.panel && (
        <div class={`field ${s.touch ? 'tap' : ''}`}>
          <b>{s.field.name}</b>
          {s.field.items.map((it) => s.touch
            ? <button onPointerDown={(e) => { e.preventDefault(); game.input.tapVirtual(it.action); }}>{it.short ?? it.label}</button>
            : <span><kbd>{it.key}</kbd>{it.label}</span>)}
        </div>
      )}
      {s.scanCard && s.scanCard.until > now && !s.panel && <ScanCardView c={s.scanCard} close={() => ui.set({ scanCard: null })} />}
      {s.location && <div class="loc">{s.location}</div>}
      {s.clocks.length > 0 && <div class="clocks">{s.clocks.map((c) => <div><span>{c.label}</span>{c.value}</div>)}</div>}
      {s.gps && <div class="gps"><span>{s.gps.name}</span><b>{fmtDist(s.gps.dist)}</b></div>}
      {s.gauges.length > 0 && <div class="gauges">{s.gauges.map((g) => <div class={`gauge ${g.warn ? 'warn' : ''}`}><b>{g.value}</b><span>{g.label}</span></div>)}</div>}
      {s.hints.length > 0 && !s.touch && <div class="hints">{s.hints.map((h) => <div>{h}</div>)}</div>}
      {s.alert && <div class="alert">{s.alert}</div>}
      {s.subtitle && s.subtitle.until > now && <div class="subtitle">{s.subtitle.speaker && <b>{s.subtitle.speaker}</b>}{s.subtitle.text}</div>}
      <div class="toasts">{s.toasts.map((t) => <div class={`toast ${t.kind}`}>{t.text}</div>)}</div>
      <DockHud />
    </div>
  );
}

function PanelHost({ game }: { game: Game }) {
  const id = useUI((s) => s.panel);
  const props = useUI((s) => s.panelProps);
  const toasts = useUI((s) => s.toasts);
  useUI((s) => s.tick);
  if (!id) return null;
  const C = panels.get(id);
  if (!C) return null;
  return (
    <div class="layer panel-wrap interactive">
      <C key={`${id}:${props?.tab ?? ''}`} game={game} {...(props || {})} close={() => bus.emit('ui:closePanel')} />
      {/* the messages a panel's commands raise, above the panel (a phone's panel covers the HUD's own) */}
      {toasts.length > 0 && <div class="toasts over">{toasts.map((t) => <div class={`toast ${t.kind}`}>{t.text}</div>)}</div>}
    </div>
  );
}

export function PanelFrame({ title, sub, close, children, tabs, tab, setTab }: { title: string; sub?: string; close: () => void; children: any; tabs?: [string, string][]; tab?: string; setTab?: (t: string) => void }) {
  return (
    <div class="panel">
      <header><h2>{title}{sub && <small>{sub}</small>}</h2><button class="btn" onClick={close}>Close</button></header>
      {tabs && <div class="tabs">{tabs.map(([id, l]) => <button class={tab === id ? 'on' : ''} onClick={() => { bus.emit('ui:click'); setTab?.(id); }}>{l}</button>)}</div>}
      <div class="body">{children}</div>
    </div>
  );
}

type TouchMode = 'foot' | 'drive' | 'fly' | 'seat' | 'float' | 'sub' | 'cinematic';

/**
 * Touch controls with the full set of actions of the keyboard: a floating movement stick (anywhere on the left),
 * free look (anywhere on the right), a cluster of the actions of the current mode (on foot, seated, driving, the
 * submersible, flying with its RCS translation pad) and a tool strip (lamp, scanner, codex, crew, computer, menu,
 * full screen). Holds stay pressed while the finger stays down, even if it slides off the button.
 */
function Touch({ game }: { game: Game }) {
  const mode = useUI((s) => s.mode) as TouchMode;
  const skip = useUI((s) => s.skip);
  const screen = useUI((s) => s.screen);
  const panel = useUI((s) => s.panel);
  const moveZone = useRef<HTMLDivElement>(null);
  const base = useRef<HTMLDivElement>(null);
  const knob = useRef<HTMLElement>(null);
  const look = useRef<HTMLDivElement>(null);
  const [sprint, setSprint] = useState(false);
  const [full, setFull] = useState(!!document.fullscreenElement);
  const [portrait, setPortrait] = useState(window.innerHeight > window.innerWidth);
  // weightless (the hub, a Ranger docked on the axis): the on-foot buttons become float up / down
  const [floating, setFloating] = useState(game.player.mode === 'float');
  useEffect(() => {
    const off = bus.on('player:mode', (m: string) => setFloating(m === 'float'));
    // (the mode also changes without an event: standing up, teleports, cutscenes)
    const t = setInterval(() => setFloating(game.player.mode === 'float'), 500);
    return () => { off(); clearInterval(t); };
  }, []);
  const inp = game.input;
  const sc = game.settings.c.touchScale;
  // the controls are on screen (the effects below attach to their elements whenever they appear)
  const shown = screen === 'none' && !panel && mode !== 'cinematic';
  useEffect(() => {
    const f = () => setFull(!!document.fullscreenElement);
    const o = () => setPortrait(window.innerHeight > window.innerWidth * 1.05);
    document.addEventListener('fullscreenchange', f);
    window.addEventListener('resize', o);
    return () => { document.removeEventListener('fullscreenchange', f); window.removeEventListener('resize', o); };
  }, []);
  // floating stick: it appears under the thumb wherever the left side is touched
  useEffect(() => {
    const el = moveZone.current, b = base.current;
    if (!el || !b) return;
    let id = -1, ox = 0, oy = 0;
    const R = 62 * sc;
    const home = () => { b.style.left = ''; b.style.top = ''; b.classList.remove('live'); };
    const move = (e: PointerEvent) => {
      if (e.pointerId !== id) return;
      let x = (e.clientX - ox) / R, y = (e.clientY - oy) / R;
      const l = Math.hypot(x, y);
      if (l > 1) { x /= l; y /= l; }
      // a small dead zone, then a gentle curve: fine control near the centre, full deflection at the rim
      const k = (v: number) => Math.sign(v) * Math.min(1, Math.max(0, (Math.abs(v) - 0.08) / 0.92) ** 1.25);
      inp.setVirtualAxis('moveX', k(x));
      inp.setVirtualAxis('moveY', -k(y));
      if (knob.current) knob.current.style.transform = `translate(${x * R * 0.62}px, ${y * R * 0.62}px)`;
    };
    const end = (e: PointerEvent) => {
      if (e.pointerId !== id) return;
      id = -1;
      inp.setVirtualAxis('moveX', 0);
      inp.setVirtualAxis('moveY', 0);
      if (knob.current) knob.current.style.transform = '';
      home();
    };
    const start = (e: PointerEvent) => {
      if (id !== -1) return;
      id = e.pointerId; ox = e.clientX; oy = e.clientY;
      el.setPointerCapture(id);
      const r = el.getBoundingClientRect();
      b.style.left = `${ox - r.left}px`; b.style.top = `${oy - r.top}px`;
      b.classList.add('live');
      move(e);
    };
    el.addEventListener('pointerdown', start);
    el.addEventListener('pointermove', move);
    el.addEventListener('pointerup', end);
    el.addEventListener('pointercancel', end);
    return () => { el.removeEventListener('pointerdown', start); el.removeEventListener('pointermove', move); el.removeEventListener('pointerup', end); el.removeEventListener('pointercancel', end); };
  }, [shown, sc]);
  // free look: drag anywhere on the right
  useEffect(() => {
    const el = look.current;
    if (!el) return;
    let id = -1, lx = 0, ly = 0;
    const down = (e: PointerEvent) => { if (id !== -1) return; id = e.pointerId; lx = e.clientX; ly = e.clientY; el.setPointerCapture(id); };
    const move = (e: PointerEvent) => {
      if (e.pointerId !== id) return;
      const s = 0.0048 * game.settings.c.mouseSensitivity;
      inp.addLook((e.clientX - lx) * s, (e.clientY - ly) * s * (game.settings.c.invertY ? -1 : 1));
      lx = e.clientX; ly = e.clientY;
    };
    const up = (e: PointerEvent) => { if (e.pointerId === id) id = -1; };
    el.addEventListener('pointerdown', down);
    el.addEventListener('pointermove', move);
    el.addEventListener('pointerup', up);
    el.addEventListener('pointercancel', up);
    return () => { el.removeEventListener('pointerdown', down); el.removeEventListener('pointermove', move); el.removeEventListener('pointerup', up); el.removeEventListener('pointercancel', up); };
  }, [shown]);
  // a change of mode, or a panel or menu opening over the controls (their buttons vanish mid-press), releases
  // everything the fingers were holding: no throttle or walk left stuck on
  useEffect(() => {
    for (const a of HOLDS) inp.setVirtualDown(a, false);
    inp.setVirtualAxis('moveX', 0);
    inp.setVirtualAxis('moveY', 0);
    setSprint(false);
  }, [mode, screen, panel, floating]);
  if (!shown) return null;
  const hold = (action: string, label: string, cls = '') => (
    <button class={`tb ${cls}`} onPointerDown={(e) => { e.preventDefault(); (e.currentTarget as HTMLElement).setPointerCapture(e.pointerId); inp.setVirtualDown(action, true); }}
      onPointerUp={() => inp.setVirtualDown(action, false)} onPointerCancel={() => inp.setVirtualDown(action, false)} onLostPointerCapture={() => inp.setVirtualDown(action, false)}>{label}</button>
  );
  const tap = (action: string, label: string, cls = '') => <button class={`tb ${cls}`} onPointerDown={(e) => { e.preventDefault(); inp.tapVirtual(action); }}>{label}</button>;
  const tool = (action: string, label: string) => <button class="tt" onPointerDown={(e) => { e.preventDefault(); inp.tapVirtual(action); }}>{label}</button>;
  const run = <button class={`tb ${sprint ? 'on' : ''}`} onPointerDown={(e) => { e.preventDefault(); const v = !sprint; setSprint(v); inp.setVirtualDown('sprint', v); }}>Run</button>;
  let cluster: any, tools: any, rcs: any = null;
  switch (mode) {
    case 'seat':
      cluster = <>{tap('exit', 'Stand')}{tap('interact', 'Use', 'main')}</>;
      tools = <>{tool('crew', 'Crew')}{tool('computer', 'Computer')}{tool('codex', 'Codex')}</>;
      break;
    case 'drive':
      cluster = <>{tap('camera', 'Cam')}{tap('headlights', 'Lights')}{tap('exit', 'Exit')}{hold('brake', 'Brake', 'main')}{tap('interact', 'Use')}</>;
      tools = <>{skip && tool('skip', 'Skip drive')}{tool('computer', 'Computer')}{tool('codex', 'Codex')}</>;
      break;
    case 'sub':
      cluster = <>{hold('jump', 'Up')}{hold('sprint', 'Boost')}{tap('headlights', 'Lamps')}{hold('crouch', 'Down')}{tap('camera', 'Cam')}{tap('interact', 'Use', 'main')}</>;
      tools = <>{tool('scan', 'Scan')}{tool('codex', 'Codex')}{tool('computer', 'Computer')}</>;
      break;
    case 'fly':
      cluster = <>{hold('rollLeft', 'Roll L')}{hold('throttleUp', 'Thr +', 'main')}{hold('rollRight', 'Roll R')}{tap('throttleCut', 'Cut')}{hold('throttleDown', 'Thr −')}{tap('throttleMax', 'Max')}{tap('vtol', 'VTOL')}{tap('autopilot', 'Auto')}{tap('sas', 'SAS')}</>;
      tools = <>{tool('gear', 'Gear')}{tool('headlights', 'Lights')}{tool('camera', 'Camera')}{tool('exit', 'Leave seat')}{tool('computer', 'Computer')}</>;
      // RCS translation: forward / back / left / right / up / down
      rcs = <div class="rcs" style={{ transform: `scale(${sc})` }}><span />{hold('transFwd', 'Fwd', 'sm')}{hold('transUp', 'Up', 'sm')}{hold('transLeft', 'Left', 'sm')}<b>RCS</b>{hold('transRight', 'Right', 'sm')}<span />{hold('transBack', 'Back', 'sm')}{hold('transDown', 'Down', 'sm')}</div>;
      break;
    default:
      cluster = floating
        ? <>{hold('crouch', 'Down')}{hold('jump', 'Up')}{tap('interact', 'Use', 'main')}{run}</>
        : <>{hold('crouch', 'Crouch')}{hold('jump', 'Jump')}{tap('interact', 'Use', 'main')}{run}</>;
      tools = <>{tool('flashlight', 'Lamp')}{tool('scan', 'Scan')}{tool('codex', 'Codex')}{tool('crew', 'Crew')}{tool('computer', 'Computer')}</>;
  }
  const canFull = !!document.documentElement.requestFullscreen;
  const toggleFull = () => {
    if (document.fullscreenElement) { document.exitFullscreen?.(); return; }
    // landscape once in full screen (where the browser allows locking it)
    document.documentElement.requestFullscreen?.({ navigationUI: 'hide' } as any).then(() => (window.screen as any).orientation?.lock?.('landscape')?.catch?.(() => {}), () => {});
  };
  return (
    <div class={`layer touch ${mode === 'fly' ? 'fly' : ''}`}>
      <div class="move" ref={moveZone}><div class="stick" ref={base} style={{ width: `${124 * sc}px`, height: `${124 * sc}px` }}><i ref={knob as any} /></div></div>
      <div class="look" ref={look} />
      {rcs}
      <div class={`tbtns ${mode === 'fly' ? 'fly' : ''}`} style={{ transform: `scale(${sc})` }}>{cluster}</div>
      <div class="ttools">{tools}{canFull && <button class="tt" onPointerDown={(e) => { e.preventDefault(); toggleFull(); }}>{full ? 'Window' : 'Full screen'}</button>}<button class="tt" onPointerDown={(e) => { e.preventDefault(); bus.emit('ui:pause'); }}>Menu</button></div>
      {portrait && <div class="rotate">Turn the device sideways for the full view</div>}
    </div>
  );
}

/** every action a touch button can hold down (released when the mode changes) */
const HOLDS = ['jump', 'crouch', 'sprint', 'brake', 'rollLeft', 'rollRight', 'throttleUp', 'throttleDown', 'transFwd', 'transBack', 'transLeft', 'transRight', 'transUp', 'transDown'];

function Root({ game }: { game: Game }) {
  const screen = useUI((s) => s.screen);
  const touch = useUI((s) => s.touch);
  return (
    <>
      <div class={touch ? 'touch-ui' : ''}><Hud game={game} /></div>
      {touch && <Touch game={game} />}
      <PanelHost game={game} />
      {screen === 'menu' && <MainMenu game={game} />}
      {screen === 'pause' && <div class="layer shade interactive"><Sheet game={game} title="Paused" onClose={() => bus.emit('ui:resume')} /></div>}
      <Loading />
    </>
  );
}

export function mountUI(game: Game) {
  render(<Root game={game} />, document.getElementById('ui')!);
}
