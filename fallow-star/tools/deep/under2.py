"""The Understorey, the strange rooms: the Gills, the Choir, the Herbarium, the Vein, the Seed Vault, the Blind Meadow. under2.py [look [names]]. z up; a thing stands on z=0; its front looks along -y"""
from grow import *
from roomkit import word
from sculpt import noise
sm=lambda P,n:[(p[0],p[2]) for p in path([(a,0,b) for a,b in P],n)]
rg=np.random.default_rng(22); U=lambda a,b:rg.uniform(a,b); SP[0]=170
BARK='LIVE_bark_6a5248_4a6a4a_304020_0'; TWIG='LIVE_bark_5a4a44_8a6a78_402030_0_s.5'; WD='LIVE_wood_8a6a4a_b08a5a_402010_0'; TEN='LIVE_leaf_5a8a50_a8c860_507020_.04'
# ================================================================ the Gills
def candle(nm,sd,n,H): # a family of small ones that are always lit; what drips off them has made the ground they stand on
    rg=np.random.default_rng(sd); L(nm); q=G('CANDLE')
    for i in range(n):
        a=i*2.4+rg.uniform(-.3,.3); r=.95*math.sqrt(i/n)*H*.30+.1; h=H*(1-.55*(i/n))*rg.uniform(.8,1.1); b=A2(a)*r; e=b+A2(a)*rg.uniform(.1,.5)+Zu*h; k=h/H; R0=H*.085*(.7+.5*k)
        q.tube('LIVE_tallow_f0e4d0_d8a8c0_ffb080_.05_b1',path([b-Zu*.3,b+A2(a+1)*.08*H+Zu*h*.35,b+A2(a)*.05*H+Zu*h*.7,e],14),lambda t,th,R0=R0:R0*(1.25-.75*t+.5*max(0,.12-t)/.12)*(1+.06*np.cos(th*5+t*5)),12,(0,.6))
        q.spin('LIVE_tallow_fff0e0_e0a0c8_ffa070_.22_b1',[(.001,.50),(.50,.42),(.86,.18),(1.0,-.08),(.93,-.20),(.80,-.16)],26,np.array([1,.9,.7,.3,.1,0]),0,lambda th,t,R0=R0:((1+.05*np.cos(th*7+i))*R0*2.6,0),e+Zu*.0) if False else q.spin('LIVE_tallow_fff0e0_e0a0c8_ffa070_.22_b1',[(x*R0*2.6,z*R0*2.6) for x,z in[(.001,.50),(.50,.42),(.86,.18),(1.0,-.08),(.93,-.20),(.80,-.16)]],26,np.array([1,.9,.7,.3,.1,0]),0,lambda th,t,i=i:(1+.05*np.cos(th*7+i),-.10*R0*np.maximum(0,np.cos(th*9+i*2))**4*(t>.5)),e)
        q.spin('LIVE_gill_ffd8b0_ffb080_ff9040_1.1_b1',[(R0*2.1,-R0*.42),(R0*1.3,-R0*.20),(R0*.5,-R0*.25)],24,None,1,lambda th,t,R0=R0:(1,.10*R0*np.cos(th*18)*math.sin(t*pi)),e)
        q.ball('EMIT_ffd090_7',e+Zu*R0*1.62,R0*.30,8,8,sq=(1,1,2.3)); [q.tube('LIVE_tallow_fff4e8_e8c0d0_ffb080_.1',[e+A2(b2)*R0*2.5-Zu*R0*.2,e+A2(b2)*R0*2.5-Zu*(R0*.2+l*.5),e+A2(b2)*R0*2.48-Zu*(R0*.2+l)],[R0*.10,R0*.07,R0*.13],5,(0,.5)) for b2,l in[(rg.uniform(0,6.28),rg.uniform(.3,1.1)*R0*2) for _ in range(5)]]
    q.spin('LIVE_tallow_f0e4d0_d8a8c0_ffb080_.05',[(.01,H*.10),(H*.20,H*.085),(H*.36,H*.03),(H*.48,-.25)],30,None,0,lambda th,t:1+.10*np.sin(th*5+sd)+.05*np.sin(th*11))
candle('candle_a',3,9,3.4); candle('candle_b',7,6,6.2)
L('shelf'); q=G('BRACKET') # a bracket as big as a balcony. One can drive on it
for i,(z,R0,w) in enumerate([(0,8.5,1.),(-2.3,6.0,.9),(-4.2,3.8,.8)]):
    th=np.linspace(0,pi,41); up=[];un=[]
    for t in np.linspace(0,1,12): r=R0*t; rr=r*(1+.05*np.sin(th*5+i)*t+.02*np.sin(th*13)); up.append(np.stack([rr*np.cos(th),-rr*np.sin(th)*w,z+.25*math.cos(t*2.6)-.55*t**5+.10*np.sin(t*22)+.08*np.sin(th*6)*t],-1)); un.append(np.stack([rr*np.cos(th)*.99,-rr*np.sin(th)*w*.99,z-1.25*(1-t)**.7-.45-.02*np.sin(t*60)+0*th],-1))
    q.grid('LIVE_ly_c87848_f0d8b0_c06030_.03',np.array(up),None,(np.linspace(0,1,12)**2)[:,None],0,out=(0,0,z-60)); q.grid('LIVE_gill_f8ecd8_e0b8a8_ffb080_.10_b1',np.array(un),None,.3,0,out=(0,0,z+60)); q.grid('LIVE_tallow_fff4e0_ffffff_ffc090_.10',np.stack([up[-1],un[-1]]),None,1,0,out=(0,3,z))
