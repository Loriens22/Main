"""AURELIA SPHERE, the bones: bands, spokes, axle, the white bows and fins, the tangle in the middle. Pictures 01 (all of it from outside) and 03, 06, 07 (what the hulls look like from close by).
Sector pieces are laid out flat: x along, y across (game n = -y), z up, floor at z 0; they are widened below the floor so that neighbours meet on the circle.
frame.py [shot] -> raw/hel_frame.glb"""
from hk import *
reset(); rng=np.random.default_rng(7)
W='MEGA_d6dadb_.46_.1_w'; W2='MEGA_c3c9cc_.5_.15_w'; H='MEGA_a9b0b3_.52_.35_h'; H2='MEGA_8d959a_.55_.4_h'; D='MEGA_2b3034_.6_.5_d'; D2='MEGA_454c52_.55_.5_d'; R_='MEGA_9aa19f_.7_.1_r'; GL='PLAIN_0b1218_.08_.2'; WIN='EMIT_ffd9a8_2.2'; CYA='EMIT_9fe2ff_3'; RED='EMIT_ff3a22_9'; WHT='EMIT_eaf4ff_6'
OUT=[]
def fit(o,R):
    """neighbours on a circle of radius R meet: wider below the floor, narrower above"""
    me=o.data; n=len(me.vertices); a=np.empty(n*3,np.float32); me.vertices.foreach_get('co',a); a=a.reshape(-1,3); a[:,0]*=(R-a[:,2])/R; me.vertices.foreach_set('co',a.reshape(-1)); me.update(); OUT.append(o); return o
def done(b): o=b.build(); OUT.append(o); return o
def mir(P): return [(-n,h) for n,h in P[::-1]]
def clutter(b,x0,x1,y0,y1,z,s,n,m,up=1,big=(2.,9.),hi=(.8,3.5)):
    """boxes of machinery standing on a flat place"""
    c=np.column_stack([b.r.uniform(x0,x1,n),b.r.uniform(y0,y1,n),np.zeros(n)]); d=np.column_stack([b.r.uniform(*big,n),b.r.uniform(*big,n)*.6,b.r.uniform(*hi,n)]); c[:,2]=z+up*d[:,2]/2; b.boxes(c,d,m,bev=.12)
