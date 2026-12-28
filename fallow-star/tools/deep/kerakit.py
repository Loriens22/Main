"""Kerathids, the animals of Vespera. Bodies like skittles: a wide belly, a narrow neck, a round head, grown in one piece as living stone. The shell has growth rings, seams between its panels, a net of fine cracks with a little heat behind some of them,
and bands of crimson that run up it like flame. Out of sockets in the shell come limbs of twisted dark cords. The head is two halves that can part; behind them stand thin leaves that glow. Nothing in here is flesh, nothing bleeds."""
from liftkit import *
from sculpt import project
def turned(x,y,z,c,rx=0.,ry=0.,rz=0.):
    """a place in the axes of something that sits at c and is turned"""
    x,y,z=x-c[0],y-c[1],z-c[2]
    if rz: a,b=math.cos(rz),math.sin(rz); x,y=x*a+y*b,-x*b+y*a
    if rx: a,b=math.cos(rx),math.sin(rx); y,z=y*a+z*b,-y*b+z*a
    if ry: a,b=math.cos(ry),math.sin(ry); x,z=x*a-z*b,x*b+z*a
    return x,y,z
def egg(x,y,z,c,r,top=1.,rx=0.,ry=0.):
    """a pebble whose upper half is `top` times as high as the lower"""
    x,y,z=turned(x,y,z,c,rx,ry); return ell(x,y,np.where(z>0,z/top,z),(0,0,0),r)
def pits(f,L,k=.02):
    """hollows with a raised rim. L: place, radius, depth"""
    def g(x,y,z):
        d=f(x,y,z)
        for p,r,dp in L:
            q=np.sqrt((x-p[0])**2+(y-p[1])**2+(z-p[2])**2); d=smin(d,np.maximum(q-r*1.42,d-r*.20),k*1.5); d=smax(d,-(q-r),k*.6)
        return d
    return g
def on(f,p,n=None,off=0.): return project(f,np.array([p],float),off)[0]
def burl(b,part,c,r,w,ax,seed=0,dens=1.,k=16,n=11):
    """a lump where two lengths meet, never round"""
    o=b.ball(part,c,r,k,n,w,dens,ax=ax); q=o['v']-c; g=1+.30*noise(*o['v'].T.astype(F),11.,abs(seed)%19+3)+.16*noise(*o['v'].T.astype(F),27.,abs(seed)%17+4); q=q*g[:,None]+ax*(q@ax)[:,None]*.35; o['v']=c+q; o['n']=vnormals(o['v'],o['f']); return o
