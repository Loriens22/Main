"""BROLLY: opens, closes, and is somewhere else. Eight ribs under black silk, a stem, a crook that holds on to things; patched, frilled, or down to the wires."""
from kin import *
b=Brood('brolly','bell',len=2.6,mouth=[0,.2],axis='z',frame='silk',bare=['frill','lamp'],rim=8,fold=1)
b.bone('root',(0,0,0),(0,0,.6)); N=8; R=1.10; top=.95; pr=lambda r:top-.62*r**2.1-.06*r
for i in range(N): a=i/N*2*pi; d=A(math.sin(a),math.cos(a),0); b.chain(f'rim_{i:02d}x',[d*R*r+A(0,0,pr(r)) for r in(.03,.36,.70,1.0)],'root')
def w(v):
    r=np.hypot(v[:,0],v[:,1])/R; a=np.arctan2(v[:,0],v[:,1])/(2*pi)*N; q={}; k=ss(.01,.10,r); q['root']=1-k; g=np.clip((r-.03)/.97,0,.999)*3
    for i in range(N):
        m=np.clip(1-np.abs((a-i+N/2)%N-N/2),0,1)
        for j in range(3): q[f'rim_{i:02d}x_{j:02d}']=k*m*np.where(j==0,np.clip(1.5-g,0,1),np.where(j==1,np.clip(1-np.abs(g-1.5),0,1),np.clip(g-1.5,0,1)))
    return q
a=np.linspace(0,2*pi,129)
def silk(v,hole=0.,scal=.13):
    X=[];st=[]
    for r in np.linspace(.0,1,26):
        sg=np.abs(np.sin(a*N/2)); e=1-scal*sg**.8*r**3; X.append(np.stack([np.sin(a)*R*r*e,np.cos(a)*R*r*e,np.array([pr(r)+0*q for q in a])-.10*sg*r**1.5*(1-.4*r)],1)); st.append(np.stack([np.full(129,r),a/(2*pi)],1))
    b.sheet(f'silk@{v}:cloth',np.array(X),.012,w,1.,np.array(st)); own(b,len(b.parts)-1)
silk('a'); 
for i in range(N): # only some of the panels are left
    if i in(2,5): continue
    aa=np.linspace(i/N*2*pi,(i+1)/N*2*pi,13); X=np.array([[A(math.sin(q)*R*r,math.cos(q)*R*r,pr(r)-.10*math.sin((q-aa[0])/(aa[-1]-aa[0])*pi)*r**1.5)*A(1-.0*r,1,1)*A(1,1,1) for q in aa] for r in np.linspace(0,.55+.40*abs(math.sin(i*2.3)),16)]); b.sheet('silk@b:cloth',X,.010,w,.8,np.stack(np.broadcast_arrays(np.linspace(0,1,16)[:,None],((aa)/(2*pi))[None]),-1)); own(b,len(b.parts)-1)
for i in range(N):
    q=i/N*2*pi; d=A(math.sin(q),math.cos(q),0); P=np.array([d*R*r+A(0,0,pr(r)-.018) for r in np.linspace(.02,1.03,24)]); b.tube('rib:iron',P,np.linspace(.015,.009,24),7,w,.5); own(b,len(b.parts)-1); b.ball('rib:horn',tuple(P[-1]+d*.015),.020,8,6,f'rim_{i:02d}x_02',.3); own(b,len(b.parts)-1); m=d*R*.42+A(0,0,pr(.42)-.03); b.at=None; b.tube('rib:iron',np.array([A(0,0,.38)+(m-A(0,0,.38))*t+A(0,0,-.03*math.sin(t*pi)) for t in np.linspace(0,1,9)]),.010,6,lambda v,i=i:{'root':1-ss(.05,.42,np.hypot(v[:,0],v[:,1])),f'rim_{i:02d}x_00':ss(.05,.42,np.hypot(v[:,0],v[:,1]))},.4); own(b,len(b.parts)-1); b.at=A(*(d*R)); b.ball('lamp@a:lamp',tuple(d*R*1.0+A(0,0,pr(1.)-.07)),.032,9,6,f'rim_{i:02d}x_02',.4); b.at=None
b.chain('stem',[(0,0,.30),(0,0,-.10),(0,0,-.50),(0,0,-.90)],'root'); sw=b.along('stem'); ww=lambda v:{**{k:c*ss(.36,.24,v[:,2]) for k,c in sw(v).items()},'root':ss(.24,.36,v[:,2])}; b.tube('stem:shell',np.array([(0,0,z) for z in np.linspace(1.02,-.78,40)]),.026,11,ww,.8); own(b,len(b.parts)-1); b.spike('stem:horn',(0,0,1.0),(0,0,1.28),.030,(0,0,0),8,6,'root',.4); own(b,len(b.parts)-1)
b.at=A(0,0,-.70); b.tube('crook@a:horn',path([(0,0,-.72),(0,0,-1.10),(0,.12,-1.30),(0,.28,-1.22),(0,.30,-1.04)],30),.040,13,'stem_02',.8); b.tube('crook@b:horn',path([(0,0,-.72),(0,0,-.92),(0,.0,-1.05)],14),np.interp(np.linspace(0,1,14),[0,.5,.8,1],[.030,.045,.085,.05]),14,'stem_02',.7); b.ball('crook@b:horn',(0,.10,-1.04),.085,16,10,'stem_02',.7,sq=(.8,1.5,.8)); b.spike('crook@b:horn',(0,.18,-1.04),(0,.42,-1.09),.035,(0,0,.02),9,8,'stem_02',.5,flat=.6); b.at=None; n0=len(b.parts); eye(b,(.050,.0,.30),.040,(.95,.3,.05),'root',.3,16,10); lr(b,n0); b.at=A(0,0,.35); b.ball('head:skin',(0,0,.32),.080,18,12,'root',.8,sq=(1,1,1.5)); b.at=None
for i in range(6): q=i/6*2*pi; hang(b,'mouth@a:string',f'fee_{i:02d}x',(math.sin(q)*.05,math.cos(q)*.05,.24),.75,.014,.004,'root','mouth',4,6,16,.06,i,.4)
rayfin(b,'frill@a:fin',[(math.sin(q)*R*.965,math.cos(q)*R*.965,pr(1.)-.0) for q in a],[(math.sin(q)*.5,math.cos(q)*.5,-1) for q in a],lambda u:.17,.008,None,w,9,220,wave=.35,ripple=40.); own(b,len(b.parts)-1); b.breed(ao=.2)
