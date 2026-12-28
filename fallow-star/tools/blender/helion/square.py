"""Keel Square, before the bow of the ship that lies at the quay (picture 08): pale slabs, basins with raised black rims bent like brackets, drums of cast stone with a tree in each, shells of stacked slabs, a broad flight of steps along one side. Beyond the cross street the keel and the ribs of the first hull that came here, in a dry dock with steps to sit on.
In the axes of the street: x along the band, y from 40 to 270 away from the port."""
from hh import *
import hf
L=4600*math.radians(1.2); H=L/2; UP=A(0,0,1.)
BR='MEGA_6f4a2c_.38_.75_m'; DS='MEGA_45494b_.55_0_z'; PS='MEGA_b9b5ab_.62_0_c'; PT='MEGA_8d8a83_.7_0_p'; BLK='PLAIN_15181a_.34_.25'; TK='MEGA_7b5534_.62_0_o'
def bracket(c,a,l=13.,m=8.5,w=4.6,bend=.95):
    """a long bar with a shorter arm bent off it, the ends cut askew"""
    e=A(math.cos(bend),math.sin(bend)); n=A(-e[1],e[0]); k=math.tan(bend/2)*w; return turn(np.stack([A(-l,0),A(0,0),A(0,0)+e*m+n*.8,A(0,0)+e*m+n*w-e*1.6,A(-k,w),A(-l+1.8,w)]),a)+A(*c)
def basin_(b,q,P,h=.42,rim=.62,ball=None):
    """a basin of black steel standing on the floor: a sloping outside, a flat rim, the water nearly full"""
    P=P if area(P)>0 else P[::-1]; I=off(P,-rim)
    if q==2: b.poly(np.column_stack([P,np.full(len(P),.12)]),WA); return
    O=off(P,.14); wall(b,O,0,h-.05,BLK,off(P,.0)); ring(b,off(P,-.05),P,h-.05,BLK,False) if False else None; wall(b,P,h-.05,h,BLK); ring(b,I,P,h,BLK); wall(b,I[::-1],h-.16,h,BLK); b.poly(np.column_stack([I,np.full(len(I),h-.10)]),WA); b.cols.append(('prism',O,-.2,h))
    if q==0: J=off(P,.75); ring(b,O,J,.012,DS)
    if ball: r=.62; t=np.linspace(-pi/2,pi/2,(17,7)[q]); b.lathe(np.column_stack([r*np.cos(t),r*np.sin(t)]),BR,(32,10)[q],(*ball,h+r*.62),sharp=False); b.lathe([(.30,-.1),(.22,.12)],BLK,14,(*ball,h-.1)); q==0 and b.lathe([(r+.012,-.03),(r+.012,.03)],BLK,32,(*ball,h+r*.62),Rx(.5)); b.cols.append(('prism',ngon(8,r*.9,ball),0,1.5))
def drum(b,q,x,y,k=1,s=1.,a=0.,r=1.75,h=1.55):
    """a drum of cast stone on a dark step, a tree in it"""
    if q<2: b.boxes([(x,y,.16)],[(r*2.75,r*2.75,.32)],DS,R=[Rz(a)],bev=.03 if q==0 else 0); n=(36,14)[q]; b.lathe([(r,.32),(r,.32+h-.05),(r-.05,.32+h),(r-.26,.32+h),(r-.29,.32+h-.05),(r-.29,.32+h-.28)],PS,n,(x,y,0)); b.lathe([(r-.28,h+.10),(0,h+.16)],LW,n,(x,y,0),sharp=False)
    if q==0: b.lathe([(r+.012,.40),(r+.012,.46)],BLK,36,(x,y,0)); [tree(x+.75*math.cos(t),y+.75*math.sin(t),h+.12,4,.62) for t in(.4,2.6,4.7)]
    tree(x,y,h+.10,k,s); b.cols.append(('box',(x,y,.16),(r*2.75,r*2.75,.32),a)); b.cols.append(('prism',ngon(12,r,(x,y)),.3,.32+h))
    if q==0: c,s_=math.cos(a),math.sin(a); d=r*1.375-.25
