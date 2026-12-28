"""THE LONG GLASSHOUSE of the Verdure Terraces: 84 by 100 m. A vault of glass over a garden from the wet end (behind, a fall over rocks) to the dry end (in front, towards the station), a walk through the crowns at the height of the first floor; in the west wing the Open School below and the library above, in the east wing the farm below and a cafe above, gardens on both roofs.
Middle at sector 447, 94 m towards the ships; +y looks at the station. VRD is the house, VR00.. its rooms.
verdure.py [shot v=abc] -> raw/hel_verdure.glb, src/helion/verdure.json"""
from hp import *
reset(); Z=[.02,5.85,11.65]; X0=17.; X1=41.4; Y0,Y1=-48.,36.; HF=4.5; PAV='MEGA_b9ab95_.8_0_p'; STEEL='MEGA_dfe3e4_.4_.1_w'; FALL='MEGA_7fa0a6_.1_0_f'; DECKW='MEGA_9a7752_.6_0_o'
def arch(y,n=24,r=0.,z0=6.,h=14.5): t=np.linspace(0,pi,n+1); return np.column_stack([(X0+r)*np.cos(t),np.full(n+1,y),z0+(h+r)*np.sin(t)])
def sign(b,q,p,a,k): # a word about a plant: a small slate on a stick
    b.boxes([(p[0],p[1],p[2]+.52)],[(.03,.30,.20)],DK,R=[Rz(a)@Ry(-.5)]); q==0 and (b.rod((p[0],p[1],p[2]),(p[0],p[1],p[2]+.5),.01,STL,5),b.boxes([(p[0]+.02*math.cos(a),p[1]+.02*math.sin(a),p[2]+.532)],[(.01,.25,.15)],LIN,R=[Rz(a)@Ry(-.5)])); fx(b,'use',(p[0]+.75*math.cos(a),p[1]+.75*math.sin(a),p[2]),a+pi,'plaque',k)
def path_(b,q,P,w,z,m=DECKW,th=.16,rails=True,name=''):
    """a wooden way in the air along points P: boards, beams, posts with nets"""
    P=A(*P)[:,:2]; T=nrm(np.gradient(P,axis=0)); N=np.column_stack([-T[:,1],T[:,0]]); L_=P+N*w/2; R_=P-N*w/2
    for i in range(len(P)-1):
        d=P[i+1]-P[i]; l=np.linalg.norm(d); a=math.atan2(d[1],d[0]); c=(P[i]+P[i+1])/2; b.boxes([(*c,z-.03)],[(l+.35,w,.06)],m,R=[Rz(a)]); b.boxes([(*(c+s*N[i]*w*.36),z-.17) for s in(1,-1)],[(l+.2,.12,.22)]*2,WDK,R=[Rz(a)]*2); b.cols.append(('box',(*c,z-.15),(l+.35,w,.30),a))
    if rails:
        for Q in(L_,R_):
            for i in range(len(Q)-1): rl(b,q,Q[i],Q[i+1],z,1.12) if False else None
            b.rods([(*p,z+1.1) for p in Q[:-1]],[(*p,z+1.1) for p in Q[1:]],.035,WLT,8 if q==0 else 4); b.rods([(*p,z-.2) for p in Q],[(*p,z+1.12) for p in Q],.03,BRS if q else STL,6)
            if q==0: k=5; b.rods([(*p,z+.18*(j+1)) for p in Q[:-1] for j in range(k)],[(*p,z+.18*(j+1)) for p in Q[1:] for j in range(k)],.006,STL,3)
            for i in range(len(Q)-1): d=Q[i+1]-Q[i]; b.col((*(Q[i]+Q[i+1])/2,z+.55),(np.linalg.norm(d)+.1,.08,1.1),Rz(math.atan2(d[1],d[0])))
WALK=[(-17.,-12.),(-13.4,-12.6),(-9.6,-15.4),(-5.6,-17.2),(-1.4,-16.2),(2.6,-13.4),(6.6,-11.6),(10.6,-11.8),(14.,-12.),(17.,-12.)]
def shell(q):
    b=Big(f'VRD_{q}',61); b.poly([(-42,-50,.02),(42,-50,.02),(42,50,.02),(-42,50,.02)],PAV); b.cols.append(('box',(0,0,-.48),(84,100,1.),0))
    # the vault: ribs every four metres, rails along it, glass between
    YR=np.arange(Y0,Y1+.1,4.); n=(28,12,6)[q]; G=[arch(y,n) for y in YR]
    for i in range(len(YR)-1): b.sheet(np.stack([G[i],G[i+1]]),GL if q<2 else 'MEGA_8fb0aa_.12_0_w',None,True)
    if q<2:
        for y in YR:
            P=arch(y,(30,12)[q],.10); T=nrm(np.gradient(P,axis=0)); N=np.tile(A(0,1,0),(len(P),1)); H=np.cross(T,N); b.sweep([(-.10,-.14),(.10,-.14),(.10,.16),(-.10,.16)],P,N,H,STEEL,closed=True); b.boxes([(s*X0,y,3.) for s in(1,-1)],[(.42,.42,6.)],STEEL,bev=.05 if q==0 else 0); [b.col((s*X0,y,3.),(.44,.44,6.)) for s in(1,-1)]
        tt=np.linspace(0,pi,14)[1:-1] if q==0 else np.linspace(0,pi,6)[1:-1]; b.rods([(X0*math.cos(t),Y0,6+14.5*math.sin(t)) for t in tt],[(X0*math.cos(t),Y1,6+14.5*math.sin(t)) for t in tt],.055,STEEL,6)
        b.rods([(s*3.,Y0,20.9) for s in(1,-1)],[(s*3.,Y1,20.9) for s in(1,-1)],.05,STL,6); b.boxes([(0,(Y0+Y1)/2,20.72)],[(1.2,Y1-Y0,.08)],'MEGA_8d959a_.5_.6_g')
        # pipes that rain: two along the ribs, with a head at every rib
        for s in(1,-1): b.rod((s*8.6,Y0,17.6),(s*8.6,Y1-14,17.6),.05,COP,8); q==0 and b.rods([(s*8.6,y,17.6) for y in np.arange(Y0+2,Y1-15,2.)],[(s*8.6,y,17.35) for y in np.arange(Y0+2,Y1-15,2.)],.03,BRS,6)
    # the two ends: a fan of posts and glass; in front the doors
    for y,f in((Y1,1),(Y0,-1)):
        P=arch(y,n); base=np.column_stack([P[:,0],P[:,1],np.full(n+1,6.)]); b.sheet(np.stack([base,P],1),GL if q<2 else 'MEGA_8fb0aa_.12_0_w',None,False,flip=f<0)
        if q<2: b.rods([(X0*math.cos(t),y,6.) for t in np.linspace(0,pi,14)[1:-1]],[(X0*math.cos(t),y,6+14.5*math.sin(t)) for t in np.linspace(0,pi,14)[1:-1]],.07,STEEL,6); [b.rods([(-X0*math.sqrt(1-((h-6)/14.5)**2),y,h)],[(X0*math.sqrt(1-((h-6)/14.5)**2),y,h)],.06,STEEL,6) for h in(9.,12.,15.,18.)]; b.boxes([(0,y,6.)],[(34.4,.5,.5)],STEEL)
        b.col((0,y,13.),(34,.3,14.))
    if q<2: glasswall(b,q,(-X0,Y1),(X0,Y1),.02,5.75,1.7,2,STEEL,.12,cut=[(X0+x-1.5,X0+x+1.5,2.86) for x in(-5,0,5)]); [sdoor(b,q,(x,Y1,.02),pi/2,2.6,2.6) for x in(-5,0,5)]; b.boxes([(0,Y1+2.1,4.1)],[(16.,4.4,.22)],W,bev=.06); b.boxes([(0,Y1+2.1,3.97)],[(15.6,4.,.05)],WLT); b.boxes([(s*7.4,Y1+3.9,2.) for s in(1,-1)],[(.22,.22,4.)],STEEL); [b.col((s*7.4,Y1+3.9,2.),(.24,.24,4.)) for s in(1,-1)]
    if q==0: plate(b,q,(0,Y1+4.36,4.12),pi/2,9.,.62,'name','The Long Glasshouse',DK)
    b.boxes([(0,Y0+.1,3.)],[(34.,.5,6.)],ROCK2); b.col((0,Y0+.1,3.),(34.,.6,6.))
    # the wings
    for s in(-1,1):
        c=s*(X0+X1)/2; w=X1-X0; O=A((c-w/2,Y0),(c+w/2,Y0),(c+w/2,Y1),(c-w/2,Y1)); out=s*X1
        wells=[A((s*21.1,8.0),(s*18.0,8.0),(s*18.0,20.4),(s*21.1,20.4)),A((s*24.3,8.),(s*21.3,8.),(s*21.3,20.4),(s*24.3,20.4))]
        for k in(1,2):
            H=[wells[k-1]]; [H.append(A((s*18.6-1.35,22.65),(s*18.6+1.35,22.65),(s*18.6+1.35,25.35),(s*18.6-1.35,25.35)))]; s<0 and H.append(ngon(18,1.55,(-33.,22.)))
            H=[h if area(h)>0 else h[::-1] for h in H]; slabh(b,O,H,Z[k],.62 if k==1 else .8,(DECKW if s<0 else TER_) if k==1 else PAV,WLT if k==2 or s<0 else LIN)
        # outside: glass with blades of wood, and a trough of green along every floor
        if q<2:
            for k,h in((0,5.2),(1,5.0)):
                glasswall(b,q,(out,Y0) if s>0 else (out,Y1),(out,Y1) if s>0 else (out,Y0),Z[k],Z[k]+h,2.,1,STEEL,.10); glasswall(b,q,(c-w/2,Y0) if True else 0,(c+w/2,Y0),Z[k],Z[k]+h,2.03,1,STEEL,.10); glasswall(b,q,(c+w/2,Y1),(c-w/2,Y1),Z[k],Z[k]+h,2.03,1,STEEL,.10,cut=[(w/2-1.4,w/2+1.4,2.86)] if k==0 else [])
            sdoor(b,q,(c,Y1,Z[0]),pi/2,2.4,2.6)
        else: b.boxes([(c,(Y0+Y1)/2,Z[k]+2.5) for k in(0,1)],[(w-.4,Y1-Y0-.4,5.)],'BLD_dfe4e0_clear_2.0_5.8_0' if False else 'MEGA_6f8d8c_.15_0_w')
        yy=np.arange(Y0+1,Y1,1.) if q==0 else np.arange(Y0+2,Y1,4.); b.boxes([(out+s*.62,y,Z[1]+2.7) for y in yy],[(.5,.09 if q==0 else .3,5.6)],WLT); b.boxes([(out+s*.62,(Y0+Y1)/2,z) for z in(Z[1]-.25,Z[2]-.1)],[(.9,Y1-Y0+.8,.30)],W)
        for z in(Z[1]-.02,Z[2]+.10): b.boxes([(out+s*.55,(Y0+Y1)/2,z+.2)],[(.7,Y1-Y0,.42)],W2); q<2 and b.boxes([(out+s*.55,(Y0+Y1)/2,z+.40)],[(.60,Y1-Y0-.2,.05)],SOIL)
        # roof: parapet
        [rl(b,q,p0,p1,Z[2],1.15) for p0,p1 in(((out,Y0),(out,Y1)),((s*X0,Y0),(s*X0,Y1)),((s*X0,Y1),(out,Y1)),((s*X0,Y0),(out,Y0)))]
        # stairs one above the other, lift
        stair(b,q,(s*19.55,20.,Z[0]),-pi/2,Z[1]-Z[0],2.6); stair(b,q,(s*22.8,8.3,Z[1]),pi/2,Z[2]-Z[1],2.6); q<2 and (well(b,min(s*21.1,s*18.),max(s*21.1,s*18.),8.,20.4,Z[1],'xXY' if True else ''),well(b,min(s*24.3,s*21.3),max(s*24.3,s*21.3),8.,20.4,Z[2],'xXy'))
        lift(b,q,(s*18.6,24.,Z[0]),0. if s<0 else pi,Z,['Garden','Library' if s<0 else 'Cafe','Roof'],3.)
        # gallery along the vault on the first floor, columns inside
        [rl(b,q,(s*X0,y0),(s*X0,y1),Z[1],1.12) for y0,y1 in((Y0,-13.3),(-10.7,22.4),(25.6,Y1))]
        K=[(s*x,y) for x in(25.2,33.2) for y in np.arange(-44,36,8.) if not(s<0 and abs(x-33.2)<1 and abs(y-22)<3)]; q<2 and b.rods([(*p,Z[0]) for p in K],[(*p,Z[2]-.8) for p in K],.22,STEEL,(14,6)[q]); [b.col((*p,3.),(.44,.44,6.)) for p in K]; [b.col((*p,8.),(.44,.44,4.4)) for p in K]
        # the glass between the garden and the wing below, open at the hall in front
        if q<2:
            L_=Y1-Y0; CUT=[(y-Y0-1.2,y-Y0+1.2,2.7) for y in((-42.,-24.,-2.) if s<0 else (-36.,-10.))]+[(9.-Y0,34.-Y0,5.0)]
            if s<0: glasswall(b,q,(s*X0,Y0),(s*X0,Y1),Z[0],5.05,2.,2,WLT,.09,cut=CUT)
            else: glasswall(b,q,(s*X0,Y0),(s*X0,Y1),Z[0],5.05,2.,2,WLT,.09,cut=CUT)
            [sdoor(b,q,(s*X0,y,Z[0]),0.,2.2,2.5,0,WLT) for y in((-42.,-24.,-2.) if s<0 else (-36.,-10.))]
    path_(b,q,WALK,2.2,Z[1]) if q<2 else b.boxes([(0,-13.,Z[1]-.1)],[(34,2.2,.2)],DECKW)
    [b.rod((x,y,.0),(x,y,Z[1]-.2),.16,WDK,(10,5,4)[q]) for x,y in WALK[2:-2:2]]; [b.col((x,y,3.),(.36,.36,6.)) for x,y in WALK[2:-2:2]]
    # beds and water of the garden: stone edges, earth
    for P,h in BEDS: q<2 and bed(b,q,P,.02,h,ROCK,SOIL,.32); q==2 and b.poly(np.column_stack([P,np.full(len(P),.5)]),VG); b.cols.append(('prism',P,0,h+.02))
    if q<2: pool(b,q,POND,.02,.40,ROCK,.5); pool(b,q,PLUNGE,.02,.40,ROCK2,.5)
    # the square in front: three steps of green towards the station, benches, bicycles
    for s in(1,-1):
        for i in range(3): P=rr(24.-i*5.,3.0,1.2,5 if q==0 else 2,(s*(28.5-i*2.),39.2+i*3.9)); bed(b,q,P,.02,1.35-.42*i,W2,VG if q else LW,.25); b.cols.append(('prism',P,0,1.35-.42*i)); [tree(s*(20.+j*4.6-i*.4),39.2+i*3.9,1.3-.42*i,(1,2,0)[(i+j)%3],.55) for j in range(4 if i<2 else 3)]
        q<2 and [bench(b,s*(13.+j*0.),39.5+j*4.,.02,(pi/2)*s,2.2) for j in range(2)]
    lamp(b,q,8,46,.02) if False else None
    [bulb(b,(x,y,5.4)) for x in(-14.6,14.6) for y in(-40,-24,-8,8,24)]; [bulb(b,(0,y,14.)) for y in(-30,-6,18)]
    return b
