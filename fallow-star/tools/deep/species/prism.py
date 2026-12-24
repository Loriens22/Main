"""Prism Architect, 1.4 m: feather-like mineral plates with a copper, blue and violet sheen, an ant's head with large facetted eyes and whip antennae, six plated legs, two fine arms with four long fingers."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('prism'); T=[(.52,.10,.09,.09,.58),(.36,.17,.12,.13,.60),(.12,.21,.14,.16,.61),(-.15,.21,.14,.16,.60),(-.42,.15,.10,.12,.57),(-.62,.07,.05,.06,.53),(-.72,.02,.02,.02,.50)]; base=body(T,2.2); HC=(0,.72,.555)
b.bone('root',(0,0,.60),(0,.28,.60)); b.bone('head',(0,.48,.58),(0,.86,.50),'root'); b.chain('spine',[(0,0,.60),(0,-.24,.59),(0,-.48,.55),(0,-.78,.48)],'root')
LP=[[(.17,.24,.56),(.40,.40,.63),(.50,.50,.29),(.55,.56,.02)],[(.18,.00,.55),(.47,-.02,.64),(.61,.00,.31),(.66,.02,.02)],[(.15,-.24,.54),(.44,-.42,.61),(.58,-.55,.29),(.63,-.60,.02)]]; AP=[(.11,.42,.50),(.27,.62,.44),(.22,.90,.40),(.15,1.05,.29)]
def f(x,y,z):
    a=np.abs(x); d=base(x,y,z); d=smin(d,ell(x,y,z,(0,.56,.575),(.085,.10,.085)),.05); d=smin(d,ell(x,y,z,HC,(.125,.145,.105)),.035); d=smin(d,ell(a,y,z,(.052,.83,.495),(.045,.085,.075)),.04); d=smin(d,ell(a,y,z,(.105,.755,.575),(.045,.055,.05)),.03); d=smax(d,-ell(x,y,z,(0,.90,.475),(.016,.06,.07)),.012); d=smax(d,-ell(x,y,z,(0,.74,.665),(.014,.12,.03)),.015)
    for q in LP: d=smin(d,rc(a,y,z,q[0],np.array(q[0])*.6+np.array(q[1])*.4,.075,.05),.045)
    d=smin(d,rc(a,y,z,AP[0],np.array(AP[0])*.6+np.array(AP[1])*.4,.045,.03),.03)
    for k in range(7): d=d+.006*np.exp(-((y-.42+k*.16)/.014)**2)*ss(.62,.55,z)
    return d+.003*noise(x,y,z,18.,2)
hw=env(b,{'root':.3,'spine':.26,'head':.17}); b.sculpt('skin',f,(-.6,-.76,.3),(.6,1.02,.82),.0105,20000,True,w=hw); rg=np.random.default_rng(4)
S=dome([(.60,.10,.08,.60),(.46,.175,.13,.615),(.25,.245,.185,.63),(-.02,.27,.20,.635),(-.28,.235,.17,.62),(-.52,.15,.11,.58),(-.80,.06,.05,.53)])
rows_=[(-.50,.34),(-.38,.42),(-.25,.46),(-.11,.46),(.03,.43),(.16,.38),(.28,.33),(.39,.29),(.48,.22)]
for j,(y,L) in enumerate(rows_):
    n=7 if j<6 else 6
    for i in range(n):
        a0=(i-(n-1)/2)/((n-1)/2)*.94+(.07 if j%2 else -.07)*(1 if i<n/2 else -1); q=rg.uniform(-1,1,4); k=abs(a0); plate(b,'fea',S,a0+.03*q[0],y+.02*q[1]+.04*k,.165*(1.12 if j>5 else 1),L*(1+.10*q[2])*(1+.15*k),.010,.004+.010*(j/7),.016+.016*(1-k),.030*(1+.5*q[3])+.02*k,.0075,hw,2.6,.55,.02,j*10+i,18,11,1.35,.60,.05*np.sign(a0)*k)
S2=dome([(.90,.085,.05,.515),(.84,.12,.09,.525),(.72,.135,.118,.55),(.60,.115,.105,.565),(.48,.12,.115,.57)])
for y,a0,da,L in((.60,.5,.42,.17),(.60,-.5,.42,.17),(.69,.42,.38,.15),(.69,-.42,.38,.15),(.79,.36,.34,.14),(.79,-.36,.34,.14),(.875,.42,.36,.11),(.875,-.42,.36,.11)): plate(b,'fea',S2,a0,y,da,L,.006,.004,.012,.008,.006,'head',2.2,.8,.05,int(y*100),12,11,1.2,.55)
n0=len(b.parts)
for i,q in enumerate(LP):
    par='root' if i<2 else 'spine_00'; seglimb(b,'leg',f'leg{i}_R',q,[.050,.043,.036,.030],par,14,.22,.62,None,None,1.,4,.12,i*5+1,.05,'thorn',last=[(-.1,.5),(-.02,.7),(.06,.8),(.4,1.3),(.7,1.2),(.9,1.),(1.,1.),(1.02,.5)]); q=[np.array(p) for p in q]
    for A,B_,rr,nm,k in((q[0],q[1],(.054,.056),f'leg{i}_R_00',2),(q[1],q[2],(.062,.066),f'leg{i}_R_01',3),(q[2],q[3],(.050,.036),f'leg{i}_R_02',2)):
        Q=A+(B_-A)*np.linspace(0,1,24)[:,None]; R=np.linspace(*rr,24)*(1+.30*np.sin(np.linspace(0,1,24)**.75*pi)*(nm[-1]=='1')); up=np.array([1,.15,.35])
        for m in range(k): scute(b,'fea',Q,R,m/k*.82,min(1.02,m/k*.82+1.25/k),nm,1.9,.16,.28,.05,.30,up,.007,11,19,1.15,1.0)
        for s_ in(-1,1):
            for e in range(3): t=.35+.25*e; d=unit(B_-A); o=A+(B_-A)*t; sd=unit(np.cross(d,up)); b.spike('thorn',o+sd*s_*rr[0]*.95,o+sd*s_*rr[0]*1.6+d*.05,.007,k=5,n=3,w=nm,dens=.7)
    toes(b,'toe','claw',q[3]+[-.005,.0,.03],(.3,1,0),3,.075,.0145,f'leg{i}_R_02',.7,rings=3,cl=.6,arch=.35,drop=.35,k=7)
b.chain('arm_R',AP,'root'); Q=[np.array(p) for p in AP]
for i in range(3):
    A,B_=Q[i],Q[i+1]; seglimb(b,'arm',f'tmp{i}',[A,B_],[(.027,.022,.019)[i],(.021,.018,.017)[i]],None,12,.34,.6,None,None,1.,3,.10,i+40,.06,'thorn'); C=A+(B_-A)*np.linspace(0,1,16)[:,None]; scute(b,'fea',C,np.full(16,(.029,.024,.021)[i]),.12,.86,f'arm_R_{i:02d}',1.3,.12,.15,.0,.2,(.3,0,1),.005,8,13,1.)
for p in b.parts:
    if isinstance(p['w'],str) and p['w'].startswith('tmp'): p['w']=f'arm_R_{int(p["w"][3]):02d}'
b.bones=[q for q in b.bones if not q[0].startswith('tmp')]; b.bi={q[0]:i for i,q in enumerate(b.bones)}
for i,(a,l) in enumerate([(-.45,.15),(-.05,.185),(.35,.175),(.95,.11)]):
    d=unit(np.array([-.35+a*.75,.80,-.55])); s0=Q[3]+[a*.015,.004,0]; pts=[s0,s0+d*l*.5+[0,0,.026],s0+d*l+[0,.0,-.028]]; b.chain(f'fin{i}_R',pts,'arm_R_02'); q=path(pts,15); t=np.linspace(0,1,15); b.tube('arm',q,(.0085-.0035*t)*(1+.25*np.abs(np.sin(t*3*pi))**3),7,b.along(f'fin{i}_R'),1.); e=q[-1]; dd=unit(q[-1]-q[-2]); b.spike('claw',e-dd*.004,e+dd*.04+[0,0,-.010],.0050,(0,0,-.004),6,4,f'fin{i}_R_01',.8,.8)
b.ball('eye',(.118,.775,.585),.040,28,18,'head',sq=(1,1,1),ax=(.80,.50,.25),dens=1.6); b.tube('skin',[(.085,.755,.575),(.102,.765,.580),(.112,.771,.583)],[.046,.045,.0395],20,'head')
feeler(b,'ant','ant_R',[(.045,.80,.645),(.060,.83,.80),(.11,.95,.95),(.20,1.14,.96),(.30,1.30,.86),(.36,1.36,.76)],.0075,.0014,'head',5,6,34,.8,24)
for i,(x,l,o) in enumerate([(.030,.10,.02),(.060,.08,.04),(.085,.06,.05)]): feeler(b,'palp',f'palp{i}_R',[(x,.885,.455),(x+o*.3,.905,.43),(x+o*.3,.90,.455-l)],.0075,.0028,'head',2,6,9,.7,4)
for i in range(16): y=.60+.018*i; b.spike('thorn',(.09-.003*i,y,.485),(.095-.003*i,y+.006,.450-.01*rg.uniform()),.0022,k=4,n=2,w='head',dens=.5)
mirror_bones(b); b.mirror(n0)
def paint(T):
    P=T.p; s,t=T.s,T.t; c,h,ro=skinpaint(T,'4a3226','1a100e','9a6a48',3.2,0,1.,1.); k,h2,r2=shellpaint(T,'6a4632','1e1420','c08a60',None,'7a3a26',3.,5,3,.5,.3,1.3); big=fbm(P,2.6,41); med=fbm(P,8,43); cid=cell(P,3.1,47)[2]; vein=ridged(np.stack([s*4+med*.25,t*2.2+cid*4,big],1),1.4,51,4); hue=.5+.5*np.sin(6.28*(t*.55-s*.30+big*.45+cid*.8+med*.12)); pal=[hx(q) for q in('5a3424','7a4632','4a3a7c','5b48b0','2f6fb4','46a8a8')]; q=np.clip(hue*4.999,0,4.998); i0=np.floor(q).astype(int); ir=np.array(pal,F)[i0]*(1-(q-i0))[:,None]+np.array(pal,F)[i0+1]*(q-i0)[:,None]; ir=ir.astype(F); a=ss(-.10,.42,med*.7+.6*big+.45*(cid-.5)+.10)*(.45+.55*vein); k=mix(k,ir,a*.80); edge=np.maximum(ss(.88,1.,s),ss(.90,1.,t)); k=lay(k,'b87848',edge*.55); k=lay(k,'140d12',ss(.45,.15,vein)*.45); r2=.20+.14*(1-vein)+.08*edge; c,h,ro=put(T,'fea',c,h,ro,k,h2*.7+.0016*vein,r2)
    l=shellpaint(T,'6e4234','22131a','b07a58',None,'5b3270',3.4,6,9,.6,.3,1.2); c,h,ro=put(T,'leg arm toe',c,h,ro,*l); q=skinpaint(T,'3a221c','160c0c','8a5a40',4.,5,.8,.6); c,h,ro=put(T,'ant palp thorn',c,h,ro,*q); c,h,ro=clawpaint(T,'claw',c,h,ro,'4a3028','0f0a0a'); e=T.is_('eye'); fd=cell(P,170,61); fc=np.broadcast_to(hx('0b090c'),c.shape).copy(); fc=lay(fc,'3a2438',ss(.10,.0,fd[1]-fd[0])*.7); fc=lay(fc,'5a6a90',ss(.2,.0,fd[0])*.5); c[e]=fc[e]; h=np.where(e,-.0010*ss(.14,.0,fd[1]-fd[0]),h); ro=np.where(e,.10,ro); return c,h,ro,None,0*h
run(b,paint,[((1.75,2.15,.85),(.02,.20,.45),42),((2.2,-.7,1.15),(0,-.05,.46),40),((.62,1.72,.72),(.03,.72,.52),52),((-.1,.1,3.3),(0,.05,.4),42)],ao=.3,light=dict(sky=(.16,.18,.22),sky_e=1.2))
