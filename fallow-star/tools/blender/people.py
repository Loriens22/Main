"""People and the pressure suit. Bodies are sculpted from distance fields (human.py, figure.py); the suit is lofted hardware.
Usage: people.py <id>|suit [shot]. Characters face +Y, rest pose arms hanging slightly out."""
from kit import *
import math
B=dict(hips=0,spine=1,chest=2,neck=3,head=4,uaL=5,faL=6,haL=7,uaR=8,faR=9,haR=10,thL=11,shL=12,ftL=13,thR=14,shR=15,ftR=16)
J=dict(hips=(0,0,.95),spine=(0,-.01,1.08),chest=(0,-.02,1.27),neck=(0,-.02,1.475),head=(0,-.005,1.555),ua=(.178,-.02,1.415),fa=(.232,-.035,1.145),ha=(.262,.005,.895),th=(.09,0,.92),sh=(.10,.012,.50),ft=(.105,-.015,.09))
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
OBJ=[]
def add(p,wf):
    o=p.build(60); me=o.data; ca=me.color_attributes.new('Col','BYTE_COLOR','CORNER'); wa=me.color_attributes.new('W','FLOAT_COLOR','CORNER')
    W=[wf(v.co) for v in me.vertices]; c=np.empty(len(me.loops)*4,np.float32)
    for l in me.loops:
        a,b,m=W[l.vertex_index]; i=l.index*4; c[i]=a/255; c[i+1]=b/255; c[i+2]=round(m*255)/255; c[i+3]=1
    wa.data.foreach_set('color',c); me.color_attributes.active_color_index=0; OBJ.append(o); return o
def w_torso(co):
    z=co.z
    if z<1.02: return(0,1,ss(.94,1.06,z)*.5) if z>.9 else w_leg(co) if z<.86 else (0,0,0)
    if z<1.17: return(0,1,.5+.5*ss(1.02,1.10,z)) if z<1.10 else (1,2,ss(1.10,1.25,z))
    if z<1.40: return(1,2,ss(1.10,1.25,z))
    return(2,3,ss(1.43,1.51,z))
def w_head(co): return(3,4,ss(1.49,1.56,co.z))
def w_arm(co):
    s=0 if co.x<0 else 3; ua,fa,ha=5+s,6+s,7+s; z=co.z
    if z>1.30: return(2,ua,ss(.105,.185,abs(co.x)) if z>1.33 else 1)
    if z>1.02: return(ua,fa,1-ss(1.10,1.19,z))
    return(fa,ha,1-ss(.875,.915,z))
def w_leg(co):
    s=0 if co.x<0 else 3; th,sh,ft=11+s,12+s,13+s; z=co.z
    if z>.62: return(0,th,1-ss(.84,.98,z))
    if z>.25: return(th,sh,1-ss(.44,.56,z))
    return(sh,ft,1-ss(.07,.13,z))
def fold(a,z,amp,seed=0,k=1.): return amp*(math.sin(a*3+z*34*k+seed)*.5+math.sin(a*2-z*57*k+seed*2.3)*.35+math.sin(a*5+z*21*k+seed*1.7)*.3)
def loft(p,rings,m,n=28,flip=False,fd=0,seed=0,sub=3,cap=False,uvt=None,fm=None):
    """rings: (x,y,z,rx,ry,exp) along a limb; smooth interpolation, cloth folds"""
    from scipy.interpolate import PchipInterpolator
    T=np.array(rings,float); t=np.arange(len(T)); fs=PchipInterpolator(t,T); N=(len(T)-1)*sub
    def f(u,v):
        q=fs(v*(len(T)-1)); a=u*2*pi; c,s=math.cos(a),math.sin(a); e=q[5]; d=fold(a,q[2],fd,seed)*min(1,min(v,1-v)*8+.15); return(q[0]+(q[3]+d)*math.copysign(abs(c)**e,c),q[1]+(q[4]+d)*math.copysign(abs(s)**e,s),q[2])
    return p.grid(f,n,N,m,closed_u=True,flip=not flip if rings[0][2]>rings[-1][2] else flip,mfn=fm)
