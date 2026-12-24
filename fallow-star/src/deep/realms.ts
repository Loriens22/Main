import type { Realm } from './field';
import { TarnRealm } from './realm_tarn';
import { MarsRealm } from './realm_mars';
export const makeRealm = (id: string): Realm => { if (id === 'tarn') return new TarnRealm(); if (id === 'mars') return new MarsRealm(); throw new Error('no realm ' + id); };
