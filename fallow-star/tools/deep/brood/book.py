"""BOOK: a ledger that got away. Flies through the water by its covers, the pages fluttering after; a ribbon for a tail, a clasp for a mouth. Reads whoever reads it."""
from kin import *
b=Brood('book','ray',len=2.2,mouth=[.62,0],frame='cover',bare=['clasp','quill','lamp'],wings='wing')
b.bone('root',(0,0,0),(0,.5,0)); b.chain('wing_#',[(.05,0,.0),(.36,0,.03),(.68,0,.06),(1.02,0,.09)],'root',True); b.chain('spine',[(0,-.62,0),(0,-.85,0),(0,-1.12,0),(0,-1.42,0),(0,-1.75,0)],'root'); sw=b.along('spine')
def wx(v,soft=.10):
    a=np.abs(v[:,0]); o={'root':1-ss(.02,.12,a)}; k=ss(.02,.12,a)
    for s,m in(('L',v[:,0]<0),('R',v[:,0]>=0)): X=[.36,.68]; o[f'wing_{s}_00']=k*m*(1-ss(X[0]-soft,X[0]+soft,a)); o[f'wing_{s}_01']=k*m*ss(X[0]-soft,X[0]+soft,a)*(1-ss(X[1]-soft,X[1]+soft,a)); o[f'wing_{s}_02']=k*m*ss(X[1]-soft,X[1]+soft,a)
    return o
def leaf(part,W,H,z,th,cur,k=33,rag=0.,dens=1.,seed=0):
    X=np.linspace(-1,1,k); Y=np.linspace(.62,-.62,19)*H/.62; P=np.array([[(x*W*(1-rag*abs(math.sin(y*23+seed))*(abs(x)>.97)),y*(1+rag*math.sin(x*29+seed)*(abs(y)>H*.97)),z(abs(x))+cur*math.sin(y*4+seed)*abs(x)**2) for x in X] for y in Y]); b.sheet(part,P,th,wx,dens,np.stack(np.broadcast_arrays(np.linspace(0,1,19)[:,None],.5+.5*np.abs(X)[None]),-1)); own(b,len(b.parts)-1)
sp=lambda u:.055*math.exp(-(u/.10)**2)*-1+.09*u; leaf('cover@a:shell',1.04,.68,sp,.040,.0,41); b.meta['frame']='cover'
for j in range(7): f=j/6; leaf('page@a:cloth',.98-.03*f,.63,lambda u,f=f:sp(u)+.030+.070*f*math.sin(min(1,u*3+.05)*pi/2)+(.05+.30*f)*u**2*(.4+.6*f),.006,.010+.012*f,29,.004,.8,j*1.7)
for j in range(7): f=j/6; leaf('page@b:web',.92-.05*f,.60,lambda u,f=f:sp(u)+.030+.070*f*math.sin(min(1,u*3+.05)*pi/2)+(.05+.42*f)*u**2,.006,.03+.03*f,29,.05,.8,j*2.3)
Q=path([(0,-.60,.0),(.02,-.85,.01),(-.02,-1.12,.0),(.02,-1.42,.01),(0,-1.78,.0)],30); b.sheet('tail@a:cloth',np.array([[q+A(x*.055,(.05*(1-abs(x)*2) if i==29 else 0),.012*math.sin(i*.8)) for x in(-1,-.5,0,.5,1)] for i,q in enumerate(Q)]),.008,sw,.6); b.parts[-1]['b']=b.parts[-1]['v'].copy()
for i in range(3): P=path([(.02*(i-1),-.60,.02),(.10*(i-1),-.95,.03),(.18*(i-1),-1.35,.0),(.20*(i-1),-1.72+.1*abs(i-1),.02)],26); b.tube('tail@b:string',P,.012,6,sw,.4); b.parts[-1]['b']=b.parts[-1]['v'].copy(); b.at=P[-1]; b.ball('tail@b:gem',tuple(P[-1]),.032,9,6,'spine_03',.3); b.at=None
b.sculpt('head:skin',lambda x,y,z:smin(ell(x,y,z,(0,.66,.045),(.13,.15,.085)),rc(x,y,z,(0,.60,.0),(0,-.62,-.02),.060,.050),.05)-.012*np.abs(np.sin(y*16))**10,(-.2,-.72,-.12),(.2,.88,.18),.0115,3000,True,w='root',st=lambda v:np.stack([np.clip((.8-v[:,1])/1.5,0,1),np.clip(.5+v[:,2]*4,0,1)],1)); own(b,len(b.parts)-1); n0=len(b.parts); eye(b,(.085,.735,.095),.042,(.75,.45,.5),'root',.34)
for y in(.55,-.55): b.tube('corner@a:iron',np.array([(1.045,y*1.24,.085),(1.045,y*.86,.085),(.80,y*1.24,.065),(1.045,y*1.24,.085)]),.022,7,wx,.4); own(b,len(b.parts)-1); b.ball('lamp@a:lamp',(.98,y*1.1,.115),.026,9,6,wx,.4); own(b,len(b.parts)-1)
feel(b,'feel:string','fe_R',[(.05,.80,.08),(.14,.98,.16),(.22,1.10,.14)],.010,.003,'root',2); auto(b,{'fe_R':'feel'}); b.at=A(.05,.80,.0); b.spike('clasp@a:iron',(.05,.78,.02),(.03,1.02,-.03),.030,(.09,.02,0),9,8,'root',.5); b.at=None; lr(b,n0)
b.at=A(0,.55,.08); b.tube('quill@a:string',path([(0,.50,.06),(.02,.42,.42),(.06,.22,.80)],16),np.linspace(.013,.004,16),6,'root',.4); X=path([(0,.46,.24),(.02,.42,.42),(.06,.22,.80)],16); b.sheet('quill@a:hair',np.array([[X[j]+A(0,1,.4)*x*.075*math.sin(min(1,j/15*.95+.08)*pi)**.6 for x in np.linspace(-1,1,7)] for j in range(16)]),.004,'root',.5); b.at=None; b.breed(ao=.2)
