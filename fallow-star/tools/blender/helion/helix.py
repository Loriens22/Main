"""Helix Central, the great interchange (pictures 02 and 09): a round hall 156 m across under a wheel of forty-two blades with an open hub, three floors of trains, and round it four gardens that climb in terraces.
Middle at sector 150, n 0. x spinward, y away from the port, z up. Everything repeats after a half turn, the gardens after a quarter.
helix.py [shot v=abc] -> raw/hel_helix.glb, src/helion/helix.json. STH the station under the roof, HLX floors, walls, pillars, HRO the roof with its hub, HGA one garden"""
from hs import *
import station as SN
reset(); OUT=[]; BOOK={}
SL=4600*math.radians(1.2); HS=SL/2; G0=.02; P1=17.5; UP=P1-G0; P2=P1+UP; NB=42; DA=2*pi/NB; RW=77.78; RF_=77.3; YT=34.; HB='MEGA_2c3540_.42_.55_h'; HB2='MEGA_3b4652_.45_.5_m'; SOF='MEGA_d9dcda_.6_0_w'
pol=lambda r,a: A(r*math.cos(a),r*math.sin(a)); rad=math.radians
def warp(v):
    """to the curve of the city: truly round inside the hall and high up, six flat sectors outside on the ground"""
    x,y,z=v[:,0],v[:,1],v[:,2]; k=np.clip(np.round(x/SL),-1,1); f=k*SL/4600; u=x-k*SL; X0=np.sin(f)*(RG-z)+np.cos(f)*u; Z0=RG-np.cos(f)*(RG-z)+np.sin(f)*u; X1=(RG-z)*np.sin(x/RG); Z1=RG-(RG-z)*np.cos(x/RG)
    w=np.clip((z-3)/10,0,1); w=w*w*(3-2*w); w=np.where(np.hypot(x,y)<77.9,1.,w); return np.column_stack([X0*(1-w)+X1*w,y,Z0*(1-w)+Z1*w])
def fitw(o): me=o.data; n=len(me.vertices); a=np.empty(n*3,np.float32); me.vertices.foreach_get('co',a); me.vertices.foreach_set('co',warp(a.reshape(-1,3).astype(float)).astype(np.float32).reshape(-1)); me.update(); return o
def notes():
    o={}
    for k,L in FX.items(): o[k]=[[*(round(float(x),3) for x in warp(A(*r[:3])[None])[0]),*r[3:]] for r in L]
    return o
raw=lambda: {k:[r[:4] for r in L] for k,L in FX.items() if k in('esc','seat','npc','door','psd')}
# ------------------------------------------------ flat floors of any outline
def slices(P,H,step=12.,ys=None):
    """the outline P without the holes H as convex pieces, none of them long enough to feel the curve"""
    from mathutils.geometry import tessellate_polygon
    L=[np.asarray(P,float)]+[np.asarray(h,float)[::-1] for h in H]; V_=np.vstack(L); o=[]
    for t in tessellate_polygon([[(x,y,0) for x,y in q] for q in L]):
        T=V_[list(t)]; T=T if area(T)>0 else T[::-1]
        if abs(area(T))<1e-5: continue
        for ax in(0,1):
            pass
        S=[T]
        for ax in(0,1):
            N_=[]
            for Q in S:
                a,e=Q[:,ax].min(),Q[:,ax].max(); C=sorted({c for c in np.arange(math.ceil(a/step),math.floor(e/step)+1)*step}|({c for c in(-HS,HS) if a<c<e} if ax==0 else set()));
                for c in [c for c in C if a+1e-6<c<e-1e-6]: lo=clip(Q,ax,c,1); Q=clip(Q,ax,c,-1); len(lo)>2 and N_.append(lo)
                len(Q)>2 and N_.append(Q)
            S=N_
        o+=S
    return [q for q in o if abs(area(q))>1e-4]
def clip(Q,ax,c,s):
    """what lies below (s 1) or above (s -1) the line"""
    o=[]
    for i in range(len(Q)):
        a,b=Q[i-1],Q[i]; da,db=(a[ax]-c)*s,(b[ax]-c)*s
        if (da<=0)!=(db<=0): o.append(a+(b-a)*da/(da-db))
        if db<=0: o.append(b)
    return np.array(o)
def lay(b,S,z,m,down=False):
    for Q in S: b.poly(np.column_stack([Q,np.full(len(Q),z)]),m,down)
def arc(r,a0,a1,n): return [pol(r,a0+(a1-a0)*i/n) for i in range(n+1)]
def deck(b,q,P,H,z,top=STO,und=SOF,t=.8):
    """a floor in the air: what one stands on, its underside, and the shape for the feet"""
    S=slices(P,H); lay(b,S,z,top); lay(b,S,z-t,und,True); b.cols+=[('flat',Q,z) for Q in S]
    for Q in(P,*H): Q=np.asarray(Q); R_=np.vstack([Q,Q[:1]]); [b.sheet(A([(*a,z-t),(*a,z)],[(*c,z-t),(*c,z)]),W2,None,False) for a,c in zip(R_[:-1],R_[1:]) if np.linalg.norm(c-a)>1e-3] if q<2 else None
def edge(b,q,P,z,glow=True):
    """the rim of a floor along a line with its parapet of glass"""
    P=[A(*p[:2]) for p in P]
    for p,r in zip(P[:-1],P[1:]):
        L=np.linalg.norm(r-p); c=(p+r)/2; t=math.atan2(r[1]-p[1],r[0]-p[0])
        if L<.05: continue
        b.boxes([(*c,z-.36)],[(L+.10,.16,.98)],W2,R=[Rz(t)]); b.col((*c,z+.3),(L+.06,.12,1.5),Rz(t))
        if q<2: rail(b,[p,r],z+.06,STL,1.06,True,False)
        if q==0 and glow: b.boxes([(*c,z-.89)],[(L-.2,.06,.03)],WRM,R=[Rz(t)])
