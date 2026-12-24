"""What stands in the Long Grass and on the Allotments. fields1.py [NAME] [look]"""
from bigkit import *
for k in TILE: TILE[k]*=2.6
W1='drowned@s2'; W2='planks#c9b48c@s2'; WD='barnwood@s3'; IR='rustmetal@s2'; DK='darkmetal@s2'; CR='canvas#e6dabd@s2'; RD='canvas#c2402f@s2'; BR='brass@s2'; TC='PLAIN_a5543a_.85_0'; GN='paint#4f6b4a@s3'; ZN='steel#9aa6a6@s3'; BK='concrete#a4604a@s3'; ST='drygrass@s1'
def cloth(p,f,nu,nv,m,th=.12,flip=False,**k): p.grid(f,nu,nv,m,flip=flip,**k); p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]-th))(f(u,v)),nu,nv,m,flip=not flip,**k)
def bolt(p,c,r,ax='y',m=DK): p.cyl(c,r,r*.9,m,8,ax,bev=r*.12)
# ================================================================ the Long Grass
L('deckchair'); p=P('CHAIR') # sixty metres to the top bar. Somebody has only just got up
HW=17.
for sx in(-1,1): beam(p,(sx*HW,30,.8),(sx*HW,-25,57),2.0,3.4,W1,int(sx)+3,22); beam(p,(sx*(HW-2.9),-27,.8),(sx*(HW-2.9),24,27),2.0,3.4,W1,int(sx)+7,20); beam(p,(sx*(HW+2.7),-13.5,45),(sx*(HW+2.7),-33,1.0),1.7,2.8,W1,int(sx)+11,16); [bolt(p,(sx*(HW+k),y,z),1.0,'x') for k,y,z in((-1.3,.6,15.0),(1.4,-13.5,45.0))]
for y,z,w in((30,.9,HW),(-25,57.,HW),(-10.5,42.,HW),(24,27,HW-2.9),(-27,.9,HW-2.9),(-33,1.0,HW+2.7),(12,18.7,HW)): p.tube([(-w-1.2,y,z),(0,y,z-.15),(w+1.2,y,z)],1.05,W1,10)
[p.box((sx*(HW-2.9),-19-3.1*i,4.4-.0*i),(2.2,.8,1.7),W1,.1,1,rot=(.48,0,0)) for sx in(-1,1) for i in range(3)] # notches
def sag(u,v): # from the top bar down to the front bar, with a seat pressed into it
    y=-25+49.5*v; z=57-30*v; d=15.5*math.sin(pi*v)**.9*(1-.30*(2*u-1)**2); dent=5.5*math.exp(-((v-.60)/.17)**2-((u-.5)/.27)**2); return(28.0*(u-.5)*(1+.03*math.sin(v*9)),y-.36*d,z-d-dent+.35*math.sin(u*21+v*4)*math.sin(pi*v))
N_=11
for i in range(N_):
    m=RD if i%2 else CR; a,b=i/N_,(i+1)/N_
    hole=lambda u,v:False
    if 6<=i<=8: # a tear by the knee, its edges hanging
        cut=(.70,.80,.74)[i-6]; end=(.77,.93,.82)[i-6]; cloth(p,lambda u,v:sag(a+(b-a)*u,v*cut),6,30,m); cloth(p,lambda u,v:sag(a+(b-a)*u,end+(1-end)*v),6,8,m); cloth(p,lambda u,v:(lambda q:(q[0]+.6*math.sin(v*4+i),q[1]+1.1*v*math.sin(i),q[2]-(4.5+2.5*math.sin(i*2.3))*v*(1-.35*abs(2*u-1))))(sag(a+(b-a)*u,cut)),6,7,m)
    else: cloth(p,lambda u,v:sag(a+(b-a)*u,v),6,40,m)
