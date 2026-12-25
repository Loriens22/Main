"""SWIFT: Nan's flyer. Doped canvas over ash ribs, sickle wings, a cream throat, a forked tail and feet too small to stand on: like the bird, it does not land. It hangs from a ring on its back. +Y ahead, Z up, metres; origin in the middle of the cabin."""
import sys,os; sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'),os.path.dirname(os.path.abspath(__file__))]
from craftlib import *
PARTS=[]; _i=Part.__init__
def _reg(s,name,*a,**k): _i(s,name,*a,**k); (PARTS.append(s) if name!='tmp' else None)
Part.__init__=_reg
reset(); SO='canvas#8a745b'; SD='canvas#5e4e40'; CR='canvas#e6dcc4'; WD='wood#b98a55'; DK='darkmetal'; ST='steel'; CP='PLAIN_b0713c_.32_1'; RD='paint#a8261c'; YE='paint#c08f22'; HU='hull#5a4d42'; WH='hull#e2dac6'
Y=[-3.55,-3.3,-2.9,-2.4,-1.8,-1.1,-.4,.4,1.0,1.42]; WDT=[.03,.15,.30,.48,.74,1.0,1.18,1.26,1.24,1.18]; UPP=[.03,.15,.28,.45,.72,1.02,1.22,1.27,1.23,1.17]; LOW=[.03,.12,.24,.42,.70,.98,1.16,1.24,1.22,1.17]
def body(a,y,o=0.): # a from the top, clockwise seen from behind; how far out the skin is
    w,h1,h2=(np.interp(y,Y,q) for q in(WDT,UPP,LOW)); s,c=math.sin(a),math.cos(a); h=h1 if c>0 else h2; e=2.25; r=(abs(s/ (w+o))**e+abs(c/(h+o))**e)**(-1/e); return(r*s,y,r*c)
H=Part('HULL'); N=56
def skin(n): return CR if n.z<-.30 and n.y>-.75 else SO
Yf=[-3.55+(4.97)*(i/40) for i in range(41)]
def hf(u,v): return body(2*pi*u,-3.55+4.97*v)
with H.look(lambda c:(c[0]*3,c[1],c[2]*3)): H.grid(hf,N,44,SO,closed_u=True,mfn=lambda u,v:CR if (.30<u<.70 and v>.52+.18*abs(u-.5)*5*0) else SO)
for y in(-3.0,-2.5,-2.0,-1.5,-1.0,-.5,0,.5,1.0): H.tube([body(2*pi*i/N,y,.004) for i in range(N)],.014,(SD if y<-.6 else HU),6,closed=True) # ribs under the cloth
for k in range(14): a=2*pi*(k+.5)/14; H.tube([body(a,y,.003) for y in(-3.3,-2.6,-1.9,-1.2,-.5,.2,.9,1.38)],.009,(CR if .30<(a/2/pi)<.70 and 0 else SD),5) # stringers
H.tube([body(2*pi*(.30+.40*i/40),1.0-1.95*math.sin(pi*i/40)**.8*.0-.0,.012) for i in range(41)],.008,SD,5) if False else None
# the join of throat and back, laced
for s in(-1,1): H.tube([body(s*2*pi*.30,y,.010) for y in [-1.0+.3*i for i in range(9)]],.012,'leather#5a3a24',6); [H.tube([body(s*2*pi*(.30-.008),y,.018),body(s*2*pi*(.30+.008),y+.05,.018)],.007,CR,5) for y in [-.95+.12*i for i in range(20)]]
# patches: somebody has been careful, and often
for a,y,w,h in((.8,-1.35,.34,.26),(-1.0,-2.1,.26,.22),(1.75,-.7,.30,.30),(-2.2,-1.6,.32,.22),(.25,-2.35,.22,.18)):
    with H.look(lambda c:(c[0]*3,c[1],c[2]*3)): H.grid(lambda u,v:body(a+(u-.5)*w/.9,y+(v-.5)*h,.010),5,5,CR if a>0 else 'canvas#8a5a3c')
    [H.tube([body(a+(p-.5)*w/.9,y+(q-.5)*h,.014),body(a+(p2-.5)*w/.9,y+(q2-.5)*h,.014)],.005,SD,4) for p,q,p2,q2 in((0,0,1,0),(1,0,1,1),(1,1,0,1),(0,1,0,0))]
