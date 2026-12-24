"""What has rolled Under the Bed. Everything three hundred times too large. fields3.py [NAME] [look]"""
from bigkit import *
SP[0]=1500
for k in TILE: TILE[k]*=5.
rg=random.Random(5); W1='wood#9a6a44@s2'; W2='planks#c9a47c@s1'; IR='rustmetal@s1'; DK='darkmetal@s1'; BR='brass@s1'; CH='PLAIN_efe6dc_.18_0'
L('leg'); p=P('LEG') # one of four. The castor has bitten into the board
p.lathe([(0,8),(6,8),(7.5,11),(6.5,15),(11,20),(16,30),(17.5,40),(14,50),(8.6,56),(8.4,59),(12.5,62),(13.5,65),(12,68),(9,70),(9,72),(0,72)],W1,40); p.box((0,0,85),(30,30,27),W1,1.2,2); [p.torus((0,0,z),r,.6,BR,40,8) for z,r in((11,7.6),(65,13.4))]; [p.box((sx*3.6,0,6.4),(.9,7.5,9.5),BR,.3,1) for sx in(-1,1)]; p.lathe([(0,-2.7),(5.2,-2.7),(5.8,-2.0),(5.8,2.0),(5.2,2.7),(0,2.7)],BR,30,'x',c=(0,0,5.6))
L('slats'); p=P('A_slats') # the underside: eleven laths, and the mattress coming down between them where somebody lies. 840 by 600
hump=lambda x,y:17*math.exp(-((x+40)/250)**4-((y)/75)**2)*(1+.25*math.sin(x*.021+1))+11*math.exp(-((x-250)/70)**2-((y+30)/60)**2)
for i in range(11): x=-375+i*75; p.grid(lambda u,v,x=x:(lambda a,yy:((x+(a[0]*17)),yy,a[1]*3.2-3.4-hump(x,yy)*.42+.5*math.sin(yy*.03+x)))([(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)][min(4,int(u*4+.001))],(v-.5)*604),4,40,W2,closed_u=False,smooth=False)
def matt(u,v):
    x=(u-.5)*836; y=(v-.5)*596; k=abs(((x+375)/75+.5)%1-.5)*2; return(x,y,-1-hump(x,y)*(.42+.62*k**1.2)-3.6*k**1.5+.6*nz(x,y,0,.05)-2.2*math.exp(-(min(abs(((x+37)/150)%1-.5),1)*9)**2-(min(abs(((y+37)/150)%1-.5),1)*9)**2)*-1)
