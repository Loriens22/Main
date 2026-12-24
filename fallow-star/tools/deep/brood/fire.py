"""FIRE: a sleeve of ten thousand lodgers, all of whom put the light on when one does. Open at one end; some are long enough to swim inside."""
from kin import *
b=Brood('fire','fire',len=5.0,mouth=[2.4,0],frame='body',bare=['frill','band'])
n=10; b.bone('root',(0,2.2,0),(0,2.6,0)); b.chain('spine',[(0,2.2-.48*i,0) for i in range(n+1)],'root'); sw=b.along('spine'); w=lambda v:{**{k:c*ss(2.4,2.1,v[:,1]) for k,c in sw(v).items()},'root':ss(2.1,2.4,v[:,1])}
def sleeve(part,bump,m,k,seedn): 
    Y=np.concatenate([np.linspace(2.45,-2.45,m),np.linspace(-2.50,2.40,14)]); a=np.linspace(0,2*pi,k,endpoint=False); S=[];st=[]
    for i,y in enumerate(Y):
        out=i<m; u=(2.45-y)/4.9; R=(.46*(1-.62*u**1.6)+.03)*(1 if u<.97 else .5); row=[]
        for j,g in enumerate(a): h=bump*max(0,math.sin(i*pi/2*1.+.0)*math.sin((j+(i//2%2))*pi/2*1.+.0))**1. if out else 0; r=(R*(1+.03*math.sin(g*3+y*2)) if out else R*.80)+h; row.append((math.cos(g)*r,y,math.sin(g)*r))
        S.append(row); st.append(np.stack([np.full(k,min(1,max(0,u))),np.abs(((np.arange(k)/k+.25)%1)*2-1)],1))
    loft(b,part,np.array(S),w,1.,np.vstack(st),False); own(b,len(b.parts)-1)
sleeve('body:glass',.050,104,64,0)
rg=np.random.default_rng(1); G=(3-5**.5)*pi
for i in range(330): y=2.35-4.7*i/330; u=(2.45-y)/4.9; R=.46*(1-.62*u**1.6)+.045; a=i*G; d=A(math.cos(a),0,math.sin(a)); c=d*R+A(0,y,0); b.at=c; b.spike('body:glass',tuple(c-d*.02),tuple(c+d*.10+A(0,.05,0)),.030,(0,0,0),6,3,w,.35,.5); (i%2==0) and b.ball('spot:lamp',tuple(c-d*.03),.022,7,4,w,.35); b.at=None
own(b,1); rayfin(b,'frill@a:web',[(math.cos(a)*.47,2.44,math.sin(a)*.47) for a in np.linspace(0,2*pi,49)],[(math.cos(a)*.9,.7,math.sin(a)*.9) for a in np.linspace(0,2*pi,49)],lambda u:.42+.08*math.cos(u*2*pi*9),.012,None,'root',12,97,wave=0.,edge=0.)
b.breed(ao=.3)
