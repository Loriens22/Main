"""The House Underneath: the Sewing Room and the Toy Cupboard. rooms2.py [NAME] [look]. x across, -y is the front, z up; a thing stands on z=0"""
from roomkit import *
SP[0]=600
JP='PLAIN_0e0f12_.16_0'; TH=['hemp#b8322c@s0','hemp#2f5490@s0','hemp#e0a838@s0','hemp#3f7a58@s0','hemp#e8dcc4@s0','hemp#5a3a6a@s0','hemp#c86a8a@s0','hemp#20242c@s0']; CL=['plaid@s1','ticking@s1','damask#3a5a7a@s1','linen#c8a878@s1','quilt@s1','felt#5a6a4a@s1']
# ================================================================ the Sewing Room
# the machine. It is in very good order. Sixty metres; the needle is at x=-22
L('machine'); p=P('BODY'); p.box((2,0,2.6),(64,24,5.2),WR,.8,3); p.box((2,0,5.6),(58,20,1.0),JP,.4,3); p.box((-22,-1,6.2),(12,11,.5),ST,.2,2); [p.box((-22+sx*2.2,-1,6.6),(.9,8,.5),ST,.08) for sx in(-1,1)]
def arm(x,y,z): # pillar, long arm, head
    d=sg(x,y,z,(24,0,6),(24,0,30),5.4,4.6); d=smin(d,sg(x,y,z,(24,0,34),(-18,0,35.5),5.6,4.7),4.); d=smin(d,rc(x,y,z,(-22,0,38),(-22,0,20),4.6,4.0),2.5); d=smin(d,ell(x,y,z,(24,0,5.4),(9.5,7.5,3.4)),3.); d=smax(d,-(z-5.9),.4); return smax(d,np.abs(y)-4.7,1.4)
flesh(p,arm,(-30,-8,5),(36,8,44),.7,JP,15000)
def scroll(cx,cz,k,sx,y=-4.82): [p.tube([(cx+sx*(k*(1-t*.8)*math.cos(t*8+a)),y,cz+k*(1-t*.8)*math.sin(t*8+a)) for t in np.linspace(0,1,26)],k*.05,GD,4) for a in(0,3.14)]
for cx,cz,k,sx in((16,34.2,3.0,1),(5,34.6,2.4,-1),(-6,35,2.0,1),(24,20,3.2,1),(24,12,2.2,-1)): scroll(cx,cz,k,sx)
word(p,'MOTHER',(4,-4.95,36.2),18,3.4); [p.box((x,-10.1,5.7),(50,.12,.22),GD) for x in(2,)]; [p.tube([(-26+7*i,-10.05,5.9),(-23+7*i,-10.05,6.05),(-20+7*i,-10.05,5.9)],.10,GD,4) for i in range(8)]
p.lathe([(0,0),(1.0,0),(1.0,.4),(.3,.5),(.3,7),(0,7.3)],ST,10,c=(8,0,39.2)); p.lathe([(2.4,0),(2.4,.5),(1.4,.7),(1.4,5.4),(2.4,5.6),(2.4,6.1),(0,6.1)],WD2,18,c=(8,0,39.8)); p.lathe([(1.4,.8),(2.2,1.2),(2.2,5.0),(1.4,5.4)],TH[0],20,c=(8,0,39.8),cap=False)
p.tube([(8,-2.2,43),(-6,-3,42.4),(-15,-4.9,41),(-19,-5.4,32),(-21,-5.2,37),(-21.8,-5,28),(-22,-4.6,21)],.14,TH[0],5,smoothn=5); p.lathe([(0,0),(1.6,0),(1.7,.4),(.6,.9),(0,1.0)],ST,18,'y',c=(-19,-4.8,31),rot=(pi,0,0)); [p.lathe([(0,0),(1.2,.0),(.9,.6),(0,.9)],BR,14,'y',c=(x,-4.8,z),rot=(pi,0,0)) for x,z in((28,30),(28,24),(20,27))]
p.box((-22,0,17.4),(1.1,1.1,7),ST,.1); [p.box((-22+s*.8,-1.6,7.7),(.7,5.2,.5),ST,.12) for s in(-1,1)]; p.box((-22,.9,10.6),(1.5,1.2,6),ST,.2); p.tube([(-22,3.4,18),(-22,5.6,15),(-22,4.6,13)],.4,ST,6,smoothn=3)
p.lathe([(0,0),(1.0,0),(1.6,1.2),(1.8,3),(0,3)],'EMIT_ffe2ac_6',14,c=(-15.4,-3.4,29.2),rot=(pi,0,0)); p.lathe([(1.9,-3.2),(2.4,-1),(1.6,.6),(0,1)],JP,16,c=(-15.4,-3.4,29.6),cap=False)
w=P('A_wheel',(33.4,0,33.6)); w.torus((0,0,0),8.4,1.0,JP,44,10,'x'); w.torus((.0,0,0),8.45,.28,GD,44,5,'x') if False else None; w.lathe([(0,-1.3),(2.2,-1.3),(2.4,0),(2.2,1.3),(0,1.3)],ST,20,'x'); [w.tube([(0,1.8*math.cos(a),1.8*math.sin(a)),(0,5*math.cos(a+.22),5*math.sin(a+.22)),(0,8*math.cos(a),8*math.sin(a))],.55,JP,8,smoothn=3) for a in np.linspace(0,2*pi,6)[:-1]]; w.tube([(1,0,8.2),(4.4,0,8.2)],.6,WD2,10); w.tube([(-4,0,0),(1,0,0)],1.2,ST,12)
n=P('A_needle',(-22,-1,13)); n.tube([(0,0,9),(0,0,1.0)],.62,ST,10); n.box((0,0,.9),(2.0,1.7,1.8),ST,.2); n.lathe([(0,-5.4),(.10,-4.4),(.17,-3.4),(.19,.4),(0,.6)],ST,8); n.box((0,-.20,-4.2),(.10,.1,.7),BK)
# what it is making
def cl(u,v): x=-22+(u-.5)*74*(1-.10*math.sin(v*5)); y=(v-.5)*104+2*math.sin(u*9); ex=max(0,-30-x,x-34); ey=max(0,abs(y)-12); e=math.hypot(ex,ey); k=1/(1+(e/5.5)**3); near=min(1,abs(x+22)/12); f=(math.sin(x*.24+y*.07+1.2*math.sin(y*.10))*.5+.5)**2; return(x,y,6.35*k+.25+(1-k)*(3.2*f+.9*nz(x,y,0,.12)+.4)+k*.5*f*near)
p=P('N_WORK'); cloth(p,cl,60,70,'linen#4a5668@s1',.12); [p.tube([(lambda q:(q[0],q[1],q[2]+.13))(cl(.5+.010*math.sin(t*9)+dx,t)) for t in np.linspace(.52,.97,60)[i:i+2]],.15,TH[4],4) for dx in(-.02,.02) for i in range(0,58,3)]
# the dummy, in a coat with six sleeves
L('dummy'); p=P('STAND'); [p.tube([(0,0,9),(5*math.cos(a),5*math.sin(a),7),(13*math.cos(a),13*math.sin(a),.8)],.9,WDK,8,smoothn=4) and p.lathe([(0,0),(1.2,0),(1.2,1.2),(0,1.5)],BR,12,c=(13*math.cos(a),13*math.sin(a),0)) for a in(.52,2.62,4.71)]; p.lathe([(0,7),(1.6,7.4),(2.2,9),(1.2,11),(1.0,14),(1.8,16),(1.2,18),(.9,26),(0,26)],WDK,16)
t=P('A_torso',(0,0,24)); BC='linen#c8b088@s1'
def tors(x,y,z):
    r=np.interp(z,[0,4,12,20,28,34,38,41,44,47],[8.0,9.6,10.2,7.4,9.0,10.4,9.0,5.0,3.0,2.7]); q=np.sqrt(x*x+(y/(.70+.04*np.sin(z*.2)))**2)-r; d=q*.72; return smax(smax(d,z-47,.5),-z,.5)
