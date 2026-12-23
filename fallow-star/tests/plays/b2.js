// The way down: gate, 120 m of tunnel, blast door, lift with its gates, upper hall to lower hall, silo door and access arm. Walked without help from the map.
const E=g.earth, L=g.la, P=g.p, V=(x,y,z)=>new T.Vector3(x,y,z); await g.jump('gate'); L.cleared=true; L.blastOk=true; await run(2);
const seed=(()=>{let a=5;return()=>(a=(a*16807)%2147483647)/2147483647})(); let n=0; const loc=()=>L.l(P.pos.clone()); let low=9;
const tick=async()=>{ const dt=1/60*(1+(seed()-.5)*.25); g.frame(dt); if(++n%40===0)await new Promise(r=>setTimeout(r)); return dt; };
const go=async(x,y,lim=30,run_=false)=>{ let t=0; while(t<lim){ const c=loc(),dx=x-c.x,dz=-y-c.z,d=Math.hypot(dx,dz); if(d<.3)break; const w=L.w(V(x,0,-y)); P.yaw=Math.atan2(-(w.x-P.pos.x),-(w.z-P.pos.z)); g.input.tMove={x:0,y:1}; if(run_)g.input.tDown.add('run'); t+=await tick(); if(g.fallK>0){say('FELL at',loc().toArray().map(q=>+q.toFixed(2)));break;} } g.input.tDown.delete('run'); g.input.tMove={x:0,y:0}; const c=loc(); return{t:+t.toFixed(1),x:+c.x.toFixed(2),y:+(-c.z).toFixed(2),h:+c.y.toFixed(2)}; };
const wait=async(s,f)=>{let t=0;while(t<s){t+=await tick();if(f&&f())return +t.toFixed(1)}return f?-1:s};
say('gate',loc().toArray().map(q=>+q.toFixed(2)),L.gate.map(d=>d.t)); L.gate.forEach(d=>d.set(true)); say('gate opens in',await wait(20,()=>L.gate[0].t===1)); let r=await go(0,8,20); say('inside the gate',r); r=await go(0,112,60,true); say('tunnel',r); ok(r.y>111&&r.h<-10,'walked down the tunnel'); if(!L.blast.open)L.openBlast(); const bt=await wait(30,()=>L.blast.t===1); say('blast door opens in',bt,'s'); ok(bt>2,'blast door opens slowly');
r=await go(0,118.8,10); r=await go(0,122.5,10); ok(r.y>122&&Math.abs(r.h+12)<.1,'over the blast sill',r); for(const s of[-2.6,2.6]){await go(s,117.5,10);const q=await go(s,123,14);ok(q.y>122.5&&Math.abs(q.h+12)<.1,'over the sill beside the jamb '+s,q);}
r=await go(0,142.5,30); say('upper lift lobby',r,'lift',L.lift?.position?.y,L.liftDoors.up.t); const wt=await wait(25,()=>L.liftDoors.up.t>.98); say('lift doors open after',wt); r=await go(0,146.4,12); ok(r.y>146,'into the lift',r);

// down in the car: gates close first, the ride is smooth, the car lines up with the lower floor
L.callLift(-32); let gt=0,mv=0,vm=0,am=0,pv=0,py=L.lift.y,rel=0,t0=0; for(let t=0;t<60&&(L.lift.moving||t<1);){const d=await tick();t+=d;t0=t;const v=(L.lift.y-py)/d;py=L.lift.y;if(Math.abs(v-pv)>am){am=Math.abs(v-pv);L._at=[+t.toFixed(2),+pv.toFixed(3),+v.toFixed(3),L.lift.y];}pv=v;vm=Math.max(vm,Math.abs(v));if(!mv&&Math.abs(v)>.01){mv=t;gt=L.liftGates?Math.max(...Object.values(L.liftGates).map(q=>q.t??0)):-1} if(Math.abs(v-pv)>.1&&0)say('jolt',t,v,pv);rel=Math.max(rel,Math.abs(loc().y-L.lift.y)); if(g.fallK>0){say('FELL in the lift');break;}}
say('lift: starts after',+mv.toFixed(1),'s, gates open then by',gt,', top speed',+vm.toFixed(2),'m/s, hardest step',+am.toFixed(3),L._at,'arrives after',+t0.toFixed(1),'s; feet against the car floor',+rel.toFixed(3)); ok(L.lift.y===-32||Math.abs(L.lift.y+32)<.01,'arrives',L.lift.y); ok(rel<.06,'the rider stays on the car floor',+rel.toFixed(3)); await wait(6,()=>L.liftDoors.dn.t>.98); r=await go(0,152,12); ok(r.y>151.6&&Math.abs(r.h+32)<.1,'out into the lower hall',r);
// lift away: neither landing lets anybody into the shaft
L.callLift(-12); await wait(40,()=>!L.lift.moving); r=await go(0,147,5); ok(r.y>148.5&&!g.fallK,'the empty shaft stays shut',r); r=await go(0,155,10);
// the long corridor to the silo
r=await go(0,212,40,true); r=await go(0,225.6,14); say('silo landing',r); r=await go(0,226.3,8); ok(!g.fallK&&Math.abs(r.h+32)<.15,'silo gallery',r); say('arm',L.armK,'rail',L.railK); r=await go(0,232.2,10); say('along the arm',r); ok(!g.fallK&&r.h>-32.4,'on the access arm or held at its rail',r);
// beside the arm: is there a rail?
for(const s of[-2.2,2.2]){ P.enter(E.space,L.w(V(s,-31.9,-225.4)),0); await wait(.5); const q=await go(s,231,4); ok(!g.fallK&&q.h>-32.4,'the gallery edge holds at '+s,q); }
// the arm away: the rail comes up
L.armTo=1; await wait(14,()=>L.armK>.98); P.enter(E.space,L.w(V(0,-31.9,-225)),0); await wait(3); r=await go(0,230,5); ok(!g.fallK&&r.h>-32.4,'the gate rail holds when the arm is away',{...r,rail:L.railK});
// and if somebody does go over: back on firm ground
const f0=loc(); P.pos.copy(L.w(V(0,-33.5,-230.5))); P.vel.set(0,0,0); let back=-1; back=await wait(12,()=>P.grounded&&g.fallK===0&&loc().y>-32.3); ok(back>0,'a fall into the silo ends on firm ground',[back,loc().toArray().map(q=>+q.toFixed(1))]);