# ================================================================ the Choir
def pipe(nm,sd,H,R0,mouth): # a hollow stem with a mouth. The leaf over the top is the stop
    rg=np.random.default_rng(sd); L(nm); q=G('PIPE'); n=int(H/7); zs=sorted([-2,0,mouth-3.2,mouth-1.6,mouth,mouth+1.5,mouth+3.4,mouth+6]+list(np.linspace(mouth+9,H,n))); K=48; th=np.linspace(0,2*pi,K+1); wd=.62 # half of the mouth, in radians
    nodes=[H*k for k in(.30,.52,.71,.87)]
    def Rad(z): t=max(0,z)/H; return R0*(1.18-.36*t+.55*max(0,1-z/6)**2)*(1+.07*sum(math.exp(-((z-n_)/.8)**2) for n_ in nodes))
    P=[]
    for z in zs:
        r=Rad(z)*(1+.018*np.cos(th*16+z*.05)); m=math.exp(-((z-mouth)/2.0)**4); d=np.abs(((th+pi/2+pi)%(2*pi))-pi); inn=np.clip((wd-d)/.16,0,1)*m; r=r*(1-.34*inn); P.append(np.stack([r*np.cos(th)+.5*math.sin(z*.05+sd),r*np.sin(th)+.5*math.cos(z*.043+sd),np.full(K+1,z)],-1))
    Q_=np.array(P); w=np.array(zs)[:,None]; uv=np.stack([np.broadcast_to(th/2/pi*round(2*pi*R0/9)*9,(len(zs),K+1)),np.broadcast_to(w,(len(zs),K+1))],-1); q.grid('LIVE_leaf_1c5a48_7ab888_40c0a0_.03_b1',Q_,uv,np.clip((w-0)/H,0,1)**.8,0,wrap=True,out=None)
    n_=q.P[-1]; # the inside of the top, seen from below through the slit: dark
    # lips: a fold above and one below the slit
    r=Rad(mouth); sx=.5*math.sin(mouth*.05+sd); sy=.5*math.cos(mouth*.043+sd)
    for s,z,c in((1,mouth+2.1,'LIVE_petal_c8d8a0_f0f0c0_80e0a0_.14_b1'),(-1,mouth-2.1,'LIVE_petal_a8c890_e0e8b0_80e0a0_.10_b1')): q.tube(c,path([(sx+r*1.02*math.cos(a),sy+r*1.02*math.sin(a),z+s*.7*math.cos((a+pi/2)*2.3)) for a in np.linspace(-pi/2-.72,-pi/2+.72,9)],22),lambda t,th_:R0*.13*math.sin(t*pi)**.5+.03,10,(0,1))
    a=np.linspace(-pi/2-.6,-pi/2+.6,9); q.grid('PLAIN_050806_.95_0',[[(sx+r*.70*math.cos(b),sy+r*.70*math.sin(b),z) for b in a] for z in(mouth-1.9,mouth,mouth+1.9)],None,0,0,out=(sx,sy,mouth))
    for z in nodes: q.tube('LIVE_bark_c8b888_8a9a68_608040_.02',[(Rad(z)*1.03*math.cos(t)+.5*math.sin(z*.05+sd),Rad(z)*1.03*math.sin(t)+.5*math.cos(z*.043+sd),z+.12*math.sin(t*9)) for t in np.linspace(0,2*pi,37)],R0*.05,6)
    # roots, and small shoots at the nodes
    for i in range(9): b=i*.698+rg.uniform(-.2,.2); l=rg.uniform(1.6,3.2)*R0; q.tube(BARK,path([A2(b)*R0*1.1+Zu*3.4,A2(b+.1)*R0*1.55+Zu*1.0,A2(b+rg.uniform(-.3,.3))*l-Zu*.9],9),np.linspace(.26,.08,9)*R0,8,(.6,0))
    for z in nodes[:3]:
        b=rg.uniform(0,6.28)
        for j in range(5): q.leaf('LIVE_leaf_3a7a50_a8d870_70c060_.08_s1.5',A2(b)*Rad(z)+Zu*(z+j*.2),A2(b+(j-2)*.32)+Zu*(.5+.1*j),Zu,rg.uniform(5,8.5),.55,1.4,.25,(9,2),f=(0,1))
    r=Rad(H); o=(.5*math.sin(H*.05+sd),.5*math.cos(H*.043+sd),H); q.spin('LIVE_petal_c0d8a0_f8f8d0_80e0a0_.12_b1',[(r*.98,0),(r*1.12,.5),(r*1.05,.9),(r*.90,.5)],K,None,0,None,o)
    e=G('A_lid',(o[0],o[1]+r*1.05,H+.4)); e.leaf('LIVE_leaf_4a8a50_c8e080_90e060_.10_b1',(0,.2,0),(0,-1,.25),(0,0,1),r*2.7,r*1.25,-.55,.28,(12,8),f=(0,.2)); e.tube('LIVE_leaf_4a8a50_8a9a58_90e060_.04',path([(0,1.2,-2.6),(0,.9,-1),(0,0,.1)],7),r*.16,8)
