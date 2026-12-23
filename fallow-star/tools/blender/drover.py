"""DROVER lander: four-legged truss hauler. +Y forward, Z up; cabin floor z=0, pads at z=-3.3, dorsal docking ring at the top."""
from craftlib import *
reset(); WH='hull#d5cfbe'; DK='hull#45423d'; OC='hull#b9772f'; CU='PLAIN_b0713a_.32_1'; ZP=-3.3
H=Part('HULL'); I=Part('CABIN'); F=Part('F_d'); CT=controls(F,-.72,2.72,.02)+flightstrip(F,(-1.11,3.20,.80),(-.66,0,.44),(-1.36,3.34,.612),'SCR_d_fs'); GL=Part('GLASS_dark_d')
# ---- chassis truss
def truss(p,a,b,w,h,n,r=.045,m='paint#8d8a7c'):
    A,B=V(a),V(b); d=(B-A); ax=d.normalized(); sd=ax.cross(V((0,0,1))).normalized(); up=sd.cross(ax)
    C=lambda i,s,t:A+d*(i/n)+sd*(s*w/2)+up*(t*h/2)
    for s in(-1,1):
        for t in(-1,1): p.tube([C(0,s,t),C(n,s,t)],r*1.35,m,8)
    for i in range(n+1):
        for s in(-1,1): p.tube([C(i,s,-1),C(i,s,1)],r,m,6)
        for t in(-1,1): p.tube([C(i,-1,t),C(i,1,t)],r,m,6)
        if i<n:
            k=1 if i%2 else -1
            for s in(-1,1): p.tube([C(i,s,-k),C(i+1,s,k)],r*.8,m,6)
            for t in(-1,1): p.tube([C(i,-k,t),C(i+1,k,t)],r*.8,m,6)
truss(H,(0,-4.1,-.62),(0,4.6,-.62),2.7,.72,8)
for y in(-2.6,2.6): truss(H,(-3.6,y,-.55),(3.6,y,-.55),.8,.6,8,.04)
# ---- hold: ribbed box with chamfers
def sect(x,z,c): return[(-x,.02),(-x,z-c),(-x+c,z),(x-c,z),(x,z-c),(x,.02)]
HX,HZ,HC=1.85,2.52,.55; Y0,Y1=-3.7,2.15
def skin(p,off,m,flip,ym0=Y0,ym1=Y1,nb=None):
    S=sect(HX-off,HZ-off,HC); 
    for k,(a,b) in enumerate(zip(S,S[1:])):
        L=math.dist(a,b)
        if k==2: holed(p,HZ-off,HX-HC,ym0,ym1,-.6,.93 if off==0 else .50,m(k,.5,.5),off==0); continue
        with p.look((lambda c:(0,c[1],1.2)) if off else (lambda c:(c[0]*3,c[1],(c[2]-1.2)*3+1.2))): # lining towards the cabin, hull away from it
            p.grid(lambda u,v,a=a,b=b:(a[0]+(b[0]-a[0])*u,ym0+(ym1-ym0)*v,max(a[1]+(b[1]-a[1])*u,.02)),max(2,int(L/.5)),12,None,smooth=False,flip=flip,mfn=(lambda u,v,k=k:m(k,u,v)))
