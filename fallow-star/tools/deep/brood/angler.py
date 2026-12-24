"""ANGLER: a head that has eaten its own body. A mouth as wide as the fish, a stalked lamp, a beard of threads, warts, little fan fins."""
from kin import *
b=Brood('angler','fish',len=1.9,mouth=[.75,-.05],jaw=1,bare=['horn','crest'])
T=[(.80,.12,.06,.06,.10),(.74,.30,.15,.18,.06),(.60,.42,.29,.34,.02),(.38,.50,.42,.45,.02),(.12,.47,.46,.44,.02),(-.14,.36,.39,.35,.03),(-.38,.22,.27,.23,.03),(-.60,.11,.165,.135,.02),(-.78,.055,.11,.09,.015),(-.90,.03,.095,.08,.012),(-.95,.01,.08,.07,.012)]
zm=lambda y:.10-.16*np.clip((.80-y)/.55,0,1)**1.2
def ex(d,x,y,z):
    a=np.abs(x); d=smin(d,ell(a,y,z,(.18,.50,.36),(.085,.12,.075)),.07); d=smin(d,ell(a,y,z,(.40,.20,-.16),(.09,.14,.10)),.08) # brow, the root of the arm
    return d-.018*np.sin(a*30+3)*np.sin(y*26)*np.sin(z*28)*ss(.7,.4,y)
o=fish(b,T,2.05,dict(y=.22,z=-.10,ang=.46,zm=zm,wall=.045,deep=.12,tongue=(0,.40,-.16,.16,.22,.05)),gill=(.02,-.04,.20,.012),nose=(.10,.74,.17,.016),extra=ex,neck=(-.02,.14),root=-.12,nsp=5,h=.0135,tris=16000)
n0=len(b.parts); eye(b,(.235,.545,.345),.062,(.75,.62,.30),'head',.30); eye(b,(.12,.70,.24),.024,(.4,.9,.3),'head',.3,14,9,'eye2@a:eye'); dent(b,o,13,.775,.50,.40,.085,.20,ra=.12,rb=.07)
P=A(.46,.17,-.19); paired(b,'pec@a:fin',P,(.80,-.42,-.42),(-.1,-.75,-.4),.34,lambda v:.10+.26*math.sin(min(1,v*1.2)*pi*.5)-.06*v**4,.018,'pec_R','root',rows=16,cols=22,sweep=.25,nb=2); paired(b,'belly@a:fin',(.15,.18,-.41),(.35,-.2,-.9),(0,-.9,.1),.20,lambda v:.10+.08*v,.014,'bel_R','root',rows=12,cols=12,sweep=.2,nb=1); auto(b,{'pec_R':'pec','bel_R':'belly'})
rng=np.random.default_rng(3)
for i in range(16): # the beard hangs from the lower jaw and the cheeks
    t=(i+.5)/16; y=.76-.62*t; x=.06+.42*t**.6; q=A(*o.low((x,y,float(zm(y))-.10))); L=.12+.16*rng.random(); b.at=q; b.tube('beard@a:string',path([q,q+A(.04,.02,-L*.6),q+A(.07*rng.random(),-.05,-L)],7),.009*np.linspace(1,.25,7),5,'jaw',.6); b.at=None
lr(b,n0); back(b,o,'dorsal@a:fin',.05,-.52,lambda u:.24*(.4+.6*math.sin(u*pi*.9+.3)),(-.2,1),(-.9,.6),rows=12,cols=34,spiny=.12); spikes(b,o,'dorsal@b:horn',[.30,.18,.04,-.12,-.28,-.44],lambda t:.30*(1-.5*t),.022); back(b,o,'anal@a:fin',-.18,-.60,lambda u:.17*(.5+.5*math.sin(u*pi)),(-.3,1),(-.9,.6),n=7,rows=10,cols=24,side=-1,spiny=.1); tails(b,o,.82,'abcd')
lure(b,(0,.42,.42),1.); 
for i,(q,L) in enumerate([((.0,.30,.45),.34),((.10,.20,.44),.24),((-.10,.20,.44),.24),((.17,.08,.43),.18),((-.17,.08,.43),.18)]): b.at=A(*q); P=path([A(*q),A(*q)+A(q[0]*.6,.0,L*.6),A(*q)+A(q[0]*1.2,-.08,L)],9); b.tube('crest@a:string',P,.012*np.linspace(1,.5,9),6,'root',.6); b.ball('crest@a:lamp',tuple(P[-1]),.022,10,7,'root'); b.at=None
for s in(1,-1): b.spike('horn@a:horn',(s*.20,.42,.42),(s*.34,.30,.78),.045,(s*.05,.06,0),9,9,'head',.9)
b.breed(ao=.3)
