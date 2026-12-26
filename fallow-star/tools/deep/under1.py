"""The Understorey, the kind rooms: the yard under the Taproot, the Lamp Orchard, the Quilt, Lily Water, the Bathhouse. under1.py [look [names]]. z up, a thing stands on z=0 or hangs from it"""
from grow import *
from grow import S as SCR_
rg=np.random.default_rng(12); U=lambda a,b:rg.uniform(a,b); SP[0]=120
BARK='LIVE_bark_6a5248_4a6a4a_304020_0'; TWIG='LIVE_bark_5a4a44_8a6a78_402030_0_s.5'; WD='LIVE_wood_8a6a4a_b08a5a_402010_0'; MOSS='LIVE_moss_4a7a48_8ab060_305020_.02'; TEN='LIVE_leaf_5a8a50_a8c860_507020_.04'
# ================================================================ the Lamp Orchard
def lantern(q,c,r,k=16,n=9,fine=False):
    c=np.asarray(c,float); lb=lambda th,t:(1+.15*np.abs(np.cos(th*2.5))**2.2*math.sin(min(1,t*1.1)*pi)); a=np.linspace(0,1,n+1); q.spin('LIVE_petal_ff8a28_ffd070_ff7018_1.6_b1',[(r*(math.sin(min(1.,x*.93+.04)*pi)**.66)*(1-.12*x) if 0<i else .001,r*(1.25-2.5*x)) for i,x in enumerate(a)],k,None,1.,lb,c)
    for i in range(5): t=i*1.2566+.63; q.leaf('LIVE_leaf_5a7038_c87a40_806020_.1',c+Zu*r*1.18,A2(t)-Zu*.35,-Zu,r*1.05,r*.34,.9,.2,(5,3),f=(1,1))
    if fine: q.ball('EMIT_ffe0a0_5',c,r*.36,14,9)
for nm,sd,H,nb in(('uptree_a',3,34,6),('uptree_b',8,27,5),('uptree_c',15,40,7)):
    rg=np.random.default_rng(sd); L(nm); q=G('TREE'); tw=U(3,6); C=path([(0,0,2.5),(U(-1,1),U(-1,1),-H*.12),(U(-3,3),U(-3,3),-H*.28),(U(-3.5,3.5),U(-3.5,3.5),-H*.46)],16); sr=H/34
    q.tube(BARK,C,lambda t,th:sr*(1.25+2.6*max(0,1-t*3.2)**1.8+.35*t)*(1+(.17*np.abs(np.sin(th*2.5+t*tw))**.7-.08)*(1+.8*max(0,1-t*3))),30,(0,.7))
    for i in range(8): a=i*.7854+U(-.2,.2); l=U(6,12)*sr; q.tube(BARK,path([A2(a)*1.3*sr-Zu*3.2*sr,A2(a+.05)*3.1*sr-Zu*1.0,A2(a+.12)*l*.6-Zu*.35,A2(a+U(-.4,.4))*l+Zu*1.0],10),np.linspace(1.25,.28,10)*sr,8,(0,.4))
    e=C[-1]
    for i in range(nb):
        a=i*6.283/nb+U(-.25,.25); l=U(8,13)*sr; d=U(.20,.42)*H; B=path([C[-3],e+A2(a)*l*.30-Zu*1.2*sr,e+A2(a+.12)*l*.75-Zu*d*.42,e+A2(a+.2)*l-Zu*d*.80],14); q.tube(BARK,B,np.linspace(.85,.20,14)*sr,9,(.4,1.),(0,.25))
        for j in range(3):
            b=B[[7,10,13][j]]; g=a+(j-1)*1.1+U(-.4,.4); t=path([b,b+A2(g)*U(1.4,2.6)-Zu*.3,b+A2(g+.3)*U(2.4,4.)-Zu*U(1.4,2.6)],6); q.tube(TWIG,t,np.linspace(.20,.07,6)*sr,5,(.2,1),(.25,.5)); n=t[-1]
            for k in range(13): g2=k*2.4+j; s=t[1+k%5]; q.leaf('LIVE_leaf_2a7a6a_c85aa8_60b0a0_.10_s.8',s,A2(g2)+Zu*U(-.2,.5),-Zu,U(2.4,4.4)*sr,U(.42,.70)*sr,U(.9,1.7),.22,(7,2),f=(.4,1),g=(0,U(.7,1)),wav=.1)
            z=U(.9,2.2)*sr; q.tube(TWIG,[n,n-Zu*z],.045,4,(1,1),(.5,.8)); lantern(q,n-Zu*(z+1.25*sr),U(.72,1.05)*sr)
