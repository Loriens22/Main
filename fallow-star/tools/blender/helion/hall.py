"""The terminal of Arrival Commons, 92 by 208 m: ground hall, arrivals deck 14.4 m up at the end of the ship's gangway, a roof folded like paper on splayed pillars, the bridge to the station.
Middle at sector 0, 148 m towards the ships; x spinward (the ships lie at +x), y away from the port (the station lies at +y), z up.
hall.py [shot v=a] -> raw/hel_hall.glb, src/helion/hall.json. HAL house, HRF roof, ORR the sculpture in the hall (turned by the game)"""
from hs import *
reset(); OUT=[]; HX,HY=44.,104.; G0=.02; D0=14.4; UP=D0-G0; BOOK={}; NF=12; PF=2*HY/NF; XE=17.
XR=np.array([-55.,-38,-19,0,19,38,56]); ZR=lambda x: 22.5+(np.asarray(x,float)+55)/111*15.5; DP=lambda x: 5.6*(1-np.abs(np.asarray(x,float)/57)**3)+.25; ZV=lambda x: ZR(x)-DP(x)
def fold(y):
    """height of the roof's lower side under the fold at y, as a share 0 valley .. 1 ridge"""
    t=((y+HY)/PF)%1.; return abs(2*t-1)
def top(x,y): return ZV(x)+(ZR(x)-ZV(x))*fold(y)
def tri(b,q,a,mo,mi_,ref):
    """a panel with thickness: mo outside, mi_ inside; ref a point inside the building"""
    a=np.asarray(a,float); u_=nrm(a[1]-a[0]); nn=nrm(np.cross(a[1]-a[0],a[2]-a[0])); nn*=1 if nn@(a.mean(0)-ref)>0 else -1; v_=np.cross(nn,u_); up=nn@np.cross(a[1]-a[0],a[2]-a[0])>0
    if mo==GL: b.add(a,[[0,1,2]] if up else [[2,1,0]],np.stack([(a-a[0])@u_,(a-a[0])@v_],-1),GL); return
    e=[np.linalg.norm(a[(i+1)%3]-a[(i+2)%3]) for i in range(3)]; c=sum(a[i]*e[i] for i in range(3))/sum(e); r=np.linalg.norm(np.cross(a[1]-a[0],a[2]-a[0]))/sum(e); kk=min(.5,.7/r); a2=np.vstack([a,a+(c-a)*kk,a+(c-a)*min(.85,kk*2.4)]); uv=np.stack([(a2-a[0])@u_,(a2-a[0])@v_],-1); f4=[[k0+i,k0+(i+1)%3,k0+3+(i+1)%3,k0+3+i] for k0 in(0,3) for i in range(3)]
    for g_ in(f4,[[6,7,8]]): b.add(a2+nn*.16,[k if up else k[::-1] for k in g_],uv,mo); b.add(a2-nn*.10,[k[::-1] if up else k for k in g_],uv,mi_)
def roof(q):
    b=Big(f'HRF_{q}',41); R=np.column_stack([XR,ZR(XR)]); V=np.column_stack([XR,ZV(XR)]); n=len(XR)
    for k in range(NF):
        y0=-HY+k*PF
        for ya,yb in((y0,y0+PF/2),(y0+PF,y0+PF/2)): # from a ridge down to the valley
            for j in range(n-1):
                r0,r1=A(R[j,0],ya,R[j,1]),A(R[j+1,0],ya,R[j+1,1]); v0,v1=A(V[j,0],yb,V[j,1]),A(V[j+1,0],yb,V[j+1,1]); ref=A((R[j,0]+R[j+1,0])/2,(ya+yb)/2,8); s=(j+k)%2; T=((r0,r1,v0),(r1,v1,v0)) if s else ((r0,r1,v1),(r0,v1,v0))
                inside=abs(XR[j]+XR[j+1])/2<44
                tri(b,q,T[0],GL if inside and q<2 else W,GL,ref); tri(b,q,T[1],W,WLT if inside else W2,ref)
                if q<2: d=(r1,v0) if s else (r0,v1); b.rods([d[0]-A(0,0,.12)],[d[1]-A(0,0,.12)],.12,W,6)
        if q<2: o=np.column_stack([XR,np.full(n,y0+PF/2),ZV(XR)-.22]); b.sweep([(-.22,-.42),(.22,-.42),(.34,.22),(-.34,.22)][::-1],o,np.tile(A(0,1,0),(n,1)),np.tile(A(0,0,1),(n,1)),W,closed=True,low=True)
        if q==0: b.boxes([(x,y0+PF/2,ZV(x)-.67) for x in(-28,-9,9,28)],[(12.5,.10,.05)],WHT,R=[Ry(-math.atan(15.5/111))])
    for k in range(NF+1):
        y=-HY+k*PF; o=np.column_stack([XR,np.full(n,y),ZR(XR)]); 
        if q<2: b.rods(o[:-1],o[1:],.17 if 0<k<NF else .34,W,8 if q==0 else 5)
    # pillars that open into four arms, one pair of rows
    for yc in np.arange(-2.5,2.6,1.)*2*PF:
        for xc in(-30.,31.):
            zt=ZV(xc)-9.5; z0=G0 if xc<0 else 0.
            t=np.linspace(0,1,(9,5,3)[q]); m=(20,10,6)[q]; an=np.linspace(0,2*pi,m+1); r=1.05-.45*t; Z=z0+(zt-z0)*t; w=1+.16*np.cos(4*an); X=np.stack([xc+r[:,None]*np.cos(an)*w,yc+r[:,None]*np.sin(an)*w,np.broadcast_to(Z[:,None],(len(t),m+1))],-1); b.sheet(X,CC,None,True,away=(xc,yc,zt/2)); b.cols.append(('box',(xc,yc,z0+4),(1.8,1.8,8),0)); xc>0 and b.cols.append(('box',(xc,yc,D0+4),(1.5,1.5,8),0)); q==0 and [b.lathe([(1.5,z+.0),(1.5,z+.26),(1.0,z+.36)],DK,28,(xc,yc,0)) for z in((G0,) if xc<0 else (G0,D0))]
            for sx in(1,-1):
                for sy in(1,-1):
                    e=A(xc+sx*9.5,yc+sy*PF/2,ZV(xc+sx*9.5)-.6); p=A(xc,yc,zt-.6); k=(8,4,2)[q]; u=np.linspace(0,1,k+1); C_=p[None]*(1-u[:,None])**2+2*(1-u[:,None])*u[:,None]*(p*A(1,1,0)*.72+e*A(1,1,0)*.28+A(0,0,p[2]+5.4))+u[:,None]**2*e; [b.rod(C_[i],C_[i+1],.46-.24*u[i],W,(12,7,5)[q],.46-.24*u[i+1]) for i in range(k)]
    return b