def shell(b,q,x,y,a,n=6,flip=1):
    """slabs like slices of a shell, each turned a little further than the one below: a stair to nowhere, to sit on"""
    for i in range(n):
        r0,r1=1.2+.18*i,4.9-.52*i; t0=a+flip*(i*.20); t=np.linspace(t0,t0+flip*(2.7-.16*i),(16,6,3)[q])[::1 if flip>0 else -1]; P=np.vstack([np.column_stack([r1*np.cos(t),r1*np.sin(t)*.92]),np.column_stack([r0*np.cos(t[::-1])*.5,r0*np.sin(t[::-1])*.5])])+A(x,y); z=i*.42
        if q==2 and i%2: continue
        th=.42 if q<2 else .84; wall(b,off(P,-.05),z,z+.10,BLK) if q==0 else None; wall(b,P,z+(.10 if q==0 else 0),z+th,PS); b.poly(np.column_stack([P,np.full(len(P),z+th)]),PS); b.cols.append(('prism',P,z,z+.42))
        if q==0: b.poly(np.column_stack([P[::-1],np.full(len(P),z+.10)]),BLK)
        if q==0 and i in(0,1): m=t0+flip*(.3 if i==0 else .5); R=(r1-.35)
        if q==0 and i==0: [SEATS.append([round(x+(r1-.32)*math.cos(u),2),round(y+(r1-.32)*math.sin(u)*.92,2),.42,round(u,3)]) for u in(t0+flip*.12,)]
def sail(b,q,x,y,a,l=7.):
    """a low wall that rises like a sail lying on its side; the high end gives shade to a bench"""
    with b.at((x,y,0),Rz(a)):
        t=np.linspace(0,1,(15,6,3)[q]); zt=.42+1.75*t**1.8; X=l*(t-.5); w=.5+.25*t
        for s in(1,-1): b.sheet(np.stack([np.column_stack([X,s*w/2,0*X]),np.column_stack([X,s*w/2*.55+.30*t**2,zt])],1),PS,flip=s>0,smooth=True)
        b.sheet(np.stack([np.column_stack([X,-w/2*.55+.30*t**2,zt]),np.column_stack([X,w/2*.55+.30*t**2,zt])],1),PS,smooth=True)
        e=w[-1]/2; b.add([(X[-1],-e,0),(X[-1],e,0),(X[-1],e*.55+.30,zt[-1]),(X[-1],-e*.55+.30,zt[-1])],[[0,1,2,3]],[(0,0),(1,0),(1,2),(0,2)],PS); e=w[0]/2; b.add([(X[0],e,0),(X[0],-e,0),(X[0],-e*.55,zt[0]),(X[0],e*.55,zt[0])],[[0,1,2,3]],[(0,0),(1,0),(1,2),(0,2)],PS)
        if q==0: b.boxes([(l*.17,-.62,.43)],[(l*.55,.62,.07)],TK,bev=.02); b.boxes([(l*.17+d,-.60,.20) for d in(-1.5,0,1.5)],[(.10,.5,.40)],BLK)
    b.cols.append(('box',(x,y,.7),(l,.8,1.4),a)); c,s=math.cos(a),math.sin(a)
    if q==0: b.cols.append(('box',(x+l*.17*c+.62*s,y+l*.17*s-.62*c,.23),(l*.55,.62,.46),a)); [SEATS.append([round(x+(l*.17+d)*c+.66*s,2),round(y+(l*.17+d)*s-.66*c,2),.47,round(a-pi/2,3)]) for d in(-1.3,-.45,.45,1.3)]
