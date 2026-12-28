"""What the expedition left on Vespera: the sealed shelter with its airlock, the unit for the forearm, the puck that knocks, the listening stake.
python vehab.py [noexp] [shot NAME ...]"""
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fieldkit import *
import fieldkit; K_=fieldkit.K_
SH='paint#cdbfa8'; SH2='paint#9f8d78'; IN='paint#e4dfd2'; IN2='PLAIN_b9b6aa_.55_0'; RIB='PLAIN_4b443f_.5_.55'; FLR='tread#83898c'; WDN='wood#8a5a38'; CL='cloth#5d6f73'; CL2='cloth#b9a27e'; LEA='cloth#6e4030'
# ---------------------------------------------------------------- the section of the hull: half width and height along its length, floor side to roof, on the right
W,Z0,Z1=1.74,.18,2.94; FL=.32
def outline(o=0.):
    r1,r0=.86-o*.6,.34-o*.4; w,z0,z1=W-o,Z0+o,Z1-o; P=[(0,z0),(w-r0,z0)]
    P+=[(w-r0+r0*sin(a),z0+r0-r0*cos(a)) for a in [pi/2*i/8 for i in range(1,9)]]; P+=[(w,z1-r1)]; P+=[(w-r1+r1*cos(a),z1-r1+r1*sin(a)) for a in [pi/2*i/14 for i in range(1,15)]]; return P+[(0,z1)]
def halfw(z,o=0.):
    P=outline(o); b=0.
    for (x0,a),(x1,c) in zip(P,P[1:]):
        if min(a,c)-1e-9<=z<=max(a,c)+1e-9 and abs(c-a)>1e-9: b=max(b,x0+(x1-x0)*(z-a)/(c-a))
    return b
def along(o=0.,n=0):
    P=outline(o); L=[0.]
    for a,b in zip(P,P[1:]): L.append(L[-1]+hypot(b[0]-a[0],b[1]-a[1]))
    def f(t):
        d=max(0,min(1,t))*L[-1]
        for i in range(len(L)-1):
            if d<=L[i+1]+1e-9: k=(d-L[i])/max(1e-9,L[i+1]-L[i]); a,b=P[i],P[i+1]; return a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k
        return P[-1]
    return f
SO,SI=along(0),along(.13)
def tz(z,f=SO): # where on the outline a height of the upright wall lies
    a,b=.2,.75
    for _ in range(40):
        m=(a+b)/2
        if f(m)[1]<z: a=m
        else: b=m
    return a
def window(p,s,y,z,w,h,f=.0):
    """round-cornered opening in the upright wall: ring, two panes, bolts, a guard outside"""
    def ring(r,n=48): L=[]; [L.append((max(-w/2+r,min(w/2-r,w*cos(a)))+r*cos(a),max(-h/2+r,min(h/2-r,h*sin(a)))+r*sin(a))) for a in [2*pi*i/n for i in range(n)]]; return L
    R=ring(.12); X=s*W
    for x,k,rr,m in((X+s*.018,1.0,.022,RIB),(X-s*.140,1.0,.020,BR)): p.tube([(x,y+a*k,z+b*k) for a,b in R],rr,m,10,closed=True)
    n=len(R); p.grid(lambda u,v:(X+s*.02-s*.165*v,y+R[int(round(u*n))%n][0],z+R[int(round(u*n))%n][1]),n+1,3,IN2,flip=s<0)
    for x in(X-s*.02,X-s*.09): p.poly([(y+a*.985,z+b*.985) for a,b in R],'GLASS_visor',.006,axis='x') if False else p.box((x,y,z),(.008,w*.97,h*.97),'GLASS_visor',.0)
    for i in range(0,n,4): a,b=R[i]; p.cyl((X+s*.040,y+a*1.0,z+b*1.0),.007,.008,ST,6,'x')
    for k in(-1,1): p.tube([(X+s*.02,y+k*w*.17,z-h/2-.02),(X+s*.075,y+k*w*.17,z-h/2+.03),(X+s*.075,y+k*w*.17,z+h/2-.03),(X+s*.02,y+k*w*.17,z+h/2+.02)],.010,DM,8,smoothn=2)
def facing(p,on=True):
    """sheets of the hull are drawn the right way round: two of them a hand apart are more than the exporter's own judgement (kit.orient_all) can tell"""
    if not on: del p.grid; return
    G=type(p).grid
    def g(*a,**k):
        n=len(p.bm.faces); G(p,*a,**k); p.bm.faces.ensure_lookup_table(); L=p.bm.faces.layers.int.get('fix')
        for i in range(n,len(p.bm.faces)): p.bm.faces[i][L]=1
    p.grid=g
