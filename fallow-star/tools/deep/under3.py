"""The Understorey, the rooms one would rather not have seen, and the last one: the Bottles, the Bramble, the Loom, the Cuttings, the Sundew Flats, the Theatre, the Compost, the Heart. under3.py [look [names]]. z up; fronts look along -y"""
from grow import *
from sculpt import noise
rg=np.random.default_rng(33); U=lambda a,b:rg.uniform(a,b); SP[0]=150
sm=lambda P,n:[(p[0],p[2]) for p in path([(a,0,b) for a,b in P],n)]
BARK='LIVE_bark_6a5248_4a6a4a_304020_0'; TWIG='LIVE_bark_5a4a44_8a6a78_402030_0_s.5'; TEN='LIVE_leaf_5a8a50_a8c860_507020_.04'; THO='LIVE_bark_3a2428_8a5a50_401018_0'; POINT='LIVE_tallow_c8a890_f0e0d0_a05040_.02'
# ================================================================ the Bottles
def hand2(u,v,c,s,flip=1): # how far a hand pushes the wall out: palm and five fingers, in the wall's own measure
    x=(u-c[0])*flip/s; y=(v-c[1])/s; cap=lambda a,b,r:np.exp(-np.maximum(0,np.hypot(x-a[0]-(b[0]-a[0])*(t:=np.clip(((x-a[0])*(b[0]-a[0])+(y-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2),0,1)),y-a[1]-(b[1]-a[1])*t)/r-.35)**2*2.2)
    m=cap((0,-.35),(0,.25),.52)
    for a,b in(((-.36,.5),(-.52,1.35)),((-.13,.6),(-.17,1.62)),((.12,.6),(.17,1.55)),((.36,.48),(.50,1.25)),((.42,-.1),(.95,.42))): m=np.maximum(m,cap(a,b,.17))
    return m
def pitcher(nm,sd,H,R0,big=True):
    rg=np.random.default_rng(sd); L(nm); q=G('BODY'); K=108 if big else 40; n=64 if big else 26; th=np.linspace(0,2*pi,K+1); C=path([(0,2.6*R0,H*.02),(0,1.6*R0,-H*.01),(0,.35*R0,H*.045),(0,0,H*.20),(0,-.03*R0,H*.5),(0,.02*R0,H*.80),(0,.10*R0,H*.97)],n) if big else path([(0,0,-.2),(0,0,H*.1),(0,0,H*.5),(0,.04*H,H*.97)],n); prof=np.interp(np.linspace(0,1,n),[0,.14,.24,.36,.52,.68,.80,.90,1.0] if big else [0,.1,.3,.5,.7,.9,1],[.10,.13,.45,.86,1.0,.86,.70,.72,.84] if big else [.2,.55,.95,1,.8,.72,.84])*R0
    T=unit(np.gradient(C,axis=0)); e=np.array([1.,0,0]); P_=[];g=[]; hs=[(1.2,H*.42,R0*.42,1),(1.95,H*.50,R0*.42,-1),(4.2,H*.36,R0*.36,1)] if big else []
    for i in range(n):
        b=np.cross(T[i],e); b=unit(b); z=C[i][2]; r=prof[i]*(1+.025*np.cos(th*10)+.012*np.cos(th*23+z*.4)); d=0*th; ang=(th%(2*pi))
        for a0,z0,s,fl in hs: d=np.maximum(d,hand2((ang-a0)*prof[i],z,(0,z0),s,fl)*(np.abs(ang-a0)*prof[i]<2.4*s))
        if big: d=np.maximum(d,1.1*np.exp(-(((ang-1.58)*prof[i]/(R0*.30))**2+((z-H*.60)/(R0*.42))**2)**2)-.75*np.exp(-(((np.abs(ang-1.58)*prof[i]-R0*.13)/(R0*.075))**2+((z-H*.625)/(R0*.07))**2))-.6*np.exp(-(((ang-1.58)*prof[i]/(R0*.12))**2+((z-H*.545)/(R0*.06))**2)))
        r=r+d*R0*.105; P_.append(C[i]+r[:,None]*(np.cos(th)[:,None]*e-np.sin(th)[:,None]*b*1.0)); t=i/(n-1); g.append(np.clip((1-t)**1.3*.95+.35*np.sin(th*5+z*.7)*np.sin(z*.9+th*2)*(t>.3)-.55*np.clip(d,0,1),0,1))
    BD='LIVE_leaf_6a2a38_9ab050_d8c040_.34_b1'; q.grid(BD,np.array(P_),None,np.array(g),0,wrap=True,out=tuple(C[n//2])); q.grid('LIVE_leaf_c8c078_e8d8a0_c0a040_.10',np.array(P_)[-(n//3):]*.0+np.array([C[i]+(P_[i]-C[i])*.97 for i in range(n-n//3,n)]),None,.6,0,wrap=True,flip=True)
    # the lip: ribs, and very smooth
    c=C[-1]; b=unit(np.cross(T[-1],e)); k2=K; rr=prof[-1]; LP=[]; ph=np.linspace(0,2*pi,k2*2+1)
    for a in np.linspace(-.5,3.9,13): w=rr*.17*(1+.35*np.cos(ph+pi/2)); q_=rr*1.02+w*math.cos(a)*1.25; LP.append(c+T[-1]*(w*math.sin(a))[:,None]+(q_*(1+.012*np.cos(ph*(44 if big else 16))))[:,None]*(np.cos(ph)[:,None]*e-np.sin(ph)[:,None]*b))
    q.grid('LIVE_petal_8a1828_e05048_ff3020_.16_b1_w',np.array(LP),None,np.linspace(0,1,13)[:,None],0,wrap=True,out=None)
    n0=q.P[-1]; o=np.sum(n0[3]*(n0[1]-(c+0)),1).sum()
    if o<0: q.P[-1]=(n0[0],n0[1],n0[2][:,::-1],-n0[3])+n0[4:]
    # two frills down the front
    for s in(-1,1):
        E1=[];E2=[]
        for i in range(int(n*.26),n-2): a=pi/2+s*.42; d=-unit(-(math.cos(a)*e-math.sin(a)*unit(np.cross(T[i],e)))); base=C[i]+d*prof[i]*1.0; w=R0*.16*math.sin((i-n*.26)/(n*.74)*pi)**.6; E1.append(base); E2.append(base+d*w+e*s*(.12*R0*math.sin(i*1.9)+.05*R0))
        q.grid('LIVE_leaf_8a3040_b8b058_d8a040_.14_s.3',np.array([E1,(np.array(E1)+np.array(E2))/2,E2]),None,np.array([0,.4,1])[:,None],np.array([0,.2,1])[:,None])
        if big: [q.tube('LIVE_petal_b04050_f0a080_ff6040_.3_s.5',[p,p+unit(p-C[int(n*.26)+j])*R0*.09,p+unit(p-C[int(n*.26)+j])*R0*.15+Zu*.1*R0],[.05*R0/4,.03*R0/4,.05*R0/4],4,(0,1),(.5,1)) for j,p in enumerate(E2) if j%2==0]
    l=G('A_lid',tuple(c+b*rr*1.12+T[-1]*rr*.10)); bb=-b; l.leaf('LIVE_leaf_7a2a3a_a8b858_d8b040_.18_b1',(0,0,0),bb*1.0+Zu*.62,Zu if True else 0,rr*2.7,rr*1.22,-.62,.22,(16,10),wav=.03,shape=lambda v:(math.sin(min(1,v*.93+.05)*pi)**.55)); l.tube('LIVE_leaf_7a2a3a_a8b858_d8b040_.05',path([-T[-1]*rr*.6-bb*.12*rr,-bb*.05*rr,(bb*.8+Zu*.5)*rr*.6,(bb*1.6+Zu*.75)*rr],8),np.linspace(.13,.05,8)*rr,8)
pitcher('pitcher_a',1,30,6.2); pitcher('pitcher_b',2,42,8.0); pitcher('pitcher_s',3,3.6,.75,False)
# ================================================================ the Bramble
def cane(q,C,r0,r1,sd,every=.55,k=9): # a stem with hooks on it
    rg=np.random.default_rng(sd); C=path(C,18); q.tube(THO,C,lambda t,th:lerp(r0,r1,t)*(1+.09*np.cos(th*5+t*9)),k,(0,1),cap=1); Ls=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); T=unit(np.gradient(C,axis=0)); s=.6
    while s<Ls[-1]:
        i=int(np.searchsorted(Ls,s))-1; i=max(0,min(16,i)); t=(s-Ls[i])/(Ls[i+1]-Ls[i]); p=lerp(C[i],C[i+1],t); a=rg.uniform(0,6.28); n1=unit(np.cross(T[i],[.3,.5,.81])); n2_=np.cross(T[i],n1); d=n1*math.cos(a)+n2_*math.sin(a); R=lerp(r0,r1,s/Ls[-1]); l=R*rg.uniform(2.2,3.6)+.15; q.tube(POINT,[p+d*R*.7,p+d*(R+l*.45)-T[i]*l*.08,p+d*(R+l)-T[i]*l*.45],[R*.42,R*.22,.008],5,(0,1)); s+=every*rg.uniform(.6,1.5)*(1+R)
L('briar_a'); q=G('BRIAR'); [cane(q,c,a,b,i) for i,(c,a,b) in enumerate([([(-6,0,-1),(-5,.6,5),(-1,-.4,9.4),(4,.5,8),(6.4,0,2.5),(6.6,.4,-1)],.62,.34),([(-6.6,.8,-1),(-6.4,-.4,4),(-3.4,.6,8.2),(1.6,-.5,10.4),(6,.2,7.6),(8.2,0,3)],.40,.16),([(6.2,-.8,-1),(5.6,.5,5),(2.2,.3,8.6),(-2.4,-.6,8.6),(-6.2,.3,6.0),(-8,0,2)],.36,.12)])]
for i in range(9): a=U(0,6.28); q.leaf('LIVE_leaf_4a2a38_8a4a50_803040_.03_s.4',(U(-6,6),U(-.4,.4),U(6.5,9.5)),(U(-1,1),U(-1,1),-.4),Zu,U(.8,1.5),U(.3,.5),.6,.2,(6,3),f=(.1,1))
[q.spin('LIVE_petal_e8d0d8_ffffff_ff80a0_.5_b1',[(.02,0),(.22,.12),(.42,.42),(.55,.52)],15,None,0,lambda th,t:1+.22*np.cos(th*5)*t,(x,-.45,z),0,2*pi,(U(-.4,.4),-1,.2)) for x,z in((-3.2,8.4),(.4,9.7),(3.1,8.2),(5.4,5.6))]
L('briar_b'); q=G('BRIAR'); [cane(q,[(U(-2,2),U(-1,1),-1),(U(-4,4),U(-1.5,1.5),2.4),(U(-6,6),U(-1.5,1.5),4.4),(U(-8,8),U(-1.5,1.5),U(1.5,6)),(U(-9,9),U(-1.5,1.5),U(-.6,3))],U(.18,.34),.07,20+i,.7) for i in range(6)]
for s,n in((-1,'gate_l'),(1,'gate_r')):
    L(n); q=G('A_gate')
    for i in range(6): cane(q,[(0,U(-.5,.5),.3+i*1.5),(-s*2.2,U(-.7,.7),.7+i*1.55),(-s*4.2,U(-.7,.7),.4+i*1.5),(-s*6.0,U(-.5,.5),.8+i*1.45+U(-.5,.5))],.32,.09,40+i+(s>0)*9,.6)
    cane(q,[(0,0,-1),(.2*s,0,4),(0,.2,8.6),(-s*1.2,0,10.4)],.55,.22,60+s,.7)
L('acorn'); p=P('PROBE') # the first thing that was ever sent here. It came down through the roof, and kept on coming down
p.lathe([(.001,0),(.9,.05),(1.5,.4),(1.72,1.0),(1.70,1.25)],'ceram#c8b8a0',40,c=(0,0,.2)); p.lathe([(1.66,1.25),(1.40,1.9),(.95,2.35),(.52,2.5),(.001,2.52)],'paint#d8d4c8',40,c=(0,0,.2)); p.torus((0,0,1.45),1.69,.07,'steel',40,8,'z'); [p.cyl((1.28*math.cos(a),1.28*math.sin(a),1.98),.20,.06,'darkmetal',16) for a in(.4,2.5,4.6)]; p.box((0,-1.52,1.72),(.62,.05,.34),'paint#c86a34',.02); p.grid(lambda u,v:((u-.5)*.56,-1.55,1.72+(v-.5)*.16),1,1,'DECAL_ACORN~'); p.tube([(.3,0,2.7),(.45,.1,3.5),(1.0,.2,3.9)],.03,'steel',6); p.lathe([(.55,.02),(.40,.10),(.001,.14)],'steel#c8ccd0',20,c=(-.45,.2,2.68)); q=G('CLOTH'); q.leaf('LIVE_felt_d86a38_f0e8d8_c04020_.04_s.2',(0,.6,2.6),(.6,1,-.5),Zu,6.2,2.7,-.8,.18,(16,10),wav=.12,wn=3,f=(0,.7)); cane(q,[(-2.6,-1.6,-1),(-1.7,-1.5,1.6),(.2,-1.75,2.6),(1.9,-1.0,1.4),(2.6,.4,-1)],.24,.12,90,.6); cane(q,[(1.8,2.2,-1),(1.4,1.2,2.2),(-.3,.3,3.2),(-2.0,-.2,1.6),(-2.4,.2,-1)],.22,.10,91,.6)
# ================================================================ the Loom
SILK='LIVE_felt_e8e4f0_ffffff_c0b0ff_.10'
L('loom'); q=G('FRAME'); W_=16; H_=17 # between two trees that were asked to stand still
for sx in(-1,1): q.tube('LIVE_bark_a89aa0_d8d0d8_604868_.01',path([(sx*W_*.56,0,-1.5),(sx*W_*.51,.4,4),(sx*W_*.53,-.3,10),(sx*W_*.50,0,H_+2.5)],20),lambda t,th:(1.0-.45*t+.6*max(0,.12-t)/.12)*(1+.08*np.cos(th*5+t*8)),16,(0,1)); [q.tube(TWIG,path([(sx*W_*.52,0,z),(sx*W_*.60,.8,z+1.5),(sx*W_*.66,1.5,z+3.6)],7),np.linspace(.22,.05,7),6,(0,1)) for z in(6,10,13.5)]
for z,r in((H_,.42),(2.0,.36)): q.tube('LIVE_bark_a89aa0_d8d0d8_604868_.01',path([(-W_*.6,0,z+.2),(0,.1,z-.15),(W_*.6,0,z+.2)],12),r,10)
nw=61; X=np.linspace(-W_*.44,W_*.44,nw); [q.tube(SILK,[(x,-.05*(i%2),2.2),(x*1.0,-.05+.1*(i%2),H_*.55),(x,.05,H_-.2)],.022,3) for i,x in enumerate(X)]
w=G('N_weave'); a=8.4; w.grid('LIVE_felt_ffffff_ffffff_c0b0ff_.05',[[(x,-.16+.05*math.sin(x*2+z),z) for x in np.linspace(-W_*.44,W_*.44,25)] for z in np.linspace(2.3,H_-.6,25)],None,0,0,out=(0,60,8)); s=G('A_shuttle',(0,-.6,11)); s.clay('LIVE_wood_8a5a3a_c89a60_402010_0',lambda x,y,z:smax(ell(x,y,z,(0,0,0),(1.5,.30,.26)),-rbox(x,y,z,(0,0,.2),(.62,.14,.3),.08),.06),(-1.7,-.5,-.5),(1.7,.5,.6),.07,700); s.tube(SILK,[(-.5,0,0),(0,0,.03),(.5,0,0)],lambda t,th:.13*(1+.12*np.cos(th*3+t*70)),9)
L('cocoon'); q=G('SILK'); q.clay(SILK,lambda x,y,z:ell(x,y,z,(0,0,-4.2),(1.15,1.05,2.6))+.05*np.sin(z*13+2*np.sin(x*4+y*3))+.09*noise(x,y,z,.9,4)-.16*np.exp(-(((x-.35)/.34)**2+((z+4.9)/.5)**2))*(y<0)-.14*np.exp(-(((x+.38)/.30)**2+((z+3.5)/.42)**2))*(y<0),(-1.6,-1.6,-7.2),(1.6,1.6,-1.2),.09,2200,lambda c:np.clip((c[:,2]+7)/5,0,1)); [q.tube(SILK,path([(.7*math.cos(a),.7*math.sin(a),-2.4),(.25*math.cos(a+1),.25*math.sin(a+1),-1.2),(.1*math.cos(a+2),.1*math.sin(a+2),.2)],8),.035,4,(0,1),(0,0)) for a in np.linspace(0,2*pi,9)[:-1]]; [q.tube(SILK,[(1.12*(1+.03*j)*math.cos(t),1.03*(1+.03*j)*math.sin(t),-4.2+j*.55+.35*math.sin(t+j)) for t in np.linspace(0,2*pi,25)],.03,4) for j in(-3,-2,-1,0,1,2)]
L('spindle'); q=G('SPOOL'); q.spin(SILK,sm([(.12,.5),(.75,.9),(1.05,1.9),(.85,3.0),(.3,3.9),(.1,4.3)],16),30,None,0,lambda th,t:(1+.03*np.cos(th*2+t*60),.03*np.cos(th+t*60))); q.tube('LIVE_wood_8a5a3a_c89a60_402010_0',[(0,0,-.4),(0,0,2),(0,0,5.4)],[.10,.12,.05],9); q.spin('LIVE_wood_8a5a3a_c89a60_402010_0',[(.12,.10),(.9,.16),(.95,.30),(.14,.42)],26)
L('drape'); q=G('SILK'); X=np.linspace(-7,7,57); Z=np.linspace(0,-26,22); q.grid(SILK+'_s2.4',np.array([[(x*(1-.25*math.sin(-z/26*pi)),.7*math.sin(x*2.3)*(.35+.65*-z/26)+.5*math.sin(x*.9+z*.1),z-1.6*(x/7)**2*(-z/26)**3*-1) for x in X] for z in Z]),None,(np.linspace(0,1,22))[:,None],(np.linspace(0,1,22)**1.1)[:,None])
# ================================================================ the Cuttings
L('cloche'); p=P('GLASS'); p.lathe([(1.62,0),(1.62,2.0),(1.45,2.9),(1.0,3.55),(.4,3.88),(.001,3.94)],'GLASS_c8e8d8_.10',44); p.torus((0,0,.05),1.63,.055,'steel#a8b4b0',44,7,'z'); p.lathe([(.001,3.92),(.16,3.96),(.10,4.10),(.24,4.28),(.16,4.50),(.001,4.55)],'GLASS_c8e8d8_.35',20); q=G('EARTH'); q.spin('LIVE_loam_4a3a30_7a5a44_201008_0',[(1.75,-.25),(1.66,.04),(1.2,.14),(.5,.22),(.001,.24)],34,None,0,lambda th,t:1+.03*np.sin(th*7))
SH='LIVE_leaf_4a7a48_a8c870_70a040_.05'; ST='LIVE_wood_8a9a58_c8c880_506020_.02'
def stick(q,a,b,r=.05,k=6): c=(np.array(a,float)+np.array(b,float))/2+np.array([U(-.03,.03),U(-.03,.03),0]); q.tube(ST,[a,tuple(c),b],lambda t,th:r*(1+.25*math.sin(t*9)**2),k,(0,1),cap=1)
def leafy(q,pts,n,l=.22): [q.leaf(SH,p_:=tuple(lerp(np.array(a,float),np.array(b,float),U(0,1))),(U(-1,1),U(-1,1),U(-.1,1)),Zu,U(.7,1.3)*l,l*.33,.7,.2,(4,2),f=(0,.3)) for a,b in pts for _ in range(n)]
CH=[((-.4,-.35,0),(-.38,-.33,.62)),((.4,-.35,0),(.36,-.35,.60)),((-.36,.34,0),(-.40,.42,1.5)),((.38,.36,0),(.34,.44,1.42)),((-.4,-.36,.6),(.4,-.34,.58)),((-.4,-.34,.62),(-.38,.38,.62)),((.38,-.34,.6),(.36,.38,.6)),((-.4,.42,1.45),(.36,.44,1.38)),((-.4,.41,1.1),(.36,.42,1.06))]
L('cp_chair'); q=G('COPY',(0,0,.2)); [stick(q,*s) for s in CH]; q.leaf(SH,(0,-.42,.62),(0,1,0),Zu,.95,.46,.15,.10,(8,5)); leafy(q,CH,2); stick(q,(.1,0,0),(.05,.02,.6),.035)
L('cp_lamp'); q=G('COPY',(0,0,.2)); q.tube(ST,path([(0,0,0),(.05,.02,.5),(-.03,0,1.1),(0,0,1.6)],10),np.linspace(.10,.05,10),8,(0,1)); [q.leaf('LIVE_petal_e8c878_f8f0c0_ffc040_.6_b1',A2(a)*.06+Zu*1.62,A2(a)*.6-Zu*.75,Zu,.72,.20,-.35,.25,(6,4)) for a in np.linspace(0,2*pi,9)[:-1]]; q.ball('LIVE_petal_ffe8a0_ffffff_ffc040_2.0_b1',(0,0,1.45),.13,12,8); [q.leaf(SH,A2(a)*.06,A2(a)+Zu*.2,Zu,.55,.13,.5,.2,(5,3)) for a in np.linspace(0,2*pi,7)[:-1]]
L('cp_kettle'); q=G('COPY',(0,0,.2)); q.spin('LIVE_leaf_8a4038_c87850_a04020_.05',sm([(.001,.04),(.36,.05),(.50,.26),(.42,.52),(.22,.66),(.001,.70)],12),26,None,0,lambda th,t:1+.04*np.cos(th*8)); q.tube(ST,path([(.36,0,.32),(.62,0,.42),(.72,0,.62)],7),np.linspace(.10,.05,7),8); q.tube(ST,path([(-.30,0,.60),(-.26,0,1.0),(.05,0,1.12),(.32,0,.98),(.32,0,.60)],12),.035,6); q.ball(ST,(0,0,.75),.07,8,6); [q.leaf(SH,(.72,0,.62),(.6+.2*i,.3*(-1)**i,.5),Zu,.3,.07,.8,.2,(4,2)) for i in range(3)]
L('cp_door'); q=G('COPY',(0,0,.1)); D=[((-.55,0,0),(-.52,0,2.35)),((.55,0,0),(.57,0,2.3)),((-.55,0,2.32),(.58,0,2.3)),((-.55,0,.08),(.55,0,.05))]; [stick(q,a,b,.07) for a,b in D]; [q.leaf(SH if i%3 else 'LIVE_leaf_8a6a40_c0a060_604020_.03',(-.5+.2*(i%6),-.02,.12+.42*(i//6)),(U(-.2,.2),0,1),(0,-1,0),.75,.17,.12,.1,(5,3)) for i in range(30)]; q.ball('LIVE_petal_d0b060_f8f0c0_ffc040_.2',(.42,-.09,1.12),.075,10,7); leafy(q,D,3)
def fig(nm,sd,pose): # somebody in a suit, as remembered by a hedge. No face: that is the part it cannot do
    rg_=np.random.default_rng(sd); L(nm); q=G('COPY',(0,0,.2)); SK='LIVE_moss_6a8a58_b8c888_608040_.03'; hd=pose.get('head',(0,-.05,1.62)); sh=[(-.24,0,1.38),(.24,0,1.38)]; hp=[(-.12,0,.92),(.12,0,.92)]
    lim=[(sh[0],pose['el'][0],pose['ha'][0]),(sh[1],pose['el'][1],pose['ha'][1])]; leg=[(hp[0],pose['kn'][0],pose['ft'][0]),(hp[1],pose['kn'][1],pose['ft'][1])]
    def body(x,y,z):
        d=smin(rc(x,y,z,(0,0,1.02),(0,-.01,1.32),.17,.21),rc(x,y,z,(-.12,0,.92),(.12,0,.92),.13,.13),.10); d=smin(d,rbox(x,y,z,(0,.19,1.22),(.18,.11,.25),.07),.05)
        for a,b,c in lim: d=smin(d,smin(rc(x,y,z,a,b,.085,.065),rc(x,y,z,b,c,.065,.055),.04),.06)
        for a,b,c in leg: d=smin(d,smin(rc(x,y,z,a,b,.115,.085),rc(x,y,z,b,c,.085,.075),.05),.07); d=smin(d,ell(x,y,z,(c[0],c[1]-.06,c[2]+.0),(.075,.15,.07)),.04)
        d=smin(d,ell(x,y,z,hd,(.17,.18,.20)),.05); return d+.012*np.sin(x*50)*np.sin(z*44+y*30)
    q.clay(SK,body,(-1.1,-1.1,-.1),(1.1,1.1,2.1),.034,3400,lambda c:np.clip(c[:,2]/1.8,0,1)); q.spin('LIVE_petal_c8b070_f0e0b0_ffb040_.10',[(.001,0),(.07,.02),(.125,.035),(.15,.03)],20,None,0,lambda th,t:1+.10*np.cos(th*8)*t,tuple(np.array(hd)+np.array([0,-.165,.0])),0,2*pi,(0,-1,0)); [q.leaf(SH,tuple(np.array(hd)+np.array([.15*math.cos(a),.06,.12+.05*math.sin(a)])),(math.cos(a),.3,.8),Zu,U(.10,.22),.04,.6,.2,(4,2)) for a in np.linspace(0,pi,9)]
    for _,b,c in lim: d=unit(np.array(c,float)-np.array(b,float)); [q.tube(ST,[c,tuple(np.array(c)+(d+unit(np.array([U(-1,1),U(-1,1),U(-1,1)]))*.35)*U(.08,.14))],[.016,.007],4) for _i in range(6)] # six fingers, or seven
from sculpt import rc
fig('cp_fig_a',1,dict(el=[(-.34,-.02,1.10),(.34,-.02,1.10)],ha=[(-.36,-.12,.86),(.36,-.12,.86)],kn=[(-.13,-.03,.50),(.13,-.03,.50)],ft=[(-.14,0,.06),(.14,0,.06)]))
fig('cp_fig_b',2,dict(el=[(-.40,-.10,1.20),(.36,-.05,1.12)],ha=[(-.48,-.22,1.52),(.30,-.28,1.02)],kn=[(-.15,-.10,.50),(.13,.02,.50)],ft=[(-.16,-.12,.06),(.15,.10,.06)],head=(.05,-.08,1.62)))
fig('cp_fig_c',3,dict(el=[(-.32,-.20,1.12),(.32,-.20,1.12)],ha=[(-.14,-.42,1.0),(.14,-.42,1.0)],kn=[(-.15,-.36,.86),(.15,-.36,.86)],ft=[(-.15,-.38,.42),(.15,-.38,.42)],head=(-.04,-.14,1.60)))
L('stake'); p=P('STAKE'); p.cyl((0,0,.4),.03,.9,'barnwood',6); p.box((0,-.02,.86),(.62,.03,.34),'paint#d8caa4',.01); p.grid(lambda u,v:((u-.5)*.56,-.04,.86+(v-.5)*.26),1,1,'DECAL_NOT YET~')
# ================================================================ the Sundew Flats
DEW='LIVE_petal_c02838_f05858_ff3030_.18_r16_s.5_b1'; BEAD='LIVE_resin_ffc0a0_ffffff_ff8060_1.3_r16_s.5_b1_w'
def hairs(q,P0,N,Ls,r=.05): # each with a bead at the end. They have all the time in the world
    for p,n,l in zip(P0,N,Ls): p=np.array(p,float); n=np.array(n,float); m=p+n*l*.55+Zu*.05*l; e=p+n*l+Zu*.14*l; q.tube(DEW,[p,m,e],[r,r*.62,r*.55],4,(0,1),(.05,.8)); q.ball(BEAD,tuple(e+n*r*1.5),r*3.0,7,5,(1,1),1.)
def dewtower(nm,sd,H):
    rg=np.random.default_rng(sd); L(nm); q=G('STALK'); C=path([(0,0,-1.5),(rg.uniform(-1,1),rg.uniform(-1,1),H*.3),(rg.uniform(-2,2),rg.uniform(-2,2),H*.65),(rg.uniform(-3,3),rg.uniform(-3,3),H)],26); q.tube('LIVE_petal_5a1a28_c84048_ff3030_.08_b1',C,lambda t,th:H*(.055-.028*t+.05*max(0,.1-t)/.1)*(1+.07*np.cos(th*6+t*6)),14,(0,1)); P0=[];N=[];l=[]; nn=int(H*8.5)
    for i in range(nn): t=.14+.86*(i/nn); a=i*2.39996; j=t*25; k=int(min(24,j)); c=lerp(C[k],C[k+1],j-k); d=A2(a); P0.append(c+d*H*(.055-.028*t)*.9); N.append(unit(d+Zu*rg.uniform(-.1,.5))); l.append(H*rg.uniform(.07,.15)*(1.1-.3*t))
    hairs(q,P0,N,l,.045+H*.0016); e=C[-1]; [q.leaf('LIVE_petal_e87070_ffd0c0_ff6040_.3_s.5_b1',tuple(e),A2(a)+Zu*.7,Zu,H*.10,H*.028,.7,.2,(7,3),f=(0,1)) for a in np.linspace(0,2*pi,8)[:-1]]
dewtower('dew_a',1,14); dewtower('dew_b',4,24)
L('dewpad'); q=G('ROSETTE'); P0=[];N=[];l=[] # a plate with a rim of fingers. It closes over the middle, in about a day
for i in range(9):
    a=i*.698; d=A2(a); q.leaf('LIVE_petal_5a1a28_d84848_ff3030_.10_b1',tuple(d*.4+Zu*.2),d+Zu*.18,Zu,5.2,1.55,.30,.16,(12,6),shape=lambda v:.22+.78*math.sin(max(0,(v-.25)/.75)*pi*.94+.05)**.6 if v>.25 else .22)
    for j in range(15): r=U(2.2,5.2); s=U(-1.1,1.1)*(1-((r-3.8)/2.4)**2); p=d*r+np.cross(Zu,d)*s+Zu*(.35+.05*r*r*.35); P0.append(p); N.append(unit(d*(r-3.6)*.4+np.cross(Zu,d)*s*.7+Zu*.9)); l.append(U(.5,1.3))
hairs(q,P0,N,l,.04)
# ================================================================ the Theatre
L('seat'); q=G('SEAT'); q.spin('LIVE_leaf_4a2038_8a3a50_601028_.02',sm([(.001,-.2),(.5,-.05),(.72,.35),(.62,.62),(.44,.66),(.001,.56)],12),22,None,0,lambda th,t:1+.05*np.cos(th*6)); q.leaf('LIVE_petal_7a1830_c04050_ff2030_.03',(0,.40,.35),(0,.22,1),(0,-1,0),1.75,.66,.25,.35,(9,6)); [q.leaf('LIVE_leaf_4a2038_8a3a50_601028_.02',(s*.52,.25,.50),(s*.2,-1,.25),(0,0,1),.75,.12,.5,.3,(5,3)) for s in(-1,1)]
L('podman'); q=G('BODY'); q.clay('LIVE_leaf_6a7a50_b0a878_807040_.03_s.1',lambda x,y,z:smin(ell(x,y,z,(0,.02,1.05),(.42,.36,.62)),ell(x,y,z,(0,-.06,1.85),(.36,.36,.46)),.16)+.02*np.cos(np.arctan2(y,x)*7),(-.7,-.7,.3),(.7,.7,2.5),.055,1100,lambda c:np.clip(c[:,2]/2.2,0,1),lambda c:np.clip((c[:,2]-.6)/2,0,1)); h=G('A_slit',(0,-.40,1.86)); h.ball('LIVE_tallow_f8f0d8_ffffff_ffd080_1.0_b1',(0,.10,0),.16,14,8,sq=(1,1,1),d=(0,-1,0)); h.ball('PLAIN_080404_.1_0',(0,-.045,0),.06,10,6,d=(0,-1,0)); [q.leaf('LIVE_leaf_5a6a48_a09868_807040_.03',(s*.03,-.36,1.42),(s*.55,-.32,1),(0,-1,0),1.0,.22,.35,.5,(7,4)) for s in(-1,1)]
L('curtain'); q=G('CURTAIN'); X=np.linspace(-1,1,29); Z=np.linspace(0,1,20); q.grid('LIVE_petal_7a1028_c03048_ff2030_.10_b1_s.9',np.array([[(x*5.2*(.72+.35*z),.55*math.sin(x*11)*(.6+.4*z)+.8*x*x,-30*z-1.2*z**6*math.cos(x*pi*.5)) for x in X] for z in Z]),None,(np.linspace(0,1,20)**2)[:,None],(np.linspace(0,1,20))[:,None]); q.tube('LIVE_petal_d0a040_f8e8a0_ffc040_.35_s.9',[(x*5.2*1.07,.55*math.sin(x*11)+.8*x*x,-30-1.2*math.cos(x*pi*.5)) for x in X],.14,6,(0,1),(1,1))
L('foot'); q=G('LIGHT'); q.leaf('LIVE_petal_e8c890_fff0d0_ffb060_.12',(0,-.25,0),(0,.5,1),(0,1,0),.95,.55,.9,.5,(9,7)); q.ball('EMIT_ffd8a0_8',(0,.05,.36),.13,10,8); q.tube(ST,[(0,.05,0),(0,.05,.28)],.05,6)
L('prompt'); p=P('BOX'); p.box((0,.55,.45),(1.8,.14,.95),'barnwood',.02,1); [p.box((s*.86,0,.45),(.12,1.2,.95),'barnwood',.02,1) for s in(-1,1)]; p.box((0,.05,.95),(1.95,1.35,.10),'barnwood',.02,1); p.box((0,-.15,.30),(1.2,.5,.05),'wood',.01); p.box((-.1,-.2,.345),(.6,.42,.03),'paint#d8caa4',.005,rx=.12) if False else p.box((-.1,-.2,.345),(.6,.42,.03),'paint#d8caa4',.005); p.grid(lambda u,v:(-.1+(u-.5)*.52,-.2+(v-.5)*.3,.362),1,1,'DECAL_ACT TWO~'); p.lathe([(.12,0),(.13,.02),(.03,.05),(.03,.16)],'brass',12,c=(.42,-.1,.33)); p.lathe([(.001,.16),(.03,.2),(.001,.30)],'EMIT_ffc878_9',9,c=(.42,-.1,.33))
# ================================================================ the Compost
L('hand'); q=G('A_hand') # made of what was thrown away; it has never quite got the number of fingers
ROT='LIVE_loam_3a2a20_7a5038_ff5010_.05_b1'
FN=[((-1.5,0,4.6),(-2.4,-.5,7.0),(-2.3,-1.5,8.8)),((-.6,.1,5.0),(-.9,-.4,8.0),(-.8,-1.7,10.0)),((.4,.1,5.0),(.6,-.4,8.2),(.6,-1.9,10.3)),((1.3,0,4.7),(2.0,-.5,7.4),(1.9,-1.7,9.2)),((1.9,0,3.2),(3.6,-.9,4.6),(4.0,-2.2,5.6)),((-1.9,.1,3.6),(-3.5,-.3,5.6),(-3.9,-1.4,7.0))]
def hf(x,y,z):
    d=smin(rc(x,y,z,(0,.3,-1.5),(0,.1,2.2),1.05,1.35),ell(x,y,z,(0,0,3.8),(2.2,1.0,1.9)),.9)
    for a,b,c in FN: d=smin(d,smin(rc(x,y,z,a,b,.60,.50),rc(x,y,z,b,c,.50,.30),.22),.35)
    return d+.16*noise(x,y,z,1.1,6)+.07*noise(x,y,z,3.1,7)
q.clay(ROT,hf,(-5,-3.4,-1.6),(5,2.2,11.2),.19,6500,lambda c:np.clip(.5+.5*np.sin(c[:,2]*1.1),0,1)); [q.tube(TWIG,path([(U(-1.2,1.2),U(-.9,.9),U(0,4)),(U(-2,2),U(-1.4,1.2),U(2,6)),(U(-3,3),U(-2,1.4),U(4,8))],9),np.linspace(.10,.03,9),5) for _ in range(12)]; [q.leaf('LIVE_litter_8a5a30_c08040_502008_.02',(U(-1.8,1.8),U(-1.1,-.7),U(1,5.5)),(U(-1,1),-.6,U(-1,.6)),(0,-1,0),U(.5,1.1),U(.2,.4),.5,.2,(5,3)) for _ in range(26)]
p=P('CAUGHT',(0,0,0)); p.torus((-.3,-1.35,2.6),.42,.07,'rustmetal',20,7,'y'); p.box((1.0,-1.1,1.6),(.7,.3,.5),'paint#c86a34',.05,2)
L('heap'); q=G('HEAP'); q.clay(ROT,lambda x,y,z:z-2.4*np.exp(-((x/3.6)**2+(y/2.8)**2))-.35*noise(x,y,z*.3,.8,8)+.1*noise(x,y,z,2.8,9),(-5,-4.4,-.4),(5,4.4,3.4),.22,1700,lambda c:np.clip(c[:,2]/2.5,0,1)); p=P('THINGS')
with p.at(-1.2,-1.3,1.5,.5,.3,.4): [p.box(((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2),(max(.08,abs(a[0]-b[0])),max(.08,abs(a[1]-b[1])),max(.08,abs(a[2]-b[2]))),'barnwood',.01) for a,b in CH]
with p.at(1.6,-1.0,1.4,.9,.2,1.0): p.torus((0,0,0),.52,.20,'rubber',26,10,'z'); p.cyl((0,0,0),.30,.24,'rustmetal',18)
with p.at(.2,-1.9,1.1,.3,-.5,.2): p.lathe([(.001,0),(.28,.0),(.36,.30),(.24,.50),(.001,.52)],'enamel#a03028',20)
with p.at(.6,.6,2.4,-.4,.5,.8): p.box((0,0,0),(1.5,.9,.10),'paint#d8d4c8',.02); p.box((0,0,.1),(1.2,.6,.05),'solar',.01)
L('vent'); q=G('CHIMNEY'); q.spin(ROT,sm([(3.4,-.6),(2.3,.6),(1.6,2.4),(1.25,4.4),(1.35,5.2)],14),28,None,0,lambda th,t:1+.09*np.sin(th*5+t*7)+.05*np.sin(th*11-t*5)); q.spin('LIVE_mould_ff6a20_ffd080_ff5010_2.6_b1',[(1.3,5.15),(1.0,4.4),(.75,3.4),(.001,3.2)],24,np.array([0,.3,.7,1]),0,lambda th,t:1+.08*np.sin(th*5),inside=True)
# ================================================================ the Heart
L('juniper'); p=P('BODY') # JUNIPER, forerunner crawler, eleven years on. Three metres long, and a good deal of moss
OR='paint#c8622c'; WH='paint#d8d4c8'
p.box((0,0,1.28),(1.30,2.30,.62),WH,.10,3); p.box((0,0,1.62),(1.36,2.36,.07),'darkmetal',.02,1); p.box((0,-1.17,1.26),(1.0,.05,.40),OR,.02); p.box((0,1.18,1.30),(.9,.10,.44),'darkmetal',.03,2); [p.box((s*.67,-.1,1.30),(.05,1.5,.30),OR,.02) for s in(-1,1)]; p.grid(lambda u,v:(.70,-.1+(u-.5)*1.1,1.32+(v-.5)*.20),1,1,'DECAL_JUNIPER~'); p.grid(lambda u,v:(-.70,-.1-(u-.5)*1.1,1.32+(v-.5)*.20),1,1,'DECAL_JUNIPER~'); p.box((.2,.45,1.80),(.80,1.15,.28),'steel',.04,2); [p.cyl((.2-.26+.26*i,.45,1.98),.07,.10,'darkmetal',10) for i in range(3)]; p.lathe([(.36,.02),(.26,.10),(.02,.13)],'steel#c8ccd0',22,c=(-.38,.72,1.72)); p.tube([(-.55,.95,1.66),(-.6,1.0,2.8)],.014,'steel',5); [p.tube([(s*.62,y0,1.05),(s*.80,y1,.78)],.055,'steel',8) for s in(-1,1) for y0,y1 in((-.6,-1.0),(-.1,0),(.5,1.0))]; [p.tube([(s*.80,-1.0,.78),(s*.82,0,.86),(s*.80,1.0,.78)],.045,'steel',8) for s in(-1,1)]
for s in(-1,1):
    for i,y in enumerate((-1.0,0,1.0)): w=P(f'A_w{0 if s<0 else 1}{i}',(s*.90,y,.42)); w.torus((0,0,0),.30,.12,'rubber',24,10,'x'); w.cyl((0,0,0),.24,.20,'steel',18,'x'); [w.box((0,.36*math.cos(a),.36*math.sin(a)),(.26,.10,.05),'rubber',.01) for a in(0,pi/2,pi,3*pi/2)]
m=P('A_mast',(0,-.80,1.66)); m.cyl((0,0,.42),.055,.84,'steel',12); m.cyl((0,0,.06),.13,.12,'darkmetal',16);
m2=P('A_head',(0,-.80,2.56)); m2.box((0,0,.10),(.62,.30,.26),WH,.06,3); m2.box((0,0,.245),(.64,.32,.03),OR,.01); [(m2.cyl((s*.17,-.18,.10),.105,.12,'darkmetal',22,'y'),m2.cyl((s*.17,-.245,.10),.085,.02,'GLASS_102028_.7',22,'y'),m2.cyl((s*.17,-.235,.10),.05,.02,'EMIT_ffc070_5',16,'y')) for s in(-1,1)]; [m2.box((s*.17,-.19,.215),(.24,.16,.02),'darkmetal',.005) for s in(-1,1)]
r=P('FRAME',(0,2.35,0)); [r.tube([(s*.75,.55,0),(s*.32,.1,3.3)],.06,'steel',8) for s in(-1,1)]; r.tube([(0,-1.0,1.4),(0,-.25,3.2)],.06,'steel',8); r.box((0,.05,3.35),(.95,.5,.18),'darkmetal',.03,2); r.cyl((0,.05,2.95),.17,.9,OR,20); [r.tube([(.2,.05,3.2-.12*i),(.42+.05*math.sin(i),-.3,3.0-.1*i),(.2,-1.05,1.7)],.022,'rubber',6) for i in range(3)]
a=P('A_ram',(0,2.40,0)); a.cyl((0,0,1.75),.075,1.9,'steel#c8ccd0',16); a.cyl((0,0,.62),.34,.40,'castiron',26); a.cyl((0,0,.36),.40,.14,'rubber',26); a.torus((0,0,.84),.30,.035,OR,24,6,'z')
q=G('GROWN'); q.clay('LIVE_moss_4a7a48_8ab060_305020_.02',lambda x,y,z:np.abs(z-1.68-.03*np.sin(x*6+y*4))-.045+.6*np.maximum(0,noise(x,y,z*0,1.8,11)+.15)+np.maximum(0,np.abs(x)-.62)+np.maximum(0,np.abs(y-.1)-1.1),(-.8,-1.2,1.55),(.8,1.4,1.95),.04,900); [q.tube(TEN,path([(s*.55,y,1.70),(s*.74,y+.05,1.4),(s*.80,y+U(-.3,.3),.95),(s*.95,y+U(-.4,.4),.4)],9),np.linspace(.018,.008,9),4,(0,1),(0,.3)) for s in(-1,1) for y in(-.7,-.2,.4,.9)]; [q.leaf(TEN,(s*.76,U(-.9,1),U(.7,1.6)),(s,U(-1,1),U(-.5,.5)),Zu,U(.10,.2),U(.03,.05),.6,.2,(3,2)) for s in(-1,1) for _ in range(16)]; [q.leaf('LIVE_petal_f0d0e0_ffffff_ff90c0_.3',(-.45+.05*math.cos(a),-.2+.05*math.sin(a),1.76),(math.cos(a),math.sin(a),.5),Zu,.14,.045,.5,.2,(4,2)) for a in np.linspace(0,2*pi,7)[:-1]]
L('scaffold'); p=P('SCAF'); [p.cyl((x,y,4.5),.06,9.4,'steel',8) for x in(-3,0,3) for y in(-1,1)]; [p.box((0,0,z),(6.6,2.3,.07),'barnwood',.01) for z in(3,6,9)]; [p.tube([(-3.2,y,z),(3.2,y,z)],.045,'steel',7) for y in(-1,1) for z in(.4,4.0,7.0,9.9)]; [p.tube([(-3,1,z),(0,1,z+3)],.04,'steel',6) for z in(0,3,6)]; [p.tube([(2.4+.0,-1.15,0),(2.4,-1.15,9.8)],.035,'steel',6),p.tube([(2.9,-1.15,0),(2.9,-1.15,9.8)],.035,'steel',6)]; [p.tube([(2.4,-1.15,z),(2.9,-1.15,z)],.022,'steel',5) for z in np.arange(.4,9.8,.36)]
L('tally'); p=P('WALL'); p.box((0,0,1.7),(5.2,.14,3.2),'slate',.04,2); [p.box((s*2.66,0,1.7),(.14,.22,3.5),'barnwood',.02) for s in(-1,1)]; [p.box((-2.35+.30*(i%16)+.045*j,-.085,2.9-.26*(i//16)+.012*math.sin(i*3+j)),(.012,.012,.17),'PLAIN_d8d8d0_.9_0',0) for i in range(150) for j in range(4)]
L('bedroll'); p=P('MAT'); p.box((0,0,.08),(.95,2.1,.16),'canvas#a89878',.06,3); p.box((0,-.75,.22),(.62,.36,.16),'canvas#c86a34',.07,3); p.box((.75,-.7,.18),(.36,.30,.36),'barnwood',.02); p.lathe([(.05,.0),(.06,.02),(.02,.04),(.02,.18)],'brass',10,c=(.75,-.7,.36)); p.lathe([(.001,.18),(.05,.22),(.001,.32)],'EMIT_ffc878_7',9,c=(.75,-.7,.36))
finish('under3',8,16,2.6)
