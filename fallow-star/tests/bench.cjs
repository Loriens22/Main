// node tests/bench.cjs [place ...]   counts, not frame rates: what a place asks of the graphics card. BASE=url, Q=high|performance, JSON=file
// "by software" is the time a processor needs for one picture: useless as a frame rate, good for comparing places with one another.
// For every place: the player turns once round in eight steps; the heaviest view counts. Memory is added up from what the page hands to WebGL.
const { chromium } = require('playwright'), fs = require('fs');
const NAMES = { farm: 'Farm yard', 'warp:deck': 'High Yard, landing deck', 'warp:ship': 'SOLSTICE, bridge', 'warp:orbit:lyravia': 'SOLSTICE in orbit over Lyravia', 'land:lyravia': 'Lyravia, Sift Meadow', 'land:cindervale': 'Cindervale, Redglass Basin', 'land:verdantis': 'Verdantis, Mistroot Marsh', 'land:nivalith': 'Nivalith, Mirror Glacier', 'dive:lyravia': 'Lyravia, at the lift to the Understorey', 'land:tarn': 'Tarn' };
const hook = () => {
  const P = WebGL2RenderingContext.prototype, S = window.GLM = { tex: 0, buf: 0, rb: 0, down: 0 }, size = new WeakMap(), bound = {}; const px = f => ({ 0x8058: 4, 0x8C43: 4, 0x881A: 8, 0x8814: 16, 0x8C3A: 4, 0x822B: 2, 0x8229: 1, 0x822D: 2, 0x822F: 4, 0x8230: 8, 0x8CAC: 4, 0x81A6: 4, 0x81A5: 2, 0x88F0: 4, 0x8D62: 2, 0x8051: 3, 0x8C41: 3 })[f] || 4;
  const set = (o, k, n) => { if (!o) return; const q = size.get(o); if (q) S[q[0]] -= q[1]; size.set(o, [k, n]); S[k] += n; }; const drop = o => { const q = o && size.get(o); if (q) { S[q[0]] -= q[1]; size.delete(o); } };
  const wrap = (n, f) => { const o = P[n]; if (o) P[n] = function (...a) { const r = o.apply(this, a); f(this, a); return r; }; }; const T = (t) => t >= 0x8515 && t <= 0x851A ? 0x8513 : t; const mips = (w, h, l) => { let s = 0; for (let i = 0; i < l; i++) s += Math.max(1, w >> i) * Math.max(1, h >> i); return s; };
  let unit = 0; wrap('activeTexture', (g, a) => { unit = a[0]; }); wrap('bindTexture', (g, a) => { bound[unit + ':' + a[0]] = a[1]; }); const cur = t => bound[unit + ':' + T(t)];
  wrap('texStorage2D', (g, a) => set(cur(a[0]), 'tex', mips(a[3], a[4], a[1]) * px(a[2]) * (a[0] === 0x8513 ? 6 : 1))); wrap('texStorage3D', (g, a) => { let s = 0; for (let i = 0; i < a[1]; i++) s += Math.max(1, a[3] >> i) * Math.max(1, a[4] >> i) * (a[0] === 0x806F ? Math.max(1, a[5] >> i) : a[5]); set(cur(a[0]), 'tex', s * px(a[2])); });
  wrap('texImage2D', (g, a) => { if (a.length > 6 && a[1] === 0) set(cur(a[0]), 'tex', a[3] * a[4] * px(a[2])); }); wrap('texImage3D', (g, a) => { if (a[1] === 0) set(cur(a[0]), 'tex', a[3] * a[4] * a[5] * px(a[2])); }); wrap('deleteTexture', (g, a) => drop(a[0]));
  let rb = null; wrap('bindRenderbuffer', (g, a) => { rb = a[1]; }); wrap('renderbufferStorage', (g, a) => set(rb, 'rb', a[2] * a[3] * px(a[1]))); wrap('renderbufferStorageMultisample', (g, a) => set(rb, 'rb', a[1] * a[3] * a[4] * px(a[2]))); wrap('deleteRenderbuffer', (g, a) => drop(a[0]));
  const bb = {}; wrap('bindBuffer', (g, a) => { bb[a[0]] = a[1]; }); wrap('bufferData', (g, a) => set(bb[a[0]], 'buf', typeof a[1] === 'number' ? a[1] : a[1]?.byteLength || 0)); wrap('deleteBuffer', (g, a) => drop(a[0]));
};
(async () => {
  const want = process.argv.slice(2), list = want.length ? want : Object.keys(NAMES), base = process.env.BASE || 'http://localhost:4180/', q = process.env.Q || 'high', out = {}; const phone = q === 'performance';
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); let bad = 0;
  for (const to of list) {
    const p = await b.newPage({ viewport: phone ? { width: 420, height: 195 } : { width: 480, height: 270 } }); const c = await p.context().newCDPSession(p); let bytes = 0; await c.send('Network.enable'); c.on('Network.loadingFinished', e => { bytes += e.encodedDataLength; }); await p.addInitScript(hook);
    try {
      await p.goto(base + '?q=' + q + '&nointro&play=test'); await p.waitForFunction('window.playing', null, { timeout: 150000 }); const r = await p.evaluate(async to => {
        const W = ms => new Promise(r => setTimeout(r, ms)); g.ui.panel && g.ui.close(); g.creative = true; const R = g.e.render, F = g.e.onFrame; g.e.render = () => { }; if (to !== 'farm') await g.jump(to); g.ui.loaded(); g.e.onFrame = () => { }; Object.defineProperty(g.e, 'fps', { get: () => 60, set() { } }); g.e.dyn = 1; g.e.resize(); const gl = g.e.r.getContext(), px = new Uint8Array(4), o = { tri: 0, calls: 0, sim: 0, draw: 0 }; let n = 0, sum = 0;
        for (let k = 0; k < 40; k++) { g.frame(.05); await W(10); } for (let i = 0; i < 8; i++) { g.p.yaw += Math.PI / 4; for (let k = 0; k < 6; k++) { const t = performance.now(); g.frame(.0167); if (i || k > 2) { sum += performance.now() - t; n++; } await W(5); } g.e.render = R; const t1 = performance.now(); g.frame(.0167); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); if (i > 3) o.draw += (performance.now() - t1) / 4; const I = g.e.r.info.render; o.tri = Math.max(o.tri, I.triangles); o.calls = Math.max(o.calls, I.calls); g.e.render = () => { }; }
        o.sim = +(sum / n).toFixed(1); o.draw |= 0;  g.e.render = R; o.tex = GLM.tex / 1e6 | 0; o.geo = GLM.buf / 1e6 | 0; o.targets = GLM.rb / 1e6 | 0; o.js = performance.memory.usedJSHeapSize / 1e6 | 0; o.prog = g.e.r.info.programs.length; o.mode = g.mode; return o;
      }, to); r.net = +(bytes / 1e6).toFixed(1); out[to] = r; console.log(`${(NAMES[to] || to).padEnd(34)} ${(r.tri / 1e6).toFixed(2)} M triangles  ${String(r.calls).padStart(4)} draw calls  textures ${r.tex} MB  geometry ${r.geo} MB  script ${r.js} MB  game logic ${r.sim} ms  by software ${r.draw} ms a picture  loaded ${r.net} MB`);
    } catch (e) { bad++; console.log((NAMES[to] || to).padEnd(34), 'FAILED', String(e).slice(0, 200)); } await p.close();
  }
  if (process.env.JSON) fs.writeFileSync(process.env.JSON, globalThis.JSON.stringify(out, null, 1)); await b.close(); process.exit(bad ? 1 : 0);
})();
