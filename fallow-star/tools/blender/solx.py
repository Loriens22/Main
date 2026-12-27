"""SOLSTICE, rooms aft: engineering control, engine room (pictures 06 and 07), observation gallery, field core (picture 08).
What glows with the machine's power is baked as light set B and kept in parts G_*, so that the game can run it up and down.
python solx.py [bake] [shot vX]"""
from solthings import *
from math import radians
import solkit as K_
reset(); M0=-1.6; HE=3.2
GSET|={'EMIT_ff9226_4','EMIT_ff7212_4','EMIT_fff0a0_12','EMIT_ffb040_9','EMIT_ff7a1c_6','EMIT_e8480e_4','EMIT_a8240a_2.5','EMIT_5a0e06_1.5','EMIT_8fd0ff_3','EMIT_0a3f86_1','EMIT_1570bd_1','EMIT_1c80d2_1','EMIT_2288dc_1.05','EMIT_6fd4ff_5','EMIT_0f5fae_1.5','EMIT_43c4ff_3','EMIT_ffffff_9','EMIT_ff5aa8_6','EMIT_c81e6a_4','EMIT_ff2a10_3','EMIT_ffe9cf_7'}
scrn=lambda nm:(lambda p,a,b,c,d,r=None:m_screen(p,a,b,c,d,nm))
CH_=[]; MV_=[]
def seat(n,x,y,z,rz,**k): c=chair(n,(0,0,0),**k); c.origin=V((x,y,z)); c.rot=(0,0,rz); CH_.append(c); return c
def spin(n,o,ax,rpm,room): p=Part('A_spin_'+n,origin=o); p.props=dict(ax=ax,rpm=rpm,room=room); MV_.append(p); return p
GL=[]
def gl(n): p=Part('G_'+n); GL.append(p); return p
def rail2(p,P,h=1.05,m='PLAIN_8b939c_.35_0',col=True,mid=(.55,),post=1.45,r=.024):
    """steel tube rail along a line of points (feet)"""
    P=[V(q) for q in P]; up=V((0,0,h)); p.tube([tuple(q+up) for q in P],r,m,9)
    for k in mid: p.tube([tuple(q+up*k) for q in P],r*.72,m,8)
    for a,b in zip(P,P[1:]):
        L=(b-a).length; n=max(1,round(L/post)); [p.tube([tuple(a+(b-a)*i/n),tuple(a+(b-a)*i/n+up)],r*.85,m,8) for i in range(n+1)]; [p.lathe([(r*1.5,-.03),(r*1.5,.03)],m,9,c=tuple(a+(b-a)*i/n+up)) for i in range(n+1)]
        if col and L>.05: c=(a+b)/2+up/2; p.colbox(tuple(c),(L,.06,h),rot=(0,-atan2(b.z-a.z,hypot(b.x-a.x,b.y-a.y)),atan2(b.y-a.y,b.x-a.x)))
def steps(p,x0,x1,ya,za,yb,zb,m='tread#aab2ba',rails=(1,1),ax='y'):
    """ship's stair along y or x"""
    T=(lambda u,v,z:(u,v,z)) if ax=='y' else (lambda u,v,z:(v,u,z)); n=max(2,round(abs(zb-za)/.21)); d=(yb-ya)/n; h=(zb-za)/n; D=(lambda a,b,c:(a,b,c)) if ax=='y' else (lambda a,b,c:(b,a,c))
    for i in range(n):
        y=ya+d*(i+.5); z=za+h*(i+1) if h>0 else za+h*i; p.box(T((x0+x1)/2,y,z-.02),D(x1-x0-.10,abs(d)+.03,.04),m,.004,1); q=1 if d>0 else -1; ed=(y+d/2) if h<0 else (y-d/2); p.box(T((x0+x1)/2,ed,z-.012),D(x1-x0-.12,.024,.026),YEL,.003,1); p.colbox(T((x0+x1)/2,y,z-.12),D(x1-x0,abs(d)+.02,.24))
    for x in(x0+.03,x1-.03): p.tube([T(x,ya,za-.08),T(x,yb,zb-.08)],.055,'PLAIN_3a3e45_.45_0',6)
    for k,x in enumerate((x0+.04,x1-.04)):
        if rails[k]: rail2(p,[T(x,ya,za),T(x,yb,zb)],1.0,post=1.1)
# ================================================================ engineering control
p,f=cell('engc',-6.5,6.5,-38.1,-27.9,M0,HE,[('y+',0,1.5,2.1),('y-',0,1.5,2.1)],301,'y',30,2,1.5,cor=.40,skip='y-',up=[m_plain,m_breaker,m_pipes,m_split],low=[m_plain,m_locker,m_pipes,m_vent],free={'x-':[(-37,-29)],'x+':[(-37,-29)]},fix={'x-':{1:(None,scrn('SCR_sol_incident')),4:(None,scrn('SCR_sol_pumps'))},'x+':{1:(None,scrn('SCR_sol_reactor')),4:(None,scrn('SCR_sol_diag'))},'y+':{0:(m_ext,m_com)}},fl='tread#aab2ba')
ROOMS+=[(-5.9,-1.2,-38.5,-38.1,M0+.85,M0+2.35),(1.2,5.9,-38.5,-38.1,M0+.85,M0+2.35)]
WIN=[(-3.55,4.5,.92,2.30),(3.55,4.5,.92,2.30)] # panes that look down on the machine: (centre, width, foot, head)
with wl(p,'y-',6.5,-38.1,M0):
    L=13.; OPS=[(6.5,1.5,0,2.1)]+[(6.5-c,w,a,b) for c,w,a,b in WIN]
    wallrect(p,'y',.0,0,L,0,HE,OPS,WG,.09); wallrect(p,'y',.0,0,L,0,HE,OPS,None,.12,.12); frame(p,6.5,1.5,2.1,HE,.40); p.box((6.5,.10,-.012),(1.52,.42,.034),'steel',.006,1); cornice(p,0,L,HE,.40)
    for c,w,a,b in OPS[1:]:
        [p.box((c,.07,z),(w+.16,.34,.09),CH,.012,1) for z in(a-.03,b+.03)]; [p.box((c+s*(w/2+.03),.07,(a+b)/2),(.09,.34,b-a+.1),CH,.012,1) for s in(-1,1)]; [p.box((c+(k-1)*w/3+w/6*0,.07,(a+b)/2),(.05,.16,b-a),CH,.006,1) for k in(.5,1.5)]; f.box((c,.07,(a+b)/2),(w,.02,b-a),'GLASS_engine',0); m_vent(p,c-w/2,c-.02,.12,.80); m_locker(p,c+.02,c+w/2,.12,.80); p.box((c,-.055,b+.16),(w,.012,.03),LB,0)
