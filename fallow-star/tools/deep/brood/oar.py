"""OAR: a ribbon of tin with a red crest. The longest thing with a face; it hangs upright and waits, and rows with two single threads."""
from kin import *
b=Brood('oar','eel',len=5.4,mouth=[1.9,.02],jaw=1,bare=['lamp'])
T=[(1.98,.018,.05,.05,.04),(1.92,.045,.12,.11,.03),(1.78,.066,.20,.19,.015),(1.55,.074,.245,.235,.0),(1.2,.072,.255,.245,0),(.4,.066,.245,.235,0),(-.8,.054,.205,.20,0),(-2.0,.038,.145,.14,0),(-2.9,.020,.085,.08,0),(-3.4,.006,.035,.035,0)]
zm=lambda y:.045-.16*np.clip((1.98-y)/.16,0,1)
def ex(d,x,y,z): a=np.abs(x); d=smin(d,ell(a,y,z,(.042,1.74,.075),(.045,.085,.08)),.02); return d-.0035*np.sin(z*70)*ss(1.5,1.4,y)-.004*np.maximum(0,np.sin(y*38+np.sin(z*30)*2))**3*ss(1.5,1.4,y)
o=fish(b,T,2.5,dict(y=1.80,z=-.07,ang=.40,zm=zm,wall=.013,deep=.025),gill=(1.58,-.02,.15,.007),extra=ex,neck=(1.46,1.62),root=1.30,end=-3.2,nsp=13,h=.0118,tris=15000,pad=.05)
n0=len(b.parts); eye(b,(.062,1.755,.080),.058,(.96,.25,.05),'head',.22); paired(b,'pec@a:fin',(.072,1.40,-.10),(.75,-.4,.2),(-.1,-.8,-.4),.16,lambda v:.08+.06*math.sin(v*pi)-.05*v**3,.007,'pec_R','root',rows=10,cols=12,nb=1)
P=[(.05,1.42,-.22),(.16,1.20,-.70),(.22,.8,-1.25),(.24,.2,-1.55)]; feel(b,'belly@a:string','bel_R',P,.012,.004,'root',4,6,26); b.at=A(*P[0]); Q=A(*P[-1]); b.sheet('belly@a:fin',np.array([[Q+A(.0,-.24*r,-.03*r)+A(0,.02,1)*c*.05*math.sin(min(1,r*1.1+.06)*pi)**.6 for c in(-1,-.5,0,.5,1)] for r in np.linspace(0,1,12)]),.006,'bel_R_03',.8); b.at=None
for i in range(16): y=1.3-.27*i; b.ball('lamp@a:lamp',(o.wid(y)*.98,y,0),.020*(1-.03*i),10,7,o.w,.8,sq=(.5,1,1))
own(b,len(b.parts)-16); auto(b,{'pec_R':'pec','bel_R':'belly'}); lr(b,n0)
back(b,o,'dorsal@a:fin',1.70,-3.3,lambda u:.17*(.6+.4*math.sin(min(1,u*3)*pi*.5))*(1-.5*u**2),(-.1,1),(-.8,.7),40,.007,9,150,spiny=.25,wave=.10,ripple=9.)
for i in range(9): # the crest: long rays, each with its own little flag
    y=1.84-.032*i; L=.95-.07*i; q=A(0,y,o.top(y)-.01); b.at=q; P=path([q,q+A(0,.02-.05*i,L*.55),q+A(0,-.18-.09*i,L)],14); b.tube('crest@a:string',P,.0085*np.linspace(1,.4,14),6,'head',.6); d=unit(P[-1]-P[-2]); b.sheet('crest@a:fin',np.array([[P[-1]+d*.17*r+A(0,1,.1)*c*.036*math.sin(min(1,r+.08)*pi)**.6 for c in(-1,-.5,0,.5,1)] for r in np.linspace(0,1,9)]),.004,'head',.8); b.at=None
back(b,o,'crest@b:fin',1.84,1.25,lambda u:.62*(1-u)**.7+.05,(.25,1),(-.7,.8),12,.008,18,40,spiny=.4); tails(b,o,.42,'cde')
b.breed(ao=.15)
