"""THE EXCHANGE TOWER of the Orbital Exchange: 84 by 100 m of ground. A base of five open floors; on it two slabs, 196 and 172 m high, with a gap between them in which two glass lifts run; at 131 m a bridge of two floors ties them together: the lounge, the look-out with a floor of glass, the restaurant Long Meridian.
Middle at sector 50, 90 m towards the ships; +y looks at the station. EXT is the house, EX00.. its rooms.
exchange.py [shot v=abc] -> raw/hel_exchange.glb, src/helion/exchange.json"""
from hp import *
from hr import *
reset(); Z=[.02,5.85,11.65,17.5,23.6]; ZR=29.6; S=[131.2,137.2]; ZC=142.9; PX=34.; Y0,Y1=-34.,16.; HA_,HB_=196.,172.
TER='MEGA_cfc9bd_.24_0_z'; TR2='MEGA_4a4d50_.25_0_z'; CRP='PLAIN_46555c_.95'; CRP2='PLAIN_6b5f52_.95'; PAV='MEGA_b9b4a8_.75_0_p'; BRZ='PLAIN_7a5a34_.34_.9'; STEEL='MEGA_dfe3e4_.4_.1_w'; OAK='MEGA_a98f72_.42_0_o'
TA_=A((-26.4,-30),(-7,-30),(-7,2),(-26.4,2),(-29,-.6),(-29,-27.4)); TB_=A((7,-30),(26.4,-30),(29,-27.4),(29,-.6),(26.4,2),(7,2))
SKY=A((-26.4,-30),(-7,-30),(-7,-24),(7,-24),(7,-30),(26.4,-30),(29,-27.4),(29,-.6),(26.4,2),(-26.4,2),(-29,-.6),(-29,-27.4))
LOC=[(-9.,-5.),(9.,-5.)]; EXP=[(-1.6,-5.),(1.6,-5.)]; SH=[rect(2.6,2.56,(x,-5.02)) for x,_ in LOC+EXP]; AX=(25.3,28.1); BX=(28.5,31.3)
def strip_(b,q,x0,x1,y0,y1,z,n,m=WHT): # lines of light in a ceiling
    if q==0: L=x1-x0; b.boxes([((x0+x1)/2,y0+(y1-y0)*(i+.5)/n,z-.014) for i in range(n)],[(L-.6,.14,.03)],m)
def text_(b,q,p,a,t,w=2.2): label(b,q,p,a,t,w,.26,DK)
def plaque_(b,q,p,a,k): # a slate on a stand that tells something
    with b.at(p,Rz(a)): b.boxes([(0,0,.5)],[(.06,.10,1.)],STL,bev=.01); b.boxes([(.02,0,1.06)],[(.34,.52,.03)],DK,R=[Ry(.5)],bev=.008); q==0 and b.boxes([(.028,0,1.078)],[(.28,.46,.006)],LIN,R=[Ry(.5)]); fx(b,'use',(.72,0,0),pi,'plaque',k); b.col((0,0,.5),(.2,.4,1.))
def booth(b,q,p,a): # a cell for one voice
    with b.at(p,Rz(a)): b.boxes([(-.62,0,1.15),(0,-.62,1.15),(0,.62,1.15)],[(.08,1.32,2.3),(1.24,.08,2.3),(1.24,.08,2.3)],GRV,bev=.02); b.boxes([(0,0,2.34)],[(1.32,1.32,.10)],W2,bev=.02); b.boxes([(-.45,0,.95)],[(.34,1.1,.05)],WLT); b.boxes([(-.2,0,2.28)],[(.5,.5,.02)],WHT); q==0 and b.boxes([(-.57,0,1.5)],[(.02,1.1,1.1)],'PLAIN_2f3a36_.95'); [b.col(c,s) for c,s in(((-.62,0,1.15),(.1,1.32,2.3)),((0,-.62,1.15),(1.24,.1,2.3)),((0,.62,1.15),(1.24,.1,2.3)))]
