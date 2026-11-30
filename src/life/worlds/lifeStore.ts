/**
 * What each living world remembers between visits (its animals and where they were, nest walls, a parked
 * submersible or ROV), by world. The worlds keep their own slot object for the whole session; a saved game restores
 * the slots' contents in place, so the references the worlds hold stay valid.
 */
const LIFE: Record<string, Record<string, any>> = {};

/** a world's slot (created empty on first use) */
export function lifeSlot<T extends Record<string, any>>(id: string): T {
  return (LIFE[id] ??= {}) as T;
}

export function serializeLife() { return JSON.parse(JSON.stringify(LIFE)); }

export function deserializeLife(d: any) {
  for (const id in LIFE) for (const k of Object.keys(LIFE[id])) delete LIFE[id][k];
  if (!d || typeof d !== 'object') return;
  for (const id in d) Object.assign(lifeSlot(id), d[id]);
}