for y,z in((-25,57.),(24.4,27)): p.lathe([(1.35,-14.2),(1.35,14.2)],CR,14,'x',c=(0,y,z),cap=False)
q=P('HAT',(27,20,0)); prof=[(0,9.6),(4.2,9.3),(6.6,7.6),(7.2,3.6),(7.4,2.0)]; q.lathe(prof,'wicker@s2',40,rot=(.10,.06,0)); q.grid(lambda u,v:((7.3+9.8*v)*math.cos(u*2*pi),(7.3+9.8*v)*math.sin(u*2*pi),2.1-1.0*v+1.1*v*v*math.sin(u*2*pi*3+1)+.6*v*math.sin(u*2*pi*7)),64,8,'wicker@s2',closed_u=True); q.lathe([(7.32,2.0),(7.5,2.2),(7.45,4.0),(7.25,4.2)],'cloth#3a5a8a@s1',40,cap=False)
q=P('GLASS',(-28,12,0)); q.lathe([(3.1,0),(3.5,.3),(4.3,14.0),(4.1,14.0),(3.3,.9),(0,.8)],'GLASS_clear',30,cap=False); q2=P('LEMON',(-28,12,0)); q2.lathe([(0,.9),(3.3,1.0),(3.85,8.6),(0,8.7)],'GLASS_clear',26,cap=False); q2.tube([(1.2,.5,1.6),(-1.5,-1.0,11),(-3.4,-2.0,17.5),(-6.4,-2.6,19.2)],.34,RD,9,smoothn=6); q2.lathe([(0,-.25),(2.6,-.25),(2.6,.25),(0,.25)],'PLAIN_e8c832_.4_0',24,'y',c=(-1.0,1.2,8.2),rot=(.4,.3,0)); [q2.ball if False else q2.lathe([(0,-r),(r*.7,-r*.7),(r,0),(r*.7,r*.7),(0,r)],'EMIT_ffe9a0_3',10,c=c,cap=False) for c,r in(((.8,-1.2,3.6),.42),((-1.3,.4,5.6),.30),((1.6,1.0,6.8),.35),((-.4,1.8,2.6),.25))]
q=P('PAPER',(-26,-16,0)); q.grid(lambda u,v:((u-.5)*22,(v-.5)*15,1.6+1.6*abs(math.sin(u*3.1+.3))+.6*math.sin(v*5+u*3)+.5*math.sin(u*9)),30,18,'newsprint@s2',tile=12); q.grid(lambda u,v:((u-.5)*21-2,(v-.5)*14.6+1,.5+.7*abs(math.sin(u*3.1+.1))+.3*math.sin(v*4)),24,14,'newsprint@s3',flip=True,tile=12)
L('scythe'); p=P('SCYTHE') # left standing in the ground, blade up. Seventy metres of handle
pts=[(0,0,-3),(1.4,0,14),(-.6,0,30),(-3.6,0,46),(-1.4,0,60),(3.4,0,71)]; p.tube(pts,1.25,W1,12,smoothn=7); [(p.tube([(x,0,z),(x+1.2,-3.2,z+.4),(x+1.5,-7.0,z+.6)],.62,W1,9,smoothn=3), p.torus((x,0,z),1.45,.34,IR,18,8)) for x,z in((-1.3,33),(-2.9,51))]
def bl(u,v): # the blade: a long hook, thick along its back, eaten at the edge
    a=u*1.25; Rb=52; x=3.4+Rb*math.sin(a)*1.0; z=71+3.5-Rb*.62*(1-math.cos(a))*1.15; w=(6.2*(1-u)**.55+.05)*(1+.05*math.sin(u*40)*v); nx,nz_=math.sin(a)*.75,math.cos(a); return(x-nx*w*v*.35,.55*(1-v)*(1-u*.6)*0+.0,z-nz_*w*v-(.35*math.sin(u*57)+.3*math.sin(u*23+1))*v**4*(1-u))
for s_ in(-1,1): p.grid(lambda u,v:(lambda q:(q[0],s_*.42*(1-v)**.8*(1-u*.5),q[2]))(bl(u,v)),70,8,'steel#8a7a66@s1',flip=s_>0)
p.tube([(lambda q:(q[0],0,q[2]))(bl(i/40,0)) for i in range(41)],.62,IR,8); p.box((3.2,0,72.4),(3.4,2.6,5.6),IR,.3,2,rot=(0,.2,0)); [p.torus((3.0+i*.35,0,69.6+i*1.7),1.65,.30,DK,16,8,rot=(0,.25,0)) for i in range(3)]
L('picnic'); p=P('RUG') # a rug spread out, and lunch
def rug(u,v): x=(u-.5)*74; y=(v-.5)*56; return(x+1.5*math.sin(v*7),y+1.3*math.sin(u*8),1.0+1.1*nz(x,y,0,.07)+1.5*max(0,nz(x,y,3,.045))+.9*math.sin(u*2*pi*2.2+v*3)**6*(abs(2*v-1)**2))
p.grid(rug,60,46,'plaid#c25a48@s2',tile=17); p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]-.6))(rug(u,v)),40,30,'plaid#5a3a34@s2',flip=True,tile=17)
for k in range(2):
    for i in range(46): x=(i/45-.5)*73; y=(1 if k else -1)*28; a=R(-.4,.4); zz=rug(i/45,k)[2]; p.tube([(x,y+1.0*(1 if k else -1)*0,zz-.3),(x+a,y+(1.6 if k else -1.6),zz-.5),(x+a*2.2,y+(3.2 if k else -3.2),.35)],.17,'canvas#d8c8a8@s1',4)
q=P('PIE',(-12,2,1.6)); q.lathe([(0,.4),(8.4,.4),(12.6,1.6),(13.2,2.3),(12.8,2.5),(8.6,1.2),(0,1.1)],'enamel#e8e6da@s2',48); q.lathe([(12.9,2.25),(13.25,2.35),(12.9,2.6)],'enamel#2f5488@s1',48,cap=False)
def crust(u,v): # a pie with a slice gone. Something has made its home in the slice
    a=.55+u*5.05; r=8.2*v; return(r*math.cos(a),r*math.sin(a),3.7+1.5*(1-v**4)+.28*math.sin(a*26)*ss_(v)+.18*nz(r*math.cos(a),r*math.sin(a),0,.8))