def ringrod(b,c,r,t,m,R,n=40): u=np.linspace(0,2*pi,n+1); P=(np.column_stack([r*np.cos(u),r*np.sin(u),0*u])@R.T)+A(*c); b.rods(P[:-1],P[1:],t,m,8)
def shell(q):
    b=Big(f'EXT_{q}',83); b.poly([(-42,-50,.02),(42,-50,.02),(42,50,.02),(-42,50,.02)],PAV); b.cols.append(('box',(0,0,-.48),(84,100,1.),0)); b.poly([(-PX,Y0,.028),(PX,Y0,.028),(PX,Y1,.028),(-PX,Y1,.028)],TER)
    POD=A((-PX,Y0),(PX,Y0),(PX,Y1),(-PX,Y1))
    if q==2: wall(b,POD,.02,ZR,F1); crown(b,2,POD,ZR,seed=3)
    else:
        b.boxes([(0,0,.03)],[(.3,31.4,.008)],TR2); b.boxes([(0,y,.03) for y in(1.2,13.4)],[(66,.24,.008)],TR2); q==0 and b.boxes([(x,7.3,.03) for x in np.arange(-30,31,6.)],[(.16,12.,.008)],TR2)
        # the floors with their wells
        for k in(1,2,3,4):
            H=list(SH); H+=[A((AX[0],-20.6),(AX[1],-20.6),(AX[1],-8.),(AX[0],-8.))] if k in(2,4) else [A((BX[0],-20.2),(BX[1],-20.2),(BX[1],-8.),(BX[0],-8.))] if k==3 else []
            H=[h if area(h)>0 else h[::-1] for h in H]; P=A((-PX+.1,Y0+.1),(PX-.1,Y0+.1),(PX-.1,0 if k==1 else Y1-.1),(-PX+.1,0 if k==1 else Y1-.1)); slabh(b,P,H,Z[k],.55,[0,OAK,TER,OAK,TER][k],LIN)
            if k in(2,4): well(b,AX[0],AX[1],-20.6,-8.,Z[k],'xXY')
            if k==3: well(b,BX[0],BX[1],-20.2,-8.,Z[k],'xXy')
        slabh(b,POD,[h if area(h)>0 else h[::-1] for h in SH[2:]],ZR,.7,RF,LIN); rls(b,q,(-PX,0),(PX,0),Z[1],[(PX-17.7,PX-14.3),(PX+14.3,PX+17.7)]); b.boxes([(0,-.02,Z[1]-.28)],[(68,.08,.10)],WRM)
        for s in(1,-1): stair(b,q,(s*16.,strun(Z[1]-Z[0],1)+.02,Z[0]),-pi/2,Z[1]-Z[0],3.2)
        stair(b,q,(26.7,-8.2,Z[1]),-pi/2,Z[2]-Z[1],2.5); stair(b,q,(29.9,-19.9,Z[2]),pi/2,Z[3]-Z[2],2.5); stair(b,q,(26.7,-8.2,Z[3]),-pi/2,Z[4]-Z[3],2.5)
        for i,(x,y) in enumerate(LOC): lift(b,q,(x,y,Z[0]),pi/2,Z,['Lobby','The Open Bench','Firms','Institute','The Floor'],3.3)
        for x,y in EXP: lift(b,q,(x,y,Z[0]),pi/2,[Z[0]]+S,['Lobby','Lounge and look-out, 131 m','Long Meridian, 137 m'],3.6)
        # glass in front and at the sides; the back is a wall of windows that look into offices let to others
        DR=[(PX+x-1.5,PX+x+1.5,2.9) for x in(-6,0,6)]; glasswall(b,q,(-PX,Y1),(PX,Y1),.02,11.05,2.27,3,STEEL,.13,cut=DR); [sdoor(b,q,(x,Y1,.02),pi/2,2.6,2.7) for x in(-6,0,6)]
        for s in(1,-1):
            p,r=((s*PX,Y1),(s*PX,0)) if s>0 else ((s*PX,0),(s*PX,Y1)); glasswall(b,q,p,r,.02,11.05,2.3,3,STEEL,.13)
            p,r=((s*PX,0),(s*PX,Y0)) if s>0 else ((s*PX,Y0),(s*PX,0)); glasswall(b,q,p,r,Z[1],11.05,2.43,1,STEEL,.11); b.boxes([(s*PX,Y0/2,Z[1]/2)],[(.3,34.,Z[1]-.05)],W); b.col((s*PX,Y0/2,Z[1]/2),(.4,34,Z[1]))
        for k in(2,3,4):
            z0,z1=Z[k],(Z[k+1]-.55 if k<4 else ZR-.7); glasswall(b,q,(-PX,Y1),(PX,Y1),z0,z1,2.27,1,STEEL,.11); glasswall(b,q,(PX,Y1),(PX,Y0),z0,z1,2.5,1,STEEL,.11); glasswall(b,q,(-PX,Y0),(-PX,Y1),z0,z1,2.5,1,STEEL,.11); b.boxes([(0,Y1+.05,z0-.27),(PX+.05,-9,z0-.27),(-PX-.05,-9,z0-.27)],[(68.5,.16,.56),(.16,50.3,.56),(.16,50.3,.56)],W)
        wall(b,POD,.02,ZR-.7,F5,sides=[0]); b.col((0,Y0-.1,ZR/2),(68.4,.3,ZR)); fins(b,POD,11.1,ZR+.3,W,2.27,.16,.62,2,sides=[2],bev=.02 if q==0 else 0); fins(b,POD,11.1,ZR+.3,W,2.5,.16,.5,2,sides=[1,3])
        b.boxes([(0,Y1+.5,ZR+.45),(PX+.4,-9,ZR+.45),(-PX-.4,-9,ZR+.45),(0,Y0-.1,ZR+.45)],[(69.8,.5,1.2),(.5,51,1.2),(.5,51,1.2),(69.8,.4,1.2)],W,bev=.05 if q==0 else 0)
        n=(20,10)[q]
        for x in(-26.5,-9.5,9.5,26.5):
            b.rod((x,13.6,0),(x,13.6,11.05),.36,CC,n); b.col((x,13.6,1.6),(.7,.7,3.2)); q==0 and (b.lathe([(.52,0),(.52,.12),(.40,.16)],DK,n,(x,13.6,.02)),b.lathe([(.40,-.02),(.62,.30),(.62,.34)],CC,n,(x,13.6,10.7),sharp=False))
            for k in(2,3,4): b.rod((x,13.6,Z[k]),(x,13.6,(Z[k+1] if k<4 else ZR)-.55),.28,CC,n); b.col((x,13.6,Z[k]+1.5),(.56,.56,3.))
        for x in(-26.5,26.5):
            for k in range(5): b.rod((x if x<0 else 23.,-24.,Z[k]),(x if x<0 else 23.,-24.,(Z[k+1] if k<4 else ZR)-.55),.3,CC,n); b.col((x if x<0 else 23.,-24.,Z[k]+1.5),(.6,.6,3.))
        # the roof of the base: a garden for those who have windows on it
        for s in(1,-1): bed(b,q,rr(20,7,2.,4 if q==0 else 2,(s*19,8.6)),ZR,.6); [tree(s*x,y,ZR+.6,k,.8) for x,y,k in((12.,8.4,2),(17.,9.6,0),(22.4,7.8,2),(26.,9.2,1))]
        b.boxes([(0,Y1+3.2,5.3)],[(24.,6.4,.28)],W,bev=.08 if q==0 else 0); b.boxes([(0,Y1+3.2,5.14)],[(23.4,5.8,.05)],WLT); q==0 and b.boxes([(x,Y1+3.2,5.11) for x in np.arange(-10,11,2.5)],[(.12,5.,.03)],WHT); [(b.rod((s*10.6,Y1+5.4,0),(s*10.6,Y1+5.4,5.2),.14,STEEL,10),b.col((s*10.6,Y1+5.4,1.5),(.3,.3,3.))) for s in(1,-1)]; label(b,q,(0,Y1+6.44,5.9),pi/2,'ORBITAL EXCHANGE',10.,.9,W)
    # the two slabs
    for s,T,h,m,fm in((-1,TA_,HA_,F2,W),(1,TB_,HB_,F1,DK)):
        tower(b,q,T,ZR,129.4,m,fin=(.14,.42,1),fm=fm,led=(.10,.34,1),lm=W if s<0 else D,top=False); tower(b,q,T,ZC+.9,h,m,fin=(.14,.42,1),fm=fm,led=(.10,.34,1),lm=W if s<0 else D,seed=5+s)
        for z0,z1 in((129.3,130.64),(ZC,ZC+1.)): wall(b,off(T,.35),z0,z1,W); ring(b,T,off(T,.36),z1,W); ring(b,T,off(T,.36),z0,W,True)
        c=T.mean(0); q<2 and (b.rod((c[0],c[1],h),(c[0],c[1],h+17),.22,STEEL,8),b.rod((c[0]+3,c[1]+4,h),(c[0]+3,c[1]+4,h+9),.13,STEEL,6),b.boxes([(c[0],c[1],h+17.2),(c[0]+3,c[1]+4,h+9.1)],[(.3,.3,.3)]*2,RED))
    # the bridge between them and the ties that hold the lift shafts
    b.boxes([(0,-5.15,130.15),(0,-22.95,130.15),(-6.05,-16.1,130.15),(6.05,-16.1,130.15)],[(14.,14.3,.9),(14.,2.1,.9),(1.9,11.6,.9),(1.9,11.6,.9)],W,bev=.05 if q==0 else 0); b.boxes([(0,-16.1,130.3),(-2.6,-16.1,130.3) if False else (0,-16.1,130.3)],[(.34,11.6,.6),(10.2,.34,.6)],STEEL); b.boxes([(0,-11.,ZC+.55)],[(14.4,26.6,1.1)],W,bev=.1 if q==0 else 0)
    if q<2:
        t=np.linspace(-1,1,(17,7)[q]); 
        for y in(-23.4,-16.,-8.6): P=np.column_stack([7*t,np.full(len(t),y),129.6-7.5*t**2]); b.rods(P[:-1],P[1:],.20,STEEL,8); b.rods(P[1:-1:2],[(p[0],y,129.8) for p in P[1:-1:2]],.09,STEEL,6)
        for z in np.arange(ZR+9,128,11.7): b.boxes([(0,-6.75,z)],[(14.,.30,.34)],STEEL); b.boxes([(s*3.1,-5.,z) for s in(1,-1)],[(.16,3.4,.22)],STEEL)
    # the glass of the two high floors
    if q==2: wall(b,SKY,130.6,ZC,F2)
    else:
        IN=off(SKY,-.12); HS_=[h if area(h)>0 else h[::-1] for h in SH[2:]]
        slabh(b,IN,HS_+[A((-5.1,-21.9),(5.1,-21.9),(5.1,-10.3),(-5.1,-10.3))],S[0],.5,TER,W2); b.col((0,-16.1,S[0]-.12),(10.3,11.8,.24)); b.boxes([(0,-16.1,S[0]-.10),(0,-16.1,S[0]-.10)],[(10.2,.16,.20),(.16,11.6,.20)],BRZ); WL=A((20.,-27.6),(22.8,-27.6),(22.8,-14.6),(20.,-14.6)); slabh(b,IN,HS_+[WL],S[1],.5,OAK,LIN); well(b,20.,22.8,-27.6,-14.6,S[1],'xXY'); stair(b,q,(21.4,-14.8,S[0]),-pi/2,S[1]-S[0],2.5)
        b.poly(np.column_stack([IN,np.full(len(IN),ZC-.02)]),LIN,True); b.col((0,-14,ZC+.1),(58,32,.2))
        for i in range(len(SKY)): p,r=SKY[i],SKY[(i+1)%len(SKY)]; L=np.linalg.norm(r-p); glasswall(b,q,tuple(p),tuple(r),S[0],ZC,2.1 if q==0 else 4.2,2,STEEL,.12)
        b.boxes([(0,2.06,S[1]-.25)],[(52.8,.10,.5)],W)
    # the square in front: two long basins, a walk between them
    for s in(1,-1):
        pool(b,q,rr(20,10,1.4,4 if q==0 else 2,(s*19.,35.)),.02); bed(b,q,rr(21,3.6,1.2,3,(s*19.,45.6)),.02,.5); [tree(s*x,45.6,.5,k,1.) for x,k in((11.,1),(16.6,0),(22.4,1),(27.4,0))]; bed(b,q,rr(4.6,40,1.4,3,(s*38.6,-8.)),.02,.5); [tree(s*38.6,y,.5,1 if i%2 else 3,.9) for i,y in enumerate((8.,0.,-8.,-16.,-24.))]
        if q<2: [bench(b,s*x,28.,.02,pi/2) for x in(13.,19.,25.)]; [lamp(b,q,s*7.4,y,.02,0. if s<0 else pi) for y in(26.,35.,44.)]
    if q<2: # three rings in the water: the keel, the girdle, the bough
        for r,t,R in((2.7,.10,Rx(1.25)@Ry(.2)),(2.15,.08,Rx(.5)@Ry(1.)),(1.6,.07,Ry(-1.3)@Rx(.3))): ringrod(b,(19.,35.,3.5),r,t,BRZ,R,(44,20)[q])
        b.rod((19.,35.,0),(19.,35.,.9),.16,BRZ,12); b.lathe([(0,-.62)]+[(.62*math.cos(u),.62*math.sin(u)) for u in np.linspace(-1.2,1.2,(11,5)[q])]+[(0,.62)],'PLAIN_d9b36a_.2_.95',(28,10)[q],(19.,35.,3.5),sharp=False); q==0 and b.boxes([(0,y,.03) for y in np.arange(23,50,3.)],[(9.,.10,.012)],'EMIT_ffe2b0_1.2')
    return b
@shop((0,7,4),40)
def lobby(b,q):
    z=Z[0]; 
    if q==2: return
    desk(b,q,(0,5.6,z),pi/2,8.,WLT,MRB); [npc(b,(x,4.4,z),pi/2,'desk') for x in(-2.2,2.2)]; [fx(b,'use',(x,7.1,z),-pi/2,'info') for x in(-2.2,2.2)]; board(b,q,(0,1.6,8.9),pi/2,15.,2.5,'exch',1.0,True,0)
    for s in(1,-1):
        with b.at((s*9.6,8.2,z),Rz(pi/2)): b.boxes([(0,0,1.25)],[(.18,2.9,2.5)],DK,bev=.03); b.col((0,0,1.25),(.2,2.9,2.5)); fx(b,'scr',(.10,0,1.5),0.,'floor',2.7,1.5,5); fx(b,'scr',(-.10,0,1.5),pi,'floor',2.7,1.5,10)
    cafe(b,q,(-31.4,7.6,z),0.,8.,'Even Keel'); [dine(b,q,(x,y,z),.4*i,2+i%2,.42,[TEA,OCH,GRV][i%3]) for i,(x,y) in enumerate(((-25.6,11.),(-25.4,7.6),(-25.6,4.2),(-22.4,9.4),(-22.2,5.8)))]
    rug(b,q,(24.6,7.4,z),0.,8.,6.4,'PLAIN_2f4a5c_.95','PLAIN_3f5d70_.95'); sofa(b,q,(28.2,7.4,z),pi,3.,GRV); sofa(b,q,(24.6,11.,z),-pi/2,2.4,SND); sofa(b,q,(24.6,3.8,z),pi/2,2.4,SND); table(b,q,(24.6,7.4,z),.55,.42,WLT); standlamp(b,q,(28.4,10.6,z)); [palms(b,q,(x,y,z),.75,.65,k,.62) for x,y,k in((31.6,13.,2),(31.6,2.,1),(-19.8,13.4,2),(19.8,13.4,1),(-12.6,1.4,0),(12.6,1.4,0))]
    # the clock of the star: an arc of twenty-four plates over the sofas
    with b.at((24.6,7.4,z+6.4)):
        ringrod(b,(0,0,0),2.6,.035,BRS,Rx(.35),(48,20)[q]); ringrod(b,(0,0,0),1.7,.025,BRS,Ry(.8),(40,16)[q]); b.lathe([(0,-.5)]+[(.5*math.cos(u),.5*math.sin(u)) for u in np.linspace(-1.2,1.2,(11,5)[q])]+[(0,.5)],'EMIT_ffe6bd_2.2',(26,10)[q],sharp=False); b.rod((0,0,.5),(0,0,4.6),.012,STL,5); R=Rx(.35); q==0 and b.boxes([tuple(R@A(2.6*math.cos(u),2.6*math.sin(u),0)) for u in np.arange(24)*pi/12],[(.30,.05,.20)],'PLAIN_24506e_.2_.3',R=[R@Rz(u+pi/2) for u in np.arange(24)*pi/12])
    bulb(b,(24.6,7.4,z+6.2)); slats(b,q,-33.4,33.4,.8,15.4,11.04,WLT,'y',1.1) if q==0 else None; [bulb(b,(x,8.,10.2)) for x in(-26,-13,0,13)]; q==0 and b.boxes([(x,8.,10.72) for x in np.arange(-30,31,6.)],[(.12,13.,.05)],WHT)
    text_(b,q,(-1.6,-3.5,3.2),pi/2,'Tower: 131 and 137 m',3.,) if False else label(b,q,(0,-3.5,3.15),pi/2,'To the top: 131 m, 137 m',5.4,.34,W2); [label(b,q,(s*9.,-3.5,3.15),pi/2,'Floors 1 to 4',2.4,.3,W2) for s in(1,-1)]; [npc(b,(x,y,z),a,'look') for x,y,a in((-3.,20.5,-1.5),(20.,30.,1.2),(17.4,29.6,1.3))]
