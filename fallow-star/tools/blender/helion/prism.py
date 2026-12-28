"""PRISM GALLERIA, the great house of shops on the Bough: 84 by 100 m, four floors round a six-sided hall, a front of folded glass, a glass prism for a roof, a garden and a restaurant on top, a bridge to the station.
Middle at sector 491, 94 m towards the ships; +y looks at the station. PRM is the house, PS0.. are the shops, each a piece of its own, so that wares are only there when somebody stands before them.
prism.py [shot v=abc] -> raw/hel_prism.glb, src/helion/prism.json"""
from hp import *
reset(); Z=[.02,5.85,11.65,17.5,23.6]; RUN=escrun(5.83); YB=RUN/2; WB=4.4; HA=A((-12,-20),(0,-28),(12,-20),(12,20),(0,28),(-12,20)); XF=17.5; TER='MEGA_e4e1da_.14_0_z'; TER2='MEGA_8f8c86_.2_0_z'
def shell(q):
    b=Big(f'PRM_{q}',61); O=A((-41.4,-49.4),(41.4,-49.4),(41.4,46),(-41.4,46))
    # ground
    b.poly([(-42,-50,.02),(42,-50,.02),(42,50,.02),(-42,50,.02)],TER); b.cols.append(('box',(0,0,-.48),(84,100,1.),0))
    if q<2: ring(b,HA*.94,HA*1.0,.026,TER2); [b.boxes([(0,y,.026)],[(82.,.24,.008)],TER2) for y in(30.4,33.2,45.2)]; [b.boxes([(x,37.6,.026)],[(.24,14.6,.008)],TER2) for x in np.arange(-36,37,8)]
    # the floors: one and two end before the high entrance hall, three goes through to the glass
    for k in(1,2,3,4):
        P=A((-41.4,-49.4 if k!=3 else -30),(41.4,-49.4 if k!=3 else -30),(41.4,30 if k<3 else 46 if k==3 else 47),(-41.4,30 if k<3 else 46 if k==3 else 47)); slabh(b,P,[HA],Z[k],.55 if k<4 else .7,TER if k<4 else 'MEGA_a59d90_.8_0_p',LIN)
        if q<2: ring(b,off(HA,1.2),off(HA,1.5),Z[k]+.004,TER2); wall(b,HA*1.0,Z[k]-.62,Z[k]-.55,WRM) if q==0 else None; b.boxes([(0,30.06 if k<3 else 46.05,Z[k]-.28)],[(82.8,.10,.10)],WRM) if k<4 else None
        for s,has in((1,k<4),(-1,True)): # the two ways across
            if not has: continue
            y=s*(YB+WB/2); b.boxes([(0,y,Z[k]-.25)],[(24.1,WB,.5)],W,bev=.05 if q==0 else 0,skip=((2,1),)); b.poly([(-12.05,y-WB/2,Z[k]),(12.05,y-WB/2,Z[k]),(12.05,y+WB/2,Z[k]),(-12.05,y+WB/2,Z[k])],TER); b.cols.append(('box',(0,y,Z[k]-.25),(24.2,WB,.5),0)); q<2 and b.boxes([(0,y,Z[k]-.53)],[(23.8,WB-.5,.05)],WLT); q==0 and b.boxes([(0,y+j*.42,Z[k]-.575) for j in range(-4,5)],[(23.6,.07,.05)],WLT); q==0 and b.boxes([(0,y+e*1.05,Z[k]-.565) for e in(1,-1)],[(23,.10,.03)],WHT)
            inn=[]; 
            if s>0: inn=[(7.3,10.8),(13.2,16.7)] if k in(1,3) else []
            else: inn=[(7.3,10.8),(13.2,16.7)] if k==2 else [(13.2,16.7)] if k==4 else []
            rls(b,q,(-12,s*YB),(12,s*YB),Z[k],inn); rls(b,q,(-12,s*(YB+WB)),(12,s*(YB+WB)),Z[k])
        # parapets of the hall; gaps where one crosses and at the lifts
        for s in(1,-1):
            g=[(20+e*(YB+WB/2)-WB/2,20+e*(YB+WB/2)+WB/2) for e in(1,-1) if not(k==4 and e>0)]; ly=s*-17.2; g.append((20+ly-1.3,20+ly+1.3)); 
            if k<4: rls(b,q,(s*12,-20),(s*12,20),Z[k],g)
            for e in(1,-1): k<4 and rl(b,q,(s*12,e*20),(0,e*28),Z[k])
        if k<3: rls(b,q,(-41.4,30),(41.4,30),Z[k],[(41.4-21.7,41.4-18.3),(41.4+18.3,41.4+21.7)] if k==1 else [])
        if k==3: rls(b,q,(-41.4,46),(41.4,46),Z[k],[(41.4-2.3,41.4+2.3)])
        if k==4: rl(b,q,(-41.6,46.8),(41.6,46.8),Z[k],1.2); [rl(b,q,(s*41.6,-49.6),(s*41.6,46.8),Z[k],1.2) for s in(1,-1)]; rl(b,q,(-41.6,-49.6),(41.6,-49.6),Z[k],1.2)
    # moving stairs, one flight above the other
    for k in range(4):
        s=1 if k%2==0 else -1; x0=-3 if k%2==0 else 3
        for i,w in((-.78,1),(.78,-1)): esc(b,q,(x0+i*s,-s*YB,Z[k]),s*pi/2,Z[k+1]-Z[k],w)
    for s in(1,-1): lift(b,q,(s*10.75,-s*17.2,Z[0]),0. if s>0 else pi,Z,['Ground','First floor','Second floor','Station','Roof garden'],3.2)
    # stairs of stone in the entrance hall
    for x in(-20,20): stair(b,q,(x,30.+strun(Z[1]-Z[0],1)+.02,Z[0]),-pi/2,Z[1]-Z[0],3.2)
    # columns round the hall and in the entrance
    n=(24,12,6)[q]; C=[(s*14.6,y) for s in(1,-1) for y in(-22,-11.6,11.6,22)]+[(s*x,31.6) for s in(1,-1) for x in(12,30)]
    for x,y in C:
        for k in range(4):
            if y>30 and k in(1,2): continue
            z0=Z[k]; z1=(Z[k+1]-.55) if not(y>30 and k==0) else Z[3]-.55; t=np.linspace(0,1,(9,5,2)[q]); b.lathe(np.column_stack([.42+.42*t**5+.10*(1-t)**8,z0+(z1-z0)*t]),CC,n,(x,y,0),sharp=False); b.col((x,y,z0+1.6),(.9,.9,3.2)); q==0 and b.lathe([(.62,.0),(.62,.14),(.5,.2)],DK,n,(x,y,z0))
    # the front: folded glass
    X=np.linspace(-42,42,13); T=[.0,5.85,11.65,17.48,23.9]; yf=lambda i,j: 47+3*((i+j)%2); pt=lambda i,j: A(X[i],yf(i,j),T[j]); m=GL if q<2 else GLB; E=set()
    for i in range(12):
        for j in range(4):
            if i in(5,6) and j in(0,3): continue
            a,c,d,e=pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1); tr=((a,c,d),(a,d,e)) if (i+j)%2==0 else ((a,c,e),(c,d,e))
            for t in tr: f=[0,1,2] if np.cross(t[1]-t[0],t[2]-t[0])[1]>0 else [2,1,0]; b.add(t,[f],[(v[0],v[2]) for v in t],m)
            E|={(i,j,i+1,j),(i,j,i,j+1),(i+1,j,i+1,j+1),(i,j+1,i+1,j+1),(i,j,i+1,j+1) if (i+j)%2==0 else (i+1,j,i,j+1)}
    P0=A(*[pt(i,j) for i,j,_,_ in E]); P1=A(*[pt(k,l) for _,_,k,l in E]); dia=np.array([i!=k and j!=l for i,j,k,l in E]); b.rods(P0[~dia],P1[~dia],.15 if q<2 else .2,W,8 if q==0 else 4)
    if q<2:
        ix=np.where(dia)[0]; b.rods(P0[ix],P1[ix],.10,W,8 if q==0 else 4); d=(P1[ix]-P0[ix])
        for u in range(8): s_=[i for i in range(len(ix)) if int(round((P0[ix[i]][0]+P1[ix[i]][0])/14+6))%8==u]; s_ and b.rods(P0[ix][s_]+A(0,-.17,0),P1[ix][s_]+A(0,-.17,0),.035,HUE[u],5)
    # the way in from the street and the one from the station
    for x0,x1 in((-42,-7),(7,42)): b.cols.append(('box',((x0+x1)/2,48.6,12),(x1-x0,3.6,24),0))
    b.cols+=[('box',(0,48.6,10.6),(14,3.6,13.7),0),('box',(0,48.6,23.4),(14,3.6,1.6),0)]
    with b.at((0,48.3,0),Rz(pi/2)): # x outwards, y along
        b.boxes([(0,s*7.0,2.95) for s in(1,-1)]+[(0,0,5.35)],[(3.8,.5,5.9)]*2+[(3.8,14.4,1.1)],W,bev=.10 if q==0 else 0); b.boxes([(0,0,3.35)],[(3.0,13.4,.22)],W2); [b.col((0,s*7.,3),(3.8,.6,6)) for s in(1,-1)]
        if q<2:
            for y in(-4.2,0,4.2): sdoor(b,q,(-.3,y,.02),0.,2.6,2.9,0,W2)
            b.boxes([(-.3,y,1.6) for y in(-6.2,-2.1,2.1,6.2)],[(.16,1.3,3.2)],GL); [b.col((-.3,y,1.6),(.2,1.32,3.2)) for y in(-6.2,-2.1,2.1,6.2)]; b.col((-.3,0,4.1),(.3,13.6,1.6)); b.sheet(A([(-.3,-6.8,3.4),(-.3,-6.8,4.85)],[(-.3,6.8,3.4),(-.3,6.8,4.85)]),GL,None,False); label(b,q,(1.92,0,5.35),0.,'PRISM GALLERIA',9.,.86,W); b.boxes([(1.93,y,4.78) for y in np.linspace(-6,6,8)],[(.04,1.4,.05)],'EMIT_eaf4ff_5'); [b.boxes([(1.935,-6+12*u/7,4.70)],[(.04,1.4,.05)],HUE[u]) for u in range(8)]
        else: b.boxes([(0,0,2.2)],[(.2,13.4,4.4)],GLB)
        z=Z[3]; b.boxes([(0,s*7.0,z+3.1) for s in(1,-1)],[(3.8,.4,6.4)],W); b.boxes([(0,s*4.7,z+2.6) for s in(1,-1)],[(.12,4.4,5.2)],GL if q<2 else GLB); b.boxes([(0,s*2.45,z+1.6) for s in(1,-1)]+[(0,0,z+3.35)],[(.5,.3,3.2)]*2+[(.5,5.2,.3)],W,bev=.04 if q==0 else 0); b.sheet(A([(0,-2.4,z+3.5),(0,-2.4,z+5.4)],[(0,2.4,z+3.5),(0,2.4,z+5.4)]),GL if q<2 else GLB,None,False,to=(9,0,z+4)); [b.col((0,s*4.9,z+1.6),(3.6,4.4,3.2)) for s in(1,-1)]; q<2 and label(b,q,(.27,0,z+3.35),0.,'Prism Galleria',3.6,.24,W)
        # floor between the slab and the glass at the bridge
        b.boxes([(0,0,z-.25)],[(5.2,5.2,.5)],W,skip=((2,1),)); b.poly([(-2.6,-2.6,z),(2.6,-2.6,z),(2.6,2.6,z),(-2.6,2.6,z)],TER); b.col((0,0,z-.25),(5.4,5.2,.5)); [rl(b,q,(-2.4,s*2.45),(2.6,s*2.45),z) for s in(1,-1)]
    # the bridge to the station, 29 m over the street
    y0,y1=50.6,78.9; b.boxes([(0,(y0+y1)/2,Z[3]-.42)],[(5.0,y1-y0,.8)],W,bev=.12 if q==0 else 0,skip=((2,1),)); b.poly([(-2.3,y0,Z[3]),(2.3,y0,Z[3]),(2.3,y1,Z[3]),(-2.3,y1,Z[3])],TER); b.cols.append(('box',(0,(y0+y1)/2,Z[3]-.4),(5.0,y1-y0+.2,.8),0)); [rl(b,q,(s*2.32,y0),(s*2.32,y1),Z[3],1.15) for s in(1,-1)]
    if q<2:
        Yh=np.arange(y0+1.4,y1-.4,3.6)
        for i,y in enumerate(Yh): t=np.linspace(0,pi,13 if q==0 else 7); C_=np.column_stack([2.62*np.cos(t),np.full(len(t),y),Z[3]-.2+3.5*np.sin(t)**.6]); b.rods(C_[:-1],C_[1:],.09,W,7 if q==0 else 4); q==0 and b.rods([(C_[6]+A(-.5,0,-.12))],[(C_[6]+A(.5,0,-.12))],.03,HUE[i%8],5)
        t=np.linspace(.42,pi-.42,9); [b.sheet(np.stack([np.column_stack([2.6*np.cos(t),np.full(9,y),Z[3]-.2+3.48*np.sin(t)**.6]) for y in(y0,y1-.4)]),GL,None,True,to=v) for v in((0,64,99),)]
    q==0 and wayl(b,q,(0,34.),(0,y1),Z[3])
    # sides and back
    S_=[A((-42,46.6),(-42,-50),(42,-50),(42,46.6))]; Pw=A((-42,-50),(42,-50),(42,47),(-42,47)); gd=[0,1,3]
    wall(b,Pw,.02,Z[1],FS,sides=gd); wall(b,Pw,Z[1],Z[4]+.1,F5,sides=gd); ledges(b,Pw,[Z[1],Z[2],Z[3],Z[4]+.05],.35,.5,W)
    if q<2: fins(b,Pw,Z[1]+.3,Z[4]+1.0,W,4.8,.22,.7,1,sides=gd)
    for u,(x,y,d) in enumerate([(-42.1,0,(.3,97,24)),(42.1,0,(.3,97,24)),(0,-50.1,(84,.3,24))]): b.cols.append(('box',(x,y-1.5 if u<2 else y,12.6 if u else 12.6),d if u else (.3,97,24),0)) if False else None
    for s in(1,-1): # a way out to the side street through the ground floor on the right, a wall on the left
        for a,c in(((-50,-.6),(2.6,47)) if s>0 else ((-50,47),)): b.cols.append(('box',(s*42.05,(a+c)/2,12),(.4,c-a,24),0))
        if s>0: b.cols.append(('box',(42.05,1.,13.5),(.4,3.4,21),0))
    b.cols.append(('box',(0,-50.05,12),(84,.4,24),0))
    if q<2:
        with b.at((42.1,1.,.02),Rz(0)): b.boxes([(0,s*1.75,1.6) for s in(1,-1)]+[(0,0,3.3)],[(.7,.3,3.3)]*2+[(.7,3.8,.3)],W,bev=.04); sdoor(b,q,(0,0,0),0.,2.4,2.8,0,W2); b.boxes([(.0,s*1.5,1.6) for s in(1,-1)],[(.12,.4,3.2)],D); [b.col((0,s*1.5,1.6),(.4,.5,3.2)) for s in(1,-1)]; label(b,q,(.37,0,3.3),0.,'To the shops',2.6,.24,W)
        for x in(-24,24): b.boxes([(x,-50.35,2.0)],[(7.6,.5,4.0)],D,bev=.06); b.boxes([(x,-50.62,.6+i*.52) for i in range(7)],[(6.6,.05,.44)],H2); label(b,q,(x,-50.66,4.4),-pi/2,'Deliveries. Staff only',5.,.42); q==0 and crates(b,q,(x+5.6,-51.6,.02),.2,2,int(x+30))
        label(b,q,(-42.42,10,8.8),pi,'PRISM GALLERIA',14.,1.5,W); label(b,q,(42.42,10,8.8),0.,'PRISM GALLERIA',14.,1.5,W)
    # the glass prism over the hall
    zw=Z[4]+3.4; R0,R1=A(0,-16,35.5),A(0,16,35.5); H3=np.column_stack([HA,np.full(6,zw)]); m=GL if q<2 else GLB
    for tri_ in((H3[0],H3[1],R0),(H3[1],H3[2],R0),(H3[3],H3[4],R1),(H3[4],H3[5],R1)): t=A(*tri_); f=[0,1,2] if np.cross(t[1]-t[0],t[2]-t[0])[2]>0 else [2,1,0]; b.add(t,[f],t[:,:2],m)
    for a,c,d,e in((H3[2],H3[3],R1,R0),(H3[5],H3[0],R0,R1)): b.add(A(a,c,d,e),[[0,1,2,3]],[(v[1],v[2]) for v in(a,c,d,e)],m)
    b.rods([H3[0],H3[1],H3[2],H3[3],H3[4],H3[5],R0],[R0,R0,R0,R1,R1,R1,R1],.24,W,10 if q==0 else 5); b.rods(H3,np.roll(H3,-1,0),.28,W,10 if q==0 else 5)
    if q<2: U=np.linspace(-16,16,9); b.rods([(s*12,y*1.25,zw) for s in(1,-1) for y in U],[(0,y,35.5) for s in(1,-1) for y in U],.09,W,6); b.rods([(s*6,-22+4*.0,(zw+35.5)/2) for s in(1,-1)],[(s*6,22,(zw+35.5)/2) for s in(1,-1)],.07,W,6)
    # its glass foot on the roof, with two doors
    for i in range(6):
        p,r=HA[i],HA[(i+1)%6]; L=np.linalg.norm(r-p); cut=[]
        if abs(p[0]-r[0])<.01: yy=lambda y: abs(y-p[1]); s=np.sign(p[0]); d=yy(-(YB+WB/2)); l=yy(-s*17.2); cut=[(d-1.45,d+1.45,2.9),(l-1.3,l+1.3,3.3)]; q<2 and sdoor(b,q,(p[0],-(YB+WB/2),Z[4]),0. if s>0 else pi,2.6,2.7,0,W2)
        if q<2: glasswall(b,q,p,r,Z[4],zw,2.4,1,W,.10,cut=cut)
        else: b.sheet(A([(*p,Z[4]),(*p,zw)],[(*r,Z[4]),(*r,zw)]),GLB,None,False,away=(0,0,Z[4]+1))
    # what hangs in the two halls
    rng=np.random.default_rng(4); L_=[(x,y,z,l,.20+.05*(i%3)) for i,(x,y,z,l) in enumerate([(rng.uniform(-34,34),38.2+rng.uniform(-3.6,3.6),8.6+rng.uniform(-1,4.5),rng.uniform(2.,4.4)) for _ in range(46)]) if abs(abs(x)-20)>3.4]
    prisms(b,q,L_ if q==0 else L_[::3]); prisms(b,q,[(0,s*(21.5+i*1.1)*.96,24.+1.4*math.sin(i*2.),5.5-i*.5,.5) for s in(1,-1) for i in range(4)] if q<2 else [])
    # the entrance hall: desk, plan, seats, water, trees
    if q<2:
        desk(b,q,(0,36.4,.02),pi/2,6.,WLT,STO,0.); label(b,q,(0,36.86,.62),pi/2,'Questions, parcels, lost gloves',4.6,.34,WLT)
        for s in(1,-1): pool(b,q,rr(9,4.2,2,6,(s*31,38.5)),.02,.45,W2,.5); b.cols.append(('prism',rr(9.9,5.1,2.4,4,(s*31,38.5)),.0,.5)); seats(b,q,(s*10.6,41.8,.02),-pi/2,5); palms(b,q,(s*8.,43.6,.02),.9,.7,4,.6); bench(b,s*31,34.6,.02,pi/2) if False else None
    if q==0:
        npc(b,(-1.2,35.4,.02),pi/2,'desk'); npc(b,(1.4,35.4,.02),pi/2,'desk'); fx(b,'use',(-1.2,37.4,.02),-pi/2,'info'); fx(b,'use',(1.4,37.4,.02),-pi/2,'info')
        for x in(-5.4,5.4): b.boxes([(x,40.4,1.7)],[(.9,.34,3.4)],W2,bev=.05); fx(b,'scr',(x,40.58,2.1),pi/2,'pylon',.7,2.2); fx(b,'scr',(x,40.22,2.1),-pi/2,'pylon',.7,2.2); b.col((x,40.4,1.7),(.9,.34,3.4))
        for k,y,nm in((0,29.4,('Daily Field','Filament','Small Hours','Petal & Stem')),(1,-24.,('Selvage','Second Moon','Nook & Span','')),(2,-24.,('Torque & Twine','Slow Steam','The Skylight','')),(3,-24.,('Food court','Station','Above the Line',''))): board(b,q,(0,29.0 if k==0 else 28.8,Z[k]+3.7),pi/2,5.0,1.0,'floor',1.0,True,k)
        for k in range(4): [bulb(b,(s*14.8,y,Z[k]+4.2)) for s in(1,-1) for y in(-18,0,18)]; [bulb(b,(0,s*26.,Z[k]+4.)) for s in(1,-1)]
        for x in(-30,-10,10,30): bulb(b,(x,39,5.5))
        for k in range(1,4): [bench(b,s*15.,y,Z[k],0. if s>0 else pi) for s in(1,-1) for y in(-4.5,4.5)]; [palms(b,q,(s*14.9,y,Z[k]),.55,.55,3,.45) for s in(1,-1) for y in(-7.4,0.,7.4)]
        for s in(1,-1): vend(b,q,(s*8.6,-28.9,.02),pi/2); bins(b,s*10.2,-29.2,.02,0)
        for x,y in((-9,10),(9,-10),(-9,-9),(9,9)): bench(b,x,y,.02,pi/2 if abs(y)>8 else 0)
    # the ground of the hall: two round basins and trees that reach the second floor
    for s in(1,-1):
        c=(0,s*19.5); pool(b,q,ngon((40,20,10)[q],4.2,c),.02,.5,W2,.5) if q<2 else None; b.cols.append(('prism',ngon(16,4.7,c),0.,.52)); bed(b,q,ngon((28,14,8)[q],1.7,c),.3,.5); tree(0,s*19.5,.75,1,1.25)
        for x in(-8.2,8.2): bed(b,q,ngon((24,12,7)[q],1.5,(x,s*14.4)),.02,.55); tree(x,s*14.4,.5,2,.9)
    # the garden on the roof
    z=Z[4]
    for x,y,w,h in((-28,-10,12,26),(28,-10,12,26),(-28,-38,18,12),(28,-38,18,12),(0,-41,20,8),(-33,32,9,14),(33,32,9,14)):
        bed(b,q,rr(w,h,2.6,6 if q==0 else 2,(x,y)),z,.55,WLT if q==0 else W2); r=np.random.default_rng(abs(int(x*7+y))); [tree(x+r.uniform(-w/2+1.4,w/2-1.4),y+r.uniform(-h/2+1.4,h/2-1.4),z+.5,int(r.integers(4)),r.uniform(.5,1.)) for _ in range(int(w*h/22))]
        if q==0: [bench(b,x+s*(w/2+1.1),y,z,0. if s>0 else pi) for s in(1,-1) if abs(x+s*(w/2+1.1))<40]; [lamp(b,q,x+s*(w/2+.8),y+h/2-1.,z,0 if s>0 else pi,3.) for s in(1,-1) if abs(x+s*(w/2))<38]
    if q<2: plant(b,q,A((-9,-49),(9,-49),(9,-46.2),(-9,-46.2)),z,5,.8)
    return b
