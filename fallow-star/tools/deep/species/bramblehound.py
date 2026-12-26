"""Bramblehound, 2.8 m: the shape of a dog, worked out in thorn. Everything is cane: ribs, legs, a tail like a whip. There is nothing in the ribs but a rose, and the rose is lit. The skull is the only solid thing about it"""
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from leafy import *
from sculpt import rc,noise,smin,smax,ell
b=Beast('bramblehound'); rg=np.random.default_rng(51); H=1.28
S_=[(0,-.95,H+.02),(0,-.50,H+.12),(0,.0,H+.10),(0,.50,H+.14)]; b.bone('root',(0,0,H),(0,.45,H+.05)); b.chain('hip',[(0,0,H+.05),(0,-.50,H+.08),(0,-.95,H+.02)],'root'); b.chain('neck',[(0,.50,H+.12),(0,.90,H+.42),(0,1.18,H+.55)],'root'); b.bone('head',(0,1.18,H+.55),(0,1.85,H+.42),'neck_01'); b.bone('jaw',(0,1.30,H+.40),(0,1.80,H+.22),'head'); b.chain('tail',[(0,-.95,H+.05),(0,-1.35,H+.20),(0,-1.80,H+.10),(0,-2.25,H-.25),(0,-2.6,H-.35)],'hip_01')
wt=lambda v:{'root':ss(-.35,.05,v[:,1]),'hip_00':ss(.05,-.25,v[:,1])*ss(-.70,-.45,v[:,1]),'hip_01':ss(-.45,-.70,v[:,1])}
def cane(P,r,w,n=24,th=6,sp=.055,k=7,part='cane',dens=1.,tw=.012):
    Q=path(P,n); t=np.linspace(0,1,n); r=np.broadcast_to(np.asarray(r if np.ndim(r) else [r]*2,float),(2,)) if np.ndim(r)<1 or len(np.atleast_1d(r))==2 else r; R=(np.interp(t,[0,1],r))*(1+.10*np.sin(t*n*.9)); Q=Q+np.stack([np.sin(t*9+Q[0,1]*7),np.cos(t*8+Q[0,0]*9),np.sin(t*7+2)],1)*tw; b.tube(part,Q,R,k,w,dens); T=unit(np.gradient(Q,axis=0))
    for j in range(th): i=int(rg.uniform(.08,.94)*(n-1)); a=rg.uniform(0,2*pi); u=unit(np.cross(T[i],[.3,.2,1.])); o=u*math.cos(a)+np.cross(T[i],u)*math.sin(a); l=sp*rg.uniform(.7,1.6); b.spike('thorn',Q[i]+o*R[i]*.7,Q[i]+o*(R[i]+l)-T[i]*l*.55,R[i]*.62+.004,T[i]*l*.12,6,3,w,.75,.6)
    return Q
# spine: three canes twisted; ribs of eleven a side
for k in range(4): a=k*pi/2; cane([(0+.045*math.cos(a+y*3),y,z+.045*math.sin(a+y*3)) for _,y,z in path([(0,-1.0,H+.03),(0,-.5,H+.20),(0,.0,H+.22),(0,.52,H+.20)],9)],(.034,.034),wt,40,16)
n0=len(b.parts)
for i in range(11):
    y=.48-.118*i; q=math.sin((i+2.2)/13.5*pi); w_=.155+.205*q; d_=.26+.30*q; cane([(.02,y,H+.21),(w_*.8,y-.03,H+.14),(w_,y-.07,H-.10),(w_*.72,y-.05,H-.10-d_*.70),(.05,y+.02,H-.02-d_*.98)],(.023,.014),wt,22,7,.05)
