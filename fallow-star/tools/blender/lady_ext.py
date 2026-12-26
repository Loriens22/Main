# fittings of the LADYBIRD outside; runs inside ladybird.py
from craftlib import bell,dockring; from mathutils import Vector
YW=lambda x,z,h=0.:sqrt(max(1e-6,(float(rwhite(x))+h)**2-z*z))
def SD(x,z,h): R=float(rwhite(x)); a=asin(max(-1,min(1,z/R))); return(x,(R+h)*cos(a),(R+h)*sin(a))      # skin of the door by x and height
SDw=lambda x,z,h:SD(float(wx(x,z)),z,h)
def SW(x0,a0):
    """on the white ends, seen from outside: s to the right, t up or on round the cylinder"""
    sd=1 if cos(a0)>=0 else -1
    def S(s,t,h): x=x0-s*sd; R=float(rwhite(x)); a=a0+sd*t/WD; return(x,(R+h)*cos(a),(R+h)*sin(a))
    return S
def ribbon(p,S,P,w,m,h=.004,closed=False,it=3,cap=False,step=.03):
    P=[Vector(q) for q in P]
    for _ in range(it):
        Q=[]; n=len(P); R=range(n if closed else n-1)
        for i in R: a,b=P[i],P[(i+1)%n]; Q+=[a*.75+b*.25,a*.25+b*.75]
        if not closed: Q=[P[0]]+Q[1:-1]+[P[-1]]
        P=Q
    if step:
        Q=[]
        for i in range(len(P) if closed else len(P)-1):
            a,b=P[i],P[(i+1)%len(P)]; k=max(1,int((b-a).length/step)); Q+=[a+(b-a)*j/k for j in range(k)]
        P=Q+([] if closed else [P[-1]])
    n=len(P); T=[(P[(i+1)%n]-P[i-1] if closed else P[min(n-1,i+1)]-P[max(0,i-1)]).normalized() for i in range(n)]
    def f(u,v): i=int(round(u*(n if closed else n-1)))%n; t=T[i]; q=P[i]+Vector((-t.y,t.x))*(v-.5)*w; return S(q.x,q.y,h)
    p.grid(f,n if closed else n-1,1,m,flip=True)
SO=lambda P0,ux=(-1,0,0),uy=(0,0,1):sticker(orange,P0,ux,uy)
# ================================================================ door
def leaf(p,o,S,x0,x1,z0,z1,r,g,th,mo,mi):
    P=dense(rrect(x1-x0-2*g,z1-z0-2*g,r-g,5),.14); cx,cz=(x0+x1)/2,(z0+z1)/2; n=len(P); rows=[(k/9,0.,0) for k in range(9)]+[(1.,-.010,0),(1.,0,-.008),(1.,0,-th+.012),(1.,-.012,-th)]+[(k/7,0.,-th) for k in range(6,-1,-1)]; M=[mo]*10+[BLK]*2+[mi]*8
    def f(u,v): i=int(round(u*n))%n; k,e,h=rows[int(round(v*(len(rows)-1)))]; a,b=P[i]; l=hypot(a,b); q=k+e/l; s=S(cx+a*q,cz+b*q,h); return(s[0]-o[0],s[1]-o[1],s[2]-o[2])
    p.grid(f,n,len(rows)-1,mo,closed_u=True,mfn=lambda u,v:M[min(len(M)-1,int(v*(len(rows)-1)))])
DO=((DX0+DX1)/2,1.38,0.); D=Part('A_door_out',origin=DO); MVX.append(D); leaf(D,DO,SDw,DX0,DX1,DZ0,DZ1,DR,.011,.075,WT,'cabin#dfe1de')
OD=lambda x0,z0:(lambda s,t,h:tuple(a-b for a,b in zip(SD(x0-s,z0+t,h),DO)))
# marks and handle, as in the picture
hx,hz=-2.70,-.05; ribbon(D,OD(hx,hz),[(-.09,0),(.09,0)],.060,BLK,.0035,it=0); D.tube([OD(hx,hz)(s,0,.016) for s in(-.075,-.03,.03,.075)],.011,'PLAIN_2a2d31_.35_1',8); [D.cyl(OD(hx,hz)(s,0,.006),.012,.016,'steel',8,'y') for s in(-.075,.075)]
ribbon(D,OD(hx,hz+.0),[(.275*sin(rad(a)),.275*cos(rad(a))) for a in range(0,79,6)],.020,RED,.0035,it=0)
D.grid(lambda u,v:OD(hx,hz)(-.055+.055*v,.275+(u-.5)*.055*v,.0036),1,1,RED); D.grid(lambda u,v:OD(hx,hz)(.27+(u-.5)*.055*v*1.,.02+.055*v-.03,.0036),1,1,RED,flip=True)
word(D,OD(hx+.115,hz+.275),'OPEN~',.15,.030,.0036); word(D,OD(hx-.27,hz-.055),'LOCK~',.15,.030,.0036); word(D,OD(-2.64,.50),'EMERGENCY HATCH~',.34,.034,.0036); word(D,OD(-2.64,.455),'PRESS BOTH SIDES  THEN PULL~',.34,.022,.0036); word(D,OD(-2.68,-.93),'MIND THE STEP~',.30,.03,.0036)
for a in(-.36,.36): # flush latches
    for z in(-.75,.62): ribbon(D,OD(-2.64+a*.95-(.10 if z<0 and a>0 else 0),z),[(-.03,0),(.03,0)],.022,SEAMW,.003,it=0)