# ---------------------------------------------------------------- the main band
L=4600*math.radians(1.2)
SIDE=[(270,0),(272,1.6),(282,1.6),(285,-.8),(285,-9),(281,-12),(266,-13.5),(266,-25),(279,-29)]                                  # rim, slot
def girdle(q):
    b=Big(f'GIRD{q}',10+q); x0,x1=-L/2,L/2; ov=[(262+17*math.cos(a),-44+17*math.sin(a)) for a in np.linspace(math.radians(62),math.radians(-98),13 if q==0 else 6 if q==1 else 3)]; under=[(258,-61.5),(244,-64),(150,-97),(144,-104),(92,-106)]; keel=[(70+22*math.cos(a),-106+22*math.sin(a)) for a in np.linspace(0,-pi,11 if q==0 else 6 if q==1 else 3)]; mid=[(48,-106),(20,-106),(16,-99),(-16,-99)]
    if q==2:
        P=[(270,0),(284,1.6),(285,-10),(266,-13),(266,-26),(279,-34),(276,-54),(244,-64),(150,-97),(92,-106),(70,-126),(48,-106),(0,-101)]; P=P+mir(P)[1:]; b.ext(P,x0,x1,H,mats=[W,W,D,D,H,H,H2,H,H,H2,H2,D]+[D,H2,H2,H,H,H2,H,H,D,D,W,W]); fit(b.build(),4600); return
    for sg in(1,-1):
        P=SIDE if sg>0 else mir(SIDE); M=[W,W,W,W,D2,D2,D,H2]; b.ext(P,x0,x1,W,mats=M if sg>0 else M[::-1])
        b.ext(ov if sg>0 else mir(ov),x0,x1,W2,round_=True); U=[ov[-1]]+under; b.ext(U if sg>0 else mir(U),x0,x1,H,mats=([D,H2,H,D2,H]) if sg>0 else [H,D2,H,H2,D]); b.ext(keel if sg>0 else mir(keel),x0,x1,H2,round_=True)
        b.ext([(92,-106),keel[0]] if sg>0 else mir([(92,-106),keel[0]]),x0,x1,D); b.ext([keel[-1]]+mid[:3] if sg>0 else mir([keel[-1]]+mid[:3]),x0,x1,D2)
    b.ext(mid[2:],x0,x1,D)
    # ribs: broad collars that follow the whole underside, two to a sector
    OL=[(286.5,-10),(286.5,-13),(283,-30),(281,-46),(272,-60),(254,-68),(150,-102.5),(118,-112),(96,-131),(44,-131),(24,-112),(0,-108)]; OL=OL+mir(OL)[1:]; IL=[(n*.985,h+9) for n,h in OL]
    for x,w in((-L/4,3.4),(L/4,3.4)) if q==0 else ((-L/4,3.2),(L/4,3.2)):
        b.ext(OL,x-w,x+w,W2)
        for s_ in(-1,1):
            a=np.array(OL); c=np.array(IL); P=np.stack([np.column_stack([np.full(len(a),x+s_*w),-a[:,0],a[:,1]]),np.column_stack([np.full(len(c),x+s_*w),-c[:,0],c[:,1]])],1); b.sheet(P,D2,smooth=False,flip=s_>0)
        if q==0:
            for sg in(1,-1): b.boxes([(x,-sg*n,h) for n,h in((287,-20),(268,-66.5),(205,-88),(132,-110.5),(70,-132))],[(9.5,3,11),(9,8,5),(9,10,6),(9,9,5),(10,14,4)],W,bev=.6)
    if q<2:
        for sg in(1,-1):
            # a bulge with oval windows, and dark arcs let into it
            n=8 if q==0 else 4
            for x in np.linspace(x0,x1,9)[:-1]+L/16:
                if q==0:
                    c=A(x,-sg*(262+17.05*math.cos(-.25)),-44+17.05*math.sin(-.25)); w=nrm(A(0,-sg*math.cos(-.25),math.sin(-.25))); up=np.cross(w,A(1,0,0)); t=np.linspace(0,2*pi,17)[:-1]; e=np.cos(t)[:,None]*A(1,0,0)*3.4+np.sin(t)[:,None]*up*1.7; b.add(np.vstack([c+e*1.16+w*.05,c+e+w*.35]),[[i,(i+1)%16,(i+1)%16+16,i+16] if sg*up[2]>0 else [i+16,(i+1)%16+16,(i+1)%16,i] for i in range(16)],np.zeros((32,2)),W2); b.add(c+e+w*.12,[list(range(16)) if sg*up[2]>0 else list(range(16))[::-1]],np.zeros((16,2)),GL)
            for x in(-L/2+6,-6,6,L/2-6) if q==0 else (0,):
                a=np.linspace(math.radians(60),math.radians(-95),12); P=[(262+17.35*math.cos(t),-44+17.35*math.sin(t)) for t in a]; b.ext(P if sg>0 else mir(P),x-.9,x+.9,D,round_=True)
            # the slot under the rim: strip lights, pipes, tanks
            b.boxes([(x,-sg*266.3,-17.5) for x in np.linspace(x0,x1,13)[:-1]+L/24],[(5.6,.5,.7)],CYA if sg>0 else WIN)
            if q==0:
                b.rods([(x0,-sg*267.4,-21.5),(x0,-sg*267.2,-23.4),(x0,-sg*268,-14.6)],[(x1,-sg*267.4,-21.5),(x1,-sg*267.2,-23.4),(x1,-sg*268,-14.6)],[.75,.5,.4],D2,8); b.boxes([(x,-sg*268.2,-19) for x in b.r.uniform(x0+4,x1-4,9)],np.column_stack([b.r.uniform(2,6,9),np.full(9,4.),b.r.uniform(3,8,9)]),H2,bev=.25)
                b.rods([(x,-sg*283,1.6) for x in np.linspace(x0,x1,17)[:-1]],[(x,-sg*283,2.75) for x in np.linspace(x0,x1,17)[:-1]],.09,D2,4); b.rods([(x0,-sg*283,2.75)],[(x1,-sg*283,2.75)],.11,W2,6)
            # honeycomb on the long slope: (244,-64) to (150,-97)
            u=nrm(A(0,sg*94,-33)); w=nrm(np.cross(A(1,0,0),u)); w=w*(1 if w[2]<0 else -1); c0=A(0,-sg*197,-80.5); a=5.6 if q==0 else 11.2; C=hexes(L-2,92,a); C=C[(np.abs(np.abs(C[:,0])-L/4)>6.4)]; k=b.r.random(len(C)); C=C[k>.10]; bosses(b,c0+C[:,:1]*A(1,0,0)+C[:,1:]*u,A(1,0,0) if sg*1>0 else A(-1,0,0),u,w,a,.55,H,k=.80,top=H)
            if q==0: # what stands between the combs: housings and vents
                n=9; t=b.r.uniform(-42,42,n); x=b.r.uniform(-L/2+4,L/2-4,n); R=np.stack([A(1,0,0),u,w],1); b.boxes([c0+x[i]*A(1,0,0)+t[i]*u+w*1.2 for i in range(n)],np.column_stack([b.r.uniform(3,9,n),b.r.uniform(2,6,n),b.r.uniform(1.6,3.2,n)]),D2,R=[R]*n,bev=.3)
        if q==0: # the flat belly: sockets, pipes, crawler rails, red lamps
            for x in(-L/4-24,24-L/4,L/4+24 if L/4+24<L/2 else 0): 
                for y in(-118,118): b.lathe([(8.2,.0),(8.2,1.6),(6.6,1.6),(6.2,-.6),(2.5,-.9),(2.2,.8),(0,.8)],D2,20,(x,y,-106.1),Rx(pi))
            b.rods([(x0,y,-104.5) for y in(-28,-24.5,24.5,28)],[(x1,y,-104.5) for y in(-28,-24.5,24.5,28)],[1.3,.8,.8,1.3],H2,8); b.rods([(x,-16,-100.5) for x in np.linspace(x0,x1,11)[:-1]],[(x,16,-100.5) for x in np.linspace(x0,x1,11)[:-1]],.45,W2,6)
            clutter(b,x0+3,x1-3,-14,14,-99,1,14,D2,up=-1); clutter(b,x0+3,x1-3,100,140,-106,1,8,H2,up=-1); clutter(b,x0+3,x1-3,-140,-100,-106,1,8,H2,up=-1); b.boxes([(0,0,-108.6),(-L/4,96,-133.6),(L/4,-96,-133.6)],[(.9,.9,.6)],RED)
    fit(b.build(),4600)
