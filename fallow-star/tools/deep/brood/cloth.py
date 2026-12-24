"""CLOTH: a square of something, airing itself. Lifts in the middle, trails at the corners, has a hem, and tassels; nobody has seen the table."""
from kin import *
b=Brood('cloth','cloth',len=2.6,mouth=[0,0],axis='z',frame='body',bare=['tassel','lamp','bag'],rim=8)
b.bone('root',(0,0,.0),(0,0,.3)); N=8
for i in range(N): a=i/N*2*pi; d=A(math.sin(a),math.cos(a),0)*(1.32 if i%2 else 1.); b.chain(f'rim_{i:02d}x',[d*.28+A(0,0,.20),d*.62+A(0,0,.10),d*.95+A(0,0,-.10),d*1.25+A(0,0,-.40)],'root')
def w(v):
    r=np.maximum(np.abs(v[:,0]),np.abs(v[:,1])); a=np.arctan2(v[:,0],v[:,1])/(2*pi)*N; q={}; k=ss(.10,.42,r); q['root']=1-k; g=np.clip((r-.45)/.35,0,2)
    for i in range(N):
        m=np.clip(1-np.abs((a-i+N/2)%N-N/2),0,1); m=m*m*(3-2*m)
        for j in range(3): q[f'rim_{i:02d}x_{j:02d}']=k*m*np.clip(1-np.abs(g-j),0,1)
    return q
def sheet_(part,th,sag,ruf,m=61,hole=0.):
    u=np.linspace(-1,1,m); X,Y=np.meshgrid(u,u); r=np.maximum(np.abs(X),np.abs(Y)); rr=np.hypot(X,Y); a=np.arctan2(X,Y); e=ss(.55,1.,r); Z=.24*np.exp(-(rr/.45)**2)+.10-sag*r**2.6-.18*sag*rr**3+ruf*e*np.sin(a*8+rr*3)*.10+ruf*.05*e*np.sin(a*21); P=np.stack([X*1.02*(1-.12*r**3)+ruf*.03*e*np.sin(a*13),Y*1.02*(1-.12*r**3)+ruf*.03*e*np.cos(a*11),Z],-1); st=np.stack([1-r,(a/(2*pi))%1],-1); b.sheet(part,P,th*(1+1.4*np.exp(-((r-.965)/.02)**2)),w,1.,st); own(b,len(b.parts)-1); return P
P=sheet_('body:cloth',.016,.42,1.); m=P.shape[0]
for s,(i,j) in enumerate(((0,0),(0,-1),(-1,0),(-1,-1))): k=[5,3,7,1][s]; hang(b,'tassel@a:string',f'tas_{s:02d}x',tuple(P[i,j]),1.0,.010,.005,f'rim_{k:02d}x_02','tassel',4,5,16,.05,s,.5,9,.03); b.at=P[i,j]; b.ball('tassel@a:gem',tuple(P[i,j]+A(0,0,-.03)),.045,10,7,f'rim_{k:02d}x_02',.6); b.at=None
for side in range(4): # a fringe on every side
    E=[P[0,:],P[-1,:],P[:,0],P[:,-1]][side]
    for i in range(1,m-1): b.at=E[i]; b.tube('fringe@a:hair',path([E[i],E[i]+A(.01*math.sin(i*3),.01*math.cos(i*5),-.10),E[i]+A(.03*math.sin(i*2),.03*math.cos(i*3),-.22)],5),np.linspace(.007,.003,5),4,w,.25); b.at=None
for i in range(4): a=i*pi/2; q=P[m//2+int(m*.27*math.cos(a)),m//2+int(m*.27*math.sin(a))]; b.at=q; b.ball('lamp@a:lamp',tuple(q+A(0,0,-.05)),.045,12,8,w,.6); b.at=None
for i in range(6): a=i/6*2*pi; hang(b,'mouth@a:string',f'fee_{i:02d}x',(math.sin(a)*.10,math.cos(a)*.10,.20),1.5+.3*math.sin(i*2),.022,.006,'root','mouth',5,7,26,.05,i,.6,1,0,0,8)
b.sculpt('bag@a:gum',lambda x,y,z:ell(x,y,z,(0,0,.06),(.24,.24,.18))+.01*np.sin(np.arctan2(x,y)*9),(-.3,-.3,-.2),(.3,.3,.3),.02,900,w='root'); b.breed(ao=.2)
