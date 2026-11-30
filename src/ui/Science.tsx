import { useMemo, useState } from 'preact/hooks';
import { articles, BASIS, GROUPS, type Basis } from '../science/encyclopedia';
import { bus } from '../core/events';

/*
 * The science database (pause menu, and the helm and codex links): every statement labelled Observed, Estimate,
 * Fiction or Speculative (Part 2 directive, section 33). A filter shows one kind at a time.
 */

const KINDS: Basis[] = ['observed', 'estimate', 'fiction', 'speculative'];

export function Science({ first }: { first?: string }) {
  const all = useMemo(() => articles(), []);
  const [sel, setSel] = useState(first && all.some((a) => a.id === first) ? first : all[0].id);
  const [only, setOnly] = useState<Basis | null>(null);
  const a = all.find((x) => x.id === sel) ?? all[0];
  const claims = only ? a.claims.filter((c) => c.b === only) : a.claims;
  const pick = (id: string) => { bus.emit('ui:click'); setSel(id); };
  return (
    <div class="science">
      <h3>Science database</h3>
      <p class="note">What is real, what is worked out, what is invented and what is speculation: every statement carries its label.</p>
      <div class="sci-keys">
        <button class={`sci-key all ${only === null ? 'on' : ''}`} onClick={() => setOnly(null)}>All</button>
        {KINDS.map((k) => <button class={`sci-key ${k} ${only === k ? 'on' : ''}`} title={BASIS[k].note} onClick={() => setOnly(only === k ? null : k)}>{BASIS[k].label}</button>)}
      </div>
      {only && <p class="note sci-def"><b class={`sci-tag ${only}`}>{BASIS[only].label}</b> {BASIS[only].note}</p>}
      <select class="sci-select" value={sel} onChange={(e) => pick((e.target as HTMLSelectElement).value)} aria-label="Article">
        {GROUPS.map(([g, label]) => <optgroup label={label}>{all.filter((x) => x.group === g).map((x) => <option value={x.id}>{x.title}</option>)}</optgroup>)}
      </select>
      <div class="sci-body">
        <nav class="sci-list">
          {GROUPS.map(([g, label]) => {
            const items = all.filter((x) => x.group === g);
            if (!items.length) return null;
            return (
              <div class="sci-group">
                <div class="sci-gl">{label}</div>
                {items.map((x) => <button class={`sci-item ${x.id === sel ? 'on' : ''}`} onClick={() => pick(x.id)}>{x.title}</button>)}
              </div>
            );
          })}
        </nav>
        <article class="sci-art">
          <h4>{a.title}</h4>
          <div class="sci-sub">{a.sub}</div>
          <div class="sci-where">In the game: {a.where}</div>
          {claims.length ? (
            <ul class="sci-claims">
              {claims.map((c) => <li><b class={`sci-tag ${c.b}`}>{BASIS[c.b].label}</b><span>{c.t}</span></li>)}
            </ul>
          ) : <p class="note">Nothing in this article is labelled {BASIS[only!].label.toLowerCase()}.</p>}
          {a.sources && <div class="sci-src">Further reading: {a.sources.join(' · ')}</div>}
        </article>
      </div>
    </div>
  );
}

/** a button on another screen that opens the science database at an article */
export function SciLink({ id, label }: { id: string; label: string }) {
  return <button class="btn sci-link" onClick={() => bus.emit('ui:science', id)}>Science database · {label}</button>;
}
