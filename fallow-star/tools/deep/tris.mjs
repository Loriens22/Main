import {NodeIO} from '@gltf-transform/core';
import {ALL_EXTENSIONS} from '@gltf-transform/extensions';
import {MeshoptDecoder} from 'meshoptimizer';
await MeshoptDecoder.ready; const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.decoder':MeshoptDecoder});
for(const f of process.argv.slice(2)){const d=await io.read(f);const T={};const walk=(n,k)=>{const nm=n.getName();if(nm.startsWith('L_'))k=nm;const m=n.getMesh();if(m)for(const p of m.listPrimitives()){T[k]=(T[k]||0)+p.getIndices().getCount()/3;}n.listChildren().forEach(c=>walk(c,k));};d.getRoot().listScenes()[0].listChildren().forEach(c=>walk(c,'?'));console.log(f,Object.entries(T).sort((a,b)=>b[1]-a[1]).map(([k,v])=>k+':'+v).join(' '));}
