"""Things that are touched, struck, opened, driven, dropped: every short sound of the game. Each is worked out from what the thing is made of."""
from dsp import *
import dsp
BANK={}
def snd(name,lev,n=1,pack='core',st=False,win=.1,**k):
    """lev: how loud it is at arm's length with every slider up, LUFS of its loudest tenth of a second"""
    def d(f): BANK[name]=dict(f=f,lev=lev,n=n,pack=pack,st=st,win=win,**k); return f
    return d
# ------------------------------------------------ small events that others are made of
def click(f0=2600,q=.012,w=.00012,n=7,d=.05): F=bar(f0*rnd(.92,1.08),n)*rnd(.9,1.1,n); return strike(F,q*(F[0]/F)**.6,d,w,-.3)
def stone(): f=rnd(1700,5200); F=np.array([f,f*rnd(1.35,1.6),f*rnd(1.9,2.4),f*rnd(2.8,3.3)]); return strike(F,rnd(.004,.013)*(f/F)**.5,.03,rnd(.00015,.0005),-.7,.5)
def crumb(lo=900,hi=5200): d=rnd(.004,.014); f=rnd(lo,hi); return bp(white(d),f*.6,f*1.6,1)*env(d,.0006,d*.8)
def leaf(): d=rnd(.012,.05); f=rnd(2200,6500); return bp(white(d),f*.55,f*1.5,1)*env(d,d*.25,d*.7)
def drop(f=None): f=f or np.exp(rnd(np.log(420),np.log(2600))); d=min(.09,26/f+.01); t=T(d); return np.sin(2*np.pi*(f*t+f*rnd(.4,2.2)*t*t))*np.exp(-6.9*t/(d*.75))*np.minimum(1,t/.0012)
def scuff(d,lo=350,hi=3600,a=.012): x=bp(colored(d,.6),lo,hi,1); return x/x.std()*.25*env(d,a,d*1.1,.01)*(1+.6*slow(d,60,1,False))
def body(L,d,w=.002,tilt=-.6,rough=.4): """a hollow or solid thing: L of (Hz, T60)""" ; F=np.array([a for a,_ in L])*rnd(.97,1.03,len(L)); return strike(F,np.array([b for _,b in L]),d,w,tilt,rough)
def sheet(f0,n,d,a=26,b=9,w=.0004,tilt=-.55,sp=.9): F=plate(f0,n,sp); return strike(F,damp_(F,a,b),d,w,tilt)
def heavy(f0,d=.9,w=.0016,n=46,a=9,b=5.5,tilt=-.8): F=plate(f0,n); return strike(F,damp_(F,a,b),d,w,tilt)
def dry(x,t60=.16,wet=.10,size=3.,br=4200): return room(x,t60,wet,size,br,False)
def fade(x,a=.0005,b=.01): n=len(x); x=x.copy(); k=min(N(a),n); x[:k]*=np.linspace(0,1,k); k=min(N(b),n); x[-k:]*=np.linspace(1,0,k); return x
def motor(d,f,teeth=9,h=5,bright=900,load=.3,wob=.004):
    """a small geared motor: brushes, a worm, a wheel; f(t) turns a second"""
    t=T(d); w=f(t)*(1+wob*slow(d,7,1,False)); ph=2*np.pi*np.cumsum(w)/SR; x=np.zeros(len(t))
    for k in range(1,h+1): x+=np.sin(k*teeth*ph+rnd(0,6))*rnd(.5,1)/k**1.3*(1+.35*np.sin(ph+rnd(0,6)))
    g=bp(white(d),260,2600,1); g=g/g.std()*(.55+.45*np.sin(teeth*ph))*(.7+.3*np.sin(ph)); r=lp(brown(d),160)*.5
    return lp(eq(x*.20+g*load+r*.3,[(60,-4),(180,0),(500,0),(bright,-5),(bright*2.5,-17),(bright*7,-36)]),bright*3)
# ------------------------------------------------ feet
def sole(k): return body([(690,.012),(1420,.008),(2550,.005),(3900,.003)],.04,.0007,-.25,.6)*k
def foot(o,t,g,mk): add(o,mk(1.),t,g); add(o,mk(.55),t+rnd(.075,.125),g*rnd(.42,.66)); return o
def step_(d): return lambda f:(lambda:fade(f(zeros(d))))
@snd('st_wood',-29,6)
def _(): 
    def h(k): x=body([(88,.10),(131,.09),(214,.075),(305,.06),(452,.05),(640,.035),(930,.022),(1500,.012)],.25,.0024,-.35); add(x,scuff(.05,300,3200,.004),.001,.16*k); add(x,sole(k),0,.30); return x
    o=foot(zeros(.42),.004,1.,h); return dry(o,.18,.12)
@snd('st_metal',-30,6)
def _():
    def h(k): x=sheet(150,44,.32,34,12,.0014,-.6)*.7; add(x,thud(82,.07),0,.45); add(x,scuff(.045,500,3600,.003),.001,.14*k); add(x,sole(k),0,.30); return x
    return dry(foot(zeros(.46),.004,1.,h),.22,.12)
@snd('st_grate',-30,6)
def _():
    def h(k): x=sheet(240,40,.34,24,9,.0016,-.45)*.7; add(x,thud(96,.06),0,.40); chatter(x,lambda:sheet(900,18,.06,60,20,.0003,-.4)*.25,rnd(.006,.014),int(rnd(2,4)),.013); add(x,scuff(.04,700,4200,.003),.001,.08*k); return x
    return dry(foot(zeros(.50),.004,1.,h),.26,.13)
@snd('st_concrete',-30,6)
def _():
    def h(k): x=zeros(.16); add(x,thud(92,.05,1,.8,.002),0,.55); add(x,body([(310,.018),(620,.013),(1150,.009),(2100,.006)],.06,.0012,-.35),0,.5); grains(x,int(9*k)+2,crumb,.0,.05,1.4); add(x,scuff(.05,400,4200,.003),.002,.10*k); return x
    return dry(foot(zeros(.36),.004,1.,h),.24,.13)
