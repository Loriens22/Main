"""The machines that take SOLSTICE in. Things that work along the axle: x right, y up (the ship's), z aft, which is outwards.
GOUT still carriage in the throat · GINN the cage that turns with the ship · CUPP CFOR CGRI CJAW capture arm (each piece runs along +x from its joint, joints turn about z) · SUPP SFOR SHED washing arm · YARM YFRK gondola of the Long Descent (z up, x to the side, origin on the ship's side pivot) · DRAI DTIE DLEG its railway · BUOY light of the approach
dock.py [shot N] -> raw/hel_dock.glb"""
from hk import *
reset(); rng=np.random.default_rng(15); OUT=[]
W='MEGA_dcdedd_.42_.08_w'; W2='MEGA_c3c9cc_.5_.15_w'; H2='MEGA_8d959a_.55_.4_h'; D='MEGA_2b3034_.6_.5_d'; D2='MEGA_454c52_.55_.5_d'
Y='MEGA_d99a2b_.48_.1_m'; Y2='MEGA_c9ccc6_.46_.1_m'; G='MEGA_4a5258_.5_.45_m'; O='MEGA_c4551f_.5_.1_m'
S='PLAIN_c9ced1_.22_.9'; S2='PLAIN_7d858b_.36_.75'; K='PLAIN_17191b_.75_.1'; RUB='PLAIN_1d1c1b_.92_0'; CYA='EMIT_9fe2ff_6'; WHT='EMIT_eaf4ff_9'; RED='EMIT_ff3a22_8'; AMB='EMIT_ffb050_6'; GRN='EMIT_7dffb0_5'
def done(b): o=b.build(); OUT.append(o); return o
def hexo(w,h,flat=.30,vert=.085): return np.array([(w/2,-h*vert),(w/2,h*vert),(w*flat,h/2),(-w*flat,h/2),(-w/2,h*vert),(-w/2,-h*vert),(-w*flat,-h/2),(w*flat,-h/2)],float)
def ngon(r,n,a0=0): t=np.arange(n)*2*pi/n+a0; return np.column_stack([np.cos(t),np.sin(t)])*r
def fr(u,up=(0,0,1)): u=nrm(np.asarray(u,float)); v=nrm(np.cross(up,u)); return np.stack([u,v,np.cross(u,v)],1)
def girder(b,p,q,w,h,m,up=(0,0,1),n=None,web=S2,plate=None,bev=.12):
    """box girder with ties: four chords, a lattice on all sides, plates let into it"""
    p,q=np.asarray(p,float),np.asarray(q,float); L=np.linalg.norm(q-p); R=fr(q-p,up); c=min(w,h)*.17; M_=lambda x,y,z:p+R@A(x,y,z)
    b.boxes([M_(L/2,sy*(w/2-c/2),sz*(h/2-c/2)) for sy in(1,-1) for sz in(1,-1)],[(L,c,c)]*4,m,R=[R]*4,bev=min(bev,c*.25)); n=n or max(2,int(L/max(w,h))); X=np.linspace(0,L,n+1)
    for sy in(1,-1): b.rods([M_(X[i],sy*(w/2-c/2),(h/2-c/2)*(1 if i%2 else -1)) for i in range(n)],[M_(X[i+1],sy*(w/2-c/2),(h/2-c/2)*(-1 if i%2 else 1)) for i in range(n)],c*.32,web,6)
    for sz in(1,-1): b.rods([M_(X[i],(w/2-c/2)*(1 if i%2 else -1),sz*(h/2-c/2)) for i in range(n)],[M_(X[i+1],(w/2-c/2)*(-1 if i%2 else 1),sz*(h/2-c/2)) for i in range(n)],c*.32,web,6)
    b.boxes([M_(x,0,sz*(h/2-c/2)) for x in X for sz in(1,-1)],[(c*.8,w-c,c*.7)],m,R=[R]*(2*len(X))); b.boxes([M_(x,sy*(w/2-c/2),0) for x in X for sy in(1,-1)],[(c*.8,c*.7,h-c)],m,R=[R]*(2*len(X)))
    if plate: b.boxes([M_((X[i]+X[i+1])/2,0,0) for i in range(n) if i%3!=1],[((X[1]-X[0])*.86,w*.56,h*.5)],plate,R=[R]*sum(1 for i in range(n) if i%3!=1),bev=.1)
