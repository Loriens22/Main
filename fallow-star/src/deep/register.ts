import type { Dive } from './dive';
import type { Species } from './species/types';
import { family, firms } from './letters';
import { ONE_M } from './letters_mars';
import { voice } from './voice';
/** The Register: everybody who lives down there, by where they live. A page that is a quarter full pays, and so on until it is full */
const STEPS = [.25, .5, .75, 1], PAY = [60, 120, 200, 500];
export interface Page { z: number; name: string; L: Species[]; }
const memo = new WeakMap<Dive, Page[]>();
export function pagesOf(d: Dive): Page[] { const C = d.census; if (!C) return []; let P = memo.get(d); if (P) return P; const Z = (d.view.realm as any).zones as { name: string }[]; const all = [...new Set(C.list.flatMap(s => s.kin!.homes))].sort((a, b) => a - b); P = all.map(z => ({ z, name: C.names(z) || Z[z]?.name || '', L: C.list.filter(s => s.kin!.homes[0] === z || s.kin!.homes.includes(z)).sort((a, b) => a.tag < b.tag ? -1 : a.tag > b.tag ? 1 : a.len * a.k[1] - b.len * b.k[1]) })).filter(p => p.L.length); memo.set(d, P); return P; }
export const known = (d: Dive, s: Species) => (d.s.guide[s.id] || 0) >= 1;
export const countOf = (d: Dive, p: Page) => p.L.reduce((n, s) => n + (known(d, s) ? 1 : 0), 0);
export const total = (d: Dive) => d.census ? d.census.list.reduce((n, s) => n + (known(d, s) ? 1 : 0), 0) : 0;
/** someone new has been written down: is a page due? */
export function entered(d: Dive, s: Species) { if (!s.kin) return; for (const p of pagesOf(d)) { if (!s.kin.homes.includes(p.z)) continue; const k = countOf(d, p) / p.L.length; let q = d.s.pages[p.z] || 0; while (q < 4 && k >= STEPS[q] - 1e-6) { d.s.parts += PAY[q]; q++; d.s.pages[p.z] = q; voice.play('done'); d.hud.reward(q === 4 ? `${p.name}: everybody` : `${p.name}: ${['a quarter', 'half', 'three quarters'][q - 1]} of the page`, [`${PAY[q - 1]} ${d.w.coin}`, ...(q === 4 ? ['The page is signed'] : [])]); } } }
/** how an animal is spoken of before anybody has looked at it */
export const stranger = (s: Species, d: Dive) => { const m = s.len * s.k[1], z = m < .3 ? 'very small' : m < 1 ? 'small' : m < 3 ? '' : m < 8 ? 'large' : m < 20 ? 'very large' : 'enormous', f = family(s.tag, d); const one = (d.w.id === 'mars' ? ONE_M[s.tag] : '') || ONE[s.tag] || f.replace(/s$/, ''); return `${z ? (/^[aeiou]/.test(z) ? 'An ' : 'A ') + z + ' ' : /^[aeiou]/.test(one) ? 'An ' : 'A '}${one}`; };
const ONE: Record<string, string> = { perch: 'perch', hatchet: 'hatchet fish', box: 'boxfish', coel: 'old fish', flat: 'flatfish', kite: 'flying fish', oar: 'oarfish', squid: 'squid', octo: 'octopus', cuttle: 'cuttlefish', naut: 'nautilus', star: 'starfish', comb: 'comb jelly', cube: 'box jelly', chain: 'string of jelly', bell: 'jellyfish', bellows: 'bellows', fire: 'fire body' };
export const stamps = (d: Dive) => firms(d).filter(f => (d.s.firms[f.name] || 0) >= 3).length;
