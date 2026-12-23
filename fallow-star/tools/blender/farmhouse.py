from props import *
reset()
TR='paint#3d5a4a'; EXT=Part('EXT'); GL=Part('GLASS_house'); F1,C1,F2,C2=.55,3.30,3.60,6.12
OPS=[] # (axis,pos,thickness,center,width,z0,z1,kind,name)
def op(ax,pos,th,c,w,z0,z1,kind,name=''): OPS.append((ax,pos,th,c,w,z0,z1,kind,name))
for c in(-4.6,-2.7,2.9,4.6): op('y',-4.39,.22,c,.95,1.3,2.95,'win')
for c in(-2.9,3.2): op('x',-5.89,.22,c,.95,1.3,2.95,'win')
for c in(-3.6,2.6,4.6): op('y',4.39,.22,c,.95,1.3,2.95,'win')
op('x',5.89,.22,-3.0,.95,1.3,2.95,'win'); op('y',-1.39,.22,7.8,1.3,1.45,2.85,'win'); op('y',4.39,.22,7.9,1.5,1.65,2.85,'win'); op('x',11.89,.22,2.9,.8,1.45,2.85,'win')
for c in(-4.4,-2.6,0,2.6,4.4): op('y',-4.39,.22,c,.88,4.3,5.75,'win')
for c in(-3.6,0,3.6): op('y',4.39,.22,c,.88,4.3,5.75,'win')
for c in(-2.2,2.2): op('x',-5.89,.22,c,.88,4.3,5.75,'win'); op('x',5.89,.22,c,.88,4.3,5.75,'win')
D=2.08
op('y',-4.39,.22,0,1.0,F1,F1+D+.05,'door','front'); op('x',11.89,.22,.2,.9,F1,F1+D,'door','back')
op('x',-1.2,.14,-1.9,1.9,F1,F1+2.25,'arch'); op('x',1.2,.14,-3.5,.85,F1,F1+D,'door','office'); op('x',1.2,.14,3.1,.9,F1,F1+D,'door','dining'); op('x',6.0,.32,1.6,1.1,F1,F1+2.2,'arch'); op('x',9.52,.14,.2,.85,F1,F1+D,'door','mud')
for x,c,n in((-1.2,-2.2,'bedA'),(-1.2,2.4,'bedB'),(1.2,-3.5,'bedC'),(1.2,3.0,'bath')): op('x',x,.14,c,.85,F2,F2+D,'door',n)
def ops(ax,pos,tol=.2): return [(o[3],o[4],o[5],o[6]) for o in OPS if o[0]==ax and abs(o[1]-pos)<tol]
# ---- exterior skin + collisions
S='siding'
wallrect(EXT,'y',-4.5,-6,6,.45,6.3,ops('y',-4.39),S); wallrect(EXT,'y',4.5,-6,6,.45,6.3,[o for o in ops('y',4.39) if o[0]<6],S); wallrect(EXT,'x',-6,-4.5,4.5,.45,6.3,ops('x',-5.89),S); wallrect(EXT,'x',6,-4.5,-1.5,.45,6.3,ops('x',5.89),S); wallrect(EXT,'x',6,-1.5,4.5,3.5,6.3,ops('x',5.89),S)
wallrect(EXT,'y',-1.5,6,12,.45,3.5,ops('y',-1.39),S); wallrect(EXT,'y',4.5,6,12,.45,3.5,[o for o in ops('y',4.39) if o[0]>6],S); wallrect(EXT,'x',12,-1.5,4.5,.45,3.5,ops('x',11.89),S)
CW=[('y',-4.39,-6,6,F1,6.3,.22),('y',4.39,-6,12,F1,6.3,.22),('x',-5.89,-4.5,4.5,F1,6.3,.22),('x',5.93,-4.5,4.5,F1,6.3,.28),('y',-1.39,6,12,F1,3.5,.22),('x',11.89,-1.5,4.5,F1,3.5,.22),('x',-1.2,-4.4,4.4,F1,C2,.14),('x',1.2,-4.4,4.4,F1,C2,.14),('x',9.52,-1.4,4.4,F1,C1,.14),('y',-.3,1.2,5.9,F1,C1,.14),('y',0,-5.9,-1.2,F2,C2,.14),('y',0,1.2,5.9,F2,C2,.14)]
for ax,pos,a,b,z0,z1,th in CW:
    o=[q for q in OPS if q[0]==ax and abs(q[1]-pos)<.2]; wallrect(EXT,ax,pos,a,b,z0,z1,[(q[3],q[4],q[5],q[6]) for q in o if q[7]!='win'],None,col=th)
# foundation: field stone; corner boards; belt
for (x,y,w,d) in((0,0,12.1,9.1),(9.05,1.5,6.0,6.1)): EXT.box((x,y,.2),(w,d,.52),'rock',.02,1,tile=2.6)
for x,y in((-6,-4.5),(6,-4.5),(-6,4.5),(6,4.5)): EXT.box((x,y,3.4),(.16,.16,5.9),TR,.01)
for x,y in((12,-1.5),(12,4.5)): EXT.box((x,y,1.95),(.16,.16,3.0),TR,.01)
EXT.box((0,-4.53,6.22),(12.2,.05,.2),TR); EXT.box((0,4.53,6.22),(12.2,.05,.2),TR); EXT.box((9,-1.53,3.4),(6,.05,.16),TR); EXT.box((9,4.53,3.4),(6.1,.05,.16),TR)
# gables
for x in(-6,6): EXT.poly([(-4.5,6.3),(4.5,6.3),(0,9.35)],S,.02,'x')
def gable(p,x): 
    with p.at(x,0,0): p.poly([(-4.5,6.3),(4.5,6.3),(0,9.35)],S,.03,'x')