def hab():
    p=P_('vhab',9); facing(p); r=random.Random(11); L0,L1=-3.25,3.25; yb=[L0+.0,-1.75,-.42,.92,2.10,L1]; WIN={(1,1):None}
    # --- skin: panels between hoops, quilted dust armour below the shoulder, bare paint above
    wins=[(1,.25,1.55,.92,.52),(-1,1.52,1.62,.62,.44)] # side, y, z, wide, high
    ts=[0,.155,tz(1.12),tz(2.08),.80,1.]
    def skin(s,f,o,m,fl,ys,t0,t1,q=0,nu=10,nv=10):
        def g(u,v):
            x,z=f(t0+(t1-t0)*u); y=ys[0]+(ys[1]-ys[0])*v; d=q*(abs(sin(u*pi*2))**.5*abs(sin(v*pi*3))**.5) if q else 0; X=o+d; nx=x/hypot(x,(z-1.5)*.9+1e-6); nz=(z-1.5)*.9/hypot(x,(z-1.5)*.9+1e-6); return (s*(x+nx*X),y,z+nz*X)
        p.grid(g,nu,nv,m,flip=(s>0)!=fl,tile=1.1)
    for s in(-1,1):
        for i in range(5):
            y0,y1=yb[i],yb[i+1]
            for j in range(5):
                t0,t1=ts[j],ts[j+1]; W_=[w for w in wins if w[0]==s and y0<w[1]<y1] if j==2 else []
                if not W_:
                    if j: skin(s,SO,.0,SH if j>1 else SH2,False,(y0+.035,y1-.035),t0+.004,t1-.004,.016 if j in(1,2) else 0,26 if j<3 else 14,22 if j<3 else 8)
                    if j: skin(s,SI,.0,IN if j!=4 else IN2,True,(y0,y1),t0,t1,0,10,3)
                else: # four strips round a window
                    _,wy,wz,ww,wh=W_[0]; a,b=tz(wz-wh/2),tz(wz+wh/2); A,B=tz(wz-wh/2,SI),tz(wz+wh/2,SI)
                    for q0,q1,Y in((t0+.004,a,(y0+.035,y1-.035)),(b,t1-.004,(y0+.035,y1-.035)),(a,b,(y0+.035,wy-ww/2)),(a,b,(wy+ww/2,y1-.035))): skin(s,SO,.0,SH,False,Y,q0,q1,0,8,3)
                    for q0,q1,Y in((ts[j],A,(y0,y1)),(B,ts[j+1],(y0,y1)),(A,B,(y0,wy-ww/2)),(A,B,(wy+ww/2,y1))): skin(s,SI,.0,IN,True,Y,q0,q1,0,6,3)
                    window(p,s,wy,wz,ww,wh); [p.box((s*(W+.005),wy+a*(ww/2-.05),wz+b*(wh/2-.05)),(.03,.10,.10),SH,.0) for a in(-1,1) for b in(-1,1) if False]
        # behind the panels a dark skin, so that no joint looks into the room; along the joints a strip with its bolts
        for i in range(5):
            ya,yb_=yb[i],yb[i+1]; W_=[w for w in wins if w[0]==s and ya<w[1]<yb_]
            for t0,t1,Y in ([(.12,1.,(ya,yb_))] if not W_ else [(.12,tz(W_[0][2]-W_[0][4]/2-.03),(ya,yb_)),(tz(W_[0][2]+W_[0][4]/2+.03),1.,(ya,yb_)),(tz(W_[0][2]-W_[0][4]/2-.03),tz(W_[0][2]+W_[0][4]/2+.03),(ya,W_[0][1]-W_[0][3]/2-.03)),(tz(W_[0][2]-W_[0][4]/2-.03),tz(W_[0][2]+W_[0][4]/2+.03),(W_[0][1]+W_[0][3]/2+.03,yb_))]): skin(s,SO,-.022,RIB,False,Y,t0,t1,0,24 if not W_ else 8,2)
        for t in ts[1:5]:
            x,z=SO(t); a=atan2(.86*max(0,(z-(Z1-.86))/.86),1.) if z>Z1-.86 else 0.
            p.tube([(s*(x+.006),L0+.02,z),(s*(x+.006),L1-.02,z)],.021,RIB,8); [p.cyl((s*(x+.026),yb[i]+.18+k*(yb[i+1]-yb[i]-.36)/3,z),.008,.010,ST,6,'x') for i in range(5) for k in range(4) if t<.79]
        # hoops, outside and in; a rail along the shoulder; seams with bolts
        for y in yb: H=[SO(.12+.88*i/40) for i in range(41)]; p.tube([(s*(x+.012),y,z+.004) for x,z in H],.034,RIB,10); [p.cyl((s*(x+.045),y,z+.02),.010,.012,ST,6,'x') for x,z in H[4:22:3]]
        for y in yb[1:-1]: H=[SI(.14+.86*i/36) for i in range(37)]; p.tube([(s*(x-.004),y,z-.004) for x,z in H],.020,IN2,8)
        p.tube([(s*(W+.075),L0+.25,2.02),(s*(W+.075),L1-.25,2.02)],.018,YE,10); [p.tube([(s*(W+.0),y,2.0),(s*(W+.075),y,2.02)],.012,DM,8) for y in(-2.9,-1.75,-.42,.92,2.1,2.9)]
        p.box((s*(W+.022),2.68,1.30),(.006,.82,.24),'DECAL_VESPERA~',0,uvr=(0,0,1,1),face='+x' if s>0 else '-x'); p.box((s*(W+.022),-2.45,1.42),(.006,1.02,.30),'DECAL_SHELTER ONE~',0,uvr=(0,0,1,1),face='+x' if s>0 else '-x')
        p.box((s*(W+.020),-2.45,1.17),(.006,1.02,.035),YE,0); p.box((s*(W+.020),-2.45,1.66),(.006,1.02,.035),YE,0)
        # legs with jacks, chain anchors
        for y in(-2.6,-.42,2.1): p.box((s*1.42,y,.10),(.20,.20,.22),RIB,.014,2); foot(p,(s*1.42,y,-.24),.19,.24); p.tube([(s*1.42,y,.05),(s*1.92,y,-.10)],.018,DM,8); p.lathe([(0,-.25),(.016,-.15),(.030,.0),(.05,.02),(0,.035)],ST,10,c=(s*1.92,y,-.11))
    # belly: a tray and a skirt of ash-proof cloth
    p.box((0,0,Z0+.02),(2.9,6.4,.07),RIB,.01,1); [p.grid(lambda u,v,s=s:(s*(1.62+.10*v+.02*sin(u*43)),-3.2+6.4*u,Z0+.10-.42*v),190,5,'cloth#6a4a40',flip=s>0,tile=.8) for s in(-1,1)]; [p.grid(lambda u,v,k=k:(-1.62+3.24*u,k*(3.24+.08*v+.02*sin(u*23)),Z0+.10-.42*v),110,5,'cloth#6a4a40',flip=k<0,tile=.8) for k in(-1,1)]
    # --- end walls, with doorways: outer at the front, inner after the lock, blank at the back
    dw,dz0,dz1=.96,FL,FL+2.06
    def wall(y,nrm,m,o,door,x0_=None):
        zt=Z1-o; N=22
        for s in(-1,1):
            def side(u,v): z=Z0+o+(dz1-Z0-o)*v; a=dw/2 if door else 0.; return (s*(a+(halfw(z,o)-a)*u),y,z)
            p.grid(side,5,N,m,flip=(s>0)!=(nrm<0),tile=1.1,smooth=False)
            def top(u,v): z=dz1+(zt-.002-dz1)*v; return (s*halfw(z,o)*u,y,z)
            p.grid(top,9,10,m,flip=(s>0)!=(nrm<0),tile=1.1,smooth=False)
        if door: p.grid(lambda u,v:((u-.5)*dw,y,Z0+o+(dz0-Z0-o)*v),2,2,m,flip=nrm>0)
    wall(L0-.0,-1,SH,0,True); wall(L0+.10,1,IN,.13,True); wall(-1.70,-1,IN,.13,True); wall(-1.58,1,IN,.13,True); wall(L1,1,SH,0,False); wall(L1-.12,-1,IN,.13,False)
    def frame(y,o,m=YE): # a doorway: posts, lintel, sill, rubber, a lamp over it
        for s in(-1,1): p.box((s*(dw/2+.045),y,(dz0+dz1)/2+.02),(.11,.24+o,dz1-dz0+.10),m,.014,2); p.box((s*(dw/2-.006),y,(dz0+dz1)/2),(.020,.20,dz1-dz0-.04),RU,.004,1); [p.cyl((s*(dw/2+.05),y-(.125+o/2),dz0+.2+.42*k),.012,.01,ST,6,'y') for k in range(5)]
        p.box((0,y,dz1+.055),(dw+.20,.24+o,.13),m,.014,2); p.box((0,y,dz0-.012),(dw+.02,.26+o,.030),'tread#8c949a',.004,1); [p.box((-.36+.12*i,y-(.122+o/2),dz1+.055),(.055,.004,.10),BK,0,rot=(0,.6,0)) for i in range(7)]
    frame(L0+.05,.02); frame(-1.64,.02,GR)
    # rails the leaves run on
    for y in(L0+.05,-1.64): p.box((.50,y+.135,dz1+.055),(2.0,.05,.05),DM,.006,1); p.box((.50,y+.135,dz0-.004),(2.0,.05,.02),DM,.004,1)
    # --- front: hood against the ash, two lamps, a wheel nobody needs, a plate, a step
    p.grid(lambda u,v:((u-.5)*1.7*(1+.10*v),L0-.62*v,dz1+.34-.16*v*v-.18*(2*u-1)**2),18,8,SH,flip=True,tile=.9); p.grid(lambda u,v:((u-.5)*1.7*(1+.10*v),L0-.62*v,dz1+.318-.16*v*v-.18*(2*u-1)**2),18,8,SH2,tile=.9); p.tube([((u-.5)*1.87,L0-.62,dz1+.17-.18*(2*u-1)**2) for u in [i/18 for i in range(19)]],.017,YE,10)
    facing(p,False)
    for s in(-1,1): p.tube([(s*.80,L0,dz1-.15),(s*.86,L0-.58,dz1+.02)],.014,DM,8); p.box((s*.80,L0-.07,1.96),(.12,.10,.20),GR,.02,3); p.box((s*.80,L0-.125,1.96),(.08,.02,.15),'EMIT_ffd9a0_5',.006,2); [p.tube([(s*.80-.05,L0-.14,1.90+.06*i),(s*.80+.05,L0-.14,1.90+.06*i)],.004,DM,6) for i in range(3)]
    p.box((1.08,L0-.02,1.52),(.52,.05,.34),GR,.012,2); p.box((1.08,L0-.047,1.52),(.46,.004,.28),'DECAL_KNOCK FIRST~',0,uvr=(0,0,1,1),face='-y'); p.box((-1.06,L0-.03,1.36),(.24,.08,.34),GR,.014,2); p.box((-1.06,L0-.073,1.42),(.18,.004,.14),'SCR_hlock',0,uvr=(0,0,1,1),face='-y'); p.cyl((-1.06,L0-.075,1.25),.032,.02,YE,20,'y'); p.cyl((-1.06,L0-.088,1.25),.022,.014,'EMIT_7df0d0_2',18,'y')
    for i in range(4): p.box((0,L0-.30-.36*i,FL-.06-.085*i),(1.25,.34,.03),FLR,.004,1,rot=(.23,0,0))
    for s in(-1,1): p.tube([(s*.66,L0-.02,FL-.04),(s*.66,L0-1.55,-.06)],.028,YE,10); p.tube([(s*.72,L0-.10,FL+.0),(s*.72,L0-.10,FL+.95),(s*.72,L0-1.35,FL+.58),(s*.72,L0-1.35,-.05)],.018,YE,10,smoothn=2)
    # --- back: air plant, bottles in a rack, radiator, conduit
    p.box((-.72,L1+.24,1.15),(1.10,.44,1.42),GR,.03,3); [p.box((-.72,L1+.468,.62+.075*i),(.96,.012,.045),BK,.004,1,rot=(.5,0,0)) for i in range(7)]; p.torus((-.72,L1+.47,1.52),.235,.016,DM,36,8,axis='y'); [p.tube([(-.72-.23*cos(a),L1+.476,1.52-.23*sin(a)),(-.72+.23*cos(a),L1+.476,1.52+.23*sin(a))],.004,ST,6) for a in [pi*i/6 for i in range(6)]]; [p.torus((-.72,L1+.474,1.52),.05+.045*i,.0035,ST,32,5,axis='y') for i in range(4)]
    for i in range(3): p.lathe([(0,0),(.09,.0),(.125,.05),(.13,.10),(.13,1.10),(.115,1.18),(.05,1.25),(.032,1.27),(.032,1.33),(0,1.33)],['paint#b8452e','paint#d9dcd8','paint#d9dcd8'][i],28,c=(.28+.31*i,L1+.20,.36)); p.cyl((.28+.31*i,L1+.20,1.72),.042,.05,BR,16); p.tube([(.28+.31*i,L1+.20,1.74),(.28+.31*i,L1+.12,1.90),(-.1,L1+.10,1.94)],.010,CU,8,smoothn=3)
    for z in(.70,1.30): p.box((.59,L1+.345,z),(1.02,.02,.05),YE,.004,1); p.box((.59,L1+.07,z),(1.02,.03,.06),DM,.004,1)
    for i in range(16): p.box((-1.0+.133*i,.25,Z1+.17),(.012,1.9,.20),'PLAIN_a9a49a_.4_.7',.002,1)
    [p.tube([(-1.08,y,Z1+.12),(1.08,y,Z1+.12)],.016,CU,8) for y in(-.5,-.1,.3,.7,1.0)]; [p.tube([(s*1.0,-.62,Z1+.02),(s*1.0,-.62,Z1+.24),(s*1.0,1.12,Z1+.24),(s*1.0,1.12,Z1+.02)],.014,DM,8,smoothn=2) for s in(-1,1)]
    # roof: a mast with a lamp, a dish that looks up, a hatch that has never been opened
    p.tube([(-.95,2.6,Z1-.12),(-.95,2.6,Z1+1.5)],.022,YE,12); p.lathe([(0,0),(.05,0),(.055,.02),(.05,.04),(0,.04)],GR,18,c=(-.95,2.6,Z1+1.50)); [p.tube([(-.95+.04*cos(a),2.6+.04*sin(a),Z1+1.53),(-.95+.04*cos(a),2.6+.04*sin(a),Z1+1.70)],.004,ST,6) for a in(0,1.57,3.14,4.71)]; p.lathe([(0,1.70),(.055,1.70),(.05,1.73),(0,1.75)],YE,18,c=(-.95,2.6,Z1)); p.lathe([(0,1.55),(.030,1.555),(.038,1.62),(.030,1.685),(0,1.69)],'EMIT_ff7a4a_7',18,c=(-.95,2.6,Z1))
    with p.at(.75,2.5,Z1+.42,rx=-.5): p.lathe([(.02,0),(.16,.022),(.30,.078),(.38,.13),(.37,.128),(.28,.086),(.14,.032),(0,.010)],WP,36,cap=False); p.tube([(0,0,0),(0,0,.32)],.007,ST,8); p.lathe([(0,.30),(.022,.31),(.024,.35),(0,.37)],BR,14); p.lathe([(0,-.10),(.05,-.09),(.05,-.01),(0,0)],GR,18)
    p.tube([(.75,2.5,Z1-.1),(.75,2.5,Z1+.36)],.030,DM,12); p.torus((0,-1.1,Z1+.01),.36,.026,RIB,40,8); p.lathe([(0,.06),(.20,.055),(.33,.03),(.35,0)],SH,36,c=(0,-1.1,Z1)); p.torus((0,-1.1,Z1+.10),.15,.012,YE,28,8); [p.tube([(0,-1.1,Z1+.08),(.15*cos(a),-1.1+.15*sin(a),Z1+.10)],.008,YE,8) for a in(0,2.09,4.19)]
    # --- inside: floor, trays under the roof, light
    for i in range(12):
        y=-3.02+.522*i
        if abs(y+1.64)<.2: continue
        for x in(-.72,.0,.72): p.box((x,y,FL-.015),(.70,.505,.030),FLR,.004,1)
    [p.box((s*1.33,.76,FL+.05),(.42,4.6,.13),IN2,.02,2) for s in(-1,1)]; [p.box((s*1.06,.76,FL+.05),(.02,4.6,.06),'EMIT_ffca90_1.6',.004,1) for s in(-1,1)]
    for s in(-1,1): p.box((s*.42,.76,2.70),(.16,4.3,.05),GR,.012,2); p.box((s*.42,.76,2.672),(.10,4.2,.012),'EMIT_ffe6c4_4',.003,1)
    p.box((0,-2.42,2.72),(.30,.9,.05),GR,.012,2); p.box((0,-2.42,2.692),(.22,.8,.012),'EMIT_cfe6ff_4',.003,1)
    for k,(x,m,q) in enumerate(((-.10,RU,.022),(-.03,CU,.012),(.02,CU,.012),(.09,OR,.016))): p.tube([(x,-1.55,2.74),(x,3.05,2.74)],q,m,8)
    [p.box((.0,y,2.75),(.34,.05,.05),DM,.006,1) for y in(-1.2,-.2,.8,1.8,2.8)]; p.tube([(.70,-1.4,2.50),(.70,2.9,2.50)],.014,YE,10); [p.tube([(.70,y,2.50),(.76,y,2.62)],.010,DM,8) for y in(-1.4,.05,1.5,2.9)]
    # the lock: nozzles that blow the ash off, a grating that takes it, a gauge
    for s in(-1,1):
        for i in range(4): p.lathe([(0,0),(.030,0),(.034,.015),(.020,.05),(.010,.055),(0,.05)],BR,16,c=(s*1.40,-2.95+.34*i,1.0+.0*i),rot=(0,-s*pi/2,0)); p.lathe([(0,0),(.030,0),(.034,.015),(.020,.05),(.010,.055),(0,.05)],BR,16,c=(s*1.40,-2.95+.34*i,1.75),rot=(0,-s*pi/2,0))
        p.tube([(s*1.45,-2.97,1.0),(s*1.45,-1.85,1.0)],.022,CU,10); p.tube([(s*1.45,-2.97,1.75),(s*1.45,-1.85,1.75),(s*1.40,-1.80,2.2),(s*.9,-1.80,2.62)],.022,CU,10,smoothn=3)
    p.box((-1.12,-1.735,1.45),(.30,.06,.40),GR,.012,2); p.box((-1.12,-1.768,1.50),(.24,.004,.20),'SCR_hlock',0,uvr=(0,0,1,1),face='-y'); p.cyl((-1.12,-1.77,1.32),.030,.02,YE,20,'y')
    # left: the cradle that fills the suit and the unit
    with p.at(-1.36,-.98,0):
        p.box((-.02,0,1.30),(.26,.86,1.70),GR,.03,3); p.box((.115,0,1.32),(.02,.72,1.52),IN,.010,2); p.torus((.14,-.17,1.36),.12,.018,YE,30,10,axis='x'); p.torus((.150,-.17,1.36),.095,.007,'EMIT_7fd0e8_4',30,8,axis='x'); p.cyl((.135,-.17,1.36),.075,.03,BK,24,'x'); [p.cyl((.152,-.17+.04*cos(a),1.36+.04*sin(a)),.007,.02,BR,10,'x') for a in [2*pi*i/6 for i in range(6)]]
        p.box((.13,.18,1.78),(.02,.30,.30),BK,.004,2); p.box((.142,.18,1.78),(.003,.27,.26),'SCR_hdock',0,uvr=(0,0,1,1),face='+x'); [p.box((.13,.08+.07*i,1.54),(.014,.045,.030),[OR,'PLAIN_2f7f78_.5_0','PLAIN_cfd3cf_.5_0','PLAIN_cfd3cf_.5_0'][i],.004,1) for i in range(4)]; p.box((.128,0,2.02),(.004,.60,.10),'DECAL_CHARGE~',0,uvr=(0,0,1,1),face='+x')
        for k,(y,m) in enumerate(((.06,OR),(.18,'PLAIN_2c5d86_.5_0'),(.30,RU))): p.tube([(.12,y,1.36),(.24,y,1.20),(.26,y+.02,.86),(.18,y+.03,.72),(.12,y+.02,.92)],.017,m,10,smoothn=4); p.cyl((.13,y,1.36),.028,.05,BR,16,'x'); p.cyl((.13,y+.02,.93),.024,.05,ST,14,'x')
        for i in range(2): p.lathe([(0,0),(.055,0),(.075,.03),(.078,.36),(.06,.43),(.02,.46),(0,.46)],['paint#d9dcd8','paint#b8452e'][i],22,c=(.10+.0*i,-.32+.17*i,.52)); p.torus((.10,-.32+.17*i,.70),.079,.006,DM,24,6)
    # right: desk under the window with the map, a radio, papers
    p.box((1.18,.32,.98),(.66,1.72,.045),WDN,.010,2,tile=.8); p.box((1.45,.32,.72),(.06,1.6,.48),IN2,.01,2); [p.tube([(.90,y,.36),(.90,y,.96)],.018,DM,10) for y in(-.48,1.12)]
    with p.at(1.40,-.22,1.30,ry=-.12): p.box((0,0,0),(.05,.62,.46),GR,.014,3); p.box((-.027,0,.01),(.004,.57,.40),'SCR_hmap',0,uvr=(0,0,1,1),face='-x'); p.tube([(.02,0,-.23),(.03,0,-.31)],.03,DM,12)
    p.box((1.33,.98,1.12),(.26,.36,.22),'paint#4d5a4c',.014,3); p.box((1.197,.98,1.14),(.004,.20,.09),'SCR_hradio',0,uvr=(0,0,1,1),face='-x'); [knob(p,(1.195,.86+.08*i,1.055),.018,.02,BK,'x') for i in range(3)]; [p.box((1.196,1.10,1.10+.022*i),(.004,.09,.008),BK,0) for i in range(5)]; p.tube([(1.33,1.12,1.23),(1.36,1.14,1.62)],.003,ST,6)
    for i,(x,y,a) in enumerate(((1.02,.42,.1),(1.06,.62,-.25),(.98,.55,.5))): p.box((x,y,1.004+.0016*i),(.21,.148,.001),'PLAIN_e8e2d0_.8_0',0,rot=(0,0,a))
    p.tube([(1.0,.47,1.012),(1.12,.40,1.014)],.004,OR,8); mug(p,(.98,.18,1.003),'PLAIN_e8e4da_.3_0'); lampj(p,(1.38,.52,1.0))
    p.lathe([(0,0),(.19,0),(.20,.02),(.05,.04),(.03,.06),(.03,.44),(0,.44)],DM,24,c=(.70,.30,FL)); p.lathe([(0,0),(.17,0),(.185,.02),(.185,.055),(.15,.075),(0,.08)],LEA,30,c=(.70,.30,FL+.42))
    # left: the bunk with a blanket, drawers below, a shelf with books above
    p.box((-1.17,1.72,.66),(.74,1.98,.52),IN2,.014,2); [(p.box((-.795,.98+.49*i,.62),(.012,.46,.34),IN,.008,2),p.box((-.782,.98+.49*i,.70),(.016,.14,.022),BK,.006,2)) for i in range(4)]
    def mat_(u,v): q=min(1,min(u,1-u)*30)*min(1,min(v,1-v)*9); return (-1.53+.72*v,.76+1.92*u,.92+.11*q**.5)
    p.grid(mat_,44,14,'cloth#cfc8b6',flip=True,tile=.6)
    def blan(u,v): x=-1.50+.76*v; y=1.20+1.44*u; d=max(0,x+.80); return (x-.55*d,y+.015*sin(v*9+u*3),1.080+.012*sin(u*17+v*3)*sin(v*11)+.016*sin(u*5.3+1)-d*2.6)
    p.grid(blan,50,24,CL,flip=True,tile=.35); p.grid(lambda u,v:blan(.0+.10*u,v)[:2]+(blan(.10*u,v)[2]+.012,),6,24,CL2,flip=True,tile=.35)
    def pil(u,v): q=(min(1,min(u,1-u)*6)*min(1,min(v,1-v)*6))**.5; return (-1.42+.50*v,.82+.32*u,1.03+.12*q-.015*sin(v*3.1))
    p.grid(pil,20,24,'cloth#ded8c8',flip=True,tile=.4); p.box((-1.40,1.72,2.02),(.26,1.7,.025),WDN,.006,2,tile=.8); p.tube([(-1.28,.90,2.09),(-1.28,2.54,2.09)],.007,BR,8)
    y=1.0; k=0
    while y<1.86: t=r.uniform(.022,.050); h=r.uniform(.17,.24); p.box((-1.43,y+t/2,2.033+h/2),(.17,t*.94,h),['cloth#7a3b2e','cloth#2f4a58','cloth#c2a35c','cloth#4c5b3a','cloth#ddd6c4','cloth#5a3a52'][k%6],.003,1,rot=(.0 if k!=9 else .22,0,0)); y+=t+.001; k+=1
    plantpot(p,(-1.40,2.14,2.035),r); p.box((-1.42,2.38,2.09),(.12,.16,.11),'PLAIN_b0713a_.6_0',.01,2)
    # back wall: tap and basin, kettle, cups on hooks, packets; the air plant hums behind a grille; a clock
    p.box((.62,2.86,.80),(1.30,.52,.92),IN2,.014,2); p.box((.62,2.85,1.275),(1.36,.56,.035),'PLAIN_8d9498_.3_.9',.006,2); [(p.box((.22+.40*i,2.594,.78),(.37,.012,.74),IN,.008,2),p.box((.22+.40*i,2.582,1.08),(.12,.016,.022),BK,.006,2)) for i in range(3)]
    p.lathe([(.17,.0),(.165,-.03),(.13,-.11),(.03,-.13),(0,-.13)],'PLAIN_a8aeb0_.22_.95',32,c=(.30,2.82,1.296)); p.torus((.30,2.82,1.295),.172,.008,'PLAIN_a8aeb0_.22_.95',36,8); p.tube([(.30,3.02,1.29),(.30,3.02,1.50),(.30,2.95,1.56),(.30,2.86,1.54),(.30,2.85,1.50)],.013,BR,12,smoothn=4); p.box((.30,3.02,1.36),(.05,.05,.05),BR,.01,2); p.tube([(.30,3.02,1.38),(.37,3.00,1.40)],.007,BR,8)
    p.lathe([(0,0),(.085,0),(.095,.015),(.10,.06),(.085,.13),(.045,.165),(.018,.17),(.018,.19),(0,.195)],'PLAIN_9c3b2a_.35_.2',30,c=(.78,2.86,1.31)); p.tube([(.86,2.86,1.38),(.94,2.86,1.42),(.965,2.86,1.46)],.012,'PLAIN_9c3b2a_.35_.2',10,smoothn=2); p.tube([(.71,2.86,1.46),(.74,2.86,1.56),(.82,2.86,1.56),(.85,2.86,1.46)],.008,BK,8,smoothn=3); p.cyl((.78,2.86,1.302),.10,.016,BK,28)
    p.tube([(-.02,3.08,1.86),(1.22,3.08,1.86)],.008,BR,8); [mug(p,(.10+.15*i,3.04,1.755),['PLAIN_e8e4da_.3_0','PLAIN_31596a_.3_0','PLAIN_c77f2e_.3_0'][i]) for i in range(3)]; [p.box((.62+.10*i,3.04,1.99),(.085,.10,.20-.03*(i%2)),['paint#b08d4a','paint#5c7a5c','paint#a8503a','paint#5b7390','paint#b08d4a'][i],.008,2) for i in range(5)]; p.box((.62,3.05,1.875),(1.26,.14,.018),WDN,.004,1)
    p.box((-.55,3.10,1.95),(.70,.03,.52),GR,.01,2); [p.box((-.55,3.078,1.74+.045*i),(.62,.012,.020),IN2,.003,1,rot=(.5,0,0)) for i in range(10)]; p.lathe([(0,0),(.12,0),(.125,.01),(.125,.03),(.115,.035),(0,.035)],GR,36,c=(-.55,3.10,2.42),rot=(pi/2,0,0)); p.cyl((-.55,3.062,2.42),.112,.004,'PLAIN_ece6d6_.6_0',36,'y'); [p.box((-.55+.092*sin(a),3.058,2.42+.092*cos(a)),(.006,.003,.020),BK,0,rot=(0,a,0)) for a in [2*pi*i/12 for i in range(12)]]
    # what TALLOW pinned to the wall: a drawing of the rooms below, tallies in five strokes
    p.box((-.55,3.115,1.38),(.62,.008,.46),'cloth#8a6a48',.002,1,tile=.3); p.box((-.62,3.107,1.42),(.36,.002,.28),'DECAL_IV AND I~',0,uvr=(0,0,1,1),face='-y'); [p.cyl((-.62+a*.17,3.104,1.42+b*.13),.006,.006,OR,8,'y') for a in(-1,1) for b in(-1,1)]
    for g in range(7): x=-1.42+.0*g; [p.box((-1.594 if False else x+.008,-.30+.085*g+.014*k,1.72),(.002,.004,.070),'PLAIN_3a2620_.8_0',0) for k in range(4)]; p.box((x+.009,-.30+.085*g+.021,1.72),(.002,.075,.004),'PLAIN_3a2620_.8_0',0,rot=(.45,0,0))
    # a coat on a hook, boots by the door, extinguisher
    p.lathe([(0,0),(.06,0),(.072,.02),(.074,.32),(.055,.38),(.02,.40),(0,.40)],'paint#b8452e',24,c=(1.36,-1.38,FL+.03)); p.cyl((1.36,-1.38,FL+.46),.022,.06,BK,14); p.tube([(1.36,-1.38,FL+.47),(1.28,-1.38,FL+.44),(1.27,-1.38,FL+.20)],.010,BK,8,smoothn=3)
    # solid
    CB=p.colbox; CB((0,.0,.16),(2*W-.1,6.5,.30)); [CB((s*(W-.06),0,1.45),(.16,6.5,2.4)) for s in(-1,1)]; CB((0,0,Z1-.02),(2*W-.5,6.5,.16)); CB((0,L1-.05,1.5),(2*W,.16,2.6)); [CB((s*(dw/2+.62),y,1.45),(1.24,.16,2.4)) for s in(-1,1) for y in(L0+.05,-1.64)]; [CB((0,y,dz1+.25),(dw+.1,.16,.44)) for y in(L0+.05,-1.64)]
    for i in range(6): CB((0,L0-.14-.25*i,(FL-.03-.055*i)/2-.05),(1.3,.26,FL-.03-.055*i+.1))
    [CB((s*.72,L0-.75,.6),(.05,1.3,1.1)) for s in(-1,1)]; CB((-1.38,-.98,1.3),(.36,.9,2.0)); CB((1.20,.32,.68),(.62,1.72,.66)); CB((.70,.30,.55),(.34,.34,.46)); CB((-1.17,1.72,.70),(.78,2.0,.76)); CB((.62,2.86,.82),(1.34,.56,.98)); CB((-.72,L1+.24,1.1),(1.1,.5,1.6)); CB((.59,L1+.2,1.0),(1.0,.36,1.4)); [CB((s*1.35,.76,.40),(.44,4.6,.2)) for s in(-1,1)]
    p.build(36)
    # the leaf, drawn once: runs behind the wall
    d=Part('A_hdoor',None,origin=(X0['vhab'],L0+.185,0)); d.box((0,0,(dz0+dz1)/2),(1.06,.07,2.10),IN,.018,3); d.box((0,-.040,(dz0+dz1)/2),(.90,.014,1.92),SH,.010,2); d.box((0,.040,(dz0+dz1)/2),(.90,.014,1.92),IN2,.010,2); [d.box((0,s*.050,dz0+.55+.62*k),(.86,.012,.035),RIB,.004,1) for s in(-1,1) for k in range(3)]
    d.torus((0,-.048,1.86),.145,.013,BR,36,10,axis='y'); d.torus((0,.048,1.86),.145,.013,BR,36,10,axis='y'); d.cyl((0,-.049,1.86),.138,.006,'GLASS_visor',36,'y'); d.cyl((0,-.043,1.86),.14,.004,BK,36,'y') if False else None
    for s in(-1,1): (d.box((.32,s*.047,1.33),(.13,.008,.30),YE,.004,2),d.box((.32,s*.0495,1.33),(.095,.006,.25),BK,.003,2),d.tube([(.32,s*.050,1.23),(.32,s*.050,1.43)],.009,ST,10)); d.box((-.12,s*.048,1.30),(.44,.004,.14),'DECAL_ONE DOOR^',0,uvr=(0,0,1,1),face='-y' if s<0 else '+y'); [d.cyl((a*.40,s*.048,dz0+.16+.58*k),.013,.010,ST,8,'y') for a in(-1,1) for k in range(4)]
    d.box((-.525,0,(dz0+dz1)/2),(.03,.09,2.06),RU,.008,2); d.build(36)
    f=Part('A_hfan',None,origin=(X0['vhab']-.72,L1+.455,1.52)); f.cyl((0,0,0),.045,.04,BK,20,'y')
    for i in range(7):
        with f.at(0,0,0,ry=2*pi*i/7): f.grid(lambda u,v:(.04+.17*u,-.012+.024*v*(1.2-u*.4),(v-.5)*(.05+.05*u)),6,4,'PLAIN_3a3f42_.4_.2'); f.grid(lambda u,v:(.04+.17*u,-.010+.024*v*(1.2-u*.4),(v-.5)*(.05+.05*u)),6,4,'PLAIN_3a3f42_.4_.2',flip=True)
    f.build(40)
