"""The arrival port, picture 11. z is the axle, outwards; the glass meets the housing at z 5000. What is here stands still in space, except DRUM, which turns with the city.
FRAM: three great open frames, one inside the other · HOUS: the housing with its black ribbed funnel and the rods that point at the middle · THRO: the throat with the three washing arches (ARCH, one by one) · DRUM: the turning chamber with the gate to the Long Descent
port.py [shot N] -> raw/hel_port.glb"""
from hk import *
reset(); rng=np.random.default_rng(5); OUT=[]
P_="PLAIN_2a4a86_.22_.55"; W='MEGA_e2e4e2_.42_.08_w'; W2='MEGA_c3c9cc_.5_.15_w'; H='MEGA_a9b0b3_.52_.35_h'; H2='MEGA_8d959a_.55_.4_h'; D='MEGA_1d2124_.62_.4_d'; D2='MEGA_454c52_.55_.5_d'; K='MEGA_14171a_.7_.3_d'; S='PLAIN_d6dadc_.34_.35'; S2='PLAIN_8a9298_.4_.6'; P='SOLA_1b3a78'; PB='PLAIN_20262c_.6_.4'; CYA='EMIT_9fe2ff_5'; WIN='EMIT_ffd9a8_2.4'; RED='EMIT_ff3a22_9'; WHT='EMIT_eaf4ff_9'; GRN='EMIT_7dffb0_5'; AMB='EMIT_ffb050_6'; GL='PLAIN_0b1218_.08_.2'
G_='MEGA_4a5258_.5_.45_m'; Y_='MEGA_d99a2b_.48_.1_m'
def done(b): o=b.build(); OUT.append(o); return o
def hexo(w,h,r=.0,flat=.30,vert=.085):
    """the outline of the port: flat above and below, two long slants, a short upright at each side; r rounds the corners. Counter-clockwise from the right"""
    P=[(w/2,-h*vert),(w/2,h*vert),(w*flat,h/2),(-w*flat,h/2),(-w/2,h*vert),(-w/2,-h*vert),(-w*flat,-h/2),(w*flat,-h/2)]
    if not r: return np.array(P,float)
    o=[]
    for i in range(8):
        a,b,c=A(*P[i-1]),A(*P[i]),A(*P[(i+1)%8]); u,v=nrm(a-b),nrm(c-b); q=min(r,np.linalg.norm(a-b)*.45,np.linalg.norm(c-b)*.45); o+=[b+u*q,b+(u+v)*q*.28,b+v*q]
    return np.array(o)
def ringwall(b,P0,z0,P1,z1,m,flip=False,closed=True):
    """a wall between two outlines; its face looks inwards unless flip"""
    k=len(P0); L=0
    for i in range(k if closed else k-1):
        j=(i+1)%k; d=np.linalg.norm(P0[j]-P0[i]); s=math.hypot(z1-z0,np.linalg.norm(P1[i]-P0[i])); f=[(*P0[i],z0),(*P0[j],z0),(*P1[j],z1),(*P1[i],z1)]; b.add(f,[[3,2,1,0] if not flip else [0,1,2,3]],[(L,0),(L+d,0),(L+d,s),(L,s)],m); L+=d
def along(P,step,off=0.):
    """evenly spaced places on a closed outline, with the direction along it and the one that points inwards"""
    Q=np.vstack([P,P[:1]]); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]); n=int(L[-1]/step); t=(np.arange(n)+off)*L[-1]/n; i=np.clip(np.searchsorted(L,t,side='right')-1,0,len(P)-1); d=nrm(Q[i+1]-Q[i]); p=Q[i]+d*(t-L[i])[:,None]; return p,d,np.column_stack([-d[:,1],d[:,0]])
