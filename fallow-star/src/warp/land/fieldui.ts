import { UI, h } from '../../game/ui';
import { audio } from '../../core/audio';
import { voice } from '../../deep/voice';
import { SHEETS, SHEET, HAZ, type Sheet } from './notes';
import { ARG } from './cry';
import type { Ranger } from './ranger';
/** The field notebook: record sheets, pictures and songs. Opens in the wild with one key, and from the mission desk and the ship's computer */
const P = UI.prototype as any; let pick = 'bloomback', shot = -1;
const pc = (k: number) => Math.round(k * 100) + ' %';
const when = (t: number) => new Date(t).toLocaleDateString(undefined, { day: 'numeric', month: 'short' });
P.p_field = function (this: any) {
  const u = this, g = u.g, R: Ranger = g.wild, st = R.st, world = g.b.sys === 'asterion' && SHEETS.some(q => q.world === g.b.id) ? g.b.id : 'lyravia'; const all = SHEETS.filter(q => q.world === world), G: Record<string, (q: Sheet) => boolean> = { animals: q => q.group === 'animal', plants: q => q.group === 'plant', land: q => q.group === 'place' || q.group === 'sky' }; if (!G[u.tab] && u.tab !== 'pictures') u.tab = 'animals'; const tabs = [['animals', 'Animals'], ['plants', 'Plants'], ['land', 'Ground and sky'], ['pictures', `Pictures, ${st.shots.length}`]].filter(([k]) => k === 'pictures' || all.some(G[k])) as [string, string][];
  if (u.tab === 'pictures') {
    if (!st.shots.length) { u.sheet('Field notebook', [h('p', '', 'No pictures yet. Outside, use the camera on whatever deserves it. Sixteen fit in the book, and the oldest makes room.')], '', tabs); return; } if (shot >= 0 && st.shots[shot]) { const q = st.shots[shot]; u.sheet('Field notebook', [h('figure', 'pic', [h('img', '', [], { src: q.u, alt: q.t }), h('figcaption', '', [h('b', '', q.t), q.s])]), h('div', 'bs', [u.bt('All pictures', () => { shot = -1; u.draw(); }), u.bt('Throw it away', () => { st.shots.splice(shot, 1); shot = -1; u.draw(); })])], '', tabs); return; }
    u.sheet('Field notebook', [h('div', 'pics', st.shots.map((q, i) => h('button', '', [h('img', '', [], { src: q.u, alt: q.t }), h('span', '', q.t)], { onclick: () => { shot = i; audio.play('ui', .5); u.draw(); } })))], '', tabs); return;
  }
  const L = all.filter(G[u.tab]); if (!L.some(q => q.id === pick)) pick = L[0].id; const q = SHEET[pick], k = st.k[q.id], open = (s: Sheet) => { const c = st.k[s.id]; return !!c && !!(c.s || c.pics || Object.keys(c.d).length); }, is = open(q), pic = [...st.shots].reverse().find(s => s.id === q.id), sc = !!k?.s;
  const right = !is ? [h('h4', '', 'Nothing written yet'), h('p', '', q.group === 'animal' ? 'Find it, keep still and watch it, or point the scanner at it.' : 'Point the scanner at it.'), u.row('Reference', q.ref), u.row('Look for it', q.niche)] : [
    pic ? h('figure', 'pic sm', [h('img', '', [], { src: pic.u, alt: pic.t })]) : null, h('h4', '', q.name), u.row('Reference', q.ref), q.sci ? u.row('Scientific name', sc ? q.sci : 'Scan it first') : null, q.mass ? u.row('Estimated mass', sc ? q.mass : 'Scan it first') : null, u.row('Where', q.niche), u.row('Hazard', HAZ[q.hazard], q.hazard > 1 ? 'bad' : undefined), q.guard ? u.row('Defence', k && ['warn', 'shove', 'lash', 'spray', 'run'].some(d => k.d[d]) || sc ? q.guard : 'Not seen yet') : null, u.row('Confidence', `${pc(R.sure(q))}, speculative`),
    ...(sc ? q.text : ['A scan will say more.']).map((t, i) => h('p', '', t, i ? undefined : { style: 'margin-top:12px' })),
    ...(q.does ? [h('h4', '', `Seen doing, ${Object.keys(k!.d).filter(d => q.does![d]).length} of ${Object.keys(q.does).length}`), ...Object.entries(q.does).map(([d, [a, t]]) => h('div', 'obs' + (k!.d[d] ? '' : ' no'), k!.d[d] ? [h('b', '', a), h('span', '', t), h('i', '', when(k!.d[d]))] : [h('b', '', 'Not seen yet')]))] : []),
    k!.fed ? u.row('Fed from the hand', k!.fed === 1 ? 'Once' : k!.fed + ' times') : null, k!.song ? h('div', 'bs', [u.bt('Play the recorded song', () => sing(k!.song!), { c: 'pri', s: 'Three voices, recorded in the field' })]) : null, h('p', 'fine', 'Every living thing in this book is invented. The confidence is that of the notebook, not of science.')];
  u.sheet('Field notebook', [h('div', 'sp', [h('div', 'ls', L.map(s => h('button', s.id === pick ? 'on' : '', [open(s) ? s.name : 'Unrecorded', h('small', '', open(s) ? pc(R.sure(s)) : s.ref)], { onclick: () => { pick = s.id; audio.play('ui', .5); u.draw(); } }))), h('div', '', right)])], '', tabs);
};
/** the recording: the low voice, then the fifth, then the octave on top */
function sing(f: number[]) { if (!audio.ready) return; f.forEach((q, i) => setTimeout(() => { ARG.f = q; voice.play('ly_song', .9); }, i * 900)); setTimeout(() => f.forEach(q => { ARG.f = q; voice.play('ly_song', .6); }), 3600); }
/** open at one sheet, from elsewhere */
export const openSheet = (u: any, id: string) => { const q = SHEET[id]; pick = id; shot = -1; u.tab = q?.group === 'animal' ? 'animals' : q?.group === 'plant' ? 'plants' : 'land'; u.open('field'); };
