"""The workbench for sound: how things that are struck, scraped, blown, burnt and rolled behave, worked out sample by sample. No recordings of anything."""
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve,lfilter,resample_poly
SR=44100; R=np.random.default_rng(1)
def seed(s): global R; R=np.random.default_rng(s)
def rnd(a=0.,b=1.,n=None): return R.uniform(a,b,n)
def pick(L): return L[int(R.integers(len(L)))]
def N(d): return max(1,int(round(d*SR)))
def T(d): return np.arange(N(d))/SR
def zeros(d): return np.zeros(N(d))
def white(d): return R.standard_normal(N(d))
def colored(d,slope=1.,lo=20.):
    """slope 1 pink, 2 brown; level 1 rms; seamless when repeated"""
    n=N(d); X=np.fft.rfft(R.standard_normal(n)); f=np.fft.rfftfreq(n,1/SR); g=np.where(f<lo,0,np.maximum(f,lo)**(-slope/2)); x=np.fft.irfft(X*g,n); return x/(x.std()+1e-12)
pink=lambda d:colored(d,1); brown=lambda d:colored(d,2)
def lp(x,f,o=2): return sosfilt(butter(o,min(f,SR*.49),'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,min(b,SR*.49)],'band',fs=SR,output='sos'),x)
def curve(f,pts): P=sorted(pts); return 10**(np.interp(np.log2(np.maximum(f,1)),[np.log2(p[0]) for p in P],[p[1] for p in P])/20)
def eq(x,pts):
    """any curve in dB over frequency, seamless for loops"""
    n=len(x); return np.fft.irfft(np.fft.rfft(x)*curve(np.fft.rfftfreq(n,1/SR),pts),n)
def tvf(x,G,w=1024):
    """a filter that changes with time: G(f[:,None],t[None,:]) gives the gain; wraps round, so loops stay seamless"""
    h=w//2; n=len(x); m=int(np.ceil(n/h)); pad=np.concatenate([x[-w:],x,x[:2*w]]) if n>2*w else np.concatenate([np.zeros(w),x,np.zeros(2*w)]); win=np.sin(np.pi*(np.arange(w)+.5)/w); k=(len(pad)-w)//h; idx=np.arange(w)[None]+h*np.arange(k)[:,None]; X=np.fft.rfft(pad[idx]*win,axis=1); f=np.fft.rfftfreq(w,1/SR); t=((h*np.arange(k)+h-w)/SR)%(n/SR) if n>2*w else np.clip((h*np.arange(k)+h-w)/SR,0,n/SR); Y=np.fft.irfft(X*G(f[None,:],t[:,None]),w,axis=1)*win; o=np.zeros(len(pad)); 
    for i in range(k): o[i*h:i*h+w]+=Y[i]
    return o[w:w+n]
def band(f,c,w):
    """a soft hump of w octaves round c"""
    return np.exp(-.5*(np.log2(np.maximum(f,8)/c)/(w*.5))**2)
def slow(d,f,k=1.,loop=True):
    """a wandering value, about -1..1, no faster than f"""
    n=N(d); m=max(4,int(np.ceil(d*f*2))); v=R.standard_normal(m); v=np.concatenate([v,v[:4]]) if loop else R.standard_normal(m+4); x=np.arange(n)/n*m; i=x.astype(int); u=x-i; a,b,c,e=(v[(i+j-1)%m] if loop else v[i+j] for j in range(4)); return k*.62*(b+.5*u*(c-a+u*(2*a-5*b+4*c-e+u*(3*(b-c)+e-a))))
def env(d,a,s=None,r=.0,p=1.):
    """rise a, fall in T60 s (or hold), let go over r"""
    t=T(d); e=np.minimum(1,t/max(a,1e-4))**p; 
    if s: e=e*np.exp(-6.9*np.maximum(0,t-a)/s)
    if r: e=e*np.clip((d-t)/r,0,1)**.7
    return e
def seg(d,*pts): return np.interp(T(d),[p[0] for p in pts],[p[1] for p in pts])
def sm(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def add(o,x,t=0.,g=1.):
    i=int(round(t*SR)); 
    if i<0: x=x[-i:]; i=0
    if i>=len(o): return o
    n=min(len(x),len(o)-i); o[i:i+n]+=g*x[:n]; return o
def wrap(o,x,t=0.,g=1.):
    """the same in a loop: what runs over the end comes in at the start"""
    i=int(round(t*SR))%len(o); idx=(i+np.arange(len(x)))%len(o); np.add.at(o,idx,g*x); return o
def drive(x,k=1.): return np.tanh(x*k)/np.tanh(k) if k>1e-3 else x
def norm(x): return x/(np.abs(x).max()+1e-12)
# ------------------------------------------------ struck things
def blow(w,rough=.0):
    """the contact itself: w seconds wide; hard on hard .00012, rubber on stone .002, a boot .005"""
    n=max(3,N(w)); e=np.sin(np.pi*(np.arange(n)+.5)/n)**1.6
    if rough: e=e*(1+rough*R.standard_normal(n))
    return e/np.abs(e).sum()
def ring(F,T6,A,d,ph=True):
    t=T(d); o=np.zeros(len(t))
    for f,q,a in zip(F,T6,A):
        if f<SR*.45 and a!=0: m=min(len(t),N(q*1.25)); o[:m]+=a*np.exp(-6.9*t[:m]/q)*np.sin(2*np.pi*f*t[:m]+(rnd(0,.6) if ph else 0))
    return o
def plate(f0,n,sp=.9,hi=9000.):
    """the notes of a sheet: close together, never in tune"""
    f=[]; r=rnd(.62,.88); k=1
    while len(f)<n*3 and k<24: f+=[f0*(i*i+(j*r)**2)/(1+r*r) for i in range(1,k+1) for j in (range(1,k+1) if i==k else [k])]; k+=1
    f=np.array(sorted(f)); f=f[f<hi]; f=f*(1+rnd(-.03,.03,len(f))); return f[np.sort(R.permutation(len(f))[:n])] if len(f)>n else f
def bar(f0,n=8): return f0*np.array([1,2.756,5.404,8.933,13.34,18.64,24.81,31.87])[:n]
def damp_(F,a,b): """T60 from loss: a at the bottom, b per kHz""" ; return 6.9/(a+b*np.asarray(F)/1000)
def strike(F,T6,d,w=.0004,tilt=-.5,rough=.3,g=None):
    """a body with notes F struck by a contact w seconds wide"""
    F=np.asarray(F); A=(F/F[0])**tilt*rnd(.35,1.,len(F)) if g is None else g; x=ring(F,T6,A,d); return fftconvolve(x,blow(w,rough))[:N(d)]
def chatter(o,mk,t,n,gap,fall=.62,g=1.):
    """things that touch do so several times"""
    for i in range(n): add(o,mk(),t,g*fall**i*rnd(.7,1.1)); t+=gap*rnd(.6,1.4)*(.82**i)
    return o
def thud(f,d,g=1.,drop=.72,w=.004):
    """something heavy: a low knock whose note sinks as it spreads, with no tone left to hear"""
    t=T(d*1.6); q=f*(drop+(1-drop)*np.exp(-t/(d*.18))); return g*np.sin(2*np.pi*np.cumsum(q)/SR)*np.exp(-6.9*t/d)*np.minimum(1,t/w)
def puff(d,lo,hi,a=.002,s=None,slope=1.): x=bp(colored(d,slope),lo,hi,1); return x/(x.std()+1e-9)*.28*env(d,a,s or d*.8,min(.01,d*.2))
def grains(o,n,mk,t0=0.,t1=None,amp=1.2,loop=False,dens=None):
    """many small events; sizes as in nature: few large, many small"""
    L=len(o)/SR; t1=L if t1 is None else t1; ts=rnd(t0,t1,n) if dens is None else t0+(t1-t0)*np.interp(rnd(0,1,n),np.linspace(0,1,len(dens)),dens)
    for t in ts: (wrap if loop else add)(o,mk(),t,min(6.,(1-rnd())**(-1/ (amp*2.2)))*.35)
    return o
def reson(x,L):
    """a hollow the sound has to pass: (Hz, width Hz, gain)"""
    o=np.zeros(len(x))
    for f,b,g in L: r=np.exp(-np.pi*b/SR); a=[1,-2*r*np.cos(2*np.pi*f/SR),r*r]; o+=g*lfilter([(1-r*r)*.5,0,-(1-r*r)*.5],a,x)
    return o
# ------------------------------------------------ air round it
def room(x,t60=.25,wet=.2,size=4.,bright=4500.,st=True,d=None):
    """first walls, then the rest; two ears"""
    n=N((d or len(x)/SR+t60*.9)); o=np.zeros((2,n)); o[:,:min(n,len(x))]=x[:min(n,len(x))]; m=N(t60)
    for k in range(2):
        ir=np.zeros(m); q=R.integers(int(size/343*SR*.35),max(int(size/343*SR*3.5),60),14); ir[np.minimum(q,m-1)]+=rnd(.2,.8,14)*pick([1,-1]); t=np.arange(m)/m; tail=R.standard_normal(m)*np.exp(-6.9*t)*np.minimum(1,t*m/SR/(size/343*2)); ir=lp(ir+tail*.22,bright,1); y=fftconvolve(x,ir)[:n]; o[k,:len(y)]+=wet*y
    return o if st else o.mean(0)
def wide(f,*a,**k):
    """two ears that hear the same weather, not the same noise; the deep part is common to both"""
    a1,a2=f(*a,**k),f(*a,**k); lo=lp(a1,160,1); return np.stack([lo+a1-lp(a1,160,1),lo+a2-lp(a2,160,1)])
def seam(x,c=.25):
    """makes a loop of anything: the end fades into the start"""
    m=N(c); u=np.linspace(0,1,m); a=np.sqrt(u); b=np.sqrt(1-u); y=x[...,:-m].copy(); y[...,:m]=x[...,:m]*a+x[...,-m:]*b; return y
# ------------------------------------------------ measuring
def kw(x):
    def sh(f0,G,Q): K=np.tan(np.pi*f0/SR); Vh=10**(G/20); Vb=Vh**.4996667741545416; a0=1+K/Q+K*K; return [(Vh+Vb*K/Q+K*K)/a0,2*(K*K-Vh)/a0,(Vh-Vb*K/Q+K*K)/a0],[1,2*(K*K-1)/a0,(1-K/Q+K*K)/a0]
    b,a=sh(1681.974450955533,3.999843853973347,.7071752369554196); x=lfilter(b,a,x,axis=-1); f0,Q=38.13547087602444,.5003270373238773; K=np.tan(np.pi*f0/SR); a0=1+K/Q+K*K; return lfilter([1,-2,1],[1,2*(K*K-1)/a0,(1-K/Q+K*K)/a0],x,axis=-1)
def loud(x,w=.4):
    """LUFS of the loudest w seconds, as two loudspeakers play it"""
    x=np.atleast_2d(x); x=np.vstack([x,x]) if len(x)==1 else x; e=(kw(x)**2).sum(0); n=min(N(w),len(e)); c=np.concatenate([[0],np.cumsum(e)]); return -.691+10*np.log10(max(1e-12,(c[n:]-c[:-n]).max()/n))
