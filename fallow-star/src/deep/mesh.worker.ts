import { Mesher, Job } from './mesher';
import { makeRealm } from './realms';
let M: Mesher | null = null; const post = self as unknown as { postMessage: (m: any, t: any[]) => void };
self.onmessage = (e: MessageEvent) => { const d = e.data; if (d.realm) { M = new Mesher(makeRealm(d.realm)); return; } const r = M!.run(d as Job); post.postMessage(r, r.empty ? [] : [r.pos.buffer, r.nor.buffer, r.wa.buffer, r.wb.buffer, r.ao.buffer, r.idx.buffer, ...(r.wc ? [r.wc.buffer, r.wd!.buffer] : []), ...r.things.map(t => t.m.buffer)]); };
