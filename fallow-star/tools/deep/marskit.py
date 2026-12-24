"""Small things of the house under Mars: what is set down, carried, stolen back or left for somebody. Metres, origin on the floor. Each part is called K_<name>."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
from craftlib import *
import random; random.seed(23); reset(); PARTS=[]
OR='paint#d8641e'; YE='paint#d9a21f'; WH='hull#dcd8cb'; DK='darkmetal'; ST='steel'; RU='rustmetal'; RB='rubber'; BS='brass#e0b860'; BO='brass#a87a3a'; CP='PLAIN_a8663a_.34_1'; CI='castiron'; WD='wood#6a4428'; IV='PLAIN_e8e0cc_.55_0'; INK='PLAIN_2a2438_.7_0'; RED='paint#b8342a'
def K(n): p=Part('K_'+n,origin=(len(PARTS)*6,0,0)); PARTS.append(p); return p
R=random.uniform
def word(p,t,c,w,h,face='y'): # lettering that faces -y, or up
    if face=='y': p.grid(lambda u,v:(c[0]+(u-.5)*w,c[1],c[2]+(v-.5)*h),2,1,'DECAL_'+t,uvfn=lambda u,v:(u,v))
    else: p.grid(lambda u,v:(c[0]+(u-.5)*w,c[1]+(v-.5)*h,c[2]),2,1,'DECAL_'+t,uvfn=lambda u,v:(u,v))
def ring_(p,n,r,z,f): [f(r*math.cos(2*pi*i/n),r*math.sin(2*pi*i/n),z,2*pi*i/n) for i in range(n)]
def two(p,fn,nu,nv,m,m2=None,t=.004): p.grid(fn,nu,nv,m); p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]-t))(fn(u,v)),nu,nv,m2 or m,flip=True)
def bow(p,c,s,m): # a ribbon tied by somebody with big hands
    for d in(-1,1):
        L=[(0,0,0),(d*.5,.10,.42),(d*1.05,.02,.36),(d*1.10,-.08,.02),(d*.5,-.04,-.06),(0,0,0)]; Q=[V(c)+V(q)*s for q in L]
        def f(u,v,Q=Q): i=min(4,int(u*5)); k=u*5-i; e=k*k*(3-2*k); q=Q[i].lerp(Q[i+1],e); return tuple(q+V((0,(v-.5)*s*.42*(.35+.65*math.sin(max(.02,u)*pi)),0)))
        p.grid(f,22,3,m); p.grid(f,22,3,m,flip=True); g=lambda u,v,d=d:tuple(V(c)+V((d*(.10+.75*u)*s,(v-.5)*s*.36+.18*s*u,(-.05-.62*u+.12*math.sin(u*5+d))*s))); p.grid(g,12,3,m); p.grid(g,12,3,m,flip=True)
    p.lathe([(0,-.16*s),(.15*s,-.12*s),(.18*s,0),(.15*s,.12*s),(0,.16*s)],m,14,c=c)
# ---- a surveyor's peg: rod in red and white, plate, plumb line, flag
p=K('peg'); [p.tube([(0,0,.10),(.30*math.cos(a),.30*math.sin(a),.02)],.013,ST,6) for a in(.4,2.5,4.6)]; [p.cyl((.30*math.cos(a),.30*math.sin(a),.012),.032,.024,RB,12,bev=.004) for a in(.4,2.5,4.6)]; p.lathe([(0,0),(.012,.03),(.026,.10),(.026,.16)],ST,14)
for i in range(6): p.cyl((0,0,.30+.28*i),.024,.28,RED if i%2 else 'paint#ece6d6',16,cap=i in(0,5)); p.torus((0,0,.16+.28*i),.0245,.0025,DK,16,5)
p.lathe([(.0,1.84),(.030,1.845),(.034,1.87),(.028,1.90),(0,1.915)],'EMIT_ff6a40_5',14); p.cyl((0,-.030,1.36),.105,.010,BS,28,'y',bev=.003); p.torus((0,-.036,1.36),.098,.005,BO,28,6,'y'); word(p,'WREN',(0,-.0375,1.39),.13,.034); word(p,'11.0 M',(0,-.0375,1.345),.14,.036)
two(p,lambda u,v:(.026+.30*u,.02*math.sin(u*7+v),1.62+(v-.5)*.17*(1-u*.98)),10,4,'felt#c8402a',t=.001); p.tube([(0,.03,1.30),(0,.13,1.30)],.005,ST,6); p.tube([(0,.13,1.30),(0,.13,.36)],.0018,IV,4); p.lathe([(0,.24),(.016,.29),(.018,.33),(.008,.36),(0,.365)],BS,14,c=(0,.13,0))
# ---- the button off the coat, with the thread still in it
p=K('button'); p.lathe([(0,.0),(.40,.0),(.555,.03),(.60,.075),(.60,.12),(.565,.155),(.50,.15),(.44,.105),(.30,.085),(0,.085)],'agate#7a4a30',56); p.torus((0,0,.137),.525,.012,'PLAIN_2a1810_.2_0',56,6)
for sx in(-1,1):
    for sy in(-1,1): p.cyl((sx*.115,sy*.115,.082),.052,.014,'PLAIN_0a0605_.9_0',18); p.torus((sx*.115,sy*.115,.088),.055,.009,'agate#5a3422',18,6)
for k in range(5): d=(k-2)*.013; p.tube([(-.115+d,-.115,.075),(-.05+d,-.05,.120+.006*k),(.05+d,.05,.122+.006*k),(.115+d,.115,.075)],.0085,'PLAIN_a83a34_.9_0',6,smoothn=3); p.tube([(-.115,.115+d,.075),(-.05,.05+d,.128+.005*k),(.05,-.05+d,.126+.005*k),(.115,-.115+d,.075)],.0085,'PLAIN_a83a34_.9_0',6,smoothn=3)
p.tube([(.115,.115,.09),(.20,.24,.14),(.34,.30,.12),(.46,.42,.15),(.60,.40,.10),(.72,.52,.02),(.84,.46,.012),(.90,.56,.010)],.0085,'PLAIN_a83a34_.9_0',6,smoothn=4); [p.tube([(.90,.56,.010),(.90+R(.03,.09),.56+R(-.05,.09),.012)],.003,'PLAIN_a83a34_.9_0',4) for _ in range(4)]
# ---- ice cores: banded, in a tube, a different age in each
for k in range(3):
    p=K('core'+str(k)); T=[('cfe6ee','a8d0dc','e8f4f6'),('b9a08a','dfe4e2','a86a4a'),('9fc4c8','d8605a','e2ecec')][k]
    with p.at(0,0,.13):
        z=-.52
        for i in range(13): h=R(.05,.12) if i<12 else 0; h=min(h,.52-z); p.cyl((z+h/2,0,0),.075,h,f'PLAIN_{T[i%3]}_{.12+.1*(i%2):.2f}_0',22,'x',cap=False) if h>.01 else None; z+=h
        [p.cyl((s*.522,0,0),.075,.004,f'PLAIN_{T[0]}_.1_0',22,'x') for s in(-1,1)]; p.lathe([(.094,-.56),(.094,.56)],'GLASS_clear',26,'x',cap=False); [p.lathe([(0,s*.64),(.06,s*.64),(.105,s*.62),(.108,s*.55),(.096,s*.54)],OR if s>0 else ST,24,'x') for s in(-1,1)]; [p.torus((s*.545,0,0),.108,.007,DK,26,6,'x') for s in(-1,1)]; p.tube([(-.40,0,.105),(-.40,0,.17),(.40,0,.17),(.40,0,.105)],.011,RB,8,smoothn=3); [p.torus((s*.40,0,0),.102,.007,ST,24,6,'x') for s in(-1,1)]; p.box((0,-.096,.0),(.26,.003,.07),IV,.001); word(p,['LINEN~','GLASS~','NURSERY~'][k],(0,-.0995,0),.22,.05)
    [p.box((s*.36,0,.022),(.05,.22,.044),RB,.012,2) for s in(-1,1)]
# ---- what the trap is baited with: a battery, new, with a bow on it
p=K('bait'); p.box((0,0,.24),(.92,.52,.44),'PLAIN_1c1e22_.38_0',.03,3); p.box((0,0,.475),(.95,.55,.07),'paint#b02a24',.022,3); [p.box((x,sy*.262,.24),(.035,.014,.34),'PLAIN_1c1e22_.5_0',.004,1) for x in(-.36,-.24,-.12,0,.12,.24,.36) for sy in(-1,1)]; [p.cyl((x,.10,.515),.045,.022,'PLAIN_e0c040_.5_0',18,bev=.004) for x in(-.34,-.20,-.07,.07,.20,.34)]
for s,m in((-1,ST),(1,BS)): p.cyl((s*.38,-.16,.54),.034,.075,m,16,bev=.006); p.torus((s*.38,-.16,.512),.044,.010,'PLAIN_b02a24_.5_0' if s>0 else 'PLAIN_202428_.5_0',18,6)
p.box((-.265,-.280,.25),(.37,.006,.20),IV,.002); word(p,'FOR LITTLE KING~',(-.265,-.285,.295),.34,.050); word(p,'WITH LOVE~',(-.265,-.285,.215),.24,.050)
p.box((0,0,.245),(.965,.10,.455),'felt#c84a5a',.006,1); p.box((0,0,.245),(.10,.57,.455),'felt#c84a5a',.006,1); p.box((0,0,.512),(.98,.10,.012),'felt#c84a5a',.003); p.box((0,0,.513),(.10,.58,.012),'felt#c84a5a',.003); bow(p,(0,0,.60),.30,'felt#d05a68')
# ---- a gramophone needle, as long as an arm
p=K('needle')
with p.at(0,0,.06,ry=.05): p.lathe([(0,-.42),(.010,-.36),(.034,-.22),(.042,-.12),(.042,.36),(.036,.40),(0,.40)],'PLAIN_c4c8cc_.16_1',26,'x'); p.box((.24,0,.034),(.14,.05,.02),'PLAIN_9a9ea4_.3_1',.006,2); [p.torus((x,0,0),.0425,.004,'PLAIN_8a8e94_.3_1',24,5,'x') for x in(.30,.325,.35)]
p.box((.05,.0,.0),(.60,.30,.012),IV,.003); word(p,'LOUD TONE~',(.05,-.10,.0075),.40,.07,'z')
# ---- thermometers on enamel, for coal
for k in range(3):
    p=K('therm'+str(k)); p.lathe([(0,.0),(.012,.05),(.016,.40),(0,.42)],ST,12); p.box((0,0,.92),(.30,.045,1.06),['enamel#e6e0cc','enamel#c8d8d0','enamel#e2cfa8'][k],.022,3); [p.cyl((0,-.026,z),.012,.01,ST,8,'y') for z in(.44,1.40)]; p.lathe([(0,.52),(.040,.525),(.052,.56),(.042,.61),(.020,.635),(.018,1.34),(.010,1.37),(0,1.375)],'GLASS_clear',20,c=(0,-.050,0),cap=False)
    p.lathe([(0,.532),(.038,.545),(.040,.585),(.012,.625),(.010,.78+.14*k),(0,.782+.14*k)],'PLAIN_c02a2a_.1_0',16,c=(0,-.050,0)); [p.box((.055 if i%2 else .068,-.0245,.68+.045*i),(.035 if i%2 else .062,.003,.005),INK,0) for i in range(15)]; [p.tube([(-.10,-.0245,.70+.18*i),(-.07,-.0245,.73+.18*i),(-.09,-.0245,.75+.18*i)],.003,INK,4) for i in range(4)]; word(p,'COAL~',(0,-.0245,1.41),.15,.045)
    p.lathe([(0,1.44),(.06,1.45),(.075,1.475),(.05,1.50),(0,1.505)],BS,20); p.torus((0,0,1.54),.035,.008,BS,18,6,'y')
# ---- a draught vane: a tin bird on a spring that knows where the air comes from
p=K('vane'); p.lathe([(0,.0),(.24,.0),(.27,.02),(.25,.05),(.09,.08),(.05,.12),(0,.12)],CI,32); p.cyl((0,0,.62),.014,1.05,ST,12); p.tube([(.030*math.cos(i*.7),.030*math.sin(i*.7),.14+.0034*i) for i in range(64)],.005,ST,5)
for t,(x,y) in dict(N=(0,1),E=(1,0),S=(0,-1),W=(-1,0)).items(): p.tube([(0,0,.86),(x*.24,y*.24,.86)],.006,BO,6); word(p,t,(x*.27,y*.27-.006,.86),.07,.075); p.torus((x*.27,y*.27,.86),.045,.004,BO,20,5,'y')
def bird(u,v,s): x=-.40+.86*u; h=.02+.13*math.sin(min(1,u*1.12)*pi)**.8; return(x,s*.030*math.sin(max(.03,min(.97,v))*pi)*math.sin(max(.04,min(.96,u))*pi)**.5,1.24+(v-.5)*2*h+.10*(u>.72)*(u-.72)/.28)
for s in(-1,1): p.grid(lambda u,v,s=s:bird(u,v,s),26,12,'paint#c86a2a',flip=s>0)
p.lathe([(0,.0),(.020,.0),(.006,.07),(0,.09)],BS,10,'x',c=(.45,0,1.335)); [p.cyl((.375,s*.022,1.355),.010,.006,'PLAIN_141414_.2_0',10,'y') for s in(-1,1)]; [two(p,lambda u,v,i=i:(-.40-.34*u,(v-.5)*.05+.02*math.sin(u*8+i),1.24+(i-1)*.035-.05*u+.02*math.sin(u*9+i*2)),14,3,['felt#c8402a','felt#e0c890','felt#4a7a8a'][i],t=.001) for i in range(3)]; p.lathe([(0,1.12),(.024,1.12),(.024,1.15),(0,1.16)],BS,14); p.cyl((-.02,-.034,1.21),.045,.004,'EMIT_80ffc0_2.5',16,'y')
# ---- what the dumbwaiter lacks: a pulley, a counterweight, a rope
p=K('cog0')
with p.at(0,0,.42):
    p.lathe([(.30,-.075),(.375,-.070),(.385,-.055),(.325,-.018),(.325,.018),(.385,.055),(.375,.070),(.30,.075)],CI+'#b8a08a',48,'y',cap=False); p.lathe([(.05,-.07),(.095,-.07),(.095,.07),(.05,.07)],CI,24,'y',cap=False); p.lathe([(.30,-.05),(.31,0),(.30,.05)],CI,40,'y',cap=False); [p.box((.20*math.cos(a),0,.20*math.sin(a)),(.24,.050,.055),CI+'#b8a08a',.014,2,rot=(0,-a,0)) for a in[i*pi/3 for i in range(6)]]; p.cyl((0,0,0),.048,.34,ST,18,'y',bev=.006)
    for s in(-1,1): p.box((0,s*.115,.13),(.115,.026,.62),BO,.012,2); p.cyl((0,s*.135,0),.055,.03,BS,18,'y',bev=.005)
    p.box((0,0,.45),(.13,.26,.05),BO,.012,2); p.torus((0,0,.53),.065,.020,ST,22,8,'y')
p=K('cog1'); p.lathe([(0,.0),(.20,.0),(.225,.03),(.225,.74),(.20,.79),(.10,.83),(.055,.86),(0,.86)],CI+'#a89888',36); [p.torus((0,0,z),.226,.010,CI,36,6) for z in(.10,.68)]; p.torus((0,0,.93),.072,.022,ST,24,8,'y'); word(p,'BADGER',(0,-.231,.46),.30,.075); word(p,'AND ONE MORE',(0,-.231,.35),.30,.05); [p.lathe([(0,0),(.030,.0),(.022,.012),(0,.013)],RU,10,'y',c=(.21*math.cos(a),-.02-.21*abs(math.sin(a)),R(.15,.6)),rot=None) for a in(.6,2.4)]
p=K('cog2')
for l in range(5):
    r=.34-.012*(l%2); p.tube([((r+.012*math.sin(i*.9))*math.cos(i*2*pi/40+l*.7),(r+.012*math.cos(i*1.1))*math.sin(i*2*pi/40+l*.7),.05+.062*l) for i in range(41)],.036,'canvas#a88a5a',10)
    [p.tube([((r+.036*math.cos(b))*math.cos(a),(r+.036*math.cos(b))*math.sin(a),.05+.062*l+.036*math.sin(b)) for a,b in[(2*pi*(j+.0)/40+q*.045,q*.6+j) for q in range(5)]],.006,'canvas#8a6a40',4) for j in range(0,40,2)]
[p.tube([(.34*math.cos(a),.34*math.sin(a),-.0+.02),(.40*math.cos(a),.40*math.sin(a),.18),(.33*math.cos(a),.33*math.sin(a),.36),(.27*math.cos(a),.27*math.sin(a),.18),(.33*math.cos(a),.33*math.sin(a),.02)],.012,'felt#b8443a',6,smoothn=4) for a in(.5,2.6,4.7)]; p.tube([(.33,.0,.32),(.45,.12,.30),(.56,.10,.12),(.66,.20,.045),(.80,.16,.04)],.036,'canvas#a88a5a',10,smoothn=4); p.lathe([(.037,0),(.042,.02),(.042,.07),(0,.075)],CP,14,'x',c=(.79,.16,.04))
# ---- three parts of the Dinner Gong
p=K('gong0')
with p.at(0,0,.06,rx=.0): p.lathe([(0,.10),(.10,.095),(.13,.05),(.36,.035),(.50,.03),(.56,-.02),(.57,-.055)],'brass#c8925a',72,cap=False); p.lathe([(0,.090),(.10,.085),(.13,.040),(.36,.025),(.50,.020),(.55,-.025),(.558,-.055)],'brass#8a5a34',72,cap=False); [p.torus((0,0,.037-.002*i),.20+.07*i,.0035,BO,60,5) for i in range(5)]; p.torus((0,0,-.055),.564,.007,BO,72,6); [p.lathe([(0,.0),(.012,.0),(.010,.006),(0,.007)],'brass#8a5a34',8,c=(r*math.cos(a),r*math.sin(a),.037)) for r in(.24,.31,.38,.45) for a in[R(0,6.28) for _ in range(12)]]
[p.tube([(sx*.33,.46,.05),(sx*.35,.52,.10),(sx*.31,.62,.06),(sx*.36,.72,.02)],.010,'felt#8a2a2a',7,smoothn=4) for sx in(-1,1)]
p=K('gong1')
with p.at(0,0,.14): p.cyl((.12,0,0),.022,.92,WD,16,'x',r2=.030); p.lathe([(0,.66),(.030,.655),(.036,.60),(.030,.57)],BS,18,'x',cap=False); p.lathe([(.0,-.52),(.09,-.50),(.135,-.44),(.142,-.38),(.135,-.32),(.09,-.26),(.03,-.24)],'felt#d8cdb4',30,'x'); [p.torus((-.38+dx,0,0),.140,.006,'PLAIN_a83a34_.9_0',30,5,'x') for dx in(-.06,0,.06)]; p.tube([(.64,0,.0),(.72,.03,.04),(.76,-.03,-.03),(.70,-.05,-.08),(.63,-.02,-.02)],.007,'felt#8a2a2a',6,smoothn=4)
p=K('gong2')
for s in(-1,1): p.lathe([(.045,.05),(.060,.10),(.040,.16),(.034,.40),(.052,.48),(.034,.56),(.034,1.02),(.050,1.06),(.050,1.12),(.02,1.17),(0,1.20)],WD,20,c=(s*.52,0,0)); p.box((s*.52,0,.035),(.10,.50,.07),WD,.02,2); [p.lathe([(0,0),(.045,.01),(.050,.04),(.0,.06)],WD,14,c=(s*.52,y,-.0)) for y in(-.21,.21)]
p.box((0,0,1.09),(1.14,.055,.075),WD,.016,2); p.grid(lambda u,v:((u-.5)*.80,-.012,1.13+.17*math.sin(u*pi)*v+.02*math.sin(u*pi*5)*v),24,4,WD); p.grid(lambda u,v:((u-.5)*.80,.012,1.13+.17*math.sin(u*pi)*v+.02*math.sin(u*pi*5)*v),24,4,WD,flip=True); p.grid(lambda u,v:((u-.5)*.80,(v-.5)*.024,1.13+.17*math.sin(u*pi)+.02*math.sin(u*pi*5)),24,2,WD); p.box((0,0,.30),(1.04,.035,.05),WD,.01,2); [p.tube([(s*.30,0,1.05),(s*.30,-.035,1.02),(s*.30,-.02,.985),(s*.30,.012,.995)],.008,BS,8,smoothn=3) for s in(-1,1)]
# ---- a lump of sugar, half unwrapped
p=K('sugar'); p.box((0,0,.29),(.62,.62,.54),'PLAIN_f4f0e8_.65_0',.045,3); [p.box((R(-.30,.30),R(-.30,.30),.555),(R(.012,.03),)*3,'PLAIN_ffffff_.25_0',.002,1,rot=(R(0,3),R(0,3),R(0,3))) for _ in range(46)]; [p.box((s*.312,R(-.28,.28),R(.24,.52)),(R(.012,.026),)*3,'PLAIN_ffffff_.25_0',.002,1,rot=(R(0,3),R(0,3),R(0,3))) for s in(-1,1) for _ in range(18)]
def wrapf(u,v): a=u*2*pi; r=.345+.02*math.sin(a*4); q=max(abs(math.cos(a)),abs(math.sin(a))); z=.02+.30*v+.05*math.sin(a*3+1)*v+.03*math.sin(a*11)*v; o=1+.38*v**3*(1+.4*math.sin(a*7)); return(r*math.cos(a)/q*o*.95,r*math.sin(a)/q*o*.95,z-.12*v**4)
p.grid(wrapf,72,8,'PLAIN_dce4ea_.5_0',closed_u=True); p.grid(lambda u,v:(lambda q:(q[0]*.992,q[1]*.992,q[2]))(wrapf(u,v)),72,8,'PLAIN_4a78a8_.5_0',closed_u=True,flip=True); word(p,'ONE LUMP~',(0,-.352,.13),.42,.10)
# ---- the key of the eight-day clock
p=K('key')
with p.at(0,0,.15): p.lathe([(.046,-.78),(.060,-.775),(.060,-.60),(.046,-.58),(.042,-.30),(.055,-.27),(.055,-.21),(.040,-.18),(.040,.28),(.060,.31),(.060,.38),(.0,.40)],BS,26,'x',cap=False); p.box((-.785,0,0),(.012,.052,.052),'PLAIN_0a0806_.9_0',0)
def loop(p,cx,r,sx): p.tube([(cx+sx*r*math.sin(a)*.95+.0,r*1.12*math.cos(a)*1.0,.15) for a in[pi*i/22 for i in range(23)]],.030,BS,12)
for s in(-1,1): p.torus((.56,s*.155,.15),.125,.030,BS,34,12); p.lathe([(0,-.035),(.05,-.03),(.06,0),(.05,.03),(0,.035)],BO,16,c=(.56,s*.155,.15))
p.lathe([(0,-.05),(.07,-.045),(.085,0),(.07,.045),(0,.05)],BS,22,c=(.44,0,.15)); p.lathe([(0,-.045),(.05,-.04),(.06,0),(.05,.04),(0,.045)],BS,18,c=(.70,0,.15)); p.tube([(.56,.27,.15),(.60,.40,.10),(.50,.52,.03),(.62,.62,.02)],.012,'felt#8a2a2a',7,smoothn=4); p.lathe([(.028,0),(.034,.02),(.045,.12),(0,.02)],'felt#8a2a2a',12,'y',c=(.62,.62,.03)); [p.torus((-.42+.05*i,0,.15),.046,.006,BO,26,6,'x') for i in range(3)]
p.cyl((-.02,-.045,.15),.030,.006,IV,16,'y'); word(p,'8',(-.02,-.049,.15),.04,.045); [p.lathe([(0,0),(.05,.0),(.06,.03),(.05,.10),(0,.10)],WD,18,c=(x,0,0)) for x in(-.55,.30)]
# ---- the winding square of the clock: a brass shield on the wall, a steel square in it, and the marks of eight days
p=K('arbor'); p.lathe([(0,-.10),(.50,-.10),(.62,-.13),(.78,-.11),(1.30,-.07),(1.42,-.10),(1.52,-.09),(1.56,-.03),(1.56,0),(0,0)],BS,72,'y'); p.lathe([(0,-.24),(.40,-.24),(.47,-.21),(.50,-.10)],BS,48,'y',cap=False); p.box((0,-.52,0),(.34,.70,.34),ST,.035,3,rot=(0,.18,0)); p.box((0,-.88,0),(.30,.03,.30),'PLAIN_8a8e94_.35_1',.02,2,rot=(0,.18,0))
[p.box((1.14*math.sin(a),-.085,1.14*math.cos(a)),(.030 if i%8 else .07,.02,.16),'PLAIN_100e0c_.6_0',.004,1,rot=(0,a,0)) for i in range(64) for a in[2*pi*i/64] if i%8==0 or i%2==0]; [word(p,str(i+1)+'~',(.92*math.sin(a),-.0925,.92*math.cos(a)),.16,.17) for i in range(8) for a in[2*pi*(i+.5)/8]]
[p.cyl((1.40*math.sin(a),-.115,1.40*math.cos(a)),.055,.05,BO,14,'y',.008) for a in[2*pi*(i+.5)/6 for i in range(6)]]; p.tube([(.64*math.sin(a),-.13,.64*math.cos(a)) for a in np.linspace(-.6,3.6,30)],.018,'PLAIN_100e0c_.6_0',6); p.lathe([(.075,0),(.0,.17)],'PLAIN_100e0c_.6_0',3,'x',c=(.64*math.sin(3.6),-.13,.64*math.cos(3.6)),rot=(0,0,0))
[p.tube([(R(-.30,.30)+.55*math.sin(q),-.138,R(-.05,.05)+.62*math.cos(q)),(R(-.35,.35)+.75*math.sin(q+.4),-.125,.75*math.cos(q+.4))],.0035,'PLAIN_5a3f1a_.5_1',4) for q in[k*.7 for k in range(9)]]
# ---- a brass hook with a name over it
p=K('hook'); p.lathe([(0,-.030),(.26,-.030),(.30,-.012),(.30,.0),(0,.0)],WD,40,'y',c=(0,.03,.62)); p.lathe([(0,-.05),(.10,-.05),(.13,-.036),(.13,-.02)],BS,30,'y',c=(0,.03,.62)); p.tube([(0,-.01,.62),(0,-.20,.60),(0,-.33,.50),(0,-.34,.36),(0,-.22,.28),(0,-.10,.34),(0,-.09,.42)],.034,BS,14,smoothn=5); p.lathe([(0,.40),(.045,.41),(.055,.445),(.040,.48),(0,.49)],BS,18,c=(0,-.09,.0)); p.box((0,-.012,1.02),(.66,.03,.18),WD,.010,2); p.box((0,-.030,1.02),(.60,.008,.13),BS,.003); word(p,'BADGER~',(0,-.0355,1.02),.50,.10); [p.cyl((s*.27,-.035,1.02),.010,.008,BO,8,'y') for s in(-1,1)]; p.box((0,.03,.80),(.10,.03,.36),WD,.01,2); p.box((0,.10,.03),(.36,.30,.06),WD,.012,2); p.box((0,.06,.33),(.07,.03,.60),WD,.008,1)
# ---- Pell's boots: size nine, laces tied together, polished by somebody
p=K('boots')
for s in(-1,1):
    with p.at(s*.10,0,0,rz=s*.16):
        p.lathe([(.062,.10),(.066,.17),(.072,.26),(.078,.30),(.072,.31),(.064,.27)],'leather#c07a4a',22,cap=False); p.box((0,-.055,.070),(.108,.27,.095),'leather#c07a4a',.044,5); p.box((0,-.055,.018),(.120,.295,.036),RB,.014,2); [p.box((0,-.17+.034*i,.0),(.116,.013,.010),RB) for i in range(8)]; [p.cyl((q*.030,-.035-.016*i,.135-.012*i+.030),.0055,.006,BS,8) for q in(-1,1) for i in range(4)]; [p.tube([(-.030,-.035-.016*i,.169-.012*i),(.030,-.051-.016*i,.160-.012*i)],.004,'PLAIN_d8cba8_.9_0',5) for i in range(3)]; p.box((0,.070,.225),(.036,.006,.05),'leather#7a4a2c',.002)
p.tube([(-.07,-.03,.18),(-.04,-.10,.23),(.0,-.08,.20),(.03,-.11,.24),(.08,-.03,.18)],.005,'PLAIN_d8cba8_.9_0',5,smoothn=4); p.box((.0,-.20,.06),(.15,.004,.075),IV,.001,rot=(-.25,0,0)); word(p,'PELL~',(0,-.2045,.062),.12,.045)
# ---- a note on a tray, and the ink is wet
p=K('note'); two(p,lambda u,v:((u-.5)*.62*(1+.0*v),(v-.5)*.42,.035+.030*max(abs(2*u-1),abs(2*v-1))**8),24,18,'PLAIN_c8ccd0_.14_1'); p.tube([(.31*math.cos(a)*1.0/max(abs(math.cos(a)),abs(math.sin(a)))**.72,.21*math.sin(a)/max(abs(math.cos(a)),abs(math.sin(a)))**.72,.064) for a in[2*pi*i/60 for i in range(60)]],.008,'PLAIN_d4d8dc_.2_1',8,closed=True); [p.tube([(s*.29,-.06,.06),(s*.36,-.05,.10),(s*.36,.05,.10),(s*.29,.06,.06)],.009,'PLAIN_d4d8dc_.2_1',8,smoothn=4) for s in(-1,1)]
two(p,lambda u,v:(-.04+(u-.5)*.30,(v-.5)*.21,.045+.010*math.sin(u*3)),8,6,IV,t=.002); [p.tube([(-.16+.20*k/14*(1 if i<4 else .5),.065-.028*i+.006*math.sin(k*1.9+i),.056) for k in range(15)],.0022,'PLAIN_141c3a_.05_0',4) for i in range(5)]; p.cyl((.20,.06,.085),.036,.085,'GLASS_clear',18); p.cyl((.20,.06,.065),.032,.045,'PLAIN_101830_.08_0',18); p.lathe([(.036,.128),(.024,.135),(.022,.15)],'PLAIN_d4d8dc_.2_1',16,c=(.20,.06,0),cap=False); p.tube([(.21,-.10,.052),(.12,-.02,.065),(.03,.03,.078)],.007,'PLAIN_2a1c14_.3_0',8); [p.lathe([(0,0),(.05,0),(.04,.03),(0,.035)],'PLAIN_c8ccd0_.14_1',14,c=(sx*.2,sy*.12,0)) for sx in(-1,1) for sy in(-1,1)]
# ---- a number plate, for the other way round
p=K('plate'); p.box((0,0,.40),(.92,.024,.24),'PLAIN_e8c840_.4_0',.012,2); p.box((0,.006,.40),(.96,.020,.28),DK,.012,2); word(p,'REGDAB~',(0,-.0125,.40),.80,.17); [p.cyl((s*.41,-.014,.40),.014,.012,ST,6,'y') for s in(-1,1)]; [p.tube([(s*.30,.02,.30),(s*.30,.10,.10),(s*.30,-.12,.012),(s*.30,.16,.012)],.011,ST,6) for s in(-1,1)]
# ---- plant labels: bone, pencil, dates
for k in range(3):
    p=K('label'+str(k)); f=lambda u,v,k=k:((u-.5)*.30*(1 if v>.28 else max(.05,v/.28)),.018*math.sin(v*3+k)+.012*math.cos((u-.5)*3),v*1.30-.10); p.grid(f,8,20,'oldbone#e8dcc0'); p.grid(lambda u,v:(lambda q:(q[0],q[1]+.016,q[2]))(f(u,v)),8,20,'oldbone#e8dcc0',flip=True); p.cyl((0,.012,1.10),.018,.045,'PLAIN_1a1410_.9_0',12,'y'); p.tube([(0,-.02,1.10),(-.10,-.05,1.02),(-.14,-.04,.90)],.006,'PLAIN_a83a34_.9_0',5,smoothn=4)
    [word(p,t+'~',(0,-.012,.93-.13*i),.24,.085) for i,t in enumerate([('SOWN','TUESDAY'),('WATERED','TOMORROW'),('BADGER','HALF HARDY')][k])]
# ---- the heel of a loaf, on a saucer
p=K('crumb'); p.lathe([(0,.012),(.10,.012),(.19,.045),(.215,.065),(.20,.055),(.10,.030),(0,.028)],'slip#d8e0dc',36); p.torus((0,0,.058),.200,.0035,'paint#2f5488',36,5); 
def heel(u,v,k=1.): a=(u-.5)*pi; t=v*pi; r=.105*k*(1+.05*math.sin(a*5+t*3)); return(-.055+r*1.15*math.cos(a)*math.sin(t)**.7,r*1.05*math.sin(a),.068+.085*k*(1-math.cos(t))*(.5+.0*u)+.012*math.sin(a*2))
p.grid(heel,20,16,'crust#f0b060'); p.grid(lambda u,v:(-.055+.004*math.sin(u*31)*math.sin(v*23),.105*1.05*(u*2-1)*math.sin(max(.02,min(.98,v))*pi)**.7,.068+.085*(1-math.cos(v*pi))),16,14,'crust#fff4c8',flip=True)
[p.box((R(-.16,.16),R(-.16,.16),.050),(R(.008,.02),)*3,'crust#fff0b8',.003,1,rot=(R(0,3),R(0,3),0)) for _ in range(16)]
# ---- four slices in a rack
p=K('toast'); p.box((0,0,.055),(.34,.19,.012),'PLAIN_d4d8dc_.2_1',.004,1); [p.tube([(x,-.085,.06),(x,-.085,.17),(x,0,.24),(x,.085,.17),(x,.085,.06)],.005,'PLAIN_d4d8dc_.2_1',7,smoothn=5) for x in(-.15,-.09,-.03,.03,.09,.15)]; p.torus((0,0,.275),.030,.006,'PLAIN_d4d8dc_.2_1',18,6); [p.lathe([(0,0),(.016,.0),(.010,.04),(.006,.055)],'PLAIN_d4d8dc_.2_1',10,c=(sx*.15,sy*.08,0)) for sx in(-1,1) for sy in(-1,1)]
for i,x in enumerate((-.12,-.06,.0,.06)):
    with p.at(x+.0,0,.145,ry=.05*(i%2)): p.box((0,0,-.01),(.022,.145,.13),'crust#f0b060',.012,3); [p.box((s*.0115,0,-.01),(.002,.122,.105),'crust#fff0b8',.001) for s in(-1,1)]; p.cyl((0,0,.045),.066,.021,'crust#f0b060',18,'x',bev=.005)
# ---- pins: a safety pin, a cushion of them, a paper of drawing pins
p=K('pins0'); p.tube([(-.42,.0,.03),(-.10,.0,.032),(.24,.02,.034),(.36,.03,.035)],.013,'PLAIN_c4c8cc_.18_1',10); p.tube([(-.42,.12,.03),(.0,.13,.034),(.34,.10,.035)],.013,'PLAIN_c4c8cc_.18_1',10); p.torus((-.45,.06,.032),.060,.013,'PLAIN_c4c8cc_.18_1',22,8); p.lathe([(0,-.05),(.055,-.045),(.075,.0),(.070,.08),(.045,.13),(0,.14)],BS,20,'x',c=(.34,.065,.045)); p.box((.30,.065,.045),(.06,.17,.06),BS,.018,3)
p=K('pins1'); p.lathe([(.30*math.sin(a)*(1+.0),.20-.19*math.cos(a)*(1 if a<1.57 else .86)) for a in[pi*i/18 for i in range(19)]],'felt#c03a2e',48); [p.tube([(.305*math.sin(t)*math.cos(a),.305*math.sin(t)*math.sin(a),.20-.195*math.cos(t)*(1 if t<1.57 else .86)) for t in[.2+2.8*i/12 for i in range(13)]],.007,'PLAIN_4a8a4a_.9_0',5) for a in[i*pi/4 for i in range(8)]]; [two(p,lambda u,v,a=a:((.04+.16*u)*math.cos(a+(v-.5)*.6*(1-u)),(.04+.16*u)*math.sin(a+(v-.5)*.6*(1-u)),.375+.02*math.sin(u*3)-.03*u),6,3,'felt#4a8a4a',t=.002) for a in[i*2*pi/6 for i in range(6)]]
for i in range(15):
    t=R(.2,1.25); a=R(0,6.28); d=V((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)*.86)); b=V((0,0,.20))+d*.18; e=V((0,0,.20))+d*R(.44,.60); p.tube([tuple(b),tuple(e)],.0035,'PLAIN_c4c8cc_.18_1',5); p.lathe([(0,-.020),(.016,-.012),(.020,0),(.016,.012),(0,.020)],['PLAIN_e8e0cc_.2_0','PLAIN_3a6aa8_.2_0','PLAIN_d8a030_.2_0','PLAIN_2a2a2e_.2_0'][i%4],12,c=tuple(e))
p=K('pins2'); p.box((0,0,.030),(.62,.42,.05),'PLAIN_3a5a7a_.7_0',.012,2); two(p,lambda u,v:((u-.5)*.66,(v-.5)*.46,.062+.03*max(0,u-.8)**2*40*(v-.2)),14,6,IV,t=.003); word(p,'PINS~',(-.19,-.17,.066),.20,.07,'z')
for i in range(20): x=-.24+.12*(i%5); y=-.09+.085*(i//5); s=R(-.01,.01); (p.lathe([(0,.0),(.030,.0),(.034,.004),(.024,.014),(0,.018)],BS,16,c=(x+s,y-s,.068)) if i not in(7,13) else p.cyl((x,y,.066),.005,.003,'PLAIN_0a0806_.9_0',8))
p.lathe([(0,.0),(.034,.0),(.024,.010),(0,.014)],BS,16,c=(.38,.10,.0)); p.lathe([(.004,.014),(.004,.05),(0,.07)],ST,8,c=(.38,.10,.0))
# ---- Pell's case, and Pell's lamp
p=K('case'); p.box((0,0,.24),(.68,.22,.44),'leather#d09058',.022,3); [p.box((x,0,.24),(.045,.232,.452),'leather#7a4a2c',.008,2) for x in(-.20,.20)]; [p.box((sx*.32,sy*.10,z),(.06,.05,.06),BO,.010,2) for sx in(-1,1) for sy in(-1,1) for z in(.045,.435)]; p.tube([(-.09,0,.46),(-.08,0,.51),(.08,0,.51),(.09,0,.46)],.014,'leather#7a4a2c',10,smoothn=4); [p.box((s*.13,-.114,.36),(.05,.010,.05),BS,.004) for s in(-1,1)]; p.box((.02,-.113,.17),(.22,.003,.10),IV,.001); word(p,'M. PELL~',(.02,-.1155,.17),.19,.055); p.box((-.27,-.113,.33),(.10,.003,.07),'PLAIN_b8584a_.7_0',.001,rot=(0,.15,0)); p.box((.28,-.113,.10),(.08,.003,.08),'PLAIN_4a7a8a_.7_0',.001,rot=(0,-.2,0))
p=K('lantern'); p.lathe([(0,.0),(.085,.0),(.095,.02),(.090,.07),(.06,.085),(0,.09)],BO,24); p.lathe([(.055,.09),(.075,.12),(.082,.18),(.070,.25),(.050,.28)],'GLASS_clear',24,cap=False); p.lathe([(0,.11),(.018,.13),(.024,.16),(.012,.21),(0,.235)],'EMIT_ffc070_14',14); p.lathe([(.070,.275),(.075,.29),(.050,.33),(.030,.35),(.034,.37),(0,.38)],BO,22); [p.tube([(.085*math.cos(a),.085*math.sin(a),.07),(.098*math.cos(a),.098*math.sin(a),.18),(.072*math.cos(a),.072*math.sin(a),.285)],.005,BO,6,smoothn=3) for a in(.8,2.36,3.93,5.5)]; p.tube([(-.075,0,.30),(-.095,0,.40),(0,0,.48),(.095,0,.40),(.075,0,.30)],.005,ST,6,smoothn=5)
for q in PARTS: q.build()
if arg('look'):
    from PIL import Image; T='/tmp/claude-0/s/694743953794/scratchpad/'; L=[]; only=[a for a in sys.argv if a.startswith('only=')]; only=only[0][5:].split(',') if only else None
    for i,q in enumerate(PARTS):
        if only and not any(q.name[2:].startswith(o) for o in only): continue
        o=q.obj; d=max(o.dimensions); render(T+f'dk{i}.jpg',(i*6+d*.75,-d*1.5,d*.95),(i*6,0,o.dimensions.z*.42),42,(400,320),10); L.append(Image.open(T+f'dk{i}.jpg'))
    n=6; W=Image.new('RGB',(min(n,len(L))*400,-(-len(L)//n)*320))
    for i,m in enumerate(L): W.paste(m,(i%n*400,i//n*320))
    W.save(T+'dk.jpg',quality=88)
else: bake_ao([p.obj for p in PARTS],24,.6); export('marskit')
