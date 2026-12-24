"""SPIDER: legs, and somewhere among them an afterthought. Eight or ten stilts with knees above the body, a trunk like a clothes-peg, a tube to drink with."""
from kin import *
b=Brood('spider','spider',len=1.5,mouth=[.50,-.02],legs=8,bare=['egg','horn','hair'])
b.bone('root',(0,0,0),(0,.3,0)); b.bone('head',(0,.26,.02),(0,.62,-.02),'root')
def f(x,y,z):
    a=np.abs(x); d=rc(x,y,z,(0,-.36,.0),(0,.28,.01),.085,.10); 
    for i in range(4): d=smin(d,rc(a,y,z,(.05,.24-.17*i,.0),(.20,.27-.20*i,.02),.062,.052),.035); d=smin(d,ell(x,y,z,(0,.24-.17*i,.075),(.055,.05,.05)),.03)
    d=smin(d,rc(x,y,z,(0,.30,.0),(0,.66,-.03),.055,.070),.03); d=smin(d,rc(x,y,z,(0,.66,-.03),(0,.74,-.035),.05,.02),.02); d=smin(d,rc(x,y,z,(0,-.38,0),(0,-.58,.05),.040,.020),.03); return smin(d,rc(x,y,z,(0,.30,.09),(0,.31,.17),.045,.030),.02)
b.sculpt('body:shell',f,(-.30,-.64,-.16),(.30,.80,.24),.0088,7000,True,w=lambda v:{'root':1-ss(.24,.36,v[:,1])*(v[:,2]<.075),'head':ss(.24,.36,v[:,1])*(v[:,2]<.075)},st=lambda v:np.stack([np.clip((.72-v[:,1])/1.35,0,1),np.arctan2(v[:,2],np.abs(v[:,0]))/pi+.5],1)); n0=len(b.parts); eye(b,(.020,.325,.17),.018,(.8,.5,.3),'root',0,12,8); eye(b,(.018,.30,.175),.014,(.8,-.6,.3),'root',0,10,7)
for i in range(4):
    a=.95-.62*i; d=A(math.cos(a),math.sin(a),0); p=A(.18,.265-.195*i,.02); L=1.12+.10*math.sin(i*1.4); limb(b,'leg@a:shell',f'leg_{i}_R',[p,p+d*.20*L+A(0,0,.06),p+d*.62*L+A(0,0,.52),p+d*1.05*L+A(0,0,.16),p+d*1.30*L+A(0,0,-.46)],(.046,.050,.036,.026,.006),'root','leg',k=11,spikes=3,sp=.05,seed=i,cuff=.22,neck=.66)
    b.at=p; [b.spike('hair@a:hair',tuple(p+d*(.20+.42*t)*L+A(0,0,.06+.46*t)),tuple(p+d*(.20+.42*t)*L+A(0,0,.06+.46*t)+A(rgx,rgy,.16)),.005,(0,0,0),4,4,f'leg_{i}_R_01',.4) for t,rgx,rgy in zip(np.linspace(.05,.95,11),np.sin(np.arange(11)*2.1)*.10,np.cos(np.arange(11)*1.7)*.10)]; b.at=None
limb(b,'palp@a:shell','plp_R',[(.045,.60,.0),(.11,.70,.04),(.14,.84,-.01),(.11,.94,-.10)],(.018,.018,.014,.004),'head','palp',k=8); b.at=A(.06,.16,-.05); [b.ball('egg@a:gem',(.07+.05*math.cos(i*2.4)*(.4+.12*i),.10+.07*math.sin(i*2.4)*(.4+.12*i),-.13-.012*i),.042,10,7,'root',.6) for i in range(8)]; b.at=None; b.spike('horn@a:horn',(.04,.20,.10),(.10,.10,.34),.024,(0,0,0),7,7,'root',.8); lr(b,n0); b.meta['foot']=-.44; b.breed(ao=.25)
