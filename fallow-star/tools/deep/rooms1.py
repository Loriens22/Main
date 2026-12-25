"""The House Underneath: the Library and the Music Room. rooms1.py [NAME] [look]. x across, -y is the front, z up; a thing stands on z=0"""
from roomkit import *
SP[0]=700
# ================================================================ the Library
W_=43.; H_=94.; D_=6.6; NS=6; SHZ=[2.6+i*14.9 for i in range(NS+1)]
def case(nm,seed,odd): # one bay of shelves, facing -y; its back is at y=D_
    L(nm); p=P('CASE'); r=random.Random(seed)
    for s in(-1,1): p.box((s*(W_/2-.55),D_/2,H_/2),(1.1,D_,H_),WD,.12); p.box((s*(W_/2-.6),-.35,H_/2),(1.9,.7,H_),WDK,.10); [p.lathe([(0,0),(.95,0),(1.05,.5),(.7,.9),(.62,1.3),(.95,1.9),(1.05,2.3),(0,2.5)],WD2,14,c=(s*(W_/2-.6),-.9,z)) for z in(3.2,H_-6)]; [p.cyl((s*(W_/2-.6),-.86,(5.4+H_-6.2)/2),.52+.1*0,H_-12,WD2,10)]
    p.colbox((0,D_/2-.4,H_/2),(W_,D_+.8,H_)); p.box((0,-.1,1.3),(W_,D_+.6,2.6),WDK,.15); rail(p,[(-W_/2+1.8,.35),(W_/2-1.8,.35),(W_/2-1.8,2.3),(-W_/2+1.8,2.3)],[(0,.45),(0,.62),(.25,.66),(.4,.45)],WD2)
    p.grid(lambda u,v:((u-.5)*(W_+.0),-[0,.5,.6,1.3,2.0,2.2,1.9][min(6,int(v*6+1e-6))]-.35,H_-3.4+[0,.0,.7,1.3,2.2,3.0,3.4][min(6,int(v*6+1e-6))]),2,6,WD2,smooth=False); p.box((0,D_/2-.6,H_-.2),(W_,D_+1.6,.5),WDK); p.box((0,D_/2,H_-2.4),(W_,D_-.6,2.8),WDK)
    for i,z in enumerate(SHZ[1:-1]): p.box((0,D_/2,z-.45),(W_-2.0,D_-.1,.9),WD,.08); p.grid(lambda u,v:((u-.5)*(W_-2.2),-.12-.18*math.sin(v*pi),z-.95+v*.98),1,4,WD2)
    for i in range(NS):
        z=SHZ[i]; top=12.6; x=-W_/2+1.3; X=W_/2-1.3; n=0
        if odd and (i,seed%3) in((2,0),(3,1),(1,2)): # a gap where something else is kept
            k=seed%3; x0=-7+4*k; g=[(x,x0-6.5),(x0+6.5,X)]
            if k==0: p.lathe([(0,0),(2.6,0),(2.9,.4),(1.2,1.2),(.9,3),(2.4,4.2),(4.0,6.4),(4.1,8.2),(3.0,10.2),(1.6,11),(1.8,11.6),(0,11.6)],'slip#6a88a0@s1',26,c=(x0,3.2,z)); [p.torus((x0,3.2,z+zz),rr,.12,GD,26,6) for zz,rr in((5.2,3.35),(9.4,3.5))]
            elif k==1: p.lathe([(0,0),(3.4,0),(3.6,.5),(3.6,1.1),(0,1.1)],WDK,24,c=(x0,3.3,z)); p.lathe([(3.0,1.1),(3.1,1.4),(3.1,8),(2.6,10),(1.4,11.4),(0,11.9)],'GLASS_clear',24,c=(x0,3.3,z),cap=False); rock(p,(x0,3.3,z+3.6),(1.9,1.8,2.5),'agate@s0',4,14); p.lathe([(0,0),(.3,0),(.2,.7),(.5,1),(0,1.4)],BR,10,c=(x0,3.3,z+11.8))
            else: 
                for q in range(5): lying(p,x0+R(-.5,.5),3.3,z+q*1.75,1.7,8.4-q*.7,5.6,R(-.25,.25),None,r.randrange(8))
        else: g=[(x,X)]
        for x,X in g:
            while x<X-.9:
                w=r.uniform(1.05,2.5) if r.random()<.75 else r.uniform(.7,1.0); h=min(top,r.uniform(7.6,12.4)); 
                if x+w>X: break
                if r.random()<.10 and X-x>7: # some lean, and leave a dark place behind them
                    a=r.uniform(.16,.30); x+=h*math.sin(a)*.55; k=r.randrange(2,4)
                    for _ in range(k): w=r.uniform(1.1,1.9); book(p,x,z,w,h*.94,r.uniform(4.6,5.6),-a*.0-a if False else -a,None,1,r.uniform(.2,.8),r.randrange(8)) if x+w<X-1 else None; x+=w/math.cos(a)*1.02
                    x+=.5; continue
                if r.random()<.05 and X-x>10: # and some lie down
                    n_=r.randrange(3,6); zz=z
                    for q in range(n_): t=r.uniform(1.1,1.9); lying(p,x+4.8,3.1,zz,t,r.uniform(7.4,9.2),5.4,r.uniform(-.12,.12),None,r.randrange(8)); zz+=t
                    x+=10; continue
                s_=r.randrange(8); run=r.randrange(3,8) if r.random()<.22 else 1; w=w if run==1 else 1.5; dd=r.uniform(4.6,5.8); y0=r.uniform(.15,.9)
                for q in range(run):
                    if x+w>X or (run>3 and q==run-2 and r.random()<.5): x+=w if run>3 else 0; break
                    book(p,x,z,w,h,dd,0,COV[s_],2 if run>1 and i<2 else 1,y0+r.uniform(0,.12),s_); x+=w+.03
                n+=1
case('case_a',3,1); case('case_b',7,1); case('case_c',11,1)
for q_ in 'abc': pass
L('case_l'); p=P('CASE'); r=random.Random(5) # the same from across the room
for s in(-1,1): p.box((s*(W_/2-.55),D_/2,H_/2),(1.1,D_,H_),WD); p.box((s*(W_/2-.6),-.6,H_/2),(1.9,1.0,H_),WDK)
p.box((0,-.1,1.3),(W_,D_+.6,2.6),WDK); p.box((0,D_/2-1.2,H_-1.8),(W_,D_+3,3.6),WDK)
for i in range(NS):
    z=SHZ[i]; i and p.box((0,D_/2,z-.45),(W_-2,D_-.1,.9),WD); x=-W_/2+1.4
    while x<W_/2-2.4:
        w=r.uniform(1.6,3.4); h=r.uniform(8.6,12.2)
        if r.random()<.05: x+=r.uniform(1,4); continue
        m=r.choice(COV); p.grid(lambda u,v:(x+w/2+(u-.5)*w,.3-.3*(1-(2*u-1)**2),z+h*v),2,1,m,smooth=False); p.grid(lambda u,v:(x+w*u,.6+4.4*v,z+h),1,1,PG); x+=w+.03
