"""SQUID: a coat sleeve with ten opinions. Mantle, two fins, eight arms and two long clubs, a jet under the chin. The arms keep their own counsel."""
from kin import *
b=Brood('squid','squid',len=3.4,mouth=[-.1,0],bare=['hook','hood'])
# swims either way; ahead (+y) is the arms' side
T=[(.32,.10,.10,.10,0),(.22,.155,.15,.15,0),(.06,.165,.155,.155,0),(-.05,.15,.145,.145,0),(-.10,.205,.20,.20,0),(-.22,.235,.225,.225,0),(-.60,.245,.235,.235,0),(-1.0,.215,.205,.205,0),(-1.35,.150,.145,.145,0),(-1.62,.075,.072,.072,0),(-1.78,.012,.012,.012,0)]; base=body(T,2.)
def f(x,y,z): a=np.abs(x); d=base(x,y,z); d=smin(d,ell(a,y,z,(.135,.08,.02),(.075,.10,.085)),.04); d=smin(d,rc(x,y,z,(0,-.12,-.17),(0,.13,-.215),.060,.040),.03); d=smax(d,-rc(x,y,z,(0,.02,-.20),(0,.30,-.23),.026,.030),.01); return d-.006*np.exp(-((np.arctan2(x,z)*1.0)/.06)**2)*ss(-.1,-.2,y)
b.bone('root',(0,0,0),(0,-.25,0)); b.chain('mantle',[(0,-.12,0),(0,-.55,0),(0,-1.0,0),(0,-1.40,0),(0,-1.75,0)],'root'); b.bone('head',(0,0,0),(0,.28,0),'root'); mw=b.along('mantle'); w=lambda v:{**{k:c*ss(-.06,-.20,v[:,1]) for k,c in mw(v).items()},'root':np.clip(1-ss(-.06,-.20,v[:,1])-ss(-.02,.10,v[:,1]),0,1),'head':ss(-.02,.10,v[:,1])}
b.sculpt('body:skin',f,(-.33,-1.85,-.35),(.33,.42,.33),.0125,12000,True,w=w,st=lambda v:np.stack([np.clip((.32-v[:,1])/2.1,0,1),np.arctan2(v[:,2],np.abs(v[:,0]))/pi+.5],1)); n0=len(b.parts); eye(b,(.178,.08,.03),.075,(.97,.05,.15),'head',.18)
def arm(name,a,L,r,k,g,part,club=0.,curl=.0):
    d=A(math.sin(a),0,math.cos(a)); P0=A(0,.27,0)+d*.085; P=path([P0,P0+A(0,L*.30,0)+d*L*.10,P0+A(0,L*.62,0)+d*L*(.17+curl),P0+A(0,L,0)+d*L*(.14-curl)],34); C=[P[int(round(i*33/k))] for i in range(k+1)]; b.chain(name,C,'head'); w_=b.along(name); t=np.linspace(0,1,34); R=r*(1-.93*t**.85); 
    if club: R=np.interp(t,[0,.05,.74,.80,.90,1],[r,r*.72,r*.55,r*1.5,r*1.7,r*.12]); 
    b.at=P0; b.tube(part+':skin',P,R,12,w_,.9); inn=-d
    for i in range(3 if not club else 20,31 if not club else 33): # cups in two rows on the inside
        if i>32: break
        T_=unit(P[min(33,i+1)]-P[i-1]); sd=unit(np.cross(T_,inn)); q=P[i]+inn*R[i]*.9
        for s in(1,-1): c=q+sd*s*R[i]*.52; b.ball(part+':gum',tuple(c),R[i]*.42,7,4,w_,.5,sq=(1,1,1),ax=tuple(inn))
        if club or i%3==0: b.spike('hook@a:horn',tuple(q),tuple(q+inn*R[i]*1.9+T_*R[i]*.6),R[i]*.30,tuple(-T_*R[i]*.5),5,4,w_,.8)
    b.at=None; auto(b,{name:g})
for i,a in enumerate((.36,1.06,1.86,2.72)): arm(f'arm_{i}_R',a,1.02-.05*i,.047,4,'arm','arm@a')
arm('club_R',1.46,2.05,.030,6,'club','club@a',1.,.03)
for v,(L,nm) in dict(a=(.40,'fin_R'),b=(.52,'finb_R')).items():
    Y=np.linspace(-1.02,-1.70,14) if v=='a' else np.linspace(-.16,-1.72,26); X=[float(np.interp(-y,[-t[0] for t in T],[t[1] for t in T])) for y in Y]; b.at=A(.12,-1.35 if v=='a' else -.9,0); rayfin(b,f'fin@{v}:fin',[(x*.95,y,.01) for x,y in zip(X,Y)],[(1,.35-.95*i/(len(Y)-1),.05) for i in range(len(Y))],lambda u:L*(math.sin(min(1,u*1.02+.02)*pi)**.75)+.01,.020,nm,'mantle_02' if v=='a' else 'mantle_01',16,44 if v=='a' else 60,.04 if v=='a' else .10,1. if v=='a' else 3.,2); b.at=None; auto(b,{nm:'fin'})
lr(b,n0); b.at=A(0,.30,0); b.spike('beak:horn',(0,.30,.01),(0,.40,-.01),.040,(0,0,.015),9,6,'head',.7); b.at=None
# a cape between the arms, for the ones that want to look larger
R_=[(math.sin(a)*.10,.29,math.cos(a)*.10) for a in np.linspace(0,2*pi,49)]; D_=[(math.sin(a)*.62,.80,math.cos(a)*.62) for a in np.linspace(0,2*pi,49)]; names=[('arm_%d_%s'%(i,s),(1 if s=='R' else -1)*a) for s in 'RL' for i,a in enumerate((.36,1.06,1.86,2.72))]
def hoodw(v):
    an=np.arctan2(v[:,0],v[:,2]); L=np.hypot(v[:,1]-.27,np.hypot(v[:,0],v[:,2])-.085); q={}; tot=0
    for nm,a in names:
        da=np.abs((an-a+pi)%(2*pi)-pi); k=ss(.85,.0,da); t=L/.98*4
        for j in range(4): u=k*np.clip(1-np.abs(t-(j+.5)),0,1)**1; u=np.where((j==0)&(t<.5),k,u); q[f'{nm}_{j:02d}']=u; tot=tot+u
    return {k:c/np.maximum(tot,1e-6) for k,c in q.items()}
b.at=A(0,.27,0); rayfin(b,'hood@a:web',R_,D_,lambda u:.66+.10*math.cos(u*2*pi*8),.010,None,hoodw,18,97,wave=0.); b.at=None; b.breed(ao=.25)
