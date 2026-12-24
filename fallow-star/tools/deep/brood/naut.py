"""NAUT: a ship with a tenant. A chambered coil that hangs upright, a leather hood, ninety fingers; smooth, or ribbed, or a straight horn, or set with spikes like a mine."""
from kin import *
b=Brood('naut','naut',len=2.0,mouth=[.75,-.45],axis='z',bare=['sail'])
b.bone('root',(0,0,0),(0,.3,0)); b.bone('head',(0,.36,-.40),(0,.72,-.46),'root')
def coil(v,**k):
    S,C,R=shellcoil(**k); off=A(0,.10,.16); S=S+off; n,m=S.shape[:2]; s=np.linspace(1,0,n)[:,None]; st=np.stack(np.broadcast_arrays(s,.5+.5*np.abs(np.cos(np.linspace(0,2*pi,m,endpoint=False)))[None]*np.sign(np.cos(np.linspace(0,2*pi,m,endpoint=False)))[None]),-1).reshape(-1,2); loft(b,f'shell@{v}:shell',S,'root',1.4,st); own(b,len(b.parts)-1); return S,C+off
S,C=coil('a',turns=2.2,r0=.045,r1=.56,wid=.60,ribs=0.,sh=.86,flare=1.06); coil('b',turns=2.6,r0=.04,r1=.60,wid=.52,ribs=.13,rib_n=54,sh=.80,sq=2.8,flare=1.1); coil('c',turns=2.3,r0=.045,r1=.55,wid=.56,sh=.95,spine=.75,spine_n=17,flare=1.05,ribs=.04,rib_n=34)
P=path([(0,.34,-.38),(0,.10,.02),(0,-.45,.55),(0,-1.25,1.05),(0,-1.75,1.32)],60); t=np.linspace(0,1,60); b.tube('shell@d:shell',P,(.34*(1-t)**.8+.012)*(1+.05*np.abs(np.sin(t*38*pi))),30,'root',1.4); own(b,len(b.parts)-1)
m=S[-1].mean(0); 
def f(x,y,z): d=ell(x,y,z,(0,.40,-.38),(.255,.27,.27)); d=smin(d,ell(x,y,z,(0,.42,-.16),(.215,.24,.13)),.05); d=smin(d,rc(x,y,z,(0,.36,-.60),(0,.62,-.76),.075,.055),.05); d=smax(d,-rc(x,y,z,(0,.50,-.69),(0,.78,-.85),.035,.045),.012); return smax(d,-ell(x,y,z,(0,.74,-.43),(.13,.12,.12)),.04)-.006*np.sin(x*44)*np.sin(y*39)*np.sin(z*41)
b.sculpt('body:skin',f,(-.34,.05,-.92),(.34,.80,.05),.0125,7000,True,w='head',st=lambda v:np.stack([np.clip((.75-v[:,1])/.7,0,1),np.clip((v[:,2]+.8)/.8,0,1)],1)); n0=len(b.parts); eye(b,(.215,.47,-.34),.072,(.95,.28,.05),'head',.22); rg=np.random.default_rng(1)
for i in range(16):
    a=(i+.5)/16*pi; r=.075+.055*(i%2); P0=A(math.sin(a)*r,.66,-.43+math.cos(a)*r); L=.34+.34*rg.random(); d=A(math.sin(a),0,math.cos(a)); q=path([P0,P0+A(0,L*.45,0)+d*L*.22,P0+A(0,L*.8,-.04)+d*L*.42,P0+A(0,L,-.10)+d*L*.52],14); nm=f'arm_{i:02d}x_R'; b.chain(nm,[q[0],q[6],q[13]],'head'); b.at=P0; b.tube('arm@a:skin',q,.021*(1-.55*np.linspace(0,1,14)),7,b.along(nm),.6); b.at=None; auto(b,{nm:'arm'})
lr(b,n0); rayfin(b,'sail@a:fin',[(0,.10+.50*math.cos(a)*1.4,.20+.62*math.sin(a)*1.25) for a in np.linspace(.6,2.6,14)],[(0,math.cos(a),math.sin(a)) for a in np.linspace(.6,2.6,14)],lambda u:.42*(.4+.6*math.sin(u*pi)),.010,None,'root',14,44,.05,2.,spiny=.2); b.meta['axis']='z'; b.breed(ao=.3)
