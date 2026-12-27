"""What goes on: engines, weather, water, air, machines. Every one repeats without a seam. And the instruments of the score."""
from things import *
from things import snd,BANK
import things
bed=lambda name,lev,pack='core',st=True:snd(name,lev,1,pack,st,.4,loop=True)
def st2(f): a,b=f(),f(); lo=lambda x:np.fft.irfft(np.fft.rfft(x)*(1/(1+(np.fft.rfftfreq(len(x),1/SR)/170)**4)),len(x)); L=lo(a); return np.stack([a,b-lo(b)+L])
def pipe_(x,L,back=.55,dull=900,n=7):
    """a tube of L metres open at one end: what comes back is upside down and duller. Runs in a circle"""
    m=len(x); X=np.fft.rfft(x); f=np.fft.rfftfreq(m,1/SR); D=np.exp(-2j*np.pi*f*2*L/390.); lpf=1/(1+(f/dull)**2)**.5; return np.fft.irfft(X/(1+back*lpf*D),m)
def engine(rpm,cyl,d,L=2.6,rough=.06,uneven=.0,knock=0.,load=.5,mech=.05,intake=.12,muff=700,spread=None):
    """a four-stroke, one bang at a time: blowdown, pipe, silencer, tappets, the breath of the intake"""
    cyc=120/rpm; n=max(2,int(round(d/cyc))); d=n*cyc; N_=N(d); o=np.zeros(N_); a=np.zeros(N_); k=np.zeros(N_); g=1+rnd(-.12,.12,cyl); off=rnd(-uneven,uneven,cyl)/cyl if spread is None else np.array(spread); t=T(.045); tau=.0011+.10/rpm; pulse=(t/tau)*np.exp(1-t/tau)-.42*(t/(tau*3.2))*np.exp(1-t/(tau*3.2))
    for i in range(n):
        for c in range(cyl):
            q=(i+c/cyl+off[c])*cyc; v=g[c]*(1+rough*R.standard_normal()); wrap(o,pulse*v,q); 
            w=white(.03); wrap(a,w*env(.03,.006,.03)*v,q-.004+cyc*.31)
            if knock: wrap(k,strike(np.array([1150,1720,2480,3350,4600])*rnd(.97,1.03,5),np.array([.010,.008,.007,.005,.004]),.02,.00025,-.5,.4),q,v*rnd(.5,1.3))
            if mech: wrap(k,click(rnd(1500,1900),.006,.0003,4,.02),q+cyc*.13,mech*6*rnd(.6,1.1)*(1 if knock else .8)); wrap(k,click(rnd(1200,1500),.006,.0003,4,.02),q+cyc*.55,mech*5*rnd(.6,1.1))
    x=pipe_(o,L,.55,muff*1.2); x=pipe_(x,L*.37,.35,muff); x=eq(x,[(20,-6),(45,2),(90,3),(220,0),(muff,-7),(muff*2.4,-20),(muff*7,-46)]); x/=x.std(); r=eq(np.roll(o,37)*(1+.8*white(d)[:N_]),[(80,-20),(250,-3),(700,0),(1600,-8),(5000,-30)]); r/=r.std()+1e-9; a=eq(a,[(60,-20),(180,0),(420,2),(900,-6),(3000,-24)]); a/=a.std()+1e-9; k=k/(k.std()+1e-9) if (knock or mech) else k
    return x+a*intake*(.5+load)+r*.22*load+k*(knock+mech)
