"""The trades of AURELIA: clothes on rails, dummies, fitting rooms, tables of devices, fruit, books, instruments, furniture on show, work benches, robot arms that cook, seats under a dome, machines to train on, beds, planters. On top of hs.py; p is where a thing stands, a the way its front faces."""
from hs import *
SKN='PLAIN_d9d4cb_.45'; ACR='PLAIN_f4f6f6_.18'; BLK='PLAIN_15181b_.3_.3'; CLO=['PLAIN_2c4a63_.9','PLAIN_c2b59b_.9','PLAIN_7c2f2c_.9','PLAIN_39503f_.9','PLAIN_d9d7d0_.9','PLAIN_a9743c_.9','PLAIN_4b4458_.9','PLAIN_1f2326_.9','PLAIN_7f97a3_.9','PLAIN_b88b8b_.9']
LEAF=['PLAIN_4f7a3a_.7','PLAIN_6d9a48_.7','PLAIN_2f5c38_.7']
def garm(b,p,a,k,m,s=1.):
    """a garment on its hanger, seen from the side it faces (a); k 0 shirt, 1 coat, 2 trousers, 3 dress"""
    w,l={0:(.24,.68),1:(.27,1.02),2:(.18,1.0),3:(.22,1.12)}[k]; w*=s
    with b.at(p,Rz(a)): # y across the shoulders, z down from the hook
        b.rods([(0,0,-.09),(0,0,-.09)],[(0,-.20,-.17),(0,.20,-.17)],.006,STL,4)
        if k==2: P=[(-w,-.17),(w,-.17),(w*1.02,-l*.5),(w*.95,-l-.12),(.03,-l-.12),(0,-.52),(-.03,-l-.12),(-w*.95,-l-.12),(-w*1.02,-l*.5)]; parts=[A(P[0],P[1],P[2],P[3],P[4],P[5]),A(P[0],P[5],P[6],P[7],P[8])]
        else:
            f=1.45 if k==3 else 1.02; sl=.62 if k<2 else .22; parts=[A((-.07,-.10),(.07,-.10),(w*.86,-.17),(w*.80,-.42),(w*f,-l-.12),(-w*f,-l-.12),(-w*.80,-.42),(-w*.86,-.17))]+[A((e*w*.84,-.165),(e*(w+.075),-.24),(e*(w+.10),-.17-sl),(e*(w+.0),-.18-sl),(e*w*.80,-.42)) for e in(1,-1)]
        for Q in parts:
            if area(Q)<0: Q=Q[::-1]
            F=A(*[(.045,y,z) for y,z in Q]); B=F-A(.09,0,0); b.poly(F,m); b.poly(B,m,True); n=len(Q); [b.add([B[i],B[(i+1)%n],F[(i+1)%n],F[i]],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],m) for i in range(n)]
def rail_(b,q,p,a,L=1.8,two=False,k=None,h=1.62):
    """a bar with clothes on hangers, along y"""
    with b.at(p,Rz(a)):
        for z in((h,) if not two else (h+.36,.98)):
            b.rod((0,-L/2,z),(0,L/2,z),.016,BRS,8)
            if q==0:
                r=b.r; y=-L/2+.09; c=int(r.integers(10)); kk=int(r.integers(4)) if k is None else k
                while y<L/2-.06:
                    if r.random()<.2: c=int(r.integers(10)); kk=int(r.integers(4)) if k is None else k; y+=.04
                    garm(b,(0,y,z-.01),pi/2+r.uniform(-.12,.12),kk if not two else 0,CLO[c],r.uniform(.92,1.06)); y+=.085
            elif q==1: b.boxes([(0,0,z-.45)],[(.42,L-.1,.72)],CLO[int(abs(p[0]*3+p[1]))%10])
        b.rods([(0,s*L/2,0) for s in(1,-1)],[(0,s*L/2,h+(.36 if two else 0)) for s in(1,-1)],.018,BRS,8); b.boxes([(0,s*L/2,.015) for s in(1,-1)],[(.5,.05,.03)],BRS); b.col((0,0,.8),(.5,L+.06,1.6))