@shop((0,-21,2),26)
def bell(b,q):
    z=Z[0]; h=5.2
    if q==2: return
    room(b,q,-21.8,21.8,Y0+.3,-8.6,z,h,'MEGA_6a4f36_.5_0_o','MEGA_6b655d_.3_0_z','Y','PLAIN_3a2f26_.7',False); coffers(b,q,-21.7,21.7,Y0+.4,-8.7,z+h,3.1,.46,.18,WLT); [bulb(b,(x,y,z+h-.9)) for x in(-14.,0.,14.) for y in(-28.,-16.)]; rug(b,q,(0,-13.6,z),0.,3.4,10.6,'PLAIN_6a2c26_.95','PLAIN_a8793a_.9'); pilasters(b,q,[(x,Y0+.31,pi/2) for x in(-19.,-15.4,-8.6,-4.,4.,8.6,15.4,19.)]+[(s*21.78,y,pi if s>0 else 0.) for s in(1,-1) for y in(-30.,-25.2,-20.,-14.8,-10.6)],z,h-.5);
    for i,(x,y,a) in enumerate(((-17.6,-29.6,.8),(17.6,-29.6,2.3),(-8.4,-20.,0.),(8.4,-20.,pi),(-17.8,-12.2,-.4),(17.8,-12.2,3.5))): vitrine(b,q,(x,y,z),a,1.5,2.4,(0,1,2,3,1,0)[i],i)
    b.boxes([(0,-21.,z+.008)],[(7.6,7.6,.012)],MRB); q==0 and [ringrod(b,(0,-21.,z+.02),r,.012,BRS,np.eye(3),64) for r in(2.2,3.,3.5)]; b.boxes([(s*16.4,-8.5,z+h/2) for s in(1,-1)],[(10.8,.24,h)],'MEGA_6a4f36_.5_0_o'); [b.col((s*16.4,-8.5,z+h/2),(10.8,.24,h)) for s in(1,-1)]; label(b,q,(-14.4,-8.34,2.9),pi/2,'The bell room. Come in',3.6,.36,BRZ); label(b,q,(14.4,-8.34,2.9),pi/2,'Parcels, washrooms',3.4,.36,W2)
    # the bell that opened the first day of trade: cast from a piece of the keel
    b.lathe([(1.5,0),(1.5,.16),(1.34,.20),(1.34,.36),(1.24,.40),(0,.40)],MRB,(40,14)[q],(0,-21.,z)); b.col((0,-21.,z+.2),(2.8,2.8,.4)); [b.rod((s*1.,-21.,z+.4),(s*.86,-21.,z+2.9),.07,BRZ,10) for s in(1,-1)]; b.rod((-.9,-21.,z+2.86),(.9,-21.,z+2.86),.08,BRZ,10); b.lathe([(.66,0),(.60,.06),(.48,.30),(.42,.62),(.36,.82),(.20,.96),(0,1.)],BRZ,(36,14)[q],(0,-21.,z+1.66),sharp=False); b.lathe([(0,.94),(.17,.90),(.32,.78),(.38,.60),(.44,.30),(.56,.06),(.62,0)],BRZ,(36,14)[q],(0,-21.,z+1.66),sharp=False); b.rod((0,-21.,z+1.5),(0,-21.,z+2.2),.03,DK,8); b.rod((0,-21.,z+2.6),(0,-21.,z+2.8),.05,BRZ,8); fx(b,'use',(0,-18.7,z),-pi/2,'bell')
    plaque_(b,q,(2.2,-19.4,z),pi/2+.4,'xbell')
    for i,(x,y,a) in enumerate(((-14.,-16.,0.),(-14.,-24.,0.),(14.,-16.,pi),(14.,-24.,pi),(-6.6,-29.,pi/2),(6.6,-29.,pi/2))): show(b,q,(x,y,z),a,2.4,i%3)
    [plaque_(b,q,(x,y,z),a,k) for x,y,a,k in((-11.6,-20.,0.,'xledger'),(11.6,-20.,pi,'xgrain'),(0.,-30.,pi/2,'xfire'))]; [(b.boxes([(x,Y0+.42,z+2.5)],[(4.6,.10,2.6)],DK,bev=.02),q==0 and b.boxes([(x-2.1+.14*i,Y0+.49,z+2.5+.0) for i in range(31)],[(.06,.04,.5+1.7*abs(math.sin(i*.37+x))) for i in range(31)],[BRS,CYA,COP][int(x>0)+int(x>8)])) for x in(-12.,0.,12.)]
    with b.at((0,0,z)): [b.boxes([(x,-14.6,.24)],[(2.4,.5,.10)],WLT,bev=.02) or b.boxes([(x+s*.9,-14.6,.10) for s in(1,-1)],[(.1,.42,.2)],DK) for x in(-5.,5.)]; [fx(b,'seat',(x+d,-14.6,.30),-pi/2) for x in(-5.,5.) for d in(-.6,.6)]; [b.col((x,-14.6,.2),(2.4,.5,.4)) for x in(-5.,5.)]
    [npc(b,(x,y,z),a,'look') for x,y,a in((1.4,-17.6,-1.7),(-11.9,-23.,pi),(5.9,-26.8,-1.4))]
    # to the left the washrooms, to the right the parcels
    room(b,q,-33.6,-22.2,Y0+.3,-.4,z,h,'PLAIN_dfe6e6_.4',None,'Y',W2); basins(b,q,(-33.4,-8.,z),0.,4); stalls(b,q,(-33.4,-18.,z),0.,5); stalls(b,q,(-33.4,-26.,z),0.,5); basins(b,q,(-22.4,-20.,z),pi,3); label(b,q,(-27.9,-.3,3.1),pi/2,'Washrooms',2.6,.34,W2); b.boxes([(-31.2,-.4,z+1.6),(-24.,-.4,z+1.6)],[(4.8,.16,3.2),(3.6,.16,3.2)],LIN); [b.col((x,-.4,1.6),(w,.2,3.2)) for x,w in((-31.2,4.8),(-24.,3.6))]; b.boxes([(-27.3,-.4,z+4.2)],[(12.6,.16,2.)],LIN)
    room(b,q,22.2,33.6,Y0+.3,-.4,z,h,LIN,None,'Y',W2); lockers(b,q,(33.4,-10.,z),pi,14,4); lockers(b,q,(33.4,-20.,z),pi,14,4); desk(b,q,(27.6,-29.6,z),pi/2,5.,WD); npc(b,(27.6,-30.6,z),pi/2,'porter'); vend(b,q,(23.1,-8.,z),0.); vend(b,q,(23.1,-10.,z),0.,'PLAIN_8a3f22_.4_.1'); bench(b,24.,-16.,z,0.); label(b,q,(27.9,-.3,3.1),pi/2,'Parcels',2.,.34,W2); [fx(b,'use',(31.6,y,z),0.,'parcel') for y in(-10.,-20.)]
@shop((-10,-16,7.5),30)
def openbench(b,q):
    z=Z[1]; h=5.2
    if q==2: return
    room(b,q,-33.6,24.6,Y0+.3,-.4,z,h,LIN,None,'xXY',LIN); strip_(b,q,-33,-12,-32,-9,z+h,6); label(b,q,(-20.,-.52,z+3.3),pi/2,'The Open Bench. Any desk, any day',5.4,.36,DK) if q==0 else None
    b.boxes([(-20.,-.5,z+3.7)],[(.05,.05,1.)],STL); n=0
    for j,y in enumerate((-30.,-25.4,-20.8,-16.2,-11.6)):
        for i,x in enumerate((-31.,-27.6,-22.4,-19.)): n+=1; work(b,q,(x,y,z),0. if i%2 else pi,[TEA,OCH,GRV,RSE][(i+j)%4],n); felt(b,q,(x-.43 if i%2 else x+.43,y,z),0.,1.6,.46,.75,i+j)
        if j<4: b.boxes([(-25.,y+2.3,z+.35)],[(5.6,.5,.7)],W2,bev=.03); b.col((-25.,y+2.3,z+.35),(5.6,.5,.7)); q==0 and [pot(b,q,(-27.+k*1.3,y+2.3,z+.7),['bigleaf','fern','snake'][k%3] if False else 'bigleaf',.55,k%3,n+k,False) for k in range(4)]
    [booth(b,q,(x,-32.6,z),pi/2) for x in(-15.4,-13.4,-11.4)]; [fx(b,'seat',(x,-32.4,z+.5),pi/2) for x in(-15.4,-13.4,-11.4)]
    # behind the lifts: the long table and the books nobody had to hand in
    rug(b,q,(0,-21.,z),0.,12.,15.,CRP,'PLAIN_5d6f76_.95'); meet(b,q,(0,-21.,z),0.,7.,14); [pend(b,q,(0,y,z+2.5),2.6,COP) for y in(-23.4,-21.,-18.6)]; wallart(b,q,(8.8,-33.68),(-8.8,-33.68),z,3.3,3,'b',bay=2.9); wallart(b,q,(-17.2,-33.68),(-33.4,-33.68),z,3.3,1,'gsfm'); wallart(b,q,(24.4,-33.68),(20.2,-33.68),z,3.3,2,'mp',bay=2.1); [raft(b,q,c,w,l,z+4.3,z+h) for c,w,l in(((-29.3,-20.8),6.,22.),((-20.7,-20.8),6.,22.),((0.,-21.),5.,10.),((16.2,-25.),8.,8.))]; duct(b,q,(-33.2,-9.6,z+4.72),(24.2,-9.6,z+4.72)); duct(b,q,(-25.,-33.2,z+4.66),(-25.,-10.1,z+4.66),.2); [greens(b,q,(-16.2,y,z),0.,6.,1.75,i) for i,y in enumerate((-27.4,-16.4))]; greens(b,q,(10.6,-19.,z),0.,6.,1.75,5); [rug(b,q,(x,-20.8,z),0.,7.2,23.4,CRP,'PLAIN_5d6f76_.95') for x in(-29.3,-20.7)]; rug(b,q,(16.2,-25.,z),0.,8.4,8.4,'PLAIN_8a6f4a_.95','PLAIN_a2855c_.95'); sofa(b,q,(-8.6,-17.,z),0.,2.6,SND); sofa(b,q,(-8.6,-25.,z),0.,2.6,GRV); [standlamp(b,q,(-8.6,y,z)) for y in(-21.,-28.6)]; [(booth(b,q,(10.6,y,z),pi)) for y in(-32.,-30.,-28.)]
    # the pantry
    with b.at((16.,-33.1,z),Rz(pi/2)): b.boxes([(0,0,.45)],[(.7,7.,.9)],WLT,bev=.01); b.boxes([(.02,0,.92)],[(.76,7.1,.04)],MRB); b.boxes([(-.2,0,2.1)],[(.36,7.,.8)],W2,bev=.02); b.col((0,0,.5),(.7,7.,1.)); coffee(b,q,(-.05,1.6,.94),0.); q==0 and goods_(b,-.1,1.,.94,4)
    fx(b,'use',(14.4,-31.9,z),-pi/2,'cafe','The pantry'); [dine(b,q,(x,y,z),.5*i,3,.45,[TEA,OCH][i%2],laid=i%2==0) for i,(x,y) in enumerate(((14.,-27.),(18.4,-27.6),(14.,-22.4),(18.4,-22.6)))]; vend(b,q,(23.8,-30.,z),pi); [palms(b,q,(x,y,z),.6,.55,k,.5) for x,y,k in((21.6,-25.,0),(-12.4,-9.,1),(12.,-16.,2))]; [bulb(b,(x,y,z+4.4)) for x,y in((-26,-26),(-26,-14),(-16,-20),(0,-21),(16,-27),(16,-14))]; seats(b,q,(14.6,-13.,z),0.,4)
    [npc(b,(x,y,z),a,'queue') for x,y,a in((14.2,-31.6,-1.6),)]; label(b,q,(16.,-32.7,z+2.9),pi/2,'Take what you need. Wash what you used',4.4,.3,W2)
