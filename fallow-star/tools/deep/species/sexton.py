"""Sexton, 9 m: walks the Rootway on four stilts of cane under a robe of hanging moss, with a head like a bell flower bowed down, and swings a censer of pollen in front of it on a long green chain. Nobody has seen what is under the robe"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from leafy import *
from sculpt import rc,noise,smin,smax,ell
b=Beast('sexton'); rg=np.random.default_rng(9); H=5.6
b.bone('root',(0,0,H),(0,.2,H+.9)); b.chain('neck',[(0,.10,H+1.0),(0,.35,H+1.75),(0,.95,H+2.30),(0,1.60,H+2.25)],'root'); b.bone('head',(0,1.60,H+2.25),(0,1.95,H+1.55),'neck_02')
al=b.along('neck')
def f(x,y,z):
    z=z-H; d=ell(x,y,z,(0,0,.35),(.62,.52,1.05)); d=smin(d,ell(x,y,z,(0,.05,1.0),(.80,.44,.34)),.30); Q=path([(0,.05,.95),(0,.30,1.75),(0,.92,2.28),(0,1.55,2.26)],9)
    for i in range(8): d=smin(d,rc(x,y,z,Q[i],Q[i+1],.26-.017*i,.26-.017*(i+1)),.05)
    return d
b.sculpt('bark',lambda x,y,z:f(x,y,z)+.03*noise(x,y,z,3.4,3)-.02*np.abs(noise(x,y,z,7.,6)),(-1.1,-.75,H-.8),(1.1,1.85,H+2.65),.042,8000,True,w=lambda v:{**{a:c*ss(H+1.1,H+1.5,v[:,2]+.4*v[:,1]) for a,c in al(v).items()},'root':1-ss(H+1.1,H+1.5,v[:,2]+.4*v[:,1])})
# the head: a hood of five sepals over a bell of petals, looking at the floor; a lit clapper
c=A(0,1.62,H+2.22); D=unit(A(0,.34,-1)); X_=A(1,0,0); Y_=np.cross(D,X_)
for i in range(6):
    a=i*pi/3+.3; o=X_*math.cos(a)+Y_*math.sin(a); petal(b,'bell',c+o*.16+D*.02,o*.95+D*.75,o-D*.3,1.60,.48,1.05,-.30,name=f'bell{i}',parent='head',nb=3,rows=26,cols=17,shape=lambda v:np.maximum(np.sin(np.clip(v*.80+.12,0,1)**.8*pi),0)**.65,wav=.02,wn=4,ph=i,th=.035,dens=1.2)
for i in range(5): a=i*2*pi/5; o=X_*math.cos(a)+Y_*math.sin(a); petal(b,'leaf',c+o*.10-D*.10,o*1.1+D*.4,-D,.95,.26,1.1,.3,'head',rows=16,cols=11,th=.025,ph=i)
b.tube('stem',path([c,c+D*.6,c+D*1.15],12),.05*np.ones(12),8,'head'); b.ball('lamp',c+D*1.30,.20,20,14,'head',1.0,sq=(1,1,1.25),ax=D)
for i in range(9): a=i*.7; o=X_*math.cos(a)+Y_*math.sin(a); Q=path([c+D*.3,c+D*.8+o*.15,c+D*1.25+o*.42],9); b.tube('stem',Q,.014,5,'head',.6); b.ball('anther',Q[-1],.045,9,7,'head',.8,sq=(1,1,1.6))
# the robe: two layers of moss
drape(b,'moss','robe','root',H+1.12,H-3.6,.62,1.55,ng=8,nb=6,pleats=15,deep=.17,seed=2,th=.03,rows=56,cols=161,sq=(1.05,.9),fall=1.25,hem=.42)
P=[]; N=[]
for i in range(620): a=rg.uniform(0,2*pi); q=rg.uniform(0,1)**.8; r=.62+(1.55-.62)*q**1.25; z=H+1.12-4.72*q; P.append(A(r*1.05*math.cos(a),r*.9*math.sin(a),z)); N.append(A(math.cos(a),math.sin(a),-.2))
wr=lambda p:f"robe{int((math.atan2(p[1]/.9,p[0]/1.05)/(2*pi)*8)%8)}_{min(5,max(0,int((H+1.12-p[2])/4.72*6))):02d}"
for p,n in zip(P,N): L=rg.uniform(.30,.85); b.spike('strand',p,p+A(n[0]*.14,n[1]*.14,-L),.036*rg.uniform(.6,1.3),A(n[0]*.08,n[1]*.08,0),4,4,wr(p),.55,.45)
for i in range(16): a=rg.uniform(0,2*pi); p=A(.80*math.cos(a),.44*math.sin(a)+.02,H+1.20+rg.uniform(-.05,.1)); petal(b,'leaf',p,(math.cos(a),math.sin(a),.25),(0,0,1),rg.uniform(.35,.7),.16,1.0,.3,'root',rows=11,cols=7,th=.015,ph=i)
for i in range(7): a=.5+i*.37; b.ball('anther',(.7*math.cos(a+2),.35*math.sin(a+2),H+1.32),.05,8,6,'root',.6)
# canes
n0=len(b.parts)
for i,(x,y,fx,fy) in enumerate([(.34,.30,.95,1.35),(.34,-.30,.95,-1.30)]):
    K=[(x,y,H-.2),(x+.24,y*1.8,H-2.0),(fx*.82,fy*.80,H-3.9),(fx,fy,.12)]; nm=f'leg{i}_R'; b.chain(nm,K,'root'); Q=path(K,64); t=np.linspace(0,1,64); R=(.125*(1-.50*t))*(1+.28*np.exp(-(((t*9)%1-.02)/.05)**2)+.28*np.exp(-(((t*9)%1-.98)/.05)**2)); b.tube('cane',Q,R,12,b.along(nm),1.1)
    for k in range(3): q=Q[int(18+k*13)]; petal(b,'leaf',q,(rg.uniform(-.5,1),rg.uniform(-1,1),.5),(0,0,1),.55,.07,.9,.3,f'{nm}_{min(2,k):02d}',rows=10,cols=5,th=.010)
    for k in range(5): a=k*1.257; b.tube('cane',path([A(fx,fy,.24),A(fx+.16*math.cos(a),fy+.16*math.sin(a),.10),A(fx+.34*math.cos(a),fy+.34*math.sin(a),.02)],7),.045*(1-.7*np.linspace(0,1,7)),6,f'{nm}_02',.7)
# arms: long, folded in front, holding the chain
K=[(.72,.10,H+.98),(1.02,.75,H+.05),(.55,1.75,H-.05),(.10,2.20,H+.18)]; b.chain('arm_R',K,'root'); Q=path(K,40); t=np.linspace(0,1,40); b.tube('cane',Q,.095*(1-.45*t)*(1+.2*np.exp(-(((t*6)%1-.5)/.08)**2)),10,b.along('arm_R'),1.1)
for k in range(4): a=-.5+k*.35; e=A(.10,2.20,H+.18); QQ=path([e,e+A(-.05+.05*k,.16,.05-.05*k),e+A(-.12,.24,-.05-.05*k),e+A(-.14,.15,-.12-.03*k)],10); b.tube('cane',QQ,.030*(1-.5*np.linspace(0,1,10)),6,'arm_R_02',.7)
for i in range(60): q=rg.uniform(.05,.75); p=Q[int(q*39)]; L=rg.uniform(.4,1.2)*(1-q*.5); b.spike('strand',p,p+A(rg.normal(0,.04),rg.normal(0,.04),-L),.034,(0,0,0),4,4,f'arm_R_{min(2,int(q*3)):02d}',.5,.45)
mirror_bones(b); b.mirror(n0)
# chain and censer
K=[A(0,2.22,H+.10-k*.55) for k in range(6)]; b.chain('cens',K,'root'); 
for k in range(24): p=A(0,2.22,H+.08-k*.115); a=np.linspace(0,2*pi,11)[:-1]; R_=.045; ring=np.stack([(R_*np.cos(a) if k%2 else 0*a),(0*a if k%2 else R_*np.cos(a)),.075*np.sin(a)],1)+p; b.tube('chain',np.vstack([ring,ring[:2]]),.013,5,b.along('cens'),.5)
e=K[-1]; b.sculpt('pod',lambda x,y,z:smax(smax(ell(x,y-e[1],z-e[2]+.30,(0,0,0),(.36,.36,.44)),-ell(x,y-e[1],z-e[2]+.30,(0,0,0),(.29,.29,.37)),.02),-(np.abs(np.sin(np.arctan2(y-e[1],x)*4+(z-e[2])*3))-.62)*-.12*1.0 if False else -(.11-np.abs(((np.arctan2(y-e[1],x)*4/pi+(z-e[2])*2.2)%1)-.5)*.5-.35*np.abs(z-e[2]+.30)*.4),.02),(-.42,e[1]-.42,e[2]-.80),(.42,e[1]+.42,e[2]+.18),.018,9000,False,w='cens_04',keep=1); b.ball('lamp',e+A(0,0,-.32),.20,18,12,'cens_04',.9)
def paint(T):
    P=T.p; med=fbm(P,1.6,7); fin=fbm(P,12,9,4); c,h,ro,em,tr=barkpaint(T,'7a5a44','2c1f1a','b89a78','5a7a3a','c8ccb0',.9,3); s,t=T.s,T.t
    g=lambda n,q:put5(T,n,(c,h,ro,em,tr),q); rng=np.exp(-(((t*9)%1-.0)/.05)**2)+np.exp(-(((t*9)%1-1.)/.05)**2); cn=mix(np.broadcast_to(hx('8f9a4c'),c.shape),hx('c9c26e'),np.clip(.5+med,0,1)); cn=lay(cn,'4a4a22',rng*.7); cn=lay(cn,'6a4a2c',ss(.15,.5,fbm(P,3.,31))*.5)
    mo=mix(np.broadcast_to(hx('33502a'),c.shape),hx('9db45e'),np.clip(.45+.8*med+.5*fin,0,1)); mo=lay(mo,'d6d890',ss(.75,1.,t)*.35); st=mix(np.broadcast_to(hx('40602e'),c.shape),hx('b8c678'),ss(.0,1.,s)); 
    for n,q in {'cane':(cn,.004*rng+.0015*fin,.40+.1*fin,0*h,.15+0*h),'moss':(mo,.03*np.abs(fbm(P,9,21,3)),.92+0*h,0*h,.45+0*h),'strand':(st,0*h,.9+0*h,0*h,.55+0*h),'leaf':leafpaint(T,'7fa84c','3a5a2c','d0e090',None,7,.8,4),'bell':petalpaint(T,'f4e4b0','b070c0','5a2a8a','3a1460',22,.6,5,.35,'7a3aa0','e8c8f4'),'stem':stempaint(T,'b8c878','6f8a48','eef0c0',1.,6)}.items(): c,h,ro,em,tr=g(n,q)
    for n,k,e in(('lamp','ffdc90',.85),('anther','ffb850',.5)): m=T.is_(n); c[m]=hx(k); em=np.where(m,e,em); tr=np.where(m,.7,tr); ro=np.where(m,.35,ro)
    m=T.is_('pod')|T.is_('chain'); pc,ph,pr,_,_=barkpaint(T,'a8742e','4a2c12','e8c070',None,None,3.,8); c[m]=pc[m]; h=np.where(m,ph*.5,h); ro=np.where(m,.42,ro); return c,h,ro,em,tr
def put5(T,n,a,q): m=T.is_(n); c=a[0]; c[m]=q[0][m]; return (c,)+tuple(np.where(m,u,v) for u,v in zip(q[1:],a[1:]))
run(b,paint,[((9.5,12.5,7.0),(0,.5,4.4),38),((2.2,7.6,4.6),(0,1.2,6.4),42),((-8,-9,8),(0,.3,4.4),38)],size=2048,ao=1.0,light=dict(sky=(.16,.18,.18),sky_e=1.5))
