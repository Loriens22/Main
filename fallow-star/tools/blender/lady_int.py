# LADYBIRD inside; runs inside ladybird.py. R_pod carries the light map, F_pod its light in the corners
import solkit as K, solthings as TH_
from craftlib import couch,controls,bore,scr
from solkit import WH,WG,BG,CH,CK,PAD,PAD2,FL,ORG,TEAL,YEL,REDP,LA,LB,alight,wl
RI=1.265; R=Part('R_pod'); F=Part('F_pod'); IN=[]; XP0,XP1=-1.80,-1.70                       # partition between lock and cockpit
def cab(x,y,z):
    c=np.maximum(L2(y,z)-RI,np.abs(x)-3.115); f=np.maximum(smax(L2(x,z)-1.335,y-1.60,.02),-y); h=rbox(x,y+.12,z-1.00,1.16,.74,.46,.18); b=smax(np.maximum(L2(x,z-.10)-.72,y),-y-1.48,.04); return smin(smin(smin(c,f,.10),h,.10),b,.10)
wallf=lambda x,y,z:-cab(x,y,z)
SI=lambda P0,ux,uy=(0,0,1):sticker(wallf,P0,ux,uy)
def CI(x0,a0):
    """on the round wall seen from inside: s to the right, t up, h into the room"""
    sd=1 if cos(a0)>=0 else -1; return lambda s,t,h:(x0+s*sd,(RI-h)*cos(a0+sd*t/RI),(RI-h)*sin(a0+sd*t/RI))
# ---------------------------------------------------------------- skin of the room
Vc,Fc=mesh(cab,(-3.2,-1.6,-1.4),(3.2,1.7,1.6),.052,.62)
for g in(lambda x,y,z:z-Z0+.004,lambda x,y,z:1.545-y,lambda x,y,z:3.095-np.abs(x),door_,port_): Vc,Fc,_=cut(Vc,Fc,g)
sh=lay('F_podskin',[(Vc,Fc,'satin#dadcd9',cab,-1)],cab); IN.append(sh); print('line skin',len(Fc),flush=True)
fl_=lambda x,y:cab(x,y,np.full_like(x,Z0))
def plane(axis,at,lo,hi,step,keep,m,up):
    """flat piece of a cross section: axis 'x' or 'z', cut by the fields in keep (kept where > 0)"""
    a=np.arange(lo[0],hi[0]+step,step); b=np.arange(lo[1],hi[1]+step,step); A,B=np.meshgrid(a,b,indexing='ij'); n=len(b); C=np.full(A.size,at,float); P=np.stack([C,A.ravel(),B.ravel()] if axis=='x' else [A.ravel(),B.ravel(),C],1); Q=[]
    for i in range(len(a)-1):
        for j in range(n-1): k=i*n+j; Q+=[(k,k+n,k+n+1),(k,k+n+1,k+1)]
    Q=np.array(Q)
    for g in keep: P,Q,_=cut(P,Q,g)
    ax=dict(x=0,z=2)[axis]; h=lambda x,y,z:(x,y,z)[ax]*1.; return(P,Q,m,h,1 if up else -1)
inn=lambda x,y,z:.006-cab(x,y,z)
R0=lay('R_podfloor',[plane('z',Z0,(-3.12,-1.0),(3.12,1.62),.24,[inn],FL,True)],None); IN_R=[R0]
# lanes of tread, guide lights along the foot of the wall
F.box((-.0,-.30,Z0+.004),(3.3,.42,.010),'tread#aab2ba',.002,1); F.box((-2.40,0,Z0+.004),(1.05,.62,.010),'tread#aab2ba',.002,1); F.box((2.35,0,Z0+.004),(1.35,.62,.010),'tread#aab2ba',.002,1)
def fy(x,s): # where the floor meets the wall
    q=np.linspace(0,1.7,200)*s; v=fl_(np.full(200,x),q); i=int(np.argmax(v>0)); return float(q[max(0,i-1)])
for s in(-1,1):
    for x0,x1 in((-3.02,-1.86),(-1.64,-.80),(.80,3.02)):
        n=max(2,int((x1-x0)/.2)); 
        if s>0 and x0<-2: x0,n=-2.14,2
        F.tube([(x0+(x1-x0)*i/n,fy(x0+(x1-x0)*i/n,s)-s*.018,Z0+.030) for i in range(n+1)],.010,LB,6); F.tube([(x0+(x1-x0)*i/n,fy(x0+(x1-x0)*i/n,s)-s*.006,Z0+.012) for i in range(n+1)],.020,CH,6)