def cords(b,part,name,K,r,parent,strands=4,twist=1.6,rows=44,k=7,dens=1.,knot='knot',cuff=None,seed=0,joints=(),knots=True):
    """a limb of twisted cords along bones K. r: (at the root, at the end). Thick where a cord bunches, thin at the joints; a sleeve of shell can sit on it"""
    rg=np.random.default_rng(abs(seed)); b.chain(name,K,parent); C=np.array(K,float); n=len(C)-1; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; l/=l[-1]
    # rounded at the joints, straight between them
    t=np.linspace(0,1,rows); Q=np.stack([np.interp(t,l,C[:,i]) for i in range(3)],1); [Q.__setitem__(slice(1,-1),Q[1:-1]*.5+.25*(Q[:-2]+Q[2:])) for _ in range(2)]; T=unit(np.gradient(Q,axis=0)); u=unit(np.cross(T[0],[.3,.2,1.])); U=[]
    for i in range(rows): u=unit(u-T[i]*u.dot(T[i])); U.append(u)
    U=np.array(U); W=np.cross(T,U); R=r[0]+(r[1]-r[0])*t**.8; nd=np.min(np.abs(t[:,None]-l[None]),1); j=np.exp(-(nd/.045)**2); seg=np.interp(t,l,np.arange(n+1))%1; bul=1+.30*np.sin(np.clip(seg*1.35,0,1)*pi)-.10*j; al=b.along(name)
    for s in range(strands):
        a=s/strands*2*pi+twist*2*pi*t+.5*np.sin(t*9+s*2.1); o=R*bul*.52*(1+.10*np.sin(t*23+s*1.7)); q=Q+U*(np.cos(a)*o)[:,None]+W*(np.sin(a)*o)[:,None]; rr=R*bul*(.62+.10*np.sin(t*31+s*2.4+rg.uniform(0,6))); b.tube(part,q,rr,k,al,dens,flat=rr*.86,up=(.2,.3,1))
    for i in range(1,n) if knots else (): # a burl where two lengths meet, never round
        burl(b,knot,C[i],np.interp(l[i],t,R)*1.34,al,unit(C[i+1]-C[i-1]),seed+i,dens)
    for i,(t0,t1,rk) in enumerate(cuff or ()): # sleeves of shell, open behind
        m=12; tt=np.linspace(t0,t1,m); cc=np.stack([np.interp(tt,t,Q[:,q]) for q in range(3)],1); ax_=unit(np.stack([np.interp(tt,t,T[:,q]) for q in range(3)],1)); uu=unit(np.cross(ax_,np.cross([0,0,1.],ax_)+1e-6)); vv=np.cross(ax_,uu); vs=np.linspace(0,1,m)[:,None]; an=np.linspace(-1,1,21)[None]*(1.95-.75*vs**1.4+.25*np.sin(vs*5+seed)); rag=.16*np.sin(an*3.1+seed*1.3)+.10*np.sin(an*7.7+seed)+.07*np.sin(an*15.+2*seed); tt2=np.clip(tt[:,None]+(t1-t0)*rag*(vs**2-(1-vs)**3*.8),0,1); cc=np.stack([np.interp(tt2,t,Q[:,q]) for q in range(3)],-1); RR=np.interp(tt,t,R)[:,None]*rk*(.98+.46*vs-.34*vs**3)*(1+.05*np.sin(an*5+seed)+.03*np.sin(an*11+vs*9)); up_=np.where(uu[:,2:3]<0,-1,1)*uu; P=cc+up_[:,None]*(np.cos(an)*RR)[...,None]+vv[:,None]*(np.sin(an)*RR)[...,None]; b.sheet('cuff',P,.020*np.ones((m,21))*(1-.7*np.abs(an)/2.3)*(1-.5*vs),al,dens,np.stack(np.broadcast_arrays(np.abs(an)/2.3,vs),-1))
    return Q,R
def foot(b,c,out,w,n=3,L=.24,r=.030,dens=.9,heel=True):
    """spread toes of stone that take the weight, flat below"""
    c=np.array(c,float); out=unit(np.array([out[0],out[1],0.])); s=np.array([-out[1],out[0],0.])
    for i in range(n+(1 if heel else 0)):
        a=(i/(n-1)-.5)*1.75 if i<n else pi; D=out*math.cos(a)+s*math.sin(a); l=L*(1 if i<n else .55); t=np.linspace(0,1,9); Q=c+D*(l*t)[:,None]+np.array([0,0,1.])*(.055*np.sin(np.clip(t*1.08,0,1)*pi)**.8+.030*(1-t)+.004-.0*t)[:,None]; b.tube('toe',Q,r*(1-.78*t**1.5)*(1+.10*np.sin(t*21)),7,w,dens,flat=r*.8*(1-.74*t**1.5),up=(0,0,1))
def leaves(b,part,c,h,w_,n,wt,seed=0,rx=0.,deep=.20,dens=.8,wave=.012):
    """thin upright leaves one behind the other inside a head"""
    rg=np.random.default_rng(abs(seed)); v=np.linspace(-1,1,13)[:,None]; u=np.linspace(0,1,7)[None]
    for i in range(n):
        x0=((i+.5)/n-.5)*2*w_; hh=h*math.sqrt(max(.08,1-(x0/(w_*1.12))**2)); y=(deep*(u-.62))*np.sqrt(np.clip(1-v*v*.94,0,1)); z=v*hh; ph=rg.uniform(0,6); x=x0+wave*np.sin(v*5+ph)*u+.004*np.sin(v*17+ph); a,s=math.cos(rx),math.sin(rx); P=np.stack(np.broadcast_arrays(x+0*y,y*a-z*s,y*s+z*a),-1)+np.array(c); b.sheet(part,P,.0045*(1-.55*u)*np.ones_like(v),wt,dens,np.stack(np.broadcast_arrays(u,(v+1)/2),-1))
