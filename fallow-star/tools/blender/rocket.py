"""PLOUGHMAN launch vehicle and the Longacre silo. Rocket axis +Z, stage-one base at z=0; silo in base coordinates."""
from arch import *
from craftlib import bell,rcs,handrail,nav,atlas
reset(); R=2.7; WH='hull#d9d4c6'; DK='hull#4a4743'; OC='hull#b9772f'
def tank(p,z0,z1,bands,r=R,n=64):
    zs=sorted({z0,z1}|{b for q in bands for b in q[:2]})
    for a,b in zip(zs,zs[1:]):
        m=next((q[2] for q in bands if q[0]<=a+.001 and q[1]>=b-.001),WH); k=max(1,round((b-a)/2)); p.lathe([(r,a+(b-a)*i/k) for i in range(k+1)],m,n,cap=False)
S1=Part('S1'); tank(S1,0,22,[(0,2.4,DK),(8.6,9.4,OC),(20.6,22,DK)])
for z in(2.4,5.5,8.6,9.4,13,17,20.6,21.95): S1.torus((0,0,z),R+.01,.045,'steel',64,6)
for i in range(64): a=i*2*pi/64; S1.box((math.cos(a)*(R+.03),math.sin(a)*(R+.03),1.2),(.06,.05,2.3),DK,.01,1,rot=(0,0,a)); S1.box((math.cos(a)*(R+.03),math.sin(a)*(R+.03),21.3),(.05,.05,1.3),DK,.01,1,rot=(0,0,a))
for a in(.5,pi+.5): # raceways, feed line
    c,s=math.cos(a),math.sin(a); S1.box((c*(R+.12),s*(R+.12),11),(.24,.42,18.6),'hull#cfcabb',.05,2,rot=(0,0,a)); S1.tube([(c*(R+.2)-s*.5,s*(R+.2)+c*.5,z) for z in(1.8,6,11,16,20.4)],.11,'steel',12); [S1.torus((c*(R+.2)-s*.5,s*(R+.2)+c*.5,z),.13,.03,'darkmetal',14,6) for z in(3,6,9,12,15,18)]
for i in range(4): # stabilising fins
    a=i*pi/2+pi/4
    with S1.at(0,0,0,rz=a):
        S1.poly([(R-.05,.1),(R+1.7,-.9),(R+1.7,1.0),(R-.05,4.4)],DK,.12,'y',.03); S1.box((R+1.68,.06,.05),(.08,.16,2.0),OC,.02,2)
S1.lathe([(R-.05,.02),(R-.6,-.1),(.2,-.1)],'darkmetal',48,cap=False)
for i in range(7): a=(i-1)*pi/3; q=(0,0) if i==0 else (1.72*math.cos(a),1.72*math.sin(a)); bell(S1,(q[0],q[1],.15),.62,1.7,'z',-1)
S2=Part('S2'); 
for i in range(24): # open lattice interstage
    a=i*2*pi/24; b=(i+1)*2*pi/24; r=R-.06; S2.tube([(r*math.cos(a),r*math.sin(a),22.0),(r*math.cos(b),r*math.sin(b),24.2)],.055,'PLAIN_b0713a_.35_1',8); S2.tube([(r*math.cos(b),r*math.sin(b),22.0),(r*math.cos(a),r*math.sin(a),24.2)],.055,'PLAIN_b0713a_.35_1',8)
