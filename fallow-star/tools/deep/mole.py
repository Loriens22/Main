"""MOLE, Pell's old car: four wheels, a long soft-looking bonnet with a pink bumper on the end of it, two very small lamps, and in front two spades like hands. In the house it is the size of a toy. +Y ahead, Z up, metres, origin on the floor under the middle."""
from roomkit import *
for k in TILE: TILE[k]/=2.6
SP[0]=30; BD='PLAIN_4a3a36_.62_.0'; BR_='PLAIN_33272a_.7_0'; CR='paint#d8b070'; PK='PLAIN_d98a92_.32_0'; YE='paint#c89a3a'; RU='rustmetal'; TA='canvas#7a7a52'; DKM='darkmetal'; STL='steel'; RBB='rubber'
from scipy.interpolate import PchipInterpolator as Pc
def skin(p,S,m,a0=0,a1=2*pi,nu=44,n=None,o=0,mfn=None): # through sections (y, half width, bottom, top, squareness)
    t=np.linspace(0,1,len(S)); F=[Pc(t,np.array([s[i] for s in S],float)) for i in range(5)]; g=lambda v,e:math.copysign(abs(v)**e,v)
    def f(u,v): y,hw,z0,z1,e=[float(q(v)) for q in F]; a=a0+(a1-a0)*u; zc,hh=(z0+z1)/2,(z1-z0)/2; return((hw+o)*g(math.cos(a),2/e),y,zc+(hh+o)*g(math.sin(a),2/e))
    p.grid(f,nu,n or (len(S)-1)*6,m,closed_u=abs(a1-a0-2*pi)<1e-6,flip=True,mfn=mfn); return f