gable(EXT,-6.01); gable(EXT,5.99)
with EXT.at(11.99,1.5,0): EXT.poly([(-3,3.45),(3,3.45),(0,5.1)],S,.03,'x')
for x,sg in((-6.03,-1),(6.03,1)): EXT.cyl((x,0,7.7),.32,.05,TR,20,'x'); EXT.cyl((x+sg*.03,0,7.7),.25,.03,'darkmetal',20,'x'); [EXT.box((x+sg*.05,0,7.52+.09*i),(.02,.46,.02),TR,rot=(0,.5*sg,0)) for i in range(5)]
# roofs: standing-seam tin with seams
RF='corrugated'
def slope(p,x0,x1,ya,za,yb,zb,m=RF,seam=True,th=.05):
    L=math.hypot(yb-ya,zb-za); a=math.atan2(zb-za,yb-ya); c=((x0+x1)/2,(ya+yb)/2,(za+zb)/2)
    def f(u,v):
        x=x0+(x1-x0)*u; return(x,ya+(yb-ya)*v,za+(zb-za)*v)
    p.grid(f,max(2,int((x1-x0)/1.2)),max(2,int(L/1.2)),m,smooth=False,flip=yb<ya); p.box((c[0],c[1]+math.sin(a)*.03*(1 if yb>ya else -1)*0,c[2]-.05),(x1-x0,L,.04),'deck',rot=(a,0,0))
    if seam:
        n=int((x1-x0)/.42)
        for i in range(n+1): p.box((x0+(x1-x0)*i/n,c[1],c[2]+.014),(.025,L,.045),m,rot=(a,0,0))
k=(9.35-6.3)/4.5
slope(EXT,-6.45,6.45,-5.0,6.3-.5*k+.08,0,9.43); slope(EXT,-6.45,6.45,5.0,6.3-.5*k+.08,0,9.43); EXT.box((0,0,9.45),(12.95,.3,.05),'rustmetal',.02,2)
k2=1.65/3
slope(EXT,6.0,12.4,-1.9,3.45-.4*k2+.08,1.5,5.18); slope(EXT,6.0,12.4,4.9,3.45-.4*k2+.08,1.5,5.18); EXT.box((9.2,1.5,5.2),(6.4,.26,.05),'rustmetal',.02,2)
# cross gable over the entrance
def cross():
    for s in(-1,1):
        def f(u,v,s=s): return(s*2.75*(1-v),-5.15+u*5.0,6.18+(8.55-6.18)*v)
        EXT.grid(f,5,3,RF,smooth=False,flip=s>0)
        n=11; L=math.hypot(2.75,2.37); a=math.atan2(2.37,2.75)
        for i in range(n+1): EXT.box((s*1.375,-5.15+5*i/n,7.38),(L,.025,.045),RF,rot=(0,s*a,0))
    with EXT.at(0,-4.52,0): EXT.poly([(-2.45,6.3),(2.45,6.3),(0,8.42)],S,-.02,'y')
    for s in(-1,1): EXT.box((s*1.37,-5.12,7.33),(math.hypot(2.75,2.37)+.05,.05,.2),TR,rot=(0,s*math.atan2(2.37,2.75),0))
    EXT.box((0,-4.56,7.05),(.7,.05,.8),TR,.01); EXT.box((0,-4.585,7.05),(.56,.03,.66),'darkmetal'); [EXT.box((0,-4.6,6.78+.09*i),(.56,.05,.015),TR,rot=(.5,0,0)) for i in range(7)]
cross()
for x in(-6.45,6.45):
    for s in(-1,1): EXT.box((x,s*2.5,7.87),(.05,math.hypot(5,3.39)+.03,.22),TR,rot=(-s*math.atan2(3.39,5),0,0))
for s in(-1,1): EXT.box((12.4,1.5+s*1.7,4.32),(.05,math.hypot(3.4,1.87)+.02,.18),TR,rot=(-s*math.atan2(1.87,3.4),0,0))
# gutters + downpipes
for y,z in((-5.03,5.98),(5.03,5.98)): EXT.lathe([(.07,-6.45),(.07,6.45)],'rustmetal',8,'x',c=(0,y,z),a0=pi/2,a1=3*pi/2,cap=False)
for x,y in((-5.85,-4.62),(5.85,4.62)): EXT.tube([(x,y*1.08,5.95),(x,y,5.6),(x,y,.5),(x,y*1.05,.35)],.045,'rustmetal',8)
# chimney (stone), tapering, west wall
EXT.box((-6.45,.4,1.6),(.95,2.0,3.3),'rock',.05,2,tile=2.2,col=True); EXT.box((-6.35,.4,4.1),(.75,1.5,2.2),'rock',.05,2,tile=2.2,taper=(.95,.75)); EXT.box((-6.32,.4,7.4),(.7,1.05,5.2),'rock',.04,2,tile=2.2); EXT.box((-6.32,.4,10.05),(.86,1.2,.16),'concrete',.03,2); [EXT.cyl((-6.32,.4+y,10.28),.13,.36,'PLAIN_7a4632_.8_0',12,r2=.11) for y in(-.28,.28)]
# porch: wraps south + west
P0=-6.75; W0=-8.05
def pfl(x0,x1,y0,y1): EXT.box(((x0+x1)/2,(y0+y1)/2,.5),(x1-x0,y1-y0,.06),'deck',w=True,col=True); EXT.box(((x0+x1)/2,(y0+y1)/2,.38),(x1-x0-.1,y1-y0-.1,.18),'barnwood#8d8678')
pfl(W0,6.0,P0,-4.5); pfl(W0,-6.0,-4.5,2.6)
for i in range(24): EXT.box((W0+.3+i*.6,P0+.02,.22),(.5,.025,.36),'barnwood#8d8678',.003)
posts=[(x,P0+.12) for x in(-7.93,-5.6,-3.3,-1.05,1.05,3.4,5.88)]+[(-7.93,y) for y in(-4.4,-2.1,.2,2.48)]
for x,y in posts:
    EXT.box((x,y,.62),(.17,.17,.18),TR,.012,2); EXT.lathe([(.06,.7),(.075,.74),(.055,.82),(.066,1.3),(.05,2.3),(.07,2.4),(.05,2.46),(.075,2.52)],'paint#d9d3c3',14,c=(x,y,0)); EXT.box((x,y,2.72),(.15,.15,.42),'paint#d9d3c3',.01,2); EXT.colbox((x,y,1.6),(.16,.16,2.2))
    for s in(-1,1):
        q=(1,0) if y<-5 else (0,1); EXT.tube([(x+q[0]*s*.06,y+q[1]*s*.06,2.42),(x+q[0]*s*.17,y+q[1]*s*.17,2.68),(x+q[0]*s*.42,y+q[1]*s*.42,2.82)],.022,'paint#d9d3c3',6,smoothn=3)
