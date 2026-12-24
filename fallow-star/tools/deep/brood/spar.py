"""SPAR: stone, growing. Swords, needles, a flower that uncurls like a wood shaving, cubes, and drips that have been at it since before there was a floor."""
from dry import *
b=Dry('spar','still',len=2.0,mouth=[0,1.],axis='z',frame='form',bare=['lamp'])
b.bone('root',(0,0,0),(0,0,.6)); rg=np.random.default_rng(21)
def crys(v,c,d,L,r,k=6,cap=.25,cls='gem',fl=1.):
    d=unit(A(*d)); c=A(*c); u=unit(np.cross(d,[.31,.2,1.])); w_=np.cross(d,u); tw=rg.uniform(0,6); rr=[r*(.8+.4*rg.random()) for _ in range(k)]; S=np.array([[c+d*L*t+(u*math.cos(a+tw)*rr[j]+w_*math.sin(a+tw)*rr[j]*fl)*q+d*L*cap*(.35*math.sin(a+tw) if t==1-cap else 0)*.5 for j,a in enumerate(np.linspace(0,2*pi,k,endpoint=False))] for t,q in((-.06,.9),(1-cap,1.),(1.,.05))]); V_=[];F_=[]
    for i in range(2):
        for j in range(k): m=len(V_); V_+=[S[i,j],S[i,(j+1)%k],S[i+1,(j+1)%k],S[i+1,j]]; F_+=[(m,m+1,m+2),(m,m+2,m+3)]
    V_=np.array(V_); F_=np.array(F_); n=np.cross(V_[F_[:,1]]-V_[F_[:,0]],V_[F_[:,2]]-V_[F_[:,0]]); F_=F_[:,::-1] if np.einsum('ij,ij->i',n,V_[F_].mean(1)-(c+d*L*.5)).sum()<0 else F_; b.add(f'form@{v}:{cls}',V_,F_,None,np.stack([np.clip((V_-c)@d/L,0,1),np.full(len(V_),rg.random())],1),'root',.5); own(b,len(b.parts)-1)
def base(v,R,h): b.sculpt(f'form@{v}:shell',lambda x,y,z:ell(x,y,z,(0,0,-.02),(R,R,h))+.03*np.sin(x*17+1)*np.sin(y*15)+.012*np.sin(x*41)*np.sin(z*37+y*31),(-R-.1,-R-.1,-.12),(R+.1,R+.1,h+.1),.02,900,w='root'); own(b,len(b.parts)-1)
base('a',.36,.16); [crys('a',(math.sin(a)*q*.24,math.cos(a)*q*.24,.03),(math.sin(a)*q*.75,math.cos(a)*q*.75,1),(1.15-.55*q)*(.7+.5*rg.random()),.075*(1.1-.5*q),6,.22) for q,a in [(math.sqrt(rg.random()),rg.uniform(0,6.28)) for _ in range(24)]]
base('b',.30,.14); [crys('b',(math.sin(a)*q*.20,math.cos(a)*q*.20,.02),(math.sin(a)*q*1.1,math.cos(a)*q*1.1,1),(.95-.35*q)*(.6+.7*rg.random()),.016,4,.12) for q,a in [(rg.random()**.6,rg.uniform(0,6.28)) for _ in range(110)]]
base('c',.22,.10)
for i in range(13): # petals of gypsum, curling over
    a=i/13*2*pi+.2*rg.random(); e=A(math.sin(a),math.cos(a),0); x=A(math.cos(a),-math.sin(a),0); L=.75+.45*rg.random(); cur=1.4+1.8*rg.random(); n=30; th=np.linspace(0,cur*2,n); ds=L/n*1.7; p=e*.05+A(0,0,.05); P=[]; g=1.35
    for j in range(n): P.append([p+x*s*(.055-.030*(j/n))+e*.006*math.sin(s*9) for s in np.linspace(-1,1,7)]); g-=cur*2/n*(.3+1.5*(j/n)**1.5); p=p+(e*math.cos(g)+A(0,0,1)*math.sin(g))*ds*(1-.5*j/n)
    b.sheet('form@c:gem',np.array(P),np.linspace(.040,.010,n)[:,None],'root',.6); own(b,len(b.parts)-1)
base('d',.34,.12)
PR=[(1.,0.),(.74,0.),(.74,.17),(.50,.17),(.50,.34),(.27,.34),(.27,.52),(.02,.52)]
def cube(c,s,R): # hopper crystals: steps going in
    V_=[];F_=[]
    for ax in range(3):
        for sg in(1,-1):
            n=np.zeros(3); n[ax]=sg; u=np.roll(np.abs(n),1); w_=np.cross(n,u); L=np.array([[n*(1-d)+(u*a+w_*b_)*h for a,b_ in((-1,-1),(1,-1),(1,1),(-1,1))] for h,d in PR])
            for k in range(len(PR)-1):
                for q in range(4): m=len(V_); V_+=[L[k,q],L[k,(q+1)%4],L[k+1,(q+1)%4],L[k+1,q]]; F_+=[(m,m+1,m+2),(m,m+2,m+3)]
    V_=A(*c)+(np.array(V_)*s)@R.T; b.at=A(*c); b.add('form@d:gem',V_,np.array(F_),None,np.stack([np.linspace(0,1,len(V_)),np.full(len(V_),rg.random())],1),'root',.6); b.at=None
top=[]
for i in range(46):
    s=.15*(1-i/46)**1.3+.035; r=.38*math.sqrt(rg.random())*(1-s); a=rg.uniform(0,6.28); x,y=math.sin(a)*r,math.cos(a)*r; z=max([.06]+[h+.55*k for X,Y,h,k in top if math.hypot(x-X,y-Y)<k*1.05]); q=np.linalg.qr(np.eye(3)+rg.normal(0,1,(3,3))*.16)[0]; q=q*np.sign(np.diag(q)); q[:,0]*=np.sign(np.linalg.det(q)); cube((x,y,z+s*.55),s,q); top.append((x,y,z+s*.55,s))
for (x,y,H,R) in((0,0,1.25,.24),(.32,.08,.72,.17),(-.24,.22,.56,.15),(-.10,-.30,.85,.16)): z=np.linspace(-.04,H,40); r=R*(1-(np.clip(z,0,H)/H)**1.25*.72)*(1+.10*np.sin(z*29+x*9)+.05*np.sin(z*61)); r[-1]=.02; b.tube('form@e:shell',np.stack([x+.015*np.sin(z*5),y+.015*np.cos(z*4),z],1),r,18,'root',.8); own(b,len(b.parts)-1); [b.spike('form@e:shell',(x+math.sin(a)*r[k],y+math.cos(a)*r[k],z[k]),(x+math.sin(a)*(r[k]+.035),y+math.cos(a)*(r[k]+.035),z[k]-.13),.026,(0,0,0),6,4,'root',.2) for k,a in [(int(6+rg.random()*26),rg.uniform(0,6.28)) for _ in range(14)]]; own(b,len(b.parts)-14)
for v in 'abcde':
    V=np.concatenate([p['v'] for p in b.parts if b.pn[p['id']].startswith(f'form@{v}')]); V=V[V[:,2]>.12]
    for i in rg.choice(len(V),8,replace=False): b.ball(f'lamp@{v}:lamp',tuple(V[i]),.026,9,6,'root',.2); own(b,len(b.parts)-1)
b.breed(ao=.35)
