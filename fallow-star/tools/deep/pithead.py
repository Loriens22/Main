"""The pit-head on Ares Terrace: a shaft with a winding tower over it, the winder's shed, and the lodge where Edmund Wren has a room upstairs.
Blender axes: +Y is away from the landing pad, down the shaft is -Z. Origin: middle of the shaft, on the ground."""
import sys,os; sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'),os.path.dirname(os.path.abspath(__file__))]
from craftlib import *
import random; from mathutils import noise
random.seed(118); reset(); R=random.uniform; PARTS=[]
def P(n,o=(0,0,0),par=None): q=Part(n,par,o); PARTS.append(q); return q
def nz(x,y,z=0.,s=1.,o=3): return noise.fractal(V((x*s,y*s,z*s)),.8,2.1,o)
YE='paint#d8a02a'; OX='paint#8a3a26'; WH='hull#dcd8cb'; DK='darkmetal'; ST='steel'; RU='rustmetal'; CO='concrete#b8947c'; WD='planks#7a5a3e'; WD2='wood#5a3c28'; BS='brass'; GR='grate'; FE='felt'; SAND='sand#dca674'; BAG='canvas#c08a66'; CR='PLAIN_e8e0cc_.8_0'
D0=.35; DEEP=-66. # the deck, and how far the shaft is built
def tb(p,a,b,r,m,k=8): p.tube([tuple(a),tuple(b)],r,m,k)
def word(p,t,c,w,h,dark=False,rot=0): # lettering facing -y
    x,y,z=c; n='DECAL_'+t+('' if dark else '^'); C=math.cos(rot); S=math.sin(rot); p.grid(lambda u,v:(x+(u-.5)*w*C-(v-.5)*h*S,y,z+(u-.5)*w*S+(v-.5)*h*C),1,1,n,uvfn=lambda u,v:(u,v))
def bolts(p,c,n,r,ax='z',s=.03):
    for i in range(n): a=2*pi*i/n; q=(r*math.cos(a),r*math.sin(a),0) if ax=='z' else (r*math.cos(a),0,r*math.sin(a)) if ax=='y' else (0,r*math.cos(a),r*math.sin(a)); p.cyl((c[0]+q[0],c[1]+q[1],c[2]+q[2]),s,.05,ST,6,ax)
# ================================================================ the collar round the hole
p=P('PIT')
for a in ((0,-6.2,15.2,2.8),(0,6.2,15.2,2.8),(-6.35,0,2.5,9.6),(6.35,0,2.5,9.6)): p.box((a[0],a[1],-.95),(a[2],a[3],2.6),CO,.05,2); p.colbox((a[0],a[1],-.40),(a[2],a[3],1.5))
for sy in(-1,1): p.box((0,sy*4.84,D0-.03),(8.6,.09,.10),YE,.01); [p.box((-4.1+.41*i,sy*5.05,D0+.002),(.21,.30,.006),'PLAIN_1c1a18_.8_0' if i%2 else 'PLAIN_d8a02a_.7_0',0) for i in range(21)]
for sx in(-1,1): p.box((sx*5.12,0,D0-.03),(.09,9.6,.10),YE,.01)
p.grid(lambda u,v:((u-.5)*6.2,-7.58-2.3*v,D0-.40*v+.0),4,3,'concrete#a5806a',flip=True); p.box((-3.12,-8.6,.02),(.12,2.4,.5),CO,.02); p.box((3.12,-8.6,.02),(.12,2.4,.5),CO,.02); p.colbox((0,-8.72,-.10),(6.3,2.5,.5),rot=(.172,0,0))
for s in(-1,1): # sand blown up against it
    p.grid(lambda u,v,s=s:(s*(7.4+3.4*v**.8*(1+.25*nz(u*5,3,s,1))),-8.6+17.2*u,.30*(1-v)**1.7*(1+.4*nz(u*7,v*2,s,1))-.03-.05*v),40,8,SAND,flip=s>0)
# ================================================================ the shaft: rock, and then something that is not rock
wl=P('SHAFT'); sh=P('SHAFTBITS'); XW,YW=5.55,5.35; TURN=-36.
def wall(k,u,v,z0,z1,paper=False):
    z=z0+(z1-z0)*v; n=0 if paper else .55*max(0,nz(u*3+k*7,z*.18,k,1)+.35)+.16*nz(u*9+k,z*.6,k*3,1); t=(u-.5)*2; w=(XW+n) if k%2 else (YW+n); s=1 if k<2 else -1; L=YW+.3 if k%2 else XW+.3
    return (s*w,t*L*s,z) if k%2 else (-t*L*s,s*w,z)