def prail(a,b):
    a,b=V(a),V(b); L=(b-a).length; d=(b-a)/L; ang=math.atan2(d.y,d.x); mid=(a+b)/2
    EXT.box((mid.x,mid.y,1.42),(L,.07,.05),'paint#d9d3c3',.012,2,rot=(0,0,ang)); EXT.box((mid.x,mid.y,.72),(L,.05,.04),'paint#d9d3c3',.008,1,rot=(0,0,ang)); n=int(L/.13); EXT.colbox((mid.x,mid.y,1.0),(L,.06,.95),rot=(0,0,ang))
    for i in range(1,n): q=a.lerp(b,i/n); EXT.box((q.x,q.y,1.07),(.028,.028,.68),'paint#d9d3c3')
fp=[p for p in posts if p[1]<-5]; wp=[posts[0]]+[p for p in posts if p[1]>-5]
for a,b in zip(fp,fp[1:]):
    if not(a[0]<0<b[0]): prail((*a,0),(*b,0))
for a,b in zip(wp,wp[1:]): prail((*a,0),(*b,0))
prail((-7.93,2.48,0),(-6.05,2.48,0)); prail((5.88,P0+.15,0),(5.88,-4.55,0))
slope(EXT,W0-.25,6.25,P0-.3,2.93,-4.5,3.62); EXT.box((-1,P0+.12,2.9),(14.0,.12,.14),TR,.01)
def wslope(u,v): return(W0-.25+(-6-W0+.25)*v,-4.9+u*7.75,2.95+(3.62-2.95)*v)
EXT.grid(wslope,8,2,RF,smooth=False,flip=True); EXT.box((-7.93,-.95,2.9),(.12,7.6,.14),TR,.01); [EXT.box((-7.15,-4.8+.43*i,3.3),(2.4,.025,.045),RF,rot=(0,-math.atan2(.67,2.3),0)) for i in range(18)]
EXT.box((-1,-5.65,2.99),(13.9,2.2,.02),'barnwood#b9b6a4',rot=(math.atan2(.6,2.25),0,0)); EXT.box((-7.05,-.9,3.12),(2.1,7.3,.02),'barnwood#b9b6a4',rot=(0,-math.atan2(.6,2.05),0))
for i in range(3): EXT.box((0,P0-.16-.3*i,.40-.145*i),(1.9,.32,.05),'deck',.01,2)
EXT.colbox((0,P0-.45,.22),(1.9,1.15,.06),rot=(.45,0,0)); [EXT.box((x,P0-.45,.2),(.05,1.05,.3),'deck',rot=(.45,0,0)) for x in(-.95,.95)]
for i in range(3): EXT.box((12.3+.28*i,.2,.42-.15*i),(.32,1.3,.05),'deck',.01,2)
EXT.colbox((12.6,.2,.24),(1.05,1.3,.06),rot=(0,.49,0))
# porch life: rocker, bench, crates, boots, bike-less; lantern
with EXT.at(-3.9,-5.4,.53,rz=.25): 
    chair(EXT,'deck'); [EXT.tube([(x,-.42,.05),(x,-.15,.0),(x,.2,.0),(x,.5,.07)],.018,'deck',8,smoothn=4) for x in(-.19,.19)]