flesh(t,tors,(-13,-12,-1),(13,10,49),.6,BC,9000); t.lathe([(0,47),(2.9,47),(3.2,47.6),(1.6,48.4),(.9,49.6),(1.4,50.6),(.9,51.6),(0,52)],WDK,18); [t.tube([(r_*math.sin(a),-r_*.72*math.cos(a)-.08,z) for z,r_ in((1,8.2),(6,9.9),(12,10.25),(20,7.45),(28,9.1),(34,10.45),(40,6.6))],.07,BK,4,smoothn=3) for a in(-.5,.5,pi)]
CC='felt#39465c@s1'; IN='damask#8a4a3a@s1'
def coat(u,v): a=(-.5+u)*2*pi*.93+pi; z=43.5-64*v; r=np.interp(z,[-22,-6,2,12,20,28,35,39,43,46],[19,15.5,12.4,11.8,9.4,11.2,12.4,11.4,6.4,4.0]); r=r*(1+.055*math.sin(a*9+v*2)*max(0,v-.35)*2); return(r*math.sin(a),r*.80*math.cos(a)*(1.0),z+(.8*math.sin(a*5) if v>.98 else 0))
sheet2(t,coat,84,40,CC,IN,.45); [t.tube([coat(uu,v) for v in np.linspace(0,1,30)],.35,'felt#2a3446@s1',5) for uu in(0,1)]
for k in range(3): # three sleeves to a side, one above the next, pinned
    for s in(-1,1):
        z0=37.5-k*10; an=.12+.30*k; L_=25-1.5*k
        def slv(u,v,s=s,z0=z0,an=an,L_=L_): a=u*2*pi; r=4.6-1.6*v+.35*math.sin(a*4+v*9)*(v>.1); q=v*L_; b=an+.55*v; cx=8.2+q*math.cos(b); cz=z0-q*math.sin(b); return(s*(cx+r*math.sin(a)*math.sin(b)),r*math.cos(a)*.95,cz+r*math.sin(a)*math.cos(b))
        sheet2(t,slv,18,16,CC,IN,.3,closed_u=True,fl=s<0); t.torus((slv(0,1)[0],0,slv(0.0,1)[2]),2.7,.30,'felt#2a3446@s1',18,5,'x') if False else None