def bandk(T,z0,wid,tilt=(0,0),seed=0,flame=.10,f=1.):
    """a band of crimson: sharp below, torn into tongues above. 0..1"""
    P=T.p; q=P[:,2]-z0-P[:,0]*tilt[0]-P[:,1]*tilt[1]; an=np.arctan2(P[:,1],P[:,0]); r=np.hypot(P[:,0],P[:,1]); tg=noise(np.cos(an)*3.1*f,np.sin(an)*3.1*f,0*an,2.2,seed+3)*.6+noise(np.cos(an)*9*f,np.sin(an)*9*f,P[:,2]*1.3,1.5,seed+5)*.55; lo=.018*fbm(P,9,seed+1); w2=wid*(1+.45*noise(np.cos(an),np.sin(an),0*an,1.3,seed+9))+flame*np.clip(tg+.15,0,1); return ss(-.006,.006,q-lo)*ss(.010,-.010,q-w2-lo)*(.80+.35*fbm(P*np.array([1,1,.25],F),30,seed+7))
def shell(T,seed=0,f=1.,bands=(),seams=(),heat=.35,dust=.5,z=(0.,3.),warm=0.,rings=None):
    """ivory stone that grew: colour, height, roughness, light of its own, how much light passes. f: size of the pattern; rings: value that counts the growth lines; seams: distance fields of the borders between panels"""
    P=T.p*f; one=(len(P),3); big=fbm(P,1.7,seed+1); med=fbm(P,6.,seed+2); fine=fbm(P,24.,seed+3,4); mic=fbm(P,75.,seed+4,2); wp=P+np.stack([fbm(P,5.,seed+30),fbm(P,5.,seed+31),fbm(P,5.,seed+32)],1)*.055
    a1,a2,ai=cell(wp,3.0,seed+5,1.); b1,b2,bi=cell(wp,10.5,seed+6,.95); c1,c2,ci=cell(P,30,seed+7,.9); g1=a2-a1; g2=b2-b1; aged=ss(-.25,.45,big+.35*med); wd=.55+.7*fbm(P,3.,seed+8); on_=ss(-.30,.10,fbm(P,4.2,seed+40)+.25*(ai-.5)); cr=ss(.046*(.35+wd),.006,g1)*(.12+.88*on_); cr2=ss(.060,.010,g2)*ss(.30,.75,aged)*ss(.10,.34,g1+.12); hair=ss(.05,.0,c2-c1)*ss(.45,.95,aged+.35*fine)*.5
    rg_=T.p[:,2] if rings is None else rings; ln=rg_*f*17+med*.55+big*.9; gr=np.abs(np.sin(ln*pi)); gr2=np.abs(np.sin(ln*pi*4.3+fine))
    c=mix(np.broadcast_to(hx('d9cdb4'),one),hx('a89c86'),ss(.1,-.55,big+.4*med)); c=lay(c,'efe6d2',ss(.15,.75,med+.5*fine)*.55); c=lay(c,'8d806b',(1-gr)**5*.45); c=lay(c,'b9a78a',ss(.4,.9,ai)*.30); c=lay(c,'c8b79a',(1-gr2)**4*.20)
    if warm: c=lay(c,'c98f6a',warm*ss(-.2,.6,big))
    for i,q in enumerate(seams): s_=np.exp(-(q/.011)**2); ha=np.exp(-(q/.040)**2); c=lay(c,'8a3a2e',ha*.35); c=lay(c,'3a1714',s_*.9); med=med
    B=np.zeros(len(P),F)
    for q in bands: B=np.maximum(B,q)
    c=lay(c,'8e1420',np.clip(B,0,1)*.92); c=lay(c,'c02a2c',np.clip(B,0,1)*ss(.1,.7,fine+.3*med)*.45); c=lay(c,'4d0b13',np.clip(B,0,1)*ss(.0,-.6,med)*.5)
    # chips: the outer coat has come off and shows what lies under it
    chip=ss(.50,.42,b1)*(bi>.90)*ss(.2,.6,aged)+ss(.36,.30,a1)*(ai>.93)*ss(.15,.5,aged); chip=np.clip(chip,0,1); c=lay(c,'6d4436',chip*.85); c=lay(c,'2c1512',np.maximum(cr,cr2*.8)*.88); c=lay(c,'5b4636',hair*.8)
    lowz=ss(z[0]+.9*(z[1]-z[0]),z[0],T.p[:,2]); up=ss(.1,.8,T.n[:,2]); c=lay(c,'8d5138',np.clip(dust*(lowz*.55+up*.35)*(.55+.8*med+.4*fine),0,1)); c=lay(c,'3f2620',ss(.35,.05,(T.p[:,2]-z[0])/(z[1]-z[0]))*dust*.5*(.6+.5*fine))
    hot=np.clip(np.maximum(cr*(ai>1-.45*heat),cr2*(bi>1-.28*heat)*.8)*ss(.0,.5,med+.35+.5*heat)*heat*1.8,0,1); c=lay(c,'ff7a26',hot*.95); c=lay(c,'d9551f',np.clip(heat*1.3*ss(.16,.0,g1)*(ai>1-.45*heat),0,1)*.35)
    h=(-.0085*cr-.0050*cr2-.0018*hair-.0042*chip-.0022*(1-gr)**3-.0008*(1-gr2)**3+.0034*ss(.0,.10,g1)+.0012*fine+.0004*mic+.0030*med)/f; [h.__iadd__(-.008*np.exp(-(q/.010)**2)+.005*np.exp(-((np.abs(q)-.030)/.012)**2)) for q in seams]
    ro=.30+.10*med+.20*chip+.22*np.maximum(cr,cr2)+.28*dust*lowz+.10*(1-gr)**3-.06*np.clip(B,0,1)+.05*fine; em=hot*.9+.06*heat*ss(.10,.0,g1)*(ai>1-.45*heat); tr=.10+.10*(1-chip); return c,h,np.clip(ro,.14,.95),np.clip(em,0,1),tr
