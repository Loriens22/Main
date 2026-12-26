"""Field kit of the Solstice expedition: hand scanner, feed cake, and everything the forerunner set up at the viewpoints of Lyravia (picture 12: telescope on three legs, striped bench, lamp block).
python lyprops.py [shot]"""
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit as K_
from math import sin,cos,pi,hypot,atan2,sqrt
reset()
YE='paint#e0ac2c'; BK='PLAIN_17191b_.45_0'; BR='PLAIN_b88a3e_.30_.9'; ST='steel'; DM='darkmetal'; RU='rubber#24272a'; WH='PLAIN_d9dcd8_.42_0'; OR='PLAIN_d1622a_.45_0'; LA='EMIT_fff0b4_5'; GR='PLAIN_4a5054_.5_.3'; TL='PLAIN_2f7f78_.5_0'
def bolt(p,c,r=.006,ax='z',m=ST): p.cyl(c,r,r*.9,m,6,ax)
def knurl(p,c,r,h,m,ax='z',n=22): p.cyl(c,r,h,m,n,ax,bev=r*.12); [p.box((c[0]+r*cos(a),c[1]+r*sin(a),c[2]) if ax=='z' else ((c[0],c[1]+r*cos(a),c[2]+r*sin(a)) if ax=='x' else (c[0]+r*cos(a),c[1],c[2]+r*sin(a))),(r*.12,r*.12,h*.86) if ax=='z' else ((h*.86,r*.12,r*.12) if ax=='x' else (r*.12,h*.86,r*.12)),m,0,rot=(0,0,a) if ax=='z' else ((a,0,0) if ax=='x' else (0,-a,0))) for a in [2*pi*i/n for i in range(n)]]
# ---------------------------------------------------------------- hand scanner: held upright by its grip, screen towards the face (-y), sensor away (+y)
def hand():
    p=Part('H_scope',origin=(0,0,0))
    with p.at(0,0,0,rx=-.12):
        p.lathe([(.0,-.064),(.0165,-.064),(.0185,-.056),(.0168,-.040),(.0178,-.020),(.0166,.0),(.0178,.020),(.0168,.040),(.019,.054),(.0,.054)],RU,20)
        for k in range(9): p.torus((0,0,-.048+.012*k),.0174,.0011,BK,18,5)
        p.box((0,.021,.026),(.010,.012,.026),OR,.003,2); p.box((0,0,-.068),(.034,.040,.010),YE,.003,2); p.torus((0,.024,-.072),.007,.0014,ST,12,6,'x')
    with p.at(0,-.004,.112,rx=-.30):
        p.box((0,0,0),(.142,.026,.106),WH,.010,4); p.box((0,.004,0),(.150,.020,.092),GR,.007,3); p.box((0,-.0128,.004),(.122,.004,.086),BK,.003,2)
        p.box((0,-.0152,.006),(.108,.0012,.0756),'SCR_field',0,uvr=(0,0,1,1),face='-y')
        for s in(-1,1):
            p.box((s*.0745,0,.020),(.007,.018,.034),YE,.002,1); knurl(p,(s*.081,0,-.026),.0105,.009,BK,'x',16)
            for z in(-.046,.046): bolt(p,(s*.064,-.0142,z),.0028,'y')
        for i in range(5): p.cyl((-.030+.015*i,-.0142,-.046),.0036,.004,(OR if i==0 else ST),10,'y')
        p.box((.050,-.0145,-.046),(.012,.003,.005),'EMIT_7df0d0_3',0)
        # comb of the spectrometer and its hood
        p.box((0,.010,.060),(.110,.034,.016),BK,.004,2)
        for i in range(13): p.box((-.048+.008*i,.012,.0715),(.0022,.028,.010),BR,.0005,1)
        # sensor barrel behind
        p.lathe([(.0,.0),(.026,.0),(.028,.006),(.028,.030),(.024,.036),(.024,.052),(.030,.058),(.030,.066),(.025,.066),(.022,.058),(.0,.056)],DM,28,rot=(-pi/2,0,0),c=(0,.012,-.004)); p.lathe([(.022,.060),(.012,.0635),(0,.0645)],'GLASS_lens',24,rot=(-pi/2,0,0),c=(0,.012,-.004)); p.torus((0,.076,-.004),.0275,.0022,YE,28,6,'y')
        p.tube([(-.052,.018,-.030),(-.060,.030,-.048),(-.045,.030,-.066),(-.018,.014,-.074)],.0032,RU,8,smoothn=4)
        p.cyl((.060,.010,.078),.0028,.050,ST,8); p.cyl((.060,.010,.105),.0046,.010,OR,10)
    # strap
    p.tube([(-.070,.006,.150),(-.092,.022,.098),(-.080,.034,.030),(-.040,.034,-.030),(-.006,.026,-.072)],.0042,'cloth#30383a',6,smoothn=6)
    return p.build(32)
