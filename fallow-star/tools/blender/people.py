"""People and spacesuit. Lofted anatomy with clothing folds; weights travel in the second colour layer (bone0,bone1,mix).
Usage: people.py <id>|suit [shot]. Characters face +Y, rest pose arms hanging slightly out."""
from kit import *
import math
B=dict(hips=0,spine=1,chest=2,neck=3,head=4,uaL=5,faL=6,haL=7,uaR=8,faR=9,haR=10,thL=11,shL=12,ftL=13,thR=14,shR=15,ftR=16)
J=dict(hips=(0,0,.95),spine=(0,-.01,1.08),chest=(0,-.02,1.27),neck=(0,-.02,1.475),head=(0,-.005,1.555),ua=(.178,-.02,1.415),fa=(.232,-.035,1.145),ha=(.262,.005,.895),th=(.09,0,.92),sh=(.10,.012,.50),ft=(.105,-.015,.09))
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
OBJ=[]
def add(p,wf):
    o=p.build(60); me=o.data; ca=me.color_attributes.new('Col','BYTE_COLOR','CORNER'); wa=me.color_attributes.new('W','FLOAT_COLOR','CORNER')
    W=[wf(v.co) for v in me.vertices]; c=np.empty(len(me.loops)*4,np.float32)
    for l in me.loops:
        a,b,m=W[l.vertex_index]; i=l.index*4; c[i]=a/255; c[i+1]=b/255; c[i+2]=round(m*255)/255; c[i+3]=1
    wa.data.foreach_set('color',c); me.color_attributes.active_color_index=0; OBJ.append(o); return o
def w_torso(co):
    z=co.z
    if z<1.02: return(0,1,ss(.94,1.06,z)*.5) if z>.9 else w_leg(co) if z<.86 else (0,0,0)
    if z<1.17: return(0,1,.5+.5*ss(1.02,1.10,z)) if z<1.10 else (1,2,ss(1.10,1.25,z))
    if z<1.40: return(1,2,ss(1.10,1.25,z))
    return(2,3,ss(1.43,1.51,z))
def w_head(co): return(3,4,ss(1.49,1.56,co.z))
def w_arm(co):
    s=0 if co.x<0 else 3; ua,fa,ha=5+s,6+s,7+s; z=co.z
    if z>1.30: return(2,ua,ss(.105,.185,abs(co.x)) if z>1.33 else 1)
    if z>1.02: return(ua,fa,1-ss(1.10,1.19,z))
    return(fa,ha,1-ss(.875,.915,z))
def w_leg(co):
    s=0 if co.x<0 else 3; th,sh,ft=11+s,12+s,13+s; z=co.z
    if z>.62: return(0,th,1-ss(.84,.98,z))
    if z>.25: return(th,sh,1-ss(.44,.56,z))
    return(sh,ft,1-ss(.07,.13,z))
def fold(a,z,amp,seed=0,k=1.): return amp*(math.sin(a*3+z*34*k+seed)*.5+math.sin(a*2-z*57*k+seed*2.3)*.35+math.sin(a*5+z*21*k+seed*1.7)*.3)
def loft(p,rings,m,n=28,flip=False,fd=0,seed=0,sub=3,cap=False,uvt=None,fm=None):
    """rings: (x,y,z,rx,ry,exp) along a limb; smooth interpolation, cloth folds"""
    from scipy.interpolate import PchipInterpolator
    T=np.array(rings,float); t=np.arange(len(T)); fs=PchipInterpolator(t,T); N=(len(T)-1)*sub
    def f(u,v):
        q=fs(v*(len(T)-1)); a=u*2*pi; c,s=math.cos(a),math.sin(a); e=q[5]; d=fold(a,q[2],fd,seed)*min(1,min(v,1-v)*8+.15); return(q[0]+(q[3]+d)*math.copysign(abs(c)**e,c),q[1]+(q[4]+d)*math.copysign(abs(s)**e,s),q[2])
    return p.grid(f,n,N,m,closed_u=True,flip=not flip if rings[0][2]>rings[-1][2] else flip,mfn=fm)
