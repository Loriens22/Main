"""The Fairground. It closed for the season a long time ago and has not been told. fields4.py [NAME] [look]"""
from bigkit import *
SP[0]=900
for k in TILE: TILE[k]*=3.0
rg=random.Random(9); W1='drowned@s2'; W2='planks#c9a47c@s2'; IR='rustmetal@s2'; DK='darkmetal@s2'; BR='brass@s1'; CR='paint#ece2c6@s2'; RD='paint#b8322c@s2'; GN='paint#2f6e5e@s2'; BL='paint#2f5490@s2'; GD='PLAIN_c89a3a_.35_.5'
BU=('EMIT_ffc870_2.6','EMIT_ff7a58_2.6','EMIT_ffe6b0_2.6')
def bulb(p,c,r=.7,k=0): p.lathe([(0,-r),(r*.8,-r*.6),(r,0),(r*.7,r*.75),(0,r)],BU[k%3],10,c=c,cap=False)
def pie(p,n,r0,r1,z0,z1,mats,a0=0,nu=5,nv=5,sag=0,flip=False,scal=0): # a conical canopy in stripes
    for i in range(n):
        f=lambda u,v,i=i:(lambda a,r:(r*math.cos(a),r*math.sin(a),z1+(z0-z1)*v-sag*math.sin(pi*v)-(scal*abs(math.sin((u)*pi))*(1 if v>.99 else 0))))(a0+(i+u)*2*pi/n,r1+(r0-r1)*v); p.grid(f,nu,nv,mats[i%len(mats)],flip=flip)
# ================================================================ the carousel
L('carousel'); p=P('BASE') # one hundred and twelve metres across. It turns with the tide, and sometimes against it
p.lathe([(0,0),(57,0),(57,3.2),(56,3.6),(54,3.6),(54,3.0),(0,3.0)],W2,72); [p.lathe([(57.2+i*3.6,0),(60.8+i*3.6,0),(60.8+i*3.6,2.4-i*1.1),(57.2+i*3.6,2.4-i*1.1)],W1,72,cap=False) for i in range(2)]; p.lathe([(0,3),(4.4,3),(4.4,58),(0,58)],IR,20)
t=P('A_turn',(0,0,4.2)); t.lathe([(12,0),(52,0),(53,.6),(53,1.8),(52,2.0),(12,2.0)],'planks#c9a47c@s1',72,cap=False); [t.torus((0,0,z),53.2,.35,GD,72,8) for z in(.5,1.9)]
# the drum in the middle: twelve mirrors and twelve painted views of somewhere
for i in range(12):
    a=i*pi/6; 
    with t.at(12.4*math.cos(a),12.4*math.sin(a),0,rz=a): t.box((0,0,18),(.8,6.7,32),CR,.15); t.box((.5,0,20),(.2,4.6,20),['GLASS_clear','damask#a03a3a@s1','GLASS_clear','damask#3a5a9a@s1'][i%4] if i%2 else 'steel#cfd8dc@s0',.02); t.tube([(.7,-2.6,9),(.7,-2.6,31),(.7,0,34),(.7,2.6,31),(.7,2.6,9),(.7,-2.6,9)],.32,GD,6,smoothn=0); [bulb(t,(.9,y,z),.45,i) for y,z in((-2.9,6),(2.9,6),(0,35.6))]
# the canopy
pie(t,24,56,8,41,58,[RD,CR],nu=4,nv=6,sag=2.2); pie(t,24,55.4,8,40.4,57,[CR,CR],nu=3,nv=4,sag=2.2,flip=True)
for i in range(24):
    a0=i*pi/12; f=lambda u,v:(lambda a:((56+.6*math.sin(pi*u))*math.cos(a),(56+.6*math.sin(pi*u))*math.sin(a),42.6-7.5*v-2.6*math.sin(pi*u)*(v**2)))(a0+u*pi/12); t.grid(f,8,5,[CR,RD][i%2]); t.grid(lambda u,v:(lambda q:(q[0]*.985,q[1]*.985,q[2]))(f(u,v)),8,5,[CR,RD][i%2],flip=True); a=a0; bulb(t,(57.2*math.cos(a),57.2*math.sin(a),42.6),.85,i); bulb(t,(57.0*math.cos(a+pi/24),57.0*math.sin(a+pi/24),32.0),.7,i+1); beam(t,(12*math.cos(a),12*math.sin(a),41),(55*math.cos(a),55*math.sin(a),40.0),.7,1.1,W1,i,4)
    if i%2==0: [t.tube([(46*math.cos(a),46*math.sin(a),2),(46*math.cos(a),46*math.sin(a),40.5)],.38,GD,8)]; t.tube([(31*math.cos(a+.13),31*math.sin(a+.13),2),(31*math.cos(a+.13),31*math.sin(a+.13),41.5)],.38,GD,8)