skin(H,0,lambda k,u,v:OC if (k in(0,4) and .30<v<.38) else (DK if k in(1,3) else WH),True)
skin(I,.13,lambda k,u,v:('quilt#c9c2ae' if int(v*12)%3 else 'cabin#bdb7a3') if k in(0,4) else 'ribfab#a39c86' if k in(1,3) else 'cabin#d2ccba',False,Y0+.05,Y1+.6)
for y in(-3.62,-2.4,-1.2,.0,1.2,2.1): S=sect(HX+.03,HZ+.03,HC); H.tube([(x,y,z) for x,z in S],.055,DK,8)
H.box((0,(Y0+Y1)/2,-.12),(3.7,Y1-Y0,.26),DK,.03,2); I.grid(lambda u,v:(-1.75+3.5*u,Y0+(4.75-Y0)*v,.02),6,14,'rubberfloor',smooth=False); [I.box((x,-.8,.03),(.07,5.6,.03),'steel',.006) for x in(-.95,.95)]; [I.cyl((x,y,.045),.035,.03,'darkmetal',10) for x in(-.95,.95) for y in[-3.3+.45*i for i in range(12)]]
# front bulkhead between hold and cockpit bubble (open arch)
def ring_plate(p,y,th,m,inner,outer,flip): 
    n=len(inner); p.grid(lambda u,v:(lambda a,b:(a[0]+(b[0]-a[0])*v,y,a[1]+(b[1]-a[1])*v))(inner[min(n-1,round(u*(n-1)))],outer[min(n-1,round(u*(n-1)))]),n-1,1,m,flip=flip)
# ---- cockpit bubble: faceted, big raked panes
CK=[(2.15,[(-1.85,.02),(-1.85,1.97),(-1.3,2.52),(1.3,2.52),(1.85,1.97),(1.85,.02)]),(3.55,[(-1.62,-.10),(-1.62,1.72),(-1.05,2.42),(1.05,2.42),(1.62,1.72),(1.62,-.10)]),(4.72,[(-1.15,.10),(-1.15,1.05),(-.80,1.62),(.80,1.62),(1.15,1.05),(1.15,.10)])]
def quad(p,a,b,c,d,m,flip=False,n=3): p.grid(lambda u,v:tuple((V(a)*(1-u)+V(b)*u)*(1-v)+(V(d)*(1-u)+V(c)*u)*v),n,n,m,smooth=False,flip=flip)
def pane(a,b,c,d,fr=.10):
    """glazed facet with frame"""
    P=[V(x) for x in(a,b,c,d)]; ctr=sum(P,V((0,0,0)))/4; q=[p+(ctr-p).normalized()*fr*1.6 for p in P]; n=(P[1]-P[0]).cross(P[3]-P[0]).normalized(); n=n if n.dot(ctr-V((0,2.6,1.0)))>0 else -n
    for i in range(4): j=(i+1)%4; quad(H,P[i],P[j],q[j],q[i],DK,False,1); quad(H,P[i],P[j],q[j],q[i],DK,True,1); ip=[x-n*.10 for x in(P[i],P[j],q[j],q[i])]; quad(I,*ip,'cabin#55534b',False,1); quad(I,*ip,'cabin#55534b',True,1); r=[q[i],q[j],q[j]-n*.10,q[i]-n*.10]; quad(I,*r,'darkmetal',False,1); quad(I,*r,'darkmetal',True,1); H.tube([q[i],q[j]],.022,'steel',6)
    quad(GL,*[x-n*.03 for x in q],'GLASS_dark',False,1)
for (ya_,A),(yb_,B) in zip(CK,CK[1:]):
    for k in range(5):
        a,b,c,d=(A[k][0],ya_,A[k][1]),(A[k+1][0],ya_,A[k+1][1]),(B[k+1][0],yb_,B[k+1][1]),(B[k][0],yb_,B[k][1])
        if ya_>3 and k in(1,2,3): pane(a,b,c,d)
        elif k in(0,4):
            lo=.95 if ya_<3 else .55; f=lambda P,t:tuple(V(P[0])*(1-t)+V(P[1])*t); s0,s1=((a,b),(d,c)) if k==0 else ((b,a),(c,d)); m0,m1=f(s0,lo/2 if ya_<3 else .45),f(s1,lo/2 if ya_<3 else .42); quad(H,s0[0],s1[0],m1,m0,WH if ya_<3 else OC,k==0); quad(H,s0[0],s1[0],m1,m0,WH if ya_<3 else OC,k!=0); w=lambda q:tuple(V(q)*.0+V((q[0]*.94,q[1],q[2]))); quad(I,w(s0[0]),w(s1[0]),w(m1),w(m0),'cabin#a7a18d',False); quad(I,w(s0[0]),w(s1[0]),w(m1),w(m0),'cabin#a7a18d',True); pane(m0,m1,s1[1],s0[1])
        else: quad(H,a,b,c,d,DK if k!=2 else WH,True); w=lambda q:(q[0]*.95,q[1],q[2]-.12); quad(I,w(a),w(b),w(c),w(d),'cabin#8c9087',False)
