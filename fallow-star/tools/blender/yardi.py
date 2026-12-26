"""HIGH YARD, inside. Same axes as the ship in her berth: x to starboard, y to her bow, z up; the yard lies to port of her.
Lock, corridor, inspection gallery with the glass towards the ship, operations, ring workshop, gangway, weightless tunnel, stern cupola.  python yardi.py [bake] [shot vX]"""
from solkit import *
import solkit as K_
from math import copysign
from solthings import *
reset(); M0=-1.6; SC=K_.SCREENS; OWH='cabin#e6e2d6'
scrn=lambda nm:(lambda p,a,b,c,d,r=None:m_screen(p,a,b,c,d,nm))
CH_=[]; MV_=[]
def pseat(n,x,y,z,rz,m='cloth#5a4a3a',**k): p=Part(n,origin=(x,y,z),rot=(0,0,rz)); chair(p,(0,0,0),0,m,**k) if 0 else None; q=Part(n,origin=(x,y,z),rot=(0,0,rz)); chair(q,(0,0,0),0,m); q.twin=(m,True,(-1,1)); CH_.append(q); p.bm.free()
def panes(p,L,h,n,sill=.92,top=2.55,lean=0.,post=.13,ends=True,rails=True,col=True):
    """a wall made of glass: sill box with a warm lip, posts, double panes, a grab rail in front"""
    w=L/n; p.box((L/2,.03,sill/2),(L,.18,sill),WG,.01,1); [p.box((w*(i+.5),-.065,sill*.5),(w*.8,.014,sill*.62),WH if i%3 else PAD2,.008,1) for i in range(n)]; p.box((L/2,-.06,sill+.02),(L,.36,.06),CH,.015,2); p.box((L/2,-.225,sill-.012),(L-.05,.012,.016),LB,0); p.box((L/2,-.05,.06),(L,.10,.12),CK,.005,1)
    p.box((L/2,.03,(top+h)/2),(L,.18,h-top),WG,.01,1); p.box((L/2,-.02,top+.02),(L,.26,.08),CH,.012,1); p.box((L/2,-.14,top-.03),(L-.05,.02,.02),LB,0)
    for i in range(n+1): x=min(max(i*w,post/2),L-post/2); p.box((x,.02,(sill+top)/2),(post,.26,top-sill),CH,.018,1); p.box((x,-.115,(sill+top)/2),(post*.4,.012,top-sill-.2),'steel',.003,1); [p.cyl((x,-.115,z),.016,.014,'darkmetal',8,'y') for z in(sill+.12,top-.12)]
    for i in range(n):
        x0,x1=i*w+post/2,(i+1)*w-post/2; c=(x0+x1)/2; [p.box((c,y,(sill+top)/2),(x1-x0,.016,top-sill),'GLASS_yard',0) for y in(.09,)]; [p.box((x,.05,(sill+top)/2),(.022,.05,top-sill),'rubber',.004,1) for x in(x0+.011,x1-.011)]; [p.box((c,.05,z),(x1-x0,.05,.022),'rubber',.004,1) for z in(sill+.061,top-.011)]
    if rails: p.tube([(.12,-.24,sill+.02),(.12,-.36,sill+.10),(L-.12,-.36,sill+.10),(L-.12,-.24,sill+.02)],.021,'steel',10); [p.tube([(x,-.24,sill+.0),(x,-.36,sill+.10)],.013,'steel',7) for x in[L*(i+.5)/max(1,round(L/2.4)) for i in range(max(1,round(L/2.4)))]]
    if col: p.colbox((L/2,.10,h/2),(L,.22,h))
def barrier(p,x0,y0,x1,y1,z=M0,m='PLAIN_d6a52c_.5_0'):
    """yellow rail that keeps people off the edge of a working area"""
    L=hypot(x1-x0,y1-y0); a=atan2(y1-y0,x1-x0); n=max(1,round(L/1.6))
    with p.at(x0,y0,z,rz=a):
        for i in range(n+1): x=L*i/n; p.box((x,0,.012),(.26,.34,.024),CK,.006,1); p.tube([(x,0,.02),(x,0,1.02)],.021,m,9)
        for q in(1.02,.55): p.tube([(0,0,q),(L,0,q)],.019,m,9)
        for i in range(n): p.box((L*(i+.5)/n,0,.80),(.52,.012,.19),'PLAIN_e8e2d0_.5_0',.004,1); [p.box((L*(i+.5)/n+(j-2)*.10,-.0075,.80),(.045,.002,.19),'PLAIN_16181b_.5_0',0) for j in range(5)]
        p.colbox((L/2,0,.55),(L,.10,1.1))
