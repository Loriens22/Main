"""The three decks of the Axis Link, hung on the great spokes (picture 04: dark ribs, rows of cyan windows; picture 06: a town on an arm). x along the track, y away from the port side, z up; flat: down is the same everywhere on a deck.
DST the station all three share, DKW Energy Observation, DKA Axis Transfer Hub, DKG Upper Gardens.  decks.py [shot k=W v=abc] -> raw/hel_decks.glb, src/helion/decks.json"""
from hs import *
import hh, station as SN
SN.DOORS=[c+d for c in(-33.9,-11.3,11.3,33.9) for d in(-5.65,5.65)] # no bend here: the doors stand where the train has them
reset(); OUT=[]; BOOK={}; LX,WY=130.,62.; HX=SN.H; P=17.5
RIB='MEGA_2b3036_.42_.6_h'; RIB2='MEGA_3d444c_.38_.65_m'; D2='MEGA_4a525b_.5_.4_m'; H='MEGA_a9b0b5_.45_.3_h'; CYW='EMIT_8fe4ff_3'; TIM='paint#8a5a34'; SOLP='PLAIN_12305e_.25_.6'
deckP=lambda d=0.,k=6: off(rr(2*LX,2*WY,30,k),d)
def hull(b,q):
    """what hangs below: a ship's bottom with rows of windows, ribs, pipes, lamps, and the clamps that hold it to the spoke"""
    k=(8,4,2)[q]; Z=[(0,-3.4),(-1.5,-5.0),(-9,-11.),(-22,-16.5),(-38,-19.5)]; T=deckP(0,k); wall(b,T,-3.4,.0,W); b.boxes([(0,0,0)],[(.01,.01,.01)],W)
    for (d0,z0),(d1,z1) in zip(Z[:-1],Z[1:]): A0,A1=deckP(d0,k),deckP(d1,k); n=len(A0); i=np.arange(n); j=(i+1)%n; V_=np.vstack([np.column_stack([A1,np.full(n,z1)]),np.column_stack([A0,np.full(n,z0)])]); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.roll(A0,-1,0)-A0,axis=1))]); F=np.stack([i,j,j+n,i+n],-1); uv=np.vstack([np.column_stack([s[:-1],np.full(n,z1)]),np.column_stack([s[:-1],np.full(n,z0)])]); b.add(V_,F,uv,H if z1<-4 else W2,q<2)
    B_=deckP(-38,k); b.poly(np.column_stack([B_,np.full(len(B_),-19.5)]),H,True)
    # the edge: coping, a dark band with windows
    O,I=deckP(.35,k),deckP(-.5,k); wall(b,O,-.5,.32,W2); ring(b,I,O,.32,W2); wall(b,I[::-1],0,.32,W2); ring(b,T,O,-.5,W2,True)
    if q<2:
        E=deckP(.06,k); wall(b,E,-2.7,-1.2,D); L=np.linalg.norm(np.roll(E,-1,0)-E,axis=1); n=len(E); c=[];r=[]
        for i in range(n):
            p0,p1=E[i],E[(i+1)%n]; m=int(L[i]/(2.6 if q==0 else 5.2)); a=math.atan2(*(p1-p0)[::-1]); 
            for j in range(m): c.append((*(p0+(p1-p0)*(j+.5)/m),-1.95)); r.append(Rz(a))
        if c: g=b.r.random(len(c)); c,r=np.array(c),np.array(r); 
        for t,m_ in(((g<.55),CYW),((g>=.55)&(g<.8),WHT)): t.any() and b.boxes(c[t],[(1.7 if q==0 else 3.6,.10,.9)],m_,R=r[t])
    # ribs across, keel tubes along
    if q<2:
        xs=np.arange(-108,109,12. if q==0 else 24.)
        for x in xs:
            Y=[(59,-5.6),(51,-11.8),(38.5,-17.2),(22,-20.2)]; Q=[(x,y,z) for y,z in Y]+[(x,-y,z) for y,z in Y[::-1]]; b.rods(Q[:-1],Q[1:],.75 if q==0 else 1.,RIB if int(x)%24 else W2,6 if q==0 else 4)
        for y,r_ in((-14,1.7),(14,1.7),(-6,1.0),(6,1.0),(0,.6)): b.rod((-112,y,-21.4),(112,y,-21.4),r_,D2 if r_<1.2 else W2,(14,8)[q])
        b.boxes([(x,0,-20.8) for x in xs[::2]],[(2.2,34,2.2)],D2,bev=.15 if q==0 else 0)
    if q==0:
        g=np.random.default_rng(5); n=260; x=g.uniform(-104,104,n); y=g.uniform(-20,20,n); b.boxes(np.column_stack([x,y,-20.2-g.uniform(0,.7,n)]),np.column_stack([g.uniform(.8,5,n),g.uniform(.8,3.,n),g.uniform(.6,1.8,n)]),RIB2,bev=.04); b.boxes(np.column_stack([x[:70]+2,y[:70],-21.2-g.uniform(0,.5,70)]),[(.8,.8,.4)],W2)
        b.boxes([(x,s*30,-18.6) for x in np.arange(-96,97,24) for s in(1,-1)],[(9,.5,.3)],WHT); b.boxes([(x,0,-23.3) for x in(-108,108)],[(1.6,1.6,1.)],'EMIT_ff5a40_4'); b.rods([(x,sy*8,-22) for x in(-70,40,84) for sy in(1,-1)],[(x+2,sy*8,-32-6*((x+sy)%3)) for x in(-70,40,84) for sy in(1,-1)],.09,MT,5)
    # clamps round the spoke, which passes 118 m off the middle
    S=(0,-118); n=(48,20,10)[q]
    for z0 in(-2.4,-15.5): b.lathe([(57.4,z0-2.4),(61.8,z0-2.4),(63.4,z0-.8),(63.4,z0+.8),(61.8,z0+2.2),(57.4,z0+2.2)],RIB if z0<-9 else W2,n,(*S,0)); q<2 and b.lathe([(63.5,z0-.35),(63.5,z0+.35)],CYA if z0>-9 else 'EMIT_ff5a40_2',n,(*S,0))
    for sx in(1,-1):
        for z,w in((-2.4,5.2),(-15.5,6.4)):
            p0,p1=A(sx*(70 if z>-9 else 46),-(58 if z>-9 else 34),z),A(sx*52,-86.,z); d=p1-p0; b.boxes([(p0+p1)/2],[(np.linalg.norm(d)+6,w,3.6)],W if z>-9 else H,R=[Rz(math.atan2(d[1],d[0]))],bev=.4 if q==0 else 0)
        q<2 and b.rods([(sx*52,-84,-2.4)],[(sx*50,-84,-15.5)],1.3,W2,10)
