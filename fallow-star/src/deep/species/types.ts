import type { SkinLook } from '../beast';
export type Tool = 'flash' | 'thumper' | 'arc' | 'spike' | 'lance' | 'decoy' | 'last';
/** What the game knows of one kind of animal. Sizes are what this game chose; the notes say how sure anyone is of the rest */
export interface Species {
  id: string; name: string; tag: string; move: 'swim' | 'walk' | 'sit' | 'drift'; /** the name in the books */ sci?: string; /** size of the model, smallest and largest individual */ k: [number, number]; /** the largest there is, at the very bottom: everything here grows with depth */ deep?: number; /** at size 1: length, thickness from the middle, how far ahead the mouth is and how high */ len: number; rad: number; mouth: [number, number]; look: SkinLook; v: [number, number]; acc: number; turn: number; /** legs and how they step */ legs?: string[]; step?: { stride?: number; lift?: number; dur?: number; groups?: number; splay?: number }; climbs?: boolean;
  temper: 'harmless' | 'curious' | 'defensive' | 'hunter' | 'swallower' | 'rooted'; /** metres: how far it sees a lit lamp, hears a loud craft, feels a close one */ sight: number; ears: number; feel: number; /** what light does: 1 draws it, -1 drives it off */ light: number; warnAt: number; strikeAt: number; coil: number; /** passes before it has had enough */ passes: number; bite: number; push: number; /** hull size it can take whole, as model size needed */ gulp?: number; nerve: number; weak: Partial<Record<Tool, number>>; /** animals it eats and animals it keeps away from */ eats?: string[]; shuns?: string[]; range: number; group?: [number, number]; brain?: string; invented?: boolean; hue?: string;
  /** field guide: seen, supposed, not known */ guide: { what: string; seen: string[]; think: string[]; open: string[] }; /** worth of a full scan */ pay: number; scan: number;
}
const D = { acc: 1, turn: .6, sight: 45, ears: 70, feel: 10, light: 0, warnAt: 0, strikeAt: 0, coil: 1, passes: 2, bite: 0, push: 0, nerve: 100, weak: {}, range: 60, pay: 40, scan: 6, k: [1, 1] as [number, number], mouth: [1, 0] as [number, number] };
export type Draft = Partial<Species> & Pick<Species, 'id' | 'name' | 'tag' | 'move' | 'len' | 'rad' | 'look' | 'v' | 'temper' | 'guide'>;
export const kind = (s: Draft): Species => ({ ...D, ...s });

/** the size its numbers were written for */
export const mid = (s: Species) => ((s.deep ?? s.k[1]) + s.k[0]) / 2;
