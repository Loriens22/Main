"""the folding instrument beside the pilot's couch: bracket, two-link arm, triptych display. Every part is modelled about its own joint; the game moves the joints"""
import sys,math; from kit import *; from craftlib import *; reset()
A1,A2=.40,.37; W,H=.372,.279; ww=.176
CB='cabin#4b4c47'; LT='cabin#a7a18d'
def knuckle(p,c,r,w,ax='y',m='darkmetal'):
    p.cyl(c,r,w,m,28,ax,.004); s={'x':0,'y':1,'z':2}[ax]
    for q in(-1,1):
        d=list(c); d[s]+=q*(w/2+.002); p.cyl(d,r*.62,.006,'steel',24,ax,.0015); d[s]+=q*.003; p.cyl(d,r*.26,.006,'darkmetal',6,ax)
        for i in range(6):
            a=i*pi/3; e=list(c); e[s]+=q*(w/2+.0035); o=[k for k in range(3) if k!=s]; e[o[0]]+=math.cos(a)*r*.80; e[o[1]]+=math.sin(a)*r*.80; p.cyl(e,r*.085,.004,'steel',6,ax)
def link(n,L,w,h):
    """one arm link along +X: twin milled side plates, spacer tubes, gas strut, cable loom in clips"""
    p=Part(n)
    for s in(-1,1):
        o=[(0,-h*.5),(L*.18,-h*.62),(L*.82,-h*.44),(L,-h*.36),(L,h*.36),(L*.82,h*.44),(L*.18,h*.62),(0,h*.5)]
        with p.at(0,s*w/2,0): p.poly(o,LT,.006,'y',.0015)
        for i,x in enumerate((.26,.42,.58,.74)):
            r=h*(.23-.022*i); p.cyl((L*x,s*(w/2+.0032),0),r,.0022,'PLAIN_16181a_.7_.3',22,'y'); p.torus((L*x,s*(w/2+.0036),0),r,.0016,'steel',24,6,'y')
        for x in(.12,.90): p.cyl((L*x,s*(w/2+.0045),h*.18),.0034,.004,'steel',6,'y'); p.cyl((L*x,s*(w/2+.0045),-h*.18),.0034,.004,'steel',6,'y')
    for x in(.33,.66): p.cyl((L*x,0,0),.007,w,'steel',12,'y')
    p.cyl((L*.33,0,h*.02),.0095,L*.42,'steel',16,'x',.002); p.cyl((L*.68,0,h*.02),.0050,L*.34,'chrome' if 'chrome' in TILE else 'steel',12,'x')
    for k,(r,c) in enumerate(((.0046,'PLAIN_17181a_.75_0'),(.0036,'PLAIN_8a2f22_.6_0'),(.0036,'PLAIN_2d4a63_.6_0'))):
        y=-.009+.009*k; p.tube([(-.004,y,h*.44),(L*.14,y,h*.78),(L*.40,y,h*.70),(L*.72,y,h*.62),(L*.90,y,h*.60),(L+.004,y,h*.40)],r,c,8,smoothn=3)
    for x in(.24,.52,.80): p.box((L*x,0,h*(.76-.17*x)),(.010,.040,.017),'darkmetal',.003,2)
    knuckle(p,(0,0,0),h*.60,w+.012,'y'); return p
# bracket: plate, cradle hooks, turret (yaw axis z)
B=Part('dk_base'); B.box((-.030,0,-.02),(.012,.150,.210),CB,.006,3); B.box((-.022,0,-.02),(.008,.120,.180),'darkmetal',.003,2)
for y in(-.058,.058):
    for z in(-.105,.065): B.cyl((-.020,y,z),.0062,.008,'steel',6,'x')
