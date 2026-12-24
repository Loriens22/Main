"""KITE: a fish with somebody's best fan on either side. Walks on six fingers, opens the fans and glides; bony cheeks, a beak like a trowel."""
from kin import *
b=Brood('kite','kite',len=2.2,mouth=[1.0,-.06],bare=['horn','beard','lure'])
T=[(1.06,.045,.03,.03,-.06),(1.00,.12,.07,.06,-.05),(.86,.19,.15,.12,-.02),(.64,.235,.235,.18,.0),(.38,.225,.25,.205,.0),(.06,.185,.215,.185,.0),(-.30,.135,.165,.145,.0),(-.62,.088,.115,.10,0),(-.86,.050,.080,.070,0),(-1.0,.022,.062,.056,0),(-1.05,.008,.05,.045,0)]
def ex(d,x,y,z):
    a=np.abs(x); d=smin(d,ell(a,y,z,(.145,.70,.165),(.075,.10,.075)),.04); d=d-.012*ss(.40,.46,y)*(1-ss(.0,.35,np.abs(((a*7+y*4)%1)-.5))); d=smax(d,-ell(x,y,z,(0,1.06,-.075),(.075,.10,.012)),.012); return smin(d,rc(a,y,z,(.20,.52,.05),(.27,.26,.12),.030,.006),.02)
o=fish(b,T,2.2,gill=(.52,-.02,.17,.012),extra=ex,neck=(.52,.66),root=.36,nsp=6,h=.0118,tris=14000)
n0=len(b.parts); eye(b,(.178,.735,.195),.056,(.80,.35,.48),'head',.30)
def fan(v,L,name,ripple,sp):
    Q=[(.215,.44-.035*i,.03-.022*i) for i in range(7)]; D=[(.80-.10*i,.62-.26*i,.10-.03*i) for i in range(7)]; b.at=A(.215,.36,-.03); rayfin(b,f'wing@{v}:fin',Q,D,lambda u:L*(.62+.38*math.sin(min(1,u*1.2)*pi*.8)),.012,name,'root',30,60,.05,ripple,3,spiny=sp,edge=.03); b.at=None; auto(b,{name:'wing'})
fan('a',.92,'wng_R',1.5,.05); fan('b',1.45,'wngb_R',2.5,.22)
for i in range(3): P=[(.13,.46-.055*i,-.15),(.26+.03*i,.50-.11*i,-.20),(.36+.05*i,.52-.17*i,-.36),(.39+.06*i,.53-.20*i,-.47)]; seglimb(b,'leg@a:shell',f'leg_{i}_R',P,(.020,.017,.012,.003),'root',9,.16,.70,None,None,.8,0,.1,i+3); auto(b,{f'leg_{i}_R':'leg'}); own(b,len(b.parts)-0)
for p in b.parts:
    if b.pn[p['id']]=='leg@a:shell': p['b']=np.broadcast_to(A(.13,.40,-.15),p['v'].shape).copy()
paired(b,'belly@a:fin',(.10,.36,-.17),(.55,-.55,-.5),(0,-.9,.1),.26,lambda v:.08+.10*math.sin(v*pi)-.05*v**3,.010,'bel_R','root',rows=10,cols=12,nb=1); feel(b,'beard@a:string','beard_R',[(.05,1.01,-.10),(.12,1.10,-.18),(.18,1.06,-.32),(.20,.95,-.42)],.010,.003,'head',2); auto(b,{'bel_R':'belly','beard_R':'beard'}); b.spike('horn@a:horn',(.06,.98,-.02),(.16,1.42,.05),.030,(.01,0,.05),8,9,'head',.9); lr(b,n0)
back(b,o,'dorsal@a:fin',.36,.0,lambda u:.36*(1-.6*u),(-.05,1),(-.8,.8),8,.009,16,26,spiny=.4); back(b,o,'dorsal@a:fin',-.08,-.80,lambda u:.18*(1-.3*u),(-.4,1),(-.9,.6),12,.008,10,38,spiny=.12); back(b,o,'dorsal@b:fin',.40,-.85,lambda u:.60*(.2+.8*math.sin(u*pi*.8+.4)),(.1,1),(-.9,.6),16,.009,18,56,spiny=.2,wave=.08); back(b,o,'anal@a:fin',-.08,-.80,lambda u:.15,(-.4,1),(-.9,.6),12,.008,9,36,side=-1,spiny=.1); tails(b,o,.78,'abde'); lure(b,(0,.76,.22),.8)
b.breed(ao=.25)
