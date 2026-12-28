"""What stands inside the public buildings of AURELIA: counters, coffee machines, shelves full of goods, beds, basins, lockers, work places, sofas. On top of hf.py: p is where a thing stands, a the way its front faces.
q 0 close by, 1 across the street, 2 far away (hardly anything)."""
from hf import *
PAL=['PLAIN_b8452f_.5','PLAIN_d6a53a_.5','PLAIN_3f7f5a_.5','PLAIN_3a6fa8_.5','PLAIN_d8d6cf_.5','PLAIN_7a4a86_.5','PLAIN_c98b3a_.5','PLAIN_2f4a5c_.5','PLAIN_9cb8b0_.5','PLAIN_e3c9a8_.5']
WLT='MEGA_c39a6a_.5_0_o'; BRS='PLAIN_b9975a_.3_.9'; MIR='PLAIN_dfe8ea_.04_1'; CER='PLAIN_f1f1ec_.12'; MRB='MEGA_dedbd2_.16_0_z'; COP='PLAIN_a8633c_.28_.95'; GRV='PLAIN_4b5a4a_.85'; RSE='PLAIN_a65a4e_.85'; SND='PLAIN_c9bda6_.85'
def label(b,q,p,a,text,w=1.6,h=.34,m=DK): plate(b,q,p,a,w,h,'label',text,m)
BULK=[1.]
def goods(b,q,x0,x1,y,z,h,d,kind=0,fill=.93):
    """one shelf board of goods from x0 to x1, their backs at y, standing on z, up to h high, d deep"""
    if q: return
    r=b.r; x=x0
    while x<x1-.05:
        m=PAL[int(r.integers(len(PAL)))]; k=int(r.integers(3,7)); s=r.random()
        if kind==0: w=r.uniform(.07,.17)*BULK[0]; hh=min(h,r.uniform(.12,.30)*(1+.3*(BULK[0]>1))); dd_=d*.8
        elif kind==1: w=r.uniform(.022,.05); hh=min(h,r.uniform(.18,.27)); dd_=.15; k=int(r.integers(6,14)) # books
        elif kind==2: w=.078 if BULK[0]==1 else .105; hh=min(h,r.uniform(.17,.29)); dd_=d*.8 # bottles
        else: w=r.uniform(.24,.42); hh=min(h,r.uniform(.05,.14)); dd_=d*.85; k=int(r.integers(1,4)) # folded cloth
        n=0; C=[];S=[]
        for _ in range(k):
            if x+w>x1: break
            if r.random()<fill:
                hv=hh*(r.uniform(.86,1.) if kind==1 else 1.); C.append((x+w/2,y+dd_/2+(r.uniform(0,.03) if kind!=1 else 0),z+hv/2)); S.append((w-.008,dd_,hv))
            x+=w; n+=1
        if not C: 
            if not n: break
            continue
        if kind==2:
            for c,s_ in zip(C,S): u=w/.078; b.lathe([(.034*u,0),(.034*u,s_[2]*.62),(.014*u,s_[2]*.8),(.012*u,s_[2])] if BULK[0]>1 else [(.034,0),(.034,s_[2]*.62),(.013,s_[2]*.8),(.013,s_[2]),(0,s_[2])],m,5 if BULK[0]>1 else 7,(c[0],c[1],z))
        elif kind==1:
            for c,s_ in zip(C,S): b.boxes([c],[s_],PAL[int(r.integers(len(PAL)))],skip=((2,-1),(1,-1),(1,1)) if False else ((2,-1),))
        else: b.boxes(C,S,m,skip=((2,-1),)); s>.4 and kind==0 and b.boxes([(c[0],c[1]+s_[1]/2+.002,c[2]) for c,s_ in zip(C,S)],[(s_[0]*.7,.003,s_[2]*.4) for s_ in S],PAL[4])