def mug(p,c,m): p.lathe([(0,0),(.034,0),(.040,.006),(.041,.088),(.038,.090),(.036,.086),(.034,.010),(0,.008)],m,26,c=c); p.torus((c[0]+.048,c[1],c[2]+.047),.022,.006,m,18,8,axis='y')
def lampj(p,c):
    x,y,z=c; p.lathe([(0,0),(.055,0),(.06,.010),(.02,.022),(0,.024)],BK,24,c=c); p.tube([(x,y,z+.02),(x-.02,y+.04,z+.24),(x-.16,y-.02,z+.38)],.007,BR,10,smoothn=2); p.lathe([(.020,.06),(.030,.05),(.062,-.01),(.066,-.03),(.062,-.028),(.026,.045)],'paint#3f5b52',26,c=(x-.17,y-.02,z+.37),rot=(.0,.35,0),cap=False); p.lathe([(0,-.02),(.020,-.015),(.026,.01),(.016,.035),(0,.04)],'EMIT_ffd9a0_6',16,c=(x-.168,y-.02,z+.372))
def plantpot(p,c,r):
    x,y,z=c; p.lathe([(0,0),(.050,0),(.066,.10),(.072,.10),(.072,.12),(.062,.12),(.060,.095),(0,.095)],'PLAIN_a85c3c_.75_0',24,c=c)
    for i in range(17): a=i*2.4; l=r.uniform(.10,.19); b=r.uniform(.5,1.2); q=(cos(a),sin(a)); p.grid(lambda u,v,a=a,l=l,b=b,q=q:(x+q[0]*l*u*b-q[1]*(v-.5)*.034*sin(pi*min(1,u*.92+.08))**.7,y+q[1]*l*u*b+q[0]*(v-.5)*.034*sin(pi*min(1,u*.92+.08))**.7,z+.095+l*(1.5*u-1.05*u*u)+.006*abs(v-.5)),7,4,'PLAIN_4f7a3c_.6_0_leaf')