for z0,x0 in((-.02,.33),(-.26,.30)): cane([(x0*.5,.50,H+z0),(x0,.15,H+z0-.02),(x0*.95,-.35,H+z0),(x0*.45,-.80,H+z0+.06)],(.018,.012),wt,30,9,.05)
# shoulders, haunches, legs
for i,(K,nm,par) in enumerate([([(.17,.36,H+.02),(.25,.50,H-.36),(.23,.24,H-.72),(.24,.42,H-1.10),(.24,.52,.05)],'leg0_R','root'),([(.15,-.74,H+.02),(.25,-.52,H-.44),(.24,-.98,H-.70),(.24,-.86,H-1.10),(.24,-.72,.05)],'leg1_R','hip_01')]):
    b.chain(nm,K,par); w=b.along(nm,.35); QQ=path(K,30); [cane([tuple(p+A(.052*math.cos(k*2.09+j*.8),.062*math.sin(k*2.09+j*.8),0)*(1.3-.028*j)) for j,p in enumerate(QQ)][::3],(.034,.017),w,30,10,.055) for k in range(3)]; cane(K,(.040,.022),w,26,8)
    for a in(-.55,-.15,.25,.65): e=A(*K[-1]); t=e+A(.15*math.sin(a),.19*math.cos(a),-.02); cane([e+A(0,-.03,.05),(e+t)/2+A(0,0,.035),t],(.024,.014),f'{nm}_03',7,1,.03); b.spike('claw',t,t+A(.07*math.sin(a),.09*math.cos(a),-.035),.015,(0,0,.018),6,4,f'{nm}_03',.8,.8)
wn=b.along('neck'); [cane([(.09*math.cos(a),.45,H+.12+.12*math.sin(a)),(.085*math.cos(a+.6),.82,H+.38+.10*math.sin(a+.6)),(.075*math.cos(a+1.2),1.20,H+.55+.08*math.sin(a+1.2))],(.028,.022),wn,22,8) for a in(-1.2,-.3,.6,1.4)]
b.ball('hip',(.110,1.44,H+.640),.040,18,12,'head',1.3,ax=(.7,.7,.25)); cane([(.10,1.10,H+.68),(.20,.98,H+.86),(.24,.82,H+.90)],(.030,.008),'head',10,4); petal(b,'leaf',(.12,1.12,H+.68),(.45,-.75,.65),(0,.5,.8),.34,.085,.5,.35,name='ear_R',parent='head',nb=2,rows=12,cols=7,th=.010)
mirror_bones(b); b.mirror(n0)
def sk(x,y,z):
    a=np.abs(x); z=z-H; d=ell(x,y,z,(0,1.24,.58),(.185,.25,.165)); d=smin(d,rc(x,y,z,(0,1.36,.54),(0,1.86,.40),.125,.062),.07); d=smin(d,rc(a,y,z,(.13,1.22,.60),(.10,1.52,.60),.055,.035),.04); d=smax(d,-ell(a,y,z,(.125,1.45,.645),(.070,.085,.060)),.025); d=smax(d,-ell(a,y,z,(.032,1.90,.435),(.022,.045,.020)),.015); d=smax(d,.365+.02*np.sin(y*40)-.10*(y-1.4)-z+0*x,.03); return d
def jw(x,y,z): z=z-H; d=np.minimum(rc(np.abs(x),y,z,(.12,1.24,.40),(.035,1.82,.255),.040,.030),rc(x,y,z,(-.03,1.82,.255),(.03,1.82,.255),.032,.032)); return d
b.sculpt('skull',lambda x,y,z:sk(x,y,z)+.007*noise(x,y,z,11.,3)-.008*np.abs(noise(x,y,z,24.,4)),(-.30,.92,H+.24),(.30,1.98,H+.84),.014,7000,True,w='head',dens=1.3); b.sculpt('skull',lambda x,y,z:jw(x,y,z)+.006*noise(x,y,z,14.,3),(-.22,1.12,H+.14),(.22,1.92,H+.52),.013,2200,True,w='jaw',dens=1.2)
for s in(-1,1):
    for i in range(11): q=i/10; x=s*(.115-.075*q); y=1.36+.48*q; zz=H+.375-.10*(y-1.4); l=.050+.05*(i in(8,9))+.02*rg.uniform(); b.spike('thorn',(x,y,zz+.03),(x*1.05,y+.015,zz-l),.016,(0,0,0),6,3,'head',.8,.8); b.spike('thorn',(x*.92,y+.02,H+.40-.145*q-.03),(x*.92,y+.03,H+.43-.145*q+l*.8),.014,(0,0,0),6,3,'jaw',.8,.8)
