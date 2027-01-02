"""CANAL GARDENS, after picture 05: the round court house with its open roof court, the low house at the water with a pale brim and a pyramid of glass, and on the quay the boat house with its jetty. Block 84 by 100 m.
Middle at sector 101, 90 m towards the ships; +y looks at the Long Water. CNT the houses, CNM the quay and the canal of this sector (its middle 90 m along +y), CN00.. the rooms, SCW DRM MOB turn by themselves, MIN the launch one can take out.
canal.py [shot v=abc] -> raw/hel_canal.glb, src/helion/canal.json"""
from hp import *
from hr import *
reset(); Z=[.02,5.85,23.6]; C0=A(-12.,-13.); L0=A(19.5,27.); RO=24.4; RA=7.8; RC=17.
PAV='MEGA_b9b4a8_.75_0_p'; TER='MEGA_cfc9bd_.24_0_z'; SLA='MEGA_4a4d50_.25_0_z'; OAK='MEGA_a98f72_.42_0_o'; STEEL='MEGA_dfe3e4_.4_.1_w'; BRZ=BRZ_; CRP='PLAIN_46555c_.95'; BRK='BLD_b9a894_5f7f88_3.4_3.6_s'; FALL='MEGA_7fa0a6_.1_0_f'; HUL=['PLAIN_2f6f86_.35','PLAIN_b8452f_.38','PLAIN_e3ded0_.4','PLAIN_3f6b4a_.38']
def circ(r,n,c=C0,a=0.): return ngon(n,r,c,a)
def seg(P): return [(P[i],P[(i+1)%len(P)]) for i in range(len(P))]
def pol(r,a,c=C0): return (c[0]+r*math.cos(a),c[1]+r*math.sin(a))
def crail(b,q,c,r,z,n,skip=lambda a:False):
    P=circ(r,n,c)
    for i,(p,s) in enumerate(seg(P)): a=(i+.5)/n*2*pi; skip(a) or rl(b,q,tuple(p),tuple(s),z)