# inside of the leaf: frame, handwheel with rods
def ID(s,t,h): q=SD(-2.66+s,t-.10,-.075-h); return tuple(a-b for a,b in zip(q,DO))
D.tube([ID(a,b,.012) for a,b in dense(rrect(.62,1.72,.10,4),.2)],.014,'cabin#aab2b6',6,closed=True); D.lathe([(.10,0),(.10,.02),(.05,.035),(.02,.05),(0,.05)],CHR,24,c=ID(0,.12,.0),rot=(pi/2+asin((.12-.10)/1.31),0,0)); D.torus(ID(0,.12,.085),.115,.012,REDP_:='PLAIN_a3180f_.40_0',28,8,'y'); [D.tube([ID(0,.12,.05),ID(.108*cos(a),.12+.108*sin(a),.085)],.008,'steel',6,smoothn=0) for a in(.5,2.6,4.7)]
[D.tube([ID(0,.12+s*.10,.022),ID(0,.12+s*.60,.022)],.010,'steel',6) for s in(-1,1)]; [D.box(ID(0,.12+s*.62,.02),(.06,.05,.05),'darkmetal',.006,1) for s in(-1,1)]; word_=None
# jamb and seal
J=P_('X_jamb'); PJ=dense(rrect(DX1-DX0,DZ1-DZ0,DR,5),.12); nJ=len(PJ); cX,cZ=(DX0+DX1)/2,(DZ0+DZ1)/2
J.grid(lambda u,v:SDw(cX+PJ[int(round(u*nJ))%nJ][0],cZ+PJ[int(round(u*nJ))%nJ][1],[.0,-.010,-.035,-.120][int(round(v*3))]),nJ,3,LG,closed_u=True,flip=True,mfn=lambda u,v:BLK if .33<v<.66 else LG)
J.tube([SDw(cX+a*1.012,cZ+b*1.006,.002) for a,b in PJ],.008,SEAMW,6,closed=True); J.tube([SDw(cX+a*.985,cZ+b*.993,-.022) for a,b in PJ],.012,BLK,6,closed=True)
for s,x in((1,DX1+.07),): J.tube([SD(x,-.62,.0),SD(x,-.60,.05),SD(x,.02,.05),SD(x,.04,.0)],.013,'PLAIN_c9a227_.42_0',8,smoothn=2) if s>0 else None
# ================================================================ porthole, emblem, name
Q=P_('X_marks'); Sp=SW(PH[0],PH[1]); ring(Q,Sp,[(.352,-.125),(.352,-.012),(.358,-.004)],BLK,64); ring(Q,Sp,[(.357,-.006),(.362,.010),(.376,.018),(.398,.016),(.420,.004),(.428,-.004)],WT,72); GP=P_('GLASS_p'); GP.grid(lambda u,v:Sp(.350*u*cos(2*pi*v),.350*u*sin(2*pi*v),-.012+.040*(1-u*u)),6,48,'GLASS_dark_pod')
Se=SW(2.60,rad(1.2)); sw=lambda r0,r1,a0,a1,m,cx=0.,cy=0.:Q.grid(lambda u,v:(lambda a,w:Se(cx+(r0+w)*cos(a),cy+(r0+w)*sin(a),.0035))(rad(a0+(a1-a0)*u),(v-.5)*(r1-r0)*sin(pi*min(1,max(0,u*.98+.02)))**.8),28,1,m,flip=True)
sw(.098,.126,-60,170,RED); sw(.100,.122,150,330,'PLAIN_3a3f45_.4_0'); sw(.066,.082,20,250,'PLAIN_8d959c_.4_0'); [ribbon(Q,Se,[(x0,-.02),(x0,.035-.012*abs(i))],.012,'PLAIN_3a3f45_.4_0' if i else RED,.0036,it=0) for i,x0 in((-1,-.028),(0,0.),(1,.028))]
word(Q,SW(2.62,rad(-7.2)),'LADYBIRD~',.64,.115,.0036); word(Q,SW(2.62,rad(-11.2)),'DRV-01 SOLSTICE~',.40,.040,.0036)
# access panel low on the same side, and what else a working hull carries
def lidline(S,w,l,txt=None,r=.05,m=SEAMW,sc=True):
    ribbon(Q,S,rrect(w,l,r,3),.007,m,.0028,closed=True,it=0,step=.08); sc and [Q.cyl(S(a,b,.001),.009,.004,'steel',6,rot=tuple((V(S(0,0,1))-V(S(0,0,0))).to_track_quat('Z','Y').to_euler())) for a in(-w/2+.035,w/2-.035) for b in(-l/2+.035,l/2-.035)]
    if txt: word(Q,S,txt,min(w*.62,.30),.026,.0032)