vw=lambda f:lambda c:np.array([f(V(p)) for p in c],float)
PEOPLE=dict(
 idris=dict(h=dict(wide=1.03,jaw=1.06,nose=1.14,brow=1.15,lips=1.25,age=.25),c=dict(skin='7a4a30',lip='6a3a30',eye='3a2414',hair='15110f',style='buzz',stub=.95),beard=.0030,b=dict(top='46584f',bot='46584f',boot='2a2622',over=True,build=1.05),s=1.05),
 noor=dict(h=dict(fem=1.,wide=.955,jaw=.84,nose=.92,brow=.62,cheek=1.15,lips=1.18,eye=1.08,neck=.93),c=dict(skin='c08a62',lip='9a5548',eye='4a2e18',hair='1d1613',style='bun'),b=dict(top='46584f',bot='46584f',boot='2a2622',over=True,sex='f'),s=.965),
 tobias=dict(h=dict(wide=.985,jaw=.93,nose=1.04,nlen=1.06,brow=.95,lips=.82,age=.75),c=dict(skin='e0b39a',lip='b8776a',eye='5a7a88',hair='8a7f74',style='short',stub=.16),glasses=True,b=dict(top='46584f',bot='46584f',boot='2a2622',over=True,build=.96),s=1.02),
 maren=dict(h=dict(fem=1.,wide=.97,jaw=.87,nose=1.02,brow=.68,cheek=1.12,lips=1.40,eye=1.06,neck=.93),c=dict(skin='5f3a28',lip='5a3029',eye='2e1c10',hair='17110e',style='curl'),b=dict(top='7a6248',bot='5a5446',boot='2a2622',over=True,sex='f',acc='5a8a8f'),s=.98),
 leland=dict(h=dict(wide=1.0,jaw=1.02,nose=1.16,nlen=1.08,brow=1.2,lips=.75,age=1.,cheek=1.2),c=dict(skin='dcae94',lip='a8695e',eye='6a8a96',hair='b5aea4',style='short',stub=.80),beard=.0036,b=dict(top='5d6870',bot='4b5257',boot='2a2622',over=True,acc='8a4a30'),s=1.04),
 pilot=dict(h=dict(fem=.6,wide=.97,jaw=.93,nose=1.0,brow=.85,cheek=1.05,lips=1.0,age=.2,neck=.96),c=dict(skin='c99470',lip='a5665a',eye='4a5a4a',hair='2e221a',style='short'),b=dict(top='46584f',bot='46584f',boot='2a2622',over=True),s=1.),
 ada=dict(h=dict(fem=1.,wide=.96,jaw=.86,nose=.90,brow=.62,lips=1.05,eye=1.06,neck=.93),c=dict(skin='d8a283',lip='ae6a5c',eye='5a6a3a',hair='8a5a34',style='tail'),b=dict(top='8a4a3a',bot='4a5a70',boot='5a4030',sex='f',plaid=True),s=.97),
 joss=dict(h=dict(wide=1.05,jaw=1.08,nose=1.18,brow=1.1,lips=.85,age=.9,fat=.7,neck=1.06),c=dict(skin='cf9a78',lip='a06052',eye='4a3322',hair='6a5a4c',style='short',stub=.85),beard=.0050,b=dict(top='5a7060',bot='4f5b6c',boot='4a3626',plaid=True,belly=.035,build=1.05),hat='7a6a4a',s=1.02),
 pell=dict(h=dict(fem=.45,wide=1.0,jaw=.94,nose=1.08,nlen=1.04,brow=.85,cheek=1.1,lips=.95,age=.8,fat=.25,neck=.97),c=dict(skin='b98362',lip='98605a',eye='3a5a5a',hair='8d857b',style='tail'),b=dict(top='7a2f2a',bot='46546a',boot='6a4a30',acc='d8b060',belly=.012),s=1.0),
 aldous=dict(h=dict(wide=1.0,jaw=.97,nose=1.22,nlen=1.10,brow=1.05,lips=.85,age=1.,cheek=1.22,fat=.30,neck=.98),c=dict(skin='e0b49c',lip='b4736a',eye='5b7d98',hair='d8d2c6',style='short',stub=.92),beard=.0078,b=dict(top='e6e8e6',bot='e6e8e6',boot='@b8483c',acc='4a6078',belly=.018),fab='ticking',s=1.01),
 brandt=dict(h=dict(fem=1.,wide=.985,jaw=.92,nose=1.02,brow=.75,lips=.95,age=.7,neck=.95),c=dict(skin='a8704e',lip='85483c',eye='2a1a10',hair='5a524c',style='bun'),glasses=True,b=dict(top='6a6a62',bot='3a3d42',boot='2a2622',sex='f',coat='d9d4c6'),s=.99),
 # the people of High Yard: ochre and slate overalls
 abara=dict(h=dict(fem=.9,wide=1.0,jaw=.92,nose=1.12,brow=.80,cheek=1.16,lips=1.32,age=.75,fat=.22,eye=1.0,neck=.98),c=dict(skin='6a4230',lip='5e352c',eye='2a1a10',hair='77716a',style='curl'),glasses=True,b=dict(top='3f4a55',bot='3f4a55',boot='2a2622',over=True,sex='f',acc='e0a030',belly=.010),s=.99),
 salazar=dict(h=dict(wide=.97,jaw=.98,nose=1.06,brow=1.05,lips=1.08,cheek=1.05,age=.1),c=dict(skin='b57d56',lip='8e5546',eye='3a2414',hair='1a1411',style='short',stub=.55),b=dict(top='b06a2a',bot='4a4d4f',boot='3a2c22',over=True,acc='e8e2d2',build=.97),s=1.01),
 varga=dict(h=dict(wide=1.08,jaw=1.12,nose=1.24,nlen=1.05,brow=1.22,lips=.85,age=.75,fat=.55,neck=1.10),c=dict(skin='dba78c',lip='a9695c',eye='5d7484',hair='5a4636',style='buzz',stub=.95),beard=.0060,b=dict(top='b06a2a',bot='4a4d4f',boot='3a2c22',over=True,acc='2a2622',belly=.030,build=1.07),s=1.05),
 tanaka=dict(h=dict(fem=1.,wide=.99,jaw=.90,nose=.86,brow=.60,cheek=1.12,lips=1.05,eye=.96,neck=.92),c=dict(skin='dcb08e',lip='b06f60',eye='2a1a12',hair='131010',style='bun'),b=dict(top='b06a2a',bot='4a4d4f',boot='3a2c22',over=True,sex='f',acc='4f8a9a'),s=.955))