# upper shelves, seen from a long way down: boxes will do
L('high'); p=P('CASE'); r=random.Random(21); HW,HH=43.,66.
for s in(-1,1): p.box((s*(HW/2-.55),3.3,HH/2),(1.1,6.6,HH),WD); p.box((s*(HW/2-.6),-.3,HH/2),(1.9,.6,HH),WDK)
p.box((0,3,.8),(HW,7,1.6),WDK); p.box((0,2.6,HH-.8),(HW,8,1.6),WD2)
for i in range(5):
    z=1.6+i*12.7; p.box((0,3.3,z+12.2),(HW-2,6.4,.8),WD); x=-HW/2+1.4
    while x<HW/2-2.4:
        w=r.uniform(1.1,2.6); h=r.uniform(7.,10.8)
        if r.random()<.06: x+=r.uniform(1,4); continue
        m=r.choice(COV); p.grid(lambda u,v:(x+w/2+(u-.5)*w,.5-.35*(1-(2*u-1)**2),z+h*v),2,1,m,smooth=False); p.box((x+w/2,3,z+h/2),(w,5,h),m); r.random()<.4 and p.box((x+w/2,.12,z+h*.7),(w*.8,.1,h*.05),GD); x+=w+.03
# the walk half way up: lattice underfoot, a rail one would lean on
L('walk'); p=P('WALK'); p.box((0,-5.6,-.5),(43,.9,1.6),BR,.12); p.box((0,1.0,-.4),(43,.8,1.2),CI)
for i in range(29): x=-21.5+i*43/28; p.box((x,-2.4,-.1),(.22,7,.4),CI)
for y in np.linspace(-5,.6,6): p.box((0,y,-.1),(43,.2,.35),CI)
for x in(-21.3,-7.1,7.1,21.3): p.lathe([(.5,0),(.75,.3),(.4,1),(.32,4),(.55,5),(.32,6),(.4,8.4),(.8,9),(.7,9.8),(0,10.4)],BR,12,c=(x,-5.6,.2)); p.tube([(x,.9,-9),(x,-2,-8.4),(x,-4.6,-5),(x,-5.6,-1)],.45,CI,8,smoothn=3); p.torus((x,-1.4,-3.4),1.7,.3,CI,18,6,'x')
p.tube([(-21.5,-5.6,9.2),(21.5,-5.6,9.2)],.5,BR,10,cap=False)
for i in range(3): # scrolls between the posts
    cx=-14.2+i*14.2
    for s in(-1,1): p.tube([(cx+s*(6.6-t*5.0*(1)) if False else cx+s*(3.3+(3.1-2.6*t)*math.cos(t*9)),-5.6,4.8+(3.6-3.0*t)*math.sin(t*9)) for t in np.linspace(0,1,24)],.22,CI,5)
    p.lathe([(0,-.3),(1.0,-.2),(1.0,.2),(0,.3)],GD,14,'y',c=(cx,-5.6,4.8))
# the ladder, on wheels, on its rail
L('ladder'); p=P('A_ladder'); TL=.18; X0=5.2
for s in(-1,1): beam(p,(s*X0,-16.5,1.5),(s*X0*.82,.0,88),1.1,1.9,WD2,s,12); p.lathe([(0,-.5),(1.3,-.5),(1.4,0),(1.3,.5),(0,.5)],BR,18,'x',c=(s*X0,-16.6,1.4)); p.tube([(s*X0*.82,-.2,87),(s*X0*.82,1.2,90),(s*X0*.82,2.2,88.5)],.5,BR,8,smoothn=3)
for i in range(24): t=(i+.8)/24.6; xx=X0*(1-.18*t); p.cyl((0,-16.5+16.5*t,1.5+86.5*t),.42,2*xx,WD,10,'x'); i%4==1 and [p.cyl((s*(xx+.7),-16.5+16.5*t,1.5+86.5*t),.55,.5,BR,10,'x') for s in(-1,1)]
L('track'); p=P('TRACK'); p.tube([(-21.5,-1.0,0),(21.5,-1.0,0)],.35,BR,10,cap=False); [(p.tube([(x,.4,-.6),(x,-.8,-.5),(x,-1.0,0)],.28,BR,6,smoothn=2),p.lathe([(0,0),(.7,0),(.6,.3),(0,.4)],BR,12,'y',c=(x,.2,-.6))) for x in(-14,0,14)]
# the end of a stack: a panel, a brass frame with a card in it
def endp(nm,a,b,c):
    L(nm); p=P('END'); p.box((0,.5,48),(14.4,1.0,96),WDK,.15)
    for z0,z1 in((4,34),(37,60),(63,91)): rail(p,[(-6,z0),(6,z0),(6,z1),(-6,z1)],[(0,.0),(0,.35),(.5,.5),(.9,.2),(1.0,.0)],WD2); p.box((0,-.02,(z0+z1)/2),(9.6,.12,z1-z0-2.4),WR,.04)
    p.box((0,-.7,48),(10.2,.5,9.4),BR,.12,2); p.box((0,-1.0,48),(8.8,.1,8),'PLAIN_e2d6b2_.9_0'); word(p,a+'~',(0,-1.08,50.1),7.8,2.6); word(p,b+'~',(0,-1.08,47.4),7.4,1.5); word(p,c+'~',(0,-1.08,45.6),7.0,1.3); p.tube([(0,-1,43.6),(0,-2,43),(0,-1.6,42.2)],.3,BR,6,smoothn=2)
endp('end_a','A - A','THINGS SAID','ALOUD'); endp('end_b','A - A','THINGS','NOT SAID'); endp('end_c','WEATHER','INDOORS',''); endp('end_d','YOU','Q TO R','ON LOAN')
# the lamp on every upright
L('wlamp'); p=P('LAMP'); p.lathe([(0,0),(1.5,0),(1.4,.5),(.7,.8),(0,1)],BR,18,'y',c=(0,0,0),rot=(0,0,0)); p.tube([(0,-.6,0),(0,-3,-.4),(0,-5,1.4),(0,-6.2,3.2)],.28,BR,8,smoothn=4); p.lathe([(0,3.4),(.7,3.3),(.8,2.7),(2.0,1.7),(3.0,.2),(2.86,.2),(1.9,1.5),(.7,2.4),(0,2.5)],'GLASS_clear' if False else 'enamel#2f6b48@s0',24,c=(0,-6.4,1.4),cap=False); p.lathe([(0,-.9),(.6,-.6),(.8,0),(.5,.7),(0,.9)],'EMIT_ffd9a0_5',12,c=(0,-6.4,2.2))
# the table: drive under it
L('table'); p=P('TABLE'); TW,TD,TH=92,48,19
p.box((0,0,TH-1),(TW,TD,2),WR,.5,3); p.box((0,0,TH+.02),(TW-8,TD-8,.12),'leather#264a38@s1',.05); rail(p,[(0,0)]*1,[(0,0),(0,0)],GD) if False else None
for s in(-1,1): p.box((0,s*(TD/2-4.4),TH+.1),(TW-8,.35,.06),GD); p.box((s*(TW/2-4.4),0,TH+.1),(.35,TD-8,.06),GD)
p.box((0,0,TH-3.8),(TW-8,TD-8,3.8),WDK,.2)
for sx in(-1,1):
    for sy in(-1,1): p.lathe([(1.4,0),(2.1,.5),(2.2,1.6),(1.4,2.4),(1.2,3.2),(2.4,5.2),(2.9,7.4),(2.3,9.8),(1.3,11),(1.7,11.8),(1.7,12.4),(2.6,12.8),(2.6,TH-2)],WDK,22,c=(sx*(TW/2-7),sy*(TD/2-7),0)); p.lathe([(0,0),(1.4,0),(1.5,.8),(0,1)],BR,16,c=(sx*(TW/2-7),sy*(TD/2-7),-.2))