# the pickup: a straight six, heard from the cab with the window down
@bed('truck0',-27,'farm',False)
def _(): return engine(720,6,3.4,2.9,.09,.012,0,.15,.10,.10,620)
@bed('truck1',-24,'farm',False)
def _(): return engine(1500,6,3.0,2.9,.05,.012,0,.45,.07,.16,760)
@bed('truck2',-22,'farm',False)
def _(): return engine(2500,6,2.6,2.9,.04,.012,0,.7,.06,.22,900)
@bed('truck3',-20,'farm',False)
def _(): return engine(3700,6,2.4,2.9,.035,.012,0,.9,.05,.26,1050)
# the big machines: six litres of diesel, knocking
@bed('dies0',-24,'farm',False)
def _(): return engine(780,6,3.4,1.9,.05,.004,.30,.3,.10,.10,520)
@bed('dies1',-21,'farm',False)
def _(): return engine(1450,6,3.0,1.9,.04,.004,.24,.6,.08,.16,640)
@bed('dies2',-19,'farm',False)
def _(): x=engine(2050,6,2.8,1.9,.035,.004,.20,.8,.08,.20,760); return x+eq(white(len(x)/SR)[:len(x)],[(80,-16),(250,0),(700,-2),(2500,-16),(7000,-40)])*.35
# electric: a wheel motor behind a gearbox, a winch, a lift
def edrive(turns,d,teeth=11,br=700,load=.3):
    n=round(turns*d); d=n/turns; t=T(d); ph=2*np.pi*turns*t; x=sum(np.sin(k*teeth*ph+rnd(0,6))*(1+.25*np.sin(ph+k)+.12*np.sin(2*ph))/k**1.5 for k in range(1,6)); y=sum(np.sin(k*ph*3+rnd(0,6))/k**1.2 for k in range(1,5)); g=eq(white(d)[:len(t)],[(60,-14),(200,0),(600,0),(1500,-12),(5000,-36)]); g=g/g.std()*(1+.3*np.sin(teeth*ph))*(1+.25*np.sin(ph)); return eq(x*.30+y*.30+g*load,[(40,0),(300,0),(br,-6),(br*2,-20),(br*6,-44)])
@bed('emot0',-33,'core',False)
def _(): return edrive(6,3.,11,420,.35)
@bed('emot1',-30,'core',False)
def _(): return edrive(14,3.,11,620,.38)
@bed('emot2',-27,'core',False)
def _(): return edrive(27,3.,11,900,.42)
@bed('hum',-33,'core',False)
def _(): d=4.; t=T(d); x=sum(np.sin(2*np.pi*50*h*t+rnd(0,6))*a for h,a in((1,.4),(2,1.),(3,.18),(4,.35),(6,.12),(8,.05))); g=eq(pink(d),[(50,-6),(160,0),(420,0),(1000,-14),(4000,-40)]); return x*(1+.04*slow(d,3))*.55+g/g.std()*.5
# ------------------------------------------------ on the ground
@bed('tyres',-26,'farm')
def _():
    def f(): d=6.; o=eq(pink(d),[(40,-4),(110,0),(400,-3),(1200,-9),(3500,-16),(9000,-34)]); o=o/o.std()*.4*(1+.35*slow(d,9)); grains(o,1500,stone,0,d,1.05,True); return o
    return st2(f)
@bed('crop',-32,'farm')
def _():
    def f():
        d=12.; o=zeros(d); g=.55+.45*slow(d,.45); w=lambda:(lambda q:eq_leaf(q))(rnd(.03,.12)); x=eq(pink(d),[(120,-30),(700,-8),(2200,0),(4800,-2),(9000,-14)]); o+=x/x.std()*.16*g.clip(.1)**1.4
        ts=rnd(0,d,1500); [wrap(o,leaf(),t,rnd(.2,1.)*max(.05,g[int(t*SR)%len(g)])**1.6*.7) for t in ts]; return o
    return st2(f)
def eq_leaf(q): return leaf()
def gust(d,c0,c1,rate,dep): 
    g=np.clip(.5+.5*slow(d,rate),0,1.2); return g,(lambda f,t:band(f,c0+(c1-c0)*np.interp(t,np.linspace(0,d,len(g)),g),3.6)*(.35+dep*np.interp(t,np.linspace(0,d,len(g)),g)))
@bed('wind0',-35,'core')
def _(): return st2(lambda:tvf(pink(16.),gust(16.,170,330,.22,.8)[1]))
@bed('wind1',-27,'core')
def _():
    def f(): d=15.; g,G=gust(d,230,620,.40,1.2); x=tvf(pink(d),G); y=eq(pink(d),[(300,-30),(1200,-6),(2600,0),(6000,-12)]); return x/x.std()+y/y.std()*.12*g**2
    return st2(f)
@bed('storm',-24,'farm')
def _():
    def f():
        d=14.; g,G=gust(d,260,760,.6,1.5); x=tvf(pink(d),G); o=x/x.std()*.8+eq(brown(d),[(20,-6),(50,0),(120,-6),(400,-30)])*.35*(1+.6*slow(d,2.2)); ts=rnd(0,d,5200); [wrap(o,crumb(1300,6200),t,rnd(.05,.5)*g[int(t*SR)%len(g)]**1.6*.35) for t in ts]; return o
    return st2(f)