pipe('pipe_a',1,74,4.6,7.5); pipe('pipe_b',2,96,5.8,9.); pipe('pipe_c',3,118,7.2,10.5)
L('tuner'); p=P('FORK') # hers: a tuning fork as long as a man, on a box
p.box((0,0,.45),(1.5,.9,.9),'barnwood',.03,2); p.box((0,-.46,.45),(.7,.03,.4),'PLAIN_0a0806_.9_0',.01); p.cyl((0,0,1.15),.05,.6,'steel',12); p.tube([(-.24,0,3.2),(-.24,0,1.75),(-.17,0,1.52),(0,0,1.43),(.17,0,1.52),(.24,0,1.75),(.24,0,3.2)],.055,'steel#c8ccd0',10); p.grid(lambda u,v:((u-.5)*.9,-.482,.79+(v-.5)*.10),1,1,'DECAL_41 SECONDS~')
# ================================================================ the Herbarium
def drawer(p,x,z,w,h,o=0.,seed=0,lb=None): # one front, with a frame round it, a cup to pull and a label
    m='LIVE' and 'wood#7a5a3c'; y=-o; p.box((x,y-.05,z),(w-.10,.14,h-.10),m,.03,2); p.box((x,y-.135,z),(w-.34,.05,h-.34),'wood#8a6a48',.02,1); p.lathe([(.001,.16),(.07,.15),(.10,.09),(.08,.02),(.11,0)],'brass',10,c=(x,y-.15,z-.12*h),axis='-y') if False else p.torus((x,y-.19,z-.16*h),.13,.028,'brass',12,6,'y'); p.box((x,y-.17,z+.16*h),(w*.46,.02,h*.20),'brass',.004); p.grid(lambda u,v:(x+(u-.5)*w*.40,y-.184,z+.16*h+(v-.5)*h*.15),1,1,'DECAL_'+(lb or f'No {seed}')+'~')
L('cabinet'); p=P('CAB'); W_=11.4; H_=19.0 # nine across and eleven up, and a cornice that something has grown over
p.box((0,.95,H_/2),(W_,1.7,H_),'wood#5a4028',.03,2); [p.box((sx*(W_/2-.22),-.02,H_/2),(.46,.3,H_),'wood#6a4c30',.05,2) for sx in(-1,1)]; p.box((0,.0,.32),(W_+.3,.5,.64),'wood#6a4c30',.06,2); p.box((0,.55,H_+.18),(W_+.9,2.3,.36),'wood#6a4c30',.10,3); p.box((0,.6,H_+.52),(W_+.5,2.0,.34),'wood#5a4028',.06,2)
k=0
for j in range(11):
    for i in range(9):
        x=-W_/2+.55+(i+.5)*(W_-1.1)/9; z=.85+(j+.5)*(H_-1.2)/11; k+=1
        if (i,j) in((4,2),(6,5)): continue
        drawer(p,x,z,(W_-1.1)/9,(H_-1.2)/11,.34 if(i*7+j*5)%23==0 else 0,k)
for(i,j) in((4,2),(6,5)):
    x=-W_/2+.55+(i+.5)*(W_-1.1)/9; z=.85+(j+.5)*(H_-1.2)/11; p.box((x,.05,z),((W_-1.1)/9-.08,.05,(H_-1.2)/11-.08),'PLAIN_080604_.9_0',.01)
    d=P('A_drawer'+('' if j==2 else '2'),(x,0,z)); w=(W_-1.1)/9; h=(H_-1.2)/11; drawer(d,0,0,w,h,0,'ONE OF THESE' and 7); d.box((0,.75,-h*.42),(w-.2,1.5,.05),'wood#9a7a52',.01); [d.box((s*(w/2-.10),.75,-.05),(.05,1.5,h*.72),'wood#9a7a52',.01) for s in(-1,1)]; d.box((0,1.48,-.05),(w-.2,.05,h*.72),'wood#9a7a52',.01)