for i in range(3): x=-26+26*i; p.box((x,-TD/2+3.7,TH-3.9),(22,.7,3.0),WR,.14); [p.lathe([(.0,0),(.6,.0),(.4,.5),(.7,1.0),(0,1.3)],BR,12,'y',c=(x+s*6,-TD/2+3.4,TH-3.9),rot=(0,0,pi)) for s in(-1,1)]
# the open book, with a page that will not lie down
with p.at(-10,2,TH+.1,rz=.12):
    for s in(-1,1):
        p.grid(lambda u,v:(s*(.2+17.5*u),(v-.5)*25,1.0+2.3*math.sin(min(1,u*2.2)*pi/2)*(1-.62*u)**1.0),12,4,PG,flip=s<0); p.box((s*9.2,0,.35),(18.6,26.4,.5),'leather#6a2420@s0',.1); p.box((s*9.0,0,.95),(17.2,25,.7),PG)
        for k in range(17): zf=lambda u:1.08+2.3*math.sin(min(1,u*2.2)*pi/2)*(1-.62*u); y=10.4-k*1.22; q=.93 if (k*7+(s>0)*3)%5 else .5; p.grid(lambda u,v:(lambda t:(s*(.2+17.5*t),y+(v-.5)*.42,zf(t)+.02))(.14+(q-.14)*u),8,1,'PLAIN_2a2320_.9_0',flip=s<0) if k or s<0 else word(p,'YOU~',(10,9.6,zf(.5)+.12),6,2.2,'z')
    p.tube([(0,12.6,2.0),(.2,14,2),(.6,16,.2),(1.4,20,.12)],.35,'damask#a03a3a@s0',4,smoothn=3)
# the banker's lamp
with p.at(26,8,TH): p.lathe([(0,0),(5.6,0),(5.8,.5),(4.4,1.1),(1.2,1.9),(.8,3),(1.2,4),(.6,5),(.55,13),(.9,14),(0,14.4)],BR,30); p.tube([(0,0,13),(0,-2,15.5),(0,-3,15.2)],.4,BR,8,smoothn=4); p.grid(lambda u,v:((u-.5)*17.5,-3+4.4*math.cos(-.35+v*3.84)*(1-.10*abs(2*u-1)**6),13.0+3.4*math.sin(-.35+v*3.84)),16,14,'enamel#1f6a45@s0'); p.grid(lambda u,v:((u-.5)*17.3,-3+4.25*math.cos(-.35+v*3.84)*(1-.10*abs(2*u-1)**6),12.95+3.25*math.sin(-.35+v*3.84)),16,14,'PLAIN_f4f0dc_.5_0',flip=True); [p.lathe([(0,-.3),(3.9,-.2),(4.1,.1),(0,.4)],BR,20,'x',c=(s*8.5,-3,13.4),a0=0,a1=pi) if False else p.lathe([(0,0),(1.0,.0),(.6,.7),(0,1.0)],BR,14,'x',c=(s*8.7,-3,14.2)) for s in(-1,1)]; p.cyl((0,-3,13.2),.8,12.5,'EMIT_ffe0a4_6',12,'x'); p.tube([(4,-3,13),(4,-3.2,9.6)],.1,BR,5); p.lathe([(0,-.6),(.35,-.3),(.3,.3),(0,.6)],BR,8,c=(4,-3.2,9.2))
with p.at(33,-12,TH): p.lathe([(0,0),(3.0,0),(3.1,2.6),(2.0,3.4),(1.4,3.6),(1.4,4.4),(1.8,4.6),(1.5,4.7),(1.1,4.0),(1.1,1.2),(0,1.0)],'GLASS_dark' if False else 'enamel#1c2436@s0',20); p.tube([(0,0,3),(3,2,9),(7,4,15),(10,5,18)],.22,IV,6,smoothn=4); p.grid(lambda u,v:(lambda t,s:(4+7*t+s*.6,2.4+3*t-s*2.6*math.sin(t*pi)**.6*(1-.15*math.sin(t*60)),10.4+8*t-s*1.0))(u,v-.5),20,4,'slip#e8e4d8@s0'); p.grid(lambda u,v:(lambda t,s:(4+7*t+s*.6,2.42+3*t-s*2.6*math.sin(t*pi)**.6*(1-.15*math.sin(t*60)),10.38+8*t-s*1.0))(u,v-.5),20,4,'slip#e8e4d8@s0',flip=True)
with p.at(12,-14,TH+.1,rz=-.3): # spectacles
    for s in(-1,1): p.torus((s*2.9,0,1.9),2.1,.22,BR,26,6,'y',rot=None); p.lathe([(0,.02),(2.0,.0)],'GLASS_clear',20,'y',c=(s*2.9,0,1.9),cap=False); p.tube([(s*5.0,0,2.2),(s*5.4,2,2.2),(s*4.2,9,1.6),(s*4.0,10.4,.2)],.18,BR,6,smoothn=3)
    p.tube([(-.9,0,2.3),(0,-.3,2.9),(.9,0,2.3)],.2,BR,6,smoothn=3)