TER_='MEGA_e4e1da_.14_0_z'
def blob(cx,cy,rx,ry,seed,n=20,k=.16): r=np.random.default_rng(seed); a=r.uniform(0,6.28,3); t=np.arange(n)*2*pi/n; R=1+k*(.5*np.sin(2*t+a[0])+.35*np.sin(3*t+a[1])+.25*np.sin(5*t+a[2])); return np.column_stack([cx+rx*R*np.cos(t),cy+ry*R*np.sin(t)])
POND=blob(.6,-1.6,6.4,7.2,4,28,.18); PLUNGE=blob(0,-36.6,6.6,3.0,9,24,.10)
BEDS=[(blob(-8.2,24.,3.6,8.4,1),.42),(blob(8.2,24.,3.6,8.4,2),.42),(blob(-11.2,.5,1.7,9.4,3,20,.10),.40),(blob(11.4,-.5,1.6,9.0,5,20,.10),.40),(blob(-7.9,-25.6,4.6,7.4,6),.46),(blob(7.9,-25.6,4.6,7.4,7),.46)]
@shop((0,-33.,4.),17.)
def wet(b,q):
    """the wet end: a fall over broken rocks, tree ferns, bananas, big leaves; a mist hangs in it"""
    if q>1: return
    R=[(-9.6,-44.6,0,4.2,2.8,3.4),(-5.4,-45.4,0,3.6,2.6,5.4),(5.6,-45.2,0,3.8,2.8,5.2),(10.6,-44.2,0,4.2,2.8,3.2),(0,-46.2,0,4.4,2.2,6.2),(-12.6,-41.6,0,2.6,2.,1.7),(12.8,-41.2,0,2.6,2.,1.6),(-7.6,-41.4,0,1.9,1.4,2.3),(7.4,-41.2,0,2.,1.4,2.2),(-15.,-45.,0,2.,2.6,2.6),(15.,-45.,0,2.,2.6,2.6)]
    [boulder(b,q,(x,y,z-.1),(sx,sy,sz),i+3,(ROCK,ROCK2)[i%2],.30) for i,(x,y,z,sx,sy,sz) in enumerate(R)]
    for x0,x1,seed in((-1.9,1.7,0),(-4.6,-3.4,1),(3.0,4.4,2)): # the water comes over the lip, leaves the rock, breaks once
        n=(16,6)[q]; u=np.linspace(0,1,n); m=(14,5)[q]; v=np.linspace(0,1,m); top=6.35 if seed==0 else 4.7; y0=-44.15 if seed==0 else -43.3; y1=-39.4 if seed==0 else -40.3; P=np.zeros((n,m,3))
        for j,t in enumerate(v): y=y0+(y1-y0)*(1-math.exp(-2.6*t)) ; zz=top-(top-.36)*t**1.7; P[:,j]=np.column_stack([x0+(x1-x0)*u+(.10*np.sin(u*9+seed)*t),y+.18*np.sin(u*pi)+.12*np.sin(u*13+seed+t*3)*t,np.full(n,zz)])
        U=np.stack(np.broadcast_arrays((x0+(x1-x0)*u)[:,None],(v*top*1.05)[None]),-1); b.sheet(P,FALL,U,True); b.sheet(P,FALL,U,True,flip=True); [boulder(b,q,(x0+(x1-x0)*w,y1+.2+.2*math.sin(i*3),.1),(.45,.4,.55),seed*7+i,ROCK2,.4,False) for i,w in enumerate((.05,.5,.95))]
    fx(b,'spray',(0,-39.2,.4),0.,3.6); fx(b,'use',(0,-32.6,.02),-pi/2,'look','fall')
    for i,(x,y,k,s) in enumerate(((-10.6,-30.,'f',3.4),(-5.4,-21.2,'f',2.5),(9.8,-31.,'f',3.1),(5.2,-20.6,'f',2.2),(-11.,-22.,'b',3.0),(-7.2,-28.4,'b',2.4),(8.2,-26.4,'b',3.2),(11.2,-20.6,'b',2.3),(-12.6,-38.6,'f',2.),(12.8,-38.2,'f',2.2),(4.8,-29.6,'p',5.4),(-4.6,-31.6,'p',4.2))): (treefern if k=='f' else banana if k=='b' else palm)(b,q,(x,y,.44),s,i)
    for i in range(22): t=i*2.399; s_=1 if i%2 else -1; x=s_*7.9+4.1*math.cos(t)*((i%7)/7+.2); y=-25.6+6.6*math.sin(t)*((i%5)/5+.25); (bigleaf if i%3 else rosette)(b,q,(x,y,.44),.7+.5*((i*7%10)/10),i)
    [bigleaf(b,q,(x,y,z),.8,40+i) for i,(x,y,z) in enumerate(((-3.6,-42.6,3.6),(3.8,-42.4,3.4),(-9.4,-42.4,3.2),(9.8,-42.,3.),(-1.2,-45.,6.2),(1.6,-45.,6.1)))]; [cover(b,q,off(P,-.4),.44,30,20+i,(.1,.45)) for i,(P,_) in enumerate(BEDS[4:6])]
    [curtain(b,q,x0,x1,-44.4 if abs(x0)<9 else -43.,z,(1.,3.4),9,i) for i,(x0,x1,z) in enumerate(((-7.6,-3.,5.),(3.,7.6,4.8),(-12,-8,3.2),(8,12,3.)))]
    for i in range(7): y0=-46+i*3.6; liana(b,q,(-14.6+(i%3)*2.,y0,14.6+(i%2)*2.),(13.6-(i%4)*2.6,y0+2.6,13.8+(i%3)),3.2+(i%3),60+i,d=26,s=.20)
    [liana(b,q,(x,y,16.2),(x+.3,y+.2,z),0,80+i,d=30,s=.18) for i,(x,y,z) in enumerate(((-3.2,-29.,3.4),(3.6,-33.,4.4),(-9.,-33.5,5.),(10.,-24.,5.4),(-1.,-22.5,6.8),(6.,-38.4,6.)))]
    q==0 and lilies(b,q,(-3.4,-36.4),1.9,.35,7,3); [sign(b,q,(x,y,.0),a,k) for x,y,a,k in((-3.,-27.,0.,'treefern'),(3.,-24.,pi,'banana'),(-2.9,-20.4,0.,'elephant'))]; [sofa(b,q,(s*3.3,-30.6,.02),pi if s>0 else 0.,1.6,WLT,False) for s in()]; [bench(b,x,y,.02,a,2.) for x,y,a in((-13.9,-28.,-pi/2),(13.9,-22.,pi/2))]; npc(b,(1.6,-31.4,.02),-1.7,'look'); npc(b,(-14.,-33.,.02),1.,'gardener')
