"""Sounds of the worlds below: a boat of thin steel under water, a car in a cave, tools, bells, stone, water and the odd clock"""
from beds import *
from things import snd
D=lambda name,lev,n=1,**k:snd(name,lev,n,'deep',**{'win':.2,**k})
def hull(f0,d,w=.0012,n=40,a=7,b=6): """a boat rings longer than anything on land, and only in its low notes""" ; return heavy(f0,d,w,n,a,b)
def under(x,f=2600): return lp(x,f,1)
@D('ping',-30,1,win=.4)
def _():
    # the sounder: a short push of two notes, and the sea bed handing it back for two seconds
    t=T(.16); o=zeros(2.6); x=(np.sin(2*np.pi*560*t)+.35*np.sin(2*np.pi*842*t)+.15*np.sin(2*np.pi*1120*t))*np.minimum(1,t/.006)*np.exp(-t/.05); add(o,x,0); r=white(2.2); c=np.convolve(x,np.ones(1)); y=fftconvolve(r*np.exp(-T(2.2)/.5)*np.minimum(1,T(2.2)/.05),c)[:N(2.2)]; add(o,y/np.abs(y).max()*.16,.08); return under(o,2200)
@D('echo',-37,2)
def _(): t=T(.14); x=(np.sin(2*np.pi*556*t)+.2*np.sin(2*np.pi*838*t))*np.sin(np.pi*np.minimum(1,t/.14))**2; o=zeros(.9); add(o,x,0); y=fftconvolve(white(.7)*np.exp(-T(.7)/.18),x)[:N(.7)]; add(o,y/np.abs(y).max()*.35,.03); return under(o,1500)
@D('flash',-26,1)
def _(): o=zeros(.7); add(o,body([(900,.02),(1800,.012),(3200,.006)],.05,.0004),0,.6); add(o,thud(78,.10,1,.7,.003),0,.7); t=T(.5); add(o,np.sin(2*np.pi*np.cumsum(900+700*np.exp(-t/.05)+300*t)/SR)*.05*np.exp(-t/.16),.02); grains(o,30,lambda:drop(rnd(500,1500)),.03,.5,1.5,dens=[1,.4,.1]); return under(o,4200)
@D('thumper',-15,1)
def _(): o=zeros(1.9); add(o,thud(44,.8,1,.55,.004),0,1.8); add(o,lp(brown(1.4),240)*env(1.4,.004,1.1),0,.7); add(o,hull(70,.9,.0014),.004,.5); return drive(norm(o)*1.4,.9)
@D('arc',-22,2)
def _():
    # a spark that cannot decide where to stand
    d=.75; o=zeros(d); t=0
    while t<.5: w=rnd(.004,.02); add(o,lp(white(w),rnd(2200,5200),1)*env(w,.0003,w*.8),t,rnd(.3,1)*np.exp(-t/.35)); t+=rnd(.004,.035)
    q=T(.6); b=np.sign(np.sin(2*np.pi*100*q))*(np.abs(np.sin(2*np.pi*100*q))**4); add(o,lp(b*white(.6),2600,1)*np.exp(-q/.16),0,.35); add(o,thud(90,.12,1,.7,.002),0,.6); return dry(o,.2,.12)