for i,(x,y) in enumerate(((-36,-10),(-34,10))): [lying(p,x+R(-1,1),y,TH+.1+q*2.1,2.0,14-q,9.5,R(-.3,.3),None,i*3+q) for q in range(4 if i else 3)]
# a chair that has been pushed back
L('lchair'); p=P('CHAIR'); p.box((0,0,10.4),(20,19,1.6),WR,.4,2); p.grid(lambda u,v:((u-.5)*18,(v-.5)*17,11.2+1.9*(1-abs(2*u-1)**3)*(1-abs(2*v-1)**3)),14,12,'leather#264a38@s1'); [p.lathe([(0,0),(.3,0),(.25,.2),(0,.3)],BR,8,c=(x,-8.8,11.5)) for x in np.linspace(-8.6,8.6,13)]
for sx in(-1,1): beam(p,(sx*9,-8.4,0),(sx*8.6,-8.2,10),1.4,1.4,WR,sx); p.tube([(sx*9.4,10.5,0),(sx*9,9,10),(sx*9,9.6,20),(sx*8.6,12,32)],.85,WR,10,smoothn=4); p.tube([(sx*9.2,9.4,18.6),(sx*10.8,3,18.8),(sx*10.6,-4,18.2),(sx*10.2,-6.4,16.4)],.8,WR,10,smoothn=4); p.tube([(sx*10.2,-5.8,17),(sx*9.6,-6.4,14),(sx*9.6,-7,10.8)],.6,WR,8,smoothn=3); p.tube([(sx*9.2,-7,3.6),(sx*9.2,9,3.6)],.45,WR,8)
for i in range(3): p.tube([(-8.8,9.9+i*.9,22+i*4.4),(0,11.2+i*.9,22.6+i*4.4),(8.8,9.9+i*.9,22+i*4.4)],.7 if i<2 else 1.3,WR,10,smoothn=4)
# the card index. One drawer opens
L('index'); p=P('INDEX'); IW,ID,IH=58,17,46; p.box((0,0,2),(IW+2,ID+2,4),WDK,.3); p.box((0,.6,IH/2+3),(IW,ID-1.2,IH),WD,.2); p.box((0,0,IH+4.2),(IW+3,ID+3,2),WDK,.4,2); LB=['AA','AB','AC','A','WHO','WHY','B','B','YES','NO','OLD','SEA','7','23','X','ME','CAT','DOG','GOD','RAIN','AIR','TEA','US','YOU']
for i in range(6):
    for j in range(4):
        if (i,j)==(3,1): p.box((-IW/2+4.9+i*9.65,-ID/2+.62,8.6+j*10.7),(9.0,.1,9.8),BK); continue
        with p.at(-IW/2+4.9+i*9.65,-ID/2+.2,8.6+j*10.7): p.box((0,0,0),(9.0,.9,9.9),WD2,.16); p.box((0,-.55,1.6),(5,.3,2.6),BR,.06); p.box((0,-.72,1.6),(4.4,.06,2.1),'PLAIN_e2d6b2_.9_0'); word(p,LB[i+j*6]+'~',(0,-.78,1.6),3.6,1.5); p.tube([(-1.5,-.4,-1.4),(-1.3,-1.6,-2.4),(1.3,-1.6,-2.4),(1.5,-.4,-1.4)],.3,BR,6,smoothn=2)
d=P('A_drawer',(-IW/2+4.9+3*9.65,-ID/2+.2,8.6+10.7)); d.box((0,0,0),(9.0,.9,9.9),WD2,.16); d.box((0,-.55,1.6),(5,.3,2.6),BR,.06); d.box((0,-.72,1.6),(4.4,.06,2.1),'PLAIN_e2d6b2_.9_0'); word(d,'EW~',(0,-.78,1.6),3.6,1.5); d.tube([(-1.5,-.4,-1.4),(-1.3,-1.6,-2.4),(1.3,-1.6,-2.4),(1.5,-.4,-1.4)],.3,BR,6,smoothn=2); [d.box((s*4.0,7.4,-.8),(.6,14,7.6),WD) for s in(-1,1)]; d.box((0,7.4,-4.4),(8.4,14,.6),WD)
for k in range(26): d.box((R(-.1,.1),1.4+k*.48,-.8+(1.6 if k==11 else R(-.1,.15))),(7.0,.10,6.4),'PLAIN_e8dcb8_.9_0' if k%6 else 'PLAIN_b88a5a_.9_0',rot=(-.12+.24*(k>11),0,0))
# heads on posts. They have no faces, and they turn them away
def bust(nm,seed,beard):
    L(nm); p=P('POST'); p.box((0,0,1.2),(11,11,2.4),'slate@s1',.3); p.lathe([(4.6,2.4),(4.9,3.4),(4.0,4.4),(3.4,5.6),(3.2,22),(3.8,23.4),(4.6,24.4),(4.4,25.6),(0,25.6)],'slip#c4bcae@s1',28); p.box((0,0,26.2),(9.4,9.4,1.4),'slip#c4bcae@s1',.2)
    h=P('A_head',(0,0,27)); 
    def f(x,y,z):
        a=np.abs(x); d=ell(x,y,z,(0,0,2.0),(5.0,3.0,3.6)); d=smin(d,ell(a,y,z,(4.6,.3,2.4),(2.6,2.3,2.4)),1.6); d=smax(d,-(z+.2),.4); d=smin(d,sg(x,y,z,(0,.3,4),(0,-.3,8),1.75,1.6),1.4); d=smin(d,ell(x,y,z,(0,-.3,11.4),(2.55,3.1,3.6)),.8); d=smin(d,ell(x,y,z,(0,-2.3,8.8),(1.5,1.3,1.3)),.9); d=smin(d,ell(a,y,z,(2.6,.3,11.0),(.4,.8,1.1)),.25)
        if beard: d=smin(d,ell(x,y,z,(0,-2.6,7.2),(1.7,1.5,2.6)),.8)+.10*np.sin(x*5+np.sin(z*2)*2)*sst(9.0,8.0,z)*sst(-1.4,-2.0,y)
        d+=.10*np.sin(z*3+np.arctan2(x,y+.3)*(5 if seed else 9)+2*sn(x,y,z,.3))*sst(10.6,12.6,z+.55*(y+.6)); return smax(d,-ell(x,y,z,(0,-4.1,11.0),(2.3,1.2,3.0)),.5)
    flesh(h,f,(-8,-5.5,-.6),(8,5,16),.30,'slip#dcd6c8@s1',9000)
bust('bust_a',0,0); bust('bust_b',1,1)
# what has slid off the shelves: one can drive up it
L('fall'); p=P('FALL'); r=random.Random(31)
for i in range(34):
    a=r.uniform(0,6.28); q=r.random()**.7*15; z=max(0,(1-q/16))*9*r.uniform(.5,1); w=r.uniform(1.4,2.8); h=r.uniform(9,14)
    with p.at(q*math.cos(a),q*math.sin(a)*.8,z+w*.2,rx=r.uniform(-.35,.35),ry=r.uniform(-.35,.35),rz=r.uniform(0,6.28)): lying(p,0,0,0,w,h,h*.68,0,None,r.randrange(8))
for i in range(4): # splayed, face down
    a=r.uniform(0,6.28); q=r.uniform(10,20)
    with p.at(q*math.cos(a),q*math.sin(a),0,rz=r.uniform(0,6.28)):
        for s in(-1,1): m=COV[r.randrange(8)] if s<0 else m; p.grid(lambda u,v:(s*7*u,(v-.5)*11,3.4*(1-u)**.7+.25),6,2,m,flip=s<0); p.grid(lambda u,v:(s*6.8*u,(v-.5)*10.4,3.2*(1-u)**.7+.05),6,2,PG,flip=s>0)
