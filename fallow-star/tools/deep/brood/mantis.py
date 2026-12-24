"""MANTIS: a folding ruler at prayer. Four stilts, a long neck held upright, a small face that turns all the way to see you, and two arms with saws in them. Some are dressed as leaves; one is dressed as a vicar."""
from dry import *
b=Dry('mantis','mantis',len=2.0,mouth=[.86,.62],legs=4,bare=['crown','spine','lamp','hem'],frame='body')
b.bone('root',(0,0,.0),(0,.25,.05)); b.chain('neck',[(0,.18,.05),(0,.42,.28),(0,.62,.56)],'root'); b.bone('head',(0,.64,.60),(0,.90,.60),'neck_01'); b.chain('spine',[(0,.02,.0),(0,-.32,-.03),(0,-.68,-.05),(0,-1.04,-.02)],'root'); sw=b.along('spine'); nw=b.along('neck')
def f(x,y,z):
    d=rc(x,y,z,(0,.16,.03),(0,-.05,.0),.100,.105); d=smin(d,rc(x,y,z,(0,.18,.05),(0,.40,.27),.072,.054),.04); d=smin(d,rc(x,y,z,(0,.40,.27),(0,.60,.54),.050,.062),.03); d=smin(d,ell(x,y,z,(0,-.46,-.03),(.175,.58,.135)),.05); return d-.008*np.abs(np.sin((y+.0)*pi/.15))**5*ss(-.1,-.2,y)
def bw(v): n=ss(.10,.24,v[:,1]+v[:,2]*.6-.04); s_=ss(.05,-.10,v[:,1]); o_={a:c*n for a,c in nw(v).items()}; [o_.__setitem__(a,c*s_*(1-n)) for a,c in sw(v).items()]; o_['root']=(1-n)*(1-s_); return o_
st=lambda v:np.stack([np.clip((.70-v[...,1])/1.8,0,1),np.arctan2(v[...,2]-np.interp(v[...,1],[-1,0,.2,.6],[-.03,0,.05,.55]),np.abs(v[...,0]))/pi+.5],-1).reshape(-1,2)
b.sculpt('body:shell',f,(-.26,-1.12,-.26),(.26,.74,.72),.0115,7000,True,w=bw,st=st); own(b,0)
b.sculpt('head:shell',lambda x,y,z:smin(ell(x,y,z,(0,.74,.62),(.135,.075,.075)),rc(x,y,z,(0,.76,.60),(0,.88,.50),.055,.022),.05),(-.24,.6,.42),(.24,.96,.76),.0085,2000,True,w='head',st=st); own(b,1); n0=len(b.parts)
eye(b,(.135,.755,.665),.066,(.75,.55,.35),'head',0,22,14); b.bone('jaw_R',(.02,.86,.52),(.03,.92,.47),'head'); b.spike('jaw:horn',(.022,.85,.52),(.006,.925,.455),.020,(.018,0,0),7,5,'jaw_R',.3)
feelers(b,'feel:string','fe_R',(.045,.80,.68),(.35,1,.9),.62,.009,'head','feel',3,.1,.5,18,20)
def arm(v,W,L):
    p=A(.05,.52,.42); P=[p,p+A(.10,.14,-.16*L),p+A(.12,.40*L,.18*L),p+A(.05,.62*L,-.20*L),p+A(.03,.66*L,-.46*L)]; nm='claw'+v+'_R'; limb(b,f'claw@{v}:shell',nm,P,(.040,.050*W,.062*W,.034*W,.012),'neck_01','claw',flat=.55,k=12,cuff=.10); b.at=p
    for i in range(10): q=.10+.085*i; c=P[1]*(1-q)+P[2]*q; b.spike(f'claw@{v}:tooth',tuple(c+A(0,.03,-.045*W)),tuple(c+A(-.01,.075+.03*(i%3==0),-.085*W-.05*(i%3==0))),.012*W,(0,0,0),6,4,nm+'_01',.3)
    for i in range(12): q=.08+.075*i; c=P[2]*(1-q)+P[3]*q; b.spike(f'claw@{v}:tooth',tuple(c+A(0,-.02,-.01)),tuple(c+A(0,-.075,-.035)),.010*W,(0,0,0),5,4,nm+'_02',.25)
    b.spike(f'claw@{v}:tooth',tuple(P[3]),tuple(P[3]+A(-.01,-.16*L,.04)),.022*W,(0,.0,-.04),7,7,nm+'_02',.5); b.at=None
arm('a',1.,1.); arm('b',1.9,.86); arm('c',.8,1.42)
prof=[(0,0),(.12,.05),(.50,.34),(.86,-.24),(1.02,-.62)]; legs3(b,[((.08,.14,-.05),.55,.86,(.026,.030,.022,.016,.006),prof),((.09,-.08,-.06),-.50,.96,(.026,.030,.022,.016,.006),prof)],part='leg:shell',k=8,spikes=2,sp=.07)
half(b,'wing@a:leaf',np.linspace(.06,-1.12,24),lambda t:.20*(math.sin(min(1,t*.88+.22)*pi)**.6)+.004,lambda t:.165*(math.sin(min(1,t*.80+.35)*pi)**.7)+.01,.0,.0,1.9,.007,sw,lambda P:np.stack(np.broadcast_arrays(.5+0*np.linspace(0,1,P.shape[0])[:,None],np.linspace(0,1,P.shape[1])[None]),-1).reshape(-1,2),13)
P=np.array([[(x*.42*(math.sin(min(1,q*.9+.08)*pi)**.7),.02-1.25*q,.13-.05*x+.03*math.sin(q*17)*x) for x in np.linspace(0,1,11)] for q in np.linspace(0,1,20)]); b.sheet('wing@b:wing',P,.006,sw,1.2,np.stack(np.broadcast_arrays(np.linspace(.1,1,20)[:,None],np.linspace(0,1,11)[None]),-1)); own(b,len(b.parts)-1)
P=np.array([[A(0,.18,.05)*(1-q)+A(0,.60,.54)*q+A(x*(.05+.26*math.sin(min(1,q*.9+.1)*pi)**.6),-.02*x,.02+.05*x+.02*math.sin(q*21)*x) for x in np.linspace(0,1,9)] for q in np.linspace(0,1,16)]); b.sheet('hem@a:leaf',P,.008,nw,.9,np.stack(np.broadcast_arrays(np.linspace(0,1,16)[:,None],np.linspace(0,1,9)[None]),-1)); own(b,len(b.parts)-1)
b.at=A(.03,.74,.69); b.spike('crown@a:horn',(.03,.73,.67),(.09,.70,.90),.026,(-.02,.03,0),8,7,'head',.4); b.at=None; lr(b,n0)
for i in range(8): y=-.10-.12*i; b.spike('spine@a:horn',(0,y,.095),(0,y-.09,.24),.020,(0,-.02,0),6,5,sw,.4); own(b,len(b.parts)-1); b.ball('lamp@a:lamp',(0,y,-.155+.02*abs(i-3)),.018,8,5,sw,.3); own(b,len(b.parts)-1)
b.meta['foot']=-.69; b.breed(ao=.25)
