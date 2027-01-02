"""The city of Aurelia: people who talk at tables and walk past, machines that clean and fly, the air of a street without weather. Nobody was recorded: every voice here is a pair of folds that opens and shuts, and a mouth that moves."""
from things import *
from things import snd
from beds import bed,st2
# mouth shapes: where the three hollows ring
VOW=np.array([[730,1090,2440],[270,2290,3010],[300,870,2240],[530,1840,2480],[570,840,2410],[660,1720,2410],[440,1020,2240],[390,1990,2550],[490,1350,1690],[640,1190,2390]],float); BW=(80,110,170)
def talker(d,f0,busy=.6,scale=1.,laugh=0.):
    """somebody who talks for d seconds: phrases that sink, breaths between them, listening; nothing one could understand"""
    r=200; n=int(d*r); A=np.zeros(n); H=np.zeros(n); S=np.zeros(n); P=np.full(n,f0); F=np.tile(VOW[8]*scale,(n,1)); t=rnd(0,2.); end=d-.35
    while t<end-.6:
        k=int(rnd(4,17)); up=rnd()<.22; top=rnd(1.10,1.28); loud_=rnd(.65,1.)
        if rnd()<laugh:
            for i in range(int(rnd(4,8))):
                a,b=int(t*r),int((t+.085)*r)
                if b>=n-60: break
                A[a:b]=loud_*1.3*.90**i; H[a:b]=.8; P[a:b]=f0*1.45*.965**i; F[a-6:b+6]=VOW[0 if i%3 else 9]*scale; t+=rnd(.17,.21)
        else:
            for i in range(k):
                q=rnd(.085,.20)*(1.5 if i==k-1 else 1.); a,b=int(t*r),int((t+q)*r)
                if b>=n-60: break
                u=i/max(1,k-1); A[a:b]=loud_*rnd(.55,1.)*(1-.35*u); P[a:b]=f0*(top-(top-.84)*u+(.30*max(0,u-.8)/.2 if up else 0))*rnd(.94,1.07); F[a:b+4]=VOW[int(R.integers(len(VOW)))]*scale*rnd(.96,1.04); H[a:b]=.10; t+=q
                g=rnd()
                if g<.30: w=rnd(.04,.085); a2=int(t*r); S[a2:a2+max(1,int(w*r))]=rnd(.25,.8); t+=w+.012
                elif g<.62: t+=rnd(.03,.07)
        t+=rnd(.25,.9) if rnd()<busy else rnd(1.6,4.2)
    def soft(x,w): k=np.hanning(int(w*r)*2+3); k/=k.sum(); return np.convolve(x,k,'same')
    A=soft(A,.018); H=soft(H,.02); S=soft(S,.012); P=soft(P,.05); F=np.stack([soft(F[:,i],.030) for i in range(3)],1); m=N(d); x=np.arange(m)/SR; tk=np.arange(n)/r; am,hs,sb,pi_=[np.interp(x,tk,q) for q in(A,H,S,P)]
    pi_=pi_*(1+.006*slow(d,5)+.004*slow(d,14)); ph=2*np.pi*np.cumsum(pi_)/SR; o=np.zeros(m); K=int(4200/f0)
    for h in range(1,K+1): o+=np.sin(h*ph+.3*h)/h**.72*np.clip((4600-h*pi_)/600,0,1)
    o=o*am+white(d)*(.10*am+hs*am*.55)
    def G(f,t):
        g=.02
        for i in range(3): c=np.interp(t,tk,F[:,i]); g=g+(1.,.95,.75)[i]/np.sqrt(1+((f-c)/(BW[i]*.62))**2)
        return g*np.minimum(1,(np.maximum(f,20)/150)**1.5)
    y=tvf(o,G,1024); s=bp(white(d),2600,7200,1)*sb; return y/(y.std()+1e-9)*.2*np.sqrt(max(.02,(A>0.05).mean()))+s*.05
def cshift(x,s): return np.roll(x,int(s*SR))
def wash(x,t60,lo,hi):
    """a big place gives it back: round and round, so that it repeats without a seam"""
    n=x.shape[-1]; o=np.zeros((2,n))
    for k in range(2): m=N(t60); h=R.standard_normal(m)*np.exp(-6.9*np.arange(m)/m)*np.minimum(1,np.arange(m)/N(.02)); h=np.pad(h,(0,n-m)); H=np.fft.rfft(h); f=np.fft.rfftfreq(n,1/SR); H*=np.minimum(1,(np.maximum(f,1)/lo)**2)/(1+(f/hi)**2); y=np.fft.irfft(np.fft.rfft(x)*H,n); o[k]=y
    return o/(o.std()+1e-9)