p.grid(matt,150,90,'ticking@s1',flip=True,tile=60); [p.box((0,sy*300,-2),(860,13,34),W1,.6,1) for sy in(-1,1)]; [p.box((sx*424,0,-2),(13,610,34),W1,.6,1) for sx in(-1,1)]
for x,y,n in((-190,120,7),(-172,150,9),(110,-160,8),(300,90,6)): p.tube([(x+5.2*math.cos(t),y+5.2*math.sin(t),-6-t*1.15) for t in np.linspace(0,n*2*pi*.72,int(n*13))],.7,IR,6); p.grid(lambda u,v:(x+(8+9*v)*math.cos(u*2*pi)*(1+.25*math.sin(u*2*pi*3)),y+(8+9*v)*math.sin(u*2*pi)*(1+.2*math.sin(u*2*pi*5)),-7-12*(1-v)**2-3*math.sin(u*2*pi*4)*(1-v)),36,5,'ticking@s1',closed_u=True,tile=60)
L('valance'); p=P('A_cloth') # what hangs down round the edge. Two hundred and ten metres of it, with a hem of holes. Origin at the top
def val(u,v): x=(u-.5)*212; f=v**.8; return(x,(7+3.0*math.sin(x*.031))*f*math.sin(x*.21+1.2*math.sin(x*.05))+2.2*f*math.sin(x*.57+1),-93*v-(2.4*abs(math.sin(x*.148))**.7+1.0*nz(x,0,0,.05))*(v>.97)*1.0+1.2*nz(x,0,1,.02)*v)
p.grid(val,190,22,'linen#e8dcc8@s0',tile=36); p.grid(lambda u,v:(lambda q:(q[0],q[1]+.5,q[2]))(val(u,v)),190,22,'linen#c8b8a0@s1',flip=True,tile=36)
L('slippers'); 
def slipper(p,sx,crush): # eighty metres from heel to toe
    TA='plaid#a83a3a@s1'; FL='terry#efe2c4@s1'
    out=lambda t:(13.5+4.5*math.sin(pi*min(1,t*.95+.05))-1.5*math.exp(-((t-.36)/.13)**2))*(1-max(0,(t-.80)/.2)**2.6)**.5*(max(0,min(1,t/.10)))**.42
    def sole(u,v): t=u; w=out(t); s=2*v-1; return(s*w+sx*2.6*math.sin(t*pi)*(1 if s*sx>0 else .4),-40+80*t,0)
    p.grid(lambda u,v:(lambda q:(q[0]*1.04,q[1],.3))(sole(u,v)),50,12,'sole@s1' if False else 'rubber#4a3a30@s1',flip=True); 
    for s_ in(-1,1): p.grid(lambda u,v:(lambda q:(q[0]*1.04,q[1],.3+4.6*v))(sole(u,.5+.5*s_)),50,3,'rubber#4a3a30@s1',flip=s_<0)
    p.grid(lambda u,v:(lambda q:(q[0]*1.02,q[1],4.9+.7*nz(q[0],q[1],0,.12)-1.4*math.exp(-((u-.75)/.12)**2)))(sole(u,v)),50,14,FL,tile=30)
    def up(u,v): # over the toes, from the throat forward
        t=.40+.60*u; w=out(t)*1.03; a=v*pi; h=(17.5*(1-((t-.40)/.6)**2.4)**.6+3.6)*(1-.30*crush*math.exp(-((t-.55)/.12)**2)); return(-w*math.cos(a)+sx*2.0*math.sin(t*pi)*-math.cos(a),-40+80*t-3.0*math.sin(a)*(1-u)**3,4.6+h*math.sin(a)**.72)
    p.grid(up,44,34,TA,tile=26); p.grid(lambda u,v:(lambda q,k:(q[0]*.95,q[1],4.6+(q[2]-4.6)*.95))(up(u,v),0),44,34,FL,flip=True,tile=30)
    def back(u,v): # the heel cup
        a=-pi*.5+pi*(u-.5)*0; t=u*2-1; q=.40*(1-abs(t))**1.0; s=1 if t>0 else -1; w=out(max(.0,.40*abs(t)+.0)); h=(8.6+6.5*(1-abs(t))**.8+7*abs(t)**5)*(1-.62*crush*(1-abs(t))); return(s*w*1.03,-40+80*(.40*abs(t)),4.6+h*v)
    p.grid(back,60,8,TA,tile=26); p.grid(lambda u,v:(lambda q:(q[0]*.955,q[1]*.985+.0,q[2]))(back(u,v)),60,8,FL,flip=True,tile=30)
    p.tube([(lambda q:(q[0],q[1],q[2]+.2))(back(i/50,1)) for i in range(51)],1.3,FL,8); p.tube([(lambda q:(q[0],q[1],q[2]+.2))(up(0,i/30)) for i in range(31)],1.5,FL,8)
    with p.at(sx*1.5,3,24.0*(1-.2*crush)): [p.lathe([(0,-r),(r*.7,-r*.7),(r,0),(r*.7,r*.7),(0,r)],'knit#d8a83a@s1',12,c=(x,y,z)) for x,y,z,r in((0,0,0,3.4),(2.2,1.2,.6,2.2),(-2,1.5,.5,2.3),(.5,-2.2,.8,2.2),(0,.6,2.4,2.0))]