def planter(p,x,y,w,d,seed): p.box((x,y,M0+.24),(w,d,.48),'cabin#8c7a5c',.03,2); p.box((x,y,M0+.475),(w-.08,d-.08,.02),'PLAIN_3a2c1e_.9_0',0); r=random.Random(seed); [leafy(p,(x+r.uniform(-.42,.42)*w,y+r.uniform(-.34,.34)*d,M0+.48),r.uniform(.16,.30),9,r.choice(['PLAIN_4f7f35_.55_0','PLAIN_6d8f3a_.55_0','PLAIN_3c6a44_.5_0']),seed*31+i,r.uniform(.22,.5)) for i in range(int(w*d*7)+2)]; p.colbox((x,y,M0+.35),(w,d,.7))
def bench(p,x,y,L,rz=0): 
    with p.at(x,y,M0,rz=rz): p.box((0,0,.43),(L,.46,.09),'cloth#7a5a40',.035,3); p.box((0,0,.375),(L-.06,.42,.03),CH,.006,1); [p.box((s*(L/2-.25),0,.18),(.08,.36,.36),'darkmetal',.012,1) for s in(-1,1)]; p.colbox((0,0,.24),(L,.46,.48))
def sgn(p,x,z,t,w=1.5): p.box((x,-.20,z),(w+.10,.03,w*.195+.06),CK,.008,1); p.box((x,-.2165,z),(w,.003,w*.195),'DECAL_'+t+'^',0,uvr=(0,0,1,1),face='-y')
# ================================================================ lock towards the landing deck
XL,XR_=-55.,-51.6
p,f=cell('ylock',XL,XR_,74.35,79.75,M0,2.9,[('y+',-53.3,1.7,2.2),('y-',-53.3,1.5,2.1)],501,'y',34,1,1.5,cor=.40,low=[m_plain,m_pipes,m_locker],up=[m_plain,m_pipes,m_breaker],fix={'x+':{1:(m_locker,scrn('SCR_yd_lock'))}},free={'x-':[(75,79)]})
for i in range(4): # stands for pressure suits
    with wl(f,'x-',XL,75.15+i*1.12,M0): f.box((0,-.06,1.05),(.92,.10,1.9),CK,.02,2); f.box((0,-.13,.10),(.86,.44,.05),CH,.01,1); [f.box((s*.45,-.20,1.05),(.05,.34,1.95),CH,.012,1) for s in(-1,1)]; f.box((0,-.20,2.03),(.94,.34,.06),CH,.012,1); f.box((0,-.21,1.985),(.6,.05,.012),LB,0); f.tube([(-.2,-.1,1.62),(-.2,-.2,1.60),(.2,-.2,1.60),(.2,-.1,1.62)],.014,'steel',8); f.box((0,-.115,1.80),(.5,.004,.0975),f'DECAL_EVA {i+1}^',0,uvr=(0,0,1,1),face='-y'); f.colbox((0,-.22,1.),(.92,.44,2.)); empty(f'P_ysuit{i}',(XL+.30,75.15+i*1.12,M0+.13))
for i in range(3): f.torus((-53.3+(-1)**i*.02,76.2+i*.9,M0+2.86),.30,.015,YEL,24,6)
door('yout','y',79.92,-53.3,M0,1.7,2.2,label='TO DECK',m='cabin#d7a24a',auto=0); door('yin','y',74.2,-53.3,M0,1.5,2.1,label='AIRLOCK',m='cabin#d7a24a',auto=0)
# ================================================================ corridor, windows to starboard
p,f=cell('ycor',XL,XR_,40.3,74.05,M0,2.9,[('y+',-53.3,1.5,2.1),('y-',-53.3,1.5,2.1)],511,'y',30,1,1.5,cor=.40,skip='x+',up=[m_plain,m_split,m_pad,m_plain,m_breaker,m_com],low=[m_plain,m_locker,m_vent,m_pipes],fix={'x-':{4:(None,scrn('SCR_yd_sign')),13:(None,scrn('SCR_yd_ready')),21:(None,scrn('SCR_yd_radio'))}})
with wl(p,'x+',XR_,74.05,M0): panes(p,33.75,2.9,17,.84,2.38)
cable(p,(-54.3,40.5),(-54.3,73.9),M0+2.55,6,.26,8); [p.box((-53.3,43+i*4.2,M0+2.86),(3.3,.16,.10),CH,.012,1) for i in range(8)]
for i in range(3): bench(f,-52.45,50+i*9,1.8,pi/2)
planter(f,-54.6,60.5,.5,1.7,3); planter(f,-54.6,47.0,.5,1.7,4); door('ycor','y',40.15,-53.3,M0,1.5,2.1,label='GALLERY')
# ================================================================ inspection gallery, sixty metres of glass
GX0,GX1,GY0_,GY1_=-56.5,-50.3,-20.,40.; GH=4.1
p,f=cell('ygal',GX0,GX1,GY0_,GY1_,M0,GH,[('y+',-53.3,1.5,2.1),('y-',-53.3,1.6,2.1),('x-',7.,1.6,2.1),('x-',25.,2.4,2.6),('x+',31.,2.0,2.2)],521,'y',46,2,1.6,cor=.50,skip='x+',bay=1.5,pitch=2.7,up=[m_plain,m_split,m_pad,m_plain,m_breaker,m_pipes],low=[m_plain,m_locker,m_vent,m_pipes,m_pad],
  fix={'x-':{4:(None,scrn('SCR_yd_ready')),10:(None,scrn('SCR_yd_ring')),15:(None,scrn('SCR_yd_radio')),30:(None,scrn('SCR_yd_power')),37:(None,scrn('SCR_yd_crew'))}},guide=6)
