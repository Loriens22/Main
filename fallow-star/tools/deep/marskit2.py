"""Things for a birthday, and other errands in the far rooms of the House under Mars: a card, a brick, what rolls away, parts for an old car, seven candles, a wish. And what BADGER may wear on the bonnet (fig6..fig11). Metres, origin on the floor. Each part is K_<name>."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../blender'))
from bigkit import *
from sculpt import noise,ss,seg
random.seed(31); PARTS=[]
DK='darkmetal'; ST='steel'; RB='rubber'; BS='brass#e0b860'; BO='brass#a87a3a'; IV='PLAIN_e8e0cc_.55_0'; PAP='PLAIN_ece2c8_.8_0'; SIL='PLAIN_c4c8cc_.18_1'; WD='wood#8a5c38'; WDK='wood#4a2e1c'
C_=lambda h,r=.6:f'PLAIN_{h}_{r}_0'
def K(n): CUR[0]=None; p=Part('K_'+n,origin=(len(PARTS)*6,0,0)); PARTS.append(p); return p
def word(p,t,c,w,h,face='y',m='DECAL_'):
    if face=='y': p.grid(lambda u,v:(c[0]+(u-.5)*w,c[1],c[2]+(v-.5)*h),2,1,m+t,uvfn=lambda u,v:(u,v))
    else: p.grid(lambda u,v:(c[0]+(u-.5)*w,c[1]+(v-.5)*h,c[2]),2,1,m+t,uvfn=lambda u,v:(u,v))
def two(p,fn,nu,nv,m,m2=None,t=.004): p.grid(fn,nu,nv,m); p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]-t))(fn(u,v)),nu,nv,m2 or m,flip=True)
def lay(p,f,c,w,h,t,o=.004,n=14): p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]+o))(f(c[0]+(u-.5)*w,c[1]+(v-.5)*h)),n,4,'DECAL_'+t,uvfn=lambda u,v:(u,v))
def ball(p,c,r,m,n=14,s=(1,1,1)): p.grid(lambda u,v:(c[0]+r*s[0]*math.cos((v-.5)*pi)*math.cos(u*2*pi),c[1]+r*s[1]*math.cos((v-.5)*pi)*math.sin(u*2*pi),c[2]+r*s[2]*math.sin((v-.5)*pi)),n,max(5,n//2),m,closed_u=True)
def bow(p,c,s,m):
    for d in(-1,1):
        L_=[(0,0,0),(d*.5,.10,.42),(d*1.05,.02,.36),(d*1.10,-.08,.02),(d*.5,-.04,-.06),(0,0,0)]; Q=[V(c)+V(q)*s for q in L_]
        def f(u,v,Q=Q): i=min(4,int(u*5)); k=u*5-i; e=k*k*(3-2*k); q=Q[i].lerp(Q[i+1],e); return tuple(q+V((0,(v-.5)*s*.42*(.35+.65*math.sin(max(.02,u)*pi)),0)))
        p.grid(f,22,3,m); p.grid(f,22,3,m,flip=True); g=lambda u,v,d=d:tuple(V(c)+V((d*(.10+.75*u)*s,(v-.5)*s*.36+.18*s*u,(-.05-.62*u+.12*math.sin(u*5+d))*s))); p.grid(g,12,3,m); p.grid(g,12,3,m,flip=True)
    p.lathe([(0,-.16*s),(.15*s,-.12*s),(.18*s,0),(.15*s,.12*s),(0,.16*s)],m,14,c=c)
nn=lambda c,f,s:noise(np.array([c[0]*1.]),np.array([c[1]*1.]),np.array([c[2]*1.]),f,s)[0]
def foot(p,m=BO): p.box((0,0,.012),(.16,.13,.024),m,.006,2); [p.cyl((sx*.058,sy*.045,.026),.008,.008,ST,6) for sx in(-1,1) for sy in(-1,1)]; p.lathe([(.045,.024),(.030,.040),(.024,.06),(.034,.075),(0,.08)],m,20)

# ================================================================ errands
# ---- a visiting card, thick, deckled, with a corner turned down: it means that they called in person
p=K('card'); cw,ch=1.86,1.12
def crd(x,y): # it has a slight warp, and one corner folded up and over
    z=.030+.055*(x/cw)**2+.02*math.sin(y*2+x); k=(x/(cw/2)+y/(ch/2))-1.52; return(x-(k*.20 if k>0 else 0),y-(k*.20 if k>0 else 0),z+(min(k*.42,.10) if k>0 else 0))
dk=lambda t,s:.008*nz(t*9,s,0)
two(p,lambda u,v:crd((u-.5)*cw+dk(v*3,1)*(abs(u-.5)>.49),(v-.5)*ch+dk(u*4,5)*(abs(v-.5)>.49)),44,30,C_('f2ead6','.75'),t=.020)
for v,s in((0,-1),(1,1)): p.grid(lambda u,q,v=v:(lambda a:(a[0],a[1],a[2]-.020*q))(crd((u-.5)*cw,(v-.5)*ch)),44,1,C_('d8cba8','.9'),flip=s>0)
for u,s in((0,-1),(1,1)): p.grid(lambda v,q,u=u:(lambda a:(a[0],a[1],a[2]-.020*q))(crd((u-.5)*cw,(v-.5)*ch)),30,1,C_('d8cba8','.9'),flip=s<0)
lay(p,crd,(0,.13),1.16,.24,'AT HOME~'); lay(p,crd,(0,-.10),.88,.125,'THURSDAYS~'); lay(p,crd,(0,-.40),1.0,.085,'P.T.O.~')
Q=[(-.86,-.49),(.86,-.49),(.86,.30),(.70,.49),(-.86,.49),(-.86,-.49)]; [p.tube([(lambda a:(a[0],a[1],a[2]+.003))(crd(a[0]+(b[0]-a[0])*i/14,a[1]+(b[1]-a[1])*i/14)) for i in range(15)],.0045,BO,4,cap=False) for a,b in zip(Q,Q[1:])]
# ---- a small o
p=K('brick'); s=1.5; p.box((0,0,s/2),(s,s,s),'slip#e2c690',.06,3)
for i,(rx,rz,hue) in enumerate(((0,0,'c23a30'),(0,pi/2,'3a6a9a'),(0,pi,'e0a832'),(0,-pi/2,'4a8a4e'))):
    with p.at(0,0,s/2,rz=rz):
        for a,b in(((-.60,-.60),(.60,-.60)),((.60,-.60),(.60,.60)),((.60,.60),(-.60,.60)),((-.60,.60),(-.60,-.60))): p.box(((a[0]+b[0])/2,-s/2-.018,(a[1]+b[1])/2),(abs(b[0]-a[0])+.09,.05,abs(b[1]-a[1])+.09 if a[1]==b[1] else 1.108),f'paint#{hue}',.012,2)
        p.torus((0,-s/2-.012,-.02),.30,.095,f'paint#{hue}',40,10,'y')
with p.at(0,0,s+.012): p.torus((0,0,0),.36,.085,'paint#c23a30',40,10); [p.box((x,y,0),(w,h,.04),'paint#3a6a9a',.01,2) for x,y,w,h in((0,.60,1.29,.08),(0,-.60,1.29,.08),(.60,0,.08,1.118),(-.60,0,.08,1.118))]
# ---- the twelfth man: a drummer, tin, painted by hand and by somebody who minded
p=K('drummer'); p.lathe([(0,0),(.36,0),(.38,.02),(.37,.07),(.30,.09),(0,.095)],'paint#3f6a42',36)
def man(x,y,z): ax=np.abs(x); d=rc(ax,y,z,(.085,.01,.10),(.075,.02,.80),.075,.085); d=smin(d,ell(ax,y,z,(.095,-.05,.125),(.062,.115,.05)),.03); d=smin(d,ell(x,y,z,(0,.02,.98),(.17,.125,.22)),.04); d=smin(d,ell(x,y,z,(0,.01,1.22),(.20,.13,.17)),.06); d=smin(d,rc(ax,y,z,(.205,.0,1.28),(.265,-.05,1.04),.062,.050),.03); d=smin(d,rc(ax,y,z,(.265,-.05,1.04),(.175,-.26,1.02),.050,.040),.02); d=smin(d,ell(ax,y,z,(.165,-.285,1.02),(.042,.046,.040)),.015); d=smin(d,rc(x,y,z,(0,0,1.34),(0,-.005,1.44),.055,.055),.02); return smin(d,ell(x,y,z,(0,-.01,1.535),(.105,.112,.125)),.02)
def mpaint(c,n):
    x,y,z=c; ax=abs(x)
    if z<.30 and y<.14: return 'PLAIN_16161a_.15_0'
    if z<.80: return 'paint#e8e4da'
    if z>1.40: return C_('8a3a1c','.4') if y>.055 or (z>1.60) else C_('e9b492','.32')
    if abs(y+.285)<.06 and ax>.12 and ax<.22 and z<1.08: return C_('e9b492','.32')
    if ax<.028 and y<-.03: return 'paint#e8e4da'
    if z<.86: return 'PLAIN_16161a_.2_0'
    return 'paint#b82c26'
flesh(p,man,(-.36,-.36,.04),(.36,.20,1.72),.016,'paint#b82c26',14000,mfn=mpaint)
p.lathe([(.112,1.60),(.128,1.62),(.122,1.66),(.118,1.86),(.128,1.90),(.0,1.92)],'PLAIN_16161a_.3_0',26); p.torus((0,0,1.625),.126,.012,BS,26,6); p.lathe([(0,1.92),(.022,1.93),(.040,1.99),(.028,2.06),(0,2.08)],C_('e8e4da','.7'),12,c=(0,-.09,0)); p.lathe([(0,0),(.040,0),(.030,.014),(0,.018)],BS,12,'y',c=(0,-.128,1.77),rot=None)
for s in(-1,1): ball(p,(s*.038,-.115,1.555),.0115,'PLAIN_100a08_.1_0',8); ball(p,(s*.058,-.098,1.505),.020,C_('d8705c','.35'),8,(1,.35,.8)); p.tube([(s*.022,-.121,1.582),(s*.040,-.117,1.590),(s*.056,-.106,1.582)],.004,C_('4a2414','.5'),4); p.lathe([(0,.0),(.075,.0),(.060,.022),(0,.030)],BS,16,c=(s*.222,0,1.325)); [p.tube([(s*(.205+.012*i),-.045+.018*i,1.318),(s*(.222+.012*i),-.055+.02*i,1.268)],.006,BS,4) for i in range(6)]
p.tube([(-.034,-.116,1.488),(0,-.124,1.480),(.034,-.116,1.488)],.0055,C_('a83a34','.4'),5); ball(p,(0,-.130,1.527),.018,C_('e9b492','.32'),8); [ball(p,(0,-.128-.004*i,1.02+.055*i),.011,BS,8) for i in range(6)]
p.tube([(.115,-.12,1.30),(.0,-.15,1.12),(-.10,-.20,.96)],.016,C_('f0ece2','.5'),6,smoothn=3)
with p.at(-.02,-.34,.83,rx=-.24):
    p.lathe([(0,-.135),(.176,-.135),(.176,.135),(0,.135)],'paint#2f4f86',36); [p.torus((0,0,z),.180,.018,'paint#e0a832',36,8) for z in(-.125,.125)]; [p.lathe([(0,z),(.165,z),(.165,z+s*.008),(0,z+s*.010)],C_('f0e8d4','.6'),30) for z,s in((.137,1),(-.137,-1))]; [p.tube([(.181*math.cos(a),.181*math.sin(a),.11),(.181*math.cos(a+.2),.181*math.sin(a+.2),-.11)],.006,C_('f0ece2','.6'),4) for a in[i*2*pi/14 for i in range(14)]]; [p.tube([(.181*math.cos(a+.45),.181*math.sin(a+.45),.11),(.181*math.cos(a+.2),.181*math.sin(a+.2),-.11)],.006,C_('f0ece2','.6'),4) for a in[i*2*pi/14 for i in range(14)]]
for s in(-1,1): p.tube([(s*.185,-.27,1.03),(s*.07,-.40,1.00)],.010,'wood#caa06a',6); ball(p,(s*.066,-.405,.999),.018,'wood#caa06a',8)
# ---- what rolls away: a marble, a tooth, a sixpence
p=K('gone0'); ball(p,(0,0,.42),.42,'GLASS_clear',40)
for i in range(3): p.grid(lambda u,v,i=i:(lambda a,r,z:(r*math.cos(a),r*math.sin(a),.42+z))(i*2.094+u*2.6-1.3+(v-.5)*.5,(.04+.21*v)*math.sin(max(.03,min(.97,u))*pi)**.7,(u-.5)*.60),26,5,'PLAIN_%s_.3_0'%['c8342a','e8b030','2f6aa8'][i]); p.grid(lambda u,v,i=i:(lambda a,r,z:(r*math.cos(a),r*math.sin(a),.42+z))(i*2.094+u*2.6-1.3+(v-.5)*.5,(.04+.21*v)*math.sin(max(.03,min(.97,u))*pi)**.7,(u-.5)*.60),26,5,'PLAIN_%s_.3_0'%['c8342a','e8b030','2f6aa8'][i],flip=True)
for i in range(9): a,b,r=R(0,6.28),R(-.9,.9),R(.15,.34); ball(p,(r*math.cos(a)*math.cos(b),r*math.sin(a)*math.cos(b),.42+r*math.sin(b)),R(.008,.02),'PLAIN_ffffff_.05_0',8)
p=K('gone1') # a milk tooth: a crown with four small hills, hardly any root, and a brown line where it held on
def tth(x,y,z): d=ell(x,y,z,(0,0,.30),(.27,.24,.23)); [None]; q=ell(np.abs(x),np.abs(y),z,(.125,.11,.435),(.105,.095,.085)); d=smin(d,q,.09); d=smin(d,rc(x,y,z,(0,0,.24),(0,0,.12),.215,.19),.05); d=smax(d,-ell(x,y,z,(0,0,.575),(.035,.20,.09)),.06); d=smax(d,-ell(x,y,z,(0,0,.575),(.20,.03,.085)),.06); d=smax(d,-ell(x,y,z,(0,0,.02),(.13,.115,.10)),.04); return smax(d,.02+.03*np.sin(np.arctan2(y,x)*4)-z,.02)
flesh(p,tth,(-.36,-.33,.0),(.36,.33,.64),.0135,'PLAIN_f4efe2_.12_0',11000,mfn=lambda c,n:C_('c87a68','.5') if c[2]<.085+.03*nn(c,9,3) else C_('ddcfa8','.35') if c[2]<.16+.03*nn(c,8,4) else 'PLAIN_f6f1e6_.10_0')
p=K('gone2')
with p.at(0,0,.045,rx=.04):
    p.lathe([(0,-.030),(.47,-.030),(.495,-.018),(.495,.018),(.47,.030),(.455,.020),(0,.020)],SIL,72); [p.box((.496*math.cos(a),.496*math.sin(a),0),(.008,.018,.050),SIL,0,rot=(0,0,a)) for a in[i*2*pi/90 for i in range(90)]]
    word(p,'SIX~',(0,.12,.0225),.62,.24,'z'); word(p,'PENCE~',(0,-.08,.0225),.62,.20,'z'); p.torus((0,0,.021),.40,.006,SIL,60,5); [ball(p,(.36*math.cos(a),.36*math.sin(a),.020),.012,SIL,8,(1,1,.6)) for a in np.linspace(pi*1.12,pi*1.88,9)]; p.tube([(-.20,-.24,.022),(-.10,-.28,.028),(0,-.27,.022),(.10,-.28,.028),(.20,-.24,.022)],.012,SIL,6,smoothn=3); p.torus((0,.30,.021),.05,.014,SIL,18,6)
# ---- half a biscuit. NICE is a make
p=K('biscuit'); BI='PLAIN_d8a860_.85_0'; BD='PLAIN_b87c3c_.9_0'
def bis(x,y,z):
    d=np.maximum(np.maximum(np.abs(x)-1.02,np.abs(y)-.68),np.abs(z-.13)-.085); e=np.minimum(np.abs(np.abs(x)-1.02),9); sc=.045*np.cos(x*2*np.pi/.255); sd=.045*np.cos(y*2*np.pi/.226); d=np.maximum(np.maximum(np.abs(x)-1.02-sd,np.abs(y)-.68-sc),np.abs(z-.13)-.090)
    d=smax(d,-(np.hypot(((x+.128)%.255)-.128,((y+.0)%.226)-.113)*0+9),.01); br=x-.30-.14*np.sin(y*3+1)-.05*np.sin(y*11)-.045*noise(x,y,z,9,4); d=smax(d,br,.02); bx=(x+.55)**2+(y-.72)**2; d=smax(d,.055-bx**.5*.18-.0,.01); return d+.010*noise(x,y,z,16,8)*(np.abs(z-.13)<.2)
flesh(p,bis,(-1.16,-.82,.0),(.60,.82,.27),.026,BI,16000,mfn=lambda c,n:C_('ead2a0','.95') if c[0]>.30+.14*math.sin(c[1]*3+1)+.05*math.sin(c[1]*11)-.07 else BD if n[2]<-.5 or nn(c,5,2)>.34 else BI)
[p.lathe([(0,.0),(.022,.0),(.020,.012),(0,.012)],C_('6a4018','.95'),8,c=(x,y,.212)) for x in np.arange(-.88,.2,.27) for y in(-.42,.42)]; word(p,'NICE~',(-.42,0,.2235),1.02,.42,'z'); [ball(p,(R(.34,.95),R(-.6,.6),.025),R(.015,.055),BI if i%2 else C_('ead2a0','.95'),7,(1,R(.7,1.2),R(.6,.9))) for i in range(22)]
for i in range(60): p.box((R(-1.0,.25),R(-.62,.62),.219),(R(.012,.024),)*3,'PLAIN_ffffff_.2_0',0,rot=(R(0,3),R(0,3),R(0,3)))
# ---- a library book, nine years late
p=K('book'); w,h,t=1.05,1.45,.26
with p.at(0,0,.0):
    p.box((0,0,.018),(w,h,.030),'linen#a83c34',.010,2); p.box((0,0,t-.018),(w,h,.030),'linen#a83c34',.010,2); p.grid(lambda u,v:(-w/2-.045*math.sin(u*pi),(v-.5)*h,.003+u*(t-.006)),10,6,'linen#8a2c28'); p.grid(lambda u,v:(-w/2-.045*math.sin(u*pi)+.02,(v-.5)*h,.003+u*(t-.006)),10,6,'linen#8a2c28',flip=True)
    for i in range(14): z=.036+i*(t-.072)/13; p.box((.02+R(-.006,.006),R(-.004,.004),z),(w-.08,h-.06,(t-.072)/14),C_('efe4c8' if i%2 else 'e2d4b0','.95'),0)
    word(p,'A FIRST BOOK OF HOLES',(.02,.36,t-.0015),.90,.13,'z'); word(p,'E. WREN',(.02,-.52,t-.0015),.50,.085,'z')
    [p.torus((.02,-.06,t-.002),r,.010,'PLAIN_d8a838_.3_1',36,5) for r in(.27,.20,.13)]; p.lathe([(0,t-.0025),(.10,t-.0025),(.10,t-.001),(0,t-.0008)],'PLAIN_0a0806_.95_0',24,c=(.02,-.06,0)); [p.tube([(sx*.44+.02,-.66,t-.001),(sx*.44+.02,.66,t-.001)],.004,'PLAIN_d8a838_.3_1',4) for sx in(-1,1)]; [p.tube([(-.42,sy*.66,t-.001),(.46,sy*.66,t-.001)],.004,'PLAIN_d8a838_.3_1',4) for sy in(-1,1)]
    p.grid(lambda u,v:(.10+(u-.5)*.075,.66+.30*v,t*.55-.05*v**2),2,8,'felt#d8b040'); p.grid(lambda u,v:(.10+(u-.5)*.075,.66+.30*v,t*.55-.05*v**2-.003),2,8,'felt#d8b040',flip=True); p.box((-.40,.50,t+.0),(.18,.24,.004),IV,.001); word(p,'622.2~',(-.40,.52,t+.003),.17,.06,'z'); word(p,'WRE~',(-.40,.46,t+.003),.13,.05,'z')
# ---- a birthday candle, twisted, lit; and the packet they come in
def cndl(p,c,hue,lit=1,h=2.3,r=.105):
    def f(u,v): a=u*2*pi; q=a+v*9; k=r*(1+.16*math.cos(q*3)); return(c[0]+k*math.cos(a),c[1]+k*math.sin(a),c[2]+.24+v*h)
    p.grid(f,36,60,C_('f2ece0','.35'),closed_u=True,cut=True,mfn=lambda u,v:C_(hue,'.35') if math.cos((u*2*pi+v*9)*3)<-.1 else C_('f4eee2','.35')); p.lathe([(0,h+.262),(.06,h+.262),(r*.98,h+.236)],C_('f4eee2','.3'),24,c=c); p.tube([(c[0],c[1],c[2]+h+.25),(c[0]+.004,c[1],c[2]+h+.33),(c[0]+.018,c[1],c[2]+h+.38)],.011,C_('1a1410','.9'),6)
    [p.tube([(c[0]+r*1.02*math.cos(a),c[1]+r*1.02*math.sin(a),c[2]+h+.25),(c[0]+r*1.18*math.cos(a),c[1]+r*1.18*math.sin(a),c[2]+h+.12),(c[0]+r*1.2*math.cos(a+.1),c[1]+r*1.2*math.sin(a+.1),c[2]+h-.05-.12*(i%2))],.017,C_('f4eee2','.25'),6,smoothn=3) for i,a in enumerate((.4,2.2,3.9))]
p=K('candle'); cndl(p,(0,0,0),'d8505a'); p.lathe([(0,2.60),(.045,2.63),(.075,2.70),(.070,2.79),(.035,2.92),(.010,3.03),(0,3.06)],'EMIT_ffb850_7',16,c=(.012,0,0)); p.lathe([(0,2.60),(.026,2.62),(.030,2.66),(0,2.70)],'EMIT_6a8aff_2',10,c=(.012,0,0)); p.lathe([(0,.0),(.03,.06),(.05,.16),(.17,.20),(.19,.25),(.13,.30),(.115,.27),(0,.26)],C_('f0c8d0','.4'),18)
for i in range(10): a=i*2*pi/10; ball(p,(.165*math.cos(a),.165*math.sin(a),.225),.040,C_('f6dce0','.4'),8,(1,1,.6))
p=K('candles'); p.box((0,0,.17),(2.7,1.12,.30),C_('d8505a','.6'),.012,2); p.box((0,0,.17),(2.72,.40,.305),C_('f4eee2','.7'),.004); word(p,'BIRTHDAY~',(0,.02,.3245),1.5,.24,'z'); word(p,'SEVEN LEFT~',(0,-.42,.3225),1.1,.13,'z'); word(p,'ASSORTED',(0,.42,.3225),1.1,.13,'z')
for i in range(7): x=1.35+.0; y=-.45+.15*i; q=.18+.24*((i*5)%7)/7; p.lathe([(0,.0),(.055,.0),(.055,q),(0,q+.01)],C_(['d8505a','e8b030','3a7ab0','5a9a5a','9a5aa0','e08030','4a9aa0'][i],'.35'),12,'x',c=(x,y,.17)); p.tube([(x+q,y,.17),(x+q+.07,y,.18)],.008,C_('1a1410','.9'),5)
# ---- a wish, that went up the chimney and stopped on a ledge
p=K('wish'); WW,WH_=1.70,1.20
def wsh(x,y): u=x/WW; return(x*(1-.03*u*u),y,.12+.34*max(0,u+.18)**2+.24*max(0,-u-.24)**1.7*2+.030*math.sin(y*6+x*4)+.10*max(0,abs(y)/WH_*2-.62)**2)
def wm(u,v):
    e=min(u,1-u,v,1-v)*6; k=.32*(nz(u*7,v*7,1)+.5); return 'PLAIN_14100e_.98_0' if e<k*.42 else C_('8a5a34','.95') if e<k*.85 else C_('f0e6cc','.9')
def wf(u,v): # the edge has burnt back, not evenly
    e=lambda a,s:.030*(nz(a*8,s,0)+.6)
    uu=min(1-e(v,3),max(e(v,7),u)); vv=min(1-e(u,11),max(e(u,17),v)); return wsh((uu-.5)*WW,(vv-.5)*WH_)
p.grid(wf,46,34,'x',cut=True,mfn=wm); p.grid(lambda u,v:(lambda q:(q[0],q[1],q[2]-.006))(wf(u,v)),46,34,'x',flip=True,cut=True,mfn=wm)
for i in range(7): y=.40-.135*i; p.tube([(lambda q:(q[0],q[1],q[2]+.003))(wsh(-.70+1.4*k/22,y-.055)) for k in range(23)],.0022,C_('7a9ac0','.9'),3,cap=False)
for i,(t,w,h) in enumerate((('PLEASE~',.62,.13),('I AM SEVEN ON THURSDAY~',1.40,.125),('MAY I HAVE A CAR~',1.10,.125),('A REAL ONE~',.74,.125),('ONE WITH SOMEBODY IN IT~',1.36,.125))): lay(p,wsh,(-.70+w/2+.02,.385-.135*(i if i<4 else 4.0)),w,h,t,.006,18)
# ---- three parcels for the round
for k,(hue,d) in enumerate((('b8905a',(1.1,.8,.62)),('a87c4a',(.72,.72,.95)),('c29a66',(1.35,.55,.40)))):
    p=K('parcel'+str(k)); X,Y,Z=d; p.box((0,0,Z/2),d,f'PLAIN_{hue}_.85_0',.03,3)
    for s in(-1,1): p.poly([(0,0),(.001,0),(0,.001)],f'PLAIN_{hue}_.9_0',.001) if 0 else p.grid(lambda u,v,s=s:(s*(X/2+.008),(u-.5)*(Y-.04)*(1-v),Z*.98-v*Z*.62),6,4,f'PLAIN_{hue}_.95_0',flip=s<0)
    for a in(-.18,.22): p.tube([(X*a,-Y/2-.008,.0),(X*a+.01,-Y/2-.010,Z*.5),(X*a,-Y/2-.008,Z),(X*a,0,Z+.010),(X*a,Y/2+.008,Z),(X*a,Y/2+.008,0)],.011,C_('d8c8a0','.95'),6)
    p.tube([(-X/2-.012,Y*.05,0),(-X/2-.012,Y*.05,Z),(0,Y*.05,Z+.014),(X/2+.012,Y*.05,Z),(X/2+.012,Y*.05,0)],.011,C_('d8c8a0','.95'),6); bow(p,(X*.22,Y*.05,Z+.04),.13,C_('d8c8a0','.95')); p.box((-X*.02,-Y*.22,Z+.006),(X*.44,Y*.30,.004),IV,.001,rot=(0,0,.06)); word(p,['THIMBLE COTTAGE~','THE BOOT~','LAST LAMP BUT ONE~'][k],(-X*.02,-Y*.22,Z+.010),X*.42,Y*.15,'z'); p.box((X*.38,Y*.32,Z+.004),(.13,.16,.004),C_('2f6a5a','.6'),0); [p.torus((X*.30,Y*.28,Z+.007),r,.004,C_('2a2430','.9'),20,4) for r in(.05,.075)]
# ---- the baton: cork, and white, and worn where the thumb goes
p=K('baton')
with p.at(0,0,.10,ry=.06): p.lathe([(0,-.62),(.05,-.61),(.085,-.55),(.092,-.47),(.070,-.36),(.038,-.28),(.020,-.24)],'PLAIN_b8885a_.95_0',26,'x'); [ball(p,(R(-.58,-.34),.080*math.cos(a),.080*math.sin(a)),R(.006,.014),C_('6a4426','.95'),6) for a in[R(0,6.28) for _ in range(26)]]; p.lathe([(.020,-.26),(.016,.3),(.008,1.0),(0,1.01)],C_('f4f0e4','.3'),14,'x'); p.torus((-.245,0,0),.026,.006,BS,18,6,'x')
# ---- parts for an old car: a wheel, a lamp, a horn
p=K('wheel')
with p.at(0,0,.52,rz=.3):
    p.lathe([(.27,-.17),(.43,-.18),(.50,-.14),(.515,0),(.50,.14),(.43,.18),(.27,.17)],RB,44,'y',cap=False); [p.box((.512*math.cos(a),s*.075,.512*math.sin(a)),(.035,.13,.06),RB,.008,1,rot=(0,-a,s*.35)) for i in range(26) for s in(-1,1) for a in[i*2*pi/26+(.12 if s>0 else 0)]]
    p.lathe([(.05,-.10),(.10,-.12),(.27,-.13),(.30,-.17),(.285,-.18),(.255,-.14),(.09,-.135),(.05,-.12)],'paint#d8b070',36,'y',cap=False); p.lathe([(.27,-.17),(.285,0),(.27,.17)],'paint#d8b070',36,'y',cap=False); p.lathe([(.27,.17),(.24,.05),(.05,.04)],'paint#d8b070',36,'y',cap=False); p.lathe([(0,-.17),(.07,-.165),(.085,-.13),(.085,-.10)],SIL,22,'y'); [p.cyl((.15*math.cos(a),-.142,.15*math.sin(a)),.018,.03,ST,6,'y') for a in[i*2*pi/5 for i in range(5)]]; word(p,'MOLE',(0,-.176,0),.11,.040)
p=K('eye')
with p.at(0,0,.30,rx=.0): p.lathe([(0,.30),(.10,.28),(.20,.18),(.255,.04),(.27,-.02),(.285,-.05),(.285,-.09),(.26,-.105)],'paint#4a3630',36,'y',cap=False); p.lathe([(.255,-.075),(.275,-.095),(.275,-.115),(.25,-.120)],SIL,36,'y',cap=False); p.lathe([(.255,-.07),(.18,.06),(.06,.14),(0,.15)],SIL,30,'y',cap=False); ball(p,(0,.05,0),.045,'EMIT_ffe6b0_3',12); p.lathe([(0,-.135),(.12,-.128),(.25,-.095)],'GLASS_clear',34,'y',cap=False); p.tube([(0,.29,0),(0,.40,-.04),(.05,.48,-.16),(.02,.55,-.27)],.022,RB,8,smoothn=4); p.lathe([(.022,0),(.035,.02),(.035,.08),(0,.09)],BS,12,'y',c=(.02,.55,-.27)); p.cyl((0,.02,-.27),.035,.06,ST,10)
for s in(-1,1): p.box((s*.16,.04,.015),(.05,.26,.03),ST,.006,2)
p=K('horn')
with p.at(0,0,.21,rz=.25): p.lathe([(.022,-.30),(.028,.0),(.050,.24),(.095,.40),(.190,.52),(.215,.55),(.205,.555)],BS,36,'x',cap=False); p.lathe([(.016,-.30),(.022,.0),(.044,.24),(.089,.40),(.184,.525),(.205,.555)],BO,36,'x',cap=False); p.torus((.552,0,0),.210,.009,BS,40,6,'x'); p.torus((-.10,.13,0),.13,.026,BS,36,10,rot=(0,0,0)) ; p.lathe([(.158*math.sin(t_)**.86*(1+.02*math.cos(t_)),-.505-.158*math.cos(t_)) for t_ in np.linspace(0,2.72,18)]+[(.036,-.325),(.030,-.30)],'rubber',36,'x'); [p.torus((x,0,0),.032,.008,BO,20,6,'x') for x in(-.30,-.02,.22)]; p.box((.02,0,-.12),(.10,.06,.18),DK,.012,2); p.box((.02,0,-.20),(.26,.16,.02),DK,.006)
# ---- to wrap it in: a roll, a reel, a tag
p=K('paper')
def star(u,v): return 'PLAIN_2f5a94_.35_0' if (int(u*18)+int(v*22))%3 else 'PLAIN_e8c050_.3_0'
p.lathe([(.235,-1.25),(.235,1.25)],'PLAIN_2f5a94_.35_0',44,'x',c=(0,0,.24),cap=False)
for i in range(110):
    a=R(0,6.28); x=R(-1.2,1.2); r=R(.018,.034); q=V((x,.2365*math.cos(a),.24+.2365*math.sin(a))); T=V((1,0,0)); U=V((0,-math.sin(a),math.cos(a))); N=T.cross(U); k0=R(0,2); vs=[p.bm.verts.new(p.stack[-1]@(q+N*(.0015 if N.dot(V((0,math.cos(a),math.sin(a))))>0 else -.0015)+T*(r*(1 if j%2==0 else .42)*math.cos(k0+j*pi/5))+U*(r*(1 if j%2==0 else .42)*math.sin(k0+j*pi/5)))) for j in range(10)]; fc=p.bm.faces.new(vs if N.dot(V((0,math.cos(a),math.sin(a))))>0 else vs[::-1]); fc.material_index=p.mi('PLAIN_f0c850_.25_1')
p.lathe([(.10,-1.29),(.10,1.29)],'PLAIN_b8905a_.9_0',26,'x',c=(0,0,.24),cap=False); p.lathe([(.09,-1.29),(.09,1.29)],'PLAIN_a07a48_.95_0',26,'x',c=(0,0,.24),cap=False)
for s in(-1,1): p.lathe([(.09,s*1.29),(.10,s*1.29)],'PLAIN_b8905a_.9_0',26,'x',c=(0,0,.24),cap=False); [p.torus((s*1.25,0,.24),r,.0055,C_('e8e4da','.8'),40,4,'x') for r in np.linspace(.108,.230,9)]
two(p,lambda u,v:((v-.5)*2.5,-.10-.62*u,.24-.235*math.cos(.4*(1-u))*(1-.0)+.0+.05*u*math.sin(v*9)*u+.10*u**3),16,24,'PLAIN_2f5a94_.35_0',C_('e8e4da','.8'),t=.004); p.tube([(-.62,.0,.482),(-.62,-.24,.24),(-.62,0,.0),(-.62,.24,.24),(-.62,0,.482)],.012,'rubber#c8483a',6,smoothn=5,cap=False)
p=K('ribbon')
with p.at(0,0,.40,rz=.35):
    [p.lathe([(.05,y-.02),(.40,y-.02),(.40,y+.02),(.05,y+.02)],'PLAIN_d8c49a_.85_0',40,'y',cap=True) for y in(-.24,.24)]; p.lathe([(.05,-.24),(.05,.24)],'PLAIN_d8c49a_.85_0',24,'y',cap=False); p.lathe([(.31,-.215),(.325,-.20),(.325,.20),(.31,.215)],'PLAIN_c22c44_.28_0',44,'y',cap=False); [p.torus((0,y,0),.326,.003,'PLAIN_e06a78_.3_0',44,4,'y') for y in(-.17,.17)]; word(p,'SATIN~',(0,-.2615,.17),.42,.10); word(p,'9 YDS~',(0,-.2615,-.20),.36,.085)
    for s in(-1,1): p.grid(lambda u,v,s=s:(.325*math.sin(u*1.4)+(.22*max(0,u-.3)),(v-.5)*.40,-.325*math.cos(u*1.4)*(1 if u<.5 else 1)-.0+.0),12,3,'PLAIN_c22c44_.28_0',flip=s>0) if s>0 else None
two(p,lambda u,v:(.16+1.15*u,-.05+(v-.5)*.38*(1-.0)-.25*u+.16*math.sin(u*5),.030+.10*abs(math.sin(u*7))*(1-u*.6)),40,4,'PLAIN_c22c44_.28_0','PLAIN_a82840_.4_0',t=.005)
p=K('tag'); tg=lambda x,y:(x,y,.03+.03*x*x+.02*math.sin(y*4)); two(p,lambda u,v:tg(-.72+1.44*u,(v-.5)*.80*(1-.75*max(0,.18-u)/.18)),30,14,C_('f0e4c4','.85'),t=.010); lay(p,tg,(.10,.20),.95,.16,'MANY HAPPY RETURNS~'); lay(p,tg,(.10,.0),.70,.13,'LOVE FROM~'); lay(p,tg,(.10,-.20),1.05,.15,'ALL OF US~'); p.torus((-.58,0,.050),.060,.016,BS,22,8); p.tube([(-.58,0,.05),(-.72,.06,.12),(-.92,.02,.05),(-1.05,.12,.025),(-1.16,.02,.02)],.014,'PLAIN_c22c44_.28_0',6,smoothn=4); p.tube([(-.58,0,.05),(-.74,-.06,.10),(-.96,-.08,.04),(-1.08,-.18,.025)],.014,'PLAIN_c22c44_.28_0',6,smoothn=4)
# ---- three bulbs to plant, and what comes of them
for k in range(3):
    p=K('bulb'+str(k)); h=[.62,.52,.70][k]; r=[.30,.34,.24][k]
    def blb(u,v,h=h,r=r,k=k): a=u*2*pi; q=max(.0,math.sin(min(1,v*1.02)*pi)**.75)*(1-.35*v)*1.35 if v<.98 else .05; e=1+.05*math.cos(a*7+k)*math.sin(v*pi)+.05*nz(math.cos(a)*2,math.sin(a)*2,v*3+k); return(r*q*e*math.cos(a),r*q*e*math.sin(a),.02+h*v)
    p.grid(blb,48,22,C_('a8683a','.55'),closed_u=True,cut=True,mfn=lambda u,v,k=k:[C_('a86436','.5'),C_('8a4a5a','.45'),C_('c89a5a','.55')][k] if math.cos(u*2*pi*7+k)>-.55 else C_('6a3a22','.8')); [p.tube([(.05*math.cos(a),.05*math.sin(a),.05),(.16*math.cos(a),.16*math.sin(a),.012),(R(.2,.34)*math.cos(a+.3),R(.2,.34)*math.sin(a+.3),.010)],.008,C_('e0cfa8','.9'),4,smoothn=3) for a in[R(0,6.28) for _ in range(16)]]
    [p.grid(lambda u,v,a=a,h=h:(lambda t:((.05+.07*u+.03*math.sin(v*4))*math.cos(a+(v-.5)*(1.1-u*.8))*(1-u*.5),(.05+.07*u)*math.sin(a+(v-.5)*(1.1-u*.8))*(1-u*.5),h*.92+.34*u))(0),8,6,C_('a8c870','.5')) for a in(.3,2.5,4.4)]; [p.grid(lambda u,v,a=a,h=h:((.05+.07*u+.03*math.sin(v*4))*math.cos(a+(v-.5)*(1.1-u*.8))*(1-u*.5),(.05+.07*u)*math.sin(a+(v-.5)*(1.1-u*.8))*(1-u*.5),h*.92+.34*u),8,6,C_('a8c870','.5'),flip=True) for a in(.3,2.5,4.4)]
    p=K('bloom'+str(k)); H=[7.5,6.2,8.4][k]; hue=[('ffd070','ff9a40'),('ffb0c8','f06a8a'),('b8d8ff','7aa8f0')][k]; st=[(0,0,0),(.10,.05,H*.4),(.35,.0,H*.8),(.70,-.05,H)] ; p.tube(st,.10,C_('4a7a44','.55'),9,smoothn=6)
    for j in range(5):
        a=j*1.257+.4; Lf=H*(.55+.1*(j%3))
        def leaf_(u,v,a=a,Lf=Lf): w=.34*math.sin(min(.98,u*.94+.06)*pi)**.8; r_=.10+Lf*.42*u+.3*u*u; z=Lf*.95*u-Lf*.50*u**3.; o=(v-.5)*2; return(r_*math.cos(a)-o*w*math.sin(a),r_*math.sin(a)+o*w*math.cos(a),.02+z+.10*o*o)
        p.grid(leaf_,18,4,'EMIT_2c4a26_.10' if 0 else C_('5a8a50','.5')); p.grid(leaf_,18,4,C_('4a7a44','.55'),flip=True)
    with p.at(.70,-.05,H,ry=[.9,2.6,.35][k]):
        for ring,(n,rr,op) in enumerate(((6,1.25,.95),(6,1.0,.62))):
            for j in range(n):
                a=(j+ring*.5)*2*pi/n
                def pet(u,v,a=a,rr=rr,op=op): w=.46*rr*math.sin(min(.97,u*.86+.10)*pi)**.7; r_=.10+rr*math.sin(u*1.35*op+.05); z=rr*1.05*(1-math.cos(u*1.5))*(1.15-op)*1.6+.55*u*(1-op*.6)*rr; o=(v-.5)*2; return((r_)*math.cos(a)-o*w*math.sin(a),(r_)*math.sin(a)+o*w*math.cos(a),z+.10*o*o*rr)
                p.grid(pet,12,6,f'EMIT_{hue[ring]}_1.1'); p.grid(pet,12,6,f'EMIT_{hue[1]}_.7',flip=True)
        ball(p,(0,0,.16),.20,'EMIT_fff0c0_3',14); [p.tube([(0,0,.15),(.20*math.cos(a),.20*math.sin(a),.55),(.30*math.cos(a),.30*math.sin(a),.85)],.016,'EMIT_fff0c0_1.6',5,smoothn=3) for a in[i*2*pi/9 for i in range(9)]]; [ball(p,(.30*math.cos(a),.30*math.sin(a),.87),.045,'EMIT_ffd890_2.4',8) for a in[i*2*pi/9 for i in range(9)]]

# ================================================================ what the post asks for
# ---- a bottle, laid down in some year that nobody can read any more, and got up again
p=K('wine'); BG='PLAIN_12261a_.10_0'; br=.205
prof=[(0,-.66),(.10,-.655),(.165,-.665),(.195,-.655),(br,-.62),(br,.10),(br*.985,.20),(br*.86,.30),(br*.62,.385),(br*.42,.455),(.071,.53),(.066,.66),(.066,.72),(.084,.725),(.088,.75),(.084,.775),(.070,.78)]
with p.at(0,0,br+.035,rx=.5):
    p.lathe(prof,BG,40,axis='x',cap=False); p.lathe([(.070,.60),(.0715,.62),(.0715,.70),(.0895,.722),(.0925,.75),(.0885,.782),(.062,.80),(0,.804)],'PLAIN_5c1620_.38_0',28,axis='x') # wax, run a little
    for a,l in((.4,.09),(1.5,.05),(2.7,.13),(4.1,.07),(5.2,.11)): p.tube([(.60-l*t,(.0745+.0035*math.sin(t*pi))*math.cos(a+.1*t),(.0745+.0035*math.sin(t*pi))*math.sin(a+.1*t)) for t in(0,.4,.75,1)],.0095,'PLAIN_5c1620_.38_0',7,smoothn=3)
    lab=lambda u,v,r=br+.003,h=.30,w=2.2:(-.13+(u-.5)*.40+.004*math.sin(v*31)*(abs(u-.5)>.45),r*math.cos(pi/2+(v-.5)*w),r*math.sin(pi/2+(v-.5)*w))
    p.grid(lambda u,v:lab(1-u,v),20,30,PAP); p.grid(lambda u,v:lab(1-(.06+u*.88),.05+v*.90,br+.0036),16,24,C_('d8c698','.85'))
    for vv,t,h in((.66,'BIN 41~',.24),(.46,'NOT TO BE MOVED~',.10),(.30,'(MOVED)~',.10)): p.grid(lambda u,v:lab(.10+.80*(1-u) if 0 else .10+.80*u,vv+(v-.5)*h,br+.0055),14,4,'DECAL_'+t,uvfn=lambda u,v:(u,v),flip=True)
    # nine years of dust on the side that was up, with four finger marks in it
    dm=lambda u,v: nz((-.60+u*.84)*9,v*8,8)+.55*math.sin(v*pi)-.25 if not any((u-ux)**2*9+(v-vy)**2*1.4<.0042 for ux,vy in((.70,.24),(.78,.23),(.86,.25),(.94,.30))) and not(.29<u<.83 and .03<v<.97) else -1
    def du(u,v):
        x=-.60+u*.84; a=pi/2+(v-.5)*2.5; r=br+(.0015+.0045*max(0,nz(x*22,a*7,3)+.35) if dm(u,v)>0 else -.010); return(x,r*math.cos(a),r*math.sin(a))
    fm=lambda u,v:'felt#8d8778' if dm(u,v)>-.25 else BG
    p.grid(du,60,34,'x',cut=True,mfn=fm,flip=True)
for x,w in((-.44,.40),(.05,.40)): # what it lies on
    p.box((x,0,.045),(.10,w+.10,.05),WD,.008,2); [p.box((x,s*(w/2+.0),.10),(.09,.09,.09),WDK,.010,2,rot=(s*.5,0,0)) for s in(-1,1)]
# ---- a shilling, for the meter, and what is on the back of it one cannot say, it has always come down heads
p=K('shilling'); cr=.46; ct=.075; SV='PLAIN_c9c4b6_.24_1'; n_=120
def head(x,y): # somebody, looking left, as they do
    e=lambda cx,cy,rx,ry,a=0:(lambda dx,dy:math.hypot((dx*math.cos(a)+dy*math.sin(a))/rx,(-dx*math.sin(a)+dy*math.cos(a))/ry)-1)(x-cx,y-cy)
    k=lambda a,b,s=.18:(lambda h:b+(a-b)*h-s*h*(1-h))(max(0,min(1,.5+.5*(b-a)/s)))
    d=k(e(.02,.09,.165,.180),e(-.055,-.02,.115,.150,.2)); d=k(d,e(-.172,.030,.030,.060,-.45),.30); d=k(d,e(-.115,-.135,.060,.048),.25); d=k(d,e(.045,-.17,.085,.16,.25),.22); d=k(d,e(.03,-.285,.215,.085),.25); b=e(.155,.045,.055,.045); d=k(d,b,.12)
    h=max(0,min(1,-d*1.7)); h=math.sqrt(h)*.030; 
    if h>0: h+=.0035*math.sin((x*2+y)*95)*max(0,1-abs(e(.05,.14,.17,.13))*1.6)*(y>.04) ; h-=.010*math.exp(-((x+.118)**2+(y-.052)**2)/.00035); h+=.006*math.exp(-((x-.015)**2/.0009+(y-.02)**2/.0022)); h-=.006*math.exp(-((x+.145)**2/.002+(y+.075)**2/.00006))
    return h
def coin(u,v): r=(cr-.045)*u; a=v*2*pi; return(r*math.cos(a),r*math.sin(a),ct*.5-.010+head(r*math.cos(a),r*math.sin(a)))
with p.at(0,0,ct*.5+.075,ry=.17,rz=.5):
    p.grid(coin,64,110,SV,closed_u=False,smooth=True); p.lathe([(cr-.045,ct*.5-.010),(cr-.036,ct*.5+.002),(cr-.012,ct*.5+.002),(cr,ct*.5-.010),(cr,-ct*.5+.010),(cr-.012,-ct*.5),(0,-ct*.5)],SV,n_)
    for i in range(n_): a=i*2*pi/n_; p.box(((cr+.002)*math.cos(a),(cr+.002)*math.sin(a),0),(.008,.011,ct-.022),SV,0,1,rot=(0,0,a))
    for i in range(64): a=i*2*pi/64; ball(p,((cr-.062)*math.cos(a),(cr-.062)*math.sin(a),ct*.5-.008),.0085,SV,6)
p.box((-.34,.05,.055),(.20,.26,.11),WDK,.012,2,rot=(0,0,.4)) # it lies propped on a chip of wood
# ---- a soap dish, and the soap: it says LILY, and there is a hair on it
p=K('dish'); CE='slip#dfe8e6'
def dsh(u,v,o=0): a=u*2*pi; rx,ry=.62,.43; q=v; wv=1+.030*math.cos(a*12)*q**4; r=q*wv; return(rx*r*math.cos(a),ry*r*math.sin(a),.050+o+.150*q**3.2+.010*(math.cos(q*3)*0))
p.grid(lambda u,v:dsh(u,v),72,18,CE,closed_u=True); p.grid(lambda u,v:dsh(u,v,-.026),72,18,CE,closed_u=True,flip=True); p.grid(lambda u,v:(lambda q:(q[0]*(1+.012*math.sin(v*pi)),q[1]*(1+.012*math.sin(v*pi)),q[2]-.026*v))(dsh(u,1)),72,4,CE,closed_u=True,flip=True); p.lathe([(.26,0),(.29,.004),(.30,.030),(.27,.045)],CE,40)
for x in(-.24,-.12,0,.12,.24): p.tube([(x,-.20*math.sqrt(max(0,1-(x/.42)**2)),.066),(x,0,.074),(x,.20*math.sqrt(max(0,1-(x/.42)**2)),.066)],.016,CE,8,smoothn=4)
SO='PLAIN_e9c4c0_.34_0'; sp=lambda c,e:math.copysign(abs(c)**e,c)
def soap(u,v): a=u*2*pi; b=(v-.5)*pi; cx=.365*sp(math.cos(b),.55)*sp(math.cos(a),.8); cy=.215*sp(math.cos(b),.55)*sp(math.sin(a),.8); z=.088*sp(math.sin(b),.7); return(cx,cy,.180+z-.020*max(0,1-(cx/.27)**2-(cy/.14)**2)*(z>0))
with p.at(.01,0,0,rz=.12): p.grid(soap,56,30,SO,closed_u=True); word(p,'LILY',(0,0,.2525),.34,.145,'z'); p.tube([(-.30,-.10,.250),(-.16,.05,.262),(-.02,.12,.258),(.10,.08,.262),(.16,-.03,.260),(.27,-.06,.252),(.37,-.14,.18),(.41,-.20,.13)],.0035,'PLAIN_2a1c14_.5_0',5,smoothn=5)
[ball(p,(x,y,.20*((x/.62)**2+(y/.43)**2)**1.6*.75+.055+r),r,'GLASS_dff2ff',12) for x,y,r in((-.44,.12,.034),(-.40,.19,.022),(-.475,.05,.020),(.42,.16,.028),(.46,.10,.018),(-.36,.235,.013))]
# ---- a handbell; there is a name cast round it, and it has been polished until the name went
p=K('bell'); bz=.030
p.lathe([(.265,bz),(.300,bz-.012),(.312,bz+.004),(.304,bz+.030),(.262,bz+.095),(.225,bz+.175),(.204,bz+.265),(.190,bz+.345),(.168,bz+.395),(.120,bz+.428),(.062,bz+.440),(.050,bz+.455)],BS,48); p.lathe([(.265,bz),(.240,bz+.060),(.205,bz+.170),(.182,bz+.300),(.150,bz+.375),(0,bz+.405)],BO,40)
for z,r in((.118,.2525),(.135,.2445),(.300,.1995),(.315,.1975)): p.torus((0,0,bz+z),r,.0052,BS,48,6)
[p.box(((.2325-(i%2)*.0)*math.cos(i*2*pi/26),.2325*math.sin(i*2*pi/26),bz+.205-.02),(.010,.020+(i%3)*.012,.036),BS,.003,1,rot=(0,-.22,i*2*pi/26)) for i in range(26)]
p.tube([(0,0,bz+.40),(.03,0,bz+.25),(.085,0,bz+.10)],.012,ST,8,smoothn=3); ball(p,(.098,0,bz+.060),.046,ST,16)
p.lathe([(.040,bz+.450),(.046,bz+.470),(.034,bz+.485),(.030,bz+.500),(.046,bz+.560),(.058,bz+.640),(.054,bz+.720),(.038,bz+.790),(.030,bz+.812),(.044,bz+.830),(.050,bz+.855),(.040,bz+.882),(0,bz+.892)],'soap#6a2a1c',28); p.torus((0,0,bz+.503),.034,.006,BS,24,6)
bow(p,(0,-.060,bz+.50),.15,C_('b8322a','.7'))
# ---- notices, enamelled, on two feet. One is for people who come in and one is for people who go on
def sign(n,t,col,ink,small):
    p=K(n); w,h=1.04,.50; z0=.42
    def pl(u,v,o=0): x=(u-.5)*w; z=(v-.5)*h; k=min(1,(1-max(abs(u-.5)*2,abs(v-.5)*2))*7); return(x,-.022*k*(2-k)-o,z0+z)
    with p.at(0,0,0,rx=.0):
        p.grid(lambda u,v:pl(u,v),52,26,col); p.box((0,.012,z0),(w,.022,h),'PLAIN_1c1e22_.4_0',.004,1)
        for sx in(-1,1): p.box((sx*w/2,-.004,z0),(.026,.044,h+.026),'darkmetal',.006,2); p.tube([(sx*.36,.02,z0-h/2-.01),(sx*.36,.02,.08),(sx*.36,-.02,.018),(sx*.36,-.18,.016)],.015,'darkmetal',8,smoothn=4); p.tube([(sx*.36,.02,.10),(sx*.36,.07,.03),(sx*.36,.20,.016)],.015,'darkmetal',8,smoothn=4); ball(p,(sx*.36,-.18,.020),.022,BS,10); ball(p,(sx*.36,.20,.020),.022,BS,10)
        for sz in(-1,1): p.box((0,-.004,z0+sz*h/2),(w+.026,.044,.026),'darkmetal',.006,2)
        for sx in(-1,1):
            for sz in(-1,1): p.cyl((sx*(w/2-.055),-.020,z0+sz*(h/2-.055)),.013,.014,BS,10,axis='y')
        word(p,t+ink,(0,-.0265,z0+.045),.84,.235); word(p,small+ink,(0,-.0265,z0-.135),.70,.075)
        for cx,cz,r in((.36,-.17,.045),(-.42,.12,.030),(-.20,-.20,.018)): # where it has been knocked, down to the iron
            p.poly([(cx+r*(.75+.35*nz(i*1.3,cx*9,cz))*math.cos(-i*2*pi/11),cz+z0+r*(.75+.35*nz(i*1.3,cx*9,cz))*math.sin(-i*2*pi/11)) for i in range(11)],'PLAIN_3a2018_.8_0',.004,axis='y') if 0 else p.lathe([(0,-.0262),(r*.8,-.0262),(r,-.0240)],'PLAIN_3a2018_.8_0',9,axis='y',c=(cx,0,cz+z0))
sign('wipe','WIPE','PLAIN_1f3f78_.16_0','','YOUR FEET. THANK YOU'); sign('quiet','QUIET','PLAIN_efe9d8_.18_0','~','THIS MEANS THE BOOKS ALSO~')
# ================================================================ for the bonnet: fig6 .. fig11
# 6 a tin drummer (the small one)
p=K('fig6'); foot(p,'paint#3f6a42'); k=.30
def mini(x,y,z): return man(x/k,y/k,(z-.055)/k)*k
flesh(p,mini,(-.11,-.11,.078),(.11,.065,.575),.0062,'paint#b82c26',6500,mfn=lambda c,n:mpaint((c[0]/k,c[1]/k,(c[2]-.055)/k),n))
with p.at(0,0,.055): p.lathe([(.034,.480),(.0384,.486),(.036,.50),(.0354,.558),(.0384,.57),(0,.576)],'PLAIN_16161a_.3_0',20); p.torus((0,0,.4875),.0380,.004,BS,20,5); p.lathe([(0,.576),(.007,.58),(.012,.597),(.008,.618),(0,.624)],C_('e8e4da','.7'),10,c=(0,-.027,0)); [ball(p,(s*.0115,-.0345,.4665),.0036,'PLAIN_100a08_.1_0',7) for s in(-1,1)]; p.tube([(-.010,-.0350,.446),(0,-.0372,.4435),(.010,-.0350,.446)],.0018,C_('a83a34','.4'),4)
with p.at(-.006,-.102,.304,rx=-.24): p.lathe([(0,-.040),(.053,-.040),(.053,.040),(0,.040)],'paint#2f4f86',28); [p.torus((0,0,z),.054,.0055,'paint#e0a832',28,6) for z in(-.0375,.0375)]; p.lathe([(0,.0405),(.050,.0405),(.050,.042),(0,.043)],C_('f0e8d4','.6'),24); [p.tube([(.0545*math.cos(a+q),.0545*math.sin(a+q),.033),(.0545*math.cos(a+.22),.0545*math.sin(a+.22),-.033)],.0020,C_('f0ece2','.6'),4) for a in[i*2*pi/12 for i in range(12)] for q in(0,.44)]
[p.tube([(s*.0555,-.081,.364),(s*.020,-.120,.355)],.0032,'wood#caa06a',5) for s in(-1,1)]; [ball(p,(s*.019,-.1215,.3547),.0060,'wood#caa06a',7) for s in(-1,1)]
# 7 a white knight, two along and one across
p=K('fig7'); foot(p,WDK); p.lathe([(0,.074),(.072,.074),(.078,.084),(.076,.100),(.060,.108),(.056,.120),(.064,.128),(.048,.142),(0,.145)],'slip#efe6d0',36); p.lathe([(0,.0735),(.070,.0735),(.070,.076)],'felt#3a6a44',30)
def knight(x,y,z): ax=np.abs(x); d=rc(x,y,z,(0,.030,.165),(0,.022,.290),.054,.046); d=smin(d,rc(x,y,z,(0,.0,.345),(0,-.105,.262),.050,.027),.035); d=smin(d,ell(x,y,z,(0,-.108,.254),(.028,.030,.024)),.015); d=smin(d,rc(ax,y,z,(.022,.020,.375),(.030,.022,.425),.016,.003),.010); d=smin(d,ell(ax,y,z,(.034,-.030,.335),(.016,.026,.014)),.010); m=ell(x,y,z,(0,.062,.285),(.017,.030,.110)); d=smin(d,m+.004*np.sin(z*150),.012); d=smax(d,-ell(ax,y,z,(.020,-.130,.258),(.008,.007,.007)),.005); d=smax(d,-ell(x,y,z,(0,-.122,.236),(.04,.034,.0035)),.003); d=smax(d,-(np.abs(z-.300+.35*(y-.0))-.0020-.0*x)*np.where((ax>.026)&(y>-.02)&(y<.04),1,-9)-.0,.002) if 0 else d; return smax(d,.138-z,.008)
flesh(p,knight,(-.085,-.165,.13),(.085,.12,.45),.0058,'slip#efe6d0',7000); [ball(p,(s*.044,-.036,.340),.0085,'PLAIN_100a08_.05_0',10) for s in(-1,1)]; [p.tube([(s*.050,.030,.20+.03*i),(s*.052,.046,.21+.03*i),(s*.030,.080,.215+.03*i)],.0024,C_('b8a888','.6'),4,smoothn=3) for s in(-1,1) for i in range(5)]; p.torus((0,.028,.150),.058,.005,'slip#efe6d0',34,6)
# 8 a snow globe with a house in it, and a light on
p=K('fig8'); foot(p,WDK); p.lathe([(0,.074),(.088,.074),(.094,.084),(.090,.100),(.072,.118),(.076,.126),(.064,.134),(0,.134)],WDK,40); word(p,'HOME~',(0,-.0915,.094),.07,.018); p.box((0,-.0905,.094),(.075,.002,.022),BS,0); ball(p,(0,0,.222),.108,'GLASS_clear',40); p.lathe([(0,.160),(.060,.158),(.088,.146),(.070,.134),(0,.133)],C_('f2f4f8','.9'),30)
p.box((0,.005,.186),(.054,.044,.050),C_('8a5a48','.8'),.002); p.poly([(-.036,0),(.036,0),(0,.034)],C_('a84a3a','.8'),.056,axis='y') if 0 else [p.box((s*.0165,.005,.2245),(.046,.054,.004),C_('f2f4f8','.9'),.001,rot=(0,s*.80,0)) for s in(-1,1)]; p.grid(lambda u,v:((u-.5)*.052*(1-v),-.0165,.210+.028*v),4,3,C_('8a5a48','.8')); p.grid(lambda u,v:((u-.5)*.052*(1-v),.0265,.210+.028*v),4,3,C_('8a5a48','.8'),flip=True); p.box((.016,.010,.243),(.009,.009,.030),C_('6a4438','.8'),.001); [p.box((x,-.0178,.190),(.012,.002,.015),'EMIT_ffd070_5',0) for x in(-.015,.015)]; p.box((0,-.0178,.175),(.011,.002,.024),C_('2f5a4a','.5'),0)
for x,y,h in((-.052,.022,.060),(.050,.032,.048),(-.042,-.034,.034)): [p.lathe([(0,.155+h*i/3+.020),(.020*(1-i*.24),.155+h*i/3),(0,.156+h*i/3)],C_('2f5a3a','.8'),9,c=(x,y,0)) for i in range(3)]; p.lathe([(0,.155+h+.0195),(.007,.155+h+.006),(0,.155+h+.006)],C_('f2f4f8','.9'),8,c=(x,y,0))
for i in range(70): a,b,r=R(0,6.28),R(-.5,1.45),.098*R(.3,1)**.4; q=(r*math.cos(a)*math.cos(b),r*math.sin(a)*math.cos(b),.222+r*math.sin(b)); ball(p,q,.0021,C_('ffffff','.8'),5) if q[2]>.17 else None
# 9 a brass bell, on a bracket, with a cord
p=K('fig9'); foot(p,BO); p.tube([(0,.045,.074),(0,.055,.20),(0,.040,.315),(0,-.010,.345)],.011,BO,10,smoothn=5); p.torus((0,-.010,.330),.013,.005,BO,16,6,'x')
with p.at(0,-.010,.315,rx=.10): p.lathe([(.006,.0),(.020,-.006),(.040,-.028),(.050,-.075),(.062,-.115),(.084,-.142),(.088,-.152),(.080,-.152)],BS,44,cap=False); p.lathe([(.0,-.010),(.034,-.030),(.044,-.075),(.056,-.115),(.080,-.152)],BO,44,cap=False); [p.torus((0,0,z),r,.0022,BS,44,5) for z,r in((-.074,.0505),(-.112,.0615),(-.032,.0425))]; p.tube([(0,0,-.02),(.004,.004,-.13)],.004,ST,6); ball(p,(.004,.004,-.145),.017,ST,12); p.tube([(.004,.004,-.158),(.012,-.006,-.19),(.004,.004,-.215)],.0045,'felt#8a2a2a',6,smoothn=3); p.lathe([(0,.0),(.008,.004),(.012,.03),(0,.032)],'felt#8a2a2a',8,c=(.004,.004,-.245))
# 10 a gnome. It asked to come
p=K('fig10'); foot(p,'paint#4a6a44')
def gno(x,y,z): ax=np.abs(x); d=ell(x,y,z,(0,.01,.165),(.066,.060,.075)); d=smin(d,ell(ax,y,z,(.032,-.020,.090),(.030,.048,.022)),.012); d=smin(d,ell(x,y,z,(0,-.005,.262),(.044,.044,.042)),.018); d=smin(d,rc(ax,y,z,(.060,.0,.205),(.076,-.040,.160),.022,.018),.014); d=smin(d,rc(ax,y,z,(.076,-.040,.160),(.040,-.072,.172),.018,.015),.010); br=ell(x,y,z,(0,-.044,.205),(.038,.024,.062)); d=smin(d,br+.0025*np.sin(x*200+np.sin(z*60)*2),.010); d=smin(d,ell(x,y,z,(0,-.052,.262),(.012,.014,.011)),.006); return smax(d,.072-z,.005)
flesh(p,gno,(-.115,-.115,.066),(.115,.085,.312),.0052,'paint#3a5a8a',8000,mfn=lambda c,n:C_('f4f0e6','.5') if (c[1]<-.040 and .145<c[2]<.250 and abs(c[0])<.040 and c[1]<-.040-.0) and not(c[2]<.190 and abs(c[0])>.028) else C_('3a2a20','.3') if c[2]<.108 else C_('e8a888','.3') if c[2]>.232 or (c[1]<-.056 and .150<c[2]<.195) else C_('c8a040','.3') if abs(c[2]-.140)<.008 else 'paint#3a5a8a')
p.lathe([(.050,.276),(.054,.284),(.040,.330),(.020,.385),(.006,.425),(0,.432)],'paint#c0342c',26,c=(0,.002,0),rot=None); [ball(p,(s*.016,-.0445,.279),.0042,'PLAIN_100a08_.05_0',8) for s in(-1,1)]; [ball(p,(s*.026,-.040,.264),.008,C_('d87a68','.3'),8,(1,.5,.8)) for s in(-1,1)]; p.box((0,-.052,.140),(.018,.006,.016),BS,.002); p.lathe([(0,.0),(.012,.0),(.014,.014),(.009,.022),(0,.022)],C_('5a3a22','.6'),12,c=(.016,-.082,.232)); p.tube([(.016,-.082,.236),(.010,-.066,.244),(.004,-.058,.248)],.0030,C_('2a1a10','.5'),5,smoothn=3)
# 11 a paper hat, that one is given and does not buy
p=K('fig11'); foot(p,BS); p.lathe([(0,.075),(.030,.078),(.012,.10),(.012,.13),(0,.131)],BS,18)
def hat(u,v): a=u*2*pi; r=.098*(1-v)+.003; return(r*math.cos(a),r*math.sin(a),.118+.27*v)
p.grid(hat,48,20,'x',closed_u=True,cut=True,mfn=lambda u,v:['PLAIN_d8404a_.5_0','PLAIN_f4ecd8_.5_0','PLAIN_3a7ab0_.5_0','PLAIN_f0c040_.5_0'][int(u*12+v*3)%4]); p.lathe([(.094,.119),(0,.121)],C_('f4ecd8','.8'),30)
for i in range(26): a=i*2*pi/26; ball(p,(.099*math.cos(a),.099*math.sin(a),.120),.0095,'felt#f4ecd8',7)
for i in range(34): a,b=R(0,6.28),R(-1.5,1.5); q=V((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))); p.tube([(0,0,.392),tuple(V((0,0,.392))+q*.034)],.0035,['felt#f0c040','felt#d8404a','felt#f4ecd8'][i%3],4)
[p.grid(lambda u,v,k=k:(lambda a,r,z:(r*math.sin(a),-r*math.cos(a),z))(k+(u-.5)*1.5,.098*(1-(.045+.105*v)/.27)+.0045,.163+.105*v),8,6,'DECAL_7~',uvfn=lambda u,v:(.5+(u-.5)*.36,v)) for k in(0,2.09,4.19)]

for q in PARTS: q.build()
if arg('look'):
    from PIL import Image; T='/tmp/claude-0/s/694743953794/scratchpad/'; Q=[]; only=[a for a in sys.argv if a.startswith('only=')]; only=only[0][5:].split(',') if only else None
    for i,q in enumerate(PARTS):
        if only and not any(q.name[2:].startswith(o) for o in only): continue
        o=q.obj; d=max(o.dimensions); render(T+f'dk{i}.jpg',(i*6+d*.55,-d*1.45,d*.95+o.dimensions.z*.2),(i*6,0,o.dimensions.z*.45),40,(400,320),10); Q.append(Image.open(T+f'dk{i}.jpg'))
    n=6; W=Image.new('RGB',(min(n,len(Q))*400,-(-len(Q)//n)*320))
    for i,m in enumerate(Q): W.paste(m,(i%n*400,i//n*320))
    W.save(T+'dk.jpg',quality=88); print('RENDERED',len(Q))
else: bake_ao([p.obj for p in PARTS],24,.6); export('marskit2')