# ================================================================================================ the shops
W0,W1=-40.6,-XF; HS=4.55
@shop((0,-39.4,2.3),44.)
def daily(b,q):
    """Daily Field: what the city eats"""
    z=Z[0]; q<2 and (room(b,q,-40.6,40.6,-49.0,-30.2,z,HS,LIN,None,'Y'),front_(b,q,(40.6,-30.1),(-40.6,-30.1),z,HS+.7,'Daily Field',(.28,.72),3.,'PLAIN_2f5c38_.5'))
    if q>1: return
    BULK[0]=2.2
    for i in range(11): cooler(b,q,(-19.8+i*3.75,-48.4,z),pi/2,3.6); 
    for i in(1,4,7,10): shelf(b,q,(-19.8+i*3.75,-47.6,z),-pi/2,'Daily Field',10+i//4%3)
    BULK[0]=2.2
    for i in range(12): rackS(b,q,(-20.4+i*3.2,-41.2,z),0.,'Daily Field',i%10,6.4,1.75,4,(0,0,2,0,3)[i%5])
    BULK[0]=1.
    for i in range(6): fruit(b,q,(-36.4+(i%2)*4.2,-46.0+(i//2)*4.4,z),pi/2,3.,i); fx(b,'use',(-36.4+(i%2)*4.2,-44.9+(i//2)*4.4,z),-pi/2,'shelf','Daily Field',13)
    desk(b,q,(27.4,-46.2,z),pi/2,9.,WLT,MRB); [pastry(b,q,(27.4+d,-45.92,z+1.1),pi/2,1.8) for d in(-3,0,3)]; b.boxes([(27.4,-48.7,1.7)],[(9.6,.3,3.)],WDK); q==0 and [goods_(b2,0,0,0,0) for b2 in()]; npc(b,(26,-47.4,z),pi/2,'till'); npc(b,(29.4,-47.4,z),pi/2,'till'); label(b,q,(27.4,-48.5,3.5),pi/2,'Bread and cheese',4.4,.46,WDK); fx(b,'use',(27.4,-45.1,z),-pi/2,'shelf','Daily Field',14)
    [rack(b,q,(35.4,-47.0+i*3.6,z),pi/2,5.,1.9,5,2,True) for i in range(3)]; [fx(b,'use',(35.4,-45.9+i*3.6,z),-pi/2,'shelf','Daily Field',2) for i in range(3)]
    for i,x in enumerate((20.,24.4,28.8,33.2)): till(b,q,(x,-33.6,z),0.); b.boxes([(x,-33.6,2.6)],[(.5,.5,.10)],W2); 
    for i in range(4): kiosk(b,q,(12.+i*1.4,-32.4,z),-pi/2,'pay'); 
    if q==0:
        for x in(-24.,22.): # nested baskets
            for i in range(9): b.boxes([(x+e*.20,-31.7,z+.12+i*.055) for e in(1,-1)]+[(x,-31.7+e*.14,z+.12+i*.055) for e in(1,-1)],[(.012,.30,.10)]*2+[(.42,.012,.10)]*2,'PLAIN_2f5c38_.5')
        for x in(-34,-20,-6,8,22,34): bulb(b,(x,-40,3.9)); bulb(b,(x,-33,3.9))
        # a band of colour in the floor that leads round, slats of wood under the ceiling over the fruit, round tables with what is in season
        b.poly([(-38.6,-36.6,z+.004),(38.6,-36.6,z+.004),(38.6,-35.7,z+.004),(-38.6,-35.7,z+.004)],'PLAIN_2f5c38_.45'); b.poly([(-38.6,-48.2,z+.004),(-37.7,-48.2,z+.004),(-37.7,-36.6,z+.004),(-38.6,-36.6,z+.004)],'PLAIN_2f5c38_.45')
        b.boxes([(x,-41.2,z+4.02) for x in np.arange(-39.6,-25.4,.62)],[(.07,14.4,.30)],WLT); b.boxes([(-32.6,y,z+4.24) for y in(-46.4,-41.2,-36.)],[(14.4,.08,.10)],DK)
        r_=np.random.default_rng(31)
        for i,x in enumerate((-15.,-7.6,5.4,12.)):
            with b.at((x,-33.4,z)):
                b.lathe([(.98,.70),(1.0,.74),(.98,.78),(0,.78)],WLT,28); b.lathe([(.36,0),(.36,.04),(.07,.10),(.07,.70)],DK,18); b.col((0,0,.4),(1.7,1.7,.8)); K=HU[(i*3+1)%8]
                for t,(n_,rr_) in enumerate(((14,.80),(9,.52),(5,.26))): b.boxes([(rr_*math.cos(j*2*pi/n_),rr_*math.sin(j*2*pi/n_),.78+.09+t*.18) for j in range(n_)],[(.20,.24,.18)],K if t%2==0 else W2,R=[Rz(j*2*pi/n_) for j in range(n_)],bev=.012); b.boxes([((rr_+.102)*math.cos(j*2*pi/n_),(rr_+.102)*math.sin(j*2*pi/n_),.78+.09+t*.18) for j in range(n_)],[(.004,.15,.08)],W2 if t%2==0 else K,R=[Rz(j*2*pi/n_) for j in range(n_)])
            fx(b,'use',(x,-32.1,z),-pi/2,'shelf','Daily Field',(3,9,5,7)[i])
        # trolleys, one pushed into the other
        for s,x0 in((1,-27.6),(-1,26.6)):
            for i in range(7):
                x=x0+s*i*.27; b.boxes([(x,-31.4+e*.27,z+.72) for e in(1,-1)],[(.86,.012,.34)],STL); b.boxes([(x+s*.42,-31.4,z+.70),(x,-31.4,z+.56)],[(.012,.54,.30),(.84,.54,.012)],STL); b.rods([(x-s*.46,-31.68,z+1.0)],[(x-s*.46,-31.12,z+1.0)],.018,'PLAIN_2f5c38_.5',8); b.rods([(x-s*.42,-31.4+e*.26,z+.12) for e in(1,-1)],[(x-s*.46,-31.4+e*.26,z+1.0) for e in(1,-1)],.012,STL,6); b.boxes([(x,-31.4+e*.25,z+.14) for e in(1,-1)],[(.84,.03,.03)],STL)
            b.col((x0+s*.8,-31.4,z+.5),(2.6,.62,1.))
        for x,t in((-33,'Fruit and greens'),(-15,'Dry food'),(-2,'Bottles'),(11,'Household')): b.boxes([(x,-37.0,3.35)],[(3.,.06,.5)],W2); label(b,q,(x,-36.96,3.35),pi/2,t,2.8,.4); b.rods([(x+e*1.3,-37,3.6) for e in(1,-1)],[(x+e*1.3,-37,HS) for e in(1,-1)],.012,STL,5)
@shop((-29,-12,2.3))
def filament(b,q):
    """Filament: machines one can hold"""
    z=Z[0]; y0,y1=-28.,4.; q<2 and (room(b,q,W0,W1,y0,y1,z,HS,'PLAIN_e9ecec_.4','MEGA_c9ccca_.3_0_z','X',W2),front_(b,q,(W1,y0),(W1,y1),z,HS+.7,'Filament',(.5,),3.2,DK))
    if q>1: return
    for i in range(5):
        for j,x in enumerate((-22.4,-28.4)): show(b,q,(x,-25+i*6.2 if j==0 else -22.4+i*5.6,z),0.,2.6 if j==0 else 2.4,(0,1,2,0,3)[(i+j*2)%5]); fx(b,'use',(x+.95,-25+i*6.2 if j==0 else -22.4+i*5.6,z),pi,'shelf','Filament',(i+j*2)%5)
    desk(b,q,(-36.6,-12,z),0.,8.,W2,STO); [npc(b,(-37.8,y,z),0.,'till') for y in(-14,-10)]; fx(b,'use',(-35.8,-13.6,z),pi,'till','Filament'); b.boxes([(-40.2,-12,2.1)],[(.4,14,3.4)],DK); [fx(b,'scr',(-39.98,-12+d,2.3),0.,'demo',4.2,2.4,i) for i,d in enumerate((-4.5,0,4.5))]
    rackS(b,q,(-39.9,-24,z),0.,'Filament',5,6.,2.1,5,0,False); rackS(b,q,(-39.9,.0,z),0.,'Filament',6,6.,2.1,5,0,False)
    # the wall towards the wash rooms: every case, strap and cable in the order of the rainbow; opposite, three shells to listen in
    b.boxes([(-29.5,3.93,1.75)],[(19.,.10,2.6)],DK); q==1 and [b.boxes([(-38.4+i*2.45,3.86,1.75)],[(2.1,.05,2.2)],HU[i]) for i in range(8)]
    if q==0:
        rr_=np.random.default_rng(12)
        for i in range(56):
            c_=HU[i*8//56]; x=-38.6+i*.332
            for j in range(6):
                k=int(rr_.integers(4)); y,zz=3.84,.72+j*.40
                if k==0: b.boxes([(x,y,zz)],[(.15,.05,.27)],c_,bev=.012); b.boxes([(x,y-.028,zz+.02)],[(.10,.004,.14)],W2)
                elif k==1: b.lathe([(.085,0),(.115,0),(.115,.03),(.085,.03),(.085,0)],c_,14,(x,y,zz),R=Rx(pi/2))
                elif k==2: b.boxes([(x-.04,y,zz),(x+.04,y,zz)],[(.045,.03,.28)],c_,bev=.008); b.boxes([(x,y,zz+.15)],[(.12,.035,.03)],STL)
                else: b.boxes([(x,y,zz)],[(.20,.05,.13)],c_,bev=.02); b.boxes([(x,y-.03,zz)],[(.11,.006,.05)],DK)
        b.rods([(x,3.88,.72+j*.40+.17) for x in(0,) for j in range(0)] or [(-38.8,3.87,3.02)],[(-20.2,3.87,3.02)],.02,WHT,6)
    label(b,q,(-29.5,3.86,3.35),-pi/2,'Everything that goes round it',5.4,.40,DK); fx(b,'use',(-34.,2.9,z),pi/2,'shelf','Filament',5); fx(b,'use',(-26.,2.9,z),pi/2,'shelf','Filament',6)
    for i,x in enumerate((-36.6,-32.4,-28.2)):
        with b.at((x,-26.2,z),Rz(pi/2)):
            n_=(20,8)[q]; b.lathe([(1.02,0),(1.10,.6),(1.12,1.2),(1.02,1.8),(.72,2.2),(.30,2.38),(0,2.42)],HU[(5,3,1)[i]],n_,a0=pi*.5,a1=pi*1.5,sharp=False); b.lathe([(0,2.36),(.28,2.32),(.68,2.15),(.96,1.77),(1.05,1.2),(1.03,.6),(.95,0)],'PLAIN_3a3d42_.95',n_,a0=pi*.5,a1=pi*1.5,sharp=False); b.boxes([(-.46,0,.23)],[(.62,1.3,.46)],'PLAIN_3a3d42_.95',bev=.05); b.col((-.98,0,1.1),(.2,1.7,2.2)); b.col((-.46,0,.24),(.62,1.3,.48)); fx(b,'seat',(-.46,0,.47),0.); q==0 and b.lathe([(.20,2.20),(.17,2.24),(0,2.24)],WRM,16,(-.42,0,0),flip=True)
    # one machine taken apart: ten layers of a slate on wires, so that one can see what is in it
    b.boxes([(-34.4,-4.,z+.05)],[(4.4,3.2,.10)],DK,bev=.02); b.col((-34.4,-4.,z+.05),(4.4,3.2,.1))
    if q==0:
        for i,(m_,w_) in enumerate(((GL,1.),('EMIT_24507a_.8',.97),(BRS,.97),('PLAIN_1f5c44_.5',.93),(DK,.9),(COP,.86),('PLAIN_2f5c38_.4',.93),(STL,.96),(W2,1.))): b.boxes([(-36.+i*.40,-4.,z+1.75)],[(.03,1.9*w_,1.25*w_)],m_,bev=.012 if m_!=GL else 0); b.rods([(-36.+i*.40,-4+e*.8,z+2.35) for e in(1,-1)],[(-36.+i*.40,-4+e*.8,HS) for e in(1,-1)],.004,STL,4)
        r2=np.random.default_rng(5); b.boxes([(-34.8+.025,-4+r2.uniform(-.75,.75),z+1.75+r2.uniform(-.5,.5)) for _ in range(46)],[(.05,r2.uniform(.05,.2),r2.uniform(.04,.14)) for _ in range(46)],DK); b.boxes([(-34.4,-4.,z+.115)],[(4.,2.8,.02)],WHT)
    fx(b,'use',(-31.6,-4.,z),pi,'look','slate'); [hoop(b,q,x,y,z+3.55,r_,HS) for x,y,r_ in((-25.4,-19.,2.6),(-25.4,-12.,3.3),(-25.4,-4.6,2.6))]
    for i,(x,y) in enumerate(((-32.4,-19.6),(-32.2,-13.2))): # round seats with a tree in the middle
        b.lathe([(1.25,.0),(1.25,.40),(1.20,.44),(.62,.44),(.62,.62),(.55,.62),(.55,.50),(0,.50)],WLT,(40,12)[q],(x,y,z),mats=[W2,WLT,WLT,W2,W2,W2,SOIL]); b.col((x,y,z+.22),(2.3,2.3,.44)); tree(x,y,z+.5,(1,2)[i],.42); [bigleaf(b,q,(x+.3*math.cos(t_),y+.3*math.sin(t_),z+.5),.34,i+j,10) for j,t_ in enumerate((.5,2.6,4.7))]; [fx(b,'seat',(x+.93*math.cos(t_),y+.93*math.sin(t_),z+.45),t_) for t_ in np.arange(5)*2*pi/5+.3]; rug(b,q,(x,y,z),.2,4.,4.,'PLAIN_3f5a66_.95') if False else (q<2 and b.lathe([(2.2,.012),(0,.012)],'PLAIN_3f5a66_.95',(44,14)[q],(x,y,z),flip=True))
    if q==0:
        for i in range(7): x,y,h=-24-(i%3)*4.6,-24+i*4.2,3.55+.3*math.sin(i*2.); b.boxes([(x,y,h)],[(.34,.20,.10)],ACR,bev=.04); b.rods([(x,y,h)]*4,[(x+sx*.30,y+s*.30,h+.02) for sx in(1,-1) for s in(1,-1)],.016,DK,6); [b.lathe([(.17,0),(.185,0),(.185,.06),(.17,.06),(.17,0)],HU[i%8],18,(x+sx*.30,y+s*.30,h-.01)) for sx in(1,-1) for s in(1,-1)]; b.rod((x,y,h+.05),(x,y,HS),.004,STL,4)
        for x in(-22,-29,-36): [bulb(b,(x,y,3.8)) for y in(-22,-12,-2)]
        npc(b,(-25,-16,z),1.2,'look'); npc(b,(-25.5,-6,z),-.6,'look')
@shop((29,-15,2.3))
def hours(b,q):
    """Small Hours: open all night, and a counter for plasters"""
    z=Z[0]; y0,y1=-28.,-2.; q<2 and (room(b,q,XF,40.6,y0,y1,z,HS,LIN,None,'x'),front_(b,q,(XF,y1),(XF,y0),z,HS+.7,'Small Hours',(.6,),2.8,NVY))
    if q>1: return
    [rackS(b,q,(22.6+i*3.1,-20.6,z),0.,'Small Hours',i,7.,1.6,4,(0,2,0)[i]) for i in range(3)]; [rackS(b,q,(22.6+i*3.1,-10.6,z),0.,'Small Hours',3+i,5.,1.6,4,(3,0,0)[i]) for i in range(3)]; [cooler(b,q,(40.0,-26+i*3.8,z),pi,3.6) for i in range(3)]; [shelf(b,q,(39.2,-26+i*3.8,z),0.,'Small Hours',6) for i in range(3)]
    till(b,q,(20.4,-5.2,z),pi/2); desk(b,q,(35.6,-8.,z),pi,6.,W2,MRB); b.boxes([(40.2,-8.,1.5)],[(.7,7.,3.)],LIN); q==0 and b.boxes([(39.84,-11.2+i*.64,.3+j*.36) for i in range(11) for j in range(8)],[(.02,.60,.32)],W2,bev=.006); q==0 and b.boxes([(39.82,-11.2+i*.64,.3+j*.36) for i in range(11) for j in range(8)],[(.02,.14,.02)],STL); npc(b,(37.,-7.4,z),pi,'till'); fx(b,'use',(34.8,-8.6,z),0.,'shelf','Small Hours',7); label(b,q,(39.8,-8,3.4),pi,'Plasters and good advice',4.2,.44,W2); [bulb(b,(x,y,3.8)) for x in(24,34) for y in(-22,-8)]; npc(b,(27.2,-16.4,z),pi,'look')
@shop((29,16,2.3))
def petal(b,q):
    """Petal & Stem: flowers, open to the hall"""
    z=Z[0]; y0,y1=4.,29.6; q<2 and (room(b,q,XF,40.6,y0,y1,z,HS,'MEGA_9aa79a_.7_0_c','MEGA_7d7a72_.5_0_z','x'),front_(b,q,(XF,y1),(XF,y0),z,HS+.7,'Petal & Stem',(.5,),2.8,'PLAIN_39503f_.6',gl=False))
    if q>1: return
    r=np.random.default_rng(9)
    for i in range(4):
        with b.at((21.5+(i%2)*6.2,9.5+(i//2)*11,z)):
            for t,(w,h) in enumerate(((3.6,.32),(2.4,.64),(1.2,.96))): b.lathe([(w/2,0),(w/2,h),(0,h)],WD,(28,12)[q]); b.col((0,0,h/2),(w*.86,w*.86,h))
            for t,(rad_,h,n) in enumerate(((1.5,.32,16),(.9,.64,10),(.3,.96,4))):
                for k in range(n if q==0 else n//3): a=k*2*pi/n; posy(b,q,(rad_*math.cos(a),rad_*math.sin(a),h),int(r.integers(8)))
        fx(b,'use',(21.5+(i%2)*6.2-2.1,9.5+(i//2)*11,z),0.,'shelf','Petal & Stem',i%3)
    b.boxes([(39.9,17,1.0+j*.7) for j in range(3)],[(1.2,18,.05)],WD); b.col((39.9,17,1.2),(1.3,18,2.4)); [tree(39.9,8.6+i*1.4,1.05+(i%3)*.7,3+(i%2),.22+.04*(i%3)) for i in range(13)]; [palms(b,q,(35.4,8+i*4.6,z),.5,.5,3+(i%2),.5) for i in range(5)]
    desk(b,q,(33.,27.2,z),-pi/2,4.4,WD,WLT); npc(b,(33.,28.3,z),-pi/2,'till'); fx(b,'use',(33.,26.4,z),pi/2,'till','Petal & Stem'); [bulb(b,(x,y,3.8)) for x in(24,35) for y in(10,22)]
def posy(b,q,p,c):
    """a bucket of cut flowers"""
    b.lathe([(.10,0),(.13,.26),(.12,.26),(0,.2)],[COP,STL,'PLAIN_dfe4e6_.4_.1'][c%3],(12,6)[q],p)
    if q: b.lathe([(.05,.26),(.17,.42),(.10,.52),(0,.54)],HU[c],6,p); return
    for i in range(11): a=i*2.4; r_=.03+.012*i; e=A(p[0]+r_*math.cos(a)*1.15,p[1]+r_*math.sin(a)*1.15,p[2]+.52-.012*i+.03*math.sin(i*5.)); b.rods([(p[0]+r_*.4*math.cos(a),p[1]+r_*.4*math.sin(a),p[2]+.22)],[e],.004,LEAF[i%3],3); b.lathe([(.008,-.02),(.034,.006),(.040,.018),(.018,.012),(0,.02)],HU[(c+(i%5==0)*3)%8],7,e,Rz(a)@Ry(.5)); i%2==0 and b.add([e+A(0,0,-.10),e+A(.05*math.cos(a),.05*math.sin(a),-.07),e+A(.02,0,-.16)],[[0,1,2]],[(0,0),(1,0),(0,1)],LEAF[i%3])
@shop((-29,17,2.3))
def rest_(b,q):
    """wash rooms and a quiet corner"""
    z=Z[0]
    if q>1: return
    room(b,q,W0,-28.,6.,29.6,z,3.4,CER,'MEGA_9fa8a8_.4_0_t','',W2) if False else None
    for y0,y1,t in((6.,17.2,'Wash rooms'),(18.4,29.6,'Wash rooms, wide doors')):
        room(b,q,W0,-28.4,y0,y1,z,3.3,CER,TER2,'X'); m=(y0+y1)/2; b.boxes([(-28.3,(y0+m-1.1)/2,1.65),(-28.3,(y1+m+1.1)/2,1.65)],[(.2,m-1.1-y0,3.3)]*2,WLT); b.boxes([(-28.3,m,3.0)],[(.2,2.2,.6)],WLT); [b.col((-28.3,c,1.65),(.24,m-1.1-y0,3.3)) for c in((y0+m-1.1)/2,(y1+m+1.1)/2)]; label(b,q,(-28.18,m,3.0),0.,t,2.,.3,WLT); stalls(b,q,(W0+.1,m-1.,z),0.,7 if y1-y0<11.5 else 7); basins(b,q,(-31.6,y0+.12,z),pi/2,5); basins(b,q,(-31.6,y1-.12,z),-pi/2,5)
    b.poly([(W0,5.9,3.45),(-28.2,5.9,3.45),(-28.2,29.7,3.45),(W0,29.7,3.45)],W2); wall(b,A((-28.2,5.),(-28.2,29.7)),3.3,Z[1]-.6,W2) if False else b.boxes([(-28.3,17.8,(3.3+Z[1]-.55)/2)],[(.2,23.8,Z[1]-.55-3.3)],W2); b.boxes([(-28.3,17.8,1.65)],[(.2,1.2,3.3)],WLT); b.col((-28.3,17.8,1.65),(.24,1.3,3.3)); b.boxes([(-23,5.,2.6),(-23,29.8,2.6)],[(11,.2,5.2)],W2); [b.col((-23,y,2.6),(11,.24,5.2)) for y in(5.,29.8)]
    [sofa(b,q,(-22.6+(i%2)*2.6,10.5+(i//2)*6.4,z),0. if i%2==0 else pi,2.3,(GRV,TEA,RSE)[i//2]) for i in range(6)]; [table(b,q,(-21.3,10.5+i*6.4,z),.36,.42,WD) for i in range(3)]; vend(b,q,(-27.6,8.4,z),0.); vend(b,q,(-27.6,27.2,z),0.,'PLAIN_dfe4e6_.4_.1'); [palms(b,q,(-19.,y,z),.6,.6,3,.5) for y in(7.,14,21,28)]; [bulb(b,(-22.5,y,4.2)) for y in(10,24)]; [bulb(b,(-35,y,2.9)) for y in(11.6,24.)]; [rug(b,q,(-21.3,10.5+i*6.4,z),0.,4.2,2.9,CLO[(i*2)%10],CLO[4]) for i in range(3)]
@shop((-29,0,8.2),30.)
def selvage(b,q):
    """Selvage: clothes, with cabins at the back"""
    z=Z[1]; y0,y1=-29.6,29.6; q<2 and (room(b,q,W0,W1,y0,y1,z,HS,LIN,'MEGA_a98a63_.45_0_o','X',W2),front_(b,q,(W1,y0),(W1,y1),z,HS+.7,'Selvage',(.25,.75),3.2,'PLAIN_4a4038_.6'))
    if q>1: return
    for i in range(6): # stages at the glass
        y=-26+i*10.4-(0 if i<3 else 0); b.boxes([(-19.6,y,z+.12)],[(2.2,3.4,.24)],W,bev=.03); b.col((-19.6,y,z+.12),(2.2,3.4,.24)); [dummy(b,q,(-19.5+.3*((k+i)%2),y-1.+k*1.,z+.24),.2*(k-1),i*3+k,(i+k)%2==0) for k in range(3)]
    for i in range(8):
        y=-26.+i*7.3; [rail_(b,q,(x,y+(1.2 if j%2 else 0),z),pi/2 if (i+j)%2 else 0.,2.2,(i+j)%3==0) for j,x in enumerate((-24.4,-29.2,-33.6))]; fx(b,'use',(-26.8,y,z),0.,'shelf','Selvage',i%4)
    [rackS(b,q,(-39.9,-26+i*5.2,z),0.,'Selvage',4+i%2,4.6,2.1,5,3,False,wood=True) for i in range(4)]; fitting(b,q,(-40.4,8.,z),0.,4); fitting(b,q,(-40.4,17.,z),0.,4); fx(b,'use',(-38.2,8.,z),pi,'fitting'); fx(b,'use',(-38.2,17.,z),pi,'fitting'); label(b,q,(-40.3,12.5,z+3.2),0.,'Fitting rooms',2.6,.34); till(b,q,(-35.6,-2.6,z),0.); till(b,q,(-35.6,1.4,z),0.) if False else None; [sofa(b,q,(-35.,y,z),pi,2.) for y in(10.,19.)]; rackS(b,q,(-36.2,27.8,z),-pi/2,'Selvage',6,6.,1.4,3,0,False,wood=True)
    # lengths of cloth in bows under the ceiling, from the glass to the cabins: the sign of the house
    [swags(b,q,-19.2,-38.6,-27.+i*3.0,z+4.05,1.5,CLO[(i*3)%10],3+i%2,.42+.12*(i%3),i) for i in range(19)]
    [folded(b,q,(x,y,z),0.,3.,1.3,i) for i,(x,y) in enumerate(((-24.4,-17.),(-29.6,-22.5),(-24.6,3.4),(-29.4,10.4),(-24.4,17.6),(-30.,24.2)))]; [glass_(b,q,(x,y,z),a) for x,y,a in((-31.6,-15.6,.3),(-27.,-5.4,2.7),(-31.8,3.6,-.4),(-27.2,20.6,2.9))]; [rug(b,q,(x,y,z),a,3.2,5.2,'PLAIN_d2c6b2_.95','PLAIN_8a5a48_.95') for x,y,a in((-36.2,14.5,0.),(-24.4,-17.,0.),(-24.6,3.4,0.),(-24.4,17.6,0.))]; [fx(b,'use',(x+1.25,y,z),pi,'shelf','Selvage',i%4) for i,(x,y) in enumerate(((-24.4,-17.),(-24.6,3.4),(-24.4,17.6)))]
    # the tailor: bolts of cloth on the wall, a long table, a machine, reels
    b.boxes([(-40.4,-9.6,z+1.7)],[(.2,7.6,3.4)],WDK); b.boxes([(-36.4,-10.4,z+.86)],[(1.3,3.6,.06)],WLT,bev=.01); b.boxes([(-36.4,-10.4+s*1.5,z+.42) for s in(1,-1)],[(1.1,.08,.84)],WDK); b.col((-36.4,-10.4,z+.45),(1.3,3.6,.9)); label(b,q,(-40.28,-9.6,z+3.15),0.,'Made to fit, while you wait',4.6,.36,WDK); fx(b,'use',(-35.2,-10.4,z),pi,'fitting')
    if q==0:
        for i in range(24): b.rods([(-40.2,-13.1+(i%12)*.62,z+.9+(i//12)*1.05)],[(-39.4,-13.1+(i%12)*.62,z+.9+(i//12)*1.05)],.15+.03*math.sin(i*2.3),CLO[(i*7)%10],14); b.boxes([(-40.0,-9.7,z+.68+i*1.05) for i in range(2)],[(.8,7.4,.04)],WLT)
        b.boxes([(-36.4,-9.6,z+.94)],[(.16,.42,.10)],W2,bev=.02); b.boxes([(-36.4,-9.44,z+1.08)],[(.10,.10,.26)],W2,bev=.02); b.boxes([(-36.4,-9.62,z+1.22)],[(.11,.44,.11)],W2,bev=.03); b.rod((-36.4,-9.80,z+.98),(-36.4,-9.80,z+1.18),.008,STL,6); b.boxes([(-36.35,-10.6,z+.895)],[(.95,1.5,.006)],CLO[2],R=[Rz(.12)]); b.sheet(np.stack([np.column_stack([np.full(9,x),np.full(9,-11.75)-.10*np.sin(np.linspace(0,pi,9)),np.linspace(z+.90,z+.25,9)]) for x in(-36.8,-35.9)]),CLO[2]); b.lathe([(.035,0),(.035,.09),(.028,.10),(0,.10)],CLO[4],10,(-36.0,-9.3,z+.89)); [b.lathe([(.03,0),(.026,.02),(.026,.08),(.03,.10),(0,.10)],HU[j],9,(-36.9,-9.2-j*.09,z+.89)) for j in range(8)]
    if q==0: [bulb(b,(x,y,z+3.8)) for x in(-22,-32) for y in(-22,-8,8,22)]; [pend(b,q,(-35.6,y,z+2.7),1.6) for y in(-3.6,-2.6,-1.6)]; npc(b,(-27.,-12.,z),1.8,'look'); npc(b,(-31.,14.6,z),-2.,'look')
@shop((29,0,8.2),30.)
def moon(b,q):
    """Second Moon: books, and glasses to look at the sky with"""
    z=Z[1]; y0,y1=-29.6,29.6; q<2 and (room(b,q,XF,40.6,y0,y1,z,HS,'PLAIN_d6cdbb_.7','MEGA_7a5a3c_.45_0_o','x',W2),front_(b,q,(XF,y1),(XF,y0),z,HS+.7,'Second Moon',(.3,.7),3.0,WDK))
    if q>1: return
    [rackS(b,q,(39.9,-27+i*4.3,z),pi,'Second Moon',i%4,4.,2.6,6,1,False,wood=True) for i in range(13)]; [rackS(b,q,(33.6,-24.+i*5.6,z),0.,'Second Moon',(i+1)%4,3.4,1.5,3,1,True,wood=True) for i in range(5)]; [show(b,q,(22.6,y,z),0.,2.6,3) for y in(-22,-15)]; fx(b,'use',(21.6,-22,z),0.,'shelf','Second Moon',4); fx(b,'use',(21.6,-15,z),0.,'shelf','Second Moon',4)
    rug(b,q,(28.4,18.,z),0.,9.,12.,'PLAIN_2c4a63_.95','PLAIN_d9d7d0_.95'); [sofa(b,q,(28.4+4.*math.cos(a),18.+4.6*math.sin(a),z),a+pi,2.2,m) for a,m in((.3,RSE),(1.6,GRV),(2.9,TEA),(4.4,OCH))]; [standlamp(b,q,(28.4+4.6*math.cos(a),18.+5.2*math.sin(a),z)) for a in(1.,3.6)]; table(b,q,(28.4,18.,z),.7,.42,WD); q==0 and b.boxes([(28.3+.2*math.cos(i*2.),18.+.2*math.sin(i*2.),z+.43+.03*i) for i in range(5)],[(.20,.28,.028)],PAL[3],R=[Rz(i*.5) for i in range(5)])
    till(b,q,(22.,1.4,z),pi); kiosk(b,q,(24.6,8.4,z),pi,'book'); fx(b,'use',(23.6,8.4,z),0.,'catalog')
    # a machine that shows how the planets of the Helion go round
    with b.at((27.4,-6.,z)):
        n=(28,12)[q]; b.lathe([(1.3,0),(1.3,.5),(1.1,.6),(0,.62)],WDK,n); b.col((0,0,.6),(2.4,2.4,1.2)); b.rod((0,0,.6),(0,0,1.5),.05,BRS,12); b.lathe([(.20*math.sin(t),1.66-.20*math.cos(t)) for t in np.linspace(0,pi,9)],'EMIT_ffe6c0_3',n,sharp=False)
        for r_,a,s_,c in((.55,.6,.055,'PLAIN_c98b3a_.4'),(.85,2.5,.08,'PLAIN_a8392e_.4'),(1.2,4.4,.10,'PLAIN_2f86a8_.3')): b.rod((0,0,1.2+.1*r_),(r_*math.cos(a),r_*math.sin(a),1.2+.1*r_),.012,BRS,6); b.rod((r_*math.cos(a),r_*math.sin(a),1.2+.1*r_),(r_*math.cos(a),r_*math.sin(a),1.6),.010,BRS,6); b.lathe([(s_*math.sin(t),1.66-s_*math.cos(t)) for t in np.linspace(0,pi,8)],c,16,(r_*math.cos(a),r_*math.sin(a),0),sharp=False); t=np.linspace(0,2*pi,33); q==0 and b.rods(np.column_stack([r_*np.cos(t),r_*np.sin(t),np.full(33,1.18+.1*r_)])[:-1],np.column_stack([r_*np.cos(t),r_*np.sin(t),np.full(33,1.18+.1*r_)])[1:],.007,BRS,4)
    # the wall of books goes on up to the ceiling, with a gallery rail and two ladders that roll on it
    if q<2:
        for i in range(13): y=-27+i*4.3; b.boxes([(40.36,y,z+3.36)],[(.44,4.,.04)],WD); b.boxes([(40.36,y,z+3.78)],[(.44,4.,.04)],WD); [b.boxes([(40.36,y+e*2.02,z+3.36)],[(.44,.05,.88)],WD) for e in(1,-1)]
        b.rod((39.72,-29.,z+3.0),(39.72,29.,z+3.0),.022,BRS,8); q==0 and b.rods([(39.72,y,z+3.) for y in np.arange(-28,29,4.3)],[(40.1,y,z+3.) for y in np.arange(-28,29,4.3)],.012,BRS,6)
        for y in(-12.6,11.):
            b.rods([(39.74,y+e*.22,z+3.05) for e in(1,-1)],[(39.05,y+e*.22,z+.08) for e in(1,-1)],.022,WD,8); q==0 and b.rods([(39.74-.69*t_,y-.22,z+3.05-2.97*t_) for t_ in np.linspace(.08,.94,9)],[(39.74-.69*t_,y+.22,z+3.05-2.97*t_) for t_ in np.linspace(.08,.94,9)],.016,WLT,6); q==0 and b.lathe([(0,0),(.05,.0),(.05,.03),(0,.03)],DK,10,(39.05,y,z+.05),R=Rx(pi/2)); b.col((39.3,y,z+1.),(.5,.6,2.))
    if q==0:
        for i in range(13):
            with b.at((40.36,-27+i*4.3,z+3.0),Rz(pi/2)): goods(b,q,-1.95,1.95,-.16,.39,.34,.30,1)
    # shelves in bows: three round rooms made of books, a carpet and a lamp in each
    for j,(cx,cy,c0,a_,cr) in enumerate(((29.6,-21.6,0,.7,CLO[1]),(28.8,-1.4,2,2.5,CLO[3]),(30.4,8.6,1,-.6,CLO[6]))):
        if j==1: continue
        for i in range(8):
            t=a_+(i+.5)*.52+(.0 if i<4 else .9); R_=3.05; b_=t; rack(b,q,(cx+R_*math.cos(t),cy+R_*math.sin(t),z),t+pi,1.42,2.1,5,1,False,wood=True); shelf(b,q,(cx+(R_-.9)*math.cos(t),cy+(R_-.9)*math.sin(t),z),t,'Second Moon',(i+j)%4) if i%3==1 else None; b.boxes([(cx+(R_+.24)*math.cos(t),cy+(R_+.24)*math.sin(t),z+1.05)],[(.05,1.52,2.1)],(TEA,OCH,RSE)[j],R=[Rz(t)])
        q<2 and b.lathe([(2.45,.014),(0,.014)],cr,(40,14)[q],(cx,cy,z),flip=True); hoop(b,q,cx,cy,z+3.3,1.5,HS+z,.08); [sofa(b,q,(cx+1.1*math.cos(t),cy+1.1*math.sin(t),z),t+pi,1.1,(OCH,GRV,TEA)[j]) for t in(a_+1.,a_+3.)]
    # seats in the glass, one deep box each, with a cushion
    for i in range(6):
        y=-27.4+i*3.3+(20.6 if i>2 else 0)
        if q<2: b.boxes([(18.55,y,z+.21)],[(1.0,2.6,.42)],WDK,bev=.02); b.boxes([(18.55,y,z+.46)],[(.94,2.5,.10)],(RSE,OCH,TEA)[i%3],bev=.04); b.boxes([(18.55,y+s_*1.34,z+1.1) for s_ in(1,-1)],[(1.0,.08,2.2)],WDK); b.boxes([(18.55,y,z+2.22)],[(1.0,2.76,.08)],WDK); [fx(b,'seat',(18.6,y+s_*.6,z+.51),0.) for s_ in(1,-1)]; b.col((18.55,y,z+.25),(1.,2.7,.5))
        if q==0: b.boxes([(18.35,y+s_*1.05,z+.68) for s_ in(1,-1)],[(.42,.14,.36)],(TEA,RSE,LIN)[i%3],R=[Rx(-s_*.3) for s_ in(1,-1)],bev=.05); b.boxes([(18.5,y,z+2.17)],[(.6,.05,.02)],WHT)
    # tables with what everybody is reading
    for i,(x,y) in enumerate(((22.8,-8.4),(22.8,8.4),(25.4,25.4))):
        b.lathe([(.95,.70),(.98,.74),(.95,.78),(0,.78)],WLT,(28,10)[q],(x,y,z)); b.lathe([(.4,0),(.4,.04),(.08,.12),(.08,.70)],WDK,(18,6)[q],(x,y,z)); b.col((x,y,z+.4),(1.7,1.7,.8)); fx(b,'use',(x-1.3,y,z),0.,'shelf','Second Moon',i)
        if q==0:
            r_=np.random.default_rng(i+40)
            for j in range(11): t=j*2*pi/8 if j<8 else j*2.1; R_=.68 if j<8 else .26; n_=int(r_.integers(3,9)); c_=HU[int(r_.integers(8))]; b.boxes([(x+R_*math.cos(t),y+R_*math.sin(t),z+.79+(k+.5)*.028) for k in range(n_)],[(.17,.24,.026)],c_,R=[Rz(t+r_.normal()*.12) for _ in range(n_)]); b.boxes([(x+R_*math.cos(t),y+R_*math.sin(t),z+.79+(k+.5)*.028) for k in range(n_)],[(.174,.235,.018)],'PLAIN_efe8d8_.9',R=[Rz(t) for _ in range(n_)])
    # and the books that got away: a flock of them under the ceiling, wings half open, from the door to the round rooms
    if q<2:
        r_=np.random.default_rng(77); N_=(64,24)[q]
        for i in range(N_):
            t=i/N_; x=20.5+15*t+1.6*math.sin(t*9.)+r_.normal()*.8; y=-9+34*(t-.5)*1.15+4*math.sin(t*6.)+r_.normal()*1.0; h_=z+3.15+.55*math.sin(t*11.)+r_.normal()*.12; h_=min(h_,z+4.1); w_=.35+.35*abs(math.sin(i*1.7)); hd=1.1+.5*math.sin(t*8)+r_.normal()*.2; s_=.8+.5*r_.random()
            with b.at((x,y,h_),Rz(hd)@Ry(r_.normal()*.12)):
                for e in(1,-1):
                    u=np.linspace(0,1,4); prof=np.column_stack([np.zeros(4),e*u*.23*s_,np.sin(u*1.6)*.23*s_*w_]); P=np.stack([prof+A(-.15*s_,0,0),prof+A(.15*s_,0,0)],1); b.sheet(P,'PLAIN_f4efe2_.9',None,True,flip=e<0); b.sheet(P-A(0,0,.012),HU[i%8] if i%3 else WLT,None,True,flip=e>0)
            q==0 and b.rod((x,y,h_),(x,y,z+HS),.0025,STL,3)
    [bulb(b,(x,y,z+3.8)) for x in(23,34) for y in(-22,-7,8,22)]; npc(b,(37.,-9.,z),0.,'look'); npc(b,(36.4,4.,z),0.4,'look')
@shop((0,-39.4,8.2),42.)
def nook(b,q):
    """Nook & Span: rooms that are for sale by the piece"""
    z=Z[1]; q<2 and (room(b,q,-40.6,40.6,-49.0,-30.2,z,HS,LIN,'MEGA_b8a184_.5_0_o','Y'),front_(b,q,(40.6,-30.1),(-40.6,-30.1),z,HS+.7,'Nook & Span',(.35,.65),3.,'PLAIN_5a4a3a_.6'))
    if q>1: return
    for i in range(6): # partitions between the show rooms
        x=-27.+i*11.; i<6 and (b.boxes([(x,-44.4,z+1.4)],[(.16,8.8,2.8)],(TEA,OCH,GRV,RSE,LIN,WLT)[i]),b.col((x,-44.4,z+1.4),(.2,8.8,2.8)))
    c=[-34.,-21.5,-10.5,.5,11.5,22.5,34.]
    rug(b,q,(c[0],-44,z),0.,6.,4.4,CLO[0],CLO[4]); sofa(b,q,(c[0],-47.6,z),pi/2,3.); sofa(b,q,(c[0]-3.6,-44.4,z),0.,1.5,OCH); table(b,q,(c[0],-44.8,z),.6,.38,WD); standlamp(b,q,(c[0]+2.6,-47.8,z)); rack(b,q,(c[0]+4.8,-45,z),pi,2.4,1.8,4,1,False,wood=True)
    bed_(b,q,(c[1],-46.6,z),pi/2,1.7,3); standlamp(b,q,(c[1]+1.9,-48.2,z),OCH); rug(b,q,(c[1],-43.6,z),0.,3.4,2.2,CLO[1]); rail_(b,q,(c[1]-3.9,-45.4,z),0.,2.2); chair(b,q,(c[1]+3.4,-43.8,z),2.4,WD,RSE)
    b.boxes([(c[2],-45.,z+.73)],[(1.1,3.2,.05)],WLT); b.boxes([(c[2],-45+s*1.3,z+.36) for s in(1,-1)],[(.8,.10,.7)],WD); b.col((c[2],-45,z+.4),(1.1,3.2,.8)); [chair(b,q,(c[2]+s*.95,-45+(i-1)*1.,z),pi if s>0 else 0.,WD,(TEA,OCH,GRV)[i]) for s in(1,-1) for i in range(3)]; [pend(b,q,(c[2],-46+i,z+1.75),2.6) for i in range(3)]
    work(b,q,(c[3],-46.6,z),0.,TEA,3); rack(b,q,(c[3]-3.,-48.5,z),pi/2,3.,2.3,5,1,False,wood=True); standlamp(b,q,(c[3]+3.,-47.6,z)); sofa(b,q,(c[3]+3.2,-43.4,z),pi,1.5,GRV)
    bed_(b,q,(c[4]-2.4,-46.8,z),pi/2,1.0,5); bed_(b,q,(c[4]+2.4,-46.8,z),pi/2,1.0,7); rug(b,q,(c[4],-44,z),0.,2.4,3.4,CLO[5],CLO[4]); q==0 and [b.boxes([(c[4]-.6+i*.28,-43.2+.3*math.sin(i*2.),z+.10)],[(.18,.18,.18)],HU[i%8],R=[Rz(i*1.)],bev=.01) for i in range(6)]
    [sofa(b,q,(c[5]+dx,-46.+dy,z),a,2.2,m) for dx,dy,a,m in((-3,-1,0.,RSE),(3,-1,pi,TEA))]; table(b,q,(c[5],-47,z),.5,.4,WD); [palms(b,q,(c[5]+s*3.6,-42.,z),.5,.5,3,.5) for s in(1,-1)]
    if q==0: # a wall of chairs
        k_=len(FX.get('seat',[])); kc=len(b.cols); b.boxes([(c[6]-.4,-48.7,z+2.1)],[(11.6,.2,4.2)],'PLAIN_c98b3a_.8'); [chair(b,q,(c[6]-5+i*1.45,-48.0,z+.7+j*1.35),pi/2,(WD,STL,WLT)[(i+j)%3],(TEA,OCH,GRV,RSE,LIN)[(i*2+j)%5]) for i in range(8) for j in range(3)]; b.boxes([(c[6]-5+i*1.45,-48.35,z+.68+j*1.35) for i in range(8) for j in range(3)],[(.7,.7,.04)],W2); del FX['seat'][k_:]; del b.cols[kc:]
        r=np.random.default_rng(2); [pend(b,q,(x,-34.4+r.uniform(-1.6,1.6),z+3.0+r.uniform(-.4,.5)),1.5,(COP,BRS,ACR,TEA)[i%4]) for i,x in enumerate(np.arange(-34,35,3.4))]; [bulb(b,(x,-38,z+3.8)) for x in(-34,-20,-6,8,22,34)]
    b.col((c[6]-.4,-48.2,z+1.),(11.6,.9,2.)) if q==0 else None
    # every room its own walls, floor, beam with a name, window or pictures, plants
    E=[-40.6,-27.,-16.,-5.,6.,17.,28.,40.6]; WC=['PLAIN_2f4a52_.8','PLAIN_c9b8a0_.8','PLAIN_8a4a3a_.8','PLAIN_dfe0da_.8','PLAIN_d9a86a_.8','PLAIN_4b5a4a_.8',None]; FC=['MEGA_7a5a3c_.45_0_o','MEGA_c39a6a_.5_0_o','MEGA_4a3a2e_.4_0_o','MEGA_b9b5ac_.3_0_z','MEGA_c39a6a_.5_0_o','MEGA_8a6846_.5_0_o','MEGA_9a9a94_.4_0_z']; NM=['A room for Sundays','A room to sleep late in','A table for whoever comes','A room to finish things in','A room for two small people','A room for rain','Sit down. Any of them.']
    for i in range(7):
        x0,x1=E[i]+.09,E[i+1]-.09; w=x1-x0; b.poly([(x0,-48.98,z+.012),(x1,-48.98,z+.012),(x1,-40.0,z+.012),(x0,-40.0,z+.012)],FC[i]); WC[i] and b.boxes([((x0+x1)/2,-48.93,z+1.5)],[(w,.10,3.)],WC[i])
        b.boxes([((x0+x1)/2,-40.02,z+3.0)],[(w,.16,.44)],WDK); label(b,q,((x0+x1)/2,-39.93,z+3.0),pi/2,NM[i],min(w-1.,5.4),.32,WDK); b.boxes([(x0+.08,-40.02,z+1.5),(x1-.08,-40.02,z+1.5)],[(.14,.14,3.)],WDK); b.col((x0+.08,-40.02,z+1.5),(.16,.16,3.)); b.col((x1-.08,-40.02,z+1.5),(.16,.16,3.)); slats(b,q,x0+.2,x1-.2,-48.8,-40.3,z+3.14,WLT if i%2 else WDK,'y',.62,.16)
        if i<6 and q==0: b.boxes([((x0+x1)/2,-48.86,z+.07)],[(w,.03,.14)],LIN)
    for i,(x,h_,w_,k_) in enumerate(((-35.6,1.75,1.5,1),(-32.4,1.75,.8,3),(-23.4,1.9,1.1,0),(-20.2,1.75,.7,2),(-12.4,1.8,1.2,5),(-9.2,1.8,1.2,6),(9.4,1.9,1.,7),(13.6,1.7,.7,4))): frame_(b,q,(x,-48.86,z+h_),pi/2,w_,w_*.78 if i%2 else w_*1.1,k_)
    for x,w_ in((.6,3.),(22.5,4.2)): # windows with an evening of their own
        b.boxes([(x,-48.85,z+1.75)],[(w_,.05,1.5)],'EMIT_bcd6e6_1.1'); b.boxes([(x,-48.80,z+1.),(x,-48.80,z+2.5),(x,-48.80,z+1.75)],[(w_+.1,.08,.08)]*3,LIN); b.boxes([(x+e*w_/2,-48.80,z+1.75) for e in(1,0,-1)],[(.08,.08,1.6)]*3,LIN)
        for e in(1,-1): u=np.linspace(0,1,(26,6)[q]); X_=x+e*(w_/2-.1+u*.75); Y_=-48.70+.05*np.sin(u*34); [b.sheet(np.stack([np.column_stack([X_,Y_,np.full(len(u),z+.05)]),np.column_stack([X_,Y_,np.full(len(u),z+2.75)])]),RSE if x>9 else LIN,None,True,flip=f) for f in(True,False)]; b.rod((x-w_/2-.8,-48.70,z+2.78),(x+w_/2+.8,-48.70,z+2.78),.018,BRS,8)
    [pot(b,q,(x,y,z),k,s_,j,j) for j,(x,y,k,s_) in enumerate(((-39.6,-41.6,'palm',1.6),(-28.2,-48.2,'fern',1.1),(-26.2,-41.2,'bigleaf',1.),(-15.2,-48.1,'banana',1.2),(-6.,-41.,'fig',1.5),(-4.2,-41.4,'agave',1.),(5.2,-48.1,'palm',1.2),(6.8,-41.2,'brom',.9),(16.2,-48.,'bigleaf',.9),(18.,-48.1,'fern',1.3),(27.,-48.1,'banana',1.4),(29.,-41.,'palm',1.7)))]
    # in the way between: a wood of lamps, carpets on a pile and on rolls, a bath, a garden table under a leaf roof
    if q==0:
        r_=np.random.default_rng(8)
        for i in range(34):
            x,y=-3.6+7.2*((i*.618)%1),-39.2+4.*((i*.377)%1); h_=z+2.35+1.3*r_.random(); k_=i%4; m_=(COP,BRS,ACR,TEA,OCH,RSE,LIN)[i%7]
            if k_==0: pend(b,q,(x,y,h_),z+HS-h_,m_)
            elif k_==1: b.lathe([(.16*math.sin(t_),-.16*math.cos(t_)) for t_ in np.linspace(.0,pi,10)],'EMIT_ffe3bd_1.6',16,(x,y,h_),sharp=False); b.rod((x,y,h_+.15),(x,y,z+HS),.005,DK,4)
            elif k_==2: b.lathe([(.05,.22),(.20,.10),(.24,-.02),(.23,-.02),(.19,.09),(.04,.20)],m_,20,(x,y,h_)); b.lathe([(.06,-.02),(.05,.05),(0,.08)],WRM,10,(x,y,h_),flip=True); b.rod((x,y,h_+.2),(x,y,z+HS),.005,DK,4)
            else: [b.lathe([(.22-.03*j,.0),(.24-.03*j,.03),(.22-.03*j,.06)],WLT,18,(x,y,h_-.14+j*.075)) for j in range(5)]; b.lathe([(.05,-.08),(.06,0),(0,.08)],WRM,10,(x,y,h_)); b.rod((x,y,h_+.2),(x,y,z+HS),.005,DK,4)
        for i in range(9): b.boxes([(-16.,-37.2,z+.03+i*.028)],[(3.2,2.2,.026)],CLO[(i*3+1)%10],R=[Rz(.04*math.sin(i*3.))])
        b.rods([(14.4+(i%5)*.42,-37.9,z+.22+(i//5)*.36) for i in range(9)],[(14.4+(i%5)*.42,-35.5,z+.22+(i//5)*.36) for i in range(9)],.19,CLO[4],16); b.rods([(14.4+(i%5)*.42,-37.95,z+.22+(i//5)*.36) for i in range(9)],[(14.4+(i%5)*.42,-35.45,z+.22+(i//5)*.36) for i in range(9)],.10,CLO[1],12)
    b.col((-16,-37.2,z+.14),(3.2,2.2,.28)); b.col((15.2,-36.7,z+.4),(2.2,2.5,.8)); rug(b,q,(0,-37.2,z),0.,7.6,4.6,CLO[3],CLO[4])
    with b.at((31.,-36.4,z)): t_=np.linspace(0,2*pi,(33,9)[q]); [b.sheet(np.stack([np.column_stack([(.86*s_+o_)*np.cos(t_),(.42*s_+o_)*np.sin(t_),np.full(len(t_),h_)]) for s_,o_,h_ in pr],1),CER,None,True,flip=f) for pr,f in((((.62,0,.10),(.80,0,.22),(.95,0,.42),(1.,.03,.60),(1.,.05,.62)),False),(((0.,0,.18),(.60,0,.18),(.78,0,.28),(.92,0,.44),(.97,.0,.61),(1.,.05,.62)),True))]; b.boxes([(sx*.5,sy*.22,.06) for sx in(1,-1) for sy in(1,-1)],[(.05,.05,.14)],BRS); b.col((0,0,.32),(1.8,.95,.64)); b.rods([(1.05,0,0)],[(1.05,0,.95)],.022,BRS,8); b.rods([(1.05,0,.95)],[(.72,0,.92)],.020,BRS,8)
    with b.at((-32.,-36.6,z)): b.boxes([(sx*1.8,sy*1.3,1.25) for sx in(1,-1) for sy in(1,-1)],[(.10,.10,2.5)],WLT); [b.col((sx*1.8,sy*1.3,1.25),(.12,.12,2.5)) for sx in(1,-1) for sy in(1,-1)]; b.boxes([(0,sy*1.3,2.5) for sy in(1,-1)],[(4.,.10,.14)],WLT); b.boxes([(-1.8+i*.4,0,2.62) for i in range(10)],[(.05,3.,.12)],WLT); dine(b,q,(0,0,0),.4,4,.55,OCH); q<2 and [liana(b,q,(-1.9+i*.55,-1.5,2.68),(-1.7+i*.5,1.5,2.68),-.05,i,d=44) for i in range(8)]; [liana(b,q,(sx*1.8,1.36,2.5),(sx*1.8,1.4,.4),0,20+sx,d=40) for sx in(1,-1)]
    [show(b,q,(x,-33.6 if abs(x)<10 else -37.,z),pi/2,3.,2) for x in(-24,-8,8,24)]; [fx(b,'use',(x,(-33.6 if abs(x)<10 else -37.)+1.,z),-pi/2,'shelf','Nook & Span',i) for i,x in enumerate((-24,-8,8,24))]; till(b,q,(33.6,-33.8,z),pi/2) if False else till(b,q,(0,-33.8,z),pi/2)
@shop((-29,0,14.),30.)
def torque(b,q):
    """Torque & Twine: they mend it, or they tell you why not"""
    z=Z[2]; y0,y1=-29.6,29.6; q<2 and (room(b,q,W0,W1,y0,y1,z,HS,CC,'MEGA_6f7375_.6_0_c','X','PLAIN_3a4046_.6'),front_(b,q,(W1,y0),(W1,y1),z,HS+.7,'Torque & Twine',(.5,),3.6,'PLAIN_8a3f22_.6'))
    if q>1: return
    [bench_(b,q,(-39.7,-26+i*4.6,z),0.,4.2,i) for i in range(6)]; [bench_(b,q,(-31.,-24+i*8.,z),pi,3.2,i+6) for i in range(3)]; [npc(b,(-38.4,-26+i*4.6,z),pi,'fix') for i in(0,2,3,5)]; desk(b,q,(-22.2,0,z),0.,8.,OCH,STL); [npc(b,(-23.4,y,z),0.,'till') for y in(-2,2)]; fx(b,'use',(-21.4,-1.6,z),pi,'till','Torque & Twine'); fx(b,'use',(-21.4,2.,z),pi,'mend')
    [rackS(b,q,(-39.9,6+i*4.8,z),0.,'Torque & Twine',i%5,4.4,2.3,5,0,False) for i in range(5)]; [rackS(b,q,(-33.4,8+i*6.4,z),0.,'Torque & Twine',(i+2)%5,4.4,1.7,4,0) for i in range(3)]
    # a jet of a ship on a stand, and a robot with its lid open
    n=(40,16)[q]
    with b.at((-24.6,17.,z)):
        b.lathe([(1.5,0),(1.5,.3),(1.3,.4),(0,.4)],DK,n); b.lathe([(.30,1.1),(.55,1.15),(.62,1.5),(.40,1.95),(.36,2.05),(.55,2.5),(.95,3.0),(1.18,3.5),(1.22,3.7),(1.17,3.7),(.90,3.05),(.5,2.5),(.0,2.1)][::-1],COP,n,flip=False); [b.lathe([(r_,h),(r_+.03,h+.03),(r_,h+.06)],STL,n) for r_,h in((.60,2.55),(.82,2.8),(1.02,3.1),(1.16,3.45))]; t=np.arange(6)*pi/3; b.rods([(1.1*math.cos(u),1.1*math.sin(u),.4) for u in t],[(.5*math.cos(u),.5*math.sin(u),1.2) for u in t],.035,STL,8); q==0 and [b.rods([(.6*math.cos(u),.6*math.sin(u),1.3)],[(.38*math.cos(u+.5),.38*math.sin(u+.5),2.),],.025,BRS,6) for u in np.arange(14)*2*pi/14]; b.col((0,0,1.6),(2.4,2.4,3.2))
    [arm(b,q,(-25.4+i*1.9,-16.+i*1.1,z),i*1.3,.7,'show',((.3,1.3,.7),(.6,.9,1.1),(-.2,1.6,.4))[i]) for i in range(3)]; b.col((-23.5,-15,z+.8),(4.6,3.,1.6)); rug(b,q,(-23.6,-15.,z),0.,6.,4.6,'PLAIN_24282b_.8','PLAIN_d8a531_.7'); crates(b,q,(-20.2,26.6,z),.3,3,4); crates(b,q,(-21.6,27.4,z),1.1,2,9)
    # rails under the ceiling, on them what waits its turn: small flyers, a bicycle, a cello, a chair, a pair of wings from a kite
    b.rods([(x,-28.,z+4.0) for x in(-20.4,-27.6)],[(x,28.,z+4.0) for x in(-20.4,-27.6)],.045,'PLAIN_d8a531_.6',8); q==0 and b.rods([(x,y,z+4.) for x in(-20.4,-27.6) for y in np.arange(-26,27,6.5)],[(x,y,z+HS) for x in(-20.4,-27.6) for y in np.arange(-26,27,6.5)],.014,STL,5)
    def cycle(p,a,c):
        with b.at(p,Rz(a)):
            for x in(-.52,.52): b.lathe([(.32,-.015),(.345,0),(.32,.015),(.315,0),(.32,-.015)],DK,(28,9)[q],(x,0,0),R=Rx(pi/2)); q==0 and b.rods([(x,0,0)]*12,[(x+.32*math.cos(t),0,.32*math.sin(t)) for t in np.arange(12)*pi/6],.0025,STL,3)
            F=[((-.52,0,0),(-.12,0,-.02)),((-.12,0,-.02),(-.26,0,.50)),((-.52,0,0),(-.24,0,.42)),((-.24,0,.42),(.32,0,.48)),((-.12,0,-.02),(.34,0,.40)),((.52,0,0),(.32,0,.62))]; b.rods([f[0] for f in F],[f[1] for f in F],.016,c,7); b.boxes([(-.28,0,.55)],[(.24,.12,.05)],DK,bev=.02); b.rods([(.30,-.22,.64)],[(.30,.22,.64)],.012,DK,6); b.lathe([(.09,-.004),(.09,.004)],STL,16,(-.12,0,-.02),R=Rx(pi/2))
    for i,(x,y) in enumerate(((-20.4,-23.),(-20.4,-9.6),(-27.6,-19.),(-20.4,10.),(-27.6,4.),(-27.6,25.))): cycle((x,y,z+2.9),1.4+.3*i,HU[(i*3)%8]); q==0 and b.rods([(x,y-.0,z+3.4)],[(x,y,z+4.)],.006,STL,4)
    if q==0:
        for i,(x,y) in enumerate(((-20.4,-16.4),(-27.6,-9.),(-20.4,22.6),(-27.6,14.))): b.boxes([(x,y,z+3.1)],[(.46,.26,.13)],ACR,bev=.05); b.rods([(x,y,z+3.1)]*4,[(x+sx*.42,y+sy*.42,z+3.13) for sx in(1,-1) for sy in(1,-1)],.018,DK,6); [b.lathe([(.23,0),(.25,0),(.25,.07),(.23,.07),(.23,0)],HU[(i*2+3)%8],18,(x+sx*.42,y+sy*.42,z+3.1)) for sx in(1,-1) for sy in(1,-1)]; b.rod((x,y,z+3.15),(x,y,z+4.),.005,STL,4)
        # the floor says where to stand and where not
        for x0_,x1_,y0_,y1_ in((-27.,-18.4,-19.6,-9.8),(-28.4,-20.6,12.4,21.4)):
            for k in range(int((y1_-y0_)/.6)): b.boxes([(x_,y0_+.3+k*.6,z+.012) for x_ in(x0_,x1_)],[(.12,.42,.006)],'PLAIN_d8a531_.7' if k%2==0 else DK)
            for k in range(int((x1_-x0_)/.6)): b.boxes([(x0_+.3+k*.6,y_,z+.012) for y_ in(y0_,y1_)],[(.42,.12,.006)],'PLAIN_d8a531_.7' if k%2==0 else DK)
    # the clock of the house: the works stand open, two metres across, and all wheels turn into one another
    with b.at((W0+.35,14.6,z+2.6),Ry(pi/2)):
        def wheel(cx,cy,r_,n_,zz,m_,w_=.07):
            t=np.linspace(0,2*pi,n_*4+1); R_=r_*(1+.0*t)+(.035*np.where((np.arange(n_*4+1)%4)<2,1,-1)); O_=np.column_stack([cx+R_*np.cos(t),cy+R_*np.sin(t)]); I_=np.column_stack([cx+(r_-.12)*np.cos(t),cy+(r_-.12)*np.sin(t)]); b.sheet(np.stack([np.column_stack([I_,np.full(len(t),zz+w_)]),np.column_stack([O_,np.full(len(t),zz+w_)])],1),m_,None,False,to=(cx,cy,9)); b.sheet(np.stack([np.column_stack([O_,np.full(len(t),zz)]),np.column_stack([O_,np.full(len(t),zz+w_)])],1),m_,None,False,away=(cx,cy,zz)); b.rods([(cx,cy,zz+w_/2)]*5,[(cx+(r_-.1)*math.cos(a_),cy+(r_-.1)*math.sin(a_),zz+w_/2) for a_ in np.arange(5)*2*pi/5+r_],.03,m_,6); b.lathe([(.09,zz-.02),(.09,zz+w_+.04),(0,zz+w_+.06)],BRS,14,(cx,cy,0))
        if q==0: [wheel(*w_) for w_ in((0,0,1.05,48,.10,BRS),(1.33,.35,.36,16,.10,COP),(1.72,-.35,.44,20,.10,BRS),(-1.05,.98,.40,18,.10,COP),(-1.6,.40,.40,18,.10,BRS),(-.62,-1.18,.30,14,.10,STL))]; [b.boxes([(1.28*math.cos(a_),1.28*math.sin(a_),.05)],[(.16,.05 if k%3 else .10,.03)],LIN,R=[Rz(a_)]) for k,a_ in enumerate(np.arange(12)*pi/6)]; b.boxes([(-.36,.18,.24)],[(.86,.07,.02)],DK,R=[Rz(-.46)]); b.boxes([(.42,.42,.27)],[(1.2,.045,.02)],RSE,R=[Rz(.78)])
        else: b.lathe([(1.1,.1),(.9,.1)],BRS,14)
    [rackS(b,q,(-24.4+i*.0,-27.6+i*0.,z),pi/2,'Torque & Twine',4,5.,1.7,4,0) for i in(0,)]; [sofa(b,q,(-19.,y,z),pi,2.2,GRV) for y in(6.4,24.6)]; [pot(b,q,(x,y,z),k,s_,i,i) for i,(x,y,k,s_) in enumerate(((-18.4,-6.4,'agave',1.2),(-18.4,8.6,'cactus',1.6),(-18.4,-21.6,'fig',1.7),(-34.6,29.,'palm',1.6)))]
    # the open table: whoever wants to mend a thing with their own hands sits down here, under lamps on long arms, and somebody comes over
    for j,(cx,cy) in enumerate(((-27.6,-24.6),(-27.4,-3.2),(-28.6,24.9))):
        with b.at((cx,cy,z),Rz(pi/2 if j!=1 else 0)):
            L_=5.6; b.boxes([(0,0,.76)],[(1.5,L_,.07)],WD,bev=.015); b.boxes([(0,0,.80)],[(1.1,L_-.5,.012)],'PLAIN_2f6a55_.85'); b.rods([(sx*.62,sy*(L_/2-.3),0) for sx in(1,-1) for sy in(1,-1)],[(sx*.55,sy*(L_/2-.3),.73) for sx in(1,-1) for sy in(1,-1)],.035,'PLAIN_8a3f22_.6',10); b.col((0,0,.4),(1.5,L_,.80))
            for k in range(4):
                for sx in(1,-1): stool(b,q,(sx*1.12,-2.1+k*1.4,0),HU[(k+j*2+(sx>0))%8]); fx(b,'seat',(sx*1.12,-2.1+k*1.4,.50),pi if sx>0 else 0.)
            if q==0:
                r_=np.random.default_rng(31+j)
                for k in range(4):
                    y=-2.1+k*1.4; b.lathe([(.07,0),(.07,.02),(.02,.03),(0,.03)],DK,14,(0,y+.55,.806)); b.rod((0,y+.55,.82),(-.12,y+.42,1.34),.012,BRS,8); b.rod((-.12,y+.42,1.34),(.14,y+.12,1.52),.010,BRS,8); b.lathe([(.02,.05),(.10,-.03),(.095,-.03),(.015,.04)],HU[(k*3+j)%8],16,(.14,y+.10,1.50)); b.lathe([(.05,0),(0,-.012)],'EMIT_ffe2b8_3.5',12,(.14,y+.10,1.475))
                    jobs(b,(k+j*3)%6,(.10,y-.05,.81),r_)
                    b.boxes([(-.42,y-.15+i_*.075,.822) for i_ in range(5)],[(.20,.018,.018)],[STL,OCH,COP][k%3],bev=.004); b.boxes([(-.48,y+.38,.85)],[(.30,.22,.09)],['PLAIN_b8452f_.5',OCH,TEA][k%3],bev=.012)
                b.rods([(0,s_*(L_/2-.2),.8) for s_ in(1,-1)],[(0,s_*(L_/2-.2),2.5) for s_ in(1,-1)],.02,DK,8); b.boxes([(0,0,2.5)],[(.10,L_-.3,.06)],DK); b.boxes([(0,0,2.462)],[(.06,L_-.5,.016)],WHT)
    # printers in glass cases: spare parts that nobody makes any more
    for i in range(5):
        with b.at((-35.4,-26.+i*2.05,z),Rz(0.)):
            b.boxes([(0,0,.45)],[(.95,.95,.90)],'PLAIN_3a4046_.6',bev=.015); b.boxes([(0,0,1.98)],[(.95,.95,.10)],'PLAIN_3a4046_.6',bev=.015); b.boxes([(sx*.45,sy*.45,1.42) for sx in(1,-1) for sy in(1,-1)],[(.05,.05,1.04)],'PLAIN_3a4046_.6'); b.boxes([(.45,0,1.42),(-.45,0,1.42)],[(.012,.86,1.02)],GL); b.boxes([(0,.45,1.42),(0,-.45,1.42)],[(.86,.012,1.02)],GL); b.col((0,0,1.),(.95,.95,2.))
            if q==0: b.boxes([(0,0,.93)],[(.70,.70,.03)],STL); b.rods([(sx*.36,sy*.36,.94) for sx in(1,-1) for sy in(1,-1)],[(sx*.36,sy*.36,1.92) for sx in(1,-1) for sy in(1,-1)],.012,STL,8); b.boxes([(0,0,1.36+.06*i)],[(.80,.05,.05)],OCH); b.boxes([(.06*(i-2),0,1.30+.06*i)],[(.09,.10,.13)],DK,bev=.01); t_=np.linspace(0,1,7); b.lathe([(.10+.07*math.sin(6*t+i),.945+t*(.24+.05*i)) for t in t_]+[(0,.945+.24+.05*i)],HU[(i*3+1)%8],20); fx(b,'scr',(.482,0,.62),0.,'work',.44,.22,i)
    # what is done waits on the wall by the door, with a paper label each
    with b.at((-18.75,-14.6,z),Rz(pi)):
        b.boxes([(-.3,0,h_) for h_ in(.42,.98,1.54,2.10)],[(.5,7.2,.04)],WLT); b.boxes([(-.3,y_,1.25) for y_ in np.linspace(-3.6,3.6,5)],[(.5,.045,2.5)],'PLAIN_8a3f22_.6'); b.col((-.3,0,1.25),(.5,7.2,2.5))
        if q==0:
            r_=np.random.default_rng(8)
            for h_ in(.44,1.00,1.56):
                for k in range(8): jobs(b,int(r_.integers(6)),(-.32,-3.15+k*.9,h_),r_); b.boxes([(-.07,-3.15+k*.9+.14,h_+.03)],[(.004,.10,.06)],CER)
    [sofa(b,q,(-21.6,y_,z),0.,2.4,(TEA,OCH)[k_],True) for k_,y_ in enumerate((6.4,24.6))]; [table(b,q,(-20.3,y_,z),.36,.42,WD) for y_ in(6.4,24.6)]
    [bulb(b,(x,y,z+3.8)) for x in(-22,-35) for y in(-22,-8,8,22)]
def jobs(b,k,p,r):
    """small things that are broken, or were"""
    c=HU[int(r.integers(8))]
    with b.at(p,Rz(float(r.uniform(-.7,.7)))):
        if k==0: b.boxes([(0,0,.09)],[(.13,.26,.18)],WD,bev=.02); b.lathe([(.07,0),(.07,.012),(.05,.012),(0,.004)],BRS,18,(.066,.055,.09),Ry(pi/2)); b.boxes([(.068,-.07,.11)],[(.006,.08,.05)],'EMIT_ffd9a0_1.2'); b.rod((-.02,.10,.18),(-.02,.18,.42),.0025,STL,4) # a wireless
        elif k==1: b.lathe([(.075,0),(.095,.02),(.10,.08),(.07,.14),(.03,.155),(.015,.165),(.018,.18),(0,.186)],c,20); b.rod((.09,0,.07),(.17,0,.13),.016,c,8,r2=.009); t_=np.linspace(-.2,1,9); b.rods([(-.08-.05*math.sin(pi*t_[i]),0,.04+.10*t_[i]) for i in range(8)],[(-.08-.05*math.sin(pi*t_[i+1]),0,.04+.10*t_[i+1]) for i in range(8)],.007,DK,6) # a kettle
        elif k==2: b.lathe([(.075,-.03),(.09,-.03),(.09,.03),(.075,.03)],BRS,24,(0,0,.10),Rz(0)@Ry(pi/2)); b.lathe([(.082,0),(0,0)],CER,24,(.022,0,.10),Ry(pi/2)); b.boxes([(.026,.018,.10)],[(.004,.045,.006)],DK); b.boxes([(.026,0,.125)],[(.004,.006,.055)],DK); b.boxes([(0,s_*.05,.012) for s_ in(1,-1)],[(.05,.02,.024)],BRS) # a clock
        elif k==3: b.boxes([(0,0,.05)],[(.18,.26,.10)],c,bev=.015); b.boxes([(-.09,0,.19)],[(.012,.26,.18)],c,bev=.004); b.lathe([(.025,-.07),(.025,.07)],BRS,14,(.01,0,.108),Rx(pi/2)); b.boxes([(.045,0,.106)],[(.05,.15,.006)],STL) # a music box, open
        elif k==4: b.lathe([(.02,0),(.10,.02),(.11,.05),(.0,.055)],DK,20); b.rod((0,0,.05),(.02,0,.30),.010,DK,8); b.lathe([(.13,-.02),(.135,0),(.13,.02),(.12,0),(.13,-.02)],DK,20,(.03,0,.40),Ry(pi/2)); [b.boxes([(.03,.055*math.cos(a_),.40+.055*math.sin(a_))],[(.006,.09,.05)],c,R=[Rx(a_)]) for a_ in np.arange(4)*pi/2] # a fan
        else: b.boxes([(0,0,.06)],[(.16,.20,.12)],W2,bev=.03); b.boxes([(0,0,.18)],[(.12,.13,.10)],W2,bev=.03); b.lathe([(.022,0),(0,.008)],'EMIT_7fe0ff_1.5',12,(.062,.03,.19),Ry(pi/2)); b.lathe([(.022,0),(0,.008)],DK,12,(.062,-.03,.19),Ry(pi/2)); b.rods([(0,s_*.10,.09) for s_ in(1,-1)],[(.06,s_*.17,.02) for s_ in(1,-1)],.012,STL,6) # a toy robot with one eye out
@shop((29,0,14.),30.)
def steam(b,q):
    """Slow Steam: a house for tea, where nobody hurries"""
    z=Z[2]; y0,y1=-29.6,29.6; q<2 and (room(b,q,XF,40.6,y0,y1,z,HS,'MEGA_9c7a55_.55_0_o','MEGA_6b5138_.5_0_o','x','PLAIN_4a3c30_.7',False),front_(b,q,(XF,y1),(XF,y0),z,HS+.7,'Slow Steam',(.5,),2.8,WDK,gl=False,band=.7))
    if q>1: return
    def lat(x0_,y0_,x1_,y1_): # a screen of thin slats
        p,r=A(x0_,y0_),A(x1_,y1_); L=np.linalg.norm(r-p); a=math.atan2(r[1]-p[1],r[0]-p[0]); n=int(L/.14)
        with b.at((*p,z),Rz(a)): b.boxes([(L/2,0,h) for h in(.06,2.34)],[(L,.06,.06)],WDK); q==0 and b.boxes([((i+.5)*L/n,0,1.2) for i in range(n)],[(.03,.045,2.3)],WLT); q==0 and b.boxes([(L/2,0,h) for h in(.8,1.6)],[(L,.03,.03)],WLT); q and b.boxes([(L/2,0,1.2)],[(L,.04,2.3)],WLT); b.col((L/2,0,1.2),(L,.08,2.4))
    lat(XF+.2,29.4,XF+.2,17.); lat(XF+.2,-17.,XF+.2,-29.4); lat(XF+.2,13.,XF+.2,3.6); lat(XF+.2,-3.6,XF+.2,-13.)
    for i in range(6):
        y=-25+i*10.; lat(34.,y+5.,40.4,y+5.) if i<5 else None; i%3 and lat(27.6,y+5.,31.2,y+5.) if i<5 else None
        if i!=2 and i!=3: sofa(b,q,(39.7,y,z),pi,5.4,(GRV,RSE,TEA)[i%3],False); [table(b,q,(38.2,y+d,z),.42,.44,WD) for d in(-1.4,1.4)]; [b.lathe([(.26,0),(.30,.10),(.27,.19),(0,.2)],CLO[(i*2+k)%10],(18,8)[q],(37.1,y-1.8+k*1.2,z)) for k in range(4)]; q==0 and [tea(b,(38.2,y+d,z+.45)) for d in(-1.4,1.4)]; [fx(b,'seat',(37.1,y-1.8+k*1.2,z+.24),0.) for k in range(4)]
        i in(2,3) and [dine(b,q,(x_,y+dy,z),i*.6+dy,3 if i%2 else 2) for x_,dy in((19.8,1.6),(22.8,-1.))]; q==0 and [b.lathe([(.0,.30),(.20,.24),(.27,0),(.20,-.24),(0,-.30)][::-1],'EMIT_ffd9a0_1.2',14,(x_,y,z+3.)) for x_ in(24.,38.)]; q==0 and b.rods([(x_,y,z+3.3) for x_ in(24.,38.)],[(x_,y,z+HS) for x_ in(24.,38.)],.006,DK,4); bulb(b,(38.,y,z+2.9)) if i%2 else bulb(b,(24.,y,z+2.9))
    # rafts of wood under the ceiling, many paper lamps at all heights, a dry brook of stones with bamboo that runs through the house, wooden decks to kneel on
    [slats(b,q,18.4,40.2,y0_,y0_+8.4,z+3.95,WLT,'x' if i%2 else 'y',.42,.16) for i,y0_ in enumerate((-29.2,-19.4,9.8,20.4))]
    if q==0:
        r_=np.random.default_rng(15)
        for i in range(40):
            x_,y_=19.4+20.*((i*.618)%1),-27.+54.*((i*.7548)%1); s_=.16+.16*r_.random(); h_=z+2.75+.8*r_.random(); k_=i%3; pr=[(0,s_),(s_*.62,s_*.82),(s_,0),(s_*.62,-s_*.82),(0,-s_)][::-1] if k_==0 else [(0,-s_*1.5),(s_*.5,-s_*1.45),(s_*.62,-s_),(s_*.62,s_),(s_*.5,s_*1.45),(0,s_*1.5)] if k_==1 else [(0,-s_*.55),(s_*1.1,-s_*.4),(s_*1.35,0),(s_*1.1,s_*.4),(0,s_*.55)]
            if abs(y_)<4.4 and x_>30: continue
            b.lathe(pr,'EMIT_ffdcae_1.3',18,(x_,y_,h_),sharp=False); [b.lathe([(R_+.004,zz_),(R_+.010,zz_+.006),(R_+.004,zz_+.012)],WLT,18,(x_,y_,h_)) for R_,zz_ in((pr[len(pr)//2][0],pr[len(pr)//2][1]),)]; b.rod((x_,y_,h_+s_*.5),(x_,y_,z+HS),.004,DK,3)
    BR=A((25.6,-28.),(24.8,-21.),(26.2,-14.),(25.,-7.),(26.6,7.),(25.2,14.),(26.4,21.),(25.2,28.)); r_=np.random.default_rng(4)
    for i in range(len(BR)-1):
        if i==3: continue
        c_=(BR[i]+BR[i+1])/2; P_=rr(1.7,6.1,.75,5 if q==0 else 2,c_,math.atan2(*(BR[i+1]-BR[i])[::-1])-pi/2); q<2 and bed(b,q,P_,z,.16,WDK,'PLAIN_b9b2a4_.9',.08); b.cols.append(('prism',P_,z,z+.16)); [boulder(b,q,(c_[0]+r_.uniform(-.5,.5),c_[1]+r_.uniform(-2.4,2.4),z+.12),tuple(r_.uniform(.16,.42,3)),i*7+k,(ROCK,ROCK2)[k%2],.35 if k%3==0 else 0,False) for k in range(7 if q==0 else 2)]
        q==0 and b.boxes(np.column_stack([c_[0]+r_.uniform(-.7,.7,150),c_[1]+r_.uniform(-2.8,2.8,150),np.full(150,z+.165)]),np.column_stack([r_.uniform(.03,.09,150),r_.uniform(.03,.09,150),np.full(150,.03)]),'PLAIN_8e8a80_.7',R=[Rz(v) for v in r_.uniform(0,3,150)],bev=.008)
        if i in(1,5): bamboo(b,q,(c_[0],c_[1]+1.2,z+.14),3.6,9,.26,i)
        elif i in(0,6): reeds(b,q,(c_[0]+.2,c_[1]-1.,z+.14),.3,1.1,30,i); treefern(b,q,(c_[0]-.1,c_[1]+1.2,z+.12),1.1,i,10,1.0)
        else: [bigleaf(b,q,(c_[0]+.3*k_,c_[1]+k_*1.5,z+.14),.62,i+k_+3,12) for k_ in(1,-1)]
    for i,(x_,y_) in enumerate(((21.2,-20.),(21.2,-10.4),(21.4,10.4),(21.2,20.))): # low decks: shoes stay below
        b.boxes([(x_,y_,z+.17)],[(3.6,4.2,.34)],WLT,bev=.012); b.boxes([(x_+sx*.88,y_+sy*1.02,z+.352) for sx in(1,-1) for sy in(1,-1)],[(1.72,2.,.03)],'PLAIN_b8b27c_.9'); b.col((x_,y_,z+.18),(3.6,4.2,.36)); b.boxes([(x_,y_,z+.68)],[(1.3,.85,.05)],WDK,bev=.01); b.boxes([(x_+sx*.55,y_+sy*.34,z+.51) for sx in(1,-1) for sy in(1,-1)],[(.06,.06,.32)],WDK); b.col((x_,y_,z+.53),(1.3,.85,.36)); q==0 and tea(b,(x_+.1,y_,z+.705)); [b.lathe([(.27,0),(.30,.05),(.27,.11),(0,.12)],CLO[(i*3+k)%10],(18,8)[q],(x_+dx,y_+dy,z+.366)) for k,(dx,dy) in enumerate(((-1.,0),(1.,0),(0,-.9),(0,.9)))]; [fx(b,'seat',(x_+dx,y_+dy,z+.50),math.atan2(-dy,-dx)) for dx,dy in((-1.,0),(1.,0),(0,-.9),(0,.9))]
    cafe(b,q,(36.6,0.,z),pi,7.,'Slow Steam'); [dine(b,q,(x_,y_,z),.4*k,3,.45,(OCH,GRV,RSE)[k%3]) for k,(x_,y_) in enumerate(((30.6,-24.),(31.,-9.4),(30.6,9.4),(31.4,17.6),(30.6,25.6),(30.8,-16.8)))]
    # the wall of teas: two hundred and forty tins, a ladder on a rail, a table with small drawers where one smells before one buys
    with b.at((28.8,-28.95,z),Rz(pi/2)):
        b.boxes([(0,0,h_) for h_ in np.arange(.5,3.2,.42)],[(.42,9.4,.035)],WDK); b.boxes([(0,y_,1.65) for y_ in np.linspace(-4.7,4.7,7)],[(.42,.05,3.3)],WDK); b.boxes([(0,0,.24)],[(.46,9.4,.48)],WDK); b.col((0,0,1.65),(.5,9.5,3.3))
        if q==0:
            r_=np.random.default_rng(3); T_=('PLAIN_39503f_.35','PLAIN_8a3f22_.4','PLAIN_c9a24a_.35','PLAIN_24324a_.4','PLAIN_d9cfb8_.5','PLAIN_6b2f3a_.4')
            for j_,h_ in enumerate(np.arange(.52,2.9,.42)):
                for k in range(40):
                    y_=-4.55+k*.2333
                    if abs((y_+4.7)%1.5667)<.12 or r_.random()<.07: continue
                    b.lathe([(.075,0),(.078,.01),(.078,.19),(.072,.20),(.072,.235),(0,.24)],T_[int(r_.integers(6))],12,(.02,y_,h_)); b.boxes([(.098,y_,h_+.10)],[(.004,.075,.09)],CER)
            b.rod((.30,-4.7,3.0),(.30,4.7,3.0),.018,BRS,8); b.rods([(.62,1.2+s_*.22,0) for s_ in(1,-1)],[(.31,1.2+s_*.22,3.05) for s_ in(1,-1)],.022,WLT,8); b.rods([(.62-.31*i/10,.98,.3*i) for i in range(1,10)],[(.62-.31*i/10,1.42,.3*i) for i in range(1,10)],.014,WLT,6)
        with b.at((2.3,-1.,0)):
            b.boxes([(0,0,.44)],[(.9,3.2,.88)],WLT,bev=.01); b.boxes([(0,0,.90)],[(1.,3.3,.04)],WDK,bev=.01); b.col((0,0,.46),(1.,3.3,.92)); q==0 and (b.boxes([(sx*.452,-1.4+i*.4,.18+j*.22) for sx in(1,-1) for i in range(8) for j in range(4)],[(.012,.37,.19)],WD,bev=.004),b.lathe([(.012,0),(.014,.012),(0,.018)],BRS,8,(.458,-1.,.4),Ry(pi/2)),[b.lathe([(.10,0),(.13,.05),(.125,.05),(.09,.01),(0,.012)],CER,16,(.0,-1.3+i*.44,.92)) for i in range(7)],[b.lathe([(.11,.035),(.05,.06),(0,.066)],('PLAIN_3a4a2c_.95','PLAIN_5a3a24_.95','PLAIN_7a5a2c_.95')[i%3],12,(.0,-1.3+i*.44,.92)) for i in range(7)])
    # a hearth in the middle of the room, round, open on all sides: warm light in a bowl of sand, a copper hood over it, a bench that goes all the way round it
    hearth(b,q,(21.4,27.,z)); hearth(b,q,(35.,23.,z))
    for k,(x_,y_,a_) in enumerate(((33.6,-26.4,2.2),(34.6,-21.6,1.2),(33.2,-12.4,2.6),(34.4,11.,1.8),(20.4,-26.6,.6),(20.6,-3.6,-.4),(20.6,4.2,.4))): sofa(b,q,(x_,y_,z),a_,1.0,(RSE,GRV,OCH,TEA)[k%4]); rug(b,q,(x_+.9*math.cos(a_),y_+.9*math.sin(a_),z),a_,1.9,1.5,('PLAIN_7a3f33_.95','PLAIN_3f5648_.95','PLAIN_8a6d3f_.95')[k%3],LIN); table(b,q,(x_+.95*math.cos(a_)-.5*math.sin(a_),y_+.95*math.sin(a_)+.5*math.cos(a_),z),.26,.46,WDK); q==0 and tea(b,(x_+.95*math.cos(a_)-.5*math.sin(a_),y_+.95*math.sin(a_)+.5*math.cos(a_),z+.47)); standlamp(b,q,(x_-.3*math.cos(a_)+.95*math.sin(a_),y_-.3*math.sin(a_)-.95*math.cos(a_),z))
    [bulb(b,(x_,y_,z+2.7)) for x_,y_ in((29.,-26.),(31.,-12.),(31.,12.),(21.4,27.),(35.,23.))]
def hearth(b,q,p):
    n=(40,16)[q]; x,y,z=p
    with b.at(p):
        b.lathe([(1.55,0),(1.55,.36),(1.52,.40),(1.05,.40),(1.02,.36),(1.02,0)],WDK,n); b.lathe([(1.50,.41),(1.52,.46),(1.10,.46),(1.10,.41)],'PLAIN_7a3f33_.95',n); b.lathe([(.80,0),(.80,.30),(.74,.34),(.68,.30),(.60,.20),(0,.18)],ROCK2,n); b.lathe([(.60,.20),(0,.24)],'PLAIN_cbb78e_.95',n); b.lathe([(.86,2.05),(.80,2.10),(.30,2.75),(.17,2.95),(.17,HS)][::-1],COP,n,flip=False); b.lathe([(.86,2.05),(.80,2.08),(.0,2.60)],DK,n,flip=True)
        q==0 and (b.lathe([(.30,.22),(.22,.30),(0,.33)],'EMIT_ff8a3c_2.2',14),[b.lathe([(.07,0),(.05,.14),(.018,.30),(0,.42)],'EMIT_ffb45c_3.4',7,(.16*math.cos(t),.16*math.sin(t),.26)) for t in(0,1.4,2.5,3.9,5.1)],[boulder(b,q,(.46*math.cos(t),.46*math.sin(t),.24),(.10,.08,.07),int(t*9),ROCK,0,False) for t in np.arange(9)*2*pi/9])
        b.col((0,0,.2),(1.7,1.7,.4)); [b.col((1.28*math.cos(t),1.28*math.sin(t),.23),(.5,.82,.46),Rz(t)) for t in np.arange(10)*2*pi/10]; [fx(b,'seat',(1.32*math.cos(t),1.32*math.sin(t),.47),t+pi) for t in np.arange(6)*pi/3+.3]; bulb(b,(0,0,1.2))
def tea(b,p):
    x,y,z=p; b.lathe([(.05,0),(.075,.02),(.08,.06),(.05,.095),(.02,.10),(.015,.115),(0,.12)],'PLAIN_39503f_.35',16,(x,y,z)); b.rod((x+.06,y,z+.05),(x+.13,y,z+.09),.010,'PLAIN_39503f_.35',7,r2=.006); [b.lathe([(.018,0),(.034,.04),(.031,.04),(0,.012)],CER,10,(x+.15*math.cos(t),y+.15*math.sin(t),z)) for t in(2.,3.4,4.6)]
@shop((0,-39.4,16.),44.)
def skylight(b,q):
    """The Skylight: a dome one lies under; to its left what light does, to its right the kites"""
    z=Z[2]; y0,y1=-49.,-30.2; q<2 and (room(b,q,-40.6,-11.5,y0,y1,z,HS,'PLAIN_20262c_.8','MEGA_4a4d50_.5_0_z','XY','PLAIN_20262c_.8',strip=CYA),room(b,q,11.5,40.6,y0,y1,z,HS,LIN,'MEGA_b8a184_.5_0_o','xY'),front_(b,q,(-11.5,-30.1),(-40.6,-30.1),z,HS+.7,'What light does',(.5,),3.,DK,gl=False),front_(b,q,(40.6,-30.1),(11.5,-30.1),z,HS+.7,'The kite loft',(.5,),3.,'PLAIN_3a74b8_.6',gl=False))
    # the dome: outside white, inside night
    n=(48,24,14)[q]; t=np.linspace(0,pi/2,(13,7,4)[q]); R=9.0; c=(0,-39.6,z); b.lathe(np.column_stack([R*1.02*np.cos(t),1.6+R*.98*np.sin(t)]),W,n,c,sharp=False); b.lathe([(R*1.02,0),(R*1.02,1.6)],W2,n,c); 
    if q>1: return
    b.lathe(np.column_stack([R*.96*np.cos(t),1.5+R*.95*np.sin(t)])[::-1],'PLAIN_0b1220_.95',n,c,sharp=False); b.lathe([(R*.96,1.5),(R*.96,0)],'PLAIN_1b2433_.9',n,c); b.lathe([(R*.955,1.42),(R*.955,1.5)][::-1],CYA,n,c); b.lathe([(8.6,.006),(0,.006)],'PLAIN_1a2230_.95',n,c)
    # the door is towards the hall; walls either side of it
    b.cut(lambda C_: ~((np.abs(C_[:,0])<1.5)&(C_[:,1]>-31.6)&(C_[:,1]<-30.4)&(C_[:,2]<z+2.9)&(C_[:,2]>z+.1)&(np.hypot(C_[:,0],C_[:,1]+39.6)>8.3)&(np.hypot(C_[:,0],C_[:,1]+39.6)<9.4)))
    [b.col((9.*math.cos(a),-39.6+9.*math.sin(a),z+3.),(.4,2*9*math.sin(pi/28)*1.1,6.),Rz(a)) for a in(np.arange(28)+.5)*2*pi/28 if not 1.40<a<1.74]; b.boxes([(s*1.75,-30.7,z+1.6) for s in(1,-1)]+[(0,-30.7,z+3.1)],[(.4,1.6,3.2)]*2+[(3.9,1.6,.3)],DK,bev=.03); label(b,q,(0,-29.88,z+3.1),pi/2,'The Skylight',2.8,.26,DK)
    [(b.boxes([(s*(1.95+11.5)/2,-30.3,z+2.6)],[(11.5-1.95,.2,5.2)],W2),b.col((s*(1.95+11.5)/2,-30.3,z+2.6),(11.5-1.95,.24,5.2))) for s in(1,-1)]
    for ring_,(r_,n_) in enumerate(((3.6,10),(5.5,15),(7.3,20))):
        for i in range(n_):
            a=(i+.5)*2*pi/n_
            if abs((a-pi/2+pi)%(2*pi)-pi)<.30: continue
            with b.at((r_*math.cos(a),-39.6+r_*math.sin(a),z),Rz(a+pi)): b.boxes([(0,0,.34)],[(.62,.60,.12)],NVY,bev=.03); b.boxes([(-.46,0,.52)],[(.62,.58,.12)],NVY,R=[Ry(.55)],bev=.03); b.boxes([(-.1,0,.15)],[(.5,.1,.3)],DK); q==0 and b.boxes([(0,s*.33,.52) for s in(1,-1)],[(.5,.06,.05)],STL,bev=.01); fx(b,'use',(.0,0,.40),0.,'dome',round(math.degrees(a)))
    with b.at((0,-39.6,z)): b.lathe([(.9,0),(.9,.3),(.5,.45),(.3,1.1),(.0,1.15)],DK,24); b.lathe([(.55*math.sin(u),1.55-.55*math.cos(u)) for u in np.linspace(0,pi,11)],BLK,24,sharp=False); q==0 and [b.lathe([(.05,0),(.05,.03),(0,.03)],'EMIT_cfe6ff_4',8,(.54*math.sin(u)*math.cos(v),.54*math.sin(u)*math.sin(v),1.55+.54*math.cos(u)),Rz(v)@Ry(u)) for u in(.4,.9,1.4,1.9) for v in np.arange(8)*pi/4]; b.col((0,0,.9),(1.7,1.7,1.8))
    if q==0: # stars: small squares of light on the inside, thick along one band
        r=np.random.default_rng(12); k=900; v=r.uniform(0,2*pi,k); w=np.arcsin(r.uniform(.12,.99,k)); m_=r.random(k)<.5; w[m_]=np.clip(.75+.42*np.sin(v[m_]*1.+.6)+r.normal(0,.10,m_.sum()),.1,1.5)
        for nm,s0,s1 in(('EMIT_f4f8ff_5',0,560),('EMIT_ffd9a8_4',560,740),('EMIT_a8ccff_5',740,900)):
            D_=np.column_stack([np.cos(w)*np.cos(v),np.cos(w)*np.sin(v),np.sin(w)])[s0:s1]; C_=np.column_stack([D_[:,0]*R*.945,-39.6+D_[:,1]*R*.945,z+1.5+D_[:,2]*R*.935]); Rs=[Rz(a_)@Ry(-e_) for a_,e_ in zip(v[s0:s1],w[s0:s1])]; sz=r.choice([.012,.018,.028,.05],s1-s0,p=[.5,.3,.15,.05]); b.boxes(C_,np.column_stack([sz*.5,sz,sz]),nm,R=Rs,skip=((0,1),(1,1),(1,-1),(2,1),(2,-1)))
        # what light does: three big glasses in a beam, each with its fan of colours
        for i,x in enumerate((-34.,-26.,-18.)):
            b.lathe([(1.2,0),(1.2,.8),(0,.8)],BLK,24,(x,-41.,z)); b.col((x,-41,z+.8),(2.2,2.2,1.6)); prisms(b,0,[(x,-41.,z+.85,1.5,.42)]); b.rods([(x-2.6,-43.4,z+1.6)],[(x-.1,-41.1,z+1.6)],.02,WHT,6)
            for u in range(8): a=.55+.07*u; b.rods([(x+.15,-40.9,z+1.6)],[(x+.15+3.6*math.cos(a),-40.9+3.6*math.sin(a),z+1.6-.02*u)],.022,HUE[u],5)
            label(b,q,(x,-39.76,z+.5),pi/2,('White is all of them','Blue bends the most','Turn it, and it is white again')[i],1.7,.20,BLK); fx(b,'use',(x,-38.9,z),-pi/2,'light',i); bulb(b,(x,-41,z+3.6))
        for i in range(9): # kites
            x,y,h=16+i*2.9,-46.+4.8*(i%3)+1.6,z+2.9+.7*math.sin(i*1.7); k=HU[i%8]; k2=HU[(i+3)%8]; P=A((0,.8),(-.55,.1),(0,-.9),(.55,.1)); Rr=Rz(i*.7)@Rx(.9); F=np.column_stack([P,np.zeros(4)])@Rr.T+A(x,y,h); [b.add(F[[0,1,2]],[f],P[[0,1,2]],k) for f in([0,1,2],[2,1,0])]; [b.add(F[[0,2,3]],[f],P[[0,2,3]],k2) for f in([0,1,2],[2,1,0])]; b.rods([F[0],F[1]],[F[2],F[3]],.010,WD,4); T_=np.column_stack([np.full(9,0.),-.9-np.arange(9)*.16,.08*np.sin(np.arange(9)*1.4)])@Rr.T+A(x,y,h); b.rods(T_[:-1],T_[1:],.006,DK,3); b.boxes(T_[1::2],[(.10,.03,.02)],k2,R=[Rr]*4); b.rod(F.mean(0),(x,y,z+HS),.003,STL,3)
        table(b,q,(20,-36,z),.9,.62,WLT); table(b,q,(31,-36,z),.9,.62,WLT); [chair(b,q,(cx+1.35*math.cos(a),-36+1.35*math.sin(a),z),a+pi,WD,(OCH,TEA,RSE)[j%3]) for cx in(20,31) for j,a in enumerate(np.arange(5)*2*pi/5)]; [bulb(b,(x,-40,z+3.6)) for x in(18,34)]; npc(b,(25.4,-41.,z),pi/2,'desk'); fx(b,'use',(25.4,-39.6,z),-pi/2,'shelf','The kite loft',0); [rack(b,q,(38.,-47+i*4.,z),pi,3.,1.6,4,3,False,wood=True) for i in range(3)]
    b.poly([(-40.6,-49,Z[2]+HS+.14),(-11.5,-49,Z[2]+HS+.14),(-11.5,-30.2,Z[2]+HS+.14),(-40.6,-30.2,Z[2]+HS+.14)],W2); b.poly([(11.5,-49,Z[2]+HS+.14),(40.6,-49,Z[2]+HS+.14),(40.6,-30.2,Z[2]+HS+.14),(11.5,-30.2,Z[2]+HS+.14)],W2)
@shop((0,10,19.8),52.)
def court(b,q):
    """the food court: four kitchens, one of them without cooks, and long tables before the glass"""
    z=Z[3]; q<2 and [b.sheet(A([(s*40.8,-29.8,z),(s*40.8,-29.8,z+5.4)],[(s*40.8,46,z),(s*40.8,46,z+5.4)]),LIN,None,False,to=(0,0,z+2)) for s in(1,-1)]; [b.col((s*41.,8,z+2.7),(.4,76,5.4)) for s in(1,-1)]; q<2 and b.sheet(A([(-40.8,-29.8,z),(-40.8,-29.8,z+5.4)],[(40.8,-29.8,z),(40.8,-29.8,z+5.4)]),'MEGA_9c7a55_.55_0_o',None,False,to=(0,0,z+2)); b.col((0,-29.95,z+2.7),(82,.3,5.4))
    if q>1: return
    cafe(b,q,(-35.4,-17.,z),0.,10.,'Nine Bowls',4.4); cafe(b,q,(-35.4,3.,z),0.,10.,'Hearth Row',4.4); cafe(b,q,(35.4,3.,z),pi,8.,'Frost & Fig',4.4)
    [kitchen(b,q,(-40.3,y,z),0.,5.,0) for y in(-7.,13.)]
    # Twelve Hands: a glass kitchen where arms cook. Hobs, two arms, a belt, two arms, the counter
    with b.at((35.4,-17.,z),Rz(pi)):
        desk(b,q,(0,0,0),0.,10.,W2,STO); kitchen(b,q,(-3.3,0,0),0.,9.6,0); b.boxes([(-4.2,0,2.2)],[(.12,10.8,4.4)],DK); b.boxes([(-4.13,0,3.3)],[(.03,10.4,.05)],CYA); [plate(b,q,(-4.12,y,3.62),0.,3.4,.44,'label',t) for y,t in((-3.,'Rice, broth, fire, patience'),(3.,'Washed after every dish'))]
        [arm(b,q,(-2.85,y,0),pi,1.05,'hob',((.5,1.2,1.4),(.2,1.5,1.4))[i]) for i,y in enumerate((-2.1,2.1))]; [arm(b,q,(-1.08,y,0),0.,1.05,'pass',((.3,1.3,1.5),(.6,1.2,1.3))[i]) for i,y in enumerate((-2.1,2.1))]
        b.boxes([(-1.95,0,.44)],[(.40,8.4,.84)],STL,bev=.01); b.boxes([(-1.95,0,.872)],[(.36,8.4,.02)],RUB); b.boxes([(-1.95+s*.20,0,.90) for s in(1,-1)],[(.03,8.4,.05)],STL); b.col((-1.95,0,.46),(.46,8.4,.92)); q==0 and [b.lathe([(.0,.0),(.055,.004),(.085,.050),(.079,.050),(.05,.012),(0,.010)],CER,16,(-1.95,y,.882)) for y in(-3.6,-2.9,-1.3,-.5,.4,1.2,2.8,3.7)]; q==0 and [b.lathe([(.074,.040),(0,.046)],['PLAIN_c9552d_.4','PLAIN_d6a53a_.4','PLAIN_6d9a48_.5'][i%3],12,(-1.95,y,.882)) for i,y in enumerate((-3.6,-1.3,-.5,1.2,3.7))]
        q==0 and b.boxes([(-.2,0,1.108)],[(.34,9.6,.012)],RUB); b.boxes([(-.2,0,2.9)],[(.9,11.,.3)],DK,bev=.03); [plate(b,q,(.262,y,2.9),0.,w,.24,'label',t) for y,w,t in((0,2.6,'Twelve Hands'),(-3.6,2.6,'No cooks, no queue'),(3.6,2.6,'It waves if you wave'))]; [plate(b,q,(-.72,y,2.42),0.,2.6,.62,'menu','Twelve Hands') for y in()]; plate(b,q,(.262,-1.95,2.9),0.,.01,.01,'label','') if False else None; fx(b,'use',(.75,-2.4,0),pi,'cafe','Twelve Hands'); fx(b,'tray',(-.05,1.2,1.12),0.,'Twelve Hands'); b.boxes([(-2.1,s*5.4,1.4) for s in(1,-1)],[(4.2,.06,2.8)],GL); [b.col((-2.1,s*5.4,1.4),(4.2,.1,2.8)) for s in(1,-1)]; [pend(b,q,(.1,d,2.3),1.4) for d in(-3.,0.,3.)]; fx(b,'use',(.75,2.4,0),pi,'wave'); b.boxes([(-.2,-4.3,1.36)],[(.05,1.5,.5)],DK,bev=.01); plate(b,q,(-.17,-4.3,1.36),0.,1.44,.40,'menu','Twelve Hands')
    for x in(-33,-25,-14,14,25,33): # long tables by the glass
        for y in(36.,41.):
            if abs(x)==14 and y>40: continue
            b.boxes([(x,y,z+.73)],[(5.6,.95,.05)],WLT,bev=.01); b.boxes([(x+e*2.2,y,z+.36) for e in(1,-1)],[(.10,.7,.72)],DK); b.col((x,y,z+.4),(5.6,.95,.8)); [chair(b,q,(x-2.1+i*1.05,y+s*.82,z),-s*pi/2,WD,(TEA,OCH,GRV,RSE)[(i+int(x))%4]) for i in range(5) for s in(1,-1)]
    for s in(1,-1): [dine(b,q,(s*(21.6+(i%2)*4.2),-26+i*4.1,z),i*.7,4 if i%3 else 3,.48,(TEA,OCH,RSE)[i%3]) for i in range(13) if not(s>0 and False)]
    if q==0: [bulb(b,(x,y,z+4.4)) for x in(-30,-20,20,30) for y in(-20,0,20,38)]; [pend(b,q,(x+d,y,z+2.4),2.6,ACR) for x in(-33,-25,-14,14,25,33) for y in(36.,) for d in(-1.4,1.4)]; [bins(b,s*19.2,y,z,0) for s in(1,-1) for y in(-28.8,29.6)]; [palms(b,q,(s*18.9,y,z),.6,.6,3,.55) for s in(1,-1) for y in(-14,-1,12,25)]; basins(b,q,(-20,-29.7,z),pi/2,3); label(b,q,(-20,-29.6,z+2.9),pi/2,'Wash your hands',1.9,.26)
@shop((0,36.,25.6),34.)
def above(b,q):
    """Above the Line: the restaurant on the roof"""
    z=Z[4]; x0,x1,y0,y1=-22.,22.,31.,45.6; P=rr(48,18.4,5,8 if q==0 else 3,(0,38.2)); slab(b,off(P,.6),z+4.3,z+4.75,W,W); b.cols.append(('prism',off(P,.6),z+4.3,z+4.75)); q<2 and b.poly(np.column_stack([off(P,-.3),np.full(len(P),z+4.28)]),WLT,True); q==0 and b.boxes([(x,y,z+4.27) for x in np.arange(-20,21,2.5) for y in(33.5,36.5,39.5,42.5)],[(1.6,.05,.03)],WRM)
    if q>1: b.boxes([(0,38.2,z+2.1)],[(44,14.4,4.2)],GLB); return
    glasswall(b,q,(x0,y1),(x1,y1),z,z+4.3,2.75,1,W,.09); glasswall(b,q,(x1,y1),(x1,y0),z,z+4.3,2.9,1,W,.09); glasswall(b,q,(x0,y0),(x0,y1),z,z+4.3,2.9,1,W,.09); L=x1-x0; glasswall(b,q,(x1,y0),(x0,y0),z,z+4.3,2.75,1,W,.09,cut=[(L*.25-1.4,L*.25+1.4,2.9),(L*.75-1.4,L*.75+1.4,2.9)]); [sdoor(b,q,(x1-L*k,y0,z),-pi/2,2.5,2.7) for k in(.25,.75)]; b.poly([(x0,y0,z+.008),(x1,y0,z+.008),(x1,y1,z+.008),(x0,y1,z+.008)],'MEGA_8a6846_.45_0_o'); label(b,q,(0,y0-.12,z+3.6),-pi/2,'Above the Line',5.,.5,W)
    cafe(b,q,(0,36.2,z),pi/2,9.,'Above the Line',4.6); kitchen(b,q,(8.4,33.2,z),pi,3.2,1) if False else None
    for i in range(6): x=-19.5+i*7.8; dine(b,q,(x,43.6,z),pi*.5,2 if i%2 else 4,.5,(TEA,GRV,RSE)[i%3],False)
    for s in(1,-1): [dine(b,q,(s*(12.+j*4.2),34.6+i*4.4,z),.4*i,4,.52,(OCH,GRV)[j]) for i in range(2) for j in range(2)]
    if q==0: [pend(b,q,(-19.5+i*7.8,43.6,z+2.2),2.) for i in range(6)]; [pend(b,q,(s*(12.+j*4.2),34.6+i*4.4,z+2.2),2.) for s in(1,-1) for i in range(2) for j in range(2)]; [bulb(b,(x,y,z+3.5)) for x in(-16,0,16) for y in(35,43)]; [npc(b,p_,a,'waiter') for p_,a in(((-7.6,40.6,z),2.),((13.8,38.4,z),-.6))]
house('prism',shell,'PRM','PS',{'a':((60,120,40),(0,10,10),30,'x'),'b':((0,44,1.75),(0,0,8),16,0),'c':((-10,26,Z[1]+1.7),(6,-20,Z[2]),16,0),'d':((-30,-31.5,1.7),(10,-44,1.2),17,0),'e':((-19,-26,1.7),(-34,-6,1.4),17,0),'f':((-18.4,-6.,Z[1]+1.7),(-32,-22,Z[1]+1.2),17,0),'g':((19,24,Z[1]+1.7),(33,4,Z[1]+1.2),17,0),'h':((-36,-34,Z[1]+1.7),(-20,-48,Z[1]+1.),17,0),'i':((-19,8,Z[2]+1.7),(-34,-14,Z[2]+1.2),17,0),'j':((20,10,Z[2]+1.7),(38,-8,Z[2]+1.4),17,0),'k':((0,-32.4,Z[2]+1.6),(0,-46,Z[2]+5),14,0),'l':((-12,29,Z[3]+1.7),(-34,-4,Z[3]+1.4),17,0),'m':((14,34,Z[3]+1.7),(-20,44,Z[3]+1.5),17,0),'n':((-19,32,Z[4]+1.7),(6,42,Z[4]+1.6),17,0),'o':((-34,-44,Z[4]+1.8),(10,10,Z[4]+4),18,'x'),'p':((19,8,1.7),(34,20,1.4),17,0),'r':((-14,-32,Z[2]+1.7),(-28,-44,Z[2]+1.2),17,0),'s':((13,-32,Z[2]+1.7),(30,-44,Z[2]+1.8),17,0),'t':((0,-26,1.7),(0,20,14),15,0),'u':((0,74,Z[3]+1.7),(0,40,Z[3]+1.5),20,'x')},'pr',arms=True)
