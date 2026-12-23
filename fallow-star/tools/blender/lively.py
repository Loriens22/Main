"""Things that make the rooms of Longacre look used, and the machines in them that move.
Moving parts are nodes A_m_<room>_<name>; custom properties say how (see src/world/machines.ts)."""
from arch import *
MOV=[]
def mov(room,name,origin,parent=None,**k):
    p=Part(f'A_m_{room}_{name}',origin=origin); p.par=parent; p.k=k; MOV.append(p); return p
def finish():
    O=[]
    for p in MOV:
        if p.par is not None: p.parent=p.par.obj
        p.obj=p.build(); O.append(p.obj)
        for k,v in p.k.items(): p.obj[k]=v
    return O
BRASS='PLAIN_a88a4e_.35_1'; WH='PLAIN_e6e1d2_.5_0'; BK='PLAIN_1b1b1a_.6_0'; RED='PLAIN_b0301c_.5_0'
def spun(p,axis,s=1): # local frame whose z is the axis of a wall or ceiling fan
    return {'z':(0,0,0),'x':(0,s*pi/2,0),'y':(-s*pi/2,0,0)}[axis]
def blades(p,n,r0,r1,w,m,pitch=.38,t=.008,rot=(0,0,0)):
    """n twisted, rounded blades in the local xy plane"""
    R=Euler(rot).to_matrix()
    for i in range(n):
        a=2*pi*i/n
        def f(u,v,a=a):
            r=r0+(r1-r0)*v; b=w*(.55+.45*math.sin(min(1,v*1.25)*pi/2))*(1 if v<.93 else math.sqrt(max(0,1-((v-.93)/.07)**2))*.7+.3); q=(u-.5)*b; th=pitch*(1.25-.6*v); x,y,z=r,q*math.cos(th),q*math.sin(th)+.012*math.sin(u*pi)
            return tuple(R@V((x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z)))
        with p.look(lambda q:V(q)+R@V((0,0,99))): p.grid(f,4,8,m)
        with p.look(lambda q:V(q)-R@V((0,0,99))): p.grid(lambda u,v,f=f:tuple(V(f(u,v))-R@V((0,0,t))),4,8,m)
def ceilfan(f,room,name,x,y,z1,drop=.62,r=.68,m='wood'):
    f.lathe([(0,0),(.07,0),(.075,-.02),(.05,-.06),(.014,-.07)],BRASS,16,c=(x,y,z1)); f.cyl((x,y,z1-drop/2),.012,drop,BRASS,10); f.lathe([(.02,.12),(.07,.10),(.10,.06),(.10,.0),(.085,-.025),(.03,-.035),(0,-.035)],BRASS,22,c=(x,y,z1-drop+.03))
    p=mov(room,name,(x,y,z1-drop),anim='spin',ax='z',w=5.2); p.lathe([(0,.02),(.11,.02),(.115,.005),(.11,-.01),(0,-.01)],BRASS,22,c=(0,0,-.012)); blades(p,4,.20,r,.13,m,.24)
    for i in range(4): a=i*pi/2; p.box((math.cos(a)*.16,math.sin(a)*.16,-.004),(.16,.035,.01),BRASS,.003,1,rot=(0,0,a))
def wallfan(f,room,name,c,axis,s,r=.36,w=9.,m='steel'):
    """round extractor in a wall: collar, guard, motor on struts, turning blades; faces `s` along `axis`"""
    rot=spun(f,axis,s); R=Euler(rot).to_matrix(); g=lambda x,y,z:tuple(V(c)+R@V((x,y,z)))
    f.lathe([(r+.09,-.02),(r+.09,.05),(r+.03,.09),(r+.012,.09),(r+.012,-.02)],'paint#4a5350',36,c=c,rot=rot,cap=False); f.cyl(g(0,0,-.012),r+.02,.006,BK,30,rot=rot)
    for i in range(7): f.box(g(0,-r+.05+i*(2*r-.1)/6,.0),(2*math.sqrt(max(.001,r*r-(-r+.05+i*(2*r-.1)/6)**2)),.05,.004),'darkmetal',rot=tuple((R@Euler((.6,0,0)).to_matrix()).to_euler()))
    for k in range(1,5): f.torus(g(0,0,.105-.002*k),r*k/4.2+.01,.004,'steel',30,6,rot=rot)
    for i in range(6): a=i*pi/6; f.tube([g(-math.cos(a)*(r+.02),-math.sin(a)*(r+.02),.098),g(math.cos(a)*(r+.02),math.sin(a)*(r+.02),.098)],.004,'steel',6)
    f.cyl(g(0,0,.085),.05,.05,'darkmetal',16,rot=rot)
    p=mov(room,name,g(0,0,.05),anim='spin',ax=axis,w=w*s); p.cyl((0,0,0),.05,.035,'darkmetal',16,rot=rot); blades(p,5,.04,r-.015,.20*r/.36,m,.55,rot=rot)
