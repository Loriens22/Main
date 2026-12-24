"""CRAB: a table that decided to leave. Broad shield with a toothed rim, eight legs, two claws that need not match; swimmers' paddles, a spider's legs, or a garden on its back."""
from kin import *
b=Brood('crab','crab',len=1.7,mouth=[.52,.0],legs=8,bare=['garden','horn','lamp'])
def f(x,y,z):
    a=np.abs(x); d=ell(x,y,z,(0,.02,.05),(.64,.46,.215)); d=smax(d,-(z+.055),.06); rim=np.exp(-((np.hypot(x/.64,(y-.02)/.46)-1)/.09)**2)*np.exp(-((z+.0)/.05)**2); d=d-.030*rim; d=d-.030*np.exp(-(((a-.20)/.10)**2+((y-.08)/.14)**2))*(z>.1)-.024*np.exp(-((x/.13)**2+((y+.14)/.12)**2))*(z>.1); d=d+.014*np.exp(-((y+.02-.16*np.cos(a*4))/.022)**2)*(z>.1); d=smax(d,-ell(a,y,z,(.155,.475,.045),(.055,.06,.045)),.015); d=smin(d,ell(x,y,z,(0,.40,-.04),(.20,.10,.075)),.05); return d-.0045*np.maximum(0,np.sin(x*52+y*9)*np.sin(y*47))*(z>.08)
b.bone('root',(0,0,0),(0,.3,0)); b.sculpt('body:shell',f,(-.74,-.54,-.13),(.74,.60,.34),.0125,12000,True,w='root',st=lambda v:np.stack([np.clip((.55-v[:,1])/1.05,0,1),np.clip(.5+v[:,2]*2.2,0,1)],1)); n0=len(b.parts)
stalkeye(b,(.150,.47,.05),(.25,.72,.60),.085,.036,'root')
for i,(a,L) in enumerate([(.62,1.0),(.16,1.10),(-.34,1.08),(-.88,.92)]):
    d=A(math.cos(a),math.sin(a),0); p=A(.44*math.cos(a)+.06,.34*math.sin(a),-.02); P=[p,p+d*.16*L+A(0,0,.05),p+d*.52*L+A(0,0,.22),p+d*.78*L+A(0,0,.02),p+d*.98*L+A(0,0,-.30)]; limb(b,'leg@a:shell',f'leg_{i}_R',P,(.075,.080,.060,.046,.010),'root','leg',flat=.60,spikes=3,sp=.07,seed=i,k=13)
    P=[p,p+d*.20*L+A(0,0,.14),p+d*.86*L+A(0,0,.72),p+d*1.50*L+A(0,0,.28),p+d*1.92*L+A(0,0,-.42)]; b.at=p
    w_=[f'leg_{i}_R_{j:02d}' for j in range(4)]
hands={}
def armc(v,k,L,W,slim=1.):
    p=A(.34,.36,-.01); P=[p,p+A(.20,.12,.02),p+A(.34,.40,.04),p+A(.27,.56,.03)]; nm='claw'+v+'_R'; limb(b,f'claw@{v}:shell',nm,P,(.075,.095,.110,.085),'root','claw',flat=.85,k=14,spikes=2,sp=.10,seed=5); pincer(b,f'claw@{v}',P[-1]-unit(P[-1]-P[-2])*.03,(-.25,1,-.03),(1,.25,.1),L,W,nm+'_02','snap'+v+'_R','claw',p,7,slim)
armc('a',1,.52,.150); armc('b',1,.92,.085,.9); armc('c',1,.70,.235)
P=A(.38,-.33,-.01); paired(b,'pad@a:fin',P,(.82,-.62,.10),(-.6,-.8,0),.52,lambda v:.07+.20*math.sin(min(1,v*1.05)*pi)**.9*(v>.35),.030,'pad_R','root',rows=18,cols=14,sweep=.1,nb=2); b.meta['bare'].append('pad'); auto(b,{'pad_R':'pad'}); feelers(b,'feel:string','fe_R',(.06,.50,.03),(.35,1,.25),.34,.010,'root','feel',2,.1,.3,12,14)
for i in range(6): a=1.12-.30*i; p=A(.62*math.cos(a*.92),.02+.45*math.sin(a),.0); q=unit(A(math.cos(a),math.sin(a)*1.1,.12)); b.spike('rim@a:horn',tuple(p-q*.02),tuple(p+q*(.13-.008*i)),.030,(0,.02,.01),8,6,'root',.8); own(b,len(b.parts)-1)
b.spike('horn@a:horn',(.30,.05,.23),(.42,.0,.62),.055,(.02,.02,0),10,10,'root',.9); b.spike('horn@a:horn',(.16,-.18,.22),(.22,-.30,.50),.045,(0,-.02,0),9,8,'root',.9)
for i in range(4): b.ball('lamp@a:lamp',(.50-.05*i,.22-.16*i,.13+.02*i),.026,9,6,'root',.7); own(b,len(b.parts)-1)
lr(b,n0); rg=np.random.default_rng(2)
for i in range(26): # a garden it carries: weed, a sponge or two
    x,y=rg.uniform(-.42,.42),rg.uniform(-.30,.26); z=.05+.21*math.sqrt(max(.05,1-(x/.64)**2-((y-.02)/.46)**2)); leaves(b,'garden@a:leaf',[(x,y,z-.02)],'root',10,.34,i,(.5,.5,.2),(0,0,1),.30)
for i in range(5): x,y=rg.uniform(-.38,.38),rg.uniform(-.28,.2); z=.05+.21*math.sqrt(max(.05,1-(x/.64)**2-((y-.02)/.46)**2)); b.at=A(x,y,z); H=.14+.16*rg.random(); b.tube('garden@a:gum',path([(x,y,z-.03),(x+.02,y,z+H*.5),(x+.03,y-.02,z+H)],9),np.interp(np.linspace(0,1,9),[0,.5,.9,1],[.03,.055,.05,.035]),12,'root',.7); b.at=None
b.meta['foot']=-.34; b.breed(ao=.3)