def cute(x,f,back=0):
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(q/f)**2),len(x))
def crowd(d,L,far,t60,wet,lap):
    """L: (how far, how far to the left or right) of those one could look at; far: how many more behind them"""
    o=np.zeros((2,N(d))); V=[]
    for i,(r,p) in enumerate(L):
        w=rnd()<.5; f0=rnd(168,232) if w else rnd(92,138); v=talker(d,f0,rnd(.35,.75),1.16 if w else rnd(.96,1.03),lap); V.append(v); y=cute(v,16000/(1+r/4.5)); g=1/r**.9; a=(p+1)*np.pi/4; o[0]+=np.roll(y,N(max(0,p)*.0006))*g*np.cos(a); o[1]+=np.roll(y,N(max(0,-p)*.0006))*g*np.sin(a)
    B=np.zeros(N(d))
    for i in range(far):
        v=V[int(R.integers(len(V)))]; k=rnd(.86,1.17); m=len(v); idx=(np.arange(m)*1.0); q=int(round(m/k)); z=np.interp(np.linspace(0,m,q,endpoint=False),idx,v); z=np.tile(z,int(np.ceil(m/q))+1)[:m]; e=N(.4); u=np.linspace(0,1,e); z[:e]=z[:e]*u+z[-e:]*(1-u)*0; z[-e:]*=np.linspace(1,0,e); B+=cshift(z,rnd(0,d))*rnd(.5,1.)
    W=wash(B+o.mean(0)*2,t60,170,2300); return o/(o.std()+1e-9)+W*wet
@bed('crowd0',-33,'city')
def _():
    """a square in the open: four tables, others further off, and a wash of everybody else"""
    return crowd(17.,[(3.2,-.7),(3.6,-.55),(4.4,.6),(4.8,.75),(6.5,.1),(7,-.15),(9,.9),(9.5,.8),(12,-.9),(13,-.4),(15,.35)],16,1.1,.62,.10)
@bed('crowd1',-32,'city')
def _():
    """a great hall: hard floor, high roof; steps, a case on its wheels"""
    d=19.; o=crowd(d,[(5,-.8),(5.6,-.65),(7,.55),(7.6,.7),(10,.0),(12,-.35),(14,.85)],26,2.6,1.05,.06); s=zeros(d)
    for i in range(9):
        t0=rnd(0,d); g=rnd(.25,1.); p=rnd(.50,.60); k=int(rnd(9,22))
        for j in range(k): x=BANK['st_tile']['f']() if j%3==0 or i==0 else x; m=x.mean(0) if x.ndim>1 else x; wrap(s,m/np.abs(m).max(),t0+j*p+rnd(-.012,.012),g*np.sin(np.pi*(j+.5)/k)*rnd(.7,1.))
    s=cute(s,3800); return o+wash(s,2.2,140,2600)*.30+np.stack([s,np.roll(s,N(.0004))])/(s.std()+1e-9)*.10
@bed('town',-39,'city')
def _():
    """a street without weather: the air is moved by machines a long way up, trains pass somewhere, much is going on far away"""
    d=22.
    def f():
        o=tvf(pink(d),lambda f,t:band(f,190+50*np.sin(2*np.pi*t/11),3.4)+.22*band(f,900,2.6)); o=o/o.std()*(1+.18*slow(d,.4)); 
        for i in range(3): w=rnd(5.,8.); q=tvf(pink(w),lambda f,t:band(f,260+260*np.sin(np.pi*t/w)**2,2.)); wrap(o,q/q.std()*np.hanning(len(q))**1.5,rnd(0,d),rnd(.35,.7))
        for i in range(14): t=T(.7); q=rnd(180,520); k=np.sin(2*np.pi*q*t+rnd(0,6))*np.exp(-6.9*t/.5)*np.minimum(1,t/.02); wrap(o,cute(k,500),rnd(0,d),rnd(.03,.12))
        return o
    return st2(f)