ss_=lambda v:max(0,min(1,(v-.86)*9))
q.grid(crust,120,14,'terry#c98a4a@s1',tile=4); q.grid(lambda u,v:((8.2-.9*v)*math.cos(.55+u*5.05),(8.2-.9*v)*math.sin(.55+u*5.05),3.7-2.6*v+.25*math.sin((.55+u*5.05)*26)*(1-v)),120,4,'terry#a86a34@s1',flip=False,tile=4)
for a in(.55,5.60): q.grid(lambda u,v:(8.0*u*math.cos(a),8.0*u*math.sin(a),1.1+(2.5+1.4*(1-u**4))*v),12,6,'PLAIN_5a1626_.35_0',flip=a>1); [q.lathe([(0,-.5),(.45,-.3),(.55,0),(.45,.3),(0,.5)],'PLAIN_7a1a30_.2_0',9,c=(k*math.cos(a+(.10 if a<1 else -.10)),k*math.sin(a+(.10 if a<1 else -.10)),1.1+R(.3,2.0)),cap=False) for k in(2,3.1,4.2,5.4,6.4,7.2)]
q.lathe([(0,.8),(.7,.3),(.7,-.3),(0,-.8)],'EMIT_ffd9a0_5',10,c=(4.0,.1,2.2),cap=False)
q=P('JAM',(14,9,1.4)); q.lathe([(0,.2),(5.0,.3),(5.6,1.2),(5.6,9.4),(4.4,11.2),(4.4,12.6),(4.1,12.6),(4.1,11.0),(5.2,9.2),(5.2,1.4),(0,.8)],'GLASS_clear',34,cap=False); q.lathe([(0,1.0),(5.1,1.2),(5.15,4.8),(3.5,5.3),(0,5.0)],'PLAIN_6a0f1c_.12_0',30); q.box((0,-5.62,5.6),(6.4,.10,4.2),'paint#efe6cc@s1',.02); q.box((0,-5.70,5.6),(4.8,.05,.45),'PLAIN_2a2a5a_.6_0'); q.box((-.6,-5.70,6.6),(3.4,.05,.40),'PLAIN_2a2a5a_.6_0'); q.box((.5,-5.70,4.6),(2.6,.05,.35),'PLAIN_2a2a5a_.6_0'); q.tube([(1.2,.8,3.6),(3.2,2.2,12.0),(5.4,3.6,19.8)],.42,'steel@s1',8); q.lathe([(0,.0),(1.3,.15),(1.9,.7),(1.4,.35),(0,.25)],'steel@s1',20,c=(5.9,3.9,20.6),rot=(.4,.5,.5),cap=False)
q=P('BOTTLE',(20,-14,3.4)); q.lathe([(0,-11),(3.0,-11),(3.3,-10.2),(3.3,3.5),(2.4,6.4),(1.15,8.6),(1.1,12),(1.4,12.1),(1.4,12.9),(.9,12.9),(.85,8.8),(2.1,6.0),(3.0,3.2),(3.0,-10.0),(0,-10.6)],'GLASS_clear',30,'x',cap=False,rot=(0,0,.35)); q.lathe([(0,-10.4),(2.9,-10.0),(2.9,3.0),(0,3.2)],'PLAIN_24402a_.1_0',20,'x',rot=(0,0,.35))
q=P('SAND',(2,-17,1.8)); [q.poly([(-6,-5),(6,-5),(6,6)],m,h,'z',c) if False else None for m,h,c in()]
for i,(m,z,t,g) in enumerate([('terry#e2cfa4@s1',0,1.3,0),('PLAIN_6a9a3a_.4_0',1.3,.35,.5),('PLAIN_d8806a_.35_0',1.65,.45,.3),('terry#e2cfa4@s1',2.1,1.3,0)]): q.grid(lambda u,v:((lambda a,b:(a-4-b*0,b-4,z+t+.12*nz(a,b,i,.5)))((10+g)*u,(10+g)*v*u)),16,16,m,tile=3); q.grid(lambda u,v:((10+g)*u-4,-4,z+t*v),14,3,m,tile=3); q.grid(lambda u,v:((10+g)*u-4,(10+g)*u-4,z+t*v),14,3,m,flip=True,tile=3); q.grid(lambda u,v:(6+g,(10+g)*u-4,z+t*v),14,3,m,tile=3)
# ================================================================ the Allotments
L('shed'); p=P('SHED') # tar and creosote. There is a light on. Door in the front (-y)
X,Y,H,A=13.,10.,17.,25.
def wall(p,x0,x1,y,face,m=WD,top=lambda x:H,hole=None): # upright boards, each a little off
    n=int((x1-x0)/1.75); w=(x1-x0)/n
    for i in range(n):
        a=x0+w*(i+.5); z1=top(a)-R(0,.10); segs=[(0,z1)]
        if hole and hole[0]<a<hole[1]: segs=[(0,hole[2]),(hole[3],z1)]
        for z0,zz in segs:
            if zz-z0<.3: continue
            c=((a,y,(z0+zz)/2) if face=='y' else (y,a,(z0+zz)/2)); d=((w*.965,.42+R(0,.12),zz-z0) if face=='y' else(.42+R(0,.12),w*.965,zz-z0)); p.box(c,d,m,.06,1,rot=(0,R(-.004,.004),0) if face=='y' else(R(-.004,.004),0,0))