def cake():
    p=Part('H_cake',origin=(.4,0,0)); r=random.Random(4); N=[(r.uniform(3,14),r.uniform(0,6),r.uniform(0,6)) for _ in range(9)]
    def nz(a,q): return sum(sin(k*a+o)*sin(k*q*1.7+w) for k,o,w in N)/9
    def f(u,v):
        a=2*pi*u; t=v*pi; R=.036; e=.5; cx=abs(sin(t))**e*(1 if sin(t)>=0 else -1); cz=-(abs(cos(t))**.7)*(1 if cos(t)>=0 else -1); d=1+.09*nz(a*1.0,v*7)+.05*sin(a*17+v*23)*sin(v*31); return (R*cx*cos(a)*d,R*cx*sin(a)*d,.016+.0125*cz*(1+.10*nz(a+2,v*9)))
    p.grid(f,64,26,'PLAIN_f1dfe2_.85_0',closed_u=True,smooth=True); bmesh.ops.remove_doubles(p.bm,verts=p.bm.verts[:],dist=.0002) # shut at both ends, so its outside is known
    for i in range(46): # whole puffs that did not press flat, and flecks of blue salt
        a=r.uniform(0,2*pi); q=.031*sqrt(r.random()); p.lathe([(0,-.0028),(.0024,-.0018),(.0032,.0002),(.0020,.0022),(0,.0028)],['PLAIN_fff3f2_.8_0','PLAIN_f6cfd8_.8_0','PLAIN_7ac7d8_.25_0'][i%3],6,c=(q*cos(a),q*sin(a),.0278+r.uniform(-.0012,.0008)))
    def cup(u,v): a=2*pi*u; w=.5+.5*cos(a*18); return ((.0365+.010*v+.0022*w*v)*cos(a),(.0365+.010*v+.0022*w*v)*sin(a),.0015+.0195*v-.0016*(1-w)*v)
    p.grid(cup,108,5,'PLAIN_b9ad8e_.75_0',closed_u=True); p.grid(cup,108,5,'PLAIN_a99c7c_.8_0',closed_u=True,flip=True); p.cyl((0,0,.0015),.0368,.0012,'PLAIN_a99c7c_.8_0',36)
    return p.build(40)
