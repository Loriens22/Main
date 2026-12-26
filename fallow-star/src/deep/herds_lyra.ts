import type { Herd } from './settings';
import type { At } from './jobtypes';
import type { Rm } from './realm_mars_far';
import { R_ as R, inR, veinAt, wayAt } from './realm_lyra';
/** Who lives where. Numbers are metres from the middle of a room, along it and across */
const at = (r: Rm, u: number, w: number, h = 1, v = 10): At => ['f', ...inR(r, u, v, w), h], up = (r: Rm, u: number, w: number, h: number): At => ['f', ...inR(r, u, Math.min(r.H * .5, h + 6), w), h], way = (s: number, u = 0, h = 1): At => ['f', ...wayAt(s, u, 8), h], vein = (s: number, u: number, h = 1): At => ['f', ...veinAt(s, u, 10), h];
/** where Mother sits */ export const MUM = { u: -70, w: -34 };
export const LYRA_HERDS: Herd[] = [
  /* ---- calm */
  { sp: 'wick', n: 5, seed: 401, spread: 12, at: [way(150, 12), way(360, -12), way(610, 10), at(R.tap, 30, -34), at(R.herb, 8, 60)] }, { sp: 'wick', n: 6, seed: 402, spread: 20, at: [at(R.orch, 60, 30), at(R.orch, -70, -40), at(R.quilt, 50, 10), at(R.gill, 90, 40), at(R.gill, -80, -60), at(R.gill, -20, 100)] },
  { sp: 'sapling', n: 4, seed: 403, spread: 12, at: [way(240, 6), at(R.orch, -20, 40), at(R.quilt, 10, -10), at(R.gill, 40, -90)] },
  { sp: 'petalray', n: 4, seed: 404, spread: 26, at: [up(R.orch, 30, -20, 26), up(R.lily, -60, 30, 26), up(R.lily, 90, -50, 30), up(R.gill, 60, 60, 40)] },
  { sp: 'moonveil', n: 4, seed: 405, spread: 24, at: [up(R.gill, 70, -40, 52), up(R.mead, -40, 20, 34), up(R.lily, 20, 40, 38), up(R.choir, 50, 60, 60)] },
  { sp: 'sexton', n: 4, seed: 406, spread: 14, at: [way(470, 0), at(R.choir, -40, 60), at(R.gill, -90, 60), at(R.loom, 60, 80)] },
  { sp: 'attendant', n: 6, seed: 407, spread: 14, at: [at(R.bath, 50, 0), at(R.bath, -48, 12), at(R.bath, 0, 54), at(R.bath, 10, -56), at(R.bath, 40, 40), at(R.bath, -36, -40)] },
  /* ---- strange */
  { sp: 'eyeseed', n: 7, seed: 408, spread: 18, at: [at(R.herb, 0, -60, 5), at(R.herb, 0, 90, 6), at(R.mead, 60, -40, 5), at(R.mead, -90, 60, 6), at(R.vault, 20, 60, 7), at(R.cut, -30, 30, 5), vein(300, 26, 6)] },
  { sp: 'dozer', n: 3, seed: 409, spread: 18, at: [at(R.quilt, 60, 60), at(R.quilt, -90, 40), at(R.quilt, 20, -80)] },
  { sp: 'understudy', n: 4, seed: 410, spread: 14, at: [at(R.cut, 40, -20), at(R.cut, -60, 30), at(R.cut, 90, 40), at(R.herb, -10, 120)] },
  /* ---- bad */
  { sp: 'bride', n: 4, seed: 411, spread: 12, at: [at(R.bott, 40, 20), at(R.bott, -50, -30), at(R.dew, 70, 20), at(R.dew, -80, -40)] }, { sp: 'bride', n: 3, seed: 412, spread: 12, at: [at(R.vault, -40, -60), at(R.loom, -60, 90), at(R.bath, 62, -40)] },
  { sp: 'bramblehound', n: 5, seed: 413, spread: 14, at: [at(R.bram, 60, 0), at(R.bram, -95, 40), at(R.bram, 10, 128), at(R.mead, 120, 60), at(R.dew, 20, -70)] },
  { sp: 'weaver', n: 4, seed: 414, spread: 16, at: [at(R.loom, 30, -30), at(R.loom, -40, 60), at(R.bram, -20, -20), at(R.thea, 100, 20)] },
  { sp: 'radicle', n: 7, seed: 415, spread: 14, at: [way(300, 0, 7), way(690, 0, 7), at(R.bott, 0, 30, 9), at(R.comp, 60, 40, 9), at(R.comp, -30, 60, 9), at(R.cut, 40, 20, 8), vein(520, 20, 9)] },
  /* there is one of him, in whichever of these you are not expecting */
  { sp: 'gardener', n: 1, seed: 416, spread: 30, at: [at(R.gill, 110, -50)] }, { sp: 'gardener', n: 1, seed: 417, spread: 30, at: [at(R.mead, -120, -40)] }, { sp: 'gardener', n: 1, seed: 418, spread: 30, at: [at(R.dew, 110, 40)] }, { sp: 'gardener', n: 1, seed: 419, spread: 30, at: [at(R.quilt, -40, -20)] }, { sp: 'gardener', n: 1, seed: 420, spread: 30, at: [at(R.heart, 130, 60)] },
  { sp: 'mothermould', n: 1, seed: 421, spread: 0, at: [at(R.comp, MUM.u, MUM.w)] },
];
