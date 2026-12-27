"""Everything tray nine needs: the potting bench on Loam with its cradle and growing lamp, the seed vault (206 drawers and one plate), and the row at Harrow End that was kept turned over and empty.
python nine.py [shot] [noexp]"""
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit as K_
from math import sin,cos,pi,hypot,atan2,sqrt
from mathutils import noise as ns
reset(); random.seed(9)
ST='steel'; DM='darkmetal'; BK='PLAIN_17191b_.45_0'; WH='PLAIN_d9dcd8_.42_0'; GN='paint#5f7168'; GD='paint#46544d'; BR='PLAIN_b88a3e_.30_.9'; CA='PLAIN_e9e2cc_.8_0'; WO='planks#a98456'; TC='PLAIN_a65c3c_.82_0'; TC2='PLAIN_8f4c32_.86_0'; ZN='PLAIN_8d9698_.38_.8'; TW='hemp'; SO='soil#7a5a40'; LA='EMIT_fff0de_4'
def bolt(p,c,r=.006,ax='z',m=ST): p.cyl(c,r,r*.9,m,6,ax)
def cable(p,a,b,sag,r,m=BK,n=10,k=6): a,b=V(a),V(b); p.tube([a.lerp(b,i/n)-V((0,0,sag*4*(i/n)*(1-i/n))) for i in range(n+1)],r,m,k)
def pot(p,c,r,h,m,soil=False):
    p.lathe([(0,0),(r*.68,0),(r*.70,.004),(r*.94,h*.74),(r*1.07,h*.745),(r*1.09,h*.76),(r*1.09,h-.004),(r*1.06,h),(r*.98,h),(r*.95,h*.94),(r*.66,.010),(0,.010)],m,28,c=c)
    if soil: p.lathe([(0,h*.86),(r*.5,h*.88),(r*.955,h*.85)],SO,20,c=c)
