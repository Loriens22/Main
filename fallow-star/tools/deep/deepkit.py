"""Small things that can be carried, set down or found in the deep worlds. Metres, origin on the floor under the thing. Each part is called K_<name>."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
from craftlib import *
import random; random.seed(7); reset(); PARTS=[]
OR='paint#d8641e'; YE='paint#d9a21f'; WH='hull#dcd8cb'; DK='darkmetal'; ST='steel'; RU='rustmetal'; RB='rubber'; BR='verdigris'; CP='PLAIN_a8663a_.34_1'
def K(n): p=Part('K_'+n,origin=(len(PARTS)*6,0,0)); PARTS.append(p); return p
R=random.uniform
def jag(p,a,b,m,n=9,d=.05,t=.012): # a torn edge
    pass
# ---- the orange recorder: crash case, two reels under a window, handle, beacon
p=K('recorder'); p.box((0,0,.17),(.44,.32,.30),OR,.035,3); [p.box((x,0,.17),(.030,.335,.315),DK,.012,2) for x in(-.13,.13)]; [p.cyl((sx*.185,sy*.125,.325),.018,.02,ST,8) for sx in(-1,1) for sy in(-1,1)]
p.box((0,-.158,.18),(.20,.02,.12),DK,.01,2); [p.cyl((sx*.045,-.170,.18),.036,.012,'PLAIN_e8e0cc_.5_0',20,'y') for sx in(-1,1)]; [p.cyl((sx*.045,-.178,.18),.012,.01,DK,6,'y') for sx in(-1,1)]; p.tube([(-.12,0,.315),(-.12,0,.40),(-.08,0,.43),(.08,0,.43),(.12,0,.40),(.12,0,.315)],.014,RB,10,smoothn=4); p.cyl((.17,-.10,.345),.022,.05,'EMIT_ff7a30_5',12,bev=.008); p.tube([(-.22,.08,.12),(-.27,.10,.10),(-.30,.05,.04),(-.36,.10,.02)],.010,RB,8,smoothn=5); p.box((.0,.163,.18),(.26,.006,.12),'PLAIN_e9e2cf_.7_0',.002); [p.box((-.05+.02*(i%2),.168,.215-.025*i),(.13-.03*(i%2),.002,.008),DK) for i in range(4)]
for s in(-1,1): p.box((s*.225,0,.06),(.02,.20,.05),RB,.01,2)
# ---- salvage: a valve on a stub of pipe, a buckled plate, a gear with a shaft
p=K('scrap1')
with p.at(0,0,.12,ry=.25,rz=.5): p.lathe([(.085,-.34),(.105,-.34),(.105,-.30),(.075,-.30),(.075,-.12),(.11,-.10),(.13,0),(.11,.10),(.075,.12),(.075,.26),(.105,.26),(.105,.30),(.06,.30),(.06,-.34)],RU,24,'x',cap=False); [p.cyl((s*.32*(1 if s<0 else .875),.088*math.cos(a),.088*math.sin(a)),.010,.06,ST,6,'x') for s in(-1,1) for a in[i*pi/3 for i in range(6)]]; p.cyl((0,0,.17),.045,.14,BR,14); p.cyl((0,0,.27),.014,.10,ST,8); p.torus((0,0,.32),.12,.013,'paint#8a2a1c',28,8); [p.tube([(0,0,.32),(.12*math.cos(a),.12*math.sin(a),.32)],.009,'paint#8a2a1c',6) for a in(0,1.57,3.14,4.71)]
p=K('scrap2'); p.grid(lambda u,v:((u-.5)*.85,(v-.5)*.6*(1-.18*math.sin(u*5)),.10+.16*math.sin(u*4.2+v*2)*v+.05*math.sin(v*9)),18,12,'hull#7d9090'); p.grid(lambda u,v:((u-.5)*.85,(v-.5)*.6*(1-.18*math.sin(u*5)),.085+.16*math.sin(u*4.2+v*2)*v+.05*math.sin(v*9)),18,12,RU,flip=True); [p.cyl(((i/7-.5)*.80,-.27*(1-.18*math.sin(i/7*5)),.10+.05*math.sin(.05*9)+.01),.014,.02,ST,6) for i in range(8)]; p.tube([(-.3,-.1,.10),(-.1,.05,.16),(.12,.12,.22),(.36,.10,.16)],.016,'paint#a8261c',8,smoothn=5)
p=K('scrap3')
with p.at(0,0,.13,rx=.35):
    prof=[(.17,-.05),(.26,-.05),(.26,.05),(.17,.05)]; p.lathe(prof,DK,40,cap=False); p.lathe([(.05,-.03),(.17,-.03),(.17,.03),(.05,.03)],RU,30,cap=False); [p.box((.285*math.cos(a),.285*math.sin(a),0),(.055,.036,.096),DK,.008,1,rot=(0,0,a)) for a in[2*pi*i/20 for i in range(20)] if not 1.0<a<1.5]; p.cyl((0,0,.10),.05,.42,ST,18,bev=.008); p.cyl((0,0,.33),.032,.10,ST,14)
# ---- chewed metal: three pieces with the marks of a ring of teeth
for k in range(3):
    p=K('scrapmetal'+str(k)); q=[(0.52,.34),(.44,.40),(.60,.28)][k]
    def sh(u,v,o=0,k=k,q=q): x=(u-.5)*q[0]*1.6; y=(v-.5)*q[1]*1.6; r=math.hypot(x,y); a=math.atan2(y,x); e=1-.16*max(0,math.sin(a*11+k))*min(1,(r/q[0])**3*3); return(x*e,y*e,.10+.12*math.sin(x*5+k)*math.cos(y*4)+.05*math.sin(a*7)*r+o)
    m=['hull#c8c2ae','paint#4e6a74',YE][k]; p.grid(sh,20,16,m); p.grid(lambda u,v:sh(u,v,-.014),20,16,DK,flip=True)
    for i in range(9): a=i*.7+k; r=.12+.05*(i%2); p.lathe([(.020,0),(.026,.006),(.016,-.012),(0,-.02)],DK,8,c=(r*math.cos(a),r*math.sin(a)*.8,sh(.5+r*math.cos(a)/(q[0]*1.6),.5+r*math.sin(a)*.8/(q[1]*1.6))[2]+.004),cap=False)
    if k==0: # the other boot
        with p.at(.18,.10,.14,rx=1.35,rz=.6): p.lathe([(.055,.0),(.062,.10),(.068,.24),(.075,.30),(.07,.30)],'rubber#4a5a3a',18,cap=False); p.box((0,.07,.02),(.10,.25,.07),'rubber#4a5a3a',.035,4); p.box((0,.07,-.02),(.11,.27,.03),RB,.012,2); p.torus((0,0,.30),.072,.008,'PLAIN_c9b98a_.6_0',20,6)
# ---- probe two: white and yellow, four legs, a dish, polished by somebody
p=K('probe'); p.lathe([(0,.40),(.18,.40),(.24,.44),(.26,.52),(.26,.86),(.22,.94),(.12,.98),(0,.98)],WH,36); p.lathe([(.262,.60),(.272,.61),(.272,.72),(.262,.73)],YE,36,cap=False); [p.box((.268*math.cos(a),.268*math.sin(a),.79),(.016,.09,.05),DK,.006,1,rot=(0,0,a)) for a in[i*pi/4 for i in range(8)]]; p.cyl((0,0,1.06),.03,.18,ST,10); p.lathe([(.0,1.16),(.08,1.17),(.15,1.21),(.19,1.27),(.185,1.27),(.14,1.215),(.07,1.18),(0,1.17)],WH,28,cap=False); p.tube([(0,0,1.15),(0,0,1.36)],.007,ST,6); p.ball=None; p.cyl((0,0,1.37),.018,.03,'EMIT_ffe066_5',10)
for i in range(4):
    a=pi/4+i*pi/2; c,s=math.cos(a),math.sin(a); p.tube([(.22*c,.22*s,.62),(.42*c,.42*s,.52),(.60*c,.60*s,.06)],.018,ST,8); p.tube([(.20*c,.20*s,.46),(.47*c,.47*s,.38)],.011,DK,6); p.lathe([(0,.0),(.09,.01),(.085,.035),(.02,.06)],DK,16,c=(.61*c,.61*s,0)); p.torus((.42*c,.42*s,.52),.028,.010,YE,14,6,'x',rot=(0,0,a+pi/2))
p.box((.0,.27,.50),(.20,.02,.10),'PLAIN_d9d0b8_.6_0',.003); p.torus((0,.255,.66),.05,.012,DK,20,8,'y'); p.cyl((0,.255,.66),.045,.02,'GLASS_clear',18,'y')
# ---- hydrophone on its stand
p=K('mic'); [p.tube([(0,0,.70),(.42*math.cos(a),.42*math.sin(a),.03)],.014,ST,8) for a in(.5,2.6,4.7)]; [p.cyl((.42*math.cos(a),.42*math.sin(a),.02),.045,.03,RB,12) for a in(.5,2.6,4.7)]; p.cyl((0,0,1.05),.018,.80,ST,10); p.cyl((0,0,.72),.05,.09,DK,14,bev=.01); p.lathe([(0,1.40),(.05,1.41),(.07,1.46),(.07,1.66),(.05,1.72),(0,1.74)],RB,20); [p.torus((0,0,z),.071,.006,OR,22,6) for z in(1.48,1.56,1.64)]; [p.tube([(.10*math.cos(a),.10*math.sin(a),1.40),(.12*math.cos(a),.12*math.sin(a),1.58),(.06*math.cos(a),.06*math.sin(a),1.78)],.005,ST,6,smoothn=4) for a in[i*pi/3 for i in range(6)]]; p.cyl((0,0,1.36),.055,.05,OR,16,bev=.01); p.tube([(.05,0,.76),(.12,.02,.55),(.10,.10,.2),(.20,.18,.02),(.44,.12,.015)],.009,RB,6,smoothn=5); p.cyl((.052,0,.74),.012,.02,'EMIT_70ffb0_4',8,'x')
# ---- sulphide crust: a broken shell of chimney, gold inside
p=K('crust')
def cr(u,v,o=0): a=(u-.5)*2.3; z=v*.62; r=.42+.05*math.sin(a*7+z*9)+.03*math.sin(a*17+z*21)+.02*math.sin(z*37); e=.05*math.sin(a*9)*v**4; return((r-o)*math.sin(a),(r-o)*math.cos(a)-.34,z+e*3*(v>.9)+.03*math.sin(a*13)*(v<.1)+.05)
p.grid(cr,34,22,'rock#4a4238'); p.grid(lambda u,v:cr(u,v,.075+.02*math.sin(u*31)*math.sin(v*23)),34,22,'PLAIN_b88a34_.32_.8',flip=True)
for e in(0,1): p.grid(lambda u,v,e=e:cr(e,u,.09*v),18,3,'PLAIN_7a6a3a_.5_.5',flip=bool(e)); p.grid(lambda u,v,e=e:cr(u,e,.09*v),30,3,'PLAIN_7a6a3a_.5_.5',flip=not e)
for i in range(16): a=R(-.9,.9); z=R(.08,.55); q=V(cr(a/2.3+.5,(z-.05)/.62,.09)); s=R(.02,.05); p.box(q,(s,s,s*R(.8,1.5)),'PLAIN_d8b04a_.18_1',.003,1,rot=(R(0,3),R(0,3),R(0,3)))
# ---- fruit with weather in it
p=K('fruit'); p.lathe([(.36*math.sin(a),.40-.36*math.cos(a)*(1+.04*math.cos(3*a))) for a in[pi*i/18 for i in range(19)]],'GLASS_clear',36,cap=False)
for i in range(11): a=R(0,6.28); r=R(.04,.20); s=R(.05,.10); p.lathe([(s*math.sin(b),-s*.6*math.cos(b)) for b in[pi*j/8 for j in range(9)]],'PLAIN_dfe8ea_.9_0',14,c=(r*math.cos(a),r*math.sin(a),.52+R(-.05,.05)))
p.tube([(.02,0,.48),(.07,.02,.41),(.0,.03,.37),(.06,.01,.28),(.02,0,.22)],.007,'EMIT_bfeaff_9',5); p.tube([(.0,.03,.37),(-.07,.05,.32),(-.05,.06,.26)],.005,'EMIT_bfeaff_7',5); p.lathe([(0,.12),(.16,.14),(.22,.18),(.0,.17)],'PLAIN_3f6f88_.1_0',24); p.tube([(0,0,.75),(.01,0,.84),(.05,.02,.94)],.016,'drowned',8,smoothn=3)
for s in(-1,1): p.grid(lambda u,v,s=s:(s*(.02+.30*v)*1.0,(u-.5)*.17*math.sin(max(.02,v)*pi)**.7,.86+.10*math.sin(v*2.4)+.03*abs(u-.5)),6,10,'PLAIN_5a7a4a_.45_0'); p.grid(lambda u,v,s=s:(s*(.02+.30*v)*1.0,(u-.5)*.17*math.sin(max(.02,v)*pi)**.7,.858+.10*math.sin(v*2.4)+.03*abs(u-.5)),6,10,'PLAIN_7a8a5a_.5_0',flip=True)
# ---- one bristle of the broom, still bound with a turn of wire
p=K('broom')
for i in range(5): y=(i-2)*.05; p.tube([(-1.3,y,.06+.01*i),(-.4,y*1.4,.10),(.5,y*2.4+.03*i,.09),(1.35+.1*(i%3),y*4,.03+.06*(i%2))],.020-.002*(i%2),'PLAIN_5a4630_.42_0',8,smoothn=5)
for i in range(5): p.torus((-1.05+.045*i,0,.085),.13,.010,CP,18,6,'x')
p.tube([(-.84,.11,.13),(-.78,.18,.20),(-.70,.14,.24),(-.74,.07,.19),(-.82,.10,.12)],.009,CP,6,smoothn=5)
# ---- what is ours in Lost Property: thimble, pencil, boot, lid of the teapot
p=K('keepsake0'); p.lathe([(.055,0),(.062,.004),(.062,.014),(.054,.020),(.046,.075),(.036,.098),(.0,.106)],'PLAIN_c8c4b8_.24_1',32); [p.lathe([(.0030,0),(.0026,.0006),(0,.0004)],DK,8,c=((.0535-.09*(h-.03))*math.cos(a+.2*j),(.0535-.09*(h-.03))*math.sin(a+.2*j),h),rot=(0,pi/2,a+.2*j)) for j,h in enumerate((.034,.044,.054,.064)) for a in[i*2*pi/18 for i in range(18)]]
p=K('keepsake1'); p.cyl((0,0,.03),.028,.52,'paint#2f5f9a',6,'x'); p.lathe([(.028,.26),(.010,.33),(.004,.35),(0,.352)],'wood#d8b88a',6,'x',c=(0,0,.03)); p.lathe([(.0102,.33),(0,.353)],'PLAIN_2a55a8_.6_0',6,'x',c=(0,0,.03)); p.lathe([(.029,-.30),(.031,-.29),(.031,-.25),(.029,-.24)],'PLAIN_c9a24a_.3_1',14,'x',c=(0,0,.03)); p.lathe([(0,-.345),(.022,-.342),(.027,-.32),(.027,-.30)],'PLAIN_b8605a_.7_0',14,'x',c=(0,0,.03))
p=K('keepsake2'); p.lathe([(.060,.10),(.064,.18),(.070,.30),(.076,.34),(.070,.34),(.062,.30)],'rubber#4a5a3a',20,cap=False); p.box((0,.065,.065),(.115,.27,.10),'rubber#4a5a3a',.045,5); p.box((0,.065,.015),(.125,.29,.035),RB,.014,2); [p.box((0,-.03+.035*i,.0),(.12,.014,.012),RB) for i in range(7)]; p.torus((0,0,.34),.073,.008,'PLAIN_c9b98a_.6_0',22,6); p.tube([(-.02,-.07,.30),(-.02,-.10,.33),(.02,-.10,.33),(.02,-.07,.30)],.005,RB,6)
p=K('keepsake3'); p.lathe([(.0,.075),(.05,.070),(.11,.045),(.145,.018),(.15,.008),(.14,.0),(.12,.0),(.12,-.02),(.10,-.02),(.0,.05)],'slip#6a4a38',36,cap=False); p.lathe([(.010,.072),(.012,.085),(.026,.098),(.028,.112),(.018,.126),(0,.13)],'slip#6a4a38',20); p.torus((0,0,.022),.138,.003,'PLAIN_d8c08a_.4_.6',36,5)
# ---- a lit egg
p=K('egg'); p.lathe([(.24*math.sin(a),.25-.25*math.cos(a)) for a in[pi*i/16 for i in range(17)]],'GLASS_clear',30,cap=False); p.lathe([(.12*math.sin(a),.25-.13*math.cos(a)) for a in[pi*i/12 for i in range(13)]],'EMIT_cdb4ff_4',22); p.tube([(0,0,.38),(.03,.02,.46),(.0,.0,.52),(.05,.03,.60)],.010,'PLAIN_a89ad8_.4_0',6,smoothn=4); [p.tube([(.10*math.cos(a),.10*math.sin(a),.25),(.19*math.cos(a+.3),.19*math.sin(a+.3),.25+.09*math.sin(a*3))],.003,'EMIT_e8dcff_3',4) for a in[i*.9 for i in range(7)]]
# ---- sensor
p=K('sensor'); p.lathe([(0,.10),(.13,.10),(.16,.13),(.16,.26),(.13,.31),(.05,.33),(0,.33)],WH,28); p.torus((0,0,.20),.162,.012,OR,30,8); p.lathe([(.05,.33),(.05,.39),(.035,.42),(0,.425)],'EMIT_70ffb0_4',16)
for i in range(3): a=i*2.094; p.tube([(.12*math.cos(a),.12*math.sin(a),.12),(.27*math.cos(a),.27*math.sin(a),.16),(.33*math.cos(a),.33*math.sin(a),.0)],.013,ST,8); p.spike=None
# ---- the spoon: four metres sixty, worn on the left
p=K('spoon')
def bowl(u,v,o=0): a=u*2*pi; r=v; x=.56*r*math.sin(a)*(1-.10*math.cos(a)); y=1.05+.86*r*math.cos(a); wear=.05*max(0,-math.sin(a))*r**3; return(x*(1-wear*2.2),y,.10+.26*r**2.3-.0*r+o*(1-.0*r))
p.grid(lambda u,v:bowl(u,v),44,12,'PLAIN_b9b4a4_.22_1',closed_u=True); p.grid(lambda u,v:bowl(u,v,-.045),44,12,'PLAIN_a8a392_.28_1',closed_u=True,flip=True); p.grid(lambda u,v:bowl(u,1,-.045*v),44,1,'PLAIN_c9c4b4_.2_1',closed_u=True,flip=True)
def hand(u,v): a=u*2*pi; y=.26-3.0*v; w=.055+.13*max(0,v-.55)**1.4*2.0+.06*max(0,.12-v)*4; z=.34+.20*math.sin(v*pi)*(1-.3*v)-.28*max(0,v-.75)*1.0; e=1-max(0,v-.965)/.035; return(w*math.cos(a)*math.sqrt(max(.0,e)),y,z+.030*math.sin(a)*math.sqrt(max(0,e)))
p.grid(hand,20,50,'PLAIN_b9b4a4_.22_1',closed_u=True); [p.tube([(x*(.055+.13*max(0,v-.55)**1.4*2.0),.26-3.0*v,.373+.20*math.sin(v*pi)*(1-.3*v)-.28*max(0,v-.75)) for v in[.62+.03*i for i in range(12)]],.007,'PLAIN_8a8576_.4_1',5) for x in(-.7,.7)]; p.torus((0,-2.55,.245),.055,.010,'PLAIN_8a8576_.4_1',20,6)
# ---- ship's bell on a frame
p=K('bell'); [p.tube([(s*.42,.22,.0),(s*.30,0,1.18)],.026,'drowned',8) for s in(-1,1)]; [p.tube([(s*.42,-.22,.0),(s*.30,0,1.18)],.026,'drowned',8) for s in(-1,1)]; p.cyl((0,0,1.18),.032,.78,'drowned',10,'x'); [p.tube([(s*.38,-.14,.35),(s*.38,.14,.35)],.018,'drowned',8) for s in(-1,1)]; p.lathe([(.235,.44),(.245,.455),(.225,.50),(.175,.60),(.150,.74),(.135,.86),(.09,.93),(0,.95)],BR,32,cap=False); p.lathe([(.235,.44),(.20,.50),(.155,.60),(.13,.74),(.11,.86),(0,.92)][::-1],DK,32,cap=False); [p.torus((0,0,z),r,.007,BR,32,6) for z,r in((.53,.208),(.84,.139),(.81,.142))]; p.torus((0,0,1.0),.05,.016,BR,16,8,'y'); p.torus((0,0,1.10),.05,.013,ST,16,8,'x'); p.tube([(0,0,.88),(0,0,.46)],.010,ST,6); p.lathe([(0,.40),(.035,.42),(.04,.45),(.02,.48),(0,.485)],DK,12); p.tube([(0,0,.41),(.01,.01,.30),(-.01,.02,.18)],.009,'PLAIN_8a7a52_.9_0',6)
# ---- the jar with a label
p=K('jar'); p.lathe([(0,.0),(.30,.0),(.36,.03),(.38,.09),(.38,.82),(.36,.92),(.28,1.0),(.27,1.06),(.29,1.08),(.29,1.12)],'GLASS_clear',44,cap=False); p.lathe([(0,.04),(.34,.05),(.355,.09),(.355,.60),(.30,.63),(.18,.66),(0,.64)],'dirt#6a4a30',36); p.lathe([(0,1.17),(.24,1.16),(.31,1.12),(.36,1.04),(.40,.98),(.37,1.0),(.30,1.08),(.0,1.13)],'canvas#a8583e',40,cap=False); [p.torus((0,0,1.045+.012*i),.305,.010,'PLAIN_8a7a52_.9_0',30,6) for i in range(3)]; p.tube([(.30,.05,1.05),(.38,.10,1.0),(.40,.06,.90)],.008,'PLAIN_8a7a52_.9_0',6,smoothn=4); p.grid(lambda u,v:(.384*math.sin((u-.5)*1.25),-.384*math.cos((u-.5)*1.25),.30+.36*v+.012*math.sin(u*9)*(v>.9 or v<.1)),18,8,'PLAIN_e4d8b8_.85_0')
for i in range(4): p.tube([(.388*math.sin(a),-.388*math.cos(a),.58-.065*i+.014*math.sin(a*(31+7*i)+i)+.007*math.sin(a*67+i*2)) for a in[-.46+.02*k*(1 if i<3 else .55) for k in range(47)]],.0045,'PLAIN_2a2622_.8_0',4)
p.lathe([(0,.66),(.030,.67),(.036,.70),(.02,.74),(0,.75)],'drowned#c09a5a',14,c=(.05,-.06,0)); p.tube([(.05,-.06,.74),(.05,-.05,.80),(.08,-.06,.84)],.006,'PLAIN_9ac06a_.5_0',6,smoothn=4); p.grid(lambda u,v:(.08+.07*v,-.06+(u-.5)*.05*math.sin(max(.02,v)*pi),.84+.03*math.sin(v*3)),4,6,'PLAIN_9ac06a_.5_0'); p.grid(lambda u,v:(.08+.07*v,-.06+(u-.5)*.05*math.sin(max(.02,v)*pi),.839+.03*math.sin(v*3)),4,6,'PLAIN_9ac06a_.5_0',flip=True)
# ---- crate, tape, float
p=K('crate'); p.box((0,0,.34),(.92,.62,.60),'PLAIN_5a6a5a_.7_0',.02,2); [p.box((0,0,z),(.96,.66,.07),DK,.012,2) for z in(.06,.62)]; [p.box((sx*.44,sy*.29,.34),(.09,.09,.62),DK,.012,2) for sx in(-1,1) for sy in(-1,1)]; [p.box((x,-.315,.60),(.09,.03,.12),ST,.008,2) for x in(-.25,.25)]; p.tube([(-.13,-.325,.40),(-.13,-.37,.40),(.13,-.37,.40),(.13,-.325,.40)],.012,ST,8); p.box((.0,-.312,.26),(.34,.006,.14),'PLAIN_e4dcc4_.8_0',.002); p.box((-.10,-.316,.26),(.08,.004,.08),'PLAIN_b8442c_.8_0',.001); [p.torus((sx*.47,0,.36),.05,.010,RB,16,6,'x') for sx in(-1,1)]; p.cyl((.36,-.20,.655),.03,.05,'EMIT_ff9a4a_4',10,bev=.008)
p=K('tape'); p.box((0,0,.13),(.30,.20,.10),'PLAIN_3a4a58_.5_0',.03,3); [p.cyl((sx*.065,0,.182),.045,.006,'PLAIN_e8e0cc_.5_0',22) for sx in(-1,1)]; [p.cyl((sx*.065,0,.188),.015,.006,DK,6) for sx in(-1,1)]; p.box((0,-.07,.182),(.22,.045,.004),'PLAIN_e8e0cc_.8_0'); p.tube([(-.06,-.071,.186),(-.02,-.066,.186),(.0,-.075,.186),(.06,-.068,.186)],.002,'PLAIN_2a55a8_.6_0',4); p.torus((0,0,.10),.21,.045,OR,30,10); p.cyl((.0,.21,.17),.02,.08,'EMIT_ff9a4a_6',10,bev=.008); [p.box((.21*math.cos(a),.21*math.sin(a),.10),(.05,.10,.10),'PLAIN_e8e0cc_.6_0',.01,1,rot=(0,0,a)) for a in(.78,2.36,3.93,5.5)]
p=K('float'); p.lathe([(.0,-.62),(.20,-.58),(.46,-.42),(.62,-.12),(.62,.12),(.46,.42),(.20,.58),(0,.62)],OR,36,c=(0,0,0)); p.torus((0,0,0),.625,.05,WH,40,10); p.torus((0,0,-.70),.10,.03,ST,18,8,'x'); p.cyl((0,0,.72),.05,.24,ST,12); p.lathe([(0,.82),(.09,.83),(.10,.90),(.07,.98),(0,1.0)],'EMIT_ffb060_9',18); [p.torus((0,0,z),r,.012,DK,34,6) for z,r in((.42,.465),(-.42,.465))]; [p.tube([(.62*math.cos(a),.62*math.sin(a),.14),(.70*math.cos(a),.70*math.sin(a),.0),(.62*math.cos(a),.62*math.sin(a),-.14)],.012,ST,6,smoothn=4) for a in[i*pi/3 for i in range(6)]]
# ---- three parts of the Last Word: a reed, a coil, a horn
p=K('part0'); p.box((0,0,.05),(.22,1.5,.045),'PLAIN_b08a4a_.35_.9',.012,2); p.grid(lambda u,v:((u-.5)*.15,-.62+1.3*v,.085+.06*v*v),6,16,'PLAIN_c8a45c_.28_1'); p.grid(lambda u,v:((u-.5)*.15,-.62+1.3*v,.078+.06*v*v),6,16,'PLAIN_c8a45c_.28_1',flip=True); p.box((0,-.60,.095),(.24,.10,.05),ST,.01,2); [p.cyl((s*.08,-.60,.125),.015,.02,DK,6) for s in(-1,1)]
p=K('part1'); [p.torus((0,0,.10+.055*i),.34-.012*abs(i-4),.026,CP,40,10) for i in range(9)]; [p.box((.34*math.cos(a),.34*math.sin(a),.32),(.10,.04,.58),'PLAIN_3a2c22_.7_0',.01,1,rot=(0,0,a)) for a in(0,1.57,3.14,4.71)]; p.tube([(.35,.05,.10),(.48,.10,.06),(.56,.02,.03)],.022,CP,8,smoothn=4)
p=K('part2')
with p.at(0,0,.40,rx=-pi/2+.18): p.lathe([(.05,-.55),(.06,-.50),(.07,-.2),(.11,.1),(.20,.32),(.34,.48),(.42,.53),(.40,.545),(.33,.50),(.18,.33),(.095,.1),(.055,-.2),(.045,-.55)],BR,40,cap=False); p.torus((0,0,.535),.415,.018,BR,40,8); p.torus((0,0,-.35),.07,.014,BR,20,8)
for q in PARTS: q.build()
if arg('look'):
    from PIL import Image; T='/tmp/claude-0/s/694743953794/scratchpad/'; L=[]
    for i,q in enumerate(PARTS):
        o=q.obj; d=max(o.dimensions); render(T+f'dk{i}.jpg',(i*6+d*1.0,-d*1.35,d*.95),(i*6,0,o.dimensions.z*.42),42,(300,240),10); L.append(Image.open(T+f'dk{i}.jpg'))
    n=7; W=Image.new('RGB',(n*300,-(-len(L)//n)*240))
    for i,m in enumerate(L): W.paste(m,(i%n*300,i//n*240))
    W.save(T+'dk.jpg',quality=88)
else: bake_ao([p.obj for p in PARTS],24,.6); export('deepkit')
