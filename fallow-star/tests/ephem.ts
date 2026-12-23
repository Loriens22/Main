import * as THREE from 'three'; import { body, posOf, velOf, lambert, kepler, AU, DAY, J2000, spinQ, siteDir, sunAt } from '../src/space/bodies';
const t=(Date.UTC(2071,8,14,14)-J2000)/1000; for(const k of ['mercury','earth','mars','jupiter','saturn','neptune','moon','titan']){const b=body(k),p=posOf(b,t);console.log(k,(p.length()/AU).toFixed(3),'AU v',velOf(b,t).length().toFixed(2))}
// known check: J2000.0 Earth heliocentric distance 0.98333 AU, Mars 1.3912 AU
console.log('J2000 earth',(posOf(body('earth'),0).length()/AU).toFixed(5),'mars',(posOf(body('mars'),0).length()/AU).toFixed(4));
const mu=body('sun').GM,r1=posOf(body('earth'),t),T=700*DAY,r2=posOf(body('saturn'),t+T),L=lambert(r1,r2,T,mu)!; const k=kepler(r1,L.v1,T,mu); console.log('lambert closure km',k.r.distanceTo(r2).toFixed(3),'dv1',L.v1.clone().sub(velOf(body('earth'),t)).length().toFixed(2),'dv2',L.v2.clone().sub(velOf(body('saturn'),t+T)).length().toFixed(2));
const s=new THREE.Vector3(); sunAt('sol',r1,s); const up=siteDir(38.2,-98.6).applyQuaternion(spinQ(body('earth'),t)); console.log('sun elev at farm',(Math.asin(up.dot(s))*57.3).toFixed(1));