for i in range(11): a=R(-1,1); z=R(-12,40); q=coat(.5+a*.42,(43.5-z)/64); m=V(q); o=V((q[0],q[1],0)).normalized(); t.tube([m,m+o*2.2+V((0,0,.6))],.09,ST,4); t.lathe([(0,-.5),(.5,0),(0,.5)],['PLAIN_c03028_.3_0','PLAIN_e8e0d0_.3_0','PLAIN_3060a0_.3_0'][i%3],8,c=m+o*2.4+V((0,0,.6)))
t.tube([(6*math.sin(a),-6*.8*math.cos(a)-1.0,40-1.4*math.cos(a)) for a in np.linspace(-2.2,2.2,20)]+[(7,-9,22),(6.4,-10.4,6)],.45,'PLAIN_d8b84a_.6_0',4)
# thread, on reels
def reel(nm,c,loose):
    L(nm); p=P('REEL'); p.lathe([(1.6,0),(5.4,0),(5.6,.5),(5.4,1.0),(3.0,1.8),(3.0,12.2),(5.4,13.0),(5.6,13.5),(5.4,14),(1.6,14)],WD2,28,cap=False); p.lathe([(1.6,0),(1.6,14)],WDK,18,cap=False); p.grid(lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),1.15+11.7*v))(u*2*pi,4.9+.16*abs(math.sin(v*40*pi))*0+.22*math.sin(v*pi)+.10*math.sin(v*24*2*pi)),30,96,TH[c],closed_u=True)
    if loose: p.tube([(4.9,0,4),(6.4,-3,1.6),(7,-8,.3),(12,-13,.2),(9,-20,.2),(15,-24,.2),(23,-20,.2),(24,-12,.2)],.18,TH[c],5,smoothn=6)
    word(p,'40~',(0,0,14.05),4,2,'z')
for i,n_ in enumerate('abcde'): reel('reel_'+n_,i,i in(0,3))
# scissors. They are not quite shut, and then they are
L('scissors'); 
def blade(p,s):
    pr=lambda t:(np.interp(t,[0,.1,.5,1],[3.0,3.4,2.6,.15])); p.grid(lambda u,v:(s*(-.3+(u-.5)*0)+s*(-1.2+pr(v)*u*1.0)*1.0,-34*v,(.9 if s>0 else -.9)*.5+s*.45*(1-u)*(1-v*.7)),4,20,ST); p.grid(lambda u,v:(s*(-1.2+pr(v)*u),-34*v,(.9 if s>0 else -.9)*.5-.12*s*0-.55*s*(1-.0)*.0-.35),4,20,ST,flip=True)
    p.tube([(s*.6,-2,s*.4),(s*-1.6,5,s*.4),(s*-3.4,11,0),(s*-5.2,15,0)],1.25,BK if False else JP,10,smoothn=4); hc=(s*-8.2,24.5,0); p.torus(hc,6.6 if s>0 else 5.4,1.35,JP,40,10,'z')
a=P('A_bladea',(0,0,2.6)); blade(a,1); b=P('A_bladeb',(0,0,2.6)); blade(b,-1); p=P('PIN'); p.lathe([(0,0),(1.9,0),(1.9,.8),(1.1,1.5),(0,1.6)],BR,20,c=(0,0,3.3)); p.box((0,0,4.95),(1.9,.3,.2),BK)
# a tape, for measuring something with
L('tape'); p=P('TAPE'); tp=lambda s:V((40*math.sin(s*.9)+s*9-42,16*math.sin(s*1.7+.6)-6,.25+7.5*max(0,math.sin(s*1.15+.4))**1.6)); 
def tg(u,v): s=u*9.4; c=tp(s); d=(tp(s+.02)-tp(s-.02)).normalized(); w=V((0,0,1)).cross(d).normalized(); return tuple(c+w*(v-.5)*5.2)
sheet2(p,tg,200,2,'PLAIN_e2c058_.6_0','PLAIN_efe6cc_.6_0',.12)
for i in range(1,64): 
    s=i*.146; c=tp(s); d=(tp(s+.02)-tp(s-.02)).normalized(); w=V((0,0,1)).cross(d).normalized(); up=d.cross(w)*-1; up=up if up.z>0 else -up; q=c+up*.10; k=1.3 if i%5 else 2.6; e=w*2.5; T=p.stack[-1]; face4(p,[q-e-d*.10,q-e+d*.10,q-e+w*k+d*.10,q-e+w*k-d*.10],BK); i%5==0 and face4(p,[q+d*1.5-w*.1+up*.03,q+d*1.5+w*2.1+up*.03,q-d*1.5+w*2.1+up*.03,q-d*1.5-w*.1+up*.03],'DECAL_23~',((0,0),(0,1),(1,1),(1,0))[::1])
p.box((tp(0).x,tp(0).y,tp(0).z),(1.4,5.6,.5),BR,.1)
# buttons, a jar of them, a thimble, bobbins, a needle one can drive through
def btn(p,c,r,m,holes=4,rot=(0,0,0),st=0,n=30):
    with p.at(*c,*rot):
        p.lathe([(r*.0,.0),(r*.9,0),(r,.12*r),(r*.98,.22*r),(r*.82,.24*r),(r*.72,.14*r),(0,.12*r)],m,n); [p.lathe([(0,0),(r*.11,0),(r*.11,.012*r)],BK,10 if n>20 else 5,c=(r*.22*math.cos(a+.78),r*.22*math.sin(a+.78),.123*r)) for a in(np.linspace(0,2*pi,holes+1)[:-1])]
        if st: p.tube([(r*.2,r*.2,.14*r),(0,0,.2*r),(-r*.2,-r*.2,.14*r)],r*.05,TH[0],5,smoothn=2); p.tube([(-r*.2,r*.2,.14*r),(0,0,.22*r),(r*.2,-r*.2,.14*r)],r*.05,TH[0],5,smoothn=2)