q=G('GROWN')
for i in range(22): x=U(-W_/2,W_/2); l=U(1.5,7); q.tube(TEN,path([(x,-.55,H_+.75),(x+U(-.3,.3),-.85,H_+.2),(x+U(-.6,.6),-.45,H_-l*.6),(x+U(-1,1),-.38,H_-l)],10),np.linspace(.05,.02,10),5,(0,1),(0,.3)); [q.leaf(TEN,(x+U(-.5,.5)*t,-.5,H_+.3-l*t),(U(-1,1),-.6,-.4),(0,-1,0),U(.4,.8),U(.12,.22),.6,.2,(4,2),f=(.1,.5)) for t in np.linspace(.1,1,int(l*2.2))]
q.clay('LIVE_moss_4a7a48_8ab060_305020_.02',lambda x,y,z:np.abs(z-H_-.72-.18*np.sin(x*1.7)*np.cos(y*2+x))-.20+np.maximum(0,np.hypot(np.maximum(np.abs(x)-5.4,0)*1.4,np.maximum(np.abs(y-.6)-.7,0)*2)-.1),(-6.6,-1.2,H_+.2),(6.6,2.4,H_+1.6),.16,1400)
def pressed(nm,sd,W0,H0,cap,draw): # a sheet behind glass: what was laid on it is flat now
    rg=np.random.default_rng(sd); L(nm); p=P('FRAME'); [p.box((sx*(W0/2+.14),0,H0/2+.2),(.30,.24,H0+.56),'wood#4a3420',.05,2) for sx in(-1,1)]; [p.box((0,0,z),(W0+.02,.24,.30),'wood#4a3420',.05,2) for z in(.06,H0+.34)]; p.box((0,.06,H0/2+.2),(W0,.06,H0),'paint#d8caa4',.01); p.box((0,-.02,.52),(W0*.34,.03,.30),'brass',.004); p.grid(lambda u,v:((u-.5)*W0*.31,-.038,.52+(v-.5)*.22),1,1,'DECAL_'+cap+'~'); q=G('FLAT',(0,.025,.2)); draw(q,rg,W0,H0); g=P('PANE'); g.grid(lambda u,v:((u-.5)*W0,-.06,.2+v*H0),1,1,'GLASS_e8f0e8_.08')
flat=lambda q,m,p,d,l,w,c=0,g=(0,1):q.leaf(m,(p[0],0,p[1]),(d[0],0,d[1]),(d[1],0,-d[0]) if c else (0,-1,0),l,w,c if c else .02,.03,(10,4),g=g,f=0)
FL='LIVE_petal_a8804a_c8a870_806030_.02'; FG='LIVE_leaf_6a6a3a_9a8a50_605020_.02'
def d1(q,rg,W0,H0): # an orchid, all its parts laid out
    q.tube(FG,[(0,0,.9),(.2,0,2.4),(-.1,0,4.2),(.1,0,5.2)],[.07,.06,.05,.03],6); [flat(q,FG,(.05,1.4+i*.5),((-1)**i,.5),1.9-.2*i,.26) for i in range(5)]; [flat(q,FL,(.1,5.3),(math.cos(a),math.sin(a)),1.25,.36) for a in np.linspace(0,2*pi,7)[:-1]]; q.ball(FL,(.1,-.02,5.3),.22,10,6,sq=(1,1,1))
def d2(q,rg,W0,H0): # a moth
    [flat(q,FL,(s*.12,3.6),(s*.92,dz),l,w) for s in(-1,1) for dz,l,w in((.55,2.3,.75),(-.35,1.8,.7),(-1.1,1.4,.35))]; [q.ball('LIVE_felt_6a5030_a08050_402010_0',(0,-.03,2.9+i*.22),.16-.012*abs(i-3),8,5) for i in range(8)]; [q.tube('LIVE_felt_6a5030_a08050_402010_0',[(0,0,4.6),(s*.4,0,5.3),(s*1.0,0,5.6)],.02,4) for s in(-1,1)]
def d3(q,rg,W0,H0): # a chair. It has been pressed with great care
    X='LIVE_wood_7a5a3a_a88a5a_402010_0'; B=lambda a,b,r=.09:q.tube(X,[(a[0],0,a[1]),((a[0]+b[0])/2,0,(a[1]+b[1])/2),(b[0],0,b[1])],r,6); [B(*s) for s in(((-1.1,.8),(-1.2,2.6)),((1.0,.8),(1.1,2.6)),((-.5,1.1),(-.45,2.6)),((1.7,1.2),(1.6,2.9)),((-1.3,2.6),(1.2,2.6)),((1.2,2.6),(1.7,3.0)),((-1.3,2.6),(-.6,3.0)),((1.2,2.6),(1.35,5.6)),((-1.2,2.6),(-1.1,5.6)),((-1.15,5.5),(1.35,5.5)),((-1.12,4.6),(1.3,4.6)))]; [B((x,2.7),(x+.05,5.4),.05) for x in(-.7,-.2,.3,.8)]
def d4(q,rg,W0,H0): # a glove, of the kind that is worn outside
    q.leaf('LIVE_fluff_d8d0c0_f0ece0_a09070_.02',(0,0,1.0),(0,0,1),(0,-1,0),2.3,.95,.02,.03,(8,4),shape=lambda v:.8+.2*v,f=0); [q.leaf('LIVE_fluff_d8d0c0_f0ece0_a09070_.02',(x,0,3.1+z),(x*.35,0,1),(0,-1,0),l,.24,.02,.04,(8,4),shape=lambda v:max(.02,1-(max(0,v-.8)/.2)**2)**.5,f=0) for x,z,l in((-.68,0,1.5),(-.22,.1,1.9),(.24,.1,1.85),(.68,0,1.4))]; q.leaf('LIVE_fluff_d8d0c0_f0ece0_a09070_.02',(.60,-.01,1.45),(.8,0,.75),(0,-1,0),1.4,.27,.02,.04,(8,4),f=0); q.tube('paint#b04a28',[(-.8,-.04,1.15),(0,-.04,1.1),(.8,-.04,1.15)],.05,6)
