"""Plants that stand in rooms and glasshouses, leaf by leaf: palms, tree ferns, bananas, big-leaved climbers, rosettes, bamboo, lianas, lilies, reeds, kitchen vegetables. Every plant is drawn for its size: q 0 with each leaflet, q 1 with a quarter of them, q 2 not at all.
import only; flora.py shot -> a picture of all of them side by side"""
from hh import *
G_=[f'PLAIN_{h}_.55_0_leaf' for h in('3f7a34','5c9440','2f5f34','7fae4c','28512c','8f9e3c')]; BARK='PLAIN_6d5a45_.9'; FIB='PLAIN_3d2f25_.95'; SOIL='PLAIN_33261d_.98'; STEM_='PLAIN_6a8a45_.6'; MOSS='MEGA_52702f_.95_0_v'; ROCK='MEGA_77736a_.85_0_c'; ROCK2='MEGA_5c5a54_.9_0_c'
SHAPE={'lance':[(0,.10),(.25,.85),(.5,1),(.8,.55),(1,.02)],'oval':[(0,.15),(.2,.8),(.5,1),(.8,.75),(1,.05)],'heart':[(0,.5),(.12,.95),(.35,1),(.7,.6),(1,.02)],'strap':[(0,.8),(.4,1),(.8,.7),(1,.03)],'quad':[(0,.55),(1,.10)],'small':[(0,.12),(.42,1),(1,.04)],'smallh':[(0,.55),(.3,1),(1,.04)],'paddle':[(0,.25),(.1,.75),(.35,1),(.7,.92),(.92,.6),(1,.1)]}
def leaves(b,O,D,N,L,W,m,shape='lance',droop=.25,fold=.16,curl=0.):
    """many leaves at once. O where they grow, D the way they point, N the side that looks at the light, L length, W width; droop: how far the tip hangs, as a share of the length; m one material or a list, dealt out by turns"""
    O=np.asarray(O,float).reshape(-1,3); k=len(O)
    if not k: return
    D=nrm(np.broadcast_to(np.asarray(D,float),(k,3)).copy()); N=np.broadcast_to(np.asarray(N,float),(k,3)); S_=nrm(np.cross(D,N)+1e-9); N=np.cross(S_,D); L=np.broadcast_to(np.asarray(L,float),(k,)); W=np.broadcast_to(np.asarray(W,float),(k,)); dr=np.broadcast_to(np.asarray(droop,float),(k,)); T=SHAPE[shape]; ns=len(T); flat=fold==0
    P=np.zeros((k,ns,2 if flat else 3,3))
    for i,(t,w) in enumerate(T):
        c=O+D*(L*t)[:,None]+N*(curl*L*t*t)[:,None]-A(0,0,1)*(dr*L*t**2)[:,None]
        for j,s in enumerate((-1,1) if flat else (-1,0,1)): P[:,i,j]=c+S_*(W*.5*w*s)[:,None]+N*(W*w*fold*abs(s))[:,None]
    nv=P.shape[2]; i=np.arange(ns*nv).reshape(ns,nv); f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); M=m if isinstance(m,(list,tuple)) else [m]
    for j,mm in enumerate(M):
        Q=P[j::len(M)]; n=len(Q)
        if n: b.add(Q.reshape(-1,3),(f[None]+(np.arange(n)*ns*nv)[:,None,None]).reshape(-1,4),np.tile(np.stack(np.meshgrid(np.linspace(0,1,ns),np.linspace(0,1,nv),indexing='ij'),-1).reshape(-1,2),(n,1)),mm,True)
def curve(o,d,L,droop,n=9,up=.0):
    """a stalk that leans over under its own weight: points and the way it points at each"""
    t=np.linspace(0,1,n); d=nrm(A(*d)); P=A(*o)+d*(L*t)[:,None]+A(0,0,1)*(L*(up*t-droop*t**2))[:,None]; return P,nrm(np.gradient(P,axis=0))
