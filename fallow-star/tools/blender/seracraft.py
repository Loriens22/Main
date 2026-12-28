"""PETREL, the research craft of Serenara: a slender hull on foils under two masts of stacked wing sails. She sails the sea, lifts out of it, and on the far side of the door the vanes under her hull carry her over the cloud.
Bow towards -y, z = 0 the water line at rest, x to starboard... seen from behind.   python seracraft.py [noexp] [shot VIEW ...]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import seradeck_kit as D
from seradeck_kit import *
HU='satin#26343f'; HU2='paint#e8e2d2'; BRZ=BR; SAIL='PLAIN_1b2735_.55_.15'; SPAR='PLAIN_2a2e33_.38_.75'; DEC='planks#b08a62'; TRIM='wood#7a4c2c'; WARM='EMIT_ffb868_7'; STAR='EMIT_dff6ff_26'; VAN='EMIT_8fe6ff_3'; CUS='cloth#8a3f2e'
L=17.2; BOW,STE=-8.9,7.6
def sect(y):
    """half section of the hull at y: list of (x,z) from the keel to the sheer"""
    t=(y-BOW)/(STE-BOW); t=min(max(t,0),1); w=1.62*min(1,(max(t,0)*2.15)**.72)*(1-.20*max(0,(t-.62)/.38)**1.6); sh=1.22+.62*(1-t)**2.2+.20*max(0,(t-.72)/.28)**1.7; k=-.82+.86*max(0,(.20-t)/.20)**1.8+.40*max(0,(t-.70)/.30)**1.5
    P=[]
    for i in range(15):
        a=i/14; q=a**.80; x=w*(sin(q*pi/2)**.72)*(1+.05*a*a); z=k+(sh-k)*(a**1.55*.92+.08*a); P.append((x,z))
    return P
def hull():
    p=P0('C_hull'); n=58; Y=[BOW+(STE-BOW)*(i/(n-1))**1.0 for i in range(n)]; S=[sect(y) for y in Y]
    def lay(a,b,o,m,tile=2.):
        for s in(-1,1):
            c=len(p.bm.faces); p.grid(lambda u,v:(s*(S[int(round(u*(n-1)))][a+int(round(v*(b-a)))][0]+o),Y[int(round(u*(n-1)))]+0,S[int(round(u*(n-1)))][a+int(round(v*(b-a)))][1]),n,b-a+1,m,flip=(s>0),tile=tile); p.bm.faces.ensure_lookup_table(); F=p.bm.faces.layers.int.get('fix')
            for f in range(c,len(p.bm.faces)): p.bm.faces[f][F]=1
    lay(0,8,0,'verdigris#6fb0a6',3); lay(8,9,.004,ORN); lay(9,14,0,HU)
    # stern board with a warm window, name, lanterns
    P=S[-1]; m=len(P); p.grid(lambda u,v:((2*u-1)*P[int(round(v*(m-1)))][0],STE+.10*v,P[int(round(v*(m-1)))][1]),9,m,HU,smooth=False)
    for s in(-1,0,1): p.box((s*.72,STE+.105,.72),(.50,.05,.40),BRZ,.02,2); p.box((s*.72,STE+.125,.72),(.42,.03,.32),WARM,.01); p.box((s*.72,STE+.15,.72),(.018,.02,.34),BRZ,0); p.box((s*.72,STE+.15,.72),(.44,.02,.018),BRZ,0)
    p.box((0,STE+.10,.33),(1.5,.03,.20),HU2,.01); p.box((0,STE+.118,.33),(1.4,.003,.17),'DECAL_PETREL',0,uvr=(0,0,1,1),face='+y')
    # rub rail, cap rail, stanchions with wires
    for s in(-1,1):
        E=[(s*(S[i][14][0]+.02),Y[i],S[i][14][1]) for i in range(0,n)]; p.tube(E,.055,TRIM,10); p.tube([(x+s*.02,y,z-.30) for x,y,z in E[1:]],.030,BRZ,8)
        T=E[7:-1:6]; p.tube([(x-s*.09,y,z+.66) for x,y,z in E[6:]],.011,ST,6); p.tube([(x-s*.09,y,z+.36) for x,y,z in E[6:]],.007,ST,6)
        for x,y,z in T: p.tube([(x-s*.09,y,z),(x-s*.09,y,z+.68)],.014,ST,8); p.lathe([(0,0),(.022,.0),(.022,.02),(0,.03)],BRZ,10,c=(x-s*.09,y,z+.67))
        for a,b in zip(E[4:-1:5],E[9::5]): c=[(a[k]+b[k])/2 for k in range(3)]; d=hypot(b[0]-a[0],b[1]-a[1]); p.colbox((c[0]-s*.05,c[1],c[2]+.28),(.10,d+.05,.9),(0,0,atan2(b[1]-a[1],b[0]-a[0])-pi/2))
    p.tube([(-.05,BOW+.10,1.80),(0,BOW-.02,1.86),(0,BOW-1.9,2.16)],.060,TRIM,12); p.lathe([(0,0),(.09,.02),(.10,.10),(.05,.16),(0,.17)],STAR,18,c=(0,BOW-1.9,2.16)); p.tube([(0,BOW-1.85,2.13),(0,BOW+.10,.2)],.010,ST,6); [p.tube([(0,BOW-1.6,2.10),(s*.9,BOW+2.3,1.72)],.008,ST,6) for s in(-1,1)]
    return p,S,Y,n
def deckz(y): # height of the deck
    return sect(y)[14][1]-.20
def top():
    p=P0('C_deck'); n=60; Y=[BOW+.5+(STE-.02-BOW-.5)*i/(n-1) for i in range(n)]; W=lambda y:sect(y)[14][0]-.05
    CK0,CK1=3.05,6.7; CW=1.05 # the cockpit: a well one stands in
    # planks: strips along the ship, cut out where the well is
    for k in range(-9,9):
        x0,x1=k*.17+.006,(k+1)*.17-.006
        for a,b in zip(Y,Y[1:]):
            ym=(a+b)/2
            if CK0<ym<CK1 and abs((x0+x1)/2)<CW: continue
            w=W(ym)
            if min(abs(x0),abs(x1))>w-.02: continue
            X0,X1=max(-w,min(w,x0)),max(-w,min(w,x1)); f=lambda x,y:deckz(y)+.05*(1-(x/1.7)**2); p.grid(lambda u,v:(X0+(X1-X0)*u,a+(b-a)*v,f(X0+(X1-X0)*u,a+(b-a)*v)),2,2,DEC,smooth=False)
    p.grid(lambda u,v:((2*u-1)*W(Y[int(round(v*(n-1)))]),Y[int(round(v*(n-1)))],deckz(Y[int(round(v*(n-1)))])-.01 if not(CK0-.05<Y[int(round(v*(n-1)))]<CK1+.05) else deckz(Y[int(round(v*(n-1)))])-.01),2,n,BK) if False else None
    for i in range(0,n-4,4): a,b=Y[i],Y[i+4]; ym=(a+b)/2; (ym<CK0 or ym>CK1) and p.colbox((0,ym,deckz(ym)-.10),(2*W(ym)+.1,b-a+.02,.24))
    for s in(-1,1): p.colbox((s*1.33,(CK0+CK1)/2,deckz(4.9)-.10),(.60,CK1-CK0+.2,.24))
    # the well
    zf=.42; zd=deckz(4.9); p.box((0,(CK0+CK1)/2,zf-.02),(2*CW,CK1-CK0,.04),DEC,0); p.colbox((0,(CK0+CK1)/2,zf-.10),(2*CW+.1,CK1-CK0+.1,.2))
    for s in(-1,1): p.box((s*CW,(CK0+CK1)/2,(zf+zd)/2+.05),(.05,CK1-CK0,zd-zf+.22),HU2,.012,2); p.box((s*CW,(CK0+CK1)/2,zd+.17),(.10,CK1-CK0+.1,.05),TRIM,.015,2)
    p.box((0,CK0,(zf+zd)/2+.05),(2*CW,.05,zd-zf+.22),HU2,.012,2); p.box((0,CK1,(zf+zd)/2+.05),(2*CW,.05,zd-zf+.22),HU2,.012,2); p.box((0,CK1,zd+.17),(2*CW+.1,.10,.05),TRIM,.015,2)
    for s in(-1,1): p.box((s*.80,4.9,zf+.21),(.44,2.6,.42),HU2,.015,2); p.box((s*.80,4.9,zf+.46),(.42,2.55,.09),CUS,.035,4); p.colbox((s*.80,4.9,zf+.24),(.44,2.6,.50))
    # helm: a seat across the stern end, wheel, binnacle with two screens
    p.box((0,6.35,zf+.22),(.95,.50,.44),HU2,.015,2); p.box((0,6.35,zf+.49),(.92,.48,.11),CUS,.04,4); p.box((0,6.60,zf+.85),(.92,.11,.62),CUS,.045,4,rot=(-.10,0,0)); p.colbox((0,6.40,zf+.28),(.95,.55,.56)); p.colbox((0,6.62,zf+.85),(.95,.12,.7))
    p.box((0,5.30,zf+.42),(.34,.26,.84),HU2,.03,3); p.box((0,5.27,zf+.93),(.78,.16,.34),TRIM,.03,3,rot=(-.35,0,0)); 
    for s,k in((-.19,'SCR_shelm'),(.19,'SCR_schart')): p.at(s,5.36,zf+.96,rx=-.35); p.box((0,0,0),(.33,.03,.25),BK,.006); p.box((0,.0165,0),(.30,.002,.22),k,0,uvr=(0,0,1,1),face='+y'); p.at()
    p.cyl((0,5.26,zf+1.17),.085,.07,BRZ,28,rot=(-.35,0,0)); p.lathe([(.075,0),(.06,.035),(.03,.055),(0,.06)],'GLASS_clear',24,c=(0,5.26,zf+1.20)); p.colbox((0,5.30,zf+.5),(.5,.35,1.0))
    # the cabin top: low, with a row of warm lights
    def cab(o,u,v): # u round, v up
        a=2*pi*u; ex=.42; c,s=cos(a),sin(a); X=(1.12-.16*v+o)*abs(c)**ex*(1 if c>0 else -1); Yc=(2.35-.22*v+o)*abs(s)**ex*(1 if s>0 else -1); y=.55+Yc; return (X,y,deckz(y)*0+1.16+.02+.62*v)
    c0=len(p.bm.faces); p.grid(lambda u,v:cab(0,u,v),65,6,HU2,flip=False); p.grid(lambda u,v:(cab(0,u,1)[0]*(1-v),.55+(cab(0,u,1)[1]-.55)*(1-v),1.80+.10*(1-(1-v)**2)),65,6,HU2,flip=False); p.tube([cab(.015,i/64,1) for i in range(64)],.035,TRIM,8,closed=True); p.colbox((0,.55,1.48),(2.1,4.5,.72))
    for s in(-1,1):
        for y in(-.95,-.20,.55,1.30,2.05): p.torus((s*1.075,y,1.47),.145,.024,BRZ,28,8,'x'); p.cyl((s*1.072,y,1.47),.135,.02,WARM,28,'x')
    p.box((0,2.62,1.36),(.72,.05,.80),TRIM,.012,2,rot=(.05,0,0)); p.box((0,2.655,1.50),(.40,.02,.30),WARM,.01,rot=(.05,0,0)); p.box((0,.9,1.915),(.62,.74,.05),TRIM,.02,2); p.box((0,.9,1.945),(.50,.62,.012),'GLASS_dark',0); 
    # mooring gear, hatches, ropes, life raft, hydrophone reel
    for x,y in((-1.2,-3.4),(1.2,-3.4),(-1.32,2.4),(1.32,2.4),(-1.05,7.05),(1.05,7.05)):
        p.at(x,y,deckz(y)+.03); p.box((0,0,.01),(.10,.24,.02),BRZ,.006); p.tube([(0,-.17,.12),(0,-.05,.105),(0,.05,.105),(0,.17,.12)],.020,BRZ,10,smoothn=2); [p.tube([(0,q,.01),(0,q,.105)],.018,BRZ,8) for q in(-.05,.05)]; p.at()
    p.at(0,-4.6,deckz(-4.6)+.05); p.box((0,0,.04),(.78,.78,.08),TRIM,.02,2); p.box((0,0,.085),(.62,.62,.015),'GLASS_dark',0); p.at(); p.at(0,-6.6,deckz(-6.6)+.05); p.cyl((0,0,.16),.13,.32,BRZ,24); p.torus((0,0,.10),.15,.03,'cloth#c9b183',24,8); p.torus((0,0,.17),.15,.03,'cloth#c9b183',24,8); p.at()
    [p.torus((.95,-2.6,deckz(-2.6)+.09+k*.045),.24-.01*k,.022,'cloth#c9b183',26,8) for k in range(4)]; p.cyl((-.95,-2.4,deckz(-2.4)+.22),.22,.70,HU2,24,'y'); [p.torus((-.95,-2.4+q,deckz(-2.4)+.22),.225,.012,DM,24,6,'y') for q in(-.2,.2)]
    for s in(-1,1): p.box((s*1.30,-1.2,deckz(-1.2)+.30),(.04,.18,.14),DM,.01); p.box((s*1.325,-1.2,deckz(-1.2)+.30),(.02,.14,.10),GRNL if s<0 else REDL,.006) # side lights: looking forward (-y) starboard is -x
    lifering(p,(0,7.40,1.66)); return p
def wheel():
    p=P0('C_wheel',(0,5.47,1.18)); p.torus((0,0,0),.30,.018,TRIM,40,10,'y'); p.torus((0,0,0),.24,.010,BRZ,40,8,'y'); p.cyl((0,0,0),.05,.08,BRZ,20,'y')
    for i in range(8): a=2*pi*i/8; p.tube([(.04*cos(a),0,.04*sin(a)),(.31*cos(a),0,.31*sin(a))],.010,TRIM,8); p.lathe([(0,0),(.012,.0),(.017,.05),(.010,.09),(0,.095)],TRIM,12,rot=(0,pi/2-a,0),c=(.32*cos(a),0,.32*sin(a)))
    return p
def mast(n,y,H,W,rows):
    """a free standing spar that turns with everything on it: curved panels, each a little narrower than the one below"""
    z0=deckz(y); p=P0(n,(0,y,z0)); p.lathe([(.17,-.15),(.17,.2),(.135,.6),(.115,H*.5),(.06,H),(0,H+.02)],SPAR,24); p.lathe([(.26,-.02),(.26,.05),(.19,.09),(.18,.2)],BRZ,28)
    z=1.55; h=(H-1.55-.5)/rows
    for k in range(rows):
        w0=W*(1-.50*(k/rows)); w1=W*(1-.50*((k+1)/rows))*1.02; za,zb=z+k*h+.10,z+(k+1)*h-.06; cam=.30*w0/W
        def f(u,v,o=0.): s=2*u-1; w=w0+(w1-w0)*v; x=s*w*(1+.03*sin(v*pi)); y_=-(cam*(1-s*s)*(1-.35*v))*1.0+.05+o; return (x,y_,za+(zb-za)*v-.10*(1-v)*(1-s*s)*-.9*(k>0)*0+.07*(1-abs(s)**3)*(1-v))
        c0=len(p.bm.faces); p.grid(lambda u,v:f(u,v,-.022),29,9,SAIL,flip=False,tile=2); p.grid(lambda u,v:f(u,v,.022),29,9,SAIL,flip=True,tile=2); p.bm.faces.ensure_lookup_table(); F=p.bm.faces.layers.int.get('fix')
        for i in range(c0,len(p.bm.faces)): p.bm.faces[i][F]=1
        for v in(0,1): p.tube([f(i/28,v) for i in range(29)],.040 if v else .032,SPAR,10)
        for u in(0,1): p.tube([f(u,j/8) for j in range(9)],.026,BRZ,8)
        for u in(.14,.32,.5,.68,.86): p.tube([tuple(q+(-.034 if i==1 else 0) for i,q in enumerate(f(u,j/8))) for j in range(9)],.013,SPAR,6)
        for v in(.18,.82): p.box((0,.02,za+(zb-za)*v),(.34,.16,.10),BRZ,.02,2)
        # small lights along the yard
        for s in(-1,1): p.box((s*w1*1.0,.05,zb),(.10,.07,.07),HU2,.012); p.box((s*w1*1.0,.09,zb),(.06,.012,.045),WARM if k%2 else HU2,0)
    if n.endswith('1'): p.lathe([(.05,0),(.09,.03),(.10,.10),(.09,.20),(.03,.26),(0,.27)],STAR,24,c=(0,0,H+.04)); [p.tube([(.10*cos(a),.10*sin(a),H+.03),(.115*cos(a),.115*sin(a),H+.17),(.0,.0,H+.36)],.008,BRZ,6) for a in(0,pi/2,pi,3*pi/2)]; p.tube([(0,0,H+.3),(0,0,H+1.0)],.007,ST,6)
    else: p.box((0,0,H+.08),(.10,.10,.08),DM,.01); p.tube([(0,0,H),(0,0,H+.7)],.006,ST,6); p.box((.0,.22,H+.45),(.01,.40,.14),'cloth#e0641e',0)
    return p
def foils():
    a=P0('C_foil1',(0,-2.6,-.55)); b=P0('C_foil2',(0,5.6,-.45))
    def wing(p,x0,x1,y,z,c0,c1,dih): # a lifting section, both sides
        def f(u,v,s): 
            t=v; x=x0+(x1-x0)*t; c=c0+(c1-c0)*t; q=u*2-1; e=abs(q); th=.11*c*(sin(pi*min(1,(1-e)*1.0))**.6 if e<1 else 0); yy=y+(e-.35)*c+.35*c1*t*.0+t*t*.42; return (s*x,yy,z+dih*t+(th/2 if q>0 else -th/2))
        for s in(-1,1): p.grid(lambda u,v:f(u,v,s),25,17,'PLAIN_30363c_.28_.6',flip=s>0)
    for p,sp,ln in((a,2.5,1.75),(b,1.7,1.65)):
        for s in(-1,1): p.box((s*.9,.0,-ln/2),(.055,.36,ln),'PLAIN_30363c_.28_.6',.02,3,rot=(0,s*-.10,0))
        wing(p,0,sp,-.1,-ln,.52,.20,.16); [p.lathe([(0,-.55),(.07,-.40),(.095,-.1),(.08,.25),(0,.55)],BRZ,20,'y',c=(s*.95,.02,-ln+.05)) for s in(-1,1)]
    r_=P0('C_rudder',(0,7.55,.1)); r_.box((0,.06,-.72),(.05,.42,1.65),'PLAIN_30363c_.28_.6',.02,3); r_.box((0,.0,.12),(.12,.18,.20),BRZ,.03,2); return a,b
def vanes():
    """fold out from under the hull where there is no water: they stand on the field"""
    for s,n in((-1,'C_vaneL'),(1,'C_vaneR')):
        p=P0(n,(s*1.12,.6,-.10))
        for k in range(4):
            y=-3.6+k*2.35; q=lambda u,v,o=0:(s*(.10+2.35*v),y+(u-.5)*(1.75-.85*v)+.55*v*v,.0-.34*v*v+o+.05*sin(pi*u)*(1-v*.6)); p.grid(lambda u,v:q(u,v,.018),9,13,HU2,flip=s<0); p.grid(lambda u,v:q(u,v,-.018),9,13,HU,flip=s>0); p.tube([q(0,i/12) for i in range(13)]+[q(1,1-i/12) for i in range(13)],.020,BRZ,8); [p.tube([q(u,i/12,-.03) for i in range(1,12)],.016,VAN,6) for u in(.28,.5,.72)]; p.cyl(q(.5,0),.06,1.3,DM,16,'y')
    return
def plank():
    p=P0('C_plank',(0,0,0)); p.box((0,0,0),(.62,2.6,.05),DEC,.01); [p.box((0,-1.2+i*.3,.035),(.56,.03,.02),TRIM,0) for i in range(9)]; [p.box((s*.31,0,.0),(.03,2.6,.09),BRZ,.006) for s in(-1,1)]; return p
hull(); top(); wheel(); mast('C_mast1',-1.55-.95,13.4,3.05,4); mast('C_mast2',3.0-.18-.35,11.0,2.55,3); foils(); vanes(); plank()
VIEW=dict(aft=((3.6,24,4.6),(0,0,5.6),34),bow=((-14,-19,5.),(0,-1,5.4),34),side=((-27,0,5.2),(0,0,5.4),36),helm=((0,7.0,2.15),(0,-2,2.05),17),deck=((-5.2,10.5,5.),(0,2.5,1.2),30),under=((-9,8,-4.6),(0,1,-.2),28))
finish(dict(),'C_','COL_craft'); shoot(VIEW,'sc',False)
if not arg('noexp'): bake_ao([o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('COL')],16,1.4); export('seracraft')