# ---- collar of the glass nose, a small beak under it
H.lathe([(1.165,1.36),(1.30,1.38),(1.325,1.44),(1.325,1.56),(1.29,1.61),(1.17,1.62),(1.15,1.54),(1.15,1.36)],HU,N,'y',cap=False); [H.cyl((1.225*math.cos(a),1.625,1.225*math.sin(a)),.028,.04,CP,6,'y') for a in [2*pi*(i+.5)/28 for i in range(28)]]
H.lathe([(1.327,1.47),(1.340,1.48),(1.340,1.52),(1.327,1.53)],CP,N,'y',cap=False)
def beak(u,v): w=.30*(1-v)**.6+.012; h=.15*(1-v)**.75+.012; a=2*pi*u; return(w*math.cos(a),1.52+1.42*v,-1.10-.10*v*v+h*math.sin(a))
H.grid(beak,24,14,DK,closed_u=True); H.tube([(0,2.9,-1.20),(0,3.36,-1.21)],.012,CP,8); H.cyl((0,3.38,-1.21),.018,.05,RD,10,'y')
# ---- round dark eyes
GL=Part('GLASS_eyes')
for s in(-1,1):
    p=body(s*1.18,.55); n=V((p[0],0,p[2])).normalized(); ry=math.atan2(n.x,n.z)
    with H.at(p[0]-n.x*.03,.55,p[2]-n.z*.03,ry=ry): H.lathe([(.23,-.05),(.23,.05),(.25,.075),(.29,.075),(.31,.05),(.31,-.06)],DK,32,cap=False); H.lathe([(.315,-.02),(.36,.0),(.36,.022),(.315,.04)],CR,32,cap=False); [H.cyl((.27*math.cos(a),.27*math.sin(a),.08),.012,.016,CP,6) for a in [2*pi*i/14 for i in range(14)]]; H.lathe([(0,.0),(.23,.0)],'cabin#231f1c',28,cap=False)
    with GL.at(p[0]-n.x*.03,.55,p[2]-n.z*.03,ry=ry): GL.lathe([(0,.088),(.10,.082),(.18,.064),(.232,.036)],'GLASS_clear',28,cap=False)
# ---- wings: two pieces a side, so that they can bend in the wind
LE=lambda s:.98+.55*math.sin(pi*min(1,s*1.5))*.5-3.75*s**2.15
CH=lambda s:(1.72*(1-s**1.9)**.62+.03)
def foil(s,u,f,o=0.): # s along the span, u from front to back, f +1 above -1 below
    c=CH(s); t=.105*c*(2.75*math.sqrt(max(u,0))*(1-u)*(1-.18*u))*(1.25 if f>0 else .62); cam=.055*c*math.sin(pi*u**.8); return V((.98+4.75*s,LE(s)-c*u,.62+.30*s-.52*s*s+cam+f*(t+o)))
def wing(p,s,a,b,o0,nv):
    for f in(1,-1):
        with p.look(lambda c:(c[0],c[1],c[2]*60+(.62-o0.z)*0)): p.grid(lambda u,v,f=f:tuple((lambda q:(s*q.x,q.y,q.z))(foil(a+(b-a)*v,u*u*(3-2*u)*.5+u*.5,f)-V((s*o0.x*s,o0.y,o0.z)))),18,nv,SO if f>0 else 'canvas#8c7a64',mfn=(lambda u,v,f=f:SD if (a+(b-a)*v)>.80 else (SO if f>0 else 'canvas#ab987d')))
