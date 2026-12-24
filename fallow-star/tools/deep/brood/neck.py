"""NECK: four oars and a question. A barrel with a very long neck on it and a small head full of needles; a sail, or plates, or a row of lamps in some."""
from kin import *
b=Brood('neck','neck',len=6.4,mouth=[3.1,.42],jaw=1,bare=['lamp','horn','plate'])
T=[(3.22,.04,.04,.04,.42),(3.14,.085,.065,.065,.42),(2.98,.125,.095,.09,.42),(2.78,.135,.125,.11,.41),(2.58,.105,.110,.115,.38),(2.2,.098,.11,.12,.30),(1.6,.115,.13,.15,.16),(1.05,.17,.20,.22,.05),(.62,.34,.34,.32,.0),(.1,.52,.44,.40,-.01),(-.45,.54,.45,.40,-.01),(-1.0,.40,.36,.32,0),(-1.5,.21,.23,.20,.01),(-2.1,.115,.135,.12,.02),(-2.7,.055,.07,.065,.03),(-3.05,.02,.03,.03,.03)]
zm=lambda y:.405-.03*np.clip((3.2-y)/.4,0,1)
def ex(d,x,y,z): a=np.abs(x); d=smin(d,ell(a,y,z,(.085,2.86,.50),(.05,.09,.045)),.04); rib=np.exp(-((a-.34)/.22)**2)*ss(.6,.3,y)*ss(-1.1,-.6,y); return d-.012*rib*np.sin(y*24)-.006*ss(2.6,2.4,y)*ss(.6,1.,y)*np.sin(y*20)*(z<0.35)
o=fish(b,T,2.1,dict(y=2.80,z=.37,ang=.26,zm=zm,wall=.02,deep=.03,tongue=(0,3.0,.36,.05,.12,.012)),nose=(.045,3.10,.475,.011),extra=ex,neck=(2.60,2.78),nk=(8,.80),root=.35,end=-2.95,nsp=7,h=.0185,tris=17000,pad=.06)
n0=len(b.parts); eye(b,(.128,2.87,.485),.034,(.93,.3,.25),'head',.34,20,12); dent(b,o,15,3.19,.36,.115,.050,.13,ra=.15,rb=.075,lift=.003)
def pad_(name,P,L,par,g,k=1.): paired(b,g+'@a:skin',P,(.84,-.42,-.32),(-.05,-1,-.08),L,lambda v:.30*k*(1-.62*v**1.3)*(.75+.25*math.sin(min(1,v*2)*pi/2)),.07*k,name,par,rows=26,cols=16,sweep=.38,nb=3); paired(b,g+'@b:fin',P,(.80,-.45,-.40),(-.05,-1,-.1),L*1.15,lambda v:.20*k+.42*k*math.sin(min(1,v*1.15)*pi*.5)-.30*k*v**5,.05*k,name+'w',par,rows=26,cols=26,sweep=.30,nb=3); auto(b,{name:g,name+'w':g})
pad_('pec_R',(.42,.42,-.12),1.35,'root','pec'); pad_('hip_R',(.36,-.95,-.10),1.10,'spine_02','hip',.85); [b.grow(x,(.36,-.95,-.10),'hip') for x in list(b.gb) if x.startswith('hip')]
for i in range(20): y=2.5-.235*i; b.ball('lamp@a:lamp',(o.wid(y)*.97,y,o.mid(y)-.0),.022+.010*math.exp(-((y+.3)/.8)**2),10,7,o.w,.6)
own(b,len(b.parts)-20); lr(b,n0)
back(b,o,'dorsal@a:fin',2.62,-2.8,lambda u:.13+.05*math.sin(u*9),(-.1,1),(-.8,.7),40,.014,8,120,spiny=.45); back(b,o,'dorsal@b:fin',.95,-1.5,lambda u:.98*(.12+.88*math.sin(u*pi)),(.1,1),(-.5,.9),18,.022,20,64,spiny=.12); spikes(b,o,'dorsal@c:horn',[2.4-.21*i for i in range(22)],lambda t:.10+.20*math.sin(t*pi),.030,-.10)
for i in range(15): # two rows of standing plates
    y=1.25-.23*i; t=i/14; L=.12+.36*math.sin(t*pi)**1.2; s=1 if i%2 else -1; P=np.array([[A(s*(.04+.02*r),y-.10*r+c*L*.36*math.sin(min(1,r*.93+.10)*pi)**.75,o.top(y)-.03+L*r) for c in np.linspace(-1,1,7)] for r in np.linspace(0,1,9)]); b.at=A(0,y,o.top(y)); b.sheet('plate@a:shell',P,.030,o.w,.8); b.at=None
b.spike('horn@a:horn',(.05,2.78,.52),(.12,2.42,.78),.034,(0,-.03,.05),9,10,'head',.9); b.spike('horn@a:horn',(-.05,2.78,.52),(-.12,2.42,.78),.034,(0,-.03,.05),9,10,'head',.9)
rayfin(b,'tail@a:fin',[(0,y,o.top(y)) for y in np.linspace(-2.45,-3.0,8)]+[(0,-3.05,.03)]+[(0,y,o.bot(y)) for y in np.linspace(-3.0,-2.45,8)],[(0,-.5-.5*i/8,1-.95*i/8) for i in range(9)]+[(0,-.95+.45*i/7,-.12-.88*i/7) for i in range(8)],lambda u:.34*(.5+.5*math.sin(u*pi)),.014,'taila','spine_06',14,50,wave=.02); auto(b,{'taila':'tail'}); fluke(b,'tail@b:fin',o,.95,'flk')
b.breed(ao=.5)
