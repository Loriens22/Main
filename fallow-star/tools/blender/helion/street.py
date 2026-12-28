"""Streets, the middle strip in four kinds, and the viaduct of line M1: pieces one sector (1.2 degrees, 96.34 m) long. street.py [shot N] -> raw/hel_street.glb, src/helion/street.json"""
from hh import *
import json
reset(); OUT=[]; BOOK={}; L=4600*math.radians(1.2); H=L/2
def fit(o,R=4600.):
    me=o.data; n=len(me.vertices); a=np.empty(n*3,np.float32); me.vertices.foreach_get('co',a); a=a.reshape(-1,3); a[:,0]*=(R-a[:,2])/R; me.vertices.foreach_set('co',a.reshape(-1)); me.update(); OUT.append(o); return o
def flat(b,x0,x1,y0,y1,z,m): b.poly([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],m)
def totem(b,x,y,z,a,k=0):
    """a way-post: white slab with a lit map"""
    with b.at((x,y,z),Rz(a)): b.boxes([(0,0,1.25)],[(.9,.16,2.5)],W,bev=.03); b.boxes([(0,0,.05)],[(1.1,.4,.1)],DK,bev=.02); [b.add([(-.38*s,-.085*s,.7),(.38*s,-.085*s,.7),(.38*s,-.085*s,2.2),(-.38*s,-.085*s,2.2)],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],'SCR_helmap') for s in(1,-1)]
    b.cols.append(('box',(x,y,z+1.25),(1.,.3,2.5),a))
def cone_seat(b,x,y,z,s=1.): b.lathe([(.30*s,0),(.26*s,.03),(.24*s,.22),(.42*s,.42),(.44*s,.46),(.40*s,.47),(0,.45)],W,18,(x,y,z)); b.cols.append(('box',(x,y,z+.23),(.7*s,.7*s,.46),0))
def parasol(b,x,y,z,c='MEGA_e9e4d6_.8_0_w'):
    b.rod((x,y,z),(x,y,z+2.7),.03,MT,8); b.lathe([(1.7,2.15),(.9,2.5),(.05,2.72)],c,12,(x,y,z),sharp=False); b.lathe([(.05,2.68),(.9,2.46),(1.7,2.12)],c,12,(x,y,z),sharp=False); b.lathe([(0,.73),(.46,.73),(.46,.70),(0,.70)],WD,16,(x,y,z),flip=True); b.lathe([(.26,0),(.05,.05),(.04,.7)],DK,12,(x,y,z)); b.cols.append(('box',(x,y,z+.37),(.8,.8,.74),0))
def chair(b,x,y,z,a,c=W):
    with b.at((x,y,z),Rz(a)): b.boxes([(0,0,.45),(0,.20,.70)],[(.44,.42,.035),(.42,.035,.42)],c,bev=.012); b.rods([(sx*.19,sy*.17,0) for sx in(-1,1) for sy in(-1,1)],[(sx*.16,sy*.15,.44) for sx in(-1,1) for sy in(-1,1)],.014,MT,5)
def rack(b,x,y,z,a):
    """little city wheels on their stand"""
    with b.at((x,y,z),Rz(a)):
        for i in range(5):
            X=i*.7-1.4; b.rods([(X,-.45,.34),(X,.45,.34),(X,-.45,.34),(X,.3,.95)],[(X,.1,.42),(X,.1,.42),(X,-.38,.98),(X,.45,.34)],.022,[W,W2][i%2],6); 
            for y0 in(-.45,.45): R=Rz(pi/2)@Rx(pi/2); b.lathe([(.33,-.02),(.35,0),(.33,.02),(.30,.015),(.30,-.015),(.33,-.02)],DK,16,(X,y0,.35),Ry(pi/2)); b.lathe([(.06,-.02),(.30,-.004),(.30,.004),(.06,.02)],MT,8,(X,y0,.35),Ry(pi/2))
            b.boxes([(X,-.38,1.),(X,.08,.80)],[(.44,.05,.03),(.12,.24,.05)],DK,bev=.01)
        b.boxes([(0,-.8,.06)],[(3.6,.2,.12)],W2,bev=.02)