def rel(q,s,o0): return(s*(q.x-o0.x),q.y-o0.y,q.z-o0.z)
SPL=.50
for s in(-1,1):
    k='l' if s<0 else 'r'; o0=V((.98,.35,.62)); o1=foil(SPL,.35,0); W1=Part('A_wing_'+k,origin=(s*o0.x,o0.y,o0.z)); W2=Part('A_tip_'+k,origin=(s*o1.x,o1.y,o1.z))
    for p,a,b,o in((W1,0,SPL,o0),(W2,SPL,.985,o1)):
        for f in(1,-1):
            with p.look(lambda c,f=f:(c[0],c[1],200*f)): p.grid(lambda u,v,f=f:rel(foil(a+(b-a)*v,(u*u*.7+u*.3),f),s,o),18,14,SO,mfn=lambda u,v,f=f:(SD if a+(b-a)*v>.78 else SO if f>0 else 'canvas#b8a588'),flip=(s*f<0))
        for i in range(12):
            q=a+(b-a)*(i+.5)/12 # ribs show through
            for f in(1,-1): p.tube([rel(foil(q,u,f,.003),s,o) for u in(.02,.06,.13,.24,.38,.54,.70,.84,.95,.995)],.0085,SD if f>0 else 'canvas#7c6b56',5)
        p.tube([rel(foil(a+(b-a)*i/20,.004,0),s,o) for i in range(21)],.030,CP,8); p.tube([rel(foil(a+(b-a)*i/20,.992,0),s,o) for i in range(21)],.010,DK,5)
        for i in range(5 if p is W1 else 7): q=a+(b-a)*(i+.6)/(5 if p is W1 else 7); e=foil(q,.99,0); p.tube([rel(e,s,o),rel(e+V((0,-.16,-.02)),s,o)],.004,DK,4); p.tube([rel(e+V((0,-.16,-.02)),s,o),rel(e+V((.01,-.22,-.02)),s,o)],.009,ST,4) # wicks for the static
    # the wrist: gathered cloth that slides out of the inner wing as the tip goes down
    for f in(1,-1):
        with W2.look(lambda c:(c[0]*60,c[1],c[2]*60)): W2.grid(lambda u,v,f=f:(lambda q,a:(-s*abs(q.z-o1.z)*math.sin(a)*(1-.018*min(1,a*5)-.03*abs(math.sin(a*9))),q.y-o1.y,(q.z-o1.z)*math.cos(a)*(1-.018*min(1,a*5)-.03*abs(math.sin(a*9)))))(foil(SPL,.012+.976*(u*u*.7+u*.3),f),v*(1.35 if f>0 else .45)),20,28 if f>0 else 8,'canvas#b8a588' if f<0 else SO)
    W2.box(rel(foil(.965,.3,0),s,o1),(.05,.10,.04),'EMIT_ff2a1a_3' if s<0 else 'EMIT_1aff5a_3',.01,2)
    F=Part('A_flap_'+k,origin=(s*foil(.30,.80,0).x,foil(.30,.80,0).y,foil(.30,.80,0).z)); of=foil(.30,.80,0)
    for f in(1,-1):
        with F.look(lambda c,f=f:(c[0],c[1],200*f)): F.grid(lambda u,v,f=f:rel(foil(.14+.32*v,.80+.23*u,f,.014-.010*u) if u<.95 else foil(.14+.32*v,1.02,0),s,of),6,10,CR if f>0 else 'canvas#ab987d',flip=(s*f>0))
    # shoulder fairing, spar and bracing wire
    H.grid(lambda u,v:(s*(.82+.34*v),.98-1.72*u*(1-.02*v)+.02,.62+(.30*(1-v)**1.5+.055)*math.sin(pi*u**.75)*1.0-.02),16,6,SO,flip=(s<0)); H.tube([(s*.98,.45,.60),(s*1.4,.42,.66)],.06,WD,10)
    # the two bracing wires: one metre long each and standing up; src/deep/rigging.ts stretches them from the belly to wherever the wing is
    for i,(y,u) in enumerate(((.35,.22),(-.35,.62))): h_=body(s*2.0,y); e_=foil(.30,u,-1); BW=Part('A_wire_'+k+str(i),origin=tuple(h_)); BW.tube([(0,0,0),(0,0,1)],.011,ST,6); BW.lathe([(.0,-.02),(.034,-.012),(.034,.012),(.014,.03)],CP,12); print('  WIRE',k,i,[round(q,3) for q in(h_[0],h_[2],-h_[1],s*e_.x,e_.z,-e_.y)])
