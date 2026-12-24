"""What stands in the Candle Works, the Tannery, the Dovecote and the Ice House. fields2.py [NAME] [look]"""
from bigkit import *
SP[0]=1500
for k in TILE: TILE[k]*=3.4
rg=random.Random(7); W1='drowned@s2'; W2='planks#c9b48c@s2'; IR='rustmetal@s2'; DK='darkmetal@s2'; SV='steel#c9c2ae@s1'; BR='brass@s1'; WX='PLAIN_e6d6a8_.34_0'; WX2='PLAIN_d8c08a_.38_0'
def ring(p,z,r,t,m,k=40): p.torus((0,0,z),r,t,m,k,10)
def flame(p,c,h): # a teardrop; the runtime makes it lean
    p.lathe([(0,0),(h*.13,h*.10),(h*.17,h*.24),(h*.12,h*.52),(h*.045,h*.80),(0,h)],'EMIT_ffb45a_9',18,c=c,cap=False); p.lathe([(0,h*.02),(h*.06,h*.08),(h*.05,h*.22),(0,h*.34)],'EMIT_7ab8ff_5',12,c=(c[0],c[1],c[2]-h*.01),cap=False)
def candle(p,c,r,h,seed=0): # wax, with what has run down it
    x0,y0,z0=c; q=random.Random(seed); D=[(q.uniform(0,2*pi),q.uniform(.25,1.0),q.uniform(.10,.22)) for _ in range(11)]
    def f(u,v):
        a=u*2*pi; z=h*(1-v); g=0
        for b,l,w in D: d=abs((a-b+pi)%(2*pi)-pi); t=(h-z)/(h*l); g+=(math.exp(-(d/w)**2)*(.26 if t<1 else 0)*(1+.5*math.exp(-((t-.92)/.08)**2)) if t<1.0 else .26*math.exp(-(d/w)**2)*max(0,1-(t-1)*14))
        lip=.10*math.exp(-(v/.03)**2); rr=r*(1+g+lip+.02*math.sin(a*3+z)); return(x0+rr*math.cos(a),y0+rr*math.sin(a),z0+z-.5*r*.0)
    p.grid(f,72,44,WX,closed_u=True); p.grid(lambda u,v:(x0+r*1.12*(1-v)*math.cos(u*2*pi),y0+r*1.12*(1-v)*math.sin(u*2*pi),z0+h-r*.75*(1-(1-v)**4)),40,8,WX2,closed_u=True); p.tube([(x0,y0,z0+h-r*.8),(x0+.1*r,y0,z0+h+r*.1),(x0+.05*r,y0+.12*r,z0+h+r*.8)],r*.09,'PLAIN_1a1410_.9_0',8)