def piston(b,p,q,r,k=.55): p,q=A(*p),A(*q); m=p+(q-p)*k; b.rod(p,m,r,G,14,cap=True); b.rod(m,q,r*.55,S,12,cap=True); b.rod(m-(m-p)*.03,m,r*1.18,S2,14,cap=True); [b.rod(e-A(0,0,r*1.7),e+A(0,0,r*1.7),r*.7,S2,12,cap=True) for e in(p,q)]
def chain(b,P,w,h): # cable chain: links along a path
    P=np.asarray(P,float); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); n=int(L[-1]/(h*.9)); t=(np.arange(n)+.5)*L[-1]/n; i=np.clip(np.searchsorted(L,t)-1,0,len(P)-2); d=nrm(P[i+1]-P[i]); c=P[i]+d*(t-L[i])[:,None]; R=[np.stack([u,np.cross(A(0,0,1),u),A(0,0,1)],1) for u in d]; b.boxes(c,[(h*.72,h,w)],K,R=R,bev=h*.12)
def joint(b,c,r,h,m=Y,ax=(0,0,1)): # bearing with cap, bolts, ring of dirt
    c=A(*c); a=nrm(A(*ax)); b.rod(c-a*h/2,c+a*h/2,r,m,28,cap=True); [b.rod(c+a*s*h/2,c+a*s*(h/2+.12*r),r*.78,G,24,cap=True) for s in(1,-1)]; [b.rod(c+a*s*(h/2+.10*r),c+a*s*(h/2+.24*r),r*.34,S,16,cap=True) for s in(1,-1)]; u=nrm(np.cross(a,A(1,0,0) if abs(a[0])<.9 else A(0,1,0))); v=np.cross(a,u); t=np.arange(10)*pi/5; P=c+(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v)*r*.6
    for s in(1,-1): b.rods(P+a*s*h/2,P+a*s*(h/2+.17*r),r*.06,S,6)
    b.rod(c-a*h*.1,c+a*h*.1,r*1.05,S2,28)
# ------------------------------------------------ the still carriage
b=Big('GOUT',1)
for z in(-37.5,46.5):
    # the great bearing: two races, rollers between them, bolts; saddles above and below only, for the washing arms come in from the sides
    b.lathe([(55,-3.2),(58.6,-3.2),(60.4,-2.4),(60.4,2.4),(58.6,3.2),(55,3.2),(55,2.2),(56.2,2),(56.2,-2),(55,-2.2),(55,-3.2)],W2,96,(0,0,z),mats=[G,Y2,Y2,Y2,G,G,D,D,D,G]); a=np.arange(72)*pi/36; b.rods(np.column_stack([np.cos(a)*55.6,np.sin(a)*55.6,np.full(72,z-1.5)]),np.column_stack([np.cos(a)*55.6,np.sin(a)*55.6,np.full(72,z+1.5)]),.62,S,6); a=np.arange(72)*pi/36
    for s_ in(1,-1): b.rods(np.column_stack([np.cos(a)*57.6,np.sin(a)*57.6,np.full(72,z+s_*3.1)]),np.column_stack([np.cos(a)*57.6,np.sin(a)*57.6,np.full(72,z+s_*3.6)]),.3,S,5)
    a=np.radians([28,35.,150-4,157-4+.5]); 
    for sy in(1,-1):
        for t in np.radians([53,62,71,109,118,127]): e_=A(math.cos(t),sy*math.sin(t),0); b.boxes([e_*59.6+A(0,0,z)],[(5.,7.4,9.)],W,R=[Rz(math.atan2(e_[1],e_[0]))],bev=.7)
        b.boxes([(sx*37,sy*52.6,z) for sx in(1,-1)],[(13,8,13)],Y,bev=.8); b.boxes([(sx*37,sy*57.2,z) for sx in(1,-1)],[(10,2,12)],G,bev=.3); [b.rod(A(sx*37+dx-.8,sy*59.3,z+dz),A(sx*37+dx+.8,sy*59.3,z+dz),1.4,S2,20,cap=True) or b.box((sx*37+dx*1.38,sy*58.6,z+dz),(.6,2.6,2.2),G,bev=.1) for sx in(1,-1) for dx in(-3,3) for dz in(-4.2,4.2)]
        b.boxes([(sx*37+sx*4.6,sy*52.6,z+dz) for sx in(1,-1) for dz in(-7.6,7.6)],[(2.6,2.6,2.6)],O,bev=.3); b.boxes([(sx*37+dx,sy*48.4,z+dz) for sx in(1,-1) for dx in(-3.6,0,3.6) for dz in(-6.6,6.6)],[(1.5,.5,.5)],AMB)
