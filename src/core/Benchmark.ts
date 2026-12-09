import * as THREE from 'three';
import type { Game } from './Game';

/*
 * The benchmark (Part 13): frame rates measured on the player's own device. Opened with `?bench=1` (and optionally
 * `&preset=high`, `&bsec=20`), it loads the five Asterion landing sites in turn and at each, once the ground and the
 * plants are in, turns the camera through a full circle at eye height for a fixed time while it records every frame's
 * interval. The adaptive quality is held off so the numbers belong to the preset. At the end a table shows each
 * site's average frame rate, its slowest 1 % of frames, the frame times, the draw calls and triangles of a frame
 * (averaged over the turn) and the most triangles of any frame, with the device's GPU; a button copies it as text.
 *
 * Each site is a fresh page load (as a landing is), the results carried over in the session's storage.
 */

export const BENCH_SITES = [
  { body: 'lyravia', site: 'lz1', sun: 35, name: 'Lyravia · Meadow Basin' },
  { body: 'lyravia', site: 'lz2', sun: 35, name: 'Lyravia · Teal Forest Edge' },
  { body: 'cindervale', site: 'lz1', sun: 25, name: 'Cindervale · Needle Sea Shelf' },
  { body: 'verdantis', site: 'lz1', sun: 30, name: 'Verdantis · Mistroot Marsh' },
  { body: 'nivalith', site: 'lz1', sun: 25, name: 'Nivalith · Mirror Glacier' },
];

export interface BenchResult {
  name: string; frames: number; seconds: number; avgFps: number; low1Fps: number; medianMs: number; p95Ms: number; worstMs: number;
  /** draw calls and triangles of a frame, averaged over the turn; the most triangles of any frame in it */
  calls: number; tris: number; trisMax?: number; width: number; height: number; preset: string;
}

const KEY = 'ibe.bench.v1';

function load(): BenchResult[] {
  try { return JSON.parse(sessionStorage.getItem(KEY) ?? '[]') as BenchResult[]; } catch { return []; }
}
function save(r: BenchResult[]) {
  try { sessionStorage.setItem(KEY, JSON.stringify(r)); } catch { /* storage unavailable: the table shows this site only */ }
}

/** the URL of a benchmark step (a fresh load of that landing site) */
export function benchUrl(step: number, params: URLSearchParams) {
  const s = BENCH_SITES[step];
  const q = new URLSearchParams({ zone: 'surface', body: s.body, site: s.site, sun: String(s.sun), bench: '1', bstep: String(step) });
  for (const k of ['preset', 'bsec']) { const v = params.get(k); if (v) q.set(k, v); }
  return `${location.pathname}?${q.toString()}`;
}

/**
 * Before the game starts: whether the page is a benchmark step that should first go to its landing site (the first
 * step of a fresh run clears earlier results).
 */
export function benchRedirect(params: URLSearchParams): boolean {
  if (!params.has('bench')) return false;
  const step = Number(params.get('bstep') ?? -1);
  if (step < 0) {
    save([]);
    location.replace(benchUrl(0, params));
    return true;
  }
  return false;
}

const wait = (ms: number) => new Promise<void>((r) => setTimeout(r, ms));
const frame = () => new Promise<number>((r) => requestAnimationFrame(r));