p=P('LEFT',(-30,0,0),(0,0,.16)); slipper(p,-1,0.); p=P('RIGHT',(34,-22,0),(0,0,-.42)); slipper(p,1,1.)
L('marble'); p=P('GLASS_m'); p.lathe([(5.2*math.sin(t),-5.2*math.cos(t)) for t in np.linspace(0,pi,24)],'GLASS_clear',36,c=(0,0,5.2),cap=False); q=P('SWIRL'); [(q.grid(lambda u,v,k=k:(lambda a,r,z:(r*math.cos(a),r*math.sin(a),5.2+z))(k*2*pi/3+(v-.5)*3.6+(u-.5)*.75,3.7*math.cos((v-.5)*pi*.93),(v-.5)*8.2),6,26,['EMIT_ff5a4a_2','EMIT_5ab4ff_2','EMIT_ffd24a_2'][k]), q.grid(lambda u,v,k=k:(lambda a,r,z:(r*math.cos(a),r*math.sin(a),5.2+z))(k*2*pi/3+(v-.5)*3.6+(u-.5)*.75,3.6*math.cos((v-.5)*pi*.93),(v-.5)*8.2),6,26,['PLAIN_c22a24_.3_0','PLAIN_2a6ac2_.3_0','PLAIN_d2a21a_.3_0'][k],flip=True)) for k in range(3)]
L('oddments'); p=P('ODD') # a sixpence, a button, a domino, a hairpin, a tooth
p.lathe([(0,0),(9.6,0),(9.9,.4),(9.9,1.2),(9.5,1.6),(8.7,1.6),(8.5,1.25),(0,1.25)],'steel#d8d0c0@s1',56,rot=(.12,.05,0),c=(0,0,1.0)); [p.box((9.75*math.cos(a),9.75*math.sin(a),2.0+.0),(.45,.35,1.0),'steel#d8d0c0@s1',0,1,rot=(0,0,a)) for a in np.linspace(0,2*pi,56,endpoint=False)]; p.poly([(-3.4,-5),(2,-5.4),(3.6,-3),(1.6,-1.4),(3.0,1.2),(2.6,4.6),(-.6,6),(-3.0,4.4),(-2.6,.6)],'steel#d8d0c0@s1',2.8,'z')
bt=lambda c,rot,m: (p.lathe([(0,.6),(4.8,.6),(5.4,1.5),(6.0,1.7),(6.3,1.0),(6.0,.2),(0,.0)],m,40,c=c,rot=rot), [p.cyl((c[0]+x,c[1]+y,c[2]+.7),.95,.5,'PLAIN_120e0c_.9_0',14) for x in(-1.6,1.6) for y in(-1.6,1.6)])
bt((26,8,.6),(0,0,0),'PLAIN_2a5a8a_.25_0'); p.lathe([(0,.6),(4.8,.6),(5.4,1.5),(6.0,1.7),(6.3,1.0),(6.0,.2),(0,.0)],'PLAIN_a8323a_.25_0',40,c=(33,3,4.2),rot=(.9,.2,0))
with p.at(-24,10,2.2,rz=.5,rx=.06): p.box((0,0,0),(22,11,4),'PLAIN_16120f_.25_0',.9,3); p.box((0,0,2.05),(.5,10,.2),'PLAIN_d8c8a0_.4_0'); [p.cyl((x,y,2.0),1.05,.24,'PLAIN_efe6d0_.4_0',16) for x,y in((-8,3.2),(-5.5,0),(-3,-3.2),(-8,-3.2),(-3,3.2),(5.5,0))]
p.tube([(-10,-22,.9),(14,-20,1.6),(22,-18.6,1.8),(23,-15.8,1.8),(16,-15,1.4),(12,-14,2.6),(8,-15.6,1.1),(4,-14.4,2.4),(0,-15.4,1.0),(-6,-14.6,.9)],.62,DK,9,smoothn=4); flesh(p,lambda x,y,z:smin(smin(ell(x,y,z,(0,0,4.0),(3.0,2.6,2.6)),ell(np.abs(x),y,z,(1.7,0,1.3),(1.0,1.2,2.6)),.8),ell(np.abs(x),np.abs(y),z,(1.5,1.2,5.8),(1.3,1.2,1.2)),.7),(-4,-4,-2),(4,4,8),.24,'PLAIN_f2e8d0_.2_0',2400) if False else None
with p.at(2,24,1.0,rx=1.2): flesh(p,lambda x,y,z:smin(smin(ell(x,y,z,(0,0,4.0),(3.0,2.6,2.6)),ell(np.abs(x),y,z,(1.7,0,1.3),(1.0,1.2,2.6)),.8),ell(np.abs(x),np.abs(y),z,(1.5,1.2,5.8),(1.3,1.2,1.2)),.7),(-4,-4,-2),(4,4,8),.24,'PLAIN_f2e8d0_.2_0',2400)
L('trap'); p=P('TRAP') # thirty-four metres of board, a spring, and a small light where the cheese was
p.box((0,0,1.1),(17,36,2.2),W2,.12,1); [p.tube([(sx*(1.2+i*.62),2.0*math.cos(t),3.0+1.5*math.sin(t)) for i in range(9) for t in np.linspace(0,2*pi,8,endpoint=False)],.30,DK,6) for sx in(-1,1)]; p.tube([(-8,0,3),(8,0,3)],.42,DK,8); [p.box((sx*7.7,0,2.9),(.8,3.4,2.2),DK,.1) for sx in(-1,1)]; p.box((0,-8,3.0),(4.6,5.4,.35),BR,.1,1,rot=(.14,0,0)); p.tube([(-1,16,2.4),(0,15,4.6),(0,2,5.5),(0,-6.4,4.4)],.26,DK,6,smoothn=3); [p.box((x,y,2.24),(w,.5,.05),'PLAIN_8a2a24_.8_0') for x,y,w in((0,-13.5,9),(0,-14.8,6))]
q=P('CHEESE',(0,-9.4,3.4)); q.poly([(-2.4,-2.6),(2.6,-1.4),(-2.0,3.0)],'EMIT_ffd24a_1.6',3.0,'z',bev=.2) ; [q.lathe([(0,-r),(r,0),(0,r)],'PLAIN_c89a2a_.6_0',10,c=c) for c,r in(((-1.4,-1,3.0),.62),((0,-.2,3.0),.5),((.2,-2.0,1.6),.6))]
b=P('A_bar',(0,0,3.0)); b.tube([(-7,0,0),(-7,13.6,.6),(-6,15,.7),(6,15,.7),(7,13.6,.6),(7,0,0)],.52,DK,9,smoothn=3)
L('box'); p=P('BOX') # japanned tin, a hundred and five metres. Light comes out of the keyhole
MT='enamel#1f3a34@s1'; p.box((0,0,1),(105,62,2),MT,.6,1); [p.box((0,sy*30.4,22),(105,1.4,42),MT,.3,1) for sy in(-1,1)]; [p.box((sx*51.8,0,22),(1.4,62,42),MT,.3,1) for sx in(-1,1)]; [p.tube([(sx*52.5,sy*31,1),(sx*52.5,sy*31,43)],1.3,BR,9) for sx in(-1,1) for sy in(-1,1)]
[p.box((0,-31.25,z),(98,.2,.7),'PLAIN_c8a24a_.4_.4') for z in(6,37)]; [p.box((x,-31.25,21.5),(.7,.2,31),'PLAIN_c8a24a_.4_.4') for x in(-49,49)]; [p.tube([(sx*(20+22*math.sin(t*.5)),-31.4,21+(9-t)*math.cos(t*1.9)) for t in np.linspace(0,8,40)],.36,'PLAIN_c8a24a_.4_.4',5) for sx in(-1,1)]
p.box((0,-31.9,30),(17,1.6,20),BR,.6,2); p.cyl((0,-32.8,32),2.0,.5,'EMIT_ffe0a0_9',18,'y'); p.poly([(-.9,31.4),(.9,31.4),(1.7,24.8),(-1.7,24.8)],'EMIT_ffe0a0_9',.5,'y') if False else p.box((0,-32.8,28.2),(2.0,.5,6),'EMIT_ffe0a0_9')
h=P('A_lid',(0,30.4,43.4)); h.box((0,-30.4,5),(107,64,1.6),MT,.6,1); [h.box((0,-30.4+sy*31.6,1),(107,1.2,8.6),MT,.3) for sy in(-1,1)]; [h.box((sx*53,-30.4,1),(1.2,64,8.6),MT,.3) for sx in(-1,1)]; h.tube([(-9,-30.4,6),(-8,-30.4,11.5),(8,-30.4,11.5),(9,-30.4,6)],1.3,BR,10,smoothn=4); h.box((0,-62.9,-1.5),(9,1.0,12),BR,.4,1)
t=P('TREASURE'); [t.box((x,y,3.6+i*.75),(44,24,.7),'newsprint@s0',.1,1,rot=(0,0,rg.uniform(-.1,.1)),tile=40) for i,(x,y) in enumerate([(-22+rg.uniform(-2,2),2+rg.uniform(-2,2)) for _ in range(9)])]; t.torus((-22,2,7.5),13,.55,'cloth#a8323a@s1',40,6); [t.torus((22+3*math.cos(a),4+8*math.sin(a),4+a*.9),7.5,.7,BR,40,8,rot=(rg.uniform(-.4,.4),rg.uniform(-.4,.4),0)) for a in range(5)]; t.lathe([(0,0),(3.4,.4),(5.4,3),(6,8),(5.2,11),(3.0,12.4),(0,12.6)],'EMIT_ffd9a0_2',24,c=(12,-16,2.6))
L('doll'); p=P('HEAD') # she has been under there since somebody was small. One eye still opens
def dface(x,y,z): # looks to -y, lies on her side later
    d=ell(x,y,z,(0,0,0),(21,20,24)); d=smin(d,ell(np.abs(x),y,z,(8.5,-12.5,-6.5),(8.2,7.0,7.5)),6); d=smin(d,ell(x,y,z,(0,-15.0,-17.5),(6.6,6.0,5.0)),5); d=smin(d,ell(x,y,z,(0,-20.4,-5.8),(2.3,3.0,2.5)),2.4)
    for sx in(-1,1): d=smax(d,-ell(x,y,z,(sx*8.0,-19.2,2.2),(5.4,5.6,4.0)),1.4)
    lip=smin(ell(x,y,z,(0,-20.4,-11.3),(3.6,1.9,1.0)),ell(np.abs(x),y,z,(1.2,-20.7,-13.1),(1.9,1.8,1.05)),.5); d=smin(d,lip,.7); d=smin(d,seg3(x,y,z,(0,1,-18),(0,2,-36),8.6,9.4),4); br=np.sqrt((np.abs(x)-8)**2/36+((z-9.0)+.03*(np.abs(x)-8)**2)**2/2+(y+17.5)**2/8)-1; d=smin(d,br*1.2,1.8)
    for sx in(-1,1): d=smin(d,ell(x,y,z,(sx*20.6,1,-1),(2.2,3.6,5.6)),1.2)
    hole=ell(x,y,z,(13.5,-14.5,13.5),(6.2,6.6,7.0)); hole=hole+1.1*np.sin(np.arctan2(z-13.5,x-13.5)*5); return smax(smax(d,-hole,.2),-ell(x,y,z,(0,0,1),(18.6,17.4,21.4)),.3)