# ---------------------------------------------------------------- potting bench. origin: floor under its middle, front towards -y
def bench():
    p=Part('BENCH'); W,D,H=1.34,.62,.88; X,Y=W/2-.03,D/2-.03
    for sx in(-1,1):
        for sy in(-1,1):
            p.box((sx*X,sy*Y,H/2-.02),(.042,.042,H-.06),GN,.004,2); p.cyl((sx*X,sy*Y,.028),.009,.05,ST,12); p.lathe([(0,0),(.028,0),(.030,.004),(.024,.012),(.010,.016),(0,.016)],BK,20,c=(sx*X,sy*Y,0)); p.cyl((sx*X,sy*Y,.044),.015,.010,ST,6)
            for z in(.27,.80): bolt(p,(sx*X,sy*(Y+.0225),z),.007,'y'); bolt(p,(sx*(X+.0225),sy*Y,z),.007,'x')
    for z,h in((H-.045,.05),(.28,.036)):
        for sy in(-1,1): p.box((0,sy*Y,z),(W-.10,.030,h),GN,.003,2)
        for sx in(-1,1): p.box((sx*X,0,z),(.030,D-.10,h),GN,.003,2)
    for s in(-1,1): p.tube([(s*(X-.03),Y+.004,.32),(-s*(X-.03),Y+.004,.79)],.006,ST,8)
    p.cyl((0,Y+.004,.555),.017,.012,DM,16,'y'); bolt(p,(0,Y+.014,.555),.007,'y')
    # top: slats, with an opening in the middle that the cradle sits in
    n=9; pit=D/n; cw,cd=.448,.330
    for i in range(n):
        y=-D/2+pit*(i+.5); inside=abs(y)<cd/2+.012
        for a,b in (((-W/2,-cw/2-.012),(cw/2+.012,W/2)) if inside else ((-W/2,W/2),)):
            p.box(((a+b)/2,y,H-.009+random.uniform(-.0008,.0008)),(b-a,pit-.007,.022),WO,.003,2); [bolt(p,(x,y,H+.0022),.0046) for x in((a+.03,b-.03) if b-a<1 else (a+.03,b-.03,-.24,.24))]
    for i in range(8): p.box((-W/2+.09+(W-.18)*i/7,0,.303),(.115,D-.09,.014),WO,.002,1)
    # cradle: a steel frame, corner stops lined with felt, mesh floor, a gauge in front
    for s in(-1,1):
        p.box((s*(cw/2+.004),0,H+.004),(.014,cd+.022,.036),ST,.002,2); p.box((0,s*(cd/2+.004),H+.004),(cw+.022,.014,.036),ST,.002,2)
    for i in range(19): p.box((-cw/2+cw*i/18,0,H-.006),(.0035,cd,.005),ST)
    for i in range(14): p.box((0,-cd/2+cd*i/13,H-.003),(cw,.0035,.004),ST)
    for sx in(-1,1):
        for sy in(-1,1):
            p.box((sx*(cw/2-.007),sy*(cd/2-.030),H+.028),(.006,.052,.046),BR,.002,2); p.box((sx*(cw/2-.030),sy*(cd/2-.007),H+.028),(.052,.006,.046),BR,.002,2)
    p.box((0,-D/2-.006,H-.045),(.30,.008,.062),WH,.003,2); p.box((0,-D/2-.0105,H-.045),(.27,.0015,.046),'DECAL_TRAY 9',0,uvr=(0,0,1,1),face='-y'); [bolt(p,(s*.139,-D/2-.011,H-.045),.0045,'y') for s in(-1,1)]
    # posts and growing lamp
    for s in(-1,1):
        p.box((s*X,Y,H+.38),(.026,.026,.76),GN,.003,2); p.tube([(s*X,Y,H+.74),(s*X,Y-.02,H+.79),(s*X,Y-.10,H+.815),(s*X,.02,H+.815)],.011,ST,12); p.cyl((s*X,.02,H+.80),.018,.034,DM,16); p.cyl((s*X,.02,H+.78),.0045,.09,ST,8); p.box((s*X,Y,H+.764),(.034,.034,.012),BK,.003,1)
    zl=H+.735; p.box((0,.02,zl+.024),(1.30,.170,.020),WH,.008,3); p.box((0,.02,zl+.044),(1.10,.075,.026),GD,.006,2)
    for s in(-1,1): p.box((0,.02+s*.082,zl),(1.30,.006,.052),WH,.002,2,rot=(s*.34,0,0)); p.box((s*.648,.02,zl+.002),(.006,.166,.056),WH,.002,1)
    for k in(-1,0,1):
        p.cyl((0,.02+k*.046,zl-.002),.0105,1.20,LA,14,'x'); [p.cyl((s*.612,.02+k*.046,zl-.002),.013,.030,ST,14,'x') for s in(-1,1)]
    for i in range(16): p.box((-.50+i*.0667,.02,zl+.060),(.010,.066,.012),DM,.002,1)
    cable(p,(.42,.05,zl+.055),(X,Y+.018,H+.55),.05,.0045); p.tube([(X,Y+.018,H+.55),(X+.004,Y+.020,H),(X+.004,Y+.022,.40),(X-.02,Y+.04,.10),(X-.10,Y+.10,.012),(X-.34,Y+.13,.008)],.0045,BK,6)
    p.box((X-.004,Y-.020,H+.30),(.046,.030,.084),BK,.006,2); p.lathe([(0,0),(.013,0),(.013,.010),(.011,.013),(0,.013)],BR,20,'y',c=(X-.004,Y-.048,H+.315)); p.cyl((X-.004,Y-.037,H+.278),.0035,.004,'EMIT_70ff90_6',10,'y')
    # left: sticks in a jar, trowel, twine, spray bottle
    z=H+.0025; jx,jy=-.50,.17
    p.lathe([(0,0),(.034,0),(.038,.004),(.038,.078),(.032,.090),(.032,.100),(.0345,.102),(.0345,.108),(.030,.108),(.029,.090),(.035,.076),(.035,.006),(0,.006)],'GLASS_clear',28,c=(jx,jy,z))
    for i in range(11): a=random.random()*6.28; r=random.uniform(.004,.020); t=random.uniform(.05,.22); p.box((jx+r*cos(a)+.05*t*cos(a),jy+r*sin(a)+.05*t*sin(a),z+.078),(.0085,.0016,random.uniform(.118,.140)),random.choice([CA,CA,'PLAIN_c8b48a_.8_0']),.0004,1,rot=(-t*sin(a),t*cos(a),a*2))
    with p.at(-.44,-.17,z+.011,rz=.55,ry=-.02):
        p.lathe([(0,0),(.012,.001),(.0145,.012),(.013,.040),(.0145,.075),(.013,.102),(.009,.108),(0,.108)],'wood#7a4a2c',18,'x'); p.cyl((.118,0,0),.0085,.022,BR,14,'x'); p.tube([(.125,0,0),(.150,0,.004),(.172,0,-.002)],.0042,ST,10)
        def sc(u,v): L=.145*v; w=.036*(1-max(0,v-.55)**2*3.6)*min(1,.55+v*2); b=(u-.5)*2; return (.170+L,b*w,-.004+.012*b*b-.010*sin(v*pi)*.6)
        p.grid(sc,10,14,ST); p.grid(lambda u,v:tuple(V(sc(u,v))+V((0,0,-.0016))),10,14,ST,flip=True)
    p.lathe([(0,0),(.030,0),(.037,.010),(.040,.024),(.037,.040),(.030,.050),(0,.050)],TW,24,c=(-.585,-.02,z)); [p.torus((-.585,-.02,z+.008+.0048*i),.0375+.003*sin(pi*(i+1)/9),.0026,TW,26,6) for i in range(8)]; p.tube([(-.548,-.03,z+.02),(-.52,-.06,z+.006),(-.47,-.05,z+.003),(-.44,-.075,z+.003),(-.40,-.06,z+.003)],.0018,TW,6)
    with p.at(-.36,.21,z):
        p.lathe([(0,0),(.031,0),(.034,.004),(.034,.110),(.030,.128),(.013,.142),(.013,.150),(0,.150)],'PLAIN_cfe0dc_.18_0',28); p.cyl((0,0,.160),.0155,.022,WH,20); p.box((-.004,0,.186),(.058,.020,.030),WH,.006,2); p.cyl((-.036,0,.190),.0055,.014,'PLAIN_b03a2a_.4_0',14,'x'); p.box((-.012,0,.166),(.010,.012,.044),WH,.003,1,rot=(0,.42,0)); p.box((0,-.0345,.066),(.044,.0008,.040),'DECAL_WATER ONLY',0,uvr=(0,0,1,1),face='-y')
    # right: pots in each other, one lying, notebook and pencil
    for i in range(5): pot(p,(.545,.16,z+.022*i),.052,.092,TC if i%2 else TC2)
    with p.at(.40,.215,z+.044,ry=pi/2,rz=.5): pot(p,(0,0,-.03),.040,.070,TC)
    with p.at(.455,-.13,z,rz=-.16):
        for s in(-1,1):
            p.grid(lambda u,v,s=s:(s*(.004+.142*u),-.10+.20*v,.004+.011*sin(min(1,u*1.5)*pi*.5)*(1-.55*u)),14,2,CA,flip=s<0); p.box((s*.074,0,.0022),(.148,.206,.004),'cloth#2e4a44',.001,1)
        for k in range(9): p.box((-.075,.072-.016*k,.0125-.0002*k),(.100*random.uniform(.55,1),.0009,.0004),'PLAIN_30343c_.8_0')
        for k in range(5): p.box((.070,.072-.016*k,.0125),(.092*random.uniform(.55,1),.0009,.0004),'PLAIN_30343c_.8_0')
        for k in range(8): a=k*.785; p.tube([(.070+.004*cos(a),-.048+.004*sin(a),.0118),(.070+.020*cos(a),-.048+.020*sin(a),.0118)],.0006,'PLAIN_3e6a34_.8_0',4)
        p.cyl((.03,-.075,.0175),.0034,.150,'PLAIN_c89a2c_.5_0',6,'x',rot=(0,0,.35)); p.lathe([(.0034,0),(0,.012)],'PLAIN_c8a070_.8_0',10,'x',c=(.1005,-.0494,.0175),rot=(0,0,.35))
    # shelf below: watering can, two sacks, a bucket
    with p.at(-.38,.02,.311):
        p.lathe([(0,0),(.092,0),(.096,.004),(.096,.012),(.092,.016),(.092,.188),(.095,.192),(.095,.200),(.088,.203),(.088,.198),(.086,.012),(0,.010)],ZN,36); p.torus((0,0,.10),.0925,.0022,ZN,36,6); p.grid(lambda u,v:(.088*cos(pi*u-pi/2)*(1 if v<1 else .1),.088*sin(pi*u-pi/2),.202+.010*(1-v)*sin(pi*u)),14,3,ZN)
        p.tube([(.086,0,.030),(.150,0,.075),(.215,0,.165),(.250,0,.225)],.0135,ZN,16); p.lathe([(.013,0),(.034,.046),(.036,.050),(.034,.054),(0,.060)],BR,24,c=(.250,0,.222),rot=(0,.62,0)); p.tube([(.150,0,.100),(.10,0,.170)],.0045,ZN,8)
        p.tube([(-.090,0,.05),(-.140,0,.085),(-.158,0,.150),(-.130,0,.205),(-.060,0,.260),(.02,0,.268),(.075,0,.222),(.082,0,.200)],.0065,ZN,12)
    for k,(x,rz,c) in enumerate(((.10,.10,'canvas#b8a070'),(.38,-.22,'canvas#a39c84'))):
        with p.at(x,.0,.312,rz=rz):
            def sk(u,v,k=k):
                a=2*pi*u; f=sin(pi*min(1,max(0,v)))**.42; sx,sy=.118,.165; q=1+.05*ns.noise(V((cos(a)*2+k*5,sin(a)*2,v*4)))+.03*sin(a*9+k)*max(0,v-.72)*4; return (sx*cos(a)*(abs(cos(a))**-.25 if abs(cos(a))>.05 else 1)*.86*q*(.80+.20*f),sy*sin(a)*.92*q*(.80+.20*f),.0+.205*v+.014*ns.noise(V((cos(a)*3,sin(a)*3+k*3,v*2)))*v)
            p.grid(sk,40,14,c,closed_u=True,flip=True); p.grid(lambda u,v:tuple(V(sk(u,1))*(1-v)+V((.0,.0,.196))*v),40,4,c,closed_u=True,flip=True); p.box((0,-.158,.10),(.12,.003,.058),CA,.001,1); p.box((0,-.1602,.10),(.110,.0008,.050),['DECAL_LOAM 1:3','DECAL_SAND'][k],0,uvr=(0,0,1,1),face='-y')
    return p.build()
