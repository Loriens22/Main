"""Streets, the middle strip in four kinds, and the viaduct of line M1: pieces one sector (1.2 degrees, 96.34 m) long. street.py [shot N] -> raw/hel_street.glb, src/helion/street.json"""
from hh import *
import json, stalls, hf, square
from stalls import stall, solo
reset(); OUT=[]; BOOK={}; L=4600*math.radians(1.2); H=L/2
def fit(o,R=4600.):
    me=o.data; n=len(me.vertices); a=np.empty(n*3,np.float32); me.vertices.foreach_get('co',a); a=a.reshape(-1,3); w=np.clip((a[:,2]-3)/10,0,1)*(1. if o.name.startswith('VIA') else 0.); x0=a[:,0].copy(); a[:,0]*=(R-a[:,2])/R; a[:,2]+=w*w*(3-2*w)*x0*x0/(2*R); me.vertices.foreach_set('co',a.reshape(-1)); me.update(); OUT.append(o); return o
def flat(b,x0,x1,y0,y1,z,m): b.poly([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],m)
def totem(b,x,y,z,a,k=0):
    """a way-post: white slab with a lit map"""
    with b.at((x,y,z),Rz(a)): b.boxes([(0,0,1.25)],[(.9,.16,2.5)],W,bev=.03); b.boxes([(0,0,.05)],[(1.1,.4,.1)],DK,bev=.02); [b.add([(-.38*s,-.085*s,.7),(.38*s,-.085*s,.7),(.38*s,-.085*s,2.2),(-.38*s,-.085*s,2.2)],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],'SCR_helmap') for s in(1,-1)]
    b.cols.append(('box',(x,y,z+1.25),(1.,.3,2.5),a))
def cone_seat(b,x,y,z,s=1.): b.lathe([(.30*s,0),(.26*s,.03),(.24*s,.22),(.42*s,.42),(.44*s,.46),(.40*s,.47),(0,.45)],W,18,(x,y,z)); b.cols.append(('box',(x,y,z+.23),(.7*s,.7*s,.46),0)); SEATS.append([round(x,2),round(y,2),round(z+.46*s,3),round((math.atan2(y-17,x+19) if x<-5 else math.atan2(y+17,x-19) if x>5 else x*2.1),3)])
def parasol(b,x,y,z,c='MEGA_e9e4d6_.8_0_w'):
    b.rod((x,y,z),(x,y,z+2.7),.03,MT,8); b.lathe([(1.7,2.15),(.9,2.5),(.05,2.72)],c,12,(x,y,z),sharp=False); b.lathe([(.05,2.68),(.9,2.46),(1.7,2.12)],c,12,(x,y,z),sharp=False); b.lathe([(0,.73),(.46,.73),(.46,.70),(0,.70)],WD,16,(x,y,z),flip=True); b.lathe([(.26,0),(.05,.05),(.04,.7)],DK,12,(x,y,z)); b.cols.append(('box',(x,y,z+.37),(.8,.8,.74),0))
    if x*7%2<1.4: [b.lathe([(.024,0),(.040,.055),(.037,.055),(.022,.006),(0,.006)],'PLAIN_f1f1ec_.12',10,(x+dx,y+dy,z+.731)) for dx,dy in((.22,.06),(-.18,.14))]; b.lathe([(.06,0),(.10,.014),(.097,.016),(.05,.006),(0,.006)],'PLAIN_f1f1ec_.12',14,(x-.04,y-.22,z+.731)); b.boxes([(x-.04,y-.22,z+.755)],[(.07,.05,.035)],'PLAIN_b5793c_.6',bev=.008)
def chair(b,x,y,z,a,c=W):
    SEATS.append([round(x+math.sin(a)*.02,2),round(y-math.cos(a)*.02,2),z+.47,round(a-pi/2,3)])
    with b.at((x,y,z),Rz(a)): b.boxes([(0,0,.45),(0,.20,.70)],[(.44,.42,.035),(.42,.035,.42)],c,bev=.012); b.rods([(sx*.19,sy*.17,0) for sx in(-1,1) for sy in(-1,1)],[(sx*.16,sy*.15,.44) for sx in(-1,1) for sy in(-1,1)],.014,MT,5)