@snd('st_tile',-30,6)
def _():
    def h(k): x=zeros(.14); add(x,thud(110,.04,1,.8,.0015),0,.4); add(x,body([(420,.02),(880,.016),(1650,.011),(2900,.007),(4300,.005)],.06,.0005,-.2),0,.8); add(x,scuff(.03,900,4600,.002),.002,.06*k); return x
    return dry(foot(zeros(.36),.004,1.,h),.34,.17,5)
@snd('st_rubber',-32,5)
def _():
    def h(k): x=zeros(.14); add(x,thud(96,.06,1,.8,.004),0,.8); add(x,scuff(.06,260,1700,.006),.002,.16*k); return x
    return dry(foot(zeros(.36),.004,1.,h),.12,.08)
@snd('st_dirt',-31,6)
def _():
    def h(k): x=zeros(.22); add(x,thud(74,.07,1,.7,.005),0,.75); add(x,bp(white(.10),180,900,1)*env(.10,.008,.09),0,.45*k); grains(x,int(26*k),lambda:crumb(1200,5200),.0,.12,1.3,dens=[1,.6,.3,.1]); return x
    return foot(zeros(.40),.004,1.,h)
@snd('st_gravel',-29,6)
def _():
    def h(k): x=zeros(.30); add(x,thud(80,.05,1,.7,.005),0,.35); add(x,bp(white(.12),500,2600,1)*env(.12,.012,.12),0,.16*k); grains(x,int(75*k)+8,stone,.0,.19,1.1,dens=[.6,1,.5,.22,.08]); return x
    return foot(zeros(.50),.004,1.,h)
@snd('st_grass',-33,6)
def _():
    def h(k): x=zeros(.24); add(x,thud(70,.07,1,.7,.007),0,.6); grains(x,int(34*k)+5,leaf,.0,.16,1.5,dens=[.5,1,.6,.2]); return x
    return foot(zeros(.44),.004,1.,h)
@snd('st_sand',-33,5)
def _():
    def h(k): x=zeros(.24); add(x,thud(66,.08,1,.7,.009),0,.6); add(x,bp(white(.17),900,5200,1)*env(.17,.03,.16),0,.16*k); grains(x,int(60*k),lambda:crumb(2200,7000),.0,.14,2.2); return x
    return foot(zeros(.44),.004,1.,h)
@snd('st_snow',-31,6)
def _():
    def h(k):
        # the crust gives way in jerks: a run of small breaks that comes closer together, then packs
        x=zeros(.28); d=.17*rnd(.85,1.2); t=0; r=rnd(90,130)
        while t<d: add(x,bp(white(.012),rnd(420,900),rnd(2400,5200),1)*env(.012,.0009,.010),t,rnd(.35,1)*np.sin(np.pi*min(1,t/d+.12))**.7*.5*k); t+=rnd(.6,1.4)/r; r*=1.035
        add(x,bp(white(.2),260,1500,1)*env(.2,.05,.16),0,.14*k); add(x,thud(72,.09,1,.7,.012),.02,.45); return x
    return foot(zeros(.50),.004,1.,h)
@snd('st_ice',-31,5)
def _():
    def h(k): x=zeros(.26); add(x,thud(120,.05,1,.8,.002),0,.45); F=plate(620,18); add(x,strike(F,damp_(F,60,14),.12,.0006,-.5),0,.35); grains(x,int(16*k),lambda:crumb(2600,7600),.0,.09,1.2); return x
    return dry(foot(zeros(.42),.004,1.,h),.3,.12,6)
@snd('st_water',-28,6)
def _():
    o=zeros(.62); add(o,thud(95,.08,1,.7,.008),.004,.35); add(o,bp(colored(.34,.5),420,3000,1)*env(.34,.035,.30),.0,.5); grains(o,46,drop,.02,.46,1.3,dens=[.4,1,.8,.45,.2,.08]); grains(o,26,lambda:crumb(2600,7000),.03,.30,1.6); return o
@snd('st_suit',-38,4)
def _(): o=zeros(.30); add(o,scuff(.13,700,3800,.03),0,.8); add(o,scuff(.10,500,2600,.02),.13,.5); grains(o,14,leaf,0,.25,1.6); return o
# ------------------------------------------------ the interface: a finger on something small and well made
@snd('ui',-35,3)
def _(): return dry(body([(620,.020),(1180,.012),(2050,.007)],.05,.0009,-.7),.06,.10,1.)
@snd('uiok',-33,1)
def _(): 
    o=zeros(.34)
    for t,f in((0,392),(.075,587)): add(o,strike(np.array([f,f*2.0,f*3.93]),np.array([.22,.09,.04]),.26,.0011,-1.5,0),t); add(o,click(1900,.006,.0004,4,.03),t,.05)
    return dry(o,.16,.12,2.)
@snd('uiback',-34,1)
def _(): 
    o=zeros(.28)
    for t,f in((0,440),(.07,330)): add(o,strike(np.array([f,f*2.0,f*3.93]),np.array([.16,.07,.03]),.2,.0013,-1.6,0),t)
    return dry(o,.14,.12,2.)
@snd('deny',-30,1)
def _(): o=zeros(.32); add(o,body([(165,.07),(248,.05),(410,.03),(700,.015)],.14,.003,-.8),0); add(o,body([(147,.08),(221,.06),(365,.03),(620,.015)],.16,.003,-.8),.11,.9); return dry(o,.12,.10,2.)
@snd('beep',-34,1)
def _(): f=660; return dry(strike(np.array([f,f*2,f*3]),np.array([.13,.07,.04]),.18,.0016,-1.7,0),.12,.12,2.)
@snd('beep2',-33,1)
def _(): f=880; return dry(strike(np.array([f,f*2,f*3]),np.array([.16,.08,.04]),.22,.0016,-1.8,0),.12,.12,2.)
@snd('chime',-31,1,win=.4)
def _():
    o=zeros(1.7)
    for t,f in((0,392),(.22,523.3),(.44,493.9)): add(o,strike(np.array([f,f*2.0,f*3.01,f*4.2]),np.array([1.1,.55,.25,.1]),1.2,.0022,-1.7,0),t)
    return dry(o,.6,.22,8.,3000)