L('mole'); ANG['mole']=(-.85,1.05,.42)
B=P('BODY'); H0=.50 # hubs
# one body, nose to tail, like something that has been stroked a good deal
S=[(-2.02,.05,.70,.86,2),(-2.0,.62,.42,1.06,3),(-1.80,.82,.36,1.22,4),(-1.2,.90,.34,1.30,4.6),(-.4,.92,.34,1.18,4.4),(.45,.90,.34,1.10,4),(1.05,.80,.36,1.04,3.2),(1.6,.62,.40,.92,2.7),(2.05,.42,.44,.80,2.3),(2.32,.26,.48,.72,2.1),(2.40,.16,.52,.68,2)]
f=skin(B,S,BD,nu=64,n=84,mfn=lambda u,v:BR_ if (math.sin(u*2*pi)<-.35) else BD)
ball_=lambda p,c,r,m,n=16,s=(1,1,1):p.grid(lambda u,v:(c[0]+r*s[0]*math.cos((v-.5)*pi)*math.cos(u*2*pi),c[1]+r*s[1]*math.cos((v-.5)*pi)*math.sin(u*2*pi),c[2]+r*s[2]*math.sin((v-.5)*pi)),n,n//2,m,closed_u=True,smooth=True)
def nose(x,y,z): d=ell(x,y,z,(0,2.46,.60),(.185,.16,.15)); d=smin(d,ell(np.abs(x),y,z,(.085,2.57,.60),(.075,.055,.075)),.05); d=smax(d,-ell(np.abs(x),y,z,(.075,2.635,.59),(.030,.030,.036)),.02); return d
flesh(B,nose,(-.24,2.26,.40),(.24,2.66,.80),.014,PK,3600)
for s in(-1,1): # whiskers: feelers for kerbs
    [B.tube([(s*.17,2.36,.58+.05*k),(s*.48,2.52+.05*k,.62+.09*k),(s*.86,2.50+.10*k,.52+.16*k)],.0055,'PLAIN_e8e0d0_.5_0',5,smoothn=5) for k in(-1,0,1)]
# seams, stitched where the panels meet, a bonnet strap with a buckle
for v0 in(.30,.555,.70):
    pts=[f(a/40,v0) for a in range(0,21)]; B.tube([(q[0]*1.004,q[1],q[2]+.004) for q in pts],.008,DKM,5,cap=False); [B.box((q[0]*1.012,q[1],q[2]+.010),(.016,.05,.012),CR,.002) for q in pts[2:-1:2]]
pts=[f(a/40,.80) for a in range(0,21)]; [B.grid(lambda u,v,o=o:(lambda q:(q[0]*(1.012+o),q[1]+(v-.5)*.075,q[2]+.012+o))(f(u*.5,.80)),30,2,'leather#c89060',flip=not(o>0)) for o in(0,)]; B.box((0,f(.25,.80)[1],f(.25,.80)[2]+.022),(.10,.10,.014),'brass#e0b860',.004); B.box((0,f(.25,.80)[1],f(.25,.80)[2]+.030),(.06,.05,.012),'leather#c89060',.002)
# the eyes: very small, set a long way back in the fur
for s in(-1,1):
    c=(s*.355,1.80,.845)
    with B.at(*c,rx=.18,rz=-s*.34): B.lathe([(.0,-.10),(.055,-.08),(.082,-.02),(.088,.04),(.075,.055),(.066,.04)],BR_,26,'y',cap=False); B.lathe([(.066,.042),(.03,-.01),(0,-.02)],STL,20,'y',cap=False); B.lathe([(.074,.050),(.092,.052),(.092,.068),(.074,.070)],'brass#e0b860',26,'y',cap=False)
    E=P('LAMP_'+('l' if s<0 else 'r'),c,(.18,0,-s*.34)); E.lathe([(0,.062),(.04,.060),(.066,.050)],'EMIT_ffe2a8_5',22,'y',cap=False)
# number plate; the name; what is stuck to it after nine years
with B.at(0,2.115,.34,rx=.22): B.box((0,0,0),(.50,.02,.12),'enamel#e8e0c8',.006,2); word(B,'M 1~',(0,-.013,0),.34,.10); 
with B.at(0,-2.035,.60): B.box((0,0,0),(.50,.02,.12),'enamel#e8e0c8',.006,2); word(B,'M 1~',(0,-.013,0),.34,.10)
for s in(-1,1): # flanks
    D=P('DECAL_'+('l' if s<0 else 'r')); D.grid(lambda u,v,s=s:(s*.925,.20+(u-.5)*.78*s,.62+.17*v),2,1,'DECAL_MOLE',uvfn=lambda u,v:(u,v),flip=s<0)
    B.box((s*.925,-.42,.76),(.03,.17,.03),DKM,.008,2); [B.tube([(s*.918,y,1.02),(s*.930,y,.72),(s*.912,y,.44)],.007,DKM,5,smoothn=4) for y in(-.52,.66)]
    B.box((s*1.02,.05,.335),(.26,1.35,.035),'grate',.008); B.tube([(s*.90,-.50,.30),(s*1.10,-.50,.28),(s*1.10,.60,.28),(s*.90,.60,.30)],.022,DKM,8,smoothn=3)
    for y0 in(1.36,-1.28): # mudguards, dented, one a different colour
        A=[(y0+.62*math.cos(a),H0+.05+.60*math.sin(a)) for a in np.linspace(.12,pi-.12,13)]; mg=BD if not(s>0 and y0>0) else 'paint#8a5a44'
        q=lambda u,v,o=0,A=A,s=s:(lambda i,g:(s*(.72+.52*v),A[i][0]*(1-g)+A[i+1][0]*g,A[i][1]*(1-g)+A[i+1][1]*g+o-.05*v**4-.02*math.sin(u*9)*v*(s>0 and A[0][0]>1)))(min(int(u*12),11),u*12-min(int(u*12),11)); B.grid(lambda u,v:q(u,v),24,6,mg,flip=s>0); B.grid(lambda u,v:q(u,v,-.02),24,6,BR_,flip=s<0); B.tube([(s*1.245,a,b-.055) for a,b in A],.020,RBB,7,smoothn=0)
# the cab: an open one with a windscreen that folds, a hood of canvas put down behind, and a quilt on the seat
B.tube([(-.70,.62,1.05),(-.66,.50,1.62),(.66,.50,1.62),(.70,.62,1.05)],.026,'brass#a87a3a',10,smoothn=0); B.tube([(-.68,.56,1.33),(.68,.56,1.33)],.012,'brass#a87a3a',8)
G=P('GLASS_screen'); G.grid(lambda u,v:((u-.5)*1.36*(1-.04*v),.61-.11*v,1.07+.53*v),6,4,'GLASS_clear')
def well(x,y,z): return np.maximum(np.maximum(np.abs(x)-.66,np.abs(y+.10)-.60),np.abs(z-1.0)-.30)
B.box((0,-.10,1.135),(1.36,1.24,.02),BR_,.004); [B.box((s*.69,-.10,1.20),(.07,1.30,.12),'leather#a87a50',.03,3) for s in(-1,1)]; B.box((0,-.74,1.24),(1.44,.10,.20),'leather#a87a50',.04,3); B.box((0,.54,1.17),(1.36,.14,.12),'wood#7a5230',.02,2)
[B.box((s*.34,-.30,1.19),(.56,.52,.12),'leather#c89060',.05,3) for s in(-1,1)]; [B.box((s*.34,-.58,1.42),(.56,.13,.46),'leather#c89060',.05,3,rot=(.14,0,0)) for s in(-1,1)]; [B.lathe([(0,.0),(.018,.0),(.012,.012),(0,.014)],'brass#e0b860',8,'y',c=(s*.34+x,-.505,1.36+z),rot=(0,0,pi)) for s in(-1,1) for x in(-.16,0,.16) for z in(0,.15)]
B.torus((-.34,.24,1.42),.155,.014,'wood#4a2e1c',30,8,rot=(1.05,0,0)); B.tube([(-.34,.24,1.42),(-.34,.44,1.16)],.016,'brass#a87a3a',8); [B.tube([(-.34,.24,1.42),(-.34+.15*math.cos(a),.24-.075*math.sin(a),1.42+.13*math.sin(a))],.007,'brass#a87a3a',5) for a in(pi/2,pi*1.17,-pi*.17)]; [B.cyl((x,.468,1.20),.045,.02,'brass#e0b860',18,'y') for x in(-.12,.0,.12,.30)]; [B.lathe([(0,.0),(.038,.0)],IV,16,'y',c=(x,.456,1.20),rot=(0,0,pi),cap=False) for x in(-.12,.0,.12,.30)]
B.grid(lambda u,v:(.06+.56*u,-.50+.50*v+.03*math.sin(u*9),1.262+.02*math.sin(u*7+v*5)+.012*math.sin(v*17)-.20*max(0,v-.9)*6*0),18,14,'knit#b8503a',mfn=lambda u,v:['knit#b8503a','knit#d8a850','knit#4a7a7a','knit#e0d4b8'][(int(u*4)+int(v*4)*3)%4],tile=.16)
# the hood, folded; the tarpaulin, tucked in all round; rope
def hood(u,v): a=u*pi; return(.74*math.cos(a)*(1+.03*math.sin(v*18)),-.80-.10*math.sin(v*16)-.44*v,1.22+.20*math.sin(a)**.35*(1-.45*v)+.035*math.sin(v*22+u*4))
B.grid(hood,34,22,TA,flip=False); B.grid(hood,34,22,TA,flip=True); [B.tube([hood(i/20,v0) for i in range(21)],.012,DKM,6,cap=False) for v0 in(.02,.98)]
B.grid(lambda u,v:((u-.5)*1.5*(1-.06*v),-1.22-.62*v,1.36+.09*math.sin(u*pi)**.5+.05*nz(u*4,v*4,2)*2-.12*v*v),20,14,TA); B.box((0,-1.52,1.27),(1.42,.62,.14),TA,.05,2); [B.tube([(x,-1.18,1.30),(x+.02,-1.36,1.50),(x,-1.70,1.42),(x,-1.90,1.18)],.014,'canvas#c8b080',6,smoothn=4) for x in(-.50,.0,.50)]; B.tube([(-.76,-1.40,1.30),(-.3,-1.44,1.50),(.3,-1.42,1.51),(.76,-1.40,1.30)],.014,'canvas#c8b080',6,smoothn=4)
for k,(x,z,r) in enumerate(((-.50,1.50,.10),(.52,1.49,.085))): B.lathe([(0,-.34),(r,-.33),(r,.33),(0,.34)],['quilt','knit#6a7a94'][k],22,'x',c=(x*.62,-1.24,z+.03))
# the spare that is not there, a jerrycan, a teapot tied on
B.cyl((0,-2.06,.86),.10,.10,DKM,18,'y'); [B.cyl((.055*math.cos(a),-2.115,.86+.055*math.sin(a)),.010,.03,STL,6,'y') for a in[i*2*pi/5 for i in range(5)]]; B.box((-.52,-2.09,.88),(.26,.15,.34),'paint#a83a2a',.03,2); B.tube([(-.60,-2.09,1.05),(-.58,-2.09,1.11),(-.46,-2.09,1.11),(-.44,-2.09,1.05)],.012,'paint#a83a2a',7,smoothn=3)
with B.at(.52,-2.13,.80): B.lathe([(0,0),(.06,.0),(.10,.05),(.115,.11),(.09,.18),(.05,.20),(.05,.215),(.012,.225),(.014,.245),(0,.25)],'enamel#6a94a0',26); B.tube([(.09,0,.07),(.16,0,.09),(.18,0,.16),(.21,0,.18)],.014,'enamel#6a94a0',8,smoothn=4); B.tube([(-.09,0,.17),(-.17,0,.16),(-.17,0,.08),(-.10,0,.06)],.010,'enamel#6a94a0',7,smoothn=4)
B.tube([(.52,-2.02,1.08),(.52,-2.14,1.10),(.52,-2.14,1.02)],.007,'canvas#c8b080',5,smoothn=3)
for s in(-1,1): B.box((s*.70,-1.985,.64),(.10,.05,.09),BR_,.012,2); B.box((s*.70,-2.012,.64),(.07,.01,.06),'EMIT_ff2a14_1.2',.002)
# the hands: two broad spades, five tines each, turned a little out, the way they are
for s,nm in((-1,'l'),(1,'r')):
    h=P('A_hand_'+nm,(s*.60,2.02,.40)); h.cyl((0,0,0),.055,.18,DKM,16,'x',bev=.01); h.tube([(0,0,0),(s*.12,.24,.02),(s*.20,.47,-.10),(s*.20,.58,-.16)],.045,YE,10,smoothn=5); h.tube([(-.03*s,.02,.06),(s*.09,.24,.10),(s*.17,.44,-.0),(s*.19,.52,-.08)],.018,STL,8,smoothn=5); h.box((s*.20,.55,-.13),(.16,.12,.05),DKM,.012,2)
    with h.at(s*.20,.46,-.16,rz=-s*.30,rx=-.12):
        two_=lambda u,v:((u-.5)*.62*(1-.08*v),.30*v,.05-.10*v+.10*(2*(u-.5))**2*(1-v*.4)); h.grid(two_,14,6,PK); h.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]-.022))(two_(u,v)),14,6,'steel#b89090',flip=True)
        for k in range(5): x=-.25+.125*k; z=.03+.09*(x/.31)**2; h.tube([(x,.22,z-.04),(x*1.12,.38,z-.08),(x*1.20,.52,z-.17)],.026,STL,7,smoothn=4) if 0 else h.lathe([(.034,0),(.030,.16),(.004,.34)],STL,9,'y',c=(x*1.05,.24,z-.05),rot=(-.42,0,-x*.5))