alight((-2.4,-.42,Z0+.05),.9,1.0,.05,(pi,0,0),K.GCOL,'B'); alight((-1.2,-.50,Z0+.05),.9,.8,.05,(pi,0,0),K.GCOL,'B'); alight((2.3,-.45,Z0+.05),1.1,1.3,.05,(pi,0,0),K.GCOL,'B'); alight((2.3,.45,Z0+.05),1.1,1.3,.05,(pi,0,0),K.GCOL,'B'); alight((0,1.0,Z0+.05),.8,.9,.05,(pi,0,0),K.GCOL,'B')
# ---------------------------------------------------------------- frames, end rings
def hoop(x,w=.075,d=.055,m=ORG,a0=-60.4,a1=240.4,n=64,r=RI): # flat bar bent round the wall, from floor to floor
    pr=[(-w/2,-.004),(-w/2,d-.010),(-w/2+.010,d),(w/2-.010,d),(w/2,d-.010),(w/2,-.004)]; F.grid(lambda u,v:(lambda q,a:(x+q[0],(r-q[1])*cos(a),(r-q[1])*sin(a)))(pr[int(round(v*5))],rad(a0+(a1-a0)*u)),n,5,m); F.grid(lambda u,v:(lambda a:(x+(v-.5)*w*.34,(r-d-.0015)*cos(a),(r-d-.0015)*sin(a)))(rad(a0+(a1-a0)*u)),n,1,CK)
    k=int((a1-a0)/22); [F.cyl((x+s*w*.31,(r-d-.002)*cos(rad(a0+(a1-a0)*(i+.5)/k)),(r-d-.002)*sin(rad(a0+(a1-a0)*(i+.5)/k))),.007,.006,'steel',6,rot=(rad(a0+(a1-a0)*(i+.5)/k-90),0,0)) for i in range(k) for s in(-1,1)]
hoop(1.58); hoop(-1.66,.06,.05,WG); hoop(-2.10,.055,.045,ORG,60,240.4); hoop(2.20,.055,.045,ORG,72,240.4); hoop(2.20,.055,.045,ORG,-60.4,-4)
for sd in(-1,1): F.grid(lambda u,v:(lambda q,a:(sd*q[1],q[0]*cos(a),q[0]*sin(a)))([(1.268,3.06),(1.250,3.075),(1.215,3.085),(1.196,3.10),(1.196,3.20)][int(round(v*4))],rad(-61+302*u)),80,4,CH)
Fw=lambda a,b,h:(a,1.548-h,b); ring(F,Fw,[(1.345,.05),(1.325,.055),(1.30,.045),(1.290,.02),(1.290,-.03)],CH,96); ring(F,Fw,[(1.322,.058),(1.300,.050)],LB,60,rad(200),rad(340))
# ---------------------------------------------------------------- partition with its door
DY0,DY1,DR_=-.62,.14,.36; DYc,DZc=(DY0+DY1)/2,(Z0+.86)/2; dw=lambda x,y,z:rrect2(y-DYc,z-DZc,(DY1-DY0)/2,(.86-Z0)/2,DR_)
for x,up in((XP0,False),(XP1,True)): IN_R.append(lay('R_podpart'+'ab'[up],[plane('x',x,(-1.32,Z0),(1.32,1.32),.22,[inn,lambda x_,y,z:dw(x_,y,z)-.004],'satin#dadcd9' if up else 'satin#c9cdce',up)],None))
PO=dense(rrect(DY1-DY0,.86-Z0,DR_,7),.16); nP=len(PO); F.grid(lambda u,v:(XP0-.012+(XP1-XP0+.024)*v,DYc+PO[int(round(u*nP))%nP][0],DZc+PO[int(round(u*nP))%nP][1]),nP,2,CK,closed_u=True)
for x,s in((XP0,-1),(XP1,1)): pr=[(.0,.0),(.0,.016),(.012,.026),(.050,.026),(.062,.016),(.062,.0)]; F.grid(lambda u,v:(lambda q,e:(x+s*e[1],DYc+q[0]*(1+e[0]/hypot(*q)),DZc+q[1]*(1+e[0]/hypot(*q))))(PO[int(round(u*nP))%nP],pr[int(round(v*5))]),nP,5,ORG,closed_u=True); F.tube([(x+s*.020,DYc+a*.985,max(Z0+.004,DZc+b*.994)) for a,b in PO],.008,BLK,6,closed=True)
LFo=(-1.75,DYc,0.); LF=Part('A_door_in',origin=LFo); MVX_=[LF]; Pf=dense(rrect(DY1-DY0+.05,.86-Z0+.02,DR_+.02,7),.16)
def lf(sd):
    n=len(Pf); rows=[(k/5,.0,.026) for k in range(5)]+[(1.,-.010,.026),(1.,0,.016),(1.,0,0.)]; LF.grid(lambda u,v:(lambda q,e:(sd*e[2],q[0]*max(.001,e[0]+e[1]/hypot(*q)),DZc+q[1]*max(.001,e[0]+e[1]/hypot(*q))))(Pf[int(round(u*n))%n],rows[int(round(v*7))]),n,7,WG,closed_u=True)
    LF.lathe([(.150,.0),(.150,.012),(.135,.020),(.122,.014),(.122,-.004)],CH,32,c=(sd*.024,0,.46),rot=(0,sd*pi/2,0),cap=False); LF.lathe([(0,.006),(.122,.006)],'GLASS_dark_i',32,c=(sd*.024,0,.46),rot=(0,sd*pi/2,0)); [LF.cyl((sd*.036,.137*cos(a),.46+.137*sin(a)),.007,.006,'steel',6,'x') for a in [2*pi*i/8+.2 for i in range(8)]]
    LF.box((sd*.033,0,-.12),(.014,.30,.42),WH,.006,2); LF.tube([(sd*.036,-.20,-.02),(sd*.075,-.20,.0),(sd*.075,-.20,.22),(sd*.036,-.20,.24)],.011,YEL,8,smoothn=2); LF.box((sd*.0405,0,.12),(.001,.24,.047),'DECAL_INNER HATCH~',0,uvr=(0,0,1,1) if sd>0 else (0,0,1,1),face='+x' if sd>0 else '-x'); [LF.box((sd*.030,0,-.62-.06*i),(.006,.44,.018),BG,.002,1) for i in range(3)]
