import type { Dive } from './dive';
import type { Setting } from './settings';
import { pickIn } from './pickin';
import { LYRA_WORLD } from './jobs_lyra';
import { buildLyra, tickLyra } from './land_lyra';
import { LYRA } from './species/lyra';
import { LYRA_HERDS } from './herds_lyra';
import { folk } from './folk_lyra';
import { gaveLyra } from './acts_lyra';
/** The Understorey: one plant with rooms in it */
export const lyravia: Setting = {
  world: LYRA_WORLD, species: LYRA, herds: LYRA_HERDS, on: folk, dock: { p: [0, -116.86, 20], yaw: 0 }, gave: gaveLyra, build: buildLyra, tick: tickLyra, dust: 0x9a8a5a, lampCol: 0xfff0d2, sonCol: [.62, 1.0, .74], top: -14, open: false, crushWord: 'Digested', topName: 'the yard, under a blanket of moss', lossWord: '', pick: pickIn, wind: (_d: Dive) => .12,
};