with wl(p,'x+',GX1,GY1_,M0): 
    panes(p,7.7,GH,3,.80,3.45); 
    with p.at(7.7,0,0): wall(p,2.6,GH,[(1.3,2.0,2.2)],77,1.3,cor=0,ribs=False); wallrect(p,'y',.135,0,2.6,0,GH,[(1.3,2.0,0,2.2)],CK,.02); wallrect(p,'y',.0,0,2.6,0,GH,[(1.3,2.0,0,2.2)],None,.12,.12); sgn(p,1.3,2.62,'SOLSTICE',1.7)
    with p.at(10.3,0,0): panes(p,49.7,GH,19,.80,3.45)
for i in range(9): p.box((-53.4,-16.5+i*6.6,M0+GH-.12),(6.0,.26,.24),CH,.02,1); p.tube([(-56.3,-16.5+i*6.6,M0+GH-.75),(-55.6,-16.5+i*6.6,M0+GH-.24)],.04,'steel',8)
cable(p,(-55.7,-19.7),(-55.7,39.6),M0+GH-.55,8,.36,9)
for s in(-1,1): p.box((-53.4+s*1.65,10.,M0+.012),(.10,59.,.006),'PLAIN_d6a52c_.6_0',0)
for i,(y,nm) in enumerate(((-13.,('SCR_yd_ring','SCR_yd_crane')),(-2.,('SCR_yd_ready','SCR_yd_power')),(14.5,('SCR_yd_dock','SCR_yd_crew')))): # working places by the glass
    with f.at(-51.55,y,M0,rz=-pi/2): 
        with f.at(0,-.30,0): console(f,2.4,nm,seed=520+i); f.box((0,.03,.6),(2.4,.05,1.2),WG,.012,2)
        f.colbox((0,-.62,.6),(2.4,.75,1.2))
    pseat(f'A_seat_yg{i}',-52.95,y,M0,-pi/2)
barrier(f,-55.0,-16.6,-55.0,-11.); barrier(f,-55.,29.,-55.,34.6)
for y,k in((-7.6,5),(20.4,6),(37.2,7)): planter(f,-51.35,y,.7,2.2,k)
bench(f,-51.6,2.6,2.0,pi/2); bench(f,-51.6,26.5,2.0,pi/2); bench(f,-55.9,-4.4,2.0,pi/2)
# the ship as a model a metre and a half long, in a case
with f.at(-53.4,11.2+8.6,M0): f.box((0,0,.42),(.62,2.0,.84),'wood#8a6a48',.02,2); f.box((0,0,.86),(.70,2.08,.05),CH,.012,2); [f.box((sx*.33,sy*1.02,1.24),(.016,.016,.72),'steel',.003,1) for sx in(-1,1) for sy in(-1,1)]; f.box((0,0,1.24),(.66,2.04,.70),'GLASS_case',0); f.box((0,0,1.60),(.70,2.08,.03),CH,.008,1); f.colbox((0,0,.8),(.7,2.1,1.6)); f.box((0,0,.90),(.5,1.8,.02),'PLAIN_0c1016_.3_0',.004,1); f.box((-.352,0,.60),(.004,1.1,.2145),'DECAL_SOLSTICE 1:100^',0,uvr=(0,0,1,1),face='-x')
with f.at(-53.4,19.8,M0+1.26,s=.0112) if 0 else f.at(-53.4,19.8,M0+1.26):
    q=.0112; f.lathe([(0,-80*q),(6*q,-86*q),(7*q,-74*q),(4*q,-62*q),(11*q,-42*q),(11*q,10*q),(8*q,14*q),(8*q,36*q),(3*q,40*q)],'ceram#d8dde2',24,rot=(-pi/2,0,0)); f.lathe([(0,80*q-.0),(12*q,76*q),(23.4*q,60*q),(23.4*q,54*q),(10*q,38*q),(0,36*q)],'ceram#d8dde2',32,rot=(-pi/2,0,0)) if 0 else f.lathe([(0,-4.6*q),(17*q,-4*q),(23.4*q,-1*q),(23.4*q,1*q),(17*q,4*q),(0,5.4*q)],'ceram#e2e6ea',40,c=(0,57*q,0))
    for y in(22,-61): f.torus((0,y*q,0),33*q,3.2*q,'ceram#c9d0d6',56,8,'y'); f.torus((0,y*q,0),36.2*q,.5*q,'PLAIN_9c1410_.34_0',56,6,'y'); f.torus((0,y*q,0),30.3*q,.5*q,'EMIT_86ecff_3',56,6,'y')
    for a in[pi/2,pi/2+2.094,pi/2+4.189]: [f.tube([(0,y*q,0),(31*q*cos(a),y*q,31*q*sin(a))],1.2*q,'steel',6) for y in(22,-61)]
    for s in(-1,1): f.box((s*19*q,-14*q,0),(8*q,44*q,8*q),'ceram#b8c2ca',2.5*q,3)
    f.tube([(0,-10*q,-9*q),(0,-10*q,-.34)],.008,'steel',8)
