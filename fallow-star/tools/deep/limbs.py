"""Pieces that many animals share: domes to lay plates on, keeled plates, tail bands, jointed legs, toes, hands, feelers, and paints for shell, skin and crust."""
from beast import *
def dome(tab,ex=1.):
    """back of an animal. rows: y, half width, height, foot height. returns S(a,y): a -1..1 from edge to edge"""
    lo,hi=min(r[0] for r in tab),max(r[0] for r in tab); Y=np.linspace(lo,hi,400); C=[curve(tab,Y,k) for k in(1,2,3)]
    def S(a,y):
        g=[np.interp(y,Y,c) for c in C]; t=np.asarray(a,float)*pi/2; return np.stack(np.broadcast_arrays(g[0]*np.sin(t),y,g[2]+g[1]*np.sign(np.cos(t))*np.abs(np.cos(t))**ex),-1)
    def N(a,y): e=.01; da=S(np.asarray(a)+e,y)-S(np.asarray(a)-e,y); dy=S(a,np.asarray(y)+e)-S(a,np.asarray(y)-e); return unit(np.cross(da,dy))
    S.N=N; S.lo,S.hi=lo,hi; return S
def plate(b,part,S,a0,y0,da,L,keel=.05,lift=.02,rise=.06,tip=.05,th=.02,w=None,shape=1.6,front=.8,jag=.0,seed=0,rows=16,cols=13,dens=1.,wide=.45,skew=0.):
    """one keeled scale lying on the dome, free end behind"""
    r=np.random.default_rng(abs(seed)); v=np.linspace(0,1,rows)[:,None]; u=np.linspace(-1,1,cols)[None]; U,Vv=np.broadcast_arrays(u,v); wv=np.where(Vv<wide,front+(1-front)*np.sin(np.clip(Vv/wide,0,1)*pi/2),np.clip(1-((Vv-wide)/(1-wide))**shape,0,1)); ph=r.uniform(0,6,4); j=1+jag*(np.sin(Vv*17+ph[0])*np.sin(Vv*7+ph[1])+.5*np.sin(Vv*41+ph[2]))*(np.abs(U)>.9)
    a=a0+da*U*wv*j+skew*Vv; y=np.maximum(y0-L*Vv,S.lo-L*.5); P=S(a,y); N=S.N(a,np.clip(y,S.lo+.02,S.hi-.02)); k=np.clip(1-np.abs(U),0,1)**1.15; h=lift+rise*Vv**1.3+keel*k*(.35+.65*np.sin(np.clip(Vv*1.1,0,1)*pi*.5))+tip*Vv**4+.10*keel*np.sin(U*9+ph[3])*np.sin(Vv*8+ph[1]); P=P+N*h[...,None]
    return b.sheet(part,P,th*(1-.75*np.abs(U)**3)*(1-.7*Vv**4)*np.minimum(1,wv*4+.05),w,dens,np.stack([np.abs(U),Vv],-1))
def band(b,part,S,y0,L,amax=.95,keels=(0.,),kh=.04,kw=.10,lift=.02,rise=.05,th=.02,w=None,jag=.2,teeth=9,seed=0,rows=12,cols=49,dens=1.,point=.35,front=0.):
    """one plate that spans the whole back, with keels and a toothed free edge behind"""
    r=np.random.default_rng(abs(seed)); v=np.linspace(0,1,rows)[:,None]; u=np.linspace(-1,1,cols)[None]; U,Vv=np.broadcast_arrays(u,v); K=sum(np.exp(-((U-k)/kw)**2) for k in keels); tz=np.abs(((U*teeth/2+.5)%1)*2-1)**1.6; e=1+jag*(tz-.4)+point*np.minimum(K,1)*.6+.05*np.sin(U*31+r.uniform(0,6)); y=y0-L*Vv*np.where(Vv>0,e**Vv,1)+front*(np.abs(U)**2)*(1-Vv)*-1; y=np.maximum(y,S.lo-L*.8); a=amax*U*(1+.03*np.sin(Vv*9+seed)); P=S(a,y); N=S.N(a,np.clip(y,S.lo+.02,S.hi-.02)); h=lift+rise*Vv**1.4+kh*np.minimum(K,1)*(.4+.6*Vv)+.25*rise*np.sin(U*13+seed)*np.sin(Vv*6); P=P+N*h[...,None]
    return b.sheet(part,P,th*(1-.8*np.abs(U)**6)*(1-.65*Vv**5),w,dens,np.stack([np.abs(U),Vv],-1))
