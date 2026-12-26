import type { Game } from '../game/game';
import type { Surface } from '../space/surface';
import { part } from '../core/assets';
import { Hoist, PitHead, Boom, type Entry } from './entry';
/** which way down there is on this world */
export async function entryFor(g: Game, s: Surface): Promise<Entry | null> { const id = s.b.id; return id === 'tarn' ? new Hoist(g, s) : id === 'mars' ? new PitHead(g, s) : id === 'jupiter' ? new Boom(g, s) : id === 'lyravia' ? new (await part(() => import('./entry_lyra'))).RootWell(g, s) : null; }