for x,y,d,rz in((-55.9,-9.3,(.9,.6,.6),0),(-55.9,-8.5,(.8,.55,.45),.1),(-55.95,33.2,(1.0,.6,.7),pi/2),(-55.9,12.3,(.7,.5,.5),pi/2)): crate(f,(x,y,M0),d,random.Random(int(y*9)).choice(['PLAIN_7d8790_.55_0','PLAIN_a8763a_.55_0','PLAIN_4a6a78_.55_0']),rz,'RING PARTS'); f.colbox((x,y,M0+d[2]/2),(max(d[:2]),max(d[:2]),d[2]))
door('ops','x',-56.65,7.,M0,1.6,2.1,label='OPERATIONS'); door('wsh','x',-56.65,25.,M0,2.4,2.6,label='RING SHOP',m='cabin#d7a24a'); door('gw','x',-50.15,31.,M0,2.0,2.2,label='GANGWAY',m='cabin#d7a24a',auto=0); door('trs','y',-20.15,-53.3,M0,1.6,2.1,label='WEIGHTLESS',m='cabin#d7a24a')
# ================================================================ operations: two rows of desks before a wall of pictures
OX0,OX1=-70.,-56.8
p,f=cell('yops',OX0,OX1,0.,14.,M0,3.5,[('x+',7.,1.6,2.1)],531,'x',30,3,1.4,cor=.44,skip='x-',up=[m_plain,m_split,m_pad,m_breaker],low=[m_plain,m_locker,m_vent],free={'y+':[(-70,-57)]},pitch=2.4,guide=6)
with wl(p,'x-',OX0,0.,M0):
    wall(p,14.,3.5,[],531,1.4,cor=.44,free=[(0,14)]); wallrect(p,'y',.135,0,14.,0,3.5,[],CK,.02); p.colbox((7.,.06,1.75),(14.,.12,3.5)); p.box((7.,-.12,1.86),(10.4,.14,2.16),CK,.03,2); f.stack.append(p.stack[-1].copy()); f.box((7.,-.196,1.86),(10.1,.006,2.02),'SCR_yd_big',0,uvr=(0,0,1,1),face='-y'); f.stack.pop(); SC.append('SCR_yd_big'); [p.box((7.,-.20,1.86+s*1.05),(10.3,.03,.03),LB if s<0 else CH,0) for s in(-1,1)]
k=0
for r_,x in((0,-66.4),(1,-62.6)):
    for j,y in enumerate((2.6,5.2,8.8,11.4)):
        nm=[('SCR_yd_dock','SCR_yd_crane'),('SCR_yd_ready','SCR_yd_radio'),('SCR_yd_power','SCR_yd_ring'),('SCR_yd_crew','SCR_yd_dock'),('SCR_yd_radio','SCR_yd_ready'),('SCR_yd_ring','SCR_yd_power'),('SCR_yd_crane','SCR_yd_crew'),('SCR_yd_dock','SCR_yd_ready')][r_*4+j]
        with f.at(x,y,M0,rz=pi/2): console(f,2.1,nm,seed=540+k); f.box((0,.03,.60),(2.1,.05,1.2),WG,.012,2); f.colbox((0,-.32,.6),(2.1,.75,1.2))
        pseat(f'A_seat_yo{k}',x+1.25,y,M0,pi/2); k+=1