for s in(-1,1): B.tube([(s*.20,1.86,.50),(s*.44,1.98,.42),(s*.56,2.02,.40)],.040,DKM,10,smoothn=4); B.tube([(s*.30,1.70,.46),(s*.55,1.98,.40)],.022,STL,8); B.box((s*.26,1.84,.50),(.12,.22,.12),DKM,.02,2)
# the horn's bracket, where there is no horn; what holds a lamp that is not there is under the left eye
B.box((-.98,.72,1.00),(.10,.06,.03),DKM,.006)
hn=P('N_horn',(-1.0,.74,1.03)); 
with hn.at(0,0,.10,rz=pi/2): hn.lathe([(.016,-.22),(.020,.0),(.036,.18),(.070,.30),(.14,.39),(.16,.41),(.150,.412)],'brass#e0b860',30,'x',cap=False); hn.lathe([(.012,-.22),(.016,0),(.03,.18),(.064,.30),(.135,.392),(.150,.412)],'brass#a87a3a',30,'x',cap=False); hn.torus((-.08,.09,0),.09,.019,'brass#e0b860',30,8); hn.lathe([(0,-.46),(.07,-.44),(.108,-.36),(.10,-.29),(.05,-.24),(.020,-.22)],RBB,22,'x'); hn.box((0,0,-.06),(.06,.04,.10),DKM,.008)
ey=P('N_eye',(-.355,1.80,.845),(.18,0,.34)); ey.lathe([(0,.090),(.05,.085),(.085,.070)],'GLASS_clear',22,'y',cap=False)
# wheels
def wheel(w):
    w.lathe([(.26,-.15),(.41,-.16),(.475,-.125),(.488,0),(.475,.125),(.41,.16),(.26,.15)],RBB,40,'x',cap=False); [w.box((s*.07,.485*math.cos(a),.485*math.sin(a)),(.12,.058,.034),RBB,.008,1,rot=(a-pi/2,0,s*.35)) for i in range(24) for s in(-1,1) for a in[i*2*pi/24+(.13 if s>0 else 0)]]
    for s in(-1,1): w.lathe([(.05,s*.10),(.10,s*.115),(.25,s*.125),(.28,s*.155),(.265,s*.163),(.235,s*.130),(.09,s*.128),(.05,s*.115)],CR,34,'x',cap=False); w.lathe([(0,s*.165),(.065,s*.158),(.080,s*.12),(.080,s*.09)],'brass#e0b860',20,'x'); [w.cyl((s*.135,.145*math.cos(a),.145*math.sin(a)),.016,.03,STL,6,'x') for a in[i*2*pi/5 for i in range(5)]]