def rack(b,q,p,a,L=3.,h=1.7,n=4,kind=0,both=True,m=W2,d=.42,top=True,wood=False):
    """a shelf unit, open to its front (and its back); goods on every board"""
    with b.at(p,Rz(a-pi/2)): # x along the shelf, +y the front
        D=d*(2 if both else 1); y0=-D/2; b.boxes([(0,0 if both else y0+.015,h/2)],[(L,.03,h)],m if not wood else WD); b.boxes([(s*(L/2+.02),0,h/2) for s in(1,-1)],[(.04,D+.02,h)],W if not wood else WD); b.boxes([(0,0,.07)],[(L,D,.14)],DK)
        for i in range(n):
            z=.16+(h-.26)*i/n
            b.boxes([(0,0,z)],[(L,D,.025)],LIN if not wood else WLT); q==0 and b.boxes([(0,s*(D/2+.004),z) for s in((1,-1) if both else (1,))],[(L,.012,.05)],WHT if i%2==0 and False else STL)
            hh=(h-.26)/n-.05; goods(b,q,-L/2+.03,L/2-.03,.03 if both else y0+.05,z+.013,hh,d-.06,kind)
            if both and not q:
                with b.at((0,0,0),Rz(pi)): goods(b,q,-L/2+.03,L/2-.03,.03,z+.013,hh,d-.06,kind)
        if top and q==0: b.boxes([(0,0,h+.02)],[(L+.06,D+.04,.05)],W if not wood else WD)
        b.col((0,0,h/2),(L+.08,D+.04,h))
def cooler(b,q,p,a,L=3.6,h=2.1):
    """a wall of cold shelves behind glass doors"""
    with b.at(p,Rz(a-pi/2)):
        b.boxes([(0,-.38,h/2)],[(L,.06,h)],LIN); b.boxes([(s*(L/2-.03),0,h/2) for s in(1,-1)]+[(0,0,h-.06),(0,0,.12)],[(.06,.8,h)]*2+[(L,.8,.12),(L,.8,.24)],DK); n=round(L/.9)
        if q==0:
            for i in range(5): z=.27+i*.34; b.boxes([(0,-.05,z)],[(L-.12,.58,.015)],STL); goods(b,q,-L/2+.08,L/2-.08,-.32,z+.01,.30,.56,2 if i in(1,2) else 0)
            b.boxes([(0,.25,h-.14)],[(L-.12,.05,.03)],WHT); b.boxes([(-L/2+L*i/n,.38,h/2+.05) for i in range(n+1)],[(.04,.05,h-.3)],STL); b.boxes([(-L/2+L*(i+.12)/n,.42,1.15) for i in range(n)],[(.02,.03,.5)],STL)
        b.sheet(A([(-L/2,.38,.24),(-L/2,.38,h-.12)],[(L/2,.38,.24),(L/2,.38,h-.12)]),GL,None,False); b.col((0,0,h/2),(L,.84,h))
def till(b,q,p,a):
    """a place to pay: customers stand in front (+a)"""
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.46)],[(.72,2.3,.92)],W2,bev=.03); b.boxes([(0,0,.94)],[(.80,2.4,.05)],STO,bev=.01)
        if q==0: b.boxes([(0,-.55,.972)],[(.46,1.1,.012)],RUB); b.boxes([(.0,.45,1.03)],[(.24,.30,.12)],DK,bev=.02); b.boxes([(-.05,.45,1.20)],[(.03,.03,.24)],STL); b.boxes([(-.02,.45,1.36)],[(.03,.42,.28)],DK,bev=.01); fx(b,'scr',(-.002,.45,1.36),0.,'till',.38,.24); b.boxes([(.31,.95,1.05)],[(.10,.16,.05)],DK,bev=.01,R=[Ry(.5)]); b.boxes([(.362,0,.12)],[(.012,2.1,.04)],CYA)
        b.col((0,0,.6),(.8,2.4,1.2)); fx(b,'use',(.85,.3,0),pi,'till'); npc(b,(-.75,.2,0),0.,'till')
