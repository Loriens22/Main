import type { Realm } from './field';
import { TarnRealm } from './realm_tarn';
export const makeRealm = (id: string): Realm => { if (id === 'tarn') return new TarnRealm(); throw new Error('no realm ' + id); };