def ways(b,q):
    """moving stairs from the hall to the tongue of the deck, a stone stair from the other side, two lifts"""
    L=escrun(UP); ye=-5.6-L; esc(b,q,(6.2,ye,G0),pi/2,UP,1); esc(b,q,(7.8,ye,G0),pi/2,UP,-1); S=strun(UP,3); stair(b,q,(7.,9.2+S,G0),-pi/2,UP,3.6,3)
    lift(b,q,(1.5,-1.6,G0),0,[0.,UP],['Hall','Arrivals'],top=3.2); lift(b,q,(1.5,5.2,G0),0,[0.,UP],['Hall','Arrivals'],top=3.2)
def edge(b,q,P,m=W2):
    """the rim of a deck along a line, with its parapet of glass"""
    P=[A(*p) for p in P]
    for p,r in zip(P[:-1],P[1:]): L=np.linalg.norm(r-p); c=(p+r)/2; t=math.atan2(r[1]-p[1],r[0]-p[0]); b.boxes([(*c,D0-.36)],[(L+.16,.16,.86)],m,R=[Rz(t)]); q<2 and rail(b,[p,r],D0+.06,STL,1.06,True,False); b.col((*c,D0+.3),(L+.1,.12,1.5),Rz(t)); q==0 and b.boxes([(*c,D0-.82)],[(L-.3,.05,.03)],WRM,R=[Rz(t)])