@snd('pa',-31,1,win=.4)
def _():
    o=zeros(1.9)
    for t,f in((0,349.2),(.26,440),(.52,523.3)): add(o,strike(np.array([f,f*2.0,f*3.01]),np.array([1.0,.5,.2]),1.2,.003,-1.8,0),t)
    return eq(dry(o,.9,.30,12.,2600),[(150,-20),(300,0),(3000,0),(6000,-24)])
@snd('note',-33,1)
def _(): f=330; return dry(strike(f*np.array([1,2.004,3.01,4.03]),np.array([1.1,.6,.3,.15]),1.2,.0025,-1.6,0),.3,.15)
# warnings: heard at once, bearable for an hour. two notes of a dull bar behind a panel, not a siren
def horn_(f,d,k=1.): t=T(d); x=sum(np.sin(2*np.pi*f*h*t+rnd(0,1))/h**1.55 for h in(1,2,3,4,5)); return x*env(d,.012,None,.05)*k
@snd('caution',-30,1,win=.4)
def _():
    o=zeros(1.0)
    for i in(0,1): add(o,horn_(587.3,.15),i*.46); add(o,horn_(440,.20),.17+i*.46)
    return dry(lp(o,2600),.18,.14,3.)
@snd('warn',-28,1,win=.4)
def _():
    o=zeros(.95)
    for i in range(3): add(o,horn_(493.9,.11)+.7*horn_(622.3,.11),i*.24)
    return dry(lp(o,2800),.18,.14,3.)
@snd('alarm',-25,1,win=.4)
def _():
    o=zeros(2.3)
    for i in range(4): t=T(.36); f=330+95*sm(t/.30); x=sum(np.sin(2*np.pi*np.cumsum(f*h)/SR)/h**1.25 for h in range(1,8))*env(.36,.03,None,.08); add(o,x,i*.55)
    return dry(eq(drive(o,.8),[(120,-14),(400,0),(1800,-3),(4000,-20),(9000,-44)]),.9,.25,14.,2600)
# ------------------------------------------------ hands on things
@snd('latch',-28,5)
def _(): o=zeros(.26); chatter(o,lambda:click(rnd(1500,2600),.016,.00018,6),.002,2,.012,.7); add(o,sheet(260,26,.2,40,16,.0008,-.6),.022,.55); add(o,thud(170,.04,1,.8,.0015),.022,.5); chatter(o,lambda:click(rnd(2200,3300),.008,.00016,5),.034,3,.009,.5,.5); return dry(o,.18,.12)
@snd('switch',-31,5)
def _(): o=zeros(.13); add(o,click(rnd(2100,2700),.006,.0002,5,.03),.001,.8); add(o,body([(380,.022),(760,.016),(1450,.010)],.06,.0010,-.5),.002,.7); add(o,click(rnd(2600,3300),.005,.0002,4,.03),.038,.35); return dry(o,.10,.10,2.)
@snd('press',-30,3,win=.2)
def _():
    # a valve opens on two bar and closes again
    o=zeros(1.5); add(o,click(1700,.008,.0004,5),.0,.35); x=pink(1.35); x=tvf(x,lambda f,t:band(f,1500-650*sm(t/1.1),3.0)+.25*band(f,420,2)); add(o,x/x.std()*.22*seg(1.35,(0,0),(.018,1),(.12,.55),(.7,.16),(1.35,0)),.004); add(o,thud(120,.05,1,.8,.003),1.12,.22); return dry(o,.25,.14)
@snd('tick',-34,4)
def _(): return dry(body([(900,.010),(1750,.007),(3100,.004)],.03,.0006,-.4),.06,.08,1.)
@snd('ratchet',-32,4)
def _(): o=zeros(.10); add(o,click(rnd(1900,2300),.010,.00022,6),0,.8); add(o,body([(410,.03),(980,.02)],.06,.0012,-.4),.001,.6); return dry(o,.14,.10)
@snd('rustle',-32,5,win=.2)
def _():
    d=.62; o=zeros(d); 
    for i in range(int(rnd(3,5))): w=rnd(.10,.20); x=bp(colored(w,.8),500,rnd(2800,4200),1); add(o,x/x.std()*env(w,w*.35,w,.03)*(1+.7*slow(w,45,1,False)),rnd(0,d-w-.05),rnd(.2,.42))
    grains(o,60,leaf,.02,d-.08,1.7); return dry(lp(o,6000,1),.12,.08)
@snd('cloth',-33,3,win=.2)
def _(): d=.75; x=bp(colored(d,.9),320,2600,1); return dry(x/x.std()*.3*seg(d,(0,0),(.1,.7),(.22,.25),(.42,1),(.75,0))*(1+.6*slow(d,30,1,False)),.12,.08)
@snd('harness',-29,3)
def _():
    o=zeros(.62); add(o,scuff(.14,500,3000,.03),0,.22)
    for t in(.10,.30): chatter(o,lambda:click(rnd(1700,2400),.012,.0002,6),t,3,.014,.6,.8); add(o,body([(290,.03),(620,.022),(1240,.014)],.08,.0010,-.4),t+.012,.6)
    return dry(o,.16,.10)
@snd('film',-33,3,win=.2)
def _():
    # thin plastic drawn over somebody: it does not hiss, it crackles, each fold snapping over
    d=1.35; o=zeros(d); snap=lambda:bp(white(.010),rnd(900,2400),rnd(3600,7600),1)*env(.010,.0004,rnd(.003,.009)); grains(o,240,snap,.02,d-.05,1.15,dens=[.2,1,.5,.9,.6,1,.4,.15]); x=bp(colored(d,.4),700,4200,1); o+=x/x.std()*.05*seg(d,(0,0),(.25,1),(.8,.6),(d,0)); return dry(lp(o,7600,1),.14,.08)
@snd('sip',-34,2,win=.2)
def _():
    o=zeros(.95); x=pink(.34); x=tvf(x,lambda f,t:band(f,900+900*t/.34,1.8)); add(o,x/x.std()*.2*seg(.34,(0,0),(.08,.8),(.25,1),(.34,0)),.02); add(o,body([(190,.05),(430,.04),(820,.02)],.12,.006,-.6),.60,.5); add(o,drop(380),.62,.12); return lp(o,3800,1)