# ---------------------------------------------------------------- the telescope
def tele():
    B=Part('V_scope',origin=(3,0,0)); top=(0,0,1.16)
    B.lathe([(0,1.02),(.070,1.02),(.078,1.03),(.078,1.075),(.062,1.085),(.050,1.12),(.050,1.16),(.0,1.16)],BR,32); B.torus((0,0,1.052),.0785,.005,BK,32,8); [bolt(B,(.064*cos(a),.064*sin(a),1.086),.005) for a in [2*pi*i/8 for i in range(8)]]
    B.cyl((0,0,.80),.022,.44,ST,18); knurl(B,(0,0,.585),.030,.035,BK); B.box((0,0,.52),(.05,.05,.05),YE,.008,2); B.tube([(0,0,.495),(0,0,.40)],.003,ST,6); B.lathe([(0,.30),(.045,.30),(.055,.33),(.050,.385),(.012,.405),(0,.405)],DM,20)
    for i in range(3):
        a=2*pi*i/3+.5; d=(cos(a),sin(a)); q=(-sin(a),cos(a)); P=lambda t,z:(d[0]*t,d[1]*t,z); a0,b0=P(.075,1.03),P(.60,.03)
        with B.at(*P(.070,1.035),rz=a): B.box((.012,0,-.01),(.050,.074,.054),BR,.006,2); B.cyl((.016,0,-.012),.012,.092,ST,12,'y')
        mid=tuple(a0[j]+(b0[j]-a0[j])*.52 for j in range(3))
        for s in(-1,1): B.tube([(a0[0]+q[0]*.024*s,a0[1]+q[1]*.024*s,a0[2]-.01),(mid[0]+q[0]*.020*s,mid[1]+q[1]*.020*s,mid[2])],.0105,(YE if i%1==0 else BK),10)
        B.tube([tuple(a0[j]+(b0[j]-a0[j])*.40 for j in range(3)),tuple(a0[j]+(b0[j]-a0[j])*.955 for j in range(3))],.0125,BK,12)
        for t in(.44,.50,.56,.62,.68,.74,.80): c=tuple(a0[j]+(b0[j]-a0[j])*t for j in range(3)); B.tube([c,tuple(c[j]+(b0[j]-a0[j])*.012 for j in range(3))],.0136,YE,12)
        with B.at(*mid,rz=a,ry=-.485): B.box((0,0,0),(.040,.072,.046),BR,.006,2); knurl(B,(0,.046,0),.013,.016,BK,'y',14); bolt(B,(0,-.040,0),.008,'y')
        e=tuple(a0[j]+(b0[j]-a0[j])*.955 for j in range(3)); B.lathe([(0,-.045),(.004,-.03),(.020,-.004),(.022,.012),(.015,.030),(0,.030)],ST,14,c=(e[0]+d[0]*.012,e[1]+d[1]*.012,e[2]+.0)); B.lathe([(.0,0),(.050,0),(.052,.006),(.040,.012),(.0,.014)],RU,20,c=(b0[0]*1.0,b0[1]*1.0,.012))
        B.tube([(0,0,.52),P(.18,.50),tuple(a0[j]+(b0[j]-a0[j])*.52 for j in range(3))],.006,ST,8) # spreader
    B.colbox((0,0,.72),(.34,.34,1.44)); B.build(34)
    # fork turns, tube nods
    F=Part('A_yaw',None,origin=(3,0,1.16)); F.lathe([(0,0),(.058,0),(.060,.006),(.060,.022),(.040,.030),(0,.030)],BK,30); [F.box((s*.112,0,.115),(.020,.060,.19),YE,.008,3) for s in(-1,1)]; F.box((0,0,.034),(.244,.060,.020),YE,.008,3)
    for s in(-1,1): F.cyl((s*.127,0,.175),.030,.012,BR,24,'x',bev=.002); bolt(F,(s*.136,0,.175),.010,'x')
    knurl(F,(.152,0,.175),.026,.022,BK,'x',18); F.torus((0,0,.016),.064,.004,BR,48,6)
    for i in range(48): a=2*pi*i/48; F.box((.0675*cos(a),.0675*sin(a),.016),(.005,.0032,.008),BR,0,rot=(0,0,a))
    F.tube([(-.10,.03,.05),(-.18,.06,.02),(-.20,.05,-.10),(-.12,.02,-.24),(-.05,.0,-.40)],.0055,RU,8,smoothn=6); F.build(34)
    T=Part('A_nod',None,origin=(3,0,1.335)); r=.082
    T.lathe([(0,-.40),(.050,-.40),(.056,-.392),(.056,-.33),(.074,-.31),(.078,-.30),(.078,.44),(.0,.44)],BK,40,rot=(-pi/2,0,0))
    for i in range(6): y=-.272+.128*i; T.lathe([(.0785,y),(r,y+.003),(r,y+.061),(.0785,y+.064)],YE,40,rot=(-pi/2,0,0),cap=False)
    T.lathe([(.078,.40),(.094,.405),(.097,.415),(.097,.560),(.092,.566),(.086,.560),(.083,.42)],BK,40,rot=(-pi/2,0,0),cap=False); T.lathe([(.0835,.452),(.050,.462),(0,.466)],'GLASS_lens',36,rot=(-pi/2,0,0)); T.torus((0,.562,0),.0915,.0045,BR,40,8,'y')
    T.box((0,.02,.0),(.200,.070,.050),DM,.010,3); T.torus((0,.02,0),.086,.007,DM,40,8,'y')
    # eyepiece, bent up a little, with a soft cup
    T.tube([(0,-.39,0),(0,-.44,.0),(0,-.485,.018),(0,-.515,.048)],.021,ST,18,smoothn=5); T.lathe([(.016,0),(.024,0),(.026,.010),(.024,.030),(.034,.046),(.037,.060),(.033,.062),(.020,.044),(.0155,.030)],RU,24,rot=(.62,0,0),c=(0,-.520,.052),cap=False); T.lathe([(0,.026),(.0165,.026)],'GLASS_lens',20,rot=(.62,0,0),c=(0,-.520,.052))
    knurl(T,(.066,-.350,0),.020,.020,BR,'x',18); knurl(T,(-.066,-.350,0),.016,.018,BR,'x',18)
    # finder scope and a recorder box
    T.tube([(-.055,-.22,.105),(-.055,.12,.105)],.015,BK,16); T.lathe([(.015,0),(.021,.004),(.021,.040),(.016,.044)],YE,18,rot=(-pi/2,0,0),c=(-.055,.10,.105)); [T.torus((-.055,y,.105),.0175,.004,BR,18,6,'y') for y in(-.14,.05)]; [T.box((-.052,y,.088),(.012,.014,.020),DM,.002,1) for y in(-.14,.05)]
    T.box((.046,-.06,.100),(.072,.14,.050),WH,.006,3); T.box((.046,-.132,.102),(.050,.004,.030),'SCR_tele',0,uvr=(0,0,1,1),face='-y'); T.box((.046,-.06,.128),(.05,.10,.004),TL,.001,1); T.cyl((.072,-.02,.150),.003,.05,ST,8); T.box((.020,.012,.112),(.008,.006,.008),'EMIT_ff5a3a_4',0)
    T.build(36)
