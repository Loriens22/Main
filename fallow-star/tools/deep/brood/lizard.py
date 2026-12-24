"""LIZARD: comes down the wall to see who it is. Splayed toes, a tail as long as its story; a frill it opens like a fan, a comb, a throat like a flag, three horns, a stump that remembers."""
from dry import *
b=Dry('lizard','lizard',len=3.2,mouth=[1.10,-.04],jaw=1,legs=4,bare=['frill','crest','horn','flag','lamp','beard'],tails='tail')
T=[(1.16,.035,.03,.03,-.01),(1.08,.085,.065,.055,.0),(.94,.125,.110,.075,.01),(.80,.150,.140,.090,.02),(.66,.120,.120,.085,.01),(.52,.130,.120,.105,.0),(.28,.190,.150,.145,.0),(-.02,.205,.150,.150,.0),(-.30,.160,.125,.125,.0),(-.52,.100,.095,.090,.0),(-.95,.066,.066,.060,.0),(-1.45,.040,.040,.038,.0),(-1.95,.016,.016,.016,.0),(-2.05,.005,.005,.005,.0)]
def ex(d,x,y,z): a=np.abs(x); d=smin(d,ell(a,y,z,(.115,.36,-.03),(.07,.09,.07)),.05); d=smin(d,ell(a,y,z,(.115,-.34,-.02),(.08,.12,.08)),.05); return smax(d,-ell(a,y,z,(.040,1.125,.022),(.012,.016,.010)),.005)
o=fish(b,T,2.05,jaw=dict(y=.80,z=-.025,ang=.32,zm=lambda y:-.022-.012*np.sin((y-.8)*9),wall=.02,deep=.035,tongue=(0,.95,-.055,.04,.12,.012)),brow=(.095,.90,.095,.05,.08,.045),extra=ex,neck=(.60,.70),root=.32,nsp=8,h=.0115,tris=11000); n0=len(b.parts)
eye(b,(.108,.905,.085),.044,(.95,.25,.3),'head',.32,20,12); dent(b,o,10,1.11,.26,.105,.020,.050)
def lg(i,p,k,ft,par): b_=[A(*p),A(*k),A(*ft)+A(-.02,-.04,.05),A(*ft)]; limb(b,'leg:skin',f'leg_{i}_R',b_,(.060,.046,.032,.024),par,'leg',k=10,cuff=.05,neck=.9)
for i,(p,k,ft,par) in enumerate([((.13,.37,-.04),(.36,.30,.03),(.46,.52,-.24),'root'),((.13,-.34,-.03),(.38,-.24,.05),(.50,-.46,-.24),'spine_02')]):
    lg(i,p,k,ft,par); b.at=A(*p)
    for j,a in enumerate(np.linspace(-1.05,1.15,5)): d=A(math.sin(a+.35),math.cos(a+.35),0); L=.15*(1-.12*abs(j-2)); c=A(*ft)+A(0,0,.0); b.tube('leg:skin',path([c,c+d*L*.5+A(0,0,.022),c+d*L+A(0,0,-.012)],9),np.interp(np.linspace(0,1,9),[0,.6,.85,1],[.018,.013,.013,.024]),7,f'leg_{i}_R_02',.4); b.ball('leg:skin',tuple(c+d*L+A(0,0,-.014)),.028,10,6,f'leg_{i}_R_02',.3,sq=(1,1,.45)); b.spike('leg:horn',tuple(c+d*L*1.05),tuple(c+d*L*1.35+A(0,0,-.012)),.009,(0,0,.01),5,4,f'leg_{i}_R_02',.2)
    b.at=None
b.at=A(.05,1.0,.12); b.spike('horn@a:horn',(.07,.92,.13),(.12,1.36,.28),.034,(0,.0,.05),9,9,'head',.6); b.at=None; lr(b,n0)
b.at=A(0,1.08,.06); b.spike('horn@a:horn',(0,1.10,.04),(0,1.42,.16),.036,(0,0,.04),9,9,'head',.6); b.at=None
a=np.linspace(-2.55,2.55,61); b.chain('frl',[(0,.70,.02),(0,.52,.05)],'head'); b.at=A(0,.68,0); P=np.array([[(math.sin(t)*(.10+.46*q*(1+.05*math.cos(t*22))),.70-.20*q-.10*q*q,-.01+math.cos(t)*(.10+.46*q*(1+.05*math.cos(t*22)))) for t in a] for q in np.linspace(0,1,14)]); b.sheet('frill@a:fin',P,.010,'frl_00',1.3,np.stack(np.broadcast_arrays(np.linspace(0,1,61)[None],np.linspace(0,1,14)[:,None]),-1)); b.at=None; auto(b,{'frl':'frill'})
back(b,o,'crest@a:fin',.62,-1.5,lambda u:.27*math.sin(min(1,u*.90+.08)*pi)**.8+.02,cols=70,spiny=.35,wave=.02); spikes(b,o,'crest@b:horn',np.linspace(.76,-1.4,26),lambda u:.15*(1-u)**.6+.02,.024)
b.chain('flg',[(0,.72,-.07),(0,.66,-.22),(0,.64,-.38)],'head'); b.at=A(0,.72,-.07); b.sheet('flag@a:fin',np.array([[(0,.92-.46*u-.03*q,-.055-.02*(u>.5)-.34*q*math.sin(min(1,u*.9+.06)*pi)**.7) for u in np.linspace(0,1,19)] for q in np.linspace(0,1,12)]),.009,b.along('flg'),.8); b.at=None; auto(b,{'flg':'flag'})
for i in range(7): a_=-.9+.3*i; b.spike('beard@a:horn',(math.sin(a_)*.125,.76,-.055-.02*math.cos(a_)),(math.sin(a_)*.26,.70,-.08-.15*math.cos(a_)),.020,(0,0,0),6,5,'head',.4); own(b,len(b.parts)-1)
for i in range(8):
    for s in(1,-1): y=.45-.24*i; b.ball('lamp@a:lamp',(s*o.wid(y)*.98,y,.01),.020,8,5,o.w,.3); own(b,len(b.parts)-1)
b.meta['foot']=-.25; b.breed(ao=.25)
