import { clamp, lerp, smooth } from '../../core/globals';
import { fbm, n2 } from '../../core/terrain';
/** SERENARA. Two places on opposite sides of one planet, and the door between them. x east, z south, metres; heights over the quiet sea (tide) and over the floor of the field (cloud).
 *  The far side has its own origin: everything there is OFF further south in the same space, so that one step through the door is one shift of the axes and nothing is loaded. */
export const OFF = 16384;
/** the platform on its reef, and what lies round it */
export const DECK = 15.2, PLAT = { x: 0, z: 0 }, POOL = { x: 34, z: 6 };
/** where one can put a pod down */
export const FLATS = [{ x: 0, z: 0, y: DECK, r: 13 }, { x: 0, z: OFF, y: 0, r: 13 }];
/** the door over the sea: middle, radius of the dark part, how far the bands reach; it looks south towards the platform and leans back a little */
export const DOOR = { x: 260, y: 640, z: -3350, r: 330, reach: 1500, lean: .10 };
/** the same door, seen from the far side */
export const DOOR2 = { x: 0, y: 470, z: OFF - 2300, r: 330, reach: 1400, lean: .06 };
/** the lane of lights one follows to it: the craft leaves the water at the third pair */
export const LANE = [[88, -330], [128, -760], [168, -1190], [200, -1620], [226, -2050], [246, -2480], [256, -2850]] as [number, number][];
/** the reef: a crescent open to the south-west that takes the swell; inside it the bay */
export const REEF = { x: 26, z: -34, r: 265 };
const ang = (a: number, b: number) => Math.atan2(Math.sin(a - b), Math.cos(a - b));
/** how high the ground stands: the floor of the sea with the reef in it */
export function bed(x: number, z: number) {
  const dx = x - REEF.x, dz = z - REEF.z, d = Math.hypot(dx, dz), a = Math.atan2(dx, -dz) /* 0 north, clockwise */; let h = -150 - 60 * smooth(700, 2600, d) + 34 * fbm(x / 420, z / 420, 4) + 9 * fbm(x / 74, z / 74, 3);
  /* the shelf of the bay */ const wob = 34 * n2(x / 150, z / 150) + 12 * n2(x / 46, z / 46), sh = smooth(430, 250, d + wob); h = lerp(h, -23 + 5.5 * fbm(x / 60, z / 60, 4), sh);
  /* the crescent */ const open = smooth(2.1, 1.35, Math.abs(ang(a, .35))), q = (d - REEF.r - wob * .8) / 46, cr = Math.exp(-q * q) * open; h = Math.max(h, lerp(-160, 1.2 + 4.8 * n2(x / 90, z / 90 + 5) + 2.6 * n2(x / 23, z / 23), clamp(cr * 1.22)));
  /* heads of rock beyond it, over which the open sea breaks */ for (const [X, Z, R, H] of [[-420, -560, 60, 13], [520, -420, 46, 9], [640, 210, 74, 17], [-240, -900, 38, 7], [900, -980, 90, 24], [-1150, -260, 120, 31]]) { const l = Math.hypot(x - X, z - Z) + 9 * n2(x / 26, z / 26); if (l < R * 2.4) h = Math.max(h, lerp(h, H * (1 - .35 * smooth(0, R, l)) + 3 * n2(x / 13, z / 13), smooth(R * 2.2, R * .35, l) ** .7)); }
  /* where the platform's legs stand the rock is level */ const p = Math.hypot(x, z); if (p < 60) h = lerp(h, -21, smooth(60, 34, p)); return h;
}
/** how much of the open swell gets to a place: 1 the open sea. The same few lines stand in the shader (SWAY) */
export function sway(x: number, z: number) {
  const dx = x - REEF.x, dz = z - REEF.z, d = Math.hypot(dx, dz), a = Math.atan2(dx, -dz), lee = smooth(2.5, 1.2, Math.abs(ang(a, .35))) * smooth(170, 330, d) + smooth(300, 200, d) - smooth(170, 330, d) * smooth(300, 200, d) * smooth(2.5, 1.2, Math.abs(ang(a, .35)));
  const bay = lerp(1, .16, smooth(430, 235, d) * clamp(.55 + .45 * lee)), stormy = smooth(1500, 3300, Math.hypot(x + 2600, z - 700)) , D = Math.hypot(x - DOOR.x, z - DOOR.z), still = lerp(.12, 1, smooth(500, 1500, D)); return bay * still * (1 + .75 * (1 - stormy));
}
export const SWAY = `float sm(float a,float b,float x){float t=clamp((x-a)/(b-a),0.,1.);return t*t*(3.-2.*t);}float sway(vec2 p){vec2 q=p-vec2(${REEF.x}.,${REEF.z}.);float d=length(q),a=atan(q.x,-q.y)-.35;a=abs(atan(sin(a),cos(a)));float A=1.-sm(1.2,2.5,a),B=sm(170.,330.,d),C=1.-sm(200.,300.,d),lee=A*B+C-A*B*C;float bay=mix(1.,.16,(1.-sm(235.,430.,d))*clamp(.55+.45*lee,0.,1.));float st=sm(1500.,3300.,length(p-vec2(-2600.,700.))),D=length(p-vec2(${DOOR.x}.,${DOOR.z}.)),still=mix(.12,1.,sm(500.,1500.,D));return bay*still*(1.+.75*(1.-st));}`;
