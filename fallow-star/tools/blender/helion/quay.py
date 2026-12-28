"""Berth AUR-B07: a basin cut across the main band, 215 m long, 89 wide, 37 deep, open towards the port side. SOLSTICE lies in it with her axes parallel to this piece: her middle is at (0,-175,16), her bow at +y.
QUAY and COL_QUAY · CRB cradle foot, CRA1 CRA2 its two sliding lengths · UMBA supply boom (joint at the origin, along +x) · GMOV the length of gangway that runs out
quay.py [shot N] -> raw/hel_quay.glb"""
import re
src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'frame.py')).read(); exec(src[:src.index('for q in(0,1,2): girdle(q)')])
from hk import *
Y='MEGA_d99a2b_.48_.1_m'; Y2='MEGA_c9ccc6_.46_.1_m'; G='MEGA_4a5258_.5_.45_m'; O_='MEGA_c4551f_.5_.1_m'; F1='MEGA_7f878b_.6_.25_r'; F2='MEGA_9aa19f_.7_.1_r'; S='PLAIN_c9ced1_.22_.9'; S2='PLAIN_7d858b_.36_.75'; K='PLAIN_17191b_.75_.1'; RUB='PLAIN_1d1c1b_.92_0'; AMB='EMIT_ffb050_5'; GRN='EMIT_7dffb0_4'; YEL='PLAIN_e0a51e_.6'; WHI='PLAIN_e8e8e2_.6'; GRT='MEGA_3a4145_.6_.5_g'; GLS='GLASS_clear'
BX,Y0,Y1,ZF,PD=44.5,-70.,-285.,-37.5,10.; SHIP=A(0,-175,16); HL=L/2
_b=Big.build
def rail(b,P,h=1.08,m=S,post=2.2,solid=True):
    """hand rail along a path, with glass or bars below"""
    P=[A(*p) for p in P]
    for p,q in zip(P[:-1],P[1:]):
        l=np.linalg.norm(q-p); n=max(1,int(round(l/post))); u=(q-p)/l; X=[p+u*l*i/n for i in range(n+1)]; b.rods(X,[x+A(0,0,h) for x in X],.032,m,6); b.rod(p+A(0,0,h),q+A(0,0,h),.042,m,8)
        for k in(.3,.55,.8): b.rod(p+A(0,0,h*k),q+A(0,0,h*k),.016,m,5)
        if solid: v=A(-u[1],u[0],0); b.col((p+q)/2+A(0,0,h/2),(l,.08,h),np.stack([u,nrm(np.cross(A(0,0,1),u)),nrm(np.cross(u,nrm(np.cross(A(0,0,1),u))))],1))
def stairs(b,a,c,w,m=GRT):
    """a flight from a up to c; treads, two strings, rails"""
    a,c=A(*a),A(*c); d=c-a; n=int(round(abs(d[2])/.175)); h=A(d[0],d[1],0); l=np.linalg.norm(h); u=h/l; v=A(-u[1],u[0],0); R=np.stack([u,v,A(0,0,1)],1); t=(np.arange(n)+.5)/n; b.boxes([a+h*x+A(0,0,d[2]*(i+1)/n-.03) for i,x in enumerate(t)],[(l/n+.03,w,.05)],m,R=[R]*n); b.boxes([a+h*(i+1)/n+A(0,0,d[2]*(i+1)/n-.02)-u*.02 for i in range(n)],[(.05,w,.045)],YEL,R=[R]*n)
    e=nrm(d); Q=np.stack([e,v,np.cross(e,v)],1); b.boxes([(a+c)/2+v*s_*(w/2+.04)-A(0,0,.10) for s_ in(1,-1)],[(np.linalg.norm(d),.06,.34)],G,R=[Q]*2); b.ramp(a,c,w); [rail(b,[a+v*s_*(w/2+.04),c+v*s_*(w/2+.04)],1.0) for s_ in(1,-1)]
def flood(b,p,to):
    p=A(*p); w=nrm(A(*to)-p); R=np.stack([nrm(np.cross(A(0,0,1),w)),np.cross(w,nrm(np.cross(A(0,0,1),w))),w],1); b.box(p,(1.5,1.1,.7),G,R=R,bev=.1); b.box(p+w*.37,(1.3,.9,.08),'EMIT_f4f8ff_14',R=R)