@shop((-22,-9,13.3),30)
def freight(b,q):
    z=Z[2]; h=5.3; F=-11.8
    if q==2: return
    room(b,q,-33.8,F,Y0+.3,Y1-.2,z,h,'PLAIN_d9d3c6_.6',OAK,'xXY',LIN); strip_(b,q,-33,-12.4,-31,4,z+h,8); glasswall(b,q,(F,Y0+.3),(F,Y1-.2),z,z+h,2.2,1,DK,.09,cut=[(30.,32.4,2.9)]); sdoor(b,q,(F,-2.5,z),0.,2.2,2.6,0,DK); label(b,q,(F+.12,-5.9,z+2.2),0.,'Ridge & Tolliver, freight',3.8,.5,NVY)
    desk(b,q,(-15.4,-2.5,z),0.,3.,WDK,STD); npc(b,(-16.4,-2.5,z),0.,'desk'); fx(b,'use',(-13.9,-2.5,z),pi,'firm','ridge'); n=40
    for y in(-29.,-24.6,-20.2,-15.8):
        for i,x in enumerate((-31.2,-27.8,-22.,-18.6)): n+=1; work(b,q,(x,y,z),0. if i%2 else pi,[NVY,OCH,NVY,GRV][i],n); felt(b,q,(x-.43 if i%2 else x+.43,y,z),0.,1.6,.46,.75,2+i%2)
    board(b,q,(-25.,-12.2,z+3.3),pi/2,8.,1.9,'exch',1.4,True,1)
    wallart(b,q,(-12.,-33.68),(-20.4,-33.68),z,3.3,2,'fsb',bay=2.8); wallart(b,q,(-29.6,-33.68),(-33.5,-33.68),z,3.3,4,'sp',bay=1.95); [raft(b,q,(x,-22.4),6.,17.,z+4.35,z+h,[WLT,'PLAIN_2f4a5c_.6'][i]) for i,x in enumerate((-29.5,-20.3))]; duct(b,q,(-25.,-33.2,z+4.75),(-25.,4.6,z+4.75)); [rug(b,q,(x,-22.4,z),0.,7.4,18.6,'PLAIN_3a4754_.95','PLAIN_56677a_.95') for x in(-29.5,-20.3)]; greens(b,q,(-24.9,-26.6,z),0.,6.,1.5,7); greens(b,q,(-24.9,-18.2,z),0.,6.,1.5,8); crates(b,q,(-14.,-9.4,z),.2,4,3); crates(b,q,(-13.6,-12.4,z),1.4,3,5); crates(b,q,(-32.8,-10.6,z),.1,3,9); raft(b,q,(-24.,10.4),8.,4.,z+4.3,z+h)
    with b.at((-25.,-33.64,z+1.9)): # where their ships go: brass lines on slate, two systems and the long way home
        b.boxes([(0,.0,0)],[(8.4,.06,3.1)],'PLAIN_16242c_.5',bev=.01 if q==0 else 0); N_=[(-3.5,-.9),(-2.5,.2),(-1.4,-.5),(-.4,.7),(.9,.1),(1.9,-.8),(2.9,.6),(3.7,-.2)]; q==0 and ([b.disc((x,.034,y_),.05+.03*(i%3),[OCH,BRS,'PLAIN_9a3020_.4','PLAIN_3a8fc0_.3'][i%4],18,Rx(-pi/2)) for i,(x,y_) in enumerate(N_)],[b.rods((P_:=np.stack([np.linspace(N_[i][0],N_[j][0],15),np.full(15,.036),np.linspace(N_[i][1],N_[j][1],15)+.35*np.sin(np.linspace(0,pi,15))],1))[:-1],P_[1:],.006,BRS,4) for i,j in((0,1),(1,2),(1,3),(2,3),(3,4),(4,5),(4,6),(6,7),(5,7))])
    # the ship they are proud of, two metres long, in a case
    b.boxes([(-25.,-7.,z+.45)],[(3.4,1.2,.9)],WDK,bev=.02); b.boxes([(-25.,-7.,z+1.45)],[(3.3,1.1,1.1)],GL); b.col((-25.,-7.,z+1.),(3.4,1.2,2.)); b.lathe([(0,-1.2),(.10,-1.15),(.14,-.9),(.14,-.3),(.09,-.25),(.09,.1),(.20,.14),(.20,.62),(.09,.66),(.09,.9),(.13,1.),(.05,1.2),(0,1.2)],W,(18,8)[q],(-25.,-7.,z+1.42),Ry(pi/2)); q==0 and [b.boxes([(-25.+x,-7.+s*.26,z+1.42)],[(.2,.22,.2)],c) for (x,s),c in zip([(x,s) for x in(-.7,-.45,-.2) for s in(1,-1)],[OCH,TEA,RSE,NVY,OCH,TEA])]
    plaque_(b,q,(-25.,-5.6,z),pi/2,'xridge'); glasswall(b,q,(-33.6,5.),(F,5.),z,z+h,2.2,1,DK,.08,cut=[(13.,15.2,2.9)]); sdoor(b,q,(-19.5,5.,z),pi/2,2.,2.6,0,DK); meet(b,q,(-24.,10.4,z),pi/2,6.4,12); plate(b,q,(-33.5,10.4,z+2.),0.,3.2,1.5,'exch',2); [palms(b,q,(x,y,z),.6,.55,1,.5) for x,y in((-32.4,2.6),(-13.4,13.6),(-13.2,-31.6))]; [bulb(b,(x,y,z+4.4)) for x,y in((-29,-27),(-20,-27),(-29,-16),(-20,-16),(-25,-3),(-24,10.4))]; sofa(b,q,(-32.8,-5.4,z),0.,2.4,SND)
@shop((20,-4,13.3),30)
def survey(b,q):
    z=Z[2]; h=5.3; F=11.8
    if q==2: return
    room(b,q,F,24.8,Y0+.3,Y1-.2,z,h,'PLAIN_cfd8d4_.6',OAK,'xXY',LIN); glasswall(b,q,(F,Y1-.2),(F,Y0+.3),z,z+h,2.2,1,W2,.09,cut=[(17.1,19.5,2.9)]); sdoor(b,q,(F,-2.5,z),pi,2.2,2.6,0,W2); label(b,q,(F-.12,-5.9,z+2.2),pi,'Keel Survey Office',3.4,.5,GRV); b.poly([(24.8,-21.,z+h-.01),(33.8,-21.,z+h-.01),(33.8,15.8,z+h-.01),(24.8,15.8,z+h-.01)],LIN,True)
    desk(b,q,(15.2,-2.5,z),pi,3.,WLT,STO); npc(b,(16.2,-2.5,z),pi,'desk'); fx(b,'use',(13.8,-2.5,z),0.,'firm','survey')
    # drawing tables, tilted, with the plates of the keel on them
    for i,(x,y) in enumerate(((14.6,-30.),(18.2,-30.),(21.8,-30.),(14.6,-25.6),(18.2,-25.6))):
        with b.at((x,y,z),Rz(pi/2)): b.boxes([(0,0,.96)],[(1.05,1.7,.05)],WLT,R=[Ry(-.32)]); b.boxes([(0,s*.7,.45) for s in(1,-1)],[(.5,.06,.9)],STL); b.col((0,0,.5),(1.,1.7,1.)); q==0 and b.boxes([(.0,0,.99)],[(.86,1.5,.004)],['PLAIN_24445e_.8','PLAIN_efe9da_.9'][i%2],R=[Ry(-.32)]); npc(b,(-1.,0,0),0.,'desk') if i in(0,3) else None
    # cores drilled from all over the shell, standing in a rack by the year they were taken
    with b.at((23.8,-14.,z),Rz(pi)): b.boxes([(0,0,z_) for z_ in(.10,1.2,2.3)],[(.5,7.,.06)],DK); b.boxes([(-.22,0,1.2)],[(.05,7.,2.3)],W2); b.col((0,0,1.2),(.5,7.,2.4)); [b.rods([(0,y,z0) for y in np.arange(-3.3,3.4,.26)][i::4],[(0,y,z0+.86) for y in np.arange(-3.3,3.4,.26)][i::4],.055,[STL,COP,'PLAIN_6c7276_.6','PLAIN_8a8f8c_.8'][i],(10,5)[q]) for i in range(4) for z0 in(.14,1.24)]
    plaque_(b,q,(21.4,-14.,z),pi,'xcore'); wallart(b,q,(24.6,-33.68),(12.,-33.68),z,3.3,5,'gbfs',bay=3.1); wallart(b,q,(24.76,15.6),(24.76,5.2),z,3.3,3,'sm',bay=1.9) if False else None; raft(b,q,(18.2,-27.8),11.,7.4,z+4.3,z+h); raft(b,q,(18.,-8.),9.,9.,z+4.3,z+h); raft(b,q,(18.5,10.4),4.4,7.,z+4.3,z+h); duct(b,q,(12.6,-20.,z+4.75),(24.4,-20.,z+4.75)); rug(b,q,(18.2,-27.8,z),0.,12.,8.4,'PLAIN_4b5a52_.95','PLAIN_64776c_.95'); greens(b,q,(20.,-18.2,z),pi/2,6.,1.75,11); wallart(b,q,(11.4,-33.68),(-11.4,-33.68),z,3.3,7,'msps',bay=3.2); raft(b,q,(0,-18.),9.,9.,z+4.35,z+h); [greens(b,q,(x,-25.4,z),pi/2,4.,1.5,i) for i,x in enumerate((-7.4,7.4))]; [rug(b,q,(x,12.,z),0.,3.4,2.4,CRP,'PLAIN_5d6f76_.95') for x in(-5.,5.)]; raft(b,q,(0,8.4),16.,11.,z+4.5,z+h,'PLAIN_dfe4e4_.6'); glasswall(b,q,(F,5.),(24.8,5.),z,z+h,2.2,1,W2,.08,cut=[(2.,4.2,2.9)]); sdoor(b,q,(14.9,5.,z),pi/2,2.,2.6,0,W2); meet(b,q,(19.,10.4,z),0.,5.6,10); plate(b,q,(24.7,10.4,z+2.),pi,3.2,1.5,'exch',3); b.boxes([(24.85,5.4,z+h/2)],[(.16,20.6,h)],LIN); b.col((24.85,5.4,z+h/2),(.2,20.6,h)); [seats(b,q,(x,-1.,z),0.,4) for x in(27.4,)]; [palms(b,q,(x,y,z),.6,.55,2,.5) for x,y in((32.4,13.6),(32.4,-5.),(13.2,-20.))]; [bulb(b,(x,y,z+4.4)) for x,y in((18,-28),(18,-14),(19,0),(19,10.4),(29,0),(29,-24))]
    sofa(b,q,(32.8,5.,z),pi,3.,TEA); table(b,q,(30.8,5.,z),.5,.42,WLT); npc(b,(31.6,9.6,z),0.1,'look')
    # the middle: water, a place to wait
    vend(b,q,(-4.,-33.2,z),pi/2); vend(b,q,(-2.,-33.2,z),pi/2,'PLAIN_8a3f22_.4_.1'); seats(b,q,(3.6,-31.6,z),pi/2,5); basins(b,q,(-11.5,-24.,z),0.,3) if False else None; rug(b,q,(0,-18.,z),0.,9.,9.,CRP2,'PLAIN_7d7062_.95'); [sofa(b,q,(x,-18.,z),a,3.,SND) for x,a in((-3.2,0.),(3.2,pi))]; table(b,q,(0,-18.,z),.6,.42,WLT); palms(b,q,(0,-24.,z),1.,.7,0,.8); strip_(b,q,-11,11,-32,-9,z+h,5); bulb(b,(0,-18.,z+4.4)); bulb(b,(0,6.,z+4.4)); b.poly([(-11.6,Y0+.3,z+h-.01),(11.6,Y0+.3,z+h-.01),(11.6,15.8,z+h-.01),(-11.6,15.8,z+h-.01)],LIN,True) if False else None; wall(b,A((-11.8,Y0+.3),(11.8,Y0+.3)),z,z+h,LIN,sides=[1]); [sofa(b,q,(x,12.,z),-pi/2,2.6,GRV) for x in(-5.,5.)]; seats(b,q,(0,2.,z),pi/2,5)