# ------------------------------------------------ cafe and kitchen
def coffee(b,q,p,a):
    """a machine for coffee: two groups, cups on the roof; stands on a counter"""
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.24)],[(.46,.80,.30)],STL,bev=.03); b.boxes([(-.02,0,.42)],[(.44,.78,.05)],COP,bev=.01); b.boxes([(.05,0,.05)],[(.52,.76,.08)],DK,bev=.02)
        if q==0:
            for y in(-.22,.22): b.rod((.24,y,.24),(.24,y,.14),.036,STL,12,cap=True); b.rod((.24,y,.15),(.42,y,.13),.014,DK,8); b.lathe([(.020,0),(.034,.05),(.032,.05),(.018,.004),(0,.004)],CER,14,(.24,y,.092))
            for y in(-.37,.37): b.rod((.20,y,.34),(.30,y,.12),.007,STL,6)
            b.lathe([(.035,0),(.035,.012),(0,.012)],'PLAIN_f4f4ee_.3',16,(.232,0,.27),Ry(pi/2))
            for i in range(7): b.lathe([(.022,0),(.040,.052),(.038,.052),(.02,.006),(0,.006)],CER,10,(-.10+.11*(i%2),-.32+i*.105,.446))
def pastry(b,q,p,a,L=1.6):
    """a glass case of cakes on a counter"""
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.02)],[(.50,L,.04)],STL,bev=.01); b.sheet(A([(.25,-L/2,.04),(.25,-L/2,.20),(.10,-L/2,.42),(-.24,-L/2,.42)],[(.25,L/2,.04),(.25,L/2,.20),(.10,L/2,.42),(-.24,L/2,.42)]),GL,None,False); [b.poly([(.25,s*L/2,.04),(.25,s*L/2,.20),(.10,s*L/2,.42),(-.24,s*L/2,.42),(-.24,s*L/2,.04)],GL,s<0) for s in(1,-1)]
        if q==0:
            b.boxes([(-.06,0,.22)],[(.30,L-.04,.010)],GL); b.boxes([(-.02,0,.405)],[(.03,L-.06,.012)],WRM); r=b.r
            for z,x in((.045,0.),(.228,-.06)):
                for i in range(int(L/.13)):
                    y=-L/2+.10+i*.13; k=(i//3+int(z*20))%4
                    if k==0: b.lathe([(.045,0),(.050,.025),(.042,.045),(0,.052)],'PLAIN_b5793c_.6',10,(x,y,z))
                    elif k==1: b.boxes([(x,y,z+.028)],[(.10,.075,.055)],'PLAIN_5b3524_.5',bev=.006); b.boxes([(x,y,z+.060)],[(.098,.073,.010)],'PLAIN_efe0c8_.5')
                    elif k==2: t=np.linspace(0,2*pi,9); c=np.column_stack([x+.032*np.cos(t),y+.032*np.sin(t),np.full(9,z+.020)]); b.rods(c[:-1],c[1:],.018,'PLAIN_c98a4a_.5',6)
                    else: b.lathe([(.032,0),(.042,.035),(.046,.050),(.03,.068),(0,.074)],'PLAIN_7d4630_.7',9,(x,y,z))
def cafe(b,q,p,a,L=6.4,name='First Cup',depth=3.6):
    """a bar one orders at (front +a), with its back wall of shelves, machines, sink, oven and boards. Behind it there is room for two people"""
    with b.at(p,Rz(a)):
        desk(b,q,(0,0,0),0.,L,WLT,MRB); x=-depth; b.boxes([(x+.10,0,1.45)],[(.20,L+1.2,2.9)],WDK); b.col((x+.10,0,1.45),(.24,L+1.2,2.9)); b.boxes([(x+.52,0,.45)],[(.62,L+.8,.90)],W2,bev=.02); b.boxes([(x+.52,0,.92)],[(.66,L+.84,.05)],MRB); b.col((x+.52,0,.47),(.66,L+.84,.95))
        for s in(1,-1): b.boxes([(-depth/2-.1,s*(L/2+.6),.52)],[(depth-.4,.12,1.04)],WLT) if s>0 else None
        b.col((-depth/2-.1,L/2+.6,.55),(depth-.4,.14,1.1)); b.boxes([(-.2,0,2.72)],[(.9,L+1.2,.22)],WDK,bev=.02); b.boxes([(x/2,s*(L/2+.56),2.78) for s in(1,-1)],[(depth,.10,.10)],DK); b.rods([(-.2,s*(L/2+.4),2.83) for s in(1,-1)],[(-.2,s*(L/2+.4),4.4) for s in(1,-1)],.02,DK,6)
        if q: return
        coffee(b,q,(x+.55,-L*.28,.945),0.); coffee(b,q,(x+.55,-L*.05,.945),0.); pastry(b,q,(-.28,L*.24,1.10),0.,1.7); b.boxes([(x+.56,L*.20,1.15)],[(.56,.70,.42)],DK,bev=.03); b.boxes([(x+.845,L*.20,1.15)],[(.012,.56,.28)],GLB); b.boxes([(x+.86,L*.20,1.33)],[(.03,.5,.02)],STL)
        b.boxes([(x+.52,L*.42,.948)],[(.42,.56,.012)],DK); b.rods([(x+.34,L*.42,.94),(x+.34,L*.42,1.24)],[(x+.34,L*.42,1.24),(x+.54,L*.42,1.24)],.016,STL,8)
        for i,z in enumerate((1.62,2.02)): b.boxes([(x+.33,0,z)],[(.28,L+.6,.035)],WLT); goods_(b,x+.24,L/2+.2,z+.018,i)
        b.boxes([(x+.28,0,1.585)],[(.03,L+.4,.02)],WRM); b.boxes([(-.2,0,2.60)],[(.05,L+.8,.02)],WRM)
        for i,y in enumerate((-L*.33,0,L*.33)): plate(b,q,(.262,y,2.72),0.,1.9,.20,'label',name if i==1 else ('Coffee and tea' if i==0 else 'Baked here'),WDK)
        for i,y in enumerate((-L*.25,L*.25)): plate(b,q,(x+.225,y,2.48),0.,2.4,.62,'menu',name)
        for i in range(3): pend(b,q,(.1,(i-1)*L*.33,2.35),.75)
        b.boxes([(-.30,-L*.42,1.16)],[(.20,.26,.12)],DK,bev=.02); b.boxes([(-.25,-L*.42,1.30)],[(.03,.30,.20)],DK,bev=.01); fx(b,'scr',(-.232,-L*.42,1.30),0.,'till',.27,.17); fx(b,'use',(.75,-L*.30,0),pi,'cafe',name); npc(b,(-1.35,-L*.28,0),0.,'barista'); npc(b,(-1.7,L*.25,0),pi,'barista'); fx(b,'tray',(-.05,-L*.10,1.105),0.,name)
        npc(b,(.95,-L*.30,0),pi,'queue'); npc(b,(1.0,-L*.30-.9,0),pi-.4,'queue')
def goods_(b,x,h,z,i):
    r=b.r; y=-h
    while y<h:
        k=int(r.integers(4))
        if k==0: [b.lathe([(.022,0),(.040,.052),(.038,.052),(.02,.006),(0,.006)],CER,8,(x+.08,y+j*.09,z)) for j in range(4)]; y+=.42
        elif k==1: b.lathe([(.05,0),(.055,.02),(.055,.15),(.045,.17),(.045,.19),(0,.19)],[BRS,CER,COP][int(r.integers(3))],10,(x+.08,y+.04,z)); y+=.16
        elif k==2: [b.lathe([(.034,0),(.034,.16),(.013,.21),(.013,.26),(0,.26)],PAL[int(r.integers(10))],7,(x+.08,y+j*.085,z)) for j in range(3)]; y+=.32
        else: b.lathe([(.05,0),(.07,.06),(.06,.10),(.055,.10),(.0,.09)],'PLAIN_8a4b33_.8',10,(x+.08,y+.06,z)); [b.boxes([(x+.08+.04*math.cos(t),y+.06+.04*math.sin(t),z+.15)],[(.05,.006,.13)],'PLAIN_4f7a3a_.7',R=[Rz(t)@Ry(.4)]) for t in np.arange(0,6.2,.9)]; y+=.24
def pend(b,q,p,l=.8,m=COP):
    """a lamp on a cord, its shade at p"""
    if q: return
    b.rod((p[0],p[1],p[2]+.16),(p[0],p[1],p[2]+l),.006,DK,5); b.lathe([(.03,.17),(.05,.15),(.15,.02),(.16,0),(.155,0),(.045,.14),(0,.15)],m,18,p); b.lathe([(.04,.02),(.045,.055),(0,.09)],WRM,10,p,flip=True)
def dine(b,q,p,a=0.,n=2,r=.40,c=TEA,sq=False,laid=True):
    """a small table with n chairs round it, sometimes laid"""
    table(b,q,p,r,.74,WD,sq); t0=a
    for i in range(n): t=t0+2*pi*i/n; chair(b,q,(p[0]+(r+.30)*math.cos(t),p[1]+(r+.30)*math.sin(t),p[2]),t+pi,WD,c)
    if laid and q==0:
        x,y,z=p; b.lathe([(.022,0),(.040,.052),(.038,.052),(.02,.006),(0,.006)],CER,10,(x+.12,y-.10,z+.745)); b.lathe([(.05,0),(.085,.012),(.08,.012),(.0,.006)],CER,14,(x-.10,y+.08,z+.745)); b.lathe([(.022,0),(.026,.08),(.012,.10),(.014,.12),(0,.12)],'PLAIN_9cb8b0_.2',9,(x,y,z+.745)); [b.rod((x,y,z+.85),(x+.03*math.cos(t),y+.03*math.sin(t),z+.98),.002,GRV,4) for t in(0.,2.1,4.2)]; [b.lathe([(0,0),(.012,.012),(0,.022)],PAL[(int(abs(x*7)))%4],6,(x+.03*math.cos(t),y+.03*math.sin(t),z+.975)) for t in(0.,2.1,4.2)]
def sofa(b,q,p,a,L=2.2,m=GRV,arms=True):
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.24)],[(.84,L,.20)],m,bev=.05); b.boxes([(-.34,0,.56)],[(.20,L,.52)],m,bev=.07); n=max(1,round(L/.72)); b.boxes([(.06,(i-(n-1)/2)*L/n,.40) for i in range(n)],[(.66,L/n-.02,.16)],m,bev=.05); arms and b.boxes([(0,s*(L/2+.06),.38) for s in(1,-1)],[(.84,.16,.48)],m,bev=.05); q==0 and b.boxes([(sx*.34,s*(L/2-.1),.07) for sx in(1,-1) for s in(1,-1)],[(.04,.04,.14)],WD)
        for i in range(n): fx(b,'seat',(.08,(i-(n-1)/2)*L/n,.46),0.)
        b.col((0,0,.24),(.86,L+(.3 if arms else 0),.48)); b.col((-.34,0,.55),(.22,L,.55))