# ---------------------------------------------------------------- the vault: twenty-three across, nine down, one of them a plate
NX,NZ,PX,PZ,D0=23,9,.126,.158,.46; VW,VH=NX*PX+.10,NZ*PZ+.10
def face(p,c,lab,j):
    x,y,z=c; p.box((x,y-.006,z),(PX-.012,.016,PZ-.012),['PLAIN_7f9082_.46_0','PLAIN_889688_.48_0','PLAIN_788a7e_.44_0'][j%3],.0035,2); p.box((x,y-.0145,z+.040),(.074,.003,.034),BR,.0015,1); p.box((x,y-.0165,z+.040),(.064,.0012,.025),lab,0,uvr=(0,0,1,1),face='-y')
    p.lathe([(.026,0),(.026,.012),(.022,.017),(.012,.019),(0,.0195)],BR,14,'y',c=(x,y-.0125,z-.026),rot=(pi,0,0),a0=0,a1=pi); p.torus((x,y-.0135,z-.026),.0262,.0022,BR,14,5,'y',0,pi); [p.cyl((x+s*.032,y-.0155,z-.022),.0028,.003,ST,6,'y') for s in(-1,1)]
def vault():
    p=Part('VAULT'); z0=.16; S0=.02
    p.box((0,-S0,.07),(VW-.10,D0-.10,.14),BK,.004,1); p.box((0,D0/2-.012,z0+VH/2),(VW,.024,VH),GD,.004,1)
    for s in(-1,1): p.box((s*(VW/2-.020),0,z0+VH/2),(.040,D0,VH),GN,.006,2,col=False)
    p.box((0,0,z0+.018),(VW-.08,D0,.036),GN,.005,2); p.box((0,-.010,z0+VH-.006),(VW+.05,D0+.05,.052),GN,.010,3); p.box((0,-.010,z0+VH+.026),(VW+.03,D0+.03,.012),GD,.004,1)
    X0,Z0=-NX*PX/2,z0+.044; yf=-D0/2+.018
    for i in range(1,NX): p.box((X0+i*PX,yf+.010,Z0+NZ*PZ/2),(.008,.030,NZ*PZ),GD)
    for k in range(1,NZ): p.box((0,yf+.010,Z0+k*PZ),(NX*PX,.030,.008),GD)
    p.box((0,yf+.040,Z0+NZ*PZ/2),(NX*PX,.004,NZ*PZ),BK); j=0; mov=[]
    kinds=['MAIZE','WHEAT','RYE','BARLEY','OAT','MILLET','SORGHUM','RICE','BEAN','LENTIL','PEA','VETCH','CLOVER','FLAX','HEMP','BEET','LEEK','ONION','KALE','SQUASH','MELON','POPPY','BIRCH','PINE','OAK','APPLE','PLUM']
    for k in range(NZ):
        for i in range(NX):
            c=(X0+PX*(i+.5),yf,Z0+PZ*(NZ-1-k+.5))
            if (i,k)==(NX-1,NZ-1): p.box((c[0],yf-.004,c[2]),(PX-.014,.010,PZ-.014),BR,.003,2); p.box((c[0],yf-.0098,c[2]),(PX-.030,.0012,PZ*.42),'DECAL_206',0,uvr=(0,0,1,1),face='-y'); continue
            j+=1; lab='DECAL_'+kinds[(i*5+k*7)%len(kinds)]
            if (i,k) in((3,2),(6,5),(8,3),(11,4),(13,1),(15,6),(18,3),(20,5)): mov.append((c,lab,j)); continue
            face(p,c,lab,j)
    assert j==206,j
    # on top: jars of what would not fit, the ledger, a bell to call whoever is among the beds
    zt=z0+VH+.032
    for i,(x,c) in enumerate(((-1.28,'PLAIN_c9a24a_.7_0'),(-1.14,'PLAIN_7a4a2a_.7_0'),(-1.01,'PLAIN_d9cfae_.7_0'),(-.86,'PLAIN_3f3a34_.6_0'),(1.22,'PLAIN_a8622a_.7_0'),(1.34,'PLAIN_8a9a4a_.7_0'))):
        h=.13+.03*(i%3); p.lathe([(0,0),(.046,0),(.050,.005),(.050,h-.026),(.043,h-.010),(.043,h),(.039,h),(.039,h-.012),(.046,h-.028),(.046,.006),(0,.006)],'GLASS_clear',28,c=(x,.02,zt)); p.lathe([(0,.007),(.0445,.007),(.0445,h*.62),(.030,h*.66),(0,h*.67)],c,24,c=(x,.02,zt)); p.lathe([(.0,h-.002),(.045,h-.002),(.047,h+.002),(.047,h+.014),(.044,h+.018),(0,h+.019)],ZN,28,c=(x,.02,zt)); p.box((x,-.0315,zt+h*.42),(.046,.0010,.030),'DECAL_'+['CORN','RYE','OAT','POPPY','FLAX','PEA'][i],0,uvr=(0,0,1,1),face='-y')
    with p.at(.62,-.02,zt,rz=-.22): p.box((0,0,.004),(.33,.235,.007),'cloth#2e4a44',.002,1); p.box((.003,0,.024),(.318,.225,.034),CA,.001,1); p.box((0,0,.044),(.33,.235,.007),'cloth#2e4a44',.002,1); p.cyl((-.164,0,.024),.0215,.235,'cloth#2e4a44',18,'y'); p.box((.02,-.02,.0482),(.17,.0,.0) if False else (.17,.070,.0008),'DECAL_SEED LEDGER',0,uvr=(0,0,1,1),face='+z')
    with p.at(-.42,-.05,zt): p.lathe([(0,0),(.052,0),(.054,.004),(.050,.010),(.012,.014),(.012,.020),(0,.020)],DM,28); p.lathe([(.046,.020),(.048,.022),(.044,.040),(.030,.056),(.010,.062),(0,.0625),],BR,32); p.lathe([(0,.0625),(.0035,.0625),(.0035,.071),(.008,.073),(.008,.079),(0,.081)],BR,16)
    p.box((0,-D0/2-.030,z0+VH+.020),(VW-.2,.024,.020),DM,.003,1); p.box((0,-D0/2-.030,z0+VH+.009),(VW-.26,.012,.004),LA)
    L=[p.build()]
    for n,(c,lab,j) in enumerate(mov):
        q=Part(f'A_dr{n}',origin=c); face(q,(0,0,0),lab,j); w,h,d=PX-.022,PZ*.62,.36
        for s in(-1,1): q.box((s*w/2,d/2,-.024),(.004,d,h),GD)
        q.box((0,d/2,-.024-h/2),(w,d,.004),GD); q.box((0,d,-.024),(w,.004,h),GD)
        for i in range(22): q.box((random.uniform(-.004,.004),.022+i*.0150,-.020+random.uniform(-.004,.004)),(w-.014,.0055,h-.020),random.choice([CA,'PLAIN_d8cba4_.85_0','PLAIN_e2d6b8_.85_0']),0,1,rot=(random.uniform(-.12,.05),0,0))
        for i in(4,11,17): q.box((-.02+.02*(i%3),.020+i*.0150,.046),(.030,.0012,.020),['PLAIN_b8503a_.7_0','PLAIN_4a7a8a_.7_0','PLAIN_c89a2c_.7_0'][i%3])
        L.append(q.build())
    return L
