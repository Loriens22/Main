"""PERENNIAL. Ship axis = Blender Y (+Y forward = despun node). Wheel floor radius 32 m, eight modules, four spokes.
Module interiors are written in flat coordinates (s along the arc, y axial, h above floor) and bent onto the wheel."""
from arch import *
from craftlib import *
reset(); R=32.; HW=3.35; CH=3.55; ARC=rad(33.); TAN=rad(12.); WH='hull#ddd6c6'; DK='hull#45423d'; OC='hull#b46f2c'; TC='hull#8a4a30'; CU='PLAIN_b0713a_.32_1'
NAMES=['command','quarters','commons','cryo','engineering','lab','seed','stores']
def bend(s,y,h): a=s/R; r=R-h; return(r*math.sin(a),y,-r*math.cos(a))
def at(p,s,y,h=0,rz=0): return p.at(*bend(s,y,h),0,-s/R,0) if not rz else _At(p,s,y,h,rz)
class _At:
    def __init__(c,p,s,y,h,rz): c.a=p.at(*bend(s,y,h),0,-s/R,0); c.b=p.at(0,0,0,0,0,rz)
    def __enter__(c): c.a.__enter__(); c.b.__enter__()
    def __exit__(c,*a): c.b.__exit__(); c.a.__exit__()
_KA=[0.]; _light0=light
def light(loc,energy,*a,**k):
    """module lamps are placed in the module's own frame, then carried round the wheel with it"""
    o=_light0(loc,energy*(1.7 if _KA[0] is not None else 1),*a,**k)
    if _KA[0]: bpy.context.view_layer.update(); o.matrix_world=M.Rotation(-_KA[0],4,'Y')@o.matrix_basis
    return o
