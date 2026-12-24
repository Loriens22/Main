"""HATCHET: a coin on edge. Deep silver keel, tubular eyes that look up, a mouth like a letter box; rows of lamps underneath, and streamers in some."""
from kin import *
b=Brood('hatchet','fish',len=1.7,mouth=[.70,.12],jaw=1,bare=['stream','horn','lure'])
T=[(.74,.02,.03,.03,.14),(.68,.055,.08,.09,.12),(.56,.082,.20,.24,.08),(.38,.096,.34,.44,.03),(.14,.098,.42,.56,.0),(-.10,.084,.40,.50,.0),(-.30,.060,.30,.32,.02),(-.46,.038,.18,.16,.05),(-.60,.024,.095,.085,.06),(-.74,.018,.070,.065,.06),(-.82,.008,.055,.055,.06)]
zm=lambda y:.17-.30*np.clip((.74-y)/.22,0,1)
def ex(d,x,y,z): a=np.abs(x); d=smin(d,ell(a,y,z,(.045,.52,.20),(.055,.075,.085)),.03); keel=.010*np.sin(z*0+y*46)*ss(-.12,-.40,z)*ss(.0,.05,a); return d-keel
o=fish(b,T,2.0,dict(y=.50,z=-.02,ang=.42,zm=zm,wall=.016,deep=.03),gill=(.36,.03,.17,.008),extra=ex,neck=(.24,.40),root=.12,nsp=5,h=.0092,tris=13000,pad=.05)
n0=len(b.parts); eye(b,(.068,.530,.262),.058,(.55,.25,.80),'head',.26); dent(b,o,10,.725,.20,.062,.026,.070,ra=.16,rb=.09)
paired(b,'pec@a:fin',(.090,.26,-.02),(.70,-.35,.45),(-.1,-.8,-.4),.42,lambda v:.09+.13*math.sin(min(1,v*1.3)*pi*.5)-.10*v**3,.010,'pec_R','root',rows=16,cols=18,sweep=.35,nb=2); paired(b,'belly@a:fin',(.03,-.08,-.47),(.25,-.55,-.7),(0,-.9,.2),.15,lambda v:.07-.02*v,.008,'bel_R','root',rows=9,cols=9,nb=1); feel(b,'stream@a:string','stm_R',[(.05,.10,-.52),(.09,-.10,-.80),(.12,-.7,-1.05),(.10,-1.4,-1.1)],.009,.002,'root',4); auto(b,{'pec_R':'pec','bel_R':'belly','stm_R':'stream'})
for i in range(11): t=i/10; y=.46-.78*t; z=o.bot(y)+.045; b.ball('row@a:lamp',(o.wid(y)*.42,y,z),.0165,10,8,o.w,.9,sq=(.7,1,1.4)); b.parts[-1]['b']=b.parts[-1]['v'].copy()
lr(b,n0); back(b,o,'dorsal@a:fin',.12,-.30,lambda u:.24*(.5+.5*math.sin(u*pi)),(-.2,1),(-.8,.7),8,.008,12,30,spiny=.15); back(b,o,'dorsal@b:fin',.40,.02,lambda u:.95*(1-u)**1.4+.05,(-.35,1),(-.9,.5),8,.008,22,26,sweep=(0,-.5,0)); back(b,o,'anal@a:fin',-.22,-.60,lambda u:.17*(.5+.5*math.sin(u*pi)),(-.3,1),(-.9,.5),8,.008,10,26,side=-1); tails(b,o,.70,'abcde'); lure(b,(0,.52,.27),.7); b.spike('horn@a:horn',(0,.68,.20),(0,1.10,.42),.022,(0,.03,-.03),8,10,'head',.9)
b.breed(ao=.2)
