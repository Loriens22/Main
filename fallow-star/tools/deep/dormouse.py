"""DORMOUSE: six wheels, and nobody built it. A cutting, taken from a car and grown in the last bed of the Cuttings under Lyravia: a coat, a cream belly, two eyes that are lamps, ears, a tail; shelf fungus over the wheels, moss for tyres, a cap for a roof whose gills are the cabin light. The same measures and the same names as badger.py, so that everything that drives a BADGER drives this. +Y ahead, Z up, metres. dormouse.py [look]"""
from grow import *
import grow
from scipy.interpolate import PchipInterpolator as Pc
for k_ in grow.TL: grow.TL[k_]*=.22
rg=np.random.default_rng(373); U=lambda a,b:float(rg.uniform(a,b)); L('car'); Q_=ALL['car'][1]; KIDS=[]
FUR='LIVE_fluff_f2e2c4_c27a2c_ffb060_.02'; DFUR='LIVE_fluff_8a5220_6a3a16_a06030_.01'; CRM='LIVE_fluff_f8ecd4_e8cfa4_ffe0b0_.02'; BARK='LIVE_bark_4a362a_8a684a_304020_0'; TWIG='LIVE_bark_6a4a34_a07a50_402818_0'; WD='LIVE_wood_7a4c28_dca868_402010_0'; MOSS='LIVE_moss_2f5a30_93c25a_406030_.02'; LEAF='LIVE_leaf_2f6e40_a4d066_60a040_.05'; VINE='LIVE_leaf_3a6a30_8ab850_507020_.03'
CAPM='LIVE_petal_5a2414_a8562a_ff8040_.02_w'; GILL='LIVE_gill_f6e2c4_ffd9a0_ffc070_.55_b1'; SHELF='LIVE_felt_f0d8a8_9a4a24_ffb070_.03'; SHG='LIVE_gill_f4e4cc_e0b890_ffd0a0_.10'; AMB='LIVE_resin_a04808_ffb84a_ff9a30_.9_b2_w'; BELL='LIVE_petal_7a2a6a_f0a0d4_ff70c0_.10'; ROOT='LIVE_bark_c8a880_f0dcb8_604830_0'; SILK='LIVE_fluff_f4f0ea_ffffff_c0c8e0_.05'
BLK='PLAIN_0b0907_.04_0'; NOSE='PLAIN_3a1c14_.16_0'; HORN='PLAIN_e8d8b4_.30_0'; THORN='PLAIN_6a2a22_.22_0'; BS='brass#e0b860'; DK='darkmetal'
def N(n,o=(0,0,0),rot=(0,0,0)): # one node: what was made by hand, and what grew on it
    p=Part(n,None,o,rot); g=G('g_'+n); KIDS.append((g,p)); return p,g
sg=lambda v,e:np.sign(v)*np.abs(v)**e
class Shell:
    """a skin through cross-sections: y, half width, bottom, top, squareness"""
    def __init__(s,T): T=np.array(sorted(T)); s.y=(T[0,0],T[-1,0]); s.f=[Pc(T[:,0],T[:,i]) for i in range(1,5)]
    def __call__(s,y,a,o=0.): w,b,t,e=[f(y) for f in s.f]; c=(b+t)/2; h=(t-b)/2; return np.stack(np.broadcast_arrays((w+o)*sg(np.cos(a),2/e),y,c+(h+o)*sg(np.sin(a),2/e)),-1)
    def norm(s,y,a): d=1e-3; n=unit(np.cross(s(y+d,a)-s(y-d,a),s(y,a+d)-s(y,a-d))); p=s(y,a); w,b,t,e=[f(y) for f in s.f]; q=p-np.stack(np.broadcast_arrays(0*y,y,(b+t)/2),-1); return n*np.where(np.sum(n*q,-1,keepdims=True)<0,-1,1)
    def skin(s,g,m,y0,y1,a0,a1,nu,nv,o=0.,gf=None,bump=None,flip=None):
        Y=np.linspace(y0,y1,nv+1)[:,None]*np.ones((1,nu+1)); A=np.linspace(a0,a1,nu+1)[None]*np.ones((nv+1,1)); P=s(Y,A,o)
        if bump is not None: P=P+s.norm(Y,A)*bump(P)[...,None]
        gg=0. if gf is None else gf(P); mid=np.array([0,(y0+y1)/2,.45]); g.grid(m,P,None,gg,0.); q=g.P[-1]; nn=s.norm(Y,A).reshape(-1,3); bad=np.sum(q[3]*nn)<0
        if bad: g.P[-1]=(q[0],q[1],q[2][:,::-1],-q[3])+q[4:]
        return P
UP=Shell([(-2.46,.44,.12,.84,2.2),(-2.28,.66,.10,1.00,2.3),(-1.90,.87,.14,1.13,2.5),(-1.40,.95,.20,1.13,2.9),(-1.06,.965,.25,1.00,4.6),(-.5,.975,.27,.96,7),(.4,.975,.27,.96,7),(1.02,.95,.27,.95,4.8),(1.45,.87,.24,.91,2.8),(1.95,.71,.18,.79,2.35),(2.35,.50,.12,.63,2.15),(2.62,.30,.13,.47,2.0),(2.74,.10,.22,.37,2.0)])
TUB=Shell([(-2.40,.50,.0,.50,2.6),(-2.20,.74,-.20,.55,3),(-1.6,.84,-.34,.55,3.6),(0,.86,-.37,.55,3.8),(1.0,.82,-.35,.55,3.6),(1.9,.66,-.24,.45,3),(2.30,.45,-.06,.36,2.4),(2.52,.22,.06,.30,2.1),(2.58,.05,.16,.22,2)])
coat=lambda P:np.clip(sst(.34,.66,P[...,2]+.10*sn(P[...,0]*3,P[...,1]*3,P[...,2]*3,1.,3)-.10*sst(1.6,2.5,P[...,1])),0,1) # cream below, gold above, and a pale muzzle
lump=lambda P:.010*sn(P[...,0],P[...,1],P[...,2],4.,5)+.004*sn(P[...,0],P[...,1],P[...,2],14.,6)
def hairs(g,S_,n,y0,y1,a0,a1,Ln=(.045,.085),w=.0055,m=FUR,m2=None,gf=coat,lay=.42,flow=(0,-1,-.10),ok=None): # combed towards the tail; m2: darker, along the spine
    y=rg.uniform(y0,y1,n); a=rg.uniform(a0,a1,n); p=S_(y,a); nn=S_.norm(y,a)
    if ok is not None: k=ok(p); y,a,p,nn=y[k],a[k],p[k],nn[k]
    tuft(g,p,nn,Ln,w,m,m2,gf,lay,flow)
def tuft(g,p,nn,Ln,w,m,m2=None,gf=None,lay=.42,flow=(0,-1,-.1),spine=.13):
    n=len(p); fl=np.array(flow,float)+rg.normal(0,.20,(n,3)); fl=unit(fl-nn*np.sum(fl*nn,1,keepdims=True)); d=unit(fl+nn*(lay+rg.uniform(-.15,.25,(n,1)))); L_=rg.uniform(*Ln,n)[:,None]; sd=unit(np.cross(d,nn))*w; b=p-nn*.004; t=b+d*L_; mid=b+d*L_*.5+nn*L_*.05
    V_=np.stack([b-sd,b+sd,mid-sd*.75,mid+sd*.75,t],1); T=np.array([[0,1,3],[0,3,2],[2,3,4]]); NN=np.repeat(unit(nn+d*.25)[:,None],5,1); gg=np.repeat((gf(p) if gf is not None else np.full(n,.5))[:,None],5,1)+np.array([-.18,-.18,.0,.0,.22])+rg.uniform(-.09,.09,(n,1)); uv=np.zeros((n,5,2)); uv[...,0]=rg.uniform(0,1,(n,1)); uv[...,1]=np.array([0,0,.03,.03,.06])+rg.uniform(0,1,(n,1)); dark=(np.abs(p[:,0])<spine*rg.uniform(.6,1.2,n))&(p[:,2]>.55) if m2 else np.zeros(n,bool)
    for mm,k in((m,~dark),(m2,dark)):
        if mm and k.any(): c=int(k.sum()); g.raw(mm,V_[k].reshape(-1,3),(T[None]+5*np.arange(c)[:,None,None]).reshape(-1,3),NN[k].reshape(-1,3),uv[k].reshape(-1,2),gg[k].ravel(),0.)
def rings(g,c,d,r,n=9,m=WD,rim=BARK,seed=0,k=30): # sawn across: a ring for every year
    N_=n*3; ph=seed*1.7; lb=lambda th,t:1+.035*np.sin(th*2+ph)+.02*np.sin(th*5+ph*2); pr=[(max(r*(1-i/N_),0. if i==N_ else .001),.003*math.cos(i*2.094)) for i in range(N_+1)]; g.spin(m,pr,k,[(.95 if i%3 else .10)*(1-.25*(i/N_)) for i in range(N_+1)],0.,lb,c,0,2*pi,d); g.spin(rim,[(r*1.0,-.01),(r*1.0,.006),(r*1.07,.008),(r*1.12,-.004),(r*1.12,-.03)],k,0.4,0.,lambda th,t:lb(th,t)*(1+.03*np.sin(th*17+ph)*t),c,0,2*pi,d)
    for i in range(3): a=ph+i*2.3; e,f=frame_(d); u=e*math.cos(a)+f*math.sin(a); g.tube('PLAIN_2a1810_.8_0',[np.array(c)+unit(np.array(d,float))*.004+u*r*.12,np.array(c)+unit(np.array(d,float))*.004+u*r*U(.5,.9)],[.004,.0015],4)