gab=lambda x:H+(A-H)*(1-abs(x)/X); wall(p,-X,X,-Y,'y',top=gab,hole=(-4.4,4.2,0,15.2)); wall(p,-X,X,Y,'y',top=gab); wall(p,-Y,Y,-X,'x'); wall(p,-Y,Y,X,'x',hole=(-4.6,4.4,6.5,13.4))
[beam(p,(sx*X,sy*Y,0),(sx*X,sy*Y,H),1.2,1.2,W1,sx+sy) for sx in(-1,1) for sy in(-1,1)]; p.box((0,0,.35),(2*X-.6,2*Y-.6,.6),W2,.05)
for s_ in(-1,1):
    for i in range(9): f=i/9; p.grid(lambda u,v,f=f:(s_*(X+1.6)*(1-f-v/8.4),(u-.5)*(2*Y+3.4),A+.7-(A-H+1.0)*(1-f-v/8.4)*1.02+.10*math.sin(u*31+i)+.32*(1-v)),24,2,'shingle#6a6a66@s4',flip=s_<0,tile=9)
[(p.grid(lambda u,v,s_=s_:(s_*(X+1.3)*(1-v),(u-.5)*(2*Y+3.0),H-.75+(A-H+.75)*v),6,6,W1,flip=s_<0), p.grid(lambda u,v,s_=s_:(s_*(X+1.3)*(1-v),(u-.5)*(2*Y+3.0),H-.95+(A-H+.75)*v),6,6,W1,flip=s_>0)) for s_ in(-1,1)]; p.tube([(0,-Y-1.7,A+.8),(0,Y+1.7,A+.8)],.55,'rubber#4a4a48@s4',8)
for sy in(-1,1): [beam(p,(0,sy*(Y+1.6),A+.5),(s_*(X+1.5),sy*(Y+1.6),H-.6),.5,1.5,GN,4,8) for s_ in(-1,1)]
for a,b in((-4.7,4.5),): [beam(p,(x,-Y-.3,0),(x,-Y-.3,15.6),.7,.9,GN,2) for x in(a,b)]; beam(p,(a,-Y-.3,15.5),(b,-Y-.3,15.5),.8,.9,GN,5)
for y,z,dy,dz in((0,6.4,9.8,.8),(0,13.6,9.8,.8),(-4.7,10,.7,7.2),(4.6,10,.7,7.2),(0,10,.35,7.0)): p.box((X+.2,y,z),(.9,dy,dz),GN,.08)
p.box((X+.2,0,10),(.4,9.2,.35),GN,.05); q=P('GLASS_w'); q.box((X,0,10),(.12,9.0,6.8),'GLASS_clear'); p.box((X+.9,0,6.0),(1.6,10.4,.4),W1,.06); [p.lathe([(0,0),(.8,0),(1.05,1.9),(1.15,2.0),(1.15,2.4),(.9,2.4),(.85,1.9),(0,1.8)],TC,16,c=(X+1.0,y,6.2)) for y in(-3.4,-.6,3.1)]
d=P('A_door',(-4.4,-Y-.2,0)); [d.box((.95+1.72*i,0,7.5),(1.66,.45,14.6+R(-.15,.15)),GN,.05) for i in range(5)]; [d.box((4.3,.45,z),(8.4,.5,1.3),GN,.05) for z in(2.4,7.6,12.7)]; beam(d,(.7,.75,3.0),(8.0,.75,7.2),.5,1.1,GN); [d.box((1.6,-.40,z),(3.4,.18,.6),IR,.05) for z in(2.4,12.7)]; d.torus((7.6,-.7,7.4),.62,.16,IR,16,8,'y')
q=P('INSIDE'); q.box((0,7.6,6.6),(24,4.0,.6),W2,.08); [beam(q,(x,7.6,0),(x,7.6,6.4),.8,.8,W1,x) for x in(-11,-4,4,11)]; [q.lathe([(0,0),(1.2,0),(1.6,2.7),(1.75,2.8),(1.75,3.4),(1.4,3.4),(1.3,2.7),(0,2.6)],TC,18,c=(x,7.4,6.9),rot=(0,0,x)) for x in(-9.6,-5.9,6.4)]; q.lathe([(0,0),(.05,.0),(.05,6.0),(0,6.0)],DK,6,c=(0,1,18.2)); q.lathe([(.4,.9),(2.2,-.5),(2.1,-.6),(.3,.7)],GN,20,c=(0,1,18.0),cap=False); q.lathe([(0,.7),(.6,.4),(.75,-.1),(.4,-.6),(0,-.7)],'EMIT_ffca80_9',14,c=(0,1,17.6),cap=False)
for i,(x,rx) in enumerate([(-9.2,.10),(-7.0,.13),(9.0,.09)]):
    with q.at(x,8.2 if i<2 else -7.6,.6,rx=(rx if i<2 else -rx)): q.tube([(0,0,6),(0,0,19)],.36,W2,9); q.tube([(-1.2,0,19.2),(1.2,0,19.2)],.36,W2,8); (([q.tube([(k*.75,0,6.2),(k*.8,0,3.0),(k*.8,.25,.2)],.17,'steel@s2',6) for k in(-1.5,-.5,.5,1.5)],q.box((0,0,6.2),(3.0,.5,.7),'steel@s2',.1)) if i!=1 else q.grid(lambda u,v:((u-.5)*3.6*(1-.25*v**3),.35*math.sin(pi*u)-.1,6.4-6.2*v),10,10,'steel@s2'))
