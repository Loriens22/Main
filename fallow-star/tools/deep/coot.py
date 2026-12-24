"""COOT: Maren's two-seat submarine, built like the water bird: slate body, white forehead, red-rimmed eyes, green feet with lobes. +Y ahead, Z up, metres; origin in the middle of the cabin."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
from craftlib import *
PARTS=[]; _i=Part.__init__
def _reg(s,name,*a,**k): _i(s,name,*a,**k); (PARTS.append(s) if name!='tmp' else None)
Part.__init__=_reg
reset(); BK='hull#34393d'; WH='hull#dcd8cb'; RD='paint#a8261c'; GR='paint#8c9a4a'; DK='darkmetal'; ST='steel'; CP='PLAIN_a8663a_.34_1'; YE='paint#c08f22'
H=Part('HULL'); N=48
# ---- pressure hull: cylinder with ribs, drawn in to the tail
prof=[(.02,-3.42),(.20,-3.40),(.34,-3.28),(.46,-3.02),(.62,-2.66),(.86,-2.20),(1.06,-1.72),(1.19,-1.20),(1.25,-.62),(1.26,0),(1.26,.95),(1.245,1.30)]
H.lathe(prof,BK,N,'y',cap=False)
for y,r in((-2.2,.86),(-1.45,1.135),(-.75,1.243),(.05,1.26),(.85,1.26)): H.lathe([(r,y-.05),(r+.035,y-.03),(r+.035,y+.03),(r,y+.05)],BK,N,'y',cap=False); [H.cyl(((r+.037)*math.cos(a),y,(r+.037)*math.sin(a)),.012,.02,ST,6,rot=(0,pi/2-a,0)) for a in [2*pi*i/28 for i in range(28)]]
# plating seams: raised straps along the back and flanks
for a in(-.45,.35,1.05,pi/2+.52,pi-.35,pi+.45): H.tube([((r_+.006)*math.cos(a),y_,(r_+.006)*math.sin(a)) for r_,y_ in prof[4:]],.014,BK,6)
# ---- the white forehead: dome flange, shield and bill
H.lathe([(1.245,1.26),(1.36,1.28),(1.385,1.34),(1.385,1.50),(1.35,1.56),(1.17,1.58),(1.15,1.50),(1.15,1.28)],WH,N,'y',cap=False)
for i in range(24): a=2*pi*(i+.5)/24; H.cyl((1.265*math.cos(a),1.585,1.265*math.sin(a)),.034,.05,ST,6,'y'); H.cyl((1.265*math.cos(a),1.565,1.265*math.sin(a)),.05,.012,DK,12,'y')
def shield(u,v): # wide at the flange, a rounded point behind the hatch
    y=1.30-1.62*v; w=(.74*math.sqrt(max(0,1-v**2.6)))*(1-.12*math.sin(v*pi)); a=pi/2-(u*2-1)*w; r=1.268+.055*(1-abs(u*2-1)**6)*(1-v**8); return(r*math.cos(a),y,r*math.sin(a))
with H.look(lambda c:(c[0]*3,c[1],c[2]*3)): H.grid(shield,18,18,WH)
H.poly([(1.52,-1.30),(1.52,-.98),(1.98,-1.06),(2.36,-1.20),(2.62,-1.335),(2.56,-1.37),(2.0,-1.36)],WH,.0,'x') if False else None
def bill(u,v): # the bill under the dome: sampling scoop above, sounder inside
    y=1.38+1.22*v; w=.46*(1-v)**.55+.03; h=.20*(1-v)**.8+.028; a=2*pi*u; return(w*math.cos(a)*(1-.15*max(0,math.sin(a))),y,-1.16-.09*v+h*math.sin(a)*(1 if math.sin(a)>0 else .62))
H.grid(bill,28,14,WH,closed_u=True); H.box((0,2.60,-1.25),(.07,.05,.05),RD,.012,2); H.tube([(-.44,1.42,-1.13),(-.40,1.62,-1.15),(-.30,1.92,-1.17),(-.12,2.38,-1.20),(0,2.52,-1.21),(.12,2.38,-1.20),(.30,1.92,-1.17),(.40,1.62,-1.15),(.44,1.42,-1.13)],.013,DK,6)
# ---- red-rimmed portholes
GL=Part('GLASS_eyes')
for s in(-1,1):
    with H.at(s*1.215,.42,.26,ry=s*(pi/2-.21)):
        H.lathe([(.19,-.05),(.19,.05),(.215,.075),(.265,.075),(.285,.05),(.285,-.06)],RD,32,cap=False); H.lathe([(.29,-.03),(.33,-.01),(.33,.02),(.29,.045)],BK,32,cap=False); [H.cyl((.24*math.cos(a),.24*math.sin(a),.082),.014,.018,ST,6) for a in [2*pi*i/12 for i in range(12)]]; H.lathe([(.0,.012),(.188,.012)],'cabin#2a2622',28,cap=False)
    with GL.at(s*1.215,.42,.26,ry=s*(pi/2-.21)): GL.lathe([(0,.074),(.08,.071),(.15,.058),(.192,.034)],'GLASS_clear',28,cap=False)
# ---- hatch tower, hand rails, mast
H.lathe([(.50,1.16),(.49,1.52),(.52,1.54),(.52,1.61),(.47,1.63),(.38,1.63)],BK,36,c=(0,-.62,0),cap=False); H.lathe([(.525,1.42),(.545,1.43),(.545,1.47),(.525,1.48)],WH,36,c=(0,-.62,0),cap=False)
HT=Part('A_hatch',origin=(0,-1.07,1.63)); HT.lathe([(0,.10),(.20,.085),(.36,.045),(.455,.0),(.455,-.03),(.36,-.03)],BK,32,c=(0,.45,0),cap=False); HT.torus((0,.45,.155),.16,.014,RD,28,8); [HT.tube([(0,.45,.15),(.16*math.cos(a),.45+.16*math.sin(a),.155)],.010,RD,6) for a in(0,2.094,4.189)]; HT.cyl((0,.45,.11),.035,.09,ST,14); HT.box((0,.02,-.005),(.26,.10,.05),DK,.01)
for s in(-1,1): handrail(H,(s*.62,-.20,1.12),(s*.62,-1.42,1.02),(s*.05,0,.15),YE,.017); H.tube([(s*.67,-.8,1.24),(s*.62,-.8,1.07)],.014,YE,8)
H.tube([(0,-1.28,1.15),(0,-1.30,1.62),(0,-1.36,2.12)],.028,DK,10,smoothn=4); H.cyl((0,-1.365,2.17),.055,.11,'EMIT_ff3a22_1.2',14,bev=.02); H.cyl((0,-1.365,2.10),.065,.03,ST,14); H.tube([(.09,-1.28,1.15),(.09,-1.29,1.72)],.011,ST,6); H.cyl((.09,-1.29,1.77),.035,.10,WH,12,bev=.012); H.tube([(-.10,-1.28,1.15),(-.10,-1.28,1.55),(-.10,-1.18,1.60)],.014,CP,8,smoothn=5)
# ---- saddle tanks with straps, gills and vertical thrusters
for s in(-1,1):
    c=(s*1.36,-.34,-.50); pf=[(0,-1.98),(.16,-1.95),(.30,-1.84),(.40,-1.62),(.44,-1.35),(.445,-.4),(.445,1.15),(.41,1.46),(.31,1.70),(.16,1.84),(0,1.88)]
    H.lathe(pf,BK,32,'y',c,cap=False)
    for y in(-1.2,-.1,1.05): H.lathe([(.447,y-.045),(.465,y-.04),(.465,y+.04),(.447,y+.045)],ST,32,'y',c,cap=False); H.box((s*1.17,y-.34,-.14),(.30,.09,.12),DK,.015,2,rot=(0,s*.5,0)); H.box((s*1.10,y-.34,-.80),(.42,.09,.10),DK,.015,2,rot=(0,-s*.45,0))
    H.lathe([(.450,1.17),(.452,1.18),(.452,1.40),(.42,1.47)],WH,32,'y',c,cap=False)
    for k in range(6): H.box((s*1.36+s*.435,-.34-.72+k*.115,-.50),(.03,.05,.26),DK,.008,1,rot=(0,0,s*.35)) # gills
    H.lathe([(.27,.40),(.31,.445),(.34,.44),(.34,.30)],BK,28,c=(s*1.36,.42,-.50),cap=False); H.lathe([(.27,.40),(.25,.2),(.25,-.3),(.29,-.46),(.34,-.43),(.34,-.30)],'cabin#1b1d1e',28,c=(s*1.36,.42,-.50),cap=False); [H.box((s*1.36+d,.42,-.075),(.012,.52,.02),ST,.003) for d in(-.16,-.08,0,.08,.16)]
    v=Part('A_vprop_'+('l' if s<0 else 'r'),origin=(s*1.36,.42,-.22)); v.cyl((0,0,0),.05,.14,ST,14,bev=.012)
    for i in range(5):
        with v.at(rz=2*pi*i/5): v.grid(lambda a,b:(.04+.19*a,(b-.5)*.11*(1-.25*a),(.5-b)*.075*(1-.35*a)),5,3,CP); v.grid(lambda a,b:(.04+.19*a,(b-.5)*.11*(1-.25*a),(.5-b)*.075*(1-.35*a)-.006),5,3,CP,flip=True)
# ---- main thrusters: shrouds on trunnions
def screw(p,R,n,m=CP,tw=.95):
    p.lathe([(0,-.20),(.045,-.17),(.075,-.08),(.082,.04),(.07,.12),(.05,.15)],m,20,'y',cap=False)
    for i in range(n):
        def bl(a,b,o=0): r=.07+(R-.07)*a; c=(.20+.10*math.sin(a*pi*.85))*R*1.5*(1-.55*a**6); t=tw*(1.05-.62*a)+.12; sk=.55*a*a; q=(b-.5)*c; return(r*math.cos(sk+q/r*math.cos(t)) ,q*math.sin(t)*1.0+o*math.cos(t),r*math.sin(sk+q/r*math.cos(t)))
        with p.at(ry=2*pi*i/n): p.grid(lambda a,b:bl(a,b,.008),12,6,m); p.grid(lambda a,b:bl(a,b,-.008),12,6,m,flip=True)
for s in(-1,1):
    q=Part('A_thr_'+('l' if s<0 else 'r'),origin=(s*1.10,-2.62,.02)); q.lathe([(.445,.24),(.475,.285),(.52,.27),(.54,.16),(.525,-.05),(.485,-.27),(.462,-.28),(.445,-.22),(.435,0),(.445,.24)],BK,40,'y',cap=False); q.lathe([(.541,.10),(.548,.11),(.548,.17),(.541,.18)],WH,40,'y',cap=False)
    for a in(.3,.3+2*pi/3,.3+4*pi/3): q.box((.25*math.cos(a),.16,.25*math.sin(a)),(.42,.14,.022),DK,.008,1,rot=(0,-a,0))
    q.lathe([(0,.33),(.05,.32),(.09,.26),(.10,.12),(.095,.06)],BK,20,'y',cap=False); q.cyl((-s*.62,.02,0),.075,.22,ST,20,'x',bev=.015); q.tube([(-s*.5,.12,.05),(-s*.42,.3,.12),(-s*.15,.30,.06)],.014,CP,8,smoothn=5)
    k=Part('A_prop_'+('l' if s<0 else 'r'),parent=None,origin=(s*1.10,-2.68,.02)); screw(k,.425,6)
    H.tube([(s*.55,-2.62,.02),(s*.50,-2.62,.02)],.13,BK,20); H.lathe([(.16,0),(.16,.04),(.11,.06)],DK,20,'x',(s*.52 if s>0 else -.56,-2.62,.02)); H.box((s*.42,-2.4,.02),(.30,.44,.20),BK,.05,3)
# ---- tail feathers: fin, rudder, planes
def foil(p,root,tip,span,axis,th=.09,m=BK,n=10):
    """root/tip: (lead y, trail y, offset); span direction axis ('z' or 'x'), from s0 to s1"""
    s0,s1=span
    for f in(1,-1):
        def g(u,v,f=f): l0=root[0]+(tip[0]-root[0])*v; l1=root[1]+(tip[1]-root[1])*v; y=l0+(l1-l0)*u; t=th*(1-.45*v)*f*(2.6*math.sqrt(u)*(1-u)*(1-.2*u)); a=s0+(s1-s0)*v; return(t,y,a) if axis=='z' else (a,y,t)
        p.grid(g,n,6,m,flip=(f>0)==(axis=='z')==((s1>s0)))
    e=[(0 if axis=='z' else s1,tip[0]+(tip[1]-tip[0])*u,s1 if axis=='z' else 0) for u in [i/8 for i in range(9)]]; p.tube(e,.018,m,6)
with H.look(lambda c:(c[0]*50,c[1],c[2])): foil(H,(-2.45,-3.10),(-2.86,-3.16),(.52,1.40),'z')
RU=Part('A_rudder',origin=(0,-3.12,.95))
with RU.look(lambda c:(c[0]*50,c[1],c[2])): foil(RU,(-.01,-.46),(-.05,-.36),(-.44,.46),'z',.06,WH)
RU.cyl((0,0,0),.022,.98,ST,10)
for s in(-1,1):
    f=Part('A_plane_'+('l' if s<0 else 'r'),origin=(s*1.78,.86,-.50))
    with f.look(lambda c:(c[0],c[1],c[2]*50)): foil(f,(.22,-.26),(.06,-.24),(0,s*.62),'x',.055,WH)
    f.cyl((0,0,0),.05,.10,ST,14,'x')
# ---- green feet: skids with lobes
for s in(-1,1):
    x=s*.86; H.tube([(x,1.42,-1.46),(x,1.20,-1.66),(x,.9,-1.72),(x,-1.7,-1.72),(x,-2.0,-1.66)],.065,GR,12,smoothn=5)
    for y in(.85,-1.35): H.tube([(x,y,-1.72),(s*.80,y+.03,-1.42),(s*.70,y+.06,-1.02)],.055,GR,12,smoothn=4); H.torus((x,y,-1.70),.075,.03,DK,18,8,'y')
    for y,w in((1.20,.17),(.62,.23),(.05,.25),(-.52,.25),(-1.08,.23),(-1.60,.17)): # the lobes
        H.grid(lambda u,v,y=y,w=w:(x+(w*(.25+.75*v))*math.cos(2*pi*u)*(.0 if v==0 else 1),y+(w*1.25*v)*math.sin(2*pi*u),-1.735-.018*v*v),18,5,GR,closed_u=True,flip=True); H.grid(lambda u,v,y=y,w=w:(x+(w*(.25+.75*v))*math.cos(2*pi*u)*(.0 if v==0 else 1),y+(w*1.25*v)*math.sin(2*pi*u),-1.772-.010*v*v+.012*v**8),18,5,GR,closed_u=True); H.torus((x,y,-1.76),1,.022,GR,20,6) if False else H.tube([(x+w*math.cos(a),y+w*1.25*math.sin(a),-1.765) for a in [2*pi*i/20 for i in range(20)]],.022,GR,6,closed=True)
# ---- lamp bar and lamps
for s in(-1,1):
    L=(s*.92,1.36,1.10); d=.10*s
    H.tube([(s*.72,1.0,1.02),(s*.86,1.12,1.16),(s*.92,1.24,1.12)],.035,DK,10,smoothn=4)
    with H.at(*L,rx=-.06,rz=-d): H.lathe([(0,-.20),(.09,-.19),(.15,-.13),(.18,-.02),(.19,.14),(.215,.17),(.215,.23),(.185,.235),(.175,.20)],BK,28,'y',cap=False); H.lathe([(.205,.175),(.222,.18),(.222,.22),(.205,.225)],RD,28,'y',cap=False); H.lathe([(.175,.20),(.12,.10),(.05,.05),(0,.05)],'steel',28,'y',cap=False); [H.lathe([(.155,-.12+.04*k),(.19,-.115+.04*k),(.19,-.10+.04*k),(.155,-.095+.04*k)],BK,28,'y',cap=False) for k in range(4)]
    E=Part('LAMP_'+('l' if s<0 else 'r'),origin=L,rot=(-.06,0,-d)); E.lathe([(0,.215),(.10,.21),(.172,.195)],'EMIT_fff0d6_6',28,'y',cap=False); empty('P_lamp_'+('l' if s<0 else 'r'),(L[0],L[1]+.25,L[2]))
B=Part('LAMP_bar'); H.box((0,1.40,1.44),(.62,.10,.10),BK,.02,2); H.box((0,1.36,1.38),(.10,.10,.12),DK,.01)
for i in range(4): B.box((-.225+i*.15,1.452,1.44),(.12,.012,.066),'EMIT_e8f4ff_5',.004); H.box((-.225+i*.15,1.452,1.44),(.134,.008,.08),DK,.004)
[nav(H,(s*1.36,-1.78+.0,-.02),c,.05) for s,c in((-1,'ff2a1a'),(1,'1aff5a'))]; H.box((0,-3.38,.18),(.05,.05,.05),'EMIT_ffffff_3',.01,2)
# ---- arm and basket (right), tool mount (left and top)
A1=Part('A_arm1',origin=(.62,1.44,-1.08)); A1.cyl((0,0,0),.085,.16,YE,18,'x',bev=.02); A1.tube([(0,0,0),(0,.62,.16)],.048,YE,12); A1.tube([(.06,.06,-.02),(.055,.50,.09)],.022,ST,10); A1.cyl((0,.62,.16),.07,.15,YE,18,'x',bev=.02)
A2=Part('A_arm2',origin=(.62,2.06,-.92)); A2.tube([(0,0,0),(0,.52,-.16)],.040,YE,12); A2.tube([(-.05,.03,.02),(-.05,.40,-.10)],.018,ST,8); A2.cyl((0,.55,-.17),.055,.10,DK,16,'y',bev=.012)
for s,nm in((-1,'a'),(1,'b')): c=Part('A_claw_'+nm,origin=(.62+s*.03,2.66,-1.10)); c.tube([(0,0,0),(s*.075,.07,0),(s*.075,.16,0),(s*.012,.235,0)],.018,ST,8,smoothn=4); c.box((s*.012,.225,0),(.016,.05,.05),'rubber',.004)
for i in range(9): x=-.62+i*.075; H.tube([(x,1.50,-1.06),(x,1.52,-1.34),(x,1.86,-1.36),(x,1.90,-1.10)],.006,ST,5)
for z,y0,y1 in((-1.08,1.50,1.90),(-1.22,1.51,1.88)): H.tube([(-.62,y0,z),(-.62,y1,z),(-.02,y1,z),(-.02,y0,z)],.010,ST,6,closed=True)
[H.tube([(-.62,y,-1.35),(-.02,y,-1.35)],.006,ST,5) for y in(1.56,1.64,1.72,1.80)]
H.cyl((0,1.02,1.40),.13,.20,DK,20,bev=.02); TU=Part('A_turret',origin=(0,1.02,1.52)); TU.cyl((0,0,.02),.16,.07,BK,24,bev=.02); [TU.box((s*.11,0,.12),(.035,.16,.18),BK,.012,2) for s in(-1,1)]; [TU.cyl((s*.135,0,.15),.032,.03,ST,12,'x') for s in(-1,1)]
# seven heads for the mount; the game shows the fitted one. All sit on the same trunnion
TO=(0,1.02,1.67)
def head(n): return Part('T_'+n,origin=TO)
t=head('flash'); t.lathe([(0,-.20),(.10,-.19),(.13,-.10),(.13,.04),(.21,.20),(.225,.22),(.225,.25),(.20,.25)],WH,28,'y',cap=False); t.lathe([(.20,.245),(.10,.14),(0,.12)],'steel',28,'y',cap=False); t.torus((0,.18,0),.075,.018,'EMIT_f4fbff_7',26,8,'y'); [t.lathe([(.13,-.09+.035*k),(.16,-.085+.035*k),(.16,-.075+.035*k),(.13,-.07+.035*k)],DK,28,'y',cap=False) for k in range(4)]
t=head('thumper'); t.cyl((0,-.06,0),.10,.22,DK,24,'y',bev=.02); t.lathe([(.12,.02),(.26,.10),(.30,.20),(.305,.24),(.28,.24),(.10,.12),(0,.10)],CP,32,'y',cap=False); t.lathe([(0,.16),(.06,.155),(.10,.125)],WH,20,'y',cap=False); [t.tube([(.25*math.cos(a),.09,.25*math.sin(a)),(.11*math.cos(a),-.10,.11*math.sin(a))],.012,ST,6) for a in [2*pi*i/6 for i in range(6)]]
t=head('arc'); t.cyl((0,-.08,0),.09,.26,YE,20,'y',bev=.02); [t.lathe([(.05,.08+.06*k),(.105-.012*k,.085+.06*k),(.105-.012*k,.115+.06*k),(.05,.12+.06*k)],'PLAIN_b8b0a0_.25_0',24,'y',cap=False) for k in range(5)]; t.cyl((0,.24,0),.035,.36,CP,14,'y'); [t.tube([(0,.38,0),(s*.05,.44,0),(s*.075,.58,0)],.012,CP,8,smoothn=4) for s in(-1,1)]; t.cyl((0,.6,0),.001,.001,CP,3) if False else None
t=head('spike'); t.box((0,-.05,0),(.17,.36,.15),BK,.02,2); [t.cyl((x,.18,z),.036,.36,ST,14,'y',bev=.006) for x,z in((-.045,.03),(.045,.03),(0,-.045))]; [t.lathe([(.0,.50),(.022,.40),(.022,.34)],'steel',10,'y',(x,0,z),cap=False) for x,z in((-.045,.03),(.045,.03),(0,-.045))]; t.lathe([(.115,.0),(.125,.01),(.125,.05),(.115,.06)],RD,24,'y',cap=False)
t=head('lance'); t.cyl((0,-.10,0),.115,.24,'PLAIN_c9dbe0_.3_.6',24,'y',bev=.03); t.cyl((-.0,.0,.13),.06,.36,WH,20,'y',bev=.03); t.lathe([(.05,.02),(.045,.42),(.075,.46),(.075,.52),(.03,.54),(.02,.50)],ST,20,'y',cap=False); [t.lathe([(.05,.08+.07*k),(.085,.085+.07*k),(.085,.10+.07*k),(.05,.105+.07*k)],'PLAIN_9fc4cf_.2_.7',20,'y',cap=False) for k in range(5)]; t.tube([(0,.05,.10),(.10,.10,.06),(.08,.22,.0),(.0,.30,.0)],.012,CP,8,smoothn=5)
t=head('decoy'); t.box((0,-.02,0),(.30,.40,.22),YE,.02,2); [t.lathe([(.045,.18),(.055,.185),(.055,.215),(.045,.22)],DK,14,'y',(x,0,z),cap=False) for x in(-.09,0,.09) for z in(-.055,.055)]; [t.lathe([(0,.225),(.03,.21),(.044,.18)],'EMIT_ffd890_1.5',14,'y',(x,0,z),cap=False) for x in(-.09,0,.09) for z in(-.055,.055)]
t=head('last'); t.cyl((0,-.14,0),.17,.30,BK,28,'y',bev=.04); t.lathe([(.17,.0),(.205,.02),(.205,.10),(.15,.13),(.12,.62),(.145,.65),(.145,.72),(.10,.72),(.085,.60)],BK,28,'y',cap=False); [t.box((.125*math.cos(a),.36,.125*math.sin(a)),(.03,.50,.05),RD,.008,1,rot=(0,-a,0)) for a in [2*pi*i/6 for i in range(6)]]; t.lathe([(.084,.40),(.05,.38),(0,.37)],'EMIT_ff5a20_2.5',18,'y',cap=False); t.torus((0,-.30,0),.10,.02,CP,20,8,'y')
# ---- hull frames II..V, added one set at a time
for i,(m,ys) in enumerate(((ST,(-1.05,.45)),(CP,(-1.45,-.35,.62)),(WH,(-1.75,-1.05,.12,1.05)),(RD,(-2.05,-.75,.45)))):
    f=Part(f'U_frame{i+2}')
    for y in ys:
        r=np.interp(y,[p[1] for p in prof],[p[0] for p in prof]); f.lathe([(r,y-.07),(r+.075+.012*i,y-.055),(r+.09+.012*i,y),(r+.075+.012*i,y+.055),(r,y+.07)],m,N,'y',cap=False)
        for a in [pi*k/6+.1 for k in range(12)]: f.box(((r+.095+.012*i)*math.cos(a),y,(r+.095+.012*i)*math.sin(a)),(.05,.085,.05),DK,.008,1,rot=(0,-a,0))
# ---- glass dome
D=Part('GLASS_dome'); D.lathe([(1.15,1.50),(1.145,1.62),(1.10,1.86),(1.0,2.10),(.84,2.30),(.62,2.46),(.36,2.555),(0,2.59)],'GLASS_clear',56,'y',cap=False)
# ---- cabin: what is seen through the dome and what is seen from the seat
I=Part('CABIN'); I.lathe([(1.20,1.50),(1.20,-.9),(1.05,-1.35),(0,-1.36)],'cabin#8f9a92',40,'y',cap=False); [I.lathe([(1.20,y-.03),(1.13,y-.025),(1.13,y+.025),(1.20,y+.03)],'cabin#5f6a64',40,'y',cap=False) for y in(-.7,-.1,.5,1.1)]
I.box((0,.05,-.80),(1.66,2.5,.05),'rubberfloor',.01)
for x,y in((0,.28),(0,-.72)):
    with I.at(x,y,-.42): I.box((0,0,0),(.52,.50,.14),'ribfab#7a4a30',.05,3); I.box((0,-.27,.36),(.50,.13,.70),'ribfab#7a4a30',.05,3,rot=(.16,0,0)); I.box((0,-.38,.78),(.30,.10,.20),'ribfab#7a4a30',.04,3); I.cyl((0,0,-.2),.08,.3,DK,16); [I.box((s*.30,-.02,.16),(.07,.36,.05),'cabin#3a3d3c',.02,2) for s in(-1,1)]
with I.at(0,1.10,-.52): # the desk
    I.box((0,.06,-.06),(1.30,.34,.30),'cabin#3b4442',.03,3); I.box((0,-.06,.16),(1.34,.20,.26),'cabin#59645f',.03,3,rot=(-.62,0,0))
    scr(I,(0,-.15,.20),.34,.25,'SCR_c_sonar',(pi/2-.62,0,0)); scr(I,(-.44,-.15,.20),.24,.20,'SCR_c_dive',(pi/2-.62,0,0)); scr(I,(.44,-.15,.20),.24,.20,'SCR_c_body',(pi/2-.62,0,0))
    for i in range(12): I.cyl((-.60+i*.109,-.075,.302),.011,.03,('EMIT_ffb040_1.4' if i%4==1 else 'EMIT_60ff90_1' if i%5==0 else 'steel'),8,rot=(-.62,0,0))
for s in(-1,1):
    I.tube([(s*.52,.62,-.62),(s*.50,.66,-.30)],.022,DK,10); g=Part('A_stick_'+('l' if s<0 else 'r'),origin=(s*.50,.66,-.30)); g.lathe([(0,.16),(.022,.155),(.028,.12),(.022,.06),(.026,.0),(.03,-.02)],'rubber',14,cap=False); g.cyl((0,.02,.13),.010,.03,RD,8,'y')
    I.tube([(s*1.08,1.35,.30),(s*1.10,.6,.34),(s*1.10,-.8,.34)],.026,CP,10,smoothn=4); I.tube([(s*1.04,1.35,.46),(s*1.05,.6,.50),(s*1.04,-.8,.50)],.018,ST,8,smoothn=4); [I.torus((s*1.02,y,.42),.065,.011,RD if y>0 else YE,18,6,'x') for y in(.95,-.35)]; [I.cyl((s*1.075,y,.10),.07,.05,ST,20,'x',bev=.01) for y in(.78,.98)]; [I.cyl((s*1.045,y,.10),.058,.012,'PLAIN_e8e2d0_.4_0',20,'x') for y in(.78,.98)]
I.box((0,1.28,.92),(.9,.12,.10),'cabin#59645f',.02,2); [I.box((x,1.22,.915),(.05,.03,.03),'EMIT_ffcf90_2',.005) for x in(-.3,0,.3)]
W=Part('A_charm',origin=(.0,1.36,.86)); W.tube([(0,0,0),(0,0,-.16)],.0025,ST,4); W.lathe([(0,-.16),(.016,-.165),(.022,-.20),(.027,-.225),(.0,-.223)],CP,14,cap=False) # her grandmother's thimble
I.box((-.98,.18,-.30),(.10,.30,.22),'wood',.01); I.box((-.98,.18,-.17),(.11,.20,.03),'PLAIN_5a3a22_.7_0',.008)
for s in(-1,1):
    n=Part('DECAL_COOT_'+('l' if s<0 else 'r')); a0,a1=(.62,.98)
    with n.look(lambda c:(c[0]*5,c[1],c[2]*5)): n.grid(lambda u,v:((1.272+.0)*math.cos(a0+(a1-a0)*v)*s,-.72+((u-.5)*1.15)*(-s),1.272*math.sin(a0+(a1-a0)*v)),12,6,'DECAL_COOT',uvfn=lambda u,v:(u,v))
empty('P_eye',(0,.52,.30)); empty('P_tool',(0,1.6,1.67)); empty('P_bill',(0,2.55,-1.25)); empty('P_claw',(.62,2.8,-1.10)); empty('P_bub_l',(-1.36,-2.2,-.4)); empty('P_bub_r',(1.36,-2.2,-.4))
for q in PARTS:
    if len(q.bm.faces): q.build(34)
print('EXPORT parts',len(bpy.data.objects))
if arg('look'):
    S='/tmp/claude-0/s/694743953794/scratchpad/'
    for o in bpy.data.objects:
        if o.name.startswith('T_') and o.name!='T_flash' or o.name.startswith('U_'): o.hide_render=True
    render(S+'c1.jpg',(5.6,6.6,2.6),(0,.1,-.05),42,(960,600),24); render(S+'c2.jpg',(-6.2,-5.6,2.2),(0,-.5,-.1),42,(960,600),24)
    sys.exit()
bake_ao([o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith(('GLASS','DECAL','T_','U_'))],24,1.0); export('coot')