def torn(u,k): return TURN+1.6*nz(u*4,k*5.,0,1)+.6*nz(u*17,k*3.,0,1)+.22*nz(u*61,k*7.,0,1)
for k in range(4):
    wl.grid(lambda u,v,k=k:wall(k,u,v,D0-.45,torn(u,k)-1.2),22,44,'rock#9a6448',tile=3.4)
    wl.grid(lambda u,v,k=k:wall(k,u,v**1.2,torn(u,k),DEEP,True),110,26,'wallpaper',tile=2.6)
    wl.grid(lambda u,v,k=k:(lambda q:(q[0]*(1-.004*(1-v)),q[1]*(1-.004*(1-v)),q[2]))(wall(k,u,v,torn(u,k)+.05+.05*nz(u*90,k,3.,1),torn(u,k)-.01,True)),220,1,'plaster#d8c8a8') # the white of the tear
    for j in range(5): # and what has come away hangs over
        u0=.12+.17*j+R(-.05,.05); w0=R(.02,.045); L0=R(.7,1.7); s=1 if k<2 else -1
        def flap(u,v,k=k,u0=u0,w0=w0,L0=L0,s=s):
            uu=u0+(u-.5)*2*w0*(1-.55*v); q=wall(k,uu,0,torn(uu,k),DEEP,True); a=v*3.6; out=.02+L0*.42*math.sin(min(a,pi)*.5)**2; z=q[2]+L0*.30*math.sin(a)*(1-.3*v)-.55*L0*max(0,v-.35); return (q[0]-s*out,q[1],z) if k%2 else (q[0],q[1]-s*out,z)
        wl.grid(flap,8,12,'plaster#d8c8a8'); wl.grid(lambda u,v,f=flap:f(u,v),8,12,'wallpaper',flip=True)
sh.box((0,0,DEEP),(13,13,.2),'PLAIN_050403_.9_0')
for z in np.arange(-4.5,TURN+3,-6.): # steel sets, wedged against the rock
    for s in(-1,1): sh.box((s*(XW-.12),0,z),(.22,2*YW,.26),RU,.02,2); sh.box((0,s*(YW-.12),z),(2*XW,.22,.26),RU,.02,2); [sh.box((s*(XW-.05),t*3.1,z-.22),(.18,.34,.16),WD2,.02,2,rot=(R(-.1,.1),0,0)) for t in(-1,1)]
for z in(-9,-21,-33): # bulkhead lamps on the wall ahead, and a cable that joins them
    for s in(-1,1): sh.lathe([(.0,.0),(.17,.0),(.17,.06),(.12,.09)],DK,18,'y',c=(s*3.6,YW-.24,z),rot=(0,0,pi)); sh.lathe([(.12,.08),(.10,.16),(0,.19)],'EMIT_ffcf94_7',16,'y',c=(s*3.6,YW-.24,z),rot=(0,0,pi),cap=False); [sh.torus((s*3.6,YW-.24-.12,z),.125,.012,ST,16,6,rot=(0,a,0)) for a in(0,pi/2)]
for s in(-1,1): sh.tube([(s*3.6+.03*math.sin(z*1.7),YW-.20,z) for z in np.arange(0,-33.5,-2.2)],.02,'PLAIN_1a1816_.8_0',6)
for i,z in enumerate((-10,-20,-30)): sh.box((0,YW-.26,z),(1.5,.06,.80),WD,.02,2); word(sh,'%d M'%-z,(0,YW-.295,z),1.2,.48); sh.box((R(-.2,.2),YW-.24,z+.6),(.10,.08,1.0),WD2,.01)
# below the tear: a picture rail, a dado, a switch, and a picture nobody has straightened
def mould(z,h,d,m):
    for s in(-1,1): sh.box((s*(XW-d/2),0,z),(d,2*YW,h),m,.05,3); sh.box((0,s*(YW-d/2),z),(2*XW,d,h),m,.05,3)
mould(-40.2,.30,.22,WD2); mould(-40.0,.10,.30,WD2); mould(-58.,.55,.26,WD2); mould(-58.35,.16,.36,WD2)
with sh.at(-2.6,YW-.08,-46.5,ry=.07): # the picture: of a shaft, with a small light in it
    [sh.box((0,-.06,s*1.45),(3.5,.20,.42),BS,.06,3) for s in(-1,1)]; [sh.box((s*1.55,-.06,0),(.42,.20,2.6),BS,.06,3) for s in(-1,1)]; sh.box((0,-.02,0),(2.8,.05,2.6),'PLAIN_120d0a_.5_0'); [sh.box((0,-.05,0),(2.3-.42*k,.012,2.1-.38*k),'PLAIN_%s_.7_0'%c,0) for k,c in enumerate(('5a3424','43271b','301c14','20130e'))]; sh.lathe([(0,.0),(.06,.004)],'EMIT_ffd9a0_4',12,'y',c=(0,-.075,-.1),rot=(0,0,pi)); tb(sh,(-.9,-.02,1.6),(0,.0,2.7),.018,DK,6); tb(sh,(.9,-.02,1.6),(0,.0,2.7),.018,DK,6)