B=CK[-1][1]; pane((-1.15,4.72,.10),(1.15,4.72,.10),(1.15,4.72,1.05),(-1.15,4.72,1.05)); pane((-1.15,4.72,1.05),(1.15,4.72,1.05),(.80,4.72,1.62),(-.80,4.72,1.62)); H.box((0,3.4,-.16),(2.9,2.5,.22),DK,.04,2); H.box((0,4.55,-.06),(2.2,.4,.3),DK,.05,2)
[H.box((s*.7,4.75,-.12),(.34,.16,.16),'EMIT_fff0d0_7',.02,2) for s in(-1,1)]
# ---- corner pods on gimbals
PD=[]
for sx,sy,n in((-1,1,'fl'),(1,1,'fr'),(-1,-1,'rl'),(1,-1,'rr')):
    c=(sx*3.75,sy*2.6,-.35); q=Part('A_pod_'+n,origin=c); PD.append(q)
    q.lathe([(0,.95),(.28,.92),(.46,.72),(.52,.3),(.52,-.35),(.44,-.6)],WH,28,cap=False); q.lathe([(.53,.05),(.53,.22)],OC,28,cap=False); q.lathe([(.44,-.6),(.2,-.55)],'darkmetal',28,cap=False); bell(q,(0,0,-.45),.55,1.0,'z',-1,ribs=5); q.cyl((-sx*.55,0,0),.2,.3,'steel',18,'x',.02); rcs(q,(sx*.5,0,.55),(0,sx*pi/2,0),.9); q.box((0,sy*.53,.1),(.5,.06,.5),'grate',.01); nav(q,(sx*.3,sy*.35,.88),'ff2a1a' if sx<0 else '1aff5a',.05)
# ---- tanks: foil spheres and a bottle rack
for sx in(-1,1):
    for y,r in((.75,.66),(-.75,.66)): H.lathe([(r*math.sin(t),-r*math.cos(t)) for t in[i*pi/14 for i in range(15)]],'foil',30,c=(sx*2.62,y,.25)); H.torus((sx*2.62,y,.25),r+.015,.03,CU,30,6); [H.tube([(sx*2.62+math.cos(a)*r*.9,y+math.sin(a)*r*.9,-.05),(sx*2.3,y+math.sin(a)*.3,-.5)],.03,'steel',6) for a in(.6,2.5,4.0)]
    H.tube([(sx*2.62,.75,.93),(sx*2.62,.3,1.15),(sx*2.1,.0,1.2),(sx*1.86,.0,1.0)],.045,CU,10,smoothn=5); H.tube([(sx*2.62,-.75,.93),(sx*2.7,-1.6,1.0),(sx*3.3,-2.4,.6)],.04,CU,10,smoothn=5); H.tube([(sx*2.62,1.3,.6),(sx*2.9,1.9,.75),(sx*3.4,2.4,.6)],.04,CU,10,smoothn=5)
    H.box((sx*1.9,-2.2,1.2),(.12,1.7,1.0),'radiator',.02,1); H.box((sx*1.89,.95,1.75),(.006,1.7,.34),'DECAL_name',0,uvr=(0,0,1,1),face='+x' if sx>0 else '-x')