t.torus((0,0,42.8),56.3,.7,GD,96,8); t.lathe([(8.6,57),(9.4,59),(7,62),(3,67),(1.6,73),(2.4,75),(1.6,77),(0,78)],GD,24); t.poly([(0,-0),(9,2.2),(0,5)],RD,.12,'y') if False else t.grid(lambda u,v:(1.5+11*u,1.1*math.sin(u*6),78+6*(v-.5)*(1-.7*u)+4),12,4,RD); t.grid(lambda u,v:(1.5+11*u,1.1*math.sin(u*6)+.05,78+6*(v-.5)*(1-.7*u)+4),12,4,RD,flip=True); t.tube([(0,0,77),(1.4,0,87)],.35,GD,6)
def sg(x,y,z,a,b_,ra,rb): a=np.array(a,float); b_=np.array(b_,float); d=b_-a; t_=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1]+(z-a[2])*d[2])/(d@d),0,1); return np.sqrt((x-a[0]-d[0]*t_)**2+(y-a[1]-d[1]*t_)**2+(z-a[2]-d[2]*t_)**2)-(ra+(rb-ra)*t_)
def horse(nm,col,mane,sad,kind): # a galloper, twenty metres; facing -y. Origin at the pole's middle
    L(nm); h=P('BODY')
    def hf(x,y,z):
        ax=np.abs(x); d=sg(x,y,z,(0,-4.6,.4),(0,5.0,.2),3.0,3.1); d=smin(d,ell(x,y,z,(0,-4.6,-.4),(2.7,3.0,3.3)),1.0)
        if kind==2: # the back half of it is a fish
            for i in range(9): a=i/9; b=(i+1)/9; g=lambda q:(0,5+11*q,.2+7.5*q*q-1.5*math.sin(q*pi)); d=smin(d,sg(x,y,z,g(a),g(b),3.0*(1-a)+.6,3.0*(1-b)+.6),.6)
        else:
            for sx_,(k1,f1) in((1,((1.9,8.2,-6.0),(1.8,12.6,-6.6))),(-1,((-1.9,6.4,-6.6),(-1.8,10.8,-8.6)))): q=x*sx_; d=smin(d,np.where(q>-.4,sg(q,y,z,(1.4,5.0,-.6),(k1[0]*sx_,k1[1],k1[2]),2.2,1.05),9),.9); d=smin(d,np.where(q>-.4,sg(q,y,z,(k1[0]*sx_,k1[1],k1[2]),(f1[0]*sx_,f1[1],f1[2]),.95,.62),9),.4)
        for sx_,(k1,f1) in((1,((1.7,-9.6,-3.6),(1.7,-9.0,-8.0))),(-1,((1.7,-8.4,-5.2),(1.7,-11.8,-8.2)))): q=x*sx_; d=smin(d,np.where(q>-.4,sg(q,y,z,(1.4,-5.4,-1.2),k1,1.7,.85),9),.8); d=smin(d,np.where(q>-.4,sg(q,y,z,k1,f1,.8,.55),9),.35); d=smin(d,np.where(q>-.4,ell(q,y,z,(f1[0],f1[1],f1[2]-.5),(.85,1.0,.75)),9),.25)
        if kind==1: # a long-legged bird
            d=smin(d,sg(x,y,z,(0,-5.5,2),(0,-8.4,9.5),2.0,1.3),1.2); d=smin(d,sg(x,y,z,(0,-8.4,9.5),(0,-9.4,14),1.2,1.1),.8); d=smin(d,ell(x,y,z,(0,-10.2,14.6),(1.5,2.3,1.5)),.6); d=smin(d,sg(x,y,z,(0,-12,14.4),(0,-17.0,13.4),.8,.25),.4); d=smax(d,-(ell(ax,y,z,(1.45,-10.6,15.0),(.4,.5,.5))),.1)
        else:
            d=smin(d,sg(x,y,z,(0,-5.6,1.6),(0,-9.6,7.8),2.5,1.55),1.4); d=smin(d,sg(x,y,z,(0,-9.4,8.4),(0,-14.0,5.6),1.75,1.0),.8); d=smin(d,ell(x,y,z,(0,-10.2,8.4),(1.6,1.9,1.9)),.6); d=smin(d,ell(ax,y,z,(.9,-9.2,10.6),(.42,.5,1.3)),.35); d=smax(d,-ell(ax,y,z,(.9,-14.5,5.9),(.38,.5,.36)),.2); d=smax(d,-(ell(ax,y,z,(1.55,-10.9,8.7),(.5,.62,.55))),.15); mo=np.maximum(np.abs(z-4.95+.12*(y+13)),0)-.17; d=smax(d,-np.maximum(mo,y+12.6),.12)
        return d
    def mf(c,n):
        x,y,z=c
        if abs(x)<9 and -2.6<y<2.8 and z>.4: return sad
        if kind!=1 and y<-6 and z<-7.6: return 'PLAIN_2a2018_.4_0'
        if kind==2 and y>6 and math.sin(y*2.4+z)*math.sin(z*2.2-y*.7+x)>.15: return 'PLAIN_3a8a7a_.3_0'
        if abs(abs(math.sin(y*1.4+z*.8)))<.10 and -6.4<y<-4.6: return GD
        return col
    flesh(h,hf,(-5.2,-18.5,-10.8),(5.2,17,17.2),.30,col,14000,tile=9,mfn=mf); 
    if kind!=1:
        for i in range(17): q=i/16; y=-5.0-4.7*q; z=4.2+6.8*q; s_=(1 if i%2 else -1); h.tube([(0,y,z-.4),(s_*.8,y+1.3,z+1.0),(s_*1.9,y+2.8,z+.2),(s_*2.4,y+3.8,z-1.7)],.42,mane,6,smoothn=3)
        [h.lathe([(.42*math.sin(t_),-.42*math.cos(t_)) for t_ in np.linspace(0,pi,9)],'EMIT_ffe0a0_1.5',12,'x',c=(sx*1.42,-10.95,8.75),cap=False) for sx in(-1,1)]; [h.box((x,-13.05,5.25+(.18 if k%2 else -.18)),(.24,.5,.36),'PLAIN_f4ecd8_.3_0',.04) for k,x in enumerate(np.linspace(-.8,.8,8))]
    else: [h.lathe([(.5*math.sin(t_),-.5*math.cos(t_)) for t_ in np.linspace(0,pi,9)],'EMIT_ffd040_1.5',12,'x',c=(sx*1.42,-10.6,15.0),cap=False) for sx in(-1,1)]; [h.tube([(0,-9.2,16),(s_*.6*k,-8.2+k*.5,18+k*.3),(s_*1.1*k,-6.6+k*.6,18.6)],.14,mane,5) for s_ in(-1,1) for k in(0,1,2)]
    if kind==0: [h.tube([(0,7.6,1.4),(s_*.5,10.2,3.0),(s_*1.3,13.0,1.2),(s_*1.6,14.8,-3.0-k)],.5,mane,6,smoothn=4) for s_ in(-1,1) for k in(0,1.5)]
    elif kind==2: [h.grid(lambda u,v,s_=s_:(s_*(.3+5.0*u*(.6+.5*v)),15.6+4.6*u*(.3+v)+0*v,7.4+2.0*(v-.5)*(1+2*u)+1.6*u),8,8,'PLAIN_3a8a7a_.3_0',flip=f) for s_ in(-1,1) for f in(False,True)]
    else: [h.tube([(0,7,1),(k*.7,11,3.2+abs(k)*.2),(k*1.5,16,2.4-abs(k)*.5)],.34,mane,6,smoothn=3) for k in range(-4,5)]
    h.grid(lambda u,v:(lambda a:((3.35+.3*v)*math.sin(a),-1.6+3.6*v*0+(-1.0+3.8*u*0),0))(0),2,2,sad) if False else None
    [h.lathe([(3.28,y-.18),(3.5,y),(3.28,y+.18)],GD,26,'y',c=(0,0,.35),cap=False) for y in(-3.0,3.1)]; h.tube([(0,0,-13),(0,0,20)],.42,GD,10); [h.torus((sx*3.5,-.4,-2.6),.62,.14,BR,14,6,'x') for sx in(-1,1)]
    if kind!=1: h.tube([(1.0,-13.0,5.6),(1.9,-10.8,5.9),(2.5,-7,4.6),(1.6,-3.2,4.4),(0,-2.8,4.6),(-1.6,-3.2,4.4),(-2.5,-7,4.6),(-1.9,-10.8,5.9),(-1.0,-13.0,5.6)],.17,'leather#7a3a24@s1',6,smoothn=4)
