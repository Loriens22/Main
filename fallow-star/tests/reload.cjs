// a farm save made before launch, loaded after launch: the game must rebuild the stacked rocket (it does so by reloading the page)
const { chromium } = require('playwright'); (async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 480, height: 270 } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.goto((process.env.BASE || 'http://localhost:5180/') + '?q=performance&play=test'); await p.waitForFunction('window.playing', null, { timeout: 100000 });
  const quiet = () => { const g = window.g; g.e.render = () => { }; g.earth.sky.renderTiles = () => { }; g.earth.sky.makeEnv = () => { }; g.env.update = () => { }; };
  await p.evaluate(quiet); const a = await p.evaluate(() => { const g = window.g; g.p.pos.set(6, g.p.pos.y, 20); const s = JSON.stringify(g.save()); localStorage.setItem('fallow.save1', s); return [g.k1.stacked, g.k1.mode]; });
  await p.evaluate(async () => { await window.g.jump('ship'); }); const m = await p.evaluate(() => [window.g.k1.stacked, window.g.k1.mode, window.g.loc]);
  let nav = false; p.once('framenavigated', () => nav = true); await p.evaluate(() => { window.g.ui.loadSlot('save1'); }); await p.waitForTimeout(3000); await p.waitForFunction('window.playing', null, { timeout: 100000 }); await p.evaluate(quiet); await p.waitForTimeout(2500);
  const r = await p.evaluate(() => { const g = window.g; return [g.k1.stacked, g.k1.mode, g.loc, +g.p.pos.x.toFixed(1), +g.p.pos.z.toFixed(1), g.story.f.stage]; }); const good = r[0] === a[0] && r[1] === a[1] && r[2] === 'world' && Math.abs(r[3] - 6) < 1 && !errs.length;
  console.log(good ? 'ok  ' : 'FAIL', 'farm save survives a launch', JSON.stringify({ before: a, launched: m, after: r, reloaded: nav, errs })); await b.close(); process.exit(good ? 0 : 1);
})();