for k,(x,nm) in enumerate(((-4.6,('SCR_sol_reactor','SCR_sol_therm')),(-2.35,('SCR_sol_field2','SCR_sol_sym')),(2.35,('SCR_sol_busses','SCR_sol_power')),(4.6,('SCR_sol_pumps','SCR_sol_cool')))):
    with f.at(x,-37.05,M0,rz=pi): # low desks under the panes: one looks over them
        w=2.05; prof=[(0,0),(-.16,0),(-.16,.08),(-.42,.10),(-.60,.62),(-.66,.66),(-.66,.71),(-.12,.93),(0,.93)]; q=f.poly(prof,WG,w,'x',.008); bmesh.ops.translate(f.bm,verts=list({v for g in q for v in g.verts}),vec=f.stack[-1].to_3x3()@V((-w/2,0,0)))
        with f.at(0,-.39,.832,rx=.388):
            f.box((0,0,0),(w-.10,.50,.012),CK,.004,1); K_.SCREENS+=list(nm)
            for i in(0,1): f.box((-.50+1.0*i,.05,.012),(.62,.35,.008),nm[i],0,uvr=(0,0,1,1),face='+z')
            [f.box((-.93+.04*(i%4),-.10+.045*(i//4),.014),(.030,.032,.014),['PLAIN_d9d5c8_.5_0',ORG,'PLAIN_9aa4ab_.5_0',TEAL][(i*7)%4],.003,1) for i in range(20)]; [f.cyl((.0,-.16+.09*i,.014),.022,.024,'PLAIN_16181b_.45_0',14) for i in range(4)]; [f.box((-.75+.05*i,-.20,.012),(.03,.03,.012),REDP if i%5==0 else 'PLAIN_d9d5c8_.5_0',.003,1) for i in range(30)]
        f.box((0,-.665,.69),(w-.06,.012,.014),LB,0)
    f.colbox((x,-36.75,M0+.5),(2.1,.7,1.0)); seat(f'A_seat_eng{k}',x,-35.75,M0,pi)
with f.at(0,-33.0,M0): # table with the ship cut open, and the shutdown post beside it
    f.box((0,0,.44),(3.3,1.5,.86),WG,.03,2); f.box((0,0,.90),(3.5,1.7,.06),CK,.02,2); f.box((0,0,.934),(3.2,1.4,.008),'SCR_sol_section',0,uvr=(0,0,1,1),face='+z'); K_.SCREENS.append('SCR_sol_section'); f.colbox((0,0,.47),(3.5,1.7,.94)); f.tube([(-1.76,-.86,.90),(1.76,-.86,.90),(1.76,.86,.90),(-1.76,.86,.90)],.018,'steel',8,closed=True); [f.box((s*1.655,0,.45),(.012,1.1,.5),WH,.01,1) for s in(-1,1)]; mug(f,(1.6,.6,.93),'PLAIN_41474e_.4_0')
for s in(-1,1): # two posts: both have to be pressed
    q=Part(f'S_scram{0 if s<0 else 1}',origin=(s*2.6,-33.,M0+1.05)); q.box((0,0,-.5),(.26,.26,1.10),WG,.02,1); q.box((0,0,.075),(.30,.30,.05),YEL,.01,1); q.lathe([(.05,.10),(.05,.13),(.085,.14),(.09,.17),(.075,.20),(0,.21)],REDP,22); q.tube([(-.13,-.13,.10),(-.13,-.13,.24),(.13,-.13,.24),(.13,-.13,.10)],.010,'steel',7); q.tube([(-.13,.13,.10),(-.13,.13,.24),(.13,.13,.24),(.13,.13,.10)],.010,'steel',7); q.box((0,-.1505,-.02),(.24,.002,.0468),'DECAL_SHUT DOWN',0,uvr=(0,0,1,1),face='-y'); MV_.append(q); f.colbox((s*2.6,-33.,M0+.6),(.3,.3,1.2))
# baffles hung from the deck head against the noise
for i in range(9): y=-37.3+1.1*i; [f.box((x,y,M0+HE-.30),(2.4,.07,.34),'cloth#4a545e',.02,2) for x in(-4.9,4.9)]
for s in(-1,1): # pumps behind the side walls' grilles, seen working
    for k in range(3):
        y=-30.4-1.5*k if s<0 else -30.4-1.5*k
        with wl(f,'x-' if s<0 else 'x+',s*6.38,y,M0): f.box((0,-.34,.20),(1.2,.62,.40),CH,.02,1); f.lathe([(.0,-.42),(.20,-.40),(.24,-.34),(.24,.10),(.17,.16),(.17,.34),(0,.36)],['PLAIN_4f8aa8_.4_0','PLAIN_c5763a_.4_0'][k%2],22,'x',c=(0,-.34,.66)); [f.torus((q,-.34,.66),.245,.016,'steel',22,6,'x') for q in(-.30,-.18,-.06,.06)]; f.tube([(.44,-.34,.66),(.52,-.34,.90),(.52,-.20,1.3),(.52,-.10,1.62)],.055,'steel',10,smoothn=4); gauge(f,(-.44,-.66,.28),.05); f.colbox((0,-.34,.45),(1.2,.62,.9))
        o=spin(f'eng{(0 if s<0 else 3)+k}',(s*(6.38-.34),y+(-.44 if s<0 else .44)*1.0,M0+.66),'y',520+60*k,'engc'); o.lathe([(.13,-.02),(.15,0),(.13,.02),(.03,.03),(0,.03)],'steel',18,'y'); [o.box((.085*cos(a),0,.085*sin(a)),(.12,.05,.026),ORG,.004,1,rot=(0,-a,0)) for a in[2*pi*j/5 for j in range(5)]]
seat('A_seat_eng4',-4.9,-32.6,M0,pi/2) if 0 else None
door('engine','y',-38.25,0,M0,1.5,label='ENGINE ROOM',m='cabin#d7a24a')
# ================================================================ engine room
EX,EY0,EY1,EZ,EH=7.5,-58.,-38.4,-6.,11.; p,f=rm('eng'),fu('eng'); ROOMS+=[(-EX,EX,EY0,EY1,EZ-.02,EZ+EH),(-.75,.75,-38.45,-38.05,M0,M0+2.1)]
DW='cabin#8b8580'; DW2='cabin#5d5b62'; RB='PLAIN_26262b_.42_0'; GR_='grate#8a8f96'
def fl(P,x0,x1,y0,y1,z,m,th=.10,under=True):
    with P.look(((x0+x1)/2,(y0+y1)/2,z+4)): P.grid(lambda u,v:(x0+(x1-x0)*u,y0+(y1-y0)*v,z),max(1,int((x1-x0)/1.3)),max(1,int((y1-y0)/1.3)),m,smooth=False)
    if under:
        with P.look(((x0+x1)/2,(y0+y1)/2,z-4)): P.grid(lambda u,v:(x0+(x1-x0)*u,y0+(y1-y0)*v,z-th),max(1,int((x1-x0)/2)),max(1,int((y1-y0)/2)),'darkmetal',smooth=False)
    P.colbox(((x0+x1)/2,(y0+y1)/2,z-th/2),(x1-x0,y1-y0,th))
fl(p,-EX,EX,EY0,EY1,EZ,'tread#aab2ba',.2,False); GY=4.95; TOPX=5.55; KN=M0+1.35 # the walls lean in from KN to the roof
# side walls: upright below, leaning above, ribs on them, crossed braces between
for s in(-1,1):
    with p.look((0,-48,-1)):
        p.grid(lambda u,v:(s*EX,EY0+(EY1-EY0)*u,EZ+(KN-EZ)*v),16,4,DW2,smooth=False); p.grid(lambda u,v:(s*mixv(EX,TOPX,v),EY0+(EY1-EY0)*u,mixv(KN,EZ+EH,v)),16,4,DW,smooth=False)
    p.colbox((s*(EX+.05),(EY0+EY1)/2,EZ+EH/2),(.2,EY1-EY0,EH)); lean=atan2(EX-TOPX,EZ+EH-KN); ll=hypot(EX-TOPX,EZ+EH-KN); n=9
    for k in range(n+1):
        y=EY1-.12-(EY1-EY0-.24)*k/n; p.box((s*(EX-.12),y,(EZ+KN)/2),(.30,.34,KN-EZ+.1),RB,.02,1)
        with p.at(s*EX,y,KN,ry=-s*lean): p.box((-s*.17,0,ll/2),(.42,.36,ll+.1),RB,.025,1); p.box((-s*.385,0,ll*.45),(.012,.14,ll*.6),DW2,0); [p.cyl((-s*.385,q,z),.022,.02,'steel',7,'x') for q in(-.12,.12) for z in(.3,1.2,2.4,3.6)]
        if k==n: continue
        ym=y-(EY1-EY0-.24)/n/2; w=(EY1-EY0-.24)/n-.40
        with p.at(s*EX,ym,KN,ry=-s*lean): # panel: two crossed braces, a mesh, a lamp along its foot
            p.box((-s*.03,0,ll*.52),(.05,w,ll*.80),DW2,.01,1); d=ll*.72; an=atan2(w-.1,d); [p.box((-s*.085,0,ll*.52),(.06,.075,hypot(w-.1,d)),'PLAIN_55524e_.45_0',.008,1,rot=(q*an,0,0)) for q in(-1,1)]; p.box((-s*.10,0,ll*.52),(.05,.20,.20),'PLAIN_55524e_.45_0',.01,1); [p.box((-s*.07,q*(w/2-.03),ll*.52),(.07,.06,ll*.80),RB,.008,1) for q in(-1,1)]; p.box((-s*.16,0,.16),(.22,w-.1,.07),CH,.015,1); p.box((-s*.17,0,.119),(.14,w-.24,.012),LA,0); alight(tuple(p.stack[-1]@V((-s*.17,0,.09))),26,.14,w-.3); alight(tuple(p.stack[-1]@V((-s*.17,0,.22))),20,.14,w-.3,rot=(pi,0,0))
        if k%2==0: p.box((s*(EX-.07),ym,M0-1.4),(.10,w,1.5),DW,.015,1); m_=['PLAIN_a7b0b8_.35_0','PLAIN_c5763a_.4_0','rubber']; [p.tube([(s*(EX-.18),ym-w/2+.25+.3*j,EZ+.1),(s*(EX-.18),ym-w/2+.25+.3*j,M0-.2)],.05+.015*(j%3),m_[j%3],10) for j in range(5)]
        else:
            with wl(p,'x-' if s<0 else 'x+',s*(EX-.05),ym,EZ): m_breaker(p,-w/2,w/2-.02,1.2,2.6); m_vent(p,-w/2,w/2-.02,.15,1.1); m_locker(p,-w/2,w/2-.02,2.7,3.9)
# end walls
for y,s in((EY1,1),(EY0,-1)):
    with p.look((0,-48,-1)):
        def ew(u,v):
            x=-EX+2*EX*u; z=EZ+EH*v; lim=EX if z<KN else mixv(EX,TOPX,(z-KN)/(EZ+EH-KN))
            if abs(x)>lim+.03: return None
            if s>0 and abs(x)<.75 and M0<z<M0+2.1: return None
            for c,w,a,b in(WIN if s>0 else GW):
                if abs(x-c)<w/2 and M0+a<z<M0+b: return None
            if s<0:
                for c in(-4.4,4.4):
                    if abs(x-c)<.6 and M0<z<M0+2.1: return None
                if abs(x)<2.4 and 1.05<z<3.85: return CK
            return DW if z>M0-.2 else DW2
        GW=[(0,6.6,.92,2.30)]; p.grid(lambda u,v:(-EX+2*EX*u,y,EZ+EH*v),100,74,DW,smooth=False,mfn=ew,cut=True)
    ops=[(0,1.5,M0-EZ,M0-EZ+2.1)]+[(c,w,M0-EZ+a,M0-EZ+b) for c,w,a,b in WIN] if s>0 else [(-4.4,1.2,M0-EZ,M0-EZ+2.1),(4.4,1.2,M0-EZ,M0-EZ+2.1),(0,6.6,M0-EZ+.92,M0-EZ+2.3)]
    with p.at(0,y+s*.03,EZ): wallrect(p,'y',0,-EX,EX,0,EH,ops,None,.12,.12)
    for x in(-6.4,-5.4 if s>0 else -5.35,-3.4 if s<0 else -2.9,2.9 if s>0 else 3.4,5.4 if s>0 else 5.35,6.4): p.box((x,y-s*.10,(EZ+M0-.3)/2-.0),(.26,.22,M0-.3-EZ),RB,.02,1)
with p.at(0,EY1,M0,rz=pi): frame(p,0,1.5,2.1,3,0)
for x in(-4.4,4.4):
    with p.at(x,EY0,M0): frame(p,x*0,1.2,2.1,3,0)
# roof: beams across, two long girders, cable trays, small round spots on hooks
with p.look((0,-48,-2)): p.grid(lambda u,v:(-TOPX+2*TOPX*u,EY0+(EY1-EY0)*v,EZ+EH),4,8,DW2,smooth=False)
p.colbox((0,(EY0+EY1)/2,EZ+EH+.1),(2*TOPX+.6,EY1-EY0,.2)); ZT=EZ+EH
for k in range(9): y=EY1-1.2-(EY1-EY0-2.4)*k/8; p.box((0,y,ZT-.20),(2*TOPX,.30,.40),RB,.02,1); [p.box((s*(TOPX-.75),y,ZT-.62),(1.5,.24,.20),RB,.02,1,rot=(0,s*.62,0)) for s in(-1,1)]
for s in(-1,1): p.box((s*2.6,(EY0+EY1)/2,ZT-.55),(.32,EY1-EY0,.30),'PLAIN_3a3a40_.45_0',.02,1); [p.box((s*2.6,EY1-.9-1.05*k,ZT-.80),(.07,.9,.24),'PLAIN_3a3a40_.45_0',.006,1,rot=((.5 if k%2 else -.5),0,0)) for k in range(18)]; p.box((s*2.6,(EY0+EY1)/2,ZT-1.02),(.28,EY1-EY0,.10),'PLAIN_3a3a40_.45_0',.012,1); cable(p,(s*3.7,EY0+.1),(s*3.7,EY1-.1),ZT-.50,7,.4,int(40+s))
SP=[(-3.4,-40.6),(3.4,-41.),(-4.1,-45.2),(4.1,-46.),(-3.2,-50.4),(3.6,-51.6),(-1.6,-55.6),(2.4,-55.9),(0.6,-43.2),(-.9,-48.)]
for x,y in SP: z=2.9 if abs(x)<3 else 2.6; p.tube([(x,y,ZT-.3),(x,y,z+.18)],.012,RB,6); p.box((x,y,z+.16),(.16,.05,.05),RB,.01,1); p.lathe([(.05,.16),(.115,.08),(.13,0),(.12,-.02)],RB,18,c=(x,y,z)); p.lathe([(.112,-.012),(.06,-.035),(0,-.04)],'EMIT_fff1dc_6',16,c=(x,y,z),cap=False); alight((x,y,z-.06),95,.2,.2)
# wall of light at the far end: five tall panels of tubes
Lw=gl('wall')
for x,w in((-1.86,.92),(-.93,.54),(0,.98),(.93,.54),(1.86,.92)):
    z0,z1=1.15,3.75; [p.box(q,d,CK,.01,1) for q,d in(((x,EY0+.12,z0-.04),(w+.10,.26,.08)),((x,EY0+.12,z1+.04),(w+.10,.26,.08)),((x-w/2-.03,EY0+.12,(z0+z1)/2),(.06,.26,z1-z0+.1)),((x+w/2+.03,EY0+.12,(z0+z1)/2),(.06,.26,z1-z0+.1)))]; n=24; [Lw.cyl((x,EY0+.12,z0+(z1-z0)*(k+.5)/n),.034,w,'EMIT_ffe9cf_7',8,'x') for k in range(n)]; [p.box((x-w/2+w*(j+1)/(int(w/.09)),EY0+.17,(z0+z1)/2),(.012,.012,z1-z0),'PLAIN_6a5a48_.5_0',0) for j in range(int(w/.09)-1)]; alight((x,EY0+.30,(z0+z1)/2),150*w,w,z1-z0,rot=(-pi/2,0,0),col=(1,.86,.68),s='B')
for y in(-42.,-46.5,-51.,-55.5): alight((0,y,ZT-1.1),95,6.,2.4,col=(.30,.40,1),s='B') # what is left of the light when the lamps are down
# walkways at the height of the machine
fl(p,-EX,EX,EY1-2.2,EY1,M0,'tread#aab2ba',.12)
for s in(-1,1): fl(p,min(s*GY,s*EX),max(s*GY,s*EX),EY0,EY1-2.2,M0,GR_,.05)
fl(p,-GY,GY,EY0,EY0+1.6,M0,GR_,.05)
for s in(-1,1): p.box((s*GY,(EY0+EY1-2.2)/2,M0-.13),(.12,EY1-2.2-EY0,.28),'PLAIN_3a3a40_.45_0',.012,1); p.box((s*(GY-.066),(EY0+EY1-2.2)/2,M0-.02),(.010,EY1-EY0-2.4,.045),YEL,0); [p.box((s*(GY+EX)/2,EY1-2.9-2.05*k,M0-.18),(EX-GY,.12,.24),RB,.01,1) for k in range(9)]; rail2(p,[(s*(GY+.05),EY0+1.6,M0),(s*(GY+.05),EY1-2.2,M0)],1.08)
p.box((0,EY1-2.2,M0-.16),(2*GY,.12,.34),'PLAIN_3a3a40_.45_0',.012,1); p.box((0,EY1-2.27,M0-.03),(2*GY,.010,.05),YEL,0); p.box((0,EY0+1.6,M0-.13),(2*GY,.12,.28),'PLAIN_3a3a40_.45_0',.012,1)
SXA,SXB=3.05,3.95; rail2(p,[(-GY-.0,EY1-2.15,M0),(SXA-.02,EY1-2.15,M0)],1.08); rail2(p,[(SXB+.02,EY1-2.15,M0),(GY,EY1-2.15,M0)],1.08,r=.03); rail2(p,[(-GY,EY0+1.55,M0),(GY,EY0+1.55,M0)],1.08)
# lower platform in front of the console, the stair to it, a few steps to the floor
LP=-4.35; LY0,LY1=-43.55,-41.3
fl(p,-2.0,3.95,LY0,LY1,LP,'tread#aab2ba',.10); steps(p,SXA,SXB,EY1-2.2,M0,EY1-2.2-2.7,LP) if 0 else steps(p,SXA,SXB,EY1-2.2,M0,-43.15,LP)
rail2(p,[(3.0,LY1-.03,LP),(-1.97,LY1-.03,LP),(-1.97,LY1-1.0,LP)],1.02); rail2(p,[(3.92,LY0+.03,LP),(2.62,LY0+.03,LP)],1.02); rail2(p,[(3.92,LY0+.03,LP),(3.92,-43.2,LP)],1.02)
[p.tube([(x,y,EZ),(x,y,LP-.08)],.05,'PLAIN_8b939c_.35_0',10) for x in(3.8,1.,-1.85) for y in(LY0+.12,LY1-.12)]; [p.tube([(a,y,EZ+.1),(b,y,LP-.12)],.022,'PLAIN_8b939c_.35_0',7) for a,b in((3.8,1.),(1.,-1.85),(-1.85,1.)) for y in(LY1-.12,)]
steps(p,-43.35,-42.35,-2.0,LP,-3.75,EZ,ax='x')
# ---------------------------------------------------------------- the machine
YF,ZC=-43.95,-2.95; m,mf=rm('mach'),fu('mach'); BZ='ceram#7c5848'; BD='ceram#66504a'; PLT='ceram#7c747c'; SX,SZ=1.28,.86; BL_='PLAIN_2c2628_.38_0'; RR=2.28
G=gl('grid')
CEN=lambda c:(0,YF-4,ZC)
YK=lambda y:float(np.interp(y,[-14.05,-9.3,-7.8,-1,0,2],[-14.05,-11.3,-10.1,-1,0,2])) # the drawing's lengths, pulled out amidships
def bar(P,prof,mt,a0=0,a1=2*pi,n=112,**k): # the body is wide and low: everything turned is pressed into an oval
    n0=len(P.bm.verts); P.lathe([(a,YK(b)) for a,b in prof],mt,n,'y',c=(0,YF,ZC),cap=False,a0=a0,a1=a1,**k)
    for v in list(P.bm.verts)[n0:]: v.co.x*=SX; v.co.z=ZC+(v.co.z-ZC)*SZ
bar(m,[(1.78,-.40),(1.78,-.02),(1.82,.06),(1.96,.12),(2.12,.08),(2.30,-.10),(RR+.08,-.24),(RR+.08,-.60),(RR,-.67),(RR,-1.0)],BZ); bar(m,[(1.775,-.02),(1.80,.075),(1.84,.085)],'PLAIN_a8825e_.35_.3'); bar(m,[(RR,-1.0),(RR+.02,-1.3),(RR+.01,-2.2),(RR-.02,-3.1),(RR-.04,-3.22)],BD); bar(m,[(RR-.04,-3.22),(RR+.0,-3.26),(RR+.36,-3.64),(RR+.39,-3.72),(RR+.39,-4.16),(RR+.30,-4.36),(2.20,-4.50)],BZ); bar(m,[(2.20,-4.5),(2.16,-5.6),(2.05,-6.6),(1.92,-7.4)],BD); bar(m,[(1.92,-7.4),(1.99,-7.44),(1.99,-7.72),(1.86,-7.78),(1.66,-8.6),(1.52,-9.0),(1.60,-9.06),(1.60,-9.3),(1.36,-9.4),(1.2,-10.2),(1.2,-13.8),(1.45,-13.9),(1.45,-14.05)],BZ)
for y in(-1.9,-2.65,-5.05,-6.1,-7.0): bar(m,[(np.interp(-y,[1,3,4.5,5.6,6.6,7.4],[RR+.02,RR-.01,2.2,2.16,2.05,1.92])+q,y+d) for q,d in((-.01,-.02),(.012,-.012),(.012,.012),(-.01,.02))],CK,n=80)
def mon(P,a,y,h=0,r=None): # frame on the skin: x round the body, y along it, z out
    R=(r if r else float(np.interp(-y,[0,.5,1,3.2,4.5,5.6,6.6,7.4,8.6],[RR+.08,RR+.08,RR,RR-.03,2.2,2.16,2.05,1.92,1.66]))); b=atan2(sin(a)*SX,cos(a)*SZ); return P.at(R*SX*cos(a)+h*cos(b),YF+YK(y),ZC+R*SZ*sin(a)+h*sin(b),ry=pi/2-b)
spd=lambda a:hypot(SX*sin(a),SZ*cos(a)) # metres of skin to the radian, for a radius of one
# plates and covers let into the skin
r=random.Random(12)
for y,h_ in((-1.45,.75),(-2.28,.62),(-5.05-.0,.0),(-5.58,.85),(-6.55,.75)):
    if not h_: continue
    for k in range(9):
        a=-.25+k*(pi+.5)/8
        if abs(abs(a-pi/2)-.42)<.24 and y>-5: continue
        w=RR*spd(a)*(pi+.5)/8-.12; t=r.random()
        with mon(m,a,y):
            if t<.55: m.box((0,0,.0),(w*.92,h_*.9,.035),BZ if t<.3 else BL_,.012,1); [m.cyl((sx*w*.40,sy*h_*.38,.02),.012,.012,'steel',6) for sx in(-1,1) for sy in(-1,1)]
            elif t<.75: m.box((0,0,0),(w*.8,h_*.8,.03),CK,.01,1); [m.box((0,(j-3)*h_*.10,.022),(w*.7,.03,.018),BL_,0,rot=(.5,0,0)) for j in range(7)]
            elif t<.88: m.box((0,0,0),(w*.55,h_*.55,.05),'PLAIN_55524e_.45_0',.015,1); m.box((0,-.1,.028),(.22,.06,.006),'PLAIN_c9ced2_.5_0',0); m.box((.12,.08,.028),(.05,.05,.006),REDP,0)
# the hatches at the sides that open on the light within
for i,(a,y) in enumerate(((.12,-2.0),(pi-.12,-2.0),(.05,-5.7),(pi-.05,-5.7))):
    with mon(m,a,y,.0): m.box((0,0,-.02),(1.10,1.10,.10),BL_,.02,1)
    with mon(G,a,y,.0): [G.box((-.36+.12*j,-.36+.12*k,.032),(.10,.10,.004),['EMIT_ffb040_9','EMIT_ff7a1c_6','EMIT_e8480e_4'][min(2,int(hypot(j-3,k-3)/1.7))],0) for j in range(7) for k in range(7)]
    with mon(m,a,y,.0): [m.box((-.42+.12*j,0,.042),(.022,.86,.018),CK,0) for j in range(8)]; [m.box((0,-.42+.12*j,.042),(.86,.022,.018),CK,0) for j in range(8)]
    for q in(-1,1): # two shutters each, sliding round the barrel
        with mon(m,a,y,.0): O=m.stack[-1]@V((q*.235,0,.085)); E_=m.stack[-1].to_euler()
        S_=Part(f'A_shut{i}{"b" if q>0 else "a"}',origin=tuple(O),rot=tuple(E_)); S_.box((0,0,0),(.47,1.0,.045),BZ,.012,1); S_.box((0,0,.026),(.30,.70,.014),BL_,.008,1); S_.box((-q*.19,0,.032),(.03,.30,.03),'steel',.008,1); S_.box((q*.08,.36,.0345),(.16,.05,.002),YEL,0); S_.props=dict(q=q); MV_.append(S_)
# ring of little arched windows, orange, behind the shoulders
for k in range(23):
    a=-.42+k*(pi+.84)/22; w=(RR+.18)*spd(a)*(pi+.84)/22; q=w-.09
    with mon(m,a,-3.45,r=RR+.18):
        with m.at(0,0,0,rx=-.76): m.box((w/2,0,.02),(.075,.50,.07),BL_,.012,1); m.box((0,.22,.02),(w,.07,.06),BL_,.01,1); m.box((0,-.22,.02),(w,.07,.06),BL_,.01,1)
    with mon(G,a,-3.45,r=RR+.18):
        with G.at(0,0,0,rx=-.76,rz=0): G.box((0,0,-.01),(q,.38,.03),'EMIT_ff9226_4' if k%3 else 'EMIT_ff7212_4',0)
    with mon(m,a,-3.45,r=RR+.18): # the corners that make an arch of the opening
        with m.at(0,0,0,rx=-.76): [m.poly([(s_*q/2,-.19),(s_*q/2,-.02),(s_*(q/2-.03),-.10),(s_*(q/2-.09),-.16),(s_*(q/2-.17),-.19)],BL_,.03) for s_ in(-1,1)]
# front: hood, the pillar in the middle, grids that glow on either side
FD=-.42
OA,OB=1.80*SX,1.80*SZ; IN=.84
with m.look((0,YF+6,ZC)): m.grid(lambda u,v:((OA*v)*cos(2*pi*u),YF+FD-.10,ZC+(OB*v)*sin(2*pi*u)),64,3,'PLAIN_120a08_.8_0',closed_u=True)
cs=.092; HOT=[(1.45,.30,1.),(1.02,.62,.62),(1.95,-.25,.55),(-1.10,.40,.98),(-1.55,.15,.62)]
for i in range(-27,28):
    for j in range(-18,19):
        x,z=i*cs,j*cs
        if (x/(OA-.03))**2+(z/(OB-.03))**2>1 or abs(x)<IN or z<-1.25: continue
        h=max(q*math.exp(-((x-a)**2*2.6+(z-b)**2*3.6)) for a,b,q in HOT)+.12*random.Random(i*91+j).random(); k=0 if h>.92 else 1 if h>.70 else 2 if h>.46 else 3 if h>.24 else 4 if h>.10 else 5
        G.box((x,YF+FD-.02,ZC+z),(cs*.74,.012,cs*.74),['EMIT_fff0a0_12','EMIT_ffb040_9','EMIT_ff7a1c_6','EMIT_e8480e_4','EMIT_a8240a_2.5','EMIT_5a0e06_1.5'][k],0)
for i in range(-27,27): # bars of the grid, two layers
    x=(i+.5)*cs
    if abs(x)<OA-.02 and abs(x)>IN-.05: q=OB*sqrt(1-(x/OA)**2); a=max(-1.25,-q); m.box((x,YF+FD+.035,ZC+(a+q)/2),(.020,.05,q-a),'PLAIN_3a2418_.5_0',0)
    if -1.25<x<OB-.03:
        q=OA*sqrt(1-(x/OB)**2)
        if q>IN+.05: [m.box((s*(IN-.02+q)/2,YF+FD+.048,ZC+x),(q-IN+.02,.05,.020),'PLAIN_3a2418_.5_0',0) for s in(-1,1)]
for x,z,e,c in((1.45,.40,70,(1,.52,.16)),(-1.3,.40,70,(1,.52,.16)),(1.9,-.5,30,(1,.32,.08)),(-1.9,-.5,30,(1,.32,.08))): alight((x,YF+FD+.12,ZC+z),e,.8,.8,rot=(pi/2,0,0),col=c,s='B')
for s in(-1,1):
    m.box((s*1.72,YF-.10,ZC-.42),(1.30,.34,.14),BZ,.03,2); m.box((s*1.72,YF+.075,ZC-.42),(1.15,.012,.045),'PLAIN_55524e_.45_0',.004,1) # beam across the grid at console height
    zt=OB*sqrt(1-(.70/OA)**2)+.10; m.box((s*.72,YF-.12,ZC+zt/2-.15),(.20,.50,zt+.3),BZ,.035,3); m.box((s*.52,YF-.40,ZC+.7),(.22,.10,2.2),'PLAIN_0c0a0b_.8_0',0) # the brow turns down beside the pillar; a dark joint between
# the pillar: upper unit, screen under it
with m.at(0,YF,ZC+1.80): m.poly([(.44,-.30),(.50,-.26),(.50,.02),(.40,.10),(-.55,.36),(-1.35,.24),(-1.35,-.30)],BZ,.86,'x',.03) if 0 else m.box((0,-.42,.0),(.86,1.66,.60),BZ,.07,3); m.box((0,-.45,.306),(.56,1.0,.02),BD,.008,1); m.box((0,.415,-.02),(.80,.05,.40),BL_,.02,2)
with m.at(0,YF+.44,ZC+1.79): m.box((0,.002,0),(.72,.012,.30),'PLAIN_4a4c52_.45_0',.008,1); m.box((.16,.010,.0),(.34,.008,.20),'PLAIN_8b8f95_.45_0',.004,1); [m.box((.29-.05*i,.017,.05),(.034,.008,.024),CK,0) for i in range(6)]; [m.box((.27-.08*i,.017,-.03),(.05,.008,.05),['PLAIN_d9d5c8_.5_0',CK,'PLAIN_d6a52c_.5_0',CK][i],0) for i in range(4)]
for q in(0,1):
    with m.at(-(.16+.155*q),YF+.452,ZC+1.785): m.box((0,0,0),(.135,.010,.18),CK,.004,1); [m.box((-.045+.030*i,.007,-.06+.040*j),(.018,.006,.026),'EMIT_eafff2_2.6',0) for i in range(4) for j in range(4)]
m.box((0,YF-.10,ZC+.92),(.78,.50,1.30),'PLAIN_17181b_.5_0',.02,1)
with mf.at(0,YF+.24,ZC+1.02,rx=-.20): mf.box((0,0,0),(.90,.14,.80),CK,.035,3); mf.box((0,.0725,.03),(.76,.004,.60),'SCR_sol_core',0,uvr=(0,0,1,1),face='+y'); K_.SCREENS.append('SCR_sol_core'); [mf.cyl((-.34+.05*i,.074,-.335),.010,.008,'PLAIN_9aa4ab_.4_0',8,'y') for i in range(9)]; mf.box((.33,.074,-.335),(.05,.006,.03),'EMIT_9fe8b0_1',0)
# console wrapped round the front: six fields on a rounded apron, the outer ones turned away a little
AR_=.98; SEG=[(-1.62,.56,.20),(-.99,.64,.11),(-.35,.60,.03),(.38,.82,-.03),(1.11,.58,-.11),(1.75,.66,-.20)]; AZ=ZC-.62; AYB=YF-.02; F0,F1=1.75,.02
for k,(x,w,rz_) in enumerate(SEG):
    bulge=.10*(1-(x/2.)**2); r=random.Random(40+k)
    with mf.at(-x,AYB+bulge-.12*abs(x/1.8)**2,AZ,rz=pi+rz_): # local: x to the operator's left..., -y towards the operator
        mm='PLAIN_7d8288_.45_0'; mf.grid(lambda u,v:((u-.5)*(w-.012),-AR_*cos(mixv(F0,F1,v)),AR_*sin(mixv(F0,F1,v))),1,22,mm,tile=1); [mf.poly([(-AR_*cos(mixv(F0,F1,i/16)),AR_*sin(mixv(F0,F1,i/16))) for i in range(17)]+[(0,0)],mm,.010,'x') for _ in(0,)]
        for q in(-1,1): mf.tube([(q*(w/2-.006),-(AR_+.004)*cos(mixv(F0,F1,i/20)),(AR_+.004)*sin(mixv(F0,F1,i/20))) for i in range(21)],.010,'PLAIN_4a4c52_.45_0',6)
        on_=lambda s,ph:mf.at(s,-AR_*cos(ph),AR_*sin(ph),rx=pi/2-ph)
        def plate_(s,ph,pw,pl,m_='PLAIN_9aa0a6_.42_0',h=.014):
            with on_(s,ph): mf.box((0,0,h/2),(pw,pl,h),m_,.004,1)
        def keys(s,ph,nx,ny,d=.034,m_=CK,mk='PLAIN_d9d5c8_.5_0'):
            with on_(s,ph): mf.box((0,0,.006),(nx*d+.02,ny*d+.02,.014),m_,.004,1); [mf.box(((i-(nx-1)/2)*d,(j-(ny-1)/2)*d,.016),(d*.62,d*.62,.010),mk if r.random()<.9 else ['EMIT_9fe8b0_1','EMIT_c08a2a_1','EMIT_eafff2_2.6'][r.randrange(3)],.0) for i in range(nx) for j in range(ny)]
        def label(s,ph,pw=.13,ph_=.026,m_='PLAIN_d6a52c_.5_0'):
            with on_(s,ph): mf.box((0,0,.003),(pw,ph_,.006),m_,0)
        def bars(s,ph,n,pw,g=.030,m_='PLAIN_4a4c52_.45_0'):
            with on_(s,ph): [mf.box((0,(j-(n-1)/2)*g,.004),(pw,g*.5,.010),m_,0) for j in range(n)]
        if k==0: plate_(0,1.42,.34,.22); keys(0,1.42,5,3,.05,'PLAIN_9aa0a6_.42_0',CK); keys(0,1.08,5,5,.040); plate_(0,.72,.32,.26); [keys(q*.08,.72,2,4,.05,'PLAIN_5a5e64_.45_0') for q in(-1,1)]; plate_(0,.36,.32,.20); keys(0,.40,5,2,.05,'PLAIN_9aa0a6_.42_0','PLAIN_2f4a7a_.4_0'); label(-.04,.13,.18,.04)
        elif k==1: label(0,1.62,.30,.035); plate_(0,1.40,.42,.24); keys(0,1.40,8,4,.044,'PLAIN_9aa0a6_.42_0',CK); [plate_(0,1.10-.17*j,.40,.075,['PLAIN_cfd3d6_.4_0','PLAIN_3f4f78_.4_0','PLAIN_9aa0a6_.42_0','PLAIN_3f4f78_.4_0','PLAIN_cfd3d6_.4_0'][j]) for j in range(5)]; [keys(.02,1.10-.17*j,7,1,.045,'PLAIN_cfd3d6_.4_0',CK) for j in(0,2,4)]; label(0,.18,.22,.05); keys(.0,.06,5,1,.04)
        elif k==2: [mf.box((q,-AR_*cos(1.0),AR_*sin(1.0)),(.02,.02,.02),CK,0) for q in()]; plate_(-.10,1.50,.07,.32); plate_(.02,1.50,.07,.32); keys(-.10,1.5,1,6,.045,'PLAIN_9aa0a6_.42_0'); keys(.02,1.5,1,6,.045,'PLAIN_9aa0a6_.42_0',CK); plate_(-.04,1.12,.32,.075,'PLAIN_cfd3d6_.4_0'); keys(-.04,1.12,6,1,.045,'PLAIN_cfd3d6_.4_0',CK); plate_(-.04,.88,.34,.16,'PLAIN_4a4c52_.45_0'); bars(-.04,.88,4,.28,.034,'PLAIN_9aa0a6_.42_0'); plate_(-.04,.60,.30,.09,'PLAIN_cfd3d6_.4_0'); keys(-.04,.60,5,1,.045,'PLAIN_cfd3d6_.4_0'); mf.tube([(.19,-(AR_+.012)*cos(q_),(AR_+.012)*sin(q_)) for q_ in[1.55-1.3*i/10 for i in range(11)]],.012,CK,6)
        elif k==3: bars(0,1.62,5,.50,.026); plate_(0,1.32,.54,.20); keys(-.10,1.33,7,3,.044,'PLAIN_9aa0a6_.42_0',CK); [plate_(.20,1.36-.07*j,.10,.045,m_) for j,m_ in enumerate((REDP,'PLAIN_cfd3d6_.4_0'))]; plate_(0,.92,.56,.24,'PLAIN_a39a80_.45_0'); keys(0,.92,10,4,.048,'PLAIN_a39a80_.45_0','PLAIN_e6e1d2_.5_0'); bars(0,.42,15,.58,.026)
        elif k==4: plate_(-.08,1.52,.12,.12,'PLAIN_cfd3d6_.4_0'); plate_(.09,1.52,.10,.10,'PLAIN_cfd3d6_.4_0'); plate_(0,1.18,.38,.26); keys(0,1.20,6,4,.05,'PLAIN_9aa0a6_.42_0',CK); label(0,1.02,.2,.03); plate_(0,.80,.40,.08,'PLAIN_cfd3d6_.4_0'); keys(0,.80,8,1,.044,'PLAIN_cfd3d6_.4_0',CK); plate_(0,.52,.20,.12,'PLAIN_cfd3d6_.4_0'); keys(0,.52,3,2,.045,CK)
        else:
            for j,m_ in enumerate(('PLAIN_2f5f9a_.4_0','PLAIN_c5763a_.4_0','PLAIN_2f5f9a_.4_0','PLAIN_9a3a24_.4_0')): # ribbed ribbons in their tracks
                s=-.20+.085*j; mf.tube([(s,-(AR_+.022+.03*sin(pi*i/14))*cos(q_),(AR_+.022+.03*sin(pi*i/14))*sin(q_)) for i,q_ in enumerate([1.62-1.02*i/14 for i in range(15)])],.020,m_,7); [plate_(s,q_,.05,.05,'PLAIN_cfd3d6_.4_0',.03) for q_ in(1.66,.56)]
            [plate_(.155,1.6-.08*j,.016,.016,'PLAIN_e6e1d2_.5_0') for j in range(13)]; keys(.20,1.42,2,2,.05); label(-.05,.36,.28,.05,'PLAIN_cfd3d6_.4_0'); label(-.05,.20,.18,.05)
with mf.at(-2.33,AYB-.34,AZ,rz=pi-.30): # seventh field, right end, set back
    on_=lambda s,ph:mf.at(s,-AR_*cos(ph),AR_*sin(ph),rx=pi/2-ph); mf.grid(lambda u,v:((u-.5)*.40,-AR_*cos(mixv(F0,.35,v)),AR_*sin(mixv(F0,.35,v))),1,16,'PLAIN_7d8288_.45_0'); keys(0,1.45,4,3,.05,'PLAIN_9aa0a6_.42_0'); keys(0,1.12,4,4,.044); keys(0,.80,4,4,.044); label(0,.52,.2,.05); [mf.tube([(q*.2,-(AR_+.004)*cos(mixv(F0,.35,i/16)),(AR_+.004)*sin(mixv(F0,.35,i/16))) for i in range(17)],.010,'PLAIN_4a4c52_.45_0',6) for q in(-1,1)]
m.box((0,YF-.05,AZ-.10),(4.5,.9,.24),BL_,.05,3); m.box((0,YF+.30,AZ-.34),(2.2,.5,.30),CK,.04,2); m.box((0,YF+.56,AZ-.36),(.9,.012,.20),'EMIT_fff1dc_6',0); alight((0,YF+.62,AZ-.40),20,.9,.2,rot=(.6,0,0)) # white light under the apron
m.colbox((0,YF+.45,ZC-.35),(4.7,1.1,1.5)); m.colbox((0,YF-.2,ZC+1.),(3.6,1.2,1.9))
# the two long plates on the shoulders: a beak over the brow, then a rail that runs aft
for s in(-1,1):
    a=pi/2-s*.42; pts=[(-.03,.52),(.10,.50),(.36,-.55),(.31,-1.05),(.25,-1.9),(.25,-4.75),(-.25,-4.75),(-.25,-1.9),(-.31,-1.05),(-.36,-.55)]; hh=lambda y:float(np.interp(-y,[-.55,0,.55,1.9,6.5],[.12,.30,.36,.22,.16]))
    with mon(m,a,0,r=RR):
        T_=m.stack[-1]; top=[m.bm.verts.new(T_@V((x*.94,YK(y),hh(y)+.04))) for x,y in pts]; low=[m.bm.verts.new(T_@V((x,YK(y),-.10 if y<.1 else .02))) for x,y in pts]; F_=[m.bm.faces.new(top)]+[m.bm.faces.new((low[i],low[(i+1)%len(pts)],top[(i+1)%len(pts)],top[i])) for i in range(len(pts))]; mi=m.mi(PLT)
        for q in F_: q.material_index=mi
        m._uvlocal(F_,PLT) ; bmesh.ops.recalc_face_normals(m.bm,faces=F_)
        m.box((0,-.86,hh(-.86)+.05),(.36,.34,.02),BL_,.006,1); (s>0) and m.box((0,-.78,hh(-.8)+.064),(.27,.24,.012),LA,0); m.box((0,-1.10,hh(-1.1)+.056),(.24,.10,.012),'PLAIN_b89a86_.5_0',.004,1)
        for k in range(9): y=-1.75-.47*k; m.box((0,y,hh(YK(y))*0+hh(y)+.05),(.36,.40,.03),PLT if k%2 else BL_,.008,1); [m.cyl((q*.14,y+.15,hh(y)+.066),.012,.012,'steel',6) for q in(-1,1)]
        m.tube([(.0+q,.0-1.6,hh(-1.6)+.06) for q in(0,.001)],.001,CK,3) if 0 else None
    for k in range(4): # shorter bars beside them
        with mon(m,a-s*(-.20),-1.4-.62*k): m.box((0,0,.02),(.12,.50,.07),BL_,.01,1)
# cover on the crown, between the plates, and the box aft of it
with mon(m,pi/2,-2.0): m.box((0,.0,.03),(1.30,1.9,.06),BZ,.02,1); m.box((0,.45,.07),(.9,.55,.04),BL_,.01,1); [m.box((q*.48,-.35,.07),(.10,1.0,.05),BL_,.01,1) for q in(-1,1)]
with mon(m,pi/2,-4.75): m.box((0,0,.18),(1.5,1.1,.30),BD,.04,2); m.box((0,0,.35),(1.1,.8,.08),BL_,.02,1); [m.box((-.4+.27*i,-.05,.40),(.2,.5,.03),BZ,.008,1) for i in range(4)]
# the two slanting tubes that go up to the roof
Gt=gl('tubes')
for s in(-1,1):
    A_=V((s*1.75,YF+YK(-4.95),ZC+1.50)); B_=V((s*5.0,YF+YK(-4.95)-.65,ZT-.35)); d=(B_-A_).normalized(); L=(B_-A_).length; e1=d.cross(V((0,1,0))).normalized(); e2=d.cross(e1); at_=lambda t:A_+d*t
    Gt.tube([tuple(at_(.75+(L-1.5)*i/2)) for i in range(3)],.265,'EMIT_8fd0ff_3',18,cap=False)
    n=int((L-1.5)/.085); [m.tube([tuple(at_(.75+(L-1.5)*(k+.5)/n)+(e1*cos(2*pi*j/18)+e2*sin(2*pi*j/18))*.285) for j in range(18)],.018,'PLAIN_3a3f4a_.4_0',4,closed=True) for k in range(n)]; [m.tube([tuple(at_(.70)+(e1*cos(q)+e2*sin(q))*.292),tuple(at_(L-.70)+(e1*cos(q)+e2*sin(q))*.292)],.014,'PLAIN_3a3f4a_.4_0',4) for q in[2*pi*j/14 for j in range(14)]]
    for t0,t1,q in((-.35,.45,.40),(.45,.80,.35),(L-.85,L-.45,.35),(L-.45,L+.35,.42)): m.tube([tuple(at_(t0)),tuple(at_(t1))],q,BL_ if q<.4 else BD,20); m.tube([tuple(at_(t1-.05)+(e1*cos(2*pi*j/20)+e2*sin(2*pi*j/20))*(q+.01)) for j in range(20)],.022,'steel',6,closed=True)
    [m.box(tuple(at_(.62)+(e1*cos(q)+e2*sin(q))*.38),(.10,.10,.10),'steel',.01,1) for q in(0,pi/2,pi,3*pi/2)]; alight(tuple(at_(L*.45)),26,.6,2.4,col=(.55,.78,1),s='B')
# arms that tie the machine to the walkways, with their own lamps; feet under it
for y in(-3.1,-8.0):
    for s in(-1,1): m.box((s*3.55,YF+y,ZC+.12),(2.9,1.05,.34),BL_,.03,2); m.box((s*3.55,YF+y,ZC+.31),(2.8,.92,.05),BD,.01,1); m.box((s*3.55,YF+y,ZC-.22),(2.9,.46,.36),'PLAIN_26262b_.42_0',.02,1); m.box((s*2.92,YF+y,ZC+.10),(.40,1.35,.72),BL_,.04,2); [m.tube([(s*2.3,YF+y+.62*q,ZC-.05),(s*4.95,YF+y+.62*q,ZC-.05)],.06,'PLAIN_55524e_.45_0',9) for q in(-1,1)]; m.box((s*3.1,YF+y-.1,ZC+.342),(.30,.12,.008),'PLAIN_cfd3d6_.4_0',0); m.colbox((s*3.55,YF+y,ZC+.05),(2.9,1.05,.7))
for y in(-1.7,-6.0,-9.6): 
    q=2.28 if y>-4 else 2.18 if y>-7 else 1.92; m.box((0,YF+y,EZ+.24),(4.8,.7,.48),BL_,.03,2); m.poly([(-2.2,EZ+.4),(2.2,EZ+.4),(q*1.1,ZC-.7),(q*.72,ZC-q*SZ*.80),(0,ZC-q*SZ-.02),(-q*.72,ZC-q*SZ*.80),(-q*1.1,ZC-.7)],BD,.44,'y',.02); bmesh.ops.translate(m.bm,verts=list({v for g in list(m.bm.faces)[-30:] for v in g.verts if abs(v.co.y)<.6}),vec=(0,YF+y-.22,0)); m.colbox((0,YF+y,EZ+1.),(4.8,.7,2.0))
m.colbox((0,YF-3.4,ZC-.1),(5.4,6.8,3.2)); m.colbox((0,YF-8.6,ZC-.1),(4.6,3.6,3.0)); m.colbox((0,YF-11.2,ZC),(3.2,6.,2.2)); [m.box((s*.9,YF-11.7,ZC),(.3,3.6,2.9),'PLAIN_26262b_.42_0',.03,1) for s in(-1,1)] if 0 else None
[bar(m,[(1.2,-10.4-.75*k),(1.33,-10.44-.75*k),(1.33,-10.72-.75*k),(1.2,-10.76-.75*k)],BL_,n=56) for k in range(4)]
# machinery to starboard: a drum with a round door and a lamp in it; to port a row of pumps
with mf.at(-5.55,-44.6,EZ): mf.box((0,0,.25),(2.6,3.0,.5),CK,.04,2); mf.lathe([(0,-1.1),(.9,-1.1),(1.22,-.9),(1.25,-.5),(1.32,-.46),(1.32,-.30),(1.25,-.26),(1.25,.6),(1.32,.64),(1.32,.8),(1.22,.86),(1.0,1.15),(0,1.2)],BL_,44,'y',c=(0,0,1.75)); mf.lathe([(.62,1.20),(.62,1.42),(.50,1.46),(.44,1.30),(0,1.30)],BD,36,'y',c=(0,0,1.75)); mf.lathe([(.40,1.315),(.2,1.33),(0,1.335)],LA,28,'y',c=(0,0,1.75),cap=False); alight((-5.55,-43.0,EZ+1.75),40,.7,.7,rot=(pi/2,0,0)); [mf.cyl((.56*cos(a),1.45,1.75+.56*sin(a)),.03,.05,'steel',8,'y') for a in[2*pi*i/12 for i in range(12)]]; mf.colbox((0,0,1.5),(2.6,2.9,3.0)); [mf.tube([(q,-.8,2.9),(q,-.8,3.6),(q+.6,-.8,4.1)],.09,'PLAIN_55524e_.45_0',10,smoothn=4) for q in(-.6,0,.6)]
for k in range(4):
    y=-46.2-2.3*k
    with mf.at(5.9,y,EZ,rz=pi): mf.box((0,0,.16),(1.7,1.5,.32),CK,.03,1); mf.lathe([(0,-.75),(.36,-.72),(.44,-.6),(.44,.2),(.32,.3),(.32,.62),(0,.66)],['PLAIN_4f7f96_.4_0','PLAIN_c5763a_.4_0'][k%2],26,'x',c=(0,0,.86)); [mf.torus((q,0,.86),.45,.022,'steel',26,6,'x') for q in(-.5,-.3,-.1,.1)]; mf.tube([(-.3,0,1.28),(-.3,0,2.0),(-.9,0,2.5),(-1.3,0,2.6)],.11,'steel',12,smoothn=4); wheel(mf,(-.3,-.16,1.7),.12); gauge(mf,(.45,-.5,.95),.08); mf.colbox((0,0,.7),(1.7,1.5,1.4))
    o=spin(f'pump{k}',(5.9-.74,y,EZ+.86),'x',300+45*k,'eng'); o.lathe([(.26,-.03),(.28,0),(.26,.03),(.05,.05),(0,.05)],'steel',24,'x'); [o.box((.02,.15*cos(a),.15*sin(a)),(.06,.22,.05),ORG,.006,1,rot=(a,0,0)) for a in[2*pi*j/5 for j in range(5)]]
    y=-48.6-2.3*k
    if k<3:
        with mf.at(-5.9,y,EZ,rz=pi): tank(mf,(0,0,.1),.52,3.1,['PLAIN_dfe2e0_.35_0','PLAIN_8a8278_.4_0','PLAIN_dfe2e0_.35_0'][k]); mf.box((0,0,.08),(1.3,1.3,.16),CK,.02,1); mf.tube([(0,0,3.2),(0,0,3.7),(.9,0,3.9)],.07,'steel',10,smoothn=4); gauge(mf,(-.53,0,1.6),.09,(0,0,-pi/2)); mf.colbox((0,0,1.6),(1.1,1.1,3.2))
for x,y,rz in((-3.2,-45.2,.3),(3.4,-47.4,-.4),(-3.4,-50.6,.5),(3.2,-52.8,-.3)): # work lights low down, thrown on the hull
    with mf.at(x,y,EZ,rz=rz): mf.box((0,0,.10),(.34,.24,.20),CK,.02,1); mf.box((0,.05,.225),(.26,.16,.012),LA,0,rot=(.35,0,0)); alight(tuple(mf.stack[-1]@V((0,.05,.25))),22,.26,.16,rot=(pi-.35 if 0 else pi,0,0))
for i,s in enumerate((-1,1)): # generator turrets beside the tail: heads that turn to line up
    mf.lathe([(.62,0),(.62,.14),(.46,.22),(.36,.5),(.36,1.5),(.44,1.62)],BD,30,c=(s*3.1,-55.2,EZ)); T_=Part(f'A_turret{i}',origin=(s*3.1,-55.2,EZ+1.62)); T_.lathe([(.44,0),(.52,.05),(.52,.50),(.40,.62),(0,.66)],BL_,30); T_.box((0,.42,.28),(.50,.36,.36),BD,.04,2); [T_.tube([(q*.13,.5,.28),(q*.13,1.25,.28)],.055,'steel',12) for q in(-1,1)]; [T_.torus((q*.13,1.22,.28),.066,.018,'PLAIN_c5763a_.4_0',14,6,'y') for q in(-1,1)]; T_.box((0,-.50,.30),(.3,.05,.2),'EMIT_86ecff_3',0); T_.props=dict(i=i); MV_.append(T_); mf.colbox((s*3.1,-55.2,EZ+1.1),(1.1,1.1,2.2))
glow(p,-EX+.2,-GY,EY0+.2,EY1-.2,M0+.16,1.2); glow(p,GY,EX-.2,EY0+.2,EY1-.2,M0+.16,1.2)
# ================================================================ gallery between the two
GY0,GY1=-62.,-58.35; p,f=cell('gal',-6.,6.,GY0,GY1,M0,HE,[('y+',-4.4,1.2,2.1),('y+',4.4,1.2,2.1),('y-',-4.6,1.2,2.1)],401,'x',24,1,1.3,cor=.36,skip='y+y-',up=[m_plain,m_breaker],low=[m_locker,m_plain],fix={'x-':{0:(m_locker,scrn('SCR_sol_reactor'))},'x+':{0:(m_locker,scrn('SCR_sol_field2'))}},fl='tread#aab2ba')
for ax,o,ops in(('y+',(-6,GY1,M0),[(1.6,1.2,0,2.1),(10.4,1.2,0,2.1),(6.,6.6,.92,2.30)]),('y-',(6,GY0,M0),[(10.6,1.2,0,2.1),(5.0,6.8,.92,2.30)])):
    with wl(p,ax,*o):
        wallrect(p,'y',0,0,12,0,HE,ops,WG,.09); wallrect(p,'y',0,0,12,0,HE,ops,None,.12,.12); cornice(p,0,12,HE,.36)
        for c,w,a,b in ops:
            if a==0: frame(p,c,w,b,HE,.36); p.box((c,.10,-.012),(w+.02,.42,.034),'steel',.006,1); continue
            [p.box((c,.07,z),(w+.16,.40,.09),CH,.012,1) for z in(a-.03,b+.03)]; [p.box((c+s*(w/2+.03),.07,(a+b)/2),(.09,.40,b-a+.1),CH,.012,1) for s in(-1,1)]; [p.box((c-w/2+w*k/4,.05,(a+b)/2),(.05,.14,b-a),CH,.006,1) for k in(1,2,3)]; f.box((c,.05,(a+b)/2),(w,.02,b-a),'GLASS_engine',0); p.box((c,-.055,b+.16),(w,.012,.03),LB,0); [m_plain(p,c-w/2+w*k/4,c-w/2+w*(k+1)/4,.12,.80,WG) for k in range(4)]
            q=Part('A_shutter_'+('f' if ax=='y+' else 'a'),origin=tuple(p.stack[-1]@V((c,.17,(a+b)/2)))); [q.box((0,0,(k-6.5)*(b-a)/14),(w-.02,.035,(b-a)/14-.006),'PLAIN_8a7a5a_.4_0' if k%7 else YEL,.006,1) for k in range(14)]; MV_.append(q)
with f.at(0,-60.2,M0): # a desk that can be used from both sides, and the remote switch for the whole plant
    f.box((0,0,.42),(3.4,.8,.84),WG,.02,1); f.box((0,0,.87),(3.6,1.0,.06),CK,.02,2); [f.box((x,q*.12,.906),(.95,.30,.006),nm,0,uvr=(0,0,1,1),face='+z',rot=(0,0,0 if q<0 else pi)) for x,nm in((-1.15,'SCR_sol_reactor'),(1.15,'SCR_sol_field2')) for q in(-1,1)]; f.colbox((0,0,.45),(3.6,1.0,.9))
q=Part('S_remote',origin=(0,-60.2,M0+.90)); q.box((0,0,.03),(.34,.34,.06),YEL,.012,1); q.lathe([(.06,.06),(.06,.09),(.095,.10),(.10,.13),(.08,.16),(0,.17)],REDP,22); MV_.append(q)
for s in(-1,1): f.tube([(-3.3,-60.2+s*1.32,M0+.95),(3.3,-60.2+s*1.32,M0+.95)],.020,YEL,8) if 0 else None
door('galp','y',-58.18,-4.4,M0,label='GALLERY'); door('gals','y',-58.18,4.4,M0,label='GALLERY'); door('core','y',-62.2,-4.6,M0,label='FIELD CORE',m='cabin#d7a24a')
# ================================================================ field core
CX,CY=0.,-68.2; RW=5.8; CZ0,CZ1=-6.5,6.5; p,f=rm('core'),fu('core'); BU='satin#4c78c4'; BU2='satin#2c4a86'; GN='satin#2f5148'; DK2='PLAIN_1b1f2a_.40_0'; RD='PLAIN_6e1220_.38_0'
ROOMS+=[(-6,6,-74,-62.35,CZ0-.02,CZ1),(-5.2,-4.,-62.4,-62.,M0,M0+2.1)]
OCT=[(CX+RW/cos(pi/8)*cos(pi/8+i*pi/4),CY+RW/cos(pi/8)*sin(pi/8+i*pi/4)) for i in range(8)] # flats face fore, aft and to the sides
def side(i): a,b=V((*OCT[i],0)),V((*OCT[(i+1)%8],0)); return a,b,(b-a).length
def facet(P,i,z=0.): # frame of wall i: x to the right as one looks at it, y into the wall
    a,b,L=side(i); mid=(a+b)/2; n=(mid-V((CX,CY,0))).normalized(); return P.at(mid.x,mid.y,z,rz=atan2(n.y,n.x)-pi/2),L
with p.look((CX,CY,0)):
    for z,mt in((CZ0,'tread#aab2ba'),(CZ1,DK2)): p.grid(lambda u,v:(CX+RW/cos(pi/8)*v*cos(2*pi*u+pi/8),CY+RW/cos(pi/8)*v*sin(2*pi*u+pi/8),z),8,3,mt,closed_u=True,smooth=False)
p.colbox((CX,CY,CZ0-.1),(12,12,.2)); TUB=0 # wall 0 lies to starboard and aft of it... the light tube goes into the flat that faces starboard
SD=[None]*8
for i in range(8):
    a,b,L=side(i); mid=(a+b)/2; ang=math.degrees(atan2(mid.y-CY,mid.x-CX))%360; SD[i]=ang; T,L=facet(p,i)
    fwd=abs(ang-90)<1; stb=ang<1 or ang>359; dr=abs(ang-135)<1
    with T:
        ops=[]
        if fwd: ops=[]
        def wm(u,v,L=L,fwd=fwd,stb=stb):
            x=-L/2+L*u; z=CZ0+(CZ1-CZ0)*v
            if stb and abs(x)<1.25 and -1.55<z<.95: return None
            return GN if abs(x)<L/2-.34 else BU
        gap=(-.45,2.0,M0,M0+2.25) if dr else (0.,3.4,M0+.72,M0+2.0) if abs(ang-45)<1 else None # centre, width, foot, head: the way in from the door to port, the opening behind the gallery's panes to starboard
        if gap:
            c_,w_,zl,zh=gap; xs=[-L/2,-L/2+.34,c_-w_/2,c_+w_/2,L/2-.34,L/2]; zs=[CZ0,zl,zh,CZ1]
            for i0 in range(5):
                for j0 in range(3):
                    x0_,x1_,z0_,z1_=xs[i0],xs[i0+1],zs[j0],zs[j0+1]
                    if (i0==2 and j0==1): continue
                    for sd,y_ in((-1,0),(1,.12)):
                        if sd>0 and j0!=1: continue # the far side is only seen from the lobby
                        with p.look((0,4*sd,0)): p.grid(lambda u,v:(x0_+(x1_-x0_)*u,y_,z0_+(z1_-z0_)*v),max(1,round((x1_-x0_)/.3)),max(1,round((z1_-z0_)/.4)),BU if i0 in(0,4) else GN,smooth=False)
            for q in(-1,1): p.box((c_+q*(w_/2+.05),.05,(zl+zh)/2),(.12,.32,zh-zl+.10),BU,.02,2); p.box((c_+q*(w_/2-.013),.05,(zl+zh)/2),(.008,.10,zh-zl),BU2,0)
            p.box((c_,.05,zh+.06),(w_+.22,.32,.14),BU,.02,2); p.box((c_,-.117,zh+.05),(w_*.6,.012,.028),LB,0); p.box((c_,.217,zh+.05),(w_*.6,.012,.028),LB,0)
            if dr: p.box((c_,.05,M0+.006),(w_,.34,.014),'steel',.004,1); [p.box((c_+(q-5)*w_/11.5,.05,M0+.0135),(.05,.24,.002),YEL,0,rot=(0,0,.6)) for q in range(11)]
            else: p.box((c_,.05,zl-.04),(w_+.22,.34,.08),BU2,.015,2)
            wallrect(p,'y',.06,-L/2-.05,L/2+.05,CZ0,CZ1,[(c_,w_,zl if dr else M0+.72,zh)],None,.12,.12)
        elif not fwd:
            with p.look((0,-4,0)): p.grid(lambda u,v:(-L/2+L*u,0,CZ0+(CZ1-CZ0)*v),30,52,GN,smooth=False,mfn=wm,cut=True)
            p.colbox((0,.06,0),(L+.1,.12,13))
        for s in(-1,1): # blue pilasters at the corners, bevelled, with a dark joint
            if fwd: continue
            p.box((s*(L/2-.20),-.06,0),(.30,.16,13),BU,.03,1); p.box((s*(L/2-.02),-.05,0),(.10,.20,13),BU2,.02,1); p.box((s*(L/2-.40),-.02,0),(.05,.06,13),DK2,0)
        if not fwd and not stb:
            for z,h_ in((-4.3,3.0),(1.0,4.6),(4.9,3.0)) if not gap else ((-4.3,3.0),((zh+3.3)/2+.10,3.3-zh-.10),(4.9,3.0)): p.box((0,-.02,z),(.04,.03,h_),DK2,0); [p.box((s*.98*(L/2-.42)/1.6*1.,-.015,z),(.02,.02,min(2.8,h_)),DK2,0) for s in(-1,1)]
            gap or p.box((.35*L,-.02,M0+.10),(.30,.012,.05),'PLAIN_cfd3d6_.4_0',0)
    # what hangs on each wall
    with facet(f,i)[0]:
        if abs(ang-45)<1 or abs(ang-315)<1: # stepped louvres
            for k in range(4): f.box((0,-.05-.035*k,1.55),(1.25-.18*k,.05,1.9-.18*k),DK2 if k%2 else BU2,.012,1)
            [f.box((0,-.20,.92+.105*k),(.60,.05,.05),DK2,.006,1,rot=(.5,0,0)) for k in range(12)]; f.cyl((.0,-.24,1.5),.09,1.5,BU2,14)
        if abs(ang-180)<1: f.box((.8,-.05,M0+1.5),(.34,.08,.80),BU,.02,2); f.box((.8,-.094,M0+1.62),(.18,.010,.42),'EMIT_ff2a10_3',0); f.box((.8,-.094,M0+1.22),(.16,.010,.12),CK,0)
        if abs(ang-225)<1: # leaning sheet of frosted glass, a console below it
            f.box((-.2,-.60,M0+1.25),(1.35,.05,2.35),'GLASS_sheet',0,rot=(-.18,0,0)); [f.box((-.2+s*.70,-.60,M0+1.25),(.05,.09,2.4),BU2,.01,1,rot=(-.18,0,0)) for s in(-1,1)]; f.box((-.2,-.40,M0+2.42),(1.45,.08,.05),BU2,.01,1)
        if abs(ang-270)<1: console(f,2.4,('SCR_sol_field2','SCR_sol_env'),seed=410) if 0 else None
[p.box((x,-62.42,z),(w,.12,h),m_,0) for x,z,w,h,m_ in()]
# forward wall: gallery's panes in it, the door at the port side
with p.look((CX,CY,0)):
    def fw(u,v):
        x=-6+12*u; z=CZ0+(CZ1-CZ0)*v
        if abs(x+4.6)<.6 and M0<z<M0+2.1: return None
        if abs(x-1.0)<3.4 and M0+.92<z<M0+2.3: return None
        return GN if (x+6)%2.0>.3 else BU
    p.grid(lambda u,v:(-6+12*u,-62.36,CZ0+(CZ1-CZ0)*v),80,66,GN,smooth=False,mfn=fw,cut=True)
with p.at(0,-62.40,CZ0): wallrect(p,'y',0,-6,6,0,13,[(-4.6,1.2,M0-CZ0,M0-CZ0+2.1),(1.0,6.8,M0-CZ0+.92,M0-CZ0+2.3)],None,.12,.12)
with p.at(-4.6,-62.36,M0,rz=pi) if 0 else p.at(-4.6,-62.36,M0,rz=0): frame(p,0,1.2,2.1,3,0)
[p.box((x,-62.44,0),(.26,.16,13),BU,.03,1) for x in(-3.45,4.95)]
# the flats beside the door: from the octagon to the forward wall there is a short passage
# balconies: rings with eight sides. (height, inner radius, rail?)
def octr(r,z,off=pi/8): return [(CX+r/cos(pi/8)*cos(off+i*pi/4),CY+r/cos(pi/8)*sin(off+i*pi/4),z) for i in range(8)]
for z,ri,walk in((M0,3.45,True),(2.75,3.95,False),(-4.55,3.2,False)):
    O,I=octr(RW+.02,z),octr(ri,z)
    with p.look((CX,CY,z+30)): p.grid(lambda u,v:(lambda k,t:tuple(mixv(mixv(I[k%8][q],I[(k+1)%8][q],t),mixv(O[k%8][q],O[(k+1)%8][q],t),v) for q in(0,1,2)))(int(min(u*8,7.9999)),u*8-int(min(u*8,7.9999))),16,2,'rubberfloor#2c313c' if walk else BU2,smooth=False)
    with p.look((CX,CY,z-30)): p.grid(lambda u,v:(lambda k,t:tuple(mixv(mixv(I[k%8][q],I[(k+1)%8][q],t),mixv(O[k%8][q],O[(k+1)%8][q],t),v)-(.16 if q==2 else 0) for q in(0,1,2)))(int(min(u*8,7.9999)),u*8-int(min(u*8,7.9999))),16,2,DK2,smooth=False)
    for k in range(8):
        a,b=V(I[k]),V(I[(k+1)%8]); L=(b-a).length; mid=(a+b)/2; n=(mid-V((CX,CY,z))).normalized(); rz=atan2(n.y,n.x)-pi/2; a2=V(O[k]); 
        with p.at(mid.x,mid.y,z,rz=rz):
            p.box((0,.06,-.20),(L+.05,.12,.50),BU,.025,1); p.box((0,-.005,-.42),(L+.02,.05,.05),BU2,.01,1); p.box((0,-.012,-.20),(L*.42,.03,.20),DK2,.01,1); [p.box((-L*.19+L*.38*q/11,-.030,-.20),(.03,.012,.15),BU2,0) for q in range(12)]
            walk and p.box((0,.02,.012),(L,.05,.03),LB,0)
        with p.at(a.x,a.y,z,rz=atan2(a.y-CY,a.x-CX)-pi/2): # curved bracket under every corner, out to the wall
            W_=(V(O[k])-a).length; q=p.poly([(0,-.45),(0,-.62),(W_*.35,-.72),(W_*.7,-1.05),(W_*.92,-1.75),(W_*.96,-2.1),(W_,-2.1),(W_,-.16),(0,-.16)],BU2,.12,'x',.012); bmesh.ops.translate(p.bm,verts=list({v for g in q for v in g.verts}),vec=p.stack[-1].to_3x3()@V((-.06,0,0)))
        if walk:
            mido=(V(O[k])+V(O[(k+1)%8]))/2; c=(mid+mido)/2; w=(mido-mid).length; p.colbox((c.x,c.y,z-.08),((V(O[k])-V(O[(k+1)%8])).length,w,.16),rot=(0,0,rz))
# the way in from the door: the forward wall stands a little outside the octagon
fl(p,-6.,-1.5,-64.5,-62.36,M0+.0,'rubberfloor#2c313c',.16) if 0 else None
LX,LY0,LY1=5.84,-62.38,-65.86; HL=M0+2.75 # lobby: the corner between the forward wall, the slanting wall and the ship's side
p.colbox((-4.4,-63.4,M0-.08),(3.2,2.1,.16)); p.colbox((-5.2,-65.15,M0-.08),(1.6,1.6,.16)); p.colbox((-LX-.06,(LY0+LY1)/2,M0+1.4),(.12,LY0-LY1+.3,2.8)); p.colbox((-4.2,-63.9,HL+.1),(3.6,3.6,.2))
def tri(P,sx,z,m,n=6): P.grid(lambda u,v:(sx*(2.36+(LX-2.36)*u),LY0+(LY1-LY0)*u*v,z),n,3,m,smooth=False)
with p.look((-4.6,-63.4,M0+1.2)): tri(p,-1,M0-.004,'rubberfloor#2c313c'); tri(p,-1,HL,WG); p.grid(lambda u,v:(-LX,LY0+(LY1-LY0)*u,M0+(HL-M0)*v),8,6,GN,smooth=False)
with p.look((-4.,-63.4,M0-9)): tri(p,-1,M0-.164,DK2,3)
for y in(LY0-.13,(LY0+LY1)/2,LY1+.18): p.box((-LX+.04,y,(M0+HL)/2),(.14,.24,HL-M0),BU,.02,2)
for q in(.30,.70): p.box((-LX+.012,LY0+(LY1-LY0)*(q*.94+.03),M0+1.02),(.016,.95,1.35),WG,.006,1); [p.box((-LX+.022,LY0+(LY1-LY0)*(q*.94+.03)+g*.40,M0+1.02+k*.60),(.010,.04,.04),'steel',.004,1) for g in(-1,1) for k in(-1,1)]
p.box((-LX+.03,(LY0+LY1)/2,M0+1.80),(.03,LY0-LY1-.3,.05),RD,.006,1); p.box((-LX+.028,(LY0+LY1)/2,M0+.08),(.012,LY0-LY1-.3,.018),LB,0); p.box((-LX+.030,LY0+(LY1-LY0)*.312,M0+1.40),(.020,.86,.25),DK2,.004,1); p.box((-LX+.042,LY0+(LY1-LY0)*.312,M0+1.40),(.004,.72,.141),'DECAL_FIELD CORE^',0,uvr=(0,0,1,1),face='+x')
[f.box((-LX+.10,LY0+(LY1-LY0)*.688+(i-1.5)*.20,M0+1.18),(.10,.13,.24),['PLAIN_d2cdc0_.5_0','PLAIN_c8622a_.42_0','PLAIN_d2cdc0_.5_0','PLAIN_d2cdc0_.5_0'][i],.012,2) for i in range(4)]; [f.box((-LX+.153,LY0+(LY1-LY0)*.688+(i-1.5)*.20,M0+1.23),(.006,.08,.05),'EMIT_9fe8b0_1',0) for i in range(4)]; f.box((-LX+.10,LY0+(LY1-LY0)*.688,M0+1.04),(.14,.90,.03),CH,.006,1) # dose meters on their rack
p.box((-4.75,-63.45,HL-.04),(.42,1.35,.08),CH,.02,1); p.box((-4.75,-63.45,HL-.083),(.32,1.22,.008),LA,0); alight((-4.75,-63.45,HL-.12),30,.32,1.2); [p.box((x,LY0-.9-.45*k,HL-.05),(.06,1.9+.9*k,.10),BU2,.01,1) for k,x in enumerate((-4.2,-5.35))]
# to starboard the same corner is a closed box behind the gallery's panes
with p.look((4.4,-63.4,M0+1.4)): tri(p,1,M0+.66,DK2); tri(p,1,M0+2.45,DK2); p.grid(lambda u,v:(LX,LY0+(LY1-LY0)*u,M0+.6+1.9*v),6,3,GN,smooth=False)
# rail: dark red band on pairs of bent posts
for k,RI in[(k,octr(q,z)) for q,z in((3.52,M0),(4.02,2.75)) for k in range(8)]:
    a,b=V(RI[k]),V(RI[(k+1)%8]); L=(b-a).length; n=((a+b)/2-V((CX,CY,a.z))).normalized(); d=(b-a).normalized()
    for h,w in((1.06,.11),(1.0,.07)): p.box(tuple((a+b)/2+V((0,0,h))),(L+.05,w,.055),RD,.018,2,rot=(0,0,atan2(d.y,d.x)))
    for t in(.12,.5,.88):
        c=a+(b-a)*t
        for q in(-1,1): p.tube([tuple(c+d*q*.10+n*.02+V((0,0,.98))),tuple(c+d*q*.055+n*.05+V((0,0,.70))),tuple(c+d*q*.035+n*.05+V((0,0,.45))),tuple(c+d*q*.075+n*.01+V((0,0,.18))),tuple(c+d*q*.12-n*.03+V((0,0,-.22)))],.016,BU2,7,smoothn=4)
        [p.box(tuple(c+n*.05+V((0,0,z))),(.12,.03,.05),BU2,.006,1,rot=(0,0,atan2(d.y,d.x))) for z in(.78,.50)]
    p.colbox(tuple((a+b)/2+V((0,0,.55))),(L,.10,1.1),rot=(0,0,atan2(d.y,d.x)))
# ---------------------------------------------------------------- column, drum, light tube
C,Cf=rm('drum'),fu('drum'); Gc=gl('col'); DZ=-.42; SH=.62
def bulb(P,z,h,r=1.0):
    pr=[(r*.80,0),(r*.88,h*.045),(r*.94,h*.13),(r*.985,h*.27),(r,h*.44),(r,h*.60),(r*.985,h*.74),(r*.94,h*.87),(r*.88,h*.955),(r*.80,h)]
    for a,b,m_ in((0,1,'EMIT_0a3f86_1'),(1,2,'EMIT_1570bd_1'),(2,4,'EMIT_1c80d2_1'),(4,5,'EMIT_2288dc_1.05'),(5,7,'EMIT_1c80d2_1'),(7,8,'EMIT_1570bd_1'),(8,9,'EMIT_0a3f86_1')): P.lathe(pr[a:b+1],m_,40,c=(CX,CY,z),cap=False)
z=CZ0
while z<CZ1-.1:
    if not(DZ-2.0<z<DZ+1.45): bulb(Gc,z,min(SH,CZ1-z))
    z+=SH
for z0,z1 in((CZ0,DZ-1.6),(DZ+1.5,CZ1)): # dark rods round it, a flat spine on two sides
    [C.tube([(CX+1.13*cos(a),CY+1.13*sin(a),z0),(CX+1.13*cos(a),CY+1.13*sin(a),z1)],.040,DK2,10) for a in[2*pi*k/10+.2 for k in range(10)]]; [C.box((CX+1.06*cos(a),CY+1.06*sin(a),(z0+z1)/2),(.10,.30,z1-z0),DK2,.02,1,rot=(0,0,a)) for a in(2.25,2.25+pi)]; [C.torus((CX,CY,q),1.13,.03,BU2,48,6) for q in(z0+.1,(z0+z1)/2,z1-.1)]
for z,s in((CZ0,1),(CZ1,-1)): C.lathe([(1.9,0),(1.9,s*.12),(1.5,s*.30),(1.25,s*.55),(1.02,s*.6)],BU2,48,c=(CX,CY,z))
zz=lambda pr:[(a,b+(.26 if b>.3 else -.26 if b<-.3 else 0)) for a,b in pr]
DRM='satin#4a4f5e'; TOPR='satin#a4b2d4'
C.lathe(zz([(1.0,-1.40),(1.22,-1.38),(1.34,-1.28),(1.34,-1.20)]),TOPR,72,c=(CX,CY,DZ)); C.lathe(zz([(1.34,-1.20),(1.42,-1.18),(1.55,-1.05),(1.58,-.98),(1.78,-.94),(1.88,-.80),(1.92,-.36)])+[(2.0,-.34),(2.0,-.24),(1.74,-.21),(1.74,.21),(2.0,.24),(2.0,.30)]+zz([(1.92,.34),(1.90,.80),(1.80,.92)]),DRM,80,c=(CX,CY,DZ)); C.lathe(zz([(1.80,.92),(1.70,.95),(1.55,1.10),(1.42,1.16),(1.36,1.24),(1.20,1.27),(1.0,1.27)]),TOPR,72,c=(CX,CY,DZ)); C.torus((CX,CY,DZ+1.48),1.27,.05,BU,64,8)
PA=radians(146) if 0 else 2.55; TA=0. # the port looks to port and forward, the tube goes to starboard
da=lambda a,b:abs((a-b+pi)%(2*pi)-pi)
Gd=gl('drum')
for k in range(26): # lit band between dark posts
    a=2*pi*k/26
    if da(a,PA)<.46 or da(a,TA)<.42: continue
    with Gd.at(CX+1.745*cos(a),CY+1.745*sin(a),DZ,rz=a): Gd.box((0,0,0),(.02,1.74*2*pi/26-.07,.36),'EMIT_ffffff_9',0)
    with C.at(CX+1.80*cos(a+pi/26),CY+1.80*sin(a+pi/26),DZ,rz=a+pi/26): C.box((0,0,0),(.16,.06,.46),DK2,.01,1)
for z0,z1,n in((-1.0,-.68,9),(.66,1.0,11)): # covers let into the body
    for k in range(n):
        a=2*pi*(k+.3)/n
        if da(a,PA)<.5 or da(a,TA)<.45: continue
        w=2*pi/n*(.86 if k%3 else .5); C.grid(lambda u,v:(CX+1.928*cos(a+(u-.5)*w),CY+1.928*sin(a+(u-.5)*w),DZ+mixv(z0,z1,v)),8,1,'satin#3a3f4c'); [C.tube([(CX+1.932*cos(a+(u-.5)*w),CY+1.932*sin(a+(u-.5)*w),DZ+q) for u in(0,.25,.5,.75,1)],.006,CK,4) for q in(z0,z1)]
with C.at(CX+1.72*cos(PA),CY+1.72*sin(PA),DZ,rz=PA-pi/2): # round port: y points outwards
    C.lathe([(1.02,-.30),(1.02,.02),(.95,.10),(.88,.12),(.86,.24),(.80,.30),(.70,.31),(.64,.22),(.62,.34),(.56,.40),(.46,.40),(.42,.28),(.42,.20),(0,.20)],DRM,60,'y'); C.torus((0,.315,0),.75,.012,BU,56,6,'y'); C.torus((0,.405,0),.51,.010,BU2,48,6,'y'); C.box((0,.30,0),(.085,.10,.84),DRM,.01,1)
    for s in(-1,1): C.box((0,.40,s*.60),(.26,.16,.20),DRM,.03,2); C.box((0,.485,s*.60),(.18,.03,.07),RD,.01,1); C.box((.0,.38,s*.72),(.30,.10,.05),BU2,.01,1)
with Gd.at(CX+1.72*cos(PA),CY+1.72*sin(PA),DZ,rz=PA-pi/2):
    with Gd.at(0,.215,0): [Gd.poly([(s*.045,-.36)]+[(s*max(.045,.375*cos(a)),.375*sin(a)) for a in[-1.35+2.7*k/14 for k in range(15)]]+[(s*.045,.36)],'EMIT_ffffff_9',.02,'y') for s in(-1,1)]
# tube to starboard: ribbed sleeve, then the bright cage, then the mouth in the wall
tx=lambda x:(CX+x,CY,DZ)
C.lathe([(.80,1.70),(.80,2.0),(.74,2.05),(.70,2.10),(.70,3.05),(.76,3.10),(.76,3.20),(.62,3.24)],DK2,56,'x',c=(CX,CY,DZ)); [C.box((CX+2.57,CY+.705*cos(a),DZ+.705*sin(a)),(.92,.020,.030),BU2,0,rot=(a,0,0)) for a in[2*pi*k/44 for k in range(44)]]; [C.box((CX+2.05,CY+.72*cos(a),DZ+.72*sin(a)),(.70,.62,.10),BU,.03,2,rot=(a-pi/2,0,0)) for a in(pi/4,3*pi/4,5*pi/4,7*pi/4)]
GT=gl('beam')
for j,(x0,x1,mt) in enumerate(((3.24,3.92,'EMIT_ffffff_9'),(4.0,4.68,'EMIT_ff5aa8_6'),(4.76,5.42,'EMIT_c81e6a_4'))):
    for k in range(10):
        a=2*pi*(k+.5)/10; w=.44; GT.grid(lambda u,v:(CX+mixv(x0,x1,v),CY+.54*cos(a+(u-.5)*w),DZ+.54*sin(a+(u-.5)*w)),4,1,mt); GT.grid(lambda u,v:(CX+mixv(x0,x1,v),CY+.54*cos(a+(u-.5)*w),DZ+.54*sin(a+(u-.5)*w)),4,1,mt,flip=True)
    alight((CX+(x0+x1)/2,CY,DZ-.7),[26,20,16][j],.6,.6,col=[(1,.9,1),(1,.35,.62),(1,.12,.35)][j],s='B'); alight((CX+(x0+x1)/2,CY+.75,DZ),[14,14,12][j],.6,.6,rot=(-pi/2 if 0 else pi/2,0,0),col=[(1,.9,1),(1,.35,.62),(1,.12,.35)][j],s='B')
for x in(3.24,3.96,4.72,5.44): C.torus(tx(x),.55,.045,DK2,44,8,'x')
[C.tube([(CX+3.2,CY+.56*cos(a),DZ+.56*sin(a)),(CX+5.5,CY+.56*cos(a),DZ+.56*sin(a))],.026,DK2,7) for a in[2*pi*k/10 for k in range(10)]]; C.lathe([(.30,3.2),(.30,5.6)],DK2,20,'x',c=(CX,CY,DZ),cap=False)
with C.at(CX+RW,CY,-.30): # recess with rounded corners, red light in it
    RC=rrect(2.5,2.5,.42,8); n=len(RC); C.grid(lambda u,v:(mixv(-.04,.95,v),RC[int(round(u*n))%n][0]*1.0,RC[int(round(u*n))%n][1]),n,3,'satin#a03040',smooth=True); C.tube([(-.05,a,b) for a,b in RC],.07,BU,8,closed=True)
    with C.look((-4,0,0)): C.grid(lambda u,v:(.95,-1.3+2.6*u,-1.3+2.6*v),4,4,'satin#6a1c2a',smooth=False)
    [C.box((.3,s*.75,-.55),(1.1,.10,1.4),RD,.02,1,rot=(0,.5*0,s*.25)) for s in(-1,1)]; C.lathe([(.72,.3),(.72,.6),(.5,.75),(0,.75)],DK2,36,'x',c=(0,0,DZ+.30)); [C.box((-.02+.0,s*1.0,DZ+.30+q),(.10,.5,.09),'PLAIN_b87a8a_.4_0',.01,1,rot=(s*q*1.2,0,0)) for s in() for q in(-.4,.4)]
C.colbox((CX+RW+1.0,CY,0),(.1,3,13)); alight((CX+RW+.4,CY,-.9),30,1.2,.8,col=(1,.10,.16),s='B'); alight((CX+RW+.4,CY,.7),30,1.2,.8,rot=(pi,0,0),col=(1,.10,.16),s='B')
# second column behind, knurled, with a collar
KX,KY=1.55,-71.55; Gk=gl('knurl'); NR_=26; dz=.115; rows=int((CZ1-CZ0)/dz)
def kn(P):
    vs={}
    def vt(i,j,out): 
        k=(i%NR_,j,out); 
        if k not in vs: a=2*pi*((i+.5*(j%2))/NR_); q=.80+(.030 if out else 0); vs[k]=P.bm.verts.new((KX+q*cos(a),KY+q*sin(a),CZ0+dz*j))
        return vs[k]
    hi,lo=P.mi('EMIT_43c4ff_3'),P.mi('EMIT_0f5fae_1.5')
    for j in range(0,rows-1):
        for i in range(NR_): # a small pyramid on every lozenge
            i0=i; a=2*pi*((i+.5+.5*(j%2))/NR_); c=P.bm.verts.new((KX+.842*cos(a),KY+.842*sin(a),CZ0+dz*(j+.5))); L_,R_=vt(i0,j,0),vt(i0+1,j,0); U_=vt(i0+(1 if j%2 else 0),j+1,0)
            for q,m_ in(((L_,R_,c),lo),((R_,U_,c),hi),((U_,L_,c),hi)):
                try: F_=P.bm.faces.new(q); F_.material_index=m_
                except ValueError: pass
            U2=vt(i0+(1 if j%2 else 0)+1,j+1,0)
            try: F_=P.bm.faces.new((R_,U2,U_)); F_.material_index=lo
            except ValueError: pass
with Gk.look(lambda c:(c.x+(c.x-KX)*9,c.y+(c.y-KY)*9,c.z)): kn(Gk)
C.lathe([(.80,0),(.80,13)],DK2,30,c=(KX,KY,CZ0),cap=False) if 0 else None
for z in(-3.4,1.05,4.6): C.lathe([(.82,-.30),(.92,-.28),(.98,-.20),(.98,.20),(.92,.28),(.82,.30)],BU2,44,c=(KX,KY,z)); [C.box((KX+1.0*cos(a),KY+1.0*sin(a),z),(.16,.52,.62),DK2,.03,2,rot=(0,0,a)) for a in(2.2,2.2+pi)]; [C.box((KX+1.09*cos(2.2)+q*sin(2.2),KY+1.09*sin(2.2)-q*cos(2.2),z+.1),(.02,.10,.16),'PLAIN_cfd3d6_.4_0',0,rot=(0,0,2.2)) for q in(-.12,.12)]
for z in(CZ0,CZ1): C.lathe([(1.25,0),(1.25,.10 if z<0 else -.10),(.95,.3 if z<0 else -.3),(.84,.32 if z<0 else -.32)],BU2,40,c=(KX,KY,z))
for k in range(5): alight((CX+1.9*cos(2.4*k),CY+1.9*sin(2.4*k),[-4.8,-3.2,1.8,3.4,5.2][k]),85,.9,1.2,rot=(pi/2,0,2.4*k+pi/2),col=(.18,.55,1),s='B')
for z in(-4.6,-.4,3.4): alight((KX-1.0,KY+1.2,z),60,.7,1.6,rot=(pi/2,0,2.4+pi/2),col=(.2,.62,1),s='B')
# work lamps: cold, let into the undersides of the balconies
for i in range(8):
    a=i*pi/4
    for z,r_ in((2.75-.20,4.7),(CZ1-.05,4.9)): p.box((CX+r_*cos(a),CY+r_*sin(a),z),(.30,1.1,.06),DK2,.015,1,rot=(0,0,a)); p.box((CX+r_*cos(a),CY+r_*sin(a),z-.034),(.20,1.0,.008),'EMIT_cfe2ff_5',0,rot=(0,0,a)); alight((CX+r_*cos(a),CY+r_*sin(a),z-.06),13,.2,1.0,rot=(0,0,a),col=(.62,.78,1))
C.colbox((CX,CY,0),(2.4,2.4,13)); [C.colbox((CX,CY,DZ),(3.7,1.6,2.6),rot=(0,0,a)) for a in(0,pi/4,pi/2,3*pi/4)]
# ================================================================ build
for n,l in(('P_engview',(0,-39.6,M0)),('P_console',(0,-42.5,LP)),('P_coreview',(-4.4,-64.,M0)),('P_core_c',(CX,CY,DZ)),('P_beam',(CX+4.4,CY,DZ)),('P_mach',(0,YF-4,ZC))): empty(n,l)
if arg('bake') or arg('shed'): shed()
A,U=build_all(); GG=[q.build() for q in GL]; MV=finish_doors()+build_seats(CH_)
for q in MV_:
    o=q.build(); [o.__setitem__(k,v) for k,v in getattr(q,'props',{}).items()]; MV.append(o)
if arg('tris'): [print('EXPORT',o.name,sum(len(g.vertices)-2 for g in o.data.polygons)) for o in A+U+GG]; print('EXPORT moving',sum(len(g.vertices)-2 for o in MV for g in o.data.polygons))
print('EXPORT screens',sorted(set(K_.SCREENS)))
if not arg('nocol'): build_cols('COL_x_h') if 0 else build_cols('COL_e')
smooth_all()
if arg('bake'): bake_two(A,U,'solx',int(os.environ.get('LMS',2048)),int(os.environ.get('SPP',16)),int(os.environ.get('VS',12))); bake_ao(list({o.data.name:o for o in MV}.values()),8,.8)
VW={'ec':((-5.4,-28.6,.3),(2.5,-38.,-.8),16),'e6':((.55,-39.4,.30),(-.35,-46.4,-2.15),22),'e7':((.9,-38.7,1.1),(-.35,-47.5,-1.75),18),'e8':((3.6,-52.,-4.4),(-1.,-45.,-3.2),16),'ga':((-5.4,-59.0,.2),(3.5,-61.4,-.4),15),'c8':((-2.05,-63.25,.02),(.75,-70.2,.05),14.5),'cp':((-3.4,-65.6,-.1),(-1.4,-67.2,-.42),18),'c9':((-4.6,-64.6,.2),(2.2,-69.4,.6),14)}
if arg('shot'):
    for k,(c,l,le) in VW.items():
        if arg('v'+k) or arg('vall'): render(os.environ['SCR']+f'/sx_{k}.jpg',c,l,le,(800,500),int(os.environ.get('RS',12)),sky=(.01,.012,.02),sky_e=.1,sun_e=0,expo=float(os.environ.get('EX','.4')))
if not arg('noexp'): export('solx')