for q in(0,1,2): girdle(q)
# ---------------------------------------------------------------- the second band: thinner, blade-shaped
Lb=4380*math.radians(1.2)
def bough(q):
    b=Big(f'BOUG{q}',20+q); x0,x1=-Lb/2,Lb/2; S=[(148,0),(149.5,1.4),(156,1.4),(159,-1),(159,-7),(154,-11),(147,-12),(147,-20),(136,-24),(112,-27),(84,-50),(40,-60),(0,-61)]; M=[W,W,W,W,W,D2,D,H2,H,H,H,W2]
    if q==2: S=[(148,0),(159,1),(159,-8),(147,-13),(136,-24),(84,-50),(0,-61)]; M=[W,W,D,H2,H,H]
    b.ext(S+mir(S)[1:],x0,x1,H,mats=M+M[::-1])
    if q<2:
        OL=[(160,-8),(156,-14),(140,-27),(114,-31),(86,-54),(40,-64),(0,-65.4)]; OL=OL+mir(OL)[1:]; IL=[(n*.98,h+6) for n,h in OL]
        for x in(-Lb/4,Lb/4):
            b.ext(OL,x-2.1,x+2.1,W2)
            for s_ in(-1,1): a=np.array(OL); c=np.array(IL); b.sheet(np.stack([np.column_stack([np.full(len(a),x+s_*2.1),-a[:,0],a[:,1]]),np.column_stack([np.full(len(c),x+s_*2.1),-c[:,0],c[:,1]])],1),D2,smooth=False,flip=s_>0)
        for sg in(1,-1):
            b.boxes([(x,-sg*147.3,-16) for x in np.linspace(x0,x1,11)[:-1]+Lb/20],[(6.4,.5,.8)],WIN); u=nrm(A(0,sg*28,-23)); w=nrm(np.cross(A(1,0,0),u)); w=w*(1 if w[2]<0 else -1); a=5. if q==0 else 10.; C=hexes(Lb-2,33,a); C=C[np.abs(np.abs(C[:,0])-Lb/4)>5]; bosses(b,A(0,-sg*98,-38.5)+C[:,:1]*A(1,0,0)+C[:,1:]*u,A(sg,0,0),u,w,a,.45,H,k=.8)
            if q==0: b.rods([(x0,-sg*148.6,-14),(x0,-sg*148.4,-18.4)],[(x1,-sg*148.6,-14),(x1,-sg*148.4,-18.4)],[.4,.55],D2,8); b.rods([(x,-sg*157.4,1.4) for x in np.linspace(x0,x1,17)[:-1]],[(x,-sg*157.4,2.55) for x in np.linspace(x0,x1,17)[:-1]],.08,D2,4); b.rods([(x0,-sg*157.4,2.55)],[(x1,-sg*157.4,2.55)],.1,W2,6)
        if q==0: b.ext([(9*math.cos(a),-63+9*math.sin(a)) for a in np.linspace(0,-pi,9)],x0,x1,D2,round_=True); b.boxes([(x,y,-59) for x in(-30,-8,14,36) for y in(-52,52)],[(9,7,4)],H2,bev=.5); b.boxes([(0,0,-72.4)],[(.8,.8,.5)],RED)
    fit(b.build(),4380)
