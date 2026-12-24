"""CRICKET: a fiddle with legs. Folded behind like a deck chair, feelers twice its length, a back like the lid of a piano; a leaf for a coat, a sting it does not mean, a saddle."""
from dry import *
b=Dry('cricket','cricket',len=1.9,mouth=[.80,-.18],legs=6,bare=['crest','blade','lamp','hood'])
T=[(.84,.05,.09,.12,-.05),(.76,.125,.17,.21,-.05),(.64,.150,.19,.20,-.02),(.54,.130,.165,.150,.0),(.40,.185,.20,.185,.0),(.18,.185,.19,.195,.0),(-.10,.175,.170,.19,-.01),(-.45,.150,.145,.165,-.02),(-.78,.095,.095,.105,-.03),(-.96,.03,.03,.03,-.04)]
def ex(d,x,y,z): a=np.abs(x); d=d-.012*np.exp(-((y-.55)/.02)**2)*-1-.010*np.abs(np.sin((y+.1)*pi/.17))**5*ss(.02,-.08,y); return smax(d,-ell(a,y,z,(.055,.87,.0),(.018,.03,.05)),.01)
o=fish(b,T,2.15,extra=ex,neck=(.52,.60),root=.20,nsp=4,h=.0115,tris=8000,part='body:shell'); n0=len(b.parts); eye(b,(.112,.755,.055),.060,(.95,.25,.2),'head',0,22,14)
# collar like a saddle
half(b,'collar:shell',np.linspace(.58,.14,14),lambda t:.205+.02*math.sin(t*pi),lambda t:.225+.03*t,-.01,.0,2.1,.018,o.w,skst(.84,-.96),15,-.02)
half(b,'case@a:shell',np.linspace(.20,-1.05,26),lambda t:.20*(1-.55*t**2),lambda t:.225*(1-.45*t**2)+.01,.0,.0,1.75,.010,o.w,skst(.84,-.96),13,0,lambda t,u:.010*math.sin(u*31+t*4))
half(b,'case@b:leaf',np.linspace(.20,-1.35,28),lambda t:.21*(math.sin(min(1,t*.9+.35)*pi)**.6)+.004,lambda t:.30*(math.sin(min(1,t*.86+.30)*pi)**.8)+.02,.0,.0,1.70,.008,o.w,lambda P:np.stack(np.broadcast_arrays(.5+0*np.linspace(0,1,P.shape[0])[:,None],np.linspace(0,1,P.shape[1])[None]),-1).reshape(-1,2),13)
half(b,'case@c:shell',np.linspace(.20,-.38,14),lambda t:.20*(1-.35*t**2),lambda t:.225*(1-.25*t**2)+.01,.0,.0,1.4,.012,o.w,skst(.84,-.96),13)
for i,(p,a,L,r,pr) in enumerate([((.12,.44,-.12),.9,.56,(.034,.036,.028,.020,.007),[(0,0),(.18,.03),(.60,.20),(.86,-.12),(1.05,-.36)]),((.14,.16,-.13),.0,.60,(.034,.036,.028,.020,.007),[(0,0),(.18,.03),(.60,.22),(.88,-.12),(1.08,-.35)])]): d=A(math.cos(a),math.sin(a),0); limb(b,'leg:shell',f'leg_{i}_R',[A(*p)+d*L*x+A(0,0,z) for x,z in pr],r,'root','leg',seed=i,spikes=3,sp=.10,k=9)
p=A(.15,-.05,-.06); limb(b,'leg:shell','leg_2_R',[p,p+A(.10,-.02,.04),p+A(.26,-.62,.62),p+A(.36,-1.02,-.24),p+A(.42,-1.10,-.42)],(.085,.120,.036,.022,.010),'root','leg',seed=5,spikes=0,k=13,flat=.72,cuff=.10); b.at=p; Q=[p+A(.26,-.62,.62),p+A(.36,-1.02,-.24)]
for i in range(9): q=.12+.095*i; c=Q[0]*(1-q)+Q[1]*q; b.spike('leg:horn',tuple(c),tuple(c+A(.03 if i%2 else -.05,-.10,.03)),.012,(0,0,0),5,4,'leg_2_R_02',.35)
for i in range(7): q=.12+.12*i; c=(p+A(.10,-.02,.04))*(1-q)+Q[0]*q; b.tube('leg:horn',np.array([c+A(.085*(1-q)+.03,.02,.02),c+A(.01,-.05*(1-q),.09*(1-q)+.03)]),.010,5,'leg_2_R_01',.25)
b.at=None; feelers(b,'feel@a:string','fe_R',(.07,.85,.06),(.30,1,.75),1.9,.013,'head','feel',5,-.35,.6,40,40); feelers(b,'feel@b:string','fd_R',(.07,.85,.06),(.5,1,.5),.55,.020,'head','feel',3,.2,.6,12,18)
limb(b,'palp:horn','plp_R',[(.05,.80,-.20),(.07,.88,-.26),(.05,.92,-.34)],(.018,.015,.012),'head','palp',k=7); b.spike('jaw:horn',(.05,.80,-.18),(.01,.88,-.27),.035,(.03,.02,0),8,6,'head',.5,flat=.6)
P=path([(.05,-.92,-.03),(.10,-1.15,-.03),(.18,-1.36,.03)],14); b.at=P[0]; b.tube('cerci:string',P,np.linspace(.022,.004,14),6,'spine_03',.3); b.at=None; lr(b,n0)
b.at=A(0,-.92,-.05); b.sheet('blade@a:horn',np.array([[(0,-.90-.85*q,-.05+.16*math.sin(q*1.5)+x*.040*(1-q**3)) for x in np.linspace(-1,1,5)] for q in np.linspace(0,1,18)]),.016,'spine_03',.6); b.at=None
for i in range(9): y=.55-.06*i; b.spike('crest@a:horn',(0,y,.215),(0,y-.05,.33+.08*math.sin(i/8*pi)),.024,(0,-.02,0),6,5,o.w,.5); own(b,len(b.parts)-1)
for i in range(5):
    for s in(1,-1): y=-.05-.17*i; b.ball('lamp@a:lamp',(s*o.wid(y)*.96,y,-.05),.020,8,5,o.w,.3); own(b,len(b.parts)-1)
b.at=A(0,.60,.18); b.sheet('hood@a:leaf',np.array([[(math.sin(a)*(.10+.24*q),.50+.05*q-.30*q*q,.02+math.cos(a)*(.18+.36*q)) for a in np.linspace(-1.9,1.9,21)] for q in np.linspace(0,1,10)]),.010,o.w,.8,np.stack(np.broadcast_arrays(np.linspace(0,1,21)[None],np.linspace(0,1,10)[:,None]),-1)); b.at=None
b.meta['foot']=-.50; b.breed(ao=.25)