# ---------- head ----------
def head(P,skin='d9a57e',lip='b06a58',eye='4a3322',hair='2a211c',hs='short',nose=1.,jaw=1.,brow=1.,beard=None,age=0.,glasses=False,cheek=1.,wide=1.):
    HC=V((0,.012,1.636)); g=lambda d,s:math.exp(-d*d/(2*s*s)); D=math.degrees
    def rad_(az,el): # az 0 = face forward (+Y), degrees
        a=abs(az); e=el; r=0.
        r+=.0055*brow*g(e-14,5)*g(a-16,13)-.0125*g(e-2,7)*g(a-21,8.5)+.004*g(e-2,5)*g(a-3,4)
        r+=nose*(.019*g(a,4.2)*(ss(12,-10,e)*ss(-19,-12.5,e))+.006*g(a,3.0)*ss(16,-2,e)*ss(-17,-10,e)+.0085*g(a-6,2.6)*g(e+12.5,3.0)); r-=.004*g(a-6,2.)*g(e+17,1.8)
        r+=.0065*g(a,12)*g(e+22.5,2.3)+.0065*g(a,10.5)*g(e+28.2,2.6)-.0055*g(a,13)*g(e+25.2,1.0)-.0045*g(a,14)*g(e+33.5,2.6)-.003*g(a,2.2)*g(e+18.5,2.2)
        r+=.010*jaw*g(a,13)*g(e+42,7)+.0062*cheek*g(a-40,13)*g(e+4,8)-.0060*cheek*g(a-43,13)*g(e+27,9)+.0055*jaw*g(a-62,14)*g(e+36,10); r-=age*(.0022*g(a-17,3)*g(e+17,7)+.0012*(math.sin(e*1.6)*.5+.5)*ss(14,24,e)*g(a,22)+.002*g(a-20,8)*g(e+7,2)); return r
    def surf(az,el,off=0.):
        a,e=rad(az),rad(el); low=ss(-5,-62,el); X=.0765*wide*(1-.24*low*jaw**-.5); Yf=.0965; Yb=.103; Z=.121 if el>0 else .118
        d=V((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e))); y=(Yf if d.y>0 else Yb); r=1/math.sqrt((d.x/X)**2+(d.y/y)**2+(d.z/Z)**2); r-=.014*ss(-25,-60,el)*(1 if d.y<0 else ss(75,110,abs(az))) ; r+=rad_(az,el)+off; return HC+d*r
    na,ne=104,84; AZ=[]; 
    for i in range(na+1): t=i/na*2-1; AZ.append(180*math.copysign(abs(t)**1.0,t)*(.42+.58*abs(t)**1.6) )
    EL=[]; 
    for j in range(ne+1): t=j/ne; EL.append(-74+t*162 if False else -74+162*(t+.055*math.sin(2*pi*t)))
    def lipm(az,el): 
        w=ss(26,9,abs(az)); return abs(az)<17 and (-25.2-5.6*w<el<-25.2+4.6*w*(1-.25*(abs(az)<2.5)))
    P.grid(lambda u,v:tuple(surf(AZ[round(u*na)],EL[round(v*ne)])),na,ne,None,flip=False,mfn=lambda u,v:f'skin#{lip}' if lipm(np.interp(u*na,range(na+1),AZ),np.interp(v*ne,range(ne+1),EL)) else f'skin#{skin}')
    for s in(-1,1): # eyes, lids, brows, ears
        c=surf(s*20.5,2.2)-V((0,.0068,0)); P.lathe([(.0121*math.sin(t),-.0121*math.cos(t)) for t in[k*pi/10 for k in range(11)]],'PLAIN_ece6de_.12_0',18,'y',c=tuple(c)); q=V((0,1,0)); P.lathe([(q_,math.sqrt(.01232**2-q_*q_)) for q_ in(.0060,.0045,.0028,.0012,0)],f'PLAIN_{eye}_.08_0',18,'y',c=tuple(c)); P.lathe([(q_,math.sqrt(.01246**2-q_*q_)) for q_ in(.0027,.0014,0)],'PLAIN_060505_.05_0',14,'y',c=tuple(c))
        for sg,a0,a1,rr in((1,.34,1.5,.0138),(-1,-1.3,-.42,.0133)): P.grid(lambda u,v:(c.x+rr*math.cos((u)*pi)*1.10*math.cos((a0+(a1-a0)*v)*.35),c.y+rr*math.sin(u*pi)*math.cos(a0+(a1-a0)*v),c.z+rr*math.sin(u*pi)**.6*math.sin(a0+(a1-a0)*v)),14,5,f'skin#{skin}',flip=sg<0)
        P.tube([tuple(c+V((s*x,.0125-abs(x)*.42,z))) for x,z in((-.0135,.0010),(-.007,.0062),(0,.0078),(.008,.0058),(.0140,.0005))],.0010,f'hair#{hair}',5,smoothn=3)
        for k in range(3): P.tube([tuple(surf(s*(8+q_*4.6),13.8+2.6*math.sin(q_/5*pi)-k*1.05,.0012)) for q_ in range(6)],.0019,f'hair#{hair}',5)
        e0=surf(s*88,-1); 
        P.grid(lambda u,v:(lambda a,r:(e0.x+s*(.004+.013*math.sin(v*pi)**.7*(.6+.4*math.sin(a))+.004*(1-v)),e0.y-.004+r*.017*math.cos(a)-s*0-.006*v,e0.z+.004+r*.031*math.sin(a)*(1-.12*math.cos(a))))(u*2*pi,1-v*.62),22,8,f'skin#{skin}',closed_u=True,flip=s<0)
    # neck
    loft(P,[(0,-.022,1.44,.072*wide,.066,1),(0,-.018,1.49,.063*wide,.064,1),(0,-.010,1.53,.059*wide,.064,1),(0,-.002,1.572,.058*wide,.068,1),(0,.004,1.605,.046*wide,.056,1),(0,.006,1.625,.01,.01,1)],f'skin#{skin}',26)
    # hair
    if hs!='bald':
        def line(az): a=abs(az); return {'short':np.interp(a,[0,28,50,68,80,96,120,180],[43,41,30,16,6,-12,-34,-42]),'buzz':np.interp(a,[0,28,50,68,80,96,120,180],[46,42,33,20,4,-10,-30,-38]),'long':np.interp(a,[0,20,45,60,75,95,120,180],[44,40,26,4,-20,-52,-66,-70]),'bun':np.interp(a,[0,20,45,65,80,96,120,180],[43,41,32,18,8,-14,-36,-44]),'curl':np.interp(a,[0,28,50,68,80,96,120,180],[40,38,28,10,-4,-30,-48,-54])}[hs]
        th=dict(short=.016,buzz=.006,long=.022,bun=.011,curl=.034)[hs]; r=random.Random(5)
        for lay in range(3 if hs!='buzz' else 1):
            def hf(u,v,lay=lay):
                az=-180+360*u; l=float(line(az))+lay*2.2; el=l+(89.5-l)*v; e=ss(0,.16,v)*(.6+.4*ss(0,.4,v)); l_=(math.sin(az*3.1+lay)*.9+math.sin(az*7.7)*.6)*(1-v); el+=l_; wob=math.sin(az*.9+lay*2+el*.12)*.0022+math.sin(az*2.3+lay*5)*.0012+(math.sin(az*.55+el*.5)*math.sin(el*.35+az*.2)*.008 if hs=='curl' else 0); return tuple(surf(az,el,(-.002+e*(th*(1-.24*lay)+wob))*(1 if hs!='long' else 1+.5*ss(10,-40,el))))
            P.grid(hf,96,18,f'hair#{hair}',uvfn=lambda u,v:(u*4.,v*.9))
        if hs=='long': loft(P,[(0,-.062,1.60,.088,.055,.9),(0,-.075,1.52,.094,.045,.9),(0,-.082,1.44,.088,.036,.9),(0,-.088,1.37,.060,.022,.9)],f'hair#{hair}',30,fd=.004,seed=3)
        if hs=='bun': P.lathe([(.034*math.sin(t),.030*math.cos(t)) for t in[k*pi/10 for k in range(11)]],f'hair#{hair}',18,'y',c=(0,-.112,1.70))
    if beard:
        P.grid(lambda u,v:tuple(surf(-78+156*u,(lambda b,t:b+(t-b)*v)(-60,np.interp(abs(-78+156*u),[0,8,16,30,60,78],[-31,-30,-19,-17,-8,4])),.0035*ss(0,.12,v)*ss(1,.86,v)*ss(0,.06,u)*ss(1,.94,u)-.0002)),48,14,f'hair#{beard}',uvfn=lambda u,v:(u*3,v)); 
        P.grid(lambda u,v:tuple(surf(-15+30*u,-18.6-1.2*abs(2*u-1)+2.6*(v-.5),.0032*math.sin(v*pi))),18,4,f'hair#{beard}',uvfn=lambda u,v:(u,v))
    if glasses:
        for s in(-1,1): c=surf(s*20,1.5)+V((s*.002,.010,0)); P.torus(tuple(c),.0205,.0014,'PLAIN_1d1a17_.3_0',24,6,'y'); P.tube([tuple(c+V((s*.020,0,.004))),(s*.083,.03,1.646),(s*.080,-.02,1.642)],.0013,'PLAIN_1d1a17_.3_0',6); P.cyl(tuple(c),.0195,.0008,'GLASS_x',20,'y')
        P.tube([tuple(surf(-9,3.4)+V((0,.007,0))),tuple(surf(0,5)+V((0,.007,0))),tuple(surf(9,3.4)+V((0,.007,0)))],.0013,'PLAIN_1d1a17_.3_0',6)