for q in(0,1,2): bough(q)
# ---------------------------------------------------------------- spokes: a pillar of four legs round glass shafts, 120 m to a piece; z along it
def spoke(q):
    b=Big(f'SPOK{q}',30+q); h=60; n8=[(45*math.cos(pi/8+i*pi/4),45*math.sin(pi/8+i*pi/4)) for i in range(8)]
    if q==2: b.prism(n8,-h,h,W2,bottom=False); done(b); return
    for i in range(4): # legs
        a=i*pi/2+pi/4; Q=Rz(a); 
        with b.at((0,0,0),Q): b.prism([(31,-9),(44,-13),(49,-9),(49,9),(44,13),(31,9)],-h,h,W2,bottom=False); 
        if q==0:
            with b.at((0,0,0),Q): b.boxes([(49.3,0,z) for z in(-45,-15,15,45)],[(1.4,9,16)],H2,bev=.4); b.rods([(36,-11.8,-h),(36,11.8,-h)],[(36,-11.8,h),(36,11.8,h)],.9,D2,8)
        with b.at((0,0,0),Rz(i*pi/2)): # between them a glass shaft with a lift tube behind
            b.box((29,0,0),(1.,34,2*h),GL if q==0 else D); 
            if q==0:
                b.boxes([(30,y,0) for y in(-17,-8.5,0,8.5,17)],[(1.6,.7,2*h)],W2); b.boxes([(30,0,z) for z in np.arange(-h,h,7.5)+3.75],[(1.3,34,.5)],D2); b.boxes([(29.7,y,z) for y in(-12.7,-4.2,4.2,12.7) for z in np.arange(-h,h,15)+7.5 if b.r.random()<.55],[(.3,6.6,2.2)],WIN); b.rods([(37,y,-h) for y in(-9,9)],[(37,y,h) for y in(-9,9)],1.6,H2,10)
    for z in((-h+7,0,h-7) if q==0 else (0,)): # collars
        P=[(52,-4.4),(54.5,-2.6),(54.5,2.6),(52,4.4)]; b.lathe([(44,-4.4)]+P+[(44,4.4)],W,8 if q else 32,(0,0,z),Rz(pi/8)); 
    if q==0:
        for z in(-30,30): b.lathe([(41,-1.5),(47.5,-1.5),(47.5,1.5),(41,1.5)],D2,32,(0,0,z))
        for i in range(8): a=i*pi/4+pi/8; b.rods([(47*math.cos(a),47*math.sin(a),-52)],[(47*math.cos(a+pi/4),47*math.sin(a+pi/4),0)],.7,D2,6)
        b.boxes([(54.8*math.cos(a),54.8*math.sin(a),0) for a in(0,pi/2,pi,3*pi/2)],[(.6,.6,.6)],RED)
    done(b)