def clock(f,room,c,axis,s,r=.2):
    rot=spun(f,axis,s); R=Euler(rot).to_matrix(); up=V((0,0,1)); o=R@V((0,0,1)); side=up.cross(o); g=lambda x,y,z:tuple(V(c)+side*x+up*y+o*z)
    f.lathe([(r+.02,0),(r+.022,.03),(r+.012,.045),(r,.04),(r,.012),(0,.012)],'paint#4a5350',36,c=c,rot=rot); f.cyl(g(0,0,.013),r-.002,.004,WH,36,rot=rot)
    B=M.Identity(3); B.col[0]=side; B.col[1]=up; B.col[2]=o; Q=lambda a:tuple((B@Euler((0,0,a)).to_matrix()).to_euler())
    for i in range(60):
        a=i*pi/30; L=.03 if i%5==0 else .011; f.box(g(math.sin(a)*(r-.012-L/2),math.cos(a)*(r-.012-L/2),.0165),((.008 if i%15==0 else .005) if i%5==0 else .002,L,.002),BK,rot=Q(-a))
    for n,L,w,z,m in(('h',r*.55,.013,.022,BK),('m',r*.82,.008,.026,BK),('s',r*.86,.003,.030,RED)):
        p=mov(room,f'c{n}_'+('%d'%len(MOV)),g(0,0,z),anim='c'+n,ax=axis,s=s); p.box(tuple(up*(L/2-L*.12)),tuple(abs(side[i])*w+abs(up[i])*L*1.0+abs(o[i])*.003 for i in range(3)),m); p.cyl((0,0,0),.010 if n!='s' else .006,.005,m,12,rot=rot)
def stoolr(f,h=.62):
    f.cyl((0,0,h),.17,.05,'ribfab#3f4a48',22,bev=.015); f.cyl((0,0,h-.04),.14,.03,'steel',18); f.torus((0,0,.22),.16,.009,'steel',22,6); [f.tube([(math.cos(a)*.10,math.sin(a)*.10,h-.04),(math.cos(a)*.19,math.sin(a)*.19,.01)],.012,'steel',8) for a in(pi/4+i*pi/2 for i in range(4))]; f.colbox((0,0,h/2),(.30,.30,h+.04))
def gasbottles(f,cols=('2f5a78','7a2f28','8d8f86'),h=1.42,cart=False):
    n=len(cols); W=.27*n
    for i,c in enumerate(cols):
        x=(i-(n-1)/2)*.27; f.lathe([(.10,.0),(.115,.02),(.115,h-.24),(.10,h-.14),(.05,h-.07),(.035,h-.05),(.035,h)],f'PLAIN_{c}_.4_0',18,c=(x,0,.03)); f.cyl((x,0,h+.06),.018,.08,BRASS,10); f.cyl((x,-.03,h+.07),.011,.07,BRASS,8,'y'); f.torus((x,0,h+.115),.03,.007,RED,14,6); f.cyl((x,0,h*.62),.1165,.10,WH,18,cap=False)
    f.box((0,.13,.55),(W+.06,.03,.05),'steel',.006,1); f.box((0,.13,1.05),(W+.06,.03,.05),'steel',.006,1); [f.tube([(-W/2-.02,.12,z),(-W/2-.01,-.122,z),(W/2+.01,-.122,z),(W/2+.02,.12,z)],.006,'steel',6) for z in(.55,1.05)]; f.colbox((0,0,h/2+.03),(W,.26,h+.1))
    f.box((0,.0,.015),(W+.06,.30,.03),'darkmetal',.006,1)
    if cart: [f.cyl((s*(W/2+.05),.15,.11),.11,.04,'rubber',20,'x') for s in(-1,1)]; f.tube([(-W/2,.15,.1),(-W/2,.17,1.2),(-W/2+.05,.24,1.3),(W/2-.05,.24,1.3),(W/2,.17,1.2),(W/2,.15,.1)],.014,'paint#5b6266',8)
def rug(f,w,d,c='6a2f2a',b='c9b57a'):
    f.box((0,0,.005),(w,d,.01),f'cloth#{c}',.004,1)
    for k,(q,t) in enumerate(((.10,.05),(.20,.018))): [f.box((0,s*(d/2-q),.0105),(w-2*q,t,.002),f'cloth#{b}') for s in(-1,1)]; [f.box((s*(w/2-q),0,.0105),(t,d-2*q,.002),f'cloth#{b}') for s in(-1,1)]
    [f.box((-w/2+.03+i*(w-.06)/40,s*(d/2+.02),.004),(.008,.05,.003),f'cloth#{b}') for i in range(41) for s in(-1,1)]
def lowtable(f,w=1.0,d=.52,h=.42,m='wood'):
    f.box((0,0,h-.015),(w,d,.03),m,.008,2,col=True); f.box((0,0,h*.42),(w-.12,d-.1,.02),m,.004,1); [f.box((x*(w/2-.05),y*(d/2-.05),(h-.03)/2),(.045,.045,h-.03),m,.006,1) for x in(-1,1) for y in(-1,1)]
def magazines(f,seed=0):
    r=random.Random(seed)
    for i in range(5): c=r.choice(['b0473a','3f6a8a','d8c9a0','5a6b3a','e4dfd0']); x,y,a=r.uniform(-.3,.3),r.uniform(-.09,.09),r.uniform(-.6,.6); f.box((x,y,.003+i*.0055),(.20,.27,.005),f'cloth#{c}',rot=(0,0,a)); f.box((x,y,.006+i*.0055),(.15,.10,.0006),f'cloth#e9e4d2',rot=(0,0,a))