# ------------------------------------------------ rooms
def room(b,q,x0,x1,y0,y1,z,h,wm=LIN,fm=None,open_='',cm=W2,lit=True,strip=WHT):
    """walls (inner side), a ceiling and light. open_: letters of the sides that stay open or have a front of their own"""
    C={'y':((x0,y0),(x1,y0)),'X':((x1,y0),(x1,y1)),'Y':((x1,y1),(x0,y1)),'x':((x0,y1),(x0,y0))}; c=((x0+x1)/2,(y0+y1)/2)
    for k,(p,r) in C.items():
        if k in open_: continue
        p,r=A(*p),A(*r); L=np.linalg.norm(r-p); t=math.atan2(r[1]-p[1],r[0]-p[0]); mid=(p+r)/2; b.sheet(A([(*p,z),(*p,z+h)],[(*r,z),(*r,z+h)]),wm,None,False,to=(*c,z+h/2)); o=nrm(mid-A(*c)); b.col((*(mid+o*.1),z+h/2),(L+.2,.2,h),Rz(t)); q==0 and b.boxes([(*(mid-o*.012),z+.06)],[(L,.024,.12)],DK,R=[Rz(t)])
    b.poly([(x0,y0,z+h),(x1,y0,z+h),(x1,y1,z+h),(x0,y1,z+h)],cm,True); fm and b.poly([(x0,y0,z+.006),(x1,y0,z+.006),(x1,y1,z+.006),(x0,y1,z+.006)],fm); b.col(((x0+x1)/2,(y0+y1)/2,z+h+.1),(x1-x0,y1-y0,.2))
    if q==0 and h>3.4 and x1-x0>6 and y1-y0>6: # the ceiling is a machine too: slots for the air along the walls, a shadow joint, sprinklers and small cameras
        t_=z+h; b.boxes([((x0+x1)/2,y0+.55,t_-.012),((x0+x1)/2,y1-.55,t_-.012)],[(x1-x0-1.4,.16,.02)],DK); b.boxes([(x0+.55,(y0+y1)/2,t_-.012),(x1-.55,(y0+y1)/2,t_-.012)],[(.16,y1-y0-1.4,.02)],DK); b.boxes([((x0+x1)/2,y0+.55,t_-.02),((x0+x1)/2,y1-.55,t_-.02)],[(x1-x0-1.4,.03,.02)],STL); b.boxes([(x0+.55,(y0+y1)/2,t_-.02),(x1-.55,(y0+y1)/2,t_-.02)],[(.03,y1-y0-1.4,.02)],STL)
        X_=np.arange(x0+2.4,x1-1.5,3.6); Y_=np.arange(y0+2.4,y1-1.5,3.6); P_=[(x,y) for x in X_ for y in Y_][:140]; b.rods([(*p_,t_-.05) for p_ in P_],[(*p_,t_) for p_ in P_],.018,STL,6); b.rods([(*p_,t_-.06) for p_ in P_],[(*p_,t_-.052) for p_ in P_],.034,STL,8); b.boxes([(x_,y_,t_-.012) for x_ in X_[::2] for y_ in Y_[1::3]],[(.62,.62,.02)],LIN); b.boxes([(x_,y_,t_-.024) for x_ in X_[::2] for y_ in Y_[1::3]],[(.44,.44,.012)],DK)
        for x_,y_ in((x0+.9,y0+.9),(x1-.9,y1-.9)): b.lathe([(.075,0),(.07,-.05),(.045,-.09),(0,-.10)],DK,12,(x_,y_,t_),flip=True)
    if lit:
        n=max(1,round((x1-x0)/3)); m=max(1,round((y1-y0)/3)); lx=(x1-x0)/n; ly=(y1-y0)/m
        q==0 and b.boxes([(x0+(i+.5)*lx,y0+(j+.5)*ly,z+h-.012) for i in range(n) for j in range(m)],[(1.3,.16,.03) if x1-x0>y1-y0 else (.16,1.3,.03)],strip); bulb(b,((x0+x1)/2,(y0+y1)/2,z+h-.5))