L('lantern'); q=G('FRUIT'); lantern(q,(0,0,0),1.,30,16,True); q.tube(TWIG,path([(0,0,1.2),(.05,0,1.7),(.35,.1,2.1)],6),np.linspace(.10,.05,6),6,(1,1),(1,1))
L('fallen'); rg=np.random.default_rng(4); q=G('FRUIT') # last year's: only the veins are left, and somebody's nest in it
for i in range(10): a=i*.6283; t=np.linspace(.03,.97,12); q.tube('LIVE_wood_c8a878_e8d0a0_a07030_.1',np.stack([1.1*np.sin(t*pi)**.66*np.cos(a),1.1*np.sin(t*pi)**.66*np.sin(a),1.0-1.9*t+.35*np.sin(a)],1)+np.array([0,0,.95]),.030,5)
for j in range(7): z=.12+.76*j/6; q.tube('LIVE_wood_c8a878_e8d0a0_a07030_.1',[(1.1*math.sin(z*pi)**.66*math.cos(a)*(1+.02*math.sin(a*10)),1.1*math.sin(z*pi)**.66*math.sin(a),1.95-1.9*z+.35*math.sin(a)+.05*math.sin(a*10)) for a in np.linspace(0,2*pi,31)],.016,4)
q.ball('LIVE_fluff_e8d8d0_ffffff_c09080_.1',(0,0,.35),.55,14,8,(0,1),0,(1,1,.55)); lantern(q,(0,0,.62),.20,12,7)
# ================================================================ the Quilt
def cushion(nm,sd,R0,H,c0,c1,c2):
    L(nm); q=G('CAP'); nd=[(U(.25,.85),i*2.4) for i in range(17)]
    def dim(th,t):
        x=np.sin(t*pi*.5)*np.cos(th); y=np.sin(t*pi*.5)*np.sin(th); d=0*th
        for r,a in nd: d=d+np.exp(-((x-r*math.cos(a))**2+(y-r*math.sin(a))**2)/.0065)
        return 1-.05*d*0,-.10*R0*np.minimum(d,1.)
    a=np.linspace(0,1,15); q.spin(c0,[(R0*math.sin(x*pi*.5)**.9*(1. if x<.93 else 1.),H+R0*.52*math.cos(x*pi*.5)**.8) for x in a]+[(R0*1.03,H-.10*R0),(R0*.96,H-.17*R0)],72,None,0,dim)
    q.spin('LIVE_gill_f0d0c0_d890a0_c06060_.12',[(R0*.96,H-.17*R0),(R0*.70,H-.06*R0),(R0*.42,H-.02*R0),(R0*.20,H-.10*R0)],60,None,0,lambda th,t:(1,.022*R0*np.cos(th*30)*np.sin(t*pi)))
    q.spin(c1,[(R0*.30,-1.),(R0*.25,H*.18),(R0*.19,H*.5),(R0*.20,H*.86),(R0*.27,H-.02*R0)],26,None,0,lambda th,t:1+.05*np.sin(th*9)+.03*np.sin(th*4+t*6))
    P_=R0*.30; q.spin(c2,[(R0*.215,H*.70),(R0*.40,H*.60),(R0*.47,H*.51),(R0*.45,H*.50)],40,None,.4,lambda th,t:(1+.07*np.sin(th*11)*t,.12*R0*np.sin(th*7)*t*t)) # a skirt
    for r,a in nd[:17]: z=H+R0*.52*math.cos(math.asin(r))**.8-.10*R0; q.ball(c1,(R0*r*math.cos(a),R0*r*math.sin(a),z+.02*R0),R0*.030,10,6,(.6,1),0,(1,1,.5))
cushion('button_a',1,5.6,7.4,'LIVE_petal_e89a88_f8d0a8_d06050_.10','LIVE_tallow_f0e0c8_d8b8a0_c09070_.05','LIVE_petal_f8e8d8_f0b0a0_e08070_.08'); rg=np.random.default_rng(5); cushion('button_b',2,3.4,4.0,'LIVE_petal_8a9ad8_d8c8f0_6060c0_.10','LIVE_tallow_e8e0f0_b8b0d0_8080b0_.05','LIVE_petal_f0f0ff_c0b0e0_9080c0_.08'); rg=np.random.default_rng(9); cushion('button_c',3,8.2,11.5,'LIVE_felt_c8a858_f0e0a8_a08030_.07','LIVE_tallow_e8dcb8_c8b088_a08050_.05','LIVE_petal_fff4d8_e0c890_c0a050_.08')
L('brassbed'); rg=np.random.default_rng(6); q=G('BED') # it has seen one, once. It has the general idea
B1='LIVE_wood_c89a48_e8c878_805010_.03'
for y,h in((-3.6,3.2),(3.6,4.6)):
    q.tube(B1,path([(-2.5,y,0),(-2.45,y,h*.6),(-1.9,y,h),(0,y+.05,h*1.10),(1.9,y,h),(2.45,y,h*.6),(2.5,y,0)],34),.17,10,(0,1)); [q.tube(B1,path([(x,y,.9),(x+.1*math.sin(x*3),y+.05,h*.5),(x*.94,y,h*(1.02-.02*x*x))],8),.075,7) for x in np.linspace(-1.9,1.9,7)]; q.tube(B1,[(-2.45,y,.95),(2.45,y,.95)],.10,8); [q.ball(B1,(s*2.45,y,h*.62),.28,12,8) for s in(-1,1)]; [q.leaf(TEN,(s*2.5,y,h*.55),(s,0,.6),Zu,.9,.24,.8,.2,(6,3),f=(.2,1)) for s in(-1,1)]
[q.tube(B1,[(s*2.4,-3.6,.95),(s*2.4,3.6,.95)],.13,8) for s in(-1,1)]
q.clay(MOSS,lambda x,y,z:rbox(x,y,z,(0,0,1.35),(2.25,3.45,.42),.35)-.03*sn(x,y,z,1.7,3),(-2.7,-3.9,.6),(2.7,3.9,2.1),.10,1400,lambda C:np.clip(.3+.3*np.sin(C[:,0]*3)*np.sin(C[:,1]*3),0,1))
PC=['LIVE_petal_c85a6a_e89a90_a03030_.05','LIVE_leaf_3a7a5a_7ab070_306020_.05','LIVE_felt_d8b060_f0d8a0_a07020_.05','LIVE_ly_4a6ab0_8aa0d8_304080_.05','LIVE_petal_f0e0d0_ffffff_c0a080_.05','LIVE_moss_7a9a50_b0c870_506020_.05']
def top(x,y): return 1.86+.05*math.sin(x*2.1+y)+.10*math.cos(x*1.2)-.02*y+(.0 if abs(x)<2.25 else -(abs(x)-2.25)*1.6)+.03*math.sin(x*6.28/.9)*math.sin(y*6.28/.9)
for i in range(6):
    for j in range(6):
        x0=-2.75+i*.916; y0=-3.4+j*.86; q.grid(PC[(i*2+j*3+(i*j)%2)%6],[[(x0+.916*u,y0+.86*v,top(x0+.916*u,y0+.86*v)+.05*math.sin(u*pi)*math.sin(v*pi)) for u in np.linspace(0,1,5)] for v in np.linspace(0,1,5)],None,.4+.3*((i+j)%2),0,out=(x0,y0,-9))