def cork(f,w=1.5,h=.95,seed=0):
    """notice board on a wall behind it (faces -Y)"""
    r=random.Random(seed); f.box((0,.012,0),(w,.02,h),'cloth#a98a5c'); [f.box((0,.004,s*h/2),(w+.05,.036,.04),'wood',.004,1) for s in(-1,1)]; [f.box((s*w/2,.004,0),(.04,.036,h+.04),'wood',.004,1) for s in(-1,1)]
    for i in range(11):
        c=r.choice(['e9e4d2','e9e4d2','e9e4d2','d9c98a','c9d4d2','d8b0a0']); W,H=r.choice([(.21,.297),(.15,.21),(.10,.15)]); x=-w/2+.16+(i%5)*(w-.32)/4+r.uniform(-.03,.03); z=(.5-(i//5))*h*.36+r.uniform(-.05,.05)-.02; a=r.uniform(-.06,.06)
        def g(u,v,x=x,z=z,W=W,H=H,a=a): q=(u-.5)*W; t=(v-.5)*H; return(x+q*math.cos(a)-t*math.sin(a),-.0015-.010*(1-v)**2-.0004*i,z+q*math.sin(a)+t*math.cos(a))
        with f.look(lambda q:V(q)+V((0,-99,0))): f.grid(g,2,4,f'cloth#{c}')
        [f.box((x+W*.0,-.004-.0004*i-.008*((k)/7)**2,z+H*.32-k*H*.09),(W*(.7 if k%3 else .5),.0008,.004),'PLAIN_55524a_.8_0') for k in range(7)]; f.cyl((x,-.009,z+H*.44),.006,.012,r.choice([RED,'PLAIN_3f6a8a_.4_0','PLAIN_c9a03a_.4_0']),10,'y')
def hardhats(f,n=4):
    f.box((0,.01,0),(n*.32,.02,.12),'wood',.004,1)
    for i in range(n):
        x=(i-(n-1)/2)*.32; c=['d9b23a','e2ddcf','e2ddcf','a5542f','3f6a8a'][i%5]; f.cyl((x,-.05,.0),.008,.10,'steel',8,'y')
        with f.at(x,-.035,.0,rx=1.25): f.lathe([(.125,.0),(.123,.05),(.10,.10),(.06,.132),(0,.142)],f'PLAIN_{c}_.35_0',26,cap=False); f.lathe([(.119,.0),(.115,.05),(.09,.095),(.05,.125),(0,.134)],'PLAIN_2a2926_.8_0',22,cap=False); f.lathe([(.119,0),(.152,-.006),(.155,-.002),(.125,.008)],f'PLAIN_{c}_.35_0',26,cap=False); f.box((0,0,.139),(.03,.2,.012),f'PLAIN_{c}_.35_0',.005,1)
def tapedrive(f,room,i,x,y,z0):
    """tape cabinet facing +y with two reels behind glass"""
    c='cabin#c3bfae'; f.box((x,y,z0+.93),(.72,.62,1.86),c,.012,2,col=True); F=y+.31
    f.box((x,F+.004,z0+1.36),(.62,.012,.74),'PLAIN_24282a_.35_0',.004,1); [f.box((x+s*.32,F+.02,z0+1.36),(.02,.05,.78),'steel',.004,1) for s in(-1,1)]; [f.box((x,F+.02,z0+1.36+s*.38),(.66,.05,.02),'steel',.004,1) for s in(-1,1)]
    f.box((x,F+.010,z0+.88),(.62,.016,.14),'console',.003,1,uvr=(.25*(i%4),.5,.25*(i%4)+.25,.56),face='+y'); f.box((x,F+.006,z0+.46),(.62,.014,.60),c,.006,1); [f.box((x,F+.014,z0+.28+k*.035),(.5,.004,.012),BK) for k in range(6)]
    f.box((x,F+.022,z0+1.10),(.16,.03,.07),'steel',.006,2); [f.cyl((x+s*.13,F+.025,z0+1.14),.018,.03,'steel',14,'y') for s in(-1,1)]
    f.tube([(x-.15,F+.030,z0+1.42),(x-.143,F+.030,z0+1.135),(x+.143,F+.030,z0+1.135),(x+.15,F+.030,z0+1.42)],.0016,'PLAIN_3a2a1e_.3_0',4)
    for s,n in((-1,'a'),(1,'b')):
        rr=.105 if s<0 else .075; p=mov(room,f'reel{i}{n}',(x+s*.155,F+.028,z0+1.52),anim='reel',ax='y',i=i,b=int(s>0)); p.cyl((0,-.004,0),rr,.010,'PLAIN_3a2a1e_.3_0',26,'y'); p.cyl((0,.0,0),.046,.022,'PLAIN_d8d4c4_.4_0',20,'y'); p.torus((0,.004,0),.136,.006,'PLAIN_d8d4c4_.4_0',34,6,'y')
        for k in range(3): a=k*2*pi/3; p.box((math.cos(a)*.09,.006,math.sin(a)*.09),(.10,.003,.045),'PLAIN_d8d4c4_.4_0',.001,1,rot=(0,-a,0)); p.cyl((math.cos(a)*.025,.012,math.sin(a)*.025),.006,.004,BK,8,'y')
        p.cyl((0,.013,0),.012,.01,RED,12,'y')
def lathe_machine(f,room,z=0):
    """engine lathe, 2.1 m, operator on the -Y side"""
    c='paint#5f7466'; [f.box((x,0,.36),(.42,.46,.72),c,.03,3,col=True) for x in(-.78,.72)]; f.box((0,0,.77),(2.1,.52,.06),'darkmetal',.01,2,col=True); [f.box((.18,y,.86),(1.6,.07,.12),'steel',.006,2) for y in(-.12,.12)]; f.colbox((0,0,.9),(2.1,.46,.3))
    f.box((-.80,.02,1.06),(.46,.46,.50),c,.03,3,col=True); [f.cyl((-.95+k*.13,-.222,1.18),.034,.03,'darkmetal',18,'y') for k in range(3)]; [f.box((-.95+k*.13,-.25,1.20),(.012,.05,.05),'steel',.004,1) for k in range(3)]; f.box((-.80,-.215,.98),(.3,.006,.10),'PLAIN_c9c3ae_.5_0'); f.cyl((-.55,0,1.10),.075,.05,'steel',24,'x')
    f.box((.86,0,1.01),(.24,.18,.20),c,.03,3); f.cyl((.68,0,1.10),.035,.16,'steel',16,'x'); f.lathe([(.022,0),(0,.045)],'steel',14,'x',c=(.60,0,1.10),rot=(0,0,pi)); f.torus((1.02,0,1.10),.07,.009,'steel',20,6,'x')
    f.box((.12,0,.95),(.34,.42,.07),'steel',.01,2); f.box((.12,-.05,1.015),(.14,.26,.06),'steel',.008,2); f.box((.10,.0,1.075),(.07,.07,.06),'darkmetal',.005,1); f.box((.05,.05,1.095),(.16,.02,.02),'steel',.002,1); f.box((.12,-.26,.86),(.36,.06,.2),c,.012,2); f.torus((.05,-.305,.88),.06,.008,'steel',20,6,'y'); f.torus((.20,-.21,1.00),.035,.006,'steel',16,6,'y')
    f.box((0,.25,1.12),(2.0,.02,.62),c,.006,1); f.tube([(.7,.24,1.40),(.7,.16,1.72),(.5,.0,1.74)],.012,'darkmetal',8,smoothn=4); f.lathe([(.03,.06),(.075,-.02)],'darkmetal',18,c=(.48,0,1.70),cap=False); f.cyl((.48,0,1.71),.025,.05,'EMIT_ffe2b0_6',12)
    p=mov(room,'chuck',(-.5,0,1.10),anim='lathe',ax='x',w=22.); p.cyl((0,0,0),.105,.07,'steel',30,'x',.008); [p.box((.045,math.cos(a)*.065,math.sin(a)*.065),(.035,.055,.03),'darkmetal',.004,1,rot=(a,0,0)) for a in(0,2*pi/3,4*pi/3)]; p.lathe([(.034,.03),(.034,.42),(.028,.43),(.028,.80),(.02,.82),(.02,1.02)],'steel',24,'x'); return p
def drillpress(f):
    c='paint#5f7466'; f.box((0,0,.04),(.46,.60,.08),c,.02,2); f.cyl((0,.16,.95),.045,1.75,'steel',20); f.box((0,-.04,1.0),(.36,.36,.04),'steel',.006,2); f.box((0,.10,.97),(.12,.18,.10),c,.015,2); f.box((0,-.02,1.72),(.26,.62,.30),c,.05,4); f.cyl((0,-.18,1.50),.032,.20,'steel',18); f.lathe([(.028,0),(.026,-.06),(.012,-.09)],'darkmetal',16,c=(0,-.18,1.40)); f.cyl((0,-.18,1.26),.005,.12,'steel',8); f.colbox((0,0,.95),(.40,.56,1.9))
    for a in(0,2*pi/3,4*pi/3): f.tube([(.13,-.1,1.62),(.17,-.1+math.cos(a)*.16,1.62+math.sin(a)*.16)],.007,'steel',8); f.cyl((.172,-.1+math.cos(a)*.17,1.62+math.sin(a)*.17),.014,.014,BK,10,'x')
def tooltrolley(f):
    c='paint#a5301f'; f.box((0,0,.50),(.72,.46,.74),c,.012,2,col=True); [f.box((0,-.236,.20+i*.115),(.66,.014,.10),c,.005,1) for i in range(6)]; [f.box((0,-.25,.235+i*.115),(.40,.014,.014),'steel',.004,1) for i in range(6)]; [f.cyl((x*.28,y*.16,.065),.06,.035,'rubber',16,'x') for x in(-1,1) for y in(-1,1)]; f.box((0,0,.885),(.74,.48,.03),'rubber',.01,2); f.tube([(.37,-.16,.80),(.43,-.16,.82),(.43,.16,.82),(.37,.16,.80)],.012,'steel',8)
    f.box((-.12,.02,.905),(.26,.03,.012),'steel',.004,1,rot=(0,0,.3)); f.cyl((.15,.05,.915),.012,.22,'PLAIN_a5371f_.4_0',10,'x'); f.cyl((.02,-.10,.91),.006,.24,'steel',8,'x'); f.box((.22,-.10,.93),(.12,.08,.05),'cloth#8a6a4a',.02,2)
def pallet(f,w=1.2,d=1.0):
    [f.box((x*(w/2-.06),0,.05),(.09,d,.09),'planks',.003) for x in(-1,0,1)]; [f.box((0,-d/2+.06+i*(d-.12)/5,.11),(w,.12,.022),'planks',.003) for i in range(6)]; f.colbox((0,0,.06),(w,d,.12))
def coatstand(f):
    f.lathe([(.20,0),(.20,.02),(.05,.05),(.02,.10),(.018,1.72),(.03,1.76),(0,1.80)],'wood',18); f.colbox((0,0,.9),(.22,.22,1.8))
    for i in range(5): a=i*2*pi/5; f.tube([(math.cos(a)*.02,math.sin(a)*.02,1.58),(math.cos(a)*.10,math.sin(a)*.10,1.60),(math.cos(a)*.15,math.sin(a)*.15,1.70)],.009,'wood',8,smoothn=3)
    f.lathe([(.085,.0),(.085,.07),(.075,.10),(.03,.115),(0,.105)],'cloth#4a4438',24,c=(.15,0,1.70)); f.lathe([(.085,.0),(.15,-.005),(.155,.004),(.085,.012)],'cloth#4a4438',26,c=(.15,0,1.70),cap=False); f.torus((.15,0,1.72),.086,.006,BK,24,6)
    def g(u,v):
        a=u*2*pi; k=.10+.075*math.sin(min(1,v*2.6)*pi/2)+.02*v; r=k*(1+.10*math.sin(a*5+v*3)*v); return(-.13+math.cos(a)*r*.75,-.02+math.sin(a)*r,1.60-v*.98)
    with f.look(lambda q:V((q[0]+(q[0]+.13)*99,q[1]+(q[1]+.02)*99,q[2]))): f.grid(g,28,12,'cloth#6d6654',closed_u=True)
def filing(f,n=3,c='paint#6f756e'):
    for i in range(n):
        x=(i-(n-1)/2)*.47; f.box((x,0,.66),(.465,.6,1.32),c,.006,1,col=True); [(f.box((x,-.306,.17+k*.32),(.43,.016,.30),c,.005,1),f.box((x,-.322,.22+k*.32),(.12,.018,.018),'steel',.005,1),f.box((x,-.3155,.26+k*.32),(.08,.003,.035),WH)) for k in range(4)]
def pendulumclock(f,room,x,y,z,rz):
    """tall case clock, back to the wall behind +Y"""
    with f.at(x,y,z,rz=rz):
        f.box((0,0,.16),(.50,.30,.32),'wood',.012,2,col=True); [f.box((s*.19,0,.93),(.03,.24,1.22),'wood',.004,1) for s in(-1,1)]; f.box((0,.11,.93),(.38,.02,1.22),'wood'); f.box((0,0,.33),(.42,.26,.03),'wood',.008,1); f.box((0,0,1.55),(.44,.27,.04),'wood',.008,1); f.box((0,.0,1.77),(.48,.28,.42),'wood',.012,2); f.poly([(-.25,1.98),(.25,1.98),(.14,2.06),(0,2.12),(-.14,2.06)],'wood',.26) if False else [f.box((0,0,1.99+.03*k),(.52-.12*k,.30-.03*k,.03),'wood',.008,1) for k in range(3)]
        f.box((0,-.118,.93),(.33,.006,1.18),'GLASS_x'); f.box((0,-.143,1.77),(.38,.008,.36),BRASS,.003,1); f.colbox((0,0,1.02),(.48,.30,2.05)); T=f.stack[-1].copy(); [f.cyl((s*.10,.02,.95+.2*s),.028,.24,BRASS,16) for s in(-1,1)]; [f.cyl((s*.10,.02,1.32+.1*s),.0018,.5,'steel',5) for s in(-1,1)]
    o=T@V((0,.045,1.50)); p=mov(room,'pend',tuple(o),anim='pend',ax='x' if abs(math.sin(rz))>.5 else 'y')
    p.stack=[M.Rotation(rz,4,'Z')] if hasattr(p,'stack') else p; p.box((0,0,-.36),(.012,.004,.72),'wood'); p.lathe([(0,-.010),(.07,-.008),(.085,0),(.07,.008),(0,.010)],BRASS,28,'y',c=(0,0,-.74)); return T@V((0,-.148,1.77))
def ringmodel(room,c,R=.25):
    """the Perennial in brass and enamel, turning under glass"""
    p=mov(room,'ring',c,anim='spin',ax='z',w=.35); p.torus((0,0,0),R,.010,'PLAIN_c9ccc6_.35_0',72,10); p.torus((0,0,.012),R-.008,.004,BRASS,60,6)
    for i in range(12): a=i*pi/6; p.box((math.cos(a)*R,math.sin(a)*R,0),(.040,.085,.046),'PLAIN_d8d4c4_.35_0',.008,2,rot=(0,0,a)); p.box((math.cos(a)*(R+.021),math.sin(a)*(R+.021),0),(.003,.06,.03),'PLAIN_2b2f33_.3_0',rot=(0,0,a))
    for a in(0,pi): p.cyl((math.cos(a)*R/2,math.sin(a)*R/2,0),.009,R-.05,'PLAIN_c9ccc6_.35_0',12,rot=(0,pi/2,a))
    p.lathe([(0,-.17),(.02,-.17),(.028,-.14),(.028,-.05),(.045,-.04),(.045,.05),(.026,.07),(.026,.14),(0,.15)],'PLAIN_d8d4c4_.35_0',24); [p.box((math.cos(a)*.052,math.sin(a)*.052,0),(.03,.05,.02),'PLAIN_8a8f90_.35_0',.004,1,rot=(0,0,a)) for a in(pi/2,3*pi/2)]
def helmetrack(f):
    """shelves with spare helmets, gloves and boots, back to the wall behind +Y"""
    for z in(1.10,1.62): f.box((0,0,z),(2.0,.40,.03),'cabin#8c9087',.006,1,col=True); f.box((0,-.20,z+.02),(2.0,.012,.05),'steel',.004,1)
    [f.box((x,.17,.92),(.05,.06,1.84),'steel',.006,1) for x in(-.96,0,.96)]; f.box((0,0,.16),(2.0,.40,.03),'cabin#8c9087',.006,1,col=True)
    for z,q in((1.115,(-.72,-.24,.24,.72)),(1.635,(-.48,.0,.48))):
        for i,x in enumerate(q):
            with f.at(x,-.01,z+.002,rz=.12*math.sin(i*3+z)): f.lathe([(.125,0),(.135,.01),(.135,.035),(.12,.045)],'steel',28); f.lathe([(.12,.04),(.155,.10),(.165,.17),(.155,.24),(.12,.30),(.06,.335),(0,.345)],'PLAIN_e6e4dc_.35_0',30,cap=False); f.lathe([(.158,.10),(.169,.17),(.158,.235),(.128,.285)],'PLAIN_b8862e_.12_1',18,cap=False,a0=-pi/2-.95,a1=-pi/2+.95); f.box((0,-.1,.31),(.09,.02,.02),'PLAIN_2b2f33_.4_0',.004,1)
    for i,x in enumerate((-.75,-.45,-.15,.15,.45,.75)):
        for s in(-1,1): f.lathe([(.05,.10),(.055,.18),(.058,.27),(.05,.28)],'canvas#d8d4c8',14,c=(x+s*.065,.04,.175)); f.box((x+s*.065,-.03,.225),(.10,.25,.09),'canvas#d8d4c8',.035,4); f.box((x+s*.065,-.03,.186),(.108,.265,.024),'rubber',.008,2)
def bottlecart(f):
    f.box((0,0,.12),(1.1,.5,.05),'paint#5b6266',.01,2); [f.cyl((x*.42,y*.19,.055),.055,.035,'rubber',16,'x') for x in(-1,1) for y in(-1,1)]; f.colbox((0,0,.55),(1.05,.5,1.1)); [f.box((0,s*.23,.62),(1.08,.02,.04),'steel',.005,1) for s in(-1,1)]; [f.box((s*.53,0,.62),(.02,.48,.04),'steel',.005,1) for s in(-1,1)]; [f.box((x*.53,y*.23,.42),(.03,.03,.60),'steel',.005,1) for x in(-1,1) for y in(-1,1)]
    for i in range(4):
        for j in range(2): x,y=-.36+i*.24,-.11+j*.22; f.lathe([(.07,0),(.088,.02),(.088,.62),(.07,.70),(.03,.74),(.03,.78)],'PLAIN_d9d6cc_.35_0' if (i+j)%3 else 'PLAIN_3f6a8a_.35_0',18,c=(x,y,.145)); f.cyl((x,y,.95),.022,.05,BRASS,12)
    f.tube([(-.55,-.2,.6),(-.62,-.2,1.0),(-.62,.2,1.0),(-.55,.2,.6)],.013,'steel',8,smoothn=3)
def centrifuge(f,room,x,y,z):
    f.lathe([(.20,0),(.215,.02),(.215,.17),(.20,.20),(.175,.205),(.170,.19),(.165,.08),(0,.08)],'cabin#d8d4c4',34,c=(x,y,z)); f.lathe([(.172,.0),(.17,.03),(.10,.055),(0,.06)],'GLASS_x',28,c=(x,y,z+.205)); f.box((x,y+.215,z+.09),(.16,.03,.09),'darkmetal',.006,1); [f.cyl((x-.05+k*.05,y+.234,z+.09),.012,.012,'steel',12,'y') for k in range(3)]
    p=mov(room,'rotor',(x,y,z+.11),anim='centri',ax='z',w=70.); p.lathe([(.03,.05),(.05,.03),(.13,.0),(.13,-.01),(0,-.01)],'steel',28); [(p.cyl((math.cos(a)*.115,math.sin(a)*.115,.018),.017,.09,'PLAIN_d8d4c4_.3_0',12,rot=(0,.6,a)),p.cyl((math.cos(a)*.09,math.sin(a)*.09,.058),.018,.012,[RED,'PLAIN_3f6a8a_.4_0'][k%2],12,rot=(0,.6,a))) for k,a in enumerate(i*pi/4 for i in range(8))]
def shaker(f,room,x,y,z):
    f.box((x,y,z+.05),(.42,.30,.10),'cabin#c3beac',.015,2); f.box((x,y+.153,z+.055),(.16,.006,.05),'SCR_lab',0,uvr=(0,0,1,1),face='+y')
    p=mov(room,'shake',(x,y,z+.115),anim='shake',r=.011); p.box((0,0,0),(.40,.28,.014),'steel',.004,1); [p.box((0,s*.137,.018),(.40,.006,.03),'steel') for s in(-1,1)]
    for i,(q,w) in enumerate(((-.13,-.065),(.0,-.065),(.13,-.065),(-.13,.065),(.0,.065),(.13,.065))): p.lathe([(.045,0),(.05,.008),(.018,.085),(.016,.12),(.02,.125)],'GLASS_x',16,c=(q,w,.009),cap=False); p.lathe([(0,.004),(.046,.008),(.033,.045),(0,.045)],f"PLAIN_{['7a8f3a','a55a2a','2f5266','d8c06a','8a3b4a','5a8f7a'][i]}_.15_0",16,c=(q,w,.009))
def railcam(f,room,a0,a1,c,z1,z,ax='x'):
    """inspection camera that rides a ceiling rail over the plants; rail along ax at the other coordinate c"""
    P=(lambda a,b,h:(a,b,h)) if ax=='x' else (lambda a,b,h:(b,a,h)); o='y' if ax=='x' else 'x'; m=(a0+a1)/2
    f.box(P(m,c,z),P(a1-a0,.05,.07),'cabin#c3beac',.008,1); f.box(P(m,c,z-.04),P(a1-a0,.09,.012),'steel'); n=max(2,round((a1-a0)/3.4)+1); [f.cyl(P(a0+.2+i*(a1-a0-.4)/(n-1),c,(z+z1)/2),.010,z1-z,'steel',8) for i in range(n)]; [f.box(P(x,c,z),P(.03,.12,.14),'darkmetal',.005,1) for x in(a0,a1)]
    p=mov(room,'cam',P(m,c,z-.05),anim='rail',ax=ax,r=(a1-a0)/2-.35); p.box((0,0,-.045),P(.34,.16,.08),'cabin#d8d4c4',.02,3); [p.cyl(P(s*.11,t*.05,.012),.018,.02,'rubber',12,o) for s in(-1,1) for t in(-1,1)]; p.cyl((0,0,-.16),.018,.16,'steel',12); p.box(P(-.12,.082,-.045),P(.02,.004,.02),'EMIT_ff3a1a_6')
    e=mov(room,'eye',(0,0,-.28),parent=p,anim='eye'); e.lathe([(0,-.09),(.05,-.078),(.082,-.04),(.09,.0),(.08,.04),(.03,.07),(0,.07)],'cabin#d8d4c4',24); e.cyl((0,-.085,-.02),.034,.05,BK,20,'y'); e.cyl((0,-.112,-.02),.024,.006,'GLASS_dark',18,'y'); [e.cyl((s*.052,-.066,-.005),.012,.012,'EMIT_f4f6ff_9',12,'y') for s in(-1,1)]
def crane(room,x0,x1,y,z):
    """trolley hoist under the yellow beam; the load is a turbopump casing in a sling"""
    c=mov(room,'crab',(x1,y,z),anim='crab',r=x1-x0); c.box((0,0,-.18),(.62,.42,.22),'paint#c7a02c',.03,3); c.cyl((0,.30,-.16),.10,.26,'darkmetal',20,'y'); [c.box((s*.2,t*.15,-.0),(.10,.02,.18),'darkmetal',.004,1) for s in(-1,1) for t in(-1,1)]; [c.cyl((s*.2,t*.115,.06),.05,.03,'steel',18,'y') for s in(-1,1) for t in(-1,1)]; c.box((0,-.215,-.18),(.3,.006,.10),'PLAIN_1c1b19_.6_0'); [c.box((-.10+k*.07,-.219,-.18),(.03,.003,.10),'PLAIN_c08a2a_.6_0',rot=(0,.5,0)) for k in range(4)]
    r=mov(room,'rope',(0,0,-.29),parent=c,anim='rope'); [r.cyl((s*.035,0,-.5),.006,1.0,'steel',8) for s in(-1,1)]
    h=mov(room,'hook',(0,0,-1.29),parent=c,anim='hook'); h.box((0,0,.0),(.16,.12,.20),'paint#c7a02c',.03,3); h.cyl((0,0,.04),.05,.14,'steel',20,'y'); h.tube([(0,0,-.10),(0,0,-.17),(.045,0,-.21),(.05,0,-.26),(.01,0,-.295),(-.035,0,-.275),(-.045,0,-.24)],.014,'steel',10,smoothn=4)
    [h.tube([(.005,0,-.275),(s*.22,t*.12,-.60)],.007,'PLAIN_c9812a_.6_0',6) for s in(-1,1) for t in(-1,1)]
    h.lathe([(.10,-.34),(.17,-.32),(.17,-.28),(.24,-.26),(.28,-.16),(.28,.06),(.23,.14),(.17,.16),(.17,.20),(.21,.20),(.21,.24),(.09,.24),(.09,.32),(0,.32)],'steel',34,'x',c=(0,0,-.72)); [h.cyl((.222,math.cos(a)*.19,-.72+math.sin(a)*.19),.011,.03,'darkmetal',8,'x') for a in(i*pi/6 for i in range(12))]; h.tube([(-.05,.0,-.98),(-.05,-.20,-1.02),(.12,-.32,-.86),(.16,-.30,-.70)],.05,'darkmetal',12,smoothn=5); h.torus((-.12,0,-.72),.283,.012,'darkmetal',34,8,'x')
def ribbons(f,room,i,x,y,z):
    """grille in the duct with paper strips that show the air is moving"""
    f.box((x,y,z),(.36,.5,.03),'steel',.006,1); [f.box((x,y-.2+k*.05,z-.018),(.30,.012,.012),'darkmetal') for k in range(9)]
    for k in range(3):
        p=mov(room,f'rib{i}{k}',(x-.09+k*.09,y-.05+.05*k,z-.02),anim='flutter',i=i*3+k); c=['PLAIN_c0482e_.7_0','PLAIN_e2ddcf_.7_0','PLAIN_c0482e_.7_0'][k]
        def g(u,v,k=k): return((u-.5)*.018,.03*math.sin(v*4+k)*v,-.30*v)
        with p.look(lambda q:V(q)-V((0,99,0))): p.grid(g,1,10,c)
        with p.look(lambda q:V(q)+V((0,99,0))): p.grid(lambda u,v,g=g:(g(u,v)[0],g(u,v)[1]+.0012,g(u,v)[2]),1,10,c)
def beacon(f,room,name,x,y,z):
    f.cyl((x,y,z),.075,.04,'darkmetal',24); f.lathe([(.062,0),(.062,.09),(.045,.125),(0,.135)],'GLASS_x',24,c=(x,y,z+.02),cap=False)
    p=mov(room,name,(x,y,z+.07),anim='beacon',ax='z',w=6.5); p.cyl((0,0,0),.014,.06,'EMIT_ffa030_7',10)
    with p.look(lambda q:V(q)+V((99,0,0))): p.grid(lambda u,v:(-.034+.030*(2*abs(u-.5))**2,(u-.5)*.076,(v-.5)*.08),8,1,'EMIT_ff9020_2')
    with p.look(lambda q:V(q)-V((99,0,0))): p.grid(lambda u,v:(-.036+.030*(2*abs(u-.5))**2,(u-.5)*.076,(v-.5)*.08),8,1,BK)
def coffeeurn(f):
    f.lathe([(.12,0),(.13,.02),(.13,.05),(.115,.07),(.115,.40),(.12,.41),(.12,.43),(.09,.47),(.02,.49),(.02,.52),(0,.52)],'steel',28); f.cyl((0,-.13,.13),.012,.06,'steel',10,'y'); f.cyl((0,-.155,.115),.010,.04,'steel',10); f.box((0,-.155,.155),(.012,.012,.05),BK,.003,1); [f.tube([(s*.115,0,.34),(s*.155,0,.34),(s*.155,0,.24),(s*.115,0,.24)],.008,BK,8) for s in(-1,1)]; f.cyl((.0,-.117,.30),.022,.01,WH,16,'y')
def bin_(f,c='5b6266'): f.lathe([(.13,0),(.17,.42),(.175,.42),(.175,.435),(.165,.435),(.125,.02),(0,.02)],f'PLAIN_{c}_.5_0',22); f.colbox((0,0,.21),(.28,.28,.42))
def stripes(f,x0,x1,y,z,w=.12,ax='x'):
    n=max(1,round((x1-x0)/.24)); q=(x1-x0)/n
    f.box(((x0+x1)/2,y,z+.0015) if ax=='x' else (y,(x0+x1)/2,z+.0015),(x1-x0,w,.003) if ax=='x' else (w,x1-x0,.003),'PLAIN_c9a22c_.7_0'); [f.box((x0+q*(i+.5),y,z+.002) if ax=='x' else (y,x0+q*(i+.5),z+.002),(q*.45,w-.004,.003) if ax=='x' else (w-.004,q*.45,.003),'PLAIN_1c1b19_.7_0') for i in range(n)]
def globe(f,room,c,R=.42):
    """floor globe: the ball itself is painted by the game"""
    x,y,z=c; f.lathe([(.5,0),(.5,.03),(.06,.06),(.05,z*.0+.80),(.1,.85)],'wood',24,c=(x,y,0+c[2]-1.3)); f.torus(c,R+.05,.014,BRASS,40,8,'y',a0=-pi/2-.1,a1=pi/2+.1) if False else f.torus(c,R+.05,.014,BRASS,40,8,'y')
    f.torus(c,R+.05,.018,'wood',40,8); [f.cyl(tuple(V(c)+V((0,0,s*(R+.035))) ),.012,.05,BRASS,10) for s in(-1,1)]; mov(room,'globe',c,anim='globe',ax='z',r=R).lathe([(.012,-R-.02),(.012,R+.02)],BRASS,8)