with EXT.at(-5.2,-5.3,.53,rz=-.2): crate(EXT,.5,.45,.42)
with EXT.at(2.9,-4.95,.53): EXT.box((0,0,.44),(1.5,.4,.05),'deck',.008,2,col=True); [EXT.box((x,0,.21),(.05,.36,.42),'deck',.005) for x in(-.65,.65)]
with EXT.at(4.9,-5.0,.53,rz=.4): crate(EXT,.6,.5,.5)
with EXT.at(-7.0,1.5,.53): drum(EXT,'5b6a5a')
with EXT.at(4.9,-5.0,1.04,rz=.2): bag(EXT,.5,.34,.26,'canvas#b7a681')
EXT.box((.75,-4.56,2.35),(.14,.1,.26),'darkmetal',.01,2); EXT.box((.75,-4.62,2.33),(.09,.06,.16),'EMIT_ffcf90_6',.01)
# ---- windows / casings
for ax,pos,th,c,w,z0,z1,kind,name in OPS:
    ext=th>.2 and abs(pos)>1.3 and pos!=6.0; s=1 if pos>0 else -1; h=z1-z0; cz=(z0+z1)/2; X=lambda p,a,n,z:((pos+n,a,z) if ax=='x' else (a,pos+n,z)); Dd=lambda a,n,z:((n,a,z) if ax=='x' else (a,n,z)); im='paint#d8d1bc'; om=TR if ext else im
    P=EXT
    for sd in(-1,1): P.box(X(P,c+sd*(w/2+.012),0,cz),Dd(.03,th+.03,h+.03),im); 
    P.box(X(P,c,0,z1+.012),Dd(w+.05,th+.03,.03),im)
    for nn,mt in((s*(th/2+.022),om),(-s*(th/2+.022),im)):
        for sd in(-1,1): P.box(X(P,c+sd*(w/2+.06),nn,cz+.02),Dd(.11,.03,h+.1),mt,.006,1)
        P.box(X(P,c,nn,z1+.075),Dd(w+.3,.04,.13),mt,.008,1); P.box(X(P,c,nn*1.03,z1+.15),Dd(w+.36,.065,.03),mt,.006,1)
    if kind=='win':
        P.box(X(P,c,s*(th/2+.05),z0-.02),Dd(w+.26,.13,.045),TR,.008,1); P.box(X(P,c,-s*(th/2+.05),z0-.015),Dd(w+.26,.13,.035),im,.008,1); P.box(X(P,c,-s*(th/2+.022),z0-.08),Dd(w+.2,.03,.09),im,.006,1)
        for k,(a,b) in enumerate(((z0,cz+.02),(cz-.02,z1))):
            n=s*(.03 if k else -.01); q=.045
            for sd in(-1,1): P.box(X(P,c+sd*(w/2-q/2),n,(a+b)/2),Dd(q,.035,b-a),im,.004)
            for z in(a+q/2,b-q/2): P.box(X(P,c,n,z),Dd(w,.035,q),im,.004)
            P.box(X(P,c,n,(a+b)/2),Dd(.022,.028,b-a),im)
            GL.box(X(P,c,n,(a+b)/2),Dd(w-.06,.004,b-a-.05),'GLASS_window')
def door(name,ax,pos,c,w,z0,h,hs,sw,ext):
    m=TR if ext else 'paint#cfc6ae'; o=(pos,c+hs*w/2,z0) if ax=='x' else (c+hs*w/2,pos,z0); p=Part('A_door_'+name,origin=o); L=lambda a,n,z:((n,-hs*a,z) if ax=='x' else (-hs*a,n,z)); Dd=lambda a,n,z:((n,a,z) if ax=='x' else (a,n,z)); W=w-.02; H=h-.02
    p.box(L(W/2,0,H/2),Dd(W,.036,H),m,.004)
    for z,hh in((H*.24,H*.34),(H*.72,H*.46)):
        if ext and z>1: p.box(L(W/2,0,z),Dd(W-.26,.044,hh),'GLASS_window'); [p.box(L(W/2+q,0,z),Dd(.025,.05,hh),m) for q in(-.12,.12)]; [p.box(L(W/2,0,z+q),Dd(W-.26,.05,.025),m) for q in(-.2,.2)]; continue
        for q in(-1,1):
            for n in(-1,1): p.box(L(W/2+q*W*.21,n*.02,z),Dd(W*.32,.012,hh),m,.006,1); p.box(L(W/2+q*W*.21,n*.026,z),Dd(W*.22,.01,hh-.1),m,.005,1)
    for n in(-1,1): p.lathe([(.024,0),(.024,.006),(.009,.012),(.009,.035),(.026,.05),(.024,.068),(0,.074)],'PLAIN_a88a4e_.35_1',14,ax if n>0 else ax,c=L(W-.07,n*.018,H*.46),rot=None if n>0 else ((0,0,pi)))
    for z in(.2,H-.2): p.cyl(L(.0,.02,z),.012,.1,'darkmetal',8)
    b=p.build(); b['door']=sw; b['w']=w; b['h']=h; b['ax']=ax; b['hs']=hs; b['ext']=1 if ext else 0; return b
door('front','y',-4.39,0,1.0,F1,D+.05,-1,1.7,True); door('back','x',11.89,.2,.9,F1,D,1,-1.6,True)
door('office','x',1.2,-3.5,.85,F1,D,-1,-1.6,False); door('dining','x',1.2,3.1,.9,F1,D,1,1.6,False); door('mud','x',9.52,.2,.85,F1,D,-1,-1.6,False)
door('bedA','x',-1.2,-2.2,.85,F2,D,-1,1.6,False); door('bedB','x',-1.2,2.4,.85,F2,D,1,-1.6,False); door('bedC','x',1.2,-3.5,.85,F2,D,-1,-1.6,False); door('bath','x',1.2,3.0,.85,F2,D,1,1.6,False)
# ---- rooms
RO=[]; PR=[]; STW=(.08,1.13,-2.6,1.72)
def room(name,x0,x1,y0,y1,z0,z1,wall,floor='planks',wains=None,hole=None,holec=None,base=True):
    p=Part('R_'+name)
    def slab(z,m,h,up,col):
        rs=[(x0,x1,y0,y1)]
        if h: a,b,c,d=h; rs=[(x0,a,y0,y1),(b,x1,y0,y1),(a,b,y0,c),(a,b,d,y1)]
        for a,b,c,d in rs:
            if b-a>.01 and d-c>.01: p.box(((a+b)/2,(c+d)/2,z),(b-a,d-c,.03),m,w=True); col and p.colbox(((a+b)/2,(c+d)/2,z-.05),(b-a+.15,d-c+.15,.13))
    slab(z0-.015,floor,hole,True,True); slab(z1+.015,'plaster',holec,False,False)
    for ax,pos,a,b in(('x',x0-.01,y0,y1),('x',x1+.01,y0,y1),('y',y0-.01,x0,x1),('y',y1+.01,x0,x1)):
        o=ops(ax,pos,.2)
        if wains: wallrect(p,ax,pos,a,b,z0,z0+.95,o,wains); wallrect(p,ax,pos,a,b,z0+.95,z1,o,wall); sg=1 if pos in(x0-.01,y0-.01) else -1; wallrect(p,ax,pos+sg*.018,a,b,z0+.93,z0+.98,o,'paint#cfc6ae',.03)
        else: wallrect(p,ax,pos,a,b,z0,z1,o,wall)
        sg=1 if pos in(x0-.01,y0-.01) else -1
        wallrect(p,ax,pos+sg*.018,a,b,z0,z0+.14,o,'paint#d8d1bc',.022); wallrect(p,ax,pos+sg*.022,a,b,z1-.07,z1,[],'paint#d8d1bc',.03)
    RO.append(p); f=Part('F_'+name); PR.append(f); return p,f