def side(q):
    b=Big(f'STR_{q}',5); 
    for s in(1,-1):
        y=lambda v:s*v; Y0,Y1=sorted((y(40),y(270))); flat(b,-H,H,Y0,Y1,0,PD)
        a,c=sorted((y(251.5),y(268.6))); flat(b,-H,H,a,c,.05 if q else .04,PV)
        if q<2:
            for v in(142.2,147.8,40.9): a,c=sorted((y(v),y(v+.25))); flat(b,-H,H,a,c,.012,W2)
            b.ext([(-y(268.6),.0),(-y(268.6),.62),(-y(270.2),.62)][::1 if s<0 else -1],-H,H,CC) if False else b.boxes([(0,y(269.6),.31)],[(L,2.,.62)],CC); b.boxes([(0,y(268.5),.54)],[(L,.06,.05)],WHT if q==0 else W2)
        if q==0:
            rail(b,A((-H,y(270.4)),(0,y(270.4)),(H,y(270.4))),.62,closed=False); b.cols.append(('box',(0,y(270.6),1.2),(L,.8,2.4),0))
            for i,x in enumerate(np.linspace(-H,H,9)[:-1]+L/16): 
                if i%2: lamp(b,q,x,y(262),.04,-s*pi/2)
                else: bed(b,q,rr(7.2,2.6,1.2,3,(x,y(261.4))),.04,.5); tree(x-1.6,y(261.4),.5,1 if i%4 else 0,.72); tree(x+2,y(261.4),.5,4,1.1)
                bench(b,x+6,y(266.8),.04,0 if s>0 else pi) if i%2==0 else None
            for x in(-30,10): bins(b,x,y(264.6),.04,0)
            for x in(-H+3.,): totem(b,x,y(151.5) if False else y(153.2),0.0,pi/2)
            for x in np.linspace(-36,36,4): lamp(b,q,x,y(141.),0,-s*pi/2,5.0) if False else None
            for i,x in enumerate((-36,-12,12,36)): lamp(b,q,x,y(141.6 if i%2 else 148.4),0,(s if i%2 else -s)*pi/2,5.6)
            # lids, drains, the slot of the goods line under the street
            b.boxes([(x,y(145),.008) for x in(-33,-9,21,41)],[(1.5,1.5,.02)],DK); b.boxes([(0,y(v),.006) for v in(140.35,149.65)],[(L,.30,.016)],'MEGA_53585a_.6_.5_g'); b.boxes([(x,y(v),.006) for x in(-H+6.4,H-6.4) for v in(90,200)],[(.3,96,.016)],'MEGA_53585a_.6_.5_g')
            for x,v,a in((H-3.4,60,pi),(H-3.4,120,pi),(H-3.4,170,pi),(H-3.4,230,pi),(-H+3.4,90,0),(-H+3.4,200,0)): lamp(b,q,x,y(v),0,a,6.2)
            rack(b,-H+4.6,y(105),0,pi/2); rack(b,H-4.6,y(216),0,-pi/2)
    if q==0: b.cols+= [('box',(0,s*155,-.5),(L+.1,231,1.),0) for s in(1,-1)]; b.cols+=[('box',(0,s*260,-.48),(L+.1,17.1,1.04),0) for s in(1,-1)]; b.cols+=[('box',(0,s*269.6,.1),(L+.1,2.,1.04),0) for s in(1,-1)]
    return b
