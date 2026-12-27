// the bunks of the ring ship: into bed, asleep, woken by an order, called back half way, spoken to, and nobody leaps anywhere
await g.jump('ship'); g.creative=true; const P=g.per,A=P.anchors; g.p.enter(P.wspace,A.quarters.clone(),0); await run(2); const ids=['idris','noor','tobias']; const N=ids.map(i=>g.npcs.find(n=>n.id===i)); for(const n of N){ if(n.space!==P.wspace) n.put(P.wspace,A.table.clone()); }
const last=new Map(); let worst=0, where=''; const watch=()=>{ for(const n of N){ const r=n.p.root, h=(r.updateMatrixWorld(true),P.wspace.root.worldToLocal(n.p.bones[4].getWorldPosition(new T.Vector3()))); const o=last.get(n); if(o&&n.p.root.visible){ const d=h.distanceTo(o); if(d>worst){ worst=d; where=n.id+' '+n.task+' u='+(n.bunk?n.bunk.u.toFixed(2)+(n.bunk.near?' near':''):'-')+' '+n.mode; } } last.set(n,h); } };
// 1. to bed by order
for(const n of N) g.story.order(n.id,'rest'); let t0=0; await run(170,()=>{ t0+=.05; watch(); return N.every(n=>n.bunk&&n.bunk.in); },.05);
ok(N.every((n,i)=>n.bunk===P.bunks[i]&&n.bunk.in&&n.lying&&n.p.pose==='lie'), 'all three are asleep in their own bunks', N.map(n=>n.id+' '+n.task+' '+(n.bunk?n.bunk.u.toFixed(1):'-')).join(', ')+' after '+t0.toFixed(0)+' s');
ok(worst<.2, 'nobody leaps on the way into bed', worst.toFixed(3)+' m in a twentieth of a second: '+where); worst=0;
// 2. an order wakes them
g.story.order('idris','follow'); await run(1.0,()=>{watch();return false;},.05); ok(!!N[0].bunk&&N[0].mode==='follow', 'woken by an order, one gets up first'); await run(12,()=>{watch();return !N[0].bunk;},.05); ok(!N[0].bunk&&!N[0].lying&&N[0].p.act===null&&N[0].pos.distanceTo(P.bunks[0].stand)<.4, 'and then stands beside the bed', N[0].pos.distanceTo(P.bunks[0].stand).toFixed(2)); ok(worst<.2, 'without a leap', worst.toFixed(3)+' '+where); worst=0;
// 3. woken in the middle of lying down
g.story.order('idris','rest'); await run(40,()=>{watch();return N[0].bunk&&!N[0].bunk.near&&N[0].bunk.u>3;},.05); g.story.order('idris','wait'); await run(10,()=>{watch();return !N[0].bunk;},.05); ok(!N[0].bunk&&N[0].mode==='idle', 'called back half way'); ok(worst<.2, 'that is smooth as well', worst.toFixed(3)+' '+where); worst=0;
// 4. spoken to in bed
const n=N[1]; g.story.talk(n); await run(1.5); ok(n.p.pose==='stand'&&n.bunk.in, 'somebody spoken to in bed opens their eyes'); g.story.endTalk(); await run(7); ok(n.p.pose==='lie', 'and falls asleep again');
// 5. taken elsewhere
n.put(P.wspace,A.table.clone()); await run(.3,()=>false,.05); ok(!n.bunk&&n.p.act===null&&n.pos.distanceTo(A.table)<1.2, 'put somewhere else, the bed lets go');
// 6. up by themselves
last.clear(); worst=0; await run(260,()=>{watch();return !N[2].bunk;},.05); ok(!N[2].bunk&&worst<.25, 'the third gets up without being asked', worst.toFixed(3)+' '+where);