lidline(SW(2.62,rad(-41)),.46,.34,'GROUND POWER~'); word(Q,SW(2.62,rad(-38.8)),'28 V  EXT~',.12,.018,.0032)
for sd,x,a,w,l,t in((1,2.55,112,.60,.46,'OXYGEN SERVICE~'),(-1,-2.55,110,.60,.46,'LIFE RAFT~'),(-1,-2.60,64,.46,.26,'AVIONICS~'),(1,2.60,236,.50,.40,'COOLANT~'),(-1,-2.60,236,.50,.40,'BATTERY~'),(1,2.58,66,.40,.20,'NO STEP~')): lidline(SW(x,rad(a)),w,l,t)
def nozzles(S,n=3):
    patch(Q,S,rrect(.16*n-.02,.20,.05,3),GRF,.012,.012,1)
    for i in range(n): S2=lambda a,b,h,i=i:S(a+(i-(n-1)/2)*.145,b,h); ring(Q,S2,[(.056,.010),(.056,.022),(.047,.022),(.040,-.01),(.022,-.05),(.0,-.055)],'darkmetal',18)
RCS=[(2.42,88),(2.46,-62),(2.42,133),(2.46,-118)]
for sd in(-1,1):
    for x,a in RCS: nozzles(SW(sd*x,rad(a)))
# radiators at the back of the white ends
for sd in(-1,1):
    S=SW(sd*2.60,rad(180)); patch(Q,S,rrect(.74,.86,.05,3),GRF,.02,.02,1)
    for i in range(17): Q.grid(lambda u,v:S((u-.5)*.66,-.38+.76*(i+.5)/17+(v-.5)*.038,.022+.026*(1-v)),3,1,ALU)
    rim(Q,S,rrect(.76,.88,.05,3),.012,ALU,.02)
# navigation lights: red to port, green to starboard
for sd,c in((-1,'ff2a1a'),(1,'2aff6a')):
    S=SW(sd*2.955,rad(8)); patch(Q,S,rrect(.05,.12,.02,3),'darkmetal',.012,.008,1); S0=SW(sd*2.955,rad(8)); Q.box(S0(0,0,.018),(.026,.018,.085),f'EMIT_{c}_9',.008,2)
# ================================================================ orange body: number, seams, lids, lamp
def no(k):
    p=Part(f'A_no{k}'); MVX.append(p); S=SO((1.76,1.36,.0)); mm='PLAIN_d9dcde_.40_0'; Z=lambda x0,L,c=False:[ribbon(p,lambda s,t,h:S(s+x0,t,h),q,.066,mm,.0045,closed=c,it=2,step=.05) for q in L]
    Z(-.135,[[(-.085,-.125),(.085,-.125),(.085,.03),(.055,.125),(-.02,.125),(-.085,.05)]],True)
    Z(.125,{1:[[(-.062,.125),(.0,.125),(.034,.10),(.034,.02),(.034,-.158)]],2:[[(-.085,.125),(.05,.125),(.085,.10),(.085,.03),(.05,.0),(-.05,.0),(-.085,-.03),(-.085,-.125),(.05,-.125),(.095,-.125)]],3:[[(-.085,.125),(.05,.125),(.085,.10),(.085,.03),(.05,.004),(-.035,.004)],[(.035,.004),(.085,-.02),(.085,-.10),(.05,-.125),(-.085,-.125)]],4:[[(-.045,.158),(-.075,.02),(-.085,-.055),(.0,-.055),(.10,-.055)],[(.045,.05),(.045,-.05),(.045,-.158)]]}[k])
    return p
