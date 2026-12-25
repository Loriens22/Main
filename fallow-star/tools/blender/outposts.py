"""Expedition outposts. tarn / rime / loam / aero / rocks. Outer door sits at y=0 facing -Y, ground or deck at z=0."""
from lively import *
from craftlib import handrail,strut,dockring,atlas
reset(); K=[a for a in sys.argv[1:] if a in('tarn','rime','loam','aero','rocks')][0]; R_=random.Random(K); DK='hull#45423d'; X=Part('EXT'); GL=Part('GLASS_dark_o')
SK={'tarn':'hull#b9b7a8','rime':'hull#cfd6d8','loam':'hull#d9cdb4','aero':'hull#d5cfbe','rocks':''}[K]; AC={'tarn':'hull#a7632c','rime':'hull#8a3f2a','loam':'hull#5f7460','aero':'hull#b46f2c','rocks':''}[K]
ST3=dict(ST,wall={'tarn':'cabin#c3c4b8','rime':'cabin#c9d0d0','loam':'cabin#d8cdb4','aero':'cabin#cfc8b6'}.get(K,'cabin'),dado='cabin#7c827a',stripe={'tarn':'paint#a7632c','rime':'paint#8a3f2a','loam':'paint#5f7460','aero':'paint#b46f2c'}.get(K,'paint'),sill='steel',floor='rubberfloor',ceil='ribfab#b9b3a2',beam='cabin#a7a18d')
def skin(x0,x1,y0,y1,z1,doors=(),win=(),z0=-.45,ch=.75,seed=0):
    """exterior pressure shell around a room: chamfered box with ribs, vents, plumbing. doors: ('y-',cx,w,h); win: (side,c,z,w,h)"""
    x0-=.32;x1+=.32;y0-=.32;y1+=.32;z1+=.60; r=random.Random(seed+7); W,D=x1-x0,y1-y0
    for s,ax,pos,a0,a1 in(('y-','y',y0,x0,x1),('y+','y',y1,x0,x1),('x-','x',x0,y0,y1),('x+','x',x1,y0,y1)):
        op=[(c,w,-.02 if z0<0 else z0,h) for q,c,w,h in doors if q==s]+[(c,w,z,z+h) for q,c,z,w,h in win if q==s]; wallrect(X,ax,pos,a0+ch*.27,a1-ch*.27,z0,z1-ch,op,SK,.12,None)
        for q,c,z,w,h in win:
            if q==s: C=(c,pos,z+h/2) if ax=='y' else (pos,c,z+h/2); GL.box(C,(w,.03,h) if ax=='y' else (.03,w,h),'GLASS_dark'); [X.box((c+k*(w/2+.05),pos,z+h/2) if ax=='y' else (pos,c+k*(w/2+.05),z+h/2),(.1,.26,h+.2) if ax=='y' else (.26,.1,h+.2),DK,.02,2) for k in(-1,1)]; [X.box((c,pos,z+h/2+k*(h/2+.05)) if ax=='y' else (pos,c,z+h/2+k*(h/2+.05)),(w+.2,.26,.1) if ax=='y' else (.26,w+.2,.1),DK,.02,2) for k in(-1,1)]
    k=ch*.27; ring=lambda i,z:[(x0+i,y0+k+i,z),(x0+k+i,y0+i,z),(x1-k-i,y0+i,z),(x1-i,y0+k+i,z),(x1-i,y1-k-i,z),(x1-k-i,y1-i,z),(x0+k+i,y1-i,z),(x0+i,y1-k-i,z)]
    a,b=ring(0,z1-ch),ring(ch*.9,z1); lo=ring(0,z0)
    def q4(p,q,r_,s_,m): X.grid(lambda u,v:tuple((V(p)*(1-u)+V(q)*u)*(1-v)+(V(s_)*(1-u)+V(r_)*u)*v),max(1,int((V(q)-V(p)).length/1.5)),1,m,smooth=False); X.grid(lambda u,v:tuple((V(p)*(1-u)+V(q)*u)*(1-v)+(V(s_)*(1-u)+V(r_)*u)*v),max(1,int((V(q)-V(p)).length/1.5)),1,m,smooth=False,flip=True)
    for i in range(8): j=(i+1)%8; q4(a[i],a[j],b[j],b[i],AC if i%4==1 else SK); (q4(lo[i],lo[j],a[j],a[i],DK) if i%2==0 else None)
    with X.look(((x0+x1)/2,(y0+y1)/2,z1+60)): X.grid(lambda u,v:(x0+ch*.9+(W-ch*1.8)*u,y0+ch*.9+(D-ch*1.8)*v,z1),int(W/1.5)+1,int(D/1.5)+1,SK,smooth=False)
    n=max(2,int(W/2.4))
    for i in range(n+1): x=x0+.5+(W-1.0)*i/n; X.tube([(x,y0+ch*.9,z1+.02),(x,y1-ch*.9,z1+.02)],.05,DK,6); [X.tube([(x,y,z1-ch),(x,y+(ch*.9 if y==y0 else -ch*.9),z1)],.05,DK,6) for y in(y0,y1)]
    for i in range(int(W*D/14)): 
        x,y=r.uniform(x0+1.4,x1-1.4),r.uniform(y0+1.4,y1-1.4); w=r.choice((.5,.9,1.3)); X.box((x,y,z1+.14),(w,r.choice((.5,.8)),.28),r.choice([DK,SK,'hull#8c8574']),.04,2); (X.cyl((x,y,z1+.45),.10,.5,'steel',14) if r.random()<.5 else X.box((x,y,z1+.29),(w*.7,.35,.03),'grate'))
    X.tube([(x0-.06,y0+.6,z1-ch-.2),(x0-.06,y1-.6,z1-ch-.2)],.06,'PLAIN_b0713a_.32_1',8); X.tube([(x1+.06,y0+.6,z0+.7),(x1+.06,y1-.6,z0+.7)],.08,'paint#8f9a90',8)
    for y in(y0+.9,y1-.9):
        for x in(x0+.9,x1-.9): X.cyl((x,y,z0-1.4),.16,2.8,'steel',14); X.lathe([(0,0),(.42,0),(.42,.06),(.16,.14)],DK,18,c=(x,y,z0-.15))