def frame_(d): d=unit(np.array(d,float)); a=np.array([0,0,1.]) if abs(d[2])<.9 else np.array([1.,0,0]); e=unit(np.cross(a,d)); return e,np.cross(d,e)
def wand(g,pts,r0,r1,m=TWIG,n=14,k=8,gn=(0,.8),kn=0,cap=1): # a branch, with knots where something once was
    C=path(pts,n); g.tube(m,C,lambda t,th:lerp(r0,r1,t)*(1+.08*np.sin(th*3+t*9)+.05*np.sin(t*37)),k,gn,(0,0),cap=cap)
    for j in range(kn): i=int(U(.15,.85)*(n-1)); a=U(0,6.28); T=unit(C[min(i+1,n-1)]-C[max(i-1,0)]); e,f=frame_(T); u=e*math.cos(a)+f*math.sin(a); q=lerp(r0,r1,i/n); g.ball(m,C[i]+u*q*.7,q*.55,8,5,(.2,1),0.,(1,1,.6),u)
    return C
def cord(g,c,d,r,n=4,m=SILK,t=.007): e,f=frame_(d); d=unit(np.array(d,float)); h=np.linspace(0,2*pi*n,n*14+1); g.tube(m,np.array(c)+(e[None]*np.cos(h)[:,None]+f[None]*np.sin(h)[:,None])*(r+t*.5)+d[None]*((h/(2*pi)-n/2)*t*1.8)[:,None],t,5,(.2,.9))
def lf(g,p,d,up,L_,W_,m=LEAF,cu=.6,q=(8,4),wav=.05): g.leaf(m,p,d,up,L_,W_,cu,.18,q,None,wav,2.5,(0,1),0.,0.,U(0,6),-.05); g.tube(VINE,[np.array(p),np.array(p)+unit(np.array(d,float))*L_*.45+unit(np.array(up,float))*L_*.02],[W_*.07,W_*.03],4)
# ================================================================ the body
H,h=N('HULL'); EA=.86; EYE=[UP(1.93,EA if s>0 else pi-EA,-.055) for s in(-1,1)]
for y0,y1,nv in((-2.46,-1.06,18),(1.06,2.74,24)): UP.skin(h,FUR,y0,y1,-pi/2,1.5*pi,52,nv,0.,coat,lump)
YA,YB=-.235,.862; AD=pi+.435 # the pilot's door is cut out of the left side and hung on its own hinges
UP.skin(h,FUR,-1.06,YA,.752*pi,2.248*pi,46,8,0.,coat,lump); UP.skin(h,FUR,YA,YB,AD,2.248*pi,34,10,0.,coat,lump); UP.skin(h,FUR,YB,1.06,.752*pi,2.248*pi,46,3,0.,coat,lump)
TUB.skin(h,CRM,-2.40,2.58,pi-.35,2*pi+.35,40,38,0.,lambda P:sst(-.30,.2,P[...,2]),lambda P:.012*sn(P[...,0],P[...,1],P[...,2],6.,9)); h.spin(CRM,[(.5,0),(.3,-.06),(0,-.08)],20,.5,0.,None,(0,-2.38,.24),0,2*pi,(0,1,0))
clear=lambda p:np.min([np.linalg.norm(p-e,axis=1) for e in EYE],axis=0)>.245
hairs(h,UP,5200,-2.44,-1.02,-.28,pi+.28,m2=DFUR); hairs(h,UP,6200,1.0,2.70,-.30,pi+.30,(.026,.050),.0036,m2=DFUR,ok=clear,lay=.26); hairs(h,UP,1500,-1.06,1.04,-.30,.235*pi,(.035,.065)); hairs(h,UP,420,-1.06,YA-.02,.765*pi,pi+.30,(.035,.065)); hairs(h,UP,150,YB+.03,1.04,.765*pi,pi+.30,(.035,.06)); hairs(h,TUB,1500,-2.2,2.3,pi-.1,2*pi+.1,(.03,.06),m=CRM,gf=lambda p:sst(-.3,.2,p[:,2]),lay=.6)
for s in(-1,1): # roots run along under the coat, from hip to shoulder: that is the frame
    wand(h,[(s*.70,-2.25,.02),(s*.885,-1.5,.13),(s*.90,-.5,.17),(s*.90,.5,.17),(s*.86,1.4,.13),(s*.60,2.2,.06)],.075,.050,ROOT,30,10,(0,1),4,2); wand(h,[(s*.72,-2.0,-.10),(s*.88,-1.1,.02),(s*.89,.2,.05),(s*.84,1.2,.02),(s*.62,2.0,-.04)],.038,.026,ROOT,26,7,(0,1),2,2)
    for y in(-1.25,-.5,.5,1.25): wand(h,[(s*.90,y+.10,.17),(s*.86,y+.02,-.08),(s*.70,y-.05,-.30),(s*.36,y-.04,-.40)],.034,.014,ROOT,10,7,(0,1),1)
for i in range(9): y=-1.9+.47*i; wand(h,[(-.62,y,-.33+.05*abs(y)/2),(-.2,y+.05,-.405+.05*abs(y)/2),(.25,y-.04,-.405+.05*abs(y)/2),(.62,y+.02,-.33+.05*abs(y)/2)],.022,.016,ROOT,9,6,(0,1),1,2)
# ---- the face
for s,E in zip((-1,1),EYE):
    n_=UP.norm(np.array(1.93),np.array(EA if s>0 else pi-EA)); RE=.205; d=unit(np.array([s*.16,1.,.10])); up=unit(Zu-d*d[2]); ee=np.cross(d,up); h.ball(BLK,E,RE,30,20,(0,0),0.,(1,1,1)); ed,ef=frame_(n_)
    h.spin(DFUR,[(.262,.01),(.246,.052),(.222,.075),(.200,.066)],34,[.6,.35,.15,.0],0.,None,E,0,2*pi,n_); a_=rg.uniform(0,2*pi,420); rr_=rg.uniform(.205,.262,420); tuft(h,E+(ed[None]*np.cos(a_)[:,None]+ef[None]*np.sin(a_)[:,None])*rr_[:,None]+n_*(.075-.5*np.clip(rr_-.222,0,1))[:,None],unit(np.tile(n_,(420,1))+(ed[None]*np.cos(a_)[:,None]+ef[None]*np.sin(a_)[:,None])*.7),(.022,.050),.0045,DFUR,FUR,None,.7,(0,-1,.1),9) if False else tuft(h,E+(ed[None]*np.cos(a_)[:,None]+ef[None]*np.sin(a_)[:,None])*rr_[:,None]+n_*(.075-.5*np.clip(rr_-.222,0,1))[:,None],unit(np.tile(n_,(420,1))+(ed[None]*np.cos(a_)[:,None]+ef[None]*np.sin(a_)[:,None])*.7),(.022,.050),.0045,DFUR,None,None,.7,(0,-1,.1))
    lamp,lg=N('LAMP_'+('l' if s<0 else 'r'),tuple(E)); an=np.linspace(0,.60,7)[::-1]; lg.spin('EMIT_ffe9c0_6',[((RE+.004)*math.sin(q),(RE+.004)*math.cos(q)) for q in an],28,0.,0.,None,(0,0,0),0,2*pi,d); empty('P_lamp_'+('l' if s<0 else 'r'),tuple(E+d*.32)); h.spin(AMB,[((RE+.003)*math.sin(q),(RE+.003)*math.cos(q)) for q in(.76,.68,.60)],30,[.2,.7,1.],0.,None,E,0,2*pi,d)
    # a lid, not quite open: it was asleep for eleven years
    th=np.linspace(0,1,19)[None]; vv=np.linspace(0,1,7)[:,None]; fw=unit(n_*.62+d*.55); fu=unit(Zu-fw*fw[2]); fs=np.cross(fw,fu); az=lerp(-1.62,1.62,th); el=lerp(1.75,.52,vv)*(1-.0*th)-.20*np.abs(az/1.62)**2*vv; D3=(fw[None,None]*(np.cos(el)*np.cos(az))[...,None]+fs[None,None]*(np.cos(el)*np.sin(az))[...,None]+fu[None,None]*np.sin(el)[...,None]); D3=unit(fw[None,None]*(np.cos(el))[...,None]*np.cos(az)[...,None]+fs[None,None]*np.sin(az)[...,None]*.95+fu[None,None]*(np.sin(el)*np.cos(az*.62))[...,None]); P_=D3*(RE+.020); _,ld=N('A_lid_'+('l' if s<0 else 'r'),tuple(E)); print('LID',s,np.round([fs[0],fs[2],-fs[1]],3).tolist()); ld.grid(FUR,P_,None,.92-.25*vv,0.,out=(0,0,0)); q=rg.integers(0,7,260),rg.integers(0,19,260); tuft(ld,P_[q]+rg.normal(0,.008,(260,3)),D3[q],(.025,.05),.0045,FUR,None,lambda p:np.full(len(p),.9),.35,(0,-.6,.8))
    ld.tube(DFUR,P_[-1],.010,6)
    for k in range(3,17): b=P_[-1,k]; o=D3[-1,k]; ld.tube(BLK,path([b,b+o*.040+up*.004,b+o*.066+up*.034],5),[.0038,.0032,.0024,.0015,.0006],4)
