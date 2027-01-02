"""Serenara: one very large animal that sings, water at every size, a boat of cloth and wood that lifts out of the sea, and a place above the clouds where nothing is loud."""
from things import *
from things import snd
from beds import bed,st2
from citythings import cute
import json,os
P='sera'; SONG=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../src/warp/land/song.json')))
def sea(x,t60=3.6,wet=.34,br=1700): return room(x,t60,wet,60.,br,True)
def voice_(fa,fb,d,k):
    """one line of it. Air pushed to and fro through a chamber as long as a bus: a round note, a breath of air on it, and a little of the octave and the twelfth that come and go"""
    t=T(d); x=t/d; g=x*x*(3-2*x); f=fa*(fb/fa)**g*(1+.006*np.sin(2*np.pi*4.1*t+rnd(0,6))*np.clip(x*3-.6,0,1)+.004*slow(d,2.,1.,False)); ph=2*np.pi*np.cumsum(f)/SR
    e=np.sin(np.pi*np.clip(x,0,1))**.62; o=np.sin(ph)+.42*np.sin(2*ph+.4)*(.55+.45*np.sin(2*np.pi*.31*t+rnd(0,6)))+.24*np.sin(3*ph+1.1)*(.5+.5*np.sin(2*np.pi*.23*t+rnd(0,6)))+.07*np.sin(4*ph)+.035*np.sin(5*ph+2)
    under=.40*np.sin(.5*ph+.7)*np.clip((x-.12)*2.5,0,1); n=reson(white(d),[(float(np.sqrt(fa*fb))*h,14+20*h,q) for h,q in((1,1.),(2,.6),(3,.35),(5,.12))]); n=n/(n.std()+1e-9)*.10
    return (o*.62+under+n)*e*k
def halo(fa,fb,d,k):
    """far above the line, very thin: the same movement four and six times as high, late"""
    t=T(d); x=t/d; g=np.clip((x-.12)/.88,0,1); g=g*g*(3-2*g); f=fa*(fb/fa)**g; o=zeros(d)
    for h,q in((4,1.),(5,.35),(6,.55)): o+=np.sin(2*np.pi*np.cumsum(f*h*(1+.0015*slow(d,1.4,1.,False)))/SR+rnd(0,6))*q*(.5+.5*np.sin(2*np.pi*rnd(.2,.45)*t+rnd(0,6)))
    return o*np.sin(np.pi*x)**1.4*k*.05
def song(k):
    L=SONG[k]; d=L[-1][0]+L[-1][1]; o=zeros(d+.3)
    for t0,l,a,b,g in L: add(o,voice_(a,b,l,g),t0); add(o,halo(a,b,l,g),min(t0+.12*l,d-l+.25))
    return sea(cute(o*.35,2600),4.2,.42)
for k_,lv in(('line',-29),('long',-30),('ask',-29),('glad',-28)): snd('lv_'+k_,lv,1,P,True,.4)((lambda k:lambda:song(k))(k_))
@snd('sr_reply',-33,1,P,True,.4)
def _():
    """its own phrase, sent back by a machine through a loudspeaker the size of a dustbin lid"""
    L=SONG['ask'][:2]; o=zeros(3.6)
    for t0,l,a,b,g in L: t=T(l); x=t/l; f=a*(b/a)**(x*x*(3-2*x)); ph=2*np.pi*np.cumsum(f)/SR; add(o,(np.sin(ph)+.18*np.sin(2*ph))*np.sin(np.pi*x)**.6*g*.4,t0)
    return sea(cute(o,1500),2.,.28)
# ------------------------------------------------ water, by the tonne and by the handful
def wash(d,lo,hi,a,s,sl=1.): x=bp(colored(d,sl),lo,hi,1); return x/(x.std()+1e-9)*.28*env(d,a,s,min(.3,d*.2))
def drips(o,n,t0,t1,lo=300,hi=1500,amp=.10): grains(o,n,lambda:drop(np.exp(rnd(np.log(lo),np.log(hi))))*amp,t0,t1)
@snd('lv_blow',-29,3,P)
def _(): d=2.6; o=zeros(d); x=tvf(white(1.7),lambda f,t:band(f,420+260*np.exp(-t/.35),.9)); add(o,x/x.std()*.30*env(1.7,.05,1.1,.3),.0); add(o,wash(1.3,70,420,.03,.7)*.9,.0); grains(o,90,lambda:crumb(900,2600)*.10,.35,2.3); return sea(cute(o,2600),1.6,.16)
@snd('lv_burst',-25,2,P,True)
def _(): d=3.4; o=zeros(d); add(o,wash(2.6,45,700,.16,1.6)*1.5,.0); add(o,wash(2.8,400,2600,.35,1.5,.6)*.55,.12); drips(o,130,.8,3.2,260,1200,.16); return sea(cute(o,3000),2.2,.2)
@snd('lv_fall',-21,3,P,True)
def _():
    d=6.; o=zeros(d); add(o,thud(27,1.4,1.7,.8,.02),.02); add(o,wash(3.,28,260,.03,1.5)*2.1,.0); add(o,wash(4.6,180,1900,.22,2.3,.8)*1.0,.10); add(o,wash(4.2,900,4200,.7,2.2,.5)*.28,.45); add(o,wash(3.2,60,520,.5,1.7)*.8,1.5); drips(o,240,1.,5.6,220,1400,.13); return sea(cute(o,3400),3.2,.24)