for k in(1,2,3,4): no(k)
SH=sticker(orange,(0,-.12,1.66),(-1,0,0),(0,-1,0)); hood=lambda s,t,h:SH(s,-t,h) # seen from above; s to -x, t to the front
B=P_('X_body')
ribbon(B,hood,rrect(2.62,1.62,.30,5),.010,SEAM,.0022,closed=True,it=0,step=.09); [ribbon(B,hood,[(s*.44,-.80),(s*.44,.80)],.007,SEAM,.0022,it=0,step=.09) for s in(-1,1)]; ribbon(B,hood,rrect(.56,.56,.12,4),.008,SEAM,.0022,closed=True,it=0,step=.08)
word(B,lambda s,t,h:hood(s-.72+0.,t+.30,h),'RESCUE  CUT HERE^',.30,.045,.003); word(B,lambda s,t,h:hood(s-.72,t+.24,h),'NO HANDHOLD^',.22,.03,.003); word(B,lambda s,t,h:hood(s+.86,t+.30,h),'HOIST 9 800 KG^',.30,.04,.003)
patch(B,lambda s,t,h:hood(s-.70,t+.02,h),rrect(.12,.07,.03,3),BLK,.006,.006,1); patch(B,lambda s,t,h:hood(s+.95,t-.35,h),circ(.055,14),'steel',.012,.012,1); patch(B,lambda s,t,h:hood(s-1.0,t-.40,h),circ(.075,16),GRF,.014,.012,1); patch(B,lambda s,t,h:hood(s-1.0,t+.45,h),rrect(.05,.05,.02,2),'EMIT_ffd23a_1.5',.014,.006,1)
for i in range(7): # louvre in the hood
    B.grid(lambda u,v:hood(.98+(u-.5)*.34,-.05+i*.045+(v-.5)*.036,.003+.016*(1-v)),4,1,GRF)
# beacon on the hood
bc=V(hood(0,-.52,0)); B.lathe([(.075,-.02),(.075,.015),(.060,.025),(.060,.035)],'darkmetal',24,c=tuple(bc)); B.lathe([(.052,.035),(.052,.080),(.040,.100),(.0,.106)],'EMIT_ff5a2a_7',20,c=tuple(bc))
# seams on the front of the body, either side of the window
for sd in(-1,1):
    S=SO((sd*2.02,1.30,0.)); ribbon(B,S,[(0,-1.10),(0,-.5),(0,.0),(0,.55),(0,.95)],.007,SEAM,.0022,it=0,step=.08)
    S2=SO((sd*1.78,1.0,.92),(-1,0,0),(0,-.62,.78)); word(B,S2,'LIFT  POINT^',.17,.030,.003); B.grid(lambda u,v:S2((.022*(1-v))*(2*u-1),.045+.035*v,.003),2,1,'PLAIN_e8e4da_.5_0',flip=True)
    S3=SO((sd*1.80,1.15,-.72)); ribbon(B,S3,rrect(.30,.24,.04,3),.006,SEAM,.0022,closed=True,it=0,step=.08); word(B,S3,('BRAKE  RELEASE^','PITOT  COVER^')[sd>0],.20,.028,.003); [patch(B,lambda s,t,h,a=a,b=b:S3(s+a,t+b,h),circ(.010,6),'steel',.004,.003,1) for a in(-.12,.12) for b in(-.09,.09)]
# warm landing lamps on the shoulder of the window boss
for sd in(-1,1):
    S=sticker(orange,(sd*.98,1.30,1.20),(-1,0,0),(0,-.55,.83)); patch(B,S,rrect(.27,.10,.05,4),'darkmetal',.018,.016,1); patch(B,S,rrect(.20,.05,.024,4),WARM,.024,.006,1); rim(B,S,rrect(.215,.065,.03,4),.006,CHR,.020)
# ================================================================ shackles on their pillars
K=P_('X_shackles'); LK=Part('A_links'); MVX.append(LK)
for sx in(-1,1):
    for sy in(-1,1):
        c=(sx*1.62,sy*.86,1.50); K.lathe([(.190,-.012),(.190,.004),(.160,.018),(.090,.040),(.062,.075),(.052,.085),(.0,.085)],'PLAIN_24262a_.36_1',32,c=c); K.torus((c[0],c[1],c[2]+.006),.186,.007,ALU,32,6); [K.cyl((c[0]+.135*cos(a),c[1]+.135*sin(a),c[2]+.030),.012,.014,'steel',6) for a in(.4,1.45,2.5,3.54,4.6,5.63)]
        K.box((c[0],c[1],c[2]+.105),(.030,.075,.07),ALU,.012,3); K.cyl((c[0],c[1],c[2]+.118),.016,.10,CHR,12,'x')
        z=c[2]+.118; sh=[(-.045,0),(-.046,.055),(-.056,.11),(-.034,.165),(0,.182),(.034,.165),(.056,.11),(.046,.055),(.045,0)]; LK.tube([(c[0]+a,c[1],z+b) for a,b in sh],.013,CHR,8,smoothn=2); LK.box((c[0],c[1],z+.235),(.018,.050,.14),BLK,.006,2); LK.torus((c[0],c[1],z+.315),.028,.009,CHR,18,8,'x')