def fr3(d,n,z=(0,0,1)): return np.stack([np.append(d,0),np.append(n,0),A(*z)],1)
def beam(b,P,z,w,d,m=W,truss=True,lamp=CYA,fine=True,skip=None):
    """an open frame: a box girder that follows the outline; its inside is a lattice with a row of lamps"""
    n=len(P); Q=np.vstack([P,P[:1]])
    for i in range(n):
        a,c=Q[i],Q[i+1]; L=np.linalg.norm(c-a)
        if skip and skip((a+c)/2): continue
        if L<4: # the rounded corners are solid
            u=nrm(c-a); q=np.array([-u[1],u[0]]); b.boxes([(*((a+c)/2+q*w*.5),z)],[(L+w*.55,w,d)],m,R=[fr3(u,q)]); continue
        u=nrm(c-a); q=np.array([-u[1],u[0]]); R=fr3(u,q); M_=lambda x,y,zz:np.append(a+u*x+q*y,z+zz)
        b.boxes([M_(L/2,w*.16,0),M_(L/2,w*.5,d*.44),M_(L/2,w*.5,-d*.44)],[(L,w*.32,d*.97),(L,w,d*.12),(L,w,d*.12)],m,R=[R]*3); b.boxes([M_(L/2,w*.94,d*.40),M_(L/2,w*.94,-d*.40)],[(L,w*.12,d*.2)]*2,m,R=[R]*2)
        b.boxes([M_(L/2,w*.40,0)],[(L,w*.10,d*.76)],K,R=[R])
        if truss:
            k=max(2,int(L/(w*1.15))); X=np.linspace(0,L,k+1)
            for sg in(1,-1): b.rods([M_(x,w*.42 if j%2 else w*.92,sg*d*.42) for j,x in enumerate(X[:-1])],[M_(x,w*.92 if j%2 else w*.42,sg*d*.42) for j,x in enumerate(X[1:])],w*.045,S,6 if fine else 4)
            b.boxes([M_(x,w*.5,sg*d*.51) for x in X[1:-1] for sg in(1,-1)],[(w*.16,w*.94,d*.06)],W2,R=[R]*2*(k-1))
            b.boxes([M_(x,w*.62,0) for x in X[1:-1]],[(w*.1,w*.5,d*.8)],W2,R=[R]*(k-1))
        if lamp: k=int(L/7.5); b.boxes([M_((j+.5)*L/k,w*1.005,0) for j in range(k) if (j*7+i)%9],[(4.2,.5,.8)],lamp,R=[R]*sum(1 for j in range(k) if (j*7+i)%9))
# ------------------------------------------------ the open frames
b=Big('FRAM',1); F=[(700,480,5370,15,24),(596,408,5245,13,21),(500,342,5120,11,18)]
OUTL=[hexo(w,h,16) for w,h,*_ in F]
for (w,h,z,bw,bd),P in zip(F,OUTL): beam(b,P,z,bw,bd)
for k in range(2): # what ties them together: at the corners double masts, between them crossed bars
    P,Q=hexo(*F[k][:2]),hexo(*F[k+1][:2]); z0,z1=F[k][2],F[k+1][2]
    for i in range(8):
        p,q=np.append(P[i]*.975,z0),np.append(Q[i]*.985,z1); s=nrm(np.cross(q-p,A(0,0,1)));
        for e in(-3.4,3.4): b.rod(p+s*e,q+s*e,1.9,W,10)
        T=np.linspace(0,1,9)[:,None]; X=p+(q-p)*T; b.rods(X[:-1]+s*3.4,X[1:]-s*3.4,.55,S,5); b.rods(X[:-1]-s*3.4,X[1:]+s*3.4,.55,S,5)
        p2=np.append(P[(i+1)%8]*.975,z0); b.rod(p,np.append(Q[(i+1)%8]*.985,z1),.9,D2,6); b.rod(p2,q,.9,D2,6)
for sg in(1,-1): # the two great arms at the sides, through all three frames and into the housing
    b.boxes([(sg*(300+x),0,z) for x,z in((-6,5120),(42,5245),(92,5370))],[(26,54,30),(26,60,34),(26,66,38)],W,bev=2.5)
    for y in(-13,13): b.rod((sg*430,y,5400),(sg*206,y,4990),5.2,W,14); b.rod((sg*430,y,5400),(sg*560,y*1.2,5640),3.6,W2,12,r2=1.6)
    b.boxes([(sg*(430-224*t),0,5400-410*t) for t in np.linspace(.05,.95,13)],[(4,30,4)],W2); b.boxes([(sg*560,y*1.2,5640) for y in(-13,13)],[(5,5,5)],RED)