for nm,sd,cap,dr in(('frame_a',1,'7',d1),('frame_b',2,'7 b',d2),('frame_c',3,'NOT FROM HERE',d3),('frame_d',4,'HERS',d4)): pressed(nm,sd,4.6,6.6,cap,dr)
L('press'); p=P('PRESS'); [p.box((0,0,z),(6.4,4.6,.5),'wood#6a4c30',.06,2) for z in(.55,)]; [p.box((sx*2.6,sy*1.8,.15),(.6,.6,.3),'wood#4a3420',.04) for sx in(-1,1) for sy in(-1,1)]; [p.cyl((sx*2.9,0,3.0),.22,5.0,'castiron',14) for sx in(-1,1)]; p.box((0,0,5.6),(6.8,.8,.8),'castiron',.12,2); p.cyl((0,0,4.6),.28,3.8,'steel',18); [p.torus((0,0,3.0+i*.16),.29,.035,'steel#8a8c90',18,5,'z') for i in range(16)]; p.torus((0,0,6.9),1.5,.10,'castiron',30,8,'z'); [p.tube([(0,0,6.6),(1.45*math.cos(a),1.45*math.sin(a),6.9)],.07,'castiron',7) for a in np.linspace(0,2*pi,6)[:-1]]
for i in range(7): p.box((0,0,.98+i*.22),(5.7-.05*(i%2),4.0,.09),'paint#c8b890',.01); p.box((.05*(-1)**i,0,1.09+i*.22),(5.5,3.9,.11),'paint#8a7048',.02)
p.box((0,0,2.72),(5.9,4.2,.30),'wood#7a5a3c',.05,2); q=G('CAUGHT'); [q.leaf(FG,(-2.8+U(0,5.6),-1.95,1.1+.22*int(U(0,7))),(U(-.6,.6),-1,-.25),Zu,U(.4,1.0),U(.10,.2),-.5,.1,(4,2)) for _ in range(20)]
L('desk'); p=P('DESK'); p.box((0,0,2.3),(5.0,2.2,.16),'wood#6a4c30',.04,2); [p.lathe([(.16,0),(.20,.1),(.10,.4),(.14,1.0),(.18,1.8),(.24,2.2)],'wood#5a4028',12,c=(sx*2.2,sy*.85,0)) for sx in(-1,1) for sy in(-1,1)]; p.box((-.3,-.1,2.40),(2.2,1.5,.03),'paint#d8caa4',.004); p.lathe([(.30,0),(.32,.05),(.06,.10),(.05,.9),(.14,1.0)],'brass',18,c=(1.8,.4,2.38)); p.lathe([(.62,.95),(.40,1.30),(.16,1.42),(.10,1.42)],'GLASS_60a870_.5',26,c=(1.8,.4,2.38)); p.lathe([(.001,1.0),(.10,1.05),(.12,1.16),(.001,1.28)],'EMIT_ffd8a0_9',12,c=(1.8,.4,2.38)); p.torus((-1.7,-.3,2.9),.34,.04,'brass',22,7,'x'); p.tube([(-1.7,-.3,2.55),(-1.7,.1,2.4)],.04,'brass',7); q=G('ON',(-.3,-.1,2.43),(-pi/2,0,0)); d1(q,rg,1,1) if False else [q.leaf(FL,(0,0,0),(math.cos(a),0,math.sin(a)),(0,-1,0),.62,.17,.1,.05,(6,3)) for a in np.linspace(0,2*pi,7)[:-1]]
# ================================================================ the Vein
L('wheel'); p=P('FRAME') # it was hers, or it was going to be a tree: a wheel in the sap that lifts a cup of it at a time
q=G('LEGS'); [q.tube(BARK,path([(sx*2.2,sy*5.2,-3.5),(sx*2.0,sy*3.2,3.2),(sx*1.7,sy*.6,8.2),(sx*1.7,0,9.2)],14),np.linspace(.62,.30,14),12,(0,1)) for sx in(-1,1) for sy in(-1,1)]; [q.tube(BARK,path([(sx*2.05,-3.4,3.0),(sx*2.2,0,3.5),(sx*2.05,3.4,3.0)],8),.22,8) for sx in(-1,1)]; p.cyl((0,0,8.8),.30,4.6,'steel',18,'x')
w=G('A_wheel',(0,0,8.8)); WX='LIVE_wood_8a5a30_d09a50_c06010_.03'
for sx in(-1,1): w.tube(WX,[(sx*.95,7.6*math.cos(a),7.6*math.sin(a)) for a in np.linspace(0,2*pi,61)],.17,8); w.tube(WX,[(sx*.95,4.6*math.cos(a),4.6*math.sin(a)) for a in np.linspace(0,2*pi,49)],.11,7)
for i in range(12):
    a=i*pi/6
    for sx in(-1,1): w.tube(WX,[(sx*.55,.6*math.cos(a),.6*math.sin(a)),(sx*.8,4*math.cos(a+.05),4*math.sin(a+.05)),(sx*.95,7.6*math.cos(a),7.6*math.sin(a))],[.16,.12,.12],7)
    c=np.array([0,7.9*math.cos(a),7.9*math.sin(a)]); w.spin('LIVE_wood_a87a40_e8b868_c06010_.05',[(.001,-.55),(.42,-.50),(.62,-.10),(.72,.45),(.66,.47),(.52,-.05),(.001,-.40)],18,None,0,None,c,0,2*pi,(0,-math.sin(a)*1.,math.cos(a))); w.ball('LIVE_resin_f09818_ffd060_ff9010_.7_b1',c+np.array([0,-math.sin(a),math.cos(a)])*.12,.55,12,6,sq=(1,1,.35),d=(0,-math.sin(a),math.cos(a)))