@shop((0,-1.,4.),15.)
def pond(b,q):
    """the pond with its lilies, stepping bridge and reeds; crowns above it"""
    if q>1: return
    z=.34; lilies(b,q,(-1.8,-3.6),3.3,z,18,1); lilies(b,q,(3.,2.6),2.0,z,9,2)
    # a low arch of wood across it
    n=(26,9)[q]; t=np.linspace(0,1,n); X=-7.6+15.4*t; Y=.4+1.6*np.sin(t*pi*2)*.5; H=.10+1.02*np.sin(t*pi)**.8; T=nrm(np.column_stack([np.gradient(X),np.gradient(Y)])); N=np.column_stack([-T[:,1],T[:,0]])
    for i in range(n-1):
        d=A(X[i+1]-X[i],Y[i+1]-Y[i],H[i+1]-H[i]); l=np.linalg.norm(d); a=math.atan2(d[1],d[0]); e=-math.asin(d[2]/l); c=A((X[i]+X[i+1])/2,(Y[i]+Y[i+1])/2,(H[i]+H[i+1])/2-.04); R_=Rz(a)@Ry(e); k_=4 if q==0 else 1; [b.box(c+R_@A((j-(k_-1)/2)*l/k_,0,0),(l/k_-.012*(q==0),1.9,.07),DECKW,R=R_) for j in range(k_)]; b.col(c-A(0,0,.06),(l+.04,1.9,.2),R_)
    for s in(1,-1): Q=np.column_stack([X+N[:,0]*s*.95,Y+N[:,1]*s*.95,H]); b.rods(Q[:-1]+A(0,0,.92),Q[1:]+A(0,0,.92),.028,WLT,8 if q==0 else 4); k_=2 if q==0 else 2; b.rods(Q[::k_]-A(0,0,.12),Q[::k_]+A(0,0,.92),.018,STL,5); q==0 and [b.rods(Q[:-1]+A(0,0,h),Q[1:]+A(0,0,h),.005,STL,3) for h in(.25,.45,.65)]; [b.col((Q[i]+Q[min(i+3,n-1)])/2+A(0,0,.5),(np.linalg.norm(Q[min(i+3,n-1)]-Q[i])+.1,.07,.95),Rz(math.atan2(*(Q[min(i+3,n-1)]-Q[i])[1::-1]))) for i in range(0,n-1,3)]
    r=np.random.default_rng(3)
    for i in range(26): # stones and reeds round the edge
        p=off(POND,.15)[int(i*28/26)%28]; i%3 and boulder(b,q,(p[0]+r.normal()*.2,p[1]+r.normal()*.2,.1),tuple(r.uniform(.35,.75,3)*A(1,1,.8)),i,(ROCK,ROCK2)[i%2],.3,False) if abs(p[1]-.6)>1.6 or abs(p[0])<5 else None
        q_=off(POND,-.5)[int(i*28/26)%28]; i%4==0 and abs(q_[1]-.6)>1.8 and reeds(b,q,(*q_,.2),.35,1.5,26,i,cat=i%8==0)
    fx(b,'fish',(.6,-1.6,z),0.,5.2,5.8)
    fx(b,'use',(.1,.5,1.12),0.,'feed'); b.lathe([(.07,0),(.075,.01),(.075,.13),(.07,.14),(0,.142)],RSE,(16,8)[q],(.1,-.62,1.98-.9+.92))
    for i,(x,y,k,s) in enumerate(((-11.4,-5.6,'p',7.4),(-11.,6.,'p',5.8),(11.6,-6.,'p',6.8),(11.4,4.6,'p',7.8),(-11.6,.4,'b',2.6),(11.2,-1.4,'f',2.2))): (treefern if k=='f' else banana if k=='b' else palm)(b,q,(x,y,.40),s,30+i)
    [cover(b,q,off(P,-.35),.42,30,30+i,(.08,.38)) for i,(P,_) in enumerate(BEDS[2:4])]; [flowers(b,q,(x,y,.42),.45,.6,12,c,i,k) for i,(x,y,c,k) in enumerate(((-10.6,-2.6,'PLAIN_d2553a_.5_0_leaf','star'),(-10.8,3.4,'PLAIN_e8c33c_.5_0_leaf','spike'),(10.6,1.4,'PLAIN_c04a86_.5_0_leaf','star'),(10.7,-3.6,'PLAIN_f1ece0_.5_0_leaf','spike'),(-11.,8.4,'PLAIN_6c55b8_.5_0_leaf','spike')))]
    [sign(b,q,(x,y,.0),a,k) for x,y,a,k in((-9.,-6.8,0.,'coconut'),(9.4,3.,pi,'dates'),(3.6,-9.6,-pi/2,'lily'))]; [bench(b,x,y,.02,a,2.2) for x,y,a in((-13.9,2.,-pi/2),(13.9,-5.,pi/2),(13.9,6.,pi/2),(-13.9,-8.,-pi/2))]; npc(b,(-7.9,7.4,.02),-.9,'look'); npc(b,(8.4,-6.6,.02),2.4,'look')
@shop((0,24.,3.),15.)
def dry(b,q):
    """the dry end, at the doors: columns, rosettes, stones, sand"""
    if q>1: return
    for s,i0 in((-1,0),(1,40)):
        P=BEDS[0 if s<0 else 1][0]; b.poly(np.column_stack([off(P,-.34),np.full(20,.452)]),'MEGA_c9ab7c_.95_0_c'); r=np.random.default_rng(i0+4)
        for i,(dx,dy,h,ar) in enumerate(((-1.4,-5.4,4.2,3),(1.2,-3.2,3.0,2),(-.4,-.6,5.2,4),(1.6,2.2,2.4,1),(-1.6,3.4,3.6,3),(.6,6.0,1.9,0))): cactus(b,q,(s*8.2+dx*s,24+dy,.44),h,.15+.02*h,11 if h>3 else 9,ar,('PLAIN_4a7a4c_.7','PLAIN_5f8a66_.7','PLAIN_3f6a48_.7')[i%3],i+i0)
        for i in range(12): x,y=s*8.2+r.uniform(-2.4,2.4),24+r.uniform(-6.8,6.8); (rosette(b,q,(x,y,.44),r.uniform(.5,1.1),i+i0,24,(('PLAIN_7f9c86_.6_0_leaf','PLAIN_6c8a78_.6_0_leaf'),(G_[2],G_[4]),('PLAIN_a8b48a_.6_0_leaf','PLAIN_8fa07a_.6_0_leaf'))[i%3],None,.13) if i%3 else cactus(b,q,(x,y,.42),.34,.24,15,0,'PLAIN_5a7f52_.7',i))
        [boulder(b,q,(s*8.2+r.uniform(-2.2,2.2),24+r.uniform(-6.6,6.6),.36),tuple(r.uniform(.3,.8,3)),i+i0,('MEGA_a8815c_.9_0_c','MEGA_8f7a66_.9_0_c')[i%2],0,False) for i in range(7)]; [flowers(b,q,(s*8.2+dx,24+dy,.44),.22,.34,7,c,i) for i,(dx,dy,c) in enumerate(((.6,-6.6,'PLAIN_e8c33c_.5_0_leaf'),(-1.2,1.2,'PLAIN_d9572e_.5_0_leaf'),(1.8,4.6,'PLAIN_e07aa0_.5_0_leaf')))]
    [sign(b,q,(x,y,.0),a,k) for x,y,a,k in((-4.,21.,0.,'saguaro'),(4.,27.,pi,'agave'))]; [bench(b,s*3.7,y,.02,s*pi/2,2.2) for s in(1,-1) for y in((31.5,) if s>0 else (15.6,))]
    board(b,q,(0,33.6,4.0),pi/2,4.4,1.0,'floor',1.2,True,4); npc(b,(2.6,18.4,.02),1.2,'look'); npc(b,(-11.,34.,.02),-.4,'guide'); desk(b,q,(-12.4,32.6,.02),-.5,3.,WLT,STO); fx(b,'use',(-11.2,31.9,.02),pi-.5,'info')
