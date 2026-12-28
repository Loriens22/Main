"""Round stalls for the squares of AURELIA: coffee, greengrocer, noodles, flowers. stall(b,q,x,y,k,a,sign): k 0..3, the way in for the seller lies at angle a. Used by street.py."""
import hk
_a=hk.AUTO[0]
import hs as S; import hf
hk.AUTO[0]=_a
from hh import *
from hf import STL,STO,GLB,RUB,TEA,OCH,WDK,LIN,NVY
from hs import WLT,BRS,CER,MRB,COP,GRV,RSE,PAL
SLATE='PLAIN_23282b_.7'; ZINC='PLAIN_a9b1b4_.45_.8'; LEAF='PLAIN_4f7a3a_.75'; LEAF2='PLAIN_6f9a4a_.7'; SOIL='PLAIN_3a2a20_.95'; STEM='PLAIN_5f8a42_.7'
FRUIT=[('PLAIN_c23a2a_.35',.042),('PLAIN_e08a2c_.5',.044),('PLAIN_e3c23c_.45',.040),('PLAIN_7fa83a_.4',.042),('PLAIN_6a3a5c_.4',.030),('PLAIN_b8553a_.6',.046),('PLAIN_8a5a34_.8',.048),('PLAIN_e7d9b8_.7',.040),('PLAIN_4f8a3c_.6',.060)]
PETAL=['PLAIN_d8543f_.6','PLAIN_e8b83c_.6','PLAIN_f0e9df_.6','PLAIN_b25a9a_.6','PLAIN_6f7fd0_.6','PLAIN_e98a5a_.6','PLAIN_d9d4f2_.6']
def P(r,t,z): return (r*math.cos(t),r*math.sin(t),z)
def balls(b,C,r,m,n=7):
    """many little round things in one go"""
    t=np.arange(n)*2*pi/n; Z=np.array([-.82,-.2,.52]); V=[(0,0,-1)]+[(math.sqrt(1-z*z)*math.cos(u+z),math.sqrt(1-z*z)*math.sin(u+z),z) for z in Z for u in t]+[(0,0,1)]; V=A(*V); T=[[0,1+(i+1)%n,1+i] for i in range(n)]+[[1+2*n+i,1+2*n+(i+1)%n,1+3*n] for i in range(n)]; Q=[[1+k*n+i,1+k*n+(i+1)%n,1+(k+1)*n+(i+1)%n,1+(k+1)*n+i] for k in range(2) for i in range(n)]
    C=np.asarray(C,float); N=len(V); r=np.broadcast_to(np.asarray(r,float),(len(C),)); W_=(C[:,None]+V[None]*r[:,None,None]).reshape(-1,3); uv=np.zeros((len(W_),2)); b.add(W_,[[i+k*N for i in f] for k in range(len(C)) for f in T],uv,m,True); b.add(W_,[[i+k*N for i in f] for k in range(len(C)) for f in Q],uv,m,True)
