from kit import *
# all props sit on z=0, face -Y, centred on origin. p = Part
WD='wood'; WD2='wood#e8d2b0'; IV='paint#d9d2bd'; DK='darkmetal'; ST='steel'
def chair(p,m=WD):
    for x in(-.19,.19):
        p.cyl((x,-.18,.22),.018,.44,m,8,r2=.022); p.tube([(x,.19,0),(x,.2,.45),(x,.27,.95)],.018,m,8,smoothn=4)
    p.box((0,0,.455),(.44,.43,.035),m,.012,2,col=True)
    for z in(.15,.3): p.cyl((0,-.18,z),.01,.38,m,6,'x'); p.cyl((-.19,0,z+.04),.01,.37,m,6,'y'); p.cyl((.19,0,z+.04),.01,.37,m,6,'y')
    p.box((0,.27,.92),(.42,.022,.1),m,.008,2,rot=(-.12,0,0))
    for x in(-.12,-.04,.04,.12): p.tube([(x,.205,.47),(x,.25,.88)],.008,m,6)
def table(p,w=1.6,d=.9,h=.76,m=WD):
    p.box((0,0,h-.018),(w,d,.036),m,.01,2,col=True); p.box((0,0,h-.085),(w-.16,d-.16,.09),m)
    for x in(-1,1):
        for y in(-1,1): p.lathe([(.036,0),(.03,.06),(.042,.12),(.03,.2),(.046,h*.5),(.032,h*.75),(.045,h*.8),(.045,h-.04)],m,12,c=(x*(w/2-.09),y*(d/2-.09),0))
def sofa(p,w=2.0,c='ribfab#6e4a3a'):
    p.box((0,0,.2),(w,.86,.22),c,.04,3,col=True); n=3 if w>1.5 else 1; q=(w-.4)/n
    for i in range(n): p.box((-w/2+.2+q*(i+.5),-.06,.38),(q-.02,.66,.17),c,.06,4); p.box((-w/2+.2+q*(i+.5),.3,.66),(q-.02,.2,.5),c,.08,4,rot=(-.2,0,0))
    for x in(-1,1): p.box((x*(w/2-.1),0,.36),(.2,.86,.52),c,.07,4); 
    p.box((0,.4,.5),(w-.1,.12,.7),c,.05,3)
    for x in(-1,1):
        for y in(-1,1): p.cyl((x*(w/2-.1),y*.36,.045),.025,.09,WD,8)
def bed(p,w=1.4,l=2.05,q='canvas#7d8b91'):
    for y,h in((l/2+.03,1.15),(-l/2-.03,.65)):
        for x in(-1,1): p.lathe([(.03,0),(.03,h),(.045,h+.03),(.03,h+.08),(0,h+.1)],'darkmetal',10,c=(x*w/2,y,0))
        p.cyl((0,y,h-.08),.015,w,'darkmetal',8,'x'); p.cyl((0,y,.35),.015,w,'darkmetal',8,'x')
        for i in range(7): p.cyl((-w/2+w*(i+1)/8,y,(h-.08+.35)/2),.008,h-.43,'darkmetal',6)
    p.box((0,0,.42),(w-.06,l,.24),'canvas#d8d2c2',.06,3,col=True)
    def f(u,v):
        x=(u-.5)*(w+.12); y=-l/2+v*l*.72; e=max(0,abs(x)-(w/2-.08)); z=.57+.018*math.sin(x*9+y*5)+.02*math.sin(y*7-x*3)-e*e*22-e*.4; return(max(-w/2-.02,min(w/2+.02,x)),y,z)
    p.grid(f,26,30,q); 
    for s in(-1,1) if w>1.2 else(0,): p.box((s*.34,l/2-.24,.6),(.58,.36,.13),'canvas#e3dfd3',.06,4,rot=(.12,0,s*.05))