def rack(b,x,y,z,a):
    """little city wheels on their stand"""
    with b.at((x,y,z),Rz(a)):
        for i in range(5):
            X=i*.7-1.4; b.rods([(X,-.45,.34),(X,.45,.34),(X,-.45,.34),(X,.3,.95)],[(X,.1,.42),(X,.1,.42),(X,-.38,.98),(X,.45,.34)],.022,[W,W2][i%2],6); 
            for y0 in(-.45,.45): R=Rz(pi/2)@Rx(pi/2); b.lathe([(.33,-.02),(.35,0),(.33,.02),(.30,.015),(.30,-.015),(.33,-.02)],DK,16,(X,y0,.35),Ry(pi/2)); b.lathe([(.06,-.02),(.30,-.004),(.30,.004),(.06,.02)],MT,8,(X,y0,.35),Ry(pi/2))
            b.boxes([(X,-.38,1.),(X,.08,.80)],[(.44,.05,.03),(.12,.24,.05)],DK,bev=.01)
        b.boxes([(0,-.8,.06)],[(3.6,.2,.12)],W2,bev=.02)
def side(q,inn=False,gap=False):
    """inn: only the outer half, where something round stands in the middle. gap: a second station house stands on the blocks at y 50..130"""
    b=Big(f'{"STV" if inn else "STS" if gap else "STR"}_{q}',5); v0=139.6 if inn else 40.
    for s in(1,-1):
        y=lambda v:s*v; G=gap and s>0
        for v2,v3 in(((v0,50.),(130.,270.)) if G else((v0,270.),)): Y0,Y1=sorted((y(v2),y(v3))); flat(b,-H,H,Y0,Y1,0,PD)
        a,c=sorted((y(251.5),y(268.6))); flat(b,-H,H,a,c,.05 if q else .04,PV)
        if q<2:
            for v in((142.2,147.8) if inn else(142.2,147.8,40.9)): a,c=sorted((y(v),y(v+.25))); flat(b,-H,H,a,c,.012,W2)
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
            b.boxes([(x,y(145),.008) for x in(-33,-9,21,41)],[(1.5,1.5,.02)],DK); b.boxes([(0,y(v),.006) for v in(140.35,149.65)],[(L,.30,.016)],'MEGA_53585a_.6_.5_g'); b.boxes([(x,y(v),.006) for x in(-H+6.4,H-6.4) for v in((200,) if inn or G else(90,200))],[(.3,96,.016)],'MEGA_53585a_.6_.5_g')
            for x,v,a in((H-3.4,60,pi),(H-3.4,120,pi),(H-3.4,170,pi),(H-3.4,230,pi),(-H+3.4,90,0),(-H+3.4,200,0)): (inn or G) and v<140 or lamp(b,q,x,y(v),0,a,6.2)
            inn or G or rack(b,-H+4.6,y(105),0,pi/2); rack(b,H-4.6,y(216),0,-pi/2)
    if q==0: b.cols+= [('box',(0,s*(v0+270.5)/2,-.5),(L+.1,270.5-v0,1.),0) for s in(1,-1)]; b.cols+=[('box',(0,s*260,-.48),(L+.1,17.1,1.04),0) for s in(1,-1)]; b.cols+=[('box',(0,s*269.6,.1),(L+.1,2.,1.04),0) for s in(1,-1)]
    return b
def scope(b,x,y,z,a):
    """a telescope on its post, looking along a"""
    with b.at((x,y,z),Rz(a)): b.lathe([(.42,0),(.40,.06),(.13,.16),(.10,1.22),(.16,1.30),(0,1.32)],W2,16); b.rod((-.62,0,1.46),(.70,0,1.62),.15,W,14); b.rod((.70,0,1.62),(.86,0,1.64),.19,DK,14); b.rod((-.62,0,1.46),(-.78,0,1.44),.07,DK,10); b.boxes([(0,s*.19,1.44) for s in(1,-1)],[(.16,.05,.42)],MT,bev=.01)
    b.cols.append(('box',(x,y,z+.7),(.6,.6,1.4),0))