def couch(b,q,p,a,m=LIN,c=TEA):
    """a clinic couch on a lifting foot"""
    with b.at(p,Rz(a)): b.boxes([(0,0,.12),(0,0,.34)],[(1.2,.6,.14),(.3,.3,.34)],W2,bev=.03); b.boxes([(.0,0,.56)],[(2.0,.78,.08)],STL,bev=.02); b.boxes([(-.28,0,.65)],[(1.44,.74,.12)],m,bev=.04); b.boxes([(.72,0,.76)],[(.70,.74,.12)],m,bev=.04,R=[Ry(-.45)]); b.boxes([(.80,0,.88)],[(.34,.5,.09)],c,bev=.04,R=[Ry(-.45)]); b.col((0,0,.4),(2.,.8,.8))
def basins(b,q,p,a,n=3):
    """a slab with n basins under a mirror"""
    with b.at(p,Rz(a)):
        L=n*.9; b.boxes([(.28,0,.80)],[(.56,L,.10)],MRB,bev=.01); b.boxes([(.012,0,1.62)],[(.024,L,1.0)],MIR); b.boxes([(.03,0,2.16)],[(.05,L,.03)],WHT)
        for i in range(n): y=(i-(n-1)/2)*.9; q==0 and (b.lathe([(.20,.0),(.21,.10),(.19,.10),(.13,.03),(0,.02)],CER,20,(.30,y,.85)),b.rods([(.09,y,.85),(.09,y,1.06)],[(.09,y,1.06),(.24,y,1.05)],.013,STL,8),b.boxes([(.05,y+.32,1.05)],[(.09,.08,.16)],W2,bev=.01))
        b.col((.28,0,.5),(.56,L,1.)); fx(b,'use',(.95,0,0),pi,'wash')