lf(1); lf(-1)
for x,s,f in((XP0-.014,-1,'-x'),(XP1+.014,1,'+x')): # control plate of the inner hatch on either side
    F.box((x,.40 if s<0 else -.86,.18),(.03,.20,.30),CH,.008,2); F.box((x+s*.0165,.40 if s<0 else -.86,.24),(.002,.16,.12),'SCR_pod_lock',0,uvr=(0,0,1,1),face=f); q=empty('S_pod_'+('ina','inb')[s>0],(x+s*.03,.40 if s<0 else -.86,.10)); F.cyl((x+s*.020,.40 if s<0 else -.86,.10),.024,.014,'EMIT_7fe0a0_1.5',18,'x',.004); F.torus((x+s*.016,.40 if s<0 else -.86,.10),.029,.005,'steel',20,6,'x')
# ---------------------------------------------------------------- lights
def tubeL(x0,x1,a,w=.10): # lamp along the vault
    S=CI((x0+x1)/2,rad(a)); l=x1-x0; patch(F,S,rrect(l,w+.05,.03,3),CH,.030,.012,1); patch(F,S,rrect(l-.05,w,.03,3),LA,.036,.004,1)
tubeL(-2.98,-2.18,90); tubeL(-2.02,-1.88,90,.10); tubeL(1.68,2.10,90); tubeL(2.30,3.0,90)
alight((-2.42,0,1.20),11,1.1,.12); alight((2.36,0,1.20),14,1.3,.12)
F.box((0,-.10,1.432),(1.42,.70,.03),CH,.012,2); [F.box((sx*.36,-.10,1.414),(.64,.60,.012),LA,.004,1) for sx in(-1,1)]; [F.box((sx*.36,-.10,1.405),(.010,.60,.012),CH,.002,1) for sx in(-1,1)]; alight((0,-.10,1.39),20,1.3,.55)
for s in(-1,1): F.tube([(1.24*cos(a),1.10,1.24*sin(a)) for a in [rad(90+s*(14+i*7)) for i in range(8)]],.013,LA,8); F.tube([(1.262*cos(a),1.10,1.262*sin(a)) for a in [rad(90+s*(12+i*7.6)) for i in range(8)]],.022,CH,8)
alight((-.75,1.10,.90),3.2,.5,.06,(0,-.7,0)); alight((.75,1.10,.90),3.2,.5,.06,(0,.7,0))
# ---------------------------------------------------------------- padding on the bare parts of the vault
def pad(S,w,l,m=PAD,d=.045,nu=8,nv=6):
    F.grid(lambda u,v:S((u-.5)*w,(v-.5)*l,-.004+d*(max(0,1-abs(2*u-1)**3.6)*max(0,1-abs(2*v-1)**3.6))**.5),nu,nv,m); [F.cyl(S(a*w*.46,b*l*.45,.006),.011,.010,'steel',7,rot=tuple((V(S(0,0,1))-V(S(0,0,0))).to_track_quat('Z','Y').to_euler())) for a in(-1,1) for b in(-1,1)]
D_=RI*pi/180
for x0,x1,A in((-3.0,-2.14,(60,120,142,164)),(1.64,2.16,(60,120,142,164,38,16)),(2.24,3.02,(112,134))):
    for a in A: pad(CI((x0+x1)/2,rad(a)),x1-x0-.03,20.6*D_,m=PAD if a%4 else 'cloth#d9dcdc')
