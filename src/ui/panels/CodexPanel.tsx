import { useState } from 'preact/hooks';
import { bus } from '../../core/events';
import { PanelFrame } from '../App';
import { SciLink } from '../Science';
import { BEHAVIOUR, codex } from '../../life/Codex';
import { SPECIES, type Planet, type SpeciesDef } from '../../life/species';
import { REGION_WORLDS } from '../../world/region/index';
import { surveyLog, type SurveyConfig } from '../../world/region/Survey';

const LEVEL = ['Unknown', 'Unidentified contact', 'Sighted', 'Behaviour documented', 'Studied'];
const PLANETS: [Planet, string][] = [['miller', "Miller's planet"], ['mars', 'Mars'], ['jupiter', 'Jupiter'], ['lyravia', 'Lyravia']];
/** the lifeless worlds: their survey pages instead of species */
const SURVEYED: [string, string][] = [['cindervale', 'Cindervale'], ['verdantis', 'Verdantis'], ['nivalith', 'Nivalith']];
const CERT_CLASS: Record<string, string> = { OBSERVED: 'obs', INFERRED: 'inf', HYPOTHESIS: 'hyp', HYPOTHETICAL: 'hyp', SPECULATIVE: 'spec', UNKNOWN: 'unk' };

/** The exobiology field database: what has been recorded of each species, and how certain it is. */
export function CodexPanel({ close, planet }: { close: () => void; planet?: string }) {
  const [tab, setTab] = useState<string>(planet ?? 'miller');
  const survey = REGION_WORLDS[tab]?.survey;
  const list = Object.values(SPECIES).filter((s) => s.planet === tab);
  const [sel, setSel] = useState<string | null>(null);
  const cur = sel ? SPECIES[sel] : null;
  return (
    <PanelFrame title="Field codex" sub={survey ? 'Field survey · rock, ice, liquids, plants and sky' : 'Exobiology database · original speculative species'} close={close}
      tabs={[...PLANETS, ...SURVEYED].map(([id, l]) => [id, l])} tab={tab} setTab={(t) => { setTab(t); setSel(null); }}>
      {survey ? <SurveyPage world={tab} cfg={survey} sel={sel} setSel={setSel} /> : <div class="codex">
        <div class="codex-list">
          {list.map((s) => {
            const lv = codex.level(s.id);
            return (
              <button class={`codex-item ${sel === s.id ? 'on' : ''} ${lv === 0 ? 'unknown' : ''}`} onClick={() => { bus.emit('ui:click'); setSel(s.id); }}>
                <b>{lv >= 2 ? s.name : lv === 1 ? 'Unidentified contact' : '— not yet recorded —'}</b>
                <small>{lv >= 2 ? s.latin : ''}</small>
                <span class="lv">{'●'.repeat(lv)}{'○'.repeat(4 - lv)}</span>
              </button>
            );
          })}
          <p class="note">Every species here is an original speculative design for this game: no such organisms are known. Sizes are design estimates.{tab === 'lyravia' ? ' Lyravia and its animals are fiction: observe, photograph and scan them; none of it is real-world science.' : ''}</p>
          <SciLink id="life" label="life beyond the Earth" />
        </div>
        <div class="codex-entry">{cur ? <Entry s={cur} /> : <p class="note">Select a record. Scan animals (R) at close range and watch what they do to fill the database.</p>}</div>
      </div>}
    </PanelFrame>
  );
}

const n = (k: number, what: string) => `${k} ${what}${k === 1 ? '' : 's'}`;

function Entry({ s }: { s: SpeciesDef }) {
  const r = codex.rec(s.id);
  const lv = r.level;
  if (lv === 0) return <p class="note">Nothing recorded yet.</p>;
  if (lv === 1) return <div><h3>Unidentified contact</h3><p>A sensor contact has been logged, but nothing has been seen clearly. Get closer, with lights, and scan.</p></div>;
  return (
    <div>
      <h3>{s.name} <small><i>{s.latin}</i></small></h3>
      <div class="kv"><span>Research status</span><b>{LEVEL[lv]}</b></div>
      {r.photo && <img class="codex-photo" src={r.photo} alt={`Field photograph: ${s.name}`} />}
      {s.scan && <div class="kv"><span>Survey reference</span><b>{s.scan.ref}</b></div>}
      <div class="kv"><span>Records</span><b>{n(r.sightings, 'sighting')} · {n(r.scans, 'scan')} · {n(r.individuals.length, 'individual')}{r.photos ? ` · ${n(r.photos, 'photograph')}` : ''}{r.recordings ? ` · ${n(r.recordings, 'call recording')}` : ''}{r.fed ? ` · fed ${r.fed}×` : ''}</b></div>
      {s.scan && <div class="kv"><span>Environmental niche</span><b>{s.scan.niche}</b></div>}
      {s.scan && <div class="kv"><span>Defensive hazard</span><b>{s.scan.hazard[0]} of 4 · {s.scan.hazard[1]}</b></div>}
      {s.scan && <div class="kv"><span>Typical mass</span><b>about {s.scan.mass < 20 ? s.scan.mass.toFixed(1) : Math.round(s.scan.mass)} kg (design estimate)</b></div>}
      {r.maxSize > 0 && <div class="kv"><span>Largest measured</span><b>{r.maxSize.toFixed(r.maxSize < 1 ? 2 : 1)} m</b></div>}
      {s.artScale && <div class="kv"><span>Concept-sheet scale (not simulated)</span><b>{s.artScale[0]}–{s.artScale[1]} m</b></div>}
      {s.codex.filter((e) => e.level <= lv).map((e) => (
        <div class="codex-fact">
          <h4>{e.label} <span class={`cert ${CERT_CLASS[e.c] ?? ''}`}>{e.c}</span></h4>
          <p>{e.text}</p>
        </div>
      ))}
      {r.seen.length > 0 && (
        <div class="codex-fact">
          <h4>Behaviour documented <span class="cert obs">OBSERVED</span></h4>
          <ul>{r.seen.map((k) => <li>{BEHAVIOUR[k] ?? k}</li>)}</ul>
        </div>
      )}
      <div class="codex-fact"><h4>Sound</h4><p>{s.sound}</p></div>
      {lv < 4 && <p class="note">{lv < 3 ? 'Further scans and observed behaviour will add to this record.' : 'Document more behaviour and scan again to complete the study.'}</p>}
    </div>
  );
}