def stalls(b,q,p,a,n=4):
    """a row of cubicles, doors ajar"""
    with b.at(p,Rz(a)):
        for i in range(n+1): y=(i-n/2)*1.0; b.boxes([(.80,y,1.12)],[(1.6,.04,1.96)],TEA); b.col((.80,y,1.1),(1.6,.06,2.2))
        for i in range(n):
            y=(i-n/2+.5)*1.0; t=1.15 if i%3 else .5; b.boxes([(1.58+.38*math.cos(t),y-.44+.38*math.sin(t),1.12)],[(.80,.03,1.96)],LIN,R=[Rz(t)]) if q==0 else b.boxes([(1.6,y,1.12)],[(.04,.9,1.96)],LIN); b.boxes([(1.6,y-.46,1.12)],[(.05,.06,2.0)],STL)
            if q==0: b.boxes([(.09,y,.95)],[(.18,.9,1.9)],LIN); b.lathe([(.11,0),(.13,.2),(.19,.36),(.20,.40),(.13,.40),(.10,.30),(0,.24)],CER,18,(.42,y,.0)); b.lathe([(.205,.40),(.205,.425),(.12,.425)],W2,18,(.42,y,.0)); b.boxes([(.19,y,1.05)],[(.02,.24,.14)],STL,bev=.01)
