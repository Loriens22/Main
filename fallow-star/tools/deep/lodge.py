# The lodge: a survey hut, buried to the shoulders, with a front door somebody carried up from below in pieces. Read by pithead.py
l=P('LODGE'); LX,LY,LR=-13.2,-1.0,.35; RL=2.05; HL=7.8; AX=1.75
TR=M.Translation((LX,LY,0))@M.Rotation(LR,4,'Z')
def lw(x,y,z): return tuple(TR@V((x,y,z)))
with l.at(LX,LY,0,rz=LR):
    ang=lambda u:-.42+u*(pi+.84)
    l.grid(lambda u,v:((v-.5)*HL,-RL*math.cos(ang(u)),AX+RL*math.sin(ang(u))),40,26,WH,flip=True)
    for s in(-1,1): # domed ends
        l.lathe([(RL,0),(RL*.97,.22),(RL*.80,.48),(RL*.45,.66),(0,.72)] if s>0 else [(RL,0),(RL*.97,-.22),(RL*.80,-.48),(RL*.45,-.66),(0,-.72)],WH,44,'x',c=(s*HL/2,0,AX),cap=False); l.torus((s*HL/2,0,AX),RL+.03,.055,DK,44,8,'x')
    [l.torus((x,0,AX),RL+.02,.035,ST,44,7,'x') for x in(-1.9,1.9)]; l.colbox((0,0,1.7),(HL+1.0,2*RL,3.4)); l.colbox((0,0,3.0),(HL,2.2,1.9))
    # sand up to its shoulders
    def berm(u,v): # u along and round, v out
        a=2*pi*u; ex=2.6; cx=math.copysign(abs(math.cos(a))**(2/ex),math.cos(a)); sy=math.copysign(abs(math.sin(a))**(2/ex),math.sin(a)); front=max(0,-math.sin(a))*max(0,1-abs(math.cos(a))*1.9); w=3.0*(1-.96*front); x=(HL/2+.35+w*v)*cx; y=(RL-.10+w*v*.95)*sy; hh=(2.35+.30*nz(a,1,0,.9))*(1-.97*min(1,front*1.5)); return(x,y,hh*(1-v)**1.35-.12*v+.10*nz(x,y,2,.8,4)*(1-v)*(1-front))
    l.grid(berm,96,16,SAND,closed_u=True)
    # bags of the same sand, laid like bricks over the top, against the cosmic rays
    for r_,(a,n) in enumerate(((.62,9),(.90,9),(1.18,8),(1.46,9),(1.74,8),(2.02,9),(2.30,9),(2.56,8))):
        for i in range(n):
            x=(i-(n-1)/2)*.86+R(-.04,.04); 
            if a<1.0 and abs(x)<1.55: continue # room for the porch roof
            if abs(x-2.6)<.5 and 1.0<a<1.3: continue # the pipe
            y=-(RL+.13)*math.cos(a); z=AX+(RL+.13)*math.sin(a); l.box((x,y,z),(.84,.62,.27),BAG,.11,3,rot=(pi/2-a+R(-.05,.05),R(-.03,.03),R(-.07,.07)),smooth=True)
    # stove pipe, breather, mast with cups, dish
    l.tube([(2.6,-.75,3.2),(2.6,-.75,4.7)],.13,'castiron',18); l.lathe([(.13,.0),(.17,.02),(.17,.10),(.13,.12)],'castiron',18,c=(2.6,-.75,4.2)); l.lathe([(.0,.30),(.28,.12),(.30,.08),(.05,.14)],'castiron',20,c=(2.6,-.75,4.72),cap=False); [tb(l,(2.6+.12*math.cos(a),-.75+.12*math.sin(a),4.66),(2.6+.2*math.cos(a),-.75+.2*math.sin(a),4.84),.012,DK,5) for a in(0,2.1,4.2)]
    tb(l,(-3.2,.4,3.0),(-3.2,.4,7.2),.045,ST); [tb(l,(-3.2,.4,6.4),(-3.2+2.2*math.cos(a),.4+2.2*math.sin(a),3.2 if math.sin(a)>-.2 else 3.3),.008,ST,5) for a in(.4,2.4,4.5)]
    with l.at(3.0,1.0,4.15,rx=-.7,rz=.9): l.lathe([(0,-.18),(.35,-.13),(.70,.02),(.92,.18),(.93,.20),(.70,.05),(.35,-.10),(0,-.15)],WH,40,cap=False); [tb(l,(.6*math.cos(a),.6*math.sin(a),0),(0,0,.62),.012,ST,5) for a in(.5,2.6,4.7)]; l.cyl((0,0,.62),.07,.14,DK,14)
    tb(l,(3.0,1.0,3.2),(3.0,1.0,4.0),.07,ST,12)
    # ---- the porch
    PY=-2.62; WY=-2.55
    l.box((0,-3.35,.17),(3.3,2.1,.12),WD,.01); [l.box((-1.62+.155*i+.08,-3.35,.236),(.145,2.1,.03),WD,.006,1) for i in range(21)]; l.colbox((0,-3.35,.02),(3.3,2.1,.46)); l.box((0,-4.40,.10),(2.0,.42,.10),WD,.01); l.colbox((0,-4.45,.0),(2.0,.5,.26))
    l.box((0,-2.2,1.65),(2.7,.75,2.95),'planks#cbbf9e',.02,2); l.colbox((0,-2.2,1.6),(2.7,.8,3.0)); [l.box((0,WY-.03,.45+.17*k),(2.72,.03,.155),'siding#cfc4a4',.006,1,rot=(-.06,0,0)) for k in range(16)] if False else l.grid(lambda u,v:((u-.5)*2.72,WY-.035,.25+2.85*v),2,2,'siding#cfc4a4')
    for s in(-1,1): l.box((s*1.33,WY-.05,1.65),(.12,.14,2.9),WH,.01); l.box((s*1.45,-4.2,1.55),(.12,.12,2.65),WH,.015,2); [tb(l,(s*1.45,-4.2,2.4),(s*1.45,-3.75,2.78),.03,WH,6)]; l.colbox((s*1.45,-4.2,1.4),(.16,.16,2.6))
    # the little roof
    for s in(-1,1): l.grid(lambda u,v,s=s:(s*1.95*v,-4.62+2.35*u,3.62-.86*v),6,6,'shingle#7a4a36',flip=s<0); l.grid(lambda u,v,s=s:(s*1.95*v,-4.62+2.35*u,3.57-.86*v),2,2,WD,flip=s>0); l.box((s*.975,-4.62,3.16),(2.14,.05,.17),WH,.01,1,rot=(0,s*.415,0)); l.box((s*1.90,-3.45,2.76),(.07,2.3,.10),WH,.01)
    l.poly([(-1.75,2.80),(1.75,2.80),(0,3.52)],'siding#cfc4a4',.02,'y') if False else l.grid(lambda u,v:((u-.5)*3.4*(1-v)+0,-4.30,2.80+.74*v),2,8,'siding#cfc4a4')
    l.lathe([(0,.0),(.16,.0),(.17,.02),(.17,.05)],BS,28,'y',c=(0,-4.33,3.08),rot=(0,0,pi)); word(l,'118',(0,-4.375,3.08),.22,.11,True)
    [l.box((-1.2+.30*i,-4.66,2.86-.0*i),(.13,.012,.17),['cloth#a8322a','cloth#d8b04a','cloth#3f6a7a','cloth#d8d0ba'][i%4],0,1,rot=(0,R(-.15,.15),0)) for i in range(9)]; tb(l,(-1.55,-4.66,2.96),(1.55,-4.66,2.96),.006,CR,5)
    # ---- the door: a proper one
    DG='paint#24503c'; dz=.25; l.box((0,WY-.06,dz+1.10),(1.10,.10,2.24),WH,.01); l.box((0,WY-.085,dz+1.02),(.94,.09,2.02),DG,.008,2)
    for x in(-.22,.22):
        for z,hh in((dz+.45,.62),(dz+1.42,.74)): l.box((x,WY-.128,z),(.34,.02,hh),DG,.012,2); l.box((x,WY-.14,z),(.24,.02,hh-.10),DG,.010,2)
    l.box((0,WY-.075,dz+2.13),(.86,.07,.16),'EMIT_ffcf8a_3',0); [l.box((x,WY-.115,dz+2.13),(.02,.03,.18),WH,.003) for x in(-.29,0,.29)]; l.box((0,WY-.10,dz+2.03),(1.02,.10,.05),WH,.006); l.box((0,WY-.14,dz+.02),(1.04,.18,.05),'slate',.008)
    word(l,'118A',(0,WY-.156,dz+1.88),.34,.115); l.lathe([(0,.0),(.032,.005),(.036,.03),(.022,.05),(0,.055)],BS,18,'y',c=(-.37,WY-.135,dz+.98),rot=(0,0,pi)); l.lathe([(0,0),(.05,0),(.05,.01)],BS,18,'y',c=(-.37,WY-.135,dz+.98),rot=(0,0,pi)); l.box((0,WY-.142,dz+.94),(.34,.018,.105),BS,.006,2)
    l.lathe([(0,.0),(.055,.0),(.05,.03),(0,.04)],BS,20,'y',c=(0,WY-.14,dz+1.54),rot=(0,0,pi)); l.tube([(-.05,WY-.17,dz+1.52),(-.055,WY-.19,dz+1.42),(0,WY-.195,dz+1.36),(.055,WY-.19,dz+1.42),(.05,WY-.17,dz+1.52)],.012,BS,8,smoothn=4) # the knocker
    # the mat, the boots of those who went and of the one who did not, milk bottles put out, umbrella
    l.box((0,-3.05,.262),(1.05,.62,.028),'coir',.008); l.grid(lambda u,v:((u-.5)*.86,-3.05+(v-.5)*.24,.2775),1,1,'DECAL_UPSTAIRS',uvfn=lambda u,v:(u,v))
    def boot(x,y,rz,c,s=1.,lean=0):
        with l.at(x,y,.25,rx=lean,rz=rz,sc=s):
            for q in(-.06,.06): l.grid(lambda u,v,q=q:(q+(.048-.004*v)*math.cos(2*pi*u),.0+(.060-.004*v)*math.sin(2*pi*u),.06+.24*v),14,5,c,closed_u=True); l.box((q,-.055,.055),(.098,.27,.10),c,.04,3); l.box((q,-.055,.012),(.104,.28,.024),RB_,.006); l.torus((q,0,.30),.046,.008,RB_,14,5)
    RB_='rubber'; boot(1.05,-2.95,.15,'boot#5a3c2a'); boot(1.05,-3.42,-.05,'boot#3f3a34'); boot(1.02,-3.88,.3,'boot#6a4a30',.92)
    for i,(x,y) in enumerate(((-1.12,-2.86),(-1.0,-2.98),(-1.16,-3.05))): l.lathe([(0,0),(.042,0),(.045,.02),(.045,.15),(.022,.21),(.022,.25),(.026,.262),(.018,.262),(.016,.21),(.038,.145),(.038,.02),(0,.015)],'GLASS_clear',22,c=(x,y,.25),cap=False)
    l.box((-1.10,-2.98,.262),(.2,.0,.0),CR) if False else l.tube([(-1.0,-2.98,.50),(-1.0,-2.97,.62)],.022,CR,8); l.lathe([(0,0),(.085,0),(.10,.40),(.105,.41),(.095,.41),(.08,.02),(0,.02)],'castiron',22,c=(-1.15,-3.75,.25),cap=False)
    with l.at(-1.15,-3.75,.30,rx=.12,ry=-.10): l.lathe([(.012,0),(.03,.12),(.05,.40),(.045,.62),(.02,.72)],'cloth#22262e',9,smooth=False); tb(l,(0,0,-.02),(0,0,.84),.008,WD2,7); l.tube([(0,0,.84),(0,0,.90),(.03,0,.94),(.07,0,.91),(.07,0,.86)],.013,WD2,8,smoothn=4)
    # lamp over the door
    l.tube([(.80,WY-.05,2.30),(.80,WY-.24,2.36),(.80,WY-.30,2.28)],.014,DK,8,smoothn=3); l.lathe([(.02,.20),(.10,.14),(.115,.12)],DK,18,c=(.80,WY-.30,2.06),cap=False); l.lathe([(0,-.02),(.05,.0),(.075,.06),(.07,.13),(0,.14)],'EMIT_ffd9a0_8',18,c=(.80,WY-.30,2.04)); [tb(l,(.80+.085*math.cos(a),WY-.30+.085*math.sin(a),2.19),(.80+.06*math.cos(a),WY-.30+.06*math.sin(a),2.02),.006,DK,5) for a in np.linspace(0,2*pi,7)[:-1]]
    # round windows, each with a curtain and something behind it
    for wx in(-2.75,2.75):
        a=.30; wy=-(RL+.20)*math.cos(a); wz=AX+(RL+.20)*math.sin(a)
        with l.at(wx,wy,wz,rx=-a):
            l.lathe([(.50,.30),(.50,.0)],WH,40,'y',cap=False); l.torus((0,.20,0),.52,.03,DK,40,8,'y')
            l.lathe([(.40,.0),(.52,.0),(.53,-.05),(.50,-.10),(.42,-.11),(.40,-.06)],BS,40,'y',cap=False); bolts(l,(0,-.11,0),14,.47,'y',.018)
            l.lathe([(0,.13),(.42,.13)],'EMIT_ffbf78_1.7',30,'y',cap=False); l.lathe([(.42,.13),(.41,-.02)],'cabin#8f8a7c',36,'y',cap=False)
            for s in(-1,1): l.grid(lambda u,v,s=s:(s*(.40-.27*u*(1-.55*math.sin(pi*(.18+.72*v)))),.085-.018*math.sin(u*26),(-.40+.78*v)*math.sqrt(max(.02,1-(.62*(1-u)+.12)**2))),30,12,'felt#8a2f26',flip=s>0)
            if wx<0: l.lathe([(0,-.30),(.10,-.30),(.125,-.24),(.11,-.14),(.05,-.09),(0,-.08)],'PLAIN_16100c_.8_0',18,c=(.03,.06,0)); l.tube([(-.06,.06,-.22),(-.15,.06,-.18),(-.17,.06,-.11)],.016,'PLAIN_16100c_.8_0',7,smoothn=3); l.torus((.03,.06,-.10),.08,.010,'PLAIN_16100c_.8_0',14,5,'y',a0=0,a1=pi)
            else: [l.box((-.02+.02*k,.06,-.31+.030*k),(.30-.02*k,.12,.024),'PLAIN_16100c_.8_0',.003,1,rot=(0,0,.1*k)) for k in range(4)]; l.lathe([(0,0),(.035,0),(.036,.08),(.030,.08),(.030,.01),(0,.01)],'PLAIN_16100c_.8_0',14,c=(.02,.06,-.19)); l.tube([(.05,.06,-.12),(.13,.06,.06)],.006,'PLAIN_16100c_.8_0',5)
        l.lathe([(0,.0),(.42,.0)],'GLASS_clear',30,'y',c=lw_(wx,wy,wz,a) if False else (wx,wy-.045,wz+.0),rot=(-a,0,0),cap=False)
    # ---- the garden: helmets that were not needed for the way home
    GX=-3.0; l.box((GX,-3.55,.62),(2.5,.46,.06),WD,.01); [l.box((GX+s*1.05,-3.55,.30),(.08,.40,.60),WD,.01) for s in(-1,1)]; l.colbox((GX,-3.55,.35),(2.5,.5,.72))
    for i in range(3):
        x=GX-.82+.82*i
        with l.at(x,-3.55,.65,rz=[.2,-.35,.1][i]):
            l.lathe([(0,.0),(.19,.0),(.21,.03),(.21,.09),(.18,.11)],DK,28,cap=False); l.lathe([(.185,.10),(.0,.105)],'soil',22,cap=False)
            l.grid(lambda u,v:((.205*math.cos(pi*.5+(u-.5)*3.9)*math.sin(.25+v*2.0)) ,.205*math.sin(pi*.5+(u-.5)*3.9)*math.sin(.25+v*2.0),.27+.205*math.cos(.25+v*2.0)),24,16,[WH,'hull#c8a24a','hull#7f97a0'][i]); l.lathe([(0,.475),(.05,.472),(.055,.465)],DK,20,cap=False)
            l.grid(lambda u,v:(.200*math.cos(-pi*.5+(u-.5)*2.45)*math.sin(.55+v*1.6),.200*math.sin(-pi*.5+(u-.5)*2.45)*math.sin(.55+v*1.6),.27+.200*math.cos(.55+v*1.6)),16,12,'GLASS_clear',flip=True); l.lathe([(0,.0),(.03,.004)],'EMIT_ff9fd0_4',12,c=(0,.03,.452),rot=(pi,0,0))
            n=[5,7,6][i]; st=[(.02,0,.10),(.03,.01,.22),(-.01,-.01,.36)]; l.tube(st,.006,'PLAIN_4a6a2a_.7_0',6,smoothn=4)
            for k in range(n*3):
                a=k*2.4; z=.13+.21*k/(n*3); r=.045+.05*math.sin(k*1.7)**2; q0=V((.02*math.cos(a),.02*math.sin(a),z)); d=V((math.cos(a),math.sin(a),.5-.6*(k%2))); sd=V((-math.sin(a),math.cos(a),0)); l.grid(lambda u,v:tuple(q0+d*(r*2*v)+sd*((u-.5)*.075*math.sin(pi*min(1,v+.08)))+V((0,0,-.05*v*v))),3,4,['PLAIN_4f7a2f_.7_0','PLAIN_5f8a35_.7_0','PLAIN_3f6a3a_.7_0'][i]); l.grid(lambda u,v:tuple(q0+d*(r*2*v)+sd*((u-.5)*.075*math.sin(pi*min(1,v+.08)))+V((0,0,-.05*v*v-.001))),3,4,'PLAIN_3f5a26_.8_0',flip=True)
            if i!=1: [l.lathe([(0,-.022),(.018,-.014),(.024,0),(.018,.016),(0,.020)],'PLAIN_c8321f_.25_0' if (k+i)%3 else 'PLAIN_d88a2a_.25_0',12,c=(.075*math.cos(k*2+i),.075*math.sin(k*2+i)-.02,.17+.035*k)) for k in range(4)]
    # ---- a game of chess with whoever is downstairs. They answer with a pin through the paper
    with l.at(3.4,-4.5,0,rz=-.25):
        l.lathe([(0,.70),(.42,.70),(.43,.72),(.42,.74),(0,.74)],WD,32); l.tube([(0,0,0),(0,0,.70)],.035,DK,10); [tb(l,(0,0,.16),(.30*math.cos(a),.30*math.sin(a),.01),.022,DK,7) for a in(.3,2.4,4.5)]; l.colbox((0,0,.38),(.8,.8,.76)); l.box((0,0,.752),(.50,.50,.022),WD2,.004)
        [l.box((-.196+.056*i,-.196+.056*j,.7645),(.056,.056,.003),CR if (i+j)%2 else 'PLAIN_3a2418_.6_0',0) for i in range(8) for j in range(8)]
        def man(i,j,c,h_,pin=False):
            x=-.196+.056*i; y=-.196+.056*j
            if pin: l.tube([(x,y,.70),(x+.006,y,.766+h_)],.0035,ST,6); l.lathe([(0,-.014),(.011,-.009),(.0145,0),(.011,.009),(0,.014)],c,14,c=(x+.006,y,.766+h_))
            else: l.lathe([(0,0),(.019,0),(.019,.006),(.009,.014),(.007,h_*.6),(.013,h_*.68),(.011,h_*.9),(0,h_)],c,14,c=(x,y,.766))
        [man(i,1 if i not in(3,4) else 3,'slip#ece4d0',.045) for i in range(8)]; [man(i,0,'slip#ece4d0',[.06,.065,.07,.09,.095,.07,.065,.06][i]) for i in(0,2,3,4,5,7)]; man(5,2,'slip#ece4d0',.065); [man(i,[6,6,5,4,6,6,5,6][i],'PLAIN_a8231f_.12_0',.05,True) for i in range(8)]; [man(i,7,['PLAIN_1a2a6a_.12_0','PLAIN_2a6a3a_.12_0'][i%2],.085+.02*(i in(3,4)),True) for i in range(8) if i!=6]
        with l.at(-.95,.05,0,rz=pi/2+.1): # his chair
            for sx in(-1,1): tb(l,(sx*.24,-.24,0),(sx*.24,.26,.45),.013,ST); tb(l,(sx*.24,.24,0),(sx*.24,-.28,.45),.013,ST); tb(l,(sx*.24,-.28,.45),(sx*.24,-.42,.92),.013,ST)
            l.grid(lambda u,v:((u-.5)*.48,-.26+.5*v,.44-.05*math.sin(v*pi)*math.sin(u*pi)),8,8,'canvas#3f5a5a'); l.grid(lambda u,v:((u-.5)*.48,-.26+.5*v,.436-.05*math.sin(v*pi)*math.sin(u*pi)),8,8,'canvas#3f5a5a',flip=True); l.grid(lambda u,v:((u-.5)*.48,-.31-.10*v+.03*math.sin(u*pi),.55+.36*v),8,8,'canvas#3f5a5a'); l.grid(lambda u,v:((u-.5)*.48,-.314-.10*v+.03*math.sin(u*pi),.55+.36*v),8,8,'canvas#3f5a5a',flip=True)
        # the other seat is a thimble
        l.lathe([(0,.52),(.12,.515),(.18,.48),(.205,.42),(.245,.06),(.265,.05),(.27,.02),(.262,0),(.24,0)],'PLAIN_b8b4a8_.28_1',44,c=(.86,-.05,0),cap=False); [l.cyl((.86+(.247-.105*(z_-.10))*1.0*math.cos(a+.07*k)+.0,-.05+(.247-.105*(z_-.10))*math.sin(a+.07*k),z_),.011,.012,'PLAIN_6a665c_.5_1',7,rot=(0,pi/2,a+.07*k)) for k,z_ in enumerate(np.arange(.14,.42,.045)) for a in np.linspace(0,2*pi,31)[:-1]]; l.colbox((.86,-.05,.26),(.44,.44,.52))
