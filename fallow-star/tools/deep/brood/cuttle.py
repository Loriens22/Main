"""CUTTLE: a cushion that reads your mind. A flat oval with a running frill, W-shaped pupils, arms held like folded spectacles. Its skin is a film being shown."""
from kin import *
b=Brood('cuttle','cuttle',len=2.2,mouth=[.75,-.03],bare=['papilla','horn'])
T=[(.62,.10,.09,.10,-.02),(.52,.175,.14,.14,-.01),(.36,.215,.165,.16,.0),(.24,.20,.155,.15,.0),(.16,.255,.17,.165,.0),(.02,.325,.195,.18,.0),(-.30,.365,.205,.185,0),(-.65,.315,.18,.16,0),(-.95,.20,.125,.11,0),(-1.10,.07,.06,.05,0),(-1.15,.02,.02,.02,0)]
def ex(d,x,y,z): a=np.abs(x); return smin(d,ell(a,y,z,(.165,.42,.075),(.085,.115,.085)),.05)-.010*np.exp(-((y-.17+.05*np.cos(a*6))/.02)**2)*(z>0)
o=fish(b,T,2.05,extra=ex,neck=(.10,.26),root=.0,nsp=4,h=.0115,tris=12000); n0=len(b.parts); eye(b,(.222,.43,.10),.052,(.96,.12,.22),'head',.30)
for i,(a,L) in enumerate([(.35,.66),(1.0,.72),(1.75,.76),(2.6,.72)]):
    d=A(math.sin(a),0,math.cos(a)); P0=A(0,.55,-.02)+d*A(.10,0,.075); P=path([P0,P0+A(0,L*.4,0)+d*.05,P0+A(0,L*.78,-.05)+d*.05,P0+A(0,L*.93,-.12)+d*.02],22); C=[P[int(round(j*21/3))] for j in range(4)]; nm=f'arm_{i}_R'; b.chain(nm,C,'head'); w_=b.along(nm); t=np.linspace(0,1,22); b.at=P0; b.tube('arm@a:skin',P,.050*(1-.86*t**1.1),10,w_,.9,flat=.036*(1-.86*t**1.1)); [b.ball('arm@a:gum',tuple(P[j]-d*.034*(1-.8*t[j])),.012*(1-.6*t[j]),6,4,w_,.4,ax=tuple(-d)) for j in range(3,20,2)]; b.at=None; auto(b,{nm:'arm'})
Y=np.linspace(.12,-1.12,30); X=[o.wid(y) for y in Y]; rayfin(b,'fin@a:fin',[(x*.96,y,-.005) for x,y in zip(X,Y)],[(1,-.02-.7*max(0,(i-22)/8),0) for i in range(30)],lambda u:.135*(.45+.55*math.sin(min(1,u*1.05+.02)*pi)**.5),.010,None,o.w,10,96,wave=.30,ripple=5.5,edge=.02); rayfin(b,'fin@b:fin',[(x*.96,y,-.005) for x,y in zip(X,Y)],[(1,-.02-.9*max(0,(i-20)/9),.1) for i in range(30)],lambda u:.33*(.35+.65*math.sin(min(1,u*1.05+.02)*pi)**.7),.009,None,o.w,14,96,wave=.34,ripple=4.5,edge=.06); b.spike('horn@a:horn',(.13,.42,.15),(.20,.30,.42),.028,(.02,0,.02),8,8,'head',.8); lr(b,n0)
rg=np.random.default_rng(9)
for i in range(52): y=rg.uniform(-.95,.5); x=rg.uniform(-1,1)*o.wid(y)*.85; z=o.top(y)*(1-(x/o.wid(y))**2)**.5; L=.05+.11*rg.random(); q=A(x,y,z-.01); b.at=q; P=path([q,q+A(x*.2,-.02,L*.6),q+A(x*.4,-.05,L)],6); b.tube('papilla@a:skin',P,.018*np.array([1.3,.8,.6,.55,.6,.25]),6,o.w,.5); b.at=None
b.breed(ao=.2)
