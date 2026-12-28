"""Vespera: rock that knocks, ash that moves, five kinds of animals made of stone, and the unit on the forearm of the suit. All of it low and dry: stone rings briefly, and what calls down there calls through pipes and hollows, not through a mouth."""
from things import *
from things import snd
from beds import bed,st2
from citythings import cute
P='vesp'; strike_=strike
def strike(F,q,*a): F=np.asarray(F,float); return strike_(F,np.broadcast_to(q,F.shape),*a)
def hall(x,t60=1.1,wet=.22,size=16.,br=2600): return room(x,t60,wet,size,br,False)
def click(f=None,l=.03): f=f or rnd(1500,2700); return strike(np.array([f,f*rnd(1.5,1.7),f*rnd(2.2,2.6)]),rnd(.008,.022),l,rnd(.0002,.0005),-.8,.4)
def hollow(f,d=.35,q=.16): F=f*np.array([1,1.62,2.41,3.37,4.9])*(1+rnd(-.03,.03,5)); return strike(F,q*np.array([1,.7,.5,.32,.2]),d,.0011,-.75,.3)
def slip(d,rate,rough=.22):
    """sticks and slips: a train of small jolts whose rate moves"""
    t=T(d); r=np.interp(t,np.linspace(0,d,len(rate)),rate)*(1+rough*slow(d,18,1.,False)); ph=np.cumsum(r)/SR; o=np.zeros(len(t)); i=np.nonzero(np.diff(np.floor(ph))>0)[0]; o[i]=rnd(.55,1.,len(i)); return o
def pipe(f,d,a=.35,air=.5):
    """a stone pipe that is blown: odd notes over the ground note, and the breath that makes them"""
    t=T(d); w=1+.004*slow(d,3.,1.,False); ph=2*np.pi*np.cumsum(f*w)/SR; e=np.minimum(1,t/a)**1.4*np.clip((d-t)/(d*.38),0,1)**1.2; o=sum(np.sin(h*ph+rnd(0,6))*g for h,g in((1,1.),(2,.22),(3,.42),(5,.16),(7,.07))); n=reson(white(d),[(f*h,6+f*h*.03,g) for h,g in((1,1.),(3,.8),(5,.5),(9,.3))]); n=n/(n.std()+1e-9)*.45*air*(1+.5*slow(d,9,1.,False)); return (o*.6+n)*e
@snd('ke_step',-34,5,P)
def _(): o=zeros(.22); add(o,hollow(rnd(520,760),.09,.035)*.8,.004); add(o,puff(.13,260,1500,.004,.09)*.7,.006); grains(o,9,lambda:click(rnd(2000,3600),.012)*.3,.01,.12); return dry(cute(o,5200))
@snd('ke_heavy',-28,4,P)
def _(): o=zeros(.75); add(o,thud(rnd(46,56),.34,1.5),.003); add(o,hollow(rnd(150,210),.3,.12)*.9,.0); add(o,puff(.4,90,900,.01,.3)*1.0,.01); grains(o,26,lambda:click(rnd(900,2600),.02)*.5,.05,.5); return hall(cute(o,4200),.8,.16)
@snd('ke_tick',-33,4,P)
def _():
    o=zeros(1.1); t=0; f=rnd(1500,2100)
    for i in range(int(rnd(7,13))): add(o,click(f*(1+rnd(-.06,.06)),.03)*rnd(.5,1.)+0,t); t+=rnd(.035,.06) if rnd()<.72 else rnd(.12,.22)
    return hall(cute(o,5500),.7,.16)
@snd('ke_alert',-24,4,P)
def _():
    d=rnd(.85,1.1); k=rnd(.9,1.12); s=slip(d,[38*k,86*k,122*k,96*k,52*k]); x=reson(s,[(255*k,70,1.6),(610*k,110,1.3),(1180*k,190,.8),(2150*k,380,.35)]); x=x/x.std(); n=bp(white(d),300,2400)*np.convolve(s,np.hanning(180),'same'); n=n/(n.std()+1e-9); return hall(cute(drive((x*.8+n*.5)*.35*env(d,.05,None,.3),1.6),3600),1.2,.24)