def odoor(n,x,y,z=0,w=1.2,h=2.15): p=sdoor(n,'y',y,x,z,w,h,'hull#a49c88',2.6,True,ST3['stripe']); return p
def flood(x,y,h=4.2,to=(0,0)): X.cyl((x,y,h/2-.3),.06,h+.6,'steel',12); a=math.atan2(to[1]-y,to[0]-x); X.box((x+math.cos(a)*.18,y+math.sin(a)*.18,h),(.14,.5,.26),DK,.03,2,rot=(0,.45,a)); X.box((x+math.cos(a)*.26,y+math.sin(a)*.26,h-.035),(.02,.42,.18),'EMIT_fff2d8_9',rot=(0,.45,a))
def mast(x,y,h=11): truss_(x,y,h); X.lathe([(.05,0),(.5,.10),(1.0,.36),(1.35,.70),(1.3,.70),(.97,.40),(.48,.14),(0,.07)],'hull#d9d4c6',34,c=(x,y,h-1.4),cap=False); X.tube([(x,y,h-.8),(x,y,h+1.8)],.03,'steel',6); X.box((x,y,h+1.85),(.09,.09,.09),'EMIT_ff3a1a_9')
def truss_(x,y,h):
    C=[(x+.42*math.cos(a),y+.42*math.sin(a)) for a in(0,2*pi/3,4*pi/3)]; [X.tube([(*c,-.5),(*c,h)],.035,'paint#c9c3b1',6) for c in C]; n=int(h/.8)
    for i in range(n): z=i*h/n; [X.tube([(*C[k],z),(*C[(k+1)%3],z+h/n)],.02,'paint#c9c3b1',5) for k in range(3)]; [X.tube([(*C[k],z),(*C[(k+1)%3],z)],.02,'paint#c9c3b1',5) for k in range(3)]
    X.colbox((x,y,h/2),(.8,.8,h))
def solar_(x,y,a=0,n=3):
    with X.at(x,y,0,rz=a): X.tube([(-n*1.1,0,1.5),(n*1.1,0,1.5)],.06,'steel',8); [X.tube([(q*n*.8,0,-.4),(q*n*.8,0,1.5)],.06,'steel',8) for q in(-1,1)]; [X.box((-n*1.1+1.1+i*2.2,0,1.55),(2.1,2.6,.05),'solar',.01,1,rot=(.55,0,0)) for i in range(n)]
def tank_(x,y,a=0,m='foil'):
    with X.at(x,y,0,rz=a): X.lathe([(0,-1.5),(.5,-1.42),(.78,-1.1),(.8,0),(.78,1.1),(.5,1.42),(0,1.5)],m,30,'x',c=(0,0,1.15)); [X.torus((q,0,1.15),.82,.04,DK,30,6,'x') for q in(-.8,.8)]; [X.box((q,0,.2),(.2,1.3,.7),'steel',.02,2) for q in(-.8,.8)]; X.colbox((0,0,1),(3,1.6,2))
def slab(x,y,r,m):
    with X.look((x,y,60)): X.lathe([(0,.03),(r*.5,.03),(r,.03),(r+.25,-.02),(r+.3,-1.6)],m,56,c=(x,y,0),cap=False)
def band(x,y,r,w,m):
    with X.look((x,y,60)): X.lathe([(r,.036),(r+w,.036)],m,56,c=(x,y,0),cap=False)
def pad(x,y,r=11): slab(x,y,r,'grate' if K=='aero' else 'concrete#9a958a'); band(x,y,r-1.0,.25,'paint#c7a02c'); band(x,y,r*.35,.22,'paint#d8d2c2'); [X.box((x+(r-.35)*math.cos(a),y+(r-.35)*math.sin(a),.08),(.18,.18,.12),'EMIT_ffc65a_9',.03,2) for a in[i*pi/6 for i in range(12)]]; empty('P_pad',(x,y,.03))
def lab_bench(f,x,y,z,rz,seed=0,w=2.6):
    with f.at(x,y,z,rz=rz):
        f.box((0,0,.88),(w,.75,.05),'PLAIN_2b2f2e_.25_0',.012,2,col=True); f.box((0,.08,.43),(w-.1,.55,.84),'cabin#a7a18d',.01,2)
        with f.at(-w*.3,0,.905): f.box((0,.1,.18),(.5,.42,.36),'cabin#c3beac',.025,3); f.box((-.06,-.115,.2),(.26,.006,.18),'SCR_lab',0,uvr=(0,0,1,1))
        with f.at(w*.28,.02,.905): f.cyl((0,.08,.14),.15,.28,'cabin#c3beac',24,'z',.03); f.cyl((0,.08,.29),.12,.03,'darkmetal',20)
        for i in range(7): f.lathe([(.028,0),(.045,.01),(.045,.10),(.018,.14),(.018,.19)],'GLASS_x',12,c=(-.12+i*.09,-.2+.07*(i%2),.905))
        with f.at(0,.1,.905): papers(f,seed)