q.clay('LIVE_fluff_fff8f0_ffffff_e0c0b0_.06',lambda x,y,z:smin(rbox(x,y,z,(-1.05,2.75,2.15),(.95,.62,.30),.28),rbox(x,y,z,(1.05,2.75,2.15),(.95,.62,.30),.28),.05)+.16*np.exp(-((x+1.05)**2+(y-2.7)**2)/.13)*(z>2.1),(-2.4,1.9,1.7),(2.4,3.6,2.8),.075,900)
# ================================================================ Lily Water
def pad(nm,R0,sd,nr=15,k=112):
    rg=np.random.default_rng(sd); L(nm); q=G('PAD'); th=np.linspace(0,2*pi,k+1); gate=np.minimum(1,np.minimum(np.abs(((th+pi)%(2*pi))-pi),np.abs(((th)%(2*pi))-pi))*R0/3.6); gate=np.clip((gate-.55)/.45,0,1); gate=gate*gate*(3-2*gate); t=np.r_[np.linspace(.0,.93,nr),[.965,.99,1.,1.005]]; Zr=lambda x:np.where(x<.93,0,0)
    rows=[]; und=[]
    for x in t:
        rib=.10*np.maximum(0,1-np.abs(((th*18/2/pi)%1)-.5)*7)*min(1,x*3)*(x<.95)*-1; up=1.25*R0/11*np.clip((x-.93)/.075,0,1)**1.3*gate; r=R0*min(x,1.)*(1+.012*np.sin(th*7+sd)); z=.35+.03*np.sin(th*18)*x+.05*np.sin(r*.9+th*3)*x+rib+up-.10*(1-gate)*max(0,(x-.8)/.2); rows.append(np.stack([r*np.cos(th),r*np.sin(th),z],-1)); und.append(np.stack([r*np.cos(th)*1.004,r*np.sin(th)*1.004,z-(.10+.14*(1-x))],-1))
    q.grid('LIVE_leaf_2a7a58_7ac070_60c080_.05_b1',np.array(rows),None,(np.array(t)**3)[:,None],0,out=(0,0,-60)); q.grid('LIVE_leaf_9a3048_d86a70_c04040_.10_b1',np.array(und),None,(np.array(t)**2)[:,None],0,out=(0,0,60)); e=np.stack([rows[-1],und[-1]]); q.grid('LIVE_leaf_9a3048_e08080_c04040_.10',e,None,1.,0,out=(0,0,.5))
    for i in range(18): a=(i+.5)*2*pi/18; q.tube('LIVE_leaf_b84a50_e89a80_c04040_.12_b1',[A2(a)*r+Zu*(.10-.30*(1-r/R0)) for r in np.linspace(R0*.04,R0*.97,7)],np.linspace(.34,.07,7)*R0/11,6)
    for r in(.35,.6,.82): q.tube('LIVE_leaf_b84a50_e89a80_c04040_.12_b1',[A2(a)*R0*r+Zu*(.08-.20*(1-r)) for a in np.linspace(0,2*pi,55)],.08*R0/11,5)
    q.tube('LIVE_leaf_6a4a3a_a86a58_603020_.03_s1',path([(0,0,0),(.6,.3,-9),(-1.1,.8,-19),(.4,-.8,-30),(0,0,-38)],16),np.linspace(.62,.45,16)*R0/11,9,(1,0),(0,0))
pad('pad_a',11.,1); pad('pad_b',7.2,2,12,84); pad('pad_c',15.5,3,18,140)
L('lily'); rg=np.random.default_rng(7) # the petals come one to a ring; the world puts the rest round
for i,(l,w,cu,col) in enumerate([(5.4,1.45,.75,'LIVE_petal_fff0f6_f090c8_ff90c0_.30_b1'),(4.7,1.30,.80,'LIVE_petal_fffaf4_f8b0d0_ffa0b0_.34_b1'),(3.5,.95,.85,'LIVE_petal_fffff0_ffd8c0_ffc080_.42_b1')]): q=G(f'P_petal{i}',(i*8,0,0)); q.leaf(col,(0,0,0),(0,0,1),(0,-1,0),l,w,-cu,.42,(14,8),shape=lambda v,w_=w:w_*(math.sin(min(1,v*.90+.08)*pi)**.75)*(1.05-.25*v),wav=.03,f=(0,.3),rib=-.05)
q=G('P_heart',(28,0,0)); q.spin('LIVE_petal_f8c850_ffe8a0_e09020_.30',[(0,.62),(.55,.60),(.95,.42),(.80,.05),(.30,-.5)],24,None,0,lambda th,t:1+.04*np.cos(th*12)); q.tube('LIVE_leaf_5a4a4a_a06060_603020_.03',path([(0,0,-.3),(.2,.1,-3),(-.2,.1,-7)],8),.30,9)
for i in range(46): a=i*2.4; r=.30+.62*(i/46); h=1.9-1.0*(i/46); c=A2(a); q.tube('LIVE_petal_ffc030_fff0a0_f0a020_.8_b1',path([c*r*.8+Zu*.5,c*r*1.05+Zu*(.5+h*.55),c*(r*1.0-.12)+Zu*(.5+h)],6),np.array([.055,.05,.045,.05,.075,.03]),5,(0,1),(0,.4))
for i in range(5): a=i*1.2566; q.leaf('LIVE_leaf_3a6a48_b86a70_50a050_.05',A2(a)*.6-Zu*.1,A2(a)*1.0+Zu*.10,Zu,4.4,1.1,.35,.3,(9,5))
L('jetty'); q=G('LEAF'); n=22 # a leaf somebody has put a foot on, so long ago that it stayed down
PJ=[];Q_=[]
for i in range(n+1):
    v=i/n; w=3.9*(math.sin(min(1,v*.86+.13)*pi)**.55); y=-v*27; z=.55*math.sin(v*pi)*1.0+.42-1.1*max(0,(.10-v)/.10)-0.25*max(0,(v-.92)/.08); x=np.linspace(-1,1,13); zz=z+np.where(np.abs(x)>.86,(np.abs(x)-.86)/.14*.55*math.sin(min(1,v*1.02)*pi)**.5,0)+.05*np.cos(x*30)-.10*np.exp(-(x/.06)**2); PJ.append(np.stack([x*w+.5*math.sin(v*4),0*x+y,zz],-1)); Q_.append(np.stack([x*w+.5*math.sin(v*4),0*x+y,zz-.16],-1))