# ---------------------------------------------------------------- the unit for the left forearm. Elbow to wrist runs along -z of the bone; here: length along y, outside of the arm up
def unit():
    p=Part('H_unit',origin=(NX[0]+1,0,0)); NX[0]+=2; K0=NX[0]-1
    for y in(-.075,.055): p.torus((0,y,0),.058,.0075,BK,36,8,axis='y'); p.box((.0,y,-.058),(.030,.018,.014),BR,.003,2)
    p.grid(lambda u,v:((.064+.006*sin(pi*v))*sin((u-.5)*2.7),-.105+.19*v,(.064+.006*sin(pi*v))*cos((u-.5)*2.7)),20,14,WP,flip=False); p.grid(lambda u,v:(.058*sin((u-.5)*2.7),-.105+.19*v,.058*cos((u-.5)*2.7)),20,2,BK,flip=True)
    p.box((0,-.012,.074),(.060,.150,.022),GR,.007,3); p.box((0,-.020,.0865),(.034,.108,.004),BK,.002,1); [p.cyl((s*.024,y,.086),.0032,.004,ST,6) for s in(-1,1) for y in(-.078,.054)]
    p.lathe([(.0,-.022),(.020,-.022),(.026,-.014),(.027,.010),(.022,.022),(.016,.022),(.014,.006),(0,.004)],BR,28,c=(0,-.112,.052),rot=(pi/2,0,0)); p.lathe([(0,.008),(.012,.010),(.010,.016),(0,.018)],'GLASS_lens',20,c=(0,-.112,.052),rot=(pi/2,0,0)); [p.torus((0,-.112-.006*k,.052),.0275-.001*k,.0018,CU,28,6,axis='y') for k in range(4)]
    for s in(-1,1): p.tube([(s*.030,.050,.070),(s*.046,.0,.058),(s*.040,-.070,.056),(s*.018,-.098,.056)],.0050,OR if s>0 else CU,8,smoothn=4); p.box((s*.050,.030,.044),(.014,.050,.022),GR,.004,2,rot=(0,s*.9,0)); [p.box((s*.0545,.014+.012*k,.0475),(.004,.006,.012),BK,0,rot=(0,s*.9,0)) for k in range(4)]
    p.box((0,.072,.072),(.044,.022,.020),YE,.004,2); [p.cyl((-.012+.012*k,.072,.083),.0038,.004,[OR,'PLAIN_2f7f78_.5_0',ST][k],12) for k in range(3)]
    p.build(34)
    for i in range(6): c=Part(f'cell{i}','H_unit' if False else None,origin=(K0,-.066+.019*i,.0890)); c.box((0,0,0),(.026,.013,.0035),'EMIT_7fd0e8_3',.001,1); c.build(40)