S2.torus((0,0,22.05),R-.03,.09,'steel',64,8); S2.torus((0,0,24.2),R-.03,.1,'steel',64,8); bell(S2,(0,0,24.35),1.02,2.0,'z',-1,ribs=6); S2.lathe([(.4,24.3),(1.6,24.5),(R-.1,24.9)],'foil',40,cap=False)
tank(S2,24.2,33,[(24.2,25.4,DK),(28.6,29.2,OC),(32.2,33,DK)]); [S2.torus((0,0,z),R+.01,.04,'steel',64,6) for z in(25.4,28.6,29.2,32.2,33)]
for i in range(4): a=i*pi/2+.3; rcs(S2,(math.cos(a)*(R-.02),math.sin(a)*(R-.02),31.4),(0,pi/2,a) if False else (pi/2,0,a+pi/2),1.2)
S2.box((math.cos(1.2)*(R+.1),math.sin(1.2)*(R+.1),29),(.2,.36,7),'hull#cfcabb',.05,2,rot=(0,0,1.2))
AD=Part('ADP'); f=lambda u,v:(lambda a,z:((R+(3.05-R)*v**1.4)*math.cos(a)*(1+.0*v),(R+(1.75-R)*v**1.4)*math.sin(a),z))(u*2*pi,33+3.4*v); AD.grid(f,64,8,None,closed_u=True,mfn=lambda u,v:DK if v>.86 or v<.1 else WH); AD.grid(lambda u,v:tuple(np.array(f(u,v))*np.array([.97,.97,1])),64,6,'darkmetal',closed_u=True,flip=True); AD.lathe([(0,33.1),(R-.05,33.05)],'foil',40,cap=False); [AD.tube([(math.cos(a)*2.3,math.sin(a)*1.9,33.2),(math.cos(a)*2.75,math.sin(a)*1.35,36.3)],.06,'PLAIN_b0713a_.35_1',8) for a in[i*pi/6 for i in range(12)]]
for s in(-1,1):
    q=S1 if s<0 else S1
    for k in range(1): 
        with S1.at(0,0,0,rz=(0 if s>0 else pi)+.0): S1.grid(lambda u,v:((R+.02)*math.cos((u-.5)*.62),(R+.02)*math.sin((u-.5)*.62),10+8.2*v),10,4,'DECAL_plough',uvfn=lambda u,v:(v,1-u))
rocket=[S1.build(),S2.build(),AD.build()]
# ---------------- silo -----------------
ZG,ZB,ZT=-32.,-82.,39.; CY=236.; RS=11.
W=rm('silo'); F=fu('silo'); 
with W.at(0,CY,0), F.at(0,CY,0):
    DA=-pi/2; dw=math.asin(1.35/RS)
    def wall(u,v): a=u*2*pi+DA; z=ZB+(ZT-ZB)*v; return(RS*math.cos(a),RS*math.sin(a),z)
    nv=121; W.grid(wall,96,nv,None,closed_u=True,flip=True,mfn=lambda u,v:None if (u<dw/2/pi or u>1-dw/2/pi) and ZG-.01<ZB+(ZT-ZB)*v<ZG+2.75 else ('paint#c08a3a' if abs(ZB+(ZT-ZB)*v-ZG-4.5)<.5 or abs(ZB+(ZT-ZB)*v+7)<.5 else 'concrete'))
    W.grid(lambda u,v:(RS*v*math.cos(u*2*pi),RS*v*math.sin(u*2*pi),ZB),64,6,'concrete',closed_u=True)
    for i in range(16): a=(i+.5)*pi/8; W.box((math.cos(a)*(RS-.16),math.sin(a)*(RS-.16),(ZB+ZT)/2),(.36,.7,ZT-ZB),'paint#cfc8b4',.03,1,rot=(0,0,a))
    for z in range(int(ZB)+6,int(ZT),12): W.torus((0,0,z),RS-.12,.14,'rustmetal',72,6)
    # flame deflector and mount
    W.lathe([(0,ZB+4.2),(1.2,ZB+3.0),(3.0,ZB+1.2),(5.2,ZB+.2),(7.4,ZB+.02)],'rustmetal',48,cap=False)
    ZM=-72.55
    for i in range(8): a=i*pi/4+pi/8; F.box((3.9*math.cos(a),3.9*math.sin(a),(ZB+ZM)/2-.6),(.8,.8,ZM-ZB-1.2),'paint#7a6a3a',.05,2,rot=(0,0,a)); F.box((3.15*math.cos(a),3.15*math.sin(a),ZM-.45),(1.5,.7,.7),'darkmetal',.05,2,rot=(0,0,a))
    F.torus((0,0,ZM-1.2),3.9,.42,'paint#7a6a3a',56,10); F.torus((0,0,ZM-.12),R+.08,.12,'steel',56,8)
    # galleries
    for z in(-56,ZG,-8,14):
        F.grid(lambda u,v,z=z:((RS-.1-1.75*v)*math.cos(u*2*pi),(RS-.1-1.75*v)*math.sin(u*2*pi),z),72,1,'grate',closed_u=True,flip=False,smooth=False); F.grid(lambda u,v,z=z:((RS-.1-1.75*v)*math.cos(u*2*pi),(RS-.1-1.75*v)*math.sin(u*2*pi),z-.05),72,1,'rustmetal',closed_u=True,flip=True,smooth=False); F.torus((0,0,z-.08),RS-1.85,.09,'paint#c7a02c',72,6)
        n=36; gap=lambda a:z==ZG and abs(((a-DA+pi)%(2*pi))-pi)<.112
        for h in(1.05,.55): 
            pts=[]; 
            for i in range(73):
                a=DA+.112+(2*pi-.224)*i/72 if z==ZG else i*2*pi/72; pts.append(((RS-1.85)*math.cos(a),(RS-1.85)*math.sin(a),z+h))
            F.tube(pts,.022,'paint#c7a02c',6)
        for i in range(n): a=i*2*pi/n; (None if gap(a) else F.cyl(((RS-1.85)*math.cos(a),(RS-1.85)*math.sin(a),z+.52),.02,1.05,'paint#c7a02c',6)); F.tube([((RS-1.8)*math.cos(a),(RS-1.8)*math.sin(a),z-.1),((RS-.1)*math.cos(a),(RS-.1)*math.sin(a),z-1.4)],.05,'rustmetal',6) if i%3==0 else None
        if z==ZG:
            for i in range(48):
                a=(i+.5)*2*pi/48; F.colbox(((RS-.98)*math.cos(a),(RS-.98)*math.sin(a),z-.06),(1.85,1.36,.12),rot=(0,0,a)); 
                if not gap(a): F.colbox(((RS-1.85)*math.cos(a),(RS-1.85)*math.sin(a),z+.55),(.06,1.25,1.1),rot=(0,0,a))
                if abs(((a-DA+pi)%(2*pi))-pi)>.15: F.colbox(((RS+.12)*math.cos(a),(RS+.12)*math.sin(a),z+1.4),(.3,1.5,3),rot=(0,0,a))
    for z in range(int(ZB)+5,int(ZT)-2,8):
        for i in range(8): a=i*pi/4+.39; F.box(((RS-.36)*math.cos(a),(RS-.36)*math.sin(a),z),(.12,.3,1.5),'cabin#cfcbbd',.02,2,rot=(0,0,a)); F.box(((RS-.43)*math.cos(a),(RS-.43)*math.sin(a),z),(.03,.2,1.36),'EMIT_ffe2b8_12',rot=(0,0,a)); (light(((RS-.7)*math.cos(a),CY+(RS-.7)*math.sin(a),z),150,(1,.87,.68),.3,'AREA',(0,pi/2,a) if False else (pi/2,0,a+pi/2),1.4) if i%2==0 else None)
    for a0,m in((2.2,'paint#8f9a90'),(2.28,'paint#a55a35'),(4.0,'rubber'),(.6,'PLAIN_3f6a8a_.4_0'),(.68,'rubber')): F.tube([((RS-.3)*math.cos(a0),(RS-.3)*math.sin(a0),z) for z in range(int(ZB),int(ZT),10)],.1,m,10)
    with F.at((RS-.35)*math.cos(1.4),(RS-.35)*math.sin(1.4),ZB,rz=1.4+pi/2): ladder(F,ZT-ZB-1)
