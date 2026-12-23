"""LONGACRE: salt mine turned launch complex. Origin = gate threshold, +Y into the hill, Z relative to the road."""
from lively import *
reset()
Z1,Z0=-12.,-32.
# ---------------- portal ----------------
P=Part('X_portal'); CR='concrete'
wallrect(P,'y',.35,-11,11,-.6,7.6,[(0,8.2,-.6,5.2)],CR,.7,.7); P.box((0,.3,7.75),(22.6,1.1,.4),CR,.04,2); P.box((0,-.12,5.45),(9.6,.35,.5),CR,.04,2)
for s in(-1,1):
    P.poly([(-9,-.6),(0,-.6),(0,7.6),(-1.2,7.6),(-9,1.3)],CR,.5*s,'x') if False else None
    with P.at(s*11,0,0,rz=s*-.42): P.poly([(-10,-.8),(.2,-.8),(.2,7.6),(-1,7.6),(-10,1.2)],CR,.5,'x'); P.colbox((.25,-5,2),(.5,10,6)); railing(P,[(.25,-9.4,1.6),(.25,-1.2,7.3)],.9,toe=False,col=False)
    P.box((s*4.75,-.12,2.4),(.55,.45,5.4),'rustmetal',.03,2,col=True); [P.box((s*4.75,-.36,.5+i*.62),(.5,.02,.3),'PLAIN_c08a2a_.6_0' if i%2 else 'PLAIN_1c1b19_.6_0',.004) for i in range(4)]
    P.box((s*7.4,-.06,5.9),(1.3,.2,.4),'darkmetal',.03,2); P.box((s*7.4,-.18,5.88),(1.15,.05,.24),'EMIT_ffe2b0_9'); [P.cyl((s*(4.75),-1.4,.5),.09,1.1,'PLAIN_c08a2a_.5_0',14,col=True) for _ in(0,)]