# ---- two shrouded fans that can turn to push down
for s in(-1,1):
    k='l' if s<0 else 'r'; c=(s*1.72,-1.15,-.18); D=Part('A_duct_'+k,origin=c); D.lathe([(.60,.30),(.64,.36),(.70,.345),(.73,.22),(.715,-.05),(.66,-.34),(.628,-.355),(.605,-.28),(.595,0),(.60,.30)],HU,44,'y',cap=False); D.lathe([(.700,.345),(.712,.335),(.722,.29),(.735,.22),(.74,.20),(.745,.12),(.735,.10)],CP,44,'y',cap=False); D.lathe([(0,-.42),(.05,-.40),(.10,-.28),(.13,-.12),(.13,.02)],HU,22,'y',cap=False)
    for a in [2*pi*i/7+.2 for i in range(7)]: D.box((.36*math.cos(a),-.18,.36*math.sin(a)),(.48,.16,.014),DK,.005,1,rot=(.18,-a,0))
    D.cyl((-s*.80,0,.0),.085,.22,CP,20,'x',bev=.015); H.tube([(s*.86,-1.15,-.18),(s*.55,-1.15,-.14)],.12,HU,18); H.box((s*.80,-1.15,-.18),(.10,.46,.34),HU,.06,3); D.tube([(-s*.72,.16,.12),(-s*.60,.30,.30),(-s*.2,.33,.60)],.013,CP,8,smoothn=4)
    R=Part('A_fan_'+k,origin=(c[0],c[1]+.10,c[2])); R.lathe([(0,.26),(.05,.245),(.10,.17),(.128,.06),(.13,-.05)],WH,22,'y',cap=False); R.torus((0,.12,0),.118,.006,RD,22,6,'y')
    for i in range(9):
        def bl(a,b,o=0): r=.12+.465*a; ch=.20*(1-.25*a); t=1.05-.55*a+.1; q=(b-.5)*ch; sk=.30*a*a; return(r*math.cos(sk+q/r*math.cos(t)),q*math.sin(t)+o*math.cos(t),r*math.sin(sk+q/r*math.cos(t)))
        with R.at(ry=2*pi*i/9): R.grid(lambda a,b:bl(a,b,.006),10,5,WD); R.grid(lambda a,b:bl(a,b,-.006),10,5,WD,flip=True); R.tube([bl(1,b/4) for b in range(5)],.007,CP,5)
# ---- the fork of the tail
def feather(s,u,v,f): # v along, u across
    y=-3.02-2.05*v; x=s*(.16+.92*v**1.35); w=(.62*(1-v)**.8+.02)*(.75+.25*math.sin(pi*min(1,v*1.3))); return V((x+s*(u-.35)*w*.95,y+ .34*(u-.35)*w*1.1,.30-.16*v+f*.028*(1-.7*v)*math.sin(pi*u)))
for s in(-1,1):
    k='l' if s<0 else 'r'; o=V((s*.18,-3.05,.30)); T=Part('A_tail_'+k,origin=tuple(o))
    for f in(1,-1):
        with T.look(lambda c,f=f:(c[0],c[1],200*f)): T.grid(lambda u,v,f=f:tuple(feather(s,u,v,f)-o),10,18,SO if f>0 else 'canvas#b8a588',mfn=lambda u,v,f=f:SD if v>.72 else SO if f>0 else 'canvas#b8a588',flip=(s*f>0))
    for u in(.0,1.): T.tube([tuple(feather(s,u,i/16,0)-o) for i in range(17)],.014,CP if u>.5 else DK,6)
    [T.tube([tuple(feather(s,j/6,v,1.15)-o) for j in range(7)],.007,SD,5) for v in(.12,.26,.40,.54,.68,.82)]
def fin(p,m): # low, set well back
    for f in(1,-1):
        with p.look(lambda c,f=f:(200*f,c[1],c[2])): p.grid(lambda u,v,f=f:(f*.035*(1-.6*v)*math.sin(pi*u**.7),-2.35-.62*v-(.92-.42*v)*u,np.interp(-2.35-.62*v-(.92-.42*v)*u,Y,UPP)*(1-v)+(.62+.62*v)*v+ .02),12,8,m,flip=(f<0))