def house(q):
    b=Big(f'HAL_{q}',40); r=b.r
    # ---- floors
    b.poly([(-46,-HY-2,0),(46.2,-HY-2,0),(46.2,HY+2,0),(-46,HY+2,0)],PV) if q==2 else None
    b.poly([(-HX,-HY,G0),(HX,-HY,G0),(HX,HY,G0),(-HX,HY,G0)],STO); b.cols.append(('box',(0,0,-.5),(2*HX+.6,2*HY+.6,1.+2*G0),0))
    P=[(10,-101),(HX,-101),(HX,HY-.3),(XE,HY-.3),(XE,92),(-10,92),(-10,60),(10,60),(10,8.8),(4.6,8.8),(4.6,-5.6),(10,-5.6)]
    hole(b,P,[],D0,STO); hole_=lambda z,m: b.add(*_down(P,z),m); hole_(D0-.8,WLT); b.cols+=[('box',((10+HX)/2,(-101+HY-.3)/2,D0-.4),(HX-10,HY-.3+101,.8),0),('box',(0,76,D0-.4),(20,32,.8),0),('box',(13.5,98,D0-.4),(7,12,.8),0) if False else ('box',(7.3,1.6,D0-.4),(5.4,14.4,.8),0)]
    edge(b,q,[(10,-5.6),(10,-101)]); edge(b,q,[(10,60),(10,8.8)]); edge(b,q,[(10,-101),(HX-.4,-101)]); edge(b,q,[(-10,92),(-10,60),(10,60)]); edge(b,q,[(XE,HY-.3),(XE,92)]); edge(b,q,[(XE,92),(2.6,92)]); edge(b,q,[(-2.6,92),(-10,92)]); edge(b,q,[(4.6,8.8),(5.05,8.8)]); edge(b,q,[(8.95,8.8),(10,8.8)]); edge(b,q,[(8.75,-5.6),(10,-5.6)]); edge(b,q,[(4.6,-5.6),(5.25,-5.6)]); edge(b,q,[(4.6,8.8),(4.6,6.7)]); edge(b,q,[(4.6,3.7),(4.6,-.1)]); edge(b,q,[(4.6,-3.1),(4.6,-5.6)])
    b.boxes([(3.7,y,D0-.2) for y in(-1.6,5.2)],[(1.9,2.6,.4)],W2); [b.col((3.7,y,D0-.2),(1.9,2.6,.4)) for y in(-1.6,5.2)]
    for x in(12.2,42): b.rods([(x,y,G0) for y in np.arange(-91,100,PF)],[(x,y,D0-.8) for y in np.arange(-91,100,PF)],.42,CC,(18,8,4)[q]); b.cols+=[('box',(x,y,3),(.75,.75,6),0) for y in np.arange(-91,100,PF)]
    b.rods([(x,y,G0) for x in(-8,8) for y in(62,90)],[(x,y,D0-.8) for x in(-8,8) for y in(62,90)],.36,CC,(16,8,4)[q]); b.cols+=[('box',(x,y,3),(.65,.65,6),0) for x in(-8,8) for y in(62,90)]
    ways(b,q)
    # ---- glass all round, up to the folds
    X4=[-HX+i*8. for i in range(12)]
    def gable(y,s):
        X=np.linspace(-HX,HX,12); zl=17.
        cut=[(41.,47.,2.88)] if s<0 else [(HX-2.35,HX+2.35,0)]; glasswall(b,q,(-HX*(1 if s<0 else -1),y),(HX*(1 if s<0 else -1),y),G0,zl,4.,4,t=.22,cut=[(41.67,46.33,2.88)] if True else cut) if True else None
        for x0,x1 in zip(X[:-1],X[1:]): b.sheet(A([(x0,y,zl),(x0,y,ZR(x0)-.2)],[(x1,y,zl),(x1,y,ZR(x1)-.2)]),GL,None,False)
        q<2 and b.rods([(x,y,zl) for x in X],[(x,y,ZR(x)-.2) for x in X],.15,W2,6)
    def side(x,z0,cut=()):
        zl=16.6 if x<0 else 28.; n=NF*2; Y=-HY+np.arange(n+1)*PF/2; glasswall(b,q,(x,HY) if x<0 else (x,-HY),(x,-HY) if x<0 else (x,HY),z0,zl,PF/4,(3 if x<0 else 3),t=.24,cut=cut)
        for y0,y1 in zip(Y[:-1],Y[1:]): z=[ZR(x) if i%2==0 else ZV(x) for i in range(n+1)]; a,c=(z[0],z[1]) if int(round((y0+HY)/(PF/2)))%2==0 else (z[1],z[0]); b.sheet(A([(x,y0,zl),(x,y0,a-.3)],[(x,y1,zl),(x,y1,c-.3)]),GL,None,False); q<2 and b.rods([(x,y0,zl),(x,(y0+y1)/2,zl)],[(x,y0,a-.3),(x,(y0+y1)/2,(a+c)/2-.3)],.13,W2,6)
    # the way to the station goes through the gable at +y, two doors to the street in it; the west side opens on the square; the ship's gangway comes in from the east
    gable(-HY,-1); 
    side(-HX,G0,[(HY-y-w/2-.1,HY-y+w/2+.1,2.98) for y in(-60,-52,-4.,4.,52,60) for w in(3.,)])
    for y in(-60,-52,-4.,4.,52,60): sdoor(b,q,(-HX,y,G0),pi,3.,2.7)
    X=np.linspace(-HX,HX,12); ye=HY
    for x0,x1 in((-HX,-2.6),(2.6,HX)): glasswall(b,q,(x1,ye),(x0,ye),G0,17.,4.,4,t=.22,cut=[(abs(x1-c)-2.33,abs(x1-c)+2.33,2.88) for c in(-24.,24.) if x0<c<x1])
    b.sheet(A([(-2.6,ye,G0),(-2.6,ye,D0-1.0)],[(2.6,ye,G0),(2.6,ye,D0-1.0)]),GL,None,False); b.col((0,ye,6.6),(5.2,.2,13.2)); [b.sheet(A([(x0,ye,17.),(x0,ye,ZR(x0)-.2)],[(x1,ye,17.),(x1,ye,ZR(x1)-.2)]),GL,None,False) for x0,x1 in zip(X[:-1],X[1:])]; q<2 and b.rods([(x,ye,17) for x in X],[(x,ye,ZR(x)-.2) for x in X],.15,W2,6)
    for x in(-24.,24.): 
        for d in(-1.2,1.2): sdoor(b,q,(x+d,ye,G0),pi/2,2.1,2.6)
    for d in(-1.2,1.2): sdoor(b,q,(d,-HY,G0),-pi/2,2.1,2.6)
    side(HX,D0,[(HY+4-1.45,HY+4+1.45,2.72)]); b.boxes([(HX+.2,4+s*1.62,D0+1.4) for s in(1,-1)],[(.9,.34,2.8)],YE,bev=.05); b.boxes([(HX+.2,4,D0+2.86)],[(.9,3.6,.34)],YE,bev=.05); q==0 and b.boxes([(HX-.26,4,D0+2.86)],[(.03,2.4,.10)],CYA); plate(b,q,(HX-.30,4,D0+3.42),pi,5.2,.62,'label','Berth B07    SOLSTICE')
    # ---- from the door to the end of the gangway: a short glass passage that sleeves over the tube, with a folded skin where the two may move
    xa,xb,wz,hz=HX+.55,48.95,1.42,2.60; za,zb=D0,D0-.235; zz=lambda x:za+(zb-za)*(x-xa)/(48.6-xa); b.sheet(A([(HX-.1,4-wz,D0),(xa,4-wz,za),(48.62,4-wz,zb)],[(HX-.1,4+wz,D0),(xa,4+wz,za),(48.62,4+wz,zb)]),STO,None,False,to=(46,4,40)); b.ramp((HX-.2,4,D0-.004),(48.62,4,zb),2*wz+.5,.6); b.boxes([((xa+xb)/2,4,D0-.52)],[(xb-xa,2*wz+.8,.5)],W2,bev=.08); b.boxes([((xa+xb)/2,4,D0+hz+.16)],[(xb-xa,2*wz+.8,.44)],W2,bev=.08); b.boxes([((xa+xb)/2,4,D0+hz-.075)],[(xb-xa,2*wz,.03)],LIN); q<2 and b.boxes([((xa+xb)/2,4+s*.7,D0+hz-.10) for s in(1,-1)],[(xb-xa-.6,.08,.04)],WHT)
    for s in(1,-1): b.sheet(A([(xa,4+s*(wz+.10),D0+.1),(xa,4+s*(wz+.10),D0+hz-.05)],[(48.0,4+s*(wz+.10),D0+.1),(48.0,4+s*(wz+.10),D0+hz-.05)]),GL,None,False); b.boxes([((xa+xb)/2,4+s*(wz+.10),D0+.02)],[(xb-xa,.20,.36)],W,bev=.03); b.boxes([(x,4+s*(wz+.10),D0+hz/2) for x in(xa+.10,(xa+48.)/2,47.92)],[(.16,.24,hz)],W,bev=.04); b.col(((xa+xb)/2,4+s*(wz+.14),D0+hz/2),(xb-xa+.4,.30,hz+.6)); q<2 and (b.rod((xa,4+s*(wz-.02),D0+.96),(47.9,4+s*(wz-.02),D0+.80),.026,STL,8))
    [b.boxes([(48.06+i*.13,4+s*(wz+.04+.05*(i%2)),D0+hz/2-.05) for s in(1,-1)],[(.10,.16,hz+.1)],DK,bev=.03) for i in range(7)] if q<2 else None; b.boxes([(48.45,4,D0+hz+.02)],[(.92,2*wz+.3,.12)],DK,bev=.03); b.boxes([(48.45,4,zb+.004)],[(.44,2*wz-.1,.02)],STL); b.col(((xa+xb)/2,4,D0+hz+.15),(xb-xa+.6,2*wz+.6,.4))
    b.sheet(A([(HX,-HY,G0),(HX,-HY,D0-.8)],[(HX,HY,G0),(HX,HY,D0-.8)]),CC,None,False); b.col((HX,0,D0/2),(.4,2*HY,D0)); q<2 and b.boxes([(HX+.12,-HY+(i+.5)*PF/2,z) for i in range(NF*2) for z in(4.6,9.2)],[(.10,5.6,1.5)],GLB)
    # ---- the slope up to the platform: a tube of ribs, from 14.4 inside the hall to 17.5 at the station
    y0,y1,z1=92.,133.1,17.5; n=(14,7,4)[q]; Y=np.linspace(y0,y1,n+1); Zs=D0+(z1-D0)*(Y-y0)/(y1-y0); sl=math.atan2(z1-D0,y1-y0); b.sheet(np.array([[(-2.2,y,z),(2.2,y,z)] for y,z in zip(Y,Zs)]),STO,None,False,to=(0,110,40)); b.ramp((0,y0-.2,D0-.01),(0,y1,z1),4.6,.5); b.boxes([(0,(y0+y1)/2,(D0+z1)/2-.42)],[(5.0,(y1-y0)/math.cos(sl),.8)],W,bev=.12,R=[Rx(sl)]); i0=next(i for i,y in enumerate(Y) if y>=HY-1.)
    for s in(1,-1): b.sheet(np.array([[(s*2.42,y,z+.05),(s*2.42,y,z+2.9)] for y,z in zip(Y,Zs)]),GL,None,False); b.col((s*2.42,(y0+y1)/2,(D0+z1)/2+1.3),(.16,(y1-y0)/math.cos(sl),3.2),Rx(sl)); q==0 and b.rods([(s*2.26,y0,D0+1.0)],[(s*2.26,y1,z1+1.0)],.03,STL,8); q==0 and b.rods([(s*2.05,y0+.1,D0+.02)],[(s*2.05,y1,z1+.02)],.03,CYA,4)
    T=np.linspace(0,pi,9 if q==0 else 5); arc=lambda y,z: np.column_stack([2.42*np.cos(T)*1.0,np.full(len(T),y),z+2.9+.95*np.sin(T)]); b.sheet(np.array([arc(y,z) for y,z in zip(Y[i0:],Zs[i0:])]),GL,None,True,away=(0,118,17.5))
    for y,z in zip(Y,Zs): C_=arc(y,z); q<2 and (b.rods(C_[:-1],C_[1:],.09,W,6),b.rods([(s*2.42,y,z-.3) for s in(1,-1)],[(s*2.42,y,z+2.9) for s in(1,-1)],.09,W,6))
    q==0 and b.boxes([(0,y,z+3.80) for y,z in zip((Y[:-1]+Y[1:])/2,(Zs[:-1]+Zs[1:])/2)],[(.12,1.9,.05)],WHT,R=[Rx(sl)]); [bulb(b,(0,y,D0+(z1-D0)*(y-y0)/(y1-y0)+3.2)) for y in(98,111,124)]
    for y,z in((112.5,D0+(z1-D0)*(112.5-y0)/(y1-y0)),): b.rods([(s*1.6,y,0) for s in(1,-1)],[(s*2.2,y,z-.7) for s in(1,-1)],.34,CC,(14,8,5)[q]); [b.cols.append(('box',(s*1.7,y,3),(.6,.6,6),0)) for s in(1,-1)]
    if q==2: b.boxes([(26,0,7)],[(30,200,12.6)],D,skip=((2,1),)); return b
    rooms(b,q); deck_(b,q); ground(b,q); return b