for s in(-1,1): # the pillars between vault, window and hood
    pad(SI((s*1.47,.92,.50),(1,0,0),(0,-.5,.86)),.14,.44); pad(SI((s*1.47,1.12,-.28),(1,0,0)),.14,.60)
# service lines along the vault, held by clips
for a,q in((52,.016),(55.5,.011),(128,.016),(131.5,.011),(134,.008)):
    for x0,x1 in((-3.0,-1.86),(1.66,3.02)):
        P=[CI(x0+(x1-x0)*i/6,rad(a))(0,0,.052 if a in(52,128) else .044) for i in range(7)]; F.tube(P,q,{52:'PLAIN_c5763a_.4_0',55.5:'PLAIN_2f4a5c_.5_0',128:'PLAIN_a7b0b8_.35_0',131.5:'PLAIN_8a3a22_.5_0',134:'rubber'}[a],8)
    for x in(-2.7,-2.2,1.9,2.5,2.9): F.box(CI(x,rad(a))(0,0,.04),(.03,.045,.03),'darkmetal',.005,1,rot=(rad(a-90),0,0))
# grips
def grip(P,m=YEL,r=.014): F.tube(P,r,m,9,smoothn=3); [F.cyl(tuple(q),r*1.9,.012,'steel',12) for q in()]
for s in(-1,1): grip([(s*1.05,-.62,1.30),(s*1.02,-.58,1.20),(s*1.02,.30,1.20),(s*1.05,.34,1.30)]); grip([CI(s*2.62,rad(76 if s>0 else 104))(-.30,0,0),CI(s*2.62,rad(76 if s>0 else 104))(-.27,0,.07),CI(s*2.62,rad(76 if s>0 else 104))(.27,0,.07),CI(s*2.62,rad(76 if s>0 else 104))(.30,0,0)])
grip([(XP1+.012,.44,-.45),(XP1+.07,.44,-.42),(XP1+.07,.44,.18),(XP1+.012,.44,.21)]); grip([(XP0-.012,-.80,-.45),(XP0-.07,-.80,-.42),(XP0-.07,-.80,.18),(XP0-.012,-.80,.21)])
# ---------------------------------------------------------------- console with the touchscreen
TS=(0,1.205,-.475); TA=pi/4   # middle of the screen, how far it leans back
prof=[(1.56,Z0),(1.20,Z0),(1.20,Z0+.08),(1.27,Z0+.14),(1.27,-.86),(1.02,-.735),(.985,-.70),(.985,-.665),(1.012,-.655),(1.385,-.282),(1.41,-.275),(1.56,-.40)]
def slab(x0,x1,m,sk=0.):
    R.poly([(y,z) for y,z in prof],m,x1-x0,'x',.010); 
pl=R.poly(prof,WG,1.22,'x',.012); vs={v for f in pl for v in f.verts}; bmesh.ops.translate(R.bm,verts=list(vs),vec=V((-.61,0,0)))
for s in(-1,1): # wings lean towards the pilot
    q=R.poly([(1.56,-.74),(1.10,-.74),(1.03,-.69),(1.03,-.665),(1.38,-.315),(1.42,-.30),(1.56,-.42)],WG,.36,'x',.010); vs=list({v for f in q for v in f.verts}); bmesh.ops.translate(R.bm,verts=vs,vec=V((-.18,0,0))); bmesh.ops.rotate(R.bm,verts=vs,cent=V((-s*.18,1.10,0)),matrix=M.Rotation(s*.30,3,'Z')); bmesh.ops.translate(R.bm,verts=vs,vec=V((s*.80,-.0,0)))
with F.at(*TS,rx=TA): # frame of the screen: x right, y away and up along the glass, z out of it
    F.box((0,0,.004),(1.10,.50,.022),CK,.010,3); F.box((0,0,.0165),(1.02,.44,.003),'SCR_pod_main',0,uvr=(0,0,1,1),face='+z'); [F.cyl((a,b,.016),.006,.004,'steel',8) for a in(-.535,.535) for b in(-.235,.235)]
    F.box((0,-.292,.000),(1.10,.066,.018),CH,.006,2)
    for i in range(10): x=-.4725+.105*i; F.box((x,-.292,.014),(.092,.050,.018),'PLAIN_2a2e33_.55_0',.006,2); F.box((x,-.292,.0238),(.084,.042,.001),f'SCR_pod_k',0,uvr=(i/10,0,(i+1)/10,1),face='+z'); i<9 and F.box((x+.0525,-.292,.018),(.004,.056,.022),'steel',.001,1)
