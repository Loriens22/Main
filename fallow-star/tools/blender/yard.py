from vehlib import *
reset()
TR='paint#d9d3c3'; objs=[]
# ---------- barn (gambrel): 14 x 20 m, ridge along Y, drive-through doors S ----------
B=Part('barn'); W,L,H=6.5,9.5,4.2; k=[(W,H),(W*.72,H+2.9),(0,H+4.5)]; WD_='barnwood'
gpts=[(-W,0),(W,0),(W,H),(k[1][0],k[1][1]),(0,k[2][1]),(-k[1][0],k[1][1]),(-W,H)]
for s in(-1,1):
    for z0,z1 in((0,H),): B.box((s*W,0,H/2),(.08,2*L,H),WD_,w=True,col=True)
    [B.box((s*(W-.12),-L+.18+(2*L-.36)*i/6,H/2),(.16,.16,H),'deck',.01) for i in range(7)]; B.box((s*(W-.12),0,H-.1),(.18,2*L,.2),'deck',.01); B.box((s*(W-.10),0,H*.5),(.1,2*L,.16),'deck',.008)
def gend(y,door):
    with B.at(0,y,0):
        if not door: B.poly(gpts,WD_,.08,'y'); B.colbox((0,0,2.1),(2*W,.12,H))
        else:
            B.poly([(-W,0),(-2.4,0),(-2.4,3.9),(2.4,3.9),(2.4,0),(W,0),(W,H),(k[1][0],k[1][1]),(0,k[2][1]),(-k[1][0],k[1][1]),(-W,H)],WD_,.08,'y'); [B.colbox((s*(W+2.4)/2,0,2.1),(W-2.4,.12,H)) for s in(-1,1)]
gend(-L,True); gend(L-.08,False)
for sx in(-1,1): # corner boards, front and back: they cover the joint of side and gable
    for sy in(-1,1): B.box((sx*(W+.052),sy*(L-.085),H/2),(.030,.21,H),TR,.004); B.box((sx*(W-.03),sy*(L-.09),H/2),(.10,.13,H),'barnwood')
    B.box((sx*(W-.037),L+.016,H/2),(.208,.030,H),TR,.004)
for y,s in((-L-.03,-1),):
    [B.box((sx*2.5,y,1.95),(.2,.06,3.9),TR,.006) for sx in(-1,1)]; B.box((0,y,4.0),(5.2,.06,.2),TR,.006); B.box((0,y-.05,4.18),(10.4,.08,.08),'rustmetal',.01); B.box((0,y,6.6),(1.5,.06,1.7),TR,.01); B.box((0,y-.02,6.6),(1.3,.06,1.5),WD_); [B.box((0,y-.05,6.6),(.12,.03,1.95),TR,rot=(0,a,0)) for a in(.71,-.71)]; B.box((0,y+.5-1.0,8.2),(.16,1.6,.2),'deck'); [B.box((sx*(W-.08),y,H/2),(.2,.05,H),TR) for sx in(-1,1)]
def rs(a,b):
    for s in(-1,1): 
        P=[(s*(a[0]+.0),a[1]),(s*b[0],b[1])]; Ln=math.hypot(a[0]-b[0],a[1]-b[1]); B.grid(lambda u,v:(s*(a[0]+(b[0]-a[0])*v),-L-.5+(2*L+1)*u,a[1]+(b[1]-a[1])*v+.10),14,max(2,int(Ln)),'corrugated',smooth=False,flip=s<0); B.grid(lambda u,v:(s*(a[0]+(b[0]-a[0])*v),-L-.5+(2*L+1)*u,a[1]+(b[1]-a[1])*v+.05),10,2,'deck',smooth=False,flip=s>0)
        for i in range(9): an=math.atan2(b[1]-a[1],a[0]-b[0]); B.box((s*(a[0]+b[0])/2,-L+.1+(2*L-.2)*i/8,(a[1]+b[1])/2-.05),(Ln,.09,.18),'deck',rot=(0,s*an,0))