@snd('stroke',-35,4,P)
def _(): d=.75; o=zeros(d); x=tvf(white(.6),lambda f,t:band(f,340+240*np.sin(np.pi*min(1,t/.6)) if np.ndim(t)==0 else 420,1.1)); add(o,x/x.std()*.26*env(.6,.12,.45,.1),.0); drips(o,9,.18,.6,380,1300,.13); return dry(cute(o,2800),.3,.1)
@snd('sr_under',-33,2,P)
def _(): d=1.5; o=zeros(d); add(o,wash(.7,60,480,.02,.5)*1.2,.0); drips(o,46,.08,1.2,170,760,.2); return dry(lp(o,900),.5,.2)
@snd('sr_up',-32,2,P)
def _(): d=1.4; o=zeros(d); add(o,wash(.5,220,2200,.02,.35)*.9,.0); drips(o,30,.15,1.2,420,1700,.12); return dry(cute(o,3200),.3,.1)
@snd('sr_slap',-33,4,P)
def _(): d=.9; o=zeros(d); add(o,thud(rnd(62,88),.16,.7),.0); add(o,wash(.55,140,1500,.012,.32)*.9,.004); drips(o,12,.12,.7,360,1400,.10); return dry(cute(o,2600),.3,.1)
# ------------------------------------------------ PETREL and the platform
def cloth(d,n): o=zeros(d); [add(o,bp(white(.09),160,1300,1)*env(.09,.006,.07)*rnd(.2,.5),q) for q in np.sort(rnd(0,d-.1,n))]; return o
@snd('sr_vane',-32,3,P)
def _(): d=1.6; o=zeros(d); add(o,cloth(1.5,17),.0); add(o,thud(74,.3,.7),1.12); add(o,hp(motor(1.1,lambda t:9+2*np.sin(3*t),11,4,700,.2),90)*.16,.0); return dry(cute(o,2400),.35,.12)
@snd('sr_mast',-31,1,P)
def _(): d=3.4; o=zeros(d); add(o,motor(3.,lambda t:7+3*np.clip(t,0,1),13,4,600,.35)*.4,.05); add(o,thud(66,.4,1.),3.0); grains(o,16,lambda:click(rnd(900,1500),.02)*.3,.1,2.9); return dry(cute(o,2600),.4,.14)
@snd('sr_moor',-31,2,P)
def _(): d=1.3; o=zeros(d); add(o,thud(80,.25,.9),.02); add(o,cloth(.7,8),.05); add(o,body([(210,.12),(390,.09),(820,.05)],.3,.002)*.5,.32); return dry(cute(o,2600),.35,.13)
@bed('sr_hull',-37,P)
def _(): f=lambda:(lambda d:eq(colored(d,1.1),[(40,-10),(90,0),(320,-1),(900,-9),(2400,-22),(6000,-44)])*(1+.45*slow(d,.7)+.25*slow(d,3.1)))(7.); return st2(f)
@bed('sr_foil',-38,P)
def _(): f=lambda:(lambda d:eq(colored(d,.7),[(60,-18),(180,-6),(480,0),(1100,-5),(2600,-18),(7000,-42)])*(1+.18*slow(d,1.3)))(6.); return st2(f)
@bed('sr_sail',-39,P)
def _():
    def f():
        d=8.; x=eq(colored(d,1.),[(50,-8),(130,0),(420,-3),(1000,-14),(3000,-34)])*(1+.6*slow(d,.45)); o=x/x.std()*.2
        for q in rnd(0,d,26): wrap(o,bp(white(.12),110,700,1)*env(.12,.02,.09)*rnd(.05,.2),q)
        return o
    return st2(f)
@bed('sr_cloud',-43,P)
def _():
    def f():
        d=11.; x=eq(colored(d,1.2),[(40,-14),(120,-3),(300,0),(700,-9),(1800,-26),(5000,-48)])*(1+.7*slow(d,.18)); o=x/x.std()*.2; t=T(d)
        for h in(196,294,392,441): k=round(h*d); o+=np.sin(2*np.pi*k*t/d+rnd(0,6))*.010*(1+.9*slow(d,.16))
        return o
    return st2(f)
