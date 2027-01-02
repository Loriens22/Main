"""Houses, streets and gardens for the inside of AURELIA, on top of hk.py. A block of houses is 84 by 100 m, x along the street, y across, z up, the street at z 0 and the pavement at z .16.
UVs on house fronts are what the BLD_ skin wants: u along the wall (whole bays from corner to corner), v height above the street, both in metres."""
from hk import *
W='MEGA_dfe3e4_.42_.08_w'; W2='MEGA_c3c9cc_.5_.12_w'; CC='MEGA_c6c3bb_.72_0_c'; CD='MEGA_8f938f_.75_0_c'; D='MEGA_2b3034_.6_.5_d'; H2='MEGA_8d959a_.55_.4_h'; RF='MEGA_a4a8a6_.8_0_r'; PV='MEGA_aba69b_.7_0_p'; PD='MEGA_6c6e70_.7_0_p'; LW='MEGA_4c6b2c_.95_0_l'; VG='MEGA_3f5f28_.95_0_v'; WD='MEGA_8a6846_.6_0_o'; WA='MEGA_16303a_.06_0_q'; DK='PLAIN_1d2226_.42_.6'; MT='PLAIN_9aa2a6_.32_.85'; WHT='EMIT_eaf4ff_5'; WRM='EMIT_ffd9a0_4'; CYA='EMIT_9fe2ff_3'; RED='EMIT_ff3a22_9'; GL='GLASS_clear'; SGN='SCR_helsign'; SOL='MEGA_141d33_.20_.45_s'
F1='BLD_dfe3e4_b4ccd2_1.5_3.9_c'; F2='BLD_2b3338_86a9b8_1.5_3.9_c'; F3='BLD_d9d9d4_b8c9c9_3.2_3.6_b'; F4='BLD_c9c2b4_c4cfcb_3.2_3.4_p'; F5='BLD_e2e4e4_a9c4cc_2.4_3.6_t'; F6='BLD_7d8488_9db6bd_3.2_3.6_b'; FS='BLD_30363a_d6dedb_4_4.9_s'
FL={F1:3.9,F2:3.9,F3:3.6,F4:3.4,F5:3.6,F6:3.6,FS:4.9}; BAY={F1:1.5,F2:1.5,F3:3.2,F4:3.2,F5:2.4,F6:3.2,FS:4.}
# ------------------------------------------------ outlines, counter-clockwise
def rect(w,h,c=(0,0),a=0): P=A([-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]); return turn(P,a)+A(*c)
def turn(P,a): c,s=math.cos(a),math.sin(a); return P@A([c,s],[-s,c])
def cham(w,h,r,c=(0,0),a=0): P=A([-w/2+r,-h/2],[w/2-r,-h/2],[w/2,-h/2+r],[w/2,h/2-r],[w/2-r,h/2],[-w/2+r,h/2],[-w/2,h/2-r],[-w/2,-h/2+r]); return turn(P,a)+A(*c)
def rr(w,h,r,k=4,c=(0,0),a=0):
    P=[]
    for (sx,sy),b0 in zip(((1,-1),(1,1),(-1,1),(-1,-1)),(-pi/2,0,pi/2,pi)):
        for t in np.linspace(b0,b0+pi/2,k+1): P.append((sx*(w/2-r)+r*math.cos(t),sy*(h/2-r)+r*math.sin(t)))
    return turn(A(*P),a)+A(*c)
def ell(rx,ry,n,c=(0,0),a=0,p=2.): t=np.arange(n)/n*2*pi; C,S=np.cos(t),np.sin(t); return turn(np.stack([rx*np.sign(C)*np.abs(C)**(2/p),ry*np.sign(S)*np.abs(S)**(2/p)],-1),a)+A(*c)
def ngon(n,r,c=(0,0),a=0): t=np.arange(n)/n*2*pi+a; return np.stack([np.cos(t),np.sin(t)],-1)*r+A(*c)
def off(P,d):
    """moved outwards by d"""
    P=np.asarray(P,float); e=nrm(np.roll(P,-1,0)-P); n=np.stack([e[:,1],-e[:,0]],-1); m=n+np.roll(n,1,0); m=m/np.maximum((m*n).sum(-1,keepdims=True),.25); return P+m*d
def area(P): x,y=P[:,0],P[:,1]; return .5*float((x*np.roll(y,-1)-y*np.roll(x,-1)).sum())
# ------------------------------------------------ walls and what sits on them
def bays(P,bay,part=None):
    """for every side: how many bays, and the running number of bays before it"""
    L=np.linalg.norm(np.roll(P,-1,0)-P,axis=1); n=np.maximum(1,np.round(L/bay)).astype(int); return n,np.concatenate([[0],np.cumsum(n)[:-1]])