def bench():
    p=Part('V_bench',origin=(6,0,0)); L=1.56; n=13
    for j,(y,z,rx) in enumerate([(-.135,.448,0),(-.030,.450,0),(.075,.448,0),(.150,.60,1.36),(.176,.712,1.36)]):
        with p.at(0,y,z,rx=rx):
            for i in range(n):
                w=L/n; x=-L/2+w*(i+.5); m=YE if (i+j)%2 else BK; p.box((x,0,0),(w+.0005,.094,.022),m,.0,1); p.box((x,0,.0112),(w-.004,.086,.0012),m,0)
            for s in(-1,1): p.box((s*L/2,0,0),(.010,.098,.027),RU,.003,2); [bolt(p,(s*(L/2-.17),yy,.0125),.006) for yy in(-.024,.024)]
    for s in(-1,1):
        x=s*(L/2-.17); p.tube([(x,-.20,.02),(x,-.185,.40),(x,-.14,.428),(x,.095,.428),(x,.128,.45),(x,.196,.80)],.017,DM,12,smoothn=5); p.tube([(x,.215,.02),(x,.115,.42)],.017,DM,12); p.tube([(x,-.193,.16),(x,.180,.16)],.011,DM,10)
        p.tube([(x+s*.05,-.185,.40),(x+s*.075,-.19,.60),(x+s*.075,-.05,.655),(x+s*.075,.10,.66),(x+s*.03,.165,.665)],.013,DM,10,smoothn=5); p.tube([(x+s*.075,-.16,.655),(x+s*.075,.08,.671)],.019,RU,12)
        for y in(-.20,.215): p.lathe([(0,0),(.055,0),(.058,.006),(.046,.016),(.022,.024),(.0,.026)],RU,22,c=(x,y,0)); [bolt(p,(x+.036*cos(a),y+.036*sin(a),.017),.005) for a in(.6,2.7,4.8)]
    p.tube([(-(L/2-.17),.0,.16),((L/2-.17),.0,.16)],.012,DM,10); p.box((0,.004,.12),(.42,.26,.055),GR,.01,2); p.box((0,-.127,.12),(.30,.004,.030),YE,.001,1) # drawer with a blanket
    p.colbox((0,.0,.23),(L,.44,.46)); p.colbox((0,.17,.60),(L,.09,.34)); empty('S_bench',(6,-.03,.46)); return p.build(34)
def lamp():
    p=Part('V_lamp',origin=(9,0,0)); W,D,H=.62,.40,.52
    for s in(-1,1):
        for t in(-1,1): p.box((s*(W/2-.018),t*(D/2-.018),H/2+.05),(.036,.036,H),BK,.006,2); p.lathe([(0,0),(.030,0),(.032,.005),(.018,.022),(.012,.055),(0,.055)],RU,16,c=(s*(W/2-.018),t*(D/2-.018),0))
    for z in(.07,H+.05): p.box((0,0,z),(W,D,.030),BK,.006,2); p.box((0,0,z),(W+.008,D+.008,.012),YE,.002,1)
    for i in range(5):
        x=-.216+.108*i
        for y in(-.095,.095): p.cyl((x,y,H/2+.055),.036,H-.045,LA,18); [p.torus((x,y,zz),.0375,.0042,ST,18,6) for zz in(.105,H+.015)]
        p.box((x,-D/2+.024,H/2+.05),(.007,.006,H-.05),DM,.001,1); p.box((x,D/2-.024,H/2+.05),(.007,.006,H-.05),DM,.001,1)
    p.box((0,0,H/2+.05),(.50,.012,H-.06),ST,0) # mirror in the middle
    with p.at(0,0,H+.078): p.box((0,0,0),(W-.05,D-.05,.018),DM,.004,1); [p.box((-.225+.09*i,s*.075,.0095),(.084,.140,.002),'PLAIN_151f3a_.15_.2',0) for i in range(6) for s in(-1,1)]
    p.tube([(-W/2-.004,0,.36),(-W/2-.045,0,.36),(-W/2-.045,0,.24),(-W/2-.004,0,.24)],.009,RU,8,smoothn=3); p.tube([(W/2+.004,0,.36),(W/2+.045,0,.36),(W/2+.045,0,.24),(W/2+.004,0,.24)],.009,RU,8,smoothn=3); p.box((.20,-D/2-.006,.09),(.12,.012,.05),GR,.003,1); knurl(p,(.17,-D/2-.018,.09),.014,.014,BK,'y',14); p.box((.232,-D/2-.013,.09),(.014,.004,.008),'EMIT_7df0d0_3',0)
    p.tube([(-.28,.21,.10),(-.40,.30,.02),(-.62,.36,.012),(-.92,.30,.012)],.008,RU,8,smoothn=6); p.colbox((0,0,H/2+.04),(W+.05,D+.02,H+.08)); return p.build(34)
