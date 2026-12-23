// node tools/remat.mjs MODEL old=new ...: renames materials in raw/MODEL.glb (the game builds a material from its name)
import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions'; import path from 'node:path';
const [name, ...R] = process.argv.slice(2), f = path.resolve(import.meta.dirname, '..', 'raw', name + '.glb'), io = new NodeIO().registerExtensions(ALL_EXTENSIONS), d = await io.read(f), map = new Map(R.map(r => r.split('='))); let n = 0;
for (const m of d.getRoot().listMaterials()) if (map.has(m.getName())) { m.setName(map.get(m.getName())); n++; } await io.write(f, d); console.log(name, n, 'renamed');
