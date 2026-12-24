"""BADGER: six wheels, a pressed face with two stripes, four jump jets and a winch. +Y ahead, Z up, metres; origin over the middle axle, .42 above the hubs' highest seat."""
import sys,os; sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'),os.path.dirname(os.path.abspath(__file__))]
from craftlib import *
PARTS=[]; _i=Part.__init__
def _reg(s,name,*a,**k): _i(s,name,*a,**k); PARTS.append(s)
Part.__init__=_reg
reset(); GY='hull#8d8a80'; BK='hull#23262a'; WH='hull#e6e1d2'; DK='darkmetal'; ST='steel'; RD='paint#a8261c'; YE='paint#d8a02a'; RB='rubber'; CP='PLAIN_a8663a_.34_1'; TI='PLAIN_9a958c_.32_1'
H=Part('HULL')
sg=lambda v,e:math.copysign(abs(v)**e,v)
def sec(y,hw,z0,z1,e,a,o=0): zc,hh=(z0+z1)/2,(z1-z0)/2; return((hw+o)*sg(math.cos(a),2/e),y,zc+(hh+o)*sg(math.sin(a),2/e))
def body(p,S,m,a0=0,a1=2*pi,nu=48,nv=None,o=0,uvt=None,y0=None,y1=None):
    """a skin through cross-sections (y, half width, bottom, top, squareness), smoothly joined"""
    Y=np.array([s[0] for s in S]); C=[np.array([s[i] for s in S]) for i in range(1,5)]; n=nv or (len(S)-1)*5
    t=np.linspace(0,1,len(S)); from scipy.interpolate import PchipInterpolator as Pc; F=[Pc(t,Y)]+[Pc(t,c) for c in C]; full=abs(a1-a0-2*pi)<1e-6
    if y0 is not None: # only the stretch between two frames
        q=np.linspace(0,1,2001); yy=F[0](q); ta,tb=np.interp([y0,y1],yy,q) if yy[-1]>yy[0] else (0,1); F=[(lambda v,f=f:f(ta+(tb-ta)*v)) for f in F]
    p.grid(lambda u,v:sec(float(F[0](v)),float(F[1](v)),float(F[2](v)),float(F[3](v)),float(F[4](v)),a0+(a1-a0)*u,o),nu,n,m,closed_u=full,flip=True)
def cap(p,s,m,o=0,back=False,k=5):
    p.grid(lambda u,v:(lambda q:((q[0])*(v),q[1]+(.05*(1-v**3))*(-1 if back else 1),(s[2]+s[3])/2+(q[2]-(s[2]+s[3])/2)*v))(sec(*s,2*pi*u,o)),48,k,m,closed_u=True,flip=not back)
# ---- the tub, under everything
tub=[(-2.42,.70,-.12,.52,5),(-2.30,.84,-.26,.60,6),(-1.6,.88,-.34,.62,7),(0,.88,-.36,.62,7),(1.0,.84,-.34,.62,7),(1.9,.70,-.26,.52,6),(2.30,.58,-.14,.44,5)]
body(H,tub,BK); cap(H,tub[0],BK,back=True); cap(H,tub[-1],BK)
H.box((0,0,-.375),(1.1,4.0,.05),DK,.015,2); [H.box((0,y,-.41),(1.0,.08,.05),ST,.01) for y in(-1.8,-1.2,-.6,0,.6,1.2,1.8)]; [H.cyl((sx*.42,y,-.44),.022,.02,ST,6) for sx in(-1,1) for y in(-1.8,-1.2,-.6,0,.6,1.2,1.8)]
for s in(-1,1): H.box((s*.93,0,.30),(.10,3.9,.14),DK,.02,2); [H.box((s*.90,y,.10),(.10,.20,.34),DK,.02,2) for y in(-1.25,-.5,.5,1.25)]
# ---- the face: a long bonnet, white, with two black stripes over the eyes
fc=[(.98,.90,.30,.86,3.6),(1.35,.86,.28,.84,3.2),(1.80,.76,.24,.76,2.9),(2.20,.60,.18,.64,2.6),(2.48,.44,.14,.52,2.4),(2.62,.32,.15,.42,2.2)]
def band(d0,d1,m,o,n=10): body(H,fc,m,pi/2-d1,pi/2-d0,n,30,o)
band(-.17,.17,WH,.012); [band(*((.17,.62) if s>0 else (-.62,-.17)),BK,.006) for s in(-1,1)]; [band(*((.62,1.62) if s>0 else (-1.62,-.62)),WH,.012,14) for s in(-1,1)]; body(H,fc,BK,pi/2+1.62,pi/2+2*pi-1.62,30,30,0)
cap(H,fc[-1],BK,.004); H.lathe([(0,.10),(.07,.095),(.12,.07),(.145,.02),(.14,-.05)],RB,24,'y',c=(0,2.62,.33),cap=False) # the nose: a bumper pad
for d in(-.17,.17,-.62,.62): # the edge of each stripe is a pressed bead
    F=[sec(*s,pi/2-d,.013) for s in fc]; H.tube(F,.007,DK,6,smoothn=4)