for i in range(18): a=r.uniform(0,6.28); q=r.uniform(14,34); leaf(p,(q*math.cos(a),q*math.sin(a),0),r.uniform(8,12),r.uniform(0,6.28),r.uniform(.05,.35),i)
# a world that is not this one, or not yet
L('globe'); p=P('STAND'); r=random.Random(4)
for i in range(4): a=i*pi/2+pi/4; p.tube([(13*math.cos(a),13*math.sin(a),0),(12.4*math.cos(a),12.4*math.sin(a),3),(8*math.cos(a),8*math.sin(a),7),(14.6*math.cos(a),14.6*math.sin(a),17.5)],1.0,WR,10,smoothn=5); p.lathe([(0,0),(1.6,.2),(1.7,1.2),(.9,2),(0,2)],BR,12,c=(13*math.cos(a),13*math.sin(a),-.4))
p.torus((0,0,18.6),16.2,.9,WR,64,8); p.lathe([(14.6,18.2),(17.4,18.2),(17.4,19.2),(14.6,19.2),(14.6,18.2)],WD2,64,cap=False); [p.box((16*math.cos(a),16*math.sin(a),19.3),(2.0,.12,.1),BK,rot=(0,0,a)) for a in np.linspace(0,2*pi,49)[:-1]]
with p.at(0,0,18.6,rz=.5,ry=.41): p.torus((0,0,0),14.2,.45,BR,72,6,'y'); [p.lathe([(0,0),(1,0),(.7,1.0),(.3,1.2),(0,1.8)],BR,14,c=(0,0,s*13.7),rot=(0 if s>0 else pi,0,0)) for s in(-1,1)]
g=P('A_globe',(0,0,18.6),(0,0,0)); gz=lambda x,y,z:nz(x,y,z,.095,3)*1.0+.5*nz(x,y,z,.24,7)+.2*nz(x,y,z,.6,1)
def sph(u,v): a=u*2*pi; b=(v-.5)*pi; c=(math.cos(b)*math.cos(a),math.cos(b)*math.sin(a),math.sin(b)); k=gz(*[q*13 for q in c]); rr=13+.32*max(0,k-.02)**.5; return tuple(q*rr for q in c)
def gm(u,v): a=u*2*pi; b=(v-.5)*pi; k=gz(13*math.cos(b)*math.cos(a),13*math.cos(b)*math.sin(a),13*math.sin(b)); return 'PLAIN_e8e4d4_.6_0' if abs(v-.5)>.44-.03*k else 'leather#b88a4a@s0' if k>.16 else 'leather#8a7a3a@s0' if k>.02 else 'leather#3a5a62@s0' if k>-.14 else 'leather#2a4450@s0'
g.grid(sph,96,48,'leather#3a5a62@s0',closed_u=True,cut=True,mfn=gm); g.rot=(0,.41,.0)
for i in range(12): a=i*pi/12; g.torus((0,0,0),13.06,.035,GD,60,3,'y',rot=(0,0,a)) if i%2==0 else None
# ================================================================ the Music Room
VEL='felt#7a1c22@s1'; VD='damask#a8242c@s1'; SO='PLAIN_120e0d_.25_0'
L('seat'); p=P('SEAT') # one place. Eleven metres across, and there are a hundred and sixty
p.grid(lambda u,v:((u-.5)*9.0,-4.5+8.4*v,5.6+1.1*(1-abs(2*u-1)**4)*(1-abs(2*v-1)**4)+.5*v*0),6,5,VEL); p.grid(lambda u,v:((u-.5)*9.0,[-4.5,3.9][int(v>.5)] if False else -4.5+8.4*v,4.6),1,1,WDK,flip=True); p.grid(lambda u,v:(lambda a:((4.5 if False else 1)*(4.5*math.copysign(min(1,abs(math.cos(a))*1.41),math.cos(a))),-.3+4.2*math.copysign(min(1,abs(math.sin(a))*1.41),math.sin(a)),4.6+1.0*v))(u*2*pi),16,1,WDK,closed_u=True)
p.grid(lambda u,v:((u-.5)*9.4*(1-.10*max(0,v-.7)*3),4.0+1.1*v-1.0*(1-abs(2*u-1)**4)*math.sin(min(1,v*1.05)*pi)**.5,6+12.6*v+1.4*v*(1-(2*u-1)**2)),8,8,VEL,flip=False); p.grid(lambda u,v:((u-.5)*9.6*(1-.10*max(0,v-.7)*3),4.7+1.1*v,4+14.8*v+1.4*v*(1-(2*u-1)**2)),6,5,WDK,flip=True)
for s in(-1,1): p.box((s*5.2,.4,5.0),(.8,8.6,10),CI,.25,1); p.box((s*5.2,-.4,10.4),(1.3,8.6,.9),WR,.3,2); p.torus((s*5.65,.2,5.4),2.2,.25,GD,14,4,'x')
word(p,'23',(0,-4.62,5.1),1.6,.8); p.box((0,-4.58,5.1),(2.0,.1,1.0),BR)
# the pipes. They have mouths, which is only what they are called
def tower(nm,n,hs,rs):
    L(nm); p=P('PIPES'); x=-sum(rs[i%len(rs)]*2.15 for i in range(n))/2; p.box((0,1.5,4),(abs(x)*2+3,9,8),WR,.4,2); rail(p,[(x+1,1.2),(-x-1,1.2),(-x-1,6.8),(x+1,6.8)],[(0,3.0),(0,3.4),(.6,3.5),(1.0,3.05)],GD)
    for i in range(n):
        r_=rs[i%len(rs)]; h=hs(i/(n-1)); cx=x+r_*1.08; x+=r_*2.15; m='steel#d8d0bc@s0' if i%3 else 'brass#c8a45a@s0'
        p.lathe([(0,8),(r_*.35,8),(r_,8+r_*3.4),(r_,8+r_*3.4+.01),(r_,h-1),(r_*1.06,h-.6),(r_*1.06,h),(r_*.86,h),(r_*.86,h-6),(0,h-6)],m,20,c=(cx,-.4+.5*math.sin(i),0)); 
        with p.at(cx,-.4+.5*math.sin(i)-r_*1.0,8+r_*3.4): # lip, lip, and the dark between
            p.grid(lambda u,v:((u-.5)*1.5*r_*(1-v),-.05+.12*v,-r_*2.2*v),4,3,m); p.box((0,.02,r_*.32),(r_*1.45,.3,r_*.55),BK); p.grid(lambda u,v:((u-.5)*1.5*r_*(1-.5*v**2),-.10+.28*math.sin(v*1.5)*0+.05,r_*.6+r_*2.4*v),4,4,GD); p.tube([((u-.5)*1.5*r_,-.12,r_*.6) for u in np.linspace(0,1,5)],r_*.08,m,5)
