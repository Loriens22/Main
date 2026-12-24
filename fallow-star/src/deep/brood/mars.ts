import type { Sheet } from './census';
import { bind } from './tarn';
import { DRAWERS } from './mars/drawers';
import { DUST } from './mars/dust';
import { FLOOR } from './mars/floor';
import { FUR } from './mars/fur';
import { HOUSE } from './mars/house';
import { ROOTED } from './mars/rooted';
import { SKIRTING } from './mars/skirting';
import { WET_SHEET } from './mars/wet';
/** The Census of the House under Mars, as kept by Edmund Wren, who only came to measure it */
export const MARS_CENSUS: Sheet = bind(DRAWERS, DUST, FUR, SKIRTING, HOUSE, ROOTED, FLOOR, WET_SHEET);
