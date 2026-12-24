"""POD: small glass drops with one red eye and enormous oars. Feathers on the feelers, eggs in two bags, a forked tail; the crumbs everything else lives on, when they are not a metre long."""
from kin import *
b=Brood('pod','pod',len=1.7,mouth=[.50,-.12],bare=['egg','fan'])
b.bone('root',(0,.10,0),(0,.4,0)); b.chain('spine',[(0,-.12,0),(0,-.38,-.01),(0,-.60,-.02),(0,-.82,-.02)],'root')
f=body([(.62,.05,.05,.05,-.02),(.52,.15,.15,.13,-.01),(.32,.225,.235,.20,0),(.08,.235,.245,.205,0),(-.10,.20,.205,.18,0),(-.18,.15,.155,.14,0)],2.1); b.sculpt('body:glass',lambda x,y,z:f(x,y,z)+.010*np.exp(-((y-.20)/.014)**2)+.010*np.exp(-((y-.04)/.012)**2),(-.28,-.24,-.26),(.28,.68,.29),.0105,6000,True,w='root',st=lambda v:np.stack([np.clip((.6-v[:,1])/1.5,0,1),np.arctan2(v[:,2],np.abs(v[:,0]))/pi+.5],1))
Q=[(-.14,0,.125,.125,.11),(-.26,0,.105,.105,.095),(-.38,-.01,.080,.080,.075),(-.50,-.015,.062,.062,.058),(-.64,-.02,.048,.048,.045)]; segs(b,'body:glass',Q,['spine_00','spine_00','spine_01','spine_01'],.2,22,.05,1.,0,2.)
b.ball('gut:gum',(0,.10,.02),.075,14,9,'root',.7,sq=(.9,2.6,.9)); own(b,len(b.parts)-1); b.ball('eye:eye',(0,.50,.13),.055,16,10,'root',1.,ax=(0,.7,.6)); n0=len(b.parts)
P=path([(.07,.56,.03),(.42,.66,.10),(.82,.46,.12),(1.12,.10,.05)],40); C=[P[int(round(i*39/5))] for i in range(6)]; b.chain('oar_R',C,'root'); w_=b.along('oar_R'); b.at=P[0]; b.tube('oar@a:string',P,np.linspace(.024,.007,40),7,w_,.8); 
for i in range(3,40): d=A(.12,-1,-.25)*(.07+.15*math.sin(i/40*pi)); b.sheet('oar@a:hair',np.array([[P[i]+unit(P[i]-P[i-1])*c*.0045+d*r for c in(-1,1)] for r in np.linspace(0,1,4)]),.002,w_,.35)
b.sheet('oar@b:fin',np.array([[P[i]+A(.10,-1,-.2)*r*(.10+.30*math.sin(i/39*pi)) for i in range(0,40)] for r in np.linspace(0,1,8)]),.006,w_,.9); b.tube('oar@b:string',P,np.linspace(.024,.007,40),7,w_,.7); b.at=None; auto(b,{'oar_R':'oar'})
for i in range(5): p=A(.10,.34-.10*i,-.15); limb(b,'leg:hair',f'leg_{i}_R',[p,p+A(.05,.0,-.16),p+A(.08,-.08,-.32)],(.017,.014,.003),'root','leg',k=6)
P=path([(.018,-.60,-.02),(.07,-.90,-.02),(.18,-1.32,.02)],12); b.at=P[0]; b.tube('tail@a:string',P,np.linspace(.024,.006,12),6,'spine_02',.6); [b.tube('tail@a:hair',path([P[11],P[11]+A(.05*j,-.20,.03*j)],5),np.linspace(.005,.0015,5),4,'spine_02',.3) for j in(-1,0,1,2)]; b.at=None; b.at=A(.08,-.20,-.05); b.ball('egg@a:gem',(.17,-.40,-.07),.10,16,10,'spine_00',.8,sq=(.9,1.7,.9)); b.at=None
lr(b,n0); feel(b,'fan@a:string','fan',[(0,-.16,.12),(0,-.50,.42),(0,-.95,.55)],.010,.003,'root',2); auto(b,{'fan':'fan'}); b.breed(ao=.15)