horse('galloper1','PLAIN_efe8d8_.28_0','PLAIN_c8a050_.4_.3','cloth#b03038@s1',0); horse('galloper2','PLAIN_2a2a34_.25_0','PLAIN_d8d0c0_.5_0','cloth#d8a030@s1',0); horse('galloper3','PLAIN_e8a8a0_.3_0','PLAIN_f4ecd8_.5_0','cloth#2a5a9a@s1',1); horse('galloper4','PLAIN_b8d8cc_.28_0','PLAIN_2f7a6a_.4_0','cloth#a03a7a@s1',2)
# ================================================================ the big wheel
L('wheel'); p=P('STAND') # one hundred and seventy metres, leaning: one leg has gone through the floor
for sy in(-1,1): [beam(p,(sx*46,sy*15,-14),(sx*1.5,sy*9,92),4.2,4.2,RD,sx+sy,14) for sx in(-1,1)]; [beam(p,(-46*f_,sy*(9+6*f_),92-106*f_),(46*f_,sy*(9+6*f_),92-106*f_),2.0,2.6,CR,f_,8) for f_ in(.30,.56,.80)]
p.cyl((0,0,92),3.2,24,DK,22,'y',bev=.4); [p.cyl((0,sy*11.5,92),6,1.6,GD,24,'y',bev=.4) for sy in(-1,1)]
w=P('A_wheel',(0,0,92)); 
for sy in(-1,1):
    w.torus((0,sy*5.5,0),82,1.05,CR,96,8,'y'); w.torus((0,sy*5.5,0),70,.7,RD,80,8,'y'); w.torus((0,sy*5.5,0),30,.7,CR,48,8,'y'); w.lathe([(0,-1.3),(9,-1.3),(9.8,0),(9,1.3),(0,1.3)],GN,32,'y',c=(0,sy*5.5,0))
    for i in range(16): a=i*pi/8; c_,s_=math.cos(a),math.sin(a); w.tube([(8*c_,sy*5.5,8*s_),(82*c_,sy*5.5,82*s_)],.62,CR,7); b=a+pi/16; w.tube([(70*c_,sy*5.5,70*s_),(82*math.cos(b),sy*5.5,82*math.sin(b)),(70*math.cos(a+pi/8),sy*5.5,70*math.sin(a+pi/8))],.42,RD,6); [bulb(w,(r*math.cos(a),sy*7.0,r*math.sin(a)),1.05,i+r//12) for r in(18,30,43,56,70)]; bulb(w,(82*c_,sy*7.2,82*s_),1.3,i); bulb(w,(82*math.cos(b),sy*7.2,82*math.sin(b)),1.3,i+1)
for i in range(16): a=i*pi/8; w.tube([(82*math.cos(a),-6.5,82*math.sin(a)),(82*math.cos(a),6.5,82*math.sin(a))],.8,DK,9)
L('gondola'); g=P('CAR') # hangs from its pin. Origin at the pin
[(g.tube([(0,sy*4.0,0),(-3.4,sy*4.0,-6),(-4.6,sy*4.0,-9)],.32,DK,6), g.tube([(0,sy*4.0,0),(3.4,sy*4.0,-6),(4.6,sy*4.0,-9)],.32,DK,6)) for sy in(-1,1)]; g.lathe([(0,-15.4),(3.6,-15.2),(6.0,-13.6),(6.6,-10.6),(6.2,-9.0),(5.7,-9.0),(6.0,-10.8),(5.4,-13.0),(3.2,-14.4),(0,-14.6)],GN,28); g.torus((0,0,-9),6.0,.35,GD,28,8); [g.lathe([(6.62,-12.6),(6.7,-12.3),(6.62,-12.0)],CR,28,cap=False)]; pie(g,12,7.6,.4,-3.6,.6,[RD,CR],nu=3,nv=4,sag=.6); pie(g,12,7.5,.4,-3.8,.3,[CR],nu=3,nv=4,sag=.6,flip=True); [g.lathe([(3.0,-12.6),(5.0,-12.6),(5.0,-11.9),(3.0,-11.9)],'leather#7a2a2a@s1',26,cap=False)]; bulb(g,(0,0,-4.6),.7,0)
# ================================================================ the helter-skelter
L('helter'); p=P('TOWER') # ninety-six metres. A mat is provided
n_=20
for i in range(n_): p.grid(lambda u,v,i=i:(lambda a,r:(r*math.cos(a),r*math.sin(a),v*76))((i+u)*2*pi/n_+v*3.2,17.5-7.6*v**.85),4,40,[RD,CR][i%2])
sl=lambda t,k:(lambda a,r:(r*math.cos(a),r*math.sin(a)))(-t*4.0*2*pi+.2,(17.5-7.6*(1-t)**.85)+k)
zz=lambda t:70*(1-t)+2.0
p.grid(lambda u,v:(lambda q,h:(q[0],q[1],zz(u)+h))(sl(u,.2+5.4*v),.9*(2*v-1)**2-.4),220,8,'steel#c8a070@s1'); p.grid(lambda u,v:(lambda q,h:(q[0],q[1],zz(u)+h))(sl(u,.2+5.4*v),.9*(2*v-1)**2-.8),220,8,W2,flip=True); p.grid(lambda u,v:(lambda q:(q[0],q[1],zz(u)-.9+3.6*v))(sl(u,5.75)),220,3,GN,flip=False); p.grid(lambda u,v:(lambda q:(q[0],q[1],zz(u)-.9+3.6*v))(sl(u,5.45)),220,3,GN,flip=True); p.tube([(lambda q:(q[0],q[1],zz(t)+2.8))(sl(t,5.6)) for t in np.linspace(0,1,150)],.32,GD,6)
[bulb(p,(lambda q:(q[0],q[1],zz(t)+3.6))(sl(t,5.6)),.62,i) for i,t in enumerate(np.linspace(.01,.99,66))]; p.lathe([(11.6,76),(12.4,76.5),(12.4,77.6),(11.4,78.2),(0,78.2)],GD,40); [p.tube([(10.8*math.cos(a),10.8*math.sin(a),78),(10.8*math.cos(a),10.8*math.sin(a),87)],.42,CR,7) for a in np.linspace(0,2*pi,8,endpoint=False)]; pie(p,16,14.0,.6,86.4,99,[RD,CR],nu=3,nv=6,sag=2.0,scal=.8); pie(p,16,13.8,.6,86.2,98.6,[CR],nu=3,nv=6,sag=2.0,flip=True); p.lathe([(0,0),(1.2,.6),(1.4,1.8),(.5,3),(.3,6),(0,7)],GD,12,c=(0,0,98.5)); p.lathe([(0,-1.6),(2.4,-1.2),(3.0,.4),(2.2,2.4),(0,3)],'EMIT_ffd88a_5',16,c=(0,0,82),cap=False); [p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),z+5*v))(a0+(u-.5)*3.6/(17.6-7.6*(z/76)**.85),17.7-7.6*((z+5*v)/76)**.85+.1),6,5,'EMIT_ffca7a_3') for a0,z in((.6,22),(2.7,38),(4.4,30),(5.6,54),(1.6,60))]; p.torus((0,0,.5),20,1.0,W1,48,8)
# ================================================================ tents, lamps, stalls
L('bigtop'); p=P('TENT') # one hundred and thirty metres of canvas. The way in is on -y; it is dark, and there is a ring of light
NR=32; HW_=22; R0=64
def top(a,r): # two king poles
    q=r/R0; return 26+34*(1-q)**1.35+3.0*math.cos(a*16)*q*(1-q)*2-1.5*math.sin(q*pi)
