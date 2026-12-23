"""KESTREL shuttle. +Y forward, Z up, metres. Hull datum z=0; belly about -1; cabin floor z=-.75."""
from craftlib import *
reset()
SEC=loft([(-8.6,2.55,.95,.62,.62),(-8.1,2.75,1.12,.75,.62),(-6,2.95,1.42,.93,.62),(-3,2.75,1.66,1.0,.62),(0,2.4,1.78,1.0,.64),(2,2.14,1.80,.99,.68),(3.6,1.92,1.76,.96,.72),(4.8,1.70,1.52,.92,.76),(6.0,1.42,1.14,.84,.82),(7.2,1.08,.86,.72,.9),(8.0,.86,.72,.64,.96),(8.35,.76,.66,.6,1.0)])
NU,NV=88,104; Y0,Y1=-8.6,8.35
def ya(v): return Y0+(Y1-Y0)*v
WIN=[] # (y0,y1,a0,a1) degrees from +X, counter-clockwise seen from the tail
for a0,a1 in((49,88),(92,131)): WIN.append((4.55,6.15,a0,a1))
for a0,a1 in((20,45),(135,160)): WIN.append((3.55,5.35,a0,a1))
for y in(1.55,-.05,-1.65):
    for a0,a1 in((16,32),(148,164)): WIN.append((y,y+.72,a0,a1))
DOORY=(-3.55,-2.35)
def hole(u,v,pad=0):
    y=ya(v); a=u*360
    for y0,y1,a0,a1 in WIN:
        if y0-pad<y<y1+pad and a0-pad*20<a<a1+pad*20: return True
    return False
def dhole(u,v): y=ya(v); a=u*360; return DOORY[0]<y<DOORY[1] and (131<a<180 or 180<=a<206)
H=Part('HULL')
def mf(u,v):
    if hole(u,v) or dhole(u,v): return None
    a=u*360; y=ya(v)
    if hole(u,v,.13): return 'darkmetal'
    if 186<a<354: return 'tps#4a4743'
    if (a<7 or a>=354 or 173<a<=186): return 'hull#b9772f' if y>-6.4 else 'hull#4a4743'
    if y>7.55: return 'hull#4a4743'
    if y>4.2 and 44<a<136: return 'hull#3b3a37'
    if -7.2<y<-6.75: return 'hull#b9772f'
    return 'hull#d9d4c6'
H.grid(lambda u,v:pt(SEC,ya(v),u*2*pi),NU,NV,None,closed_u=True,flip=True,mfn=mf)
I=Part('CABIN')
IY0,IY1=-3.9,6.55
def yi(v): return IY0+(IY1-IY0)*v
def ins(u,v):
    y=yi(v); x,_,z=pt(SEC,y,u*2*pi,.17); return(x,y,max(-.77,min(z,1.42)))