@shop((-29.,22.,5.),16.)
def tower_(b,q):
    """the hall of the school: a glass tube ten metres high in which a ball falls, and does not fall straight"""
    if q>1: return
    z=Z[0]; c=(-33.,22.); n=(36,12)[q]
    b.lathe([(1.5,0),(1.5,.70),(1.42,.76),(0,.76)],WLT,n,(*c,z),mats=[WLT,STL,'PLAIN_f1f1ec_.4']); b.lathe([(1.34,.76),(1.34,12.9)],GL,n,(*c,z)); [b.lathe([(1.30,h),(1.40,h),(1.40,h+.09),(1.30,h+.09)],BRS,n,(*c,z)) for h in(.76,5.4,6.0,11.1,12.8)]; b.lathe([(1.4,12.9),(1.4,13.1),(0,13.15)],W,n,(*c,z)); b.cols.append(('prism',ngon(14,1.5,c),0,14.))
    [b.lathe([(r_-.012,.765),(r_+.012,.765)],HU[i%8] if i%5==0 else DK,n,(*c,z),flip=True) for i,r_ in enumerate(np.arange(.1,1.25,.1))]; b.boxes([(c[0],c[1],z+.763)],[(2.6,.012,.004)],DK); b.boxes([(c[0],c[1],z+.763)],[(.012,2.6,.004)],DK)
    if q==0: b.rod((c[0],c[1],z+12.9),(c[0],c[1],z+10.9),.02,STL,8); b.rods([(c[0]+.06*math.cos(t),c[1]+.06*math.sin(t),z+10.9) for t in(0,2.1,4.2)],[(c[0]+.045*math.cos(t),c[1]+.045*math.sin(t),z+10.72) for t in(0,2.1,4.2)],.008,BRS,5); b.boxes([(c[0]+1.62,c[1],z+1.02)],[(.10,.34,.42)],DK,bev=.02); b.lathe([(.05,0),(.045,.03),(0,.04)],RED,14,(c[0]+1.67,c[1],z+1.10),R=Ry(pi/2))
    fx(b,'drop',(*c,z+10.68),0.,9.90); fx(b,'use',(c[0]+2.3,c[1],z),pi,'drop')
    [b.boxes([(-41.0,16.+i*4.4,z+2.2)],[(.14,3.8,3.2)],(TEA,OCH,RSE,GRV)[i]) for i in range(4)]; [frame_(b,q,(-40.9,14.9+i*2.2,z+2.3),0.,1.7,1.9,i) for i in range(8)]; label(b,q,(-40.88,23.,z+4.1),0.,'Made here, by people under twelve',5.2,.40,DK)
    # round the tube two rings of steps to sit on and watch; a flock of paper birds; the city as a wheel of bronze, as high as a door, with houses the size of a thumb inside; a long table that belongs to everybody
    for a0_,a1_ in((.35,1.25),(1.95,2.85),(3.45,4.35),(5.05,5.95)):
        t_=np.linspace(a0_,a1_,(12,5)[q]); P_=np.vstack([np.column_stack([c[0]+3.35*np.cos(t_),c[1]+3.35*np.sin(t_)]),np.column_stack([c[0]+2.75*np.cos(t_),c[1]+2.75*np.sin(t_)])[::-1]]); b.prism(P_,z,z+.40,WLT,top=OCH); b.cols.append(('prism',P_,z,z+.40)); [fx(b,'seat',(c[0]+3.05*math.cos(t),c[1]+3.05*math.sin(t),z+.41),t+pi) for t in(a0_+.22,(a0_+a1_)/2,a1_-.22)]
    q==0 and [birds(b,(x_,y_,z+3.7,z+5.05),2.3,22,i) for i,(x_,y_) in enumerate(((-36.8,13.4),(-27.4,26.6),(-37.2,31.6)))]
    with b.at((-25.0,19.6,z),Rz(.5)):
        b.boxes([(0,0,.12)],[(.9,2.2,.24)],WLT,bev=.02); b.rods([(0,s_*.75,.24) for s_ in(1,-1)],[(0,s_*.52,.62) for s_ in(1,-1)],.05,BRS,10); b.col((0,0,1.2),(.9,2.6,2.4)); n_=(72,24)[q]; b.lathe([(1.30,-.22),(1.36,-.22),(1.36,.22),(1.30,.22),(1.30,-.22)],BRS,n_,(0,0,1.86),Ry(pi/2)); [b.lathe([(1.28,s_*.24),(1.38,s_*.24)] if s_>0 else [(1.38,s_*.24),(1.28,s_*.24)],BRS,n_,(0,0,1.86),Ry(pi/2)) for s_ in(1,-1)]; b.rods([(0,.10*math.cos(t),1.86+.10*math.sin(t)) for t in np.arange(8)*pi/4],[(0,1.30*math.cos(t),1.86+1.30*math.sin(t)) for t in np.arange(8)*pi/4],.018,BRS,8); b.lathe([(.12,-.10),(.12,.10)],BRS,20,(0,0,1.86),Ry(pi/2)); q==0 and b.boxes([(e_*.13,1.30*math.cos(t)-.5*h_*math.cos(t),1.86+1.30*math.sin(t)-.5*h_*math.sin(t)) for i,t in enumerate(np.arange(90)*2*pi/90) for e_,h_ in((1,.05+.10*((i*7)%5)/5),(-1,.05+.10*((i*11)%6)/6))],[(.10,.055,.05+.10*((i*7)%5)/5) if e_>0 else (.10,.055,.05+.10*((i*11)%6)/6) for i in range(90) for e_ in(1,-1)],LIN,R=[Rx(t-pi/2+pi) for t in np.arange(90)*2*pi/90 for _ in(0,1)])
    b.boxes([(-28.4,13.6,z+.74)],[(1.3,6.2,.07)],WD,bev=.015); b.boxes([(-28.4+sx*.5,13.6+sy*2.7,z+.36) for sx in(1,-1) for sy in(1,-1)],[(.10,.10,.72)],WDK); b.col((-28.4,13.6,z+.39),(1.3,6.2,.78)); [(stool(b,q,(-28.4+sx*1.05,11.4+k*1.1,z),HU[(k+(sx>0)*3)%8]),fx(b,'seat',(-28.4+sx*1.05,11.4+k*1.1,z+.50),pi if sx>0 else 0.)) for k in range(5) for sx in(1,-1)]; q==0 and [b.boxes([(-28.4+.3*math.sin(k*2.),11.0+k*.52,z+.785)],[(.21,.29,.012)],[LIN,CER,'PLAIN_f4e6b8_.9'][k%3],R=[Rz(k*.7)]) for k in range(11)]
    lockers(b,q,(-28.,9.0,z),pi/2,12,3,.45,.45); [sofa(b,q,(-29.,30.+i*2.8,z),pi/2 if i else -pi/2,3.,(OCH,TEA)[i]) for i in range(2)]; table(b,q,(-29.,31.4,z),.5,.4,WD); [pot(b,q,(x,y,z),k,s,i,i) for i,(x,y,k,s) in enumerate(((-40.4,34.6,'palm',1.9),(-25.,34.8,'banana',1.6),(-40.4,10.2,'fern',1.5),(-36.8,34.8,'bigleaf',1.2)))]
    room(b,q,-41.2,-17.2,8.,36.,z,5.1,None,None,'xXyY',LIN) if False else None; desk(b,q,(-37.4,28.6,z),0.,3.6,WLT,STO); npc(b,(-38.6,28.6,z),0.,'desk'); npc(b,(-30.4,20.4,z),2.6,'look'); npc(b,(-31.,24.6,z),-2.6,'look'); [bulb(b,(x,y,z+4.6)) for x in(-37,-27) for y in(13,22,31)]
    b.boxes([(-29.2,7.9,z+2.6)],[(24.2,.2,5.2)],LIN); b.col((-32.,7.9,z+2.6),(18.4,.24,5.2)); label(b,q,(-32.,8.02,z+3.6),pi/2,'The Open School',5.,.6,DK)
def lamps_(b,q,x0,x1,y0,y1,z,m=5):
    if q==0: [b.boxes([(x,y,z)],[(.16,2.4,.05)],WHT) for x in np.linspace(x0+1.6,x1-1.6,m) for y in np.arange(y0+2.,y1-1.,3.6)]; b.boxes([((x0+x1)/2,y,z+.05) for y in np.arange(y0+2.,y1-1.,3.6)],[(x1-x0-1.,.05,.04)],STL)