def wall(b,P,z0,z1,m,Q=None,smooth=False,sides=None,v0=0.,bay=None):
    P=np.asarray(P,float); Q=P if Q is None else np.asarray(Q,float); k=len(P); by=bay or BAY.get(m,0)
    if by and not smooth: n,s=bays(P,by); u0,u1=s*by,(s+n)*by
    else:
        L=np.linalg.norm(np.roll(P,-1,0)-P,axis=1); c=np.concatenate([[0],np.cumsum(L)]); f=(max(1,round(c[-1]/by))*by/c[-1]) if by else 1.; u0,u1=c[:-1]*f,c[1:]*f
    R=np.roll(P,-1,0); T=np.roll(Q,-1,0); 
    if smooth:
        X=np.vstack([P,P[:1]]); Y=np.vstack([Q,Q[:1]]); U=np.append(u0,u1[-1]); b.sheet(np.stack([np.column_stack([X,np.full(k+1,z0)]),np.column_stack([Y,np.full(k+1,z1)])],1),m,np.stack([np.column_stack([U,np.full(k+1,z0-v0)]),np.column_stack([U,np.full(k+1,z1-v0)])],1),True); return
    I=np.arange(k) if sides is None else np.asarray(sides); z=np.zeros(len(I)); V_=np.stack([np.column_stack([P[I],z+z0]),np.column_stack([R[I],z+z0]),np.column_stack([T[I],z+z1]),np.column_stack([Q[I],z+z1])],1); uv=np.stack([np.column_stack([u0[I],z+z0-v0]),np.column_stack([u1[I],z+z0-v0]),np.column_stack([u1[I],z+z1-v0]),np.column_stack([u0[I],z+z1-v0])],1); b.add(V_,np.arange(len(I)*4).reshape(-1,4),uv,m)
def slab(b,P,z0,z1,m,top=None,Q=None,smooth=False,bottom=True): wall(b,P,z0,z1,m,Q,smooth); Q=P if Q is None else Q; b.poly(np.column_stack([Q,np.full(len(Q),z1)]),top or m); bottom and b.poly(np.column_stack([P,np.full(len(P),z0)]),m,True)
def ring(b,P,Q,z,m,down=False):
    """flat ring between two outlines of the same length (P inside Q)"""
    k=len(P); V_=np.vstack([np.column_stack([P,np.full(k,z)]),np.column_stack([Q,np.full(k,z)])]); i=np.arange(k); j=(i+1)%k; f=np.stack([i,i+k,j+k,j],-1); b.add(V_,f[:,::-1] if down else f,V_[:,:2],m)
def ledges(b,P,zs,out,th,m,inn=.05,bottom=True,P2=None,z01=None):
    """a slab edge round the house at every height in zs"""
    zs=np.asarray(zs,float)
    if not len(zs): return
    P=np.asarray(P,float); k=len(P); i=np.arange(k); j=(i+1)%k; a=off(P,-inn); c=off(P,out); Z=np.repeat(zs,k*4)
    S=np.tile(np.vstack([np.column_stack([a,np.full(k,th/2)]),np.column_stack([c,np.full(k,th/2)]),np.column_stack([c,np.full(k,-th/2)]),np.column_stack([a,np.full(k,-th/2)])]),(len(zs),1)); 
    if P2 is not None: t=((Z-z01[0])/(z01[1]-z01[0]))[:,None]; a2=off(P2,-inn); c2=off(P2,out); S2=np.tile(np.vstack([a2,c2,c2,a2]),(len(zs),1)); S[:,:2]=S[:,:2]*(1-t)+S2*t
    S[:,2]+=Z; q=[np.stack([i+x*k,i+y*k,j+y*k,j+x*k],-1) for x,y in(((0,1),(1,2),(2,3)) if bottom else ((0,1),(1,2)))]; q=np.vstack(q); f=(q[None]+(np.arange(len(zs))*4*k)[:,None,None]).reshape(-1,4); b.add(S,f,np.stack([S[:,0]+S[:,1],S[:,2]],-1),m)
def fins(b,P,z0,z1,m,bay,w,d,every=1,Q=None,sides=None,skip0=False,bev=0.):
    """upright blades on the lines between the bays"""
    P=np.asarray(P,float); Q=P if Q is None else np.asarray(Q,float); n,_=bays(P,bay); C=[];S=[];R=[]
    for i in range(len(P)) if sides is None else sides:
        p,q=P[i],P[(i+1)%len(P)]; p2,q2=Q[i],Q[(i+1)%len(P)]; e=nrm(q-p); o=A(e[1],-e[0],0)
        for k in range(1 if skip0 else 0,n[i],every):
            t=k/n[i]; a=np.append(p+(q-p)*t,z0); c=np.append(p2+(q2-p2)*t,z1); u=c-a; L=np.linalg.norm(u); u/=L; x=A(e[0],e[1],0); x=nrm(x-u*(x@u)); C.append((a+c)/2+o*d/2); S.append((w,d,L)); R.append(np.stack([x,nrm(np.cross(u,x)),u],1))
    b.boxes(C,np.array(S) if S else [],m,R=R if R else None,bev=bev,skip=((1,1),)) if C else None