for x in(-.055,.055): H.box((x,1.02,.885),(.02,.16,.02),DK,.004)
for s in(-1,1): # bonnet catches, louvres in the white cheeks
    H.box((s*.70,1.15,.74),(.05,.10,.05),ST,.01,2,rot=(0,s*.7,0)); [H.box((s*(.872-.012*k),1.30+.075*k,.52-.008*k),(.022,.035,.20),BK,.006,1,rot=(0,s*.10,-s*.12)) for k in range(7)]
# ---- eyes: headlamps in the stripes, with lids
for s in(-1,1):
    L=(s*.40,2.18,.52)
    with H.at(*L,rx=.03,rz=-s*.06): H.lathe([(.0,-.22),(.12,-.20),(.165,-.08),(.172,.06),(.195,.085),(.195,.125),(.168,.13),(.160,.10)],BK,30,'y',cap=False); H.lathe([(.180,.082),(.203,.09),(.203,.12),(.180,.128)],ST,30,'y',cap=False); H.lathe([(.160,.10),(.11,.02),(.045,-.03),(0,-.03)],'steel',28,'y',cap=False); H.grid(lambda u,v:(.205*math.cos(pi*u),.02+.16*v,.02+.205*math.sin(pi*u)*(1-.1*v)),16,4,BK,flip=True); H.grid(lambda u,v:(.198*math.cos(pi*u),.02+.16*v,.02+.198*math.sin(pi*u)*(1-.1*v)),16,4,DK)
    E=Part('LAMP_'+('l' if s<0 else 'r'),origin=L,rot=(.03,0,-s*.06)); E.lathe([(0,.115),(.09,.112),(.158,.10)],'EMIT_fff0d6_6',26,'y',cap=False); empty('P_lamp_'+('l' if s<0 else 'r'),(L[0],L[1]+.2,L[2]))
# ---- bumper, winch, tow hooks
H.tube([(-1.02,2.36,.02),(-.86,2.62,.02),(-.45,2.76,.02),(.45,2.76,.02),(.86,2.62,.02),(1.02,2.36,.02)],.075,DK,14,smoothn=5); [H.cyl((s*1.02,2.36,.02),.085,.06,RB,14,rot=(pi/2,0,s*.6)) for s in(-1,1)]; [H.tube([(s*.42,2.74,.02),(s*.40,2.30,-.02)],.05,DK,10) for s in(-1,1)]; [H.tube([(s*.45,2.74,.04),(s*.42,2.80,.30),(s*.36,2.72,.52),(s*.30,2.42,.60)],.028,DK,10,smoothn=5) for s in(-1,1)]
H.box((0,2.60,-.10),(.86,.30,.06),DK,.01); [H.box((s*.30,2.60,.0),(.05,.26,.22),BK,.015,2) for s in(-1,1)]; H.cyl((0,2.60,.0),.075,.55,ST,22,'x'); [H.lathe([(.075,x-.008),(.092,x),(.075,x+.008)],'PLAIN_d8cfb4_.8_0',20,'x',(0,2.60,0),cap=False) for x in np.linspace(-.22,.22,19)]; H.cyl((.40,2.60,.0),.085,.16,YE,20,'x',bev=.02)
H.box((0,2.78,.0),(.24,.05,.10),ST,.015,2); H.tube([(0,2.68,.0),(0,2.82,.0),(0,2.86,-.05)],.011,'PLAIN_d8cfb4_.8_0',6); H.tube([(0,2.86,-.05),(0,2.90,-.11),(0,2.86,-.17),(0,2.81,-.14)],.016,RD,8,smoothn=5)
for s in(-1,1): H.torus((s*.66,2.76,-.10),.05,.016,RD,16,8,'x')
# ---- fenders: flat, folded, one over each wheel, with a rubber lip
for s in(-1,1):
    for y0 in(-1.75,0,1.75):
        A=[(y0+.70*math.cos(a),-.04+.72*math.sin(a)) for a in np.linspace(.30,pi-.30,9)]
        if y0==1.75: A=[(y0+.66*math.cos(a),-.04+.70*math.sin(a)) for a in np.linspace(.55,pi-.30,8)]
        q=lambda u,v,o=0,A=A:(s*(.90+.52*v),*(lambda i,f:((A[i][0]*(1-f)+A[i+1][0]*f),(A[i][1]*(1-f)+A[i+1][1]*f)+o-.03*v**4))(min(int(u*(len(A)-1)),len(A)-2),u*(len(A)-1)-min(int(u*(len(A)-1)),len(A)-2)))
        H.grid(lambda u,v:q(u,v,.0),(len(A)-1)*2,5,GY,flip=s>0); H.grid(lambda u,v:q(u,v,-.022),(len(A)-1)*2,5,BK,flip=s<0); H.tube([(s*1.425,a,b-.04) for a,b in A],.024,RB,8); [H.cyl((s*1.18,a*.5+c*.5,(b+d)/2+.006),.016,.02,ST,6) for (a,b),(c,d) in zip(A[1:-1:2],A[2::2])]
    H.box((s*1.10,.875,.50),(.36,.34,.035),'grate',.008); H.box((s*1.10,-.875,.50),(.36,.34,.035),'grate',.008); H.tube([(s*1.00,-.55,-.12),(s*1.20,-.55,-.22),(s*1.20,.55,-.22),(s*1.00,.55,-.12)],.032,YE,10,smoothn=3)
