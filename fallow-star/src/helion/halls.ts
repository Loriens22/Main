import { OFF } from './nav';
import { HOUSES } from './rail';
import { PLACES } from './places';
import type { Hall } from './lives';
import STATION from './station.json';
/** every building people can go into: the station houses, and the public buildings */
export const hallsOf = (): Hall[] => [...HOUSES.filter(e => !e.own).map(e => ({ id: e.id, s: e.g, n0: e.n, st: e.st, box: [46.5, 15.3] as [number, number], fx: (STATION as any).STB.fx, bent: 1 as const })), ...PLACES.map(p => ({ id: p.id, s: p.row, n0: p.n0, st: p.st, box: (p.row > OFF[2] ? [130, 62] : p.box || [p.room[0], p.room[1]]) as [number, number], fx: p.book.fx, front: p.front, bent: p.mode, r: p.round, open: OFF[2] < p.row, live: p.live }))];