for y in(1.0,12.8): planter(f,-58.0,y,1.6,.6,int(y)+20)
with f.at(-58.6,3.2,M0): f.box((0,0,.45),(.7,1.6,.9),WG,.02,2); f.box((0,0,.92),(.76,1.66,.04),'wood#7a5c3c',.01,2); [mug(f,(-.1+.12*(i%2),-.4+.17*i,.94),['PLAIN_c8622a_.4_0','PLAIN_e6e2d6_.4_0','PLAIN_3d5a6c_.4_0'][i%3]) for i in range(5)]; f.lathe([(.11,0),(.11,.30),(.09,.36),(.03,.38)],'steel',20,c=(.05,.55,.94)); f.colbox((0,0,.5),(.76,1.66,1.))
# ================================================================ ring workshop: a segment on its stand, crane, benches, the robot
WX0,WX1=-70.,-56.8; WH_=5.2
p,f=cell('ywsh',WX0,WX1,16.,34.,M0,WH_,[('x+',25.,2.4,2.6)],551,'y',60,2,2.4,cor=.5,bay=1.6,pitch=3.0,up=[m_plain,m_split,m_breaker,m_pipes,m_plain],low=[m_locker,m_plain,m_vent,m_pipes],free={'x-':[(16,34)]},guide=6)
with f.at(-63.6,25.,M0): # one twenty-fourth of a field ring, cut open
    R=33.; a=.13
    def sect(u,v,ri=0.): 
        t=(u-.5)*2*a; ang=2*pi*v; w,h=4.2-ri,2.55-ri; ca,sa=cos(ang),sin(ang); e=3.2; X=copysign(abs(ca)**(2/e),ca)*w/2; Z=copysign(abs(sa)**(2/e),sa)*h/2; r=R+Z; return (X,r*sin(t),r*cos(t)-R+2.15)
    f.grid(lambda u,v:sect(u,v),14,40,'ceram#d4dce6'); f.grid(lambda u,v:sect(1-u,v,.18),14,40,CK)
    for s in(-1,1): t=s*a; f.grid(lambda u,v:tuple(V(sect(.5+s*.5,v,0))*(1-u)+V(sect(.5+s*.5,v,.18))*u),1,40,'steel'); 
    for i in range(7): t=(-1+2*(i+.5)/7)*a*.94; f.torus((0,R*sin(t),R*cos(t)-R+2.15),.62,.10,'PLAIN_c5763a_.4_0',26,8,'y'); f.torus((0,R*sin(t),R*cos(t)-R+2.15),.86,.05,'steel',26,6,'y'); f.torus((1.15,R*sin(t),R*cos(t)-R+2.15),.34,.07,'brass',20,7,'y'); f.torus((-1.15,R*sin(t),R*cos(t)-R+2.15),.34,.07,'brass',20,7,'y')
    f.tube([(0,R*sin((-1+2*i/12)*a),R*cos((-1+2*i/12)*a)-R+2.15) for i in range(13)],.22,'copperk',14); f.grid(lambda u,v:((v-.5)*1.7,(R-1.29)*sin((u-.5)*2*a*.96),(R-1.29)*cos((u-.5)*2*a*.96)-R+2.15),14,2,'EMIT_86ecff_3'); f.grid(lambda u,v:((v-.5)*.5,(R+1.29)*sin((.5-u)*2*a*.96),(R+1.29)*cos((.5-u)*2*a*.96)-R+2.15),14,2,'PLAIN_9c1410_.34_0')
    for y in(-3.2,0,3.2): f.box((0,y,.12),(3.4,.42,.24),YEL,.02,1); [f.box((sx*1.5,y,.48),(.22,.34,.62),YEL,.02,1) for sx in(-1,1)]; f.box((0,y,.76),(3.0,.30,.12),'rubber',.02,1)
    f.colbox((0,0,1.7),(4.4,8.7,3.4))
barrier(f,-66.4,19.6,-60.8,19.6); barrier(f,-66.4,30.4,-60.8,30.4); barrier(f,-60.8,19.6,-60.8,23.2); barrier(f,-60.8,26.8,-60.8,30.4)
for y in(17.2,24.9,32.6): pass
for i,(y0,y1) in enumerate(((17.,21.6),(22.6,27.2),(28.2,33.))): # benches along the far wall
    with wl(f,'x-',WX0,y0,M0): L=y1-y0; desk(f,0,L,.80,.92); [f.box((.4+i_*L/6,-.40,.94),(.24,.18,.02),r_,.004,1) for i_,r_ in enumerate([ORG,'steel',TEAL,'brass','steel'])]; f.box((L/2,-.03,1.70),(L-.1,.05,1.10),CH,.01,1); r=random.Random(60+i); [(f.box((.15+j*.16,-.075,1.35+r.random()*.7),(r.uniform(.03,.07),.03,r.uniform(.18,.42)),r.choice(['steel','darkmetal',ORG,'brass',REDP]),.006,1)) for j in range(int((L-.3)/.16))]; f.colbox((L/2,-.4,.5),(L,.8,1.)); f.box((L/2,-.30,2.42),(L*.8,.16,.05),CH,.01,1); f.box((L/2,-.30,2.388),(L*.78,.12,.010),LA,0)