q.grid('LIVE_leaf_3a7a48_a8b858_80a040_.03',PJ,None,np.linspace(0,1,n+1)[:,None],0,out=(0,-13,-40)); q.grid('LIVE_leaf_6a5a40_a89060_605020_.02',Q_,None,.4,0,out=(0,-13,40)); q.tube('LIVE_leaf_8a7a48_c8b868_605020_.02',[(p[6][0],p[6][1],p[6][2]-.10) for p in PJ],np.linspace(.42,.10,n+1),8); [q.tube(WD,path([(s*1.6,-y,.3),(s*1.7,-y,-2),(s*2.0,-y,-6)],6),.22,8) for s in(-1,1) for y in(9,17)]
L('tea'); rg=np.random.default_rng(21); q=G('GOURD'); GR='LIVE_wood_d89a50_f0c880_c06820_.05'; lb=lambda th,t:1+.055*np.abs(np.cos(th*4.5))**.6*math.sin(t*pi)**.5-.03
q.spin(GR,[(1.1,0),(2.6,.25),(4.0,1.4),(4.75,3.2),(4.55,5.0),(3.5,6.6),(2.35,7.9),(2.05,9.0),(2.35,10.1),(2.1,11.3),(1.2,12.2),(.5,12.6)],72,np.linspace(0,1,12),0,lb)
q.tube('LIVE_bark_6a7a48_a08a58_405020_0',path([(0,0,12.4),(.3,.1,13.4),(1.2,.3,14.4),(2.3,.2,14.6),(2.9,.1,13.9),(2.4,0,13.4)],18),np.linspace(.55,.16,18),9,(0,1)); q.tube('LIVE_bark_5a6a48_8a7a58_405020_0',path([(0,0,.4),(.5,.2,-8),(-.6,.5,-20),(.2,0,-37)],18),lambda t,th:(1.3+.5*t+1.2*max(0,.12-t)/.12)*(1+.12*np.cos(th*5+t*9)),18,(1,0))
q.spin('LIVE_leaf_5a8a50_c8b060_70a040_.04',[(1.2,-.05),(4.2,-.10),(7.6,.10),(8.6,.42),(8.75,.62)],80,None,0,lambda th,t:(1+.03*np.cos(th*9)*t,.06*np.cos(th*24)*t)); q.spin('LIVE_leaf_7a5a48_a88060_603020_.03',[(1.2,-.35),(4.2,-.40),(7.6,-.12),(8.75,.60)],60,None,0,lambda th,t:1+.03*np.cos(th*9)*t)
RA=[a for a in np.linspace(0,2*pi,37)[:-1] if not(4.50<a<4.95)]
for a in RA: q.tube(TEN,path([A2(a)*8.35+Zu*.35,A2(a+.03)*8.65+Zu*.9,A2(a)*8.45+Zu*1.62],6),np.linspace(.07,.05,6),5)
q.tube(TEN,[A2(a)*8.45+Zu*(1.66+.05*math.sin(a*9)) for a in np.linspace(4.95,4.50+2*pi,90)],.085,7); q.tube(TEN,[A2(a)*8.55+Zu*(1.0+.05*math.sin(a*11)) for a in np.linspace(4.95,4.50+2*pi,90)],.05,5)
WN=[(.35,3.6,.95),(1.55,3.5,.85),(2.55,3.7,1.0),(3.55,3.4,.8),(5.75,3.5,.9),(.9,9.6,.55),(4.0,9.7,.5)]
for a,z,r in WN:
    R0=(4.72 if z<6 else 2.30)*lb(np.array([a]),.3)[0]; c=A2(a)*R0+Zu*z; q.spin('LIVE_wood_a87038_d8a860_804010_.02',[(r*.98,-.25),(r*1.02,.10),(r*1.16,.16),(r*1.24,.05),(r*1.20,-.25)],24,None,0,None,c,0,2*pi,A2(a)); p=P('W',tuple(c+A2(a)*.02),(pi/2,0,a+pi/2)); p.cyl((0,0,0),r*.98,.05,'EMIT_ffc070_1.5',20); p.box((0,0,.06),(r*1.9,.07,.08),'wood#8a5a30'); p.box((0,0,.06),(.07,r*1.9,.08),'wood#8a5a30'); [q.leaf('LIVE_petal_c84858_f09a80_c04030_.08',c+Zu*r*1.12+A2(a+g*.20)*.0+np.cross(Zu,A2(a))*g*r*.55,A2(a)*1.1+Zu*.25,-Zu,r*1.35,r*.50,.7,.25,(6,4),f=(0,.3)) for g in(-1,0,1)]