def quay():
    K0=Big.build
    def grab(self,parent=None): grab.b=self; raise StopIteration
    Big.build=grab
    try: girdle(0)
    except StopIteration: pass
    Big.build=K0; b=grab.b; b.name='QUAY'
    b.cut(lambda c: ~((np.abs(c[:,0])<BX+.2)&(c[:,1]<-246)&(c[:,2]>-59.5)))
    for sg in(1,-1): # the ends of the outer edge that are left over beside the basin, and what closes them
        x0,x1=sorted((sg*BX,sg*HL)); P=SIDE; b.ext(P,x0,x1,W,mats=[W,W,W,W,D2,D2,D,H2]); ov=[(262+17*math.cos(a),-44+17*math.sin(a)) for a in np.linspace(math.radians(62),math.radians(-98),13)]; b.ext(ov,x0,x1,W2,round_=True); b.box((sg*(BX+.35),-277,-24),(.7,24,46),W,bev=.2); b.box((sg*(BX+1.6),-285.4,-16),(3.4,1.6,33),W2,bev=.4); b.boxes([(sg*(BX+1.6),-286.3,z) for z in(-3,-10,-17,-24,-31)],[(1.2,.3,.6)],CYA if sg>0 else RED)
    b.ext([(286,ZF),(287.4,ZF-1.2),(287.4,ZF-5),(285,ZF-7),(262,-60),(258,-61.5)],-BX-.4,BX+.4,W,mats=[W,W,W2,H,H2]); b.boxes([(x,-287.6,ZF-3.1) for x in np.linspace(-40,40,21)],[(1.6,.3,.7)],[CYA][0]); b.boxes([(x,-279,ZF-12) for x in np.linspace(-36,36,7)],[(3,14,9)],D2,bev=.6)
    # ---- floor of the basin: plates, gutters, painted lanes, the number
    xs=[-BX,-43.2,-36.6,-22,-9,9,22,36.6,43.2,BX]; mt=[D,F1,F2,F1,F2,F1,F2,F1,D]
    PX,PY=11.2,6.4; pit=[-137.5,-221.5]; ye=[Y0,pit[0]+PY,pit[0]-PY,pit[1]+PY,pit[1]-PY,Y1-1]
    for i in range(9):
        for j in range(5):
            y0_,y1_=ye[j],ye[j+1]; a_,c_=xs[i],xs[i+1]
            if j%2==0: b.sheet(np.array([[[x,y,ZF] for y in(y0_,y1_)] for x in(a_,c_)]),mt[i],flip=True,smooth=False); continue
            for u0,u1 in((a_,min(c_,-PX)),(max(a_,PX),c_)):
                if u1>u0+.01: b.sheet(np.array([[[x,y,ZF] for y in(y0_,y1_)] for x in(u0,u1)]),mt[i],flip=True,smooth=False)
    for j in range(0,5,2): b.col((0,(ye[j]+ye[j+1])/2,ZF-.5),(2*BX,ye[j]-ye[j+1],1))
    for yp in pit: # the pits of the cradles
        [b.col((sx*(PX+BX)/2,yp,ZF-.5),(BX-PX,2*PY,1)) for sx in(1,-1)]; b.col((0,yp,ZF-PD-.5),(2*PX,2*PY,1)); b.boxes([(sx*(PX+.4),yp,ZF-PD/2) for sx in(1,-1)],[(.8,2*PY+1.6,PD)],D2); b.boxes([(0,yp+sy*(PY+.4),ZF-PD/2) for sy in(1,-1)],[(2*PX,.8,PD)],D2); b.box((0,yp,ZF-PD-.3),(2*PX,2*PY,.6),G); b.boxes([(sx*(PX+.35),yp,ZF+.02) for sx in(1,-1)],[(.7,2*PY+1.4,.12)],YEL); b.boxes([(0,yp+sy*(PY+.35),ZF+.02) for sy in(1,-1)],[(2*PX,.7,.12)],YEL); b.boxes([(sx*(PX-.1),yp+dy,ZF-1.4) for sx in(1,-1) for dy in(-4,0,4)],[(.12,1.6,.3)],AMB)
        for sg in(1,-1): q=[(sg*(PX+1.),yp-PY-1.,ZF),(sg*(PX+1.),yp+PY+1.,ZF)]; rail(b,q); rail(b,[(-PX-1.,yp+sg*(PY+1.),ZF),(PX+1.,yp+sg*(PY+1.),ZF)])
    z=ZF+.012
    for x in(-36.6,36.6,-22,22): b.boxes([(x,(Y0+Y1)/2,ZF+.02)],[(.7,Y0-Y1-2,.05)],GRT)
    b.boxes([(sx*13,(Y0+Y1)/2,z) for sx in(1,-1)],[(.35,Y0-Y1-4,.02)],YEL); b.boxes([(sx*30,(Y0+Y1)/2,z) for sx in(1,-1)],[(.2,Y0-Y1-4,.02)],WHI)
    for y in np.arange(-272,-84,9.): 
        if min(abs(y+2.5-q) for q in pit)<12: continue
        for sx in(1,-1): b.add([(sx*4.6,y,z),(sx*4.6,y+1.7,z),(0,y+5.,z),(0,y+3.3,z)],[[0,1,2,3] if sx<0 else [3,2,1,0]],np.zeros((4,2)),YEL if not(-140<y<-120) else WHI)
    for y,r in((SHIP[1]+22,38),(SHIP[1]-61,38)): t=np.linspace(-.62,.62,25); b.boxes([(38*math.sin(q)*.93,y,z) for q in t],[(1.1,13,.02)],['PLAIN_8a2f1c_.7'][0])
    for y in(-104,-262): b.add([(-9.5,y-6.5,z+.01),(9.5,y-6.5,z+.01),(9.5,y+6.5,z+.01),(-9.5,y+6.5,z+.01)],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],'DECAL_B07')
    # ---- rails of the gondola on their feet
    rr=lambda y: 4600-math.sqrt(4636.02**2-y*y); ys=np.linspace(-287,-160,14)
    for sx in(1,-1):
        O=np.array([[sx*39.5,y,rr(y)] for y in ys]); b.sweep([(-1.3,0),(1.3,0),(1.3,-.9),(.55,-1.2),(.55,-2.5),(1.5,-2.9),(1.5,-4.6),(-1.5,-4.6),(-1.5,-2.9),(-.55,-2.5),(-.55,-1.2),(-1.3,-.9),(-1.3,0)],O,np.tile(A(1,0,0),(14,1)),np.tile(A(0,0,1),(14,1)),W2,mats=[S2,S2,G,W2,W,W,W2,W,W,W2,G,S2],flip=True); b.boxes([(sx*39.5,y,(rr(y)-4.6+ZF)/2) for y in ys],[(4,1.6,max(.2,rr(y)-4.6-ZF)) for y in ys],G); b.boxes([(sx*39.5-1.42*s_,y,rr(y)-2) for y in np.linspace(-280,-166,20) for s_ in(1,-1)],[(.2,1.8,.5)],CYA); b.box((sx*39.5,-158.5,-33),(4.4,3.,8),Y,bev=.5); [b.rod((sx*39.5+dx,-160.0,-32.2),(sx*39.5+dx,-161.6,-32.2),.55,RUB,16,cap=True) for dx in(-1.1,1.1)]; b.col((sx*39.5,-223,-34),(3,127,7)); b.col((sx*39.5,-158.5,-33),(4.4,3.,8))
    # ---- walls: pillars, plates, two galleries, doors, windows, pipes
    def wall(p0,p1,n,first):
        p0,p1=A(*p0,0),A(*p1,0); d=p1-p0; l=np.linalg.norm(d); u=d/l; v=A(u[1],-u[0],0); R=np.stack([u,-v,A(0,0,1)],1) # v looks into the basin
        P=lambda s,o,z: p0+u*s+v*o+A(0,0,z); Q=lambda c,dd,m,bev=0.: b.boxes([P(*q) for q in c],dd,m,R=[R]*len(c),bev=bev)
        w=l/n; b.sheet(np.array([[P(s,0,z_) for z_ in(ZF,-1.)] for s in(0,l)]),H2,smooth=False); X=np.arange(n+1)*w
        Q([(x,.7,(ZF-1)/2) for x in X],[(1.7,1.7,-ZF-1)],W,.25); Q([(x,1.65,z_) for x in X for z_ in(-34.5,-22.6,-10.6)],[(1.1,.5,3.2)],D2,.12); Q([(x,1.95,-8.4) for x in X[::2]],[(.5,.16,1.6)],WHT)
        for zg in(-25.,-13.): # galleries
            Q([(l/2,1.45,zg-.09)],[(l,2.5,.14)],GRT); Q([(l/2,2.66,zg-.2)],[(l,.22,.5)],W2,.04); Q([(x+w/2,1.3,zg-.42) for x in X[:-1]],[(w-2,.5,.16)],'EMIT_eaf4ff_5'); Q([(x,1.3,zg-.6) for x in X],[(.5,2.4,1.)],W2,.08); rail(b,[P(.1,2.62,zg),P(l-.1,2.62,zg)]); c=P(l/2,1.45,zg-.15); b.col(c,(l,2.5,.3),R)
        for i in range(n):
            s=(i+.5)*w; k=(i*5+first)%7
            for zc,h in((-31.4,10.2),(-18.8,10.2),(-6.8,9.)):
                j=(k+int(-zc))%6
                if j==0: Q([(s,.12,zc+.6)],[(w-3,.3,3.4)],GL); Q([(s,.32,zc+.6+a_) for a_ in(-1.75,1.75)],[(w-2.6,.36,.25)],W2,.05); Q([(s+a_*(w-3)/6,.34,zc+.6) for a_ in(-3,-1,1,3)],[(.22,.36,3.4)],W2,.04); Q([(s+a_*(w-3)/3,.29,zc+.9) for a_ in(-1,0,1)],[((w-3)/3-.5,.06,1.5)],WIN)
                elif j==1: Q([(s+x_,.25,zc) for x_ in np.linspace(-w/2+1.6,w/2-1.6,9)],[(.45,.5,h-1.4)],D,.05); Q([(s,.1,zc)],[(w-2.4,.2,h-1)],K)
                elif j==2: Q([(s-w*.2,.5,zc),(s+w*.16,.65,zc-1.2),(s+w*.24,.5,zc+2.6)],[(w*.32,1.,h-2.4),(w*.30,1.3,4.2),(w*.2,1.,2.)],G,.15); Q([(s-w*.2,1.02,zc+2.2)],[(1.6,.06,.5)],AMB)
                else: Q([(s,.14,zc)],[(w-2.2,.28,h-.8)],H if j%2 else W2,.1); Q([(s+w*.2,.32,zc-h*.2)],[(2.4,.2,1.6)],D2,.05)
            if k in(1,4): # doors on the galleries and on the floor
                for zg in(-25.,-13.,ZF): Q([(s,.5,zg+1.35)],[(2.4,.7,2.9)],W,.1); Q([(s,.88,zg+1.15)],[(1.5,.08,2.2)],O_ if zg==ZF else G,.03); Q([(s,.93,zg+2.55)],[(1.2,.06,.16)],GRN); Q([(s+1.0,.9,zg+1.3)],[(.2,.08,.3)],CYA)
        for z_,r_,m_ in((-33.4,.34,S2),(-32.4,.24,'PLAIN_2f6f8a_.4_.1'),(-20.6,.3,S2),(-19.8,.18,'PLAIN_c5763a_.4_.1'),(-8.2,.26,S2)): b.rod(P(0,1.75,z_),P(l,1.75,z_),r_,m_,10); Q([(x,1.75,z_) for x in X],[(.4,.9,.9)],G,.05)
        b.col(P(l/2,-.25,(ZF)/2),(l,.5,-ZF),R); [b.col(P(x,.75,ZF/2),(1.7,1.8,-ZF),R) for x in X[1:-1]]
        # the edge above
        Q([(l/2,-.6,-.45)],[(l,2.4,1.1)],W,.12); Q([(l/2,.45,.06)],[(l,.35,.06)],YEL); Q([(x,.62,-.5) for x in np.linspace(3,l-3,int(l/6))],[(1.4,.1,.35)],CYA)
    wall((-BX,Y1),(-BX,Y0),18,0); wall((BX,Y0),(BX,Y1),18,3); wall((-BX,Y0),(BX,Y0),7,5)
    # ---- the deck round it
    zc=lambda x: 4600-math.sqrt(4600**2-x*x)
    for sg in(1,-1): x0,x1=sorted((sg*(BX+1.6),sg*HL)); b.sheet(np.array([[[x,y,zc(x)] for y in(Y0+.6,-271)] for x in(x0,x1)]),F2,flip=True,smooth=False); b.col((sg*(BX+HL)/2,(Y0-271)/2,-.4),(HL-BX+.6,205,1))
    X=np.linspace(-HL,HL,13); b.sheet(np.array([[[x,y,zc(x)] for y in(-39.9,Y0+1.8)] for x in X]),F2,flip=True,smooth=False); [b.col(((X[i]+X[i+1])/2,(-40+Y0)/2,zc((X[i]+X[i+1])/2)-.5),(X[1]-X[0]+.02,-40-Y0,1.),Ry(-math.asin((X[i]+X[i+1])/2/4600))) for i in range(12)]
    for sg in(1,-1): rail(b,[(sg*(BX+.9),-270,.1),(sg*(BX+.9),-150 if sg<0 else Y0-.2,.1)]); 
    rail(b,[(-BX-.9,-138,.1),(-BX-.9,Y0-.2,.1)]); rail(b,[(-BX-.9,-150,.1),(-BX-.9,-138,.1)]); rail(b,[(-36,Y0+.9,.1),(BX+.9,Y0+.9,.1)]); rail(b,[(-BX-.9,Y0+.9,.1),(-42.5,Y0+.9,.1)])
    for sg in(1,-1): # lights on tall posts, bollards
        for y in(-92,-132,-182,-226,-262):
            if sg<0 and y==-132: continue
            q=A(sg*46.6,y,0); b.rod(q,q+A(0,0,13),.22,W2,12,r2=.15); b.box(q+A(0,0,.5),(.9,.9,1),G,bev=.1); b.box(q+A(-sg*.8,0,13),(2.6,.5,.4),W2,bev=.08); flood(b,q+A(-sg*1.6,0,12.6),(0,y,4)); flood(b,q+A(-sg*.4,0,12.6),(sg*20,y+18,-30))
        b.rods([(sg*47.6,y,0) for y in np.arange(-265,-75,12.)],[(sg*47.6,y,.9) for y in np.arange(-265,-75,12.)],.14,Y2,10)
    # ---- stair tower in the corner, all the way down
    with b.at((-39.2,Y0-2.9,0)):
        z0=0.; k=0
        for z1 in(-6.5,-13.,-19.,-25.,-31.2,ZF):
            y_=-.2 if k%2==0 else -3.; a=-3.+0; e=5.6
            stairs(b,((e if k%2==0 else a),y_-.4,z1),((a if k%2==0 else e),y_-.4,z0),1.5); x_=(e if k%2==0 else a)+(1. if k%2==0 else -1.); b.box((x_,-2.,z1-.08),(2.1,4.8,.14),GRT); b.col((x_,-2.,z1-.15),(2.1,4.8,.3)); rail(b,[(x_+(1.02 if k%2==0 else -1.02),.4,z1),(x_+(1.02 if k%2==0 else -1.02),-4.4,z1)]); z0=z1; k+=1
        b.box((-4.,-.6,-.08),(2.1,2.2,.14),GRT); b.col((-4.,-.6,-.15),(2.1,2.4,.3)); b.box((-3.4,1.7,-.08),(2.6,2.6,.14),GRT); b.col((-3.4,1.7,-.15),(2.8,3.,.3)); [b.rod((x_,y_,ZF),(x_,y_,1.1),.11,Y2,10) for x_ in(-5.1,6.8) for y_ in(.5,-4.5)]
    # ---- the gangway that stands still: a glass tube on two legs from the terminal towards the ship
    M0,yc=SHIP[2]-1.6,SHIP[1]+31.; x0,x1=-HL,-26.; w,h=2.44,2.42
    b.box(((x0+x1)/2,yc,M0-.06),(x1-x0,w+.3,.12),F1); b.box(((x0+x1)/2,yc,M0-.32),(x1-x0,w+.9,.42),W,bev=.1); b.box(((x0+x1)/2,yc,M0+h+.22),(x1-x0,w+.9,.42),W,bev=.1); b.boxes([((x0+x1)/2,yc+s_*.55,M0+h-.02) for s_ in(1,-1)],[(x1-x0-.6,.09,.05)],'EMIT_fff4e0_6'); b.box(((x0+x1)/2,yc,M0+h+.005),(x1-x0,w+.2,.02),Y2); b.boxes([((x0+x1)/2,yc+s_*1.0,M0+.012) for s_ in(1,-1)],[(x1-x0,.10,.02)],CYA)
    n=9; X=np.linspace(x0,x1,n+1)
    for s_ in(1,-1):
        b.box(((x0+x1)/2,yc+s_*(w/2+.12),M0+.13),(x1-x0,.24,.26),W,bev=.04); b.box(((x0+x1)/2,yc+s_*(w/2+.12),M0+h-.12),(x1-x0,.24,.24),W,bev=.04); b.boxes([(x,yc+s_*(w/2+.14),M0+h/2) for x in X],[(.22,.3,h)],W,bev=.05); b.sheet(np.array([[[x,yc+s_*(w/2+.14),z_] for z_ in(M0+.2,M0+h-.2)] for x in(x0,x1)]),GLS,smooth=False,flip=s_>0); b.rod((x0,yc+s_*(w/2-.10),M0+.98),(x1,yc+s_*(w/2-.10),M0+.98),.03,S,8); b.rods([(x,yc+s_*(w/2-.10),M0+.98) for x in X],[(x,yc+s_*(w/2+.02),M0+.92) for x in X],.02,S,6); b.col(((x0+x1)/2,yc+s_*(w/2+.12),M0+h/2),(x1-x0,.24,h))
    b.col(((x0+x1)/2,yc,M0-.2),(x1-x0,w+.6,.4)); b.col(((x0+x1)/2,yc,M0+h+.2),(x1-x0,w+.6,.4)); b.box((x1+.25,yc,M0+h+.35),(.6,w+1.6,.7),Y,bev=.1); b.box((x1+.25,yc,M0-.55),(.6,w+1.6,.6),Y,bev=.1); [b.box((x1+.25,yc+s_*(w/2+.58),M0+h/2),(.6,.5,h+1),Y,bev=.1) for s_ in(1,-1)]; b.boxes([(x1+.58,yc+s_*(w/2+.58),M0+h/2+dz) for s_ in(1,-1) for dz in(-1,1)],[(.08,.24,.5)],AMB)
    for x in(-33.,-43.2): 
        for s_ in(1,-1): b.rod((x,yc+s_*3.,ZF if x>-40 else -.5),(x,yc+s_*1.2,M0-.5),.55 if x>-40 else .4,W2,14); b.col((x,yc+s_*2.6,(ZF+M0)/2 if x>-40 else M0/2),(1.1,1.4,M0-ZF if x>-40 else M0))
        for z_ in((-26,-14,-3) if x>-40 else (4,)): b.rod((x,yc-2.6,z_),(x,yc+2.6,z_+4),.2,S2,8); b.rod((x,yc+2.6,z_),(x,yc-2.6,z_+4),.2,S2,8)
    # ---- the place of the traffic wardens on the inner edge, and the refuge
    with b.at((14,Y0+7.5,0)):
        b.solid((0,0,2.1),(26,8.4,4.2),W,bev=.5); b.box((0,-4.25,2.7),(23,.2,2.),GL); b.boxes([(x,-4.4,2.7) for x in np.linspace(-11.5,11.5,9)],[(.25,.3,2.2)],W2); b.boxes([(x,-4.32,3.2) for x in(-7.2,1.4,8.6)],[(2.2,.06,.8)],WIN); b.box((0,0,4.5),(27.4,9.8,.6),W2,bev=.2); b.rod((-9,1,4.8),(-9,1,11),.16,S,8); b.lathe([(0,0),(1.6,.3),(2.2,1.0),(2.1,1.1),(1.5,.45),(0,.15)],W2,24,(-9,1,10),Rx(-1.1)); b.box((8,1,5.6),(3,2.4,1.6),G,bev=.2)
    b.solid((-30,Y0-2.4,ZF+1.6),(5,3.4,3.2),Y,bev=.3); b.box((-30,Y0-4.15,ZF+1.25),(1.3,.12,2.2),W2,bev=.03); b.boxes([(-30,Y0-4.2,ZF+2.65)],[(1.6,.06,.3)],GRN); b.add([(-32.2,Y0-4.12,ZF+2.0),(-30.9,Y0-4.12,ZF+2.0),(-30.9,Y0-4.12,ZF+2.6),(-32.2,Y0-4.12,ZF+2.6)],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],'DECAL_REFUGE')
    # ---- the tower of the supply boom
    with b.at((46.9,-205,0)): b.box((1.2,0,ZF/2+4),(3.4,5,-ZF+8),W2,bev=.4); girder_(b,(1.2,0,8),(1.2,0,17.),3.,3.,Y); b.box((1.2,0,7.6),(4.4,6,1.4),G,bev=.2); b.rod((1.2,0,13.6),(1.2,0,18.6),1.25,Y,24,cap=True); b.col((1.2,0,ZF/2+8),(3.6,5,-ZF+20))
    fit(b.build(),4600); c=b.cbuild('QUAY'); OUT.append(c)