for sy in(1,-1): # the two bridges that keep the rings apart
    for sx in(1,-1): girder(b,(sx*37,sy*57.,-31),(sx*37,sy*57.,40),3.6,3.2,W,up=(0,1,0),plate=G,n=14)
    for q in(-31,-7,17,40): girder(b,(-35.5,sy*58.4,q),(35.5,sy*58.4,q),2.2,1.8,W2,up=(0,0,1),n=16)
    for q in(-31,-7,17): b.rod((-35,sy*58.4,q),(35,sy*58.4,q+23.5),.4,S2,6); b.rod((35,sy*58.4,q),(-35,sy*58.4,q+23.5),.4,S2,6)
    chain(b,[(30,sy*57.6,-28),(30,sy*57.6,36)],1.6,.8)
done(b)
# ------------------------------------------------ the cage that turns
b=Big('GINN',2)
for z in(-37.5,46.5):
    b.lathe([(48.6,-4.4),(53.6,-4.4),(54.6,-3.4),(54.6,3.4),(53.6,4.4),(48.6,4.4),(47.8,3.4),(47.8,-3.4),(48.6,-4.4)],Y2,96,(0,0,z),mats=[W,W,G,W,W,Y2,D,Y2]); a=np.arange(48)*pi/24; b.boxes(np.column_stack([np.cos(a)*47.7,np.sin(a)*47.7,np.full(48,z)]),[(.5,3.2,.7)],CYA,R=[Rz(t) for t in a]); a=np.arange(24)*pi/12+.05; b.boxes(np.column_stack([np.cos(a)*51,np.sin(a)*51,np.full(24,z-4.7)]),[(3.6,6.5,.9)],G,R=[Rz(t) for t in a],bev=.2); b.boxes(np.column_stack([np.cos(a)*51,np.sin(a)*51,np.full(24,z+4.7)]),[(3.6,6.5,.9)],G,R=[Rz(t) for t in a],bev=.2)
for i in range(8):
    t=(i+.5)*pi/4; e=A(math.cos(t),math.sin(t),0); girder(b,e*51+A(0,0,-33.2),e*51+A(0,0,42.2),2.6,3.4,W2,up=e,plate=None); f=A(-e[1],e[0],0); [b.rod(e*51+A(0,0,z0+dz),e*51.2*math.cos(.17)+f*51.2*sg*math.sin(.17)+A(0,0,z0),.42,S2,8) for z0,dz in((-34,9),(43,-9)) for sg in(1,-1)]; b.boxes([e*48.9+A(0,0,q) for q in(-24,-8,8,24)],[(.3,.6,3.)],CYA,R=[Rz(t)]*4)
for sx in(1,-1):
    for z in(-37.5,46.5): # the consoles of the arms
        b.box((sx*49.6,0,z),(5.4,13,10),Y,bev=.8); b.box((sx*52.4,0,z),(3,17,12),G,bev=.6); [b.box((sx*46.2,0,z+dz),(3.6,4.4,1.3),Y,bev=.3) for dz in(-2.9,2.9)]; b.boxes([(sx*46.8,y,z+4.9) for y in(-4.6,4.6)],[(1.2,1.2,.6)],AMB); b.box((sx*49,8.6,z),(3.4,4.2,5),O,bev=.4); chain(b,[(sx*49,-7,z),(sx*47.4,-10,z),(sx*45.4,-9,z),(sx*45.6,-3,z)],1.5,.7)