def flight(b,q,x0,x1,y0,y1,n=4,rise=.16,tread=.46):
    """the broad steps along the side: up from x0 towards x1, with a floor on top"""
    z=n*rise; 
    if q==2: b.boxes([((x0+x1)/2,(y0+y1)/2,z/2)],[(x1-x0,y1-y0,z)],PS,skip=((2,-1),)); return z
    for i in range(n):
        x=x0+i*tread; b.boxes([((x+x1)/2,(y0+y1)/2,(i+.5)*rise)],[(x1-x,y1-y0,rise)],PS if i<n-1 else PT,bev=.012 if q==0 else 0,skip=((2,-1),)); b.cols.append(('box',((x+x1)/2,(y0+y1)/2,(i+.5)*rise),(x1-x,y1-y0,rise),0))
        if q==0: b.boxes([(x+.04,(y0+y1)/2,(i+1)*rise+.002)],[(.05,y1-y0-.1,.006)],BLK); b.boxes([(x-.004,(y0+y1)/2,(i+.72)*rise)],[(.012,y1-y0-2,.018)],WHT if i in(0,2) else PS)
    b.poly([(x0+n*tread-.46+.05,y0,z+.001),(x1,y0,z+.001),(x1,y1,z+.001),(x0+n*tread-.41,y1,z+.001)],PT); return z
def hullframe(t):
    """the lines of the old hull at t from bow -1 to stern 1: half breadth, bottom, height of the side"""
    a=abs(t); B=9.6*max(0,1-a**2.7)**.75+.05; k=max(0.,(a-.70)/.30); return B,-.55+8.6*k**2.3,11.2+4.6*a**2.4-(.0 if t<0 else 1.2*k)
def rib(t,n):
    """the outline of one side of a frame: from the keel out and up"""
    B,z0,z1=hullframe(t); s=np.linspace(0,1,n); f=s*1.25; ph=np.minimum(f,1)*pi/2; x=.32+(B-.32)*np.sin(ph)**.82; z=z0+(z1-z0)*(.62*(1-np.cos(ph))**.92+.38*np.maximum(0,(s-.8)/.2)); x=x-.55*np.maximum(0,(s-.8)/.2)**1.6*(B/9.6); return np.column_stack([x,z])