BM=['slip#c8b8a0@s0','slip#8a3a30@s0','PLAIN_1c1c22_.2_0','brass@s0','slip#3a5a78@s0','agate@s0','slip#e8e0d0@s0','horn#8a6a48@s0' if 'horn' in TILE else 'wood#8a6440@s0']
L('buttons'); p=P('BTN'); r=random.Random(8)
for i in range(38): a=r.uniform(0,6.28); q=r.random()**.6*17; rr=r.uniform(2.2,5.4); btn(p,(q*math.cos(a),q*math.sin(a),max(0,1-q/17)*5*r.random()),rr,BM[r.randrange(8)],r.choice((2,4)),(r.uniform(-.3,.3)*(1.3-q/17),r.uniform(-.3,.3)*(1.3-q/17),r.uniform(0,6)),r.random()<.2,20)
L('bigbutton'); p=P('BTN'); btn(p,(0,0,0),9,'slip#8a3a30@s0',4,(0,0,0),1)
L('jar'); p=P('JAR'); p.lathe([(0,.4),(11,.4),(12,1.6),(12,24),(10.4,27),(9.6,28),(9.6,31)],'GLASS_clear',40,cap=False); p.lathe([(0,0),(11,0),(12.3,1.6),(12.3,3),(11.8,3),(11.8,1.4),(0,.7)],'GLASS_clear',40,cap=False); p.lathe([(10.4,29),(10.8,29.4),(10.8,33),(10.2,33.8),(0,34.2)],ST,40,cap=False); r=random.Random(9)
for i in range(84): a=r.uniform(0,6.28); q=r.random()**.5*9.4; btn(p,(q*math.cos(a),q*math.sin(a),1.4+15*r.random()+2*(q/9)),r.uniform(1.6,3.2),BM[r.randrange(8)],4,(r.uniform(-1.3,1.3),r.uniform(-1.3,1.3),r.uniform(0,6)),0,14)
word(p,'SPARE~',(0,-12.45,13),9,2.6) if False else None; p.grid(lambda u,v:(12.15*math.sin((u-.5)*1.2),-12.15*math.cos((u-.5)*1.2),9+7*v),10,1,'PLAIN_e2d6b2_.9_0'); p.grid(lambda u,v:(12.2*math.sin((u-.5)*1.0),-12.2*math.cos((u-.5)*1.0),10+5*v),10,1,'DECAL_EYES~',uvfn=lambda u,v:(u,v))
L('thimble'); p=P('TH'); p.lathe([(6.6,0),(7.0,.5),(6.5,1.1),(6.2,1.4),(5.4,8),(4.8,11.4),(3.4,13.2),(0,13.8)],ST,36,cap=False); p.lathe([(6.3,0),(5.9,1.4),(5.1,8),(4.4,11),(0,13)],BR,36,cap=False); [p.lathe([(0,.10),(.34,.0),(.30,-.06),(0,-.1)],BK,6,'x',c=((5.75-z*.105)*math.cos(a+z),(5.75-z*.105)*math.sin(a+z),z+.6),rot=(0,0,a+z)) for z in np.linspace(3,9.6,8) for a in np.linspace(0,2*pi,17)[:-1]]
L('needle'); p=P('NEEDLE'); p.lathe([(0,0),(.9,1),(1.2,6),(1.3,44),(0,44.2)],ST,12); 
for s in(-1,1): p.tube([(s*.4,0,43),(s*2.0,0,47),(s*2.2,0,53),(s*1.3,0,58),(0,0,60)],.62,ST,8,smoothn=4)
p.tube([(-26,-8,.2),(-18,-3,.6),(-10,-1,14),(-4,0,40),(0,0,52),(4,.6,40),(8,2,16),(15,6,.8),(26,3,.2)],.34,TH[2],7,smoothn=6)
L('pin'); p=P('PIN'); p.lathe([(0,0),(.22,2),(.28,24),(0,24.2)],ST,8); p.lathe([(0,-1.9),(1.4,-1.3),(1.95,0),(1.4,1.3),(0,1.9)],'PLAIN_c03028_.12_0',18,c=(0,0,25.6)); L('pin_b'); p=P('PIN'); p.lathe([(0,0),(.22,2),(.28,19),(0,19.2)],ST,8); p.lathe([(0,-1.9),(1.4,-1.3),(1.95,0),(1.4,1.3),(0,1.9)],'PLAIN_2f6ac0_.12_0',18,c=(0,0,20.6))
L('pattern'); p=P('PAPER'); tq=lambda u,v:((u-.5)*56,(v-.5)*40,.3+.7*(nz((u-.5)*56,(v-.5)*40,0,.10)*.5+.5)+1.8*max(0,abs(u-.5)*2-.9)*10*.2); cloth(p,tq,40,30,'PLAIN_d8c08a_.8_0',.05); [p.tube([(lambda q:(q[0],q[1],q[2]+.08))(tq(min(1,max(0,x/56+.5)),min(1,max(0,y/40+.5)))) for x,y in Q],.13,'PLAIN_40342a_.9_0',4) for Q in([(-24+t*1.0,-14+10*math.sin(t*.14),) for t in range(0,48,2)],[(-20+8*math.cos(t),8+7*math.sin(t)) for t in np.linspace(0,6.28,30)],[(2+7*math.cos(t),9+6*math.sin(t)) for t in np.linspace(0,6.28,30)],[(19+6*math.cos(t),8+8*math.sin(t)) for t in np.linspace(0,6.28,30)])]; [word(p,f'SLEEVE {k+1}~',(x,y,1.3),7.4,1.4,'z') for k,(x,y) in enumerate(((-20,8),(2,9),(19,8)))]; word(p,'CUT SIX~',(0,-14,1.3),12,2,'z')
L('bolts'); p=P('BOLTS'); r=random.Random(12)
for i,(x,a) in enumerate(((-18,-.16),(-6,.05),(6,-.04),(17,.13))):
    with p.at(x,0,0,rx=-.18,ry=a): p.grid(lambda u,v:(lambda t:((5.4-.35*u*3)*math.cos(t),(5.4-.35*u*3)*math.sin(t),1.0+58*v))(u*2*pi*3),72,2,CL[i],flip=False); p.lathe([(0,0),(1.6,0),(1.6,61),(0,61)],WD2,14); p.lathe([(1.6,1.0),(5.3,1.0)],CL[i],36,cap=False); p.lathe([(1.6,59),(5.3,59)],CL[i],36,cap=False)
