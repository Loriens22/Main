"""The washing on Jupiter. Everything hangs from z = 0 (the line) downwards, flat to the wind: x along the line, y through the cloth. Metres. +Y is the front."""
from bigkit import *
import bigkit; import math
pi=math.pi; LI='linen'; TH='linen#d8cfb8'; CMB=[0]
def sg(x,e): return math.copysign(abs(x)**e,x)
def smooth(a,b,x): t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
def folds(seed,amp=1.,lx=17.,top=30.): # how cloth hangs from where it is held: folds that open downwards
    def f(x,z): g=smooth(0,-top,z); return amp*(g*(1.9*nz(x/lx,z/140,seed)+.8*nz(x/(lx*.42),z/70,seed+3.1))+.5*nz(x/60,z/44,seed+7)+.25*(1-g)*math.sin(x*.9+seed))
    return f
def loft(p,rings,m,F,nu=56,mfn=None,inside=None,tile=None,e=.82,open_=False): # rings: (cx,cz,half width,half depth,lean) from the top down, eased between
    n=len(rings); 
    def R(v): t=v*(n-1); i=min(n-2,int(t)); k=t-i; q=lambda j,c:rings[max(0,min(n-1,j))][c]; return [.5*(2*q(i,c)+(q(i+1,c)-q(i-1,c))*k+(2*q(i-1,c)-5*q(i,c)+4*q(i+1,c)-q(i+2,c))*k*k+(3*q(i,c)-q(i-1,c)-3*q(i+1,c)+q(i+2,c))*k**3) for c in range(5)]
    def f(u,v,o=0.): cx,cz,w,b,l=R(v); a=2*pi*u; s=sg(math.cos(a),e)*(max(.05,w)+o); h=sg(math.sin(a),e)*(max(.05,b)+o); x=cx+s*math.cos(l); z=cz+s*math.sin(l); return(x,-h+F(x,z),z)
    nv=max(14,int(sum(math.dist(rings[i][:2],rings[i+1][:2]) for i in range(n-1))/3.4)); p.grid(f,nu,nv,m,closed_u=True,mfn=mfn,tile=tile,flip=True)
    if inside: p.grid(lambda u,v:f(u,v,-.7),nu,max(6,nv//2),inside,closed_u=True)
    f.R=R; return f
def hem(p,pts,r=.55,m=TH): p.tube(pts,r,m,6)
def stitch(p,f,n,m=TH,r=.16,L=.55): # f(t) -> point on the cloth, 0..1; n dashes
    for i in range(n): t=(i+.2)/n; a,b=V(f(t)),V(f(t+L/n)); c=(a+b)/2; p.tube([tuple(a),tuple(c+(c-V((c.x,c.y+.3,c.z)))*-.35),tuple(b)],r,m,4)
def button(p,c,r,m='oldbone#efe6d0',rot=0,back=False): # four holes, sewn through twice
    s=-1 if back else 1
    with p.at(c[0],c[1]+s*.5,c[2],rx=-pi/2*s,ry=0,rz=rot):
        p.lathe([(0,.30),(r*.55,.30),(r*.66,.52),(r*.90,.60),(r,.40),(r*.98,.05),(r*.8,-.10)],m,26,cap=False)
        for a in range(4): x,y=r*.24*math.cos(a*pi/2+pi/4),r*.24*math.sin(a*pi/2+pi/4); p.cyl((x,y,.31),r*.085,.04,'PLAIN_1a1612_.9_0',10)
        for a in(0,1): x,y=r*.24*math.cos(a*pi/2+pi/4),r*.24*math.sin(a*pi/2+pi/4); p.tube([(x,y,.28),(x*.5,y*.5,.52),(-x*.5,-y*.5,.52),(-x,-y,.28)],r*.05,TH,6)
def label(p,name,c,w,h,F,text,m='linen#f2ead4',back=False): # a sewn tape with writing on it
    s=-1 if back else 1; f=lambda u,v,o:(c[0]+(u-.5)*w*s,c[1]+F(c[0]+(u-.5)*w*s,c[2]+(v-.5)*h)+s*o,c[2]+(v-.5)*h)
    p.grid(lambda u,v:f(u,v,.45),14,4,m,flip=True); [stitch(p,lambda t,q=q:f(.03+.94*t,q,.55),16,'linen#7a2a20',.10) for q in(.08,.92)]
    for i,t in enumerate(text): d=P(f'DECAL_{t}~_{name}{i}'); hh=1/len(text); d.grid(lambda u,v:f(.05+.90*u,1-hh*(i+1)+hh*(.06+.88*v),.62),14,2,f'DECAL_{t}~',uvfn=lambda u,v:(u,v),flip=True)
W=lambda a,b,t:a+(b-a)*t
# ------------------------------------------------------------------ the shirt, hung by its tails, as one should
L('shirt'); p=P('SHIRT'); F=folds(1.7,1.,19); b=loft(p,[(0,0,60,3,0),(0,-14,61,7,0),(0,-60,57,11,0),(0,-110,60,13,0),(0,-146,64,12,0),(0,-162,50,10,0),(0,-172,24,8,0)],LI+'#e9ecef',F,72,inside=LI+'#c9ccd2')
fr=lambda x,z,o=.0:(x,None,z)
def face(x,z,o=0.,back=False): # the front skin of the body at x, z
    lo,hi=0.,1.
    for _ in range(18): m_=(lo+hi)/2; (lo,hi)=(m_,hi) if b.R(m_)[1]>z else (lo,m_)
    w,d=b.R(lo)[2:4]; c=min(.999,abs(x)/w)**(1/.82); s=math.sqrt(1-c*c)**.82; return(x,(-1 if back else 1)*(d*s+o)+F(x,z),z)
p.grid(lambda u,v:face((u-.5)*11,W(-4,-168,v),.9),6,56,LI+'#f4f5f6',flip=True); [hem(p,[face(s*5.5,W(-4,-168,i/40),.7) for i in range(41)],.28,LI+'#c5c9cf') for s in(-1,1)]; [stitch(p,lambda t,s=s:face(s*4.4,W(-5,-167,t),1.1),60,'linen#aeb6c4',.12) for s in(-1,1)]
[button(p,face(0,z,1.6),3.1,'PLAIN_dfe6ea_.18_0',.3*z) for z in(-20,-44,-68,-92,-116,-140,-160)]; [p.box((0,face(0,z,1.)[1],z+4.6),(.5,.25,4.0),'linen#aeb6c4') for z in(-20,-44,-68,-92,-116,-140)]
for s in(-1,1): # sleeves fall past the collar
    c=loft(p,[(s*50,-138,15,9,s*1.25),(s*64,-150,17,8.5,s*.75),(s*76,-172,16,7.5,s*.30),(s*82,-206,14,7,s*.10),(s*81,-246,12.5,6.5,0),(s*78,-268,12,6,0)],LI+'#e9ecef',F,40,inside=LI+'#c9ccd2'); k=loft(p,[(s*78,-266,12.8,7,0),(s*77.5,-275,13,7.4,0),(s*77,-284,12.8,7.2,0)],LI+'#f4f5f6',F,40,inside=LI+'#d5d8dc'); q=k(.75,.5); button(p,(q[0],q[1],q[2]),2.3,'PLAIN_dfe6ea_.18_0'); stitch(p,lambda t:k(t,.12,.2),46,'linen#aeb6c4',.12); stitch(p,lambda t:k(t,.90,.2),46,'linen#aeb6c4',.12); hem(p,[(s*(50+7*math.cos(a)),F(s*50,-140)+10.2*math.sin(a),-141+9*math.cos(a)*s*0-7*math.cos(a)) for a in [2*pi*i/30 for i in range(31)]],.35,LI+'#c5c9cf')
for v in(.02,.25,.5): hem(p,[b(i/60,v if v<.1 else 0,.3) for i in range(61)],.5,LI+'#c5c9cf') if v<.1 else None
st=lambda u,v,o=0.:((23+1.5*v+o)*math.cos(2*pi*u),(8.6+.8*v+o)*math.sin(2*pi*u)+F(0,-172),-170-11*v); p.grid(st,56,5,LI+'#f4f5f6',closed_u=True,flip=True); p.grid(lambda u,v:st(u,v,-.8),56,5,LI+'#d5d8dc',closed_u=True)
def wing(u,v): a=2*pi*(u*.86+.07)+pi/2; r=1+.10*v; lap=smooth(.86,1.,abs(2*u-1)); q=st(a/2/pi,1); return(q[0]*r*(1+.05*v)-0,(q[1]-F(0,-172))*(1+.34*v)+F(0,-172),-181.5+v*(15.5+7*lap)+1.2*math.sin(v*pi))
p.grid(wing,60,6,LI+'#f4f5f6'); p.grid(lambda u,v:tuple(V(wing(u,v))-V((0,0,0))),60,6,LI+'#d5d8dc',flip=True); hem(p,[wing(i/60,1) for i in range(61)],.45,LI+'#d9dde0'); stitch(p,lambda t:tuple(V(wing(t,.88))*1.004),60,'linen#aeb6c4',.11)
pk=lambda u,v,o=1.3:face(26+(u-.5)*30,W(-104,-136,v)-3.5*(1-abs(2*u-1))*(v if v>.9 else 0),o); p.grid(pk,16,14,LI+'#eef0f2',flip=True); [stitch(p,lambda t,g=g:g(t),n_,'linen#aeb6c4',.12) for g,n_ in((lambda t:pk(.03,t,1.6),18),(lambda t:pk(.97,t,1.6),18),(lambda t:pk(t,.97,1.6),16),(lambda t:pk(t,.10,1.6),16))]
def blot(u,v): r=(7.6*(1+.25*math.sin(5*u*2*pi)+.18*math.sin(9*u*2*pi+1)))*v; a=u*2*pi; return face(27+r*math.cos(a),-112+r*math.sin(a)*.9-(3.4 if v>0 else 3.4),1.42)
p.grid(blot,40,5,'linen#2a3a66',closed_u=True); label(p,'sh',(0,0,-150),15,6.5,lambda x,z:face(x,z,.2,True)[1],['WASH WITH','LIKE WORLDS'],back=True)
# ------------------------------------------------------------------ the other sock
L('sock'); p=P('SOCK'); F=folds(4.2,.7,13); KR='knit#a8382c'; KC='knit#e8dcc0'
rs=[(0,0,20,4,0),(0,-10,19,6,0),(0,-40,18.5,8,0),(1,-72,19,8.5,-.08),(5,-92,23,9,-.45),(20,-104,19,8.5,-1.02),(40,-111,16,8,-1.35),(58,-116,14.5,7,-1.45),(69,-119,10,5,-1.5),(73,-120,3,2,-1.5)]
def band(u,v): return KC if v<.075 or .12<v<.155 or .50<v<.63 and u>.18 and u<.99 and 0 or v>.86 else KR
sk=loft(p,rs,KR,F,60,mfn=lambda u,v:(None if (((u-.98 if u>.5 else u+.02)*60/7)**2+((v-.545)*60/4.2)**2)<1 else KC if (v<.075 or .12<v<.155 or v>.86 or (.475<v<.60 and (u<.27 or u>.80))) else KR),inside='knit#7c2a22',tile=20)
hem(p,[sk(i/60,0,.4) for i in range(61)],1.0,'knit#5a1f18'); [p.tube([sk(i/40,.012*k+.004,.35+.2*math.sin(k)) for i in range(41)],.35,'knit#5a1f18',5) for k in range(1,6)]
for i in range(26): # the hole in the heel, in the same place as its brother's
    a=2*pi*i/26; f_=lambda r:sk((.98+.02*0+7/60*math.cos(a)*r)%1,.545+4.2/60*math.sin(a)*r,.2); p.tube([f_(1.12),f_(.98),tuple(V(f_(.72))+V((R(-1,1),R(-1.4,1.4),R(-2.5,0))))],.32,KR if i%3 else KC,5,smoothn=4)
label(p,'so',(0,0,-26),17,7,lambda x,z:8.2+F(x,z),['LEFT'])
# ------------------------------------------------------------------ combinations, red flannel, with a trap door
L('johns'); p=P('JOHNS'); F=folds(7.7,.9,16); RD='felt#c23a2c'; RI='felt#7a241c'
b=loft(p,[(0,0,40,3,0),(0,-10,47,7,0),(0,-40,45,11,0),(0,-84,42,12,0),(0,-120,48,13,0),(0,-140,50,13,0),(0,-150,49,12,0)],RD,F,64,inside=RI,tile=20); p.grid(lambda u,v:tuple(V(b(u,1))*(1-v)+V((0,F(0,-154),-154))*v),64,4,RD,closed_u=True,tile=20,flip=True)
for s in(-1,1):
    l_=loft(p,[(s*25,-138,24.5,12.5,0),(s*27,-162,22,11.5,0),(s*30,-200,18.5,10,0),(s*32,-236,15,8.5,0),(s*32.5,-252,13,7.6,0)],RD,F,44,inside=RI,tile=20); c=loft(p,[(s*32.5,-250,12.4,7.4,0),(s*32.8,-258,12.0,7,0),(s*33,-267,12.8,7.4,0)],'knit#b8362a',F,44,inside=RI,tile=12); hem(p,[l_(i/40,1,.3) for i in range(41)],.5,RI)
    a_=loft(p,[(s*40,-8,13,7,s*1.15),(s*56,-22,13,7.4,s*.62),(s*66,-46,12.5,7,s*.25),(s*70,-78,11,6.6,s*.08),(s*70.5,-104,9.6,6,0)],RD,F,36,inside=RI,tile=20); loft(p,[(s*70.5,-102,9.2,5.8,0),(s*70.6,-110,8.8,5.6,0),(s*70.8,-117,9.6,6,0)],'knit#b8362a',F,36,inside=RI,tile=12)
def sf(x,z,o,back,R_=None):
    lo,hi=0.,1.
    for _ in range(18): m_=(lo+hi)/2; (lo,hi)=(m_,hi) if b.R(m_)[1]>z else (lo,m_)
    w,d=b.R(lo)[2:4]; c=min(.999,abs(x)/w)**(1/.82); return(x,(-1 if back else 1)*(d*math.sqrt(1-c*c)**.82+o)+F(x,z),z)
p.grid(lambda u,v:sf((u-.5)*9,W(-2,-128,v),.8,False),5,44,'felt#b23428',flip=True,tile=20); [button(p,sf(0,z,1.9,False),2.5,'oldbone#efe6d0',z) for z in(-14,-34,-54,-74,-94,-114)]
fl=lambda u,v,o=1.0:sf((u-.5)*62,W(-92,-138,v)-(3.5*math.sin(u*pi*3)**2 if v>.96 else 0)*0,o+1.1*smooth(.6,1,v)*(1-abs(2*u-1)),True); p.grid(fl,28,18,'felt#b23428',tile=20); hem(p,[fl(0,i/20) for i in range(21)]+[fl(i/28,1) for i in range(29)]+[fl(1,1-i/20) for i in range(21)],.5,RI); [button(p,fl(u,.10,1.2),2.7,'oldbone#efe6d0',u*4,True) for u in(.10,.37,.63,.90)]; [stitch(p,lambda t,u=u:fl(u,t,1.4),26,'linen#e8dcc0',.14) for u in(.03,.97)]
# ------------------------------------------------------------------ the sheet, with somebody halfway through mending it
L('sheet'); p=P('SHEET'); F=folds(11.,1.5,24,60); HX,HZ,HR=62.,-112.,20.
def sheet(p,w,h,m,F,back,nu,nv,hole=None,o=.42,mfn=None,tile=None):
    def f(u,v,q=o): x=(u-.5)*w; z=-h*v-1.8*math.sin(x/w*pi*6)**2*(1-v); return(x,F(x,z)+q,z)
    for q,fl in((o,True),(-o,False)):
        p.grid(lambda u,v,q=q:f(u,v,q),nu,nv,m,mfn=(lambda u,v:None if hole and hole((u-.5)*w,-h*v) else (mfn(u,v) if mfn else m)),flip=fl,tile=tile)
    return f
hr=lambda x,z:math.hypot(x-HX,z-HZ)<HR*(1+.10*math.sin(math.atan2(z-HZ,x-HX)*5))
sh=sheet(p,300,196,LI+'#f3efe4',F,LI,112,74,hr); E_=[sh(0,i/60,0) for i in range(61)]+[sh(i/80,1,0) for i in range(1,81)]+[sh(1,1-i/60,0) for i in range(1,61)]; hem(p,E_,1.0,LI+'#e6e0d0'); hem(p,[sh(i/80,.0,0) for i in range(81)],1.3,LI+'#e6e0d0'); stitch(p,lambda t:sh(.004+.992*t,.955,.7),120,'linen#b9b09c',.16); stitch(p,lambda t:sh(.004+.992*t,.948,.7),120,'linen#b9b09c',.16); stitch(p,lambda t:sh(.004+.992*t,.955,-.7),90,'linen#b9b09c',.16)
rim=lambda a,k,o=0.:(HX+math.cos(a)*HR*(1+.10*math.sin(a*5))*k,F(HX+math.cos(a)*HR,HZ+math.sin(a)*HR)+o,HZ+math.sin(a)*HR*(1+.10*math.sin(a*5))*k)
p.tube([rim(2*pi*i/60,1.03) for i in range(60)],1.25,'linen#d9d0ba',7,closed=True); [p.tube([rim(a,1.10,.6),rim(a,1.0,1.0),rim(a,.93,0),rim(a,1.0,-1.0),rim(a,1.10,-.6)],.30,'linen#7f93b8',5,smoothn=3) for a in [2*pi*i/80 for i in range(80)]]
for i in range(9): # the mending: up and down, and a few across, and then she was called away
    x=-15.5+i*1.75; h=math.sqrt(max(0,HR**2-x*x))*1.02; p.tube([(HX+x,F(HX+x,HZ+h)+.3,HZ+h),(HX+x,F(HX,HZ)+.5*math.sin(i),HZ),(HX+x,F(HX+x,HZ-h)+.3,HZ-h)],.36,'linen#7f93b8',6,smoothn=4)
for i in range(6): z=-13+i*1.9; h=math.sqrt(max(0,HR**2-z*z)); p.tube([(HX-h,F(HX-h,HZ+z),HZ+z)]+[(HX-15.5+j*1.75,F(HX,HZ)+(.75 if (i+j)%2 else -.75),HZ+z) for j in range(9)],.36,'linen#7f93b8',6,smoothn=2)
p.tube([(HX-1.2,F(HX,HZ)+.6,HZ-6.),(HX+2,F(HX,HZ)+3,HZ-9),(HX+1,F(HX,HZ)+2,HZ-26),(HX+3,F(HX,HZ)+3.4,HZ-44)],.36,'linen#7f93b8',6,smoothn=8)
nd=P('A_needle',o=(HX+3,F(HX,HZ)+3.4,HZ-44)); nd.lathe([(0,.0),(.62,-.6),(.72,-3),(.55,-12),(.30,-19),(0,-23)],'steel',14,cap=False); nd.torus((0,0,-1.4),.0,.0,'steel',4,4) if 0 else nd.tube([(0,0,.2),(.55,0,1.2),(0,0,2.6),(-.55,0,1.2),(0,0,.2)],.22,'steel',7)
for i,(tx,ang) in enumerate([(0,0)]): # somebody's initials, satin stitch
    c=(-108,-160)
    def sat(pts,w,m='linen#7a2a20'):
        n=int(sum(math.dist(pts[j],pts[j+1]) for j in range(len(pts)-1))/.62); q=[(np.interp(t,np.linspace(0,1,len(pts)),[a[0] for a in pts]),np.interp(t,np.linspace(0,1,len(pts)),[a[1] for a in pts])) for t in np.linspace(0,1,n)]
        for j in range(n): a=q[max(0,j-1)]; b_=q[min(n-1,j+1)]; dx,dz=b_[0]-a[0],b_[1]-a[1]; l=math.hypot(dx,dz) or 1; k=w*(.5+.5*math.sin(pi*j/(n-1))**.4); x,z=c[0]+q[j][0],c[1]+q[j][1]; X,Z=-dz/l*k/2,dx/l*k/2; p.tube([(x-X,F(x-X,z-Z)+.5,z-Z),(x,F(x,z)+1.1,z),(x+X,F(x+X,z+Z)+.5,z+Z)],.34,m,5)
    T_=[(math.cos(a)*1.,math.sin(a)*1.) for a in np.linspace(0,2*pi,30)]; sat([(-13,12),(-6,14),(6,12),(13,14)],3.4); sat([(0,13),(-1,4),(0,-6),(3,-13)],4.2); sat([(-9,-2),(0,0),(9,-2)],2.6); sat([(18*math.cos(a),20*math.sin(a)) for a in np.linspace(.4,2*pi+.1,60)],2.0,'linen#7f93b8')
# ------------------------------------------------------------------ pillowcase: open at the bottom, and the wind has moved in
L('case'); p=P('CASE'); F=folds(15.5,1.0,18); TK='ticking'
b=loft(p,[(0,0,48,3,0),(0,-10,51,9,0),(0,-46,52,19,0),(0,-96,51,22,0),(0,-138,50,19,0)],TK,F,72,inside='ticking#c9c3b4'); hem(p,[b(i/72,1,0) for i in range(73)],1.2,'linen#e6dcc4'); stitch(p,lambda t:b(t,.955,.5),90,'linen#8c8470',.16); [button(p,b(u,.93,.4),2.8,'oldbone#efe6d0',u*9) for u in(.62,.70,.78,.86)]; [p.tube([b(u,.93,.0),tuple(V(b(u,1.,.2))+V((0,1.6,-3.6))),b(u+.012,.93,.0)],.36,'linen#e6dcc4',6,smoothn=4) for u in(.62,.70,.78,.86)]; hem(p,[b(i/72,.0,.2) for i in range(73)],.9,'linen#e6dcc4')
# ------------------------------------------------------------------ apron
L('apron'); p=P('APRON'); F=folds(21.3,1.2,17); GB='plaid#7f9fc4'
def ap(u,v,o=.4): z=-126*v; w=(19+3*math.sin(v*9)) if z>-38 else 19+34*smooth(-38,-56,z)+4*smooth(-60,-126,z); x=(u-.5)*2*w; return(x,F(x,z)+o,z)
[p.grid(lambda u,v,o=o:ap(u,v,o),40,56,GB,flip=o>0,tile=26) for o in(.4,-.4)]; hem(p,[ap(0,i/60,0) for i in range(61)]+[ap(i/40,1,0) for i in range(1,41)]+[ap(1,1-i/60,0) for i in range(1,61)],.9,LI+'#f0ead8')
fz=lambda u,v:(lambda q:(q[0]+0,q[1]+1.1*math.sin(u*pi*36)*v,q[2]-9*v))(ap(u,1,0)); [p.grid(fz,150,3,LI+'#f0ead8',flip=k) for k in(False,True)] # a frill
po=lambda u,v,o=0.:(lambda x,z:(x,F(x,z)+.6+o+5.5*math.sin(pi*u)**.6*(1-v)**.8,z))((u-.5)*46,W(-68,-104,v)); p.grid(po,24,16,GB,flip=True,tile=26); p.grid(lambda u,v:po(u,v,-.6),24,16,'plaid#5f7894',tile=26); hem(p,[po(i/24,0) for i in range(25)],.9,LI+'#f0ead8'); hem(p,[po(0,i/16) for i in range(17)]+[po(i/24,1) for i in range(25)]+[po(1,1-i/16) for i in range(17)],.45,LI+'#f0ead8')
for s in(-1,1):
    def rib(u,v,s=s): x=s*(36+18*smooth(0,.3,v)+7*math.sin(v*7)); z=-52-98*smooth(0,1,v)-(u-.5)*7*math.cos(v*3)*(1-.0*v); return(x+(u-.5)*6*math.sin(v*5+1),F(x,z)+(u-.5)*4*math.sin(v*8)+5*math.sin(v*4),z)
    p.grid(rib,4,40,LI+'#f0ead8'); p.grid(rib,4,40,LI+'#e2dac4',flip=True)
nk=lambda u,v:((lambda a:(17*math.cos(a)*1.0,F(0,0)+3*math.sin(a*2)+(u-.5)*1.0,-1+(-19+3.4*(u-.5))*math.sin(a)*-1.*-1.))(pi*v)); p.grid(nk,3,34,LI+'#f0ead8'); p.grid(nk,3,34,LI+'#e2dac4',flip=True)
# ------------------------------------------------------------------ handkerchief: one corner in a knot, to remember something by
L('hanky'); p=P('HANKY'); F=folds(27.1,1.2,13); hk=sheet(p,64,62,LI+'#dfe6ee',F,LI,40,38,lambda x,z:x>20 and z<-46+.0 and (x-20)+(-z-46)>12,mfn=lambda u,v:LI+'#4a5f8c' if min(u,1-u,v,1-v)<.075 and min(u,1-u,v,1-v)>.045 else LI+'#dfe6ee'); hem(p,[hk(0,i/30,0) for i in range(31)]+[hk(i/40*.80,1,0) for i in range(1,41)],.6,LI+'#c8d2de'); hem(p,[hk(1,i/40*.72,0) for i in range(41)],.6,LI+'#c8d2de')
K=(29,F(29,-54),-55); p.tube([(K[0]+(3.6+1.7*math.cos(3*t))*math.cos(2*t),K[1]+2.6*math.sin(3*t),K[2]+(3.6+1.7*math.cos(3*t))*math.sin(2*t)) for t in [2*pi*i/60 for i in range(60)]],2.7,LI+'#dfe6ee',12,closed=True); [p.lathe([(1.6,0),(3.4,-4),(5.6,-9.5),(5.2,-9.6),(0,-4)],LI+'#d0d9e2',18,c=(K[0]+dx,K[1]+dy,K[2]-3),rot=(r_,q_,0),cap=False) for dx,dy,r_,q_ in((-1,0,.3,-.7),(3,1,-.2,.4))]
# ------------------------------------------------------------------ tea towel: a present from somewhere
L('towel'); p=P('TOWEL'); F=folds(31.9,1.1,18); tw=sheet(p,92,142,LI+'#efe8d6',F,LI,44,60,mfn=lambda u,v:LI+'#2f6a78' if (.03<u<.055 or .945<u<.97 or .022<v<.038 or .962<v<.978) else LI+'#efe8d6'); hem(p,[tw(0,i/50,0) for i in range(51)]+[tw(i/40,1,0) for i in range(1,41)]+[tw(1,1-i/50,0) for i in range(1,51)],.8,LI+'#ded5be')
for i,(t,z,w,h) in enumerate((('A PRESENT FROM',-18,62,9),('TARN',-32,56,17),('SEE THE WAVE',-124,58,8),('BRING A COAT',-133,58,7))): d=P(f'DECAL_{t}~_t{i}'); d.grid(lambda u,v:(-(u-.5)*w*-1,F((u-.5)*w,z-h/2+h*v)+.75,z-h/2+h*v),40,8,f'DECAL_{t}~',uvfn=lambda u,v:(u,v),flip=True)
IN='linen#2f6a78'; pr=lambda x,z:(x,F(x,z)+.55,z)
for k in range(5): p.tube([pr(x,-104+k*3.4+2.0*math.sin(x/5.2+k*1.3)*(1-k*.12)) for x in np.linspace(-38,38,60)],.42-.04*k,IN,5)
def pic(pts,r=.5): p.tube([pr(*q) for q in pts],r,IN,5)
pic([(-6,-88),(-9,-60),(9,-60),(6,-88),(-6,-88)]); pic([(-9,-60),(-13,-56),(13,-56),(9,-60)]); pic([(0,-56),(0,-46),(14,-50),(0,-49)]); pic([(-3,-64),(-3,-70),(3,-70),(3,-64),(-3,-64)],.35); pic([(24,-56),(27,-54),(30,-56),(33,-54),(36,-56)],.35); pic([(-34,-52),(-31,-50),(-28,-52),(-25,-50),(-22,-52)],.35)
wv=[(-38,-92),(-34,-80),(-26,-70),(-17,-68),(-12,-74),(-15,-80),(-19,-77)]; pic([tuple(a) for a in np.array([[np.interp(t,range(7),[q[0] for q in wv]),np.interp(t,range(7),[q[1] for q in wv])] for t in np.linspace(0,6,40)])],.7)
# ------------------------------------------------------------------ the jumper: three-dimensional knitting
L('jumper'); p=P('JUMPER'); F=folds(37.7,.9,20); GN='knit#6f8a62'; GI='knit#46583e'
b=loft(p,[(0,0,32,4,0),(0,-6,46,9,0),(0,-34,56,14,0),(0,-84,56,16,0),(0,-118,54,14,0)],GN,F,72,inside=GI); wb=loft(p,[(0,-116,53,14,0),(0,-126,48,12,0),(0,-138,50,12.6,0)],'knit#62795a',F,72,inside=GI,tile=14)
def jf(x,z,o):
    lo,hi=0.,1.
    for _ in range(18): m_=(lo+hi)/2; (lo,hi)=(m_,hi) if b.R(m_)[1]>z else (lo,m_)
    w,d=b.R(lo)[2:4]; c=min(.999,abs(x)/w)**(1/.82); return(x,d*math.sqrt(1-c*c)**.82+o+F(x,z),z)
for cx in(-26,0,26): # cables
    for ph in(0,pi): p.tube([(lambda t:(lambda q:(q[0],q[1]+1.2+1.7*math.cos(t+ph),q[2]))(jf(cx+4.4*math.sin(t+ph),-12-104*(t/(pi*10)),0)))(pi*10*i/150) for i in range(151)],2.5,GN,9)
    for s in(-1,1): p.tube([jf(cx+s*9.6,W(-11,-116,i/40),.5) for i in range(41)],.9,'knit#62795a',6)
for s in(-1,1):
    c=loft(p,[(s*26,-17,10,5,s*1.35),(s*42,-19,17,9.5,s*1.05),(s*61,-35,18.5,11,s*.55),(s*74,-64,17,10,s*.22),(s*79,-98,14,8.6,s*.06),(s*79.5,-120,12,7.8,0)],GN,F,44,inside=GI); loft(p,[(s*79.5,-118,11,7.4,0),(s*79.7,-128,10,7,0),(s*80,-140,11.4,7.6,0)],'knit#62795a',F,44,inside=GI,tile=14)
    for ph in(0,pi): p.tube([(lambda t:(lambda q:(q[0],q[1]+1.0+1.3*math.cos(t+ph),q[2]))(c(.75+.035*math.sin(t+ph),.06+.9*t/(pi*8))))(pi*8*i/100) for i in range(101)],1.9,GN,8)
nk=lambda u,v:((25+1.2*math.sin(v*pi)-6*v)*math.cos(2*pi*u),(7+1.6*math.sin(v*pi))*math.sin(2*pi*u)+F(0,0),-6+13*v-3*abs(math.sin(2*pi*u))); p.grid(nk,60,6,'knit#62795a',closed_u=True,tile=12); p.grid(lambda u,v:tuple(V(nk(u,v))*.97),60,6,GI,closed_u=True,flip=True,tile=12)
q=c.R(.52); el=(-74,-62)
with p.look(lambda c:(c[0],-100,c[2])): p.grid(lambda u,v:(el[0]+(u-.5)*20,10.6-3.0*(2*u-1)**2+F(el[0],el[1]),el[1]+(v-.5)*22),8,8,'leather#7a5a38',tile=9)
stitch(p,lambda t:(lambda a:(el[0]+9.2*sg(math.cos(a),.35),10.9-3*(math.cos(a))**2+F(*el),el[1]+10.2*sg(math.sin(a),.35)))(2*pi*t),44,'linen#e8dcc0',.2)
# ------------------------------------------------------------------ a bib, with a duck
L('bib'); p=P('BIB'); F=folds(41.,.9,13)
def bi(u,v,o=.6): z=-56*v; w=26*math.sqrt(max(.001,1-(max(0,(v-.45)/.55))**2.4))*(1-.42*(1-smooth(0,.22,v))); x=(u-.5)*2*w; return(x,F(x,z)+o,z)
[p.grid(lambda u,v,o=o:bi(u,v,o),30,40,'terry',flip=o>0) for o in(.6,-.6)]; hem(p,[bi(0,i/50,0) for i in range(51)]+[bi(1,1-i/50,0) for i in range(51)],1.2,'linen#d8a03a'); dk=lambda x,z,o:(x,F(x,z)+.7+o,z)
def pad(cx,cz,rx,rz,m,h=1.3,rot=0): p.grid(lambda u,v:(lambda a,r:(lambda x,z:dk(cx+x*math.cos(rot)-z*math.sin(rot),cz+x*math.sin(rot)+z*math.cos(rot),h*math.sqrt(max(0,1-r*r))))(rx*r*math.cos(a),rz*r*math.sin(a)))(2*pi*u,v),30,6,m,closed_u=True,tile=9); p.tube([dk(cx+rx*math.cos(a)*math.cos(rot)-rz*math.sin(a)*math.sin(rot),cz+rx*math.cos(a)*math.sin(rot)+rz*math.sin(a)*math.cos(rot),.1) for a in [2*pi*i/34 for i in range(34)]],.32,'linen#5a3a1c',5,closed=True)
pad(-1,-34,13,9,'felt#e8b83a',1.8,.1); pad(8,-22,6.4,6,'felt#e8b83a',1.9); pad(-4,-33,7,4.4,'felt#cf982a',2.6,-.25); pad(15.5,-22.5,3.6,1.7,'felt#d8662a',1.6,-.1); pad(9.8,-20.4,1.0,1.1,'felt#201810',2.6); pad(-3,-44.5,3,1.3,'felt#d8662a',1.2); pad(5,-44.5,3,1.3,'felt#d8662a',1.2)
for s in(-1,1): p.tube([(s*14,F(s*14,0),-.5),(s*17,2,-6),(s*20,4,-18),(s*17,3,-30),(s*21,5,-40)],.7,'linen#d8a03a',7,smoothn=6)
# ------------------------------------------------------------------ and, at the end of the row, somebody of the usual size
L('tiny'); p=P('TINY'); F=lambda x,z:.012*math.sin(x*21)+.010*math.sin(z*17+x*9)
b=loft(p,[(0,0,.20,.02,0),(0,-.05,.23,.045,0),(0,-.2,.245,.055,0),(0,-.44,.25,.055,0),(0,-.56,.235,.05,0)],'knit#8a4a5a',F,40,inside='knit#5a2f3a',tile=.24)
for s in(-1,1): loft(p,[(s*.12,-.085,.045,.02,s*1.3),(s*.20,-.095,.075,.038,s*1.0),(s*.29,-.16,.075,.04,s*.4),(s*.33,-.32,.065,.036,s*.12),(s*.34,-.50,.055,.032,0)],'knit#8a4a5a',F,24,inside='knit#5a2f3a',tile=.24)
for i in range(6): p.cyl((0,.062+F(0,-.08-i*.085),-.08-i*.085),.011,.008,'oldbone#efe6d0',14,'y')
p.box((.13,.066,-.40),(.12,.006,.11),'knit#7c414f',.003,tile=.24); p.box((-.13,.066,-.40),(.12,.006,.11),'knit#7c414f',.003,tile=.24)
# ------------------------------------------------------------------ pegs
L('peg'); p=P('PEG')
def leg(s): 
    prof=[(-19,1.2,.2),(-17.5,2.6,.4),(-10,3.0,.6),(-4,2.7,1.2),(-1.2,2.4,1.5),(0,2.2,1.6),(1.2,2.4,1.4),(5,3.0,.8),(8,2.5,1.4),(10,2.9,.7),(16,2.7,.5),(18.5,1.9,.5)] # z, depth, inner face
    def f(u,v):
        z=-19+37.5*v; d=np.interp(z,[q[0] for q in prof],[q[1] for q in prof]); i=np.interp(z,[q[0] for q in prof],[q[2] for q in prof]); a=2*pi*u; c,q=math.cos(a),math.sin(a); e=.45; return(3.6*sg(c,e)*(1-.03*nz(z,u,1)),s*(i+d/2+d/2*sg(q,e))+s*(.035*(z-0)*(1 if z<0 else -.6)*0),z)
    p.grid(f,28,60,'pegwood',closed_u=True,flip=s>0); [p.grid(lambda u,v,w=w:tuple(V(f(u,w))*1.0*v+V((0,s*(np.interp(-19+37.5*w,[q[0] for q in prof],[q[2]+q[1]/2 for q in prof])),-19+37.5*w))*(1-v)),28,2,'pegwood',closed_u=True,flip=(s>0)==(w<.5)) for w in(0,1)]
leg(-1); leg(1)
for k in range(4): p.torus((-2.1+k*1.4,0,0),1.85,.62,'steel',26,10,'x')
for s in(-1,1): p.tube([(s*2.6,s*1.8,0),(s*4.3,s*2.4,.8),(s*4.35,s*4.2,7.8),(s*3.0,s*4.75,9.),(-s*3.0,s*4.75,9.)],.55,'steel',9,smoothn=4)
def stamp(n,z,h,w): d=P(f'DECAL_{n}~_pg'); d.grid(lambda u,v:((u-.5)*w,3.72+0*z,z+(v-.5)*h),4,2,f'DECAL_{n}~',uvfn=lambda u,v:(u,v),flip=True)

bigkit.ANG.update({k:(.25,1.05,.05) for k in ALL}); finish('laundry',4,20,16.)