# ---------------------------------------------------------------- the row that was kept empty. along x, 5.6 m; front (the yard) towards -y
RL,RW=5.6,.96
def ridge(x,y):
    e=min(1,max(0,(RL/2-abs(x))/.22)); r=.150*max(0,cos(pi*y/.62) if abs(y)<.31 else 0)**.8; f=-.028*max(0,1-abs(abs(y)-.40)/.09); q=V((x*2.1,y*2.1,3)); n=.020*ns.noise(q)+.017*ns.noise(q*2.7)+.012*ns.noise(q*6.3)+.007*ns.noise(q*14)+.004*ns.noise(q*31); lump=max(0,ns.noise(q*4.4+V((9,0,0)))-.18)*.055; return .040+e*(r+f)+(n+lump)*(.6+.8*min(1,r/.12))
def row():
    p=Part('ROW'); nu,nv=230,42; p.grid(lambda u,v:((u-.5)*RL,(v-.5)*RW,ridge((u-.5)*RL,(v-.5)*RW)),nu,nv,SO,tile=.9)
    L=p.bm.faces.layers.int.get('fix') or p.bm.faces.layers.int.new('fix'); [f.__setitem__(L,1) for f in p.bm.faces] # up is up: the bench of the other file stands over it here
    r=random.Random(4)
    for i in range(150): # clods
        x,y=r.uniform(-.49,.49)*RL,r.uniform(-.46,.46)*RW; s=r.uniform(.008,.030)*(1.3 if abs(y)>.3 else 1); t=bmesh.new(); bmesh.ops.create_icosphere(t,subdivisions=2 if s>.02 else 1,radius=1); o=V((i*3.1,i,7))
        for v in t.verts: d=v.co.normalized(); v.co=V((x,y,ridge(x,y)+s*.25))+d*s*(1+.35*ns.noise(d*1.6+o)+.16*ns.noise(d*4+o))
        p._merge(t,SO,.9,True)
    for i in range(26): # straw
        x,y,a=r.uniform(-.48,.48)*RL,r.uniform(-.44,.44)*RW,r.random()*6.28; L=r.uniform(.04,.13); p.tube([(x-L/2*cos(a),y-L/2*sin(a),ridge(x-L/2*cos(a),y-L/2*sin(a))+.004),(x,y,ridge(x,y)+.007),(x+L/2*cos(a),y+L/2*sin(a),ridge(x+L/2*cos(a),y+L/2*sin(a))+.004)],.0016,'PLAIN_b79c5e_.85_0',5)
    # edging: boards pegged at the joints, none quite level
    for s in(-1,1):
        for k in range(3):
            x=-RL/2+RL/3*(k+.5); p.box((x,s*(RW/2+.014),.060+r.uniform(-.006,.006)),(RL/3-.008,.026,.150),'barnwood#9a8a72',.004,2,rot=(r.uniform(-.05,.05),r.uniform(-.006,.006),r.uniform(-.004,.004)))
        for k in range(4): x=-RL/2+.05+(RL-.10)/3*k; p.box((x,s*(RW/2+.045),.055),(.036,.034,.26+r.uniform(0,.03)),'barnwood#7d6f5c',.004,2,rot=(s*.05,0,0)); [p.cyl((x+q*.007,s*(RW/2+.064),.085+q*.022),.0032,.003,'rustmetal',7,'y') for q in(-1,1)]
        p.box((s*(RL/2+.014),0,.058),(.026,RW+.05,.146),'barnwood#8f806a',.004,2,rot=(0,s*.04,0))
    # string from end to end with strips of cloth, and two tin lids for the crows
    for s in(-1,1): p._sweep([(V((s*(RL/2-.12),0,-.10)),.019),(V((s*(RL/2-.118),.004,.35)),.018),(V((s*(RL/2-.125),-.003,.86)),.0165),(V((s*(RL/2-.123),0,.885)),.010)],'barnwood#8d7b60',9,False,M.Identity(4)); p.torus((s*(RL/2-.124),0,.77),.0185,.0026,TW,16,6); p.torus((s*(RL/2-.124),0,.776),.0185,.0026,TW,16,6)
    a,b=V((-RL/2+.14,0,.773)),V((RL/2-.14,0,.773)); at=lambda t:a.lerp(b,t)-V((0,0,.075*4*t*(1-t))); p.tube([at(i/40) for i in range(41)],.0021,TW,6)
    for i,t in enumerate((.09,.20,.31,.42,.58,.69,.80,.91)):
        o=at(t); c=['cloth#a8412f','cloth#d8d0bc','cloth#3f5f78','cloth#a8412f'][i%4]; L=r.uniform(.13,.20); p.torus((o.x,o.y,o.z),.0065,.0042,c,12,6,'x')
        for q in(-1,1): p.grid(lambda u,v,q=q,L=L,o=o,i=i:(o.x+(u-.5)*.024*(1-.2*v)+q*.012*v+.010*sin(v*5+i),o.y+q*.010+.018*sin(v*4+i*2+q)*v,o.z-.004-L*(1 if q>0 else .8)*v),3,9,c)
    for t in(.47,.53):
        o=at(t); p.tube([tuple(o),(o.x+.002,o.y,o.z-.055),(o.x,o.y+.002,o.z-.11)],.0012,TW,5)
        with p.at(o.x,o.y,o.z-.156,rz=1.2 if t<.5 else .3): p.lathe([(0,0),(.026,.0),(.029,.002),(.041,.003),(.043,.0),(.043,-.006),(.045,-.006),(.045,.002),(.043,.005),(0,.002)],'PLAIN_a8adad_.28_.9',32,'y'); p.torus((0,0,.030),.004,.0012,DM,10,5,'y')
    # the board: two pickets, one plank, painted by hand
    with p.at(-RL/2+.42,-RW/2-.16,0,rz=.10,rx=-.05):
        for s in(-1,1): p.box((s*.155,.010,.20),(.036,.018,.62),'barnwood#85755f',.003,2,rot=(0,s*.03,0))
        p.box((0,-.010,.395),(.46,.020,.200),'PLAIN_cfc8b4_.85_0',.004,2); p.box((0,-.0210,.425),(.41,.0014,.082),'DECAL_KEEP EMPTY',0,uvr=(0,0,1,1),face='-y'); p.box((0,-.0210,.345),(.34,.0014,.046),'DECAL_UNTIL SPRING. A.M.',0,uvr=(0,0,1,1),face='-y'); [p.cyl((s*.155+q*.006,-.022,.395+q*.055),.0042,.004,'rustmetal',8,'y') for s in(-1,1) for q in(-1,1)]
    # left where it was last used: a bucket, a hand fork stuck in the ground
    with p.at(RL/2-.55,-RW/2-.26,.0,rz=.6): p.lathe([(0,.006),(.095,.006),(.098,0),(.102,.004),(.128,.215),(.133,.219),(.133,.226),(.126,.228),(.122,.215),(.098,.016),(0,.014)],ZN,36); p.torus((0,0,.155),.1215,.0024,ZN,36,6); p.lathe([(0,.095),(.105,.095)],'GLASS_water',28); p.tube([(.128,0,.205),(.120,.075,.170),(.070,.150,.130),(0,.178,.115),(-.070,.150,.130),(-.120,.075,.170),(-.128,0,.205)],.0036,DM,8); p.cyl((0,.178,.115),.0095,.085,'wood#7a4a2c',14,'x')
    with p.at(RL/2-1.02,-.30,ridge(RL/2-1.02,-.30)-.075,rx=.22,ry=-.10):
        for q in(-1,0,1): p.tube([(q*.021,0,0),(q*.022,.003,.075),(q*.017,0,.120),(0,0,.145)],.0036,ST,8)
        p.cyl((0,0,.165),.0065,.050,ST,12); p.lathe([(.009,.185),(.0145,.196),(.0135,.235),(.0150,.275),(.0125,.302),(0,.306)],'wood#7a4a2c',18); p.cyl((0,0,.186),.0105,.014,BR,14)
    return p.build()