alight((-69.3,25.,M0+2.3),40,.5,15.); 
with f.at(-59.0,18.2,M0): f.lathe([(.42,0),(.42,.10),(.30,.16),(.26,.55)],'PLAIN_d8dcd8_.4_0',28); f.colbox((0,0,.6),(.8,.8,1.2))
q=Part('A_robot0',origin=(-59.,18.2,M0+.55)); q.lathe([(.27,0),(.27,.16),(.22,.20)],ORG,24); q.box((0,0,.42),(.34,.30,.5),'PLAIN_d8dcd8_.4_0',.06,3); q.tube([(0,0,.6),(-.35,.25,1.55)],.12,'PLAIN_d8dcd8_.4_0',16); q.cyl((-.35,.25,1.55),.15,.36,ORG,20,'y',.02); q.tube([(-.35,.25,1.55),(-1.05,.55,1.95)],.085,'PLAIN_d8dcd8_.4_0',14); q.cyl((-1.05,.55,1.95),.10,.24,CH,18,'y',.02); q.tube([(-1.05,.55,1.95),(-1.28,.62,1.70)],.05,'steel',12); q.lathe([(.05,0),(.03,-.10),(.008,-.16)],'EMIT_9fd4ff_6',12,c=(-1.28,.62,1.70)); MV_.append(q)
for x in(-68.2,-59.0): p.box((x,25.,M0+WH_-.42),(.18,17.6,.26),YEL,.012,1)
q=Part('A_crane0',origin=(-63.6,22.,M0+WH_-.42)); q.box((0,0,.0),(9.6,.34,.34),YEL,.02,1); [q.box((s*4.6,0,-.02),(.34,.8,.30),CH,.03,1) for s in(-1,1)]; q.box((.8,0,-.30),(.7,.6,.34),CH,.04,2); [q.tube([(.8+s*.10,0,-.4),(.8+s*.10,0,-1.1)],.010,'steel',6) for s in(-1,1)]; q.box((.8,0,-1.18),(.30,.16,.20),YEL,.03,2); q.torus((.8,0,-1.38),.09,.026,'steel',18,7,'x',a0=-2.4,a1=1.6); MV_.append(q)
# ================================================================ gangway: a fixed length and one that runs back into it
def tube_(p,x0,x1,yc,w,h,n,seed,far=False):
    L=x1-x0; 
    with p.look((0,yc,M0+1.2)): p.grid(lambda u,v:(x0+L*u,yc+(v-.5)*w,M0),max(2,int(L/1.3)),2,'tread#aab2ba',smooth=False); p.grid(lambda u,v:(x0+L*u,yc+(v-.5)*w,M0+h),max(2,int(L/1.3)),2,WG,smooth=False)
    p.colbox(((x0+x1)/2,yc,M0-.1),(L,w+.2,.2)); p.colbox(((x0+x1)/2,yc,M0+h+.1),(L,w,.2))
    for s,o in((1,(x0,yc+w/2,M0)),(-1,(x1,yc-w/2,M0))):
        with p.at(*o,rz=0 if s>0 else pi): panes(p,L,h,n,.86,2.08,post=.12)
    for i in range(n+1): x=x0+min(max(L*i/n,.08),L-.08); p.box((x,yc,M0+h-.05),(.14,w,.10),CH,.01,1)
    for i in range(n):
        x=x0+L*(i+.5)/n
        if i%2==0: p.box((x,yc,M0+h-.04),(1.2,.34,.08),CH,.015,1); p.box((x,yc,M0+h-.084),(1.1,.26,.008),LA,0); alight((x,yc,M0+h-.12),26,1.1,.26)
    for s in(-1,1): p.box(((x0+x1)/2,yc+s*(w/2-.42),M0+.008),(L-.1,.05,.014),'steel',.003,1); p.box(((x0+x1)/2,yc+s*(w/2-.42),M0+.0165),(L-.2,.018,.004),LB,0)
    glow(p,x0,x1,yc-w/2+.1,yc+w/2-.1,M0+.2,4); ROOMS.append((x0-.4,x1+.4,yc-w/2,yc+w/2,M0-.02,M0+h))