def shelf(p,w=1.0,h=2.0,d=.3,n=5,fill='books',m=WD,seed=1):
    r=random.Random(seed); 
    for x in(-1,1): p.box((x*(w/2-.012),0,h/2),(.024,d,h),m,.004,1,col=False)
    p.box((0,d/2-.006,h/2),(w-.05,.01,h),m); p.colbox((0,0,h/2),(w,d,h))
    for i in range(n+1):
        z=.05+(h-.075)*i/n; p.box((0,0,z),(w-.05,d-.01,.022),m,.003)
        if i==n: break
        g=(h-.075)/n-.03; x=-w/2+.04
        while x<w/2-.09:
            if fill=='books':
                if r.random()<.12: x+=r.uniform(.03,.12); continue
                t=r.uniform(.018,.05); hh=min(g*.95,r.uniform(.17,.27)); dd=r.uniform(.13,.2); c=r.choice(['6b2f2a','2f4552','6d6a3c','4a3a55','8c7a5a','2d2d2d','a89a7c','39513b','7a4a22']); p.box((x+t/2,-d/2+dd/2+.03,z+.011+hh/2),(t*.92,dd,hh),f'cloth#{c}',.003,1,rot=(0,r.choice([0,0,0,0,.08]),0)); x+=t
            elif fill=='boxes':
                t=r.uniform(.14,.28); hh=g*r.uniform(.5,.9); c=r.choice(['b89b6e','a58a60','8d8d86','6e7f86']); p.box((x+t/2,0,z+.011+hh/2),(t*.92,d*.8,hh),f'cloth#{c}',.006,1); p.box((x+t/2,-d*.4-.002,z+.011+hh*.5),(t*.4,.003,hh*.25),'cloth#e8e2d0'); x+=t+.02
            else:
                t=r.uniform(.07,.11); hh=min(g*.8,r.uniform(.1,.2)); c=r.choice(['8a4a2a','5a6b3a','c9b98a','7d2f22','d6cfb8']); p.lathe([(t*.42,0),(t*.45,.01),(t*.45,hh*.8),(t*.34,hh*.88),(t*.36,hh),(0,hh)],f'PLAIN_{c}_.35_0',10,c=(x+t/2,-.02,z+.011)); x+=t+.012
def lampshade(p,z=1.5):
    p.lathe([(.14,0),(.14,.02),(.02,.04),(.015,z-.28),(.03,z-.26)],'darkmetal',14); p.lathe([(.2,z-.28),(.13,z)],'cloth#d8c79a',20,cap=False); p.lathe([(.19,z-.27),(.12,z-.01)],'EMIT_ffd9a0_1.2',20,cap=False); p.cyl((0,0,z-.16),.03,.08,'EMIT_ffd9a0_8',8)
def stove(p):
    p.box((0,0,.45),(.76,.64,.82),'paint#dcd8ca',.03,3,col=True); p.box((0,0,.875),(.78,.66,.03),'darkmetal',.01,2); p.box((0,.29,1.08),(.76,.05,.4),'paint#dcd8ca',.02,2)
    for x in(-.2,.2):
        for y in(-.16,.12): p.torus((x,y,.895),.085,.008,'darkmetal',20,6); p.torus((x,y,.895),.045,.008,'darkmetal',14,6); [p.box((x,y,.9),(.2,.012,.012),'darkmetal',rot=(0,0,a)) for a in(0,pi/2)]
    p.box((0,-.325,.42),(.6,.02,.42),'paint#dcd8ca',.012,2); p.box((0,-.338,.47),(.4,.006,.2),'GLASS_oven',.004); p.tube([(-.27,-.33,.67),(-.27,-.38,.67),(.27,-.38,.67),(.27,-.33,.67)],.011,'steel',8)
    for i in range(5): p.cyl((-.28+.14*i,-.34,.78),.025,.03,'darkmetal',12,'y',.004)
    p.lathe([(.1,0),(.105,.11),(.1,.12)],'steel',18,c=(-.2,.12,.905),cap=False); p.cyl((-.2,.12,.96),.1,.005,'steel',18); p.tube([(-.1,.12,1.0),(.06,.06,1.02)],.011,'darkmetal',8)