L('greenhouse'); p=P('BASE') # ninety-six metres of glass, half of it left. The doors at both ends are gone: you can go in. Along y
GX,GY,GB,GW,GH=22.,48.,5.,21.,36.
for sx in(-1,1):
    p.box((sx*GX,0,GB/2),(1.8,2*GY+1.8,GB),BK,.10,1); p.box((sx*GX,0,GB+.25),(2.5,2*GY+2.4,.5),'concrete#c8c0ae@s4',.10,1)
    for sy in(-1,1): p.box((sx*(GX+9)/2,sy*GY,GB/2),(GX-9,1.8,GB),BK,.10,1); p.box((sx*(GX+9)/2,sy*GY,GB+.25),(GX-9+.6,2.5,.5),'concrete#c8c0ae@s4',.10,1)
F=P('FRAME'); G=P('GLASS_g'); NB=16; bay=2*GY/NB; roof=lambda x:GW+(GH-GW)*(1-abs(x)/GX); W_='paint#e4e2d2@s2'
for i in range(NB+1): y=-GY+i*bay; k=.62 if i%4==0 else .30; [(F.box((sx*GX,y,(GB+GW)/2),(k,k*1.3,GW-GB),W_,.03), beam(F,(sx*GX,y,GW),(0,y,GH),k,k*1.5,W_,i,4,wob=0)) for sx in(-1,1)]; (F.tube([(-GX,y,GW),(0,y,GW+4),(GX,y,GW)],.22,IR,6) if i%4==0 else None)
for sx in(-1,1): [F.box((sx*GX,0,z),(.35,2*GY,.35),W_,.03) for z in(GB+8,)]; F.box((sx*GX,0,GW),(.8,2*GY+.8,.8),W_,.06); [F.box((sx*GX*(1-f),0,GW+(GH-GW)*f),(.35,2*GY,.35),W_,.03) for f in(.34,.67)]
F.box((0,0,GH+.2),(1.0,2*GY+1.4,.9),W_,.08); [(F.tube([(0,-GY+4+i*8,GH+.6),(0,-GY+4+i*8,GH+2.4)],.12,W_,5), F.lathe([(0,.9),(.35,.3),(.2,0)],W_,8,c=(0,-GY+4+i*8,GH+2.2),cap=False)) for i in range(12)]
for sy in(-1,1): [F.box((x,sy*GY,(GB+roof(x))/2 if abs(x)>9 else (24+roof(x))/2),(.34,.34,roof(x)-(GB if abs(x)>9 else 24)),W_,.03) for x in[-18,-13.5,-9,-4.5,0,4.5,9,13.5,18]]; F.box((0,sy*GY,24),(2*GX,.6,.6),W_,.05); [F.box((sx*9.2,sy*GY,12),(.9,.9,24),W_,.06) for sx in(-1,1)]
rg_=random.Random(4)
def pane(a,b,c,d): # whole, cracked away at a corner, or gone
    k=rg_.random()
    if k<.27: return
    P4=[V(a),V(b),V(c),V(d)]
    if k<.50: j=rg_.randrange(4); P4=P4[j:]+P4[:j]; e=P4[0]+(P4[1]-P4[0])*rg_.uniform(.2,.7); f=P4[0]+(P4[3]-P4[0])*rg_.uniform(.2,.7); m=P4[0]+(P4[2]-P4[0])*rg_.uniform(.25,.5); P4=[e,P4[1],P4[2],P4[3],f,m]
    vs=[G.bm.verts.new(G.stack[-1]@q_) for q_ in P4]; fc=G.bm.faces.new(vs); fc.material_index=G.mi('GLASS_clear'); [l_.__getitem__(G.uv).__setattr__('uv',(l_.vert.co.y*.1,l_.vert.co.z*.1)) for l_ in fc.loops]
