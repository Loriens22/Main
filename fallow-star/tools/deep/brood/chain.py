"""CHAIN: a colony that agreed to be one animal. A float, swimming bells in two rows, and a line of kitchens, fishing threads and lamps for as long as it likes."""
from kin import *
b=Brood('chain','chain',len=7.0,mouth=[0,-1.2],axis='z',frame='stem',bare=['float2'])
n=16; Ls=6.4; C=[(0,0,.0)]+[(.10*math.sin(i*.7),.10*math.cos(i*.9)-.10,-Ls*i/n) for i in range(1,n+1)]; b.bone('root',(0,0,0),(0,0,.4)); b.chain('stem',C,'root'); w=b.along('stem'); Q=path(C,120); t=np.linspace(0,1,120); b.tube('stem:glass',Q,.030*(1-.55*t),8,w,.7); own(b,len(b.parts)-1)
def flt(part,kx,H): bowl(b,part,[(0,H),(.09*kx,H*.97),(.17*kx,H*.70),(.15*kx,H*.28),(.05*kx,.0),(.02,-.04)],[(0,H*.9),(.07*kx,H*.86),(.13*kx,H*.62),(.11*kx,H*.30),(.04*kx,.05),(.02,-.04)],'root',k=36,wob=0.,dens=.9); own(b,len(b.parts)-1)
flt('float@a:glass',1.,.42); flt('float@b:glass',2.2,.80)
b.at=A(0,0,.4); rayfin(b,'float@b:fin',[(0,.34*math.cos(a),.42+.42*math.sin(a)) for a in np.linspace(.35,2.8,18)],[(0,math.cos(a),math.sin(a)) for a in np.linspace(.35,2.8,18)],lambda u:.24*(.5+.5*math.sin(u*pi)),.010,None,'root',9,46,.12,4.); b.at=None
for i in range(16): # swimming bells, two rows
    c=Q[int(3+i*2.6)]; a=(i%2)*pi+.12*i; d=unit(A(math.sin(a),math.cos(a)*.35,.10)); s=unit(np.cross(d,A(0,0,1))); u=np.cross(s,d); L=.42*(1-.018*i); S=[]; ang=np.linspace(0,2*pi,18,endpoint=False)
    for q,r in((.0,.03),(.12,.30),(.35,.44),(.65,.46),(.92,.38),(1.,.30),(.90,.26),(.6,.33),(.3,.27),(.16,.05)): S.append([c+d*(.03+L*q)+(s*math.cos(g)*1.15+u*math.sin(g))*L*r*(1+.10*math.cos(g*4)) for g in ang])
    b.at=c; loft(b,'swim@a:glass',np.array(S),w,.6,np.vstack([np.stack([np.full(18,k/9),np.arange(18)/18],1) for k in range(10)])); own(b,len(b.parts)-1) if False else None; b.at=None
rg=np.random.default_rng(4)
for i in range(34): # kitchens: a leaf, a bag, a thread, a lamp
    k=46+int(i*2.1); c=Q[min(118,k)]; a=i*2.4; d=unit(A(math.sin(a),math.cos(a),-.35)); L=.26+.10*rg.random(); b.at=c; s=unit(np.cross(d,A(0,0,1))); r=np.linspace(0,1,9)[:,None]; x=np.linspace(-1,1,7)[None]; b.sheet('unit@a:glass',c+d*(L*r)[...,None]+s*(L*.42*x*np.sin(np.clip(r*.95+.05,0,1)*pi)**.6)[...,None]+A(0,0,1)*(.05*L*(1-x*x)*(1+0*r))[...,None],.018,w,.6); b.tube('unit@a:gum',path([c,c+d*.10+A(0,0,-.05),c+d*.14+A(0,0,-.16)],7),np.interp(np.linspace(0,1,7),[0,.6,1],[.012,.034,.010]),9,w,.5); b.ball('unit@a:lamp',tuple(c+d*.07+A(0,0,.02)),.017,8,5,w,.4)
    b.tube('line@a:string',path([c,c+d*.20+A(0,0,-.35),c+d*(.35+.2*math.sin(i))+A(0,0,-.95),c+d*.30+A(0,0,-1.5-.4*rg.random())],22),np.linspace(.007,.0025,22),4,w,.3)
    b.ball('unit@b:lamp',tuple(c+d*.10),.062*(1-.012*i),12,8,w,.6,sq=(1,1,1.25)); b.at=None
b.breed(ao=.12)
