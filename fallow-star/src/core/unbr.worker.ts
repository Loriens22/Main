import init, { decompress } from 'brotli-dec-wasm/web';
/** unpacks a published model away from the picture, so that nothing stutters while the next world comes */
const post = self as unknown as { postMessage: (m: any, t?: any[]) => void }, up = init();
self.onmessage = async (e: MessageEvent<{ id: number; b: ArrayBuffer }>) => { const { id, b } = e.data; try { await up; const u = decompress(new Uint8Array(b, 4)); post.postMessage({ id, b: u.buffer }, [u.buffer]); } catch (x) { post.postMessage({ id, x: String(x) }); } };