def lockers(b,q,p,a,nx=8,nz=4,w=.5,h=.5,cols=(TEA,'PLAIN_dfe4e6_.4_.1','PLAIN_dfe4e6_.4_.1',OCH)):
    """boxes for luggage with small lamps"""
    with b.at(p,Rz(a)):
        L=nx*w; H=nz*h; b.boxes([(-.32,0,H/2+.05)],[(.62,L+.08,H+.14)],DK,bev=.01); r=b.r
        if q==0:
            for k in range(len(cols)):
                C=[(0,(i-(nx-1)/2)*w,.09+(j+.5)*h) for i in range(nx) for j in range(nz) if (i*5+j*3+i*j)%len(cols)==k]; b.boxes(C,[(.03,w-.03,h-.03)],cols[k],bev=.006)
            C=[(.02,(i-(nx-1)/2)*w+w*.32,.09+(j+.5)*h) for i in range(nx) for j in range(nz)]; b.boxes(C,[(.012,.05,.12)],DK); b.boxes([(c[0]+.007,c[1],c[2]+.03) for i,c in enumerate(C) if i%3],[(.004,.02,.02)],'EMIT_66ffb0_3'); b.boxes([(c[0]+.007,c[1],c[2]+.03) for i,c in enumerate(C) if i%3==0],[(.004,.02,.02)],'EMIT_ff9a50_3')
        else: b.boxes([(0,0,H/2+.05)],[(.03,L,H)],cols[1])
        b.col((-.31,0,H/2),(.66,L+.1,H+.1))