def trunk(b,P,r0,r1,m,n=10,rings=0):
    P=np.asarray(P,float); T=nrm(np.gradient(P,axis=0)); s=nrm(np.cross(T,A(.3,1,.02))); h=np.cross(s,T); t=np.linspace(0,2*pi,n+1); R=np.linspace(r0,r1,len(P)); 
    if rings: R=R*(1+.09*((np.arange(len(P))%2)*2-1))
    b.sheet(P[:,None]+(np.cos(t)[None,:,None]*s[:,None]+np.sin(t)[None,:,None]*h[:,None])*R[:,None,None],m,None,True,flip=True)
def frond(b,q,o,d,L,droop,n=18,w=.55,m=G_,stem=STEM_,r=.018,v=.5,taper=(.12,.55),start=.18):
    """a feather: a stalk with leaflets on both sides"""
    P,T=curve(o,d,L,droop,10 if q==0 else 4); trunk(b,P,r,r*.25,stem,5 if q==0 else 3); n=n if q==0 else max(3,n//4); t=np.linspace(start,.99,n); X=np.stack([np.interp(t,np.linspace(0,1,len(P)),P[:,i]) for i in range(3)],1); Y=np.stack([np.interp(t,np.linspace(0,1,len(P)),T[:,i]) for i in range(3)],1); side=nrm(np.cross(Y,A(0,0,1))); up=np.cross(side,Y); l=w*np.sin(pi*(taper[0]+(1-taper[0])*((t-start)/(1-start))**taper[1]))*(1 if q==0 else 1.25)+.03
    for s in(1,-1): leaves(b,X,Y*.55+side*s+up*(v-.35),up,l,l*(.16 if q==0 else .52)+.012,m[:2] if q==0 else m[0],'quad' if q or n>22 else 'lance' if w>.7 else 'quad',.22,0)
def palm(b,q,p,h=5.,seed=0,n=15,L=2.7,lean=.3,m=None):
    r=np.random.default_rng(seed+1); a=r.uniform(0,6.28); m=m or [G_[int(r.integers(3))],G_[int(r.integers(4))]]; t=np.linspace(0,1,24 if q==0 else 6); P=A(*p)+np.column_stack([lean*h*.18*np.sin(t*1.8)*math.cos(a),lean*h*.18*np.sin(t*1.8)*math.sin(a),h*t]); trunk(b,P,.17 if h>3 else .11,.10 if h>3 else .07,BARK,11 if q==0 else 5,q==0); top=P[-1]; b.col((p[0],p[1],p[2]+1.),(.4,.4,2.)); n=n if q==0 else 8
    if q==0: b.lathe([(.10,-.1),(.15,.05),(.10,.32),(.03,.6)],FIB,9,top); [leaves(b,[top+A(0,0,.15)],[A(.12*math.cos(i*2.1),.12*math.sin(i*2.1),1)],[A(math.cos(i*2.1),math.sin(i*2.1),.1)],1.3+.3*i,.10,m[1],'lance',.0) for i in range(2)]
    for i in range(n): t_=a+i*2.39996; e=1.15-1.25*(i/n)+r.normal()*.08; frond(b,q,top+A(0,0,.12+.2*(1-i/n)),(math.cos(t_)*math.cos(e),math.sin(t_)*math.cos(e),math.sin(e)),L*r.uniform(.85,1.1),.42+.25*(i/n),20,.62*L/2.7,m)
def treefern(b,q,p,h=2.6,seed=0,n=13,L=1.9):
    r=np.random.default_rng(seed+2); a=r.uniform(0,6.28); t=np.linspace(0,1,14 if q==0 else 4); P=A(*p)+np.column_stack([.10*h*np.sin(t*2.2)*math.cos(a),.10*h*np.sin(t*2.2)*math.sin(a),h*t]); trunk(b,P,.19,.13,FIB,10 if q==0 else 5,q==0); top=P[-1]; b.col((p[0],p[1],p[2]+1.),(.4,.4,2.))
    for i in range(n if q==0 else 7): t_=a+i*2.39996; e=.85-.75*(i/n); frond(b,q,top+A(0,0,.05),(math.cos(t_)*math.cos(e),math.sin(t_)*math.cos(e),math.sin(e)),L*r.uniform(.8,1.1),.52,26,.46,[G_[3],G_[0]],FIB,.014,.4,(.3,.8),.10)
    if q==0:
        for i in range(4): # young ones, still rolled up
            t_=a+i*1.7; u=np.linspace(0,1,16); c=np.stack([.05+.16*u**2+.07*np.maximum(0,u-.55)*np.cos((u-.55)*16),.62*np.minimum(u,.75)+.07*np.sin(np.maximum(0,u-.55)*16)],1); Q=top+np.column_stack([c[:,0]*math.cos(t_),c[:,0]*math.sin(t_),c[:,1]]); trunk(b,Q,.018,.008,G_[3],5)
def banana(b,q,p,h=2.4,seed=0,n=8,m=(G_[1],G_[3])):
    r=np.random.default_rng(seed+3); a=r.uniform(0,6.28); trunk(b,A(*p)+np.column_stack([np.zeros(6),np.zeros(6),np.linspace(0,h,6)]),.16,.09,'PLAIN_7d8a48_.7',9 if q==0 else 5); b.col((p[0],p[1],p[2]+1.),(.34,.34,2.))
    for i in range(n if q==0 else 5):
        t_=a+i*2.39996; e=1.25-.75*(i/n); d=A(math.cos(t_)*math.cos(e),math.sin(t_)*math.cos(e),math.sin(e)); L=r.uniform(1.5,2.3)*h/2.4; o=A(p[0],p[1],p[2]+h-.15); st=o+d*.45; b.rod(o,st,.035,G_[3],6,.022)
        if q: leaves(b,[st],[d],[A(-d[0]*d[2],-d[1]*d[2],1)],L,.62,m[i%2],'paddle',.38); continue
        # torn by the draught into strips, as they are
        k=11; P,T=curve(st,d,L,.38,k+1); side=nrm(np.cross(T,A(0,0,1))); up=np.cross(side,T); trunk(b,P,.022,.006,G_[3],5); w=.36*np.interp(np.linspace(0,1,k),[0,.12,.4,.75,1],[.35,.85,1,.85,.25])
        for s in(1,-1): leaves(b,(P[:-1]+P[1:])/2,side[:-1]*s+T[:-1]*.30+up[:-1]*(.25+r.normal(size=(k,1))*.12),T[:-1],w,L/k*r.uniform(.92,1.25,k),m[i%2],'quad',.22,0)
        for s in(1,-1): leaves(b,(P[:-1]+P[1:])/2,side[:-1]*s+T[:-1]*.12+up[:-1]*.22,T[:-1],w*.9,L/k*1.35,m[i%2],'strap',.25,0)
def bigleaf(b,q,p,s=1.,seed=0,n=19,m=(G_[0],G_[2],G_[1]),shape='heart',h=(.5,1.3),wide=.42):
    """a clump of broad leaves, each on a stalk of its own"""
    r=np.random.default_rng(seed+4); n=n if q==0 else max(4,n//3); a=np.arange(n)*2.39996+seed; e=np.linspace(1.35,.45,n)+r.normal(size=n)*.1; H=r.uniform(h[0],h[1],n)*s; D=np.column_stack([np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e)]); O=np.tile(A(*p),(n,1)); E=O+D*H[:,None]; b.rods(O,E,.010*s,STEM_,4 if q else 5); l=r.uniform(.8,1.25,n)*wide*s*(1 if q==0 else 1.5); d=np.column_stack([np.cos(a),np.sin(a),np.full(n,-.35)]); leaves(b,E,d,np.column_stack([np.cos(a)*.5,np.sin(a)*.5,np.ones(n)]),l,l*.82,list(m),shape,.25,.12)
def rosette(b,q,p,s=1.,seed=0,n=22,m=(G_[2],G_[4]),heart=None,w=.12,e=(1.35,.25),droop=.12,L=.8):
    """leaves in a rose: agaves, bromelias"""
    r=np.random.default_rng(seed+5); n=n if q==0 else 8; a=np.arange(n)*2.39996; k=np.linspace(0,1,n); E=e[0]+(e[1]-e[0])*k; D=np.column_stack([np.cos(a)*np.cos(E),np.sin(a)*np.cos(E),np.sin(E)]); leaves(b,A(*p)+D*.03*s,D,np.column_stack([-np.cos(a),-np.sin(a),np.full(n,.6)]),L*s*(.55+.45*np.sin(pi*(.25+.6*k))),w*s*(1 if q==0 else 1.7),list(m),'strap',droop,.22)
    if heart and q==0: n2=9; a=np.arange(n2)*2.39996+1; D=np.column_stack([np.cos(a)*.5,np.sin(a)*.5,np.ones(n2)]); leaves(b,np.tile(A(*p),(n2,1))+A(0,0,.05*s),D,np.column_stack([-np.cos(a),-np.sin(a),np.full(n2,.4)]),.42*s,.08*s,heart,'lance',.0,.2)
def cactus(b,q,p,h=2.,r=.17,k=10,arms=0,m='PLAIN_4a7a4c_.7',seed=0):
    n=k*4 if q==0 else 8; t=np.linspace(0,2*pi,n+1); z=np.linspace(0,1,12 if q==0 else 4); R=r*(1-(z**7))**.5*(1+.04*np.sin(z*19)); ri=1+.13*np.cos(t*k) if q==0 else np.ones(n+1); b.sheet(np.stack([np.stack([p[0]+R*c*math.cos(a),p[1]+R*c*math.sin(a),p[2]+z*h],-1) for a,c in zip(t,ri)]),m,None,True); b.col((p[0],p[1],p[2]+min(h,2)/2),(r*2,r*2,min(h,2)))
    if q==0: 
        a=np.arange(k)*2*pi/k; Zz=np.arange(.12,h*.93,.13); X=np.array([[p[0]+math.cos(t_)*r*1.13*(1-(zz/h)**7)**.5,p[1]+math.sin(t_)*r*1.13*(1-(zz/h)**7)**.5,p[2]+zz] for t_ in a for zz in Zz]); D=np.array([[math.cos(t_),math.sin(t_),.3] for t_ in a for _ in Zz]); b.rods(X,X+D*.035,.0022,'PLAIN_d9cfae_.7',3); b.rods(X,X+D[:,[1,0,2]]*A(-1,1,.5)*.03,.0022,'PLAIN_d9cfae_.7',3)
        for i in range(arms):
            t_=seed+i*2.4; o=A(p[0]+math.cos(t_)*r,p[1]+math.sin(t_)*r,p[2]+h*(.42+.12*i)); u=np.linspace(0,1,12); Q=o+np.column_stack([(.10+.26*np.sin(np.minimum(u*2.2,1)*pi/2))*math.cos(t_),(.10+.26*np.sin(np.minimum(u*2.2,1)*pi/2))*math.sin(t_),.9*np.maximum(0,u-.25)+.0]); trunk(b,Q,r*.62,r*.5,m,14); b.lathe([(r*.5,0),(r*.36,r*.3),(0,r*.42)],m,14,Q[-1],sharp=False)
def bamboo(b,q,p,h=6.,n=9,s=.5,seed=0,m=(G_[3],G_[1])):
    r=np.random.default_rng(seed+6); n=n if q==0 else 4; XY=r.normal(size=(n,2))*s; b.col((p[0],p[1],p[2]+1.),(s*2.4,s*2.4,2.))
    for i in range(n):
        l=r.normal(size=2)*.10; H=h*r.uniform(.7,1.05); t=np.linspace(0,1,2 if q else 14); P=np.column_stack([p[0]+XY[i,0]+l[0]*H*t**2,p[1]+XY[i,1]+l[1]*H*t**2,p[2]+H*t]); trunk(b,P,.034,.014,'PLAIN_8a9a4a_.45',7 if q==0 else 4); q==0 and b.rods(P[1:-1]-A(0,0,.012),P[1:-1]+A(0,0,.012),.038*np.linspace(1,.5,12),'PLAIN_6c7a38_.5',7)
        k=(190,16)[q]; u=r.uniform(.30,1,k); O=np.stack([np.interp(u,t,P[:,j]) for j in range(3)],1); a=r.uniform(0,6.28,k); D=np.column_stack([np.cos(a),np.sin(a),r.uniform(-.1,.7,k)]); O=O+D*r.uniform(.02,.42,k)[:,None]*np.linspace(1.2,.6,k)[:,None]; leaves(b,O,D,A(0,0,1),r.uniform(.22,.40,k)*(1 if q==0 else 2.6),.045*(1 if q==0 else 4),list(m),'small' if q==0 else 'quad',.55,0)
def liana(b,q,p0,p1,sag=1.2,seed=0,m=(G_[1],G_[0]),d=36,s=.15,r=.016):
    """a climber from one place to another, hanging in between"""
    r_=np.random.default_rng(seed+7); t=np.linspace(0,1,14 if q==0 else 5); P=A(*p0)*(1-t)[:,None]+A(*p1)*t[:,None]-A(0,0,1)*(sag*4*t*(1-t))[:,None]; q==0 and trunk(b,P,r,r*.7,FIB,5); L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum(); k=int(L*d*(1 if q==0 else .3)); u=r_.uniform(0,1,k); O=np.stack([np.interp(u,t,P[:,j]) for j in range(3)],1); a=r_.uniform(0,6.28,k); D=np.column_stack([np.cos(a),np.sin(a),r_.uniform(-.9,.2,k)]); leaves(b,O+D*.03,D,np.column_stack([np.cos(a)*.4,np.sin(a)*.4,np.ones(k)]),s*(1 if q==0 else 1.9)*r_.uniform(.7,1.3,k),s*.8*(1 if q==0 else 1.9),list(m),'smallh' if q==0 else 'quad',.3,0)
def curtain(b,q,x0,x1,y,z,l=(1.,3.),n=20,seed=0,m=(G_[3],G_[1]),along='x'):
    """thin shoots that hang down in a row"""
    r=np.random.default_rng(seed+8); n=n if q==0 else n//3
    for i in range(n): u=x0+(x1-x0)*(i+r.random())/n; o=(u,y+r.normal()*.05,z) if along=='x' else (y+r.normal()*.05,u,z); L=r.uniform(*l); liana(b,q,o,(o[0]+r.normal()*.05,o[1]+r.normal()*.05,z-L),0,seed*50+i,m,30,.095,.005)
def reeds(b,q,p,s=.5,h=1.4,n=34,seed=0,m=(G_[1],G_[5]),w=.018,cat=False):
    r=np.random.default_rng(seed+9); n=n if q==0 else 7; a=r.uniform(0,6.28,n); R=s*np.sqrt(r.random(n)); O=np.column_stack([p[0]+R*np.cos(a),p[1]+R*np.sin(a),np.full(n,p[2])]); D=np.column_stack([np.cos(a)*.18,np.sin(a)*.18,np.ones(n)])+r.normal(size=(n,3))*.08; leaves(b,O,D,np.column_stack([-np.sin(a),np.cos(a),np.full(n,.05)]),h*r.uniform(.65,1.1,n),w*(1 if q==0 else 3.5),list(m),'strap',.10,.0)
    if cat and q==0: k=6; b.rods(O[:k],O[:k]+D[:k]*h*.9,.005,STEM_,4); b.rods(O[:k]+D[:k]*h*.80,O[:k]+D[:k]*h*.93,.018,'PLAIN_5a3a22_.9',7)
def lilies(b,q,c,R,z,n=14,seed=0,bloom=('PLAIN_f3d9e2_.5_0_leaf','PLAIN_f6f1e4_.5_0_leaf')):
    """floating leaves, some of them as big as a tray, and flowers"""
    r=np.random.default_rng(seed+10); put=[]
    for _ in range(n*12):
        s=r.uniform(.14,.34) if r.random()<.75 else r.uniform(.5,.8); a=r.uniform(0,6.28); d=R*math.sqrt(r.random()); x,y=c[0]+d*math.cos(a),c[1]+d*math.sin(a)
        if all(math.hypot(x-X,y-Y)>s+S_ for X,Y,S_ in put): put.append((x,y,s))
        if len(put)>=n: break
    for i,(x,y,s) in enumerate(put):
        t0=r.uniform(0,6.28); k=(18,7)[min(q,1)]; pr=[(0,.0),(s*.93,.004),(s,.012)] if s<.45 else [(0,.0),(s*.94,.004),(s,.05)]; b.lathe(pr,G_[(i%3)],k,(x,y,z+.006),a0=t0,a1=t0+2*pi*(.965 if s<.45 else 1),sharp=False)
        if i%4==1 and q==0:
            u=r.uniform(0,6.28); X,Y=x+(s+.12)*math.cos(u),y+(s+.12)*math.sin(u)
            for ring_,(l,e,k_) in enumerate(((.13,.35,9),(.11,.8,8),(.08,1.2,6))): a=np.arange(k_)*2*pi/k_+ring_*.3; D=np.column_stack([np.cos(a)*math.cos(e),np.sin(a)*math.cos(e),np.full(k_,math.sin(e))]); leaves(b,np.tile(A(X,Y,z+.02),(k_,1)),D,np.column_stack([-np.cos(a),-np.sin(a),np.full(k_,.5)]),l,.05,bloom[i//4%2],'lance',-.1,.2)
            b.lathe([(.022,0),(.026,.03),(0,.04)],'PLAIN_e2b23a_.6',8,(X,Y,z+.03))
def flowers(b,q,p,s=.5,h=.5,n=18,c='PLAIN_d2553a_.5_0_leaf',seed=0,kind='star',l=.06):
    """upright flowers over a tuft of leaves"""
    r=np.random.default_rng(seed+11); n=n if q==0 else 4; a=r.uniform(0,6.28,n); R=s*np.sqrt(r.random(n)); H=h*r.uniform(.7,1.15,n); O=np.column_stack([p[0]+R*np.cos(a),p[1]+R*np.sin(a),np.full(n,p[2])]); E=O+np.column_stack([r.normal(size=n)*.06,r.normal(size=n)*.06,H]); q==0 and b.rods(O,E,.0045,STEM_,3); reeds(b,q,p,s,h*.7,int(n*1.6),seed,(G_[0],G_[1]),.02)
    if q: leaves(b,E,A(0,0,1)+r.normal(size=(n,3))*.5,A(1,0,.2),l*3.4,l*2.6,c,'quad',0,0); return
    k=6 if kind=='star' else 9
    for i in range(n):
        t=np.arange(k)*2*pi/k+a[i]
        if kind=='spike': j=np.linspace(0,1,k); t=j*9.; leaves(b,E[i]-A(0,0,1)*(j*.22)[:,None],np.column_stack([np.cos(t),np.sin(t),np.full(k,.35)]),A(0,0,1),l*(1.1-.7*(1-j)),l*.7,c,'oval',0,.2)
        else: e=.35 if kind=='star' else .9; leaves(b,np.tile(E[i],(k,1)),np.column_stack([np.cos(t)*math.cos(e),np.sin(t)*math.cos(e),np.full(k,math.sin(e))]),np.column_stack([-np.cos(t),-np.sin(t),np.ones(k)]),l,l*.55,c,'oval',.1,.2); b.lathe([(l*.22,0),(l*.2,l*.2),(0,l*.28)],'PLAIN_e2b23a_.6',6,E[i])
def cover(b,q,P,z,d=30.,seed=0,h=(.10,.35),m=(G_[0],G_[2],G_[1]),s=.19,shape='small'):
    """low leaves all over an outline"""
    r=np.random.default_rng(seed+12); P=A(*P)[:,:2]; lo,hi=P.min(0),P.max(0); k=int((hi-lo).prod()*d*(1 if q==0 else .16)); X=r.uniform(lo,hi,(k,2)); n=len(P); ins=np.zeros(k,bool)
    for i in range(n): a,c=P[i],P[(i+1)%n]; e=(a[1]>X[:,1])!=(c[1]>X[:,1]); ins^=e&(X[:,0]<(c[0]-a[0])*(X[:,1]-a[1])/((c[1]-a[1]) if abs(c[1]-a[1])>1e-9 else 1e-9)+a[0])
    X=X[ins]; k=len(X); a=r.uniform(0,6.28,k); e=r.uniform(.15,1.1,k); leaves(b,np.column_stack([X,z+r.uniform(h[0]*.2,h[1]*.6,k)]),np.column_stack([np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e)]),np.column_stack([-np.cos(a)*.4,-np.sin(a)*.4,np.ones(k)]),s*r.uniform(.7,1.4,k)*(1 if q==0 else 2.1),s*.62*(1 if q==0 else 2.1),list(m),shape if q==0 else 'quad',.2,0)
def boulder(b,q,p,s=(1.,.8,.6),seed=0,m=ROCK,moss=.35,col=True):
    r=np.random.default_rng(seed+13); n,k=((26,15),(10,6))[min(q,1)]; t=np.linspace(0,2*pi,n+1); f=np.linspace(-.25,pi/2,k); c=r.uniform(-1,1,(7,3)); w=r.uniform(.35,1.,7); D=np.stack([np.cos(t)[:,None]*np.cos(f)[None],np.sin(t)[:,None]*np.cos(f)[None],np.broadcast_to(np.sin(f)[None],(n+1,k))],-1); c=nrm(c); R=np.ones(D.shape[:2])
    for ci,wi in zip(c,w): d=D@ci; R=np.minimum(R,np.where(d>.05,(.62+.3*wi)/np.maximum(d,.05),9.)) # planes cut off a ball: broken stone
    R=R+.03*np.sin(D[...,0]*7+seed)*np.sin(D[...,1]*9)+.02*np.sin(D[...,2]*17+D[...,0]*11); P=D*R[...,None]*A(*s)+A(*p); b.sheet(P,m,None,True); 
    if moss: j=max(2,int(k*moss)); b.sheet((D*(R[...,None]+.012)*A(*s)+A(*p))[:,-j:],MOSS,None,True)
    col and b.col((p[0],p[1],p[2]+s[2]*.4),(s[0]*1.5,s[1]*1.5,s[2]*.9))
if __name__=='__main__':
    reset(); b=Big('FL_0',5); b.poly([(-14,-9,0),(16,-9,0),(16,9,0),(-14,9,0)],LW); q=0
    palm(b,q,(-11,2,0)); palm(b,q,(-7.6,4,0),2.6,3,12,1.9); treefern(b,q,(-6.6,-.6,0)); banana(b,q,(-3.4,1,0)); bigleaf(b,q,(-1.2,-1.6,0)); rosette(b,q,(.6,-2.2,0)); rosette(b,q,(1.9,-2.4,0),.6,3,18,(G_[1],G_[3]),'PLAIN_c23a4a_.5_0_leaf',.13,(1.2,.5),.3); cactus(b,q,(3.,-.5,0),2.2,.18,10,2); cactus(b,q,(3.9,-1.6,0),.5,.26,16); bamboo(b,q,(6.4,3,0)); liana(b,q,(-3,4,4.6),(4,4,4.2),1.6); reeds(b,q,(6.6,-1,0),cat=True); b.poly([(8,-5,.02),(14,-5,.02),(14,1,.02),(8,1,.02)],WA); lilies(b,q,(11,-2),2.6,.02); flowers(b,q,(4.6,-3.4,0)); flowers(b,q,(6.,-3.6,0),.4,.9,8,'PLAIN_6c55b8_.5_0_leaf',4,'spike'); cover(b,q,[(-8,-6),(-3,-6),(-3,-4),(-8,-4)],0.); boulder(b,q,(-10,-3.6,0),(1.3,1.,.9),3); boulder(b,q,(8.2,1.6,0),(.8,.7,.5),5); curtain(b,q,-2,3,5.4,4.8,(1.,2.6),16)
    o=b.build(); print(sum(len(p.vertices)-2 for p in o.data.polygons)); render(SCR+'/flora.jpg',(1,-13,3.2),(.6,1,1.5),24,(1100,620),24,sun=(42,0,30),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.0)