done(b)
# ------------------------------------------------ capture arm
b=Big('CUPP',3); joint(b,(0,0,0),1.7,4.3); girder(b,(1.5,0,0),(20.4,0,0),2.7,3.1,Y,plate=G,n=6); joint(b,(22,0,0),1.45,4.0); piston(b,(3,-2.1,0),(14.5,-1.9,0),.46); chain(b,[(1,2.2,1.2),(6,2.3,1.2),(12,2.3,1.2),(18,2.2,1.2),(21,1.9,1.2)],.9,.45); b.box((11,2.0,-.8),(4,1.1,1.4),O,bev=.15); b.boxes([(20.2,0,1.75)],[(1.1,1.1,.25)],AMB); done(b)
b=Big('CFOR',4); [b.box((1.6,0,dz),(5.2,2.6,.7),Y,bev=.2) for dz in(-2.45,2.45)]; girder(b,(2.4,0,0),(17.2,0,0),2.1,2.3,Y,plate=G,n=6); joint(b,(19,0,0),1.1,2.9); piston(b,(3,1.7,0),(12,1.5,0),.34); chain(b,[(2,-1.7,.9),(8,-1.7,.9),(17,-1.5,.9)],.8,.4); done(b)
b=Big('CGRI',5); b.box((1.0,0,0),(2.2,2.2,1.9),G,bev=.25); b.rod((1.6,0,0),(2.6,0,0),1.5,S2,24,cap=True); b.box((3.0,0,0),(1.,5.4,4.6),Y,bev=.3); b.box((3.62,0,0),(.45,4.6,3.8),RUB,bev=.18); [b.box((3.72,sy*1.5,sz*1.2),(.42,1.1,.9),S,bev=.1) for sy in(1,-1) for sz in(1,-1)]; [joint(b,(2.9,sy*2.9,0),.42,4.8,Y2) for sy in(1,-1)]; b.boxes([(3.5,0,sz*2.5) for sz in(1,-1)],[(.3,1.2,.3)],WHT); done(b)
b=Big('CJAW',6); b.box((.8,.35,0),(1.9,.7,4.0),Y,bev=.16); b.box((1.9,-.05,0),(.7,1.2,3.6),G,bev=.14); b.box((1.95,-.72,0),(.6,.34,3.2),RUB,bev=.1); done(b)
# ------------------------------------------------ washing arm
b=Big('SUPP',7) # housing on its swivel; the boom slides out along +x, the joint turns about z
b.boxes([(-8.4,0,0)],[(19.2,2.1,2.1)],W,bev=.18); b.boxes([(x,0,0) for x in(-17.8,-12,-6,0.9)],[(.7,2.7,2.7)],G,bev=.12); joint(b,(0,0,0),.95,3.3,Y2); b.boxes([(0,0,sz*1.5) for sz in(1,-1)],[(2.6,2.4,.5)],Y,bev=.1); b.box((-14.6,1.35,0),(4.6,.8,1.5),O,bev=.12); b.box((-9.4,1.3,0),(3.4,.6,1.2),G,bev=.1); chain(b,[(-17,-1.4,.6),(-9,-1.5,.6),(-1,-1.4,.6)],.6,.45); [b.rod((-17,.5-.4*i,-1.35),(.6,.5-.4*i,-1.35),.13,['PLAIN_2f6f8a_.4_0','PLAIN_c5763a_.4_0','PLAIN_3b3f43_.6_0'][i],6) for i in range(3)]; b.boxes([(x,0,1.09) for x in(-15,-9.2,-3)],[(2.2,.5,.06)],CYA); done(b)
for n_,i_,w_,m_ in(('SFOA',8,1.72,Y2),('SFOB',21,1.36,W),('SFOC',22,1.02,S)): # each length from -16 to 1
    b=Big(n_,i_); b.box((-7.5,0,0),(17,w_,w_),m_,bev=.07); b.box((.7,0,0),(.6,w_+.3,w_+.3),G if n_!='SFOC' else O,bev=.08); b.boxes([(-7.5,sy*(w_/2+.015),0) for sy in(1,-1)],[(16.4,.05,w_*.34)],K); b.boxes([(-7.5,0,sz*(w_/2+.015)) for sz in(1,-1)],[(16.4,w_*.2,.05)],K)
    if n_=='SFOC': b.rod((.2,0,-.8),(.2,0,.8),.52,Y2,18,cap=True)
    done(b)