empty('P_podscreen',tuple(TS)); empty('S_pod_main',tuple(TS))
for s,n in((-1,'l'),(1,'r')):
    with F.at(s*.80,1.10,0,rz=s*.30):
        with F.at(-s*.0,.115,-.480,rx=TA): F.box((0,.02,.002),(.33,.27,.020),CK,.008,2); F.box((0,.02,.0135),(.29,.22,.003),'SCR_pod_'+n,0,uvr=(0,0,1,1),face='+z'); [F.cyl((-.10+.05*i,-.165,.006),.011,.018,[ORG,'steel',TEAL,'steel',YEL.replace('paint#','PLAIN_')+'_.5_0'][i],12) for i in range(5)]
# levers standing on the shelf: undercarriage to the left, abort under its bow to the right
GL_=Part('A_lever_gear',origin=(-.585,1.02,-.66)); IN.append(GL_); GL_.box((0,0,.05),(.010,.016,.10),'steel',.003,1); GL_.cyl((0,0,.115),.026,.020,'rubber',22,'x',.006); GL_.cyl((0,0,.115),.013,.024,'PLAIN_d9d5c8_.4_0',14,'x'); F.box((-.585,1.02,-.658),(.05,.10,.014),'PLAIN_16181b_.5_0',.003,1)
AB=Part('A_lever_abort',origin=(.585,1.02,-.66)); IN.append(AB); AB.box((0,0,.04),(.012,.016,.08),'steel',.003,1); AB.box((0,0,.095),(.050,.030,.034),REDP,.010,3); F.box((.585,1.02,-.658),(.06,.10,.014),YEL,.003,1); F.tube([(.555,.985,-.655),(.555,.965,-.56),(.615,.965,-.56),(.615,.985,-.655)],.005,YEL,7,smoothn=2)
R.box((0,1.30,Z0+.03),(1.0,.16,.06),CH,.01,1); [F.box((s*.16,1.18,Z0+.11),(.12,.20,.025),'rubber',.008,2,rot=(.5,0,0)) for s in(-1,1)]
# ---------------------------------------------------------------- seats
SH_,CU='satin#e4e5e1','cloth#46505a'
def seatback(): # what is behind a seat: orange bow, belt reel, net with papers, air hose
    with F.at(0,-.27,.42,rx=.22):
        F.tube([(a,-.112,.42+b) for a,b in dense(rrect(.50,.82,.10,4),.25)],.012,ORG,7,closed=True); F.box((0,-.125,.72),(.16,.04,.08),CK,.010,2); [F.box((s*.045,-.147,.72),(.035,.006,.05),'PLAIN_9c3a1c_.85_0',0) for s in(-1,1)]
        F.box((0,-.115,.30),(.36,.018,.24),'cloth#3a4149',.008,1); F.box((-.06,-.128,.35),(.16,.008,.20),'PLAIN_e6e3d8_.7_0',.002,1,rot=(0,.06,0)); F.box((.09,-.128,.34),(.11,.012,.17),ORG,.003,1,rot=(0,-.08,0)); F.box((0,-.134,.245),(.37,.010,.11),'cloth#2d333a',.004,1); F.tube([(-.21,-.12,.02),(-.23,-.15,.16),(-.21,-.13,.34)],.014,'rubber',8,smoothn=3)
        F.box((0,-.110,.555),(.20,.002,.039),'DECAL_LADYBIRD~',0,uvr=(0,0,1,1),face='-y')
with F.at(0,.26,Z0): couch(F,CU,SH_,False,True); seatback()
MV2=controls(F,0,.26,Z0); IN+=[]; 
for s in(-1,1):
    with F.at(s*.90,.12,Z0,rz=s*.10): couch(F,CU,SH_,False,True); seatback()
[F.box((x,.22,Z0+.012),(.05,.95,.022),'steel',.003,1) for x in(-1.06,-.74,-.16,.16,.74,1.06)]
for s in(-1,1): # orange bands and head marks on the shells
    F.box((s*.90,-.20,.02),(.50,.008,.05),ORG,.003,1) if False else None