YE='PLAIN_d9b23a_.45_.1'
def _down(P,z):
    from mathutils.geometry import tessellate_polygon
    P=np.asarray(P,float); f=[t for t in tessellate_polygon([[(x,y,0) for x,y in P]])]; F_=[]
    for t in f: a,c,d=P[t[0]],P[t[1]],P[t[2]]; F_.append(list(t)[::-1] if (c-a)[0]*(d-a)[1]-(c-a)[1]*(d-a)[0]>0 else list(t))
    return np.column_stack([P,np.full(len(P),z)]),F_,P
def rooms(b,q):
    """under the deck: the wall of the hall at x 17, and the rooms behind it"""
    X0=17.; H=4.2; Z1=D0-.8
    def front(y0,y1,op=()):
        """the wall of the hall between y0 and y1 with openings (from, to, height)"""
        E=sorted({y0,y1,*[v for o in op for v in o[:2]]})
        for a,c in zip(E[:-1],E[1:]):
            o=next((o for o in op if o[0]<(a+c)/2<o[1]),None); lo=G0+(o[2] if o else 0); b.sheet(A([(X0,a,lo),(X0,a,Z1)],[(X0,c,lo),(X0,c,Z1)]),WLT if int((y0+HY)/PF)%2==0 else CC,None,False,to=(0,(a+c)/2,6)); b.col((X0+.12,(a+c)/2,(lo+Z1)/2),(.24,c-a,Z1-lo))
            if o: b.sheet(A([(X0,a,lo),(X0+.5,a,lo)],[(X0,c,lo),(X0+.5,c,lo)]),W2,None,False,to=(X0,(a+c)/2,0))
        for o in op: b.boxes([(X0+.0,v,G0+o[2]/2) for v in o[:2]],[(.5,.16,o[2])],W2); b.boxes([(X0,(o[0]+o[1])/2,G0+o[2]+.08)],[(.5,o[1]-o[0]+.3,.16)],W2)
    yb=lambda i: (-HY+i*PF,-HY+(i+1)*PF)
    def honest(y,text): sdoor(b,q,(X0-.06,y,G0),pi,2.,2.4,1,W2,text); label(b,q,(X0-.03,y,G0+2.95),pi,text,3.2,.36)
    for i in range(NF):
        y0,y1=yb(i); c=(y0+y1)/2; top_=Z1-1.2
        if i in(0,11): front(y0,y1); honest(c,'Quay works. Staff only' if i==0 else 'Port control. Staff only')
        elif i==1: front(y0,y1,[(c-6.5,c+6.5,3.4)]); room(b,q,X0+.24,X0+7,c-6.5,c+6.5,G0,H,CC,None,'x'); [lockers(b,q,(X0+6.6,c+d,G0),pi,8,4) for d in(-4.2,0.05,4.25)]; label(b,q,(X0-.03,c,G0+3.75),pi,'Left luggage',4.2,.44)
        elif i==2: front(y0,y1,[(c-6.5,c+6.5,3.4)]); room(b,q,X0+.24,X0+5,c-6.5,c+6.5,G0,H,CC,None,'x'); dock(b,q,(X0+4.7,c,G0),pi,8); label(b,q,(X0-.03,c,G0+3.75),pi,'Porters, charging',4.2,.44)
        elif i in(3,4): front(y0,y1,[(c-2.6,c+2.6,1.9)]); q==0 and b.boxes([(X0+.1,c-2.4+j*.3,G0+1.15) for j in range(17)],[(.03,.27,1.5)],RUB); b.sheet(A([(X0+.5,c-2.6,G0),(X0+.5,c-2.6,2.)],[(X0+.5,c+2.6,G0),(X0+.5,c+2.6,2.)]),DK,None,False,to=(0,c,1)); label(b,q,(X0-.03,c,G0+2.5),pi,f'Luggage from the ships {i-2}',5.2,.44)
        elif i==6: front(y0,y1); plate(b,q,(X0-.04,c+1.5,G0+3.6),pi,9.6,5.4,'mural')
        elif i==5: front(y0,y1); plate(b,q,(X0-.04,c+1.,G0+3.4),pi,7.2,4.0,'map')
        elif i==7:
            front(y0,y1,[(c-6.5,c+6.5,3.4)]); room(b,q,X0+.24,X0+7,c-6.5,c+6.5,G0,H,WLT,None,'x'); desk(b,q,(X0+2.0,c,G0),pi,10.); label(b,q,(X0-.03,c,G0+3.75),pi,'Visitor services',4.6,.44)
            for d in(-3.4,0,3.4): npc(b,(X0+2.9,c+d,G0),pi,'desk'); fx(b,'use',(X0+1.2,c+d,G0),0.,'visitor'); q==0 and (b.boxes([(X0+2.35,c+d+.7,G0+1.24)],[(.03,.5,.32)],DK,bev=.01),fx(b,'scr',(X0+2.37,c+d+.7,G0+1.24),0.,'desk',.46,.28))
            plate(b,q,(X0+6.9,c-3.,G0+2.2),pi,4.4,1.8,'map'); plate(b,q,(X0+6.9,c+3.2,G0+2.2),pi,3.6,1.8,'port')
        elif i==8:
            front(y0,y1,[(c-1.2,c+1.2,2.6)]); room(b,q,X0+.24,X0+9.,c-6.5,c+6.5,G0,3.2,CER,None,'x'); b.sheet(A([(X0+.24,c-6.5,G0),(X0+.24,c-6.5,3.2)],[(X0+.24,c-1.2,G0),(X0+.24,c-1.2,3.2)]),CER,None,False,to=(X0+4,c,1)); b.sheet(A([(X0+.24,c+1.2,G0),(X0+.24,c+1.2,3.2)],[(X0+.24,c+6.5,G0),(X0+.24,c+6.5,3.2)]),CER,None,False,to=(X0+4,c,1)); stalls(b,q,(X0+8.95,c-3.2,G0),pi,6); stalls(b,q,(X0+8.95,c+3.4,G0),pi,6); basins(b,q,(X0+.27,c-4.,G0),0.,5); basins(b,q,(X0+.27,c+4.,G0),0.,5); label(b,q,(X0-.03,c,G0+2.98),pi,'Washrooms',3.,.40); bulb(b,(X0+4,c-3.5,2.8)); bulb(b,(X0+4,c+3.5,2.8))
        elif i==9:
            front(y0,y1,[(c-1.25,c+1.25,2.66)]); sdoor(b,q,(X0+.1,c,G0),pi,2.3,2.5); room(b,q,X0+.24,X0+8.,c-5.,c+5.,G0,3.2,LIN,None,'x'); b.sheet(A([(X0+.24,c-5.,G0),(X0+.24,c-5.,3.2)],[(X0+.24,c-1.25,G0),(X0+.24,c-1.25,3.2)]),LIN,None,False,to=(X0+4,c,1)); b.sheet(A([(X0+.24,c+1.25,G0),(X0+.24,c+1.25,3.2)],[(X0+.24,c+5.,G0),(X0+.24,c+5.,3.2)]),LIN,None,False,to=(X0+4,c,1)); couch(b,q,(X0+6.3,c-3.4,G0),0.); couch(b,q,(X0+6.3,c+3.4,G0),0.); rack(b,q,(X0+7.7,c,G0),pi,3.,2.,4,2,False); desk(b,q,(X0+4.,c,G0),pi,2.4,W2,LIN); npc(b,(X0+4.9,c,G0),pi,'nurse'); fx(b,'use',(X0+3.2,c,G0),0.,'aid'); label(b,q,(X0-.03,c,G0+3.0),pi,'First aid',3.,.40); [q==0 and (b.rod((X0+7.6,c+s*2.3,G0),(X0+7.6,c+s*2.3,1.9),.014,STL,6),b.boxes([(X0+7.6,c+s*2.3,1.75)],[(.10,.05,.18)],'PLAIN_dfe8ea_.2')) for s in(1,-1)]
        elif i==10:
            front(y0,y1,[(c-7.,c+7.,3.4)]); S=[(c-7.,c-1.3),(c+1.3,c+7.)]; [glasswall(b,q,(X0+.1,a),(X0+.1,e),G0,3.42,1.9,1,t=.08) for a,e in S]; sdoor(b,q,(X0+.1,c,G0),pi,2.3,2.7); room(b,q,X0+.24,X0+13,c-7.,c+7.,G0,4.,LIN,None,'x'); [rack(b,q,(X0+3.4+j*2.3,c+s*4.2,G0),0.,4.2,1.6,4,0) for j in range(3) for s in(1,)]; [rack(b,q,(X0+3.4+j*2.3,c-3.6,G0),0.,4.2,1.6,4,(3,1,0)[j]) for j in range(3)]; cooler(b,q,(X0+12.4,c+3.,G0),pi,5.4); rack(b,q,(X0+12.7,c-3.6,G0),pi,5.6,2.2,5,2,False); till(b,q,(X0+1.9,c-.0+2.6,G0),0.) ; label(b,q,(X0-.03,c,G0+3.75),pi,'Orbit Provisions',4.6,.44)
        if i in(1,2,7,9,11) and q==0:
            with b.at((X0-.05,c,8.9)): b.boxes([(0,0,0)],[(.12,12.,5.)],W2,bev=.04); n=2400; P=np.column_stack([-.08-b.r.uniform(0,.14,n),b.r.uniform(-5.9,5.9,n),b.r.uniform(-2.4,2.4,n)]); t=b.r.uniform(-1,1,(n,3)); b.boxes([(-.065,0,0)],[(.02,11.9,4.9)],VG); [b.boxes(P[j::3],[(.012,.16+.05*j,.30)],vm_[j],R=[Rz(.7*w)@Rx(u)@Ry(-.55-.3*v) for u,v,w in t[j::3]],skip=((1,1),(1,-1),(2,1),(2,-1))) for j in range(3)]
        elif i in(3,4,8,10): q==0 and [b.boxes([(X0-.06,c-6+j*.5,8.9) for j in range(25)],[(.10,.16,5.)],WDK),b.boxes([(X0-.03,c,11.45)],[(.05,11.6,.05)],WRM)]