/** run this step's measurement, then go on to the next step or show the table */
export async function runBenchStep(game: Game, params: URLSearchParams) {
  const step = Number(params.get('bstep') ?? 0);
  const site = BENCH_SITES[step];
  const secs = Math.max(3, Math.min(120, Number(params.get('bsec') ?? 15)));
  const label = banner(`Benchmark ${step + 1} / ${BENCH_SITES.length}: ${site.name}: loading…`);
  game.governor.locked = true;
  game.governor.set(0);
  // wait for the ground and the plants (and their impostors) to be in
  const z = game.zone as unknown as { terrain?: { inFlight: number; want?: unknown[] }; ly?: { flora?: { ready?: boolean } }; region?: { flora?: { ready?: boolean } } };
  const t0 = performance.now();
  while (performance.now() - t0 < 90000) {
    const fl = z.ly?.flora ?? z.region?.flora;
    if (fl && fl.ready !== false && z.terrain && z.terrain.inFlight === 0) break;
    await wait(250);
  }
  // a full turn at eye height round the landing site, a little nose-down
  const cam = game.renderer.camera;
  const p0 = game.player.pos.clone();
  const src = (z.terrain as unknown as { source?: { height(x: number, z: number): number } }).source;
  if (src) p0.y = src.height(p0.x, p0.z);
  const T = { t: 0 };
  const turn = secs + 3;
  game.cameraDriver = (dt) => {
    T.t += dt;
    const a = (T.t / turn) * Math.PI * 2;
    cam.position.set(p0.x, p0.y + 1.7, p0.z);
    cam.up.set(0, 1, 0);
    cam.lookAt(p0.x + Math.sin(a), p0.y + 1.7 - 0.09, p0.z - Math.cos(a));
  };
  label.textContent = `Benchmark ${step + 1} / ${BENCH_SITES.length}: ${site.name}: warming up…`;
  const warm = performance.now();
  while (performance.now() - warm < 3000) await frame();
  label.textContent = `Benchmark ${step + 1} / ${BENCH_SITES.length}: ${site.name}: measuring (${secs} s)…`;
  const times: number[] = [];
  let last = await frame(), callSum = 0, triSum = 0, trisMax = 0;
  const start = last;
  while (last - start < secs * 1000) {
    const t = await frame();
    times.push(t - last);
    last = t;
    // the frame just drawn (the counters are reset at the start of each frame); the view turns, so average them
    const i = game.renderer.info();
    callSum += i.calls; triSum += i.tris; trisMax = Math.max(trisMax, i.tris);
  }
  const n = Math.max(1, times.length);
  let calls = Math.round(callSum / n), tris = Math.round(triSum / n);
  const total = (last - start) / 1000;
  const s = [...times].sort((a, b) => a - b);
  const q = (f: number) => s[Math.min(s.length - 1, Math.floor(s.length * f))] ?? 0;
  if (!calls) { const i = game.renderer.info(); calls = i.calls; tris = i.tris; trisMax = Math.max(trisMax, i.tris); }
  const gl = game.renderer.gl;
  const res: BenchResult = {
    name: site.name, frames: times.length, seconds: +total.toFixed(1), avgFps: +(times.length / total).toFixed(1),
    low1Fps: +(1000 / Math.max(1e-3, q(0.99))).toFixed(1), medianMs: +q(0.5).toFixed(1), p95Ms: +q(0.95).toFixed(1), worstMs: +(s[s.length - 1] ?? 0).toFixed(1),
    calls, tris, trisMax, width: gl.domElement.width, height: gl.domElement.height, preset: game.settings.g.preset,
  };
  const all = load().filter((r) => r.name !== res.name);
  all.push(res);
  save(all);
  game.cameraDriver = null;
  if (step + 1 < BENCH_SITES.length) {
    label.textContent = `Benchmark ${step + 1} / ${BENCH_SITES.length}: ${site.name}: ${res.avgFps} fps. Next site…`;
    await wait(600);
    location.replace(benchUrl(step + 1, params));
    return;
  }
  label.remove();
  showTable(all, gl);
}

function banner(text: string) {
  const d = document.createElement('div');
  d.style.cssText = 'position:fixed;left:50%;top:14px;transform:translateX(-50%);z-index:100000;padding:8px 16px;border-radius:6px;'
    + 'background:rgba(6,10,14,0.82);color:#dfe9ee;font:600 14px/1.3 system-ui,sans-serif;letter-spacing:0.02em;pointer-events:none;';
  d.textContent = text;
  document.body.appendChild(d);
  return d;
}

/** the GPU's name, where the browser tells it */
export function gpuName(gl: THREE.WebGLRenderer) {
  const c = gl.getContext();
  const ext = c.getExtension('WEBGL_debug_renderer_info');
  return String(ext ? c.getParameter(ext.UNMASKED_RENDERER_WEBGL) : c.getParameter(c.RENDERER));
}