empty('P_pilot',(0,.36,Z0+1.17)); empty('P_pax0',(-.90,.20,Z0+1.17)); empty('P_pax1',(.90,.20,Z0+1.17)); empty('P_lock',(-2.35,0,Z0)); empty('P_cab',(-.0,-.38,Z0)); empty('P_equip',(2.3,-.1,Z0)); empty('P_ledge',(-2.6,1.12,ZL)); empty('P_out',(-2.6,1.75,ZL)); empty('P_foot',(-1.66,4.5,GRD)); empty('S_pod_out',(-2.02,.86,.02)); empty('S_pod_ext',(-2.12,1.42,-.10)); [empty(f'P_rcs{i}',SW(sd*x,rad(a))(0,0,.03),(rad(a if sd>0 else a)-pi/2,0,0)) for i,(sd,x,a) in enumerate([(sd,x,a) for sd in(-1,1) for x,a in RCS])]; [empty(f'P_eng{i}',(sx*.90,sy*.66,ZT)) for i,(sx,sy) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1)))]; empty('P_lampL',(-.98,1.5,1.35)); empty('P_lampR',(.98,1.5,1.35)); empty('P_poddock',(0,-1.70,.10)); empty('P_beacon',tuple(bc))
# ---------------------------------------------------------------- racks against the back wall of the cockpit
rr=random.Random(9)
for c,sd in((-1.16,1),(1.16,-1)):
    with wl(F,'y-',c,-.90,Z0):
        for x in(-.415,.415): F.box((x,.12,1.05),(.022,.32,1.52),CH,.004,1)
        F.box((0,.10,.285),(.84,.30,.022),CH,.004,1); F.box((0,.10,1.815),(.84,.26,.022),CH,.004,1)
        K.m_locker(F,-.40,.40,.30,.78,WG,rr)
        if sd>0: K.m_breaker(F,-.40,.40,.78,1.30,WG,rr); K.m_vent(F,-.40,.40,1.30,1.80,WH,rr)
        else: K.m_com(F,-.40,-.06,.78,1.30,WH,rr); K.m_plain(F,-.06,.40,.78,1.30,WG,rr); TH_.gauge(F,(.06,-.07,1.12)); TH_.gauge(F,(.19,-.07,1.12)); TH_.gauge(F,(.32,-.07,1.12)); TH_.wheel(F,(.08,-.11,.92),.055,REDP); TH_.wheel(F,(.27,-.11,.92),.055,TEAL); scr(F,(0,-.075,1.56),.62,.35,'SCR_pod_sys'); K.plate(F,-.40,.40,1.30,1.80,WG)
        F.box((0,-.052,1.845),(.60,.004,.05),'DECAL_'+('LIFE SUPPORT^','AIR  WATER  HEAT^')[sd<0],0,uvr=(0,0,1,1),face='-y') if False else None
# hatch of the docking collar between them, over a step locker
F.lathe([(.66,-.02),(.66,.05),(.62,.07),(.53,.07),(.51,.05),(.51,-.02)],CH,56,c=(0,-1.475,.10),rot=(-pi/2,0,0),cap=False); F.lathe([(.505,.0),(.505,.035),(.47,.055),(.30,.075),(0,.082)],WH,56,c=(0,-1.475,.10),rot=(-pi/2,0,0)); F.torus((0,-1.40,.10),.37,.010,BG,48,6,'y')
F.torus((0,-1.315,.10),.15,.013,REDP,32,8,'y'); F.cyl((0,-1.355,.10),.030,.09,'steel',16,'y'); [F.tube([(0,-1.33,.10),(.145*cos(a),-1.315,.10+.145*sin(a))],.009,'steel',6,smoothn=0) for a in(.5,2.6,4.7)]
for i in range(8): a=2*pi*i/8+.39; F.box((.565*cos(a),-1.395,.10+.565*sin(a)),(.13,.03,.05),'steel',.006,1,rot=(0,-a,0)); F.tube([(.10*cos(a),-1.385,.10+.10*sin(a)),(.50*cos(a),-1.41,.10+.50*sin(a))],.008,'steel',6,smoothn=0)
F.box((0,-1.392,.44),(.34,.002,.066),'DECAL_DOCKING PORT~',0,uvr=(0,0,1,1),face='+y'); F.lathe([(.075,0),(.075,.02),(.060,.026),(.060,.004)],CH,24,c=(0,-1.402,.315),rot=(-pi/2,0,0),cap=False); F.cyl((0,-1.392,.315),.060,.004,'GLASS_dark_i',20,'y')
F.box((0,-1.05,-.80),(1.20,.62,.05),FL,.012,2); F.box((0,-.755,-.95),(1.20,.03,.27),WG,.01,1); [F.box((sx*.30,-.735,-.95),(.52,.012,.20),WH,.008,1) for sx in(-1,1)]; [F.box((sx*.30,-.724,-.92),(.12,.016,.03),'steel',.004,1) for sx in(-1,1)]; F.box((0,-.745,-.815),(1.20,.02,.03),YEL,.004,1)
# overhead panel between hood and window
with F.at(0,.60,1.20,rx=.62):
    F.box((0,0,0),(1.10,.34,.05),CH,.012,2); F.box((0,0,-.027),(1.04,.29,.006),CK,.003,1); F.box((-.36,.015,-.0315),(.28,.17,.002),'SCR_pod_top',0,uvr=(1,0,0,1),face='-z')
    for j in range(3):
        for i in range(11): x=-.14+.058*i; y=-.095+.095*j; F.cyl((x,y,-.033),.008,.008,'steel',8); F.cyl((x,y+(.004 if rr.random()<.8 else -.004),-.046),.0035,.022,'PLAIN_d9d5c8_.4_0' if rr.random()<.88 else REDP,8,rot=(.35 if rr.random()<.8 else -.35,0,0)); F.box((x,y+.033,-.031),(.034,.008,.001),'PLAIN_d8cfb8_.6_0',0)
    F.box((0,-.155,-.036),(1.04,.012,.012),YEL,.003,1)