@snd('tool',-31,4)
def _(): o=zeros(.32); chatter(o,lambda:click(rnd(1300,1900),.05,.0002,6,.14),.0,2,.05,.6,.7); add(o,sheet(330,20,.22,40,14,.0007,-.5),.004,.35); return dry(o,.2,.12)
@snd('repair',-29,2,win=.4)
def _():
    # a ratchet wrench: two turns, a tap, a turn
    o=zeros(1.6)
    for a,n,g in((.0,7,.024),(.42,8,.023),(1.12,9,.021)): t=a; [add(o,click(rnd(1700,2100),.010,.0002,6),a+i*g+rnd(0,.003),.55+.3*i/n) for i in range(n)]; add(o,scuff(.2,300,1500,.04),a,.08)
    add(o,sheet(310,24,.35,26,9,.0004,-.5),.86,.8); return dry(o,.24,.14)
@snd('hook',-27,2)
def _(): o=zeros(.42); add(o,heavy(150,.38,.0010,30,22,10),.0,.8); add(o,thud(88,.10,1,.8,.002),0,.7); chatter(o,lambda:click(1500,.02,.0002,6),.05,3,.03,.6,.3); return dry(o,.25,.13)
@snd('stop',-29,3)
def _(): o=zeros(.26); add(o,thud(105,.07,1,.8,.004),0,.9); add(o,body([(180,.06),(320,.05),(560,.03),(900,.018)],.16,.0030,-.6),0,.7); add(o,click(1500,.008,.0004,4),.012,.10); return dry(o,.16,.10)
@snd('clunk',-24,4)
def _(): o=zeros(.52); add(o,heavy(96,.48,.0014,40,18,8),.0,.9); add(o,thud(64,.13,1,.75,.003),0,.9); chatter(o,lambda:click(rnd(1200,1800),.014,.0003,6),.022,2,.03,.6,.30); return dry(o,.30,.14)
@snd('bump',-22,3)
def _(): o=zeros(.42); add(o,thud(66,.14,1,.7,.005),0,1.); add(o,heavy(130,.3,.004,24,26,14),.0,.5); chatter(o,lambda:body([(300,.03),(700,.02),(1300,.01)],.06,.0012),.03,4,.04,.7,.3); return dry(o,.2,.12)
@snd('crash',-15,3,win=.2)
def _():
    o=zeros(1.7); add(o,thud(58,.28,1,.65,.004),0,1.1); add(o,heavy(74,1.2,.0010,70,8,5,-.45),0,1.); x=pink(.7); add(o,x*.25*env(.7,.004,.6),0)
    grains(o,90,lambda:sheet(rnd(400,1600),14,rnd(.05,.2),rnd(20,60),12,.0002,-.4)*.6,.02,1.1,1.1,dens=[1,.6,.35,.2,.1,.05]); grains(o,120,stone,.05,1.4,1.2,dens=[1,.7,.4,.2,.1]); return dry(drive(norm(o)*1.5,1.1),.5,.16,8)
# ------------------------------------------------ doors
@snd('door',-28,3,win=.2)
def _():
    # a cabin door: the bolt lets go, a leaf on rollers, the leaf in its rubber
    o=zeros(.95); chatter(o,lambda:click(rnd(1500,2100),.012,.0003,6),.0,2,.014,.6,.5); m=motor(.62,lambda t:22+16*np.sin(np.pi*np.clip(t/.62,0,1))**.6,7,4,700,.28)*seg(.62,(0,0),(.05,1),(.5,.9),(.62,0)); add(o,m,.03,.42); add(o,lp(brown(.6),420)*.3*seg(.6,(0,0),(.08,1),(.5,.8),(.6,0)),.03,.6); add(o,thud(82,.11,1,.75,.005),.64,.9); add(o,body([(160,.06),(290,.05),(520,.03)],.2,.004,-.6),.64,.5); return dry(o,.26,.14)
@snd('hinge',-33,4,win=.2)
def _():
    # stick and slip: the pin holds, gives, holds. the leaf is what one hears
    d=rnd(.9,1.3); o=zeros(d+.1); t=.03; F=np.array([155,235,340,520,790,1210])*rnd(.9,1.1); q=np.array([.05,.045,.035,.03,.02,.012]); r=rnd(20,30)
    while t<d: add(o,strike(F*(1+.05*np.sin(t*4)),q,.09,rnd(.0008,.002),-.35,.6),t,rnd(.4,1)*np.sin(np.pi*min(1,t/d))**.5); t+=rnd(.7,1.4)/(r*(1+.5*np.sin(t*3)))
    add(o,scuff(d,240,1400,.2),0,.10); return dry(lp(o,2600,1),.25,.14)
@snd('creak',-36,5,win=.2)
def _():
    d=rnd(.6,1.4); o=zeros(d+.15); t=.02; f=rnd(120,230); F=f*np.array([1,1.6,2.3,3.5,5.1]); q=np.array([.06,.05,.04,.025,.015]); r=rnd(28,46); s=rnd(-.35,.35)
    while t<d: add(o,strike(F*(1+s*t/d*.4),q,.1,.0014,-.5,.4),t,rnd(.5,1)*np.sin(np.pi*min(1,t/d))**.8); t+=rnd(.85,1.2)/(r*(1+s*t/d))
    return dry(lp(o,1900,1),.35,.18,5)
@snd('cardoor',-22,3)
def _(): o=zeros(.5); add(o,thud(72,.13,1,.75,.004),.012,1.); add(o,sheet(140,40,.32,30,14,.0022,-.65),.012,.8); chatter(o,lambda:click(rnd(1500,2100),.014,.0003,6),.0,2,.020,.7,.45); grains(o,10,lambda:body([(420,.02),(900,.014)],.04,.001),.03,.2,1.4); return dry(o,.14,.09)
@snd('cardooropen',-28,2)
def _(): o=zeros(.42); chatter(o,lambda:click(rnd(1300,1800),.02,.0003,6),.0,2,.028,.8,.8); add(o,sheet(170,26,.25,40,16,.0014,-.6),.034,.5); add(o,scuff(.25,200,900,.05),.08,.10); return dry(o,.14,.09)
@snd('hatch',-23,2,win=.2)
def _():
    # pressure lets go, dogs turn, a round lid swings and lands in its seal
    o=zeros(2.0); x=pink(.8); x=tvf(x,lambda f,t:band(f,1300-700*sm(t/.7),2.6)); add(o,x/x.std()*.13*env(.8,.02,.8,.1),.0); add(o,heavy(180,.3,.0010,26,30,12),.0,.45); add(o,motor(1.0,lambda t:15+8*np.sin(np.pi*np.clip(t,0,1)),9,4,560,.30)*seg(1.,(0,0),(.12,1),(.85,.8),(1.,0)),.22,.42); add(o,heavy(62,.7,.0025,46,12,7),1.28,1.); add(o,thud(48,.20,1,.75,.005),1.28,1.); return dry(o,.45,.17,7)
