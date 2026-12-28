"""The free-running track of M2 and M3: beam, glass tube with dark ribs (picture 04), the change-over at the last stops, high forked pillars, the feet of the spokes with their arch over the middle strip. Pieces are 12 m long and stand on the line itself: z 0 is the level of the platforms. beam.py [shot N] -> raw/hel_beam.glb"""
from hh import *
import hh, json
reset(); OUT=[]; LB=12.; D2='MEGA_4a525b_.5_.4_m'; WIN='EMIT_ffe9c0_3'; H='MEGA_a9b0b5_.45_.3_h'; RIB='MEGA_2b3036_.42_.6_h'; RIB2='MEGA_3d444c_.38_.65_m'; LAMPW='EMIT_e9f4ff_5'; LAMPC='EMIT_57d8ff_3'
def done(b):
    o=b.build(); OUT.append(o)
    if b.cols and b.name.endswith('_0'): c=cmesh(b.name[:-2],b.cols); c.hide_render=True; OUT.append(c)
    return o
def beam(q):
    b=Big(f'BEAM_{q}',11); viabody(b,q,-LB/2-.03,LB/2+.03,-1.5,True)
    if q==0:
        for s in(1,-1):
            b.boxes([(x,s*6.62,-1.45) for x in(-4.5,-1.5,1.5,4.5)],[(.5,.10,.62)],D,bev=.02); b.rods([(-6,s*6.7,-1.95),(-6,s*6.7,-2.15)],[(6,s*6.7,-1.95),(6,s*6.7,-2.15)],[.06,.045],D2,6); b.boxes([(0,s*6.72,-1.2)],[(.5,.16,.22)],W2,bev=.03); b.boxes([(0,s*6.81,-1.2)],[(.34,.03,.12)],LAMPW if s>0 else 'EMIT_ff5a40_3')
        b.boxes([(-5.9,0,-1.12)],[(.12,13.,.08)],D); b.boxes([(0,0,-4.42)],[(.9,2.2,.14)],H2,bev=.03)
    done(b)