def young(p,seed,hh):
    r=random.Random(seed); n=r.choice((5,6,6,7)); a0=r.random()*6.28; ld=(r.uniform(-.04,.04),r.uniform(-.04,.04)); S=lambda z:V((ld[0]*z,ld[1]*z,z))
    p._sweep([(S(hh*i/6-.02),.0085*(1-.55*i/6)) for i in range(7)],'corn#b9d98a',8,False,M.Identity(4),False)
    for i in range(n):
        t=i/(n-1); z=hh*(.10+.86*t); L=hh*(.75+.65*sin(pi*(t*.8+.12)))*r.uniform(.88,1.12); a=a0+i*pi+r.uniform(-.4,.4); dr=r.uniform(.9,1.6)*(1.15-.55*t); el=1.12-.10*(1-t); w=.0105+.0095*sin(pi*(t*.8+.12)); tw=r.uniform(-.45,.45); o=S(z)
        def f(u,v):
            s=v*L; x=sum(cos(el-dr*(q*v/6)**2*.9) for q in range(6))/6*s; zz=sum(sin(el-dr*(q*v/6)**2*.9) for q in range(6))/6*s; ww=w*(min(1,v*8+.4)*(1-v**2.8))**.8; b=(u-.5)*2; A=a+tw*v; wv=.004*sin(v*15+seed+i)*abs(b); return (o.x+x*cos(A)-b*ww*sin(A),o.y+x*sin(A)+b*ww*cos(A),o.z+zz-.30*ww*(1-b*b)+wv)
        p.grid(f,4,12,'corn#c4e08c',uvfn=lambda u,v:(u*.98+.01,v))
