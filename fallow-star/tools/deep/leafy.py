"""Flesh of plants for the animals of the Understorey: petals, leaves with veins, bark, moss, and how they are painted"""
from limbs import *
A=lambda *p:np.array(p,float)
def petal(b,part,root,out,up,L,W,curl=.5,cup=.25,w=None,name=None,parent='root',nb=4,rows=22,cols=17,shape=None,wav=.03,wn=5,dens=1.,th=.02,tw=0.,ph=0.,fold=0.,soft=None):
    """a petal: root point, direction out, the side that looks up. curl bends it back along its length (radians), cup hollows it across. st: s 0..1 across (.5 the rib), t along. With a name it gets its own chain along the rib"""
    R,O,U=A(*root),unit(A(*out)),A(*up); U=unit(U-O*O.dot(U)); S=np.cross(O,U); v=np.linspace(0,1,rows); u=np.linspace(-1,1,cols); shape=shape or(lambda v:np.sin(np.clip(v*.93+.07,0,1)**.75*pi)**.8)
    ang=curl*v; dv=np.gradient(v); cx=np.concatenate([[0],np.cumsum(np.cos((ang[1:]+ang[:-1])/2)*np.diff(v))]); cz=np.concatenate([[0],np.cumsum(np.sin((ang[1:]+ang[:-1])/2)*np.diff(v))]); mid=R+O*(cx*L)[:,None]-U*(cz*L)[:,None]; N=U*np.cos(ang)[:,None]+O*np.sin(ang)[:,None]; wv=np.maximum(shape(v),.015)*W
    a=tw*v; Sx=S*np.cos(a)[:,None]+N*np.sin(a)[:,None]; Nx=N*np.cos(a)[:,None]-S*np.sin(a)[:,None]; uu=u[None]; e=1+wav*.6*np.sin(uu*0+v[:,None]*wn*2*pi+ph); lift=cup*np.abs(uu)**2*wv[:,None]+wav*L*np.abs(uu)**2*np.sin(v[:,None]*wn*2*pi+ph+uu*1.2)+fold*np.abs(uu)*wv[:,None]
    P=mid[:,None]+Sx[:,None]*(uu*wv[:,None]*e*np.cos(np.clip(cup*np.abs(uu)*.5,0,1.2)))[...,None]+Nx[:,None]*lift[...,None]; s_,t_=np.broadcast_arrays((u[None]+1)/2,v[:,None])
    if name:
        C=[A(*[np.interp(k/nb,v,mid[:,i]) for i in range(3)]) for k in range(nb+1)]; b.chain(name,C,parent); w=b.along(name)
    b.sheet(part,P,th*(1-.72*v[:,None]**1.5)*(1-.55*np.abs(uu)**3),w,dens,np.stack([s_,t_],-1)); return P
def veins(T,n=8,ang=.55,wd=.05,fine=6):
    """rib, side ribs and a net between them, for s across and t along; 1 on the vein"""
    a=np.abs(T.s-.5)*2; q=(T.t-a*ang*.45)*n; r=np.abs((q%1)-.5)*2; side=np.exp(-((1-r)/(wd*2.6))**2)*ss(1.,.7,a); rib=np.exp(-(a/(wd*1.3*(1.15-.75*T.t)))**2); q2=(T.t+a*ang*.4)*n*fine; r2=np.abs((q2%1)-.5)*2; r3=np.abs(((a*9+T.t*3)%1)-.5)*2; net=np.maximum(np.exp(-((1-r2)/.16)**2),np.exp(-((1-r3)/.16)**2))*.35; return np.clip(np.maximum(rib,np.maximum(side*.8,net)),0,1),rib,side
def leafpaint(T,base,dark,vein,edge=None,n=8,f=1.,seed=0,blot=None,em=0.,wd=.05,ang=.55):
    P=T.p*f; med=fbm(P,3.,seed+1); fin=fbm(P,17.,seed+3,4); v,rib,side=veins(T,n,ang,wd); c=mix(np.broadcast_to(hx(dark),(len(P),3)),hx(base),np.clip(.55+.8*med+.3*fin,0,1)); c=lay(c,vein,v*.8); 
    if blot: c=lay(c,blot,ss(.28,.42,fbm(P,2.1,seed+9)+.25*fin)*.8)
    if edge: c=lay(c,edge,ss(.86,1.,np.abs(T.s-.5)*2)*.8+ss(.93,1.,T.t)*.6)
    c=c*(.90+.18*fin)[:,None]; h=(.0042*(np.maximum(rib,side*.7))-.0016*v+.0012*fin)/f; return c,h,.50-.14*v+.08*fin,em*np.maximum(rib,side),np.clip(.78-.5*np.maximum(rib,side),0,1)