P.box((0,-.14,6.5),(7.2,.08,.95),'paint#33433c',.02,2); P.box((0,-.19,6.5),(7.0,.02,.8),'SCR_sign_gate',0,uvr=(0,0,1,1),face='-y')
P.box((5.7,-.08,1.45),(.42,.16,.62),'cabin#b9b19c',.02,3); P.box((5.7,-.17,1.58),(.3,.01,.2),'SCR_gatepad',0,uvr=(0,0,1,1),face='-y'); [P.box((5.6+.1*(i%3),-.17,1.42-.075*(i//3)),(.07,.02,.05),'cabin#4d4a43',.006,2) for i in range(9)]
P.tube([(-6.5,-.1,5.1),(-6.5,-.7,5.3)],.03,'darkmetal',8); P.box((-6.5,-.85,5.28),(.16,.36,.16),'cabin#cfc8b4',.02,2,rot=(.35,0,.3)); P.cyl((-6.56,-1.03,5.22),.05,.03,'PLAIN_0a0d10_.05_0',14,'y',rot=(.35,0,.3))
G=[]
for s,n in((-1,'l'),(1,'r')):
    g=Part('A_gate_'+n,origin=(s*2.06,.75,0)); g.box((0,0,2.58),(4.12,.12,5.15),'rustmetal',.02,1); G.append(g); [g.box((-2.0+.4*i,-.09,2.58),(.09,.08,5.1),'paint#6a6152',.01) for i in range(11)]; [g.box((0,-.1,z),(4.1,.1,.18),'paint#6a6152',.012,2) for z in(.12,1.8,3.4,5.0)]; [g.box((-1.8+.45*i,-.155,1.8),(.24,.01,.16),'PLAIN_c08a2a_.6_0',.003) for i in range(9)]; [g.cyl((x,0,.02),.12,.09,'darkmetal',14,'y') for x in(-1.6,1.6)]
P.box((0,.75,5.3),(17,.3,.22),'darkmetal',.02,1); P.box((0,.75,.0),(17,.14,.04),'steel')
# ---------------- tunnel ----------------
T=rm('tunnel'); TF=fu('tunnel'); LT=120.; TY=.96; gz=lambda y:-12.*min(1,max(0,(y-6)/106)); W,H=4.3,5.3
def tun(u,v):
    y=TY+v*(LT-TY); a=pi*u; r=1+(.02*math.sin(y*1.7+u*9)+.015*math.sin(y*4.1+u*21))*min(1,3*math.sin(a)); x=-W*math.copysign(abs(math.cos(a))**.72,math.cos(a))*r; z=(H-2.0)*abs(math.sin(a))**.8*r+1.97; return(x,y,gz(y)+z)
T.grid(tun,26,64,'rock',flip=True,tile=4.5)
for s in(-1,1): T.grid(lambda u,v,s=s:(s*W,TY+v*(LT-TY),gz(TY+v*(LT-TY))+2.0*u),2,64,CR,flip=s<0); T.grid(lambda u,v,s=s:(s*(W-.62+.62*u),TY+v*(LT-TY),gz(TY+v*(LT-TY))+.22),1,64,CR,flip=s>0) if s<0 else T.grid(lambda u,v,s=s:(s*(W-.62*u),TY+v*(LT-TY),gz(TY+v*(LT-TY))+.22),1,64,CR,flip=True)
for s in(-1,1): T.grid(lambda u,v,s=s:(s*(W-.62),TY+v*(LT-TY),gz(TY+v*(LT-TY))+.22*u),1,64,'PLAIN_b98c34_.7_0',flip=s<0)
T.grid(lambda u,v:(-W+.6+(2*W-1.2)*u,.2+v*(LT-.2),gz(.2+v*(LT-.2))),4,64,'asphalt',smooth=False)
a=math.atan2(12,106); T.colbox((0,3,-.15),(9,7,.3)); T.colbox((0,59,-6.15),(9,106.8,.3),rot=(-a,0,0)); T.colbox((0,116,-12.15),(9,9,.3)); [T.colbox((s*(W+.15),60,-4),(.4,122,20)) for s in(-1,1)]
# the mouth: threshold slab under the gate and over the edge of the ground, slot for the leaves closed at the ends, plate between the square opening and the arch
P.box((0,-.24,-.09),(11.6,1.9,.2),CR,.03,2); P.box((0,.98,-.09),(8.9,.56,.2),'asphalt',.0,1); [P.box((0,y,.014),(8.2,.09,.012),'steel',.004,1) for y in(-.95,.5,1.0)]; P.box((0,.75,.012),(8.2,.26,.008),'PLAIN_0b0b0c_.8_0')
for s in(-1,1): P.box((s*8.62,.82,2.45),(.2,.34,6.1),CR,.01,1); P.box((s*6.3,.84,-.1),(4.6,.3,.2),'darkmetal',.01,1); P.box((s*4.35,.56,2.6),(.06,.3,5.3),'rubber',.01,1)
P.box((0,1.9,7.4),(22.6,2.6,.24),CR,.02,1); [P.box((x,1.9,7.53),(.05,2.5,.02),'darkmetal',.004,1) for x in(-7.5,-3.75,3.75,7.5)]; [P.box((s*(W-.31),TY+.0,.10),(.62,.05,.24),'PLAIN_b98c34_.7_0',.004,1) for s in(-1,1)]
def mouth(u,v): # polar strip: arch of the tunnel -> frame of the plate
    k=u*2 # left half runs up from the floor, right half down again
    A=tun(min(1,max(0,u)),0); X_=8.72; Z_=5.6; a=pi*u; c,s_=-math.cos(a),math.sin(a); t=min(X_/max(1e-6,abs(c)),Z_/max(1e-6,s_)); L=.982; return (A[0]*L*(1-v)+c*t*v,TY+.004,max(0,2+(A[2]-2)*L if A[2]>2 else A[2])*(1-v)+max(0,s_*t)*v)
with P.look((0,-60,2.5)): P.grid(mouth,64,3,CR,smooth=False)
with P.look((0,60,2.5)): P.grid(lambda u,v:(lambda q:(q[0],q[1]+.05,q[2]))(mouth(u,v)),64,3,CR,smooth=False)
for s in(-1,1): P.box((s*(W+2.2),TY+.03,1.0),(4.4,.08,2.02),CR,.0,1,col=True)
for i in range(20):
    y=3+i*6.0; z=gz(y); pts=[]
    for k in range(17):
        a=pi*k/16; pts.append((-(W-.1)*math.copysign(abs(math.cos(a))**.72,math.cos(a)),y,z+(H-2.15)*abs(math.sin(a))**.8+1.95))
    TF.tube([(-W+.1,y,z+.2)]+pts+[(W-.1,y,z+.2)],.1,'rustmetal',6)
    s=-1 if i%2 else 1; TF.box((s*(W-.42),y+3,z+3.45),(.16,1.5,.2),'cabin#cfcbbd',.02,2,rot=(0,s*.5,0)); TF.box((s*(W-.51),y+3,z+3.40),(.02,1.35,.13),'EMIT_ffd9a0_12',rot=(0,s*.5,0)); light((s*(W-.75),y+3,z+3.3),46,(1,.82,.58),.3,'AREA',(0,s*1.0,0),1.4)
for x,z,r,m in((-3.55,3.3,.09,'paint#8f9a90'),(-3.75,3.0,.06,'paint#a55a35'),(3.6,2.75,.05,'rubber'),(3.62,2.62,.04,'PLAIN_b8892f_.5_0'),(3.6,2.88,.04,'rubber')): TF.tube([(x,.9+i*4.9,gz(.9+i*4.9)+z+(.03 if i%2 else 0)) for i in range(25)],r,m,8)
# ---------------- blast door + bay ----------------
bd=Part('A_blast',origin=(0,120.6,Z1)); bd.box((0,0,2.5),(7.4,.7,5.0),'paint#6b7568',.05,2); [bd.box((x,-.38,2.5),(.35,.12,4.8),'paint#59635a',.03,2) for x in(-3,-1,1,3)]; [bd.box((0,-.4,z),(7.2,.14,.3),'paint#59635a',.03,2) for z in(.35,2.5,4.65)]; bd.cyl((0,-.5,2.5),.75,.2,'darkmetal',28,'y',.03); [bd.box((math.cos(k*pi/3)*.45,-.62,2.5+math.sin(k*pi/3)*.45),(.12,.08,.12),'steel',.02,2) for k in range(6)]; bd.torus((0,-.66,2.5),.52,.04,'PLAIN_c08a2a_.4_0',28,8,'y'); [bd.box((0,s*.36 if s>0 else -.355,y),(7.3,.01,.18),'PLAIN_c08a2a_.6_0') for s in(-1,1) for y in(.12,)]
p,f=room('bay',-12,12,121.2,143,Z1,7.4,[('y-',0,7.2,4.9),('y+',0,3.0,3.0)],bay=3.6,grid=(3,3),e=210,ll=2.4,tray=True)
# blast portal: face plate at the tunnel mouth, lined pocket for the open door, steel sill with its guide channel
wallrect(p,'y',119.70,-5.4,12.6,Z1-.4,Z1+6.4,[(0,7.2,Z1-.4,Z1+4.9)],CR,.24,.3)
with p.at(0,119.58,Z1): [p.poly([(s*3.62,4.16),(s*3.62,4.95),(s*2.5,4.95)],CR,.24,'y') for s in(-1,1)]
p.box((4.1,120.44,Z1-.094),(16.6,1.72,.2),'rustmetal',.01,1,col=True); p.box((4.1,120.44,Z1+5.16),(16.6,1.5,.24),'darkmetal',.01,1); p.box((-3.97,120.44,Z1+2.5),(.5,1.5,5.1),'darkmetal',.02,2,col=True); p.box((12.3,120.44,Z1+2.5),(.24,1.5,5.1),CR)
for y in(119.62,121.24): p.box((0,y,Z1+.009),(7.2,.07,.006),'PLAIN_c08a2a_.6_0')
for y in(120.22,120.98): p.box((4.1,y,Z1+.011),(16.2,.05,.012),'steel',.004)
p.box((4.1,120.6,Z1+.0075),(16.2,.3,.003),'PLAIN_0b0b0c_.8_0')
for s in(-1,1): [p.box((s*3.66,119.555,Z1+.35+i*.62),(.12,.05,.3),'PLAIN_c08a2a_.6_0' if i%2 else 'PLAIN_1c1b19_.6_0',.004) for i in range(8)]; p.box((s*3.66,119.57,Z1+2.45),(.16,.03,4.9),'darkmetal',.01,2)
for s in(-1,1): # warning beacons over the opening
    p.box((s*3.1,119.5,Z1+5.25),(.3,.16,.12),'darkmetal',.02,2); p.lathe([(.001,0),(.085,0),(.085,.10),(.06,.15),(.001,.165)],'EMIT_ff9a2a_3',18,c=(s*3.1,119.47,Z1+5.31))
for s in(-1,1):
    for k in range(7): f.box((s*5.2,123.5+k*2.9,Z1+.006),(.14,1.7,.006),'PLAIN_c9b57a_.7_0')
    p.box((s*11.4,132,Z1+4.6),(1.1,20,.12),'grate',.01,1,col=True); railing(f,[(s*10.85,122.2,Z1+4.66),(s*10.85,142,Z1+4.66)],1.0)
    [p.box((s*11.4,123+k*4.6,Z1+2.3),(.16,.16,4.5),'paint#c7a02c',.01,2) for k in range(5)]
with f.at(-9.6,139,Z1): drum(f); 
with f.at(-8.9,139.4,Z1): drum(f,'8a3b22')
with f.at(-9.3,138.3,Z1): drum(f,'59635a')
for i,(x,y) in enumerate(((9.4,138.5),(9.5,137.6),(8.4,138.9),(9.4,124))):
    with f.at(x,y,Z1,rz=.2*i): crate(f,.95,.75,.7)
with f.at(9.45,138.0,Z1+.7,rz=.4): crate(f,.8,.6,.55)
with f.at(-10.6,128,Z1,rz=pi/2): workbench(f,2.6)
with f.at(-10.9,132,Z1,rz=pi/2): locker(f,5)
with f.at(6.8,141.9,Z1): stairs(f,4.6,-6 if False else 6,.95,18) if False else ladder(f,4.7)
with f.at(-3.2,142.8,Z1): extinguisher(f)
sign(f,(0,142.92,Z1+3.75),3.4,.55,'SCR_sign_lift'); 
# two parked utility carts
for x,y,a,c in((8.4,130.2,.0,'8a6a2e'),(8.4,133.4,.05,'59635a')):
    with f.at(x,y,Z1,rz=a):
        f.box((0,0,.42),(1.35,2.5,.16),'darkmetal',.03,2); f.box((0,-.75,.72),(1.3,.85,.5),f'paint#{c}',.06,3); f.box((0,.7,.62),(1.32,1.1,.28),f'paint#{c}',.03,2); f.box((0,.0,.8),(1.15,.5,.14),'ribfab#3a3833',.05,3); f.box((0,.26,1.1),(1.15,.1,.5),'ribfab#3a3833',.04,3); f.torus((-.3,-.42,1.15),.16,.014,'rubber',18,6,'y',rot=(.6,0,0)); [f.cyl((sx*.62,sy,.27),.27,.2,'rubber',18,'x',.03) for sx in(-1,1) for sy in(-.8,.8)]; [f.tube([(sx*.6,-.35,.9),(sx*.6,-.2,1.85),(sx*.6,.55,1.85),(sx*.6,.6,.7)],.02,'darkmetal',6) for sx in(-1,1)]; f.box((0,.17,1.87),(1.3,.95,.04),f'paint#{c}',.015,2); f.colbox((0,0,.7),(1.4,2.6,1.4))
# ---------------- lift ----------------
S=rm('shaft'); 
# steel thresholds, reveals, heads and door guides at both lift openings
for y0,y1,g0,g1,z in((143.13,143.62,143.62,143.80,Z1),(149.08,149.27,148.90,149.08,Z0)):
    for s in(-1,1): S.box((s*1.63,(y0+y1)/2,z+1.55),(.26,y1-y0,3.1),'paint#4a5350',.01,1,col=True); S.box((s*1.66,(g0+g1)/2,z+3.0),(.18,g1-g0,6.0),'darkmetal'); S.box((s*1.56,(g0+g1)/2,z+1.5),(.02,.03,3.0),'steel')
    S.box((0,(y0+y1)/2,z+3.09),(3.5,y1-y0,.18),'paint#4a5350',.01,1,col=True)
for w,y0,y1,z in((3.4,142.9,144.09,Z1),(3.4,148.61,149.5,Z0)): S.box((0,(y0+y1)/2,z-.1),(w,y1-y0,.2),'rustmetal',.01,1,col=True); [S.box((0,y,z+.004),(w,.05,.008),'PLAIN_c08a2a_.6_0') for y in(y0+.06,y1-.06)]
for ax,pos,a0,a1 in(('x',-2.35,143.8,148.9),('x',2.35,143.8,148.9)): wallrect(S,ax,pos,a0,a1,Z0-.2,Z1+4.2,[],CR,.2,.2)
wallrect(S,'y',143.9,-2.3,2.3,Z0-.2,Z1+4.2,[(0,3.0,Z1,Z1+3.0)],CR,.2,.2); wallrect(S,'y',148.8,-2.3,2.3,Z0-.2,Z1+4.2,[(0,3.0,Z0,Z0+3.0)],CR,.2,.2); S.box((0,146.3,Z0-.35),(4.7,5,.2),CR); S.box((0,146.3,Z1+4.25),(4.7,5,.2),CR)
[S.box((s*2.18,146.3,(Z0+Z1)/2+2),(.12,.24,24),'steel',.01) for s in(-1,1)]; [S.box((s*2.2,146.3,Z0+k*2.4),(.08,1.2,.12),'rustmetal') for s in(-1,1) for k in range(11)]
[light((0,146.3,Z0+k*6),30,(1,.85,.62),.4,'POINT') for k in range(1,4)]
lf=Part('A_lift',origin=(0,146.35,Z1)); lf.box((0,0,-.08),(4.2,4.5,.16),'rubberfloor',.01); lf.box((0,0,-.2),(4.1,4.4,.1),'paint#59635a',.01)
for s in(-1,1): lf.box((s*2.02,0,1.05),(.05,4.4,.06),'paint#c7a02c',.01,2); lf.box((s*2.02,0,.55),(.05,4.4,.05),'paint#c7a02c',.01,2); [lf.box((s*2.02,-2.15+i*.86,.55),(.05,.05,1.1),'paint#c7a02c',.008) for i in range(6)]; S.colbox((s*2.08,146.35,(Z0+Z1)/2+1.5),(.1,4.6,Z1-Z0+6)); [lf.box((s*2.05,y,1.55),(.1,.1,3.1),'paint#59635a',.01) for y in(-2.1,2.1)]
lf.box((0,0,3.1),(4.2,4.26,.06),'grate',col=True); [lf.box((s*2.05,t*2.235,2.1),(.07,.07,4.2),'steel',.006) for s in(-1,1) for t in(-1,1)]; lf.box((0,0,3.04),(1.4,.3,.05),'EMIT_fff0d8_9',.01); lf.box((1.94,1.3,1.35),(.06,.28,.5),'cabin#b9b19c',.015,2); lf.box((1.905,1.3,1.45),(.01,.2,.18),'SCR_lift',0,uvr=(0,0,1,1),face='-x')
# lattice safety gates that ride with the car
LG=[]
for n,y in(('f',-2.235),('b',2.235)):
    q=Part('A_liftgate_'+n,origin=(0,y,0)); LG.append(q)
    for z in(.07,1.0,1.98): q.box((0,0,z),(4.0,.035,.05),'paint#c7a02c',.008,2)
    for s in(-1,1): q.box((s*1.98,0,1.02),(.05,.045,1.96),'paint#c7a02c',.008,2)
    [q.cyl((-1.98+.132*i,0,1.02),.007,1.9,'steel',6) for i in range(1,30)]; q.box((0,-.024 if n=='f' else .024,1.0),(.9,.006,.16),'PLAIN_c08a2a_.6_0')
for n,y,z in(('liftU',143.72,Z1),('liftD',149.0,Z0)):
    d=Part('A_door_'+n,origin=(0,y,z)); [d.box((0,0,.15+i*.29),(3.1,.05,.27),'paint#5d6b63',.02,2) for i in range(10)]; d.box((0,-.04,.2),(3.1,.02,.12),'PLAIN_c08a2a_.6_0'); d.box((0,.04,.2),(3.1,.02,.12),'PLAIN_c08a2a_.6_0'); DOORS.append(d)
# ---------------- main level ----------------
p,f=room('lobby',-6,6,149.4,158,Z0,4.4,[('y-',0,3.0,3.0),('y+',0,2.4,2.5)],grid=(2,2),e=70)
sign(f,(-3.6,157.85,Z0+2.35),2.4,1.35,'SCR_lobby'); 
with f.at(4.9,154,Z0,rz=pi/2): desk(f,1.7); 
with f.at(4.9,154.3,Z0+.752,rz=pi/2+.2): crt(f,'SCR_gen')
with f.at(4.6,153.6,Z0+.752,rz=pi/2): keyboard(f); mug(f,'c08a3a')
with f.at(3.9,154,Z0,rz=-pi/2): officechair(f)
with f.at(-5.3,151.5,Z0,rz=pi/2): sofa(f,2.0,'ribfab#59635a')
with f.at(-5.2,155.6,Z0): f.lathe([(.16,0),(.2,.3),(.22,.34),(.19,.34),(.17,.3)],'PLAIN_7a4a30_.7_0',20); plant(f,1.1,18,4) if False else [None]
with f.at(-5.2,155.6,Z0+.3): plant(f,1.0,18,4)
C=[('x-',170,1.5,2.3),('x+',166,1.5,2.3),('x+',180.5,1.5,2.3),('x-',190,1.5,2.3),('x+',194.5,1.5,2.3),('x+',206.5,1.5,2.3),('x-',205.5,1.5,2.3),('y-',0,2.4,2.5),('y+',0,2.4,2.5)]
p,f=room('corridor',-2,2,158.2,214,Z0,3.5,C,grid=(1,11),e=34,lax='y',ll=1.6)
def sill(p,ax,pos,c,w,d,z=Z0):
    """steel threshold through the full thickness of a wall: plate, guide channel for the leaf, yellow nosing"""
    B=(lambda a,b,h:(a,b,h)) if ax=='x' else (lambda a,b,h:(b,a,h)); D=(lambda a,b,h:(a,b,h)) if ax=='x' else (lambda a,b,h:(b,a,h)); q=lambda o,y,h,a,b,t,m,bv=0,col=False: p.box(B(pos+o,c+y,h),D(a,b,t),m,bv,1,col=col)
    q(0,0,z-.045,d,w+.16,.1,'steel',.006,True); q(0,0,z+.0055,.09,w,.002,'PLAIN_0b0b0c_.8_0')
    for s in(-1,1): q(s*.055,0,z+.007,.016,w,.006,'steel'); q(s*(d/2-.03),0,z+.0065,.036,w,.003,'PLAIN_c08a2a_.6_0'); [q(s*(d/2-.075),y,z+.006,.018,.018,.004,'darkmetal') for y in(-w/2+.12,0,w/2-.12)]
for s_,c_,w_,_ in C:
    if s_[0]=='x': sill(p,'x',2.15*(1 if s_=='x+' else -1),c_,w_,.42)
sill(p,'y',158.1,0,2.4,.32); sill(p,'y',214.1,0,2.4,.32)
for y,t in((170,'mc'),(166,'lab'),(180.5,'green'),(190,'work'),(194.5,'mess'),(206.5,'suit'),(205.5,'dir')): x=-1.86 if t in('mc','work','dir') else 1.86; sign(f,(x,y-1.35,Z0+1.72),.62,.32,'SCR_s_'+t,'x',1 if x<0 else -1)
for y in(162.5,185,200): 
    with f.at(1.75,y,Z0+.1,rz=-pi/2): extinguisher(f)
# --- mission control
p,f=room('mc',-25,-2.3,160,180,Z0,6.8,[('x+',170,1.5,2.3)],bay=2.84,grid=(3,3),e=46,ll=1.8,lax='y')
p.box((-24.55,170,Z0+3.3),(.5,17,4.9),'darkmetal',.04,2); p.box((-24.28,170,Z0+3.45),(.02,9.6,4.1),'SCR_mc_main',0,uvr=(0,0,1,1),face='+x'); [p.box((-24.28,170+s*6.7,Z0+3.45),(.02,3.4,4.1),'SCR_mc_l' if s<0 else 'SCR_mc_r',0,uvr=(0,0,1,1),face='+x') for s in(-1,1)]; [p.box((-24.24,170+y,Z0+3.45),(.05,.07,4.3),'cabin#4d4a43',.01) for y in(-4.9,4.9,-8.5,8.5)]
light((-23.9,170,Z0+3.4),70,(.62,.85,1),4,'AREA',(0,-pi/2,0),13)
for r,(x,n) in enumerate(((-19.2,4),(-15.4,5),(-11.6,5))):
    zz=Z0+.22*r; 
    if r: p.box((x+1.05,170,Z0+.11*r),(3.7,16.4,.22*r),'rubberfloor',.02,1,col=True); p.box((x-.78,170,Z0+.22*r-.03),(.04,16.4,.05),'PLAIN_c9b57a_.6_0')
    if r==2: p.box((-8.5,170,Z0+.11),(.42,16.4,.22),'rubberfloor',.02,1,col=True); p.box((-8.31,170,Z0+.2),(.04,16.4,.05),'PLAIN_c9b57a_.6_0')
    for i in range(n):
        y=170+(i-(n-1)/2)*(3.05 if n==5 else 3.3)
        with f.at(x,y,zz,rz=pi/2+(i-(n-1)/2)*-.05): 
            consoledesk(f,2.5,[('SCR_mc_a','SCR_mc_b','SCR_mc_c'),('SCR_mc_b','SCR_mc_d','SCR_mc_a'),('SCR_mc_c','SCR_mc_a','SCR_mc_d')][(i+r)%3],r*7+i)
            with f.at(.1,-1.0,0,rz=pi+.3*((i*7+r)%3-1)): officechair(f)
            with f.at(.9,-.3,.8): mug(f,['c08a3a','5d6b63','a5542f'][(i+r)%3])
            with f.at(-.7,-.32,.80,rz=.2): papers(f,i+r*5)
with f.at(-6.2,162.2,Z0,rz=pi): [f.box((i*.62-1.4,0,0),(.01,.01,.01),'steel') for i in(0,)]; [rack(f,.6,2.0,.75,s) if not f.stack.append(f.stack[-1]@M.Translation((s*.62-1.5,0,0))) and False else None for s in()]
for i in range(6):
    with f.at(-9.2+i*.63,160.6,Z0,rz=pi): rack(f,.6,2.05,.75,i)
with f.at(-7,177.5,Z0): table(f,2.6,1.2); f.box((0,0,.775),(2.1,.9,.02),'SCR_map',0,uvr=(0,0,1,1),face='+z')
for i in range(4):
    with f.at(-8+(i%2)*2,176.5+(i//2)*2,Z0,rz=pi*(i//2)+pi): officechair(f)
# --- lab
p,f=room('lab',2.3,17,160,172.4,Z0,3.9,[('x-',166,1.5,2.3)],grid=(3,2),e=62,st=dict(ST,floor='walltile',dado='walltile',wall='paint#dcd8c8',lcol=(.95,.97,1),light='EMIT_f4f6ff_7'))
for y in(163.3,168.9):
    with f.at(9.8,y,Z0):
        f.box((0,0,.9),(7.4,1.1,.05),'PLAIN_2b2f2e_.25_0',.01,2,col=True); f.box((0,0,.44),(7.2,.9,.86),'paint#cfcab8',.01,2); [f.box((-3.3+.6*i,s*.46,.5),(.56,.012,.7),'paint#c3beac',.006,2) for i in range(12) for s in(-1,1)]; f.box((0,0,1.35),(7.0,.25,.03),'steel',.005,2); [f.box((x,0,1.12),(.03,.2,.46),'steel') for x in(-3.4,0,3.4)]
        rr=random.Random(int(y))
        for i in range(16): x=-3.2+i*.42; h=rr.uniform(.1,.22); f.lathe([(.03,0),(.05,.01),(.05,h*.6),(.02,h*.8),(.02,h)],'GLASS_x',12,c=(x,rr.uniform(-.08,.08),1.37)); f.lathe([(0,.004),(.045,.006),(.045,h*.4),(0,h*.4)],f'PLAIN_{rr.choice(["7a8f3a","a55a2a","2f5266","d8c06a"])}_.2_0',12,c=(x,0,1.372))
        for i in range(5):
            with f.at(-2.8+i*1.4,-.25,.93,rz=rr.uniform(-.3,.3)):
                if i%2: f.box((0,0,.03),(.2,.24,.05),'cabin#d8d4c4',.012,3); f.tube([(0,.08,.05),(0,.1,.28),(0,.02,.36)],.022,'cabin#d8d4c4',10,smoothn=4); f.cyl((0,-.03,.32),.022,.13,'darkmetal',14,rot=(.5,0,0)); f.cyl((0,.01,.16),.05,.012,'darkmetal',18); f.cyl((0,-.02,.23),.014,.09,'steel',12)
                else: f.box((0,0,.13),(.42,.36,.26),'cabin#c3beac',.02,3); f.box((-.08,-.183,.15),(.2,.006,.14),'SCR_lab',0,uvr=(0,0,1,1)); [f.cyl((.12,-.185,.07+.05*k),.013,.01,'darkmetal',10,'y') for k in range(4)]
with f.at(16.4,166.5,Z0,rz=-pi/2): f.box((0,0,1.1),(2.4,.9,2.2),'cabin#d8d4c4',.03,3,col=True); f.box((-.4,-.455,1.35),(1.3,.02,.9),'GLASS_dark'); f.box((-.4,-.44,1.35),(1.2,.02,.8),'EMIT_ffd0e8_2'); f.box((.75,-.46,1.4),(.45,.01,.4),'SCR_lab',0,uvr=(0,0,1,1)); f.box((0,-.46,.4),(2.2,.02,.6),'darkmetal',.01)
for i in range(3):
    with f.at(4+i*.66,171.9,Z0): rack(f,.6,2,.75,20+i)
with f.at(12.5,171.8,Z0): shelf(f,2.2,2.0,.45,5,'jars',seed=8)
with f.at(8.5,171.85,Z0): locker(f,4)
# --- greenhouse
p,f=room('green',2.3,20,173,188,Z0,4.4,[('x-',180.5,1.5,2.3)],grid=(4,1),e=24,ll=1.2,st=dict(ST,floor='rubberfloor',wall='paint#e2dfd0',dado='paint#7f8f7e'))
rr=random.Random(3)
for k,y in enumerate((175.2,178.0,183.0,185.8)):
    for i in range(5):
        x=5.2+i*3.0
        for lv in range(2):
            z=Z0+.55+lv*1.35; f.box((x,y,z),(2.7,1.2,.22),'paint#cfcab8',.02,2,col=lv==0); f.box((x,y,z+.12),(2.55,1.05,.02),'soil'); f.box((x,y,z+1.12),(2.5,.5,.05),'darkmetal',.01); f.box((x,y,z+1.09),(2.4,.4,.02),'EMIT_ffc8ee_5'); light((x,y,z+1.05),16,(1,.72,.9),2.2,'AREA',(0,0,0),.4)
            for q in range(6):
                with f.at(x-1.1+q*.44,y+rr.uniform(-.1,.1),z+.12,rz=rr.random()*6): plant(f,.42 if lv else .62,7,rr.randrange(99),'corn')
        [f.box((x+s*1.36,y+t*.56,Z0+1.3),(.05,.05,2.6),'steel') for s in(-1,1) for t in(-1,1)]
    pipe_run(f,[(3.6,y+.68,Z0+2.9),(18.6,y+.68,Z0+2.9)],.03,'PLAIN_3f6a8a_.4_0')
with f.at(19.3,180.5,Z0,rz=-pi/2): desk(f,1.6); 
with f.at(19.2,180.7,Z0+.752,rz=-pi/2): crt(f,'SCR_green')
with f.at(18.2,180.5,Z0,rz=pi/2): officechair(f)
# --- workshop
p,f=room('work',-20,-2.3,182,198,Z0,5.2,[('x+',190,1.5,2.3)],grid=(3,2),e=80)
for i in range(3):
    with f.at(-18-.0,185+i*3.4,Z0,rz=pi/2): workbench(f,2.8,i+3)
with f.at(-11,190,Z0): # engine on a stand
    f.lathe([(1.15,.35),(1.05,.6),(.78,1.1),(.42,1.65),(.3,1.85),(.34,2.05),(.5,2.2),(.52,2.5),(.4,2.6)],'steel',40,cap=False); f.lathe([(1.11,.36),(1.0,.62),(.74,1.12),(.38,1.65),(.26,1.85)],'darkmetal',40,cap=False); [f.torus((0,0,.45+i*.14),1.13-i*.075,.018,'rustmetal',40,6) for i in range(8)]; [f.tube([(.5*math.cos(a),.5*math.sin(a),2.3),(.8*math.cos(a),.8*math.sin(a),2.1),(.72*math.cos(a+.3),.72*math.sin(a+.3),1.2),(.98*math.cos(a+.4),.98*math.sin(a+.4),.8)],.045,['steel','rustmetal','PLAIN_a55a35_.35_1'][i%3],10,smoothn=5) for i,a in enumerate([k*pi/3 for k in range(6)])]; f.box((0,0,2.72),(.9,.9,.2),'darkmetal',.03,2); [f.lathe([(.2,0),(.24,.1),(.24,.42),(.16,.5)],'steel',18,c=(x,.0,2.8)) for x in(-.25,.28)]
    for a in range(4): t=a*pi/2+pi/4; f.tube([(1.5*math.cos(t),1.5*math.sin(t),.05),(1.1*math.cos(t),1.1*math.sin(t),2.5),(.45*math.cos(t),.45*math.sin(t),2.65)],.05,'paint#c7a02c',8)
    f.torus((0,0,.06),1.5,.05,'paint#c7a02c',28,8); f.colbox((0,0,1.3),(2.1,2.1,2.6))
with f.at(-4,182.3,Z0,rz=pi): locker(f,4)
with f.at(-5.5,196.9,Z0): shelf(f,3.0,2.4,.6,4,'boxes',seed=5)
with f.at(-10,196.9,Z0): shelf(f,3.0,2.4,.6,4,'boxes',seed=6)
f.box((-11,190,Z0+4.75),(14,.24,.3),'paint#c7a02c',.02,1)
# --- mess
p,f=room('mess',2.3,17,189,200,Z0,3.6,[('x-',194.5,1.5,2.3)],grid=(3,2),e=52,st=dict(ST,wall='paint#e0d8c2',floor='planks',dado='wood'))
for x in(6.2,10.4):
    with f.at(x,194.3,Z0,rz=pi/2): table(f,2.4,1.0); [None for _ in(0,)]
    for i in range(3):
        for s in(-1,1):
            with f.at(x+s*.85,193.4+i*.9,Z0,rz=-s*pi/2): chair(f)
    with f.at(x,193.9,Z0+.77): mug(f); 
    with f.at(x+.2,194.8,Z0+.77): mug(f,'5d6b63'); papers(f,3)
with f.at(15.0,190.0,Z0,rz=pi): counter(f,3.2,True)
with f.at(12.2,189.7,Z0,rz=pi): fridge(f)
with f.at(16.2,196.5,Z0,rz=-pi/2): sofa(f,2.2)
sign(f,(16.88,196.5,Z0+2.1),2.0,1.1,'SCR_news','x',-1)
with f.at(8,199.7,Z0): shelf(f,2.4,1.6,.3,4,'books',seed=12)
# --- suit room
p,f=room('suit',2.3,13,201,212,Z0,3.6,[('x-',206.5,1.5,2.3)],grid=(2,2),e=62,st=dict(ST,wall='paint#dcd8c8',floor='rubberfloor',light='EMIT_f4f6ff_7'))
for i in range(5): 
    x=4.2+i*1.75; f.box((x,211.5,Z0+1.25),(1.45,.12,2.5),'cabin#8c9087',.02,2); [f.box((x+s*.72,211.2,Z0+1.25),(.06,.7,2.5),'cabin#6f736a',.01,2,col=True) for s in(-1,1)]; f.box((x,211.2,Z0+2.48),(1.45,.7,.08),'cabin#6f736a',.01,2); f.box((x,211.42,Z0+2.35),(1.1,.06,.05),'EMIT_f4f6ff_6'); empty(f'P_suit{i}',(x,211.15,Z0),(0,0,0))
f.box((7.6,206.2,Z0+.45),(4.2,.5,.08),'wood',.015,2,col=True); [f.box((x,206.2,Z0+.2),(.08,.4,.42),'darkmetal',.01) for x in(5.8,9.4)]
with f.at(12.3,205,Z0,rz=-pi/2): consoledesk(f,1.8,('SCR_suit','SCR_gen'),4)
with f.at(7.5,201.6,Z0,rz=pi): locker(f,8)
# --- director
p,f=room('dir',-13,-2.3,199.4,212,Z0,3.6,[('x+',205.5,1.5,2.3)],grid=(2,2),e=44,st=dict(ST,wall='paint#c9c3ae',dado='wood',floor='planks',lcol=(1,.84,.62)))
with f.at(-9.4,205.6,Z0,rz=pi/2): desk(f,2.0,.95,'wood')
with f.at(-9.5,205.2,Z0+.752,rz=pi/2): crt(f,'SCR_gen')
with f.at(-9.2,206.2,Z0+.752,rz=pi/2+.2): papers(f,2); 
with f.at(-10.5,205.6,Z0,rz=-pi/2+pi): officechair(f,'ribfab#6a3a28')
for y in(204.8,206.5):
    with f.at(-7.9,y,Z0,rz=pi/2): chair(f)
with f.at(-8,211.7,Z0): shelf(f,4.0,2.3,.32,6,'books',seed=31)
sign(f,(-12.87,205.6,Z0+2.1),2.8,1.6,'SCR_orbitmap','x',1)
globe(f,'dir',(-4.2,200.4,Z0+1.3))
# --- gallery to the silo
p,f=room('gallery',-2.6,2.6,214.2,225.05,Z0,3.3,[('y-',0,2.4,2.5),('y+',0,2.4,2.5)],grid=(1,3),e=46,lax='y')
with f.at(-2.2,219,Z0,rz=pi/2): locker(f,3)
sign(f,(0,224.91,Z0+3.06),1.6,.3,'SCR_s_silo')
# frame through the silo lining: threshold, deep jambs that hide the open leaf, head, warning stripes on the silo side
p.box((0,225.30,Z0-.046),(2.72,.60,.1),'steel',.006,1,col=True); p.box((0,225.18,Z0+.005),(2.4,.1,.002),'PLAIN_0b0b0c_.8_0'); [p.box((0,y,Z0+.0065),(2.4,.036,.003),'PLAIN_c08a2a_.6_0') for y in(225.03,225.56)]
for s in(-1,1): p.box((s*1.66,225.235,Z0+1.55),(.92,.43,3.12),'paint#4a5350',.02,2,col=True); [p.box((s*1.27,225.455,Z0+.2+i*.42),(.12,.01,.21),'PLAIN_c08a2a_.6_0' if i%2 else 'PLAIN_1c1b19_.6_0') for i in range(6)]
p.box((0,225.235,Z0+2.81),(2.44,.43,.6),'paint#4a5350',.02,2,col=True); p.box((0,225.46,Z0+2.8),(1.6,.03,.3),'darkmetal',.006,2); p.box((0,225.477,Z0+2.8),(1.54,.004,.25),'SCR_s_silo',0,uvr=(0,0,1,1),face='+y')
# rail that comes up out of the gallery deck while the access arm is swung away
SR=Part('A_silorail',origin=(0,226.86,Z0-1.75)); [SR.tube([(-1.72,0,z),(1.72,0,z)],.022,'paint#c7a02c',8) for z in(.12,.58,1.05)]; [SR.cyl((x,0,.55),.022,1.1,'paint#c7a02c',8) for x in(-1.7,-.57,.57,1.7)]; SR.box((0,-.03,.82),(1.1,.012,.2),'PLAIN_b0301c_.6_0',.004)
for n,ax,pos,c,w in(('mc','x',-2.15,170,1.5),('lab','x',2.15,166,1.5),('green','x',2.15,180.5,1.5),('work','x',-2.15,190,1.5),('mess','x',2.15,194.5,1.5),('suit','x',2.15,206.5,1.5),('dir','x',-2.15,205.5,1.5)): sdoor(n,ax,pos,c,Z0,w-.02,2.28)
sdoor('hallA','y',158.1,0,Z0,2.38,2.48,win=False); sdoor('hallB','y',214.1,0,Z0,2.38,2.48,win=False); sdoor('silo','y',225.18,0,Z0,2.38,2.48,'paint#7a3a28',win=False)
for n,l in dict(gate=(0,-9,0),bay=(0,126,Z1),lift=(0,146.3,Z1),liftd=(0,146.3,Z0),lobby=(0,154,Z0),mc=(-8.6,170,Z0+.44),mcstand=(-22.4,170,Z0),lab=(6,166,Z0),green=(6,180.5,Z0),work=(-6,190,Z0),mess=(8.3,192.2,Z0),suit=(7.6,207.4,Z0),dir=(-6.4,205.6,Z0),gallery=(0,220,Z0),corridor=(0,186,Z0)).items(): empty('P_'+n,l)
# ---------------- build ----------------
# ---------------- everything that makes the rooms look used, and what moves in them ----------------
F={q.name[2:]:q for q in FURN}
f=F['lobby']; clock(f,'lobby',(2.4,157.93,Z0+2.7),'y',-1,.24)
f.lathe([(1.36,0),(1.36,.003),(1.28,.003),(1.28,0)],'PLAIN_a88a4e_.45_1',72,c=(0,154.1,Z0),cap=False); f.lathe([(1.24,0),(1.24,.002),(1.22,.002),(1.22,0)],'PLAIN_2b4a55_.5_0',72,c=(0,154.1,Z0),cap=False)
for k in range(8): # compass rose let into the floor
    a=k*pi/4; L=1.12 if k%2==0 else .72
    with f.at(0,154.1,Z0,rz=a): f.poly([(0,0),(.12,.12) if k%2==0 else (.10,.06),(0,L)],'PLAIN_a88a4e_.45_1',.003); f.poly([(0,0),(0,L),(-.12,.12) if k%2==0 else (-.10,.06)],'PLAIN_2b4a55_.5_0',.003)
f.lathe([(.27,0),(.27,.005),(.25,.006),(0,.006)],'PLAIN_a88a4e_.45_1',40,c=(0,154.1,Z0)); f.box((0,150.75,Z0+.006),(2.5,1.1,.012),'rubber',.004,1); [f.box((-1.2+i*.1,150.75,Z0+.013),(.03,1.02,.004),'PLAIN_3a3a38_.9_0') for i in range(25)]
with f.at(-4.05,151.5,Z0,rz=pi/2): lowtable(f,1.1,.55)
with f.at(-4.05,151.5,Z0+.42,rz=pi/2): magazines(f,3)
with f.at(-4.15,153.05,Z0): sofa(f,.95,'ribfab#59635a')
with f.at(-5.965,154.78,Z0+1.65,rz=pi/2): cork(f,1.5,.95,4)
with f.at(5.965,156.6,Z0+1.75,rz=-pi/2): hardhats(f,4)
with f.at(4.55,151.0,Z0): # the ship, turning under glass
    f.box((0,0,.45),(.86,.86,.86),'wood',.02,2,col=True); f.box((0,0,.03),(.94,.94,.06),'darkmetal',.01,1); f.box((0,0,.90),(.92,.92,.04),'wood',.01,2); f.box((0,-.436,.62),(.34,.006,.09),'PLAIN_a88a4e_.35_1',.002,1); f.box((0,0,1.27),(.80,.80,.70),'GLASS_x'); [f.box((sx*.40,sy*.40,1.27),(.012,.012,.70),'PLAIN_a88a4e_.35_1') for sx in(-1,1) for sy in(-1,1)]; [f.box((sx*.40*(1-q),sx*.40*q,1.62),(.012 if q==0 else .80,.80 if q==0 else .012,.012),'PLAIN_a88a4e_.35_1') for sx in(-1,1) for q in(0,1)]; f.cyl((0,0,1.02),.006,.2,'PLAIN_a88a4e_.35_1',8); f.lathe([(.06,0),(.06,.01),(.01,.02)],'PLAIN_a88a4e_.35_1',20,c=(0,0,.92)); f.colbox((0,0,1.27),(.84,.84,.74))
ringmodel('lobby',(4.55,151.0,Z0+1.32),.27); light((4.55,151.0,Z0+1.58),5,(1,.93,.8),.3,'AREA',(0,0,0),.3)
f=F['corridor']; f.cyl((1.42,185.9,Z0+3.03),.15,54.6,'steel',20,'y'); [f.torus((1.42,159.5+i*3.3,Z0+3.03),.152,.010,'steel',22,6,'y') for i in range(17)]; [f.box((1.42,160.9+i*6.6,Z0+3.24),(.03,.02,.14),'steel') for i in range(8)]
for i,y in enumerate((162.8,173.5,184.2,197.4,209.6)): f.box((1.42,y,Z0+2.875),(.24,.42,.06),'steel',.01,1); ribbons(f,'corridor',i,1.42,y,Z0+2.835)
f=F['mc']; clock(f,'mc',(-12.25,160.07,Z0+3.1),'y',1,.32)
for i in range(5): tapedrive(f,'mc',i,-15.4+i*.75,160.42,Z0)
sign(f,(-6.56,179.9,Z0+1.75),2.45,1.25,'SCR_s_chalk'); f.box((-6.56,179.84,Z0+1.10),(2.5,.09,.02),'wood',.004,1); [f.cyl((-7.6+i*.13,179.83,Z0+1.118),.006,.06,'PLAIN_e8e4da_.9_0',8,'x') for i in range(4)]; f.box((-6.2,179.83,Z0+1.13),(.13,.05,.035),'cloth#4a4438',.008,1)
with f.at(-3.2,161.2,Z0): bin_(f)
with f.at(-2.75,163.4,Z0): plant(f,1.2,20,7); f.lathe([(.16,0),(.21,.30),(.23,.34),(.19,.34),(.17,.28)],'PLAIN_7a4a30_.7_0',20)
f=F['lab']; clock(f,'lab',(5.97,160.07,Z0+2.7),'y',1); centrifuge(f,'lab',8.0,163.62,Z0+.925); shaker(f,'lab',10.9,163.60,Z0+.925)
for x,y in((8.6,164.25),(11.5,164.3),(9.2,167.95),(12.2,168.0)):
    with f.at(x,y,Z0,rz=x): stoolr(f)
with f.at(2.95,161.3,Z0,rz=pi/2): gasbottles(f,('d9d6cc','2f5a78','8d8f86'))
with f.at(3.1,170.6,Z0): bin_(f,'b0a890')
f=F['green']; railcam(f,'green',4.0,18.2,180.5,Z0+4.4,Z0+3.35); [wallfan(f,'green',f'fan{i}',(19.92,y,Z0+3.55),'x',-1,.38,8.) for i,y in enumerate((176.75,184.25))]
f=F['work']; clock(f,'work',(-6.1,182.07,Z0+3.3),'y',1,.26); wallfan(f,'work','vent',(-8.62,197.93,Z0+3.7),'y',-1,.50,7.); crane('work',-8.6,-5.4,190,Z0+4.63)
with f.at(-11.2,182.62,Z0,rz=pi): lathe_machine(f,'work'); LT=f.stack[-1].copy()
with f.at(-8.2,182.55,Z0,rz=pi): drillpress(f)
with f.at(-13.9,186.6,Z0,rz=.25): tooltrolley(f)
with f.at(-17.9,196.0,Z0): pallet(f); f.stack.append(f.stack[-1]@M.Translation((0,0,.12))); crate(f,1.0,.8,.62); f.stack.append(f.stack[-1]@M.Translation((.05,.02,.62))); crate(f,.7,.55,.45); f.stack.pop(); f.stack.pop()
with f.at(-14.6,197.5,Z0): gasbottles(f,('2f5a78','7a2f28'),cart=True)
[stripes(f,-13.3,-8.7,190+s*2.3,Z0) for s in(-1,1)]; [stripes(f,187.7,192.3,-11+s*2.3,Z0,.12,'y') for s in(-1,1)]
with f.at(-3.0,196.9,Z0): drum(f,'2f5266')
f=F['mess']; clock(f,'mess',(5.95,189.07,Z0+2.55),'y',1,.22); [ceilfan(f,'mess',f'fan{i}',x,194.5,Z0+3.6) for i,x in enumerate((7.2,12.1))]
with f.at(2.335,198.92,Z0+1.6,rz=pi/2): cork(f,1.5,.95,9)
sign(f,(8.6,189.1,Z0+1.75),1.3,.95,'SCR_s_menu','y',1)
with f.at(14.0,189.95,Z0+.908,rz=pi): coffeeurn(f)
for i in range(3):
    with f.at(13.68-.09*(i%2),190.05-.10*(i//2),Z0+.908): mug(f,['c08a3a','5d6b63','a5542f'][i])
with f.at(16.4,191.4,Z0): bin_(f)
with f.at(2.9,199.4,Z0): plant(f,1.1,18,11); f.lathe([(.16,0),(.21,.30),(.23,.34),(.19,.34),(.17,.28)],'PLAIN_7a4a30_.7_0',20)
f=F['suit']; clock(f,'suit',(3.64,201.07,Z0+2.6),'y',1,.22); wallfan(f,'suit','vent',(12.93,208.7,Z0+2.75),'x',-1,.30,8.)
with f.at(2.64,203.4,Z0,rz=pi/2): helmetrack(f)
with f.at(12.55,208.0,Z0,rz=pi/2): bottlecart(f)
stripes(f,3.4,12.1,210.35,Z0,.10)
f=F['dir']; ceilfan(f,'dir','fan',-7.65,205.75,Z0+3.6); pendulumclock(f,'dir',-12.83,208.2,Z0,pi/2)
with f.at(-9.0,205.65,Z0): rug(f,4.4,3.6)
with f.at(-12.55,201.6,Z0,rz=pi/2): filing(f,3)
with f.at(-2.80,209.4,Z0,rz=-pi/2): sofa(f,1.9,'ribfab#5a3326')
with f.at(-4.25,209.4,Z0,rz=pi/2): lowtable(f,1.1,.55)
with f.at(-4.25,209.4,Z0+.42,rz=pi/2): magazines(f,8)
with f.at(-3.0,202.6,Z0): coatstand(f)
with f.at(-12.2,211.3,Z0): lampshade(f,1.65)
light((-12.2,211.3,Z0+1.5),22,(1,.72,.42),.16,'POINT')
with f.at(-9.75,206.35,Z0+.752): f.lathe([(.05,0),(.05,.012),(.012,.02),(.010,.05)],'wood',20); f.lathe([(.022,.05),(.026,.06),(.026,.26),(.022,.29),(.022,.35),(.016,.39),(.004,.43),(0,.435)],'PLAIN_e2ddcf_.35_0',20); f.lathe([(.0265,.10),(.0265,.13)],'PLAIN_a5371f_.4_0',20,cap=False); [f.box((math.cos(a)*.036,math.sin(a)*.036,.075),(.03,.002,.05),'PLAIN_2b2f33_.4_0',rot=(0,0,a)) for a in(0,pi/2,pi,3*pi/2)]
f=F['gallery']; [beacon(f,'gallery',f'beacon{i}',s*1.35,224.9,Z0+2.72) for i,s in enumerate((-1,1))]; clock(f,'gallery',(2.53,221.5,Z0+2.2),'x',-1,.2)
f=F['bay']; [wallfan(f,'bay',f'fan{i}',(s*6.4,142.86,Z1+5.7),'y',-1,.62,5.) for i,s in enumerate((-1,1))]; clock(f,'bay',(3.6,142.86,Z1+3.9),'y',-1,.3)
X=[P.build()]+[g.build() for g in G]; bdo=bd.build(); lo=lf.build(); lg=[]
for q in LG: q.parent=lo; lg.append(q.build())
sr=SR.build(); A=[q.build() for q in PARTS]; U=[q.build() for q in FURN]; D=[q.build() for q in DOORS]; Mv=finish()
for g,s in zip(X[1:],(-1,1)): g['slide']=4.2*s; g['sx']=1; g['speed']=.14; g['snd']='gear'
bdo['slide']=8.0; bdo['sx']=1; bdo['speed']=.12; bdo['snd']='blast'
for o in D:
    n=o.name[7:]
    if n.startswith('lift'): o['slide']=2.95; o['sx']=0; o['sy']=1; o['speed']=.5; o['snd']='gear'
    elif n in('hallA','hallB','silo'): tag_door(o,'y',2.38)
    else: tag_door(o,'x',1.48)
build_cols()
if arg('bake'):
    bake_ao(X+[bdo,lo,sr]+lg,12,1.5); gls=[o for o in A+U+D if 0]
    bake_lit(A,U+D+Mv,'base',2048,(('lamp',0.0,True),),samples=int(os.environ.get('SPP',40)),vsamples=48)
if arg('shot'):
    bpy.data.objects['COL'].hide_render=True
    V_=[((-6.0,163.5,Z0+3.4),(-20,171.5,Z0+1.6),20),((1.2,159.5,Z0+1.7),(-.3,200,Z0+1.3),22),((3.4,161.2,Z0+2.4),(12,170,Z0+.8),19),((3.2,187,Z0+2.6),(14,178,Z0+1),19),((9.5,122.6,Z1+3.4),(-4,140,Z1+1.5),19),((-3.5,197,Z0+2.8),(-13,187,Z0+1),19),((0,3,1.7),(0,60,-3.5),22),((3,202,Z0+2.4),(9,211,Z0+1),19),((-9,-16,2.4),(1,0,3.2),26),((3.6,155.4,Z0+1.6),(5.9,156.7,Z0+1.7),20),((2.2,150.4,Z0+1.8),(-5.5,154,Z0+.9),20),((-5.0,202.2,Z0+1.75),(-12.5,209,Z0+.9),18),((-10.5,209.8,Z0+1.75),(-2.6,202.5,Z0+.9),18),((3.6,198.6,Z0+1.8),(13,190,Z0+1.3),18),((14.5,197.8,Z0+1.8),(3,197.6,Z0+1.5),18),((9.4,165.4,Z0+1.65),(9.3,163.4,Z0+1.0),24),((-9.6,161.9,Z0+1.6),(-14.4,160.5,Z0+1.3),24),((-8.2,185.6,Z0+1.8),(-11.6,182.5,Z0+1.0),24),((-11.5,193.2,Z0+1.7),(-5.4,190,Z0+3.4),22),((6.6,205.4,Z0+1.7),(2.4,203.2,Z0+1.1),24),((1.0,208.0,Z0+1.8),(1.4,209.6,Z0+2.8),24),((0,221.4,Z0+1.6),(0,225,Z0+2.6),24),((5.2,180.5,Z0+2.2),(11,180.4,Z0+3.0),26)]
    for i in [int(a[1:]) for a in sys.argv if a[0]=='v' and a[1:].isdigit()] or range(len(V_)): c,l,le=V_[i]; render(SCR+f'/b{i}.jpg',c,l,le,(640,360),20,sky_e=.7 if i==8 else 0,sun_e=3 if i==8 else 0,expo=0 if i==8 else .6)
export('base')