def plants():
    p=Part('ROWPLANTS')
    for i in range(14):
        x=-2.42+i*.372+random.uniform(-.02,.02); y=random.uniform(-.018,.018); z=ridge(x,y)
        with p.at(x,y,z-.006,rz=i*1.9): young(p,60+i,random.uniform(.20,.31))
        p.lathe([(0,.004),(.030,.005),(.052,.013),(.066,.015),(.080,.002),(.094,-.012)],'soil#4a3424',22,c=(x,y,z-.004)) # a dish round each, still wet
    p.box((2.62,-.20,.27),(.075,.0022,.120),CA,.001,1,rot=(.12,0,.2)); p.box((2.618,-.2016,.285),(.066,.0010,.052),'DECAL_9',0,uvr=(0,0,1,1),face='-y',rot=(.12,0,.2)); p.box((2.62,-.193,.17),(.012,.003,.20),'PLAIN_c8b48a_.8_0',.0005,1,rot=(.12,0,.2))
    return p.build()
b=bench(); v=vault(); w=row(); q=plants(); v[0].location=(4,0,0)
for o in v[1:]: o.location.x+=4
w.location=(0,8,0); q.location=(0,8,0)
if arg('shot'):
    os.makedirs(SCR,exist_ok=True); S_=SCR+'/n9_'
    if arg('a'): render(S_+'bench.jpg',(-.9,-1.9,1.75),(0,0,.75),34,(960,640),24)
    if arg('b'): render(S_+'top.jpg',(.15,-.95,1.50),(0,.02,.88),32,(960,640),24)
    if arg('c'): render(S_+'vault.jpg',(2.7,-3.0,1.55),(4,0,1.0),30,(960,640),24); render(S_+'drawer.jpg',(3.9,-.95,1.35),(4.05,-.1,1.12),40,(960,640),24)
    if arg('d'): render(S_+'row.jpg',(-2.9,4.6,1.7),(-.3,8,.15),32,(1100,620),24); render(S_+'row2.jpg',(1.2,6.6,.9),(2.0,8,.2),36,(960,640),24)
if not arg('noexp'):
    v[0].location=(0,0,0); w.location=q.location=(0,0,0)
    for o in v[1:]: o.location.x-=4
    # two files: what stands on Loam, and what stands on the farm
    for name,A in(('ninelab',[b]+v),('ninerow',[w,q])):
        for o in [b,w,q]+v: o.hide_render=True
        for o in A:
            for k in A: k.hide_render=k is not o and not(o in v and k in v)
            bake_ao([o],20,.35)
    import bpy as B_
    keep={o.name for o in [b]+v}; row=[w,q]; hold=[(o.name,o.data,o.location.copy(),[m for m in o.data.materials]) for o in row]
    for o in row: B_.context.scene.collection.objects.unlink(o)
    export('ninelab')
    for o in [b]+v: B_.context.scene.collection.objects.unlink(o)
    for o in row: B_.context.scene.collection.objects.link(o); o.hide_render=False
    export('ninerow')