a=-pi/2; c=A2(a)*4.72+Zu*0; p=P('A_door',(-1.05,-4.62,.15)); p.poly([(0,0),(2.1,0),(2.1,2.2)]+[(1.05+1.05*math.cos(t),2.2+1.05*math.sin(t)) for t in np.linspace(.15,pi-.15,11)]+[(0,2.2)],'wood#9a4a34',-.14,'y',.02); [p.box((x,-.16,1.6),(.05,.04,2.9 if abs(x-1.05)<.6 else 2.4),'wood#6a2c20') for x in(.42,.84,1.26,1.68)]; [p.box((.75,-.18,z),(1.4,.05,.14),'brass',.015) for z in(.7,2.3)]; p.torus((1.72,-.22,1.5),.13,.03,'brass',18,7,'y'); p.cyl((1.05,-.16,2.55),.32,.06,'EMIT_ffc070_1.5',16,'y')
q.tube('LIVE_wood_a87038_d8a860_804010_.02',path([(-1.3,-4.75,.1),(-1.32,-4.85,1.4),(-1.2,-4.85,2.6),(-.55,-4.75,3.45),(0,-4.7,3.62),(.55,-4.75,3.45),(1.2,-4.85,2.6),(1.32,-4.85,1.4),(1.3,-4.75,.1)],36),.20,9)
p=P('SIGN',(2.6,-6.7,0)); p.cyl((0,0,1.5),.06,3.0,'wood#6a4a30',8); p.box((0,-.02,2.6),(1.5,.09,.62),'wood#c8a468',.03,2); p.grid(lambda u,v:((u-.5)*1.4,-.075,2.6+(v-.5)*.5),1,1,'DECAL_TEA~'); q.tube(TEN,[(2.6+.12*math.cos(t*16),-6.7+.12*math.sin(t*16),t*2.3) for t in np.linspace(0,1,50)],.035,5); q.leaf(TEN,(2.7,-6.8,2.3),(1,-.5,.5),Zu,.5,.14,.8,.2,(5,3))
q.spin('LIVE_wood_b08050_d8a870_603010_.02',[(0,1.02),(.95,1.0),(1.02,.92),(.22,.80),(.16,.35),(.55,.12)],26,None,0,None,(5.9,-2.6,.35)); [q.spin('LIVE_felt_b84848_e08070_802020_.04',[(0,.62),(.42,.60),(.50,.50),(.20,.36),(.18,.10),(.36,.0)],18,None,0,None,(5.9+1.7*math.cos(t),-2.6+1.7*math.sin(t),.32)) for t in(.4,3.4)]
p=P('CUPS',(5.9,-2.6,1.37))
for x,y in((-.42,.1),(.42,-.12)): p.lathe([(0,.02),(.10,.02),(.17,.10),(.19,.25),(.175,.25),(.155,.11),(0,.06)],'enamel#e8e0d0',18,c=(x,y,0)); p.torus((x+.21,y,.14),.065,.018,'enamel#e8e0d0',14,6,'y'); p.lathe([(0,.0),(.24,.0),(.28,.03),(0,.02)],'enamel#e8e0d0',18,c=(x,y,0)); p.cyl((x,y,.205),.165,.01,'PLAIN_5a2a10_.08_0',16)
p.lathe([(0,0),(.24,0),(.33,.12),(.33,.28),(.20,.42),(.07,.46),(.09,.50),(0,.54)],'enamel#4a6a88',20,c=(0,.42,0)); p.tube([(.30,.42,.16),(.46,.42,.30),(.52,.42,.40)],.045,'enamel#4a6a88',8,smoothn=4); p.tube([(-.30,.42,.34),(-.48,.42,.30),(-.46,.42,.12),(-.31,.42,.10)],.03,'enamel#4a6a88',7,smoothn=4)
for i in range(12): v=i/11; a=4.72-v*1.9; c=A2(a)*(9.7+.0*v)+Zu*(-.05-v*.0); q.leaf('LIVE_leaf_4a7a48_90a850_60a040_.03',A2(a)*8.7+Zu*(.36-.16*i),A2(a),Zu,2.6,.55,.05,.12,(5,4)) if i<1 else None
# ================================================================ the Bathhouse
for nm,sd,H in(('stamen_a',2,26),('stamen_b',5,21)):
    rg=np.random.default_rng(sd); L(nm); q=G('STEM'); C=path([(0,0,-1),(.6,-.6,H*.35),(.2,-3.0,H*.72),(-.4,-7.2,H*.97),(-.4,-10.5,H*.93)],24); q.tube('LIVE_petal_fff0e8_f0a8a0_ff9080_.10_b1',C,lambda t,th:(.85-.5*t)*(1+.05*np.cos(th*6+t*7)),14,(0,1)); e=C[-1]; q=G('A_anther',tuple(e)); q.tube('LIVE_petal_f0a8a0_ffd0a0_ff9060_.2',[(0,0,.1),(0,0,-.9)],.16,8)
    for s in(-1,1): q.clay('LIVE_tallow_e8a020_ffe070_f09010_.55_b1',lambda x,y,z,s=s:np.sqrt(((x-s*.62-.0*z)/.55)**2+((y)/.55)**2+((z+2.3-.10*x*x)/1.9)**2)*.55-.55+.10*np.exp(-((x-s*.95)**2)/.01)*(y<9)+.02*sn(x,y,z,4,2),(-1.7,-1.,-4.8),(1.7,1.,.2),.11,900,lambda C:np.clip(.5+.5*np.sin(C[:,2]*3),0,1))
    [q.ball('EMIT_ffd880_3',(U(-1.1,1.1),U(-.6,.6),U(-3.9,-.8)),U(.05,.10),7,5) for _ in range(14)]
L('pistil'); q=G('STEM'); q.spin('LIVE_petal_f8d8c0_f0a0a0_ff8070_.10_b1',[(4.2,-1.4),(2.9,.6),(1.9,3.4),(1.45,7),(1.3,10.6),(1.7,12.4)],40,None,0,lambda th,t:1+.06*np.cos(th*3)+.02*np.cos(th*15))
for i in range(3): a=i*2.0944; q.leaf('LIVE_petal_ffc8b0_e86888_ff7070_.22_b1',A2(a)*1.0+Zu*12.1,A2(a)+Zu*.9,-Zu,4.6,1.5,1.7,.5,(14,8),shape=lambda v:1.5*(.45+.55*math.sin(min(1,v*.9+.05)*pi)),f=(0,.2)); q.ball('LIVE_resin_ffe8d0_ffffff_ffc0a0_.5',A2(a)*4.05+Zu*12.0,.42,14,10,(0,1),0,(1,1,1.25))
L('rim'); rg=np.random.default_rng(3); q=G('RIM'); n=26 # the lip of the bowl, 46 metres across the middle
th=np.linspace(0,2*pi,n*14+1); ph=.35*np.sin(th*3+1)+.25*np.sin(th*7); rows=[]
for t in np.linspace(0,1,13): # one long frill: it stands up, leans out, and turns over at the edge
    w=max(0,t-.18)/.82; r=43.0+3.2*t+5.2*w**1.8+(1.15*w**1.3)*np.cos(th*n+ph*4)+.35*w*np.cos(th*n*2.5+2); z=-1.4+4.6*math.sin(min(1,t*1.12)*pi*.56)-1.5*w**3+(1.05*w**1.2)*np.sin(th*n+ph*4+.9)+.32*w**2*np.sin(th*n*3+ph*5); rows.append(np.stack([r*np.cos(th),r*np.sin(th),z],-1))