def bunkbed(f,x,y,z,rz,c='canvas#7d8b91'):
    with f.at(x,y,z,rz=rz):
        for h in(.42,1.45): f.box((0,0,h),(2.05,.9,.08),'cabin#a7a18d',.02,2,col=h<1); f.box((0,0,h+.11),(1.95,.82,.16),'canvas#d8d2c2',.05,3); f.box((.2,0,h+.17),(1.45,.86,.09),c,.04,3); f.box((-.75,0,h+.24),(.36,.6,.12),'canvas#efeade',.05,4)
        [f.box((q*1.02,w*.42,1.0),(.05,.05,2.0),'steel',.01,2) for q in(-1,1) for w in(-1,1)]
def common_lock(z=0):
    p,f=room('lock',-1.35,1.35,.05,2.9,z,2.7,[('y-',0,1.2,2.15),('y+',0,1.2,2.15)],ST3,1.4,(1,1),40,tray=False,ll=1.2)
    for i in range(2): 
        with f.at(1.12,1.0+i*.9,z): f.box((0,0,1.1),(.3,.75,2.1),'cabin#8c9087',.02,2); f.box((-.16,0,1.9),(.02,.6,.05),'EMIT_f4f6ff_4')
    with f.at(-1.15,1.5,z): bench(f)
    with f.at(-1.24,.75,z+1.3): extinguisher(f)
    f.box((-.95,2.86,1.45+z),(.26,.03,.34),'SCR_airlock',0,uvr=(0,0,1,1),face='-y'); odoor('outer',0,-.12,z); odoor('inner',0,2.97,z)
def bench(f): f.box((0,0,.44),(.36,1.3,.05),'cabin#a7a18d',.01,2,col=True); [f.box((0,s*.5,.21),(.3,.05,.42),'steel',.01,2) for s in(-1,1)]
def hall(x0,x1,y0,y1,h,doors,g=(3,2),e=50): return room('main',x0,x1,y0,y1,0,h,[('y-',0,1.2,2.15)]+doors,ST3,2.4,g,e)
if K!='rocks' and K!='aero': common_lock()
if K=='tarn':
    p,f=hall(-5,5,3.05,10.2,3.0,[('x-',7,1.2,2.15),('x+',7,1.2,2.15)]); empty('P_main',(0,5.0,0)); empty('P_npc',(-3.4,8.8,0)); empty('P_console',(0,8.7,0))
    with f.at(0,9.7,0): consoledesk(f,2.6,('SCR_o_a','SCR_o_b','SCR_o_c'),5)
    with f.at(.2,8.5,0,rz=2.6): officechair(f)
    with f.at(-3.2,4.6,0): table(f,1.8,.95,.75); [chairat(f,x,y,r) for x,y,r in()] if 0 else None
    with f.at(-3.9,5.4,0,rz=.4): chair(f)
    with f.at(-2.1,5.6,0,rz=2.2),f.at(0,0,.30,rx=-pi/2): chair(f) # on its back since they left
    for x,y in((3.9,3.5),(4.5,3.6),(4.3,4.4)): 
        with f.at(x,y,0,rz=x): crate(f,.7,.55,.5,'cabin#b9772f')
    with f.at(4.6,9.7,0,rz=pi/2*0): rack(f,.6,2,.75,4)
    with f.at(3.9,9.7,0): rack(f,.6,2,.75,8)
    r=R_; [f.poly([(0,0),(.21,0),(.21,.29),(0,.29)],'PLAIN_e6e0ce_.8_0',.001,'z') if 0 else f.box((r.uniform(-4,3),r.uniform(3.6,9),.004),(.21,.29,.002),'PLAIN_e6e0ce_.8_0',rot=(0,0,r.random()*6)) for _ in range(16)]
    p,f=room('lab',-10,-5.15,4.4,9.8,0,2.8,[('x+',7,1.2,2.15)],ST3,2.4,(2,2),42); lab_bench(f,-8,9.35,0,0,1); lab_bench(f,-9.55,6.6,0,pi/2,2); empty('P_lab',(-7.4,7.2,0))
    with f.at(-6.6,4.8,0,rz=pi): locker(f,4)
    with f.at(-8.9,4.8,0,rz=pi): shelf(f,1.4,2,.35,5,'jars',seed=5)
    p,f=room('quarters',5.15,10,4.4,9.8,0,2.8,[('x-',7,1.2,2.15)],ST3,2.4,(2,2),36); bunkbed(f,8.7,9.2,0,0); bunkbed(f,9.5,6.4,0,pi/2,'canvas#8a4a30'); empty('P_quarters',(7.2,7,0)); empty('P_hide',(6.0,9.3,0))
    with f.at(6.6,4.75,0,rz=pi): counter(f,1.8,True,True,'paint#7f8f7e')
    skin(-1.35,1.35,.05,3.2,2.7,[('y-',0,1.2,2.15)],seed=1); skin(-5,5,3.05,10.2,3.0,[('y-',0,1.6,2.2)],[('y+',-3.2,1.0,1.4,.9),('y+',3.2,1.0,1.2,.9)] if 0 else [],seed=2); skin(-10,-5.15,4.4,9.8,2.8,[('x+',7,1.6,2.2)],seed=3); skin(5.15,10,4.4,9.8,2.8,[('x-',7,1.6,2.2)],seed=4)
    for a in range(9): b=pi*.15+a*pi*.2; X.tube([(11.6*math.cos(b),6.8+8.6*math.sin(b),-2),(9*math.cos(b),6.8+6.4*math.sin(b),3.1)],.07,'steel',8) if math.sin(b)>-.4 else None # storm guys
    for i in range(7): X.box((-10+i*3.33,11.3,1.0),(3.1,.18,2.6),'hull#8c8574',.04,2,rot=(-.18,0,0)) # wave wall
    X.colbox((0,11.3,1.0),(24,.4,2.6)); railing(X,[(-13,-1.5,0),(-13,11,0)]); railing(X,[(13,-1.5,0),(13,11,0)]); mast(-12,3,13); tank_(11.8,3.2,pi/2); tank_(11.8,-.2,pi/2); [flood(x,y,4.2,(0,-10)) for x,y in((-6,1.5),(6,1.5))]; pad(0,-16,12); X.box((0,-2.2,.02),(2.4,4.2,.05),'grate',.01)