def seg3(x,y,z,a,b_,ra,rb): a=np.array(a,float); b_=np.array(b_,float); d=b_-a; t=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1]+(z-a[2])*d[2])/(d@d),0,1); return np.sqrt((x-a[0]-d[0]*t)**2+(y-a[1]-d[1]*t)**2+(z-a[2]-d[2]*t)**2)-(ra+(rb-ra)*t)
def fm(c,n):
    r=(c[0]/18.8)**2+(c[1]/17.6)**2+((c[2]-1)/21.6)**2
    if r<1.03: return 'PLAIN_2a1c1a_.9_0'
    if c[1]<-19.4 and -14.3<c[2]<-10.2 and abs(c[0])<4.0: return 'PLAIN_a8343a_.22_0'
    if math.hypot(abs(c[0])-11.5,c[2]+7)<4.6 and c[1]<-6: return 'PLAIN_eab8ac_.2_0'
    return CH
flesh(p,dface,(-25,-25,-38),(25,24,28),.62,CH,30000,mfn=fm); 
for i in range(46): # what is left of her hair, in ringlets
    a=-.35+(i/45)*(pi+.7); x0,y0=19.5*math.cos(a),17.5*math.sin(a); 
    if rg.random()<.26: continue
    l=rg.uniform(22,44); p.tube([(x0*.35,y0*.4,24.5),(x0*.8,y0*.85,17.5)]+[(x0*(1.06+.004*k*k)+2.0*math.cos(k*1.5+i),y0*(1.08+.004*k*k)+2.0*math.sin(k*1.5+i),14-l*k/14) for k in range(15)],1.35,'hair#7a4a24' if False else 'hemp#8a5228@s1',6,smoothn=1)