vm_=[VG,'MEGA_5f7a2f_.95_0_v','MEGA_35522a_.95_0_v']
def leaves(b,p,r,n,w,h):
    """a hedge: thin leaves that stand up from the line p..r"""
    p,r=A(*p),A(*r); u=b.r.uniform(0,1,(n,1)); P=p+(r-p)*u+np.column_stack([b.r.uniform(-w,w,n),b.r.uniform(-w,w,n),b.r.uniform(0,h*.55,n)]); t=b.r.uniform(-1,1,(n,3)); [b.boxes(P[j::3],[(.075,.008,h*(.45+.1*j))],vm_[j],R=[Rz(3.1*a)@Rx(.75*c)@Ry(.4*d) for a,c,d in t[j::3]],skip=((0,1),(0,-1),(2,1),(2,-1))) for j in range(3)]
def ground(b,q):
    b.boxes([(-HX+3.2,0,G0+.003)],[(6.,206,.006)],WDK); b.boxes([(8.5,0,G0+.0028)],[(.10,206,.006)],BRS)
    for y in(-43.33,-26.): carousel(b,q,(6.0,y,G0),0.,13.,3.8)
    fx(b,'spin',(-24,0,16),0.,'ORRS',.05,.0); fx(b,'spin',(-24,0,16),0.,'ORRA',.21,.10); fx(b,'spin',(-24,0,16),2.,'ORRB',.12,-.16); fx(b,'spin',(-24,0,16),4.,'ORRC',.07,.22); b.rods([(-24,0,18.)],[(-24,0,ZV(-24)+2.)],.03,STL,6)
    b.boxes([(x,0,G0+.003) for x in(-36,-14)],[(.5,200,.006)],STD); b.boxes([(-25,-HY+i*PF,G0+.0025) for i in range(1,NF)],[(22,.30,.006)],STD)
    for y in(-86,-69,-35,-17,17,35,69,86):
        for x in(-20.5,-39.): seats(b,q,(x,y,G0),0. if x<-30 else pi,6); seats(b,q,(x+(.75 if x<-30 else -.75)*-1,y,G0),pi if x<-30 else 0.,6)
    for y in(-95.3,-78,-26,26,78,95.3): palms(b,q,(-30,y,G0),1.5,.62,(0,3,2)[int(abs(y))%3],.62)
    for y in(-95,-61,61,95): palms(b,q,(-12,y,G0),1.1,.62,(3,1)[int(abs(y))%2],.5)
    # the round desk in the middle of the hall
    r=2.6; t0,t1=.35,2*pi-.35
    with b.at((-24,0,0)):
        b.lathe([(r-.10,0),(r,.10),(r,1.02),(r-.55,1.02),(r-.55,0)],WLT,48 if q==0 else 14,(0,0,G0),None,t0,t1); b.lathe([(r-.62,1.02),(r+.08,1.02),(r+.08,1.07),(r-.62,1.07)],STO,48 if q==0 else 14,(0,0,G0),None,t0,t1); b.lathe([(r+.004,.06),(r+.004,.10)],WRM,48,(0,0,G0),None,t0,t1) if q==0 else None; [b.boxes([((r-.28)*math.cos(t),(r-.28)*math.sin(t),G0+.51)],[(.60,.05,1.02)],WLT,R=[Rz(t)]) for t in(t0,t1)]
        for i in range(12): t=t0+.25+(t1-t0-.5)*i/11; b.col(((r-.27)*math.cos(t),(r-.27)*math.sin(t),.55),(.62,1.4,1.1),Rz(t))
        npc(b,(.6,.9,G0),1.2,'info'); npc(b,(-.4,-1.,G0),-2.,'info'); fx(b,'use',(-3.3,0,G0),0.,'info'); fx(b,'use',(0,-3.3,G0),pi/2,'info'); fx(b,'use',(0,3.3,G0),-pi/2,'info')
        q==0 and [b.boxes([(1.95*math.cos(t),1.95*math.sin(t),G0+1.25)],[(.03,.5,.32)],DK,R=[Rz(t+pi)]) or fx(b,'scr',(1.93*math.cos(t),1.93*math.sin(t),G0+1.25),t+pi,'desk',.46,.28) for t in(1.6,3.14,4.7)]
    for y in(-20,20): board(b,q,(-24,y,7.4),pi/2 if y<0 else -pi/2,7.2,2.0,'port',14.); board(b,q,(-24,y*2.6,7.4),pi/2,5.2,1.6,'dep',14.)
    for y in(-56,-36,36,56): bulb(b,(-26,y,8.))
    for y in(-60,-26,0,26,60,90): bulb(b,(5,y,9.))
    for x,y in((13.4,-60),(13.4,43)): b.boxes([(x,y,1.02)],[(.1,.1,.1)],DK) if False else None
    wayl(b,q,(-43,0),(-27.2,0),G0); wayl(b,q,(-20.8,0),(3.4,0),G0); wayl(b,q,(7,0),(7,-34),G0) if False else None; wayl(b,q,(-30,-100),(-30,100),G0) if False else None
    for y in(-70,-12,30,74): bins(b,-42.8,y,G0,pi/2)
    for i,(x,y) in enumerate(((-32,-70),(-18,-52),(-10,-40),(-34,-20),(-12,14),(-33,33),(-17,48),(-9,30),(-36,80),(-14,86),(12,-14),(13,34),(-25,-88),(-38,2))): npc(b,(x,y,G0),i*1.7,'walk')
    for i,(x,y) in enumerate(((2.6,-40),(1.,-46.),(9.,-22.8),(3.5,-29.2),(10.,-46.4))): npc(b,(x,y,G0),pi/2*(1 if y in(-46.,-46.4,-29.2) else -1),'wait')