p=rm('ygw'); f=fu('ygw'); tube_(p,-50.0,-24.2,31.,2.8,2.6,12,601); f.box((-49.,29.75,M0+1.5),(.5,.10,.6),CK,.01,1); [f.box((-24.25,31.+s*1.36,M0+1.3),(.16,.10,2.6),YEL,.01,1) for s in(-1,1)]; f.box((-24.25,31.,M0+2.55),(.16,2.8,.10),YEL,.01,1)
p=rm('ygt'); f=fu('ygt'); COLK=len(p.cols) if hasattr(p,'cols') else 0; tube_(p,-24.6,-10.05,31.,2.44,2.42,7,611)
p.box((-10.0,31.+1.12,M0+1.2),(.22,.24,2.4),'rubber',.03,2); p.box((-10.0,31.-1.12,M0+1.2),(.22,.24,2.4),'rubber',.03,2); p.box((-10.0,31.,M0+2.34),(.22,2.44,.20),'rubber',.03,2); p.box((-10.0,31.,M0-.03),(.24,2.44,.10),'rubber',.02,1)
# ================================================================ weightless tunnel and the cupola at its end
p=rm('ytrs'); f=fu('ytrs'); XC,ZC=-53.3,M0+1.15; R8=1.62; TY0,TY1=-58.,-20.3; P8=[(XC+R8*cos(pi/8+i*pi/4),ZC+R8*sin(pi/8+i*pi/4)) for i in range(8)]; NB=16; BL=(TY1-TY0)/NB
for i in range(8):
    a,b=P8[i],P8[(i+1)%8]; glassy=i in(3,7,1); 
    for j in range(NB):
        y0,y1=TY0+j*BL,TY0+(j+1)*BL; n=V((XC-(a[0]+b[0])/2,0,ZC-(a[1]+b[1])/2)).normalized(); c=((a[0]+b[0])/2,(y0+y1)/2,(a[1]+b[1])/2); ry=-atan2(b[1]-a[1],b[0]-a[0]); L=hypot(b[0]-a[0],b[1]-a[1])
        with p.at(*c,ry=ry):
            if glassy and j%4!=0: p.box((0,0,.0),(L-.16,BL-.16,.016),'GLASS_yard',0); [p.box((s*(L/2-.05),0,0),(.10,BL,.12),CH,.012,1) for s in(-1,1)]; [p.box((0,s*(BL/2-.05),0),(L-.2,.10,.12),CH,.012,1) for s in(-1,1)]
            else: p.box((0,0,0),(L-.02,BL-.02,.05),WH if (i+j)%3 else PAD,.012,1); (i+j)%4==1 and p.box((0,0,-.03 if 0 else .03),(L*.6,BL*.5,.02),WG,.008,1); (i*5+j)%7==2 and p.box((0,0,.035),(L*.5,.5,.014),BG,.004,1)
        p.colbox(c,(L,BL,.12),rot=(0,ry,0))
for j in range(NB+1): y=min(max(TY0+j*BL,TY0+.05),TY1-.05); p.tube([(P8[i%8][0]*1.0-(P8[i%8][0]-XC)*.03,y,P8[i%8][1]-(P8[i%8][1]-ZC)*.03) for i in range(9)],.05,CH,8,smoothn=0); 
for i in(0,2,4,6): a=P8[i]; q=V((XC-a[0],0,ZC-a[1])).normalized()*.16; f.tube([(a[0]+q.x,TY0+.4,a[1]+q.z),(a[0]+q.x,TY1-.4,a[1]+q.z)],.019,YEL,8,smoothn=0); [f.tube([(a[0],TY0+.6+k*1.2,a[1]),(a[0]+q.x,TY0+.6+k*1.2,a[1]+q.z)],.012,'steel',6,smoothn=0) for k in range(int((TY1-TY0-1)/1.2)+1)]
for i in(1,5): a=P8[i]; q=V((XC-a[0],0,ZC-a[1])).normalized()*.05; [ (f.box((a[0]+q.x,TY0+BL*(j+.5),a[1]+q.z),(.05,1.2,.05),LA,.01,1),alight((a[0]+q.x*4,TY0+BL*(j+.5),a[1]+q.z*4),9,.3,1.2,rot=(0,0,0))) for j in range(0,NB,2)]
ROOMS.append((XC-1.6,XC+1.6,TY0,TY1+.4,ZC-1.6,ZC+1.6))
# cupola: a ring, seven slanted panes and one round one, looking at her engines
p=rm('ycup'); f=fu('ycup'); CC=V((XC,-61.4,ZC)); RC=2.9
def cu(a,b,r=RC): return (CC.x+r*cos(b)*cos(a),CC.y-r*sin(b),CC.z+r*cos(b)*sin(a)) # b=0 the rim, b=pi/2 the pole, aft
BT=[-.95,-.42,.22,.86,1.22]; N7=10
for k in range(4):
    for i in range(N7):
        a0,a1=2*pi*i/N7,2*pi*(i+1)/N7; b0,b1=BT[k],BT[k+1]; Q=[V(cu(a0,b0)),V(cu(a1,b0)),V(cu(a1,b1)),V(cu(a0,b1))]; gl=k>0
        with p.look(tuple(CC)): p.grid(lambda u,v:tuple((Q[0]*(1-u)+Q[1]*u)*(1-v)+(Q[3]*(1-u)+Q[2]*u)*v),1,1,'GLASS_yard' if gl else WH,smooth=False)
        p.tube([tuple(Q[0]),tuple(Q[3])],.065,CH,8,smoothn=0); p.tube([tuple(Q[0]),tuple(Q[1])],.065 if k else .09,CH,8,smoothn=0); c=(Q[0]+Q[1]+Q[2]+Q[3])/4; e=(Q[1]-Q[0]); up_=(Q[3]-Q[0]+Q[2]-Q[1])/2; n=e.cross(up_).normalized(); Mx=M.Identity(3); Mx.col[0]=e.normalized(); Mx.col[2]=n; Mx.col[1]=n.cross(e.normalized()); p.colbox(tuple(c+(c-CC).normalized()*.06),(e.length+.2,up_.length+.2,.12),rot=tuple(Mx.to_euler()))