def girder_(b,p,q,w,h,m):
    p,q=A(*p),A(*q); [b.rod(p+A(dx*w/2,dy*h/2,0),q+A(dx*w/2,dy*h/2,0),.2,m,8) for dx in(1,-1) for dy in(1,-1)]; n=5
    for i in range(n): a,c=p+(q-p)*i/n,p+(q-p)*(i+1)/n; [b.rod(a+A(dx*w/2,-h/2,0),c+A(dx*w/2,h/2,0),.09,S2,6) for dx in(1,-1)]; [b.rod(a+A(-w/2,dy*h/2,0),c+A(w/2,dy*h/2,0),.09,S2,6) for dy in(1,-1)]
quay()
def done(b): o=b.build(); OUT.append(o); return o
# ------------------------------------------------ the cradles: origin on the basin floor; the head as it stands when raised is 43.7 above it (hull radius 9.8 round z 53.5)
b=Big('CRB',31); [b.box((sx*7.5,sy*2.6,6.2),(2.,2.,12.4),W2,bev=.2) for sx in(1,-1) for sy in(1,-1)]; b.box((0,0,1.2),(19,8.4,2.4),G,bev=.4); [b.rod((-7.5,sy*2.6,2.6),(7.5,sy*2.6,11.6),.35,S2,8) or b.rod((7.5,sy*2.6,2.6),(-7.5,sy*2.6,11.6),.35,S2,8) for sy in(1,-1)]; b.box((0,0,12.6),(18.4,7.6,1.4),Y,bev=.3); [b.rod((sx*4.6,0,2.4),(sx*4.6,0,13.4),1.25,Y2,20) for sx in(1,-1)]; b.boxes([(x,sy*3.85,12.6) for x in(-7,-3.5,0,3.5,7) for sy in(1,-1)],[(1.5,.08,.5)],AMB); b.col((0,0,6.5),(19,8.4,13)); done(b); OUT.append(b.cbuild())
for n_,i_,r_ in(('CRA1',32,1.0),('CRA3',37,.89)): b=Big(n_,i_); [b.rod((sx*4.6,0,0),(sx*4.6,0,16.),r_,S,20) for sx in(1,-1)]; b.box((0,0,15.6),(12.4,4.,1.6),Y,bev=.3); [b.rod((sx*4.6,0,15.6),(sx*4.6,0,17.),1.3,G,20,cap=True) for sx in(1,-1)]; done(b)
b=Big('CRA2',33); [b.rod((sx*4.6,0,0),(sx*4.6,0,14.),.78,S,20) for sx in(1,-1)]; b.box((0,0,14.6),(16.4,4.6,2.2),Y,bev=.4); [b.box((sx*5.2,sy*1.9,16.2),(1.9,.7,2.2),G,bev=.12) for sx in(1,-1) for sy in(1,-1)]; [b.rod((sx*5.2,-2.4,16.4),(sx*5.2,2.4,16.4),.5,S2,16,cap=True) for sx in(1,-1)]; b.box((0,0,16.0),(6,3.,.8),G,bev=.15); b.boxes([(sx*5,sy*2.35,14.6) for sx in(1,-1) for sy in(1,-1)],[(1.2,.1,.6)],GRN); done(b)
b=Big('CRP',36) # a head of the cradle: hinge at the origin about y, runs along +x; the cushion looks up when it lies flat
b.boxes([(3.2,sy*1.05,.1) for sy in(1,-1)],[(6.6,.8,1.)],Y,bev=.14); b.rod((0,-1.5,0),(0,1.5,0),.62,S2,16,cap=True); b.box((4.3,0,.72),(5.4,5.,.5),Y,bev=.12); b.box((4.3,0,1.14),(5.,4.6,.36),RUB,bev=.1); [b.rod((1.2,sy*1.05,-.5),(5.4,sy*1.05,-.5),.22,S,10,cap=True) for sy in(1,-1)]; done(b)
# ------------------------------------------------ supply boom: along +x
b=Big('UMBA',34); b.rod((0,0,-2.2),(0,0,2.2),1.5,G,24,cap=True); b.box((1.6,0,0),(2.4,2.6,3.2),Y,bev=.3); [b.rod((2.6,dy,dz),(17.8,dy*.7,dz*.7),.16,Y,8) for dy in(-.9,.9) for dz in(-1.2,1.2)]; b.rods([(2.6+i*1.5,(-.85 if i%2 else .85),(-1.1 if i%2 else 1.1)) for i in range(10)],[(4.1+i*1.5,(.8 if i%2 else -.8),(1.05 if i%2 else -1.05)) for i in range(10)],.07,S2,6); b.rods([(2.6+i*1.5,(.85),(-1.1 if i%2 else 1.1)) for i in range(10)],[(4.1+i*1.5,(.8),(1.05 if i%2 else -1.05)) for i in range(10)],.07,S2,6); b.box((18.8,0,0),(2.2,3.,3.),G,bev=.25); b.box((20.4,0,0),(1.2,2.6,2.6),W2,bev=.2)
for dy,dz,r_,m_ in((-.7,.7,.42,'PLAIN_2f6f8a_.4_.2'),(.7,.7,.42,'PLAIN_c5763a_.4_.2'),(-.7,-.7,.3,S),(.7,-.7,.3,S),(0,0,.34,Y)): b.rod((20.9,dy,dz),(22.2,dy,dz),r_,m_,14); b.rod((21.9,dy,dz),(22.4,dy,dz),r_*1.25,S,14,cap=True)
for k,m_ in enumerate((RUB,'PLAIN_2f6f8a_.6_0','PLAIN_c5763a_.6_0',RUB)):
    t=np.linspace(0,1,25); P=np.column_stack([.5+t*18.,np.full(25,-.9+k*.6),-1.4-np.abs(np.sin(t*pi*3))*1.5*(1-.3*k%2)]); b.rods(P[:-1],P[1:],.17,m_,8)
