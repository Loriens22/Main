import { ROOMS_A } from './rooms_a';
import { ROOMS_B } from './rooms_b';
import type { Field } from './fields';
/** the ten rooms the first survey never got to, each fetched when one gets near it */
export const ROOMS: Field[] = [...ROOMS_A, ...ROOMS_B];