with sh.at(2.7,YW-.05,-49.5): sh.box((0,-.05,0),(1.5,.12,1.5),'slip#ece4d0',.10,4); sh.box((0,-.13,0),(.34,.10,.62),'slip#d8ceb4',.05,3); sh.tube([(0,-.10,.0),(0,-.42,.22)],.10,'slip#ece4d0',14); [sh.lathe([(0,-.02),(.07,-.02),(.075,0)],BS,14,'y',c=(0,-.115,s*.55)) for s in(-1,1)]
sh.lathe([(0,.0),(.30,.0),(.30,.05)],'EMIT_ffcf94_3',20,'y',c=(0,YW-.28,-54.0),rot=(0,0,pi)); sh.lathe([(.30,.0),(.36,.0),(.36,.12),(.30,.10)],BS,24,'y',c=(0,YW-.28,-54.0),rot=(0,0,pi),cap=False)
# guide rails, all the way
g=P('RAILS')
for sx in(-1,1):
    for sy in(-1,1): g.box((sx*4.72,sy*4.95,(12.6+DEEP)/2),(.20,.16,12.6-DEEP),ST,.02); [g.box((sx*4.72,sy*(5.12 if z<0 else 5.05),z),(.34,.30 if z<0 else .14,.20),DK,.02) for z in np.arange(12,TURN-28,-6.)]
for s in(-.5,.5): g.box((5.28,s*2.3,(14.8+DEEP)/2),(.10,.10,14.8-DEEP),ST,.01) # the weight runs here
# ================================================================ the tower
t=P('TOWER'); TOP=18.4; LG={}
for sx in(-1,1):
    for sy in(-1,1):
        a=V((sx*6.5,sy*6.4,D0)); b=V((sx*1.75,sy*1.75,TOP)); LG[sx,sy]=(a,b); d=(b-a).normalized()
        [t.tube([tuple(a+V((ox,oy,0))),tuple(b+V((ox*.8,oy*.8,0)))],.055,OX,10) for ox in(-.16,.16) for oy in(-.16,.16)]; n=26
        for i in range(n):
            q=a.lerp(b,i/n); r=a.lerp(b,(i+1)/n); s=1 if i%2 else -1; k=.16*(1-.2*i/n)
            for u in(-1,1): tb(t,q+V((s*k,u*k,0)),r+V((-s*k,u*k,0)),.018,OX,5); tb(t,q+V((u*k,s*k,0)),r+V((u*k,-s*k,0)),.018,OX,5)
        t.box((a.x,a.y,D0+.05),(.74,.74,.10),DK,.02,2); [t.cyl((a.x+ox,a.y+oy,D0+.13),.045,.12,ST,6) for ox in(-.28,.28) for oy in(-.28,.28)]; t.box((a.x,a.y,D0+.32),(.46,.46,.44),OX,.03,2); t.colbox((a.x-sx*.12,a.y-sy*.12,D0+1.1),(.62,.62,2.2))
def at(sx,sy,z): a,b=LG[sx,sy]; return a.lerp(b,(z-D0)/(TOP-D0))
def ring(z,r,faces=(0,1,2,3)):
    C=[at(-1,-1,z),at(1,-1,z),at(1,1,z),at(-1,1,z)]; [tb(t,C[f],C[(f+1)%4],r,OX,10) for f in faces]
ring(6.0,.075); ring(10.4,.065); ring(14.4,.055)
for z0,z1 in((6.0,10.4),(10.4,14.4),(14.4,TOP)):
    C0=[at(-1,-1,z0),at(1,-1,z0),at(1,1,z0),at(-1,1,z0)]; C1=[at(-1,-1,z1),at(1,-1,z1),at(1,1,z1),at(-1,1,z1)]
    for f in range(4): g2=(f+1)%4; tb(t,C0[f],C1[g2],.032,OX,7); tb(t,C0[g2],C1[f],.032,OX,7); m=((C0[f]+C1[g2])/2+(C0[g2]+C1[f])/2)/2; t.box(tuple(m),(.30,.05,.30) if f%2==0 else (.05,.30,.30),OX,.02)
