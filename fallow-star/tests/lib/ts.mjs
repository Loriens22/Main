// lets node read the sources as the bundler does: './x' means './x.ts', a .json needs no attribute, and import.meta.env is there. What draws or sounds is an empty shell.
import { registerHooks } from 'node:module'; import { existsSync, readFileSync } from 'node:fs'; import { fileURLToPath } from 'node:url';
const EMPTY = /\/core\/(assets|audio|engine)$|\/(mega|bld|signs|see)$/;
const names = f => [...readFileSync(f, 'utf8').matchAll(/export (?:const|let|function|async function|class) (\w+)/g)].map(m => m[1]);
registerHooks({
  resolve(s, c, n) { if (/^\.\.?\//.test(s) && !/\.(ts|mjs|js|json)$/.test(s)) { const u = new URL(s + '.ts', c.parentURL); if (existsSync(fileURLToPath(u))) return { url: u.href + (EMPTY.test(s) ? '?empty' : ''), shortCircuit: true }; } return n(s, c); },
  load(u, c, n) { if (u.endsWith('.json')) return { format: 'module', shortCircuit: true, source: 'export default ' + readFileSync(fileURLToPath(u), 'utf8') };
    if (u.endsWith('?empty')) return { format: 'module', shortCircuit: true, source: 'const nil = new Proxy(function () {}, { get: (t, k) => k === Symbol.toPrimitive ? () => 0 : nil, apply: () => nil, construct: () => nil });' + names(fileURLToPath(u.slice(0, -6))).map(k => `export const ${k} = nil;`).join('') };
    const r = n(u, c); if (u.includes('/src/') && r.source) { const t = r.source.toString(); if (t.includes('import.meta.env')) return { ...r, source: 'import.meta.env ||= {};\n' + t }; } return r; } });
