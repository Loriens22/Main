import { groundArrays } from './core/terrain';
import './ui/style.css';
import * as THREE from 'three';
import { Engine } from './core/engine';
import { passes } from './core/warm';
import { Game } from './game/game';
import { UI } from './game/ui';
import { Story } from './game/story';
import { installScreens } from './game/screens';
import { intro, endIntro } from './game/intro';
import { audio } from './core/audio';
import { loadSettings, settings } from './core/globals';
import * as M from './world/earthmap';
import * as sim from './space/sim';
import { body } from './space/bodies';
loadSettings(); const q = new URLSearchParams(location.search); if (q.get('q')) settings.quality = q.get('q') as any;
const ui = new UI(document.getElementById('ui')!), W = window as any; W.arrived?.(); /* the bench (tests/sound.cjs) weighs every sound */ if (new URLSearchParams(location.search).get('play') === 'test') W.fallowSound = { audio, settings, names: audio.names() };
const boot = async () => {
  let e: Engine; try { e = new Engine(document.getElementById('view') as HTMLCanvasElement); } catch { ui.fail('This browser could not start WebGL 2, which the game needs. Try an up-to-date Chrome, Edge, Firefox or Safari with hardware acceleration on.'); return; }
  installScreens(); const g = new Game(e); g.ui = ui; g.story = new Story(g); ui.attach(g); W.g = g; W.THREE = THREE; W.M = M; W.audio = audio; W.ground = groundArrays; e.near.environmentIntensity = settings.reflections ? 1 : .35; e.canvas.addEventListener('webglcontextlost', ev => { ev.preventDefault(); ui.fail('The graphics driver reset. Reload the page to continue from the autosave.'); });
  let label = 'Harrow End'; const D = THREE.DefaultLoadingManager; let peak = 1; D.onProgress = (_u, n, tot) => { peak = Math.max(peak, tot, 150); ui.load(label, Math.min(.97, n / peak)); };
  const first = e.warm.alone(passes(e.post, g.earth.sky)); await Promise.all(['600 20px "Saira Condensed"', '500 20px "Saira Condensed"', '500 20px "IBM Plex Mono"', '500 40px Cormorant'].map(f => document.fonts.load(f).catch(() => null))); await g.loadEarth(s => { label = s; ui.load(s, .1); }); D.onProgress = () => { };
  const E = g.earth; g.p.enter(E.space, new THREE.Vector3(0, M.height(0, 14) + .05, 14), 0); E.terrain.update(g.p.pos, true); g.p.frozen = true; g.story.start(); g.setFrame('surface', g.b); await first; g.running = true; g.paused = false; g.introT = 0; ui.menu(true); ui.el.menu.classList.add('hide'); e.start();
  const begin = async (k: 'story' | 'creative', to?: string, what = '') => { audio.init(); g.creative = k === 'creative'; ui.menu(false); if (to) { ui.loadAgain(({ 'dive:tarn': 'Under Tarn', 'dive:mars': 'Under Mars', 'dive:jupiter': 'Into Jupiter', 'dive:lyravia': 'Under Lyravia', 'warp:yard': 'High Yard' } as Record<string, string>)[to] || ''); ui.black(1); endIntro(g); g.p.frozen = false; g.input.mode = 'walk'; audio.mood = 'space'; try { await g.jump(to); } catch (x: any) { console.error(x); ui.toast('That jump failed: ' + x.message, 'bad'); } ui.black(0); ui.loaded(); g.input.lock(); ui.goal(({ 'dive:tarn': 'Under Tarn', 'dive:mars': 'Under Mars', 'dive:jupiter': 'Into Jupiter', 'dive:lyravia': 'Under Lyravia', 'warp:yard': 'High Yard' } as Record<string, string>)[to] || '', what); return; } ui.black(1); await new Promise(r => setTimeout(r, 350)); endIntro(g); g.p.frozen = false; const b = E.house.nodes.P_bed.position; g.p.enter(E.space, new THREE.Vector3(b.x + 1.75, b.y + .05, b.z + .3), -1.2); g.input.mode = 'walk'; audio.mood = 'earth'; g.input.lock(); await new Promise(r => setTimeout(r, 450)); const t0 = performance.now(), f = () => { const t = 1 - (performance.now() - t0) / 900; ui.black(Math.max(0, t)); if (t > 0) requestAnimationFrame(f); }; f(); const o = g.story.objective(); ui.goal(o.t, o.d); if (g.creative) setTimeout(() => ui.open('creative'), 900); };
  ui.onPlay = (k, to, what) => { begin(k, to, what); }; ui.onLoad = async o => { ui.loadAgain('Restoring'); try { endIntro(g); await g.restore(o); ui.menu(false); g.input.mode = 'walk'; audio.mood = 'space'; } catch (x: any) { console.error(x); ui.fail('That save could not be restored: ' + x.message); return; } ui.black(0); ui.loaded(); const w = g.story.objective(); ui.goal(w.t, w.d); };
  await new Promise(r => setTimeout(r, 200)); await g.curtain(); ui.loaded(); W.ready = true;
  const rs = sessionStorage.getItem('fallow.resume'); if (rs) { sessionStorage.removeItem('fallow.resume'); await intro(g, true); ui.loadSlot(rs); setTimeout(() => W.playing = true, 1500); return; }
  if (q.has('play')) { ui.el.menu.classList.remove('hide'); await intro(g, true); await begin(q.get('play') === 'creative' ? 'creative' : 'story'); if (q.get('play') === 'test') { ui.panel && ui.close(); W.dev = { ...sim, body, settings }; } W.playing = true; return; }
  await intro(g, q.has('nointro')); ui.el.menu.classList.remove('hide');
};
boot().catch(e => { console.error(e); ui.fail('Something failed while loading: ' + e.message); });