for f,(c0,c1) in enumerate(((at(-1,-1,D0+.3),at(-1,1,6)),(at(-1,1,D0+.3),at(-1,-1,6)),(at(1,-1,D0+.3),at(1,1,6)),(at(1,1,D0+.3),at(1,-1,6)))): tb(t,c0,c1,.034,OX,7)
for sx in(-1,1): # back stays down to the shed
    a=V((sx*1.55,1.9,TOP-.2)); b=V((sx*4.3,13.4,.2)); [t.tube([tuple(a+V((o,0,0))),tuple(b+V((o*1.3,0,0)))],.06,OX,10) for o in(-.18,.18)]
    for i in range(18): q=a.lerp(b,i/18); r=a.lerp(b,(i+1)/18); s=1 if i%2 else -1; tb(t,q+V((s*.18,0,0)),r+V((-s*.2,0,0)),.018,OX,5)
    t.box((b.x,b.y,.05),(.9,.9,.5),CO,.04,2); t.colbox((b.x,b.y-.1,.9),(.8,.7,1.9))
# the head: a deck, two sheaves in their bearings, a rail, a lamp, a jackdaw made of wire
Z=TOP; t.box((0,.7,Z+.05),(4.3,5.4,.10),GR,0); [t.box((sx*2.1,.7,Z),(.14,5.5,.24),OX,.02) for sx in(-1,1)]; [t.box((0,y,Z-.02),(4.3,.14,.22),OX,.02) for y in(-1.95,-.4,1.4,3.35)]
RS=1.35; SC=V((0,RS,Z+1.55)); SW=V((4.0,1.0,Z+.9))
for sx in(-1,1): t.box((sx*.42,SC.y,Z+.85),(.16,1.5,1.5),OX,.05,2); t.cyl((sx*.42,SC.y,SC.z),.24,.24,DK,22,'x',bev=.02); t.box((sx*.42,SC.y,SC.z+.24),(.22,.34,.10),YE,.02); tb(t,(sx*.42,SC.y-.75,Z+.2),(sx*.42,SC.y-.1,SC.z),.05,OX,8)
RC=[(-2.05,-1.95),(2.05,-1.95),(2.05,3.35),(-2.05,3.35)]
for i in range(4):
    a,b=RC[i],RC[(i+1)%4]; n=5
    for k in range(n): q=(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n); tb(t,(*q,Z+.1),(*q,Z+1.15),.022,YE,6)
    for h in(.62,1.15): tb(t,(*a,Z+h),(*b,Z+h),.022,YE,7)
t.box((3.2,1.0,Z+.02),(2.6,.5,.2),OX,.03); [t.box((SW.x,SW.y+s*.2,Z+.55),(.8,.07,.9),OX,.03,2) for s in(-1,1)]; tb(t,(5.0,1.0,Z),(2.6,1.7,Z-3.2),.05,OX,8)
tb(t,(-2.05,3.35,Z+1.1),(-2.05,3.35,Z+3.0),.03,ST); t.lathe([(0,0),(.10,.02),(.11,.14),(.07,.22),(0,.24)],'EMIT_ff4a26_11',16,c=(-2.05,3.35,Z+3.0))
for sx in(-1,1): # floodlights that look down at the deck
    for sy in(-1,): q=at(sx,sy,10.4); t.lathe([(.10,.28),(.30,.16),(.36,-.10),(.31,-.10),(0,.14)],DK,22,c=(q.x*.97,q.y,q.z-.35),rot=(.35,-sx*.35,0)); t.lathe([(0,-.02),(.30,-.08)],'EMIT_fff0d6_12',20,c=(q.x*.97,q.y,q.z-.35),rot=(.35,-sx*.35,0),cap=False)
# rails round the hole, at the sides and behind
def fence(a,b,n):
    a=V(a); b=V(b)
    for i in range(n+1): q=a.lerp(b,i/n); tb(t,q,q+V((0,0,1.12)),.026,YE,7); t.cyl((q.x,q.y,q.z+.02),.06,.04,DK,10)
    for h in(.6,1.12): tb(t,a+V((0,0,h)),b+V((0,0,h)),.024,YE,8)
    c=(a+b)/2; t.colbox((c.x,c.y,D0+.8),(max(.08,abs(a.x-b.x)),max(.08,abs(a.y-b.y)),1.6))