def deck_(b,q):
    z=D0
    # scan gate at the gangway, desk for visitors
    for x in(38.5,): 
        for s in(1,-1): b.boxes([(x,4+s*1.7,z+1.35)],[(1.5,.34,2.7)],W2,bev=.08); b.col((x,4+s*1.7,z+1.35),(1.5,.34,2.7)); q==0 and b.boxes([(x+dx,4+s*1.52,z+1.35) for dx in(-.5,0,.5)],[(.06,.03,2.3)],CYA)
        b.boxes([(x,4,z+2.85)],[(1.5,3.74,.30)],W2,bev=.08); q==0 and (label(b,q,(x-.76,4,z+2.85),pi,'Ships and shuttles',2.6,.2),label(b,q,(x+.76,4,z+2.85),0.,'Welcome to Aurelia',2.6,.2))
    q==0 and b.boxes([(x_,4,z+.004) for x_ in(42.,34.5)],[(.4,3.2,.008)],YEL)
    with b.at((25.,14.2,z),Rz(0)): desk(b,q,(0,0,0),-pi/2,6.,WLT); npc(b,(-1.4,.95,0),-pi/2,'desk'); npc(b,(1.4,.95,0),-pi/2,'desk'); fx(b,'use',(-1.4,-.8,0),pi/2,'visitor'); fx(b,'use',(1.4,-.8,0),pi/2,'visitor'); q==0 and [(b.boxes([(x,.36,1.24)],[(.5,.03,.32)],DK,bev=.01),fx(b,'scr',(x,.38,1.24),pi/2,'desk',.46,.28)) for x in(-.7,2.1)]; b.boxes([(0,2.3,1.5)],[(7.,.2,3.)],WLT); b.col((0,2.3,1.5),(7.,.2,3.)); label(b,q,(0,2.19,2.45),-pi/2,'Visitor services',3.4,.4); plate(b,q,(-2.2,2.19,1.4),-pi/2,1.8,1.2,'map'); plate(b,q,(2.0,2.19,1.4),-pi/2,2.2,1.2,'port')
    # cafe with a view of the ship
    cafe(b,q,(26.4,32.,z),0.,7.4,'First Cup'); b.boxes([(33.8,32,z+.005)],[(13.6,15.4,.010)],WDK); b.boxes([(33.8,32+s*7.7,z+.45) for s in(1,-1)],[(12.,.30,.9)],WLT); [b.col((33.8,32+s*7.7,z+.45),(12.,.3,.9)) for s in(1,-1)]; q==0 and [leaves(b,(28.,32+s*7.7,z+.90),(39.6,32+s*7.7,z+.90),520,.13,.34) for s in(1,-1)]
    for i,(x,y) in enumerate(((30.2,37.2),(33.6,36.9),(37.2,37.3),(41.2,36.4),(31.0,34.0) if False else (33.,33.2),(41.4,32.4),(37.,33.4),(33.4,28.6),(37.4,29.),(41.2,28.4),(36.8,25.6),(41.,25.2))): dine(b,q,(x,y,z),i*.8,(2,3,4)[i%3] if i%3!=2 else 2,.40,(TEA,OCH,GRV)[i%3],False,i%2==0); npc(b,(x+.9,y+.2,z),0.,'eat') if False else None
    for x in(30.5,35,39.5): 
        for y in(27.2,31.2,35.2): pend(b,q,(x,y,z+3.0),9. if x<33 else 11.)
    b.rods([(x,24,z+3.98+0) for x in(30.5,35,39.5)] if False else [],[],.02,DK)
    for y in(27,32,37): bulb(b,(35.,y,z+3.1)); 
    bulb(b,(27.,32,z+3.3))
    # floors: wood by the glass, stone bands under the folds, rugs
    for y0,y1 in((-100.6,.6),(7.4,24.),(40.,102.)): b.boxes([(39.3,(y0+y1)/2,z+.004)],[(8.6,y1-y0,.008)],WDK); b.boxes([(35.,(y0+y1)/2,z+.005)],[(.10,y1-y0,.010)],BRS)
    b.boxes([(22.6,-HY+i*PF,z+.003) for i in range(1,NF)],[(24.6,.34,.006)],STD); b.boxes([(17.6,y,z+.003) for y in(-51,54)],[(.34,98 if y<0 else 88,.006)],STD) if False else None
    b.boxes([(0,y,z+.003) for y in(64,72,80)],[(19.4,.30,.006)],STD)
    for y in(-90,-74,-58,-42,-26,-12,66,82): b.boxes([(38.7,y+.4,z+.014)],[(4.6,4.4,.014)],('PLAIN_2f4a5c_.95','PLAIN_8a6f58_.95','PLAIN_57614f_.95')[int(abs(y))%3])
    # islands with trees one can sit round
    for y in(-84+7,-31,55): P_=rr(3.,9.,1.4,6,(25.5,y)); b.prism(P_,z,z+.46,WLT,top=WLT); I_=off(P_,-.55); b.prism(I_,z+.46,z+.80,W2,top=LW); b.cols.append(('prism',P_,z,z+.8)); [tree(25.5,y+d,z+.78,k,s_) for d,k,s_ in((-2.6,3,.6),(0,0,.62),(2.6,3,.55))]; [tree(25.5+dx,y+dy,z+.78,4,.6) for dx in(-.5,.5) for dy in(-3.4,-1.4,1.3,3.3)]; [fx(b,'seat',(25.5+s*1.22,y+d,z+.47),0. if s>0 else pi) for s in(1,-1) for d in(-2.6,-.9,.9,2.6)]
    # looking at the ship: sofas, trees
    for y in(-90,-74,-58,-42,-26,-12,66,82):
        sofa(b,q,(40.4,y,z),0.,2.9,(GRV,RSE,SND)[int(abs(y)/2)%3]); sofa(b,q,(37.0,y+1.2,z),pi if int(y)%4 else 0.,2.2,SND); table(b,q,(38.8,y,z),.5,.40,WLT); palms(b,q,(41.6,y+7.4,z),.8,.6,(3,0,2)[int(abs(y))%3],.5); bulb(b,(38.,y,z+3.8)) if int(abs(y))%4<2 else None
        q==0 and (b.lathe([(.16,0),(.16,.02),(.02,.03),(.015,1.5),(0,1.5)],DK,14,(39.0,y+2.1,z)),b.lathe([(.20,1.42),(.14,1.74),(.135,1.74),(.195,1.42)],SND,18,(39.0,y+2.1,z)),b.lathe([(.05,1.5),(.06,1.6),(0,1.66)],WRM,8,(39.0,y+2.1,z)))
    for y in(-84,-60,-36,-14,46,74): seats(b,q,(14.,y,z),0. if False else pi,6); seats(b,q,(14.75,y,z),0.,6)
    for y in(-72,-48,-24,62): palms(b,q,(13.8,y,z),1.,.62,(3,1,0)[int(abs(y))%3],.55); bulb(b,(16,y,z+4.4))
    for y in(-66,-20): board(b,q,(22,y,z+4.3),pi/2,4.8,1.3,'port',9.)
    vend(b,q,(18.6,72,z),pi/2*0-pi/2); vend(b,q,(20.0,72,z),-pi/2,'PLAIN_dfe4e6_.4_.1')
    # gates in front of the bridge
    T=gates(b,q,(0,84.,z),pi/2,9); [well(b,min(f*T/2,f*10),max(f*T/2,f*10),83.99,84.01,z,'y',1.25) for f in(1,-1)]; [kiosk(b,q,(f*8.9,80.8,z),pi if f>0 else 0.) for f in(1,-1)]; [kiosk(b,q,(f*8.9,79.2,z),pi if f>0 else 0.) for f in(1,-1)]
    well(b,9.99,10.01,60.4 if False else 84.,91.8,z,'X',1.25)
    board(b,q,(0,81.5,z+4.0),-pi/2,6.4,.9,'way',12.,True,'S'); board(b,q,(4.2,70,z+4.2),-pi/2,3.6,1.0,'dep',12.); board(b,q,(-4.2,70,z+4.2),-pi/2,3.6,1.0,'port',12.); [bulb(b,(x,y,z+4.2)) for x,y in((0,66),(0,78),(0,89))]; wayl(b,q,(37.5,4),(9.,4),z); wayl(b,q,(12.6,4.4),(12.6,75.6),z) if False else None; wayl(b,q,(16.6,4.2),(16.6,76),z); wayl(b,q,(16.4,76),(.35,76),z); wayl(b,q,(.3,76.2),(.3,91.8),z)
    for x,y in((-8.6,62),(8.6,62),(-8.6,90),(12.5,90)): palms(b,q,(x,y,z),.8,.6,(3,0)[int(abs(x))%2],.5)
    for i,(x,y) in enumerate(((22,-80),(28,-50),(20,-30),(25,-8),(32,9),(20,20),(18,50),(26,60),(24,88),(4,70),(-5,74),(6,88))): npc(b,(x,y,z),i*1.3,'walk')
    bulb(b,(41,4,z+3.4)); bulb(b,(30,4,z+4.4)); bulb(b,(7,2,z+4.)); bulb(b,(25,12,z+3.2))