def posts(b,P,z0,z1,m,gap,r,n=8,inset=0.):
    """columns along an outline"""
    P=off(P,-inset); k,_=bays(P,gap); a=[]
    for i in range(len(P)):
        for j in range(k[i]): a.append(P[i]+(P[(i+1)%len(P)]-P[i])*j/k[i])
    a=np.array(a); b.rods(np.column_stack([a,np.full(len(a),z0)]),np.column_stack([a,np.full(len(a),z1)]),r,m,n); return a
def rail(b,P,z,m=MT,h=1.1,glass=True,closed=True):
    P=np.asarray(P,float); X=np.vstack([P,P[:1]]) if closed else P; a=np.column_stack([X,np.full(len(X),z)]); b.rods(a[:-1]+A(0,0,h),a[1:]+A(0,0,h),.035,m,5); L=np.linalg.norm(np.diff(X,axis=0),axis=1); p=[]
    for i in range(len(X)-1): k=max(1,int(L[i]/2.4)); p+=[a[i]+(a[i+1]-a[i])*j/k for j in range(k)]
    p=np.array(p); b.rods(p,p+A(0,0,h),.025,m,4)
    if glass: b.sheet(np.stack([a+A(0,0,.08),a+A(0,0,h-.06)],1),GL,smooth=False)
# ------------------------------------------------ the ground floor, the roof
def shop(b,q,P,z=5.,back=2.2,gap=8.,doors=(0,),col=W,soffit=W2):
    """shops behind a row of columns; a door in the middle of the sides given"""
    I=off(P,-back); wall(b,I,.16,z,FS)
    if q<2: ring(b,I,P,z,soffit,True)
    if q==0:
        posts(b,P,.16,z,col,gap,.32,12,.5); n,_=bays(I,4.)
        for i in range(len(I)):
            p,r=I[i],I[(i+1)%len(I)]; e=nrm(r-p); o=A(e[1],-e[0]); L=np.linalg.norm(r-p); R=np.stack([A(*e,0),A(-o[0],-o[1],0),A(0,0,1)],1)
            if L<7: continue
            m=(p+r)/2; b.boxes([A(*(m+o*.5),z-.12)],[(L-1,.10,.05)],WRM,R=[R])
            for j in range(0,n[i]-1,2): c=p+(r-p)*(j+1)/n[i]; k=int(b.r.integers(0,64)); sgn(b,A(*(c+o*.16),4.05),e,o,5.2,.66,k)
            if i in doors: door(b,A(*(m),.16),e,o)
    elif q==1: b.boxes([A(*((I[i]+I[(i+1)%len(I)])/2),z-.3) for i in range(len(I))],[(1.,1.,.3)],WRM)
def sgn(b,c,e,o,w,h,k):
    """a lit sign: cell k of the 8 by 8 sheet of shop names"""
    x,y=k%8,k//8; E=A(*e,0)*w/2; U=A(0,0,h/2); b.boxes([c-A(*o,0)*.05],[(w+.1,.1,h+.1)],DK,R=[np.stack([A(*e,0),A(-o[0],-o[1],0),A(0,0,1)],1)]); c=c+A(*o,0)*.02; b.add([c-E-U,c+E-U,c+E+U,c-E+U],[[0,1,2,3]],[((x+.01)/8,1-(y+.99)/8),((x+.99)/8,1-(y+.99)/8),((x+.99)/8,1-(y+.01)/8),((x+.01)/8,1-(y+.01)/8)],SGN)
def door(b,c,e,o,w=3.4,h=3.2,canopy=True):
    """a portal of white steel round two glass leaves, with a roof over it"""
    R=np.stack([A(*e,0),A(-o[0],-o[1],0),A(0,0,1)],1)
    with b.at(c,R): # x along the wall, -y out
        b.boxes([(-w/2-.12,-.2,h/2),(w/2+.12,-.2,h/2),(0,-.2,h+.14)],[(.24,.9,h),(.24,.9,h),(w+.48,.9,.28)],W,bev=.03); b.boxes([(0,-.05,h/2),(-w/2+.05,-.05,h/2),(w/2-.05,-.05,h/2),(0,-.05,.06),(0,-.05,h-.04)],[(.10,.08,h),(.08,.08,h),(.08,.08,h),(w,.08,.10),(w,.08,.08)],DK); b.boxes([(-.22,-.14,1.1),(.22,-.14,1.1)],[(.04,.05,1.1)],MT)
        if canopy: b.boxes([(0,-1.6,h+.42)],[(w+2.6,3.4,.18)],W,bev=.05); b.boxes([(0,-1.6,h+.32)],[(w+1.6,.12,.04)],WHT); b.rods([(-w/2-1,-2.9,h+.5),(w/2+1,-2.9,h+.5)],[(-w/2-1,.1,h+2.2),(w/2+1,.1,h+2.2)],.03,MT,5)
        b.boxes([(0,-1.5,.012)],[(w,2.2,.02)],PD)