def case_():
    p=Part('V_case',origin=(12,0,0)); W,D,H=.78,.46,.26
    for z,h in((H/2+.03,H),): p.box((0,0,z),(W,D,h),TL,.018,3); p.box((0,0,z+h/2-.006),(W+.012,D+.012,.018),BK,.004,2)
    for x in(-.24,0,.24): p.box((x,-D/2-.004,H*.45),(.05,.012,H*.75),BK,.004,1); p.box((x,D/2+.004,H*.45),(.05,.012,H*.75),BK,.004,1)
    for s in(-1,1): p.box((s*(W/2),0,H*.6),(.02,.20,.05),BK,.006,2); p.tube([(s*(W/2+.012),-.07,H*.60),(s*(W/2+.045),-.06,H*.60),(s*(W/2+.045),.06,H*.60),(s*(W/2+.012),.07,H*.60)],.009,RU,8,smoothn=3); [p.lathe([(0,0),(.028,0),(.030,.01),(.02,.032),(0,.032)],RU,14,c=(s*(W/2-.08),t*(D/2-.07),0)) for t in(-1,1)]
    # inside: foam with instruments and rows of sample glasses
    p.box((0,0,H+.022),(W-.05,D-.05,.008),'PLAIN_202428_.95_0',.002,1)
    for i in range(7):
        for j in range(3): x=-.31+.052*i; y=-.13+.13*j; p.torus((x,y,H+.027),.0185,.003,'PLAIN_0c0e10_.9_0',16,5); p.lathe([(0,.0),(.0145,.0),(.0145,.062),(.0165,.066),(.0165,.080),(0,.080)],['GLASS_flask','GLASS_flask','GLASS_flask'][j],14,c=(x,y,H-.012)); p.cyl((x,y,H+.062),.0172,.018,[OR,WH,TL,BR][(i*3+j)%4],14); p.cyl((x,y,H+.012),.0128,.034,['PLAIN_d86a98_.6_0','PLAIN_3fb2a4_.6_0','PLAIN_e2c23c_.6_0','PLAIN_5a86d8_.4_0'][(i+j*2)%4],12)
    p.box((.20,-.10,H+.045),(.17,.10,.040),WH,.008,3); p.box((.20,-.10,H+.066),(.12,.064,.003),'SCR_case',0,uvr=(0,0,1,1),face='+z'); p.box((.20,.075,H+.040),(.19,.05,.030),DM,.006,2); p.tube([(.12,.12,H+.036),(.29,.12,H+.036)],.010,BR,12); p.lathe([(0,0),(.013,0),(.016,.02),(.010,.024),(.010,.09),(0,.09)],ST,14,rot=(0,pi/2,0),c=(.12,.155,H+.036))
    with p.at(0,D/2+.004,H+.040,rx=1.22): # lid, open and leaning back
        p.box((0,D/2,-.045),(W,D,.09),TL,.018,3); p.box((0,D/2,.002),(W+.012,D+.012,.014),BK,.004,2); p.box((0,D/2,.010),(W-.06,D-.06,.006),'PLAIN_202428_.95_0',.002,1); [p.box((x,D/2,-.092),(.05,D*.94,.010),BK,.003,1) for x in(-.24,0,.24)]
        p.box((-.16,D/2,.014),(.26,.30,.003),'PLAIN_e8e2cf_.8_0',0); [p.box((-.16-.02*(k%3==2),D/2+.10-.026*k,.0162),(.20-.05*(k%3==2),.004,.001),'PLAIN_5a564c_.8_0',0) for k in range(8)]; p.box((.17,D/2+.02,.015),(.20,.16,.006),BR,.001,1); p.torus((.17,D/2+.02,.019),.052,.004,BK,28,6)
    for s in(-1,1): p.tube([(s*.33,D/2-.08,H+.03),(s*.345,D/2+.075,H+.245)],.005,ST,8)
    p.colbox((0,0,.16),(W,D,.33)); p.colbox((0,.36,.42),(W,.20,.44)); return p.build(34)
def mast():
    p=Part('V_mast',origin=(15,0,0)); p.lathe([(0,0),(.17,0),(.18,.012),(.15,.030),(.06,.05),(.042,.12),(0,.12)],GR,28); [bolt(p,(.13*cos(a),.13*sin(a),.036),.012) for a in [2*pi*i/6 for i in range(6)]]
    z=.10
    for i,(r,l) in enumerate([(.034,1.15),(.026,1.10),(.019,.95)]):
        p.cyl((0,0,z+l/2),r,l,(YE if i%2==0 else BK),18); p.lathe([(r*.98,0),(r+.010,.004),(r+.010,.040),(r*.8,.052)],BR,18,c=(0,0,z+l-.03)); knurl(p,(r+.018,0,z+l-.012),.010,.016,BK,'x',12); z+=l
    for i in range(3): a=2*pi*i/3+.3; p.tube([(0,0,1.95),(1.15*cos(a),1.15*sin(a),.03)],.0028,ST,6); p.lathe([(0,-.12),(.006,-.10),(.012,.02),(.020,.03),(0,.034)],ST,10,c=(1.15*cos(a),1.15*sin(a),.02)); p.cyl((.9*cos(a)*.0+.86*cos(a),.86*sin(a),.52),.006,.05,OR,8)
    p.box((0,-.055,1.42),(.20,.07,.28),WH,.012,3); p.box((0,-.092,1.46),(.15,.004,.11),'SCR_mast',0,uvr=(0,0,1,1),face='-y'); [p.cyl((-.05+.05*k,-.094,1.345),.010,.008,(OR,ST,ST)[k],12,'y') for k in range(3)]; p.box((0,-.055,1.565),(.23,.11,.012),YE,.004,2); [p.torus((0,0,zz),.040,.006,DM,20,6) for zz in(1.33,1.50)]
    for i in range(7): p.lathe([(.022,0),(.074-.004*abs(i-3),.010),(.078-.004*abs(i-3),.016),(.026,.020)],WH,26,c=(0,.0,2.28+.026*i),cap=False) # slatted screen of the thermometer
    p.tube([(0,0,3.02),(.34,0,3.02),(.36,0,3.05)],.009,DM,10); p.tube([(0,0,3.02),(-.30,0,3.02),(-.32,0,3.05)],.009,DM,10); p.lathe([(0,0),(.024,.004),(.026,.05),(.016,.06),(0,.064)],DM,16,c=(0,0,3.14)); p.box((0,0,3.215),(.018,.018,.018),'EMIT_ff5a3a_6',.003,1)
    p.tube([(.03,.04,.12),(.05,.06,.9),(.03,.045,1.32)],.006,RU,8,smoothn=5); p.colbox((0,0,1.0),(.12,.12,2.0)); p.build(34)
    a=Part('A_cups',None,origin=(15+.36,0,3.09)); a.cyl((0,0,0),.012,.05,ST,14)
    for i in range(3):
        q=2*pi*i/3; a.tube([(0,0,.012),(.105*cos(q),.105*sin(q),.012)],.0035,ST,8)
        with a.at(.125*cos(q),.125*sin(q),.012,rz=q): a.lathe([(0,-.030),(.014,-.026),(.026,-.012),(.030,.004),(.028,.004),(.022,-.011),(0,-.026)],OR,20,rot=(-pi/2,0,0),cap=False)
    a.build(34); b=Part('A_vane',None,origin=(15-.32,0,3.09)); b.cyl((0,0,0),.011,.05,ST,14); b.tube([(0,-.16,.014),(0,.13,.014)],.0045,ST,10); b.box((0,.17,.030),(.003,.13,.085),OR,.001,1); b.lathe([(0,0),(.012,.01),(.014,.03),(0,.045)],BR,12,rot=(pi/2,0,0),c=(0,-.155,.014)); b.build(34)