for sx in(-1,1): fence((sx*5.62,-5.3,D0),(sx*5.62,5.45,D0),7)
fence((-5.62,5.45,D0),(5.62,5.45,D0),7); fence((-5.62,-5.3,D0),(-4.75,-5.3,D0),1); fence((4.75,-5.3,D0),(5.62,-5.3,D0),1)
for sx in(-1,1): t.box((sx*4.75,-5.3,D0+.62),(.22,.22,1.24),DK,.03,2); t.box((sx*4.75,-5.3,D0+1.3),(.30,.30,.16),YE,.03,2)
# signal bell, slate with a stroke for every trip, speaking horn, a hook with a towel
q=at(-1,-1,2.1).copy(); q.x+=.12; q.y-=.42; [t.box((q.x+.55+sx*.40,q.y+.26,2.0+z),(.05,.52,.05),DK,.01) for sx in(-1,1) for z in(-.5,.5)]; t.box((q.x+.55,q.y-.02,2.0),(1.05,.06,1.35),'slate',.02,2); [t.box((q.x+.55,q.y-.055,2.0+s*.70),(1.15,.06,.08),WD,.01) for s in(-1,1)]; [t.box((q.x+.55+s*.55,q.y-.055,2.0),(.08,.06,1.42),WD,.01) for s in(-1,1)]
for k in range(41):
    a=k//5; b=k%5; x=q.x+.18+.19*(a%5)+.030*b; z=2.42-.30*(a//5)
    if b<4: t.box((x,q.y-.054,z),(.008,.006,.17),CR,0,1,rot=(0,R(-.12,.12),0))
    else: t.box((x-.075,q.y-.055,z),(.15,.006,.009),CR,0,1,rot=(0,R(.5,.7),0))
word(t,'DOWN   UP',(q.x+.55,q.y-.056,2.60),.8,.10); word(t,'PELL   DOWN',(q.x+.50,q.y-.056,1.62),.72,.10)
q=at(-1,-1,3.6); t.lathe([(.03,.42),(.05,.30),(.09,.16),(.20,.03),(.30,0),(.29,-.01),(.19,.02),(.07,.15)],YE,26,'y',c=(q.x+.1,q.y-.3,3.6),rot=(.25,0,.25)); t.box((q.x+.1,q.y+.12,3.6),(.16,.2,.16),DK,.02)
# ================================================================ what moves in the shaft
c=P('A_cage'); c.box((0,0,.20),(8.2,9.4,.30),GR,.02,1); [c.box((sx*4.16,0,.22),(.16,9.6,.40),YE,.03,2) for sx in(-1,1)]; [c.box((x,0,.02),(.22,9.4,.22),DK,.02) for x in(-2.7,0,2.7)]; [c.box((0,y,-.06),(8.2,.20,.20),DK,.02) for y in(-3.8,-1.3,1.3,3.8)]
c.colbox((0,0,.0),(8.6,9.7,.70))
for sy in(-1,1):
    for s in(-1,1):
        c.box((s*3.9,sy*4.45,1.5),(.10,.10,2.3),YE,.02); c.cyl((s*3.9,sy*4.45,2.72),.09,.20,'EMIT_ffb040_3',12,bev=.02); c.box((s*4.50,sy*4.72,.45),(.60,.20,.36),DK,.03,2); [c.cyl((s*(4.72-.16*k),sy*4.80,.62),.09,.10,ST,16,'x') for k in(-1,1)]
        c.tube([(s*3.86,sy*4.2,.4),(s*.12,sy*.13,9.4)],.028,'PLAIN_4a4642_.5_1',8); c.torus((s*3.86,sy*4.2,.42),.09,.03,ST,14,7,'x'); c.lathe([(0,0),(.06,.02),(.06,.5),(0,.55)],ST,12,c=(s*3.74,sy*4.07,.62),rot=(-sy*.40,s*.38,0))
c.torus((0,0,9.45),.20,.05,ST,24,10,'x'); c.box((0,0,9.75),(.20,.34,.42),YE,.05,3); c.lathe([(.03,0),(.10,.06),(.09,.40),(.03,.52)],ST,16,c=(0,0,9.92))
for sx in(-1,1): # chocks that hold the wheels
    for y in(-1.75,1.75): [c.poly([(y+s*.50,.35),(y+s*.86,.35),(y+s*.60,.62)],YE,.30) if False else c.box((sx*1.32,y+s*.62,.43),(.34,.24,.16),YE,.03,1,rot=(s*.55,0,0)) for s in(-1,1)]
word(c,'NO MORE THAN ONE CAR',(0,-4.715,.21),3.6,.20,True)
gt=[]
for s in(-1,1): # two arms across the way in
    k='l' if s<0 else 'r'; q=P('A_gate_'+k,(s*4.75,-5.3,D0+1.3)); gt.append(q); L=4.55
    [q.box((-s*(.35+L/9*i),0,0),(L/9+.002,.09,.13),'paint#a8261c' if i%2 else WH,.01) for i in range(9)]; q.box((s*.35,0,0),(.34,.26,.34),DK,.03,2); q.cyl((0,0,0),.10,.34,ST,18,'y')
    [tb(q,(-s*(.4+.62*i),0,-.05),(-s*(.4+.62*i),0,-.82),.013,WH,6) for i in range(7)]; tb(q,(-s*.4,0,-.82),(-s*4.12,0,-.82),.013,WH,6)
