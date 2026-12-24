"""Plough, 14 m: a draught animal with nobody behind it. A long high back like a dry-stone wall with a garden on it, eight pillar legs, a blunt head with a comb for a mouth, two bone discs that cut ahead, and slung under the chest a keel of white bone that turns the sea floor over."""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from limbs import *
b=Beast('plough'); T=[(6.55,.55,.45,.62,1.95),(6.3,1.05,.70,.95,2.05),(5.6,1.38,.95,1.10,2.30),(4.7,1.42,1.15,1.05,2.70),(3.6,1.55,1.45,1.05,3.05),(2.2,1.95,1.75,1.15,3.20),(.4,2.10,1.80,1.25,3.15),(-1.6,2.02,1.70,1.20,3.05),(-3.4,1.70,1.45,1.05,2.90),(-5.0,1.20,1.05,.80,2.65),(-6.2,.62,.55,.45,2.25),(-7.1,.22,.20,.18,1.75),(-7.5,.06,.06,.06,1.50)]; wd=lambda y:curve(T,np.asarray(y,float),1); up_=lambda y:curve(T,np.asarray(y,float),2); ax=lambda y:curve(T,np.asarray(y,float),4); base=body(T,2.6)
LY=[3.1,1.05,-1.10,-3.15]; LP=[[(1.35,y,2.55),(2.20+.05*i,y+.42,1.85),(2.28,y-.10,.72),(2.34,y+.22,.16)] for i,y in enumerate(LY)]
def full(x,y,z):
    a=np.abs(x); d=base(x,y,z); d=d+.09*np.sin(y*2.3+.6*np.sin(a*1.7))*ss(3.2,4.4,z)*0
    for i,q in enumerate(LP): d=smin(d,rc(a,y,z,q[0],q[1],.66,.46),.30); d=smin(d,rc(a,y,z,q[1],q[2],.44,.34),.10); d=smin(d,rc(a,y,z,q[2],(q[3][0],q[3][1],.30),.34,.40),.10); d=smin(d,ell(a,y,z,(q[3][0],q[3][1]+.08,.13),(.52,.62,.16)),.12)
    d=smin(d,rc(a,y,z,(1.15,5.0,2.2),(1.85,6.25,1.55),.30,.20),.18); d=smin(d,rc(a,y,z,(1.85,6.25,1.55),(1.80,6.75,.95),.20,.15),.06); d=smin(d,ell(a,y,z,(0,3.6,1.9),(.62,1.5,.60)),.35); d=smin(d,ell(a,y,z,(.98,5.62,2.62),(.30,.42,.24)),.12); d=smax(d,-ell(a,y,z,(1.24,5.72,2.50),(.16,.20,.13)),.05)
    d=smax(d,-ell(x,y,z,(0,6.45,1.28),(1.00,1.05,.42)),.10); return d
SLB=[(x,y) for y in np.arange(4.9,-6.0,-.92) for x in(0.,.78,1.42) if x<wd(y)*.86]
def slabs(x,y,z,d):
    a=np.abs(x); n1=noise(x,y,z,1.6,31)*.25
    for j,(cx,cy) in enumerate(SLB):
        oy=.40*((int(round(cx/.7))%2)); h=float(ax(cy-oy)+up_(cy-oy)*math.sqrt(max(0,1-(cx/float(wd(cy-oy)))**2.6))); d=smin(d,(ell(a,y,z,(cx,cy-oy,h-.02),(.40,.47,.20))+n1*.10),.05)
    return d
b.bone('root',(0,0,3.0),(0,1.5,3.1)); b.chain('neck',[(0,3.8,2.9),(0,4.6,2.6),(0,5.3,2.35)],'root'); b.bone('head',(0,5.3,2.35),(0,6.6,1.95),'neck_01'); b.chain('spine',[(0,y,float(ax(y))) for y in(-2.2,-3.6,-4.9,-6.1,-7.3)],'root')
for i,q in enumerate(LP): b.chain(f'leg{i}_#',q,'root',True)
E={'root':1.6,'spine':1.4,'neck':1.2,'head':1.3}; E.update({f'leg{i}_{s}':.46 for i in range(4) for s in 'LR'}); w=env(b,E,6)
b.sculpt('skin',lambda x,y,z:slabs(x,y,z,full(x,y,z))+.045*noise(x,y,z,1.9,3)-.045*np.abs(noise(x,y,z,3.4,5)),(-3.1,-7.7,-.06),(3.1,7.1,5.4),.068,60000,True,w=w); n0=len(b.parts); rg=np.random.default_rng(4)
for i,q in enumerate(LP): toes(b,'nail','nail',np.array(q[3])+[.05,.42,-.02],(.10,1,0),4,.20,.15,f'leg{i}_R_02',1.1,rings=2,cl=.9,arch=.2,drop=.25,k=10,dens=.9)
def disc(c,R,nm,n_=(1,.22,0)): # coulter: a worn wheel of bone
    n_=unit(np.array(n_,float)); u=unit(np.cross(n_,[0,0,1])); v=np.cross(n_,u); A=np.linspace(0,2*pi,73)[None]; r=np.linspace(.02,1,14)[:,None]; rr=R*r*(1+.035*np.sin(A*11+1)*r**3+.02*np.sin(A*29)*r**5); P=np.array(c)+(u*np.cos(A)[...,None]+v*np.sin(A)[...,None])*rr[...,None]+n_*(.10*np.sin(r*3.)*(1-r*.4))[...,None]*np.ones_like(A)[...,None]; b.sheet('bone',P,.12*(1-r*.88)*np.ones_like(A),nm,1.1,np.stack(np.broadcast_arrays(A/(2*pi),r),-1))