# access arm: a deck that folds down from the gallery like a drawbridge, a white cab that slides on it, and a folding seal round the crew door of the shuttle.
# x is measured from the silo axis, zp is the distance from that axis towards the gallery. The shuttle stands turned by DL so that the wing does not hang over the walkway;
# (ly, a) are across and out from the hull in the frame of the shuttle
HZ=8.98; LZ=.90; AO=(0,CY-HZ,ZG-LZ); DZ=-.30; DL=-rad(15); sd,cd=math.sin(-DL),math.cos(DL)
def TT(a,ly): return(-sd*a+cd*ly,cd*a+sd*ly) # -> x, zp
YL='paint#c7a02c'; AR=Part('A_arm',origin=AO)
with AR.at(0,0,LZ): # y = HZ-zp, z from the gallery floor
    AR.box((0,-.10,.010),(1.72,.36,.016),'steel',.004,1)
    for k in range(2): AR.box((0,.165+k*.23,-.10*(k+1)-.025),(1.70,.25,.05),'grate',.006,1,col=True); AR.box((0,.05+k*.23,-.10*(k+1)+.0),(1.70,.02,.10),'steel',.003,1); AR.box((0,.275+k*.23,-.10*(k+1)+.001),(1.70,.03,.012),'PLAIN_c08a2a_.6_0',.003,1)
    AR.box((0,.515,DZ+.05),(1.70,.02,.10),'steel',.003,1); AR.box((0,2.70,DZ-.05),(1.70,4.40,.10),'grate',.01,1); AR.colbox((0,2.70,DZ-.05),(1.8,4.40,.10))
    for s in(-1,1):
        with AR.at(s*.90-.04,0,0): AR.poly([(.02,-.10),(.5,-.36),(4.9,-.36),(4.9,-.70),(3.9,-.84),(.02,-.98),(-.10,-.98),(-.10,-.74)],YL,.08,'x',.01)
        railing(AR,[(s*.82,.10,0),(s*.82,.55,DZ),(s*.82,3.52,DZ)],1.05); AR.box((s*.90,3.2,DZ-.01),(.07,3.4,.05),'steel',.01,1)
        for i in range(3): AR.tube([(s*.90,.35+i*1.0,-.62),(s*.86,.85+i*1.0,1.02+DZ)],.024,YL,6)
        AR.cyl((s*.93,0,-LZ),.17,.16,'steel',24,'x',.02); AR.cyl((s*.93,0,-LZ),.07,.30,'darkmetal',18,'x',.01)
    for i in range(5): AR.box((0,.5+i*1.02,-.70),(1.76,.08,.12),YL,.01,1); AR.tube([(-.86,.5+i*1.02,-.78),(.86,min(4.8,1.5+i*1.02),-.78)],.022,YL,6)
    for k,(m,r) in enumerate((('rubber',.026),('PLAIN_3f6a8a_.4_0',.022),('PLAIN_a3452a_.5_0',.018))): AR.tube([(-1.0-.05*k,.25+j*.55,-.30-.05*(j%2)-.03*k) for j in range(9)],r,m,8,smoothn=3)
    AR.box((-.98,2.4,-.52),(.12,4.4,.03),'darkmetal',.006,1)