for i in range(NR):
    f=lambda u,v,i=i:(lambda a,r:(r*math.cos(a),r*math.sin(a),top(a,r)))((i+u)*2*pi/NR,2+(R0-2)*v); p.grid(f,5,14,[CR,RD][i%2]); p.grid(lambda u,v,f=f:(lambda q:(q[0],q[1],q[2]-.5))(f(u,v)),5,14,[CR,RD][i%2],flip=True)
    a0=i*2*pi/NR; mid=(a0+pi/NR)%(2*pi)
    if abs(mid-1.5*pi)<.24: continue
    g_=lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),26.2*(1-v)))(a0+u*2*pi/NR,R0+.8*math.sin(u*pi*3)*v+2.5*v); p.grid(g_,8,6,[CR,RD][i%2],flip=False); p.grid(lambda u,v:(lambda q:(q[0]*.99,q[1]*.99,q[2]))(g_(u,v)),8,6,[CR,RD][i%2],flip=True); p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),27-4*v-1.6*math.sin(pi*u)*v))(a0+u*2*pi/NR,R0+.8),6,3,[RD,CR][i%2]); p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),27-4*v-1.6*math.sin(pi*u)*v))(a0+u*2*pi/NR,R0+.6),6,3,[RD,CR][i%2],flip=True)