def steps(b,q,x0,x1,y0,y1,z0,z1,n,along='y'):
    """broad steps from y0 (low) to y1 (high), or along x"""
    h=(z1-z0)/n; d=(y1-y0)/n
    for i in range(n): c=y0+d*(i+.5); e=((x0+x1)/2,c,z0+h*(i+1)/2) if along=='y' else (c,(x0+x1)/2,z0+h*(i+1)/2); b.boxes([e],[(x1-x0,abs(d)+.002,h*(i+1)) if along=='y' else (abs(d)+.002,x1-x0,h*(i+1))],W2,bev=.012 if q==0 else 0)
    if q==0:
        for i in range(n): c=y0+d*(i+.10); z=z0+h*(i+1)+.004; b.boxes([((x0+x1)/2,c,z) if along=='y' else (c,(x0+x1)/2,z)],[(x1-x0-.2,.05,.006) if along=='y' else (.05,x1-x0-.2,.006)],DK)
    m=(x0+x1)/2; e=.0; b.ramp((m,y0-math.copysign(e,d),z0) if along=='y' else (y0,m,z0),(m,y1,z1) if along=='y' else (y1,m,z1),x1-x0)
def bough_side(q):
    """both sides of a street sector of the Bough: a lane with a rill beside the middle, the cross streets with their long beds, the walk along the edge with its rail, and where the cross streets end a step up onto the rim to look out"""
    b=Big(f'BSD_{q}',15); E=147.7
    for s in(1,-1):
        y=lambda v:s*v; a,c=sorted((y(40),y(144.4))); flat(b,-H,H,a,c,0,PD); a,c=sorted((y(144.4),y(148.4))); flat(b,-H,H,a,c,.03,PV)
        if q<2:
            b.boxes([(0,y(144.4),.03)],[(L,.24,.12)],W2,bev=.02 if q==0 else 0); a,c=sorted((y(41.55),y(42.25))); flat(b,-H,H,a,c,.03,WA); b.boxes([(0,y(v),.03) for v in(41.45,42.35)],[(L,.20,.14)],W2)
            for x0,x1 in((-H+5,H-5),): b.boxes([(0,y(E+.45),.32)],[(L-10,.5,.64)],W2)
        for sx in(1,-1): # the long beds in the cross streets: half here, half next door
            for v,l in((66,24),(114,24)): P=rr(3.4,l,1.6,4 if q==0 else 1,(sx*H,y(v))); (bed(b,q,P,0,.46) if sx>0 else None); [tree(sx*H,y(v+k),.4,(1,0,1)[i],.78+.1*(i%2)) for i,k in enumerate((-8,0,8))] if sx>0 else None
        # the look-outs on the rim
        for sx in(1,-1):
            x0,x1=sorted((sx*(H-4.6),sx*H)); Y=[E+.1,E+2.1]; steps(b,q,x0,x1,y(Y[0]),y(Y[1]),.03,1.43,8); a,c=sorted((y(Y[1]),y(156.2))); flat(b,x0,x1,a,c,1.44,WD); b.boxes([((x0+x1)/2,y(153),1.38)],[(4.6,6.4,.1)],W2); b.cols.append(('box',((x0+x1)/2,y(153),.94),(4.62,6.5,1.),0))
            if q==0: rail(b,A((sx*(H-4.6),y(Y[0])),(sx*(H-4.6),y(Y[1]))),.75,closed=False); 
            if q<2: rail(b,A((sx*(H-4.6),y(Y[1])),(sx*(H-4.6),y(156.0)),(sx*H,y(156.0))),1.44,closed=False)
            b.cols+= [('box',(sx*(H-4.65),y(151.9),1.6),(.2,8.4,3.2),0),('box',((x0+x1)/2,y(156.1),2.4),(4.7,.3,2.4),0)]
        if q==0:
            X=np.linspace(-H+4.6,H-4.6,5); rail(b,np.column_stack([X,np.full(5,y(E+.45))]),.64,closed=False)
            scope(b,-H+2.3,y(154.9),1.44,s*pi/2); bench(b,H-2.3,y(153.6),1.44,0 if s<0 else pi)
            for i,x in enumerate((-30,-10,10,30)): lamp(b,q,x,y(146.9),.03,-s*pi/2,5.0) if i%2==0 else bench(b,x,y(145.6),.03,0 if s<0 else pi)
            bins(b,-20,y(146.8),.03,0); bins(b,24,y(43.2),0,0); totem(b,-H+6.8,y(51),0,pi/2)
            for x,v,a in((H-3.6,52,pi),(H-3.6,92,pi),(-H+3.6,90,0),(-H+3.6,132,0),(H-3.6,134,pi)): lamp(b,q,x,y(v),0,a,6.)
            rack(b,-H+4.9,y(112),0,pi/2); b.boxes([(x,y(43.4),.008) for x in(-33,-9,21,41)],[(1.3,1.3,.02)],DK); [bench(b,sx*(H-3.3),y(v),0,-sx*pi/2) for sx in(1,-1) for v in(66,)]
        b.cols.append(('box',(0,y(E+.45),1.0),(L-9.2,.5,2.0),0)); b.cols.append(('box',(0,y(94.),-.5),(L+.1,108.8,1.),0)); b.cols.append(('box',(0,y(146.4),-.47),(L+.1,4.,1.),0))
    return b