w=P('A_weight',(4.93,0,0)); w.box((0,0,.0),(.42,2.5,.16),DK,.02,2); w.box((0,0,3.0),(.42,2.5,.16),DK,.02,2)
for i in range(7): w.box((R(-.01,.01),R(-.02,.02),.28+.38*i),(.40,2.2,.35),'castiron',.04,2)
for s in(-1,1): w.box((0,s*1.17,1.5),(.30,.08,3.0),YE,.02); [w.cyl((.22,s*1.15,z),.08,.12,ST,14,'x') for z in(.2,2.8)]
w.lathe([(0,0),(.10,.02),(.10,.25),(.04,.42)],ST,16,c=(0,0,3.05)); [w.grid(lambda u,v,z=z:(-.206,(.5-u)*1.3,z+(v-.5)*.28),1,1,'DECAL_'+n,uvfn=lambda u,v:(u,v),flip=False) for n,z in(('8 T',1.42),)]
for n,c0,r,wd in(('A_sheave0',SC,RS,.16),('A_sheave1',SW,.62,.12)):
    q=P(n,tuple(c0)); ax='x' if n[-1]=='0' else 'x'; q.lathe([(r-.16,-wd/2),(r+.05,-wd/2),(r+.07,-wd/2+.03),(r-.01,0),(r+.07,wd/2-.03),(r+.05,wd/2),(r-.16,wd/2),(r-.16,-wd/2)],ST,64,ax,cap=False); q.cyl((0,0,0),.17*(r/1.35)**.5,.34,DK,24,ax,bev=.02); [q.tube([(0,.12*math.cos(a),.12*math.sin(a)),(0,(r-.12)*math.cos(a+.05),(r-.12)*math.sin(a+.05))],.035 if r>1 else .025,OX,8) for a in np.linspace(0,2*pi,9)[:-1]]
b=P('A_bell',(at(-1,-1,3.0).x+.75,at(-1,-1,3.0).y-.05,3.25)); b.lathe([(0,0),(.05,-.01),(.09,-.08),(.125,-.22),(.18,-.33),(.19,-.36),(.16,-.35),(.10,-.2),(0,-.06)],BS,30,cap=False); b.lathe([(0,-.42),(.04,-.38),(.03,-.30),(0,-.28)],DK,14); b.tube([(0,0,-.40),(.01,0,-1.05)],.010,'PLAIN_8a2a22_.9_0',6); b.lathe([(0,0),(.03,.02),(.035,.08),(.02,.12),(0,.13)],WD2,12,c=(.01,0,-1.16)); tb(t,(at(-1,-1,3.3).x,at(-1,-1,3.3).y,3.34),(b.origin[0]+.05 if hasattr(b,'origin') else -4.95,at(-1,-1,3.3).y-.05,3.30),.022,DK)
# library steps on castors: they came up from below, a tread at a time
s_=P('A_steps',(-2.05,-1.2,D0)); 
for sx in(-1,1): s_.box((sx*.38,.05,.66),(.045,2.9,.13),WD2,.015,2,rot=(.455,0,0)) if sx<0 or True else 0
for i in range(6): s_.box((0,-1.12+.40*i,.20+.205*i),(.76,.30,.035),WD2,.012,2); s_.box((0,-1.26+.40*i,.222+.205*i),(.74,.035,.012),BS,.003)
s_.box((0,1.55,1.25),(.86,.95,.045),WD2,.015,2); s_.box((0,1.55,1.276),(.62,.66,.012),'felt#6a2420',.004); [tb(s_,(sx*.38,y,.10),(sx*.38,y,1.23),.024,WD2) for sx in(-1,1) for y in(1.14,1.96)]; tb(s_,(-.38,1.14,.35),(-.38,1.96,1.1),.016,BS); tb(s_,(.38,1.14,.35),(.38,1.96,1.1),.016,BS)
s_.tube([(-.40,-1.15,.22),(-.40,-1.15,1.05),(-.40,1.05,2.12),(-.40,1.90,2.12),(-.40,1.96,1.25)],.020,BS,10,smoothn=3)
for sx in(-1,1):
    for y in(-1.05,1.14,1.96): s_.lathe([(0,-.018),(.05,-.018),(.055,0),(.05,.018),(0,.018)],BS,16,'x',c=(sx*.38,y,.055)); s_.box((sx*.38,y,.11),(.05,.05,.06),BS,.01)