def env(b,rad,p=5.):
    """weights by distance to the bones: rad = {bone or chain: reach}"""
    R={}
    for k,r in rad.items():
        L=[q for q in b.bones if q[0]==k or q[0].rsplit('_',1)[0]==k]; assert L,k
        for q in L: R[q[0]]=(q[1],q[2],r)
    def w(v):
        o={}
        for k,(A,B_,r) in R.items(): d=B_-A; t=np.clip((v-A)@d/(d@d),0,1)[:,None]; e=np.linalg.norm(v-A-d*t,axis=1); o[k]=1/np.maximum(e/r,.05)**p
        z=sum(o.values()); return {k:a/z for k,a in o.items()}
    return w
def seglimb(b,part,name,P,r,parent=None,k=14,cuff=.18,neck=.62,flat=None,up=None,dens=1.,spikes=0,sp=.12,seed=0,bow=0.,part2=None,last=None):
    """a leg in armour: every joint piece is thin where it enters the one before and flares over the next; bones along"""
    P=[np.array(q,float) for q in P]; b.chain(name,P,parent); rg=np.random.default_rng(abs(seed)); n=len(P)-1; r=list(r)
    for i in range(n):
        A,B_=P[i],P[i+1]; d=B_-A; L=np.linalg.norm(d); t=np.array([-.10,-.02,.06,.16,.32,.5,.68,.84,.93,.985,1.0,1.02]); prof=np.array([neck*.7,neck*.95,neck*1.1,.92,1.03,1.05,1.0,1.0,1.05,1.0+cuff,1.0+cuff*.8,neck*.9]); 
        if i==n-1 and last is not None: prof=np.interp(t,*zip(*last))
        R=np.interp(t,[0,1],[r[i],r[i+1]])*prof; Q=A+d*t[:,None]; 
        if bow: s_=unit(np.cross(d,np.cross([0,0,1.],d)+1e-6)); Q=Q+s_*(bow*L*np.sin(np.clip(t,0,1)*pi))[:,None]
        f=1. if flat is None else flat[i] if np.ndim(flat) else flat; b.tube(part,Q,R,k,f'{name}_{i:02d}',dens,flat=R*f,up=up)
        for j in range(spikes):
            q=.2+.7*(j+rg.uniform(0,.6))/max(spikes,1); a=rg.uniform(0,2*pi); u=unit(np.cross(d,[.3,.2,1])); w_=unit(np.cross(d,u)); D=u*math.cos(a)+w_*math.sin(a); o=A+d*q+D*np.interp(q,t,R)*.9; b.spike(part2 or part,o,o+(D*.8+unit(d)*.5)*sp*L,sp*L*.22,k=5,n=3,w=f'{name}_{i:02d}',dens=dens*.8)
def toes(b,part,claw,c,out,n,L,r,w,spread=1.0,down=(0,0,-1),drop=.4,k=8,rings=5,cl=.4,dens=1.,arch=.35):
    """toes fanned out from c: ringed, arched, each with a claw"""
    c=np.array(c,float); out=unit(np.array(out,float)); dn=np.array(down,float); s=unit(np.cross(out,dn))
    for i in range(n):
        a=(i/(n-1)-.5)*2*spread if n>1 else 0.; D=unit(out*math.cos(a)+s*math.sin(a)); l=L*(1-.18*abs(a)); t=np.linspace(0,1,rings*3+1); Q=c+D*(l*t)[:,None]-dn*(arch*l*np.sin(t*pi)*.8)[:,None]+dn*(drop*l*t**1.5)[:,None]; R=r*(1-.42*t)*(1+.16*np.abs(np.sin(t*rings*pi))); b.tube(part,Q,R,k,w,dens); e=Q[-1]; dd=unit(Q[-1]-Q[-3]); b.spike(claw,e-dd*r*.3,e+dd*cl*l+dn*cl*l*.35,r*.60,-dn*cl*l*.12,6,4,w,.8,dens*.7)