def shell(b,q,a,k,body,top,roof):
    """counter, post, roof"""
    n=(34,14,8)[q]; G=.60; a0,a1=G,2*pi-G
    b.lathe([(3.52,2.79),(3.72,2.90),(3.68,3.02),(3.2,3.19),(1.2,3.62),(.35,3.85),(0,3.90)] if q<2 else [(3.6,2.8),(3.7,3.0),(0,3.9)],roof,n,sharp=q==2)
    if q==2: b.lathe([(2.36,0),(2.36,1.08),(1.74,1.10)],body,n,a0=a0,a1=a1); return
    b.lathe([(0,2.86),(3.54,2.80)],WLT,n,flip=True); b.lathe([(2.36,.10),(2.36,1.055)],body,n,a0=a0,a1=a1); b.lathe([(2.28,0),(2.28,.10)],DK,n,a0=a0,a1=a1)
    b.lathe([(2.36,1.055),(2.56,1.06),(2.585,1.082),(2.56,1.105),(1.74,1.105),(1.72,1.082),(1.74,1.06),(1.80,1.055)],top,n,a0=a0,a1=a1); t=np.linspace(a0,a1,n+1); b.sheet(np.stack([np.stack([1.80*np.cos(t),1.80*np.sin(t),np.full(n+1,z)],-1) for z in(.0,1.06)],1),W2,None,True,to=(0,0,.5)); b.boxes([P(1.66,t_,.56) for t_ in np.linspace(a0+.12,a1-.12,16)],[(.26,.50,.03)]*16,W2,R=[Rz(t_) for t_ in np.linspace(a0+.12,a1-.12,16)]) if q==0 else None
    b.lathe([(.30,0),(.30,.04),(.13,.10),(.13,2.30),(.20,2.58),(.55,2.85)],DK,(20,8)[q]); b.boxes([P(2.08,s*G,.54) for s in(1,-1)],[(.70,.07,1.03)]*2,body,R=[Rz(s*G) for s in(1,-1)])
    [sgn(b,A(*P(3.70,t,2.92)),A(-math.sin(t),math.cos(t)),A(math.cos(t),math.sin(t)),2.5,.36,k) for t in(pi,pi/2+.15,-pi/2-.15)]
    b.lathe([(1.46,2.80),(1.46,2.72),(1.32,2.72),(1.32,2.80)],WRM,(30,10)[q],flip=True)
    for t in np.linspace(G+.28,2*pi-G-.28,9): b.col(P(2.14,t,.55),(.88,1.42,1.1),Rz(t))
    b.col((0,0,.9),(1.05,1.05,1.8)); 
    if q: return
    b.boxes([P(1.98,t,2.795) for t in np.arange(16)*pi/8],[(2.9,.05,.085)]*16,WDK,R=[Rz(t) for t in np.arange(16)*pi/8]); b.lathe([(3.40,2.74),(3.40,2.80),(3.46,2.80),(3.46,2.74),(3.40,2.74)],MT,34)
    if body==WDK or body==WLT: L=np.linspace(a0+.03,a1-.03,58); b.boxes([P(2.372,t,.575) for t in L],[(.026,.115,.92)]*58,body,R=[Rz(t) for t in L],bev=.008)
    else: [b.lathe([(2.365,z-.012),(2.385,z-.008),(2.385,z+.008),(2.365,z+.012)],body,34,a0=a0,a1=a1) for z in(.30,.52,.74)]
    b.lathe([(2.42,1.052),(2.42,1.036),(2.39,1.036)],WRM,34,a0=a0,a1=a1,flip=True)
    c=np.linspace(0,2*pi,9)[::-1]; b.lathe(np.column_stack([2.64+.019*np.cos(c),.215+.019*np.sin(c)]),BRS,40,a0=a0,a1=a1,sharp=False); L=np.linspace(a0+.1,a1-.1,12); b.rods([P(2.36,t,.17) for t in L],[P(2.64,t,.215) for t in L],.011,BRS,6)
    for i in range(9): t=pi+(i-4)*.50; S.pend(b,q,P(2.16,t,1.98),.80,(COP,BRS,DK,W)[k%4])
def shelves(b,kind):
    """round boards about the post"""
    r=b.r
    for j,z in enumerate((.72,1.06,1.40,1.74)):
        b.lathe([(.12,z-.028),(.56,z-.028),(.57,z-.014),(.56,z),(.12,z)],WLT,24); t=0.
        while t<2*pi-.2:
            c=P(.45,t,z); u=r.random(); e=(kind+j)%3
            if e==0: [b.lathe([(.022,0),(.040,.052),(.038,.052),(.02,.006),(0,.006)],CER,9,(c[0],c[1],z+h*.030)) for h in range(int(r.integers(2,5)))]; t+=.20
            elif e==1: h=r.uniform(.17,.27); b.lathe([(.036,0),(.036,h*.6),(.013,h*.8),(.013,h),(0,h)],PAL[int(r.integers(10))],9,c); t+=.19
            else: h=r.uniform(.10,.17); b.lathe([(.05,0),(.055,.012),(.055,h),(.045,h+.012)],'GLASS_clear' if u<.4 else CER,12,c); b.lathe([(.048,.0),(.048,h*.75),(0,h*.76)],PAL[int(r.integers(10))],10,c); b.lathe([(.052,h),(.052,h+.03),(0,h+.032)],[BRS,WDK,COP][int(r.integers(3))],10,c); t+=.27