@snd('blast',-17,1,win=.4)
def _():
    # forty tonnes of door on a track
    d=4.6; o=zeros(d); m=lp(brown(3.5),190)*seg(3.5,(0,0),(.4,1),(3.1,1),(3.5,0)); add(o,m,.05,.55); add(o,motor(3.5,lambda t:9+5*np.minimum(1,t/.8),11,5,420,.4)*seg(3.5,(0,0),(.4,1),(3.1,.9),(3.5,0)),.05,.55)
    for t in np.arange(.3,3.4,.37): add(o,heavy(rnd(110,140),.4,.003,24,20,10),t+rnd(-.03,.03),rnd(.12,.25))
    add(o,heavy(38,1.0,.004,70,7,5),3.62,1.3); add(o,thud(34,.42,1,.8,.006),3.62,1.5); return dry(o,1.1,.22,18,2600)
@snd('lattice',-29,1,win=.4)
def _(): 
    o=zeros(1.95); add(o,motor(1.6,lambda t:18+0*t,8,4,520,.3)*seg(1.6,(0,0),(.1,1),(1.5,1),(1.6,0)),.02,.30)
    for i in range(9): add(o,sheet(rnd(480,560)*(1-.02*i),24,.16,36,14,.0005,-.4),.08+i*.17+rnd(-.008,.008),.65-.02*i)
    add(o,heavy(120,.3,.0016,24,24,12),1.62,.7); return dry(o,.35,.16,6)
@snd('gear',-24,1,win=.4)
def _():
    o=zeros(3.1); add(o,motor(2.45,lambda t:26+6*np.sin(np.pi*t/2.45),9,5,760,.34)*seg(2.45,(0,0),(.12,1),(2.3,.95),(2.45,0)),.0,.55); x=lp(brown(2.4),260)*seg(2.4,(0,0),(.2,1),(2.4,.7)); add(o,x,.0,.4); add(o,heavy(70,.55,.002,40,14,8),2.48,1.); add(o,thud(56,.18,1,.75,.004),2.48,1.1); return dry(o,.25,.14)
@snd('press2',-32,2,win=.2)
def _(): o=zeros(2.6); x=pink(2.5); x=tvf(x,lambda f,t:band(f,1100-450*sm(t/2),3.0)); add(o,x/x.std()*.2*seg(2.5,(0,0),(.15,1),(1.2,.45),(2.5,0)),0); return dry(o,.3,.12)
# ------------------------------------------------ what follows runs as long as somebody wants: a start, a middle that repeats, an end
@snd('servo_l',-37,1,win=.4,loop=True)
def _(): return seam(motor(2.6,lambda t:24+0*t,9,4,640,.30,.002),.3)
@snd('servo_e',-35,2)
def _(): o=zeros(.16); add(o,body([(210,.04),(460,.03),(980,.016)],.1,.0022,-.6),0); add(o,click(1500,.008,.0004,4),.004,.12); return dry(o,.12,.10)
@snd('pump_l',-31,1,win=.4,loop=True)
def _(): 
    d=2.8; t=T(d); x=motor(d,lambda t:16+0*t,6,4,520,.25,.001); th=lp(brown(d),320)*(.55+.45*np.sin(2*np.pi*8*t)**2); fl=tvf(pink(d),lambda f,t:band(f,620,2.2))*.35; return seam(x*.5+th*.5+fl*.35,.3)
@snd('flow_l',-34,1,win=.4,loop=True,st=True)
def _(): 
    def f(): d=4.2; o=tvf(pink(d),lambda f,t:band(f,520,2.6)+.35*band(f,1700,1.6))*.4; grains(o,260,lambda:drop(rnd(320,1500)),0,d,1.7,True); return seam(o,.4)
    a=wide(f); return a
# ------------------------------------------------ ships
@snd('mate',-17,1,win=.2)
def _(): o=zeros(1.9); add(o,thud(40,.55,1,.75,.006),0,1.4); add(o,heavy(52,1.5,.0020,80,6,4.4,-.7),0,1.); chatter(o,lambda:sheet(420,22,.2,30,12,.0004)*.5,.05,4,.05,.7,.5); add(o,lp(brown(1.4),200)*env(1.4,.01,1.2),0,.35); return dry(o,.7,.2,9,3000)
@snd('contact',-19,2,win=.2)
def _(): o=zeros(1.5); add(o,thud(48,.40,1,.75,.005),0,1.2); add(o,heavy(64,1.1,.0014,60,8,5.5,-.65),0,.9); chatter(o,lambda:heavy(210,.25,.0010,24,24,11)*.6,.16,4,.21,.75,.5); return dry(o,.55,.18,7,3200)
@snd('dock',-17,1,win=.2)
def _():
    # soft capture, a ring of eight latches running round, the seal taking pressure
    o=zeros(3.9); add(o,thud(46,.45,1,.75,.005),0,1.3); add(o,heavy(58,1.2,.0016,70,7,5,-.65),0,1.)
    for i in range(8): t=.72+i*.112+rnd(-.006,.006); add(o,heavy(rnd(170,190)+i*5,.22,.0009,24,30,12),t,.45); chatter(o,lambda:click(rnd(1500,2000),.012,.0002,6),t,2,.012,.6,.20)
    x=pink(1.9); x=tvf(x,lambda f,t:band(f,1200-600*sm(t/1.7),2.8)); add(o,x/x.std()*.075*seg(1.9,(0,0),(.1,1),(1.9,0)),1.85); add(o,heavy(82,.6,.003,30,16,9),3.2,.5); return dry(o,.6,.18,8,3400)