def mid_garden(q):
    b=Big(f'MD0_{q}',6); flat(b,-H,H,-40,40,.0,PV)
    for s in(1,-1):
        for j,(x0,x1) in enumerate(((-H+7,-4.5),(4.5,H-7))):
            c=((x0+x1)/2,s*22); P=rr(x1-x0,15,5,4 if q==0 else 1,c); bed(b,q,P,0,.42)
            for i,x in enumerate(np.linspace(x0+4,x1-4,4)): tree(x,s*(19 if i%2 else 25),.4,(0,1,2,1)[(i+j)%4],1.+.15*((i*7)%3-1)); tree(x+3,s*22,.4,4,1.3+.3*(i%2))
            P=rr(x1-x0,6,2.6,3 if q==0 else 1,((x0+x1)/2,s*8.6)); (pool if j==0 else bed)(b,q,P,0); 
            if j: [tree(x,s*8.6,.4,4,1.2) for x in np.linspace(x0+3,x1-3,5)]
            if q==0: [bench(b,x,s*13.1,0,0 if s<0 else pi) for x in np.linspace(x0+6,x1-6,3)]; [lamp(b,q,x,s*33.5,0,-s*pi/2) for x in(x0+6,x1-6)]; [bench(b,x,s*31.2,0,pi if s<0 else 0) for x in(x0+13,x1-13)]
    if q==0: bins(b,-2,30,0,0); bins(b,2,-30,0,0); totem(b,0,14,0,0); b.boxes([(0,s*37.6,.006) for s in(1,-1)],[(L,.3,.016)],'MEGA_53585a_.6_.5_g')
    return b
def mid_canal(q):
    b=Big(f'MD1_{q}',7); w=17.; 
    for s in(1,-1):
        a,c=sorted((s*w,s*40)); flat(b,-H,H,a,c,0,PV); O=np.array([[-H,s*w],[H,s*w]]); V_=[(-H,s*w,0),(H,s*w,0),(H,s*w,-3.4),(-H,s*w,-3.4)]; b.add(V_,[[0,1,2,3] if s<0 else [3,2,1,0]][:1] if False else [[0,1,2,3] if s>0 else [3,2,1,0]],[(-H,0),(H,0),(H,-3.4),(-H,-3.4)],CC); b.boxes([(0,s*(w+.35),.08)],[(L,.7,.34)],W2,bev=.04 if q==0 else 0)
        if q<2: b.boxes([(0,s*(w-.25),-1.1)],[(L,.5,.22)],CD)
        for i,x in enumerate(np.linspace(-H+8,H-8,8)): tree(x,s*(23.5 if i%2 else 34),.1,1 if i%3 else 0,1.+.12*((i*5)%3-1))
        if q==0:
            X=np.linspace(-H+6.6,H-6.6,2); rail(b,np.column_stack([X,np.full(2,s*(w+.35))]),.25,closed=False); b.cols.append(('box',(0,s*(w+.35),.7),(L-13,.3,1.5),0))
            for i,x in enumerate(np.linspace(-H+8,H-8,8)):
                k=s*(23.5 if i%2 else 34); P=ell(1.15,1.15,16,(x,k)); ring(b,off(P,-.12),P,.03,DK); b.poly(np.column_stack([off(P,-.12),np.full(16,.02)]),'MEGA_4a3c2c_.95_0_v'); tree(x+.4,k,.02,4,.55)
            [lamp(b,q,x,s*19.6,0,-s*pi/2 if False else s*pi/2) for x in(-36,-12,12,36)]; [bench(b,x,s*21.4,0,pi if s<0 else 0) for x in(-24,0,24)]
            for x,v in((-20,29),(-14,31),(-8,28.5),(18,29),(24,31.4),(30,28.6)): parasol(b,x,s*v,0); [chair(b,x+math.cos(a)*.85,s*v+math.sin(a)*.85,0,a-pi/2) for a in(.4,2.5,4.6)]
            b.lathe([(.16,0),(.16,.3),(.24,.34),(.24,.42),(.0,.44)],DK,12,(-30,s*18.6,0)); b.lathe([(.16,0),(.16,.3),(.24,.34),(.24,.42),(.0,.44)],DK,12,(30,s*18.6,0))
            b.boxes([(-4,s*(w-.06),-.5-.3*i) for i in range(4)],[(.6,.10,.05)],MT); b.rods([(-4.3,s*(w-.08),.3),(-3.7,s*(w-.08),.3)],[(-4.3,s*(w-.08),-1.7),(-3.7,s*(w-.08),-1.7)],.03,MT,6)
    flat(b,-H,H,-w,w,-1.35,WA); flat(b,-H,H,-w,w,-3.4,CD) if q==0 else None
    # half a bridge at each end, over the line where two sectors meet
    t=np.linspace(-1,1,17 if q==0 else 7); z=1.75*(1-t*t)+.02; 
    for e in(-1,1):
        x0,x1=sorted((e*(H+.0),e*(H-5.6))); Y=t*(w+7); P=np.stack([np.column_stack([np.full(len(t),x0),Y,z]),np.column_stack([np.full(len(t),x1),Y,z])],1); b.sheet(P,PD,None,False,flip=True); u=np.stack([np.column_stack([np.full(len(t),x0),Y,z-.75+.55*t*t]),np.column_stack([np.full(len(t),x1),Y,z-.75+.55*t*t])],1); b.sheet(u,W2,None,True)
        xs=e*(H-5.6); f=np.stack([np.column_stack([np.full(len(t),xs),Y,z+.14]),np.column_stack([np.full(len(t),xs),Y,z-.75+.55*t*t])],1); b.sheet(f,W,None,True,flip=e<0)
        if q==0:
            k=np.arange(0,17); a=np.column_stack([np.full(17,xs-e*.0),Y,z]); b.rods(a[:-1]+A(0,0,1.1),a[1:]+A(0,0,1.1),.04,MT,6); b.rods(a,a+A(0,0,1.1),.025,MT,5); b.sheet(np.stack([a+A(0,0,.1),a+A(0,0,1.02)],1),GL,smooth=False); b.boxes([(xs-e*.10,Y[i],z[i]+.06) for i in(3,8,13)],[(.06,1.6,.05)],WHT)
            for i in range(16): m=(a[i]+a[i+1])/2; an=math.atan2(z[i+1]-z[i],Y[i+1]-Y[i]); b.col(((x0+x1)/2,m[1],m[2]-.3),(5.62,np.linalg.norm(a[i+1]-a[i])+.05,.6),Rx(an)); b.col((xs,m[1],m[2]+.6),(.16,np.linalg.norm(a[i+1]-a[i])+.05,1.2),Rx(an))
    return b