for i in range(16): a=i*pi/8+.05; p.tube([(R0*math.cos(a),R0*math.sin(a),26.5),((R0+24)*math.cos(a),(R0+24)*math.sin(a),0)],.36,'hemp@s1',5); p.tube([(R0*math.cos(a),R0*math.sin(a),0),(R0*math.cos(a),R0*math.sin(a),30)],.8,W1,8); beam(p,((R0+24)*math.cos(a),(R0+24)*math.sin(a),-2),((R0+25)*math.cos(a),(R0+25)*math.sin(a),3),1.0,1.0,W1,i,3)
for i in range(4): a=i*pi/2+pi/4; p.tube([(26*math.cos(a),26*math.sin(a),0),(25*math.cos(a),25*math.sin(a),48)],1.3,RD,12)
p.tube([(0,0,58),(0,0,72)],.6,GD,8); p.grid(lambda u,v:(.5+15*u,1.4*math.sin(u*7),68+7*(v-.5)*(1-.6*u)),14,4,BL); p.grid(lambda u,v:(.5+15*u,1.4*math.sin(u*7)+.06,68+7*(v-.5)*(1-.6*u)),14,4,BL,flip=True)
p.lathe([(19,0),(22,0),(22,2.6),(21.4,3.2),(19.6,3.2),(19,2.6)],RD,56,cap=False); [bulb(p,(20.5*math.cos(a),20.5*math.sin(a),3.8),.6,i) for i,a in enumerate(np.linspace(0,2*pi,36,endpoint=False))]
for i in range(5): p.lathe([(34+i*4.6,2.2+i*3.0),(38.0+i*4.6,2.2+i*3.0),(38.0+i*4.6,1.4+i*3.0),(34+i*4.6,1.4+i*3.0)],W2,60,cap=False,a0=-pi/2+.30,a1=1.5*pi-.30); [p.box((36*math.cos(a)+4.6*i*math.cos(a),36*math.sin(a)+4.6*i*math.sin(a),(1.4+i*3)/2),(.8,.8,1.4+i*3),W1) for a in np.linspace(-1.2,4.34,16)]
z_=P('A_trapeze',(0,0,54)); [z_.tube([(sx*5,0,0),(sx*5,0,-22)],.2,'hemp@s1',5) for sx in(-1,1)]; z_.tube([(-6,0,-22),(6,0,-22)],.42,W2,8)
for i in range(3): a=i*2.1+.5; p.lathe([(0,0),(2.2,-.5),(3.6,-3),(3.8,-4),(3.3,-4)],DK,18,c=(22*math.cos(a),22*math.sin(a),46),rot=(.5*math.sin(a),-.5*math.cos(a),0),cap=False); bulb(p,(21.4*math.cos(a),21.4*math.sin(a),43),1.6,2)
L('tent'); p=P('STALL') # a small round one, forty across, one side rolled up. What is it selling
for i in range(16):
    a0=i*pi/8; p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),11+13*(1-v)**1.4))(a0+u*pi/8,.5+19.5*v),4,9,[GN,CR][i%2]); p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),10.7+13*(1-v)**1.4))(a0+u*pi/8,.5+19.5*v),4,9,[GN,CR][i%2],flip=True); mid=a0+pi/16
    p.grid(lambda u,v:(lambda a:(20.2*math.cos(a),20.2*math.sin(a),11.4-2.4*v-1.0*math.sin(pi*u)*v))(a0+u*pi/8),5,3,[CR,GN][i%2]); p.grid(lambda u,v:(lambda a:(20.0*math.cos(a),20.0*math.sin(a),11.4-2.4*v-1.0*math.sin(pi*u)*v))(a0+u*pi/8),5,3,[CR,GN][i%2],flip=True); bulb(p,(20.8*math.cos(a0),20.8*math.sin(a0),11.4),.6,i)
    if abs(((mid+pi/2+pi)%(2*pi))-pi)<.95: continue
    p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),11.2*(1-v)))(a0+u*pi/8,20+.4*math.sin(u*9)+v),6,4,[GN,CR][i%2]); p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),11.2*(1-v)))(a0+u*pi/8,19.7+.4*math.sin(u*9)+v),6,4,[GN,CR][i%2],flip=True)