def hp_(h): return h if area(h)>0 else h[::-1]
LF=[(C0[0]-1.7,C0[1]-11.6),(C0[0]+1.7,C0[1]-11.6)]; LH=[hp_(rect(2.6,2.56,(x,y-.02))) for x,y in LF]; STW=(C0[0]+12.2,C0[0]+15.,C0[1]-6.2,C0[1]+6.4); STH=A((STW[0],STW[2]),(STW[1],STW[2]),(STW[1],STW[3]),(STW[0],STW[3]))
LOW=lambda n,d=0.: ell(19.4+d,15.6+d,n,L0,p=2.7); SL=(L0[0]-14.6,L0[0]-12.,L0[1]-6.2,L0[1]+6.4); SLH=A((SL[0],SL[2]),(SL[1],SL[2]),(SL[1],SL[3]),(SL[0],SL[3])); VOID=lambda n: ell(7.,5.6,n,L0,p=2.4)
def shell(q):
    b=Big(f'CNT_{q}',91); n=(60,24,12)[q]; BL=A((-42,-50),(42,-50),(42,50),(-42,50)); PIT=circ(8.2,n)
    if q==2: b.poly(np.column_stack([BL,np.full(4,.02)]),PAV)
    else: slabh(b,BL,[PIT],.02,.5,PAV,W2)
    # ------------------------------------------------ the round house
    O=circ(RO,n); O2=circ(RO+.7,n)
    if q==2: wall(b,O,.02,29,BRK,None,True)
    else:
        hole(b,circ(RO-.1,n),[PIT],.032,SLA); ring(b,circ(8.2,n),circ(8.7,n),.05,BRZ); N=24; G_=circ(RO-.5,N,a=pi/N)
        front=lambda a: math.sin(a)>-.30 # glass towards the water, a wall behind
        for i,(p,s) in enumerate(seg(G_)):
            a=(i+1)/N*2*pi+pi/N-pi/N; a=math.atan2(*( ((p+s)/2-C0)[::-1])); door_=abs(wr(a-pi/2))<.14 or abs(wr(a-.30))<.14
            L_=np.linalg.norm(s-p)
            if front(a): glasswall(b,q,tuple(p),tuple(s),.02,5.3,L_/3,2,STEEL,.12,cut=[(L_/2-1.45,L_/2+1.45,2.9)] if door_ else ()); glasswall(b,q,tuple(p),tuple(s),Z[1],11.15,L_/3,1,STEEL,.11)
            else: m=(p+s)/2; ang=math.atan2(s[1]-p[1],s[0]-p[0]); [b.boxes([(m[0],m[1],(z0+z1)/2)],[(L_+.05,.3,z1-z0)],W,R=[Rz(ang)]) for z0,z1 in((.02,5.3),(Z[1],11.15))]; b.col((m[0],m[1],5.6),(L_,.35,11.2),Rz(ang))
            if door_: sdoor(b,q,(*((p+s)/2),.02),a,2.6,2.7)
        slabh(b,O2,[circ(RA,n)]+LH+[hp_(STH)],Z[1],.55,OAK,LIN); slabh(b,O2,[circ(RA,n)]+LH,11.65,.5,RF,LIN); well(b,*STW,Z[1],'xXy')
        stair(b,q,((STW[0]+STW[1])/2,STW[2]+.2,Z[0]),pi/2,Z[1]-Z[0],2.5); [lift(b,q,(x,y,Z[0]),pi/2,Z,['Pump hall','Ring Gallery','Roof court'],3.2) for x,y in LF]
        crail(b,q,C0,RA+.25,Z[1],32); crail(b,q,C0,8.9,Z[0],32)
        for a in np.arange(12)*pi/6+pi/12: # round pillars
            x,y=pol(20.4,a); b.rod((x,y,0),(x,y,11.2),.30,CC,(20,9)[q]); b.col((x,y,1.5),(.6,.6,3.)); b.col((x,y,Z[1]+1.5),(.6,.6,3.)); q==0 and b.lathe([(.46,0),(.46,.12),(.33,.16)],DK,20,(x,y,.03))
        # the drum above, let to studios, and the shaft of light through its middle
        wall(b,O,11.65,28.8,BRK,None,True); ledges(b,O,np.arange(11.9,28.,3.6),.55,.34,W); q==0 and fins(b,circ(RO,36),11.9,28.4,CC,8,.34,.6,1)
        wall(b,circ(RA,n)[::-1],11.15,Z[2]-.5,F5,None,True); ledg=[ (z) for z in np.arange(12.4,23,2.7)]; [ringrod_(b,(*C0,z),RA-.12,.05,BRZ,n) for z in ledg]
        # the roof court
        slabh(b,circ(RC+.1,n),[circ(4.6,n)]+LH,Z[2],.5,TER,LIN); wall(b,circ(RC,n)[::-1],Z[2],29.4,F1,None,True); [b.col((*((p+s)/2),Z[2]+1.6),(np.linalg.norm(s-p),.3,3.2),Rz(math.atan2(s[1]-p[1],s[0]-p[0]))) for p,s in seg(circ(RC,32))]; fins(b,circ(RC,48)[::-1],Z[2]+.1,29.5,W,3,.12,.45,1)
        b.lathe([(RC-.35,29.5),(RC-.2,30.5),(RC+1.2,31.1),(RO+1.2,30.2),(RO+2.7,29.2),(RO+2.5,28.6),(RO-.2,28.5),(RC-.35,29.3)],W,n,(*C0,0.),sharp=False); k=(40,16)[q]; b.boxes([(*pol(21.6,a),30.95) for a in np.arange(k)*2*pi/k],[(4.4,.9,.10)],'GLASS_dark',R=[Rz(a)@Ry(.13) for a in np.arange(k)*2*pi/k]); q==0 and b.boxes([(*pol(RC-.42,a),29.42) for a in np.arange(48)*pi/24],[(.05,1.6,.05)],WHT,R=[Rz(a) for a in np.arange(48)*pi/24])
        ring(b,circ(4.6,n),circ(5.2,n),Z[2]+.5,W2); wall(b,circ(5.2,n),Z[2],Z[2]+.5,W2); b.poly(np.column_stack([circ(4.6,n),np.full(n,Z[2]+.44)]),GL); b.rods([(*pol(4.6,a),Z[2]+.40) for a in np.arange(4)*pi/4],[(*pol(4.6,a+pi),Z[2]+.40) for a in np.arange(4)*pi/4],.06,BRZ,6); b.cols.append(('prism',circ(5.2,20),Z[2]-.4,Z[2]+.5))
        # the white box in which the lifts arrive
        x,y=C0[0],C0[1]-11.6; b.boxes([(x,y-1.55,Z[2]+1.9),(x-3.3,y-.1,Z[2]+1.9),(x+3.3,y-.1,Z[2]+1.9)],[(6.9,.3,3.8),(.3,3.2,3.8),(.3,3.2,3.8)],W,bev=.03); b.boxes([(x,y-.1,Z[2]+3.92)],[(7.4,3.8,.24)],W,bev=.05); b.col((x,y-1.55,Z[2]+1.5),(6.9,.3,3.)); [b.col((x+s*3.3,y-.1,Z[2]+1.5),(.3,3.2,3.)) for s in(1,-1)]
    # the long wing behind it, with its rounded ends
    WG=rr(76,11.5,5.,(7,3,1)[q],(-3.,-43.8)); wall(b,WG,.02,4.6,'MEGA_7c756b_.7_0_c',None,False); b.cols.append(('prism',WG,0,8)); wall(b,WG,4.6,25.4,BRK,None,True); q<2 and ledges(b,WG,np.arange(4.7,25,3.6),.42,.34,CC); crown(b,q,WG,25.4,seed=4)
    if q==0: [sgn(b,(x,-37.9,3.6),(1,0,0),(0,1,0),2.2,.5,'let') for x in()]
    # ------------------------------------------------ the low house: a pale brim over two bands of glass, the pyramid on top
    n=(56,24,12)[q]; E=LOW(n); R1=LOW(n,3.3); R0=LOW(n,2.7); Q_=VOID(n)
    if q==2: wall(b,E,.02,10.9,F4,None,True)
    else:
        b.poly(np.column_stack([E,np.full(n,.032)]),OAK); M=LOW(28)
        for i,(p,s) in enumerate(seg(M)):
            m=(p+s)/2; a=math.atan2(m[1]-L0[1],m[0]-L0[0]); back=math.sin(a)<-.80; L_=np.linalg.norm(s-p); d_=i in(6,7,13,0); ang=math.atan2(s[1]-p[1],s[0]-p[0])
            if back: [b.boxes([(m[0],m[1],(z0+z1)/2)],[(L_+.05,.3,z1-z0)],'MEGA_6a4f36_.5_0_o',R=[Rz(ang)]) for z0,z1 in((.02,5.3),(Z[1],10.5))]; b.col((m[0],m[1],5.3),(L_,.35,10.6),Rz(ang)); continue
            dr=i in(5,8); glasswall(b,q,tuple(p),tuple(s),.02,5.3,L_/2,2,BRZ,.12,cut=[(L_/2-1.35,L_/2+1.35,2.8)] if dr and L_>2.9 else ()); glasswall(b,q,tuple(p),tuple(s),Z[1],10.5,L_/2,1,BRZ,.11); dr and L_>2.9 and sdoor(b,q,(*m,.02),ang-pi/2,2.4,2.6)
        slabh(b,LOW(n,.6),[hp_(Q_),hp_(SLH)],Z[1],.55,OAK,WLT,BRZ); well(b,*SL,Z[1],'xXy'); stair(b,q,((SL[0]+SL[1])/2,SL[2]+.2,Z[0]),pi/2,Z[1]-Z[0],2.3); lift(b,q,(L0[0]-9.6,L0[1]-9.6,Z[0]),pi/2,Z[:2],['Low Water','High Water'],3.2,True) if False else None
        for p,s in seg(VOID(24)): rl(b,q,tuple(p),tuple(s),Z[1])
    K=VOID(n); T=A(*L0,18.6) # the roof: thin at the brim, rising to the foot of the glass
    k=len(R1); rng=[[i,(i+1)%k,(i+1)%k+k,i+k] for i in range(k)]; lay=lambda X,z: np.column_stack([X,np.full(len(X),z)])
    for X,z0,Y,z1,m,f in((R0,10.5,R1,10.95,W,1),(R1,10.95,R1,11.25,W,1),(R1,11.25,LOW(n,-2.),12.3,W,1),(LOW(n,-2.),12.3,K,12.9,W,1)): band(b,lay(X,z0),lay(Y,z1),m,True,away=(*L0,(z0+z1)/2-9*f))
    band(b,lay(LOW(n,-.2),10.5),lay(R0,10.5),WLT,False,away=(*L0,90.)); wall(b,K,12.9,13.4,W2,None,True)
    P4=[A(L0[0]+sx*7.4,L0[1]+sy*6.,13.4) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; b.add(P4+[T],[[0,1,4],[1,2,4],[2,3,4],[3,0,4]],[(0,0),(15,0),(15,12),(0,12),(7,9)],F1 if q==2 else GL); ring(b,K,A(*[p[:2] for p in P4]),13.4,W2) if False else None
    if q<2:
        h_=LOW(n,-.35); band(b,lay(h_,10.5),lay(K,10.7),LIN,False,away=(*L0,90.)); wall(b,K[::-1],10.7,13.4,LIN,None,True) # the ceiling and the shaft up to the glass
        b.rods([P4[i] for i in range(4)]*2,[T]*4+[P4[(i+1)%4] for i in range(4)],.15,W,8); m_=(5,2)[q]
        for i in range(4):
            a,c=P4[i],P4[(i+1)%4]
            for j in range(1,m_+1): t=j/(m_+1); b.rod(a+(T-a)*t,c+(T-c)*t,.045,STEEL,6); b.rod(a+(c-a)*t,a+(c-a)*t+(T-(a+c)/2)*(1-abs(2*t-1))*1.0 if False else a+(c-a)*t+((a+(T-a)*min(t,1-t)*2+(c-a)*(t-min(t,1-t)))-(a+(c-a)*t)),.045,STEEL,6)
        b.poly(np.column_stack([A(*[p[:2] for p in P4]),np.full(4,13.38)]),LIN,True) if False else None
    # ------------------------------------------------ the gardens between them
    for P,t_ in((rr(17,26,4,(4,2,1)[q],(31.,-20.)),[(31,-28,2),(35,-22,0),(28,-18,1),(33,-12,1),(27,-26,3)]),(rr(9,20,3.5,(4,2,1)[q],(-35.,26.)),[(-35,20,1),(-36,27,0),(-34,33,2)]),(rr(12,6,2.5,(4,2,1)[q],(-16.,33.)),[(-19,33,3),(-13,33.5,1)])): bed(b,q,P,.02,.5); [tree(x,y,.5,k_,1.) for x,y,k_ in t_]
    pool(b,q,rr(13,6,2.5,(4,2,1)[q],(-17.,42.)),.02); [tree(x,y,.02,k_,s) for x,y,k_,s in((-39.,8.,1,.9),(-39.,-4.,1,.9),(39.,4.,0,.9),(39.,-38.,2,.8),(-27.,46.5,1,.8),(-38.,45.,0,.9))]
    if q<2:
        [lamp(b,q,x,y,.02,a) for x,y,a in((-6.,46.,pi/2),(-26.,38.,0.),(20.,5.,pi/2),(38.5,-4.,pi),(-38.5,14.,0.))]; [bench(b,x,y,.02,a) for x,y,a in((-9.,37.6,pi),(-16.,28.4,0.),(21.,-22.,pi/2),(21.,-14.,pi/2),(-29.,24.,-pi/2),(-29.,29.,-pi/2))]
        for x,y in((-30.4,47.),(41.,47.)): b.rod((x,y,0),(x,y,27.),.16,W,10,.05); b.rods([(x,y,23.),(x,y,19.)],[(x+1.9,y,23.3),(x-1.5,y,19.2)],.03,W,5); b.col((x,y,1.4),(.4,.4,2.8))
    return b
def ringrod_(b,c,r,t,m,n): u=np.linspace(0,2*pi,n+1); P=np.column_stack([c[0]+r*np.cos(u),c[1]+r*np.sin(u),np.full(n+1,c[2])]); b.rods(P[:-1],P[1:],t,m,6)
def band(b,X,Y,m,smooth=True,**k): X,Y=np.vstack([X,X[:1]]),np.vstack([Y,Y[:1]]); b.sheet(np.stack([X,Y],0),m,None,smooth,**k)
def wr(a): return (a+pi)%(2*pi)-pi
# ------------------------------------------------ the quay and the canal
HS=96.342/2; WY=90.
def quay(b,q):
    """the middle strip of this sector: the canal 34 m wide, a promenade on each side, the boat house and its jetty on ours"""
    w=17.; L=2*HS; y0=WY; JX0,JX1=4.,34.; flat_=lambda x0,x1,y_0,y_1,z,m: b.poly([(x0,y_0,z),(x1,y_0,z),(x1,y_1,z),(x0,y_1,z)],m)
    for s in(1,-1): # s -1 is our side
        a,c=sorted((y0+s*w,y0+s*40)); flat_(-HS,HS,a,c,0.,PV); quaywall(b,q,-HS,HS,y0+s*w,s,((-HS,-HS+6),(HS-6,HS))+(((-4.5,35.),) if s<0 else ()),9+s); b.cols.append(('box',(0,y0+s*28.5,-.5),(L+.1,23.05,1.),0))
        gap=(-3.2,-.6) if s<0 else None
        for x0,x1 in(((-HS,gap[0]),(gap[1],HS)) if gap else ((-HS,HS),)): b.boxes([((x0+x1)/2,y0+s*(w+.35),.08)],[(x1-x0,.7,.34)],W2,bev=.04 if q==0 else 0)
        q<2 and b.boxes([(0,y0+s*(w-.22),-1.42)],[(L,.44,.22)],CD)
        for i,x in enumerate(np.linspace(-HS+8,HS-8,8)):
            if s<0 and 3<x<33: continue
            k=s*(23.5 if i%2 else 34); tree(x,y0+k,.1,1 if i%3 else 0,1.+.12*((i*5)%3-1))
            if q==0: P=ell(1.15,1.15,16,(x,y0+k)); ring(b,off(P,-.12),P,.03,DK); b.poly(np.column_stack([off(P,-.12),np.full(16,.02)]),'MEGA_4a3c2c_.95_0_v'); tree(x+.4,y0+k,.02,4,.55)
        for x0,x1 in(((-HS+6.6,-3.4),(-.4,HS-6.6)) if s<0 else ((-HS+6.6,HS-6.6),)): q<2 and rail(b,np.column_stack([np.linspace(x0,x1,2),np.full(2,y0+s*(w+.35))]),.25,closed=False); b.cols.append(('box',((x0+x1)/2,y0+s*(w+.35),.7),(x1-x0,.3,1.5),0))
        if q==0: [lamp(b,q,x,y0+s*19.6,0,s*pi/2) for x in((-36,-12,38) if s<0 else (-36,-12,12,36))]; [bench(b,x,y0+s*21.4,0,pi if s<0 else 0) for x in((-30,-20) if s<0 else (-24,0,24))]
    flat_(-HS,HS,y0-w,y0+w,-1.35,WA); q==0 and flat_(-HS,HS,y0-w,y0+w,-3.4,CD); b.cols.append(('box',(0,y0,-3.9),(L,36,1.),0))
    t=np.linspace(-1,1,17 if q==0 else 7); z=1.75*(1-t*t)+.02
    for e in(-1,1): # half a bridge at each end
        x0,x1=sorted((e*HS,e*(HS-5.6))); Y=y0+t*(w+7); nn=len(t); P=np.stack([np.column_stack([np.full(nn,x0),Y,z]),np.column_stack([np.full(nn,x1),Y,z])],1); b.sheet(P,PD,None,False,flip=True); u=np.stack([np.column_stack([np.full(nn,x0),Y,z-.75+.55*t*t]),np.column_stack([np.full(nn,x1),Y,z-.75+.55*t*t])],1); b.sheet(u,W2,None,True); xs=e*(HS-5.6); f=np.stack([np.column_stack([np.full(nn,xs),Y,z+.14]),np.column_stack([np.full(nn,xs),Y,z-.75+.55*t*t])],1); b.sheet(f,W,None,True,flip=e<0)
        if q<2: R_=np.column_stack([np.full(nn,xs+e*.15),Y,z+.14]); b.rods(R_[:-1]+A(0,0,1.),R_[1:]+A(0,0,1.),.035,MT,5); b.rods(R_,R_+A(0,0,1.),.022,MT,4)
        for i in range(nn-1): zm=(z[i]+z[i+1])/2; sl=math.atan2(z[i+1]-z[i],Y[i+1]-Y[i]); ym=(Y[i]+Y[i+1])/2; b.col(((x0+x1)/2,ym,zm-.2),(5.6,(Y[i+1]-Y[i])/math.cos(sl)+.04,.4),Rx(sl)); b.col((xs+e*.15,ym,zm+.6),(.16,Y[i+1]-Y[i]+.02,1.2))
    if q==2: b.boxes([(16.,y0-28.,2.6)],[(22.,9.,5.2)],'MEGA_6a4f36_.5_0_o'); return
    # THE BOAT HOUSE: six bent frames of oak under a skin of shingles, open to the water
    X0,X1=5.,27.; YA,YB=y0-31.5,y0-19.4; yc=(YA+YB)/2; hw=(YB-YA)/2; kk=(15,7)[q]; u=np.linspace(0,pi,kk); arc=lambda r_,zz=0.: [(yc+(hw+r_)*math.cos(t_)*(1+.0*t_),.1+2.5+(3.1+r_)*math.sin(t_)+zz) for t_ in u]
    for j,x in enumerate(np.linspace(X0+.3,X1-.3,7)):
        P=np.array([(x,y_,z_) for y_,z_ in [(yc+hw,0.)]+arc(0.)+[(yc-hw,0.)]]); b.rods(P[:-1],P[1:],.15,WLT,6); [b.col((x,yc+s*hw,1.3),(.3,.3,2.6)) for s in(1,-1)]; q==0 and b.rod((x,yc-hw*.86,4.15),(x,yc+hw*.86,4.15),.05,WLT,6)
    S_=np.array([[(x,y_,z_) for x in(X0-.9,X1+.9)] for y_,z_ in arc(.22)]); b.sheet(S_,'MEGA_5d6a66_.55_.2_h',None,True,to=(16,yc,40)); S2=np.array([[(x,y_,z_) for x in(X0-.9,X1+.9)] for y_,z_ in arc(.10)]); b.sheet(S2,WLT,None,True,to=(16,yc,0))
    b.boxes([(16.,YA-.06,1.35)],[(X1-X0,.14,2.7)],WDK); b.col((16.,YA,1.5),(X1-X0,.3,3.)); [b.boxes([(x,yc,1.35)],[(.14,hw*2,2.7)],WDK) for x in(X1-.1,)]; b.col((X1-.1,yc,1.5),(.3,hw*2,3.)); flat_(X0-.5,X1+.5,YA,YB,.03,'MEGA_7a5f42_.6_0_o')
    for x in(X1-.1,X0+.1): # the gable: glass between ribs
        P=np.array([(x,y_,z_) for y_,z_ in arc(.05)]); q==0 and [b.rod((x,P[i][1],2.7 if x>10 else 2.9),P[i],.035,DK,5) for i in range(2,kk-2,2)]; b.boxes([(x,yc,2.75)],[(.2,hw*2,.16)],WLT)
    # jetty: a floating deck and the plank down to it, through the gap in the rail
    JZ=-.92; yj=y0-w+2.2; b.boxes([((JX0+JX1)/2,yj,JZ-.10)],[(JX1-JX0,2.9,.2)],'MEGA_8c7355_.65_0_o',bev=.02 if q==0 else 0); b.boxes([((JX0+JX1)/2,yj+s*1.0,JZ-.42) for s in(1,-1)],[(JX1-JX0-.6,.6,.5)],DK,bev=.05 if q==0 else 0); b.col(((JX0+JX1)/2,yj,JZ-.25),(JX1-JX0,2.9,.5)); sl=math.atan2(-JZ,7.)
    b.boxes([(-1.9,y0-w+.85,.06)],[(2.7,2.9,.14)],W2,bev=.03 if q==0 else 0); b.boxes([(-1.9,y0-w+.8,-1.72)],[(2.5,2.7,3.4)],CC); q==0 and b.boxes([(-1.9,y0-w+.8,-1.12)],[(2.56,2.76,.16)],CD); b.col((-1.9,y0-w+.8,-.05),(2.6,2.9,.34)); Lr=math.hypot(5.,JZ); c_=(1.75,yj-.3,JZ/2+.06); R_=Ry(math.atan2(-JZ,5.)); b.boxes([c_],[(Lr+.3,1.5,.10)],WLT,R=[R_]); b.col(tuple(c_),(Lr+.4,1.5,.14),R_); q==0 and b.boxes([(-.6+.35*i,yj-.3,.07+JZ*(i*.35+.1)/5.+.06) for i in range(14)],[(.05,1.45,.02)],DK,R=[R_])
    for s in(1,-1): b.rod((-.7,yj-.3+s*.74,1.05),(4.2,yj-.3+s*.74,JZ+1.05),.028,MT,6); b.rods([(-.7,yj-.3+s*.74,.06),(1.75,yj-.3+s*.74,JZ/2),(4.2,yj-.3+s*.74,JZ)],[(-.7,yj-.3+s*.74,1.05),(1.75,yj-.3+s*.74,JZ/2+1.05),(4.2,yj-.3+s*.74,JZ+1.05)],.025,MT,6); b.col((1.75,yj-.3+s*.78,.4),(5.4,.08,2.6))
    b.rods([(-3.15,y0-w-.2,.1),(-3.15,y0-w+2.,.1)],[(-3.15,y0-w-.2,1.1),(-3.15,y0-w+2.,1.1)],.03,MT,6); b.rod((-3.15,y0-w-.2,1.1),(-3.15,y0-w+2.,1.1),.03,MT,6); b.rod((-3.15,y0-w+2.05,1.1),(-.7,y0-w+2.05+.6,1.1),.03,MT,6); b.col((-3.2,y0-w+.9,.6),(.1,2.6,1.3)); b.col((-2.,y0-w+2.2,.6),(2.4,.1,1.3))
    b.rods([(-.66,y0-w-.2,.1),(-.66,y0-w+.5,.1)],[(-.66,y0-w-.2,1.1),(-.66,y0-w+.5,1.1)],.03,MT,6); b.rods([(-.66,y0-w-.2,1.1),(-.66,y0-w-.2,.6)],[(-.66,yj-1.04,1.1),(-.66,yj-1.04,.6)],.026,MT,6); b.col((-.62,y0-w+.45,.6),(.1,1.5,1.3))
    for x in np.linspace(JX0+1,JX1-1,(6,3)[q]): b.rod((x,yj-1.7,-3.4),(x,yj-1.7,.9),.14,'PLAIN_5b4a36_.85',10,cap=True); b.lathe([(.15,0),(.19,.03),(0,.16)],W2,10,(x,yj-1.7,.9))
    if q: return
    for x in np.linspace(JX0+1.5,JX1-1.5,10): b.lathe([(.10,0),(.05,.05),(.05,.13),(.12,.16),(.12,.20),(0,.21)],DK,10,(x,yj+1.28,JZ)) # bollards
    [b.boxes([(x,yj+1.5,JZ-.12)],[(1.3,.12,.2)],'PLAIN_24282a_.9',bev=.05) for x in np.linspace(JX0+2,JX1-2,12)]
    # inside: hulls on trestles, oars on the wall, rings, the counter
    for i,(x,y_) in enumerate(((10.,yc-3.4),(10.,yc-.6))): hull(b,0,(x,y_,1.05),0.,HUL[(i+1)%4],True); b.rods([(x+s*1.3,y_+t_*.55,.03) for s in(1,-1) for t_ in(1,-1)],[(x+s*1.3,y_+t_*.2,.80) for s in(1,-1) for t_ in(1,-1)],.035,WLT,6); b.col((x,y_,.7),(4.9,1.5,1.4))
    for i in range(9): x=7.+i*.42; b.rod((x,YA+.16,.25),(x,YA+.16,3.),.022,WLT,8); b.boxes([(x,YA+.16,2.62)],[(.15,.02,.7)],[HUL[i%4],CER][i%2],bev=.006)
    for i in range(6): ringo(b,(13.2+i*1.0,YA+.18,2.05),.27,.065,['PLAIN_e8622a_.6',CER][i%2],Rx(pi/2),20)
    for i in range(8): b.boxes([(20.+i*.5,YA+.30,1.5)],[(.40,.16,.62)],['PLAIN_e8862a_.8','PLAIN_d8552a_.8'][i%2],bev=.06); b.rod((20.+i*.5,YA+.1,1.86),(20.+i*.5,YA+.40,1.90),.012,BRS,6)
    desk(b,q,(22.6,yc+1.6,.03),pi/2+.0,3.6,WLT); npc(b,(22.6,yc+.5,.03),pi/2,'desk'); fx(b,'use',(22.6,yc+2.9,.03),-pi/2,'boats'); board(b,q,(22.6,yc-.2,3.5),pi/2,3.0,1.1,'cnal',.5,False,3); label(b,q,(16.,YB+.34,3.2),pi/2,'BOAT HOUSE',5.6,.6,WDK); label(b,q,(22.6,yc+2.0,.7),pi/2,'Take one. Bring it back',2.2,.28,W2)
    [pend(b,q,(x,yc,4.0),1.4,COP) for x in(9.,16.,23.)]; [bulb(b,(x,yc,3.4)) for x in(9.,16.,23.)]; crates(b,q,(25.8,yc-4.,.03),.1,3,4); b.lathe([(.28,0),(.33,.3),(.28,.62),(0,.62)],'PLAIN_6b4a2c_.8',16,(25.8,yc+4.6,.03)); b.col((25.8,yc+4.6,.4),(.6,.6,.8)); coil(b,(12.,yj+.4,JZ)); coil(b,(27.,yj+.2,JZ)); [fx(b,'use',(x,yj+.9,JZ),pi/2,'launch',i) for i,x in enumerate((8.,15.,22.,29.))]
    # opposite: a flight of steps into the water where the ducks come, parasols
    for i in range(8): b.boxes([(20.,y0+w-.2-.34*i,-.09-.17*i)],[(9.,.36,.18)],CC)
    fx(b,'use',(20.,y0+w+1.5,.02),-pi/2,'feed',0); b.lathe([(.16,0),(.17,.9),(.20,.95),(.19,.99),(.14,.97),(.13,.3),(0,.3)],WLT,14,(25.3,y0+w+1.1,.02)); b.col((25.3,y0+w+1.1,.5),(.4,.4,1.))
    for x,v in((-20,29),(-14,31),(-8,28.5),(18,29),(24,31.4),(30,28.6)): dine(b,q,(x,y0+v,0.),.3*x,3,.42,[TEA,OCH,GRV][x%3]); b.rod((x,y0+v,0),(x,y0+v,2.5),.03,WLT,6); b.lathe([(1.5,2.15),(.1,2.62),(0,2.64)],[LIN,'PLAIN_d9a25a_.9'][x%2 if x%2 else 0],10,(x,y0+v,0),sharp=False)
def coil(b,p):
    for i in range(3): u=np.linspace(0,2*pi,17); r=.26-.03*i; P=np.column_stack([p[0]+r*np.cos(u),p[1]+r*np.sin(u),np.full(17,p[2]+.02+.035*i)]); b.rods(P[:-1],P[1:],.018,'PLAIN_cfc3a2_.9',6)
def hull(b,q,c,a,col,over=False):
    """a small clinker built launch, 5.2 m: seven strakes that overlap, ribs, a stem and a transom. over: keel up"""
    n=(21,11,7)[q]; L=5.2; X=np.linspace(-1,1,n); beam=lambda t: .86*np.clip(1-np.maximum(t,0)**2.6,0,1)**.62*np.where(t<0,1-.20*t**2,1.); sheer=lambda t: .50+.16*np.maximum(t,0)**2+.05*t**2; keel=lambda t: -.26+.50*np.clip((t-.62)/.38,0,1)**2.2+.06*np.clip((-t-.5)/.5,0,1)**2
    R=Rz(a)@(Rx(pi) if over else np.eye(3))
    with b.at(c,R):
        S=8 if q==0 else 4; V=np.linspace(0,1,S); P=np.zeros((S,n,3))
        for j,v in enumerate(V): P[j]=np.column_stack([X*L/2,beam(X)*np.sin(v*pi/2)**.72,keel(X)+(sheer(X)-keel(X))*(1-np.cos(v*pi/2))**1.0*1.0])
        for s in(1,-1):
            M=P*A(1,s,1)
            for j in range(S-1):
                lo,hi=M[j].copy(),M[j+1].copy(); lo[:,1]+=s*.016*(j>0); b.sheet(np.stack([lo,hi],0),col if j>0 else CER,None,True,away=(0,0,.35)); b.sheet(np.stack([lo-A(0,s*.022,-.008),hi-A(0,s*.022,-.008)],0),'MEGA_a47c52_.45_0_o',None,True,to=(0,0,.35))
            g=M[-1]; b.rods(g[:-1],g[1:],.028,WDK,6)
            if q==0: [b.rods(M[:-1,i]-A(0,s*.03,-.01),M[1:,i]-A(0,s*.03,-.01),.013,WLT,4) for i in range(2,n-2,2)]
        b.boxes([(-L/2+.01,0,.18)],[(.05,beam(A(-1.))[0]*1.9,.66)],WDK,bev=.02 if q==0 else 0); k_=np.column_stack([X*L/2,0*X,keel(X)-.02]); b.rods(k_[:-1],k_[1:],.03,WDK,6)
        if over: return
        b.boxes([(0,0,-.05)],[(L*.74,1.16,.04)],'MEGA_9a7752_.6_0_o'); b.boxes([(x,0,.20) for x in(-1.65,-.35,1.0)],[(.34,1.52,.05),(.30,1.62,.05),(.30,1.36,.05)],WLT,bev=.012); b.boxes([(x,0,.26) for x in(-1.65,-.35,1.0)],[(.32,1.1,.07)],[TEA,OCH,TEA],bev=.03) if False else [b.boxes([(x,0,.26)],[(.32,1.1,.07)],m,bev=.03 if q==0 else 0) for x,m in((-1.65,TEA),(-.35,OCH),(1.0,TEA))]
        b.lathe([(.05,0),(.075,.04),(.075,.20),(.03,.26),(0,.26)],BRS,(14,7)[min(q,1)],(2.25,0,.55)); b.lathe([(.055,.05),(.06,.19)],WRM,(12,6)[min(q,1)],(2.25,0,.55)) # the lamp at the bow
        b.boxes([(-2.72,0,.34)],[(.20,.24,.36)],DK,bev=.05 if q==0 else 0); b.rod((-2.74,0,.2),(-2.78,0,-.52),.035,MT,8); b.rod((-2.96,0,-.50),(-2.60,0,-.50),.07,DK,10,cap=True); q==0 and [b.boxes([(-3.0,.10*math.cos(t),-.50+.10*math.sin(t))],[(.02,.20,.07)],BRS,R=[Rx(t)@Ry(.5)]) for t in np.arange(3)*2*pi/3]
        b.boxes([(-2.28,0,.56)],[(.86,.045,.05)],WLT,bev=.01 if q==0 else 0); q==0 and (b.rod((-1.9,-.04,.56),(-1.9,.16,.56),.02,RSE,8),b.boxes([(-.9,.48,.02)],[(.36,.22,.12)],'PLAIN_8a6a3a_.85',bev=.03),b.rods([(s*1.9,t*.66,.50) for s in(1,-1) for t in(1,-1)],[(s*1.9,t*.66,.60) for s in(1,-1) for t in(1,-1)],.02,BRS,6),ringo(b,(1.55,-.02,.16),.22,.05,'PLAIN_e8622a_.6',Rx(.3),18))
# ------------------------------------------------ things that turn
def screw(b,q):
    """a water screw: three blades round a tube, 6.4 m long, its axis is z"""
    L=6.4; n=(121,49,21)[q]; t=np.linspace(0,1,n); b.rod((0,0,-L/2-.5),(0,0,L/2+.6),.24,BRS,(20,9,6)[q],cap=True)
    for k in range(3):
        a=t*2*pi*2.1+k*2*pi/3; z=-L/2+t*L; P=np.stack([np.column_stack([r*np.cos(a),r*np.sin(a),z]) for r in(.24,.56,.90)],0); b.sheet(P,'PLAIN_2f86a8_.3_.35',None,True); b.sheet(P[::-1]-A(0,0,.02),'PLAIN_2f86a8_.3_.35',None,True); E=P[2]; q<2 and b.rods(E[:-1],E[1:],.014,BRS,4)
def drum(b,q):
    """a sieve drum: two wheels, a net of fine steel between them, the scoops; its axis is z"""
    n=(40,16,8)[q]; [ringo(b,(0,0,z),.82,.05,STL,np.eye(3),n) for z in(-1.05,-.35,.35,1.05)]; [b.rods([(0,0,z)]*6,[(.82*math.cos(a),.82*math.sin(a),z) for a in np.arange(6)*pi/3],.022,STL,5) for z in(-1.05,1.05)]; b.rod((0,0,-1.5),(0,0,1.5),.05,BRS,10); q<2 and b.rods([(.82*math.cos(a),.82*math.sin(a),-1.05) for a in np.arange(n)*2*pi/n],[(.82*math.cos(a),.82*math.sin(a),1.05) for a in np.arange(n)*2*pi/n],.010,MT,4); q==0 and [ringo(b,(0,0,z),.82,.008,MT,np.eye(3),n) for z in np.linspace(-1,1,27)]; b.boxes([(.74*math.cos(a),.74*math.sin(a),0) for a in np.arange(8)*pi/4],[(.14,.03,2.)],'PLAIN_2f86a8_.3_.35',R=[Rz(a+.5) for a in np.arange(8)*pi/4])
def mobile(b,q):
    """a thing of wire and plates that hangs in the shaft of light and turns with the air"""
    r=np.random.default_rng(4); b.rod((0,0,-4.2),(0,0,4.6),.012,STL,5)
    for i in range(15):
        a=i*2.4; z=3.9-i*.56; L=1.2+1.9*r.random(); p=A(L*math.cos(a),L*math.sin(a),z-.15); b.rod((-.35*L*math.cos(a),-.35*L*math.sin(a),z),tuple(p),.012,BRS,5); K=[OCH,TEA,CER,'PLAIN_9a3020_.5',RSE][i%5]; s=.26+.30*r.random(); u=np.arange(18)/18*2*pi; E=np.stack([s*np.cos(u)*(1+.3*np.cos(u)),s*.62*np.sin(u),0*u],1)@(Rz(a)@Rx(.35*math.sin(i))).T+p; b.poly(E+A(0,0,.014),K); b.poly(E,K,True); band(b,E,E+A(0,0,.014),K,False,away=tuple(p)); g=-.35*L; b.lathe([(0,-.07),(.07,0),(0,.07)],BRS,10,(g*math.cos(a),g*math.sin(a),z-.04))
def duck(b,q,hen=False):
    """one of the ducks of the Long Water, 52 cm, bill towards +x, the water line at z 0"""
    nu,nv=((15,13),(8,7),(5,5))[q]; C=('PLAIN_8a6f4e_.85','PLAIN_7a5f42_.85','PLAIN_8e7350_.85','PLAIN_6b5238_.85') if hen else ('PLAIN_a9a79f_.8','PLAIN_5b3522_.8','PLAIN_1f5b3c_.35_.25','PLAIN_8f8a80_.8')
    def egg(c,r,m,R=None,cut=0.,tail=0.): u=np.linspace(0,pi,nu); v=np.linspace(0,2*pi,nv); P=np.stack([np.cos(u)[:,None]*np.ones(nv)[None],np.sin(u)[:,None]*np.cos(v)[None],np.sin(u)[:,None]*np.sin(v)[None]],-1)*np.asarray(r); P[...,2]+=tail*np.clip(-P[...,0]/r[0]-.35,0,1)**2; P=P@((np.eye(3) if R is None else R).T)+np.asarray(c); b.sheet(P,m,None,True,away=c)
    egg((-.02,0,.035),(.235,.108,.095),C[0],tail=.17); egg((.115,0,.045),(.115,.096,.085),C[1]); [egg((-.055,s*.078,.075),(.165,.040,.062),C[3],Ry(.10)) for s in(1,-1)]
    egg((.165,0,.135),(.048,.042,.095),C[2] if not hen else C[1],Ry(.22)); egg((.195,0,.225),(.062,.046,.048),C[2]); q<2 and not hen and ringo(b,(.158,0,.118),.047,.009,CER,Ry(.22),12 if q==0 else 8)
    b.boxes([(.275,0,.212)],[(.075,.036,.014)],'PLAIN_d8a52a_.5' if not hen else 'PLAIN_9a6a34_.6',R=[Ry(.10)],bev=.005 if q==0 else 0)
    if q==0: [b.boxes([(.216,s*.042,.238)],[(.011,.006,.011)],'PLAIN_0b0c0e_.2',bev=.002) for s in(1,-1)]; b.boxes([(-.262,0,.150)],[(.06,.05,.012)],C[3],R=[Ry(.7)],bev=.004); [b.boxes([(-.10,s*.112,.078)],[(.07,.004,.026)],'PLAIN_3a56a8_.5',bev=.002) for s in(1,-1)]
# ------------------------------------------------ rooms
cx,cy=C0
def say_(b,q,p,a,k): b.boxes([(p[0],p[1],p[2]+.5)],[(.06,.06,1.)],STL); b.boxes([(p[0],p[1],p[2]+1.04)],[(.30,.44,.04)],W2,R=[Rz(a)@Ry(-.5)]); q==0 and fx(b,'use',(p[0]+.55*math.cos(a),p[1]+.55*math.sin(a),p[2]),a+pi,'plaque',k); b.col((p[0],p[1],p[2]+.5),(.2,.3,1.1))
@shop((cx,cy,2.),30)
def pumps(b,q):
    """the machine that keeps the Long Water clear: three screws in a pit, sieves that turn, lamps, and back into the canal"""
    n=(60,24)[min(q,1)]
    if q==2: return
    z=.02; P=circ(8.2,n); wall(b,P[::-1],-3.4,.03,'MEGA_3b4a50_.5_0_c',None,True); b.poly(np.column_stack([circ(8.2,n),np.full(n,-1.75)]),WA); b.cols.append(('prism',circ(8.2,20),-4.,-1.9)); [ringrod_(b,(cx,cy,z_),8.12,.04,CYA if z_>-.5 else BRZ,n) for z_ in(-.34,-1.2)]
    # the bowl in the middle, on its stem, and the screws that fill it
    b.lathe([(.9,-3.4),(.7,-2.),(.62,.6),(1.2,1.25),(2.05,1.62),(2.15,1.90),(1.98,1.92),(1.85,1.72),(0,1.60)],W,n,(cx,cy,0),sharp=False); b.disc((cx,cy,1.84),1.96,WA,n); 
    for i in range(3):
        a=pi/2+i*2*pi/3+.52; p=A(cx+7.05*math.cos(a),cy+7.05*math.sin(a),-2.35); t=A(cx+1.75*math.cos(a),cy+1.75*math.sin(a),2.02); d=nrm(t-p); m=(p+t)/2; s=nrm(np.cross(d,A(0,0,1))); u=np.cross(s,d); R=np.stack([s,u,d],1); fx(b,'spin',tuple(m),0.,'SCW',-.9,round(math.acos(d[2]),3),round(a-pi/2,3))
        k=(17,7)[q]; w=np.linspace(pi*1.02,pi*1.98,k); T_=np.stack([np.stack([m+s*.96*math.cos(w_)+u*.96*math.sin(w_)+d*v for w_ in w]) for v in np.linspace(-3.25,3.1,9)],0); b.sheet(T_,STEEL,None,True,to=tuple(m+u*3)); b.sheet(T_-u*.05,STEEL,None,True,away=tuple(m+u*3)); [b.rods(E_[:-1],E_[1:],.035,STEEL,6) for E_ in(T_[:,0],T_[:,-1])]
        for v in(-3.1,0.,2.7): c=m+d*v; b.boxes([c-u*1.02],[(2.1,.16,.16)],DK,R=[R]); b.rods([c+s*e*.98 for e in(1,-1)],[A(*(c+s*e*.98)[:2],-3.4) for e in(1,-1)],.06,DK,8)
        b.boxes([t+d*.62+u*.0],[(.62,.62,.80)],['PLAIN_d09a2a_.45_.2','PLAIN_2f86a8_.4_.2','PLAIN_9a3020_.45_.2'][i],R=[R],bev=.06 if q==0 else 0); q==0 and b.boxes([t+d*.62+u*(.33)],[(.44,.03,.5)],DK,R=[R]); b.rod(t+d*1.02,t+d*1.3,.16,STL,14,cap=True)
    # the channel that takes it out of the bowl, over the pit, to the sieves on the left
    xa,xb=cx-15.3,cx-1.9; b.boxes([((xa+xb)/2,cy,1.50)],[(xb-xa,1.1,.06)],STEEL); b.boxes([((xa+xb)/2,cy+s*.55,1.72) for s in(1,-1)],[(xb-xa,.05,.50)],STEEL); b.boxes([((xa+xb)/2,cy,1.74)],[(xb-xa+.2,1.04,.02)],WA); [b.rods([(x,cy+s*.5,0.) for s in(1,-1)],[(x,cy+s*.5,1.5) for s in(1,-1)],.05,DK,8) for x in(cx-9.4,cx-12.6)]; b.col((cx-12.2,cy,.9),(7.,1.2,1.8)); b.rods([(x,cy-.5,1.95) for x in np.linspace(xa,xb,8)],[(x,cy+.5,1.95) for x in np.linspace(xa,xb,8)],.03,STL,5)
    xt=cx-17.3; b.boxes([(cx-15.7,cy,1.50)],[(.9,11.,.06)],STEEL); b.boxes([(cx-15.7+s*.45,cy,1.72) for s in(1,-1)],[(.05,11.,.5)],STEEL); b.boxes([(cx-15.7,cy,1.74)],[(.86,10.96,.02)],WA)
    for j,y_ in enumerate((cy-3.9,cy,cy+3.9)): # three basins of glass with a turning sieve in each
        c=(xt-.1,y_); b.boxes([(c[0],c[1],.20)],[(2.3,3.3,.40)],W2,bev=.03 if q==0 else 0); b.boxes([(c[0],c[1],1.0)],[(2.2,3.2,1.2)],GL,skip=((2,1),(2,-1))); b.boxes([(c[0]+sx*1.1,c[1]+sy*1.6,1.0) for sx in(1,-1) for sy in(1,-1)],[(.07,.07,1.25)],STL); b.boxes([(c[0]+sx*1.1,c[1],1.62) for sx in(1,-1)]+[(c[0],c[1]+sy*1.6,1.62) for sy in(1,-1)],[(.07,3.27,.05)]*2+[(2.27,.07,.05)]*2,STL); b.boxes([(c[0],c[1],1.02)],[(2.14,3.14,.02)],WA); b.col((c[0],c[1],.9),(2.4,3.4,1.8)); fx(b,'spin',(c[0],c[1],1.12),0.,'DRM',.35,1.571,0.); b.boxes([(c[0],c[1]+s*1.42,1.12) for s in(1,-1)],[(.20,.14,.36)],DK); b.boxes([(c[0]+.55,c[1]-1.9,1.25)],[(.5,.4,.5)],['PLAIN_d09a2a_.45_.2','PLAIN_2f86a8_.4_.2','PLAIN_9a3020_.45_.2'][j],bev=.05 if q==0 else 0)
        b.rod((c[0]-1.1,c[1],.55),(c[0]-2.0,c[1],.55),.16,['PLAIN_3f7f6a_.4_.3'][0],(18,8)[q]); b.rod((c[0]-2.0,c[1],.39),(c[0]-2.0,c[1],3.3),.16,'PLAIN_3f7f6a_.4_.3',(18,8)[q],cap=True); [b.rod((c[0]-2.0,c[1],z_-.03),(c[0]-2.0,c[1],z_+.03),.23,STL,(18,8)[q],cap=True) for z_ in(.9,1.9,2.9)]
        if q==0: # a wheel to close it with
            b.rod((c[0]-2.,c[1],1.4),(c[0]-1.7,c[1],1.4),.05,BRS,8); ringo(b,(c[0]-1.68,c[1],1.4),.20,.022,'PLAIN_b8452f_.5',Ry(pi/2),24); b.rods([(c[0]-1.68,c[1],1.4)]*4,[(c[0]-1.68,c[1]+.2*math.cos(a),1.4+.2*math.sin(a)) for a in np.arange(4)*pi/2],.012,'PLAIN_b8452f_.5',5)
    b.rod((xt-2.1,cy-5.6,3.3),(xt-2.1,cy+8.4,3.3),.24,'PLAIN_3f7f6a_.4_.3',(20,9)[q],cap=True); q==0 and b.rods([(xt-2.1,y_,3.5) for y_ in(cy-4.8,cy-1.9,cy+1.9,cy+5.4)],[(xt-2.1,y_,5.2) for y_ in(cy-4.8,cy-1.9,cy+1.9,cy+5.4)],.012,STL,4)
    # the lamps that kill what the sieves let through: thirty glass tubes of cold light
    with b.at((cx-15.2,cy+10.6,0),Rz(.55)):
        b.boxes([(0,0,.2),(0,0,2.5)],[(4.4,1.3,.36),(4.4,1.3,.22)],W2,bev=.04 if q==0 else 0); X_=np.linspace(-1.95,1.95,(14,6)[q]); [b.rods([(x,y_,.38) for x in X_],[(x,y_,2.39) for x in X_],.05,'EMIT_8fb8ff_2.2',8) for y_ in(.34,-.34)]; q==0 and [b.rods([(x,y_,z_) for x in X_],[(x,y_,z_+.10) for x in X_],.07,DK,8) for y_ in(.34,-.34) for z_ in(.38,2.28)]; b.boxes([(0,s*.60,1.4) for s in(1,-1)],[(4.3,.03,1.95)],GL); b.col((0,0,1.3),(4.4,1.3,2.6)); label(b,q,(0,-.67,2.5),-pi/2,'Do not look too long',1.8,.16,DK)
    # the fence of the machine side, the desk from which it is led
    F_=[pol(9.4,pi*.72),pol(15.2,pi*.64),pol(23.2,pi*.64)]; rl(b,q,F_[0],F_[1],.02); rl(b,q,F_[1],F_[2],.02); rl(b,q,pol(9.4,-pi*.70),pol(23.2,-pi*.70),.02)
    d_=A(*pol(12.6,pi*.56),0.02); a_=math.atan2(cy-d_[1],cx-d_[0])
    with b.at(tuple(d_),Rz(a_)):
        b.boxes([(0,0,.42)],[(.7,3.6,.84)],W2,bev=.03 if q==0 else 0); b.boxes([(-.05,0,.90)],[(.95,3.8,.06)],DK,R=[Ry(-.14)],bev=.01 if q==0 else 0); b.col((0,0,.5),(.9,3.8,1.)); q==0 and ([b.boxes([(-.1,-1.2+.24*i,.965)],[(.10,.06,.05)],[OCH,TEA,'PLAIN_b8452f_.5'][i%3],R=[Ry(-.14)],bev=.01) for i in range(6)],[fx(b,'scr',(.40,y_,1.45),pi,'cnal',1.1,.62,0) for y_ in(-1.2,0,1.2)],b.boxes([(.44,y_,1.45) for y_ in(-1.2,0,1.2)],[(.05,1.16,.68)],DK),b.rods([(.44,y_,.9) for y_ in(-1.2,0,1.2)],[(.44,y_,1.15) for y_ in(-1.2,0,1.2)],.03,DK,6)); fx(b,'use',(-.95,0,0),0.,'flow')
    npc(b,pol(12.4,pi*.49)+(.02,),a_,'guide'); [say_(b,q,(*pol(10.,a),.02),a,k) for a,k in((pi*.36,'cscrew'),(pi*.10,'csalt'),(-pi*.12,'cfirst'))]; [bulb(b,(*pol(r_,a),4.4)) for r_,a in((13.,pi),(18.,2.5),(18.,-2.6),(13.,1.6),(13.,.5),(13.,-.5))]; bulb(b,(cx,cy,3.4))
    for r_,nn in((11.6,20),(18.6,30)): q<2 and [b.boxes([(*pol(r_,a),5.16)],[(.09,1.5,.05)],WHT,R=[Rz(a)]) for a in np.arange(nn)*2*pi/nn if not(STW[0]-.6<pol(r_,a)[0]<STW[1]+.6 and STW[2]-.5<pol(r_,a)[1]<STW[3]+.5)]
    fx(b,'spin',(cx,cy,17.2),0.,'MOB',.07,.0,0.); b.rod((cx,cy,21.7),(cx,cy,23.5),.012,STL,5)
@shop((cx+14,cy+4,2.),22)
def foyer(b,q):
    """the front of the house: somebody to ask, seats at the water side, a relief of the canal"""
    if q==2: return
    z=.02; p=pol(17.6,pi*.30); a=pi*.30+pi; desk(b,q,(*p,z),a+pi,4.4,WLT,MRB,.0); npc(b,(p[0]+1.1*math.cos(a+pi),p[1]+1.1*math.sin(a+pi),z),a,'desk') ; fx(b,'use',(p[0]+1.5*math.cos(a),p[1]+1.5*math.sin(a),z),a+pi,'info')
    for a,m,k in((.02,TEA,2),(-.28,SND,1)): x,y=pol(20.3,a); sofa(b,q,(x,y,z),a+pi,2.8,m); x,y=pol(17.9,a); rug(b,q,(x,y,z),a,3.6,3.8,CRP,'PLAIN_5d6f76_.95'); table(b,q,(x,y,z+.016),.5,.40,WLT)
    [palms(b,q,(*pol(21.4,a),z),.7,.6,k,.6) for a,k in((.58,1),(-.14,2),(1.24,2),(1.9,1))]; standlamp(b,q,(*pol(21.2,-.44),z)); vend(b,q,(*pol(21.6,-.80),z),pi*.75)
    # a relief of the Long Water: 1,350 m of it in brass and blue on a slab of slate
    x,y=pol(14.4,pi*.20); 
    with b.at((x,y,z),Rz(pi*.20+pi/2)):
        b.boxes([(0,0,.40)],[(3.,.5,.8)],WDK); b.boxes([(0,0,.86)],[(3.6,1.1,.10)],'PLAIN_26343a_.5',bev=.02 if q==0 else 0); b.boxes([(-.9,0,.915),(.9,0,.915)],[(1.5,.16,.012)]*2,'PLAIN_2f86b8_.15_.3'); b.col((0,0,.5),(3.6,1.1,1.)); b.boxes([(0,0,.94)],[(.22,.20,.07)],BRS); r=np.random.default_rng(8); q==0 and (b.boxes([(u,s*v,.95) for u,s,v in zip(r.uniform(-1.7,1.7,90),np.sign(r.random(90)-.5),r.uniform(.17,.46,90))],[(.05,.05,h) for h in .05+.12*r.random(90)**2],BRS),b.boxes([(u,0,.93) for u in np.linspace(-1.6,1.6,12)],[(.02,.24,.02)],CER))
    [npc(b,(*pol(r_,a),z),a+pi*f,'look') for r_,a,f in((9.6,.75,1.),(9.6,-.2,1.),(16.3,.95,.2))]; label(b,q,(cx,cy+RO+.34,3.6),pi/2,'THE COURT HOUSE',7.,.7,W2); board(b,q,(*pol(15.4,pi*.43),3.9),pi/2,3.6,1.5,'cnal',1.2,True,1); [bulb(b,(*pol(17.,a),4.)) for a in(.1,.9)]
@shop((cx,cy,Z[1]+2.),28)
def ring_(b,q):
    """the Ring Gallery: a walk of pictures round the shaft of light, windows on the water, a table where one can make one"""
    if q==2: return
    z=Z[1]; N=24
    for i in range(N): # large pictures on the blind half
        a=(i+.5)/N*2*pi; 
        if math.sin(a)>-.34 or math.sin(a)<-.97 and False: continue
        x,y=pol(23.0,a); w,h=((3.4,2.5),(2.2,3.0),(4.2,2.2))[i%3]
        with b.at((x,y,z+2.35),Rz(a-pi/2)): b.boxes([(0,.02,0)],[(w+.16,.07,h+.16)],[DK,WD,CER][i%3],bev=.015 if q==0 else 0); b.boxes([(0,-.02,0)],[(w+.02,.02,h+.02)],CER)
        with b.at((x-.045*math.cos(a),y-.045*math.sin(a),z+2.35),Rz(a-pi/2)): figure(b,w*.90,h*.88,31+i) if q==0 else b.boxes([(0,0,0)],[(w*.9,.01,h*.88)],PAL[i%10])
        if q==0: label(b,q,(*pol(22.95,a+.085),z+1.2),a+pi,['Low tide, no moon','What the crane saw','Bread, 06:10','Eleven winters','My mother as a bridge','Blue, then not','A street that bends up','For Oru','Nine ways to hang washing','Weight','The eleventh year','Untitled, sorry'][i%12],.9,.20,W2); b.rod((*pol(22.9,a),z+h/2+2.62),(*pol(22.45,a),z+h/2+2.74),.012,BRS,6); b.boxes([(*pol(22.42,a),z+h/2+2.73)],[(.06,w*.5,.05)],BRS,R=[Rz(a)]); b.boxes([(*pol(22.42,a),z+h/2+2.70)],[(.03,w*.46,.01)],WHT,R=[Rz(a)])
    for i,a in enumerate((-.42*pi,-.62*pi,-.84*pi,-.14*pi)): x,y=pol(17.6,a); bench_s(b,q,(x,y,z),a+pi/2)
    # things on plinths along the windows
    for i,a in enumerate((.10*pi,.27*pi,.50*pi,.73*pi,.90*pi)):
        x,y=pol(18.6,a); b.boxes([(x,y,z+.45)],[(.9,.9,.9)],CER,R=[Rz(a)],bev=.01 if q==0 else 0); b.col((x,y,z+.8),(.95,.95,1.6),Rz(a)); o=(x,y,z+.9); n=(36,14)[q]
        if i==0: [ringo(b,(x,y,z+1.55+.0*k),.55-.09*k,.035,BRS,Rx(.5*k)@Ry(.4*k),n) for k in range(5)]; b.rod(o,(x,y,z+1.05),.04,DK,8)
        elif i==1: b.lathe([(.05,0),(.22,.10),(.34,.34),(.30,.62),(.14,.82),(.10,.98),(.17,1.08),(.15,1.08),(.08,.96)],'PLAIN_2f6f86_.18',n,o,sharp=False)
        elif i==2: t=np.linspace(0,1,(90,30)[q]); P=np.column_stack([x+.42*np.sin(t*2*pi*2)*(1+.2*np.cos(t*6*pi)),y+.42*np.cos(t*2*pi*2)*(1+.2*np.cos(t*6*pi)),z+1.5+.42*np.sin(t*6*pi)]); rope(b,P,.06,CER,(14,6)[q]); b.rod(o,(x,y,z+1.2),.05,DK,8)
        elif i==3: [b.boxes([(x+.16*math.sin(k*1.3),y+.16*math.cos(k*1.3),z+1.02+k*.21)],[(.62-.06*k,.5-.05*k,.20)],['MEGA_7c756b_.7_0_c','PLAIN_8a4b33_.8','MEGA_6c6e70_.7_0_p'][k%3],R=[Rz(k*.5)@Rx(.06*(-1)**k)],bev=.03) for k in range(7)]
        else: hull(b,min(q,1),(x,y,z+1.25),a+.4,'PLAIN_e3ded0_.4') if False else ([b.boxes([(x,y,z+1.1+k*.10)],[(.7*math.cos(k*.16),.10,.035)],WLT,R=[Rz(a+k*.34)],bev=.008) for k in range(13)],b.rod(o,(x,y,z+2.5),.02,BRS,6))
        say_(b,q,(*pol(16.9,a+.09),z),a+pi,'cart'+str(i))
    # the easel: a screen as large as a door on which a picture of one's own grows
    x,y=pol(13.4,.33*pi); a=.33*pi+pi; b.rods([(x+s*.8*math.sin(a),y-s*.8*math.cos(a),z) for s in(1,-1)]+[(x-.7*math.cos(a),y-.7*math.sin(a),z)],[(x,y,z+2.5)]*3,.035,WLT,8); plate(b,q,(x+.12*math.cos(a),y+.12*math.sin(a),z+1.55),a,1.7,1.2,'cnal',2); fx(b,'use',(x+1.2*math.cos(a),y+1.2*math.sin(a),z),a+pi,'easel'); b.col((x,y,z+1.2),(.4,1.5,2.4),Rz(a)); table(b,q,(x+.4*math.cos(a)+1.2*math.sin(a),y+.4*math.sin(a)-1.2*math.cos(a),z),.35,.8,WLT); npc(b,(*pol(12.6,.20*pi),z),.20*pi+pi*.6,'guide')
    for r_,nn in((10.8,18),(16.6,26),(21.4,34)): q<2 and [hoopy(b,q,(*pol(r_,a),z+5.2)) for a in np.arange(nn)*2*pi/nn if not(STW[0]-.6<pol(r_,a)[0]<STW[1]+.6 and STW[2]-.5<pol(r_,a)[1]<STW[3]+.5)]
    [bulb(b,(*pol(17.5,a),z+4.)) for a in np.arange(8)*pi/4]; [npc(b,(*pol(r_,a),z),a+f,'look') for r_,a,f in((20.6,-.35*pi,0.),(20.2,-.56*pi,.2),(20.5,-.80*pi,-.2),(20.9,.6*pi,0.),(16.8,.12*pi,0.),(9.1,.95*pi,pi))]
def bench_s(b,q,p,a):
    with b.at(p,Rz(a)): b.boxes([(0,0,.42)],[(2.6,.62,.14)],'PLAIN_3a2f26_.6',bev=.04 if q==0 else 0); b.boxes([(s*.95,0,.18) for s in(1,-1)],[(.08,.5,.36)],BRZ); b.col((0,0,.25),(2.6,.62,.5)); q==0 and [fx(b,'seat',(x,0,.49),-pi/2*s) for x,s in((-.7,1),(.7,-1))]
def rope(b,P,r,m,n):
    """a closed smooth tube through the points P (the last is the first)"""
    T=np.gradient(P,axis=0); T[0]=T[-1]=P[1]-P[-2]; T/=np.linalg.norm(T,axis=1)[:,None]; N=np.cross(T,A(.31,.52,.79)); N/=np.linalg.norm(N,axis=1)[:,None]; B=np.cross(T,N); u=np.linspace(0,2*pi,n+1); b.sheet(P[:,None]+r*(np.cos(u)[None,:,None]*N[:,None]+np.sin(u)[None,:,None]*B[:,None]),m,None,True,fix=True)
def hoopy(b,q,p): b.lathe([(.10,0),(.13,-.02),(.13,-.14),(.09,-.14),(.08,-.03),(0,-.03)],DK,(14,7)[q],p,flip=True); b.disc((p[0],p[1],p[2]-.05),.08,WHT,10,Rx(pi))
@shop((cx,cy,Z[2]+2.),26)
def court(b,q):
    """the roof court: a round garden under the open air, water, twelve small trees and nothing to buy but tea"""
    if q==2: return
    z=Z[2]
    for i in range(10): # planters along the glass, a bench between every two
        a=.10+i*(2*pi/10)
        if abs(wr(a+pi/2))<.5: continue
        x,y=pol(14.3,a)
        with b.at((x,y,z),Rz(a)): b.boxes([(0,0,.30)],[(1.9,3.,.6)],[CER,'MEGA_7c756b_.7_0_c'][i%2],bev=.05 if q==0 else 0); b.boxes([(0,0,.60)],[(1.7,2.8,.03)],'MEGA_4a3c2c_.95_0_v'); b.col((0,0,.4),(1.9,3.,.9)); q==0 and [leafs(b,(u,v,.60),.34,i*3+j) for j,(u,v) in enumerate(((-.5,-1.),(.45,-.6),(-.4,.1),(.5,.5),(-.35,1.05)))]
        tree(x,y,z+.55,[0,1,3][i%3],.42); x,y=pol(14.9,a+pi/10); i%2==0 and bench(b,x,y,z,a+pi/10-pi/2)
    N=(72,24)[q]; F=lambda r0,r1,a0,a1,m: b.sheet(np.stack([np.stack([[r*math.cos(a)+cx,r*math.sin(a)+cy,z+.006] for a in np.linspace(a0,a1,max(2,int(round((a1-a0)/(2*pi)*N))+1))]) for r in(r0,r1)]),m,None,False,to=(0,0,1)) # the floor: rings and rays of a darker stone
    for r0,r1,m in((5.15,5.40,PV_),(9.30,9.42,PV_),(13.05,13.17,PV_),(15.85,16.1,PV_)): F(r0,r1,0,2*pi,m)
    for i in range(24): a=i*pi/12; r0,r1=((5.4,13.05),(9.42,13.05))[i%2]; c_,s_=math.cos(a),math.sin(a); b.sheet(np.array([[[cx+r*c_-w*s_,cy+r*s_+w*c_,z+.005] for r in(r0,r1)] for w in(-.05,.05)]),PV_,None,False,to=(0,0,1))
    for i in range(12): # lines of small lamps from the ring to the mast of the light well
        a=(i+.5)*pi/6; t=np.linspace(0,1,(13,5)[q]); H=np.column_stack([cx+(5.+12.1*t)*math.cos(a),cy+(5.+12.1*t)*math.sin(a),z+3.5+3.0*t-1.5*np.sin(t*pi)*(1-.35*t)]); b.rods(H[:-1],H[1:],.010,DK,4); [b.lathe([(0,.055),(.04,.04),(.055,0),(.04,-.045),(0,-.06)],'EMIT_ffdfae_6',(8,5)[q],(*p[:2],p[2]-.07)) for p in H[1:-1]]; b.rod((*pol(5.,a),z),(*pol(5.,a),z+3.55),.028,BRZ,8); b.col((*pol(5.,a),z+1.2),(.08,.08,2.4))
    n=(40,16)[q]; pool(b,q,ell(3.2,2.2,n,(cx+8.2,cy+5.4),a=.6),z,.35,W2); [say_(b,q,(*pol(6.4,a),z),a,k) for a,k in((.5*pi,'cmoon'),)]
    # a stand for tea with a round roof, and where one sits with it
    cafe(b,q,(*pol(10.8,pi*.97),z),-.03*pi,4.6,'Open Court',2.4); [dine(b,q,(*pol(r_,a),z),a*3,2+i%2,.42,[TEA,OCH,GRV,RSE][i%4]) for i,(r_,a) in enumerate(((8.2,.80*pi),(11.6,.74*pi),(8.,1.16*pi),(8.6,.63*pi),(11.8,.56*pi),(11.6,-.16*pi),(11.4,-.02*pi),(8.2,-.30*pi),(11.5,-.36*pi),(8.,-.62*pi),(11.7,-.70*pi)))]; [npc(b,(*pol(r_,a),z),a+f,'look') for r_,a,f in((5.9,.3*pi,pi),(15.9,.45*pi,0.),(15.9,-.1*pi,0.))]; [bulb(b,(*pol(12.,a),z+3.4)) for a in(.3,1.6,2.9,-.4)]
lx,ly=L0; PV_='MEGA_8d8a82_.6_0_p'
@shop((lx,ly,2.),24)
def lowwater(b,q):
    """LOW WATER, ground floor: a tree under the pyramid, tables round it, an open kitchen at the back"""
    if q==2: return
    z=.032; n=(40,16)[q]; P=ell(3.4,2.7,n,L0,p=2.4); bed(b,q,P,z,.55,WLT,'MEGA_4a3c2c_.95_0_v',.35); tree(lx,ly,z+.5,1,1.15); q==0 and [leafs(b,(lx+2.6*math.cos(a)*r_,ly+2.*math.sin(a)*r_,z+.52),.42,i) for i,(a,r_) in enumerate(zip(np.arange(26)*2.399,np.sqrt(np.linspace(.12,1.,26))))]; sunk_ring(b,q,z)
    kitchen(b,q,(lx+1.,ly-13.3,z),pi/2,8.,3); cafe(b,q,(lx-10.,ly-10.6,z),pi/2+.0,5.,'Low Water',2.6); [npc(b,(x,y,z),a,'waiter') for x,y,a in((lx+6.6,ly-4.,2.),(lx-5.8,ly+4.6,.5))]; npc(b,(lx-2.9,ly+13.0,z),pi/2,'desk'); b.boxes([(lx-2.9,ly+13.7,z+.55)],[(1.0,.5,1.1)],WLT,bev=.02); b.col((lx-2.9,ly+13.7,z+.55),(1.,.5,1.1))
    T=[(6.9,0.,3),(9.4,5.2,2),(5.4,7.6,3),(0.,8.6,3),(-5.8,7.2,2),(12.8,.6,3),(13.4,6.4,2),(9.2,10.6,3),(3.6,12.2,2),(-8.6,10.6,2),(10.2,-5.,3),(14.4,-4.6,2),(6.,-6.6,3),(10.2,-9.4,2),(-7.2,1.6,2),(1.6,-7.8,2),(-3.4,-6.6,3),(13.,-8.6,2)]
    for i,(u,v,k) in enumerate(T): dine(b,q,(lx+u,ly+v,z),.7*i,k,.45,[GRV,TEA,OCH,RSE][i%4]); pend(b,q,(lx+u,ly+v,z+2.35),2.4,COP if i%2 else BRS)
    [greens(b,q,(lx+u,ly+v,z),a,2.6,1.5,i+5) for i,(u,v,a) in enumerate(((7.8,3.,.6),(2.6,10.2,1.9),(11.4,-2.4,-.3)))]; [rug(b,q,(lx+u,ly+v,z),a,3.,3.,CRP,'PLAIN_8a7a5a_.95') for u,v,a in((6.9,0.,0.),(5.4,7.6,.4),(0.,8.6,0.),(12.8,.6,.2),(9.2,10.6,.5),(-3.4,-6.6,.3))]
    [standlamp(b,q,(lx+u,ly+v,z)) for u,v in((16.6,2.),(-10.,7.6))]; sofa(b,q,(lx-10.4,ly+5.2,z),-.5,2.4,GRV); [bulb(b,(lx+u,ly+v,z+3.6)) for u,v in((8,5),(8,-5),(-6,7),(0,-9),(-9,-7),(0,11),(14,0))]
    q<2 and [b.boxes([(lx+u,ly-9.9,5.22)],[(.09,1.8,.05)],WRM) for u in np.arange(-4,10,1.6)]; say_(b,q,(lx+4.4,ly-3.4,z),-.6,'ctree')
def sunk_ring(b,q,z): n=(44,18)[q]; A_=ell(4.1,3.4,n,L0,p=2.4); B_=ell(4.9,4.2,n,L0,p=2.4); ring(b,A_,B_,z+.012,'PLAIN_16303a_.05_.1'); [b.sweep([(0,0),(.10,0),(.10,.06),(0,.06)],np.column_stack([np.vstack([X,X[:1]]),np.full(n+1,z)]),np.tile(A(1,0,0),(n+1,1)),np.tile(A(0,0,1),(n+1,1)),BRZ) for X in()]
@shop((lx,ly,Z[1]+2.),24)
def highwater(b,q):
    """the upper floor: the bar, low chairs at the slanting light, the whole canal behind the glass"""
    if q==2: return
    z=Z[1]; cafe(b,q,(lx+4.,ly-11.8,z),pi/2,6.,'High Water',2.6)
    for i,(u,v,a) in enumerate(((15.2,3.,pi),(12.4,9.4,pi*1.2),(4.4,12.9,-pi/2),(-4.4,12.9,-pi/2),(15.,-4.4,pi*.92))): sofa(b,q,(lx+u,ly+v,z),a,2.5,[GRV,TEA,SND,RSE,GRV][i]); c,s=math.cos(a),math.sin(a); table(b,q,(lx+u+1.5*c,ly+v+1.5*s,z),.42,.42,WLT); rug(b,q,(lx+u+1.1*c,ly+v+1.1*s,z),a,3.4,3.4,[CRP,'PLAIN_6a3a36_.95','PLAIN_3c4f46_.95'][i%3],'PLAIN_8a7a5a_.95')
    [dine(b,q,(lx+u,ly+v,z),.5*i,2,.38,[TEA,OCH][i%2]) for i,(u,v) in enumerate(((9.2,0.),(8.6,5.),(0.,7.6),(-7.8,8.4),(9.,-5.),(4.8,8.4),(-4.,9.6),(-8.6,3.8),(9.6,-8.6),(6.2,-7.2),(11.6,-2.6),(-8.8,-2.6)))]; [greens(b,q,(lx+u,ly+v,z),a,2.8,1.35,i+21) for i,(u,v,a) in enumerate(((12.,3.2,.35),(1.9,11.2,1.75),(-7.,11.8,2.2)))]; [standlamp(b,q,(lx+u,ly+v,z)) for u,v in((16.2,5.4),(6.6,13.2),(-6.6,13.4))]; [palms(b,q,(lx+u,ly+v,z),.6,.55,k,.55) for u,v,k in((16.4,.4,1),(8.6,12.,2),(-11.,9.2,1),(12.2,-9.4,2))]
    q<2 and [b.boxes([(lx+(12.2)*math.cos(a),ly+(9.6)*math.sin(a),10.42)],[(4.6,.10,.06)],WRM,R=[Rz(a)]) for a in np.arange(22)*2*pi/22]; [bulb(b,(lx+11.5*math.cos(a),ly+9.*math.sin(a),z+3.8)) for a in np.arange(6)*pi/3]; [npc(b,(lx+u,ly+v,z),a,'look') for u,v,a in((.4,13.9,pi/2),(-7.5,2.,0.))]; label(b,q,(lx,ly+15.9,4.95),pi/2,'LOW WATER',5.4,.56,W2)
@shop((6.,43.,1.),22)
def terrace(b,q):
    """tables in the open along the quay"""
    if q==2: return
    for i,(x,y) in enumerate(((2.,45.6),(7.,46.6),(12.,46.8),(17.,46.8),(22.,46.8),(27.,46.6),(32.,45.8),(-3.,44.4))): dine(b,q,(x,y,.02),.6*i,2+i%2,.42,[OCH,TEA,GRV][i%3]); b.rod((x,y,.02),(x,y,2.5),.028,WLT,6); b.lathe([(1.5,2.12),(.9,2.42),(.08,2.66),(0,2.68)],[LIN,'PLAIN_2f6f86_.9','PLAIN_d9a25a_.9'][i%3],(12,8)[q],(x,y,.02),sharp=False); b.col((x,y,.4),(.5,.5,.8))
    pumps_out(b,q)
def pumps_out(b,q): # what comes back: a stone lip on the quay side from which clear water falls into the basin in front of the court house
    x=-17.; b.boxes([(x,38.3,1.1)],[(4.6,.7,2.2)],'MEGA_7c756b_.7_0_c',bev=.05 if q==0 else 0); b.boxes([(x,38.8,1.75)],[(3.6,.5,.10)],BRS); P=[np.array([(x+u,38.95+.9*t_,1.74-1.34*t_**2) for u in(-1.7,1.7)]) for t_ in np.linspace(0,1,9)]; b.sheet(np.stack(P),FALL,None,True,away=(x,38,1)); b.sheet(np.stack(P)-A(0,.02,0),FALL,None,True,to=(x,38,1)); b.col((x,38.4,1.1),(4.6,.9,2.2)); say_(b,q,(x+3.4,38.9,.02),pi/2,'cback')
# ------------------------------------------------ the sector of the canal as a piece of its own
_piece=piece
def piece_(nm,fn,q,mid=None,r=0):
    _piece(nm,fn,q,mid,r)
    if nm=='CNT':
        TREES.clear(); LAMPS.clear(); FX.clear(); b=Big(f'CNM_{q}',73); quay(b,q)
        if q==0:
            for k,L in fitfx().items(): BOOK['fx'].setdefault(k,[]).extend(L)
            T0['CNM']=[list(t) for t in TREES]; BOOK['t']+=T0['CNM']; BOOK['l']+=[list(l) for l in LAMPS]; COL.append(fit_(cmesh('CNM',b.cols)))
        else: lumps(b,q,[t for t in T0['CNM'] if t[4]>.4])
        b.cols=[]; OUT.append(fit_(b.build()))
import hp; hp.piece=piece_
house('canal',shell,'CNT','CN',{'a':((62.,150.,62.),(-4,10,8),24,'x'),'b':((26.,98.,3.4),(-2,8,11),17,'x'),'c':((-3.,8.6,1.75),(-20,-16,1.3),16,0),'d':((1.5,-6.,1.75),(-16,-14,1.5),16,0),'e':((-30.,-10.,1.9),(-13,-12,1.2),16,0),'f':((-3.,-24.,Z[1]+1.7),(-22,-33,Z[1]+2.2),16,0),'g':((-14.,6.,Z[1]+1.7),(6,-8,Z[1]+1.4),16,'x'),'h':((-4.,-26.,Z[2]+1.7),(-16,2,Z[2]+1.6),16,'x'),'i':((8.,15.5,1.75),(24,27,2.2),16,0),'j':((6.6,33.,Z[1]+1.7),(26,24,Z[1]+1.9),16,'x'),'k':((-9.,71.,1.75),(20,68,.9),18,'x'),'l':((8.,65.,1.75),(20,61,1.4),16,0),'m':((34.,80.,.4),(8,70,.3),20,'x'),'n':((-40.,105.,30.),(-4,8,16),26,'x')},'cn',arms=True,sun=(50,0,35),extra=(('DUK',duck),('DUH',lambda b,q: duck(b,q,True)),('SCW',screw),('DRM',drum),('MOB',mobile),('MIN',lambda b,q: hull(b,q,(0,0,0),0.,'PLAIN_2f6f86_.35')),('MIR',lambda b,q: hull(b,q,(0,0,0),0.,'PLAIN_b8452f_.38')),('MIW',lambda b,q: hull(b,q,(0,0,0),0.,'PLAIN_e3ded0_.4'))))