def ark(b,q,yc=199.,half=39.):
    """keel, stem, frames, stringers and what is left of the plating of the first hull"""
    n=(17,8,5)[q]; T=np.linspace(-.985,.985,(23,23,9)[q]); hy=lambda t:yc+t*half; m=(25,13,5)[q]
    # the keel runs up into stem and stern post
    u=np.linspace(-1,1,(97,41,15)[q]); t=np.sign(u)*(1-(1-np.abs(u))**1.5)*np.where(u<0,1.10,1.075); K=np.array([[0,hy(x)-math.copysign(2.4*max(0,abs(x)-1)*8*max(0,abs(x)-1),x),hullframe(x)[1]] for x in t]); d=nrm(np.gradient(K,axis=0)); N=np.tile(A(1.,0,0),(len(K),1)); V=np.cross(N,d); 
    pr=[(-.42,-.55),(.42,-.55),(.42,.20),(.62,.24),(.62,.40),(-.62,.40),(-.62,.24),(-.42,.20)]; b.sweep(pr if q==0 else pr[:3]+[(-.42,.4)],K,N,V,W2,closed=True,to=None,away=(0,yc,-60.)) if False else tube(b,pr if q==0 else [(-.45,-.55),(.45,-.55),(.45,.4),(-.45,.4)],K,N,V,W2)
    if q==0: tube(b,[(-.07,.41),(.07,.41),(.07,.45),(-.07,.45)],K[3:-3],N[3:-3],V[3:-3],WHT)
    # frames
    RB={}
    for i,x in enumerate(T):
        R=rib(x,n); RB[i]=R
        for s in(1,-1):
            O=np.column_stack([R[:,0]*s,np.full(n,hy(x)),R[:,1]]); d=nrm(np.gradient(O,axis=0)); Y=np.tile(A(0,1.,0),(n,1)); V=np.cross(d,Y)*s; w=np.linspace(1,.55,n)
            if q==2: tube(b,[(-.3,-.3),(.3,-.3),(.3,.3),(-.3,.3)],O,Y,V,W); continue
            tube(b,[(-.17,-.32),(.17,-.32),(.17,.32),(-.17,.32)],O,Y,V,W,w)
            if q==0: tube(b,[(-.30,.28),(.30,.28),(.30,.34),(-.30,.34)],O,Y,V,W2,w); i%2==0 and tube(b,[(-.035,-.335),(.035,-.335),(.035,-.32),(-.035,-.32)],O[1:-2],Y[1:-2],V[1:-2],'EMIT_fff0d6_3'); b.boxes([O[1]],[(.9,.62,.5)],W2,bev=.05)
        if q==0: # floor plates across the keel with holes to make them light
            z=RB[i][2][1]; b.boxes([(0,hy(x),max(z,hullframe(x)[1]+.55))],[(RB[i][3][0]*1.5,.10,.34)],W2) if abs(x)<.8 else None
    # stringers
    for f in((.30,.50,.66,.80,1.) if q<2 else (1.,)):
        for s in(1,-1):
            P=[]; 
            for x in np.linspace(-.985,.985,(61,23,9)[q]): R=rib(x,41); k=int(round(f*40)); P.append((R[k][0]*s,hy(x),R[k][1]))
            P=np.array(P); d=nrm(np.gradient(P,axis=0)); Nn=np.array([nrm(np.cross(e,UP)) for e in d]); V=np.cross(Nn,d); w=(.16,.20) if f<1 else (.34,.22); tube(b,[(-w[0],-w[1]),(w[0],-w[1]),(w[0],w[1]),(-w[0],w[1])],P,Nn,V,W2 if f<1 else W)
    # plating that was left on, strakes with their butts, ragged where it was taken off
    rs=np.random.default_rng(5)
    if q<2:
        for s in(1,-1):
            for j in range(7):
                f0,f1=.10+.115*j,.10+.115*(j+1)-.006; e=(.62-.10*j+.05*(j%2),-.80+.06*j) if s>0 else (.30-.13*j+.06*(j%2),-.88+.03*j); 
                if e[0]-e[1]<.12: continue
                xs=np.linspace(e[1],e[0],(1+max(2,int((e[0]-e[1])*half/3.4)))); 
                for a0,a1 in zip(xs[:-1],xs[1:]):
                    if rs.random()<.07: continue
                    g=(4,2)[q]; P=[]
                    for u in np.linspace(a0+.0012,a1-.0012,g): R=rib(u,81); F=np.linspace(f0,f1,(4,2)[q])*80; P.append([((np.interp(F_,np.arange(81),R[:,0])+.36+.012*(j%2))*s,hy(u),np.interp(F_,np.arange(81),R[:,1])-.12) for F_ in F])
                    P=np.array(P); b.sheet(P,BR,smooth=True,away=(0,yc,6.)); b.sheet(P-A(.03*s,0,0),BR,smooth=True,to=(0,yc,6.))
    return RB
def tube(b,pr,O,N,V,m,w=None):
    """a closed bar along O; its faces are given their outside from the middle of the bar, whichever way things were drawn"""
    pr=np.asarray(pr,float); k=len(pr); c=pr.mean(0); O,N,V=(np.asarray(x,float) for x in(O,N,V)); w=np.ones(len(O)) if w is None else w; S=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(O,axis=0),axis=1))])
    g=np.cross(N[0],V[0])@nrm(O[1]-O[0]); ar=area(pr)
    for j in range(k):
        a,e=pr[j],pr[(j+1)%k]; P=np.stack([O+N*(p[0]*w)[:,None]+V*(p[1]*w)[:,None] if False else O+N*(p[0]*w[:,None])+V*(p[1]*w[:,None]) for p in(a,e)],1); l=np.linalg.norm(e-a); U=np.stack([np.column_stack([S,0*S]),np.column_stack([S,0*S+l])],1); b.sheet(P,m,U,smooth=len(O)>6,flip=(g*ar)>0,fix=1)
    for i,s in((0,-1),(-1,1)): X=O[i]+np.outer(pr[:,0]*w[i],N[i])+np.outer(pr[:,1]*w[i],V[i]); f=list(range(k)); b.add(X,[f if (g*ar*s)>0 else f[::-1]],pr,m)