def floor(b,q,holes=(),m=PV,beds=(-34,34)):
    """the walking floor round the station's square, the rail, the track on its beam, the gate to the spoke"""
    I=deckP(-.5,(8,4,2)[q]); hole(b,I,[rect(2*HX,80)]+list(holes),0,m); b.cols+=[('box',(0,0,-.6),(2*HX,80,1.2),0),('holed',I,[rect(2*HX,80)]+list(holes),0.)]
    for x0,x1 in((-LX,-HX),(HX,LX)): viabody(b,q,x0,x1,par=True)
    for x in(-114,-86,-64,64,86,114): viapillar(b,q,x,16.,.72)
    R_=deckP(-.62,(8,4,2)[q]); n=len(R_); i0=[i for i in range(n)]
    if q<2: rail(b,R_,0.32,MT,1.05); 
    for i in range(n): p0,p1=R_[i],R_[(i+1)%n]; c=(p0+p1)/2; d=p1-p0; b.col((*c,.9),(np.linalg.norm(d)+.1,.3,1.9),Rz(math.atan2(d[1],d[0])))
    # stone bands across the floor, long beds along the edge
    if q<2:
        C=[(x,y,.006,.36,l) for x in(*range(-120,-50,12),*range(60,130,12)) for y,l in((0,104 if abs(x)<100 else 84),)]; bad=[(hx.mean(0),np.linalg.norm(hx-hx.mean(0),axis=1).max()) for hx in(np.asarray(h) for h in holes)]
        for x,y,z,w,l in C:
            Y=np.arange(-l/2,l/2,2.); Y=[v for v in Y if not any(abs(x-c[0])<r+.5 and abs(v+1-c[1])<r+1.5 for c,r in bad)]; Y and b.boxes([(x,v+1,z) for v in Y],[(w,2.,.012)],PD)
        b.boxes([(x,s*43.2,.006) for x in np.arange(-47,48,2.) for s in(1,-1)],[(2.,.3,.012)],PD)
    for s in(1,-1):
        for x in((-34,34) if s<0 else beds):
            bed(b,q,rr(21,2.8,1.2,4,(x,s*47.6)),0.); g=np.random.default_rng(int(x)+99); [tree(x+d,s*47.6+g.uniform(-.4,.4),.42,(4,4,3)[i%3],float(g.uniform(.7,1.)*(1 if i%3!=2 else .55))) for i,d in enumerate(np.arange(-9,9.1,1.8))]
    # the gate to the spoke
    b.boxes([(0,-60.6,3.1)],[(26,3.2,6.2)],W,bev=.3 if q==0 else 0); b.boxes([(0,-70,1.6)],[(18,20,7.)],W2,bev=.3 if q==0 else 0); b.cols.append(('box',(0,-60.6,3.1),(26,3.2,6.2),0))
    if q<2:
        b.boxes([(s*4.2,-58.95,2.1) for s in(1,-1)],[(5.4,.16,4.2)],D2,bev=.04); b.boxes([(s*4.2+d,-58.86,2.1) for s in(1,-1) for d in(-1.3,0,1.3)],[(.06,.04,3.9)],DK); b.boxes([(0,-58.9,5.75)],[(24,.1,.12)],CYA)
        q==0 and (plate(b,q,(0,-58.9,4.85),pi/2,8.,.6,'label','Spoke lifts. Staff only.'),[b.boxes([(s*8.4,-58.86,1.45)],[(.24,.06,.34)],'EMIT_ff5a40_2') for s in(1,-1)])
def roofpass(b,q,Q,xs,w,d,m,**k): [SN.arch(b,x,Q,w,d,m,**k) for x in xs]
def lampsround(b,q):
    for x in(-116,-92,-70,70,92,116):
        for s in(1,-1): lamp(b,q,x,s*56.5,0,-s*pi/2)