def board():
    p=Part('V_board',origin=(18,0,0))
    for s in(-1,1): p.tube([(s*.26,.10,.02),(s*.26,.02,.82)],.016,DM,12); p.lathe([(0,0),(.06,0),(.062,.006),(.03,.022),(0,.026)],RU,18,c=(s*.26,.10,0)); p.tube([(s*.26,-.22,.02),(s*.26,.05,.45)],.012,DM,10); p.lathe([(0,0),(.05,0),(.052,.006),(.03,.02),(0,.022)],RU,18,c=(s*.26,-.22,0))
    p.tube([(-.26,.06,.40),(.26,.06,.40)],.010,DM,10)
    with p.at(0,0,.92,rx=-.78): p.box((0,0,0),(.74,.036,.50),BK,.010,3); p.box((0,-.016,0),(.70,.010,.46),YE,.004,2); p.box((0,-.0225,0),(.66,.004,.42),BK,.002,1); p.box((0,-.0252,0),(.640,.0012,.400),'SCR_board',0,uvr=(0,0,1,1),face='-y'); [bolt(p,(s*.338,-.0225,t*.218),.007,'y') for s in(-1,1) for t in(-1,1)]; p.box((0,.006,.268),(.76,.10,.012),YE,.004,2)
    p.colbox((0,0,.50),(.70,.34,1.0)); return p.build(34)
def peg():
    p=Part('V_peg',origin=(20,0,0)); p.lathe([(0,-.10),(.006,-.08),(.018,0),(.040,.004),(.040,.014),(.018,.022),(.016,.34),(.026,.345),(.026,.352)],BK,18); p.lathe([(.022,.352),(.026,.36),(.026,.425),(.022,.432),(0,.434)],'EMIT_ffd58a_4',18); p.lathe([(.029,.430),(.033,.436),(.026,.452),(0,.458)],YE,18); [p.cyl((.026*cos(a),.026*sin(a),.392),.0024,.085,BK,6) for a in [2*pi*i/5 for i in range(5)]]; [p.torus((0,0,z),.0178,.0045,YE,18,6) for z in(.12,.18,.24)]; return p.build(34)