def feeler(b,part,name,pts,r0,r1,parent,n=3,k=5,seg_=14,dens=.7,rings=0):
    """a thin hanging or trailing thread with its own chain of bones"""
    Q=path(pts,seg_); t=np.linspace(0,1,seg_); C=path(pts,n+1); b.chain(name,C,parent); R=(r0+(r1-r0)*t**.8)*(1+(.18*np.abs(np.sin(t*rings*pi)) if rings else 0)); b.tube(part,Q,R,k,b.along(name),dens)
def shellpaint(T,base,dark,light,moss=None,rust=None,f=1.,rings=9,seed=0,edge=.6,crust=.5,b=2.2):
    """bony plate: growth lines parallel to the free edge, pits, crust of lime and weed, worn light keels and rims. uses s = distance from the keel, t = along"""
    P=T.p*f; s,t=T.s,T.t; big=fbm(P,2.,seed+1); med=fbm(P,7.,seed+3); fine=fbm(P,26.,seed+5,4); mic=fbm(P,70.,seed+7,2); g=t+.35*s*s+.04*med; gl=np.abs(np.sin(g*rings*pi)); rad_=ridged(np.stack([s*9+med*.4,t*1.6+big*.5,T.x*0],1),1.,seed+9,4); d1,d2,ci=cell(P,15,seed+2); pit=ss(.33,.12,d1)*ss(-.1,.3,med); d3,_,_=cell(P,34,seed+4); lime=ss(.50,.22,d3)*ss(.18,.5,big*.6+fine*.6)*crust*2
    flk=ridged(P*np.array([1,1.6,1],F)+med[:,None]*.05,11.,seed+13,4); h=b*(.0040*(1-gl)**3*-1+.0045*rad_+.0060*flk+.0026*fine-.005*pit+.0060*np.clip(lime,0,1)+.0010*mic)/f; c=np.broadcast_to(hx(base),(len(P),3)).copy(); c=lay(c,dark,ss(.1,-.5,big)*.65); c=lay(c,light,ss(.55,.95,rad_)*.35); c=lay(c,dark,(1-gl)**4*.55); c=lay(c,dark,pit*.7); rim=np.maximum(ss(.80,1.,s),ss(.84,1.,t)); c=lay(c,light,rim*edge*(.6+.5*med)); c=lay(c,light,ss(.14,.0,s)*edge*.6*ss(-.3,.4,med))
    strk=fbm(np.stack([s*7+med*.5,t*1.3+T.x*0,big*.8],1),1.,seed+17,4); c=lay(c,dark,ss(.05,-.5,strk)*.55); c=lay(c,light,ss(.1,.6,strk)*.38); c=lay(c,dark,ss(.50,.25,flk)*.42); c=lay(c,light,ss(.70,.95,flk)*.40)
    if rust: c=lay(c,rust,ss(-.15,.75,fbm(P,3.3,seed+15)*.7+.35*fine+.4*strk)*.8)
    if moss: c=lay(c,moss,ss(-.1,.85,fbm(P,2.2,seed+11)+.4*fine-.3*strk)*ss(-.2,.5,T.n[:,2])*.75)
    c=lay(c,'c9c0a8',np.clip(lime,0,1)*.45); c*=(.9+.25*fine)[:,None]; ro=.30+.25*np.clip(lime,0,1)+.12*(1-gl)-.10*flk+.12*ss(.5,.2,flk); return c,h,np.clip(ro,.1,1)