w.tube(WX,[(-1.0,0,0),(0,0,0),(1.0,0,0)],.62,14,cap=2)
L('amber'); q=G('DROP') # it takes a hundred years to fall, and somebody was standing under it
q.clay('LIVE_resin_f0a020_ffe080_ff8a10_.34_b1',lambda x,y,z:smin(ell(x,y,z,(0,0,2.9),(2.7,2.5,3.2)),smin(ell(x,y,z,(.9,-.4,1.2),(2.2,2.0,1.6)),ell(x,y,z,(-1.3,.5,.9),(1.7,1.6,1.3)),.8),1.1)+.10*np.sin(x*2.1+z)*np.sin(y*1.7-z*.8),(-3.6,-3.2,-.4),(3.6,3.2,6.6),.17,2600,lambda c:np.clip(c[:,2]/6,0,1))
p=P('IN',(0,0,.4)); [p.torus((.2*i-.4,-1.9-.12*math.sin(i),2.2+.55*i),.26-.02*i,.05,'steel',14,6,'y') for i in range(3)]; p.box((-.5,-2.0,1.5),(.5,.2,.32),'paint#c86a34',.04,2)
L('tap'); p=P('TAP'); p.cyl((0,.35,2.2),.09,.9,'steel',12,'y'); p.tube([(0,-.1,2.2),(0,-.35,2.2),(0,-.45,2.05),(0,-.45,1.9)],.06,'steel',9); p.lathe([(.001,0),(.36,.0),(.40,.05),(.46,.75),(.50,.78),(.44,.80),(.34,.06),(.001,.05)],'steel#a8b0b4',22,c=(0,-.45,.05)); p.tube([(-.47,-.45,.72),(-.3,-.45,1.25),(0,-.45,1.38),(.3,-.45,1.25),(.47,-.45,.72)],.018,'steel',6); q=G('SAP'); q.ball('LIVE_resin_f09818_ffd060_ff9010_.8_b1',(0,-.45,.55),.40,14,6,sq=(1,1,.3)); q.tube('LIVE_resin_f09818_ffd060_ff9010_.8_b1',[(0,-.45,1.9),(0,-.45,1.4),(0,-.45,.6)],[.035,.016,.02],6)
# ================================================================ the Seed Vault
L('seed_a'); q=G('SEED'); NUT='LIVE_wood_7a5a3e_b0885a_602810_0' # a walnut; six people could live in it
q.clay(NUT,lambda x,y,z:ell(x,y,z,(0,0,6.4),(5.6,5.0,6.6))+.24*noise(x,y,z,.55,3)+.42*np.exp(-(x/.32)**2)*-1+.16*np.sin(np.arctan2(y,x)*9+2.2*noise(x,y,z*.4,.30,5))*np.clip(1-np.abs(z-6.4)/6.8,0,1)-.55*np.exp(-((x*x+y*y)/1.1+(z-13)**2/1.6)),(-6.4,-6.0,-.6),(6.4,6.0,14.2),.27,5200,lambda c:np.clip(c[:,2]/13,0,1))
L('seed_b'); q=G('SEED') # a poppy's box: a lid with windows under the rim
q.spin('LIVE_wood_8a8a5a_c8b878_706020_.02',sm([(1.0,0),(2.4,1.0),(4.6,3.4),(5.4,6.6),(4.9,9.4),(3.6,11.2),(3.2,11.9)],22),66,None,0,lambda th,t:1+.045*np.abs(np.cos(th*6))**.5*math.sin(min(1,t*1.1)*pi)-.02)
q.spin('LIVE_wood_a08a58_d8c890_706020_.03',[(3.4,12.9),(4.9,12.7),(5.3,13.0),(5.0,13.5),(2.8,13.9),(.5,14.3),(.01,14.3)],72,None,0,lambda th,t:(1+.05*np.cos(th*12),.16*np.cos(th*12)*(1-t))); [q.tube('LIVE_wood_8a8a5a_c8b878_706020_.02',[A2(a)*3.25+Zu*11.8,A2(a)*3.5+Zu*12.4,A2(a)*3.9+Zu*13.0],.18,6) for a in np.linspace(0,2*pi,13)[:-1]]; q.spin('PLAIN_0a0804_.9_0',[(3.0,11.9),(3.2,12.9)],24)
q.tube('LIVE_bark_8a8a5a_a89a60_403010_0',path([(0,0,.3),(.3,0,-.7),(1.6,.2,-.9)],7),.42,9)
L('seed_c'); q=G('SEED') # a maple's: a nut, and a wing eighteen metres long, folded up against the shelf
q.clay('LIVE_wood_8a6a3e_c09a58_603010_0',lambda x,y,z:ell(x,y,z,(0,0,2.6),(3.4,1.9,2.6))+.10*np.sin(x*3+z)*np.cos(z*2.2),(-3.8,-2.4,-.3),(3.8,2.4,5.6),.20,1600,lambda c:np.clip(c[:,2]/5,0,1)); q.leaf('LIVE_petal_c8a868_f0e0b0_d09040_.05_b1',(-.6,0,4.2),(.32,0,1),(-1,0,.3),17.5,4.4,-.35,.10,(26,12),shape=lambda v:(.28+.72*math.sin(min(1,v*1.05)*pi*.56))*(1-max(0,v-.86)/.14*.55),wav=.05,wn=2,f=(0,.12)); q.tube('LIVE_wood_a07a48_d8b878_603010_.02',path([(-2.4,0,3.6),(-1.2,0,9),(2.0,0,15),(6.4,0,20.4)],14),np.linspace(.42,.10,14),8)
L('seed_d'); q=G('SEED') # a burr
q.ball('LIVE_felt_6a5a3a_a08a50_403010_0',(0,0,5.6),3.7,34,20)
for i in range(120): z=1-2*(i+.5)/120; a=i*2.39996; r=math.sqrt(1-z*z); d=np.array([r*math.cos(a),r*math.sin(a),z]); c=np.array([0,0,5.6]); q.tube('LIVE_wood_8a6a3a_d8c080_704010_.02',path([c+d*3.6,c+d*5.0,c+d*5.7+unit(np.cross(d,Zu)+1e-6)*.35,c+d*5.55+unit(np.cross(d,Zu)+1e-6)*.75],7),[.16,.12,.09,.07,.05,.04,.03],5,(0,1))
L('seed_e'); q=G('SEED') # a bean, with an eye
q.clay('LIVE_tallow_8a2a38_d86a60_a02020_.02',lambda x,y,z:smax(ell(x,y,z,(0,0,3.6),(6.4,3.1,3.6)),-ell(x,y,z,(0,0,8.9),(3.2,4.2,3.0)),1.8)+.03*noise(x,y,z,1.2,2),(-6.8,-3.6,-.3),(6.8,3.6,7.6),.24,2600,lambda c:np.clip(.5+.5*np.sin(c[:,0]*1.9+2*np.sin(c[:,2]*1.3)),0,1)); q.ball('LIVE_tallow_fff0d8_ffffff_a08060_.05',(0,-2.75,4.3),.95,18,8,sq=(1.0,1,.55),d=(0,-1,.35)); q.ball('LIVE_tallow_2a1210_5a2a20_200808_0',(0,-3.05,4.38),.42,14,8,sq=(1,1,.5),d=(0,-1,.35))
L('seed_f'); q=G('SEED') # a clock that nobody has blown at
q.ball('LIVE_felt_a89a78_d8d0b0_807040_.02',(0,0,9.0),1.5,20,12); q.tube('LIVE_leaf_8a9a60_c8c890_607030_.02',path([(0,0,0),(.6,.2,3),(-.2,0,6),(0,0,7.8)],12),np.linspace(.34,.22,12),9)
for i in range(110):
    z=1-2*(i+.5)/110; a=i*2.39996; r=math.sqrt(1-z*z); d=np.array([r*math.cos(a),r*math.sin(a),z]); c=np.array([0,0,9.0]); e=c+d*6.0; q.tube('LIVE_felt_d8d0b0_ffffff_b0a880_.06_s.4',[c+d*1.4,c+d*3.5,e],[.05,.03,.03],4,(0,1),(0,.5)); u=unit(np.cross(d,Zu)+1e-6); v=np.cross(d,u)
    for j in range(7): b=j*.8976; q.leaf('LIVE_fluff_f0ecdc_ffffff_d0d8ff_.14_s.5',e,d*.55+u*math.cos(b)+v*math.sin(b),d,1.35,.06,.7,0,(3,2),shape=lambda v_:1.4-v_,f=(.5,1))