@bed('fire',-32,'core',False)
def _(): d=9.; o=eq(brown(d),[(30,-6),(90,0),(350,-6),(1200,-22),(5000,-40)])*.35*(1+.4*slow(d,3)); grains(o,170,lambda:bp(white(.012),700,rnd(2200,6500),1)*env(.012,.0003,rnd(.002,.010)),0,d,.95,True); grains(o,14,lambda:body([(420,.03),(900,.02),(1900,.01)],.07,.0003,-.2),0,d,1.,True); return o
# ------------------------------------------------ water
@bed('ocean',-30,'core')
def _():
    d=24.; ev=[(t,rnd(.6,1.)) for t in (1.,8.2,15.9,20.6)]
    def f():
        o=eq(brown(d),[(25,-8),(70,0),(260,-6),(900,-24)])*.26*(1+.35*slow(d,.4))
        for t,v in ev:
            # it stands up, it falls over, it runs up the sand and drains away
            w=3.4; x=tvf(pink(w),lambda f,t:band(f,180+260*np.clip(t/1.2,0,1)+700*np.exp(-((t-1.35)/.35)**2),2.8)); wrap(o,x/x.std()*seg(w,(0,0),(1.1,.5),(1.4,1.),(2.2,.45),(w,0)),t+rnd(-.05,.05),.5*v)
            y=eq(pink(5.5),[(400,-24),(1500,-4),(3600,0),(8000,-10)]); wrap(o,y/y.std()*seg(5.5,(0,0),(.35,1),(1.6,.5),(5.5,0)),t+1.35,.17*v); g=zeros(5.); grains(g,420,lambda:drop(rnd(900,3800)),.2,4.8,1.7,dens=[.5,1,.8,.5,.3,.15]); wrap(o,g,t+1.5,.22*v)
        return o
    return st2(f)
@bed('wave',-20,'farm')
def _(): return st2(lambda:tvf(brown(14.),lambda f,t:1/(1+(np.maximum(f,20)/(210+90*np.sin(2*np.pi*t/7)))**1.5))+eq(pink(14.),[(200,-20),(700,-2),(1800,-6),(6000,-24)])*.10*(1+.5*slow(14.,.5)))
@bed('under',-34,'deep')
def _():
    # below the surface: no edge on anything, slow pressure, a stream of small bubbles far off
    def f(): d=18.; o=tvf(brown(d),lambda f,t:1/(1+(np.maximum(f,20)/(120+50*np.sin(2*np.pi*t/9)))**1.8))*.8; o+=eq(pink(d),[(60,-10),(180,0),(420,-8),(1100,-30)])*.25*(1+.5*slow(d,.3)); grains(o,110,lambda:lp(drop(rnd(260,760)),900),0,d,1.4,True); return o
    return st2(f)
@bed('cave',-37,'deep')
def _():
    def f(): d=20.; o=tvf(brown(d),lambda f,t:band(f,95+30*np.sin(2*np.pi*t/10),2.6))*.8; o+=eq(pink(d),[(80,-14),(240,0),(600,-10),(1800,-34)])*.22*(1+.6*slow(d,.25)); return o
    return st2(f)
@bed('ice',-34,'farm')
def _():
    d=20.
    def f():
        o=tvf(brown(d),lambda f,t:band(f,80,3))*.5
        for i in range(5): w=rnd(1.2,2.6); t=T(w); q=rnd(70,140)*(1+rnd(-.3,.3)*t/w)*(1+.02*slow(w,6,1,False)); ph=np.cumsum(q)/SR; s=np.mod(ph,1); y=reson((s<.2)*1.-.2+white(w)*.05,[(220,60,1.),(390,80,.6),(640,120,.3)]); wrap(o,y/y.std()*np.hanning(len(t)),rnd(0,d),rnd(.10,.22))
        return o
    return st2(f)
# ------------------------------------------------ somebody in a helmet
@bed('breath',-37,'core',False)
def _():
    o=zeros(17.4); t=.2
    for i in range(4):
        a,b=rnd(1.25,1.5),rnd(1.6,1.95); add(o,click(1300,.008,.0005,4),t-.01,.05); x=tvf(pink(a),lambda f,t:band(f,780+240*np.sin(np.pi*t/a),2.2)+.30*band(f,1900,1.4)); add(o,x/x.std()*seg(a,(0,0),(a*.25,.8),(a*.7,1),(a,0)),t,.30); t+=a+rnd(.18,.32); add(o,click(950,.010,.0008,4),t-.01,.05); y=tvf(pink(b),lambda f,t:band(f,430+130*np.exp(-t/.5),2.6)+.16*band(f,1300,1.6)); add(o,y/y.std()*seg(b,(0,0),(b*.14,1),(b*.5,.6),(b,0)),t,.34); t+=b+rnd(.7,1.1)
    return o