# ================================================================================================ ENERGY OBSERVATION
def watch(q):
    b=Big(f'DKW_{q}',41); hull(b,q); floor(b,q); lampsround(b,q); n=(26,12,5)[q]
    # roof: two wings of slats like those of the collectors outside, on tall blades
    for s in(1,-1):
        for x in np.linspace(-44,44,5): Q=SN.smooth_([(19.7,0),(19.4,9),(19.2,18),(20.6,24),(24.5,28)],(16,8,4)[q]); SN.arch(b,x,Q*A(s,1),1.1,A(*np.linspace(1.5,.5,len(Q))),W); b.cols.append(('box',(x,s*20.3,4),(1.2,1.8,8),0))
        u=np.linspace(0,1,(13,7,3)[q]); Y=(26-29.5*u); Zz=24.4+6.2*np.sin(u*pi*.62)-.4*u; Zz=Zz-Zz[-1]+31.2
        for x0 in np.linspace(-47,47,(17,9,3)[q]): e=np.column_stack([np.full(len(u),x0),s*Y,Zz]); b.rods(e[:-1],e[1:],.16,W,6 if q==0 else 4)
        if q<2:
            m=(46,16)[q]; X=(np.arange(m)+.5)*94/m-47; uu=np.linspace(.03,.97,(20,8)[q]); yy=np.interp(uu,u,Y); zz=np.interp(uu,u,Zz); tl=np.gradient(zz,uu)/np.gradient(yy,uu)
            for y,z,t in zip(yy,zz,tl): b.boxes([(0,s*y,z+.22)],[(94.6,(1.06 if q==0 else 2.6),.05)],SOLP,R=[Rx(s*math.atan(t)+.28*s)]); q==0 and b.boxes([(0,s*(y-.5),z+.10)],[(94.6,.05,.10)],W2)
        else: b.sheet(np.stack([np.column_stack([np.full(len(u),x),s*Y,Zz]) for x in(-47,47)]),SOLP,None,True,to=(0,0,99))
    b.boxes([(0,0,31.4)],[(95,1.6,.5)],W,bev=.1 if q==0 else 0); q<2 and b.boxes([(x,s*9,28.6) for x in np.linspace(-42,42,8) for s in(1,-1)],[(7,.2,.08)],WHT)
    for x in(-36,-12,12,36): q==0 and bulb(b,(x,0,27))
    # THE GALLERY: a drum of glass at the outer edge, stepped floor, the state of the net on a ring of screens
    c=(90,34); r=24.; m=(48,24,10)[q]; C=ngon(m,r,c,pi/m); sl=pi/m
    with b.at((*c,0)):
        an=np.arange(m)*2*pi/m; door=[i for i in range(m) if abs((an[i]+pi/m-1.5*pi+pi)%(2*pi)-pi)<2*pi/m*1.05]
        for i in range(m):
            a0,a1=an[i],an[(i+1)%m] or 2*pi; p0,p1=[(r*math.cos(a),r*math.sin(a)) for a in(a0,a1)]; gap=q==0 and i in door
            b.sheet(A([(*p0,3.0 if gap else .3),(*p0,11.5)],[(*p1,3.0 if gap else .3),(*p1,11.5)]),GL,None,False); gap or b.col(((p0[0]+p1[0])/2,(p0[1]+p1[1])/2,3),(2*r*math.sin(pi/m)+.05,.25,6),Rz((a0+a1)/2+pi/2)); q<2 and not gap and b.boxes([((p0[0]+p1[0])/2,(p0[1]+p1[1])/2,.15)],[(2*r*math.sin(pi/m),.35,.3)],W2,R=[Rz((a0+a1)/2+pi/2)])
        q<2 and b.rods([(r*math.cos(a),r*math.sin(a),0) for a in an[::(1 if q==0 else 2)]],[(r*math.cos(a),r*math.sin(a),11.6) for a in an[::(1 if q==0 else 2)]],.10,W,6)
        b.lathe([(r+1.8,11.4),(r+2.4,12.0),(r+1.6,12.7),(r-5,13.9),(9,15.4),(8.6,15.6),(8.6,16.4),(0,17.2)],W,m,sharp=True); b.lathe([(r+1.8,11.4),(r-.6,11.3),(9,13.2),(8.,14.6),(0,14.8)],LIN,m,sharp=False,flip=True); q<2 and [b.lathe([(R_+.12,z_),(R_-.12,z_)],WHT,m,flip=True) for R_,z_ in((20,11.42),(15,11.98),(10.4,12.9))]
        b.lathe([(r-.2,.02),(0,.02)],STD,m)
        if q<2:
            # three steps down to the middle, open towards the door
            for i,(R0,h) in enumerate(((20.5,.45),(17.2,.30),(14.0,.15))):
                R1=(17.2,14.,11.)[i]; b.lathe([(R0+.02,0),(R0+.02,h),(R1,h),(R1,0)],WD,48 if q==0 else 20,(0,0,0),None,-pi/2+.55,1.5*pi-.55); 
                for t in np.linspace(-pi/2+.65,1.5*pi-.65,16): b.col(((R0+R1)/2*math.cos(t),(R0+R1)/2*math.sin(t),h/2),(R0-R1,2*(R0+R1)/2*math.sin((2*pi-1.3)/32)*1.06,h),Rz(t))
                q==0 and b.lathe([(R1+.02,h-.06),(R1+.02,h-.03)],WRM,48,(0,0,0),None,-pi/2+.55,1.5*pi-.55)
            # a table of the whole net: 24 collectors round the city, drawn anew all the time
            b.lathe([(3.4,0),(3.1,.5),(3.6,.9),(3.6,.98),(3.35,1.0)],W2,40,sharp=True); b.lathe([(3.35,.985),(0,.985)],DK,40); b.lathe([(3.62,.92),(3.62,.95)],CYA,40); b.cols.append(('prism',ngon(16,3.6),0,1.))
        if q==0:
            fx(b,'net',(0,0,1.0),0.,3.2)
            for t in(pi/2-.95,pi/2-.32,pi/2+.32,pi/2+.95): 
                with b.at((21.6*math.cos(t),21.6*math.sin(t),.0),Rz(t+pi)): b.rods([(0,-3.2,0),(0,3.2,0)],[(0,-3.2,6.6),(0,3.2,6.6)],.07,MT,6); plate(b,q,(.1,0,5.2),0,6.2,2.5,'grid',int(round((t-pi/2+.95)/.64)))
            for R_,N_,a0 in((18.8,9,.78),(15.6,7,.85)):
                for t in np.linspace(-pi/2+a0,1.5*pi-a0,N_): seats(b,q,(R_*math.cos(t),R_*math.sin(t),(.45 if R_>17 else .30)),t+pi,3)
            for t in(-pi/2+.8,.15,pi-.15,1.5*pi-.8):
                with b.at((7.4*math.cos(t),7.4*math.sin(t),0),Rz(t)): desk(b,q,(0,0,0),0.,2.6,DK,STO); fx(b,'use',(.95,0,0),pi,'grid'); b.boxes([(-.1,0,1.24)],[(.03,.7,.36)],DK,bev=.01,R=[Rz(0)]); fx(b,'scr',(-.08,0,1.24),0.,'grid1',.64,.32); npc(b,(-1.0,.2,0),0.,'desk')
            for x,y in((9,-17),(-9,-17)): bulb(b,(x,y,6.))
            for t in np.arange(8)*pi/4: bulb(b,(12*math.cos(t),12*math.sin(t),9.5))
            plate(b,q,(0,-r-.35,3.75),-pi/2,7.6,.72,'label','Energy Observation'); [sdoor(b,q,(s*1.55,-r+.0,0),-pi/2,2.4,2.8) for s in(0,)]
            for i,(x,y) in enumerate(((4,-14),(-6,-11),(5,5.5),(-5.2,3),(0,8.6),(12,-3),(-12,2))): npc(b,(x,y,0),i*1.1,'walk')
    # telescopes along the edge that looks out, benches between them
    for i,x in enumerate((-112,-98,-84,-30,-10,10,30)):
        if q<2:
            with b.at((x,57.6,0),Rz(pi/2)): b.lathe([(.42,0),(.40,.06),(.13,.16),(.10,1.22),(.16,1.30),(0,1.32)],W2,16); b.rod((-.62,0,1.46),(.70,0,1.62),.15,W,14); b.rod((.70,0,1.62),(.86,0,1.64),.19,DK,14); b.rod((-.62,0,1.46),(-.78,0,1.44),.07,DK,10); b.boxes([(0,s*.19,1.44) for s in(1,-1)],[(.16,.05,.42)],STL,bev=.01); b.cols.append(('box',tuple(tp(b,(0,0,.7))),(.6,.6,1.4),0)); q==0 and (fx(b,'use',(-1.15,0,0),0.,'scope',i),b.boxes([(-.2,0,1.13)],[(.02,.34,.16)],DK),fx(b,'scr',(-.215,0,1.13),pi,'label',.32,.14,'LOOK'))
        q==0 and bench(b,x+7,55.5,0,-pi/2 if False else pi)
    # PERIHELION: a bar with a roof of its own at the other end
    with b.at((-90,36,0)):
        R0=rr(42,24,8,6 if q==0 else 2); slab(b,R0,5.2,5.75,W,W2,smooth=False); q<2 and [b.poly(np.column_stack([off(R0,-.4),np.full(len(R0),5.18)]),WDK,True)]; I=off(R0,-2.4)
        for x in(-15,-5,5,15):
            for y in(-7.6,7.6): b.rod((x,y,0),(x*1.06,y*1.12,5.2),.16,W,8); b.col((x,y,1.5),(.35,.35,3))
        b.poly(np.column_stack([R0,np.full(len(R0),.015)]),WD)
        if q==0:
            cafe(b,q,(0,-6.2,0),pi/2,8.,'Perihelion'); [dine(b,q,(x,y,.015),i*.9,(2,4,3)[i%3],.42,(TEA,OCH)[i%2]) for i,(x,y) in enumerate(((-17,-4),(-12,-1),(-17,4),(-10,5),(-4,6.5),(3,6.),(9.5,4.6),(16.5,3.5),(12,-1.),(17,-5)))]; [bulb(b,(x,y,4.4)) for x in(-13,0,13) for y in(-2,6)]; plate(b,q,(0,-12.15,5.48),-pi/2,6.,.5,'label','Perihelion'); [pend(b,q,(x,y,5.1),1.6) for x in(-16,-8,8,16) for y in(0,6)]; sofa(b,q,(-19,0,.015),0.,2.4); sofa(b,q,(19,0,.015),pi,2.4)
        elif q==1: b.boxes([(0,-6,1.5)],[(9,3,3)],WDK)
    # beds that keep the ends green
    for x in(-90,90):
        for dx in(-14,0,14): bed(b,q,rr(10,7,2.4,5,(x+dx,-40)),0.); tree(x+dx-2,-40,.42,(0,2,1)[int(dx/14)],.85); tree(x+dx+2.4,-39.4,.42,1,.8); [tree(x+dx+u,-40+v,.42,4,.9) for u,v in((-4,1.6),(0,-2),(4,1.4))]
    if q==0: [bench(b,x+dx,-35,0,0 if False else 0) for x in(-90,90) for dx in(-7,7)]; [npc(b,(x,y,0),i*1.9,'walk') for i,(x,y) in enumerate(((-104,54),(-60,50),(-20,52),(20,46),(62,20),(70,-30),(-70,-24),(-100,-30),(54,54),(118,20)))]
    return b
