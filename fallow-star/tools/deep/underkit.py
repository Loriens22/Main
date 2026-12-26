"""Things small enough for DORMOUSE's arm, under Lyravia: post with wings on, what the graft is made of, what JUNIPER has lost, tea, soap, and money that would grow if one let it. Metres, z up, origin on the floor. Each part is K_<name>. underkit.py [look [only=a,b]]"""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
from bigkit import *
from sculpt import ss
random.seed(61); PARTS=[]
C_=lambda h,r=.6,m=0:f'PLAIN_{h}_{r}_{m}'
BS='brass#e0b860'; BO='brass#a87a3a'; ST='steel'; DK='darkmetal'; ORG='paint#e07a1e'; WHT='paint#ece6d6'; WD='wood#8a5c38'; WDL='wood#c8a06a'; HM='hemp#d8c8a0'; PAP=C_('ece2c8','.8'); BRK='bark#8a6a4a'; NUT='leather#7a4a26'; GR=C_('5a8a3a','.5'); GRL=C_('8ab858','.5'); LIN='linen#e8dfc8'; GL='GLASS_e8f4ff'
_tube=Part.tube
def tube(s,pts,r,m,k=8,closed=False,smoothn=0,cap=True): # a radius for every point, where a list is given
    if not isinstance(r,(list,tuple,np.ndarray)): return _tube(s,pts,r,m,k,closed,smoothn,cap)
    keep=[]; sw=s._sweep; s._sweep=lambda pr,*a:sw([(q,float(np.interp(i/(len(pr)-1)*(len(r)-1),range(len(r)),r))) for i,(q,_) in enumerate(pr)],*a)
    try: return _tube(s,pts,0.,m,k,closed,smoothn,cap)
    finally: del s._sweep
