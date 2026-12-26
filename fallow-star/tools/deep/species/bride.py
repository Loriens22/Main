"""Bride, 4.6 m tall: a mantis that is an orchid as long as she stands still. White going to rose at the edges, thighs spread into petals, the abdomen held up behind like an open flower, a veil. The arms are folded as if in prayer and have forty spines on them"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from leafy import *
from sculpt import rc,noise,smin,smax,ell
b=Beast('bride'); rg=np.random.default_rng(41); H=1.85
b.bone('root',(0,-.25,H),(0,.35,H+.10)); b.chain('thorax',[(0,.35,H+.08),(0,.75,H+.75),(0,1.05,H+1.55)],'root'); b.bone('head',(0,1.05,H+1.55),(0,1.45,H+1.62),'thorax_01'); K=[(0,-.35,H),(0,-.95,H+.12),(0,-1.45,H+.55),(0,-1.62,H+1.15),(0,-1.45,H+1.7)]; b.chain('abd',K,'root')
at,ab_=b.along('thorax'),b.along('abd'); Qa=path(K,14)
def f(x,y,z):
    d=ell(x,y,z,(0,.0,H),(.24,.52,.21)); Q=path([(0,.30,H+.06),(0,.72,H+.70),(0,1.02,H+1.42)],8)
    for i in range(7): t=i/6; r=.135+.075*math.exp(-((t-.72)/.20)**2); d=smin(d,rc(x,y,z,Q[i],Q[i+1],r,.135+.075*math.exp(-(((i+1)/6-.72)/.20)**2)),.05)
    for i in range(13): t=i/12; r=lambda t:.10+.30*math.sin(min(1,t*.95+.05)*pi)**.8; seg=.028*math.cos(i*pi); d=smin(d,rc(x,y,z,Qa[i],Qa[i+1],r(t)+seg*0,r((i+1)/12)),.05)
    a=np.abs(x); hd=ell(x,y,z,(0,1.16,H+1.64),(.20,.15,.15)); hd=smin(hd,rc(x,y,z,(0,1.20,H+1.60),(0,1.34,H+1.40),.10,.045),.06); hd=smin(hd,rc(a,y,z,(.12,1.15,H+1.70),(.30,1.13,H+1.86),.095,.075),.05); hd=smin(hd,rc(x,y,z,(0,1.16,H+1.76),(0,1.13,H+1.98),.05,.018),.05); return smin(d,hd,.07)
b.sculpt('skin',lambda x,y,z:f(x,y,z)+.006*noise(x,y,z,8.,3),(-.60,-2.1,H-.35),(.60,1.50,H+2.15),.024,14000,True,w=lambda v:{**{a:c*ss(-.25,-.55,v[:,1]) for a,c in ab_(v).items()},'root':ss(-.55,-.25,v[:,1])*(1-ss(.25,.50,v[:,1])),**{a:c*ss(.25,.50,v[:,1])*(1-ss(H+1.44,H+1.54,v[:,2]+.0*v[:,1])) for a,c in at(v).items()},'head':ss(.6,.8,v[:,1])*ss(H+1.44,H+1.54,v[:,2])})
# the flower behind: petals along the abdomen, each with its own bone, that lie shut or open
k=0
for i,(t,n_,L,W) in enumerate([(.30,3,.95,.40),(.58,4,1.15,.46),(.84,5,1.05,.40)]):
    c=A(*Qa[int(t*13)]); D=unit(A(*Qa[min(13,int(t*13)+1)])-c); X_=A(1,0,0); Y_=np.cross(D,X_)
    for j in range(n_): a=(j-(n_-1)/2)*(2*pi/ (n_+1.4))-pi/2*1; o=X_*math.cos(a)+Y_*math.sin(a); petal(b,'petal',c+o*.24,o+D*.75,D-o*.3,L,W,-.55,.45,name=f'pet{k}',parent=f'abd_{min(3,int(t*4)):02d}',nb=2,rows=20,cols=15,wav=.022,wn=3,ph=k,th=.018,dens=1.1); k+=1
n0=len(b.parts); b.ball('eye',(.335,1.14,H+1.895),.092,24,16,'head',1.6,ax=(.75,.55,.45),sq=(1,1,1.25)); feeler(b,'stalk','ant_R',[(.05,1.24,H+1.80),(.18,1.55,H+2.25),(.42,1.75,H+2.55),(.75,1.70,H+2.70)],.016,.004,'head',3,5,20)
b.spike('jaw',(.03,1.36,H+1.42),(.015,1.42,H+1.28),.035,(.03,0,0),7,4,'head',.7,1.)
# arms that pray
KA=[(.13,1.00,H+1.18),(.36,1.12,H+.58),(.30,1.78,H+1.32),(.22,1.42,H+.62),(.20,1.58,H+.42)]; b.chain('arm_R',KA,'thorax_01'); rr=[(.075,.095),(.100,.062),(.062,.030),(.024,.012)]
for i in range(4):
    p,q=A(*KA[i]),A(*KA[i+1]); t=np.linspace(-.03,1.02,16); g=np.interp(t,[0,.3,1],[rr[i][0]*.85,max(rr[i])*(1.25 if i==1 else 1.),rr[i][1]]); b.tube('skin',p+(q-p)*t[:,None],g,12,f'arm_R_{i:02d}',1.2,flat=g*(.62 if i in(1,2) else .85),up=(1,0,0))
    if i in(1,2):
        d=unit(q-p); s_=unit(np.cross(d,[1,0,0])); s_=s_ if (s_@A(0,-1,0) if i==1 else s_@A(0,-1,0))>0 else -s_
        for j in range(12 if i==1 else 15):
            for sd in(-1,1): u=.14+.80*j/(12 if i==1 else 15); l=.115*(1+.6*(j%3==0))*(1-.4*u); o=p+(q-p)*u; b.spike('thorn',o+A(sd*.030,0,0),o+s_*(np.interp(u,t,g)+l)+A(sd*.05,0,0)+d*.03*(1 if i==1 else -1),.016,(0,0,0),6,3,f'arm_R_{i:02d}',.7,.7)
petal(b,'petal',(.40,1.32,H+.82),(.7,-.5,-.3),(.3,.2,.9),.42,.17,.5,.35,'arm_R_01',rows=12,cols=9,th=.012)
# legs: thigh a petal
for i,(y,fx,fy,ky) in enumerate([(.18,1.55,1.05,.62),(-.22,1.62,-.85,-.72)]):
    K=[(.18,y,H-.02),(.95,ky,H+.42),(1.30,(ky+fy)/2,.95),(fx,fy,.10)]; nm=f'leg{i}_R'; seglimb(b,'skin',nm,K,[.062,.050,.038,.022],'root',k=9,cuff=.18,neck=.7,seed=i,dens=1.); p,q=A(*K[0]),A(*K[1]); d=unit(q-p)
    for s in(-1,1): petal(b,'petal',p+d*.16,d+A(0,0,s*.55)+A(0,0,-.10),np.cross(d,[0,0,1.])*s,.86,.34,.30,.30,f'{nm}_00',rows=16,cols=11,wav=.03,wn=3,ph=i+s,th=.014,dens=1.1)
    petal(b,'petal',A(*K[2])+A(0,0,.06),unit(A(*K[3])-A(*K[2])),(1,0,.3),.42,.10,.4,.3,f'{nm}_02',rows=10,cols=7,th=.010); [b.spike('thorn',A(*K[3])+A(0,0,.02),A(fx+.14*math.cos(a),fy+.14*math.sin(a),0),.018,(0,0,.03),6,3,f'{nm}_02',.8,.6) for a in(-.6,.6,2.2,3.7)]
mirror_bones(b); b.mirror(n0)
# the veil, from the crown down the back
R_,C_=34,41; v=np.linspace(0,1,R_)[:,None]; u=np.linspace(-1,1,C_)[None]; W=.20+.95*v**.8; x=np.sin(u*1.25)*W; y=1.08-(.18+1.15*v**1.1)*np.cos(u*1.25)*.9-.25*v; z=H+1.96-2.55*v**1.08+.05*np.cos(u*2)+.05*np.sin(u*23)*v**3; y=y+.055*np.sin(u*17+v*2)*v; b.chain('veil',[(0,.95,H+1.95),(0,.55,H+1.45),(0,.15,H+.75),(0,-.25,H-.05),(0,-.55,H-.6)],'head'); b.sheet('lace',np.stack(np.broadcast_arrays(x,y,z),-1),.008,b.along('veil'),1.2,np.stack(np.broadcast_arrays((u+1)/2,v),-1))
for i in range(11): a=(i-5)*.30; p=A(.215*math.sin(a),1.08-.17*math.cos(a)*.6,H+1.93+.03*math.cos(a)); [petal(b,'petal',p,(math.cos(t)*.8,math.sin(t)*.8,.7),(0,0,1),.10,.036,.6,.3,'head',rows=6,cols=5,th=.005) for t in np.arange(5)*1.257+i]; b.ball('bead',p+A(0,0,.03),.016,8,6,'head',.6)
def paint(T):
    P=T.p; s,t=T.s,T.t; med=fbm(P,2.6,7); fin=fbm(P,20,9,3); W_=ridged(P,9.,11,3); c=mix(np.broadcast_to(hx('efe6e4'),(len(P),3)),hx('ffffff'),np.clip(.5+med,0,1)); c=lay(c,'e89ab4',ss(.25,.7,med+.35*ss(-.6,-1.6,P[:,1]))*.55); c=lay(c,'b0c890',ss(.72,.95,W_)*.35); c=lay(c,'c84a78',ss(H+1.62,H+1.40,P[:,2])*ss(1.18,1.3,P[:,1])*.7); bands=np.abs(np.sin(np.hypot(P[:,1]+.4,P[:,2]-H-1.3)*9))**6*ss(-.5,-.8,P[:,1]); c=lay(c,'e07a9c',bands*.5); h=.0016*W_+.0008*fin-.006*bands; ro=.30+.08*fin; em=0*h; tr=.5+0*h
    pq=petalpaint(T,'fdf6ee','fbdfe6','ee7aa4','d8487e',24,1.2,3,0,'c0305c','e8508a'); m=T.is_('petal'); c[m]=pq[0][m]; h=np.where(m,pq[1],h); ro=np.where(m,pq[2],ro); em=np.where(m,.04*ss(.5,1,t),em); tr=np.where(m,pq[4],tr)
    m=T.is_('lace'); X=np.stack([(s-.5)*(1.2+2.6*t)*5,t*9,0*s],1).astype(F); d1,d2,ci=cell(X,1.,13); net=np.exp(-((d2-d1)/.13)**2); an=np.arctan2(((X[:,1]+.5)%1)-.5,((X[:,0]+.5)%1)-.5); mot=np.exp(-((np.hypot(((X[:,1]+.5)%1)-.5,((X[:,0]+.5)%1)-.5)-.24-.06*np.cos(an*5))/.05)**2)*(np.floor(X[:,1]+.5)%2>.5); hem=ss(.92,.96,t)+ss(.965,.99,np.abs(s-.5)*2); k=np.clip(np.maximum(net,mot)+hem,0,1); lc=lay(np.broadcast_to(hx('e4dce8'),c.shape).copy(),'ffffff',k); c[m]=lc[m]; h=np.where(m,.002*k,h); ro=np.where(m,.7,ro); tr=np.where(m,.55+.45*(1-k),tr)
    for n,k_,r_ in(('thorn','6a1030',.25),('stalk','e8c0cc',.5),('jaw','3a0818',.2)): m=T.is_(n); c[m]=hx(k_); ro=np.where(m,r_,ro)
    m=T.is_('bead'); c[m]=hx('fff4d8'); em=np.where(m,.35,em); m=T.is_('eye'); ec=mix(np.broadcast_to(hx('e8b0c8'),c.shape),hx('c86a94'),np.clip(.5+.5*np.sin(t*2*pi*14),0,1)*.5); ec=lay(ec,'2a0614',ss(.17,.11,s)); c[m]=ec[m]; ro=np.where(m,.08,ro); return c,h,ro,em,tr
run(b,paint,[((5.2,7.2,3.6),(0,-.1,2.2),40),((.9,5.0,3.5),(0,1.0,3.1),34),((-5.6,-5.2,4.2),(0,-.3,2.2),42)],size=2048,ao=.6,light=dict(sky=(.18,.17,.20),sky_e=1.5))