def mi(u,v):
    y=yi(v); a=u*360; vv=(y-Y0)/(Y1-Y0)
    if hole(u,vv) or dhole(u,vv): return None
    if 195<a<345: return 'rubberfloor'
    if hole(u,vv,.13): return 'cabin#55534b'
    if y>4.4 and 40<a<140: return 'cabin#3e4240'
    k=int((a+360)//22.5)
    return 'quilt#c9c2ae' if (k%2==0 and y<3.2) else 'cabin#bdb7a3' if y<3.4 else 'cabin#8c9087'
I.grid(ins,NU,72,None,closed_u=True,flip=False,mfn=mi)
# window jambs + glass
def lin(y,a,o=.178): x,_,z=pt(SEC,y,a,o); return(x,y,max(-.763,min(z,1.412)))
def rim(p,y0,y1,a0,a1,w,q,m,to,bottom=True):
    """flat frame round an opening, lying on the skin q(y,a): covers the stepped edge of the cut-out"""
    d=w/1.75
    with p.look(to):
        for (ya0,ya1,b0,b1) in((y0-w,y1+w,a0-d,a0),(y0-w,y1+w,a1,a1+d))[0 if bottom else 0:2 if bottom else 1]+((y0-w,y0,a0,a1),(y1,y1+w,a0,a1)): p.grid(lambda u,v:q(ya0+(ya1-ya0)*v,b0+(b1-b0)*u),max(2,int((b1-b0)*12)),max(2,int((ya1-ya0)*7)),m,smooth=False)
IN_=lambda c:(0,c[1],.2); OUT_=lambda c:(c[0]*3,c[1],(c[2]-.1)*3)
def reveal(p,y0,y1,a0,a1,m,o0=-.006):
    """the four sides of an opening, from the hull to the lining"""
    c=pt(SEC,(y0+y1)/2,(a0+a1)/2,.1); L=lambda y,a,v:tuple(i+(j-i)*v for i,j in zip(pt(SEC,y,a,o0),lin(y,a,.19)))
    with p.look(c):
        for y in(y0,y1): p.grid(lambda u,v:L(y,a0+(a1-a0)*u,v),max(3,int((a1-a0)*12)),2,m,smooth=False)
        for a in(a0,a1): p.grid(lambda u,v:L(y0+(y1-y0)*u,a,v),max(3,int((y1-y0)*6)),2,m,smooth=False)
GL=Part('GLASS_dark_k'); 
def jamb(y0,y1,a0,a1):
    a0,a1=rad(a0),rad(a1); du=1/NU*2*pi; dv=(Y1-Y0)/NV
    # snap to grid lines actually cut
    us=[i for i in range(NU) if a0<(i+.5)*du<a1]; vs=[j for j in range(NV) if y0<ya((j+.5)/NV)<y1]; A0,A1=us[0]*du,(us[-1]+1)*du; B0,B1=ya(vs[0]/NV),ya((vs[-1]+1)/NV)
    H.grid(lambda u,v:pt(SEC,B0+(B1-B0)*v,A0+(A1-A0)*u,.05),max(3,len(us)),max(3,len(vs)),'GLASS_dark') if False else GL.grid(lambda u,v:pt(SEC,B0+(B1-B0)*v,A0+(A1-A0)*u,.06),max(3,len(us)),max(3,len(vs)),'GLASS_dark')
    n=max(3,len(us)); m=max(3,len(vs))
    reveal(I,B0,B1,A0,A1,'darkmetal'); rim(I,B0,B1,A0,A1,.15,lin,'cabin#55534b',IN_)
    H.tube([pt(SEC,B0+(B1-B0)*i/6,A0,-.01) for i in range(7)]+[pt(SEC,B1,A0+(A1-A0)*i/6,-.01) for i in range(1,7)]+[pt(SEC,B1-(B1-B0)*i/6,A1,-.01) for i in range(1,7)]+[pt(SEC,B0,A1-(A1-A0)*i/6,-.01) for i in range(1,6)],.028,'darkmetal',6,closed=True)
for w in WIN: jamb(*w)
# hoops between flight deck and cabin: they carry the joint of the two linings
for y,a0,a1 in((3.40,46,134),(4.40,51,129)):
    a0,a1=rad(a0),rad(a1); q=lambda u,o,dy:lin(y+dy,a0+(a1-a0)*u,.178+o)
    with I.look((0,y,.1)): I.grid(lambda u,v:q(u,.035,-.045+.09*v),24,2,'cabin#6f746a',smooth=False)
    for s in(-1,1):
        with I.look((0,y+s*2,1.2)): I.grid(lambda u,v:q(u,.035*v,s*.045),24,1,'cabin#6f746a',smooth=False)
    [I.cyl(q(.04+.92*k/7,.036,0),.009,.01,'darkmetal',8,'z') for k in range(8)]
# side doorway: frame, sill and a flange on both skins
DA=(rad(131.2),rad(205.6)); DY=(DOORY[0]+.012,DOORY[1]-.012); reveal(I,*DY,*DA,'darkmetal'); rim(I,*DY,*DA,.17,lin,'cabin#6f746a',IN_); rim(H,*DY,*DA,.17,lambda y,a:pt(SEC,y,a,-.005),'hull#4a4743',OUT_)
# aft face, main engines
def cap(p,ring,c,m,k=4,out=1,n=60):
    """closes the end of a tube at y=c[1]; out = +1 faces forward (+Y), -1 aft"""
    with p.look((c[0],c[1]+out*3,c[2])): at=lambda u,v:tuple(a+(b-a)*v for a,b in zip(c,ring(u%1.0))); ti=TILE.get(m.split('#')[0],1.); p.grid(at,n,k,m,smooth=False,closed_u=True,uvfn=lambda u,v:(at(u,v)[0]/ti,at(u,v)[2]/ti))
cap(H,lambda u:pt(SEC,Y0,u*2*pi),(0,Y0,.2),'darkmetal',out=-1)
E_=Part('ENG')
for x in(-1.25,1.25): bell(E_,(x,Y0+.1,.12),.72,1.35)
E_.box((0,Y0-.05,.12),(.7,.3,.9),'hull#4a4743',.05,3); [E_.cyl((sx*2.25,Y0-.06,.25),.12,.2,'darkmetal',16,'y') for sx in(-1,1)]
# stub wings with tilting nacelles
W=Part('WING')
def foil(u): # closed airfoil loop, u 0..1 ; returns chord frac, thickness
    a=u*2*pi; c=.5+.5*math.cos(a); t=.10*math.copysign(abs(math.sin(a))**.8,math.sin(a))*(1-(1-c)**6)*(c**.5*1.35 if c<.6 else 1.05*(1-(c-.6)/.4*.75)); return c,t
for s in(-1,1):
    def wg(u,v,s=s):
        c,t=foil(u); ch=3.0-.4*v; le=.9-1.4*v; y=le-ch*(1-c); h=t*ch*(.84-.06*v); x0=pt(SEC,y,max(-.6,min(.6,h*.6)))[0]-.07; return(s*(x0+(4.60-x0)*v),y,.05+v*-.12+h)
    W.grid(wg,44,14,None,closed_u=True,flip=s>0,mfn=lambda u,v:'hull#b9772f' if (u<.055 or u>.945) else ('tps#4a4743' if u>.5 else ('hull#3b3a37' if v>.86 else 'hull#d9d4c6')))
    # canted fins
    def fn(u,v,s=s):
        c,t=foil(u); ch=2.7-1.45*v; y=-5.2-1.75*v-ch*(1-c); h=v*2.75; n=t*ch*.55; ca,sa=math.cos(.62),math.sin(.62); return(s*(2.25+h*sa+n*ca),y,1.0+h*ca-n*sa)
    W.grid(fn,36,14,None,closed_u=True,flip=s<0,mfn=lambda u,v:'hull#b9772f' if (u<.06 or u>.94 or .80<v<.88) else 'hull#d9d4c6')
    tip=fn(.25,1); W.grid(lambda u,v:tuple(np.array(fn(u*.5,1))*(1-v)+np.array(fn(1-u*.5,1))*v),18,1,'hull#4a4743',flip=s>0); nav(W,(tip[0],tip[1]-.1,tip[2]),'ff2a1a' if s<0 else '1aff5a',.05)
    W.box((s*2.42,-5.95,1.02),(.34,3.0,.2),'hull#4a4743',.06,3,rot=(0,s*.3,0))
N=[]
for s,n in((-1,'l'),(1,'r')):
    q=Part('A_nac_'+n,origin=(s*4.85,-1.7,-.04)); N.append(q); L=[(0,1.75),(.2,1.72),(.38,1.55),(.56,1.15),(.66,.5),(.68,-.2),(.62,-.95),(.5,-1.35)]
    q.lathe([(r,y) for r,y in L][::-1],'hull#d9d4c6',36,'y',cap=False); q.lathe([(.69,-.25),(.69,.1)],'hull#b9772f',36,'y',cap=False); q.lathe([(.60,1.02),(.58,1.18)],'darkmetal',36,'y',cap=False); [q.box((.45*math.cos(a),.98,.45*math.sin(a)),(.3,.5,.05),'darkmetal',.01,1,rot=(0,-a,0)) for a in[k*pi/4 for k in range(8)]]
    bell(q,(0,-1.2,0),.5,.85,ribs=4); q.lathe([(.5,-1.35),(.42,-1.33),(.2,-1.2)],'darkmetal',30,'y',cap=False); q.cyl((-s*.62,0,0),.3,.5,'darkmetal',24,'x',.03); q.box((s*.68,.1,0),(.05,1.4,.24),'hull#4a4743',.02,2); nav(q,(s*.71,.6,0),'ff2a1a' if s<0 else '1aff5a',.05); rcs(q,(0,.9,.52),(0,0,0),.8); rcs(q,(0,.9,-.52),(pi,0,0),.8)
# RCS, antennae, vents, greeblies on the hull
for x,a in((-1.0,2.15),(1.0,1.0)): c=pt(SEC,6.7,a); empty('P_rcs%d'%(x>0),(c[0],c[1],c[2]+.09)); rcs(H,(c[0],c[1],c[2]-.03),(0,(1 if x>0 else -1)*.75,0),.85)
for s in(-1,1): c=pt(SEC,-7.3,pi/2-s*.5); empty('P_rcs%d'%(2+(s>0)),(c[0],c[1],c[2]+.09)); rcs(H,(c[0],c[1],c[2]-.02),(0,s*.35,0),1.0)
with H.at(0,-1.0,1.78): H.lathe([(.05,0),(.05,.18),(.42,.24),(.44,.27)],'hull#cfcabb',28); H.lathe([(.43,.27),(.2,.34),(0,.36)],'hull#d9d4c6',28); 
for y in(-3.6,-4.5): H.box((0,y,1.62-.03*(y+3.6)*-1),(1.3,.62,.05),'grate',.01,2)
for s in(-1,1):
    for i in range(7): c=pt(SEC,-5.2-.22*i,pi/2-s*.95); H.box((c[0],c[1],c[2]),(.5,.05,.05),'darkmetal',.01,1,rot=(0,s*.7,0))
    H.box((s*1.62,2.6,1.48),(.5,1.4,.05),'hull#cfcabb',.02,2,rot=(0,s*.55,0)); handrail(H,pt(SEC,-1.9,pi/2-s*.62),pt(SEC,-4.0,pi/2-s*.62),(0,0,.09))
H.tube([(0,1.9,1.78),(0,1.75,2.3)],.012,'steel',6); H.tube([(.5,-7.9,1.05),(.55,-8.4,1.9)],.01,'steel',6); nav(H,(0,-2.2,1.80),'fff6e0',.06); [H.box((s*.5,6.55,-.62),(.16,.1,.12),'EMIT_fff0d0_5',.02,2) for s in(-1,1)]
for s in(-1,1): c=pt(SEC,2.75,0 if s>0 else pi,-.012); c2=pt(SEC,.15,0 if s>0 else pi,-.012); H.box(((c[0]+c2[0])/2+s*.012,(c[1]+c2[1])/2,-.02),(.008,2.5,.30),'DECAL_name',0,rot=(0,0,-math.atan2(c2[0]-c[0],c2[1]-c[1]) if False else math.atan2(-(c[0]-c2[0]),c[1]-c2[1])),uvr=(0,0,1,1),face='+x' if s>0 else '-x')
# nose: docking system behind a split cap
D=Part('DOCK'); dockring(D,(0,8.42,.03),(-pi/2,0,0),.56,False); SRG=softring('A_sring',(0,8.42,.03),(-pi/2,0,0)); D.lathe([(.525,8.28),(.62,8.36)],'darkmetal',36,'y',cap=False); D.lathe([(.60,8.34),(.80,8.30)],'darkmetal',30,'y',cap=False)
CAP=[]
for s,n in((1,'u'),(-1,'d')):
    q=Part('A_cap_'+n,origin=(0,8.3,s*.74)); CAP.append(q); f=lambda u,v,s=s:(.77*math.cos(u*pi)*math.cos(v*pi/2),.95*math.sin(v*pi/2),s*(.68*math.sin(u*pi)*math.cos(v*pi/2))-s*.74+.03); q.grid(f,22,9,'hull#4a4743' if s<0 else 'hull#d9d4c6',flip=s>0); q.grid(lambda u,v:tuple(np.array(f(u,v))*np.array([.95,.94,1])+np.array([0,0,-s*.02])),22,9,'darkmetal',flip=s<0); q.cyl((0,0,0),.05,.5,'steel',14,'x')
HA=Part('A_door_nose',origin=(-.50,7.55,.03)); HA.cyl((.5,0,0),.51,.09,'cabin#8c9087',30,'y',.015); HA.torus((.5,-.05,0),.42,.02,'steel',30,8,'y'); HG=hatchgear('nose','y',(.5,-.05,0),-1,.16,.44); HA.cyl((.5,-.02,.26),.09,.13,'GLASS_dark',16,'y')
# ---------------- interior ----------------
bore(I,'y',(0,.03),.52,6.42,8.30,lambda u,v:'cabin#c08a3a' if .55<v<.59 else 'cabin#bdb7a3',40,16)
for a in(pi/4,3*pi/4,5*pi/4,7*pi/4): [I.box((.508*math.cos(a),y,.03+.508*math.sin(a)),(.02,.05,.15),'EMIT_fff0d8_5',.004,2,rot=(0,-a,0)) for y in(6.95,8.05)]
cap(I,lambda u:ins(u,0),(0,IY0,.3),'cabin#8c9087',6,1)
with I.at(0,IY0,0): # aft bulkhead: frame, service hatch with its wheel, two air ducts, pipes
    I.tube([tuple(V(ins(i/40,0))*.985+V((0,-IY0*.985+.03,0))) for i in range(40)],.045,'cabin#6f746a',8,closed=True)
    I.box((-1.28,.03,.28),(.98,.05,1.5),'cabin#a7a18d',.03,3); I.box((-1.28,.06,.28),(.84,.03,1.36),'cabin#bdb7a3',.05,4); [I.cyl((-1.28+sx*.36,.085,.28+sz*.6),.022,.03,'steel',10,'y') for sx in(-1,1) for sz in(-1,1)]
    I.torus((-1.28,.12,.28),.14,.014,'PLAIN_a3180f_.4_0',26,8,'y'); I.cyl((-1.28,.09,.28),.035,.09,'steel',14,'y',.006); [I.tube([(-1.28,.12,.28),(-1.28+.14*math.cos(a),.12,.28+.14*math.sin(a))],.009,'PLAIN_a3180f_.4_0',6) for a in(.5,.5+2*pi/3,.5+4*pi/3)]
    for x in(1.78,-2.0): I.box((x,.05,1.02),(.34,.1,.34),'cabin#6f746a',.02,2); I.torus((x,.105,1.02),.135,.012,'darkmetal',24,6,'y'); I.cyl((x,.10,1.02),.13,.012,'PLAIN_0b0b0c_.8_0',22,'y')
    for x,r,m in((.02,.022,'paint#8f9a90'),(.09,.014,'PLAIN_b0713a_.32_1'),(.14,.014,'PLAIN_b0713a_.32_1')): I.tube([(x-.72,.06,-.7),(x-.72,.06,1.0),(x-.60,.06,1.24),(x+.7,.06,1.30)],r,m,8,smoothn=5)
FN=[]
for k,x in enumerate((1.78,-2.0)):
    q=Part(f'A_fan_{k}',origin=(x,IY0+.112,1.02)); FN.append(q); q.cyl((0,0,0),.03,.03,'darkmetal',12,'y'); [q.box((.07*math.cos(a),0,.07*math.sin(a)),(.10,.006,.045),'PLAIN_4a4d48_.5_0',.004,1,rot=(.55,-a,0)) for a in[j*2*pi/7 for j in range(7)]]
I.grid(lambda u,v:(lambda A,B:(A[0]*(1-v)+B[0]*v,IY1,A[1]*(1-v)+B[1]*v))((lambda q:(q[0],q[2]))(ins(u,1)),(.52*math.cos(u*2*pi),.03+.52*math.sin(u*2*pi))),60,3,'cabin#55534b',closed_u=True,flip=False)
F=Part('F_k'); CT=controls(F,-.92,3.05,-.77)+flightstrip(F,(-1.31,3.54,.02),(-.66,0,.44),(-1.52,3.64,-.262),'SCR_k_fs')
for s,sc in((-1,('SCR_k_pfd','SCR_k_nav')),(1,('SCR_k_sys','SCR_k_dock'))):
    with F.at(s*.92,3.05,-.77): couch(F,stick=s>0)
    with F.at(s*.98,4.38,0): # dash
        F.box((0,.32,-.34),(.98,.7,.72),'cabin#55534b',.05,3,col=True); F.box((0,.20,.16),(1.0,.55,.34),'cabin#4b4c47',.06,4); F.box((0,.1,.36),(1.02,.6,.04),'canvas#2d2c29',.02,3)
        scr(F,(-.24,-.09,.15),.42,.30,sc[0],(-.18,0,0)); scr(F,(.24,-.09,.15),.42,.30,sc[1],(-.18,0,0)); atlas(F,(0,-.14,-.11),(.92,.03,.17),1,2,'-y',(-.35,0,0),(.25,.05)); atlas(F,(0,-.02,-.27),(.88,.02,.16),0,1,'-y',(-.1,0,0),(.25,.05))
    with F.at(s*1.53,3.35,-.28,ry=-s*.18): F.box((0,0,-.18),(.24,1.5,.4),'cabin#55534b',.03,2); atlas(F,(-s*.0,.1,.03),(.22,1.1,.02),2,0,'+z',(0,0,0),(.05,.25))
    # cabin seats, lockers
    for k,y in enumerate((1.15,-.55)):
        with F.at(s*.98,y,-.77): couch(F,'ribfab#4a4f49',stick=False)
    with F.at(s*1.55,-1.75 if s>0 else 2.2,.0): F.box((0,0,-.1),(.5,1.5 if s>0 else .4,1.3),'cabin#a7a18d',.03,3,col=True); [F.box((-s*.26,-.5+.5*i if s>0 else 0,-.1),(.02,.44 if s>0 else .34,1.18),'cabin#bdb7a3',.012,2) for i in range(3 if s>0 else 1)]
with F.at(0,3.6,1.34,rx=.12): F.box((0,0,.02),(.95,1.0,.07),'cabin#4b4c47',.03,2); atlas(F,(0,0,-.022),(.88,.92,.02),3,3,'-z'); 
with F.at(0,4.66,.62): scr(F,(0,.02,.0),.34,.16,'SCR_k_clock',(-.1,0,0)); 
F.box((0,4.9,.88),(.12,.6,.10),'cabin#4b4c47',.03,2,rot=(.5,0,0))
for y in(2.4,.3,-1.9): F.box((0,y,1.405),(.2,1.2,.03),'cabin#d8d4c4',.01,2); F.box((0,y,1.386),(.13,1.1,.012),'EMIT_fff0d8_6')
for s in(-1,1): handrail(F,(s*.32,2.6,1.40),(s*.32,-3.2,1.40),(0,0,-.09)); handrail(F,(s*.42,4.55,.55),(s*.42,4.2,.62),(0,0,-.1)) if False else None; F.tube([(s*1.9,2.5,.95),(s*2.0,0,.98)]+([(2.05,-3.4,.95)] if s>0 else [(-2.02,-1.95,.96),(-2.10,-2.06,.96)]),.03,'paint#8f9a90',8)
with F.at(0,-3.86,0): # aft bulkhead: galley, comm rack, extinguisher
    [atlas(F,(-1.25+.5*i,.03,.35),(.47,.05,.75),i,1,'+y',(0,0,0),(.25,.25)) for i in(0,1)]; F.box((0,.1,-.35),(1.6,.22,.75),'cabin#a7a18d',.03,3); F.box((.85,.05,.3),(.9,.06,1.2),'quilt#c9c2ae',.03,3)
with F.at(1.55,-3.45,-.7): extinguisher(F)
for y in(4.0,2.0,.0,-2.0): F.box((0,y,-.765),(.55,1.2,.012),'grate',.004)
# side hatch, fold-down steps
DR=Part('A_door_side',origin=(-2.0,DOORY[0]+.02,0)); 
def dsk(u,v,o): y=DOORY[0]+.015+(DOORY[1]-DOORY[0]-.03)*v; a=rad(131.3+(205.5-131.3)*u); q=pt(SEC,y,a,o); return(q[0]+2.0,q[1]-DOORY[0]-.02,q[2])
DR.grid(lambda u,v:dsk(u,v,.0),18,10,'hull#d9d4c6',flip=True); DR.grid(lambda u,v:dsk(u,v,.15),18,10,'cabin#bdb7a3',flip=False)
for v in(0,1): DR.grid(lambda u,w:dsk(u,v,.15*w),18,1,'darkmetal',flip=v==1)
for u in(0,1): DR.grid(lambda v,w:dsk(u,v,.15*w),10,1,'darkmetal',flip=u==0)
DR.box((-.32,.6,.1),(.06,.3,.05),'paint#a3180f',.012,2); 
ST_=Part('A_steps',origin=(-2.12,-2.95,-.80)); [ST_.box((-.28-.30*i,0,-.12-.29*i),(.26,1.0,.035),'grate',.006) for i in range(5)]; [ST_.box((-.86,s*.5,-.70),(.05,.04,1.95),'paint#c7a02c',.008,1,rot=(0,.80,0)) for s in(-1,1)]; ST_.colbox((-.82,0,-.72),(1.9,1.0,.06),rot=(0,-.77,0))
# gear
GR=[]
for n,x,y in(('n',0,5.5),('l',-1.75,-4.4),('r',1.75,-4.4)):
    g=Part('A_gear_'+n,origin=(x,y,-.72)); GR.append(g); g.cyl((0,0,-.55),.10,1.1,'steel',16,bev=.01); g.cyl((0,0,-1.15),.065,.6,'PLAIN_d8d6cf_.15_1',14); g.tube([(0,-.75,-.05),(0,-.05,-.85)],.04,'steel',8); g.cyl((0,0,-1.5),.05,.62,'darkmetal',12,'x'); 
    for s in(-1,1): g.lathe([(.10,-.11),(.24,-.11),(.32,-.06),(.32,.06),(.24,.11),(.10,.11)],'rubber',26,'x',c=(s*.24,0,-1.5)); g.cyl((s*.24,0,-1.5),.16,.24,'steel',18,'x',.02)
    g.box((0,.12,-.6),(.5 if n!='n' else .4,.03,1.0),'tps#4a4743',.01,1)
# collisions: cabin box shell for walking / floating, outer hull for walkers outside
I.colbox((0,1.2,-.87),(4.4,10.6,.2)); I.colbox((0,1.2,1.52),(4.4,10.6,.2)); I.colbox((0,-4.0,.3),(4.6,.2,2.4)); I.colbox((2.12,-.6,.3),(.3,8,2.4)); I.colbox((-2.12,1.4,.3),(.3,7.5,2.4)); I.colbox((-2.12,-3.75,.3),(.3,.4,2.4))
for s in(-1,1): I.colbox((s*1.72,4.4,.3),(.3,3.2,2.4),rot=(0,0,s*.17)); I.colbox((s*1.0,6.62,.3),(.98,.2,2.4)); I.colbox((s*.60,7.5,.03),(.14,1.9,1.3))
I.colbox((0,6.62,-.75),(1.2,.2,.6)); I.colbox((0,6.62,1.05),(1.2,.2,.8)); I.colbox((0,7.5,-.58),(1.1,1.9,.14)); I.colbox((0,7.5,.64),(1.1,1.9,.14))
I.colbox((0,5.55,-.45),(1.0,1.8,.12),rot=(.12,0,0))
for n,l in dict(pilot=(-.92,2.96,.40),copilot=(.92,2.96,.40),pax0=(-.98,1.06,.40),pax1=(.98,1.06,.40),pax2=(-.98,-.64,.40),pax3=(.98,-.64,.40),cabin=(0,-1.4,-.76),door=(-3.0,-2.95,-2.2),side=(-1.4,-2.95,-.76),dock=(0,8.45,.03),dockcam=(0,8.3,.03),main_l=(-1.25,-9.8,.12),main_r=(1.25,-9.8,.12),nose=(0,7.0,.03),lampL=(-.5,6.6,-.62),lampR=(.5,6.6,-.62)).items(): empty('P_'+n,l)
EXT=[H.build(),W.build(),E_.build(),D.build()]+[q.build() for q in CAP+N+GR]+[DR.build(),ST_.build(),HA.build()]+[q.build() for q in FN]; gl=GL.build(); IN=[I.build(),F.build()]+[q.build() for q in CT]
HN=bpy.data.objects['A_door_nose']; EXT.append(SRG.build())
for q in HG: q.parent=HN; EXT.append(q.build()); EXT[-1]['ax']='y'
bpy.data.objects['A_door_nose']['door']=-1.9; bpy.data.objects['A_door_side']['door']=1.9
build_cols()
for o in bpy.data.objects:
    if o.name.startswith('COL'): o.hide_render=True
gl.hide_render=True
if arg('ao'): bake_ao(EXT,14,1.3)
if arg('bake'):
    for y in(6.95,8.05): light((0,y,.03),2.5,(1,.93,.82),.2,'POINT')
    for s in(-1,1): light((s*.9,3.2,1.3),15,(1,.93,.82),.4,'AREA'); 
    for y in(2.4,.3,-1.9): light((0,y,1.33),34,(1,.93,.80),.2,'AREA',(0,0,0),1.2)
    light((0,5.3,1.0),7,(1,.93,.82),.3,'POINT'); [light((s*.75,4.3,-.45),2.5,(1,.90,.76),.15,'POINT') for s in(-1,1)]
    bake_lit([],IN,'k',64,(('day',1.0,False),('lamp',0.0,True)),vsamples=64,world=(1,1,1))
if arg('shot'):
    for i,(c,l,le) in enumerate([((11,14,4.2),(0,-.6,.1),34),((-12,-13,4.0),(0,-1.2,.2),34),((0,.4,.75),(0,5.2,.25),17)]):
        if arg('s%d'%i): render(SCR+f'/k{i}.jpg',c,l,le,(720,405),20,sky_e=.9 if i<2 else 1.5,expo=0 if i<2 else .8)
export('kestrel')