def person(w):
    import figure as G; t0=time.time(); c=PEOPLE[w]; b=dict(c['b']); G.OUT.clear(); H=G.Head(**c['h'],beard=c.get('beard',0),crop=.0016 if c['c']['style']=='buzz' else 0); fem=c['h'].get('fem',0)>0; top,bot,boot=b.pop('top'),b.pop('bot'),b.pop('boot'); acc=b.pop('acc','c08a3a'); plaid=b.pop('plaid',False); coat=b.pop('coat',None); over=b.pop('over',False)
    B=G.Body(over=over,coat=bool(coat),seed=sum(map(ord,w))%50,**b); tm=(c.get('fab') or ('plaid' if plaid else 'cloth'))+'#'+top
    P=Part('torso_trim'); G.trim(P,B,top,acc,over,plaid,coat,fem,tm); L=Part('torso_lace'); [G.laces(L,s) for s in(-1,1) if boot[0]!='@']; ps=[(P,vw(w_torso)),(L,vw(lambda co:(15 if co.x>0 else 12,16 if co.x>0 else 13,1-ss(.085,.150,co.z))))][:1 if boot[0]=='@' else 2]
    if c.get('glasses'): E=Part('HEAD_specs'); G.glasses(E,H); ps.append((E,vw(w_head)))
    if over: Q=Part('torso_badge'); G.badges(Q,B,acc); ps.append((Q,G.sleeve(B)))
    parts=[(p.build(50),f) for p,f in ps]; orient_all(); [G.outward(o) for o,_ in parts if o.name.startswith('torso_badge')]
    G.head(H,**c['c']); G.hair(H,c['c']['style'],c['c']['hair'],sum(map(ord,w)),bool(c.get('hat')))
    if c.get('hat'): G.hat(c['hat'])
    G.garment(B,top,bot,acc,over,plaid,coat,c.get('fab')); G.boots(boot); G.hands(c['c']['skin'],fem); G.finish(w,c['s'],parts); print('BUILT',w,round(time.time()-t0,1),flush=True)