def mid_plaza(q):
    # picture 08: pale stone, dark-rimmed basins like brackets and six-sided ones let into the floor, a sphere, cone seats
    b=Big(f'MD2_{q}',8); B1=A([-38,-32],[-8,-32],[-8,-25],[-31,-25],[-31,-8],[-38,-8]); B2=-B1; H1=ngon(6,6.4,(-19,17),0); H2=ngon(6,6.4,(19,-17),0); H3=ngon(6,3.6,(-31,27),0); H4=-H3; P=A([-H,-40],[H,-40],[H,40],[-H,40]); L_=[B1,B2,H1,H2,H3,H4]
    if q<2: hole(b,P,L_,0,PV); [sunk(b,q,x,0,.7) for x in L_]
    else: b.poly(np.column_stack([P,np.zeros(4)]),PV); [b.poly(np.column_stack([x if area(x)>0 else x[::-1],np.full(len(x),.05)]),WA) for x in L_]
    if q<2:
        for c in((-19,17),(19,-17)):
            t=np.linspace(-pi/2,pi/2,(19,9)[q]); b.lathe(np.column_stack([1.9*np.cos(t),1.9*np.sin(t)]),MT,(36,14)[q],(*c,2.2),sharp=False); b.lathe([(.9,-.2),(.5,.5)],DK,16,(*c,0)); [b.lathe([(2.15+.35*i,-.05),(2.25+.35*i,.0),(2.15+.35*i,.05)],W,(40,14)[q],(*c,2.2),Rx(.5+.7*i)@Rz(.4*i)) for i in range(3)] if q==0 else None
    for i,(x,y,k) in enumerate(((-24,-16,1),(-14,-18,2),(24,16,1),(14,18,2),(-38,4,1),(38,-4,1),(-6,32,2),(6,-34,1),(-42,32,1),(42,-32,2),(32,33,1),(-30,-37,1))):
        Q=ngon(6,2.3,(x,y),.3); bed(b,q,Q,0,.46,DK); tree(x,y,.45,k,1.05+.1*(i%3)); tree(x+1.1,y+.6,.45,4,.8)
    if q==0:
        for i in range(12): a=i*pi/6; cone_seat(b,-19+math.cos(a)*8.6,17+math.sin(a)*8.6,0) if i%2 else cone_seat(b,19+math.cos(a)*8.6,-17+math.sin(a)*8.6,0)
        for x,y in((-3,10),(-1.2,11.4),(0.4,9.6),(3,-10),(1.4,-11.6),(-.6,-9.4)): cone_seat(b,x,y,0,1.1)
        b.boxes([(0,s*(37+.36*i),.08+.0*i) for s in(1,-1) for i in range(1)],[(70,.36,.16)],W2); [lamp(b,q,x,y,0,a,6.4) for x,y,a in((-27,-2,0),(27,2,pi),(-4,24,-pi/2),(4,-24,pi/2))]; totem(b,8,8,0,.5); bins(b,-9,-6,0,.3); bins(b,9,6,0,.3); [bench(b,x,y,0,a) for x,y,a in((-20,-21.6,0),(20,21.6,pi),(-27.6,-14,-pi/2),(27.6,14,pi/2))]
        b.boxes([(x,y,.012) for x in(-44,44) for y in(-20,0,20)],[(.5,12,.02)],CYA)
        for x in L_: X=off(x if area(x)>0 else x[::-1],.0); b.cols.append(('prism',X,-1.,-.7))
    b._holes=[x if area(x)>0 else x[::-1] for x in L_]
    return b