def bough_end(q):
    """the last forty metres of the Bough: groves, a round basin under the line, and along the brink a raised walk from which one looks down on the city. x 0 joins the last sector, x 39.6 is the brink"""
    b=Big(f'BEN_{q}',16); X1=39.6; flat(b,0,X1-1.,-148.4,148.4,0,PV)
    # the wall of the hull that closes the band at its end
    S=[(148,0),(149.5,1.4),(156,1.4),(159,-1),(159,-7),(154,-11),(147,-12),(147,-20),(136,-24),(112,-27),(84,-50),(40,-60),(0,-61)]; O=[(n,z+.2) for n,z in S]+[(-n,z+.2) for n,z in S[-2::-1]]; b.poly([(X1,-n,z) for n,z in O],W2,flip=False); b.poly([(X1,-n,z) for n,z in O],W2,flip=True); b.boxes([(X1-.6,0,-.45)],[(1.5,298,1.1)],W)
    if q<2:
        for w,z in((108,-15),(74,-30),(48,-44)): b.boxes([(X1+.4,0,z)],[(1.2,2*w,1.6)],H2); b.boxes([(X1+.5,y,z-5) for y in np.arange(-w+6,w-5,9.)],[(.4,5.6,1.5)],'EMIT_ffe9c0_3')
        b.boxes([(X1+.5,s*148,-5) for s in(1,-1)],[(1.4,16,9)],H2)
    D0,D1,ZW=26.,38.7,1.42
    b.boxes([((D0+D1)/2,0,ZW/2-.02)],[(D1-D0,132,ZW-.04)],W2); flat(b,D0,D1,-66,66,ZW,WD); b.cols.append(('box',((D0+D1)/2,0,ZW-.5),(D1-D0,132,1.),0))
    for y0 in(-56,-7,42): steps(b,q,y0,y0+14,D0-2.6,D0,0,ZW,8,'x')
    if q<2:
        Yr=[(-66,-56),(-42,-7),(7,42),(56,66)]; [rail(b,A((D0+.1,a),(D0+.1,c)),ZW,closed=False) for a,c in Yr]; [b.cols.append(('box',(D0+.1,(a+c)/2,ZW+.6),(.2,c-a,1.2),0)) for a,c in Yr]
        b.boxes([(D0-.03,(a+c)/2,.9) for a,c in Yr],[(.04,c-a,.05) for a,c in Yr],WRM)
        for s in(1,-1): rail(b,A((D0+.1,s*65.9),(D1-.1,s*65.9)),ZW,closed=False); rail(b,A((D1-.1,s*66),(D1-.1,s*147.6)),.62,closed=False); b.boxes([(D1-.1,s*107,.31)],[(.5,82,.62)],W2); rail(b,A((0,s*148.0),(D1,s*148.0)),.62,closed=False); b.boxes([(D1/2,s*148.0,.31)],[(D1,.5,.62)],W2)
        rail(b,A((D1-.1,-66),(D1-.1,0),(D1-.1,66)),ZW,closed=False)
    for s in(1,-1): b.cols+=[('box',((D0+D1)/2,s*65.9,ZW+.6),(D1-D0,.2,1.2),0),('box',(D1/2,s*148.,1.),(D1+.2,.5,2.2),0),('box',(D1,s*107,1.),(.5,83,2.4),0)]
    b.cols+=[('box',(D1,0,2.4),(.4,132.4,2.6),0),('box',(X1/2,0,-.5),(X1,297,1.),0)]
    R=8.2; pool(b,q,ell(R,R,(48,24,12)[q],(12.6,0)),0)
    for s in(1,-1):
        for v,rx,ry in((36,8.4,11.),(92,8.8,15.),(130,8.,9.)): P=ell(rx,ry,(40,20,10)[q],(12.4,s*v)); bed(b,q,P,0,.48); [tree(12.4+rx*.56*math.cos(k*2.1+v),s*v+ry*.62*math.sin(k*2.1+v),.4,(1,0,1,2,4,4,1)[k],1.+.12*((k*5)%4-1)) for k in range(7 if v==92 else 5)]
        if q==0:
            for v in(20,51,72,112): bench(b,12.4,s*v,0,0 if s*v>0 else pi); 
            for x,v in((3.4,24),(3.4,62),(21.5,24),(21.5,64),(3.4,112),(21.8,112),(34.,86),(34.,130)): lamp(b,q,x,s*v,0,0 if x<10 else pi,5.6)
            for v in(12,34,61): scope(b,37.2,s*v,ZW,0)
            for v in(22,46): bench(b,33.6,s*v,ZW,pi/2)
            bins(b,24.6,s*30,0,pi/2); totem(b,3,s*8.,0,0)
    return b