# ---- lower cabin and doors
cb=[(-1.06,.90,.40,.94,7),(-.5,.95,.40,.96,7),(.4,.95,.40,.96,7),(1.06,.90,.40,.92,7)]; YA,YB=-.235,.862; AD=pi+.435 # the pilot's door is cut out of the left side and hung on its own hinges
body(H,cb,GY,.752*pi,2.248*pi,48,5,y0=-1.06,y1=YA); body(H,cb,GY,AD,2.248*pi,36,8,y0=YA,y1=YB); body(H,cb,GY,.752*pi,2.248*pi,48,3,y0=YB,y1=1.06); cap(H,cb[0],GY,back=True)
HG=V((-.957,.872,.70)); D=Part('A_door',origin=tuple(HG))
with D.at(-HG.x,-HG.y,-HG.z):
    body(D,cb,GY,.752*pi,AD,16,10,o=.003,y0=YA+.012,y1=YB-.012); D.box((-.885,.31,.79),(.05,1.05,.30),'cabin#6b6a5e',.02,2); D.box((-.92,.31,.475),(.07,1.06,.03),DK,.006); D.box((-.915,YA+.02,.70),(.06,.03,.46),DK,.006); D.box((-.915,YB-.03,.70),(.06,.03,.44),DK,.006)
    D.box((-.855,.30,.72),(.05,.62,.10),'ribfab#6a3f2c',.02,2); D.tube([(-.83,.05,.80),(-.79,.08,.86),(-.79,.40,.86),(-.83,.43,.80)],.013,DK,8,smoothn=4); D.box((-.965,-.10,.80),(.035,.16,.035),DK,.012,2); D.box((-.955,-.10,.80),(.02,.22,.09),BK,.01,2); D.tube([(-.858,.62,.84),(-.835,.62,.84),(-.828,.62,.79),(-.835,.62,.74)],.009,ST,8,smoothn=3)
    A0,A1,B0,B1=[V(q) for q in((-.868,.93,.945),(-.752,.612,1.585),(-.918,-.185,.955),(-.786,-.170,1.585))]; D.tube([A0,A1,B1,B0],.017,BK,8,smoothn=0); D.tube([A0,(-.925,.40,.957),B0],.020,RB,8)
for q in((-.957,.872,.55),(-.957,.872,.80)): H.box((q[0]+.03,q[1]+.03,q[2]),(.07,.06,.05),DK,.008)
[H.box(c,d,'cabin#6b6a5e',.008) for c,d in (((-.885,YA-.012,.70),(.09,.02,.50)),((-.885,YB+.012,.70),(.09,.02,.50)),((-.885,.31,.452),(.09,1.09,.02)))] # the frame it shuts against
for s in(-1,1):
    H.tube([(s*.955,.86,.93),(s*.957,.86,.46),(s*.957,-.24,.46),(s*.955,-.24,.93)],.012 if s>0 else .006,RB,6,smoothn=0)
    if s>0: H.box((s*.965,-.10,.80),(.035,.16,.035),DK,.012,2); H.box((s*.955,-.10,.80),(.02,.22,.09),BK,.01,2)
    [H.cyl((s*.97,.89,z),.026,.10,DK,10) for z in(.55,.80)]
    n=Part('DECAL_BADGER_'+('l' if s<0 else 'r')); n.grid(lambda u,v:(s*(.957),.31+((u-.5)*.82)*s,.52+.155*v),2,1,'DECAL_BADGER',uvfn=lambda u,v:(u,v),flip=s<0)
    # ears: two round mirrors
    H.tube([(s*.86,.98,.95),(s*1.12,1.05,1.12),(s*1.16,1.04,1.22)],.016,DK,8,smoothn=4); H.lathe([(0,-.035),(.085,-.03),(.115,0),(.115,.02),(.10,.025)],BK,24,'y',(s*1.18,1.03,1.28),cap=False); H.lathe([(0,.02),(.10,.02)],'PLAIN_dfe6e8_.05_1',24,'y',(s*1.18,.985,1.28),rot=(0,0,pi),cap=False)