def lamp(f,x,y,z,e=55,z2=.75,c='paint#3c4a3e'):
    with f.at(x,y,z): pendant(f,z2,c)
    light((x,y,z-z2-.12),e,(1,.78,.5),.12,'POINT')
SW=[]
def sw(name,x,y,z,ax):
    p=Part('S_light_'+name,origin=(x,y,z)); d=(.012,.075,.115) if ax=='x' else (.075,.012,.115); p.box((0,0,0),d,'PLAIN_e3dcc6_.4_0',.003,2); p.box((0,0,.01),tuple(v*1.8 if v<.02 else v*.25 for v in d),'PLAIN_cfc6ae_.4_0',.003,2); SW.append(p.build())
r,f=room('living',-5.78,-1.27,-4.28,4.28,F1,C1,'wallpaper','planks')
r.box((-5.55,.4,F1+1.375),(.46,1.9,2.75),'rock',.03,2,tile=1.8,col=True); r.box((-5.33,.4,F1+.42),(.1,.95,.8),'PLAIN_0b0a09_.9_0'); r.box((-5.25,.4,F1+.04),(.6,1.9,.08),'rock',.02,2,tile=1.5); f.box((-5.24,.4,F1+1.28),(.3,2.05,.1),'wood',.02,2)
for i in range(4): f.cyl((-5.22+.03*i,.2+.13*i,F1+.16+.05*(i%2)),.05,.6,'bark',10,'y',rot=(0,0,.2-.13*i))
f.box((-5.2,.4,F1+.12),(.3,.6,.03),'darkmetal'); f.box((-5.24,.25,F1+.2),(.1,.3,.05),'EMIT_ff6a20_3',.02)
with f.at(-3.2,1.2,F1): sofa(f,2.1)
with f.at(-3.2,-.5,F1,rz=pi): sofa(f,.95,'ribfab#4f5b46')
with f.at(-4.9,-1.7,F1,rz=2.2): sofa(f,.95,'ribfab#4f5b46')
with f.at(-3.6,.2,F1): table(f,1.1,.6,.42); 
with f.at(-3.7,.2,F1+.42): papers(f,3)
with f.at(-3.3,.25,F1+.42): mug(f,'6f7f86')
def rug(p,x,y,z,w,d,c): 
    p.box((x,y,z+.008),(w,d,.012),f'cloth#{c}',.004); p.box((x,y,z+.016),(w-.24,d-.24,.004),'cloth#c9b48a'); p.box((x,y,z+.019),(w-.36,d-.36,.004),f'cloth#{c}')
rug(f,-3.4,.2,F1,2.8,2.2,'6b2f2a')
for i,y in enumerate((-3.0,-1.95)):
    pass
with f.at(-1.45,3.0,F1,rz=-pi/2): shelf(f,1.3,2.2,.3,6,'books',seed=11)
with f.at(-1.45,1.6,F1,rz=-pi/2): shelf(f,1.3,2.2,.3,6,'books',seed=12)
with f.at(-4.9,4.0,F1): f.box((0,-.05,.45),(1.2,.45,.9),'wood',.012,2,col=True); [f.box((x,-.285,.45),(.52,.02,.74),'wood',.01,2) for x in(-.28,.28)]
with f.at(-4.9,3.95,F1+.9): f.box((0,0,.17),(.52,.24,.34),'wood',.05,4); f.box((-.1,-.125,.2),(.24,.01,.2),'cloth#a89468',.004); [f.cyl((.15,-.13,.12+.13*i),.028,.02,'PLAIN_2a2622_.4_0',14,'y') for i in(0,1)]
with f.at(-1.75,-3.7,F1): lampshade(f)
with f.at(-5.3,-3.75,F1): plant(f,.0,0); f.lathe([(.13,0),(.17,.28),(.18,.3),(.15,.3),(.14,.25),(0,.25)],'PLAIN_8a5238_.8_0',18)
with f.at(-5.3,-3.75,F1+.25): plant(f,.8,18,2)
for i,(y,w,h) in enumerate(((2.6,.5,.65),(-1.6,.42,.42))): f.box((-5.76,y+.0,F1+1.75),(.03,w,h),'wood',.008,2); f.box((-5.742,y,F1+1.75),(.006,w-.1,h-.1),'cloth#8f9a86')
lamp(f,-3.4,.2,C1,70,.65); light((-1.75,-3.7,F1+1.35),18,(1,.72,.42),.1,'POINT'); sw('living',-1.285,-.75,F1+1.2,'x')
r,f=room('office',1.27,5.78,-4.28,-.37,F1,C1,'plaster','planks','barnwood#7f8f7e')
with f.at(3.7,-3.2,F1,rz=pi): desk(f,1.7,.8,'wood'); 
with f.at(3.7,-2.35,F1,rz=0): officechair(f,'ribfab#6e4a3a')
with f.at(4.2,-3.35,F1+.752,rz=pi+.3): crt(f,'SCR_farm',.4)
with f.at(4.15,-2.98,F1+.752,rz=pi): keyboard(f)
with f.at(3.3,-3.1,F1+.754): papers(f,8)
with f.at(3.0,-3.35,F1+.752): mug(f)
with f.at(5.6,-1.4,F1,rz=-pi/2): shelf(f,1.6,2.1,.32,5,'books',seed=21)
with f.at(2.4,-.62,F1): shelf(f,1.4,2.1,.32,5,'boxes',seed=22)
with f.at(4.3,-.62,F1): [f.box((x,0,.66),(.46,.5,1.32),'paint#6b7466',.01,2,col=True) for x in(-.24,.24)]; [f.box((x,-.26,.2+.33*i),(.42,.02,.3),'paint#6b7466',.008,2) for x in(-.24,.24) for i in range(4)]; [f.box((x,-.28,.26+.33*i),(.1,.02,.02),'steel') for x in(-.24,.24) for i in range(4)]
f.box((1.295,-1.9,F1+1.6),(.02,1.2,.9),'wood',.006); f.box((1.31,-1.9,F1+1.6),(.006,1.1,.8),'cloth#b9b08a'); lamp(f,3.6,-2.4,C1,55,.6); sw('office',1.285,-2.85,F1+1.2,'x')
r,f=room('dining',1.27,5.78,-.23,4.28,F1,C1,'wallpaper','planks','paint#b9b59c')
with f.at(3.5,1.9,F1,rz=pi/2): table(f,2.1,1.0)
for i,(x,y,a) in enumerate(((2.7,1.35,pi/2),(2.7,2.4,pi/2),(4.3,1.35,-pi/2),(4.3,2.45,-pi/2+.2),(3.5,.55,pi),(3.5,3.3,0))):
    with f.at(x,y,F1,rz=a): chair(f)