# ---- legs
LG=[]
for sx,sy,n in((-1,1,'fl'),(1,1,'fr'),(-1,-1,'rl'),(1,-1,'rr')):
    c=(sx*2.55,sy*3.35,-.6); q=Part('A_leg_'+n,origin=c); LG.append(q); f=(sx*1.15,sy*.75,ZP-c[2]+.08); q.tube([(0,0,0),(f[0]*.55,f[1]*.55,f[2]*.52)],.115,WH,14); q.tube([(f[0]*.5,f[1]*.5,f[2]*.48),(f[0],f[1],f[2])],.075,'PLAIN_d8d6cf_.15_1',12); [q.tube([(ox,oy,.02),(f[0]*.5,f[1]*.5,f[2]*.5)],.045,'steel',8) for ox,oy in((-sx*.95,0),(0,-sy*.95))]; q.lathe([(0,-.08),(.42,-.08),(.46,-.03),(.40,.03),(.12,.08),(0,.1)],DK,26,c=f); q.torus((f[0],f[1],f[2]+.04),.13,.03,'steel',16,6); q.box((f[0]*.3,f[1]*.3,f[2]*.3+.2),(.2,.2,.3),'canvas#8a7f66',.04,2)
# ---- ramp + aft frame
RP=Part('A_ramp',origin=(0,Y0-.02,.0)); RP.box((0,-.05,1.18),(2.9,.10,2.36),WH,.02,2); RP.box((0,-.0,1.18),(2.7,.03,2.2),'grate',.005); [RP.box((0,.02,.2+.25*i),(2.6 if i<8 else 2.1,.02,.035),'steel',.004) for i in range(9)]; RP.box((0,-.11,1.9),(1.6,.02,.3),OC,.01); RP.colbox((0,-.05,1.18),(2.9,.10,2.36)); [RP.box((s*1.35,.01,1.0),(.05,.06,1.9),'paint#c7a02c',.01) for s in(-1,1)]
# pressure frame: the ramp closes from outside onto a continuous plate with a rubber seal, dogs hold it
for s in(-1,1):
    H.box((s*1.60,-3.665,1.0),(.40,.10,2.0),DK,.012,2); H.box((s*1.66,Y0-.04,1.0),(.34,.12,2.0),DK,.02,2)
    with H.at(0,-3.715,0): H.poly([(s*x,z) for x,z in([(1.40,1.98),(1.80,1.98),(1.30,2.50),(1.09,2.50),(1.09,2.30)][::s])],DK,.10,'y')
    [(H.box((s*1.50,-3.605,z),(.16,.03,.09),'steel',.008,2),H.cyl((s*1.50,-3.585,z),.022,.03,'darkmetal',12,'y'),H.box((s*1.415,-3.60,z),(.07,.022,.045),OC,.005,1)) for z in(.35,1.05,1.75)]
