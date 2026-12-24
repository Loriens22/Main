import { bakeSky } from './realm_jupiter';
onmessage = e => { const [a, b, c] = e.data as number[]; const d = bakeSky(a, b, c); (postMessage as any)(d, [d.buffer]); };