fin(H,SO); RU=Part('A_rudder',origin=(0,-3.42,.80)); [RU.grid(lambda u,v,f=f:(f*.026*(1-u),.0-(.34-.10*v)*u-.12*v,-.34+.78*v),6,8,CR,flip=(f<0)) for f in(1,-1)]; RU.cyl((0,.0,.03),.016,.80,ST,8)
# ---- the ring it hangs by, and the mast beside it
H.box((0,-.42,1.27),(.36,.62,.14),HU,.05,3); [H.box((x,-.42,1.40),(.05,.30,.20),CP,.015,2) for x in(-.11,.11)]; HK=Part('A_hook',origin=(0,-.42,1.46)); HK.torus((0,0,.27),.23,.042,ST,34,12,'y'); HK.cyl((0,0,0),.035,.34,CP,16,'x',bev=.008); HK.box((0,0,.045),(.12,.10,.10),CP,.02,2)
H.tube([(.32,-.95,1.05),(.33,-1.0,1.55),(.34,-1.12,2.02)],.014,DK,8,smoothn=4); H.cyl((.34,-1.125,2.05),.035,.08,'EMIT_ff3a22_1.2',12,bev=.015); H.tube([(-.32,-.95,1.05),(-.32,-1.0,1.42)],.012,DK,6); [H.tube([(-.32,-1.0,1.42),(-.32+.11*math.cos(a),-1.0+.11*math.sin(a),1.42)],.006,ST,4) for a in(0,2.09,4.19)]; [H.lathe([(0,.03),(.024,.02),(.032,0),(.032,-.01)],RD,12,c=(-.32+.11*math.cos(a),-1.0+.11*math.sin(a),1.42),cap=False) for a in(0,2.09,4.19)]
HT=Part('A_hatch',origin=(0,-1.55,1.0)); HT.lathe([(0,.075),(.20,.062),(.36,.03),(.42,-.01),(.42,-.05)],HU,32,c=(0,.42,.05),cap=False); HT.torus((0,.42,.17),.13,.012,CP,24,8); H.lathe([(.43,.92),(.44,1.05),(.47,1.06),(.47,1.0)],HU,34,c=(0,-1.13,.0),cap=False)
# ---- very small feet, folded; they hold the sample basket when it is let down
for s in(-1,1):
    H.tube([(s*.22,-.35,-1.16),(s*.26,-.20,-1.34),(s*.27,.10,-1.40)],.028,DK,8,smoothn=4)
    for j,a in enumerate((-.35,0,.35)): H.tube([(s*.27,.10,-1.40),(s*.27+.16*math.sin(a),.10+.18*math.cos(a),-1.43),(s*.27+.20*math.sin(a),.10+.27*math.cos(a),-1.37)],.016,DK,7,smoothn=4); H.lathe([(0,.05),(.014,0),(.0,-.0)],ST,6,'y',(s*.27+.20*math.sin(a),.12+.27*math.cos(a),-1.37),cap=False)
# ---- lamps in the leading edge
for s in(-1,1):
    k='l' if s<0 else 'r'; L=(s*1.16,1.17,.50); H.lathe([(0,-.32),(.10,-.28),(.17,-.14),(.19,.06),(.205,.10),(.205,.15),(.18,.155),(.17,.12)],HU,26,'y',L,cap=False); H.lathe([(.205,.10),(.215,.105),(.215,.145),(.205,.15)],CP,26,'y',L,cap=False); H.lathe([(.17,.12),(.11,.03),(0,-.02)],'steel',26,'y',L,cap=False)
    E=Part('LAMP_'+k,origin=L); E.lathe([(0,.142),(.10,.138),(.168,.122)],'EMIT_fff0d6_6',26,'y',cap=False); empty('P_lamp_'+k,(L[0],L[1]+.2,L[2]))