# ================================================================ whip antennas that fold down along the hull
for n,x,y,l in(('l',-2.02,-.55,.62),('r',2.02,-.55,.62)):
    z=sqrt(WD**2-y*y) if abs(x)>XO else 1.27; q=onto(orange,np.array([[x,y,z]]))[0]; a=Part('A_ant_'+n,origin=tuple(q)); MVX.append(a); a.lathe([(.030,-.02),(.030,.02),(.018,.035),(.014,.06)],'darkmetal',16); a.lathe([(.014,.055),(.010,.12),(.006,.16)],'steel',10); a.tube([(0,0,.10),(0,0,l)],.0045,'steel',6,smoothn=0); a.lathe([(.0,l-.004),(.009,l),(.009,l+.012),(0,l+.018)],'EMIT_ffffff_2',8)
for x,a in((2.40,96),(-2.36,84),(-2.90,96)): q=SW(x,rad(a)); Q.tube([q(0,0,0),q(0,0,.11)],.007,'steel',6,smoothn=0); Q.lathe([(.018,-.004),(.018,.010),(.008,.018)],'darkmetal',12,c=q(0,0,0),rot=(rad(a-90),0,0))
# ================================================================ back: docking collar
C=P_('X_dock'); dockring(C,(0,-1.66,.10),(pi/2,0,0),.60,True,'PLAIN_aeb6bc_.30_1'); C.lathe([(.985,-.02),(.985,.03),(.955,.045),(.72,.045),(.72,-.30)],GRF,72,c=(0,-1.60,.10),rot=(pi/2,0,0),cap=False); [C.cyl((.85*cos(a),-1.648,.10+.85*sin(a)),.018,.012,'steel',6,'y') for a in [2*pi*i/16+.1 for i in range(16)]]
C.lathe([(.0,0),(.42,.0),(.50,-.02),(.52,-.05),(.52,-.12)],WT,48,c=(0,-1.62,.10),rot=(pi/2,0,0)); C.torus((0,-1.64,.10),.40,.012,LG,48,6,'y'); C.torus((0,-1.70,.10),.13,.012,YEL_:='PLAIN_c9a227_.42_0',28,8,'y'); [C.tube([(0,-1.64,.10),(.125*cos(a),-1.70,.10+.125*sin(a))],.009,'steel',6,smoothn=0) for a in(.5,2.6,4.7)]; [C.box((.33*cos(a),-1.637,.10+.33*sin(a)),(.10,.02,.035),'steel',.005,1,rot=(0,-a,0)) for a in(.8,2.35,3.95,5.5)]
C.box((.30,-1.638,.42),(.02,.03,.02),'steel',.004,1); word(C,lambda s,t,h:(s,-1.626-h,.42+t),'DOCKING PORT~',.30,.045,.002)
for sd in(-1,1): # grab rails and rungs beside it, tail lamps
    S=sticker(orange,(sd*1.45,-1.30,.0),(1,0,0),(0,0,1)); C.tube([S(0,-.50,0),S(0,-.48,.07),S(0,.48,.07),S(0,.50,0)],.014,YEL_,8,smoothn=2); patch(C,sticker(orange,(sd*1.70,-1.2,-.55),(1,0,0),(0,0,1)),rrect(.22,.10,.03,3),'darkmetal',.014,.010,1); patch(C,sticker(orange,(sd*1.70,-1.2,-.55),(1,0,0),(0,0,1)),rrect(.17,.055,.02,3),'EMIT_ff3a22_3',.020,.006,1)
    S=sticker(orange,(sd*1.78,-1.1,.62),(1,0,0),(0,.4,.9)); ribbon(C,S,rrect(.42,.30,.05,3),.007,SEAM,.0022,closed=True,it=0,step=.08); word(C,S,('PYRO  KEEP CLEAR^','WASTE  WATER^')[sd>0],.26,.03,.003)
# ================================================================ tray: engines, tiles, details on its faces
T=P_('X_under')
for sx in(-1,1):
    for sy in(-1,1): bell(T,(sx*.90,sy*.66,-1.60),.30,.37,'z',-1,'darkmetal','rustmetal',4); T.torus((sx*.90,sy*.66,ZT-.004),.375,.016,'steel',40,8)