# ---------------------------------------------------------------- the puck that knocks
def lure():
    p=Part('A_lure',origin=(NX[0]+1,0,0)); NX[0]+=2; K0=NX[0]-1
    p.lathe([(0,.012),(.070,.012),(.082,.020),(.085,.034),(.078,.050),(.050,.062),(.030,.066),(0,.067)],GR,40); p.torus((0,0,.034),.0855,.006,YE,40,8); p.torus((0,0,.064),.030,.004,'EMIT_ffb060_4',28,8); p.cyl((0,0,.068),.020,.006,BK,24); [p.box((.063*cos(a),.063*sin(a),.057),(.018,.006,.004),BK,.001,1,rot=(0,-.42 if False else 0,a)) for a in [2*pi*i/12 for i in range(12)]]
    for i in range(3):
        a=2*pi*i/3+.5; q=(cos(a),sin(a)); p.tube([(q[0]*.078,q[1]*.078,.034),(q[0]*.105,q[1]*.105,.022),(q[0]*.118,q[1]*.118,.002)],.006,ST,10,smoothn=2); p.lathe([(0,0),(.013,0),(.013,.004),(.006,.008),(0,.008)],RU,16,c=(q[0]*.118,q[1]*.118,-.002)); p.cyl((q[0]*.080,q[1]*.080,.034),.010,.014,BR,14)
    p.tube([(-.026,.0,.066),(-.026,0,.088),(.026,0,.088),(.026,0,.066)],.0042,BK,8,smoothn=2); p.build(34)
    l=Part('lure_leg',None,origin=(K0,0,0)); l.lathe([(0,-.002),(.010,.0),(.013,.006),(.013,.012),(.007,.016),(.007,.05),(0,.05)],ST,18); l.build(34)