for sx in(-1,1):
    e=P('A_eye'+('l' if sx<0 else 'r'),(sx*8.0,-15.4,2.4)); e.lathe([(5.0*math.sin(t),-5.0*math.cos(t)) for t in np.linspace(0,pi,20)],'PLAIN_f4f0ea_.04_0',30,cap=False); e.lathe([(0,-5.12),(1.2,-5.1),(2.75,-4.36),(2.7,-4.3)],'EMIT_5a9ac8_1',26,'y',cap=False); e.lathe([(0,-5.20),(1.15,-5.13),(1.2,-5.0)],'PLAIN_040405_.02_0',22,'y',cap=False)
    l_=P('A_lid'+('l' if sx<0 else 'r'),(sx*8.0,-15.4,2.4)); l_.grid(lambda u,v:(5.35*math.sin((u-.5)*pi*.98),-5.35*math.cos((u-.5)*pi*.98)*math.sin(.05+v*1.62),5.35*math.cos((u-.5)*pi*.98)*math.cos(.05+v*1.62)),20,12,CH,flip=True); [l_.tube([(5.4*math.sin(b),-5.4*math.cos(b),-.5*math.cos(b)),(6.4*math.sin(b),-7.3*math.cos(b),-1.1*math.cos(b))],.17,'PLAIN_2a1a12_.8_0',4) for b in np.linspace(-1.15,1.15,13)]
d=P('BODY'); 
def frock(u,v): a=u*2*pi; r=(12+4*math.sin(v*2.2)+26*max(0,v-.32)**1.1); return(r*math.cos(a)*(1+.07*math.sin(a*11)*v),(r*.72)*math.sin(a)*(1+.07*math.sin(a*11)*v),-33-92*v-2.0*math.sin(a*11)*v*v)
d.grid(frock,110,34,'cloth#5a7ab0@s1',closed_u=True,tile=20,flip=True); d.grid(lambda u,v:(lambda q:(q[0]*.97,q[1]*.97,q[2]))(frock(u,v)),110,34,'linen#d8d0c0@s1',closed_u=True,tile=30); d.grid(lambda u,v:((13+9*v)*math.cos(u*2*pi)*(1+.12*math.sin(u*2*pi*9)*v),(10+8*v)*math.sin(u*2*pi)*(1+.12*math.sin(u*2*pi*9)*v),-34-3*v),90,5,'linen#efe6d4@s1',closed_u=True,tile=30,flip=True)
for sx,(e1,h1) in((-1,((-34,-12,-58),(-26,-40,-74))),(1,((36,-4,-50),(52,-22,-30)))):
    d.grid(lambda u,v:(lambda a,r:(sx*(12+14*v),r*math.cos(a)-3*v,-40-9*v+r*math.sin(a)))(u*2*pi,8.5+3.4*math.sin(pi*v)-1.5*v),30,10,'cloth#5a7ab0@s1',closed_u=True,tile=20,flip=sx<0); S_=(sx*24,-3,-49); d.tube([S_,e1],4.0,CH,18); d.lathe([(4.6*math.sin(t),-4.6*math.cos(t)) for t in np.linspace(0,pi,12)],CH,18,c=e1); d.tube([e1,h1],3.4,CH,18); v_=(V(h1)-V(e1)).normalized(); s1=v_.orthogonal().normalized(); d.lathe([(5.0*math.sin(t),-3.6*math.cos(t)) for t in np.linspace(0,pi,12)],CH,18,c=tuple(V(h1)+v_*2.5)); [d.tube([tuple(V(h1)+v_*4+s1*(k-1.5)*2.2),tuple(V(h1)+v_*9+s1*(k-1.5)*2.7),tuple(V(h1)+v_*13.5+s1*(k-1.5)*2.4+v_.cross(s1)*2.6)],1.12,CH,9,smoothn=3) for k in range(4)]