def mid_market(q):
    # stalls under round roofs, tables, a playground of domes
    b=Big(f'MD3_{q}',9); flat(b,-H,H,-40,40,0,PV); T='MEGA_4fa79c_.38_.25_w'
    for i,(x,y) in enumerate(((-34,20),(-20,26),(-34,-18),(-19,-24),(20,24),(34,18))):
        n=(24,10,6)[q]; b.lathe([(3.4,2.75),(3.7,2.95),(3.4,3.15),(1.2,3.6),(0,3.9)],W if i%2 else T,n,(x,y,0),sharp=q==2); 
        if q<2: b.disc((x,y,2.8),3.5,WD,n,R=Rx(pi)); b.lathe([(2.2,0),(2.2,1.05),(2.5,1.05),(2.5,1.12),(1.7,1.12)],WD if i%2 else W2,n,(x,y,0),a0=.6,a1=2*pi-.6); b.rod((x,y,0),(x,y,3.6),.16,W,10)
        if q==0: b.boxes([(x+math.cos(a)*2.1,y+math.sin(a)*2.1,1.25) for a in np.linspace(1,5.3,9)],[(.42,.34,.24)],['MEGA_8a6846_.6_0_o','PLAIN_b5552e_.7','PLAIN_d2a03c_.7','PLAIN_5c7f34_.8'][i%4],R=[Rz(a) for a in np.linspace(1,5.3,9)],bev=.04); b.lathe([(1.4,2.72),(1.4,2.66),(1.3,2.66)],WRM,20,(x,y,0),flip=True); sgn(b,A(x,y-3.75,2.95),A(1,0),A(0,-1),2.6,.34,(i*11)%64); b.cols.append(('prism',ell(2.5,2.5,14,(x,y)),0,1.1)); [(parasol(b,x+dx,y+dy,0),[chair(b,x+dx+math.cos(a)*.85,y+dy+math.sin(a)*.85,0,a-pi/2) for a in(.2,2.3,4.4)]) for dx,dy in((6.6,-3 if y>0 else 3),)]
    for j,(x,y,r) in enumerate(((22,-20,4.2),(31,-26,3.),(30,-14,2.4),(16,-28,2.6))): k=(9,5,3)[q]; t=np.linspace(0,pi/2,k); b.lathe(np.column_stack([r*np.cos(t),r*.72*np.sin(t)]),['MEGA_d98a3a_.6_0_w',T,'MEGA_c9503a_.6_0_w','MEGA_e0c04a_.6_0_w'][j],(28,12,8)[q],(x,y,0),sharp=False); b.cols.append(('prism',ell(r*.9,r*.9,12,(x,y)),0,r*.5))
    P=ell(16,12,24 if q==0 else 10,(24,-21)); ring(b,P,off(P,.4),.05,CC); b.poly(np.column_stack([P,np.full(len(P),.02)]),'MEGA_9c6a48_.9_0_c') 
    for i,(x,y) in enumerate(((-6,30),(6,32),(-42,30),(42,32),(-6,-32),(4,-34),(-42,-32),(42,-34),(-8,12),(8,12),(-8,-10),(44,0),(-44,0))): Q=ell(1.5,1.5,14 if q==0 else 6,(x,y)); bed(b,q,Q,0,.46); tree(x,y,.45,(1,0,2,3)[i%4],.9)
    if q==0: [bench(b,x,y,0,a) for x,y,a in((-10,20,pi/2),(-10,-20,pi/2),(6,-20,-pi/2),(10,20,-pi/2),(24,-7.6,0),(24,-35,pi))]; [lamp(b,q,x,y,0,a) for x,y,a in((-27,8,0),(-27,-8,0),(27,8,pi),(27,-4,pi))]; totem(b,-2,18,0,0); bins(b,-10,6,0,0)
    return b
