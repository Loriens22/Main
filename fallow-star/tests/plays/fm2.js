await g.jump('farm'); await run(1); g.p.pos.set(-30,0,30); const E=g.earth,a=E.machines[1],b=E.machines[2]; let t;
say(E.order('tractor1','route')); t=await run(700,()=>a.job==='idle'); ok(t>0,'tractor 1 drives the county route in '+t.toFixed(0)+' s',[a.status,a.v.pos.toArray().map(x=>x|0),a.v.damage.toFixed(2)]);
say(E.order('tractor1','home')); t=await run(200,()=>a.job==='idle'); ok(t>0,'home',a.v.pos.toArray().map(x=>x|0));