B.cyl((0,0,-.052),.034,.050,'darkmetal',30,'z',.004); B.cyl((0,0,-.022),.030,.012,'steel',30,'z',.002); B.box((-.014,0,-.052),(.030,.062,.044),'darkmetal',.006,3); B.torus((0,0,-.030),.034,.0024,'PLAIN_c7a02c_.5_0',30,6)
for i in range(24): a=i*pi/12; B.box((math.cos(a)*.0335,math.sin(a)*.0335,-.066),(.004,.0016,.010 if i%3 else .016),'PLAIN_d8cfb8_.5_0',0,rot=(0,0,a))
B.tube([(-.02,.045,-.10),(.004,.052,-.12),(.010,.040,-.085),(.0,.020,-.018)],.006,'PLAIN_17181a_.75_0',8,smoothn=3)
L1=link('dk_l1',A1,.046,.056); L2=link('dk_l2',A2,.036,.046); knuckle(L2,(A2,0,0),.0185,.044,'y')
Y=Part('dk_yaw'); Y.box((0,0,-.006),(.050,.068,.022),'darkmetal',.005,3); [Y.box((0,s*.034,.012),(.046,.008,.050),'darkmetal',.004,2) for s in(-1,1)]
# head: origin at the wrist behind it, front looks to -Y
h=Part('dk_head'); fy=-.092
h.cyl((0,-.004,0),.0165,.050,'steel',20,'x',.002); h.box((0,-.024,0),(.060,.026,.054),'darkmetal',.006,3); h.cyl((0,-.040,0),.046,.012,'darkmetal',32,'y',.003)
h.box((0,-.063,-.012),(W+.036,.040,H+.082),LT,.012,4); h.box((0,-.0845,-.012),(W+.030,.008,H+.076),CB,.005,3)
for i in range(9): h.box((-.10+.025*i,-.0425,.085),(.012,.003,.060),'PLAIN_0c0d0e_.8_0',.001)
for s in(-1,1): h.box((s*.13,-.0420,-.09),(.070,.004,.050),'darkmetal',.002,2); [h.cyl((s*.13+q*.022,-.0385,-.09),.0075,.010,'steel',12,'y',.001) for q in(-1,0,1)]
h.box((0,-.0900,.018),(W+.010,.006,H+.010),'PLAIN_0b0c0d_.55_0',.002,2); h.box((0,fy-.0008,.018),(W,.002,H),'SCR_x_3d',0,uvr=(0,0,1,1),face='-y')
h.box((0,-.0885,-.139),(W+.004,.004,.026),'PLAIN_0b0c0d_.55_0',.001); h.box((0,-.0908,-.139),(W-.004,.001,.021),'SCR_x_ann',0,uvr=(0,0,1,1),face='-y')
for i in range(6):
    x=-.140+.056*i; h.cyl((x,-.0885,-.163),.0078,.006,'steel',18,'y',.0008); h.torus((x,-.0925,-.163),.0058,.0014,'darkmetal',16,6,'y')
for sx in(-1,1):
    for sz in(-.156,.140): h.cyl((sx*(W/2+.0075),-.0888,sz),.0046,.003,'steel',12,'y')
    h.cyl((sx*(W/2+.019),-.080,.012),.0075,H+.030,'steel',14,'z',.001); [h.cyl((sx*(W/2+.019),-.080,.012+q),.0100,.034,'darkmetal',16,'z',.0015) for q in(-.10,0,.10)]
    h.tube([(sx*(W/2-.03),-.0885,H/2+.030),(sx*(W/2-.03),-.120,H/2+.030)],.0001,'steel',4) if 0 else None