def stool(b,q,X,Y,x,y,a,t,r=3.06,m=RSE,eat=1):
    c=P(r,t,0); n=(18,6)[min(q,1)]; w=(X+math.cos(a)*c[0]-math.sin(a)*c[1],Y+math.sin(a)*c[0]+math.cos(a)*c[1])
    b.lathe([(0,.725),(.175,.725),(.195,.705),(.195,.665),(.17,.645),(0,.645)],m,n,c)
    if q==0: SEATS.append([round(w[0]-.03*math.cos(a+t),2),round(w[1]-.03*math.sin(a+t),2),.72,round(a+t+pi,3),eat]); b.lathe([(.21,0),(.21,.014),(.04,.035),(.026,.06),(.026,.645)],DK,16,c); e=np.linspace(0,2*pi,7)[::-1]; b.lathe(np.column_stack([.165+.011*np.cos(e),.285+.011*np.sin(e)]),MT,18,c,sharp=False); b.rods([P(.026,u,.285) for u in(0,2.1,4.2)] if False else [(c[0],c[1],.285)]*3,[(c[0]+.165*math.cos(u),c[1]+.165*math.sin(u),.285) for u in(0,2.1,4.2)],.007,MT,5)
    b.col((c[0],c[1],.36),(.40,.40,.72))
def cash(b,q,t):
    with b.at(P(2.14,t,1.105),Rz(t+pi)): b.boxes([(0,0,.05)],[(.26,.30,.10)],DK,bev=.015); b.boxes([(-.02,0,.16)],[(.03,.03,.16)],STL); b.boxes([(0,0,.27)],[(.025,.36,.24)],DK,bev=.008); b.boxes([(.0135,0,.27)],[(.002,.32,.20)],'EMIT_9fd8e8_1'); b.boxes([(-.24,.06,.03)],[(.13,.09,.05)],DK,bev=.01,R=[Ry(-.3)])
def crate(b,c,t,tilt,w,d,h,m,fr,dens=1.):
    """a tray of fruit that leans towards the street"""
    r=b.r; M,s=FRUIT[fr%len(FRUIT)]; R=Rz(t)@Ry(tilt)
    with b.at(c,R):
        b.boxes([(0,0,.012),(d/2,0,h/2),(-d/2,0,h/2),(0,w/2,h/2),(0,-w/2,h/2)],[(d,w,.024),(.016,w,h),(.016,w,h),(d,.016,h),(d,.016,h)],m); C=[]
        for l,z in enumerate((h*.62,h*.62+s*1.45,h*.62+s*2.7)):
            nx=int((d-.03-l*s*2)/(s*2.02)); ny=int((w-.03-l*s*2)/(s*2.02))
            for i in range(nx):
                for j in range(ny):
                    if l==2 and r.random()<.45: continue
                    C.append(((i-(nx-1)/2)*s*2.02+r.uniform(-.006,.006),(j-(ny-1)/2)*s*2.02+r.uniform(-.006,.006),z+r.uniform(-.006,.006)))
        balls(b,C,s*r.uniform(.92,1.04,len(C)),M,6)
def blooms(b,c,h,R_,m,n=9,k=0):
    """a bunch in its bucket"""
    r=b.r; x,y,z=c; b.lathe([(R_*.78,0),(R_,h*.55),(R_*1.04,h*.55),(R_*1.04,h*.52)],ZINC,14,c); b.lathe([(R_*.95,h*.50),(0,h*.50)],SOIL,10,c,flip=True); C=[]; A0=[];B0=[]
    for i in range(n):
        t=i*2.4+k; q=R_*1.25*math.sqrt((i+.5)/n); e=(x+q*math.cos(t),y+q*math.sin(t),z+h*(1.18+.22*r.random())-q*.5); A0.append((x+q*.4*math.cos(t),y+q*.4*math.sin(t),z+h*.5)); B0.append(e); C.append(e)
    b.rods(A0,B0,.004,STEM,4); balls(b,C,R_*.27*r.uniform(.85,1.2,n),m,6); balls(b,[(p[0],p[1],p[2]+R_*.17) for p in C],R_*.12,'PLAIN_e8c84a_.6' if m!=PETAL[1] else 'PLAIN_5a3a22_.7',5)
    L=[(x+R_*1.1*math.cos(t),y+R_*1.1*math.sin(t),z+h*(.78+.2*r.random())) for t in np.arange(0,6.2,.9)]; b.boxes(L,[(R_*.9,.05,.012)]*len(L),LEAF,R=[Rz(t)@Ry(-.9+.5*r.random()) for t in np.arange(0,6.2,.9)])