@D('spike',-20,2)
def _(): o=zeros(.55); add(o,thud(88,.12,1,.7,.0015),0,.9); add(o,heavy(240,.35,.0003,34,20,9,-.4),0,.7); add(o,lp(pink(.28),2600)*env(.28,.002,.2),0,.3); return dry(o,.25,.12)
@D('stick',-26,2)
def _(): o=zeros(.4); add(o,body([(210,.07),(390,.05),(720,.03),(1300,.016)],.2,.0008,-.4),0,.9); chatter(o,lambda:stone(),.004,4,.01,.7,.4); return dry(o,.2,.12)
@D('clink',-32,3)
def _(): F=bar(rnd(980,1160),4)*np.array([1,1.01,.99,1.02]); o=zeros(.7); add(o,strike(F,np.array([.40,.20,.10,.05]),.6,.0006,-.9),0,.6); add(o,body([(420,.03),(760,.02)],.08,.001),0,.5); return dry(o,.35,.14)
@D('decoy',-27)
def _(): o=zeros(.7); add(o,body([(180,.05),(360,.04),(640,.02)],.12,.0016),0,.8); add(o,tvf(pink(.5),lambda f,t:band(f,700,2.4))*.25*env(.5,.02,.4),.02); grains(o,40,lambda:drop(rnd(400,1300)),.04,.6,1.5,dens=[1,.5,.2]); return under(o,3600)
def bell_(f0,d,q=1.,hum=.5): R_=np.array([.5,1,1.19,1.5,2,2.52,3.01,4.1,5.4]); A=np.array([hum,.8,.55,.35,.8,.3,.22,.14,.08]); T6=np.array([1,.8,.55,.45,.40,.25,.2,.12,.08])*d*q; return strike(f0*R_,T6,d,.0009,0,.2,A*rnd(.85,1.1,9))
@D('bell',-32)
def _(): return dry(bell_(440,1.4),.6,.16)
@D('shipbell',-27,1,win=.4)
def _(): return fade(dry(bell_(523,3.6,1.,.35),.9,.18),.0003,.3)
@D('chime',-34,5)
def _(): f=pick([293.7,329.6,392,440,523.3]); return fade(strike(f*np.array([1,2.756,5.404]),np.array([2.2,.8,.3]),2.6,.0020,-1.2,0),.0005,.3)
@D('cowbell',-23,2)
def _():
    # folded sheet, soldered: two notes that do not belong together
    f=196*rnd(.98,1.02); F=f*np.array([1,1.48,2.05,2.71,3.36,4.1,5.2]); o=strike(F,np.array([.9,.7,.4,.3,.2,.14,.09]),1.5,.0009,0,.3,np.array([1,.8,.35,.3,.2,.14,.08])); add(o,body([(620,.03),(1250,.02)],.06,.0006),0,.4); return dry(o,.4,.12)
@D('lastwind',-24,1,win=.4)
def _(): d=2.0; t=T(d); k=np.clip(t/1.6,0,1); o=motor(d,lambda t:10+34*np.clip(t/1.6,0,1)**1.4,7,5,620,.3)*(.3+.7*k); add(o,lp(brown(d),380)*(.2+k),0,.35); return dry(o*seg(d,(0,0),(.1,1),(1.7,1),(d,0)),.3,.14)
@D('last',-13,1,win=.4)
def _(): 
    o=zeros(4.6); add(o,thud(36,2.2,1,.55,.005),0,2.2); add(o,lp(brown(3.6),320)*env(3.6,.004,3.),0,1.); add(o,hull(46,2.6,.0016,60,4,4),0,.7)
    for f in(110,138.6,165): add(o,fade(strike(f*np.array([1,2,3,4.1]),np.array([3.4,1.8,1.,.5]),3.8,.003,-1.2,0)),.01,.35)
    return drive(norm(o)*1.5,1.)
@D('hit',-18,3)
def _(): o=zeros(1.5); add(o,hull(98,1.4,.0008,54,6,6),0,1.); add(o,thud(66,.22,1,.65,.002),0,1.); chatter(o,lambda:body([(420,.03),(900,.02)],.05,.0006),.03,4,.05,.7,.3); return dry(under(o,3200),.4,.15)
@D('scrape',-26,2)
def _(): d=.9; e=white(d)*(1+1.2*np.abs(slow(d,40,1,False))); F=plate(230,16); x=reson(e,[(f,30+f*.05,rnd(.4,1)*(230/f)**.4) for f in F]); return dry(lp(x/x.std()*.25*seg(d,(0,0),(.12,1),(.6,.7),(d,0)),2600,1),.3,.14)
@D('hcreak',-31,4,win=.4)
def _():
    # a frame that takes up load: stick and slip far down, with the whole boat for a sounding board
    d=rnd(.9,1.7); o=zeros(d+.6); t=.02; f=rnd(62,105); F=f*np.array([1,1.47,2.2,3.1,4.6,6.4]); q=np.array([.16,.13,.10,.07,.045,.03]); r=rnd(15,27); s=rnd(-.3,.3)
    while t<d: add(o,strike(F*(1+s*t/d*.3),q,.22,.0022,-.55,.5),t,rnd(.4,1)*np.sin(np.pi*min(1,t/d))**.8); t+=rnd(.8,1.25)/(r*(1+s*t/d))
    return dry(lp(o,1500,1),.7,.22,7,1800)