# webs: made properly, with a pattern in them
def web(nm,R_,n,mot):
    L(nm); p=P('N_web'); r=random.Random(R_); A=[i*2*pi/n+r.uniform(-.08,.08) for i in range(n)]; SI='PLAIN_e8e6e0_.5_0'; RR=[R_*r.uniform(.82,1.12) for _ in range(n)]
    pt=lambda i,q:(q*RR[i%n]*math.cos(A[i%n]),-(1-q)*R_*.05,q*RR[i%n]*math.sin(A[i%n])); [p.tube([pt(i,0),pt(i,1)],.13,SI,3,cap=False) for i in range(n)]
    for k in range(3,24): q=k/24+.0; [p.tube([(lambda a,b,t:tuple((a[j]*(1-t)+b[j]*t)*(1-.10*math.sin(t*pi)) for j in range(3)))(pt(i,q),pt(i+1,q),t) for t in(0,.5,1)],.07,SI,3,cap=False) for i in range(n) if r.random()>.03]
    for i in range(n): # a border, crocheted
        a,b=V(pt(i,.80)),V(pt(i+1,.80)); m=(a+b)/2; [p.tube([m+(a-m)*.8*math.cos(t)+V((0,0,0))+(m.normalized()*3.4*math.sin(t)) for t in np.linspace(0,pi,9)],.12,SI,3,cap=False)]; c=V(pt(i,.52)); [p.tube([c+V((2.0*k*math.cos(t),0,2.0*k*math.sin(t))) for t in np.linspace(0,2*pi,11)],.10,SI,3,cap=False) for k in(.5,1)] if i%mot==0 else None
web('web_a',46,17,2); web('web_b',30,13,3)
# ================================================================ the Toy Cupboard
def cube(nm,s,ch,c1,pic): # a block; letters on it, and one face with a picture
    L(nm); p=P('BLOCK'); p.box((0,0,s/2),(s,s,s),WD2,s*.05,3)
    for k in range(4):
        with p.at(0,0,s/2,rz=k*pi/2): rail(p,[(-s*.40,-s*.40),(s*.40,-s*.40),(s*.40,s*.40),(-s*.40,s*.40)],[(-.01*s,s*.499),(-.01*s,s*.52),(.05*s,s*.52),(.06*s,s*.499)],c1); p.grid(lambda u,v:((u-.5)*s*.78,-s*.503,(v-.5)*s*.78),1,1,'PLAIN_e8dcb8_.8_0'); p.grid(lambda u,v:((u-.5)*s*.60,-s*.506,(v-.5)*s*.66),1,1,'DECAL_'+ch[k%len(ch)]+'~',uvfn=lambda u,v:(.5+(u-.5)*.104,.53+(v-.5)*.60))