def hands(P,skin,s):
    w=V((s*.264,.006,.888)); 
    with P.at(*w,0,s*-.05,0): 
        loft(P,[(0,0,.035,.021,.027,.9),(0,0,-.005,.018,.031,.85),(0,.003,-.045,.016,.041,.8),(0,.004,-.082,.0135,.042,.8),(0,.004,-.094,.007,.036,.8)],f'skin#{skin}',18)
        for i,(y,l) in enumerate(((.034,.066),(.012,.075),(-.010,.070),(-.031,.056))): 
            c=[(0,y+.004,-.080),(-s*.004,y+.004,-.080-l*.42),(-s*.013,y+.003,-.080-l*.74),(-s*.026,y+.002,-.080-l*.97)]; P._sweep([(V(q),r) for q,r in zip(c,(.0098,.0090,.0080,.0062))],f'skin#{skin}',8,False,M.Identity(4))
        c=[(-s*.004,.028,-.020),(-s*.012,.050,-.046),(-s*.018,.058,-.072),(-s*.022,.060,-.092)]; P._sweep([(V(q),r) for q,r in zip(c,(.0135,.0112,.0096,.0072))],f'skin#{skin}',8,False,M.Identity(4))
def body(P,top,bot,boot,skin,sex='m',coat=None,over=False,acc='c08a3a',belly=0.,hat=None,plaid=False):
    """P: dict of parts by weight function"""
    T,A,L=P['torso'],P['arm'],P['leg']; f=sex=='f'; k=.93 if f else 1.; tm=('plaid#' if plaid else 'cloth#')+top; cl='cloth#'+bot; hip=.172 if f else .163; 
    loft(T,[(0,-.004,.845,.150,.108,.92),(0,-.006,.90,hip,.122+belly*.2,.9),(0,-.006,.97,hip-.004,.122+belly*.6,.9),(0,-.008,1.05,.150*k,.112+belly,.9),(0,-.010,1.14,.146*k,.110+belly*.9,.88),(0,-.014,1.24,.165*k,.120+belly*.3+(.006 if f else 0),.84),(0,-.016,1.31,.180*k,.124+(.012 if f else 0),.80),(0,-.022,1.38,.183*k,.112,.80),(0,-.026,1.425,.160*k,.092,.86),(0,-.026,1.455,.122*k,.080,.94),(0,-.023,1.485,.078,.068,1),(0,-.019,1.503,.064,.063,1)],tm,48,fd=.0035,seed=1,sub=4,fm=(lambda u,v:cl if v<(.13 if not over else 0) else (f'cloth#{acc}' if over and .69<v<.80 and (u<.2 or .3<u<.7 or u>.8) else tm)))
    T._sweep([(V(((.071)*math.cos(a),-.020+.070*math.sin(a),1.494+.012*math.sin(a+.0))),.0085) for a in[i*pi/12 for i in range(24)]],tm,8,True,M.Identity(4)); 
    if over or not plaid: T.tube([(0,.105+belly,1.0),(0,.112+belly,1.10),(0,.108+belly*.6,1.2),(0,.110,1.32),(0,.092,1.405),(0,.058,1.484)],.0032,'steel',6)
    T._sweep([(V(((hip-.001)*math.cos(a),-.006+(.126+belly*.55)*math.sin(a),.985)),.013) for a in[i*pi/18 for i in range(36)]],'PLAIN_2c2219_.6_0',6,True,M.Identity(4)); T.box((0,.123+belly*.5,.985),(.045,.012,.035),'steel',.004,2)
    for s in(-1,1): T.box((s*.085,.098,1.335),(.075,.012,.075),tm,.005,2,rot=(-.18,0,-s*.38)); T.box((s*.085,.106,1.368),(.077,.008,.016),tm,.003,2,rot=(-.18,0,-s*.38))
    for s in(-1,1):
        sh,el,wr=V(J['ua']),V(J['fa']),V(J['ha']); q=lambda a,b,t:(lambda c:(s*c.x,c.y,c.z))(a.lerp(b,t)); ar=.94 if f else 1.
        R_=[(s*.128,-.022,1.4585,.003,.004,1),(s*.143,-.022,1.452,.030,.036,1),(s*.160,-.022,1.436,.046*ar,.051*ar,1)]; R_+=[(*q(sh,el,0.02)[:2],1.408,.051*ar,.057*ar,1)]; R_+=[(*q(sh,el,.18),.052*ar,.060*ar,1),(*q(sh,el,.45),.050*ar,.055*ar,1),(*q(sh,el,.80),.044*ar,.048*ar,1),(*q(el,wr,.0),.043*ar,.047*ar,1),(*q(el,wr,.25),.044*ar,.046*ar,1),(*q(el,wr,.65),.037*ar,.038*ar,1),(*q(el,wr,.93),.031*ar,.034*ar,1),(*q(el,wr,1.0),.027,.030,1)]
        loft(A,R_,tm if not coat else f'cloth#{coat}',24,fd=.0034,seed=s+2,sub=4); A.torus(q(el,wr,.95),.031*ar,.0045,tm if not coat else f'cloth#{coat}',18,6); hands(A,skin,s)
        if over: A.box((s*.236,-.026,1.36),(.012,.07,.07),f'cloth#{acc}',.004,2)
        loft(L,[(s*.082,-.002,.965,.088,.112,.94),(s*.086,0,.89,.084,.098,.96),(s*.090,.003,.78,.080,.086,1),(s*.096,.008,.62,.066,.071,1),(s*.100,.014,.50,.057,.062,1),(s*.102,.0,.37,.058,.064,1),(s*.104,-.008,.22,.054,.058,1),(s*.105,-.012,.13,.056,.062,1),(s*.105,-.010,.085,.052,.060,1)],cl,26,fd=.0042,seed=s*2+7,sub=4)
        bt=f'PLAIN_{boot}_.55_0'; loft(L,[(s*.105,-.012,.20,.050,.056,1),(s*.105,-.008,.12,.047,.058,1),(s*.106,.012,.075,.047,.088,.86),(s*.107,.030,.045,.049,.122,.80),(s*.107,.034,.018,.050,.130,.78)],bt,24,sub=3); L.grid(lambda u,v:(s*.107+.054*math.copysign(abs(math.cos(u*2*pi))**.78,math.cos(u*2*pi)),.034+.137*math.copysign(abs(math.sin(u*2*pi))**.78,math.sin(u*2*pi)),.022*v),24,1,'rubber',closed_u=True); L.grid(lambda u,v:(s*.107+.054*v*math.cos(u*2*pi),.034+.137*v*math.sin(u*2*pi),0),24,1,'rubber',closed_u=True,flip=True); [L.tube([(s*.107-.026,.055+i*.018,.088-i*.006),(s*.107+.026,.055+i*.018,.088-i*.006)],.0026,'PLAIN_c9b57a_.8_0',5) for i in range(4)]
    if coat:
        ct=f'cloth#{coat}'; loft(T,[(0,-.008,.52,.205,.160,.9),(0,-.008,.70,.196,.152,.9),(0,-.008,.92,.187,.140,.9),(0,-.010,1.06,.176,.130+belly,.88),(0,-.016,1.24,.181,.134+belly*.4,.84),(0,-.018,1.33,.193,.135,.80),(0,-.024,1.40,.176,.108,.82),(0,-.026,1.445,.110,.082,.95),(0,-.022,1.485,.078,.074,1)],ct,56,fd=.004,seed=9,sub=4,fm=lambda u,v:None if (.215-.05*ss(.6,1,v)<u<.285+.05*ss(.6,1,v)) else ct)
        for s in(-1,1): T.box((s*.125,.112,.93),(.10,.02,.12),ct,.006,2,rot=(0,0,-s*.55)); T.poly([(0,0),(s*.055,.02),(s*.07,.10),(s*.02,.17)],ct,.006,'y') if 0 else None
    if hat:
        H=P['head']; H.grid(lambda u,v:(.098*math.cos(u*2*pi)*(math.cos(v*pi/2)**.5 if v<1 else 0),.002+.115*math.sin(u*2*pi)*(math.cos(v*pi/2)**.5 if v<1 else 0),1.695+.092*math.sin(v*pi/2)),32,8,f'cloth#{hat}',closed_u=True); H.grid(lambda u,v:((.098+.0*v)*math.cos(pi*(.12+.76*u))*(1+.05*v),.002+(.115+.085*v)*math.sin(pi*(.12+.76*u)),1.697-.016*v-.012*math.cos((u-.5)*pi*1.2)*v+.006),16,4,f'cloth#{hat}'); H.grid(lambda u,v:((.098)*math.cos(pi*(.12+.76*u))*(1+.05*v),.002+(.115+.085*v)*math.sin(pi*(.12+.76*u)),1.697-.016*v-.012*math.cos((u-.5)*pi*1.2)*v),16,4,f'cloth#{hat}',flip=True)