def dummy(b,q,p,a,c=0,coat=True):
    """a figure without a face that wears the season"""
    if q==2: return
    n=14 if q==0 else 7
    with b.at(p,Rz(a)):
        b.lathe([(.20,0),(.19,.015),(.02,.03)],STL,n); b.rod((0,0,.02),(0,0,.9),.012,STL,6); m=CLO[c%10]; m2=CLO[(c+4)%10]
        rg=lambda P,mt: b.sheet(np.stack([np.column_stack([x+rx*np.cos(t:=np.linspace(0,2*pi,n+1)),y+ry*np.sin(t),np.full(n+1,z)]) for x,y,z,rx,ry in P]),mt,None,True,away=(P[0][0],P[0][1],(P[0][2]+P[-1][2])/2))
        for s in(1,-1): rg([(0,s*.10,.06,.05,.04),(.01,s*.10,.30,.062,.058),(0,s*.10,.52,.062,.06),(0,s*.095,.80,.085,.085),(0,s*.08,.95,.10,.09)],m2); b.boxes([(.05,s*.10,.035)],[(.24,.09,.07)],BLK,bev=.02)
        rg([(0,0,.84 if coat else .92,.15,.215),(0,0,1.0,.125,.18),(0,0,1.14,.115,.165),(.01,0,1.32,.13,.20),(0,0,1.44,.10,.19),(0,0,1.50,.06,.08)],m); rg([(0,0,1.48,.045,.05),(0,0,1.58,.04,.045)],SKN); rg([(.005,0,1.57,.055,.05),(.015,0,1.64,.085,.07),(.01,0,1.72,.09,.075),(0,0,1.79,.06,.055),(0,0,1.81,.01,.01)],SKN)
        for s in(1,-1): J=A((0,s*.19,1.42),(-.02,s*.25,1.18),(.05,s*.25,.95)); b.rods(J[:-1],J[1:],[.055,.045],m,n); b.lathe([(0,-.045),(.035,-.02),(.035,.03),(0,.045)],SKN,8,(.06,s*.25,.90))
        b.col((0,0,.9),(.4,.5,1.8))
def fitting(b,q,p,a,n=3):
    """cabins to try things on: curtain, mirror, stool, hook"""
    with b.at(p,Rz(a)):
        for i in range(n+1): y=(i-n/2)*1.35; b.boxes([(.75,y,1.15)],[(1.5,.06,2.3)],WLT); b.col((.75,y,1.15),(1.5,.08,2.3))
        b.rod((1.48,-n*.675,2.26),(1.48,n*.675,2.26),.018,BRS,8)
        for i in range(n):
            y=(i-n/2+.5)*1.35; b.boxes([(.02,y,1.1)],[(.02,.8,1.9)],MIR); b.boxes([(.02,y,2.10)],[(.04,.8,.03)],WHT)
            if q==0:
                op=.35 if i==1 else .98; u=np.linspace(0,1,26); Y=y-.62+u*1.24*op; X=1.48+.045*np.sin(u*24); [b.sheet(np.stack([np.column_stack([X,Y,np.full(26,z)]) for z in(.06,2.24)]),CLO[2],None,True,flip=f) for f in(False,True)]; b.lathe([(.17,0),(.17,.42),(.15,.45),(0,.45)],WD,14,(.45,y+.35,0)); b.rods([(.04,y-.5,1.7)],[(.12,y-.5,1.72)],.012,BRS,6); garm(b,(.13,y-.5,1.66),0.,(i*2)%4,CLO[(i*3+1)%10]) if i!=1 else None