/** a lifeless world's survey log: the objectives and what has been recorded of each subject */
function SurveyPage({ world, cfg, sel, setSel }: { world: string; cfg: SurveyConfig; sel: string | null; setSel: (s: string | null) => void }) {
  const w = surveyLog.world(world);
  const ids = Object.keys(cfg.subjects).filter((k) => k !== 'stars' && k !== 'aurora');
  const known = ids.filter((k) => w.subjects[k]);
  const done = cfg.objectives.filter((o) => w.done.includes(o.id)).length;
  const cur = sel && cfg.subjects[sel] ? sel : null;
  return (
    <div class="codex">
      <div class="codex-list">
        <div class="survey-obj">
          <h4>Objectives · {done} of {cfg.objectives.length}</h4>
          {cfg.objectives.map((o) => {
            const p = surveyLog.progress(world, o), ok = w.done.includes(o.id);
            return <div class={`obj ${ok ? 'ok' : ''}`}><span>{ok ? '✓' : `${p}/${o.need}`}</span><b>{o.text}</b></div>;
          })}
        </div>
        <h4 class="survey-h">Recorded · {known.length} of {ids.length}</h4>
        {ids.map((k) => {
          const r = w.subjects[k], s = cfg.subjects[k];
          return (
            <button class={`codex-item ${cur === k ? 'on' : ''} ${r ? '' : 'unknown'}`} onClick={() => { bus.emit('ui:click'); setSel(k); }}>
              <b>{r ? s.name : '— not yet recorded —'}</b>
              <small>{r ? s.cls : ''}</small>
              <span class="lv">{r ? `${r.scans + r.surveys + r.samples + r.photos}` : ''}</span>
            </button>
          );
        })}
        <p class="note">{world === 'verdantis' ? 'Plants only: no animals live here in this survey. The plants are original speculative designs.' : 'No life of any kind: rock, ice, liquids and sky. The values are game estimates for a fictional world.'}</p>
      </div>
      <div class="codex-entry">{cur ? <SubjectEntry world={world} cfg={cfg} id={cur} /> : <p class="note">Look at a formation, a plant, the ground or a liquid and use the field actions (1 survey, 2 photograph, 3 sample, R scan). Look at the stars or, after dark, the aurora to measure them. Select a record to read it.</p>}</div>
    </div>
  );
}

function SubjectEntry({ world, cfg, id }: { world: string; cfg: SurveyConfig; id: string }) {
  const r = surveyLog.world(world).subjects[id], s = cfg.subjects[id];
  if (!r) return <p class="note">Nothing recorded yet.</p>;
  return (
    <div>
      <h3>{s.name} <small><i>{s.cls}</i></small></h3>
      {r.photo && <img class="codex-photo" src={r.photo} alt={`Field photograph: ${s.name}`} />}
      <div class="kv"><span>Records</span><b>{n(r.scans, 'scan')} · {n(r.surveys, 'survey')} · {n(r.samples, 'sample')} · {n(r.photos, 'photograph')}{r.tests ? ` · ${n(r.tests, 'UV test')}` : ''}</b></div>
      {s.composition && <div class="kv"><span>Composition</span><b>{s.composition}</b></div>}
      {s.structure && <div class="kv"><span>Structure</span><b>{s.structure}</b></div>}
      {s.hazard && <div class="kv"><span>Hazard</span><b>{s.hazard}</b></div>}
      {r.notes.length > 0 && (
        <div class="codex-fact">
          <h4>Field notes <span class="cert obs">OBSERVED</span></h4>
          <ul>{r.notes.slice().reverse().map((t) => <li>{t}</li>)}</ul>
        </div>
      )}
    </div>
  );
}