# the cab: white, bright, closed on three sides, with everything a closeout crew needs
CB=Part('A_cab',origin=AO); CT=1.74; CF=DZ+.03; WC='cabin#e9e6dc'
FE=[(-.98,2.59),(-.80,2.98),(-.5,3.06),(0,3.06),(.5,3.06),(.95,2.98),(1.25,2.65),(1.60,2.0)] # front edge in (ly,a)
FX=[TT(a,l) for l,a in FE]
with CB.at(0,HZ,LZ): # y = -zp
    fl=[(-.78,-5.4),(.78,-5.4),(.78,-4.97),(1.02,-4.97)]+[(x,-z) for x,z in reversed(FX)]+[(-1.60,-4.58),(-1.02,-4.93),(-.78,-4.93)]
    with CB.at(0,0,CF-.028): CB.poly(fl,'grate',.026,'z')
    CB.colbox((-.05,-3.95,CF-.02),(2.1,2.1,.03)); CB.colbox((-1.3,-3.45,CF-.02),(.7,2.3,.03)); CB.box((0,-5.15,CF-.06),(1.5,.4,.05),'steel',.01,1); [CB.box((x,-3.7,CF-.09),(.08,2.3,.12),'steel',.01,1) for x in(-.96,.96)]; [CB.box((-.30,y,CF-.09),(2.6,.08,.10),'steel',.01,1) for y in(-3.35,-4.0,-4.55)]
    def yf(x,k=.04): # front edge of the roof at x
        q=sorted((X,Z) for X,Z in FX); return -(float(np.interp(x,[t[0] for t in q],[t[1] for t in q]))-k)
    NL,NR,NE=-1.44,-.80,-4.64
    with CB.at(0,0,CT-.05): CB.poly([(-1.06,-5.44),(1.06,-5.44)]+[(1.06,yf(1.0)),(.55,yf(.55)),(.1,yf(.1)),(-.4,yf(-.4)),(NR,yf(NR)),(NR,NE),(NL,NE),(NL,yf(NL)),(-1.66,yf(-1.6)),(-1.66,-4.60),(-1.06,-4.97)],WC,.05,'z')
    H=CT-.05-CF; zc=(CT-.05+CF)/2
    def wall(a,b,gapw=None):
        A,B=np.array(a),np.array(b); d=B-A; L=float(np.hypot(*d)); an=math.atan2(d[1],d[0]); c=(A+B)/2
        with CB.at(c[0],c[1],0,rz=an):
            if gapw:
                w,h0,h1=gapw; [CB.box((s*(L/2+w/2)/2,0,zc),((L-w)/2,.06,H),WC,.008,1,col=True) for s in(-1,1)]; CB.box((0,0,(CF+h0)/2),(w,.06,h0-CF),WC,.006,1,col=True); CB.box((0,0,(CT-.05+h1)/2),(w,.06,CT-.05-h1),WC,.006,1,col=True); CB.box((0,0,(h0+h1)/2),(w,.012,h1-h0),'GLASS_silo',col=True)
                for s in(-1,1): CB.box((s*w/2,0,(h0+h1)/2),(.05,.09,h1-h0+.08),'rubber',.01,2); CB.box((0,0,(h0 if s<0 else h1)),(w+.08,.09,.05),'rubber',.01,2)
            else: CB.box((0,0,zc),(L,.06,H),WC,.008,1,col=True)
            n=max(1,round(L/.6)); [CB.box((-L/2+L*i/n,s*.045,zc),(.045,.035,H),'cabin#cbc7b8',.006,1) for i in range(n+1) for s in(-1,1) if not(gapw and abs(-L/2+L*i/n)<gapw[0]/2)]; [CB.box((0,s*.04,CF+.07),(L,.02,.12),'darkmetal',.004,1) for s in(-1,1)]
    wall((-1.03,-5.42),(-1.03,-4.95)); wall((-1.03,-4.95),(-1.63,-4.60)); wall((-1.63,-4.60),(-1.63,-2.25)); wall((1.03,-5.42),(1.03,-2.36),(.95,.55,1.2))
    for s in(-1,1): CB.box((s*1.0,-5.42,zc),(.16,.12,H),YL,.015,2,col=True)
    CB.box((0,-5.42,CT-.14),(2.16,.12,.22),YL,.015,2,col=True); sign(CB,(0,-5.485,CT-.14),1.7,.17,'SCR_sign_crew')
    for c,d in(((.05,-4.85),(1.3,.26)),((.05,-3.75),(1.3,.26)),((-1.54,-3.4),(.12,1.3))): CB.box((c[0],c[1],CT-.075),(d[0]+.06,d[1]+.06,.035),'cabin#cfcbbd',.008,1); CB.box((c[0],c[1],CT-.095),(d[0],d[1],.012),'EMIT_f4f6ff_7')
    # a brush seal where the trailing edge of the wing comes down through the roof, and a foam guard along that edge
    zb=lambda a:float(np.interp(a,[2.9,3.3,3.6,3.9,4.2,4.6],[-29.92,-30.11,-30.25,-30.39,-30.54,-30.75]))-ZG
    for k,(xe,l) in enumerate(((NL,-.20),(NR,.07))):
        for back in(0,1): CB.grid(lambda u,v,xe=xe,l=l,back=back:(lambda a:(xe+(TT(a,l)[0]-xe)*v,-max(TT(a,l)[1],-yf(max(-1.6,min(1.0,xe)))) ,CT-.06-back*.008-.03*v+.006*math.sin(u*120)))(2.95+1.80*u),60,3,'PLAIN_2a2826_.9_0',flip=back==1)
    CB.tube([(TT(a,-.06)[0],-TT(a,-.06)[1],zb(a)-.035) for a in(3.62,3.8,4.0,4.2,4.4,4.62)],.055,'PLAIN_d8a62a_.8_0',12); [CB.tube([(TT(a,-.13)[0],-TT(a,-.13)[1],zb(a)+.05),(TT(a,-.06)[0],-TT(a,-.06)[1],zb(a)-.095),(TT(a,.01)[0],-TT(a,.01)[1],zb(a)+.05)],.012,'PLAIN_a3180f_.6_0',6) for a in(3.8,4.2,4.5)]
    with CB.at(0,0,0,rz=DL): # square to the shuttle: x = ly, y = -a. The lowered door is the step; rails for the hands on either side of it
        for x in(-.72,1.42): CB.tube([(x,-3.0 if x<0 else -2.75,CF+.55),(x,-3.0 if x<0 else -2.75,CF+1.62)],.018,'PLAIN_c08a2a_.6_0',10)
    for x,z,x1 in((TT(3.0,-.72)[0],TT(3.0,-.72)[1],-1.6),(TT(2.75,1.42)[0],TT(2.75,1.42)[1],1.0)): [CB.tube([(x,-z,CF+h),(x1,-z,CF+h)],.014,'steel',8) for h in(.62,1.55)]
    # closeout gear
    CB.box((-1.46,-4.10,CF+.42),(.26,.62,.80),'cabin#8c9087',.02,2,col=True); [CB.box((-1.325,-4.10,CF+z),(.012,.54,.20),'cabin#a7a18d',.006,1) for z in(.17,.40,.63)]; [CB.box((-1.315,-4.10,CF+z+.05),(.02,.14,.018),'steel',.003,1) for z in(.17,.40,.63)]; CB.box((-1.48,-4.17,CF+.87),(.18,.26,.10),'quilt#c9c2ae',.02,2); CB.box((-1.46,-3.91,CF+.845),(.21,.15,.012),'PLAIN_d8d2bc_.8_0',.002,1)
    with CB.at(.93,-5.12,CF+.62): extinguisher(CB)
    CB.box((.985,-4.72,CF+1.25),(.05,.20,.26),'console',.01,1); CB.box((.955,-4.72,CF+1.30),(.012,.12,.07),'EMIT_9fd08a_1.6'); CB.tube([(.96,-4.67,CF+1.14),(.92,-4.64,CF+.98),(.93,-4.62,CF+.86),(.955,-4.66,CF+.94)],.008,'rubber',6,smoothn=4)
    CB.torus((.975,-3.05,CF+.60),.15,.028,'rubber',28,8,axis='x'); CB.torus((.96,-3.05,CF+.60),.115,.026,'rubber',28,8,axis='x'); CB.cyl((.99,-3.05,CF+.60),.05,.05,'steel',14,'x')
    for x0,z0 in((-1.63,2.25),(1.03,2.36)): CB.box((x0,-z0,zc),(.10,.05,H),'rubber',.015,2)
