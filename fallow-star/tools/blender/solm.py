"""SOLSTICE, rooms amidships: after spine, mess, quarters, sick bay, hibernation, laboratories, life support, stores, pod bay.
python solm.py [bake] [shot vX]"""
from solthings import *
import solkit as K_
reset(); M0=-1.6; LOW=-5.8; BAY=-10.6; H29=2.9
scrn=lambda nm:(lambda p,a,b,c,d,r=None:m_screen(p,a,b,c,d,nm))
CH_=[]; MV_=[]
def seat(n,x,y,z,rz,**k): c=chair(n,(0,0,0),**k); c.origin=V((x,y,z)); c.rot=(0,0,rz); CH_.append(c); return c
def spin(n,o,ax,rpm,room):
    p=Part('A_spin_'+n,origin=o); p.props=dict(ax=ax,rpm=rpm,room=room); MV_.append(p); return p
def fan(n,o,r,ax,rpm,room,m='darkmetal',k=7):
    p=spin(n,o,ax,rpm,room); q={'x':(0,pi/2,0),'y':(pi/2,0,0),'z':(0,0,0)}[ax]; p.lathe([(r*.24,-.03),(r*.26,.02),(r*.16,.05),(0,.055)],CK,14,rot=q)
    for i in range(k):
        a=2*pi*i/k; T=Euler(q).to_matrix(); f=lambda u,v,a=a:tuple(T@V(((r*.2+r*.78*u)*cos(a+(v-.5)*.62),(r*.2+r*.78*u)*sin(a+(v-.5)*.62),(v-.5)*.09*(1.2-u*.5)))); p.grid(f,3,3,m); p.grid(f,3,3,m,flip=True)
    return p
# ================================================================ spine
p,f=cell('spc',-1.6,1.6,-27.45,13.85,M0,H29,[('y+',0,1.5,2.1),('y-',0,1.5,2.1),('x-',5.,1.2,2.1),('x-',-6.6,1.2,2.1),('x-',-20.,1.2,2.1),('x+',6.,1.2,2.1),('x+',-5.6,1.4,2.1),('x+',-20.,1.2,2.1)],14,'y',30,1,1.5,cor=.46,bay=1.45,pitch=1.45,lampl=1.0,low=[m_plain,m_split,m_vent,m_locker,m_pipes,m_locker,m_plain],up=[m_plain,m_split,m_pad,m_vent,m_breaker,m_plain,m_split,m_com],guide=4)
for x,k in((-.86,6),(.86,5)): cable(p,(x,-27.3),(x,13.7),M0+H29-.30,k,.24,int(x*9)+20)
for s in(-1,1):
    p.tube([(s*1.02,-27.4,1.02),(s*1.02,13.8,1.02)],.034,['PLAIN_a7b0b8_.35_0','PLAIN_c5763a_.4_0'][s>0],10); [p.cyl((s*1.02,-26.6+2.9*i,1.02),.050,.09,'steel',12,'y') for i in range(14)]
for i in range(9): y=-25.+4.6*i; [p.poly([(sx*.38,y+.10*d),(sx*.38-.055,y-.04*d),(sx*.38+.055,y-.04*d)],'EMIT_9fd4ff_3',.003) for sx,d in((1,1),(-1,-1))]
bmesh.ops.translate(p.bm,verts=list({v for F_ in list(p.bm.faces)[-90:] for v in F_.verts}),vec=(0,0,M0+.012))
for n,s,y,t in(('mess',-1,5.,'MESS'),('quart',-1,-6.6,'QUARTERS'),('life',-1,-20.,'LIFE SUPPORT'),('med',1,6.,'SICK BAY'),('hib',1,-5.6,'HIBERNATION'),('lab',1,-20.,'LABORATORY')): door(n,'x',s*1.75,y,M0,1.4 if n=='hib' else 1.2,label=t)
door('eng','y',-27.6,0,M0,1.5,2.1,label='PRESSURE 27',m='cabin#d7a24a')
# ================================================================ mess and galley
p,f=cell('mess',-11.3,-1.9,0.,10.,M0,H29,[('x+',5.,1.2,2.1)],101,'x',26,2,1.5,cor=.40,skip='y+',free={'x-':[(1,9)],'y-':[(-10.5,-3)]},up=[m_pad,m_plain,m_pad,m_split],fix={'x+':{0:(m_ext,m_com)}})
with wl(p,'y+',-11.3,10.,M0): # the galley takes the whole wall
    W_=9.4; plate(p,0,W_,0,.10,CH); r=random.Random(8)
    for i in range(7):
        a,b=.05+i*W_/7,(i+1)*W_/7-.01; p.box(((a+b)/2,-.32,.49),(b-a-.012,.62,.78),WG if i%2 else WH,.012,1); p.box(((a+b)/2,-.638,.80),((b-a)*.5,.02,.03),'steel',.006,1); p.box(((a+b)/2,-.632,.42),(b-a-.10,.006,.003),CK,0)
    p.box((W_/2,-.33,.905),(W_,.68,.05),'steel',.012,2); p.box((W_/2,-.66,.862),(W_-.05,.012,.012),LB,0)
    p.box((W_/2,-.02,1.22),(W_,.05,.60),'cabin#c9d3d6',.0); [p.box((x*.30+.15,-.047,1.22),(.004,.004,.60),CH,0) for x in range(31)]; [p.box((W_/2,-.047,1.02+.2*k),(W_,.004,.004),CH,0) for k in range(3)]
    for i in range(6): a,b=.05+i*1.35,.05+(i+1)*1.35; p.box(((a+b)/2,-.20,1.93),(b-a-.014,.40,.74),WH,.014,1); p.box(((a+b)/2+.0,-.408,1.62),((b-a)*.36,.018,.022),'steel',.005,1)
    [plate(p,.02+W_*i/7,W_*(i+1)/7-.02,2.32,H29-.02,WG if i%3 else WH) for i in range(7)]; p.box((W_/2,-.02,2.30),(W_,.10,.06),CH,.01,1); p.box((W_/2,-.074,2.30),(W_,.006,.02),LB,0); wallrect(p,'y',.10,0,W_,0,H29,[],CK,.02); wallrect(p,'y',.0,0,W_,0,H29,[],None,.12,.12); p.colbox((W_/2,-.30,.48),(W_,.66,.96))
    p.box((4.1,-.36,1.545),(8.0,.05,.018),LA,0); [alight((-11.3+x,9.66,M0+1.52),9,1.6,.10) for x in(1.5,4.1,6.7)]
    # sink, tap, ovens, water
    p.box((2.0,-.34,.925),(.62,.46,.012),CH,.01,1); p.lathe([(.20,.0),(.19,-.16),(.0,-.17)],'steel',24,c=(2.0,-.34,.932),cap=False); p.torus((2.0,-.34,.932),.20,.010,'steel',28,6); p.tube([(2.0,-.10,.93),(2.0,-.10,1.20),(2.0,-.17,1.27),(2.0,-.27,1.25),(2.0,-.30,1.19)],.014,'steel',10,smoothn=4)
    for i in range(2): x=8.25+0*i; z=1.18+.52*i; p.box((x,-.30,z),(.96,.58,.48),CK,.02,2); p.box((x-.12,-.594,z),(.60,.012,.34),'PLAIN_0a0b0d_.12_0',.01,1); p.box((x-.12,-.615,z+.20),(.60,.03,.022),'steel',.006,1); p.box((x+.34,-.594,z+.08),(.16,.008,.10),'EMIT_c08a2a_1',0); [p.cyl((x+.34,-.60,z-.03-.09*k),.026,.02,'steel',14,'y') for k in range(2)]
    p.box((8.25,-.30,2.0),(.96,.56,.40),WG,.02,2)
    with p.at(4.35,-.30,.93): p.box((0,0,.26),(.46,.40,.52),WH,.03,3); p.box((0,-.205,.36),(.34,.01,.16),'SCR_sol_water',0,uvr=(0,0,1,1),face='-y'); [p.cyl((s*.09,-.225,.215),.014,.05,'steel',10) for s in(-1,1)]; p.box((0,-.23,.015),(.34,.12,.03),'grate',.004,1)
    K_.SCREENS.append('SCR_sol_water')
    [mug(f,(-0,0,0)) if 0 else None]
with wl(f,'y+',-11.3,10.,M0):
    for i in range(5): mug(f,(5.2+.13*i,-.20,.93),['PLAIN_c8622a_.4_0','PLAIN_2f7f86_.4_0','PLAIN_d9d5c8_.4_0','PLAIN_b8892f_.4_0','PLAIN_41474e_.4_0'][i],i*.9)
    f.lathe([(0,0),(.09,0),(.10,.02),(.10,.15),(.07,.19),(.02,.20),(.02,.225),(0,.23)],'steel',20,c=(3.0,-.36,.93)); f.tube([(3.09,-.36,1.02),(3.17,-.36,1.06),(3.17,-.36,1.12),(3.07,-.36,1.12)],.010,CK,7,smoothn=4); [screwtop(f,(5.95+.11*i,-.18,.93),.042,.15,['PLAIN_b98a3a_.5_0','PLAIN_7d2f22_.5_0','PLAIN_e2ddcf_.5_0','PLAIN_5d6b3a_.5_0'][i]) for i in range(4)]; f.box((6.7,-.36,.945),(.42,.28,.03),'wood',.01,2); f.box((6.62,-.36,.985),(.20,.10,.055),'PLAIN_b87d42_.8_0',.022,3); f.box((6.83,-.40,.965),(.24,.026,.010),'steel',.002,1)
    f.lathe([(0,0),(.055,0),(.075,.05),(.07,.11),(.05,.13),(0,.12)],'PLAIN_8a4a2a_.7_0',16,c=(1.1,-.26,.93)); leafy(f,(1.1,-.26,1.05),.14,9,'PLAIN_4a7a3a_.5_0',3,k=4)