q.grid('LIVE_petal_f8d8d0_f08898_ff9080_.12_b1',np.array(rows),None,np.linspace(0,1,13)[:,None]**1.4,0,out=(0,0,-90)); q.grid('LIVE_petal_fff0e8_f8b8b8_ff9080_.10_b1',np.array([p*np.array([.997,.997,1])-np.array([0,0,.05]) for p in rows[::3]]),None,np.linspace(0,1,5)[:,None],0,out=(0,0,3))
L('towels'); rg=np.random.default_rng(8); q=G('STOOL'); q.spin('LIVE_tallow_f0e0d0_d8b0a0_c08070_.05',[(0,1.6),(1.7,1.55),(1.95,1.35),(1.6,1.1),(.7,.8),(.55,.4),(1.0,.05),(1.2,-.3)],30,None,0,lambda th,t:1+.04*np.cos(th*5))
for i in range(6): r=U(-.12,.12); q.clay(['LIVE_leaf_a8c890_d8e8c0_90b070_.05','LIVE_petal_f8d0c8_ffffff_e0a0a0_.05','LIVE_leaf_88b0a8_c0e0d8_70a090_.05'][i%3],lambda x,y,z,i=i,r=r:rbox(x*math.cos(r)+y*math.sin(r),y*math.cos(r)-x*math.sin(r),z,(0,0,1.78+i*.30),(1.0,.68,.10),.12)-.012*np.sin(z*60),(-1.6,-1.2,1.4+i*.30),(1.6,1.2,2.2+i*.30),.055,420,lambda C:np.clip((C[:,0]+1)/2,0,1))
# ================================================================ the yard: what JUNIPER brought, and what has been made of it
L('lift'); p=P('CAGE'); W1='wood#8a6a48'; 
[p.box((x,0,-.12),(.98,9.6,.22),W1,.02,2) for x in np.arange(-4.5,4.6,1.0)]; [p.box((0,y,-.38),(10.2,.34,.30),'wood#5a4230',.02,2) for y in(-4.2,-1.4,1.4,4.2)]
q=G('WOVEN')
for sx in(-1,1):
    for sy in(-1,1): q.tube(BARK,path([(sx*5.0,sy*4.9,-1.0),(sx*5.15,sy*5.0,2.4),(sx*4.6,sy*4.4,6.2),(sx*2.0,sy*1.9,8.6),(sx*.2,sy*.2,9.4)],18),np.linspace(.34,.20,18),10,(0,1)); q.tube(TEN,[(sx*5.0+.42*math.cos(t*20),sy*4.9+.42*math.sin(t*20),t*5.6-.4) for t in np.linspace(0,1,70)],.06,5,(0,1)); [q.leaf(TEN,(sx*5.0+.4*math.cos(t),sy*4.9+.4*math.sin(t),t*.55),(math.cos(t),math.sin(t),.7),Zu,.8,.2,.9,.2,(5,3),f=(0,1)) for t in(1,2.4,4,5.5,7,8.6)]
for z in(.9,1.7): [q.tube(BARK,path([(sx*5.1,-4.9,z),(sx*5.3,0,z+.12),(sx*5.1,4.9,z)],12),.10,7) for sx in(-1,1)]
for sx in(-1,1):
    for i in range(17): y=-4.6+i*.575; q.tube('LIVE_wood_a88a58_c8b078_604020_0',path([(sx*5.05,y,-.1),(sx*(5.28 if i%2 else 4.98),y+.28,.9),(sx*5.05,y+.1*(-1)**i,1.75)],6),.05,5)