# the seal: pleated cloth from the edge of the cab to the hull, with an inflated lip that follows the hull
HX=[-.8,-.6,-.4,-.2,0,.2,.4,.6,.8,1.0,1.2,1.4]; HT={-32.3:[2.29,2.69,2.84,2.89,2.89,2.89,2.88,2.85,2.78,2.65,2.41,1.94],-31.6:[2.29,2.65,2.79,2.83,2.84,2.83,2.82,2.80,2.74,2.62,2.42,2.05],-31.2:[2.27,2.62,2.76,2.80,2.80,2.80,2.79,2.77,2.71,2.61,2.43,2.10],-30.6:[2.23,2.58,2.70,2.74,2.75,2.74,2.74,2.71,2.66,2.57,2.40,2.12],-30.1:[2.19,2.53,2.65,2.69,2.70,2.70,2.69,2.67,2.62,2.53,2.38,2.11]}
def hull(x,z): ks=sorted(HT); r=[float(np.interp(x,HX,HT[k])) for k in ks]; e=max(0,-.8-x)*3.6+max(0,x-1.4)*3.4; return float(np.interp(ZG+z,ks,r))-e
LYH=[-.86,-.72,-.48,0,.5,.92,1.2,1.45]; ED=[(l,a,h) for (l,a),h in zip(FE,LYH)]
def ed(u): i=u*(len(ED)-1); xs=range(len(ED)); return [float(np.interp(i,xs,[e[k] for e in ED])) for k in range(3)]
SL=Part('A_seal',origin=AO); Z0_,Z1_=CF+.005,CT-.085; CL='PLAIN_4a4740_.85_0'
with SL.at(0,HZ,LZ), SL.at(0,0,0,rz=DL):
    for z,dn in((Z0_,-1),(Z1_,1)):
        for bk in(0,1): SL.grid(lambda u,v,z=z,dn=dn,bk=bk:(lambda e:(e[0]+(e[2]-e[0])*v,-(e[1]+(hull(e[2],z)+.045-e[1])*v),z+bk*.006+dn*.018*(1-math.cos(v*2*pi*4))/2))(ed(u)),40,24,CL,flip=bk==1)
    for u0 in(0.,1.):
        for bk in(0,1): SL.grid(lambda u,v,e=ed(u0),sg=(1 if u0 else -1),bk=bk:(lambda z:(e[0]+(e[2]-e[0])*v+bk*.006+.02*math.sin(v*2*pi*4)*sg,-(e[1]+(hull(e[2],z)+.045-e[1])*v),z))(Z0_+(Z1_-Z0_)*u),10,24,CL,flip=bk==1)
    lip=[(ed(i/24)[2],Z0_-.01) for i in range(25)]+[(ED[-1][2]+.03,Z0_+(Z1_-Z0_)*(i+1)/9) for i in range(8)]+[(ed(1-i/24)[2],Z1_+.01) for i in range(25)]+[(ED[0][2]-.03,Z1_-(Z1_-Z0_)*(i+1)/9) for i in range(8)]
    SL.tube([(x,-(hull(x,z)+.055),z) for x,z in lip],.052,'rubber',12,closed=True)
