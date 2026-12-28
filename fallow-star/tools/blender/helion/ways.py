"""Whatever moves in a public building: escalator step, lift car and doors, glass leaves, gate flaps, platform doors. -> raw/hel_ways.glb"""
from hf import *
reset(); OUT=[]
def step():
    b=Big('STEP',1); w=.99; b.boxes([(0,0,-.03)],[(.405,w,.055)],COM,bev=.006); y=np.linspace(-w/2+.02,w/2-.02,45); b.boxes([(0,v,.002) for v in y],[(.40,.009,.014)],DK); b.boxes([(-.196,0,.0045)],[(.014,w-.02,.012)],YEL); b.boxes([(0,s*(w/2-.008),.0045) for s in(1,-1)],[(.40,.016,.012)],YEL)
    t=np.linspace(0,1,5); b.sheet(A(*[[(-.202+.05*v*v,yy,-.02-.23*v) for v in t] for yy in(-w/2,w/2)]),COM,None,True,away=(1,0,0)); return b
def car():
    b=Big('CAR',2); h=2.45; b.boxes([(0,0,-.10)],[(1.96,2.1,.20)],DK); b.poly([(-.94,-1.,.002),(.98,-1.,.002),(.98,1.,.002),(-.94,1.,.002)],STD); b.boxes([(0,0,h+.09)],[(1.96,2.1,.18)],W2,bev=.03)
    b.poly([(-.94,-1.,h),(.98,-1.,h),(.98,1.,h),(-.94,1.,h)],LIN,True); P=rr(1.5,1.6,.3,5,(0,0)); k=len(P); Q=off(P,-.10); ring(b,Q,P,h-.012,WHT,True); b.rods([(-.94,s*.96,0) for s in(1,-1)]+[(.93,s*.96,0) for s in(1,-1)],[(-.94,s*.96,h) for s in(1,-1)]+[(.93,s*.96,h) for s in(1,-1)],.035,STL,8)
    for s in(1,-1): b.sheet(A([(-.94,s*1.0,.12),(-.94,s*1.0,h)],[(.96,s*1.0,.12),(.96,s*1.0,h)]),GL,None,False); b.boxes([(0,s*1.0,.07)],[(1.92,.05,.14)],STL); b.rod((-.80,s*.93,.92),(.70,s*.93,.92),.022,STL,8); b.rods([(x,s*.93,.92) for x in(-.7,.6)],[(x,s*1.0,.92) for x in(-.7,.6)],.012,STL,6)
    b.sheet(A([(-.95,-1.,.12),(-.95,-1.,h)],[(-.95,1.,.12),(-.95,1.,h)]),GL,None,False); b.boxes([(-.95,0,.07)],[(.05,2.0,.14)],STL); b.rod((-.88,-.85,.92),(-.88,.85,.92),.022,STL,8); b.rods([(-.88,y,.92) for y in(-.7,.7)],[(-.95,y,.92) for y in(-.7,.7)],.012,STL,6)
    b.boxes([(.93,s*.82,h/2) for s in(1,-1)]+[(.93,0,h-.14)],[(.08,.40,h)]*2+[(.08,1.3,.30)],W2,bev=.01); b.boxes([(.885,.82,1.30)],[(.02,.30,.78)],DK,bev=.01); quad(b,(.873,.82,1.40),pi,.26,.52,'SCR_hellift'); b.boxes([(.872,.82,1.02)],[(.012,.22,.10)],'EMIT_ff9a50_1.2'); b.boxes([(.94,0,.004)],[(.10,1.24,.012)],COM); return b
def leaf(n,w,h,t,m,rim):
    """a sliding leaf, its shutting edge at x 0, reaching to +x; seen from both sides"""
    b=Big(n,3); 
    if m!='GLASS_clear': b.boxes([(w/2,0,h/2)],[(w,t,h)],m,bev=.008); b.boxes([(.02,s*(t/2+.004),h/2) for s in(1,-1)],[(.03,.008,h-.1)],DK); return b
    b.sheet(A([(.05,0,.10),(.05,0,h-.06)],[(w-.04,0,.10),(w-.04,0,h-.06)]),GL,None,False); b.boxes([(.022,0,h/2),(w-.022,0,h/2)],[(.044,t,h)],rim,bev=.006); b.boxes([(w/2,0,.05),(w/2,0,h-.03)],[(w-.08,t,.10),(w-.08,t,.06)],rim); b.boxes([(w/2,0,1.45)],[(w-.08,.006,.05)],LIN) ; b.boxes([(-.006,0,h/2)],[(.012,t*.8,h-.02)],RUB); return b