# ---- glass house: pillars, roof, cage
P={s:dict(a0=(s*.86,1.02,.93),a1=(s*.74,.66,1.62),b0=(s*.92,-.24,.95),b1=(s*.78,-.22,1.66),c0=(s*.88,-1.02,.93),c1=(s*.76,-.90,1.62)) for s in(-1,1)}
for s in(-1,1): q=P[s]; H.tube([q['a0'],q['a1']],.040,BK,10); H.tube([q['b0'],q['b1']],.036,BK,10); H.tube([q['c0'],q['c1']],.042,BK,10); H.tube(([q['a0'],(s*.93,.40,.955)] if s>0 else [])+[q['b0'],(s*.93,-.64,.955),q['c0']],.026,RB,8)
H.tube([P[-1]['a0'],(0,1.10,.93),P[1]['a0']],.030,RB,8,smoothn=4); H.tube([P[-1]['c0'],P[1]['c0']],.030,RB,8)
rf=[(-.98,.70,1.56,1.66,4),(-.88,.78,1.56,1.70,4.5),(-.2,.80,1.57,1.735,4.5),(.5,.77,1.57,1.715,4.5),(.70,.70,1.56,1.66,4)]; body(H,rf,WH); cap(H,rf[0],WH,back=True); cap(H,rf[-1],WH); [body(H,rf,BK,pi/2+s*.5-.17,pi/2+s*.5+.17,6,20,.006) for s in(-1,1)] # stripes run on over the roof
G=Part('GLASS_dome')
def pane(a,b,c,d,o,flip=False): A,B,C_,D=[V(p) for p in(a,b,c,d)]; O=V(o); G.grid(lambda u,v:tuple((A*(1-u)+B*u)*(1-v)+(D*(1-u)+C_*u)*v+O*(4*u*(1-u))),8,4,'GLASS_clear',flip=flip)
for s in(-1,1):
    q=P[s]; pane((0,1.085,.94),q['a0'],q['a1'],(0,.70,1.60),(0,.012,0),s<0)
    if s>0: pane(q['a0'],q['b0'],q['b1'],q['a1'],(s*.012,0,0),s>0)
    else: G2=Part('GLASS_door',origin=tuple(HG)); O_=HG; q2=[V(v)-HG for v in((-.868,.93,.945),(-.918,-.185,.955),(-.786,-.170,1.585),(-.752,.612,1.585))]; G2.grid(lambda u,v:tuple((q2[0]*(1-u)+q2[1]*u)*(1-v)+(q2[3]*(1-u)+q2[2]*u)*v+V((-.012*4*u*(1-u),0,0))),8,4,'GLASS_clear')
    pane(q['b0'],q['c0'],q['c1'],q['b1'],(s*.012,0,0),s>0)
pane(P[-1]['c0'],P[1]['c0'],P[1]['c1'],P[-1]['c1'],(0,-.015,0),True)
for s in(-1,1): # wipers
    H.tube([(s*.40,1.115,.945),(s*.22,1.085,1.00)],.008,DK,6); H.box((s*.22,1.078,1.006),(.50,.016,.018),RB,.003,1,rot=(0,s*.10,0)); H.cyl((s*.40,1.11,.94),.022,.05,DK,10,rot=(-.5,0,0))
