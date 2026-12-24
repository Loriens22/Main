"""SHARK: the shape that needed no second draft. Five open gill slits, a mouth slung under, rows of teeth, keels at the tail; or a hammer, a saw, a cloak of tassels."""
from kin import *
b=Brood('shark','fish',len=4.2,mouth=[1.55,-.16],jaw=1,bare=['hammer','saw','tassel','horn'])
T=[(1.86,.02,.018,.02,.06),(1.78,.10,.062,.055,.05),(1.62,.19,.13,.115,.035),(1.36,.275,.225,.19,.02),(1.0,.33,.315,.27,.01),(.55,.355,.375,.325,0),(.05,.33,.37,.325,0),(-.45,.255,.30,.255,0),(-.95,.165,.215,.175,.005),(-1.4,.088,.135,.11,.012),(-1.75,.050,.088,.075,.02),(-1.95,.032,.075,.066,.03),(-2.02,.010,.055,.05,.035)]
zm=lambda y:-.085-.075*np.clip((1.62-y)/.4,0,1)
def ex(d,x,y,z):
    a=np.abs(x); d=smax(d,-np.maximum(ell(a,y,z,(0,1.40,-.175),(.20,.20,.05)),-1),.02) if False else d
    for i in range(5): d=smax(d,-ell(a,y,z,(.345,.90-.075*i,.0+.01*i),(.05,.014,.155)),.014)
    d=smin(d,ell(a,y,z,(.085,-1.72,.01),(.022,.22,.016)),.03); return smin(d,ell(a,y,z,(.16,1.45,.085),(.05,.11,.04)),.05)
o=fish(b,T,2.1,dict(y=1.16,z=-.13,ang=.36,zm=zm,wall=.035,deep=.05,tongue=(0,1.32,-.17,.10,.14,.02)),nose=(.095,1.73,.012,.016),extra=ex,neck=(.95,1.12),root=.62,end=-1.95,nsp=7,h=.0155,tris=16000,pad=.07)
n0=len(b.parts); eye(b,(.212,1.475,.070),.036,(.95,.22,.12),'head',.26,20,12); dent(b,o,15,1.60,.40,.22,.052,.12,ra=.26,rb=.14); dent(b,o,11,1.565,.36,.18,.040,None,ra=.26)
P=A(.31,.68,-.16); paired(b,'pec@a:fin',P,(.86,-.36,-.30),(-.1,-.9,-.05),.92,lambda v:.42*(1-.80*v**1.1),.045,'pec_R','root',rows=24,cols=18,sweep=.42,nb=3); paired(b,'belly@a:fin',(.13,-.55,-.23),(.6,-.5,-.55),(-.1,-.9,0),.30,lambda v:.24*(1-.75*v),.022,'bel_R','spine_02',rows=12,cols=12,sweep=.4,nb=1); b.grow('bel_R_00',(.13,-.55,-.23),'belly')
feel(b,'beard@a:string','beard_R',[(.07,1.74,-.01),(.10,1.80,-.12),(.12,1.72,-.26)],.010,.003,'head',2); b.meta['bare'].append('beard')
rng=np.random.default_rng(2)
for i in range(22): # tassels round the mouth and along the flank
    t=i/21; y=1.66-1.9*t; x=o.wid(y)*.86; z=o.mid(y)-o.wid(y)*.42; q=A(x,y,z); L=.10+.14*rng.random(); b.at=q; b.sheet('tassel@a:web',np.array([[q+A(.02*c,(c-.5)*.07*(1-.5*r),0)+A(.6,-.25,-.55)*L*r for c in(0,.33,.66,1)] for r in np.linspace(0,1,7)]),.007,o.w,.7); b.at=None
auto(b,{'pec_R':'pec','beard_R':'beard'})
# the hammer: a wing across the head with the second pair of eyes at its ends
H=np.linspace(0,1,12); b.at=A(0,1.58,.03); S=np.array([[(.12+.62*t,1.60-.16*t**2+.13*(c)*(1-.25*t),.035+.05*math.sin(max(0,1-abs(c))**.5*pi/2)*s*(1-.45*t)) for c,s in[(math.cos(a),1 if math.sin(a)>=0 else -1) for a in np.linspace(0,2*pi,18,endpoint=False)]] for t in H]); loft(b,'hammer@a:skin',S,'head',1.); b.ball('hammer@a:eye',(.755,1.45,.035),.036,16,10,'head',1.4,ax=(1,.1,.05)); b.at=None
lr(b,n0)
back(b,o,'dorsal@a:fin',.42,-.12,lambda u:.62*(1-.55*u**.8),(-.30,1),(-.75,.8),9,.045,22,22,sweep=(0,-.42,0),wave=0.); back(b,o,'dorsal@b:fin',.95,-1.5,lambda u:.34*(.3+.7*math.sin(u*pi*.9+.2)),(-.2,1),(-.9,.6),20,.020,16,70,spiny=.2); spikes(b,o,'dorsal@c:horn',[.8-.24*i for i in range(9)],lambda t:.34*(1-.45*t),.035); back(b,o,'anal@a:fin',-1.05,-1.35,lambda u:.20*(1-.5*u),(-.4,1),(-.8,.7),6,.018,10,14,side=-1,sweep=(0,-.3,0))
tails(b,o,1.05,'fbea'); X=np.array([[(s*(.055-.02*r),1.84+.95*r,.055) for s in np.linspace(-1,1,5)] for r in np.linspace(0,1,24)]); b.at=A(0,1.84,.055); b.sheet('saw@a:horn',X,.022,'head',1.)
for i in range(13):
    for s in(1,-1): r=i/13; b.spike('saw@a:tooth',(s*(.050-.02*r),1.90+.88*r,.055),(s*(.13-.03*r),1.92+.88*r,.055),.014,(0,0,0),6,4,'head',.7)
b.at=None; b.spike('horn@a:horn',(0,1.62,.15),(0,2.05,.62),.05,(0,.06,-.06),10,12,'head',.9)
b.breed(ao=.35)
