import type { Tool } from './species/types';
/** ['g',x,z,h] on the open ground, ['c',place,dx,dz,h] on the floor of a hall, ['p',x,y,z] exactly there */
export type At = ['g', number, number, number?] | ['c', string, number, number, number?] | ['p', number, number, number];
export interface Step {
  /** one line for the screen */ t: string; /** said when the step begins */ say?: string[]; go?: { at: At; r: number }; take?: { m: string; at: At[]; n?: number; name: string; guard?: string }; put?: { m: string; at: At[]; name: string }; scan?: { sp: string; n?: number }; stay?: { at: At; r: number; sec: number; quiet?: boolean; dark?: boolean }; near?: { sp: string; sec: number }; rout?: { sp: string; n: number }; see?: { ev: string; sp: string; n: number }; dock?: boolean; down?: number; ping?: { at?: At; r?: number; sp?: string; n: number }; tool?: { t: Tool; at: At; r: number; n?: number }; dark?: { sec: number; sp?: string }; float?: number; ring?: { at: At }; belly?: boolean; }
export interface Gift { parts?: number; tool?: [Tool, number]; frame?: number; cell?: number; screw?: number; lamp?: number; sonar?: number; plate?: number; arm?: number; }
export interface Job { id: string; name: string; by: string; brief: string; needs?: string[]; deep?: number; steps: Step[]; end?: string[]; gift: Gift; /** weather, tide or anything else that must be so */ odd?: boolean; }
export interface Up { k: 'frame' | 'cell' | 'screw' | 'lamp' | 'sonar' | 'plate' | 'arm'; name: string; what: string[]; cost: number[]; }
/** everything that differs between the three places besides their shape */
export interface World { id: string; title: string; craft: string; craftName: string; guide: string; who: string; /** what the money is */ coin: string; ratings: number[]; strain: string; tools: Record<Tool, [string, string]>; ups: Up[]; jobs: Job[]; base: string; lines: Record<string, string[]>; tapes: { at: At; t: string }[]; tapeName: string; scrap: number; }
