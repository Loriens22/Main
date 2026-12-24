"""BOX: a fish in its own trunk. Stiff walls, a kissing mouth, fins that whirr like a sewing machine; horns, or handles, or pins sticking out everywhere."""
from kin import *
b=Brood('box','box',len=1.9,mouth=[.92,-.10],bare=['horn','pin','handle','stud'])
T=[(.92,.05,.055,.055,-.10),(.86,.085,.075,.085,-.10),(.74,.21,.20,.17,-.06),(.56,.34,.34,.27,.0),(.26,.42,.42,.36,.01),(-.12,.43,.42,.37,.01),(-.42,.35,.33,.30,.01),(-.60,.17,.17,.15,.01),(-.76,.075,.095,.085,.01),(-.92,.045,.075,.068,.01),(-.98,.015,.055,.05,.01)]
def ex(d,x,y,z):
    a=np.abs(x); d=smax(d,-ell(x,y,z,(0,.93,-.10),(.030,.09,.018)),.01); d=d-.016*np.exp(-((np.hypot(y-.925,0))/.018)**2); hx_=np.minimum(np.abs(((y*6.2+z*3.6)%1)-.5),np.minimum(np.abs(((y*6.2-z*3.6)%1)-.5),np.abs(((z*7.2)%1)-.5))); m=ss(.66,.56,y)*ss(-.56,-.46,y); return d-.010*ss(.05,.20,hx_)*m
o=fish(b,T,4.6,extra=ex,neck=(.60,.74),root=.42,nsp=4,h=.0118,tris=14000,wfix=lambda v,r:{**{k:c*ss(-.30,-.62,v[:,1]) for k,c in r.items() if k.startswith('spine')},'root':1-ss(-.30,-.62,v[:,1])-r['head']*ss(.62,.8,v[:,1]),'head':r['head']*ss(.62,.8,v[:,1])})
n0=len(b.parts); eye(b,(.265,.625,.16),.075,(.88,.42,.22),'root',.24); paired(b,'pec@a:fin',(.415,.30,-.06),(.75,-.55,.15),(-.05,-.5,-.85),.26,lambda v:.12+.12*math.sin(min(1,v*1.3)*pi*.5),.009,'pec_R','root',rows=12,cols=18,sweep=.2,nb=1); auto(b,{'pec_R':'pec'})
b.spike('horn@a:horn',(.20,.60,.28),(.30,1.02,.46),.040,(.02,.0,-.05),9,10,'root',.9); b.spike('horn@a:horn',(.27,-.40,-.27),(.36,-.78,-.34),.034,(0,0,0),8,8,o.w,.9); b.at=A(.405,.05,.30); P=path([(.40,.24,.31),(.52,.20,.40),(.55,.05,.43),(.52,-.10,.40),(.40,-.14,.31)],18); b.tube('handle@a:iron',P,.021,9,'root',.9); b.at=None; lr(b,n0)
rg=np.random.default_rng(8); G=(3-5**.5)*pi
for i in range(120):
    z=1-2*(i+.5)/120; r=(1-z*z)**.5; d=A(r*math.cos(G*i),z,r*math.sin(G*i)); 
    if d[1]>.86 or d[1]<-.90: continue
    lo_,hi_=0.,1.2
    for _ in range(14):
        m=(lo_+hi_)/2; p=A(0,.06,.02)+d*m; y=p[1]; ins=abs(p[1]-.06)<.86 and (abs(p[0])/max(.02,o.wid(y)))**4.6+(abs(p[2]-o.mid(y))/max(.02,(o.top(y)-o.bot(y))/2))**4.6<1; lo_,hi_=(m,hi_) if ins else (lo_,m)
    p=A(0,.06,.02)+d*lo_; b.spike('pin@a:horn',tuple(p-d*.02),tuple(p+d*(.17+.06*rg.random())),.013,(0,-.012,0),6,5,o.w,.8)
    if i%3==0: b.ball('stud@a:iron',tuple(p),.026,9,6,o.w,.8,sq=(1,1,1),ax=tuple(d))
back(b,o,'dorsal@a:fin',-.30,-.52,lambda u:.24*(.6+.4*math.sin(u*pi)),(-.35,1),(-.8,.7),6,.008,12,18); back(b,o,'dorsal@b:fin',.30,-.55,lambda u:.36*(.4+.6*math.sin(u*pi*.9+.2)),(.1,1),(-.9,.7),9,.009,14,36,spiny=.2); back(b,o,'anal@a:fin',-.32,-.52,lambda u:.20*(.6+.4*math.sin(u*pi)),(-.35,1),(-.8,.7),6,.008,12,18,side=-1); tails(b,o,.78,'cabd')
b.spike('horn@b:horn',(0,.44,.38),(0,.74,.86),.05,(0,-.04,.05),10,12,'root',.9); b.breed(ao=.3)