def cordpaint(T,seed=0,f=1.,base='3a1216',dark='15070a',light='7a2c2a'):
    """dark cords: fibres along them, knots, a sheen as of something oiled"""
    P=T.p*f; one=(len(P),3); s,t=T.s,T.t; med=fbm(P,9,seed+1); fine=fbm(P,34,seed+2,4); fib=np.abs(np.sin((t*5+.35*med+s*2.)*pi*2)); k1,k2,ki=cell(P,22,seed+3,.95); wr=ridged(P,16,seed+4,4); c=mix(np.broadcast_to(hx(base),one),hx(dark),ss(.2,-.6,med)); c=lay(c,light,ss(.55,.95,wr)*.45); c=lay(c,dark,(1-fib)**3*.7); c=lay(c,'a24a3a',ss(.30,.05,k1)*(ki>.72)*.5); c=lay(c,dark,ss(.12,.0,k2-k1)*.35)
    h=(.0052*wr+.0035*fib+.0030*ss(.42,.05,k1)*(ki>.5)+.0010*fine-.0024*ss(.10,.0,k2-k1))/f; ro=np.clip(.40-.16*wr+.10*fine,.12,.9); return c,h,ro,0*h,.12+0*h
def put5(T,names,A,B):
    m=np.zeros(len(T.x),bool)
    for n in names.split(): m|=T.is_(n)
    for a,b_ in zip(A,B): a[m]=b_[m]
    return A
def lens(T,A,part='eye',col='ffa326',seed=0):
    """a lens in a hollow: dark rim, amber body, a small bright core that lies off the middle"""
    m=T.is_(part); r=T.s; an=T.t*2*pi; ray=.5+.5*np.sin(an*23+np.sin(an*7)*2); c=np.broadcast_to(hx('120604'),(len(r),3)).copy(); c=lay(c,'7a2c08',ss(.44,.30,r)); c=lay(c,col,ss(.36,.16,r)*(.55+.45*ray)); c=lay(c,'fff0b8',ss(.13,.05,r)); em=ss(.40,.24,r)*(.30+.25*ray)+.8*ss(.13,.05,r); B=(c,0*r,.06+0*r,np.clip(em,0,1),.5+0*r)
    for a,q in zip(A,B): a[m]=q[m]
    return A
def leafpaint(T,A,part='leaf'):
    m=T.is_(part); s,t=T.s,T.t; q=ss(.0,1.,s); vein=np.abs(np.sin((t*13+.6*s)*pi)); c=mix(np.broadcast_to(hx('ff8a2e'),(len(s),3)),hx('6a1408'),q); c=lay(c,'ffd98a',(1-vein)**3*(1-q)*.8); em=(.95-.62*q)*(.55+.45*(1-vein)**2); B=(c,.0006*vein,.35+0*s,np.clip(em,0,1),.95+0*s)
    for a,b_ in zip(A,B): a[m]=b_[m]
    return A
