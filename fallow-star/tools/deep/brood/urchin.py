"""URCHIN: everything it has to say is a needle. A tuned drum of a shell under three hundred quills; or clubs like chair legs; or flat, like a coin somebody dropped."""
from kin import *
b=Brood('urchin','urchin',len=2.0,mouth=[0,-.3],axis='z',frame='body',bare=['lamp','hat'])
b.bone('root',(0,0,0),(0,0,.3)); 
def f(x,y,z): a=np.arctan2(x,y); r=np.hypot(x,y); d=ell(x,y,z,(0,0,.05),(.46,.46,.34)); d=smax(d,-(z+.17),.08); e=np.arctan2(z-.05,r); return d-.012*np.abs(np.cos(a*5))**6*(r>.1)-.006*np.maximum(0,np.sin(a*20)*np.sin(e*22))
b.sculpt('body:shell',f,(-.55,-.55,-.24),(.55,.55,.46),.0125,8000,False,w='root',st=lambda v:np.stack([np.clip((.40-v[:,2])/.6,0,1),(np.arctan2(v[:,0],v[:,1])/(2*pi))%1],1)); own(b,0); G=(3-5**.5)*pi; rg=np.random.default_rng(4); K=12; [b.bone(f'q_{i:02d}',(math.sin(i/6*2*pi)*.2,math.cos(i/6*2*pi)*.2,.05 if i<6 else .22),(math.sin(i/6*2*pi)*.5,math.cos(i/6*2*pi)*.5,.05 if i<6 else .6),'root') for i in range(K)]
def quills(v,n,L,r,cl,club=0,lo=-.32):
    for i in range(n):
        z=1-(1-lo)*(i+.5)/n; q=(1-z*z)**.5; a=i*G; d=A(math.sin(a)*q,math.cos(a)*q,z); p=A(0,0,.05)+d*A(.455,.455,.335); l=L*(.72+.4*rg.random())*(1 if z>-.1 else .6); d2=unit(d+A(rg.normal()*.10,rg.normal()*.10,.10)); s=int(((a/(2*pi))%1)*6+.5)%6+(6 if z>.45 else 0); b.at=p
        if club: P=np.array([p+d2*l*t for t in np.linspace(-.05,1,9)]); b.tube(f'quill@{v}:horn',P,r*np.array([.7,.8,1.1,1.5,1.8,1.9,1.8,1.4,.7]),9,f'q_{s:02d}',.5)
        else: b.spike(f'quill@{v}:horn',tuple(p-d2*.02),tuple(p+d2*l),r,(0,0,0),5,5,f'q_{s:02d}',.35)
        b.at=None
quills('a',330,.62,.0125,0); quills('b',58,.56,.036,0,1); quills('c',420,.20,.012,0); quills('d',170,1.20,.0095,0)
for i in range(60): a=i*G; z=-.12+.0*i; q=A(math.sin(a)*.44,math.cos(a)*.44,-.02-.12*(i%3)/2); b.at=q; d=A(math.sin(a),math.cos(a),-.5); b.tube('foot:string',path([q,q+d*.14,q+d*.20+A(0,0,-.10)],5),np.array([.010,.008,.007,.008,.014]),5,'root',.25); b.at=None
for i in range(10): a=i/10*2*pi; q=A(math.sin(a)*.30,math.cos(a)*.30,.31); b.at=q; b.ball('lamp@a:lamp',tuple(q),.036,10,7,'root',.5); b.at=None
b.at=A(0,0,.36); b.sheet('hat@a:shell',np.array([[A(math.sin(a)*r*.62,math.cos(a)*r*.62,.80-.16*r**2+.02*math.sin(a*9)*r) for a in np.linspace(0,2*pi,49)] for r in np.linspace(.02,1,12)]),.024,'root',.8); b.at=None; b.meta['foot']=-.26; b.breed(ao=.2)