# ---------------------------------------------------------------- the hide: ribs, canvas grown over with moss, a slit to look through, a floor on feet
def hide():
    p=Part('V_hide',origin=(24,0,0)); W,DP,H=1.75,2.7,2.25; r=random.Random(8)
    arc=lambda t,k=1.:( -W*cos(pi*t)*k, H*(sin(pi*t)**.72)*k )
    nr=5; Y=[-DP/2+DP*i/(nr-1) for i in range(nr)]
    for i,y in enumerate(Y):
        k=1.0 if i<nr-1 else .93; p.tube([(arc(j/22,k)[0],y,.14+arc(j/22,k)[1]) for j in range(23)],.020,(YE if i==0 else DM),12)
        for j in(5,11,17): c=arc(j/22,k); p.box((c[0],y,.14+c[1]),(.07,.055,.06),BR,.008,2)
        for s in(-1,1): p.lathe([(0,0),(.07,0),(.072,.008),(.034,.03),(.028,.14),(0,.14)],GR,18,c=(s*W*k,y,.06))
    for t in(3,8,14,19): p.tube([(arc(t/22,1 if q<nr-1 else .93)[0]*1.0,Y[q],.14+arc(t/22,1 if q<nr-1 else .93)[1]) for q in range(nr)],.011,DM,8)
    N=[(r.uniform(2,8),r.uniform(2,8),r.uniform(0,6)) for _ in range(7)]
    nz=lambda a,b:sum(sin(k*a+o)*cos(l*b+o*1.7) for k,l,o in N)/7
    def skin(u,v,o=.03): # sags between the ribs, laps over in front
        y=-DP/2-.10+(DP+.10)*v; q=(y+DP/2)/(DP/(nr-1)); f=abs(sin(pi*q)); k=1.02-.07*max(0,(y-Y[-2])/(Y[-1]-Y[-2])); c=arc(.03+.94*u,k); sag=.045*f*sin(pi*u); n=nz(u*6,v*5)*.012; return (c[0]*(1+o-sag*.5+n),y,.14+c[1]*(1+o-sag)+n)
    p.grid(lambda u,v:skin(u,v,.030),44,30,'cloth#6f8a7c',tile=.8); p.grid(lambda u,v:skin(u,v,.018),44,30,'cloth#4a5a55',tile=.8,flip=True)
    # back wall: canvas with a way in, the flap rolled up over it, and a slit to look out behind
    top=lambda x:.14+H*(max(0,1-(x/(W*.985))**2)**.5)**.72*.985; yb=DP/2-.004; DX=(-.47,.47); DH=1.98
    def wall(x0,x1,z0,z1,col,dy,fl): p.grid(lambda u,v:((x0+(x1-x0)*u),yb+dy+.018*sin(7*(x0+(x1-x0)*u))*sin(pi*v),(lambda x:z0+((z1 if z1 else top(x))-z0)*v)(x0+(x1-x0)*u)),14,8,col,tile=.8,flip=fl)
    for x0,x1,z0,z1 in((-W*.98,DX[0],.10,None),(DX[1],W*.98,.10,None),(DX[0],DX[1],DH,None)): wall(x0,x1,z0,z1,'cloth#5e7a6e',.008,True); wall(x0,x1,z0,z1,'cloth#46554f',-.008,False)
    for x in DX: p.tube([(x,yb,.12),(x,yb,DH)],.016,YE,10)
    p.tube([(DX[0],yb,DH),(DX[1],yb,DH)],.016,YE,10); p.tube([(DX[0]-.02,yb+.055,DH+.06),(DX[1]+.02,yb+.055,DH+.06)],.052,'cloth#5e7a6e',14); [p.torus((x,yb+.055,DH+.06),.054,.006,BK,18,6,'x') for x in(-.32,.32)]; [p.tube([(x,yb+.10,DH+.03),(x+.01,yb+.11,DH-.16)],.004,BK,6) for x in(-.32,.32)]
    p.box((-1.02,yb,1.42),(.62,.05,.24),DM,.01,2); p.box((-1.02,yb,1.42),(.54,.07,.16),'PLAIN_0a0e0f_.6_0',0)
    p.box((0,DP/2+.17,.045),(1.0,.30,.05),'tread#8c949a',.006,1)
    # moss and small plants that settled on it
    MO=['PLAIN_d0608f_.95_0','PLAIN_3f9a90_.95_0','PLAIN_e58fb0_.95_0','PLAIN_2f746f_.95_0','PLAIN_c24a7c_.95_0']; seeds=[(r.uniform(.06,.94),r.uniform(.02,.98)) for _ in range(34)]
    for i in range(230):
        q0=seeds[r.randrange(34)]; u=min(.97,max(.03,q0[0]+r.gauss(0,.035))); v=min(1.,max(.0,q0[1]+r.gauss(0,.07))); a=V(skin(u,v,.036)); t1=(V(skin(min(1,u+.02),v,.036))-V(skin(max(0,u-.02),v,.036))).normalized(); t2=(V(skin(u,min(1,v+.02),.036))-V(skin(u,max(0,v-.02),.036))).normalized(); n_=t1.cross(t2).normalized(); n_=n_ if n_.dot(a-V((0,a.y,.9)))>0 else -n_
        s=r.uniform(.03,.11)*(1.25 if .25<u<.75 else .85); q=[(r.randrange(2,8),r.uniform(0,6)) for _ in range(3)]; hh=r.uniform(.30,.62)
        def cl(x,y): th=2*pi*x; w=(1+.26*sum(sin(k*th+o) for k,o in q)/3); rr=s*sin(y*pi/2)**.8*w; k=s*hh*cos(y*pi/2)**.7*(1+.12*sin(th*7+y*11)); return a+t1*(rr*cos(th))+t2*(rr*sin(th))+n_*(k-.004)
        p.grid(cl,13,4,MO[(i*7+r.randrange(2))%5],closed_u=True)
        if v<.05: # threads that hang in the open front
            for j in range(3): x0=a+t1*r.uniform(-.05,.05); l=r.uniform(.05,.26); p.tube([x0,x0+V((r.uniform(-.01,.01),-.02,-l*.5)),x0+V((r.uniform(-.02,.02),-.015,-l))],.0024,MO[r.randrange(5)],5)
    # floor
    for i in range(9): x=-1.44+.36*i; p.box((x,0,.115),(.345,DP-.10,.030),'tread#8c949a',.004,1)
    for s in(-1,1): p.box((s*1.0,0,.075),(.06,DP-.12,.05),DM,.006,1); p.box((0,s*(DP/2-.09),.075),(3.2,.06,.05),DM,.006,1)
    for x in(-1.5,-.5,.5,1.5): [p.lathe([(0,0),(.075,0),(.078,.008),(.03,.03),(.022,.10),(0,.10)],RU,18,c=(x*.97,y,-.03)) for y in(-DP/2+.10,DP/2-.10)]
    p.box((0,-DP/2-.16,.045),(1.0,.30,.05),'tread#8c949a',.006,1); p.box((0,-DP/2-.02,.118),(3.1,.05,.036),YE,.004,1)
    # counter along the open front, for elbows
    p.box((-.98,-DP/2+.30,.98),(1.02,.30,.034),'wood#b08a5a',.008,2); p.box((.98,-DP/2+.30,.98),(1.02,.30,.034),'wood#b08a5a',.008,2); [p.tube([(s*x,-DP/2+.18,.13),(s*x,-DP/2+.18,.965)],.013,DM,10) for s in(-1,1) for x in(.52,1.42)]; [p.tube([(s*x,-DP/2+.40,.13),(s*x,-DP/2+.40,.965)],.013,DM,10) for s in(-1,1) for x in(.52,1.42)]
    p.box((-1.05,-DP/2+.30,1.004),(.24,.17,.012),'PLAIN_d9d2bd_.85_0',.002,1); p.tube([(-.86,-DP/2+.26,1.004),(-.72,-DP/2+.30,1.004)],.005,OR,8); p.lathe([(0,.004),(.034,.004),(.038,0),(.041,.012),(.041,.088),(.037,.090),(.036,.016),(0,.014)],OR,18,c=(1.16,-DP/2+.32,.997)); p.torus((1.21,-DP/2+.32,1.045),.022,.0055,OR,12,6,'y')
    p.tube([(-.9,0,2.13),(-.4,.02,2.10),(.4,-.02,2.10),(.9,0,2.13)],.005,RU,6,smoothn=6)
    for x in(-.5,.5): p.tube([(x,0,2.11),(x,0,2.02)],.004,RU,6); p.lathe([(0,.0),(.030,-.006),(.050,-.050),(.052,-.058),(.046,-.050),(.026,-.010)],YE,20,c=(x,0,2.03),cap=False); p.lathe([(0,-.068),(.018,-.060),(.024,-.042),(.014,-.022),(0,-.018)],'EMIT_ffd58a_4',14,c=(x,0,2.03))
    for s in(-1,1): p.colbox((s*1.66,0,.75),(.16,DP,1.3)); p.colbox((s*1.36,0,1.75),(.30,DP,.8),rot=(0,s*-.62,0)); p.colbox((s*.98,-DP/2+.30,.70),(1.02,.30,.62))
    [p.colbox((s*1.08,DP/2,1.0),(1.22,.10,1.9)) for s in(-1,1)]; p.colbox((0,DP/2,2.2),(1.6,.10,.40)); p.colbox((0,DP/2+.17,.035),(1.0,.30,.07)); p.colbox((0,0,2.36),(1.9,DP,.16)); p.colbox((0,0,.065),(3.2,DP-.1,.13)); p.colbox((0,-DP/2-.16,.035),(1.0,.30,.07))
    empty('P_hide',(24,-.6,.13)); return p.build(36)