# table: a long oval on two feet, eight seats
f.lathe([(0,0)],WG,3) if 0 else None
with f.at(-7.1,4.6,M0):
    OV=[(1.75*abs(cos(a))**.62*math.copysign(1,cos(a)),.62*abs(sin(a))**.62*math.copysign(1,sin(a))) for a in[2*pi*i/56 for i in range(56)]]; f.poly(OV,'wood#b9a283',.045,'z',.012); bmesh.ops.translate(f.bm,verts=list({v for F_ in list(f.bm.faces)[-170:] for v in F_.verts if abs((f.stack[-1].inverted()@v.co).z)<.06}),vec=(0,0,.715)); f.tube([(x*1.003,y*1.003,.737) for x,y in OV],.012,'steel',6,closed=True)
    for s in(-1,1): f.lathe([(.34,0),(.34,.02),(.10,.06),(.07,.12),(.07,.60),(.22,.70),(.22,.715)],CH,24,c=(s*.95,0,0))
    mug(f,(-.9,.30,.76),'PLAIN_2f7f86_.4_0',2.); mug(f,(.35,-.28,.76),'PLAIN_d9d5c8_.4_0',.4); paper(f,(.75,.18,.76),.4); f.lathe([(0,.0),(.14,.004),(.165,.02),(.16,.024),(0,.010)],'PLAIN_e2ddcf_.3_0',24,c=(-.25,.26,.76)); f.box((-.2,-.12,.768),(.30,.20,.014),CK,.004,1); f.box((-.2,-.12,.7755),(.27,.17,.002),'SCR_sol_tablet',0,uvr=(0,0,1,1),face='+z'); K_.SCREENS.append('SCR_sol_tablet')
    f.lathe([(.05,0),(.065,.02),(.075,.10),(.055,.17),(.05,.18)],'GLASS_jar',18,c=(1.15,-.05,.76)); f.box((1.15,-.05,.835),(.030,.030,.13),'corn' if 0 else 'PLAIN_c9962f_.6_0',.012,3) # one ear of corn in a jar: all of them know what it means
for i in range(8): sd=1 if i<4 else -1; seat(f'A_seat_mess{i}',-7.1+(-1.32+.88*(i%4)),4.6+sd*.98,M0,pi if sd>0 else 0,high=False,m='cloth#6a5a48' if i%3==0 else PAD2)
# the wall at the end: a picture as wide as the room, of a field in the evening. Under it a bench and shelves with what they brought
with wl(f,'x-',-11.22,0.,M0):
    f.box((5.,-.07,1.72),(5.2,.10,1.30),CK,.03,3); f.box((5.,-.124,1.72),(5.0,.006,1.14),'SCR_sol_home',0,uvr=(0,0,1,1),face='-y'); K_.SCREENS.append('SCR_sol_home')
    f.box((5.,-.32,.42),(5.4,.56,.10),PAD2,.04,3); f.box((5.,-.12,.72),(5.4,.12,.44),PAD2,.05,3); f.box((5.,-.32,.19),(5.3,.52,.36),WG,.01,1); [f.box((5.+(i-1)*1.8,-.585,.19),(1.6,.012,.28),WH,.006,1) for i in range(3)]; pillow(f,(3.1,-.24,.50),.44,.40,.16,'knit#8a4a34',.3); pillow(f,(6.9,-.22,.50),.42,.40,.16,'plaid',-.2); blanket(f,6.2,7.2,-.56,-.14,.475,'knit#c9b489',4,.10,.02,14,12) if 0 else None
    for x0 in(.5,8.1):
        with f.at(x0,0,0): zs=[1.10,1.52,1.94]; [f.box((.7,-.16,z),(1.4,.28,.03),'wood#a68c6c',.005,1) for z in zs]; [f.box((x,-.16,1.55),(.03,.28,1.0),WG,.004,1) for x in(0,1.4)]; [f.box((.7,-.292,z+.035),(1.38,.008,.02),'steel',0) for z in zs]
        if x0<1: books(f,(.56,-.17,1.115),9,0,4); books(f,(1.2,-.17,1.535),7,0,5); screwtop(f,(.75,-.17,1.535),.05,.14,'GLASS_jar'); f.lathe([(q_*sin(pi*i/9),-q_*cos(pi*i/9)) for i in range(10) for q_ in(.037,)],'leather#e8dcc4',16,c=(1.68,-.18,1.152)); photo(f,(.95,-.06,2.07),.22,.16,'farm'); photo(f,(1.45,-.06,2.08),.16,.20,'kids')
        else: books(f,(8.2,-.17,1.955),6,0,6); f.lathe([(0,0),(.06,0),(.085,.05),(.07,.13),(.045,.15),(.05,.165)],'PLAIN_3a5f72_.3_0',20,c=(8.75,-.17,1.535)); f.box((9.15,-.17,1.60),(.20,.14,.13),'wood',.01,2); f.box((9.15,-.17,1.668),(.17,.11,.004),'PLAIN_2c1c10_.6_0',0); f.lathe([(.0,.0),(.09,.0),(.10,.012),(.03,.03),(.012,.04),(.012,.18)],'brass',18,c=(8.45,-.17,1.115)); [f.torus((8.45,-.17,1.30),q,.004,'brass',26,5,'y') for q in(.05,.085)]; leafy(f,(8.9,-.17,1.16),.12,10,'PLAIN_55803e_.5_0',9,k=4); f.lathe([(0,0),(.05,0),(.065,.06),(.0,.055)],'PLAIN_8a4a2a_.7_0',14,c=(8.9,-.17,1.115))