L('nest'); q=G('NEST') # straw, wound round and round by somebody who takes trouble
rg=np.random.default_rng(5)
for i in range(64): a0=U(0,6.28); r=U(5.2,7.2); z=U(.1,1.8); q.tube('LIVE_wood_b8945a_e0c888_705020_0',[(r*(1+.04*math.sin(t*5+i))*math.cos(a0+t),r*(1+.04*math.sin(t*5+i))*math.sin(a0+t),z*(.55+.45*math.sin(t*1.7+i))+.1) for t in np.linspace(0,U(1.2,2.6),11)],U(.05,.13),4,(U(0,.4),1))
q.spin('LIVE_fluff_f0e8d8_ffffff_b0a890_.02',[(.01,.35),(3,.45),(5,.8),(6.2,1.2)],36,None,0,lambda th,t:1+.05*np.sin(th*9))
L('tag'); p=P('TAG'); p.tube([(0,0,3.6),(.05,-.05,2.8),(0,0,2.2)],.02,'hemp',5); p.box((0,0,1.35),(1.5,.03,1.7),'paint#d8caa4',.01); p.torus((0,0,2.1),.09,.025,'brass',12,5,'y'); [p.grid(lambda u,v,z=z,h=h:((u-.5)*1.3,-.02,z+(v-.5)*h),1,1,'DECAL_'+t+'~') for t,z,h in(('DO NOT WAKE',1.65,.26),('until spring',1.2,.20))]
# ================================================================ the Blind Meadow
L('eyebloom'); q=G('STEM') # fourteen metres; it has never seen anything, and is very much looking forward to it
q.tube('LIVE_petal_e8ece8_b8c8d0_a0c0ff_.05_b1',path([(0,0,-.8),(.7,.4,3.6),(-.5,-.2,7.6),(.1,0,11.2)],22),lambda t,th:(.62-.30*t+.35*max(0,.10-t)/.10)*(1+.06*np.cos(th*7)),14,(0,1))
for i in range(9): a=i*2.4; q.leaf('LIVE_petal_dce4e4_f8fcff_a0b8ff_.06_s1.2',A2(a)*.45+Zu*(.6+i*.55),A2(a)+Zu*.75,Zu,5.6-.32*i,.62,1.5,.22,(12,4),f=(0,.8),tw=.5)
h=G('A_head',(.1,0,11.2)); h.spin('LIVE_petal_c8d4d8_f0f4f8_a0b8ff_.08',[(.35,-.5),(1.3,.0),(2.0,.7),(2.15,1.2)],36,None,0,None,(0,0,0),0,2*pi,(0,-1,.15))
f=unit(np.array([0,-1,.15])); e1=np.array([1.,0,0]); e2=np.cross(e1,f)*-1
for k,(n,l,w,sp,c) in enumerate(((18,4.6,.78,1.02,'LIVE_petal_f0f4f4_ffffff_c0d0ff_.12_b1'),(14,3.5,.62,.62,'LIVE_petal_ffffff_e8e0f8_c0c0ff_.18_b1'))):
    for i in range(n): a=(i+.5*k)*2*pi/n; d=e1*math.cos(a)+e2*math.sin(a); h.leaf(c,f*(1.0+.12*k)+d*1.75,d*math.sin(sp)+f*math.cos(sp),f,l,w,.35 if k==0 else .7,.22,(11,4),f=(0,.18),wav=.05,ph=i)