# ------------------------------------------------ the roof
RH,RE=30.,107.
def zr(r): t=np.clip((np.asarray(r,float)-RH)/(RE-RH),0,1); return 46+25*(1-t)**1.75
rise=lambda r: .30+.0200*np.asarray(r,float)
rend=lambda k: 86.+(k%7)*3.4
def under(r,v): return zr(r)+v*rise(r)-(.20+.34*(1-v*v))
def roof(q):
    b=Big(f'HRO_{q}',61); nr=(13,7,4)[q]; nv=(7,4,3)[q]
    for k in range(NB):
        a=k*DA; e=rend(k); R_=RH+(e-RH)*np.linspace(0,1,nr)**.92; V_=np.linspace(-1,1.07,nv); r,v=np.meshgrid(R_,V_,indexing='ij'); f=a+v*DA/2; X=np.stack([r*np.cos(f),r*np.sin(f)],-1); up=np.concatenate([X,(zr(r)+v*rise(r)+.42*(1-v*v)*np.minimum(1,(r-RH)/20+.3))[...,None]],-1); lo=np.concatenate([X,under(r,v)[...,None]],-1); c=A(*pol(60,a),20)
        uv=np.stack([r,v*r*DA/2],-1); j=max(1,nr*2//3) if q==0 else nr-1
        b.sheet(up,HB if k%7 else HB2,uv,True,away=c); b.sheet(lo,SOF,uv,True,to=c)
        for i in(0,-1): b.sheet(np.stack([up[:,i],lo[:,i]],1),W if i else HB2,None,False,**({'to':A(*pol(60,a+(1 if i else -1)*DA*2),52)})) # the lit upper edge, the lower one
        b.sheet(np.stack([up[-1],lo[-1]],1),W,None,False,to=A(*pol(200,a),40))
        # glass between the high edge of this blade and the low edge of the next
        n=nr if q==0 else 4; R2=np.linspace(RH,min(e,rend(k+1),RW+.3) if q<2 else 78,n); f1,f2=a+DA/2*1.0,a+DA/2; hi=np.column_stack([R2*np.cos(f1),R2*np.sin(f1),under(R2,1.)]); lo2=np.column_stack([R2*np.cos(f2),R2*np.sin(f2),zr(R2)-rise(R2)+.05]); b.sheet(np.stack([hi,lo2],1),GL,None,False,fix=0)
        if q==0:
            i=np.arange(0,nr,2); b.rods(np.column_stack([R2*np.cos(f1),R2*np.sin(f1),under(R2,1.)])[i],np.column_stack([R2*np.cos(f2),R2*np.sin(f2),zr(R2)-rise(R2)])[i],.07,W2,6); w=A(-math.sin(a),math.cos(a),0)
            # a keel below each blade, and a line of light along it
            K=np.linspace(33,76,9); O=np.column_stack([K*math.cos(a),K*math.sin(a),under(K,0.)-.02]); b.sweep([(-.10,-.9),(.10,-.9),(.22,.1),(-.22,.1)],O,np.tile(w,(9,1)),np.tile(A(0,0,1),(9,1)),W2,closed=True,low=True); b.rods(O[1:-1]-A(0,0,.93),O[2:]-A(0,0,.93),.05,WHT,4)
        elif q==1: K=A(33,55,76); O=np.column_stack([K*math.cos(a),K*math.sin(a),under(K,0.)-.45]); b.rods(O[:-1],O[1:],.35,W2,4)
        PIL=(k%3==1 and k not in(10,31)) or k in(9,11,30,32)
        if q<2 and PIL: # arms that carry the blades outside
            for s in(1,-1): r1=min(e-5,93.); b.rod((*pol(78.3,a+DA/2),33.),(*pol(r1,a+DA/2+s*DA*.36),float(zr(r1))+(s*.72)*float(rise(r1))-.6),.42,W,(12,6)[q],.22);
        if q<2 and PIL: b.rod((*pol(78.3,a+DA/2),0),(*pol(78.3,a+DA/2),33.4),.55,W,(14,7)[q],.46); b.col((*pol(78.3,a+DA/2),4),(1.1,1.1,8))
    # the hub: rings of white, vanes of dark metal between them, and the hole in the middle
    g=(84,42,24)[q]; b.lathe([(RH+1.5,68.6),(RH+1.7,70.4),(RH+.4,72.6),(RH-1.2,73.0)],HB2,g,flip=True,sharp=False); b.lathe([(RH-1.2,73.0),(RH-1.2,73.9),(RH-3.2,74.3),(RH-3.2,73.2)],W,g,flip=True); b.lathe([(20.4,75.0),(20.4,76.8),(18.0,77.3),(16.6,76.6),(16.4,74.)],W,g,flip=True); b.lathe([(16.4,74.),(17.6,70.),(17.6,64.),(15.4,62.4)],D,g,flip=True); b.lathe([(15.4,62.4),(15.2,61.0),(16.6,60.4),(24.,60.6),(29.6,62.2),(31.4,66.),(31.5,68.6)],SOF,g,flip=True,sharp=False); b.lathe([(26.8,73.2),(26.8,72.0),(20.4,72.6),(20.4,75.)],D,g,flip=True)
    n=(84,42,0)[q]; t=np.arange(n)*2*pi/max(n,1); n and b.boxes([(23.6*math.cos(x),23.6*math.sin(x),74.0) for x in t],[(6.2,.16,2.0)],HB2,R=[Rz(x)@Rx(.62) for x in t])
    if q==0:
        for r,z,m,w in((15.32,61.6,WHT,.06),(24.2,60.53,WRM,.05),(28.0,61.55,WHT,.05)): t=np.linspace(0,2*pi,85); C_=np.column_stack([r*np.cos(t),r*np.sin(t),t*0+z]); b.rods(C_[:-1],C_[1:],w,m,4)
        t=np.arange(42)*DA; b.boxes([(17.1*math.cos(x),17.1*math.sin(x),67.) for x in t],[(.6,.22,5.6)],W2,R=[Rz(x) for x in t]); b.boxes([(28.*math.cos(x),28.*math.sin(x),74.5) for x in t[::3]],[(.5,.5,.6)],WHT,bev=.1); b.boxes([(19.2*math.cos(x),19.2*math.sin(x),77.3) for x in t[::6]],[(.22,.22,.5)],RED)
        # the ring of boards that hangs over the lines
        R0=10.6; t=np.linspace(0,2*pi,73); b.lathe([(R0-.30,49.3),(R0+.42,49.3),(R0+.42,49.55),(R0-.30,49.55),(R0-.30,49.3)],W2,72,flip=True); b.lathe([(R0-.30,46.75),(R0+.42,46.75),(R0+.42,47.),(R0-.30,47.),(R0-.30,46.75)],W2,72,flip=True); C_=np.column_stack([(R0+.06)*np.cos(t),(R0+.06)*np.sin(t),t*0+46.72]); b.rods(C_[:-1],C_[1:],.06,WRM,4)
        for i in range(8): x=(i+.5)*pi/4; b.rod((R0*math.cos(x),R0*math.sin(x),49.5),(16.*math.cos(x),16.*math.sin(x),61.),.05,STL,8); y=i*pi/4; board(b,q,(R0*math.cos(y),R0*math.sin(y),48.15),y,6.2,1.9,('dep','way')[i%2] if False else 'dep',0)
    # the eight great arms from the second floor to the hub
    for i,(x,y) in enumerate(COL8):
        a=math.atan2(y,x); r0=math.hypot(x,y); k=(13,7,4)[q]; t=np.linspace(0,1,k); Rr=r0+(28.6-r0)*t**1.55; Zz=P2-1.+(62.5-P2+1.)*(1-(1-t)**1.35); O=np.column_stack([Rr*math.cos(a),Rr*math.sin(a),Zz]); T=nrm(np.gradient(O,axis=0)); N=np.tile(A(-math.sin(a),math.cos(a),0),(k,1)); H=np.cross(T,N); m=(18,10,6)[q]; u=np.linspace(0,2*pi,m+1); w=1.35-.45*t; d=2.0-.7*t; cs,sn=np.sign(np.cos(u))*np.abs(np.cos(u))**.65,np.sign(np.sin(u))*np.abs(np.sin(u))**.65; X=O[:,None]+N[:,None]*(cs[None]*w[:,None])[...,None]*.62+H[:,None]*(sn[None]*d[:,None])[...,None]*.62; b.sheet(X,W,None,True,away=O.mean(0))
        if q==0: G_=O+H*(d*.63)[:,None]*(1 if (H[5]@A(-math.cos(a),-math.sin(a),-1))>0 else -1); b.rods(G_[1:-1],G_[2:],.05,WHT,4)
    return b
COL8=[(sx*53.5,sy*16.4) for sx in(1,-1) for sy in(1,-1)]+[(sx*28.,sy*48.5) for sx in(1,-1) for sy in(1,-1)]
# ------------------------------------------------ the wall of glass
BR=[(rad(45),12.,3.1),(rad(135),12.,3.1),(rad(225),12.,3.1),(rad(315),12.,3.1)] # the bridges to the gardens: way they run, offset to the left, half width
PORT=[(0.,0.,7.5,12.6,24.6),(pi,0.,7.5,12.6,24.6)]+[(d,s*YT,5.9,30.2,43.2) for d in(0.,pi) for s in(1,-1)]+[(d,o,w,P1-.1,P1+3.9) for d,o,w in BR]
GATES={10:0,11:0,31:0,32:0,2:1,23:1,40:1,19:1}
def glass(b,q):
    hw=RW*math.tan(DA/2)
    for k in range(NB):
        a=k*DA; d=A(math.cos(a),math.sin(a)); t=A(-math.sin(a),math.cos(a)); op=[]
        for dr,o,w,z0,z1 in PORT:
            e=A(math.cos(dr),math.sin(dr)); n=A(-e[1],e[0]); c=d*RW
            if c@e<20: continue
            den=t@n
            if abs(den)<1e-6: continue
            l=sorted(((o-w-c@n)/den,(o+w-c@n)/den)); l0,l1=max(l[0],-hw),min(l[1],hw)
            if l1-l0>.02: op.append((l0,l1,z0,z1))
        if k in GATES: op.append((-2.9,2.9,G0-.1,3.05))
        Y=sorted({round(float(v),4) for v in np.linspace(-hw,hw,(5,3,2)[q])}|{round(v,4) for e in op for v in e[:2]}); Z=sorted({G0,3.05,7.8,12.6,P1-.1,P1+3.9,24.6,30.2,36.6,43.2} if q==0 else {G0,12.6,24.6,43.2}|{v for e in op for v in e[2:]})
        top=lambda y: float(under(RW,1.))-.0 if False else float(zr(RW)-rise(RW)-.2+(y/hw+1)*rise(RW))
        with b.at((0,0,0),Rz(a)):
            for y0,y1 in zip(Y[:-1],Y[1:]):
                if y1-y0<.03: continue
                m=(y0+y1)/2
                for z0,z1 in zip(Z[:-1],Z[1:]):
                    if any(e[0]-.01<m<e[1]+.01 and e[2]-.01<(z0+z1)/2<e[3]+.01 for e in op): continue
                    b.sheet(A([(RW,y0,z0),(RW,y0,z1)],[(RW,y1,z0),(RW,y1,z1)]),GL,None,False,fix=0); q<2 and b.boxes([(RW,m,z1)],[(.16,y1-y0,.12)],W2)
                    if z0<P1+4: b.col((RW,m,(z0+z1)/2),(.14,y1-y0,z1-z0))
                b.sheet(A([(RW,y0,Z[-1]),(RW,y0,top(y0))],[(RW,y1,Z[-1]),(RW,y1,top(y1))]),GL,None,False,fix=0)
            if q==0:
                for y in Y[1:-1]:
                    zs=[(z0,z1) for z0,z1 in zip(Z[:-1],Z[1:]) if not any(e[0]+.01<y<e[1]-.01 and e[2]-.01<(z0+z1)/2<e[3]+.01 for e in op)]; b.boxes([(RW,y,(z0+z1)/2) for z0,z1 in zs]+[(RW,y,(Z[-1]+top(y))/2)],[(.18,.09,z1-z0) for z0,z1 in zs]+[(.18,.09,top(y)-Z[-1])],W2)
            # the floors reach the glass: a low ledge with a slot for warm air runs along it
            for zf in(P1,P2):
                cut=sorted([(l0-.05,l1+.05) for l0,l1,z0,z1 in op if z0<zf+1 and z1>zf+1]); E=[-hw]+[v for c in cut for v in c]+[hw]
                for y0,y1 in zip(E[::2],E[1::2]):
                    if y1-y0<.06: continue
                    b.boxes([(RW-.30,(y0+y1)/2,zf-.18)],[(.62,y1-y0,.52)],W2); b.col((RW-.30,(y0+y1)/2,zf-.18),(.62,y1-y0,.52)); q==0 and b.boxes([(RW-.30,(y0+y1)/2,zf+.082)],[(.16,y1-y0-.1,.01)],DK)
            # the foot of the wall, seen from outside
            if k not in GATES: b.boxes([(RW+.12,0,.22)],[(.5,2*hw,.62)],CC)
            for l0,l1,z0,z1 in op:
                if z0<1 or q==2: continue
                l1-l0>1. and b.boxes([(RW,(l0+l1)/2,z) for z in(z0,z1)],[(.5,l1-l0,.3)],W)
            if k in GATES:
                b.boxes([(RW,s*2.98,1.55) for s in(1,-1)],[(.7,.26,3.1)],W2,bev=.04); b.boxes([(RW,0,3.22)],[(.7,6.2,.42)],W2,bev=.04); b.boxes([(RW,0,1.5)],[(.3,.5,3.0)],W2,bev=.03); b.col((RW,0,1.5),(.3,.5,3.)); b.boxes([(RW+1.6,0,3.36)],[(3.2,6.2,.14)],W,bev=.05); b.boxes([(RW+1.6,0,3.27)],[(.12,5.4,.03)],WHT); b.poly([(RW-.6,-2.9,G0),(RW+.62,-2.9,G0),(RW+.62,2.9,G0),(RW-.6,2.9,G0)],STO); b.col((RW,0,-.3),(1.4,5.8,.64)); bulb(b,(RW+1.6,0,3.0))
                for s in(1,-1): sdoor(b,q,(RW,s*1.55,G0),0.,2.3,2.7)
                plate(b,q,(RW+.36,0,3.9),0.,5.4,.62,'name') if q<2 else None; plate(b,q,(RW-.36,0,3.9),pi,5.4,.5,'label','Square' if GATES[k]==0 else 'Lakeside' if k in(2,19) else 'Gardens') if q<2 else None
            # a post on every corner, thin towards the hall
            c=A(RW,hw); zs=[(0.,top(hw))]
            for l0,l1,z0,z1 in op:
                if l1>hw-.05: zs=[(0.,z0),(z1,top(hw))]
            b.boxes([(RW-.25,hw,(z0+z1)/2) for z0,z1 in zs],[(1.3,.34,z1-z0) for z0,z1 in zs],W,bev=.05 if q==0 else 0); [b.col((RW-.25,hw,min(z1,22)/2+z0/2),(1.3,.34,min(z1,22)-z0)) for z0,z1 in zs if z0<20]
    # collars where the trains go through
    for dr,o,w,z0,z1 in PORT[:6]:
        with b.at((0,0,0),Rz(dr)):
            x=math.sqrt(78.**2-max(0,abs(o)+(w if o else 0))**2)-(1. if o else 0); O_=o; xm=math.sqrt(78**2-max(0,abs(o)-w)**2)+1.4; P=rr(2*w,z1-z0,1.7,(6,3,2)[q],(O_,(z0+z1)/2)); Q=off(P,.55); P3=np.vstack([P,P[:1]]); Q3=np.vstack([Q,Q[:1]]); S=lambda e,x: np.column_stack([np.full(len(e),x),e])
            b.sheet(np.stack([S(P3,x),S(P3,xm)],1),W2,None,True,to=(x,O_,(z0+z1)/2)); b.sheet(np.stack([S(Q3,x),S(Q3,xm)],1),W,None,True,away=(x,O_,(z0+z1)/2)); [b.sheet(np.stack([S(P3,v),S(Q3,v)],1),W,None,False,to=(v+f*30,O_,(z0+z1)/2)) for v,f in((x,-1),(xm,1))]
            if q==0: L=S(off(P,.18),xm+.03); L=np.vstack([L,L[:1]]); b.rods(L[:-1],L[1:],.05,CYA,4)
# ------------------------------------------------ floors
E62,S118=rad(62.),rad(118.); RT=64.
def fl(a,r=RT,half=None):
    """a flight along the chord at angle a: where its foot stands, which way it climbs"""
    h=(escrun(UP) if half is None else half)/2; m=pol(r,a); d=A(math.sin(a),-math.cos(a)); return m-d*h,math.atan2(d[1],d[0])
def openg(p,a,s0,s1,w=1.75):
    d=A(math.cos(a),math.sin(a)); n=A(-d[1],d[0]); return np.array([p+d*s0-n*w,p+d*s1-n*w,p+d*s1+n*w,p+d*s0+n*w])
LIFT=lambda e,x: openg(A(x,e),0,0,0)
def shaft(x,y,a): d=A(math.cos(a),math.sin(a)); n=A(-d[1],d[0]); c=A(x,y); return np.array([c-d*1.32-n*1.40,c+d*1.10-n*1.40,c+d*1.10+n*1.40,c-d*1.32+n*1.40])
R1=50.
def floors(b,q):
    rn=escrun(UP); rs=strun(UP,3); rs2=strun(UP,2); n=(28,14,8)[q]
    for h in(0,1):
        with b.at((0,0,0),Rz(h*pi)):
            T=lambda P: turn(np.asarray(P,float),0)
            pe,ae=fl(E62); ps,as_=fl(S118,RT,rs); as_=as_ # moving stairs one way round, stone stairs the other
            # turned so that both climb towards the middle of the long side
            ps,as_=pol(RT,S118)-A(-math.sin(S118),math.cos(S118))*(rs/2)*-1,math.atan2(-math.cos(S118),math.sin(S118))+0
            ps=pol(RT,S118)-A(math.cos(as_),math.sin(as_))*rs/2
            sh=[(pol(68.,rad(40.)),rad(40.)+pi),(A(62.,14.),pi)]
            # first floor, on the side of y > 0
            a0=math.asin(5.35/RF_); a1=math.asin(14.9/R1); P=[(48.17,5.35)]+arc(RF_,a0,pi-a0,n)+[(-48.17,5.35),(-48.17,14.8)]+arc(R1,pi-a1,pi/2+math.asin(3.5/R1),n//3)+[(-3.5,14.8),(3.5,14.8)]+arc(R1,pi/2-math.asin(3.5/R1),a1,n//3)+[(48.17,14.8)]
            H=[openg(pe,ae,4.4,rn+1.24),openg(ps,as_,4.4,rs)]+[shaft(*p,a) for p,a in sh]
            with_T(b,deck,q,P,H,P1)
            for (p,a,s1),w in zip(((pe,ae,rn+1.24),(ps,as_,rs)),(1.75,1.75)):
                for z in(P1,P2):
                    with b.at((*p,0),Rz(a)): q<2 and well(b,4.4,s1,-w,w,z,'yYx')
            edge(b,q,arc(R1,pi-a1,pi/2+math.asin(3.5/R1),n//3)+[A(-3.5,14.95)],P1); edge(b,q,[A(3.5,14.95)]+arc(R1,pi/2-math.asin(3.5/R1),a1,n//3),P1)
            for s in(1,-1): q<2 and glasswall(b,q,(s*48.2,5.42),(s*76.9,5.42),P1,P1+2.9,3.,1,t=.08) if s>0 else q<2 and glasswall(b,q,(-76.9,5.42),(-48.2,5.42),P1,P1+2.9,3.,1,t=.08); b.boxes([(s*62.5,5.30,P1-.36)],[(28.6,.16,.98)],W2); q<2 and glasswall(b,q,(s*76.9,7.9 if s<0 else 5.42),(s*76.9,5.42 if s<0 else 7.9),P1,P1+2.9,3.,1,t=.08)
            # second floor: the outer part
            b0=math.asin(39.23/RF_); P=arc(RF_,b0,pi-b0,n); H=[openg(pe,ae,4.4,rn+1.24),openg(ps,as_,4.4,rs),shaft(*sh[0][0],sh[0][1])]; with_T(b,deck,q,P,H,P2)
            # the moving stairs, the stairs of stone, from the ground up both floors
            for z in(G0,P1):
                n_=A(-math.sin(ae),math.cos(ae)); esc(b,q,(*(pe+n_*.78),z),ae,UP,1); esc(b,q,(*(pe-n_*.78),z),ae,UP,-1); stair(b,q,(*ps,z),as_,UP,3.0,3)
            # to the inner platforms, over the open middle
            xe=47.5; q<9 and (esc(b,q,(xe,20.8,P1),pi,UP,1),esc(b,q,(xe,22.4,P1),pi,UP,-1),stair(b,q,(-xe-1.,21.6,P1),0,UP,3.0,2))
            lift(b,q,(*sh[0][0],G0),sh[0][1],[0.,UP,2*UP],['Ground','M1','M2 and M3'],top=3.4); lift(b,q,(*sh[1][0],G0),sh[1][1],[0.,UP,2*UP],['Ground','M1','M2 and M3'],top=3.4)
    # second floor: the inner part, with the great opening in the middle
    c0=math.asin(28.77/RF_); P=arc(RF_,-c0,c0,n//3)+arc(RF_,pi-c0,pi+c0,n//3); V0=rr(98.,38.4,13.,(8,4,2)[q]); H=[V0]
    for s in(1,-1): f=lambda P: P*s; H+=[f(openg(A(47.5,21.6),pi,4.4,rn+1.24)),f(openg(A(-48.5,21.6),0,4.4,rs2)),f(shaft(62.,14.,pi))]
    deck(b,q,P,[np.asarray(h) for h in H],P2); edge(b,q,np.vstack([V0,V0[:1]]),P2)
    for s in(1,-1):
        with b.at((0,0,0),Rz(0 if s>0 else pi)): q<2 and (well(b,47.5-rn-1.24,43.1,19.85,23.35,P2,'yYX'),well(b,-44.1,-48.5+rs2,19.85,23.35,P2,'yYx'))
    # tracks of the second floor, their pillars, their edges
    for s in(1,-1):
        with b.at((0,s*YT,UP)): viabody(b,q,-79.,79.,par=False)
        for x in(-24,24):
            with b.at((0,s*YT,0)): viapillar(b,q,x,16.+UP,.72); b.col((x,0,3.),(2.4,2.6,6.))
        for t in(0,pi):
            with b.at((0,s*YT,0),Rz(t)):
                if q==2: b.boxes([(0,5.42,P2+1.3)],[(96,.10,2.6)],'GLASS_dark')
                else: SN.edgewall(b,q,P2,('M2' if s<0 else 'M3',(1 if t==0 else -1)*s))
                for x0,x1 in((48.17,None),(None,-48.17)):
                    y=s*(YT)+(5.42 if t==0 else -5.42); xl=math.sqrt(RF_**2-y*y)-.1; q<2 and glasswall(b,q,(48.0 if x0 else -xl,5.42),(xl if x0 else -48.0,5.42),P2,P2+2.6,3.,1,t=.08)
                yy=5.28; xl=math.sqrt(RF_**2-(YT+(yy if (t==0)==(s>0) else -yy))**2); b.boxes([(0,yy,P2-.38)],[(2*xl,.14,1.02)],W2)
                for sx in(1,-1): xe=math.sqrt(RF_**2-(YT+(6. if (t==0)==(s>0) else -6.))**2)-.05; xl=math.sqrt(RF_**2-(YT+(5.42 if (t==0)==(s>0) else -5.42))**2)-.1; q<2 and glasswall(b,q,(sx*xl,5.42),(sx*xe,6.4),P2,P2+2.6,3.,1,t=.08)
def inlay(b,z,lim):
    """rays and a ring of dark stone let into the floors of the gallery"""
    k=126; t=np.linspace(0,2*pi,k+1); on=lambda a,r: lim(abs(r*math.sin(a)))
    for r,w in((70.4,.34),(76.4,.5)):
        P=np.stack([np.column_stack([(r+d)*np.cos(t),(r+d)*np.sin(t),t*0+z+.004]) for d in(-w/2,w/2)],0); [b.sheet(P[:,i:i+2],STD,None,False,to=A(*pol(r,t[i]),z+30)) for i in range(k) if on(t[i],r) and on(t[i+1],r)]
    for k in range(NB):
        a=(k+.5)*DA
        if on(a,70.6) and on(a,76.1) and not(k in(4,25) or abs((math.degrees(a)%180)-40)<3): b.boxes([(*pol(73.3,a),z-.016)],[(5.6,.16,.04)],STD,R=[Rz(a)],skip=((2,-1),))
def with_T(b,fn,q,P,H,z):
    """deck() in the frame of a half turn: its prisms want real places"""
    R_=b.T[-1][0][:2,:2]; P=np.asarray(P,float)@R_.T; H=[np.asarray(h,float)@R_.T for h in H]; b.T.append((np.eye(3),np.zeros(3))); fn(b,q,P,H,z); b.T.pop()
def ground(b,q):
    n=(84,42,42)[q]; D_=[pol(RF_,i*2*pi/n) for i in range(n)]; box_=rect(2*HS,30.4); S=slices(D_,[box_]); lay(b,S,G0,STO); b.cols+=[('flat',Q,G0) for Q in S]
    O=[pol(78.05,i*2*pi/n) for i in range(n)]; S=slices(rect(289.,279.2),[O],24.); lay(b,S,0.,PV); b.cols+=[('flat',Q,0.) for Q in S]
    if q==2: return
    # rays and rings let into the floor, inside dark on stone, outside pale on grey
    for r,w,m,z in((56.,.5,STD,G0+.004),(76.,.7,STD,G0+.004),(92.,.6,W2,.012),(110.,1.2,PD,.010),(111.4,.3,W2,.013)):
        k=84; t=np.linspace(0,2*pi,k+1); P=np.stack([np.column_stack([(r-w/2)*np.cos(t),(r-w/2)*np.sin(t),t*0+z]),np.column_stack([(r+w/2)*np.cos(t),(r+w/2)*np.sin(t),t*0+z])],0); keep=[i for i in range(k) if not(r<78 and abs(r*math.sin((t[i]+t[i+1])/2))<15.4)]; [b.sheet(P[:,i:i+2],m,None,False,to=A(*pol(r,t[i]),30)) for i in keep]
    for k in range(NB):
        a=(k+.5)*DA;
        for r0,r1,m,z in((52,75.6,STD,G0+.005),(79.5,109.4,PD,.009)):
            if r0<78 and abs(r0*math.sin(a))<16: r0=max(r0,16/max(.01,abs(math.sin(a))));
            if r0>r1-3: continue
            c=pol((r0+r1)/2,a); b.boxes([(*c,z-.02)],[(r1-r0,.22 if r0<78 else .30,.04)],m,R=[Rz(a)],skip=((2,-1),))
    if q==0: [wayl(b,q,(x,16.2),(x,76.8),G0) for x in(-5.8,5.8)]; [wayl(b,q,(x,-16.2),(x,-76.8),G0) for x in(-5.8,5.8)]
def pillars(b,q):
    for x,y in COL8:
        a=math.atan2(y,x); m=(20,10,6)[q]; u=np.linspace(0,2*pi,m+1); t=np.linspace(0,1,(7,4,2)[q]); cs,sn=np.sign(np.cos(u))*np.abs(np.cos(u))**.65,np.sign(np.sin(u))*np.abs(np.sin(u))**.65; w=(.98+.35*(1-t)**3)[:,None]; X=np.stack([cs[None]*w*1.15,sn[None]*w*.86,np.broadcast_to((t*P2)[:,None],(len(t),m+1))],-1)
        with b.at((x,y,0),Rz(a)):
            b.sheet(X,CC,None,True,away=(0,0,17)); b.lathe([(1.9,G0),(1.9,.30),(1.45,.42)],DK,(28,12,8)[q],flip=True); [b.col((0,0,z+3.),(2.5,2.0,6.)) for z in(0,P1,P2)]
            if q==0: b.boxes([(-1.12,0,3.4),(-1.12,0,P1+3.),(-1.12,0,P2+3.)],[(.05,.28,3.2)],CYA); [b.lathe([(1.7,z+.004),(1.7,z+.18),(1.3,z+.26)],DK,28,flip=True) for z in(P1,P2)]
# ------------------------------------------------ what is under the first floor, and on the floors
def front(b,q,x,y0,y1,z0,z1,op=(),m=WLT):
    """the wall of a room towards the hall, with openings (from, to, height)"""
    E=sorted({y0,y1,*[v for o in op for v in o[:2]]})
    for a,c in zip(E[:-1],E[1:]):
        o=next((o for o in op if o[0]<(a+c)/2<o[1]),None); lo=z0+(o[2] if o else 0); b.sheet(A([(x,a,lo),(x,a,z1)],[(x,c,lo),(x,c,z1)]),m,None,False,to=(0,(a+c)/2,z0+3)); b.col((x+.12,(a+c)/2,(lo+z1)/2),(.24,c-a,z1-lo)); o and b.sheet(A([(x,a,lo),(x+.5,a,lo)],[(x,c,lo),(x+.5,c,lo)]),W2,None,False,to=(x,(a+c)/2,z0))
    for o in op: b.boxes([(x,v,z0+o[2]/2) for v in o[:2]],[(.5,.16,o[2])],W2); b.boxes([(x,(o[0]+o[1])/2,z0+o[2]+.08)],[(.5,o[1]-o[0]+.3,.16)],W2)
def shell(b,q,x0,x1,w,h,m=CC):
    """the outside of a room: its back, its two sides, its roof"""
    b.sheet(A([(x1,-w,G0),(x1,-w,h)],[(x1,w,G0),(x1,w,h)]),m,None,False,to=(200,0,3)); b.poly([(x0,-w,h),(x1,-w,h),(x1,w,h),(x0,w,h)],W2); b.col(((x0+x1)/2,0,h-.1),(x1-x0,2*w,.2))
    for s in(1,-1): b.sheet(A([(x0,s*w,G0),(x0,s*w,h)],[(x1,s*w,G0),(x1,s*w,h)]),m,None,False,to=((x0+x1)/2,s*200,3)); b.col(((x0+x1)/2,s*(w-.05),h/2),(x1-x0,.2,h))
    b.col((x1-.05,0,h/2),(.2,2*w,h)); b.boxes([(x0-.4,0,h+.05)],[(1.4,2*w+.4,.35)],W,bev=.06); q<2 and b.boxes([(x0-.9,0,h-.13)],[(.10,2*w-.6,.03)],WRM)
def under_(b,q):
    """four houses under the first floor: a café, the works, a shop, and the desk for questions"""
    X0=59.
    with b.at((0,0,0),Rz(rad(29.))):
        shell(b,q,X0,72.,7.4,5.); front(b,q,X0,-7.4,7.4,G0,5.,[(-6.6,6.6,3.6)])
        if q<2: room(b,q,X0+.24,71.8,-7.1,7.1,G0,4.6,LIN,None,'x'); cafe(b,q,(X0+8.4,0,G0),pi,9.,'Under the Blades'); label(b,q,(X0-.03,0,G0+4.2),pi,'Under the Blades',5.4,.5)
        if q==0:
            for x,y in((55.,-5.2),(55.,-1.8),(55.,1.8),(55.,5.2),(51.8,-3.4),(51.8,0.),(51.8,3.4),(61.6,-5.4),(61.6,5.4)): dine(b,q,(x,y,G0),(x*3+y*5)%3.1,2 if (x+y)%2<1 else 3)
            [pend(b,q,(X0+3.4,y,G0+3.0)) for y in(-5,-2.5,0,2.5,5)]; bulb(b,(X0+4,-3,3.9)); bulb(b,(X0+4,3,3.9)); bulb(b,(54,0,4.6)); [palms(b,q,(50.2,y,G0),.6) for y in(-6.4,6.4)]
    with b.at((0,0,0),Rz(rad(209.))):
        shell(b,q,X0,73.,7.6,5.); front(b,q,X0,-7.6,7.6,G0,5.,[(-6.8,6.8,3.5)])
        if q<2: room(b,q,X0+.24,72.8,-7.3,7.3,G0,4.4,LIN,None,'x'); label(b,q,(X0-.03,0,G0+4.2),pi,'Helix Provisions',5.4,.5); [glasswall(b,q,(X0+.1,a),(X0+.1,e),G0,3.52,1.9,1,t=.08) for a,e in((-6.8,-1.3),(1.3,6.8))]; sdoor(b,q,(X0+.1,0,G0),pi,2.3,2.7)
        if q==0: [rack(b,q,(X0+3.6+j*2.3,s*4.3,G0),0.,4.4,1.6,4,(0,3,1)[j]) for j in range(3) for s in(1,-1)]; cooler(b,q,(X0+13.2,-4.2,G0),pi,3.6); cooler(b,q,(X0+13.2,0.,G0),pi,3.6); rack(b,q,(X0+13.4,4.6,G0),pi,4.4,2.0,5,1,False); till(b,q,(X0+1.6,4.4,G0),0.) if False else till(b,q,(X0+2.0,-5.4,G0),pi/2); npc(b,(X0+2.0,-6.3,G0),pi/2,'till'); bulb(b,(X0+5,-3,3.8)); bulb(b,(X0+5,3,3.8)); bulb(b,(X0+10,0,3.8))
    with b.at((0,0,0),Rz(rad(331.))):
        shell(b,q,X0,72.,7.4,5.); front(b,q,X0,-7.4,7.4,G0,5.,[(-6.6,6.6,3.6)])
        if q<2: room(b,q,X0+.24,71.8,-7.1,7.1,G0,4.6,WLT,None,'x'); label(b,q,(X0-.03,0,G0+4.2),pi,'Questions and luggage',6.4,.5); desk(b,q,(X0+3.4,2.6,G0),pi,8.)
        if q==0:
            for y in(.6,2.6,4.6): npc(b,(X0+4.3,y,G0),pi,'desk'); fx(b,'use',(X0+2.4,y,G0),0.,'info'); b.boxes([(X0+3.6,y+.7,G0+1.24)],[(.03,.5,.32)],DK,bev=.01); fx(b,'scr',(X0+3.62,y+.7,G0+1.24),0.,'desk',.46,.28)
            [lockers(b,q,(X0+12.4,-4.9+d,G0),pi,8,4) for d in(0.,)]; dock(b,q,(X0+12.2,2.4,G0),pi,6); plate(b,q,(X0+12.7,2.4,G0+3.),pi,5.,1.9,'map'); bulb(b,(X0+4,-3,4.)); bulb(b,(X0+4,3,4.)); seats(b,q,(X0+2.4,-4.6,G0),pi,5)
    works(b,q)
def works(b,q):
    """the hall where cars are looked after, behind glass: the car itself is put there by the game"""
    with b.at((0,0,0),Rz(rad(150.))):
        x0,x1,w,h=57.5,74.5,13.,8.6; shell(b,q,x0,x1,w,h);
        if q<2: glasswall(b,q,(x0,w),(x0,-w),G0,h-.2,3.2,3,t=.12,cut=[(w-1.25+9.,w+1.25+9.,2.9)]); sdoor(b,q,(x0,-9.,G0),pi,2.3,2.7,1,W2,'Works of the lines. Staff only'); label(b,q,(x0-.12,2.,G0+7.2),pi,'The works',4.4,.6)
        else: b.sheet(A([(x0,-w,0),(x0,-w,h)],[(x0,w,0),(x0,w,h)]),'GLASS_dark',None,False,to=(0,0,3)); return
        room(b,q,x0+.3,x1-.2,-w+.2,w-.2,G0,h-.4,CC,None,'x',D); c=67.; b.boxes([(c+s*2.6,0,.012) for s in(1,-1)],[(.5,24.,.024)],YEL)
        # stands, gantry, benches, bogie on the floor
        b.boxes([(c+s*1.0,y,.62) for s in(1,-1) for y in(-9,-3,3,9)],[(.5,.7,1.2)],YEL2:='PLAIN_d9a62a_.5_.1',bev=.05); b.boxes([(c+s*1.0,y,.05) for s in(1,-1) for y in(-9,-3,3,9)],[(1.0,1.2,.1)],DK,bev=.02); [b.col((c,y,1.),(3.4,1.2,2.)) for y in(-9,-3,3,9)]
        b.boxes([(c+s*5.6,0,7.2) for s in(1,-1)],[(.4,25.4,.5)],W2,bev=.04); b.boxes([(c,5.,7.55)],[(12.,.9,.6)],YEL2,bev=.05); b.rods([(c-3.4,5.,7.3)],[(c-3.4,5.,4.2)],.03,DK,6); b.boxes([(c-3.4,5.,4.1),(c-3.4,5.,7.0)],[(.3,.3,.4),(.9,1.1,.5)],DK,bev=.05); b.col((c,0,3.7),(3.4,22.2,4.6))
        if q==0:
            for y in(-10,-6.5,6.5,10): b.boxes([(x1-1.0,y,.9)],[(.9,2.6,.08)],WD,bev=.01); b.boxes([(x1-1.0,y+s*1.1,.44) for s in(1,-1)],[(.7,.08,.88)],DK); b.boxes([(x1-1.0+.1*math.sin(i*3+y),y-1.0+i*.34,1.02) for i in range(6)],[(.22,.18,.16)],[STL,COP,DK][int(abs(y))%3],bev=.02); b.boxes([(x1-.35,y,2.)],[(.06,2.6,1.4)],W2); b.boxes([(x1-.42,y-1.1+i*.2,2.+.3*math.sin(i*2.)) for i in range(12)],[(.05,.05,.42)],STL)
            b.boxes([(x0+2.6,-3.,.55),(x0+2.6,-3.,.95)],[(1.4,3.2,.6),(.9,2.6,.3)],D,bev=.08); b.boxes([(x0+2.6+s*.75,-3.+t*1.2,.5) for s in(1,-1) for t in(1,-1)],[(.3,.9,.5)],COP,bev=.06); b.col((x0+2.6,-3.,.6),(1.6,3.4,1.2)); [bulb(b,(x,y,7.4)) for x,y in((62,-7),(62,7),(71,0))]; [npc(b,(x,y,G0),a,'look') for x,y,a in((x1-2.,-6.5,0.),(x0+4.4,-3.,pi))]
def rooms(b,q):
    """on the floors: seats, boards, plants, the room where the lines are watched"""
    if q==2: return
    for h in(0,1):
        with b.at((0,0,0),Rz(h*pi)):
            if q==0:
                for a in(24,33,82,98,142,152): p=pol(73.2,rad(a)); seats(b,q,(*p,P1),rad(a)+pi,6);
                for a in(27.,88.,92.,147.): palms(b,q,(*pol(75.3,rad(a)),P1),.8)
                for a in(50,130,75): p=pol(56.,rad(a)); board(b,q,(*p,P1+4.2),rad(a),3.6,1.0,'dep',4.)
                for a in(36,144): vend(b,q,(*pol(76.2,rad(a)),P1),rad(a)+pi); vend(b,q,(*pol(76.2,rad(a+1.2)),P1),rad(a+1.2)+pi,'PLAIN_dfe4e6_.4_.1'); bins(b,*pol(76.4,rad(a+2.4)),P1,rad(a+2.4)-pi/2)
                for a,k in((20.,'map'),(56.,'map'),(110.,'map'),(158.,'poster')): plate(b,q,(*pol(76.9,rad(a)),P1+1.8),rad(a)+pi,1.9 if k=='map' else 1.2,1.25 if k=='map' else 1.7,k)
                for x in(-6.4,6.4): kiosk(b,q,(x,71.,G0),-pi/2);
                for x,y in((-20.,38.),(20.,38.),(-32.,30.),(32.,30.)): grove(b,q,x,y)
                [seats(b,q,(x,y,G0),a,5) for x,y,a in((-11.,36.,pi/2),(11.,36.,pi/2),(-11.,33.,-pi/2),(11.,33.,-pi/2),(-11.,58.,0.),(11.,58.,pi))]; board(b,q,(0,48.,5.2),pi/2,6.4,1.5,'dep',P1-1.6-5.2,True)
                with b.at((0,26.,0)): b.boxes([(0,0,1.7)],[(.34,.9,3.4)],W2,bev=.05); [fx(b,'scr',(f*.18,0,2.1),0 if f>0 else pi,'pylon',.7,2.2) for f in(1,-1)]; b.col((0,0,1.7),(.34,.9,3.4))
                # platforms of the second floor
                for x in(-30,30): board(b,q,(x,42.4,P2+3.4),0,2.6,.72,'dep',4.,True,'up')
                for x in(-7,7): board(b,q,(x,25.4,P2+3.4),0,2.6,.72,'dep',4.,True,'up')
                for x in(-34,-6,6,34): seats(b,q,(x,42.8,P2),-pi/2,5)
                for x in(-6,6): seats(b,q,(x,24.0,P2),pi/2,5)
                for x in(-9.6,9.6): palms(b,q,(x,21.2,P2),.8)
                for i,(x,y) in enumerate(((-20,41.4),(-4,41.),(14,42.),(28,41.3),(-9,26.6),(4,27.),(20,27.))): npc(b,(x,y,P2),-pi/2 if y>34 else pi/2,'wait')
                # a corner to sit and watch the lines, at the end of the open middle
                for x,y,a in((54.5,3.4,pi),(54.5,-3.4,pi),(58.6,0.,pi),(57.,6.2,-pi/2),(57.,-6.2,pi/2)): sofa(b,q,(x,y,P2),a,2.2,(TEA,SND,GRV)[int(x)%3])
                table(b,q,(56.6,0,P2),.55,.42); palms(b,q,(61.6,5.4,P2),.8); palms(b,q,(61.6,-5.4,P2),.8); [seats(b,q,(74.6,y,P2),pi,5) for y in(-20,20)]; [plate(b,q,(76.6,y,P2+1.8),pi,1.9,1.25,'map') for y in(-14,14)]
                for i,(x,y,z) in enumerate(((8,62,G0),(-9,44,G0),(24,40,G0),(-34,44,G0),(44,28,G0),(-30,62,P1),(10,72,P1),(52,30,P1),(-58,20,P1),(-8,58,P2),(22,70,P2),(60,-10,P2))): npc(b,(x,y,z),i*1.7,'walk' if i%3 else 'look')
            for a in(20,45,70,95,120,145,165): bulb(b,(*pol(64.,rad(a)),P1-1.6))
            for a in(20,50,80,100,130,160): bulb(b,(*pol(63.,rad(a)),P2-1.6))
            for a in(70,110,45,135): bulb(b,(*pol(62.,rad(a)),P2+5.5))
            for x in(-30,0,30): bulb(b,(x,24.,P2+5.)); bulb(b,(x,43.,P2+5.))
            # light in the undersides
            if q==0:
                for z,r in((P1-.8,58.),(P1-.8,70.),(P2-.8,62.),(P2-.8,72.)):
                    for a in np.arange(14,167,7.6): b.boxes([(*pol(r,rad(a)),z-.03)],[(.16,r*rad(5.6),.06)],WHT,R=[Rz(rad(a))])
            control(b,q)
def grove(b,q,x,y):
    bed(b,q,ngon(6,3.6,(x,y),.3),G0,.5); c=tp(b,(x,y,0)); [tree(c[0]+dx,c[1]+dy,.4,k,s) for dx,dy,k,s in((0,0,1,.95),(1.6,1.0,4,1.),(-1.7,.6,4,.9),(.3,-1.9,4,1.))]
def control(b,q):
    """a cabin of glass over the hall from which the lines are watched"""
    x0,x1,y0,y1=-9.,9.,64.6,75.2; z=P2; h=3.4; b.poly([(x0,y0,z+.25),(x1,y0,z+.25),(x1,y1,z+.25),(x0,y1,z+.25)],LIN) if False else b.boxes([(0,(y0+y1)/2,z+.06)],[(x1-x0,y1-y0,.12)],DK); b.ramp((-6.5,y0-1.2,z-.02),(-6.5,y0+.4,z+.12),2.6,.3); b.col((0,(y0+y1)/2,z+.0),(x1-x0,y1-y0,.24)); b.boxes([(0,(y0+y1)/2-.3,z+h+.14)],[(x1-x0+.8,y1-y0+1.2,.28)],W,bev=.08); b.boxes([(0,y0-.5,z+h-.02)],[(x1-x0-1,.10,.03)],WHT)
    glasswall(b,q,(x0,y0),(x1,y0),z+.12,z+h,2.25,1,t=.09,cut=[(1.25,3.75,2.7)]); glasswall(b,q,(x0,y1),(x0,y0),z+.12,z+h,2.6,1,t=.09); glasswall(b,q,(x1,y0),(x1,y1),z+.12,z+h,2.6,1,t=.09); sdoor(b,q,(-6.5,y0,z+.12),-pi/2,2.3,2.6); b.boxes([(0,y1,z+h/2)],[(x1-x0,.2,h)],DK); b.col((0,y1,z+h/2),(x1-x0,.3,h)); label(b,q,(2.4,y0-.12,z+h-.42),-pi/2,'Line control',4.2,.46)
    if q==0:
        plate(b,q,(-4.4,y1-.14,z+1.95),-pi/2,7.6,2.6,'map'); plate(b,q,(4.4,y1-.14,z+1.95),-pi/2,7.6,2.6,'dep');
        for i,x in enumerate((-5.4,-1.8,1.8,5.4)): work(b,q,(x,y0+5.4,z+.12),pi/2,TEA,i); npc(b,(x,y0+4.5,z+.12),pi/2,'desk') if i%2 else None
        bulb(b,(-4,70,z+3.)); bulb(b,(4,70,z+3.)); fx(b,'use',(0,y0+7.6,z+.12),-pi/2,'control')
# ------------------------------------------------ bridges to the gardens, the pools of glass
def bridges(b,q):
    for i,(d,o,w) in enumerate(BR):
        with b.at((0,0,0),Rz(d)):
            x0,x1=math.sqrt(RF_**2-o*o)-1.2,165.4; n=9; X=np.linspace(x0,x1,n+1); w=2.6
            for a,c in zip(X[:-1],X[1:]): m=(a+c)/2; L=c-a; b.boxes([(m,o,P1-.02)],[(L+.02,2*w,.04)],STO); b.boxes([(m,o,P1-.45)],[(L+.02,2*w+.5,.8)],W); b.col((m,o,P1-.25),(L+.04,2*w+.3,.5)); [b.col((m,o+s*(w+.12),P1+.6),(L+.04,.14,1.3)) for s in(1,-1)]
            if q==2: continue
            for s in(1,-1): R_=np.column_stack([X,np.full(n+1,o+s*(w+.12))]); rail(b,R_,P1+.04,STL,1.1,True,False)
            for x in(93.,117.,141.):
                z0=max(0.,(x*1.-112)*.357) if False else 0.; y=o; b.rod((x,y,0),(x,y,P1-1.6),.75,CC,(16,8)[q],.55); b.boxes([(x,y,P1-1.25)],[(1.3,5.,.9)],CC,bev=.2 if q==0 else 0); b.col((x,y,4),(1.4,1.4,8))
            if q==0: b.boxes([(x,o+s*(w-.2),P1+.03) for x in np.arange(x0+2,x1-1,3.) for s in(1,-1)],[(1.2,.06,.03)],CYA); b.boxes([(m,o,P1-.88) for m in np.arange(x0+4,x1-3,8.)],[(4.,.16,.05)],WHT)
def lens(b,q,x,y,r=8.):
    """a round window in the ground over the halls below: blue six-sided panes under a pale rim one can sit on"""
    k=(48,24,12)[q]
    with b.at((x,y,0)):
        b.lathe([(r+.9,0),(r+.8,.42),(r,.46),(r-.1,.10)],W,k,flip=True); t=np.linspace(0,pi/2,(8,5,3)[q]); R_=(r*r+1.6*1.6)/(3.2); th=math.asin(min(1,r/R_)); u=np.linspace(0,th,(9,5,3)[q]); b.lathe([(R_*math.sin(v),1.6-R_+R_*math.cos(v)) for v in u][::-1],'MEGA_1b4a78_.08_.2_q',k,flip=True,sharp=False)
        if q==0:
            C=[c for c in hexes(2*r,2*r,1.5) if np.hypot(*c)<r-.5]; z=lambda x,y: 1.62-R_+math.sqrt(R_*R_-x*x-y*y); e=np.arange(6)*pi/3+pi/6; a_=[]; c_=[]
            for cx,cy in C: P=[(cx+.866*math.cos(v),cy+.866*math.sin(v)) for v in e]; a_+=[(*p,z(*p)) for p in P[:3]]; c_+=[(*p,z(*p)) for p in P[1:4]]
            b.rods(a_,c_,.045,W2,4); t=np.linspace(0,2*pi,49); K=np.column_stack([(r+.35)*np.cos(t),(r+.35)*np.sin(t),t*0+.48]); b.rods(K[:-1],K[1:],.03,CYA,4)
        for i in range(8): b.col((r*.92*math.cos(i*pi/4+.4),r*.92*math.sin(i*pi/4+.4),.5),(1.6,r*.82,1.),Rz(i*pi/4+.4))
        b.col((0,0,.6),(r*1.5,r*1.5,2.))
def outside(b,q):
    for s in(1,-1):
        for t in(1,-1): lens(b,q,t*31.,s*119.); lens(b,q,t*121.,s*24.,7.)
        for x in(-12.,12.):
            bed(b,q,rr(6.,26.,2.6,4,(x,s*118)),0.,.5); [tree(x+dx,s*118+dy,.4,k,z) for dx,dy,k,z in((0,-8,1,1.05),(.4,0,2,.95),(-.3,8,0,1.),(1.4,4,4,1.),(-1.5,-4,4,1.),(1.3,-11,4,.9))]
            if q==0: [bench(b,x+(3.9 if x>0 else -3.9),s*118+d,0.,-pi/2 if x<0 else pi/2) for d in(-6,6)]
        if q==0:
            for x in(-19.5,19.5): lamp(b,q,x,s*101,0,0); lamp(b,q,x,s*133,0,0)
            for y in(-1,1): [lamp(b,q,x*s,y*38.,0,0) for x in(96.,136.)]
            for x in(-3.4,3.4): bins(b,x,s*98.,0.);
            with b.at((s*4.2,s*104,0)): b.boxes([(0,0,1.7)],[(.9,.34,3.4)],W2,bev=.05); [fx(b,'scr',(0,f*.18,2.1),f*pi/2,'pylon',.7,2.2) for f in(1,-1)]; b.col((0,0,1.7),(.9,.34,3.4))
            wayl(b,q,(0,s*80.6),(0,s*138.),0.)
def helix(q):
    b=Big(f'HLX_{q}',60); ground(b,q); floors(b,q); q<2 and (inlay(b,P1,lambda y: y>6.),inlay(b,P2,lambda y: y<28. or y>40.)); pillars(b,q); glass(b,q); under_(b,q); rooms(b,q); bridges(b,q); outside(b,q); return b
# ------------------------------------------------ a garden in seven steps, for the corner x > 0, y > 0
def garden(q):
    b=Big(f'HGA_{q}',62); c4=rad(45); u=A(math.cos(c4),math.sin(c4)); w=A(-u[1],u[0]); X1=137.6; DZ=2.5; N=7; D0=115.; ST_=7.; G=rad(23)
    def front_(i,d=0.):
        """the edge of step i: a blunt arrow that points at the hall, cut off by the sides of the corner"""
        c=u*(D0+i*ST_+d); hw=11.; l,r=c+w*hw,c-w*hw; dl=turn(w[None],-G)[0]; dr=turn(-w[None],G)[0]; kl=(X1-l[1])/dl[1] if dl[1]>1e-6 else 99; kr=(X1-r[0])/dr[0]; return np.array([l+dl*kl,l,r,r+dr*kr])
    def poly_(i,d=0.): F=front_(i,d); return np.array([F[0],F[1],F[2],F[3],(X1,X1-16.),(X1-16.,X1)]) if F[3][1]<X1-16 else np.array([F[0],F[1],F[2],F[3]])
    zc=lambda i: i*DZ
    for i in range(1,N+1):
        F=front_(i); z0,z1=zc(i-1),zc(i); P=poly_(i)
        # the wall of the step: pale, with a rim, a bed behind it, a path behind that; open where the stairs come up
        for j in range(3):
            a,c=F[j],F[j+1]; L=np.linalg.norm(c-a); t=math.atan2(c[1]-a[1],c[0]-a[0]); parts=[(0,L)] if j!=1 else [(0,L/2-5.4),(L/2+5.4,L)]
            if i==N: # the bridge from the hall arrives here, on the left of the stairs
                parts={0:[(0,L-4.6)],1:[(2.2,L/2-5.4),(L/2+5.4,L)],2:[(0,L)]}[j]
                if j<2:
                    with b.at((*a,0),Rz(t)): m=L-2.3 if j==0 else 1.1; l=4.6 if j==0 else 2.2; b.boxes([(m,.25,(z0+z1)/2-.01)],[(l+.04,.5,DZ)],CC); b.col((m,.25,(z0+z1)/2-.01),(l+.04,.5,DZ))
            for s0,s1 in parts:
                with b.at((*a,0),Rz(t)):
                    m=(s0+s1)/2; l=s1-s0; b.boxes([(m,.25,(z0+z1)/2+.20)],[(l,.5,DZ+.5)],CC if i%2 else W2,skip=((2,-1),)); b.boxes([(m,.22,z1+.50)],[(l+.04,.74,.12)],W,bev=.03 if q==0 else 0); b.col((m,.25,(z0+z1)/2+.25),(l,.5,DZ+.6)); q==0 and b.boxes([(m,-.17,z1+.40)],[(l-.4,.04,.04)],WRM)
                    if i<N: b.boxes([(m,1.75,z1+.30)],[(l,2.5,.10)],LW); b.boxes([(m,3.05,z1+.22)],[(l,.16,.44)],W2); b.col((m,1.7,z1+.15),(l,2.8,.5)); q==0 and shrubs(b,s0+.4,s1-.4,1.75,z1+.35,1.9)
                    if i<N and l>14:
                        T_=np.linspace(s0+4,s1-(11 if j==0 and i>2 else 4),max(2,int(l/9)));
                        for v,x in enumerate(T_): p=tp(b,(x,1.75,0)); tree(p[0],p[1],z1+.3,(1,0,2,3,1)[(v+i)%5],.72+.1*((v*5+i)%3)); q==0 and v%2==0 and bench(b,x+4.2,3.75,z1,0. if False else pi) if x+4.2<s1-1.4 else None
        # the floor of the step
        if i<N:
            E=front_(i+1,.3); Q=np.array([F[0],F[1],F[2],F[3],E[3],E[2],E[1],E[0]]); lay(b,slices(Q,[],24.),z1,PV); b.cols+=[('flat',S,z1) for S in slices(Q,[],24.)]
    # the top: a floor with a six-sided pool under glass, trees, seats, the end of the bridge
    F=front_(N); zt=zc(N); P=poly_(N); hx=ngon(6,6.4,u*176.,c4); S=slices(P,[hx],24.); lay(b,S,zt,PV); b.cols+=[('flat',s,zt) for s in slices(P,[],24.)]; ring(b,hx,off(hx,.7),zt+.42,W); wall(b,off(hx,.7),zt,zt+.42,W); wall(b,hx[::-1],zt-.5,zt+.42,W2); b.poly(np.column_stack([hx,np.full(6,zt+.16)]),'MEGA_1b4a78_.06_.2_q')
    if q==0:
        e=[p for p in hexes(13,13,1.5) if np.abs(turn(p[None],-c4)[0]@A(1,0))<5.2 and np.hypot(*p)<5.2]; a_=[]; c_=[]
        for p in e: H_=[u*176.+p+.866*A(math.cos(v),math.sin(v)) for v in np.arange(6)*pi/3+pi/6]; a_+=[(*h,zt+.20) for h in H_[:3]]; c_+=[(*h,zt+.20) for h in H_[1:4]]
        b.rods(a_,c_,.04,W2,4)
    [b.col((*(u*176.),zt+.2),(11.4,9.6,.5),Rz(c4+k*pi/3)) for k in range(3)]
    for s in(1,-1):
        c=u*181.+w*s*13; bed(b,q,ngon(6,4.6,c,c4),zt,.5); tree(*c,zt+.4,1 if s>0 else 2,1.05); [tree(*(c+pol(2.6,v)),zt+.4,4,1.) for v in(.4,2.4,4.5)]; q==0 and bench(b,*(u*168.5+w*s*8.),zt,c4+pi/2+pi) ; q==0 and lamp(b,q,*(u*169+w*s*17),zt,c4+pi)
    P_=[(X1-16.,X1),(X1,X1-16.)]; rl=[A(*F[0]),A(X1-16.,X1),A(X1,X1-16.),A(*F[3])]
    for a,c in zip(rl[:-1],rl[1:]): L=np.linalg.norm(c-a); t=math.atan2(c[1]-a[1],c[0]-a[0]); m=(a+c)/2; b.boxes([(*m,zt+.2)],[(L,.4,.5)],W,R=[Rz(t)]); q<2 and rail(b,[a,c],zt+.44,STL,.9,True,False); b.col((*m,zt+.7),(L,.3,1.8),Rz(t))
    # railings on the front of the top, left and right of the stairs and of the bridge
    # the stairs along the middle, water running down on both sides
    for i in range(N):
        x=D0+(i+1)*ST_-4.36; n=15; h=DZ/n; g=.29
        with b.at((0,0,0),Rz(c4)):
            if q==0: b.boxes([(x+(k+.5)*g,0,zc(i)+(k+1)*h-.5) for k in range(n)],[(g+.02,6.4,1.)],STO,skip=((2,-1),(0,1))); b.boxes([(x+k*g+.02,0,zc(i)+(k+1)*h+.002) for k in range(n)],[(.05,6.3,.006)],DK)
            else: b.sheet(A([(x,-3.2,zc(i)),(x,3.2,zc(i))],[(x+4.36,-3.2,zc(i+1)),(x+4.36,3.2,zc(i+1))]),STO,None,False,to=(x,0,99))
            b.ramp((x-.1,0,zc(i)-.05),(x+4.36,0,zc(i+1)),6.4,.4)
            for s in(1,-1):
                y=s*4.3; b.boxes([(x+4.36/2-.5,s*3.3,zc(i)+DZ/2+.25)],[(5.6,.22,.7)],W2,R=[Ry(-math.atan(DZ/4.36))]); b.col((x+4.36/2,s*3.3,zc(i)+DZ/2+.6),(5.1,.24,1.5),Ry(-math.atan(DZ/4.36)))
                if q<2: L=[(x+4.7,zc(i+1)+.34),(x+3.1,zc(i+1)+.30),(x+3.0,zc(i+1)-1.),(x+1.6,zc(i+1)-1.05),(x+1.5,zc(i)+.36),(x-2.4,zc(i)+.33)]; b.sheet(np.array([[(a,y-.85,z),(a,y+.85,z)] for a,z in L]),'MEGA_2f6a80_.05_0_q',None,False,to=(x-20,y,60)); b.boxes([(x+3.4,y,zc(i+1)-1.4),(x+1.2,y,zc(i)+.0)],[(2.9,1.9,1.4),(5.,1.9,.5)],W2); b.boxes([(x+1.4,s*5.3,zc(i)+DZ/2+.3)],[(6.8,.22,DZ+.9)],CC); b.col((x+1.4,s*4.4,zc(i)+DZ/2),(6.8,2.2,DZ+.6))
    # the outer walls towards the streets: a base of stone, tall windows of the water works behind
    for a,c in zip(rl[:-1],rl[1:]):
        L=np.linalg.norm(c-a); t=math.atan2(c[1]-a[1],c[0]-a[0]);
        with b.at((*a,0),Rz(t)):
            b.sheet(A([(0,0,0),(0,0,zt)],[(L,0,0),(L,0,zt)]),CC,None,False,to=(L/2,99,5)); b.col((L/2,-.2,zt/2),(L,.5,zt)); n=max(1,int(L/6)); xs=(np.arange(n)+.5)*L/n
            if q<2: b.boxes([(x,.10,zt/2+.5) for x in xs],[(3.4,.16,zt-6.)],GLB); b.boxes([(x+s*1.9,.25,zt/2) for x in xs for s in(1,-1)],[(.34,.6,zt-1.)],W2); b.boxes([(L/2,.35,zt-1.2),(L/2,.35,1.6)],[(L,.8,.5)],W,bev=.05 if q==0 else 0)
            q==0 and b.boxes([(x,.42,1.92) for x in xs],[(3.,.06,.04)],WRM)
    # the ends of the steps towards the streets are walls too
    for i in range(1,N):
        F0,F1=front_(i),front_(i+1)
        for a,c in((F0[0],F1[0]),(F0[3],F1[3])): L=np.linalg.norm(c-a); t=math.atan2(c[1]-a[1],c[0]-a[0]); m=(a+c)/2; b.boxes([(*m,zc(i)/2+.3)],[(L+.5,.5,zc(i)+1.4)],CC,R=[Rz(t)]); b.col((*m,zc(i)/2+.5),(L+.5,.5,zc(i)+1.8),Rz(t))
    if q==0:
        for i in(2,4,6):
            for s in((-1,) if i==6 else(1,-1)): lamp(b,q,*(u*(D0+i*ST_+4.6)+w*s*9.4),zc(i),c4+pi)
        with b.at((*(u*(D0-4.)+w*8.),0),Rz(c4+pi)): b.boxes([(0,0,.5)],[(.5,1.8,1.)],CC,bev=.06); b.col((0,0,.5),(.5,1.8,1.)); quad(b,(.26,0,.62),0,1.6,.31,'DECAL_THE FOUR GARDENS')
    return b
def shrubs(b,x0,x1,y,z,w):
    n=int((x1-x0)*w*2.4); r=b.r; P=np.column_stack([r.uniform(x0,x1,n),y+r.uniform(-w/2,w/2,n),z+r.uniform(0,.28,n)]); t=r.uniform(-1,1,(n,3)); k=[VG,'MEGA_5f7a2f_.95_0_v','MEGA_35522a_.95_0_v','MEGA_7a8a4a_.95_0_v']
    [b.boxes(P[j::4],[(.16+.05*j,.014,.34+.08*j)],k[j],R=[Rz(3.1*a)@Rx(.8*c)@Ry(.5*d) for a,c,d in t[j::4]],skip=((0,1),(0,-1),(2,1),(2,-1))) for j in range(4)]; m=int(n/9); P=np.column_stack([r.uniform(x0,x1,m),y+r.uniform(-w/2,w/2,m),z+r.uniform(.25,.5,m)]); b.boxes(P,[(.10,.10,.05)],['PLAIN_e7e1d2_.7','PLAIN_c45a4a_.7','PLAIN_d9b04a_.7'][int(x1*3)%3])
if __name__=='__main__':
    shot=arg('shot'); only=next((a[2:] for a in sys.argv if a.startswith('p=')),'SHRG')
    for q in(0,1,2) if not shot else (0,):
        for nm,fn in(('STH',lambda q: SN.base(q,True)),('HLX',helix),('HRO',roof),('HGA',garden)):
            if {'STH':'S','HLX':'H','HRO':'R','HGA':'G'}[nm] not in only: continue
            TREES.clear(); FX.clear(); LAMPS.clear() if q==0 else None; b=fn(q)
            if q==0: BOOK[nm]={'t':[list(t) for t in TREES],'l':[list(l) for l in LAMPS],'fx':notes(),'raw':raw()}; col=list(b.cols)
            else: lumps(b,q,BOOK[nm]['t'])
            b.cols=[]; o=b.build(); OUT.append(fitw(o) if nm!='HGA' else o)
            if q==0: c=cmesh(nm,col); OUT.append(fitw(c) if nm!='HGA' else c)
    if shot:
        v_=next((a[2:] for a in sys.argv if a.startswith('v=')),'a'); [setattr(o,'hide_render',o.name.startswith('COL')) for o in OUT]
        g=next((o for o in OUT if o.name=='HGA_0'),None)
        if g:
            for k in(1,2,3): c=g.copy(); bpy.context.collection.objects.link(c); c.rotation_euler=(0,0,k*pi/2)
        if arg('cull'): cullview()
        S_=dict(sun=(48,0,40),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.0)
        C={'a':((-60,-250,150),(0,0,22),30),'b':((0,-138,4),(0,0,34),20),'c':((-30,-70,1.7),(14,0,30),15),'d':((-52,8,P2+1.7),(10,0,44),15),'e':((62,60,P1+1.8),(-20,-6,24),16),'f':((20,-40,1.7),(-6,60,14),16),'g':((0,0,260),(0,.1,0),30),'h':((-49,38,1.7),(-60,33,3),18),'i':((74,70,1.7),(150,150,16),18),'k':((128,128,19.6),(0,0,30),20),'l':((-20,-24,P2+1.7),(30,-34,P2+2),17),'m':((0,55,P2+1.7),(0,72,P2+1.8),18)}
        B_=[tuple(e[:3]) for n in BOOK for e in BOOK[n]['fx'].get('bulb',[])]; LT=[]
        for v in v_:
            for l in LT: bpy.data.objects.remove(l,do_unlink=True)
            LT.clear(); n0=set(bpy.data.objects); v not in 'agbik' and [light((x,y,z),900,(1,.93,.84),.4,'POINT') for x,y,z in sorted(B_,key=lambda e: math.dist(e,C[v][0]))[:26]]; LT+=[o for o in bpy.data.objects if o not in n0]; bpy.context.view_layer.update(); render(SCR+f'/hx_{v}.jpg',*C[v],(1100,620),24,**S_)
    else: save('helix',BOOK); bake_ao([o for o in OUT if not o.name.startswith('COL') and o.name[-2:] in('_0','_1')],32,8.); export('hel_helix',OUT)