for s in(-1,1): h.tube([(s*(W/2+.004),-.070,-H/2-.062),(s*(W/2+.004),-.112,-H/2-.066),(s*(W/2-.05),-.120,-H/2-.066)],.0055,'steel',10,smoothn=2)
h.tube([(-(W/2-.05),-.120,-H/2-.066),((W/2-.05),-.120,-H/2-.066)],.0055,'steel',10); h.tube([(-(W/2-.07),-.120,-H/2-.066),((W/2-.07),-.120,-H/2-.066)],.0078,'rubber',12)
parts=[B,Y,L1,L2,h]; kids=[]
# side leaves on the piano hinges, screens towards the viewer when open
for n,s in(('l',-1),('r',1)):
    q=Part('dk_w'+n,origin=(s*(W/2+.019),-.080,.0)); c=s*(ww/2+.014)
    with q.at():
        [q.cyl((0,0,.012+z),.0100,.030,'darkmetal',16,'z',.0015) for z in(-.05,.05)]; q.box((s*.010,-.002,.012),(.016,.010,H*.80),'darkmetal',.002,2)
        q.box((c,.004,.004),(ww+.012,.018,H+.034),LT,.008,4); q.box((c,-.0062,.004),(ww+.008,.004,H+.030),CB,.002,2); q.box((c,-.0088,.018),(ww-.004,.003,H-.004),'PLAIN_0b0c0d_.55_0',.001); q.box((c,-.0106,.018),(ww-.010,.001,H-.010),'SCR_x_'+n,0,uvr=(0,0,1,1),face='-y')
        for i in range(4): q.cyl((c-.054+.036*i,-.0092,-.139),.0052,.004,'steel',14,'y',.0006); q.cyl((c-.054+.036*i,-.0120,-.139),.0040,.003,'PLAIN_2a2b28_.6_0',14,'y',.0006)
        for sx in(-1,1): [q.cyl((c+sx*(ww/2+.001),-.0088,z),.0032,.002,'steel',10,'y') for z in(-.146,.160)]
        q.box((s*(ww+.024),.000,-.03),(.008,.016,.060),'PLAIN_c7a02c_.5_0',.002,2)
    kids.append(q)
o=(0,-.0885,H/2+.030); q=Part('dk_hood',origin=o)
with q.at(): q.box((0,-.040,.0025),(W+.020,.080,.004),CB,.0015,2); [q.box((sx*(W/2+.007),-.036,-.008),(.003,.070,.020),CB,.001) for sx in(-1,1)]; q.cyl((0,0,0),.0045,W*.9,'steel',10,'x')
kids.append(q)
for i in range(6):
    o=(-.140+.056*i,-.0925,-.163); q=Part('dk_sw%d'%i,origin=o)
    with q.at(): q.lathe([(.001,.0),(.0030,.0),(.0026,.010),(.0040,.020),(.0036,.024),(.001,.0255)],'steel' if i else 'PLAIN_a3180f_.4_0',12,rot=(pi/2,0,0))
    kids.append(q)
E=[p.build() for p in parts]; hd=E[-1]
for q in kids: q.parent=hd; E.append(q.build())
if arg('ao'):
    for o in E:
        if o.name in('dk_base','dk_yaw','dk_l1','dk_l2'): bake_ao([o],18,.10)
    bake_ao([hd],18,.10); [bake_ao([o],14,.06) for o in E[5:]]
if arg('shot'):
    P={'dk_base':((0,0,0),(0,0,0)),'dk_yaw':((0,0,0),(0,0,0)),'dk_l1':((0,0,0),(0,-.5,0)),'dk_l2':((A1*math.cos(.5),0,A1*math.sin(.5)),(0,-.25,0))}
    for n,(l,r) in P.items(): o=bpy.data.objects[n]; o.location=l; o.rotation_euler=r
    hd.location=(A1*math.cos(.5)+A2*math.cos(.25),0,A1*math.sin(.5)+A2*math.sin(.25)); bpy.data.objects['dk_wl'].rotation_euler=(0,0,.35); bpy.data.objects['dk_wr'].rotation_euler=(0,0,-.35)
    render(SCR+'/dk0.jpg',(.75,-1.05,.55),(.62,0,.22),38,(900,620),24,sky_e=1.2); render(SCR+'/dk1.jpg',(.1,.9,.75),(.55,0,.22),40,(900,620),24,sky_e=1.2)
else: export('dockkit')