def fridge(p):
    p.box((0,0,.88),(.76,.68,1.66),'paint#d5d6c6',.07,5,col=True); p.box((0,-.35,1.12),(.74,.05,1.1),'paint#d5d6c6',.04,4); p.box((0,-.35,.33),(.74,.05,.42),'paint#d5d6c6',.03,3); p.box((-.27,-.4,1.1),(.03,.04,.26),'steel',.012,3); p.box((-.27,-.4,.44),(.2,.04,.03),'steel',.012,3); p.box((.2,-.378,1.55),(.16,.006,.03),'steel',.002)
def counter(p,w=2.4,sink=False,up=True,c='paint#7f8f7e'):
    p.box((0,.02,.45),(w,.56,.78),c,.006,col=True); p.box((0,.06,.05),(w,.5,.1),'darkmetal'); p.box((0,0,.885),(w+.03,.64,.045),WD2,.012,2); n=max(1,round(w/.5)); q=w/n
    for i in range(n):
        x=-w/2+q*(i+.5); p.box((x,-.268,.40),(q-.03,.022,.56),c,.008,2); p.box((x,-.281,.40),(q-.14,.008,.44),c,.006,1); p.box((x,-.268,.77),(q-.03,.022,.14),c,.008,2); p.lathe([(.008,0),(.008,.02),(.016,.028),(0,.034)],'steel',10,'y',c=(x+q*.33,-.28,.6),rot=(0,0,pi)); p.lathe([(.008,0),(.008,.02),(.016,.028),(0,.034)],'steel',10,'y',c=(x,-.28,.77),rot=(0,0,pi))
        if up: p.box((x,.14,1.75),(q-.01,.32,.7),c,.006); p.box((x,-.03,1.75),(q-.04,.022,.66),c,.008,2); p.box((x,-.043,1.75),(q-.16,.006,.52),c,.005); p.lathe([(.008,0),(.008,.02),(.016,.028),(0,.034)],'steel',10,'y',c=(x+q*.33,-.04,1.5),rot=(0,0,pi))
    if sink:
        p.box((0,-.0,.9),(.62,.46,.025),'steel',.012,2); p.box((0,0,.913),(.52,.36,.004),'darkmetal'); p.tube([(0,.2,.9),(0,.2,1.12),(0,.12,1.2),(0,.02,1.18),(0,0,1.12)],.012,'steel',10,smoothn=5); [p.cyl((x,.2,.94),.02,.05,'steel',10) for x in(-.1,.1)]
def crate(p,w=.8,d=.6,h=.6,m='planks'):
    p.box((0,0,h/2),(w-.04,d-.04,h-.04),m,col=True)
    for z in(.04,h-.04): p.box((0,-d/2,z),(w,.02,.08),m,.003); p.box((0,d/2,z),(w,.02,.08),m,.003); p.box((-w/2,0,z),(.02,d,.08),m,.003); p.box((w/2,0,z),(.02,d,.08),m,.003)
    for x in(-1,1):
        for y in(-1,1): p.box((x*(w/2-.0),y*(d/2-.04),h/2),(.02,.08,h),m,.003); p.box((x*(w/2-.04),y*(d/2),h/2),(.08,.02,h),m,.003)
def drum(p,c='2f5266',m='paint'):
    p.lathe([(.27,0),(.29,.012),(.29,.02),(.282,.03),(.282,.28),(.292,.29),(.292,.305),(.282,.315),(.282,.57),(.292,.58),(.292,.595),(.282,.605),(.282,.85),(.29,.86),(.29,.875),(.27,.885),(.27,.87),(0,.87)],f'{m}#{c}',24); p.cyl((.16,.05,.88),.03,.02,'steel',10); p.colbox((0,0,.44),(.5,.5,.88))