for s,nm in((-1,'l'),(1,'r')):
    for i,y in enumerate((1.36,-1.28)): w=P(f'A_wheel_{nm}{i}',(s*1.0,y,H0)); wheel(w); B.tube([(s*.55,y,H0+.02),(s*.92,y,H0)],.045,DKM,10); B.lathe([(0,.0),(.10,.0),(.12,.03),(.06,.06),(0,.06)],DKM,16,'x',c=(s*.80,y,H0)); [B.torus((s*.70,y-.16,H0+.14+.035*k),.045,.009,STL,14,5) for k in range(5)]
jk=P('N_jack',(-1.0,1.36,0)); jk.box((.0,0,.03),(.34,.34,.06),'wood#8a5c38',.01,2); jk.box((.02,0,.09),(.30,.28,.06),'wood#7a4e2c',.01,2,rot=(0,0,.2)); jk.lathe([(0,.12),(.09,.12),(.06,.18),(.04,.44),(.06,.47),(0,.48)],'paint#a83a2a',16); jk.tube([(0,0,.20),(.0,.30,.26)],.012,STL,6)
B.colbox((0,0,.80),(1.9,4.3,1.1)); B.colbox((0,.0,1.35),(1.5,2.6,.5))
# ---------------------------------------------------------------- the box it has to go in
L('toybox'); ANG['toybox']=(.62,-1.25,.34); b=P('BOX'); X,Y,Z=9.6,5.0,6.2; YL='PLAIN_d83a2e_.42_0'; YB='PLAIN_f0c23a_.42_0'; BLU='PLAIN_1f3f78_.42_0'; CB='PLAIN_b8925e_.92_0'; PO='PLAIN_ecebe6_.95_0'
b.box((0,0,.10),(X,Y,.20),CB,.03,2); b.box((0,Y/2-.08,Z/2),(X,.16,Z),YL,.04,2); [b.box((s*(X/2-.08),0,Z/2),(.16,Y,Z),YL,.04,2) for s in(-1,1)]; b.box((0,.02,Z-.08),(X,Y,.16),YL,.04,2)
# the front: a frame with a window cut in it, and a header that stands up at the back with a hole to hang it by
fw=.62; [b.box((s*(X/2-fw/2),-Y/2+.05,Z/2),(fw,.12,Z),YL,.02,2) for s in(-1,1)]; b.box((0,-Y/2+.05,.55),(X-2*fw,.12,1.1),YL,.02,2); b.box((0,-Y/2+.05,Z-.30),(X-2*fw,.12,.60),YL,.02,2)
G=P('GLASS_film'); G.grid(lambda u,v:((u-.5)*(X-2*fw),-Y/2+.03-.03*math.sin(u*pi*5+v*3)*math.sin(v*pi),1.1+(Z-1.7)*v),20,12,'GLASS_clear'); [b.tube([(-X/2+fw,-Y/2-.012,1.1+(Z-1.7)*v0),(X/2-fw,-Y/2-.012,1.1+(Z-1.7)*v0+.3*math.sin(v0*9))],.006,'PLAIN_f0f4f8_.1_0',4,cap=False) for v0 in(.28,.71)]
sty=[(-X/2,Z-.02),(X/2,Z-.02),(X/2,Z+2.0),(X/2-.7,Z+2.6),(1.2,Z+2.6),(-1.2,Z+2.6),(-X/2+.7,Z+2.6),(-X/2,Z+2.0)]
with b.at(0,Y/2-.08,0,rx=pi/2): b.poly(sty,YL,.14)
b.poly if 0 else None; [b.box((s*1.15,Y/2-.165,Z+1.98),(.9,.02,.34),BK,.004) for s in(0,)]
st=[((2.35 if i%2 else 3.15)*1.42*math.cos(pi/2+i*pi/9)*.98,(2.35 if i%2 else 3.15)*.36*math.sin(pi/2+i*pi/9)) for i in range(18)]
with b.at(0,Y/2-.18,Z+1.0,rx=pi/2): b.poly(st,YB,.05)
nmb=P('N_badger'); word(nmb,'BADGER~',(0,Y/2-.27,Z+1.0),5.8,1.25); word(nmb,'BADGER',(0,-Y/2-.02,.62),5.6,.95) # the name on the front
nmm=P('N_mole'); nmm.box((0,Y/2-.265,Z+1.0),(5.0,.03,1.20),PAP if 'PAP' in globals() else 'PLAIN_ece2c8_.8_0',.004,1,rot=(0,.035,0)); word(nmm,'MOLE~',(0,Y/2-.30,Z+1.0),4.6,1.05); nmm.box((0,-Y/2-.03,.60),(4.3,.02,.88),'PLAIN_ece2c8_.8_0',.004,1,rot=(0,-.03,0)); word(nmm,'MOLE~',(0,-Y/2-.05,.60),3.9,.82); [nmm.box((s*2.35,Y/2-.285,Z+1.35),(.55,.012,.16),'PLAIN_d8ccA0_.3_0'.lower().replace('plain','PLAIN'),0,rot=(0,s*.7,0)) for s in(-1,1)]
for i,(t,x,z,w,h) in enumerate((('AGES 3 AND UP',-2.9,Z-.30,2.6,.34),('REAL LAMPS',.1,Z-.30,2.0,.34),('IT GOES BY ITSELF',2.9,Z-.30,2.9,.34),('DRIVER NOT REMOVABLE',0,.20,3.4,.26))): word(b,t,(x,-Y/2-.016,z),w,h)
for s in(-1,1):
    for i,t in enumerate(('COLLECT THEM ALL','COOT','SWIFT','BADGER')):
        with b.at(s*(X/2+.012),0,4.6-i*.95,rz=s*pi/2): word(b,t,(0,0,0),3.6 if i==0 else 2.6,.46)
    with b.at(s*(X/2+.01),0,1.0,rz=s*pi/2): b.box((0,-.0,0),(2.2,.02,.5),IV,.004); word(b,'BATTERY INCLUDED~',(0,-.016,0),2.0,.34)