@shop((-8,-9,19.1),34)
def institute(b,q):
    z=Z[3]; h=5.5
    if q==2: return
    wall(b,A((-33.8,Y0+.3),(24.8,Y0+.3)),z,z+h,'PLAIN_26323a_.8',sides=[1]); strip_(b,q,-33,24,-32,-9,z+h,5); strip_(b,q,-33,24,2,15,z+h,3); label(b,q,(0,-3.45,z+3.1),pi/2,'Institute of Long Orbits',6.4,.5,NVY); desk(b,q,(0,2.4,z),pi/2,3.6,NVY,LIN); npc(b,(0,1.3,z),pi/2,'guide'); fx(b,'use',(0,3.9,z),-pi/2,'firm','orbits')
    # the sphere in section, four metres high: shell, ribs, girdle, bough, spokes, axle
    with b.at((-22.,-20.,z)):
        b.lathe([(2.6,0),(2.6,.3),(2.4,.34),(0,.34)],DK,(44,16)[q]); b.col((0,0,.17),(4.8,4.8,.34)); c=A(0,0,2.55); n=(40,18)[q]
        for a in np.arange(9)*pi/8+.0: u=np.linspace(-pi/2,pi/2,(21,9)[q]); P=np.column_stack([2.*np.cos(u)*math.cos(a),2.*np.cos(u)*math.sin(a),2.*np.sin(u)])+c; b.rods(P[:-1],P[1:],.022,W,6)
        for h_ in(-1.5,-1.,-.5,.5,1.,1.5): ringrod(b,c+A(0,0,h_),math.sqrt(4-h_*h_),.012,STL,np.eye(3),n)
        b.lathe([(1.84,-.11),(1.84,.11),(1.78,.11),(1.78,-.11),(1.84,-.11)],W,(64,24)[q],c); b.lathe([(1.775,-.105),(1.775,.105)],'PLAIN_4f7a3a_.8',(64,24)[q],c,flip=True); b.lathe([(1.84,-.11),(1.84,.11),(1.78,.11),(1.78,-.11),(1.84,-.11)],W,(64,24)[q],c,Rx(pi/2),a0=0,a1=pi); b.rod(c-A(0,0,2.1),c+A(0,0,2.1),.07,STL,10); [b.rod(c,c+A(1.8*math.cos(a),1.8*math.sin(a),0),.022,STL,6) for a in np.arange(6)*pi/3]; b.rod((0,0,.34),(0,0,.5),.2,DK,12)
        rls(b,q,(-3.4,3.4),(3.4,3.4),0) if False else None
    [plaque_(b,q,(-22.+3.4*math.cos(a),-20.+3.4*math.sin(a),z),a,k) for a,k in((1.57,'xsphere'),(0.,'xspin'),(-1.57,'xrim'))]
    wallart(b,q,(24.6,-33.68),(14.4,-33.68),z,3.5,1,'bgp'); wallart(b,q,(-8.4,-33.68),(-33.6,-33.68),z,3.5,4,'sbpmsg'); raft(b,q,(0,8.6),22.,12.,z+4.6,z+h); raft(b,q,(-24.,9.4),17.,10.,z+4.6,z+h,'PLAIN_2f4a5c_.6'); duct(b,q,(-33.2,-9.4,z+4.9),(24.4,-9.4,z+4.9)); duct(b,q,(14.4,-33.,z+4.84),(14.4,-9.9,z+4.84),.2); rug(b,q,(-24.,9.3,z),0.,18.,11.6,CRP,'PLAIN_5d6f76_.95'); [greens(b,q,(x,-14.6,z),pi/2,6.,1.5,i) for i,x in enumerate((-12.4,13.))]; [vitrine(b,q,(x,y,z),a,1.5,2.4,k,i+9) for i,(x,y,a,k) in enumerate(((-31.6,-12.6,0.,1),(-31.6,-27.6,0.,3),(-12.6,-28.8,pi/2,2),(21.4,-22.2,pi,1)))]
    q<2 and (b.lathe([(3.05,0),(3.05,.10),(2.9,.10),(2.9,0),(3.05,0)],WHT,(64,24)[q],(-22.,-20.,z+5.)),[b.rod((-22+2.97*math.cos(a),-20+2.97*math.sin(a),z+5.1),(-22+2.97*math.cos(a),-20+2.97*math.sin(a),z+h),.008,STL,4) for a in(0,2.1,4.2)])
    for i,(x,y,r_,c_) in enumerate(((-9.6,-24.4,.34,'PLAIN_c8a06a_.6'),(-6.2,-20.6,.20,'PLAIN_6f97b8_.4'),(-1.8,-24.2,.27,'PLAIN_a8492c_.6'),(1.9,-20.,.40,'PLAIN_3f7f6a_.5'),(6.4,-24.6,.30,'PLAIN_9a3020_.5'),(9.8,-20.2,.42,'PLAIN_2f86b8_.3'),(3.9,-26.2,.16,CER))): # worlds on strings
        q<2 and (b.lathe([(r_*math.cos(v),r_*math.sin(v)) for v in np.linspace(-pi/2,pi/2,(15,7)[q])],c_,(26,10)[q],(x,y,z+3.5+.35*(i%3)),sharp=False),b.rod((x,y,z+3.5+.35*(i%3)+r_),(x,y,z+h),.005,STL,4)); q==0 and i in(0,5) and ringo(b,(x,y,z+3.5+.35*(i%3)),r_*1.6,.02,BRS,Rx(.4)@Ry(.2),44)
    # three tables of orbits: balls on rings, as the old books drew them
    for i,(x,y,k) in enumerate(((-8.,-22.,'xsol'),(0.,-22.,'xast'),(8.,-22.,'xhel'))):
        with b.at((x,y,z)):
            b.lathe([(1.5,.0),(1.3,.05),(.5,.12),(.3,.7),(.5,.82),(1.62,.86),(1.62,.92),(0,.92)],DK,(40,14)[q]); b.col((0,0,.46),(2.6,2.6,.92)); b.lathe([(0,0)]+[(.16*math.sin(u),.16-.16*math.cos(u)) for u in np.linspace(.2,pi-.2,8)]+[(0,.32)],['EMIT_ffd890_3','EMIT_ff7a50_3','EMIT_bfe0ff_3'][i],(18,8)[q],(0,0,.94),sharp=False)
            for j,r in enumerate(((.38,.56,.78,1.05,1.32,1.5),(.5,.8,1.1,1.4),(.6,1.,1.4))[i]): ringrod(b,(0,0,.935),r,.006,BRS,np.eye(3),(44,16)[q]); u=j*2.1+i; s=.028+.02*((j*5+i)%3); b.lathe([(0,-1)]+[(math.cos(v),math.sin(v)) for v in np.linspace(-1.2,1.2,7)]+[(0,1)],PAL[(i*4+j)%10],12,(r*math.cos(u),r*math.sin(u),.935+s),np.eye(3)*s,sharp=False) if q==0 else None
        plaque_(b,q,(x,y+2.1,z),pi/2,k)
    # a room for talks: four rows, and a screen that shows what the collectors send
    x0=-33.6; glasswall(b,q,(-33.8,3.),(-14.,3.),z,z+h,2.2,1,NVY,.08,cut=[(13.,15.4,2.9)]); sdoor(b,q,(-19.6,3.,z),pi/2,2.2,2.6,0,NVY); glasswall(b,q,(-14.,3.),(-14.,15.8),z,z+h,2.2,1,NVY,.08); plate(b,q,(-33.3,9.4,z+2.5),0.,5.6,3.,'exch',4); [seats(b,q,(x,y,z),pi,5,NVY,TEA) for x in(-27.,-24.6,-22.2,-19.8) for y in(6.8,11.8)]; b.boxes([(-30.6,5.4,z+.55)],[(.5,.7,1.1)],WLT,bev=.02); b.col((-30.6,5.4,z+.55),(.5,.7,1.1)); npc(b,(-31.4,5.4,z),0.,'teacher')
    # benches where things are weighed, and the plants that were up there first
    for i,y in enumerate((-31.,-27.)): work(b,q,(21.,y,z),pi/2 if False else 0.,TEA,80+i)
    [bench_(b,q,(x,-33.,z),pi/2,3.,i+1) for i,x in enumerate((-6.,0.,6.,12.))]; [npc(b,(x,-31.6,z),-pi/2,'fix') for x in(-6.,6.)]; [palms(b,q,(x,y,z),.7,.6,k,.6) for x,y,k in((-12.,13.4,1),(12.,13.4,2),(21.,13.4,0),(-32.,-31.6,2),(21.,-12.,1))]; [bulb(b,(x,y,z+4.6)) for x,y in((-22,-20),(-8,-22),(8,-22),(-24,9.4),(0,8),(18,8),(18,-28))]
    for i,(x,y) in enumerate(((8.,10.),(16.,10.),(16.,3.6))): show(b,q,(x,y,z),pi/2,2.6,(i+1)%3)
    plaque_(b,q,(12.,8.,z),pi/2,'xseed'); [npc(b,(x,y,z),a,'look') for x,y,a in((-18.4,-18.,pi),(-8.4,-19.2,-1.6),(8.2,8.3,1.5),(29.6,13.4,1.4))]; sofa(b,q,(32.8,3.,z),pi,3.,SND); sofa(b,q,(32.8,8.,z),pi,3.,SND)
