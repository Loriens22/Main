import * as THREE from 'three';
import type { Dive } from './dive';
import type { Animal } from './minds';
import { voice } from './voice';
/** The boat's camera. A photograph is a real one: the picture as it is on the screen, without the instruments, made small and kept */
export interface Photo { u: string; t: string; s: string; }
export const PAGES = 24; const _a = new THREE.Vector3(), _b = new THREE.Vector3(), W = 416, H = 234;
/** who is in the picture, the largest first */
export function subjects(d: Dive, far = 1e9) { const E = d.h.e, c = E.cam, o = E.camW, L: { a: Animal; k: number }[] = []; for (const a of d.fauna.live) { if (!a.b || a.st === 'hide' || a.b.root.visible === false) continue; const big = !!a.sp.giant, at = a.mid(_a), dist = at.distanceTo(o); if (dist > Math.min(far + (big ? a.r : 0), big ? Math.min(a.sp.giant! * .7, 330) + a.r * .5 : 60 + 26 * a.sp.len * a.k)) continue; const p = at.clone().sub(E.shift).project(c), r = a.sp.len * a.k * .5 / dist / Math.tan(c.fov * Math.PI / 360); if (p.z > 1 || p.z < -1 && !big) continue; const m = big ? .95 : .92 + r * .6; if (_a.copy(at).sub(o).dot(c.getWorldDirection(new THREE.Vector3())) < 0 && !big) continue; if (Math.abs(p.x) > m || Math.abs(p.y) > m || r < .012) continue; if (!big && a.seen === false) continue; if (big) { const v = _b.copy(at).sub(o).normalize(), q = d.view.realm.ray(o.x, o.y, o.z, v.x, v.y, v.z, Math.max(1, dist - a.r)); if (q >= 0) continue; } L.push({ a, k: r }); } return L.sort((x, y) => y.k - x.k); }
/** is that point in the picture */
export const framed = (d: Dive, p: THREE.Vector3, far: number) => { const c = d.h.e.cam; if (p.distanceTo(d.h.e.camW) > far) return false; if (_a.copy(p).sub(d.h.e.camW).dot(c.getWorldDirection(new THREE.Vector3())) < 0) return false; _a.copy(p).sub(d.h.e.shift).project(c); return Math.abs(_a.x) < .85 && Math.abs(_a.y) < .85; };
const words = ['no', 'one other', 'two others', 'three others', 'four others', 'five others', 'six others', 'seven others', 'eight others', 'nine others', 'ten others'];
export function snap(d: Dive) {
  const L = subjects(d), S = [...new Set(L.map(q => q.a.sp.name))], R = d.view.realm as any, c = d.craft.p, zone = R.zones?.[R.zoneAt ? R.zoneAt(c.x, c.y, c.z) : d.zone]?.name || ({ mars: 'Somewhere in the house', jupiter: 'Open sky', lyravia: 'Somewhere under the forest' } as Record<string, string>)[d.w.id] || 'Open water'; const t = !S.length ? zone : S.length === 1 ? (L.length > 2 && !L[0].a.sp.giant ? `${S[0]}, ${L.length} of them` : S[0]) : S.length === 2 ? `${S[0]} and ${S[1]}` : `${S[0]}, ${S[1]} and ${words[S.length - 2] || 'a crowd'}`; const s = `${zone}, ${d.say_(d.depth)}`;
  voice.play('shutter'); d.hud.blinkWhite();
  d.h.e.after = () => { try { const src = d.h.e.canvas, c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d')!, k = Math.max(W / src.width, H / src.height), w = src.width * k, h = src.height * k; g.imageSmoothingQuality = 'high'; g.drawImage(src, (W - w) / 2, (H - h) / 2, w, h); const u = c.toDataURL('image/jpeg', .74); d.s.album.push({ u, t, s }); while (d.s.album.length > PAGES) d.s.album.shift(); d.hud.print(u, t, s); d.jobs.shot(L.map(q => q.a)); d.h.save(); } catch (e) { console.warn('photograph', e); } };
}