def pcase(p,w=.6,d=.4,h=.3,c='cabin#8f8a78'):
    """rugged equipment case"""
    p.box((0,0,h*.32),(w,d,h*.62),c,.02,3,col=True); p.box((0,0,h*.81),(w,d,h*.36),c,.02,3)
    for x in(-.3,.3): p.box((x*w,-d/2-.006,h*.62),(.05,.018,.07),'steel',.005,2)
    p.tube([(-.09,-d/2,h*.4),(-.09,-d/2-.035,h*.4),(.09,-d/2-.035,h*.4),(.09,-d/2,h*.4)],.008,'rubber',8)
    for x in(-1,1):
        for y in(-1,1): p.box((x*(w/2-.02),y*(d/2-.02),h/2),(.05,.05,h+.006),'darkmetal',.01,2)
def bag(p,w=.55,d=.32,h=.3,c='canvas#cfc8b4'):
    def f(u,v):
        a=u*2*pi; b=(v-.5)*pi; e=.55; cs=lambda t:math.copysign(abs(math.cos(t))**e,math.cos(t)); sn=lambda t:math.copysign(abs(math.sin(t))**e,math.sin(t)); k=1+.03*math.sin(a*5+v*9)+.02*math.sin(a*9-v*13); return(w/2*cs(b)*cs(a)*k,d/2*cs(b)*sn(a)*k,h/2+h/2*sn(b)*k)
    p.grid(f,28,14,c,closed_u=True)
    for x in(-.25,.25):
        p.tube([(x*w,-d/2-.004,h*.05),(x*w,-d/2-.012,h*.5),(x*w,-d/2+.02,h*.97),(x*w,0,h+.008),(x*w,d/2-.02,h*.97),(x*w,d/2+.01,h*.5),(x*w,d/2,h*.05)],.011,'cloth#7a5a34',5,smoothn=3); p.box((x*w,-d/2-.016,h*.62),(.04,.01,.035),'steel',.003)
def tubelight(p,l=1.2,c='EMIT_fff1d6_9'):
    p.box((0,0,-.02),(l+.1,.16,.04),'cabin#cfcbbd',.01,2); [p.cyl((0,y,-.055),.014,l,c,8,'x') for y in(-.04,.04)]; [p.box((x*(l/2+.02),0,-.05),(.03,.14,.05),'cabin#cfcbbd',.006,2) for x in(-1,1)]
def pendant(p,z=.9,c='paint#3c4a3e'):
    p.cyl((0,0,-z/2),.006,z,'rubber',6); p.lathe([(.03,-z+.1),(.06,-z+.06),(.2,-z-.06),(.205,-z-.075)],c,24,cap=False); p.lathe([(.195,-z-.07),(.055,-z+.05)],'paint#efe9da',24,cap=False); p.lathe([(0,-z-.07),(.03,-z-.06),(.035,-z-.02),(.02,-z+.03)],'EMIT_ffdca8_14',12)
def desk(p,w=1.5,d=.75,m='paint#6f756e'):
    p.box((0,0,.735),(w,d,.035),'cabin#8a7f68',.008,2,col=True)
    for x in(-1,1):
        p.box((x*(w/2-.22),.02,.36),(.4,d-.08,.7),m,.008,2,col=True)
        for i in range(3): p.box((x*(w/2-.22),-d/2+.055,.14+.215*i),(.37,.02,.2),m,.006,2); p.box((x*(w/2-.22),-d/2+.036,.19+.215*i),(.12,.018,.018),'steel',.005,2)
    p.box((0,d/2-.06,.5),(w-.8,.015,.4),m)
def crt(p,scr='SCR_gen',w=.42,c='cabin#cdc6b2'):
    h=w*.8; p.box((0,.02,h/2+.03),(w,.1,h),c,.018,3); p.box((0,.17,h/2+.03),(w*.82,.26,h*.8),c,.05,3,taper=(1,1)); p.box((0,-.032,h/2+.045),(w*.84,.004,h*.76),scr,0,uvr=(0,0,1,1)); p.box((0,.08,.015),(w*.7,.26,.03),c,.01,2)
    for i in range(4): p.cyl((w*.2+i*.03,-.036,.045),.008,.012,'darkmetal',8,'y')
