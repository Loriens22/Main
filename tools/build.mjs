// node build.mjs [--dev]  (NM = node_modules folder): bundles src/ into build/
import { createRequire } from 'module'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), NM = process.env.NM || path.join(root, 'node_modules'); const esb = createRequire(NM + '/')('esbuild'); const dev = process.argv.includes('--dev');
fs.mkdirSync(root + '/build/basis', { recursive: true }); for (const f of ['basis_transcoder.js', 'basis_transcoder.wasm']) fs.copyFileSync(`${NM}/three/examples/jsm/libs/basis/${f}`, `${root}/build/basis/${f}`);
await esb.build({ entryPoints: [root + '/src/main.js'], bundle: true, format: 'esm', target: 'es2022', minify: !dev, sourcemap: false, legalComments: 'none', outfile: root + '/build/game.js', nodePaths: [NM], logLevel: 'info', loader: { '.wasm': 'binary' }, define: { 'process.env.NODE_ENV': '"production"' } });
await esb.build({ entryPoints: [root + '/src/style.css'], bundle: true, minify: !dev, external: ['../assets/*'], outfile: root + '/build/style.css', logLevel: 'info' });