# ================================================================================================ AXIS TRANSFER HUB
def axis(q):
    b=Big(f'DKA_{q}',42); hull(b,q); c=(90,34); rc=22.; floor(b,q,[ngon((40,20,10)[q],rc,c)]); lampsround(b,q)
    # the vault of picture 04: dark ribs as broad as a house front, glass between, rows of cyan windows in their flanks
    ZQ=[(22.6,0),(22.4,7),(21.6,14),(19.8,20.5),(16.2,26.6),(10.6,31.2),(4.6,33.4),(0,33.8)]; Q=SN.both(SN.smooth_(ZQ,(20,10,5)[q])); k=len(Q)
    for i,x in enumerate(np.linspace(-44,44,5)):
        SN.arch(b,x,Q,5.2,2.6,RIB); q<2 and [SN.arch(b,x+e*2.75,Q*A(1.012,1.01),.5,1.7,RIB2) for e in(1,-1)]; q<2 and SN.arch(b,x,Q*A(.985,.99),1.2,.3,W2); b.cols+=[('box',(x,s*23.8,4),(5.6,2.8,8),0) for s in(1,-1)]
        if q==0:
            d=nrm(np.gradient(Q,axis=0)); 
            for j in range(3,k-3,1):
                p=Q[j]; nn=A(-d[j,1],d[j,0]); nn=nn*np.sign(nn@(p-A(0,14))); o=p+nn*1.3
                if j%2: b.boxes([(x+e*3.02,*o) for e in(1,-1)],[(.08,1.3,.5)],CYW if (i+j)%5 else WHT,R=[Rx(math.atan2(d[j,1],d[j,0]))]*2)
    S=Q[1:-1]
    for x0,x1 in zip(np.linspace(-44,44,5)[:-1]+3.0,np.linspace(-44,44,5)[1:]-3.0): b.sheet(np.stack([np.column_stack([np.full(len(S),x),S*A(1.03,1.03)]) for x in(x0,x1)]),GL,None,True,away=((x0+x1)/2,0,12)); q<2 and [b.rods([(x0,*(S[j]*A(1.03,1.03)))],[(x1,*(S[j]*A(1.03,1.03)))],.09,W2,6 if q==0 else 4) for j in range(0,len(S),(2 if q==0 else 3))]; q<2 and b.boxes([((x0+x1)/2,s*13,30.4) for s in(1,-1)],[(12,.24,.1)],WHT)
    if q==0: [bulb(b,(x,0,27)) for x in(-33,-11,11,33)]
    # THE FLOAT COURT: a round pit with soft walls; no field in its floor, so one weighs here what the turning alone gives: a seventh
    n=(40,20,10)[q]
    with b.at((*c,0)):
        b.lathe([(rc,0),(rc,-2.6),(rc-1.2,-3.0),(0,-3.0)],'PLAIN_2a7f86_.9',n,flip=True,sharp=True); K=ngon(40,rc); b.cols+=[('flat',K,-3.0)]; [b.col(((rc+.3)*math.cos(t),(rc+.3)*math.sin(t),-1.6),(.6,2*rc*math.sin(pi/40)*1.1,3.2),Rz(t)) for t in(np.arange(40)+.5)*2*pi/40]
        b.lathe([(rc+.9,0),(rc+.9,.42),(rc+.1,.42),(rc,.0)],'PLAIN_f0b13c_.8',n); 
        if q<2:
            r=b.r; m=(52,20)[q]
            for i in range(m): t=i*2*pi/m; b.boxes([((rc-.12)*math.cos(t),(rc-.12)*math.sin(t),-1.35)],[(.22,2*rc*math.sin(pi/m)-.12,2.3)],('PLAIN_f0b13c_.85','PLAIN_2a7f86_.85','PLAIN_e8e2d4_.85')[i%3],R=[Rz(t)],bev=.08 if q==0 else 0)
            for t in np.arange(12)*pi/6: b.rod(((rc+1.6)*math.cos(t),(rc+1.6)*math.sin(t),0),((rc+3.2)*math.cos(t),(rc+3.2)*math.sin(t),17.),.17,W,8,.09)
            for z,R_ in((5.7,rc+2.1),(11.3,rc+2.65),(17,rc+3.2)): e=np.column_stack([ngon(48,R_),np.full(48,z)]); b.rods(e,np.roll(e,-1,0),.05,MT,4)
            NT=ngon(48,1.); lo,hi=NT*(rc+1.65),NT*(rc+3.2); 
            if q==0: # a net all round, so nobody flies off the deck
                for i in range(48):
                    for s in(1,-1): j=(i+3*s)%48; b.rods([(*lo[i],.4)],[(*hi[j],17.)],.012,W2,3)
        b.cols+=[]; [b.col(((rc+2.6)*math.cos(t),(rc+2.6)*math.sin(t),9.),(.3,2*(rc+2.6)*math.sin(pi/24)*1.05,16.) if abs((t-1.5*pi+pi)%(2*pi)-pi)>.2 else (.3,.4,16.),Rz(t)) for t in(np.arange(24)+.5)*2*pi/24]
        # hoops to jump through, rings to hang on, beams to land on
        for i,(x,y,z,a) in enumerate(((-9,0,2.2,0),(-3,7,5.2,.9),(6,8,8.2,2.2),(11,-1,5.6,-1.3),(3,-9,9.6,.4))):
            n_=(28,14,8)[q]; t=np.arange(n_)*2*pi/n_; R_=Rz(a); e=np.array([R_@A(0,1.55*math.cos(u),1.55*math.sin(u)) for u in t])+A(x,y,z); b.rods(e,np.roll(e,-1,0),.10,'EMIT_ffb54a_2' if i%2 else CYA,8 if q==0 else 4); q==0 and (b.rod(tuple(e.max(0)*A(0,0,1)+A(x,y,0)),(x,y,17.4),.018,MT,4),fx(b,'hoop',(x,y,z),a,i))
        for i,(x,y,z,l) in enumerate(((-13,-7,-.4,5),(14,8,1.6,5),(0,14,3.6,6),(-12,9,6.0,4.6))):
            with b.at((x,y,z),Rz(i*1.1)): b.boxes([(0,0,0)],[(l,1.5,.5)],'PLAIN_e8e2d4_.8',bev=.16 if q==0 else 0); b.col((0,0,0),(l,1.5,.5),Rz(i*1.1)) if False else b.col((0,0,0),(l,1.5,.5)); q<2 and b.rods([(s*l*.42,0,.2) for s in(1,-1)],[(s*l*.42,0,17.2-z) for s in(1,-1)],.025,MT,4)
        # stairs in and out
        for t in(1.5*pi,.5*pi):
            with b.at((rc*math.cos(t),rc*math.sin(t),0),Rz(t+pi)):
                for i in range(15): b.boxes([(-.9+.30*i+.4,0,-.2*(i+.5)-.02-(3.0-.2*(i+.5))/2+.0)],[(.32,3.4,3.0-.2*(i+.5))],'PLAIN_e8e2d4_.8'); 
                b.cols.append((tp(b,(0,0,0))[0]*0+1,)) if False else None; ca=math.atan2(3.0,4.5); b.col((1.75,0,-1.72),(5.6,3.4,.30),Ry(ca)); b.col((-.9,0,.0-.15),(2.,3.4,.3))
        if q==0:
            with b.at((0,-rc-4.6,0),Rz(-pi/2)): b.boxes([(0,0,1.7)],[(.4,4.6,3.4)],W2,bev=.06); plate(b,q,(.24,0,2.2),0,4.2,1.8,'float'); b.col((0,0,1.7),(.4,4.6,3.4))
            [npc(b,(x,y,-3.),i,'walk') for i,(x,y) in enumerate(())]; [bulb(b,(x,y,15)) for x in(-10,10) for y in(-10,10)]
    # THE STILL LOUNGE: long chairs under open sky, from which one sees the whole city at once
    with b.at((-90,34,0)):
        E=ell(28,17,(48,20,10)[q]); b.poly(np.column_stack([E,np.full(len(E),.02)]),WD); q<2 and ring(b,off(E,0),off(E,.5),.03,WRM)
        if q==0:
            for i in range(14): t=i*2*pi/14; x,y=19*math.cos(t),10.5*math.sin(t); a=math.atan2(y,x)+pi; b.at; couch(b,q,(x,y,.02),a)
            with b.at((0,0,0)): b.lathe([(2.6,0),(2.5,.5),(1.9,.62),(1.8,.4)],W2,32,sharp=True); b.lathe([(1.86,.5),(0,.5)],WA,32); b.cols.append(('prism',ngon(16,2.6),0,.6)); tree(0,0,.3,2,.7) if False else None; b.lathe([(.5,.1),(.35,1.4),(.8,2.6),(.2,3.8),(.0,3.9)],BRS,24)
            [bulb(b,(x,0,5)) for x in(-14,14)]; plate(b,q,(0,-19.2,1.5),-pi/2,3.4,.42,'label','Still Lounge. Lie down and look up.'); b.boxes([(0,-19.16,.7)],[(3.6,.08,1.4)],W2,bev=.02); b.col((0,-19.1,.9),(3.6,.2,1.8))
    # the wheel that tells how heavy one is at every height
    with b.at((-90,-36,0)):
        b.lathe([(7,0),(6.8,.5),(3,.9),(2.6,1.0)],CC,(40,16,8)[q],sharp=True); b.cols.append(('prism',ngon(12,6.8),0,.9)); n_=(64,28,12)[q]
        with b.at((0,0,9.2)):
            t=np.arange(n_)*2*pi/n_; e=np.column_stack([7.6*np.cos(t),t*0,7.6*np.sin(t)]); b.rods(e,np.roll(e,-1,0),.34,W,10 if q==0 else 5); e2=e*A(.62,1,.62); q<2 and b.rods(e2,np.roll(e2,-1,0),.18,BRS,8); q<2 and b.rods(np.zeros((8,3)),e[::n_//8][:8],.10,W2,6); b.lathe([(0,-.7),(1.1,-.6),(1.1,.6),(0,.7)],BRS,24,(0,0,0),Rx(pi/2)); [b.rod((s*2.4,0,-8.4),(0,s*.0,0),.34,D2,8) for s in(1,-1)]
        if q==0: plate(b,q,(0,7.4,1.5),pi/2,4.4,1.5,'weight'); b.boxes([(0,7.34,.8)],[(4.6,.08,1.6)],W2,bev=.02); b.col((0,7.3,1.1),(4.6,.2,2.2))
    for dx in(-14,0,14): bed(b,q,rr(10,7,2.4,5,(90+dx,-40)),0.); tree(90+dx-2,-40,.42,(3,2,3)[int(dx/14)],.8); tree(90+dx+2.4,-39.4,.42,3,.75); [tree(90+dx+u,-40+v,.42,4,.9) for u,v in((-4,1.6),(0,-2),(4,1.4))]
    if q==0: [bench(b,90+dx,-35,0,0) for dx in(-7,7)]; [npc(b,(x,y,0),i*1.7,'walk') for i,(x,y) in enumerate(((-60,50),(-20,52),(20,46),(62,20),(70,-30),(-70,-24),(-104,-44),(56,54),(116,8),(-116,-8),(-86,14),(-98,12)))]
    return b
# ================================================================================================ UPPER GARDENS
def garden(q):
    b=Big(f'DKG_{q}',43); hull(b,q); floor(b,q,[rr(46,24,9,8 if q==0 else 3,(-88,37))],'MEGA_b5a68c_.8_0_p',()); lampsround(b,q); m=(1,2,4)[q]
    # roof: a lattice of bent timber with glass in it, creepers on the ribs
    ZQ=[(20.6,0),(20.5,6),(20.0,13),(18.2,20),(14.4,25.6),(8.4,29.2),(0,30.4)]; Q=SN.both(SN.smooth_(ZQ,(17,9,5)[q])); k=len(Q); n=(16,8,4)[q]; X=np.linspace(-47,47,n+1)
    if q<2:
        for i in range(n):
            for s in(1,-1):
                for j in range(k-1):
                    a,b_=((i,i+1) if s>0 else (i+1,i)); f0,f1=j/(k-1)*3,(j+1)/(k-1)*3; tri=lambda f:abs((f%2)-1); x0,x1=X[a]+(X[b_]-X[a])*tri(f0),X[a]+(X[b_]-X[a])*tri(f1); b.rod((x0,*Q[j]),(x1,*Q[j+1]),.17 if q==0 else .24,TIM,6 if q==0 else 4)
        for j in range(0,k,(2 if q==0 else 2)): b.rod((-47,*Q[j]),(47,*Q[j]),.11,TIM,5)
    b.sheet(np.stack([np.column_stack([np.full(k-4,x),Q[2:-2]*A(1.01,1.01)+A(0,.1)]) for x in(-47.2,47.2)]),GL,None,True,away=(0,0,12)); [SN.arch(b,x,Q*A(1.0,1.0),1.1,.9,TIM) for x in(-46.6,46.6)]; b.cols+=[('box',(x,s*20.8,3),(.8,1.2,6),0) for x in X[::2 if q==0 else 1] for s in(1,-1)]; b.boxes([(0,s*20.8,.35) for s in(1,-1)],[(95,1.4,.7)],CC,bev=.06 if q==0 else 0)
    if q==0:
        g=np.random.default_rng(9)
        for x in X[1:-1:2]:
            for s in(1,-1): 
                for z in np.arange(.8,15,.26): r_=g.uniform(.10,.24); h_=g.uniform(0,2*pi); b.lathe([(0,-r_),(r_,-.1*r_),(r_*.8,.5*r_),(0,r_)],VG,5,(x+.34*math.cos(h_)*(1-z/22)+(x>0)*0,s*(20.7+.30*math.sin(h_)),z),sharp=False)
        [bulb(b,(x,0,25)) for x in(-33,-11,11,33)]
    q<2 and b.boxes([(x,s*10,26.4) for x in np.linspace(-40,40,6) for s in(1,-1)],[(9,.2,.08)],WRM)
    # the lily water with a path of stones over it
    pl=rr(46,24,9,8 if q==0 else 3,(-88,37)); 
    if q<2: sunk(b,q,pl,0.,1.0)
    else: b.poly(np.column_stack([pl,np.full(len(pl),-.05)]),WA)
    if q==0: b.cols+=[('prism',pl,-1.2,-1.0)] if False else [('flat',pl,-.62)]
    st=[(-88+18*math.sin(t*1.5)*.55,25.4+23.2*t) for t in np.linspace(.03,.97,17)]
    for i,(x,y) in enumerate(st): b.lathe([(.78,-.7),(.80,.02),(.72,.08),(0,.09)],CC,(12,7,5)[q],(x,y,0),Rz(i)); b.cols.append(('box',(x,y,-.31),(1.4,1.4,.8),0))
    if q<2:
        g=np.random.default_rng(3); 
        for i in range((70,18)[q]):
            x,y=-88+g.uniform(-20,20),37+g.uniform(-10,10)
            if min(math.dist((x,y),e) for e in st)<1.4: continue
            r=g.uniform(.25,.55)*(1 if q==0 else 1.8); a=g.uniform(0,6); t=a+np.linspace(.25,2*pi-.1,9); b.add(np.vstack([[x,y,-.085],np.column_stack([x+r*np.cos(t),y+r*np.sin(t),np.full(9,-.08)])]),[[0,j,j+1] for j in range(1,9)],np.zeros((10,2)),'PLAIN_3f6b3a_.6'); q==0 and i%5==0 and [b.lathe([(0,-.08),(.10*(1-.25*j),.0+.05*j),(.12*(1-.3*j),.10+.05*j)],'PLAIN_f1c9d6_.6',7,(x+.1,y,0),Rz(j)) for j in range(3)]
    # hills with paths between them: rings of beds, one on the other
    H_=[(90,37,26,18,4),(112,-18,13,20,3),(74,-42,20,13,3),(-112,-20,13,22,3),(-74,-43,22,12,3)]
    for u,(cx,cy,rx,ry,lv) in enumerate(H_):
        for l in range(lv):
            f=1-l*.27; Pp=ell(rx*f,ry*f,(36,18,8)[q],(cx,cy),0,2.4); h=.62; bed(b,q,Pp,l*h,h,CC,LW if l%2==0 else VG,.35); q<2 or None
            g=np.random.default_rng(u*10+l); c=int(9*f+3)
            for i in range(c):
                t=(i+g.uniform(.2,.8))*2*pi/c; rr_=.5*(f+max(0,f-.27)) if l<lv-1 else f*.55; tree(cx+rx*rr_*math.cos(t)*.98,cy+ry*rr_*math.sin(t)*.98,(l+1)*h-.12,(4,0,1,4,2)[(i+l)%5] if (i%2 or l) else 4,float(g.uniform(.62,.98)))
            if q==0:
                for i in range(40): t=g.uniform(0,2*pi); rr_=g.uniform(max(0,f-.24),f-.05); x,y,z=cx+rx*rr_*math.cos(t),cy+ry*rr_*math.sin(t),(l+1)*h-.12; b.lathe([(0,.0),(.10,.16),(.06,.24),(0,.26)],('PLAIN_f4d35e_.7','PLAIN_e07a5f_.7','PLAIN_c9b1ff_.7','PLAIN_f7f3ea_.7')[(u+i)%4],5,(x,y,z+g.uniform(0,.12)),sharp=False)
    # SLOW LEAF: a round tea house of timber and glass
    with b.at((-60 if False else 58,49,0)): pass
    with b.at((0,51.0,0)):
        E=rr(34,15,5,6 if q==0 else 2); b.poly(np.column_stack([E,np.full(len(E),.03)]),WD); T=off(E,1.6); b.add(np.vstack([np.column_stack([T,np.full(len(T),4.3)]),np.column_stack([off(E,-4.6),np.full(len(E),6.6)])]),[[i,(i+1)%len(T),(i+1)%len(T)+len(T),i+len(T)] for i in range(len(T))],np.vstack([T,off(E,-4.6)]),'MEGA_5d4a3a_.8_0_r'); U_=off(E,-4.6); b.poly(np.column_stack([U_,np.full(len(U_),6.6)]),RF); b.poly(np.column_stack([T,np.full(len(T),4.28)]),WD,True)
        for x in(-14,-7,0,7,14):
            for y in(-6.4,6.4): b.boxes([(x,y,2.15)],[(.26,.26,4.3)],TIM); b.col((x,y,1.5),(.3,.3,3.))
        if q<2: b.sheet(A([(-16.4,6.9,.2),(-16.4,6.9,4.2)],[(16.4,6.9,.2),(16.4,6.9,4.2)]),GL,None,False); b.col((0,6.9,1.5),(33,.2,3)); b.boxes([(x,6.9,2.2) for x in np.linspace(-16,16,17)],[(.09,.09,4.2)],TIM)
        if q==0:
            cafe(b,q,(-11.2,2.6,.03),-pi/2,6.4,'Slow Leaf'); [dine(b,q,(x,y,.03),i*1.1,(2,3,2)[i%3],.40,(TEA,'PLAIN_6d7f4f_.8')[i%2]) for i,(x,y) in enumerate(((-3.4,3.6),(1.4,3.6),(6.2,3.6),(11,3.6),(-1.,-2.6),(4.,-2.8),(9.,-2.6),(14,-1.)))]; [pend(b,q,(x,y,4.2),1.1) for x in(-3,2,7,12) for y in(-2.6,3.6)]; plate(b,q,(0,-9.2,3.95),-pi/2,4.4,.42,'label','Slow Leaf'); [bulb(b,(x,0,3.6)) for x in(-10,0,10)]
    # a walk under arches of roses
    for i,x in enumerate(np.linspace(54,122,(18,9,4)[q])):
        t=np.linspace(0,pi,(12,7,4)[q]); e=np.column_stack([np.full(len(t),x),12.5+2.1*np.cos(t),2.0*np.sin(t)**.6*1.0+1.1*np.minimum(1,np.sin(t)*3)]); b.rods(e[:-1],e[1:],.05 if q==0 else .1,DK,5)
        if q==0:
            g=np.random.default_rng(i)
            for j in range(16): u=g.uniform(.05,pi-.05); b.lathe([(0,-.22),(.24,-.05),(.2,.12),(0,.2)],VG if j%3 else ('PLAIN_e8798b_.8','PLAIN_f3e3d3_.8')[i%2],5,(x+g.uniform(-.7,.7),12.5+2.15*math.cos(u),2.0*math.sin(u)**.6+1.1*min(1,math.sin(u)*3)),sharp=False)
    if q==0:
        [bench(b,x,y,0,a) for x,y,a in((66,15.8,0),(82,15.8,0),(98,15.8,0),(-66,22.6,0),(-88,22.4,0),(-108,22.6,0),(-92,-24,0),(92,-24,0))]
        [npc(b,(x,y,0),i*1.3,'walk') for i,(x,y) in enumerate(((60,12.5),(76,12.4),(96,12.6),(118,13),(-60,22),(-88,20),(-116,30),(-90,-26),(92,-24),(60,-20),(-54,52),(30,44),(-30,45)))]; [bulb(b,(x,12.5,3.0)) for x in(60,76,92,108)]
    return b
def stat(q): b=SN.base(q); b.name=f'DST_{q}'; return b
want=next((a[2:] for a in sys.argv if a.startswith('k=')),'SWAG')
for nm,fn,key in(('DST',stat,'S'),('DKW',watch,'W'),('DKA',axis,'A'),('DKG',garden,'G')):
    if key not in want: continue
    for q in((0,) if arg('shot') and not arg('far') else (0,1,2)):
        TREES.clear(); q or LAMPS.clear(); keep={k:list(v) for k,v in FX.items()}; q or FX.clear(); b=fn(q)
        if q==0: T0=[list(t) for t in TREES]; col=list(b.cols); BOOK[nm]={'t':T0,'l':[list(l) for l in LAMPS],'fx':{k:list(v) for k,v in FX.items()}}
        else: lumps(b,q,T0)
        b.cols=[]; OUT.append(b.build())
        if q==0: c=cmesh(nm,col); c.hide_render=True; OUT.append(c)
if arg('shot'):
    S_=dict(sun=(50,0,35),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.0); [setattr(o,'hide_render',o.name.startswith('COL') or (arg('far') and not o.name.endswith(next(a[4:] for a in sys.argv if a.startswith('lod='))))) for o in OUT]
    if arg('cull'): cullview()
    C={'a':((-190,170,90),(0,0,6),30),'b':((-150,190,-60),(0,0,-4),30),'c':((52,2,1.8),(92,40,5),17),'d':((-50,24,1.8),(-90,40,2),17),'e':((-40,8.,P+1.7),(-6,7.6,P+3.5),17),'f':((90,20,1.8),(90,52,4),16),'g':((-60,-52,14),(20,10,12),20),'h':((0,34,1.8),(0,56,2.4),18)}
    for v in next((a[2:] for a in sys.argv if a.startswith('v=')),'a'): render(SCR+f'/dk{want[-1]}_{v}.jpg',*C[v],(1100,620),24,**S_)
else: save('decks',BOOK); bake_ao([o for o in OUT if not o.name.startswith('COL') and o.name[-2:] in('_0','_1')],24,8.); export('hel_decks',OUT)