@shop((-20,-9,25.2),30)
def boardroom(b,q):
    z=Z[4]; h=5.2; F=-11.8
    if q==2: return
    room(b,q,-33.8,F,-8.,Y1-.2,z,h,'MEGA_6a4f36_.5_0_o',CRP,'xXY','PLAIN_3a2f26_.7',False); coffers(b,q,-33.7,F-.1,-7.9,Y1-.3,z+h,3.3,.42,.16,WLT); pilasters(b,q,[(x,-7.99,pi/2) for x in(-32.4,-28.8,-27.,-18.2,-16.4,-12.8)],z,h-.5); glasswall(b,q,(F,-8.),(F,Y1-.2),z,z+h,2.2,1,BRZ,.09,cut=[(3.,5.4,2.9)]); sdoor(b,q,(F,-3.8,z),0.,2.2,2.6,0,BRZ); label(b,q,(F+.12,.6,z+2.2),0.,'The board sits on first days. Otherwise come in',4.4,.34,BRZ)
    # the table: cut from one plank of the first ship
    with b.at((-22.6,4.6,z),Rz(pi/2)):
        P=ell(1.05,5.6,(40,16)[q],p=3.2); b.prism(P,.70,.77,WDK); b.prism(off(P,-.55),.772,.776,'PLAIN_2b2017_.35'); b.boxes([(0,s*3.2,.35) for s in(1,-1)],[(1.,.16,.70)],BRZ,bev=.02); b.cols.append(('prism',turn(P,ta(b,0.))+tp(b,(0,0,0))[:2],z,z+.77))
        for s in(1,-1):
            for i in range(7):
                with b.at((s*1.55,(i-3)*1.42,0),Rz(0. if s<0 else pi)): b.boxes([(0,0,.47)],[(.54,.56,.09)],NVY,bev=.035); b.boxes([(-.27,0,.86)],[(.07,.54,.66)],NVY,bev=.03); b.boxes([(.02,t*.30,.64) for t in(1,-1)],[(.42,.05,.05)],WDK,bev=.01); b.rod((0,0,.06),(0,0,.44),.035,STL,8); b.lathe([(.28,0),(.26,.03),(.05,.06)],STL,(16,6)[q]); fx(b,'seat',(.02,0,.51),0.); b.col((-.05,0,.5),(.6,.56,1.))
        q==0 and [b.lathe([(.034,0),(.036,.11),(.033,.11),(.03,.01),(0,.01)],'PLAIN_cfe0e4_.08',12,(s*.8,(i-3)*1.42+.25,.777)) for s in(1,-1) for i in range(7)]; q==0 and [b.boxes([(s*.74,(i-3)*1.42,.78)],[(.22,.30,.008)],[CER,DK][(i+(s>0))%2]) for s in(1,-1) for i in range(7)]
    [pend(b,q,(x,4.6,z+2.4),2.6,BRZ) for x in(-26.4,-22.6,-18.8)]; plate(b,q,(-22.6,-7.86,z+2.5),pi/2,6.4,2.6,'exch',0); [(b.boxes([(x,-7.84,z+2.4)],[(1.3,.05,1.8)],BRZ,bev=.02),q==0 and b.boxes([(x,-7.80,z+2.4)],[(1.14,.02,1.64)],PAL[i*3+1])) for i,x in enumerate((-30.6,-14.6))]; rug(b,q,(-22.6,4.6,z),0.,16.,7.,'PLAIN_5a2f2a_.95','PLAIN_6d3a34_.95'); b.boxes([(-22.6,14.6,z+.4)],[(9.,.5,.8)],WDK,bev=.02); b.col((-22.6,14.6,z+.4),(9.,.5,.8)); q==0 and ([pot(b,q,(x,14.6,z+.8),'bigleaf',.5,i,i,False) for i,x in enumerate((-26.6,-18.6))],[b.boxes([(-24.6+i*.05,14.6,z+.93)],[(.04,.22,.26)],PAL[i%10]) for i in range(11)],[b.lathe([(.07,0),(.09,.05),(.075,.15),(.03,.20),(.03,.27),(0,.27)],'PLAIN_cfe0e4_.08',14,(-21.6+i*.24,14.6,z+.8)) for i in range(3)],b.lathe([(.16,0),(.16,.015),(0,.015)],BRS,20,(-21.4,14.6,z+.795))); [palms(b,q,(x,y,z),.6,.55,1,.55) for x,y in((-32.4,-6.4),(-32.4,14.2),(-13.4,14.2))]; [bulb(b,(x,y,z+4.)) for x,y in((-28,4.6),(-17,4.6),(-22.6,-4))]; fx(b,'use',(-16.2,4.6,z),pi,'firm','board')
    wallart(b,q,(-12.,-33.68),(-33.6,-33.68),z,3.4,6,'psbpm'); wallart(b,q,(-33.6,-8.2),(-12.,-8.2),z,3.4,2,'pspf'); raft(b,q,(-22.,-20.6),15.,15.,z+4.35,z+h); rug(b,q,(-20.,-20.4,z),0.,10.,20.,'PLAIN_3a4754_.95','PLAIN_56677a_.95'); greens(b,q,(-25.6,-14.,z),0.,5.,1.5,3); duct(b,q,(-33.2,-9.2,z+4.8),(-12.2,-9.2,z+4.8))
    # behind it: the gallery from which one may watch
    wall(b,A((-33.8,Y0+.3),(-11.8,Y0+.3)),z,z+h,LIN,sides=[1]); b.boxes([(-22.8,-8.1,z+h/2)],[(22.,.14,h)],LIN); b.col((-22.8,-8.1,z+h/2),(22.,.2,h)); [seats(b,q,(-16.4,y,z),0.,5,NVY) for y in(-12.4,-16.4,-20.4,-24.4,-28.4)]; [show(b,q,(x,-32.6,z),pi/2,2.6,i) for i,x in enumerate((-30.,-25.))]; plaque_(b,q,(-27.5,-30.6,z),pi/2,'xfirst'); [npc(b,(x,y,z),a,'look') for x,y,a in((-14.,-14.,0.),(-13.9,-22.,0.),(-29.6,-30.8,-1.5))]; sofa(b,q,(-32.8,-16.,z),0.,3.,GRV); sofa(b,q,(-32.8,-22.,z),0.,3.,GRV); bulb(b,(-22,-20,z+4.2)); strip_(b,q,-33,-12.4,-33,-9,z+h,4)