rs((W+.35,H-.55),(k[1][0]+.05,k[1][1]+.05)); rs((k[1][0]+.12,k[1][1]),(0,k[2][1])); B.box((0,0,k[2][1]+.13),(.3,2*L+1,.05),'rustmetal',.02,2)
for i in range(9): y=-L+.1+(2*L-.2)*i/8; B.box((0,y,k[1][1]-.15),(2*k[1][0],.09,.16),'deck'); B.box((0,y,H-.06),(2*W-.3,.12,.22),'deck') if i%2==0 else None
B.box((0,3.6,H+.08),(2*W-.3,2*L-7.4-.2,.05),'deck',w=True); B.box((0,0,.02),(2*W,2*L,.06),'confloor',w=True,col=True) # loft + slab
for i in range(9): 
    with B.at(-4.8+1.15*(i%5),1.2+.9*(i//5)*1.2,H+.1): B.box((0,0,.27),(1.05,.5,.5),'drygrass#e8d08a',.05,2,tile=.8)
with B.at(-5.2,-1.2,.05,rz=pi/2): workbench(B,3.2,5)
with B.at(5.6,3,.05,rz=-pi/2): shelf(B,2.4,2.2,.5,4,'boxes',m='wood',seed=51)
with B.at(5.6,6,.05,rz=-pi/2): shelf(B,2.4,2.2,.5,4,'jars',m='wood',seed=52)
for i,(x,y) in enumerate(((-5.7,2.2),(-5.1,2.4),(-5.6,2.9),(5.5,-3.0))): 
    with B.at(x,y,.05,rz=i): drum(B,['5b6a5a','7a2c22','2f5266','8a7a3a'][i])
with B.at(4.6,-6.8,.05,rz=.3): crate(B,1.1,.9,.8)
with B.at(4.7,-6.7,.85,rz=.1): crate(B,.7,.6,.5)
with B.at(-3.0,8.4,.05): ladder(B,4.4,.5,'deck'); B.colbox((0,0,2.2),(.55,.06,4.4))
B.box((-3.0,7.3,.4),(1.6,.8,.75),'paint#4b5a55',.03,2,col=True); B.cyl((-3.0,7.3,.95),.3,1.2,'paint#7a2c22',20,'x',bev=.05); B.cyl((-2.6,7.3,1.4),.12,.35,'darkmetal',14) # compressor
for y in(-5,0,5): 
    with B.at(0,y,H-.2): pendant(B,.5,'paint#3c4a3e')
    light((0,y,H-.85),130,(1,.82,.58),.15,'POINT')
objs.append(B.build())
for s in(-1,1):
    d=Part('A_barndoor_'+('l' if s<0 else 'r'),origin=(s*1.25,-L-.12,0)); d.box((0,0,1.98),(2.5,.06,3.9),WD_,.004); [d.box((0,-.045,z),(2.5,.03,.18),TR,.004) for z in(.15,1.98,3.82)]; [d.box((x,-.045,1.98),(.18,.03,3.85),TR,.004) for x in(-1.16,1.16)]; [d.box((0,-.05,z),(2.95,.025,.16),TR,.003,rot=(0,s*.66,0)) for z in(1.06,2.9)]; d.box((-s*1.0,-.08,1.2),(.04,.05,.3),'steel',.01); o=d.build(); o['slide']=s*2.45; o.location.x=s*(1.25+2.45); objs.append(o)
C=build_cols('COL_barn')
# ---------- grain bin ----------
B=Part('bin'); r=3.3; h=6.2; B.lathe([(r+(.03 if i%2 else 0),h*i/60) for i in range(61)],'steel#b9bcb8' if 0 else 'corrugated',48,cap=False,tile=1.1); [B.box((math.cos(a)*(r+.06),math.sin(a)*(r+.06),h/2),(.09,.05,h),'steel',.008,rot=(0,0,a)) for a in[2*pi*i/16 for i in range(16)]]; B.lathe([(r+.22,h-.1),(r+.1,h+.03),(.55,h+1.75),(.5,h+1.95),(.62,h+1.98),(.4,h+2.2),(0,h+2.25)],'corrugated',48,cap=False,smooth=True); [B.box((math.cos(a)*(r/2+.3),math.sin(a)*(r/2+.3),h+.93),(3.15,.05,.06),'steel',rot=(0,.585,a)) for a in[2*pi*i/24 for i in range(24)]]
B.lathe([(r+.35,-.4),(r+.35,.12),(r,.14)],'concrete',40,cap=False)
with B.at(0,-r-.18,0): ladder(B,h+.3,.42,'steel'); B.colbox((0,0,h/2+.15),(.47,.06,h+.3)); [B.torus((0,-.32,2.4+.7*i),.38,.012,'steel',20,6) for i in range(6)]; [B.cyl((.38*math.cos(a),-.32+.38*math.sin(a),4.3),.01,4.0,'steel',6) for a in(-2.6,-1.57,-.5)]
B.box((1.9,-2.72,1.1),(.9,.1,1.7),'steel',.02,2,rot=(0,0,.61)); B.tube([(-2.2,-2.6,.4),(-4.2,-4.4,.5)],.16,'steel',14); B.box((-4.3,-4.5,.55),(.7,.7,.6),'paint#7a2c22',.04,2,rot=(0,0,.7)); [B.colbox((0,0,3),(2*(r+.03),2*r*.2,6),rot=(0,0,pi*k/8)) for k in range(8)]; # sixteen faces, no corner stands out of the round wall
objs.append(B.build()); build_cols('COL_bin')
# ---------- wind pump ----------
B=Part('windpump'); T=10.5
for i in range(4):
    a=pi/4+i*pi/2; P=lambda z,a=a:V((math.cos(a)*(1.5*(1-z/T)+.12),math.sin(a)*(1.5*(1-z/T)+.12),z)); B.tube([P(0),P(T)],.035,'rustmetal',6); b=a+pi/2; Q=lambda z,b=b:V((math.cos(b)*(1.5*(1-z/T)+.12),math.sin(b)*(1.5*(1-z/T)+.12),z))
    for j in range(6): z=T*j/6; z2=T*(j+1)/6; B.tube([P(z2),Q(z2)],.018,'rustmetal',5); B.tube([P(z),Q(z2)],.010,'rustmetal',5); B.tube([Q(z),P(z2)],.010,'rustmetal',5)
B.box((0,0,T-1.0),(1.2,1.2,.05),'deck'); B.cyl((0,0,T/2),.022,T,'steel',6); B.lathe([(1.5,0),(1.55,.02),(1.55,.62),(1.5,.64),(1.48,.5),(0,.5)],'corrugated',36,c=(2.6,.6,0)); B.lathe([(0,.52),(1.48,.52)],'GLASS_water',36,c=(2.6,.6,0)); B.tube([(0,0,.8),(.8,.2,.85),(1.4,.35,.75)],.03,'rustmetal',8); B.colbox((2.6,.6,.35),(2.7,2.7,.7)); B.colbox((0,0,1),(2.0,2.0,2)); w=B.build(); objs.append(w); build_cols('COL_windpump')
r_=Part('A_rotor',origin=(0,-.55,T+.35),parent=w); r_.cyl((0,.1,0),.09,.4,'rustmetal',12,'y'); [r_.torus((0,0,0),q,.014,'rustmetal',36,5,'y') for q in(.55,1.45)]
for i in range(18):
    a=2*pi*i/18
    with r_.at(0,0,0,ry=a): r_.grid(lambda u,v:((u-.5)*(.16+.26*v),(u-.5)*.12+.02*math.sin(pi*u),.45+1.15*v),3,3,'corrugated'); r_.grid(lambda u,v:((u-.5)*(.16+.26*v),(u-.5)*.12+.02*math.sin(pi*u)+.004,.45+1.15*v),3,3,'corrugated',flip=True)
objs.append(r_.build()); v_=Part('A_vane',origin=(0,0,T+.35),parent=w); v_.box((0,-.1,0),(.3,.7,.3),'rustmetal',.04,2); v_.cyl((0,1.1,0),.025,2.0,'rustmetal',6,'y'); v_.poly([(1.5,-.12),(2.9,-.42),(2.9,.42),(1.5,.12)],'paint#7a2c22',.01,'x'); objs.append(v_.build())
# ---------- small yard pieces ----------
def one(n,fn,col=True):
    p=Part(n); fn(p); objs.append(p.build()); build_cols('COL_'+n)
def fuelt(p):
    p.lathe([(0,-1.0),(.42,-.95),(.55,-.78),(.55,.78),(.42,.95),(0,1.0)],'paint#a05a3c',28,'x',c=(0,0,1.9)); [p.box((x*.7,y*.35,.72),(.08,.08,1.45),'paint#4b5a55',.01,rot=(-y*.08,0,0)) for x in(-1,1) for y in(-1,1)]; [p.box((x*.7,0,.7),(.05,.85,.05),'paint#4b5a55') for x in(-1,1)]; p.tube([(1.0,0,1.5),(1.12,-.1,1.2),(1.1,-.2,.5),(.9,-.3,.35),(.8,-.35,.9)],.018,'rubber',8,smoothn=5); p.colbox((0,0,1.2),(2.0,1.0,2.4))
def watert(p):
    [p.lathe([(.62,0),(.64,.04),(.64,.3),(.655,.32),(.655,.36),(.64,.38),(.64,1.0),(.655,1.02),(.655,1.06),(.64,1.08),(.64,1.5),(.55,1.68),(.2,1.78),(.2,1.86),(0,1.88)],'paint#33506a' if x<0 else 'paint#5b6a5a',30,c=(x,y,0)) for x,y in((-.7,0),(.75,.15))]; p.tube([(-.7,-.66,.2),(0,-.8,.2),(.75,-.52,.2)],.03,'rustmetal',8); [p.colbox((x,0,.9),(1.2,1.2,1.8)) for x in(-.7,.75)]
def pole(p):
    p.lathe([(.16,-1),(.11,9.5),(0,9.55)],'bark',12,tile=.9); p.box((0,0,8.9),(2.4,.1,.12),'deck',.01); p.box((0,0,8.1),(1.6,.1,.12),'deck',.01); [p.lathe([(.03,0),(.05,.03),(.03,.06),(.05,.09),(.02,.13)],'PLAIN_6a8f86_.2_0',10,c=(x,0,8.97)) for x in(-1.05,-.45,.45,1.05)]; [p.tube([(s*.7,0,8.85),(0,0,8.3)],.018,'rustmetal',5) for s in(-1,1)]; p.lathe([(0,0),(.22,.04),(.22,.75),(.14,.85),(0,.87)],'paint#8d9190',18,c=(0,-.36,7.0)); p.colbox((0,0,2),(.25,.25,4))
def fence(p): # 6 m span along X
    [p.box((x,0,.62),(.1,.1,1.45),'bark',.012,1,rot=(.03*i,0.02*i,0)) for i,x in enumerate((-3,-1,1))]; [p.tube([(-3+.5*i,.06+.0,z-.015*math.sin(pi*((i*.25)%1))) for i in range(13)],.0035,'rustmetal',4,cap=False) for z in(.35,.65,.95,1.22)]; p.colbox((0,0,.65),(6,.08,1.3))
def bale(p): p.lathe([(0,-.62),(.70,-.62),(.76,-.55),(.77,0),(.76,.55),(.70,.62),(0,.62)],'drygrass#e8d08a',30,'x',c=(0,0,.75),tile=.9); [p.torus((x,0,.75),.772,.006,'canvas#b7a681',30,4,'x') for x in(-.4,-.13,.13,.4)]; p.colbox((0,0,.7),(1.2,1.2,1.4))
def mailbox(p): p.box((0,0,.55),(.09,.09,1.1),'deck',.006); p.grid(lambda u,v:(.11*math.cos(pi*u)*1,-.24+.48*v,1.18+.13*math.sin(pi*u)),10,2,'steel'); p.box((0,0,1.14),(.22,.48,.09),'steel',.004); p.cyl((0,-.24,1.19),.105,.01,'steel',16,'y'); p.box((.125,.1,1.26),(.008,.03,.16),'PLAIN_a3180f_.4_0')
def wheel_(p,c,R,w,tilt=0,n=8): # steel wheel with flat spokes and a lipped rim, axle along X
    with p.at(*c,ry=tilt):
        p.lathe([(R,-w/2),(R+.012,-w/2+.012),(R+.012,w/2-.012),(R,w/2),(R-.014,w/2-.012),(R-.014,-w/2+.012),(R,-w/2)],'rustmetal',36,'x',cap=False); p.cyl((0,0,0),.055,w+.07,'rustmetal',18,'x',bev=.008); p.cyl((0,0,0),.022,w+.13,'steel',12,'x')
        for i in range(n): a=2*pi*i/n; p.box((((-1)**i)*.018,math.cos(a)*R*.52,math.sin(a)*R*.52),(.008,.030,R*.92),'rustmetal',.002,1,rot=(a-pi/2,0,0))
def plough(p): # four-furrow trailed plough, left where it was unhitched
    PT='paint#7a2c22'; A,B_=V((-.95,1.25,.74)),V((1.05,-1.45,.74)); d=(B_-A); ang=math.atan2(d.y,d.x); C=(A+B_)/2
    p.box((C.x,C.y,.74),(d.length+.5,.10,.13),PT,.012,2,rot=(0,0,ang)); p.box((C.x-.42,C.y-.30,.74),(d.length*.62,.075,.10),PT,.010,2,rot=(0,0,ang))
    for k in(.18,.5,.82): q=A+d*k; p.box((q.x-.21,q.y-.15,.74),(.09,.56,.08),PT,.008,2,rot=(0,0,ang))
    for i in range(4):
        q=A+d*(.06+.29*i); x,y=q.x,q.y; p.tube([(x,y,.80),(x,y-.01,.62),(x,y+.02,.44),(x+.01,y+.10,.27),(x+.01,y+.14,.16)],.034,'rustmetal',10,smoothn=4); p.box((x,y,.70),(.13,.15,.05),'steel',.006,2,rot=(0,0,ang)); [p.cyl((x+sx*.045,y+sy*.05,.815),.011,.03,'steel',6) for sx in(-1,1) for sy in(-1,1)]
        def mb(u,v,o=0,x=x,y=y): # the board starts upright behind the share and rolls over to the right
            t=u**1.35; return (x-.02+.46*t+(.10*u+.20*t*t)*(v-.15)+.05*math.sin(v*pi)*(1-u)*-1+o,y+.36-.86*u-.10*v,.035+.40*v*(1-.10*u)+.05*t)
        p.grid(lambda u,v:mb(u,v),14,8,'steel#c4c2bc'); p.grid(lambda u,v:mb(u,v,-.008),14,8,'rustmetal',flip=True)
        p.poly([(x-.05,y+.46),(x+.30,y-.02),(x+.24,y-.10),(x-.05,y+.27)],'steel#c4c2bc',.014,'z') if 0 else p.box((x+.10,y+.20,.036),(.46,.11,.014),'steel#c4c2bc',.004,1,rot=(.25,0,-.93)); p.box((x-.045,y+.02,.10),(.014,.74,.13),'rustmetal',.004,1)
        p.tube([(x+.02,y+.10,.24),(x+.16,y-.14,.24)],.012,'rustmetal',8)
    # land wheel on its crank, with the lever that sets the depth
    wheel_(p,(-1.62,.55,.36),.35,.10); p.tube([(-1.55,.55,.36),(-1.30,.55,.36),(-1.24,.62,.42),(-1.10,.86,.74),(-.86,.92,.78)],.026,'rustmetal',10,smoothn=4); p.tube([(-1.02,.80,.80),(-1.05,.62,1.25),(-1.08,.52,1.52)],.014,'steel',8,smoothn=3); p.cyl((-1.085,.505,1.55),.020,.13,'rubber',12,'z'); p.torus((-1.02,.80,.86),.15,.010,'rustmetal',18,6,'x')
    wheel_(p,(1.28,-1.95,.27),.26,.06,.28,6); p.tube([(1.26,-1.93,.27),(1.18,-1.80,.40),(1.10,-1.62,.70),(1.06,-1.50,.78)],.024,'rustmetal',10,smoothn=4)
    # drawbar, clevis and the block of wood it was let down on
    p.tube([(-.92,1.20,.74),(-.72,1.75,.62),(-.55,2.45,.36)],.032,PT,10,smoothn=4); p.tube([(-.20,.22,.76),(-.38,1.30,.62),(-.52,2.40,.38)],.026,PT,10,smoothn=4); p.box((-.54,2.52,.36),(.10,.18,.05),'steel',.008,2); p.torus((-.54,2.64,.36),.045,.013,'steel',20,8); p.box((-.54,2.42,.155),(.30,.20,.31),'bark',.015,2); p.tube([(-.60,2.35,.42),(-.9,1.5,.95),(-.98,1.0,.84)],.009,'rubber',7,smoothn=5)
def lamp_(p): p.lathe([(.12,0),(.1,.1),(.06,.3),(.045,6.2)],'paint#4b5a55',12); p.tube([(0,0,6.0),(0,-.3,6.5),(0,-1.1,6.6)],.03,'paint#4b5a55',8,smoothn=4); p.box((0,-1.35,6.6),(.26,.6,.1),'paint#4b5a55',.03,3); p.box((0,-1.35,6.545),(.2,.48,.02),'EMIT_ffcf90_8'); p.colbox((0,0,2),(.2,.2,4))
def wood_(p):
    r=random.Random(4); [p.cyl((r.uniform(-.05,.05),-1.1+.24*i+.12*(j%2),.12+.2*j),.115,r.uniform(.8,1.0),'bark',9,'x') for j in range(5) for i in range(10-j%2)]; p.colbox((0,0,.5),(1,2.4,1))
def cart(p):
    P=[(-1.35,1.25),(-1.45,2.5),(1.45,2.5),(1.35,1.25),(.35,.62),(-.35,.62)]
    for i in range(6): a,b=P[i],P[(i+1)%6]; 
    for s in(-1,1): p.box((s*1.40,0,1.88),(.05,4.2,1.28),'paint#7a2c22',.01,1,rot=(0,s*.08,0)); p.box((s*.86,0,.95),(1.2,4.0,.05),'paint#7a2c22',.006,1,rot=(0,-s*.55,0)); [p.box((s*1.46,-1.9+.76*i,1.88),(.06,.06,1.3),'paint#7a2c22',.008,1,rot=(0,s*.08,0)) for i in range(6)]
    for s in(-1,1): p.box((0,s*2.05,1.75),(2.75,.05,1.5),'paint#7a2c22',.01); 
    p.grid(lambda u,v:((u-.5)*2.6,-1.95+3.9*v,2.2+.22*math.sin(pi*u)*math.sin(pi*v)),12,14,'gravel#d8a83a',tile=.35); p.box((0,0,.62),(.4,5.4,.16),'darkmetal',.02); p.box((0,3.4,.55),(.12,1.8,.1),'darkmetal',.01); p.cyl((-1.7,1.7,2.4),.13,3.0,'paint#d8d1bc',14,rot=(-.45,-.3,0)); p.box((0,-.3,.6),(2.3,.16,.16),'darkmetal',.02)
    for s in(-1,1):
        with p.at(s*1.25,-.3,.68,rz=0 if s>0 else pi): wheel(p,.68,.5,.36,'paint#d8d1bc','ag',8,18)
    p.colbox((0,0,1.5),(2.9,4.3,2.1))
for n,f in dict(fueltank=fuelt,watertank=watert,pole=pole,fence=fence,bale=bale,mailbox=mailbox,plough=plough,yardlamp=lamp_,woodpile=wood_,graincart=cart).items(): one(n,f)
place=dict(barn=(0,0),bin=(14,0),windpump=(22,0),fueltank=(28,0),watertank=(32,0),pole=(35,0),fence=(41,0),bale=(46,0),mailbox=(49,0),plough=(53,0),yardlamp=(57,0),woodpile=(60,0),graincart=(65,0))
for o in bpy.data.objects:
    if o.parent is None and o.type=='MESH':
        k_=o.name.replace('COL_','').replace('A_barndoor_l','barn').replace('A_barndoor_r','barn'); 
        if k_ in place: o.location.x+=place[k_][0]
for o in bpy.data.objects:
    if o.name.startswith('COL'): o.hide_render=True
if arg('ao'): bake_ao([o for o in objs if 'barn' not in o.name],12,1.4,0); bake_ao([o for o in objs if 'barndoor' in o.name],12,1.0)
if arg('bake'): bake_lit([objs[0]],[],'barn',1024,(('day',1.0,False),('lamp',0.0,True)),samples=64,world=(.85,.93,1.0))
if arg('shot'):
    bpy.ops.mesh.primitive_plane_add(size=300); bpy.context.object.data.materials.append(mat('dirt')); q=bpy.context.object; render(SCR+'/y1.jpg',(-9,-24,4),(7,0,4.0),26); render(SCR+'/y2.jpg',(46,-24,5),(46,0,3.2),28); bpy.data.objects.remove(q)
for o in bpy.data.objects:
    if o.parent is None and o.type=='MESH':
        k_=o.name.replace('COL_','').replace('A_barndoor_l','barn').replace('A_barndoor_r','barn')
        if k_ in place: o.location.x-=place[k_][0]
export('yard')