B=Part('LAMP_bar'); H.box((0,1.50,1.43),(.54,.09,.09),HU,.02,2); [B.box((-.195+i*.13,1.548,1.43),(.10,.012,.058),'EMIT_e8f4ff_5',.004) for i in range(4)]
# ---- arm and basket, tool mount: the same as below, she had them sent up
A1=Part('A_arm1',origin=(.62,1.44,-1.08)); A1.cyl((0,0,0),.085,.16,YE,18,'x',bev=.02); A1.tube([(0,0,0),(0,.62,.16)],.048,YE,12); A1.tube([(.06,.06,-.02),(.055,.50,.09)],.022,ST,10); A1.cyl((0,.62,.16),.07,.15,YE,18,'x',bev=.02)
A2=Part('A_arm2',origin=(.62,2.06,-.92)); A2.tube([(0,0,0),(0,.52,-.16)],.040,YE,12); A2.tube([(-.05,.03,.02),(-.05,.40,-.10)],.018,ST,8); A2.cyl((0,.55,-.17),.055,.10,DK,16,'y',bev=.012)
for s,nm in((-1,'a'),(1,'b')): c=Part('A_claw_'+nm,origin=(.62+s*.03,2.66,-1.10)); c.tube([(0,0,0),(s*.075,.07,0),(s*.075,.16,0),(s*.012,.235,0)],.018,ST,8,smoothn=4); c.box((s*.012,.225,0),(.016,.05,.05),'rubber',.004)
H.box((.62,1.36,-1.02),(.16,.18,.20),HU,.03,2)
H.cyl((0,1.02,1.36),.13,.24,DK,20,bev=.02); TU=Part('A_turret',origin=(0,1.02,1.52)); TU.cyl((0,0,.02),.16,.07,HU,24,bev=.02); [TU.box((s*.11,0,.12),(.035,.16,.18),HU,.012,2) for s in(-1,1)]; [TU.cyl((s*.135,0,.15),.032,.03,CP,12,'x') for s in(-1,1)]
from heads import heads; heads(Part,(0,1.02,1.67),BK=HU,WH=WH)
# ---- hoops II..V against the squeeze, one set at a time
for i,(m,ys) in enumerate(((ST,(-1.25,.75)),(CP,(-1.65,-.72,.75)),(WH,(-1.9,-1.25,-.05,.75)),(RD,(-2.15,-1.4,-.72,.75)))):
    f=Part(f'U_frame{i+2}')
    for y in ys:
        for d,r in((-.055,.034),(0,.05+.008*i),(.055,.034)): f.tube([body(2*pi*j/N,y+d,.012+.010*i) for j in range(N)],r,m,8,closed=True)
        [f.box(body(2*pi*(j+.5)/10,y,.05+.018*i),(.06,.10,.06),DK,.01,1,rot=(0,2*pi*(j+.5)/10,0)) for j in range(10)]