if K=='rime':
    p,f=hall(-6,4.6,3.05,9.4,3.0,[('x-',6.4,1.2,2.15),('x+',6.4,1.2,2.15),('y+',-3.0,1.2,2.15)]); empty('P_main',(-.5,5.2,0)); empty('P_npc',(2.4,7.6,0)); empty('P_console',(1.4,8.0,0))
    with f.at(1.4,8.95,0): consoledesk(f,2.6,('SCR_o_a','SCR_o_b','SCR_o_c'),15)
    with f.at(1.4,7.8,0,rz=pi): officechair(f)
    with f.at(-4.2,4.2,0): table(f,1.8,.9,.75)
    for x in(-4.7,-3.7):
        with f.at(x,5.0,0,rz=0): chair(f)
    with f.at(-4.4,4.2,.76): mug(f)
    with f.at(-3.9,4.3,.76): papers(f,5)
    with f.at(3.9,3.5,0,rz=pi): rack(f,.6,2,.75,24)
    with f.at(3.2,3.5,0,rz=pi): rack(f,.6,2,.75,28)
    p,f=room('power',4.75,9.6,3.8,9.0,0,2.8,[('x-',6.4,1.2,2.15)],ST3,2.4,(2,2),30); empty('P_power',(6.6,6.2,0)); empty('P_cell',(7.6,7.9,0))
    for i in range(3): f.cyl((6.0+i*1.3,8.4,.75),.42,1.3,'paint#6b4a34',26,'z',.05,col=True); f.torus((6.0+i*1.3,8.4,1.1),.44,.03,'steel',26,6); f.box((6.0+i*1.3,7.97,.9),(.24,.03,.18),'SCR_gauge',0,uvr=(0,0,1,1),face='-y')
    with f.at(8.6,4.3,0,rz=pi): locker(f,3,2,'paint#8a3f2a')
    f.box((9.3,6.4,1.1),(.5,1.8,2.1),'cabin#6f736a',.03,3,col=True); f.box((9.03,6.4,1.4),(.02,1.0,.6),'SCR_breaker',0,uvr=(0,0,1,1),face='-x')
    p,f=room('quarters',-11,-6.15,3.8,9.0,0,2.8,[('x+',6.4,1.2,2.15)],ST3,2.4,(2,2),34); bunkbed(f,-9.6,8.4,0,0,'canvas#8a4a30'); empty('P_quarters',(-8,6.2,0))
    with f.at(-10.4,5.2,0,rz=pi/2): desk(f)
    with f.at(-10.4,5.2,.76,rz=pi/2): crt(f,'SCR_log')
    with f.at(-7.6,4.2,0,rz=pi): counter(f,1.8,True,True,'paint#8c9087')
    p,f=room('annex',-5.6,-.4,9.6,14.2,0,2.8,[('y-',-3.0,1.2,2.15)],dict(ST3,lcol=(.75,.9,1),light='EMIT_d6eaff_5'),2.4,(2,1),26); empty('P_annex',(-3,11.4,0)); lab_bench(f,-4.2,13.7,0,0,9); lab_bench(f,-1.6,13.7,0,0,11); odoor('annex',-3.0,9.52,0)
    with f.at(-.85,11.4,0,rz=-pi/2): consoledesk(f,1.8,('SCR_annex','SCR_annex2'),44)
    with f.at(-5.2,11.6,0,rz=pi/2): shelf(f,2.2,2,.35,5,'jars',seed=15)
    skin(-1.35,1.35,.05,3.2,2.7,[('y-',0,1.2,2.15)],seed=11); skin(-6,4.6,3.05,9.4,3.0,[('y-',0,1.6,2.2)],seed=12); skin(4.75,9.6,3.8,9.0,2.8,[('x-',6.4,1.6,2.2)],seed=13); skin(-11,-6.15,3.8,9.0,2.8,[('x+',6.4,1.6,2.2)],seed=14); skin(-5.6,-.4,9.75,14.2,2.8,[('y-',-3,1.6,2.2)],seed=15)
    for i in range(5): X.lathe([(1.7*math.sin(t),.62*math.cos(t)) for t in[k*pi/14 for k in range(8)]],'snow' if 0 else 'ice#eef4f7',20,c=(-9+i*4.1,R_.uniform(4.5,8),3.15 if i not in(2,) else 3.35),cap=False)
    mast(-9,-1,12); tank_(8.2,.8,0,'hull#cfd6d8'); tank_(11.6,4,pi/2,'hull#cfd6d8'); [flood(x,y,4.2,(0,-10)) for x,y in((-5,1.2),(5,1.2))]; pad(0,-17,12); solar_(-15,6,.3,3); solar_(-15,11,.3,3)