def skinpaint(T,base,dark,light,f=1.,seed=0,wr=1.,peb=1.,dirs=(1,1,1)):
    """leathery skin: folds, a net of fine wrinkles, small warts"""
    P=T.p*f; Q=P*np.array(dirs,F); big=fbm(P,2.2,seed+1); med=fbm(P,8.,seed+3); W=ridged(Q+med[:,None]*.03,9.,seed+5,4); d1,d2,ci=cell(P,38,seed+2); net=ss(.02,.22,d2-d1); wart=np.clip(1-(d1/.6)**2,0,1); h=(.011*W*wr+.0026*net*peb+.0024*wart*peb)/f; c=np.broadcast_to(hx(base),(len(P),3)).copy(); c=lay(c,dark,ss(.6,.2,W)*.6); c=lay(c,light,ss(.62,.95,W)*.35); c=lay(c,dark,(1-net)*.4); c=lay(c,light,ss(.1,.6,big+.4*med)*.4); c*=(.88+.24*ci*wart)[:,None]; return c,h,.42-.12*W+.05*med
def eyepaint(T,c,h,ro,part='eye',iris=None,pupil=.16,slit=False,white=None):
    e=T.is_(part); r=T.s; an=T.t*2*pi; k=np.broadcast_to(hx('060607'),c.shape).copy()
    if iris: pr=r if not slit else np.hypot(r*np.cos(an)*3.6,r*np.sin(an)); ir=ss(.36,.33,r)*ss(pupil-.02,pupil+.02,pr); k=lay(k,iris,ir*(.6+.4*np.sin(an*31+np.sin(an*5)))); k=lay(k,white or '2a211b',ss(.36,.40,r))
    c[e]=k[e]; return c,np.where(e,0,h),np.where(e,.05,ro)
def put(T,names,c,h,ro,c2,h2,ro2):
    m=np.zeros(len(h),bool)
    for n in names.split(): m|=T.is_(n)
    c[m]=c2[m]; return c,np.where(m,h2,h),np.where(m,ro2,ro)
def clawpaint(T,part,c,h,ro,root='4a3f33',tip='15110e',t0=.25,t1=.8): m=T.is_(part); k=mix(np.broadcast_to(hx(root),c.shape),hx(tip),ss(t0,t1,T.s)); k*=(.85+.3*ridged(T.p*[3,3,1],22,5,2))[:,None]; c[m]=k[m]; return c,np.where(m,.0006*ridged(T.p*[3,3,1],22,5,2),h),np.where(m,.25,ro)
def frames(Q,up=(0,0,1)):
    """along a curve: direction, top and side"""
    T=unit(np.gradient(np.asarray(Q,float),axis=0)); u=np.array(up,float); U=[]
    for t in T: u=u-t*u.dot(t); u=unit(u); U.append(u)
    U=np.array(U); return T,U,np.cross(T,U)
def scute(b,part,Q,R,t0,t1,w,half=1.7,flare=.18,lip=.12,teeth=0.,keel=.12,up=(0,0,1),th=.008,rows=9,cols=21,dens=1.,sink=.96):
    """a plate wrapped over the top of a limb that follows the curve Q (n,3) with radii R; t0..t1 along it, free edge at t1"""
    Q=np.asarray(Q,float); n=len(Q); T,U,W=frames(Q,up); tt=np.linspace(0,1,n); v=np.linspace(0,1,rows)[:,None]; a=np.linspace(-half,half,cols)[None]; e=lip*np.exp(-(a/.45)**2)*v**3+teeth*np.abs(np.sin(a*4.5))*v**4; t=np.clip(t0+(t1-t0)*(v+e),0,1); g=lambda A:np.stack([np.interp(t,tt,A[:,k]) for k in range(3)],-1); r=np.interp(t,tt,R)*(sink+.10*np.sin(v*pi)+flare*v**2.2)*(1+keel*np.exp(-(a/.30)**2)); P=g(Q)+(g(U)*np.cos(a)[...,None]+g(W)*np.sin(a)[...,None])*r[...,None]
    return b.sheet(part,P,th*(1-.7*np.abs(a/half)**4)*(1-.6*v**4),w,dens,np.stack(np.broadcast_arrays(np.abs(a)/half,v),-1))
def mirror_bones(b):
    for p in b.bones[:]:
        if '_R' in p[0]: b.bone(b.other(p[0]),p[1]*[-1,1,1],p[2]*[-1,1,1],b.other(p[3]) if p[3] else None)