def tube(q):
    b=Big(f'TUBE_{q}',12); R=11.4; zc=.9; viabody(b,q,-LB/2-.03,LB/2+.03,-1.5,False); n=(48,24,12)[q]; X=lambda *a:[(r,x) for r,x in a]
    ring=lambda pr,m,k=n,mats=None: b.lathe([(r,x) for r,x in pr],m,k,(0,0,zc),Ry(pi/2),mats=mats,sharp=True)
    # the rib: broad, dark, stepped, with a paler inner flange
    if q<2: ring([(R-1.35,-1.55),(R-.5,-1.75),(R+.35,-1.45),(R+.95,-1.05),(R+.95,1.05),(R+.35,1.45),(R-.5,1.75),(R-1.35,1.55),(R-1.62,1.05),(R-1.62,-1.05),(R-1.35,-1.55)],RIB,n,[RIB,RIB,RIB2,RIB,RIB2,RIB,RIB,W2,RIB2,W2])
    else: ring([(R-1.2,-1.6),(R+.9,-1.2),(R+.9,1.2),(R-1.2,1.6),(R-1.2,-1.6)],RIB)
    # glass between the ribs, standing on longerons
    m=16 if q==0 else 8 if q==1 else 8; an=(np.arange(m)+.5)*2*pi/m
    if q<2:
        a=np.linspace(0,2*pi,n+1); 
        for x0,x1 in((1.6,LB/2+.02),(-LB/2-.02,-1.6)): b.sheet(np.stack([np.column_stack([np.full(n+1,x),(R-.62)*np.cos(a),zc+(R-.62)*np.sin(a)]) for x in(x0,x1)]),GL,None,True,away=(0,0,zc))
    with_r=(R-.62); b.boxes([(0,with_r*math.cos(g),zc+with_r*math.sin(g)) for g in an],[(LB+.02,.34 if q else .26,.62)],W2 if q<2 else RIB2,R=[Rx(g-pi/2) for g in an],bev=.03 if q==0 else 0)
    if q==0:
        for g in np.arange(12)*pi/6+pi/12: 
            with b.at((0,0,zc),Rx(g)): b.boxes([(0,0,R+1.02),(-.95,0,R+.72),(.95,0,R+.72)],[(1.5,2.3,.22),(.5,1.5,.5),(.5,1.5,.5)],RIB2,bev=.05); b.rods([(x,y,R+1.12) for x in(-.55,.55) for y in(-.85,.85)],[(x,y,R+1.22) for x in(-.55,.55) for y in(-.85,.85)],.10,MT,6)
        for g in np.arange(8)*pi/4+pi/8: b.boxes([(sx*1.62,(R-1.0)*math.cos(g),zc+(R-1.0)*math.sin(g)) for sx in(-1,1)],[(.10,1.5,.10)],LAMPW,R=[Rx(g-pi/2)]*2)
        for s in(1,-1): # a walk for those who look after it, pipes, a line of light
            b.boxes([(0,s*8.0,-1.25)],[(LB+.02,1.9,.10)],'MEGA_53585a_.6_.5_g'); b.rods([(-6,s*7.12,-1.2),(0,s*7.12,-1.2)],[(-6,s*7.12,-.12),(0,s*7.12,-.12)],.03,MT,5); b.rods([(-6,s*7.12,-.12),(-6,s*7.12,-.62)],[(6,s*7.12,-.12),(6,s*7.12,-.62)],.03,MT,6); b.boxes([(0,s*8.92,-1.12)],[(LB+.02,.08,.12)],LAMPC)
            b.rods([(-6.02,s*8.5,-2.2-.42*i) for i in range(3)],[(6.02,s*8.5,-2.2-.42*i) for i in range(3)],[.17,.12,.15],D2,8); b.boxes([(-3,s*8.5,-2.6),(3,s*8.5,-2.6)],[(.16,.5,1.5)],H2); b.boxes([(0,s*5.2,-4.6)],[(1.6,2.6,3.4)],RIB2,bev=.12,R=[Rx(-s*.5)])
        b.boxes([(0,0,-7.4)],[(2.4,1.4,5.0)],RIB,bev=.1); b.boxes([(2.02,s*(R-2.2)*.7,zc+(R-2.2)*.7) for s in(1,-1)],[(.12,.7,.36)],'EMIT_ff5a40_3'); b.boxes([(0,0,zc+R+1.16)],[(.7,.7,.36)],W2,bev=.06); b.boxes([(0,0,zc+R+1.4)],[(.4,.4,.18)],'EMIT_ff5a40_4')
    else: b.boxes([(0,0,-7.)],[(2.2,1.6,4.6)],RIB); b.boxes([(0,s*8.92,-1.12) for s in(1,-1)],[(LB+.02,.16,.2)],LAMPC)
    done(b)
soft=lambda t:(lambda t:t*t*t*(t*(6*t-15)+10))(min(1,max(0,t)))
def change():
    """the way from one side to the other, in eleven lengths, the first of them 60 to 72 m from the middle of the platform"""
    f=lambda u:3.55*(2*soft((u-64)/128)-1)
    for k in range(11):
        b=Big(f'CHG{k:02d}',13); u0=60+12*k; U=np.linspace(u0,u0+12,7); P=[(u-u0-6,-f(u)) for u in U]
        for (x0,y0),(x1,y1) in zip(P[:-1],P[1:]):
            a=math.atan2(y1-y0,x1-x0); l=math.hypot(x1-x0,y1-y0); c=((x0+x1)/2,(y0+y1)/2); R=[Rz(a)]
            b.boxes([(*c,-1.50)],[(l+.05,1.5,.70)],W,R=R); b.boxes([(c[0]-math.sin(a)*s*.78,c[1]+math.cos(a)*s*.78,-1.46) for s in(1,-1)],[(l+.05,.10,.46)],D,R=R*2); b.boxes([(*c,-1.14)],[(1.8,1.0,.05)],D,R=R)
        b.boxes([(-5,-f(u0+1)+s*1.3,-1.6) for s in(1,-1)],[(.7,.5,.5)],'PLAIN_e2b23a_.5',bev=.04); b.boxes([(-5,-f(u0+1)+1.3,-1.3)],[(.16,.16,.14)],LAMPC); done(b)