def via(q):
    # the viaduct of M1: a white beam with a keel, a trough for each way, one bent pillar
    b=Big(f'VIA_{q}',12); z=16.; x0,x1=-H,H; n=9 if q==0 else 4; a=np.linspace(0,1,n); U=[(6.6*(1-t)**.6+.9*t if False else 6.6-5.4*t**1.7,z-.9-1.9*math.sin(t*pi/2)) for t in a]; P=[(6.6,z+.25)]+U+[(-u,v) for u,v in U[::-1]]+[(-6.6,z+.25)]; b.ext(P,x0,x1,W,round_=False) if q==2 else b.ext(P,x0,x1,W,round_=True); b.ext([(-6.6,z+.25),(-6.2,z+.25),(-6.2,z-.35),(-.9,z-.35),(-.9,z+.35),(.9,z+.35),(.9,z-.35),(6.2,z-.35),(6.2,z+.25),(6.6,z+.25)],x0,x1,W2,mats=[W,W,H2,W2,W2,W2,H2,W,W]) 
    if q<2:
        for s in(1,-1):
            c=s*3.55; b.boxes([(0,c,z-.02)],[(L,1.5,.66)],W); b.boxes([(0,c+k*.78,z+.02) for k in(1,-1)],[(L,.10,.42)],D); 
            if q==0: m=int(L/2.4); b.boxes([(x,c,z+.32) for x in(np.arange(m)+.5)*L/m-H],[(2.2,1.0,.04)],D); b.boxes([(0,s*6.4,z+.29)],[(L,.10,.06)],CYA); X=np.linspace(-H,H,25); b.rods([(x,s*6.42,z+.25) for x in X],[(x,s*6.42,z+1.3) for x in X],.03,MT,4); b.rods([(-H,s*6.42,z+v) for v in(.75,1.3)],[(H,s*6.42,z+v) for v in(.75,1.3)],.03,MT,5)
        b.boxes([(x,0,z+.37) for x in np.linspace(-H,H,13)[:-1]+L/24],[(5.5,.5,.05)],'MEGA_53585a_.6_.5_g'); b.boxes([(x,0,z-2.86) for x in np.linspace(-H,H,9)[:-1]+L/16],[(4.,.5,.05)],WHT)
    # pillar
    k=(13,6,3)[q]; t=np.linspace(0,1,k); w=1.15+.35*(1-t)**3+3.6*t**4; d=1.5+.5*(1-t)**3+.9*t**3; Z=t*(z-2.7); m=(20,10,6)[q]; an=np.linspace(0,2*pi,m+1); c,s=np.cos(an),np.sin(an); X=np.stack([np.sign(c)[None]*np.abs(c)[None]**.7*d[:,None],np.sign(s)[None]*np.abs(s)[None]**.7*w[:,None],np.broadcast_to(Z[:,None],(k,m+1))],-1); b.sheet(X,CC,None,True,flip=True); b.lathe([(2.4,-3.6),(2.4,.22),(2.2,.3),(0,.3)],W2,m,(0,0,0)); b.cols.append(('box',(0,0,5),(3.6,2.9,10),0)); b.cols.append(('box',(0,0,.0),(4.4,4.4,.6),0))
    if q==0: b.boxes([(sx*1.62,0,3.2) for sx in(-1,1)],[(.05,.3,3.)],CYA)
    return b