# ---- glass nose
D=Part('GLASS_dome'); D.lathe([(1.15,1.54),(1.145,1.68),(1.10,1.94),(1.0,2.20),(.84,2.41),(.62,2.57),(.36,2.665),(0,2.70)],'GLASS_clear',56,'y',cap=False)
for a in(0,pi/3,2*pi/3): D.tube([(r*math.cos(a)*q,y,r*math.sin(a)*q) for q in(1,) for r,y in((1.15,1.56),(1.10,1.95),(.84,2.42),(.36,2.672),(-.36,2.672),(-.84,2.42),(-1.10,1.95),(-1.15,1.56))],.018,CP,7,smoothn=5)
# ---- cabin: ash ribs, canvas between them, wicker chairs, a slatted floor
I=Part('CABIN')
with I.look((0,0,0)): I.grid(lambda u,v:body(2*pi*u,-1.10+2.62*v,-.055),44,14,'canvas#c9b78f',closed_u=True,flip=True)
for y in(-.85,-.30,.25,.80,1.30): I.tube([body(2*pi*j/44,y,-.075) for j in range(44)],.024,WD,7,closed=True)
[I.tube([body(a,y,-.07) for y in(-1.05,-.4,.3,.9,1.5)],.014,WD,6) for a in [2*pi*(k+.5)/12 for k in range(12)]]
with I.look((0,3,0)): I.grid(lambda u,v:tuple(V(body(2*pi*u,-1.10,-.06))*v+V((0,-1.10,0))*(1-v)),44,3,'wood#8a6238',closed_u=True)
for k in range(9): I.box((-.72+k*.18,.10,-.80),(.15,2.5,.035),'planks#a87c4c',.008)
for x,y in((0,.28),(0,-.66)):
    with I.at(x,y,-.42):
        I.box((0,0,-.02),(.54,.50,.07),'wicker',.03,3); I.box((0,.0,.045),(.46,.44,.07),'quilt#8a3a2c',.03,3); I.grid(lambda u,v:((u-.5)*.58,-.25-.13*v-.10*(1-(2*u-1)**2)*0+.05*(2*u-1)**2,-.02+.80*v-.10*abs(2*u-1)**3*v),12,12,'wicker'); I.grid(lambda u,v:((u-.5)*.58,-.272-.13*v+.05*(2*u-1)**2,-.02+.80*v-.10*abs(2*u-1)**3*v),12,12,'wicker',flip=True); I.tube([((u-.5)*.58,-.26-.13*(1-.12*abs(2*u-1)**3)+.05*(2*u-1)**2,.78-.10*abs(2*u-1)**3) for u in [i/12 for i in range(13)]],.022,'wicker',8)
        for s in(-1,1): I.tube([(s*.29,-.24,.24),(s*.31,.05,.24),(s*.30,.24,.20),(s*.27,.25,.0)],.022,'wicker',8,smoothn=5); I.tube([(s*.25,.22,-.05),(s*.25,.24,-.38)],.018,WD,8); I.tube([(s*.25,-.22,-.05),(s*.25,-.24,-.38)],.018,WD,8)
        I.box((0,-.33,.46),(.34,.05,.24),'quilt#8a3a2c',.025,3,rot=(.14,0,0))
with I.at(0,1.10,-.52):
    I.box((0,.06,-.06),(1.26,.30,.28),'wood#7d5530',.03,3); I.box((0,-.06,.16),(1.34,.20,.26),'wood#8d6338',.03,3,rot=(-.62,0,0)); scr(I,(0,-.15,.20),.34,.25,'SCR_c_sonar',(pi/2-.62,0,0),m='brass'); scr(I,(-.44,-.15,.20),.24,.20,'SCR_c_dive',(pi/2-.62,0,0),m='brass'); scr(I,(.44,-.15,.20),.24,.20,'SCR_c_body',(pi/2-.62,0,0),m='brass')
    for i in range(12): I.cyl((-.60+i*.109,-.075,.302),.011,.03,('EMIT_ffb040_1.4' if i%4==1 else 'EMIT_60ff90_1' if i%5==0 else 'brass'),8,rot=(-.62,0,0))
for s in(-1,1): # sticks, brass pipes, two barometers and a curl of paper
    I.tube([(s*.52,.62,-.62),(s*.50,.66,-.30)],.022,'brass',10); g=Part('A_stick_'+('l' if s<0 else 'r'),origin=(s*.50,.66,-.30)); g.lathe([(0,.16),(.022,.155),(.028,.12),(.022,.06),(.026,.0),(.03,-.02)],'leather#5a3a24',14,cap=False); g.cyl((0,.02,.13),.010,.03,RD,8,'y')
    I.tube([(s*1.02,1.35,.30),(s*1.05,.6,.34),(s*1.0,-.8,.34)],.020,CP,10,smoothn=4); [I.cyl((s*1.045,y,.10),.085,.05,'brass',22,'x',bev=.01) for y in(.72,.98)]; [I.cyl((s*1.015,y,.10),.070,.012,'PLAIN_f0e8d2_.4_0',22,'x') for y in(.72,.98)]; [I.box((s*1.006,y+.02,.115),(.006,.055,.007),'PLAIN_201810_.5_0',.001,1,rot=(.6*s,0,0)) for y in(.72,.98)]