# ------------------------------------------------ air and machines aboard
@bed('vent',-38,'core')
def _(): return st2(lambda:eq(pink(11.),[(30,-14),(90,-2),(260,0),(620,-7),(1500,-17),(5000,-36)])*(1+.10*slow(11.,.5)))
@bed('ship',-36,'core')
def _():
    d=16.
    def f():
        t=T(d); o=eq(brown(d),[(25,-10),(60,0),(180,-3),(500,-18),(1600,-40)])*.5
        for q,a in((50,.30),(100,.26),(100.125,.18),(150,.07),(200,.07),(87.5,.10)): o+=np.sin(2*np.pi*q*t+rnd(0,6))*a*(1+.35*slow(d,.3))*.5
        return o
    return st2(f)
@bed('jets',-24,'core',False)
def _(): return seam(tvf(pink(3.4),lambda f,t:band(f,620,3.2)+.6*band(f,140,2.2)),.3)
@bed('rock0',-19,'core')
def _():
    # inside: the frame carries it, the air hardly at all
    def f(): d=10.; o=eq(brown(d),[(18,-8),(38,0),(90,0),(220,-7),(600,-20),(2000,-40)]); o=o/o.std()*(1+.16*slow(d,7)); grains(o,70,lambda:lp(white(.05),240)*env(.05,.004,.04)*1.2,0,d,1.1,True); return o
    return st2(f)
@bed('rock1',-16,'core')
def _():
    # outside, or at full thrust: the crackle of gas tearing at still air
    def f(): d=10.; o=eq(brown(d),[(20,-6),(50,0),(160,0),(500,-5),(1500,-13),(5000,-28)]); o=o/o.std()*(1+.2*slow(d,11)); cr=lambda:(lambda w:np.concatenate([np.linspace(0,1,2),np.linspace(1,-.5,N(w)),np.linspace(-.5,0,N(w*1.5))]))(rnd(.0006,.004)); grains(o,3600,cr,0,d,1.0,True); return eq(o,[(20,0),(2500,0),(9000,-16)])
    return st2(f)
@bed('klaxon',-30,'core',False)
def _():
    o=zeros(2.4)
    for t0,f in((0,392),(.62,311.1)): add(o,horn_(f,.5),t0)
    return eq(o,[(120,-16),(350,0),(1400,-2),(3000,-18),(8000,-44)])
@bed('reactor',-26,'ship')
def _():
    d=12.
    def f():
        t=T(d); o=zeros(d)
        for h,a in((1,.6),(2,1.),(3,.4),(4,.5),(5,.18),(6,.25),(8,.10)): o+=np.sin(2*np.pi*25*h*t+rnd(0,6))*a*(1+.25*slow(d,.5))*.32
        g=eq(brown(d),[(25,-6),(70,0),(300,-3),(900,-16),(3000,-38)]); o+=g/g.std()*.55*(.72+.28*np.sin(2*np.pi*3.25*t+rnd(0,.4))); y=tvf(pink(d),lambda f,t:band(f,520,1.8)); return o+y/y.std()*.12*(1+.4*slow(d,.7))
    return st2(f)
def voices(F,d,n=5,br=900,vib=.004,noise=.05):
    """a held chord that breathes: many throats, none quite on the note"""
    t=T(d); o=zeros(d)
    for f0,a in F:
        for i in range(n): f=f0*(1+rnd(-.0035,.0035))*(1+vib*.4*slow(d,.7)); f=f*(round(f0*d)/ (f.sum()/SR)); ph=2*np.pi*np.cumsum(f)/SR; H=[h for h in range(1,14) if f0*h<br*3.2]; o+=a/n*(1+.5*slow(d,.25))*sum(np.sin(h*ph+rnd(0,6))/h**1.15/(1+(f0*h/br)**3) for h in H)
    g=tvf(pink(d),lambda f,t:band(f,br*.7,2.)); return o+g/g.std()*noise