def mid_garden(q):
    b=Big(f'MD0_{q}',6); flat(b,-H,H,-40,40,.0,PV)
    for s in(1,-1):
        for j,(x0,x1) in enumerate(((-H+7,-7.),(7.,H-7))):
            c=((x0+x1)/2,s*22); P=rr(x1-x0,15,5,4 if q==0 else 1,c); bed(b,q,P,0,.42)
            for i,x in enumerate(np.linspace(x0+4,x1-4,4)): tree(x,s*(19 if i%2 else 25),.4,(0,1,2,1)[(i+j)%4],1.+.15*((i*7)%3-1)); tree(x+3,s*22,.4,4,1.3+.3*(i%2))
            P=rr(x1-x0,6,2.6,3 if q==0 else 1,((x0+x1)/2,s*8.6)); (pool if j==0 else bed)(b,q,P,0); 
            if j: [tree(x,s*8.6,.4,4,1.2) for x in np.linspace(x0+3,x1-3,5)]
            if q==0: [bench(b,x,s*13.1,0,0 if s<0 else pi) for x in np.linspace(x0+6,x1-6,3)]; [lamp(b,q,x,s*33.5,0,-s*pi/2) for x in(x0+6,x1-6)]; [bench(b,x,s*31.2,0,pi if s<0 else 0) for x in(x0+13,x1-13)]
    stall(b,q,0,24.5,0,pi/2); stall(b,q,0,-24.5,3,-pi/2)
    if q==0: bins(b,-3.6,31.5,0,0); bins(b,3.6,-31.5,0,0); totem(b,0,14,0,0); b.boxes([(0,s*37.6,.006) for s in(1,-1)],[(L,.3,.016)],'MEGA_53585a_.6_.5_g')
    return b
def mid_canal(q):
    b=Big(f'MD1_{q}',7); w=17.; 
    for s in(1,-1):
        a,c=sorted((s*w,s*40)); flat(b,-H,H,a,c,0,PV); O=np.array([[-H,s*w],[H,s*w]]); quaywall(b,q,-H,H,s*w,s,((-5,-3),(-H,-H+6),(H-6,H)) if q==0 else (),5+s); b.boxes([(0,s*(w+.35),.08)],[(L,.7,.34)],W2,bev=.04 if q==0 else 0)
        if q<2: b.boxes([(0,s*(w-.22),-1.42)],[(L,.44,.22)],CD)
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
    stall(b,q,-34,14,2,pi/2); stall(b,q,34,-14,1,-pi/2)
    b._holes=[x if area(x)>0 else x[::-1] for x in L_]
    return b