@snd('ke_low',-30,3,P)
def _(): d=2.2; k=rnd(.92,1.1); s=slip(d,[44*k,49*k,43*k],.05); x=reson(s,[(98*k,18,1.),(196*k,30,.9),(330*k,60,.6),(620*k,120,.3)]); return hall(cute(x/x.std()*.3*env(d,.5,None,.9),1800),1.4,.25)
@snd('ke_coil',-28,3,P)
def _(): d=.95; k=rnd(.9,1.12); s=slip(d,[13*k,20*k,34*k,66*k,92*k],.30); x=reson(s,[(330*k,45,1.),(720*k,80,1.),(1330*k,140,.7),(2500*k,300,.35)]); o=x/x.std()*.3*env(d,.04,None,.03)*seg(d,(0,.35),(.7,1),(d,.7)); return hall(cute(o,4600),.7,.18)
@snd('ke_scrape',-28,3,P)
def _(): d=.85; x=tvf(white(d),lambda f,t:band(f,520+500*np.sin(np.pi*t/d)[:] if np.ndim(t) else 520+500*np.sin(np.pi*t/d),1.8)+.25*band(f,2300,1.2)); x=x/x.std(); r=np.convolve(slip(d,[34,58,44,70],.4),np.hanning(420),'same'); return hall(cute(x*(.25+.9*r/(r.max()+1e-9))*.4*env(d,.08,None,.2),4600),.8,.18)
@snd('ke_strike',-25,3,P)
def _(): d=.5; x=tvf(white(d),lambda f,t:band(f,220+900*np.exp(-((t-.17)/.10)**2),1.5)); o=x/x.std()*.5*np.exp(-((T(d)-.17)/.085)**2); s=slip(d,[90,150,80]); y=reson(s,[(420,90,1.),(980,160,.8),(1900,300,.4)]); return hall(cute(o+y/y.std()*.22*np.exp(-((T(d)-.16)/.10)**2),4200),.8,.18)
@snd('ke_land',-27,3,P)
def _(): o=zeros(.8); add(o,thud(62,.26,1.2),.0); add(o,puff(.55,90,1100,.006,.4)*1.4,.004); grains(o,40,lambda:click(rnd(900,3000),.015)*.35,.03,.6); return hall(cute(o,3600),.7,.15)
@snd('ke_dig',-31,3,P)
def _():
    o=zeros(1.7); t=.03
    for i in range(6): add(o,puff(.24,140,rnd(1100,1900),.05,.2)*rnd(.7,1.1),t); grains(o,14,lambda:click(rnd(1200,3300),.012)*.3,t+.03,t+.2); t+=rnd(.20,.29)
    return dry(cute(o,3600),.3,.12)
@snd('ke_crack',-27,4,P)
def _():
    o=zeros(1.7); grains(o,46,lambda:hollow(rnd(240,900),.09,.03)*rnd(.4,1.),.0,1.5,1.0,False,np.array([0,1,3,6,10.])); grains(o,60,lambda:click(rnd(1200,3600),.012)*.4,0,1.6,1.,False,np.array([0,1,3,6,10.])); r=lp(colored(1.7,1.8),110); add(o,r/r.std()*.16*seg(1.7,(0,0),(1.5,1),(1.7,0))); return hall(cute(o,4600),.6,.14)
@snd('ke_burst',-20,3,P)
def _():
    o=zeros(2.0); add(o,thud(44,.6,1.9),.0); add(o,puff(1.1,70,1500,.012,.8,.8)*3.4,.0); add(o,hollow(170,.3,.10)*1.2,.0); grains(o,130,lambda:click(rnd(700,3300),.02)*rnd(.3,.8),.10,1.7,1.0,False,np.array([0,6,9,10.])); return hall(cute(drive(o*.8,1.3),3800),.9,.18)
@snd('ke_pipes',-23,3,P)
def _():
    d=3.2; o=zeros(d+.4); k=pick([.944,1.,1.06])
    for i,(f,a) in enumerate(((55,1.),(82.4,.62),(98,.42),(130.8,.24))): add(o,pipe(f*k,d-.12*i,.45,.7)*a,.09*i)
    return hall(cute(o*.4,1500),2.0,.32,24.,1700)
@snd('ke_pipes2',-22,2,P)
def _():
    o=zeros(4.4); k=pick([.944,1.,1.06])
    for t0,L in((0,(55,82.4,98)),(1.25,(73.4,110,130.8)),(2.3,(61.7,92.5,146.8))):
        for i,f in enumerate(L): add(o,pipe(f*k,1.7,.16,.8)*(.9-.22*i),t0+.03*i)
    return hall(cute(o*.4,1700),2.1,.34,24.,1700)
