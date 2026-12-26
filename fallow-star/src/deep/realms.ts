import type { Realm } from './field';
import { TarnRealm } from './realm_tarn';
import { MarsRealm } from './realm_mars';
import { JupiterRealm } from './realm_jupiter';
import { LyraRealm } from './realm_lyra';
export const makeRealm = (id: string): Realm => { if (id === 'tarn') return new TarnRealm(); if (id === 'mars') return new MarsRealm(); if (id === 'jupiter') return new JupiterRealm(); if (id === 'lyravia') return new LyraRealm(); throw new Error('no realm ' + id); };