PEOPLE=dict(
 idris=dict(h=dict(skin='7a4a30',lip='6a3a30',eye='2a1a10',hair='15110f',hs='buzz',nose=1.12,jaw=1.12,brow=1.15,beard='1a1512',wide=1.03),b=dict(top='46584f',bot='46584f',boot='2a2622',over=True),s=1.05),
 noor=dict(h=dict(skin='c08a62',lip='9a5548',eye='3a2414',hair='1d1613',hs='bun',nose=.95,jaw=.86,brow=.6,cheek=1.15,wide=.95),b=dict(top='46584f',bot='46584f',boot='2a2622',over=True,sex='f'),s=.965),
 tobias=dict(h=dict(skin='e0b39a',lip='b8776a',eye='4a6470',hair='8a7f74',hs='short',nose=1.05,jaw=.95,brow=.9,age=1.,glasses=True),b=dict(top='46584f',bot='46584f',boot='2a2622',over=True),s=1.02),
 maren=dict(h=dict(skin='5f3a28',lip='5a3029',eye='20140d',hair='17110e',hs='curl',nose=.95,jaw=.9,brow=.65,cheek=1.1,wide=.97),b=dict(top='7a6248',bot='5a5446',boot='2a2622',over=True,sex='f',acc='5a8a8f'),s=.98),
 leland=dict(h=dict(skin='dcae94',lip='a8695e',eye='5a7a86',hair='b5aea4',hs='short',nose=1.2,jaw=1.05,brow=1.2,age=1.4,beard='a8a097',cheek=1.35),b=dict(top='5d6870',bot='4b5257',boot='2a2622',over=True,acc='8a4a30'),s=1.04),
 ada=dict(h=dict(skin='d8a283',lip='ae6a5c',eye='5a6a3a',hair='8a5a34',hs='long',nose=.9,jaw=.88,brow=.6,wide=.96),b=dict(top='8a4a3a',bot='4a5a70',boot='5a4030',sex='f',plaid=True),s=.97),
 joss=dict(h=dict(skin='cf9a78',lip='a06052',eye='4a3322',hair='6a5a4c',hs='short',nose=1.15,jaw=1.1,brow=1.1,age=1.2,beard='8a7d70',wide=1.05),b=dict(top='5a7060',bot='4f5b6c',boot='4a3626',plaid=True,belly=.035,hat='7a6a4a'),s=1.02),
 brandt=dict(h=dict(skin='a8704e',lip='85483c',eye='2a1a10',hair='5a524c',hs='bun',nose=1.,jaw=.95,brow=.75,age=1.,glasses=True),b=dict(top='6a6a62',bot='3a3d42',boot='2a2622',sex='f',coat='d9d4c6'),s=.99))