for (w,h,z,bw,bd),P in zip(F,OUTL): # solar leaves on two of the slants, signal lamps on the corners
    p,d,n=along(hexo(w+2,h+2),9.6); m=(np.sign(p[:,0]*p[:,1])<0)&(np.abs(p[:,0])>w*.33)&(np.abs(p[:,1])>h*.13); b.boxes(np.column_stack([p[m]-n[m]*1.2,np.full(m.sum(),z+bd*.2)]),[(8.6,.5,bd*.55)],'PLAIN_2a4a86_.22_.55',R=[fr3(a,c) for a,c in zip(d[m],n[m])]); C=hexo(w,h); b.boxes(np.column_stack([C*1.012,np.full(8,z+bd*.5)]),[(3,3,3)],RED)
done(b)
# ------------------------------------------------ the housing
b=Big('HOUS',2); OW,OH=420,292; IW,IH=216,134
o0,o1,o2=hexo(OW,OH,10),hexo(OW+10,OH+10,10),hexo(OW-6,OH-6,10); rim=hexo(OW-34,OH-34,8); mid=hexo(330,218,8); inn=hexo(IW+44,IH+40,8); mouth=hexo(IW,IH,12)
ringwall(b,o2,4700,o0,5010,H,True); ringwall(b,o0,5010,o1,5016,W2,True); ringwall(b,o1,5016,o1,5060,W,True); ringwall(b,o1,5060,o0,5068,W,True); ringwall(b,o0,5068,rim,5070,W,True); ringwall(b,rim,5070,rim*.99,5046,K,True)
# funnel in three steps, each wall ribbed
R0=[rim*.99,hexo(370,252,8),mid,hexo(292,188,8),inn]; Z0=[5046,5010,4966,4926,4896]
for i in range(4): ringwall(b,R0[i],Z0[i],R0[i+1],Z0[i+1],K,True)
for i,(st,dp) in enumerate(((3.4,3.),(4.2,3.6),(3.4,2.6),(4.2,2.4))): # ribs down the slopes
    a,da,na=along(hexo(*[(OW-38,OH-38),(370,252),(330,218),(292,188)][i]),st); q=[(370,252),(330,218),(292,188),(IW+44,IH+40)][i]; k=len(a); c,_,_=along(hexo(*q),1.,.0); 
    Lc=np.linspace(0,len(c)-1,k).astype(int); c=c[Lc]; p=np.column_stack([a,np.full(k,Z0[i])]); r=np.column_stack([c,np.full(k,Z0[i+1])]); u=nrm(r-p); w=nrm(np.cross(u,np.column_stack([da,np.zeros(k)]))); w=w*np.where(w[:,2:3]<0,-1,1); s=np.cross(w,u); b.boxes((p+r)/2+w*dp*.4,np.column_stack([np.linalg.norm(r-p,axis=1),np.full(k,st*.36),np.full(k,dp)]),D if i%2 else D2,R=np.stack([u,s,w],2))
beam(b,hexo(332,220,8),4972,8,9,W2,True,None); beam(b,hexo(262,176,8),4900,7,9,W2,True,WHT)
# white trusses standing in front of the black walls
for w0,h0,z0,w1,h1,z1,n in((372,254,5018,318,208,4960,34),):
    a,_,_=along(hexo(w0,h0),(w0+h0)*1.45/n/1.0); c,_,_=along(hexo(w1,h1),(w1+h1)*1.45/n/1.0,.5); k=min(len(a),len(c)); p=np.column_stack([a[:k],np.full(k,z0)]); q=np.column_stack([c[:k],np.full(k,z1)]); b.rods(p,q,1.15,S,8); b.rods(q,np.roll(p,-1,0),1.15,S,8); b.rods(q,np.roll(q,-1,0),1.3,S,8)