p.tube([(0,0,0),(0,0,26)],.7,W1,9); p.lathe([(0,0),(.9,.6),(.6,2),(0,3)],GD,10,c=(0,0,25.5)); p.lathe([(12.4,0),(14.6,0),(14.6,5.4),(15.4,5.6),(15.4,6.2),(12.0,6.2),(12.0,5.6),(12.4,5.4)],RD,40,a0=-pi/2-.85,a1=-pi/2+.85,cap=False); bulb(p,(0,-6,9.6),1.2,0)
for j in range(3): p.box((0,7+j*2.4,3+j*2.6),(20,2.2,.4),W2,.05); [p.lathe([(0,0),(.95,0),(1.15,.8),(1.0,2.0),(.45,2.6),(.45,3.1),(0,3.2)],['PLAIN_d8b04a_.3_0','PLAIN_c23a4a_.3_0','PLAIN_3a7ac2_.3_0','PLAIN_efe6d6_.3_0'][(i+j)%4],12,c=(-8+i*2.7,7+j*2.4,3.2+j*2.6)) for i in range(7)]
L('lamp'); p=P('POST'); p.tube([(0,0,-2),(0,0,33)],.75,GN,10); p.lathe([(0,0),(2.6,0),(2.6,1.2),(1.4,2.4),(1.0,6),(.8,6)],GN,16); p.torus((0,0,24),1.0,.24,GD,16,6); [p.tube([(0,0,30),(sx*2.4,0,32.4),(sx*4.2,0,31.4),(sx*4.0,0,29.8)],.3,GN,7,smoothn=4) for sx in(-1,1)]; [p.lathe([(1.55*math.sin(t_)*(1-.10*math.cos(t_)),1.9*math.cos(t_)) for t_ in np.linspace(0,pi,16)],'EMIT_ffd08a_2.4',24,c=(sx*4.0,0,27.8),cap=False) for sx in(-1,1)]; p.lathe([(0,0),(.9,.4),(1.3,1.4),(.6,2.6),(0,4)],GD,12,c=(0,0,32.6))
L('striker'); p=P('STRIKER') # try your strength. Sixty metres; the bell at the top is a real bell
p.box((0,0,33),(8,1.6,62),RD,.2); p.box((0,-.95,33),(3.4,.4,60),CR,.05); [p.box((0,-1.2,8+i*6.4),(3.4,.1,.35),DK) for i in range(9)]; [bulb(p,(sx*3.0,-1.3,6+i*5.6),.55,i) for sx in(-1,1) for i in range(11)]; p.lathe([(0,3.4),(1.2,3.2),(2.2,2.0),(2.8,.4),(3.6,-.3),(3.6,-.7),(2.6,-.3),(1.9,1.4),(0,2.6)],BR,28,'y',c=(0,-2.0,66),rot=(1.2,0,0)) if False else None; b=P('A_bell',(0,-2.4,68)); b.lathe([(0,2.4),(1.0,2.2),(2.4,1.0),(3.0,-1.6),(4.2,-3.4),(4.0,-3.8),(2.7,-1.7),(2.0,.7),(0,1.8)],BR,30); p.tube([(0,0,63),(0,-.6,71.4),(0,-2.4,71.6),(0,-2.4,70)],.45,DK,8,smoothn=3); p.lathe([(0,0),(4.6,0),(4.6,1.6),(3.9,2.6),(0,2.6)],'rubber#3a3a38@s1',28,c=(0,-9,.4)); p.box((0,-5,.4),(9,13,.8),W1,.1); q=P('A_puck',(0,-1.5,5.0)); q.box((0,0,0),(3.0,.9,1.6),'PLAIN_1a1a1e_.4_0',.15,1); q.box((0,-.5,0),(1.6,.2,.5),'EMIT_ff7a4a_4')
s_=P('MALLET',(10,-10,0)); s_.tube([(0,0,1.8),(16,5,1.2)],.55,W2,9); s_.cyl((0,0,2.6),2.6,7,W1,18,'y',bev=.3,rot=(0,0,.3))
# ================================================================ the way in, and the music
L('gate'); p=P('GATE') # a face sixty-four metres high. You go in at the mouth. Face to -y, origin on the floor at the middle of the mouth
mw,mh=15.5,17
def fc_(x,y,z): # a moon, very pleased
    d=np.sqrt((x/34)**2+((z-32)/33)**2+(y/11)**2)-1; d=d*11; ax=np.abs(x)
    d=smin(d,ell(ax,y,z,(17,-7.5,28),(8.2,6.5,6.6)),4.5); d=smin(d,ell(x,y,z,(0,-13.0,33),(5.0,7.4,5.2)),3.2); d=smin(d,ell(x,y,z,(0,-10.4,41),(3.4,4.0,8.6)),3.4)
    br=np.sqrt((ax-12.5)**2/56+(z-52.5+.055*(ax-12)**2)**2/4.4+(y+8.2)**2/9)-1; d=smin(d,br*2.0,1.8)
    d=smax(d,-ell(ax,y,z,(12.2,-11.6,44),(6.6,6.0,5.6)),1.6)
    mz=z-.030*x*x*(1-0); mo=np.maximum(np.sqrt((x/mw)**2+(np.maximum(mz-6.5,0)/(mh-6.5)*1.0)**2)-1,-1)*mw; lip=np.abs(mo)-2.2; d=smin(d,np.sqrt(np.maximum(lip,0)**2+(y+8.4)**2)-2.6,1.4); return smax(d,-(mo+.6),.8)