# ================================================================ the winder's shed
h=P('SHED'); HY=16.6; h.box((0,HY,.10),(7.4,6.2,.5),CO,.05,2); h.colbox((0,HY,.10),(7.4,6.2,.5))
for sx in(-1,1):
    for y in(HY-2.8,HY,HY+2.8): h.box((sx*3.4,y,2.1),(.16,.16,3.6),OX,.02)
    h.grid(lambda u,v,sx=sx:(sx*3.46+.0,HY-2.9+5.8*u,.4+3.45*v),12,4,'corrugated#8a5a46',flip=sx<0); h.grid(lambda u,v,sx=sx:(sx*3.42,HY-2.9+5.8*u,.4+3.45*v),12,4,'corrugated#8a5a46',flip=sx>0); h.colbox((sx*3.44,HY,2.1),(.14,5.8,3.6))
h.grid(lambda u,v:(3.46-6.92*u,HY+2.9,.4+3.6*v),12,4,'corrugated#8a5a46'); h.colbox((0,HY+2.9,2.1),(6.9,.14,3.6))
for k in range(9): # the roof is eleven petals of a heat shield, laid like tiles
    y0=HY-3.5+.80*k; h.grid(lambda u,v,y0=y0,k=k:((u-.5)*8.0,y0+.92*v,3.92+.75*math.sin(pi*u)+.05*v-.02*k%2*0+.02*nz(u*6,k,0,1)),16,2,'tps' if k%3 else 'foil#c8b088',flip=False); h.grid(lambda u,v,y0=y0:((u-.5)*8.0,y0+.92*v,3.90+.75*math.sin(pi*u)+.05*v),16,2,DK,flip=True)
DC=V((0,HY+.3,2.0)); [h.box((sx*1.35,DC.y,1.15),(.24,1.3,1.6),OX,.05,2) for sx in(-1,1)]; [h.cyl((sx*1.35,DC.y,DC.z),.24,.30,DK,22,'x',bev=.02) for sx in(-1,1)]; h.box((2.35,DC.y,1.0),(1.2,1.5,1.2),'hull#5f6f6a',.08,3); h.cyl((2.35,DC.y-1.2,1.15),.38,1.0,'hull#5f6f6a',28,'y',bev=.03); [h.torus((2.35,DC.y-1.55+.11*i,1.15),.385,.016,DK,28,6,'y') for i in range(8)]
h.colbox((0,DC.y,1.4),(3.4,2.4,2.6)); h.colbox((2.4,DC.y-.4,1.0),(1.4,2.6,1.6))
for i in range(4): x=-2.9+.0*i; tb(h,(x+.16*i,HY-1.6,.35),(x+.16*i,HY-1.55-.12*(i==1),1.35),.018,ST); h.lathe([(0,0),(.035,.02),(.04,.06),(.02,.11),(0,.12)],['PLAIN_a8321f_.35_0','PLAIN_1a1816_.35_0','PLAIN_1a1816_.35_0','PLAIN_d8a02a_.35_0'][i],14,c=(x+.16*i,HY-1.55-.12*(i==1),1.33))
h.box((-2.66,HY-1.6,.45),(.8,.4,.3),DK,.03,2); h.lathe([(0,0),(.22,0),(.24,.03),(.24,.50),(.22,.53),(0,.53)],WD,20,c=(-2.6,HY-.75,.35)); h.lathe([(0,.0),(.23,.0),(.25,.05),(.21,.10),(0,.12)],'felt#7a3a2e',20,c=(-2.6,HY-.75,.88)) # his stool, his cushion
h.lathe([(0,-.05),(.075,-.02),(.09,.04),(.05,.12),(0,.14)],'EMIT_ffd9a0_9',16,c=(0,HY-1.2,3.75)); h.lathe([(.05,.16),(.26,.02),(.28,-.02)],DK,24,c=(0,HY-1.2,3.78),cap=False); tb(h,(0,HY-1.2,3.9),(0,HY-1.2,4.6),.012,DK,5)
q=P('A_drum',tuple(DC)); q.lathe([(1.12,-.95),(1.16,-.92),(1.16,-.86),(.94,-.84),(.94,.84),(1.16,.86),(1.16,.92),(1.12,.95)],OX,64,'x'); [q.torus((-.78+.066*i,0,0),.965,.030,'PLAIN_4a4642_.5_1',56,6,'x') for i in range(24)]; [q.box((sx*.93,.62*math.cos(a),.62*math.sin(a)),(.02,.5,.16),YE,.01,1,rot=(a,0,0)) for a in np.linspace(0,2*pi,7)[:-1] for sx in(-1,1)]; [q.box((.98,1.18*math.cos(a),1.18*math.sin(a)),(.12,.10,.09),DK,.01,1,rot=(a,0,0)) for a in np.linspace(0,2*pi,49)[:-1]]; q.lathe([(.9,.92),(1.14,.92),(1.14,1.04),(.9,1.04)],DK,64,'x',cap=False)
# the depth, on a dial with a name for each number
dl=V((0,HY-3.12,3.05)); h.lathe([(0,.0),(1.0,.0),(1.06,.03),(1.10,.10),(1.10,.16)],'slip#ece4d0',56,'y',c=tuple(dl),rot=(0,0,pi),cap=False); h.lathe([(1.0,.03),(1.12,.06),(1.14,-.0),(1.10,-.12)],BS,56,'y',c=tuple(dl),rot=(0,0,pi),cap=False); [tb(h,(sx*.9,dl.y+.1,dl.z+.2),(sx*1.2,HY-2.8,3.7),.03,DK) for sx in(-1,1)]
for i in range(25): a=pi*.5-(-pi*.80+pi*1.6*i/24); L=.14 if i%6==0 else .07; m=V((math.cos(a),0,math.sin(a))); tb(h,V((dl.x,dl.y-.02,dl.z))+m*(.92-L),V((dl.x,dl.y-.02,dl.z))+m*.92,.010 if i%6==0 else .006,'PLAIN_1a1816_.7_0',4)
for i,(n,ww) in enumerate((('HOME',.46),('RAIN?',.44),('MOTHS',.50),('PAPER',.50),('DOOR',.46))): a=pi*.5-(-pi*.80+pi*1.6*i/4); word(h,n,(dl.x+.60*math.cos(a),dl.y-.018,dl.z+.60*math.sin(a)),ww,.16,True)
word(h,'WREN AND NOBODY',(0,dl.y-.018,dl.z-.70),.52,.055,True)
q=P('A_dial',(dl.x,dl.y-.05,dl.z)); q.poly([(-.03,-.20),(.03,-.20),(.012,.78),(-.012,.78)],'PLAIN_a8321f_.5_0',.012,'y') if False else q.box((0,0,.30),(.045,.014,.98),'PLAIN_a8321f_.5_0',.006,1); q.cyl((0,-.01,0),.07,.04,BS,20,'y')
# the two ropes, from the sheaves back to the drum
def tangent(a,ra,b,rb):
    d=b-a; l=d.length; e=d/l; n=V((0,-e.z,e.y)); s=(ra-rb)/l; k=math.sqrt(1-s*s); m=e*s+n*k; return a+m*ra,b+m*rb