def plant(b,q,P,z,seed=0,dens=1.):
    """what stands on a roof: plant rooms, coolers, pipes, masts"""
    c=P.mean(0); lo,hi=P.min(0),P.max(0); w,h=(hi-lo)*.62; r=np.random.default_rng(seed+11)
    if q==2: b.boxes([(c[0],c[1],z+1.8)],[(w*.6,h*.6,3.6)],W2,skip=((2,-1),)); return
    b.boxes([(c[0]-w*.12,c[1],z+2.1)],[(w*.46,h*.6,4.2)],W2,bev=.15 if q==0 else 0,skip=((2,-1),)); b.boxes([(c[0]-w*.12,c[1],z+4.3)],[(w*.50,h*.64,.25)],D)
    if q==0:
        n=int(7*dens); x=c[0]+w*.30+r.uniform(-.1,.1,n)*w; y=c[1]+np.linspace(-.42,.42,n)*h; b.boxes(np.column_stack([x,y,np.full(n,z+1.)]),[(2.2,1.7,1.7)],H2,bev=.06); b.boxes(np.column_stack([x,y,np.full(n,z+1.88)]),[(1.7,1.3,.08)],D); b.rods([(c[0]+w*.17,c[1]-h*.45,z+.5),(c[0]+w*.20,c[1]-h*.45,z+.5)],[(c[0]+w*.17,c[1]+h*.45,z+.5),(c[0]+w*.20,c[1]+h*.45,z+.5)],.14,MT,8)
        b.boxes(np.column_stack([np.full(n,c[0]+w*.185),y,np.full(n,z+.2)]),[(.5,.12,.4)],DK); b.rods([(c[0]-w*.2,c[1]+h*.2,z+4.3)],[(c[0]-w*.2,c[1]+h*.2,z+13)],.10,W2,6); b.boxes([(c[0]-w*.2,c[1]+h*.2,z+13.1)],[(.3,.3,.3)],RED); b.rods([(c[0]-w*.2,c[1]+h*.2,z+4.3+k) for k in(2,4,6)],[(c[0]-w*.2+1.2,c[1]+h*.2,z+4.8+k) for k in(2,4,6)],.04,MT,4)
def crown(b,q,P,z,h=1.3,m=W,t=.35,top=RF,seed=0,kit=True,dens=1.):
    """the roof with its parapet"""
    if q==2: b.poly(np.column_stack([P,np.full(len(P),z)]),top); kit and plant(b,q,P,z,seed); return
    I=off(P,-t); wall(b,P,z-.4,z+h,m); ring(b,I,P,z+h,m); wall(b,I[::-1],z,z+h,m); b.poly(np.column_stack([I,np.full(len(I),z)]),top); kit and plant(b,q,I,z,seed,dens)
def tower(b,q,P,z0,z1,m,Q=None,smooth=False,led=(.22,.42,1),fin=None,lm=None,fm=None,seed=0,top=True,every1=3):
    """a shaft from z0 to z1: skin, slab edges, blades, roof"""
    wall(b,P,z0,z1,m,Q,smooth); fl=FL[m]; ks=np.arange(math.ceil(z0/fl-1e-6),int(z1/fl+1e-6)+1)*fl
    if led and q<2: ledges(b,P,ks[::led[2]] if q==0 else ks[::led[2]*every1],led[0],led[1] if q==0 else led[1]*1.6,lm or W,bottom=q==0,P2=Q,z01=(z0,z1))
    if fin and q<2: fins(b,P,z0,z1,fm or W,BAY[m],fin[0] if q==0 else fin[0]*1.5,fin[1],fin[2]*(1 if q==0 else 2),Q)
    if top: crown(b,q,P if Q is None else Q,z1,seed=seed)
# ------------------------------------------------ gardens. Trees are not modelled here but written down: kind, place, size, turn
TREES=[]; SPOTS=[]; LAMPS=[]
def tree(x,y,z,k,s=1.,a=None): TREES.append((k,round(float(x),2),round(float(y),2),round(float(z),2),round(float(s),2),round(float(np.random.default_rng(int(abs(x*31+y*17+z)*100)%99991).uniform(0,6.28) if a is None else a),2)))
def clump(b,q,x,y,z,r,h,m=VG):
    """a tree as a lump, for when it is far away"""
    n=6 if q==1 else 4; b.lathe([(r*.25,z+h*.22),(r*.95,z+h*.42),(r,z+h*.62),(r*.62,z+h*.88),(0,z+h)] if q==1 else [(r*.4,z+h*.2),(r,z+h*.55),(0,z+h)],m,n,(x,y,0),sharp=False)