tower('pipes_a',7,lambda t:58+44*(1-abs(2*t-1)),[2.6,2.4]); tower('pipes_b',9,lambda t:34+40*t,[1.7,1.6]); tower('pipes_c',9,lambda t:74-40*t,[1.7,1.6])
# the piano. It is in tune
L('piano'); p=P('PIANO'); 
def out(u): # the plan of it, once round, keyboard at -y
    Q=[(-17,-27),(17,-27),(17,-16),(17,-6),(14.6,3),(8.4,10),(5.2,18),(1.6,27),(-5,32.5),(-12,32),(-16.4,27),(-17,18),(-17,0),(-17,-16)]; n=len(Q); k=(u%1)*n; i=int(k); t=k-i; a,b,c,d=[np.array(Q[(i+j)%n]) for j in(-1,0,1,2)]; q=b+(c-b)*t if i in(0,1,12,13) else .5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3); return q
Z0,Z1=14.5,21.5; NB=84
p.grid(lambda u,v:(lambda q:(q[0]*(1+.012*math.sin(v*pi)),q[1]*(1+.012*math.sin(v*pi)),Z0+(Z1-Z0)*v))(out(u)),NB,4,SO,closed_u=True); p.grid(lambda u,v:(lambda q:(q[0]*(1-.05*v),q[1]*(1-.05*v),Z1))(out(u)),NB,1,SO,closed_u=True); p.grid(lambda u,v:(lambda q:(q[0]*.95,q[1]*.95,Z1-3.6*v))(out(u)),NB,1,WR,closed_u=True); p.grid(lambda u,v:(lambda q:(q[0]*.95*(1-v),q[1]*.95*(1-v),Z1-3.6))(out(u)),NB,3,'wood#a8743e@s0',closed_u=True); p.grid(lambda u,v:(lambda q:(q[0]*(1-v),q[1]*(1-v),Z0))(out(u)),NB,2,WDK,closed_u=True,flip=True)
# the frame of gold, and the strings
p.grid(lambda u,v:(lambda q:(q[0]*(.93-.12*v),4+(q[1]-4)*(.93-.12*v),Z1-3.2+.5*math.sin(v*pi)))(out(u)),NB,3,GD,closed_u=True)
for i in range(44): x=-14.6+i*.66; y1=min(28.5-max(0,(x+6))*1.62,29) if x>-10 else 27; p.tube([(x,-12.2,Z1-2.2),(x*.86-1.2,max(-6,y1),Z1-2.2)],.05 if i>12 else .10,'copperk@s0' if i<12 else ST,3,cap=False)
for x in(-9,-1,7): p.box((x,(6 if x<0 else -2),Z1-1.9),(1.0,34 if x<0 else 18,1.0),GD,.2,rot=(0,0,.05))
p.box((0,-12.6,Z1-1.9),(31,1.0,1.4),WDK,.1); p.box((0,-9.6,Z1-1.5),(30,1.6,1.0),'felt#6a2424@s0',.1)
# the keys: fifty-two and thirty-six, and eight that go down by themselves
p.box((0,-21.4,Z0+2.5),(34.6,10.4,2.6),SO,.2); [p.box((s*16.3,-22.4,Z0+4.6),(1.6,11,4.4),SO,.4,2) for s in(-1,1)]; p.box((0,-15.4,Z0+6),(34,1.2,6.4),SO,.2); p.box((0,-16.3,Z0+4.3),(31,.3,.5),'felt#7a1c22@s0'); word(p,'NOBODY',(0,-16.1,Z0+7.6),9,1.6)
ks=[P(f'A_key{k}',(0,-16.4,Z0+4.1)) for k in range(8)]; SEQ=[23,26,28,30,25,33,21,35]
for i in range(52):
    x=-15.2+i*.596; q=ks[SEQ.index(i)] if i in SEQ else p; o=(0,0,0) if q is p else (0,16.4,-Z0-4.1); q.box((x+o[0],-19.9+o[1],Z0+4.15+o[2]),(.57,6.6,.8),IV,.05)
    if i%7 in(0,1,3,4,5) and i<51: p.box((x+.298,-18.4,Z0+4.8),(.34,3.8,.9),SO,.06)
# the lid, on its stick; the desk; what is on it
def lid(u,v): q=out(u); k=1-v; return(q[0]*k,max(-12,q[1])*k,0)
with p.at(-17,0,Z1+.2,ry=-.62): p.grid(lambda u,v:(lambda q:(q[0]+17,q[1],.0))(lid(u,v)),NB,4,SO,closed_u=True); p.grid(lambda u,v:(lambda q:(q[0]+17,q[1],-.8))(lid(u,v)),NB,4,SO,closed_u=True,flip=True); p.grid(lambda u,v:(lambda q:(q[0]+17,q[1],-.8*v))(lid(u,0)),NB,1,SO,closed_u=True,flip=True)
p.tube([(14.5,2,Z1),(9.2,1,Z1+18.3)],.45,SO,8); p.box((0,-8.8,Z1+5),(20,.6,9),SO,.2,rot=(-.25,0,0)); [p.box((s*5.4,-9.6,Z1+5.2),(9.4,.14,11),'PLAIN_ece4cc_.9_0',rot=(-.25,s*.04,0)) for s in(-1,1)]
for s in(-1,1):
    for k in range(5): 
        with p.at(s*5.4,-9.75,Z1+5.2,rx=-.25): [p.box((0,0,4.2-k*2+l*.24),(8.4,.03,.05),BK) for l in range(5)]
