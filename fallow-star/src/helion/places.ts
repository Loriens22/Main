import type * as THREE from 'three';
import { girdleAt } from './ark';
import HALL from './hall.json';
import type { Fx } from './fit';
/** The public buildings one can walk into, besides the stations: which model, where, what in it moves or can be used, and how big the lit room is */
export interface Place { id: string; name: string; /** the station whose trains its boards show */ st: string; kit: string; parts: string[]; book: { t: number[][]; l: number[][]; fx: Fx }; m: THREE.Matrix4; /** middle across the band */ n0: number; /** row of the city it stands in, for trees */ row: number; /** size for the picture, middle above the foot, distances of the three grades */ r: number; lift: number; far: number[]; /** half length along the street, half width along the axle, height: what its lamps light */ room: [number, number, number]; /** what the city leaves out for it */ free: string[]; near: number; /** shops: name, and the ground they cover: x from, to, y from, to, floor */ shops?: [string, number, number, number, number, number][]; }
const R = Math.PI / 180;
/** shelves of the provisions shop: place, which way they face, number of the shelf in the list of the shop */ const shelf = (fx: Fx, shop: string, L: number[][]) => { for (const [x, y, z, a, i] of L) fx.use.push([x, y, z, a, 'shelf', shop, i]); };
const H = (HALL as any).HAL.fx as Fx; shelf(H, 'Orbit Provisions', [...[20.4, 22.7, 25.0].flatMap((x, i) => [-1.2, 1.2].map(d => [x, 82.2 + d, .02, 0, i])), ...[20.4, 22.7, 25.0].flatMap((x, i) => [-1.2, 1.2].map(d => [x, 74.4 + d, .02, 0, 3 + i])), [28.7, 79.7, .02, 0, 6], [28.7, 82.3, .02, 0, 6], [29.2, 73.2, .02, 0, 7], [29.2, 75.6, .02, 0, 7]]); for (const u of H.use) if (u[4] === 'till') u[5] = 'Orbit Provisions';
export const PLACES: Place[] = [
  { id: 'hall', name: 'Arrival terminal', st: 'arrival', kit: 'hel_hall', parts: ['HAL', 'HRF'], book: (HALL as any).HAL, m: girdleAt(.6 * R, 148), n0: 148, row: 0, r: 118, lift: 16, far: [330, 1200, Infinity], room: [44, 104, 34], free: ['b0.90', 'b0.200'], near: 330, shops: [['Orbit Provisions', 17.1, 30.4, 70.8, 85.2, .02]] },
];