def fcm(c,n):
    x,y,z=c; mz=z-.03*x*x; mo=(math.sqrt((x/mw)**2+(max(mz-6.5,0)/(mh-6.5))**2)-1)*mw
    if mo<3.7 and y<-5: return 'PLAIN_b0202a_.18_0'
    if mo<.8: return 'PLAIN_2a0c10_.6_0'
    if math.hypot(abs(x)-17.5,z-27.5)<5.2 and y<-9: return 'PLAIN_e8867a_.3_0'
    if z>50 and abs(abs(x)-12.5)<8 and y<-9.0 and abs(z-52.5+.055*(abs(x)-12)**2)<1.9: return 'PLAIN_3a2a20_.5_0'
    if y>2: return 'planks#c9a47c@s2'
    return 'PLAIN_f0e2b8_.30_0'
flesh(p,fc_,(-36,-22,-1),(36,12.5,67),.85,CR,34000,tile=24,mfn=fcm); p.lathe([(0,0)],CR) if False else None
for sx in(-1,1):
    e=P('A_eye'+('l' if sx<0 else 'r'),(sx*12.2,-8.4,44)); e.lathe([(5.2*math.sin(t_),-5.2*math.cos(t_)) for t_ in np.linspace(0,pi,20)],'PLAIN_f8f2e4_.05_0',30,'y',cap=False); e.lathe([(0,-5.35),(1.4,-5.2),(2.7,-4.5),(2.6,-4.4)],'EMIT_6ac0ff_2.4',26,'y',cap=False); e.lathe([(0,-5.45),(1.2,-5.35),(1.25,-5.2)],'PLAIN_030304_.02_0',20,'y',cap=False)
for i in range(11): # upper teeth and lower ones, one of them gold
    x=-12.5+i*2.5; zt=.03*x*x+6.5+(mh-6.5)*math.sqrt(max(0,1-(x/mw)**2)); 
    if i!=7: p.box((x,-7.4,zt-1.9),(2.3,1.8,5.4),GD if i==3 else 'PLAIN_f8f0dc_.15_0',.5,2)
