"""The House Underneath: the Wine Cellar, the Mushroom Cellar and the Hearth. rooms3.py [NAME] [look]. x across, -y is the front, z up; a thing stands on z=0"""
from roomkit import *
SP[0]=600
OK_='barnwood#b08a5c@s1'; OKD='barnwood#7a5c40@s2'; HO='rustmetal@s2'; GL='GLASS_1c3a24'; WAX='slip#e6d6b0@s0'
# ================================================================ the Wine Cellar
def barrel(p,R_,L_,m=OK_,n=26,hoops=(.06,.17,.36,.64,.83,.94),face=True,bul=.14): # lying, its head to -y
    rr=lambda v:R_*(1-bul*(2*v-1)**2)
    for i in range(n): # staves, each its own board
        a0,a1=i*2*pi/n,(i+1)*2*pi/n; o=R(-.05,.05)*R_*.12; p.grid(lambda u,v:(lambda a,q:(q*math.cos(a),L_*(v-.5),q*math.sin(a)))(a0+(a1-a0)*(.02+.96*u),(rr(v)+o)*(1-.010*(2*u-1)**2)),2,12,m if i%5 else OKD)
    p.grid(lambda u,v:(lambda q:(q*math.cos(u*2*pi),L_*(v-.5),q*math.sin(u*2*pi)))(rr(v)*.985),n,8,BK,closed_u=True)
    for h in hoops: q=rr(h)+.02*R_; w=.035*L_; p.lathe([(q*.985,-w/2),(q+.02*R_,-w/2),(q+.02*R_,w/2),(q*.985,w/2)],HO,48,'y',c=(0,L_*(h-.5),0),cap=False); a=R(0,6.28); [p.lathe([(0,0),(.035*R_,0),(.02*R_,.03*R_),(0,.035*R_)],HO,8,'x',c=((q+.02*R_)*math.cos(a+d),L_*(h-.5),(q+.02*R_)*math.sin(a+d)),rot=(0,-a-d,0)) for d in(-.03,.03)]
    if face:
        q=rr(0)*.955; nb=9
        for s in(-1,1):
            for i in range(nb): x0,x1=-q+i*2*q/nb,-q+(i+1)*2*q/nb; e=lambda x:math.sqrt(max(0,q*q-x*x)); p.grid(lambda u,v:(lambda x:(x,s*(L_/2-.055*L_),(2*v-1)*e(x)))(x0+.03+(x1-x0-.06)*u),3,1,m,flip=s>0)
        p.grid(lambda u,v:(q*math.cos(u*2*pi)*v,-(L_/2-.065*L_),q*math.sin(u*2*pi)*v),32,1,BK,closed_u=True)
def tap(p,c,k): # brass, and it drips
    with p.at(*c,sc=k): p.lathe([(0,0),(.9,0),(.95,-.5),(.6,-.8),(.55,-2.6),(.9,-2.9),(.9,-4.6),(.55,-4.9),(.5,-5.6),(0,-5.6)],BR,16,'y'); p.tube([(0,-5.2,0),(0,-6.6,-.2),(0,-7.2,-1.2),(0,-7.2,-2.2)],.55,BR,10,smoothn=3); p.lathe([(.45,0),(.45,2.4),(.7,2.6),(.7,3),(0,3.2)],BR,12,c=(0,-3.8,.6)); p.tube([(-1.6,-3.8,3.4),(1.6,-3.8,3.4)],.36,BR,8)
def cradle(p,R_,L_): [(p.grid(lambda u,v:((u-.5)*R_*1.7,y+(v-.5)*L_*.10,max(.0,R_*1.02-math.sqrt(max(0,R_*R_*1.0-((u-.5)*R_*1.7)**2)))),14,1,OKD),p.box((0,y,-.02*R_),(R_*1.8,L_*.12,R_*.12),OKD,.1),p.grid(lambda u,v:((u-.5)*R_*1.7,y-L_*.05,v*max(.0,R_*1.02-math.sqrt(max(0,R_*R_-((u-.5)*R_*1.7)**2)))),14,1,OKD),p.grid(lambda u,v:((u-.5)*R_*1.7,y+L_*.05,v*max(.0,R_*1.02-math.sqrt(max(0,R_*R_-((u-.5)*R_*1.7)**2)))),14,1,OKD,flip=True)) for y in(-L_*.3,L_*.3)]
for k,(nm,t1,t2) in enumerate((('cask_a','THURSDAY','NOT YET'),('cask_b','REGRET','GOOD YEAR'),('cask_c','TARN','DO NOT SHAKE'),('cask_d','1 of 1','FOR LATER'))):
    L(nm); p=P('CASK'); cradle(p,13,31)
    with p.at(0,0,13.6): barrel(p,13,31); tap(p,(0,-13.6,-7.6),.62); word(p,t1+'~' if False else t1,(0,-14.0,3.4),13,3.4); word(p,t2,(0,-14.0,-1.4),9,1.8); p.lathe([(0,0),(1.0,0),(1.1,.8),(0,1.2)],WD2,12,c=(0,0,12.8)); 
    if k==1: p.lathe([(0,0),(1.9,0),(2.2,2.4),(2.0,2.4),(1.8,.3),(0,.3)],HO,18,c=(0,-19.4,0),cap=False); p.lathe([(0,1.4),(2.0,1.4)],'PLAIN_3a0a10_.05_0',18,c=(0,-19.4,0),cap=False)
L('keg'); p=P('CASK'); cradle(p,6.4,14)
with p.at(0,0,6.7): barrel(p,6.4,14,n=20,hoops=(.08,.28,.72,.92)); tap(p,(0,-6.2,-3.4),.36)
L('keg_up'); p=P('CASK')
with p.at(0,0,8,rx=pi/2): barrel(p,6.4,16,n=20,hoops=(.08,.28,.72,.92))
p.lathe([(0,0),(2.4,0),(2.6,.5),(1.3,1),(1.2,5.4),(0,5.4)],WAX,16,c=(1.4,.6,15.2)); p.lathe([(0,0),(.5,.6),(.42,1.5),(0,3)],'EMIT_ffd08a_7',8,c=(1.4,.6,20.8)); p.lathe([(0,0),(1.5,.0),(1.6,.3),(.3,.5),(.3,2.6),(1.5,3.6),(1.7,5.4),(1.55,5.5),(1.3,3.8),(0,3)],'GLASS_clear',20,c=(-2.6,-1.4,15.2),cap=False)
# the Great One. It has a face, for company, and it is asleep, for years
L('tun'); p=P('TUN'); TR,TL=32.,50.
for y in(-14,14): p.box((0,y,3),(58,7,6),OKD,.4); [p.grid(lambda u,v:(s*(12+17*u),y-3.5+7*v,6+max(0,TR*1.0-math.sqrt(max(0,TR*TR-(12+17*u)**2)))),8,1,OKD,flip=s<0) for s in(-1,1)]; [p.grid(lambda u,v:(s*(12+17*u),y+e*3.5,6+v*max(0,TR-math.sqrt(max(0,TR*TR-(12+17*u)**2)))),8,1,OKD,flip=(s*e)>0) for s in(-1,1) for e in(-1,1)]
with p.at(0,0,TR+5): barrel(p,TR,TL,n=44,hoops=(.04,.10,.18,.36,.64,.82,.90,.96),bul=.12)
def tface(x,y,z): # relief, out of -y. Centre of the head at 0,0
    a=np.abs(x); r=np.sqrt(x*x+z*z); d=ell(x,y,z,(0,5.5,0),(23,9.5,24)); d=smin(d,ell(a,y,z,(10.6,-1.0,-5),(7.2,5.4,6.4)),2.4); d=smin(d,ell(x,y,z,(0,-4.4,-1.2),(4.4,6.0,4.6)),2.0); d=smin(d,sg(x,y,z,(0,-3.0,9),(0,-4.8,0),2.0,3.0),2.0); d=smin(d,sg(a,y,z,(3.4,-3.6,10.4),(14.6,-.8,9.0),2.0,1.5),1.6); d=smax(d,-ell(a,y,z,(8.2,-5.0,5.0),(4.8,3.4,3.2)),1.2); d=smin(d,ell(a,y,z,(8.2,-1.4,4.6),(4.6,2.6,3.0)),.5)
    d=smin(d,ell(x,y,z,(0,-2.4,-10.4),(7.4,4.0,2.4)),1.0); d=smin(d,ell(x,y,z,(0,-2.0,-14.4),(6.0,4.0,2.6)),1.0); d=smax(d,-sg(x,y,z,(-1.6,-6.8,-12.5),(1.6,-6.8,-12.5),1.5,1.5),.5); d+=.22*np.sin(x*.9+np.sin(z*.22)*2.4)*.5
    b=ell(x,y,z,(0,-1.2,-20),(15,4.6,8)); d=smin(d,b+.9*np.sin(x*1.2+2*np.sin(z*.4)),2.0); return smax(d,y-1.0,.5)