@bed('column',-31,'ship')
def _(): return st2(lambda:voices([(65.4,1.),(98,.8),(130.8,.6),(196,.4),(293.7,.16)],14.,4,620,.004,.10))
@bed('field',-28,'ship')
def _(): return st2(lambda:voices([(43.65,1.2),(65.4,1.),(87.3,.6),(130.8,.45),(174.6,.22),(196,.16)],18.,4,460,.005,.14)+eq(brown(18.),[(20,-4),(45,0),(110,-8),(400,-34)])*.6*(1+.5*slow(18.,.25)))
@bed('rings',-30,'ship')
def _(): d=8.; t=T(d); o=edrive(30,d,6,520,.30); g=tvf(pink(d),lambda f,t:band(f,430+110*np.sin(2*np.pi*t/4),1.4)); n=min(len(o),len(g)); o=o[:n]+g[:n]/g.std()*.25; return np.stack([o,np.roll(o,N(.017))])
# ------------------------------------------------ the score
def hz(m): return 440*2**((m-69)/12)
def piano(m):
    """a felt-damped upright in a wooden room: three strings to a note, the hammer, the case"""
    f0=hz(m); d=float(np.clip(7.5*(110/f0)**.30,2.6,7.5)); t=T(d); B=.00018*2**((m-40)/11.); o=zeros(d); top=900+1500*np.clip((m-30)/50,0,1)
    for n in range(1,60):
        f=n*f0*np.sqrt(1+B*n*n)
        if f>7000: break
        a=abs(np.sin(np.pi*n*.121))*n**-.75*np.exp(-f/top)*rnd(.75,1.15); q=11.*(110/f0)**.45/(1+(f/1500)**1.1)
        for k in(-1,0,1): g=f*(1+k*rnd(.00012,.00035)); o+=a/3*np.sin(2*np.pi*g*t+rnd(-.3,.3))*(.72*np.exp(-6.9*t/(q*.36))+.28*np.exp(-6.9*t/q))
    o*=np.minimum(1,t/.0018); add(o,body([(96,.16),(148,.13),(213,.10),(335,.07),(520,.05)],.3,.004,-.6)*.16,0); add(o,bp(white(.03),300,1500,1)*env(.03,.002,.02)*.03,0); return fade(o,.001,.5)
for m_ in range(33,93,6): BANK[f'pn{m_}']=dict(f=(lambda m=m_:piano(m)),lev=-27,n=1,pack='music',st=False,win=.4,midi=m_)
def strings(m,dark=1.):
    """eight players, each with a bow and a hand that is never quite still"""
    f0=hz(m); d=7.; t=T(d); out=[]
    for ear in(0,1):
        o=zeros(d)
        for i in range(5):
            f=f0*(1+rnd(-.0028,.0028))*(1+.0030*np.sin(2*np.pi*(rnd(4.7,5.7))*t+rnd(0,6))*(.6+.4*slow(d,.5,1,False))+.0016*slow(d,2.2,1,False)); ph=2*np.pi*np.cumsum(f)/SR+rnd(0,6); amp=(1+.22*slow(d,1.2,1,False))/5; H=int(min(46,5200/f0)); x=np.zeros(len(t))
            for h in range(1,H+1): x+=np.sin(h*ph+rnd(0,6))/h**1.08*curve(np.array([f0*h]),[(60,0),(280,2),(460,3),(700,-1),(1100,-3),(1700,-6),(2600,-10),(5200,-26)])[0]
            o+=x*amp
        b=tvf(pink(d),lambda f,t:band(f,900,2.6)); out.append(o+b/b.std()*.018)
    return seam(np.stack(out),1.2)
for m_ in range(28,77,8): BANK[f'st{m_}']=dict(f=(lambda m=m_:strings(m)),lev=-30,n=1,pack='music',st=True,win=.4,midi=m_,loop=True)
def bowl(m):
    """a struck bowl, for the far places"""
    f0=hz(m); F=f0*np.array([1,1.002,2.71,2.714,5.1,8.0]); return fade(strike(F,np.array([5.,4.4,2.6,2.3,1.,.4]),4.6,.004,-1.1,0),.001,.4)
for m_ in(50,60,70,80): BANK[f'bw{m_}']=dict(f=(lambda m=m_:bowl(m)),lev=-30,n=1,pack='music',st=False,win=.4,midi=m_)
