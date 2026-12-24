"""Abyssal Cathedral, 15 m across the wings and more: a filter feeder. Arched mouth with fourteen porous plates, translucent slate skull with windows and ridges, rust-mottled wings, chains of small cyan lights under the belly."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from beast import *
b=Beast('cathedral'); n_=noise
T=[(4.75,2.05,.80,.62,.34),(4.45,2.40,1.02,.84,.30),(3.9,2.66,1.26,1.06,.24),(3.0,2.74,1.44,1.24,.18),(1.8,2.50,1.46,1.32,.10),(.4,2.05,1.28,1.24,.04),(-1.2,1.50,1.02,1.05,.0),(-2.8,.98,.74,.78,.0),(-4.4,.52,.44,.46,.04),(-6.0,.24,.22,.22,.12),(-7.6,.10,.09,.09,.22),(-8.6,.02,.02,.02,.28)]
base=body(T,2.35)
def lip(x,z): up=4.62-.085*x*x-.02*np.abs(x)**3; lo=4.30-.16*x*x; k=ss(-.15,.35,z-.12-.03*x*x); return lo+(up-lo)*k
PITS=[(1.80,2.70,1.30,.42,.50,.30),(.62,3.35,1.72,.36,.34,.16),(1.05,2.35,1.68,.24,.42,.16),(.32,2.35,1.74,.18,.44,.16),(1.80,1.75,1.12,.22,.42,.20),(.72,1.40,1.60,.20,.46,.14),(1.32,3.70,1.30,.26,.26,.16),(2.36,3.0,.78,.16,.38,.22)]
RD=[path(p,14) for p in([(.02,4.45,1.30),(.10,3.4,1.66),(.06,2.0,1.60),(.10,.2,1.30),(.05,-1.6,.95)],[(.95,4.20,1.12),(1.02,3.2,1.48),(.62,2.0,1.60),(.55,.6,1.33),(.40,-1.2,.98)],[(1.85,3.75,.78),(1.98,2.7,1.02),(1.35,1.8,1.32),(1.10,.6,1.18),(.75,-1.0,.92)],[(2.35,3.2,.45),(2.30,2.2,.62),(1.95,1.0,.78),(1.45,-.4,.70)],[(1.62,2.20,1.38),(1.10,2.75,1.60),(1.15,3.25,1.45),(1.65,3.30,1.20),(2.05,2.75,1.0),(1.95,2.30,1.05),(1.62,2.20,1.38)])]
def f(x,y,z):
    a=np.abs(x); d=base(x,y,z); d=smin(d,ell(a,y,z,(1.75,2.65,.72),(.85,1.05,.55)),.35)
    for P in RD:
        for i in range(len(P)-1): d=smin(d,rc(a,y,z,P[i],P[i+1],.085,.085),.24)
    for c in PITS: d=smax(d,-ell(a,y,z,c[:3],c[3:]),.16)
    d=smax(d,y-lip(x,z),.16); c=base(x,np.minimum(y,4.2),z)+.27+.10*ss(3.5,1.,y); c=np.maximum(c,.9-y); d=smax(d,-c,.12)
    for k in(-1,1): pass
    rim=np.abs(np.maximum(base(x,y,z)+.12,-9))+0; e=np.sqrt((y-lip(x,z)+.10)**2+rim**2)-.115; d=smin(d,e,.12); return d+.022*n_(a*1.6,y*.6,z*1.6,1.5,3)
b.bone('root',(0,1.2,0),(0,2.2,0)); b.bone('head',(0,2.2,0),(0,4.4,0),'root'); b.chain('spine',[(0,1.2,0),(0,0,0),(0,-1.4,0),(0,-2.8,0),(0,-4.2,.04),(0,-5.6,.10),(0,-7.0,.18),(0,-8.6,.28)],'root')
bw=lambda v:{**{k:a*(1-ss(.9,2.3,v[:,1])) for k,a in b.along('spine')(v).items()},'head':ss(2.0,3.4,v[:,1]),'root':ss(.9,2.3,v[:,1])*(1-ss(2.0,3.4,v[:,1]))}
b.sculpt('skin',f,(-3.2,-8.7,-1.7),(3.2,5.2,2.1),.055,42000,True,st=lambda v:np.stack([(4.8-v[:,1])/13.5,np.arctan2(v[:,0],v[:,2])/6.2832+.5],1),w=bw)
# the plates: hung across the arch, each a leaf with a curl, the outer ones shorter
for i in range(14):
    u=(i+.5)/14*2-1; x=2.18*np.sign(u)*abs(u)**.94; ro=1.0-.05*x*x; top=.34+.98*math.sqrt(max(.04,1-(x/2.62)**2)); bot=.30-.92*math.sqrt(max(.04,1-(x/2.55)**2)); y0=3.98-.115*x*x; Lz=top-bot
    v,q=np.linspace(0,1,20),np.linspace(0,1,8); Q,Vv=np.meshgrid(q,v); w=.34*np.sin(np.pi*np.clip(Vv*.93+.05,0,1))**.75*(1-.30*Vv)+.015; tw=.95+.30*u; X=x+(Q-.5)*w*math.cos(tw)+.13*np.sin(Vv*3.1)*(u+.35); Yy=y0-(Q-.5)*w*math.sin(tw)*1.6-.34*np.sin(Vv*np.pi)+.06*np.sin(Q*np.pi); Z=top-Lz*Vv
    b.sheet('plate',np.stack([X,Yy,Z],-1),.045*(1-.6*np.abs(Q*2-1)**2)+.004,'head',1.5,np.stack([Q,Vv],-1))
# wings
n0=len(b.parts); R=46; C=30; v,q=np.linspace(0,1,R),np.linspace(0,1,C); U,Vv=np.meshgrid(q,v); X=.85+9.3*Vv; le=2.75-.95*Vv**1.3-3.1*Vv**3.0; te=-2.35+1.05*np.sin(Vv*np.pi*.8)-1.35*Vv**2; te=le-np.maximum((le-te)*np.sqrt(np.clip(1-Vv**3.2,0,1)),.03); te=te+(.05*np.sin(Vv*34)+.03*np.sin(Vv*81))*(1-Vv)*Vv*3; Yy=le+(te-le)*U; Z=.22+1.95*np.sin(np.clip(Vv*1.18,0,1.2)*np.pi*.86)*Vv**.35*.9-1.25*Vv**2.2-.35*np.sin(U*np.pi)*Vv*(1-Vv)*2+.10*np.sin(U*7+Vv*5)*Vv*U; th=(.42*(1-Vv)**1.6+.05*(1-Vv)+.012)*np.interp(U,[0,.06,.18,.5,1],[.25,1,.8,.38,.05])
b.chain('wing_R',[(1.3,.9,.3)]+[(.85+9.3*t,float(np.interp(t,v,(le*.65+te*.35)[:,0])),float(np.interp(t,v,Z[:,8]))) for t in(.18,.38,.58,.78,1.)],'root'); b.chain('wing_L',[(-p[1][0],p[1][1],p[1][2]) for p in b.bones if p[0].startswith('wing_R')]+[(-b.bones[-1][2][0],b.bones[-1][2][1],b.bones[-1][2][2])],'root')
def ww(v): w=b.along('wing_R')(v); k=ss(1.4,2.6,v[:,0]); o={a:c*k for a,c in w.items()}; o['root']=1-k; return o
b.sheet('wing',np.stack([X,Yy,Z],-1),th,ww,1.15,np.stack([U,Vv],-1))
flipper(b,'pel',(.80,-2.7,-.05),(.80,-.55,-.12),(-.35,-1,0),3.1,lambda v:(1.35*np.sin(np.pi*np.clip(v*.72+.2,0,1))**.9)*np.sqrt(max(0,1-v**5))+.01,.12,'pel_R',22,14,.55,-.06,parent='spine_03')
for p in b.bones[:]:
    if p[0].startswith('pel_R'): b.bone(p[0].replace('_R','_L'),p[1]*[-1,1,1],p[2]*[-1,1,1],p[3])
b.mirror(n0)
CH=[path(p,60) for p in([(1.95,3.0,-.80),(1.70,1.8,-1.12),(1.45,.6,-1.10),(1.12,-.8,-.92),(.80,-2.2,-.70)],[(1.25,3.6,-1.0),(1.10,2.4,-1.28),(.95,1.0,-1.26),(.78,-.4,-1.08),(.55,-2.0,-.80),(.30,-3.8,-.50)],[(.55,3.2,-1.15),(.48,1.6,-1.30),(.42,0,-1.18),(.36,-1.6,-.95),(.22,-3.4,-.62),(.10,-5.4,-.22)],[(2.30,2.2,-.30),(2.05,.9,-.55),(1.60,-.5,-.62)])]
def paint(T):
    P=T.p; sk=T.is_('skin'); A=P*[1,1,1]; A=np.stack([np.abs(P[:,0]),P[:,1],P[:,2]],1); big=fbm(P,.55,5); med=fbm(P,2.2,9); fine=fbm(P,9,13,4); mic=fbm(P,38,17,3); fl=np.stack([A[:,0]*1.6+big*.8,A[:,1]*.55,A[:,2]*1.6+big*.8],1); fib=ridged(fl,2.2,21,5); fib2=ridged(np.stack([A[:,0]*5,A[:,1]*.9,A[:,2]*5],1),1.6,31,4)
    top=ss(-.2,.7,T.n[:,2]); d1,d2,_=cell(P,5.5,3); d3,_,_=cell(P,17,4); crust=ss(.46,.20,d3)*ss(.15,.55,med+.35*top); h=.030*fib+.010*fib2+.0045*fine+.009*crust+.0016*mic
    c=np.broadcast_to(hx('4a5863'),(len(P),3)).copy(); c=lay(c,'8a97a3',fib*.75*top+.12); c=lay(c,'b7b7b4',ss(.6,.95,fib)*top*.65); c=lay(c,'6b5a50',ss(.05,.55,big+.4*med)*.5); c=lay(c,'22313d',ss(.1,-.7,T.n[:,2])*.78); c=lay(c,'9a7f69',crust*.8); c=lay(c,'1b2731',ss(.5,.1,fib)*.45); c=lay(c,'2c3a52',ss(-2.5,-7,P[:,1])*.5)
    inn=sk&(base(*P.T.astype(F))<-.20)&(P[:,1]>.8)&(np.min([((A-np.array(q[:3]))**2).sum(1)/max(q[3:])**2 for q in PITS],axis=0)>1.6); c=np.where(inn[:,None],mix(np.broadcast_to(hx('2a2320'),c.shape),hx('6d4a3c'),np.clip(.4+med,0,1)*.7),c); pit=np.exp(-np.min([(((A-np.array(q[:3]))/np.array(q[3:]))**2).sum(1) for q in PITS],axis=0)*1.1); c=lay(c,'1e2c3b',pit*.8*sk); em=0*h
    ro=.42+.2*crust-.10*fib; tr=.22+.3*top*0+.18*fib
    for L in CH:
        from scipy.spatial import cKDTree
        d,i=cKDTree(L).query(A,k=1); l=np.exp(-(d/.022)**2)*.0; kd=cKDTree(np.array([L[j]+[0,0,0] for j in range(0,60,5)])).query(A,k=1)[0]; seg_=np.min([np.linalg.norm(np.cross(A-L[j],unit(L[min(j+3,59)]-L[j])),axis=1)+9*(np.abs(((A-L[j])@unit(L[min(j+3,59)]-L[j]))-.0)>.35) for j in range(0,60,3)],axis=0); m=sk&(T.n[:,2]<.25)&(P[:,1]<3.4); g=(np.exp(-(seg_/.026)**2)*.42+np.exp(-(kd/.060)**2))*m*(d<.6); em=np.maximum(em,g)
    c=lay(c,'8ffcf0',np.clip(em*1.4,0,1))
    w=T.is_('wing')|T.is_('pel'); s,t=T.s,T.t; pel=T.is_('pel'); rad_=np.stack([s*1.4+fbm(P,.7,41,2)*.22,t*13+fbm(P,.9,43,3)*1.6,0*s],1); st1=ridged(np.stack([s*2.2+med*.25,t*22+big*2.2,0*s],1),1.0,51,5); blot=fbm(np.stack([s*2.6+med*.35,t*34+big*2.6+s*3,0*s],1),1.,57,4); cw=np.broadcast_to(hx('33424c'),c.shape).copy(); cw=lay(cw,'8a4a2c',ss(-.10,.28,blot)*ss(.05,.2,s)*(1-.35*pel)*.95); cw=lay(cw,'c58a5c',ss(.28,.62,blot)*ss(.08,.3,s)*.8*(1-.6*pel)); cw=lay(cw,'20303a',ss(.55,.2,st1)*.6); cw=lay(cw,'8f9bb0',ss(.075,.0,s)*.85); cw=lay(cw,'1d2830',ss(.9,1.,s)*.6); cw=np.where(pel[:,None],lay(cw,'4f7488',.55),cw); hw=.022*st1+.006*fine+.002*mic; c[w]=cw[w]; h=np.where(w,hw,h); ro=np.where(w,.40+.1*st1,ro); tr=np.where(w,ss(.02,.3,s)*(.35+.65*t)*(.55+.45*ss(-.1,.4,blot)),tr)
    p=T.is_('plate'); q=np.stack([(s-.5)*.42*9+T.x*3,t*1.75*7.5,T.x*4],1); e1,e2,ci=cell(q*np.array([1.9,1.6,1.]),1.5,61,.85); wall=e2-e1; hole=(wall>.17)&(np.abs(s-.5)<.40)&(t>.05)&(t<.965); cp=mix(np.broadcast_to(hx('7f7a62'),c.shape),hx('e0d8bd'),ss(.30,.02,wall)); cp=lay(cp,'5a4a3a',ss(.5,1.,t)*.25+.2*ss(0,.5,med)); c[p]=cp[p]; h=np.where(p,.012*ss(.25,.0,wall),h); ro=np.where(p,.5,ro); tr=np.where(p,np.where(hole,1.,.6),np.minimum(tr,.85)); return c,h,ro,em,tr
run(b,paint,[((6.5,11.5,-3.4),(-1.5,1.4,.5),32),((11,-9,6),(0,-1,0),34),((3.2,9.5,-.4),(0,3.6,.3),50),((0,1,24),(0,-1.5,0),38)],ao=1.6)