# ---- a path between coat pins, with wool strung along it
def pin(x,y,h_,c,lx=0,ly=0): a=V((x,y,-.2)); b=V((x+lx,y+ly,h_)); tb(l,a,b,.020,'PLAIN_c4c8cc_.18_1',9); l.lathe([(0,-.12),(.075,-.095),(.115,-.03),(.115,.03),(.075,.095),(0,.12)],c,24,c=tuple(b+V((0,0,.08)))); l.colbox((x+lx/2,y+ly/2,h_/2),(.10,.10,h_)); return b-V((0,0,.16))
COLS=['PLAIN_a8231f_.10_0','PLAIN_1a3a7a_.10_0','PLAIN_e0d8c0_.10_0','PLAIN_1f5a3a_.10_0','PLAIN_d89a2a_.10_0','PLAIN_1a1a1e_.10_0']; PT=[(-5.2,-10.6),(-7.4,-10.0),(-9.6,-9.0),(-11.4,-7.6)]; PU=[(-4.2,-8.0),(-6.4,-7.4),(-8.4,-6.6),(-10.0,-5.6)]
for j,Q in enumerate((PT,PU)):
    prev=None
    for i,(x,y) in enumerate(Q):
        b_=pin(x,y,1.25+.12*nz(i,j,1,.9),COLS[(i*2+j*3)%6],R(-.07,.07),R(-.07,.07))
        if prev is not None: m=(prev+b_)/2-V((0,0,.30)); l.tube([tuple(prev),tuple((prev*3+b_)/4-V((0,0,.21))),tuple(m),tuple((prev+b_*3)/4-V((0,0,.21))),tuple(b_)],.022,'felt#b8402e',7,smoothn=4)
        if i in(0,3): l.torus(tuple(b_+V((0,0,.02))),.036,.022,'felt#b8402e',12,6)
        prev=b_