for i,(ch,c) in enumerate((('GO','paint#b8322c@s1'),('NO','paint#2f5490@s1'),('W','paint#2f6e4e@s1'),('AY','paint#d8a030@s1'))): cube('cube_'+'abcd'[i],[15,12,17,13][i],ch,c,0)
L('stack'); p=P('RINGS'); p.lathe([(0,0),(13,0),(13.4,1),(13,2),(2,2),(1.6,2.4),(1.4,38),(0,38)],WD2,32); [p.torus((0,0,4.6+i*5.2),10.6-i*1.35,2.7-.10*i,['paint#b8322c@s1','paint#d8802a@s1','paint#d8b83a@s1','paint#3f8a4e@s1','paint#2f6aa0@s1','paint#6a3a8a@s1'][i],44,14) for i in range(6)]; p.lathe([(0,-2.6),(2.2,-1.6),(2.9,0),(2.2,2),(0,2.9)],'paint#b8322c@s1',24,c=(0,0,38.6))
# the top: it stands up while anyone is looking
L('top'); p=P('A_top'); p.lathe([(0,0),(.7,.6),(.8,3),(4,5),(12,9.5),(15,13),(15.4,14.4),(15,15.8),(10,20),(3,23),(1.6,24),(1.3,33),(2.6,34),(2.8,36),(2.2,37),(0,37.4)],ST,56,cap=False)
for i in range(16): a=i*pi/8; p.grid(lambda u,v:(lambda b,q:((15.55-.05-12.3*v**1.0*(1)+.0)*math.cos(b),(15.55-12.35*v)*math.sin(b),15.9+7.0*(1-(1-v)**1.5)+.12))(a+u*pi/8,v),4,6,['paint#b8322c@s0','paint#e8dcb8@s0','paint#2f5490@s0','paint#d8a030@s0'][i%4])
# a train, four pieces, and the track it is on
def wheel(p,x,y,r,c='paint#b8322c@s1'): p.lathe([(0,-.9),(r,-.9),(r*1.12,-.7),(r*1.12,-.3),(r,-.2),(r,.9),(0,.9)],c,24,'x',c=(x,y,r)); p.lathe([(0,0),(r*.3,.0),(r*.25,.5),(0,.6)],BR,12,'x',c=(x+(.9 if x>0 else -.9),y,r),rot=(0,0,0 if x>0 else pi))
L('engine'); p=P('LOCO'); GR='paint#1f5a3c@s1'; RE='paint#b8322c@s1'; p.box((0,0,5.4),(9,31,2.2),RE,.3,2); p.lathe([(0,-19),(1.0,-18.8),(4.6,-17.4),(4.9,-16.4),(4.9,3),(0,3)],GR,30,'y',c=(0,0,11)); [p.lathe([(5.0,y-.35),(5.2,y-.3),(5.2,y+.3),(5.0,y+.35)],GD,30,'y',c=(0,0,11),cap=False) for y in(-14,-8,-2)]; p.lathe([(0,0),(2,0),(1.8,2),(1.6,6.5),(2.7,8.4),(2.9,9.6),(1.9,9.6),(1.4,7)],BK,20,c=(0,-13,15.2)); p.lathe([(0,0),(2.2,0),(2.3,2.2),(1.4,4),(0,4.4)],GD,20,c=(0,-5,15.4))
p.box((0,9,13.4),(10.4,12,14),GR,.4,2); p.box((0,9,21),(13,15,1.2),RE,.5,3); [p.grid(lambda u,v:(s*5.26,6.4+5.2*u,14+4.6*v),1,1,'EMIT_ffcf88_1.6',flip=s<0) for s in(-1,1)]; [p.grid(lambda u,v:(s*2.6+(u-.5)*3,2.94,15+3.4*v),1,1,'EMIT_ffcf88_1.6') for s in(-1,1)]; [(wheel(p,s*4.9,y,r)) for s in(-1,1) for y,r in((-11,2.7),(-4.5,2.7),(9,4.4))]; [p.tube([(s*6.5,-11,2.7),(s*6.5,9,4.0)],.5,BR,6) for s in(-1,1)]; p.grid(lambda u,v:((u-.5)*11*(1-.5*v)*(1),-16.5-5*v*(1-abs(2*u-1)),1+4*(1-v)),10,4,RE); p.lathe([(0,-.3),(2.1,-.2),(2.1,.2),(0,.3)],'EMIT_ffe6b0_5',18,'y',c=(0,-17.9,14.6)); word(p,'23',(0,-18.0,8.4),3,2) if False else [p.box((s*3.4,-20.6,5.4),(1.2,1.0,1.2),BK,.2) for s in(-1,1)]
for s in(-1,1): 
    with p.at(s*5.24,9,9.6,rz=s*pi/2): word(p,'OUT AND BACK',(0,-.03,0),9,1.6)
L('coach'); p=P('COACH'); p.box((0,0,5.2),(9,29,2),BK,.3); p.box((0,0,12),(9.6,28.6,12),'paint#7a1e22@s1',.5,3); p.grid(lambda u,v:((u-.5)*10.6,(v-.5)*30.4,18+2.4*math.cos((u-.5)*2.6)),12,2,'paint#d8ccac@s1'); p.box((0,0,18.1),(10.4,30.2,.5),'paint#d8ccac@s1',.1); [(p.grid(lambda u,v:(s*4.86,y-1.6+3.2*u,11.6+4.4*v),1,1,'EMIT_ffd9a0_1.5',flip=s<0)) for s in(-1,1) for y in(-10.6,-5.3,0,5.3,10.6)]; [p.box((s*4.84,0,10.2),(.12,27,.3),GD) for s in(-1,1)]; [wheel(p,s*4.8,y,2.4,CI) for s in(-1,1) for y in(-10,10)]; p.tube([(0,-17.4,5),(0,-14,5)],.4,CI,6)
L('truck'); p=P('TRUCK'); p.box((0,0,4.8),(9,24,1.6),BK,.3); [p.box(c,d,WD2,.15) for c,d in(((-4.6,0,9),(.7,24,7)),((4.6,0,9),(.7,24,7)),((0,-11.8,9),(9.4,.7,7)),((0,11.8,9),(9.4,.7,7)))]; r=random.Random(2); [rock(p,(r.uniform(-3.4,3.4),r.uniform(-10,10),9+r.uniform(0,3)),(r.uniform(1.4,2.6),)*3,'basalt@s0',i,9) for i in range(20)]; [wheel(p,s*4.8,y,2.4,CI) for s in(-1,1) for y in(-8,8)]; p.tube([(0,-15,5),(0,-11,5)],.4,CI,6)
def track(nm,L_,ang): # one length of it, along -y or round a bend of radius 62
    L(nm); p=P('N_TRACK'); f=(lambda t:(0,-L_*t,0)) if not ang else (lambda t:(62-62*math.cos(ang*t),-62*math.sin(ang*t),ang*t)); n_=12 if ang else 6
    for s in(-1,1):
        def ra(u,v): x,y,a=f(v); q=[(-.35,0),(-.35,.9),(.35,.9),(.35,0),(-.35,0)][int(u*4+1e-6)]; X=s*4.6+q[0]; return(x+X*math.cos(a),y+X*math.sin(a)*1,.7+q[1])
        p.grid(ra,4,n_ if ang else 1,ST,smooth=False)
    for i in range(n_): x,y,a=f((i+.5)/n_); p.box((x,y,.4),(13,1.9,.8),WD,.1,1,rot=(0,0,a))