def pylon(q):
    """a trunk that forks along the track; foot 35 m below the line"""
    b=Big(f'PYL_{q}',14); m=(20,12,8)[q]; z0=-34.98; top=-4.5; zf=-19.; an=np.linspace(0,2*pi,m+1); c,s=np.cos(an),np.sin(an); sq=lambda v,e:np.sign(v)*np.abs(v)**e
    def limb(C,Wx,Wy,mt=CC): C,Wx,Wy=(np.array(v,float) for v in(C,Wx,Wy)); b.sheet(np.stack([C[:,0:1]+Wx[:,None]*sq(c,.62)[None],C[:,1:2]+Wy[:,None]*sq(s,.62)[None],np.broadcast_to(C[:,2:3],(len(C),m+1))],-1),mt,None,True,away=(C[:,0].mean(),0,C[:,2].mean()))
    k=(9,5,3)[q]; t=np.linspace(0,1,k); limb([(0,0,z0+(zf-z0)*v) for v in t],[1.75-.45*v+.9*(1-v)**6 for v in t],[1.5-.2*v+.9*(1-v)**6 for v in t])
    k=(13,7,4)[q]; t=np.linspace(0,1,k)
    for e in(1,-1): limb([(e*(.35+14.6*v**1.7),0,zf-.4+(top-zf+.4)*v**.72) for v in t],[1.0+.2*v+2.2*v**5 for v in t],[1.25+1.6*v**2+1.1*v**5 for v in t])
    b.boxes([(e*14.6,0,top+.10) for e in(1,-1)],[(4.8,5.6,.5)],W2,bev=.08 if q==0 else 0); b.lathe([(3.1,0),(3.1,.34),(2.75,.5),(0,.5)],W2,m,(0,0,z0)); b.cols+=[('box',(0,0,z0+5),(3.4,2.9,10.),0),('box',(0,0,z0+.25),(5.6,5.6,.5),0)]
    if q==0: b.boxes([(sx*1.62,0,z0+4.4) for sx in(-1,1)],[(.05,.3,4.2)],CYA); b.boxes([(0,sy*1.42,z0+2.1) for sy in(-1,1)],[(.8,.06,1.1)],DK,bev=.02); b.rods([(math.cos(g)*3.6,math.sin(g)*3.6,z0) for g in np.arange(12)*pi/6],[(math.cos(g)*3.6,math.sin(g)*3.6,z0+.9) for g in np.arange(12)*pi/6],.07,MT,6)
    done(b)