for i in range(NB):
    y0,y1=-GY+i*bay+.2,-GY+(i+1)*bay-.2
    for sx in(-1,1):
        for z0,z1 in((GB+.6,GB+7.8),(GB+8.2,GW-.5)): pane((sx*GX,y0,z0),(sx*GX,y1,z0),(sx*GX,y1,z1),(sx*GX,y0,z1))
        for f0,f1 in((.02,.33),(.35,.66),(.68,.97)): q_=lambda f,y:(sx*GX*(1-f),y,GW+.3+(GH-GW)*f); pane(q_(f0,y0),q_(f0,y1),q_(f1,y1),q_(f1,y0))
for sy in(-1,1):
    for j,x in enumerate([-18,-13.5,13.5,18,-4.5,0,4.5]): x0,x1=(x-4.3,x-.2) if x>0 else(x+.2,x+4.3); lo=GB+.6 if abs(x)>9 else 24.4; pane((x0,sy*GY,lo),(x1,sy*GY,lo),(x1,sy*GY,max(lo+.5,roof(x1)-.5)),(x0,sy*GY,max(lo+.5,roof(x0)-.5)))
I_=P('INSIDE')
for sx in(-1,1):
    I_.box((sx*15.2,0,8.4),(9.6,2*GY-6,.5),W2,.06); [I_.box((sx*15.2+dx,-42+i*12,4.1),(.7,.7,8.2),W1,.05) for i in range(8) for dx in(-4,4)]; [I_.box((sx*10.6,0,z),(.4,2*GY-6,.9),W1,.05) for z in(8.5,)]
    for i in range(17):
        y=-43+i*5.3+rg_.uniform(-.8,.8); s_=rg_.uniform(1.4,2.7); x=sx*(15.2+rg_.uniform(-2.2,2.2)); tip=rg_.random()<.14; I_.lathe([(0,0),(s_*.62,0),(s_*.92,s_*1.5),(s_*1.02,s_*1.55),(s_*1.02,s_*1.9),(s_*.86,s_*1.9),(s_*.80,s_*1.55),(0,s_*1.5)],TC,16,c=(x,y,8.7+(s_ if tip else 0)),rot=(1.5,0,i) if tip else(0,0,i)); 
        if tip: continue
        for j in range(5): a=j*1.26+i; l=s_*rg_.uniform(1.6,3.6); I_.tube([(x,y,8.7+s_*1.5),(x+.2*l*math.cos(a),y+.2*l*math.sin(a),8.7+s_*1.5+l*.7),(x+.75*l*math.cos(a),y+.75*l*math.sin(a),8.7+s_*1.5+l*(.9 if j%2 else .5))],[.16,.12,.05][0],'PLAIN_3f6a38_.5_0',5,smoothn=2); I_.lathe([(0,.0),(.42,.25),(.30,.8),(0,1.0)],['EMIT_ff9a5a_3','EMIT_ffe08a_3','EMIT_f07ab0_3','EMIT_9ad8ff_3'][(i+j)%4],7,c=(x+.75*l*math.cos(a),y+.75*l*math.sin(a),8.7+s_*1.5+l*(.9 if j%2 else .5)),cap=False) if j<3 else None
[I_.box((0,-GY+3+i*6,.15),(8.6,5.7,.5),'concrete#b8b2a2@s4',.12,1,rot=(0,0,rg_.uniform(-.015,.015))) for i in range(16)]
for y in(-30,0,30): I_.tube([(0,y,GH-1),(0,y,28)],.10,DK,5); I_.lathe([(.4,1.2),(3.0,-.6),(2.9,-.75),(.3,1.0)],GN,24,c=(0,y,27.4),cap=False); I_.lathe([(0,.9),(.8,.5),(1.0,-.2),(.5,-.9),(0,-1.0)],'EMIT_ffe2ac_10',14,c=(0,y,26.6),cap=False)
L('scarecrow'); p=P('POLE') # forty-four metres. It faces the plots. Its head turns, but not while you are watching
beam(p,(0,0,-3),(0,0,36),1.6,1.6,W1,3,14); beam(p,(-20,0,27),(20,0,27.6),1.3,1.3,W1,5,14); p.tube([(-1.2,-1.2,26.2),(1.2,1.2,28.2)],.3,'hemp@s1',6); p.tube([(1.2,-1.2,26.2),(-1.2,1.2,28.2)],.3,'hemp@s1',6)
C=P('COAT'); CT='felt#4a4438@s2'
def coat(u,v): # shoulders down to a torn hem
    a=u*2*pi; z=29.5-24*v; w=(9.5-2.5*math.sin(pi*min(1,v*1.4))+5.5*v**1.6); t=(4.2+3.2*v); fold=1+.10*math.sin(a*7+v*3)*v+.05*math.sin(a*17)*v; hem=(1.6*math.sin(a*9)+1.1*math.sin(a*23+1))*max(0,v-.8)*5; return(w*math.cos(a)*fold,t*math.sin(a)*fold-.8*v,z-hem+.8*math.cos(a)**2*(1-v)*0)