b=Big('SHED',9); b.box((.8,0,0),(1.5,1.2,1.3),G,bev=.15); b.box((1.8,0,0),(.8,1.5,9.0),W,bev=.18); b.box((2.05,.95,0),(.5,.3,8.4),G,bev=.08); zz=np.linspace(-4,4,11); b.rods([(2.1,0,z) for z in zz],[(2.75,0,z) for z in zz],.16,S,8); b.rods([(2.6,0,z) for z in zz],[(2.95,0,z) for z in zz],.10,O,8); b.boxes([(2.3,.95,z) for z in np.linspace(-3.6,3.6,5)],[(.12,.2,1.2)],CYA); b.rod((1.9,-.95,-4.3),(1.9,-.95,4.3),.34,'PLAIN_3f8fb0_.9_0',14,cap=True); b.box((1.4,.0,5.0),(1.2,1.,1.),O,bev=.12); done(b)
# ------------------------------------------------ the gondola: z up, the arm hangs down to the rail
b=Big('YARM',10); joint(b,(0,0,0),5.6,3.2,W,(1,0,0)); b.lathe([(4.6,1.75),(5.2,1.95),(3.4,2.1),(3.2,2.6),(0,2.6)],W,40,R=Ry(pi/2),mats=[Y,G,Y,G])
for sy in(1,-1): girder(b,(0,sy*3.4,-3.4),(0,sy*13.,-43.4),2.4,3.2,W,up=(1,0,0),plate=G,n=12)
for i,z in enumerate((-12,-21,-30)): y=3.4+9.6*(-z-3.4)/40; girder(b,(0,-y,z),(0,y,z),1.8,1.8,W2,up=(1,0,0),n=4+i*2); b.rod((0,-y,z),(0,y+2.1,z-9),.42,S2,8); b.rod((0,y,z),(0,-y-2.1,z-9),.42,S2,8)
b.box((0,0,-44.6),(4.2,34,3.2),Y,bev=.5); b.box((0,0,-42.6),(3.,20,1.4),G,bev=.25); b.boxes([(sx*2.15,y,-44.6) for sx in(1,-1) for y in np.linspace(-14,14,8)],[(.14,1.6,1.1)],K); b.boxes([(sx*2.2,sy*16.4,-44.2) for sx in(1,-1) for sy in(1,-1)],[(.3,1.2,.8)],WHT); b.boxes([(sx*2.2,sy*16.4,-45.3) for sx in(1,-1) for sy in(1,-1)],[(.3,1.2,.5)],RED)
for y in(-14,-10.6,-3.4,0,3.4,10.6,14): b.rod((-1.1,y,-46.9),(1.1,y,-46.9),1.1,S2,20,cap=True); [b.box((s_*1.5,y,-46.4),(.35,1.5,2.4),G,bev=.08) for s_ in(1,-1)]
[b.rod((s_*1.75,y,-49.4),(s_*1.05,y,-49.4),.7,S2,14,cap=True) or b.box((s_*1.95,y,-47.9),(.3,1.1,3.6),G,bev=.08) for s_ in(1,-1) for y in(-12.2,-2,2,12.2)]
b.box((0,0,-40.),(3.4,7.5,4.),O,bev=.5); piston(b,(0,3,-38.4),(0,7.,-22),.6); piston(b,(0,-3,-38.4),(0,-7.,-22),.6); done(b)
b=Big('YFRK',11) # x: from the arm (0) towards the ship (-)
b.rod((-1.5,0,0),(-2.3,0,0),3.9,G,32,cap=True); b.box((-2.45,0,0),(1.5,12.4,5.6),Y,bev=.3); b.box((-2.5,0,3.3),(1.2,5,1.4),O,bev=.2); b.boxes([(-3.24,dy,dz) for dy in(-3.2,0,3.2) for dz in(-2.,2.)],[(.12,1.3,.5)],AMB)
for sy in(1,-1): joint(b,(-2.6,sy*5,0),.95,6.6,Y2)
done(b)
b=Big('YJAW',15) # hinge at the origin, about z; the jaw runs along +x, its pad looks to +y when it has swung in
b.boxes([(5.2,0,dz) for dz in(-2.,2.)],[(10.6,1.5,1.5)],Y,bev=.25); [b.rod((1.2+i*2.2,0,-1.6),(3.4+i*2.2,0,1.6),.2,S2,8) or b.rod((1.2+i*2.2,0,1.6),(3.4+i*2.2,0,-1.6),.2,S2,8) for i in range(4)]; b.rod((0,0,-2.9),(0,0,2.9),.72,S2,18,cap=True); b.box((11.3,.05,0),(2.2,1.7,5.4),W2,bev=.25); piston(b,(1.6,.55,0),(9.6,.62,0),.3); b.boxes([(11.3,-.9,dz) for dz in(-1.6,1.6)],[(1.2,.1,.4)],GRN)
done(b)
b=Big('YPAD',20) # the cushion at the end of a jaw: ball joint at the origin, face towards +x at .95
b.rod((-.5,0,0),(.2,0,0),.8,S2,18,cap=True); b.box((.42,0,0),(.5,4.4,5.2),Y,bev=.14); b.box((.8,0,0),(.32,4.,4.8),RUB,bev=.1); b.boxes([(.6,sy*2.3,sz*1.7) for sy in(1,-1) for sz in(1,-1)],[(.9,.36,.8)],S,bev=.08); done(b)
# ------------------------------------------------ its railway
b=Big('DRAI',12); L=60.; b.ext([(-1.3,0),(1.3,0),(1.3,-.9),(.55,-1.2),(.55,-2.5),(1.5,-2.9),(1.5,-4.6),(-1.5,-4.6),(-1.5,-2.9),(-.55,-2.5),(-.55,-1.2),(-1.3,-.9),(-1.3,0)],-L/2,L/2,W2,mats=[S2,S2,G,W2,W,W,W2,W,W,W2,G,S2])
for sg in(1,-1): girder(b,(-L/2,sg*2.2,-8.),(L/2,sg*2.2,-8.),1.1,1.1,W2,n=12); b.rods([(x,sg*1.2,-4.6) for x in np.linspace(-L/2,L/2,13)[:-1]],[(x+2.5,sg*2.2,-7.5) for x in np.linspace(-L/2,L/2,13)[:-1]],.24,S2,6); b.boxes([(x,sg*1.42,-2.0) for x in np.linspace(-L/2+3,L/2-3,10)],[(1.6,.2,.5)],CYA)
b.boxes([(x,0,-8) for x in np.linspace(-L/2+2.5,L/2-2.5,12)],[(.5,4.6,.5)],W2); b.rods([(-L/2,y,-7.4) for y in(-.9,-.3,.4,1.)],[(L/2,y,-7.4) for y in(-.9,-.3,.4,1.)],[.2,.28,.16,.24],S2,6); b.boxes([(-L/2+.4,0,-2.4)],[(1.2,3.8,5.2)],G,bev=.2); done(b)
b=Big('DRA1',23); b.boxes([(0,0,-.45),(0,0,-1.75),(0,0,-3.75)],[(L,2.6,.9),(L,1.1,1.8),(L,3.,1.7)],W2); b.boxes([(0,sg*2.2,-8.) for sg in(1,-1)],[(L,.9,.9)],W2); b.boxes([(0,sg*1.42,-2.0) for sg in(1,-1)],[(L*.27,.2,.3)],CYA); done(b)
b=Big('DTIE',13); girder(b,(0,-39.5,-7.5),(0,39.5,-7.5),4,5,W,plate=None,n=16); [girder(b,(0,sg*39.5,-7.5),(28,0,-9),1.6,1.8,W2,n=10) for sg in(1,-1)]; b.boxes([(0,y,-4.6) for y in(-20,0,20)],[(3,2.2,1.2)],G,bev=.2); b.boxes([(0,y,-3.8) for y in(-20,0,20)],[(1.2,1.2,.4)],AMB); done(b)
b=Big('DLEG',14); P=ngon(4.2,3,pi/6); m_=5
for i in range(m_):
    z0,z1=-50*i/m_,-50*(i+1)/m_
    for k in range(3): j=(k+1)%3; b.rod((*P[k],z0),(*P[k],z1),.62,W2,8); b.rod((*P[k],z0),(*P[j],z1),.24,S2,5); b.rod((*P[j],z0),(*P[k],z1),.24,S2,5); b.rod((*P[k],z0),(*P[j],z0),.30,W2,6)