# ---- lamp bar on the brow, beacon, whip
B=Part('LAMP_bar'); H.tube([(-.62,.74,1.70),(-.60,.80,1.80),(.60,.80,1.80),(.62,.74,1.70)],.022,DK,10,smoothn=4)
for i in range(4): x=-.42+i*.28; H.lathe([(0,-.09),(.06,-.08),(.082,-.02),(.086,.05),(.075,.055)],BK,20,'y',(x,.82,1.885),cap=False); H.box((x,.80,1.80),(.03,.03,.08),DK,.006); B.lathe([(0,.050),(.045,.048),(.074,.042)],'EMIT_e8f4ff_5',18,'y',(x,.82,1.885),cap=False)
H.cyl((-.60,-.62,1.76),.05,.12,'EMIT_ff9a22_1.4',16,bev=.02); H.cyl((-.60,-.62,1.70),.065,.03,ST,16)
W=Part('A_whip',origin=(.66,-.78,1.70)); W.cyl((0,0,.05),.022,.10,ST,12); W.tube([(0,0,.10),(0,-.06,.7),(0,-.16,1.25)],.006,DK,6,smoothn=6); W.grid(lambda u,v:(.02*math.sin(u*6),-.10-.26*u+(-.05*v),.93+.17*v+.03*math.sin(u*5)),10,3,'canvas#b8321f'); W.grid(lambda u,v:(.02*math.sin(u*6)-.003,-.10-.26*u+(-.05*v),.93+.17*v+.03*math.sin(u*5)),10,3,'canvas#b8321f',flip=True)
# ---- the back: battery hump with fins, cans, spare wheel, ladder
H.box((0,-1.62,.76),(1.20,1.02,.34),GY,.06,3); [H.box((0,-1.20-.085*k,.96),(1.0,.022,.12),DK,.006) for k in range(10)]; H.box((0,-1.62,.945),(1.10,.90,.03),DK,.008)
for s in(-1,1):
    for k in range(2): H.box((s*.76,-1.42-.40*k,.84),(.20,.34,.42),(RD if (k+(s>0))%2 else YE),.03,2); H.tube([(s*.76,-1.52-.40*k,1.06),(s*.76,-1.50-.40*k,1.12),(s*.76,-1.34-.40*k,1.12),(s*.76,-1.32-.40*k,1.06)],.014,(RD if (k+(s>0))%2 else YE),8,smoothn=3); [H.tube([(s*.87,-1.55-.40*k+.26*a,.70+.28*b),(s*.87,-1.42-.40*k,.84)],.008,DK,6) for a in(0,1) for b in(0,1)]
    H.box((s*.76,-1.62,.70),(.24,.84,.03),ST,.008); H.tube([(s*.88,-1.18,.92),(s*.88,-2.04,.92)],.012,RB,6)
    [H.box((s*.56,-2.44,z),(.12,.05,.08),c,.015,2) for z,c in((.44,'EMIT_ff2a14_1.6'),(.34,'EMIT_ffb060_.8'))]; H.box((s*.56,-2.425,.39),(.17,.04,.24),BK,.015,2)
def tyre(p,x=0,spokes=True):
    """a wheel without air: woven steel, chevron bars, a drum hub on bent leaves"""
    p.lathe([(.440,-.205),(.480,-.215),(.505,-.17),(.512,0),(.505,.17),(.480,.215),(.440,.205)],DK,44,'x',cap=False); p.lathe([(.440,-.205),(.452,0),(.440,.205)],DK,44,'x',cap=False,rot=None)
    for i in range(22):
        a=2*pi*i/22
        for s in(-1,1): p.box((s*.105,.515*math.cos(a+s*.05),.515*math.sin(a+s*.05)),(.215,.050,.032),TI,.008,1,rot=(a+s*.05-pi/2,0,0)) if False else p.tube([(s*.005,.522*math.cos(a),.522*math.sin(a)),(s*.21,.512*math.cos(a+.13),.512*math.sin(a+.13))],.017,TI,6)
    if not spokes: return
    for i in range(10):
        a=2*pi*i/10
        for s in(-1,1): p.tube([(s*.13,.15*math.cos(a),.15*math.sin(a)),(s*.17,.30*math.cos(a+.34),.30*math.sin(a+.34)),(s*.15,.445*math.cos(a+.18),.445*math.sin(a+.18))],.017,TI,7,smoothn=5)
    p.lathe([(0,-.17),(.10,-.17),(.15,-.13),(.165,0),(.15,.13),(.10,.17),(0,.17)],GY,26,'x'); [p.cyl((s*.172,.075*math.cos(2*pi*i/6),.075*math.sin(2*pi*i/6)),.014,.02,ST,6,'x') for i in range(6) for s in(-1,1)]; [p.lathe([(0,.0),(.045,.0),(.05,-.02)],RD,18,'x',(s*.185,0,0),cap=False,rot=(0,0,0 if s>0 else pi)) for s in(-1,1)]
