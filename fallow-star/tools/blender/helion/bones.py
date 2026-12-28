"""AURELIA SPHERE, the big single pieces of picture 01: the broad white bow from pole to pole, the thin one across from it, four fins, the full circle, the knot of platforms in the middle, the long mast.
True places, metres: Blender (x,y,z) = city (x,-z,y); z is the axle. bones.py [shot] -> raw/hel_bones.glb"""
from hk import *
reset(); rng=np.random.default_rng(11)
W='MEGA_dfe3e4_.42_.08_w'; W2='MEGA_c3c9cc_.5_.15_w'; H='MEGA_a9b0b3_.52_.35_h'; H2='MEGA_8d959a_.55_.4_h'; D='MEGA_2b3034_.6_.5_d'; D2='MEGA_454c52_.55_.5_d'; R_='MEGA_9aa19f_.7_.1_r'; GL='PLAIN_0b1218_.08_.2'; WIN='EMIT_ffd9a8_2.2'; CYA='EMIT_9fe2ff_3'; RED='EMIT_ff3a22_9'; WHT='EMIT_eaf4ff_6'; ORA='EMIT_ff7a3a_7'
OUT=[]
def done(b): o=b.build(); OUT.append(o); return o
def curve(R,ax,a0,a1,n):
    """a circle round `ax` (unit) between two angles: places, sideways (along ax), outwards, forwards"""
    ax=nrm(A(*ax)); u=nrm(np.cross(ax,A(0,0,1)) if abs(ax[2])<.95 else A(1,0,0)); v=np.cross(ax,u); t=np.linspace(a0,a1,n); r=np.cos(t)[:,None]*u+np.sin(t)[:,None]*v; f=-np.sin(t)[:,None]*u+np.cos(t)[:,None]*v; return r*R,np.tile(ax,(n,1)),r,f,t
def band(b,C,w,th,prof,mats,uvw=True):
    """prof in shares of half width and thickness; w, th for every station"""
    O,N,H_,F,t=C; prof=np.asarray(prof,float); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(O,axis=0),axis=1))]); P=O[:,None]+N[:,None]*(prof[None,:,0:1]*w[:,None,None])+H_[:,None]*(prof[None,:,1:2]*th[:,None,None])
    for j in range(len(prof)-1):
        s=.5*(np.linalg.norm(P[:,j+1]-P[:,j],axis=1).max()); mid=.5*(prof[j,0]+prof[j+1,0]); U=np.stack([np.stack([L,mid*0+prof[j,0]*w],-1),np.stack([L,prof[j+1,0]*w+(0 if abs(prof[j+1,0]-prof[j,0])>.02 else (prof[j+1,1]-prof[j,1])*th)],-1)],1); b.sheet(P[:,j:j+2],mats[j],U,True)
    return P
def across(b,C,i,w,th,m,half=5.,deep=9.,out=False):
    """a rib across the inside of a band at station i"""
    O,N,H_,F,t=C; o,n,h,f=O[i],N[i],H_[i],F[i]; R=np.stack([f,n,h],1); s=1 if out else -1; b.boxes([o+h*s*(th[i]*(.9 if not out else 1.)+deep*.3)],[(half*2,w[i]*1.5,deep)],m,R=[R],bev=1.)