def mid_market(q):
    # stalls under round roofs, tables, a playground of domes
    b=Big(f'MD3_{q}',9); flat(b,-H,H,-40,40,0,PV); T='MEGA_4fa79c_.38_.25_w'
    for i,(x,y) in enumerate(((-34,20),(-20,26),(-34,-18),(-19,-24),(20,24),(34,18))):
        k=(0,1,2,3,0,1)[i]; stall(b,q,x,y,k,(0. if x<0 else pi)+(.5 if y>0 else -.5)*(1 if x>0 else -1))
        if q==0: [(parasol(b,x+dx,y+dy,0),[chair(b,x+dx+math.cos(a)*.85,y+dy+math.sin(a)*.85,0,a-pi/2) for a in(.2,2.3,4.4)]) for dx,dy in((6.6,-3 if y>0 else 3),)]
    for j,(x,y,r) in enumerate(((22,-20,4.2),(31,-26,3.),(30,-14,2.4),(16,-28,2.6))): k=(9,5,3)[q]; t=np.linspace(0,pi/2,k); b.lathe(np.column_stack([r*np.cos(t),r*.72*np.sin(t)]),['MEGA_d98a3a_.6_0_w',T,'MEGA_c9503a_.6_0_w','MEGA_e0c04a_.6_0_w'][j],(28,12,8)[q],(x,y,0),sharp=False); b.cols.append(('prism',ell(r*.9,r*.9,12,(x,y)),0,r*.5))
    P=ell(16,12,24 if q==0 else 10,(24,-21)); ring(b,P,off(P,.4),.05,CC); b.poly(np.column_stack([P,np.full(len(P),.02)]),'MEGA_9c6a48_.9_0_c') 
    for i,(x,y) in enumerate(((-6,30),(6,32),(-42,30),(42,32),(-6,-32),(4,-34),(-42,-32),(42,-34),(-8,12),(8,12),(-8,-10),(44,0),(-44,0))): Q=ell(1.5,1.5,14 if q==0 else 6,(x,y)); bed(b,q,Q,0,.46); tree(x,y,.45,(1,0,2,3)[i%4],.9)
    if q==0: [bench(b,x,y,0,a) for x,y,a in((-10,20,pi/2),(-10,-20,pi/2),(6,-20,-pi/2),(10,20,-pi/2),(24,-7.6,0),(24,-35,pi))]; [lamp(b,q,x,y,0,a) for x,y,a in((-27,8,0),(-27,-8,0),(27,8,pi),(27,-4,pi))]; totem(b,-2,18,0,0); bins(b,-10,6,0,0)
    return b
def via(q):
    # the viaduct of M1: a white beam with a keel, a trough for each way, one bent pillar
    b=Big(f'VIA_{q}',12); viabody(b,q,-H,H); viapillar(b,q); return b
if arg('stalls'):
    for k in range(4):
        for q in(0,1): o=solo(k,q).build(); o.location=((k-1.5)*9.5,-q*30,0); o.rotation_euler=(0,0,pi/2+.4); print(o.name,sum(len(f.vertices)-2 for f in o.data.polygons))
    b=Big('GR',1); flat(b,-30,30,-50,20,0,PV); b.build(); L=dict(sun=(48,0,20),sun_e=3.2,sky=(.6,.72,.82),sky_e=1.2)
    [render(SCR+f'/stall{i}.jpg',((i-1.5)*9.5-1.6,-6.4,2.),((i-1.5)*9.5+.2,0,1.25),30,(900,560),20,**L) for i in(1,2,3)]; render(SCR+'/stallf.jpg',(0,-52,3.),(0,-30,1.3),30,(1500,420),16,**L); sys.exit()
PIECES=[('STR',side),('STV',lambda q: side(q,True)),('MD0',mid_garden),('MD1',mid_canal),('MD2',mid_plaza),('MD3',mid_market),('VIA',via),('SQR',lambda q:square.square(q,globals())),('STS',lambda q: side(q,False,True)),('BSD',bough_side),('BEN',bough_end)]
if arg('sq'): PIECES=[p for p in PIECES if p[0]=='SQR']
if arg('bough'): PIECES=[p for p in PIECES if p[0] in('BSD','BEN','MD0','VIA')]
def shove(o):
    """the end piece is drawn from its joint; it belongs into the frame of the sector that would come next"""
    for v in o.data.vertices: v.co.x-=H
