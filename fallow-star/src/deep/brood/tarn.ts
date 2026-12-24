import type { Sheet } from './census';
import { ARMOUR } from './tarn/armour';
import { FISH } from './tarn/fish';
import { FLOOR } from './tarn/floor';
import { GLASS } from './tarn/glass';
import { HOUSE } from './tarn/house';
import { LARGE } from './tarn/large';
import { LONG } from './tarn/long';
import { TEETH } from './tarn/teeth';
/** The Census of Tarn, as kept at Oyelaran Station */
export const TARN_CENSUS: Sheet = { ...FISH, ...LONG, ...TEETH, ...LARGE, ...FLOOR, ...ARMOUR, ...GLASS, ...HOUSE };