H.box((0,-3.665,2.40),(2.22,.10,.20),DK,.012,2); H.tube([(-1.405,-3.628,.03),(-1.405,-3.628,1.975),(-1.095,-3.628,2.305),(1.095,-3.628,2.305),(1.405,-3.628,1.975),(1.405,-3.628,.03)],.016,'rubber',8)
H.box((0,Y0,2.44),(2.8,.12,.2),DK,.02,2); [H.box((s*.9,Y0-.06,2.44),(.3,.06,.1),'EMIT_fff0d0_7',.01) for s in(-1,1)]
# ---- dorsal docking hatch tower
H.lathe([(.98,2.45),(.90,2.62),(.74,2.74)],DK,36,c=(0,-.6,0),cap=False); dockring(H,(0,-.6,2.86),(0,0,0),.56,False); SRG=softring('A_sring',(0,-.6,2.86),(0,0,0)); bore(I,'z',(0,-.6),.50,2.385,2.86,lambda u,v:'cabin#c08a3a' if v<.14 else 'cabin#8c9087')
for i in range(8): a=(i+.5)*pi/4; I.colbox((math.cos(a)*.62,-.6+math.sin(a)*.62,2.70),(.2,.52,.44),rot=(0,0,a))
for a in(pi/4,3*pi/4,5*pi/4,7*pi/4): I.box((.488*math.cos(a),-.6+.488*math.sin(a),2.76),(.02,.16,.05),'EMIT_fff0d8_5',.004,2,rot=(0,0,a))
I.torus((0,-.6,2.383),.525,.022,'rubber',40,8)
HT=Part('A_door_top',origin=(-.52,-.6,2.60)); HT.cyl((.52,0,0),.50,.08,'cabin#8c9087',30,bev=.015); HG=hatchgear('top','z',(.52,0,-.045),-1,.16,.44); HT.torus((.52,0,-.045),.42,.018,'steel',30,8)
with F.at(-.28,-.6,.02): pass
with F.at(.41,-.6,.02,rz=pi/2): ladder(F,2.34,.44,'paint#c7a02c'); F.colbox((0,0,1.17),(.46,.05,2.34))
# ---- cockpit furniture
for s,sc in((-1,('SCR_d_pfd','SCR_d_nav')),(1,('SCR_d_sys','SCR_d_dock'))):
    with F.at(s*.72,2.72,.02): couch(F,'ribfab#4a4f49',stick=s>0)
    with F.at(s*.62,3.78,.86): F.box((0,.28,-.36),(.98,.62,.74),'cabin#55534b',.05,3,col=True); F.box((0,.2,.08),(1.0,.5,.28),'cabin#4b4c47',.05,4); scr(F,(-.23,-.07,.10),.40,.28,sc[0],(-.28,0,0)); scr(F,(.23,-.07,.10),.40,.28,sc[1],(-.28,0,0)); atlas(F,(0,-.10,-.13),(.92,.03,.17),2,1,'-y',(-.4,0,0),(.25,.05))
    with F.at(s*1.38,3.05,.62): F.box((0,0,-.2),(.2,1.2,.36),'cabin#55534b',.03,2); atlas(F,(0,.05,-.01),(.18,1.0,.02),1,0,'+z',(0,0,0),(.05,.25))
with F.at(0,3.0,2.26): F.box((0,0,.02),(.8,.8,.06),'cabin#4b4c47',.03,2); atlas(F,(0,0,-.015),(.74,.74,.02),0,3,'-z')
# hold furniture: lockers, racks, suit stowage, cargo
for k,y in enumerate((1.45,.75,.05)): 
    with F.at(1.50,y,.02,rz=-pi/2): F.box((0,0,.85),(.66,.42,1.65),'cabin#a7a18d',.02,3,col=True); F.box((0,-.215,.85),(.60,.015,1.55),'cabin#bdb7a3',.01,2); F.box((.22,-.23,.9),(.03,.02,.16),'steel',.005,2)