b.bone('disc_R',(1.80,6.80,.62),(2.2,6.88,.62),'head'); disc((1.80,6.80,.62),.72,'disc_R')
for i in range(13): x=.07+.105*i; y=6.62-.16*(x/1.2)**2*1.3; L=.62+.10*rg.uniform(-1,1); K=[(x*.86,y-.25,1.70),(x*.90,y-.10,1.42),(x*.94,y+.05,1.05),(x*.96,y+.16,1.70-L-.28)]; t=np.linspace(0,1,16); b.tube('comb',path(K,16),.040*(1-.7*t),6,'head',.7,flat=.016*(1-.5*t),up=(1,0,0)) # the comb
b.ball('eye',(1.215,5.735,2.505),.085,18,12,'head',ax=(.8,.55,.1),dens=1.2)
mirror_bones(b); b.mirror(n0)
# the keel: a share, a landside and two wings that roll the crust aside
def keel(x,y,z):
    a=np.abs(x); u=np.clip((2.3-z)/2.6,0,1); yf=2.55-2.9*u**1.5+.35*np.sin(u*3.1); yb=yf-1.35+.45*u-1.2*np.maximum(u-.72,0)*2; th=.20-.10*u+.05*np.exp(-((u-.9)/.1)**2); d=smax(smax(y-yf,yb-y,.10),a-th*np.clip((yf-y)/.5+.12,.12,1),.07); d=smax(d,z-2.45,.2); d=smax(d,-.34-z,.03); sw_=(a-.10)*.75; wz=.02+.62*np.clip(a/1.25,0,1)**1.7+.30*np.clip(-.35-y,0,2); wy=-.30-1.05*np.clip(a/1.25,0,1)**1.2; wing=smax(smax(np.abs(z-wz)-.055,np.abs(y-wy)-.62+.30*np.clip(a/1.25,0,1),.04),a-1.30,.06); return smin(d,wing,.10)
b.bone('keel',(0,1.4,2.2),(0,-.2,.2),'root'); b.sculpt('bone',lambda x,y,z:keel(x,y,z)*.8+.012*noise(x,y,z,4.,3),(-1.45,-2.3,-.40),(1.45,3.0,2.6),.042,9000,True,st=lambda v:np.stack([v[:,1],v[:,2]],1),w='keel')
for i in range(150): # what has settled on the back: tufts, tubes, little fans
    y=rg.uniform(-5.2,4.6); W_=float(wd(y)); x=rg.uniform(-.80,.80)*W_; h=float(ax(y)+up_(y)*math.sqrt(max(0,1-abs(x/W_)**2.6)))+.10; par='root' if y>-2.4 else 'spine_01' if y>-4 else 'spine_02'; kd=rg.integers(0,3); s_=rg.uniform(.5,1.2)
    if kd<2:
        for j in range(5 if kd else 3): u=unit(np.array([rg.normal(0,.35),rg.normal(0,.35)-.25,1.])); L=s_*(.55 if kd else .34)*rg.uniform(.6,1.2); t=np.linspace(0,1,8); p=np.array([x+rg.normal(0,.05),y+rg.normal(0,.05),h-.10]); b.tube('moss' if kd else 'pipe',p+u*L*t[:,None]+np.array([0,-.30*L,0])*(t**2)[:,None],(.016*(1-t)**.7+.003) if kd else .026*(1+.25*t),5 if kd else 8,par,.5)
    else: a=np.linspace(-.9,.9,11)[None]; r=np.linspace(.08,1,8)[:,None]; q_=rg.uniform(0,3.1); R_=.42*s_; X=R_*r*np.sin(a); P=np.stack([x+X*math.cos(q_),y+X*math.sin(q_)-.12*r*np.ones_like(a),h-.08+R_*r*np.cos(a)*1.1],-1); b.sheet('fan',P,.012*np.ones_like(X),par,.6,np.stack(np.broadcast_arrays((a+.9)/1.8,r),-1))