[l.box((x,y,.0),(.72,.50,.09),'slate#a88a7a',.05,2,rot=(R(-.03,.03),R(-.03,.03),R(-.5,.5))) for x,y in((-5.0,-9.2),(-6.1,-8.9),(-7.2,-8.5),(-8.2,-8.1),(-9.2,-7.5),(-10.1,-6.9),(-10.9,-6.4),(-11.5,-5.9))]
# ---- the washing: one sock, four metres twenty
HA=at(1,-1,5.5); HB=V((14.2,-3.4,5.7)); tb(l,(14.2,-3.4,-.3),(14.25,-3.4,5.9),.055,WD2,10); tb(l,(14.2,-3.4,5.6),(16.0,-2.6,0),.010,'PLAIN_b8a888_.9_0',5); l.box((14.25,-3.4,5.62),(.10,1.5,.10),WD2,.015); l.colbox((14.2,-3.4,1.5),(.14,.14,3.0)); MID=(HA+HB)/2-V((0,0,.45)); l.tube([tuple(HA),tuple((HA*3+HB)/4-V((0,0,.34))),tuple(MID),tuple((HA+HB*3)/4-V((0,0,.34))),tuple(HB)],.030,'PLAIN_b8a888_.9_0',7,smoothn=5)
so=P('A_sock',tuple(MID)); ln=(HB-HA); LA=math.atan2(ln.y,ln.x)
with so.at(0,0,0,rz=LA):
    PATH=[V((.0,0,-.10)),V((0,0,-.9)),V((-.02,0,-1.8)),V((-.02,0,-2.5)),V((.08,0,-3.05)),V((.42,0,-3.42)),V((.95,0,-3.52)),V((1.55,0,-3.50)),V((1.95,0,-3.46))]
    from scipy.interpolate import CubicSpline as CS; T_=np.linspace(0,1,len(PATH)); cx=CS(T_,[q.x for q in PATH]); cz=CS(T_,[q.z for q in PATH]); 
    def sock(u,v,o=0.):
        v=min(v,.999); d=V((float(cx(v,1)),0,float(cz(v,1)))).normalized(); n=V((-d.z,0,d.x)); w=float(np.interp(v,[0,.03,.2,.5,.62,.75,.9,.97,1],[.60,.62,.60,.52,.56,.50,.46,.32,.03]))*(1+.012*math.sin(u*2*pi*26)); th=float(np.interp(v,[0,.1,.5,.8,1],[.13,.17,.20,.22,.02])); a=2*pi*u; return tuple(V((float(cx(v)),0,float(cz(v))))+n*((w-o)*math.cos(a))+V((0,(th-o)*math.sin(a)+.05*math.sin(v*9),0)))
    SM=lambda a,b,m,n=8: so.grid(lambda u,v:sock(u,a+(b-a)*v),64,n,m,closed_u=True,flip=True)
    SM(0,.085,'felt#e8dcc0',6); SM(.085,.13,'felt#a8382c',3); SM(.13,.17,'felt#e8dcc0',3); SM(.17,.21,'felt#a8382c',3); SM(.21,.53,'felt#a8382c',14); SM(.53,.70,'felt#e8dcc0',10); SM(.70,.90,'felt#a8382c',10); SM(.90,1.,'felt#e8dcc0',8); so.grid(lambda u,v:sock(u,.10*v,.03),64,4,'felt#5a1f18',closed_u=True)
    for i in range(9): so.tube([sock(.70+.012*i,.585-.02*k,-.012) for k in range(-2,3)],.010,'felt#3f6a7a',5); so.tube([sock(.70+.024*k,.545+.0095*i,-.016) for k in range(5)],.010,'felt#3f6a7a',5) # his darning, in the wrong blue
    for s in(-.42,.42): # pegs to match
        for q in(-1,1): so.box((s,q*.055,-.10),(.13,.075,.72),'wood#c8a070',.02,2,rot=(q*.05,0,0)); so.torus((s,0,-.02),.085,.018,ST,14,6,'x')