track('rail',36,0); track('bend',0,pi/6)
# dolls who were company once; a bear without a head for it; tin soldier; the box
def doll(nm,dr,hair,seat):
    L(nm); p=P('DOLL'); r=random.Random(len(nm)); PO='slip#ead8c8@s0'; h0=21 if seat else 27
    p.grid(lambda u,v:(lambda a,r_:(r_*math.cos(a)*(1+.10*math.sin(a*11)*v),r_*math.sin(a)*(1+.10*math.sin(a*11)*v)*(1.0 if not seat else (1.7 if math.sin(a)<0 else 1.0)),h0-(16 if seat else 23)*v**.9))(u*2*pi,3.0+(9.6 if seat else 8.4)*v**.8),66,14,dr,closed_u=True); p.lathe([(3.0,h0),(3.6,h0+3),(4.0,h0+6),(2.6,h0+9),(1.3,h0+9.8),(1.2,h0+11)],dr,22,cap=False)
    for s in(-1,1): p.grid(lambda u,v:(lambda a,q:(s*(3.4+5.6*v)+math.cos(a)*q*.6*s,-2.4*v*v+math.sin(a)*q,h0+7.6-9.4*v+math.cos(a)*q*.7))(u*2*pi,1.8+1.3*math.sin(v*pi)-.8*v),14,8,dr,closed_u=True); p.lathe([(0,-1.9),(1.0,-1.2),(1.15,.4),(.8,1.8),(0,2.0)],PO,12,c=(s*9.2,-2.8,h0-3.0),rot=(.4,s*.3,0)); (p.tube([(s*3,-8,5),(s*3.4,-17,3.6),(s*3.6,-20.5,3.2)],1.8,PO,10,smoothn=2),p.lathe([(0,-2.2),(1.9,-1.4),(2.0,1),(1.4,2.4),(0,2.8)],BK,14,c=(s*3.6,-21,4.2))) if seat else p.lathe([(0,0),(2.0,0),(2.1,1.6),(1.5,5),(0,5)],BK,14,c=(s*3,-.6,0))
    h=P('A_head',(0,0,h0+10.4)); 
    def f(x,y,z): a=np.abs(x); d=ell(x,y,z,(0,0,5.6),(4.9,4.7,5.3)); d=smin(d,sg(x,y,z,(0,0,-1),(0,0,2),1.2,1.4),.8); d=smin(d,ell(a,y,z,(2.4,-2.9,3.9),(1.7,1.6,1.5)),.9); d=smin(d,ell(x,y,z,(0,-4.7,4.7),(.5,.6,.5)),.4); d=smax(d,-ell(a,y,z,(1.9,-4.7,6.2),(1.15,1.0,1.0)),.25); return smin(d,ell(x,y,z,(0,-4.35,2.9),(.8,.5,.35)),.2)
    flesh(h,f,(-6,-6,-1.6),(6,6,12),.24,PO,7000,mfn=lambda c,n:'PLAIN_a83a34_.4_0' if abs(c[0])<.8 and c[1]<-4.35 and abs(c[2]-2.95)<.40 else PO)
    for s in(-1,1): h.lathe([(0,-1),(.95,-.6),(1.05,0),(.95,.6),(0,1)],'PLAIN_f0ece4_.15_0',14,'y',c=(s*1.9,-3.7,6.2)); h.lathe([(0,0),(.52,0),(.5,.12),(0,.16)],'PLAIN_3a5a78_.1_0',12,'y',c=(s*1.9,-4.72,6.2),rot=(pi,0,0)); h.lathe([(0,0),(.25,0),(0,.06)],BK,8,'y',c=(s*1.9,-4.9,6.2),rot=(pi,0,0)); h.grid(lambda u,v:(s*1.9+(u-.5)*2.2,-4.45-.35*math.sin(u*pi)-.2*v,7.0+.5*math.sin(u*pi)+.1*v),6,1,hair)
    for i in range(46): a=-1.1+i*8.5/46 if False else (.62+i/45*5.05); rr=5.0; x,y=rr*math.cos(a-1.57+.0),rr*math.sin(a-1.57); L__=r.uniform(6,11); h.tube([(x*.35,y*.35,10.9),(x*.95,y*.95,9.0),(x*1.12,y*1.12,5),(x*1.18+.5*math.sin(i),y*1.18+.5*math.cos(i),8.5-L__)],.75,hair,5,smoothn=3)