@shop((6,-9,25.2),32)
def floor_(b,q):
    """the trading floor: a ring of desks round a globe of the city's power"""
    z=Z[4]; h=5.2; c=A(6.4,-21.)
    if q==2: return
    wall(b,A((-11.8,Y0+.3),(24.8,Y0+.3)),z,z+h,'PLAIN_20262c_.8',sides=[1]); n=(40,16)[q]; b.poly(np.column_stack([ngon(n,9.6,c),np.full(n,z+.006)]),CRP); ring(b,ngon(n,9.6,c),ngon(n,9.9,c),z+.009,BRS)
    with b.at((*c,z)):
        b.lathe([(1.9,0),(1.9,.5),(1.7,.56),(1.0,.60),(0,.60)],DK,n); b.col((0,0,.3),(3.4,3.4,.6)); u=np.linspace(-pi/2+.1,pi/2-.1,(15,7)[q]); b.lathe([(0,-1.5)]+[(1.5*math.cos(v),1.5*math.sin(v)) for v in u]+[(0,1.5)],'EMIT_0d2c3c_.9',n,(0,0,2.25),sharp=False); [ringrod(b,(0,0,2.25),1.53,.016,m_,R,(48,20)[q]) for m_,R in((CYA,np.eye(3)),('EMIT_ffb45a_2',Rx(pi/2)))]; [ringrod(b,(0,0,2.25+1.53*math.sin(v)),1.53*math.cos(v),.006,CYA,np.eye(3),(40,16)[q]) for v in(-.9,-.45,.45,.9)]; q==0 and b.boxes([tuple(A(1.56*math.cos(a)*math.cos(e),1.56*math.sin(a)*math.cos(e),2.25+1.56*math.sin(e))) for a,e in zip(np.arange(24)*2.4,np.linspace(-1.1,1.1,24))],[(.06,.06,.06)],'EMIT_ffe2a0_4')
        for r,m_,w in((4.,10,NVY),(6.9,16,GRV)):
            for i in range(m_):
                a=(i+.5)*2*pi/m_
                if abs(wrapa(a-pi/2))<.34: continue
                work(b,q,(r*math.cos(a),r*math.sin(a),0),a,w,100+i+int(r)*9); felt(b,q,((r-.43)*math.cos(a),(r-.43)*math.sin(a),0),a,1.6,.34,.75,2 if r>5 else 0)
        # six screens in a ring overhead
        for i in range(6): a=(i+.5)*pi/3; plate(b,q,(3.1*math.cos(a),3.1*math.sin(a),4.3),a,2.9,1.1,'exch',i%5); q==0 and b.rods([(3.05*math.cos(a+d),3.05*math.sin(a+d),4.85) for d in(-.3,.3)],[(3.05*math.cos(a+d),3.05*math.sin(a+d),h) for d in(-.3,.3)],.014,STL,5)
    wallart(b,q,(24.6,-33.68),(17.4,-33.68),z,3.4,2,'sf',bay=2.4); wallart(b,q,(-5.4,-33.68),(-11.6,-33.68),z,3.4,1,'sb',bay=2.1); [plate(b,q,(x,-33.56,z+2.5),pi/2,6.6,2.8,'exch',k) for x,k in((-1.2,0),(6.2,1),(13.4,4))]; greens(b,q,(-6.4,-20.,z),0.,9.,1.75,21); greens(b,q,(19.6,-20.,z),0.,9.,1.75,22); duct(b,q,(-11.4,-9.3,z+4.8),(24.4,-9.3,z+4.8))
    if q<2: # baffles of felt that stand round the globe like the rays of a star
        for i in range(24): a=(i+.5)*pi/12; b.boxes([(c[0]+6.9*math.cos(a),c[1]+6.9*math.sin(a),z+4.72)],[(4.2,.06,.52)],FLT[i%3*2%5],R=[Rz(a)],bev=.02 if q==0 else 0); q==0 and b.rods([(c[0]+r_*math.cos(a),c[1]+r_*math.sin(a),z+4.97) for r_ in(5.3,8.5)],[(c[0]+r_*math.cos(a),c[1]+r_*math.sin(a),z+h) for r_ in(5.3,8.5)],.006,STL,3)
    raft(b,q,(8.,8.4),28.,9.,z+4.4,z+h); rug(b,q,(10.,8.6,z),0.,24.,8.,'PLAIN_6b5f52_.95','PLAIN_82745f_.95'); label(b,q,(0,-3.45,z+3.1),pi/2,'The Floor. Quiet, please, somebody is buying ice',7.4,.42,DK); fx(b,'use',(4.6,-11.6,z),-pi/2,'firm','floor'); desk(b,q,(4.6,-10.,z),pi/2,3.,DK,STD) if False else None
    [bulb(b,(c[0]+6*math.cos(a),c[1]+6*math.sin(a),z+4.4)) for a in(.5,2.1,3.7,5.3)]; strip_(b,q,-11.,24.,2.,15.,z+h,3)
    # in front: coffee that is always on, and windows
    with b.at((6.,1.2,z),Rz(pi/2)): b.boxes([(0,0,.5)],[(.7,6.,1.)],WLT,bev=.02); b.boxes([(0,0,1.02)],[(.8,6.1,.05)],MRB); b.col((0,0,.5),(.8,6.,1.)); coffee(b,q,(-.1,1.4,1.05),0.); q==0 and pastry(b,q,(.0,-1.2,1.05),0.,1.6)
    fx(b,'use',(6.,2.6,z),-pi/2,'cafe','The pantry'); npc(b,(8.,0.,z),pi/2,'barista'); [dine(b,q,(x,y,z),.6*i,3,.42,[TEA,OCH,GRV][i%3]) for i,(x,y) in enumerate(((0.,8.),(5.,10.),(10.,8.),(15.,10.4),(20.,7.6)))]; [palms(b,q,(x,13.8,z),.65,.6,k,.55) for x,k in((-9.,0),(2.,1),(13.,2),(24.,0))]; [sofa(b,q,(32.8,y,z),pi,2.8,NVY) for y in(-2.,3.,8.,13.)]; [bulb(b,(x,7.,z+4.2)) for x in(0,14,28)]; [npc(b,(x,y,z),a,'look') for x,y,a in((30.4,-12.,0.),(1.,14.6,1.5),(18.,14.6,1.7))]; vend(b,q,(24.2,-32.,z),pi)
@shop((-17,-13,132.8),26)
def lounge(b,q):
    z=S[0]; h=5.4
    if q==2: return
    b.poly([(-28.4,-29.4,z+.008),(-8.,-29.4,z+.008),(-8.,1.4,z+.008),(-28.4,1.4,z+.008)],CRP2); strip_(b,q,-27,-9,-28,0,z+h,7,WRM); cafe(b,q,(-9.6,-18.,z),pi,7.,'Above It',3.2)
    with b.at((-7.2,-18.,z)): b.boxes([(0,0,1.5)],[(.16,9.,3.)],WDK,bev=.02); b.col((0,0,1.5),(.2,9.,3.))
    for i,(y,m_) in enumerate(((-25.6,SND),(-18.4,GRV),(-11.2,RSE),(-4.,SND))): sofa(b,q,(-24.6,y-1.7,z),pi/2+pi/2,2.2,m_) if False else None; sofa(b,q,(-25.4,y-1.6,z),pi/2,2.4,m_); sofa(b,q,(-25.4,y+1.6,z),-pi/2,2.4,m_); table(b,q,(-25.4,y,z),.45,.42,WLT); standlamp(b,q,(-23.2,y+1.6,z)) if i%2 else None
    for i,(x,y) in enumerate(((-19.,-26.),(-14.,-26.6),(-19.,-20.),(-19.,-8.),(-14.,-5.),(-19.,-2.2),(-11.4,-.8))): dine(b,q,(x,y,z),.7*i,2+i%2,.40,[RSE,GRV,OCH][i%3])
    [rug(b,q,(-25.4,y,z+.01),0.,4.4,5.6,m_,n_) for y,m_,n_ in((-25.6,'PLAIN_7a5a44_.95','PLAIN_97755a_.95'),(-18.4,'PLAIN_3c4f46_.95','PLAIN_56695f_.95'),(-11.2,'PLAIN_6a3a36_.95','PLAIN_8a504a_.95'),(-4.,'PLAIN_7a5a44_.95','PLAIN_97755a_.95'))]; [greens(b,q,(-25.6,y,z),pi/2,3.6,1.5,i+30) for i,y in enumerate((-22.,-14.8,-7.6))]; b.poly(np.column_stack([ngon(40,3.4,(-14.,-11.4)),np.full(40,z+.02)]),'PLAIN_24323a_.95'); [raft(b,q,(-18.2,y),17.,6.,z+4.5,z+h-.1,WDK,WRM) for y in(-25.,-17.4,-9.8,-2.8)]; [dine(b,q,(x,y,z),.9*i,2+i%2,.40,[GRV,OCH,RSE][i%3]) for i,(x,y) in enumerate(((-17.,-23.2),(-12.2,-23.2),(-21.,-17.,),(-20.6,-11.4),(-16.6,-7.8),(-21.,-5.),(-10.8,-4.2),(-16.6,-1.6)))]; [(pend(b,q,(x,y,z+2.2),2.2,COP)) for x,y in((-19.,-26.),(-14.,-26.6),(-19.,-20.),(-19.,-8.),(-14.,-5.),(-19.,-2.2),(-17.,-23.2),(-12.2,-23.2))]
    # a piano, because somebody paid four tonnes of freight for it
    with b.at((-14.,-11.4,z),Rz(.5)):
        P=A((-.78,-1.),(.78,-1.),(.78,-.3),(.70,.35),(.35,.60),(.10,.95),(-.30,1.25),(-.66,1.2),(-.78,.9)); b.prism(P,.66,1.0,BLK,top=BLK); b.prism(off(P,-.03)+A(0,0),1.02,1.045,BLK); b.boxes([(0,-1.12,.72)],[(1.56,.30,.10)],BLK,bev=.01); b.boxes([(0,-1.14,.775)],[(1.36,.17,.02)],CER); q==0 and b.boxes([(x,-1.09,.79) for i,x in enumerate(np.linspace(-.66,.66,51)) if i%7 not in(0,3)],[(.012,.10,.016)],BLK); [b.rod((x,y,0),(x,y,.66),.05,BLK,8) for x,y in((-.62,-.85),(.62,-.85),(-.35,.95))]; b.boxes([(0,-1.75,.48)],[(.9,.36,.08)],BLK,bev=.02); b.boxes([(x,-1.75,.23) for x in(-.38,.38)],[(.05,.3,.46)],BLK); b.col((0,0,.5),(1.6,2.2,1.)); fx(b,'use',(0,-2.3,0),pi/2,'piano')
    [npc(b,(x,y,z),a,'look') for x,y,a in((-28.2,-14.8,pi),(-15.,1.3,1.6),(-17.2,1.2,1.5),(-20.,-29.3,-1.6))]; npc(b,(-16.6,-14.6,z),.5,'waiter'); [palms(b,q,(x,y,z),.6,.55,k,.5) for x,y,k in((-27.,-28.6,1),(-9.,-28.4,2),(-9.,.4,0))]; [bulb(b,(x,y,z+3.6)) for x,y in((-24,-24),(-24,-8),(-14,-24),(-14,-6),(-14,-14))]; label(b,q,(-7.05,-11.8,z+2.4),0.,'Lounge',2.,.36,WDK)