def flat(p,scr='SCR_gen',w=.55,h=.34,arm=True):
    p.box((0,0,.13+h/2),(w+.04,.03,h+.04),'darkmetal',.008,2); p.box((0,-.0165,.13+h/2),(w,.002,h),scr,0,uvr=(0,0,1,1))
    if arm: p.box((0,.03,.12),(.05,.03,.24),'darkmetal',.006); p.box((0,.02,.008),(.24,.16,.016),'darkmetal',.006,2)
def keyboard(p,w=.42):
    p.box((0,0,.012),(w,.15,.022),'cabin#9b9584',.006,2)
    for j in range(4):
        for i in range(14): p.box((-w/2+.028+i*(w-.05)/13.4,-.05+j*.032,.027),(.022,.024,.012),'cabin#55534b' if (i+j)%7 else 'cabin#a5542f',.003,1)
def officechair(p,c='ribfab#4b4f4a'):
    for i in range(5): a=i*2*pi/5; p.box((math.cos(a)*.15,math.sin(a)*.15,.09),(.3,.045,.03),'darkmetal',.008,2,rot=(0,0,a)); p.cyl((math.cos(a)*.28,math.sin(a)*.28,.035),.032,.04,'rubber',10,'x')
    p.cyl((0,0,.26),.025,.32,'steel',12); p.box((0,0,.46),(.48,.47,.09),c,.035,4,col=True); p.box((0,.24,.8),(.44,.08,.5),c,.035,4,rot=(-.14,0,0)); p.tube([(0,.1,.41),(0,.27,.42),(0,.29,.6)],.018,'darkmetal',8,smoothn=3)
    for x in(-1,1): p.tube([(x*.2,.05,.42),(x*.28,.05,.44),(x*.28,.0,.64)],.013,'darkmetal',8,smoothn=3); p.box((x*.28,-.02,.655),(.05,.25,.025),'rubber',.01,2)
def rack(p,w=.6,h=2.0,d=.75,seed=0,c='darkmetal'):
    """server / avionics rack with atlas face"""
    r=random.Random(seed); p.box((0,0,h/2),(w,d,h),c,.01,2,col=True); z=.12
    while z<h-.12:
        hh=min(r.choice([.13,.18,.27,.4]),h-.08-z); u=r.randrange(4)*.25; v=r.randrange(4)*.25; k=hh/(w-.08)*.25; q=r.uniform(0,max(0,.25-k)); p.box((0,-d/2-.008,z+hh/2),(w-.08,.02,hh-.008),'console',.003,1,uvr=(u,v+q,u+.25,v+q+k),face='-y'); z+=hh
    for x in(-1,1): p.box((x*(w/2-.02),-d/2-.012,h/2),(.018,.03,h-.1),'steel',.004)
def consoledesk(p,w=1.8,scr=('SCR_a','SCR_b'),seed=0,c='cabin#8c9087',up=True,chairq=True):
    """flight-control console: sloped atlas deck, monitor hood, footwell"""
    r=random.Random(seed); 
    prof=[(-.42,.70),(-.42,.76),(.12,.90),(.18,1.36),(.5,1.36),(.5,0),(.05,0),(.05,.66)]
    with p.at(-w/2,0,0): p.poly([(y,z) for y,z in prof],c,w,'x',.006); p.colbox((w/2,.1,.6),(w,.8,1.2))
    n=max(1,int(w/.62)); q=w/n
    for i in range(n):
        x=-w/2+q*(i+.5); u=r.randrange(4)*.25; v=r.randrange(4)*.25; a=math.atan2(.14,.54); p.box((x,-.15,.838),(q-.05,.5,.012),'console',.003,1,rot=(a,0,0),uvr=(u,v,u+.25,v+.25*.5/(q-.05)*1),face='+z')
        if up: p.box((x,.135,1.13),(q-.06,.03,.40),'darkmetal',.01,2,rot=(-.13,0,0)); p.box((x,.117,1.13),(q-.12,.004,.34),scr[i%len(scr)],0,rot=(-.13,0,0),uvr=(0,0,1,1))
    p.box((0,-.42,.73),(w,.03,.05),'rubber',.012,2); p.box((0,.34,1.385),(w-.1,.24,.05),c,.01,2)
    for x in(-1,1): p.box((x*(w/2+.012),.05,.7),(.025,.86,1.36),c,.01,2)