if K=='loam':
    p,f=hall(-5,5,3.05,10.0,3.2,[('x-',6.6,1.2,2.15),('x+',6.6,1.2,2.15),('y+',0,1.2,2.15)],(3,2),54); empty('P_main',(0,5.2,0)); empty('P_npc',(3.4,5.4,0)); empty('P_console',(-3.2,8.7,0)); empty('P_log',(2.9,8.7,0))
    with f.at(-3.1,9.55,0): consoledesk(f,2.6,('SCR_o_a','SCR_o_b','SCR_o_c'),35)
    with f.at(-3.1,8.4,0,rz=pi): officechair(f)
    with f.at(3.0,9.55,0): desk(f)
    with f.at(3.0,9.55,.76): crt(f,'SCR_log2')
    with f.at(3.0,8.75,0,rz=pi+.5): chair(f)
    with f.at(-3.6,4.1,0): sofa(f,2.2,'ribfab#5f7460')
    with f.at(3.6,4.2,0): table(f,1.6,1,.75)
    with f.at(3.4,4.2,.76): mug(f,'5f7460')
    for x,y in((4.55,3.45),(-4.55,9.5)):
        with f.at(x,y,0): f.lathe([(.17,0),(.23,.34),(.25,.37),(.21,.37),(.18,.32)],'PLAIN_a5542f_.7_0',20); plant(f,1.3,20,int(x*9)%50)
    p,f=room('lab',-10.2,-5.15,3.9,9.6,0,2.9,[('x+',6.6,1.2,2.15)],ST3,2.4,(2,2),46); lab_bench(f,-8,9.15,0,0,21); lab_bench(f,-9.75,6.4,0,pi/2,22); empty('P_lab',(-7.4,6.8,0))
    with f.at(-7.4,4.3,0,rz=pi): shelf(f,2.4,2,.35,5,'boxes',seed=35)
    p,f=room('quarters',5.15,10.2,3.9,9.6,0,2.9,[('x-',6.6,1.2,2.15)],ST3,2.4,(2,2),40); bunkbed(f,8.9,9.0,0,0,'canvas#5f7460'); empty('P_quarters',(7.4,6.6,0))
    with f.at(7.2,4.35,0,rz=pi): counter(f,2.4,True,True,'paint#5f7460')
    with f.at(9.8,6.2,0,rz=-pi/2): desk(f)
    with f.at(9.8,6.2,.76,rz=-pi/2): papers(f,55)
    p,f=room('garden',-3.6,3.6,10.2,16.4,0,3.0,[('y-',0,1.2,2.15)],dict(ST3,floor='concrete',lcol=(1,.86,.94)),2.4,(2,2),38); empty('P_garden',(0,13,0))
    for x in(-2.7,2.7):
        for y in(11.6,13.4,15.2):
            with f.at(x,y,.55,rz=pi/2): 
                f.box((0,0,0),(1.6,1.1,.34),'cabin#a7a18d',.03,2,col=True); f.box((0,0,.16),(1.45,.95,.04),'soil'); [f.cyl((sx*.6,sy*.4,-.35),.03,.5,'steel',8) for sx in(-1,1) for sy in(-1,1)]
                for i in range(6): 
                    with f.at(-.55+i*.22,R_.uniform(-.2,.2),.16,rz=R_.random()*6): plant(f,.7,10,i*7+int(y),'corn')
    skin(-1.35,1.35,.05,3.2,2.7,[('y-',0,1.2,2.15)],seed=21); skin(-5,5,3.05,10.0,3.2,[('y-',0,1.6,2.2)],seed=22); skin(-10.2,-5.15,3.9,9.6,2.9,[('x+',6.6,1.6,2.2)],seed=23); skin(5.15,10.2,3.9,9.6,2.9,[('x-',6.6,1.6,2.2)],seed=24); skin(-3.6,3.6,10.3,16.4,3.0,[('y-',0,1.6,2.2)],seed=25)
    mast(10.5,-.5,14); tank_(-11,.6,0); tank_(-14.5,.6,0); [flood(x,y,4.2,(0,-10)) for x,y in((-5,1.2),(5,1.2))]; pad(0,-18,12); pad2=(27,-14,0); slab(27,-14,9,'concrete#9a958a'); empty('P_wreck',(27,-14,.03)); solar_(-14,8,.2,3); solar_(-14,12.5,.2,3); solar_(14,9,-.2,3); solar_(14,13.5,-.2,3)