# the rods: eight combs, nine or ten rods each and three deep, all pointing at the middle
def comb(c,ang,n,pitch,L,rows=3):
    d=A(math.cos(ang),math.sin(ang),0); s=A(-d[1],d[0],0); c=A(*c)
    for r in range(rows):
        t=(np.arange(n)-(n-1)/2)*pitch; base=c+s*t[:,None]+A(0,0,1)*(r*-9.)+d*(r*2.5); tip=base-d*(L-r*5)-A(0,0,L*.10); b.rods(base,base+(tip-base)*.62,1.35,S,10); b.rods(base+(tip-base)*.62,tip,.85,S2,8); b.rods(base+(tip-base)*.30,base+(tip-base)*.36,1.8,D2,10); b.rods(tip,tip-d*2.4,1.15,S,8); b.boxes(base,[(6,pitch*.72,6)],W2,R=[np.stack([d,s,A(0,0,1)],1)]*n)
    b.box(c+d*5+A(0,0,-9),(7,n*pitch+6,30),D2,R=np.stack([d,s,A(0,0,1)],1),bev=1.); b.boxes([c+d*1.2+s*t_+A(0,0,7.5) for t_ in(-n*pitch*.36,0,n*pitch*.36)],[(1,2.4,1.)],AMB,R=[np.stack([d,s,A(0,0,1)],1)]*3)
sl=math.atan2(218*.5-218*.085,330*.5-330*.30); na=math.pi/2-sl
for sx in(1,-1):
    comb((sx*148,0,4946),0 if sx>0 else pi,9,4.6,44)
    for sy in(1,-1): comb((sx*124,sy*62,4946),math.atan2(sy*math.sin(na)*1.0,sx*math.cos(na)),10,4.6,46)
for sy in(1,-1):
    for x in(-46,0,46): comb((x,sy*101,4946),sy*pi/2,7,4.6,26,2)
# the plates at the sides: berth number, the port's own round sign
for sx in(1,-1):
    with b.at((sx*184,0,5046)):
        b.box((0,0,0),(34,46,10),W,bev=2.5); b.box((0,0,5.5),(27,27,1.6),W2,bev=1.2); b.boxes([(sx*(-19),y,3) for y in(-15,-5,5,15)],[(5,6,7)],D2,bev=.6); b.boxes([(sx*-22,y,6.4) for y in(-15,-5,5,15)],[(.8,4,.8)],CYA); b.boxes([(sx*9,y,1.) for y in(-34,34)],[(22,18,13)],W,bev=3); b.boxes([(sx*12,y,7.8) for y in(-34,34)],[(10,8,.8)],WIN)
    b.boxes([(sx*(206),y,5030) for y in np.linspace(-20,20,7)],[(3,2.6,30)],S2,bev=.3)
b.add([(184-11,-11,5053.2),(184+11,-11,5053.2),(184+11,11,5053.2),(184-11,11,5053.2)],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],'DECAL_07'); t=np.linspace(0,2*pi,7)
for r_,m_ in((10.6,'PLAIN_33506e_.5'),(8.6,W2),(7.6,'PLAIN_33506e_.5'),(5.4,W2)): b.poly(np.column_stack([-184+r_*np.cos(t[:-1]+pi/6),r_*np.sin(t[:-1]+pi/6),np.full(6,5053.0+.12*(12-r_)*.4)]),m_)
b.rods([(-184,-13,5053.6),(-184-13,0,5053.6)],[(-184,13,5053.6),(-184+13,0,5053.6)],.5,'PLAIN_33506e_.5',6)
# boxes with solar leaves along the upper and lower rim, machinery between them
for sy in(1,-1):
    for x in np.linspace(-104,104,6):
        b.box((x,sy*(OH/2+9),5040),(33,16,38),W,bev=1.6); b.boxes([(x+dx,sy*(OH/2+17.6),5040) for dx in(-11.4,-3.8,3.8,11.4)],[(6.8,.7,31)],P_,bev=0); b.boxes([(x+dx,sy*(OH/2+17.9),5040) for dx in(-15.2,-7.6,0,7.6,15.2)],[(.5,.8,32)],S)
    for x in np.linspace(-125,125,7): b.boxes([(x,sy*(OH/2+6),5046),(x+2.5,sy*(OH/2+12),5034),(x-2,sy*(OH/2+11),5054)],[(7,10,24),(3,6,10),(4,5,6)],D2,bev=.5)
    b.rods([(-128,sy*(OH/2+2+3*i),5069) for i in range(3)],[(128,sy*(OH/2+2+3*i),5069) for i in range(3)],.7,S2,8)