# ---------------------------------------------------------------- lock: packs, helmets, door plate
with wl(F,'y-',-2.42,-.88,Z0):
    F.box((0,.10,.285),(1.06,.32,.022),CH,.004,1); K.m_locker(F,-.52,.52,.30,.66,WG,rr); F.box((0,.0,.675),(1.06,.24,.024),'steel',.004,1); F.box((0,.20,1.16),(1.04,.02,.96),CK,0); [F.box((x,.10,1.17),(.03,.24,.98),CH,.004,1) for x in(-.52,0,.52)]
    for x in(-.26,.26):
        F.box((x,.02,.90),(.38,.20,.42),'PLAIN_dfe2e0_.45_0',.05,4); F.box((x,-.085,.92),(.26,.02,.24),'PLAIN_c3c8c9_.5_0',.012,2); [F.cyl((x+q,.02,1.13),.026,.05,'steel',14) for q in(-.10,.10)]; F.box((x,-.098,1.02),(.16,.004,.032),'DECAL_PLSS~',0,uvr=(0,0,1,1),face='-y'); [F.tube([(x+q*.14,-.06,1.08),(x+q*.20,-.12,1.0),(x+q*.17,-.12,.82),(x+q*.10,-.09,.76)],.013,'rubber',8,smoothn=4) for q in(-1,1)]
        F.lathe([(.10,0),(.135,.015),(.14,.05),(.158,.12),(.150,.20),(.115,.265),(.06,.295),(0,.302)],'PLAIN_e9ebea_.28_0',30,c=(x,.02,1.24)); F.lathe([(.112,.0),(.158,.0),(.158,.03),(.112,.03)],'PLAIN_aab2b8_.3_1',30,c=(x,.02,1.225)); F.grid(lambda u,v:(x+.163*sin((u-.5)*2.1)*(1-.16*(2*v-1)**2),.02-.163*cos((u-.5)*2.1)*(1-.16*(2*v-1)**2),1.30+.17*v),12,5,'PLAIN_c79a3a_.12_1')
    F.box((0,.06,1.66),(1.06,.24,.022),CH,.004,1)
with F.at(-2.02,.86,-.04,rz=0): F.box((0,.045,.06),(.155,.10,.52),CH,.012,2); F.box((0,-.0065,.17),(.125,.002,.18),'SCR_pod_door',0,uvr=(0,0,1,1),face='-y'); F.cyl((0,-.010,.02),.030,.016,'EMIT_7fe0a0_1.5',20,'y',.004); F.torus((0,-.006,.02),.036,.006,'steel',22,6,'y'); TH_.gauge(F,(0,-.012,-.095),.045); F.box((0,-.0065,-.165),(.12,.002,.0235),'DECAL_OUTER HATCH^',0,uvr=(0,0,1,1),face='-y')
F.tube([(-2.95,-.50,.62),(-2.98,-.52,.30),(-2.96,-.56,-.10),(-2.90,-.62,-.42),(-2.80,-.70,-.50)],.030,'PLAIN_5a6068_.7_0',10,smoothn=5); F.cyl((-2.95,-.50,.66),.045,.10,CH,16)
# ---------------------------------------------------------------- equipment end
with wl(F,'y-',2.36,-.88,Z0):
    F.box((0,.10,.285),(1.42,.32,.022),CH,.004,1); K.m_locker(F,-.70,.70,.30,.74,WG,rr); [F.box((x,.10,1.02),(.024,.30,.56),CH,.004,1) for x in(-.70,0.02,.70)]; F.box((0,.24,1.02),(1.40,.02,.56),CK,0); F.box((0,.10,1.31),(1.42,.32,.022),CH,.004,1); F.box((-.34,-.02,1.29),(.60,.03,.012),LB,.002,1)
    for j,z in enumerate((.775,1.02)): # sample jars, for now empty
        F.box((-.34,.08,z-.012),(.68,.26,.014),'steel',.003,1); F.box((-.34,-.045,z+.03),(.68,.010,.03),'steel',.003,1)
        for i in range(6): TH_.screwtop(F,(-.62+.112*i,.06,z),.044,.15,'GLASS_dark_i' if False else ['PLAIN_dfe7ea_.15_0','PLAIN_b9c6cc_.15_0'][i%2],ORG if j else TEAL)
    F.box((.36,-.01,.90),(.56,.16,.24),REDP,.03,3); F.box((.36,-.095,.90),(.22,.004,.043),'DECAL_REPAIR^',0,uvr=(0,0,1,1),face='-y'); F.tube([(.27,-.03,1.02),(.27,-.03,1.06),(.45,-.03,1.06),(.45,-.03,1.02)],.010,'rubber',8,smoothn=2); [F.box((.36+q,-.095,.985),(.05,.02,.035),'steel',.004,1) for q in(-.18,.18)]
    F.box((.22,-.01,1.12),(.24,.15,.17),'PLAIN_e9ebea_.5_0',.02,3); F.box((.22,-.087,1.12),(.030,.003,.09),REDP,0); F.box((.22,-.087,1.12),(.09,.003,.030),REDP,0); F.box((.52,.02,1.11),(.26,.16,.15),'cloth#6d7a5a',.05,3); K.m_vent(F,-.70,.0,1.33,1.78,WH,rr); K.m_plain(F,.0,.70,1.33,1.78,WG,rr); scr(F,(.35,-.075,1.56),.50,.28,'SCR_pod_env')