f.box((-3.2,.45,M0+.55),(1.6,.62,1.1),WH,.02,1); f.box((-3.2,.45,M0+1.12),(1.64,.66,.04),'steel',.01,1); [f.box((-3.2+(i-.5)*.78,.765,M0+.56),(.70,.012,.92),WG,.008,1) for i in range(2)]; f.box((-3.2,.35,M0+1.16),(.5,.3,.04),'PLAIN_a86a34_.6_0',.01,1); [f.lathe([(0,0),(.035,.005),(.044,.03),(.036,.065),(0,.072)],m,12,c=(-3.33+.09*(i%4),.30+.09*(i//4),M0+1.18)) for i,m in enumerate(['PLAIN_a3281a_.3_0','PLAIN_b8862a_.3_0','PLAIN_9a2a1c_.3_0','PLAIN_7f8f34_.3_0','PLAIN_a3281a_.3_0','PLAIN_b8862a_.3_0'])] # apples from the growing room
# ================================================================ quarters: a passage, four cabins, a washroom, a small gymnasium
QX0,QX1=-10.8,-1.9
p,f=cell('hallq',QX0,QX1,-7.4,-5.8,M0,2.6,[('x+',-6.6,1.2,2.1),('y+',-9.4,.9,2.0),('y+',-6.3,.9,2.0),('y+',-3.25,.9,2.0),('y-',-9.4,.9,2.0),('y-',-6.3,.9,2.0),('y-',-3.25,.9,2.0)],111,'x',20,1,9,cor=.34,low=[m_plain,m_locker],up=[m_plain,m_pad],lampl=.9,pitch=1.8)
CAB=[('cab1',-10.8,-8.,-5.5,-.2,'y-'),('cab2',-7.7,-4.9,-5.5,-.2,'y-'),('cab3',-10.8,-8.,-13.,-7.7,'y+'),('cab4',-7.7,-4.9,-13.,-7.7,'y+')]
WHO=[('PLAIN_7d4a3a_.8_0','knit#7a3a2c','farm','OAK'),('PLAIN_3f5866_.8_0','plaid','sea','HALE'),('PLAIN_5d6b3a_.8_0','knit#55623c','dog','IVES'),('PLAIN_6a4a66_.8_0','quilt#b9a9c4','city','ROWAN')]
for i,(n,x0,x1,y0,y1,sd) in enumerate(CAB):
    dx=(x0+x1)/2; up_=sd=='y-'; p,f=cell(n,x0,x1,y0,y1,M0,2.6,[(sd,dx,.9,2.0)],120+i,'y',18,1,9,cor=.34,low=[m_plain,m_split],up=[m_plain,m_pad],free={'x-':[(y0,y1)],'x+':[(y0,y1)],('y+' if up_ else 'y-'):[(x0,x1)]},lampl=.8,pitch=2.6,guide=3); door(n,'y',-5.65 if up_ else -7.55,dx,M0,.9,2.0,win=False,label=f'CABIN {i+1}')
    Y=lambda t:(y1-t) if up_ else (y0+t); s=-1 if up_ else 1; col,bl,ph,nm=WHO[i]
    # bunk along the far wall, drawers under it, a shelf over it, curtain rail
    bx0,bx1=x0+.06,x1-.06; f.box((dx,Y(.52),M0+.24),(bx1-bx0,1.0,.48),WG,.02,1); [f.box((bx0+(bx1-bx0)*(j+.5)/3,Y(1.026),M0+.22),((bx1-bx0)/3-.03,.014,.34),WH,.01,1) for j in range(3)]; [f.box((bx0+(bx1-bx0)*(j+.5)/3,Y(1.045),M0+.32),(.22,.02,.02),'steel',.005,1) for j in range(3)]; f.box((dx,Y(.52),M0+.55),(bx1-bx0-.04,.94,.15),'ticking' if 0 else 'cloth#d8d6cf',.05,3); pillow(f,(bx0+.36,Y(.50),M0+.615),.42,.62,.14); 
    with f.at(0,0,0): blanket(f,min(Y(.06),Y(1.0)),max(Y(.06),Y(1.0)),0,1,0,bl) if 0 else None
    r=random.Random(i+3); K=[(r.uniform(3,9),r.uniform(3,9),r.uniform(0,6),r.uniform(.4,1)) for _ in range(6)]
    def bf(u,v): # blanket: folds, turned back at the head, hanging over the edge
        x=mixv(bx0+.80+.05*sin(v*5),bx1-.02,u); t=.05+1.16*v; w=sum(a*sin(k*x*1.9+l*t*2.3+o) for k,l,o,a in K)/3.; z=M0+.63+.035*(.5+.5*w)+(.05*max(0,1-u*9)); 
        if t>.98: z-=(t-.98)*1.5; t=.99+.012*sin(x*17+w*2)
        return (x,Y(t),z)
    f.grid(bf,34,26,bl,tile=.6 if bl!='plaid' else None)
    f.box((dx,Y(.05),M0+1.0),(bx1-bx0,.06,.9),PAD,.03,3); f.box((dx-.2,Y(.16),M0+1.52),(1.9,.26,.03),'wood#a68c6c',.005,1); books(f,(dx-1.05,Y(.17),M0+1.535),6,0,30+i); photo(f,(dx+.15,Y(.10),M0+1.70),.26,.19,ph,0 if up_ else pi); f.lathe([(.02,0),(.05,.03),(.055,.10),(.0,.11)],LA,14,c=(bx0+.12,Y(.12),M0+1.22)); alight((bx0+.16,Y(.26),M0+1.2),3,.12,.12)
    # desk, chair, terminal, locker, washstand
    wx='x-' if i%2 else 'x+'; X=x0 if wx=='x-' else x1; sx=1 if wx=='x-' else -1; dy=Y(2.55)
    with wl(f,wx,X+sx*.10,dy,M0): desk(f,-.75,.75,.58,legs=False); f.box((0,-.06,1.18),(1.0,.05,.60),CK,.015,2); f.box((0,-.089,1.18),(.94,.004,.53),'SCR_sol_cab'+str(i+1),0,uvr=(0,0,1,1),face='-y'); K_.SCREENS.append('SCR_sol_cab'+str(i+1)); mug(f,(.55,-.30,.74),r.choice(['PLAIN_c8622a_.4_0','PLAIN_2f7f86_.4_0']),1.); paper(f,(-.42,-.30,.74),.3+i,3,i); f.box((-.02,-.40,.75),(.42,.15,.018),CK,.004,1); [f.box((-.19+.032*a,-.45+.032*b,.762),(.026,.026,.008),'PLAIN_9aa4ab_.5_0',0) for a in range(13) for b in range(4)]; f.box((0,-.10,1.62),(1.5,.20,.03),'wood#a68c6c',.004,1); books(f,(-.7,-.10,1.635),5,0,50+i,.19); [f.lathe([(0,0),(.05,0),(.06,.06),(.0,.055)],'PLAIN_8a4a2a_.7_0',12,c=(.5,-.10,1.635)),leafy(f,(.5,-.10,1.69),.10,8,'PLAIN_55803e_.5_0',i,k=4)]
    seat(f'A_seat_cab{i+1}',X+sx*1.12,dy,M0,(pi/2 if sx>0 else -pi/2),high=False,m=['cloth#6a5a48','cloth#46505a','cloth#55603c','cloth#5a4a5c'][i])
    with wl(f,'x+' if wx=='x-' else 'x-',(x1 if wx=='x-' else x0)-sx*.10,Y(3.3),M0):
        f.box((0,-.28,1.05),(1.5,.56,2.1),WG,.015,1); [(f.box((q,-.566,1.08),(.72,.014,1.94),WH,.010,1),f.box((q+(.27 if q<0 else -.27),-.582,1.08),(.02,.024,.30),'steel',.005,1)) for q in(-.37,.37)]; f.box((-.37,-.5745,1.72),(.34,.003,.066),f'DECAL_{nm}',0,uvr=(0,0,1,1),face='-y'); f.tube([(.30,-.60,1.55),(.30,-.64,1.60),(.30,-.645,1.55)],.006,'steel',6); f.grid(lambda u,v:(.30+(u-.5)*(.16+.24*v),-.615-.035*sin(u*pi)-.02*sin(u*12)*v,1.56-.62*v),12,10,col); f.grid(lambda u,v:(.30+(u-.5)*(.16+.24*v),-.612-.03*sin(u*pi)-.02*sin(u*12)*v,1.56-.62*v),12,10,col,flip=True)
    [f.lathe([(.0,.0),(.05,.0),(.055,.03),(.05,.07),(.042,.10),(.042,.26),(.036,.26),(.036,.05)],'leather#6a5038',12,c=(x1-.35 if sx>0 else x0+.35-.0,Y(4.35)+q,M0+.005)) for q in(-.07,.07)]
# washroom
p,f=cell('wash',-4.6,QX1,-5.5,-.2,M0,2.6,[('y-',-3.25,.9,2.0)],131,'y',22,1,9,cor=.34,low=[m_plain],up=[m_plain],free={s:[(-6,6)] for s in('x-','x+','y+')},fl='walltile#8f9aa0',lampl=.9,pitch=1.6,upm='walltile#dfe6e8'); door('wash','y',-5.65,-3.25,M0,.9,2.0,win=False,label='WASHROOM')
for i,y in enumerate((-4.4,-3.2)): # basins
    with wl(f,'x-',-4.5,y,M0): f.box((0,-.26,.82),(1.0,.50,.10),'PLAIN_dfe2e0_.25_0',.03,3); f.lathe([(.19,.0),(.17,-.09),(0,-.11)],'PLAIN_c9d0d2_.15_0',24,c=(0,-.28,.874),cap=False); f.torus((0,-.28,.872),.19,.008,'steel',26,6); f.tube([(0,-.07,.87),(0,-.07,1.05),(0,-.13,1.10),(0,-.19,1.05)],.012,'steel',9,smoothn=4); f.box((0,-.03,1.50),(.90,.03,.74),CH,.01,1); f.box((0,-.048,1.50),(.84,.006,.68),'PLAIN_cdd6da_.03_1',0); f.box((0,-.06,1.92),(.86,.05,.05),LA,0); alight((-4.35,y,M0+1.9),7,.06,.8); screwtop(f,(.34,-.12,.87),.026,.13,'PLAIN_dfe2e0_.3_0',TEAL); f.lathe([(.028,0),(.032,.10),(.029,.10),(.025,.008),(0,.006)],'GLASS_jar',12,c=(-.34,-.14,.87)); [f.tube([(-.34,-.14,.88),(-.33+.02*s,-.14,1.06)],.004,m,6) for s,m in((1,ORG),(-1,TEAL))]; f.grid(lambda u,v:(-.62+.02*sin(v*5)+.22*u,-.12-.03*sin(u*pi),1.18-.55*v),6,10,'terry#c9d2d0'); f.tube([(-.65,-.10,1.19),(-.38,-.10,1.19)],.010,'steel',7)
for i,y in enumerate((-4.5,-3.3)): # stalls: a toilet that works without weight, a shower with a door of its own
    with wl(f,'x+',-2.0,y,M0):
        f.box((-.60,-.52,1.05),(.04,1.04,2.1),WG,.01,1); f.box((.60,-.52,1.05),(.04,1.04,2.1),WG,.01,1); f.box((0,-.52,2.12),(1.24,1.04,.04),CH,.01,1)
        if i==0: f.lathe([(.16,0),(.18,.05),(.17,.30),(.23,.40),(.24,.44),(.15,.45),(.12,.38)],'PLAIN_dfe2e0_.25_0',28,c=(0,-.52,0)); f.lathe([(.245,.45),(.25,.47),(.14,.475),(.135,.45)],CK,28,c=(0,-.52,0)); f.box((0,-.13,.62),(.50,.22,1.0),WG,.03,2); [f.tube([(s*.36,-.20,.62),(s*.36,-.60,.62),(s*.36,-.66,.55)],.016,YEL,8) for s in(-1,1)]; f.tube([(.20,-.24,.8),(.30,-.36,.72),(.28,-.40,.50),(.18,-.42,.42)],.020,'PLAIN_9aa4ab_.6_0',8,smoothn=4)
        else: f.lathe([(.50,0),(.52,.03),(.52,.05),(.46,.06),(.0,.045)],'PLAIN_dfe2e0_.25_0',36,c=(0,-.52,0)); f.lathe([(.50,.06),(.50,2.05)],'GLASS_shower',36,c=(0,-.52,0),cap=False,a0=-pi*.98,a1=-pi*.02); [f.torus((0,-.52,z),.50,.012,'steel',36,6) for z in(.07,2.05)]; f.tube([(0,-.06,1.2),(0,-.06,1.95),(0,-.20,2.0),(0,-.34,1.98)],.012,'steel',8,smoothn=4); f.lathe([(.02,.03),(.075,.0),(.07,-.01),(0,-.012)],'steel',18,c=(0,-.36,1.97)); f.box((0,-.05,1.18),(.18,.04,.26),CH,.01,1)
with wl(f,'y+',-3.25,-.32,M0): zs=rack(f,-1.2,1.2,.36,1.95,5); [sweater(f,(-.9+.42*j,-.18,z+.01),.30,m='terry#c9d2d0',n=2+(j+int(z*9))%3) for z in zs[1:4] for j in range(5)]; [screwtop(f,(-1.0+.12*j,-.18,zs[0]+.012),.04,.18,['PLAIN_dfe2e0_.3_0',TEAL,'PLAIN_b8892f_.4_0'][j%3]) for j in range(16)]
# gymnasium
p,f=cell('gym',-4.6,QX1,-13.,-7.7,M0,2.6,[('y+',-3.25,.9,2.0)],141,'y',22,1,9,cor=.34,low=[m_pad],up=[m_pad,m_plain],free={'x-':[(-13,-8)]},lampl=.9,pitch=2.4); door('gym','y',-7.55,-3.25,M0,.9,2.0,win=False,label='GYMNASIUM')
with f.at(-3.7,-11.2,M0): # treadmill with shoulder bungees
    f.box((0,0,.12),(.86,1.9,.20),CH,.04,3); f.box((0,.05,.225),(.56,1.6,.012),'rubberfloor#2c2f33',.004,1); [f.box((s*.37,.05,.235),(.10,1.7,.03),WG,.01,1) for s in(-1,1)]; [f.tube([(s*.40,-.70,.2),(s*.42,-.76,1.05),(s*.40,-.60,1.18),(s*.40,-.1,1.05)],.025,'steel',9,smoothn=4) for s in(-1,1)]; f.box((0,-.78,1.22),(.86,.10,.34),CK,.03,3,rot=(-.35,0,0)); f.box((0,-.722,1.24),(.62,.004,.26),'SCR_sol_run',0,uvr=(0,0,1,1),face='+y',rot=(-.35,0,0)); K_.SCREENS.append('SCR_sol_run'); [f.tube([(s*.36,.2,.25),(s*.24,.1,.7),(s*.15,.05,1.05)],.012,ORG,6) for s in(-1,1)]; f.torus((0,.05,1.05),.17,.03,PAD2,22,8)
with wl(f,'x+',-2.02,-11.4,M0): f.box((0,-.08,1.1),(.9,.14,2.0),CH,.02,2); [f.tube([(s*.36,-.17,.15),(s*.36,-.17,2.0)],.022,'steel',9) for s in(-1,1)]; f.tube([(-.62,-.32,1.35),(.62,-.32,1.35)],.016,'steel',9); [f.cyl((s*.52,-.32,1.35),.15,.06,CK,24,'x',.01) for s in(-1,1)]; f.box((0,-.62,.44),(.34,1.0,.10),PAD2,.035,3); [f.box((0,-.62+s*.36,.2),(.30,.06,.4),CH,.01,1) for s in(-1,1)]
[f.lathe([(q*sin(pi*i/10),-q*cos(pi*i/10)) for i in range(11)],m,20,c=(-4.2+.0,y,M0+q)) for q,y,m in((.14,-12.6,'leather#7a4a2a'),(.32,-8.5,TEAL))]
# ================================================================ sick bay
p,f=cell('med',1.9,11.,2.,10.,M0,H29,[('x-',6.,1.2,2.1)],151,'x',30,2,1.5,cor=.40,up=[m_plain,m_locker,m_plain,m_split],free={'x+':[(2,10)],'y+':[(6,11)],'y-':[(3,10)]},fix={'x-':{1:(m_ext,m_com)}})
with f.at(6.3,5.1,M0): # table that a scanner travels over
    f.lathe([(.42,0),(.42,.04),(.24,.10),(.20,.16),(.20,.50),(.34,.60)],WG,28); f.box((0,0,.70),(2.15,.74,.14),WH,.05,3); f.box((0,0,.80),(2.08,.66,.09),'cloth#7f979c',.035,3); pillow(f,(-.82,0,.83),.34,.50,.10,'cloth#e2e6e4'); [f.box((s*.0+.25*q,s2*.40,.72),(.05,.05,.10),'steel',.01,1) for s in(1,) for q in(-3,0,3) for s2 in(-1,1)]; [f.tube([(-.4,s*.42,.80),(-.35,s*.44,.98),(.45,s*.44,.98),(.5,s*.42,.80)],.013,'steel',8,smoothn=3) for s in(-1,1)]; [f.box((0,s*.385,.625),(2.0,.012,.03),LB,0) for s in(-1,1)]
sc_=Part('A_medscan',origin=(5.75,5.1,M0)); MV_.append(sc_); sc_.tube([(0,-.62*0+.72*cos(a),.80+.72*sin(a)) for a in[-.25+(pi+.5)*i/22 for i in range(23)]],.085,WH,12); sc_.tube([(-.06,.655*cos(a),.80+.655*sin(a)) for a in[-.1+(pi+.2)*i/22 for i in range(23)]],.012,LB,6); [sc_.box((0,s*.72,.40),(.20,.12,.72),WG,.03,2) for s in(-1,1)]; sc_.box((0,0,1.60),(.30,.34,.12),CK,.03,3); sc_.box((-.155,0,1.60),(.006,.26,.08),'EMIT_9fe8b0_1',0)
with p.at(6.3,5.1,M0+H29): p.lathe([(.0,.0),(.16,0),(.16,-.05),(.05,-.08),(.05,-.42)],WG,20); p.tube([(0,0,-.42),(.45,.2,-.50),(.62,.28,-.66)],.03,WG,9); p.lathe([(.05,.06),(.34,.02),(.36,-.03),(.32,-.05)],WH,30,c=(.62,.28,-.72)); p.lathe([(.32,-.045),(0,-.045)],LA,30,c=(.62,.28,-.72),cap=False); alight((6.92,5.38,M0+H29-.80),26,.5,.5)
with wl(f,'y-',9.9,2.10,M0): # pharmacy: glass doors, rows of bottles
    f.box((1.9,-.24,.46),(4.4,.48,.92),WH,.012,1); [f.box((-.3+.55*(i+.5)+.0,-.486,.48),(.52,.012,.78),WG,.008,1) for i in range(8)]; [f.box((-.3+.55*(i+.5),-.502,.76),(.18,.02,.02),'steel',.004,1) for i in range(8)]; f.box((1.9,-.25,.94),(4.46,.52,.04),'steel',.01,1); f.box((1.9,-.02,1.58),(4.4,.02,.92),CH,0); [f.box((x,-.17,1.58),(.03,.32,.94),WG,.004,1) for x in(-.3,.8,1.9,3.0,4.1)]; [f.box((1.9,-.17,z),(4.4,.30,.016),'GLASS_shelf' if 0 else WG,0) for z in(1.12,1.42,1.72,2.04)]; f.box((1.9,-.335,1.58),(4.36,.010,.90),'GLASS_cab',0); [f.box((x,-.345,1.58),(.02,.02,.90),'steel',0) for x in(.25,1.35,2.45,3.55)]; r=random.Random(7)
    for z in(1.128,1.428,1.728):
        x=-.24
        while x<4.0:
            q=r.uniform(.018,.034); x+=q+.006
            if r.random()<.86: screwtop(f,(x,-.17+r.uniform(-.05,.03),z),q,r.uniform(.07,.17),r.choice(['PLAIN_e6e8e4_.4_0','PLAIN_8a4a1a_.2_0','PLAIN_3a6a7a_.3_0','PLAIN_d8cfb8_.5_0','PLAIN_b83a2a_.4_0']),r.choice([CK,'PLAIN_e6e8e4_.4_0',TEAL]))
            x+=q+.006
    f.box((.5,-.26,.99),(.44,.30,.08),'steel',.01,1); [f.box((.36+.07*i,-.26,1.035),(.012,.20,.008),'steel',.002,1) for i in range(5)]; f.lathe([(0,0),(.05,0),(.06,.03),(.045,.12),(.03,.14),(.03,.30),(.05,.32),(0,.33)],WG,16,c=(3.3,-.26,.96)); f.box((2.3,-.24,1.0),(.40,.26,.08),WH,.02,2)
with wl(f,'x+',10.9,5.6,M0): # oxygen, monitors, terminal
    console(f,2.2,('SCR_sol_vital','SCR_sol_scan'),seed=77); [f.cyl((-1.7+.25*i,-.05,1.35),.05,.05,'PLAIN_dfe2e0_.3_0',18,'y',.008) for i in range(3)]; [f.cyl((-1.7+.25*i,-.085,1.35),.022,.03,['PLAIN_2f8a4a_.4_0','PLAIN_d6a52c_.4_0','PLAIN_9aa4ab_.4_0'][i],12,'y') for i in range(3)]; f.tube([(-1.7,-.10,1.33),(-1.7,-.16,1.0),(-1.55,-.18,.8),(-1.5,-.14,1.1)],.009,'PLAIN_7fae8a_.5_0',7,smoothn=4); [f.lathe([(0,0),(.09,0),(.10,.03),(.10,.80),(.06,.90),(.03,.92),(.03,.98)],m,18,c=(-2.3-.24*i,-.16,.04)) for i,m in enumerate(('PLAIN_2f7a44_.4_0','PLAIN_dfe2e0_.4_0'))]
seat('A_seat_med',9.5,5.6,M0,-pi/2,high=False)
# isolation booth: glass on two sides, its own door and bed
for (a,b) in(((7.9,6.7),(11.,6.7)),((7.9,6.7),(7.9,10.))):
    L=hypot(b[0]-a[0],b[1]-a[1]); c=((a[0]+b[0])/2,(a[1]+b[1])/2); ax=a[1]==b[1]; D=lambda l,w,h:(l,w,h) if ax else (w,l,h)
    p.box((*c,M0+.45),D(L,.10,.90),WG,.01,1); p.box((*c,M0+2.5),D(L,.10,.80),WG,.01,1); p.colbox((*c,M0+1.45),D(L,.12,2.9)) if ax else (p.colbox((7.9,7.05,M0+1.45),(.12,.7,2.9)),p.colbox((7.9,9.3,M0+1.45),(.12,1.4,2.9)),p.colbox((7.9,8.,M0+2.5),(.12,1.3,.8)))
    f.box((*c,M0+1.5),D(L,.014,1.2),'GLASS_booth',0); [p.box((mixv(a[0],b[0],t),mixv(a[1],b[1],t),M0+1.45),(.10,.10,2.9),CH,.012,1) for t in(0,.5,1)]; p.box((*c,M0+.93),D(L,.12,.04),YEL,.004,1)
f.box((9.9,8.5,M0+.32),(1.7,.80,.64),WG,.03,2); f.box((9.9,8.5,M0+.70),(1.66,.76,.14),'cloth#7f979c',.05,3); pillow(f,(10.45,8.5,M0+.76),.32,.5,.10,'cloth#e2e6e4'); f.box((9.4,9.86,M0+1.5),(1.2,.08,.7),CK,.02,2); f.box((9.4,9.818,M0+1.5),(1.12,.004,.62),'SCR_sol_iso',0,uvr=(0,0,1,1),face='-y'); K_.SCREENS+= ['SCR_sol_iso']
# ================================================================ hibernation: six berths, tilted, three to a side
p,f=cell('hib',1.9,11.3,-13.,1.8,M0,H29,[('x-',-5.6,1.4,2.1)],161,'y',22,1,2.6,cor=.44,up=[m_pad,m_plain,m_split],free={'x+':[(-13,2)],'x-':[(-13,-7),(-4,2)],'y+':[(2,11)],'y-':[(2,11)]},guide=9)
BR=[]
for i in range(6):
    sd=1 if i<3 else -1; x=9.35 if sd>0 else 3.85; y=[-1.0,-5.6,-10.2][i%3] if sd>0 else [-.9,-9.0,-11.9][i%3]; BR.append((x,y,sd))
def berth(i,x,y,sd):
    """capsule on a plinth, foot towards the aisle, head at the wall and raised by 18 degrees. Lid: a clear shell with a white spine, hinged on the side away from the door"""
    rz=-pi/2 if sd>0 else pi/2; T=.31; f=fu_h
    with f.at(x,y,M0,rz=rz): # local: y from head (+) to foot (-)... head at +y? after the turn head lies outboard
        f.box((0,-.05,.10),(1.05,2.3,.20),CH,.03,2); f.box((0,-.05,.17),(1.07,2.32,.022),LB,0); f.lathe([(.34,.2),(.26,.30),(.26,.46),(.40,.62)],WG,28,c=(0,-.35,0)); f.box((0,.72,.52),(.56,.30,.66),WG,.05,3)
        with f.at(0,0,.82,rx=T):
            f.grid(lambda u,v:(lambda a,t:((.44*abs(cos(a))**.7*math.copysign(1,cos(a)))*(1-.35*abs(2*t-1)**6),-1.12+2.24*t,-.30*abs(sin(a))**.8*(1-.45*abs(2*t-1)**5)))(pi*u,v),24,26,WH); f.grid(lambda u,v:(lambda a,t:((.39*cos(a))*(1-.35*abs(2*t-1)**6),-1.06+2.12*t,-.22*abs(sin(a))**.8*(1-.45*abs(2*t-1)**5)+.012*sin(t*44)*sin(a)))(pi*u,v),20,40,PAD2,flip=True)
            f.tube([(q*.45*(1-.35*abs(2*t-1)**6),-1.12+2.24*t,.0) for q,ts in((1,[k/20 for k in range(21)]),(-1,[1-k/20 for k in range(21)])) for t in ts],.035,CH,8,closed=True); f.tube([(q*.40*(1-.35*abs(2*t-1)**6),-1.05+2.10*t,.012) for q,ts in((1,[k/20 for k in range(21)]),(-1,[1-k/20 for k in range(21)])) for t in ts],.009,LB,6,closed=True); pillow(f,(0,.80,-.17),.36,.26,.09,'cloth#7f8a90'); [f.box((0,.42-.5*k,-.155),(.52,.05,.012),'PLAIN_9c3a1c_.85_0',.004,1) for k in range(3)]
            f.box((0,-1.22,.02),(.52,.10,.34),WG,.03,2); f.box((0,-1.274,.05),(.44,.008,.22),f'SCR_sol_berth{i+1}',0,uvr=(0,0,1,1),face='-y'); K_.SCREENS.append(f'SCR_sol_berth{i+1}'); [f.cyl((-.17+.085*k,-1.274,-.10),.016,.014,['EMIT_9fe8b0_1','EMIT_9fd4ff_3',ORG,TEAL,REDP][k],10,'y') for k in range(5)]
            empty(f'P_berth{i+1}',tuple(f.stack[-1]@V((0,0,-.10))),tuple((f.stack[-1].to_3x3()).to_euler()))
        for k,(q,m) in enumerate((( .030,'PLAIN_a7b0b8_.35_0'),(.022,'PLAIN_c5763a_.4_0'),(.022,'PLAIN_4f8aa8_.4_0'),(.016,'rubber'))): s=-.21+.14*k; f.tube([(s,.82,.7),(s,1.02,.62),(s,1.16,.9),(s,1.20,1.8),(s,1.20,H29-.35)],q,m,8,smoothn=4)
        f.box((0,1.20,1.55),(.74,.10,.5),CH,.02,2); [gauge(f,(-.2+.2*k,1.13,1.62),.05) for k in range(3)]; f.box((0,1.145,1.42),(.5,.006,.06),'EMIT_9fe8b0_1',0); f.colbox((0,0,.6),(1.0,2.5,1.2)); f.box((0,-1.18,.262),(.34,.006,.0663),f'DECAL_BERTH {i+1}^',0,uvr=(0,0,1,1),face='-y')
    # lid
    M_=M.Translation((x,y,M0))@Euler((0,0,rz)).to_matrix().to_4x4()@M.Translation((0,0,.82))@Euler((T,0,0)).to_matrix().to_4x4(); L=Part(f'A_berthlid{i+1}',origin=tuple(M_@V((.45,0,.02))),rot=tuple(M_.to_euler())); MV_.append(L)
    with L.at(-.45,0,-.02):
        sh=lambda a,t,r=1.:((.43*r*abs(cos(a))**.8*math.copysign(1,cos(a)))*(1-.35*abs(2*t-1)**6),-1.10+2.20*t,.04+.40*r*abs(sin(a))**.75*(1-.55*abs(2*t-1)**4))
        for t0,t1 in((.12,.60),(.64,.92)): L.grid(lambda u,v:sh(pi*u,mixv(t0,t1,v)),22,12,'GLASS_berth')
        for t0,t1 in((0,.12),(.60,.64),(.92,1.)): L.grid(lambda u,v:sh(pi*u,mixv(t0,t1,v),1.01),22,5,WH); L.grid(lambda u,v:sh(pi*u,mixv(t0,t1,v),.985),22,5,PAD,flip=True)
        for q in(0,1): L.tube([sh(.03 if q==0 else pi-.03,k/20,1.0) for k in range(21)],.030,WH,8)
        for t in(.12,.60,.64,.92): L.tube([sh(pi*k/20,t,1.0) for k in range(21)],.012,CH,6)
        L.tube([(-.47,-.18,.06),(-.52,-.18,.09),(-.52,.18,.09),(-.47,.18,.06)],.012,YEL,8); [L.box((.45,q,.03),(.07,.12,.05),'steel',.01,1) for q in(-.7,0,.7)]; L.box((0,.28+.0,.455),(.20,.10,.03),CK,.01,1)
fu_h=f
for i,(x,y,sd) in enumerate(BR): berth(i,x,y,sd)
with wl(f,'y+',6.6,1.7,M0): console(f,2.8,('SCR_sol_sleep','SCR_sol_wake'),seed=163)
seat('A_seat_hib',6.6,.42,M0,0,high=False)
with wl(f,'y-',6.6,-12.9,M0): # brine tanks and pumps behind a grille
    [tank(f,(-1.8+.72*i,-.42,.12),.30,1.85,['PLAIN_dfe2e0_.35_0','PLAIN_4f7f96_.4_0','PLAIN_dfe2e0_.35_0','PLAIN_c5763a_.4_0','PLAIN_dfe2e0_.35_0','PLAIN_4f7f96_.4_0'][i]) for i in range(6)]; [f.tube([(-1.8+.72*i,-.42,1.95),(-1.8+.72*i,-.42,2.2),(-1.8+.72*i+.36,-.42,2.32)],.03,'steel',8) for i in range(6)]; f.tube([(-2.2,-.42,2.34),(2.4,-.42,2.34)],.045,'steel',10); f.box((0,-.42,.06),(4.7,.84,.12),CH,.02,1); [wheel(f,(-1.44+.72*i,-.46,2.2),.07) for i in range(3)]; [gauge(f,(-1.8+.72*i,-.735,1.3),.05) for i in range(6)]
for i in range(2): fan(f'hib{i}',(4.4+4.4*i,-6.,M0+H29-.10),.30,'z',260,'hib'); p.torus((4.4+4.4*i,-6.,M0+H29-.10),.33,.03,CH,28,7)
# ================================================================ laboratories
p,f=cell('lab',1.9,11.3,-27.,-13.2,M0,H29,[('x-',-20.,1.2,2.1)],171,'y',30,2,1.6,cor=.40,up=[m_plain,m_split,m_plain,m_vent],free={'x+':[(-27,-13)],'y+':[(3,11)],'y-':[(3,11)]},fix={'x-':{0:(m_ext,m_com)}})
def bench(f,x0,x1): f.box(((x0+x1)/2,-.36,.44),(x1-x0,.70,.88),WG,.012,1); n=round((x1-x0)/.7); [f.box((x0+(x1-x0)*(i+.5)/n,-.716,.47),((x1-x0)/n-.03,.012,.76),WH,.008,1) for i in range(n)]; [f.box((x0+(x1-x0)*(i+.5)/n,-.732,.76),(.2,.02,.02),'steel',.004,1) for i in range(n)]; f.box(((x0+x1)/2,-.37,.90),(x1-x0+.02,.76,.045),'PLAIN_24282d_.30_0',.012,2); f.box(((x0+x1)/2,-.745,.862),(x1-x0-.05,.008,.012),LB,0)
def scope(f,c,rz=0):
    with f.at(*c,rz=rz): f.box((0,.02,.02),(.20,.26,.04),CK,.015,2); f.tube([(0,.11,.03),(0,.12,.22),(0,.06,.34),(0,-.02,.36)],.028,WH,10,smoothn=4); f.box((0,-.02,.13),(.17,.15,.014),CK,.004,1); f.lathe([(.030,0),(.034,.03),(.026,.07)],'steel',16,c=(0,-.02,.24)); [f.cyl((.018*cos(a),-.02+.018*sin(a),.215),.008,.05,'steel',8) for a in(0,2.1,4.2)]; f.cyl((0,-.08,.42),.020,.16,CK,14,'z',rot=(.7,0,0)); f.cyl((0,-.02,.105),.02,.02,LA,12); [f.cyl((s*.05,.11,.14),.022,.03,'steel',14,'x') for s in(-1,1)]; f.box((.0,.13,.45),(.18,.02,.13),'SCR_sol_micro',0,uvr=(0,0,1,1),face='-y')
with wl(f,'x+',11.2,-20.1,M0): # long bench by the outer wall; x runs aft
    bench(f,-6.2,1.0); scope(f,(-5.5,-.40,.923)); scope(f,(-4.8,-.38,.923),.3); f.box((-3.6,-.30,1.16),(1.0,.44,.48),WH,.03,3); f.box((-3.75,-.524,1.18),(.56,.008,.32),'SCR_sol_spec',0,uvr=(0,0,1,1),face='-y'); [f.cyl((-3.28,-.53,1.30-.10*k),.024,.03,CK,14,'y') for k in range(3)]; f.lathe([(.0,.0),(.20,0),(.22,.03),(.22,.20),(.18,.26),(0,.27)],WG,28,c=(-2.5,-.36,.923)); f.lathe([(.15,.262),(.14,.275),(0,.28)],'PLAIN_0a0b0d_.12_0',24,c=(-2.5,-.36,.923)); K_.SCREENS+=['SCR_sol_spec','SCR_sol_micro']
    r=random.Random(5)
    for k in range(9): # flasks and tubes
        x=-1.9+.19*k; q=['PLAIN_4f9ac8_.15_0','PLAIN_c88a2a_.15_0','PLAIN_5aa868_.15_0'][k%3]
        if k%3: f.lathe([(0,.0),(.055,.0),(.06,.012),(.02,.11),(.018,.17),(.024,.175)],'GLASS_flask',16,c=(x,-.36+.12*sin(k*2),.923)); f.lathe([(0,.003),(.053,.003),(.044,.045),(0,.045)],q,14,c=(x,-.36+.12*sin(k*2),.923))
        else: f.box((x,-.30,.985),(.15,.06,.016),'steel',.003,1); f.box((x,-.30,.93),(.15,.06,.012),'steel',.003,1); [f.lathe([(0,0),(.008,.004),(.008,.11)],'GLASS_flask',8,c=(x-.055+.022*j,-.30,.935)) for j in range(6)]; [f.cyl((x-.055+.022*j,-.30,.965),.0065,.05,q,8) for j in range(6)]
    f.box((-2.6,-.12,1.62),(7.0,.26,.03),WG,.005,1); [f.lathe([(0,0),(.06,0),(.065,.02),(.065,.20),(.05,.23)],'GLASS_jar',14,c=(-5.8+.26*k,-.12,1.635)) for k in range(14)]; [f.lathe([(0,0),(.045,.01),(.05,.05),(.03,.09+.02*sin(k)),(0,.10)],['PLAIN_8a5a3a_.8_0','PLAIN_5a6a72_.7_0','PLAIN_a8462a_.8_0','PLAIN_c9b489_.8_0','PLAIN_3a3a40_.5_0'][k%5],7,c=(-5.8+.26*k,-.12,1.64),smooth=False) for k in range(14)]; f.box((-2.6,-.25,1.60),(6.9,.012,.014),LA,0); [alight((10.95,-20.1+x,M0+1.58),8,.08,1.8) for x in(1.,3.5,5.8)]
with wl(f,'x+',11.2,-24.2,M0): # glove box: nothing alive goes past this glass
    f.box((0,-.52,.40),(2.3,1.0,.80),WG,.02,1); f.box((0,-.10,1.35),(2.3,.16,1.1),WH,.03,2); f.box((0,-.52,1.92),(2.3,1.0,.10),WH,.03,2); f.box((0,-.52,.84),(2.3,1.0,.06),'steel',.01,1); [f.box((s*1.13,-.52,1.38),(.06,1.0,1.06),WH,.015,1) for s in(-1,1)]; f.box((0,-.99,1.42),(2.2,.014,.98),'GLASS_glove',0); f.box((0,-.60,1.86),(2.0,.5,.02),LA,0); alight((10.55,-24.2,M0+1.83),9,.4,1.8)
    for x in(-.62,-.26,.30,.66): f.torus((x,-1.0,1.18),.115,.018,CK,24,7,'y'); f.grid(lambda u,v,x=x:(x+(.10-.035*v)*cos(2*pi*u)+.03*sin(v*3),-.985+.42*v,1.18-.10*v+(.10-.035*v)*sin(2*pi*u)+.004*sin(v*40)),14,12,'rubber#3a3d42',closed_u=True)
    f.lathe([(.0,0),(.11,.01),(.13,.06),(.09,.13),(.03,.17),(0,.17)],'PLAIN_7a4a8a_.4_0',9,c=(.05,-.45,.87),smooth=False); f.box((.8,-.5,.95),(.36,.3,.16),CK,.02,2); f.box((-1.0,-.45,1.02),(.12,.3,.30),WG,.01,1); empty('P_glove',(10.75,-24.2,M0+.9))
with wl(f,'y-',7.2,-26.9,M0): # specimen cabinets, sealed, each with a light of its own
    for i in range(5):
        x=-2.6+1.15*i; f.box((x,-.26,1.10),(1.10,.50,2.16),WG,.02,1); f.box((x,-.514,1.38),(.90,.012,1.30),CK,.01,1); f.box((x,-.522,1.38),(.80,.008,1.20),'GLASS_cab',0); [f.box((x,-.40,.86+.40*k),(.82,.20,.014),'steel',0) for k in range(3)]; f.box((x,-.505,.40),(.92,.02,.50),WH,.01,1); f.box((x+.36,-.53,.62),(.10,.02,.05),'EMIT_9fe8b0_1' if i!=3 else 'EMIT_a3180f_1',0); r=random.Random(i)
        for k in range(3):
            for j in range(3):
                c=(x-.26+.26*j,-.42,.87+.40*k); t=r.random()
                if t<.5: f.lathe([(0,0),(.05,.005),(.07,.05),(.05,.11),(.02,.14),(0,.14)],r.choice(['PLAIN_8a5a3a_.8_0','PLAIN_5a6a72_.7_0','PLAIN_a8462a_.8_0','PLAIN_6a8a8a_.4_0','PLAIN_b8a24a_.6_0']),6,c=c,smooth=False,rot=(r.uniform(-.2,.2),0,r.uniform(0,3)))
                else: f.lathe([(0,0),(.05,0),(.052,.17),(.03,.20)],'GLASS_jar',12,c=c); leafy(f,(c[0],c[1],c[2]+.01),.05,5,r.choice(['PLAIN_4f7f35_.5_0','PLAIN_7a3a44_.5_0']),j+k,k=3)
with wl(f,'y+',7.2,-13.3,M0): # recorders and scan monitors
    console(f,2.7,('SCR_sol_geo','SCR_sol_atmo'),seed=177)
    for i in range(3): x=2.0+.66*i; f.box((x,-.32,1.05),(.62,.62,2.10),CK,.015,1); [(f.box((x,-.635,.22+.115*k),(.54,.014,.095),'PLAIN_2c3036_.5_0',.004,1),[f.box((x-.20+.05*j,-.645,.22+.115*k),(.012,.004,.012),['EMIT_9fe8b0_1','EMIT_9fd4ff_3','EMIT_c08a2a_1','PLAIN_16181b_.5_0'][(k*5+j*3+i)%4],0) for j in range(5)],f.box((x+.14,-.645,.22+.115*k),(.18,.004,.05),'PLAIN_0b0d10_.9_0',0)) for k in range(16)]
seat('A_seat_lab0',7.2,-14.6,M0,0,high=False); seat('A_seat_lab1',9.95,-15.2,M0,-pi/2,high=False)
with f.at(6.6,-20.6,M0): # island: sieve table, rock saw, globes of the four worlds
    f.box((0,0,.44),(1.3,4.6,.88),WG,.015,1); [f.box((s*.657,-2.3+4.6*(i+.5)/6,.46),(.012,.72,.74),WH,.008,1) for s in(-1,1) for i in range(6)]; [f.box((s*.675,-2.3+4.6*(i+.5)/6,.74),(.02,.2,.02),'steel',.004,1) for s in(-1,1) for i in range(6)]; f.box((0,0,.90),(1.38,4.7,.045),'PLAIN_24282d_.30_0',.012,2); f.colbox((0,0,.47),(1.4,4.7,.94))
    for i,(m,q,y) in enumerate((('PLAIN_6a3a24_.5_0',.13,1.9),('PLAIN_c9a9c8_.3_0',.17,1.45),('PLAIN_2f8f9a_.3_0',.16,1.0),('PLAIN_cfe0f2_.2_0',.12,.60))): f.lathe([(q*sin(pi*k/14),-q*cos(pi*k/14)) for k in range(15)],m,26,c=(.1,y,.98+q)); f.lathe([(.07,0),(.075,.02),(.02,.05),(.015,.08)],'brass',16,c=(.1,y,.923)); i==1 and f.lathe([(q*1.35,-.002),(q*2.0,-.002),(q*2.0,.002),(q*1.35,.002)],'PLAIN_d8b9d0_.4_0',44,c=(.1,y,.98+q),rot=(.35,0,0),cap=False)
    f.box((-.15,-1.6,.97),(.8,.9,.10),CH,.02,2); f.cyl((-.15,-1.6,1.10),.17,.006,'steel',32,'x'); f.box((-.15,-1.45,1.12),(.22,.5,.14),ORG,.03,3); [f.lathe([(0,0),(.05,.01),(.07,.05),(.04,.10),(0,.11)],['PLAIN_8a5a3a_.8_0','PLAIN_5a6a72_.7_0','PLAIN_a8462a_.8_0'][k%3],7,c=(.42,-2.0+.22*k,.923),smooth=False) for k in range(5)]; f.box((0,-.35,.99),(.9,.60,.10),WH,.02,2); [f.box((-.36+.09*k,-.35,1.045),(.07,.5,.012),['PLAIN_8a5a3a_.8_0','PLAIN_a8462a_.8_0','PLAIN_c9b489_.8_0','PLAIN_3a3a40_.6_0'][k%4],0) for k in range(9)]
with f.at(2.32,-24.0,M0,rz=pi/2): # cold cabinets and a rack for cores along the inner wall; y+ is towards the wall behind
    for i in range(4): x=-2.1+1.12*i; f.box((x,0,1.0),(1.06,.66,2.0),WH,.03,2); f.box((x,-.336,1.12),(.96,.012,1.62),WG,.012,1); f.box((x,-.345,1.45),(.62,.006,.62),'PLAIN_0b1218_.12_0',0); f.tube([(x+.40,-.345,.80),(x+.40,-.395,.82),(x+.40,-.395,1.12),(x+.40,-.345,1.14)],.011,'steel',7); f.box((x-.2,-.345,.42),(.28,.004,.0546),'DECAL_'+['CORES','WATER','SOIL','AIR'][i],0,uvr=(0,0,1,1),face='-y'); [f.cyl((x-.36+.05*k,-.345,1.86),.010,.008,'EMIT_9fe8b0_1' if k<2 else 'EMIT_c08a2a_1',8,'y') for k in range(3)]
    f.colbox((-.42,0,1.0),(4.5,.7,2.0))
with f.at(2.36,-16.1,M0,rz=pi/2): # drill cores in their trays, one shelf to a world
    zs=rack(f,-1.9,1.9,.62,2.1,4); r=random.Random(31); f.colbox((0,-.31,1.05),(3.85,.66,2.1))
    for j,z in enumerate(zs):
        for i in range(9): x=-1.7+.42*i; f.box((x,-.31,z+.035),(.38,.56,.05),'PLAIN_8d949a_.5_0',.006,1); [f.cyl((x-.12+.12*k,-.31,z+.085),.045,r.uniform(.34,.52),r.choice([['PLAIN_7a4a2f_.85_0','PLAIN_9a5a3a_.85_0'],['PLAIN_8a7a94_.8_0','PLAIN_b8a0b4_.8_0'],['PLAIN_4a6a5a_.8_0','PLAIN_6a7a5a_.8_0'],['PLAIN_b8c8d4_.4_0','PLAIN_9ab0c4_.4_0']][j%4]),9,'y') for k in range(3)]
with f.at(4.35,-24.6,M0): # work table with a tray of sand and the rover's sampling arm in it, for practice
    f.box((0,0,.42),(1.2,2.2,.84),WG,.02,1); f.box((0,0,.86),(1.3,2.3,.05),'steel',.01,1); [f.box((sx*.6,0,.96),(.04,2.2,.18),CH,.006,1) for sx in(-1,1)]; [f.box((0,sy*1.08,.96),(1.2,.04,.18),CH,.006,1) for sy in(-1,1)]; f.grid(lambda u,v:(-.58+1.16*u,-1.06+2.12*v,.955+.035*sin(u*7+v*3)*cos(v*9-u*2)),14,24,'sand#b08a64'); f.lathe([(.12,0),(.12,.06),(.07,.10),(.07,.20)],ORG,20,c=(0,.7,.96)); f.tube([(0,.7,1.14),(0,.45,1.52),(.02,-.05,1.44),(.03,-.22,1.08)],.032,WH,10); [f.lathe([(.05,-.03),(.05,.03)],CK,14,'x',c=c) for c in((0,.45,1.52),(.02,-.05,1.44))]; [f.lathe([(0,0),(.05,.01),(.07,.05),(.04,.09),(0,.10)],'PLAIN_7a5a44_.85_0',7,c=c,smooth=False) for c in((-.3,-.6,.95),(.32,-.2,.94),(-.25,.2,.95))]; f.colbox((0,0,.5),(1.3,2.3,1.0))
# ================================================================ life support and the growing room
p,f=cell('life',-11.3,-1.9,-27.,-13.2,M0,H29,[('x+',-20.,1.2,2.1)],181,'y',18,1,1.6,cor=.40,up=[m_plain,m_pipes,m_split],low=[m_pipes,m_vent,m_plain],free={'x-':[(-27,-13)],'y+':[(-11,-3)],'y-':[(-11,-3)]},fix={'x+':{0:(m_ext,m_com),1:(None,scrn('SCR_sol_air'))}},fl='tread#aab2ba')
r=random.Random(4)
for k,x in enumerate((-10.55,-8.55,-6.55)): # three rows of racks, four floors each
    for j,yc in enumerate((-16.4,-19.6,-22.8)):
        f.box((x,yc,M0+.10),(.92,2.9,.20),CH,.02,1); [f.box((x+sx*.43,yc+sy*1.42,M0+1.25),(.05,.05,2.4),'PLAIN_dfe2e0_.35_0',.006,1) for sx in(-1,1) for sy in(-1,1)]
        for q in range(3):
            z=M0+.24+.76*q; kind=(k+j+q)%4
            with f.at(x,yc,z,rz=pi/2): vegbox(f,(-.70,0,0),1.36,.80,kind,k*9+j*3+q); vegbox(f,(.70,0,0),1.36,.80,(kind+1)%4 if q==1 else kind,k*9+j*3+q+50)
            f.box((x,yc,z+.70),(.80,2.7,.035),WG,.006,1); [f.box((x+s*.2,yc,z+.678),(.05,2.6,.012),'EMIT_ffe2ea_5',0) for s in(-1,1)]; alight((x,yc,z+.66),20,.6,2.4,col=(1,.86,.90))
        f.tube([(x+.40,yc-1.45,M0+.18),(x+.40,yc-1.45,M0+2.5)],.016,'PLAIN_4f8aa8_.4_0',7)
        f.colbox((x,yc,M0+1.25),(.94,2.95,2.5))
for x in(-10.55,-8.55,-6.55): f.tube([(x+.40,-24.6,M0+2.52),(x+.40,-14.6,M0+2.52)],.03,'PLAIN_4f8aa8_.4_0',9)
with wl(f,'y-',-3.4,-26.9,M0): # oxygen makers and scrubbers with fans behind their grilles; x runs to port
    for i in range(3):
        x=.55+1.25*i; f.box((x,-.42,1.05),(1.15,.80,2.06),WG,.02,1); f.lathe([(.38,0),(.40,.03),(.36,.05)],CH,30,c=(x,-.82,1.42),rot=(pi/2,0,0)); f.cyl((x,-.822,1.42),.36,.01,'PLAIN_0b0d10_.9_0',28,'y'); [f.torus((x,-.885,1.42),q,.005,'steel',26,4,'y') for q in(.10,.20,.30)]; [f.box((x,-.885,1.42),(.70,.006,.010),'steel',0,rot=(0,a,0)) for a in(0,pi/4,pi/2,3*pi/4)]; f.box((x,-.826,.60),(.9,.014,.54),WH,.01,1); f.box((x-.2,-.836,.70),(.36,.006,.18),f'SCR_sol_o2',0,uvr=(0,0,1,1),face='-y'); [f.cyl((x+.15+.09*k,-.84,.72),.02,.02,['EMIT_9fe8b0_1','EMIT_c08a2a_1',REDP][k],12,'y') for k in range(3)]; f.tube([(x-.3,-.42,2.08),(x-.3,-.42,2.5),(x-.3,-.05,2.6)],.07,'foil#c9ced2',12,smoothn=4)
        fan(f'life{i}',(-3.4-x,-26.9+.855,M0+1.42),.33,'y',420+90*i,'life')
    K_.SCREENS.append('SCR_sol_o2')
    [tank(f,(4.6+.78*i,-.40,.10),.34,2.0,['PLAIN_4f7f96_.4_0','PLAIN_dfe2e0_.35_0','PLAIN_4f7f96_.4_0','PLAIN_7f8f5a_.4_0'][i]) for i in range(4)]; f.tube([(4.4,-.40,2.28),(7.4,-.40,2.28)],.05,'steel',10); [f.tube([(4.6+.78*i,-.40,2.08),(4.6+.78*i,-.40,2.28)],.035,'steel',8) for i in range(4)]; [wheel(f,(4.99+.78*i,-.47,2.28),.075) for i in range(3)]; [gauge(f,(4.6+.78*i,-.755,1.35),.055) for i in range(4)]
with wl(f,'y+',-8.8,-13.3,M0): console(f,2.5,('SCR_sol_water','SCR_sol_grow'),seed=187); f.box((2.4,-.30,.46),(1.8,.60,.92),WG,.012,1); f.box((2.4,-.30,.935),(1.84,.64,.03),'steel',.008,1); [f.lathe([(0,0),(.07,0),(.09,.10),(.082,.10),(.06,.01)],'PLAIN_8a4a2a_.7_0',12,c=(1.75+.24*k,-.30,.95)) for k in range(5)]; [leafy(f,(1.75+.24*k,-.30,1.03),.08,7,'PLAIN_5f8f3f_.5_0',k,k=4) for k in range(5)]; f.lathe([(0,0),(.09,0),(.10,.16),(.03,.20),(.028,.25)],'PLAIN_2f7f86_.4_0',14,c=(3.05,-.32,.95)); f.tube([(3.12,-.32,1.02),(3.28,-.32,1.16)],.012,'PLAIN_2f7f86_.4_0',7)
seat('A_seat_life',-8.8,-14.6,M0,0,high=False)
for k,(x,y,h) in enumerate(((-3.0,-25.0,.62),(-3.0,-24.2,.62),(-3.7,-24.6,.62),(-3.3,-24.6,1.24))): # sacks of substrate
    f.poly(rrect(.72,.42,.14,5),'canvas#b8a888',.26,'z',.10,c=(x,y,M0+h-.60+.02),seg=2) if 0 else f.box((x,y,M0+h-.48),(.74,.52,.26),'canvas#b8a888',.10,3,rot=(0,.02*k,.2*k))
f.lathe([(.0,0),(.42,0),(.46,.05),(.46,.95),(.40,1.05),(0,1.08)],'PLAIN_3f6a52_.5_0',30,c=(-3.1,-15.4,M0)); f.torus((-3.1,-15.4,M0+.5),.47,.015,'steel',30,6); f.box((-3.1,-15.87,M0+.62),(.34,.02,.0663),'DECAL_COMPOST',0,uvr=(0,0,1,1),face='-y'); f.colbox((-3.1,-15.4,M0+.54),(.9,.9,1.08)); f.colbox((-3.3,-24.6,M0+.5),(1.5,1.3,1.0))
# ================================================================ stores
p,f=cell('stores',-8.,8.,-2.3,9.1,LOW,3.2,[('y+',4.2,1.3,2.1),('y-',0,1.5,2.1)],191,'y',30,3,1.7,cor=.40,up=[m_plain,m_split,m_vent,m_breaker],low=[m_plain,m_pipes,m_vent],free={'x-':[(-2,9)],'x+':[(-2,9)],'y+':[(-8,2)],'y-':[(-8,-2),(2,8)]},fl='tread#aab2ba'); door('stores','y',9.25,4.2,LOW,1.3,label='STORES'); door('bay','y',-2.45,0,LOW,1.5,label='POD BAY',m='cabin#d7a24a',auto=0)
CM=['PLAIN_7d8790_.55_0','PLAIN_a86a34_.55_0','PLAIN_5d7f86_.55_0','PLAIN_8a8f7a_.55_0','PLAIN_6a7178_.55_0']; LAB=['FILTERS','RATIONS','CELLS','TOOLS','ROPE','SEEDS','OPTICS','PUMPS','SEALS','LAMPS']; r=random.Random(9)
for sd in(-1,1):
    for j in range(3):
        with wl(f,'x-' if sd<0 else 'x+',sd*7.9,1.0+3.2*j,LOW):
            zs=rack(f,-1.45,1.45,.72,2.45,4); f.colbox((0,-.36,1.25),(2.95,.74,2.5))
            for z in zs[:3]+[zs[3]]:
                x=-1.36
                while x<1.1:
                    w=r.choice([.42,.56,.70]); h=r.uniform(.28,.50) if z<zs[3] else r.uniform(.2,.34)
                    if x+w>1.38: break
                    if r.random()<.86: crate(f,(x+w/2,-.36,z+.012),(w-.03,.58,h),r.choice(CM),r.uniform(-.03,.03),r.choice(LAB))
                    x+=w+.02
with wl(f,'y+',-3.2,9.0,LOW): # bench with tools hung over it
    desk(f,-2.6,2.6,.76,.90,top='wood#8f7a60'); f.box((0,-.03,1.62),(5.0,.04,1.06),CH,.01,1); r=random.Random(3)
    for k in range(26):
        x=-2.35+.185*k; z=1.95-.42*(k%2); q=k%6
        if q in(0,3): f.box((x,-.065,z),(.022,.02,.30),'steel',.006,1); f.torus((x,-.065,z+.16),.022,.009,'steel',12,5,'y')
        elif q in(1,4): f.box((x,-.065,z-.06),(.030,.028,.16),[REDP,ORG][k%2],.010,2); f.cyl((x,-.065,z+.09),.007,.16,'steel',7)
        elif q==2: f.box((x,-.065,z-.04),(.028,.026,.26),'wood',.008,1); f.box((x,-.075,z+.11),(.12,.045,.05),'steel',.010,1)
        else: f.tube([(x-.03,-.065,z-.12),(x-.012,-.065,z),(x+.012,-.065,z+.08)],.009,TEAL,6); f.tube([(x+.03,-.065,z-.12),(x+.012,-.065,z),(x-.012,-.065,z+.08)],.009,TEAL,6)
    f.box((1.6,-.40,.96),(.24,.34,.12),'castiron#5a6068',.02,2); f.box((1.6,-.52,1.06),(.24,.05,.12),'castiron#5a6068',.01,1); f.box((1.6,-.62,1.06),(.24,.05,.12),'castiron#5a6068',.01,1); f.tube([(1.45,-.80,1.0),(1.75,-.80,1.0)],.009,'steel',7); mug(f,(-.4,-.4,.90),'PLAIN_41474e_.4_0'); f.box((-1.5,-.40,.98),(.6,.4,.16),'PLAIN_a3281a_.45_0',.02,2); f.box((0,-.20,2.20),(3.6,.12,.05),LA,0); alight((-3.2,8.75,LOW+2.15),16,3.4,.12)
for k in range(5): # battery packs with their charge showing
    with f.at(-6.6+.0,-1.6+0*k,LOW): pass
with wl(f,'y-',7.6,-2.2,LOW): [(f.box((.42+.86*k,-.34,.86),(.80,.62,1.66),CK,.02,1),f.box((.42+.86*k,-.655,.86),(.70,.012,1.5),'PLAIN_3a4048_.5_0',.01,1),[f.box((.42+.86*k,-.665,.24+.20*j),(.56,.010,.13),'PLAIN_d6a52c_.5_0' if j%2 else 'PLAIN_2c3036_.5_0',.004,1) for j in range(7)],[f.box((.20+.86*k+.05*j,-.668,1.62),(.034,.006,.05),'EMIT_9fe8b0_1' if j<9-k*2 else 'PLAIN_16181b_.5_0',0) for j in range(9)]) for k in range(5)]
with wl(f,'y-',-2.2,-2.2,LOW): [(f.lathe([(0,0),(.17,0),(.18,.03),(.18,1.25),(.12,1.42),(.05,1.45),(.05,1.53)],m,20,c=(.5+.42*k,-.34,.03)),wheel(f,(.5+.42*k,-.34,1.60),.05,axis='z')) for k,m in enumerate(('PLAIN_dfe2e0_.4_0','PLAIN_2f7a44_.4_0','PLAIN_dfe2e0_.4_0',TEAL,'PLAIN_dfe2e0_.4_0','PLAIN_a86a34_.5_0'))]; [f.box((1.55,-.55,z),(2.7,.03,.06),'steel',.005,1) for z in(.5,1.1)]; [f.lathe([(.0,.0),(.24,.0),(.26,.03),(.26,.12),(.24,.15),(0,.15)],'canvas#c9b98a',26,c=(3.5+.62*(k%2),-.32,.05+.16*(k//2))) for k in range(12)]
for x,y,sd in((-4.6,6.2,1),(1.2,6.2,2),(-4.9,-.2,3)): # racks that stand free, open on both sides
    with f.at(x,y,LOW):
        zs=rack(f,-1.5,1.5,.80,2.3,4); r=random.Random(60+sd); f.colbox((0,-.40,1.2),(3.05,.84,2.4))
        for z in zs:
            q=-1.40
            while q<1.0:
                w=r.choice([.46,.60,.74]); h=r.uniform(.26,.46)
                if q+w>1.44: break
                if r.random()<.88: crate(f,(q+w/2,-.40,z+.012),(w-.03,.62,h),r.choice(CM),r.uniform(-.03,.03),r.choice(LAB))
                q+=w+.02
crate(f,(-3.4,3.2,LOW),(1.5,1.1,.9),lab='POD SPARES'); crate(f,(-3.3,3.2,LOW+.9),(1.1,.8,.55),CM[1],.08,'TYRES'); crate(f,(-3.6,1.7,LOW),(1.1,1.1,1.1),CM[2],.0,'SAMPLES'); crate(f,(3.3,.9,LOW),(1.2,1.2,1.0),CM[4],0,'WATER'); crate(f,(3.3,2.3,LOW),(1.2,1.0,.7),CM[3],.06,'SHELTER'); straps(f,-4.2,-2.6,2.63,LOW+.6)
# ================================================================ pod bay
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'solbay.py')).read())
# ================================================================ build
for n,l in(('P_med',(6.3,4.2,M0)),('P_hibc',(6.6,-5.6,M0)),('P_mess',(-7.1,2.6,M0)),('P_bayfloor',(-6.,-9.6,BAY)),('P_baytop',(0,-3.4,LOW))): empty(n,l)
if arg('bake') or arg('shed'): shed()
A,U=build_all(); MV=finish_doors()+build_seats(CH_)
for p in MV_:
    o=p.build(); [o.__setitem__(k,v) for k,v in getattr(p,'props',{}).items()]; MV.append(o)
if arg('tris'): [print('EXPORT',o.name,sum(len(f.vertices)-2 for f in o.data.polygons)) for o in A+U]; print('EXPORT moving',sum(len(f.vertices)-2 for o in MV for f in o.data.polygons))
print('EXPORT screens',sorted(set(K_.SCREENS)))
if not arg('nocol'): build_cols('COL_m')
smooth_all()
if arg('bake'): bake_two(A,U,'solm',int(os.environ.get('LMS',2048)),int(os.environ.get('SPP',16)),int(os.environ.get('VS',12))); bake_ao(list({o.data.name:o for o in MV}.values()),8,.8)
VW={'me':((-2.6,.9,.2),(-9.5,7.2,-.7),16),'ga':((-9.8,2.2,.2),(-5,9.6,-.4),17),'ca':((-8.35,-5.1,.25),(-9.9,-.9,-1.0),15),'wa':((-3.25,-5.2,.2),(-3.4,-.6,-.6),14),'gy':((-3.0,-8.1,.3),(-3.4,-12.4,-.9),14),'md':((2.6,9.2,.3),(8.6,4.6,-.6),16),'hi':((2.5,-12.4,.5),(8.4,-2.4,-.7),15),'h2':((6.4,-3.6,.5),(9.4,-5.8,-.7),20),'la':((2.5,-13.9,.4),(9.0,-23.,-.6),15),'li':((-2.6,-14.0,.4),(-8.5,-21.,-.5),15),'st':((6.8,8.2,-4.0),(-4.5,.6,-5.2),15),'ba':((6.4,-3.2,-3.9),(-3.4,-16.,-9.8),14),'b2':((-6.6,-2.9,-8.7),(-2.2,-14.,-10.2),15),'sp':((.6,12.8,.1),(-.1,-6,-.4),17)}
if arg('shot'):
    for k,(c,l,le) in VW.items():
        if arg('v'+k) or arg('vall'): render(os.environ['SCR']+f'/sm_{k}.jpg',c,l,le,(800,500),int(os.environ.get('RS',12)),sky=(.01,.012,.02),sky_e=.2,sun_e=0,expo=float(os.environ.get('EX','.8')))
if not arg('noexp'): export('solm')