for i in range(9):
    for j in range(6):
        x,y=(i-4)*.46,(j-2.5)*.43
        if any((abs(x-sx*.90)<.60 and abs(y-sy*.66)<.58) and hypot(max(0,abs(x-sx*.90)-.22),max(0,abs(y-sy*.66)-.205))<.41 for sx in(-1,1) for sy in(-1,1)): continue
        T.box((x,y,ZT-.012),(.452,.422,.03),'tps#4a4d52',.008,1)
for sd in(-1,1):
    T.box((sd*1.66,1.392,-1.50),(.74,.020,.27),GRF,.010,2); T.box((sd*1.66,1.398,-1.50),(.70,.012,.225),BLK,.004,1) if sd>0 else None
    if sd>0: T.box((1.66,1.408,-1.50),(.67,.020,.20),LG,.012,2); T.box((1.66,1.424,-1.50),(.20,.014,.045),BLK,.006,1); T.box((1.66,1.434,-1.485),(.17,.012,.012),'steel',.003,1); word(T,lambda s,t,h:(1.66-s,1.419+h,-1.43+t),'SAMPLE DRAWER~',.26,.03,.0)
    else:
        for w,h in((.70,.022),): T.box((-1.66,1.40,-1.50+.118),(w,.012,h),YEL_,.003,1)
        word(T,lambda s,t,h:(-1.66-s,1.404+h,-1.348+t),'STEPS^',.16,.030,.0)
    for z in(-1.30,-1.72): T.box((sd*1.12,1.43,z),(.09,.03,.05),'darkmetal',.006,1)
    # rows of bolts, cleats, a hose along the side of the tray
    [T.cyl((sd*2.056,y,z),.014,.012,'steel',6,'x') for y in np.linspace(-1.2,1.25,9) for z in(-1.22,-1.88)]; T.tube([(sd*2.07,-1.1,-1.70),(sd*2.10,-.4,-1.66),(sd*2.10,.4,-1.70),(sd*2.07,.95,-1.62)],.022,'rubber',8,smoothn=4); [T.box((sd*2.08,y,-1.68),(.05,.05,.07),'darkmetal',.006,1) for y in(-.8,0,.7)]
    T.box((sd*2.07,-.35,-1.40),(.05,.52,.24),LG,.012,2); word(T,(lambda s,t,h,sd=sd:(sd*(2.097+h),-.35+s*sd,-1.40+t)),('NITROGEN~','FUEL~')[sd>0],.30,.055,.0); T.box((sd*2.07,.42,-1.44),(.05,.36,.30),LG,.012,2); T.cyl((sd*2.102,.42,-1.42),.075,.03,'steel',24,'x',.006); T.cyl((sd*2.12,.42,-1.42),.045,.02,RED,18,'x',.004)
# grey cylinder on the ledge, starboard
T.cyl((2.62,1.12,ZL+.10),.092,.42,ALU,24,'x',.012); [T.torus((2.62+a,1.12,ZL+.10),.094,.008,'darkmetal',28,6,'x') for a in(-.13,.13)]; T.box((2.62,1.12,ZL+.02),(.30,.12,.04),'darkmetal',.006,1); T.tube([(2.41,1.12,ZL+.10),(2.32,1.12,ZL+.10),(2.24,1.02,ZL+.06),(2.20,.95,ZL+.01)],.022,'rubber',8,smoothn=3)
# ================================================================ undercarriage
def tyre(r,w,n=20):
    p=Part('TY'); hw=w/2; p.lathe([(r*.60,-hw*.92),(r*.66,-hw),(r*.80,-hw*1.02),(r*.90,-hw*.96),(r*.945,-hw*.80),(r*.955,-hw*.4),(r*.955,hw*.4),(r*.945,hw*.80),(r*.90,hw*.96),(r*.80,hw*1.02),(r*.66,hw),(r*.60,hw*.92)],'rubber',56,axis='y',cap=False)
    for i in range(n):
        a=2*pi*i/n
        for s in(-1,1):
            b=a+(pi/n if s>0 else 0)
            with p.at(rx=0,ry=-b): p.box((r*.965,s*hw*.42,0),(r*.085,hw*.74,r*.20),'PLAIN_17181a_.82_0',.010,1,rot=(s*.34,0,0)); p.box((r*.915,s*hw*.98,0),(r*.13,hw*.20,r*.13),'PLAIN_17181a_.82_0',.008,1)
    [p.torus((0,s*hw*1.0,0),r*q,.006,'PLAIN_202225_.7_0',56,5,'y') for s in(-1,1) for q in(.70,.86)]; return p