def veil(b,part,root,out,L,th,name,parent,rows=20,cols=26,wave=.06,ripple=2.5,nb=3,phase=0.,sweep=(0,0,0),dens=1.,edge=.05,st=None):
    """a thin membrane: root curve (points), direction out at each root point, length(u). Its own chain of bones runs out from the middle"""
    R=path(root,cols); O=unit(path(out,cols)); u=np.linspace(0,1,cols)[None]; v=np.linspace(0,1,rows)[:,None]; l=np.vectorize(L)(u); N=unit(np.cross(np.gradient(R,axis=0),O)); e=1+edge*np.sin(u*37+phase)*v**4+edge*.6*np.sin(u*83+phase)*v**6; P=R[None]+O[None]*(l*v*e)[...,None]+np.array(sweep)*(l*v**1.8)[...,None]+N[None]*(wave*l*v**1.2*np.sin(u*ripple*2*pi+phase+v*2.2))[...,None]
    m=cols//2; C=[P[int(round(k*(rows-1)/nb)),m] for k in range(nb+1)]; b.chain(name,C,parent); al=b.along(name)
    def w(x):
        o=al(x); r=np.min(np.linalg.norm(x[:,None]-R[None,::2],axis=2),axis=1); k=ss(.02,.35,r/max(float(l.max()),1e-6)); o={a:c*k for a,c in o.items()}; o[parent]=o.get(parent,0)+(1-k); return o
    s_,t_=np.broadcast_arrays(u,v); return b.sheet(part,P,th*(1-.85*v)*np.ones_like(u),w,dens,np.stack([s_,t_],-1))
def veilpaint(T,base,ray,edge_,n=18,f=1.,seed=0,fork=True,iri=0.):
    """membrane with rays that fork, fine cross threads and a pale rim. returns colour, height, roughness, translucency"""
    P=T.p*f; s,t=T.s,T.t; med=fbm(P,5.,seed+1); fine=fbm(P,30.,seed+2,3); q=s*n+med*.35; r1=np.abs(((q+.5)%1)-.5)*2; r2=np.abs(((q*2+.5)%1)-.5)*2; r4=np.abs(((q*4+.5)%1)-.5)*2; k=np.exp(-(r1/.12)**2)
    if fork: k=np.maximum(k,np.maximum(np.exp(-(r2/.14)**2)*ss(.3,.5,t),np.exp(-(r4/.18)**2)*ss(.6,.8,t)*.8))
    k=k*ss(1.02,.75,t); x=np.exp(-(((t*34+med*2)%1-.5)/.10)**2)*.25; c=np.broadcast_to(hx(base),(len(P),3)).copy(); c=lay(c,ray,k*.85); c=lay(c,ray,x*.3); c=lay(c,edge_,ss(.90,1.,t)*.7+.25*ss(.3,.8,fine)); 
    if iri: hue=t*1.8+s*1.1+med*.8; c=c+np.stack([.5+.5*np.cos(6.28*(hue+o)) for o in(0.,.33,.67)],1)*(iri*(.35+.65*k))[:,None]
    return c,(.0035*k+.0008*x+.0006*fine)/f,.22+.1*(1-k),np.clip(ss(.0,.2,t)*(1-.62*k)*.96+.04,0,1)
def irid(T,hue,pal):
    """a colour that runs through a palette, hue 0..1"""
    q=np.clip(hue*(len(pal)-1.0001),0,len(pal)-1.0002); i=np.floor(q).astype(int); A=np.array([hx(p) for p in pal],F); return (A[i]*(1-(q-i))[:,None]+A[i+1]*(q-i)[:,None]).astype(F)