SL=R*ARC/2 # half length of a module along the floor
ST2=dict(light='EMIT_fff0d8_6',lcol=(1,.93,.82))
def shell(k,wall='cabin#d8d2c2',accent='paint#b46f2c',floor='rubberfloor',ceil='ribfab#cfc8b6',ow=(),lampe=70,hatch=False,pad='quilt#c9c2ae'):
    """pressure module: floor, lower wall, canted upper wall, vaulted ceiling. ow = window centres (s, side)"""
    _KA[0]=k*pi/4; n='R_'+NAMES[k]; p=Part(n); f=Part('F_'+NAMES[k]); g=Part('GLASS_dark_'+NAMES[k]); PARTS.append(p); FURN.append(f)
    prof=[(-HW,0),(-HW,1.05),(-HW,2.35),(-HW+.75,3.2),(-1.1,CH),(1.1,CH),(HW-.75,3.2),(HW,2.35),(HW,1.05),(HW,0)]; ns=22
    def win(u,side,h0): 
        s=-SL+2*SL*u; return any(abs(s-c)<.62 and sd==side for c,sd in ow)
    hs=.85; mid=lambda c: bend(R*math.atan2(c[0],-c[2]),0,1.8) # the walls face the middle of the room, whatever stands in front of them
    for i,((y0,h0),(y1,h1)) in enumerate(zip(prof,prof[1:])):
        side=-1 if i<4 else 1; tall=i in(1,7)
        def m(u,v,i=i,side=side,tall=tall,h0=h0): 
            s=-SL+2*SL*u
            if tall and win(u,side,h0): return None
            if hatch and i==4 and abs(s)<hs and .12<v<.88: return None
            if i in(0,8): return 'cabin#6f746a'
            if tall: return pad if int((u*ns)//2)%2 else wall
            if i in(2,6): return wall
            return ceil
        N=44
        with p.look(mid): p.grid(lambda u,v:bend(-SL+2*SL*u,y0+(y1-y0)*v,h0+(h1-h0)*v),N,1 if i!=4 else 9,None,smooth=False,mfn=m)
    with p.look(mid):
      p.grid(lambda u,v:bend(-SL+2*SL*u,-HW+2*HW*v,0),44,8,None,smooth=False,flip=True,mfn=lambda u,v:'grate' if .44<v<.56 else floor)
      [p.grid(lambda u,v,y=y:bend(-SL+2*SL*u,y+(.06 if y<0 else -.06)*0,1.0+.10*v),44,1,accent,flip=y>0,smooth=False) for y in(-HW+.012,HW-.012)]
    for c,sd in ow:
        us=[j for j in range(44) if abs(-SL+2*SL*(j+.5)/44-c)<.62]; s0,s1=-SL+2*SL*us[0]/44,-SL+2*SL*(us[-1]+1)/44; Y=sd*HW
        for a,b in(((s0,1.05),(s1,1.05)),((s1,1.05),(s1,2.35)),((s1,2.35),(s0,2.35)),((s0,2.35),(s0,1.05))): 
            ms,mh=(s0+s1)/2,1.7
            for fl in(0,1): # reveal, with its hidden back skin set 3 cm out into the wall
                def P_(u,v,a=a,b=b,o=.03 if fl==(0 if sd>0 else 1) else 0.): x,y_=a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u; return bend(x+(o*(1 if x>ms else -1) if a[0]==b[0] else 0),Y+sd*.34*v,y_+(o*(1 if y_>mh else -1) if a[1]==b[1] else 0))
                p.grid(P_,2,1,'cabin#55534b',flip=bool(fl),smooth=False)
            f.tube([bend(a[0],Y-sd*.02,a[1]),bend(b[0],Y-sd*.02,b[1])],.045,'darkmetal',8)
        g.grid(lambda u,v:bend(s0+(s1-s0)*u,Y+sd*.26,1.05+1.3*v),2,2,'GLASS_dark')
    for e in(-1,1): # bulkheads with doorway
        s=e*SL; pts=prof; dw,dh=.62,2.12
        def B(y,h): return bend(s,y,h)
        poly=[(-HW,0),(-dw,0),(-dw,dh),(dw,dh),(dw,0),(HW,0)]+prof[1:-1][::-1]
        def quad_(a,b,c,d,m='cabin#a7a18d'): 
            for fl in(0,1): # inner and outer skins 4 cm apart, so neither shadows the other in the bake
                q=s+(e*.04 if (fl==1)==(e>0) else 0); C=lambda t: V(bend(q,*t)); p.grid(lambda u,v:tuple((C(a)*(1-u)+C(b)*u)*(1-v)+(C(d)*(1-u)+C(c)*u)*v),2,3,m,smooth=False,flip=bool(fl))
        quad_((-HW,0),(-dw,0),(-dw,dh),(-HW,dh+.2)); quad_((dw,0),(HW,0),(HW,dh+.2),(dw,dh)); quad_((-HW,dh+.2),(HW,dh+.2),(HW-.75,3.2),(-HW+.75,3.2),'cabin#8c9087'); quad_((-HW+.75,3.2),(HW-.75,3.2),(1.1,CH),(-1.1,CH),'cabin#8c9087'); quad_((-dw,dh),(dw,dh),(HW,dh+.2),(-HW,dh+.2),'cabin#8c9087')
        with at(f,s-e*.05,0): 
            for q in(-1,1): f.box((0,q*(dw+.05),dh/2),(.16,.1,dh+.1),DK,.02,2)
            f.box((0,0,dh+.05),(.16,dw*2+.2,.1),DK,.02,2); f.box((-e*.09,0,dh+.30),(.03,.6,.16),'SCR_m_'+NAMES[k],0,uvr=(0,0,1,1),face='-x' if e>0 else '+x')
        for q in(-1,1):
            c=bend(s,q*(HW+dw)/2,1.6); p.colbox(c,(.16,HW-dw,3.4),rot=(0,-s/R,0))
        c=bend(s,0,2.95); p.colbox(c,(.16,1.4,1.5),rot=(0,-s/R,0))
    if hatch: # plate that closes the square ceiling cut-out onto the round spoke
        def ring(u,v): b=u*2*pi; c,s_=math.cos(b),math.sin(b); q=.80+(min(.98/max(abs(c),1e-6),1.0/max(abs(s_),1e-6))-.80)*v; return bend(q*c,q*s_,CH-.012)
        with p.look(lambda c:bend(0,0,0)): p.grid(ring,48,2,'cabin#8c9087',closed_u=True,smooth=False)
        f.torus(bend(0,0,CH-.02),.84,.035,accent,36,8,'z'); [f.cyl(bend(.92*math.cos(b),.92*math.sin(b),CH-.02),.018,.03,'steel',8,'z') for b in[(i+.5)*pi/8 for i in range(16)] if max(abs(.92*math.cos(b)),abs(.92*math.sin(b)))<.95]
    n_=9 # collision strips + ribs + lamps
    for i in range(n_):
        s=-SL+(i+.5)*2*SL/n_; l=2*SL/n_+.12; p.colbox(bend(s,0,-.1),(l,HW*2+.4,.2),rot=(0,-s/R,0)); [p.colbox(bend(s,q*(HW+.1),1.7),(l,.2,3.6),rot=(0,-s/R,0)) for q in(-1,1)]
        if not(hatch and abs(s)<1.2): p.colbox(bend(s,0,CH+.1),(l*.96,HW*2,.2),rot=(0,-s/R,0))
        else: [p.colbox(bend(s,q*2.2,CH+.1),(l*.96,2.2,.2),rot=(0,-s/R,0)) for q in(-1,1)]
    for i in range(10):
        s=-SL+i*2*SL/9; s=max(-SL+.1,min(SL-.1,s))
        for a,b in zip(prof,prof[1:]):
            if a[1]==0 and b[1]==0: continue
            if {a[1],b[1]}=={1.05,2.35} and any(abs(s-c)<.78 and (sd>0)==(a[0]>0) for c,sd in ow): continue # the frame stops at the sill and goes on above the window
            f.tube([bend(s,a[0]*.985,a[1]*.985),bend(s,b[0]*.985,b[1]*.985)],.05,'cabin#8c9087',6)
    for i in range(4):
        for q in(-1,1):
            s=-SL+(i+.5)*2*SL/4
            if hatch and abs(s)<.1: continue
            with at(f,s,q*1.55,CH-.13): f.box((0,0,.02),(2.4,.26,.07),'cabin#d8d4c4',.02,2); f.box((0,0,-.018),(2.25,.17,.012),'EMIT_fff0d8_6')
            c=bend(s,q*1.55,CH-.2); light(c,lampe/4,(1,.93,.82),2.2,'AREA',(0,-s/R,0),.2)
    for q,m,r in((-HW+.32,'paint#8f9a90',.05),(-HW+.46,'paint#a55a35',.03),(HW-.32,'PLAIN_3f6a8a_.4_0',.04),(HW-.45,'rubber',.03)): f.tube([bend(-SL+2*SL*i/14,q,2.78 if abs(q)>HW-.4 else 2.92) for i in range(15)],r,m,8)
    PIN.append(g); return p,f
PIN=[]
def tunnel(k):
    _KA[0]=(k+.5)*pi/4; p=Part(f'R_tun{k}'); PARTS.append(p); L=R*(rad(45)-ARC)/2; w,h=.95,2.3
    pr=[(-w,0),(-w,1.8),(-w+.4,h),(w-.4,h),(w,1.8),(w,0)]
    for i,(a,b) in enumerate(zip(pr,pr[1:])): p.grid(lambda u,v:bend(-L+2*L*u,a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v),12,2,None,smooth=False,mfn=lambda u,v,i=i:'quilt#c9c2ae' if i in(0,4) and int(u*12)%4 else 'cabin#a7a18d')
    p.grid(lambda u,v:bend(-L+2*L*u,-w+2*w*v,0),12,2,'rubberfloor',smooth=False,flip=True)
    for e in(-1,1): # collar closing gap to bulkhead doorway
        for q in(-1,1): p.box(bend(e*L,q*.80,1.15),(.1,.34,2.3),DK,.01)
        p.box(bend(e*L,0,2.24),(.1,1.9,.2),DK,.01)
    for i in(-1,1): q=bend(i*L*.5,0,h-.03); p.box(q,(1.2,.22,.05),'cabin#d8d4c4',.01,2,rot=(0,-i*L*.5/R,0)); q=bend(i*L*.5,0,h-.06); p.box(q,(1.1,.15,.012),'EMIT_fff0d8_6',rot=(0,-i*L*.5/R,0)); light(bend(i*L*.5,0,h-.12),9,(1,.93,.82),1.1,'AREA',(0,-i*L*.5/R,0),.15)
    for i in range(5): s=-L+(i+.5)*2*L/5; p.colbox(bend(s,0,-.1),(2*L/5+.12,2.4,.2),rot=(0,-s/R,0)); [p.colbox(bend(s,q*(w+.1),1.2),(2*L/5+.12,.2,2.6),rot=(0,-s/R,0)) for q in(-1,1)]; p.colbox(bend(s,0,h+.1),(2*L/5,2,.2),rot=(0,-s/R,0))
    for i in range(6): s=-L+i*2*L/5; p.tube([bend(s,y*.98,z*.985) for y,z in pr],.035,'darkmetal',6)
    pr2=[(q,1.75) for q in(-w+.08,w-.08)]; [p.tube([bend(-L+2*L*i/6,y,z) for i in range(7)],.018,'paint#c7a02c',6) for y,z in[(-w+.09,1.05),(w-.09,1.05)]]
    return p
def screenwall(f,s,y,h,rz,scr_,w=1.2,hh=.7):
    with at(f,s,y,h,rz): f.box((0,0,0),(w+.08,.06,hh+.08),'darkmetal',.012,2); f.box((0,-.032,0),(w,.004,hh),scr_,0,uvr=(0,0,1,1))
WN=lambda *c:[(x,sd) for x in c for sd in(-1,1)]
# 0 COMMAND
p,f=shell(0,ow=WN(-5.4,5.4),hatch=True,lampe=48,accent='paint#b46f2c')
for i,(s,sc) in enumerate(((-3.3,('SCR_p_nav','SCR_p_orb','SCR_p_sys')),(3.3,('SCR_p_com','SCR_p_crew','SCR_p_sys')))):
    with at(f,s,2.35,0): consoledesk(f,2.6,sc,30+i)
    with at(f,s,1.25,0,pi): officechair(f)
for i,(s,sc) in enumerate(((-3.3,('SCR_p_rot','SCR_p_eng','SCR_p_fuel')),(3.3,('SCR_p_dock','SCR_p_nav','SCR_p_orb')))):
    with at(f,s,-2.35,0,pi): consoledesk(f,2.6,sc,40+i)
    with at(f,s,-1.25,0,0): officechair(f)
with at(f,0,-1.9 if 0 else 0,0): pass
with at(f,6.9,0,0,0): pass
with at(f,-6.6,2.45,0): rack(f,.6,2.0,.7,50)
with at(f,6.6,-2.45,0,pi): rack(f,.6,2.0,.7,51)
for s,n in((0,'SCR_p_main'),): screenwall(f,s,HW-.12,1.75,0,n,2.5,1.15); screenwall(f,s,-HW+.12,1.75,pi,'SCR_p_main2',2.5,1.15)
# 1 QUARTERS
p,f=shell(1,ow=WN(0),lampe=34,accent='paint#5d6b63',floor='planks',pad='cloth')
for i,(s,q) in enumerate(((-5.9,1),(-2.6,1),(2.6,1),(5.9,1),(-5.9,-1),(-2.6,-1),(2.6,-1),(5.9,-1))):
    if i<6:
        with at(f,s,q*2.45,0,0 if q>0 else pi):
            f.box((0,.1,.42),(2.3,1.35,.1),'cabin#a7a18d',.02,2,col=True); f.box((0,.1,.55),(2.15,1.15,.18),'canvas#d8d2c2',.06,4); f.box((.25,.1,.62),(1.6,1.2,.1),['canvas#7d8b91','canvas#8a4a30','canvas#5f7460','canvas#a08c66'][i%4],.045,4); f.box((-.85,.1,.70),(.42,.7,.13),'canvas#efeade',.055,5); [f.box((-1.0+.52*k,-.55,.2),(.48,.04,.34),'cabin#bdb7a3',.01,2) for k in range(5)]; f.box((0,.62,2.05),(2.3,.4,.06),'cabin#a7a18d',.01,2); r=random.Random(i); [f.box((-1+k*.16,.62,2.20),(r.uniform(.03,.07),.2,r.uniform(.18,.26)),'PLAIN_%s_.7_0'%r.choice(['7a3a28','33506a','a08c66','4b5a45','c9b57a']),.004) for k in range(11)]; f.box((-1.18,.1,1.2),(.06,1.4,2.3),'cabin#c3beac',.015,2,col=True); f.box((.9,.5,1.5),(.34,.03,.24),['SCR_news','SCR_p_clock'][i%2],0,uvr=(0,0,1,1))
    else:
        with at(f,s,q*2.7,0,0 if q>0 else pi): locker(f,4,1.95,'paint#7f8f7e')
# 2 COMMONS / GALLEY
p,f=shell(2,ow=WN(-5.2,5.2),hatch=True,lampe=52,accent='paint#c08a3a',floor='planks')
with at(f,-4.4,0,0,0): table(f,2.4,1.15,.75); 
for a in(-5.2,-4.4,-3.6):
    for q in(-1,1):
        with at(f,a,q*.95,0,0 if q>0 else pi): chair(f)
with at(f,-4.6,.1,.77): mug(f); 
with at(f,-4.0,-.2,.77): mug(f,'8a4a30'); f.lathe([(.02,0),(.16,.03),(.18,.08),(.165,.08),(.14,.04),(0,.025)],'PLAIN_c9c3ae_.3_0',24,c=(.35,.1,0)); 
with at(f,3.6,2.65,0): counter(f,3.4,True,True,'paint#8a4a30')
with at(f,6.4,2.7,0): fridge(f)
with at(f,4.4,-2.55,0,pi): sofa(f,2.6,'ribfab#8a4a30')
with at(f,7.1,-2.3,0): f.lathe([(.2,0),(.26,.36),(.28,.4),(.24,.4),(.2,.34)],'PLAIN_a5542f_.7_0',22); 
with at(f,7.1,-2.3,.35): plant(f,1.2,20,6)
screenwall(f,4.4,-HW+.12,1.95,pi,'SCR_news',1.8,1.0)
# 3 CRYO + MED
p,f=shell(3,wall='cabin#dcd9ce',ow=WN(7.0),lampe=44,accent='paint#5a8a8f',floor='walltile')
# the sleepers' row: a low tiled deck; every pod (pod.py, its own model) stands in a well of it behind a kerb, its head to the wall
PODS=[-6.9+2.2*i for i in range(6)]; PODY=1.826
for i,s in enumerate(PODS):
    with at(f,s,0,0):
        WT='walltile'; f.box((0,.305,.10),(1.68,.11,.20),WT,.006,2,col=True)
        for q in(-1,1):
            f.box((q*.785,1.80,.10),(.11,2.88,.20),WT,.006,2,col=True); f.box((q*.97,1.80,.04),(.272,3.10,.08),WT,.005,2,col=True) # kerb; deck
            f.box((q*1.045,1.80,.083),(.09,2.90,.008),'grate',.001,1)
            # wall behind: steel uprights with a strip of enamel between them
            f.box((q*.93,3.27,1.25),(.25,.15,2.34),'steel',.012,3); f.box((q*.93,3.19,1.25),(.05,.02,2.30),'darkmetal',.004,2); f.box((q*.695,3.315,1.25),(.22,.05,2.34),'paint#5a8a8f',.004,2); f.box((q*.51,3.28,1.25),(.15,.12,2.34),'steel',.010,3)
            [f.cyl((q*.93+dx,3.192,h),.009,.008,'darkmetal',8,'y') for dx in(-.09,.09) for h in(.30,.95,1.6,2.25)]
        f.box((0,3.325,1.40),(.87,.04,2.02),'cabin#4a4e50',.004,2); [f.box((0,3.30,h),(.80,.03,.30),'cabin#3a3d3f',.008,2) for h in(1.05,1.42)]; [f.box((-.33+.06*k,3.283,1.42),(.030,.008,.20),'darkmetal',.002,1) for k in range(12)]
        f.box((0,3.20,2.36),(2.05,.30,.14),'cabin#c9c7bd',.012,3); f.box((0,3.12,2.286),(1.5,.09,.012),'EMIT_e8f2ff_5'); light(f.stack[-1]@V((0,3.10,2.26)),3.2,(.90,.95,1),1.5,'AREA',(rad(-14),-s/R,0),.09)
        f.box((0,3.046,2.36),(.26,.006,.10),f'DECAL_{i+1}',0,face='-y',uvr=(0,0,1,1))
        for q in(-1,1): f.tube([(q*.22,3.30,1.20),(q*.22,3.24,1.10),(q*.24,3.235,.80),(q*.26,3.27,.50)],.028,'rubber',10,smoothn=5); f.lathe([(.045,0),(.045,.02),(.034,.03)],'steel',18,'y',c=(q*.22,3.315,1.205),rot=(0,0,pi)); [f.torus((q*(.225+.004*k),3.236,1.05-.07*k),.030,.004,'darkmetal',12,5,'z') for k in range(4)]
with at(f,-4.5,-2.2,0,pi): f.box((0,0,.55),(2.1,.85,.12),'cabin#d8d4c4',.04,3,col=True); f.box((0,0,.66),(2.0,.75,.1),'canvas#dfe4e2',.04,4); f.cyl((0,0,.27),.18,.54,'steel',20); f.torus((-.2,0,1.0),.62,.09,'cabin#d8d4c4',32,12,'x'); f.box((.8,.5,1.5),(.5,.05,.36),'SCR_med',0,uvr=(0,0,1,1))
with at(f,-1.2,-2.9,0,pi): locker(f,4,2.0,'paint#dcd9ce')
with at(f,2.4,-2.55,0,pi): counter(f,2.8,True,True,'paint#5a8a8f')
with at(f,5.0,-2.45,0,pi): consoledesk(f,1.8,('SCR_med','SCR_cryoctl'),61)
with at(f,5.0,-1.35,0,0): officechair(f)
# 4 ENGINEERING
p,f=shell(4,wall='cabin#a7a18d',ow=WN(-7.0),hatch=True,lampe=40,accent='paint#c7a02c',floor='grate',pad='cabin#8c9087')
for i in range(5):
    with at(f,-5.4+i*.64,2.75,0): rack(f,.6,2.15,.8,70+i,'cabin#55534b')
with at(f,3.4,2.4,0): consoledesk(f,2.6,('SCR_p_rot','SCR_p_eng','SCR_p_fuel'),66)
with at(f,3.4,1.3,0,pi): officechair(f)
with at(f,-3.2,-2.3,0): # coolant pumps
    for x in(-1.5,0,1.5): f.cyl((x,0,.62),.34,1.0,'paint#5d6b63',24,'z',.04,col=True); f.cyl((x,0,1.22),.26,.24,'darkmetal',20,'z',.02); f.torus((x,0,.35),.36,.03,'steel',24,6); pipe_run(f,[(x,0,1.3),(x,0,1.9),(x+.6,-.6,1.9),(x+.6,-.8,3.0)],.07,'paint#8f9a90'); f.box((x,.36,.8),(.2,.05,.2),'SCR_gauge',0,uvr=(0,0,1,1),face='+y')
with at(f,3.2,-2.55,0,pi): workbench(f,3.0,15)
with at(f,6.4,-2.6,0,pi): f.box((0,0,1.1),(1.7,.6,2.2),'cabin#6f736a',.03,3,col=True); [f.box((-.6+.24*(j%6),-.31,.6+.34*(j//6)),(.14,.05,.22),'cabin#2f302d',.01,2) for j in range(24)]; [f.box((-.6+.24*(j%6),-.345,.63+.34*(j//6)),(.05,.05,.08),'PLAIN_c08a2a_.5_0' if j%5 else 'PLAIN_a3180f_.5_0',.006,2) for j in range(24)]
with at(f,6.7,2.5,0): locker(f,3,1.95,'paint#7a6a3a')
# 5 LAB
p,f=shell(5,wall='cabin#dcd9ce',ow=WN(6.6),lampe=54,accent='paint#5a8a8f',floor='walltile')
for s in(-5.6,-2.2):
    with at(f,s,2.62,0): 
        f.box((0,0,.88),(2.9,1.1,.06),'PLAIN_2b2f2e_.25_0',.012,2,col=True); f.box((0,.1,.43),(2.8,.9,.84),'paint#cfcab8',.01,2); [f.box((-1.15+.57*i,-.36,.45),(.53,.012,.72),'paint#c3beac',.006,2) for i in range(5)]
        for i in range(3):
            with f.at(-1+i*.95,-.05,.91): f.box((0,.1,.16),(.5,.42,.32),'cabin#c3beac',.025,3); f.box((-.08,-.115,.19),(.24,.006,.16),'SCR_lab',0,uvr=(0,0,1,1))
        for i in range(8): f.lathe([(.03,0),(.05,.01),(.05,.1),(.02,.15),(.02,.2)],'GLASS_x',12,c=(-1.2+i*.11,-.4,.91))
with at(f,2.6,2.45,0): consoledesk(f,2.4,('SCR_lab','SCR_p_orb','SCR_lab'),81)
with at(f,2.6,1.35,0,pi): officechair(f)
with at(f,-3.6,-2.6,0,pi): f.box((0,0,1.05),(2.6,.9,2.1),'cabin#d8d4c4',.03,3,col=True); f.box((-.4,-.455,1.3),(1.5,.02,.9),'GLASS_dark'); f.box((-.4,-.44,1.3),(1.4,.02,.8),'EMIT_ffd0e8_2'); [f.cyl((-.8+.8*k,-.5,.86),.11,.14,'rubber',18,'y') for k in(0,1)]
for i in range(3):
    with at(f,.4+i*.64,-2.72,0,pi): rack(f,.6,2,.75,90+i)
with at(f,4.6,-2.95,0,pi): shelf(f,2.0,2.0,.4,5,'jars',seed=18)
# 6 GREENHOUSE + SEED VAULT
p,f=shell(6,wall='cabin#dcd9ce',ow=WN(7.0),hatch=True,lampe=18,accent='paint#5f7460'); rr=random.Random(9)
for q in(-1,1):
    for i in range(3):
        s=-6.2+i*2.35
        for lv in range(3 if 0 else 2):
            h=.5+lv*1.2
            with at(f,s,q*2.7,h): 
                f.box((0,0,0),(2.15,1.1,.2),'paint#cfcab8',.02,2,col=lv==0); f.box((0,0,.11),(2.0,.95,.02),'soil'); f.box((0,0,1.02),(2.0,.4,.04),'darkmetal',.01); f.box((0,0,.995),(1.9,.3,.015),'EMIT_ffc8ee_5'); light(f.stack[-1]@V((0,0,.95)),12,(1,.72,.9),1.8,'AREA',(0,-s/R,0),.3)
                for z in range(5):
                    with f.at(-.8+z*.4,rr.uniform(-.1,.1),.12,rz=rr.random()*6): plant(f,.55 if lv==0 else .42,8,rr.randrange(99),'corn')
with at(f,4.0,2.5,0): # vault
    f.box((0,.1,1.15),(3.4,1.3,2.3),'steel',.05,3,col=True); f.cyl((-.4,-.58,1.2),.82,.14,'darkmetal',40,'y',.03); f.cyl((-.4,-.66,1.2),.70,.08,'steel',40,'y',.02); f.torus((-.4,-.74,1.2),.3,.025,'PLAIN_c08a2a_.4_0',28,8,'y'); [f.tube([(-.4,-.72,1.2),(-.4+.3*math.cos(a),-.74,1.2+.3*math.sin(a))],.016,'PLAIN_c08a2a_.4_0',6) for a in[k*pi/2.5 for k in range(5)]]; f.box((1.05,-.56,1.45),(.5,.02,.34),'SCR_seed',0,uvr=(0,0,1,1)); atlas(f,(1.05,-.56,1.0),(.5,.02,.34),2,3,'-y')
with at(f,4.0,-2.7,0,pi): shelf(f,3.0,2.1,.5,5,'jars',seed=28)
# 7 STORES + EVA AIRLOCK
p,f=shell(7,wall='cabin#a7a18d',ow=WN(-7.0),lampe=42,accent='paint#c7a02c')
for i in range(4): 
    s=-5.2+i*1.45
    with at(f,s,2.85,0): f.box((0,.3,1.15),(1.3,.12,2.3),'cabin#8c9087',.02,2); [f.box((q*.64,.05,1.15),(.06,.7,2.3),'cabin#6f736a',.01,2,col=True) for q in(-1,1)]; f.box((0,.05,2.28),(1.3,.7,.08),'cabin#6f736a',.01,2); f.box((0,.2,2.2),(1.0,.06,.05),'EMIT_f4f6ff_5')
for i,(s,q) in enumerate(((1.2,1),(2.2,1),(1.6,1.0),(-4.5,-1),(-3.4,-1),(-2.4,-1),(-1.0,-1))):
    with at(f,s,q*2.75,0 if i!=2 else .62,.08*i): crate(f,.9,.75,.6,['cabin#8c9087','cabin#b9772f','cabin#6f746a'][i%3])
with at(f,1.8,-2.9,0,pi): shelf(f,3.0,2.2,.5,4,'boxes',seed=38)
with at(f,5.6,2.6,0): f.box((0,.1,1.15),(2.4,1.2,2.3),'cabin#8c9087',.04,3,col=True); f.cyl((0,-.52,1.15),.80,.1,'darkmetal',36,'y',.02); f.cyl((0,-.58,1.15),.70,.08,'cabin#c3beac',36,'y',.02); f.cyl((0,-.62,1.45),.16,.05,'GLASS_dark',20,'y'); f.torus((0,-.66,1.0),.2,.02,'PLAIN_a3180f_.4_0',24,8,'y'); f.box((1.0,-.52,1.35),(.26,.02,.4),'SCR_airlock',0,uvr=(0,0,1,1))
with at(f,5.4,-2.5,0,pi): consoledesk(f,1.8,('SCR_suit','SCR_p_fuel'),95)
TU=[tunnel(k) for k in range(8)]; _KA[0]=None
for i,q in enumerate(PARTS+FURN+PIN): pass
def turn(o,k): o.rotation_euler=(0,-k*pi/4,0)
# ---------------- hub, spokes, node interiors ----------------
HB=Part('R_hub'); HF=Part('F_hub'); HR=2.0
def cyl_in(p,y0,y1,r,m,n=32,k=12,hole=None): p.grid(lambda u,v:(r*math.cos(u*2*pi),y0+(y1-y0)*v,r*math.sin(u*2*pi)),n,k,None,closed_u=True,flip=False,smooth=False,mfn=lambda u,v:None if hole and hole(u*2*pi,y0+(y1-y0)*v) else m(u,v))
qm=lambda u,v:'quilt#c9c2ae' if int(u*32)%8 in(2,3,4,5) else 'cabin#a7a18d'
sph=lambda a,y:abs(y)<.95 and min(abs(((a-j*pi/2+pi)%(2*pi))-pi) for j in range(4))<.53
def saddle(p,Rc,ri,ro,m,x0=None,off=.02,n=48):
    """doubler plate around a round opening in a tube: opening along +X, tube along Y with inner radius Rc. Hides the ragged edge of the cut-out"""
    X=lambda r,b:math.sqrt(max(.01,Rc*Rc-(r*math.sin(b))**2))-off; f=lambda r,b:(X(r,b),r*math.cos(b),r*math.sin(b))
    with p.look((0,0,0)): p.grid(lambda u,v:f(ri+(ro-ri)*v,u*2*pi),n,3,m,closed_u=True,smooth=False)
    with p.look(lambda c:(c[0],c[1]*3,c[2]*3)): p.grid(lambda u,v:(lambda q:(q[0]+(off+.03)*v,q[1],q[2]))(f(ro,u*2*pi)),n,1,m,closed_u=True,smooth=True)
    for i in range(24): b=(i+.5)*pi/12; q=f(ro-.07,b); p.cyl((q[0]-.004,q[1],q[2]),.016,.02,'steel',7,'x')
    return X
cyl_in(HB,-5,5.0,HR,qm,32,28,sph)
HB.lathe([(0,-5.02),(HR,-5.0)],'cabin#8c9087',32,'y',cap=False) if 0 else None
with HB.look((0,0,0)): HB.grid(lambda u,v:(HR*v*math.cos(u*2*pi),-4.98,HR*v*math.sin(u*2*pi)),32,3,'cabin#8c9087',closed_u=True)
for b in range(8): a=b*pi/4; HB.box((1.22*math.cos(a),-4.94,1.22*math.sin(a)),(1.3,.07,.07),'cabin#6f746a',.012,2,rot=(0,-a,0))
HB.torus((0,-4.93,0),.58,.045,'cabin#6f746a',36,8,'y'); HB.cyl((0,-4.92,0),.50,.07,'cabin#bdb7a3',36,'y',.015); HB.torus((0,-4.86,0),.17,.016,'PLAIN_a3180f_.4_0',26,8,'y'); [HB.tube([(0,-4.86,0),(.17*math.cos(a),-4.86,.17*math.sin(a))],.01,'PLAIN_a3180f_.4_0',6) for a in(0,2.1,4.2)]; HB.cyl((0,-4.87,0),.035,.08,'steel',12,'y')
for a in range(4): b=a*pi/2+pi/4; HF.box((1.45*math.cos(b),-4.88,1.45*math.sin(b)),(.34,.08,.46),'cabin#d8d4c4',.02,3,rot=(0,-b,0)); HF.box((1.45*math.cos(b),-4.835,1.45*math.sin(b)),(.26,.01,.38),'PLAIN_b0301c_.5_0' if a==0 else 'cabin#6f746a',.004,rot=(0,-b,0))
# turning lip that covers the bearing between the hub and the node, striped so that the rotation can be seen
with HB.look((0,4.6,0)): HB.grid(lambda u,v:((HR-.30*v)*math.cos(u*2*pi),4.985,(HR-.30*v)*math.sin(u*2*pi)),48,1,'cabin#6f746a',closed_u=True,smooth=False)
with HB.look(lambda c:(0,c[1],0)): HB.grid(lambda u,v:(1.70*math.cos(u*2*pi),4.985+.33*v,1.70*math.sin(u*2*pi)),48,1,None,closed_u=True,smooth=False,mfn=lambda u,v:'PLAIN_c08a2a_.6_0' if int(u*48)%4<2 else 'PLAIN_1c1b19_.6_0')

for y in(-4.6,-2.4,-1.0,1.0,2.4,4.6): HF.torus((0,y,0),HR-.05,.05,'cabin#8c9087',36,8,'y')
for a in range(4): 
    c,s=math.cos(a*pi/2+pi/4),math.sin(a*pi/2+pi/4); handrail(HF,(c*(HR-.04),-4.4,s*(HR-.04)),(c*(HR-.04),4.4,s*(HR-.04)),(-c*.10,0,-s*.10)); HF.box((c*(HR-.10),-3.4,s*(HR-.10)),(.1,1.2,.22),'cabin#d8d4c4',.02,2,rot=(0,-a*pi/2-pi/4,0)); HF.box((c*(HR-.155),-3.4,s*(HR-.155)),(.012,1.1,.15),'EMIT_fff0d8_6',rot=(0,-a*pi/2-pi/4,0)); HF.box((c*(HR-.10),3.4,s*(HR-.10)),(.1,1.2,.22),'cabin#d8d4c4',.02,2,rot=(0,-a*pi/2-pi/4,0)); HF.box((c*(HR-.155),3.4,s*(HR-.155)),(.012,1.1,.15),'EMIT_fff0d8_6',rot=(0,-a*pi/2-pi/4,0)); [light((c*(HR-.3),y,s*(HR-.3)),14,(1,.93,.82),.3,'POINT') for y in(-3.4,3.4)]
for i in range(16): a=i*pi/8; HB.colbox((math.cos(a)*(HR+.1),-2.95,math.sin(a)*(HR+.1)),(.2,4.3,.84),rot=(0,-a,0)); HB.colbox((math.cos(a)*(HR+.1),2.95,math.sin(a)*(HR+.1)),(.2,4.3,.84),rot=(0,-a,0)); (HB.colbox((math.cos(a)*(HR+.1),0,math.sin(a)*(HR+.1)),(.2,1.7,.84),rot=(0,-a,0)) if i%4 else None)
HB.colbox((0,-5.1,0),(4.2,.2,4.2)); PARTS.append(HB); FURN.append(HF)
SP=Part('R_spokes'); PARTS.append(SP); SR=.78; r0,r1=HR,R-CH-.02
for a in range(4):
    with SP.at(0,0,0,0,-a*pi/2,0): # spoke runs along -Z
        with SP.look(lambda c:(0,0,c[2])): SP.grid(lambda u,v:(lambda z0:(SR*math.cos(u*2*pi),SR*math.sin(u*2*pi),-(z0+(r1-z0)*v)))(math.sqrt(HR*HR-(SR*math.cos(u*2*pi))**2)-.04),32,26,None,closed_u=True,smooth=False,mfn=lambda u,v:'cabin#a7a18d' if int(v*26)%4 else 'cabin#c08a3a')
        with HB.at(0,0,0,0,-a*pi/2+pi/2,0): saddle(HB,HR,SR,1.60,'cabin#8c9087',off=.022)
        for k in range(8): z=-(r0+1.5+k*3.15); SP.box((0,SR-.05,z),(.5,.05,.14),'cabin#d8d4c4',.01,2); SP.box((0,SR-.08,z),(.44,.012,.09),'EMIT_fff0d8_6'); light(SP.stack[-1]@V((0,SR-.25,z)),6,(1,.93,.82),.2,'POINT')
        for x in(-.2,.2): SP.box((x,-SR+.08,-(r0+r1)/2),(.04,.05,r1-r0),'paint#c7a02c',.005)
        [SP.cyl((0,-SR+.08,-(r0+.3+i*.32)),.013,.4,'paint#c7a02c',6,'x') for i in range(int((r1-r0-.3)/.32))]
        for i in range(8): b=i*pi/4+pi/8; SP.colbox((math.cos(b)*(SR+.1),math.sin(b)*(SR+.1),-(r0+r1)/2),(.2,.72,r1-r0),rot=(0,0,b))
        SP.torus((0,0,-r1),SR+.05,.06,'darkmetal',24,8); SP.torus((0,0,-r0),SR+.03,.05,'darkmetal',24,8)
SPN=[]
def spin(n,k,s,y,h,ax,rpm,**kw):
    """part in the frame of module k (x along the arc, y axial, z up) that the game keeps turning"""
    c=M.Rotation(-k*pi/4,4,'Y')@V(bend(s,y,h)); q=Part(f'A_spin_{n}_{k}',origin=tuple(c),rot=(0,-s/R-k*pi/4,0)); SPN.append((q,dict(kw,ax=ax,rpm=rpm))); return q
for k in range(8): # ventilator in the end wall of every module, over the door
    e=1 if k%2 else -1; s0=e*(SL-.055); F_=FURN[k]
    with at(F_,s0,1.95,2.62): F_.torus((0,0,0),.235,.02,'darkmetal',30,8,'x'); F_.cyl((e*.03,0,0),.23,.01,'PLAIN_0b0b0c_.8_0',26,'x'); [F_.torus((-e*.045,0,0),r,.0035,'steel',26,5,'x') for r in(.06,.11,.16,.21)]; [F_.box((-e*.045,.115*math.cos(b),.115*math.sin(b)),(.006,.006,.23),'steel',rot=(-b+pi/2,0,0)) for b in(0,pi/2,pi,3*pi/2)]
    q=spin('fan',k,s0,1.95,2.62,'x',190+17*k); q.cyl((0,0,0),.035,.03,'darkmetal',14,'x'); [q.box((0,.115*math.cos(b),.115*math.sin(b)),(.006,.17,.07),'PLAIN_4a4d48_.5_0',.003,1,rot=(b,0,.5)) for b in[j*2*pi/7 for j in range(7)]]
for i,x in enumerate((-1.5,0,1.5)): q=spin(f'pump{i}',4,-3.2+x,-2.3,1.36,'z',95+30*i); q.cyl((0,0,0),.05,.10,'steel',14,'z',.006); [q.box((.10*math.cos(b),.10*math.sin(b),.02),(.16,.035,.02),'PLAIN_c08a2a_.5_0',.004,1,rot=(0,0,b)) for b in(0,2*pi/3,4*pi/3)]
q=spin('mix',5,-5.6+.95,2.30,1.31,'z',240); q.cyl((0,0,0),.11,.05,'cabin#6f746a',22,'z',.006); [q.cyl((.075*math.cos(b),.075*math.sin(b),.05),.016,.09,'GLASS_x',10,'z') for b in[j*pi/3 for j in range(6)]]
q=spin('globe',0,0,0,0,'z',2) if 0 else None
LI=[]; LG=[] # the two spoke lifts: an open cage on four guide rollers, gates on both sides of the way through, a column with the buttons and a weight on a rod that shows how heavy one is
def arc_(q,r,z,b0,b1,tr,m,k=8): n=max(6,int(abs(b1-b0)*r/.045)); q.tube([(r*math.cos(b0+(b1-b0)*i/n),r*math.sin(b0+(b1-b0)*i/n),z) for i in range(n+1)],tr,m,k)
YL='paint#c7a02c'; GO=rad(38); LB=rad(52)
for n,a in((0,0),(2,1)):
    q=Part(f'A_spokelift{n}',origin=(0,0,0)); LI.append((q,a)); rr=.685
    q.cyl((0,0,-.034),.735,.056,'darkmetal',44,bev=.010); q.cyl((0,0,-.004),.700,.012,'rubberfloor',44,bev=.003); q.torus((0,0,-.006),.712,.011,YL,44,8)
    for c in(pi/2,-pi/2):
        b0,b1=c-(pi/2-GO),c+(pi/2-GO); arc_(q,rr,1.06,b0,b1,.021,YL); arc_(q,rr,.58,b0,b1,.013,YL)
        for k_ in(0,1): q.grid(lambda u,v:((rr+(.005 if k_ else -.005))*math.cos(b0+(b1-b0)*u),(rr+(.005 if k_ else -.005))*math.sin(b0+(b1-b0)*u),.004+.115*v),16,1,YL,flip=bool(k_),smooth=True)
        arc_(q,rr,.119,b0,b1,.0055,YL,6)
        for b in(b0,c,b1): q.cyl((rr*math.cos(b),rr*math.sin(b),.53),.019,1.06,YL,12); q.cyl((rr*math.cos(b),rr*math.sin(b),.010),.036,.018,'steel',14,bev=.004)
        for b in(b0,b1): q.lathe([(0,.014),(.012,.012),(.020,0),(.012,-.012),(0,-.014)],YL,12,c=(rr*math.cos(b),rr*math.sin(b),1.064))
        for f_ in(.2,.35,.65,.8): b=b0+(b1-b0)*f_; q.cyl((rr*math.cos(b),rr*math.sin(b),.585),.0065,.93,'steel',8)
        for b in(c-rad(33),c+rad(33)): # guide rollers against the wall of the spoke
            for z in(.17,.98):
                with q.at(math.cos(b)*rr,math.sin(b)*rr,z,rz=b): q.box((.026,0,0),(.045,.050,.034),'darkmetal',.005,2); q.cyl((.052,0,0),.026,.024,'rubber',18,'y',.004); q.cyl((.052,0,0),.008,.060,'steel',10,'y')
    with q.at(math.cos(LB)*.555,math.sin(LB)*.555,0,rz=LB-pi/2): # column: local -Y looks at the rider
        q.box((0,.012,.50),(.070,.050,.99),'cabin#8c9087',.010,3); q.box((0,.012,.012),(.12,.10,.018),'steel',.005,2); [q.cyl((x,y,.024),.008,.010,'steel',6) for x in(-.045,.045) for y in(-.026,.050)]
        q.tube([(.022,.040,.03),(.024,.046,.4),(.020,.046,.96)],.006,'rubber',6)
    with q.at(math.cos(LB)*.535,math.sin(LB)*.535,1.06,rx=-rad(38),rz=LB-pi/2):
        q.box((0,.030,0),(.205,.060,.165),'cabin#b9b19c',.012,3); q.box((0,-.001,0),(.180,.004,.140),'darkmetal',.004,2)
        for z,m in((.032,'PLAIN_3f7a4a_.35_0'),(-.032,'PLAIN_c08a2a_.4_0')): q.torus((-.048,-.004,z),.0205,.004,'steel',22,6,'y'); q.cyl((-.048,-.010,z),.0165,.016,m,22,'y',.003)
        for z,e in((.032,1),(-.032,-1)): q.poly([(-.0155,z-.006*e),(-.0035,z-.006*e),(-.0095,z+.007*e)],'PLAIN_d8d4c4_.6_0',thick=-.0012,axis='y') if 0 else [q.box((-.0095,-.0036,z+e*(.006-.004*w)),(.003+.004*w,.0012,.004),'PLAIN_d8d4c4_.6_0') for w in range(4)]
        # weight on a rod between two springs' ends, with a scale beside it
        for z in(-.056,.056): q.box((.046,-.010,z),(.036,.018,.008),'steel',.002,1)
        q.cyl((.046,-.011,0),.0022,.112,'steel',8); q.box((.066,-.0032,0),(.018,.0014,.112),'PLAIN_d8d4c4_.6_0'); [q.box((.063 if w%5 else .065,-.0042,-.048+.0096*w),(.006 if w%5 else .010,.0008,.0012),'PLAIN_16181a_.6_0') for w in range(11)]
    q.colbox((0,0,-.05),(1.3,1.3,.1))
    g_=[]
    for e in(0,1):
        t=Part(f'A_liftgate{n}{e}'); c=pi*e; r=.640; b0,b1=c-GO-.045,c+GO+.045; g_.append(t)
        arc_(t,r,1.030,b0,b1,.016,YL); arc_(t,r,.56,b0,b1,.011,YL); arc_(t,r,.075,b0,b1,.011,YL)
        for b in(b0,b1): t.cyl((r*math.cos(b),r*math.sin(b),.5525),.013,.955,YL,12)
        for f_ in(.2,.4,.6,.8): b=b0+(b1-b0)*f_; t.cyl((r*math.cos(b),r*math.sin(b),.5525),.006,.955,'steel',8)
        t.box((r*math.cos(b0+.10),r*math.sin(b0+.10),.80),(.030,.055,.10),'darkmetal',.006,2,rot=(0,0,b0+.10))
    m_=Part(f'A_liftbob{n}',origin=(math.cos(LB)*.535,math.sin(LB)*.535,1.06),rot=(-rad(38),0,LB-pi/2)); m_.cyl((.046,-.011,0),.0085,.020,'PLAIN_a3180f_.35_0',16,bev=.003); g_.append(m_); LG.append(g_)
_m=M.Translation((math.cos(LB)*.535,math.sin(LB)*.535,1.06))@Euler((-rad(38),0,LB-pi/2)).to_matrix().to_4x4(); print('LIFTBTN',[tuple(round(c,4) for c in(lambda v:(v.x,v.z,-v.y))(_m@V((-.048,-.018,z)))) for z in(.032,-.032)],tuple(round(c,3) for c in(lambda v:(v.x,v.z,-v.y))(_m.to_3x3()@V((0,-1,0)))),tuple(round(c,3) for c in(lambda v:(v.x,v.z,-v.y))(_m.to_3x3()@V((0,0,1)))))
ND=Part('R_node'); NF=Part('F_node'); PARTS.append(ND); FURN.append(NF); NR=1.75; YP=12.; pr=.62
ph=lambda a,y:min(math.hypot(y-YP,NR*(((a-j*pi/2+pi)%(2*pi))-pi)) for j in range(4))<.72
cyl_in(ND,5.3,16.6,NR,qm,40,44,ph)
for y in(5.5,8,10.4,13.6,16.4): NF.torus((0,y,0),NR-.04,.05,'cabin#8c9087',36,8,'y')
for a in range(4):
    c,s=math.cos(a*pi/2+pi/4),math.sin(a*pi/2+pi/4); handrail(NF,(c*(NR-.04),6,s*(NR-.04)),(c*(NR-.04),16,s*(NR-.04)),(-c*.1,0,-s*.1)); 
    for y in(7.0,15.0): NF.box((c*(NR-.10),y,s*(NR-.10)),(.1,1.2,.22),'cabin#d8d4c4',.02,2,rot=(0,-a*pi/2-pi/4,0)); NF.box((c*(NR-.155),y,s*(NR-.155)),(.012,1.1,.15),'EMIT_fff0d8_6',rot=(0,-a*pi/2-pi/4,0)); light((c*(NR-.3),y,s*(NR-.3)),12,(1,.93,.82),.3,'POINT')
    with ND.at(0,YP,0,0,-a*pi/2,0): # port trunk along +X
        Xs=saddle(ND,NR,.72,1.06,'cabin#6f746a')
        with ND.look(lambda c:(c[0],0,0)): ND.grid(lambda u,v:(1.60+(3.88-1.60)*v,pr*math.cos(u*2*pi),pr*math.sin(u*2*pi)),36,10,None,closed_u=True,smooth=False,mfn=lambda u,v:'quilt#c9c2ae' if .15<v<.85 and int(u*36)%9<6 else 'cabin#8c9087')
        with ND.look((0,0,0)): ND.grid(lambda u,v:(1.60,(pr+.11*v)*math.cos(u*2*pi),(pr+.11*v)*math.sin(u*2*pi)),36,1,'steel',closed_u=True)
        with ND.look(lambda c:(c[0],c[1]*3,c[2]*3)): ND.grid(lambda u,v:(1.60+(Xs(.73,u*2*pi)+.03-1.60)*v,.73*math.cos(u*2*pi),.73*math.sin(u*2*pi)),36,1,'darkmetal',closed_u=True)
        [ND.box((x,(pr-.012)*math.cos(b),(pr-.012)*math.sin(b)),(.18,.02,.05),'EMIT_fff0d8_5',.004,2,rot=(b,0,0)) for x in(1.88,3.55) for b in(pi/4,3*pi/4,5*pi/4,7*pi/4)]
        ND.torus((1.596,0,0),pr+.05,.012,'rubber',40,8,'x'); [ND.torus((x,0,0),pr-.015,.02,'cabin#c08a3a',30,6,'x') for x in(2.15,3.25)]; handrail(NF,(NR-.03,1.12,-.35),(NR-.03,1.12,.35),(-.09,0,0)) if a%2 else None
        for i in range(8): b=(i+.5)*pi/4; ND.box((1.592,(pr+.075)*math.cos(b),(pr+.075)*math.sin(b)),(.05,.07,.05),'darkmetal',.008,2,rot=(b,0,0))
        [ND.box((1.575,-.78,z),(.09,.12,.05),'steel',.01,2) for z in(-.12,.12)]
        for i in range(8): b=i*pi/4; ND.colbox((2.9,math.cos(b)*(pr+.1),math.sin(b)*(pr+.1)),(2.1,.2,.56) if False else (2.1,.56,.2),rot=(b+pi/2,0,0))
    c,s=math.cos(a*pi/2),math.sin(a*pi/2); [light((c*x,YP,s*x),3.5,(1,.93,.82),.25,'POINT') for x in(1.95,3.2)]; q=(c*(NR-.1),13.35,s*(NR-.1)); NF.box(q,(.05,.5,.34),'darkmetal',.01,2,rot=(0,-a*pi/2,0)); NF.box((c*(NR-.128),13.35,s*(NR-.128)),(.006,.44,.28),f'SCR_port{a}',0,rot=(0,-a*pi/2,0),uvr=(0,0,1,1),face='-x')
for i in range(16):
    a=i*pi/8; [ND.colbox((math.cos(a)*(NR+.1),y,math.sin(a)*(NR+.1)),(.2,l,.74),rot=(0,-a,0)) for y,l in((8.2,6.0),(14.75,3.9))]
    if i%4: ND.colbox((math.cos(a)*(NR+.1),12,math.sin(a)*(NR+.1)),(.2,1.8,.74),rot=(0,-a,0))
# cupola
CPG=Part('GLASS_dark_cup'); 
for i in range(6):
    a0,a1=i*pi/3,(i+1)*pi/3; P=lambda a,r,y:(r*math.cos(a),y,r*math.sin(a)); q=[P(a0,1.6,16.9),P(a1,1.6,16.9),P(a1,.8,18.0),P(a0,.8,18.0)]; CPG.grid(lambda u,v:tuple((V(q[0])*(1-u)+V(q[1])*u)*(1-v)+(V(q[3])*(1-u)+V(q[2])*u)*v),2,2,'GLASS_dark'); [NF.tube([q[i_],q[j]],.07,'cabin#55534b',8) for i_,j in((1,2),(2,3),(0,1))]
CPG.poly([(.8*math.cos(i*pi/3),.8*math.sin(i*pi/3)) for i in range(6)],'GLASS_dark',0,'y') if 0 else CPG.grid(lambda u,v:(.8*v*math.cos(u*2*pi),18.0,.8*v*math.sin(u*2*pi)),6,1,'GLASS_dark',closed_u=True); ND.grid(lambda u,v:((NR+(1.6-NR)*v)*math.cos(u*2*pi),16.6+.3*v,(NR+(1.6-NR)*v)*math.sin(u*2*pi)),24,1,'cabin#8c9087',closed_u=True); ND.colbox((0,18.1,0),(3,.2,3)); [ND.colbox((math.cos(a)*1.5,17.4,math.sin(a)*1.5),(.2,1.8,1.7),rot=(0,-a,0)) for a in[k*pi/3+pi/6 for k in range(6)]]; PIN.append(CPG)
PD=[]; CAMP=[]
for a in range(4):
    # hinged hatch: opens into the node and lies back against the wall. Handwheel and dog ring turn on their own
    h=M.Rotation(-a*pi/2,4,'Y')@V((1.545,0,0)); q=Part(f'A_door_port{a}',origin=(h.x,YP-.78,h.z),rot=(0,-a*pi/2,0)); PD.append(q); C=(0,.78,0)
    q.lathe([(.001,-.075),(.30,-.070),(.52,-.045),(.60,-.028),(.695,-.022),(.70,.022),(.62,.028),(.60,.05),(.001,.055)],'cabin#c3beac',44,'x',c=C,cap=False); q.torus((-.03,.78,0),.655,.014,'steel',44,8,'x')
    for i in range(8): b=(i+.5)*pi/4; q.box((-.055,.78+.43*math.cos(b),.43*math.sin(b)),(.035,.34,.03),'cabin#8c9087',.008,2,rot=(b,0,0))
    q.cyl((-.02,1.20,0),.105,.12,'steel',26,'x',.012); q.cyl((-.02,1.20,0),.078,.128,'GLASS_dark',24,'x'); [q.box((-.02,.03,z),(.07,.16,.05),'steel',.012,2) for z in(-.12,.12)]; q.cyl((0,0,0),.022,.40,'darkmetal',14,'z'); q.box((-.10,.44,0),(.05,.05,.30),'paint#c7a02c',.012,3); [q.box((-.07,.44,z),(.06,.04,.03),'darkmetal',.006) for z in(-.13,.13)]
    q.box((-.066,.80,.30),(.006,.10,.26),'PLAIN_efe9da_.6_0'); q.box((-.070,.80,.30),(.004,.06,.20),f'SCR_port{a}',0,uvr=(0,0,1,1),face='-x')
    c_=Part(f'A_hcam_port{a}',origin=(-.075,.78,0)); c_.torus((0,0,0),.235,.014,'steel',36,8,'x'); CAMP.append((c_,a)); [c_.tube([(0,.235*math.cos(b),.235*math.sin(b)),(.012,.43*math.cos(b+.10),.43*math.sin(b+.10)),(.03,.655*math.cos(b+.10),.655*math.sin(b+.10))],.012,'steel',8) for b in[(i+.5)*pi/4 for i in range(8)]]; [c_.box((.034,.665*math.cos(b+.10),.665*math.sin(b+.10)),(.03,.05,.05),'PLAIN_c08a2a_.5_0',.008,2,rot=(b,0,0)) for b in[(i+.5)*pi/4 for i in range(8)]]
    w=Part(f'A_hwheel_port{a}',origin=(-.135,.78,0)); CAMP.append((w,a)); w.torus((0,0,0),.165,.015,'PLAIN_a3180f_.4_0',34,10,'x'); [w.tube([(0,0,0),(0,.165*math.cos(b),.165*math.sin(b))],.010,'PLAIN_a3180f_.4_0',8) for b in(0,2*pi/3,4*pi/3)]; w.cyl((.035,0,0),.032,.10,'steel',16,'x',.006); w.cyl((-.02,.165,0),.012,.06,'PLAIN_1c1b19_.6_0',10,'x')
# ---------------- exterior: wheel ----------------
XM=[]
for k in range(8):
    q=Part(f'XM_{k}'); XM.append(q); o=.62; pr_=[(-HW-o,.9),(-HW-o,-.35),(-HW-o+.5,-.85),(HW+o-.5,-.85),(HW+o,-.35),(HW+o,.9),(HW+o,2.5),(HW-.35,3.75),(1.3,CH+.62),(-1.3,CH+.62),(-HW+.35,3.75),(-HW-o,2.5)]; n=len(pr_)
    hw=[(c,sd) for c,sd in dict(enumerate([WN(-5.4,5.4),WN(0),WN(-5.2,5.2),WN(7.0),WN(-7.0),WN(6.6),WN(7.0),WN(-7.0)]))[k]]
    for i in range(n):
        a,b=pr_[i],pr_[(i+1)%n]; sd=1 if i==5 else -1 if i==11 else 0
        def m(u,v,i=i,sd=sd):
            s=-SL+2*SL*u
            if sd:
                if any(abs(s-c)<.55 and s_==sd for c,s_ in hw) and .08<v<.92: return None
                if any(abs(s-c)<.9 and s_==sd for c,s_ in hw): return DK
            if abs(u-.5)>.46: return DK
            if i in(1,3): return OC
            if i==2: return TC if (k%2==0 and .3<u<.7) else WH
            return WH
        q.grid(lambda u,v:bend(-SL+2*SL*u,a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v),44,4 if sd else 2,None,smooth=False,flip=True,mfn=m)
    for e in(-1,1): q.grid(lambda u,v:(lambda A,B:tuple(V(bend(e*SL,A[0],A[1]))*(1-v)+V(bend(e*(SL+.5),B[0],B[1]))*v))((lambda t:(pr_[int(t)%n][0]*(1-t%1)+pr_[(int(t)+1)%n][0]*(t%1),pr_[int(t)%n][1]*(1-t%1)+pr_[(int(t)+1)%n][1]*(t%1)))(u*n),(lambda t:((pr_[int(t)%n][0]*(1-t%1)+pr_[(int(t)+1)%n][0]*(t%1))*.42,(pr_[int(t)%n][1]*(1-t%1)+pr_[(int(t)+1)%n][1]*(t%1)-1.2)*.62+1.2))(u*n)),n*2,2,DK,smooth=False,flip=e>0); 
    for s in(-SL+.12,-SL*.5,0,SL*.5,SL-.12): q.tube([bend(s,a*1.006,h*1.0+(.02 if h>1 else -.02)) for a,h in pr_],.085,'hull#cfc8b6',8,closed=True)
    for s in(-6.5,-3.2,3.2,6.5):
        with at(q,s,0,-.85): q.box((0,0,-.06),(1.6,3.8,.12),'radiator' if abs(s)>5 else 'hull#cfcabb',.03,2)
    for sd in(-1,1): q.tube([bend(-SL+.4+i*(2*SL-.8)/8,sd*(HW+o+.09),.35) for i in range(9)],.06,CU,8); 
    with at(q,2.6,HW+o-.02,1.6): rcs(q,(0,0,0),(-pi/2,0,0),1.1) if k%2==0 else None
    q.box(bend(-1.2,HW+o+.02,-.02),(.2,.05,.2),'EMIT_fff6e0_9',.02,2,rot=(0,1.2/R,0))
    if k%2==0: # spoke outer sleeve
        q.lathe([(1.35,-(R-CH-.7)),(1.05,-(R-CH-2.0)),(1.0,-(R-CH-3)),(1.0,-4.2),(1.35,-3.4)],WH,24,cap=False); [q.torus((0,0,-z),1.03,.05,DK,24,6) for z in(6,10,14,18,22)]; [q.tube([(x*1.06,.4,-4),(x*1.06,.4,-(R-CH-1.4))],.05,CU,8) for x in(-1,1)]; q.lathe([(1.02,-15.5),(1.02,-14.3)],OC,24,cap=False)
    XT=q; L=R*(rad(45)-ARC)/2
    with q.at(0,0,0,0,-rad(22.5),0):
        q.grid(lambda u,v:(lambda b_,s:bend(s,1.35*math.cos(b_),1.18+1.55*math.sin(b_)))(u*2*pi,-L+2*L*v),20,8,None,closed_u=True,flip=False,mfn=lambda u,v:WH if .12<v<.88 else DK); [q.tube([bend(-L+2*L*t,1.45*math.cos(b_),1.18+1.65*math.sin(b_)) for b_ in[j*pi/8 for j in range(16)]],.07,'hull#cfc8b6',6,closed=True) for t in(.25,.5,.75)]
    # tension cable between modules
# hub exterior rotating drum
XH=Part('XH'); XH.lathe([(2.4,-5.4),(3.3,-4.8),(3.5,-3.2),(3.5,3.2),(3.2,4.6),(2.5,5.0)],WH,48,'y',cap=False); [XH.torus((0,y,0),3.52,.09,DK,48,8,'y') for y in(-3.2,-1.6,1.6,3.2)]; XH.lathe([(3.53,-.5),(3.53,.5)],OC,48,'y',cap=False); [XH.box((3.56*math.cos(a),0,3.56*math.sin(a)),(.2,2.6,.9),'hull#cfcabb',.05,3,rot=(0,-a,0)) for a in[k*pi/4+pi/8 for k in range(8)]]
for j in range(8): a=j*pi/4+pi/8; [XH.tube([(3.4*math.cos(a),y*1.0,3.4*math.sin(a)),((R-CH-.4)*math.cos(a+.0),y*.9,(R-CH-.4)*math.sin(a))],.035,'steel',6) for y in(-3,3)]
# ---------------- exterior: node, spine, tanks, radiators, engines ----------------
XN=Part('XN'); XN.lathe([(2.45,5.15),(2.6,5.6),(2.3,6.4),(2.2,8.6),(2.55,9.6),(2.75,10.6)],WH,48,'y',cap=False); XN.lathe([(2.75,13.4),(2.5,14.4),(2.1,15.0),(2.05,16.6),(1.75,16.95)],WH,48,'y',cap=False)
with XN.look(lambda c:(c[0]*3,c[1],c[2]*3)): # the shell is open behind each port
    XN.grid(lambda u,v:(2.75*math.cos(u*2*pi),10.6+2.8*v,2.75*math.sin(u*2*pi)),112,22,None,closed_u=True,mfn=lambda u,v:None if min(math.hypot(10.6+2.8*v-YP,2.75*(((u*2*pi-j*pi/2+pi)%(2*pi))-pi)) for j in range(4))<.87 else WH)
if 1: [XN.torus((0,y,0),r,.07,DK,48,8,'y') for y,r in((6.4,2.32),(8.6,2.24),(10.6,2.78),(13.4,2.78),(16.6,2.08))]; XN.lathe([(2.24,7.2),(2.24,7.9)],OC,48,'y',cap=False)
for a in range(4):
    with XN.at(0,YP,0,0,-a*pi/2,0):
        XN.lathe([(1.15,2.6),(.95,3.0),(.85,3.55),(.85,3.8)],WH,32,'x',cap=False); dockring(XN,(3.9,0,0),(0,pi/2,0),.56); [XN.box((3.3,math.cos(b)*1.02,math.sin(b)*1.02),(.3,.12,.12),'EMIT_7fff9a_7' if i%2 else 'EMIT_ff5a3a_7',.02,2,rot=(b,0,0)) for i,b in enumerate([k*pi/2+pi/4 for k in range(4)])]; XN.poly([(-.05,-.32),(.05,-.32),(.05,-.05),(.32,-.05),(.32,.05),(.05,.05),(.05,.32),(-.05,.32),(-.05,.05),(-.32,.05),(-.32,-.05),(-.05,-.05)],'PLAIN_efe9da_.6_0',.02,'x') if 0 else None; XN.box((2.95,1.35,0),(.1,.5,.5),'PLAIN_1c1b19_.7_0',.01); XN.box((3.02,1.35,0),(.02,.42,.05),'PLAIN_efe9da_.6_0'); XN.box((3.02,1.35,0),(.02,.05,.42),'PLAIN_efe9da_.6_0')
    b=a*pi/2+pi/4; rcs(XN,(2.18*math.cos(b),15.6,2.18*math.sin(b)),(0,pi/2-b,0) if False else (0,-b+pi/2,0),1.3); XN.box((2.3*math.cos(b),8.2,2.3*math.sin(b)),(.3,1.4,.7),'hull#cfcabb',.05,3,rot=(0,-b,0))
XN.tube([(1.5,16.2,1.5),(3.2,16.4,3.2)],.05,'steel',8); 
with XN.at(3.4,16.4,3.4,-.9,0,.4): XN.lathe([(.05,0),(.4,.08),(.8,.3),(1.05,.58),(1.0,.58),(.76,.33),(.38,.12),(0,.06)],'hull#d9d4c6',36,cap=False); XN.tube([(0,0,.06),(0,0,.7)],.03,'steel',6)
XS=Part('XS')
from math import cos,sin
def tr3(p,y0,y1,r,n):
    C=[(cos(b)*r,sin(b)*r) for b in(pi/4,3*pi/4,5*pi/4,7*pi/4)]
    for x,z in C: p.tube([(x,y0,z),(x,y1,z)],.13,'paint#8d8a7c',10)
    for i in range(n+1):
        y=y0+(y1-y0)*i/n
        for (a,b),(c,d) in zip(C,C[1:]+C[:1]): p.tube([(a,y,b),(c,y,d)],.08,'paint#8d8a7c',8); (p.tube([(a,y,b),(c,y+(y1-y0)/n,d)],.055,'paint#8d8a7c',6) if i<n else None)
XS.lathe([(2.4,-5.6),(3.0,-6.2),(3.0,-7.6),(2.2,-8.2)],WH,40,'y',cap=False); tr3(XS,-46,-7.6,2.2,14); XS.tube([(0,-8,0),(0,-46,0)],.5,'hull#cfcabb',16); XS.box((1.3,-27,1.3),(.5,37,.4),'hull#8a857a',.05,2)
for i,y in enumerate((-13.5,-21.5,-29.5)):
    for s in(-1,1):
        c=(s*4.9,y,0); XS.lathe([(3.05*sin(t),-3.05*cos(t)) for t in[k*pi/20 for k in range(21)]],'hull#d9d4c6',44,'y',c=c); XS.torus(c,3.08,.09,DK,44,8,'y'); XS.torus((c[0],y,0),3.08,.06,CU,44,8,'x'); XS.lathe([(3.0*sin(t),3.0*cos(t)) for t in(.0,.12,.24)],OC,24,'x' if 0 else 'y',c=(c[0],y+.06,0)); [XS.tube([(s*1.6,y+q,z),(s*2.6,y+q*1.4,z*1.1)],.12,'steel',8) for q in(-1,1) for z in(-1.5,1.5)]; XS.tube([(c[0],y+3.05,0),(c[0]-s*1.4,y+3.7,0),(s*1.2,y+3.4,.6)],.14,CU,10,smoothn=5)
for s in(-1,1): # copper radiators above and below
    for y in(-15,-26.5): 
        XS.box((0,y,s*2.9),(.5,9,.35),'steel',.05,2); 
        for k in range(4): XS.box((0,y-3.6+k*2.4,s*8.6),(.07,2.25,11),'PLAIN_9a5a30_.38_1',.02,1); [XS.tube([(q*.06,y-3.6+k*2.4+o_,s*3.1),(q*.06,y-3.6+k*2.4+o_,s*14)],.03,CU,6) for q in(-1,1) for o_ in(-.75,-.25,.25,.75)]
        XS.tube([(0,y-4.8,s*14.1),(0,y+4.8,s*14.1)],.09,'steel',8)
XS.lathe([(6.4,-36.6),(6.5,-36.9),(6.3,-37.2),(1.2,-37.4)],'hull#6a655a',56,'y',cap=False); XS.lathe([(1.2,-36.4),(6.4,-36.6)],'foil',56,'y',cap=False); XS.lathe([(2.4,-38),(3.4,-40),(3.4,-44),(2.6,-46.5)],WH,40,'y'); [XS.torus((0,y,0),3.44,.09,DK,40,8,'y') for y in(-40,-42,-44)]; [bell(XS,(3.0*cos(b),-46.6,3.0*sin(b)),1.75,4.2,ribs=6) for b in(pi/2,pi/2+2*pi/3,pi/2+4*pi/3)]; [XS.tube([(3.0*cos(b),-46,3.0*sin(b)),(2.0*cos(b),-43,2.0*sin(b))],.25,'steel',10) for b in(pi/2,pi/2+2*pi/3,pi/2+4*pi/3)]
for s in(-1,1): XS.box((s*2.62,-7.0,.0),(.01,1.3,3.4),'DECAL_name',0,uvr=(0,0,1,1),face='+x' if s>0 else '-x') if 0 else None
XH.grid(lambda u,v:(3.60*cos((u-.5)*1.7+pi/2),-2.4+1.5*v,3.60*sin((u-.5)*1.7+pi/2)),16,2,'DECAL_name',flip=True,uvfn=lambda u,v:(1-u,v))
# ---------------- anchors ----------------
def emp(n,k,s,y,h,rz=0): a=-(k*pi/4); v=M.Rotation(a,4,'Y')@V(bend(s,y,h)); empty('P_'+n,tuple(v))
for k,n in enumerate(NAMES): emp(n,k,0 if k not in(0,2,4,6) else 1.6,0,0)
emp('helm',0,-3.3,1.25,0); emp('rotctl',4,3.4,1.3,0); emp('rotctl2',0,-3.3,-1.25,0); emp('nav',0,3.3,-1.25,0); emp('medbed',3,-4.5,-1.3,0); emp('vault',6,3.6,1.3,0); emp('breaker',4,6.4,-1.8,0); emp('pumps',4,-3.2,-1.5,0); emp('suits',7,-3,1.9,0); emp('airlock',7,5.6,1.5,0); emp('labc',5,2.6,1.3,0); emp('galley',2,3.4,1.7,0); emp('table',2,-4.4,1.6,0)
for i,q in enumerate(PODS): emp(f'cryo{i}',3,q,-.25,0); emp(f'cryobed{i}',3,q,PODY,0); emp(f'cryoside{i}',3,q+1.1,2.05,.08)
for i,(s,q) in enumerate(((-5.9,1),(-2.6,1),(2.6,1),(5.9,1),(-5.9,-1),(-2.6,-1))): emp(f'bunk{i}',1,s,q*1.5,0)
for a in range(4): v=M.Rotation(-a*pi/2,4,'Y')@V((3.92,0,0)); empty(f'P_port{a}',(v.x,YP,v.z)); v=M.Rotation(-a*pi/2,4,'Y')@V((1.2,0,0)); empty(f'P_portin{a}',(v.x,YP,v.z))
empty('P_node',(0,8,0)); empty('P_hub',(0,3,0)); empty('P_cupola',(0,16.9,0)); [empty(f'P_eng{i}',(3.0*cos(b),-50.9,3.0*sin(b))) for i,b in enumerate((pi/2,pi/2+2*pi/3,pi/2+4*pi/3))]
# ---------------- build ----------------
KI={n:i for i,n in enumerate(NAMES)}
def bld(L): return [q.build() for q in L]
A=bld(PARTS); U=bld(FURN); GG=bld(PIN); XO=bld(XM); X2=bld([XH,XN,XS]); PO=bld(PD); LO=[]; SO=[]
for q,u in SPN:
    o=q.build(); SO.append(o)
    for k_,v_ in u.items(): o[k_]=v_
for o in A+U+GG:
    n=o.name.split('_')[-1]
    if n in KI: turn(o,KI[n])
    elif n.startswith('tun'): o.rotation_euler=(0,-(int(n[3:])+.5)*pi/4,0)
for k,o in enumerate(XO): turn(o,k)
for q,a in LI: o=q.build(); LO.append(o); o.rotation_euler=(0,-a*pi/2,0); o['spoke']=a; o.location=M.Rotation(-a*pi/2,4,'Y')@V((0,0,-R+.0))
for o,g_ in zip(LO[-len(LI):],LG):
    for q in g_: q.parent=o; LO.append(q.build())
for i,o in enumerate(PO): o['door']=0
for q,a in CAMP: q.parent=PO[a]; q.build()['ax']='x'
bpy.context.view_layer.update()
WC=[(o,t,d) for o,t,d in ALLCOLS if o.name not in('R_node',)]; NC=[(o,t,d) for o,t,d in ALLCOLS if o.name=='R_node']
import kit
kit.ALLCOLS[:]=WC; build_cols('COL_wheel'); kit.ALLCOLS[:]=NC; build_cols('COL_node')
for o in bpy.data.objects:
    if o.name.startswith('COL'): o.hide_render=True
for o in GG: o.hide_render=True
def podshade():
    L=[]
    for i,q in enumerate(PODS):
        p=Part(f'PSH{i}')
        with at(p,q,PODY,0):
            K_=.61; P=lambda d:[(-(y+(d if y>0 else -d))*K_,(x+(d if x>0 else -d))*K_) for x,y in((-2.167,-.507),(-1.673,-1),(1.836,-1),(2.332,-.501),(2.332,.501),(1.836,1),(-1.673,1),(-2.167,.507))]
            for a,z0,z1,m in(((P(0),.0,.31,'PLAIN_c9c7be_.6')),((P(.035),.30,.35,'PLAIN_3a4450_.6')),((P(-.03),.35,.52,'PLAIN_171e2b_.8')),((P(.035),.52,.57,'PLAIN_3a4450_.6')),((P(0),.57,.70,'PLAIN_c9c7be_.6')),((P(-.12),.70,.79,'PLAIN_c9c7be_.6'))):
                p.poly(a,m,z1-z0); vs=[v for f_ in list(p.bm.faces)[-(len(a)+2):] for v in f_.verts]; bmesh.ops.translate(p.bm,verts=list(set(vs)),vec=p.stack[-1].to_3x3()@V((0,0,z0)))
        o=p.build(); turn(o,3); L.append(o)
    bpy.context.view_layer.update(); return L
if arg('ao'): 
    [setattr(o,'hide_render',True) for o in A+U]; bake_ao(XO+X2+PO+LO+SO+[o for o in bpy.data.objects if o.name[:7] in('A_hcam_','A_hwhee')],10,2.2); [setattr(o,'hide_render',False) for o in A+U]
if arg('bake'):
    [setattr(o,'hide_render',True) for o in XO+X2]; PSH=podshade(); bake_lit(A,U,'peren',2048,(('lamp',0.0,True),),samples=int(os.environ.get('SPP',32)),vsamples=40,also=PSH); [bpy.data.objects.remove(o) for o in PSH]
if arg('shot'):
    def rp(k,s,y,h): return tuple(M.Rotation(-k*pi/4,4,'Y')@V(bend(s,y,h)))
    for i,(c,l,le) in enumerate([((58,40,30),(0,-10,0),26),((26,46,-12),(0,6,-4),24)]): 
        if arg('s%d'%i): [setattr(o,'hide_render',True) for o in A+U]; render(SCR+f'/p{i}.jpg',c,l,le,(720,405),12,sky=(.02,.02,.03),sky_e=.6,sun_e=5); [setattr(o,'hide_render',False) for o in A+U]
    if arg('i1'): podshade()
    for i,(k,a,b) in enumerate([(0,(7.4,0,1.7),(-4,0,1.2)),(3,(4.9,-1.4,1.9),(-3,2.0,.5)),(6,(-7.6,0,1.7),(4,.2,1.2)),(2,(7.6,0,1.7),(-4,0,1.1))]):
        if arg('i%d'%i):
            sc=bpy.context.scene; up=V(rp(k,a[0],a[1],a[2]+1))-V(rp(k,*a)); M_=M.Rotation(k*pi/4,4,'Y'); 
            for o in bpy.data.objects:
                if o.parent is None: o.matrix_world=M_@o.matrix_world
            bpy.context.view_layer.update(); [setattr(o,'hide_render',True) for o in XO+X2]; render(SCR+f'/pi{i}.jpg',bend(*a),bend(*b),17,(640,360),24,sky_e=0,sun_e=0,expo=.4); [setattr(o,'hide_render',False) for o in XO+X2]; M_=M_.inverted()
            for o in bpy.data.objects:
                if o.parent is None: o.matrix_world=M_@o.matrix_world
export('perennial')
