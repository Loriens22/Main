import type { Game } from '../../game/game';
import type { Surface } from '../../space/surface';
import type { Dust } from './dust';
import type { Cavern } from './cavern';
export class VespWork { st: any = null; constructor(public g: Game, public s: Surface, public haze: Dust, public cave: Cavern) { } async load() { } update(_dt: number) { } dispose() { } }
