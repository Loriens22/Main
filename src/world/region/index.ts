import { REGION_WORLDS } from './worlds';
import { CINDERVALE_WORLD } from '../cindervale/Cindervale';
import { VERDANTIS_WORLD } from '../verdantis/Verdantis';
import { NIVALITH_WORLD } from '../nivalith/Nivalith';

/** the explorable Asterion worlds built on the region framework (Lyravia has its own modules) */
REGION_WORLDS.cindervale = CINDERVALE_WORLD;
REGION_WORLDS.verdantis = VERDANTIS_WORLD;
REGION_WORLDS.nivalith = NIVALITH_WORLD;

export { REGION_WORLDS };
