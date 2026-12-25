"""Things small enough for SWIFT's arm, over Jupiter: balloons with instruments, six eggs, what somebody has put out to air, a wireless, a pair of slippers. Metres, origin on the floor or, for what flies, at the box. Each part is K_<name>."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
from bigkit import *
from sculpt import noise,ss,seg,smin,smax,ell,rc
random.seed(47); PARTS=[]
DK='darkmetal'; ST='steel'; BS='brass#e0b860'; BO='brass#a87a3a'; PAP='PLAIN_ece2c8_.8_0'; WD='wood#8a5c38'; WDL='wood#c8a06a'; WHT='paint#f2eee2'; RED='paint#b8322a'
C_=lambda h,r=.6:f'PLAIN_{h}_{r}_0'
def K(n): CUR[0]=None; p=Part('K_'+n,origin=(len(PARTS)*6,0,0)); PARTS.append(p); return p
def two(p,fn,nu,nv,m,m2=None,t=.004,**k): p.grid(fn,nu,nv,m,**k); p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]-t))(fn(u,v)),nu,nv,m2 or m,flip=True,**k)
def lay(p,f,c,w,h,t,o=.004,n=14,m='DECAL_'): p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]+o))(f(c[0]+(u-.5)*w,c[1]+(v-.5)*h)),n,4,m+t,uvfn=lambda u,v:(u,v))
def front(p,c,w,h,t,m='DECAL_'): p.grid(lambda u,v:(c[0]+(u-.5)*w,c[1],c[2]+(v-.5)*h),2,1,m+t,uvfn=lambda u,v:(u,v))
def ball(p,c,r,m,n=14,s=(1,1,1),**k): p.grid(lambda u,v:(c[0]+r*s[0]*math.cos((v-.5)*pi)*math.cos(u*2*pi),c[1]+r*s[1]*math.cos((v-.5)*pi)*math.sin(u*2*pi),c[2]+r*s[2]*math.sin((v-.5)*pi)),n,max(5,n//2),m,closed_u=True,**k)
def string(p,pts,r=.006,m='hemp#d8c8a0',n=5): p.tube(pts,r,m,n,smoothn=3)
def bowknot(p,c,s,m='hemp#d8c8a0',rz=0):
    ca,sa=math.cos(rz),math.sin(rz)
    for d in(-1,1):
        L_=[(0,0,0),(.10*d,.02,.030),(.20*d,.0,.022),(.17*d,-.045,.004),(.05*d,-.02,.004),(0,0,0)]; p.tube([(c[0]+s*(x*ca-y*sa),c[1]+s*(x*sa+y*ca),c[2]+s*z) for x,y,z in L_],.010*s,m,5,smoothn=4); p.tube([(c[0]+s*(x*ca-y*sa),c[1]+s*(x*sa+y*ca),c[2]+s*z) for x,y,z in((0,0,0),(.06*d,-.07,.008),(.09*d,-.16,.002))],.009*s,m,5,smoothn=3)
    ball(p,(c[0],c[1],c[2]+.008*s),.019*s,m,8)
nzz=lambda x,y,z,s=1.,k=0.:nz(x,y,z,s,k)

# ================================================================ what the wind carries
# ---- a sounding balloon, and under it the box that listens
p=K('sonde')
p.box((0,0,.0),(.44,.38,.40),WDL,.016,2); p.box((0,0,.225),(.50,.44,.05),WHT,.014,2); p.box((0,0,-.215),(.48,.42,.035),WHT,.010,2)
for a in range(4):
    with p.at(0,0,0,rz=a*pi/2):
        d=.222 if a%2 else .195; w=.32 if a%2 else .38
        for i in range(7): p.box((0,-d-.008,-.150+.050*i),(w-.03,.034,.008),WHT,.002,1,rot=(.62,0,0))
        for s in(-1,1): p.box((s*(w/2+.005),-d-.004,0),(.030,.030,.40),WHT,.005,1)
# the little windmill on an arm, the wet and dry bulbs, and the brass dial that nobody will ever read
p.tube([(.22,0,.12),(.42,0,.16),(.60,0,.15)],.011,BS,8,smoothn=2); [p.grid(lambda u,v,a=a:(.60+.012*math.sin((u-.5)*3)+.03*(v-.5),(.02+.13*u)*math.cos(a)-(v-.5)*.075*math.sin(a),.15+(.02+.13*u)*math.sin(a)+(v-.5)*.075*math.cos(a)),6,3,RED) for a in[i*pi/2+.3 for i in range(4)]]; [p.grid(lambda u,v,a=a:(.597+.012*math.sin((u-.5)*3)+.03*(v-.5),(.02+.13*u)*math.cos(a)-(v-.5)*.075*math.sin(a),.15+(.02+.13*u)*math.sin(a)+(v-.5)*.075*math.cos(a)),6,3,WHT,flip=True) for a in[i*pi/2+.3 for i in range(4)]]; ball(p,(.605,0,.15),.018,BS,10)
for s in(-1,1): p.tube([(-.24,s*.06,.16),(-.30,s*.06,.14),(-.30,s*.06,-.12)],.009,'GLASS_e8f0f0',8,smoothn=2); ball(p,(-.30,s*.06,-.135),.017,C_('c02818','.1') if s<0 else 'cloth#f0ece0',10)
p.lathe([(0,0),(.072,0),(.076,.012),(.070,.018),(0,.018)],BS,28,'y',c=(0,-.236,.04)); p.lathe([(0,0),(.062,0),(0,.002)],PAP,28,'y',c=(0,-.256,.04)); p.box((.012,-.262,.052),(.005,.004,.055),DK,.001,1,rot=(0,-.6,0)); front(p,(0,-.243,-.130),.24,.050,'IF FOUND SEND UP~')
B=2.34; BR=.80
def bal(u,v): # rubber, pulled down to a neck: fat above, and the seam shows
    t=v*pi; r=math.sin(t); z=-math.cos(t); k=max(0,-z); return(BR*r*(1-.34*k**1.6)*(1+.004*math.cos(u*2*pi*2))*math.cos(u*2*pi),BR*r*(1-.34*k**1.6)*math.sin(u*2*pi),B+BR*(z*1.10-.20*k**4))
p.grid(bal,44,30,'x',closed_u=True,mfn=lambda u,v:C_('ecdcb8','.42') if not(.60<v<.67) else C_('c8402e','.42')); p.lathe([(.052,-.02),(.036,.03),(.050,.075),(.095,.12)],C_('d8c49c','.5'),18,c=(0,0,B-BR*1.30-.08)); p.torus((0,0,B-BR*1.30-.06),.046,.012,'hemp#d8c8a0',18,6)
for x,y in((-.2,-.17),(.2,-.17),(.2,.17),(-.2,.17)): string(p,[(x,y,.24),(x*.5,y*.5,.56),(0,0,.84)],.006)
string(p,[(0,0,.84),(.012,0,1.0),(0,.01,B-BR*1.30-.06)],.009); bowknot(p,(0,-.01,.84),.55)
# ---- six eggs, for somebody who has asked for them every evening for eleven years
p=K('eggs'); w,d=1.24,.86
def tray(u,v): x=(u-.5)*w; y=(v-.5)*d; return(x,y,.20-.13*max(0,math.sin((u*3)%1*pi)*math.sin((v*2)%1*pi))**.7+.004*nzz(x,y,0,14))
p.grid(tray,48,34,C_('a89c88','.92')); [p.grid(f,14,4,C_('a89c88','.92'),flip=fl) for f,fl in((lambda u,v:((u-.5)*w*(.90+.10*v),-d/2*(.90+.10*v),.20*v),False),(lambda u,v:((u-.5)*w*(.90+.10*v),d/2*(.90+.10*v),.20*v),True),(lambda u,v:(w/2*(.90+.10*v),(u-.5)*d*(.90+.10*v),.20*v),False),(lambda u,v:(-w/2*(.90+.10*v),(u-.5)*d*(.90+.10*v),.20*v),True))]
for i in range(3):
    for j in range(2):
        x,y=(i-1)*w/3,(j-.5)*d/2; r=.150; m=C_(['d89a68','e8c49a','c88454','e4b48a','dca070','eed0ac'][i*2+j],'.42'); a=.10*(i-1); b=.10*(j-.5); p.grid(lambda u,v,x=x,y=y,a=a,b=b:(lambda q:(x+q[0]+a*q[2],y+q[1]+b*q[2],.235+q[2]))((lambda t:(r*math.sin(t)*(1-.16*math.cos(t+pi))*math.cos(u*2*pi),r*math.sin(t)*(1-.16*math.cos(t+pi))*math.sin(u*2*pi),-r*1.30*math.cos(t)))(v*pi)),22,16,m,closed_u=True)
def lid(u,v): x=(u-.5)*w; y=(v-.5)*d*.98; return(x,d/2+.02+y*.10+.0,.20+(v)*d*.92+.035*max(0,math.sin((u*3)%1*pi)*math.sin((v*2)%1*pi))**.8*0)
p.grid(lambda u,v:((u-.5)*w,d/2+.03+.16*v-.055*max(0,math.sin((u*3)%1*pi)*math.sin((v*2)%1*pi))**.7*-1,.20+v*d*.90),42,30,C_('a89c88','.92'),flip=True); p.grid(lambda u,v:((u-.5)*w,d/2+.012+.16*v-.055*max(0,math.sin((u*3)%1*pi)*math.sin((v*2)%1*pi))**.7*-1,.20+v*d*.90),42,30,C_('b4a894','.92'))
string(p,[(-w*.30,-d*.47,.20),(-w*.31,-d*.52,.10),(-w*.30,-d*.45,.012)],.010); string(p,[(-w*.30,-d*.47,.20),(-w*.29,-.1,.40),(-w*.30,d*.42,.24)],.010); bowknot(p,(-w*.30,-.12,.40),1.0,rz=.4)
p.grid(lambda u,v:(.06+(u-.5)*.62,-d/2-.012-.004*math.sin(u*6),.108+(v-.5)*.13),10,2,C_('f4ecd6','.8')); front(p,(.06,-d/2-.020,.108),.56,.085,'ALDOUS  6  WITH CARE~')
# ================================================================ loose buttons, off things you would rather not meet the rest of
def disc(p,prof,m,holes,r,thread,n=44):
    p.lathe(prof,m,n)
    for a in range(holes): x,y=r*math.cos(a*2*pi/holes+pi/4*(holes==4)),r*math.sin(a*2*pi/holes+pi/4*(holes==4)); p.lathe([(.070,.002),(.074,.012),(.058,.020),(.050,.004),(0,.0025)],C_('120c08','.9'),16,c=(x,y,prof[-1][1]-.012 if prof[-1][0]>0 else .13)); 
    return
p=K('button0'); disc(p,[(0,0),(.56,.0),(.66,.05),(.68,.11),(.63,.17),(.55,.175),(.50,.135),(.30,.128),(0,.128)],WD,4,.155,None)
for a,b in((0,2),(1,3)): A,B2=[(.155*math.cos(k*pi/2+pi/4),.155*math.sin(k*pi/2+pi/4)) for k in(a,b)]; [p.tube([(A[0]+o,A[1]-o*.6,.10),(A[0]*.6+o,A[1]*.6-o*.5,.168+.02*(a==1)),(0+o,0-o*.5,.178+.02*(a==1)),(B2[0]*.6+o,B2[1]*.6-o*.5,.168+.02*(a==1)),(B2[0]+o,B2[1]-o*.6,.10)],.017,'hemp#b8322a',6,smoothn=3) for o in(-.026,.006,.036)]
p.tube([(.10,.12,.14),(.26,.30,.19),(.44,.38,.20),(.60,.52,.10),(.80,.56,.04)],.015,'hemp#b8322a',6,smoothn=4)
p=K('button1'); disc(p,[(0,0),(.50,.0),(.585,.03),(.60,.07),(.57,.115),(.48,.125),(.38,.098),(.20,.092),(0,.092)],C_('e4e8e4','.12'),2,.12,None); [p.tube([(-.12,o,.07),(-.05,o*1.1,.125),(.05,o*1.1,.125),(.12,o,.07)],.015,'hemp#f0ece0',6,smoothn=3) for o in(-.03,.0,.03)]; [p.torus((0,0,z),r,.006,C_(h,'.1'),44,5) for r,z,h in((.44,.114,'c0d8d0'),(.40,.103,'e0c8d8'),(.30,.096,'d8e4c0'))]; p.tube([(.12,.03,.09),(.2,.14,.13),(.34,.16,.16),(.46,.30,.13),(.52,.46,.04),(.66,.52,.015)],.012,'hemp#f0ece0',5,smoothn=4)
p=K('button2')
def cov(u,v): a=u*2*pi; t=v*pi/2; r=.55*math.sin(t); z=.02+.22*math.cos(t)**.8; k=.010*math.sin(a*16)*ss(.55,1.,np.array([v]))[0]; return(r*(1+k*1.6)*math.cos(a),r*(1+k*1.6)*math.sin(a),z+k*.5)
p.grid(cov,72,18,'plaid#c84a3a',closed_u=True,flip=True,uvfn=lambda u,v:(.5+.5*v*math.cos(u*2*pi),.5+.5*v*math.sin(u*2*pi))); p.lathe([(0,.0),(.44,.0),(.535,.006),(.572,.022),(.570,.040),(.545,.046)],ST,48); p.torus((0,0,-.06),.075,.018,ST,18,7,'x')
# ================================================================ a handkerchief, before and after
p=K('crease')
def crmp(u,v): t=(v-.5)*pi; a=u*2*pi; d=(math.cos(t)*math.cos(a),math.cos(t)*math.sin(a),math.sin(t)); r=.62+.17*(abs(nzz(d[0],d[1],d[2],2.1,3))*2-.6)+.085*(abs(nzz(d[0],d[1],d[2],5.2,9))*2-.6); return(d[0]*r*1.12,d[1]*r,.52+d[2]*r*.86)
p.grid(crmp,96,60,'linen#f2efe6',closed_u=True)
for a0,l in((.4,.46),(2.3,.40),(4.4,.52)): # the corners get out
    f=lambda u,v,a0=a0,l=l:(lambda w_,r:((.55+r)*math.cos(a0+w_)*1.1,(.55+r)*math.sin(a0+w_),.60+.34*v+.10*math.sin(w_*9)+.10*math.sin(v*4)))((u-.5)*.9*(1-v)+.02,l*v*.8); p.grid(f,18,12,'linen#f2efe6'); p.grid(lambda u,v:tuple(V(f(u,v))-V((0,0,.012))),18,12,'linen#e4e0d4',flip=True); p.tube([f(0,k/10) for k in range(11)]+[f(1,1-k/10) for k in range(11)],.010,C_('3a5a9a','.7'),4)
p=K('pressed'); sz=1.10
for i in range(8): z=.010+.021*i; o=.010*math.sin(i*2.4); p.box((o,-o*.7,z),(sz-.012*(i%2),sz-.010*((i+1)%2),.017),'linen#f6f4ee',.007,2); (p.tube([(-sz/2+.05+o,-sz/2-o*.7-.001,z),(sz/2-.05+o,-sz/2-o*.7-.001,z)],.004,C_('3a5a9a','.7'),4) if i%2 else None)
for q in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1)): p.box(((q[0]+q[2])*.5*sz*.42,(q[1]+q[3])*.5*sz*.42,.1685),(abs(q[2]-q[0])*sz*.42+.012,abs(q[3]-q[1])*sz*.42+.012,.004),C_('3a5a9a','.7'),.001,1)
p.grid(lambda u,v:(.26+(u-.5)*.30,-.26+(v-.5)*.30,.1715),4,4,'DECAL_T~',uvfn=lambda u,v:(u,v))
# ================================================================ thread
p=K('reel'); p.lathe([(0,0),(.36,0),(.38,.03),(.36,.07),(.24,.11),(.17,.15),(.17,.89),(.24,.93),(.36,.97),(.38,1.01),(.36,1.04),(.07,1.04),(.07,.98),(0,.98)],WDL,40)
def wnd(u,v): z=.16+.72*v; r=.285+.012*math.sin(v*pi*46)+.028*math.sin(v*pi)+.010*nzz(math.cos(u*6.28),math.sin(u*6.28),v*3,2.2); return(r*math.cos(u*2*pi),r*math.sin(u*2*pi),z)
p.grid(wnd,56,150,'hemp#c23a30',closed_u=True); p.tube([(.29,.05,.80),(.36,-.10,.66),(.42,-.22,.40),(.40,-.30,.10),(.55,-.42,.012),(.80,-.40,.012),(.92,-.22,.012)],.013,'hemp#c23a30',6,smoothn=4); p.lathe([(.245,1.034),(.240,1.044),(0,1.044)],C_('f0e4c0','.8'),30); lay(p,lambda x,y:(x,y,1.046),(0,.08),.30,.09,'No.7~',.002)
# ---- a darning needle
p=K('needle'); [p.lathe([(0,0),(.010,.05),(.030,.50),(.040,1.2),(.040,1.62),(.030,1.70)],ST,16) , p.torus((0,0,1.80),.055,.022,ST,26,8,'y')]; p.grid(lambda u,v:tuple(V((0,0,1.80))+V((.055*math.cos(u*2*pi),(v-.5)*.03,.115*math.sin(u*2*pi)))),24,2,ST,closed_u=True); p.tube([(0,.02,1.80),(.10,-.02,1.70),(.18,.04,1.35),(.10,.08,.95),(.24,.02,.60),(.30,.06,.20),(.52,.02,.03)],.016,'hemp#c23a30',6,smoothn=4); p.tube([(0,-.02,1.80),(-.10,-.05,1.66),(-.12,-.06,1.40)],.016,'hemp#c23a30',6,smoothn=3)
# ================================================================ a wireless: walnut, a lit dial, cloth over the speaker, and somebody has mended the handle
p=K('wireless'); W_,D_,H_=1.30,.46,.86
def cab(u,v): # the arch of it
    a=u*2*pi; ex=5.; c,s=math.cos(a),math.sin(a); r=1/((abs(c)**ex+abs(s)**ex)**(1/ex)); x=r*c*W_/2; z=H_/2+.04+r*s*H_/2; z-=.10*(x/(W_/2))**2*(1 if s>0 else 0); return x,z
p.grid(lambda u,v:(cab(u,v)[0],-D_/2+D_*v,cab(u,v)[1]),72,2,'wood#7a4622',closed_u=True,flip=True)
for s in(-1,1): p.grid(lambda u,v,s=s:(cab(u,0)[0]*v,s*D_/2,H_/2+.04+(cab(u,0)[1]-H_/2-.04)*v),72,8,'wood#8a5630' if s<0 else WD,closed_u=True,flip=s>0)
p.tube([(cab(i/72,0)[0]*.985,-D_/2-.006,H_/2+.04+(cab(i/72,0)[1]-H_/2-.04)*.985) for i in range(73)],.016,BS,6,cap=False)
p.lathe([(0,0),(.285,0),(.285,.004),(0,.004)],'cloth#c8a868',44,'y',c=(-.27,-D_/2-.002,.50),rot=None); p.torus((-.27,-D_/2-.010,.50),.290,.020,'wood#4a2a16',48,8,'y'); [p.box((-.27+.09*i,-D_/2-.022,.50),(.018,.016,2*math.sqrt(max(.001,.285**2-(.09*i)**2))),'wood#5a341c',.004,1) for i in range(-2,3)]
def glow(u,v): a=(1-u)*pi; return(.31+.21*math.cos(a)*v,-D_/2-.010,.50+.21*math.sin(a)*v)
p.grid(glow,28,4,'EMIT_ffc060_1.6'); p.tube([(.31-.225,-D_/2-.014,.49)]+[(.31+.222*math.cos((1-i/20)*pi),-D_/2-.014,.50+.222*math.sin((1-i/20)*pi)) for i in range(21)]+[(.31+.225,-D_/2-.014,.49),(.31-.225,-D_/2-.014,.49)],.012,BS,6); [p.box((.31+.17*math.cos(a),-D_/2-.016,.50+.17*math.sin(a)),(.004,.004,.045),C_('2a1a10','.6'),.0,1,rot=(0,pi/2-a,0)) for a in[pi*(i+.5)/11 for i in range(11)]]; p.box((.345,-D_/2-.020,.585),(.007,.005,.20),C_('c02818','.4'),.001,1,rot=(0,.40,0)); front(p,(.31,-D_/2-.018,.445),.30,.036,'BELOW   FAIR   ABOVE~')
for x in(.18,.44): p.lathe([(0,0),(.070,0),(.074,.02),(.058,.075),(0,.082)],C_('2a1810','.25'),24,'y',c=(x,-D_/2-.004,.27),rot=None); p.box((x,-D_/2-.088,.31),(.008,.006,.04),C_('f0e4c8','.5'),.001,1)
p.tube([(-.40,0,.88),(-.38,0,1.04),(-.20,0,1.12),(.20,0,1.12),(.38,0,1.04),(.40,0,.88)],.030,'leather#6a3a1e',10,smoothn=4); p.lathe([(.034,-.13),(.040,-.12),(.040,.12),(.034,.13)],'hemp#d8c8a0',14,'x',c=(.02,0,1.118),rot=None); [p.lathe([(0,0),(.05,0),(.045,.04),(0,.05)],'rubber',14,c=(sx*.5,sy*.16,-.002)) for sx in(-1,1) for sy in(-1,1)]; p.tube([(.56,.12,.88),(.60,.12,1.4),(.66,.12,1.95)],.008,ST,6); ball(p,(.66,.12,1.96),.020,BS,10)
# ================================================================ somebody's slippers, put to warm
p=K('slippers')
for s in(-1,1):
    with p.at(s*.27,.03*s,0,rz=s*-.10):
        def shoe(u,v,k=1.): # round the foot, and up from the sole
            a=u*2*pi; y=-.62*math.cos(a); x=.215*math.sin(a)*(1+.14*math.cos(a))-(.02*math.cos(a)); return x*k,y*k
        p.grid(lambda u,v:(shoe(u,0)[0]*(1+.02*math.sin(v*pi)),shoe(u,0)[1]*(1+.01*math.sin(v*pi)),.09*v),44,3,'rubbersole' if False else C_('2a1c14','.8'),closed_u=True); p.lathe([(0,0),(1,0)],C_('2a1c14','.8'),44,c=(0,0,.001),rot=None) if False else None
        def upper(u,v): a=u*2*pi; x,y=shoe(u,0); toe=.5+.5*math.cos(a); h=.09+(.30-.13*toe)*v**.8; k=1-(.10+.72*toe**1.5)*v**2.2 if toe>.35 else 1-.10*v**2; return(x*k*(1+.05*math.sin(v*pi)),y*k if toe>.35 else y*(1-.04*v),h+.05*toe*math.sin(v*pi))
        p.grid(upper,60,16,'plaid#b84a34',closed_u=True); p.grid(lambda u,v:(lambda q:(q[0]*.94,q[1]*.965+.004,q[2]-.004))(upper(u,v)),60,16,'cloth#e8dcc0',closed_u=True,flip=True); p.grid(lambda u,v:(shoe(u,0)[0]*v*.95,shoe(u,0)[1]*v*.95,.10),44,6,'cloth#e8dcc0',closed_u=True,flip=True); p.tube([upper(i/60,1) for i in range(61)],.026,'cloth#efe6cc',8,cap=False); [ball(p,(.03*math.cos(i*2.4)*(i%3)/2,-.30+.03*math.sin(i*2.4)*(i%3)/2,.345+.012*(i%2)),.030,'felt#c23a30',7) for i in range(9)]
        p.tube([(shoe(i/44,0)[0]*1.012,shoe(i/44,0)[1]*1.008,.092) for i in range(45)],.011,'hemp#d8c8a0',5,cap=False)
# ================================================================ put out to air: a nightcap, a hot-water bottle in its jacket, the top half of some pyjamas
p=K('airing0')
def capf(u,v): a=u*2*pi; r=.40*(1-v)**.85+.02; bx=.10*v+.62*v*v; bz=.05+.86*math.sin(min(1,v*1.18)*pi*.62)-.30*max(0,v-.55)*1.6; return(bx+r*math.cos(a)*(1-.25*v),r*math.sin(a)*(1+.04*math.sin(a*5+v*7)),max(.03+r*.10*0,bz+.05*math.sin(a*3+v*9)*v))
p.grid(capf,54,46,'ticking#b8c4d8',closed_u=True); p.torus((0,0,.055),.405,.055,'knit#e8e4d8',48,10); q=capf(0,.98); [ball(p,(q[0]+.10*math.cos(i*2.4)*((i*7%10)/10),q[1]+.10*math.sin(i*2.4)*((i*7%10)/10),max(.09,q[2]-.02+.06*math.sin(i*1.7))),.062,'felt#c23a30',7) for i in range(16)]
p=K('airing1')
def hw(x,y,z): d=rc(x,y,z,(0,0,.34),(0,0,.78),.34,.31); d=np.maximum(d,np.abs(y)-.13-.02*np.cos(x*6)); d=smin(d,rc(x,y,z,(0,0,1.02),(0,0,1.22),.105,.095),.10); return d
flesh(p,hw,(-.45,-.25,-.06),(.45,.25,1.24),.022,'knit#3f6a8a',9000); p.lathe([(.095,1.20),(.125,1.24),(.120,1.30),(.085,1.31),(.080,1.36),(.095,1.38),(.090,1.44),(0,1.45)],C_('8a2a20','.5'),26); p.lathe([(0,0),(.05,0),(.05,.02),(0,.02)],BS,14,c=(0,0,1.45)); p.torus((0,0,1.06),.125,.028,'knit#e8d8b0',28,8); bowknot(p,(0,-.135,1.05),1.5,'knit#e8d8b0'); front(p,(0,-.158,.56),.30,.26,'A.P.'); 
p=K('airing2')
for i in range(3): z=.05+.062*i; p.grid(lambda u,v,z=z,i=i:((u-.5)*(1.14-.02*i)+.006*math.sin(v*17+i),(v-.5)*(1.02-.02*i)+.006*math.sin(u*13+i),z+.028+.006*math.sin(u*9+v*7+i)),20,20,'ticking#d8c0c0'); p.grid(lambda u,v,z=z,i=i:(lambda a:((.57-.01*i)*(abs(math.cos(a))**.25)*(1 if math.cos(a)>0 else -1)+.022*math.sin(v*pi)*math.cos(a),(.51-.01*i)*(abs(math.sin(a))**.25)*(1 if math.sin(a)>0 else -1)+.022*math.sin(v*pi)*math.sin(a),z-.030+.060*v))(u*2*pi),80,6,'ticking#d8c0c0',closed_u=True)
for s in(-1,1): f=lambda u,v,s=s:(s*(.03+.21*u+.02*v),.50-.34*v-.05*u,.222+.030*math.sin(u*pi)*(1-v)); p.grid(f,8,10,'ticking#e4d0d0',flip=s<0); p.tube([f(0,k/8) for k in range(9)]+[f(1,1-k/8) for k in range(9)],.010,C_('a04a50','.7'),5)
[p.lathe([(0,0),(.034,0),(.036,.010),(.028,.018),(0,.014)],C_('f0ece0','.2'),16,c=(0,-.02-.17*i,.212)) for i in range(3)]; p.box((.32,-.12,.214),(.30,.26,.012),'ticking#d8c0c0',.004,1); lay(p,lambda x,y:(x,y,.222),(.32,-.12),.18,.10,'A.P.~',.002)
# ================================================================ a laundry docket on a loop of string
p=K('docket'); f=lambda x,y:(x,y,.05+.05*x*x+.03*math.sin(y*2.2+.5)); two(p,lambda u,v:(lambda x,y:f(x*(1 if y<.52 else 1-(y-.52)*1.1),y))((u-.5)*.86,(v-.5)*1.4),18,24,C_('e8c48a','.8'),t=.012); p.torus(f(0,.56),.055,.014,BS,22,6); p.tube([tuple(V(f(0,.56))+V(q)) for q in((0,.02,.02),(.05,.22,.12),(.0,.40,.20),(-.07,.24,.10),(0,.02,-.01))],.012,'hemp#d8c8a0',6,smoothn=4)
for y,w_,h,t in((.36,.60,.10,'No. 7~'),(.16,.70,.13,'A. PIPIT~'),(-.02,.70,.075,'ONE GENTLEMAN~'),(-.20,.62,.070,'WARM. NO STARCH~'),(-.44,.70,.12,'DO NOT WAKE~')): lay(p,f,(0,y),w_,h,t)
# ================================================================ woven name tapes: red chain stitch
for i,t in enumerate(('FATHER~','MOTHER~','BEAR~')):
    p=K(f'name{i}'); wv=1.0+i*.4; g=lambda x,y,wv=wv:(x,y+.02*math.sin(x*3+wv),.05+.045*math.sin(x*3.2*wv+wv)+.012*math.sin(y*9)); w_=1.62 if i<2 else 1.20; two(p,lambda u,v:g((u-.5)*w_,(v-.5)*.42),40,8,'linen#f4f0e4',t=.010); [p.tube([g(-w_/2+w_*k/30,s*.185) for k in range(31)],.007,C_('b8322a','.7'),4) for s in(-1,1)]; lay(p,g,(0,0),w_*.80,.25,t,.006,30,'DECAL_')
    for s in(-1,1): [p.tube([g(s*w_/2,-.2+.4*k/11),tuple(V(g(s*w_/2,-.2+.4*k/11))+V((s*R(.03,.10),R(-.02,.02),R(-.03,.02))))],.0035,'linen#f4f0e4',3) for k in range(12)]
# ================================================================ an odd sock, rolled up in itself
p=K('sock')
def rol(u,v): t=(v-.5)*pi; a=u*2*pi; r=1+.05*math.sin(a*2+1)+.03*math.sin(t*5+a); return(.66*r*math.cos(t)*math.cos(a),.50*r*math.cos(t)*math.sin(a),.46+.46*r*math.sin(t))
p.grid(rol,64,44,'knit#f0ece0',closed_u=True,cut=True,mfn=lambda u,v:'knit#c23a30' if int((v*9+.35*math.sin(u*2*pi)))%2 else 'knit#f0ece0')
p.grid(lambda u,v:(.60+.20*math.sin(v*2.2)+.02*math.sin(u*31),(.30*math.cos(u*2*pi))*(1+.12*v),.46+(.30*math.sin(u*2*pi))*(1+.12*v)),44,8,'knit#c23a30',closed_u=True); p.grid(lambda u,v:(.785-.12*v,(.335*math.cos(u*2*pi))*(1-.6*v),.46+(.335*math.sin(u*2*pi))*(1-.6*v)),44,6,'knit#8a241c',closed_u=True)
p.tube([(-.50,-.20,.80),(-.62,-.30,.92),(-.74,-.26,.84),(-.80,-.40,.62),(-.92,-.38,.44)],.016,'hemp#c23a30',5,smoothn=4)

# ================================================================ for the bowsprit: fig12 .. fig17
def foot(p,m=BO): p.box((0,0,.012),(.16,.13,.024),m,.006,2); [p.cyl((sx*.058,sy*.045,.026),.008,.008,ST,6) for sx in(-1,1) for sy in(-1,1)]; p.lathe([(.045,.024),(.030,.040),(.024,.06),(.034,.075),(0,.08)],m,20)
arr=lambda *c:[np.array([float(q)]) for q in c]
# ---- a peg doll: one of the old one-piece pegs, a scrap of tablecloth, and a face put on with a pin
p=K('fig12'); foot(p,'paint#3a5a72'); PG='wood#d8b888'
p.lathe([(0,.402),(.020,.399),(.034,.386),(.038,.368),(.034,.349),(.021,.337),(.019,.331),(.026,.322),(.030,.300),(.030,.205),(.029,.19)],PG,28)
for s in(-1,1): p.grid(lambda u,v:(s*(.0045+(.0245*math.sin(u*pi))*(1-.10*v)),(.029-.004*v)*math.cos(u*pi),.205-.128*v),10,6,PG,closed_u=False); p.box((s*.006,0,.140),(.004,.050,.128),PG,.001)
p.grid(lambda u,v:(lambda r,a:(r*math.cos(a),r*math.sin(a),.300-.205*v+.006*math.cos(a*14)*v))(.031+.082*v**.75+.010*v*math.cos(u*2*pi*14),u*2*pi),112,14,'plaid',closed_u=True,tile=.22); p.grid(lambda u,v:(lambda r,a:(r*math.cos(a),r*math.sin(a),.299-.203*v+.006*math.cos(a*14)*v))(.028+.081*v**.75+.010*v*math.cos(u*2*pi*14),u*2*pi),84,8,'canvas#e8e0cc',closed_u=True,flip=True)
p.grid(lambda u,v:(lambda r,a:(r*math.cos(a),r*math.sin(a),.294-.135*v))(.036+.080*v**.75+.004*math.cos(u*40),-pi/2+(u-.5)*(1.0+.35*v)),20,10,'linen#f4efe2'); [string(p,[(.0,-.037,.297),(s*.026,-.030,.300),(s*.034,.004,.300),(.0,.037,.298)],.0045,'linen#f4efe2',6) for s in(-1,1)]; bowknot(p,(0,.041,.297),.30,'linen#f4efe2',0)
for s in(-1,1): string(p,[(s*.022,0,.318),(s*.060,-.018,.300),(s*.082,-.050,.262),(s*.058,-.086,.246)],.0068,'felt#a87a52',8); ball(p,(s*.013,-.0345,.374),.0036,'PLAIN_17120e_.2_0',8); ball(p,(s*.019,-.0325,.362),.0052,'PLAIN_d8786a_.7_0',8,(1,.4,1))
string(p,[(-.009,-.0365,.358),(0,-.0378,.3545),(.009,-.0365,.358)],.0016,'PLAIN_a03028_.5_0',5)
p.grid(lambda u,v:(lambda b,a:(.0405*math.cos(b)*math.sin(a)*1.02,.0405*math.cos(b)*math.cos(a)+.003,.370+.0405*math.sin(b)*1.05))(-.75+v*2.3,(u-.5)*(3.7-1.0*max(0,-.2+v))),26,14,'plaid#d8433a',tile=.16); string(p,[(-.022,-.028,.345),(0,-.036,.338),(.022,-.028,.345)],.006,'plaid#d8433a',6); [string(p,[(0,-.037,.337),(s*.012,-.043,.324),(s*.018,-.040,.310)],.0055,'plaid#d8433a',6) for s in(-1,1)]
# ---- a paper aeroplane, folded out of the shipping forecast
p=K('fig13'); foot(p,'paint#8a2f28'); string(p,[(0,0,.075),(0,-.006,.15),(0,.004,.225)],.0055,ST,8)
with p.at(0,.0,.245,rx=.26):
    N_=(0,.235,0)
    for s in(-1,1):
        q=lambda a,b,c,d:[p.grid(lambda u,v:(lambda w:(w[0],w[1],w[2]+o))(tuple((a[i]*(1-u)+b[i]*u)*(1-v)+(d[i]*(1-u)+c[i]*u)*v for i in range(3))),8,6,'newsprint',flip=f,tile=.30) for o,f in((0,False),(-.0016,True))]
        q(N_,(s*.006,-.185,0),(s*.165,-.200,.036),(s*.022,.205,.004)); q((s*.0008,.235,0),(s*.0010,-.185,0),(s*.0012,-.150,-.062),(s*.001,.180,-.030)); q((s*.020,.206,.0062),(s*.010,.02,.0040),(s*.080,-.03,.0165),(s*.024,.200,.0070)); q((s*.165,-.200,.036),(s*.120,-.1965,.0262),(s*.118,-.170,.056),(s*.160,-.172,.064))
        string(p,[(s*.0075,.19,.0045),(s*.0085,-.02,.0045),(s*.0095,-.183,.0045)],.0009,'PLAIN_8a8272_.9_0',4)
    ball(p,(0,.236,-.004),.0055,'PLAIN_ece2c8_.8_0',8)
# ---- a flying duck off a wall. The wall had three
p=K('fig14'); foot(p,WD); string(p,[(0,0,.075),(0,.01,.16),(0,0,.235)],.006,BS,8)
def mallard(x,y,z):
    ax=np.abs(x); d=ell(x,y,z,(0,-.01,.285),(.050,.125,.046)); d=smin(d,rc(x,y,z,(0,.09,.295),(0,.185,.322),.032,.019),.03); d=smin(d,ell(x,y,z,(0,.205,.332),(.027,.036,.026)),.014); d=smin(d,ell(x,y,z,(0,.248,.324),(.016,.030,.006)),.008); d=smin(d,rc(x,y,z,(0,-.11,.286),(0,-.185,.288),.026,.008),.03)
    b=ss(.03,.27,ax); w=smax(np.abs(z-(.300+.18*b-.05*b*b+.02*np.sin(ax*9)))-(.0115-.0065*b),np.abs(y+.012+.11*b*b)-(.075-.045*b),.012); w=smax(w,ax-.262,.01); w=w+.0022*np.sin((y+.35*ax)*190)*ss(.09,.13,ax)
    return smin(d,w,.022)
def mal_(c,n):
    x,y,z=c; a=abs(x)
    if y>.232: return C_('d8a02c','.25')
    if y>.158: return C_('17503c','.12')
    if y>.146: return C_('f2eee2','.2')
    if a>.05: return C_('2f5a9a','.15') if (-.10<y+.11*(a/.27)**2+.03<-.035 and a<.16) else(C_('6a5a4c','.25') if (y*40+a*20)%1<.18 or a>.215 else C_('a8947a','.25'))
    if y<-.135: return C_('f2eee2','.2')
    return C_('7a3a26','.2') if y>.075 else(C_('e0d6c2','.2') if z<.282 else C_('8f7a64','.22'))
flesh(p,mallard,(-.28,-.20,.225),(.28,.29,.50),.0066,C_('a8947a','.25'),9000,mfn=mal_); [ball(p,(s*.0235,.214,.340),.0055,'PLAIN_0c0806_.05_0',10) for s in(-1,1)]
# ---- a thimble, with a posy in it
p=K('fig15'); foot(p,WDL); SV='PLAIN_c4c6ca_.24_1'
def thm(u,v):
    a=u*2*pi; r=.052+.018*v; r+=0 if v<.10 or v>.72 else -.0024*max(0,1-math.hypot(((u*26+.5*(int((v-.10)/.0775)%2))%1-.5)*2,(((v-.10)/.0775)%1-.5)*2)*1.05); r+=.0024*math.exp(-((v-.80)/.012)**2)+.0024*math.exp(-((v-.90)/.012)**2)+.004*ss(.95,.985,v); r+=.0012*math.sin(a*18)*math.exp(-((v-.85)/.022)**2); return(r*math.cos(a),r*math.sin(a),.078+.125*v)
p.grid(thm,130,52,SV,closed_u=True); p.lathe([(.0735,.203),(.071,.206),(.066,.203),(.060,.16),(.054,.09)],SV,48,cap=False); p.lathe([(.052,.078),(.048,.0765),(0,.0765)],SV,30); p.lathe([(.064,.188),(0,.194)],'PLAIN_2c2018_.95_0',26)
for i in range(11):
    a=i*2.4; r=.012+.038*(i/11)**.5; h=.30+.05*R(-1,1)-.6*r; b=V((r*math.cos(a)*.6,r*math.sin(a)*.6,.186)); e=V((r*2.0*math.cos(a),r*2.0*math.sin(a),h)); string(p,[tuple(b),tuple(b.lerp(e,.5)+V((0,0,.02))),tuple(e)],.0022,'PLAIN_5a7a3a_.6_0',5); n_=(e-b).normalized(); q_=n_.to_track_quat('Z','Y')
    for k in range(5):
        c_=k*2*pi/5; f_=e+q_@V((.0125*math.cos(c_),.0125*math.sin(c_),.001)); p.grid(lambda u,v:tuple(f_+q_@V(((v-.5)*.021*math.cos(c_)-(u-.5)*.017*math.sin(pi*v)**.6*math.sin(c_),(v-.5)*.021*math.sin(c_)+(u-.5)*.017*math.sin(pi*v)**.6*math.cos(c_),.006*(v-.3)**2*4))),4,5,C_(('6a4ab0','8a62c8','5a3c9c')[i%3],'.55')); p.grid(lambda u,v:tuple(f_+q_@V(((v-.5)*.021*math.cos(c_)-(u-.5)*.017*math.sin(pi*v)**.6*math.sin(c_),(v-.5)*.021*math.sin(c_)+(u-.5)*.017*math.sin(pi*v)**.6*math.cos(c_),.006*(v-.3)**2*4-.0008))),4,5,C_('4a3488','.6'),flip=True)
    ball(p,tuple(e+n_*.002),.0042,C_('f0c83a','.5'),8)
for i in range(7): a=i*.9+.4; p.grid(lambda u,v:(lambda r:(r*math.cos(a)-(u-.5)*.034*math.sin(pi*min(1,v*1.02))**.7*math.sin(a),r*math.sin(a)+(u-.5)*.034*math.sin(pi*min(1,v*1.02))**.7*math.cos(a),.205+.030*math.sin(v*2.6)-.018*v+.006*abs(u-.5)*2))(.030+.075*v),6,8,'PLAIN_4a7038_.55_0'); p.grid(lambda u,v:(lambda r:(r*math.cos(a)-(u-.5)*.034*math.sin(pi*min(1,v*1.02))**.7*math.sin(a),r*math.sin(a)+(u-.5)*.034*math.sin(pi*min(1,v*1.02))**.7*math.cos(a),.204+.030*math.sin(v*2.6)-.018*v+.006*abs(u-.5)*2))(.030+.075*v),6,8,'PLAIN_3a5a2c_.6_0',flip=True)
# ---- a wren, sitting. She has not been asked
p=K('fig16'); foot(p,WD); p.lathe([(0,.076),(.050,.078),(.085,.100),(.100,.130)],'coir#6a5638',26)
for i in range(120):
    a=R(0,2*pi); l=R(.7,1.7); r=.093+R(-.016,.012); z=.096+R(0,.062); w=R(-.018,.018); string(p,[((r+R(-.008,.012))*math.cos(a+l*k/3),(r+R(-.008,.012))*math.sin(a+l*k/3),z+w*(k/3-.5)+.004*math.sin(k*2+i)) for k in range(4)],R(.0016,.0034),('coir#8a7048','hemp#b89c68','wood#6a4c30','PLAIN_7a8a4a_.8_0')[(i*7)%11%4],4)
def wren(x,y,z):
    ax=np.abs(x); d=ell(x,y,z,(0,.0,.190),(.064,.080,.058)); d=smin(d,ell(x,y,z,(0,-.062,.238),(.040,.042,.038)),.03); d=smin(d,rc(x,y,z,(0,-.098,.236),(0,-.136,.230),.010,.0022),.008); q=rc(x,y,z,(0,.066,.212),(0,.098,.300),.026,.016); q=smax(q,np.abs(y-.066-.36*(z-.212))-.008,.006); d=smin(d,q,.016); w=ell(ax,y,z,(.052,.024,.192),(.020,.062,.036)); return smin(d,w,.006)+.0011*np.sin(y*230+z*120)
def wr_(c,n):
    x,y,z=c
    if y<-.100: return C_('3a2a1c','.4')
    if y<-.045 and .243<z<.254 and abs(x)>.012: return C_('ecdcbc','.8')
    if n[2]<-.1 or(y<-.03 and z<.222): return C_('cbb08a','.85')
    return C_('4a3120','.85') if ((y*1.0+z*.6)*62)%1<.30 and y>-.03 else C_('7e5632','.85')
flesh(p,wren,(-.09,-.15,.128),(.09,.13,.335),.0054,C_('7e5632','.85'),8000,mfn=wr_); [ball(p,(s*.031,-.082,.246),.0062,'PLAIN_0a0705_.04_0',10) for s in(-1,1)]
for s in(-1,1): string(p,[(s*.010,-.05,.150),(s*.035,-.095,.142),(s*.052,-.120,.150)],.0022,'PLAIN_5a7a3a_.6_0',4)
# ---- an egg in a cup, four minutes
p=K('fig17'); foot(p,WDL); CH=C_('f4f0e6','.10'); BL=C_('2f5a9a','.12')
p.lathe([(0,.076),(.050,.077),(.054,.082),(.040,.092),(.018,.106),(.016,.122),(.030,.138),(.050,.160),(.058,.190),(.060,.205),(.057,.207),(.053,.200),(.046,.170),(.024,.146),(0,.142)],CH,44); [p.lathe([(r+.0006,z-.0025),(r+.0012,z),(r+.0006,z+.0025)],BL,44,cap=False) for r,z in((.0590,.196),(.0533,.0825),(.0565,.183))]
for i in range(12): a=i*pi/6; ball(p,(.0545*math.cos(a),.0545*math.sin(a),.172),.0040,BL,8,(1,1,1.3))
eg=lambda v:(.049*math.sin(pi*v)**.86*(1.05-.13*v),.146+.128*v); nE=14
p.grid(lambda u,v:(lambda q:(q[0]*math.cos(u*2*pi),q[0]*math.sin(u*2*pi),q[1]+(0 if v<.97 else .0035*abs(math.sin(u*2*pi*7.5+math.sin(u*31)))) ))(eg(.10+.70*v)),46,nE,C_('d9a57c','.45'),closed_u=True)
r1,z1=eg(.80); p.lathe([(r1,z1),(r1-.0022,z1+.0004),(r1-.004,z1-.003)],C_('fbf7ee','.5'),46,cap=False); p.lathe([(r1-.003,z1-.003),(.022,z1-.002),(.020,z1-.004)],C_('fdfbf4','.25'),40,cap=False); p.lathe([(.0215,z1-.004),(.018,z1-.001),(0,z1+.0008)],'PLAIN_f0a01c_.08_0',32)
string(p,[(.016,-.016,z1-.002),(.030,-.030,z1+.0006),(.040,-.038,z1-.018),(.046,-.043,z1-.045)],.0042,'PLAIN_f0a01c_.08_0',8)
with p.at(.004,.006,z1+.030,rx=-.42,ry=.30): p.box((0,0,0),(.024,.022,.105),'PLAIN_d8a860_.85_0',.003,2); p.box((0,0,0),(.0265,.0245,.085),'PLAIN_9a5e28_.85_0',.003,2); p.box((.0,-.002,-.046),(.0245,.0225,.016),'PLAIN_f0a01c_.1_0',.004,2)
with p.at(-.058,-.0525,.0245): p.lathe([(0,0),(.020,.002),(.027,.010),(.026,.011),(.018,.004),(0,.003)],SV,22); p.tube([(.026,0,.010),(.050,0,.018),(.105,0,.012)],.0036,SV,8,smoothn=3)
with p.at(.050,.036,.0265): p.lathe([(eg(.80+.02*k)[0]*1.0,.024-(eg(.80+.02*k)[1]-eg(.80)[1])) for k in range(11)],C_('d9a57c','.45'),30,cap=False); p.lathe([(eg(.80+.02*k)[0]*.93,.0245-(eg(.80+.02*k)[1]-eg(.80)[1])) for k in range(11)],C_('fbf7ee','.4'),30,cap=False)

for q in PARTS: q.build()
if arg('look'):
    from PIL import Image; T='/tmp/claude-0/s/694743953794/scratchpad/'; Q=[]; only=[a for a in sys.argv if a.startswith('only=')]; only=only[0][5:].split(',') if only else None
    for i,q in enumerate(PARTS):
        if only and not any(q.name[2:].startswith(o) for o in only): continue
        o=q.obj; d=max(o.dimensions); render(T+f'dk{i}.jpg',(i*6+d*.55,-d*1.45,d*.95+o.dimensions.z*.2),(i*6,0,o.dimensions.z*.45),40,(400,320),10); Q.append(Image.open(T+f'dk{i}.jpg'))
    n=5; W=Image.new('RGB',(min(n,len(Q))*400,-(-len(Q)//n)*320))
    for i,m in enumerate(Q): W.paste(m,(i%n*400,i//n*320))
    W.save(T+'dk.jpg',quality=88); print('RENDERED',len(Q))
else: bake_ao([p.obj for p in PARTS],24,.6); export('washkit')