@snd('ke_raise',-27,3,P)
def _(): d=1.3; x=tvf(white(d),lambda f,t:band(f,240+520*t/d,1.2)); o=x/x.std()*.34*np.linspace(.1,1,N(d))**1.4*env(d,.1,None,.05); grains(o,24,lambda:hollow(rnd(420,900),.05,.02)*.5,.1,1.2,1.,False,np.array([0,2,5,9.])); return hall(cute(o,3200),.8,.18)
@snd('ke_slam',-18,3,P)
def _():
    o=zeros(2.2); add(o,thud(36,.85,2.4),.0); add(o,thud(72,.25,1.2),.0); add(o,hollow(120,.5,.2)*1.6,.0); add(o,puff(.9,60,900,.004,.6,1.)*2.2,.01); grains(o,90,lambda:hollow(rnd(380,1500),.05,.02)*rnd(.2,.7),.06,1.6,.9,False,np.array([0,7,9,10.])); return hall(cute(drive(o*.7,1.5),3400),1.5,.26,24.,1800)
@snd('ke_vent',-31,2,P)
def _(): d=2.4; x=tvf(white(d),lambda f,t:band(f,900-380*t/d,2.2)); return hall(cute(x/x.std()*.3*env(d,.08,None,1.6)*(1+.25*slow(d,16,1.,False)),3200),1.0,.2)
@snd('ke_knock',-26,5,P)
def _(): o=zeros(.5); add(o,hollow(rnd(188,206),.4,.17),.0); add(o,thud(88,.12,.5),.0); add(o,click(1500,.02)*.25,.0); return hall(cute(o,3000),1.5,.30,20.,1900)
@snd('ke_long',-24,3,P)
def _(): o=zeros(1.6); add(o,hollow(142,1.2,.62)*1.1,.0); add(o,thud(56,.45,1.2),.0); add(o,pipe(71,1.5,.03,.3)*np.exp(-T(1.5)*2.4)*.5,.0); return hall(cute(o,2300),2.2,.36,24.,1600)
@snd('ke_choir',-26,2,P)
def _():
    o=zeros(6.6); k=pick([.944,1.])
    for t0,f,d in((0,55,5.6),(.7,82.4,4.6),(1.5,110,3.9),(2.3,98,3.4),(3.0,146.8,2.8),(3.4,164.8,2.3)): add(o,pipe(f*k,d,.55,.6)*(60/f)**.5*.7,t0)
    return hall(cute(o*.4,1700),2.4,.36,26.,1700)
@snd('ke_stop',-27,1,P)
def _(): o=zeros(.7); add(o,hollow(120,.5,.10)*1.2,.0); add(o,thud(48,.3,1.4),.0); grains(o,16,lambda:hollow(rnd(300,700),.04,.02)*.5,.0,.12); return hall(cute(o,2600),2.4,.42,26.,1600)
@snd('ke_hiss',-33,3,P)
def _(): d=1.2; x=tvf(white(d),lambda f,t:band(f,1500+500*np.sin(5*t),1.6)); r=np.convolve(slip(d,[24,40,30],.4),np.hanning(700),'same'); o=x/x.std()*.3*(.3+.8*r/r.max())*env(d,.15,None,.5); grains(o,60,lambda:click(rnd(1800,3400),.01)*.25,.05,1.1); return hall(cute(o,4200),.7,.18)
@snd('ke_deep',-22,3,P)
def _():
    d=5.4; t=T(d); f=np.interp(t,[0,1.4,3.6,d],[39,46,43,34])*rnd(.95,1.06); ph=2*np.pi*np.cumsum(f*(1+.006*slow(d,4,1.,False)))/SR; b=.75+.25*np.sin(2*np.pi*(2.1+.6*np.sin(t))*t*.6); o=sum(np.sin(h*ph)*g for h,g in((1,1.),(2,.8),(3,.62),(4,.40),(5,.30),(6,.18),(8,.10))); n=reson(colored(d,1.),[(92,14,1.),(184,24,.7),(276,40,.5)]); return hall(cute((o*.28+n/n.std()*.12)*b*env(d,.9,None,2.4),900),2.6,.36,30.,1200)
