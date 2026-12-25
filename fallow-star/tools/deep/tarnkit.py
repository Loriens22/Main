"""Things out of the far fields of Tarn, small enough for the claw: a letter, a ticket, a tooth. And what COOT may wear on the bow. Metres, origin on the floor. Each part is K_<name>, the figureheads fig1..fig5."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
from bigkit import *
from sculpt import noise,ss,seg
random.seed(29); PARTS=[]
DK='darkmetal'; ST='steel'; RB='rubber'; BS='brass#e0b860'; BO='brass#a87a3a'; IV='PLAIN_e8e0cc_.55_0'; PAP='PLAIN_ece2c8_.8_0'; SIL='PLAIN_c4c8cc_.18_1'; INK='PLAIN_20202c_.7_0'
def K(n): CUR[0]=None; p=Part('K_'+n,origin=(len(PARTS)*6,0,0)); PARTS.append(p); return p
def word(p,t,c,w,h,face='y',s=1):
    if face=='y': p.grid(lambda u,v:(c[0]+(u-.5)*w,c[1],c[2]+(v-.5)*h),2,1,'DECAL_'+t,uvfn=lambda u,v:(u,v))
    else: p.grid(lambda u,v:(c[0]+(u-.5)*w,c[1]+(v-.5)*h,c[2]),2,1,'DECAL_'+t,uvfn=lambda u,v:(u,v))
def two(p,fn,nu,nv,m,m2=None,t=.004): p.grid(fn,nu,nv,m); p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]-t))(fn(u,v)),nu,nv,m2 or m,flip=True)
def lay(p,f,c,w,h,t,o=.004): p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]+o))(f(c[0]+(u-.5)*w,c[1]+(v-.5)*h)),8,3,'DECAL_'+t,uvfn=lambda u,v:(u,v)) # writing on a bent sheet
def ball(p,c,r,m,n=14,s=(1,1,1)): p.grid(lambda u,v:(c[0]+r*s[0]*math.cos((v-.5)*pi)*math.cos(u*2*pi),c[1]+r*s[1]*math.cos((v-.5)*pi)*math.sin(u*2*pi),c[2]+r*s[2]*math.sin((v-.5)*pi)),n,max(5,n//2),m,closed_u=True)
C_=lambda h,r=.6:f'PLAIN_{h}_{r}_0'
# ---- a letter: laid paper, a flap that has been licked, a stamp, a postmark, a seal
p=K('letter'); lf=lambda x,y:(x,y,.055+.05*(x*1.6)**2+.030*math.sin(y*5+x*3)*.5)
p.grid(lambda u,v:lf((u-.5)*1.24,(v-.5)*.80),26,16,PAP); p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]-.034*math.sin(pi*max(.02,min(.98,u)))*math.sin(pi*max(.02,min(.98,v)))-.004))(lf((u-.5)*1.24,(v-.5)*.80)),26,16,PAP,flip=True)
two(p,lambda u,v:(lambda q:(q[0],q[1],q[2]+.010))(lf(.49+(u-.5)*.17,.265+(v-.5)*.20)),18,18,C_('f4eee0','.7'),t=.003); two(p,lambda u,v:(lambda q:(q[0],q[1],q[2]+.0125))(lf(.49+(u-.5)*.145,.265+(v-.5)*.172)),10,10,C_('8a2f3a','.5'),t=.002)
for i in range(9):
    for s in(-1,1): q=lf(.49+(i-4)*.0195,.265+s*.100); p.cyl((q[0],q[1],q[2]+.0118),.0062,.003,C_('d8cdb0'),8)
for a in range(24): t=a*2*pi/24; e=(a+1)*2*pi/24; p.tube([(lambda q:(q[0],q[1],q[2]+.016))(lf(.455+.045*math.cos(k)*1.02,.265+.060*math.sin(k))) for k in(t,e)],.0035,'EMIT_ffe6b0_.6',5) if a%6!=5 else None
for k in range(4): p.tube([(lambda q:(q[0],q[1],q[2]+.013))(lf(.08+.26*j/12,.20+.045*k+.012*math.sin(j*1.1+k))) for j in range(13)],.0032,INK,4)
lay(p,lf,(-.10,.045),.62,.11,'THE NEIGHBOURS~',.0075); lay(p,lf,(-.14,-.090),.54,.085,'STATION, ON THE SAND~',.0075); lay(p,lf,(-.20,-.210),.40,.075,'BY HAND~',.0075)
p.tube([(lambda q:(q[0],q[1],q[2]-.006))(lf(x,y)) for x,y in((-.62,.40),(0,-.02),(.62,.40))],.007,C_('d2c6a6'),5)
for i in range(3): p.tube([(lambda q:(q[0],q[1],q[2]+.012))(lf(-.52+.05*i+.02*math.sin(k),-.33+.035*k)) for k in range(4)],.0028,C_('b02a24'),4)
# ---- a pot of jam, with its hat on
def jam(n,fruit,lab,hat):
    p=K(n); O=[(0,0),(.24,0),(.285,.025),(.300,.07),(.305,.48),(.285,.545),(.250,.575),(.250,.60),(.268,.605),(.268,.64)]
    p.lathe(O,'GLASS_clear',44,cap=False); p.lathe([(0,.030),(.24,.034),(.276,.07),(.283,.47),(.262,.525),(.2,.530),(0,.518)],f'PLAIN_{fruit}_.12_0',40)
    for i in range(16): a=i*2.4; z=.08+.026*i; ball(p,(.262*math.cos(a),.262*math.sin(a),z),.030+.012*(i%3),f'PLAIN_{fruit}_.25_0',10,(1,1,1.2))
    for i in range(12): # facets of the pressed glass
        a=i*pi/6; p.tube([(.306*math.cos(a),.306*math.sin(a),.09),(.310*math.cos(a),.310*math.sin(a),.28),(.306*math.cos(a),.306*math.sin(a),.47)],.0055,'GLASS_clear',6)
    def cap(u,v,o=0): a=u*2*pi; r=.04+v*.43; g=1+.09*max(0,r-.28)*7*math.sin(a*14+.6*math.sin(a*3)); z=.690-.35*max(0,r-.10)**2 if r<.262 else .682-.9*(r-.262)-.4*max(0,r-.36)+.026*math.sin(a*14+1)*max(0,r-.27)*8; return(r*g*math.cos(a) if r>.275 else r*math.cos(a),r*g*math.sin(a) if r>.275 else r*math.sin(a),z-o)
    ck=lambda u,v:(f'cloth#{hat}' if (int(u*28)%2)^(int(v*9)%2) else 'cloth#efe6d2'); p.grid(cap,112,18,'cloth#efe6d2',closed_u=True,mfn=ck,flip=True); p.grid(lambda u,v:cap(u,v,.006),112,18,'cloth#efe6d2',closed_u=True); p.cyl((0,0,.688),.045,.006,'cloth#efe6d2',18)
    [p.torus((0,0,.628+.010*i),.284,.0072,C_('c8b07a','.9'),44,6) for i in range(3)]; p.tube([(.284,.02,.64),(.35,.05,.62),(.36,.12,.66),(.31,.10,.63),(.35,.02,.56),(.37,-.02,.48)],.0072,C_('c8b07a','.9'),6,smoothn=4); p.tube([(.284,.0,.64),(.34,-.06,.65),(.36,-.12,.60),(.35,-.08,.50)],.0072,C_('c8b07a','.9'),6,smoothn=4)
    lb=lambda x,z,o=0:(math.sin(x/.31)*(.312+o),-math.cos(x/.31)*(.312+o),z); p.grid(lambda u,v:lb((u-.5)*.36,.17+.20*v),14,4,PAP); [p.tube([lb(-.165+.33*i/10,z,.002) for i in range(11)],.0026,C_('b8564a'),4) for z in(.183,.357)]
    p.grid(lambda u,v:lb((u-.5)*.30,.285+(v-.5)*.075,.003),10,1,'DECAL_'+lab,uvfn=lambda u,v:(u,v)); p.grid(lambda u,v:lb((u-.5)*.16,.215+(v-.5)*.05,.003),8,1,'DECAL_1961~',uvfn=lambda u,v:(u,v))
jam('jampot0','5a0a1e','DAMSON~','a83a34'); jam('jampot1','9a4a08','APRICOT~','3f6f9a'); jam('jampot2','2a1038','BRAMBLE~','4a7a52')
# ---- a pocket watch, going
p=K('watch')
with p.at(0,0,.115,rx=.06):
    p.lathe([(0,-.095),(.20,-.088),(.36,-.062),(.415,-.02),(.425,.0),(.415,.02),(.392,.034),(.380,.030),(.378,.012)],SIL,64); [p.tube([(.427*math.cos(a),.427*math.sin(a),-.010),(.427*math.cos(a),.427*math.sin(a),.010)],.0035,SIL,4) for a in[i*2*pi/120 for i in range(120)]]
    p.lathe([(.378,.012),(.372,.014),(0,.016)],'PLAIN_f2ead6_.35_0',64); p.lathe([(.374,.030),(.30,.056),(.16,.070),(0,.074)],'GLASS_clear',48,cap=False); p.lathe([(.374,.013),(.374,.019),(.366,.019)],BO,64,cap=False)
    for i in range(60): a=i*pi/30; r=.352; L_=.022 if i%5==0 else .010; p.box(((r-L_/2)*math.sin(a),(r-L_/2)*math.cos(a),.0168),(.006 if i%5==0 else .0024,L_,.002),INK,rot=(0,0,-a))
    for i,t in enumerate(['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']):
        a=i*pi/6
        with p.at(.285*math.sin(a),.285*math.cos(a),.0175,rz=-a): p.grid(lambda u,v,t=t:((u-.5)*.022*(1.4+len(t)),(v-.5)*.062,0),2,1,'DECAL_'+t+'~',uvfn=lambda u,v:(u,v))
    p.torus((0,-.17,.0172),.072,.0022,INK,30,5); [p.box((.066*math.sin(a),-.17+.066*math.cos(a),.0172),(.0018,.008,.001),INK,rot=(0,0,-a)) for a in[i*pi/6 for i in range(12)]]; p.box((.018,-.150,.019),(.003,.055,.0015),INK,rot=(0,0,-.75)); word(p,'K. OYELARAN~',(0,.120,.0176),.20,.036,'z')
    def hand(a,L_,w): # a spade hand
        with p.at(0,0,.024,rz=-a): p.poly([(-w*.35,-.04),(w*.35,-.04),(w*.28,L_*.62),(w*1.2,L_*.72),(w*.8,L_*.82),(0,L_),(-w*.8,L_*.82),(-w*1.2,L_*.72),(-w*.28,L_*.62)],'PLAIN_1c2438_.25_.4',.004)
    hand(5.2,.22,.022); hand(1.05,.32,.017); p.lathe([(0,.020),(.018,.020),(.016,.034),(0,.037)],BO,14)
    p.lathe([(.026,.0),(.030,.03),(.024,.05)],SIL,16,'y',c=(0,.42,0)); p.lathe([(0,.0),(.040,.0),(.046,.012),(.046,.05),(.036,.066),(0,.070)],SIL,24,'y',c=(0,.465,0)); [p.tube([(.047*math.cos(a),.480,.047*math.sin(a)),(.047*math.cos(a),.512,.047*math.sin(a))],.004,SIL,4) for a in[i*2*pi/20 for i in range(20)]]; p.torus((0,.520,0),.082,.011,SIL,30,8)
q=[(0,.60,.10),(.14,.70,.030),(.34,.62,.024),(.46,.40,.024),(.52,.16,.024),(.60,-.08,.024),(.50,-.32,.024),(.30,-.46,.024),(.06,-.53,.024)]; sp=[]
for i in range(len(q)-1):
    a,b=V(q[i]),V(q[i+1]); n=max(2,int((b-a).length/.040)); sp+=[a.lerp(b,k/n) for k in range(n)]
for i in range(len(sp)-1):
    d=(sp[i+1]-sp[i]); c=(sp[i]+sp[i+1])/2; yaw=math.atan2(d.y,d.x)
    with p.at(c.x,c.y,c.z,rz=yaw,rx=(0 if i%2 else pi/2*.8)): p.tube([(.030*math.cos(t),.015*math.sin(t),0) for t in[k*2*pi/10 for k in range(10)]],.0052,SIL,5,closed=True)
p.box((.0,-.56,.024),(.10,.030,.020),SIL,.008,2)
# ---- a strip of tickets, pink
for n in range(3):
    p=K('ticket'+str(n)); m=C_(('d98a8e','e0b25a','8ab0a8')[n],'.85'); k=.55+.2*n; tf=lambda x,y,k=k:(x,y,.020+k*.10*max(0,abs(x)-.32)**2*6+.012*math.sin(y*7+x*4)); N=3
    for i in range(N):
        x0=(i-1)*.42; ed=lambda u,v,x0=x0:tf(x0+(u-.5)*.408,(v-.5)*.36); two(p,ed,14,8,m,t=.007)
        [p.cyl((lambda q:(q[0],q[1],q[2]-.0015))(tf(x0+.21,-.165+.033*j)),.0066,.007,m,7) for j in range(11) if (j+i)%2 and i<2]
        for c,w,h,t in((0,.105),.30,.045,'THE FAIR~'),((0,.020),.35,.090,'ADMIT ONE~'),((0,-.090),.26,.050,f'No {4172+n*31+i}~'): lay(p,tf,(x0+c[0],c[1]),w,h,t,.004)
        for s in(-1,1): p.tube([tf(x0-.185+.37*j/8,s*.150) [:2]+(tf(x0-.185+.37*j/8,s*.150)[2]+.003,) for j in range(9)],.0030,C_('7a2430'),4)
# ---- a bear, handed on
p=K('teddy'); by=.02
def bear(x,y,z):
    d=smin(ell(x,y,z,(0,.03,.34),(.235,.205,.29)),ell(x,y,z,(0,-.03,.76),(.215,.200,.195)),.05); ax=np.abs(x)
    d=smin(d,ell(x,y,z,(0,-.195,.715),(.100,.090,.080)),.05); d=smin(d,ell(ax,y,z,(.170,.0,.925),(.078,.040,.076)),.03); d=smax(d,-ell(ax,y,z,(.174,-.050,.928),(.046,.026,.046)),.02)
    d=smin(d,rc(ax,y,z,(.18,-.01,.52),(.335,-.12,.25),.080,.066),.03); d=smin(d,rc(ax,y,z,(.13,-.06,.12),(.215,-.40,.105),.115,.095),.035); d=smin(d,ell(ax,y,z,(.222,-.44,.150),(.082,.060,.110)),.03)
    d=smax(d,-(np.abs(x)-.0035+.0*y+np.maximum(0,(y-.02))*9),.010) if False else d; return d+noise(x,y,z,26,3)*.006
flesh(p,bear,(-.50,-.56,-.02),(.50,.32,1.06),.0135,'felt#c8924e',11000,tile=.5,mfn=lambda c,n:'felt#ecd8ac' if (c[1]<-.40 and abs(c[0])>.13 and n[1]<-.75) or (abs(abs(c[0])-.174)<.040 and abs(c[2]-.928)<.040 and n[1]<-.5 and c[1]<0) or (abs(c[0])<.085 and c[1]<-.22 and .65<c[2]<.78) else 'felt#c8924e')
ball(p,(0,-.282,.752),.030,'PLAIN_1c1410_.35_0',14,(1.25,.6,.8)); p.tube([(0,-.290,.735),(0,-.288,.700),(.0,-.283,.690)],.0052,'PLAIN_1c1410_.6_0',5); p.tube([(-.055,-.262,.690),(-.03,-.278,.672),(0,-.284,.688),(.03,-.278,.672),(.055,-.262,.690)],.0052,'PLAIN_1c1410_.6_0',5,smoothn=3)
ball(p,(-.082,-.195,.808),.026,'PLAIN_0c0806_.08_0',16); p.lathe([(0,.0),(.030,.0),(.034,.006),(.026,.010),(0,.009)],'PLAIN_3a5a7a_.3_0',18,'y',c=(.084,-.212,.808),rot=(0,0,.25)); [p.tube([(.084+s*.010,-.217,.808+.010),(.084-s*.010,-.217,.808-.010)],.003,C_('e8dcc0'),4) for s in(-1,1)]
p.tube([(.0,-.176+.0*k,.10+.045*k) for k in range(1)]+[(0,-.150,.12),(0,-.182,.24),(0,-.184,.36),(0,-.150,.50)],.0045,C_('6a4420','.9'),5,smoothn=3); [p.tube([(-.013,-.172-.010*math.sin(k*.5),.17+.034*k),(.013,-.172-.010*math.sin(k*.5),.17+.034*k)],.0032,C_('6a4420','.9'),4) for k in range(9)]
p.grid(lambda u,v:(-.12+(u-.5)*.13,-.168-.014*math.cos(u*3-1.5)+.05*(v-.5)**2,.27+(v-.5)*.12),6,5,'plaid#c84a3a'); [p.tube([(-.12+(k/6-.5)*.13,-.188,.27+s*.066),(-.12+(k/6-.5)*.13,-.184,.27+s*.046)],.003,C_('e8dcc0'),4) for k in range(7) for s in(-1,1)]
for d in(-1,1): # the bow
    Q=[V((0,-.200,.585)),V((d*.09,-.215,.645)),V((d*.185,-.190,.630)),V((d*.180,-.190,.545)),V((d*.09,-.215,.545)),V((0,-.200,.585))]
    f=lambda u,v,Q=Q:(lambda i,k:tuple(Q[i].lerp(Q[i+1],k*k*(3-2*k))+V((0,(v-.5)*.06*(.4+.6*math.sin(max(.03,u)*pi)),(v-.5)*.03))))(min(4,int(u*5)),u*5-min(4,int(u*5)))
    p.grid(f,22,3,'felt#4a6aa0'); p.grid(f,22,3,'felt#4a6aa0',flip=True)
ball(p,(0,-.212,.585),.028,'felt#4a6aa0',12); p.torus((0,-.012,.580),.176,.017,'felt#4a6aa0',36,8)
p.box((.238,-.512,.235),(.130,.006,.085),PAP,.002,rot=(.1,.12,0)); p.tube([(.222,-.500,.150),(.225,-.515,.200)],.004,C_('c8b07a'),4); p.grid(lambda u,v:(.238+(u-.5)*.115,-.518-.004*(1-v),.235+(v-.5)*.036-(u-.5)*.014),2,1,'DECAL_IF FOUND~',uvfn=lambda u,v:(u,v))
# ---- the conductor's head: paper and glue and three coats of paint
p=K('head')
def hd(x,y,z):
    ax=np.abs(x); d=ell(x,y,z,(0,.03,.62),(.265,.300,.330)); d=smin(d,ell(x,y,z,(0,-.10,.44),(.190,.200,.200)),.10); d=smin(d,rc(x,y,z,(0,.05,.36),(0,.05,.06),.150,.165),.05)
    d=smin(d,rc(x,y,z,(0,-.265,.66),(0,-.355,.545),.030,.052),.045); d=smin(d,ell(ax,y,z,(.050,-.300,.535),(.036,.040,.032)),.02); d=smin(d,ell(ax,y,z,(.140,-.205,.505),(.080,.070,.075)),.05); d=smin(d,ell(ax,y,z,(.110,-.245,.735),(.100,.050,.032)),.03)
    d=smax(d,-ell(ax,y,z,(.108,-.300,.660),(.062,.060,.045)),.02); d=smin(d,ell(x,y,z,(0,-.255,.385),(.080,.060,.055)),.04); d=smax(d,-ell(x,y,z,(0,-.320,.440),(.070,.040,.010)),.008); d=smin(d,smax(ell(ax,y,z,(.275,.03,.60),(.032,.062,.090)),-ell(ax,y,z,(.300,.01,.60),(.020,.036,.058)),.012),.015)
    return d+noise(x,y,z,7,2)*.006
def hc(c,n):
    x,y,z=c; a=abs(x); r=noise(np.array([x*1.]),np.array([y*1.]),np.array([z*1.]),9,5)[0]
    if z<.16+.02*r: return 'newsprint'
    if r>.60: return 'newsprint' # where the paint has gone
    if (z>.845-.35*max(0,y+.10)-.20*max(0,.10-a)) or(y>.10 and z>.50) : return C_('2a1c18','.45')
    if ((a-.150)/.062)**2+((z-.500)/.055)**2<1 and y<-.10: return C_('e0705c','.4')
    if abs(z-.440)<.030 and a<.074 and y<-.20: return C_('b8322e','.35')
    return C_('eebf9c','.4')
flesh(p,hd,(-.36,-.46,.0),(.36,.38,1.0),.0125,C_('eebf9c','.4'),15000,tile=.8,mfn=hc)
for s in(-1,1):
    ball(p,(s*.108,-.236,.660),.050,'PLAIN_f4f0e4_.12_0',18); p.lathe([(0,0),(.024,-.001),(.026,-.004)],'PLAIN_3a6a9a_.1_0',18,'y',c=(s*.104,-.286,.662),rot=(pi,0,0)); p.lathe([(0,0),(.011,-.001),(.012,-.003)],'PLAIN_08080a_.06_0',14,'y',c=(s*.104,-.2885,.662),rot=(pi,0,0))
    M=[(s*.012,-.350,.497),(s*.075,-.350,.487),(s*.150,-.310,.500),(s*.205,-.265,.550),(s*.190,-.262,.592),(s*.165,-.275,.580)]
    for j in range(5): p.tube([(x+s*.004*j*(i>0),y-.004*(j%3),z+.011*(j-2)*(1-.13*i)) for i,(x,y,z) in enumerate(M)],lambda t:.0125*(1-.72*t)+.002 if False else .0125,C_('2a1c18','.4'),6,smoothn=4) if False else p.tube([(x+s*.004*j*(i>0),y-.004*(j%3),z+.011*(j-2)*(1-.13*i)) for i,(x,y,z) in enumerate(M)],.0105,C_('2a1c18','.4'),6,smoothn=4)
    p.tube([(s*.030,-.300,.742),(s*.085,-.302,.768),(s*.150,-.268,.762),(s*.185,-.236,.738)],.011,C_('2a1c18','.45'),6,smoothn=4)
p.torus((0,.05,.10),.168,.014,BO,40,8); [p.cyl((.176*math.cos(a),.05+.176*math.sin(a),.10),.010,.02,DK,8,'x' if abs(math.cos(a))>.7 else 'y') for a in(0,1.57,3.14,4.71)]; [p.tube([(R(-.10,.10),.05+R(-.1,.1),.05),(R(-.12,.12),.05+R(-.12,.12),.0)],.012,C_('d8caa0'),5) for _ in range(9)]
# ---- a flask and two cups
p=K('flask'); p.lathe([(0,0),(.150,0),(.165,.02),(.165,.07)],DK,40); p.lathe([(.158,.07),(.160,.09),(.160,.60),(.158,.62)],'plaid#c8603a',44,cap=False,tile=.45); [p.torus((0,0,z),.162,.007,'PLAIN_c4c8cc_.2_1',44,6) for z in(.072,.618)]; p.lathe([(.158,.62),(.146,.665),(.112,.700),(.110,.725)],'PLAIN_c4c8cc_.2_1',40,cap=False)
p.lathe([(.122,.715),(.140,.73),(.146,.91),(.138,.932),(.10,.940),(0,.940)],C_('b83a30','.3'),40); [p.torus((0,0,.745+.018*i),.1425,.0045,C_('b83a30','.3'),40,5) for i in range(3)]; p.tube([(.142,0,.87),(.205,0,.865),(.212,0,.79),(.143,0,.765)],.012,C_('b83a30','.3'),8,smoothn=4); p.tube([(-.160,0,.58),(-.235,0,.56),(-.245,0,.34),(-.160,0,.20)],.014,DK,8,smoothn=5)
for i,(x,y,m) in enumerate(((.36,-.10,'c9b890'),(.30,.25,'9fb0a0'))):
    p.lathe([(0,.012),(.066,.012),(.074,.0),(.080,.004),(.096,.15),(.100,.158),(.094,.156),(.076,.022),(0,.020)],C_(m,'.3'),30,c=(x,y,0)); p.lathe([(0,.118),(.088,.118)],'PLAIN_5a2c10_.08_0',26,c=(x,y,0)); p.torus((x,y,.156),.097,.0035,C_('3a5a8a','.4'),30,5); p.tube([(x+.092,y,.125),(x+.140,y,.120),(x+.140,y,.06),(x+.084,y,.045)],.009,C_(m,'.3'),7,smoothn=4)
# ---- seeds
def packet(n,name,hue,mid,kind):
    p=K(n); W_,H_=.62,.84
    with p.at(0,0,.46,rx=-.34):
        bul=lambda x,z:.055*max(0,1-(x/(W_/2))**2)**.7*max(0,1-((z+.03)/(H_/2))**2)**.6*(1+.12*math.sin(x*23+z*9))
        for s in(-1,1): p.grid(lambda u,v:((u-.5)*W_,s*bul((u-.5)*W_*.999,(v-.5)*H_*.999),(v-.5)*H_),20,24,PAP if s<0 else 'PLAIN_d8cba8_.8_0',flip=s>0)
        F_=lambda x,z,o=.004:(x,-bul(x,z)-o,z); p.grid(lambda u,v:F_((u-.5)*.56,.035+(v-.5)*.50),18,16,C_(kind,'.7')); p.grid(lambda u,v:F_((u-.5)*.56,.345+(v-.5)*.085,.005),14,2,C_('2f4a34','.7'))
        p.grid(lambda u,v:F_((u-.5)*.52,.345+(v-.5)*.070,.009),12,2,'DECAL_'+name,uvfn=lambda u,v:(u,v)); p.grid(lambda u,v:F_((u-.5)*.46,-.275+(v-.5)*.050,.004),10,1,'DECAL_SOW ANYWHERE~',uvfn=lambda u,v:(u,v)); p.grid(lambda u,v:F_((u-.5)*.30,-.340+(v-.5)*.040,.004),8,1,'DECAL_WAIT~',uvfn=lambda u,v:(u,v))
        random.seed(hash(name)%1000 if False else len(name)*7)
        for x,z,r in((-.13,.12,.090),(.11,.17,.075),(.02,-.02,.105),(-.18,-.09,.060),(.19,-.06,.070)):
            p.tube([F_(x,z,.008),F_(x*.6,-.12,.007),F_(x*.35,-.205,.006)],.0055,C_('4a7a3a'),5,smoothn=3)
            for k in range(9):
                a=k*2*pi/9+x*9; g=lambda u,v,a=a:(lambda q:(q[0],q[1]-.012*math.sin(pi*max(.02,min(.98,u))),q[2]))(F_(x+r*(.18+.82*u)*math.cos(a+(v-.5)*.62*math.sin(pi*(.16+.70*u))),z+r*(.18+.82*u)*math.sin(a+(v-.5)*.62*math.sin(pi*(.16+.70*u))),.010+.001*(k%2))); p.grid(g,5,4,C_(hue if k%2 else mid,'.6'))
            p.grid(lambda u,v:(lambda q:(q[0],q[1]-.012*math.cos(v*pi/2),q[2]))(F_(x+r*.24*v*math.cos(-u*2*pi),z+r*.24*v*math.sin(-u*2*pi),.012)),12,4,C_('e8b840','.8'),closed_u=True)
            for s in(-1,1): p.grid(lambda u,v,s=s:F_(x*.7+s*(.012+.07*u),z*.35-.10+.05*u+(v-.5)*.035*math.sin(pi*max(.03,min(.97,u))),.009),6,3,C_('5a8a44'),flip=s<0)
        p.grid(lambda u,v:((u-.5)*W_,.004-.030*(1-v)-.016,H_/2-.055*(1-v)*0+.045*v-.02),12,3,PAP); p.grid(lambda u,v:((u-.5)*W_,.008-.030*(1-v)-.010,H_/2+.045*v-.02),12,3,PAP,flip=True)
    random.seed(5+len(name)); [ball(p,(R(-.32,.40),R(-.38,-.16),.018),.018,C_('5a3a20','.7'),8,(1.3,1,.8)) for _ in range(9)]
packet('seeds0','SWEET PEAS~','c86a9a','e8a8c4','dfe8d2'); packet('seeds1','CORNFLOWERS~','3a62b8','7a9ae0','f0e6c8'); packet('seeds2','MARIGOLDS~','e07a1c','f0b040','d2e0e4')
# ---- a match, from the box of somebody larger
p=K('match'); beam(p,(-1.02,0,.075),(.86,.03,.082),.105,.105,'PLAIN_dcb47c_.7_0',seed=3,n=26,wob=.006); p.grid(lambda u,v:(.80+.34*v+.0,.03+(.050+.050*math.sin(pi*min(1,.18+.86*v))**.7)*(1 if v<.999 else 0)*math.cos(u*2*pi)*(1+.05*math.sin(u*9+v*14)),.082+(.050+.050*math.sin(pi*min(1,.18+.86*v))**.7)*(1 if v<.999 else 0)*math.sin(u*2*pi)*(1+.05*math.sin(u*7+v*11))),28,18,C_('a8281c','.75'),closed_u=True); [p.tube([(R(.50,.70),.03+.056*math.cos(a),.082+.056*math.sin(a)),(.84,.03+.06*math.cos(a),.082+.06*math.sin(a))],.010,C_('a8281c','.75'),5) for a in[i*.8 for i in range(8)]]
# ---- a small candle, made of a stub and a bootlace, in the lid of a tin
p=K('candle'); p.lathe([(0,.012),(.30,.012),(.32,.0),(.345,.004),(.352,.05),(.345,.055),(.335,.05),(.330,.024),(0,.024)],'PLAIN_c4c8cc_.28_1',52); [p.torus((0,0,.014),r,.003,'PLAIN_c4c8cc_.28_1',44,5) for r in(.10,.20,.28)]
wx='PLAIN_efe4c4_.35_0'
def wax(u,v):
    a=u*2*pi; r=.118+.010*math.sin(a*3+1)*(1-v)+.006*nz(math.cos(a),math.sin(a),v*4,2.)+.03*max(0,.10-v)*8*(1+.6*math.sin(a*5)); return(r*math.cos(a),r*math.sin(a),.022+.62*v+(.022*math.sin(a*2)+.02*math.sin(a*5))*v*v)
p.grid(wax,44,22,wx,closed_u=True); p.grid(lambda u,v:(lambda q:(q[0]*(1-v),q[1]*(1-v),q[2]-.045*math.sin(min(1,v*1.4)*pi/2)))(wax(u,1)),44,8,wx,closed_u=True)
for a,l,w in((.4,.34,.020),(1.5,.50,.017),(2.6,.22,.024),(3.7,.42,.018),(4.6,.30,.022),(5.6,.55,.016)): p.tube([(.120*math.cos(a),.120*math.sin(a),.64),(.134*math.cos(a+.02),.134*math.sin(a+.02),.64-l*.5),(.134*math.cos(a),.134*math.sin(a),.64-l)],w*.7,wx,8,smoothn=3); ball(p,(.134*math.cos(a),.134*math.sin(a),.64-l),w*1.05,wx,10,(1,1,1.3))
p.tube([(0,0,.58),(.004,.004,.66),(.018,-.004,.71),(.046,-.006,.735)],.0125,C_('2a2420','.95'),8,smoothn=4); [p.tube([(.046,-.006,.735),(.062+R(-.01,.02),-.006+R(-.02,.02),.735+R(-.02,.02))],.003,C_('2a2420','.95'),4) for _ in range(5)]
p.tube([(-.20,-.14,.03),(-.24,-.24,.03),(-.10,-.30,.03),(.02,-.24,.03),(.16,-.30,.028),(.30,-.36,.012),(.46,-.34,.012),(.52,-.24,.012)],.011,C_('2a2420','.95'),6,smoothn=4); p.lathe([(0,0),(.012,0),(.013,.06),(0,.062)],'PLAIN_c9a24a_.3_1',10,'x',c=(.52,-.245,.012),rot=(0,0,1.4))
# ---- buttons, brass and otherwise
p=K('button0'); p.lathe([(0,.0),(.20,.0),(.40,.012),(.50,.040),(.52,.065),(.50,.085),(.468,.080),(.455,.068)],BS,64); p.grid(lambda u,v:(lambda r,a:(r*math.cos(a),r*math.sin(a),.068+.075*(1-(r/.455)**2)))(.455*(1-v),u*2*pi),56,14,BS,closed_u=True); dome=lambda x,y,o=.012:(x,y,.068+.075*(1-(x*x+y*y)/.207)+o)
p.torus((0,.0,.075),.440,.010,BO,60,6); [ball(p,(.415*math.cos(a),.415*math.sin(a),.083),.0135,BS,8) for a in[i*2*pi/44 for i in range(44)]]
p.tube([dome(0,y,.012) for y in np.linspace(-.24,.19,10)],.026,BO,8); p.tube([dome(x,.135,.014) for x in np.linspace(-.105,.105,6)],.019,BO,8); p.tube([dome(.215*math.sin(a),-.02-.215*math.cos(a)*1.0,.012) for a in np.linspace(-1.25,1.25,15)],.026,BO,8); p.torus(dome(0,.235,.014),.042,.013,BO,22,7)
for s in(-1,1): q=dome(s*.215*math.sin(1.25),-.02-.215*math.cos(1.25),.012); [p.tube([q,dome(q[0]+dx*s,q[1]+dy,.012)],.018,BO,6) for dx,dy in((-.070,-.005),(.030,-.065))]
p.tube([dome(.24*math.sin(t*2.1+.4)*(1-.2*t),.22-.46*t,.022+.008*math.sin(t*20)) for t in np.linspace(0,1,24)],.0115,'PLAIN_d8a848_.35_1',6)
p=K('button1'); p.lathe([(0,.0),(.38,.0),(.47,.02),(.50,.060),(.48,.095),(.42,.10),(.36,.075),(.0,.060)],BO,56); [p.torus((0,0,.092),r,.004,BS,52,5) for r in(.445,.40)]
for sx in(-1,1):
    for sy in(-1,1): p.cyl((sx*.095,sy*.095,.058),.044,.016,'PLAIN_0a0605_.9_0',16); p.torus((sx*.095,sy*.095,.068),.047,.008,BS,18,6)
for k in range(4): d=(k-1.5)*.015; p.tube([(-.095+d,-.095,.06),(-.04+d,-.04,.098+.006*k),(.04+d,.04,.10+.006*k),(.095+d,.095,.06)],.0085,C_('2a3a5a','.9'),6,smoothn=3)
p.tube([(.095,.095,.075),(.18,.22,.12),(.34,.36,.11),(.50,.40,.05),(.62,.52,.012),(.74,.50,.012)],.0085,C_('2a3a5a','.9'),6,smoothn=4)
p=K('button2') # plaited leather, like a football
p.lathe([(0,.0),(.30,.01),(.44,.06),(.482,.13),(.472,.155),(.36,.222),(.20,.262),(0,.274)],'leather#3a1e10',44)
for q in range(4):
    a0=q*pi/2
    for j in range(4):
        def f(u,v,q=q,j=j): x=-.02+.50*u; y=(j+v)*.12-.0; b=.018*math.sin(pi*max(.03,min(.97,v))); r=math.hypot(x,y); s=min(1,.47/max(r,1e-4)); x*=s; y*=s; r=min(r,.47); z=.13+.15*math.sqrt(max(0,1-(r/.475)**2))+b*(1 if s==1 else .2)+(.012 if j%2 else 0); c,s_=math.cos(a0),math.sin(a0); return(x*c-y*s_,x*s_+y*c,z)
        p.grid(f,12,5,'leather#8a5228')
p.torus((0,0,-.0+.03),.10,.02,BO,20,8) if False else None
# ---- a reel of thread and the needle
p=K('reel')
for z0,s in((0,1),(.70,-1)): p.lathe([(0,z0),(.30,z0),(.315,z0+s*.015),(.315,z0+s*.05),(.29,z0+s*.075),(.20,z0+s*.12),(.13,z0+s*.155)][::1 if s>0 else -1],'wood#c89a5c',44)
p.lathe([(.13,.15),(.13,.55)],'wood#c89a5c',30,cap=False); random.seed(4)
[p.torus((0,0,.135+.0118*i),(.262+.010*math.sin(i*.5)+R(-.004,.004)) if 2<i<34 else .225,.0125,C_('b83a3a' if i%7 else 'a02c30','.75'),40,6) for i in range(37)]
[p.tube([(.268*math.cos(a+k*.11),.268*math.sin(a+k*.11),.17+.036*k) for k in range(11)],.0095,C_('c84a44','.75'),5) for a in(.3,1.7,3.4,4.9)]
word(p,'No 40~',(0,-.0,.7012),.30,.09,'z'); p.cyl((0,0,.7008),.055,.002,'PLAIN_1a0e06_.9_0',18) if False else None
nd=[(-.62,-.34,.10),(-.15,-.27,.36),(.66,-.14,.80)]; p.tube([(-.66,-.346,.078),(.56,-.158,.745)],.0145,SIL,10); p.lathe([(.0145,0),(.010,.06),(0,.17)],SIL,10,c=(-.655,-.345,.081),rot=V((-1.22,-.188,-.667)).to_track_quat('Z','Y').to_euler())
p.torus((.60,-.151,.766),.026,.0085,SIL,18,6,rot=(1.2,.5,.2)); p.tube([(.27,.0,.30),(.42,.02,.16),(.55,-.05,.10),(.70,-.12,.36),(.62,-.15,.770),(.50,-.20,.60),(.52,-.34,.20),(.66,-.42,.012),(.86,-.36,.012)],.0088,C_('b83a3a','.75'),6,smoothn=5)
# ---- soap
p=K('soap')
def sb(x,y,z):
    q=((np.abs(x)/.66)**3.2+(np.abs(y)/.42)**3.0+(np.abs(z-.23)/.215)**2.6)**(1/2.8); d=(q-1)*.215; d=smax(d,-ell(x,y,z,(0,0,.60),(.46,.27,.185)),.05); return d+noise(x,y,z,3,7)*.012
flesh(p,sb,(-.74,-.5,-.02),(.74,.5,.5),.017,'PLAIN_f0c8c8_.28_0',5200,mfn=lambda c,n:'PLAIN_f0c8c8_.28_0'); p.grid(lambda u,v:((u-.5)*.62,(v-.5)*.22,.432-.030*(1-((u-.5)*.62/.46)**2)),12,4,'DECAL_LILY~',uvfn=lambda u,v:(u,v)); random.seed(8)
for i in range(74): a=R(0,6.28); r=R(.5,1.05); s=R(.012,.060)*(1.2-.5*abs(r-.8)); x,y=.70*r*math.cos(a),.46*r*math.sin(a); z=(.37*max(0,1-(r**3.2))**.4+s*.6) if r<1 else s*.7; ball(p,(x,y,z),s,'GLASS_clear',10)
p.tube([(-.52,.20,.40),(-.30,.26,.435),(-.05,.16,.418),(.10,.24,.43),(.34,.14,.42),(.52,.22,.40)],.0045,C_('3a2a20','.5'),4,smoothn=5)
# ---- the other shoe
p=K('shoe'); LE=C_('17161a','.22')
def sh(x,y,z): # toe toward -y
    t=np.clip((y+.72)/1.42,0,1); w=.215+.035*np.sin(np.clip((t-.05)*3.6,0,pi))-.050*ss(.42,.70,t)+.012*ss(.75,1,t); cx=.030*np.sin(t*3.2); top=.200+.045*ss(.0,.16,t)+.40*ss(.24,.66,t)-.045*ss(.80,1,t)+.03*ss(.90,1,t)
    e=1-np.sqrt(np.maximum(0,1-np.clip((.22-t)/.22,0,1)**2)); f=1-np.sqrt(np.maximum(0,1-np.clip((t-.86)/.14,0,1)**2)); w=w*(1-.96*e)*(1-.55*f); k=np.clip((z-.07)/(top-.07+1e-6),0,1); ww=w*(1-.50*k**2.6*(1-.35*ss(.5,.8,t))-.0)
    d=np.maximum(np.abs(x-cx)-ww,np.maximum(z-top,.065-z)); d=np.maximum(d,np.maximum(-.72-y,y-.70)); return d
def shoe(x,y,z):
    d=sh(x,y,z)*.8; o=smax(d,-(ell(x,y,z,(.015,.36,.74),(.115,.285,.36))),.03); return o+noise(x,y,z,5,2)*.003
flesh(p,shoe,(-.36,-.80,.03),(.36,.78,.80),.0145,LE,12000,mfn=lambda c,n:C_('4a3424','.8') if (c[2]>.32 and c[1]>.12 and (n[0]*(c[0]-.015)+n[1]*(c[1]-.36))<-.02 and abs(c[0]-.02)<.17) else LE)
def rim(o,t): # the outline of the sole
    y=-.72+1.42*t; T=np.array([t]); w=float((.215+.035*np.sin(np.clip((T-.05)*3.6,0,pi))-.050*ss(.42,.70,T)+.012*ss(.75,1,T))[0]); e=1-math.sqrt(max(0,1-max(0,(.22-t)/.22)**2)); f=1-math.sqrt(max(0,1-max(0,(t-.86)/.14)**2)); return(.030*math.sin(t*3.2),y,(w*(1-.96*e)*(1-.55*f)+o))
TT=[.5-.5*math.cos(pi*i/26) for i in range(27)]; OUT=lambda o:[(rim(o,t)[0]+rim(o,t)[2],rim(o,t)[1]) for t in TT]+[(rim(o,t)[0]-rim(o,t)[2],rim(o,t)[1]) for t in TT[::-1]]
p.poly(OUT(.022),'leather#3a2418',.028) if False else None
with p.at(0,0,.052): p.poly(OUT(.026),C_('1c1210','.5'),.036)
hs=[q for q in OUT(.022) if q[1]>.30]; hy=min(q[1] for q in hs)
with p.at(0,0,.0): p.poly([(q[0],q[1]) for q in hs],C_('120c0a','.6'),.075)
[p.tube([(q[0],q[1],.082),(q[0]*1.0,q[1],.087)],.0052,C_('d8c8a0','.9'),4) for q in OUT(.012)[::1]]
top_=lambda y:(.200+.045*float(ss(0,.16,np.array((y+.72)/1.42)))+.40*float(ss(.24,.66,np.array((y+.72)/1.42)))); 
for i in range(5):
    y=-.285+.082*i; z=top_(y)+.006; w=.052+.006*i; [p.torus((s*w+.02,y,z-.012),.0135,.005,'PLAIN_b0b0b4_.3_1',14,6,rot=(-.55,s*.35,0)) for s in(-1,1)]; p.tube([(-w+.02,y,z-.008),(.02,y-.012,z+.018),(w+.02,y,z-.008)],.0105,C_('0c0c10','.8'),6,smoothn=3); p.tube([(-w+.02,y,z-.012),(.02,y+.036,z+.030),(w+.02,y+.082,top_(y+.082)-.004)],.0095,C_('0c0c10','.8'),6,smoothn=3) if i<4 else None
y=.045; z=top_(y)+.02
for s in(-1,1): p.tube([(.02,y,z+.012),(.02+s*.09,y-.05,z+.050),(.02+s*.17,y-.10,z-.02),(.02+s*.12,y-.10,z-.05),(.02,y,z+.012)],.010,C_('0c0c10','.8'),6,smoothn=5); p.tube([(.02,y,z+.010),(.02+s*.10,y+.0,z-.02),(.02+s*.20,y-.05,z-.16),(.02+s*.235,y-.09,z-.26)],.010,C_('0c0c10','.8'),6,smoothn=4); p.lathe([(.011,0),(.012,.045),(0,.05)],'PLAIN_b0b0b4_.3_1',8,c=(.02+s*.236,y-.092,z-.30))
ball(p,(.02,y,z+.012),.020,C_('0c0c10','.8'),10)
for d in(0,.018): p.tube([(lambda a:(.028*0+.205*math.sin(a)*1.0+.012,-.45-.10*math.cos(a)+d,.246-.05*abs(math.sin(a))**2.2+.0))(a) for a in np.linspace(-1.25,1.25,17)],.0042,C_('08080a','.6'),4)
# ---- a coat, folded by somebody who was coming back for it
p=K('coat'); TW='cloth#7a6a52'; LN='damask#8a3a3a'
def slab(z0,w,d,h,sag,sd,m=TW,edge=0): # one fold of thick cloth: rounded in front, open behind
    def f(u,v0):
        v=min(1,v0/.62); in_=max(0,(v0-.62)/.38); a=u*2*pi; e=5.; ca,sa=math.cos(a),math.sin(a); r=(abs(ca)**e+abs(sa)**e)**(-1/e); x=w/2*ca*r; y=d/2*sa*r; b=(v-.5)*pi; k=math.cos(b)**.35; g=1-.06*(1-k); wob=.012*nz(x*2.2,y*2.2,z0*3,1.6,sd); m_=1-in_; x*=g*(.93+.07*k)*m_; y*=g*(.93+.07*k)*m_; return(x,y,z0+h*(.5+.5*math.sin(b))+wob*2*m_+sag*(x/w)**2*-1.2+(.012*math.sin(in_*pi)+.010*nz(x*5,y*5,z0,1.,sd+4)*(1-m_) if in_ else 0))
    p.grid(f,60,22,m,closed_u=True)
for i,(w,d,h) in enumerate(((1.24,.84,.105),(1.22,.82,.10),(1.20,.80,.095))): slab(.004+.098*i,w,d,h,.03,i*3.1)
slab(.292,1.17,.40,.075,.03,11); p.grid(lambda u,v:((u-.5)*1.10,.02+.36*v,.352+.018*nz(u*4,v*3,1,1.5)+.012*math.sin(v*3)),24,8,LN)
for s in(-1,1): # sleeves across the front
    S_=[(s*.52,.28,.37),(s*.40,.02,.42),(s*.10,-.14,.43+.05*(s>0)),(-s*.22,-.22,.42+.05*(s>0))]; p.tube(S_,.085,TW,14,smoothn=5); q=S_[-1]; p.torus((q[0]-s*.004,q[1]-.004,q[2]),.078,.020,TW,20,8,'x'); [ball(p,(q[0]+s*(.05+.05*k),q[1]-.070,q[2]+.045),.017,'PLAIN_3a2010_.25_0',10,(1,.7,1)) for k in range(3)]
two(p,lambda u,v:((u-.5)*.60,.16+.20*v+.10*abs(u-.5)*2*v,.375+.10*math.sin(v*pi*.8)+.03*abs(u-.5)),18,8,'cloth#5a4c3a',t=.022)
for s in(-1,1): two(p,lambda u,v,s=s:(s*(.05+.24*u*(1-.55*v)),.17-.34*v,.392+.022*math.sin(u*pi)),8,10,TW,t=.018)
p.grid(lambda u,v:((u-.5)*.20,.215+.07*v,.418+.0*u),4,2,PAP); word(p,'K. O.~',(0,.25,.4205),.15,.050,'z'); [p.lathe([(0,0),(.042,0),(.048,.010),(.036,.020),(0,.016)],'PLAIN_3a2010_.25_0',20,c=(x,-.425,.0+z),rot=(pi/2,0,0)) for x,z in((-.42,.06),(-.42,.25),(.38,.155))]
p.tube([(-.05,.235,.40),(-.05,.30,.45),(.05,.30,.45),(.05,.235,.40)],.008,TW,6,smoothn=4)
# ---- spectacles
p=K('specs')
with p.at(0,0,.30,rx=-.10):
    for s in(-1,1):
        p.torus((s*.36,0,0),.27,.0135,'PLAIN_c9a24a_.22_1',52,8,'y'); p.lathe([(0,-.012),(.18,-.008),(.262,.0),(.18,.008),(0,.012)],'GLASS_clear',40,'y',c=(s*.36,0,0)); p.tube([(s*.09,-.0,.03),(s*.055,.06,.02),(s*.052,.085,-.04)],.008,'PLAIN_c9a24a_.22_1',6,smoothn=4); ball(p,(s*.05,.090,-.06),.030,'PLAIN_e8d8c0_.3_0',12,(.45,.7,1.2)); p.box((s*.635,.012,.09),(.030,.030,.045),'PLAIN_c9a24a_.22_1',.006,2); p.cyl((s*.645,.030,.09),.010,.06,'PLAIN_c9a24a_.22_1',10)
        A_=[(s*.645,.035,.09),(s*.30,.060+.03*(s>0),.082),(-s*.10,.075+.03*(s>0),.075),(-s*.42,.085+.03*(s>0),.05),(-s*.52,.090+.03*(s>0),-.03),(-s*.50,.09+.03*(s>0),-.13)]; p.tube(A_,.0115,'PLAIN_c9a24a_.22_1',7,smoothn=4); p.tube([A_[-3],A_[-2],A_[-1]],.0165,'agate#7a4a30',8,smoothn=4)
    p.tube([(-.095,0,.06),(-.05,-.014,.105),(.05,-.014,.105),(.095,0,.06)],.0125,'PLAIN_c9a24a_.22_1',8,smoothn=4); random.seed(6); c0=V((.44,-.012,.07))
    for k in range(9): # one glass has a star in it
        a=k*.7+R(-.2,.2); L_=R(.10,.26); q=[c0]; 
        for j in range(3): a+=R(-.25,.25); q.append(q[-1]+V((math.cos(a),0,math.sin(a)))*L_/3)
        q=[x for x in q if (x.x-.36)**2+x.z**2<.255**2]; p.tube([tuple(x) for x in q],.0026,'EMIT_e8f4ff_.7',4) if len(q)>1 else None
    p.torus((-.36,0,0),.274,.017,C_('d8d0c0','.9'),6,6,'y',a0=2.0,a1=2.5)
# ---- a tooth
p=K('tooth')
def mol(x,y,z):
    ax,ay=np.abs(x),np.abs(y); d=((ax/.30)**2.8+(ay/.27)**2.8+(np.abs(z-.66)/.225)**2.4)**(1/2.6); d=(d-1)*.22; d=smin(d,ell(ax,ay,z,(.140,.125,.800),(.120,.110,.105)),.05); d=smax(d,-rc(x,y,z,(-.18,0,.93),(.18,0,.93),.050,.050),.05); d=smax(d,-rc(x,y,z,(0,-.18,.935),(0,.18,.935),.045,.045),.05)
    for a in(.5,2.7,4.7): d=smin(d,rc(x,y,z,(.115*math.cos(a),.105*math.sin(a),.50),(.205*math.cos(a+.2),.190*math.sin(a+.2),.06),.125,.042),.05)
    return d+noise(x,y,z,6,4)*.005
flesh(p,mol,(-.42,-.40,-.0),(.42,.40,1.0),.0145,'PLAIN_f2ead8_.18_0',8200,mfn=lambda c,n:'PLAIN_d8a838_.2_1' if ((c[0]-.03)/.13)**2+((c[1]+.02)/.10)**2<1+.25*math.sin(math.atan2(c[1],c[0])*5) and c[2]>.72 and n[2]>.2 else('PLAIN_f2ead8_.18_0' if c[2]>.50+.03*math.sin(math.atan2(c[1],c[0])*4) else 'PLAIN_d9c08a_.45_0'))
p.tube([(.20,.19,.10),(.34,.24,.02),(.48,.10,.012),(.40,-.16,.012),(.12,-.34,.012),(-.18,-.36,.012)],.009,C_('c03a34','.8'),6,smoothn=5); p.torus((.185,.165,.16),.068,.009,C_('c03a34','.8'),18,6,rot=(.3,.3,0))
# ---- sixpence, with a goose on it
p=K('sixpence'); 
def g2(x,y): # goose from the side, as a distance
    X,Y,Z=np.array([x]),np.array([y]),np.zeros(1); d=ell(X,Y,Z,(.05,-.10,0),(.200,.115,1.)); d=smin(d,rc(X,Y,Z,(-.09,-.06,0),(-.135,.12,0),.050,.030),.03); d=smin(d,ell(X,Y,Z,(-.150,.150,0),(.050,.036,1.)),.02); d=smin(d,rc(X,Y,Z,(-.19,.143,0),(-.245,.125,0),.018,.006),.01); d=smin(d,rc(X,Y,Z,(.20,-.07,0),(.285,-.01,0),.050,.010),.03); d=np.minimum(d,rc(X,Y,Z,(.03,-.20,0),(.02,-.275,0),.013,.011)); d=np.minimum(d,rc(X,Y,Z,(.10,-.20,0),(.10,-.275,0),.013,.011)); return float(d[0])
def coin(u,v):
    a=u*2*pi; r=.475*(1-v); x,y=r*math.cos(a),r*math.sin(a); d=g2(x,y); h=.046*max(0,min(1,-d/.055))**.55 if d<0 else 0; w=math.hypot((x-.07)/.13,(y+.09)/.07); h-=.010*(.5+.5*math.sin(w*22+x*20)) if d<-.03 and w<1.1 and x>-.02 else 0; return(x,y,.078+h)
with p.at(0,0,.0,ry=.05): p.lathe([(0,.0),(.44,.0),(.50,.006),(.52,.016),(.52,.078),(.505,.092),(.485,.092),(.475,.078)],SIL,80); p.grid(coin,150,48,SIL,closed_u=True,cut=True,mfn=lambda u,v:'PLAIN_e4e6e6_.16_1' if g2(.475*(1-v)*math.cos(u*2*pi),.475*(1-v)*math.sin(u*2*pi))<0 else 'PLAIN_8c9096_.42_1'); [p.tube([(.521*math.cos(a),.521*math.sin(a),.020),(.521*math.cos(a),.521*math.sin(a),.074)],.0055,SIL,4) for a in[i*2*pi/110 for i in range(110)]]; [ball(p,(.462*math.cos(a),.462*math.sin(a),.080),.0085,SIL,6) for a in[i*2*pi/70 for i in range(70)]]; word(p,'SIXPENCE~',(0,.305,.0805),.46,.085,'z'); word(p,'1893~',(0,-.352,.0805),.22,.07,'z')
# ================= what goes on the bow =================
def foot(p,m=BO): p.box((0,0,.012),(.16,.13,.024),m,.006,2); [p.cyl((sx*.058,sy*.045,.026),.008,.008,ST,6) for sx in(-1,1) for sy in(-1,1)]; p.lathe([(.045,.024),(.030,.040),(.024,.06),(.034,.075),(0,.08)],m,20)
# 1 a brass duck
p=K('fig1'); foot(p)
def duck(x,y,z): ax=np.abs(x); d=ell(x,y,z,(0,.02,.165),(.105,.170,.090)); d=smin(d,rc(x,y,z,(0,-.10,.19),(0,-.125,.300),.050,.036),.04); d=smin(d,ell(x,y,z,(0,-.140,.335),(.050,.062,.050)),.02); d=smin(d,ell(x,y,z,(0,-.215,.322),(.030,.050,.012)),.012); d=smin(d,rc(x,y,z,(0,.15,.19),(0,.235,.245),.045,.008),.04); w=ell(ax,y,z,(.092,.055,.180),(.030,.130,.062)); return smin(d,w+.004*np.sin(y*85+z*20),.008)
flesh(p,duck,(-.17,-.30,.04),(.17,.28,.42),.0072,BS,7000,mfn=lambda c,n:'verdigris' if noise(np.array([c[0]*1.]),np.array([c[1]*1.]),np.array([c[2]*1.]),16,3)[0]>.42 and n[2]<.3 else BS); [ball(p,(s*.044,-.165,.350),.0085,'PLAIN_0c0806_.08_0',10) for s in(-1,1)]
# 2 a galloper's head, with its mane and its gilt
p=K('fig2'); foot(p,BS)
def horse(x,y,z): ax=np.abs(x); d=rc(x,y,z,(0,.10,.10),(0,-.02,.30),.090,.062); d=smin(d,rc(x,y,z,(0,-.03,.335),(0,-.19,.235),.060,.036),.03); d=smin(d,ell(x,y,z,(0,-.195,.222),(.036,.040,.034)),.02); d=smin(d,rc(ax,y,z,(.030,.0,.375),(.036,.005,.435),.018,.004),.012); d=smin(d,ell(ax,y,z,(.042,-.07,.325),(.022,.030,.020)),.012); d=smax(d,-ell(ax,y,z,(.030,-.225,.228),(.012,.010,.010)),.006); d=smax(d,-ell(x,y,z,(0,-.215,.200),(.05,.050,.005)),.004); return smax(d,.062-z,.01)
flesh(p,horse,(-.13,-.28,.05),(.13,.23,.46),.0068,C_('f0eadc','.25'),7000,mfn=lambda c,n:C_('d86a5c','.3') if (abs(c[2]-.200)<.012 and c[1]<-.165) or(c[1]<-.215 and c[2]>.215 and abs(c[0])>.02 and abs(c[0])<.036) else(C_('3a3a44','.3') if noise(np.array([c[0]*1.]),np.array([c[1]*1.]),np.array([c[2]*1.]),12,3)[0]>.36 and c[1]>-.02 else C_('f0eadc','.25')))
for i in range(11): t=i/10; b=V((0,.045+.15*t,.405-.24*t)); [p.tube([tuple(b),tuple(b+V((s*.05,.03,.012))),tuple(b+V((s*.092,.012+.02*t,-.055))),tuple(b+V((s*.090,-.005,-.095)))],.0105,'PLAIN_c98a2a_.3_1' if i%2 else C_('e0a848','.35'),6,smoothn=3) for s in(-1,1)]
for s in(-1,1): ball(p,(s*.056,-.080,.330),.0125,'PLAIN_100a08_.05_0',12); p.tube([(s*.040,-.02,.395),(s*.066,-.06,.30),(s*.048,-.155,.215)],.0055,C_('b02a34','.4'),5,smoothn=3); p.lathe([(0,0),(.020,0),(.017,.008),(0,.010)],BS,14,'x',c=(s*.064,-.055,.300),rot=(0,0,0 if s>0 else pi)); p.tube([(s*.052,-.165,.212),(s*.085,-.03,.170),(s*.075,.10,.180)],.0045,C_('b02a34','.4'),5,smoothn=4)
p.tube([(-.040,-.165,.250),(0,-.178,.276),(.040,-.165,.250)],.0055,C_('b02a34','.4'),5,smoothn=3); [ball(p,(0,-.060-.022*i,.392-.012*i),.0095,['PLAIN_3a9ac8_.1_0','PLAIN_e8b840_.1_0','PLAIN_c83a4a_.1_0'][i%3],10) for i in range(5)]
# 3 a weathercock: sheet copper, cut out and riveted, on a real arrow
p=K('fig3'); foot(p,DK); p.tube([(0,0,.07),(0,0,.20)],.008,DK,8); ball(p,(0,0,.205),.017,BS,12); p.tube([(0,.20,.222),(0,-.20,.222)],.006,BO,8); 
with p.at(0,-.20,.222,rz=0,ry=pi/2): p.poly([(0,-.045),(.024,.012),(-.024,.012)],BO,.006,axis='z')
CK=[(-.150,.262),(-.118,.300),(-.140,.312),(-.112,.330),(-.118,.352),(-.098,.348),(-.090,.366),(-.074,.350),(-.058,.358),(-.056,.336),(-.050,.300),(-.018,.268),(.040,.262),(.080,.300),(.070,.350),(.095,.390),(.140,.400),(.118,.375),(.150,.372),(.135,.345),(.168,.330),(.142,.312),(.160,.285),(.130,.270),(.110,.235),(.060,.190),(.010,.180),(.0,.175),(-.050,.196),(-.085,.232),(-.098,.262),(-.112,.246),(-.120,.268)]
with p.at(0,0,.045,rz=pi/2,rx=pi/2): p.poly([(-x if False else x,z) for x,z in CK],'copperk' if False else 'verdigris#9fd0b8',.010)
for s in(-1,1): [p.tube([(s*.0075,-.01+.0+.022*j,.045+.245-.008*j+.0),(s*.0085,.030+.022*j,.045+.225-.006*j),(s*.0075,.060+.018*j,.045+.240)],.0042,BO,5,smoothn=3) for j in range(4)]; ball(p,(s*.006,-.088,.045+.325),.007,'PLAIN_0c0806_.1_0',8); [ball(p,(s*.006,y,.045+z),.0045,BS,6) for y,z in((-.02,.21),(.02,.205),(.06,.225),(.09,.30))]
# 4 a china dog from a mantelpiece
p=K('fig4'); foot(p,'PLAIN_2a4a8a_.2_0')
def dog(x,y,z): ax=np.abs(x); d=ell(x,y,z,(0,.03,.150),(.082,.090,.095)); d=smin(d,rc(x,y,z,(0,-.01,.20),(0,-.025,.28),.062,.050),.03); d=smin(d,ell(x,y,z,(0,-.035,.325),(.062,.060,.056)),.02); d=smin(d,ell(x,y,z,(0,-.095,.305),(.030,.034,.024)),.015); d=smin(d,rc(ax,y,z,(.052,-.02,.345),(.082,-.030,.262),.018,.028),.012); d=smin(d,rc(ax,y,z,(.040,-.060,.200),(.042,-.080,.095),.026,.022),.015); d=smin(d,ell(ax,y,z,(.044,-.098,.088),(.024,.032,.015)),.01); d=smin(d,ell(ax,y,z,(.080,.03,.110),(.035,.060,.045)),.02); d=smin(d,rc(x,y,z,(.0,.11,.10),(.07,.12,.125),.022,.018),.015); return smax(d+.0022*np.sin(z*150+np.sin(x*60)*2)*(np.abs(x)>.045),.074-z,.006)
flesh(p,dog,(-.14,-.16,.06),(.14,.18,.42),.0066,'PLAIN_f4f0e6_.1_0',7000,mfn=lambda c,n:'PLAIN_a84a2a_.12_0' if (abs(c[0])>.058 and .235<c[2]<.36) or noise(np.array([c[0]*1.]),np.array([c[1]*1.]),np.array([c[2]*1.]),13,9)[0]>.44 else 'PLAIN_f4f0e6_.1_0'); [ball(p,(s*.024,-.088,.338),.0085,'PLAIN_100a08_.05_0',10) for s in(-1,1)]; ball(p,(0,-.128,.312),.0105,'PLAIN_100a08_.1_0',10,(1.2,.8,.8)); p.torus((0,-.018,.262),.058,.0065,'PLAIN_d8a838_.2_1',30,6,rot=(-.25,0,0)); p.torus((0,-.082,.236),.013,.004,'PLAIN_d8a838_.2_1',14,5,'y'); [p.tube([(s*.012,-.090,.352),(s*.028,-.084,.360)],.002,'PLAIN_3a2418_.2_0',4) for s in(-1,1)]
p.tube([(-.013,-.120,.292),(-.006,-.127,.286),(0,-.125,.293),(.006,-.127,.286),(.013,-.120,.292)],.0018,'PLAIN_3a2418_.2_0',4,smoothn=3)
# 5 a teapot, with a cosy
p=K('fig5'); foot(p,'PLAIN_f0ead8_.12_0'); p.lathe([(0,.075),(.060,.078),(.066,.088),(.105,.120),(.128,.175),(.118,.235),(.080,.275),(.050,.285)],'PLAIN_f0ead8_.12_0',44); p.lathe([(.062,.278),(.060,.290),(.030,.306),(.010,.312),(.014,.325),(.010,.338),(0,.342)],'PLAIN_f0ead8_.12_0',30); p.torus((0,0,.280),.063,.0045,'PLAIN_d8a838_.2_1',36,6)
p.tube([(0,-.105,.150),(0,-.170,.165),(0,-.195,.225),(0,-.235,.262)],.019,'PLAIN_f0ead8_.12_0',12,smoothn=5); p.torus((0,-.238,.264),.017,.005,'PLAIN_d8a838_.2_1',18,6,rot=(.75,0,0)); p.tube([(0,.112,.225),(0,.185,.240),(0,.200,.175),(0,.115,.140)],.0125,'PLAIN_f0ead8_.12_0',10,smoothn=5)
def cosy(u,v): a=u*2*pi; r=.133+.004*math.sin(a*30)*1.; z=.105+.135*v; k=.112+.022*math.sin((v*.86+.12)*pi); return((k+.0035*math.sin(a*44)+.010)*math.cos(a),(k+.0035*math.sin(a*44)+.010)*math.sin(a),z)
p.grid(cosy,132,14,'knit#c8503a',closed_u=True,mfn=lambda u,v:['knit#c8503a','knit#e8c060','knit#4a8a8a'][int(v*6)%3],tile=.12); [p.torus((0,0,z),r,.007,'knit#c8503a',44,6) for z,r in((.106,.137),(.240,.128))]
# ---- weather, bottled: rain, sun, and one that was put up in a temper
def cloud(p,c,r,hue,sd,em=None):
    rn=random.Random(sd)
    for i in range(17):
        a=rn.random()*2*pi; d=rn.random()**.6*r*.92; h=(1-(d/r)**2)*r*.42*rn.random(); q=r*(.30+.22*rn.random())*(1-.35*d/r); ball(p,(c[0]+d*math.cos(a),c[1]+d*math.sin(a)*.9,c[2]+h),q,f'PLAIN_{hue}_.95_0' if not em or i%5 else em,12,(1,1,.82))
def bottle(n,name,tag,wx):
    p=K(n); p.lathe([(0,.045),(.10,.030),(.150,.004),(.185,.0),(.205,.018),(.210,.05),(.210,.560),(.200,.615),(.165,.665),(.110,.705),(.078,.745),(.070,.80),(.070,.905),(.088,.912),(.090,.945),(.072,.955)],'GLASS_clear',48,cap=False); p.torus((0,0,.022),.196,.010,'GLASS_clear',48,6)
    for z in(.14,.50): p.torus((0,0,z),.2125,.0045,'GLASS_clear',48,5) # the mould left two rings
    p.lathe([(0,.870),(.060,.870),(.064,.93),(.068,1.000),(.060,1.012),(0,1.014)],'PLAIN_b08a5a_.9_0',26)
    p.grid(lambda u,v:(lambda a,q:((.071+.013*math.sin(v*pi)*(.6+.4*math.sin(a*3+1)))*math.cos(a),(.071+.013*math.sin(v*pi)*(.6+.4*math.sin(a*3+1)))*math.sin(a),1.020-v*(.150+.045*math.sin(a*5)+.03*math.sin(a*9+2))))(u*2*pi,0),56,10,'PLAIN_%s_.3_0'%tag[1],closed_u=True); p.lathe([(0,1.022),(.055,1.021),(.074,1.012)],'PLAIN_%s_.3_0'%tag[1],30)
    for i in range(3): p.torus((0,0,.822+.011*i),.0745,.0065,C_('c8b07a','.9'),30,6)
    p.tube([(.074,-.01,.832),(.135,-.05,.800),(.185,-.105,.735),(.196,-.128,.690)],.0060,C_('c8b07a','.9'),6,smoothn=4)
    with p.at(.196,-.150,.560,rx=-.05,rz=.72):
        p.box((0,0,0),(.180,.005,.250),PAP); p.torus((0,-.002,.105),.014,.0035,BO,18,5,'y')
        for i,(t,w,h) in enumerate(((name,.165,.050),(tag[0],.120,.034),('KEEP UPRIGHT~',.140,.026))): word(p,t,(0,-.0045,.050-.052*i),w,h)
    wx(p)
def rain(p):
    cloud(p,(0,0,.470),.142,'aeb8c4',3); r=random.Random(8)
    for i in range(46): a=r.random()*2*pi; d=.145*r.random()**.5; z=.10+.30*r.random(); L_=.035+.05*r.random(); p.tube([(d*math.cos(a)+.012,d*math.sin(a),z+L_),(d*math.cos(a),d*math.sin(a),z)],.0022,'EMIT_a8d4ff_1.2',4)
    p.lathe([(0,.074),(.12,.072),(.188,.078),(.192,.060),(.150,.040),(0,.050)],'PLAIN_2a4a5a_.05_0',36); [p.torus((.09*math.cos(i*2.1),.09*math.sin(i*2.1),.0755),.012+.009*(i%3),.0016,'PLAIN_c8dce8_.1_0',16,4) for i in range(6)]
def sun(p):
    ball(p,(0,0,.385),.074,'EMIT_ffcc60_7',26); [p.tube([(.095*math.cos(a),-.004,.385+.095*math.sin(a)),((.128+.018*(i%2))*math.cos(a),-.004,.385+(.128+.018*(i%2))*math.sin(a))],.0055,'EMIT_ffd880_5',6) for i,a in enumerate([k*pi/8 for k in range(16)])]
    cloud(p,(-.075,-.065,.255),.066,'fbf6ec',5); cloud(p,(.095,.035,.475),.052,'fbf6ec',6)
    p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),.062+.030*math.sin(a*2+1)*(r/.19)**2+.034*(1-(r/.19)**2)))(u*2*pi,v*.19),44,10,'PLAIN_6a9a4a_.95_0',closed_u=True)
    r=random.Random(4)
    for i in range(70): a=r.random()*2*pi; d=.17*r.random()**.5; z=.090-.02*(d/.19)**2; p.tube([(d*math.cos(a),d*math.sin(a),z-.01),(d*math.cos(a)+.006*r.uniform(-1,1),d*math.sin(a)+.004,z+.018+.016*r.random())],.0015,'PLAIN_8ab85a_.9_0',3)
def storm(p):
    cloud(p,(0,0,.440),.150,'3a3c48',11,'EMIT_b8a8ff_2.4'); cloud(p,(.02,.02,.540),.100,'5a5a68',12)
    for a0,sd in((.6,1),(3.4,7)):
        r=random.Random(sd); P=[(.055*math.cos(a0),.055*math.sin(a0),.40)]
        for i in range(6): P.append((P[-1][0]+r.uniform(-.040,.040),P[-1][1]+r.uniform(-.022,.022),P[-1][2]-.054))
        for i in range(6): p.tube([P[i],P[i+1]],.0046-.0004*i,'EMIT_e0d4ff_16',5)
        q=P[3]; p.tube([q,(q[0]+.035,q[1]-.01,q[2]-.045),(q[0]+.028,q[1]-.02,q[2]-.085)],.0022,'EMIT_e0d4ff_11',4)
    p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),.062+.014*math.sin(a*3+r*50)+.012*math.sin(a*5-r*70)))(u*2*pi,v*.192),60,14,'PLAIN_1a2834_.08_0',closed_u=True)
bottle('bottle0','RAIN~',('TUESDAY~','3a5a8a'),rain); bottle('bottle1','BRIGHT SPELLS~',('A SUNDAY~','c89a2a'),sun); bottle('bottle2','DO NOT OPEN~',('AUGUST~','5a1a2a'),storm)
# ---- a storm lantern that stands where it is put
p=K('lantern'); EN='enamel#2f5a4a'; EM='EMIT_ffc070_13'
p.lathe([(0,0),(.215,0),(.232,.014),(.232,.036),(.205,.050),(.150,.058)],'castiron',48); [p.box((.205*math.cos(a),.205*math.sin(a),.012),(.085,.050,.024),'castiron',rot=(0,0,a)) for a in(.4,2.5,4.6)]
p.lathe([(.150,.056),(.172,.066),(.180,.090),(.180,.150),(.166,.180),(.118,.200),(.098,.206),(.098,.232)],EN,48,cap=False); p.torus((0,0,.108),.1815,.0055,BO,48,6); p.cyl((.128,-.075,.196),.024,.030,BO,18,bev=.005)
p.lathe([(.098,.228),(.116,.232),(.118,.252),(.100,.258),(.060,.262),(.050,.282),(.0,.284)],BO,40); p.cyl((.140,0,.244),.007,.070,ST,8,'x'); p.cyl((.180,0,.244),.021,.010,BO,20,'x',bev=.003)
p.lathe([(.090,.256),(.110,.290),(.134,.350),(.138,.392),(.120,.460),(.096,.512),(.090,.530)],'GLASS_clear',44,cap=False); p.lathe([(0,.284),(.020,.290),(.036,.325),(.034,.360),(.018,.410),(.0,.452)],EM,20)
for i in range(4):
    a=pi/4+i*pi/2; p.tube([(.104*math.cos(a),.104*math.sin(a),.262),(.146*math.cos(a),.146*math.sin(a),.345),(.150*math.cos(a),.150*math.sin(a),.395),(.106*math.cos(a),.106*math.sin(a),.515)],.0040,ST,6,smoothn=4)
for z,r in((.330,.146),(.395,.1525),(.455,.134)): p.torus((0,0,z),r,.0035,ST,44,5)
p.lathe([(.086,.522),(.118,.530),(.122,.546),(.098,.560),(.084,.600),(.084,.640),(.112,.652),(.116,.668),(.070,.694),(.030,.702),(0,.704)],EN,44); [p.box((.0855*math.cos(a),.0855*math.sin(a),.622),(.004,.018,.022),'PLAIN_100c0a_.9_0',rot=(0,0,a)) for a in[i*pi/6 for i in range(12)]]
for s in(-1,1): p.tube([(s*.168,0,.120),(s*.226,0,.150),(s*.236,0,.300),(s*.236,0,.500),(s*.205,0,.606),(s*.100,0,.628)],.0125,EN,10,smoothn=5); p.cyl((s*.236,0,.470),.017,.020,BO,12,'x',bev=.003)
p.tube([(-.246,0,.470),(-.262,0,.600),(-.190,0,.800),(0,0,.868),(.190,0,.800),(.262,0,.600),(.246,0,.470)],.0055,ST,7,smoothn=6); p.cyl((0,0,.868),.018,.150,'wood#6a4428',18,'x',bev=.005)
p.poly([(.03,-.183,.105),(.085,-.160,.105),(.085,-.160,.140),(.03,-.183,.140)],PAP,.002) if False else None
for q in PARTS: q.build()
if arg('look'):
    from PIL import Image; T='/tmp/claude-0/s/694743953794/scratchpad/'; Q=[]; only=[a for a in sys.argv if a.startswith('only=')]; only=only[0][5:].split(',') if only else None
    for i,q in enumerate(PARTS):
        if only and not any(q.name[2:].startswith(o) for o in only): continue
        o=q.obj; d=max(o.dimensions); render(T+f'dk{i}.jpg',(i*6+d*.62,-d*1.5,d*.95),(i*6,0,o.dimensions.z*.42),42,(400,320),10); Q.append(Image.open(T+f'dk{i}.jpg'))
    n=6; W=Image.new('RGB',(min(n,len(Q))*400,-(-len(Q)//n)*320))
    for i,m in enumerate(Q): W.paste(m,(i%n*400,i//n*320))
    W.save(T+'dk.jpg',quality=88); print('RENDERED',len(Q))
else: bake_ao([p.obj for p in PARTS],24,.6); export('tarnkit')