def flap():
    b=Big('GFL',5); P=np.array([(0,.24),(.36,.30),(.40,.40),(.40,.86),(.34,.94),(0,.94)]); n=len(P); v=np.column_stack([P[:,0],np.zeros(n),P[:,1]]); b.add(v+A(0,.008,0),[list(range(n))[::-1]],P,'PLAIN_5fc8e8_.12_.0'); b.add(v-A(0,.008,0),[list(range(n))],P,'PLAIN_5fc8e8_.12_.0'); b.rods([(*v[i][:2],v[i][2]) for i in range(n)],[(*v[(i+1)%n][:2],v[(i+1)%n][2]) for i in range(n)],.012,STL,5); return b
def bag(k):
    b=Big(f'BAG{k}',20+k); C=('PLAIN_7a2f2a_.45','PLAIN_2f4a5c_.4','PLAIN_b98b3f_.6','PLAIN_4b5a4a_.7')[k]
    if k<2: # a hard case with ribs, lying on its side: long way along x
        L,w,h=(.68,.46,.27) if k==0 else (.56,.38,.23); b.boxes([(0,0,h/2)],[(L,w,h)],C,bev=.05); b.boxes([(0,y,h/2) for y in np.linspace(-w/2+.09,w/2-.09,4)],[(L*.80,.018,h+.012)],C,bev=.004); b.boxes([(0,0,h/2)],[(L+.006,w+.006,.018)],DK,bev=.004); b.rods([(L/2,-.09,h/2),(L/2,.09,h/2),(L/2+.035,-.09,h/2)],[(L/2+.035,-.09,h/2),(L/2+.035,.09,h/2),(L/2+.035,.09,h/2)],.011,DK,6); [b.rod((-L/2-.02,s*(w/2-.07),.04),(-L/2-.02,s*(w/2-.07),.075),.026,DK,10,cap=True) for s in(1,-1)]
    elif k==2: # a soft bag, round
        t=np.linspace(0,2*pi,17); X=np.linspace(-.34,.34,9); f=(1-np.abs(X/.36)**5)**.4; P=np.array([[(x,.17*g*math.cos(u),.155+.15*g*math.sin(u)*(1 if math.sin(u)>0 else .98)) for u in t] for x,g in zip(X,f)]); b.sheet(P,C,None,True,away=(0,0,.15)); b.boxes([(x,0,.155) for x in(-.16,.16)],[(.035,.352,.31)],'PLAIN_5b3524_.6',bev=.01); a=np.linspace(0,pi,8); [b.rods(np.column_stack([-.16*np.cos(a),np.full(8,s*.05),.29+.12*np.sin(a)])[:-1],np.column_stack([-.16*np.cos(a),np.full(8,s*.05),.29+.12*np.sin(a)])[1:],.012,'PLAIN_5b3524_.6',6) for s in(1,-1)]
    else: # a crate for instruments
        b.boxes([(0,0,.20)],[(.60,.44,.40)],C,bev=.02); b.boxes([(sx*.27,sy*.19,z) for sx in(1,-1) for sy in(1,-1) for z in(.05,.35)],[(.08,.08,.10)],STL,bev=.01); b.boxes([(.302,0,.24)],[(.02,.16,.05)],DK,bev=.008); b.boxes([(0,-.224,.22)],[(.22,.006,.12)],LIN); b.boxes([(-.05,-.228,.23),(-.03,-.228,.20)],[(.10,.004,.012),(.14,.004,.012)],DK)
    return b