@snd('ke_rings',-25,2,P)
def _():
    o=zeros(2.4); t=.02
    for i in range(9): add(o,hollow(260-14*i+rnd(-8,8),.3,.09)*rnd(.7,1.),t); add(o,thud(80-3*i,.12,.6),t); grains(o,8,lambda:click(rnd(1100,2600),.015)*.3,t,t+.12); t+=.20-.008*i
    return hall(cute(o,3200),1.3,.26,22.,1900)
@snd('ke_blast',-20,2,P)
def _(): d=2.0; x=puff(d,60,1600,.03,1.5,.7); o=x*2.4*(1+.3*slow(d,22,1.,False)); add(o,thud(40,.7,1.7),.0); grains(o,80,lambda:click(rnd(700,2600),.015)*.35,.05,1.5); return hall(cute(drive(o,1.2),2800),1.3,.22,22.,1700)
# ------------------------------------------------ the unit on the forearm
@snd('gr_push',-22,3,P)
def _(): o=zeros(.8); add(o,thud(82,.22,1.6),.0); add(o,puff(.45,110,1300,.004,.3)*2.2,.0); add(o,strike(np.array([240,410,690]),.05,.12,.001)*.6,.0); return dry(cute(drive(o,1.3),3600),.35,.14)
def arcs(d,n): o=zeros(d); grains(o,n,lambda:bp(white(.004),900,6500)*np.exp(-T(.004)/.0009)*1.2,0,d*.8,1.,False,np.array([0,6,9,10.])); return o
@snd('gr_stun',-23,3,P)
def _(): d=1.0; o=arcs(d,260); t=T(d); b=np.sign(np.sin(2*np.pi*100*t))*np.exp(-t*4.5); o=o+lp(b,1400)*.35; add(o,thud(66,.3,1.3),.0); return dry(cute(o,5200),.45,.16)
@snd('gr_wall',-27,2,P)
def _(): d=1.1; t=T(d); f=np.interp(t,[0,.35,d],[58,100,100]); ph=2*np.pi*np.cumsum(f)/SR; o=sum(np.sin(h*ph)*g for h,g in((1,1.),(2,.6),(3,.4),(4,.2),(6,.12)))*.3*env(d,.18,None,.5); add(o,arcs(.4,40)*.5,.0); add(o,strike(np.array([310,520]),.04,.1,.001)*.5,.0); return dry(cute(o,2600),.3,.12)
@snd('gr_hit',-24,3,P)
def _(): d=.7; o=arcs(d,140)*.8; t=T(d); o=o+lp(np.sign(np.sin(2*np.pi*100*t)),1100)*np.exp(-t*8)*.4; add(o,thud(74,.2,1.5),.0); add(o,hollow(230,.2,.05),.0); return dry(cute(o,4200),.4,.14)
@snd('gr_lure',-26,2,P)
def _():
    o=zeros(1.3)
    for t in(.0,.16,.32,.48,.86): add(o,hollow(300,.12,.05)*1.,t); add(o,thud(120,.07,.8),t)
    return dry(cute(o,3000),.4,.12)
@snd('gr_ready',-36,1,P)
def _(): o=zeros(.2); add(o,strike(np.array([620,1240]),.05,.1,.0012,-1.2),.0); add(o,strike(np.array([830,1660]),.06,.12,.0012,-1.2),.07); return dry(cute(o,3000),.15,.08)
@snd('gr_dodge',-29,3,P)
def _(): o=zeros(.5); add(o,puff(.30,180,1700,.012,.24)*1.5,.0); add(o,puff(.16,120,900,.004,.12)*1.3,.10); add(o,thud(90,.09,.7),.28); return dry(cute(o,3400),.2,.08)
@snd('gr_flare',-31,1,P)
def _(): o=zeros(.45); add(o,strike(np.array([950,1730,2600]),.015,.05,.0004),.0); t=T(.4); add(o,lp(np.sign(np.sin(2*np.pi*200*t)),1300)*.16*np.exp(-t*5),.01); return dry(cute(o,3600),.15,.08)
@snd('gr_prox',-34,1,P)
def _(): d=.13; t=T(d); return dry((np.sin(2*np.pi*560*t)+.25*np.sin(2*np.pi*1120*t))*np.sin(np.pi*t/d)**1.2,.12,.06)
# ------------------------------------------------ far off, now and then: heard through a hundred metres of galleries
@snd('ke_far1',-30,4,P)
def _(): # a joint of the rock that gives
    o=zeros(2.2); add(o,hollow(rnd(150,320),.35,.10),.0); add(o,click(rnd(900,1600),.03)*.5,.0); [add(o,hollow(rnd(220,520),.18,.05)*rnd(.2,.5),t) for t in np.sort(rnd(.08,1.0,int(rnd(2,6))))]; return hall(cute(o,1900),2.4,.62,28.,1500)
