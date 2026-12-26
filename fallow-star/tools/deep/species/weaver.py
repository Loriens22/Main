"""Weaver, 15 m from foot to foot, white: eight long legs with knees above the back, an abdomen worked all over like a christening gown, and where a face goes, a flower. Seven petals. When they open there is a ring of needles in it and then a throat"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from leafy import *
from sculpt import rc,noise,smin,smax,ell
b=Beast('weaver'); rg=np.random.default_rng(61); H=4.3
b.bone('root',(0,0,H),(0,1.0,H)); b.bone('head',(0,1.15,H+.05),(0,1.9,H+.05),'root'); b.chain('abd',[(0,-.75,H+.10),(0,-1.5,H+.55),(0,-2.8,H+.85),(0,-4.1,H+.45)],'root'); ab_=b.along('abd')
def f(x,y,z):
    z=z-H; a=np.abs(x); d=ell(x,y,z,(0,.10,.0),(.88,1.15,.52)); d=smin(d,ell(x,y,z,(0,1.15,.04),(.52,.55,.44)),.22); d=smin(d,rc(x,y,z,(0,-.75,.08),(0,-1.4,.40),.30,.42),.18); d=smin(d,ell(x,y,z,(0,-2.72,.72),(1.38,1.72,1.30)),.22); d=smin(d,rc(x,y,z,(0,-4.1,.45),(0,-4.62,.20),.34,.12),.2); return smin(d,rc(a,y,z,(.16,-4.15,.30),(.30,-4.72,.05),.13,.05),.08)
b.sculpt('skin',lambda x,y,z:f(x,y,z)+.012*noise(x,y,z,4.5,3)+.006*np.abs(noise(x,y,z,14.,5)),(-1.7,-5.0,H-1.0),(1.7,1.9,H+2.3),.048,16000,True,w=lambda v:{**{a:c*ss(-.75,-1.2,v[:,1]) for a,c in ab_(v).items()},'root':ss(-1.2,-.75,v[:,1])*(1-ss(.85,1.25,v[:,1])),'head':ss(.85,1.25,v[:,1])})
# the face
c=A(0,1.62,H+.06); D=unit(A(0,1,-.06)); X_=A(1,0,0); Y_=np.cross(X_,D)
for ring,(n_,L,W,cu) in enumerate([(7,1.35,.46,.95),(7,.85,.30,.9)]):
    for i in range(n_): a=(i+.5*ring)*2*pi/n_+pi/2; o=X_*math.cos(a)+Y_*math.sin(a); petal(b,'petal',c+o*(.36-.10*ring)-D*(.10-.06*ring),o*.80+D*.9,o-D*.2,L,W,cu,-.35,name=f'pet{ring}{i}',parent='head',nb=2,rows=20,cols=15,wav=.018,wn=4,ph=i+ring,th=.022,dens=1.2)
b.sculpt('throat',lambda x,y,z:smax(ell(x,y,z,tuple(c-D*.05),(.40,.34,.40)),-ell(x,y,z,tuple(c+D*.25),(.30,.46,.30)),.05)+.012*np.sin(np.arctan2(z-c[2],x)*18)*ss(.05,.25,np.hypot(x,z-c[2])),(-.5,1.1,H-.45),(.5,2.1,H+.55),.022,4000,True,w='head')
for ring,(n_,r,l) in enumerate([(18,.31,.34),(14,.21,.24)]):
    for i in range(n_): a=i*2*pi/n_+ring*.2; o=X_*math.cos(a)+Y_*math.sin(a); p=c+o*r+D*(.10-.12*ring); b.spike('needle',p,p-o*(r*.62)+D*l,.022,D*.06,7,4,'head',.8,.9)
for i in range(6): a=i*pi/3+.3; o=X_*math.cos(a)+Y_*math.sin(a); b.ball('eye',A(.0,1.35,H+.14)+A(o[0]*.44,.02,abs(o[2])*.38+.04),.058-.006*(i%3),14,10,'head',.9,ax=(o[0],.5,abs(o[2])+.2))
n0=len(b.parts)
LG=[(.62,.72,58,7.3),(.80,.28,24,7.0),(.80,-.18,-14,7.0),(.62,-.62,-52,7.6)]
for i,(x,y,an,R) in enumerate(LG):
    a=math.radians(an); e=A(math.cos(a),math.sin(a),0); h=A(x,y,H-.08); K=[h,h+e*.62+A(0,0,.30),h+e*2.55+A(0,0,2.75+.25*(i%2)),h+e*(R*.60)+A(0,0,1.15),e*(R*.88)+A(0,y*.4,1.15),e*R+A(0,y*.4,.03)]; seglimb(b,'leg',f'leg{i}_R',K,[.20,.165,.115,.090,.060,.022],'root',k=12,cuff=.20,neck=.60,spikes=0,seed=i+2); 
    for j,q in enumerate(K[1:5]): # lace at the joints
        q=A(*q); d=unit(A(*K[j+2])-q); r=[.165,.115,.090,.060][j]; u=np.linspace(0,2*pi,25); v=np.linspace(0,1,6)[:,None]; w1=unit(np.cross(d,[.2,.3,1.])); w2=np.cross(d,w1); rr=(r*1.05+(.20-.02*j)*v**1.2*(1+.10*np.cos(u*8)[None])); PP=q+d*(-.03+.26*v)[...,None]*A(1,1,1)+(w1*np.cos(u)[:,None]+w2*np.sin(u)[:,None])[None]*rr[...,None]; b.sheet('lace',PP,.008,f'leg{i}_R_{j+1:02d}',.9,np.stack(np.broadcast_arrays((u/(2*pi))[None],v),-1))
    for j in range(5):
        p,q=A(*K[j]),A(*K[j+1])
        for k in range(26): t=rg.uniform(.05,.97); o=unit(rg.normal(0,1,3)); o=unit(o-unit(q-p)*(o@unit(q-p))); m_=p+(q-p)*t; b.spike('hair',m_+o*.05,m_+o*rg.uniform(.22,.42)+unit(q-p)*.12,.011,(0,0,0),3,2,f'leg{i}_R_{j:02d}',.6,.25)
K=[(.30,1.45,H-.20),(.62,2.05,H-.10),(.58,2.75,H-.75),(.30,3.05,H-1.75)]; seglimb(b,'leg','palp_R',K,[.095,.080,.060,.030],'head',k=9,cuff=.18,neck=.65,seed=9); b.spike('needle',K[-1],A(*K[-1])+A(-.12,.18,-1.05),.034,(.03,.05,0),8,6,'palp_R_02',.55,.9)
for k in range(3): feeler(b,'silk',f'silk{k}_R',[(.10+.08*k,-4.68,H+.15),(.12+.10*k,-5.0,H-.5),(.16+.14*k,-4.9-.15*k,H-1.7),(.10+.2*k,-5.3,H-3.0)],.016,.006,'abd_02',3,4,20)
mirror_bones(b); b.mirror(n0)
for i in range(420): # down on the abdomen
    a=i*2.39996; q=(i+.5)/420; y=1-2*q; r=math.sqrt(1-y*y); n=A(r*math.cos(a),y,r*math.sin(a)); p=A(0,-2.72,H+.72)+n*A(1.38,1.72,1.30); 
    if n[2]<-.75: continue
    b.spike('hair',p,p+n*rg.uniform(.14,.30)+A(0,-.10,0),.012,(0,0,0),3,2,'abd_01' if y>-.4 else 'abd_02',.6,.25)
def paint(T):
    P=T.p; s,t=T.s,T.t; med=fbm(P,1.6,7); fin=fbm(P,12,9,4); c=mix(np.broadcast_to(hx('d8d0dc'),(len(P),3)),hx('fbf8ff'),np.clip(.5+med,0,1)); h=.004*ridged(P,5,11,3)+.0015*fin; ro=.55+.1*fin; em=0*h; tr=.4+0*h
    q=(P-A(0,-2.72,H+.72).astype(F))/A(1.38,1.72,1.30).astype(F); la=np.arctan2(q[:,0],q[:,2]); lo=np.clip(q[:,1],-1,1); ab=ss(-1.05,-1.35,P[:,1])*T.is_('skin'); U=la/pi*7; V_=np.arcsin(lo)/pi*9; cx,cy=((U+.5)%1)-.5,((V_+.5)%1)-.5; id_=np.floor(U+.5)+np.floor(V_+.5); an=np.arctan2(cy,cx); r=np.hypot(cx,cy); fl=np.exp(-((r-.20-.10*np.cos(an*6))/.028)**2); fl=np.maximum(fl,np.exp(-((r-.09)/.022)**2)); st=np.maximum(np.exp(-(cx/.018)**2)*(np.abs(cy)>.30),np.exp(-(cy/.018)**2)*(np.abs(cx)>.30)); edge=np.exp(-((np.abs(np.abs(cx)-.48))/.018)**2)*.7; red=(id_%3==0); k=ab*fl; c=lay(c,'c02a44',k*red*.95); c=lay(c,'8a86a8',k*(~red)*.85); c=lay(c,'b8b0c8',ab*np.maximum(st,edge)*.95); h=h+.012*ab*np.maximum(fl,st*.6); ro=ro+.2*k
    l=T.is_('leg'); lc=mix(np.broadcast_to(hx('cfc6d4'),c.shape),hx('ffffff'),np.clip(.5+med+.2*fin,0,1)); lc=lay(lc,'c86a80',np.exp(-(((t*5)%1-.03)/.05)**2)*.55); c[l]=lc[l]; ro=np.where(l,.36,ro)
    for n,q5 in {'petal':petalpaint(T,'fff0d8','e8405a','a8102c','6a0418',20,1.,5,.10,'4a0212')}.items(): m=T.is_(n); c[m]=q5[0][m]; h=np.where(m,q5[1],h); ro=np.where(m,q5[2],ro); em=np.where(m,q5[3],em); tr=np.where(m,q5[4],tr)
    m=T.is_('lace'); X=np.stack([s*16,t*4,0*s],1).astype(F); e=np.hypot(((X[:,0])%1)-.5,(X[:,1]%1)-.5); k=np.clip(np.exp(-((e-.33)/.10)**2)+ss(.86,.95,t),0,1); c[m]=lay(np.broadcast_to(hx('d8d0e0'),c.shape).copy(),'ffffff',k)[m]; tr=np.where(m,.55+.45*(1-k),tr); ro=np.where(m,.8,ro)
    m=T.is_('throat'); dp=ss(1.95,1.35,P[:,1]); tc=mix(np.broadcast_to(hx('d8486a'),c.shape),hx('2a0410'),dp); tc=lay(tc,'f0a0a8',ss(.75,.95,ridged(P,7.,13,3))*.4*(1-dp)); c[m]=tc[m]; ro=np.where(m,.12,ro); tr=np.where(m,.7,tr)
    for n,k_,r_ in(('needle','f4ecd8',.15),('hair','ffffff',.8),('silk','ffffff',.6)): m=T.is_(n); c[m]=hx(k_); ro=np.where(m,r_,ro); h=np.where(m,0,h); tr=np.where(m,.7,tr)
    m=T.is_('needle'); c[m]=mix(np.broadcast_to(hx('c8a878'),c.shape),hx('fff8ea'),ss(0,.7,s))[m]; c,h,ro=eyepaint(T,c,h,ro,'eye',iris='7a1024',pupil=.10); return c,h,ro,em,tr
run(b,paint,[((13,15.5,8.0),(0,-.2,3.6),40),((1.6,7.6,5.0),(0,1.6,4.3),36),((-11,-13,10),(0,-.8,3.8),42)],size=2048,ao=1.0,light=dict(sky=(.18,.17,.20),sky_e=1.5))