def show(b,q,p,a,L=2.4,k=0):
    """a table of devices to try: 0 slates and headsets, 1 small flying machines, 2 projectors and lamps, 3 instruments"""
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.90)],[(1.0,L,.05)],WLT,bev=.012); b.boxes([(0,s*(L/2-.25),.44) for s in(1,-1)],[(.7,.06,.87)],W2); b.boxes([(0,0,.865)],[(.9,L-.1,.012)],WHT); b.col((0,0,.45),(1.02,L+.02,.92))
        if q: return
        n=int(L/.6)
        for i in range(n):
            y=(i-(n-1)/2)*.58; j=(k+(i%2 if k<3 else 0)) if k!=0 else 0
            if j==0:
                if i%2==0: b.boxes([(.12,y,1.0)],[(.014,.30,.20)],DK,R=[Ry(-.5)],bev=.004); fx(b,'scr',(.131,y,1.004),0.,'slate',.28,.18,i); b.rod((.0,y,.925),(.09,y,.985),.012,STL,6)
                else:
                    b.lathe([(.05,0),(.05,.015),(.012,.02),(.012,.20),(0,.20)],STL,12,(.05,y,.925)); t=np.linspace(-.15*pi,1.15*pi,13); C=np.column_stack([np.full(13,.05),y+.085*np.cos(t),1.10+.085*np.sin(t)]); b.rods(C[:-1],C[1:],.010,ACR,6); b.boxes([(.05,y+s*.083,1.065) for s in(1,-1)],[(.07,.03,.09)],BLK,bev=.014)
            elif j==1: # a small flying machine with four rings
                b.boxes([(0,y,1.02)],[(.16,.10,.05)],ACR,bev=.02); b.rods([(0,y,1.02)]*4,[(sx*.13,y+s*.13,1.03) for sx in(1,-1) for s in(1,-1)],.010,DK,6); [b.lathe([(.075,0),(.082,.0),(.082,.03),(.075,.03),(.075,0)],OCH if i%2 else TEA,16,(sx*.13,y+s*.13,1.015)) for sx in(1,-1) for s in(1,-1)]; [b.boxes([(sx*.13,y+s*.13,1.032)],[(.13,.016,.004)],DK,R=[Rz(1.+sx+s)]) for sx in(1,-1) for s in(1,-1)]; b.rods([(0,y,.925)],[(0,y,1.0)],.008,STL,6); b.boxes([(.085,y,1.015)],[(.01,.04,.02)],GLB)
            elif j==2: b.lathe([(.07,0),(.075,.02),(.06,.10),(.05,.12),(.045,.12),(0,.10)],ACR,18,(0,y,.925)); b.lathe([(.045,.0),(.02,.02),(0,.022)],CYA,14,(0,y,1.03)); b.lathe([(.10,0),(.13,.06),(.10,.12),(0,.14)],WRM if i%4 else CYA,16,(-.28,y+.2,.925))
            elif j==3: # a small telescope on three legs, a globe of glass
                if i%2: b.rods([(0,y,1.12)]*3,[(.12*math.cos(t),y+.12*math.sin(t),.925) for t in(0,2.1,4.2)],.009,BRS,6); b.rod((-.16,y,1.10),(.18,y,1.24),.032,ACR,14,cap=True); b.rod((.18,y,1.24),(.215,y,1.254),.040,BRS,14,cap=GLB); b.rod((-.16,y,1.10),(-.20,y,1.084),.018,DK,10,cap=True)
                else: b.lathe([(.07,0),(.07,.02),(.02,.03),(.015,.07),(0,.07)],BRS,14,(0,y,.925)); t=np.linspace(0,pi,11); b.lathe(np.column_stack([.085*np.sin(t),-.085*np.cos(t)])[::1],['PLAIN_3a6fa8_.25','PLAIN_b8452f_.4','PLAIN_d8d6cf_.3'][i%3],18,(0,y,1.085),sharp=False); b.rods([(0,y-.10,1.0),(0,y+.10,1.17)],[(0,y-.10,1.17),(0,y-.10,1.17)],.004,BRS,5)