def workbench(p,w=2.2,seed=3):
    r=random.Random(seed); p.box((0,0,.88),(w,.75,.07),'planks#b89468',.01,2,col=True)
    for x in(-1,1):
        for y in(-1,1): p.box((x*(w/2-.07),y*.3,.42),(.07,.07,.84),'paint#4b5a55',.006)
    p.box((0,0,.2),(w-.1,.65,.03),'grate'); p.box((0,.37,1.35),(w,.03,.9),'cabin#a08c66',.004)
    for i in range(14):
        x=-w/2+.15+i*(w-.3)/13; h=r.uniform(.14,.34); z=1.68-h/2; k=r.randrange(4)
        if k==0: p.box((x,.345,z),(.03,.012,h),'steel',.004); p.torus((x,.345,z-h/2),.026,.009,'steel',12,6,'y')
        elif k==1: p.cyl((x,.34,z+h*.2),.016,h*.45,'PLAIN_a5371f_.4_0',8); p.cyl((x,.34,z-h*.2),.005,h*.5,'steel',6)
        elif k==2: p.cyl((x,.34,z),.013,h,'planks',8); p.box((x,.34,z+h*.45),(.1,.03,.035),'darkmetal',.006,2)
        else: p.box((x-.012,.345,z),(.012,.01,h),'darkmetal',.003,1,rot=(0,.08,0)); p.box((x+.012,.345,z),(.012,.01,h),'darkmetal',.003,1,rot=(0,-.08,0))
    with p.at(w/2-.35,-.2,.915): p.box((0,0,.05),(.16,.22,.1),'paint#33506a',.015,2); p.box((0,-.1,.15),(.14,.05,.09),'darkmetal',.01,2); p.box((0,.02,.15),(.14,.05,.09),'darkmetal',.01,2); p.cyl((0,-.16,.12),.011,.18,'steel',8,'y'); p.cyl((0,-.24,.12),.007,.2,'steel',8,'x')
    with p.at(-w/2+.4,0,.915): toolbox(p)
def toolbox(p,c='paint#a5301f'):
    p.box((0,0,.1),(.46,.22,.2),c,.012,2); p.box((0,0,.225),(.46,.2,.05),c,.02,3); p.tube([(-.12,0,.25),(-.12,0,.29),(.12,0,.29),(.12,0,.25)],.009,'steel',8); [p.box((x,-.114,.2),(.04,.01,.05),'steel',.003) for x in(-.14,.14)]
def locker(p,n=3,h=1.9,c='paint#6b7d80'):
    for i in range(n):
        x=(i-(n-1)/2)*.38; p.box((x,0,h/2),(.375,.48,h),c,.006,1,col=True); p.box((x,-.245,h/2),(.34,.014,h-.08),c,.005,1); [p.box((x,-.254,h-.2-.03*k),(.2,.006,.008),'darkmetal') for k in range(5)]; p.box((x+.12,-.258,h*.52),(.025,.02,.1),'steel',.005,2)
def extinguisher(p):
    p.lathe([(.06,0),(.075,.02),(.075,.38),(.05,.45),(.025,.47),(.025,.5)],'PLAIN_a3180f_.35_0',16); p.box((0,0,.53),(.03,.14,.03),'darkmetal',.006,2); p.tube([(0,-.04,.5),(.07,-.05,.42),(.08,-.03,.2)],.01,'rubber',8,smoothn=4); p.cyl((.08,-.03,.15),.016,.1,'rubber',8)
