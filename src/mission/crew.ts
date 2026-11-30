import * as THREE from 'three';
import type { NPC } from '../npc/NPC';

/** Ranger 1's crew of three (who fly with the commander from the launch on) and their seats */
export const RANGER_CREW: [id: string, name: string, role: string, look: Record<string, unknown>][] = [
  ['reyes', 'Tomas Reyes', 'Flight Systems Engineer', { shirt: 'cloth_khaki', pants: 'cloth_khaki', hair: 'hair_black', skin: 'skin', scale: 1.01 }],
  ['hartmann', 'Dr. Lena Hartmann', 'Mission & Medical Specialist', { shirt: 'cloth_khaki', pants: 'cloth_khaki', hair: 'hair_blond', skin: 'skin', scale: 0.97, width: 0.94 }],
  ['okoye', 'Dr. Imani Okoye', 'Planetary Scientist', { shirt: 'cloth_khaki', pants: 'cloth_khaki', hair: 'hair_black', skin: 'skin_dark', scale: 0.95, width: 0.93 }],
];
export const RANGER_SEATS: [string, string][] = [['reyes', 'pilot_r'], ['hartmann', 'crew_l'], ['okoye', 'crew_r']];

/** spawn the crew in the orbital zone and seat them in Ranger 1 (as after the launch), unless they are there already */
export async function seatRangerCrew(orbit: { npcs: { list: NPC[]; spawn: (def: any, p: THREE.Vector3, yaw: number) => Promise<NPC> }; seatCrew: (c: NPC[], s: [string, string][]) => void }) {
  if (orbit.npcs.list.some((n) => n.id === 'reyes')) return;
  const crew: NPC[] = [];
  for (const [id, name, role, look] of RANGER_CREW) crew.push(await orbit.npcs.spawn({ id, name, role, model: 'char_civilian', look }, new THREE.Vector3(), 0));
  orbit.seatCrew(crew, RANGER_SEATS);
}