for sx in(-1,1): d.tube([(sx*11,0,-118),(sx*13,-4,-146),(sx*15,2,-172)],6.0,'linen#efe6d4@s1',16,smoothn=2); d.lathe([(5.6*math.sin(t),-10*math.cos(t)) for t in np.linspace(0,pi,14)],'leather#2a1c18@s1',18,'y',c=(sx*15,-4,-176))
L('mousedoor'); p=P('DOOR') # a hole in the skirting board, and somebody house-proud. Opening forty wide. Face to -y, origin on the step
def arch(p,r0,r1,h,y0,y1,m): 
    pts=[(1,0)]+[(1,.5)]+[(math.cos(t),.5+0) for t in()]; f=lambda u,r:((r,h*u*4) if u<.25 else((-r,h*(1-u)*4) if u>.75 else(r*math.cos((u-.25)*2*pi),h+r*math.sin((u-.25)*2*pi)))); 
    p.grid(lambda u,v:(lambda a:(a[0],y0,a[1]))(f(u,r0+(r1-r0)*v)),60,2,m,flip=False); p.grid(lambda u,v:(lambda a:(a[0],y0+(y1-y0)*v,a[1]))(f(u,r1)),60,2,m,flip=False); p.grid(lambda u,v:(lambda a:(a[0],y0+(y1-y0)*v,a[1]))(f(u,r0)),60,2,m,flip=True)
arch(p,20,27,22,-4,3,'paint#a83a34@s1'); arch(p,20.0,21.4,22,-5,3,'paint#e8dcc0@s1'); p.box((0,-9,.8),(62,16,3.0),'planks#c9a47c@s1',.4); p.box((0,-6,56.5),(17,2.0,8),'enamel#e8e2d0@s0',.5,2); p.tube([(0,-4,53.6),(0,-15,55.5),(0,-17,53)],.6,BR,8,smoothn=3); p.lathe([(0,0),(1,0),(4.2,-4),(4.4,-5),(0,-5)],BR,20,c=(0,-17,53),cap=False); p.lathe([(0,-4.6),(2.4,-5),(2.0,-8.4),(0,-9)],'EMIT_ffcf8a_8',16,c=(0,-17,53),cap=False)
[p.tube([(sx*24+a*2,-9,2.3),(sx*24+a*3,-9.5,8+abs(a)),(sx*24+a*5,-10-a,11)],.35,'PLAIN_4a7a3a_.6_0',5) for sx in(-1,1) for a in(-1,0,1)]; [p.lathe([(0,0),(3.4,0),(4.4,5),(4.8,5.2),(4.8,6),(0,5.6)],'PLAIN_a5543a_.85_0',18,c=(sx*26,-9.5,2.2)) for sx in(-1,1)]; p.box((0,-10,2.6),(26,9,.6),'coir@s1',.1); [p.box((sx*1.6-.2,-7.15,56.5),(.9,.3,4.6),'PLAIN_1a1a24_.5_0') for sx in(-1,1)]
g=P('A_leaf',(19.4,-1,2)); g.grid(lambda u,v:(lambda x:(x-19.4,-.8,v*(20+math.sqrt(max(0,19.4**2-x*x)))))((u-.5)*38.6),24,8,'paint#2f6a5a@s1'); g.grid(lambda u,v:(lambda x:(x-19.4,.8,v*(20+math.sqrt(max(0,19.4**2-x*x)))))((u-.5)*38.6),24,8,'paint#2f6a5a@s1',flip=True); [g.box((-19.4,-1.2,z),(30,.8,w),'paint#285a4c@s1',.2) for z,w in((9,12),(26,14))]; g.lathe([(0,0),(1.6,.2),(1.9,1.4),(0,2.4)],BR,16,'y',c=(-34,-1.4,18),rot=(0,0,pi))
L('thread'); p=P('REEL') # cotton, a reel of it, and forty metres run out
p.lathe([(0,0),(12,0),(12.6,1.2),(12,2.6),(7.6,5),(7,6),(7,26),(7.6,27),(12,29.4),(12.6,30.8),(12,32),(2,32),(2,30)],W2,40); p.grid(lambda u,v:((9.4+1.2*math.sin(pi*v)+.22*math.sin(v*150))*math.cos(u*2*pi),(9.4+1.2*math.sin(pi*v)+.22*math.sin(v*150))*math.sin(u*2*pi),6+20*v),44,110,'cloth#c23a4a@s1',closed_u=True,tile=12,flip=False); p.tube([(9.8,0,14),(12,10,8),(16,22,1),(30,26,.7),(40,14,.7),(52,20,.7),(56,34,.7),(44,40,1.4),(38,32,.9),(50,24,1.6),(66,30,.7)],.42,'cloth#c23a4a@s1',7,smoothn=5); p.tube([(-30,-20,1.2),(26,-28,16)],.55,'steel#d8d8d8@s0',9)
L('bedtop'); p=P('BED') # and this is the top of it. Somebody is asleep. Origin on the frame, 840 by 600; the head is at -x
QM=['linen#e8dcc8@s1','plaid#b84a42@s1','damask#4a6a8a@s1','cloth#c8963a@s1','ticking@s1','damask#7a3a4a@s1','linen#8aa08a@s1','plaid#3a5a7a@s1','cloth#d8b8a8@s1','felt#5a4a6a@s1']
p.grid(lambda u,v:(lambda a:(420*math.copysign(abs(math.cos(a))**.35,math.cos(a)),297*math.copysign(abs(math.sin(a))**.35,math.sin(a)),2+46*v+3*math.sin(a*30)*math.sin(pi*v)))(u*2*pi),120,8,'ticking@s1',closed_u=True,tile=60)
p.grid(lambda u,v:((u-.5)*828,(v-.5)*586,47+1.0*nz(u*9,v*9,0,1.)),30,24,'linen#e8dcc8@s1',tile=44); 
def lie(x,y): # what the quilt is lying over: on its side, knees drawn up, back to you
    g=lambda cx,cy,rx,ry,h,k=2.: h*math.exp(-((abs(x-cx)/rx)**k+(abs(y-cy)/ry)**k))
    return max(g(-165,30,105,95,98,2.6),g(25,45,120,100,112,2.6),g(-60,38,150,82,74,2.4),g(95,-60,120,60,82,2.4),g(190,20,90,58,52),g(235,60,60,46,62))