# the rims along the slants: a toothed row, lamps
p,d,n=along(hexo(OW+12,OH+12),6.2); m=(np.abs(p[:,0])>OW*.31)&(np.abs(p[:,1])>OH*.10); b.boxes(np.column_stack([p[m]-n[m]*1.8,np.full(m.sum(),5038)]),[(3.6,5.,44)],W,R=[fr3(a,c) for a,c in zip(d[m],n[m])],bev=.7); b.boxes(np.column_stack([p[m]-n[m]*4.6,np.full(m.sum(),5054)])[::3],[(1.6,.6,1.6)],WHT,R=[fr3(a,c) for a,c in zip(d[m][::3],n[m][::3])])
# round the outside: tanks, tubes, dishes down to the glass
for i in range(90):
    p,d,n=along(hexo(OW-2,OH-2),1.,rng.random()); j=rng.integers(len(p)); z=rng.uniform(4720,5000); s=rng.uniform(5,22); h=rng.uniform(3,9); b.boxes([(*(p[j]-n[j]*h*.45),z)],[(s,h,rng.uniform(5,30))],[W2,H,H2,D2][i%4],R=[fr3(d[j],n[j])],bev=.7)
p,d,n=along(hexo(OW+4,OH+4),46.); b.rods(np.column_stack([p,np.full(len(p),4705)]),np.column_stack([p,np.full(len(p),5005)]),2.2,W2,8)
# the collar in the glass: a ring of white hexagon plates and struts out to the shell
for q_ in([(290,4962),(326,4972),(330,4984),(326,4998),(290,4996),(284,4980),(290,4962)],[(432,4958),(520,4946),(528,4954),(526,4974),(432,4988),(426,4973),(432,4958)]): b.lathe(q_,W2,72,mats=[D2,H2,W,W,W,D2])
b.lathe([(326,4990),(432,4980)],'GLASS_clear',72); b.rods(np.stack([np.cos(x_:=np.arange(48)*pi/24+pi/48)*326,np.sin(x_)*326,np.full(48,4990)],-1),np.stack([np.cos(x_)*432,np.sin(x_)*432,np.full(48,4980)],-1),1.6,W2,6); b.lathe([(378,4984),(380,4984),(380,4988),(378,4988),(378,4984)],W2,72); a=np.arange(24)*pi/12; b.rods(np.stack([np.cos(a)*200,np.sin(a)*150,np.full(24,4850)],-1),np.stack([np.cos(a)*300,np.sin(a)*300,np.full(24,4968)],-1),3.2,W2,8); b.boxes(np.stack([np.cos(a)*410,np.sin(a)*410,np.full(24,4993)],-1),[(120,8,9)],W,R=[Rz(x) for x in a],bev=1.5); b.boxes(np.stack([np.cos(a+.13)*500,np.sin(a+.13)*500,np.full(24,4976)],-1),[(3,3,3)],[RED][0])
done(b)
# ------------------------------------------------ the throat
b=Big('THRO',3); w0,h0,w1,h1=IW,IH,166,126; Zs=np.arange(4896,4299,-24.); n=len(Zs); s_=lambda z: (z-4300)/596
def sec(z,g=0.): t=s_(z); t=t*t*(3-2*t); return hexo(w1+(w0-w1)*t+g*2,h1+(h0-h1)*t+g*2,9)
# the mouth: a steel ring in the shape of the port with lamps, small windows and cyan bars at the sides
ringwall(b,hexo(IW+44,IH+40,8),4896,hexo(IW+30,IH+26,10),4906,W2,True); ringwall(b,hexo(IW+30,IH+26,10),4906,hexo(IW+6,IH+4,12),4900,H,True); ringwall(b,hexo(IW+6,IH+4,12),4900,sec(4880),4880,D2,True)
p,d,nn=along(hexo(IW+18,IH+14),8.6); b.boxes(np.column_stack([p,np.full(len(p),4904.4)]),[(3.6,5.6,2.2)],D2,R=[fr3(a,c) for a,c in zip(d,nn)],bev=.4); b.boxes(np.column_stack([p,np.full(len(p),4905.8)])[::2],[(2.2,1.1,.6)],WHT,R=[fr3(a,c) for a,c in zip(d[::2],nn[::2])]); b.boxes([(sx*(IW/2+4),sy*30+y,4903) for sx in(1,-1) for sy in(1,-1) for y in(-6,-3,0,3,6)],[(6,1.1,1.4)],CYA)
for i in range(n-1): ringwall(b,sec(Zs[i],3),Zs[i],sec(Zs[i+1],3),Zs[i+1],K if i%2 else D,True)
for i,z in enumerate(Zs[1:]): beam(b,sec(z,3),z,4.6,6,W2 if i%3 else W,i%3==0,CYA if i%3==0 else None,False)
for i in range(n-1): # panels, rows of windows and pipes between the ribs
    z=(Zs[i]+Zs[i+1])/2; p,d,nn=along(sec(z,2.6),11.); k=rng.random(len(p)); R=np.array([fr3(a,c) for a,c in zip(d,nn)]); q=k<.55; b.boxes(np.column_stack([p+nn*.4,np.full(len(p),z)])[q],np.column_stack([rng.uniform(6,10,q.sum()),rng.uniform(1.,3.4,q.sum()),rng.uniform(8,17,q.sum())]),H2,R=R[q],bev=.3); q=(k>.55)&(k<.74); b.boxes(np.column_stack([p+nn*.5,np.full(len(p),z)])[q],[(8,1.4,3.)],GL,R=R[q]); b.boxes(np.column_stack([p+nn*1.3,np.full(len(p),z)])[q],[(6.6,.3,1.3)],WIN,R=R[q])