with F.at(-1.50,1.2,.02,rz=pi/2): rack(F,.6,1.7,.42,3); 
with F.at(-1.50,.55,.02,rz=pi/2): rack(F,.6,1.7,.42,9)
with F.at(-1.42,-2.4,.02,rz=pi/2): F.box((0,0,.45),(1.6,.5,.06),'cabin#a7a18d',.02,2,col=True); F.box((0,.0,.50),(1.56,.46,.06),'ribfab#4a4f49',.02,3); F.box((0,.2,.95),(1.56,.07,.7),'ribfab#4a4f49',.03,3)
with F.at(1.35,-1.35,.05): pcase(F,.62,.5,.42)
with F.at(1.35,-1.35,.48): pcase(F,.55,.45,.3,'cabin#b9772f')
with F.at(1.3,-2.5,.05,rz=.1): crate(F,.8,.6,.55,'cabin#8c9087')
with F.at(1.5,-.45,.55): extinguisher(F)
for y in(1.35,.45,-1.9,-3.0): F.box((0,y,2.36),(.5,.5,.05),'cabin#d8d4c4',.015,2); F.box((0,y,2.33),(.4,.4,.012),'EMIT_fff0d8_6')
for s in(-1,1): handrail(F,(s*1.2,2.0,2.30),(s*1.2,-3.4,2.30),(0,0,-.10)); F.tube([(s*1.62,2.0,1.95),(s*1.66,-1,1.96),(s*1.62,-3.5,1.95)],.035,'paint#8f9a90',8)
# ---- collisions
I.colbox((0,.5,-.08),(3.8,8.6,.2)); I.colbox((0,-.0,2.5),(3.8,7.5,.2)) if 0 else None
I.colbox((-1.0,.5,2.48),(1.0,8.6,.2)); I.colbox((1.0,.5,2.48),(1.0,8.6,.2)); I.colbox((0,2.4,2.48),(1.1,4.8,.2)); I.colbox((0,-2.6,2.48),(1.1,2.8,.2)); [I.colbox((s*1.82,-.75,1.2),(.16,5.9,2.6)) for s in(-1,1)]; [I.colbox((s*1.66,3.0,1.2),(.16,1.9,2.6),rot=(0,0,s*.16)) for s in(-1,1)]; [I.colbox((s*1.36,4.2,1.0),(.14,1.3,2.0),rot=(0,0,s*.38)) for s in(-1,1)]; I.colbox((0,4.6,1.0),(2.4,.14,2.2)); [H.colbox((s*2.62,0,.2),(1.3,2.8,1.3)) for s in(-1,1)]; [H.colbox((sx*3.75,sy*2.6,-.3),(1.1,1.1,1.9)) for sx in(-1,1) for sy in(-1,1)]; [H.colbox((sx*3.7,sy*4.1,-2.6),(.4,.4,1.4)) for sx in(-1,1) for sy in(-1,1)]
for n,l in dict(pilot=(-.72,2.62,1.19),copilot=(.72,2.62,1.19),pax0=(-1.35,-2.1,1.15),pax1=(-1.35,-2.8,1.15),cabin=(0,-.2,.02),dock=(0,-.6,2.90),dockcam=(0,-.6,2.75),side=(0,-2.6,.02),door=(0,-6.4,ZP),nose=(0,4.9,.6),lampL=(-.7,4.9,-.1),lampR=(.7,4.9,-.1),ramp=(0,Y0-.1,.0)).items(): empty('P_'+n,l)
EXT=[H.build()]+[q.build() for q in PD+LG]+[RP.build(),HT.build()]; gl=GL.build(); IN=[I.build(),F.build()]+[q.build() for q in CT]; HN=bpy.data.objects['A_door_top']; HN['door']=1.7; EXT.append(SRG.build())
for q in HG: q.parent=HN; EXT.append(q.build()); EXT[-1]['ax']='z'

build_cols()
for o in bpy.data.objects:
    if o.name.startswith('COL'): o.hide_render=True
gl.hide_render=True
if arg('ao'): bake_ao(EXT,14,1.2)
if arg('bake'):
    light((0,-.6,2.74),3,(1,.93,.82),.2,'POINT')
    for y in(1.35,.45,-1.9,-3.0): light((0,y,2.28),14,(1,.93,.80),.4,'AREA')
    light((0,3.0,2.1),7,(1,.93,.8),.4,'AREA'); bake_lit([],IN,'d',64,(('day',1.0,False),('lamp',0.0,True)),vsamples=64,world=(1,1,1))
if arg('shot'):
    for i,(c,l,le) in enumerate([((10,11,2.2),(0,-.2,-.5),32),((-9.5,-11,3.0),(0,0,-.4),32),((.1,-1.4,1.5),(0,4,1.0),16)]): 
        if arg('s%d'%i): render(SCR+f'/d{i}.jpg',c,l,le,(720,405),16,sky_e=.9 if i<2 else 1.4,expo=0 if i<2 else .7)
export('drover')