I.box((0,1.28,.92),(.9,.10,.08),WD,.02,2); [I.box((x,1.22,.915),(.05,.03,.03),'EMIT_ffcf90_2',.005) for x in(-.3,0,.3)]; I.cyl((-.62,.95,.62),.05,.20,'brass',16,'x',bev=.01); I.grid(lambda u,v:(-.70+.16*u,.95-.05*math.cos(v*4.4)*(1+.0)-.02*v,.62-.05*math.sin(v*4.4)-.17*v),3,14,'newsprint'); I.grid(lambda u,v:(-.70+.16*u,.949-.05*math.cos(v*4.4)-.02*v,.62-.05*math.sin(v*4.4)-.17*v),3,14,'newsprint',flip=True)
W=Part('A_charm',origin=(0,1.36,.86)); W.tube([(0,0,0),(0,0,-.13)],.0025,ST,4); [W.box((s*.0085,0,-.185),(.012,.012,.11),WD,.003,2,rot=(0,s*.05,0)) for s in(-1,1)]; W.torus((0,0,-.170),.013,.003,ST,12,5,'z'); W.torus((0,0,-.176),.013,.003,ST,12,5,'z') # a clothes-peg, the usual size
for s in(-1,1):
    n=Part('DECAL_SWIFT_'+('l' if s<0 else 'r')); a0,a1=(.92,1.22)
    with n.look(lambda c:(c[0]*5,c[1],c[2]*5)): n.grid(lambda u,v:body(s*(a1-(a1-a0)*v),-1.05+((u-.5)*1.10)*s,.030),14,6,'DECAL_SWIFT',uvfn=lambda u,v:(u,v))
empty('P_eye',(0,.52,.34)); empty('P_tool',(0,1.6,1.67)); empty('P_claw',(.62,2.8,-1.10)); empty('P_bub_l',(-1.72,-1.6,-.18)); empty('P_bub_r',(1.72,-1.6,-.18)); empty('P_tip_l',(-5.6,-2.5,.40)); empty('P_tip_r',(5.6,-2.5,.40)); empty('P_ring',(0,-.42,1.90))
for q in PARTS:
    if len(q.bm.faces): q.build(34)
orient_all(skip=('CABIN','GLASS_dome','GLASS_eyes','HULL'))
print('EXPORT parts',len(bpy.data.objects))
if arg('look'):
    S='/tmp/claude-0/s/694743953794/scratchpad/'
    for o in bpy.data.objects:
        if o.name.startswith('T_') and o.name!='T_flash' or o.name.startswith('U_') and o.name!='U_frame3': o.hide_render=True
    render(S+'c1.jpg',(7.6,9.2,3.4),(0,-.4,0),42,(960,600),20); render(S+'c2.jpg',(-8.2,-8.6,4.4),(0,-1.0,0),42,(960,600),20); render(S+'c3.jpg',(3.2,6.4,-3.0),(0,0,-.1),42,(960,600),20)
    from PIL import Image; a=[Image.open(S+f'c{i}.jpg') for i in(1,2,3)]; W_=Image.new('RGB',(960,1800)); [W_.paste(q,(0,i*600)) for i,q in enumerate(a)]; W_.save(S+'c.jpg',quality=88)
    sys.exit()
bake_ao([o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith(('GLASS','DECAL','T_','U_'))],24,1.0)
# cloth pulled over ribs is not dirty where the ribs are: the few points of the skin next to one go far too dark, so the outside is let off lightly
h_=bpy.data.objects['HULL'].data; cl_=h_.color_attributes[0].data; ok_={i for i,m in enumerate(h_.materials) if m.name.split('.')[0] in(SO,SD,CR)}
for q in h_.polygons:
    x,y,z=q.center; r=math.hypot(x,z)
    if q.material_index in ok_ and r>.05 and (q.normal.x*x+q.normal.z*z)/r>.25:
        for l in q.loop_indices: k=.60+.40*cl_[l].color[0]; cl_[l].color=(k,k,k,1)
# and the wrist was measured shut inside the wing, where it is always night
for s in(-1,1):
    m_=bpy.data.objects['A_tip_'+('l' if s<0 else 'r')].data; cl_=m_.color_attributes[0].data
    for q in m_.polygons:
        if q.center.x*s<-.004:
            for l in q.loop_indices: k=.62+.38*cl_[l].color[0]; cl_[l].color=(k,k,k,1)
export('swift')