with p.at(0,-23.2,TR+6): flesh(p,tface,(-26,-12,-30),(26,2,26),.62,'wood#a87a4a@s1',15000); tap(p,(0,-6.4,-12.4),1.5)
r=random.Random(3) # leaves and grapes about it
for i in range(34):
    a=-1.35+i/33*(2*pi-1.7)+.55*0-.2; a=pi/2+(i/33-.5)*4.6; cx,cz=25.4*math.cos(a),25.4*math.sin(a)
    with p.at(cx,-24.6,TR+6+cz,ry=-a+r.uniform(-.5,.5)): p.grid(lambda u,v:(lambda t:((v**.9)*(3.4+1.7*abs(math.sin(t*2.5)))*math.cos(t),-1.6*math.sin(v*pi*.8)-.4,(v**.9)*(3.4+1.7*abs(math.sin(t*2.5)))*math.sin(t)))(u*2*pi),20,3,'wood#7a5a30@s1',closed_u=True,flip=True)
    if i%4==1: [p.lathe([(0,-1.1),(.95,-.5),(1.1,0),(.95,.5),(0,1.1)],'wood#8a4a4a@s1',10,c=(cx*.93+r.uniform(-1.8,1.8),-26.6-r.uniform(0,1.2),TR+6+cz-1.8-q*1.35+r.uniform(-.4,.4))) for q in range(5) for _ in range(max(1,3-q//2))]
e=P('A_lids',(0,-24.9,TR+11.0)); [e.grid(lambda u,v:(lambda t,b:(s*8.2+4.5*math.cos(t)*math.cos(b),-3.1*math.cos(b)*math.sin(t)-.6,-.3+2.9*math.sin(b)))(u*pi,(-.5+v)*pi*.98),16,8,'wood#8a6238@s1') for s in(-1,1)]; [e.tube([(s*8.2+4.3*math.cos(t),-.9-2.9*math.sin(t),-1.0-1.2*math.sin(t)) for t in np.linspace(.1,pi-.1,14)],.22,BK,4) for s in(-1,1)]
y_=P('N_eyes',(0,-24.9,TR+11.0)); [y_.lathe([(0,-2.2),(1.6,-1.6),(2.3,0),(0,.4)],'EMIT_d8a040_1.6',18,'y',c=(s*8.2,-.2,-.2)) for s in(-1,1)]; [y_.lathe([(0,0),(.9,.1),(0,.3)],BK,12,'y',c=(s*8.2,-2.3,-.2),rot=(pi,0,0)) for s in(-1,1)]
with p.at(20,-27,0): p.box((0,0,8),(8,1,16),OKD,.2); [p.box((x,-.6,8),(1.6,.3,15),OK_,.06) for x in(-2.4,0,2.4)]; p.lathe([(0,0),(.6,.0),(.4,.7),(0,.9)],BR,10,'y',c=(-3,-.8,8),rot=(pi,0,0)); word(p,'CELLARER',(0,-1.0,17.4),7,1.3); p.box((0,-.8,17.4),(7.6,.3,1.8),BR,.05)
# a rack: lozenges, with the ends of bottles in them
def bott(p,c,k,m,rot=(0,0,0),cork=True,wax=None): 
    with p.at(*c,*rot,sc=k): p.lathe([(0,.5),(1.4,.1),(1.9,.3),(1.95,1),(1.95,7.6),(1.5,9),(.72,10.2),(.62,12.8),(.78,12.9),(.78,13.3),(.62,13.3)],m,20,cap=False); cork and p.lathe([(0,0),(.6,0),(.62,1.0),(0,1.0)],wax or WD2,12,c=(0,0,12.6)); p.grid(lambda u,v:(1.98*math.sin((u-.5)*2.2),-1.98*math.cos((u-.5)*2.2),2.6+3.6*v),8,1,'PLAIN_ded2b0_.9_0')
L('rack'); p=P('RACK'); r=random.Random(6); W_,H_=40,43
for s in(-1,1): p.box((s*W_/2,0,H_/2),(1.6,13,H_),OKD,.15)
p.box((0,0,.8),(W_,13,1.6),OKD,.15); p.box((0,0,H_),(W_+3,14.6,1.6),OKD,.2); ST_=9.5
for i in range(-5,6):
    for s in(-1,1): # slats, cut to the frame
        pts=[]; x0=i*ST_
        a=(max(-W_/2,min(W_/2,x0-s*0)),0); t0=0; z=lambda x:(x-x0)*s; lo=max(min((0-0)*s+x0,(H_)*s+x0),-W_/2); hi=min(max(x0,H_*s+x0),W_/2)
        if hi-lo<1: continue
        zl,zh=z(lo),z(hi); [p.box(((lo+hi)/2,y,(zl+zh)/2),(math.hypot(hi-lo,zh-zl),.9,.9),OK_,.08,1,rot=(0,-math.atan2(zh-zl,hi-lo),0)) for y in(-5.6,5.4)]
for i in range(-5,6):
    for j in range(0,10):
        if (i+j)%2: continue
        x=i*ST_/2; z=ST_/2*j+ST_/2-.2
        if abs(x)>W_/2-4 or z>H_-5 or z<4: continue
        for q in range(r.choice((0,1,2,3,3))): bott(p,(x+(0,-1.5,1.5)[q]*1.05,4.8,z-2.4+(0,1.75,1.75)[q]),.74,'GLASS_1c3a24' if r.random()<.7 else 'GLASS_3a1c10',(pi/2,r.uniform(0,6),0),True,'PLAIN_8a1c20_.5_0' if r.random()<.4 else None)
L('wine_a'); p=P('BOTTLE'); bott(p,(0,0,0),1.35,'GLASS_1c3a24',(0,0,0),True,'PLAIN_8a1c20_.5_0'); word(p,'23~',(0,-2.80,6.2),2.2,1.6); L('wine_b'); p=P('BOTTLE'); bott(p,(0,0,2.6),1.35,'GLASS_1c3a24',(pi/2+.02,2.,0),False)
p.grid(lambda u,v:(lambda t,q:(q*math.cos(t)*(1.7+.5*math.sin(t*3+1)),-22+q*math.sin(t)*(1.0+.2*math.sin(t*2)),.10))(u*2*pi,v*4.6),28,2,'PLAIN_4a0a14_.05_0',closed_u=True)
L('goblet'); p=P('GLASS'); p.lathe([(0,.3),(4,.05),(4.2,.25),(.8,.8),(.5,1.6),(.5,7.6),(1.2,8.6),(4.2,11.4),(5.0,15),(4.4,19.4),(4.2,19.4),(4.8,15),(4.0,11.7),(0,9.2)],'GLASS_clear',32,cap=False); p.lathe([(0,9.3),(3.9,11.8),(4.55,14),(0,14)],'PLAIN_5a0c18_.05_0',30,cap=False)
L('corks'); p=P('CORKS'); r=random.Random(8); [p.lathe([(0,0),(1.15,0),(1.3,.3),(1.25,3.4),(1.0,3.8),(0,3.8)],'wood#c8a070@s1',12,c=(r.gauss(0,6),r.gauss(0,5),r.uniform(1,2.4)),rot=(pi/2+r.uniform(-.3,.3),0,r.uniform(0,6))) for _ in range(26)]
L('candle'); p=P('BOTTLE'); bott(p,(0,0,0),1.1,'GLASS_1c3a24',(0,0,0),False); p.lathe([(0,0),(.95,0),(.9,5.4),(.5,5.8),(0,5.6)],WAX,14,c=(0,0,14)); r=random.Random(4); [p.tube([(.75*math.cos(a),.75*math.sin(a),17),(1.05*math.cos(a),1.05*math.sin(a),13.8),((1.0+q*.6)*math.cos(a),(1.0+q*.6)*math.sin(a),12-3*q),(2.2*math.cos(a+.2),2.2*math.sin(a+.2),9.4-6*q)],.34+.2*q,WAX,6,smoothn=3) for a,q in((r.uniform(0,6.28),r.random()) for _ in range(13))]; p.lathe([(0,0),(.55,.7),(.45,1.8),(0,3.6)],'EMIT_ffcf88_8',10,c=(0,0,20.2))
L('press'); p=P('PRESS'); [beam(p,(s*17,0,0),(s*17,0,46),4,5,OKD,s,8) for s in(-1,1)]; p.box((0,0,43),(44,6.5,6),OKD,.4,2); p.box((0,0,2.6),(42,30,3.4),OKD,.4,2); [p.box((14*math.cos(a),14*math.sin(a),14.6),(.9,3.0,20),OK_,.15,1,rot=(0,0,a)) for a in np.linspace(0,2*pi,25)[:-1]]; [p.lathe([(14.5,z-.7),(15,z-.7),(15,z+.7),(14.5,z+.7)],HO,40,cap=False) for z in(8,21)]; p.lathe([(0,4.5),(13.6,4.5),(13.6,16),(0,17)],'PLAIN_3a1024_.5_0',30); p.box((0,-18.4,3.6),(5,8,1.0),OKD); s_=P('A_screw',(0,0,24)); s_.tube([(0,0,0),(0,0,34)],2.1,HO,14); [s_.tube([(2.3*math.cos(t),2.3*math.sin(t),2+t*.62) for t in np.linspace(o,o+16*pi/2+12,90)],.42,HO,5) for o in(0,)]; s_.lathe([(0,-6),(13.2,-6),(13.2,-3.2),(4,-2.4),(3,.4),(0,.4)],OK_,30); s_.tube([(-15,0,33.6),(15,0,33.6)],.9,OKD,8)
# ================================================================ the Mushroom Cellar
CS='slip#d8ccb0@s1'; GI='PLAIN_c8a47a_.8_0'
def shroom(p,c,h,R_,cap,mc,ms=CS,mg=GI,rs=.12,bend=(0,0),tilt=(0,0),ng=48,ring=False,warts=0,seed=0,wob=.05,det=1.): # cap: list of (radius share, height share) from the crown to the rim, heights in cap radii
    r=random.Random(seed); x0,y0,z0=c; Tp=V((x0+bend[0],y0+bend[1],z0+h)); f0=seed*1.7
    st=lambda v:V((x0,y0,z0)).lerp(Tp,v)+V((bend[0]*.55*(math.sin(v*pi/2)-v),bend[1]*.55*(math.sin(v*pi/2)-v),0)); sr=lambda v:R_*rs*(1.0+.55*math.exp(-v*9)+.25*(1-v))*(1+.0)
    p.grid(lambda u,v:(lambda a,q:tuple(st(v)+V((q*math.cos(a),q*math.sin(a),0))))(u*2*pi,sr(v)*(1+.05*math.sin(u*2*pi*7+v*3))),max(7,int(20*det)),max(4,int(12*det)),ms,closed_u=True)
    P_=[(a,b) for a,b in cap]; n=len(P_)-1
    def pf(v): k=min(n-1,int(v*n)); t=v*n-k; q=[P_[max(0,min(n,k+j))] for j in(-1,0,1,2)]; return tuple(.5*((2*q[1][i])+(q[2][i]-q[0][i])*t+(2*q[0][i]-5*q[1][i]+4*q[2][i]-q[3][i])*t*t+(3*q[1][i]-q[0][i]-3*q[2][i]+q[3][i])*t**3) for i in(0,1))
    wb=lambda a,q:1+wob*q*(math.sin(a*3+f0)+.6*math.sin(a*5+f0*2)+.4*math.sin(a*9+f0)); hz=lambda a,q:R_*wob*1.1*q*q*(math.sin(a*2+f0)+.7*math.sin(a*4+f0*3))
    def ct(a,q,z): x,y=q*R_*wb(a,q)*math.cos(a),q*R_*wb(a,q)*math.sin(a); zz=z*R_+hz(a,q); return V((x,y,zz-(-x*tilt[0]-y*tilt[1])))+Tp
    p.grid(lambda u,v:(lambda q:tuple(ct(u*2*pi,max(0,q[0]),q[1])))(pf(v)),int(56*det),int(22*det),mc,closed_u=True,flip=True)
    ez,ei=P_[-1][1],P_[-1][0]; ue=lambda q:(ez+(0.02-ez)*(1-((q-rs)/(ei-rs)))**.8 if True else 0) # underside, rim to stalk
    _q=[pf(x/160) for x in range(161)]; _k=max(range(161),key=lambda i:_q[i][0]); _x=[max(0,e[0]) for e in _q[:_k+1]]; _x=list(np.maximum.accumulate(_x)); _y=[e[1] for e in _q[:_k+1]]
    top=lambda q:float(np.interp(q,_x,_y)); un=lambda q,o:min(ue(q)+o,top(q)-.004-.030*min(1,max(0,(ei-q)/.12))) # nothing that hangs under the hat comes out through it
    p.grid(lambda u,v:(lambda q:tuple(ct(u*2*pi,q,un(q,.055))))(ei+(rs*.6-ei)*v),int(56*det),max(3,int(6*det)),mg,closed_u=True,flip=True)
    if ng:
        for i in range(ng):
            a=i*2*pi/ng+r.uniform(-.02,.02); lo=.0 if i%2==0 else .42; g=lambda u,v,s:(lambda q:ct(a+s*.006,q,un(q,.05)-v*(.13*math.sin(max(.0,min(1,u*1.02))*pi*.9+.12)*min(1,u*5)+.004)))(ei*.975+(rs*.9-ei*.975)*(1-lo)*u); [p.grid(lambda u,v:tuple(g(u,v,s)),max(3,int(6*det)),1,mg,flip=s>0) for s in(-1,1)]
    if ring: sheet2(p,lambda u,v:(lambda a,b,q:tuple(b+V((q*math.cos(a),q*math.sin(a),0))))(u*2*pi,st(.72)+V((0,0,-R_*.17*v**1.4+.02*R_*math.sin(u*2*pi*6)*v)),sr(.72)*(1.0+1.5*v)),32,5,ms,None,.12,closed_u=True)
    for _ in range(warts): a=r.uniform(0,6.28); v=r.uniform(.06,.86); q=pf(v); k=R_*r.uniform(.035,.075); C=ct(a,q[0],q[1]); p.lathe([(0,k*.55),(k*.6,k*.45),(k,0),(k*.8,-k*.3)],'slip#e8dcc4@s0',7,c=tuple(C),rot=(math.sin(a)*-q[0]*.7,math.cos(a)*q[0]*.7,0),cap=False)
    return Tp
PAR=[(0,.42),(.12,.41),(.30,.33),(.6,.22),(.88,.08),(1.0,-.04)]; DOM=[(0,.78),(.35,.72),(.7,.48),(.93,.18),(1.0,-.06),(.96,-.12)]; FLA=[(0,.12),(.25,.17),(.6,.20),(.85,.14),(1,.0)]; CON=[(0,1.7),(.16,1.62),(.36,1.2),(.62,.55),(.86,-.05),(1.0,-.5)]; FUN=[(0,-.35),(.2,-.22),(.5,.05),(.8,.24),(1.0,.22)]; BUN=[(0,.62),(.4,.58),(.8,.36),(1.0,.05),(.94,-.12)]
L('tall_a'); p=P('CAP'); shroom(p,(0,0,-1),60,27,PAR,'soap#b08a5c@s1',ng=64,rs=.085,bend=(4,1),tilt=(.10,.05),ring=True,warts=46,seed=1)
L('tall_b'); p=P('CAP'); shroom(p,(0,0,-1),40,12.5,CON,'felt#c8bcae@s1',mg='PLAIN_1c1820_.5_0',ng=44,rs=.15,bend=(-3,0),tilt=(-.08,.0),ring=True,seed=2,wob=.03); r=random.Random(2); [(lambda a,l:(p.tube([(-3+12.4*math.cos(a),12.4*math.sin(a),34.5),(-3+12.6*math.cos(a),12.6*math.sin(a),33-l)],.16,'PLAIN_1c1820_.1_0',5),p.lathe([(0,-.7),(.45,-.3),(.3,.3),(0,.9)],'PLAIN_1c1820_.05_0',8,c=(-3+12.6*math.cos(a),12.6*math.sin(a),33-l))))(r.uniform(0,6.28),r.uniform(1,9)) for _ in range(26)]
L('tall_c'); p=P('CAP'); shroom(p,(0,0,-1),26,21,BUN,'soap#8a4426@s0',ms='slip#c8a87a@s1',mg='PLAIN_c8a850_.9_0',ng=0,rs=.30,tilt=(.05,-.04),seed=3)
L('tall_d'); p=P('CAP'); shroom(p,(0,0,-1),46,19,DOM,'slip#b8302a@s0',ng=52,rs=.12,bend=(2,-2),tilt=(-.10,.06),ring=True,warts=60,seed=4,wob=.02)
L('tall_e'); p=P('CAP'); [shroom(p,(x,y,-1),h,R_,FUN,'felt#d08a3a@s1',ms='felt#d8a050@s1',mg='PLAIN_d89a4a_.8_0',ng=26,det=.75,rs=.20,bend=(x*.3,y*.3),tilt=(-x*.02,-y*.02),seed=5+i,wob=.09) for i,(x,y,h,R_) in enumerate(((0,0,30,14),(9,-6,20,10),(-9,-4,23,9),(3,9,15,8)))]
L('clump'); p=P('CAP'); r=random.Random(12); [(lambda a,q,h:shroom(p,(q*math.cos(a),q*math.sin(a),-1),h,h*.22+.6,DOM if r.random()<.6 else BUN,'soap#c88a3c@s0',ms='slip#d8c49a@s0',ng=12,det=.42,rs=.15,bend=(q*.7*math.cos(a),q*.7*math.sin(a)),tilt=(-.2*math.cos(a),-.2*math.sin(a)),seed=i,wob=.02))(r.uniform(0,6.28),r.random()**.6*5.6,r.uniform(5,19)) for i in range(17)]
# lamps: the ones that glow, and they do it for somebody
L('glim'); p=P('CAP'); r=random.Random(5)
for i in range(9): a=r.uniform(0,6.28); q=r.random()**.5*6; h=r.uniform(8,21); Tp=shroom(p,(q*math.cos(a),q*math.sin(a),-1),h,h*.17+.9,CON if i%3 else DOM,'EMIT_86e0c0_.55',ms='EMIT_3c7a70_.22',mg='EMIT_b8ffe0_2.0',ng=12,det=.42,rs=.10,bend=(q*.6*math.cos(a),q*.6*math.sin(a)),seed=i,wob=.03)
# the bride: a lace veil, let down overnight
L('veil'); p=P('STEM'); p.lathe([(0,0),(6,0),(6.6,2),(5.4,5),(3.0,6),(2.6,20),(2.3,36),(1.6,37)],'slip#ece4d4@s0',22); flesh(p,lambda x,y,z:(lambda a,h:smax(ell(x,y,z,(0,0,37.5),(5.2,5.2,7.4))+.45*(1-np.clip(np.abs(np.sin(a*5+np.floor(h)*.5*pi)*np.sin(h*pi))*1.6,0,1)),-(z-33.5),.3))(np.arctan2(y,x),z*.42),(-7,-7,32),(7,7,46),.36,'soap#6a5a34@s0',5000)
n=P('N_veil'); LA='slip#f0e8d8@s0'; NN,MM=30,17
def vp(i,j,o=0): a=(i+(.5 if j%2 else 0)+o)*2*pi/NN; v=j/MM; q=4.6+13.2*v**.75+.8*math.sin(a*7)*v; return(q*math.cos(a),q*math.sin(a),36-31.5*v**1.12+1.0*math.cos(a*7)*v)
for j in range(MM):
    for i in range(NN): n.tube([vp(i,j),vp(i,j+1)],.27*(1-.3*j/MM),LA,4,cap=False); n.tube([vp(i,j),vp(i-1 if j%2==0 else i+1,j+1)],.27*(1-.3*j/MM),LA,4,cap=False)
for i in range(NN): a=vp(i,MM); b=vp(i+1,MM); m=(V(a)+V(b))/2; n.tube([a,m+V((0,0,-1.1)),b],.30,LA,4,smoothn=3,cap=False)
# brackets: shelves one could stand on
L('bracket'); p=P('SHELF')
for i,(x,z,k) in enumerate(((0,0,1.),(9,13,.72),(-7,22,.6),(3,30,.42))):
    def br(u,v,o=0): a=u*pi; q=17*k*v*(1+.07*math.sin(a*5+i)+.05*math.sin(a*11)); return(x+q*1.15*math.cos(a),1-q*math.sin(a)*.95,z+(3.0*k*(1-v**2)+.6*k*math.sin(v*14)*(v>.2)-o*(4.6*k*(1-v)**.7+.5)))
    p.grid(br,34,16,'bark#b88a5a@s1',flip=True,mfn=lambda u,v:'slip#e8dcc0@s0' if v>.90 else 'soap#a86a3a@s0' if int(v*7)%2 else 'soap#6a4026@s0'); p.grid(lambda u,v:br(u,v,1),34,8,'slip#e0d4bc@s0'); p.grid(lambda u,v:br(u,1,v),34,1,'slip#e8dcc0@s0',flip=False)
L('morel'); p=P('MOREL'); cl_=lambda x,y,z:(lambda a:np.abs(np.sin(a*4.5+np.floor(z*.26)*.9*pi)*np.sin(z*.26*pi)))(np.arctan2(y,x)); flesh(p,lambda x,y,z:smin(ell(x,y,z,(0,0,20),(8.6,8.6,12.5))+1.9*np.clip(cl_(x,y,z)*1.7,0,1)-.7,sg(x,y,z,(0,0,-1),(0,0,14),4.6,3.8),1.4),(-11,-11,-1),(11,11,35),.55,'leather#a88a5a@s1',12000,mfn=lambda c,n:'slip#d8ccb0@s1' if c[2]<8 else None)if False else flesh(p,lambda x,y,z:smin(ell(x,y,z,(0,0,20),(8.6,8.6,12.5))+1.9*np.clip(cl_(x,y,z)*1.7,0,1)-.7,sg(x,y,z,(0,0,-1),(0,0,14),4.6,3.8),1.4),(-11,-11,-1),(11,11,35),.55,'soap#a88a58@s1',12000)
L('puffball'); p=P('PUFF'); flesh(p,lambda x,y,z:smax(ell(x,y,z,(0,0,8),(11,10.4,9.4))+.35*np.sin(np.arctan2(y,x)*9)*np.clip((6-z)/8,0,1),-ell(x,y,z,(1,-1,17.4),(2.6,2.2,2.6)),.8),(-13,-13,-2),(13,13,19),.6,'slip#d8ccb4@s1',5000); p.lathe([(0,0),(2.2,0),(2.4,1.4)],BK,14,c=(1,-1,14.6),cap=False)
# a log to go through, and what lives on it
L('log'); p=P('LOG'); r=random.Random(14); LG=86.
def lg(u,v,R_): a=u*2*pi; e=1.6*math.sin(a*3+1)+1.2*math.sin(a*7); y=(v-.5)*(LG+(3.4*math.sin(a*2)+2.6*math.sin(a*5+1))*(1 if v>.5 else -1)*abs(2*v-1)**6); q=R_*(1+.05*math.sin(a*3+y*.04)+.04*math.sin(a*8+y*.09)); return(q*math.cos(a)+3*math.sin(y*.03),y,11.4+q*math.sin(a))
p.grid(lambda u,v:lg(u,v,15.6),60,30,'bark@s2',closed_u=True); p.grid(lambda u,v:lg(u,v,11.6),40,20,'barnwood#4a3a2a@s2',closed_u=True,flip=True); [p.grid(lambda u,v:(lambda a,b:tuple(b[i]+(a[i]-b[i])*v for i in range(3)))(lg(u,e,15.6),lg(u,e,11.6)),60,2,'planks#b8946a@s1',closed_u=True,flip=e<.5) for e in(0,1)]; p.tube([(9,-14,22),(17,-18,30),(20,-20,40)],3.0,'bark@s2',10,smoothn=3)
for i in range(16): a=r.uniform(.4,2.6); y=r.uniform(-38,38); q=lg(a/(2*pi),y/LG+.5,15.4); k=r.uniform(2.4,5.6); p.grid(lambda u,v:(q[0]+math.cos(a)*k*math.sin(u*pi)*v*1.1,q[1]+k*1.2*math.cos(u*pi)*v,q[2]+k*.28*(1-v*v)+math.sin(a)*k*.4*math.sin(u*pi)*v),12,4,'soap#c88a4a@s0',flip=math.cos(a)>0); p.grid(lambda u,v:(q[0]+math.cos(a)*k*math.sin(u*pi)*v*1.1,q[1]+k*1.2*math.cos(u*pi)*v,q[2]-.25*k*(1-v)+math.sin(a)*k*.4*math.sin(u*pi)*v),12,3,'slip#e0d4bc@s0',flip=math.cos(a)<0)
# somebody comes down and picks them
L('trug'); p=P('BASKET'); r=random.Random(3); WK='wicker#a8824e@s1'
bw=lambda a,v:((17+4.5*v)*1.25*math.cos(a),(12+3.4*v)*math.sin(a),16*v)
for j in range(15): p.tube([(lambda q:(q[0]*(1+.018*math.sin(i*pi+j*pi)),q[1]*(1+.018*math.sin(i*pi+j*pi)),q[2]+.4))(bw(i*2*pi/44,j/15)) for i in range(44)],.58,WK,5,closed=True)
for i in range(22): a=i*2*pi/22; p.tube([bw(a,0),bw(a,.5),bw(a,1.03)],.48,WD2,5)
p.grid(lambda u,v:(bw(u*2*pi,0)[0]*v,bw(u*2*pi,0)[1]*v,.5),30,2,WK,closed_u=True); p.tube([(lambda q:(q[0]*1.02,q[1]*1.02,16.6))(bw(t,1)) for t in np.linspace(0,2*pi,49)[:-1]],1.2,WK,8,closed=True); p.tube([(0,-15.2,13),(0,-15.6,26),(0,-9,38),(0,0,41),(0,9,38),(0,15.6,26),(0,15.2,13)],1.1,WD2,8,smoothn=4)
for i in range(13): a=r.uniform(0,6.28); q=r.random()**.6*.82; c=bw(a,.8); k=r.uniform(.7,1.4); 
r=random.Random(3)
for i in range(11):
    a=r.uniform(0,6.28); q=r.random()**.6*.78; x,y=20*q*math.cos(a),13*q*math.sin(a)
    with p.at(x,y,9+3*r.random(),rx=r.uniform(-1.6,1.6),ry=r.uniform(-1.6,1.6)): shroom(p,(0,0,0),7,r.uniform(3.8,6.4),r.choice((BUN,DOM,FLA)),r.choice(('soap#b08a5c@s0','soap#8a4426@s0','slip#b8302a@s0')),ng=12,det=.5,rs=.2,seed=i)
L('knife'); p=P('KNIFE'); p.grid(lambda u,v:(-1.7+3.4*u*(1-max(0,v-.75)**2*14) if v<.99 else -1.7,-30*v,.95),6,14,ST) ; [p.grid(lambda u,v:(lambda x:(x,-30*v,.6+s*.42*(1-u)**1.0))(-1.8+(3.7*(1-max(0,(v-.70)/.30)**2.2))*u),5,18,ST,flip=s<0) for s in(-1,1)]; p.tube([(0,0,.6),(0,10,.9),(-.6,20,.6)],1.7,WR,12,smoothn=3); [p.lathe([(1.85,y-.3),(2.0,y),(1.85,y+.3)],BR,16,'y',c=(0,0,.75),cap=False) for y in(.6,2.4)]
# tea has been laid. The chairs are the wrong height for you
L('tea'); p=P('TEA'); shroom(p,(0,0,-1),13,20,FLA,'slip#b87a5a@s0',ng=40,rs=.18,seed=9,wob=.02,warts=0); r=random.Random(7)
from mathutils.bvhtree import BVHTree as _B; capT=_B.FromBMesh(p.bm)
def capz(x,y,e=0.): # the top of the cap under a point: the highest within `e` round it
    return max((lambda h:h[0].z if h[0] is not None else 12.)(capT.ray_cast(V((x+e*c_,y+e*s_,40)),V((0,0,-1)))) for c_,s_ in((0,0),(1,0),(-1,0),(0,1),(0,-1)))
TZ=max(capz(q*math.cos(a),q*math.sin(a)) for q in(0,2.5,5) for a in np.linspace(0,6.28,9))+.30 # the pot stands level
from scipy.ndimage import gaussian_filter as _gf, map_coordinates as _mc
_C=np.array([[capz(q*math.cos(a),q*math.sin(a),.35) for a in np.linspace(0,2*pi,72,endpoint=False)] for q in np.linspace(0,19.2,40)]); _S=_gf(_C,(2.2,4.0),mode=('nearest','wrap')); _S=np.maximum(_S,_S+_gf(np.maximum(_C-_S,0),(1.6,3.0),mode=('nearest','wrap'))*3) # linen lies over the bumps, it does not follow them
def cloth(x,y): q=math.hypot(x,y); a=math.atan2(y,x)%(2*pi); k=min(1,max(0,(q-5.2)/6)); k=k*k*(3-2*k); s_=float(_mc(_S,[[q/19.2*39],[a/(2*pi)*72]],order=1,mode='grid-wrap')[0]) if q<19.2 else float(_S[-1].mean()); h=max(0,(q-13)/5.6); return TZ*(1-k)+k*(s_+.26+.26*h*h*(1+math.sin(a*9)))
cl=lambda u,v:(lambda a,q:(q*math.cos(a),q*math.sin(a),cloth(q*math.cos(a),q*math.sin(a))))(u*2*pi,v*18.6)
p.grid(cl,120,34,'linen#e8e0d0@s0',closed_u=True,tile=8); p.tube([(lambda c:(c[0],c[1],c[2]-.02))(cl(i/96,1)) for i in range(96)]+[(lambda c:(c[0],c[1],c[2]-.02))(cl(0,1))],.10,'linen#d8c8a8@s0',5)
[p.grid(lambda u,v,w=w:(lambda c:(c[0],c[1],c[2]+.03))(cl(u,(w+(v-.5)*.55)/18.6)),120,1,'felt#a83a34@s0',closed_u=True,tile=8) for w in(16.2,17.4)]
def cup(c,k,rz): 
    with p.at(*c,rz=rz,sc=k): p.lathe([(0,0),(3.2,0),(4.4,.7),(4.3,.9),(3,.4),(0,.4)],'slip#e8e4dc@s0',24,cap=False); p.lathe([(0,.5),(1.4,.5),(1.4,.8),(2.6,2.2),(3.0,4.4),(2.85,4.4),(2.4,2.3),(0,1.2)],'slip#6a8ab0@s0',24,cap=False); p.lathe([(0,3.6),(2.7,3.6)],'PLAIN_6a3a1a_.05_0',20,cap=False); p.tube([(2.8,0,3.8),(4.4,0,3.6),(4.0,0,2.0),(2.5,0,1.9)],.28,'slip#6a8ab0@s0',6,smoothn=3)
[cup((10.6*math.cos(a),10.6*math.sin(a),max(cloth(10.6*math.cos(a)+2*c_,10.6*math.sin(a)+2*s_) for c_,s_ in((1,0),(-1,0),(0,1),(0,-1),(0,0)))+.02),.72,a+1) for a in np.linspace(.4,2*pi+.4,6)[:-1]]
with p.at(0,0,TZ+.02): p.lathe([(0,0),(2.6,0),(2.8,.5),(4.6,2.4),(5.0,4.6),(4.0,7),(2.4,8),(2.5,8.3),(0,8.8)],'slip#6a8ab0@s0',28); p.lathe([(0,0),(.7,.3),(.6,1),(0,1.3)],'slip#6a8ab0@s0',12,c=(0,0,8.8)); p.tube([(-4.4,0,3),(-7,0,4.2),(-7.8,0,7),(-9,0,7.8)],.9,'slip#6a8ab0@s0',10,smoothn=3); p.tube([(4.4,0,6.4),(7.6,0,7),(7.6,0,3),(4.8,0,2.6)],.55,'slip#6a8ab0@s0',8,smoothn=3); p.lathe([(0,0),(3.0,0),(3.2,.3),(0,.3)],'slip#e8e4dc@s0',22,c=(1,7.6,0)); [p.lathe([(0,0),(1.3,0),(1.4,.8),(0,1.1)],'soap#c89a5a@s0',12,c=(1+1.4*math.cos(a),7.6+1.4*math.sin(a),.3+(.9 if a>4 else 0))) for a in(0,2,4,5)]
L('seatcap'); p=P('CAP'); shroom(p,(0,0,-1),6.2,5.4,BUN,'slip#8a3a4a@s0',ng=20,rs=.24,seed=6,wob=.02)
L('cottage'); p=P('HOUSE'); p.lathe([(4.6,0),(5.0,2),(4.2,6),(3.8,9)],'slip#e0d4bc@s1',28,cap=False); shroom(p,(0,0,0),8.6,8.6,DOM,'slip#7a4a8a@s0',ng=36,rs=.42,seed=11,wob=.02,warts=26); p.grid(lambda u,v:(lambda a:(5.05*math.sin(a),-5.05*math.cos(a),4.4*v))((u-.5)*.62),6,1,WR); p.tube([(5.1*math.sin(a),-5.1*math.cos(a),z) for a,z in((-.33,0),(-.33,3.6),(-.2,4.6),(0,5),(.2,4.6),(.33,3.6),(.33,0))],.22,WDK,5); [(p.lathe([(0,0),(.9,0)],'EMIT_ffce80_3',16,'y',c=(4.55*math.sin(a),-4.75*math.cos(a),5.4),rot=(0,0,a),cap=False),p.torus((4.5*math.sin(a),-4.7*math.cos(a),5.4),.95,.16,WDK,18,5,'y',rot=(0,0,a))) for a in(-.95,.95)] if False else [(p.lathe([(0,.0),(.95,.0)],'EMIT_ffce80_3',16,'y',c=(4.9*math.sin(a),-4.9*math.cos(a),4.6),rot=(0,0,a+pi),cap=False)) for a in(-.95,.95)]; p.tube([(4.4,1.6,11),(4.8,1.8,16.4)],.8,'slip#b87a5a@s1',10); p.lathe([(0,0),(.2,.4),(0,.6)],BR,8,c=(1.0,-5.2,2.2))
# what hangs from the roof of it: threads, with wet on them
L('threads'); p=P('N_THR'); r=random.Random(17)
for i in range(54): a=r.uniform(0,6.28); q=r.random()**.5*17; x,y=q*math.cos(a)*1.3,q*math.sin(a)*.6; l=r.uniform(10,46)*(1-q/30); p.tube([(x*.5,y*.5,2),(x*.85+R(-1,1),y*.85,-l*.35),(x+R(-1.4,1.4),y,-l)],[(0,.26),(1,.07)][0][1] if False else .11,'slip#d8dcc8@s0',3,cap=False,smoothn=3); p.lathe([(0,-1.0),(.27,-.88),(.42,-.55),(.40,-.2),(.22,.35),(0,1.0)],'GLASS_clear' if i%3 else 'EMIT_9affd8_1.6',8,c=(x+0,y,-l-.6))
# ================================================================ the Hearth
MB='slate#5a5650@s1'; TL_='tileold#6a8a7a@s0'
L('mantel'); p=P('MANTEL')
for s in(-1,1): p.box((s*45,-3.4,4),(20,7.6,8),MB,.3,2); p.box((s*45,-2.6,38),(16.5,5.6,60),MB,.3,2); [p.box((s*(45+dx),-5.7,38),(1.6,.9,50),MB,.35,2) for dx in(-5,-1.7,1.7,5)]; p.box((s*45,-3.6,69.6),(20,7.6,4),MB,.4,2); p.lathe([(0,-1.6),(3.2,-1.4),(3.8,0),(3.2,1.4),(0,1.6)],MB,24,'y',c=(s*45,-5.8,64.6))
for i in range(23): a0,a1=[pi*(q/23) for q in(i,i+1)]; am=(a0+a1)/2; k=1.5 if i==11 else 0; p.grid(lambda u,v:(lambda a,q:(q*math.cos(a),-1.8-k-.25*(1-(2*u-1)**6),26+q*math.sin(a)))(a0+(a1-a0)*(.03+.94*u),32.6+(8+k)*v),4,2,MB); p.grid(lambda u,v:(lambda a:(32.6*math.cos(a),-1.9-k+7*v,26+32.6*math.sin(a)))(a0+(a1-a0)*u),2,2,TL_)
[p.grid(lambda u,v:(s*32.6,-1.9+7*v,26*u),4,2,TL_,flip=s>0) for s in(-1,1)]; [p.box((s*36.4,-1.2,z),(7.0,1.6,5.8),TL_,.2,1) for s in(-1,1) for z in np.linspace(3,24,4)]
p.box((0,-1.4,72.4),(74,3.2,13),MB,.2); p.box((0,-5,80.6),(118,14,3.2),MB,.5,2); p.box((0,-3.6,77.8),(112,10,2.6),MB,.8,3); word(p,'MIND THE FIRE',(0,-3.2,72.6),52,6.4); p.grid(lambda u,v:((u-.5)*118,-12.0-.4*math.sin(u*170)-.2*v,80-5.0*v-1.4*abs(math.sin(u*pi*17))*v),180,3,'damask#a8322c@s0'); [p.lathe([(0,0),(.5,-.2),(.7,-1.0),(0,-2.2)],GD,8,c=(-59+118*(i+.5)/17,-12.6,73.8)) for i in range(17)]
# on the shelf: two dogs, a clock, a card, a picture nobody is to see
def dog(nm,sx):
    L(nm); p=P('DOG'); h_=P('A_head',(0,-1.0,13.5))
    def bod(x,y,z): a=np.abs(x); d=ell(x,y,z,(0,2.4,5),(4.6,5.2,5.2)); d=smin(d,sg(x,y,z,(0,1.0,6),(0,-1.0,12.6),4.2,3.2),2.); d=smin(d,sg(a,y,z,(2.0,-3.6,.8),(1.9,-2.0,8),1.05,1.5),1.); d=smin(d,ell(a,y,z,(2.1,-4.6,.8),(1.1,1.7,.8)),.5); d=smin(d,ell(a,y,z,(4.4,1.0,2.6),(1.8,3.6,2.8)),.8); d=smin(d,sg(x,y,z,(3.6,6,1.4),(6.4,2,1.6),1.3,.8),.6); return smax(d,-z,.3)+.10*np.sin(z*2+x)*np.clip((z-9)/3,0,1)
    def hd(x,y,z): a=np.abs(x); d=ell(x,y,z,(0,0,3.6),(3.7,3.6,3.5)); d=smin(d,ell(x,y,z,(0,-3.2,2.2),(1.9,1.9,1.4)),.9); d=smin(d,ell(a,y,z,(4.0,.4,1.6),(1.0,1.8,3.8))+.12*np.sin(z*3),.4); return smin(d,ell(x,y,z,(0,-5.0,2.9),(.6,.4,.4)),.2)
    PO='slip#ece6da@s0'; RD='slip#b8502c@s0'; flesh(p,bod,(-8,-8,-.4),(8,10,17),.36,PO,5000,mfn=lambda c,n:RD if nz(c[0],c[1],c[2],.22,3)>.16 else PO); flesh(h_,hd,(-6,-6,-3),(6,5,8),.26,PO,5000,mfn=lambda c,n:BK if c[1]<-4.9 and c[2]>2.5 else RD if abs(c[0])>3.2 or (c[2]>6.2 and abs(c[0])<1.4) else PO)
    for s in(-1,1): h_.lathe([(0,-.7),(.62,-.4),(.7,0),(0,.3)],'PLAIN_f4f0e8_.1_0',12,'y',c=(s*1.55,-2.9,4.6)); h_.lathe([(0,0),(.4,.05),(0,.2)],BK,10,'y',c=(s*1.55+.12*s,-3.55,4.6),rot=(pi,0,0)); h_.tube([(s*1.0,-3.3,5.6),(s*1.7,-3.3,5.9),(s*2.3,-2.8,5.5)],.13,BK,4,smoothn=2)
    p.torus((0,-1.0,12.8),3.5,.3,GD,24,6); p.lathe([(0,-1.0),(.9,-.4),(.7,.4),(0,.8)],GD,12,c=(0,-4.9,11.6)); p.tube([(2.4,-3.2,12.6),(3.2,-2,9),(2.0,3,8.6),(0,5,9.6)],.16,GD,5,smoothn=3)
dog('dog_a',1)
L('mclock'); p=P('CLOCK'); p.box((0,0,1.2),(26,10,2.4),MB,.3,2); p.box((0,0,9.6),(20,8,15),MB,.3,2); p.grid(lambda u,v:(10*math.cos(u*pi),-4+8*v,17+7*math.sin(u*pi)),20,2,MB,flip=True); [p.grid(lambda u,v:(10*math.cos(u*pi)*v,s*4,17+7*math.sin(u*pi)*v),20,2,MB,flip=s>0) for s in(-1,1)]; [p.lathe([(0,2.4),(1.2,2.4),(1.3,3.2),(.8,3.6),(.8,14.4),(1.2,15),(1.2,16),(0,16)],BR,14,c=(s*9.6,-4.4,0)) for s in(-1,1)]; p.lathe([(0,0),(6.2,0),(6.6,.5),(6.0,.7),(0,.4)],BR,36,'y',c=(0,-4.0,13),rot=(pi,0,0)); p.lathe([(0,0),(5.7,0)],'PLAIN_ece4d0_.4_0',36,'y',c=(0,-4.75,13),rot=(pi,0,0),cap=False); [p.box((4.7*math.sin(a),-4.8,13+4.7*math.cos(a)),(.28,.08,1.3),BK,0,1,rot=(0,a,0)) for a in np.linspace(0,2*pi,24)[:-1]]
for n_,l,w_ in(('A_hour',3.0,.5),('A_min',4.6,.34)): h=P(n_,(0,-4.95,13)); h.box((0,0,l/2-.4),(w_,.08,l),BK); h.lathe([(0,-.1),(.5,0),(0,.1)],BK,10,'y')
L('card'); p=P('CARD'); p.box((0,0,5.6),(15,.3,11),'PLAIN_ece4d0_.8_0',.1,1,rot=(.16,0,0))
with p.at(0,-.2,5.6,rx=.16): word(p,'AT HOME~',(0,0,3.2),10,2); word(p,'EVERY EVENING~',(0,0,.4),11,1.3); word(p,'UNTIL YOU COME~',(0,0,-2),11,1.3); rail(p,[(-6.9,-4.9),(6.9,-4.9),(6.9,4.9),(-6.9,4.9)],[(0,.02),(.25,.02)],GD)
L('frame'); p=P('FRAME')
with p.at(0,0,9,rx=.14): p.box((0,0,0),(14,.8,18),'planks#8a7a5a@s1',.1); rail(p,[(-7,-9),(7,-9),(7,9),(-7,9)],[(-.4,-.4),(1,-.4),(1.2,.6),(.2,1.0),(-.4,.8)],GD); p.box((0,-.6,0),(2.6,.5,14),WDK,.1,1); word(p,'DO NOT TURN ROUND',(0,-.9,5.4),11,1.3); p.tube([(-5,-.6,6),(0,-1.2,7.4),(5,-.6,6)],.12,ST,4,smoothn=3)
def stocking(nm,m,m2,toes,lt):
    L(nm); p=P('SOCK'); pts=[(0,0,0),(.3,.2,-8),(.4,.3,-16),(0,0,-22),(-2.6,0,-26),(-8,0,-28.4),(-13,0,-28.6)]; rs=[3.6,3.5,3.0,3.1,3.6,3.2,2.4]; p._sweep([(V(a),r_) for a,r_ in zip(pts,rs)],m,20,False,Matrix.Identity(4),True); [p.torus((0,0,.4-i*.9),3.72,.42,m2,24,6) for i in range(5)]; p.lathe([(0,-2.4),(2.4,-1.6),(3.3,0),(2.4,1.6),(0,2.4)],m2,16,c=(-.6,0,-25)); [p.lathe([(0,-1.6),(1.1,-.9),(1.3,.2),(.8,1.2),(0,1.5)],m2,10,'x',c=(-14.6-.3*(i%2),(i-(toes-1)/2)*4.6/toes*1.3,-28.8+.5*math.cos(i*2)),rot=(0,0,0)) for i in range(toes)]; p.tube([(2.6,0,.6),(3.2,0,3.4),(2.4,0,5)],.3,m2,6,smoothn=3); word(p,lt,(0,-3.95,-5),4,3.2)
stocking('sock_a','knit#a8322c@s0','knit#e8e0d0@s0',7,'E'); stocking('sock_b','knit#3a5a78@s0','knit#e0b04a@s0',5,'J'); stocking('sock_c','knit#e0d8c8@s0','knit#4a6a4a@s0',9,'?')
L('fender'); p=P('FENDER'); 
for s in(-1,1): 
    q=[(s*9,-20,0),(s*44,-20,0),(s*48,-17,0),(s*48,0,0)]; p.tube([(x,y,8.6) for x,y,_ in q],1.0,BR,10,smoothn=2); p.tube([(x,y,1.2) for x,y,_ in q],1.1,BR,10,smoothn=2); [p.lathe([(.5,1),(.8,2),(.4,3),(.35,6),(.7,7.4),(.5,8.4)],BR,8,c=(s*(9+35*i/12),-20,0),cap=False) for i in range(13)]; [p.lathe([(.5,1),(.8,2),(.4,3),(.35,6),(.7,7.4),(.5,8.4)],BR,8,c=(s*48,-17+17*i/5,0),cap=False) for i in range(5)]; p.lathe([(0,0),(2,0),(2,1),(1.2,2),(1.2,9),(1.9,10),(2.4,12),(1.6,14),(0,14.6)],BR,18,c=(s*9,-20,0)); p.box((s*46,-18.5,10.6),(9,9,2.4),'leather#7a2a20@s0',.8,3)
L('firedog'); p=P('IRON'); p.tube([(-9,-2,0),(-7,-2,5),(0,-2,8),(7,-2,5),(9,-2,0)],1.3,CI,10,smoothn=4); p.lathe([(1.4,7),(2.2,8),(1.3,10),(1.2,20),(2.0,21.4),(1.4,23)],CI,14,c=(0,-2,0)); p.tube([(0,-2,8),(0,34,8),(0,38,0)],1.4,CI,8,smoothn=2)
flesh(p,lambda x,y,z:(lambda a:smin(smax(smin(smin(ell(x,y,z,(0,-3,27),(2.9,3.4,3.0)),ell(x,y,z,(0,-7,25.8),(1.7,3.4,1.5)),.9),sg(a,y,z,(2.0,-2,28.6),(3.4,-.6,33),1.1,.3),.4),-sg(x,y,z,(0,-12,25.0),(0,-7,24.9),.5,.3),.2),sg(x,y,z,(0,-2,22),(0,-2.6,26),1.8,2.2),.8))(np.abs(x)),(-5,-12,20),(5,2,35),.28,CI,4000); [p.lathe([(0,0),(.5,.0),(0,.35)],'EMIT_ff7a20_3',8,'y',c=(s*1.4,-5.4,28.2),rot=(pi,0,0)) for s in(-1,1)]
CH='basalt#1c1816@s0'; EM=EM2='PLAIN_3a2a22_.9_0_ember2'; CO='PLAIN_3a2a22_.9_0_ember1'
def burnlog(p,a,b,r0,seed): # charred, cracked across, hot in the cracks
    a,b=V(a),V(b); d=(b-a); l=d.length; d.normalize(); w=d.cross(V((0,0,1))).normalized(); up=w.cross(d); n_=8
    for sh,m in((.94,EM),(1.,CH)):
        if m==EM: p.grid(lambda u,v:tuple(a+d*l*v+(w*math.cos(u*2*pi)+up*math.sin(u*2*pi))*r0*.93),20,2,m,closed_u=True); continue
        nu,nv=9,int(l/r0/.62)
        for i in range(nu):
            for j in range(nv):
                h=R(0,.10); o=R(-.05,.05)+(j%2)*.5; e=.86+.07*R(0,1); p.grid(lambda u,v:(lambda A,t,k:tuple(a+d*l*t+(w*math.cos(A)+up*math.sin(A))*r0*(1.0+h-k*.12)))((i+o+.5+(u-.5)*e)*2*pi/nu,(j+.5+(v-.5)*e)/nv,max(abs(2*u-1),abs(2*v-1))**4*1.2),3,3,CH)
    [p.grid(lambda u,v:tuple(q+(w*math.cos(u*2*pi)+up*math.sin(u*2*pi))*r0*v*(1+.05*math.sin(u*2*pi*5+s)*v)+d*s*r0*(.10*nz(v*math.cos(u*2*pi),v*math.sin(u*2*pi),0,2.4,s)-.10*(1-v))),30,7,EM2 if s<0 else CH,closed_u=True,flip=s<0) for q,s in((a,-1),(b,1))]
L('logs'); p=P('LOGS'); burnlog(p,(-26,2,13),(27,-1,13),6.4,1); burnlog(p,(-24,15,13.6),(25,18,12.8),7.0,2); burnlog(p,(-18,-3,24),(22,17,26),5.0,3); burnlog(p,(24,5,24),(-16,14,29),4.4,4)
L('embers'); p=P('EMBERS'); r=random.Random(21); p.grid(lambda u,v:(lambda a,q:(26*q*math.cos(a)*1.0,31*q*math.sin(a),9.2*max(0,1-q*q)**.8-.6+.7*nz(q*30*math.cos(a),q*30*math.sin(a),0,.2)))(u*2*pi,v),64,20,EM,closed_u=True)
for i in range(130): a=r.uniform(0,6.28); q=r.random()**.55; k=r.uniform(1.2,3.6); rock(p,(26*q*math.cos(a),31*q*math.sin(a),9.2*max(0,1-q*q)**.8+.2),(k,k*r.uniform(.7,1.1),k*r.uniform(.6,.9)),CO if r.random()<.72 else CH,i,18)
L('irons'); p=P('STAND'); p.box((0,0,1),(16,16,2),BR,.4,2); p.lathe([(1.2,2),(.8,4),(.8,38),(1.6,39),(1.8,41),(0,42.6)],BR,14); [p.tube([(0,0,35),(5*math.cos(a),5*math.sin(a),36),(6.4*math.cos(a),6.4*math.sin(a),34.6)],.4,BR,6,smoothn=3) for a in(.4,2.0,3.5,5.1)]; p.torus((0,0,12),6.4,.4,BR,28,6)
for k,a in enumerate((.4,2.0,3.5,5.1)):
    x,y=6.4*math.cos(a),6.4*math.sin(a); p.tube([(x,y,37),(x,y,8)],.42,CI,7); p.lathe([(0,0),(.9,.4),(1.0,2),(.5,3.4),(0,4)],BR,12,c=(x,y,36.4))
    if k==0: p.tube([(x,y,8),(x,y,3.4)],.6,CI,7); p.tube([(x,y,6),(x+2.4*math.cos(a),y+2.4*math.sin(a),4.4)],.4,CI,6)
    elif k==1: [p.tube([(x+s*.3,y,10),(x+s*1.6,y,7),(x+s*.6,y,3.2)],.35,CI,6,smoothn=3) for s in(-1,1)]
    elif k==2: p.box((x,y,5.6),(4.4,.6,6),CI,.3)
    else: [p.tube([(x+.8*math.cos(b),y+.8*math.sin(b),9),(x+1.9*math.cos(b),y+1.9*math.sin(b),3)],.28,'hemp#2a2420@s0',4) for b in np.linspace(0,6.28,17)]
L('cauldron'); p=P('CRANE'); p.tube([(-22,4,0),(-22,4,58)],1.5,CI,10); p.tube([(-22,4,54),(10,4,54)],1.2,CI,8); p.tube([(-22,4,34),(-10,4,44),(2,4,53)],.9,CI,8,smoothn=3); p.tube([(6,4,54),(6,4,50),(4.6,4,48.4),(6.0,4,47.2),(7,4,48.4)],.5,CI,7,smoothn=3); a=P('A_pot',(6,4,47.4)); a.tube([(-10,0,-16),(-7,0,-4),(0,0,0),(7,0,-4),(10,0,-16)],.5,CI,7,smoothn=4); a.lathe([(0,-34),(5,-33.6),(10,-30),(12.4,-24),(12,-18.6),(10.4,-16.4),(11.6,-15.4),(11.4,-14.8),(9.8,-15.6)],CI,34,cap=False); a.lathe([(9.8,-15.6),(11.4,-18.6),(11.8,-24),(0,-31)],BK,34,cap=False); a.lathe([(0,-18.4),(11.2,-18.4)],'PLAIN_4a6a2a_.15_0',30,cap=False); [a.lathe([(0,1.2),(1.0,.8),(1.3,0)],'PLAIN_6a8a3a_.1_0',12,c=(R(-8,8),R(-7,7),-18.4),cap=False) for _ in range(9)]; [a.lathe([(0,0),(1.2,0),(.8,-3),(0,-3.6)],CI,8,c=(7*math.cos(t),7*math.sin(t),-32)) for t in(0,2.1,4.2)]
L('rug'); p=P('RUG'); RC=['knit#a8402c@s1','knit#d8c8a0@s1','knit#3f6a6a@s1','knit#5a3a2a@s1','knit#c08a3a@s1']
for j in range(11): q=j/11; n_=int(34+j*9); p.tube([((3.4+34*q)*1.16*math.cos(i*2*pi/n_)+.35*math.sin(i*pi*.66),(1.2+24*q)*math.sin(i*2*pi/n_)+.35*math.cos(i*pi*.66),.9+.35*math.sin(i*pi*.66+j)) for i in range(n_)],1.75,RC[(j*2+j//4)%5],5,closed=True)
p.grid(lambda u,v:(40*v*math.cos(u*2*pi),24.6*v*math.sin(u*2*pi),.35),40,2,RC[3],closed_u=True)
DU='damask#5a6a4a@s1'; 
L('armchair'); p=P('CHAIR')
def ach(x,y,z): # wings, arms like bolsters, a back that has been leant on
    a=np.abs(x); d=rc if False else None; base=np.maximum(np.maximum(a-23,np.abs(y-1)-23),np.maximum(8-z,z-22)); base=np.sqrt(np.maximum(a-20,0)**2+np.maximum(np.abs(y-1)-20,0)**2+np.maximum(np.abs(z-15)-4.5,0)**2)-3.0
    yb=16+(z-22)*.16; back=np.sqrt(np.maximum(a-17,0)**2+np.maximum(np.abs(y-yb)-1.6,0)**2+np.maximum(np.abs(z-40)-20,0)**2)-4.6; wing=np.sqrt(np.maximum(np.abs(a-20.6)-.3,0)**2+np.maximum(np.abs(y-(yb-7.4-.10*(z-40)))-6.6,0)**2+np.maximum(np.abs(z-46)-11,0)**2)-2.7; arm_=sg(a,y,z,(22.4,-20,29),(22.4,14,30),5.0,4.8); side=np.sqrt(np.maximum(np.abs(a-22.4)-.8,0)**2+np.maximum(np.abs(y+2)-17.4,0)**2+np.maximum(np.abs(z-20)-6,0)**2)-2.8
    d=smin(smin(smin(base,back,1.4),smin(arm_,side,1.6),1.4),wing,2.2); cush=np.sqrt(np.maximum(a-14.6,0)**2+np.maximum(np.abs(y+3)-15,0)**2+np.maximum(np.abs(z-23.4)-1.6,0)**2)-3.2+2.2*np.exp(-(x/8.5)**2-((y+1)/8)**2)*np.clip((z-22)/3,0,1); d=smin(d,cush,.5); bx=np.sin(x*.52)*np.sin(z*.40+.7); d=d+np.where((y<yb-1)&(z>28)&(a<16),1.5*np.exp(-((1-np.abs(bx))*5)**2)*1.0,0); return d+.10*np.sin(x*.7+z*.4+y*.5)
flesh(p,ach,(-30,-27,7),(30,29,66),.72,DU,20000)
for s in(-1,1): p.lathe([(0,0),(1.4,0),(1.7,1.6),(1.1,2.4),(1.6,6),(2.2,8.6),(0,8.8)],WR,16,c=(s*20,-18,0)); p.tube([(s*20,20,9),(s*20.4,23,0)],1.4,WR,8); [p.lathe([(0,0),(.5,0),(.4,.35),(0,.5)],BR,8,'y',c=(s*22.4+3.3*math.cos(t),-23.8,29+3.3*math.sin(t)),rot=(pi,0,0)) for t in np.linspace(0,2*pi,17)[:-1]]
for i in range(-2,3):
    for j in range(5): p.lathe([(0,0),(.7,.1),(0,.5)],'PLAIN_4a5a3a_.6_0',8,'y',c=(i*6.0+(3.0 if j%2 else 0),16-4.0+(34+j*6-22)*.16,33+j*6),rot=(pi,0,0)) if abs(i*6+(3 if j%2 else 0))<14 else None
p.grid(lambda u,v:((u-.5)*22,16+(62-22)*.16-4.95-.3*math.sin(u*30)*v*.3+(5.4*(1-v*5)**2 if v<.2 else 0)*1.0,65.4-22*max(0,v-.0)+(.9*math.sin(u*pi*9) if v>.95 else 0)),36,14,'linen#ece4d4@s0'); p.grid(lambda u,v:(lambda a:(24*math.copysign(min(1,abs(math.cos(a))*1.41),math.cos(a))+0,1+24*math.copysign(min(1,abs(math.sin(a))*1.41),math.sin(a))+.4*math.sin(u*720),10-6.5*v))(u*2*pi),260,2,'hemp#b8a060@s0',closed_u=True)
L('knitting'); p=P('BASKET'); [p.tube([((11+j*.35)*math.cos(i*2*pi/30),(11+j*.35)*math.sin(i*2*pi/30),.6+j*1.1) for i in range(30)],.62,WK,5,closed=True) for j in range(11)]; [p.tube([(11*math.cos(a),11*math.sin(a),0),(14.6*math.cos(a),14.6*math.sin(a),12.4)],.4,WD2,5) for a in np.linspace(0,2*pi,17)[:-1]]
def wool(c,R_,m,seed): r=random.Random(seed); [p.torus(c,R_*(.93+.07*r.random()),R_*.085,m,30,5,'z',rot=(r.uniform(0,3),r.uniform(0,3),0)) for _ in range(20)]; p.lathe([(0,-R_*.9),(R_*.64,-R_*.64),(R_*.9,0),(R_*.64,R_*.64),(0,R_*.9)],m,14,c=c)
wool((-3,3,12),6.4,'hemp#a8322c@s0',1); wool((6,-3,11),5.4,'hemp#e0b04a@s0',2); wool((-26,-8,5.2),5.4,'hemp#3a5a78@s0',3); p.tube([(-21,-8,2),(-14,-14,.4),(-6,-18,.4),(4,-15,.4),(12,-12,8),(9,-6,13)],.36,'hemp#3a5a78@s0',5,smoothn=5); [p.tube([(-9*s,-9,8),(13*s,7,31)],.45,ST,7) and p.lathe([(0,-1),(1,0),(0,1)],BK,10,c=(13*s,7,31.6)) for s in(-1,1)]; sheet2(p,lambda u,v:((u-.5)*17,-2+4*math.sin(v*2)-9*v*v,20-15*v+.8*math.sin(u*8+v*4)),22,16,'knit#3a5a78@s0','knit#2c4660@s0',.4)
L('bellows'); p=P('A_board'); pr=lambda t:9.6*math.sin(min(1,t*1.5)*pi/2)*(1 if t<.4 else 1-((t-.4)/.6)**1.7*.86)
for nm_,z in(('a',2.0),('b',0)): q=p if nm_=='a' else P('BASE'); q.grid(lambda u,v:((u-.5)*2*pr(v),16-34*v,z*3.2+.7),12,20,WR); q.grid(lambda u,v:((u-.5)*2*pr(v),16-34*v,z*3.2-.7),12,20,WR,flip=True); [q.grid(lambda u,v:(s*pr(v),16-34*v,z*3.2-.7+1.4*u),1,20,WR,flip=s<0) for s in(-1,1)]; q.tube([(0,15,z*3.2),(0,28,z*3.2)],1.3,WR,8); [q.lathe([(0,0),(.4,.0),(0,.4)],BR,7,c=(s*(pr(t)-.8),16-34*t,z*3.2+.7)) for s in(-1,1) for t in np.linspace(.08,.92,12)]
b=P('BASE2'); b.grid(lambda u,v:(lambda t:(pr(.03+.94*(abs(2*t-1)))*.92*(1 if t<.5 else -1)*(1-.16*abs(math.sin(v*pi*3))),16-34*(.03+.94*abs(2*t-1)),.7+5.0*v))(u),60,12,'leather#4a3020@s0'); b.lathe([(1.6,0),(1.0,4),(.7,14),(.9,15)],BR,14,'y',c=(0,-17,3.2),rot=(pi,0,0))
L('toast'); p=P('FORK'); p.tube([(0,22,20),(0,-14,4),(0,-20,3)],.5,BR,7,smoothn=2); [p.tube([(0,-18,3.4),(x,-20,3),(x*1.2,-28,1.4)],.3,BR,5,smoothn=2) for x in(-2.4,0,2.4)]
with p.at(0,-24.6,2.4,rx=.2): p.grid(lambda u,v:(lambda x,z:(x*(1+.06*(z>4)*1),z*1.0,.7+.25*nz(x,z,0,.4)))((u-.5)*15,(v-.5)*15),12,12,'soap#c8904a@s0'); p.grid(lambda u,v:((u-.5)*15,(v-.5)*15,-.7),2,2,'soap#8a4a1c@s0',flip=True); [p.grid(lambda u,v:(((u-.5)*15 if k%2 else s*7.5),((u-.5)*15 if not k%2 else s*7.5),-.7+1.5*v),6,1,'soap#7a3a14@s0',flip=(s>0)==bool(k%2)) for k in(0,1) for s in(-1,1)]
finish('rooms3',8,16,5.0)
