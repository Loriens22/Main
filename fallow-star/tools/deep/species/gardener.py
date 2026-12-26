"""The Gardener, 41 m to the crown of the hat: coat of leaves sewn like slates, trousers tied with twine, two stumps for boots, a basket on its back with what did not grow here in it. Under the hat there is no face. There is a nest, and in the nest two eggs, and they are warm. One hand is a glove. The other is a pair of secateurs nine metres long"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from leafy import *
from sculpt import rc,noise,smin,smax,ell
b=Beast('gardener'); rg=np.random.default_rng(81); HP=17.5; SH=31.
b.bone('root',(0,0,HP),(0,.1,HP+4)); b.chain('spine',[(0,.1,HP+4),(0,.5,HP+9),(0,1.6,SH+1)],'root'); b.chain('neck',[(0,1.6,SH+1),(0,3.6,SH+3.4)],'spine_01'); b.bone('head',(0,3.6,SH+3.4),(0,4.8,SH+5.),'neck_00')
sp=b.along('spine')
def coat(x,y,z): t=np.clip((z-HP+3.5)/(SH-HP+4.5),0,1); cy=1.6*ss(.25,1.,t)*1.; rx=3.55-1.0*np.sin(t*pi*.95)*.9+.9*ss(.75,.95,t)-1.9*ss(.93,1.,t); ry=2.65-.75*np.sin(t*pi)+.2*ss(.7,.9,t)-1.3*ss(.93,1.,t); d=(np.sqrt((x/rx)**2+((y-cy)/ry)**2)-1)*np.minimum(rx,ry)*.8; return np.maximum(d,np.maximum(HP-3.5-z,z-SH-1.6))
wsp=lambda v:{**{k:c*ss(HP+2.5,HP+5,v[:,2]) for k,c in sp(v).items()},'root':1-ss(HP+2.5,HP+5,v[:,2])}
b.sculpt('cloth',lambda x,y,z:smin(coat(x,y,z),rc(x,y,z,(0,1.7,SH+.6),(0,3.7,SH+3.6),1.15,.85),1.2)+.10*noise(x,y,z,.8,3)-.10*np.abs(np.sin(np.arctan2(y,x)*9+z*.3))*ss(HP+4,HP-3,z),(-4.6,-3.6,HP-3.7),(4.6,5.2,SH+5),.26,12000,True,w=lambda v:{**{k:c*(1-ss(SH+.5,SH+2.,v[:,2]+.4*v[:,1]-.7)) for k,c in wsp(v).items()},'neck_00':ss(SH+.5,SH+2.,v[:,2]+.4*v[:,1]-.7)})
# leaves like slates, lower rows first
for r in range(17):
    z=HP-3.0+r*1.02; n=26-int(r*.35)
    for i in range(n):
        a=(i+.5*(r%2))*2*pi/n+rg.normal(0,.03); d0=A(math.cos(a),math.sin(a),0); lo_,hi_=0.,6.
        for _ in range(22): m_=(lo_+hi_)/2; cy=1.6*ss(.25,1.,np.array((z-HP+3.5)/(SH-HP+4.5))); q=A(0,float(cy),z)+d0*m_; (lo_,hi_)=(m_,hi_) if coat(*[np.array(k) for k in q])<0 else (lo_,m_)
        q=A(0,float(cy),z)+d0*(lo_+.10); petal(b,'leaf',q,d0*.42+A(0,0,-1),d0,2.25*rg.uniform(.85,1.2),.62*rg.uniform(.85,1.15),-.35+rg.normal(0,.12),.30,wsp,rows=9,cols=7,th=.06,ph=rg.uniform(0,6),wav=.02,dens=.8,tw=rg.normal(0,.2))
# collar and scarf of bindweed
for i in range(14): a=i*.449; petal(b,'leaf',(1.35*math.cos(a),2.2+1.2*math.sin(a),SH+1.9),(math.cos(a),math.sin(a)*.9+.1,.15),(0,0,1),2.0,.62,1.0,.3,'neck_00',rows=11,cols=9,th=.06,ph=i,wav=.03)
# the hat: straw in a spiral, brim that has been rained on
c=A(0,4.55,SH+5.3); u=np.linspace(0,2*pi,73); prof=[(0.02,3.1),(1.1,3.0),(1.9,2.55),(2.2,1.6),(2.35,.55),(2.7,.25),(4.0,.05),(5.4,-.35),(6.9,-1.15),(7.4,-1.35)]; Pr=path([(r,z,0) for r,z in prof],40); HATT=[]
G_=np.array([[c+A((r+.10*math.sin(a*5+r))*math.cos(a),(r+.10*math.sin(a*5+r))*math.sin(a),z+(.42*math.sin(a*3+.8)+.22*math.sin(a*7))*ss(2.5,7.4,np.array(r))-.10*r*math.sin(a)*1.) for a in u] for r,z,_ in Pr]); b.sheet('straw',G_,.16,'head',1.3,np.stack(np.broadcast_arrays((u/(2*pi))[None],np.linspace(0,1,40)[:,None]),-1))
b.tube('band',np.array([c+A(2.42*math.cos(a),2.42*math.sin(a),.75) for a in u]),.20*np.ones(73),7,'head',.8,flat=.42*np.ones(73),up=(1,0,0))
for i,(a,k) in enumerate([(.6,0),(.95,1),(1.3,2)]): p=c+A(2.5*math.cos(a),2.5*math.sin(a),.9); [petal(b,'flower',p,A(math.cos(a)+.8*math.cos(t),math.sin(a)+.8*math.cos(t)*.3,.4+.9*math.sin(t)),A(math.cos(a),math.sin(a),.2),.85,.28,.5,.3,'head',rows=8,cols=7,th=.03) for t in np.arange(6)*1.047]; b.ball('egg2',p+A(math.cos(a)*.15,math.sin(a)*.15,.05),.24,12,8,'head',.7)
for i in range(70): a=rg.uniform(0,2*pi); r=7.3; p=c+A(r*math.cos(a),r*math.sin(a),-1.32+.42*math.sin(a*3+.8)+.22*math.sin(a*7)-.73*math.sin(a)); b.spike('strawend',p,p+A(math.cos(a)*.5,math.sin(a)*.5,-.35*rg.uniform(.3,2)),.05,(0,0,0),4,2,'head',.6,.3)
# the nest where a face goes
f0=A(0,5.0,SH+4.05)
for i in range(150): # twigs laid round a hollow that looks forward and down
    a=rg.uniform(0,2*pi); r=rg.uniform(1.10,1.75); h_=rg.uniform(-.75,.35); X_=A(1,0,0); D=unit(A(0,.86,-.18)); Y_=np.cross(D,X_); p=f0+(X_*math.cos(a)+Y_*math.sin(a))*r+D*(h_+.25*(r-1.4)); T_=unit(-X_*math.sin(a)+Y_*math.cos(a)+rg.normal(0,.28,3)); l=rg.uniform(.7,1.5); b.tube('twig',np.array([p-T_*l,p-T_*l*.3+D*.05,p+T_*l*.4+D*.05,p+T_*l]),.045*rg.uniform(.6,1.3),5,'head',.5)
b.sculpt('twig',lambda x,y,z:smax(ell(x,y,z,tuple(f0-D*.35),(1.55,1.25,1.55)),-ell(x,y,z,tuple(f0+D*.55),(1.18,1.35,1.18)),.2)+.10*noise(x,y,z,2.4,4),(-1.9,2.9,SH+2.2),(1.9,6.6,SH+6.),.11,4000,False,w='head',dens=.8)
for s in(-1,1): b.ball('egg',f0+A(s*.52,-.10,.05),.46,26,18,'head',1.4,sq=(.86,.86,1.15),ax=(0,.9,-.2)); 
for i in range(34): p=f0+A(rg.normal(0,.55),.15+rg.normal(0,.12),-1.2+rg.normal(0,.12)); l=rg.uniform(1.5,4.6)*(1-.35*abs(p[0])); b.tube('beard',path([p,p+A(rg.normal(0,.2),.30,-l*.4),p+A(rg.normal(0,.35),.05,-l)],9),.085*(1-.85*np.linspace(0,1,9)),5,'head',.5)
n0=len(b.parts)
# legs
K=[(1.75,.0,HP-.2),(2.35,.95,9.6),(2.25,-.10,2.4),(2.25,.35,.7)]; b.chain('leg0_R',K,'root'); Q=path(K[:3],44); t=np.linspace(0,1,44); b.tube('cloth',Q,(1.62-.55*t)*(1+.05*np.sin(t*37)+.07*np.exp(-((t-.52)/.05)**2)-.24*np.exp(-((t-.80)/.022)**2)-.12*np.exp(-((t-.56)/.02)**2)),20,b.along('leg0_R'),1.)
for q_ in(.80,.56): i=int(q_*43); [b.tube('twine',np.array([Q[i+k]+A((1.62-.55*q_)*.90*math.cos(a),(1.62-.55*q_)*.90*math.sin(a),.12*k+.06*math.sin(a*2)) for a in np.linspace(0,2*pi,25)]),.075,5,b.along('leg0_R'),.5) for k in(0,1)]
b.sculpt('bark',lambda x,y,z:smax(smin(rc(x,y,z,(2.25,.05,3.1),(2.25,.15,1.0),1.42,1.75),ell(x,y,z,(2.25,1.55,.75),(1.55,2.45,.95)),.6),.04-z,.1)+.12*noise(x,y,z,1.3,3)+.10*np.abs(np.sin(np.arctan2(y-.1,x-2.25)*7+z*.4))*.6,(-.1,-2.2,-.1),(4.5,4.4,4.8),.16,7000,False,w='leg0_R_02')
for a in(.2,1.1,2.6,3.6,5.2): o=A(math.cos(a),math.sin(a),0); p=A(2.25,.3,.5)+o*1.5; b.tube('bark',path([p,p+o*1.0+A(0,0,-.2),p+o*1.9+A(0,0,-.42)],9),.42*(1-.75*np.linspace(0,1,9)),8,'leg0_R_02',.7)
for i in range(30): a=rg.uniform(0,2*pi); q_=rg.uniform(.05,.95); i_=int(q_*43); o=A(math.cos(a),math.sin(a),0); petal(b,'leaf',Q[i_]+o*(1.62-.55*q_)*.95,o*.35+A(0,0,-1),o,1.7,.42,-.3,.3,b.along('leg0_R'),rows=8,cols=6,th=.05,ph=i)
# upper arms and sleeves the same both sides
KA=[(3.0,1.7,SH-.4),(5.9,2.4,SH-7.2),(5.2,6.2,SH-13.4)]; b.chain('arm_R',KA,'spine_01'); Q=path(KA,40); t=np.linspace(0,1,40); b.tube('cloth',Q,(1.25-.42*t)*(1+.05*np.sin(t*33)+.10*np.exp(-((t-.52)/.06)**2)+.28*ss(.93,1.,t)),18,b.along('arm_R'),1.); al=b.along('arm_R')
for i in range(46): a=rg.uniform(0,2*pi); q_=rg.uniform(.02,.92); i_=int(q_*39); T_=unit(Q[min(39,i_+1)]-Q[max(0,i_-1)]); u1=unit(np.cross(T_,[.2,1,.1])); o=u1*math.cos(a)+np.cross(T_,u1)*math.sin(a); petal(b,'leaf',Q[i_]+o*(1.22-.42*q_),o*.35+T_,o,1.75,.46,-.3,.3,al,rows=8,cols=6,th=.05,ph=i)
mirror_bones(b); b.mirror(n0)
# left hand: a glove
w=A(-5.2,6.2,SH-13.4); D=unit(A(.10,.45,-1)); X_=unit(np.cross(D,[0,1,.3])); Y_=np.cross(X_,D); b.bone('hand_L',w,w+D*2.0,'arm_L_01'); b.sculpt('glove',lambda x,y,z:smin(rc(x,y,z,tuple(w-D*.3),tuple(w+D*1.1),.95,1.0),ell(x,y,z,tuple(w+D*1.7),(1.25,.85,1.25)),.4)+.06*noise(x,y,z,1.8,3),tuple(w-A(2.2,1.8,3.9)),tuple(w+A(2.2,2.6,1.6)),.13,3500,False,w='hand_L')
for i in range(5): a=(i-2)*.30 if i else -1.05; L=[2.0,3.1,3.5,3.3,2.7][i]; p=w+D*(1.0 if i==0 else 2.3)+X_*((i-2.5)*.55 if i else -1.0); d=unit(D+X_*a*(.7 if i else .9)); nm=f'fg{i}_L'; Kk=[p,p+d*L*.40+Y_*.10,p+d*L*.74+Y_*.02,p+d*L-Y_*.22]; b.chain(nm,Kk,'hand_L'); q=path(Kk,20); t=np.linspace(0,1,20); b.tube('glove',q,.42*(1-.28*t)*(1+.10*np.exp(-((t-.40)/.05)**2)+.10*np.exp(-((t-.74)/.05)**2)),11,b.along(nm),.9)
# right hand: secateurs
w=A(5.2,6.2,SH-13.4); D=unit(A(-.12,.62,-1)); X_=unit(np.cross(D,[0,1,.3])); Y_=np.cross(X_,D); b.bone('hand_R',w,w+D*2.2,'arm_R_01'); pv=w+D*4.0; b.sculpt('glove',lambda x,y,z:rc(x,y,z,tuple(w-D*.3),tuple(w+D*1.7),.95,1.15)+.06*noise(x,y,z,1.8,5),tuple(w-A(1.9,1.8,3.6)),tuple(w+A(1.9,3.0,1.6)),.13,2600,False,w='hand_R')
b.tube('metal',np.array([pv-Y_*.42,pv+Y_*.42]),.52,16,'hand_R',1.); b.tube('brass',np.array([pv-Y_*.50,pv+Y_*.50]),.26,14,'hand_R',1.)
def blade(nm,s,L,curve,wd,hook):
    b.bone(nm,pv,pv+D*L*.5,'hand_R'); v=np.linspace(0,1,30)[:,None]; u=np.linspace(0,1,9)[None]; mid=pv+D*(L*v)[...,None][:,0]*1.; off=X_*s; o1=(curve*np.sin(v*pi*.9)*L*.10+.10+.55*v*(1-v)); wdt=wd*np.where(v<.12,.6+3.3*v,1.-(np.clip((v-.12)/.88,0,1))**2.2); PP=(pv+D*(L*v*(1-.05*hook*v))[...,None]+off*((-.18+o1)*1.0+(u-.0)*wdt-hook*1.1*v**3)[...,None]); th=.20*(1-.93*(1-u)**1.0*1.)*np.ones_like(v)*(1-.4*v) if not hook else .30*(1-.55*(1-u))*(1-.5*v); b.sheet('metal',PP+Y_*(.13 if hook else -.10),th,nm,1.3,np.stack(np.broadcast_arrays(u,v),-1))
    H_=path([pv,pv-D*1.6+off*-.55*1.0,pv-D*3.6-off*1.15,pv-D*5.2-off*1.0],20); b.tube('handle',H_,.30*(1+.20*np.sin(np.linspace(0,1,20)*pi)),10,nm,1.,flat=.42*np.ones(20),up=tuple(Y_))
blade('blade0',1,8.6,1.0,1.75,0); blade('blade1',-1,7.4,.5,1.05,1)
t=np.linspace(0,1,90); b.tube('brass',np.stack([pv-D*(1.5+.10*0)+X_*(-1.0+2.0*q)+D*.26*math.sin(q*2*pi*9)+Y_*.26*math.cos(q*2*pi*9) for q in t]),.07,5,'hand_R',.5)
# basket
bc=A(0,-3.7,SH-6.2); 
for i in range(15): z=-4.4+i*.62; r=1.95+.95*((z+4.4)/8.7); b.tube('wicker',np.array([bc+A((r*1.25+.09*math.sin(a*15+i*pi))*math.cos(a),(r+.09*math.sin(a*15+i*pi))*math.sin(a),z) for a in np.linspace(0,2*pi,61)]),.17,5,'spine_01',.7)
for i in range(30): a=i*2*pi/30; b.tube('wicker',np.array([bc+A((1.95+.95*q)*1.25*math.cos(a),(1.95+.95*q)*math.sin(a),-4.5+8.9*q) for q in np.linspace(0,1,9)]),.10,5,'spine_01',.6)
b.tube('wicker',np.array([bc+A(2.95*1.25*math.cos(a),2.95*math.sin(a),4.35+.05*math.sin(a*30)) for a in np.linspace(0,2*pi,61)]),.30,7,'spine_01',.8); b.sculpt('mulch',lambda x,y,z:ell(x,y,z,tuple(bc+A(0,0,3.0)),(3.0,2.3,1.5))+.25*noise(x,y,z,1.1,6),tuple(bc+A(-3.5,-2.8,1.)),tuple(bc+A(3.5,2.8,5.)),.24,2200,False,w='spine_01')
for s in(-1,1): b.tube('twine',path([(s*2.1,-1.4,SH-1.9),(s*2.3,.6,SH+1.3),(s*2.0,3.2,SH-.6),(s*2.2,2.2,SH-5.2),(s*2.1,-1.6,SH-8.8)],30),.20,6,wsp,.6)
def bar(p,q,r,k='thing',n=7): b.tube(k,np.array([A(*p),(A(*p)+A(*q))/2,A(*q)]),r,n,'spine_01',.7)
o=bc+A(1.3,.2,4.6) # a chair, legs up
[bar(o+A(x,y,0),o+A(x*1.1,y*1.1,3.0),.14) for x in(-.8,.8) for y in(-.8,.8)]; bar(o+A(-1.,0,.1),o+A(1.,0,.1),.55); bar(o+A(-.9,-.9,1.7),o+A(.9,-.9,1.7),.09); o=bc+A(-1.5,.3,4.2); bar(o,o+A(-.5,-.3,3.2),.12); b.ball('egg2',o+A(-.55,-.33,3.6),.62,14,10,'spine_01',.8); bar(o+A(-.62,-.36,4.2),o+A(-.66,-.38,4.5),.35); a_=np.linspace(0,2*pi,25); b.tube('rubber',np.array([bc+A(-.1+1.5*math.cos(a),-1.6,4.9+1.5*math.sin(a)) for a in a_]),.42,9,'spine_01',.8); P=np.array([[bc+A(-2.3+1.9*p*.8-.5*q,1.2-.2*q,3.6+4.6*q) for p in(0,.5,1)] for q in(0,.5,1)]); b.sheet('door',P,.22,'spine_01',1.,None)
# belt with tools and labels
a_=np.linspace(0,2*pi,49); b.tube('twine',np.array([A(3.25*math.cos(a),.35+2.5*math.sin(a),HP+3.1+.12*math.sin(a*3)) for a in a_]),.26,7,'root',.6)
for i,a in enumerate((.5,1.0,1.9,2.4,2.8)): p=A(3.4*math.cos(a),.35+2.65*math.sin(a),HP+2.8); l=2.4+.5*(i%2); b.chain(f'tool{i}',[p,p+A(.1*math.cos(a),.1*math.sin(a),-l*.5),p+A(.12*math.cos(a),.12*math.sin(a),-l)],'root'); (b.sheet('label',np.array([[p+A(-math.sin(a)*u_*.55,math.cos(a)*u_*.55,-.3-1.9*v_)+A(math.cos(a),math.sin(a),0)*.12 for u_ in(-1,0,1)] for v_ in(0,.5,1)]),.07,b.along(f'tool{i}'),1.2) if i%2==0 else (b.tube('handle',np.array([p,p+A(0,0,-1.1)]),.16,8,b.along(f'tool{i}'),.7),b.spike('metal',p+A(.05,0,-1.1),p+A(.1*math.cos(a),.1*math.sin(a),-2.7),.36,(0,0,0),9,5,b.along(f'tool{i}'),.5,.8,flat=.35)))
def paint(T):
    P=T.p; s,t=T.s,T.t; big=fbm(P,.12,5); med=fbm(P,.5,7); fin=fbm(P,3.,9,4); wv=.5+.25*np.sin(P[:,2]*17+P[:,0]*5)*np.sin((P[:,0]+P[:,1])*17); c=mix(np.broadcast_to(hx('3a3a22'),(len(P),3)),hx('7a7044'),np.clip(.4+.6*med+.4*(wv-.5),0,1)); h=.02*wv+.02*fin; ro=.88+0*h; em=0*h; tr=.12+0*h; u8=T.is_
    lf=leafpaint(T,'6f8a3a','2f4422','bcd080','8a5a2c',9,.35,4,'9a6a2c'); L={'leaf':lf,'flower':petalpaint(T,'fff0b0','f8b060','d85a40',None,9,.5,5,.15),'bark':barkpaint(T,'6a5238','2a1e14','a88a62','5a7a34','c8ccb0',.28,11),'twig':barkpaint(T,'7a6248','32241a','b89a72',None,None,.9,13),'beard':barkpaint(T,'8a7458','40301f','c8b088',None,None,.9,15),'mulch':barkpaint(T,'4a3a24','1c140c','7a8a3a','6a8a34',None,.5,17)}
    for n,(c2,h2,r2,e2,t2) in L.items(): m=u8(n); c[m]=c2[m]; h=np.where(m,h2,h); ro=np.where(m,r2,ro); em=np.where(m,e2,em); tr=np.where(m,t2,tr)
    m=u8('straw')|u8('strawend')|u8('wicker')|u8('twine'); sp_=np.abs(np.sin(t*120+s*6)); st=np.abs(np.sin(s*220+np.floor(t*38)*1.7)); sc=mix(np.broadcast_to(hx('7a5a28'),c.shape),hx('e0c078'),np.clip(.35+.4*sp_*st+.4*med+.2*fin,0,1)); sc=lay(sc,'4a3a1c',ss(.2,.6,big+.3*fin)*.5); sc=lay(sc,'6a7a34',ss(.25,.6,fbm(P,.3,31)+.3*fin)*ss(.2,.7,T.n[:,2])*u8('straw')*.8); c[m]=sc[m]; h=np.where(m,.05*sp_*st,h); ro=np.where(m,.8,ro); tr=np.where(m,.2,tr); m=u8('wicker')|u8('twine'); c[m]=(sc*A(.80,.68,.56).astype(F))[m]
    m=u8('glove'); gc=mix(np.broadcast_to(hx('6a4a2c'),c.shape),hx('b88a54'),np.clip(.5+.8*med+.3*fin,0,1)); gc=lay(gc,'2f2414',ss(.4,.15,ridged(P,1.2,33,4))*.6); c[m]=gc[m]; h=np.where(m,.03*ridged(P,1.2,33,4),h); ro=np.where(m,.55,ro)
    m=u8('metal'); mc=mix(np.broadcast_to(hx('4a4e50'),c.shape),hx('c8ccd0'),np.clip(.35+.5*fbm(P*A(1,1,.2).astype(F),2.,35)+.7*ss(.45,.05,s),0,1)); mc=lay(mc,'8a4a24',ss(.15,.5,fbm(P,.7,37)+.4*fin)*ss(.1,.5,s)*.8); mc=lay(mc,'4a7a34',ss(.55,.75,fbm(P,1.1,39))*.5); c[m]=mc[m]; ro=np.where(m,.28+.4*ss(.2,.6,s),ro); h=np.where(m,.01*fin,h); tr=np.where(m,0,tr)
    for n,k,r_ in(('brass','a8823a',.35),('handle','8a3a22',.5),('band','5a2a2a',.8),('thing','6a4a30',.7),('rubber','1c1c1c',.9),('door','7a8a7a',.6),('label','e8dcb8',.8)): m=u8(n); q=(.75+.4*np.clip(.5+med+.4*fin,0,1))[:,None]; c[m]=(np.broadcast_to(hx(k),c.shape)*q)[m]; ro=np.where(m,r_,ro); h=np.where(m,.012*fin,h)
    m=u8('egg'); c[m]=lay(np.broadcast_to(hx('fff0d0'),c.shape).copy(),'c89a6a',ss(.25,.6,fbm(P,3.,41))*.5)[m]; em=np.where(m,.55,em); ro=np.where(m,.4,ro); tr=np.where(m,.6,tr); m=u8('egg2'); c[m]=hx('ffcf80'); em=np.where(m,.4,em); return c,h,ro,em,tr
run(b,paint,[((44,58,24),(0,2,20),40),((4,21,22),(0,4.6,35.2),30),((-46,-50,38),(0,0,20),42)],size=2048,ao=6.,light=dict(sky=(.18,.18,.17),sky_e=1.5))