cane(path([(0,-.95,H+.05),(0,-1.35,H+.20),(0,-1.80,H+.10),(0,-2.25,H-.25),(0,-2.6,H-.35)],12),(.038,.008),b.along('tail'),40,26,.07)
for i in range(9): k=rg.uniform(.05,.9); Q=path([(0,-.95,H+.05),(0,-1.35,H+.20),(0,-1.80,H+.10),(0,-2.25,H-.25),(0,-2.6,H-.35)],30); petal(b,'leaf',Q[int(k*29)],(rg.normal(),-.6,rg.normal()),(0,0,1),.15,.042,.7,.3,b.along('tail'),rows=8,cols=5,th=.006)
for i in range(26): a=rg.uniform(-.4,3.5); y=rg.uniform(-.9,.45); petal(b,'leaf',(.30*math.cos(a),y,H+.02+.24*math.sin(a)),(math.cos(a),rg.normal(0,.6),math.sin(a)),(0,0,1),rg.uniform(.10,.2),.05,.7,.3,wt,rows=8,cols=5,th=.006,ph=i)
# the rose
c=A(0,.12,H-.12); b.bone('rose',c,c+A(0,.1,.1),'root'); cane([(0,.0,H+.18),(.03,.08,H+.05),tuple(c-A(0,.04,.06))],(.018,.014),'root',10,4)
for ring,(n_,L,cu,up) in enumerate([(3,.10,1.6,1.2),(5,.15,1.35,.8),(6,.20,1.0,.35),(7,.24,.7,-.05)]):
    for j in range(n_): a=j*2*pi/n_+ring*.5; o=A(math.cos(a),math.sin(a)*.8,math.sin(a)*.4); X_=unit(o); D=unit(A(0,.45,.6)); petal(b,'rose',c+X_*.015*ring,X_*(1-.25*up)+D*(.4+up),X_-D*.2,L,.075+.022*ring,cu if ring<3 else -.5,-.35,'rose',rows=9,cols=9,wav=.02,wn=2,ph=j,th=.006,dens=1.1)
def paint(T):
    P=T.p; s,t=T.s,T.t; med=fbm(P,4.,7); fin=fbm(P,30,9,3); c=mix(np.broadcast_to(hx('3a1c20'),(len(P),3)),hx('8a4a44'),np.clip(.45+.8*med+.3*fin,0,1)); st=np.abs(np.sin(s*2*pi*3)); c=lay(c,'5a7a3a',ss(.1,.5,fbm(P,2.2,21))*.55); c=lay(c,'1c0c10',ss(.92,1.,st)*.5); h=.0016*st+.0010*fin; ro=.42+.1*fin; em=0*h; tr=.12+0*h
    m=T.is_('thorn')|T.is_('claw'); tc=mix(np.broadcast_to(hx('8a2a30'),c.shape),hx('f0c8b0'),ss(.25,.95,s)); c[m]=tc[m]; ro=np.where(m,.25,ro); h=np.where(m,0,h); tr=np.where(m,.35,tr)
    m=T.is_('skull'); sc,sh,sr,_,_=barkpaint(T,'a08a70','2c1a16','dccab0',None,None,3.,11,(1,.35,1),0,'ffb050',.35); c[m]=sc[m]; h=np.where(m,sh,h); ro=np.where(m,.55,ro)
    for n,q in {'leaf':leafpaint(T,'6a7a34','3a2a1e','a8b070','a83a30',6,3.,5),'rose':petalpaint(T,'ffb870','ff4a4a','c01838','8a0c28',10,3.,6,.35)}.items(): m=T.is_(n); c[m]=q[0][m]; h=np.where(m,q[1],h); ro=np.where(m,q[2],ro); em=np.where(m,np.maximum(q[3],.20 if n=='rose' else 0),em); tr=np.where(m,q[4],tr)
    m=T.is_('hip'); c[m]=lay(np.broadcast_to(hx('e8301c'),c.shape).copy(),'1a0404',ss(.22,.14,s))[m]; em=np.where(m,.26*ss(.14,.22,s),em); ro=np.where(m,.1,ro); return c,h,ro,em,tr
run(b,paint,[((4.0,3.8,2.2),(0,-.1,1.1),40),((1.5,3.9,1.9),(0,1.0,1.55),34),((-3.8,-3.6,2.4),(0,-.3,1.1),42)],size=2048,ao=.35,light=dict(sky=(.18,.16,.17),sky_e=1.6))
