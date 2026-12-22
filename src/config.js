// All timing and balance constants live here. Durations marked EXACT come from the design script.
export const CFG = {
  version: 1,
  convoyRespawn: 10,      // EXACT s after being caught by the ploughs
  ambulanceRespawn: 8,    // EXACT s after losing the roadside fight
  denturePoison: 8,       // EXACT s
  torpedoCloud: 22,       // EXACT s
  hazardMax: 15,          // EXACT s of exposure to full intensity
  warTime: 20 * 60,       // EXACT s of active play
  siegeRound: 10 * 60,    // EXACT s per level
  siegeTargets: [500000, 2000000, 5000000],
  siegeMul: [100, 250, 500], // displayed points per point of real damage, per level
  scoreMul: 100, stomach: 20, futures: 8, routeLength: 45000, crewMax: 9,
  mu: { dry: .9, wet: .65, snow: .35, ice: .15 },
  siegeCaps: { hi: [8, 12, 16], lo: [6, 8, 10] },
  heroes: ['marga', 'lawrence', 'lyubomir', 'stefan', 'danche', 'milena', 'dida', 'simona'],
  names: { marga: 'Маргарита', lawrence: 'Лорънс', lyubomir: 'Любомир', stefan: 'Стефан', danche: 'Данче', milena: 'Милена', dida: 'Дида', simona: 'Симона', mayor: 'Кметицата', medic1: 'Спешна помощ', medic2: 'Спешна помощ', rival: 'Шофьорът', chauffeur: 'Шофьор', vanche: 'Ванче', neighbour: 'Комшията', crew1: 'Свитата', crew2: 'Свитата', crew3: 'Свитата', crew4: 'Свитата', crew5: 'Свитата', warden: 'Пазителя на клозета' },
  colors: { marga: '#ff8a6b', lawrence: '#8fc7ff', lyubomir: '#d9b56a', stefan: '#8fe08a', danche: '#ff86c8', milena: '#e0c4ff', dida: '#ffd84f', simona: '#7ad9ff', mayor: '#ffffff', medic1: '#ff6a5a', medic2: '#ff6a5a', rival: '#ffb27a', vanche: '#b9ffb0', neighbour: '#c9d2dc', warden: '#c2d65a' },
  hp: { marga: 300, stefan: 260, danche: 240, lawrence: 220, milena: 180, dida: 250, simona: 230, lyubomir: 220, rival: 170, crew: 90 }
};
export const TIERS = {
  cinematic: { name: 'Кино', pr: 2, tex: 1024, mesh: 'hi', shadow: 4096, cast: 46, msaa: 4, ao: 1, bloom: 1, dof: 1, near: 12, lights: 8, snow: 9000, aniso: 8, track: 2048, grass: 1 },
  ultra: { name: 'Ултра', pr: 1.5, tex: 1024, mesh: 'hi', shadow: 4096, cast: 40, msaa: 4, ao: 1, bloom: 1, dof: 1, near: 10, lights: 6, snow: 7000, aniso: 8, track: 2048 },
  high: { name: 'Високо', pr: 1.25, tex: 512, mesh: 'hi', shadow: 2048, cast: 32, msaa: 4, ao: 1, aohalf: 1, bloom: 1, dof: 1, near: 8, lights: 5, snow: 5000, aniso: 4, track: 2048 },
  balanced: { name: 'Балансирано', pr: 1, tex: 512, mesh: 'lo', shadow: 2048, cast: 26, msaa: 4, ao: 0, bloom: 1, dof: 0, near: 6, lights: 4, snow: 3200, aniso: 4, track: 1024 },
  performance: { name: 'Производителност', pr: .8, tex: 512, mesh: 'lo', shadow: 1024, cast: 20, msaa: 0, ao: 0, bloom: 0, dof: 0, near: 4, lights: 3, snow: 1600, aniso: 2, track: 1024, low: 1 }
};
export function autoTier(gl) {
  const mob = /Android|iPhone|iPad|Mobile/i.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Mac/.test(navigator.platform)); let gpu = ''; try { const e = gl.getExtension('WEBGL_debug_renderer_info'); gpu = e ? gl.getParameter(e.UNMASKED_RENDERER_WEBGL) : gl.getParameter(gl.RENDERER); } catch { /* masked */ }
  if (/SwiftShader|llvmpipe|Software/i.test(gpu)) return 'performance'; if (mob) return /Adreno \(TM\) (7[3-9]|8)|Apple GPU|Mali-G(7[1-9]|9)|Xclipse 9/i.test(gpu) ? 'balanced' : 'performance';
  if (/RTX|RX [6-9]\d{3}|Radeon Pro|Apple M[2-9]|Arc/i.test(gpu)) return 'ultra'; return /Intel|Mali|Adreno/i.test(gpu) ? 'balanced' : 'high';
}