# ================================================================ the Candle Works
L('candelabrum'); p=P('STAND') # two hundred and ten metres, five lights. What burns on it is alive, and leans towards you
prof=[(0,0),(46,0),(47,2),(45,4.5),(38,6),(36,8.5),(39,10.5),(37,13),(24,17),(13,24),(8.5,31),(7.5,34),(11,36),(12.5,39),(11,42),(7,44),(5.6,50),(6.6,62),(9.6,74),(10.2,80),(8.0,87),(5.2,92),(8.5,94),(9.4,97),(8.5,100),(5.0,102),(4.2,112),(5.6,126),(7.2,132),(6.4,138),(4.4,142),(7.6,144),(8.2,146.5),(7.4,149),(0,149)]
p.lathe(prof,SV,56); [p.torus((0,0,z),r,t,BR,56,10) for z,r,t in((4.6,45.2,.9),(39,12.6,.7),(97,9.5,.7),(146.5,8.3,.6))]
for i in range(20): a=i*pi/10; p.tube([(37.5*math.cos(a),37.5*math.sin(a),13.2),(25*math.cos(a),25*math.sin(a),17.6),(13.6*math.cos(a),13.6*math.sin(a),24.6),(8.9*math.cos(a),8.9*math.sin(a),31)],.75,SV,7,smoothn=3)
def cup(p,c,k=1.0): x,y,z=c; p.lathe([(0,0),(2.2*k,0),(2.6*k,1.6*k),(1.9*k,3.2*k),(4.2*k,5.0*k),(12.5*k,6.6*k),(13.2*k,8.0*k),(12.4*k,8.2*k),(5.4*k,6.6*k),(5.2*k,11.5*k),(5.9*k,12*k),(5.2*k,12.6*k),(4.4*k,12.4*k),(4.4*k,7.2*k),(0,7.2*k)],SV,40,c=c); [p.lathe([(0,0),(.55*k,-1.2*k),(.8*k,-2.8*k),(0,-4*k)],WX,9,c=(x+12.6*k*math.cos(b),y+12.6*k*math.sin(b),z+6.6*k),cap=False) for b in(.3+x,1.9+x,2.4+x,4.4+x)]
TOP=[]
cup(p,(0,0,148),1.15); candle(p,(0,0,156.5),4.9,40,1); TOP.append((0,0,198.5,15))
for i in range(4):
    a=i*pi/2+pi/4; ca,sa=math.cos(a),math.sin(a); L1=(62,56,60,58)[i]; H1=(112,104,118,96)[i]; Q=lambda r,z:(r*ca,r*sa,z)
    p.tube([Q(5,96),Q(18,84),Q(36,78),Q(52,86),Q(L1,H1-10),Q(L1,H1)],2.3,SV,14,smoothn=8); p.tube([Q(8,99),Q(20,104),Q(27,97),Q(24,90),Q(19,93)],1.1,SV,10,smoothn=6); p.tube([Q(46,83),Q(42,92),Q(35,92),Q(34,87),Q(38,86)],1.0,SV,10,smoothn=6); [p.lathe([(0,2.4),(2.0,1.2),(2.4,0),(2.0,-1.2),(0,-2.4)],BR,16,c=Q(r,z)) for r,z in((36,78),)]
    cup(p,Q(L1,H1)); h=(34,22,40,13)[i]; candle(p,Q(L1,H1+7.2),4.3,h,i+2); TOP.append((*Q(L1,H1+7.2)[:2],H1+7.2+h+2,12+i%2*2))