for q in(0,1,2): spoke(q)
# end node of a spoke outside the shell: z outwards, 0 at the shell
def head(q):
    b=Big(f'HEAD{q}',40+q); n=40 if q==0 else 16
    b.lathe([(58,-190),(64,-180),(64,-150),(46,-120),(40,-20),(92,-8),(96,0),(96,14),(84,22),(52,30),(44,60),(44,150),(66,170),(118,186),(124,200),(124,236),(112,250),(70,262),(66,300),(40,330),(12,344),(0,346)],W2,n,mats=[H,H,H,D2,D2,W,W,W,W,H2,H2,H,H,W,W,W,D2,H,D,D2,D2])
    if q==0:
        for i in range(8): 
            with b.at((0,0,0),Rz(i*pi/4)): b.box((82,0,100),(6,9,146),W2,Ry(.0),bev=1.); b.box((97,0,176),(44,8,9),W2,bev=1.); b.boxes([(126,0,218)],[(5,30,20)],D2,bev=.8); b.boxes([(128.4,y,218) for y in(-10,0,10)],[(.6,6,2.4)],WIN); b.box((124.6,18,196),(1,1,1),RED)
        for i in range(4):
            with b.at((0,0,0),Rz(i*pi/2+.3)): b.box((168,0,218),(84,3,46),'PLAIN_16243a_.25_.6',bev=.3); b.boxes([(168,y,218) for y in(-2.,2.)],[(86,1,2)],W2); b.rod((124,0,218),(214,0,218),2.2,W2,8)
        clutter(b,-30,30,-30,30,330,1,16,D2,hi=(6,22)); b.rod((0,0,340),(0,0,420),1.4,W2,8,r2=.5); b.box((0,0,421),(1.6,1.6,1.6),RED); b.lathe([(0,0),(14,3.4),(20,8.4),(20.6,8.4),(14,2.4),(0,-1)],W,28,(34,20,346),Ry(.6))
    done(b)
for q in(0,1): head(q)
# ---------------------------------------------------------------- axle: z along it, 100 m to a piece
def mast(q):
    b=Big(f'MAST{q}',50+q); n=32 if q==0 else 12 if q==1 else 6; b.lathe([(48,-50),(48,-38),(60,-34),(60,-22),(52,-18),(52,18),(60,22),(60,34),(48,38),(48,50)],H,n,mats=[D2,W2,W,W2,H,W2,W,W2,D2])
    if q==0:
        for i in range(12):
            with b.at((0,0,0),Rz(i*pi/6)): b.boxes([(53,0,0)],[(3.4,7,30)],H2,bev=.6); b.box((61,0,-28),(2.6,10,7),D2,bev=.4); b.box((61,0,28),(2.6,10,7),D2,bev=.4)
        for i in range(24):
            with b.at((0,0,0),Rz(i*pi/12+.13)): b.box((52.2,0,8 if i%2 else -8),(.6,3,1.4),WIN if i%3 else CYA)
        b.rods([(56*math.cos(a),56*math.sin(a),-50) for a in np.arange(6)*pi/3+.26],[(56*math.cos(a),56*math.sin(a),50) for a in np.arange(6)*pi/3+.26],1.3,D2,8)
    done(b)
for q in(0,1,2): mast(q)
print(len(OUT),'parts')
if arg('shot'):
    ks={'GIRD0':((160,-420,-330),(0,-60,-60)),'SPOK0':((150,-150,40),(0,0,0)),'HEAD0':((420,-420,330),(0,0,120)),'BOUG0':((110,-250,-190),(0,-30,-30))}
    for o in OUT: o.hide_render=True
    for k,(c,l) in ks.items():
        o=bpy.data.objects[k]; o.hide_render=False
        if k in('GIRD0','BOUG0','SPOK0'):
            cp=[]
            for i in(-1,1): o2=o.copy(); bpy.context.collection.objects.link(o2); d=L if k=='GIRD0' else Lb if k=='BOUG0' else 120; (setattr(o2,'location',(i*d,0,0) if k!='SPOK0' else (0,0,i*d))); cp.append(o2)
        render(f'{os.environ["SCR"]}/hf_{k}.jpg',c,l,40,(1100,700),12,sun=(.5,-.6,.35),sun_e=5,sky_e=.35); o.hide_render=True
        for o2 in cp if k!='HEAD0' else []: o2.hide_render=True
else:
    bake_ao(OUT,20,40); export('hel_frame',OUT)