def orrery(q):
    """rings and globes on wires in the middle of the hall: the star, its two planets, the city. Origin in its middle; the game turns it"""
    L=[]
    def one(n,f): b=Big(f'ORR{n}_{q}',45); f(b); L.append(b)
    g=(48,24,12)[q]
    one('S',lambda b: (b.lathe([(1.5*math.sin(t),1.5*math.cos(t)) for t in np.linspace(pi,0,g//2+1)],BRS,g,sharp=False),b.lathe([(1.2*math.sin(t),1.2*math.cos(t)) for t in np.linspace(pi,0,g//2+1)],'EMIT_ffe0b0_2',g,sharp=False)) if False else b.lathe([(2.1*math.sin(t),2.1*math.cos(t)) for t in np.linspace(pi,0,g//2+1)],'EMIT_ffe6c0_3',g,sharp=False))
    def ringy(R,r,c,m,k): 
        def f(b):
            t=np.linspace(0,2*pi,g*2+1); C_=np.column_stack([R*np.cos(t),R*np.sin(t),t*0]); b.rods(C_[:-1],C_[1:],.09,BRS,6 if q==0 else 4); b.lathe([(r*math.sin(u),r*math.cos(u)) for u in np.linspace(pi,0,g//3+1)],m,g//2,(R,0,0),sharp=False)
            if k: t2=np.linspace(0,2*pi,g+1); [b.rods(np.column_stack([R+r*1.5*np.cos(t2),r*1.5*np.sin(t2)*math.cos(a),r*1.5*np.sin(t2)*math.sin(a)])[:-1],np.column_stack([R+r*1.5*np.cos(t2),r*1.5*np.sin(t2)*math.cos(a),r*1.5*np.sin(t2)*math.sin(a)])[1:],.03,CER,5) for a in(.4,1.4,2.4)]
            b.rods([(0,0,0)],[(R-r,0,0)],.035,BRS,5)
        return f
    one('A',ringy(4.2,.75,0,'PLAIN_a8392e_.35',0)); one('B',ringy(7.,.62,0,GLB,1)); one('C',ringy(10.4,1.05,0,'PLAIN_2f86a8_.3',0)); return L
if arg('shot') is not None or True:
    for q in(0,1,2) if not arg('shot') else (0,):
        TREES.clear(); FX.clear(); b=house(q)
        if q==0: T0=[list(t) for t in TREES]; col=list(b.cols); BOOK['HAL']={'t':T0,'l':[],'fx':fitfx()}
        else: lumps(b,q,T0)
        b.cols=[]; OUT.append(fitb(b.build())); c=roof(q)
        if q==0: rcol=list(c.cols)
        c.cols=[]; OUT.append(fitb(c.build())); OUT+= [o.build() for o in orrery(q)] if q<2 else []
        if q==0: OUT.append(fitb(cmesh('HAL',col))); OUT.append(fitb(cmesh('HRF',rcol)))
if arg('shot'):
    v=next((a[2:] for a in sys.argv if a.startswith('v=')),'a'); [setattr(o,'hide_render',o.name.startswith('COL')) for o in OUT]
    for o in OUT:
        if o.name.startswith('ORR'): o.location=(-24,0,16)
    if arg('cull'): cullview()
    S_=dict(sun=(48,0,40),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.0); D=D0
    LT=[]; v_=v
    C={'a':((-140,-120,46),(0,0,12),30,(1300,680),32),'b':((41,4,D+1.7),(-10,2,D+4),17,(1300,720),40),'c':((-40,-60,1.7),(4,10,11),17,(1300,720),40),'d':((40.5,44,D+1.8),(26,28,D+1.3),19,(1300,720),40),'e':((20,2,D+1.7),(20,-40,D+4),17,(1300,720),40),'f':((3,-60,1.7),(18,-20,4),17,(1300,720),40),'g':((4,56,D+1.7),(0,95,D+3),18,(1300,720),40),'h':((22,-100,4),(0,-80,2),18,(1300,720),40),'i':((19,75.5,1.7),(27,79.5,1.2),16,(1300,720),40),'k':((25.3,41.5,1.65),(17,45.5,1.3),16,(1300,720),40),'l':((30.5,29.5,D+1.65),(23,33.5,D+1.4),20,(1300,720),40),'m':((17,-64.5,1.7),(23,-79,1.5),18,(1300,720),40),'j':((90,-150,60),(0,20,14),28,(1300,680),32)}
    for v in v_:
        for l in LT: bpy.data.objects.remove(l,do_unlink=True)
        LT.clear(); n0=set(bpy.data.objects); v not in 'aj' and [light((x,y,z),700,(1,.93,.84),.4,'POINT') for x,y,z in [tuple(e[:3]) for e in FX.get('bulb',[]) if math.dist(e[:3],C[v][0])<46][:26]]; LT+=[o for o in bpy.data.objects if o not in n0]; bpy.context.view_layer.update(); render(SCR+f'/tm_{v}.jpg',*C[v][:3],(1000,560),24,**S_)
else: save('hall',BOOK); bake_ao([o for o in OUT if o.name[:3] in('HAL','HRF') and o.name[-2:] in('_0','_1')],32,6.); export('hel_hall',OUT)