[flame(P('A_flame%d'%i,(x,y,z)),(0,0,0),h) for i,(x,y,z,h) in enumerate(TOP)]
L('snuffer'); p=P('SNUFFER') # put down in a hurry. Its bell lies on its rim, tilted: there is room underneath
with p.at(0,0,9.0,rx=0,ry=.62): p.lathe([(0,27),(1.4,26.8),(1.9,25.4),(1.2,24),(2.2,22.5),(6.0,17),(9.6,9),(12.2,2),(13.4,-.6),(13.0,-1.2),(11.6,1.6),(9.0,8.6),(5.2,16),(1.2,21),(0,21.4)],BR,48); [p.torus((0,0,z),r,.35,BR,48,8) for z,r in((2.4,12.3),(9.4,9.7),(17.2,6.1))]
p.tube([(-14.5,0,23),(-24,3,26),(-40,8,20),(-58,14,9),(-70,18,3.4)],1.25,BR,12,smoothn=7); p.torus((-73.5,19.2,2.6),3.6,.95,BR,30,10,rot=(.1,0,.2)); [p.torus((x,y,z),1.6,.5,BR,18,8,'x',rot=(0,.3,.25)) for x,y,z in((-24.4,3.1,25.9),(-40,8,20))]
L('matches'); p=P('BOX') # fifty metres. Contents: 40. There are thirty-nine
p.box((0,0,.4),(52,32,.6),'planks#b89c70@s1',.05); [p.box((0,sy*16,6.5),(52,.6,12.6),'planks#b89c70@s1',.05) for sy in(-1,1)]; [p.box((sx*26,0,6.5),(.6,32,12.6),'planks#b89c70@s1',.05) for sx in(-1,1)]; p.box((0,-16.35,6.5),(48,.2,9.5),'crust#4a2c26@s1',.03)
with p.at(-36,0,0): [p.box((0,0,z),(54,34.4,.6),'paint#d2a23a@s1',.06) for z in(-.0+.35,14.1)]; [p.box((0,sy*17.2,7.2),(54,.6,14.2),'paint#d2a23a@s1',.06) for sy in(-1,1)]; p.box((0,-17.62,7.2),(50,.2,9),'crust#4a2c26@s1',.03)
D=P('DECAL_l',(-36,0,14.45)); D.box((0,0,.06),(46,27,.04),'paint#8a1f24@s1',.0); D.box((0,0,.10),(43,24,.04),'paint#efe0b8@s0',.0); D.poly([(0,8.6),(5.6,1.0),(4.2,-5.6),(0,-7.6),(-4.2,-5.6),(-5.6,1.0)],'paint#d8641e@s0',.10); D.poly([(0,3.4),(2.8,-1.0),(2.1,-4.6),(0,-6),(-2.1,-4.6),(-2.8,-1.0)],'paint#f2c84a@s0',.16); [D.poly([(sx*14+5.4*math.cos(k*pi/8+.2*(k%2)),5.4*math.sin(k*pi/8)) if k%2 else(sx*14+2.4*math.cos(k*pi/8),2.4*math.sin(k*pi/8)) for k in range(16)],'paint#8a1f24@s0',.10) for sx in(-1,1)]
m_=P('MATCHES')
def match(p,a,b,burnt=0,r=1.05): a,b=V(a),V(b); d=(b-a).normalized(); beam(p,a,b,r*1.7,r*1.7,'planks#d8c090@s1',a.x,10,wob=.01); h='PLAIN_a8281e_.8_0' if not burnt else 'PLAIN_14110f_.95_0'; q=[V((0,0,1)).rotation_difference(d)][0]; X_=q.to_euler(); p.lathe([(0,-3.2),(r*1.25,-2.6),(r*1.6,-.4),(r*1.45,1.4),(r*.8,2.4),(0,2.7)],h,16,c=tuple(b),rot=tuple(X_))
for i in range(30): y=-14+(i%11)*2.8+rg.uniform(-.4,.4); z=1.8+2.3*(i//11); x=rg.uniform(-2,2); match(m_,(-22+x,y,z),(19+x,y+rg.uniform(-.7,.7),z+rg.uniform(-.1,.4)))
match(m_,(38,-26,1.2),(66,4,1.6)); match(m_,(24,-38,1.2),(60,-44,1.4)); match(m_,(-10,-34,1.0),(6,-22,15.5)); 
k=P('SPENT',(80,-26,0)); k.tube([(0,0,1),(12,3,1.4),(22,9,2.4),(28,17,5.2),(29,24,10)],.92,'PLAIN_1a1512_.95_0',8,smoothn=5); k.lathe([(0,-2.6),(1.5,-1.6),(1.7,0),(1.1,1.5),(0,2)],'EMIT_ff5a1a_4',14,c=(29,25,11),cap=False)
# ================================================================ the Tannery
def hidef(p,W_,H_,m,seed,drape=True): # the skin of something with four legs and no name
    q=random.Random(seed); K=[(0,1.0),(.06,.62),(.10,.34),(.16,.40),(.22,.98),(.27,1.0),(.32,.60),(.40,.50),(.55,.52),(.66,.58),(.74,.66),(.80,1.02),(.86,.98),(.90,.42),(.95,.16),(1.0,.05)]
    def wd(t):
        for (a,x),(b,y) in zip(K,K[1:]):
            if t<=b: k=(t-a)/(b-a); k=k*k*(3-2*k); return x+(y-x)*k
        return .05
    F=lambda u,v:(lambda t,s:(s*W_/2*(wd(t) if t>.03 else 1.0)*(1+.05*math.sin(t*31+seed)),1.9*math.sin(s*3.4+seed)*t+1.1*math.sin(s*8+t*7)*t+2.2*math.sin(t*4+seed)*t,-H_*t-1.6*math.sin(s*5+seed)*max(0,t-.8)*5))(v,2*u-1)
    p.grid(F,34,60,m,tile=16); p.grid(lambda u,v:(lambda a:(a[0],a[1]+.45,a[2]))(F(u,v)),34,60,'leather#8a5a4a@s1',flip=True,tile=16)
L('hides'); p=P('RACK') # seventy metres of rack, and four skins on it. They sway when nothing moves
for x in(-44,0,44): [beam(p,(x,sy*17,-1),(x+rg.uniform(-1,1),sy*1.2,72),2.6,2.6,W1,x+sy,14) for sy in(-1,1)]; beam(p,(x,-10.5,28),(x,10.5,28),1.7,2.0,W1,x,8); p.tube([(x-2.0,-2,69),(x+2,0,71),(x-2,2,69),(x+1,0,67.4),(x-2,-2,69)],.42,'hemp@s1',6)
beam(p,(-58,0,71),(58,0,71.6),2.8,2.8,W1,9,30); [p.torus((x,0,71.2),2.0,.34,IR,16,8,'x') for x in(-52,-38,-31,-8,8,15,32,39,53)]
for i,(x,w,h,m) in enumerate([(-22.5,31,56,'leather#a8483a@s1'),(21,35,60,'leather#c2705a@s1')]): q=P('A_hide%d'%i,(x,0,69.4)); hidef(q,w,h,m,i*3+1); [q.tube([(-w/2+w*j/8,0,.2),(-w/2+w*j/8,.3,1.8),(-w/2+w*j/8,0,2.9)],.22,'hemp@s1',5) for j in range(9)]
q=P('A_hide2',(-52,0,69.2)); hidef(q,11,38,'leather#6a3a34@s1',11); q=P('A_hide3',(51,0,69.4)); hidef(q,12,44,'leather#d89a7a@s1',17)
L('herse'); p=P('FRAME') # a skin laced out to dry in a frame. You can see light through it
[beam(p,(sx*30,0,0),(sx*30,-9,62),2.6,2.2,W1,sx,16) for sx in(-1,1)]; [beam(p,(-33,-9*z/62,z),(33,-9*z/62,z),2.4,2.0,W1,z,16) for z in(4,59)]; [beam(p,(sx*22,-8,55),(sx*22,-34,0),1.7,1.7,W1,sx+5,10) for sx in(-1,1)]
def taut(u,v): a=u*2*pi; e=1+.10*abs(math.sin(a*10))**.6; r=v*e; x=23.5*r*math.copysign(abs(math.cos(a))**.72,math.cos(a)); z=31.5+22.5*r*math.copysign(abs(math.sin(a))**.72,math.sin(a)); return(x,-9*z/62-.6+.8*math.sin(x*.2+z*.13)*(1-v),z)
q=P('A_skin'); q.grid(taut,120,18,'leather#e0a07a@s0',closed_u=True,tile=20); q.grid(lambda u,v:(lambda t:(t[0],t[1]+.3,t[2]))(taut(u,v)),120,18,'leather#c86a50@s0',closed_u=True,flip=True,tile=20)
for i in range(20): a=(i+.5)*pi/10; t=taut((i+.5)/20,1); x=29*max(-1,min(1,1.25*math.cos(a))); z=31.5+26.5*max(-1,min(1,1.25*math.sin(a))); p.tube([t,(x,-9*z/62,z)],.24,'hemp@s1',5)
L('knife'); p=P('KNIFE') # a two-handled scraper, seventy metres, standing in a beam
beam(p,(-34,0,5),(34,3,6),12,10,W1,3,26); beam(p,(-20,-18,1.6),(14,16,2.0),3,3,W1,4,10)
def kn(u,v): a=(u-.5)*1.5; Rr=48; x=Rr*math.sin(a); z=62-Rr*math.cos(a)+48; return(z*.0+x,0,52+Rr*(1-math.cos(a))*1.0-13.5*v*(math.cos(a))**.4-.25*math.sin(u*60)*v**5)
with p.at(4,0,-19,rx=0,ry=.5): 
    for s_ in(-1,1): p.grid(lambda u,v:(lambda q:(q[0],s_*.75*(1-v)**.7,q[2]))(kn(u,v)),70,10,'steel#a89a8c@s0',flip=s_>0)
    p.tube([(lambda q:(q[0],0,q[2]))(kn(i/40,0)) for i in range(41)],.9,'steel#a89a8c@s0',9)
    for s_ in(-1,1): e=V(kn(.5+.5*s_,.3)); d=V((s_*.74,0,.67)); a=e+d*18; p.tube([tuple(e-d*2),tuple(e+d*3)],.9,IR,9); X_=V((0,0,1)).rotation_difference(d).to_euler(); p.lathe([(0,0),(1.8,.2),(2.0,1.2),(1.6,2.4),(2.3,8),(2.5,12),(1.9,16),(0,17)],W2,20,c=tuple(e+d*2.4),rot=tuple(X_))
L('pole'); p=P('POLE') # what the vats are stirred with, left leaning on the rim
beam(p,(0,-24,-12),(4,16,58),1.9,1.9,W1,2,18); q_=[V((0,-24,-12)),V((4,16,58))]; d=(q_[1]-q_[0]).normalized(); p.box(tuple(q_[0]+d*3),(15,1.6,11),W1,.3,1,rot=(-.52,0,0)); p.tube([(4,15.6,54),(6,18,50),(10,21,38),(12,22,20)],.5,'hemp@s1',7,smoothn=4)
# ================================================================ the Dovecote
L('potence'); p=P('A_mast') # a post five hundred and forty metres tall that turns, and the ladders it carries round the walls
H=532; p.lathe([(0,0),(9.5,0),(9.5,3),(4.2,8),(4.6,14),(5.4,16),(5.4,20),(4.4,24),(4.4,H-14),(6.0,H-10),(6.0,H-4),(3,H),(0,H)],W1,20); [p.lathe([(4.5,0),(5.5,0),(5.5,3.4),(4.5,3.4)],IR,22,c=(0,0,z)) for z in range(40,520,48)]
for s_ in(-1,1):
    for z in range(46,520,96): beam(p,(0,0,z),(s_*112,0,z+2),2.6,3.4,W1,z+s_,14); beam(p,(0,0,z-34),(s_*70,0,z-.5),1.9,2.2,W1,z+s_+3,10); beam(p,(0,0,z+36),(s_*92,0,z+3),1.5,1.7,W1,z+s_+5,10)
    [beam(p,(s_*114,sy*7,18),(s_*114,sy*7,516),1.7,2.2,W1,s_+sy,60,wob=.02) for sy in(-1,1)]; [p.tube([(s_*114,-7.4,z),(s_*114,7.4,z+rg.uniform(-.7,.7))],.62,W1,7) for z in range(24,512,8) if rg.random()>.10]
    p.tube([(s_*96,0,46+96*2),(s_*96,0,46+96*2-44)],.4,'hemp@s1',6); p.lathe([(0,0),(5,.4),(7.5,5),(7.8,9),(7.2,9),(6.8,5.2),(4.6,1.2),(0,.9)],'wicker@s1',26,c=(s_*96,0,46+96*2-56)); [p.tube([(s_*96+7.5*math.cos(a),7.5*math.sin(a),46+96*2-47),(s_*96,0,46+96*2-34)],.22,'hemp@s1',5) for a in(0,1.57,3.14,4.71)]; [p.lathe([(0,-3),(1.9,-1.6),(2.3,.4),(1.6,2.4),(0,3.2)],'PLAIN_efe6d6_.4_0',16,c=(s_*96+3*math.cos(a),3*math.sin(a),46+96*2-51.5),rot=(a,.6,0)) for a in(.5,2.4,4.4)]
L('egg'); p=P('EGG'); p.lathe([(6.4*math.sin(t)*(1+.12*math.cos(t)),-8.6*math.cos(t)+8.4) for t in np.linspace(0,pi,24)],'PLAIN_ece2d2_.35_0',36); [p.tube([(9*math.cos(a+j*.4),9*math.sin(a+j*.4),.6+.5*math.sin(j*2+i)) for j in range(6)],.42,'hemp@s1',5) for i,a in enumerate([k*.7 for k in range(9)])]
L('peeper'); p=P('BIRD') # someone at the window. White, round, with a doubtful face
def dove(x,y,z):
    b=ell(x,y,z,(0,3,5.2),(6.2,7.4,5.8)); h_=ell(x,y,z,(0,-3.4,11.6),(4.4,4.2,4.2)); d=smin(b,h_,2.6); w=ell(np.abs(x),y,z,(5.6,4.6,5.6),(1.7,6.8,4.2)); d=smin(d,w,.5);  return d+.10*np.sin(z*3.2+np.sin(np.arctan2(y,x)*9)*1.2)*(y>-5.5)-.16*sn(x*.6,y*.6,z*.6,1.,2)
flesh(p,dove,(-8.4,-11.4,-1.2),(8.4,12,16.6),.30,'PLAIN_e9e6ee_.7_0',15000,tile=6,mfn=lambda c,n:'PLAIN_e9e6ee_.7_0')
flesh(p,lambda x,y,z:smin(ell(x,y,z,(0,-7.6,10.9-0),(.95+.0*y,2.7,.9)),ell(x,y,z,(0,-9.6,10.1),(.55,1.0,.9)),.6),(-2,-11.6,8),(2,-4,13),.14,'PLAIN_3a2c30_.3_0',1400); [p.lathe([(1.0*math.sin(t),-.8*math.cos(t)) for t in np.linspace(0,pi,10)],'PLAIN_f4e0de_.7_0',14,c=(sx*.62,-7.1,11.85)) for sx in(-1,1)]
[p.grid(lambda u,v,sx=sx,i=i:(sx*(7.0+.35*math.sin(pi*v)+.10*i),-1.2+11.5*v+i*.5,9.6-1.35*i-1.6*v*v+(u-.5)*1.5*(1-.7*v**3)),4,12,'PLAIN_%s_.7_0'%('b8a8c8' if i%2 else 'd8d0e4'),flip=sx<0) for sx in(-1,1) for i in range(5)]
for sx in(-1,1): e=P('A_eye'+('l' if sx<0 else 'r'),(sx*3.0,-5.7,12.8)); e.lathe([(1.45*math.sin(t),-1.45*math.cos(t)) for t in np.linspace(0,pi,14)],'EMIT_ff9a3a_2',22,'y',cap=False); e.lathe([(.62*math.sin(t),-.62*math.cos(t)*.5) for t in np.linspace(0,pi,10)],'PLAIN_050406_.05_0',16,'y',c=(sx*.35,-1.15,0),cap=False)
# ================================================================ the Ice House
L('block'); s=P('ICE_shell',(0,0,64)) # one hundred and twenty-eight metres each way, sawn from a pond that is not on any map
def cube(f):
    def g(u,v):
        a,b=(u-.5)*2,(v-.5)*2; q=[(1,a,b),(-1,-a,b),(-a,1,b),(a,-1,b),(a,b,1),(-a,b,-1)][f]; r=V(q); n=(abs(r.x)**11+abs(r.y)**11+abs(r.z)**11)**(1/11); w=r/n*64; k=1.3*nz(w.x,w.y,w.z,.028)+.45*nz(w.x,w.y,w.z,.10); saw=.35*math.sin(w.z*1.1+w.x*.12) if f<4 else 0; m=1+(k+saw)/64-(.02*max(0,abs(nz(w.x,w.y,w.z,.05,3))-.35)); return tuple(w*m)
    return g
[s.grid(cube(f),40,40,'ICE_c8ecff',tile=40) for f in range(6)]
c=P('CRACKS',(0,0,64))
for i in range(15):
    q=random.Random(i+3); x=V((q.uniform(-1,1),q.uniform(-1,1),q.uniform(-1,1))); x=x/max(map(abs,x))*q.uniform(46,60); n_=V((q.uniform(-1,1),q.uniform(-1,1),q.uniform(-1,1))).normalized(); t1=n_.orthogonal().normalized(); t2=n_.cross(t1); w,h=q.uniform(9,30),q.uniform(7,22)
    c.grid(lambda u,v:(lambda p_:tuple(max(-62,min(62,k)) for k in p_))(x+t1*((u-.5)*w*(1-.6*abs(2*v-1)))+t2*((v-.5)*h)+n_*(4*nz(u*3,v*3,i,1.))),12,10,'ICEV_d8f4ff')
for i in range(130): q=random.Random(i+90); c.lathe([(0,-1),(.8,-.6),(1,0),(.8,.6),(0,1)],'ICEV_f0fcff',6,c=(q.uniform(-56,56),q.uniform(-56,56),q.uniform(-58,40)),cap=False,rot=(q.random()*3,q.random()*3,0))
b=P('SLEEPER',(0,0,60)) # curled up, knees to chin, all of it. It is not dead, and it knows where you are
def limb(x,y,z,P_,k): d=None; [None]; 
T_=[(-6,30,-10,18),(12,36,2,20),(28,24,14,21),(34,2,18,20),(24,-18,18,17),(8,-28,16,14)] # the spine, a great C
def seg(x,y,z,a,b_,ra,rb): a=np.array(a,float); b_=np.array(b_,float); d=b_-a; L2=d@d; t=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1]+(z-a[2])*d[2])/L2,0,1); return np.sqrt((x-a[0]-d[0]*t)**2+(y-a[1]-d[1]*t)**2+(z-a[2]-d[2]*t)**2)-(ra+(rb-ra)*t)
def slp(x,y,z):
    d=1e9*np.ones_like(x)
    SP_=[(40,-6,-28,13),(44,14,-14,19),(38,30,4,22),(18,38,16,21),(-6,34,22,18),(-24,20,20,14)]
    for a,b_ in zip(SP_,SP_[1:]): d=smin(d,seg(x,y,z,a[:3],b_[:3],a[3],b_[3]),6)
    hd=ell(x,y,z,(-32,-4,8),(18,21,16)); d=smin(d,hd,9); d=smin(d,ell(x,y,z,(-30,-24,-1),(11,15,8.5)),7) # the head, and a long muzzle tucked down
    d=smin(d,seg(x,y,z,(30,-4,-34),(-8,-30,-38),13,9),6); d=smin(d,seg(x,y,z,(-8,-30,-38),(20,-40,-46),9,6),4) # hind leg, drawn up
    d=smin(d,seg(x,y,z,(-10,24,2),(4,-8,-18),9,7),6); d=smin(d,seg(x,y,z,(4,-8,-18),(-24,-34,-22),7,5),4); [None]
    for i in range(4): d=smin(d,seg(x,y,z,(-24,-34,-22),(-40+i*4.4,-41-i*1.5,-24-i*3.4),3.2,1.6),2)
    for t in range(9): a=.2+t*.55; r=46-t*1.6; d=smin(d,seg(x,y,z,(r*math.cos(a+3.6),r*math.sin(a+3.6)*.95,-44+t*.6),(r*math.cos(a+4.15),r*math.sin(a+4.15)*.95,-44+t*.6+.6),8.5-t*.75,8.0-t*.75),3) # tail, all the way round
    d=smin(d,seg(x,y,z,(-28,10,20),(-14,24,34),5,1.5),4); d=smin(d,seg(x,y,z,(-38,8,18),(-30,26,30),4.5,1.2),4)
    er=np.sqrt((x+46.5)**2+(y+9)**2+(z-11)**2)-5.2; d=smax(d,-er,2.2); fold=.7*np.sin((np.abs(y)+z*.7)*.55+x*.3)*np.exp(-np.maximum(d,0)*.2); return d+fold*.6-.8*sn(x*.09,y*.09,z*.09,1.,4)