def lumps(b,q,L):
    if q==0: return
    if q==2 and len(L)>9: L=[t for t in L if t[0]!=4]; L=[[t[0],*t[1:4],t[4]*1.3,t[5]] for t in L[::max(1,len(L)//9)]]
    if q==1 and len(L)>30: L=[t for t in L if t[0]!=4]; L=L[::max(1,round(len(L)/26))]
    HT={0:(4.4,11),1:(3.4,8.5),2:(2.8,6),3:(1.7,12),4:(.9,1.2)}; CO={1:'MEGA_7d8a35_.95_0_v',2:'MEGA_8a3b25_.95_0_v'}
    for k,x,y,z,s,a in L:
        if k==4: continue
        r,h=HT[k]; clump(b,q,x,y,z,r*s,h*s,CO.get(k,VG))
def bed(b,q,P,z,h=.5,m=W2,fill=LW,t=.3):
    """a raised bed with a rim one can sit on"""
    if q==2: b.poly(np.column_stack([P,np.full(len(P),z+.1)]),fill); return
    I=off(P,-t); wall(b,P,z,z+h,m); ring(b,I,P,z+h,m); wall(b,I[::-1],z+h-.2,z+h,m); b.poly(np.column_stack([I,np.full(len(I),z+h-.12)]),fill); b.cols.append(('prism',P,z,z+h))
def pool(b,q,P,z,rim=.35,m=W2,deep=.5):
    """a basin with a rim to sit on, full to a hand below it"""
    if q==2: b.poly(np.column_stack([P,np.full(len(P),z+.03)]),WA); return
    h=.46; O=off(P,rim); ring(b,P,O,z+h,m); wall(b,O,z-.02,z+h,m); wall(b,P[::-1],z,z+h,PD); b.poly(np.column_stack([P,np.full(len(P),z+h-.14)]),WA); b.cols.append(('prism',O,z,z+h))
SEATS=[]
def bench(b,x,y,z,a,l=2.2):
    with b.at((x,y,z),Rz(a)): b.boxes([(0,.02*i-.15+.13*i,.46) for i in range(4)],[(l,.10,.05)],WD,bev=.012); b.boxes([(0,.33+.03*i,.62+.13*i) for i in range(3)],[(l,.04,.10)],WD,bev=.012); b.boxes([(-l*.38,.06,.22),(l*.38,.06,.22)],[(.08,.5,.44)],MT,bev=.02); b.boxes([(-l*.38,.36,.62),(l*.38,.36,.62)],[(.06,.05,.75)],MT)
    b.cols.append(('box',(x,y,z+.24),(l,.55,.48),a))
    c_,s_=math.cos(a),math.sin(a); [SEATS.append([round(x+c_*d+s_*.02,2),round(y+s_*d-c_*.02,2),round(z+.47,3),round(a-pi/2,3)]) for d in((-.72,0,.72) if l>2 else (-.4,.4))]
def lamp(b,q,x,y,z,a=0,h=5.4):
    """a street lamp: a bent white blade with the light under its beak"""
    if q==0: LAMPS.append([round(float(x+1.4*math.cos(a)),2),round(float(y+1.4*math.sin(a)),2),round(float(z+h*.945-.08),2)])
    if q==2: return
    with b.at((x,y,z),Rz(a)):
        T=np.linspace(0,1,9 if q==0 else 4); O=np.stack([.9*T**3,T*0,h*(T-.06*T**4)],-1); 
        for i in range(len(T)-1): b.rod(O[i],O[i+1],.085-.035*T[i],W,8 if q==0 else 4,.085-.035*T[i+1])
        b.boxes([(1.35,0,h*.945)],[(1.1,.24,.07)],W,bev=.02); b.boxes([(1.40,0,h*.945-.045)],[(.86,.15,.02)],WHT); b.lathe([(.19,0),(.19,.10),(.10,.22)],DK,12)
    b.cols.append(('box',(x,y,z+1.2),(.2,.2,2.4),0))
def bins(b,x,y,z,a=0):
    with b.at((x,y,z),Rz(a)): b.boxes([(-.32,0,.5),(.32,0,.5)],[(.56,.5,1.0)],W2,bev=.06); b.boxes([(-.32,-.26,.78),(.32,-.26,.78)],[(.34,.02,.14)],DK); b.boxes([(-.32,0,1.02),(.32,0,1.02)],[(.5,.44,.04)],MT)
    b.cols.append(('box',(x,y,z+.5),(1.2,.5,1.),a))
def basin(b,x0,x1,y0,y1,z=.16,m=PV):
    """the pavement of the block with its kerb"""
    P=rr(x1-x0,y1-y0,3.,3,((x0+x1)/2,(y0+y1)/2)); wall(b,P,0,z,W2); ring(b,off(P,-.35),P,z,W2); b.poly(np.column_stack([off(P,-.35),np.full(len(P),z)]),m); return P
def cmesh(name,cols):
    """collision: boxes, upright prisms, and floors that are only a sheet"""
    c=Big('COL_'+name); M_='PLAIN_ff00ff_.5'
    for q in cols:
        if isinstance(q,tuple) and isinstance(q[0],str):
            if q[0]=='box': c.boxes([q[1]],[q[2]],M_,R=[Rz(q[3])])
            elif q[0]=='holed': hole(c,q[1],q[2],q[3],M_); hole(c,q[1],q[2],q[3]-.7,M_)
            elif q[0]=='flat': c.poly(np.column_stack([q[1],np.full(len(q[1]),q[2])]),M_)
            else: P=np.asarray(q[1]); wall(c,P,q[2],q[3],M_); c.poly(np.column_stack([P,np.full(len(P),q[3])]),M_)
        else: R,p,d=q; c.boxes([p],[d],M_,R=[R])
    o=c.build(); o.hide_render=True; return o

def hole(b,P,H,z,m,down=False):
    """a flat floor with holes in it: earcut by Blender"""
    from mathutils.geometry import tessellate_polygon
    L=[np.asarray(P,float)]+[np.asarray(h,float)[::-1] for h in H]; V_=np.vstack(L); f=[t for t in tessellate_polygon([[(x,y,0) for x,y in q] for q in L])]; F_=[]
    for t in f: a,c,d=V_[t[0]],V_[t[1]],V_[t[2]]; F_.append(list(t) if (c-a)[0]*(d-a)[1]-(c-a)[1]*(d-a)[0]>0 else list(t)[::-1])
    b.add(np.column_stack([V_,np.full(len(V_),z)]),[f[::-1] for f in F_] if down else F_,V_,m)
def sunk(b,q,P,z,deep,rim=.35,m=DK,fill=.10,wm=PD):
    """a basin let into the floor (which must have the hole): dark rim level with the floor, water a hand lower"""
    O=off(P,rim); ring(b,P,O,z+.02,m); wall(b,P[::-1],z-deep,z+.02,wm); b.poly(np.column_stack([P,np.full(len(P),z-fill)]),WA)

def dd(P,e=.4):
    """an outline without doubled points"""
    P=np.asarray(P,float); return P[[i for i in range(len(P)) if np.linalg.norm(P[i]-P[i-1])>e]]

def viabody(b,q,x0,x1,z=16.,par=True):
    """the beam of the viaduct with a trough and a guide rail for each way; enough lengths that it can be bent"""
    n=9 if q==0 else 4; a=np.linspace(0,1,n); k={0:9,1:5,2:3}[q]; X=np.linspace(x0,x1,k); O=np.column_stack([X,X*0,X*0]); N=np.tile(A(0,-1,0),(k,1)); H_=np.tile(A(0,0,1),(k,1)); L_=x1-x0; c0=(x0+x1)/2
    U=[(6.6-5.4*t**1.7,z-.9-1.9*math.sin(t*pi/2)) for t in a]; P=[(6.6,z+.25)]+U+[(-u,v) for u,v in U[::-1]]+[(-6.6,z+.25)]; T=[(-6.6,z+.25),(-6.2,z+.25),(-6.2,z-.35),(-.9,z-.35),(-.9,z+.35),(.9,z+.35),(.9,z-.35),(6.2,z-.35),(6.2,z+.25),(6.6,z+.25)]
    for pr,mt,rd in((P,None,q!=2),(T,[W,W,H2,W2,W2,W2,H2,W,W],False)):
        O_=O[:,None]+N[:,None]*A(*pr)[None,:,0:1]+H_[:,None]*A(*pr)[None,:,1:2]; l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(A(*pr),axis=0),axis=1))]); uv=np.stack(np.broadcast_arrays((X-x0)[:,None],l[None]),-1); ref=(c0,0,z-1.2)
        if mt is None: b.sheet(O_,W,uv,rd,away=ref)
        else:
            for j in range(len(pr)-1): b.sheet(O_[:,j:j+2],mt[j],uv[:,j:j+2],False,**({'to':(c0,(pr[j][0]+pr[j+1][0])/-2+(0 if j in(0,3,4,5,8) else (3.5 if pr[j][0]<0 and False else 0)),z+9)} if j in(0,2,4,6,8) else {'to':(c0,(3.5 if j in(1,3) else -3.5),z)}))
    if q<2:
        for s in(1,-1):
            c=s*3.55; m=8 if q==0 else 4; E=np.linspace(x0,x1,m+1); xs=(E[:-1]+E[1:])/2; b.boxes([(x,c,z-.02) for x in xs],[(L_/m+.01,1.5,.66)],W); b.boxes([(x,c+k_*.78,z+.02) for x in xs for k_ in(1,-1)],[(L_/m+.01,.10,.42)],D)
            if q==0:
                m=int(L_/2.4); b.boxes([(x,c,z+.32) for x in(np.arange(m)+.5)*L_/m+x0],[(2.2,1.0,.04)],D)
                if par: b.boxes([(x,s*6.4,z+.29) for x in xs],[(L_/8+.01,.10,.06)],CYA); X=np.linspace(x0,x1,25); a_=np.column_stack([X,X*0+s*6.42,X*0+z+.25]); b.rods(a_,a_+A(0,0,1.05),.03,MT,4); [b.rods(a_[:-1:3]+A(0,0,v),a_[3::3]+A(0,0,v),.03,MT,5) for v in(.5,1.05)]
        b.boxes([(x,0,z+.37) for x in np.linspace(x0,x1,13)[:-1]+L_/24],[(5.5,.5,.05)],'MEGA_53585a_.6_.5_g')
        if par: b.boxes([(x,0,z-2.86) for x in np.linspace(x0,x1,9)[:-1]+L_/16],[(4.,.5,.05)],WHT)
