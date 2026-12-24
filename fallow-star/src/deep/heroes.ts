import * as THREE from 'three';
import type { Dive } from './dive';
import type { Wash } from './deep';
/** One great light for each of the older regions, where a painter would have put it. It belongs to its region and goes out when the boat has left: light from inside a cave has no business in the field above.
 *  regions it is seen from, x, y, z, colour, strength in the water, size, strength on things, how it lives */
type Hero = [number[], number, number, number, number, number, number, number, ('range' | 'heart' | 'breath' | 'lamp')?];
const TARN: Hero[] = [
  /* Kettle Row: the range, behind the kettles and under them */ [[3], -985, -452, -1185, 0xff6a1c, .060, 46, 2.6, 'range'], [[3], -770, -455, -1330, 0xff5a14, .050, 38, 2.4, 'range'], [[3], -1245, -430, -1075, 0xff7a26, .050, 42, 2.4, 'range'], [[3], -900, -250, -1500, 0x5a3cff, .022, 150, 1.0],
  /* the Hayloft: a skylight with honey in it */ [[4], 440, -346, -350, 0xffc45a, .085, 20, 5.0], [[4], 320, -352, -230, 0xffa83a, .050, 13, 4.0], [[4], -120, -312, -200, 0xffc45a, .060, 12, 4.0],
  /* the Long Drop: the day, a long way up */ [[5], 250, -190, -900, 0x7ad0ff, .060, 60, 2.2],
  /* the Threshing Floor: a moon that is not there */ [[6], -900, -560, 1180, 0xc4d4ff, .036, 150, 2.4], [[6], -620, -470, 700, 0xb4c8ff, .028, 110, 2.2],
  /* the Cold Pantry: from under the shelf */ [[7], -1350, -1236, 900, 0x38f0dc, .110, 20, 4.5, 'breath'], [[7], -1450, -1234, 1000, 0x2a9cff, .070, 14, 4.0, 'breath'], [[7], -560, -1378, 1520, 0x38f0dc, .080, 11, 4.0, 'breath'],
  /* Grandfather's Rib: it beats */ [[8], 924, -752, 906, 0xff2c14, .085, 40, 2.8, 'heart'], [[8], 1000, -560, 1050, 0xff9a6a, .018, 120, 1.4],
  /* Lost Property: turned low */ [[9], 1580, -682, -70, 0xffa040, .060, 26, 2.8, 'lamp'], [[9], 1526, -430, 240, 0x9a8aff, .020, 130, 1.4],
  /* the Stair: a door left open at the top */ [[10, 12], 192, -880, 1130, 0xe4dcff, .070, 70, 2.6],
  /* the Undercroft: gone off */ [[13], 470, -1066, -270, 0xa8e020, .090, 17, 4.5, 'breath'], [[13], 380, -1150, 330, 0xc8d81a, .080, 12, 4.0, 'breath'], [[13], -420, -776, -1190, 0xa8e020, .070, 11, 4.0, 'breath'],
  /* the Rabbit Run: someone is at home */ [[1], 820, -196, -420, 0xffc070, .030, 14, 2.4, 'lamp'], [[1], 780, -272, -640, 0xffc070, .030, 14, 2.4, 'lamp'],
];
export class Heroes {
  private L: { w: Wash; h: Hero; k: number }[]; constructor(public d: Dive) { this.L = d.id === 'tarn' ? TARN.map(h => ({ h, k: h[5], w: { p: new THREE.Vector3(h[1], h[2], h[3]), c: new THREE.Color(h[4]), i: h[5], r: h[6], on: h[7] } })) : []; }
  tick() {
    const d = this.d, t = d.time, W = d.view.washes; for (const { w, h, k } of this.L) {
      const on = h[0].includes(d.zone); if (on !== W.has(w)) on ? W.add(w) : W.delete(w); if (!on) continue; let q = 1;
      if (h[8] === 'range') q = .82 + .12 * Math.sin(t * 1.9 + h[1]) + .08 * Math.sin(t * 4.7 + h[3]) + .05 * Math.sin(t * 11.3 + h[1]); else if (h[8] === 'breath') q = .80 + .20 * Math.sin(t * .42 + h[1]); else if (h[8] === 'lamp') q = .94 + .05 * Math.sin(t * 7.1 + h[1]) + .04 * Math.sin(t * 13.7); else if (h[8] === 'heart') { const u = (t * .72) % 1; q = .42 + .75 * Math.exp(-((u - .10) ** 2) / .0035) + .5 * Math.exp(-((u - .34) ** 2) / .0045); } w.i = k * q;
    }
  }
}