function showTable(all: BenchResult[], gl: THREE.WebGLRenderer) {
  const gpu = gpuName(gl);
  const head = ['Site', 'Avg fps', '1% low fps', 'Median ms', '95th pct ms', 'Worst ms', 'Draw calls', 'Triangles', 'Peak triangles'];
  const rows = all.map((r) => [r.name, r.avgFps, r.low1Fps, r.medianMs, r.p95Ms, r.worstMs, r.calls, (r.tris / 1e6).toFixed(2) + ' M', ((r.trisMax ?? r.tris) / 1e6).toFixed(2) + ' M']);
  const r0 = all[0];
  // the drawing buffer is what the GPU fills: the window times the device pixel ratio times the preset's resolution scale
  const info = `GPU: ${gpu} · drawing ${r0?.width ?? 0} x ${r0?.height ?? 0} px (window ${window.innerWidth} x ${window.innerHeight}, device pixel ratio ${window.devicePixelRatio}) · preset ${r0?.preset ?? ''} · adaptive quality off`;
  // no graphics card in use (hardware acceleration off, or a blocked driver): the browser draws on the CPU
  const soft = /swiftshader|llvmpipe|softpipe|software|basic render/i.test(gpu);
  const warn = soft ? 'This browser is drawing without the graphics card (software rendering): these frame rates say little about the device. Turn on hardware acceleration in the browser settings and run the benchmark again.' : '';
  const text = [info, ...(warn ? [warn] : []), head.join(' | '), ...rows.map((r) => r.join(' | '))].join('\n');
  const d = document.createElement('div');
  d.style.cssText = 'position:fixed;inset:0;z-index:100000;display:flex;align-items:center;justify-content:center;background:rgba(3,6,9,0.78);'
    + 'font:14px/1.45 system-ui,sans-serif;color:#dfe9ee;padding:16px;box-sizing:border-box;';
  const card = document.createElement('div');
  card.style.cssText = 'max-width:960px;width:100%;max-height:100%;overflow:auto;background:#0c141b;border:1px solid #2a3a46;border-radius:10px;padding:18px 20px;box-sizing:border-box;';
  const h = document.createElement('h2');
  h.textContent = 'Benchmark results';
  h.style.cssText = 'margin:0 0 6px;font-size:20px;';
  const p = document.createElement('p');
  p.textContent = info;
  p.style.cssText = 'margin:0 0 12px;color:#9fb3bf;font-size:13px;';
  const wrap = document.createElement('div');
  wrap.style.cssText = 'overflow-x:auto;';
  const tb = document.createElement('table');
  tb.style.cssText = 'border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;';
  const tr = (cells: (string | number)[], th: boolean) => {
    const r = document.createElement('tr');
    cells.forEach((c, i) => {
      const e = document.createElement(th ? 'th' : 'td');
      e.textContent = String(c);
      e.style.cssText = `padding:5px 8px;border-bottom:1px solid #22313b;text-align:${i ? 'right' : 'left'};white-space:nowrap;${th ? 'color:#9fb3bf;font-weight:600;' : ''}`;
      r.appendChild(e);
    });
    tb.appendChild(r);
  };
  tr(head, true);
  for (const r of rows) tr(r, false);
  wrap.appendChild(tb);
  const bar = document.createElement('div');
  bar.style.cssText = 'display:flex;gap:10px;margin-top:14px;flex-wrap:wrap;';
  const btn = (label: string, f: () => void) => {
    const b = document.createElement('button');
    b.textContent = label;
    b.style.cssText = 'padding:8px 14px;border-radius:6px;border:1px solid #3a5260;background:#15222c;color:#dfe9ee;font:600 14px system-ui,sans-serif;cursor:pointer;';
    b.onclick = f;
    bar.appendChild(b);
    return b;
  };
  const copy = btn('Copy results', () => {
    void navigator.clipboard?.writeText(text).then(() => { copy.textContent = 'Copied'; }, () => { copy.textContent = 'Copy failed'; });
  });
  btn('Run again', () => { save([]); location.replace(benchUrl(0, new URLSearchParams(location.search))); });
  btn('Close', () => d.remove());
  card.append(h, p);
  if (warn) {
    const w = document.createElement('p');
    w.textContent = warn;
    w.style.cssText = 'margin:0 0 12px;padding:8px 10px;border-radius:6px;background:#3a2a12;color:#ffd79a;font-size:13px;';
    card.append(w);
  }
  card.append(wrap, bar);
  d.appendChild(card);
  document.body.appendChild(d);
  (window as unknown as { __bench?: string }).__bench = text;
}