with H.at(0,-2.52,.80,rz=pi/2): tyre(H)
H.box((0,-2.36,.72),(.5,.14,.12),DK,.02); H.cyl((0,-2.62,.80),.05,.06,YE,16,'y',bev=.01)
for s in(-1,1): H.tube([(s*.50,-2.16,.62),(s*.50,-2.40,.60),(s*.50,-2.42,-.22)],.018,YE,8,smoothn=3) if False else None
[H.tube([(x-.11,-2.47,z),(x+.11,-2.47,z)],.014,YE,8) for x in(.74,) for z in(.42,.18,-.06)]; [H.tube([(x,-2.30,.52),(x,-2.47,.50),(x,-2.47,-.12)],.014,YE,8,smoothn=3) for x in(.63,.85)]
# ---- jump jets: four pots in the corners between the wheels, on trunnions
for s,nm in((-1,'l'),(1,'r')):
    J=Part('A_jet_'+nm,origin=(s*.98,-.875,.04))
    for y in(0,1.75):
        with J.at(0,y,0): J.lathe([(.0,.24),(.09,.235),(.12,.20),(.125,.02),(.075,-.05),(.07,-.08),(.115,-.20),(.150,-.30),(.142,-.30),(.105,-.20),(.055,-.09)],TI,26,cap=False); [J.lathe([(.126,z),(.140,z+.012),(.126,z+.024)],CP,24,cap=False) for z in(.04,.10,.16)]; J.lathe([(.052,-.10),(0,-.09)],'EMIT_ff8030_.4',16,cap=False); J.cyl((-s*.09,0,.08),.045,.14,DK,14,'x')
    for y in(0,1.75): H.box((s*.90,-.875+y,.12),(.10,.22,.22),DK,.02,2); H.tube([(s*.86,-.875+y,.30),(s*.96,-.875+y+.10,.36),(s*.98,-.875+y,.30)],.018,CP,8,smoothn=5)
    empty('P_jet_'+nm+'0',(s*.98,-.875,-.28)); empty('P_jet_'+nm+'1',(s*.98,.875,-.28))
# ---- wheels and the arms that carry them
for s,nm in((-1,'l'),(1,'r')):
    for i,y in enumerate((1.75,0,-1.75)):
        w=Part(f'A_wheel_{nm}{i}',origin=(s*1.32,y,-.42)); tyre(w)
        d=-1 if i==0 else 1 # the pivot lies towards the middle of the car
        a=Part(f'A_link_{nm}{i}',origin=(s*.93,y+d*.62,-.24)); a.cyl((0,0,0),.075,.16,DK,18,'x',bev=.015); a.tube([(0,0,0),(s*.02,-d*.34,-.02),(s*.12,-d*.62,-.18),(s*.24,-d*.62,-.18)],.050,GY,12,smoothn=4); a.tube([(0,-d*.05,.03),(s*.02,-d*.34,.03),(s*.05,-d*.50,-.05)],.018,CP,8,smoothn=4)
        a.cyl((s*.0,-d*.26,.19),.055,.30,YE,16,rot=(d*.30,0,0),bev=.01); [a.torus((0,-d*(.225+.016*k),.08+.052*k),.066,.011,ST,18,6,rot=(d*.30,0,0)) for k in range(6)]; a.cyl((0,-d*.20,.0),.03,.14,ST,12,rot=(d*.30,0,0))
# ---- arm at the right cheek, turret on the roof
A1=Part('A_arm1',origin=(.88,2.02,.44)); H.box((.80,1.98,.36),(.16,.24,.14),DK,.02,2); A1.cyl((0,0,0),.085,.16,YE,18,'x',bev=.02); A1.tube([(0,0,0),(0,.62,.16)],.048,YE,12); A1.tube([(.06,.06,-.02),(.055,.50,.09)],.022,ST,10); A1.cyl((0,.62,.16),.07,.15,YE,18,'x',bev=.02)
A2=Part('A_arm2',origin=(.88,2.64,.60)); A2.tube([(0,0,0),(0,.52,-.16)],.040,YE,12); A2.tube([(-.05,.03,.02),(-.05,.40,-.10)],.018,ST,8); A2.cyl((0,.55,-.17),.055,.10,DK,16,'y',bev=.012)
for s,nm in((-1,'a'),(1,'b')): c=Part('A_claw_'+nm,origin=(.88+s*.03,3.24,.42)); c.tube([(0,0,0),(s*.075,.07,0),(s*.075,.16,0),(s*.012,.235,0)],.018,ST,8,smoothn=4); c.box((s*.012,.225,0),(.016,.05,.05),RB,.004)
H.cyl((0,-.38,1.75),.15,.08,DK,22,bev=.015); TU=Part('A_turret',origin=(0,-.38,1.80)); TU.cyl((0,0,.02),.17,.07,BK,24,bev=.02); [TU.box((s*.11,0,.12),(.035,.16,.18),BK,.012,2) for s in(-1,1)]; [TU.cyl((s*.135,0,.15),.032,.03,ST,12,'x') for s in(-1,1)]
from heads import heads; heads(Part,(0,-.38,1.95))
# ---- what the workshop bolts on: each set includes the ones before it
def cage(f,m,r=.032):
    for s in(-1,1): f.tube([(s*.98,1.12,.62),(s*.92,1.06,1.00),(s*.84,.72,1.70),(s*.86,-.30,1.80),(s*.84,-1.02,1.68),(s*.96,-1.16,.98),(s*.96,-1.20,.62)],r,m,10,smoothn=4)
    for y,z in((.72,1.72),(-1.0,1.70)): f.tube([(-.84,y,z),(0,y,z+.05),(.84,y,z)],r,m,10,smoothn=4)
