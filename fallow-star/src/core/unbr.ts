/** Published models are packed with Brotli (tools/slim.mjs) behind the four letters FSbr. A browser that can unpack that by itself does; for the others a small helper is fetched once and works in the background */
export const packed = (b: ArrayBuffer) => { const h = new Uint8Array(b, 0, 4); return h[0] === 0x46 && h[1] === 0x53 && h[2] === 0x62 && h[3] === 0x72; };
let own: boolean | undefined, W: Worker[] | null = null, n = 0, turn = 0; const wait = new Map<number, [(b: ArrayBuffer) => void, (e: unknown) => void]>();
const native = () => { if (own === undefined) try { new DecompressionStream('brotli' as CompressionFormat); own = true; } catch { own = false; } return own; };
const crew = () => W ||= Array.from({ length: (navigator.hardwareConcurrency || 4) > 4 ? 2 : 1 }, () => { const w = new Worker(new URL('./unbr.worker.ts', import.meta.url), { type: 'module' }); w.onmessage = e => { const q = wait.get(e.data.id); wait.delete(e.data.id); if (q) e.data.b ? q[0](e.data.b) : q[1](new Error(e.data.x)); }; w.onerror = e => { const L = [...wait.values()]; wait.clear(); W = null; for (const q of L) q[1](new Error('unpacking: ' + e.message)); }; return w; });
export async function unbr(b: ArrayBuffer): Promise<ArrayBuffer> {
  if (native()) try { return await new Response(new Blob([new Uint8Array(b, 4)]).stream().pipeThrough(new DecompressionStream('brotli' as CompressionFormat))).arrayBuffer(); } catch { own = false; }
  /* the original stays here, so that a helper that falls over can be done without. A busy server may refuse the helper itself: it is asked for again before the work is done in the open */
  for (let k = 0; k < 4; k++) try { return await new Promise<ArrayBuffer>((ok, no) => { const id = ++n, c = b.slice(0); wait.set(id, [ok, no]); const L = crew(); L[turn++ % L.length].postMessage({ id, b: c }, [c]); }); } catch (e) { if (!String(e).includes('unpacking')) break; await new Promise(r => setTimeout(r, 250 * (k + 1))); }
  const m = await import('brotli-dec-wasm/web'); await m.default(); return m.decompress(new Uint8Array(b, 4)).buffer as ArrayBuffer;
}