for i,(x,m) in enumerate(((1.80,'PLAIN_e4e8ea_.35_0'),(2.02,'PLAIN_3f8a5a_.35_0'))): TH_.tank(F,(x,.74,-.86),.098,1.02,m); F.cyl((x,.74,.20),.030,.08,'steel',12); TH_.wheel(F,(x,.74,.26),.04,REDP if i else TEAL,'z'); F.tube([(x,.74,.21),(x+.05,.80,.28),(x+.02,.92,.40),(x,.99,.60)],.010,'rubber',7,smoothn=4)
[F.box((1.91,.74,z),(.46,.24,.03),'steel',.005,1) for z in(-.66,-.05)]; F.box((1.91,.78,-.885),(.46,.30,.05),CH,.01,1)
# bench under the round window
F.box((2.64,.60,-.72),(.80,.46,.05),WG,.016,2); F.box((2.64,.58,-.665),(.76,.42,.08),CU,.03,4); [F.box((2.64+s*.36,.70,-.88),(.04,.30,.30),CH,.01,1) for s in(-1,1)]; F.box((2.64,.965,-.20),(.70,.09,.46),CU,.035,4,rot=(-.30,0,0)); [F.tube([(2.64+s*.16,.93,.04),(2.64+s*.16,.87,-.20),(2.64+s*.10,.76,-.52),(2.64+s*.04,.62,-.615)],.016,'PLAIN_9c3a1c_.85_0',6,smoothn=4) for s in(-1,1)]; F.cyl((2.64,.62,-.615),.036,.026,'steel',16,bev=.005); empty('P_pax2',(2.64,.56,Z0+1.27))
Spi=lambda s,t,h:CI(PH[0],PH[1])(s,t,h); ring(F,Spi,[(.352,-.01),(.352,.012),(.366,.026),(.398,.026),(.412,.012),(.412,-.004)],CH,56); [F.cyl(Spi(.383*cos(a),.383*sin(a),.028),.008,.006,'steel',6,rot=(PH[1]-pi/2,0,0)) for a in [2*pi*i/10 for i in range(10)]]
# small life of the place
with F.at(.585,1.33,-.30): F.lathe([(0,0),(.024,.0),(.030,.02),(.022,.034),(0,.038)],REDP,18); F.lathe([(0,.0),(.012,.0),(.013,.012),(0,.020)],BLK,12,c=(0,-.028,.0)); [F.cyl((a,b,.035),.0055,.004,BLK,8) for a,b in((-.011,-.004),(.011,-.004),(-.010,.012),(.010,.012))]; F.box((0,-.002,.036),(.0015,.045,.004),BLK,0) # the lucky ladybird
F.box((-1.05,-.935,.66),(.16,.03,.22),'PLAIN_e6e3d8_.7_0',.004,1) if False else None
F.box((.92,1.085,-.05),(.012,.16,.22),'PLAIN_e6e3d8_.7_0',.002,1,rot=(0,0,.45)); F.box((.910,1.080,.075),(.02,.08,.03),'steel',.003,1,rot=(0,0,.45))
F.tube([(-1.60,-.60,-.95),(-1.45,-.70,-.95),(-.80,-.72,-.98)],.02,'rubber',8,smoothn=3)
IN+=[R.build(),F.build()]+[q.build() for q in MV2]+[LF.build()]; [e.build() for e in()]
IN=[o.build() if isinstance(o,Part) else o for o in IN]+IN_R