b.rod((0,0,0),(0,0,-50),.34,G,6); done(b)
b=Big('DLE1',24); [b.rod((*p,0),(*p,-50),.7,W2,3) for p in ngon(4.2,3,pi/6)]; [b.rod((*P[k],-25*i),(*P[(k+1)%3],-25*(i+1)),.3,S2,3) for i in range(2) for k in range(3)]; done(b)
# ------------------------------------------------ inside the turning drum. DISL and DBRG lie like the rails (y along the way, z up, top of the rail at 0); DRCV like the port (z outwards, the gate towards +x)
def railbit(b,x,y0,y1): b.sweep([(-1.3,0),(1.3,0),(1.3,-.9),(.55,-1.2),(.55,-2.5),(1.5,-2.9),(1.5,-4.6),(-1.5,-4.6),(-1.5,-2.9),(-.55,-2.5),(-.55,-1.2),(-1.3,-.9),(-1.3,0)],np.array([[x,y0,0],[x,y1,0.]]),np.tile(A(1,0,0),(2,1)),np.tile(A(0,0,1),(2,1)),W2,mats=[S2,S2,G,W2,W,W,W2,W,W,W2,G,S2],flip=True); b.boxes([(x+s_*1.42,y,-2) for y in np.arange(y0+2,y1-1,4.) for s_ in(1,-1)],[(.2,1.6,.5)],CYA)
b=Big('DISL',17) # the rail inside the drum: carried from the closed end, on legs that stay outside the ship and inside the hoops of the cage
for sx in(1,-1):
    x=sx*39.5; railbit(b,x,-20,21); b.box((x,-20.4,-1.6),(3.8,1.2,5.4),Y,bev=.3); b.boxes([(x,20.6,-2.6)],[(3.4,1.4,4.2)],Y,bev=.2)
    for y in(-13,13):
        b.box((x+sx*2.6,y,-3.),(3.4,3.,3.2),Y,bev=.3); b.box((sx*44.,y,56.),(2.,2.9,121.),W,bev=.3); b.boxes([(sx*44.,y,q) for q in np.arange(2,114,8.)],[(2.2,3.1,.8)],G); b.boxes([(sx*42.95,y,q) for q in np.arange(6,114,8.)],[(.12,.7,2.6)],CYA); girder(b,(sx*44.,y,115.),(sx*76,y*1.7,247.),3.6,3.6,W,up=(0,1,0),plate=G,n=14); b.box((sx*76.5,y*1.7,248.4),(9,9,2.4),G,bev=.4)
    for q in(20,60,100): b.box((sx*44.,0,q),(1.8,23.4,2.2),W2,bev=.25); b.rod((sx*44.,-11.6,q+1),(sx*44.,11.6,q+38.8 if q<100 else q+14),.36,S2,8); b.rod((sx*44.,11.6,q+1),(sx*44.,-11.6,q+38.8 if q<100 else q+14),.36,S2,8)
    girder(b,(sx*58,-17,172.),(sx*58,17,172.),2.4,2.4,W2,n=8)