def sock():
    """grey wool socks, for the minute between boots and pressure suit"""
    L=Part('leg'); M_='cloth#8d8a84'; R_='cloth#6f6c68'
    for s in(-1,1):
        loft(L,[(s*.1040,.010,.360,.0560,.0600,1),(s*.1042,.010,.352,.0590,.0630,1),(s*.1045,.009,.338,.0585,.0625,1),(s*.105,.006,.300,.0545,.0585,1)],R_,30,sub=3)
        loft(L,[(s*.105,.006,.302,.0545,.0585,1),(s*.1055,.002,.240,.0470,.0520,1),(s*.106,-.006,.170,.0400,.0460,1),(s*.106,-.008,.125,.0395,.0500,1),(s*.107,.004,.090,.0425,.0660,.96),(s*.1085,.026,.062,.0460,.0930,.88),(s*.110,.040,.036,.0475,.1150,.82),(s*.1105,.044,.014,.0450,.1190,.80),(s*.1105,.044,.004,.0370,.1080,.80)],M_,30,fd=.0022,seed=s+3,sub=5)
        L.grid(lambda u,v:(s*.1105+.037*v*math.copysign(abs(math.cos(u*2*pi))**.8,math.cos(u*2*pi)),.044+.108*v*math.copysign(abs(math.sin(u*2*pi))**.8,math.sin(u*2*pi)),.004),30,2,M_,closed_u=True,flip=True)
    return [(L,w_leg)]
def hipseam(p,s,r,out,m,k):
    """the seam where the leg is sewn into the briefs: a cord that lies on whichever surface is further out"""
    from scipy.interpolate import PchipInterpolator as PI
    zz=[.80,.835,.90,.99]; bx,by=PI(zz,[.115,.166,.194,.186]),PI(zz,[.110,.134,.158,.155]); lx,ly=PI([.77,.85,.90,.955],[.097,.100,.094,.078]),PI([.77,.85,.90,.955],[.104,.113,.111,.100]); P=[]
    for i in range(48):
        a=i*2*pi/48; c,q=math.cos(a),math.sin(a); z=.868+.050*c*s-.008*math.cos(2*a); cx=s*.092; e=.95
        rl=1/((abs(c)/float(lx(z)))**2+(abs(q)/float(ly(z)))**2)**.5; rb=0
        for n in range(60):
            t=n*.004; x,y=(cx+c*t)/float(bx(z)),(q*t+.005)/float(by(z))
            if abs(x)**(2/.91)+abs(y)**(2/.91)<1: rb=t
        d=min(max(rl,rb),.142 if c*s>-.2 else .112)+out; P.append((cx+c*d,-.003+q*d,z))
    for _ in range(2): P=[tuple((P[i-1][k]+2*P[i][k]+P[(i+1)%48][k])/4 for k in range(3)) for i in range(48)]
    p._sweep([(V(v),r) for v in P],m,k,True,M.Identity(4))