nz_=np.array([0,2.765,.315]); h.ball(NOSE,nz_,.082,22,14,(0,1),0.,(1,1,.80),(0,0,1),lambda th,t:1+.10*np.cos(2*th)*math.sin(t*pi)); [h.ball(BLK,nz_+np.array([s*.034,.066,-.004]),.017,10,6,(0,0),0.,(1,1,.8),(0,1,0)) for s in(-1,1)]; h.tube('PLAIN_4a2a20_.6_0',path([(0,2.80,.255),(0,2.775,.20),(0,2.70,.155)],7),.006,5); [h.tube('PLAIN_4a2a20_.6_0',path([(0,2.70,.155),(s*.09,2.66,.120),(s*.18,2.56,.135),(s*.23,2.48,.175)],9),[.006]*7+[.004,.002],5) for s in(-1,1)]
for s in(-1,1): # two teeth, and whiskers
    h.spin(HORN,[(.024,0),(.026,.03),(.024,.075),(.017,.082),(0,.083)],12,0.,0.,lambda th,t:1-.35*np.abs(np.sin(th))**2,(s*.027,2.690,.158),0,2*pi,(0,.12,-1))
    for k in range(9): b=np.array([s*(.115+.012*(k%3)),2.62-.03*(k//3),.27+.032*(k%3)]); a=.35-.33*(k%3)*.5+.15*(k//3); h.tube('PLAIN_f4e8d0_.4_0',path([b,b+np.array([s*.16,.03,.02+.04*(k%3)]),b+np.array([s*(.40+.05*k/3),-.10,-.02+.09*(k%3)])],9),np.linspace(.0034,.0006,9),4); h.ball(DFUR,b,.007,6,4)
    # ears: one round leaf-cup each, pink where the light comes through
    c0_=np.array([s*.70,.72,1.70]); c=np.zeros(3); _,eg=N('A_ear_'+('l' if s<0 else 'r'),tuple(c0_)); d=unit(np.array([s*.42,.86,.28])); eg.spin('LIVE_petal_ffd8c8_e89a90_ff8a70_.06',[(0,.012),(.10,.020),(.165,.052),(.198,.098)],26,[0,.3,.8,1],0.,lambda th,t:1+.05*np.sin(th*2+1)*t,c+Zu*.16,0,2*pi,d,inside=True); eg.spin(FUR,[(0,-.012),(.11,-.002),(.178,.036),(.204,.090),(.198,.100)],26,[.8,.9,1,1,.7],0.,lambda th,t:1+.05*np.sin(th*2+1)*t,c+Zu*.16,0,2*pi,d); e,f=frame_(d); th=rg.uniform(0,2*pi,420); r_=rg.uniform(.10,.205,420); q=c+Zu*.16+(e[None]*np.cos(th)[:,None]+f[None]*np.sin(th)[:,None])*r_[:,None]+d*(.40*r_**1.9*4.2-.01)[:,None]; tuft(eg,q,np.tile(-d,(420,1))*.8+unit(q-c-Zu*.16)*.6,(.03,.06),.005,FUR,None,lambda p:np.full(len(p),.95),.4,(0,-.3,1)); wand(eg,[c-Zu*.03,c+Zu*.06,c+Zu*.10-d*.01],.036,.030,TWIG,4,8)
    # gill slits in the cheek, breathing
    for k in range(6): y=1.36+.085*k; p=UP(y,.02 if s>0 else pi-.02,.004); n_=UP.norm(np.array(y),np.array(.02 if s>0 else pi-.02)); h.leaf(SHG,p+Zu*.115-Zu*.012*k,(0,-.22,-1),n_,.20,.026,-.35,.5,(8,3),lambda v:math.sin(min(1,v*.94+.05)*pi)**.5,g=(.2,.9),f=0.)
    # a dewdrop on a tendril: the mirror
    m_=wand(h,[(s*.92,.98,.93),(s*1.08,1.10,1.02),(s*1.17,1.07,1.16)],.014,.008,VINE,9,6); 
    for i in range(3): lf(h,m_[3+i*2],(s*.7,(-1)**i,.4),Zu,.085,.026)
    h.ball('PLAIN_dfe8ea_.03_1',(s*1.18,1.06,1.265),.098,24,14,(0,0),0.,(1,.45,1.05)); h.spin(VINE,[(.03,.075),(.055,.050),(.080,.02)],10,[0,.5,1],0.,lambda th,t:1+.3*np.cos(th*5)*t,(s*1.18,1.06,1.290),0,2*pi)
# ---- a log for a bumper, held in two forked hands; a cocoon for a winch
wand(h,[(-1.0,2.36,-.02),(-.62,2.66,.0),(0,2.76,.01),(.62,2.66,.0),(1.0,2.36,-.02)],.082,.082,BARK,34,18,(.2,.6),7,0); rings(h,(-1.015,2.345,-.021),(-.76,-.65,-.03),.078,7,seed=1,k=20); rings(h,(1.015,2.345,-.021),(.76,-.65,-.03),.078,7,seed=2,k=20)
for x,y in((-.55,2.70),(.18,2.752),(.72,2.60)): h.ball(MOSS,(x,y,.072),.065,14,7,(.3,1),0.,(1.7,1,.45)); tuft(h,np.array([x,y,.085])+rg.normal(0,.035,(60,3))*np.array([1.6,1,.2]),np.tile(Zu,(60,1)),(.02,.05),.003,MOSS,None,lambda p:np.full(len(p),.9),1.6)
for s in(-1,1):
    wand(h,[(s*.36,2.18,-.05),(s*.40,2.50,-.02),(s*.42,2.70,-.075)],.052,.040,TWIG,10,9,kn=1); [wand(h,[(s*.42,2.66,-.07),(s*(.42+q*.05),2.80,-.055),(s*(.42+q*.045),2.845,.03),(s*(.42+q*.04),2.80,.095)],.026,.012,TWIG,9,7) for q in(-1,1)]; cord(h,(s*.41,2.60,-.04),(0,1,-.1),.048,5)
    wand(h,[(s*.30,2.50,.0),(s*.31,2.58,-.12),(s*.30,2.62,-.17)],.024,.020,TWIG,6,7)
h.spin(SILK,[(.0,-.30),(.045,-.27),(.085,-.18),(.100,0),(.085,.18),(.045,.27),(0,.30)],20,0.7,0.,None,(0,2.60,-.17),0,2*pi,(1,0,0)); wand(h,[(-.36,2.60,-.17),(0,2.60,-.17),(.36,2.60,-.17)],.020,.020,TWIG,4,8,cap=2); hx_=np.linspace(0,2*pi*13,240); h.tube(SILK,np.stack([-.22+.44*np.abs(((hx_/hx_[-1]*2.)%2)-1),2.60+(.104-.018*np.abs(-1+2*np.abs(((hx_/hx_[-1]*2.)%2)-1))**2)*np.cos(hx_),-.17+(.104-.018*np.abs(-1+2*np.abs(((hx_/hx_[-1]*2.)%2)-1))**2)*np.sin(hx_)],1),.0065,5,(.2,1)); h.tube(SILK,path([(0,2.70,-.15),(0,2.80,-.09),(0,2.87,-.06),(0,2.875,-.10)],8),.007,5,(.2,1)); h.tube(THORN,path([(0,2.875,-.10),(0,2.90,-.15),(0,2.86,-.20),(0,2.80,-.17)],10),np.linspace(.016,.002,10),8)
# ---- shelf fungus over the wheels
for s in(-1,1):
    for i,y0 in enumerate((1.75,0,-1.75)):
        for j,(R,z,dy,w_) in enumerate(((.60,.545,0,.98),(.40,.655,.12*(-1)**i,1.0))):
            if i==0: R*=.93
            nt,nr=26,9; th=np.linspace(-1.42,1.42,nt+1)[None]; v=np.linspace(0,1,nr+1)[:,None]; w=1+.045*np.sin(th*5+i*2+j)+.03*np.sin(th*11+i); X=(.86-.06*(i==0)+R*w_*v*w*np.cos(th)*(.98)); Y=y0+dy+R*1.08*v*w*np.sin(th); Zt=z+.035*(1-v)**.8-.105*v**2.4*(1+.35*np.abs(np.sin(th)))+.010*np.sin(v*22)*v; Pt=np.stack([s*X,Y,Zt],-1); band=.5+.5*np.sin(v*17+1.+.4*np.sin(th*3)); gg=np.where(v>.86,0.,.25+.75*band)*np.ones_like(th); h.grid(SHELF,Pt,None,gg,0.,out=(s*.9,y0,z-3)); Pb=Pt-Zu*(.050*(1-v)**.5+.008)[...,None]; h.grid(SHG,Pb,None,.3+.5*v,0.,out=(s*.9,y0,z+3)); h.grid(SHELF,np.stack([Pt[-1],Pt[-1]+np.stack([s*.010*np.cos(th[0]),.010*np.sin(th[0]),0*th[0]-.010],-1),Pb[-1]],0),None,0.,0.,out=(s*.6,y0,z))
            for k in range(34): # and its gills
                t=-1.36+2.72*k/33; c0,c1=math.cos(t),math.sin(t); q=lambda r,dz:(s*(.86-.06*(i==0)+R*w_*r*c0*.98),y0+dy+R*1.08*r*c1,z+.035*(1-r)**.8-.105*r**2.4*(1+.35*abs(c1))-.012-.050*(1-r)**.5-dz); rr=(.28,.52,.76,.95); h.grid(SHG,np.array([[q(r,0) for r in rr],[q(r,.030*(1-abs(r-.55)*1.2)) for r in rr]]),None,.5,0.)
        [lf(h,(s*.985,y0+(.60 if i else .54)*q,.49),(s*.75,.35*q,.10+.45*(k==1)),(0,0,1),(.15,.20,.13)[k],(.045,.055,.04)[k],LEAF) for q in(-1,1) for k in(0,1,2) if k!=2 or q>0]
# ---- the back: amber under the coat, acorns in baskets, eleven rings, two berries that mind
for i,(x,y,r) in enumerate(((0,-1.30,.150),(-.27,-1.45,.115),(.27,-1.45,.115),(0,-1.66,.135),(-.24,-1.82,.095),(.24,-1.82,.095))): p=UP(y,pi/2-x/.9,-.02); h.ball(AMB,p,r,22,12,(0,1),0.,(1,1,.62)); h.spin(BARK,[(r*.98,-.03),(r*1.04,.03),(r*1.13,.036),(r*1.20,.0),(r*1.24,-.05)],22,[0,.4,.8,.5,.2],0.,lambda th,t,i=i:1+.05*np.sin(th*7+i),p,0,2*pi)
for s in(-1,1):
    for k in range(2):
        c=np.array([s*.79,-1.36-.42*k,.90]); H.lathe([(0,-.13),(.115,-.125),(.150,-.05),(.158,.06),(.150,.085)],'wicker#b08a58',20,c=tuple(c),cap=False); h.tube(TWIG,[c+np.array([.158*math.cos(a),.158*math.sin(a),.082+.004*math.sin(a*9)]) for a in np.linspace(0,2*pi,25)],.014,6,(.2,.8)); h.ball(WD,c+Zu*.075,.120,18,10,(.1,.5),0.,(1,1,1.12)); h.spin(BARK,[(.128,.10),(.134,.13),(.118,.19),(.07,.225),(.018,.235),(.013,.275),(0,.278)],18,[.2,.5,.7,.8,.5,.3,.3],0.,lambda th,t:1+.035*np.sin(th*12+t*20),c,0,2*pi)
    wand(h,[(s*.62,-1.18,1.06),(s*.95,-1.25,.98),(s*.98,-1.60,.95),(s*.94,-1.92,.92),(s*.60,-2.02,1.02)],.016,.013,VINE,16,6); c=UP(-2.30,(.18 if s>0 else pi-.18),.02); 
    for z,m_,r in((.0,'EMIT_ff2a14_1.6',.062),(-.125,'EMIT_ffb060_.8',.044)): q=c+np.array([0,-.03,z]); h.ball(m_,q,r,16,10); [lf(h,q+np.array([0,.01,0]),(math.cos(a),-.2,math.sin(a)),(0,-1,0),r*1.7,r*.55,LEAF,.7,(5,2)) for a in np.arange(5)*1.257+z]
rings(h,(0,-2.475,.47),(0,-1,.06),.40,11,seed=3,k=44)
H.grid(lambda u,v:(.19-.38*u,-2.492+.004*v,.27+.055*v),2,1,'DECAL_DO NOT WATER~',uvfn=lambda u,v:(u,v))
for s in(-1,1): # the name, on a stake such as one puts beside a seedling
    n_,g_=N('DECAL_NAME_'+('l' if s<0 else 'r')); x=s*1.012; n_.box((x-s*.006,.38,.795),(.014,.62,.13),'PLAIN_e4d2aa_.75_0',.006,2); [n_.cyl((x,.38+q*.27,.795),.010,.02,BS,8,axis='x') for q in(-1,1)]; n_.grid(lambda u,v:(x+s*.0022,.38+((u-.5)*.52)*s,.748+.094*v),2,1,'DECAL_DORMOUSE~',uvfn=lambda u,v:(u,v),flip=s<0)
# ================================================================ the glass house: boughs, dew, and a cap
P={s:dict(a0=(s*.86,1.02,.93),a1=(s*.74,.66,1.62),b0=(s*.92,-.24,.95),b1=(s*.78,-.22,1.66),c0=(s*.88,-1.02,.93),c1=(s*.76,-.90,1.62)) for s in(-1,1)}
for s in(-1,1):
    q=P[s]
    for a,b,r in(('a0','a1',.044),('b0','b1',.038),('c0','c1',.046)): A,B=np.array(q[a]),np.array(q[b]); wand(h,[A-Zu*.10,A+(B-A)*.35+np.array([s*.012,0,0]),A+(B-A)*.7,B+Zu*.03],r*1.15,r*.8,TWIG,12,10,(0,.8),3); cord(h,A+(B-A)*.10,B-A,r*1.05,6,SILK,.006); wand(h,[A+(B-A)*.70,B+np.array([0,.10 if b!='c1' else .14,.02])],.022,.012,TWIG,5,6); wand(h,[A+(B-A)*.74,B+np.array([0,-.14 if b!='c1' else -.05,.02])],.020,.010,TWIG,5,6)
    h.tube(ROOT,path(([q['a0'],(s*.93,.40,.955)] if s>0 else [])+[q['b0'],(s*.93,-.64,.955),q['c0']],14),.028,8,(.2,.9)); [lf(h,np.array(q['c0'])+(np.array(q['c1'])-np.array(q['c0']))*t,(s*.8,-.7,.2+t),Zu,.10,.032) for t in(.3,.55,.8)]
h.tube(ROOT,path([P[-1]['a0'],(0,1.10,.93),P[1]['a0']],14),.032,8,(.2,.9)); h.tube(ROOT,path([P[-1]['c0'],(0,-1.06,.94),P[1]['c0']],12),.032,8,(.2,.9))
CP_=np.array([0,-.10,0]); RX,RY=.99,1.20; nt=72
def cap_(r,th): w=1+.022*np.sin(th*7+1)+.016*np.sin(th*13); z=1.80-.215*np.clip(r,0,1)**2.6-.03*np.clip(r-.9,0,1)*5; return np.stack(np.broadcast_arrays(RX*r*w*np.cos(th),CP_[1]+RY*r*w*np.sin(th),z+.006*np.sin(th*9)*r**3),-1)
rr=np.r_[0,.12,.25,.4,.55,.68,.8,.89,.95,1.][:,None]; th=np.linspace(0,2*pi,nt+1)[None]; Pt=cap_(rr,th); h.grid(CAPM,Pt+Zu*(.004*sn(Pt[...,0],Pt[...,1],Pt[...,2],9.,4))[...,None],None,np.clip(.15+.85*rr**2+.25*sn(Pt[...,0],Pt[...,1],0*Pt[...,2],3.,8),0,1),0.,wrap=True,out=(0,0,-5))
edge=cap_(np.array([[1.]]),th)[0]; roll=np.stack([edge,edge*[1.008,1.006,1]-Zu*.014,edge*[1.002,1.002,1]-Zu*.030,edge*[.985,.985,1]-Zu*.036],0); h.grid(CRM,roll,None,.3,0.,wrap=True,out=(0,0,1.70)); un=np.r_[1.,.9,.7,.45,.2,0][:,None]; h.grid(GILL,cap_(un,th)*[.985,.985,1]-Zu*(.036+.028*un)[...,None],None,.2,0.,wrap=True,out=(0,0,9))
rg2=np.random.default_rng(5)
for k in range(110): # scales, where the skin of it tore as it opened
    r=.18+.74*math.sqrt((k+.5)/110); a=k*2.39996; p=cap_(np.array([[r]]),np.array([[a]]))[0,0]; z_=rg2.uniform(.018,.042)*(1.25-.6*r); h.spin(CRM if k%5 else DFUR,[(z_,-.004),(z_*.9,.006),(z_*.45,.013),(0,.015)],7,[.7,.4,.2,.0],0.,lambda t_,t,k=k:1+.25*np.sin(t_*3+k),p,0,2*pi,(p[0]*.35,(p[1]+.1)*.30,1))
for k in range(84): # the gills: the whole ceiling, alight
    a=2*pi*k/84; r0=.20 if k%3==0 else .42 if k%3==1 else .60; r=np.linspace(r0,.965,8)[None]; dz=np.array([[.0],[1.]]); d_=.058*np.sin(np.clip((r-r0)/(.965-r0)*.92+.06,0,1)*pi)**.55; e=cap_(r,np.full((1,8),a))[0]*[.985,.985,1]; h.grid(GILL,np.stack([e-Zu*(.036+.028*r[0])[:,None],e-Zu*(.036+.028*r[0]+d_[0])[:,None]],0),None,np.array([[.15],[1.]]),0.)
# ---- dew on the frame: the panes
G1,_=N('GLASS_dome'); HG=(-.957,.872,.70)
def pane(g,a,b,c,d,o,flip=False,O0=(0,0,0)): A,B,C_,D=[V(p)-V(O0) for p in(a,b,c,d)]; O=V(o); g.grid(lambda u,v:tuple((A*(1-u)+B*u)*(1-v)+(D*(1-u)+C_*u)*v+O*(16*u*(1-u)*v*(1-v))),12,8,'GLASS_clear',flip=flip)
for s in(-1,1):
    q=P[s]; pane(G1,(0,1.085,.94),q['a0'],q['a1'],(0,.72,1.63),(s*.02,.05,.02),s<0)
    if s>0: pane(G1,q['a0'],q['b0'],q['b1'],q['a1'],(s*.05,0,0),s>0)
    pane(G1,q['b0'],q['c0'],q['c1'],q['b1'],(s*.05,0,0),s>0)
pane(G1,P[-1]['c0'],P[1]['c0'],P[1]['c1'],P[-1]['c1'],(0,-.05,0),True); G2,_=N('GLASS_door',HG); pane(G2,(-.868,.93,.945),(-.918,-.185,.955),(-.786,-.170,1.585),(-.752,.612,1.585),(-.05,0,0),False,HG)
for s in(-1,1): h.leaf(LEAF,(s*.42,1.125,.94),(-s*1,-.18,.10),(0,.6,1),.52,.024,.10,.2,(10,2),lambda v:1-.7*v,g=(.1,.8),f=0.); h.ball(TWIG,(s*.42,1.12,.935),.022,8,6) # two blades of grass for wipers
# ---- the pilot's door
D,dg=N('A_door',HG)
with D.at(-HG[0],-HG[1],-HG[2]), dg.at(-HG[0],-HG[1],-HG[2]):
    UP.skin(dg,FUR,YA+.012,YB-.012,.752*pi,AD,16,12,.003,coat,lump); hairs(dg,UP,900,YA+.02,YB-.02,.765*pi,pi+.30,(.035,.065)); D.box((-.885,.31,.79),(.05,1.05,.30),'wood#8a6238',.02,2); D.box((-.92,.31,.475),(.07,1.06,.03),'wood#6a4626',.006); D.box((-.915,YA+.02,.70),(.06,.03,.46),'wood#6a4626',.006); D.box((-.915,YB-.03,.70),(.06,.03,.44),'wood#6a4626',.006)
    D.box((-.855,.30,.72),(.05,.62,.10),'knit#c8a878',.02,2); wand(dg,[(-.83,.05,.80),(-.79,.12,.87),(-.79,.36,.87),(-.83,.43,.80)],.015,.013,TWIG,9,7,cap=2); wand(dg,[(-.985,.02,.80),(-1.03,-.05,.815),(-1.03,-.14,.80),(-.985,-.19,.79)],.018,.014,TWIG,9,7,cap=2); dg.ball(WD,(-.852,.62,.84),.020,10,7); wand(dg,[(-.848,.62,.84),(-.830,.60,.78),(-.838,.61,.73)],.009,.006,TWIG,6,6)
    A0,A1,B0,B1=[np.array(q,float) for q in((-.868,.93,.945),(-.752,.612,1.585),(-.918,-.185,.955),(-.786,-.170,1.585))]; wand(dg,[A0,(A0+A1)/2+np.array([.0,.012,.01]),A1],.020,.016,TWIG,8,7); dg.tube(TWIG,path([A1,(A1+B1)/2+np.array([0,0,.012]),B1],7),.015,7); wand(dg,[B0,(B0+B1)/2,B1],.019,.015,TWIG,8,7); dg.tube(ROOT,path([A0,(-.925,.40,.957),B0],9),.021,7)
for z in(.55,.80): wand(h,[(-.90,.90,z),(-.955,.895,z+.02),(-.975,.87,z)],.024,.018,TWIG,6,8,cap=2)
[H.box(c,d,'wood#7a5430',.008) for c,d in (((-.885,YA-.012,.70),(.09,.02,.50)),((-.885,YB+.012,.70),(.09,.02,.50)),((-.885,.31,.452),(.09,1.09,.02)))]
# ---- lampseeds on a bent twig along the brow
B,bg=N('LAMP_bar'); wand(h,[(-.66,.74,1.64),(-.56,.92,1.76),(-.2,.98,1.80),(.2,.98,1.80),(.56,.92,1.76),(.66,.74,1.64)],.020,.017,TWIG,24,8,kn=3,cap=2)
for i in range(4): c=np.array([-.45+i*.30,1.015,1.855]); d=unit(np.array([(-.45+i*.30)*.25,1,.02])); h.tube(TWIG,[c-d*.07-Zu*.06,c-d*.085],.009,6); h.spin('LIVE_petal_ff8a28_ffd070_ff7018_.5_b1',[(.012,-.095),(.05,-.085),(.076,-.04),(.080,.02),(.070,.055)],20,[0,.2,.5,.8,1.],0.,lambda th,t:1+.10*np.abs(np.cos(th*2.5))**2,c,0,2*pi,d); [h.leaf('LIVE_leaf_5a7038_c87a40_806020_.1',c-d*.09,(d*.75+frame_(d)[0]*math.cos(a)*.7+frame_(d)[1]*math.sin(a)*.7),-d,.075,.020,-.6,.2,(4,2),f=0.) for a in np.arange(5)*1.257]; bg.spin('EMIT_fff0d0_5',[(.070,.046),(.045,.058),(0,.064)],18,0.,0.,None,c,0,2*pi,d)
c=np.array([-.62,-.72,1.755]); h.ball('EMIT_ff9a22_1.4',c,.052,14,9,sq=(1,1,1.1)); [lf(h,c-Zu*.035,A2(a)+Zu*.25,Zu,.075,.024,LEAF,.8,(5,2)) for a in np.arange(5)*1.257]
# ---- the tail. It sways, and it is not for anything
W,wg=N('A_whip',(0,-2.34,.90)); C=path([(0,.05,-.06),(0,-.20,.08),(0,-.40,.40),(0,-.36,.80),(0,-.08,1.06),(0,.20,1.04),(0,.30,.88)],30); t_=np.linspace(0,1,30); rad=.055+.105*np.sin(np.clip(t_*.86+.10,0,1)*pi)**.8; wg.tube(FUR,C,rad,16,(.85,1),cap=2); T_=unit(np.gradient(C,axis=0))
for i in range(2,30):
    e,f=frame_(T_[i]); n=96; a=rg.uniform(0,2*pi,n); nn=e[None]*np.cos(a)[:,None]+f[None]*np.sin(a)[:,None]; tuft(wg,C[i]+nn*rad[i]*.93+T_[i]*rg.uniform(-.03,.03,(n,1)),nn,(.10,.19),.0062,FUR,DFUR if i%2 else None,lambda p:np.full(len(p),.92),.55,tuple(T_[i]),.03)
# ---- foxgloves in the corners: they blow
for s,nm in((-1,'l'),(1,'r')):
    J,jg=N('A_jet_'+nm,(s*.98,-.875,.04))
    for y in(0,1.75):
        with jg.at(0,y,0):
            jg.spin(BELL,[(.020,.235),(.055,.22),(.080,.15),(.088,.06),(.098,-.06),(.112,-.17),(.150,-.265),(.168,-.285)],30,None,0.,lambda th,t:1+.09*np.sin(th*5+.6)*t**3,(0,0,0)); jg.spin(BELL,[(.012,.205),(.048,.19),(.072,.13),(.080,.05),(.090,-.06),(.104,-.17),(.142,-.262),(.168,-.285)],30,[.2,.3,.5,.7,.9,1,1,1],0.,lambda th,t:1+.09*np.sin(th*5+.6)*t**3,(0,0,0),inside=True)
            for k in range(22): a=1.57+math.sin(k*2.4)*.8+(pi if k%4==0 else 0); z=-.02-.24*k/22; r=.086+.05*max(0,(-z-.08)/.2)**1.6; jg.ball('PLAIN_4a1030_.4_0',(r*math.cos(a),r*math.sin(a),z),.0085,6,4,sq=(1,1,.6))
            [jg.leaf(LEAF,(0,0,.23),A2(a)*.55-Zu*.8,A2(a),.15,.036,.35,.2,(5,3),f=0.) for a in np.arange(5)*1.257]; jg.spin('EMIT_ff9040_.4',[(.05,.02),(.02,.05),(0,.055)],14,0.,0.,None,(0,0,0)); wand(jg,[(0,0,.22),(-s*.03,0,.30),(-s*.13,0,.27)],.024,.034,VINE,7,8)
    [empty(f'P_jet_{nm}{i}',(s*.98,y,-.28)) for i,y in((0,-.875),(1,.875))]
# ================================================================ wheels, and what carries them
def wheel(g,seed):
    r_=np.random.default_rng(seed); X=(1,0,0); lb=lambda th,t:1+.012*np.sin(th*9+seed)+.010*np.sin(th*17); g.spin(MOSS,[(.375,-.135),(.425,-.195),(.468,-.190),(.492,-.12),(.497,0),(.492,.12),(.468,.190),(.425,.195),(.375,.135)],48,[.1,.3,.5,.8,1,.8,.5,.3,.1],0.,lb,(0,0,0),0,2*pi,X); g.spin(TWIG,[(.385,.135),(.378,0),(.385,-.135)],36,.3,0.,None,(0,0,0),0,2*pi,X,inside=True)
    for k in range(17):
        for s in(-1,1): a=2*pi*(k+(.5 if s>0 else 0))/17; d=np.array([0,math.cos(a),math.sin(a)]); g.ball(MOSS,d*.488+np.array([s*.095,0,0]),.080,9,6,(.15,1),0.,(1.10,.62,.44),d) # cushions for a tread
    n=520; a=r_.uniform(0,2*pi,n); x=r_.uniform(-.19,.19,n); d=np.stack([0*a,np.cos(a),np.sin(a)],1); nn=unit(d+np.stack([x*2.4,0*a,0*a],1)); R=.498-.9*np.clip(np.abs(x)-.10,0,1)**1.6; tuft(g,d*R[:,None]+np.stack([x,0*a,0*a],1),nn,(.018,.042),.0032,MOSS,None,lambda p:np.full(len(p),.95),1.4,(1,.3,.2))
    for s in(-1,1): # the rim: three wands wound round each other
        for q in range(3): th=np.linspace(0,2*pi,49); w=th*8+q*2.094; g.tube(TWIG,np.stack([s*.150+.017*np.cos(w),(.376+.017*np.sin(w))*np.cos(th),(.376+.017*np.sin(w))*np.sin(th)],1),.0145,5,(.1*q,.9))
        for k in range(7):
            a=2*pi*(k+.25*s)/7; b=a+.42; g.tube(TWIG,path([(s*.09,.10*math.cos(a),.10*math.sin(a)),(s*.150,.23*math.cos(a+.16),.23*math.sin(a+.16)),(s*.145,.37*math.cos(b),.37*math.sin(b))],8),lambda t,th:lerp(.026,.017,t)*(1+.12*np.sin(th*3+t*8)),7,(0,.9))
            if k%2==0: q=np.array([s*.165,.25*math.cos(a+.18),.25*math.sin(a+.18)]); g.leaf(LEAF,q,(s*.35,-math.sin(a),math.cos(a)),(s,0,0),.085,.024,.5,.2,(5,2),f=0.)
        rings(g,(s*.178,0,0),(s,0,0),.112,8,seed=seed+s,k=24); g.spin(BARK,[(.045,.0),(.052,.022),(.040,.040),(.012,.052),(0,.053)],14,[.2,.6,.8,.5,.3],0.,lambda th,t:1+.05*np.sin(th*9+t*12),(s*.178,0,0),0,2*pi,(s,0,0))
    g.spin(BARK,[(.120,-.17),(.128,-.08),(.122,0),(.128,.08),(.120,.17)],24,[.2,.6,.4,.7,.2],0.,lambda th,t:1+.05*np.sin(th*8)+.03*np.sin(th*19),(0,0,0),0,2*pi,X)
for s,nm in((-1,'l'),(1,'r')):
    for i,y in enumerate((1.75,0,-1.75)):
        w,g=N(f'A_wheel_{nm}{i}',(s*1.32,y,-.42)); g.first=(i==0 and s<0); wheel(g,3) if g.first else None; d=-1 if i==0 else 1
        a,g=N(f'A_link_{nm}{i}',(s*.93,y+d*.62,-.24)); g.ball(TWIG,(0,0,0),.082,14,9,(.1,.8),0.,(1,1,1.1),(1,0,0)); wand(g,[(0,0,0),(s*.02,-d*.34,-.02),(s*.12,-d*.58,-.17),(s*.26,-d*.62,-.18)],.060,.046,TWIG,16,11,kn=3); wand(g,[(0,-d*.05,.05),(s*.02,-d*.34,.035),(s*.06,-d*.52,-.07)],.017,.012,VINE,9,6)
        hh=np.linspace(0,2*pi*6,90); ax=unit(np.array([0,-d*.29,.955])); e,f=frame_(ax); g.tube(VINE,np.array([0,-d*.215,.045])+ax[None]*(hh/hh[-1]*.30)[:,None]+(e[None]*np.cos(hh)[:,None]+f[None]*np.sin(hh)[:,None])*.056,.0125,6,(.2,1)); g.tube(ROOT,[np.array([0,-d*.20,.0]),np.array([0,-d*.20,.0])+ax*.36],.024,8,(.2,.9)); g.ball(BARK,np.array([0,-d*.20,.0])+ax*.365,.052,12,7,(.2,.8),0.,(1,1,.5),ax)
# ---- the arm: two sticks, sinews, and a stag beetle's opinion of a hand
A1,g=N('A_arm1',(.88,2.02,.44)); wand(h,[(.62,1.90,.36),(.78,1.98,.38),(.88,2.02,.44)],.062,.052,TWIG,7,9); g.ball(TWIG,(0,0,0),.080,14,9,(.1,.8),0.,(1,1,1),(1,0,0)); wand(g,[(0,0,0),(.01,.30,.10),(0,.62,.16)],.052,.040,TWIG,12,10,kn=3); wand(g,[(.05,.05,.02),(.062,.32,.02),(.045,.56,.12)],.013,.011,VINE,9,6); wand(g,[(-.05,.05,.0),(-.055,.30,.15),(-.04,.56,.18)],.011,.010,VINE,9,6); g.ball(TWIG,(0,.62,.16),.064,14,9,(.1,.8),0.,(1,1,1),(1,0,0)); g.ball(MOSS,(0,.05,.075),.05,12,6,(.3,1),0.,(1.2,1.3,.4)); cord(g,(0,.18,.055),(0,1,.3),.050,5)
A2_,g=N('A_arm2',(.88,2.64,.60)); wand(g,[(0,0,0),(0,.26,-.055),(0,.55,-.17)],.042,.033,TWIG,12,10,kn=2); wand(g,[(-.045,.03,.02),(-.05,.24,-.02),(-.03,.46,-.13)],.011,.009,VINE,8,6); g.spin('PLAIN_1a120c_.18_.2',[(.030,-.03),(.055,.0),(.058,.05),(.040,.085),(0,.095)],16,0.,0.,None,(0,.50,-.155),0,2*pi,(0,1,-.3)); cord(g,(0,.42,-.115),(0,1,-.35),.038,4); [g.tube('PLAIN_1a120c_.18_.2',path([(s*.02,.58,-.16),(s*.09,.66,-.10),(s*.17,.66,-.06)],7),np.linspace(.006,.002,7),5) for s in(-1,1)]
for s,nm in((-1,'a'),(1,'b')): c_,g=N('A_claw_'+nm,(.88+s*.03,3.24,.42)); g.tube('PLAIN_2a1a10_.16_.2',path([(0,0,0),(s*.070,.05,0),(s*.085,.14,0),(s*.045,.215,0),(s*.008,.245,0)],14),lambda t,th:lerp(.021,.006,t**1.6)*(1+.15*np.cos(th*2)),9,cap=1); [g.tube('PLAIN_2a1a10_.16_.2',[(s*(.078-.030*q),.13+.045*q,0),(s*(.050-.030*q),.145+.045*q,0)],[.008,.001],6) for q in(0,1)]
# ---- the tools, in an acorn cup on the crown of the cap
h.spin(BARK,[(.20,-.035),(.19,.02),(.155,.045),(.12,.04)],26,[.2,.6,.8,.4],0.,lambda th,t:1+.03*np.sin(th*13+t*9),(0,-.38,1.775),0,2*pi); TU,g=N('A_turret',(0,-.38,1.80)); g.spin(BARK,[(0,-.02),(.10,-.015),(.155,.02),(.172,.075),(.160,.085),(.13,.055),(0,.05)],26,[.2,.4,.6,.9,.6,.3,.2],0.,lambda th,t:1+.035*np.sin(th*12+t*22),(0,0,.0)); [wand(g,[(s*.10,0,.05),(s*.13,0,.13),(s*.125,0,.20)],.024,.019,TWIG,6,8) for s in(-1,1)]; [rings(g,(s*.148,0,.15),(s,0,0),.026,3,seed=s+4,k=12) for s in(-1,1)]
from heads import heads; heads(lambda n,origin:Part(n,None,origin),(0,-.38,1.95),BK='wood#5a3a22',WH='wood#e0c89a',RD='leather#8a3a24',YE='bark#a87a48')
# ================================================================ what the workshop grows on: each set includes the ones before it
def bull(f): wand(f,[(-.60,2.78,-.06),(-.68,2.72,.40),(-.46,2.56,.78),(0,2.50,.84),(.46,2.56,.78),(.68,2.72,.40),(.60,2.78,-.06)],.044,.040,WD,34,10,(0,.9),6,2); [wand(f,[(s*.22,2.82,.0),(s*.24,2.80,.40),(s*.20,2.56,.79)],.026,.020,WD,12,8,kn=2,cap=2) for s in(-1,1)]; [cord(f,(s*.62,2.77,.06),(0,0,1),.052,7) for s in(-1,1)]; [cord(f,(s*.205,2.56,.79),(1,0,.2),.036,5) for s in(-1,1)]
def cage(f):
    for s in(-1,1):
        q=path([(s*1.0,1.14,.60),(s*.99,1.08,1.00),(s*1.02,.72,1.62),(s*1.04,-.10,1.72),(s*1.00,-.92,1.64),(s*1.00,-1.18,.98),(s*.98,-1.22,.60)],44); T=unit(np.gradient(q,axis=0)); L_=np.linspace(0,1,44)
        for k in range(3): w=L_*52+k*2.094; e=np.array([1.,0,0]); f2=np.cross(T,e); f.tube(WD if k else TWIG,q+(e[None]*np.cos(w)[:,None]+f2*np.sin(w)[:,None])*.019,.0175,6,(.1,.9))
    for y,z in((.80,1.66),(-1.0,1.66)): wand(f,[(-1.0,y,z),(-.5,y*1.02,z+.18),(0,y,z+.225),(.5,y*1.02,z+.18),(1.0,y,z)],.030,.030,WD,22,8,(0,.9),3,2); [cord(f,(s*1.0,y,z),(0,1,0),.045,5) for s in(-1,1)]
def plates(f): # wing cases
    for s in(-1,1):
        for y,l,w in((.32,1.00,.27),(-.66,.66,.34)):
            v=np.linspace(0,1,13)[:,None]; u=np.linspace(-1,1,9)[None]; wd=w*.5*np.sin(np.clip(v*.90+.08,0,1)*pi)**.45; X=s*(1.012+.055*(1-u*u)*np.sin(np.clip(v*.96+.02,0,1)*pi)**.5+.0035*np.sin(u*20)); f.grid('PLAIN_1f6a4a_.20_.75',np.stack([X*np.ones_like(v),y+l*.5-l*v+0*u,.60+.045*(y<0)+wd*u],-1),None,0.,0.,out=(0,y,.6)); f.tube('PLAIN_c89a3a_.25_.8',np.stack([np.full(13,s*1.016),y+l*.5-l*v[:,0],.60+.045*(y<0)+wd[:,0]],1),.009,6); f.tube('PLAIN_c89a3a_.25_.8',np.stack([np.full(13,s*1.016),y+l*.5-l*v[:,0],.60+.045*(y<0)-wd[:,0]],1),.009,6)
def belly(f): # the scales of a cone, and thorns
    for i in range(13):
        for j in range(6): x=(j-2.5+(.5 if i%2 else 0))*.225; y=1.95-.325*i; f.leaf('LIVE_bark_7a4a2a_c89058_402010_0',(x,y+.12,-.395-.05*abs(x)*0+.03*abs(y)/2),(0,-1,-.10),(0,0,1),.40,.125,.22,.10,(5,4),lambda v:min(1.,.55+.8*v)*(1-.55*max(0,v-.6)/.4),g=(0,1),f=0.)
        if i%2==0: [f.tube(THORN,[(s*.60,1.95-.325*i,-.40),(s*.70,1.93-.325*i,-.47)],[.022,.002],7) for s in(-1,1)]
for i,fs in enumerate(((bull,),(bull,cage),(bull,cage,plates),(bull,cage,plates,belly))): _,g=N(f'U_frame{i+2}'); [f(g) for f in fs]
# ================================================================ inside
I,ig=N('CABIN'); ig.grid(MOSS,np.stack(np.broadcast_arrays(np.linspace(-.905,.905,15)[None],np.linspace(-1.0,1.0,17)[:,None],.640+.010*np.sin(np.linspace(-1,1,15)[None]*9)*np.cos(np.linspace(-1,1,17)[:,None]*11)),-1),None,.5,0.,out=(0,0,-5)); n=1100; p=np.stack([rg.uniform(-.8,.8,n),rg.uniform(-.95,.75,n),np.full(n,.645)],1); tuft(ig,p,np.tile(Zu,(n,1)),(.02,.045),.0032,MOSS,None,lambda q:rg.uniform(.5,1,len(q)),1.5,(.2,-1,0))
wo='wood#b88a56'; I.box((0,-.98,.80),(1.7,.04,.34),wo,.012,2); I.box((.885,0,.79),(.05,1.96,.31),wo,.02,2); I.box((-.885,-.615,.79),(.05,.73,.31),wo,.02,2); I.box((-.885,.93,.79),(.05,.10,.31),wo,.01); I.box((.855,.30,.72),(.05,.62,.10),'knit#c8a878',.02,2); wand(ig,[(.83,.05,.80),(.79,.12,.87),(.79,.36,.87),(.83,.43,.80)],.015,.013,TWIG,9,7,cap=2)
for x in(-.40,.40): # half a nutshell each, lined
    for (m,r0,ins,gg) in((WD,1.0,False,(0,.5)),(MOSS if x<0 else CRM,.90,True,(.5,1.))):
        v=np.linspace(0,1,13)[:,None]; a=np.linspace(-pi*.5,pi*.5,15)[None]; Y=.27*r0*(1-1.9*v**.8)+0*a; Zs=.70+.05*(1-r0)*4+np.where(v<.42,.02+.0*v,(v-.42)/.58*.74); C_=np.stack(np.broadcast_arrays(x+.27*r0*np.sin(a)*(1-.20*np.clip(v-.55,0,1)*2),.27-.60*np.clip(v/.42,0,1)-.13*np.clip((v-.42)/.58,0,1)+.10*(1-np.cos(a))*np.clip((v-.25)/.4,0,1)+(.028 if ins else 0),.695+.03*(1-r0)*5+.74*np.clip((v-.42)/.58,0,1)**1.05+.115*(1-np.cos(a))*np.clip(1-(v-.42)*1.2,0,1)),-1); ig.grid(m,C_,None,lerp(gg[0],gg[1],v),0.,out=(x,-.75 if not ins else .9,.45 if not ins else 1.6))
    ig.tube(TWIG,path([(x-.27,.24,.80),(x-.275,-.05,.82),(x-.27,-.24,.98),(x-.215,-.42,1.44),(x,-.46,1.50),(x+.215,-.42,1.44),(x+.27,-.24,.98),(x+.275,-.05,.82),(x+.27,.24,.80)],34),.016,7,(.2,.9)); [ig.tube('linen#b89868',path([(x+s*.10,-.40,1.40),(x+s*.12,-.26,1.16),(x+s*.17,-.06,.84)],8),lambda t,th:.006+.016*np.abs(np.cos(th)),8) for s in(-1,1)]
I.box((.42,-.02,.80),(.40,.42,.045),'knit#7a9a8a',.02,2,rot=(0,0,.08)); I.box((.42,.21,.755),(.38,.045,.12),'knit#7a9a8a',.015,2,rot=(.3,0,.08)); [I.box((.42-.14+.07*k,.235,.70),(.03,.02,.05),'knit#c8785a',.004,1,rot=(.3,0,.08)) for k in range(5)] # hers: nobody has sat there since
slab=np.array([(-.84,.72),(-.6,.705),(-.42,.735),(-.2,.71),(.0,.725),(.22,.70),(.45,.73),(.65,.715),(.84,.725),(.84,1.03),(-.84,1.03)]); I.poly([tuple(q) for q in slab],'wood#a87848',.045) if False else None
I.box((0,.89,.79),(1.66,.28,.22),'wood#c89a62',.05,3)
yy=lambda x:.700+.018*math.sin(x*7)+.010*math.sin(x*17); Xs=np.linspace(-.84,.84,43)[None]; V4=np.r_[0,.12,.35,.7,1.][:,None]; F0=np.vectorize(yy)(Xs); ig.grid(WD,np.stack(np.broadcast_arrays(Xs,F0+(1.06-F0)*V4,.968+.004*np.sin(Xs*13+V4*4)-.012*(V4<.05)),-1),None,.35+.6*np.sin(Xs*4+V4*9+np.sin(Xs*9))**2,0.,out=(0,.9,0)); ig.grid(BARK,np.stack([np.stack([Xs[0],F0[0],np.full(43,.956)],1),np.stack([Xs[0],F0[0]-.012,np.full(43,.935)],1),np.stack([Xs[0],F0[0]+.01,np.full(43,.910)],1)],0),None,.5,0.,out=(0,1.5,.93)) # a plank with its edge still on
with I.at(0,.80,.90), ig.at(0,.80,.90):
    I.box((0,-.02,-.02),(1.60,.09,.15),'wood#d0a870',.03,3,rot=(-.35,0,0))
    for x,w,h_,n_ in((.08,.30,.17,'SCR_c_sonar'),(-.40,.24,.15,'SCR_c_dive'),(.44,.24,.15,'SCR_c_body')): I.grid(lambda u,v,x=x,w=w,h_=h_:(x+(u-.5)*w,-.094+.342*(v-.5)*h_,-.016+.940*(v-.5)*h_),1,1,n_,uvfn=lambda u,v:(u,v)); q=[np.array([x+w*.525*sg(math.cos(a),.30),-.098+.342*h_*.54*sg(math.sin(a),.30),-.016+.94*h_*.54*sg(math.sin(a),.30)]) for a in np.linspace(0,2*pi,33)]; ig.tube(AMB,q,.011,7,(.2,1))
    for x in(-.64,-.17,.66): c=np.array([x,-.075,-.018]); d=unit(np.array([0,-1.,.36])); rings(ig,c,d,.046,5,seed=x*9,k=22); e,f=frame_(d); [ig.tube('PLAIN_2a1810_.8_0',[c+d*.006+(e*math.cos(a)+f*math.sin(a))*.032,c+d*.006+(e*math.cos(a)+f*math.sin(a))*.042],.0022,4) for a in np.linspace(-2.2,2.2,9)]; ig.tube(THORN,[c+d*.010,c+d*.010+unit(e*.7+f*(.6 if x>0 else -.5))*.036],[.0038,.0008],5)
    for i in range(13): c=np.array([-.62+i*.10,-.040,-.128]); d=unit(np.array([0,-1.,.36])); ig.ball(('EMIT_ffb040_1.4' if i%5==1 else 'EMIT_60ff90_1' if i%6==0 else 'PLAIN_a02a2a_.15_0' if i%2 else 'PLAIN_3a4a8a_.18_0'),c+d*.010,.0125,9,6); ig.spin(VINE,[(.006,.0),(.014,.002),(.017,.008)],10,0.6,0.,lambda th,t:1+.3*np.cos(th*5)*t,c,0,2*pi,d) # berries for switches
S0,g=N('A_wheelhand',(-.40,.56,.98),(-1.05,0,0)); th=np.linspace(0,2*pi,61); [g.tube(WD if q else TWIG,np.stack([(.175+.0085*np.cos(th*11+q*pi))*np.cos(th),(.175+.0085*np.cos(th*11+q*pi))*np.sin(th),.0085*np.sin(th*11+q*pi)],1),.0115,7,(.2,.9)) for q in(0,1)]; [wand(g,[(0,0,-.035),(.09*math.cos(a+.1),.09*math.sin(a+.1),-.022),(.17*math.cos(a),.17*math.sin(a),0)],.014,.010,TWIG,7,7) for a in(-pi/2,pi/6,5*pi/6)]; g.ball(WD,(0,0,-.01),.038,14,9,(.2,.6),0.,(1,1,1.1)); g.spin(BARK,[(.040,-.03),(.044,-.01),(.041,.008)],14,.6,0.,None,(0,0,-.018)); [cord(g,(.175*math.cos(a),.175*math.sin(a),0),(-math.sin(a),math.cos(a),0),.020,4,SILK,.005) for a in(-pi/2,pi/6,5*pi/6)]
wand(ig,[(-.40,.555,.965),(-.40,.66,.915),(-.40,.80,.84)],.028,.034,TWIG,7,10,kn=1)
with I.at(-.335,.585,.965,rx=.25,rz=-.35): I.box((0,0,-.04),(.10,.006,.20),'PLAIN_ead9b4_.75_0',.002); I.poly([(-.05,-.14),(.05,-.14),(0,-.20)],'PLAIN_ead9b4_.75_0',.006,axis='y'); LT,_=N('A_label',(-.335,.585,.965),(.25,0,-.35)); LT.grid(lambda u,v:(-.044+.088*u,-.0040,.012+.026*v),2,1,'DECAL_DORMOUSE~',uvfn=lambda u,v:(u,v)); LT.grid(lambda u,v:(-.034+.068*u,-.0040,-.026+.020*v),2,1,'DECAL_DAY 373~',uvfn=lambda u,v:(u,v)); [LT.box((0,-.0035,-.045-.014*k),(.07-.02*(k%2),.001,.003),'PLAIN_3a2a1a_.8_0',0,1) for k in range(3)] # the label
wand(ig,[(.02,.40,.66),(.03,.38,.76),(.02,.355,.845)],.014,.010,TWIG,7,7); ig.ball(WD,(.02,.355,.868),.026,14,9,(.1,.6),0.,(1,1,1.15)); I.box((0,.10,.68),(.18,.70,.10),wo,.03,2); [ig.ball(MOSS,(x,.66,.715),.052,12,6,(.3,1),0.,(1,.5,1.3),(0,-.8,.6)) for x in(-.50,-.34)]
c=np.array([.06,.10,.745]); ig.spin(BARK,[(.0,.0),(.030,.004),(.044,.030),(.047,.055),(.043,.058)],18,[.2,.4,.7,.9,.6],0.,lambda th,t:1+.03*np.sin(th*12+t*20),c); ig.spin('PLAIN_7a3a10_.08_0',[(.043,.045),(0,.046)],16,0.,0.,None,c); I.box((.60,.80,.985),(.20,.14,.012),'newsprint#e8dcc0',.004,1,rot=(0,0,.2)) # tea; the map
ig.leaf('LIVE_petal_ffe0f0_e08ab8_ff80b0_.1',(.36,.02,.835),(1,.4,.05),Zu,.10,.030,.2,.2,(6,4),f=0.); [ig.leaf('LIVE_petal_ffe0f0_e08ab8_ff80b0_.1',(.42,.0,.832),A2(a),Zu,.055,.020,.25,.2,(5,3),f=0.) for a in np.arange(6)*1.047]; ig.ball('PLAIN_ffc040_.6_0',(.42,.0,.838),.012,8,5) # pressed by nothing but time
I.box((0,.80,1.50),(.26,.03,.075),'wood#6a4626',.02,2); I.box((0,.782,1.50),(.23,.006,.055),'PLAIN_dfe6e8_.05_1',.002); wand(ig,[(0,.83,1.52),(0,.88,1.58),(0,.90,1.64)],.010,.010,TWIG,4,6)
C_,g=N('A_charm',(0,.755,1.45)); g.tube('LIVE_petal_c83a3a_e86a5a_ff5040_.03',[(0,0,0),(0,0,-.12)],.0028,4); th=np.linspace(0,2*pi,25); g.tube(BS,np.stack([.019*np.cos(th),0*th,-.138+.019*np.sin(th)],1),.0050,7); g.tube(BS,[(0,0,-.155),(0,0,-.235)],.0056,8); [C_.box((.012,0,-.214-.013*k),(.020,.006,.008),BS,.001) for k in range(2)] # the key is in it
for n_,q in(('P_eye',(-.38,.20,1.24)),('P_tool',(0,.25,1.95)),('P_bill',(0,2.7,.3)),('P_claw',(.88,3.38,.42)),('P_bub_l',(-.6,-2.4,-.2)),('P_bub_r',(.6,-2.4,-.2)),('P_winch',(0,2.86,-.10))): empty(n_,q)
# ================================================================ together
for g,p in KIDS:
    ob=p.build(34) if len(p.bm.faces) else None
    if ob is None: ob=bpy.data.objects.new(p.name,None); ob.location=p.origin; ob.rotation_euler=p.rot if hasattr(p,'rot') else (0,0,0); bpy.context.scene.collection.objects.link(ob)
    if g.P: g.parent=ob; o_=g.build(); WH=o_ if getattr(g,'first',False) else globals().get('WH')
    elif p.name.startswith('A_wheel_'): o_=bpy.data.objects.new(g.name,WH.data); o_.parent=ob; bpy.context.scene.collection.objects.link(o_); o_.rotation_euler=(1.1*len(p.name)+ord(p.name[-1]),0,0)
for p in Q_:
    if isinstance(p,Part) and p.name.startswith('T_') and len(p.bm.faces): p.build(34)
bpy.data.objects.remove(ALL['car'][0]); bpy.context.view_layer.update(); tr=lambda o:sum(len(q.vertices)-2 for q in o.data.polygons)
print('parts',len(bpy.data.objects),'tris',sum(tr(o) for o in bpy.data.objects if o.type=='MESH'),{o.name:tr(o) for o in bpy.data.objects if o.type=='MESH' and tr(o)>4000})
if arg('look'):
    for o in bpy.data.objects:
        if o.name.startswith('T_') and o.name!='T_flash' or 'U_' in o.name: o.hide_render=True
        if o.name.startswith('A_wheel_'): o.location.z-=.2
    k=dict(res=(960,640),samples=24); render(S+'d1.jpg',(4.4,5.4,2.1),(0,.1,.35),42,**k); render(S+'d2.jpg',(-5.0,-5.2,2.6),(0,-.3,.5),42,**k); render(S+'d3.jpg',(-.38,-.10,1.27),(-.15,3,.75),16,**k); render(S+'d4.jpg',(1.3,4.9,1.0),(0,1.9,.45),50,**k)
    sys.exit()
bake_ao([o for o in bpy.data.objects if o.type=='MESH' and (not o.name.startswith('g_A_wheel_') or o.name=='g_A_wheel_l0') and not o.name.startswith(('GLASS','DECAL','T_','U_','g_U_'))],24,1.0); grow.export2('dormouse')