if K=='aero':
    RD=17.; n=12; P=[(RD*math.cos(i*2*pi/n+pi/n),RD*math.sin(i*2*pi/n+pi/n)) for i in range(n)]
    with X.look((0,0,60)): X.grid(lambda u,v:((RD*v)*math.cos(u*2*pi+pi/n)*(1 if v<1 else 1),(RD*v)*math.sin(u*2*pi+pi/n),0),n,6,'cabin#7c7a70',smooth=False,closed_u=True); X.lathe([(12.0,.012),(12.3,.012)],'paint#c7a02c',56,cap=False); X.lathe([(4.2,.012),(4.45,.012)],'paint#d8d2c2',48,cap=False)
    with X.at(0,0,0,rz=pi/n),X.look(lambda c:(c[0]*4,c[1]*4,-40)): X.lathe([(RD,0),(RD+.1,-.2),(RD-1,-1.0),(6,-2.6),(2.5,-5.4),(0,-5.8)],DK,n,cap=False)
    [X.box((12.6*math.cos(a),12.6*math.sin(a),.06),(.2,.2,.12),'EMIT_ffc65a_9',.03,2) for a in[i*pi/8 for i in range(16)]]
    X.colbox((0,0,-.25),(24,24,.5)); [X.colbox((14.0*math.cos(a),14.0*math.sin(a),-.25),(6.4,9.2,.5),rot=(0,0,a)) for a in[i*2*pi/n for i in range(n)]]; empty('P_pad',(0,0,0.02))
    pts=[(*q,0) for q in P]; railing(X,pts,1.15) # open to the east: tools/deep/boom.py puts the gangway and the rest of the rail there
    
    TR,tr_,ZR=36.,8.2,13. # the ring that carries it all: twenty-four gores of doped canvas, drawn in by twenty-four ropes
    ENV=Part('ENV'); SEW=Part('SEW'); GO=lambda u:abs(math.sin(pi*(u*24%1)))
    def ring(u,v,e=0.): # u round the ring, v round the tube (0 out, .25 top, .5 in, .75 under). Slack between the ropes, slacker underneath
        a=u*2*pi; b=v*2*pi; un=max(0,-math.sin(b)); q=GO(u); r=tr_+e+q**.62*(.40+.16*un)+.05*q*math.sin(b*7+math.floor(u*24+1e-6)*2.1)+.035*q*math.sin(b*19+u*150*pi)
        return ((TR+r*math.cos(b))*math.cos(a),(TR+r*math.cos(b))*math.sin(a),ZR+r*math.sin(b))
    ENV.grid(lambda u,v:ring(u,v),192,44,None,closed_u=True,mfn=lambda u,v:'canvas#b46f2c' if int(u*24)%6==0 else ('canvas#e2dccb','canvas#dcd4bf','canvas#e6e0d0')[int(u*24)*5%3])
    for v0 in(.07,.18,.32,.43,.57,.68,.82,.93): SEW.grid(lambda u,v:ring(u,v0+(v-.5)*.0052,.012+.012*math.sin(v*pi)),192,2,'canvas#c4b796',closed_u=True) # taped seams
    for i in range(24):
        a=i/24; RP=lambda v,e=.07,du=0.:ring(a+du,v,e); X.tube([RP(k/44) for k in range(44)],.085,'hemp#b79f6c',6,closed=True); X.tube([RP(k/44,.03,.0011) for k in range(44)],.03,'hemp#8f7a50',4,closed=True)
        # laced across, from the lower quarter on one side to the lower quarter on the other
        X.tube([RP(.47+.56*k/104,.05,.0017*(1 if k%2 else -1)) for k in range(105)],.016,'hemp#d8c79a',3)
        for v0 in(.36,.64): c=RP(v0,.12); X.torus(c,.17,.035,'steel',12,5,rot=V((math.cos(v0*2*pi)*math.cos(a*2*pi),math.cos(v0*2*pi)*math.sin(a*2*pi),math.sin(v0*2*pi))).to_track_quat('Z','Y').to_euler())
        hk=RP(.622,.10); X.tube([hk,(RD*math.cos(a*2*pi),RD*math.sin(a*2*pi),-.4)],.045,'steel',6); X.cyl(tuple(V(hk).lerp(V((RD*math.cos(a*2*pi),RD*math.sin(a*2*pi),-.4)),.93)),.085,.62,'brass#b89a50',10,rot=V((RD*math.cos(a*2*pi)-hk[0],RD*math.sin(a*2*pi)-hk[1],-.4-hk[2])).to_track_quat('Z','Y').to_euler())
    # mended, more than once, with what there was
    rp=random.Random(41)
    for (u0,v0,du,dv,m) in((.965,.60,.0075,.030,'ticking'),(.905,.545,.006,.022,'plaid'),(.835,.52,.008,.036,'canvas#cdbb8e'),(.77,.61,.005,.020,'denim#7f8f9a'),(.045,.565,.006,.026,'canvas#b7c0b4'),(.13,.62,.0075,.030,'plaid#c9b09a'),(.215,.54,.005,.026,'ticking'),(.30,.58,.008,.030,'canvas#d6c49a'),(.42,.55,.006,.024,'denim#8b8674'),(.55,.60,.007,.028,'ticking'),(.63,.53,.006,.030,'canvas#c2b48c'),(.71,.56,.0065,.024,'plaid'),(.985,.04,.008,.034,'canvas#cdbb8e'),(.12,.95,.007,.030,'ticking'),(.36,.02,.008,.030,'plaid#c9b09a'),(.60,.97,.007,.034,'canvas#b7c0b4'),(.86,.90,.008,.030,'denim#7f8f9a')):
        t_=rp.uniform(-.22,.22); PT=lambda s,q,e:ring(u0+((s-.5)*math.cos(t_)*2*du-(q-.5)*math.sin(t_)*2*du),v0+(q-.5)*math.cos(t_)*2*dv*.5+(s-.5)*math.sin(t_)*dv,e)
        SEW.grid(lambda s,q:PT(s,q,.022+.02*math.sin(pi*min(1,max(0,s)))**.3*math.sin(pi*min(1,max(0,q)))**.3),10,10,m,tile=.9)
        E=[(k/14,0) for k in range(14)]+[(1,k/14) for k in range(14)]+[(1-k/14,1) for k in range(14)]+[(0,1-k/14) for k in range(14)]
        for s,q in E: d=(.5-s,.5-q); X.tube([PT(s-d[0]*.05,q-d[1]*.05,.05),PT(s+d[0]*.10,q+d[1]*.10,.06)],.014,'hemp#d8c79a',3)
    # her name, painted before the patches
    for (a0,s,v0,hh,e) in((.703,-1,.515,.056,.035),(.203,-1,.515,.056,.035),(.125,1,.995,.080,.035),(.625,1,.995,.080,.035)):
        w=hh*tr_*5.12/(TR+s*tr_); SEW.grid(lambda u,v:ring(a0+s*(u-.5)*w,v0+(.5-v)*hh if s<0 else v0+(v-.5)*hh,e),36,6,'DECAL_JUNO DECK~',uvfn=lambda u,v:(u,v))
    for i in range(6):
        a=i*pi/3+pi/6; X.tube([((TR-tr_*.9)*math.cos(a),(TR-tr_*.9)*math.sin(a),13-tr_*.44),((RD+2)*math.cos(a),(RD+2)*math.sin(a),2.6),(RD*math.cos(a),RD*math.sin(a),-.6)],.22,'hull#cfcabb',10,smoothn=5)
        X.tube([ring(i/6+1/12+.004*math.cos(k*pi/6),.575+.0125*math.sin(k*pi/6),.03) for k in range(12)],.05,'hull#cfcabb',5,closed=True); X.box(((TR+tr_+.1)*math.cos(a),(TR+tr_+.1)*math.sin(a),13),(.2,.3,.3),'EMIT_ff3a1a_9')
    for i in range(24): # a little valve on the crown of every gore, with its cord
        c=ring((i+.5)/24,.25,.02); X.cyl((c[0],c[1],c[2]+.08),.24,.18,'brass#b89a50',14); X.cyl((c[0],c[1],c[2]+.19),.13,.05,'rubber',12)
    # control cabin at the rim (door faces the pad)
    with X.at(0,0,0): pass
    p,f=room('main',-3.4,3.4,13.0,17.6,.0,2.7,[('y-',0,1.2,2.15)],ST3,2.3,(2,1),44); empty('P_main',(0,14.4,0)); empty('P_console',(0,16.1,0)); odoor('outer',0,12.8,0)
    with f.at(0,17.05,0): consoledesk(f,2.6,('SCR_o_a','SCR_o_b','SCR_o_c'),55)
    with f.at(-2.7,16.9,0): rack(f,.6,2,.75,54)
    with f.at(2.6,14.2,0,rz=-pi/2): locker(f,3)
    skin(-3.4,3.4,13.0,17.6,2.7,[('y-',0,1.2,2.15)],z0=-.4,seed=31); truss_(6.6,14.4,9); X.box((6.6,14.4,9.1),(.12,.12,.12),'EMIT_ff3a1a_9'); [X.tube([(6.6,14.4,8+k*.4),(6.6+math.cos(k*1.7)*.9,14.4+math.sin(k*1.7)*.9,8+k*.4)],.02,'steel',6) for k in range(3)]; tank_(-7.5,14.0,.5); tank_(-10.3,12.0,.8); flood(-4.6,12.6,4,(0,0)); flood(4.6,12.6,4,(0,0)); X.cyl((0,0,-6.8),.5,3,'steel',18); X.lathe([(0,-1.1),(.9,-.8),(1.2,0),(.9,.8),(0,1.1)],'hull#cfcabb',24,c=(0,0,-8.6))
