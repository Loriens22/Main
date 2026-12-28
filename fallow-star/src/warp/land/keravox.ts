import type * as THREE from 'three';
import { voice } from '../../deep/voice';
/** The voices of Vespera come out of the workshop (tools/sound/kerathings.py). How loud each is where it is made, and how far it carries in rock */
export function VOICE(n: string, v: number, p: THREE.Vector3 | null = null, far = 50) { voice.play(n, v, p, far); }