@shop((12,-12,132.8),28)
def lookout(b,q):
    z=S[0]; h=5.4
    if q==2: return
    # four panes in the floor of the bridge, on beams: a hundred metres of air under one's boots
    for x in(-2.6,2.6):
        for y in(-19.,-13.2): b.boxes([(x,y,z-.04)],[(4.98,5.68,.08)],GL,skip=((0,1),(0,-1),(1,1),(1,-1))); b.boxes([(x+s*2.44,y,z+.004) for s in(1,-1)]+[(x,y+s*2.80,z+.004) for s in(1,-1)],[(.14,5.7,.03)]*2+[(5.0,.14,.03)]*2,BRS); fx(b,'use',(x,y-1.,z),pi/2,'pane')
    wallart(b,q,(-7.1,-22.4),(-7.1,-13.6),z,3.,2,'spb',bay=2.9); [raft(b,q,(x,-14.),8.4,25.,z+4.6,z+h-.1,'PLAIN_dfe4e4_.6') for x in(13.,23.2)]; rug(b,q,(14.5,-15.,z),0.,7.,8.,CRP,'PLAIN_5d6f76_.95'); greens(b,q,(20.6,-22.,z),0.,5.,1.5,41); greens(b,q,(20.6,-7.,z),0.,4.,1.5,42)
    with b.at((14.5,-15.,z)): # the city as a table: its ring unrolled nine times as small as a street map
        b.lathe([(1.7,0),(1.5,.06),(.5,.14),(.34,.72),(.5,.84),(1.9,.88),(1.9,.96),(0,.96)],DK,(44,16)[q]); b.col((0,0,.48),(3.2,3.2,.96)); r=np.random.default_rng(12); H_A=np.arange(150)*2.399; H_H=.02+.13*r.random(150)**3; q==0 and (b.lathe([(1.86,.962),(1.5,.962)],'PLAIN_4f7a3a_.8',44,flip=True),b.lathe([(1.5,.963),(1.46,.963)],'PLAIN_3a6fa8_.2',44,flip=True),b.boxes([((1.54+.28*r_)*math.cos(a),(1.54+.28*r_)*math.sin(a),.962+hh/2) for a,r_,hh in zip(H_A,r.random(150),H_H)],[(.035,.035,hh) for hh in H_H],CER,R=[Rz(a) for a in H_A]),b.boxes([(1.68*math.cos(.9),1.68*math.sin(.9),1.1)],[(.05,.05,.27)],BRS),[b.rod((1.44*math.cos(a),1.44*math.sin(a),.97),(0,0,1.3),.006,STL,5) for a in np.arange(6)*pi/3],b.rod((0,0,.96),(0,0,1.42),.03,STL,10))
    label(b,q,(0,-23.7,z+3.),pi/2,'The pane carries eleven tonnes. You are not the eleventh',5.6,.34,W2)
    for i,(x,y,a) in enumerate(((27.2,-24.,0.),(27.2,-14.,0.),(27.2,-5.,0.),(22.,.4,pi/2),(13.,.4,pi/2),(12.,-28.4,-pi/2))): # telescopes on posts
        with b.at((x,y,z),Rz(a)): b.lathe([(.30,0),(.30,.05),(.09,.12),(.07,1.1),(.12,1.16),(0,1.18)],W,(18,8)[q]); b.rod((-.34,0,1.28),(.40,0,1.42),.085,W,(16,8)[q],cap=True); b.rod((.38,0,1.415),(.50,0,1.44),.10,DK,(16,8)[q],cap=True); b.rod((-.44,0,1.26),(-.32,0,1.285),.045,DK,10,cap=True); b.col((0,0,.6),(.5,.5,1.2)); fx(b,'use',(-.95,0,0),0.,'view',i)
    [seats(b,q,(17.,y,z),0.,5,TEA) for y in(-25.,-10.,-3.)]; [seats(b,q,(12.,y,z),pi,5,TEA) for y in(-20.,-8.)]; [plaque_(b,q,(x,y,z),a,k) for x,y,a,k in((25.4,-19.,pi,'xview'),(17.6,-1.6,-pi/2,'xup'))]; strip_(b,q,8,27,-28,0,z+h,7); strip_(b,q,-6,6,-23,-8,z+h,4); [npc(b,(x,y,z),a,'look') for x,y,a in((28.,-19.,0.),(20.,1.2,1.5),(0.6,-17.,-1.2),(10.,-29.2,-1.6),(28.1,-9.6,.1))]; npc(b,(8.6,1.,z),1.4,'guide')
    [palms(b,q,(x,y,z),.6,.55,k,.5) for x,y,k in((9.,-28.6,1),(26.,-28.4,2),(5.6,.6,0),(-5.6,.6,0))]; [bulb(b,(x,y,z+4.2)) for x,y in((0,-16),(0,-1),(14,-24),(14,-6),(25,-10))]; vend(b,q,(8.2,-26.,z),0.); label(b,q,(0,-3.4,z+2.9),pi/2,'Down to the lobby. Long Meridian: one floor up',4.8,.3,W2)
@shop((8,-12,139),30)
def meridian(b,q):
    """the restaurant: a kitchen of arms behind glass, tables along the windows"""
    z=S[1]; h=5.2
    if q==2: return
    rug(b,q,(0,-1.2,z),0.,12.,4.4,'PLAIN_2b3c48_.95','PLAIN_3b5060_.95'); desk(b,q,(8.6,-4.6,z),pi*.75,2.4,WDK,MRB); npc(b,(9.5,-5.4,z),pi*.75,'desk'); label(b,q,(0,-3.4,z+2.9),pi/2,'LONG MERIDIAN',5.,.5,WDK)
    cafe(b,q,(0,-20.6,z),pi/2,11.,'Long Meridian',3.); [arm(b,q,(x,-22.,z),pi/2,1.0,'show') for x in(-4.2,-1.4,1.4,4.2)]; glasswall(b,q,(-6.9,-18.2),(-6.9,-23.9),z,z+h,1.9,1,WDK,.08); glasswall(b,q,(6.9,-23.9),(6.9,-18.2),z,z+h,1.9,1,WDK,.08)
    n=0
    for x,y,a in((26.6,-25.,0.),(26.8,-20.,0.),(26.8,-15.,0.),(26.8,-10.,0.),(26.6,-5.,0.),(23.,-.2,pi/2),(18.,-.2,pi/2),(13.,-.2,pi/2),(10.,-27.6,pi/2),(15.,-27.6,pi/2),(13.,-20.,.6),(13.,-13.,.3),(17.,-7.,.9),(22.6,-9.,.2),(10.,-9.4,.8)): n+=1; dine(b,q,(x,y,z),a,4 if n%3==0 else 2,.52 if n%3==0 else .42,[RSE,NVY,SND][n%3]); pend(b,q,(x,y,z+2.1),2.9,BRS); bulb(b,(x,y,z+2.)) if n%3==0 else None
    [raft(b,q,(18.,y),18.,5.6,z+4.55,z+h-.05,WDK,WRM) for y in(-25.,-18.6,-12.2,-5.8,-.4)]; b.poly([(8.,-29.2,z+.012),(28.2,-29.2,z+.012),(28.2,1.2,z+.012),(8.,1.2,z+.012)],'PLAIN_3a3f46_.95'); [greens(b,q,(x,y,z),a,3.,1.5,i+50) for i,(x,y,a) in enumerate(((20.,-12.4,pi/2),(15.4,-9.8,0.),(11.6,-16.6,pi/2),(18.6,-19.4,0.),(23.6,-12.6,pi/2)))]; wallart(b,q,(7.1,-23.8),(7.1,-18.4),z,3.,4,'bs',bay=2.6) if False else None; strip_(b,q,-6,6,-17,-1,z+h,3,WRM); [npc(b,(x,y,z),a,'waiter') for x,y,a in((15.,-16.6,1.),(20.6,-3.6,2.6))]; [npc(b,(x,y,z),a,'look') for x,y,a in((3.2,-1.,1.5),(-2.4,1.1,1.6))]; [bulb(b,(x,y,z+4.)) for x,y in((0,-14),(0,-2),(14,-16))]; plaque_(b,q,(-4.,-2.,z),pi/2,'xmer'); [palms(b,q,(x,y,z),.6,.55,k,.5) for x,y,k in((5.8,.6,2),(25.,-28.2,1))]; prev=None
@shop((-18,-13,139),26)
def garden(b,q):
    """the other half: a small wood a hundred and thirty-seven metres above the street"""
    z=S[1]; h=5.2
    if q==2: return
    P=ell(7.6,11.5,(36,14)[q],(-19.,-14.),p=2.5); bed(b,q,P,z,.5,WLT,LW,.24); r=np.random.default_rng(3); [tree(-19.+7.*rr_*math.cos(a)*.8,-14.+11.*rr_*math.sin(a)*.8,z+.5,int(k),.42+.14*float(s)) for a,rr_,k,s in zip(np.arange(13)*2.4,np.linspace(.15,.95,13),r.integers(0,4,13),r.random(13))]; q==0 and lumps(b,0,[(4,-19.+6*math.cos(a),-14.+9.6*math.sin(a),z+.5,.6,a) for a in np.arange(0,6.2,.5)]) if False else None
    [leafs(b,(-19.+6.6*math.cos(a)*r_,-14.+10.4*math.sin(a)*r_,z+.46),.5+.25*((i*7)%5)/5,i) for i,(a,r_) in enumerate(zip(np.arange(60)*2.399,np.sqrt(np.linspace(.03,.98,60))))] if q==0 else None; rug(b,q,(-9.9,-13.,z),0.,3.6,22.,'PLAIN_4b5a46_.95','PLAIN_65775c_.95'); [bench(b,x,y,z,a) for x,y,a in((-27.6,-20.,0.),(-27.6,-14.,0.),(-27.6,-8.,0.),(-10.,-20.,pi),(-10.,-8.,pi))]; [standlamp(b,q,(x,y,z)) for x,y in((-27.8,-17.),(-27.8,-11.),(-9.6,-14.))]; b.boxes([(-7.1,-27.,z+1.5)],[(.16,6.,3.)],WDK); label(b,q,(-9.8,.2,z+2.6),-pi/2-.0,'A quiet wood. Phones sleep here',3.4,.3,W2) if False else None
    [(b.boxes([(-10.4,y,z+.37)],[(1.1,2.4,.05)],WLT,bev=.01),b.boxes([(-10.4,y+s*1.,z+.18) for s in(1,-1)],[(.9,.08,.35)],DK),b.col((-10.4,y,z+.2),(1.1,2.4,.4))) for y in(-2.6,)]; birds(b,(-19.,-14.,z+3.4,z+4.6),4.,9,2) if q==0 else None; [npc(b,(x,y,z),a,'look') for x,y,a in((-28.1,-4.6,pi),(-16.,1.2,1.5))]; npc(b,(-10.6,-11.4,z),pi,'gardener'); [bulb(b,(x,y,z+4.)) for x,y in((-19,-22),(-19,-6),(-10,-14))]; strip_(b,q,-27,-9,-28,0,z+h,5); plaque_(b,q,(-11.,-16.6,z),0.,'xwood')
def wrapa(a): return (a+pi)%(2*pi)-pi
house('exchange',shell,'EXT','EX',{'a':((150,235,70),(0,-6,92),24,'x'),'b':((0,46.,1.75),(0,0,9.),18,'x'),'c':((12.,13.6,1.75),(-10,2.,3.6),15,'x'),'d':((5.,-9.6,1.7),(-3,-28,1.9),16,0),'e':((-12.,-1.4,Z[1]+1.7),(-26,-26,Z[1]+.9),16,0),'f':((8.6,-10.2,Z[1]+1.7),(4,-32,Z[1]+1.2),16,0),'g':((-13.,-5.4,Z[2]+1.7),(-28,-20,Z[2]+1.),16,0),'h':((13.,-9.,Z[2]+1.7),(22,-28,Z[2]+1.),16,0),'i':((-13.,-9.6,Z[3]+1.7),(-24,-22,Z[3]+1.8),17,0),'j':((-15.,13.,Z[3]+1.7),(-32,6,Z[3]+1.9),16,0),'k':((-13.,14.,Z[4]+1.7),(-28,0,Z[4]+1.2),16,0),'l':((1.,-9.8,Z[4]+1.9),(8,-24,Z[4]+2.),16,0),'m':((-10.,-1.,S[0]+1.7),(-22,-18,S[0]+1.2),16,'x'),'n':((5.6,-8.,S[0]+1.7),(-2,-20,S[0]+.3),16,'x'),'o':((9.,-3.,S[1]+1.7),(24,-18,S[1]+1.3),16,'x'),'p':((-9.,-1.,S[1]+1.7),(-22,-18,S[1]+1.5),16,'x'),'q':((22.,-8.,S[1]+1.7),(-4,-21,S[1]+1.4),18,0),'r':((34.,58.,118.),(0,-10,135.),30,'x')},'ex',arms=True,sun=(50,0,35))