def pipe_run(p,pts,r=.06,m='paint#8f9a90',flange=True):
    P=[V(a) for a in pts]; Q=[]
    for i,a in enumerate(P):
        if 0<i<len(P)-1:
            d0=(P[i-1]-a).normalized(); d1=(P[i+1]-a).normalized(); k=r*2.2; Q+=[a+d0*k*(1-t)**2+d1*k*t*t for t in(0,.25,.5,.75,1)]
        else: Q.append(a)
    p.tube(Q,r,m,12)
    if flange:
        for a,b in zip(P,P[1:]):
            d=(b-a); L=d.length; e=d.to_track_quat('Z','Y').to_euler(); n=int(L/2.2)
            for i in range(n): p.cyl(a+d*((i+.5)/max(n,1)),r*1.45,.05,m,14,rot=e)
def railing(p,pts,h=1.05,m='paint#c7a02c',post=1.2,toe=True,col=True):
    P=[V(a) for a in pts]
    for a,b in zip(P,P[1:]):
        L=(b-a).length; n=max(1,round(L/post)); up=V((0,0,1))
        for i in range(n+1): q=a.lerp(b,i/n); p.cyl(q+up*h/2,.021,h,m,8)
        for z in(h,h*.55): p.tube([a+up*z,b+up*z],.021,m,8)
        d=(b-a); ang=math.atan2(d.y,d.x)
        if toe: p.box((a+b)/2+up*.06,(L,.008,.12),m,rot=(0,-math.atan2(d.z,math.hypot(d.x,d.y)),ang))
        if col: p.colbox((a+b)/2+up*h/2,(L,.06,h),rot=(0,-math.atan2(d.z,math.hypot(d.x,d.y)),ang))
def stairs(p,rise,run,w,n,m='grate',st='paint#5b6266',rail=True,solid=False):
    """ascends +Y from origin; collision is a ramp"""
    for i in range(n):
        z=rise*(i+1)/n; y=run*(i+.5)/n
        if solid: p.box((0,y,z/2),(w,run/n,z),m)
        else: p.box((0,y,z-.02),(w,run/n+.02,.04),m,.005)
    L=math.hypot(rise,run); a=math.atan2(rise,run)
    if not solid:
        for x in(-1,1): p.box((x*(w/2+.02),run/2,rise/2-.05),(.03,L,.26),st,.004,1,rot=(a,0,0))
    p.colbox((0,run/2+.02,rise/2-.06),(w,L+.1,.12),rot=(a,0,0))
    if rail:
        for x in(-1,1): railing(p,[(x*w/2,0,0),(x*w/2,run,rise)],.98,toe=False)
def ladder(p,h,w=.42,m='paint#c7a02c'):
    for x in(-1,1): p.box((x*w/2,0,h/2),(.05,.02,h),m,.004)
    for i in range(int(h/.3)): p.cyl((0,0,.2+i*.3),.013,w,m,8,'x')
def plant(p,h=.5,n=16,seed=0,m='corn'):
    r=random.Random(seed)
    for i in range(n):
        a=r.random()*6.28; l=h*r.uniform(.6,1.1); w=l*.16; b=r.uniform(.5,1.2)
        def f(u,v,a=a,l=l,w=w,b=b): s=v*l; x=math.sin(v*b)*l*.7; z=math.cos(v*b*.8)*s; q=(u-.5)*w*math.sin(min(1,v*1.02+.08)*pi)**.7; return(math.cos(a)*x-math.sin(a)*q,math.sin(a)*x+math.cos(a)*q,z)
        p.grid(f,2,5,m,uvfn=lambda u,v:(u,v))
def mug(p,c='b9b09a'): p.lathe([(.034,0),(.038,.005),(.038,.09),(.034,.09),(.033,.01),(0,.01)],f'PLAIN_{c}_.3_0',14); p.torus((.05,0,.046),.022,.005,f'PLAIN_{c}_.3_0',10,6,'y')
def papers(p,seed=0):
    r=random.Random(seed)
    for i in range(6): p.box((r.uniform(-.09,.09),r.uniform(-.06,.06),.001+i*.0012),(.21,.297,.001),'cloth#e9e4d2',rot=(0,0,r.uniform(-.5,.5)))