@bed('scrub',-31,'city')
def _():
    """two brushes that turn against each other on wet stone, and the mouth that takes up the water"""
    d=6.; t=T(d)
    def f():
        b=pink(d); b=tvf(b,lambda f,t:band(f,1500+220*np.sin(2*np.pi*t*13/6*3),2.6)+.35*band(f,420,2.)); b=b/b.std()*(1+.32*np.sin(2*np.pi*13/6*6*np.round(t*0+1)*t)+.16*slow(d,30)); g=zeros(d); grains(g,900,lambda:crumb(1400,6000),0,d,1.3,True); s=tvf(white(d),lambda f,t:band(f,720,2.2)); s=s/s.std(); m=sum(np.sin(2*np.pi*47.5*2*h*t+rnd(0,6))/h**1.2 for h in(1,2,3,5)); return b*.5+g*.5+s*.42+m*.045
    return st2(f)
@bed('fan',-34,'city')
def _():
    """four small ducted fans, never quite equal"""
    d=6.; t=T(d)
    def f():
        o=np.zeros(len(t))
        for k in range(4):
            q=61.5+k*.5; bl=5; w=1+.004*slow(d,4)
            for h in range(1,6): o+=np.sin(2*np.pi*q*bl*h*t*1.+2*np.pi*np.cumsum((w-1)*q*bl*h)/SR+rnd(0,6))/h**1.4*.085
        n=tvf(pink(d),lambda f,t:band(f,1100,3.)+.5*band(f,330,1.8)); return eq(o,[(100,-8),(300,0),(700,-5),(2500,-22)])+n/n.std()*.62*(1+.12*slow(d,9))
    return st2(f)
@snd('bot',-32,10,'city')
def _():
    """one syllable of a machine that has learnt to be friendly: a mouth like ours, a string that does not waver"""
    d=rnd(.10,.16); t=T(d+.06); a,b=VOW[int(R.integers(len(VOW)))],VOW[int(R.integers(len(VOW)))]; f0=165*pick([1,9/8,5/4,3/2,1.]); g=f0*(1+rnd(-.10,.14)*np.clip(t/d,0,1)); ph=2*np.pi*np.cumsum(g)/SR; o=sum(np.sin(h*ph)/h**.9 for h in range(1,24)); u=np.clip(t/d,0,1)
    y=tvf(o,lambda f,x:sum((1.,.7,.4)[i]/np.sqrt(1+((f-(a[i]+(b[i]-a[i])*np.clip(x/d,0,1))*1.1)/(BW[i]*.75))**2) for i in range(3)),512); m=y*np.sin(ph*.5+1)*.25; e=np.minimum(1,t/.012)*np.clip((d+.05-t)/.05,0,1); x=(y+m)*e; return dry(lp(x/np.abs(x).max(),4200),.16,.08)
def plop(lo=240,hi=900):
    """one bubble that closes under water: a small ringing that rises while it dies"""
    q=np.exp(rnd(np.log(lo),np.log(hi))); d=rnd(.03,.09)*(400/q)**.4; t=T(d*3); return np.sin(2*np.pi*q*(t+rnd(.6,1.6)*t*t))*np.exp(-t/d*2.4)*np.minimum(1,t/.0015)
@bed('falls',-28,'city')
def _():
    """water that comes down six metres over broken rock into a pool: a heavy body, a spray, bubbles that close"""
    d=11.
    def f():
        a=tvf(pink(d),lambda f,t:band(f,230,1.6)+.55*band(f,620,1.2)+.20*band(f,1900,1.2)+.06*band(f,4200,1.)); a=a/a.std()*(1+.16*slow(d,2.2)+.10*slow(d,9)); o=a
        for i in range(520): wrap(o,plop(170,760)*rnd(.10,.5)**1.3,rnd(0,d),1.)
        s=tvf(white(d),lambda f,t:band(f,3000,1.3)); s=s/s.std()*np.clip(1+.5*slow(d,14),.3,2); return o+s*.09
    return st2(f)
@bed('sprinkle',-34,'city')
def _():
    """fine rain from pipes on broad leaves and stone, under glass"""
    d=9.
    def f():
        o=tvf(pink(d),lambda f,t:band(f,2600,1.4)+.4*band(f,900,1.3)); o=o/o.std()*.55*(1+.10*slow(d,3))
        for i in range(900):
            k=rnd(); q=rnd(380,900) if k<.35 else rnd(1100,2600); t=T(.05); w=np.sin(2*np.pi*q*t)*np.exp(-t/(.012 if k<.35 else .004))*np.minimum(1,t/.0006)+white(.05)*np.exp(-t/.0025)*.6; wrap(o,w*rnd(.15,1.)**2*2.2,rnd(0,d),1.)
        return cute(o,6500)
    return st2(f)