for sy in(1,-1): # the rails of the still carriage
    b.boxes([(x,sy*61.5,4612) for x in(-40,-34,34,40)],[(1.5,1.6,560)],S2,bev=.2); b.boxes([(sx*37,sy*63.4,z) for sx in(1,-1) for z in Zs[1:-1]],[(9.4,2.4,2.2)],W2,bev=.2); b.boxes([(sx*37,sy*62.6,z-12) for sx in(1,-1) for z in Zs[2:-1:2]],[(2.2,.5,3)],GRN)
for sg in(1,-1): # guide rails with running lamps, the way in
    P_l=[(sg*24,sec(z)[7*3][1]*1.0+3.2,z) for z in Zs]; b.rods(P_l[:-1],P_l[1:],1.4,W,8); b.boxes([(x,y+1.7,z) for x,y,z in P_l],[(1.6,.6,5)],GRN)
# the traffic gallery over the inner end: a bay of windows
b.box((0,69,4316),(60,13,24),W2,bev=2); b.box((0,66.2,4328.2),(52,4.4,.8),GL); b.boxes([(x,66.2,4328.6) for x in np.linspace(-24,24,7)],[(.6,4.6,1.2)],W); b.boxes([(0,63.4,4328.4)],[(50,.5,.5)],WIN)
done(b)
for i,z in enumerate((4752,4680,4608)): # the washing arches: they run along the ship while she waits
    b=Big(f'ARCH{i}',20+i); P=sec(z,-2.4); hh=P[:,1].max()-1
    beam(b,P,0,5.5,8,W,False,None,skip=lambda m:abs(m[1])>hh); p,d,nn=along(sec(z,-8.2),4.4); k_=np.abs(p[:,1])<hh-8; p,d,nn=p[k_],d[k_],nn[k_]; R=[fr3(a,c) for a,c in zip(d,nn)]; b.boxes(np.column_stack([p,np.zeros(len(p))]),[(3.6,1.4,2.2)],D2,R=R,bev=.3); b.boxes(np.column_stack([p+nn*.9,np.zeros(len(p))]),[(3.2,.5,.9)],(CYA,'EMIT_c9a0ff_5',WHT)[i],R=R)
    for t_ in(0,45,135,180,225,315): # consoles of the six booms: cheeks beside the arch, the swivel at radius 66, six and a half metres outwards of its middle
        e_=A(math.cos(math.radians(t_)),math.sin(math.radians(t_)),0); R=Rz(math.radians(t_)); r1=93-3.6*i if t_%180==0 else 80-1.6*i; q_=lambda r,t,z_: e_*r+R@A(0,t,0)+A(0,0,z_)
        b.boxes([q_((64.6+r1)/2,sg*2.35,6.2) for sg in(1,-1)],[(r1-64.6,.9,4.4)],Y_,R=[R]*2,bev=.25); b.boxes([q_(66,sg*2.95,6.5) for sg in(1,-1)],[(2.8,.6,2.8)],G_,R=[R]*2,bev=.2); b.boxes([q_(r1-3,0,4.9)],[(7,6.4,2.4)],G_,R=[R],bev=.4); b.boxes([q_(r1-1.2,0,7.8)],[(3,5.,3.6)],W2,R=[R],bev=.4)
        b.boxes([q_(r1-6-5*k,sg*2.9,6.4) for k in range(2) for sg in(1,-1)],[(2.6,.3,.7)],(CYA,'EMIT_c9a0ff_5',WHT)[i],R=[R]*4); b.rods([q_(r1-2,q,9.4) for q in(-1.4,0,1.4)],[q_(r1+6,q*1.5,8.6) for q in(-1.4,0,1.4)],.3,S2,8)
    done(b)