def slat(): b=Big('SLT',30); a=np.linspace(-pi/2,pi/2,9); P=[(-.20,-.425)]+[(.17+.09*math.cos(t),.425*math.sin(t)) for t in a]+[(-.20,.425)]+[(-.20+.09*math.cos(t)-.0,.425*math.sin(t)) for t in a[::-1]]; b.prism(A(*P[:10]) if False else A(*[(.17+.09*math.cos(t),.425*math.sin(t)) for t in a],*[(-.21+.09*math.cos(t),.425*math.sin(t)) for t in a[::-1]]),-.006,.006,RUB); return b
def cup(): b=Big('CUP',31); b.lathe([(.020,0),(.036,.06),(.040,.075),(.037,.075),(.033,.058),(0,.058)],'PLAIN_f1f1ec_.12',20,mats=['PLAIN_f1f1ec_.12']*4+['PLAIN_4a2a17_.15']); b.lathe([(.03,.0),(.072,.010),(.074,.013),(.03,.004)],'PLAIN_f1f1ec_.12',24); t=np.linspace(-1.3,1.3,8); c=np.column_stack([.034+.022*np.cos(t),t*0,.040+.022*np.sin(t)]); b.rods(c[:-1],c[1:],.004,'PLAIN_f1f1ec_.12',6); b.rod((-.05,-.03,.015),(.045,-.045,.017),.0022,STL,5); return b
def dish(k):
    b=Big(f'DSH{k}',32+k); W_='PLAIN_f1f1ec_.12'; b.lathe([(0,.008),(.07,.008),(.115,.022),(.118,.022),(.075,0),(0,0)],W_,28)
    if k==0: # a slice of cake
        a=np.linspace(-.42,.42,5); P=A((-.05,0),*[(-.05+.10*math.cos(t),.10*math.sin(t)) for t in a]); [b.prism(P*1.,z0,z1,m) for z0,z1,m in((.010,.026,'PLAIN_7d4630_.8'),(.026,.032,'PLAIN_efe0c8_.5'),(.032,.050,'PLAIN_7d4630_.8'),(.050,.058,'PLAIN_efe0c8_.5'))]; b.lathe([(0,0),(.010,.008),(.007,.018),(0,.020)],'PLAIN_b8452f_.3',10,(.02,0,.058))
    elif k==1: # a bowl of noodles with greens
        b.lathe([(.04,.01),(.085,.055),(.088,.06),(.082,.06),(.075,.048),(0,.048)],'PLAIN_2f4a5c_.2',26,mats=['PLAIN_2f4a5c_.2']*4+['PLAIN_c98b3a_.35']); r=b.r; [b.rods(c[:-1],c[1:],.0028,'PLAIN_e3c9a8_.5',5) for c in [np.column_stack([x+.022*np.cos(t),y+.022*np.sin(t),.051+.004*np.sin(2*t+x*90)]) for x,y in r.uniform(-.04,.04,(14,2)) for t in [np.linspace(0,5,9)]]]; b.boxes(np.column_stack([r.uniform(-.045,.045,14),r.uniform(-.045,.045,14),np.full(14,.058)]),[(.022,.008,.004)],'PLAIN_3f7f5a_.6',R=[Rz(u)@Rx(.3) for u in r.uniform(0,6,14)]); [b.lathe([(.020,0),(.021,.006),(.010,.010),(0,.010)],'PLAIN_f4f4ee_.4',14,(x,y,.055)) for x,y in((.02,.03),(-.03,-.02))]
    else: # rice, vegetables, something fried
        b.lathe([(.032,.008),(.030,.028),(.018,.040),(0,.043)],'PLAIN_f4f4ee_.7',16,(-.04,.02,0)); r=b.r; b.boxes(np.column_stack([r.uniform(.0,.07,16),r.uniform(-.06,.0,16),r.uniform(.014,.026,16)]),[(.028,.010,.008)],'PLAIN_3f7f5a_.6',R=[Rz(u) for u in r.uniform(0,6,16)]); b.boxes(np.column_stack([r.uniform(.0,.06,8),r.uniform(-.05,.01,8),r.uniform(.018,.030,8)]),[(.012,.012,.010)],'PLAIN_c8642f_.5',R=[Rz(u) for u in r.uniform(0,6,8)]); b.boxes([(.03,.05,.020)],[(.07,.045,.022)],'PLAIN_b5793c_.6',bev=.008,R=[Rz(.4)])
    b.rods([(-.02,-.135,.01),(.0,-.135,.01)] if k else [(.10,-.10,.012)],[(.14,-.135,.012),(.16,-.132,.012)] if k else [(.13,.03,.024)],.0032,'PLAIN_5e4630_.5' if k else STL,5); return b
def sack(): b=Big('SCK',36); b.prism(rr(.30,.16,.02,2),0,.34,'PLAIN_dfd6c4_.8',taper=1.06,top='PLAIN_c9bda6_.9'); b.boxes([(0,s*.0865,.19) for s in(1,-1)],[(.12,.004,.12)],'PLAIN_1d5c78_.7'); a=np.linspace(0,pi,8); [b.rods(np.column_stack([-.07*np.cos(a),np.full(8,s*.06),.34+.10*np.sin(a)])[:-1],np.column_stack([-.07*np.cos(a),np.full(8,s*.06),.34+.10*np.sin(a)])[1:],.004,'PLAIN_c9bda6_.9',5) for s in(1,-1)]; return b
for b in(*[bag(k) for k in range(4)],slat(),cup(),*[dish(k) for k in range(3)],sack(),step(),car(),leaf('CDL',.62,2.13,.035,STL,None),leaf('LDL',.62,2.13,.035,'PLAIN_b6bdc1_.28_.85',None),leaf('SDL',1.24,2.6,.045,'GLASS_clear',STL),leaf('PSL',.80,2.10,.04,'GLASS_clear',W2),flap()): OUT.append(b.build())
if arg('shot'):
    for i,o in enumerate(OUT): o.location.x=(i-13)*2.2 if i>9 else (i-5)*.8; o.location.y=0 if i>9 else -4.; o.scale=[1]*3 if i>9 or i<5 else [3]*3
    cullview(); render(SCR+'/ways.jpg',(-.5,-9.,2.6),(-.4,-4,.2),30,(1300,560),40,sun=(50,0,35),sun_e=3.,sky=(.6,.7,.8),sky_e=1.)
else: bake_ao([o for o in OUT if o.name in('CAR',)],48,1.5); export('hel_ways',OUT)
