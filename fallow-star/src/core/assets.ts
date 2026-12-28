import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'meshoptimizer';
import { G, profile, settings } from './globals'; import { packed, unbr } from './unbr';
const base = import.meta.env.BASE_URL;
export const gl = new GLTFLoader(); gl.setMeshoptDecoder(MeshoptDecoder as any);
/** a model by its name. The published ones are packed once more (tools/slim.mjs); the first bytes tell */
export async function glb(name: string) {
  const r = await fetch(`${base}models/${name}.glb`); if (!r.ok) throw new Error(`${name}.glb ${r.status}`); let b = await r.arrayBuffer(); if (packed(b)) b = await unbr(b); const h = new Uint8Array(b, 0, 2);
  if (h[0] === 0x1f && h[1] === 0x8b) { if (typeof DecompressionStream !== 'undefined') b = await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); else { const { gunzipSync } = await import('three/examples/jsm/libs/fflate.module.js'); const u = gunzipSync(new Uint8Array(b)); b = u.buffer.slice(u.byteOffset, u.byteOffset + u.byteLength) as ArrayBuffer; } }
  return gl.parseAsync(b, `${base}models/`);
}
const tl = new THREE.TextureLoader();
export const load = { total: 0, done: 0, on: (_: number) => { } };
export const track = <T>(p: Promise<T>) => { load.total++; return p.finally(() => { load.done++; load.on(load.done / load.total); }); };
/** a dropped connection or a busy server must not leave a blank wall: try again after .5, 1.5 and 4 s */
const WAIT = [500, 1500, 4000]; const nap = (ms: number) => new Promise(r => setTimeout(r, ms));
export async function again<T>(f: () => Promise<T>): Promise<T> { for (let i = 0; ; i++) try { return await f(); } catch (e) { if (i >= WAIT.length) throw e; await nap(WAIT[i]); } }
/** a picture that did not come although it was asked for four times (a tunnel, a lift): the game goes on without it and asks again after 10 s, 20 s, 40 s … for as long as ten minutes */
export const later = (missed: number, f: () => void) => { if (missed < 8) setTimeout(f, Math.min(1e4 * 2 ** (missed - 1), 12e4)); };
const sheet = (href: string) => new Promise<void>((ok, no) => { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = href; l.onload = () => ok(); l.onerror = () => { l.remove(); no(new Error('no ' + href)); }; document.head.append(l); });
/** the same for a part of the program. Some browsers remember that a part did not come and never ask for it twice, so it is asked for under another name */
export async function part<T>(f: () => Promise<T>): Promise<T> { let u = ''; for (let i = 0; ; i++) try { return await (u && i % 2 === 0 ? import(/* @vite-ignore */ `${u}?again=${i}`) as Promise<T> : f()); } catch (e) { /* a style sheet that failed is not asked for again by the loader either */ const s = /CSS for (\S+\.css)/.exec(String((e as Error)?.message))?.[1]; if (s) await again(() => sheet(s)).catch(() => 0); u ||= /https?:\/\/[^\s'"?]+\.js/.exec(String((e as Error)?.message))?.[0] || ''; if (i >= 5) throw e; console.warn('a part did not come, asking again', String((e as Error)?.message).slice(0, 160)); await nap(WAIT[i >> 1]); } }
/** the published copy keeps its pictures in a tighter format (tools/slim.mjs says so in a <meta>); only those whose names end like this */
const TIGHT = typeof document !== 'undefined' && document.querySelector('meta[name="pictures"]')?.getAttribute('content') === 'avif', real = (p: string) => TIGHT && /_[ampno]\.webp$/.test(p) ? p.slice(0, -4) + 'avif' : p;
/** an image, decoded; asks for the full version when the small one does not exist */
export const image = (path: string, full = path) => again(() => tl.loadAsync(base + real(path))).catch(e => { console.warn('texture missing', path); if (full === path) throw e; return again(() => tl.loadAsync(base + real(full))); }).then(t => t.image as HTMLImageElement);
/** the same, unpacked away from the main thread, so that nothing stutters when an animal comes round a corner. Browsers that will not do that get it the old way */
async function plate(path: string, full: string): Promise<ImageBitmap | HTMLImageElement> {
  if (typeof createImageBitmap === 'undefined') return image(path, full);
  try { const b = await again(async () => { const r = await fetch(base + real(path)); if (r.status === 404 && full !== path) return null; if (!r.ok) throw new Error(`${path} ${r.status}`); return r.blob(); }); if (!b) { console.warn('texture missing', path); return plate(full, full); } return await createImageBitmap(b, { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }); } catch { return image(path, full); }
}
export const texLo = () => settings.texture === 'auto' ? profile().texLo : settings.texture === 'low';
/** a picture on the shelf: how much room it takes on the graphics card, who is wearing it, and when it was last worn */
interface Plate { t: THREE.Texture; path: string; from: string; bytes: number; on: Promise<void> | null; users: number; held: boolean; at: number; /** how often it was asked for in vain */ missed: number; /** only a stamp-sized copy is at hand */ small?: boolean; born?: number; }
const plates = new Map<string, Plate>();
function hang(p: Plate) { return p.on ||= track(plate(p.from, p.path).then(im => { p.bytes = im.width * im.height * 5.34; show(p, im); shelve(p, im); }, () => later(++p.missed, () => { if (!p.t.image) { p.on = null; hang(p); } }))); }
export function tex(path: string, srgb = false, repeat = true): THREE.Texture {
  const k = path + srgb; const h = plates.get(k); if (h) { if (!h.on) hang(h); return h.t; }
  const from = path.startsWith('tex/') && texLo() && !path.includes('card_') ? path.replace('tex/', 'tex/lo/') : path; const t = new THREE.Texture(), p: Plate = { t, path, from, bytes: 0, on: null, users: 0, held: false, at: 0, missed: 0 }; plates.set(k, p); hang(p);
  if (repeat) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; t.anisotropy = texLo() ? 2 : 8; t.flipY = false; return t;
}
/* once it is on the card the page's own copy is only in the way */
function show(p: Plate, im: ImageBitmap | HTMLImageElement) { p.t.image = im; p.t.needsUpdate = true; const f = () => { (im as ImageBitmap).close?.(); if (p.t.onUpdate === f) p.t.onUpdate = null; }; p.t.onUpdate = f; }
/** Pictures of things nobody has looked at yet (the far rooms of a ship, the other side of a town) would lie unpacked in memory, eighty of them more than half a gigabyte. After a quarter of a minute only a stamp of each is kept; when the thing first comes into sight the stamp is shown and the picture itself follows at once from the browser's own store */
const cold = new Set<Plate>(); let sweeping = 0; const PATIENCE = 15000;
const shelve = (p: Plate, im: ImageBitmap | HTMLImageElement) => { if ((im as ImageBitmap).close && !p.held) { p.born = performance.now(); cold.add(p); sweep(); } };
function sweep() { if (sweeping || !cold.size) return; sweeping = window.setTimeout(async () => { const now = performance.now(); for (const p of [...cold]) { const im = p.t.image as ImageBitmap, up = p.t.onUpdate; if (!up || !im?.width || p.held) { cold.delete(p); continue; } if (now - p.born! < PATIENCE || document.hidden) continue; cold.delete(p); const k = 32 / Math.max(im.width, im.height); if (k > .2) continue; const s = await createImageBitmap(im, { resizeWidth: Math.max(2, Math.round(im.width * k)), resizeHeight: Math.max(2, Math.round(im.height * k)), resizeQuality: 'medium', colorSpaceConversion: 'none', premultiplyAlpha: 'none' }).catch(() => null); if (!s) continue; if (p.t.onUpdate !== up || p.held) { s.close(); continue; } im.close(); p.small = true; p.t.image = s; p.t.needsUpdate = true; p.t.onUpdate = () => { s.close(); p.t.onUpdate = null; void grow(p); }; } sweeping = 0; sweep(); }, 3000); }
/** Pictures worn only by things that are put away go back to the browser's store; the next look at them brings them again */
export function cool(gone: Set<THREE.Material>, here: Set<THREE.Material>) {
  const on = (S: Set<THREE.Material>) => { const T = new Set<THREE.Texture>(); for (const m of S) for (const k in m) { const t = (m as any)[k]; if (t?.isTexture) T.add(t); } return T; }, a = on(gone), b = on(here); let n = 0;
  for (const p of plates.values()) if (a.has(p.t) && !b.has(p.t) && !p.held && p.on && p.bytes && !p.t.onUpdate) { n += p.bytes; p.t.dispose(); const c = document.createElement('canvas'); c.width = c.height = 2; const x = c.getContext('2d')!; x.fillStyle = p.t.colorSpace === THREE.SRGBColorSpace ? '#5a5650' : /_n\.webp/.test(p.path) ? '#8080ff' : '#c0c000'; x.fillRect(0, 0, 2, 2); p.t.image = c; p.t.needsUpdate = true; p.small = true; p.t.onUpdate = () => { p.t.onUpdate = null; void grow(p); }; }
  return n;
}
/** the picture itself in place of its stamp */
function grow(p: Plate): Promise<void> { if (!p.small) return Promise.resolve(); p.small = false; return plate(p.from, p.path).then(im => { p.t.dispose(); show(p, im); shelve(p, im); }, () => later(++p.missed, () => { p.small = true; void grow(p); })); }
/** waits until a picture already asked for has come, or until `ms` have gone by */
export const onShelf = (path: string, srgb: boolean, ms: number) => Promise.race([plates.get(path + srgb)?.on, new Promise<void>(r => setTimeout(r, ms))]);
/** The skins of the great animals would fill any graphics card if every one ever met were kept. Whoever puts one on says so (`wear`, and waits until it is there), and says so again when it comes off (`shed`); above `limit` bytes the ones longest off go back to the shelf */
const of = (stem: string) => [...plates].filter(([k]) => k.startsWith(`tex/${stem}_`) && /^[amn]\.webp/.test(k.slice(stem.length + 5))).map(([, p]) => p);
export async function wear(stem: string) { const L = of(stem); for (const p of L) { p.held = true; p.users++; } await Promise.all(L.map(p => hang(p).then(() => grow(p)))); }
export function shed(stem: string, limit: number) { for (const p of of(stem)) { p.users = Math.max(0, p.users - 1); p.at = performance.now(); } let sum = 0; const free: Plate[] = []; for (const p of plates.values()) if (p.held && p.on) { sum += p.bytes; if (!p.users && p.bytes) free.push(p); } if (sum <= limit) return; free.sort((a, b) => a.at - b.at); for (const p of free) { if (sum <= limit * .85) break; sum -= p.bytes; p.bytes = 0; p.on = null; p.small = false; p.t.onUpdate = null; p.t.dispose(); p.t.image = null; } }
export const skins = () => { let on = 0, n = 0; for (const p of plates.values()) if (p.held && p.on) { on += p.bytes; n++; } return [n, Math.round(on / 1e6)]; };
/** for the tests: what lies unpacked and waits */ export const waiting = () => [...plates.values()].filter(p => p.t.onUpdate || (p.t.image as any)?.width > 40).map(p => [p.path, (p.t.image as any)?.width, !!p.t.onUpdate, !!p.held, !!p.small, Math.round((performance.now() - (p.born || 0)) / 1000), cold.has(p)]);
const mats = new Map<string, THREE.MeshStandardMaterial>();
/** two sets of lamps in one room, each with its own colour and strength: `b` the guide lights, `a` the working lamps. `glow` names the lamp meshes that belong to `b` */
export interface Duo { id: number; a: { value: THREE.Color }; b: { value: THREE.Color }; }
export interface MatOpt { duo?: Duo; /** lamps of set b */ setb?: boolean; bake?: 'ao' | 'vert' | 'lm' | 'none'; lm?: string; group?: { value: number }; side?: THREE.Side; wind?: number; leaf?: boolean; glass?: number; probe?: Probe; /** radius of a cable or rod: it is never drawn thinner than about a pixel, so it cannot break into dots */ wire?: number; }
/** room light for things that move: colour of the lamps around them and which way is up. One per person, one per set of doors. */
export class Probe { static n = 0; key = ++Probe.n; v = { value: new THREE.Vector3() }; up = { value: new THREE.Vector3(0, 1, 0) }; /** 1 in the open, 0 within walls that the lamps outside do not shine through */ out = { value: 1 }; /** the inside of a box: what it reflects goes dark with the light in it */ shut = false; constructor(r = 0, g = r, b = r) { this.v.value.set(r, g, b); } }
const NOTEX = /^(EMIT|GLASS|PLAIN|SCR|CARD|DECAL)/;
/* ---- living faces: aFw is painted in Blender (upper lids above the nose, jaw and lower lip below). uFace = blink, jaw, gaze x, gaze y ---- */
const FACE_VP = `attribute float aFw;uniform vec4 uFace;uniform vec3 uEye;varying vec2 vEy;`;
const FACE_V = `vEy=vec2(uv.x,1.-uv.y);if(aFw>.004){bool up=position.y>1.603;vec3 hc=up?vec3(sign(position.x)*uEye.x,uEye.y,uEye.z):vec3(0.,1.612,-.004);float an=aFw*(up?uFace.x*.80-uFace.w*.35:uFace.y*.115);vec3 q=transformed-hc;float f=-q.z,sa=sin(an),ca=cos(an);transformed=hc+vec3(q.x,q.y*ca-f*sa,-(f*ca+q.y*sa));}`;
const FACE_F = `{float rd=vBk.g,hs=vBk.b;vec3 sk=diffuseColor.rgb;vec3 c1=sk*mix(vec3(1.),vec3(1.05,.80,.76),clamp(rd*2.,0.,1.));c1=mix(c1,uLip*(.62+.5*dot(sk,vec3(.6))/max(dot(uTint,vec3(.6)),.05)),smoothstep(.52,.95,rd)*.82);{vec2 hq=vMapUv*vec2(330.,120.);hq.x+=sin(hq.y*.35)*.8;hq.y+=fract(sin(floor(hq.x)*91.7)*437.5);float hn=fract(sin(dot(floor(hq),vec2(12.9898,78.233)))*43758.5453),hw=max(fwidth(hq.x),fwidth(hq.y));hn=mix(hn,.5,clamp(hw*1.1-.25,0.,1.));float hd=smoothstep(hn-.42,hn+.42,hs*1.32);c1=mix(c1,uHair*(.55+.5*hn)+sk*.05,hd*.94);}if(vBk.r<.012)c1*=.06;diffuseColor.rgb=c1;}`;
const EYE_F = `{vec2 q=vEy-uFace.zw*vec2(1.,1.);float r=length(q),a=atan(q.y,q.x);float ir=.475,fb=sin(a*23.+sin(a*7.)*2.)*.5+.5,f2=sin(a*61.+r*18.)*.5+.5;vec3 w=vec3(.80,.755,.70)*(1.-.32*smoothstep(.55,1.,length(vEy)))*mix(vec3(1.),vec3(.98,.80,.74),smoothstep(.62,1.,abs(vEy.x))*.8);float vn=smoothstep(.965,1.,sin(a*9.+r*9.+sin(r*21.+a*4.)*1.7))*smoothstep(.55,.9,r);w=mix(w,vec3(.62,.25,.20),vn*.32);vec3 ic=mix(uTint*.55,uTint*1.9+.03,fb*.45+f2*.25+.3*smoothstep(.42,.2,r));ic=mix(ic,uTint*1.6+vec3(.08,.045,.01),smoothstep(.27,.19,r)*.55);ic*=1.-.80*smoothstep(ir-.09,ir,r);vec3 c=mix(ic,w,smoothstep(ir-.018,ir+.030,r));c*=smoothstep(.165,.195,r);c*=.55+.45*smoothstep(.62,.10,vEy.y);diffuseColor.rgb=c;}`;
/** a postage stamp, engraved: somebody's profile looking left, forty lines to the inch, and what it cost to send her that far */
function stamp(_k: string) { return inked(768, 896, x => { const W = 768, H = 896; x.fillStyle = '#7d8a66'; x.fillRect(0, 0, W, H); const pale = '#e8e4cc', deep = '#5d6b4c'; x.strokeStyle = pale; x.lineWidth = 7; x.strokeRect(22, 22, W - 44, H - 44); x.lineWidth = 2.5; x.strokeRect(36, 36, W - 72, H - 72);
  /* the medallion */ const cx = W / 2, cy = 410, rx = 268, ry = 318; x.save(); x.beginPath(); x.ellipse(cx, cy, rx, ry, 0, 0, 7); x.fillStyle = deep; x.fill(); x.clip(); x.strokeStyle = 'rgba(233,236,212,.42)'; x.lineWidth = 1.7; for (let y = cy - ry; y < cy + ry; y += 7) { x.beginPath(); for (let i = 0; i <= 40; i++) { const u = cx - rx + i * rx / 20, v = y + 2.2 * Math.sin(i * .5 + y * .02); i ? x.lineTo(u, v) : x.moveTo(u, v); } x.stroke(); }
  /* a head with its hair put up and a peg in it */ const P: [number, number][] = [[-66, 330], [-70, 236], [-84, 196], [-122, 190], [-150, 176], [-152, 150], [-142, 136], [-158, 124], [-150, 106], [-164, 92], [-190, 70], [-184, 52], [-160, 14], [-156, -20], [-166, -44], [-158, -92], [-128, -140], [-70, -176], [6, -186], [40, -178], [62, -214], [110, -232], [152, -206], [160, -158], [134, -122], [150, -70], [146, -6], [118, 52], [92, 92], [90, 140], [112, 200], [176, 236], [240, 268], [262, 340]]; const Q = (m: [number, number][]) => { x.beginPath(); x.moveTo(cx + m[0][0], cy + m[0][1]); for (let i = 1; i < m.length - 1; i++) { const a = m[i], b = m[i + 1]; x.quadraticCurveTo(cx + a[0], cy + a[1], cx + (a[0] + b[0]) / 2, cy + (a[1] + b[1]) / 2); } x.closePath(); }; Q(P); x.fillStyle = pale; x.fill(); x.save(); Q(P); x.clip(); x.strokeStyle = 'rgba(93,107,76,.7)'; x.lineWidth = 2; for (let i = 0; i < 46; i++) { x.beginPath(); x.ellipse(cx + 40, cy - 60, 40 + i * 3.1, 26 + i * 2.7, -.35, -1.9 - i * .010, .9 + i * .012); x.stroke(); } for (let i = 0; i < 34; i++) { x.beginPath(); x.moveTo(cx - 20 + i * 5, cy + 70 + i * 2); x.quadraticCurveTo(cx - 30 + i * 6, cy + 170, cx - 60 + i * 9, cy + 330); x.stroke(); } x.lineWidth = 5; x.strokeStyle = deep; x.beginPath(); x.arc(cx - 122, cy - 4, 15, 3.5, 6.2); x.stroke(); x.beginPath(); x.moveTo(cx - 150, cy + 118); x.quadraticCurveTo(cx - 128, cy + 124, cx - 112, cy + 116); x.stroke(); x.beginPath(); x.ellipse(cx + 22, cy + 6, 17, 26, .15, 0, 7); x.stroke(); x.restore(); x.save(); x.translate(cx + 104, cy - 206); x.rotate(.62); x.fillStyle = deep; x.fillRect(-11, -80, 9, 120); x.fillRect(3, -80, 9, 120); x.fillRect(-13, -28, 27, 7); x.restore(); x.restore(); x.beginPath(); x.ellipse(cx, cy, rx, ry, 0, 0, 7); x.strokeStyle = pale; x.lineWidth = 6; x.stroke(); x.beginPath(); x.ellipse(cx, cy, rx + 13, ry + 13, 0, 0, 7); x.lineWidth = 2; x.stroke();
  x.fillStyle = pale; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = '600 74px "Saira Condensed",sans-serif'; x.fillText('POSTAGE', cx, 800); x.font = '700 92px "Saira Condensed",sans-serif'; for (const [u, v] of [[92, 800], [W - 92, 800]]) x.fillText('6', u, v); for (const [u, v, s] of [[92, 100, 1], [W - 92, 100, -1]] as number[][]) { x.save(); x.translate(u, v); x.scale(s, 1); x.lineWidth = 4; x.strokeStyle = pale; for (let i = 0; i < 5; i++) { x.beginPath(); x.arc(0, 0, 8 + i * 9, .1 * i, 4.9 - .1 * i); x.stroke(); } x.restore(); }
  /* cancelled, once, on the corner */ x.strokeStyle = 'rgba(28,24,22,.72)'; x.lineWidth = 6; for (const q of [150, 118]) { x.beginPath(); x.arc(W - 96, H - 40, q, 0, 7); x.stroke(); } x.save(); x.translate(W - 96, H - 40); x.rotate(-.5); x.fillStyle = 'rgba(28,24,22,.72)'; x.font = '600 44px "Saira Condensed",sans-serif'; x.fillText('6 PM', 0, -20); x.restore(); for (let i = 0; i < 4; i++) { x.beginPath(); for (let k = 0; k < 20; k++) { const u = W - 240 - k * 14, v = H - 120 + i * 26 + 7 * Math.sin(k * .7); k ? x.lineTo(u, v) : x.moveTo(u, v); } x.stroke(); }
}); }
/** a small painted picture. It is painted when it is first shown and its canvas given back as soon as it is on the card: of three hundred plates on ships and doors only a handful are ever seen in one game. Should the card lose it, it is painted again */
export function inked(w: number, h: number, f: (x: CanvasRenderingContext2D) => void, an = 8) {
  const t = new THREE.Texture(); let c: HTMLCanvasElement | null = null; const s = new THREE.Source(null as any); Object.defineProperty(s, 'data', { configurable: true, enumerable: true, get() { if (!c) { c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d')!); } return c; }, set() { } });
  t.source = s; t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = an; t.needsUpdate = true; t.onUpdate = () => { const q = c; c = null; if (q) q.width = q.height = 0; }; return t;
}
export function decal(text: string) { return text[0] === '@' ? stamp(text.slice(1)) : inked(1024, 200, x => plaque(x, text), 4); }
function plaque(x: CanvasRenderingContext2D, text: string) { /* a caret at the end asks for cream paint; the two small vehicles always wear it */ const cream = /\^$/.test(text) || text === 'BADGER' || text === 'COOT'; text = text.replace(/[\^~]$/, ''); x.fillStyle = cream ? '#ece4d0' : '#2c2925'; x.font = '600 150px "Saira Condensed",sans-serif'; x.textBaseline = 'middle'; x.textAlign = 'center'; const w = x.measureText(text).width; x.save(); x.translate(512, 106); x.scale(Math.min(1, 980 / w), 1); x.fillText(text, 0, 0); x.restore(); const d = x.getImageData(0, 0, 1024, 200); for (let i = 3; i < d.data.length; i += 4) { const q = Math.sin(i * 12.9898) * 43758.5453; if (q - Math.floor(q) < .06) d.data[i] *= .35; } x.putImageData(d, 0, 0); }
/** installed by game/screens: creates a live canvas for a display the first time a model uses it */
export const hooks = { screen: null as null | ((n: string) => THREE.Texture | null), /** what has grown (names that begin with LIVE_): installed by the place that needs it */ live: null as null | ((n: string) => THREE.MeshStandardMaterial), /** skins worked out in the picture instead of painted: hulls that are kilometres long (MEGA_), house fronts with rooms behind them (BLD_) */ mega: null as null | ((n: string, o: MatOpt) => THREE.MeshStandardMaterial), bld: null as null | ((n: string, o: MatOpt) => THREE.MeshStandardMaterial), deepen: null as null | ((m: THREE.MeshStandardMaterial) => THREE.MeshStandardMaterial) };
/* ---- shader patch: tint mask, baked light, height fog, dust ---- */
export const FOG_PARS = /*glsl*/`uniform vec3 uFogCol,uFogSun,uSunDir,uOrg;uniform vec4 uFog;uniform vec3 uFogK;uniform float uMist,uIn;varying vec3 vWPos;uniform vec4 uArk;uniform vec4 uArkH;uniform vec3 uArkS;
/* the air of a place that is a ball with an inside: only the part of the way that lies within it is hazy. xyz its middle, w its size (nought: no such place) */
vec4 arkAir(vec3 d,float L){vec3 q=uArk.xyz-cameraPosition;float b=dot(q,d),h=uArk.w*uArk.w-dot(q,q)+b*b;if(h<=0.)return vec4(0.);h=sqrt(h);float s=max(min(b+h,L)-max(b-h,0.),0.);float a=1.-exp(-uArkH.w*s);return vec4(uArkH.rgb+uArkS*pow(max(dot(d,uSunDir),0.),10.),a);}
uniform vec4 uCavI,uCavX,uCavL[6];uniform vec3 uCavH,uCavK;
/* in a hollow with fires in it: thin smoke, and round every flame a ball of light, added up exactly along the way to the thing one looks at. m: does this place lie in the hollow, a: how much the smoke hides */
vec3 cavAir(vec3 d,float L,vec3 wp,out float m,out float a){a=0.;vec2 q=wp.xz+uOrg.xz;vec2 e=min(q-uCavX.xy,uCavX.zw-q);m=uCavI.x*smoothstep(-6.,2.,min(e.x,e.y));if(m<=0.)return vec3(0.);a=(1.-exp(-uCavI.y*L))*m;vec3 g=vec3(0.);for(int i=0;i<6;i++){vec4 l=uCavL[i];if(l.w<=0.)continue;vec3 o=cameraPosition-l.xyz;float b=dot(o,d),h=inversesqrt(max(dot(o,o)-b*b,0.)+.30);g+=l.w*h*(atan((L+b)*h)-atan(b*h));}return uCavH*a+uCavK*g*m;}
vec3 applyFog(vec3 c,vec3 wp){vec3 d=wp-cameraPosition;float L=length(d);d/=max(L,1e-3);if(uArk.w>0.){vec4 a=arkAir(d,L);return mix(c,a.rgb,a.a);}if(uCavI.x>0.){float m,a;vec3 g=cavAir(d,L,wp,m,a);c=c*(1.-a)+g;if(m>.99)return c;L*=1.-m;}float hf=uFog.y;float y0=cameraPosition.y+uOrg.y-uFog.z;float k=hf*d.y*L,A=-hf*max(y0,0.);/* one difference of two exponentials: taken apart they run over from a few kilometres up */float I=abs(k)>1e-3?(exp(A)-exp(min(A-k,60.)))/k:exp(A);float a=1.-exp(-uFog.x*mix(1.,.42,smoothstep(3000.,26000.,cameraPosition.y+uOrg.y))*L*(L/(L+uFogK.z))*I);a=min(a,uFog.w);a=1.-(1.-a)*exp(-uMist*L);float s=pow(max(dot(d,uSunDir),0.),uFogK.x);return mix(c,mix(uFogCol,uFogSun,s*uFogK.y),a);}`;
/** Light in and round AURELIA, settled for every point by itself. Out in space the star shines. In the port and its drum no sunlight gets in, there are only the lamps of the machines. In the city the shell leads the light so that it comes from above everywhere, also on the far side of the wheel, where above is the other way round */
export const ARK_PARS = /*glsl*/`uniform vec4 uArkX,uArkA;uniform vec3 uArkO,uArkD,uArkE,uArkL;uniform float uArkN;uniform vec4 uArkB[2],uArkC[2],uArkU[2];uniform vec3 uArkF[2],uArkM;/* rooms with their lamps on. B: middle of the floor, seen from the middle of the city, and half length (a round one: below nought); C: half width, height, -, strength; U: upwards; F: along */
float arkRoom(vec3 p){float k=0.;for(int i=0;i<2;i++){vec4 b=uArkB[i],c=uArkC[i];if(c.w<=0.)continue;vec3 e=p-b.xyz;float x=dot(e,uArkF[i]),h=dot(e,uArkU[i].xyz)-c.y*.5,y=dot(e,cross(uArkF[i],uArkU[i].xyz));vec3 q=b.w<0.?vec3(length(vec2(x,y))+b.w,0.,abs(h)-c.y*.5):vec3(abs(x)-b.w,abs(y)-c.x,abs(h)-c.y*.5);float d=length(max(q,vec3(0.)));k=max(k,c.w*exp(-d*d*.055));}return k;}
vec4 arkZone(out vec3 o){vec3 p=vWPos-uArk.xyz;float y=dot(p,uArkX.xyz);o=p-y*uArkX.xyz;float r=length(o);o=r>60.?o/r:uArkO;float q=smoothstep(4296.,4304.,y)*(1.-smoothstep(188.,200.,r))*(1.-smoothstep(4925.,4985.,y));float dr=smoothstep(3930.,3990.,y)*(1.-smoothstep(4300.,4304.,y))*(1.-smoothstep(146.,160.,r));q=max(q,dr);float c=(1.-q)*(1.-smoothstep(4978.,4986.,length(p)));return vec4(c,q,1.-c-q,dr);}
/* under the roof of a hollow (uCavF.w>0): x how much of the sky gets there, y how much light of the fires. What knows better says so in gCav */
uniform float uTime;uniform sampler2D uCavT;uniform vec4 uCavB,uCavF;vec2 gCav=vec2(-1.);
vec2 cavAt(){if(uCavF.w<=0.||uArk.w>0.)return vec2(1.,0.);if(gCav.x>=0.)return gCav;vec3 p=vWPos+uOrg;vec2 u=(p.xz-uCavB.xy)*uCavB.zw;if(u.x<0.||u.y<0.||u.x>1.||u.y>1.)return vec2(1.,0.);vec3 t=textureLod(uCavT,u,0.).rgb;float k=t.b<=0.?0.:1.-smoothstep(-.4,.8,p.y-(t.b*63.75-uCavF.w));return vec2(mix(1.,t.r*t.r,k),t.g*t.g*k);}
/* how much reaches a place is known from the map; from which side it comes, the nearest flames say. It is never quite still */
float cavFlick(){vec3 p=vWPos+uOrg;return .90+.10*sin(uTime*7.3+p.x*.21+p.z*.17)*sin(uTime*3.1+p.x*.09-p.z*.13)+.05*sin(uTime*17.+p.z*.3);}
vec3 cavFire(vec3 n,float f){if(f<=0.)return vec3(0.);vec3 m=vec3(0.);float s=0.;for(int i=0;i<6;i++){vec4 l=uCavL[i];vec3 e=l.xyz-vWPos;float r=dot(e,e)+3.,k=l.w/r;s+=k;m+=e*k*inversesqrt(r);}float ml=length(m),a=ml/max(s,1e-6)*clamp(s*60.,0.,1.);return uCavF.rgb*f*cavFlick()*mix(1.,.34+1.36*pow(clamp(dot(n,m/max(ml,1e-6))*.62+.38,0.,1.),1.5),a);}
/* and flames are seen again in whatever shines */
vec3 cavShine(vec3 n,vec3 v,float ro){if(uCavF.w<=0.||uArk.w>0.)return vec3(0.);float f=cavAt().y;if(f<=0.)return vec3(0.);vec3 r=inverseTransformDirection(reflect(-v,n),viewMatrix);float al=max(ro*ro,.03),h=min(.5/(al*al),240.),s=1e-6,t=0.;for(int i=0;i<6;i++){vec4 l=uCavL[i];vec3 e=l.xyz-vWPos;float q=dot(e,e)+3.,k=l.w/q;s+=k;t+=k*exp(h*(dot(r,e*inversesqrt(q))-1.));}return uCavF.rgb*f*.5*h*t/s*clamp(s*60.,0.,1.)*cavFlick();}
void arkSun(inout IncidentLight d){if(uArk.w<=0.){if(uCavF.w>0.)d.color*=smoothstep(.10,.62,cavAt().x);return;}vec3 o;vec4 z=arkZone(o);if(z.x+z.w>z.z+.5*z.y){vec3 k=uArkX.xyz;float c=dot(uArkO,o),s=dot(k,cross(uArkO,o));vec3 v=uArkD;v=v*c+cross(k,v)*s+k*dot(k,v)*(1.-c);d.direction=normalize((viewMatrix*vec4(v,0.)).xyz);d.visible=uArkX.w>.5&&c>.9;d.color*=uArkL*z.x;}else{d.direction=normalize((viewMatrix*vec4(uArkE,0.)).xyz);d.visible=uArkX.w<.5;d.color*=z.z;}}
void arkSky(vec3 n,float out_,inout vec3 irr,inout vec3 rad){if(uArk.w<=0.){if(uCavF.w>0.){vec2 c=cavAt();vec3 f=cavFire(inverseTransformDirection(n,viewMatrix),c.y)*out_;c.x=mix(1.,c.x,out_);irr=irr*c.x+f*3.14159;rad=rad*c.x+f*.55;}return;}vec3 o;vec4 z=arkZone(o);vec3 p=vWPos-uArk.xyz;float y=dot(p,uArkX.xyz);vec3 w=inverseTransformDirection(n,viewMatrix);float u=.5-.5*dot(w,o);vec3 sky=uArkA.rgb*mix(vec3(.60,.57,.52),vec3(1.),smoothstep(0.,1.,u));vec3 lamp=vec3(.115,.140,.160)*(.55+.45*abs(w.x+w.y*.4));/* down in the streets by night: what falls out of windows and doors */ float rr=length(p-y*uArkX.xyz),hs=abs(y)<290.&&rr>4300.?4600.-rr:4382.-length(p);sky+=uArkN*vec3(1.,.76,.50)*exp(-max(hs,0.)/6.5)*(.55+.45*(1.-abs(2.*u-1.)))*step(-4.,hs);if(uArkC[0].w+uArkC[1].w>0.)sky+=arkRoom(p)*vec3(1.,.95,.87)*(.62+.38*u);irr=mix(irr,irr*z.z+3.14159*(sky*z.x+(lamp+sky*z.w*.25)*z.y),out_);rad=mix(rad,rad*z.z+z.x*mix(sky,rad,uArkA.w)+z.y*(lamp*.9+sky*z.w*.3),out_);}
`;
{ const B = THREE.ShaderChunk, a = 'getDirectionalLightInfo( directionalLight, directLight );'; if (!B.lights_fragment_begin.includes(a) || !B.lights_fragment_maps.includes('radiance += iblRadiance;')) console.warn('sun loop changed'); B.lights_fragment_begin = B.lights_fragment_begin.replace(a, a + '\n#ifdef ARK\narkSun( directLight );\n#endif\n'); B.lights_fragment_maps += '\n#if defined(ARK) && defined( RE_IndirectDiffuse ) && defined( RE_IndirectSpecular )\narkSky( geometryNormal, ARK, irradiance, radiance );\nradiance += ARK * cavShine( geometryNormal, geometryViewDir, material.roughness );\n#endif\n'; }
const INDOOR = THREE.ShaderChunk.lights_fragment_begin.replace('for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ )', 'for ( int i = 3; i < NUM_POINT_LIGHTS; i ++ )');
/* the same for whoever walks in and out of them: Probe.out says which */ const EITHER = THREE.ShaderChunk.lights_fragment_begin.replace('getPointLightInfo( pointLight, geometryPosition, directLight );', 'getPointLightInfo( pointLight, geometryPosition, directLight ); if ( UNROLLED_LOOP_INDEX < 3 ) directLight.color *= uOut;'); if (!EITHER.includes('uOut') || !INDOOR.includes('i = 3')) console.warn('lamp loop changed');
export function patch(m: THREE.MeshStandardMaterial, o: MatOpt & { tint?: THREE.Color | null; frag?: string; fragPars?: string; vert?: string; vertPars?: string; uniforms?: any; dust?: boolean } = {}) {
  if (o.wire) o = { ...o, vertPars: (o.vertPars || '') + 'uniform float uPx;', vert: (o.vert || '') + `{float wz=-(modelViewMatrix*vec4(transformed,1.)).z*uPx/projectionMatrix[1][1]*.62;transformed+=normalize(objectNormal)*clamp(wz-${o.wire.toFixed(4)},0.,${(o.wire * 3).toFixed(4)});}` };
  const indoor = (o as any).indoor ? 'in' : ''; m.fog = false; const key = [indoor, (o.bake || '') + (o.lm === 'houseext' ? 'x' : ''), o.tint ? 't' : '', o.wind ? 'w' + o.wind : '', o.frag ? o.frag.length + o.fragPars?.length : '', o.vert ? o.vert.length : '', o.dust === false ? 'nd' : '', o.leaf ? 'lf' : '', o.glass || '', (o as any).live || '', o.duo ? 'duo' : '', o.probe ? o.probe.shut ? 'ps' : 'pb' : '', o.wire || ''].join('|');
  m.customProgramCacheKey = () => key; m.userData.within = indoor ? 'in' : o.probe ? 'probe' : '';
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, { uTime: G.uTime, uPx: G.uPx, uWind: G.uWind, uFogCol: G.uFogCol, uFogSun: G.uFogSun, uFog: G.uFog, uFogK: G.uFogK, uMist: G.uMist, uIn: G.uIn, uSunDir: G.uSunDir, uSunCol: G.uSunCol, uDay: G.uDay, uDust: G.uDust, uCurve: G.uCurve, uOrg: G.uOrg, uArk: G.uArk, uArkH: G.uArkH, uArkS: G.uArkS, uArkX: G.uArkX, uArkO: G.uArkO, uArkD: G.uArkD, uArkE: G.uArkE, uArkA: G.uArkA, uArkL: G.uArkL, uArkN: G.uArkN, uArkB: G.uArkB, uArkC: G.uArkC, uArkU: G.uArkU, uArkM: G.uArkM, uArkF: G.uArkF, uCavT: G.uCavT, uCavB: G.uCavB, uCavF: G.uCavF, uCavI: G.uCavI, uCavH: G.uCavH, uCavX: G.uCavX, uCavL: G.uCavL, uCavK: G.uCavK, uTint: { value: o.tint || new THREE.Color(1, 1, 1) }, uGrp: o.group || { value: 1 }, ...(o.duo ? { uDuA: o.duo.a, uDuB: o.duo.b } : {}), ...(o.probe ? { uProbe: o.probe.v, uProbeUp: o.probe.up, uOut: o.probe.out } : {}), ...(o.uniforms || {}) });
    const bk = o.bake || 'none'; if (bk === 'lm') { s.uniforms.lmDay = { value: tex(`lm/${o.lm}_day.webp`, false, false) }; s.uniforms.lmLamp = { value: tex(`lm/${o.lm}_lamp.webp`, false, false) }; }
    const def = `#define BK_${bk.toUpperCase()}\n`;
    s.vertexShader = def + s.vertexShader.replace('#include <common>', `#include <common>\nvarying vec3 vWPos;uniform float uTime,uCurve;uniform vec4 uWind;varying vec3 vWN;
      #if defined(BK_AO)||defined(BK_VERT)
      attribute vec4 aBake;centroid varying vec3 vBk;
      #endif
      #ifdef BK_VERT
      attribute vec4 aBake1;centroid varying vec3 vBk1;
      #endif
      #ifdef BK_LM
      attribute vec2 aLm;varying vec2 vLm;
      #endif
      ${o.vertPars || ''}`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
      #if defined(BK_AO)||defined(BK_VERT)
      vBk=aBake.rgb;
      #endif
      #ifdef BK_VERT
      vBk1=aBake1.rgb;
      #endif
      #ifdef BK_LM
      vLm=aLm;
      #endif
      ${o.wind ? `{vec4 wp0=vec4(0.,0.,0.,1.);
        #ifdef USE_INSTANCING
        wp0=instanceMatrix*wp0;
        #endif
        wp0=modelMatrix*wp0; float hh=transformed.y;float ph=wp0.x*.21+wp0.z*.17;float g=sin(uTime*1.1+ph)*.5+sin(uTime*2.7+ph*2.3)*.25+.35;float w=uWind.z*(.4+uWind.w*g)*${o.wind.toFixed(2)};vec3 wd=vec3(uWind.x,0.,uWind.y);
        #ifdef USE_INSTANCING
        wd=normalize((vec4(wd,0.)*instanceMatrix).xyz+1e-5);
        #endif
        transformed+=wd*w*hh*hh*.12;transformed.xz+=vec2(sin(uTime*7.+position.x*9.+ph),cos(uTime*6.3+position.z*9.+ph))*w*.03*min(hh,1.5);}` : ''}
      ${o.vert || ''}`)
      .replace('#include <project_vertex>', `vec4 mvPosition=vec4(transformed,1.);
      #ifdef USE_BATCHING
      mvPosition=batchingMatrix*mvPosition;
      #endif
      #ifdef USE_INSTANCING
      mvPosition=instanceMatrix*mvPosition;
      #endif
      vec4 wpp=modelMatrix*mvPosition; vWPos=wpp.xyz;
      #ifdef USE_INSTANCING
      vWN=normalize(mat3(modelMatrix)*(mat3(instanceMatrix)*objectNormal));
      #else
      vWN=normalize(mat3(modelMatrix)*objectNormal);
      #endif
      if(uCurve>0.){vec2 dd=wpp.xz-cameraPosition.xz;wpp.y-=dot(dd,dd)*uCurve;}
      mvPosition=viewMatrix*wpp; gl_Position=projectionMatrix*mvPosition;`);
    s.fragmentShader = def + `#define ARK ${indoor ? '0.' : o.probe ? 'uOut' : '1.'}\n` + s.fragmentShader.replace('#include <common>', `#include <common>\n${FOG_PARS}\n${ARK_PARS}\nvarying vec3 vWN;uniform vec3 uTint,uDay,uSunCol;uniform float uGrp,uDust;
      #if defined(BK_AO)||defined(BK_VERT)
      centroid varying vec3 vBk;
      #endif
      #ifdef BK_VERT
      centroid varying vec3 vBk1;
      #endif
      #ifdef BK_LM
      varying vec2 vLm;uniform sampler2D lmDay,lmLamp;
      #endif
      ${o.duo ? 'uniform vec3 uDuA,uDuB;' : ''}${o.probe ? 'uniform vec3 uProbe,uProbeUp;uniform float uOut;' : ''}
      ${o.fragPars || ''}`)
      .replace('#include <map_fragment>', o.tint ? `#ifdef USE_MAP
        vec4 tx=texture2D(map,vMapUv); diffuseColor.rgb*=tx.rgb*mix(vec3(1.),uTint,tx.a);
      #endif` : `#include <map_fragment>`)
      .replace('#include <color_fragment>', `#include <color_fragment>\n${o.frag || ''}
      ${o.dust === false ? '' : `{float dn=smoothstep(.35,.95,vWN.y)*uDust;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.42,.32,.20),dn*.75);}`}`)
      .replace('#include <aomap_fragment>', `#include <aomap_fragment>
      #ifdef BK_AO
        float bkao=vBk.r; reflectedLight.indirectDiffuse*=bkao; reflectedLight.indirectSpecular*=mix(bkao,1.,.25); reflectedLight.directDiffuse*=mix(1.,bkao,.35);
        ${o.probe?.shut ? 'reflectedLight.indirectDiffuse=vec3(0.);reflectedLight.indirectSpecular*=clamp(dot(uProbe,vec3(.75)),0.,1.)*mix(.22,1.,metalnessFactor);' : ''}
        ${o.probe ? '{float pw=.40+.60*pow(clamp(dot(normalize(vWN),uProbeUp)*.5+.5,0.,1.),1.3);reflectedLight.indirectDiffuse+=diffuseColor.rgb*uProbe*pw*bkao;reflectedLight.indirectSpecular+=uProbe*.035*pw*bkao*(1.-roughnessFactor);}' : ''}
        ${(o as any).live === 'face' ? 'reflectedLight.indirectDiffuse*=pow(vec3(max(bkao,.02)),vec3(-.32,.02,.14));' : ''}
      #endif
      #if defined(BK_VERT)||defined(BK_LM)
        #ifdef BK_VERT
        vec3 b0=vBk*vBk*4.,b1=vBk1*vBk1*4.;
        #else
        vec3 b0=texture2D(lmDay,vLm).rgb,b1=texture2D(lmLamp,vLm).rgb;b0*=b0*4.;b1*=b1*4.;
        #endif
        ${o.duo ? 'b0*=uDuB;b1*=uDuA;' : o.lm === 'houseext' ? '' : 'b0=mix(vec3(dot(b0,vec3(.3333))),b0,.5)*2.1;'}
        vec3 bk=${o.duo ? 'b0+b1' : 'b0*uDay+b1*uGrp'}; reflectedLight.indirectDiffuse=bk*material.diffuseColor; /* polished metal shows the room: dim floor below, bright ceiling with its lamps above */ if(material.metalness>.3){vec3 rr=inverseTransformDirection(reflect(-geometryViewDir,normal),viewMatrix);float sh=(1.-roughnessFactor)*smoothstep(.3,.8,material.metalness),st=smoothstep(.62,.96,.5+.5*sin(rr.x*8.+rr.z*5.))*smoothstep(.2,.75,rr.y);reflectedLight.indirectDiffuse*=mix(1.,.55+1.15*smoothstep(-.25,.95,rr.y)+1.5*st,sh);} float so=clamp(dot(b0,vec3(.4))+dot(b1,vec3(.25))${o.duo ? '' : '*uGrp'},0.,1.); reflectedLight.indirectSpecular*=so;
      #endif`)
      .replace('#include <opaque_fragment>', `${o.leaf ? `{vec3 vd=normalize(vWPos-cameraPosition);float tl=.10+.50*pow(clamp(dot(vd,uSunDir)*.5+.5,0.,1.),3.);
#ifdef BK_AO
tl*=.35+.65*vBk.r;
#endif
vec3 su_=uSunCol,da_=uDay;if(uArk.w>0.&&uArkX.w>.5){su_*=uArkL;da_=uArkA.rgb;}outgoingLight+=diffuseColor.rgb*vec3(1.3,1.18,.66)*su_*tl+diffuseColor.rgb*da_*.5;}` : ''}${o.glass ? `{vec3 gv=normalize(cameraPosition-vWPos);float gc=clamp(abs(dot(gv,normalize(vWN))),0.,1.);diffuseColor.a=clamp(${o.glass.toFixed(3)}+.06+.94*pow(1.-gc,5.),0.,1.);/* seen from indoors the pane mirrors the dim room behind you, not the sky */ outgoingLight*=mix(1.,.16,uIn);outgoingLight=max(applyFog(outgoingLight,vWPos)-applyFog(vec3(0.),vWPos),vec3(0.));}` : 'outgoingLight=applyFog(outgoingLight,vWPos);'}if(!(dot(outgoingLight,vec3(1.))<4e3))outgoingLight=vec3(0.);\n#include <opaque_fragment>`);
    /* rooms do not see the lamps outside: those three are always the first in the list and cast no shadows, so they would shine through walls */ if (!indoor && o.probe) s.fragmentShader = s.fragmentShader.replace('#include <lights_fragment_begin>', EITHER); if (indoor) s.fragmentShader = s.fragmentShader.replace('#include <lights_fragment_begin>', INDOOR).replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
/* raw sunlight glancing off a thin bevel is hundreds of times brighter than the room, and a line of that thinner than a dot breaks up into glittering dots: the glint is kept, its excess is not */{vec3 ds=reflectedLight.directSpecular;float dl=max(max(ds.r,ds.g),ds.b);if(dl>1.2)reflectedLight.directSpecular=ds*((1.2+(dl-1.2)/(1.+(dl-1.2)/1.2))/dl);}`);
    if (o.glass) s.fragmentShader = s.fragmentShader.replace('#include <premultiplied_alpha_fragment>', '');
    if ((o as any).live === 'hair') s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_begin>', THREE.ShaderChunk.normal_fragment_begin.replace(/gl_FrontFacing \? 1\.0 : - 1\.0/, '1.0'));
    m.userData.shader = s;
  };
  return m;
}
export const screens = new Map<string, THREE.Texture>();
const blackTex = new THREE.DataTexture(new Uint8Array([4, 8, 9, 255]), 1, 1); blackTex.needsUpdate = true;
export function material(name: string, o: MatOpt = {}): THREE.MeshStandardMaterial {
  if (o.lm) { tex(`lm/${o.lm}_day.webp`, false, false); tex(`lm/${o.lm}_lamp.webp`, false, false); }
  const key = name + '|' + (o.bake || '') + '|' + (o.lm || '') + '|' + (o.group ? (o.group as any).id ||= Math.random() : '') + '|' + (o.wind || '') + (o.probe ? '|p' + o.probe.key : '') + (o.duo ? '|d' + o.duo.id + (o.setb ? 'b' : '') : '') + (o.wire ? '|r' + o.wire : '') + ((o as any).indoor ? '|in' : ''); let m = mats.get(key); if (m) return m;
  const p = name.split('_'), c = (h: string) => new THREE.Color('#' + h.slice(0, 6));
  if (name.startsWith('LIVE') && hooks.live) m = hooks.live(name);
  else if (/^(MEGA|SOLA)_/.test(name) && hooks.mega) m = hooks.mega(name, o); else if (name.startsWith('BLD') && hooks.bld) m = hooks.bld(name, o);
  else if (name.startsWith('EMIT')) { m = new THREE.MeshStandardMaterial({ color: 0x000000, emissive: c(p[1]), emissiveIntensity: +(p[2] || 4), roughness: 1 }); patch(m, { group: o.group, dust: false, frag: '', }); if (o.group) { m.userData.e0 = m.emissiveIntensity; m.userData.grp = o.group; } if (o.duo) { m.userData.e0 = m.emissiveIntensity; m.userData.c0 = m.emissive.clone(); m.userData.duo = o.duo; m.userData.setb = !!o.setb; } }
  else if (name.startsWith('GLASS')) { if (p[1] === 'water') { m = new THREE.MeshPhysicalMaterial({ color: 0x223330, roughness: .04, metalness: 0, transparent: true, opacity: .8, envMapIntensity: 1.4, side: THREE.DoubleSide, depthWrite: false }); patch(m, { dust: false }); } else { m = new THREE.MeshStandardMaterial({ color: 0x050707, roughness: .05, metalness: 0, transparent: true, premultipliedAlpha: true, envMapIntensity: 1.25, side: THREE.DoubleSide, depthWrite: false }); patch(m, { dust: false, glass: p[1] === 'dark' ? .5 : .02 }); } }
  else if (name.startsWith('PLAIN')) { m = new THREE.MeshStandardMaterial({ color: c(p[1]), roughness: +(p[2] ?? .5), metalness: +(p[3] ?? 0) }); if (p[4] === 'leaf') m.side = THREE.DoubleSide; patch(m, { ...o, leaf: !!o.wind || p[4] === 'leaf', ...(p[4] === 'live' || p[4] === 'leaf' ? { dust: false } : {}) }); }
  else if (name.startsWith('DECAL')) { m = new THREE.MeshStandardMaterial({ map: decal(name.slice(6)), transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, roughness: .7 }); patch(m, { dust: false, indoor: (o as any).indoor } as any); }
  else if (name.startsWith('SCR')) { if (!screens.has(name)) { const t = hooks.screen?.(name); if (t) screens.set(name, t); } const o = { color: 0x050709, /* coated glass: glare spreads instead of blinding */ roughness: .46, envMapIntensity: .1, emissive: 0xffffff, emissiveIntensity: 1.5, emissiveMap: screens.get(name) || blackTex }; m = /^SCR_pod/.test(name) ? /* these have to be read in full sun: next to no reflection */ new THREE.MeshPhysicalMaterial({ ...o, roughness: .34, specularIntensity: .16 }) : new THREE.MeshStandardMaterial(o); m.name = name; patch(m, { dust: false, indoor: true } as any); }
  else if (/^(FACE|EYE|HAIR)_/.test(name)) {
    const face = { value: new THREE.Vector4() }, eye = { value: new THREE.Vector3(.0315, 1.6345, -.0765) }, u: any = { uFace: face, uEye: eye }, L: any = { ...o, bake: 'ao', dust: false, vertPars: FACE_VP, vert: FACE_V, uniforms: u };
    if (p[0] === 'FACE') { u.uLip = { value: p[2] === 'e8c0a8' ? /* fingernails: a little lighter than the hand they are on */ c(p[1]).lerp(c(p[2]), .24) : c(p[2]) }; u.uHair = { value: c(p[3]) }; m = new THREE.MeshStandardMaterial({ map: tex('tex/skin_a.webp', true), normalMap: tex('tex/skin_n.webp'), roughnessMap: tex('tex/skin_o.webp'), roughness: .92, metalness: 0 }); m.normalScale.set(.55, .55); patch(m, { ...L, live: 'face', tint: c(p[1]), fragPars: 'uniform vec3 uLip,uHair;varying vec2 vEy;', frag: FACE_F } as any); }
    else if (p[0] === 'EYE') { m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .045, metalness: 0, envMapIntensity: .8 }); patch(m, { ...L, live: 'eye', tint: c(p[1]), fragPars: 'uniform vec4 uFace;varying vec2 vEy;', frag: EYE_F } as any); }
    else { m = new THREE.MeshStandardMaterial({ map: tex('tex/card_hair.webp', true, false), color: c(p[1]), alphaTest: .5, side: THREE.DoubleSide, roughness: .52, metalness: 0 }); patch(m, { ...L, live: 'hair' } as any); }
    m.userData.face = face; m.userData.eye = eye;
  }
  else if (name.startsWith('CARD')) { m = new THREE.MeshStandardMaterial({ map: tex(`tex/card_${p[1]}.webp`, true, false), alphaTest: .42, side: THREE.DoubleSide, roughness: .8 }); patch(m, { ...o, dust: false, wind: o.wind || .25, leaf: true }); }
  else {
    const [b, t] = name.split('#'); m = new THREE.MeshStandardMaterial({ map: tex(`tex/${b}_a.webp`, true), normalMap: tex(`tex/${b}_n.webp`), roughnessMap: tex(`tex/${b}_o.webp`), roughness: 1, metalness: 1 }); m.metalnessMap = m.roughnessMap; m.normalScale.set(1, 1);
    if (b === 'console') { m.emissiveMap = tex('tex/console_e.webp', true); m.emissive.set(0xffffff); m.emissiveIntensity = 1.6; }
    if (['corn', 'drygrass', 'corrugated'].includes(b)) m.side = THREE.DoubleSide;
    patch(m, { ...o, tint: t ? c(t) : null, leaf: b === 'corn' || b === 'drygrass' && !!o.wind });
  }
  m.name = name; mats.set(key, m); return m;
}
export function setScreen(name: string, t: THREE.Texture) { screens.set(name, t); mats.forEach(m => { if (m.name === name) { m.emissiveMap = t; m.needsUpdate = true; } }); }
const models = new Map<string, Promise<THREE.Group>>();
export interface Model { root: THREE.Group; nodes: Record<string, THREE.Object3D>; cols: THREE.Mesh[]; groups: Record<string, { value: number }>; /** collision shape of each moving part, by the part's name */ shapes: Record<string, THREE.Mesh>; /** where the collision meshes hang, if not under `root` */ home?: THREE.Object3D; }
/** How much of a picture laid on from three sides comes from which side: a vec3 `b` for the normal `n`. On rocks with big flat faces the smooth normals point elsewhere than the faces do, and a picture chosen by them is drawn out into streaks, so near by the face itself has most of the say. */
export const TRIW = (pow = 5) => `b=normalize(cross(dFdx(vWPos),dFdy(vWPos))+1e-12);b=pow(abs(normalize(mix(n,b*sign(dot(b,n)+1e-6),.75*smoothstep(170.,60.,length(vWPos-cameraPosition))))),vec3(${pow}.));b/=b.x+b.y+b.z;`;
/** An array nobody will read again. The graphics card has its copy, and a lost card means a new page anyway */
const spent = (a: any) => new a.constructor(0), gone = function (this: any) { this.array = spent(this.array); };
/** Fixed things (walls, decks, machines) need not lie in memory twice: as soon as the graphics card has a mesh, the page's own copy goes. Only for what nobody measures, bends or clones afterwards. `cols`: collision meshes that are already built into the tree of their place */
export function letGo(root: THREE.Object3D, cols: THREE.Mesh[] = []) {
  const skip = new Set(cols), of = (g: THREE.BufferGeometry) => ([...Object.values(g.attributes), g.index] as any[]).filter(Boolean).map(a => a.isInterleavedBufferAttribute ? a.data : a), ripe = new Set<THREE.BufferGeometry>(), kept = new Set<any>();
  root.traverse(o => { const m = o as THREE.Mesh, g = m.geometry; if (!m.isMesh || skip.has(m) || !g?.attributes.position) return; /* the index lists of a whole file lie in one piece, which would stay as long as any of them is needed */ if (g.index && g.index.array.buffer.byteLength > g.index.array.byteLength * 1.2) g.index.array = g.index.array.slice(); if ((m as any).isSkinnedMesh || (m as any).isInstancedMesh || !m.visible || Object.keys(g.morphAttributes).length) of(g).forEach(d => kept.add(d)); else ripe.add(g); });
  for (const g of ripe) { if (g.userData.free) continue; g.userData.free = 1; if (!g.boundingBox) g.computeBoundingBox(); if (!g.boundingSphere) g.computeBoundingSphere(); g.computeBoundingBox = g.computeBoundingSphere = () => { }; for (const d of of(g)) if (d.array && d.usage === THREE.StaticDrawUsage && !d.isInstancedBufferAttribute && !kept.has(d)) d.onUploadCallback = gone; }
  for (const g of ripe) of(g).forEach(d => kept.add(d)); for (const c of cols) for (const d of of(c.geometry)) if (d.array && !kept.has(d)) d.array = spent(d.array);
}
/** The same for whole kits whose pieces are drawn in numbers: shapes in use go as soon as the card has them, shapes nobody took (only altered copies of them are in use) go at once. Collision meshes stay. `whole`: kits of which nothing more will be taken later */
export async function letGoKits(names: string[], roots: THREE.Object3D[], whole = names) {
  const own = new Set<THREE.BufferGeometry>(), used = new Set<THREE.BufferGeometry>(), all = new Set<THREE.BufferGeometry>(), of = (g: THREE.BufferGeometry) => ([...Object.values(g.attributes), g.index] as any[]).filter(Boolean).map(a => a.isInterleavedBufferAttribute ? a.data : a), kept = new Set<any>(); let freed = 0;
  for (const n of names) (await models.get(n))?.traverse(o => { const m = o as THREE.Mesh; if (!m.isMesh) return; let p: THREE.Object3D | null = m, c = (m as any).isSkinnedMesh || Object.keys(m.geometry.morphAttributes).length > 0; while (p) { if (p.name.startsWith('COL')) c = true; p = p.parent; } if (c) of(m.geometry).forEach(d => kept.add(d)); else { own.add(m.geometry); if (whole.includes(n)) all.add(m.geometry); } });
  for (const r of roots) r.traverse(o => { const m = o as THREE.Mesh; if (m.isMesh && (own.has(m.geometry) || m.geometry.userData.cut)) used.add(m.geometry); });
  for (const g of used) { if (g.userData.free) continue; g.userData.free = 1; if (!g.boundingBox) g.computeBoundingBox(); if (!g.boundingSphere) g.computeBoundingSphere(); g.computeBoundingBox = g.computeBoundingSphere = () => { }; if (g.index && g.index.array.buffer.byteLength > g.index.array.byteLength * 1.2) g.index.array = g.index.array.slice(); for (const d of of(g)) if (d.array && d.usage === THREE.StaticDrawUsage && !d.isInstancedBufferAttribute && !kept.has(d)) { d.onUploadCallback = gone; kept.add(d); } }
  for (const g of all) if (!used.has(g)) for (const d of of(g)) if (d.array && !kept.has(d)) { freed += d.array.byteLength; d.array = spent(d.array); }
  return freed;
}
/** loads GLB, binds materials by name, splits collision meshes out */
/** which shapes came out of which file, with their lists under the names they had there: core/attic.ts puts them away and gets them back */
export interface Deed { g: THREE.BufferGeometry; a: [string, THREE.BufferAttribute][]; } export const deeds = new Map<string, Deed[]>();
/** fetches a model without building one of it yet, so that what is built from several is built all at once or not at all */
export function prime(name: string) { if (!models.has(name)) models.set(name, track(again(() => glb(name)).then(g => { const L: Deed[] = []; g.scene.traverse((o: any) => { if (o.isMesh) L.push({ g: o.geometry, a: [...Object.entries(o.geometry.attributes), ...(o.geometry.index ? [['index', o.geometry.index]] : [])] as Deed['a'] }); }); deeds.set(name, L); return g.scene as unknown as THREE.Group; }).catch(e => { models.delete(name); throw e; }))); return models.get(name)!; }
export async function model(name: string, o: { groupOf?: (n: string) => string | null; wind?: (n: string) => number; shadow?: boolean; remap?: (n: string) => string; probe?: (n: string) => Probe | null | undefined; wire?: (n: string, mat: string) => number | undefined; /** parts that outdoor lamps must not reach */ /** rooms that keep the sun out themselves */ casts?: RegExp; indoor?: (n: string) => boolean; /** the two sets of lamps of a room, and which lamp materials are guide lights */ duo?: (n: string) => Duo | null; setb?: (mat: string) => boolean } = {}): Promise<Model> {
  if (!models.has(name)) prime(name);
  const root = (await models.get(name)!).clone(true); const nodes: Record<string, THREE.Object3D> = {}, cols: THREE.Mesh[] = [], groups: Record<string, { value: number }> = {}, shapes: Record<string, THREE.Mesh> = {};
  root.updateMatrixWorld(true);
  root.traverse(n => {
    const nm = n.name.replace(/\.\d+$/, ''); if (!(n.parent && n.parent !== root && n.parent.name && nodes[n.parent.name] && n.name.replace(/_\d+$/, '') === n.parent.name)) nodes[n.name] ||= n; const m = n as THREE.Mesh; if (!m.isMesh) return;
    if (nm.startsWith('COLM_')) { shapes[nm.slice(5)] = m; m.visible = false; return; }
    if (nm.startsWith('COL') || n.parent?.name.startsWith('COL')) { cols.push(m); m.visible = false; return; }
    const own: any = { ...(n.parent?.userData || {}), ...n.userData }; const g = m.geometry;
    if (!g.userData.prep) { g.userData.prep = 1; if (g.attributes.color) { g.setAttribute('aBake', g.attributes.color); g.deleteAttribute('color'); } if (g.attributes.color_1) { g.setAttribute('aBake1', g.attributes.color_1); g.deleteAttribute('color_1'); } if (g.attributes.uv1) { g.setAttribute('aLm', g.attributes.uv1); g.deleteAttribute('uv1'); } }
    if (own.lit && g.attributes.aBake && !g.attributes.aBake1) { g.setAttribute('aBake1', g.attributes.aBake); g.setAttribute('aBake', new THREE.BufferAttribute(new Uint8Array(g.attributes.position.count * 4), 4, true)); } // one light pass: it is the lamps
    const host = (n.parent && (n.parent as any).isGroup && n.parent !== root && n.name.startsWith(n.parent.name)) ? n.parent.name : n.name; const gn = o.groupOf?.(host); const grp = gn ? (groups[gn] ||= { value: 1 }) : undefined;
    const bake = own.lm && g.attributes.aLm ? 'lm' : own.lit && g.attributes.aBake1 ? 'vert' : g.attributes.aBake ? 'ao' : 'none'; const s0 = m.material as THREE.Material, src = { name: o.remap ? o.remap(s0.name) : s0.name }; m.material = material(src.name, { bake: NOTEX.test(src.name) && !src.name.startsWith('PLAIN') && !src.name.startsWith('CARD') ? 'none' : bake as any, lm: own.lm, group: grp, wind: o.wind?.(host), wire: o.wire?.(host, src.name), probe: own.lm || own.lit ? undefined : o.probe?.(host) || undefined, indoor: o.indoor?.(host), duo: (o.duo && (own.lm || own.lit || src.name.startsWith('EMIT')) && o.duo(host)) || undefined, setb: o.duo ? o.setb?.(src.name) : undefined } as any);
    m.castShadow = o.shadow !== false && (!/^[RF]_/.test(host) || !!o.casts?.test(host)) && !src.name.startsWith('GLASS') && !src.name.startsWith('DECAL') && !src.name.startsWith('EMIT'); m.receiveShadow = !src.name.startsWith('GLASS'); if (src.name.startsWith('GLASS')) m.renderOrder = 5;
  });
  cols.forEach(c => { c.updateWorldMatrix(true, false); });
  return { root, nodes, cols, groups, shapes };
}