for s in(-1,1): F.box((s*1.10,CY-9.12,ZG-.62),(.12,.36,.96),YL,.02,2); F.box((s*1.10,CY-9.7,ZG-.35),(.12,1.0,.30),YL,.02,2)
UM=[]
for i,(z,a) in enumerate(((-42,2.4),(-51,.7),(-64,3.9))):
    u_=Part(f'A_umb_{i}',origin=((RS-.4)*math.cos(a),CY+(RS-.4)*math.sin(a),z),rot=(0,0,a+pi)); q=RS-.4-R-.15; u_.box((q/2,0,0),(q,.7,.5),'paint#c7a02c',.03,2); [u_.tube([(.4+k*1.2,s*.36,-.25),(1.0+k*1.2,s*.36,.25)],.03,'darkmetal',6) for k in range(6) for s in(-1,1)]; u_.box((q-.1,0,.1),(.35,1.1,1.2),'darkmetal',.05,2); [u_.tube([(.2,y,.35),(q*.5,y,.18-.2),(q,y,.4)],.08,m,10,smoothn=6) for y,m in((-.2,'rubber'),(.02,'steel'),(.24,'PLAIN_3f6a8a_.4_0'))]; UM.append(u_)
LD=[]; GL=ZT+1.0; TL=.62 # GL: level of the ground round the mouth. Each half lid rides on bogies above a concrete apron
for s,n in((-1,'l'),(1,'r')):
    q=Part('A_lid_'+n,origin=(0,CY,GL+.16)); arc=lambda u,r=11.9:(s*r*math.sin(u*pi),r*math.cos(u*pi))
    with q.look((0,0,40)): q.grid(lambda u,v:(*arc(u,11.9*v),TL),40,5,'rustmetal',smooth=False)
    with q.look((0,0,-40)): q.grid(lambda u,v:(*arc(u,11.9*v),0),40,5,'darkmetal',smooth=False)
    with q.look(lambda c:(c[0]*3,c[1]*3,c[2])): q.grid(lambda u,v:(*arc(u),TL*v),48,1,'PLAIN_b98c34_.7_0')
    for i in range(24): # hazard bars round the rim
        a=(i+.5)/24; x,y=arc(a,11.93); q.box((x,y,TL/2),(.02,.5,TL*.96),'PLAIN_1c1b19_.7_0',0,rot=(.5,0,math.atan2(y,x)))
    for x in(1,3.4,5.8,8.2,10.4): w=2*math.sqrt(max(.1,11.6**2-x*x)); q.box((s*x,0,TL+.09),(.3,w,.2),'paint#59635a',.03,1); [q.box((s*x,y,TL+.02),(.62,.5,.06),'steel',.01,1) for y in(-w/2+.4,0,w/2-.4)]
    for y in(-8,-4,4,8): q.box((s*5.4,y,TL+.05),(9.4 if abs(y)<6 else 5.6,.18,.12),'paint#59635a',.02,1)
    q.box((s*.05,0,TL/2),(.12,23.6,TL),'steel'); q.box((s*.02,0,TL*.5),(.05,23.6,TL*.6),'rubber',.01,1)
    for w in(-1,1): # bogies: one under each end of the straight edge, one under the rim, and a drive motor
        q.box((s*1.5,w*12.05,.3),(2.6,.5,.34),'paint#c7a02c',.04,2); [q.cyl((s*(.6+k*.9),w*12.35,.08),.19,.12,'darkmetal',18,'y',.02) for k in range(3)]; q.box((s*1.6,w*11.75,.5),(.9,.6,.4),'paint#59635a',.05,2)
        x=10.05; q.box((s*x,w*6,.14),(1.5,.4,.3),'paint#c7a02c',.03,2); [q.cyl((s*(x-.4+k*.8),w*6,.08),.19,.12,'darkmetal',18,'y',.02) for k in range(2)]
        for k in range(3): q.tube([(s*(6.6+k*.42),w*(9.75-k*.33)+w*.18,-.02+0*k),(s*(6.6+k*.42),w*(9.75-k*.33)+w*.18,.0)],.01,'steel',4) if 0 else None
    q.cyl((s*4.6,0,TL+.26),.42,.36,'paint#8f9a90',24,'z',.04); q.torus((s*4.6,0,TL+.46),.26,.025,'paint#c7a02c',20,6); q.box((s*11.2,0,TL+.32),(.18,.18,.3),'EMIT_ffb040_3',.04,2); LD.append(q)