f.lathe([(.05,0),(.16,.05),(.19,.09),(.17,.09),(.05,.03),(0,.03)],'PLAIN_d7d2c4_.3_0',20,c=(3.5,1.9,F1+.76))
for i in range(5): f.lathe([(0,-.035),(.03,-.02),(.036,0),(.03,.022),(.0,.03)],'PLAIN_9c3a22_.35_0' if i%2 else 'PLAIN_b98a3a_.4_0',10,c=(3.5+.07*math.cos(i*1.3),1.9+.07*math.sin(i*1.3),F1+.86))
rug(f,3.5,1.9,F1,2.6,3.2,'3e4f59')
with f.at(3.6,4.0,F1): f.box((0,0,.45),(1.6,.45,.9),'wood',.012,2,col=True); [f.box((x,-.235,.45),(.36,.02,.74),'wood',.01,2) for x in(-.57,-.19,.19,.57)]; [f.lathe([(.05,0),(.1,.04),(.08,.16),(.04,.24),(.05,.26)],f'PLAIN_{c}_.25_0',16,c=(x,0,.9)) for x,c in((-.5,'5b7a86'),(.45,'a88a5a'))]
lamp(f,3.5,1.9,C1,60,.7,'paint#7a2c22'); sw('dining',1.285,2.45,F1+1.2,'x')
r,f=room('hall',-1.13,1.13,-4.28,4.28,F1,C1,'wallpaper','planks','paint#b9b59c',None,STW)
with f.at(.62,STW[2],F1): stairs(f,3.05,4.3,.98,15,'wood','paint#d8d1bc',rail=False,solid=False); 
for i in range(15): f.box((.62,STW[2]+4.3*i/15+.01,F1+3.05*(i+.5)/15),(.98,.02,3.05/15),'paint#d8d1bc'); [f.box((.12,STW[2]+4.3*(i+q)/15,F1+3.05*(i+1)/15+.42),(.026,.026,.86),'paint#d8d1bc') for q in(.3,.75)]
for a in(F1+.92,): f.tube([(.12,STW[2]-.05,a+.05),(.12,STW[2]+4.25,a+3.05)],.03,'wood',10)
f.lathe([(.05,0),(.05,.12),(.036,.2),(.05,.9),(.036,.95),(.06,1.05),(0,1.12)],'wood',14,c=(.12,STW[2]-.08,F1)); f.colbox((.12,-.45,F1+2.0),(.04,4.3,1.0),rot=(math.atan2(3.05,4.3),0,0)); f.poly([(STW[2],F1),(STW[3],F1),(STW[3],C1-.02)],'paint#b9b59c',.015,'x') if 0 else None
with f.at(.10,0,0): f.poly([(STW[2]+.1,F1),(STW[3],F1),(STW[3],F1+2.95)],'barnwood#8f9a86',.02,'x')
f.colbox((.62,1.3,F1+1.1),(1.0,.9,2.2)); rug(f,-.5,-2.4,F1,1.0,2.6,'6b2f2a')
for i in range(4): f.box((-1.1,1.0+.25*i,F1+1.75),(.05,.03,.03),'PLAIN_a88a4e_.35_1',.005)
f.box((-1.115,1.4,F1+1.75),(.02,1.1,.1),'wood',.005)
f.box((-1.06,1.25,F1+1.45),(.1,.36,.62),'canvas#8a7a55',.05,3); f.box((-1.06,1.75,F1+1.4),(.12,.4,.75),'canvas#4f5b46',.05,3)
lamp(f,-.5,-.6,C1,45,.5); sw('hall',-1.115,-3.4,F1+1.2,'x')
r,f=room('kitchen',6.17,9.45,-1.28,4.28,F1,C1,'plaster','planks','paint#a9b3a0')
with f.at(7.9,3.96,F1): counter(f,3.2,True,False)
f.box((6.45,4.1,F1+1.75),(.5,.32,.7),'paint#7f8f7e',.008,2); f.box((9.2,4.1,F1+1.75),(.45,.32,.7),'paint#7f8f7e',.008,2)
with f.at(9.1,2.55,F1,rz=-pi/2): stove(f)
with f.at(9.07,1.35,F1,rz=-pi/2): fridge(f)
with f.at(6.5,-.6,F1,rz=pi/2): counter(f,1.2,False,True)
with f.at(7.8,.6,F1,rz=.0): table(f,1.2,.8)
for x,y,a in((7.8,1.2,0),(7.8,.0,pi),(7.0,.6,pi/2)):
    with f.at(x,y,F1,rz=a): chair(f)
