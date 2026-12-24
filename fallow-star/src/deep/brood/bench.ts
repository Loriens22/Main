import * as THREE from 'three';
import type { DeepView } from '../deep';
import type { Engine } from '../../core/engine';
import { Body, undulate, beat } from '../beast';
import { read, bad, type Kind } from './kind';
import { make } from './made';
import { useRenderer, wardrobe } from './wear';
import { settings } from '../../core/globals';
/** contact sheets of species for looking them over; test bench only */
export function bench(L: any, e: Engine, v: DeepView) {
  useRenderer(e.r); const at = new THREE.Vector3(0, 5200, 0); L.bad = bad; L.read = read; const A = new Map<string, Body>();
  const pose = (b: Body, t: number) => { b.rest(); undulate(b, 'spine', t, .20); for (const s of ['L', 'R']) { beat(b, 'pec_' + s, t * .8, .3, s === 'L' ? -1 : 1, {}); } for (const c in b.chains) if (/^(tail|dorsal|anal)/.test(c)) undulate(b, c, t - 1.2, .25); };
  L.pose = pose; const grab = (cv: HTMLCanvasElement) => cv;
  L.sheet = async (lines: (string | Kind)[], planName: string, cols = 4, o: any = {}) => {
    let c = document.getElementById('sheet') as HTMLCanvasElement; if (!c) { c = document.createElement('canvas'); c.id = 'sheet'; c.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;z-index:9;background:#000'; document.body.append(c); } c.style.display = 'block'; c.width = innerWidth; c.height = innerHeight; const x = c.getContext('2d')!; const rows = Math.ceil(lines.length / cols), w = c.width / cols, h = c.height / rows; const out: string[] = []; const as = innerWidth / innerHeight;
    for (let i = 0; i < lines.length; i++) { const t0 = performance.now(); const k = typeof lines[i] === 'string' ? read(lines[i] as string, planName, i, o.home || {}) : lines[i] as Kind; const b = await make(k, o.px || 0); (o.pose || pose)(b, o.t ?? 1.1, k); b.root.position.copy(at); const s = b.box.getSize(new THREE.Vector3()), mid = b.box.getCenter(new THREE.Vector3()); const R = Math.max(s.z / (2 * Math.min(1.7, w / h)), s.y / 2, .1 * s.x) * 1.12; b.root.position.sub(mid); v.scene.add(b.root); b.root.updateMatrixWorld(true); const yaw = o.yaw ?? 1.15, el = o.el ?? .12, D = R / Math.tan(e.cam.fov * Math.PI / 360) * (o.z ?? 1.05) + s.x * .5; const cp = new THREE.Vector3(Math.sin(yaw) * Math.cos(el), Math.sin(el), -Math.cos(yaw) * Math.cos(el)).multiplyScalar(D).add(at); const q = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().lookAt(cp, at, new THREE.Vector3(0, 1, 0))); e.shift.set(0, 0, 0); e.setCam(cp, q); e.cam.updateMatrixWorld(); for (let n = 0; n < (o.n ?? 2); n++) { v.studio(at, Math.max(R, .2), cp.clone(), .03); (v as any).lab = 1; e.render(.03); } const cv = e.canvas; const cw = cv.width, ch = cv.height, ta = w / h; let sw = cw, sh = cw / ta; if (sh > ch) { sh = ch; sw = ch * ta; } x.drawImage(grab(cv), (cw - sw) / 2, (ch - sh) / 2, sw, sh, (i % cols) * w, Math.floor(i / cols) * h, w, h); x.fillStyle = '#fff8'; x.font = '12px sans-serif'; x.fillText(k.name, (i % cols) * w + 6, Math.floor(i / cols) * h + 14); b.root.removeFromParent(); b.dispose(); out.push(`${Math.round(performance.now() - t0)}`); }
    v.studio(null); void as; void settings; return out.join(' ') + ' ms; ' + bad.splice(0).join(' | ') + ' skins ' + Math.round(wardrobe.bytes / 1e6) + ' MB'; };
  L.nosheet = () => { const c = document.getElementById('sheet'); if (c) c.style.display = 'none'; };
}