X=Part('X_apron'); HX,HY,RM=25.8,14.4,11.32; AN=sorted([i*2*pi/96 for i in range(96)]+[a%(2*pi) for a in(math.atan2(HY,HX),math.atan2(HY,-HX),math.atan2(-HY,-HX),math.atan2(-HY,HX))])
def rim(i,k=1.): a=AN[int(i)%len(AN)]; c,s_=math.cos(a),math.sin(a); t=min(HX/max(1e-9,abs(c)),HY/max(1e-9,abs(s_))); return (RM*c+(t*c-RM*c)*k,RM*s_+(t*s_-RM*s_)*k)
with X.at(0,CY,0):
    N_=len(AN)
    with X.look((0,0,400)): X.grid(lambda u,v:(*rim(round(u*N_),v),GL+.09),N_,3,'concrete',smooth=False)
    with X.look(lambda c:(c[0]*4,c[1]*4,c[2])): X.grid(lambda u,v:(*rim(round(u*N_)),GL+.09-1.6*v),N_,1,'concrete',smooth=False)
    with X.look(lambda c:(0,0,c[2])): X.grid(lambda u,v:(RM*math.cos(u*2*pi),RM*math.sin(u*2*pi),GL+.09-(1.25)*v),96,1,'concrete#9a958a',closed_u=True)
    X.torus((0,0,GL+.09),RM,.045,'paint#c7a02c',96,6)
    for s in(-1,1):
        X.box((0,s*12.35,GL+.10),(32.6,.14,.1),'steel',.01,1); X.box((0,s*12.35,GL+.095),(32.6,.5,.03),'darkmetal',.005,1)
        for t in(-1,1): X.box((t*17.55,s*6,GL+.10),(15.5,.14,.1),'steel',.01,1); X.box((t*17.55,s*6,GL+.095),(15.5,.5,.03),'darkmetal',.005,1); X.box((t*25.35,s*6,GL+.3),(.3,.9,.44),'PLAIN_c08a2a_.6_0',.04,2); X.box((t*16.25,s*12.35,GL+.3),(.3,.9,.44),'PLAIN_c08a2a_.6_0',.04,2)
    P_=[(x,s*13.9) for x in(-24.8,-18.6,-12.4,-6.2,0,6.2,12.4,18.6,24.8) for s in(-1,1)]+[(s*25.3,y) for y in(-10,0,10) for s in(-1,1)]
    for i,(x,y) in enumerate(P_): X.cyl((x,y,GL+.55),.11,1.0,'PLAIN_c08a2a_.6_0',18,bev=.02); X.cyl((x,y,GL+.8),.113,.12,'PLAIN_1c1b19_.7_0',18); (X.lathe([(0,.16),(.06,.13),(.075,.05),(.075,0)],'EMIT_ffb040_3',14,c=(x,y,GL+1.05)) if i%2==0 else None)
    for s in(-1,1): X.box((s*19.5,s*13.2,GL+.75),(.9,.5,1.35),'cabin#8c9087',.03,2); X.box((s*19.5,s*12.93,GL+1.05),(.5,.02,.3),'PLAIN_2b2f2e_.25_0',.004,1)