for i in range(5): 
    with f.at(6.7+.32*i if i<2 else 8.3+.2*i-.4,4.1,F1+.91): f.lathe([(.05,0),(.055,.01),(.055,.15),(.04,.17),(.042,.2),(0,.2)],f"PLAIN_{['8a4a2a','c9b98a','5a6b3a','d6cfb8','7d2f22'][i]}_.35_0",14)
with f.at(7.7,.6,F1+.76): mug(f,'8a4a2a')
with f.at(8.0,.7,F1+.76): papers(f,5)
lamp(f,7.8,.9,C1,60,.65,'paint#d9d2bd'); sw('kitchen',6.185,.75,F1+1.2,'x')
r,f=room('mud',9.6,11.78,-1.28,4.28,F1,C1,'plaster','confloor')
with f.at(10.7,4.05,F1): shelf(f,1.9,2.2,.4,5,'jars',seed=31)
with f.at(9.85,3.0,F1,rz=pi/2): shelf(f,1.6,2.2,.4,5,'boxes',seed=32)
with f.at(11.4,1.9,F1): crate(f,.6,.6,.5)
with f.at(9.95,-1.0,F1): [f.box((x,0,.13),(.1,.27,.05),'rubber',.02,3) for x in(-.08,.08)]; [f.lathe([(.055,.02),(.06,.3),(.05,.3)],'rubber',12,c=(x,.06,.0),cap=False) for x in(-.08,.08)]
with f.at(11.3,-.9,F1): bag(f,.55,.4,.7,'canvas#c4b48f')
lamp(f,10.7,1.2,C1,40,.4); sw('mud',9.615,.85,F1+1.2,'x')
r,f=room('hall2',-1.13,1.13,-4.28,4.28,F2,C2,'wallpaper','planks',None,STW)
def rl(a,b):
    a,b=V(a),V(b); L=(b-a).length; n=int(L/.14); f.tube([a+V((0,0,.9)),b+V((0,0,.9))],.03,'wood',10); f.colbox((a+b)/2+V((0,0,.45)),(max(.05,abs(a.x-b.x)),max(.05,abs(a.y-b.y)),.95))
    for i in range(n+1): q=a.lerp(b,i/n); f.box((q.x,q.y,F2+.45),(.026,.026,.88),'paint#d8d1bc')
rl((.06,STW[2],F2),(.06,STW[3],F2)); rl((.06,STW[2],F2),(1.13,STW[2],F2)); rug(f,-.55,.2,F2,.8,4.2,'3e4f59')
with f.at(.6,3.95,F2): f.box((0,0,.4),(.8,.4,.8),'wood',.012,2,col=True)
with f.at(.6,3.95,F2+.8): plant(f,.5,14,7); f.lathe([(.07,0),(.09,.14),(0,.13)],'PLAIN_8a5238_.8_0',14)
lamp(f,-.5,.2,C2,40,.4); sw('hall2',-1.115,-1.4,F2+1.2,'x')
def bedroom(n,x0,x1,y0,y1,bx,by,ba,q,wall,seed,w=1.4):
    r,f=room(n,x0,x1,y0,y1,F2,C2,wall,'planks'); 
    with f.at(bx,by,F2,rz=ba): bed(f,w,2.05,q)
    return f
f=bedroom('bedA',-5.78,-1.27,-4.28,-.07,-4.55,-1.95,pi/2,'canvas#6f7d86','wallpaper',1)
for y in(-3.15,-.75):
    with f.at(-5.45,y,F2): f.box((0,0,.28),(.45,.42,.56),'wood',.012,2,col=True)