done(b)
b=Big('DBRG',18); railbit(b,0,-38.4,-.4); [b.box((s_*1.9,-1.2,-2.4),(.7,5,5),Y,bev=.15) for s_ in(1,-1)]; b.rod((-2.6,0,-2.4),(2.6,0,-2.4),1.0,S,18,cap=True); b.box((0,-37.6,-2.4),(3.7,1.2,4.6),Y,bev=.2); [b.rod((s_*2.5,-3,-5.4),(s_*2.5,-19,-5.4),.34,S2,10) for s_ in(1,-1)]; b.boxes([(0,y,-5.2) for y in np.arange(-36,-2,5.)],[(3.4,.8,1.)],G,bev=.1); done(b)
b=Big('DRCV',19)
for t in(60,90,120,180,240,270,300):
    e=A(math.cos(math.radians(t)),math.sin(math.radians(t)),0); girder(b,e*58.2+A(0,0,4010),e*58.2+A(0,0,4298),2.6,3.4,W,up=e,n=60); R=Rz(math.radians(t)); b.boxes([e*56.2+A(0,0,z) for z in range(4014,4298,8)],[(.5,1.4,2.2)],G,R=[R]*36)
    for z in(4016,4110,4204,4290): f=A(-e[1],e[0],0); b.rod(e*59.5+A(0,0,z),e*149,.0+.9,W2,10) if False else b.rod(e*59.5+A(0,0,z),e*149+A(0,0,z),.95,W2,10); b.rod(e*59.5+A(0,0,z),e*146+f*24+A(0,0,z),.5,S2,8); b.rod(e*59.5+A(0,0,z),e*146-f*24+A(0,0,z),.5,S2,8)
    b.boxes([e*55.9+A(0,0,z) for z in range(4020,4298,24)],[(.3,.8,.8)],WHT,R=[R]*12)