def foot(q):
    """the foot of a spoke: two great feet left and right of the middle strip, joined 60 m up by an arch, and the collar the spoke stands in. z 0 is the street; the spoke itself begins at 80"""
    b=Big(f'FOOT_{q}',15); k=(23,11,6)[q]; t=np.linspace(0,1,k); H0=84.; P=(24,14,8)[q]; an=np.linspace(0,2*pi,P+1); c,s=np.cos(an),np.sin(an); sq=lambda v,e:np.sign(v)*np.abs(v)**e
    # each foot: from a long oval on the ground to a quarter of the collar
    for e in(1,-1):
        cy=e*(88-60*t**2.1); wy=40-14*t**1.2+6*t**5; wx=34-8*np.sin(t*pi)**1.0+10*t**3; Z=t*H0; pts=np.stack([wx[:,None]*sq(c,.55)[None],cy[:,None]+wy[:,None]*sq(s,.55)[None],np.broadcast_to(Z[:,None],(k,P+1))],-1); b.sheet(pts,W,None,True,away=(0,e*60,40)); wx0=wx[0]; b.boxes([(0,e*88,.35)],[(74,86,.7)],CC,bev=.12 if q==0 else 0)
        b.cols+=[('box',(0,e*88,.35),(74,86,.7),0),('box',(0,e*88,10),(62,74,20.),0),('box',(0,e*74,32),(56,64,26.),0)]
        if q<2:
            for j in range(-3,4): # ribs that run up the outside
                g=j*.33; Q=np.array([[wx[i]*sq(math.sin(g),.55)*1.015,cy[i]+e*wy[i]*sq(math.cos(g),.55)*1.02,Z[i]] for i in range(k)]); b.rods(Q[:-1],Q[1:],.62 if j%2 else .95,W2 if j%2 else D2,8 if q==0 else 5)
        if q==0:
            for sx in(1,-1): # tall lit slots, lift shafts behind glass
                for h in range(5): z=8+h*12; i=np.interp(z/H0,t,range(k)); x=np.interp(z/H0,t,wx); y=np.interp(z/H0,t,cy); b.boxes([(sx*(x+.05),y+d,z) for d in(-9,-3,3,9)],[(.5,1.5,8.6)],D,bev=.05); b.boxes([(sx*(x+.32),y+d,z) for d in(-9,-3,3,9)],[(.08,.9,7.6)],WHT if (h+int(sx))%3 else CYA)
            # the way in: staff only, and it says so
            for sx in(1,-1):
                with b.at((sx*37.2,e*88,.7),Rz(0 if sx>0 else pi)): b.boxes([(-2.4,0,2.2)],[(4.2,7.,4.4)],W2,bev=.12); b.boxes([(-.25,sy*1.2,1.5) for sy in(1,-1)],[(.12,2.2,3.0)],D2,bev=.03); quad_(b,(-.12,0,3.62),0,4.6,.62,'DECAL_SPOKE LIFTS  STAFF ONLY'); b.boxes([(0,0,3.98)],[(.5,5.6,.1)],WHT)
            for sx in(1,-1): [bed(b,q,rr(12,5,1.6,4,(sx*22,e*(134.4))),.7,.5)]; [tree(sx*22+d,e*134.4,1.1,1,.8) for sx in(1,-1) for d in(-3.6,3.)]
    # the arch over the middle and the collar
    m=(25,13,7)[q]; g=np.linspace(0,pi,m); Y=46*np.cos(g); Zi=46+25*np.sin(g)**.8
    if q<2: b.sheet(np.stack([np.column_stack([np.full(m,x),Y,Zi]) for x in(-30,30)]),H,None,True,to=(0,0,20)); [b.sheet(np.stack([np.column_stack([np.full(m,sx*30.),Y,Zi]),np.column_stack([np.full(m,sx*34.),Y*1.05,Zi+5])]),D2,None,True,to=(sx*200,0,30)) for sx in(1,-1)]
    if q==0: b.boxes([(x,y,zz-.5) for x in(-24,-12,0,12,24) for y,zz in zip(Y[3:-3:3],Zi[3:-3:3])],[(5.,.7,.25)],WHT); b.rods([(x,Y[i],Zi[i]-.4) for x in(-30,30) for i in range(m-1)],[(x,Y[i+1],Zi[i+1]-.4) for x in(-30,30) for i in range(m-1)],.5,CYA,6)
    b.lathe([(40,72),(52,76),(56,80),(56,86),(50,90),(44,92)],W,(32,16,8)[q],R=Rz(pi/8)); 
    if q<2: b.lathe([(56.3,81.4),(57.4,82),(57.4,84),(56.3,84.6)],D2,(32,16)[q],R=Rz(pi/8))
    if q==0: b.boxes([(57.5*math.cos(a),57.5*math.sin(a),83) for a in np.arange(24)*pi/12],[(.3,3.2,.8)],WIN,R=[Rz(a) for a in np.arange(24)*pi/12])
    b.cols.append(('box',(0,0,78),(80,80,12),0)); done(b)