def fruit(b,q,p,a,L=2.4,seed=0):
    """a stepped stand of crates full of fruit and greens"""
    with b.at(p,Rz(a)):
        r=np.random.default_rng(seed); K=[('PLAIN_c23a2a_.35',.037,0),('PLAIN_d98a2b_.5',.040,0),('PLAIN_7fae3a_.4',.036,0),('PLAIN_e2c23c_.4',.034,0),('PLAIN_7a3b7e_.4',.022,0),('PLAIN_4f7a3a_.7',.06,1),('PLAIN_d9d3c0_.6',.034,0),('PLAIN_c9552d_.5',.024,2),('PLAIN_b3324b_.4',.018,0),('PLAIN_6d9a48_.7',.07,1)]
        b.boxes([(-.06,0,.24)],[(1.18,L,.46)],WD,bev=.01); b.boxes([(-.30,0,.60)],[(.70,L,.28)],WD); b.col((0,0,.4),(1.3,L+.04,.8))
        n=int(L/.6); 
        for t in range(2 if q<2 else 0):
            for i in range(n):
                y=(i-(n-1)/2)*L/n; x=(.24,-.34)[t]; z=(.47,.75)[t]; w=L/n-.03; R=Ry(.16); m,s,k=K[(i*3+t*5+seed)%10]
                with b.at((x,y,z),R):
                    b.boxes([(0,0,.012),(.27,0,.06),(-.27,0,.06),(0,w/2-.01,.06),(0,-w/2+.01,.06)],[(.56,w,.02),(.02,w,.12),(.02,w,.12),(.56,.02,.12),(.56,.02,.12)],WLT)
                    if q: b.boxes([(0,0,.09)],[(.5,w-.04,.08)],m); continue
                    s=max(s,.026); nx=max(2,int(.50/(2*s*1.04))); ny=max(2,int((w-.05)/(2*s*1.04)))
                    for u in range(nx):
                        for v in range(ny):
                            c=((u-(nx-1)/2)*2*s*1.04+r.uniform(-.004,.004),(v-(ny-1)/2)*2*s*1.04,.085+r.uniform(-.006,.010))
                            if k==0: b.lathe([(s*.8,-s*.6),(s,0),(s*.72,s*.7),(0,s*.88)],m,6,c,Rx(r.uniform(-.4,.4)),sharp=False)
                            elif k==1: [b.lathe([(s*.2,-s*.4),(s*(.95-.22*j),-.01+.02*j),(s*(1.05-.3*j),s*.5+.01*j)],LEAF[(u+j)%3],7,c,Rz(j*.5)) for j in range(3)]
                            else: b.rod((c[0]-.05,c[1],c[2]),(c[0]+.06,c[1],c[2]+.01),s*.9,m,6,r2=s*.25)
                b.boxes([(x+.33*(1 if t==0 else .9),y,z+.03)],[(.012,.20,.09)],DK) if q==0 else None
L1_,L2_,L3_=.52,.46,.16
def arm(b,q,p,a,h=.9,mode='hob',pose=(.5,1.1,.6)):
    """a jointed arm on a post. The post stays with the house; upper arm, fore arm and head are AR0..2, which the game moves (cooks.ts). mode: hob, pass, show"""
    if q==2: return
    n=18 if q==0 else 8; fx(b,'arm',p,a,h,mode)
    with b.at(p,Rz(a)):
        b.lathe([(.15,0),(.15,.04),(.10,.075),(.10,h-.10),(.115,h-.08),(.115,h-.02),(0,h-.02)],ACR,n); q==0 and b.lathe([(.117,h-.062),(.117,h-.044)],CYA,n); b.col((0,0,h/2),(.26,.26,h))
        if arg('shot'):
            s,e,w=pose; T=np.eye(3); c=A(0,0,h+.08)
            for k,(L,t) in enumerate(((L1_,s),(L2_,e),(L3_,w))):
                T=T@Ry(t)
                with b.at(c,T): arm_part(b,q,k)
                c=c+T@A(0,0,L)