p.torus((0,0,9.6),.55,.13,'castiron',20,9,'x'); p.cyl((0,0,9.6),.62,.18,'castiron#8a8a88',20,'x'); p.cyl((0,-.6,22),.07,25,'hemp',8); p.cyl((0,.6,22),.07,25,'hemp',8)
with p.at(4.2,4.0,0): p.box((0,0,.55),(.7,.5,1.1),'paint#c86a34',.04,2); p.tube([(0,-.1,1.1),(0,-.35,1.75)],.045,'steel',8); p.lathe([(0,-.11),(.10,-.05),(.10,.05),(0,.11)],'rubber#8a2020',12,c=(0,-.36,1.8)); p.box((0,-.26,.75),(.5,.02,.3),'steel',.005); p.grid(lambda u,v:((u-.5)*.46,-.275,.75+(v-.5)*.24),1,1,'DECAL_UP~')
with p.at(-4.3,4.2,3.4): p.tube([(0,0,1.2),(0,0,.4)],.02,'steel',6); p.lathe([(.05,.4),(.20,.34),(.24,.25),(.20,.24)],'enamel#3a6a5a',16); p.lathe([(.14,.24),(.17,.05),(.12,-.14),(0,-.16)],'GLASS_clear',14,cap=False); p.ball if False else p.lathe([(0,.20),(.06,.14),(.06,-.02),(0,-.08)],'EMIT_ffd090_8',10)
L('stove'); p=P('STOVE'); p.box((0,0,.62),(1.1,.8,.75),'castiron',.05,2); [p.tube([(sx*.42,sy*.28,.26),(sx*.52,sy*.36,0)],.05,'castiron',7) for sx in(-1,1) for sy in(-1,1)]; p.box((0,0,1.02),(1.2,.9,.06),'castiron#9a9a98',.015,2); p.box((-.18,-.415,.62),(.56,.04,.42),'castiron#7a7a78',.02,2); [p.box((-.18,-.44,.52+i*.09),(.40,.02,.03),'EMIT_ff7a20_3') for i in range(3)]; p.tube([(.04,-.47,.66),(.04,-.47,.56)],.02,'brass',7); p.cyl((.35,.18,1.9),.11,1.75,'darkmetal',14); p.tube([(.35,.18,2.75),(.42,.3,3.1),(.62,.55,3.3)],.11,'darkmetal',12,smoothn=4)
p.lathe([(0,0),(.24,0),(.29,.08),(.27,.24),(.14,.36),(.05,.38),(.06,.42),(0,.45)],'enamel#b83a2c',22,c=(-.22,-.05,1.05)); p.tube([(-.22+.25,-.05,1.18),(.14,-.05,1.30),(.20,-.05,1.38)],.035,'enamel#b83a2c',8,smoothn=3); p.tube([(-.22-.17,-.05,1.36),(-.36,-.05,1.56),(-.22,-.05,1.63),(-.08,-.05,1.56),(-.05,-.05,1.36)],.018,'steel',6,smoothn=4); [p.lathe([(0,0),(.075,0),(.085,.13),(.075,.13),(.066,.015),(0,.015)],'enamel#d8d0c0',14,c=(x,y,1.05)) for x,y in((.36,-.26),(.20,-.32))]
L('hammock'); q=G('ROOTS'); [q.tube(BARK,path([(sx*4.6,0,-1),(sx*4.2,.3*sx,1.6),(sx*3.6,-.1,3.6),(sx*4.2,.2,5.4)],12),np.linspace(.42,.18,12),10,(0,1)) for sx in(-1,1)]; p=P('CLOTH')
hz=lambda x,y:1.0+.17*x*x*.78+.55*y*y; p.grid(lambda u,v:((u-.5)*4.6,(v-.5)*1.7*(1-.5*abs(u-.5)),hz((u-.5)*4.6,(v-.5)*1.7)),26,10,'plaid'); p.grid(lambda u,v:((u-.5)*4.6,(v-.5)*1.7*(1-.5*abs(u-.5)),hz((u-.5)*4.6,(v-.5)*1.7)-.02),26,10,'canvas#8a7a5a',flip=True)
for sx in(-1,1): [p.tube([(sx*2.3,y*.62,hz(2.3,y)),(sx*3.6,0,2.75)],.018,'hemp',5) for y in np.linspace(-.8,.8,7)]
p.grid(lambda u,v:(-1.75+(u-.5)*.8,(v-.5)*.7,hz(-1.75+(u-.5)*.8,0)+.05+.16*math.sin(u*pi)*math.sin(v*pi)),8,8,'ticking'); p.box((.9,.12,1.26),(.42,.30,.05),'leather#4a6a5a',.01,2,rot=(.1,-.2,.4))
L('recorder'); p=P('BOX'); p.box((0,0,.42),(1.1,.75,.84),'barnwood',.02,1); p.box((0,0,.98),(.92,.62,.26),'paint#4a5a4e',.03,2); p.box((0,-.02,1.12),(.86,.52,.03),'etch',.006)
for i,x in enumerate((-.22,.22)): p.torus((x,.05,1.16),.165,.012,'satin',24,6); p.cyl((x,.05,1.15),.15,.02,'PLAIN_3a2418_.4_0',24); p.cyl((x,.05,1.17),.045,.04,'satin',12); [p.box((x+.09*math.cos(a),.05+.09*math.sin(a),1.165),(.10,.022,.008),'satin',0,1,rot=(0,0,a)) for a in(0,2.09,4.19)]
[p.box((-.30+i*.12,-.22,1.15),(.09,.07,.04),'rubber#c8c0b0' if i else 'rubber#b83028',.008) for i in range(5)]; p.cyl((.33,-.22,1.15),.05,.05,'rubber',12); p.tube([(-.46,.2,.95),(-.7,.1,.6),(-.8,-.3,.1),(-.6,-.7,.02)],.015,'rubber',6,smoothn=4); p.lathe([(0,0),(.05,0),(.055,.10),(.07,.12),(.07,.20),(0,.23)],'darkmetal',12,c=(-.5,-.85,.02),rot=(1.3,0,.7))
L('lampstake'); p=P('POST'); [p.tube([(.42*math.cos(a),.42*math.sin(a),0),(.05*math.cos(a),.05*math.sin(a),1.9)],.030,'steel',7) for a in(.5,2.6,4.7)]; p.cyl((0,0,2.3),.035,.9,'steel',8); p.cyl((0,0,1.92),.09,.12,'paint#c86a34',12); p.lathe([(.05,2.72),(.09,2.74),(.24,2.80),(.24,2.84),(0,2.86)],'darkmetal',16); p.lathe([(.18,2.86),(.21,3.00),(.18,3.16)],'GLASS_clear',16,cap=False); p.lathe([(0,2.88),(.09,2.92),(.09,3.10),(0,3.14)],'EMIT_ffcf90_9',12); p.lathe([(.24,3.16),(.26,3.20),(.10,3.32),(0,3.34)],'darkmetal',16); p.tube([(-.12,0,3.3),(0,0,3.48),(.12,0,3.3)],.014,'steel',6,smoothn=4); p.box((.0,-.07,2.35),(.26,.012,.16),'paint#e8d060',.003); 
q=G('VINE'); q.tube(TEN,[((.40*(1-t*.8)+.05)*math.cos(t*13),(.40*(1-t*.8)+.05)*math.sin(t*13),t*2.0) for t in np.linspace(0,1,40)],.022,5,(0,1)); [q.leaf(TEN,((.42*(1-t*.8)+.05)*math.cos(t*13),(.42*(1-t*.8)+.05)*math.sin(t*13),t*2.0),(math.cos(t*13),math.sin(t*13),.6),Zu,.26,.08,.9,.2,(4,2)) for t in np.linspace(.1,.95,9)]
L('chair'); p=P('CHAIR') # hers
for s in(-1,1): p.tube([(s*.38,-.42,0),(s*.38,.42,.86)],.022,'satin',8); p.tube([(s*.38,.42,0),(s*.38,-.42,.86)],.022,'satin',8); p.tube([(s*.38,.30,.46),(s*.38,.56,1.35)],.022,'satin',8); p.box((s*.38,0,.88),(.07,.95,.03),'wood',.01)
p.grid(lambda u,v:((u-.5)*.76,-.42+v*.80,.48-.09*math.sin(v*pi)*math.sin(u*pi)),8,8,'canvas#a86a3a'); p.grid(lambda u,v:((u-.5)*.76,.34+.20*v-.05*math.sin(u*pi),.66+v*.66),8,8,'canvas#a86a3a'); p.box((.18,-.05,.45),(.28,.36,.02),'cloth#4a5a6a',.005)
L('chair2'); q=G('CHAIR') # the other one. It has five legs, and nobody has sat in it
W2='LIVE_wood_a88858_d8c088_604020_.02'
for x,y in((-.4,-.42),(.4,-.40),(-.42,.42),(.44,.44),(.10,.12)): q.tube(W2,path([(x*1.15,y*1.15,-.1),(x*.95+U(-.05,.05),y*.95,.24),(x,y,.50)],7),np.linspace(.055,.035,7),7,(0,1))
q.grid(W2,[[(x*.46,y*.48,.52-.07*math.cos(x*1.4)*math.cos(y*1.4)+.015*math.sin(x*14)) for x in np.linspace(-1,1,10)] for y in np.linspace(-1,1,10)],None,.6,0,out=(0,0,-5)); q.grid(W2,[[(x*.46,y*.48,.47-.07*math.cos(x*1.4)*math.cos(y*1.4)) for x in np.linspace(-1,1,10)] for y in np.linspace(-1,1,10)],None,.2,0,out=(0,0,5)); q.grid(W2,[[(x*(.46-.06*v),.46+.22*v-.05*math.cos(x*1.5),.72+.66*v+.05*math.cos(x*1.5)) for x in np.linspace(-1,1,10)] for v in np.linspace(0,1,8)],None,.7,0,out=(0,5,1)); [q.tube(W2,path([(s*.44,.44,.5),(s*.47,.52,.9),(s*.38,.68,1.42)],8),.04,7) for s in(-1,1)]; q.tube(W2,path([(-.44,-.4,.5),(-.62,-.1,.95),(-.5,.42,.98)],8),.035,7); q.tube(W2,path([(.44,-.4,.5),(.52,-.3,.95),(.55,.05,1.30)],8),np.linspace(.035,.01,8),7); [q.leaf(TEN,(x,y,z),(x,y,.8),Zu,.22,.07,.8,.2,(4,2)) for x,y,z in((.4,.68,1.42),(-.38,.68,1.40),(.55,.05,1.3))]
L('board'); p=P('SIGN'); p.cyl((0,0,1.5),.09,3.0,'barnwood',8)
for i,(t,a,s) in enumerate((('ORCHARD',.15,1),('WATER',-.25,-1),('NOT YET',.05,1))):
    with p.at(0,-.10,2.65-i*.52,ry=a*.3): p.poly([(-.95*s,-.19),(.75*s,-.19),(1.05*s,0),(.75*s,.19),(-.95*s,.19)],'barnwood',.05,'y',.01); p.grid(lambda u,v:((u-.5)*1.45-.08*s,-.012,(v-.5)*.34),1,1,f'DECAL_{t}~')