@snd('ke_far2',-33,4,P)
def _(): # a mineral that taps as it cools: evenly, then slower
    o=zeros(3.0); t=0; g=rnd(.13,.2); f=rnd(700,1250)
    while t<2.3: add(o,strike(np.array([f,f*2.32,f*3.9])*(1+rnd(-.012,.012)),np.array([.09,.05,.03]),.12,.0006)*rnd(.5,1.),t); t+=g; g*=rnd(1.02,1.16)
    return hall(cute(o,3200),2.0,.50,26.,2100)
@snd('ke_far3',-33,3,P)
def _(): # ash that slides down and lands softly
    o=zeros(2.6); add(o,puff(1.6,110,1300,.35,1.0)*1.1,.0); grains(o,70,lambda:click(rnd(900,2600),.012)*rnd(.1,.4),.1,1.8,1.,False,np.array([0,4,8,10.])); add(o,puff(.5,70,600,.01,.3)*1.5,1.2); return hall(cute(o,2400),1.7,.46,26.,1700)
@snd('ke_far4',-31,4,P)
def _(): # one of them, a long way off, bent by all the corners in between
    d=1.9; k=rnd(.8,1.05); s=slip(d,[30*k,58*k,70*k,44*k,28*k],.12); x=reson(s,[(210*k,40,1.4),(450*k,80,1.),(840*k,150,.4)]); o=x/x.std()*.3*env(d,.35,None,.9); a=np.concatenate([zeros(.31),o])[:len(o)]; return hall(cute(o+.5*a,1100),2.8,.72,30.,1100)
@snd('ke_drop',-32,4,P)
def _(): # one drop into a stone basin, under a high roof
    d=1.0; t=T(d); f=rnd(620,860); o=np.sin(2*np.pi*np.cumsum(f*(1+.55*np.minimum(1,t/.05)))/SR)*np.exp(-t/.030)*.5; add(o,strike(np.array([f*1.9,f*2.9]),np.array([.02,.012]),.06,.0004)*.3,.0); add(o,np.sin(2*np.pi*np.cumsum(f*.72*(1+.4*np.minimum(1,t[:N(.3)]/.04)))/SR)*np.exp(-t[:N(.3)]/.024)*.22,.10); return hall(cute(o,4600),2.3,.40,20.,2600)
# ------------------------------------------------ what never stops
@bed('geo',-34,P)
def _():
    """heat that moves under a floor: slow swells, now and then a joint that gives"""
    d=11.
    def f():
        o=tvf(white(d),lambda f,t:band(f,54,1.1)+.45*band(f,120,.9)+.06*band(f,300,1.)); o=o/o.std()*.4*(1+.45*slow(d,.45)+.2*slow(d,2.))
        for i in range(7): wrap(o,thud(rnd(48,70),.3,rnd(.3,.8)),rnd(0,d),1.); wrap(o,hollow(rnd(180,420),.2,.06)*rnd(.05,.16),rnd(0,d),1.)
        return cute(o,900)
    return st2(f)
@bed('bowl',-33,P)
def _():
    """a tall flame out of a bowl of iron: gas that flutters, small coals that crack"""
    d=8.
    def f():
        o=tvf(white(d),lambda f,t:band(f,130,1.5)+.30*band(f,520,1.4)+.05*band(f,1900,1.2)); o=o/o.std()*.42*(1+.42*slow(d,7)+.18*slow(d,16))
        for i in range(46): t=T(.03); q=rnd(700,2600); wrap(o,(np.sin(2*np.pi*q*t)*.4+white(.03)*.6)*np.exp(-t/rnd(.002,.006))*rnd(.2,1.)**2.4*3.,rnd(0,d),1.)
        return cute(o,4200)
    return st2(f)