if K=='rocks':
    from mathutils import noise as N
    def rock(n,m,seed,sx,sy,sz,rough=.45,cut=5,res=34):
        p=Part(n); r=random.Random(seed); pl=[(V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(),r.uniform(.62,.95)) for _ in range(cut*3)]
        def f(u,v): 
            a,b=u*2*pi,(v-.5)*pi*.995; d=V((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))); R=1.
            for n_,k in pl:
                q=d.dot(n_); R=min(R,k/q) if q>0 else R
            o=V((seed*7.1,seed*3.3,0)); R*=1+rough*(.30*N.noise(d*1.7+o)+.16*N.noise(d*4+o)+.07*N.noise(d*10+o)); return(d.x*R*sx,d.y*R*sy,d.z*R*sz+sz*.35)
        p.grid(f,res*2,res,m,closed_u=True); return p
    L=[rock(f'rock{i}','rock',i+1,*s) for i,s in enumerate([(1,.8,.7),(.8,1.1,.55),(1.2,.7,.9),(.6,.6,.45)])]+[rock(f'ice{i}','ice',i+21,*s,.25,6) for i,s in enumerate([(1,.7,.9),(.6,.6,1.5),(1.3,.9,.5)])]
    for i in range(3): # basalt columns
        p=Part(f'basalt{i}'); L.append(p); r=random.Random(i+50); a=.55
        for q in range(-4,5):
            for w in range(-4,5):
                x,y=a*1.5*q+r.uniform(-.03,.03),a*math.sqrt(3)*(w+q/2)+r.uniform(-.03,.03); d=math.hypot(x,y)
                if d>2.4+r.uniform(-.4,.4): continue
                h=max(.4,(5.5-1.6*d)*r.uniform(.62,1.05)*(1,.55,1.5)[i]); R=a*.985; c0=[(x+R*math.cos(k*pi/3+.02),y+R*math.sin(k*pi/3+.02)) for k in range(6)]; tl=(r.uniform(-.12,.12),r.uniform(-.12,.12)); top=lambda c,s=1.:(x+(c[0]-x)*s,y+(c[1]-y)*s,h+(c[0]-x)*tl[0]+(c[1]-y)*tl[1])
                for k in range(6): c,e=c0[k],c0[(k+1)%6]; p.grid(lambda u,v:tuple(V((c[0],c[1],-1.5)).lerp(V((e[0],e[1],-1.5)),u).lerp(V(top(c)).lerp(V(top(e)),u),v)),1,max(2,int(h/1.2)),'basalt',smooth=False)
                p.grid(lambda u,v:(lambda k,t:top((c0[k][0]*(1-t)+c0[(k+1)%6][0]*t,c0[k][1]*(1-t)+c0[(k+1)%6][1]*t),v))(int(u*6+1e-6)%6,0),6,1,'basalt',closed_u=True,smooth=False)
    O=[q.build(40) for q in L]
    for i,o in enumerate(O): o.location=(i*5,0,0)
    if arg('ao'): 
        for o in O: bake_ao([o],16,.8)
    if arg('shot'): render(SCR+'/o_rocks.jpg',(24,-26,12),(23,0,1),34,(1100,405),16)
    for o in O: o.location=(0,0,0)
    export('rocks'); sys.exit()