hand(); cake(); tele(); bench(); lamp(); case_(); mast(); board(); peg(); hide()
def solids(): # one plain shape for every thing, standing at the thing's own foot
    D={}
    for o,t,d in K_.ALLCOLS: D.setdefault(o.name,(o,[]))[1].append((t,d))
    for n,(o,L) in D.items():
        bm=bmesh.new(); [bmesh.ops.create_cube(bm,size=1,matrix=t@M.Diagonal((*d,1))) for t,d in L]; me=bpy.data.meshes.new('SOL_'+n[2:]); me.materials.append(mat('darkmetal')); bm.to_mesh(me); bm.free(); q=bpy.data.objects.new('SOL_'+n[2:],me); bpy.context.scene.collection.objects.link(q); q.location=o.location; q.hide_render=True
    K_.ALLCOLS.clear()
solids()
if arg('shot'):
    os.makedirs(SCR,exist_ok=True); S_=SCR+'/ly_'
    if arg('small'): render(S_+'hand.jpg',(-.16,-.34,.20),(0,0,.06),60,samples=20); render(S_+'cake.jpg',(.28,-.16,.13),(.4,0,.012),70,samples=20)
    if arg('mid'): render(S_+'tele.jpg',(1.6,-1.5,1.7),(3,0,.95),40,samples=16); render(S_+'bench.jpg',(5.1,-1.7,1.2),(6,0,.40),40,samples=16); render(S_+'lamp.jpg',(8.3,-1.2,.9),(9,0,.32),45,samples=16); pass
    if arg('big'): render(S_+'case.jpg',(11.4,-1.1,1.1),(12,.1,.38),40,samples=16); render(S_+'mast.jpg',(13.1,-2.6,2.0),(15,0,1.65),30,samples=16); render(S_+'board.jpg',(17.4,-1.3,1.6),(18,0,.72),42,samples=16); render(S_+'hide.jpg',(20.6,-4.6,2.3),(24,0,1.1),36,samples=16); render(S_+'hidein.jpg',(26.6,4.4,2.0),(24,0,1.1),36,samples=16)
if not arg('noexp'): bake_ao([o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('SOL')],16,.5); export('lyprops')