for nm,fn in PIECES:
    for q in(0,1,2):
        TREES.clear(); (LAMPS.clear(),SEATS.clear(),hf.FX.clear(),stalls.PUT.clear()) if q==0 else None; b=fn(q); hl=getattr(b,'_holes',None)
        if q==0:
            T0=[list(t) for t in TREES]; col=list(b.cols)
            if nm=='BEN':
                for t in T0: t[1]-=H
                for G_ in(LAMPS,SEATS): G_[:]=[[l[0]-H,*l[1:]] for l in G_]
                col=[(t[0],np.asarray(t[1],float)-A(H,0),*t[2:]) if isinstance(t[0],str) and t[0]!='box' else (t[0],(t[1][0]-H,t[1][1],t[1][2]),*t[2:]) for t in col]
        else: lumps(b,q,[(t[0],t[1]+(H if nm=='BEN' else 0),*t[2:]) for j,t in enumerate(T0) if q==1 or j%2==0])
        b.cols=[]; o=b.build()
        if nm=='BEN': shove(o)
        fit(o)
        if q==0:
            if nm in('MD0','MD3'): col.append(('box',(0,0,-.5),(L+.1,80.1,1.),0))
            if nm=='MD1': col+=[('box',(0,s*28.5,-.5),(L+.1,23.05,1.),0) for s in(1,-1)]+[('box',(0,0,-3.9),(L,36,1.),0)]
            if nm in('MD2','SQR'):
                c=Big('COL_'+nm); hl=hl or []
                square.floorcol(c,b._hole) if nm=='SQR' else hole(c,A([-H-.05,-40],[H+.05,-40],[H+.05,40],[-H-.05,40]),hl,0,'PLAIN_ff00ff_.5')
                for x in hl: wall(c,x[::-1],-.75,0,'PLAIN_ff00ff_.5'); c.poly(np.column_stack([x,np.full(len(x),-.7)]),'PLAIN_ff00ff_.5')
                for t in col:
                    if not isinstance(t[0],str): c.boxes([t[1]],[t[2]],'PLAIN_ff00ff_.5',R=[t[0]])
                    elif t[0]=='box': c.boxes([t[1]],[t[2]],'PLAIN_ff00ff_.5',R=[Rz(t[3])])
                    elif t[3]>0: wall(c,t[1],t[2],t[3],'PLAIN_ff00ff_.5'); c.poly(np.column_stack([t[1],np.full(len(t[1]),t[3])]),'PLAIN_ff00ff_.5')
                oc=c.build(); oc.hide_render=True; OUT.append(oc)
            else: OUT.append(cmesh(nm,col))
            BOOK[nm]={'t':T0,'l':[list(l) for l in LAMPS],'s':[list(l) for l in SEATS],'p':[list(l) for l in hf.FX.get('npc',[])],'k':[list(l) for l in stalls.PUT]}
for k in range(4):
    for q in(0,1,2): OUT.append(solo(k,q).build())
if arg('shot'):
    k=next((int(a[2:]) for a in sys.argv if a.startswith('n=')),1)
    for o in OUT: o.hide_render=o.name not in(('SQR_0',) if arg('sq') else ('STR_0',f'MD{k}_0','VIA_0'))
    if arg('sq'):
        Lg=dict(sun=(50,0,35),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.0); V=[('a',(-40,41,1.8),(10,110,3),24),('b',(-20,140,6),(3,205,4),24),('c',(-60,20,60),(0,130,0),30),('d',(0,158,.4),(0,200,3),20)]; [render(SCR+f'/sq{n}.jpg',p,t,l,(1200,640),24,**Lg) for n,p,t,l in V if not any(a.startswith('v=') for a in sys.argv) or 'v='+n in sys.argv]; sys.exit()
    if arg('quay'): Lg=dict(sun=(50,0,35),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.0); [render(SCR+f'/qw{n}.jpg',p,t,l,(1200,640),24,**Lg) for n,p,t,l in(('a',(-14,2,.4),(-4,17,-.7),24),('b',(6,-11.5,-.4),(10,-17,-.7),28))]; sys.exit()
    if arg('bough'):
        for o in OUT: o.hide_render=o.name not in('BSD_0','BEN_0','MD0_0','VIA_0'); o.location=(2*H,0,0) if o.name=='BEN_0' else (0,0,0)
        Lg=dict(sun=(50,0,35),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.0); V=[('a',(-20,-170,40),(40,-90,0),24),('b',(H-14,-140,2.2),(H+4,-160,1.5),22),('c',(H-10,-60,24),(H+34,20,0),24),('d',(H+36,-30,3.4),(H+12,20,1),20),('e',(-30,-146,1.75),(30,-147,2),22)]; [render(SCR+f'/bo{n}.jpg',p,t,l,(1000,560),16,**Lg) for n,p,t,l in V]; sys.exit()
    render(SCR+f'/st{k}.jpg',(-44,-62,24),(6,2,2),24,(1200,640),32,sun=(50,0,35),sun_e=3.4,sky=(.55,.68,.80),sky_e=1.0)
else:
    json.dump(BOOK,open(os.path.join(os.path.dirname(__file__),'../../../src/helion/street.json'),'w'),separators=(',',':')); bake_ao([o for o in OUT if o.name[-2:] in('_0','_1')],32,10.); export('hel_street',OUT)