def carousel(b,q,p,a,L=9.,w=3.4):
    """a belt that goes round with the luggage; the plates and bags are the game's"""
    with b.at(p,Rz(a)):
        P=rr(L,w,w/2-.02,10); I=off(P,-.95); b.prism(P,0,.42,STL,top=STL); wall(b,off(P,.04),.06,.38,DK); ring(b,I,P,.425,RUB); b.prism(I,.42,.74,W2,top=W2); q==0 and b.boxes([(0,0,.78)],[(L-w-1,.5,.06)],LIN); fx(b,'bags',(0,0,.43),0.,float(L-.95),float(w-.95)); b.cols.append(('prism',(turn(P,ta(b,0.))+tp(b,(0,0,0))[:2]),tp(b,(0,0,0))[2],tp(b,(0,0,0))[2]+.5))
        if q==0: b.rods([(s*(L/2-w/2-.4),0,.76) for s in(1,-1)],[(s*(L/2-w/2-.4),0,2.7) for s in(1,-1)],.05,STL,10); board(b,q,(0,0,2.9),pi/2,2.4,.6,'bags',0,True)
def dock(b,q,p,a,n=5):
    """places where porters charge"""
    with b.at(p,Rz(a)):
        L=n*1.5; b.boxes([(-.15,0,1.2)],[(.3,L,2.4)],DK); b.col((-.15,0,1.2),(.32,L,2.4))
        for i in range(n):
            y=(i-(n-1)/2)*1.5; b.boxes([(.02,y,.9)],[(.06,.9,1.5)],W2,bev=.02); q==0 and (b.boxes([(.08,y,.5)],[(.10,.34,.22)],OCH,bev=.02),b.boxes([(.056,y,1.45)],[(.012,.7,.05)],'EMIT_66ffb0_3'),b.boxes([(.75,y+s*.6,.004) for s in(1,-1)],[(1.4,.05,.008)],YEL)); npc(b,(.8,y,0),pi,'porter')
def work(b,q,p,a,c=TEA,s=0):
    """a desk with a screen, a lamp, papers and a chair"""
    with b.at(p,Rz(a)):
        b.boxes([(0,0,.73)],[(.80,1.6,.04)],WLT,bev=.008); b.boxes([(0,s_*.74,.36) for s_ in(1,-1)],[(.7,.04,.72)],W2); b.boxes([(-.36,0,.52)],[(.03,1.44,.34)],W2)
        if q==0: b.boxes([(-.18,.1,.752)],[(.16,.24,.012)],DK); b.rod((-.2,.1,.75),(-.2,.1,.95),.014,STL,6); b.boxes([(-.18,.1,1.08)],[(.025,.62,.34)],DK,bev=.008); fx(b,'scr',(-.165,.1,1.08),0.,'work',.58,.30,s); b.boxes([(.08,.1,.756)],[(.14,.42,.014)],DK); b.boxes([(.05,-.5,.756)],[(.29,.21,.012+.02*(s%3))],CER,R=[Rz(.2)]); b.lathe([(.035,0),(.037,.09),(.033,.09),(.03,.01),(0,.01)],PAL[s%10],12,(-.1,-.32,.75))
        b.col((0,0,.4),(.8,1.6,.8))
        with b.at((.75,.05,0),Rz(pi+.12*((s%5)-2))): b.boxes([(0,0,.47)],[(.48,.48,.07)],c,bev=.03); b.boxes([(-.24,0,.80)],[(.05,.44,.50)],c,bev=.03); b.rod((0,0,.08),(0,0,.44),.03,STL,8); q==0 and b.rods([(0,0,.09)]*5,[(.28*math.cos(t),.28*math.sin(t),.04) for t in np.arange(5)*2*pi/5],.018,STL,5); fx(b,'seat',(.02,0,.51),0.); npc(b,(.0,0,.02),0.,'desk')