# ------------------------------------------------ the chamber that turns: a drum, open towards a = 0 (+x) for the way down
b=Big('DRUM',4); Rr=150; a0=math.atan2(66,150); n=64; prof=[(Rr,4296),(Rr,4240),(Rr+7,4234),(Rr+7,4214),(Rr,4208),(Rr,4120),(Rr+7,4114),(Rr+7,4094),(Rr,4088),(Rr,4000),(Rr+7,3994),(Rr+7,3974),(Rr,3968),(Rr,3900)]
b.lathe(prof,D,n,a0=a0,a1=2*pi-a0,mats=[D,W2,W,W2,D,W2,W,W2,D,W2,W,W2,D],flip=True); b.lathe([(r+16,z) for r,z in prof],H,n,a0=a0,a1=2*pi-a0,mats=[H,W2,W,W2,H,W2,W,W2,H,W2,W,W2,H])
b.lathe([(48,3900),(90,3902),(Rr+16,3900)],D2,n,mats=[D2,D2]); b.lathe([(48,3898),(Rr+16,3898)],H,n,flip=True); b.lathe([(108,4298),(Rr+16,4298)],D2,n,flip=True); b.lathe([(108,4300),(Rr+16,4300)],H,n); b.lathe([(48,3898),(48,3960),(30,3972),(0,3974)],W2,32)
for sg in(1,-1): # cheeks of the gate
    c=A(Rr+8,sg*66,0); b.boxes([c+A(0,sg*4,4099)],[(26,12,398)],W,bev=2.); b.boxes([c+A(-14,sg*0,z) for z in range(3930,4290,40)],[(2,3,26)],AMB)
for i in range(16):
    a=a0+(2*pi-2*a0)*(i+.5)/16; e=A(math.cos(a),math.sin(a),0); R=Rz(a); b.boxes([e*(Rr-2.5)+A(0,0,z) for z in(4268,4164,4044,3934)],[(5,22,40)],H2,R=[R]*4,bev=1.); b.boxes([e*(Rr-5.4)+A(0,0,z) for z in(4270,4166,4046)],[(.6,17,3)],WIN,R=[R]*3); b.boxes([e*(Rr-6)+A(0,0,z) for z in(4224,4104,3984)],[(1,10,1.4)],WHT,R=[R]*3)
done(b)
print(len(OUT),'parts')
if arg('shot'):
    n=int(sys.argv[sys.argv.index('shot')+1]) if len(sys.argv)>sys.argv.index('shot')+1 else 0
    kit.light((0,0,4500),4e7,(.75,.88,1),60,'POINT'); kit.light((0,60,4950),1.5e7,(1,.9,.8),60,'POINT')
    v=[((20,40,5640),(0,-4,4700),20,'a'),((620,-560,5900),(0,0,5000),32,'b'),((30,20,4990),(0,0,4300),18,'c')][n]
    render(f'{os.environ["SCR"]}/hport_{v[3]}.jpg',v[0],v[1],v[2],(1280,540) if n!=1 else (1100,760),14,sun=(-.45,-.35,.62),sun_e=6,sky_e=.12,sky=(.25,.5,.65))
else: bake_ao(OUT,16,24); export('hel_port',OUT)