@D('groan',-24,3,win=.4)
def _():
    d=rnd(2.2,3.2); t=T(d); f=rnd(40,54)*(1+rnd(-.22,.10)*t/d)*(1+.03*slow(d,5,1,False)); ph=np.cumsum(f)/SR; p=np.mod(ph,1); s=(p<.10)*1.-.1+white(d)*.05; x=reson(s,[(92,30,1.),(170,40,.8),(280,50,.5),(455,80,.28),(720,140,.12)]); o=x/x.std()*.3*seg(d,(0,0),(.5,1),(d*.7,.8),(d,0)); return dry(o,.9,.25,9,1500)
@D('rivet',-24,2)
def _(): o=zeros(.8); add(o,heavy(330,.6,.0002,30,14,8,-.3),0,.8); add(o,lp(white(.015),3600)*env(.015,.0002,.008),0,.7); return dry(under(o,3600),.4,.16)
@D('leak',-32,1,win=.4)
def _(): d=2.0; x=tvf(pink(d),lambda f,t:band(f,1500,2.2)); o=x/x.std()*.22*seg(d,(0,0),(.12,1),(1.4,.7),(d,0)); grains(o,90,lambda:drop(rnd(700,2200)),.05,1.9,1.5); return dry(o,.3,.14)
@D('crush',-13,1,win=.4)
def _():
    o=zeros(2.6)
    for i in range(7): add(o,hull(rnd(58,120)*(1-.05*i),1.,.0012,50,7,6),i*.13+rnd(-.03,.03),.9-.05*i); add(o,thud(rnd(48,70),.2,1,.6,.003),i*.13,.7)
    add(o,lp(brown(2.),420)*env(2.,.02,1.6),0,.8); return drive(norm(o)*1.5,1.1)
@D('gulp',-18,2,win=.4)
def _(): o=zeros(1.9); t=T(1.2); f=90*np.exp(-t/.5)+34; add(o,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*np.minimum(1,t/1.2))**1.4,.15,1.); x=tvf(brown(1.6),lambda f,t:band(f,190-90*np.clip(t,0,1.5)/1.5,2.)); add(o,x/x.std()*.4*np.sin(np.pi*T(1.6)/1.6),0); grains(o,26,lambda:drop(rnd(150,520)),.2,1.6,1.3); return under(o,1500)
@D('churn',-23,2,win=.4)
def _(): d=1.8; x=tvf(brown(d),lambda f,t:band(f,170,2.4)); o=x/x.std()*.4*(1+.6*slow(d,7,1,False))*np.sin(np.pi*T(d)/d); grains(o,60,lambda:drop(rnd(240,900)),.1,1.6,1.5); return under(o,1700)
@D('grab',-27,3)
def _(): o=zeros(.4); add(o,body([(230,.05),(430,.04),(860,.02)],.1,.0014),0,.7); add(o,scuff(.12,400,2400,.01),.01,.35); chatter(o,lambda:click(rnd(1300,1800),.012,.0003,5),.05,2,.02,.6,.3); return dry(o,.2,.12)
def tune(L,q,w=.0022,dt=.10,d=1.4): 
    o=zeros(len(L)*dt+d+.2); [add(o,strike(f*np.array([1,2.0,3.01,4.05]),np.array([q,q*.5,q*.25,q*.12]),d,w,-1.6,0),i*dt,.5) for i,f in enumerate(L)]; return fade(dry(o,.5,.18,6,3000),.0005,.2)
@D('take',-34)
def _(): return tune([392,440,587.3],.45,.0024,.075,.6)
@D('found',-32,1,win=.4)
def _(): return tune([293.7,392,440,587.3],1.1,.0026,.12)
@D('done',-31,1,win=.4)
def _(): return tune([261.6,329.6,392,440,523.3],1.4,.0026,.13,1.8)
@D('lamp',-32,2)
def _(): o=zeros(.6); add(o,click(1800,.008,.0002,5),0,.6); add(o,body([(420,.03),(900,.02)],.06,.001),0,.5); t=T(.5); add(o,(np.sin(2*np.pi*100*t)+.4*np.sin(2*np.pi*200*t))*.06*seg(.5,(0,0),(.05,1),(.5,0)),.04); return dry(o,.14,.10)
@D('beat',-18,1,win=.4)
def _(): o=zeros(1.9); add(o,thud(42,.5,1,.75,.03),0,1.6); add(o,lp(brown(.6),160)*env(.6,.05,.5),0,.6); add(o,thud(46,.42,1,.72,.03),.52,1.1); return under(o,400)
@D('boil',-27,2,win=.4)
def _(): o=zeros(1.3); grains(o,70,lambda:drop(rnd(220,900)),.02,1.1,1.2,dens=[.4,1,1,.7,.3]); return under(o,2200)
@D('blub',-29,4)
def _():
    o=zeros(.8); t=.01; f=rnd(300,520)
    for i in range(int(rnd(4,8))): add(o,drop(f*rnd(.8,1.3)),t,rnd(.4,1)); t+=rnd(.04,.10); f*=1.06
    return under(o,2600)