@snd('clamps',-23,1,win=.2)
def _():
    o=zeros(1.2)
    for i in range(4): t=i*.085+(.09 if i>1 else 0); add(o,heavy(rnd(110,150),.4,.0010,34,18,9),t,.8); add(o,thud(78,.09,1,.8,.002),t,.5)
    add(o,lp(brown(.7),260)*env(.7,.01,.5),.30,.35); return dry(o,.5,.18,8)
@snd('boltbang',-15,1,win=.2)
def _(): o=zeros(1.7); add(o,thud(50,.30,1,.6,.0012),0,1.5); add(o,heavy(88,.8,.0008,46,16,11,-.55),0,1.); x=white(.12); add(o,lp(x,3500)*env(.12,.0004,.05),0,.55); x=pink(1.2); add(o,tvf(x,lambda f,t:band(f,900-400*t,2.6))*.10*env(1.2,.02,1.1),.06); return dry(drive(norm(o)*1.4,1.2),.6,.18,10,3600)
@snd('softland',-20,2,win=.2)
def _(): 
    o=zeros(1.6); add(o,thud(54,.26,1,.7,.008),0,1.2); add(o,heavy(92,.6,.004,40,14,9),0,.7); x=lp(brown(.9),700)*env(.9,.03,.8); add(o,x,.03,.3); add(o,thud(66,.16,1,.8,.012),.42,.4); grains(o,46,lambda:crumb(700,3600),.05,1.2,1.4,dens=[1,.6,.3,.1]); grains(o,10,lambda:body([(380,.03),(820,.02)],.05,.001),.1,.9,1.3); return dry(o,.3,.12)
@snd('ignite',-15,2,win=.4)
def _(): d=2.4; x=lp(brown(d),900,1); x=tvf(x,lambda f,t:1/(1+(np.maximum(f,20)/(140+520*np.exp(-t/.25)))**1.6))*seg(d,(0,0),(.05,1.5),(.35,1),(1.2,.7),(2.4,0)); add(x,thud(38,.5,1,.8,.01),.02,1.3); grains(x,60,lambda:lp(white(.02),1200)*env(.02,.001,.015)*1.4,.05,1.4,1.1); return room(drive(norm(x)*1.6,1.1),.6,.12,9,2600,False)
@snd('shut',-22,1,win=.4)
def _():
    d=1.7; x=tvf(brown(d),lambda f,t:1/(1+(np.maximum(f,20)/(60+500*np.exp(-t/.12)))**2))*env(d,.004,1.1); add(x,heavy(90,.6,.002,30,16,9),.16,.10); grains(x,14,lambda:body([(700,.03),(1500,.02)],.05,.0004),.4,1.5,1.4); return dry(x,.35,.14)
@snd('rcs',-27,3,win=.2)
def _(): d=.34; x=tvf(pink(d),lambda f,t:band(f,700,3.2)+.4*band(f,150,2)); o=x/x.std()*.25*seg(d,(0,0),(.008,1),(.12,.7),(.34,0)); add(o,thud(70,.07,1,.8,.004),0,.8); return dry(o,.16,.12)
@snd('spool',-19,1,win=.4,pack='ship')
def _():
    # thirty segments a ring come up one after another; air that thinks about moving
    d=8.2; t=T(d); k=sm(t/5.5); o=tvf(brown(d),lambda f,t:1/(1+(np.maximum(f,20)/(90+420*sm(t/5.5)))**2))*(.2+.8*k)*.6; ph=2*np.pi*np.cumsum(26+34*k)/SR; o+=sum(np.sin(h*ph+rnd(0,6))/h**1.3 for h in range(1,7))*.34*k*(1+.25*np.sin(2*np.pi*np.cumsum(3+9*k)/SR))
    for i in range(30): add(o,heavy(rnd(120,160)*(1+.012*i),.3,.0012,18,26,12),.3+5.2*(i/30)**.8+rnd(-.02,.02),.10+.10*i/30)
    return dry(o*seg(d,(0,0),(.4,1),(6.6,1),(8.2,0)),.9,.2,16,2400)
@snd('spooldown',-21,1,win=.4,pack='ship')
def _(): d=6.6; t=T(d); k=np.exp(-t/2.2); o=tvf(brown(d),lambda f,t:1/(1+(np.maximum(f,20)/(60+520*np.exp(-t/1.8)))**2))*(.15+k)*.7; ph=2*np.pi*np.cumsum(12+50*k)/SR; o+=sum(np.sin(h*ph+rnd(0,6))/h**1.4 for h in range(1,6))*.3*k; return dry(o*seg(d,(0,0),(.06,1),(5.2,.8),(6.6,0)),.8,.2,16,2400)
@snd('pulse',-15,1,win=.4,pack='ship',st=True)
def _():
    d=4.6; o=zeros(d); add(o,thud(44,1.5,1,.45,.012),.02,1.8); add(o,lp(brown(2.8),170)*env(2.8,.03,2.6),0,.9); 
    def sh(): x=tvf(pink(d),lambda f,t:band(f,900*np.exp(-t/2.6)+180,2.0)); return x*.12*seg(d,(0,0),(.35,1),(1.4,.5),(d,0))
    return room(o,1.6,.2,24,1800,True,d)+np.stack([sh(),sh()])
@snd('podpower',-26,1,win=.4)
def _(): 
    o=zeros(1.9); t=T(1.6); k=sm(t/1.1); ph=2*np.pi*np.cumsum(30+30*k)/SR; add(o,sum(np.sin(h*ph)/h**1.5 for h in range(1,6))*.5*seg(1.6,(0,0),(.4,.8),(1.2,.6),(1.6,0)),0); add(o,lp(brown(1.6),400)*seg(1.6,(0,0),(.6,1),(1.6,0)),0,.25); chatter(o,lambda:heavy(200,.2,.001,20,30,14),.02,2,.09,.8,.5)
    for t0,f in((1.18,392),(1.32,523.3)): add(o,strike(np.array([f,2*f,3*f]),np.array([.3,.14,.06]),.4,.002,-1.7,0),t0,.35)
    return dry(o,.22,.14)