def rimw(p,r,w,sd):
    """bright dish of a wheel, open towards sd*y"""
    k=r*.62; h=w/2; prof=[(k,h*.96),(k*1.02,h*1.02),(k*.96,h*1.05),(k*.90,h*.86),(k*.84,h*.30),(k*.70,h*.12),(k*.46,h*.20),(k*.42,h*.46),(k*.30,h*.62),(0,h*.64)]; rt=(-pi/2,0,0) if sd>0 else (pi/2,0,0); p.lathe(prof,CHR,48,rot=rt,cap=False); p.lathe([(k,-h*.96),(k*1.02,-h*1.02),(k*.95,-h*1.0),(k*.88,-h*.4),(0,-h*.3)],ALU,32,rot=rt); [p.cyl((k*.56*cos(a),sd*h*.20,k*.56*sin(a)),.016,.024,'steel',6,'y') for a in [2*pi*i/8 for i in range(8)]]
AF,AR=-3.02,-3.07; T1=tyre(.60,.32); T2=tyre(.55,.32)
GRS=[]
for sd,s in((-1,'l'),(1,'r')):
    F_=P_('X_leg_'+s); x=sd*2.68; y=1.50; o=(x,y,0)
    # fixed: arm out of the tray, post up to the ledge, bright and gold cylinders
    F_.cyl((sd*2.24,y-.12,-1.47),.120,.46,GRF,28,'x',.02); F_.cyl((sd*2.38,y-.12,-1.47),.132,.10,BLK,28,'x',.01); F_.cyl((sd*2.22,y-.10,-1.77),.055,.50,ALU,18,'x',.006); F_.box((sd*2.08,y-.22,-1.60),(.10,.24,.50),GRF,.03,3); F_.tube([(sd*2.06,1.30,-1.47),(sd*2.06,1.38,-1.47)],.10,GRF,20)
    F_.lathe([(.0,-1.875),(.212,-1.875),(.218,-1.86),(.218,-1.43),(.212,-1.42),(.226,-1.415),(.226,-1.36),(.215,-1.345),(.100,-1.34),(.100,-1.30)],ALU,48,c=(x,y,0)); F_.torus((x,y,-1.39),.224,.012,GOLD,48,8); F_.torus((x,y,-1.86),.216,.010,GOLD,48,8); [F_.box((x+.2195*cos(a),y+.2195*sin(a),-1.64),(.008,.016,.40),'PLAIN_8d949a_.3_1',.002,1,rot=(0,0,a)) for a in [2*pi*i/16 for i in range(16)]]
    F_.lathe([(.088,-1.34),(.088,-1.20),(.105,-1.195),(.105,-1.175),(.0,-1.17)],CHR,28,c=(x,y,0)); F_.cyl((sd*2.435,y-.06,-1.62),.120,.46,GOLD,30,bev=.02); F_.cyl((sd*2.435,y-.06,-1.365),.070,.08,GOLD,22,bev=.008); F_.torus((sd*2.435,y-.06,-1.44),.122,.008,'PLAIN_7c5218_.35_1',30,6); F_.torus((sd*2.435,y-.06,-1.80),.122,.008,'PLAIN_7c5218_.35_1',30,6)
    F_.lathe([(.222,-1.875),(.222,-1.895),(.150,-1.985),(.132,-2.05),(.132,-2.09),(.118,-2.10)],GOLD,36,c=(x,y,0),cap=False)
    F_.tube([(sd*2.38,1.36,-1.30),(sd*2.44,1.44,-1.225),(sd*2.68,1.50,-1.205),(sd*2.88,1.46,-1.25),(sd*2.90,1.40,-1.36)],.013,BLK,8,smoothn=4); F_.box((sd*2.24,1.40,-1.25),(.24,.05,.05),GRF,.008,1)
    M_=Part('A_gearm_f'+s,origin=(x,y,0)); GRS.append(M_); M_.cyl((0,0,-2.27),.110,.62,GOLD,28,bev=.008); M_.torus((0,0,-2.56),.112,.010,'PLAIN_7c5218_.35_1',28,6)
    G=Part('A_gear_f'+s,origin=(x,y,0),rot=(0,0,-sd*.10)); GRS.append(G); G.cyl((0,0,AF+.24),.088,.46,CHR,24); G.lathe([(.0,.16),(.12,.16),(.15,.10),(.15,-.10),(.10,-.15),(0,-.15)],GOLD,28,c=(0,0,AF)); G.cyl((0,0,AF),.075,.62,'darkmetal',20,'y'); G.tube([(sd*.02,0,AF+.17),(sd*.10,.0,AF+.30),(sd*.06,0,AF+.46)],.012,BLK,8,smoothn=3)
    for q in(-1,1):
        with G.at(0,q*.40,AF): G.inst(T1); rimw(G,.60,.32,q)
    R=P_('X_rleg_'+s); xr=sd*2.36; yr=-1.44; R.cyl((xr,yr,-1.70),.135,.52,ALU,30,bev=.012); R.torus((xr,yr,-1.47),.137,.010,GOLD,30,6); R.lathe([(.137,-1.96),(.10,-2.06),(.090,-2.10)],GOLD,26,c=(xr,yr,0),cap=False); R.tube([(sd*1.98,-1.20,-1.50),(xr,yr,-1.52)],.075,GRF,16,smoothn=0); R.tube([(sd*1.98,-1.20,-1.86),(xr,yr,-1.84)],.055,GRF,16,smoothn=0)
    M_=Part('A_gearm_r'+s,origin=(xr,yr,0)); GRS.append(M_); M_.cyl((0,0,-2.30),.082,.62,GOLD,24,bev=.006)
    G=Part('A_gear_r'+s,origin=(xr,yr,0)); GRS.append(G); G.cyl((0,0,AR+.24),.064,.50,CHR,20); G.box((0,0,AR),(.17,.16,.17),GOLD,.03,3); G.cyl((0,-.16,AR),.055,.40,'darkmetal',18,'y')
    with G.at(0,-.33,AR): G.inst(T2); rimw(G,.55,.32,-1)