OPEN=.42 if 'open' in sys.argv else 0.
def halves(b,f,seam,box,h,tris,lids=('lid_R','lid_L'),part='head',gap=.006,wall=.035,back=-.02,st=None,dens=1.2,keep=1):
    """a hollow head in two halves that meet along x=seam(y,z)"""
    lo,hi=box
    for s,n in((1,lids[0]),(-1,lids[1])):
        def g(x,y,z,s=s): d=f(x,y,z); e=s*(x-seam(y,z)); return np.maximum(smax(d,-(d+wall),.012),gap*np.clip((y-back)/.1,0,1)-e)
        a,c=list(lo),list(hi); m=.10
        if s>0: a[0]=max(lo[0],-m)
        else: c[0]=min(hi[0],m)
        o=b.sculpt(part,g,a,c,h,tris,False,w=n,dens=dens,keep=keep,st=st)
        if OPEN: hinge(b,o,n,s)
def hinge(b,o,n,s): # for a look at the open head only
    A=next(q[1] for q in b.bones if q[0]==n); c,k=math.cos(-s*OPEN),math.sin(-s*OPEN); R=np.array([[c,-k,0],[k,c,0],[0,0,1.]]); o['v']=(o['v']-A)@R.T+A; o['n']=o['n']@R.T
def zig(z,n=15.,k=0.): t=(z*n+k)%1; return np.minimum(t/.62,(1-t)/.38)*2-1
def girth(f,a,z,c=(0,0),R=1.8):
    """how far from the upright through c the skin of f lies, in direction a (0 = ahead, turning to the right), at height z"""
    if np.ndim(a)==0 and np.ndim(z)==0: return float(girth(f,np.array([a]),np.array([z]),c,R)[0])
    a,z=np.broadcast_arrays(np.asarray(a,float),np.asarray(z,float)); cx,cy=(c(z) if callable(c) else c); lo=np.zeros(a.shape); hi=np.full(a.shape,R)
    for _ in range(24): m=(lo+hi)/2; q=f((cx+np.sin(a)*m).astype(F),(cy+np.cos(a)*m).astype(F),z.astype(F))<0; lo=np.where(q,m,lo); hi=np.where(q,hi,m)
    return (lo+hi)/2
def scale_(b,part,f,a0,z0,da,L,w,lift=.012,rise=.05,th=.022,seed=0,c=(0,0),rows=11,cols=13,front=.86,point=1.7,rag=.05,dens=1.,keel=.02,curl=0.):
    """one plate that lies on the shell and hangs from its upper edge; ragged below"""
    v=np.linspace(0,1,rows)[:,None]; u=np.linspace(-1,1,cols)[None]; U,Vv=np.broadcast_arrays(u,v); wv=np.where(Vv<.42,front+(1-front)*np.sin(np.clip(Vv/.42,0,1)*pi/2),np.clip(1-((Vv-.42)/.58)**point*.93,0,1)); j=1+rag*(np.sin(Vv*13+seed)*.7+np.sin(Vv*31+seed*2)*.4)*(np.abs(U)>.8); a=a0+da*U*wv*j; z=z0-L*Vv*(1+rag*1.4*np.sin(U*7+seed)*Vv+rag*np.sin(U*19+seed*3)*Vv); r=girth(f,a,z,c)
    # over a waist or the lower edge a plate goes straight on
    r=np.maximum(r,np.maximum.accumulate(r*.0+r[:1]*np.array(1.-0*v),0)*(1-.55*Vv)) if curl<0 else r
    k=np.clip(1-np.abs(U),0,1); o=r+lift+rise*Vv**1.5+keel*k**1.3*(.3+.7*Vv)+curl*Vv**4; cx,cy=(c(z) if callable(c) else c); P=np.stack([cx+np.sin(a)*o,cy+np.cos(a)*o,z],-1); return b.sheet(part,P,th*(1-.75*np.abs(U)**3)*(1-.65*Vv**4),w,dens,np.stack([np.abs(U),Vv],-1))
def around(b,part,f,z0,n,L,w,seed=0,over=1.35,off=0.,skip=(),**k):
    rg=np.random.default_rng(abs(seed)+5)
    for i in range(n):
        if i in skip: continue
        scale_(b,part,f,(i+off)/n*2*pi+rg.normal()*.05,z0+rg.normal()*.02*L,pi/n*over*(1+.08*rg.normal()),L*(1+.10*rg.normal()),w,seed=seed*3+i,**k)