def bull(f,m): f.tube([(-.60,2.78,-.02),(-.66,2.70,.42),(-.44,2.56,.76),(.44,2.56,.76),(.66,2.70,.42),(.60,2.78,-.02)],.040,m,12,smoothn=5); [f.tube([(s*.22,2.80,.02),(s*.20,2.60,.74)],.026,m,10) for s in(-1,1)]
def plates(f,m):
    for s in(-1,1): f.box((s*1.00,.30,.68),(.035,1.02,.36),m,.012,2); f.box((s*.99,-.66,.68),(.035,.62,.36),m,.012,2); [f.cyl((s*1.022,y,z),.018,.02,ST,6,'x') for y in(-.18,.78,-.92,-.42) for z in(.55,.81)]
def belly(f,m): f.box((0,0,-.45),(1.3,3.7,.06),m,.02,2); f.box((0,2.10,-.26),(1.05,.72,.05),m,.02,2,rot=(.42,0,0)); f.box((0,-2.10,-.26),(1.2,.72,.05),m,.02,2,rot=(-.42,0,0))
for i,(m,fs) in enumerate(((ST,(bull,)),(CP,(bull,cage)),(WH,(bull,cage,plates)),(RD,(bull,cage,plates,belly)))):
    f=Part(f'U_frame{i+2}'); [g(f,m) for g in fs]
# ---- inside
I=Part('CABIN'); I.box((0,0,.636),(1.7,2.0,.03),'rubberfloor',.01); I.box((0,-.98,.80),(1.7,.04,.30),'cabin#6b6a5e',.01); I.grid(lambda u,v:(float(np.interp(v,[0,.1,.5,.9,1],[.69,.76,.785,.755,.68]))*(1-2*u),-.95+1.64*v,1.566+.03*math.sin(pi*u)),8,10,'cabin#8f8a7c'); I.box((.885,0,.79),(.05,1.96,.31),'cabin#6b6a5e',.02,2); I.box((-.885,-.615,.79),(.05,.73,.31),'cabin#6b6a5e',.02,2); I.box((-.885,.93,.79),(.05,.10,.31),'cabin#6b6a5e',.01); I.box((.855,.30,.72),(.05,.62,.10),'ribfab#6a3f2c',.02,2); I.tube([(.83,.05,.80),(.79,.08,.86),(.79,.40,.86),(.83,.43,.80)],.013,DK,8,smoothn=4)
for x in(-.40,.40):
    with I.at(x,-.36,.72): I.box((0,.02,0),(.50,.52,.15),'ribfab#6a3f2c',.05,3); I.box((0,-.27,.36),(.48,.14,.66),'ribfab#6a3f2c',.05,3,rot=(.17,0,0)); I.box((0,-.385,.80),(.28,.10,.18),'ribfab#6a3f2c',.04,3); [I.tube([(s*.14,-.18,.66),(s*.15,-.10,.40),(s*.17,-.06,.10)],.018,'canvas#4a4a42',6,smoothn=4) for s in(-1,1)]
