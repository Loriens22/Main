// The player's own music file stays on this device (IndexedDB) and is never uploaded.
const open = () => new Promise((ok, no) => { const r = indexedDB.open('lelyaGosha', 1); r.onupgradeneeded = () => r.result.createObjectStore('cue'); r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); });
export async function putCue(name, blob) { const d = await open(); return new Promise((ok, no) => { const t = d.transaction('cue', 'readwrite'); t.objectStore('cue').put({ name, blob }, 'moskvich'); t.oncomplete = ok; t.onerror = () => no(t.error); }); }
export async function getCue() { const d = await open(); return new Promise((ok, no) => { const r = d.transaction('cue').objectStore('cue').get('moskvich'); r.onsuccess = () => ok(r.result || null); r.onerror = () => no(r.error); }); }