@snd('power',-28,1,win=.4)
def _(): 
    o=zeros(2.1); chatter(o,lambda:heavy(150,.25,.001,24,26,12),.0,2,.12,.8,.7); t=T(1.9); ph=2*np.pi*np.cumsum(50+0*t)/SR; add(o,(np.sin(2*ph)+.5*np.sin(4*ph)+.25*np.sin(6*ph))*.16*seg(1.9,(0,0),(.12,1),(1.0,.8),(1.9,0)),.05); add(o,lp(brown(1.8),600)*seg(1.8,(0,0),(.9,1),(1.8,0)),.1,.22)
    for i,f in enumerate((329.6,440,523.3)): add(o,strike(np.array([f,2*f,3*f]),np.array([.25,.12,.05]),.35,.002,-1.8,0),.62+i*.2,.28)
    return dry(o,.25,.14)
@snd('boot',-36,1,win=.4)
def _():
    o=zeros(.9)
    for i,t in enumerate((0,.075,.17,.33)): add(o,body([(740,.03),(1480,.02)],.06,.0010,-.8),t,.4)
    add(o,lp(brown(.7),900)*seg(.7,(0,0),(.3,1),(.7,0)),.1,.12); return dry(o,.1,.1,2)
@snd('scan',-37,1,win=.4)
def _(): d=1.5; t=T(d); x=tvf(pink(d),lambda f,t:band(f,260*2**(1.7*np.clip(t/1.3,0,1)),.55)); o=x/x.std()*.2*seg(d,(0,0),(.2,1),(1.2,.8),(1.5,0)); [add(o,body([(520*2**(i/9),.02)],.04,.0014),i*.14,.10) for i in range(9)]; return dry(o,.2,.14)
@snd('fuel',-30,1,win=.4,pack='ship')
def _(): d=9.6; t=T(d); o=tvf(brown(d),lambda f,t:band(f,300+340*np.clip(t/9,0,1),2.4)*3+.6/(1+(np.maximum(f,20)/200)**2)); grains(o,240,lambda:drop(rnd(260,900)),.2,9.2,1.7); chatter(o,lambda:heavy(150,.3,.001,24,24,12),.0,2,.08,.8,1.2); return dry(o*seg(d,(0,.2),(.5,1),(8.8,1),(9.6,0)),.25,.12)
@snd('heart',-32,1)
def _(): o=zeros(.55); add(o,thud(56,.11,1,.75,.010),0,1.); add(o,lp(white(.06),220)*env(.06,.008,.05),0,.6); add(o,thud(64,.08,1,.75,.008),.21,.65); return lp(o,300)
# ------------------------------------------------ pods, hypersleep
@snd('podhiss',-29,1,win=.2)
def _(): d=1.8; x=tvf(pink(d),lambda f,t:band(f,1900*np.exp(-t/.9)+500,2.6)); o=x/x.std()*.2*env(d,.012,1.6,.1); add(o,thud(84,.12,1,.75,.004),0,.7); return dry(o,.25,.14)
@snd('podlid',-31,1,win=.4)
def _():
    o=zeros(3.7); add(o,motor(3.3,lambda t:17+7*np.sin(np.pi*t/3.3),9,4,480,.26)*seg(3.3,(0,0),(.6,1),(2.8,.9),(3.3,0)),.05,.5); add(o,lp(brown(3.3),300)*seg(3.3,(0,0),(.7,1),(2.7,1),(3.3,0)),.05,.32)
    for i in range(9): add(o,body([(330,.03),(720,.02),(1400,.01)],.06,.0012),.4+i*.33+rnd(-.03,.03),.12)
    add(o,thud(76,.10,1,.8,.006),3.3,.5); return dry(o,.25,.14)
@snd('podbar',-34,1,win=.4)
def _(): o=zeros(3.6); add(o,motor(3.3,lambda t:30+0*t,8,4,620,.26)*seg(3.3,(0,0),(.2,1),(3.1,1),(3.3,0)),0,.5); [add(o,click(rnd(1300,1700),.007,.0004,4),.2+i*.22+rnd(-.01,.01),.07) for i in range(14)]; add(o,body([(240,.05),(520,.03)],.1,.002),3.3,.5); return dry(o,.2,.12)
@snd('podvac',-31,1,win=.4)
def _(): d=3.1; t=T(d); k=np.clip(t/2.6,0,1); o=motor(d,lambda t:14+10*np.clip(t/2.6,0,1),6,4,460,.25)*.4; x=tvf(pink(d),lambda f,t:band(f,500+900*np.clip(t/2.6,0,1),2.2)); o+=x/x.std()*.09*(.4+.6*k); return dry(o*seg(d,(0,0),(.25,1),(2.7,1),(3.1,0)),.2,.12)
@snd('poddoor',-27,1,win=.4)
def _():
    # a plug door: the seal lets go, rollers, the motor under load, the rubber takes it again
    o=zeros(2.4); add(o,thud(92,.09,1,.8,.004),.0,.6); x=pink(.4); add(o,tvf(x,lambda f,t:band(f,1200,2.4))*.14*env(.4,.006,.3),0); add(o,motor(1.75,lambda t:19+7*np.sin(np.pi*t/1.75),9,5,560,.32)*seg(1.75,(0,0),(.15,1),(1.55,.9),(1.75,0)),.10,.5); add(o,lp(brown(1.75),420)*seg(1.75,(0,0),(.2,1),(1.5,1),(1.75,0)),.1,.34)
    for i in range(6): add(o,body([(300,.03),(640,.02),(1250,.01)],.06,.0012),.25+i*.25+rnd(-.02,.02),.16)
    add(o,thud(70,.14,1,.75,.006),1.86,1.); add(o,heavy(110,.4,.003,30,20,11),1.86,.5); return dry(o,.22,.13)
# ------------------------------------------------ out of doors
@snd('starter',-25,1,win=.4,pack='farm')
def _():
    o=zeros(1.05); t=T(.95); f=11.5+1.2*slow(.95,5,1,False); ph=np.cumsum(f)/SR; x=motor(.95,lambda t:f*9,3,4,900,.5)*(.55+.45*np.cos(2*np.pi*ph)); add(o,x*seg(.95,(0,0),(.03,1),(.9,1),(.95,0)),.02,.7); th=np.maximum(0,np.cos(2*np.pi*ph))**4*np.sin(2*np.pi*70*t); add(o,th*seg(.95,(0,.3),(.05,1),(.95,1)),.02,.55); chatter(o,lambda:click(1300,.02,.0004,5),0,2,.03,.7,.5); return dry(o,.12,.08)