# inside: a tray of white foam with the shape of a car pressed into it, and wire ties. Deep blue card with stars behind
b.box((0,Y/2-.19,Z/2),(X-.4,.04,Z-.4),BLU,.004); [b.lathe([(0,0),(R(.03,.07),0),(0,.01)],'PLAIN_f0d890_.3_0',5,'y',c=(R(-4.3,4.3),Y/2-.215,R(2.2,5.8)),rot=(0,0,0)) for _ in range(60)]; b.grid(lambda u,v:(-1.0+3.8*0+1.4*math.cos(u*2*pi)*v+3.2,Y/2-.22,4.6+1.4*math.sin(u*2*pi)*v),40,3,'PLAIN_c86a3a_.6_0',closed_u=True,flip=False)
def tray(x,y,z):
    d=np.maximum(np.maximum(np.abs(x)-4.6,np.abs(y-.05)-2.2),np.abs(z-.80)-.62); car=rc(x,y,z,(-1.9,-.05,1.75),(1.9,-.05,1.75),1.22,1.10); car=smin(car,rc(np.abs(x),np.abs(y+.05),z,(1.75,1.3,.95),(1.75,1.45,.95),.62,.62),.12); car=smin(car,rc(np.abs(x),np.abs(y+.05),z,(0,1.3,.95),(0,1.45,.95),.62,.62),.12); car=smin(car,ell(x,y,z,(2.9,-.05,1.5),(.9,.75,.5)),.2); return smax(d,-car,.08)+.012*sn(x,y,z,6,3)