doll('doll_a','damask#8a3a5a@s0','hair#5a3a20@s0',True); doll('doll_b','plaid@s0','hair#c89a4a@s0',True); doll('doll_c','linen#c8d0d8@s0','hair#20180f@s0',False)
L('soldier'); p=P('TIN'); p.box((0,0,.6),(11,9,1.2),GR if False else 'paint#2f6e4e@s1',.2); [p.lathe([(0,0),(1.9,0),(1.7,1.4),(1.5,10),(1.9,17),(0,17)],BK if False else 'PLAIN_1c2030_.35_0',14,c=(s*2.0,0,1.2)) for s in(-1,1)]; p.lathe([(3.6,17),(4.0,20),(3.2,23),(4.2,29),(3.6,32),(1.4,33),(1.3,34)],'PLAIN_b8261e_.3_0',22,cap=False); p.lathe([(0,34),(1.6,34.2),(2.4,36),(2.3,38.4),(0,39)],'PLAIN_e0b898_.4_0',18); p.lathe([(2.5,38),(3.3,40),(3.5,45),(2.6,48.6),(0,49.6)],'PLAIN_14120f_.8_0',20,cap=False); p.tube([(-2.4,-.3,36.6),(-2.2,-1.6,34.8),(2.2,-1.6,34.8),(2.4,-.3,36.6)],.14,GD,4,smoothn=3); [p.tube([(-3.6,-3.4,30.6-i*1.7),(3.6,-3.4,30.6-i*1.7)],.22,'PLAIN_e8e0d0_.4_0',5) for i in range(6)]; [p.lathe([(0,0),(.3,.1),(0,.3)],GD,8,'y',c=(0,-4.2,30.6-i*2.2),rot=(pi,0,0)) for i in range(5)]
for s in(-1,1): p.lathe([(0,-.5),(1.7,-.2),(1.8,.4),(0,.8)],GD,14,c=(s*4.2,0,31)); p.tube([(s*4.4,0,30.4),(s*5.2,.4,24.6),(s*(4.6 if s>0 else 4.8),-2.4 if s>0 else 0,19.6)],1.2,'PLAIN_b8261e_.3_0',10,smoothn=3); p.lathe([(0,-1),(1.0,0),(0,1.1)],'PLAIN_e8e0d0_.4_0',10,c=(s*4.7,-2.6 if s>0 else 0,19))
p.tube([(4.8,-3.2,18),(5.4,-2.8,46)],.5,WR,8); p.tube([(5.4,-2.8,46),(5.6,-2.7,56)],.22,ST,6)
L('ball'); p=P('BALL')
for i in range(8): p.grid(lambda u,v:(lambda a,b:(11*math.cos(b)*math.cos(a),11*math.cos(b)*math.sin(a),11+11*math.sin(b)))((i+u)*pi/4,(v-.5)*pi),6,18,['paint#b8322c@s0','paint#e8dcb8@s0','paint#2f5490@s0','paint#e8dcb8@s0'][i%4])
L('drumtoy'); p=P('DRUM'); p.lathe([(12,0),(12.6,.4),(12.6,2),(12,2.4),(12,13),(12.6,13.4),(12.6,15),(12,15.4)],'paint#b8322c@s1',44,cap=False); p.lathe([(0,.6),(12,.6)],IV,44,cap=False,rot=(0,0,0)); p.lathe([(0,15),(12,15)],IV,44,cap=False); [p.tube([(12.7*math.cos(a),12.7*math.sin(a),1.6),(12.4*math.cos(a+pi/12),12.4*math.sin(a+pi/12),13.8),(12.7*math.cos(a+pi/6),12.7*math.sin(a+pi/6),1.6)],.22,GD,5) for a in np.linspace(0,2*pi,13)[:-1]]; [p.tube([(-9,y,15.5),(10,y+3*s,16.4)],.45,WD2,7) and p.lathe([(0,-1),(1,0),(0,1.1)],WD2,10,c=(-9.4,y,15.7)) for s,y in((1,-3),(-1,3))]
L('door'); p=P('DOOR'); p.box((26,0,56),(52,2.4,112),'paint#d8d0b8@s1',.3,2); [(rail(p,[(26-19,z0),(26+19,z0),(26+19,z1),(26-19,z1)],[(0,1.0),(0,1.9),(1.2,2.1),(2.0,1.0)],'paint#c4bca2@s1')) for z0,z1 in((8,50),(58,104))]; p.lathe([(0,0),(1.4,0),(1.0,1.6),(2.4,2.8),(2.6,4),(0,5)],BR,20,'y',c=(47,-1.2,54),rot=(pi,0,0)); [p.box((.4,-1.0,z),(1.6,1.0,7),BR,.1) for z in(16,96)]; word(p,'KEEP SHUT',(26,-1.3,54),22,3.2)
finish('rooms2',7,16,5.0)