@shop((-29.,-13.,2.3),20.)
def school(b,q):
    """three rooms: letters and numbers, hands, the small ones; a corridor of hooks and boots"""
    z=Z[0]; xw,xc=-41.2,-22.4
    if q<2:
        b.sheet(A([(xc,Y0+.1,z),(xc,Y0+.1,z+5.1)],[(xc,7.8,z),(xc,7.8,z+5.1)]),LIN,None,False,to=(-20,0,3)) if False else None
        for y0,y1,c_ in((-12.4,7.8,'PLAIN_dfe6e4_.8'),(-33.4,-12.6,'PLAIN_e6dcc6_.8'),(-47.9,-33.6,'PLAIN_e3cfc0_.8')):
            glasswall(b,q,(xc,y0),(xc,y1),z,z+4.6,1.68,1,WLT,.08,cut=[((y1-y0)/2-1.1,(y1-y0)/2+1.1,2.5)]); sdoor(b,q,(xc,(y0+y1)/2,z),0.,2.,2.3,0,WLT); b.boxes([((xw+xc)/2,y0-.1,z+2.4)],[(xc-xw,.18,4.8)],c_); b.col(((xw+xc)/2,y0-.1,z+2.4),(xc-xw,.2,4.8)); b.poly([(xw,y0,z+.006),(xc,y0,z+.006),(xc,y1,z+.006),(xw,y1,z+.006)],('MEGA_c39a6a_.5_0_o','MEGA_8f9a96_.6_0_z','PLAIN_6f9a8a_.9')[0 if y1>0 else 1 if y0>-34 and y1<0 and y0<-20 else 2]); b.poly([(xw,y0,z+4.8),(xc,y0,z+4.8),(xc,y1,z+4.8),(xw,y1,z+4.8)],W2,True)
        b.boxes([((xw+xc)/2,7.8,z+2.4)],[(xc-xw,.06,4.8)],'PLAIN_dfe6e4_.8')
    if q>1: return
    [lamps_(b,q,xw,xc,y0,y1,z+4.3) for y0,y1 in((-12.4,7.8),(-33.4,-12.6),(-47.9,-33.6))]; [bulb(b,(x,y,z+4.2)) for x in(-36.6,-27.) for y in(-41.,-28.,-18.,-7.,3.)]; bulb(b,(-19.6,-20.,z+4.2)); bulb(b,(-19.6,-40.,z+4.2)); bulb(b,(-19.6,0.,z+4.2))
    # A: a half ring of desks round a table with the sphere on it, a wide board
    plate(b,q,(-31.8,7.7,z+2.2),-pi/2,7.6,2.2,'lesson',0); c=(-31.8,3.2)
    for k,(R_,n) in enumerate(((5.0,6),(7.4,8),(9.8,9))):
        for i in range(n):
            t=-pi/2+(i-(n-1)/2)*(1.9/n*1.05 if k<2 else .205); x,y=c[0]+R_*math.cos(t),c[1]+R_*math.sin(t)
            if not xw+1.<x<xc-1.2: continue
            with b.at((x,y,z),Rz(t+pi)): b.boxes([(0,0,.66)],[(.52,1.1,.035)],WLT,bev=.01); b.boxes([(0,s*.50,.33) for s in(1,-1)],[(.44,.03,.64)],(TEA,OCH,GRV)[k]); b.col((0,0,.34),(.5,1.1,.68)); q==0 and (b.boxes([(-.02,.2*((i%3)-1),.69)],[(.21,.29,.012)],LIN,R=[Rz(.2*(i%4))]),b.rods([(.1,.36,.69)],[(-.05,.42,.69)],.005,HU[i%8],5)); chair(b,q,(-.52,0,0),0.,WD,(TEA,OCH,GRV,RSE)[(i+k)%4])
    with b.at((*c,z)): b.lathe([(.8,.70),(.82,.74),(0,.74)],WLT,(28,10)[q]); b.lathe([(.3,0),(.06,.1),(.06,.7)],DK,(14,6)[q]); b.col((0,0,.4),(1.4,1.4,.8)); b.lathe([(.52*math.sin(t),1.32-.52*math.cos(t)) for t in np.linspace(0,pi,14)],GL,(30,10)[q],sharp=False); b.lathe([(.44,1.28),(.46,1.28),(.46,1.36),(.44,1.36),(.44,1.28)],W2,(30,10)[q]); b.rod((0,0,.74),(0,0,1.84),.012,BRS,6)
    npc(b,(-34.6,4.9,z),-.6,'teacher'); fx(b,'use',(-33.2,2.,z),pi/2,'lesson'); shelf_=[rack(b,q,(-40.8,-9.+i*4.2,z),0.,4.,1.2,3,1,False,wood=True) for i in range(3)]; [frame_(b,q,(-41.,-9.+i*2.6,z+2.3),0.,1.4,1.6,10+i) for i in range(5)]
    # B: benches for hands
    [bench_(b,q,(-40.6,-31.+i*4.4,z),0.,4.,20+i) for i in range(4)]
    for i,(x,y) in enumerate(((-33.4,-28.4),(-33.4,-21.4),(-27.4,-28.4),(-27.4,-21.4))): b.boxes([(x,y,z+.80)],[(1.5,3.2,.07)],WD,bev=.01); b.boxes([(x+sx*.6,y+sy*1.4,z+.4) for sx in(1,-1) for sy in(1,-1)],[(.09,.09,.78)],DK); b.col((x,y,z+.42),(1.5,3.2,.84)); [stool(b,q,(x+sx*1.10,y+dy,z),HU[(k*3+i)%8]) for k,(sx,dy) in enumerate(((1,-1),(1,0),(1,1),(-1,-1),(-1,0),(-1,1)))]; q==0 and craft(b,(x,y,z+.835),i)
    # shelves on wheels with boxes in all colours, a wall where paint dries, a kiln behind a grille, wheels to make pots on, things that hang from the ceiling to dry
    for i in range(4):
        with b.at((-30.4,-31.6+i*5.2,z),Rz(pi/2)):
            b.boxes([(0,0,h_) for h_ in(.16,.58,1.0,1.42)],[(.42,2.4,.03)],WLT); b.boxes([(0,s_*1.2,.78) for s_ in(1,-1)],[(.42,.04,1.34)],WLT); b.col((0,0,.75),(.42,2.4,1.5)); q==0 and (b.boxes([(0,-1.0+k*.4,h_+.13) for h_ in(.18,.60,1.02) for k in range(6)],[(.34,.34,.24)],LIN,bev=.02),[b.boxes([(.174,-1.0+k*.4,h_+.13) for h_ in(.18,.60,1.02) for k in range(6) if (k+int(h_*3))%3==j],[(.008,.30,.20)],HU[(j*3+i)%8]) for j in range(3)],[b.lathe([(.045,-.02),(.045,.02)],DK,10,(e_*.15,s_*1.1,.05),Rx(pi/2)) for e_ in(1,-1) for s_ in(1,-1)])
    if q==0:
        for i in range(3): b.rod((-39.5,-32.6+i*6.4,z+3.3),(-24.,-32.6+i*6.4,z+3.3),.006,STL,4); [(b.boxes([(-38.6+k*1.05,-32.6+i*6.4,z+2.86+.02*((k*7)%3))],[(.62,.008,.84)],[LIN,CER,'PLAIN_f4e6b8_.9'][k%3],R=[Ry(.05*math.sin(k*2.3))]),b.boxes([(-38.6+k*1.05+.12*math.sin(k),-32.6+i*6.4+e_*.006,z+2.86+.1*math.cos(k*1.7)) for e_ in(1,-1)],[(.34,.004,.30)]*2,HU[(k*3+i)%8]),b.boxes([(-38.6+k*1.05-.12,-32.6+i*6.4+e_*.007,z+2.70) for e_ in(1,-1)],[(.20,.004,.16)]*2,HU[(k*5+i+2)%8]),b.boxes([(-38.6+k*1.05+e_*.2,-32.6+i*6.4,z+3.29) for e_ in(1,-1)],[(.02,.02,.06)],OCH)) for k in range(14)]
    crates(b,q,(-24.,-14.,z),.3,3,7); [pot(b,q,(-23.4,y,z),k,1.1,i,i) for i,(y,k) in enumerate(((-32.6,'fig'),(-11.6,'bigleaf'),(6.9,'fern')))]
    # C: the small ones: a carpet, a house of cushions, a slide, low shelves
    b.lathe([(4.,.014),(0,.014)],'PLAIN_3f6a7a_.95',(40,12)[q],(-31.4,-41.,z),flip=True); q==0 and [b.lathe([(r_-.05,.018),(r_+.05,.018)],c_,40,(-31.4,-41.,z),flip=True) for r_,c_ in((3.6,OCH),(3.2,LIN),(2.8,RSE))]
    r=np.random.default_rng(4); [b.lathe([(.36,0),(.42,.08),(.38,.17),(0,.20)],HU[i%8],(18,7)[q],(-31.4+3.1*math.cos(i*.9),-41.+3.1*math.sin(i*.9),z+.02)) for i in range(7)]; [fx(b,'seat',(-31.4+3.1*math.cos(i*.9),-41.+3.1*math.sin(i*.9),z+.22),i*.9+pi) for i in range(7)]
    with b.at((-38.2,-44.4,z)): b.prism(rect(3.4,3.2),0,1.3,WLT,top=OCH); b.col((0,0,.65),(3.4,3.2,1.3)); [b.boxes([(2.0+i*.0,-.9,.0)],[(.1,.1,.1)],WLT) for i in()]; P=np.stack([np.column_stack([np.linspace(1.7,4.4,9),np.full(9,y),1.32*(1-np.linspace(0,1,9))**1.4+.05]) for y in(.3,1.2)]); b.sheet(P,RSE,None,True); b.sheet(P,RSE,None,True,flip=True); b.boxes([(-1.2+i*.0,0,2.2) for i in()],[(.1,.1,1.8)],WLT); b.boxes([(sx*1.6,sy*1.5,2.1) for sx in(1,-1) for sy in(1,-1)],[(.10,.10,1.7)],WLT); b.sheet(np.stack([np.column_stack([np.linspace(-1.8,1.8,7),np.full(7,y),np.full(7,2.95+(.7 if k_==1 else 0))]) for k_,y in enumerate((-1.7,0.,1.7))]),TEA,None,False); b.sheet(np.stack([np.column_stack([np.linspace(-1.8,1.8,7),np.full(7,y),np.full(7,2.95+(.7 if k_==1 else 0))]) for k_,y in enumerate((-1.7,0.,1.7))]),TEA,None,False,flip=True); b.boxes([(-2.0,-.4-i*.0,.33*(3-i)-.17) for i in()],[(.1,.1,.1)],WLT); b.boxes([(1.95+.3*i,-.9,.16+.0*i) for i in(0,)],[(.6,1.2,.32)],OCH); b.boxes([(1.82,-.9,.5)],[(.3,1.2,.32)],OCH) 
    [rack(b,q,(-40.8,-36.4+i*0,z),0.,4.4,.9,2,0,False,wood=True) for i in(0,)]; q==0 and [b.boxes([(-27.4+.32*(i%4)+.05*math.sin(i*3.),-45.+.32*(i//4),z+.13+(.25 if i in(5,6,9) else 0))],[(.24,.24,.24)],HU[i%8],R=[Rz(i*.4)],bev=.02) for i in range(12)]; npc(b,(-34.8,-39.,z),-.5,'teacher')
    # the corridor: hooks, coats, boots, drawings
    if q==0:
        for y0 in(-10.5,-30.8,-46.6):
            b.boxes([(-22.28,y0+2.8,z+1.35)],[(.05,5.,.12)],WLT) if False else None
        k_=0
        for y in np.arange(-47,7,.62):
            if any(abs(y-(-2.3-0))<1.6 or abs(y+23.)<1.6 or abs(y+40.7)<1.6 for _ in(0,)): continue
            b.boxes([(-22.22,y,z+1.28)],[(.10,.05,.05)],BRS); k_+=1
            if k_%4!=1: b.boxes([(-22.10,y,z+.98)],[(.16,.34,.56)],CLO[(k_*3)%10],bev=.05); b.boxes([(-22.10,y+e*.20,z+1.00) for e in(1,-1)],[(.10,.10,.42)],CLO[(k_*3)%10],bev=.03)
            k_%3 and b.boxes([(-22.02,y+e*.08,z+.09) for e in(1,-1)],[(.24,.09,.17)],HU[(k_*5)%8],bev=.03)
def craft(b,p,i):
    """what lies on the benches of the workshop"""
    x,y,z=p
    if i==0: b.boxes([(x,y,z+.10+.05*j) for j in range(5)],[(.9-.15*j,.34,.045) for j in range(5)],WLT); b.rods([(x,y,z+.3)],[(x,y,z+1.0)],.012,WD,6); b.add([(x+.02,y,z+.36),(x+.44,y,z+.38),(x+.02,y,z+.96)],[[0,1,2]],np.zeros((3,2)),LIN); b.add([(x+.02,y,z+.36),(x+.44,y,z+.38),(x+.02,y,z+.96)],[[2,1,0]],np.zeros((3,2)),LIN)
    elif i==1: [b.lathe([(.05+.05*(j%3),0),(.10+.03*(j%2),.10),(.07,.2+.05*(j%3)),(.05,.22+.05*(j%3))],CLAY[j%5],18,(x-.3+.2*(j%4),y-1.+.45*j,z)) for j in range(5)]
    elif i==2: b.lathe([(.32,.06),(.32,.10),(0,.10)],STL,28,(x,y,z)); b.lathe([(.12,.10),(.15,.18),(.10,.30),(.13,.36),(.11,.36),(.08,.30)],'PLAIN_8c6a55_.35',24,(x,y,z)); [b.boxes([(x+.4*math.sin(j*2.),y-1.1+j*.3,z+.02)],[(.05,.22,.03)],(STL,WD)[j%2],R=[Rz(j)]) for j in range(8)]
    else: [b.lathe([(.10,0),(.12,.02),(.12,.05),(.0,.05)],BRS,20,(x-.2+.24*(j%2),y-.9+.36*j,z+.01*j)) for j in range(6)]; b.boxes([(x,y+1.1,z+.12)],[(.5,.4,.22)],OCH,bev=.02)
@shop((-29.,-8.,8.2),26.)
def library(b,q):
    """the Reading Boughs: columns that branch like trees and carry the roof, shelves in rings round them, a slope to lie on"""
    z=Z[1]
    if q>1: return
    q<2 and b.poly([(-41.2,Y0+.2,Z[2]-.82),(-17.2,Y0+.2,Z[2]-.82),(-17.2,Y1-.2,Z[2]-.82),(-41.2,Y1-.2,Z[2]-.82)],WLT,True) if False else None
    T_=[(-29.2,-40.),(-29.2,-28.),(-29.2,-16.),(-29.2,-4.)]
    for i,(x,y) in enumerate(T_):
        n=(9,5)[q]
        for k in range(8 if q==0 else 5): # limbs that lean out from one foot
            t=k*2*pi/(8 if q==0 else 5)+i*.3; u=np.linspace(0,1,n); R_=.20+3.4*u**2.2; P=np.column_stack([x+R_*np.cos(t+u*.35),y+R_*np.sin(t+u*.35),z+u*4.95]); trunk(b,P,.12,.07,WLT,6)
        b.col((x,y,z+2.),(.7,.7,4.)); hoop(b,q,x,y,z+3.5,1.9,z+4.9,.07)
        for k in range(8): t=k*2*pi/8+.39; k%4!=3 and (rack(b,q,(x+2.5*math.cos(t),y+2.5*math.sin(t),z),t,1.75,1.45,4,1,True,wood=True),shelf(b,q,(x+3.6*math.cos(t),y+3.6*math.sin(t),z),t+pi,'library',(i+k)%4) if k%2==0 else None)
        b.lathe([(1.25,0),(1.25,.40),(.45,.44),(.45,.9)],(TEA,OCH,GRV,RSE)[i],(30,10)[q],(x,y,z)); b.col((x,y,z+.21),(2.1,2.1,.42)); [fx(b,'seat',(x+.86*math.cos(t),y+.86*math.sin(t),z+.44),t) for t in np.arange(6)*pi/3]; bulb(b,(x+1.4,y+1.,z+3.7))
    # the outer wall: shelves under the windows, desks at the glass, one lamp each
    for i in range(8): y=-45.+i*6.; [work(b,q,(-40.4,y+d,z),pi if False else 0.,(TEA,OCH,GRV,RSE)[(i+k)%4],i*2+k) for k,d in enumerate((-1.,1.))]; rack(b,q,(-40.6,y+3.1,z),0.,2.2,1.0,3,1,False,wood=True)
    # a slope with cushions, three steps deep, towards the garden
    for k in range(3): b.boxes([(-20.4-.0,-29.+0,z+.19+.0)],[(.1,.1,.1)],WLT) if False else b.boxes([(-19.0-k*1.15,-30.,z+.62-.21*k)],[(1.15,13.,.42*(3-k)-.0 if False else 1.24-.42*k)],DECKW,bev=.01); b.col((-19.0-k*1.15,-30.,z+.62-.21*k),(1.15,13.,1.24-.42*k))
    r=np.random.default_rng(6); [(b.boxes([(-19.0-k*1.15,-35.6+j*1.42+.3*k,z+1.24-.42*k+.07)],[(.6,.62,.14)],CLO[(j*3+k)%10],R=[Rz(r.normal()*.3)],bev=.05),fx(b,'seat',(-19.1-k*1.15,-35.6+j*1.42+.3*k,z+1.24-.42*k+.14),pi)) for k in range(3) for j in range(9)]
    desk(b,q,(-24.6,27.6,z),-pi/2+.0,5.2,WLT,STO); npc(b,(-24.6,28.8,z),-pi/2,'desk'); kiosk(b,q,(-30.4,26.4,z),-pi/2,'book'); fx(b,'use',(-30.4,25.6,z),pi/2,'catalog'); label(b,q,(-24.6,35.7,z+3.4),-pi/2,'The Reading Boughs',5.4,.56,DK); q<2 and b.boxes([(-24.6,35.8,z+2.4)],[(9.,.12,4.8)],TEA)
    # listening shells
    for i,y in enumerate((30.6,26.2)):
        with b.at((-39.4,y,z),Rz(0.)): n_=(20,8)[q]; b.lathe([(1.1,0),(1.2,.6),(1.22,1.2),(1.1,1.8),(.8,2.2),(0,2.42)],(RSE,OCH)[i],n_,a0=pi*.5,a1=pi*1.5,sharp=False); b.lathe([(0,2.36),(.75,2.15),(1.04,1.77),(1.15,1.2),(1.13,.6),(1.04,0)],'PLAIN_3a3d42_.95',n_,a0=pi*.5,a1=pi*1.5,sharp=False); b.boxes([(-.5,0,.23)],[(.66,1.4,.46)],'PLAIN_3a3d42_.95',bev=.05); b.col((-1.05,0,1.1),(.2,1.8,2.2)); fx(b,'seat',(-.5,0,.47),0.); fx(b,'use',(.5,0,0),pi,'listen',i)
    [dine(b,q,(x,y,z),.3*i,2,.45,(OCH,GRV,TEA)[i%3],False,False) for i,(x,y) in enumerate(((-36.6,13.6),(-36.6,17.6),(-28.,13.),(-36.8,9.6)))]; [pot(b,q,(x,y,z),k,s,i,i) for i,(x,y,k,s) in enumerate(((-17.9,-22.,'fern',1.2),(-17.9,-36.8,'palm',1.4),(-40.6,34.8,'banana',1.4),(-18.4,34.8,'fig',1.8),(-40.4,21.,'bigleaf',1.2),(-24.,4.4,'palm',1.7)))]
    slats(b,q,-40.6,-18.,Y0+1.,6.,Z[2]-1.06,WLT,'x',.7,.18); [bulb(b,(x,y,z+4.)) for x,y in((-38,-42),(-38,-30),(-38,-18),(-38,-6),(-20.6,-30),(-20.6,-4),(-28,31),(-38,15))]; npc(b,(-33.4,-22.,z),.4,'look'); npc(b,(-24.8,-34.6,z),2.4,'look'); npc(b,(-34.,-9.8,z),0.,'look')
@shop((29.,-16.,2.3),25.)
def farm(b,q):
    """the Long Rows: salad, herbs, berries and dwarf corn on nine floors of water, under pink and white lamps; robots walk between"""
    z=Z[0]
    if q>1: return
    b.poly([(17.4,Y0+.3,z+.006),(41.1,Y0+.3,z+.006),(41.1,7.8,z+.006),(17.4,7.8,z+.006)],'MEGA_c9cdca_.35_0_z'); q<2 and (b.boxes([(29.2,7.9,z+2.5)],[(24.,.2,5.)],LIN) if False else None)
    glasswall(b,q,(17.3,8.),(41.2,8.),z,z+5.1,2.,1,STEEL,.09,cut=[(10.6,13.4,2.7)]); sdoor(b,q,(29.3,8.,z),pi/2,2.4,2.5)
    r=np.random.default_rng(8); LMP=['EMIT_ff9fd0_2.2','EMIT_fff0dc_2.4']; KN=['PLAIN_6fae3c_.6_0_leaf','PLAIN_3f7a34_.6_0_leaf','PLAIN_7a2f48_.6_0_leaf','PLAIN_9cc05a_.6_0_leaf']
    for i,x in enumerate((20.4,23.6,26.8,31.4,34.6,37.8)):
        for j,y0 in enumerate((-46.,-34.,-22.,-10.)):
            L=10.4; b.boxes([(x+sx*.55,y0+L*k/4,z+2.05) for sx in(1,-1) for k in range(5)],[(.06,.06,4.1)],STL if q==0 else W2); b.col((x,y0+L/2,z+2.),(1.25,L+.1,4.)); kd=(i+j)%4
            for f in range(5 if q==0 else 5):
                h=z+.42+f*.80; b.boxes([(x,y0+L/2,h)],[(1.12,L,.09)],W2); b.boxes([(x,y0+L/2,h+.70)],[(.10,L-.3,.03)],LMP[(f+i)%2 if kd!=2 else 1])
                if q: b.boxes([(x,y0+L/2,h+.15)],[(1.,L-.2,.18)],KN[kd]); continue
                n=int(L/.40); X=np.repeat([-.34,0.,.34],n); Y=np.tile(y0+.2+np.arange(n)*L/n,3)+r.normal(size=3*n)*.02; k=9; ring=np.tile(np.arange(k)//5,3*n); a=np.tile(np.arange(k)*2.399,3*n)+np.repeat(r.uniform(0,6.28,3*n),k); O=np.column_stack([np.repeat(x+X,k),np.repeat(Y,k),np.full(3*n*k,h+.06)]); e=(.55,1.0,.62,.6)[kd]+ring*.55; D=np.column_stack([np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e)]); leaves(b,O,D,np.column_stack([-np.cos(a),-np.sin(a),np.ones(len(a))]),(.27,.34,.31,.23)[kd]*r.uniform(.85,1.2,len(a))*(1-.22*ring),(.20,.09,.19,.17)[kd],[KN[kd],KN[(kd+1)%4] if kd in(0,3) else KN[kd]],'quad' if kd!=2 else 'quad',.35,0)
                if kd==3: b.lathe([(.0,0),(.02,.01),(.024,.03),(0,.045)],'PLAIN_c22a2a_.35',6,(x+.5,y0+1.,h+.06)) if False else b.boxes(np.column_stack([x+X*1.45+.05,Y+.09,np.full(3*n,h+.10)]),[(.035,.035,.045)],'PLAIN_c4262a_.35',R=[Rz(j_) for j_ in range(3*n)],bev=.012)
            q==0 and b.rods([(x+.55,y0+L,z+.3)],[(x+.55,y0+L,z+4.4)],.03,COP,6)
    b.rods([(x,Y0+.6,z+4.7) for x in(22.,29.1,36.2)],[(x,7.6,z+4.7) for x in(22.,29.1,36.2)],.07,COP,8); [bulb(b,(x,y,z+4.6)) for x in(22.,29.1,36.) for y in(-42,-28,-16,-4)]; [fx(b,'use',(29.1+s*1.2,y,z),pi if s>0 else 0.,'pick',k) for s,y,k in((-1,-40.,0),(1,-28.,1),(-1,-16.,2),(1,-4.,3))]; plate(b,q,(18.6,8.12,z+2.0),pi/2,1.2,1.5,'farm',0) ; npc(b,(29.1,-20.,z),.4,'gardener'); npc(b,(33.,2.6,z),2.,'look')
@shop((29.,22.,2.3),15.)
def market(b,q):
    """the hall of the farm: what was cut this morning, on tables, for whoever wants it; seeds in drawers"""
    z=Z[0]
    if q>1: return
    for i,(x,y) in enumerate(((27.6,14.),(27.6,19.),(32.4,14.),(32.4,19.),(37.2,14.),(37.2,19.))): fruit(b,q,(x,y,z),0. if x<30 else 0.,3.,i+3); fx(b,'use',(x+1.2,y,z),pi,'shelf','The Long Rows',i%3)
    b.boxes([(40.9,24.,z+1.6)],[(.5,12.,3.2)],WDK); b.col((40.9,24.,z+1.6),(.5,12.,3.2))
    if q==0: b.boxes([(40.62,18.4+.5*i,z+.25+.36*j) for i in range(23) for j in range(8)],[(.03,.46,.32)],WLT,bev=.006); b.boxes([(40.59,18.4+.5*i,z+.29+.36*j) for i in range(23) for j in range(8)],[(.02,.18,.08)],LIN); b.boxes([(40.58,18.4+.5*i,z+.18+.36*j) for i in range(23) for j in range(8)],[(.03,.08,.02)],BRS)
    label(b,q,(40.6,24.,z+3.5),pi,'Seeds. Take ten, bring back a hundred.',6.4,.42,DK); fx(b,'use',(39.5,24.,z),0.,'shelf','The Long Rows',3); desk(b,q,(33.4,30.4,z),-pi/2,4.4,WLT,STO); npc(b,(33.4,31.6,z),-pi/2,'till'); fx(b,'use',(33.4,29.2,z),pi/2,'till','The Long Rows'); kiosk(b,q,(28.6,30.6,z),-pi/2,'help') ; fx(b,'use',(28.6,29.6,z),pi/2,'help')
    [pot(b,q,(x,y,z),k,s,i,i) for i,(x,y,k,s) in enumerate(((40.2,34.6,'banana',1.8),(26.,34.8,'fig',1.9),(40.2,9.4,'palm',1.7),(26.,9.6,'fern',1.4)))]; crates(b,q,(38.6,31.,z),.2,4,3); crates(b,q,(37.6,32.4,z),1.,3,5); [bulb(b,(x,y,z+4.6)) for x in(28,37) for y in(13,22,31)]; slats(b,q,26.,40.4,9.4,34.6,z+4.86,WLT,'y',.6,.2); npc(b,(30.,16.4,z),2.,'look'); npc(b,(35.,20.6,z),-1.,'look')
@shop((29.,-2.,8.2),28.)
def cafe_(b,q):
    """Low Branch: a cafe at the height of the crowns; behind it the herbarium, a hundred thousand pressed plants in drawers"""
    z=Z[1]
    if q>1: return
    cafe(b,q,(37.0,24.,z),pi,7.,'Low Branch'); [dine(b,q,(x,y,z),.5*i,(2,4,3)[i%3],.44,(OCH,GRV,TEA,RSE)[i%4]) for i,(x,y) in enumerate(((27.6,28.4),(28.,32.6),(32.,31.8),(28.4,23.6),(28.,13.),(32.4,16.),(32.2,11.6),(28.6,17.8),(36.8,11.4)))]; [dine(b,q,(18.5+.0,y,z),pi/2,2,.36,OCH) for y in(28.6,31.8,6.,2.4,-1.4,-5.2)]
    q<2 and (b.boxes([(29.2,-9.,z+2.4)],[(24.,.16,4.8)],'PLAIN_39503f_.7') if False else glasswall(b,q,(17.6,-9.),(41.2,-9.),z,z+4.95,1.97,1,WDK,.08,cut=[(10.4,13.2,2.7)])); sdoor(b,q,(29.4,-9.,z),pi/2,2.4,2.5,0,WDK)
    for i in range(5):
        for s in(1,-1):
            x,y=29.4+s*6.2,-14.4-i*6.4; b.boxes([(x,y,z+1.3)],[(8.4,1.2,2.6)],WDK); b.col((x,y,z+1.3),(8.4,1.2,2.6))
            if q==0: K=[(x-3.9+.65*k,y+e*.605,z+.2+.21*j) for k in range(13) for j in range(11) for e in(1,-1)]; b.boxes(K,[(.60,.02,.18)],WLT); b.boxes([(p[0],p[1]+(.012 if p[1]>y else -.012),p[2]+.01) for p in K],[(.14,.01,.06)],LIN)
    for i in range(3): b.boxes([(29.4,-17.6-i*9.6,z+.92)],[(1.6,3.4,.06)],WLT,bev=.01); b.boxes([(29.4,-17.6-i*9.6+s*1.5,z+.45) for s in(1,-1)],[(1.3,.08,.9)],WDK); b.col((29.4,-17.6-i*9.6,z+.46),(1.6,3.4,.92)); q==0 and [(b.boxes([(29.4+.35*(k%2*2-1),-18.7-i*9.6+k*.6,z+.955)],[(.42,.55,.01)],LIN),leaves(b,[(29.4+.35*(k%2*2-1),-18.88-i*9.6+k*.6+.05*m_,z+.965) for m_ in range(7)],[(math.cos(m_*2.6),.5+math.sin(m_*2.6)*.3,0) for m_ in range(7)],A(0,0,1),.16,.05,G_[k%4],'lance',0,0)) for k in range(4)]
    fx(b,'use',(28.2,-17.6,z),0.,'herbarium'); label(b,q,(29.4,-8.9,z+3.6),pi/2,'Herbarium',2.6,.40,DK); [pot(b,q,(x,y,z),k,s,i,i) for i,(x,y,k,s) in enumerate(((40.4,34.8,'palm',1.8),(25.6,34.8,'bigleaf',1.3),(40.4,5.4,'banana',1.5),(26.,6.,'fern',1.4),(18.2,-8.2,'fig',1.6)))]
    [curtain(b,q,y,y+5.,17.35,z-.1,(.5,2.),14,i,along='y') for i,y in enumerate((-46,-38,-30,-22,-8,2,12))]; slats(b,q,25.2,40.6,6.4,35.2,Z[2]-1.06,WLT,'y',.6,.18); [bulb(b,(x,y,z+4.)) for x,y in((28,31),(38,31),(28,14),(37,14),(21,0),(30,-2),(24,-16),(35,-16),(24,-30),(35,-30),(29,-42))]; q==0 and [pend(b,q,(x,y,z+2.2),2.2) for x,y in((27.6,28.4),(28.,32.6),(32.,31.8),(28.4,23.6),(28.,13.),(32.4,16.))]; npc(b,(24.6,18.,z),0.,'waiter') if False else None; npc(b,(27.8,-26.4,z),.4,'look')
@shop((-29.,-6.,13.),30.)
def roofw(b,q):
    """the west roof: lawns, apple trees, swings, a ring to run on, a hill of nets"""
    z=Z[2]
    if q>1: return
    for i,(cx,cy,rx,ry) in enumerate(((-34.,-38.,5.6,7.),(-24.,-30.,4.,8.),(-34.6,-18.,5.,8.),(-24.6,-9.,4.,7.),(-34.,3.,5.4,8.),(-36.,27.,4.2,7.))): P=blob(cx,cy,rx,ry,20+i,22,.10); bed(b,q,P,z,.38,WLT,LW,.14); b.cols.append(('prism',P,z,z+.38)); [tree(cx+rx*.5*math.cos(t+i),cy+ry*.55*math.sin(t+i),z+.36,(1,2,2)[k%3],.5) for k,t in enumerate((.3,2.2,4.3))]; [flowers(b,q,(cx+rx*.75*math.cos(t),cy+ry*.78*math.sin(t),z+.36),.5,.5,12,('PLAIN_f1ece0_.5_0_leaf','PLAIN_e8c33c_.5_0_leaf','PLAIN_c04a86_.5_0_leaf','PLAIN_6c55b8_.5_0_leaf')[(i+k)%4],i*5+k) for k,t in enumerate((.9,2.9,5.))]
    for x,y in((-29.4,-20.),(-29.4,-2.)): # swings
        b.boxes([(x,y+s*2.2,z+1.4) for s in(1,-1)],[(.10,.10,2.8)],WLT); b.boxes([(x,y,z+2.8)],[(.14,4.7,.14)],WLT); [b.col((x,y+s*2.2,z+1.4),(.14,.14,2.8)) for s in(1,-1)]; [(b.rods([(x,y+d+e*.22,z+2.75) for e in(1,-1)],[(x,y+d+e*.22,z+.5) for e in(1,-1)],.008,STL,4),b.boxes([(x,y+d,z+.5)],[(.24,.54,.04)],RSE),fx(b,'seat',(x,y+d,z+.52),0.)) for d in(-.95,.95)]
    [bench(b,x,y,z,a,2.2) for x,y,a in((-18.3,-34.,-pi/2),(-18.3,-20.,-pi/2),(-18.3,-2.,-pi/2),(-40.2,-28.,pi/2),(-40.2,-7.,pi/2),(-40.2,14.,pi/2),(-28.,33.,0.))]; npc(b,(-28.8,-26.,z),.8,'look')
@shop((29.,-6.,13.),30.)
def roofe(b,q):
    """the east roof: a kitchen garden in boxes, beans on poles, hives, a small glass shed"""
    z=Z[2]
    if q>1: return
    r=np.random.default_rng(12)
    for i in range(3):
        for j in range(9):
            x,y=21.2+i*7.2+(2. if False else 0),-44.4+j*5.4
            if j==8 and i==0: continue
            b.boxes([(x+sx*1.45,y,z+.24) for sx in(1,-1)]+[(x,y+sy*1.75,z+.24) for sy in(1,-1)],[(.08,3.6,.48)]*2+[(2.98,.08,.48)]*2,WLT); b.boxes([(x,y,z+.38)],[(2.84,3.44,.06)],SOIL); b.col((x,y,z+.24),(3.,3.6,.48)); k=(i*2+j)%6; P=rect(2.6,3.2,(x,y))
            if k==0: [bigleaf(b,q,(x+dx,y+dy,z+.40),.62,i*9+j+m_,12,(G_[1],G_[3]),'oval',(.15,.45),.36) for m_,(dx,dy) in enumerate(((-.8,-1.),(.8,-1.),(-.8,.5),(.8,.6),(0,1.3),(0,-.2)))]
            elif k==1: [liana(b,q,(x+dx,y+dy,z+.4),(x+dx*.25,y+dy*.6,z+2.5),-.02,i*50+j*5+m_,d=40,s=.15) for m_,(dx,dy) in enumerate(((-1,-1.),(1,-1.),(-1,0),(1,0),(-1,1.),(1,1.)))]; b.rods([(x+dx,y+dy,z+.4) for dx in(1,-1) for dy in(-1,0,1)],[(x+dx*.25,y+dy*.6,z+2.55) for dx in(1,-1) for dy in(-1,0,1)],.012,WLT,5)
            elif k==2: [flowers(b,q,(x+dx,y+dy,z+.4),.5,.8,12,c,i*7+j,'spike') for dx,dy,c in((-.7,-.9,'PLAIN_8a6bd0_.5_0_leaf'),(.7,-.4,'PLAIN_8a6bd0_.5_0_leaf'),(-.6,.8,'PLAIN_e8c33c_.5_0_leaf'),(.7,1.1,'PLAIN_f1ece0_.5_0_leaf'))]
            elif k==3: cover(b,q,P,z+.40,46,i*9+j,(.05,.3),('PLAIN_6fae3c_.6_0_leaf','PLAIN_9cc05a_.6_0_leaf'),.17); q==0 and b.boxes(np.column_stack([r.uniform(x-1.2,x+1.2,30),r.uniform(y-1.5,y+1.5,30),np.full(30,z+.45)]),[(.09,.09,.09)],'PLAIN_d2662a_.4',bev=.03)
            elif k==4: [reeds(b,q,(x+dx,y+dy,z+.4),.12,1.5,9,m_+i*8+j,(G_[1],G_[3]),.09,cat=False) for m_,(dx,dy) in enumerate([(a_,b_) for a_ in(-.9,0,.9) for b_ in(-1.2,-.4,.4,1.2)])]
            else: cover(b,q,P,z+.40,50,i*9+j,(.1,.45),(G_[0],G_[2],'PLAIN_7a2f48_.6_0_leaf'),.15)
    for i in range(4): # hives
        x,y=39.6,14.+i*2.4; b.boxes([(x,y,z+.30)],[(.6,.6,.10)],WD); b.boxes([(x,y,z+.52+.27*k) for k in range(3)],[(.50,.50,.26)],(LIN,OCH,TEA,RSE)[i],bev=.008); b.boxes([(x,y,z+1.24)],[(.60,.60,.07)],STL); b.boxes([(x-.255,y,z+.43)],[(.02,.28,.03)],DK); b.boxes([(x+sx*.24,y+sy*.24,z+.14) for sx in(1,-1) for sy in(1,-1)],[(.05,.05,.28)],WD); b.col((x,y,z+.65),(.6,.6,1.3))
    fx(b,'bees',(38.4,17.6,z+1.2),0.,3.4); fx(b,'use',(38.2,17.6,z),0.,'look','bees'); [bench(b,x,y,z,a,2.2) for x,y,a in((18.3,-30.,pi/2),(18.3,-10.,pi/2),(40.2,-24.,-pi/2) if False else (40.2,26.,pi/2 if False else -pi/2),(30.,33.,0.))]; [tree(x,y,z,k,.5) for x,y,k in ()]; [pot(b,q,(x,y,z),'fig',2.2,i,i) for i,(x,y) in enumerate(((26.6,24.),(26.6,29.),(35.,24.),(35.,29.)))]; npc(b,(24.8,-20.,z),1.,'gardener')
# ---- animals. All look along +y; the game tints the light parts, moves and bends them
WHTL,INK='PLAIN_f6f4ee_.6_0_leaf','PLAIN_17151a_.7_0_leaf'
def gwing(b,q):
    """the right wing of a butterfly, hinge along y at x = 0: a dark rim, light cells between dark veins, a row of white points"""
    F=A((0,.012),(.018,.030),(.040,.042),(.056,.043),(.059,.034),(.055,.020),(.047,.006),(.030,.000),(0,-.002)); H=A((0,.001),(.028,-.001),(.045,-.004),(.050,-.016),(.045,-.030),(.034,-.039),(.031,-.051),(.026,-.040),(.014,-.034),(.004,-.020))
    for P,c,z in((F,A(.004,.008),0.),(H,A(.004,-.004),-.0006)):
        b.add([(*c,z)]+[(*p,z+.0035*np.linalg.norm(p-c)/.06) for p in P],[[0,i+1,i+2] for i in range(len(P)-1)],np.zeros((len(P)+1,2)),INK)
        if q>1: continue
        for i in range(len(P)-1): # one cell between two veins
            p0,p1=P[i],P[i+1]; m0,m1=c+(p0-c)*.80,c+(p1-c)*.80; k0,k1=c+(p0-c)*.24,c+(p1-c)*.24; mid=(m0+m1+k0+k1)/4; Q=[mid+(v-mid)*.86 for v in(k0,m0,m1,k1)]
            for e in(.0007,-.0007): b.add([(*v,z+e+.0035*np.linalg.norm(v-c)/.06) for v in Q],[[0,1,2,3] if e>0 else [3,2,1,0]],np.zeros((4,2)),WHTL)
            if np.linalg.norm(p1-c)>.022 and np.linalg.norm(p0-c)>.022:
                v=c+((p0+p1)/2-c)*.905; [b.add([(v[0]+.0017*math.cos(t),v[1]+.0017*math.sin(t),z+e+.0035*np.linalg.norm(v-c)/.06) for t in np.arange(6)*pi/3],[list(range(6)) if e>0 else list(range(5,-1,-1))],np.zeros((6,2)),'PLAIN_fffdf5_.6_0_leaf') for e in(.0008,-.0008)]
def gbody(b,q):
    b.lathe([(0,-.030),(.0022,-.026),(.0030,-.014),(.0022,-.004),(.0042,.004),(.0040,.012),(.0024,.016),(.0030,.020),(0,.024)],'PLAIN_2a2622_.8',(10,5)[q>0],R=Rx(-pi/2),sharp=False)
    if q==0: [b.rods([(s*.0012,.022,.001),(s*.006,.033,.006)],[(s*.006,.033,.006),(s*.0095,.041,.008)],.00035,DK,3) for s in(1,-1)]; [b.lathe([(0,-.001),(.0009,0),(0,.001)],DK,5,(s*.0095,.041,.008)) for s in(1,-1)]; [b.rod((s*.002,y,-.003),(s*.007,y+.004,-.011),.0003,DK,3) for s in(1,-1) for y in(.002,.007,.011)]
def koi(b,q):
    """a carp of 56 cm: white, with two or three patches; fins thin as paper. Tail at -y"""
    n,m=((22,14),(10,8),(6,5))[q]; Y=np.linspace(.28,-.20,n); u=(.28-Y)/.48; w=.052*np.sin(pi*np.clip(u*1.02+.03,0,1)**.62)**.85+.004; h=w*1.12; t=np.linspace(0,2*pi,m+1); P=np.stack([np.column_stack([w[i]*np.cos(t),np.full(m+1,Y[i]),h[i]*np.sin(t)*np.where(np.sin(t)<0,.86,1.)]) for i in range(n)])
    r=np.random.default_rng(5); C='PLAIN_f4efe4_.28_0'; O_='PLAIN_dd5320_.28_0'; f=.5*np.sin(u*13+.7)+.35*np.sin(u*5.)
    V=P.reshape(-1,3); fa,fo=[],[]
    for i in range(n-1):
        for j in range(m):
            k=i*(m+1)+j; q_=[k,k+m+1,k+m+2,k+1]; top=math.sin((t[j]+t[j+1])/2); (fo if top>.15-.3*f[i] and f[i]>.05 else fa).append(q_)
    for F_,mt in((fa,C),(fo,O_)): F_ and b.add(V,F_,np.zeros((len(V),2)),mt,True)
    FN='PLAIN_fbe9d8_.4_0_leaf'
    def fin(L): L=[A(*p) for p in L]; b.add(L,[list(range(len(L)))],np.zeros((len(L),2)),FN); b.add(L,[list(range(len(L)))[::-1]],np.zeros((len(L),2)),FN)
    fin([(0,-.185,.012),(0,-.27,.075),(0,-.30,.070),(0,-.262,.0)]); fin([(0,-.185,-.012),(0,-.262,.0),(0,-.30,-.062),(0,-.27,-.066)]); fin([(0,.10,.050),(0,.05,.092),(0,-.06,.070),(0,-.08,.036)])
    for s in(1,-1): fin([(s*.040,.15,-.022),(s*.115,.100,-.034),(s*.112,.060,-.036),(s*.042,.110,-.026)]); fin([(s*.030,-.02,-.032),(s*.075,-.060,-.048),(s*.066,-.085,-.048),(s*.028,-.05,-.030)])
    if q==0: [b.lathe([(.0075,0),(.006,.003),(0,.0045)],DK,10,(s*.030,.232,.016),R=Ry(s*pi/2)) for s in(1,-1)]; [b.rod((s*.012,.272,-.012),(s*.020,.298,-.022),.0012,C,4) for s in(1,-1)]
def bee(b,q):
    b.lathe([(0,-.0085),(.0024,-.006),(.0031,-.003),(.0026,0)],'PLAIN_2b2017_.7',8,R=Rx(-pi/2)); b.lathe([(.00265,-.0058),(.0031,-.0044)],'PLAIN_d99a2b_.7',8,R=Rx(-pi/2),flip=False); b.lathe([(.0033,-.0030),(.0030,-.0016)],'PLAIN_d99a2b_.7',8,R=Rx(-pi/2),flip=False); b.lathe([(.0022,0),(.0032,.002),(.0024,.0048),(0,.006)],'PLAIN_8a5f28_.95',8,R=Rx(-pi/2)); b.lathe([(0,.0052),(.0018,.0065),(0,.009)],'PLAIN_2b2017_.7',7,R=Rx(-pi/2))
    for s in(1,-1): L=[(0,.002,.0028),(s*.0085,.0035,.0042),(s*.0095,.0010,.0042),(s*.004,-.002,.0034)]; b.add(L,[[0,1,2,3],[3,2,1,0]],np.zeros((4,2)),'PLAIN_dfe6ea_.3_0_leaf')
house('verdure',shell,'VRD','VR',{'a':((52,92,30),(0,6,8),30,'x'),'b':((0,33.4,1.75),(0,0,5.),15,'x'),'c':((-2.4,-19.,1.7),(1.4,-42,3.6),16,'x'),'d':((8.6,9.2,1.7),(-3,-5.,1.6),17,'x'),'e':((14.6,-11.8,Z[1]+1.7),(-6,-26,4.),15,'x'),'f':((-26.,31.,1.7),(-35,19,3.4),16,0),'g':((-24.,-11.4,1.7),(-34,4.,1.4),16,0),'h':((-24.,-32.,1.7),(-36,-20,1.2),17,0),'i':((-24.,-35.,1.7),(-36,-44,1.),17,0),'j':((-22.6,2.6,Z[1]+1.7),(-31,-20,Z[1]+1.8),16,0),'k':((29.1,6.,1.7),(28.6,-30,1.6),18,0),'l':((25.4,11.,1.7),(36,26,1.3),17,0),'m':((25.6,9.,Z[1]+1.7),(35,30,Z[1]+1.3),17,0),'n':((29.4,-10.4,Z[1]+1.7),(28.6,-36,Z[1]+1.2),17,0),'o':((-20.,-44.,Z[2]+1.8),(-32,0,Z[2]+1.),17,'x'),'p':((20.,30.,Z[2]+1.8),(30,-20,Z[2]+.6),17,'x')},'vr',sun=(40,0,30),extra=(('GWI',gwing),('GBO',gbody),('KOI',koi),('BEE',bee)))
