"""FROND: things that grow where somebody waters them. Fiddleheads that uncurl when you have gone past, blades like an aspidistra, pampas, ivy, a pitcher with a lid."""
from dry import *
b=Dry('frond','rooted',len=2.2,mouth=[0,1.],axis='z',frame='form',bare=['drop'])
b.bone('root',(0,0,0),(0,0,.4)); b.chain('stem',[(0,0,.0),(0,0,.45),(0,0,.90),(0,0,1.4)],'root'); W=b.along('stem'); rg=np.random.default_rng(5)
def leaf(v,P,wd,cls='leaf',m=5,cup=.25,th=.007,prof=None,dens=.5):
    P=np.asarray(P,float); n=len(P); T=unit(np.gradient(P,axis=0)); q=np.linspace(0,1,n); w=wd*(prof(q) if prof else np.sin(np.minimum(1,q*.93+.05)*pi)**.7); rows=[]
    prev=None
    for i in range(n): x=unit(np.cross(T[i],[0,0,1])+1e-5) if abs(T[i][2])<.97 else (prev if prev is not None else A(1,0,0)); x=x if prev is None or x.dot(prev)>0 else -x; prev=x; z=np.cross(x,T[i]); rows.append([P[i]+x*s*w[i]+z*cup*w[i]*s*s for s in np.linspace(-1,1,m)])
    b.sheet(f'form@{v}:{cls}',np.array(rows),th,W,dens,np.stack(np.broadcast_arrays(np.linspace(0,1,m)[None],q[:,None]),-1)); own(b,len(b.parts)-1)
# a: fiddleheads
for i in range(7):
    a=i/7*2*pi+.3; e=A(math.sin(a),math.cos(a),0); L=1.0+.45*rg.random(); n=46; g=1.45; p=e*.05; P=[]; 
    for j in range(n): P.append(p); t=j/n; g-=(.004+.62*max(0,(t-.50)/.50)**1.5); p=p+(e*math.cos(g)+A(0,0,1)*math.sin(g))*(L*1.5/n)*(1-.62*t)
    P=np.array(P); b.tube('form@a:skin',P,np.linspace(.030,.010,n),8,W,.5); own(b,len(b.parts)-1); T=unit(np.gradient(P,axis=0)); x=A(math.cos(a),-math.sin(a),0)
    for j in range(8,n-3,2):
        for s in(1,-1): l=.17*math.sin(min(1,(j-6)/(n-8)*.96+.10)*pi)**.6+.02; leaf('a',[P[j]+x*s*l*q+T[j]*l*.25*q for q in np.linspace(0,1,5)],.046,'leaf',3,.1,.004,lambda q:np.interp(q,[0,.2,.7,1],[.5,1,.8,.05]),.25)
# b: blades
for i in range(11): a=i*2.4; e=A(math.sin(a),math.cos(a),0); L=1.25-.05*i; q=np.linspace(0,1,18); leaf('b',[e*(.05+.50*t*t*(.5+.08*i))+A(0,0,L*(t-.32*t*t*(.3+.09*i))) for t in q],.115,'leaf',7,.35,.007,None,.8)
# c: pampas
for i in range(9):
    a=i*2.4; e=A(math.sin(a),math.cos(a),0); L=1.55-.06*i; P=path([e*.04,e*.12+A(0,0,L*.5),e*(.24+.05*i)+A(0,0,L)],24); b.tube('form@c:string',P,np.linspace(.014,.006,24),6,W,.25); own(b,len(b.parts)-1); k=len(b.parts)-1; T=unit(np.gradient(P,axis=0))
    for j in range(70): q=12+int(11.5*rg.random()); g=rg.uniform(0,6.28); d=unit(T[q]+A(math.cos(g),math.sin(g),.0)*.55); b.spike('form@c:hair',tuple(P[q]),tuple(P[q]+d*.24),.007,(0,0,.02),3,3,W,.1); own(b,len(b.parts)-1)
# d: ivy, coming down and going up
for i in range(6):
    a=i/6*2*pi; e=A(math.sin(a),math.cos(a),0); P=path([e*.03,e*.25+A(0,0,.35),e*.40+A(.08*math.sin(i*3),.0,.75),e*.32+A(0,.08*math.cos(i*2),1.15),e*.5+A(0,0,1.35)],30); b.tube('form@d:string',P,np.linspace(.018,.007,30),6,W,.3); own(b,len(b.parts)-1); T=unit(np.gradient(P,axis=0))
    for j in range(3,30,2): g=j*2.1; d=unit(A(math.cos(g),math.sin(g),.35)); c=P[j]; x=unit(np.cross(d,[0,0,1])); S=.11*(1.15-j/40); b.sheet('form@d:leaf',np.array([[c+d*(.03+S*2*q*(1-.25*abs(s)))+x*s*S*np.interp(q,[0,.25,.45,.62,.8,1],[.35,1.,.72,.80,.35,.02])+A(0,0,-.03*q*q*2) for s in np.linspace(-1,1,5)] for q in np.linspace(0,1,8)]),.005,W,.35); own(b,len(b.parts)-1)
# e: pitchers
for i in range(5):
    a=i/5*2*pi+.5; r=.12+.12*(i%2); H=[1.05,.8,.62,.9,.7][i]; e=A(math.sin(a),math.cos(a),0); C=[e*r*.5,e*(r+.10)+A(0,0,H*.35),e*(r+.10)+A(0,0,H*.75),e*(r+.12)+A(0,0,H)]; P=path(C,22); R=np.interp(np.linspace(0,1,22),[0,.2,.55,.85,.95,1],[.018,.05,.115,.090,.10,.135]); b.tube('form@e:skin',P,R,18,W,.8); own(b,len(b.parts)-1); d=unit(P[-1]-P[-3]); u=unit(np.cross(d,e)); b.tube('form@e:gum',np.array([P[-1]+d*.075+(e*math.cos(g)+u*math.sin(g))*.125 for g in np.linspace(0,2*pi,25)]),.020,8,W,.3); own(b,len(b.parts)-1); b.tube('form@e:gum',np.array([P[-1]+d*.083,P[-1]+d*.05,P[-3]]),np.array([.112,.095,.05]),16,W,.3); own(b,len(b.parts)-1); leaf('e',[P[-1]-e*.12+d*.08+(d*.75+e*.55)*.34*q-A(0,0,.10*q*q) for q in np.linspace(0,1,10)],.15,'leaf',7,.4,.010)
for v in 'abcde':
    V=np.concatenate([p['v'] for p in b.parts if b.pn[p['id']].startswith(f'form@{v}')]); V=V[V[:,2]>.35*V[:,2].max()]
    for i in rg.choice(len(V),9,replace=False): b.ball(f'drop@{v}:lamp',tuple(V[i]-A(0,0,.012)),.024,9,6,W,.2,sq=(1,1,1.3)); own(b,len(b.parts)-1)
b.breed(ao=.3)