cloth(C,coat,84,26,CT,.2,closed_u=True,tile=6)
for sx in(-1,1):
    def slv(u,v): a=u*2*pi; r=(2.6+1.1*v)*(1+.08*math.sin(a*5+v*9)+.05*math.sin(v*31)); return(sx*(7.5+11.5*v),r*math.cos(a)*.85,27.8+r*math.sin(a)-1.4*v-1.7*v*max(0,-math.sin(a)))
    cloth(C,slv,30,18,CT,.0,closed_u=True,tile=6,flip=sx<0)
    for i in range(26): a=i*2.4; l=rg_.uniform(3.0,6.2); C.tube([(sx*18.2,.9*math.cos(a),27.2+.9*math.sin(a)),(sx*(18.6+l*.6),1.7*math.cos(a)+.3,27.2+1.7*math.sin(a)-.4),(sx*(18.6+l),2.5*math.cos(a),27.0+2.6*math.sin(a)-l*.35)],.13,ST,4)
[C.lathe([(0,.0),(.9,.0),(.9,.35),(0,.5)],'PLAIN_d8c8a0_.4_0',14,'y',c=(0,-5.0-1.15*i*.5,24-4.6*i),rot=(0,0,pi)) for i in range(4)]; C.box((5.2,-6.4,14.5),(4.4,.4,4.6),'plaid#8a5a4a@s1',.1,1,rot=(.12,0,.45)); [C.tube([(5.2*math.cos(a),4.2*math.sin(a),29.6),(5.6*math.cos(a)*1.1,4.6*math.sin(a)*1.1,30.8),(6.6*math.cos(a),5.4*math.sin(a),30.2)],.12,ST,4) for a in[i*.42 for i in range(15)]]
h=P('A_head',(0,0,33.0)) # a turnip, hollowed, with a candle in it
def tur(x,y,z):
    r=np.sqrt((x/5.6)**2+(y/5.4)**2+((z-4.4)/5.0)**2)-1; d=r*5.0+.30*np.sin(np.arctan2(y,x)*7+z*.7)*.6+.35*sn(x*.4,y*.4,z*.4,1.,3); d=smax(d,-((np.sqrt((x/4.7)**2+(y/4.5)**2+((z-4.4)/4.1)**2)-1)*4.2),.2)
    for sx,ry in((-1,1.0),(1,1.18)): e=np.maximum(np.abs(x-sx*2.1)*1.0+np.abs(z-5.9-.35*(x-sx*2.1)*sx*-1)*1.25-1.30*ry,y+1.5); d=smax(d,-e,.15)
    m=np.maximum(np.maximum(np.abs(z-2.6-.055*x*x)-.95-.42*np.sign(np.sin(x*2.3)),np.abs(x)-3.5),y+1.5); return smax(d,-m,.15)