BR_=2.0+math.sin(1)
def qh(x,y): e=max(0,abs(y)-300); f=max(0,x-420); w=lie(x,y); return 52+w+3.5*nz(x,y,0,.018)+1.6*nz(x,y,4,.06)+5*math.sin(x*.05+y*.03+w*.10)*min(1,w/50)*.6-0*e
def quilt(u,v):
    x=-250+(u)*760; y=(v-.5)*860; ex=max(0,x-430); ey=max(0,abs(y)-306); X_=x-ex*.92; Y_=math.copysign(abs(y)-ey*.93,y); drop=(ex+ey); pu=2.6*(1-min(1,abs(((x+250)/38+.5)%1-.5)*7))+2.6*(1-min(1,abs((y/38+.5)%1-.5)*7)); return(X_+4*math.sin(y*.05)*min(1,drop/40),Y_+math.copysign(5*math.sin(x*.055)*min(1,ey/40),y),qh(min(x,430),max(-306,min(306,y)))-drop*1.0-pu)
nu_,nv_=100,114; random.seed(21); PT={}; 
p.grid(quilt,nu_,nv_,QM[0],tile=44,mfn=lambda i,j:PT.setdefault((int(i*20),int(j*22.6)),QM[random.randrange(len(QM))]))
p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]-1.5))(quilt(u,v)),nu_,nv_,'linen#b8a890@s0',flip=True,tile=44); p.grid(lambda u,v:(lambda q:(q[0]-30*v-6*math.sin(q[1]*.04)*v,q[1],q[2]+(9+3*math.sin(q[1]*.05))*math.sin(v*pi*.9)))(quilt(0,.10+.80*u)),90,6,'linen#efe6d4@s1',tile=44,flip=True)
def pil(u,v): a=(u-.5)*2; b=(v-.5)*2; k=(1-abs(a)**4)**.5*(1-abs(b)**4)**.5; d=26*math.exp(-((a+.05)/.55)**2-((b-.1)/.35)**2); return(-338+78*b*(1-.10*a*a),20+215*a*(1-.08*b*b),58+(52*k-d*k)+2*nz(a*3,b*3,0,1.))
p.grid(pil,50,28,'linen#e4d8c0@s1',tile=44,flip=False); p.grid(lambda u,v:(lambda q:(q[0],q[1],58-.35*(q[2]-58)))(pil(u,v)),50,28,'linen#e4d8c0@s1',tile=44,flip=True)
# the back of a head, and all its hair
flesh(p,lambda x,y,z:ell(x,y,z,(-330,32,118),(34,46,40))+2.2*np.sin(np.arctan2(y-32,z-118)*24+x*.10),(-372,-22,70),(-286,86,166),3.4,'hemp#2a1a10@s0',5000,tile=30)
q=P('A_hair')
for i in range(74):
    a=rg.uniform(-1.5,1.5); y0=32+44*math.sin(a); z0=118+38*math.cos(a)*rg.uniform(.5,1); l=rg.uniform(.6,1.0); far=rg.random()<.55; pts=[(-338,y0*.8+6,z0),(-364,y0+rg.uniform(-9,9),max(98,z0-6)),(-395,y0*1.4+rg.uniform(-26,26),96),(-426,y0*1.9+rg.uniform(-40,40),82)]
    if far: pts+=[(-446-rg.uniform(0,10),pts[-1][1]*1.05,50),(-452-rg.uniform(0,16),pts[-1][1]*1.05+rg.uniform(-8,8),-20-60*l),(-450-rg.uniform(0,16),pts[-1][1]*1.05+rg.uniform(-14,14),-60-110*l)]
    q.tube(pts,rg.uniform(1.6,3.2),'hemp#2a1a10@s0',5,smoothn=4)