@bed('sr_deep',-41,P)
def _():
    def f():
        d=9.; x=eq(colored(d,1.5),[(30,-6),(70,0),(200,-6),(500,-20),(1400,-40)])*(1+.5*slow(d,.2)); o=x/x.std()*.24
        for q in rnd(0,d,34): wrap(o,drop(rnd(180,520))*rnd(.01,.05),q)
        return o
    return st2(f)
@bed('sr_fold',-36,P)
def _():
    def f():
        d=10.; t=T(d); o=zeros(d)
        for h,g in((41,1.),(61.5,.7),(82,.5),(123,.35),(164,.2),(246,.09)): k=round(h*d); o+=np.sin(2*np.pi*k*t/d+rnd(0,6))*g*(1+.8*slow(d,.25))
        x=eq(colored(d,1.3),[(40,-8),(110,0),(340,-7),(900,-24),(3000,-46)]); return o*.16+x/x.std()*.12*(1+.8*slow(d,.3))
    return st2(f)
# ---- above the clouds: small, warm, never high for long
def mip(fa,fb,fc,d,k=1.,br=.10):
    """the voice of something that weighs as much as a loaf: three harmonics, a soft start, a breath in it"""
    t=T(d); x=t/d; f=np.interp(x,[0,.35,1],[fa,fb,fc])*(1+.012*np.sin(2*np.pi*27*t)*x); ph=2*np.pi*np.cumsum(f)/SR; e=np.clip(t/.014,0,1)*np.clip((d-t)/(d*.55),0,1)**1.4; o=np.sin(ph)+.30*np.sin(2*ph+.5)+.10*np.sin(3*ph+1); n=bp(white(d),fa*.8,fb*2.2,1); return (o*.5+n/(n.std()+1e-9)*br)*e*k
@snd('hr_chirp',-42,5,P)
def _():
    d=.7; o=zeros(d); f=rnd(470,660); t=.01
    for i in range(int(rnd(1,3.6))): w=rnd(.06,.10); add(o,mip(f*.86,f*1.12,f*rnd(.92,1.05),w,rnd(.6,1.)),t); t+=w+rnd(.04,.10); f*=rnd(.94,1.10)
    return dry(lp(o,2600),.10)
@snd('hr_squeak',-40,3,P)
def _(): d=.5; o=zeros(d); f=rnd(640,820); add(o,mip(f*.8,f*1.25,f*.9,rnd(.10,.15),1.,.06),.01); rnd()<.5 and add(o,mip(f*.9,f*1.1,f*.8,.08,.6,.06),.20); return dry(lp(o,2800),.10)
@snd('hr_snuff',-43,4,P)
def _():
    d=1.1; o=zeros(d); t=.02
    for i in range(int(rnd(4,8))): w=rnd(.045,.075); x=bp(white(w),380,rnd(1500,2300),1); add(o,x/(x.std()+1e-9)*.2*env(w,.012,w*.6)*rnd(.5,1.),t); t+=w+rnd(.035,.11)
    return dry(lp(o,2400),.06)
@snd('hr_step',-44,5,P)
def _(): d=.5; o=zeros(d); add(o,wash(.34,70,rnd(360,520),.02,.22),.0); add(o,thud(rnd(58,80),.07,.35),.006); return dry(lp(o,900),.06)
@snd('vk_flute',-43,5,P)
def _():
    d=3.2; o=zeros(d); S_=pick([(1,1.125,1.5),(1.5,1.25,1),(1,1.333,1.125),(1.125,1.5,1.25)]); f0=pick([392,440,523.25]); t=.02
    for k in S_:
        n=int(rnd(5,9)); f=f0*k
        for i in range(n): w=.9; x=T(w); a=np.exp(-x/rnd(.10,.17))*np.clip(x/.006,0,1); add(o,(np.sin(2*np.pi*f*x)+.20*np.sin(2*np.pi*f*2.01*x+1)*np.exp(-x/.06)+.07*np.sin(2*np.pi*f*3.9*x)*np.exp(-x/.03))*a*np.sin(np.pi*(i+1)/(n+1))*.5,t); t+=rnd(.062,.078)
        t+=rnd(.10,.28)
    return room(lp(o,3200),2.6,.45,40.,2600,True)
@snd('lp_tink',-45,4,P)
def _(): d=1.4; o=zeros(d); f=pick([659.25,783.99,880.,987.77]); [add(o,(np.sin(2*np.pi*f*q*T(1.2))*np.exp(-T(1.2)/(.34/q))*np.clip(T(1.2)/.008,0,1))*a,.01+.03*i) for i,(q,a) in enumerate(((1,.5),(1.5,.22),(2.02,.08)))]; return room(lp(o,3000),1.4,.35,12.,2600,True)