done(b)
# ------------------------------------------------ light of the approach
b=Big('BUOY',16); b.lathe([(0,3.4),(1.2,3.2),(1.7,2.2),(1.7,-1.8),(1.1,-2.6),(0,-2.6)],Y2,20,mats=[WHT,Y,W,G,G]); [b.box((x,0,.2),(7.2,.14,2.6),'SOLA_1b3a78') for x in(-5.6,5.6)]; b.rod((-2,0,.2),(2,0,.2),.16,S,8); [b.rod((0,0,-2.6),(math.cos(t)*1.8,math.sin(t)*1.8,-4.6),.08,S2,6) for t in(0,2.1,4.2)]; b.rod((0,1.6,0),(0,3.8,0),.07,S,6); b.box((0,3.9,0),(.4,.4,.4),RED); done(b)
print(len(OUT),'parts')
if arg('shot'):
    n=int(sys.argv[sys.argv.index('shot')+1]); N={o.name:o for o in OUT}; hide=lambda *k:[setattr(o,'hide_render',o.name not in k) for o in OUT]
    def pl(o,p,r=0,ax='Z',par=None): q=o.copy(); bpy.context.scene.collection.objects.link(q); q.hide_render=False; q.matrix_world=(par or M.Identity(4))@M.Translation(p)@M.Rotation(r,4,ax); return q
    if n==0:
        hide('GOUT','GINN')
        for sx in(1,-1):
            for z in(-37.5,46.5):
                a0=0 if sx<0 else pi; s_=-1 if sx<0 else 1; tx=32.; L1,L2=22,19; ca=(L1*L1+tx*tx-L2*L2)/(2*L1*tx); a=math.acos(ca); e=A(sx*46,0); d1=(pi if sx>0 else 0)-(a if sx>0 else -a); u=A(math.cos(d1),math.sin(d1)); el=e+u*L1; w=A(sx*14,0); d2=math.atan2(*(w-el)[::-1]); pl(N['CUPP'],(*e,z),d1); pl(N['CFOR'],(*el,z),d2); pl(N['CGRI'],(*w,z),pi if sx>0 else 0)
        v=((60,34,190),(0,0,0),30)
    elif n==1: hide(); pl(N['SUPP'],(0,0,0)); pl(N['SFOA'],(8,0,0)); pl(N['SFOB'],(16,0,0)); pl(N['SFOC'],(24,0,0)); pl(N['SHED'],(24.4,0,0)); pl(N['CUPP'],(0,12,0)); pl(N['CFOR'],(22,12,0),-.8); pl(N['CGRI'],(22+19*math.cos(.8),12-19*math.sin(.8),0),0); v=((26,-26,46),(6,2,0),30)
    else: hide(); pl(N['YARM'],(0,0,48.)); pl(N['YFRK'],(0,0,48.)); [pl(N['DRAI'],(0,y,0),pi/2) for y in(-60,0,60)]; v=((-70,-62,38),(0,0,22),30)
    kit.light((0,0,120),2e6,(1,1,1),30,'POINT'); render(f'{os.environ["SCR"]}/hdock_{n}.jpg',*v,(1200,760),14,sun=(-.45,-.35,.62),sun_e=5,sky_e=.45,sky=(.55,.65,.75))
else: bake_ao(OUT,16,6); export('hel_dock',OUT)