for i in range(7): x=(-.75+.25*i); K=[(x*.6,-6.6+abs(x)*.3,2.0),(x*.9,-7.5,1.5),(x*1.1,-8.2,.95),(x*1.2,-8.7,.55)]; b.chain(f'tail{i}',K,'spine_03'); t=np.linspace(0,1,24); b.tube('moss',path(K,24),.050*(1-t)**.7+.008,6,b.along(f'tail{i}'),.7)
def paint(T_):
    P=T_.p; s,t=T_.s,T_.t; big=fbm(P,.45,3); med=fbm(P,1.7,5); fine=fbm(P,7.,7,4); mic=fbm(P,22,9,3); wr=ridged(P*np.array([1,.8,1],F),2.4,11,5); d1,d2,ci=cell(P,2.6,13); cr=ss(.06,.0,d2-d1); up=ss(.1,.75,T_.n[:,2]); un=ss(-.1,-.75,T_.n[:,2]); c=mix(np.broadcast_to(hx('4c4438'),(len(P),3)),hx('73695a'),np.clip(.5+.7*med+.3*fine,0,1)); c=lay(c,'2b2722',ss(.45,.1,wr)*.6); c=lay(c,'8d8570',ss(.65,.95,wr)*.35); top=up*ss(2.6,3.8,P[:,2]); c=lay(c,'8a8474',top*.45); c=lay(c,'3f5a3a',top*ss(-.05,.40,fbm(P,1.1,21)+.4*fine)*.75); c=lay(c,'a86a3a',top*ss(.25,.55,fbm(P,1.9,23)+.3*fine)*.55); c=lay(c,'c9b9a0',ss(.42,.60,fbm(P,3.1,25)+.25*mic)*.5*(.3+.7*up)); c=lay(c,'201c1a',cr*top*.7); c=lay(c,'9a8a78',un*.45); c=lay(c,'5a5048',ss(1.,.1,P[:,2])*.5); d3,_,cb=cell(P,9.,17); barn=ss(.34,.22,d3)*(cb>.72)*ss(-.1,.3,med); c=lay(c,'d8d0bc',barn*.8); h=.040*wr+.014*fine+.004*mic-.03*cr*top+.018*barn; ro=.62+.10*fine-.15*un; tr=0*h; em=0*h
    b_=T_.is_('bone'); bc=mix(np.broadcast_to(hx('d6c8a8'),c.shape),hx('f6eedb'),np.clip(.5+med,0,1)); bc=lay(bc,'6a5a40',ss(.5,.15,ridged(P*np.array([1,1,3],F),3,31,4))*.5); lowk=ss(1.1,.0,P[:,2]); bc=lay(bc,'f4eee0',lowk*.6); bc=lay(bc,'4a4034',ss(.2,.6,fbm(P,2.6,33))*.25*(1-lowk)); c[b_]=bc[b_]; h=np.where(b_,.007*ridged(P*np.array([.6,.6,4],F),4,35,4)*(1-.7*lowk)+.002*mic,h); ro=np.where(b_,.50-.24*lowk,ro)
    k=T_.is_('comb'); c[k]=mix(np.broadcast_to(hx('3a2c20'),c.shape),hx('b09468'),s)[k]; k=T_.is_('nail'); c[k]=mix(np.broadcast_to(hx('5a5044'),c.shape),hx('2a2420'),s)[k]; m=T_.is_('moss'); c[m]=mix(np.broadcast_to(hx('3a4a2c'),c.shape),hx('a8b060'),ss(.1,1,s)+.4*med)[m]; tr=np.where(m,.55,tr); p=T_.is_('pipe'); c[p]=mix(np.broadcast_to(hx('8a4a3a'),c.shape),hx('f0c8a0'),ss(.6,1,s))[p]; f=T_.is_('fan'); fc=mix(np.broadcast_to(hx('8a2f4a'),c.shape),hx('e08a6a'),np.clip(t+.4*med,0,1)); c[f]=fc[f]; tr=np.where(f|p,.5,tr); h=np.where(f,.004*np.abs(np.sin(s*60)),h); c,h,ro=eyepaint(T_,c,h,ro,'eye','8a6a3a',.18,True); return c,h,ro,em,tr
run(b,paint,[((9.5,11.5,4.2),(0,.6,2.3),40),((11,-8.5,6.0),(0,-.6,2.3),42),((5.0,11.0,1.4),(.3,5.3,1.9),42),((7.2,3.4,.45),(0,.3,1.2),46)],ao=1.6,light=dict(sky=(.06,.12,.14),sky_e=1.5))