flesh(h,tur,(-6.6,-6.6,-1.2),(6.6,6.6,10.4),.24,'PLAIN_c8b088_.7_0',9000,tile=5,mfn=lambda c,n:'PLAIN_8a4a6a_.7_0' if c[2]>7.2+.5*math.sin(c[0]*2) and math.hypot(c[0],c[1])>2.6 else('PLAIN_e8d49a_.6_0' if math.hypot(c[0]/4.9,c[1]/4.7,(c[2]-4.4)/4.35)<1.0 else 'hide' if False else 'PLAIN_c8b088_.7_0'))
h.lathe([(0,0),(1.1,0),(1.0,1.6),(0,1.7)],'PLAIN_efe4c4_.4_0',14,c=(0,.4,.5)); h.lathe([(0,0),(.5,.5),(.55,1.1),(.2,2.3),(0,2.8)],'EMIT_ffb050_14',12,c=(0,.4,2.4),cap=False)
def hat(u,v): a=u*2*pi; r=[0,4.2,4.9,5.0,8.6][0]+0; k=v*4; i=min(3,int(k)); f=k-i; T_=[(0,13.6),(4.0,13.2),(4.7,9.4),(5.0,8.5),(9.0,8.3)]; r=T_[i][0]*(1-f)+T_[i+1][0]*f; z=T_[i][1]*(1-f)+T_[i+1][1]*f; return(r*math.cos(a)*(1+.04*math.sin(a*3)),r*math.sin(a)*(1+.05*math.sin(a*2+1)),z+(.9*math.sin(a*2+.6)+.5*math.sin(a*5))*max(0,v-.7)*3.0-.5*(v<.3)*math.sin(a+1))
cloth(h,hat,48,20,'felt#2c2822@s2',.18,closed_u=True,tile=5); h.lathe([(4.98,8.6),(5.05,8.7),(4.92,9.8),(4.75,9.9)],'cloth#7a2f2a@s1',36,cap=False)
L('can'); p=P('CAN') # a watering can: the rose is full of small green eyes, or bubbles
p.lathe([(0,.3),(5.6,.3),(5.9,0),(6.0,.5),(5.8,1.0),(5.5,10.6),(5.75,11),(5.5,11.4),(5.3,11.2),(5.3,1.2),(0,1.0)],ZN,48); [p.torus((0,0,z),5.80,.18,ZN,48,8) for z in(3.4,8.2)]; p.tube([(0,-5.2,2.0),(0,-9.0,3.6),(0,-14.0,10.2),(0,-16.6,13.8)],1.05,ZN,16,smoothn=5); p.lathe([(.9,0),(1.2,.6),(2.9,2.6),(3.1,2.7),(3.1,3.1),(0,3.5)],BR,28,'y',c=(0,-16.2,13.2),rot=(-.95,0,pi)); p.tube([(0,-5.0,10.6),(0,-3.6,15.4),(0,1.5,17.2),(0,6.6,14.2),(0,6.4,6.0),(0,5.7,4.6)],.52,ZN,12,smoothn=6); p.tube([(0,-4.6,9.6),(0,-9.6,7.2)],.28,ZN,8); p.grid(lambda u,v:(5.45*math.cos(pi+u*pi),5.45*math.sin(pi+u*pi)*v,11.3+.4*(1-v)),24,5,ZN,flip=True)
L('show'); p=P('TABLE') # the competition. Three marrows, three rosettes. The first prize is breathing
[beam(p,(x,sy*6.5,0),(x*1.0,sy*2.0,12.2),.8,1.2,W1,x+sy) for x in(-19,19) for sy in(-1,1)]; [beam(p,(x,-5,6),(x,5,6),.6,1.,W1,x) for x in(-19,19)]; p.box((0,0,12.6),(48,12.5,.7),W2,.08)
def tc(u,v): x=(u-.5)*51; y=(v-.5)*22; e=max(0,abs(y)-6.7); return(x+.35*math.sin(y),math.copysign(min(abs(y),6.7)+.10*e+.35*math.sin(x*.9)*min(1,e*.4),y),13.15-e*.99-.0+.18*math.sin(x*1.3+y)*(e<=0)*.3)
cloth(p,tc,90,30,'linen#ece4cf@s2',.08,tile=7)
for i,(x,s_,c) in enumerate([(-15,1.0,'3a5aa8'),(1,1.35,'b8242a'),(16.5,.85,'d8a02a')]):
    q=P('A_first' if i==1 else 'MARROW%d'%i,(x,1.2,13.1)); q.grid(lambda u,v:(lambda a,t:((-7.4+15*t)*s_,3.3*s_*math.sin(min(1,t*.96+.02)*pi)**.5*(1-.16*t)*(1+.05*math.cos(a*10))*math.cos(a),3.2*s_+3.1*s_*math.sin(min(1,t*.96+.02)*pi)**.5*(1-.16*t)*(1+.05*math.cos(a*10))*math.sin(a)))(u*2*pi,v),60,26,'PLAIN_2f5a2a_.3_0',closed_u=True,mfn=lambda i_,j_:('PLAIN_d8cc84_.3_0' if int(i_*60)%6 in(1,2) else 'PLAIN_2f5a2a_.3_0')) ; q.tube([(-7.3*s_,0,3.2*s_),(-8.8*s_,.4,3.9*s_),(-10*s_,-.2,3.2*s_)],.65*s_,'PLAIN_6a7a3a_.7_0',7)
    r_=P('ROSETTE%d'%i,(x-1,-7.6,10.4)); [r_.poly([(1.0*math.cos(a-.09),1.0*math.sin(a-.09)),(2.7*math.cos(a-.15),2.7*math.sin(a-.15)),(2.85*math.cos(a),2.85*math.sin(a)),(2.7*math.cos(a+.15),2.7*math.sin(a+.15)),(1.0*math.cos(a+.09),1.0*math.sin(a+.09))],f'cloth#{c}@s1',.22,'y') for a in[k_*pi/10 for k_ in range(20)]]; r_.lathe([(0,-.5),(1.3,-.45),(1.4,-.2),(0,-.1)],'paint#efe6cc@s1',20,'y'); [r_.grid(lambda u,v,sx=sx:(sx*(.5+.9*v)+(u-.5)*1.1,-.15-.2*math.sin(v*4),-1.2-5.2*v-(.5*abs(2*u-1) if v>.95 else 0)),4,8,f'cloth#{c}@s1') for sx in(-1,1)]
    p.box((x+4.5,-4.9,14.6),(4.2,.12,2.6),'paint#efe6cc@s1',.02,1,rot=(-.25,0,0))
ANG.update(greenhouse=(1.0,-.75,.35),scarecrow=(.35,-1.0,.12),deckchair=(.75,.9,.30),scythe=(.25,-1.05,.1),shed=(.8,-.9,.25))
finish('fields1',4,20,9.0)
