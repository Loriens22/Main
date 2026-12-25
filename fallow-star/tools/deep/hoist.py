"""The hoist on the cliff at Oyelaran Station: turntable, winch, lattice jib, catwalk over the drop. Blender axes: +Y points out to sea. Origin on the rock under the turntable."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
from craftlib import *
import random; random.seed(11); reset(); R=random.uniform
OR='paint#c8642a'; YE='paint#d9a21f'; WH='hull#dcd8cb'; DK='darkmetal'; ST='steel'; RU='rustmetal'; RB='rubber'; CO='concrete#9a9d98'; GR='grate#8d8f88'; WD='planks#8a7a62'
TIP=V((0,16.5,15.2)); H0=.42  # where the rope leaves the head; the height of the catwalk
p=Part('HOIST')
def tb(a,b,r,m,k=8): p.tube([tuple(a),tuple(b)],r,m,k)
def bolt(c,r=.035,h=.05): p.cyl((c[0],c[1],c[2]+h/2),r,h,ST,6)
# ---- slab and turntable
p.box((0,0,-.10),(5.4,5.2,.70),CO,.06,2,col=True); p.box((0,2.62,.255),(5.42,.10,.05),YE,.01)
for sx in(-1,1):
    for sy in((-1,1) if sx<0 else (-1,)): p.cyl((sx*2.3,sy*2.2,.30),.22,.10,DK,20); bolt((sx*2.3,sy*2.2,.35),.07,.16); p.torus((sx*2.3,sy*2.2,.36),.10,.02,ST,16,6)
p.lathe([(1.15,.25),(1.15,.33),(.86,.36),(.80,.44),(.80,1.02),(.96,1.08),(.96,1.20)],OR,48,cap=False); [bolt((1.02*math.cos(a),1.02*math.sin(a),.33),.04,.06) for a in[2*pi*i/20 for i in range(20)]]
p.lathe([(1.02,1.20),(1.02,1.36),(.70,1.36)],DK,72,cap=False); [p.box((1.045*math.cos(a),1.045*math.sin(a),1.28),(.05,.045,.13),ST,.008,1,rot=(0,0,a)) for a in[2*pi*i/64 for i in range(64)]]
p.colbox((0,0,.8),(1.7,1.7,1.2))
# ---- machine deck
Z=1.36; p.box((0,-.5,Z+.09),(3.5,4.4,.18),OR,.03,2,col=True); [p.box((x,-.5,Z-.06),(.16,4.3,.16),DK,.02) for x in(-1.2,1.2)]; p.box((0,-.5,Z+.19),(3.3,4.2,.02),GR,0)
# winch: drum with rope on it, brake, gearbox, motor
W=V((0.35,-.75,Z+.86)); 
for sx in(-1,1): p.box((W.x+sx*.98,W.y,W.z-.30),(.10,1.0,1.10),OR,.03,2); p.cyl((W.x+sx*1.05,W.y,W.z),.16,.10,DK,20,'x')
p.box((W.x,W.y-.42,W.z-.72),(2.1,.14,.14),DK,.02); p.box((W.x,W.y+.42,W.z-.72),(2.1,.14,.14),DK,.02); p.colbox((W.x,W.y,W.z-.1),(2.2,1.25,1.5))
p.box((W.x+1.32,W.y+.05,W.z-.12),(.52,.74,.86),'hull#5f6f6a',.06,3); p.cyl((W.x+1.32,W.y-.62,W.z-.10),.23,.72,'hull#5f6f6a',24,'y'); [p.torus((W.x+1.32,W.y-.92+.075*i,W.z-.10),.235,.012,DK,24,6,'y') for i in range(8)]; p.lathe([(0,.0),(.16,.02),(.19,.10),(.19,.16)],DK,20,'y',c=(W.x+1.32,W.y-1.10,W.z-.10),cap=False)
p.box((W.x+1.32,W.y+.12,W.z+.36),(.20,.26,.12),DK,.02); [p.tube([(W.x+1.3+.03*i,W.y-.5,W.z+.10),(W.x+1.2,W.y-.7+.05*i,W.z-.5),(W.x+.9,-1.9,Z+.24),(-.7,-2.0,Z+.24)],.018,RB,6,smoothn=4) for i in range(3)]
d=Part('A_drum',None,tuple(W)); d.lathe([(.62,-.86),(.66,-.84),(.66,-.80),(.30,-.78),(.30,.78),(.66,.80),(.66,.84),(.62,.86)],OR,48,'x',cap=True); d.lathe([(.70,.885),(.70,.945),(.20,.945)],DK,48,'x',cap=False)
for L in range(3):
    n=26-L*7; [d.torus((-.74+.057*i+.02*(L%2),0,0),.335+.052*L,.029,ST,30,6,'x') for i in range(n)]
[d.box((sx*.845,.44*math.cos(a),.44*math.sin(a)),(.012,.16,.10),YE,.004,1,rot=(a,0,0)) for a in[2*pi*i/6 for i in range(6)] for sx in(-1,)]
# counterweight: three cast blocks with their weight chalked on
for i in range(3): p.box((0,-2.92-.0*i,Z-.10+.52*i),(2.9-.0*i,.72,.50),'concrete#7b807c',.05,2); 
p.colbox((0,-2.9,Z+.4),(2.9,.8,1.7)); p.box((0,-2.53,Z+.42),(2.96,.05,1.66),DK,.01); [p.box((x,-2.92,Z+.45),(.08,.80,1.75),DK,.01) for x in(-1.1,1.1)]
[p.box((-.9+.16*i,-3.285,Z+.46),(.030,.01,.26),'PLAIN_e8e4d4_.9_0',0,1,rot=(0,R(-.1,.1),0)) for i in range(4)]; p.box((-.66,-3.285,Z+.46),(.74,.01,.028),'PLAIN_e8e4d4_.9_0',0,1,rot=(0,.42,0))
# ---- cabin: a box with too much window, and a chair
C=V((-1.35,.62,Z+.20)); w,l,h=1.25,1.45,2.05
p.box((C.x,C.y,C.z+.40),(w,l,.80),WH,.05,3); [p.box((C.x+sx*(w/2-.05),C.y+sy*(l/2-.05),C.z+1.35),(.09,.09,1.25),WH,.02,2) for sx in(-1,1) for sy in(-1,1)]; p.box((C.x,C.y,C.z+h),(w+.22,l+.26,.12),OR,.05,3); p.box((C.x,C.y+.05,C.z+h+.09),(.5,.4,.10),DK,.03,2)
for sy in(-1,1): p.box((C.x,C.y+sy*(l/2-.045),C.z+1.38),(w-.16,.012,1.10),'GLASS_clear')
for sx in(-1,1): p.box((C.x+sx*(w/2-.045),C.y,C.z+1.38),(.012,l-.16,1.10),'GLASS_clear')
p.colbox((C.x,C.y,C.z+1.0),(w,l,2.1)); p.box((C.x,C.y-.25,C.z+.92),(.46,.44,.10),'boot#4a3a2c',.04,3); p.box((C.x,C.y-.46,C.z+1.28),(.44,.09,.62),'boot#4a3a2c',.04,3); [tb((C.x+sx*.30,C.y+.12,C.z+.8),(C.x+sx*.30,C.y+.20,C.z+1.14),.014,ST,8) for sx in(-1,0,1)]; [p.lathe([(.034*math.sin(a),-.034*math.cos(a)) for a in[pi*i/8 for i in range(9)]],'PLAIN_a8321f_.35_0',14,c=(C.x+sx*.30,C.y+.205,C.z+1.16)) for sx in(-1,0,1)]
p.box((C.x,C.y+.50,C.z+1.00),(1.0,.30,.24),DK,.03,2,rot=(-.35,0,0)); [p.cyl((C.x-.3+.2*i,C.y+.46,C.z+1.13),.055,.03,'PLAIN_e8e0cc_.5_0',18,rot=(-.35,0,0)) for i in range(4)]; p.box((C.x+.46,C.y+.62,C.z+.86),(.02,.02,.02),DK)
tb((C.x-.2,C.y+l/2+.02,C.z+.95),(C.x+.22,C.y+l/2+.03,C.z+1.75),.009,DK,6) # wiper
p.box((C.x-w/2-.012,C.y,C.z+.42),(.02,.9,.34),YE,.004); p.box((C.x-w/2-.026,C.y,C.z+.42),(.004,.86,.30),'DECAL_COOT',0,uvr=(0,0,1,1),face='-x')
# ---- jib: four chords, laced, tapering to the head
B0=V((0,1.25,Z+.35)); D=(TIP-V((0,.4,.3))-B0); n=13; e=D.normalized(); X=V((1,0,0)); U=X.cross(e).normalized()
def ch(k,sx,su): t=.62*(1-k)+.20*k if k>.0 else .30; u=(.22+.62*min(1,k*4))*(1 if k<.25 else 1)-(.0 if k<.55 else (k-.55)/.45*.60); return B0+D*k+X*(sx*t)+U*(su*max(.16,u))
for sx in(-1,1):
    for su in(-1,1): p.tube([tuple(ch(i/n,sx,su)) for i in range(n+1)],.062,OR,10)
for i in range(n):
    a,b=i/n,(i+1)/n; s=1 if i%2 else -1
    for su in(-1,1): tb(ch(a,-s,su),ch(b,s,su),.030,OR,7)
    for sx in(-1,1): tb(ch(a,sx,s),ch(b,sx,-s),.030,OR,7); tb(ch(b,sx,-1),ch(b,sx,1),.026,OR,6)
    for su in(-1,1): tb(ch(b,-1,su),ch(b,1,su),.026,OR,6)
for sx in(-1,1): p.box((sx*.62,1.25,Z+.32),(.14,.42,.46),DK,.04,2); p.cyl((sx*.62,1.25,Z+.40),.12,.22,ST,18,'x')
p.colbox((0,1.9,Z+1.2),(1.5,1.4,1.6))
# head: two sheaves between cheek plates, lamp, wind vane somebody made out of a spoon
[p.box((sx*.17,TIP.y-.12,TIP.z+.05),(.05,.95,.62),DK,.05,2) for sx in(-1,1)]; [p.lathe([(.08,-.06),(.27,-.06),(.33,-.05),(.30,0),(.33,.05),(.27,.06),(.08,.06)],YE,36,'x',c=(0,TIP.y-.30+.0,TIP.z+.02),cap=False)]; p.cyl((0,TIP.y-.30,TIP.z+.02),.06,.46,ST,16,'x')
s=Part('A_sheave',None,(0,TIP.y-.33,TIP.z)); s.lathe([(.07,-.055),(.29,-.055),(.36,-.05),(.325,0),(.36,.05),(.29,.055),(.07,.055),(.07,-.055)],ST,40,'x',cap=False); [s.cyl((0,.17*math.cos(a),.17*math.sin(a)),.055,.13,DK,12,'x') for a in[2*pi*i/5 for i in range(5)]]
tb((0,TIP.y-.1,TIP.z+.3),(0,TIP.y-.1,TIP.z+1.05),.02,ST); p.lathe([(0,.0),(.07,.02),(.075,.10),(.05,.16),(0,.17)],'EMIT_ff4a26_10',16,c=(0,TIP.y-.1,TIP.z+1.03))
va=Part('A_vane',None,(.16,TIP.y-.1,TIP.z+.36)); va.tube([(0,-.30,0),(0,.26,0)],.010,ST,6); va.lathe([(.0,.0),(.055,.03),(.07,.08),(.05,.14),(0,.17)],ST,14,'y',c=(0,-.46,0),cap=False); va.box((0,.32,0),(.006,.16,.11),'PLAIN_c8c4b8_.3_1',.002)
# mast and pendants
M0=V((0,-1.75,Z+.2)); MT=V((0,-1.35,Z+5.4))
for sx in(-1,1): tb(M0+X*sx*1.05,MT+X*sx*.14,.075,OR,10); tb(V((sx*1.05,.95,Z+.2)),MT+X*sx*.14+V((0,.05,0)),.055,OR,8)
[tb(M0.lerp(MT,k)+X*(1.05*(1-k)+.14*k),M0.lerp(MT,k)-X*(1.05*(1-k)+.14*k),.035,OR,8) for k in(.30,.58,.82)]; p.box(tuple(MT),(.46,.34,.30),DK,.05,2)
[tb(MT+X*sx*.16,TIP+V((sx*.12,-.45,.28)),.022,ST,6) for sx in(-1,1)]; [tb(MT+X*sx*.16,V((sx*1.2,-2.55,Z+1.35)),.026,ST,6) for sx in(-1,1)]
tb(W+V((0,.36,.30)),V((0,TIP.y-.30,TIP.z+.36)),.018,ST,6) # the rope up to the head
[p.torus((0,TIP.y-.30,TIP.z+.02),.34,.018,ST,24,6,'x',a0=-.2,a1=1.7)]
# ladder up to the deck, rail round it
for sx in(-1,1): tb((-1.72,-1.55+sx*.22,.25),(-1.72,-1.55+sx*.22,Z+1.15),.022,YE)
[tb((-1.72,-1.77,.5+.27*i),(-1.72,-1.33,.5+.27*i),.016,YE,6) for i in range(4)]
rail=[(-1.68,-1.15),(-1.68,-.18)]; [tb((x,y,Z+.18),(x,y,Z+1.18),.022,YE) for x,y in rail]; tb((-1.68,-1.15,Z+1.18),(-1.68,-.18,Z+1.18),.022,YE); tb((-1.68,-1.15,Z+.70),(-1.68,-.18,Z+.70),.016,YE)
rail2=[(1.70,-2.4),(1.70,-1.2),(1.70,.4),(1.70,1.62)]; [tb((x,y,Z+.18),(x,y,Z+1.18),.022,YE) for x,y in rail2]; tb((1.70,-2.4,Z+1.18),(1.70,1.62,Z+1.18),.022,YE); tb((1.70,-2.4,Z+.70),(1.70,1.62,Z+.70),.016,YE)
# ---- catwalk: from the rock out over the drop, down the right side of the boat
x0,x1=2.05,3.45; Y0,Y1=-.9,19.2; xm=(x0+x1)/2
p.box((xm,(Y0+Y1)/2,H0-.07),(x1-x0,Y1-Y0,.05),GR,0,col=False); p.colbox((xm,(Y0+Y1)/2,H0-.14),(x1-x0,Y1-Y0,.20))
for x in(x0+.04,x1-.04): p.box((x,(Y0+Y1)/2,H0-.16),(.10,Y1-Y0,.24),YE,.015,1)
[p.box((xm,Y0+.05+i*1.25,H0-.17),(x1-x0,.08,.14),DK,.01) for i in range(17)]
p.box((xm,Y0-.45,H0-.22),(1.5,.95,.12),WD,.01,2,rot=(.20,0,0)); p.colbox((xm,Y0-.45,H0-.24),(1.5,1.0,.12),rot=(.20,0,0))
# underneath: a deep truss, two raking props into the cliff
for x in(x0+.04,x1-.04):
    lo=[(x,Y,H0-.28-1.25*min(1,(19.0-Y)/9)) for Y in[3.0+i*1.6 for i in range(11)]]; p.tube(lo,.055,YE,8)
    for i in range(10): a=lo[i]; b=lo[i+1]; tb((a[0],a[1],a[2]),(b[0],b[1],H0-.25),.032,YE,7); tb((b[0],b[1],b[2]),(b[0],b[1],H0-.25),.030,YE,6)
    tb((x,9.4,H0-1.4),(x,3.2,-7.6),.095,DK,12); tb((x,6.4,H0-1.45),(x,3.0,-4.6),.070,DK,10); p.box((x,3.1,-7.7),(.45,.8,.6),CO,.06,2); p.box((x,2.9,-4.7),(.4,.8,.5),CO,.06,2)
[tb((x0+.04,3+i*3.2,H0-1.40),(x1-.04,4.6+i*3.2,H0-1.40),.028,YE,6) for i in range(3)]; [tb((x0,a,b),(x1,a,b),.05,DK,8) for a,b in((7.4,-1.9),(5.3,-4.6))]
# rails: the outer side whole, the inner side open where the boat hangs; end closed
def rail_(pts,solid=True):
    for i,(x,y) in enumerate(pts): tb((x,y,H0-.05),(x,y,H0+1.08),.024,YE); p.cyl((x,y,H0-.01),.05,.05,DK,10)
    for a,b in zip(pts,pts[1:]):
        for z in(1.08,.58): tb((a[0],a[1],H0+z),(b[0],b[1],H0+z),.022 if z>1 else .015,YE)
        p.box(((a[0]+b[0])/2,(a[1]+b[1])/2,H0+.05),(max(.02,abs(a[0]-b[0])),max(.02,abs(a[1]-b[1])),.10),YE,0); p.colbox(((a[0]+b[0])/2,(a[1]+b[1])/2,H0+.75),(max(.07,abs(a[0]-b[0])),max(.07,abs(a[1]-b[1])),1.55))
k=12; rail_([(x1-.03,3.0+(Y1-.05-3.0)*i/k) for i in range(k+1)]); rail_([(x1-.03,Y1-.05),(x0+.03,Y1-.05)]); rail_([(x0+.03,3.0+(15.35-3.0)*i/8) for i in range(9)]); rail_([(x0+.03,17.65),(x0+.03,Y1-.05)])
rail_([(-2.6,2.75),(-1.2,2.75),(.4,2.75),(x0+.03,2.75),(x0+.03,3.0)]); rail_([(x1-.03,1.4),(x1-.03,3.0)])
# the step to the hatch: hinged gangplank on the gap, two chains
g=Part('A_plank',None,(x0+.02,16.5,H0-.02)); g.box((-.42,0,0),(.86,1.0,.05),GR,.0); [g.box((-.42,sy*.50,.01),(.86,.05,.09),YE,.01) for sy in(-1,1)]; [g.box((-.12-.2*i,0,.035),(.03,.9,.02),ST,.004) for i in range(4)]
# ---- small things people leave: lamp posts, the bell, a crate table with a mug, a folding chair turned to the sea, an oilskin
for y,z in((3.0,2.5),(10.6,2.3),(19.15,2.6)):
    tb((x1-.03,y,H0+1.0),(x1-.03,y,H0+z),.026,DK); p.tube([(x1-.03,y,H0+z),(x1-.05,y,H0+z+.12),(x1-.30,y,H0+z+.14)],.022,DK,8,smoothn=3); p.lathe([(.04,.10),(.17,.02),(.18,-.01),(.15,-.0),(.03,.07)],DK,20,c=(x1-.34,y,H0+z+.03),cap=False); p.lathe([(0,-.05),(.045,-.03),(.055,.02),(.03,.06)],'EMIT_ffd08a_16',14,c=(x1-.34,y,H0+z+.03),cap=False)
bx=(x0+.03,15.35); tb((bx[0],bx[1],H0+1.0),(bx[0],bx[1],H0+1.95),.024,DK); tb((bx[0],bx[1],H0+1.95),(bx[0]+.0,bx[1]-.34,H0+1.95),.020,DK)
b=Part('A_bell',None,(bx[0],bx[1]-.30,H0+1.92)); b.lathe([(0,0),(.03,-.01),(.05,-.05),(.072,-.13),(.10,-.19),(.108,-.205),(.09,-.20),(.06,-.12),(.0,-.04)],'PLAIN_b08a3c_.28_1',28,cap=False); b.lathe([(0,-.23),(.022,-.21),(.018,-.18),(0,-.17)],DK,12); b.tube([(0,0,-.22),(.01,.01,-.42)],.006,'PLAIN_8a7a52_.9_0',6)
with p.at(-1.75,1.95,.25,rz=.3):
    p.box((0,0,.24),(.62,.48,.46),WD,.012,2); [p.box((0,sy*.245,.10+.14*i),(.63,.012,.10),'planks#75664f',.004) for i in range(3) for sy in(-1,1)]; p.lathe([(.040,0),(.042,.095),(.036,.095),(.034,.01),(0,.01)],'enamel#e8e4d8',20,c=(.12,.05,.47),cap=False); p.torus((.168,.05,.515),.025,.006,'enamel#e8e4d8',12,6,'y',a0=-1.6,a1=1.6)
    p.box((-.12,-.05,.485),(.24,.32,.025),'cloth#5a4632',.006,2,rot=(0,0,.2)); p.box((-.12,-.05,.502),(.22,.30,.012),'PLAIN_e8e0cc_.8_0',.002,1,rot=(0,0,.22)); p.colbox((0,0,.24),(.62,.5,.5))
with p.at(-2.05,1.0,.25,rz=.12):
    for sx in(-1,1): tb((sx*.27,-.26,0),(sx*.27,.28,.47),.013,ST); tb((sx*.27,.26,0),(sx*.27,-.30,.46),.013,ST); tb((sx*.27,-.30,.46),(sx*.27,-.46,.96),.013,ST)
    p.grid(lambda u,v:((u-.5)*.52,-.28+.54*v,.45-.05*math.sin(v*pi)*math.sin(u*pi)),8,8,'canvas#6b5a3a'); p.grid(lambda u,v:((u-.5)*.52,-.33-.12*v+.03*math.sin(u*pi),.56+.40*v),8,8,'canvas#6b5a3a'); p.grid(lambda u,v:((u-.5)*.52,-.335-.12*v+.03*math.sin(u*pi),.56+.40*v),8,8,'canvas#6b5a3a',flip=True)
# coil of rope, tool locker, two gas bottles
[p.torus((1.9,-1.75,.29+.055*i),.34+.015*(i%2),.032,'PLAIN_8a7a52_.9_0',28,8) for i in range(5)]
p.box((-2.2,-1.55,.62),(.66,1.1,.72),'hull#5f6f6a',.03,3); p.box((-2.2,-1.55,1.0),(.70,1.14,.06),'hull#5f6f6a',.02,2); p.box((-1.86,-1.55,.80),(.03,.16,.10),ST,.01); p.colbox((-2.2,-1.55,.62),(.7,1.14,.8))
for i in range(2): p.lathe([(0,0),(.12,0),(.125,.03),(.125,1.0),(.10,1.10),(.04,1.15),(.035,1.24),(0,1.24)],['paint#2f5f9a','paint#8a2f2a'][i],22,c=(2.35,-2.1+.30*i,.25)); 
p.colbox((2.35,-1.95,.85),(.3,.6,1.2)); tb((2.35,-2.35,.95),(2.35,-1.55,.95),.012,ST)
# ---- what hangs on the rope: block, spreader, four slings. Origin: where the boat's middle is when it hangs
h=Part('A_hook',None,(0,16.5,1.55)); h.box((0,0,3.05),(.26,.40,.52),YE,.05,3); h.cyl((0,0,3.12),.15,.30,ST,24,'x'); h.tube([(0,0,2.80),(0,0,2.62),(.09,0,2.52),(.06,0,2.40),(-.06,0,2.40),(-.10,0,2.50)],.035,DK,10,smoothn=3)
h.box((0,0,2.32),(.18,3.7,.16),YE,.03,2); h.torus((0,0,2.44),.09,.025,ST,16,8,'x')
for sy in(-1,1):
    h.torus((0,sy*1.78,2.24),.05,.016,ST,12,6,'x')
    for sx in(-1,1): h.tube([(0,sy*1.78,2.20),(sx*.95,sy*1.62,1.10),(sx*1.02,sy*1.55,.55)],.022,'PLAIN_c9a22f_.8_0',8,smoothn=2)
empty('P_boat',(0,16.5,1.55)); empty('P_head',(0,TIP.y-.0,TIP.z-.20)); empty('P_stand',(xm-.1,16.5,H0)); empty('P_side',(8.5,9.0,4.0)); empty('P_lamp0',(x1-.34,3.0,H0+2.45)); empty('P_lamp1',(x1-.34,10.6,H0+2.2)); empty('P_lamp2',(x1-.34,19.15,H0+2.5))
objs=[q.build() for q in(p,d,s,va,g,b,h)]; build_cols()
if arg('look'):
    render('/tmp/claude-0/s/694743953794/scratchpad/hoist_a.jpg',(16,-9,9),(0,7,4),24,(1100,700),24,sun=(-.4,-.5,.7),sun_e=3,sky=(.62,.68,.72),sky_e=.9)
    render('/tmp/claude-0/s/694743953794/scratchpad/hoist_b.jpg',(2.7,-3.6,2.2),(1.6,12,1.6),20,(1100,700),24,sun=(-.4,-.5,.7),sun_e=3,sky=(.62,.68,.72),sky_e=.9); sys.exit(1)
bake_ao(objs,24,1.2); export('hoist')