h.ball('LIVE_tallow_f8f8f0_ffffff_d0d8ff_.10',tuple(f*1.05),2.0,36,16,d=tuple(f)); ey=G('A_eye',tuple(np.array([.1,0,11.2])+f*1.05)); r_=2.02
ey.spin('LIVE_petal_5a7a9a_a8c8e8_80b0ff_.35_b1',[(r_*math.sin(x)*1.005,r_*math.cos(x)*1.005) for x in(.24,.32,.42,.52,.62)],48,np.array([0,.3,.6,.8,0]),0,lambda th,t:(1+.01*np.cos(th*24),.02*np.cos(th*31)),(0,0,0),0,2*pi,tuple(f)); ey.spin('PLAIN_040406_.08_0',[(r_*math.sin(x)*1.004,r_*math.cos(x)*1.004) for x in(0,.08,.16,.25)],30,None,0,None,(0,0,0),0,2*pi,tuple(f)); ey.ball('EMIT_ffffff_3',tuple(f*r_*.96+e1*.42+e2*.42),.10,8,5)
for s,n in((1,'A_lidu'),(-1,'A_lidd')):
    l=G(n,tuple(np.array([.1,0,11.2])+f*1.05)); th=np.linspace(-pi/2,pi/2,25); P_=[]
    for t in np.linspace(0,1,9): # half a shell round the eye, turning on its own axis across the face
        b=lerp(.0,pi*.5,t); P_.append([tuple(2.12*(e1*math.sin(x)+(f*math.cos(b)+s*e2*math.sin(b))*math.cos(x))) for x in th])
    l.grid('LIVE_petal_e0e4e8_f8f8ff_b0c0ff_.06_b1',P_,None,np.linspace(1,0,9)[:,None],0,out=(0,0,0)); [l.tube('LIVE_petal_f8f8ff_ffffff_c0d0ff_.3',path([2.12*(e1*math.sin(x)+f*math.cos(x)),2.6*(e1*math.sin(x)+f*math.cos(x))+s*e2*.10,2.95*(e1*math.sin(x)+f*math.cos(x))+s*e2*.55],6),np.linspace(.04,.012,6),4) for x in np.linspace(-1.1,1.1,13)]
finish('under2',8,16,2.6)
