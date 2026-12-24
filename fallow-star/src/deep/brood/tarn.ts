import type { Sheet } from './census';
import { ARMOUR } from './tarn/armour';
import { FAIR } from './tarn/fair';
import { FISH } from './tarn/fish';
import { FLOOR } from './tarn/floor';
import { GLASS } from './tarn/glass';
import { HOUSE } from './tarn/house';
import { LARGE } from './tarn/large';
import { LONG } from './tarn/long';
import { TEETH } from './tarn/teeth';
/** The Census of Tarn, as kept at Oyelaran Station */
/** several sheets under one cover: a plan may be on more than one of them */
export const bind = (...S: Sheet[]): Sheet => { const o: Sheet = {}; for (const s of S) for (const k in s) o[k] = [...(o[k] || []), ...s[k]]; return o; };
export const TARN_CENSUS: Sheet = bind(FISH, LONG, TEETH, LARGE, FLOOR, ARMOUR, GLASS, HOUSE, FAIR);