def petalpaint(T,root,mid_,tip,vein=None,n=26,f=1.,seed=0,em=0.,spots=None,edge=None,k=1.):
    P=T.p*f; med=fbm(P,2.4,seed+1); fin=fbm(P,19.,seed+3,3); t=np.clip(T.t+.07*med,0,1); c=mix(np.broadcast_to(hx(root),(len(P),3)),hx(mid_),ss(0,.5,t)); c=mix(c,hx(tip),ss(.45,1.,t)); a=np.abs(T.s-.5)*2; q=((T.s-.5)*(1+.35*T.t)*n+.35*med); r=1-np.abs((q%1)-.5)*2; ln=np.exp(-(r/.20)**2)*ss(.02,.12,T.t)*ss(1.,.8,T.t); rib=np.exp(-(a/.05)**2)
    if vein: c=lay(c,vein,(ln*.42+rib*.4)*k)
    if spots: d1,_,ci=cell(P,9,seed+5); c=lay(c,spots,ss(.40,.26,d1+.25*T.t)*ss(.75,.35,T.t)*(ci>.25)*.9)
    if edge: c=lay(c,edge,ss(.82,1.,a)*.7+ss(.9,1.,T.t)*.6)
    c=c*(.93+.12*fin)[:,None]; h=(.0022*ln+.0045*rib+.0010*fin)/f; return c,h,.44+.10*fin-.08*ln,em*(ln*.5+rib+.15*ss(.4,1,T.t)),np.clip(.92-.35*ln-.3*rib,0,1)
def barkpaint(T,base='6a4a34',dark='2e2018',light='b08a62',moss=None,lichen=None,f=1.,seed=0,al=(1,1,.35),em=0.,emc='ffb050',deep=1.):
    P=T.p*f; Q=P*A(*al).astype(F); big=fbm(P,1.6,seed+1); med=fbm(P,6.,seed+3); rd=ridged(Q+med[:,None]*.06,7.,seed+5,4); r2=ridged(Q+big[:,None]*.05,19.,seed+7,3); fin=fbm(P,34.,seed+9,3); cr=ss(.30,.10,rd); c=mix(np.broadcast_to(hx(dark),(len(P),3)),hx(base),ss(.15,.62,rd)); c=lay(c,light,ss(.66,.95,rd)*.6+.25*ss(.7,1.,r2)); c=lay(c,dark,ss(.3,.1,r2)*.45); c=c*(.88+.24*fin)[:,None]; h=deep*(.020*(rd-.5)+.006*(r2-.5)+.0025*fin)/f; ro=.78-.1*rd; up=ss(-.15,.45,T.n[:,2])
    if moss: k=np.clip(ss(-.10,.30,fbm(P,2.6,seed+11)+.3*fin)*up,0,1); c=lay(c,moss,k*.92); h=h+k*(.006*np.abs(fbm(P,52.,seed+12,2)))/f; ro=ro+.12*k
    if lichen: d1,_,ci=cell(P,8,seed+13); k=ss(.42,.24,d1+.2*fin)*(ci>.62); c=lay(c,lichen,k*.85); h=h+.003*k/f
    e=cr*em; 
    if em: c=lay(c,emc,np.clip(e*1.2,0,1))
    return c,h,ro,np.clip(e,0,1),.06+0*h
def stempaint(T,base,dark,light,f=1.,seed=0,n=11,em=0.,hair=0.):
    P=T.p*f; med=fbm(P,5.,seed+1); fin=fbm(P,28.,seed+3,3); r=1-np.abs(((T.t*n+.3*med)%1)-.5)*2; ln=np.exp(-(r/.22)**2); c=mix(np.broadcast_to(hx(dark),(len(P),3)),hx(base),np.clip(.6+.7*med,0,1)); c=lay(c,light,ln*.45+.2*ss(.2,.6,fin)); c=c*(.92+.16*fin)[:,None]; return c,(.0022*ln+.0010*fin)/f,.42+.1*fin,em*ln,.42+0*med
def tufts(b,part,pts,nor,L,r,w,rng,k=4,n=3,dens=.5,down=.0,spread=.5):
    for p,q in zip(pts,nor): d=unit(q+rng.normal(0,spread,3)); l=L*rng.uniform(.6,1.4); b.spike(part,p-d*l*.08,p+d*l+A(0,0,-down*l),r*rng.uniform(.7,1.3),A(0,0,-down*l*.35),k,n,w(p) if callable(w) else w,.7,dens)
def scatter(f,lo,hi,n,rng,keep=None,h=.01):
    """n points on the surface f=0 inside the box, with normals"""
    P=[];N=[]; lo,hi=A(*lo),A(*hi)
    for _ in range(60):
        x=rng.uniform(lo,hi,(n*3,3))
        for _ in range(9): g=np.stack([f(*(x+A(*e)*h).T)-f(*(x-A(*e)*h).T) for e in((1,0,0),(0,1,0),(0,0,1))],-1)/(2*h); d=f(*x.T); x=x-g*(d/np.maximum((g*g).sum(1),.05))[:,None]*.9
        ok=(np.abs(f(*x.T))<h)&(x>lo).all(1)&(x<hi).all(1); g=unit(g); 
        if keep is not None: ok&=keep(x,g)
        P.append(x[ok]); N.append(g[ok])
        if sum(map(len,P))>=n: break
    return np.concatenate(P)[:n],np.concatenate(N)[:n]