with p.at(-5.4,-9.85,Z1+5.2,rx=-.25): word(p,'REST~',(0,0,4.9),4,1.2); [(p.box((x,-.02,4.2-k*2+.6),(.7,.03,.3),BK)) for k in range(5) for x in(-2.4,0,2.4)]
for x,y in((-13,-21),(13,-21),(-7,25)): p.lathe([(1.0,0),(1.2,.8),(.9,1.6),(1.0,2.4),(1.9,6),(2.2,9.6),(1.6,11.2),(2.4,12.2),(2.4,Z0+.2)],SO,8,c=(x,y,0)); p.lathe([(0,-.9),(1.0,-.9),(1.1,0),(0,.3)],BR,14,'x',c=(x-.4,y,.8))
p.tube([(-2,-16,Z0),(-1.4,-16,2),(1.4,-16,2),(2,-16,Z0)],.45,SO,8,smoothn=3); [p.box((x,-18.6,1.6),(1.0,4,.5),BR,.2,2) for x in(-1.6,0,1.6)]
L('stool'); p=P('STOOL'); p.box((0,0,10.6),(20,9,2.4),SO,.4,2); p.grid(lambda u,v:((u-.5)*19,(v-.5)*8.4,11.8+1.5*(1-abs(2*u-1)**4)*(1-abs(2*v-1)**4)-.35*abs(math.sin(u*12)*math.sin(v*6))**.3*0),16,8,'leather#1c1a1a@s0'); [p.lathe([(.7,0),(.9,1),(.6,2),(1.1,6),(1.2,9.6)],SO,10,c=(sx*8.4,sy*3.2,0)) for sx in(-1,1) for sy in(-1,1)]
# the metronome: it is the only thing in the house that disagrees with Grandfather
L('metro'); p=P('CASE'); p.grid(lambda u,v:(lambda a,k:(k*math.copysign(min(1,abs(math.cos(a))*1.41),math.cos(a)),k*.86*math.copysign(min(1,abs(math.sin(a))*1.41),math.sin(a)),v*30))(u*2*pi+pi/4,8.2-4.9*v),4,6,WR,closed_u=True,smooth=False); p.box((0,0,-.6),(18.6,16.4,1.6),WDK,.3,2); p.box((0,0,30.6),(7.6,6.8,1.4),WDK,.3,2); p.grid(lambda u,v:((u-.5)*(9.6-6.4*v),-7.12+4.05*v,3.4+24.6*v),1,6,'PLAIN_e8dcb8_.8_0'); [p.box((0,-7.3+4.05*(z-3.4)/24.6,z),(3.2-.09*z,.1,.14),BK) for z in np.linspace(7,26,20)]; word(p,'LARGO~',(0,-6.9,5.6),4.4,1.0); word(p,'TOO LATE~',(0,-3.6,26.6),2.8,.7); [p.lathe([(0,0),(1.6,0),(1.5,.8),(0,1.2)],BR,12,c=(sx*7.4,sy*6.2,-1.4)) for sx in(-1,1) for sy in(-1,1)]; p.lathe([(0,0),(.7,0),(.7,1.6),(1.7,2.0),(1.7,2.6),(0,2.8)],BR,14,'x',c=(6.8,0,7))
a=P('A_pend',(0,-7.6,4)); a.tube([(0,0,-1),(0,3.6,25.5)],.24,ST,6); 
with a.at(0,2.45,17.4): a.box((0,0,0),(3.6,.9,3.0),BR,.3,2,taper=None); 
a.lathe([(0,-.3),(.7,-.3),(.7,.3),(0,.3)],BR,14,'y')
# music stands, some with the music still on them
L('mstand'); p=P('STAND'); [p.tube([(0,0,3),(5*math.cos(a),5*math.sin(a),0)],.35,CI,6) for a in(.5,2.6,4.71)]; p.tube([(0,0,2),(0,0,21)],.4,CI,8); p.lathe([(0,0),(.9,0),(.9,1.4),(0,1.6)],BR,12,c=(0,0,12))
with p.at(0,0,24,rx=.35): [p.tube([(x,0,-3.4),(x*1.5,0,3.8)],.16,CI,5) for x in(-4,-1.4,1.4,4)]; p.box((0,-.8,-3.6),(12,1.8,.3),CI,.05); [p.box((0,.1,z),(12-abs(z)*.4,.2,.3),CI) for z in(-1,3.8)]; p.box((-2.9,-.4,.5),(5.6,.1,7.8),'PLAIN_ece4cc_.9_0',rot=(0,0,.05)); p.box((2.9,-.4,.5),(5.6,.1,7.8),'PLAIN_ece4cc_.9_0',rot=(0,0,-.05)); [p.box((sx*2.9,-.5,3.4-k*1.4+l*.16),(4.8,.02,.04),BK) for sx in(-1,1) for k in range(5) for l in range(5)]
# the cello, in the arms of nobody
L('cello'); p=P('CELLO'); VN='wood#8a3a18@s0'
def cw(t): return 7.2*(math.sin(min(1,t*1.9)*pi/2)*(1-.0) if t<.32 else (.64+.36*math.cos((t-.32)/.18*pi) if t<.5 else (.28+.0+.50*math.sin((t-.5)/.5*pi*.98+.0)**.62+.06) if t<.97 else .2)) if False else np.interp(t,[0,.03,.10,.2,.3,.40,.47,.53,.60,.70,.80,.9,.97,1],[1.6,4.4,6.6,7.4,7.0,5.4,4.5,4.7,5.6,5.9,5.5,4.2,2.2,1.0])
for s,fl in((-1,False),(1,True)): p.grid(lambda u,v:((u-.5)*2*cw(v),s*1.9+s*1.0*(1-(2*u-1)**2)**.8*math.sin(min(1,max(.02,v))*pi)**.4,6+25*v),18,44,VN,flip=fl)
for s in(-1,1): p.grid(lambda u,v:(s*cw(v)*.985,(u-.5)*3.8,6+25*v),3,44,'wood#6a2a14@s0',flip=s<0); p.tube([(s*(2.6+.9*math.cos(t*2+1)*(1 if t<1.5 else -1)*.6),-2.85+.02*t,15.5+t*2.0) for t in np.linspace(0,3,12)],.13,BK,4)
p.box((0,-3.1,27),(1.9,.7,17),SO,.3,2,taper=None); p.tube([(0,-1.2,30),(0,-1.4,44),(0,-1.0,47)],.95,VN,10,smoothn=2); p.box((0,-2.2,37),(1.6,.7,16),SO,.2,2); p.tube([(0,-1.0+1.5*math.sin(t)*(1-t/9),47.8+1.5*(1-math.cos(t))*(1-t/9)) for t in np.linspace(0,7,22)],.62,VN,8); [p.tube([(s*2.6,-1.1,z),(s*.4,-1.1,z)],.24,SO,6) and p.lathe([(0,0),(.8,.1),(.5,.4),(0,.5)],SO,10,'x',c=(s*2.6,-1.1,z)) for s,z in((-1,45.4),(1,46.2),(-1,47),(1,47.8))]; p.box((0,-3.7,16.8),(4.2,.5,3.2),IV,.2); p.box((0,-3.4,10),(1.8,.5,6.6),SO,.2,2); [p.tube([(x*1.2,-3.9,12.6),(x*1.4,-4.6,18.2),(x*.7,-2.7,45)],.05,ST,3) for x in(-.75,-.25,.25,.75)]; p.tube([(0,0,6),(0,.6,0)],.28,ST,6)
b=P('A_bow',(0,-5.2,20)); b.tube([(-13,0,.6),(0,-.1,1.5),(13,0,.8)],.22,WR,6,smoothn=4); b.box((0,.05,0),(25,.12,.34),IV); b.box((12,0,.3),(1.6,.5,1.2),SO,.15); b.box((-13,0,.3),(.5,.4,1.0),SO)
# the harp
L('harp'); p=P('HARP'); hc=[(-10,0,4),(-9.6,0,40),(-9,0,46),(-5,0,49),(0,0,45),(5,0,44),(9.5,0,47),(12,0,46)]; p.lathe([(2.0,0),(2.3,1),(1.5,2.4),(1.2,4),(1.05,36),(1.5,38),(2.2,41),(1.6,43),(2.0,45),(0,46)],GD,18,c=(-10,0,3)); [p.tube([(-10+1.15*math.cos(t),1.15*math.sin(t),6+t*1.35) for t in np.linspace(o,o+22,60)],.16,WR,4) for o in(0,3.14)]; p._sweep([(V(a),r_) for a,r_ in zip([(-10,0,48),(-6,0,50.6),(-1,0,47.6),(4,0,44.6),(9,0,46.8),(12.6,0,45)],[1.5,1.8,1.6,1.5,1.7,1.4])],GD,10,False,Matrix.Identity(4),True); p.grid(lambda u,v:(lambda a:(12.4-20.6*v+(1.4+1.9*v)*math.cos(a)*.7,(1.4+2.0*v)*math.sin(a),45-41*v))(u*2*pi),18,10,WR,closed_u=True); p.box((0,0,2.4),(27,9.6,3.4),WR,.6,2); [p.lathe([(0,0),(1.8,.2),(1.8,1.0),(0,1.4)],GD,12,c=(sx*12,sy*3.6,-.2)) for sx in(-1,1) for sy in(-1,1)]
for i in range(30): t=(i+1)/31; x=-8+19*t; zt=np.interp(x,[-10,-6,-1,4,9,12.6],[46.8,49,46.2,43.3,45.4,43.8]); zb=45-41*((12.4-x)/20.6)+1.2; p.tube([(x,0,zt),(x,0,min(zt-1,zb))],.055,['PLAIN_b8302a_.5_0','PLAIN_e8dcc0_.4_0','PLAIN_e8dcc0_.4_0','PLAIN_20304a_.5_0'][i%7 if i%7<4 else 1],4,cap=False)
# timpani; the platform's own lights; the curtain; the great lamp
L('drum'); p=P('DRUM'); p.lathe([(0,3),(3,3.2),(8,6),(10.6,11),(11,16.4)],'copperk@s1',36,cap=False); p.lathe([(11.4,15.6),(11.6,16.8),(11,17.2)],ST,36,cap=False); p.lathe([(0,16.9),(11.1,16.9)],'slip#ddd2b8@s1',36,cap=False); [(p.tube([(11.6*math.cos(a),11.6*math.sin(a),17),(11.4*math.cos(a),11.4*math.sin(a),9),(6*math.cos(a),6*math.sin(a),0)],.35,CI,6,smoothn=2),p.box((11.9*math.cos(a),11.9*math.sin(a),17.6),(.5,2.2,.5),ST,.1,rot=(0,0,a))) for a in np.linspace(0,2*pi,7)[:-1]]; p.torus((0,0,1.4),6.2,.35,CI,28,6); p.tube([(4,-9,17.4),(-7,2,18.2)],.3,WD2,6); p.lathe([(0,-1.3),(1.1,-.6),(1.1,.6),(0,1.3)],'felt@s0',12,c=(-7.6,2.6,18.4))
L('foot'); p=P('FOOT'); p.grid(lambda u,v:(lambda a:(4.2*math.sin(v*1.5)*math.cos(a),.6+2.4*(1-math.cos(v*1.5))*1.2*math.sin(1.2)*-1+1.8,.1+4.6*math.sin(v*1.5)*abs(math.sin(a))**.9*(.94+.06*math.cos(a*18))))(u*pi),22,6,'brass#d8b878@s0'); p.grid(lambda u,v:(lambda a:(4.3*math.sin(v*1.5)*math.cos(a),.75+2.4*(1-math.cos(v*1.5))*1.2*math.sin(1.2)*-1+1.8,.1+4.7*math.sin(v*1.5)*abs(math.sin(a))**.9))(u*pi),22,6,DK,flip=True); p.lathe([(0,-1.3),(.7,-.9),(1.05,0),(.7,.9),(0,1.3)],'EMIT_ffcf90_5',16,c=(0,1.7,1.5))
L('curtain'); p=P('DRAPE'); fz=lambda x,z:3.4*math.sin(x*.42+.9*math.sin(z*.03))+1.3*math.sin(x*1.13+z*.05)
def cur(u,v): z=112*v; pull=math.exp(-((z-38)/20)**2)*.62+.0; x=(u)*46*(1-pull)*(1-.10*v)-0; return(x,fz(u*46,z)*(1-.55*pull),z)
sheet2(p,cur,96,40,VD,'felt#6a181c@s1',.3); p.tube([cur(u,.0) for u in np.linspace(0,1,80)],.7,GD,5); p.tube([(-1,-3,40),(8,-5.6,37),(17,-4,40.6),(18.6,1.6,42),(9,4.4,40),(-1,3,41)],1.0,GD,8,smoothn=4,closed=False); [p.tube([(9+dx*.2,-5.4,36.6),(9+dx,-5.9,30),(9+dx*1.1,-5.9,25)],.22,GD,4) for dx in np.linspace(-1.8,1.8,8)]; p.lathe([(0,38),(1.6,37.4),(1.9,36),(1.1,34.6),(.7,34)],GD,12,c=(9,-5.8,0))
L('chandelier'); p=P('CHAN'); p.tube([(0,0,0),(0,0,-30)],.5,BR,8); p.lathe([(0,-30),(2,-31),(3.4,-34),(1.4,-37),(4.4,-40),(5.2,-43),(2,-46),(1.0,-49),(0,-50.4)],BR,24)
for k,(n_,R_,z_) in enumerate(((16,26,-42),(10,16,-34))):
    p.torus((0,0,z_),R_,.55,BR,64,8)
    for i in range(n_):
        a=i*2*pi/n_+k*.3; c,s=math.cos(a),math.sin(a); p.tube([(3*c,3*s,z_+5),(R_*.5*c,R_*.5*s,z_-3.6),(R_*c,R_*s,z_)],.32,BR,6,smoothn=4); p.lathe([(0,0),(1.6,.3),(1.7,.8),(.8,1),(.7,5),(0,5)],IV,10,c=(R_*c,R_*s,z_)); p.lathe([(0,0),(.5,.6),(.42,1.5),(0,3)],'EMIT_ffdca0_7',8,c=(R_*c,R_*s,z_+5)); [p.lathe([(0,0),(.55,-.9),(.4,-2.0),(0,-3.0)],'GLASS_clear',6,c=(R_*(1-q*.0)*math.cos(a+q*.1),R_*math.sin(a+q*.1),z_-1-q*1.6),cap=False) for q in range(2)]; p.tube([(R_*math.cos(a),R_*math.sin(a),z_-.4),(R_*math.cos(a+pi/n_)*.97,R_*math.sin(a+pi/n_)*.97,z_-4),(R_*math.cos(a+2*pi/n_),R_*math.sin(a+2*pi/n_),z_-.4)],.18,'GLASS_clear',5,smoothn=4)
L('podium'); p=P('POD'); p.box((0,0,2),(18,14,4),WR,.3,2); p.box((0,-7.6,1),(18,3,2),WR,.2); p.box((0,0,4.1),(16,12,.2),VEL,.1); [p.lathe([(.5,0),(.6,12),(1,12.6),(0,13.6)],BR,10,c=(s*8.4,6.4,4)) for s in(-1,1)]; p.tube([(-8.4,6.4,15.6),(8.4,6.4,15.6)],.45,BR,8); p.tube([(-3,-2,4.8),(5,-3,4.4)],.14,IV,5); p.lathe([(0,-.8),(.45,0),(0,.8)],'copperk@s0',8,'x',c=(-3.6,-2,4.8))
finish('rooms1',5,16,5.0)