@D('drip',-34,6)
def _(): 
    # a drop from a height: the slap, a gap, the bubble, and the size of the cave
    o=zeros(1.6); add(o,crumb(2000,4200),0,.12); add(o,drop(rnd(680,1700)),rnd(.012,.03),.7); add(o,drop(rnd(900,2100)),rnd(.05,.09),.2); return room(o,1.5,.4,16,2600,False)
@D('pipe',-28,5,win=.4)
def _():
    f=pick([65.4,73.4,87.3,98,110]); d=3.6; t=T(d); x=sum(np.sin(2*np.pi*f*h*t+rnd(0,6))*a for h,a in((1,1.),(2,.35),(3,.45),(4,.10),(5,.18),(7,.06))); n=reson(white(d),[(f,8,1.),(f*3,16,.5),(f*5,30,.3)]); o=x*(1+.05*slow(d,4,1,False))+n/n.std()*.18; return dry(o*seg(d,(0,0),(.5,1),(2.6,.9),(d,0)),1.4,.3,14,1800)
@D('rock',-24,4,win=.4)
def _():
    o=zeros(1.6); big=lambda:body([(rnd(150,260),.05),(rnd(330,520),.035),(rnd(700,1100),.02),(rnd(1500,2300),.01)],.12,.0008,-.4); t=0
    for i in range(int(rnd(4,8))): add(o,big(),t,rnd(.4,1)*.85**i); add(o,thud(rnd(70,110),.07,1,.7,.002),t,.4*.85**i); t+=rnd(.05,.17)
    grains(o,40,stone,.05,1.3,1.2,dens=[1,.7,.4,.2]); return room(o,1.1,.28,14,2800,False)
@D('stone',-26,3)
def _(): o=zeros(.4); add(o,body([(rnd(260,420),.05),(rnd(620,900),.03),(rnd(1500,2200),.012)],.12,.0006,-.35),0,.9); grains(o,8,stone,.02,.2,1.3); return room(o,.6,.2,10,2800,False)
@D('jet',-26,2)
def _(): d=.5; x=tvf(pink(d),lambda f,t:band(f,330+220*np.exp(-t/.1),2.6)); return under(x/x.std()*.3*seg(d,(0,0),(.03,1),(.2,.6),(d,0)),2400)
@D('thud',-20,3)
def _(): o=zeros(.7); add(o,thud(58,.22,1,.65,.004),0,1.2); add(o,lp(brown(.4),420)*env(.4,.003,.3),0,.6); add(o,body([(150,.06),(280,.04),(560,.02)],.14,.002),0,.5); return dry(o,.35,.14)
@D('clock',-33,2)
def _(): return dry(body([(560,.03),(1120,.018),(2300,.008)],.08,.0003,-.4),.25,.14)
@D('shutter',-28,2)
def _():
    # a mirror, a curtain, the spring that winds itself
    o=zeros(.75); add(o,click(1700,.010,.0003,6),0,.8); add(o,body([(290,.03),(610,.02),(1200,.010)],.07,.0010),.001,.7); add(o,click(1900,.008,.0003,6),.055,.7); add(o,body([(340,.025),(720,.015)],.06,.0010),.056,.5); add(o,motor(.34,lambda t:46+0*t,7,4,900,.35)*seg(.34,(0,0),(.03,1),(.3,1),(.34,0)),.14,.30); add(o,click(1500,.008,.0004,5),.48,.3); return dry(o,.12,.10,2)