with I.at(0,.86,.90): # dashboard: a plank of it, then dials
    I.box((0,.02,-.12),(1.66,.30,.24),'cabin#3b3f3c',.05,3); I.box((0,-.10,.03),(1.62,.10,.17),'cabin#59584c',.03,3,rot=(-.35,0,0)); I.box((0,.07,.045),(1.60,.26,.05),'ribfab#3a2a22',.02,3)
    scr(I,(.08,-.165,.03),.30,.17,'SCR_c_sonar',(pi/2-.35,0,0)); scr(I,(-.40,-.165,.035),.24,.15,'SCR_c_dive',(pi/2-.35,0,0)); scr(I,(.44,-.165,.03),.24,.15,'SCR_c_body',(pi/2-.35,0,0)); [I.cyl((x,-.155,.03),.045,.03,ST,20,rot=(pi/2-.35,0,0)) for x in(-.64,-.17,.66)]; [I.cyl((x,-.166,.027),.038,.02,'PLAIN_e8e2d0_.4_0',20,rot=(pi/2-.35,0,0)) for x in(-.64,-.17,.66)]
    [I.cyl((-.62+i*.10,-.13,-.075),.010,.03,('EMIT_ffb040_1.4' if i%5==1 else 'EMIT_60ff90_1' if i%6==0 else 'steel'),8,rot=(pi/2-.35,0,0)) for i in range(13)]
S0=Part('A_wheelhand',origin=(-.40,.56,.98),rot=(-1.05+pi/2-pi/2,0,0)); S0.torus((0,0,0),.175,.016,RB,30,10); [S0.tube([(0,0,-.03),(.17*math.cos(a),.17*math.sin(a),0)],.011,ST,6) for a in(-pi/2,pi/6,5*pi/6)]; S0.cyl((0,0,-.03),.04,.04,YE,18,bev=.01); I.tube([(-.40,.555,.965),(-.40,.80,.84)],.026,DK,10)
I.tube([(.02,.40,.70),(.02,.36,.84)],.014,ST,8); I.lathe([(0,.03),(.022,.022),(.028,0),(.02,-.025)],RD,14,c=(.02,.355,.865),cap=False); I.box((0,.10,.68),(.18,.70,.12),'cabin#4a4a42',.03,2); [I.box((x,.66,.70),(.09,.03,.12),RB,.006,1,rot=(.5,0,0)) for x in(-.50,-.34)]
I.box((0,.46,1.545),(.60,.20,.05),'cabin#59584c',.02,2); [I.box((x,.40,1.515),(.05,.03,.03),'EMIT_ffcf90_1.6',.005) for x in(-.2,0,.2)]; I.box((0,.74,1.47),(.26,.03,.08),BK,.02,2); I.box((0,.722,1.47),(.23,.006,.06),'PLAIN_dfe6e8_.05_1',.002)
I.box((.60,.72,.985),(.20,.14,.05),'PLAIN_c8b48a_.9_0',.004,1,rot=(0,0,.2)); I.cyl((.06,.10,.79),.042,.11,'enamel#d8d2c0',18,bev=.008); I.torus((.115,.10,.79),.028,.007,'enamel#d8d2c0',14,6,'y') # the map, the mug
C=Part('A_charm',origin=(0,.735,1.42)); C.tube([(0,0,0),(0,0,-.13)],.0025,'canvas#b8321f',4); C.torus((0,0,-.150),.020,.0055,CP,18,8,'y'); C.cyl((0,0,-.205),.006,.075,CP,10); [C.box((.012,0,-.222-.013*k),(.020,.006,.008),CP,.001) for k in range(2)] # the key
empty('P_eye',(-.38,.20,1.24)); empty('P_tool',(0,.25,1.95)); empty('P_bill',(0,2.7,.3)); empty('P_claw',(.88,3.38,.42)); empty('P_bub_l',(-.6,-2.4,-.2)); empty('P_bub_r',(.6,-2.4,-.2)); empty('P_winch',(0,2.86,-.05))
for q in PARTS:
    if len(q.bm.faces): q.build(34)
print('EXPORT parts',len(bpy.data.objects))
if arg('look'):
    S='/tmp/claude-0/s/694743953794/scratchpad/'
    for o in bpy.data.objects:
        if o.name.startswith('T_') and o.name!='T_flash' or o.name.startswith('U_'): o.hide_render=True
    for o in bpy.data.objects:
        if 'wheel_' in o.name: o.location.z-=.2
    render(S+'c1.jpg',(4.6,5.4,2.4),(0,.1,.2),42,(960,640),24); render(S+'c2.jpg',(-5.0,-5.2,2.6),(0,-.3,.3),42,(960,640),24); render(S+'c3.jpg',(-.38,.0,1.24),(-.2,3,.95),16,(960,640),24)
    for o in bpy.data.objects:
        if o.name in('A_door','GLASS_door'): o.rotation_euler=(0,0,-1.15)
    render(S+'c4.jpg',(-3.4,-.9,1.9),(-.7,.3,.7),40,(960,640),24)
    sys.exit()
bake_ao([o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith(('GLASS','DECAL','T_','U_'))],24,1.0); export('badger')