def arm_part(b,q,k):
    """one link: its joint in the origin, axle along y, the link along z"""
    n=(22,10,6)[q]; r=(.080,.066,.050)[k]; b.rod((0,-r*1.2,0),(0,r*1.2,0),r,DK,n,cap=True); q<2 and b.rod((0,-r*1.26,0),(0,r*1.26,0),r*.55,CYA,n//2,cap=True)
    if k==0: b.lathe([(.090,-.08),(.090,-.03),(.066,.0)],DK,n) if q<2 else None
    if k<2:
        L=(L1_,L2_)[k]; r0,r1=((.060,.050),(.047,.037))[k]; b.lathe([(r*.9,.04),(r0*1.12,.09),(r0,.14),(r1,L-.12),(r1*1.15,L-.07),(r1*.9,L-.04)],ACR,n,sharp=False); q==0 and b.lathe([(r0*1.07,.17),(r0*1.07,.186)],['EMIT_ff9a3c_2','EMIT_3fd6c0_2'][k],n); q==0 and b.rods([(-r0*1.05,.03,.12),(-r0*1.05,-.03,.12)],[(-r1*1.1,.03,L-.10),(-r1*1.1,-.03,L-.10)],.007,BLK,6); return
    # the head: a hub with three tools, so that four arms have twelve hands
    b.lathe([(.034,.03),(.034,.09),(.058,.11),(.058,.135),(0,.14)],ACR,n,sharp=False); q==0 and b.lathe([(.0585,.116),(.0595,.122),(.0585,.128)],CYA,n)
    for i in range(3):
        t=i*2*pi/3; c=A(.040*math.cos(t),.040*math.sin(t),.135); d=nrm(A(.42*math.cos(t),.42*math.sin(t),1.)) if i else A(0,0,1); e=c+d*.12; b.rod(c,e,.007,STL,8 if q==0 else 4)
        if q: continue
        v=nrm(np.cross(d,A(0,0,1)+A(.1,.2,0)));
        if i==0: [b.rods([e+s*v*.004,e+s*v*.026+d*.03],[e+s*v*.026+d*.03,e+s*v*.012+d*.075],.006,DK,6) for s in(1,-1)]
        elif i==1: # a small ladle
            X=np.stack([v,np.cross(d,v),d],1); b.lathe([(.034*math.cos(u),.030-.030*math.sin(u)) for u in np.linspace(0,pi/2,6)],STL,14,e,X,sharp=False); b.lathe([(.032*math.cos(u),.030-.028*math.sin(u)) for u in np.linspace(0,pi/2,6)][::-1],STL,14,e,X,sharp=False)
        else: # a whisk
            X=np.stack([v,np.cross(d,v),d],1)
            for k_ in range(4): u=np.linspace(0,pi,9); f=k_*pi/4; W_=np.column_stack([.022*np.sin(u)**.8*np.cos(f)*np.where(u<pi/2,1,1),.022*np.sin(u)**.8*np.sin(f),.085*np.sin(u/2)]); W2_=W_*A(-1,-1,1); [b.rods((e+w_@X.T)[:-1],(e+w_@X.T)[1:],.0014,STL,3) for w_ in(W_,W2_)]
def kitchen(b,q,p,a,L=5.,arms=2):
    """an open kitchen: hobs under a hood, sink, cold drawers, pass; cooks are arms"""
    with b.at(p,Rz(a)):
        b.boxes([(-.36,0,.44)],[(.72,L,.86)],STL,bev=.01); b.boxes([(-.36,0,.89)],[(.76,L+.04,.04)],STL,bev=.008); b.col((-.36,0,.5),(.76,L+.04,1.)); b.boxes([(-.36,0,2.42)],[(.86,L*.62,.46)],STL,bev=.03); b.boxes([(-.36,0,3.1)],[(.36,.5,1.1)],STL); b.boxes([(-.36,0,2.18)],[(.7,L*.58,.02)],WRM)
        if q: return
        for y in np.arange(-L*.28,L*.29,.42): b.lathe([(.13,0),(.13,.006),(.10,.006),(.10,.002)],DK,18,(-.42,y,.912)); b.lathe([(.075,.008),(.085,.008)],'EMIT_ff7a30_3',18,(-.42,y,.912),flip=True)
        for i,y in enumerate(np.arange(-L*.28,L*.29,.84)): b.lathe([(.10,0),(.125,.015),(.13,.10),(.122,.10),(.115,.02),(0,.02)],STL if i%2 else DK,18,(-.42,y,.925)); b.rod((-.30,y,1.0),(-.06,y+.06,1.03),.012,DK,6); b.lathe([(.112,.06),(0,.065)],['PLAIN_c9552d_.4','PLAIN_d6a53a_.4','PLAIN_6d9a48_.5'][i%3],14,(-.42,y,.925),flip=True)
        b.boxes([(-.36,L*.42,.905)],[(.42,.5,.02)],DK); b.rods([(-.62,L*.42,.9),(-.62,L*.42,1.22)],[(-.62,L*.42,1.22),(-.38,L*.42,1.20)],.016,STL,8); [b.boxes([(.004,y,.62)],[(.012,.54,.24)],W2,bev=.006) for y in np.arange(-L/2+.4,L/2-.2,.6)]; [b.boxes([(.02,y,.70)],[(.02,.4,.016)],DK) for y in np.arange(-L/2+.4,L/2-.2,.6)]
        for i in range(6): b.lathe([(.09,0),(.13,.02),(.125,.02),(0,.008)],CER,16,(-.20,-L*.42,.915+i*.012))
        [arm(b,q,(-.70,(i-(arms-1)/2)*L*.34,.9),0.,.35,'near',((.55,1.25,.9),(.2,1.7,.8),(.8,1.0,1.0))[i%3]) for i in range(arms)]
def bench_(b,q,p,a,L=2.6,s=0):
    """a work bench with a tool wall, a vice, a job half done"""
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.88)],[(.80,L,.07)],WD,bev=.012); b.boxes([(0,e*(L/2-.3),.42) for e in(1,-1)],[(.68,.5,.84)],TEA,bev=.01); b.boxes([(-.43,0,1.62)],[(.04,L,1.3)],W2); b.boxes([(-.36,0,2.30)],[(.14,L,.05)],WHT); b.col((0,0,.48),(.82,L,.96)); b.col((-.44,0,1.2),(.06,L,2.4)); fx(b,'use',(.85,0,0),pi,'bench',s)
        if q: return
        r=np.random.default_rng(s); [b.boxes([(.348,e*(L/2-.3),z)],[(.014,.44,.20)],STL,bev=.004) for e in(1,-1) for z in(.2,.44,.68)]
        for i in range(16): y=-L/2+.18+i*(L-.36)/15; h=r.uniform(.16,.42); b.boxes([(-.395,y,1.95-h/2)],[(.02,.028,h)],[STL,DK,COP][i%3]); b.boxes([(-.39,y,1.95-h-.05)],[(.034,.036,.12)],[OCH,TEA,'PLAIN_b8452f_.5'][i%3],bev=.01)
        b.boxes([(-.36,y,1.22) for y in np.arange(-L/2+.2,L/2-.1,.24)],[(.12,.20,.12)],OCH if s%2 else TEA,bev=.01); b.boxes([(.18,L*.32,.98)],[(.20,.14,.10)],DK,bev=.015); b.rod((.18,L*.32-.02,1.0),(.40,L*.32-.02,1.0),.012,STL,8)
        if s%3==0: b.rod((-.05,-.35,1.02),(-.05,.25,1.02),.10,STL,18,cap=True); [b.lathe([(.125,0),(.125,.03),(.10,.03)],COP,18,(-.05,-.35+i*.14,1.02),Rx(pi/2)) for i in range(5)]
        elif s%3==1: b.boxes([(0,-.1,1.02)],[(.34,.46,.20)],W2,bev=.03); b.boxes([(0,-.1,1.125)],[(.26,.36,.012)],'PLAIN_2f5c38_.4'); b.boxes([(r.uniform(-.1,.1),-.1+r.uniform(-.15,.15),1.14) for _ in range(12)],[(.03,.05,.02)],DK); b.rods([(.1,.0,1.13)],[(.25,.35,.94)],.006,'PLAIN_b8452f_.5',5)
        else: arm(b,q,(-.05,-.1,.915),.6,.25,'show',(.3,1.2,.9))