@D('dropped',-24,3)
def _(): o=zeros(.8); add(o,body([(170,.09),(310,.07),(560,.04),(1150,.02)],.2,.0010,-.45),0,1.); add(o,body([(180,.07),(330,.05),(600,.03)],.15,.0014,-.5),.20,.5); add(o,body([(185,.05),(340,.04)],.12,.0016,-.5),.31,.25); return dry(o,.35,.15)
@D('tock',-19,2,win=.2)
def _(): o=zeros(1.6); add(o,body([(92,.42),(171,.30),(265,.2),(520,.09),(900,.04)],1.,.0016,-.6),0,1.); add(o,thud(48,.5,1,.8,.004),0,.8); return dry(o,.9,.24,12,1800)
@D('tick2',-20,2,win=.2)
def _(): o=zeros(1.4); add(o,body([(118,.34),(214,.24),(330,.16),(640,.07),(1100,.03)],.8,.0013,-.6),0,1.); add(o,thud(54,.4,1,.8,.004),0,.6); return dry(o,.9,.24,12,1900)
@D('tread',-18,3,win=.4)
def _(): 
    # somebody very large puts a foot down overhead, and the boards tell
    o=zeros(1.9); add(o,thud(36,.6,1,.75,.02),0,1.8); add(o,lp(brown(.8),190)*env(.8,.02,.7),0,.6); t=.12; f=rnd(95,150)
    while t<.75: add(o,strike(f*np.array([1,1.6,2.4,3.6]),np.array([.09,.07,.05,.03]),.12,.0018,-.5,.4),t,.10*np.sin(np.pi*(t-.12)/.63)); t+=rnd(.03,.05)
    return dry(o,.7,.22,9,1500)
@D('snap',-19,2)
def _(): o=zeros(1.); add(o,lp(white(.03),4200)*env(.03,.0002,.018),0,1.); add(o,body([(220,.12),(410,.08),(830,.04),(1650,.02)],.3,.0004,-.3),0,.9); add(o,heavy(300,.6,.0004,22,14,9),.01,.25); return dry(o,.5,.18)
@D('winch',-27,1,win=.4)
def _():
    o=zeros(1.6); add(o,motor(1.25,lambda t:16+0*t,7,5,560,.35)*seg(1.25,(0,0),(.08,1),(1.15,1),(1.25,0)),0,.5)
    for i in range(9): add(o,heavy(rnd(230,260),.18,.0006,18,34,14),.02+i*.13+rnd(-.006,.006),.32)
    return dry(o,.25,.14)
@D('icebreak',-15,1,win=.4)
def _():
    o=zeros(3.); add(o,BANK['icecrack']['f']()[:N(2.6)]*.8,0); add(o,thud(46,.8,1,.7,.004),.02,1.2)
    for i in range(26): t=.05+rnd(0,1)**1.7*2.; F=plate(rnd(260,900),12); add(o,strike(F,damp_(F,24,12),.25,.0006,-.5),t,rnd(.1,.5)*np.exp(-t))
    add(o,lp(pink(2.2),1600)*env(2.2,.05,1.8),.1,.3); return o
@D('scratch',-34,3)
def _(): d=.10; return dry(bp(white(d),900,3600,1)*seg(d,(0,0),(.02,1),(.05,.3),(.07,.8),(d,0))*.5,.12,.10)
@D('gas',-36,1,win=.4)
def _(): d=2.; x=tvf(pink(d),lambda f,t:band(f,1300,2.4)); return dry(x/x.std()*.2*seg(d,(0,0),(.35,1),(1.2,.7),(d,0)),.3,.14)
@D('winding',-32,1,win=.4)
def _(): 
    # a key turned in a spring: sixteen small teeth, a little tighter each time
    o=zeros(1.7); [add(o,body([((430+9*i)*rnd(.98,1.02),.02),(980,.014),(2100,.007)],.05,.0004,-.4),.02+i*.092+rnd(-.004,.004),.6) for i in range(16)]; add(o,scuff(1.45,260,1300,.1),0,.05); return dry(o,.14,.10,2)
@D('steam',-22,2,win=.4)
def _(): d=1.9; x=tvf(pink(d),lambda f,t:band(f,900+500*np.exp(-t/.2),3.2)); o=x/x.std()*.25*seg(d,(0,0),(.02,1),(.35,.6),(d,0)); add(o,thud(80,.12,1,.8,.004),0,.5); return dry(o,.5,.2,10)