A,B=tangent(SC,RS,DC,.98); tb(h,A,B,.030,'PLAIN_4a4642_.5_1',8); th=math.atan2(A.z-SC.z,A.y-SC.y); h.tube([(0,SC.y+RS*math.cos(a),SC.z+RS*math.sin(a)) for a in np.linspace(pi,th,20)],.030,'PLAIN_4a4642_.5_1',8)
A,B=tangent(SW,.62,DC+V((.0,0,0)),.98); B=V((.7,B.y,B.z)); tb(h,A,B,.024,'PLAIN_4a4642_.5_1',7)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lodge.py')).read())
empty('P_boat',(0,0,D0+1.28)); empty('P_stand',(-2.05,-3.25,D0)); empty('P_side',(9.5,-13.5,3.4)); empty('P_ring',(0,0,10.4)); empty('P_sheave',(0,0,SC.z)); empty('P_wsheave',(SW.x+.62+.31,SW.y,SW.z)); empty('P_hook',(-6.35,-6.6,1.9)); empty('P_slate',(at(-1,-1,2.).x+.67,at(-1,-1,2.).y-.42,1.9))
objs=[q.build() for q in PARTS]; build_cols(); orient_all(skip=('SHAFT',)); print('EXPORT parts',len(objs),sum(len(o.data.polygons) for o in objs))
if arg('look'):
    S='/tmp/claude-0/s/694743953794/scratchpad/'; W=dict(sun=(-.5,.45,.7),sun_e=3.2,sky=(.78,.62,.5),sky_e=.8); f=[a for a in sys.argv if a.startswith('v=')]; f=f[0][2:] if f else '0123'
    CAM=[((22,-30,7),(-2,2,7.5),30),((-15.4,-9.6,2.0),(-13.2,-1.5,1.9),24),((-1.5,-9.5,2.4),(.2,2,2.2),20),((-8.5,-6,7.5),(0,0,-10),18),((-3.6,-1.5,-33.),(1.2,5.35,-41),16),((3.4,HY-6.5,2.4),(0,HY,2.4),22),((-10.8,-7.4,1.8),(-12.4,-3.2,1.3),26),((-7,-10.5,3),(-9.5,-2,4.2),26)]
    for i in f: i=int(i); a,b_,l=CAM[i]; render(S+'ph%d.jpg'%i,a,b_,l,(960,640),20,**W)
    sys.exit()
bake_ao([o for o in objs if not o.name.startswith(('GLASS','DECAL'))],24,2.2); export('pithead')