def bed_(b,q,p,a,w=1.5,c=0):
    """a made bed, head at -x"""
    with b.at(p,Rz(a)): b.boxes([(0,0,.20)],[(2.1,w+.1,.24)],WD,bev=.02); b.boxes([(-1.06,0,.55)],[(.08,w+.2,.9)],WD,bev=.02); b.boxes([(0,0,.40)],[(2.0,w,.20)],LIN,bev=.05); b.boxes([(.32,0,.46)],[(1.34,w+.06,.18)],CLO[c%10],bev=.06); b.boxes([(-.72,s*w*.25,.56) for s in(1,-1)] if w>1.2 else [(-.72,0,.56)],[(.42,.62,.14)],'PLAIN_f1f1ec_.8',bev=.06); b.col((0,0,.3),(2.2,w+.1,.6)); b.col((-1.06,0,.5),(.1,w+.2,1.))
def standlamp(b,q,p,m=LIN):
    if q==2: return
    n=16 if q==0 else 7; b.lathe([(.16,0),(.15,.02),(.012,.03)],DK,n,p); b.rod((p[0],p[1],p[2]+.02),(p[0],p[1],p[2]+1.45),.011,BRS,6); b.lathe([(.22,1.36),(.14,1.66)],m,n,p); b.lathe([(.13,1.40),(.10,1.6),(0,1.6)],WRM,n,p,flip=True)
