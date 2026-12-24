"""Sower, 9 m long and 11 across: a ray as wide as a room. Dusk-blue back with a scatter of pale points, a broad slot of a mouth between two rolled lobes, two rows of clear blisters under the belly with an egg alight in each, and strings of them trailing."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('sower'); HS=5.5
yf=lambda a:2.45-.16*a-.085*a**1.9+.0*a; yk=lambda a:-2.55+.72*a-.055*a*a-.55*np.exp(-(a/.7)**2)+.04*np.sin(a*7)
bul=lambda a:.60*np.exp(-(a/1.05)**2)
def shell(a,c): # thickness over the chord, c 0 behind .. 1 in front
    pr=np.sin(np.clip(c**.80,0,1)*pi)**.70; return (bul(a)+.21*np.clip(1-a/5.7,0,1)**.7+.012)*pr
zc=lambda a:.12*np.clip(1-a/3,0,1)-.010*a*a
def full(x,y,z): # only the head: brow, slot of a mouth, gills
    a=np.abs(x); d=ell(x,y,z,(0,1.15,.10),(1.42,1.62,.60)); d=smax(d,-ell(x,y,z,(0,2.70,-.06),(1.02,.85,.20)),.08); d=smin(d,ell(a,y,z,(1.20,2.12,-.02),(.24,.50,.25)),.12); d=smin(d,ell(a,y,z,(1.24,1.86,.24),(.20,.27,.15)),.08); d=smax(d,-ell(a,y,z,(1.40,1.93,.25),(.09,.13,.085)),.03)
    for i in range(5): d=smax(d,-ell(a,y-.10*(a-.8),z,(.80,1.05-.30*i,-.50),(.40,.030,.22)),.03)
    return d
b.bone('root',(0,0,.1),(0,1.2,.1)); b.bone('head',(0,1.2,.1),(0,2.6,.0),'root'); b.chain('spine',[(0,y,.08) for y in(-.2,-1.0,-1.8,-2.6,-3.3)],'root'); b.chain('wing_#',[(x,.35-.06*x,.05-.0075*x*x) for x in(.85,1.75,2.65,3.55,4.45,5.45)],'root',True); sw=b.along('spine'); ww=b.along('wing_R')
def w(v):
    m=np.abs(v[:,0]); q=ss(.65,1.6,m); u=ss(.1,-.6,v[:,1])*(1-q); k=ss(1.0,1.7,v[:,1])*(1-q); o={a:c*u for a,c in sw(v).items()}; o['root']=np.clip(1-q-u-k,0,1); o['head']=k; vv=v.copy(); vv[:,0]=m; B=ww(vv); R=v[:,0]>=0
    for a,c in B.items(): o[a]=c*q*R; o[a.replace('_R','_L')]=c*q*(~R)
    return o
X=np.sin(np.linspace(-1,1,131)*pi/2*.985)*HS*.55+np.linspace(-1,1,131)*HS*.45; A=np.linspace(0,2*pi,64,endpoint=False); a_=np.abs(X)[:,None]; c_=(.5+.5*np.cos(A))[None]; th=shell(a_,c_); top=np.sign(np.sin(A))[None]; F_,K_=yf(a_),yk(a_); m_=(F_+K_)/2-.25*ss(4.6,5.5,a_); q_=np.sqrt(np.clip(1-(np.clip(a_-4.3,0,2)/1.22)**2,0,1))+.004; F_,K_=m_+(F_-m_)*q_,m_+(K_-m_)*q_; Yy=K_+(F_-K_)*c_; Zz=zc(a_)+top*th*np.where(top>0,1.,.82)+.10*bul(a_)*(c_-.4); loft(b,'skin',np.stack([X[:,None]*np.ones_like(c_),Yy,Zz],-1),w,1.)
b.sculpt('skin',lambda x,y,z:full(x,y,z)+.010*noise(x,y,z,2.6,3)+.006*np.abs(noise(x,y,z,7.,4)),(-1.75,-.7,-.75),(1.75,2.95,.85),.026,20000,True,w=w); n0=len(b.parts); rg=np.random.default_rng(9)
def under(x,y): c=np.clip((y-yk(x))/(yf(x)-yk(x)),0,1); z=float(zc(x)-shell(x,c)*.82+.10*bul(x)*(c-.4)); zs=np.linspace(-1.1,.1,120); d=full(np.full(120,x,F),np.full(120,y,F),zs.astype(F)); q=np.argmax(d<0); return min(z,float(zs[q])) if (d<0).any() else z
# lobes that roll and unroll beside the mouth
K=[(1.16,2.30,-.02),(1.24,2.75,-.10),(1.20,3.15,-.28),(1.04,3.40,-.55),(.92,3.32,-.80)]; b.chain('lobe_R',path(K,4),'head'); u=np.linspace(0,1,24)[:,None]; q=np.linspace(-1,1,13)[None]; Q=path(K,24); wdt=(.30*np.sin(np.clip(u*.8+.2,0,1)*pi)**.6+.05); P=Q[:,None]+np.array([.25,0,1.])*(q*wdt)[...,None]+np.array([1.,0,0])*(.20*q*q*wdt*2.2)[...,None]; b.sheet('skin',P,.06*(1-.6*np.abs(q))*np.ones_like(u),b.along('lobe_R'),1.,np.stack(np.broadcast_arrays(u,q*.5+.5),-1))
b.ball('eye',(1.375,1.94,.245),.080,20,14,'head',ax=(.95,.2,.15),dens=1.4)
for r in range(2): # the seed: blisters in two rows on each side of the belly
    for i in range(9):
        y=1.35-.36*i-.12*r; x=.38+.46*r+.02*i; z0=under(x,y); R=.155*(1-.05*i)*(1-.10*r); par='root' if y>-.3 else 'spine_00' if y>-1.0 else 'spine_01'; b.ball('blister',(x,y,z0-.035),R,14,10,par,.9,sq=(1,1.1,.9),ax=(0,0,-1)); b.ball('egg',(x,y,z0-.045),R*.52,10,7,par,.7,ax=(0,0,-1))
for i in range(4): # strings that trail, eggs largest at the top
    x=.30+.42*i; y=float(yk(np.array(x)))+.12; L=4.4-.55*i; K=[(x,y,-.10),(x*1.06,y-L*.25,-.45),(x*1.1,y-L*.5,-.95),(x*1.14,y-L*.76,-1.50),(x*1.16,y-L,-1.95)]; nm=f'str{i}_R'; b.chain(nm,path(K,8),'spine_02' if x<.9 else 'spine_01'); Q=path(K,60); t=np.linspace(0,1,60); wt=b.along(nm); b.tube('string',Q,.012*(1-.6*t)+.003,5,wt,.5)
    for j in range(13-i): f=(j+.6)/14; p=Q[int(f*59)]; R=.085*(1-f*.72); b.ball('blister',p+[0,0,-R*.6],R,10,7,wt,.6,ax=(0,0,-1)); b.ball('egg',p+[0,0,-R*.65],R*.5,8,5,wt,.5,ax=(0,0,-1))
mirror_bones(b); b.mirror(n0); K=[(0,-2.9,.05),(0,-4.4,.10),(0,-5.6,.0),(0,-6.6,-.1)]; b.chain('tail',path(K,7),'spine_03'); t=np.linspace(0,1,50); b.tube('skin',path(K,50),.10*(1-t)**.8+.010,9,b.along('tail'),1.); veil(b,'veil',[(0,-2.0,.40),(0,-2.4,.32),(0,-2.85,.16)],[(0,-.5,.85),(0,-.75,.65),(0,-.95,.3)],lambda u:.75*(.5+.5*math.sin(pi*(u*.8+.15))),.012,'dor','spine_02',14,18,.04,1.2,edge=.02,sweep=(0,-.35,0))
def paint(T):
    P=T.p; s,t=T.s,T.t; a=np.abs(P[:,0]); big=fbm(P,.8,3); med=fbm(P,3,5); fine=fbm(P,14,7,4); mic=fbm(P,40,9,2); up=ss(-.1,.35,T.n[:,2]); c=irid(T,np.clip(.35+.5*big+.12*med+.08*a,0,1),['1c2450','262c62','3a2f6e','4a3a78','2a4a78']); ray=np.exp(-(((np.arctan2(P[:,1]-.6,a+.25)*7.5+.35*med)%1-.5)/.10)**2)*ss(.9,2.2,a); c=lay(c,'5a62a0',ray*.45); c=lay(c,'141a38',ss(.4,.1,ridged(P,2.6,11,4))*.45); d1,d2,ci=cell(P*np.array([1,1,.3],F),2.7,13); e1,_,cj=cell(P*np.array([1,1,.3],F),6.5,15); st=ss(.20,.09,d1)*(ci>.35)*up; s2=ss(.22,.12,e1)*(cj>.55)*up; hal=np.exp(-(d1/.30)**2)*(ci>.35)*up; c=lay(c,'8a90d0',hal*.35); c=lay(c,'f4ecd8',np.maximum(st,s2*.8)); bel=mix(np.broadcast_to(hx('c9c4d8'),c.shape),hx('e8e0dc'),np.clip(.5+med,0,1)); bel=lay(bel,'7a78a0',ray*.4); bel=lay(bel,'5a5a86',ss(.1,.5,fbm(P,1.8,21)+.3*fine)*ss(1.5,4.,a)*.7); c=c+(bel-c)*(1-up)[:,None]; mg=ss(.35,.05,np.minimum(yf(a)-P[:,1],P[:,1]-yk(a)))*T.is_('skin'); c=lay(c,'9aa8e0',mg*.4*up); h=.006*ridged(P,3.2,17,4)+.004*ray+.0025*fine+.0007*mic; ro=.26+.10*fine; tr=np.clip(.18+.42*ss(1.2,4.6,a)+.25*mg,0,.8)*T.is_('skin'); em=np.maximum(st,.7*s2)*.42*T.is_('skin'); ins=T.is_('skin')&(P[:,1]>1.75)&(a<1.05)&(np.abs(P[:,2]+.06)<.24)&(full(*P.T.astype(F))<-.03); c[ins]=hx('4a2a4a'); 
    g=T.is_('egg'); c[g]=mix(np.broadcast_to(hx('fff6e0'),c.shape),hx('c9a8ff'),ss(.2,.9,s))[g]; em=np.where(g,.95,em); tr=np.where(g,.3,tr); k=T.is_('blister'); c[k]=lay(np.broadcast_to(hx('b8a8e8'),c.shape),'f0e8ff',ss(.5,.9,ridged(P,9,23,3))*.5)[k]; em=np.where(k,.28*ss(.9,.2,s)+.10,em); tr=np.where(k,.85,tr); ro=np.where(k|g,.10,ro); q=T.is_('string'); c[q]=hx('a89ad8'); em=np.where(q,.10,em); tr=np.where(q,.6,tr); v=T.is_('veil'); vq=veilpaint(T,'2f3670','7a80c0','b8c0f0',12,.6,3,True,.05); c[v]=vq[0][v]; tr=np.where(v,vq[3],tr); h=np.where(v,vq[1],h); c,h,ro=eyepaint(T,c,h,ro,'eye','c8b070',.30,True); e=T.is_('eye'); tr=np.where(e,0,tr); em=np.where(e,.03,em); return c,h,ro,em,tr
run(b,paint,[((6.2,7.6,3.4),(0,-.4,-.2),42),((5.4,5.2,-3.0),(0,-.6,-.3),44),((2.3,5.2,.55),(.2,2.0,-.05),46),((0,-.4,13.5),(0,-.9,0),44)],ao=1.0,light=dict(sky=(.05,.10,.16),sky_e=1.6))