flesh(b,tray,(-4.7,-2.3,.1),(4.7,2.35,1.6),.115,PO,9000)
for x in(-1.5,1.5): # the ties are undone. They are bent open, outward
    for s in(-1,1): b.tube([(x,-.05+s*1.75,1.35),(x+.05,-.05+s*1.85,1.95),(x+.3,-.05+s*1.60,2.5),(x+.62,-.05+s*1.75,2.75)],.035,'PLAIN_e8e4da_.4_0',7,smoothn=4)
t=P('N_ties'); [t.tube([(x,-.05-1.75,1.35),(x,-.05-1.35,2.05),(x+.05,-.05,2.72),(x,-.05+1.35,2.05),(x,-.05+1.75,1.35)],.035,'PLAIN_e8e4da_.4_0',7,smoothn=5) for x in(-1.35,1.05)]; [t.tube([(x+.05+.10*math.cos(k*1.3),-.05+.05*math.sin(k*1.3),2.76+.030*k) for k in range(12)],.028,'PLAIN_e8e4da_.4_0',6) for x in(-1.35,1.05)]
b.colbox((0,Y/2-.1,Z/2),(X,.3,Z)); [b.colbox((s*(X/2-.1),0,Z/2),(.3,Y,Z)) for s in(-1,1)]; b.colbox((0,0,.7),(X,Y,1.4)); b.colbox((0,0,Z-.1),(X,Y,.3)); b.colbox((0,-Y/2+.05,Z/2),(X,.2,Z))

finish('mole',2,24,1.2)
if arg('big'):
    T_='/tmp/claude-0/s/694743953794/scratchpad/'; render(T_+'mb1.jpg',(-4.2,4.6,2.6),(-.1,.5,.65),40,(1000,680),24); render(T_+'mb2.jpg',(3.9,-3.9,2.4),(.1,-.4,.8),40,(1000,680),24)