def cols(name,b,floor=True):
    c=list(b.cols)
    return c
PIECES=[('STR',side),('MD0',mid_garden),('MD1',mid_canal),('MD2',mid_plaza),('MD3',mid_market),('VIA',via)]
for nm,fn in PIECES:
    for q in(0,1,2):
        TREES.clear(); LAMPS.clear() if q==0 else None; b=fn(q); hl=getattr(b,'_holes',None)
        if q==0: T0=[list(t) for t in TREES]; col=list(b.cols)
        else: lumps(b,q,[t for j,t in enumerate(T0) if q==1 or j%2==0])
        b.cols=[]; o=b.build(); (fit(o) if nm!='x' else OUT.append(o))
        if q==0:
            if nm in('MD0','MD3'): col.append(('box',(0,0,-.5),(L+.1,80.1,1.),0))
            if nm=='MD1': col+=[('box',(0,s*28.5,-.5),(L+.1,23.05,1.),0) for s in(1,-1)]+[('box',(0,0,-3.9),(L,36,1.),0)]
            if nm=='MD2':
                c=Big('COL_MD2'); hole(c,A([-H-.05,-40],[H+.05,-40],[H+.05,40],[-H-.05,40]),hl,0,'PLAIN_ff00ff_.5')
                for x in hl: wall(c,x[::-1],-.75,0,'PLAIN_ff00ff_.5'); c.poly(np.column_stack([x,np.full(len(x),-.7)]),'PLAIN_ff00ff_.5')
                for t in col:
                    if t[0]=='box': c.boxes([t[1]],[t[2]],'PLAIN_ff00ff_.5',R=[Rz(t[3])])
                    elif t[3]>0: wall(c,t[1],t[2],t[3],'PLAIN_ff00ff_.5'); c.poly(np.column_stack([t[1],np.full(len(t[1]),t[3])]),'PLAIN_ff00ff_.5')
                oc=c.build(); oc.hide_render=True; OUT.append(oc)
            else: OUT.append(cmesh(nm,col))
            BOOK[nm]={'t':T0,'l':[list(l) for l in LAMPS]}
if arg('shot'):
    k=next((int(a[2:]) for a in sys.argv if a.startswith('n=')),1)
    for o in OUT: o.hide_render=o.name not in('STR_0',f'MD{k}_0','VIA_0')
    render(SCR+f'/st{k}.jpg',(-44,-62,24),(6,2,2),24,(1200,640),32,sun=(50,0,35),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.0)
else:
    json.dump(BOOK,open(os.path.join(os.path.dirname(__file__),'../../../src/helion/street.json'),'w'),separators=(',',':')); bake_ao([o for o in OUT if o.name[-2:] in('_0','_1')],32,10.); export('hel_street',OUT)