def suit():
    """EVA suit: pressure garment, hard torso, life-support pack; helmet is its own object"""
    T,A,L,H=Part('torso'),Part('arm'),Part('leg'),Part('HELMET'); SF='suitfab#ddd5c3'; RB='ribfab#8f8674'; TC='suitfab#9a4f30'; HD='cabin#cfc8b6'
    loft(T,[(0,-.004,.805,.120,.112,.95),(0,-.004,.835,.166,.134,.92),(0,-.006,.90,.194,.158,.9),(0,-.006,.99,.186,.155,.9),(0,-.008,1.07,.170,.146,.9)],SF,48,fd=.006,seed=1,sub=5); loft(T,[(0,-.008,1.06,.172,.148,.9),(0,-.010,1.09,.166,.142,.9),(0,-.010,1.12,.172,.148,.9),(0,-.010,1.15,.166,.142,.9),(0,-.012,1.18,.176,.150,.9)],RB,48,sub=4); loft(T,[(0,-.012,1.17,.186,.158,.82),(0,-.014,1.22,.200,.168,.76),(0,-.018,1.32,.214,.172,.72),(0,-.022,1.40,.200,.156,.76),(0,-.022,1.455,.150,.135,.9),(0,-.016,1.475,.135,.128,1)],HD,56,sub=4); T.lathe([(.150,1.462),(.158,1.47),(.158,1.495),(.146,1.503)],'steel',44,c=(0,-.010,0),cap=False); T.lathe([(.156,1.482),(.161,1.486),(.156,1.490)],TC,44,c=(0,-.010,0),cap=False)
    # waist disconnect: the ring of the trousers and the ring of the hard torso, with four latches and a red index mark
    loft(T,[(0,-.012,1.142,.172,.147,.88),(0,-.012,1.146,.189,.163,.86),(0,-.012,1.166,.189,.163,.86),(0,-.012,1.170,.176,.150,.88)],'steel',64,sub=2)
    loft(T,[(0,-.012,1.173,.176,.150,.88),(0,-.012,1.176,.194,.168,.84),(0,-.013,1.200,.196,.170,.82),(0,-.013,1.206,.186,.160,.82)],'cabin#8f8a7c',64,sub=2)
    for i in range(6):
        a=(i+.5)*pi/3; x,y=.197*math.copysign(abs(math.cos(a))**.84,math.cos(a)),-.013+.171*math.copysign(abs(math.sin(a))**.84,math.sin(a)); T.box((x,y,1.188),(.012,.034,.016),TC if i==1 else 'steel',.003,2,rot=(0,0,math.atan2(y+.013,x)))
    T._sweep([(V((.193*math.cos(a),-.006+.160*math.sin(a),1.045)),.014) for a in[i*pi/18 for i in range(36)]],'canvas#6a5a42',6,True,M.Identity(4))
    T.box((0,.168,1.29),(.24,.09,.17),HD,.02,3); T.box((-.045,.215,1.315),(.10,.008,.066),'SCR_suitchest',0,uvr=(0,0,1,1),face='+y',rot=(.0,0,0)); [T.cyl((.045+.034*(i%2),.216,1.335-.04*(i//2)),.011,.02,['PLAIN_a3180f_.4_0','steel','PLAIN_c08a2a_.4_0','steel'][i],12,'y') for i in range(4)]; [T.cyl((x,.205,1.215),.017,.03,'steel',14,'y') for x in(-.08,-.03,.03,.08)]
    for s in(-1,1): T.tube([(s*.08,.215,1.215),(s*.16,.24,1.17),(s*.225,.13,1.17),(s*.215,-.06,1.24),(s*.14,-.19,1.30)],.013,'ribfab#4a4640',8,smoothn=6); T.box((s*.105,.142,1.40),(.045,.02,.12),'canvas#6a5a42',.006,2,rot=(-.55,0,0)); T.box((s*.12,.10,1.468),(.03,.03,.035),'EMIT_fff2dc_2',.006,2)
    T.box((0,-.255,1.27),(.36,.17,.52),HD,.035,4); T.box((0,-.265,1.56),(.28,.13,.09),HD,.03,3); T.box((0,-.345,1.36),(.26,.02,.16),TC,.01,2); T.box((0,-.348,1.18),(.20,.02,.12),'grate',.005); [T.cyl((s*.195,-.25,1.24),.045,.40,'steel',18,bev=.012) for s in(-1,1)]; T.tube([(.10,-.30,1.60),(.10,-.30,1.74)],.004,'steel',6); T.box((-.09,-.345,1.52),(.05,.02,.03),'EMIT_ff3a1a_5',.005)
    for s in(-1,1):
        sh,el,wr=V(J['ua']),V(J['fa']),V(J['ha']); q=lambda a,b,t:(lambda c:(s*c.x*1.06,c.y,c.z))(a.lerp(b,t))
        loft(A,[(s*.150,-.022,1.470,.004,.005,1),(s*.165,-.022,1.458,.045,.050,1),(s*.182,-.021,1.436,.070,.076,1),(s*.200,-.020,1.400,.083,.088,1),(*q(sh,el,.15),.078,.084,1),(*q(sh,el,.40),.071,.076,1),(*q(sh,el,.72),.064,.068,1)],SF,28,fd=.005,seed=s+2,sub=5); loft(A,[(*q(sh,el,.70),.064,.069,1),(*q(sh,el,.80),.060,.064,1),(*q(sh,el,.90),.066,.070,1),(*q(sh,el,1.0),.060,.064,1),(*q(el,wr,.10),.065,.069,1),(*q(el,wr,.20),.059,.063,1)],RB,28,sub=4); loft(A,[(*q(el,wr,.18),.063,.066,1),(*q(el,wr,.45),.061,.063,1),(*q(el,wr,.80),.052,.054,1),(*q(el,wr,.90),.049,.051,1)],SF,26,fd=.004,seed=s+4,sub=5); A.lathe([(.047,-.016),(.056,-.012),(.056,.012),(.047,.016)],'steel',26,c=q(el,wr,.92),cap=False)
        A._sweep([(V((s*.20*1.06+.082*math.cos(a),-.022+.088*math.sin(a),1.352)),.012) for a in[i*pi/12 for i in range(24)]],TC,6,True,M.Identity(4)); w=V((s*.279,.006,.888))
        loft(L,[(s*.080,-.003,.955,.078,.100,.95),(s*.088,-.001,.90,.094,.111,.96),(s*.092,.001,.85,.100,.113,.98),(s*.095,.003,.77,.097,.104,1),(s*.101,.008,.62,.084,.089,1)],SF,30,fd=.006,seed=s*2+7,sub=6); loft(L,[(s*.101,.008,.625,.085,.090,1),(s*.102,.011,.585,.078,.083,1),(s*.103,.013,.545,.085,.090,1),(s*.104,.014,.50,.077,.082,1),(s*.104,.012,.46,.084,.089,1),(s*.105,.008,.425,.077,.083,1)],RB,30,sub=4); loft(L,[(s*.105,.008,.43,.081,.087,1),(s*.106,-.002,.32,.080,.086,1),(s*.107,-.008,.22,.074,.080,1),(s*.108,-.010,.17,.072,.078,1)],SF,28,fd=.005,seed=s+11,sub=6); L._sweep([(V((s*.096+.101*math.cos(a),.004+.107*math.sin(a),.735)),.012) for a in[i*pi/12 for i in range(24)]],TC,6,True,M.Identity(4)); hipseam(L,s,.0135,.004,'ribfab#8f8674',10); hipseam(L,s,.0045,.0175,TC,6)
        L.box((s*.205,.0,.80),(.03,.13,.17),'canvas#a89a7c',.01,2)
        loft(L,[(s*.108,-.010,.215,.079,.085,1),(s*.109,-.004,.14,.072,.088,.95),(s*.110,.016,.09,.070,.116,.86),(s*.111,.034,.055,.071,.150,.80),(s*.111,.038,.03,.072,.158,.78)],'suitfab#7a7264',28,sub=4); L.grid(lambda u,v:(s*.111+.078*math.copysign(abs(math.cos(u*2*pi))**.78,math.cos(u*2*pi)),.038+.166*math.copysign(abs(math.sin(u*2*pi))**.78,math.sin(u*2*pi)),.036*v),28,1,'rubber',closed_u=True); L.grid(lambda u,v:(s*.111+.078*v*math.cos(u*2*pi),.038+.166*v*math.sin(u*2*pi),0),28,1,'rubber',closed_u=True,flip=True); L.box((s*.111,.03,.125),(.15,.03,.022),TC,.006,2)
    # helmet: bubble with hard rear shell, twin lamps
    C=V((0,.004,1.655)); RX,RY,RZ=.142,.158,.172; sf=lambda az,el,k=1.:(C.x+RX*k*math.sin(az)*math.cos(el),C.y+RY*k*math.cos(az)*math.cos(el),C.z+RZ*k*math.sin(el)); vis=lambda az,el:abs(az)<1.42 and -.62<el<.80
    H.grid(lambda u,v:sf(-pi+2*pi*u,-1.18+(pi/2+1.18)*v),64,34,None,closed_u=True,mfn=lambda u,v:None if vis(-pi+2*pi*u,-1.18+(pi/2+1.18)*v) else 'cabin#d9d2c0'); H.grid(lambda u,v:sf(-pi+2*pi*u,-1.18+(pi/2+1.18)*v,.94),64,24,None,closed_u=True,flip=True,mfn=lambda u,v:None if vis(-pi+2*pi*u,-1.18+(pi/2+1.18)*v) else 'ribfab#4a4640'); H.grid(lambda u,v:sf(-1.45+2.9*u,-.65+1.48*v,1.012),30,20,'GLASS_visor'); rim=[sf(-1.44+2.88*i/20,-.64,1.01) for i in range(21)]+[sf(1.44,-.64+1.46*i/10,1.01) for i in range(1,11)]+[sf(1.44-2.88*i/20,.82,1.01) for i in range(1,21)]+[sf(-1.44,.82-1.46*i/10,1.01) for i in range(1,10)]; H.tube(rim,.0085,TC,8,closed=True); H.lathe([(.140,1.496),(.150,1.500),(.150,1.518),(.136,1.524)],'steel',44,c=(0,-.006,0),cap=False)
    for s in(-1,1): H.box((s*.150,.02,1.72),(.035,.075,.045),'cabin#8c8574',.01,3); H.cyl((s*.150,.062,1.72),.016,.012,'EMIT_fff6e6_7',14,'y'); H.cyl((s*.146,-.01,1.62),.034,.025,'steel',20,'x',.004)
    return [(T,w_torso),(A,w_arm),(L,w_leg)],H
if __name__=='__main__':
    who=[a for a in sys.argv[1:] if a in PEOPLE or a in('suit','sock')]
    for w in who:
        reset(); ALLCOLS.clear(); OBJ.clear(); random.seed(1)
        if w=='suit':
            L_,H=suit(); [add(p,f) for p,f in L_]; add(H,lambda c:(4,4,0)); orient_all(); import figure; OBJ.extend(figure.suit_gloves()); bake_ao(OBJ,16,.25)
            for o in OBJ: o['scale']=1.
        elif w=='sock':
            [add(p,f) for p,f in sock()]; orient_all(); bake_ao(OBJ,16,.2)
            for o in OBJ: o['scale']=1.
        else: person(w)
        export('p_'+w)