sb=[q.build() for q in PARTS]; sf=[q.build() for q in FURN]; mv=[AR.build(),CB.build(),SL.build()]+[q.build() for q in UM+LD]+[X.build()]
for n,l in dict(rocket=(0,CY,-72.55),hatch=(-.32,CY-2.95,ZG+1.2),armend=(0,CY-6.2,ZG+DZ+.02)).items(): empty('P_'+n,l)
MOVES.update(('A_arm','A_cab','A_seal')); build_cols('COL_silo')
if arg('bake'): bake_ao(rocket,12,1.6); bake_ao(mv,10,1.4); [setattr(o,'hide_render',True) for o in rocket+mv[2:]]; bake_lit(sb,sf,'silo',1536,(('lamp',0.0,True),),samples=32,vsamples=40)
if arg('shot'):
    bpy.data.objects['COL_silo'].hide_render=True
    for o in rocket: o.location=(0,CY,-72.55)
    render(SCR+'/r0.jpg',(-7.5,CY-6.5,-30.3),(1,CY,-40),17,(500,560),20,sky_e=0,sun_e=0,expo=.4); render(SCR+'/r1.jpg',(24,CY-34,-52),(0,CY,-54),30,(400,560),8,sky_e=1) if 0 else None
    for o in rocket: o.location=(0,0,0)
export('silo')