with f.at(-5.45,-.75,F2+.56): f.lathe([(.06,0),(.09,.08),(.03,.2),(.02,.26)],'PLAIN_5b7a86_.25_0',16); f.lathe([(.14,.24),(.08,.44)],'cloth#d8c79a',16,cap=False)
with f.at(-2.2,-.4,F2): f.box((0,0,1.0),(1.3,.55,2.0),'wood',.02,2,col=True); [f.box((x,-.285,1.02),(.6,.02,1.8),'wood',.012,2) for x in(-.31,.31)]; [f.cyl((x,-.31,1.0),.014,.03,'PLAIN_a88a4e_.35_1',10,'y') for x in(-.06,.06)]
rug(f,-3.2,-2.4,F2,1.6,2.4,'6e6a4a'); lamp(f,-3.4,-2.2,C2,42,.4); sw('bedA',-1.285,-1.55,F2+1.2,'x')
f=bedroom('bedB',-5.78,-1.27,.07,4.28,-4.9,3.1,0,'canvas#a05a3c','plaster',2,1.0)
with f.at(-2.9,3.95,F2): desk(f,1.3,.6,'wood')
with f.at(-2.9,3.35,F2,rz=pi+.2): chair(f)
with f.at(-2.6,4.0,F2+.752): f.cyl((0,0,.1),.05,.2,'darkmetal',14); f.tube([(0,0,.18),(-.02,-.05,.3),(-.05,-.22,.4)],.03,'PLAIN_cfcbbd_.4_0',12) # brass telescope stub
with f.at(-3.5,.3,F2,rz=pi): shelf(f,1.4,1.5,.28,4,'books',seed=41)
f.lathe([(.05,0),(.055,.9),(.075,1.0)],'PLAIN_ded8c8_.35_0',18,c=(-1.95,1.0,F2+1.05),rot=(.75,0,.6)); [f.tube([(-1.95,1.0,F2+1.1),(-1.95+.35*math.cos(a),1.0+.35*math.sin(a),F2)],.014,'wood',8) for a in(0,2.1,4.2)]
rug(f,-3.2,1.9,F2,1.8,1.4,'2f4552'); lamp(f,-3.4,2.0,C2,42,.4); sw('bedB',-1.285,1.75,F2+1.2,'x')
f=bedroom('bedC',1.27,5.78,-4.28,-.07,4.55,-1.95,-pi/2,'canvas#5f7460','wallpaper',3,1.2)
with f.at(1.55,-1.4,F2,rz=pi/2): f.box((0,0,.45),(1.2,.45,.9),'wood',.012,2,col=True); [f.box((0,-.235,.17+.27*i),(1.12,.02,.24),'wood',.01,2) for i in range(3)]
with f.at(5.45,-3.6,F2,rz=0): f.box((0,0,.28),(.45,.42,.56),'wood',.012,2,col=True)
rug(f,3.0,-2.6,F2,1.5,1.9,'7a5a34'); lamp(f,3.3,-2.2,C2,42,.4); sw('bedC',1.285,-2.85,F2+1.2,'x')
r,f=room('bath',1.27,5.78,.07,4.28,F2,C2,'plaster','walltile','walltile')
def tub(u,v):
    a=u*2*pi; e=.7; cx=math.copysign(abs(math.cos(a))**e,math.cos(a)); sx=math.copysign(abs(math.sin(a))**e,math.sin(a)); 
    P=[(.25,.18),(.62,.2),(.74,.45),(.8,.62),(.86,.63),(.86,.6),(.8,.45),(.7,.14),(.3,.1)]; i=min(int(v*8),7); t=v*8-i; r=P[i][0]*(1-t)+P[i+1][0]*t; z=P[i][1]*(1-t)+P[i+1][1]*t; return(cx*r*.95,sx*r*.46,z)
with f.at(4.8,3.2,F2,rz=0): f.grid(tub,36,16,'PLAIN_e6e3d8_.15_0',closed_u=True,flip=True); f.colbox((0,0,.32),(1.65,.8,.64)); [f.lathe([(.03,0),(.05,.05),(.03,.14),(.05,.2)],'PLAIN_a88a4e_.35_1',10,c=(x,y,0)) for x in(-.45,.45) for y in(-.2,.2)]
with f.at(2.6,4.0,F2): f.lathe([(.1,0),(.07,.1),(.06,.6),(.1,.72)],'PLAIN_e6e3d8_.15_0',18); f.box((0,-.04,.79),(.6,.46,.14),'PLAIN_e6e3d8_.15_0',.05,4,col=True); f.lathe([(.18,0),(.1,-.07),(0,-.08)],'PLAIN_cfcbbd_.2_0',18,c=(0,-.05,.862)); f.tube([(0,.14,.86),(0,.14,1.0),(0,.02,1.02),(0,-.02,.98)],.012,'steel',8,smoothn=4); f.box((0,.24,1.55),(.6,.03,.8),'wood',.01,2); f.box((0,.222,1.55),(.5,.004,.7),'PLAIN_b9c4c8_.03_1')
with f.at(5.4,.8,F2,rz=-pi/2): f.lathe([(.12,0),(.1,.2),(.2,.36),(.21,.4),(.15,.4),(.1,.25)],'PLAIN_e6e3d8_.15_0',20); f.box((0,.0,.415),(.38,.42,.03),'wood',.014,3); f.box((0,.27,.62),(.46,.2,.38),'PLAIN_e6e3d8_.15_0',.03,3,col=True)
lamp(f,3.4,2.1,C2,42,.35,'paint#d9d2bd'); sw('bath',1.285,2.35,F2+1.2,'x')
# floor structure between storeys at edges, stair opening trim
for y in(STW[2],STW[3]): EXT.box((.6,y,3.45),(1.05,.03,.32),'paint#d8d1bc')
EXT.box((.08,-.44,3.45),(.03,4.32,.32),'paint#d8d1bc')
arch=[EXT.build()]+[p.build() for p in RO]; props=[p.build() for p in PR]; g=GL.build(); build_cols()
for n,(x,y,z) in dict(spawn=(0,-9,0),porch=(0,-5.6,.55),bed=(-4.55,-1.95,F2),kitchen=(7.8,-.3,F1),office=(3.7,-2.0,F1),yard=(3,-12,0)).items(): empty('P_'+n,(x,y,z))
g.hide_render=True
if arg('bake'):
    # interior shell and exterior get separate atlases so rooms keep their texel density
    bake_lit(arch[1:],props+SW,'house',1536,(('day',1.0,False),('lamp',0.0,True)),samples=int(os.environ.get('SPP',40)),vsamples=64,world=(.85,.93,1.0),also=[arch[0]])
    bake_lit([arch[0]],[],'houseext',2048,(('day',1.0,False),('lamp',0.0,True)),samples=10,vsamples=64,world=(.85,.93,1.0),also=arch[1:],scount=(24,8))
if arg('shot'):
    bpy.data.objects['COL'].hide_render=True
    bpy.ops.mesh.primitive_plane_add(size=300,location=(0,0,0)); bpy.context.object.data.materials.append(mat('dirt')); pl=bpy.context.object
    render(SCR+'/h1.jpg',(-13,-17,3.2),(0,0,3.6),32); render(SCR+'/h2.jpg',(-2.2,-3.6,2.2),(-4.6,1.8,1.5),20,sky_e=1.5,expo=1.0); render(SCR+'/h3.jpg',(6.6,-.9,2.3),(8.6,3.5,1.4),20,sky_e=1.5,expo=1.0)
    bpy.data.objects.remove(pl)
export('farmhouse')