def drape(b,part,name,parent,z0,z1,r0,r1,ng=8,nb=5,pleats=13,deep=.20,seed=0,th=.010,rows=40,cols=193,cy=0.,sq=(1,1),fall=1.6,dens=1.,gap=0.,hem=.05,rot=0.):
    """cloth that is skin: hangs all the way round from a ring at z0 down to z1, in folds that deepen on the way. ng columns of bones by nb"""
    A=np.linspace(gap,2*pi-gap,cols)[None]+rot; v=np.linspace(0,1,rows)[:,None]; Ph=pleats*A+.9*np.sin(A*3+seed)+.5*np.sin(A*5+seed*2); r=r0+(r1-r0)*v**fall; fd=deep*ss(0,.55,v)*(.75+.25*np.sin(A*2+seed)); r=r*(1+fd*np.cos(Ph)+.25*fd*np.cos(Ph*2.03+v*3+seed)); A_=A+.035*np.sin(Ph*.5+v*4+seed)*v; z=z0+(z1-z0)*v+hem*np.sin(Ph*.5+seed)*v**4+hem*.8*np.sin(A*17+seed)*v**6+hem*1.3*np.sin(A*2.0+seed*3)*v**3
    P=np.stack([r*np.cos(A_)*sq[0],cy+r*np.sin(A_)*sq[1],z],-1); G=[2*pi*(g+.5)/ng for g in range(ng)]
    ok=lambda a:abs((a-rot-pi+3*pi)%(2*pi)-pi)<pi-gap+2.05*pi/ng
    G=[(g,a) for g,a in enumerate(G) if gap==0 or ok(a)]; used=[g for g,_ in G]
    for g,a in G:
        C=[np.array([(r0+(r1-r0)*(k/nb)**fall)*math.cos(a)*sq[0],cy+(r0+(r1-r0)*(k/nb)**fall)*math.sin(a)*sq[1],z0+(z1-z0)*k/nb]) for k in range(nb+1)]; b.chain(f'{name}{g}',C,parent)
    def w(x):
        a=(np.arctan2((x[:,1]-cy)/sq[1],x[:,0]/sq[0])/(2*pi)*ng-.5)%ng; i=np.floor(a).astype(int); f=a-i; f=f*f*(3-2*f); q=np.clip((x[:,2]-z0)/(z1-z0),0,.9999)*nb; k=np.floor(q).astype(int); h=q-k; o={}; top=ss(.02,.35,q)
        for g in used:
            c=(i==g)*(1-f)+(((i+1)%ng)==g)*f
            for j in range(nb):
                e=(k==j)*(1-.5*ss(.5,1,h)*(j<nb-1)-.5*ss(.5,0,h)*(j>0))+(k==j-1)*.5*ss(.5,1,h)+(k==j+1)*.5*ss(.5,0,h)
                if (c*e).any(): o[f'{name}{g}_{j:02d}']=c*e*top
        o[parent]=1-top; return o
    return b.sheet(part,P,th*(1-.6*v)*np.ones_like(A),w,dens,np.stack(np.broadcast_arrays(A/(2*pi),v),-1))
def loft(b,part,S,w=None,dens=1.,st=None,cap=True):
    """a skin over a row of closed cross-sections S[n,k,3]"""
    n,k=S.shape[:2]; q=np.arange(n*k).reshape(n,k); q2=np.roll(q,-1,1); f=np.concatenate([np.stack([q[:-1],q2[:-1],q2[1:]],-1).reshape(-1,3),np.stack([q[:-1],q2[1:],q[1:]],-1).reshape(-1,3)]); v=S.reshape(-1,3); x,y=np.meshgrid(np.arange(k)/k,np.linspace(0,1,n)); sv=np.stack([y,x],-1).reshape(-1,2) if st is None else st
    if cap: v=np.vstack([v,S[0].mean(0),S[-1].mean(0)]); c0,c1=n*k,n*k+1; f=np.vstack([f,np.stack([np.full(k,c0),q2[0],q[0]],1),np.stack([np.full(k,c1),q[-1],q2[-1]],1)]); sv=np.vstack([sv,sv[:k].mean(0),sv[(n-1)*k:].mean(0)])
    vol=np.einsum('ij,ij->i',v[f[:,0]],np.cross(v[f[:,1]],v[f[:,2]])).sum(); f=f[:,::-1] if vol<0 else f; return b.add(part,v,f,None,sv,w,dens)