flesh(b,slp,(-60,-60,-58),(62,62,46),1.25,'PLAIN_4a6472_.55_0',26000,tile=30,mfn=lambda c,n:'PLAIN_7a94a0_.5_0' if c[2]<-14 and n[2]<-.2 or(c[1]<-20 and c[2]<2) else('PLAIN_35505e_.6_0' if math.sin((c[0]+c[1])*.35)>.55 and c[2]>6 else 'PLAIN_4a6472_.55_0'))
e=P('A_eye',(-46.0,-9,71)); e.lathe([(5.0*math.sin(t),-5.0*math.cos(t)) for t in np.linspace(0,pi,22)],'EMIT_ffd27a_2',34,'x',cap=False); e.lathe([(0,0),(1,0)],'PLAIN_020304_.02_0',20,'x',cap=False,c=(-5.06,0,0)) if False else e.box((-4.9,0,0),(.5,1.1,7.0),'PLAIN_020304_.02_0',.2,2)
l_=P('A_lid',(-46.0,-9,71)); l_.grid(lambda u,v:(-5.35*math.sin(.02+v*1.55)*abs(math.cos((u-.5)*pi))**.9,5.35*math.sin((u-.5)*pi),5.35*math.cos(.02+v*1.55)*abs(math.cos((u-.5)*pi))**.9),20,14,'PLAIN_35505e_.55_0'); l_.grid(lambda u,v:(-5.25*math.sin(.02+v*1.55)*abs(math.cos((u-.5)*pi))**.9,5.25*math.sin((u-.5)*pi),5.25*math.cos(.02+v*1.55)*abs(math.cos((u-.5)*pi))**.9),20,14,'PLAIN_35505e_.55_0',flip=True)
L('tongs'); p=P('TONGS') # ninety metres of iron, still holding on to a corner
for s_ in(-1,1):
    p.tube([(s_*2,0,44),(s_*16,0,38),(s_*25,0,24),(s_*24,0,8),(s_*16,0,-2),(s_*9,0,-3)],1.9,IR,12,smoothn=7); p.lathe([(0,0),(1.9,0),(.1,8)],IR,12,'x',c=(s_*9.5,0,-3),rot=(0,0,0 if s_<0 else pi)); p.tube([(s_*-2,0,44),(s_*-12,0,60),(s_*-10,0,82),(s_*-3,0,88)],1.6,IR,12,smoothn=6)
p.cyl((0,0,44),3.4,6.4,DK,20,'y',bev=.4); p.tube([(-3,0,88),(0,0,90.5),(3,0,88)],1.7,IR,12,smoothn=4); p.tube([(0,0,91),(0,0,140)],.9,'hemp@s1',8)
ANG.update(block=(-1.0,-.55,.22),potence=(.6,-.9,.05),peeper=(-.35,-1.1,.1),candelabrum=(.6,-1.0,.12),hides=(.35,-1.0,.05),herse=(.4,-1.05,.05),snuffer=(.5,-1.0,.4),matches=(.35,-.9,.6))
finish('fields2',4,18,14.0)