# centre leg under the chin
YC=1.50; H=P_('X_cleg'); H.lathe([(.0,-1.60),(.20,-1.62),(.212,-1.70),(.212,-2.02),(.222,-2.03),(.222,-2.045)],'PLAIN_8f959b_.34_0',36,c=(0,YC,0)); H.torus((0,YC,-2.055),.214,.016,DRD,40,8); H.tube([(.05,YC-.30,-1.80),(.03,YC-.1,-1.76),(0,YC,-1.72)],.05,GRF,12)
A=Part('A_leg_a',origin=(0,YC,0)); GRS.append(A); A.lathe([(.195,-1.98),(.205,-2.08),(.205,-2.12),(.180,-2.42),(.176,-2.50),(.186,-2.505),(.186,-2.60),(.150,-2.615),(.150,-2.90),(.0,-2.90)],WT,40); A.torus((0,0,-2.615),.146,.008,BLK,32,6); A.torus((0,0,-2.90),.148,.018,DRD,36,8); A.cyl((0,.185,-2.36),.036,.035,BLK,18,'y',.006); A.box((0,.195,-2.40),(.11,.006,.012),RED,.001,1)
B2=Part('A_leg_b',origin=(0,YC,0)); GRS.append(B2); B2.cyl((0,0,-2.98),.078,.56,'PLAIN_17191c_.18_1',28); B2.lathe([(.082,-3.20),(.112,-3.21),(.116,-3.34),(.088,-3.36),(.088,-3.40)],WT,30,cap=False); B2.lathe([(.088,-3.395),(.15,-3.41),(.27,-3.455),(.305,-3.485),(.305,-3.535),(.29,-3.56),(.26,-3.565),(.25,-3.60),(.0,-3.62)],'PLAIN_dfe3e6_.42_0',48); B2.torus((0,0,-3.51),.304,.007,DRD,48,6)
# ================================================================ way down: sliding plate and steps out of the tray
TH=rad(48.5); PL=Part('A_plat',origin=(0,0,0)); GRS.append(PL); PL.box((-2.15,1.07,ZL-.040),(1.74,.66,.020),'tread#aab0b5',.003,1); PL.box((-2.15,1.388,ZL-.040),(1.74,.024,.034),YEL_,.005,1); [PL.box((x,1.07,ZL-.055),(.03,.62,.016),'steel',.002,1) for x in(-2.8,-2.1,-1.4)]
ST=Part('A_steps',origin=(-1.66,-.15,-1.50)); GRS.append(ST); S2_=Part('A_stepx',origin=(-1.66,-.15,-1.50)); GRS.append(S2_)
for p,w,a,b,ks,m in((ST,.66,-.02,1.46,(0,1,2,3),TG),(S2_,.58,1.24,2.80,(4,5,6),LG)):
    for s in(-1,1): p.box((s*(w/2-.012),(a+b)/2,0),(.022,b-a,.10),m,.004,1); p.box((s*(w/2-.012),(a+b)/2,.052),(.030,b-a,.008),YEL_ if p is ST else 'steel',.002,1)
    for k in ks: s_=(.31*k-.05)/sin(TH); p.box((0,s_+.02,0),(w-.05,.225,.026),'grate',.003,1,rot=(TH,0,0)); p.box((0,s_+.02+.105*cos(TH),.105*sin(TH)),(w-.05,.018,.034),YEL_,.003,1,rot=(TH,0,0))
[S2_.lathe([(.05,-.02),(.05,.02)],'rubber',14,axis='x',c=(s*.26,2.80,0)) for s in(-1,1)]