def rug(b,q,p,a,w,l,m,m2=None):
    if q==2: return
    with b.at(p,Rz(a)): b.boxes([(0,0,.008)],[(w,l,.016)],m); m2 and q==0 and b.boxes([(0,s*(l/2-.16),.0175) for s in(1,-1)]+[(s*(w/2-.16),0,.0175) for s in(1,-1)],[(w-.24,.05,.004)]*2+[(.05,l-.24,.004)]*2,m2)
def crates(b,q,p,a,n=3,s=0):
    r=np.random.default_rng(s)
    with b.at(p,Rz(a)):
        z=0
        for i in range(n): w,d,h=r.uniform(.7,.9),r.uniform(.5,.7),r.uniform(.34,.5); b.boxes([(0,0,z+h/2)],[(w,d,h-.02)],[WD,TEA,OCH,W2][int(r.integers(4))],R=[Rz(r.uniform(-.12,.12))],bev=.02); z+=h
        b.col((0,0,z/2),(.9,.7,z))
def ficus(b,p,s=1.,z=0.): tree(p[0],p[1],p[2]+z,int(abs(p[0]*7+p[1]*3))%3,.55*s)
def meet(b,q,p,a,L=3.6,n=8):
    """a long table with chairs all round and a screen at its end"""
    with b.at(p,Rz(a)):
        P=ell(.62,L/2,28,p=2.8); b.prism(P,.71,.75,WLT); b.boxes([(0,s*L*.25,.36) for s in(1,-1)],[(.5,.10,.71)],DK,bev=.01); b.cols.append(('prism',turn(P,ta(b,0.))+tp(b,(0,0,0))[:2],tp(b,(0,0,0))[2],tp(b,(0,0,0))[2]+.76)); k=n//2
        for s in(1,-1):
            for i in range(k): chair(b,q,(s*.98,(i-(k-1)/2)*(L-.7)/max(1,k-1),0),0. if s<0 else pi,STL,GRV)
        q==0 and [b.boxes([(s*.36,(i-(k-1)/2)*(L-.7)/max(1,k-1),.758)],[(.21,.29,.006)],[CER,DK][i%2]) for s in(1,-1) for i in range(k)]
def slabh(b,P,H,z,th,top,bot=W2,edge=W,hedge=None):
    """a floor with holes: upper side, ceiling below, edges all round, and what carries people"""
    hole(b,P,H,z,top); hole(b,P,H,z-th,bot,True); wall(b,P,z-th,z,edge); [wall(b,np.asarray(h)[::-1],z-th,z,hedge or edge) for h in H]; b.cols.append(('holed',P,[np.asarray(h) for h in H],z))
def shelf(b,q,p,a,shop,i): q==0 and fx(b,'use',p,a,'shelf',shop,i)
def rackS(b,q,p,a,shop,i,L=4.4,h=1.6,n=4,kind=0,both=True,**k):
    """a shelf unit that sells"""
    rack(b,q,p,a,L,h,n,kind,both,**k)
    with b.at(p,Rz(a-pi/2)): [shelf(b,q,(x,s*(.95 if both else .8),0),-s*pi/2,shop,i) for x in((-L/4,L/4) if L>2.6 else (0,)) for s in((1,-1) if both else (1,))]
def front_(b,q,p0,p1,z,h,name,doors=(.5,),w=2.6,m=DK,bay=1.9,sign=5.2,gl=True,band=.9):
    """a shop front from p0 to p1 seen from the right hand side when walking from one to the other... glass with sliding doors at shares of its length, a name above"""
    p0,p1=A(*p0),A(*p1); L=np.linalg.norm(p1-p0); a=math.atan2(p1[1]-p0[1],p1[0]-p0[0])
    with b.at((*p0,z),Rz(a)):
        if gl: glasswall(b,q,(0,0),(L,0),0,h-band,bay,1,m,.08,cut=[(d*L-w/2-.12,d*L+w/2+.12,2.86) for d in doors])
        for d in doors:
            if gl: sdoor(b,q,(d*L,0,0),-pi/2,w,2.6,0,m)
        b.boxes([(L/2,0,h-band/2)],[(L,.34,band)],m); b.col((L/2,0,h-band/2),(L,.34,band)); label(b,q,(L/2,-.18,h-band/2),-pi/2,name,sign,.62,m); q<2 and b.boxes([(L/2,-.19,h-band+.03)],[(L-.2,.03,.03)],WRM)