b.boxes([(18.8,1.55,1.)],[(1.,.08,.4)],GRN); done(b)
# ------------------------------------------------ the length of gangway that runs out: origin where it meets the ship, reaching back along -x
b=Big('GMOV',35); w,h,l=2.2,2.3,17.; x0,x1=-l,-.3
b.box(((x0+x1)/2,0,-.05),(x1-x0,w+.16,.1),F1); b.box(((x0+x1)/2,0,-.2),(x1-x0,w+.2,.2),W2,bev=.04); b.box(((x0+x1)/2,0,h+.1),(x1-x0,w+.2,.2),W2,bev=.04); b.box(((x0+x1)/2,0,h-.004),(x1-x0,w,.01),Y2); b.boxes([((x0+x1)/2,s_*.5,h-.03) for s_ in(1,-1)],[(x1-x0-.4,.07,.04)],'EMIT_fff4e0_6'); X=np.linspace(x0,x1,8)
for s_ in(1,-1): b.box(((x0+x1)/2,s_*(w/2+.05),.1),(x1-x0,.1,.2),W,bev=.02); b.box(((x0+x1)/2,s_*(w/2+.05),h-.1),(x1-x0,.1,.2),W,bev=.02); b.boxes([(x,s_*(w/2+.05),h/2) for x in X],[(.14,.12,h)],W,bev=.02); b.sheet(np.array([[[x,s_*(w/2+.06),z_] for z_ in(.16,h-.16)] for x in(x0,x1)]),GLS,smooth=False,flip=s_>0); b.rod((x0,s_*(w/2-.08),.98),(x1,s_*(w/2-.08),.98),.026,S,8)
for i in range(6): x=-1.5+i*.24; [b.box((x,s_*(w/2+.22-.06*(i%2)),h/2),(.2,.26,h+.5),RUB,bev=.05) for s_ in(1,-1)]; b.box((x,0,h+.24-.06*(i%2)),(.2,w+.6,.2),RUB,bev=.05); b.box((x,0,-.24+.06*(i%2)),(.2,w+.6,.2),RUB,bev=.05)
[b.box((-.16,s_*(w/2+.16),h/2),(.34,.36,h+.6),Y,bev=.06) for s_ in(1,-1)]; b.box((-.16,0,h+.22),(.34,w+.6,.36),Y,bev=.06); b.box((-.16,0,-.22),(.34,w+.6,.32),Y,bev=.06); done(b); b.col(((x0+x1)/2,0,-.15),(l,w+.2,.3)); b.col(((x0+x1)/2,0,h+.15),(l,w+.2,.3)); [b.col(((x0+x1)/2,s_*(w/2+.1),h/2),(l,.2,h)) for s_ in(1,-1)]; OUT.append(b.cbuild())
print(len(OUT),'parts')
if arg('shot'):
    n=int(sys.argv[sys.argv.index('shot')+1]); N={o.name:o for o in OUT}; [setattr(o,'hide_render',o.name in('CRB','CRA1','CRA3','CRA2','CRP','UMBA','GMOV') or o.name.startswith('COL')) for o in OUT]
    def pl(k,p,r=0): q=N[k].copy(); bpy.context.scene.collection.objects.link(q); q.hide_render=False; q.matrix_world=M.Translation(p)@M.Rotation(r,4,'Z')
    k=1. if n!=0 else 0.
    for y in(-137.5,-221.5):
        z0=ZF-PD; z1=z0-1.4+k*14.; z2=z1+2.9+k*12.6; pl('CRB',(0,y,z0)); pl('CRA1',(0,y,z1)); pl('CRA2',(0,y,z2)); q=N['CRP']
        for sx in(1,-1): c=q.copy(); bpy.context.scene.collection.objects.link(c); c.hide_render=False; c.matrix_world=M.Translation((sx*5.2,y,z2+16.4))@M.Rotation(0 if sx>0 else pi,4,'Z')@M.Rotation(-k*.72,4,'Y')
    pl('UMBA',(48.1,-205,16),pi); pl('GMOV',(-9.75,-144,14.4))
    for y in(-90,-150,-210,-262): kit.light((0,y,26),2.2e5,(.95,.97,1),20,'POINT')
    v=[((-38,-280,20),(8,-150,-14),26),((-60,-60,42),(0,-170,-6),26),((-47.6,-143.4,16.1),(-8,-144.2,15.4),24),((20,-118,-34),(-40,-190,-20),24)][n]
    render(f'{os.environ["SCR"]}/hquay_{n}.jpg',*v,(1200,720),14,sun=(-.45,-.35,.62),sun_e=3,sky_e=.5,sky=(.55,.65,.75))
else: bake_ao([o for o in OUT if not o.name.startswith('COL')],16,8); export('hel_quay',OUT)