for i in range(18): a=pi*(-.06+1.12*i/17); r=36; p.lathe([(0,0),(4.6,0),(2.6,9),(0,15)],GD if i%2 else 'paint#d8703a@s1',10,c=(r*math.cos(a),1.5,32+r*.97*math.sin(a)),rot=(0,pi/2-a,0)); bulb(p,(34.4*math.cos(a+.09),-4.6,32+33.4*math.sin(a+.09)),1.0,i)
[beam(p,(sx*22,15,0),(sx*19,6,40),2.4,2.4,W1,sx,8) for sx in(-1,1)]; p.box((0,-1,68+5.5),(58,1.4,9),BL,.4,1) ; [bulb(p,(-27+i*3.0,-2.1,78),.6,i) for i in range(19)]; [bulb(p,(-27+i*3.0,-2.1,69.2),.6,i) for i in range(19)]
# letters, cut from board: ALL WELCOME BACK is too long; it says HELLO
FN={'H':[((0,0),(0,6)),((3.4,0),(3.4,6)),((0,3),(3.4,3))],'E':[((0,0),(0,6)),((0,0),(3.2,0)),((0,3),(2.7,3)),((0,6),(3.2,6))],'L':[((0,0),(0,6)),((0,0),(3.2,0))],'O':[((0,0),(0,6)),((0,0),(3.4,0)),((3.4,0),(3.4,6)),((0,6),(3.4,6))]}
for i,ch in enumerate('HELLO'): [p.tube([(-15+i*6.4+a[0],-2.1,70.4+a[1]),(-15+i*6.4+b[0],-2.1,70.4+b[1])],.52,'EMIT_ffe0a4_4',8) for a,b in FN[ch]]
L('organ'); p=P('ORGAN') # it plays when there is somebody to play to. Sixty metres wide. Face to -y
p.box((0,3,3),(60,16,6),RD,.5,1); [p.box((sx*24,2,22),(12,12,34),CR,.4,1) for sx in(-1,1)]; p.box((0,5,24),(38,7,38),GN,.4,1); p.box((0,2.4,44),(62,13,4),RD,.5,1); [p.box((0,-5.4,z),(60,.5,.7),GD,.1) for z in(1.2,5.4,42.4,45.6)]
for i in range(25): x=-16.8+i*1.4; h=27-9*abs(math.sin(i*pi/12*1.0+.0))**.8; p.cyl((x,-1.2+.0,9+h/2),.58,h,GD if i%2 else 'steel#d8d0b8@s0',12); p.box((x,-1.85,11.4),(.7,.12,1.0),'PLAIN_0a0806_.9_0')
for sx in(-1,1):
    for i in range(5): x=sx*(19.6+i*2.1); h=30-3.4*i; p.cyl((x,-5.0,6+h/2),.85,h,GD,14); p.box((x,-5.9,9.6),(1.0,.12,1.4),'PLAIN_0a0806_.9_0')
    p.lathe([(0,0),(8,0),(8,5),(0,5)],CR,36,'y',c=(sx*24,-6.6,31+12*0),rot=(0,0,0)) if False else None; p.lathe([(0,-3.2),(6.6,-3.2),(7,-2.6),(7,2.6),(6.6,3.2),(0,3.2)],RD,36,'y',c=(sx*36,-1,13)); p.lathe([(0,-3.4),(6.2,-3.4)],'canvas#efe6d0@s1',30,'y',c=(sx*36,-1,13)); s1=P('A_beater'+('l' if sx<0 else 'r'),(sx*36,-8,20)); s1.tube([(0,0,0),(0,1.0,-6.4)],.35,W2,7); s1.lathe([(0,-1.1),(1.0,-.5),(1.1,.4),(0,1.1)],CR,12,c=(0,1.0,-6.8))
def crest(u,v): x=(u-.5)*60; h=9+9*math.cos(x*.0523)**2+3*abs(math.sin(x*.21)); return(x,-2,46+h*v)
p.grid(crest,80,5,CR,flip=False); p.grid(lambda u,v:(lambda q:(q[0],q[1]+1.0,q[2]))(crest(u,v)),80,5,CR,flip=True); p.tube([(lambda q:(q[0],q[1]-.1,q[2]))(crest(i/80,1)) for i in range(81)],.7,GD,8); [bulb(p,(lambda q:(q[0],q[1]-1,q[2]-1.6))(crest(i/24,1)),.7,i) for i in range(25)]; [p.tube([(sx*(4+8*math.sin(t_*.7)),-2.8,50+t_*1.1+2.4*math.cos(t_*1.6)) for t_ in np.linspace(0,7,30)],.42,GD,6) for sx in(-1,1)]
for i,(x,c_) in enumerate([(-24,'b8322c'),(0,'2f5490'),(24,'2f6e5e')]): # three figures who keep the time; one has no head
    q=P('A_fig%d'%i,(x,-7.6,6.4)); q.lathe([(0,0),(3.0,0),(3.0,.6),(1.4,1.0),(2.6,1.4),(2.0,4.6),(1.5,6.4),(2.1,8.6),(1.7,10.2),(.6,10.8),(.6,11.4),(0,11.4)],f'cloth#{c_}@s0',24)
    if i!=1: q.lathe([(1.7*math.sin(t_),-1.9*math.cos(t_)) for t_ in np.linspace(0,pi,14)],'PLAIN_efd8c4_.2_0',20,c=(0,0,13.0)); q.lathe([(1.9,0),(2.8,.1),(1.8,.4),(1.7,2.8),(0,3)],'PLAIN_1a1a1e_.3_0',20,c=(0,0,14)); [q.lathe([(0,-.28),(.28,0),(0,.28)],'PLAIN_08080a_.1_0',8,c=(sx*.65,-1.62,13.2)) for sx in(-1,1)]
    else: q.tube([(0,0,11.2),(0,0,13.4),(.5,0,14.2)],.22,DK,6)
    ar=P('A_arm%d'%i,(x+1.8,-7.8,15.6)); ar.tube([(0,0,0),(1.4,-1.8,-1.4),(.6,-3.8,.6)],.55,f'cloth#{c_}@s0',9,smoothn=3); ar.tube([(.6,-3.8,-1),(.6,-3.8,4.6)],.16,W2,5); ar.lathe([(0,0),(1.0,-.4),(1.5,-2.0),(0,-1.6)],BR,14,c=(.6,-3.8,-1),cap=False)
ANG.update(carousel=(.75,-.85,.22),bigtop=(.45,-1.0,.30),gate=(.35,-1.1,.02),organ=(.35,-1.1,.05),wheel=(.55,-1.0,.05),helter=(.6,-1.0,.05),tent=(.35,-1.05,.15),galloper1=(1.1,-.35,.08),galloper2=(1.1,-.35,.08),galloper3=(1.1,-.45,.08),galloper4=(1.1,-.35,.08))
finish('fields4',5,16,12.0)