L('crates'); rg=np.random.default_rng(2); p=P('BOX')
for x,y,z,s,r in((0,0,.55,1.1,.1),(1.35,.2,.45,.9,-.3),(.1,.1,1.45,.7,.5)):
    with p.at(x,y,z,rz=r): p.box((0,0,0),(s*.96,s*.96,s*.96),'planks',.01); [p.box((sx*s*.47,sy*s*.47,0),(.09,.09,s),'barnwood',.01) for sx in(-1,1) for sy in(-1,1)]; [p.box((0,sy*s*.485,sz*s*.44),(s,.04,.10),'barnwood',.008) for sy in(-1,1) for sz in(-1,1)]; p.grid(lambda u,v:((u-.5)*s*.7,-s*.485,(v-.5)*s*.22),1,1,'DECAL_JUNIPER~')
q=G('MOSS'); q.clay(MOSS,lambda x,y,z:np.minimum(rbox(x,y,z,(.1,.1,1.80),(.42,.42,.03),.06),rbox(x,y,z,(1.5,.5,.92),(.35,.25,.04),.07))-.03*sn(x,y,z,5,2),(-.8,-.8,.7),(2.3,1.2,2.1),.05,500,None,0,2)
L('blanket'); q=G('MOSS') # what she put over the car: six by nine metres of moss, with one corner turned back
def bl(x,y): 
    b=1.75*np.exp(-((x/2.1)**6))*np.exp(-((y/3.4)**6)); return .10+b*(1-.10*np.cos(y*1.1))+.10*np.sin(x*2.1)*np.sin(y*1.7)*(1-b/2)
X,Y=np.meshgrid(np.linspace(-3.4,3.4,34),np.linspace(-4.9,4.9,46)); q.grid(MOSS,np.stack([X,Y,bl(X,Y)],-1),None,np.clip(.4+.4*np.sin(X*3)*np.sin(Y*2.2),0,1),0,out=(0,0,-9)); [q.tube('LIVE_moss_7ac060_c0e080_508020_.1',path([(x,y,bl(x,y)-.02),(x+.03,y,bl(x,y)+.16),(x+.08,y+.03,bl(x,y)+.24)],5),.012,4) for x,y in[(U(-3,3),U(-4.5,4.5)) for _ in range(60)]]
finish('under1',8,16,2.6)