PUT=[]; SIGN=(20,38,48,58)
def stall(b,q,X,Y,k,a=0.):
    """a stall in a street: only its place, seats, sellers and walls are noted here; the thing itself is a piece of its own (solo), so that its hundreds of small wares are only drawn close by"""
    if q: return
    d=Big('note',1); PUT.append([X,Y,round(a,3),k]); hk.AUTO[0]=True
    try:
        with d.at((X,Y,0),Rz(a)): _stall(d,0,X,Y,k,a,SIGN[k])
    finally: hk.AUTO[0]=False
    b.cols+=d.cols
def solo(k,q):
    b=Big(f'SK{k}_{q}',9+k); hk.AUTO[0]=True
    try: _stall(b,q,0,0,k,0.,SIGN[k])
    finally: hk.AUTO[0]=False
    b.cols=[]; return b
def _stall(b,q,X,Y,k,a,sign):
    body=(WDK,'MEGA_3f6f5c_.55_.1_w','MEGA_8e3b30_.5_.1_w',W)[k]; top=(MRB,WLT,WLT,STO)[k]; roof=('MEGA_4fa79c_.38_.25_w','MEGA_e6e2d6_.6_0_w','MEGA_2f3a44_.45_.2_w','MEGA_d9a25a_.5_.1_w')[k]
    shell(b,q,a,sign,body,top,roof); T=pi+np.linspace(-1.95,1.95,7)
    if k in(0,2): [stool(b,q,X,Y,0,0,a,t,m=(RSE,TEA)[k//2]) for t in T] if q<2 else None
    if q==2: return
    if q==1:
        b.lathe([(.12,.7),(.5,.72),(.5,.9),(.4,1.0),(.5,1.1),(.42,1.35),(.5,1.45),(.12,1.7)],PAL[(k*3+1)%10],8); [b.boxes([P(1.23,t,2.36)],[(.04,1.0,.68)],'SCR_helmenu' if False else SLATE,R=[Rz(t)]) for t in(pi-.62,pi+.62)]; [b.lathe([(.15,2.0),(.04,2.14)],(COP,BRS,DK,W)[k],6,P(2.16,pi+(i-4)*.5,0)) for i in range(9)]
        if k==1:
            for i,t in enumerate(pi+np.linspace(-1.98,1.98,9)): R=Rz(t)@Ry(.26); b.boxes([P(2.17,t,1.165)],[(.60,.52,.12)],WLT,R=[R]); b.boxes([P(2.19,t,1.235)],[(.55,.47,.07)],FRUIT[(i*2+SIGN[1])%4 if False else (i*2+sign)%9][0],R=[R],bev=.03)
            for i,t in enumerate(pi+np.linspace(-1.9,1.9,7)): R=Rz(t)@Ry(.42); b.boxes([P(2.86,t,.50)],[(.74,.50,.15)],WD,R=[R]); b.boxes([P(2.89,t,.585)],[(.68,.45,.08)],FRUIT[(i*2+1+sign)%9][0],R=[R],bev=.03); b.boxes([P(2.80,t,.22)],[(.42,.60,.44)],WDK,R=[Rz(t)])
        if k==3:
            for row,(R0,z,n) in enumerate(((3.12,0.,13),(2.72,.26,12))):
                for i,t in enumerate(np.linspace(1.05,2*pi-1.05,n)): b.lathe([(.09,0),(.115,.18)],ZINC,6,P(R0,t,z)); b.lathe([(.05,.18),(.15,.32),(.10,.44),(0,.47)],PETAL[((i+1+row*13)*3+row)%7],6,P(R0,t,z)); b.lathe([(.04,.17),(.17,.30)],LEAF,6,P(R0,t,z))
        if k==0: [b.boxes([P(2.12,t,1.33)],[(.46,.8,.42)],STL,R=[Rz(t)]) for t in(pi/2-.30,pi/2+.34)]; [b.boxes([P(2.12,t,1.28)],[(.4,1.2,.30)],GLB,R=[Rz(t)]) for t in(pi-.36,pi+.36)]
        if k==2: [b.lathe([(.18,0),(.18,.26),(0,.28)],STL,8,P(2.02,t,1.105)) for t in(pi/2-.42,pi/2-.02,pi/2+.38)]
        return
    r=b.r; shelves(b,k); hf.npc(b,P(1.18,pi+.35,0),pi+.35,'barista' if k in(0,2) else 'till')
    if k==0: hf.npc(b,P(1.18,pi/2+.2,0),pi/2+.2,'barista')
    for t in(pi-.62,pi+.62): b.boxes([P(1.22,t,2.36)],[(.03,1.04,.72)],WDK,R=[Rz(t)]); hf.quad(b,P(1.24,t,2.36),t,.98,.66,'SCR_helmenu',0.,((k%2)*.5,(k//2)*.5,(k%2)*.5+.5,(k//2)*.5+.5)); b.rods([P(1.22,t+s*.3,2.7) for s in(1,-1)],[P(1.22,t+s*.3,2.84) for s in(1,-1)],.008,DK,5)
    cash(b,q,pi+.98)
    if k==0:
        for t in(pi/2-.30,pi/2+.34):
            with b.at(P(2.12,t,1.105),Rz(t+pi)): S.coffee(b,q,(0,0,0),0.)
        for t in(pi-.36,pi+.36):
            with b.at(P(2.12,t,1.105),Rz(t)): S.pastry(b,q,(0,0,0),0.,1.25)
        for t in(4.42,4.50,4.58,4.66): [b.lathe([(.026,0),(.044,.095),(.041,.095),(.024,.006),(0,.006)],'PLAIN_efe7d8_.7',12,P(2.05,t,1.105+.022*j)) for j in range(7)]
        for t in(4.95,5.05,5.15): b.lathe([(.032,0),(.034,.15),(.014,.20),(.010,.25),(0,.25)],PAL[int(t*20)%10],10,P(2.0,t,1.105))
        b.boxes([P(2.24,4.85,1.15)],[(.12,.16,.09)],WDK,R=[Rz(4.85)],bev=.01); b.boxes([P(2.24,4.85,1.196)],[(.10,.14,.03)],'PLAIN_f3efe6_.9',R=[Rz(4.85)])
        for t in(T[1]+.1,T[4]-.08): b.lathe([(.055,0),(.075,.012),(.073,.014),(.05,.006),(0,.006)],CER,16,P(2.40,t,1.106)); b.lathe([(.024,.008),(.040,.062),(.037,.062),(.034,.048),(0,.048)],CER,14,P(2.40,t,1.106)); b.disc(P(2.40,t,1.160),.034,'PLAIN_4a2f20_.35',12)
    elif k==1:
        for i,t in enumerate(pi+np.linspace(-1.98,1.98,9)): crate(b,P(2.17,t,1.165),t,.26,.60,.52,.12,WLT,(i*2+sign)%9)
        for i,t in enumerate(pi+np.linspace(-1.9,1.9,7)): crate(b,P(2.86,t,.50),t,.42,.74,.50,.15,WD,(i*2+1+sign)%9); b.boxes([P(2.80,t,.22)],[(.42,.60,.44)],WDK,R=[Rz(t)])
        for i,t in enumerate(pi+np.linspace(-1.98,1.98,9)): b.boxes([P(2.47,t,1.24)],[(.006,.15,.09)],'PLAIN_f4f1e6_.8',R=[Rz(t)@Ry(-.25)]); b.boxes([P(2.4745,t,1.245)],[(.002,.11,.018)],SLATE,R=[Rz(t)@Ry(-.25)])
        for t in np.linspace(.95,2*pi-.95,8): b.rod(P(1.62,t,2.80),P(1.62,t,2.30),.004,DK,4); balls(b,[P(1.62+.035*math.cos(j*2.2),t+.02*math.sin(j*2.2),2.30-.045*j) for j in range(8)],.032,('PLAIN_e8e2d0_.6','PLAIN_b23a28_.5')[int(t*3)%2],6)
        for t in pi+np.linspace(-1.9,1.9,7): b.col(P(2.84,t,.35),(.6,.8,.7),Rz(t))
    elif k==2:
        for i,t in enumerate((pi/2-.42,pi/2-.02,pi/2+.38)):
            c=P(2.02,t,1.105); b.boxes([(c[0],c[1],1.12)],[(.44,.44,.03)],GLB,R=[Rz(t)],bev=.01); b.lathe([(.17,.03),(.18,.04),(.18,.27),(.19,.275),(.175,.28),(.17,.24),(0,.24)] if i<2 else [(.17,.03),(.18,.04),(.18,.22),(.185,.225),(.02,.275),(.03,.30),(0,.305)],STL,22,c); b.rods([P(2.02,t+s*.092,1.33) for s in(1,-1)],[P(2.02,t+s*.115,1.33) for s in(1,-1)],.010,DK,6)
            if i<2: b.disc((c[0],c[1],1.352),.168,('PLAIN_c98a4a_.25','PLAIN_efe3c4_.3')[i],18)
        b.lathe([(1.58,2.02),(1.60,2.04),(1.58,2.06),(1.56,2.04),(1.58,2.02)],STL,12,a0=1.0,a1=2.2); [(b.rod(P(1.58,t,2.02),P(1.58,t,1.70),.006,STL,5),b.lathe([(0,-.04),(.05,-.015),(.06,.02),(.055,.02),(0,-.03)],STL,10,P(1.58,t,1.68))) for t in(1.1,1.3,1.5,1.7,1.9,2.1)]
        for t in(4.30,4.40,4.50): [b.lathe([(.045,0),(.05,.012),(.095,.07),(.091,.07),(.045,.016),(0,.016)],('PLAIN_f1f1ec_.12','PLAIN_2b3f52_.2')[j%2],14,P(2.0,t,1.105+.026*j)) for j in range(6)]
        for i,t in enumerate(T):
            c=P(2.36,t,1.106); 
            if i%3!=1: b.lathe([(.045,0),(.05,.012),(.095,.07),(.091,.07),(.045,.016)],(CER,'PLAIN_2b3f52_.2')[i%2],16,c); b.disc((c[0],c[1],1.106+.058),.082,'PLAIN_b87a3c_.2',14); e=[(c[0]+.045*math.cos(u)*w,c[1]+.045*math.sin(u)*w,1.168+.004*math.sin(u*3)) for w in(1.2,.7) for u in np.linspace(0,2*pi,9)]; b.rods(e[:-1],e[1:],.005,'PLAIN_efd9a0_.6',4); b.boxes([(c[0]+.03,c[1],1.172)],[(.05,.03,.012)],LEAF2); b.lathe([(.03,0),(.03,.012),(0,.016)],'PLAIN_f4ead2_.5',10,(c[0]-.03,c[1]+.02,1.166))
            d=P(2.40,t+.075,1.112); b.rods([d,(d[0]+.008,d[1]+.008,d[2])],[P(2.20,t+.085,1.112),P(2.20,t+.089,1.114)],.0035,WDK,4)
        for t in(pi-.5,pi+.55): b.lathe([(.035,0),(.035,.10)],WDK,10,P(2.05,t,1.105)); b.rods([P(2.05,t+.004*j,1.12) for j in range(6)],[P(2.05+.02*math.cos(j),t+.012*math.sin(j*2),1.32) for j in range(6)],.0035,WLT,4)
    else:
        i=0
        for row,(R0,z,n) in enumerate(((3.12,0.,13),(2.72,.26,12))):
            b.lathe([(R0-.22,z+.0),(R0+.20,z+.0),(R0+.20,z-.03)] if z else [(R0-.2,.004),(R0+.2,.004)],WLT if z else DK,26,a0=.95,a1=2*pi-.95,flip=True) if z else None
            for t in np.linspace(1.05,2*pi-1.05,n): i+=1; blooms(b,P(R0,t,z),.34+.06*(i%3),.115,PETAL[(i*3+row)%7],9,i)
        b.lathe([(2.50,.0),(2.50,.23),(2.92,.23)],WDK,26,a0=.95,a1=2*pi-.95)
        for j,t in enumerate(np.linspace(1.2,2*pi-1.2,11)): c=P(2.36,t,1.105); b.lathe([(.05,0),(.07,.075),(.064,.075),(.06,.065),(0,.065)],('PLAIN_b5663f_.8',CER,TEA)[j%3],12,c); balls(b,[(c[0],c[1],1.21),(c[0]+.02,c[1]+.02,1.26)],[.05,.03],(LEAF,LEAF2)[j%2],7)
        for j,t in enumerate(np.linspace(pi-.9,pi+.9,9)): b.boxes([P(2.02,t,1.24)],[(.012,.21,.27)],PAL[j%10],R=[Rz(t)@Ry(-.32)]); b.boxes([P(2.029,t,1.30)],[(.012,.17,.05)],PAL[4],R=[Rz(t)@Ry(-.32)])
        for t in pi+np.linspace(-1.9,1.9,7): b.col(P(2.95,t,.3),(.75,.95,.6),Rz(t))
