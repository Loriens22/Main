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
for b in(step(),car(),leaf('CDL',.62,2.13,.035,STL,None),leaf('LDL',.62,2.13,.035,'PLAIN_b6bdc1_.28_.85',None),leaf('SDL',1.24,2.6,.045,'GLASS_clear',STL),leaf('PSL',.80,2.10,.04,'GLASS_clear',W2),flap()): OUT.append(b.build())
if arg('shot'):
    for i,o in enumerate(OUT): o.location.x=(i-3)*2.2
    cullview(); render(SCR+'/ways.jpg',(-1.2,-8.5,2.4),(0,0,1.),30,(1300,560),40,sun=(50,0,35),sun_e=3.,sky=(.6,.7,.8),sky_e=1.)
else: bake_ao([o for o in OUT if o.name in('CAR',)],48,1.5); export('hel_ways',OUT)