def viapillar(b,q,x=0.,z=16.,f=1.):
    k=(13,6,3)[q]; t=np.linspace(0,1,k); w=(1.15+.35*(1-t)**3)*f+(3.6 if f==1 else 2.1)*t**4; d=(1.5+.5*(1-t)**3)*f+.9*t**3; Z=t*(z-2.7); m=(20,10,6)[q]; an=np.linspace(0,2*pi,m+1); c,s=np.cos(an),np.sin(an); X=np.stack([np.sign(c)[None]*np.abs(c)[None]**.7*d[:,None]+x,np.sign(s)[None]*np.abs(s)[None]**.7*w[:,None],np.broadcast_to(Z[:,None],(k,m+1))],-1); b.sheet(X,CC,None,True,away=(x,0,8)); b.lathe([(2.4*f,-3.6 if f==1 else 0),(2.4*f,.22),(2.2*f,.3),(0,.3)],W2,m,(x,0,0)); b.cols.append(('box',(x,0,5),(3.6*f,2.9*f,10),0)); b.cols.append(('box',(x,0,.0),(4.4*f,4.4*f,.6),0))
    if q==0: b.boxes([(x+sx*1.62*f,0,3.2) for sx in(-1,1)],[(.05,.3,3.)],CYA)
# ---------------------------------------------------------------- the wall of a canal, seen from the water
def quaywall(b,q,x0,x1,y,s,skip=(),seed=0,deep=3.4,water=-1.35):
    """y: where the wall stands; s: on which side of it the land is (+1: +y). Joints, a dark line where the water stands, mooring rings, outlets, timber to lie against, low lamps, and what grows over the edge. skip: [(x0,x1)] stretches with something else before them"""
    r=np.random.default_rng(900+seed); free=lambda x,w=.6: all(x+w<a or x-w>c for a,c in skip) and x0+w<x<x1-w
    b.add([(x0,y,0),(x1,y,0),(x1,y,-deep),(x0,y,-deep)],[[3,2,1,0] if s>0 else [0,1,2,3]],[(x0,0),(x1,0),(x1,-deep),(x0,-deep)],CC,False,1)
    if q>1: return
    f=lambda d: y-s*d; n=int((x1-x0)/(.28 if q==0 else 3.)); X=np.linspace(x0,x1,n); top=water+.235+.035*np.sin(X*.9+seed)*np.sin(X*.37)+.05*np.maximum(0,np.sin(X*2.7+seed)*np.sin(X*1.13))+(r.uniform(-.022,.022,n) if q==0 else 0); D=f(.012)
    P=np.stack([np.column_stack([X,np.full(n,D),top]),np.column_stack([X,np.full(n,D),np.full(n,water-.05)])],1); uv=np.stack([np.column_stack([X,top]),np.column_stack([X,np.full(n,water-.05)])],1); b.sheet(P,'MEGA_565c48_.45_0_c',uv,False,to=(x0,y-s*50,0)) # where it is always wet
    P2=P.copy(); P2[:,1,2]=P2[:,0,2]; P2[:,0,2]+=.075+.03*np.sin(X*1.7)*np.sin(X*.61)+(r.uniform(-.018,.018,n) if q==0 else 0); P2[:,:,1]=f(.008); b.sheet(P2,'MEGA_9a988a_.6_0_c',uv,False,to=(x0,y-s*50,0))
    J=np.arange(math.ceil(x0/6)*6,x1,6.); J=J[[free(x,.3) for x in J]] if len(J) else J
    b.boxes([(x,f(.05),-.62) for x in J],[(.34,.10,1.2)],W2,bev=.02 if q==0 else 0)
    if q: return
    b.boxes([(x,f(.10),-.16) for x in J],[(.52,.22,.10)],W2,bev=.015)
    k=[x for x in np.arange(math.ceil(x0/12)*12+3.,x1,12.) if free(x)]                      # mooring rings on their plates
    for x in k: b.boxes([(x,f(.03),-.52)],[(.24,.05,.24)],DK,bev=.015); b.rod((x,f(.02),-.47),(x,f(.14),-.47),.022,MT,8); t=np.linspace(0,2*pi,15); C=np.column_stack([x+.13*np.sin(t),f(.11)+s*.05*np.cos(t),-.60+.13*np.cos(t)]); b.rods(C[:-1],C[1:],.016,MT,6)
    for i,x in enumerate(x for x in np.arange(math.ceil(x0/24)*24+9.,x1,24.) if free(x)):     # what the streets give back: an outlet with its thread of water
        R=Rx(pi/2*s); b.lathe([(.15,-.02),(.15,.20),(.205,.20),(.205,-.02)],MT,18,(x,y,-.72),R=R); b.disc((x,f(.02),-.72),.15,'PLAIN_0c1114_.9',18,R); z_=np.linspace(0,1,7); p=np.stack([np.column_stack([np.full(7,x+e*.05*(1-.3*z_)),f(.20)-s*.16*z_,-.84-.52*z_**2]) for e in(-1,1)],1); b.sheet(p,'MEGA_9fc0c8_.1_0_f',None,True,to=(x,y-s*9,0)); b.sheet(p+A(0,s*.006,0),'MEGA_9fc0c8_.1_0_f',None,True,away=(x,y-s*9,0))
    for x in np.arange(math.ceil(x0/24)*24-4.,x1,24.):                                      # timber for boats to lie against
        if free(x,1.): b.boxes([(x+d,f(.13),-.82) for d in(-.55,.55)],[(.20,.24,1.5)],'MEGA_5b4a36_.85_0_o',bev=.03); b.boxes([(x,f(.10),z_) for z_ in(-.42,-.98)],[(1.5,.10,.12)],'MEGA_5b4a36_.85_0_o',bev=.02); b.boxes([(x+d,f(.255),z_) for d in(-.55,.55) for z_ in(-.42,-.98)],[(.05,.02,.05)],MT)
    for x in np.arange(math.ceil(x0/12)*12-1.,x1,12.):                                      # low lamps, just over the water
        if free(x): b.boxes([(x,f(.03),-.80)],[(.62,.07,.16)],MT,bev=.012); b.boxes([(x,f(.07),-.805)],[(.52,.02,.07)],WRM)
    LV=['PLAIN_5c8a3c_.55_0_leaf','PLAIN_3f7a45_.55_0_leaf','PLAIN_7da04a_.55_0_leaf']
    for g,x in enumerate(np.arange(x0+5.,x1-4.,15.)+r.uniform(-3,3,len(np.arange(x0+5.,x1-4.,15.)))): # what grows over the edge
        if not free(x,1.6): continue
        V,F=[[],[],[]],[[],[],[]]
        for _ in range(int(r.integers(24,40))):
            c=x+r.normal(0,1.05); L_=r.uniform(.25,1.05)*math.exp(-((c-x)/1.9)**2); m=int(r.integers(0,3)); h_=.27; sw=r.uniform(-.12,.12)
            for j in range(max(4,int(L_/.07))):
                t=j*.07; p=A(c+sw*t+.02*math.sin(t*20),f(.36+.03*math.sin(t*9+c)) if t<.16 else f(.06+.05*math.sin(t*9+c)),h_-t*1.05 if t<.16 else h_-.02-t*1.1); a=j*2.4+c; d=nrm(A(math.cos(a),-s*(.45+.3*abs(math.sin(a))),-.55)); u=nrm(np.cross(d,A(0,-s,.3))); l=r.uniform(.085,.15); i0=len(V[m]); V[m]+=[p,p+d*l*.55+u*l*.36,p+d*l,p+d*l*.55-u*l*.36]; F[m].append([i0,i0+1,i0+2,i0+3])
        for m in range(3):
            if F[m]: b.add(V[m],F[m],np.tile([(0,0),(1,0),(1,1),(0,1)],(len(F[m]),1)),LV[m],False,1)