def dock(b,q,y0=153.,y1=246.,w=13.6):
    """the dry dock: three steps down all round, a floor with a skin of water, a way of planks along the keel"""
    P=[cham(2*w-1.8*i,(y1-y0)-1.8*i,5.2-.5*i,(0,(y0+y1)/2)) for i in range(4)]; D=.40
    if q==2: b.poly(np.column_stack([P[3],np.full(8,-1.05)]),WA); wall(b,P[0][::-1],-1.05,0,PS); return P[0]
    for i in range(3):
        wall(b,P[i][::-1],-D*(i+1),-D*i,PS); ring(b,P[i+1],P[i],-D*(i+1),PS)
        if q==0: ring(b,off(P[i],-.05),P[i],-D*i+.004,BLK) if i else None; X=off(P[i],-.012); wall(b,X[::-1],-D*i-.10,-D*i-.075,WHT if i==0 else PS)
    b.poly(np.column_stack([P[3],np.full(8,-1.2)]),DS); b.poly(np.column_stack([P[3],np.full(8,-1.13)]),WA)
    for s in(1,-1): # planks either side of the keel, a ramp at each end
        x=s*1.75; a,e=y0+11.,y1-11.; b.boxes([(x,(a+e)/2,-.86)],[(1.7,e-a,.08)],TK,bev=.01 if q==0 else 0); b.cols.append(('box',(x,(a+e)/2,-.92),(1.7,e-a,.2),0))
        if q==0: b.rods([(x+dx,y,-1.2) for y in np.arange(a+1,e,4.) for dx in(-.7,.7)],[(x+dx,y,-.9) for y in np.arange(a+1,e,4.) for dx in(-.7,.7)],.05,BLK,6); b.boxes([(x+dx,(a+e)/2,-.815) for dx in(-.84,.84)],[(.03,e-a,.012)],WHT)
        for y_,g in((y0,1),(y1,-1)): p,r=A(x,y_-g*.3,-.02),A(x,y_+g*11.1,-.86); d=r-p; l=np.linalg.norm(d); u=d/l; X=A(1.,0,0); R=np.stack([X,u,np.cross(X,u)],1); b.boxes([(p+r)/2-R[:,2]*.02],[(1.7,l,.08)],TK,R=[R],bev=.01 if q==0 else 0); b.cols.append((R,(p+r)/2-R[:,2]*.08,(1.7,l,.2)))
    if q==0:
        for y in np.arange(y0+14,y1-12,7.8): b.boxes([(0,y,-.98)],[(1.5,.8,.62)],TK,bev=.03); b.boxes([(0,y,-.66)],[(1.1,.7,.10)],BLK)
    return P[0]
def steps_(P,D=.40): return P
def mast(b,q,x,y,a,col,h=11.):
    """a pole with a long flag held top and bottom"""
    if q==2: return
    b.rod((x,y,0),(x,y,h),.075,W,(10,5)[q],r2=.05); 
    with b.at((x,y,0),Rz(a)):
        t=np.linspace(0,1,(13,3)[q]); Z=h-.5-5.6*t; dx=.05*np.sin(t*5.); F=lambda s:np.stack([np.column_stack([np.full(len(t),.14),dx+s*.004,Z]),np.column_stack([np.full(len(t),1.24),dx*1.6+s*.004,Z])],1); [b.sheet(F(s),col,flip=s<0,smooth=True,fix=1) for s in(1,-1)]; b.rods([(0,0,h-.5),(0,0,h-6.1)],[(1.3,0,h-.5),(1.3,0,h-6.1)],.018,MT,6)
        if q==0: b.lathe([(.24,0),(.24,.06),(.09,.20)],BLK,14); b.lathe([(.05,0),(.09,.05),(0,.14)],MT,12,(0,0,h))
    b.cols.append(('box',(x,y,1.2),(.2,.2,2.4),0))