p.tube([cu(2*pi*i/N7,BT[4]) for i in range(N7+1)],.065,CH,8,smoothn=0); pc_=[V(cu(2*pi*i/N7,BT[4])) for i in range(N7)]
with p.look(tuple(CC)): p.lathe([(0,0),(RC*cos(BT[4]),0)],'GLASS_yard',N7,c=(CC.x,CC.y-RC*sin(BT[4]),CC.z),rot=(pi/2,0,0),smooth=False)
p.colbox((CC.x,CC.y-RC*sin(BT[4])-.06,CC.z),(2.2,.12,2.2))
rj=RC*cos(BT[0]); yj=CC.y-RC*sin(BT[0]); 
with p.look(tuple(CC)): p.grid(lambda u,v:(CC.x+(rj*(1-v)+1.5*v)*cos(2*pi*u),yj+(TY0-yj)*v,CC.z+(rj*(1-v)+1.5*v)*sin(2*pi*u)),40,2,WH)
[p.colbox((CC.x+1.95*cos(a),(yj+TY0)/2,CC.z+1.95*sin(a)),(.9,abs(TY0-yj)+.3,.14),rot=(0,-a+pi/2,0)) for a in[2*pi*i/12 for i in range(12)]] if 0 else None
p.tube([cu(2*pi*i/40,-.55,RC-.14) for i in range(41)],.024,YEL,8,closed=False); [p.tube([cu(a,-.55,RC-.14),cu(a,-.55,RC)],.014,'steel',6) for a in[2*pi*i/10 for i in range(10)]]; p.tube([cu(2*pi*i/40,-.70,RC-.05) for i in range(41)],.018,LB,6)
for a in(.6,2.5,4.2): alight(cu(a,-.6,RC-.3),14,.5,.5); p.box(cu(a,-.72,RC-.10),(.3,.3,.06),LA,.01,1)
ROOMS.append((CC.x-RC,CC.x+RC,CC.y-RC,TY0+.1,CC.z-RC,CC.z+RC))
# ---------------------------------------------------------------- anchors, build, bake
for n,l in(('P_deck',(-53.3,104.,M0)),('P_ylock',(-53.3,77.,M0)),('P_ygal',(-53.3,30.,M0)),('P_yops',(-60.,7.,M0)),('P_ywsh',(-59.6,27.,M0)),('P_ycup',tuple(CC)),('P_gang',(-24.4,31.,M0))): empty(n,l)
g=Part('A_gang',origin=(-24.6,31.,M0)); g.box((.02,0,-.12),(.06,2.0,.10),CH,.01,1); MV_.append(g)
if arg('bake') or arg('shed'): shed()
A,U=build_all(); MV=finish_doors()+build_seats(CH_)+[p.build() for p in MV_]
for o in A+U: print('EXPORT',o.name,sum(len(f.vertices)-2 for f in o.data.polygons)) if arg('tris') else None
print('EXPORT screens',sorted(set(SC)))
if not arg('nocol'): build_cols('COL_y')
smooth_all()
if arg('bake'): bake_two(A,U,'yardi',int(os.environ.get('LMS',2048)),int(os.environ.get('SPP',16)),int(os.environ.get('VS',12))); bake_ao(list({o.data.name:o for o in MV}.values()),8,.8)
VW={'lk':((-53.3,74.8,0),(-53.6,79.5,-.3),15),'co':((-53.9,73.,.1),(-52.9,50,-.3),18),'gy':((-55.4,38.6,.6),(-51.5,10,-.3),18),'g2':((-54.6,-17,.4),(-52.4,14,-.2),18),'op':((-57.5,13.,.6),(-69,4,-.2),15),'ws':((-57.6,32.8,1.6),(-66,22,-.4),15),'gw':((-49.,31.2,0),(-20,30.9,-.2),18),'tr':((-53.3,-22,-.3),(-53.4,-50,-.6),18),'cu':((-53.3,-58.2,-.4),(-51.6,-64,-.5),15),'gx':((-51.7,24.4,.3),(-54.8,16,-.7),18)}
if arg('shot'):
    for k,(c,l,le) in VW.items():
        if arg('v'+k) or arg('vall'): render(os.environ['SCR']+f'/yi_{k}.jpg',c,l,le,(800,500),int(os.environ.get('RS',14)),sky=(.02,.03,.05),sky_e=.25,sun_e=0,expo=float(os.environ.get('EX','.6')))
if not arg('noexp'): export('yardi')