# ---------------------------------------------------------------- the ear in the ground: a stake that listens for steps
def ear():
    p=P_('hear',2.); tri(p,.62,.30,sp=True); p.lathe([(0,-.20),(.010,-.16),(.018,.0),(.018,.60),(0,.60)],ST,14); vis(p,(0,-.02,.80),.30,.24,'SCR_hear',WP,.10); p.lathe([(0,0),(.09,0),(.10,.02),(.10,.05),(.06,.075),(0,.08)],GR,28,c=(0,0,.0)); [p.torus((0,0,.018+.012*k),.101,.0028,BR,32,6) for k in range(3)]; cable(p,[(.03,.03,.72),(.08,.06,.45),(.05,.04,.2),(.02,.02,.07)],.007); p.lathe([(0,0),(.030,0),(.036,.02),(.030,.05),(0,.06)],'EMIT_ffb060_4',18,c=(.0,-.02,.925)); p.colbox((0,0,.45),(.34,.30,.9)); p.build(34)
# ---------------------------------------------------------------- the basin in the Side Chapel: somebody cut it out of the floor, and the roof has dripped into it ever since
def basin():
    p=P_('hbasin',5.); r=random.Random(7); ST_='concrete#8f7268'; ph=[r.uniform(0,6.3) for _ in range(9)]
    def wob(a,z): return .045*sin(a*3+ph[0]+z*2)+.030*sin(a*5+ph[1])+.018*sin(a*11+ph[2]+z*7)+.010*sin(a*23+ph[3]+z*13)
    prof=[(1.74,-.25),(1.70,.02),(1.62,.16),(1.565,.30),(1.555,.42),(1.575,.50),(1.56,.555),(1.50,.585),(1.40,.585),(1.335,.555),(1.31,.48),(1.27,.36),(1.12,.16),(.80,.03),(.35,-.03),(0,-.04)]
    def f(u,v):
        t=v*(len(prof)-1); i=min(len(prof)-2,int(t)); k=t-i; R=prof[i][0]+(prof[i+1][0]-prof[i][0])*k; z=prof[i][1]+(prof[i+1][1]-prof[i][1])*k; a=2*pi*u; q=wob(a,z)*(1 if R>1.3 else R/1.3); ch=.010*abs(sin(a*37+z*9)) if .05<z<.5 and R>1.5 else 0; return ((R+q-ch)*cos(a),(R+q-ch)*sin(a),z+(.012*sin(a*7+ph[4])+.008*sin(a*17+ph[5]) if z>.5 else 0))
    p.grid(f,120,46,ST_,closed_u=False,flip=True,tile=1.3)
    for k in range(4): # four short and one long, cut into the side, all the way round
        for g in range(5):
            a=2*pi*(k+.1*g-.2)/4+.4; h=.10 if g<4 else .24; R=1.572+wob(a,.3); p.box((R*cos(a),R*sin(a),.31),(.03,.028,h),'PLAIN_2a211e_.8_0',.004,1,rot=(0,.05,a))
    for i in range(26): # stones that lean on it
        a=r.uniform(0,6.28); R=r.uniform(1.75,2.05); q=r.uniform(.07,.17); m=[r.uniform(.6,1.) for _ in range(3)]; b=r.uniform(0,6)
        p.lathe([(0,-q*.7),(q*.55,-q*.62),(q*.92,-q*.2),(q*.95,q*.15),(q*.6,q*.55),(0,q*.66)],ST_,9,c=(R*cos(a),R*sin(a),q*.35),rot=(b*.3,b*.2,b))
    [p.colbox((1.55*cos(a),1.55*sin(a),.28),(.36,.62,.62),rot=(0,0,a)) for a in [2*pi*i/16 for i in range(16)]]; p.build(50)