@snd('horn',-19,1,win=.4,pack='farm')
def _():
    # two diaphragms a third apart behind a grille, pressed twice
    def h(d): t=T(d); on=np.minimum(1,t/.018)*np.clip((d-t)/.04,0,1); return sum(sum(np.sin(2*np.pi*f*k*t*(1-.012*np.exp(-t/.03))+rnd(0,6))*a for k,a in enumerate((.5,.9,.75,.5,.32,.2,.12,.07),1)) for f in(340,428))*on
    o=zeros(1.3); add(o,h(.42),0); add(o,h(.30),.60); return room(eq(drive(o*.35,1.3),[(200,-14),(450,0),(1900,0),(3500,-14),(8000,-40)]),.7,.16,30,2600,False)
@snd('caw',-27,3,win=.2,pack='farm')
def _():
    # a crow: two cords that do not agree in a wide dry throat
    d=rnd(.30,.42); t=T(d); f0=(430+rnd(-30,30))*(1+.10*np.sin(np.pi*np.minimum(1,t/d*1.15))-.16*t/d)*(1+.03*slow(d,70,1,False)); ph=np.cumsum(f0)/SR; p=np.mod(ph,1); src=np.where(p<.32,np.sin(np.pi*p/.32)**2,0)-.18; sub=.5+.5*np.sign(np.sin(np.pi*ph))*np.clip(slow(d,24,1,False)+.4,0,1)*.6; src=src*sub+white(d)*.16*(.3+src.clip(0)); x=reson(src,[(1150,240,1.),(1720,320,.8),(2650,520,.45),(3900,900,.2)]); return room(x*seg(d,(0,0),(.03,1),(d*.75,.9),(d,0)),1.1,.10,40,3000,False)
@snd('flap',-32,3,win=.2,pack='farm')
def _():
    o=zeros(1.15); t=0
    for i in range(6): d=.10; x=bp(colored(d,1.1),140,1500,1); add(o,x/x.std()*env(d,.035,.09,.02),t,.3*(1-.12*i)*(.8 if i%2 else 1.)); grains(o,5,leaf,t+.02,t+.08,1.8); t+=.165+.004*i
    return o
@snd('thunder',-15,2,win=.4,pack='farm',st=True)
def _():
    d=7.5; o=zeros(d); t=.02
    # one channel, heard first where it is near, then from kilometres of it
    for i in range(70): k=i/70; t0=.02+5.0*k**1.7+rnd(0,.12); w=rnd(.05,.28)*(1+2.5*k); add(o,lp(white(w*2.4),max(70,1500*np.exp(-t0/.55)+130),1)*env(w*2.4,.004+.05*k,w*2),t0,rnd(.4,1.)*(1-.75*k))
    o=tvf(o,lambda f,t:1/(1+(np.maximum(f,20)/(110+2200*np.exp(-t/.35)))**1.7)); return room(o,2.2,.35,140,900,True,d)
@snd('icecrack',-20,4,win=.2,pack='farm')
def _():
    # a sheet of ice carries high notes faster than low ones: a crack far off arrives as a falling note
    o=zeros(1.5); add(o,lp(white(.02),6000)*env(.02,.0002,.008),0,1.); F=plate(300,40); add(o,strike(F,damp_(F,16,8),.6,.0004,-.5),0,.6); f=np.geomspace(3800,140,34); 
    for i,q in enumerate(f): add(o,np.sin(2*np.pi*q*T(.05))*np.hanning(N(.05)),.02+.0009*(4000/q)**1.35,.10*(q/600)**.25)
    grains(o,30,lambda:crumb(1200,5200),0,.4,1.3,dens=[1,.4,.1]); add(o,thud(58,.4,1,.7,.004),.01,.6); return room(o,1.3,.22,50,2600,False)
@snd('splash',-18,2,win=.2,pack='farm',st=True)
def _():
    d=2.6
    def f():
        o=zeros(d); add(o,lp(white(.25),500)*env(.25,.006,.2),0,.9); x=tvf(pink(1.6),lambda f,t:band(f,1500*np.exp(-t/.5)+420,2.6)); add(o,x/x.std()*.4*seg(1.6,(0,0),(.05,1),(.4,.5),(1.6,0)),.02); grains(o,260,drop,.05,2.3,1.2,dens=[.4,1,.8,.5,.3,.18,.1,.05]); grains(o,150,lambda:crumb(2000,6500),.1,1.8,1.5,dens=[.5,1,.6,.3,.1]); return o
    a=wide(f); add(a[0],thud(60,.25,1,.6,.01),0,1.); add(a[1],thud(60,.25,1,.6,.01),0,1.); return a
@snd('cryo',-30,1,win=.4,pack='ship')
def _(): d=4.2; x=tvf(pink(d),lambda f,t:band(f,1500-900*np.clip(t/3.6,0,1),2.6)); o=x/x.std()*.2*seg(d,(0,0),(.3,1),(3.0,.4),(4.2,0)); grains(o,40,lambda:crumb(1500,4200),.4,3.8,1.6); add(o,motor(3.6,lambda t:12+0*t,6,3,380,.2)*seg(3.6,(0,0),(.4,1),(3.6,0)),0,.25); return dry(o,.3,.14)
@snd('applause',-26,1,win=.4,pack='deep',st=True)
def _():
    def f(): d=3.4; o=zeros(d); [grains(o,1,lambda:bp(white(.02),500,rnd(1500,3600),1)*env(.02,.0008,rnd(.008,.018)),t,t+.001,2.) for p in range(26) for t in np.arange(rnd(0,.5),3.0,rnd(.17,.26))]; return o*seg(d,(0,.2),(.5,1),(2.4,.8),(3.4,0))
    a=wide(f); return np.stack([dry(a[0],.6,.2,12)[:N(3.4)],dry(a[1],.6,.2,12)[:N(3.4)]])