def suit():
    """EVA suit: pressure garment, hard torso, life-support pack; helmet is its own object"""
    T,A,L,H=Part('torso'),Part('arm'),Part('leg'),Part('HELMET'); SF='suitfab#ddd5c3'; RB='ribfab#8f8674'; TC='suitfab#9a4f30'; HD='cabin#cfc8b6'
    loft(T,[(0,-.004,.82,.158,.128,.92),(0,-.006,.90,.192,.158,.9),(0,-.006,.99,.186,.155,.9),(0,-.008,1.07,.170,.146,.9)],SF,48,fd=.006,seed=1,sub=5); loft(T,[(0,-.008,1.06,.172,.148,.9),(0,-.010,1.09,.166,.142,.9),(0,-.010,1.12,.172,.148,.9),(0,-.010,1.15,.166,.142,.9),(0,-.012,1.18,.176,.150,.9)],RB,48,sub=4); loft(T,[(0,-.012,1.17,.186,.158,.82),(0,-.014,1.22,.200,.168,.76),(0,-.018,1.32,.214,.172,.72),(0,-.022,1.40,.200,.156,.76),(0,-.022,1.455,.150,.135,.9),(0,-.016,1.475,.135,.128,1)],HD,56,sub=4); T.lathe([(.150,1.462),(.158,1.47),(.158,1.495),(.146,1.503)],'steel',44,c=(0,-.010,0),cap=False); T.lathe([(.156,1.482),(.161,1.486),(.156,1.490)],TC,44,c=(0,-.010,0),cap=False)
    T._sweep([(V((.193*math.cos(a),-.006+.160*math.sin(a),1.045)),.014) for a in[i*pi/18 for i in range(36)]],'canvas#6a5a42',6,True,M.Identity(4))
    T.box((0,.168,1.29),(.24,.09,.17),HD,.02,3); T.box((-.045,.215,1.315),(.10,.008,.066),'SCR_suitchest',0,uvr=(0,0,1,1),face='+y',rot=(.0,0,0)); [T.cyl((.045+.034*(i%2),.216,1.335-.04*(i//2)),.011,.02,['PLAIN_a3180f_.4_0','steel','PLAIN_c08a2a_.4_0','steel'][i],12,'y') for i in range(4)]; [T.cyl((x,.205,1.215),.017,.03,'steel',14,'y') for x in(-.08,-.03,.03,.08)]
    for s in(-1,1): T.tube([(s*.08,.215,1.215),(s*.16,.24,1.17),(s*.225,.13,1.17),(s*.215,-.06,1.24),(s*.14,-.19,1.30)],.013,'ribfab#4a4640',8,smoothn=6); T.box((s*.105,.142,1.40),(.045,.02,.12),'canvas#6a5a42',.006,2,rot=(-.55,0,0)); T.box((s*.12,.10,1.468),(.03,.03,.035),'EMIT_fff2dc_2',.006,2)
    T.box((0,-.255,1.27),(.36,.17,.52),HD,.035,4); T.box((0,-.265,1.56),(.28,.13,.09),HD,.03,3); T.box((0,-.345,1.36),(.26,.02,.16),TC,.01,2); T.box((0,-.348,1.18),(.20,.02,.12),'grate',.005); [T.cyl((s*.195,-.25,1.24),.045,.40,'steel',18,bev=.012) for s in(-1,1)]; T.tube([(.10,-.30,1.60),(.10,-.30,1.74)],.004,'steel',6); T.box((-.09,-.345,1.52),(.05,.02,.03),'EMIT_ff3a1a_5',.005)
    for s in(-1,1):
        sh,el,wr=V(J['ua']),V(J['fa']),V(J['ha']); q=lambda a,b,t:(lambda c:(s*c.x*1.06,c.y,c.z))(a.lerp(b,t))
        loft(A,[(s*.150,-.022,1.470,.004,.005,1),(s*.165,-.022,1.458,.045,.050,1),(s*.182,-.021,1.436,.070,.076,1),(s*.200,-.020,1.400,.083,.088,1),(*q(sh,el,.15),.078,.084,1),(*q(sh,el,.40),.071,.076,1),(*q(sh,el,.72),.064,.068,1)],SF,28,fd=.005,seed=s+2,sub=5); loft(A,[(*q(sh,el,.70),.064,.069,1),(*q(sh,el,.80),.060,.064,1),(*q(sh,el,.90),.066,.070,1),(*q(sh,el,1.0),.060,.064,1),(*q(el,wr,.10),.065,.069,1),(*q(el,wr,.20),.059,.063,1)],RB,28,sub=4); loft(A,[(*q(el,wr,.18),.063,.066,1),(*q(el,wr,.45),.061,.063,1),(*q(el,wr,.80),.052,.054,1),(*q(el,wr,.90),.049,.051,1)],SF,26,fd=.004,seed=s+4,sub=5); A.lathe([(.047,-.016),(.056,-.012),(.056,.012),(.047,.016)],'steel',26,c=q(el,wr,.92),cap=False)
        A._sweep([(V((s*.20*1.06+.082*math.cos(a),-.022+.088*math.sin(a),1.352)),.012) for a in[i*pi/12 for i in range(24)]],TC,6,True,M.Identity(4)); w=V((s*.279,.006,.888))
        with A.at(*w,0,s*-.05,0): 
            loft(A,[(0,0,.040,.046,.048,.95),(0,0,.0,.036,.042,.9),(0,.004,-.045,.030,.054,.85),(0,.004,-.088,.026,.055,.82),(0,.004,-.104,.014,.046,.82)],'suitfab#6a6254',20,fd=.002)
            for y,l in((.040,.066),(.014,.075),(-.013,.070),(-.038,.056)): A._sweep([(V(c),r) for c,r in zip([(0,y+.004,-.086),(-s*.004,y+.004,-.086-l*.42),(-s*.014,y+.003,-.086-l*.74),(-s*.028,y+.002,-.086-l)],(.0155,.0145,.0135,.011))],'suitfab#6a6254',8,False,M.Identity(4))
            A._sweep([(V(c),r) for c,r in zip([(-s*.006,.034,-.022),(-s*.016,.062,-.050),(-s*.022,.072,-.080),(-s*.026,.074,-.102)],(.020,.0175,.0155,.012))],'suitfab#6a6254',8,False,M.Identity(4))
        loft(L,[(s*.084,-.002,.965,.100,.128,.95),(s*.090,0,.88,.104,.116,.96),(s*.095,.003,.77,.097,.104,1),(s*.101,.008,.62,.084,.089,1)],SF,30,fd=.006,seed=s*2+7,sub=6); loft(L,[(s*.101,.008,.625,.085,.090,1),(s*.102,.011,.585,.078,.083,1),(s*.103,.013,.545,.085,.090,1),(s*.104,.014,.50,.077,.082,1),(s*.104,.012,.46,.084,.089,1),(s*.105,.008,.425,.077,.083,1)],RB,30,sub=4); loft(L,[(s*.105,.008,.43,.081,.087,1),(s*.106,-.002,.32,.080,.086,1),(s*.107,-.008,.22,.074,.080,1),(s*.108,-.010,.17,.072,.078,1)],SF,28,fd=.005,seed=s+11,sub=6); L._sweep([(V((s*.096+.101*math.cos(a),.004+.107*math.sin(a),.735)),.012) for a in[i*pi/12 for i in range(24)]],TC,6,True,M.Identity(4)); L.box((s*.205,.0,.80),(.03,.13,.17),'canvas#a89a7c',.01,2)
        loft(L,[(s*.108,-.010,.215,.079,.085,1),(s*.109,-.004,.14,.072,.088,.95),(s*.110,.016,.09,.070,.116,.86),(s*.111,.034,.055,.071,.150,.80),(s*.111,.038,.03,.072,.158,.78)],'suitfab#7a7264',28,sub=4); L.grid(lambda u,v:(s*.111+.078*math.copysign(abs(math.cos(u*2*pi))**.78,math.cos(u*2*pi)),.038+.166*math.copysign(abs(math.sin(u*2*pi))**.78,math.sin(u*2*pi)),.036*v),28,1,'rubber',closed_u=True); L.grid(lambda u,v:(s*.111+.078*v*math.cos(u*2*pi),.038+.166*v*math.sin(u*2*pi),0),28,1,'rubber',closed_u=True,flip=True); L.box((s*.111,.03,.125),(.15,.03,.022),TC,.006,2)
    # helmet: bubble with hard rear shell, twin lamps
    C=V((0,.004,1.655)); RX,RY,RZ=.142,.158,.172; sf=lambda az,el,k=1.:(C.x+RX*k*math.sin(az)*math.cos(el),C.y+RY*k*math.cos(az)*math.cos(el),C.z+RZ*k*math.sin(el)); vis=lambda az,el:abs(az)<1.42 and -.62<el<.80
    H.grid(lambda u,v:sf(-pi+2*pi*u,-1.18+(pi/2+1.18)*v),64,34,None,closed_u=True,mfn=lambda u,v:None if vis(-pi+2*pi*u,-1.18+(pi/2+1.18)*v) else 'cabin#d9d2c0'); H.grid(lambda u,v:sf(-pi+2*pi*u,-1.18+(pi/2+1.18)*v,.94),64,24,None,closed_u=True,flip=True,mfn=lambda u,v:None if vis(-pi+2*pi*u,-1.18+(pi/2+1.18)*v) else 'ribfab#4a4640'); H.grid(lambda u,v:sf(-1.45+2.9*u,-.65+1.48*v,1.012),30,20,'GLASS_visor'); rim=[sf(-1.44+2.88*i/20,-.64,1.01) for i in range(21)]+[sf(1.44,-.64+1.46*i/10,1.01) for i in range(1,11)]+[sf(1.44-2.88*i/20,.82,1.01) for i in range(1,21)]+[sf(-1.44,.82-1.46*i/10,1.01) for i in range(1,10)]; H.tube(rim,.0085,TC,8,closed=True); H.lathe([(.140,1.496),(.150,1.500),(.150,1.518),(.136,1.524)],'steel',44,c=(0,-.006,0),cap=False)
    for s in(-1,1): H.box((s*.150,.02,1.72),(.035,.075,.045),'cabin#8c8574',.01,3); H.cyl((s*.150,.062,1.72),.016,.012,'EMIT_fff6e6_7',14,'y'); H.cyl((s*.146,-.01,1.62),.034,.025,'steel',20,'x',.004)
    return [(T,w_torso),(A,w_arm),(L,w_leg)],H
if __name__=='__main__':
    who=[a for a in sys.argv[1:] if a in PEOPLE or a=='suit']
    for w in who:
        reset(); ALLCOLS.clear(); OBJ.clear(); random.seed(1)
        if w=='suit':
            L_,H=suit(); [add(p,f) for p,f in L_]; add(H,lambda c:(4,4,0)); sc_=1.
        else:
            c=PEOPLE[w]; P=dict(torso=Part('torso'),arm=Part('arm'),leg=Part('leg'),head=Part('HEAD')); head(P['head'],**c['h']); body(P,skin=c['h']['skin'],**c['b']); sc_=c['s']
            for k_,f in(('torso',w_torso),('arm',w_arm),('leg',w_leg),('head',w_head)): add(P[k_],f)
        bake_ao(OBJ,16,.25)
        for o in OBJ: o['scale']=sc_
        if arg('shot'): render(SCR+f'/c_{w}.jpg',(-.42,.95,1.70),(0,0,1.60),62,(400,480),32,sun=(.5,.9,.8),sun_e=2.5,sky_e=.7); render(SCR+f'/cb_{w}.jpg',(-1.5,3.6,1.25),(0,0,.90),32,(300,480),14,sun=(.5,.9,.8),sun_e=2.5,sky_e=.7)
        export('p_'+w)