ALL=dict(hab=hab,unit=unit,lure=lure,ear=ear,basin=basin)
only=[a for a in sys.argv[1:] if a in ALL]
for k,f in ALL.items():
    if not only or k in only: f()
def solids():
    D={}
    for o,t,d in K_.ALLCOLS: D.setdefault(o.name,(o,[]))[1].append((t,d))
    for n,(o,L) in D.items():
        bm=bmesh.new(); [bmesh.ops.create_cube(bm,size=1,matrix=t@M.Diagonal((*d,1))) for t,d in L]; me=bpy.data.meshes.new('SOL_'+n[2:]); me.materials.append(mat('darkmetal')); bm.to_mesh(me); bm.free(); q=bpy.data.objects.new('SOL_'+n[2:],me); bpy.context.scene.collection.objects.link(q); q.location=o.location; q.hide_render=True
    K_.ALLCOLS.clear()
solids(); cx=X0.get('vhab',0); SM=dict(unit=(.30,-.42,.30,0,0,.03,50),lure=(.24,-.34,.24,0,0,.03,50),hear=(-.9,-1.5,1.2,0,0,.5,40),hbasin=(-2.6,-3.4,2.4,0,0,.2,40))
VIEW=dict(front=((-4.6,-8.2,2.6),(0,-.6,1.4),34),back=((5.2,7.6,3.0),(0,.4,1.5),34),room=((-.1,-1.35,1.95),(.05,3.0,1.45),20),desk=((-1.0,2.2,2.0),(1.3,-.2,1.2),20),bunk=((1.1,-.9,2.0),(-1.3,1.6,1.2),20),lock=((0,-4.6,1.7),(0,-1.0,1.5),26))
if arg('shot'):
    os.makedirs(SCR,exist_ok=True); W_=[a for a in sys.argv if a in VIEW] or list(VIEW)
    if any(k in('room','desk','bunk','lock') for k in W_): [light((cx+x,y,2.55),45,(1,.88,.72),.5) for x,y in((-.3,.2),(.3,2.0),(0,-2.4))]
    for k in W_:
        e,t,l=VIEW[k]; i=k in('room','desk','bunk'); render(f'{SCR}/vh_{k}.jpg',(cx+e[0],e[1],e[2]),(cx+t[0],t[1],t[2]),l,samples=20,sun_e=0 if i else 3.,sky=(.5,.3,.27) if not i else (.1,.05,.04))
    if 'small' in sys.argv:
        for n,(a,b,c,d,e,f,l) in SM.items():
            o=next(q for q in bpy.data.objects if q.name in('H_unit','A_lure','V_hear','V_hbasin') and q.name.endswith(n)); x,y,_=o.location; render(f'{SCR}/vh_{n}.jpg',(x+a,y+b,c),(x+d,y+e,f),l,samples=20,sky=(.6,.6,.62))
if not arg('noexp') and not only: bake_ao([o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('SOL')],20,1.6); export('vehab')