def quad_(b,p,a,w,h,m):
    c,s=math.cos(a),math.sin(a); u=A(-s,c,0)*w/2; v=A(0,0,h/2); p=A(*p); b.add([p-u-v,p+u-v,p+u+v,p-u+v],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],m)
def lawn(q):
    """green beside a foot, half a block wide"""
    b=Big(f'LAWN_{q}',16); b.poly([(-24,-46,.02),(24,-46,.02),(24,46,.02),(-24,46,.02)],PV); 
    for y,h in((-30,24),(0,24),(30,24)):
        P=rr(38,h,7,5 if q==0 else 2,(0,y)); bed(b,q,P,.02,.46); [tree(x,y+d,.42,(1,0,2,1)[(i+j)%4],1.+.2*((i*3+j)%3-1)) for i,x in enumerate((-13,-4,5,14)) for j,d in enumerate((-5,5))]
        if q==0: [bench(b,x,y+h/2+1.6,.02,pi) for x in(-9,9)]; lamp(b,q,-21.4,y+h/2+2.,.02,0,4.6)
    b.cols.append(('box',(0,0,-.48),(48,92,1.),0)); done(b)
BOOK={}
for q in(0,1,2):
    beam(q); tube(q); pylon(q)
    for n,f in(('FOOT',foot),('LAWN',lawn)):
        TREES.clear(); LAMPS.clear(); f(q)
        if q==0: BOOK[n]={'t':list(TREES),'l':[list(l) for l in LAMPS]}
change(); print(len(OUT),'parts',{o.name:len(o.data.polygons) for o in OUT if o.name.endswith('_0')})
if arg('shot'):
    k=next((a[2:] for a in sys.argv if a.startswith('p=')),'all'); [setattr(o,'hide_render',True) for o in OUT]; sh=lambda n:setattr(bpy.data.objects[n],'hide_render',False)
    def many(n,k,d,z=0.):
        for i in range(-k,k+1):
            if i: o=bpy.data.objects[n].copy(); o.location=(i*d,0,z); o.hide_render=False; bpy.context.collection.objects.link(o)
    if k in('all','tube'): sh('TUBE_0'); many('TUBE_0',5,12); render(f'{os.environ["SCR"]}/bm_tube.jpg',(-46,-26,14),(4,0,0),40,(1100,700),24,sun=(.5,-.6,.5),sun_e=4,sky_e=.4); render(f'{os.environ["SCR"]}/bm_in.jpg',(-20,3.5,1.9),(20,1,1.2),22,(1100,700),24,sun=(.5,-.6,.5),sun_e=4,sky_e=.4)
    if k in('all','pyl'):
        for o in bpy.context.collection.objects: o.hide_render=True
        sh('BEAM_0'); many('BEAM_0',6,12); sh('PYL_0'); render(f'{os.environ["SCR"]}/bm_pyl.jpg',(-40,-44,-30),(2,0,-14),30,(1100,700),24,sun=(.5,-.6,.5),sun_e=4,sky_e=.5)
    if k in('all','foot'):
        for o in bpy.context.collection.objects: o.hide_render=True
        sh('FOOT_0'); render(f'{os.environ["SCR"]}/bm_foot.jpg',(-190,-120,10),(0,0,44),26,(1100,700),24,sun=(-.6,-.6,.5),sun_e=4,sky_e=.5)
else: json.dump(BOOK,open(os.path.join(os.path.dirname(__file__),'../../../src/helion/beam.json'),'w'),separators=(',',':')); bake_ao(OUT,20,14); export('hel_beam',OUT)