# what moves indoors: extractor fan, wall clock, strips at the air grille, a camera over the beds
f={q.name[2:]:q for q in FURN}; m_=f['main']
(fx,cx,y1,zf,rx,ry,h)={'tarn':(-3.75,-1.25,10.2,2.35,2.0,6.6,3.0),'rime':(.62,3.3,9.4,2.35,1.6,6.2,3.0),'loam':(-1.55,1.55,10.0,2.5,1.7,6.5,3.2),'aero':(0,2.2,17.6,2.0,0,14.2,2.7)}[K]
wallfan(m_,'main','fan',(fx,y1-.07,zf),'y',-1,.26,8.); clock(m_,'main',(cx,y1-.07,zf+.03),'y',-1,.17); ribbons(m_,'main',0,rx,ry,h-.03)
if K=='loam': railcam(f['garden'],'garden',10.6,16.0,0,3.0,2.45,'y'); wallfan(f['garden'],'garden','fan',(0,16.33,2.35),'y',-1,.24,8.)
A=[q.build() for q in PARTS]; U=[q.build() for q in FURN]; D=[q.build() for q in DOORS]; Mv=finish(); E_=[X.build()]; carve(E_[0],ROOMS); EV=[ENV.build(),SEW.build()] if K=='aero' else []; g=None
for o in D: tag_door(o,'y',1.2,2.4 if 'annex' not in o.name else 0); 
build_cols()
for o in bpy.data.objects:
    if o.name.startswith(('COL','GLASS')): o.hide_render=True
if arg('ao'):
    [setattr(o,'hide_render',True) for o in A+U+Mv]; bake_ao(E_,10,1.6,ground=0.0 if K!='aero' else None); ([setattr(o,'hide_render',True) for o in E_],setattr(EV[1],'hide_render',True),bake_ao(EV[:1],24,2.2),setattr(EV[1],'hide_render',False),setattr(EV[0],'hide_render',True),bake_ao(EV[1:],12,.5),setattr(EV[0],'hide_render',False),[setattr(o,'hide_render',False) for o in E_]) if EV else None; [setattr(o,'hide_render',False) for o in A+U+Mv]; bake_ao(D,10,.4)
if arg('bake'): [setattr(o,'hide_render',True) for o in E_]; bake_lit(A,U+Mv,K,1024,(('lamp',0.0,True),),samples=40,vsamples=40); [setattr(o,'hide_render',False) for o in E_]
if arg('shot'):
    c=((-24,-30,11),(0,0,1.5)) if K!='aero' else ((-62,-70,30),(0,0,6)); render(SCR+f'/o_{K}.jpg',*c,34,(720,405),14); [setattr(o,'hide_render',True) for o in E_]; y=(3.6,9.4) if K!='aero' else(13.3,17); render(SCR+f'/oi_{K}.jpg',(4.0 if K!='aero' else 2.8,y[0],1.75),(-3,y[1],1.0),16,(720,405),22,sky_e=0,sun_e=0,expo=.4)
export('o_'+K)