# ------------------------------------------------ the great bow: pole to pole, 380 m wide in the middle, a point at each end
def bow(name,R,th0,W0,T0,pw,n,ribs,open_=True):
    b=Big(name,3); a=math.radians(th0); e=A(math.cos(a),math.sin(a),0); ax=A(-math.sin(a),math.cos(a),0) # the axis of the circle lies on the equator, a quarter turn on
    O,N,H_,F,t=C=curve(R,ax,0,1,2); t=np.linspace(-pi/2+.012,pi/2-.012,n); r=np.cos(t)[:,None]*e+np.sin(t)[:,None]*A(0,0,1); f=-np.sin(t)[:,None]*e+np.cos(t)[:,None]*A(0,0,1); C=(r*R,np.tile(np.cross(r[0],f[0]),(n,1))*1.,r,f,t); c=np.cos(t); w=np.maximum(W0/2*c**pw,5.); th=np.maximum(T0*c**.6,5.)
    prof=[(1,0),(.985,.34),(.93,.55),(.50,.84),(.46,.80),(.20,.92),(.0,.94),(-.20,.92),(-.46,.80),(-.50,.84),(-.93,.55),(-.985,.34),(-1,0),(-.95,-.42),(-.72,-.78),(-.30,-1.),(.30,-1.),(.72,-.78),(.95,-.42),(1,0)]; m=[W2,W,W,D2,W,W,W,W,D2,W,W,W2,D2,H,H,R_,H,H,D2]
    band(b,C,w,th,prof,m)
    for i in range(3,n-3,ribs): across(b,C,i,w,th,W2,3.6,T0*.42)
    # long dark slots along the back with light in them, and hexagon hatches between
    k=(n-1)//ribs
    for i in range(ribs,n-ribs,ribs):
        o,nn,h,ff=C[0][i],C[1][i],C[2][i],C[3][i]; Q=np.stack([ff,nn,h],1); ww=w[i]; L=R*(t[1]-t[0])*ribs
        if ww<40: continue
        for sg in(1,-1): b.boxes([o+nn*sg*ww*.48+h*th[i]*.845],[(L*.62,ww*.030,1.2)],WIN if (i//ribs)%3 else CYA,R=[Q]); b.boxes([o+nn*sg*ww*.965+h*th[i]*.44],[(6,6,5)],RED if (i//ribs)%4==0 else D2,R=[Q],bev=.8)
        if open_:
            for sg in(1,-1):
                q=o+nn*sg*ww*.72+h*th[i]*.70; up=nrm(h*(.43*ww)+nn*sg*(.29*th[i])); s_=nrm(np.cross(up,ff)); g=math.sqrt(3); a6=ww*.17; T=np.arange(6)*pi/3; E=np.cos(T)[:,None]*ff+np.sin(T)[:,None]*s_
                for x in(-L*.25,L*.25):
                    q2=q+ff*x; dr=x*x/(2*R); q2=q2-h*dr; b.add(np.vstack([q2+E*a6*1.12+up*.4,q2+E*a6*1.0+up*2.2,q2+E*a6*.86+up*2.2,q2+E*a6*.80-up*.2]),[[j*6+i_,j*6+(i_+1)%6,(j+1)*6+(i_+1)%6,(j+1)*6+i_] for j in range(3) for i_ in range(6)],np.zeros((24,2)),W2); b.add(q2+E*a6*.82+up*.7,[list(range(6))],np.zeros((6,2)),GL); b.rods([q2+E[j]*a6*.8+up*1. for j in range(3)],[q2-E[j]*a6*.8+up*1. for j in range(3)],1.,D2,6)
    # machinery on the inside
    for i in range(6,n-6,2):
        if w[i]<50: continue
        o,nn,h,ff=C[0][i],C[1][i],C[2][i],C[3][i]; Q=np.stack([ff,nn,h],1); k_=5; x=rng.uniform(-.24,.24,k_); z=rng.uniform(6,18,k_); b.boxes([o+nn*x[j]*w[i]-h*(th[i]+z[j]/2-.5) for j in range(k_)],np.column_stack([rng.uniform(8,34,k_),rng.uniform(8,26,k_),z]),H2 if i%4 else D2,R=[Q]*k_,bev=.8)
    done(b)
bow('ARC',4860,75,380,46,.85,97,3); bow('ARC2',4830,212,150,24,.9,81,4,False)
# ------------------------------------------------ four fins like crescents, at 38 degrees north and south
def fin(name,lat,a0,a1,wm,T):
    b=Big(name,5); l=math.radians(lat); n=61; t=np.linspace(math.radians(a0),math.radians(a1),n); R=4790; r=np.stack([np.cos(t)*math.cos(l),np.sin(t)*math.cos(l),np.full(n,math.sin(l))],-1); f=np.stack([-np.sin(t),np.cos(t),t*0],-1); N=np.cross(r,f); s=np.sin(np.linspace(0,pi,n)); w=np.maximum(wm/2*s**.8,4); th=np.maximum(T*s**.5,4); C=(r*R,N,r,f,t)
    band(b,C,w,th,[(1,0),(.94,.5),(.3,.95),(-.5,.8),(-.96,.4),(-1,0),(-.8,-.7),(0,-1),(.8,-.6),(1,0)],[W2,W,W,W,W2,D2,H,H,D2])
    for i in range(3,n-3,3): across(b,C,i,w,th,W2,3.,T*.4)
    for i in range(6,n-6,6): o=C[0][i]+C[2][i]*th[i]*.95+N[i]*w[i]*.05; b.boxes([o],[(60,3,1.6)],WIN,R=[np.stack([f[i],N[i],r[i]],1)])
    done(b)
fin('FIN0',38,95,205,210,26); fin('FIN1',38,262,338,150,22); fin('FIN2',-38,-28,62,190,26); fin('FIN3',-38,150,262,230,28)
# ------------------------------------------------ the full circle: a lattice girder of three chords
b=Big('HOOP',6); a=math.radians(-20); C=curve(4820,(-math.sin(a),math.cos(a),0),0,2*pi,181); O,N,H_,F,t=C; ch=[(0,11),(-9.5,-6),(9.5,-6)]
for n_,h_ in ch: P=O+N*n_+H_*h_; k=np.linspace(0,2*pi,9); b.sheet(P[:,None]+(np.cos(k)[None,:,None]*N[:,None]+np.sin(k)[None,:,None]*H_[:,None])*2.2,W2,np.stack(np.broadcast_arrays((t*4820)[:,None],(k*2.2)[None]),-1),flip=True)
for j in range(3):
    p,q=ch[j],ch[(j+1)%3]; X=O+N*p[0]+H_*p[1]; Y=O+N*q[0]+H_*q[1]; b.rods(X[:-1],Y[1:],1.,D2,5); b.rods(X[:-1],Y[:-1],.9,W2,5)
b.boxes(O[::15],[(34,34,30)],W,R=[np.stack([F[i],N[i],H_[i]],1) for i in range(0,181,15)],bev=5); b.boxes([O[i]+H_[i]*17 for i in range(0,181,15)],[(5,5,4)],RED); done(b)
# ------------------------------------------------ the knot: platforms that run through each other
def slab(b,gr,c,R,L,w,h,m=W,tip=.55,win=True,deck=True):
    """a long bevelled hexagon plate with its machinery"""
    with b.at(c,R):
        y=w/2; x=L/2; c_=min(w*tip,x*.6); P=[(-x,-y*.28),(-x+c_,-y),(x-c_,-y),(x,-y*.28),(x,y*.28),(x-c_,y),(-x+c_,y),(-x,y*.28)]; Q=[(p*.985,q*.94) for p,q in P]
        def ring(P0,z0,P1,z1,mm,seg=1):
            k=len(P0); Lx=0
            for i in range(k):
                j=(i+1)%k; d=math.hypot(P0[j][0]-P0[i][0],P0[j][1]-P0[i][1]); s=math.hypot(z1-z0,.06*w*.5); b.add([(*P0[i],z0),(*P0[j],z0),(*P1[j],z1),(*P1[i],z1)],[[0,1,2,3]],[(Lx,z0),(Lx+d,z0),(Lx+d,z1),(Lx,z1)],mm); Lx+=d
        I=[(p*.93,q*.86) for p,q in P]; ring(I,-h*.5,P,-h*.28,D2); ring(P,-h*.28,P,h*.22,m); ring(P,h*.22,Q,h*.36,W2); ring(Q,h*.36,Q,h*.5,m); b.poly([(*p,h*.5) for p in Q],R_ if deck else m); b.poly([(*p,-h*.5) for p in I],D,True)
        if deck: # what stands on it, above and below
            n=int(L*w/(420 if gr==0 else 900)); X=b.r.uniform(-x+c_*.7,x-c_*.7,n); Y=b.r.uniform(-y*.78,y*.78,n); dx=b.r.uniform(8,46,n); dy=b.r.uniform(6,26,n); dz=b.r.gamma(2.2,5,n)+3; k=b.r.random(n)
            for mm,lo,hi in((W2,0,.38),(H,.38,.72),(D2,.72,.88),(H2,.88,1.)): q=(k>=lo)&(k<hi); b.boxes(np.column_stack([X,Y,h*.5+dz/2])[q],np.column_stack([dx,dy,dz])[q],mm,bev=.9 if gr==0 and mm!=H2 else 0.)
            n=int(L*w/(700 if gr==0 else 1800)); X=b.r.uniform(-x+c_,x-c_,n); Y=b.r.uniform(-y*.7,y*.7,n); dz=b.r.uniform(4,26,n); b.boxes(np.column_stack([X,Y,-h*.5-dz/2]),np.column_stack([b.r.uniform(8,40,n),b.r.uniform(6,24,n),dz]),H2)
            for xx in np.arange(-x+c_,x-c_+1,64.): b.boxes([(xx,0,-h*.5-3)],[(5,w*.9,9)],W2,bev=0.); b.boxes([(xx,sg*y*1.0,-h*.02) for sg in(1,-1)],[(9,5,h*.62)],W2,bev=0.)
            b.boxes([(xx,sg*(y+.35),0) for sg in(1,-1) for xx in np.arange(-x+c_+16,x-c_,32.)],[(17,.8,1.5)],WIN if L%2>1 else CYA); b.boxes([(sg*x,0,0) for sg in(1,-1)],[(3,3,3)],ORA)
def knot(gr):
  global KB; b=KB=Big(f'KNOT{gr}',8); B=(lambda x:0.) if gr else (lambda x:x); rng=np.random.default_rng(23)
  S=[((0,0,60),(0,0,20),1500,190,26),((60,-40,-140),(8,-4,78),1320,160,24),((-80,60,250),(-6,10,140),1180,130,22),((0,0,-330),(4,6,44),980,150,24),((140,80,130),(0,64,105),900,96,18),((-170,-60,-60),(0,-58,30),1040,110,20),((40,190,20),(72,0,12),860,84,18),((-20,-210,120),(-66,8,62),940,92,18),((230,-120,-250),(30,20,160),760,86,16),((-260,120,-210),(-24,-30,110),820,96,18),((90,20,420),(6,-12,95),700,110,20),((-60,-30,-520),(-8,4,15),620,96,18),((310,190,190),(12,80,40),520,60,14),((-330,-170,90),(-20,72,120),560,64,14)]
  for c,(rx,ry,rz),L,w,h in S: slab(b,gr,c,Rz(math.radians(rz))@Ry(math.radians(ry))@Rx(math.radians(rx)),L,w,h,W if L>800 else W2)
  b.lathe([(66,-640),(120,-600),(120,-560),(92,-540),(92,-360),(150,-340),(172,-300),(172,-230),(118,-200),(104,-60),(164,-30),(186,0),(186,60),(164,90),(104,120),(104,300),(150,330),(150,390),(96,420),(80,600),(110,630),(110,660),(60,690)],W,48,mats=[H2,W,W2,H,W2,W,H,W,D2,W2,W,H,W,W2,D2,W2,W,W2,H,W2,W,H2])
  for i in range(12):
      with b.at((0,0,0),Rz(i*pi/6)): b.boxes([(188,0,30),(174,0,-265),(152,0,360)],[(9,26,44),(8,22,50),(8,20,44)],H2,bev=2); b.boxes([(193,y,z) for y in(-8,0,8) for z in(18,30,42)],[(.8,5,3)],WIN); b.rod((104,0,120),(150,0,330),4,W2,6); b.rod((92,0,-540),(150,0,-340),4,D2,6)
  n=70; p=nrm(rng.normal(size=(n,3))); r=rng.uniform(200,620,n); b.boxes(p*r[:,None],[(3.4,3.4,3.4)],ORA)
  for i in range(26 if gr==0 else 12): # girders from one platform to the next
      p=nrm(rng.normal(size=3)); q=nrm(p+rng.normal(size=3)*.8); u=p*rng.uniform(170,420); v=q*rng.uniform(360,800); w=nrm(v-u); s=nrm(np.cross(w,A(.3,.5,.8))); h=np.cross(w,s); k=int(np.linalg.norm(v-u)/22)+1; T=np.linspace(0,1,k+1)[:,None]; X=u+(v-u)*T
      for a_,c_ in((7,7),(-7,7),(-7,-7),(7,-7)): b.rod(u+s*a_+h*c_,v+s*a_+h*c_,1.7,W2,6 if gr==0 else 3)
      b.rods(X[:-1]+s*7+h*7,X[1:]-s*7+h*7,.9,D2,4); b.rods(X[:-1]-s*7-h*7,X[1:]+s*7-h*7,.9,D2,4); b.rods(X[:-1]+s*7-h*7,X[1:]+s*7+h*7,.9,D2,4); b.rods(X[:-1]-s*7+h*7,X[1:]-s*7-h*7,.9,D2,4)
  done(b)
knot(0); knot(1)
# ------------------------------------------------ the long mast: two of the spokes go on far beyond the glass, as lattice with knots on it; along +x from 5,300 to 6,900
b=Big('LONG',9); X=np.arange(5300,6700,32.); r=np.interp(X,[5300,5700,6700],[34,26,9]); T=np.arange(4)*pi/2+pi/4
for a in T: P=np.stack([X,np.cos(a)*r,np.sin(a)*r],-1); b.rods(P[:-1],P[1:],2.4*np.interp(X[:-1],[5300,6700],[1,.55]),W2,8)
for i in range(len(X)-1):
    P=np.stack([np.full(4,X[i]),np.cos(T)*r[i],np.sin(T)*r[i]],-1); Q=np.stack([np.full(4,X[i+1]),np.cos(T)*r[i+1],np.sin(T)*r[i+1]],-1); b.rods(P,np.roll(P,1,0),1.1,D2,5); b.rods(P,np.roll(Q,1 if i%2 else -1,0),1.,D2,5)
for x,s in((5480,1.),(5800,.8),(6120,.62),(6420,.46)):
    b.lathe([(40*s,-26*s),(62*s,-18*s),(66*s,0),(62*s,18*s),(40*s,26*s)],W,28,(x,0,0),Ry(pi/2)); b.boxes([(x,math.cos(a)*66*s,math.sin(a)*66*s) for a in np.arange(8)*pi/4],[(20*s,14*s,14*s)],H2,R=[Rx(a) for a in np.arange(8)*pi/4],bev=2*s); b.boxes([(x+24*s,math.cos(a)*50*s,math.sin(a)*50*s) for a in np.arange(4)*pi/2],[(4,4,4)],RED)
    for a in(0,pi/2,pi,3*pi/2): # little cross arms
        d=A(0,math.cos(a),math.sin(a)); b.rod(A(x,0,0)+d*60*s,A(x,0,0)+d*190*s,3.*s,W2,8,r2=1.2*s); b.boxes([A(x,0,0)+d*190*s],[(9*s,9*s,9*s)],W,bev=1.5*s)
b.rod((6690,0,0),(6900,0,0),3.2,W2,8,r2=.8); b.box((6901,0,0),(4,4,4),RED); done(b)
if arg('shot'):
    import mathutils
    for o in OUT: o.hide_render=True
    def sh(names,out,c,l,le=40,res=(1100,700)):
        for o in OUT: o.hide_render=o.name not in names
        render(f'{os.environ["SCR"]}/{out}.jpg',c,l,le,res,12,sun=(-.5,-.55,.6),sun_e=4.5,sky_e=.25,sky=(.3,.36,.42))
    kit.bpy.context.scene.world=None
    sh({'KNOT0'},'hb_knot',(1500,-1500,900),(0,0,0),40); a=math.radians(75); sh({'ARC'},'hb_arc',(5600*math.cos(a+.18),5600*math.sin(a+.18),900),(4860*math.cos(a),4860*math.sin(a),300),30)
else:
    bake_ao(OUT,20,120); export('hel_bones',OUT)