@bed('bees',-38,'city')
def _():
    """four hives in the sun: many wings, each at its own pitch, near ones that pass"""
    d=8.; t=T(d)
    def f():
        o=np.zeros(len(t))
        for i in range(26):
            q=rnd(205,255); w=1+.03*slow(d,1.2)+.012*slow(d,7); ph=2*np.pi*np.cumsum(q*w)/SR+rnd(0,6); a=np.clip(.5+.7*slow(d,.7),0,1.6); o+=a*sum(np.sin(h*ph)/h**1.5 for h in(1,2,3,4,5,6))*.2
        for i in range(5): w_=rnd(.9,1.8); u=T(w_)/w_; q=rnd(225,250)*(1.04-.09*u); ph=2*np.pi*np.cumsum(q)/SR; wrap(o,sum(np.sin(h*ph)/h**1.1 for h in range(1,9))*np.sin(np.pi*u)**3*rnd(.4,.9),rnd(0,d),1.)
        return cute(o,2600)
    return st2(f)
@bed('sizzle',-34,'city')
def _():
    """a pan with a little oil and something wet in it: steam that breaks through a hot film in hundreds of small places"""
    d=7.
    def f():
        o=tvf(white(d),lambda f,t:band(f,3400,1.1)+.35*band(f,1500,1.2)); o=o/o.std()*.42*(1+.25*slow(d,5)+.12*slow(d,19))
        for i in range(620): t=T(.02); q=rnd(1500,5200); wrap(o,(np.sin(2*np.pi*q*t)*.5+white(.02)*.5)*np.exp(-t/rnd(.0012,.004))*rnd(.2,1.)**2.2*3.2,rnd(0,d),1.)
        return cute(o,7000)
    return st2(f)
@snd('zip',-30,3,'city')
def _():
    """the slider of a zip runs over a hundred small teeth: faster in the middle, and a stop at the end"""
    d=rnd(.34,.46); o=zeros(d+.12); k=int(rnd(62,80))
    for i in range(k):
        u=i/(k-1); at=d*(u-.10*np.sin(2*np.pi*u)); t=T(.006); q=rnd(2300,3100)*(1+.35*np.sin(np.pi*u)); wrap(o,(np.sin(2*np.pi*q*t)+white(.006)*.7)*np.exp(-t/.0011)*(.4+.6*np.sin(np.pi*min(1,u*1.05)))*rnd(.7,1.),at,1.)
    t=T(.03); wrap(o,(np.sin(2*np.pi*1350*t)+white(.03)*.5)*np.exp(-t/.004)*.9,d+.01,1.); return dry(cute(o,7000),.10,.05)
@snd('duck',-27,5,'city')
def _():
    """a duck on the Long Water: a hoarse reed that falls, two hollows of a flat bill, one to four times and quieter each time; now and then it is the drake, who only mutters"""
    n=pick([1,2,2,3,4]); dr=rnd()<.22; o=zeros(.34*n+.35); t=.01
    for k in range(n):
        d=rnd(.13,.19)*(1.25 if k==0 and n>2 else 1.); f=(rnd(205,235) if not dr else 150)*seg(d,(0,.90),(.02,1.12),(.07,1.),(d,.70))*(1+.03*slow(d,60,loop=False)); ph=2*np.pi*np.cumsum(f)/SR; x=zeros(d)
        for h in range(1,26): x+=np.sin(h*ph+.4*h)/h**.35*np.clip((6200-h*f)/900,0,1)
        x=x*(1+.55*np.sign(np.sin(ph*.5)))+white(d)*.9*(1+np.sin(ph)); x=reson(x,[(1150 if not dr else 820,150,1.),(2350,260,.62),(3600,420,.20)]); x=lp(hp(x,420),5200); x=x/(x.std()+1e-9)*.2*seg(d,(0,0),(.012,1),(d*.55,.8),(d,0)); add(o,x,t,(.62 if dr else 1.)*.86**k); t+=d+rnd(.05,.10)*(1 if n>1 else 0)
    return room(o,.5,.10,18.,3800.)