Part.tube=tube
def K(n): CUR[0]=None; p=Part('K_'+n,origin=(len(PARTS)*6,0,0)); PARTS.append(p); return p
def ball(p,c,r,m,n=16,s=(1,1,1),f=None,**k): # f(th, z -1..1) -> factor
    def g(u,v): a=u*2*pi; e=(v-.5)*pi; q=1 if f is None else f(a,math.sin(e)); return(c[0]+q*r*s[0]*math.cos(e)*math.cos(a),c[1]+q*r*s[1]*math.cos(e)*math.sin(a),c[2]+q*r*s[2]*math.sin(e))
    p.grid(g,n,max(6,n//2),m,closed_u=True,**k)
def string(p,pts,r=.006,m=HM,n=5): p.tube(pts,r,m,n,smoothn=4)
def leaf(p,o,d,up,L,W_,m,m2=None,curl=.2,cup=.12,n=9,wav=0.,tip=1.6,rib=True,t=.004,bite=0): # a leaf from o along d, its face to up
    o,d,up=V(o),V(d).normalized(),V(up); s=d.cross(up).normalized(); up=s.cross(d).normalized()
    def f(u,v,k=0.): x=(u-.5)*2; w=W_*math.sin(pi*min(1,(v*.97+.03))**(1/tip))**.8*.5*(1-bite*(.5+.5*math.sin(v*41))*abs(x)); q=o+d*(L*v*(1-.12*curl*v))+s*(x*w)+up*(-L*curl*v*v+cup*w*x*x*2+wav*W_*math.sin(v*17+x*2)*abs(x)*.3+k); return tuple(q)
    p.grid(lambda u,v:f(u,v,t),6,n,m,tile=.5); p.grid(lambda u,v:f(u,v,-t),6,n,m2 or m,flip=True,tile=.5)
    if rib:
        p.tube([f(.5,v,t*1.2) for v in np.linspace(0,.96,n)],W_*.018+.0015,m2 or m,5)
        for i in range(1,5):
            for q in(.5,-.5): v=i*.17; p.tube([f(.5,v,t*1.3),f(.5+q*.45,v+.09,t*1.3),f(.5+q*.85,v+.15,t*1.3)],W_*.008+.0008,m2 or m,4)
def tag(p,c,w,h,text,rx=0,rz=0,m=PAP): # a luggage label, hole and all
    with p.at(*c,rx=rx,rz=rz):
        p.poly([(-w/2,-h/2),(w/2-.02,-h/2),(w/2,-h/4),(w/2,h/4),(w/2-.02,h/2),(-w/2,h/2)],m,.004); p.torus((w/2-.022,0,.005),.010,.0035,BS,14,6)
        p.grid(lambda u,v:(-w/2+.012+u*(w-.06),-h*.36+v*h*.72,.0062),2,1,'DECAL_'+text,uvfn=lambda u,v:(u,v))
def jar(p,r,h,fill,lid=BS,neck=.72): # glass, and what is in it
    p.lathe([(0,.004),(r*.93,.004),(r,.03),(r,h*.74),(r*neck,h*.86),(r*neck,h)],GL,30,cap=False); p.lathe([(0,.015),(r*.90,.015),(r*.95,.035),(r*.95,h*.62),(0,h*.625)],fill,26)
    p.lathe([(0,h+.045),(r*.70,h+.045),(r*(neck+.05),h+.03),(r*(neck+.05),h-.035),(r*neck,h-.035)],lid,30,cap=False)
    for i in range(30): a=i*2*pi/30; p.box((r*(neck+.05)*math.cos(a),r*(neck+.05)*math.sin(a),h),(.007,.007,.05),lid,0,1,rot=(0,0,a))
def ridged(p,c,r,m,k,amp,n=36,s=(1,1,1),pw=.7): ball(p,c,r,m,n,s,lambda a,z:1+amp*(abs(math.sin(a*k/2))**pw-.6)*(1-z*z)**.4+.03*math.sin(z*13+a*3))
# ================================================================ post for upstairs: a seed with a wing, and an address
p=K('crate'); ridged(p,(0,0,.20),.19,NUT,12,.07,40,(1.35,.9,1.)); p.lathe([(0,.06),(.05,.05),(.07,.0),(.055,-.03)],BRK,14,c=(-.25,0,.20),axis='x')
def wing(u,v,k=0.): x=.14+1.02*v; w=(.10+.34*math.sin(pi*min(1,v*.86+.10))**.75); y=(u-.62)*w*1.5; return(x*.80,y,.23+.50*v**1.35+.05*math.sin(v*7+u*3)-.10*(u-.5)**2+k)
p.grid(lambda u,v:wing(u,v),14,22,C_('d8b878','.55'),smooth=True); p.grid(lambda u,v:wing(u,v,-.006),14,22,C_('c09a5a','.6'),flip=True)
for i in range(11): u=.02+.96*i/10; p.tube([wing(.62+(u-.62)*min(1,.15+t*1.1),t,.004) for t in np.linspace(.02,.97,12)],.0045 if i!=6 else .011,C_('9a6a34','.6'),5)
for z in(-.09,.07): p.tube([(z*1.2+.0,.178*math.cos(a)*(1-.1*abs(z)),.20+.198*math.sin(a)) for a in np.linspace(0,2*pi,25)],.007,HM,6)
string(p,[(-.09,-.17,.24),(-.13,-.24,.19),(-.10,-.29,.08)]); tag(p,(-.02,-.32,.03),.22,.11,'UPSTAIRS',rx=.25,rz=.2)
# ---- a thing for listening: an ear trumpet on three legs, a dial, and a fur hat against the draught
p=K('mic')
for i in range(3): a=i*2*pi/3+.5; e=(.30*math.cos(a),.30*math.sin(a),.0); p.tube([(.03*math.cos(a),.03*math.sin(a),.46),(.17*math.cos(a),.17*math.sin(a),.22),e],[.013,.011,.009],BO,8); ball(p,e,.020,'rubber',10); p.cyl((.10*math.cos(a),.10*math.sin(a),.335),.017,.03,BS,10,rot=(0,.5,a))
p.cyl((0,0,.47),.05,.06,BS,20,bev=.006); p.box((0,.02,.58),(.17,.14,.16),WD,.012,2)
for s in(-1,1): p.box((s*.082,.02,.58),(.012,.15,.17),BS,.003,1)
p.cyl((0,-.052,.60),.052,.018,BS,26,axis='y',bev=.004); p.cyl((0,-.063,.60),.044,.004,WHT,26,axis='y'); p.box((.008,-.067,.612),(.004,.003,.042),C_('a02018','.5'),0,1,rot=(0,.4,0)); [p.box((.037*math.sin(a),-.0665,.60+.037*math.cos(a)),(.003,.002,.010),C_('1a1612','.6'),0,1,rot=(0,a,0)) for a in np.linspace(-1.9,1.9,9)]
H=[(0,.05,.66),(0,.06,.80),(0,.02,.93),(0,-.10,1.02),(0,-.26,1.05)]; p.tube(H,[.018,.022,.030,.046,.072],BS,18,smoothn=4,cap=False); p.lathe([(.070,0),(.10,.05),(.155,.095),(.24,.125),(.248,.128),(.240,.117),(.155,.082),(.095,.035),(.06,-.02)],BS,40,axis='y',c=(0,-.25,1.05),rot=(0,0,pi),cap=False); p.torus((0,-.378,1.05),.244,.007,BO,40,8,axis='y')
ball(p,(0,.05,.70),.035,BO,14); 
for i in range(80): a=i*2.39996; r=.055*math.sqrt(i/80); p.tube([(r*math.cos(a),-.27,1.05+r*math.sin(a)),(r*1.5*math.cos(a),-.33-.02*math.cos(i),1.05+r*1.5*math.sin(a))],[.005,.002],C_('b8a888','.95'),4)
# ---- JUNIPER's log: a drum of tape in an orange case that would survive the end of the world
p=K('tape'); p.cyl((0,0,.16),.20,.24,ORG,8,axis='y',bev=.018,rot=(0,pi/8,0)); 
for s in(-1,1): p.cyl((0,s*.128,.16),.155,.020,DK,32,axis='y',bev=.004); p.torus((0,s*.139,.16),.12,.007,ST,32,6,axis='y'); [p.cyl((.135*math.cos(a),s*.140,.16+.135*math.sin(a)),.010,.010,ST,8,axis='y') for a in np.arange(6)*pi/3]
for s in(-1,1):
    for k in range(3): p.cyl((.055*math.cos(k*2.094+.4),s*.140,.16+.055*math.sin(k*2.094+.4)),.030,.006,C_('14120f','.7'),18,axis='y')
    p.cyl((0,s*.142,.16),.020,.014,BS,14,axis='y')
p.tube([(-.11,0,.33),(-.11,0,.41),(-.06,0,.44),(.06,0,.44),(.11,0,.41),(.11,0,.33)],.014,'rubber',9,smoothn=3); [p.box((x,0,.345),(.05,.07,.025),DK,.005,1) for x in(-.11,.11)]
p.grid(lambda u,v:(-.075+.15*u,-.05+.1*v,.3465),2,1,'DECAL_JUNIPER',uvfn=lambda u,v:(u,v)); [p.box((x,0,.0),(.05,.24,.03),'rubber',.006,1) for x in(-.09,.09)]
# ================================================================ small change: five kinds of seed
p=K('seed0'); ball(p,(0,0,.16),.13,'leather#9a6a2a',26,(1,1,1.35)); p.lathe([(.0,.355),(.012,.35),(.0,.36)],BRK,10); ball(p,(0,0,.24),.150,BRK,30,(1,1,.62),lambda a,z:1+.05*math.sin(a*14+z*18)*math.sin(z*22)); p.tube([(0,0,.32),(.01,0,.38),(.04,.01,.43)],[.016,.013,.018],BRK,8,smoothn=3); p.lathe([(0,-.018),(.012,-.01),(.02,.01)],NUT,8)
p=K('seed1')
for s in(-1,1):
    ball(p,(s*.07,0,.09),.075,GRL,18,(1.2,.75,1)); g=lambda u,v,k=0.,s=s:(s*(.10+.42*v),(u-.35)*(.06+.20*math.sin(pi*(v*.85+.1))**.8),.10+.22*v**1.2+.02*math.sin(v*8)+k); p.grid(lambda u,v:g(u,v),8,14,C_('d8a858','.5'),flip=s>0); p.grid(lambda u,v:g(u,v,-.005),8,14,C_('b88438','.55'),flip=s<0); [p.tube([g(.35+(i/6-.35)*min(1,.2+t),t,.003) for t in np.linspace(.05,.96,9)],.0032,C_('8a5a24','.6'),4) for i in range(7)]
p.tube([(0,0,.10),(0,.01,.20),(.02,.02,.27)],.009,BRK,6,smoothn=3)
p=K('seed2'); pod=lambda u,v,k=0.:(-.34+.68*v,(.02+.075*math.sin(pi*(v*.92+.04))**.6)*math.cos(-.15*pi+1.3*pi*u)*(1+k),.085+.10*(v-.5)**2*2-(.02+.075*math.sin(pi*(v*.92+.04))**.6)*math.sin(-.15*pi+1.3*pi*u)*(1+k)); p.grid(lambda u,v:pod(u,v),14,24,GR,flip=True); p.grid(lambda u,v:pod(u,v,-.09),14,24,C_('d8e8b0','.6'))
for i,x in enumerate((-.22,-.11,0,.11,.21)): ball(p,(x,0,.095+.2*(x/.68)**2),.044*(1-.8*abs(x)),['PLAIN_c23a5a_.25_0','PLAIN_7a2a6a_.25_0','PLAIN_d85a4a_.25_0','PLAIN_8a3a7a_.25_0','PLAIN_c8406a_.25_0'][i],16,(1.15,.9,.95))
p.tube([(.34,0,.13),(.39,0,.16),(.42,.01,.22)],[.012,.010,.013],GR,7,smoothn=3)
p=K('seed3'); p.tube([(0,0,0),(.01,0,.12),(0,0,.24)],[.013,.012,.016],C_('a89a78','.7'),8,smoothn=3); ridged(p,(0,0,.34),.11,C_('b8a884','.6'),10,.05,34,(1,1,1.08)); p.lathe([(.0,.0),(.125,.018),(.118,.030),(.0,.022)],C_('8a7a5a','.7'),30,c=(0,0,.445)); [p.tube([(0,0,.470),(.06*math.cos(a),.06*math.sin(a),.482),(.118*math.cos(a),.118*math.sin(a),.476)],.006,C_('6a5a3e','.8'),5) for a in np.arange(10)*pi/5]; [p.box((.104*math.cos(a),.104*math.sin(a),.428),(.012,.026,.02),C_('1c1610','.9'),0,1,rot=(0,0,a)) for a in np.arange(10)*pi/5]
p=K('seed4'); ball(p,(0,0,.17),.095,C_('8a5a2a','.8'),20)
for i in range(110): z=1-2*(i+.5)/110; a=i*2.39996; r=math.sqrt(1-z*z); d=V((r*math.cos(a),r*math.sin(a),z)); o=V((0,0,.17)); q=o+d*.165; h=V((-math.sin(a),math.cos(a),.3)); p.tube([tuple(o+d*.09),tuple(o+d*.14),tuple(q),tuple(q+h*.018+d*.004),tuple(q+h*.026-d*.012)],[.0065,.004,.003,.0026,.001],C_('b87a34','.55'),4)
# ================================================================ what the graft is made of
def heart(p,c,s=1.):
    x,y,z=c; ridged(p,(x,y,z+.30*s),.27*s,'leather#5a3420',9,.10,54,(1,1,1.18),.6)
    for i in range(9): a=i*2*pi/9; p.tube([(lambda q:(x+.27*s*q*math.cos(e)*math.cos(a),y+.27*s*q*math.cos(e)*math.sin(a),z+.30*s+.27*s*1.18*q*math.sin(e)))(1.012-.06*(math.cos(e)**.8)+.03*math.sin(math.sin(e)*13+a*3)) for e in np.linspace(-1.2,1.25,22)],.0095*s,'EMIT_a8ff70_2.6',5)
    p.tube([(x,y,z+.60*s),(x+.02*s,y,z+.67*s),(x+.07*s,y+.02*s,z+.72*s)],[.022*s,.018*s,.010*s],GRL,9,smoothn=3); leaf(p,(x+.06*s,y+.01*s,z+.70*s),(1,.2,.55),(-.4,0,1),.22*s,.10*s,GRL,GR,.35)
p=K('heartseed'); heart(p,(0,0,0))
p=K('sapjar'); jar(p,.17,.42,'EMIT_ff9a20_1.5'); ball(p,(.05,-.03,.20),.030,C_('3a2010','.4'),10,(1.6,.7,.6)); string(p,[(.13*math.cos(a),.13*math.sin(a),.385+.004*math.sin(a*3)) for a in np.linspace(0,2*pi,20)],.006); string(p,[(0,-.13,.385),(.03,-.19,.33),(.02,-.21,.27)]); tag(p,(.0,-.215,.20),.17,.09,'SAP',rx=1.35,rz=-pi/2)
p=K('bobbin'); p.lathe([(0,.0),(.14,.0),(.145,.02),(.13,.035),(.05,.05),(.036,.09),(.036,.46),(.05,.50),(.12,.515),(.135,.53),(.13,.55),(0,.55)],'oldbone#efe6d0',34); 
def silk(u,v): z=.075+.40*v; r=.045+.105*math.sin(pi*(v*.94+.03))**.55; r+=.0045*math.sin(v*150+u*2*pi*3); return(r*math.cos(u*2*pi),r*math.sin(u*2*pi),z)
p.grid(silk,40,90,'satin#f4eef4',closed_u=True); string(p,[(.13,.02,.26),(.21,.05,.20),(.25,-.02,.06),(.18,-.12,.008),(.30,-.18,.008)],.0035,C_('f8f4f8','.35')); p.cyl((0,0,.275),.012,.60,WD,10)
for k in(0,1): [ball(p,(.10*math.cos(a),.10*math.sin(a),.04+k*.475),.010,C_('b03050','.4'),8) for a in np.arange(6)*pi/3]
p=K('reed'); B=[(0,0,.0),(.01,0,.25),(0,.012,.5),(-.012,0,.78),(.0,0,1.02)]; p.tube(B,[.062,.058,.056,.053,.050],C_('b8c878','.42'),26,smoothn=5,cap=False); p.tube(B,[.048,.046,.044,.042,.040],C_('4a4a28','.9'),18,smoothn=5,cap=False)
for z in(.02,.30,.66,1.0): p.torus((0,0,z),.060-.009*z,.0085,C_('8a9a50','.5'),30,8)
for i,z in enumerate((.36,.44,.52,.60,.72,.80)): p.cyl((-.003,-.054+.004*z,z),.0155,.010,C_('16140c','.9'),14,axis='y'); p.torus((-.003,-.059+.004*z,z),.0165,.003,C_('6a7a38','.6'),16,5,axis='y')
leaf(p,(.05,0,.66),(1,.1,.7),(-.6,0,1),.34,.075,GRL,GR,.6,n=11); p.lathe([(.050,1.02),(.054,1.035),(.040,1.045),(.038,1.02)],C_('d8d8a0','.5'),24,cap=False)
p=K('graft'); heart(p,(0,0,.07),.82) # the seed, bound with silk to a stem that is still alive
for k in range(7): z=.12+.055*k; r=lambda a:.236*math.sqrt(max(.02,1-((z-.316)/.29)**2)); p.tube([(r(a)*math.cos(a),r(a)*math.sin(a),z+.045*math.sin(a+k)) for a in np.linspace(0,2*pi,31)],.0055,C_('f8f0f8','.3'),5)
for i in range(3): a=i*2.094; p.tube([(.30*math.cos(a),.30*math.sin(a),0),(.27*math.cos(a),.27*math.sin(a),.22),(.20*math.cos(a),.20*math.sin(a),.48),(.05*math.cos(a),.05*math.sin(a),.66)],[.020,.017,.015,.012],BS,9,smoothn=4); ball(p,(.30*math.cos(a),.30*math.sin(a),.012),.026,BO,10)
p.torus((0,0,.03),.285,.012,BS,40,8); p.lathe([(.285,.02),(.27,.0),(0,.0)],WDL,36,cap=False); p.torus((0,0,.70),.055,.010,BO,22,8,axis='y'); [ball(p,(.255*math.cos(a),.255*math.sin(a),.05),.017,'EMIT_ff9a20_1.6',8) for a in np.arange(9)*2*pi/9]
# ================================================================ what JUNIPER has lost on the way down
p=K('jpart0'); p.lathe([(.02,.0),(.12,.022),(.22,.075),(.30,.155),(.308,.158),(.300,.166),(.215,.088),(.12,.034),(0,.012)],WHT,44,c=(0,0,.13),rot=(.75,0,.4),cap=False); p.tube([(0,0,.0),(0,.03,.09),(0,.0,.15)],[.03,.024,.02],DK,12,smoothn=2); p.cyl((0,0,.012),.09,.024,ORG,20,bev=.006)
with p.at(0,0,.13,rx=.75,rz=.4): [p.tube([(.27*math.cos(a),.27*math.sin(a),.13),(0,0,.27)],.006,ST,6) for a in np.arange(3)*2.094]; p.cyl((0,0,.275),.022,.05,BS,14); [p.tube([(.02*math.cos(a),.02*math.sin(a),.022+.0),(.11*math.cos(a),.11*math.sin(a),.032),(.285*math.cos(a),.285*math.sin(a),.150)],.0025,C_('b0a890','.6'),4) for a in np.arange(12)*pi/6]
p=K('jpart1'); # one wheel of six
def tyre(u,v): a=u*2*pi; b=v*2*pi; n=1+.05*(math.sin(a*26)>.1)*(math.cos(b)>.1); R=.215+.085*math.cos(b)*n; return(R*math.cos(a),.075*math.sin(b),.30+R*math.sin(a))
p.grid(tyre,104,14,'rubberold',closed_u=True); p.cyl((0,0,.30),.145,.10,WHT,30,axis='y',bev=.012); p.cyl((0,-.056,.30),.05,.03,ORG,20,axis='y',bev=.006); [p.cyl((.09*math.cos(a),-.052,.30+.09*math.sin(a)),.026,.012,C_('1a1814','.8'),14,axis='y') for a in np.arange(6)*pi/3]; [p.cyl((.032*math.cos(a),-.073,.30+.032*math.sin(a)),.007,.008,ST,6,axis='y') for a in np.arange(5)*2*pi/5]
leaf(p,(.10,-.06,.42),(.5,-.6,.9),(0,-1,.3),.20,.08,GRL,GR,.5); p.tube([(.0,-.06,.18),(.05,-.09,.28),(.02,-.085,.38),(.10,-.07,.43)],.008,GR,6,smoothn=4)
p=K('jpart2'); p.cyl((0,0,.17),.105,.24,DK,30,axis='y',bev=.010); p.torus((0,-.122,.17),.105,.016,ORG,34,10,axis='y'); p.lathe([(0,.036),(.05,.030),(.092,.0)],'GLASS_9ac8ff',28,axis='y',c=(0,-.118,.17),rot=(0,0,pi)); p.cyl((0,-.112,.17),.088,.006,C_('0a1420','.1'),28,axis='y'); [p.box((.108*math.cos(a),.04,.17+.108*math.sin(a)),(.018,.14,.018),DK,.003,1,rot=(0,-a,0)) for a in np.arange(14)*2*pi/14]; p.box((0,.02,.035),(.16,.16,.05),WHT,.010,2); p.tube([(0,.12,.17),(0,.19,.16),(.03,.23,.09),(.09,.24,.03),(.16,.20,.02)],.013,'rubber',8,smoothn=4); p.cyl((.17,.195,.02),.018,.05,BS,12,axis='x')
p=K('ramcap') # the shoe off a ground hammer, worn down by three million strokes
p.lathe([(0,.0),(.15,.004),(.235,.028),(.250,.06),(.235,.10),(.13,.125),(.10,.15),(.10,.24),(.082,.25),(.082,.13),(0,.13)],ST,44); [p.cyl((.175*math.cos(a),.175*math.sin(a),.112),.022,.026,DK,6) for a in np.arange(6)*pi/3+.3]; p.torus((0,0,.215),.102,.012,ORG,34,8); [p.tube([(.12*math.cos(a),.12*math.sin(a),.1255),(.19*math.cos(a+.1),.19*math.sin(a+.1),.1185),(.246*math.cos(a+.05),.246*math.sin(a+.05),.075)],.0035,C_('2a201a','.9'),4) for a in(.2,1.4,2.9,3.3,5.0)]
# ================================================================ house and garden
p=K('tea'); p.box((0,0,.14),(.24,.18,.28),'paint#3a6a58',.018,3); p.box((0,0,.29),(.246,.186,.05),'paint#2c5244',.014,2); p.box((0,0,.317),(.07,.04,.014),BS,.004,1); 
for s,r in((-1,0),(1,pi)): 
    with p.at(0,s*.0915,.145,rz=r): p.grid(lambda u,v:(-.09+.18*u,-.0006,-.055+.11*v),2,1,'DECAL_TEA',uvfn=lambda u,v:(u,v)); [p.box((0,-.0005,z),(.19,.002,.004),BS,0,1) for z in(-.085,.075)]
leaf(p,(.03,-.01,.325),(.8,-.3,.1),(0,0,1),.13,.05,GR,None,.1); [p.tube([(s*.121,-.06+.03*k,.05),(s*.122,-.045+.03*k,.12),(s*.121,-.06+.03*k,.22)],.0025,BS,4,smoothn=3) for s in(-1,1) for k in range(5)]
p=K('teacup'); L_=C_('a8c890','.35') # it has seen a cup once, and has done its best
p.lathe([(0,.020),(.075,.016),(.155,.035),(.175,.055),(.168,.058),(.15,.043),(.07,.026),(0,.028)],L_,36,cap=False); f=lambda u,v,k=0.:(lambda a,r,z:(r*math.cos(a),r*math.sin(a),z))(u*2*pi,(.045+.068*math.sin(v*1.5)**.8-k)*(1+.035*v*math.sin(u*2*pi*5)),.030+.135*v+k*.5*(1-v)+.006*v*math.sin(u*2*pi*5)); p.grid(lambda u,v:f(u,v),40,14,L_,closed_u=True); p.grid(lambda u,v:f(u,v,.006),40,14,C_('d0e4b8','.4'),closed_u=True,flip=True); p.lathe([(0,.125),(.098,.125)],C_('6a3a14','.12'),30,cap=False)
p.tube([(.10,0,.135),(.155,.004,.142),(.165,0,.10),(.135,-.004,.066),(.09,0,.062)],[.008,.010,.010,.009,.007],GR,8,smoothn=4); leaf(p,(.158,0,.13),(.7,.3,.5),(-.3,0,1),.07,.035,GRL,GR,.4); [p.tube([(.05*math.cos(a),.05*math.sin(a),.035),(.10*math.cos(a+.1),.10*math.sin(a+.1),.09),(.112*math.cos(a+.12),.112*math.sin(a+.12),.155)],.0022,GR,4,smoothn=3) for a in np.arange(10)*pi/5]
p=K('lather'); ball(p,(0,0,.075),.17,'soap#f4b8c8',30,(1.15,.8,.44)); p.grid(lambda u,v:(-.12+.24*u,-.055+.11*v,.150-.12*((.24*(u-.5))**2+(.11*(v-.5))**2)*8*.10),6,4,'DECAL_BATH',uvfn=lambda u,v:(u,v)); p.torus((0,0,.145),.0,.0,BS,6,4) if 0 else None
for i in range(26): a=i*2.4; r=.05+.16*math.sqrt(i/26); ball(p,(r*1.15*math.cos(a),r*.85*math.sin(a),.03+.11*(1-(r/.21)**2)+.02*random.random()),random.uniform(.010,.030),'GLASS_fff0ff',10)
p.lathe([(0,.0),(.17,.0),(.21,.02),(.215,.035),(.20,.03),(.16,.014),(0,.012)],C_('e8a0b8','.4'),34,cap=False)
def sheet(p,n):
    p.box((0,0,.012),(.44,.62,.008),PAP,.002,1); p.box((0,0,.006),(.48,.66,.010),'cloth#5a3a2a',.004,1); g=(GR,GRL)
    if n==0: # a fern
        p.tube([(-.02,-.24,.019),(.01,-.05,.021),(-.01,.12,.021),(.03,.24,.019)],.005,GR,6,smoothn=4); [leaf(p,(.0,-.20+.034*i,.019),(s,.35,.0),(0,0,1),.17*math.sin(pi*(i+2)/16),.030,GR,GRL,.02,0,7,rib=False,t=.0015) for i in range(13) for s in(-1,1)]
    elif n==1: # a flower: seven petals, and one that was put back upside-down
        [leaf(p,(.04*math.cos(a),.05+.04*math.sin(a),.020+.001*(i%2)),(math.cos(a),math.sin(a),0),(0,0,1),.15,.085,C_('b85a8a' if i!=4 else '8a3a62','.6'),C_('8a3a62','.6'),.02,0,9,t=.0015) for i,a in enumerate(np.arange(7)*2*pi/7)]; p.cyl((0,.05,.024),.036,.008,C_('d8a030','.8'),20); p.tube([(0,.01,.02),(.02,-.12,.02),(-.01,-.25,.02)],.006,GR,6,smoothn=3); leaf(p,(.015,-.12,.02),(.9,.5,0),(0,0,1),.14,.05,GR,GRL,.02,0,t=.0015)
    else: # a wheel nut, a shoelace, and a small lamp: somebody collects
        p.cyl((-.10,.10,.028),.045,.020,ST,6); p.cyl((-.10,.10,.0395),.022,.003,C_('14120e','.9'),16); p.tube([(.02,.20,.022),(.12,.14,.022),(.05,.05,.022),(.15,-.02,.022),(.06,-.10,.022),(.13,-.17,.022)],.006,C_('c8402a','.8'),6,smoothn=5); p.lathe([(0,.0),(.02,.0),(.026,.02),(.032,.05),(.020,.075),(0,.08)],'EMIT_ffd890_1.2',18,axis='y',c=(-.09,-.13,.035))
        [p.box((x,y,.020),(.05,.010,.003),C_('e8d8a0','.6'),0,1,rot=(0,0,r)) for x,y,r in((-.10,.10,.3),(.10,.12,-.2),(-.09,-.09,.1),(.09,-.06,.4))]
    p.grid(lambda u,v:(.03+.17*u,-.295+.045*v,.0168),2,1,'DECAL_'+('NO 411','NO 7','NO 9001')[n],uvfn=lambda u,v:(u,v)); [p.box((sx*.20,sy*.29,.018),(.05,.012,.002),C_('e8d8a0','.6'),0,1,rot=(0,0,sx*sy*.785)) for sx in(-1,1) for sy in(-1,1)]
for n in range(3): p=K(f'sheet{n}'); sheet(p,n)
for n,t in enumerate(('DORMOUSE','JUNIPER','YOU')): p=K(f'ptag{n}'); p.box((0,0,.28),(.035,.012,.56),WDL,.003,1,taper=None); p.box((0,-.006,.52),(.40,.014,.17),'steel#c8d0c8',.004,1,rot=(-.18,0,.03*(n-1))); p.grid(lambda u,v:(-.18+.36*u,-.0135-.024*(v-.5)-.004,.455+.13*v),2,1,'DECAL_'+t,uvfn=lambda u,v:(u,v)); [p.cyl((x,-.016,.52),.009,.010,BS,8,axis='y') for x in(-.185,.185)]; [ball(p,(.03*math.cos(a),.03*math.sin(a),.01),.028,C_('3a2a1c','.95'),8,(1,1,.7)) for a in range(6)]
def patch(p,n):
    cs=(('4a8a5a','8ab060'),('b87a8a','e0b0a8'),('3a6a8a','78a8b8'))[n]; f=lambda u,v,k=0.:((u-.5)*.62,(v-.5)*.62,.05+(.085+k)*math.sin(pi*u)**.5*math.sin(pi*v)**.5*(1-.28*math.exp(-((u-.5)**2+(v-.5)**2)*60))+.035*math.sin(u*5+n)*math.sin(v*4)); p.grid(lambda u,v:f(u,v),22,22,'terry#'+cs[0],tile=.25); p.grid(lambda u,v:(f(u,v)[0],f(u,v)[1],.05-.02*math.sin(pi*u)*math.sin(pi*v)+.035*math.sin(u*5+n)*math.sin(v*4)),12,12,'cloth#'+cs[1],flip=True)
    for q in range(4):
        for i in range(13): t0,t1=(i+.15)/13,(i+.7)/13; g=[lambda t:f(t,.02,.01),lambda t:f(.98,t,.01),lambda t:f(t,.98,.01),lambda t:f(.02,t,.01)][q]; a,b=g(t0),g(t1); p.tube([a,((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2+.012),b],.005,C_('f0e6c8','.8'),5)
    ball(p,(0,0,.112),.022,BS,12,(1,1,.5)); random.seed(n); [p.tube([(x,y,f(x/.62+.5,y/.62+.5)[2]),(x+.01,y,f(x/.62+.5,y/.62+.5)[2]+h)],[.004,.0015],C_(cs[1],'.8'),4) or ball(p,(x+.01,y,f(x/.62+.5,y/.62+.5)[2]+h),.007,C_('f0d890','.6'),6) for x,y,h in[(random.uniform(-.24,.24),random.uniform(-.24,.24),random.uniform(.03,.07)) for _ in range(34)]]
for n in range(3): p=K(f'patch{n}'); patch(p,n)
p=K('lampf'); lb=lambda a,z:1+.11*(abs(math.cos(a*2.5))**2.2-.4); ball(p,(0,0,.24),.20,'EMIT_ff9a38_1.9',40,(1,1,1.15),lb); [leaf(p,(.02*math.cos(a),.02*math.sin(a),.455),(math.cos(a),math.sin(a),-.25),(0,0,1),.17,.075,C_('5a7038','.6'),C_('c87a40','.6'),.45) for a in np.arange(5)*1.2566]; p.tube([(0,0,.45),(.01,0,.54),(.05,.01,.60)],[.016,.012,.015],BRK,8,smoothn=3); [p.tube([(.205*math.cos(e)*math.cos(a)*lb(a,0),.205*math.cos(e)*math.sin(a)*lb(a,0),.24+.234*math.sin(e)) for e in np.linspace(-1.4,1.4,12)],.005,C_('a84a10','.5'),5) for a in np.arange(5)*1.2566+.63]
p=K('dewd'); p.cyl((0,0,.02),.15,.04,WD,30,bev=.010); p.lathe([(.135,.04),(.137,.26),(.115,.34),(.06,.39),(0,.402)],GL,34,cap=False); ball(p,(0,0,.415),.018,BS,12); p.tube([(0,0,.04),(.01,0,.12),(0,0,.17)],[.008,.006,.005],C_('b0304a','.4'),7,smoothn=3); ball(p,(0,0,.225),.066,'EMIT_ff5a80_1.1',24); ball(p,(0,0,.225),.078,'GLASS_ffd0dc',24); ball(p,(.02,-.035,.262),.012,C_('fff4f8','.1'),8)
p=K('prog') # tonight: everybody
for s in(-1,1): f=lambda u,v,k=0.,s=s:(s*(.23*u),-.03*math.sin(u*pi)*.6-.10*u+k,.02+.40*v); p.grid(lambda u,v:f(u,v,0),8,6,C_('e8d8b0','.7'),flip=s<0); p.grid(lambda u,v:f(u,v,.004),8,6,C_('7a1a24','.6'),flip=s>0); [p.grid(lambda u,v:(lambda q:(q[0],q[1]-.0025,q[2]))(f((.10+.80*u) if s>0 else (.90-.80*u),.80-.17*i+.12*v)),4,1,'DECAL_'+t,uvfn=lambda u,v:(u,v)) for i,t in enumerate((('TONIGHT','NINE HUNDRED','GUESTS'),('YOU','AS','THE STRANGER'))[s>0])]
p.tube([(0,.004,.02),(0,.012,.22),(0,.004,.42)],.004,C_('d8a030','.5'),5); p.tube([(0,.008,.42),(.03,-.01,.40),(.05,-.04,.28),(.04,-.05,.22)],.004,C_('d8a030','.5'),5,smoothn=3); [p.tube([(.04+.006*math.cos(a),-.05+.006*math.sin(a),.22),(.04+.013*math.cos(a),-.05+.013*math.sin(a),.16)],.002,C_('d8a030','.5'),4) for a in np.arange(8)*pi/4]
p=K('loupe'); p.torus((0,0,.44),.16,.018,BS,44,12,axis='y'); p.lathe([(0,.024),(.08,.018),(.150,.0),(.08,-.018),(0,-.024)],'GLASS_e0f8ff',34,axis='y',c=(0,0,.44)); p.lathe([(.017,.28),(.022,.25),(.016,.23),(.026,.17),(.030,.09),(.020,.02),(.026,.008),(0,.0)],WD,22); p.torus((0,0,.255),.022,.006,BO,20,7)
p=K('mitt'); f=lambda x,z:0 # one gardening glove. It is for a hand as long as a bus
ball(p,(0,0,.17),.15,'leather#b06a3a',26,(1.,.42,1.1)); [p.tube([(-.10+.068*i,0,.26),(-.115+.078*i,-.02,.38+.02*math.sin(i*1.4+.6)),(-.12+.082*i,-.05,.47+.05*math.sin(i*1.05+.4))],[.042,.038,.034],'leather#b06a3a',14,smoothn=4) for i in range(4)]; [ball(p,(-.12+.082*i,-.052,.47+.05*math.sin(i*1.05+.4)),.035,'leather#8a4e28',14,(1,.95,1.1)) for i in range(4)]; p.tube([(.11,0,.16),(.19,-.02,.23),(.215,-.04,.32)],[.044,.040,.034],'leather#b06a3a',14,smoothn=4); ball(p,(.216,-.042,.325),.036,'leather#8a4e28',14); p.lathe([(.125,.10),(.140,.03),(.155,.0),(.147,.0),(.130,.04),(.115,.10)],'cloth#3a5a48',30,cap=False); p.torus((0,0,.095),.124,.010,C_('d8c090','.7'),30,6); [p.box((-.10+.022*i,-.066+.0*i,.205-.0015*(i-4.5)**2),(.012,.006,.004),C_('e8d8b0','.7'),0,1) for i in range(10)]
p=K('hand') # a cutting, from somebody who waved
S0=[(0,0,0),(.012,.0,.12),(0,.0,.24)]; p.tube(S0,[.045,.036,.040],GR,14,smoothn=4); ball(p,(0,0,.33),.10,C_('7aa050','.5'),24,(1,.42,1.15))
for i in range(5):
    a=(i-2)*.27 if i<4 else 1.05; b=(-.075+.05*i,0,.41) if i<4 else (.09,0,.30); L=(.17,.21,.22,.19,.15)[i]; d=(math.sin(a if i<4 else 1.0),-.12,math.cos(a if i<4 else 1.0)); K_=[b,tuple(b[k]+d[k]*L*.5 for k in range(3)),(b[0]+d[0]*L,b[1]+d[1]*L-.03,b[2]+d[2]*L)]; p.tube(K_,[.027,.024,.013],C_('8ab05c','.5'),11,smoothn=4); leaf(p,K_[2],(d[0],-.25,d[2]),(0,-1,.2),.055,.032,C_('d8e8a0','.4'),GRL,.2,rib=False)
[p.tube([(.0+.07*math.sin(a),-.040,.33+.08*math.cos(a)),(.03*math.sin(a),-.046,.33+.03*math.cos(a)),(0,-.041,.25)],.0035,C_('b8d080','.5'),5,smoothn=3) for a in(-1.1,-.5,.1,.7)]; [p.tube([(0,0,.02),(.09*math.cos(a),.09*math.sin(a),.012),(.17*math.cos(a+.4),.17*math.sin(a+.4),.004)],[.012,.007,.002],C_('c8b890','.8'),5,smoothn=3) for a in np.arange(7)*.9]
p=K('can'); M_='steel#8aa89a'; p.lathe([(0,.012),(.17,.012),(.178,.0),(.182,.03),(.165,.20),(.150,.34),(.156,.35),(.142,.35),(.150,.19),(.165,.03)],M_,38,cap=False); p.tube([(.15,0,.07),(.29,0,.18),(.43,0,.40)],[.036,.027,.022],M_,16,smoothn=3,cap=False); p.lathe([(.022,.0),(.075,.075),(.075,.085),(0,.092)],BO,26,c=(.43,0,.40),rot=(0,.95,0)); p.tube([(-.155,0,.10),(-.27,0,.16),(-.28,0,.32),(-.18,0,.45),(-.02,0,.47),(.10,0,.40),(.14,0,.345)],.014,M_,10,smoothn=4); p.grid(lambda u,v:(lambda a:(-.172*math.sin(a),-.172*math.cos(a),.10+.10*v))(-.7+1.4*(1-u)),12,2,'DECAL_IT LIKES RAIN',uvfn=lambda u,v:(u,v)); [p.torus((0,0,z),r,.005,M_,38,6) for z,r in((.045,.182),(.27,.161))]
p=K('scale') # off a moth. One of four million
f=lambda u,v,k=0.:((u-.5)*(.05+.34*ss(0,.45,v)*(1-.10*v)),-.10*math.sin(v*2.2)+.05*(u-.5)**2*4+k,.03+.70*v+(.05*abs(math.sin(u*pi*4)) if v>.93 else 0)); p.grid(lambda u,v:f(u,v),30,26,'satin#b8c4f0'); p.grid(lambda u,v:f(u,v,.005),30,26,'satin#8a90d0',flip=True); [p.tube([f(u,t,-.003) for t in np.linspace(.05,.97,14)],.0032,C_('e8ecff','.3'),4) for u in np.linspace(.06,.94,13)]; p.tube([(0,0,.05),(0,.01,.0)],[.022,.006],C_('6a6aa8','.4'),8)
p=K('cocoon'); 
def cc(u,v): a=u*2*pi; z=v; r=.155*math.sin(pi*(z*.94+.03))**.62*(1+.03*math.sin(a*3+z*30)+.018*math.sin(a*7-z*44)); return(r*math.cos(a),r*math.sin(a),.02+.62*z)
p.grid(cc,44,60,'satin#e8e4f0',closed_u=True); random.seed(5); [p.tube([(lambda q:(q[0]*1.03,q[1]*1.03,q[2]))(cc((u0+t*.8)%1,min(.98,max(.02,v0+t*d)))) for t in np.linspace(0,1,12)],.0028,C_('fbf8ff','.4'),4) for u0,v0,d in[(random.random(),random.random()*.7,random.uniform(-.3,.5)) for _ in range(46)]]; ball(p,(0,0,.33),.10,'EMIT_a0b8ff_.8',12); leaf(p,(.10,.03,.40),(.4,.5,.9),(1,0,0),.34,.17,GR,GRL,.3); 
p=K('spoon'); p.tube([(0,.0,.16),(.0,.02,.45),(.01,.03,.80),(0,.02,1.02)],[.022,.017,.019,.024],WDL,12,smoothn=4); g=lambda u,v,k=0.:(lambda a,e:((.105-k)*math.sin(e)*math.cos(a),.012+(.055-k)*math.cos(e),.10+(.135-k)*math.sin(e)*math.sin(a)))(u*2*pi,v*pi/2); p.grid(lambda u,v:g(u,v),30,10,WDL,closed_u=True,flip=True); p.grid(lambda u,v:g(u,v,.012),30,10,'wood#a87a4a',closed_u=True); p.torus((0,.012,.10),.0985,.0065,WDL,30,6,axis='y') if 0 else None; ball(p,(0,.02,1.03),.030,C_('c8402a','.6'),14); p.torus((0,.022,.94),.021,.005,C_('c8402a','.6'),16,6)
p=K('bee') # goes from flower to flower, for forty seconds
ball(p,(0,0,.17),.115,BS,28,(1.,1.45,1.)); [p.torus((0,y,.17),math.sqrt(max(0,1-(y/.167)**2))*.117,.010,DK,34,8,axis='y') for y in(-.05,.01,.07,.12)]; ball(p,(0,-.185,.185),.066,BO,20); [ball(p,(s*.044,-.215,.20),.026,'EMIT_ffd070_1.4',12) for s in(-1,1)]; [p.tube([(s*.02,-.23,.235),(s*.04,-.28,.29),(s*.07,-.32,.30)],[.005,.004,.007],DK,6,smoothn=3) for s in(-1,1)]
for s in(-1,1):
    for k,(L,w) in enumerate(((.34,.13),(.24,.10))): leaf(p,(s*.05,-.03+.07*k,.275),(s,.25+.35*k,.35),(0,-.1,1),L,w,'GLASS_f0f8ff',BO,.12,.05,t=.002)
[p.tube([(s*.07,-.06+.07*k,.09),(s*.17,-.08+.09*k,.085),(s*.20,-.09+.10*k,.0)],[.007,.006,.004],DK,6,smoothn=2) for s in(-1,1) for k in range(3)]; p.cyl((0,.19,.17),.008,.07,ST,8,axis='y'); p.torus((-.032,.225,.17),.026,.008,BS,18,7,axis='y'); p.torus((.032,.225,.17),.026,.008,BS,18,7,axis='y')
p=K('censer'); p.lathe([(0,.0),(.05,.0),(.055,.02),(.03,.04),(.10,.08),(.14,.15),(.13,.21),(.14,.22),(.125,.225),(.10,.30),(.05,.36),(.02,.39),(0,.40)],BO,36); [p.cyl((.128*math.cos(a),.128*math.sin(a),.155),.016,.03,'EMIT_ffc458_2.2',10,rot=(0,pi/2,a)) for a in np.arange(9)*2*pi/9]; [p.box((.105*math.cos(a),.105*math.sin(a),.265),(.010,.016,.05),'EMIT_ffc458_1.6',0,1,rot=(0,-.55,a)) for a in np.arange(9)*2*pi/9]; [p.tube([(.135*math.cos(a),.135*math.sin(a),.22),(.07*math.cos(a),.07*math.sin(a),.46),(0,0,.66)],.0055,BS,6) for a in np.arange(3)*2.094]; p.torus((0,0,.69),.030,.008,BS,18,7,axis='y')
p=K('budlamp'); p.tube([(0,0,0),(.03,0,.22),(-.02,0,.46),(.04,0,.62)],[.022,.018,.015,.012],GR,10,smoothn=5); leaf(p,(.02,0,.18),(-1,.2,.5),(.4,0,1),.22,.09,GRL,GR,.5); leaf(p,(-.01,0,.38),(1,-.3,.6),(-.4,0,1),.18,.08,GRL,GR,.5); ball(p,(.05,0,.70),.055,'EMIT_c8ff90_2.4',18,(1,1,1.3)); [leaf(p,(.05+.02*math.cos(a),.02*math.sin(a),.63),(math.cos(a)*.42,math.sin(a)*.42,1),(math.cos(a),math.sin(a),0),.17,.075,C_('d86a98','.5'),C_('f0a8c0','.5'),.12,-.3) for a in np.arange(5)*1.2566]; p.cyl((0,0,.0),.10,.03,C_('4a3424','.9'),20,bev=.01)
print('PARTS',len(PARTS),'verts',sum(len(q.v) if hasattr(q,'v') else 0 for q in PARTS))
for q in PARTS: q.build()
if arg('look'):
    from PIL import Image; T='/tmp/claude-0/s/694743953794/scratchpad/'; Q=[]; only=[a for a in sys.argv if a.startswith('only=')]; only=only[0][5:].split(',') if only else None
    for i,q in enumerate(PARTS):
        if only and not any(q.name[2:].startswith(o) for o in only): continue
        o=q.obj; d=max(o.dimensions); render(T+f'dk{i}.jpg',(i*6+d*.62,-d*1.6,d*1.0+o.dimensions.z*.2),(i*6,0,o.dimensions.z*.45),40,(320,280),8); Q.append(Image.open(T+f'dk{i}.jpg'))
    n=6; W=Image.new('RGB',(min(n,len(Q))*320,-(-len(Q)//n)*280))
    for i,m in enumerate(Q): W.paste(m,(i%n*320,i//n*280))
    W.save(T+'dk.jpg',quality=88); print('RENDERED',len(Q))
else: bake_ao([p.obj for p in PARTS],24,.6); export('underkit')