# brass rails at the head, lower ones at the foot
for x,h in((-462,250),(462,150)):
    [(p.tube([(x,sy*300,-90),(x,sy*300,h)],10,BR,18), p.lathe([(10,0),(14,3),(12,9),(16,18),(15,26),(8,33),(0,35)],BR,22,c=(x,sy*300,h))) for sy in(-1,1)]; p.tube([(x,-300,h-14),(x,-180,h+22),(x,0,h+34),(x,180,h+22),(x,300,h-14)],7,BR,14,smoothn=6); p.tube([(x,-300,40),(x,300,40)],6,BR,12); [p.tube([(x,y,40),(x,y,h-14+48*(1-(y/300)**2)**.8*.98)],3.6,BR,10) for y in range(-240,241,60)]; [p.lathe([(0,-9),(6,-6),(8,0),(6,6),(0,9)],BR,14,c=(x,y,h*.55)) for y in range(-240,241,60)]
L('hand'); p=P('A_arm') # it has come out from under the quilt and hangs down. Origin at the edge of the bed, by the elbow
SKN='PLAIN_d8a890_.55_0'
def han(x,y,z):
    d=seg3(x,y,z,(0,18,8),(0,-2,-58),15,10.5); d=smin(d,ell(x,y,z,(0,-3,-78),(15.5,8.2,18)),7)
    for i,(fx,l) in enumerate([(-10.5,.86),(-3.6,1.0),(3.6,.95),(10.4,.76)]):
        b=(fx,-3.5,-92+abs(fx)*.25); m=(fx*1.18,-6-2.5*i*.3,-92-19*l); e=(fx*1.22,-13-i*1.5,-92-33*l); t=(fx*1.2,-22-i*2,-92-40*l); d=smin(d,seg3(x,y,z,b,m,4.6,4.1),2.6); d=smin(d,seg3(x,y,z,m,e,4.15,3.7),1.2); d=smin(d,seg3(x,y,z,e,t,3.7,3.1),1.2); d=smin(d,ell(x,y,z,m,(4.5,4.5,4.0)),1.0)
    d=smin(d,seg3(x,y,z,(-12,-3,-70),(-23,-10,-86),6.2,5.0),4); d=smin(d,seg3(x,y,z,(-23,-10,-86),(-26,-17,-100),4.8,3.8),1.4)
    cr=0
    for (cx,cy,cz) in((0,-6,-111),(0,-13,-125)): cr=cr+.35*np.exp(-((z-cz)/.8)**2)
    return d+cr*(y<-2)+.22*sn(x*.35,y*.35,z*.35,1.,2)+.30*np.sin(x*1.1+z*.2)*np.exp(-((z+96)/9)**2)*(y>-2)
flesh(p,han,(-34,-34,-142),(24,36,12),1.05,SKN,26000,tile=20)
for i,(fx,l) in enumerate([(-10.5,.86),(-3.6,1.0),(3.6,.95),(10.4,.76)]): t=V((fx*1.2,-22-i*2,-92-40*l)); e_=V((fx*1.22,-13-i*1.5,-92-33*l)); dr=(t-e_).normalized(); nr=dr.cross(V((1,0,0))).normalized(); nr=nr if nr.z<0 else -nr; p.grid(lambda u,v:tuple(t+dr*(-3.2+7.6*v)+V((1,0,0))*((u-.5)*5.0*(1-.25*v))+nr*(2.6+.9*math.cos((u-.5)*2.4)-.5*v*v)),8,8,'PLAIN_f0d8c8_.18_0'); p.grid(lambda u,v:tuple(t+dr*(-3.2+7.6*v)+V((1,0,0))*((u-.5)*5.0*(1-.25*v))+nr*(2.3+.9*math.cos((u-.5)*2.4)-.5*v*v)),8,8,'PLAIN_f0d8c8_.18_0',flip=True)
def slv(u,v): a=u*2*pi; r=17+5*v+1.6*math.sin(a*9+v*4)+(3.5*math.sin(a*14) if v>.86 else 0); return(r*math.cos(a),24-24*v+r*math.sin(a)*.92,16-46*v+.3*r*math.sin(a))
p.grid(slv,90,20,'linen#a8b8d0@s0',closed_u=True,tile=30,flip=False); p.grid(lambda u,v:(lambda q:(q[0]*.96,q[1]*.98,q[2]))(slv(u,v)),90,20,'linen#8898b0@s0',closed_u=True,tile=30,flip=True); p.torus((0,3.5,-22),20.6,.9,'cloth#a8323a@s0',40,8,rot=(.3,0,0))
ANG.update(bedtop=(.35,-.95,.55),hand=(-.5,-1.0,.05),slats=(.2,-.35,-.62),valance=(.3,-1.0,.1),doll=(.35,-1.1,.05),slippers=(-.5,.85,.75),mousedoor=(.35,-1.1,.12),trap=(.8,-.8,.6),oddments=(.3,-.8,.8))
finish('fields3',4,16,20.0)