def square(q,S):
    """S: the small things of the street (seats, posts, parasols)"""
    b=Big(f'SQR_{q}',21); fl=S['flat']; Y0,Y1=40.,270.; ps=[(x if area(x)>0 else x[::-1]) for x in()]
    pd=cham(27.2,93.,5.2,(0,199.5)); hole(b,A([-H,150],[H,150],[H,251.5],[-H,251.5]),[pd],0,PV); fl(b,-H,H,40,139.8,0,PV); fl(b,-H,H,139.8,150.2,0,PD); fl(b,-H,H,251.5,268.6,.05 if q else .04,PV)
    # ---- the water of the dock, its hull
    dock(b,q); ark(b,q)
    # ---- basins
    B1=bracket((1.5,60),.10); B2=bracket((-21,112),pi+.5,11,7.4,4.2,-.95); B3=ngon(6,4.6,(-16,80),.18); B4=ngon(8,3.4,(6,92),.2); B5=bracket((-30,57),-pi/2-.25,8.5,6.2,3.6,.95)
    basin_(b,q,B1,ball=(3.2,64.2)); basin_(b,q,B2); basin_(b,q,B3); basin_(b,q,B5,ball=None)
    if q==0: # in the six-sided one a dish of black glass, tilted
        b.lathe([(0,.0),(1.4,.10),(2.1,.42),(2.16,.46),(2.1,.47),(1.4,.17),(0,.08)],BLK,40,(-16,80,.55),Ry(.18)@Rx(.1),sharp=False); b.lathe([(.5,-.3),(.3,.2)],BLK,16,(-16,80,.4))
        for i in range(12): a=i*pi/6+.18; b.lathe([(.05,0),(.05,.05),(.02,.06)],MT,8,(-16+3.*math.cos(a),80+3.*math.sin(a),.34))
    # a ring of flowers round a well
    if q<2: r8=ngon(24 if q==0 else 10,4.0,(6,92)); I=off(r8,-1.5); wall(b,r8,0,.46,BLK); ring(b,off(r8,-.3),r8,.46,BLK); ring(b,I,off(r8,-.3),.40,LW); wall(b,I[::-1],.1,.46,BLK); ring(b,off(I,-.12),I,.46,BLK); b.poly(np.column_stack([off(I,-.12),np.full(len(I),.33)]),WA); b.cols.append(('prism',r8,-.1,.46))
    if q==0: [tree(6+3.1*math.cos(a),92+3.1*math.sin(a),.36,4,.62) for a in np.linspace(0,2*pi,12)[:-1]]
    # ---- drums, shells, sails
    for x,y,k,s,a in((-14,50,1,1.0,.1),(-39,70,1,1.1,0),(-39,84,1,.95,0),(-39,98,1,1.1,0),(16,78,2,.95,.2),(-6,104,1,1.,.3),(17,113,2,1.05,0),(-34,132,2,1.,.1),(4,130,1,1.05,.15),(20,132,1,.95,0)): drum(b,q,x,y,k,s,a)
    shell(b,q,-26.5,93,.5); shell(b,q,14,99.5,2.6,5,-1); shell(b,q,-8,122,.2,5)
    for x,y,a in((-3,78,.55),(9.5,106.5,-.35),(-22,68,2.75),(-22,126,.25)): sail(b,q,x,y,a)
    # ---- the steps along the side, a parapet with blocks, drums on top
    z=flight(b,q,27.,46.2,50.,134.)
    if q<2: b.boxes([(46.0,92,z+.45)],[(.5,84,.9)],PS,bev=.03 if q==0 else 0); b.boxes([(46.0,y,z+.65) for y in np.linspace(51,133,9)],[(1.0,1.6,1.3)],PS,bev=.04 if q==0 else 0); b.cols.append(('box',(46.,92,z+.45),(1.0,84,.9),0))
    for y,k in((58,2),(76,1),(94,2),(112,1),(127,2)):
        x=40.; r=1.75
        if q<2: b.lathe([(r,z),(r,z+1.05),(r-.05,z+1.1),(r-.26,z+1.1),(r-.29,z+.8)],PS,(36,12)[q],(x,y,0)); b.lathe([(r-.28,z+.92),(0,z+.98)],LW,(24,10)[q],(x,y,0),sharp=False); b.cols.append(('prism',ngon(12,r,(x,y)),z,z+1.1))
        tree(x,y,z+.92,k,1.)
    if q==0:
        for y in(67,85,103,120): bench(b,42.6,y,z,pi/2)
        for y in(49.2,134.8): b.rods([(27.6,y,0),(30,y,z),(44,y,z)],[(27.6,y,.95),(30,y,z+.95),(44,y,z+.95)],.03,MT,8); b.rod((27.6,y,.95),(30,y,z+.95),.03,MT,8); b.rod((30,y,z+.95),(44,y,z+.95),.03,MT,8)
        for yy,g in((50.,-1),(134.,1)): # a ramp at either end for wheels
            R=np.stack([A(1,0,0),A(0,1,0),UP],1); l=7.; an=math.atan2(z,l); Rr=Rx(-g*an) ; c=A(36.,yy+g*l/2*1.,z/2-.05); b.boxes([c],[(3.2,l/math.cos(an),.1)],PT,R=[Rr]); b.cols.append((Rr,c-A(0,0,.05),(3.2,l/math.cos(an),.2)))
    # ---- lines and rings let into the slabs
    if q==0:
        for x0,y0,x1,y1 in((-47,41,-6,139),(-27,41,-15,139),(26,41,-2,139),(-47,90,26,72),(-47,120,26,128)): d=A(x1-x0,y1-y0); l=np.linalg.norm(d); b.boxes([((x0+x1)/2,(y0+y1)/2,.004)],[(l,.16,.012)],DS,R=[Rz(math.atan2(d[1],d[0]))])
        for r in(8.,13.,19.5): P=ngon(72,r,(-16,80)); k=[i for i in range(72) if not -999>i]; ring(b,P,off(P,.20),.006,DS)
        b.boxes([(x,139.5,.006) for x in(0,)]+[(0,150.5,.006)],[(L,.30,.016)],DS); b.boxes([(0,y,.006) for y in(140.35,149.65)],[(L,.30,.016)],'MEGA_53585a_.6_.5_g')
        for x,y,a in((-46,60,0),(-46,104,0),(24,60,pi),(24.6,120,pi),(-20,142,pi/2),(20,148,-pi/2),(-46.4,170,0),(-46.4,212,0),(46.4,170,pi),(46.4,212,pi),(-30,262,-pi/2),(30,262,-pi/2),(0,262,-pi/2)): lamp(b,q,x,y,.04 if y>251 else 0,a,6.2)
        S['totem'](b,-4,46,0,0); S['totem'](b,-26,152.6,0,.4); bins(b,22,50,0,0); bins(b,-44,112,0,pi/2); bins(b,23,152.5,0,0); bins(b,-23,247,0,0)
        rack=S['rack']; rack(b,-44.6,126,0,pi/2); rack(b,44.6,238,0,-pi/2)
        # the plate that tells what this is
        with b.at((-6.4,151.4,0),Rz(0)): b.boxes([(0,0,.45)],[(1.7,.5,.9)],PS,bev=.04); R=Rx(-.55) if False else Rx(.62); b.boxes([(0,-.02,.98)],[(1.5,.6,.05)],BR,R=[R],bev=.01); c=A(0,-.02,.98)+R[:,2]*.028; b.add([c+R[:,0]*sx*.68+R[:,1]*sy*.25 for sx,sy in((-1,-.55),(1,-.55),(1,.55),(-1,.55))],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],'DECAL_KEEL SQUARE')
        b.cols.append(('box',(-6.4,151.4,.5),(1.7,.6,1.),0))
    for x,c in((-24,'PLAIN_8e2430_.85'),(-16,'PLAIN_234a78_.85'),(16,'PLAIN_234a78_.85'),(24,'PLAIN_8e2430_.85')): mast(b,q,x,137.4,0,c); mast(b,q,x,152.4 if abs(x)>20 else 152.8,0,c) if abs(x)>14 else None
    # ---- groves on both sides of the dock
    for s in(1,-1):
        for i,(y,k) in enumerate(((164,1),(181,2),(198,1),(215,2),(232,1))):
            x=s*(31. if i%2 else 25.5); Q=ngon(6,4.4,(x,y),.52); bed(b,q,Q,0,.46,BLK); tree(x-1.2,y+.8,.4,k,1.15); tree(x+1.8,y-1.1,.4,(k+1)%3,.8); q==0 and [tree(x+2.6*math.cos(a),y+2.6*math.sin(a),.4,4,.8) for a in(.6,2.4,4.6)]
            if q==0: bench(b,x+s*0,y+(6.4 if i%2 else -6.4),0,pi if i%2 else 0); bench(b,s*16.6,y,0,-s*pi/2) if i in(1,2,3) else None
        for y in(172.5,223.5): drum(b,q,s*41.,y,0 if y<200 else 3,.9)
    if q==0: # tables between the trees
        for x,y,c in((38.5,190,'MEGA_e9e4d6_.8_0_w'),(41.5,198,'MEGA_8e2430_.8_0_w'),(37.5,206,'MEGA_e9e4d6_.8_0_w'),(-38.5,190,'MEGA_234a78_.8_0_w'),(-41.5,198,'MEGA_e9e4d6_.8_0_w'),(-37.5,206,'MEGA_234a78_.8_0_w'),(-8,133,'MEGA_e9e4d6_.8_0_w'),(-13,135.5,'MEGA_8e2430_.8_0_w')): S['parasol'](b,x,y,0,c); [S['chair'](b,x+math.cos(a)*.85,y+math.sin(a)*.85,0,a-pi/2) for a in(.2,2.3,4.4)]
    S['stall'](b,q,-33.,119.,0,.4); S['stall'](b,q,20.,122.,2,pi-.3); S['stall'](b,q,38.,160.,1,pi); S['stall'](b,q,-38.,160.,3,0.)
    # ---- the edge of the band as everywhere
    if q<2:
        b.boxes([(0,269.6,.31)],[(L,2.,.62)],CC); b.boxes([(0,268.5,.54)],[(L,.06,.05)],WHT if q==0 else W2)
        for i,x in enumerate((-36,-12,12,36)): bed(b,q,rr(7.2,2.6,1.2,3 if q==0 else 1,(x,257)),.04,.5); tree(x-1.6,257,.5,1 if i%2 else 2,.75); tree(x+2,257,.5,4,1.1); q==0 and bench(b,x+7,266.8,.04,0)
    if q==0: rail(b,A((-H,270.4),(0,270.4),(H,270.4)),.62,closed=False)
    b.cols+=[('box',(0,270.6,1.2),(L,.8,2.4),0),('box',(0,260,-.48),(L+.1,17.1,1.04),0),('box',(0,269.6,.1),(L+.1,2.,1.04),0)]
    b._hole=pd; return b
def floorcol(c,pd):
    """the floor for feet: open where the dock is"""
    M='PLAIN_ff00ff_.5'; hole(c,A([-H-.05,40],[H+.05,40],[H+.05,251.6],[-H-.05,251.6]),[pd],0,M); P=[cham(27.2-1.8*i,93.-1.8*i,5.2-.5*i,(0,199.5)) for i in range(4)]
    for i in range(3): wall(c,P[i][::-1],-.4*(i+1),-.4*i,M); ring(c,P[i+1],P[i],-.4*(i+1),M)
    c.poly(np.column_stack([P[3],np.full(8,-1.2)]),M)
    # the hull: its keel, and its ribs as far up as a hand reaches
    c.boxes([(0,199.5,-.5)],[(1.1,54,1.1)],M)
    for x in np.linspace(-.985,.985,23):
        R=rib(x,17)
        for s in(1,-1):
            for i in range(0,16,2):
                a,e=R[i],R[min(16,i+2)]
                if a[1]>3.2: break
                d=e-a; l=np.linalg.norm(d); c.boxes([(s*(a[0]+e[0])/2,199.+x*39.,(a[1]+e[1])/2)],[(l,.4,.62)],M,R=[Ry(-math.atan2(d[1],d[0]*s))])
