import type { World } from '../../space/surface';
import type { AtmoCfg } from '../../core/sky';
import { bed, floor, FLATS, DECK, OFF } from './seramap';
import { fbm, n2 } from '../../core/terrain';
import { clamp, smooth } from '../../core/globals';
/** SERENARA. An ocean on one side, a floor of cloud on the other, and one door */
export const SE = { /** light that dances on the floor of the sea: how strong */ uCau: { value: 0 } };
/** the air over the sea: thin, clean, a little green; it lets the low sun through almost white and paints the rest teal */
export const AIR0: Partial<AtmoCfg> = { Rg: 6640e3, H: 62e3, HR: 8600, betaR: [1.7e-6, 4.6e-6, 5.4e-6], HM: 1500, betaM: [2.4e-6, 4.6e-6, 4.9e-6], absorb: [2.4, .95, .95], ms: .010, g: .74, sun: [9, 21, 23], sunSize: .0046, ground: [.03, .09, .11], cloud: null, stars: 1, night: [.0006, .0036, .0058] };
/** the air over the cloud: cream low down, violet overhead */
export const AIR1: Partial<AtmoCfg> = { Rg: 6640e3, H: 62e3, HR: 9000, betaR: [4.6e-6, 5.2e-6, 9.6e-6], HM: 1300, betaM: [5.5e-6, 4.6e-6, 4.2e-6], absorb: [.95, 1.15, 1.35], ms: .07, g: .66, sun: [18, 15.4, 14.4], sunSize: .0046, ground: [.52, .46, .52], cloud: null, stars: .8, day: [.46, .335, .40, .085, .070, .205], dawn: [-.10, .10], night: [.012, .010, .022] };
export const GRADE_ = [[1.05, 1.10, 1.06, .16], [2.35, 1.34, 1.16, .11], [1.0, 1.06, 1.08, .20]] as [number, number, number, number][];
export const danger = (x: number, z: number): [number, string] => { for (const f of FLATS) if (Math.hypot(x - f.x, z - f.z) < f.r) return [0, '']; return [1, z > OFF / 2 ? 'nothing under it but cloud' : 'open water']; };
export const SERENARA: World = {
  wide: { h: (x, z) => z > OFF / 2 ? floor(x, z) : -178 + 26 * n2(x / 5200, z / 5200) + 9 * n2(x / 900, z / 900), grid: [160, 80] },
  zero: 0, flat: 0, level: 0, deck: (x, z) => { for (const f of FLATS) if (Math.hypot(x - f.x, z - f.z) < f.r + 1.2) return f.y; return null; },
  layers: ['sand', 'd_reef', 'basalt', 'd_shell'], scale: [5.2, 3.4, 5.6, 1.7], tint: [[.98, .97, .88], [.62, .74, .66], [.46, .52, .52], [1.02, .96, .90]], h: bed, danger,
  splat: (x, z, h, ny, w) => { const a = n2(x / 21, z / 21), b = fbm(x / 7, z / 7, 3), up = smooth(-1.2, .8, h), st = smooth(.90, .70, ny); let rock = clamp(Math.max(st, up * .9, smooth(.25, .5, a) * .5)), reef = smooth(-16, -7, h) * smooth(.5, -1.5, h) * smooth(-.28, .10, a + b * .5) * (1 - st * .5), shell = smooth(.18, .40, b + a * .3) * (1 - up) * .8; rock *= 1 - reef * .8; shell *= (1 - rock) * (1 - reef); w[0] = clamp(1 - rock - reef - shell); w[1] = reef; w[2] = rock; w[3] = shell; },
  atmo: AIR0, fog: [.000055, .0011], haze: [7, .8, 300], grade: [...GRADE_[0]], rocks: [], air: 'ok', out: undefined, dust: [.7, .8, .8], tri: .82, rough: 1, sample: [], pars: 'uniform float uCau;',
  uni: SE,
  /* wet above, drowned below: rock near the water line is dark and shines; under it the light runs in nets */
  after: `{float y_=WP.y;float wet_=smoothstep(3.4,.2,y_);diffuseColor.rgb*=mix(1.,.46,wet_*smoothstep(-2.5,.0,y_));gR=mix(gR,.24,wet_*smoothstep(-2.,.4,y_)*.8);diffuseColor.rgb*=mix(vec3(1.),vec3(.72,.92,.88),smoothstep(0.,-14.,y_));}`,
  land: async s => (await import('./seraland')).seraLand(s),
};
