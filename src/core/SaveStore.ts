/**
 * Where saved games live: an IndexedDB object store (room for the field photographs: a few MB), with localStorage as
 * the fallback where IndexedDB is unavailable (private windows of some browsers; photographs are dropped there if the
 * quota is short). Each slot holds one save file; the list of slots carries only their metadata.
 */
export interface SaveMeta {
  slot: string;
  version: number;
  /** wall-clock time of the save (ms) */
  time: number;
  /** the build that wrote it */
  build: string;
  kind: 'manual' | 'auto';
  /** where the commander was (the location line) and the mission clock */
  where: string;
  zone: string;
  met: number;
  /** a small JPEG of the view */
  thumb?: string;
}
export interface SaveFile { meta: SaveMeta; [k: string]: any }

const DB = 'ibe-saves', STORE = 'saves', LS = 'ibe-save:';

function openDb(): Promise<IDBDatabase | null> {
  return new Promise((res) => {
    try {
      if (typeof indexedDB === 'undefined') { res(null); return; }
      const rq = indexedDB.open(DB, 1);
      rq.onupgradeneeded = () => { if (!rq.result.objectStoreNames.contains(STORE)) rq.result.createObjectStore(STORE); };
      rq.onsuccess = () => res(rq.result);
      rq.onerror = () => res(null);
      rq.onblocked = () => res(null);
    } catch { res(null); }
  });
}

let dbP: Promise<IDBDatabase | null> | null = null;
const db = () => (dbP ??= openDb());

function tx<T>(d: IDBDatabase, mode: IDBTransactionMode, fn: (s: IDBObjectStore) => IDBRequest<T>): Promise<T> {
  return new Promise((res, rej) => {
    const t = d.transaction(STORE, mode);
    const r = fn(t.objectStore(STORE));
    r.onsuccess = () => res(r.result);
    r.onerror = () => rej(r.error);
  });
}

/** strip the photographs (data URLs) from a save, for the small fallback store */
function noPhotos(f: SaveFile): SaveFile {
  return JSON.parse(JSON.stringify(f, (k, v) => (k === 'photo' || k === 'thumb') && typeof v === 'string' ? undefined : v));
}

export const saveStore = {
  async put(f: SaveFile) {
    const d = await db();
    if (d) {
      try { await tx(d, 'readwrite', (s) => s.put(f, f.meta.slot)); return 'idb'; } catch { /* fall through */ }
    }
    try { localStorage.setItem(LS + f.meta.slot, JSON.stringify(f)); return 'ls'; } catch { /* quota */ }
    try { localStorage.setItem(LS + f.meta.slot, JSON.stringify(noPhotos(f))); return 'ls-nophotos'; } catch { return 'failed'; }
  },
  async get(slot: string): Promise<SaveFile | null> {
    const d = await db();
    if (d) {
      try { const f = await tx<SaveFile | undefined>(d, 'readonly', (s) => s.get(slot)); if (f) return f; } catch { /* fall through */ }
    }
    try { const raw = localStorage.getItem(LS + slot); return raw ? JSON.parse(raw) : null; } catch { return null; }
  },
  async list(): Promise<SaveMeta[]> {
    const out = new Map<string, SaveMeta>();
    const d = await db();
    if (d) {
      try {
        const all = await tx<SaveFile[]>(d, 'readonly', (s) => s.getAll());
        for (const f of all) if (f?.meta) out.set(f.meta.slot, f.meta);
      } catch { /* none */ }
    }
    try {
      for (let i = 0; i < localStorage.length; i++) {
        const k = localStorage.key(i);
        if (!k?.startsWith(LS)) continue;
        const f = JSON.parse(localStorage.getItem(k)!) as SaveFile;
        if (f?.meta && (!out.has(f.meta.slot) || out.get(f.meta.slot)!.time < f.meta.time)) out.set(f.meta.slot, f.meta);
      }
    } catch { /* none */ }
    return [...out.values()].sort((a, b) => b.time - a.time);
  },
  async remove(slot: string) {
    const d = await db();
    if (d) { try { await tx(d, 'readwrite', (s) => s.delete(slot)); } catch { /* none */ } }
    try { localStorage.removeItem(LS + slot); } catch { /* none */ }
  },
};
